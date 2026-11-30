// Render evenly spaced points of the filmed path (tour.json), looking where the camera looked,
// at one or more near-plane distances, and write contact sheets (8 points per sheet).
// Usage: node path_views.cjs <built viewer dist with scenes/> <out dir> <path to playwright> [nears=0.05,0.4] [points=24]
// The dist's scenes/index.json must list the scene first.
const fs = require('node:fs/promises');
const http = require('node:http');
const path = require('node:path');
const { chromium } = require(process.argv[4]);
const dist = path.resolve(process.argv[2]);
const out = path.resolve(process.argv[3]);
const nears = (process.argv[5] ?? '0.05,0.4').split(',').map(Number);
const N = Number(process.argv[6] ?? 24);
const mime = {'.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.json':'application/json', '.png':'image/png'};
const server = http.createServer(async (req, res) => {
  const name = new URL(req.url, 'http://localhost').pathname;
  const file = path.resolve(dist, '.' + (name === '/' ? '/index.html' : name));
  if (!file.startsWith(dist + path.sep)) { res.writeHead(404).end(); return; }
  let body;
  try { body = await fs.readFile(file); } catch { res.writeHead(404).end(); return; }
  res.writeHead(200, {'content-type':mime[path.extname(file)] ?? 'application/octet-stream'}).end(body);
});
(async () => {
  await fs.mkdir(out, { recursive: true });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const browser = await chromium.launch({ channel: 'chrome', headless: true, args: ['--ignore-gpu-blocklist'] });
  try {
    const page = await browser.newPage({ viewport: { width: 800, height: 520 } });
    await page.goto('http://127.0.0.1:' + server.address().port + '/?debug=1&lock=0');
    await page.waitForFunction(() => window.__viewer?.state === 'menu', undefined, { timeout: 90_000 });
    await page.click('#start');
    await page.waitForFunction(() => window.__viewer?.state === 'playing');
    const tour = await page.evaluate(() => fetch(__viewer.manifest.base + '/tour.json').then(r => r.json()));
    const pts = tour.points;
    const log = [];
    for (let k = 0; k < N; k++) {
      const i = Math.round((k + 0.5) * (pts.length - 1) / N);
      const [x, ey, z, yaw, pitch] = pts[i];
      for (const near of nears) {
        const r = await page.evaluate(async ([x, ey, z, yaw, pitch, near]) => {
          const { player, setLook, camera, meshes, minimap } = __viewer;
          camera.near = near; camera.updateProjectionMatrix();
          const ok = player.teleport(x, ey - player.eyeHeight, z);
          setLook(yaw, pitch);
          await new Promise(res => { let n = 0; const f = () => (++n > 3 ? res() : requestAnimationFrame(f)); requestAnimationFrame(f); });
          return { ok, pos: { ...player.pos } };
        }, [x, ey, z, yaw, pitch, near]);
        await page.waitForTimeout(500);
        const name = `p${String(k).padStart(2, '0')}_near${near}.png`;
        await page.screenshot({ path: path.join(out, name) });
        log.push({ k, i, near, ok: r.ok, pos: r.pos, name });
      }
    }
    await fs.writeFile(path.join(out, 'log.json'), JSON.stringify(log, null, 1));
    // contact sheet: one row per path point, columns per near value
    const rows = [...new Set(log.map(l => l.k))].map(k => '<tr>' + log.filter(l => l.k === k).map(l => `<td><img src="file:///${path.join(out, l.name).replace(/\\/g, '/')}"><br>p${k} near ${l.near}</td>`).join('') + '</tr>').join('');
    const html = `<html><body style="background:#000;color:#ff0;font:12px sans-serif;margin:0"><table>${rows}</table><style>img{width:300px}</style></body></html>`;
    const hp = path.join(out, 'sheet.html');
    await fs.writeFile(hp, html);
    const sp = await browser.newPage({ viewport: { width: 640, height: 400 } });
    await sp.goto('file:///' + hp.replace(/\\/g, '/'));
    for (let part = 0; part < Math.ceil(N / 8); part++) {
      await sp.evaluate(([a, b]) => document.querySelectorAll('tr').forEach((tr, j) => tr.style.display = (j >= a && j < b) ? '' : 'none'), [part * 8, part * 8 + 8]);
      await sp.screenshot({ path: path.join(out, `sheet${part}.jpg`), fullPage: true, type: 'jpeg', quality: 80 });
    }
    console.log(log.filter(l => !l.ok).length, 'failed teleports of', log.length);
  } finally { await browser.close(); server.close(); }
})().catch(e => { console.error(e); process.exitCode = 1; });

