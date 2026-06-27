# HISTORY — the harness's learning ledger

Read before every stage; appended to as the harness works. Newest entries first within
each section. Seeded below with hard-won lessons already encoded in the skill (render
gotchas, pedagogy, animation craft); the harness adds to these every run.

## Bugs & Fixes

- **2026-06-27 — visual fix (attempt 1)** _(slug:cardinality scene:S2_IntegersOnTheList)_
  Beat 5 address label said '-1000 → row 2000', but under the zig-zag pairing (+n at row 2n, -n at row 2n+1) -1000 lands at row 2001; corrected the MathTex to 'row 2001'

- **seed — ManimCE, not ManimGL**
  This project is Manim Community v0.20. 3b1b's personal fork uses different names
  (`ShowCreation` not `Create`, etc.). Code copied from his repo won't run here.
- **seed — `Package babel Error: Unknown option 'english'`**
  Manim's default Tex template does `\usepackage[english]{babel}`; base TinyTeX omits it.
  Install `babel-english`. Read the failing log Manim prints (`media/Tex/<hash>.log`), grep for `! ` and `.sty`.
- **seed — `FileNotFoundError: 'latex'` on MathTex/Tex**
  TinyTeX is a user install under `~/Library`, not on the default PATH. render.sh prepends it;
  raw `manim` calls need `export PATH=...` first. `Text` (Pango) scenes mask this by rendering fine without LaTeX.
- **seed — Chatterbox `NoneType is not callable` at `PerthImplicitWatermarker()`**
  setuptools ≥81 removed `pkg_resources`. Fix: `.venv-tts/bin/pip install "setuptools<81"`.
- **seed — render "succeeds" but the mp4 is black/empty**
  The `construct` had no `self.play`/`self.add`, or everything `FadeOut`s before the end. The
  thumbnail is grabbed 0.5s before the end — check an earlier frame.

## Conclusions

- **seed — storyboard is where the video is won or lost.** A clear script + brief makes the
  code almost mechanical; a weak one cannot be saved by animation. Spend the effort here.

## Best Practices — Animation / Design

- **seed — one action per beat.** Never three `self.play` calls without a `self.wait()`
  between. Scenes that animate faster than a viewer can think are the #1 failure mode.
- **seed — split equations for indexing.** `MathTex("a^2","+","b^2","=","c^2")` lets you
  index `eq[0]`, `eq[2]` to color/animate individual terms; one big string is an indivisible blob.
- **seed — preserve identity through transforms.** Use `Transform`/`ReplacementTransform`/
  `TransformMatchingTex` so the viewer sees the *same* object change (circle → rings → triangle),
  with pieces keeping their semantic color.
- **seed — silence is pedagogy.** Put explicit `self.wait()` after a reveal so the idea lands;
  the mux freeze-pads video to the audio, so a held final frame is free.
- **seed — relative positioning.** `.to_edge()`, `.next_to(..., buff=…)`, `ax.c2p(x,y)` — never
  hardcode `[3.7,-1.2,0]`. Hardcoded coordinates are the main cause of off-screen/overlap bugs.
