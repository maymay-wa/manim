#!/usr/bin/env bash
# render.sh — drive a Manim render and surface a frame an agent can look at.
#
# Usage:
#   render.sh <scene_file.py> <SceneName> [quality]   # render video, extract thumb
#   render.sh -s <scene_file.py> <SceneName> [quality] # render last frame (PNG only)
#   render.sh doctor                                   # check the toolchain
#
# quality is one of: l (480p15, default), m (720p30), h (1080p60), k (4k).
# Output paths are printed at the end. For video, a *.thumb.png is written next
# to this script so you can Read it without scrubbing the mp4.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Walk up to the project root (the dir that owns .venv / media).
ROOT="$HERE"
while [ "$ROOT" != "/" ] && [ ! -d "$ROOT/.venv" ]; do ROOT="$(dirname "$ROOT")"; done
MANIM="$ROOT/.venv/bin/manim"

# LaTeX (TinyTeX) is NOT on the default PATH for non-login shells. Add both the
# TinyTeX user install and the system BasicTeX location, plus brew for ffmpeg.
export PATH="$HOME/Library/TinyTeX/bin/universal-darwin:/Library/TeX/texbin:/opt/homebrew/bin:$PATH"

doctor() {
  echo "root:   $ROOT"
  echo -n "manim:  "; "$MANIM" --version 2>/dev/null | head -1 || echo "MISSING"
  echo -n "ffmpeg: "; command -v ffmpeg >/dev/null && ffmpeg -version | head -1 || echo "MISSING (apt/brew install ffmpeg)"
  echo -n "latex:  "; command -v latex  >/dev/null && latex --version | head -1 || echo "MISSING — MathTex/Tex will crash. Install BasicTeX (see SKILL.md)."
  echo -n "dvisvgm:"; command -v dvisvgm >/dev/null && dvisvgm --version | head -1 || echo " MISSING — needed alongside latex."
  exit 0
}

# build_sheet <video> <out.png> — tile frames sampled across the whole scene into one
# PNG (a "contact sheet"), so a reviewer can judge MOTION (overlap mid-animation, things
# moving too fast, elements that never resolve), not just the final frame.
build_sheet() {
  local vid="$1" out="$2" dur n cols rows fps
  dur="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$vid" 2>/dev/null || echo 0)"
  read -r n cols rows fps < <(python3 -c "
import math
d=float('${dur}') or 1.0
n=max(1,min(30,math.ceil(d/0.75)))      # ~one frame per 0.75s, capped
cols=math.ceil(math.sqrt(n)); rows=math.ceil(n/cols)
print(n, cols, rows, round(n/d,4) if d>0 else 1)
")
  # Slight fps bump so tile always collects a full cols*rows grid; fall back to one frame.
  ffmpeg -y -i "$vid" -vf "fps=${fps},scale=360:-1,tile=${cols}x${rows}" -frames:v 1 "$out" >/dev/null 2>&1 \
    || ffmpeg -y -sseof -0.5 -i "$vid" -frames:v 1 "$out" >/dev/null 2>&1
}

# sheet <video> <out.png>  — standalone contact-sheet builder.
if [ "${1:-}" = "sheet" ]; then
  shift; build_sheet "${1:?need video}" "${2:?need out png}"; echo "SHEET: $2"; exit 0
fi

[ "${1:-}" = "doctor" ] && doctor

# concat <outname> <Scene1> <Scene2> ...  -> stitch each scene's latest mp4 into
# media/videos/<outname>.mp4. Scenes must be rendered at the SAME quality first
# (the concat demuxer needs matching codec/resolution). This is how a ~3-minute
# video gets assembled from several short Scene classes.
if [ "${1:-}" = "concat" ]; then
  shift
  OUT="$ROOT/media/videos/${1:?need an output name}.mp4"; shift
  LIST="$(mktemp)"
  for s in "$@"; do
    f="$(find "$ROOT/media/videos" -path "*/${s}.mp4" ! -path "*partial_movie_files*" -print0 | xargs -0 ls -t | head -1)"
    [ -z "$f" ] && { echo "ERROR: no render found for scene '$s' — render it first."; rm -f "$LIST"; exit 1; }
    echo "file '$f'" >> "$LIST"
  done
  ffmpeg -y -f concat -safe 0 -i "$LIST" -c copy "$OUT" >/dev/null 2>&1
  rm -f "$LIST"
  echo "CONCAT: $OUT"
  exit 0
fi

# mux <scene_video.mp4> <audio.wav> <outname> -> lay narration over a scene.
# Pads the shorter stream so narration always fits: video freezes its last frame
# to cover trailing audio; audio gets trailing silence to cover trailing video.
# Writes media/videos/<outname>.mp4 (h264+aac) so `concat` can stitch them.
if [ "${1:-}" = "mux" ]; then
  shift
  VID="${1:?need scene video}"; AUD="${2:?need audio wav}"; OUTNAME="${3:?need out name}"
  OUT="$ROOT/media/videos/${OUTNAME}.mp4"
  vd="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VID")"
  ad="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$AUD")"
  T="$(python3 -c "print(round(max($vd,$ad)+0.15,3))")"
  ffmpeg -y -i "$VID" -i "$AUD" -filter_complex \
    "[0:v]tpad=stop_mode=clone:stop_duration=${T},trim=duration=${T},setpts=PTS-STARTPTS[v];[1:a]apad,atrim=duration=${T},asetpts=PTS-STARTPTS[a]" \
    -map "[v]" -map "[a]" -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart \
    "$OUT" >/dev/null 2>&1
  echo "MUX: $OUT  (v=${vd}s a=${ad}s -> ${T}s)"
  exit 0
fi

STILL=0
if [ "${1:-}" = "-s" ]; then STILL=1; shift; fi

FILE="${1:?need a scene file}"
SCENE="${2:?need a SceneName}"
Q="${3:-l}"

cd "$ROOT"
if [ "$STILL" = "1" ]; then
  "$MANIM" -s -q"$Q" "$FILE" "$SCENE"
  OUT="$(find "$ROOT/media/images" -name "${SCENE}_*.png" -print0 | xargs -0 ls -t | head -1)"
  echo "STILL: $OUT"
  exit 0
fi

"$MANIM" -q"$Q" "$FILE" "$SCENE"
OUT="$(find "$ROOT/media/videos" -path "*/${SCENE}.mp4" ! -path "*partial_movie_files*" -print0 | xargs -0 ls -t | head -1)"
THUMB="$HERE/${SCENE}.thumb.png"
# Grab a frame near the end (the "resolved" state of the animation).
ffmpeg -y -sseof -0.5 -i "$OUT" -frames:v 1 "$THUMB" >/dev/null 2>&1 || \
  ffmpeg -y -i "$OUT" -frames:v 1 "$THUMB" >/dev/null 2>&1
SHEET="$HERE/${SCENE}.sheet.png"
build_sheet "$OUT" "$SHEET"
echo "VIDEO: $OUT"
echo "THUMB: $THUMB"
echo "SHEET: $SHEET"
