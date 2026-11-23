#!/usr/bin/env bash
# Run once on the old native Ubuntu install (boot into it). Shares what only lives on that partition,
# as release assets on the private repo, so the Windows/WSL2 side can download it:
#   scenes-floors-1113 : the per-floor scenes of 13 Nov (and the joined scene if present), one zip each
#   photos-hostel1     : the 640 hostel photos, in two zips
# The laptop's system disk holds both Windows and this partition, so WSL2 cannot mount it.
#
#   cd ~/namma/namma-space && git fetch origin round2
#   git show origin/round2:setup/share_from_ubuntu.sh > /tmp/share.sh && bash /tmp/share.sh
set -euo pipefail

REPO_GH=mcarkade/namma-space
PHOTOS="${PHOTOS:-$HOME/Downloads/NammaPhotoCapture}"
SCENES="${SCENES:-$HOME/namma/namma-space/viewer/public/scenes}"
OUT="${OUT:-$HOME/namma/share}"
mkdir -p "$OUT"

echo "== What is here =="
[ -d "$PHOTOS" ] || { echo "No photo folder at $PHOTOS. Set PHOTOS=/path and run again."; exit 1; }
n=$(find "$PHOTOS" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.heic' \) | wc -l)
echo "Photos: $n in $PHOTOS ($(du -sh "$PHOTOS" | cut -f1))"
ls "$SCENES"
scene_ids=()
for d in "$SCENES"/*/; do
  id=$(basename "$d")
  case "$id" in test-house|drjohnson|sample) continue ;; esac
  [ -f "$d/manifest.json" ] && scene_ids+=("$id") && echo "Scene: $id ($(du -sh "$d" | cut -f1))"
done
[ ${#scene_ids[@]} -gt 0 ] || { echo "No hostel scenes found in $SCENES. Set SCENES=/path and run again."; exit 1; }

echo "== Zipping into $OUT =="
for id in "${scene_ids[@]}"; do
  [ -f "$OUT/$id.zip" ] || (cd "$SCENES" && python3 -m zipfile -c "$OUT/$id.zip" "$id")
done
mapfile -t files < <(find "$PHOTOS" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.heic' \) -printf '%f\n' | sort -V)
half=$(( (${#files[@]} + 1) / 2 ))
for part in 1 2; do
  z="$OUT/hostel1_photos_part$part.zip"
  [ -f "$z" ] && continue
  if [ $part = 1 ]; then sel=("${files[@]:0:$half}"); else sel=("${files[@]:$half}"); fi
  (cd "$PHOTOS" && python3 -m zipfile -c "$z" "${sel[@]}")
done
ls -lh "$OUT"
(cd "$OUT" && sha256sum *.zip > SHA256SUMS.txt)

echo "== Uploading as release assets =="
if ! command -v gh >/dev/null || ! gh auth status >/dev/null 2>&1; then
  echo "GitHub CLI is missing or not logged in. Either run 'gh auth login' and run this again,"
  echo "or copy the folder $OUT to the USB stick and bring it to Windows."
  exit 1
fi
up() {   # release, notes, files...
  local rel=$1 notes=$2; shift 2
  if gh release view "$rel" --repo "$REPO_GH" >/dev/null 2>&1; then
    gh release upload "$rel" "$@" --repo "$REPO_GH" --clobber
  else
    gh release create "$rel" "$@" --repo "$REPO_GH" --target round2 --title "$rel" --notes "$notes"
  fi
}
zips=()
for id in "${scene_ids[@]}"; do zips+=("$OUT/$id.zip"); done
up scenes-floors-1113 "Per-floor hostel scenes built 13 Nov (viewer/public/scenes/<id>/ zipped). Floor A 23.27, floor B 25.96 held-out PSNR at 30k. See u_instinct11-findings/findings.md." \
  "${zips[@]}"
up photos-hostel1 "The 640 hostel photos of the first capture (iPhone, 0.5x), original files, in two zips by file order. SHA256SUMS.txt lists checksums." \
  "$OUT/hostel1_photos_part1.zip" "$OUT/hostel1_photos_part2.zip" "$OUT/SHA256SUMS.txt"
echo "Done. Boot back into Windows."
