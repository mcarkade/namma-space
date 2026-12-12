import { placePhoto, searchPois, validPoi } from './pois.js';
import { $ } from './ui.js';

export function metres(distance) {
  return distance < 10 ? `${distance.toFixed(1)} m` : `${Math.round(distance)} m`;
}

/** The viewer URL for a scene opened with directions to one place; other query parameters are dropped. */
export function placeLink(href, sceneId, poiId) {
  const url = new URL(href);
  url.search = '';
  url.hash = '';
  url.searchParams.set('scene', sceneId);
  url.searchParams.set('poi', poiId);
  return url.toString();
}

// A phone scanning the laptop's localhost URL would try to open itself.
export function canShareQr({ protocol, hostname }) {
  return protocol === 'https:' && hostname.includes('.') &&
    !/(^|\.)(localhost|local)\.?$|^\d+\.\d+\.\d+\.\d+$/.test(hostname);
}

const newId = () => globalThis.crypto?.randomUUID?.() ?? `poi-${Date.now()}-${Math.random().toString(36).slice(2)}`;

export class NavigationUi {
  constructor(wayfinding, { suspend, resume, dismiss, onPlacesChanged }) {
    this.wayfinding = wayfinding;
    this.store = wayfinding.store;
    this.suspend = suspend;
    this.resume = resume;
    this.dismiss = dismiss;
    this.onPlacesChanged = onPlacesChanged;
    this.dialog = $('place-dialog');
    this.query = $('place-query');
    this.resultsEl = $('place-results');
    this.select = $('poi-select');
    this.planChecks = new Set();
    this.placeNames = [];
    this.suggestions = [];
    this.suggestionKey = `${this.store.key}:reviewed-suggestions`;
    this.reviewed = new Set();
    try {
      const saved = JSON.parse(this.store.storage()?.getItem(this.suggestionKey) ?? '[]');
      if (Array.isArray(saved)) this.reviewed = new Set(saved);
    } catch { /* Review still works for this visit. */ }

    this.dialog.addEventListener('cancel', (e) => {
      e.preventDefault();
      this.close();
    });
    $('place-close').addEventListener('click', () => this.close());
    for (const id of ['open-search', 'pause-search']) $(id).addEventListener('click', () => this.openSearch());
    for (const id of ['open-editor', 'pause-editor']) $(id).addEventListener('click', () => this.openEditor());
    for (const [id, jump] of [['search-route', false], ['search-jump', true], ['poi-route', false], ['poi-jump', true]]) {
      $(id).addEventListener('click', () => this.go(this.mode === 'info' ? this.poi : this.results[this.selected]?.poi, jump));
    }
    for (const id of ['search-lift', 'poi-lift']) {
      $(id).addEventListener('click', () => {
        const goal = this.mode === 'info' ? this.poi : this.results[this.selected]?.poi;
        if (!goal) return;
        this.close(true);
        this.wayfinding.viaLift(goal).catch(() => {
          this.wayfinding.clear();
          this.openInfo(goal);
          this.status('Could not check both lift stops. Try Directions.');
        });
      });
    }
    this.wayfinding.onTransfer = (leg) => this.openTransfer(leg);
    $('poi-link').addEventListener('click', () => this.copyLink(this.poi));
    $('poi-qr').addEventListener('click', () => this.toggleQr(this.poi));
    $('place-photo').onload = () => { $('place-photo').hidden = false; };
    this.query.addEventListener('input', () => this.renderSearch());
    this.query.addEventListener('keydown', (e) => {
      if (e.isComposing || !this.results.length) return;
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        const next = this.selected + (e.key === 'ArrowDown' ? 1 : -1);
        this.selectResult(Math.max(0, Math.min(this.results.length - 1, next)), true);
      } else if (e.key === 'Enter') {
        e.preventDefault();
        this.go(this.results[this.selected].poi, false);
      }
    });

    $('poi-new').addEventListener('click', () => this.editPoi({
      id: newId(), name: '', category: 'room', aliases: [], ...this.wayfinding.atFeet(),
    }, true));
    this.select.addEventListener('change', () => this.editPoi(this.store.list().find((p) => p.id === this.select.value)));
    $('poi-move').addEventListener('click', () => this.place(this.wayfinding.atFeet()));
    $('poi-aim-move').addEventListener('click', () => this.place(this.aim));
    $('poi-form').addEventListener('submit', (e) => {
      e.preventDefault();
      this.savePoi();
    });
    $('poi-delete').addEventListener('click', () => {
      if (!this.draft) return;
      this.store.remove(this.draft.id);
      this.refreshEditor();
      this.status('POI deleted.');
    });
    $('poi-add-names').addEventListener('click', () => this.pasteNames());
    $('poi-import').addEventListener('click', () => $('poi-file').click());
    $('poi-file').addEventListener('change', async (e) => {
      const [file] = e.target.files;
      e.target.value = '';
      if (!file) return;
      try {
        this.store.import(await file.text());
        this.refreshEditor();
        this.status('Imported places.');
      } catch {
        this.status('Could not import this file. Choose a valid pois.json with unique IDs.');
      }
    });
    $('poi-export').addEventListener('click', () => {
      const link = document.createElement('a');
      link.href = URL.createObjectURL(new Blob([this.store.export()], { type: 'application/json' }));
      link.download = 'pois.json';
      link.click();
      setTimeout(() => URL.revokeObjectURL(link.href), 1000);
    });
  }

  get open() { return this.dialog.open; }

  show(mode, title) {
    this.mode = mode;
    $('place-title').textContent = title;
    for (const panel of ['search', 'info', 'edit', 'transfer']) $(`place-${panel}`).hidden = panel !== mode;
    this.status('');
    if (!this.open) {
      // Make the dialog active before exiting pointer lock.
      this.dialog.showModal();
      this.suspend();
    }
  }

  close(play = false) {
    if (!this.open) return;
    this.dialog.close();
    if (play) this.resume();
    else this.dismiss();
  }

  status(message) {
    $('place-status').textContent = message;
    $('place-status').hidden = !message;
  }

  openSearch() {
    this.show('search', 'Search places');
    this.query.value = '';
    this.renderSearch();
    this.query.focus();
  }

  openInfo(poi) {
    this.poi = poi;
    const player = this.wayfinding.player.pos;
    const [x, y, z] = poi.position;
    const distance = metres(Math.hypot(x - player.x, y - player.y, z - player.z));
    const floor = this.wayfinding.floorName(poi.floor);
    this.show('info', poi.name);
    $('place-meta').textContent = `${poi.category} · ${floor} · ${distance}`;
    const photo = $('place-photo');
    const src = placePhoto(this.store.sceneId, poi.photo);
    photo.hidden = true;
    photo.alt = poi.name;
    if (src) photo.src = src;
    else photo.removeAttribute('src');
    const shareable = this.store.isPublished(poi.id);
    $('poi-qr').hidden = !shareable || !canShareQr(location);
    $('place-qr').hidden = true;
    $('poi-qr').setAttribute('aria-expanded', 'false');
    $('poi-link').disabled = !shareable;
    $('poi-link').title = shareable ? '' : 'Only published places can be shared. Export and publish pois.json first.';
    $('poi-lift').hidden = !this.wayfinding.liftsTo(poi).length;
    $('poi-route').focus();
  }

  async toggleQr(poi) {
    const panel = $('place-qr');
    if (panel.hidden) {
      try {
        const { renderSVG } = await import('uqr');
        if (!this.open || this.mode !== 'info' || this.poi !== poi) return;
        const link = placeLink(location.href, this.store.sceneId, poi.id);
        const svg = renderSVG(link, { border: 4, ecc: 'M' });
        panel.querySelector('img').src = `data:image/svg+xml,${encodeURIComponent(svg)}`;
      } catch {
        this.status('Could not show a QR code. Use Copy link instead.');
        return;
      }
    }
    panel.hidden = !panel.hidden;
    $('poi-qr').setAttribute('aria-expanded', String(!panel.hidden));
  }

  /** Copy a link that opens this scene with directions to the place. */
  async copyLink(poi) {
    if (!poi) return;
    const url = placeLink(location.href, this.store.sceneId, poi.id);
    try {
      await navigator.clipboard.writeText(url);
      this.status('Link copied. It opens this place with directions from the entrance.');
    } catch {
      this.status(`Copy this link: ${url}`);
    }
  }

  renderSearch() {
    const { placed, floors, player } = this.wayfinding;
    this.results = searchPois(placed, this.query.value, floors, player.pos);
    this.resultsEl.replaceChildren(...this.results.map(({ poi, floor, distance }, i) => {
      const option = document.createElement('div');
      option.id = `place-result-${i}`;
      option.setAttribute('role', 'option');
      const name = document.createElement('strong');
      name.textContent = poi.name;
      const meta = document.createElement('small');
      meta.textContent = `${poi.category} · ${floor} · ${metres(distance)}`;
      option.append(name, meta);
      option.addEventListener('click', () => {
        this.selectResult(i);
        this.query.focus();
      });
      return option;
    }));
    $('place-empty').hidden = this.results.length > 0;
    $('search-route').disabled = $('search-jump').disabled = this.results.length === 0;
    this.selectResult(this.results.length ? 0 : -1);
    this.resultsEl.scrollTop = 0;
  }

  selectResult(index, scroll = false) {
    this.selected = index;
    $('search-lift').hidden = !this.wayfinding.liftsTo(this.results[index]?.poi).length;
    for (const [i, row] of [...this.resultsEl.children].entries()) {
      row.setAttribute('aria-selected', String(i === index));
    }
    const row = this.resultsEl.children[index];
    if (row) this.query.setAttribute('aria-activedescendant', row.id);
    else this.query.removeAttribute('aria-activedescendant');
    if (scroll) row?.scrollIntoView({ block: 'nearest' });
  }

  go(poi, jump) {
    if (!poi) return;
    if (jump && !this.wayfinding.jump(poi)) {
      this.status('There is nowhere to stand near this place on its floor.');
      return;
    }
    this.close(true);
    if (!jump) this.wayfinding.directions(poi);
  }

  openTransfer(leg) {
    this.show('transfer', leg.instruction);
    $('transfer-note').textContent = leg.href
      ? 'This passage is outside the captured area. Open the next scene when you reach its entrance.'
      : `Continue from the lift exit toward ${leg.goal.name}. If using AR, align again on that floor.`;
    const button = $('transfer-continue');
    button.textContent = leg.label;
    button.onclick = () => {
      if (leg.href) return location.assign(leg.href);
      if (!this.wayfinding.player.teleport(...leg.exit.position)) {
        this.status('The lift exit is blocked. Try another route.');
        return;
      }
      this.close(true);
      this.wayfinding.directions(leg.goal);
    };
    button.focus();
  }

  openEditor() {
    this.aim = this.wayfinding.crosshairFloor();
    $('poi-aim-move').disabled = !this.aim;
    $('poi-aim-move').title = this.aim ? '' : 'Look down at a nearby floor before opening Edit places';
    this.show('edit', 'Edit places');
    this.refreshEditor();
    $('poi-new').focus();
  }

  refreshEditor(id) {
    this.wayfinding.refreshPois();
    this.onPlacesChanged();
    const items = this.store.list().sort((a, b) =>
      Number(Boolean(a.position)) - Number(Boolean(b.position)) || a.name.localeCompare(b.name));
    const options = items.map((p) => new Option(
      `${p.name} (${p.position ? this.wayfinding.floorName(p.floor) : 'Unplaced'})`, p.id));
    this.select.replaceChildren(new Option('Select a place', ''), ...options);
    this.editPoi(items.find((p) => p.id === id));
    this.renderPlanChecks(items);
    this.renderMissingNames();
    this.renderSuggestions(items);
  }

  setPlaceNames(items) {
    this.placeNames = items.filter((p) => typeof p?.name === 'string' && p.name.trim() &&
      Number.isInteger(p.floor) && this.wayfinding.floors[p.floor]);
    if (this.open && this.mode === 'edit') this.renderMissingNames();
  }

  renderMissingNames() {
    const key = ({ floor, name }) => `${floor}:${name.trim().toLowerCase().replace(/\s+/g, ' ')}`;
    const placed = new Map();
    for (const id of this.wayfinding.placed.map(key)) placed.set(id, (placed.get(id) ?? 0) + 1);
    const missing = this.placeNames.filter((p) => {
      const id = key(p);
      if (!placed.get(id)) return true;
      placed.set(id, placed.get(id) - 1);
      return false;
    });
    const panel = $('poi-missing');
    panel.hidden = !missing.length;
    panel.querySelector('summary').textContent = `Still to place (${missing.length})`;
    panel.querySelector('ul').replaceChildren(...missing.map(({ name, floor }) => {
      const item = document.createElement('li');
      item.textContent = `${name} · ${this.wayfinding.floorName(floor)}`;
      return item;
    }));
  }

  setSuggestions(items) {
    this.suggestions = Array.isArray(items)
      ? items.filter((p) => validPoi(p) && p.position && this.wayfinding.floors[p.floor])
      : [];
    if (this.open && this.mode === 'edit') this.renderSuggestions(this.store.list());
  }

  renderSuggestions(items) {
    const section = $('poi-suggestions');
    const list = $('poi-suggestion-list');
    const ready = this.suggestions.filter((p) => !this.reviewed.has(p.id) && !items.some((existing) =>
      existing.id === p.id || (existing.position && existing.floor === p.floor &&
      existing.name.toLowerCase() === p.name.toLowerCase() &&
      Math.hypot(existing.position[0] - p.position[0], existing.position[2] - p.position[2]) < 1)));
    list.replaceChildren(...ready.map(({ id, name, category, aliases, position, floor, source, thumbnail }) => {
      const captureMark = source === 'capture_mark';
      const row = document.createElement('li');
      const label = document.createElement('button');
      label.type = 'button';
      label.className = 'suggestion-location';
      label.textContent = `${name} · ${this.wayfinding.floorName(floor)}`;
      label.title = 'Visit this spot';
      label.addEventListener('click', () => this.go({ position, floor }, true));
      const accept = document.createElement('button');
      const dismiss = document.createElement('button');
      accept.type = dismiss.type = 'button';
      accept.textContent = captureMark ? 'Name place' : 'Accept';
      dismiss.textContent = 'Dismiss';
      accept.setAttribute('aria-label', captureMark ? `Name ${name.toLowerCase()}` : `Accept ${name}`);
      dismiss.setAttribute('aria-label', `Dismiss ${name}`);
      accept.addEventListener('click', () => {
        if (captureMark) {
          this.editPoi({ id, name: '', category, aliases, position, floor }, true);
          return;
        }
        const matching = this.store.list().filter((p) => !p.position && p.name.toLowerCase() === name.toLowerCase());
        const placeId = matching.length === 1 ? matching[0].id : id;
        this.store.put({ id: placeId, name, category, aliases, position, floor });
        this.reviewSuggestion(id);
        this.refreshEditor(placeId);
        this.select.focus();
        this.status(`Added ${name}.`);
      });
      dismiss.addEventListener('click', () => {
        this.reviewSuggestion(id);
        this.renderSuggestions(this.store.list());
        (list.querySelector('button') ?? this.select).focus();
      });
      if (captureMark && typeof thumbnail === 'string' && thumbnail.startsWith('data:image/jpeg;base64,')) {
        const image = document.createElement('img');
        image.src = thumbnail;
        image.alt = 'Frame at the place mark';
        image.loading = 'lazy';
        row.append(image);
      }
      row.append(label, accept, dismiss);
      return row;
    }));
    section.hidden = ready.length === 0;
  }

  reviewSuggestion(id) {
    this.reviewed.add(id);
    try {
      this.store.storage()?.setItem(this.suggestionKey, JSON.stringify([...this.reviewed]));
    } catch { /* Keep the review for this visit. */ }
  }

  setPlanChecks(ids) {
    this.planChecks = new Set(ids);
    if (this.open && this.mode === 'edit') this.renderPlanChecks(this.store.list());
  }

  renderPlanChecks(items) {
    const list = $('poi-plan-checks');
    list.replaceChildren(...items.filter((poi) => this.planChecks.has(poi.id)).map((poi) => {
      const row = document.createElement('li');
      const check = document.createElement('button');
      check.type = 'button';
      check.textContent = `Check: ${poi.name} may be off`;
      check.addEventListener('click', () => {
        this.editPoi(poi);
        this.select.focus();
      });
      row.append(check);
      return row;
    }));
    list.hidden = !list.childElementCount;
  }

  editPoi(poi, isNew = false) {
    this.status('');
    this.draft = poi ? { ...poi } : null;
    this.select.value = isNew ? '' : poi?.id ?? '';
    $('poi-form').hidden = !poi;
    $('poi-delete').hidden = isNew;
    if (!poi) return;
    $('poi-name').value = poi.name;
    $('poi-name').setCustomValidity('');
    $('poi-category').value = poi.category;
    $('poi-aliases').value = poi.aliases.join(', ');
    this.updateLocation();
    if (isNew) $('poi-name').focus();
  }

  place(at) {
    if (!at || !this.draft) return;
    Object.assign(this.draft, at);
    this.updateLocation();
    this.status('Save to keep this location.');
  }

  updateLocation() {
    const { position, floor } = this.draft;
    $('poi-location').textContent = position
      ? `${this.wayfinding.floorName(floor)} · ${position[0].toFixed(2)}, ${position[2].toFixed(2)} m`
      : 'Unplaced';
  }

  savePoi() {
    const name = $('poi-name').value.trim();
    if (!name) {
      this.status('Enter a place name.');
      $('poi-name').focus();
      return;
    }
    this.store.put({
      ...this.draft,
      name,
      category: $('poi-category').value,
      aliases: $('poi-aliases').value.split(',').map((a) => a.trim()).filter(Boolean),
    });
    this.refreshEditor(this.draft.id);
    this.status('POI saved.');
  }

  pasteNames() {
    const input = $('poi-names');
    const names = input.value.split(/\r?\n/).map((s) => s.trim()).filter(Boolean);
    if (!names.length) return;
    const pois = names.map((name) => ({ id: newId(), name, category: 'room', aliases: [], position: null, floor: null }));
    this.store.putAll(pois);
    input.value = '';
    this.refreshEditor(pois[0].id);
    this.status(`Added ${names.length} unplaced ${names.length === 1 ? 'name' : 'names'}.`);
  }
}
