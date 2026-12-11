#!/usr/bin/env bash
# Namma Space: phone videos and a taped survey in, a walkable web scene out. One command, any Linux GPU machine.
#
#   bash namma.sh                                # input/videos + input/measurements.json, scene id "venue"
#   bash namma.sh VIDEOS_DIR MEASUREMENTS.json --id techfest --name "Techfest venue"
#   bash namma.sh VIDEOS_DIR MEASUREMENTS.json --plan plan.json
#   bash namma.sh VIDEOS_DIR MEASUREMENTS.json --check   # 10-20 min: which parts to film again
#
# Anything after the two paths goes to pipeline/run.py (see README.md). Running the same command again
# carries on where it stopped. Output: output/site (open with bash namma.sh --serve), output/work/<id>/report.json,
# and the full log in output/namma.log.
#
# The pipeline runs in a container so that nothing on the machine matters except the NVIDIA driver:
#   1. Apptainer or Singularity with namma.sif beside this script (or NAMMA_SIF=path): used as is.
#   2. Apptainer without the image: built from setup/namma.def (about an hour, needs internet).
#   3. Docker with the NVIDIA toolkit: image namma-space (loaded from namma-image.tar.gz if present, else built).
# NAMMA_RUNTIME=apptainer|docker forces one. Exit codes are run.py's (README.md, "Exit codes").
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$ROOT/output"
mkdir -p "$OUT"
LOG="$OUT/namma.log"
say() { echo "[namma $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }
die() { say "STOP: $*"; exit "${2:-1}"; }

if [ "${1:-}" = "--serve" ]; then
  [ -f "$OUT/site/index.html" ] || die "no output/site yet; run the pipeline first"
  port="${2:-8080}"
  say "Viewer at http://$(hostname -I 2>/dev/null | awk '{print $1}'):$port/ (Ctrl+C to stop)"
  exec python3 -m http.server "$port" --directory "$OUT/site"
fi

VIDEOS="$ROOT/input/videos"; MEAS="$ROOT/input/measurements.json"
if [ $# -ge 2 ] && [ "${1#--}" = "$1" ] && [ "${2#--}" = "$2" ]; then VIDEOS="$1"; MEAS="$2"; shift 2; fi
ID=venue; NAME=""; CHECK=0; PLAN=""; NAMES=""; PASS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --id) ID="$2"; shift 2 ;;
    --name) NAME="$2"; shift 2 ;;
    --plan) [ $# -ge 2 ] || die "--plan needs a path" 2; PLAN="$2"; shift 2 ;;
    --plan=*) PLAN="${1#--plan=}"; shift ;;
    --names) [ $# -ge 2 ] || die "--names needs a path" 2; NAMES="$2"; shift 2 ;;
    --names=*) NAMES="${1#--names=}"; shift ;;
    --check) CHECK=1; PASS+=("$1"); shift ;;
    *) PASS+=("$1"); shift ;;
  esac
done
[ -n "$NAME" ] || NAME="$ID"
# The capture cannot be filmed again once the build runs, so a full build always ends with a scene: mapping
# is still retried, and report.json lists any check that failed. NAMMA_STRICT=1 stops at the checks instead.
if [ "$CHECK" -eq 0 ] && [ "${NAMMA_STRICT:-0}" != 1 ] && ! printf '%s\n' "${PASS[@]:-}" | grep -q -- '--publish-anyway'; then
  PASS+=(--publish-anyway)
fi
[ -d "$VIDEOS" ] || die "no videos folder at $VIDEOS" 2
[ -f "$MEAS" ] || die "no survey at $MEAS" 2
VIDEOS="$(cd "$VIDEOS" && pwd)"; MEAS="$(cd "$(dirname "$MEAS")" && pwd)/$(basename "$MEAS")"
n_videos=$(find "$VIDEOS" -maxdepth 1 -type f \( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.m4v' -o -iname '*.mkv' \) | wc -l)
[ "$n_videos" -gt 0 ] || die "no videos (.mp4/.mov) in $VIDEOS" 2

say "=== Namma Space: $n_videos videos from $VIDEOS, survey $MEAS, scene '$ID' ==="

# --- Machine check: what it has, and whether it is enough. ---
command -v nvidia-smi >/dev/null || die "no NVIDIA driver (nvidia-smi not found)"
gpu=$(nvidia-smi --query-gpu=name,memory.total,compute_cap,driver_version --format=csv,noheader,nounits | head -1)
say "GPU: $gpu ($(nvidia-smi -L | wc -l) in all; the pipeline uses one)"
IFS=, read -r g_name g_mem g_cap g_drv <<<"$gpu"
g_cap=${g_cap// /}; g_mem=${g_mem// /}; g_drv=${g_drv// /}
awk "BEGIN{exit !($g_cap >= 7.5)}" || die "GPU compute capability $g_cap; the image needs 7.5 or newer (T4, A100, H100, RTX 20xx and later)"
[ "${g_drv%%.*}" -ge 570 ] || say "WARNING: driver $g_drv; CUDA 12.8 needs 570 or newer"
free_gb=$(df -Pk "$OUT" | awk 'NR==2{print int($4/1048576)}')
say "CPU: $(nproc) cores, RAM: $(free -g | awk '/Mem:/{print $2}') GB, free disk under output/: $free_gb GB"
[ "$free_gb" -ge 40 ] || die "only $free_gb GB free under $OUT; about 40 GB is needed"
# Gaussian budget by GPU memory: 1.5M is tested on 24 GB (RTX 5090 32 GB), 400k on 6 GB.
if ! printf '%s\n' "${PASS[@]:-}" | grep -q -- '--cap-max'; then
  if [ "$g_mem" -lt 12000 ]; then PASS+=(--cap-max 400000)
  elif [ "$g_mem" -lt 20000 ]; then PASS+=(--cap-max 1000000); fi
fi

# --- Container. ---
SIF="${NAMMA_SIF:-$ROOT/namma.sif}"
APPT=$(command -v apptainer || command -v singularity || true)
RUNTIME="${NAMMA_RUNTIME:-}"
if [ -z "$RUNTIME" ]; then
  if [ -n "$APPT" ]; then RUNTIME=apptainer
  elif command -v docker >/dev/null && docker info >/dev/null 2>&1; then RUNTIME=docker
  else die "neither Apptainer/Singularity nor a working Docker found; install one (see README.md, Machine)"; fi
fi
bind_dirs=("$ROOT" "$VIDEOS" "$(dirname "$MEAS")")
if [ -n "$PLAN" ]; then
  case "$PLAN" in /*) ;; *) PLAN="$PWD/$PLAN" ;; esac
  if [ -f "$PLAN" ]; then
    plan_dir="$(cd "$(dirname "$PLAN")" && pwd)"
    PLAN="$plan_dir/$(basename "$PLAN")"
    bind_dirs+=("$plan_dir")
  fi
  PASS+=(--plan "$PLAN")
fi
if [ -n "$NAMES" ]; then
  case "$NAMES" in /*) ;; *) NAMES="$PWD/$NAMES" ;; esac
  if [ -f "$NAMES" ]; then
    names_dir="$(cd "$(dirname "$NAMES")" && pwd)"
    NAMES="$names_dir/$(basename "$NAMES")"
    bind_dirs+=("$names_dir")
  fi
  PASS+=(--names "$NAMES")
fi
mapfile -t binds < <(printf '%s\n' "${bind_dirs[@]}" | sort -u)
if [ "$RUNTIME" = apptainer ]; then
  [ -n "$APPT" ] || die "NAMMA_RUNTIME=apptainer but apptainer is not installed"
  if [ ! -f "$SIF" ]; then
    say "No image at $SIF: building it from setup/namma.def (about an hour, needs internet)"
    (cd "$ROOT" && "$APPT" build --fakeroot "$SIF" setup/namma.def) >>"$LOG" 2>&1 \
      || (cd "$ROOT" && "$APPT" build "$SIF" setup/namma.def) >>"$LOG" 2>&1 \
      || die "image build failed; see $LOG"
  fi
  X=("$APPT" exec --nv --cleanenv --env "NAMMA_WORK=$OUT/cache")
  for b in "${binds[@]}"; do X+=(--bind "$b"); done
  X+=("$SIF")
else
  if ! docker image inspect namma-space >/dev/null 2>&1; then
    if [ -f "$ROOT/namma-image.tar.gz" ]; then say "Loading the image"; docker load -i "$ROOT/namma-image.tar.gz" >>"$LOG" 2>&1 || die "docker load failed"
    else say "Building the Docker image (about an hour, needs internet)"; docker build -f "$ROOT/setup/Dockerfile" -t namma-space "$ROOT" >>"$LOG" 2>&1 || die "docker build failed; see $LOG"; fi
  fi
  X=(docker run --rm --gpus all --shm-size=16g -u "$(id -u):$(id -g)" -e HOME=/tmp -e "NAMMA_WORK=$OUT/cache" -w "$ROOT")
  for b in "${binds[@]}"; do X+=(-v "$b:$b"); done
  X+=(namma-space)
fi
"${X[@]}" python -c "import torch, gsplat, pycolmap; assert torch.cuda.is_available(), 'no GPU inside the container'; print('container ok:', torch.cuda.get_device_name(0))" 2>&1 | tee -a "$LOG" \
  | grep -q "container ok" || die "the container cannot use the GPU; see $LOG"

# --- Pipeline. ---
WORK="$OUT/work/$ID"
mkdir -p "$WORK"
say "Running the pipeline (log: $LOG; run again to resume)"
t0=$(date +%s)
"${X[@]}" python "$ROOT/pipeline/run.py" "$VIDEOS" --measurements "$MEAS" --id "$ID" --name "$NAME" --work "$WORK" "${PASS[@]}" 2>&1 | tee -a "$LOG"
code=${PIPESTATUS[0]}
say "Pipeline finished with code $code after $(( ($(date +%s) - t0) / 60 )) min"
[ "$code" -eq 0 ] || exit "$code"
[ "$CHECK" -eq 1 ] && exit 0

# --- The viewer, ready to serve: the built app plus this scene. ---
rm -rf "$OUT/site"; cp -r "$ROOT/viewer/dist" "$OUT/site"
mkdir -p "$OUT/site/scenes"
cp -r "$ROOT/viewer/public/scenes/$ID" "$OUT/site/scenes/$ID"
printf '[{"id": "%s", "name": "%s"}]\n' "$ID" "$NAME" > "$OUT/site/scenes/index.json"
say "Scene ready: output/site (bash namma.sh --serve, then open /?scene=$ID). Report: output/work/$ID/report.json"
