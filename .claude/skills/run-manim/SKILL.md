---
name: run-manim
description: Write a script/storyboard, then build, render, and preview Manim math-animation scenes. Use when asked to create, write, script, storyboard, build, run, render, or screenshot a Manim animation or math explainer video, or for guidance on Manim usage patterns and pedagogy.
---

This project authors **Manim Community (ManimCE v0.20)** math animations.
Scenes are Python files under `scenes/`; each `Scene` subclass renders to one
mp4. The full loop is **author a script → implement scenes → render → look at a
frame**, driven by
[.claude/skills/run-manim/render.sh](.claude/skills/run-manim/render.sh),
which renders a scene and writes a PNG thumbnail you can `Read`.

All paths below are relative to the project root (this directory). The skill
lives at `.claude/skills/run-manim/`.

## Authoring workflow (Phase 1 — do this before code)

For anything bigger than a quick one-off clip — especially a full explainer
video — **write the script first.** Run the **author agent**, whose role is
defined in [.claude/skills/run-manim/author.md](.claude/skills/run-manim/author.md):
it researches the cleanest intuition and produces `scenes/<slug>.script.md` (a
beat-by-beat storyboard) using
[.claude/skills/run-manim/script-template.md](.claude/skills/run-manim/script-template.md).

The author writes by the **Education by Example** method in
[.claude/skills/run-manim/director.md](.claude/skills/run-manim/director.md):
anchor every concept in one tangible visual puzzle, deconstruct it geometrically,
then generalize and formalize — structured as a 5-Act arc (Hook & Anchor →
Deconstruction → Limit/Generalize → Micro view → Synthesis). That guide is the
script-writer's brain; PATTERNS.md (below) is how the implementer turns it into
ManimCE code.

**Then, before any code, art-direct the look.** Run the **art director agent**
([.claude/skills/run-manim/art-director.md](.claude/skills/run-manim/art-director.md)):
it reads the author's script and produces an *Art Director's Brief*
(`scenes/<slug>.brief.md`, from
[.claude/skills/run-manim/brief-template.md](.claude/skills/run-manim/brief-template.md))
— the exact palette (hex), global aesthetic, the dim/focal-isolation plan, and
per-scene eye-direction and spatial-transformation choreography, plus
topic-specific "watch out" pitfalls. Division of labor: the author owns *what is
said and what happens*; the art director owns *how it looks and where the eye
goes*; the implementer builds from both.

- **Default length is ~3 minutes** (≈450 words narration at 150 wpm). A 3-min
  video is too long for one `Scene`; the author splits it into **5–8 short Scene
  classes**, which you render separately and stitch with `render.sh concat`.
- **How to invoke it:** spawn a subagent (Agent tool, `general-purpose`) with
  the body of `author.md` as its prompt and the topic appended. Or register it
  once as a first-class subagent: `cp
  .claude/skills/run-manim/author.md .claude/agents/manim-author.md` → then it's
  available as the `manim-author` agent type.
- The author hands back a Scene-class list. **Next, the art director** turns the
  script into `scenes/<slug>.brief.md` (the look + eye-choreography). **Then**
  Phase 2: implement `scenes/<slug>.py` (one class per scene) from *both* the
  script and the brief, following PATTERNS.md, and render.

Skip straight to rendering only for trivial single-shot clips.

**Before writing a scene, read
[.claude/skills/run-manim/PATTERNS.md](.claude/skills/run-manim/PATTERNS.md)** —
animation-verb choice, equation indexing/coloring, layout, ValueTracker, and
the anti-patterns that make math videos unreadable. The render mechanics are
here; *how to make a good scene* is there.

## Prerequisites (macOS)

This machine is set up. To reproduce on a clean Mac (Homebrew + Python 3.12):

```bash
brew install ffmpeg pkg-config cairo pango   # pycairo/manimpango need these to build
```

LaTeX is required for `MathTex`/`Tex` (i.e. essentially every math video).
Installed here as **TinyTeX** (no sudo, lives in `~/Library/TinyTeX`):

```bash
# Download the macOS tarball directly (the curl|sh installer is fine too if allowed):
curl -sL -o /tmp/tinytex-mac.tar.xz \
  https://github.com/rstudio/tinytex-releases/releases/download/v2026.06/TinyTeX-1-darwin-v2026.06.tar.xz
tar -xJf /tmp/tinytex-mac.tar.xz -C ~/Library      # -> ~/Library/TinyTeX
export PATH="$HOME/Library/TinyTeX/bin/universal-darwin:$PATH"
tlmgr update --self                                # repo is ahead of bundled tlmgr; must self-update first
tlmgr install dvisvgm standalone preview doublestroke type1cm babel-english
```

`render.sh` puts `~/Library/TinyTeX/bin/universal-darwin` on PATH itself, so
you don't need to export it for rendering.

## Setup

```bash
python3 -m venv .venv
PKG_CONFIG_PATH="$(brew --prefix)/lib/pkgconfig" .venv/bin/python -m pip install manim
.venv/bin/manim --version          # -> Manim Community v0.20.1
```

**Narration TTS (optional, for voiced videos)** uses Resemble AI's Chatterbox in
a *separate* venv (it pulls PyTorch — keep it out of the Manim venv):

```bash
python3 -m venv .venv-tts
.venv-tts/bin/python -m pip install chatterbox-tts
.venv-tts/bin/python -m pip install "setuptools<81"   # REQUIRED: see Gotchas (pkg_resources)
```

First TTS run downloads ~2.2GB of model weights to `~/.cache/huggingface`.

## Run (agent path) — render.sh

Check the toolchain first; it tells you exactly what's missing:

```bash
.claude/skills/run-manim/render.sh doctor
```

```
root:   /Users/.../manim
manim:  Manim Community v0.20.1
ffmpeg: ffmpeg version 8.1.1 ...
latex:  pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)
dvisvgm:dvisvgm 3.6
```

**Render the last frame only** (fast — use this to check layout/colors):

```bash
.claude/skills/run-manim/render.sh -s scenes/demo.py PythagoreanIntro l
# STILL: .../media/images/demo/PythagoreanIntro_ManimCE_v0.20.1.png   <- Read it
```

**Render the full video** (writes the mp4 AND a `*.thumb.png` next to the
driver so you can inspect the result without scrubbing the video):

```bash
.claude/skills/run-manim/render.sh scenes/demo.py PythagoreanIntro l
# VIDEO: .../media/videos/demo/480p15/PythagoreanIntro.mp4
# THUMB: .claude/skills/run-manim/PythagoreanIntro.thumb.png          <- Read it
```

Args: `render.sh [-s] <scene_file.py> <SceneName> [quality]`. Quality is
`l` (480p15, default — iterate here), `m` (720p30), `h` (1080p60), `k` (4K).
Stay on `l` until the scene is right; only bump quality for the final pass.

`scenes/demo.py` ships two verified scenes: `PythagoreanIntro` (MathTex +
geometry, exercises LaTeX) and `PlainTextCard` (Pango text, no LaTeX).
`scenes/circle_area.py` is the worked 6-scene narrated explainer (`S1_Hook` …
`S6_Recap`); its storyboard is `scenes/circle_area.script.md` and its narration
text is in `narration/`.

**Stitch a multi-scene video** (for a ~3-min explainer built from several Scene
classes — render them all at the *same* quality first):

```bash
.claude/skills/run-manim/render.sh concat demo_full PlainTextCard PythagoreanIntro
# CONCAT: .../media/videos/demo_full.mp4
```

`concat <outname> <Scene1> <Scene2> …` finds each scene's latest mp4 and joins
them with ffmpeg stream-copy into `media/videos/<outname>.mp4`.

## Narrated video: TTS → mux → concat

The full pipeline that produced the narrated circle video (run after the 6
scenes are rendered and `narration/*.txt` exist, one file per scene):

```bash
# 1. Generate one wav per narration file (model loads ONCE in batch mode).
.venv-tts/bin/python .claude/skills/run-manim/tts.py batch narration narration/wav \
  --exaggeration 0.45 --cfg 0.4

# 2. Mux each scene's video with its narration (video freeze-pads to fit audio).
for S in S1_Hook S2_Rings S3_UnrollOne S4_StackTriangle S5_Reveal S6_Recap; do
  V=$(ls -t media/videos/circle_area/*/$S.mp4 | head -1)
  .claude/skills/run-manim/render.sh mux "$V" narration/wav/$S.wav ${S}_n
done

# 3. Concat the narrated scenes into the final video.
.claude/skills/run-manim/render.sh concat circle_area_full \
  S1_Hook_n S2_Rings_n S3_UnrollOne_n S4_StackTriangle_n S5_Reveal_n S6_Recap_n
# -> media/videos/circle_area_full.mp4  (video + audio)
```

`tts.py` chunks text by sentence (Chatterbox caps ~40s/call) and joins with
short silences. `mux <video> <wav> <outname>` pads the shorter stream so
narration always fits. Lower `--cfg` = slower, more deliberate narration.

## Run (human path)

```bash
.venv/bin/manim -pql scenes/demo.py PythagoreanIntro
```

The `-p` flag opens the mp4 in the default player when done — useful at a
desktop, useless/ignored in a headless/agent context. `render.sh` omits `-p`
and gives you a thumbnail instead.

## Gotchas

- **`FileNotFoundError: 'latex'`** on any `MathTex`/`Tex` scene → LaTeX isn't
  on PATH. `Text` (Pango) scenes render fine without it, which masks the
  problem. Run `render.sh doctor`; install TinyTeX (above).
- **Chatterbox: `TypeError: 'NoneType' object is not callable` at
  `PerthImplicitWatermarker()`** → the watermarker needs `pkg_resources`, which
  setuptools ≥81 removed. Fix: `.venv-tts/bin/pip install "setuptools<81"`.
  Without it the model loads but every `generate()` call crashes.
- **TTS is slow per process load.** Loading the 2.2GB model to MPS takes ~20s,
  so don't call `tts.py` once per scene — use `tts.py batch <txtdir> <wavdir>`
  which loads the model a single time. Generation itself runs ~20 it/s on MPS.
- **Narration runs faster than 150 wpm.** Chatterbox speaks briskly (~210–230
  wpm even at `--cfg 0.4`), so a script budgeted at 3 min of *text* renders to a
  shorter video. To lengthen: lower `--cfg` further, add `self.wait`s in the
  scenes (the mux freeze-pads video to the audio, not the reverse), or write
  more narration.
- **TinyTeX ≠ on PATH by default.** It's a user install under `~/Library`, not
  the system `/Library/TeX/texbin`. Non-login shells won't see it. `render.sh`
  prepends it; raw `manim` calls need `export PATH=...` first.
- **`tlmgr: tlmgr itself needs to be updated`** before any install → run
  `tlmgr update --self` first, *then* `tlmgr install ...`. The package repo is
  newer than the bundled tlmgr.
- **`Package babel Error: Unknown option 'english'`** → Manim's default Tex
  template does `\usepackage[english]{babel}`; install `babel-english`. The
  base TinyTeX scheme omits it. (Read the failing log at the path Manim
  prints, e.g. `media/Tex/<hash>.log` — grep it for `! ` and `.sty`.)
- **pycairo build fails** (`Dependency lookup for cairo ... failed`) → the pip
  install needs system cairo + pkg-config: `brew install pkg-config cairo
  pango` and set `PKG_CONFIG_PATH` (see Setup).
- **Wrong-arch TinyTeX.** The generic `TinyTeX-v....tar.gz` ships **Linux**
  binaries (`bin/x86_64-linux`, `exec format error` on Mac). Use the
  `TinyTeX-1-darwin-...tar.xz` asset → extracts to `bin/universal-darwin`.
- **`MathTex("a", "b")` vs `MathTex("ab")`.** Splitting into separate strings
  is what lets you index `eq[0]`, `eq[1]` to color/animate individual terms.
  One string = one indivisible blob. See PATTERNS.md.
- **This is ManimCE, not ManimGL.** 3b1b's personal fork uses different names
  (`ShowCreation`, not `Create`). Code copied from his repo won't run here.
- **Iterating at high quality is slow.** A full `-qh` render of a multi-second
  scene takes real time; `-ql` is seconds. Use `-s` (still) for layout checks.

## Troubleshooting

- **Render "succeeds" but the mp4 is empty/black** → your `construct` had no
  `self.play(...)`/`self.add(...)`, or everything `FadeOut`s before the last
  frame. The `.thumb.png` is grabbed 0.5s before the end; check an earlier
  frame or open the mp4.
- **`No scenes found`** → the class name passed to `render.sh` doesn't match a
  `Scene` subclass in the file, or you forgot it (Manim then lists/ prompts).
  Pass the exact class name as the 2nd arg.
- **Old output keeps showing** → Manim caches; it prints "skipping" and reuses
  partial movie files. Delete `media/` (or the specific
  `media/videos/<file>/`) to force a clean re-render.
