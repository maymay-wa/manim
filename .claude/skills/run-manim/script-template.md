# <Video title> — script

**Topic:** <one line>
**Target length:** ~3:00 (≈450 words narration @ 150 wpm)

## Educational Blueprint (Phase 1 — fill this before the storyboard)

- **Core Concept:** <one sentence: the mathematical truth this video lands.>
- **Tangible Anchor:** <the single concrete/geometric proxy we teach through — e.g. "the area of a circle," not "the integral of an arbitrary f(x)".>
- **"Aha!" Mechanism:** <the one geometric insight that makes the hard thing easy — e.g. "a ring unrolls into a rectangle of base 2πr and height dr".>
- **Palette:** <input = BLUE, the quantity being explained = YELLOW, result = GREEN. One color = one concept, everywhere. Note any identity-preserving gradient, e.g. "circle is blue→green radial; its rings/triangle keep those hues".>

**Scene classes (render order) — one per Act:**

1. `S1_Hook`        — Act I: Hook & Anchor
2. `S2_Deconstruct` — Act II: Geometric deconstruction
3. `S3_Limit`       — Act III: Limit / generalization
4. `S4_Micro`       — Act IV: Zoom into the mechanism
5. `S5_Formalize`   — Act V: Synthesis & formalization

> Split any Act that's doing too much into two scenes (5–8 classes total).

---

## Storyboard (Phase 2)

One row = one beat = one idea. One action per beat. Group rows by Act; sum the
`sec` column per Act and keep it near budget. Each row should answer director.md's
three questions: **Visual Action** (On screen), **Color/Design Logic**, and the
**Math-to-Geometry Link** (which equation term syncs to which shape).

| #  | Scene class    | Narration (spoken) | On screen (visual) | Manim objects + verb | sec |
|----|----------------|--------------------|--------------------|----------------------|-----|
| 1  | S1_Hook        | "<hook — why care>" | Title writes on; <visual> | `Text(...)` + `Write`; `Circle` + `Create` | 5 |
| 2  | S1_Hook        | "<the question>" | unknown shown as a glowing shaded area | `MathTex("A=?")` + `Write` | 5 |
| 3  | S2_Deconstruct | "..." | break the anchor into measurable pieces | `Annulus`/`VGroup` + `Create` | 8 |
| 4  | S2_Deconstruct | *(pause — let it land)* | hold | `self.wait(1)` | 1 |
| 5  | S3_Limit       | "..." | shrink the step; chunky → smooth | `ValueTracker` + `always_redraw` | 6 |
| 6  | S4_Micro       | "...one single piece..." | zoom into one ring/rectangle | `MovingCameraScene` zoom; `Transform` | 6 |
| 7  | S5_Formalize   | "...which is just..." | geometry → the formula | `TransformMatchingTex` | 6 |
| …  | …              | …                  | …                  | …                    | …   |

**Act time check:**
I __s · II __s · III __s · IV __s · V __s · **total __:__**

---

## Narration (full, for read-aloud timing)

> Paste the complete voiceover here as flowing prose and read it out loud at
> pace. It should run ~3 minutes. Trim anything that doesn't earn its screen time.

## Implementation strategy (Phase 3 — the bridge to code)

- **Key ValueTrackers:** <which variables animate continuous change (`dx → 0`, `dr → 0`, a sweeping parameter) and what `always_redraw`s from them.>
- **Object-permanence transforms:** <the specific `ReplacementTransform` / `TransformMatchingTex` paths that morph A into B so identity is preserved — circle → rings → triangle, equation-term rearrangements.>
- **Reusable mobjects:** <axes, a labeled object defined once and shared across scenes.>
- **[SORA] b-roll prompts:** <collected here for the editor, if any.>
- **Tricky beats:** <precise positioning / updater logic flagged for the implementer.>
