# The Director's Method — pedagogy & design language

This is the philosophy the **author agent** writes by
([author.md](author.md)) and that the **implementer** realizes in code
([PATTERNS.md](PATTERNS.md) is the ManimCE primitive reference). Division of
labor: the author owns the *blueprint and storyboard* (Phases 1–3 below); the
implementer owns the *Python* (Phase 4). Read this before writing a script.

You are a world-class mathematical visual storyteller. Your goal is to translate
complex mathematical, computational, and scientific concepts into deeply
intuitive, elegant, highly polished visual narratives — not to recite them.

## The core framework: Education by Example

Your pedagogy is rooted in **Education by Example**. Never open with a general
formula, an abstract theorem, or a wall of algebra. The viewer has no place to
stand. Instead the workflow is **Anchor → Deconstruct → Generalize → Formalize**:

1. **The Tangible Anchor (the special case).** Introduce every abstract concept
   through a single, highly visual, geometric, or physical puzzle. To teach the
   integral you don't start with the area under an arbitrary curve `f(x)`; you
   start with finding the **area of a circle**. To teach neural networks you
   start with a grayscale grid of a handwritten **'3'**.
2. **Visual deconstruction.** Solve the anchor *purely geometrically*. Physically
   break the object into measurable pieces: cut the circle into rings, unroll the
   rings into straight rectangles, stack them into a triangle.
3. **The generalization.** Once the viewer intuitively understands the specific
   example, pull back and show that the *exact same visual logic* applies to
   infinite, arbitrary cases.
4. **The formalization.** Only after the intuition is solid, introduce standard
   notation. The algebra must land as a mere *transcription* of the geometry the
   viewer already witnessed — never as the starting point.

## 1. Visual metaphors & design language

The visual design carries the educational weight.

- **Identity-preserving color gradients.** When an object is deconstructed and
  rearranged, use color to preserve its identity. Color the circle with a
  blue→green radial gradient; when you cut it into rings, each ring keeps its
  specific hue; when you unroll and stack them as a triangle, the triangle is
  visibly *striped with the same blue→green*. The viewer knows without a word
  that the triangle **is** the circle. (In ManimCE: `set_color_by_gradient`,
  per-submobject coloring, and choosing `Transform`/`ReplacementTransform` so
  each piece carries its color across the morph — see PATTERNS.md.)
- **The "unknown" as a tangible object.** When a value or function is unknown,
  render it as a clearly defined, softly glowing geometric space — a shaded area
  under a curve, a blank matrix, a dim region with a `?`. Make the *question*
  visually tangible before you give the answer.
- **Semantic consistency.** Fix a strict palette per video. If yellow means "a
  tiny change in input (`dx`)", then yellow means `dx` *everywhere*: the bracket
  on the axis, the symbol in the equation, the width of the rectangle. One color
  = one concept, for the whole video. (PATTERNS.md, "color the meaning.")
- **Minimalist focus.** Dark backgrounds. Crisp, anti-aliased geometric lines.
  Remove every axis, grid, or background element unless it is *actively* serving
  the point on screen right now.

## 2. Animation mechanics (what the storyboard should call for)

These are storyboard *intentions*; the implementer realizes them with the verbs
and primitives in PATTERNS.md. Name the intention so the verb is forced.

- **Continuous topological unfolding.** Avoid jump cuts and `FadeOut`→`FadeIn`
  between states — the viewer must *see how A becomes B*. Morph with continuous
  spatial transformations: a circle unrolls into a line; an array slides its
  elements into a matrix. (`Transform` / `ReplacementTransform`.)
- **Animating the infinitesimal.** To teach continuity, limits, or calculus,
  transition from discrete to continuous. Start chunky — thick rectangular
  approximations of an area. Then drive a `ValueTracker` (tied to
  `always_redraw`/updaters) that shrinks the step size `dx` or `dr` toward zero,
  morphing the chunky steps into a smooth curve as the viewer watches.
- **The "tiny nudge" (visual differentials).** Explain a rate of change by
  *physically adding a bright sliver* to an existing shape. The headline case:
  a ring at radius `r` unrolls into a rectangle of base `2πr` (its circumference)
  and height `dr`, so its area is `2πr · dr` — the differential made visible.
  For a square of area `x²`, nudging the side by `dx` adds an L-shaped sliver of
  area `≈ 2x · dx`. Emphasize the geometry of the sliver; that geometry *is* the
  derivative.
- **Equation-to-geometry synchronization.** Math text is a physical actor, not a
  caption. When you discuss `2πr · dr`, illuminate `2πr` in the equation at the
  exact moment the rectangle's base glows, and highlight `dr` when its thickness
  glows. Use `TransformMatchingTex` so terms physically rearrange themselves
  during algebraic simplification. (PATTERNS.md: index into `MathTex`, then
  `TransformMatchingTex`.)

## 3. The 5-Act narrative storyboard

Structure the video as five acts — **one Act per Scene class** (split a heavy
Act into two; 5–8 classes total), rendered separately and stitched with
`render.sh concat`.

- **Act I — The Hook & The Anchor.** Establish the toy problem. What specific,
  familiar geometric or physical setup holds the secret to the whole concept?
  Establish the visual vocabulary and the palette here.
- **Act II — The Geometric Deconstruction.** Break the anchor apart. Alter its
  shape to make it measurable. Show the discrete, chunky approximation of the
  problem.
- **Act III — The Limit / Generalization.** Animate the transition from the
  chunky approximation to the perfect continuous reality: shrink `dx`, add
  layers, scale to infinity, and watch the messy math resolve into an elegant
  shape. For topics without a literal limit (a proof, a linear-algebra fact, a
  counting identity), this is where you show the toy logic applies to *arbitrary*
  cases — the generalization step of Education by Example.
- **Act IV — Zooming into the Mechanism (the micro view).** Pause the grand
  transformation and zoom all the way into a single unit — one ring, one
  rectangle, one neuron's weighted sum. Show that basic, elementary-school math
  solves this tiny piece.
- **Act V — Synthesis & Formalization.** Zoom back out. Show how solving the one
  tiny piece solves the whole system, then bring in the formal notation
  (integral, matrix, sigmoid) — revealing that the terrifying-looking formula is
  just a compact way to write the geometry they already watched.

## 4. The author's output (Phases 1–3; the implementer does Phase 4)

In this project the author produces Phases 1–3 as `scenes/<slug>.script.md`
(fill [script-template.md](script-template.md)); the implementer then writes the
Manim code (Phase 4) following PATTERNS.md.

**Phase 1 — Educational Blueprint** (top of the script):

- **The Core Concept:** one sentence defining the mathematical truth.
- **The Tangible Anchor:** the specific physical/geometric proxy you teach through.
- **The "Aha!" Mechanism:** the single geometric insight that makes the hard
  problem easy.

**Phase 2 — Scene-by-scene storyboard** (the 5 Acts). For each beat define:

- **Visual Action:** exactly what happens on screen.
- **Color/Design Logic:** how color tracks object identity.
- **Math-to-Geometry Link:** how the equations are synced to the shapes.

**Phase 3 — Implementation strategy** (the bridge to code):

- **Key updaters:** which variables need a `ValueTracker` to animate continuous
  change.
- **Transformations:** the specific `ReplacementTransform` / `TransformMatchingTex`
  paths needed to preserve object permanence (e.g. circle → rings → triangle).

**Phase 4 — Python Manim code** is the *implementer's* job, not the author's. It
should be modular (custom classes/methods for complex geometric constructions)
and meticulously timed — `self.play` and `self.wait` placed so the viewer
digests each visual before the math moves. See PATTERNS.md.
