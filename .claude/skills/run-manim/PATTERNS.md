# Manim patterns & pedagogy (ManimCE v0.20)

Reference for *writing good math-explainer scenes*, not just rendering them.
Read this before authoring a scene. All API here is ManimCE (the
`from manim import *` package), **not** ManimGL (3b1b's private fork — its API
differs, e.g. `ShowCreation` vs `Create`).

## The pedagogical loop (how 3b1b-style videos are structured)

Every clear segment follows: **show the object → name it → transform it →
let it rest.** Concretely:

1. **Introduce** one idea on screen. Don't animate three things at once.
2. **Anchor it** with a label/equation positioned *near* what it describes.
3. **Act on it** — a Transform that mirrors the mathematical step.
4. **Pause** (`self.wait()`) so the viewer's eye catches up. Silence is
   pedagogy: a 0.5–1.0s wait after each beat is the difference between
   "I followed that" and "wait, what happened."

The cardinal sin is animating faster than a human can read. When in doubt,
slow down and add a `wait`.

## Mobjects, Animations, Scenes — the three nouns

- **Mobject** = a thing on screen (`Circle`, `Square`, `MathTex`, `Axes`,
  `Dot`, `Arrow`, `VGroup`). Built and positioned *before* it's animated.
- **Animation** = a verb applied to a Mobject inside `self.play(...)`
  (`Create`, `Write`, `FadeIn`, `Transform`, `Indicate`, `GrowFromCenter`).
- **Scene** = a `class Foo(Scene)` with a `construct(self)` method. One
  class = one rendered clip.

## Animation verbs and when to use them (intent matters)

| Verb | Reads as… | Use for |
|---|---|---|
| `Create` | "being drawn" | shapes, axes, graphs appearing |
| `Write` | "being written" | text and equations (new info) |
| `FadeIn(m, shift=UP)` | "arriving" | titles, secondary elements |
| `Transform(a, b)` | "a *becomes* b" | one expression morphing into another |
| `ReplacementTransform(a,b)` | same, but `b` is now the live object | algebra steps where you keep manipulating `b` after |
| `Indicate` / `Circumscribe` | "look here" | drawing attention to a term |
| `GrowFromCenter` | "emerging" | emphasis on a new dot/marker |
| `FadeOut` | "leaving" | clearing the stage between beats |

Pick the verb whose *connotation matches the math*. `Transform` says "these
are the same thing in a new form" — that's a teaching claim, use it when it's
true. Use `ReplacementTransform` when you'll keep editing the target; with
plain `Transform` the *source* stays the on-screen object, which trips people
up in multi-step derivations.

## Equations: index into them, color the meaning

`MathTex` splits on its argument boundaries, so pass terms separately to
address them:

```python
eq = MathTex("a^2", "+", "b^2", "=", "c^2")
eq[0].set_color(GREEN)        # a^2
self.play(Indicate(eq[2]))    # pulse b^2
```

For finer control use `MathTex(r"\frac{d}{dx} x^2 = 2x")` and select
substrings with `eq.get_part_by_tex("2x")` or split into isolated pieces with
the `substrings_to_isolate=` / `tex_to_color_map=` arguments. Color is
*semantic*: keep one color = one concept across the whole video (3b1b's blue
for inputs, yellow for the thing-being-explained). Don't recolor arbitrarily.

`TransformMatchingTex(eq_old, eq_new)` is the killer move for derivations: it
matches identical sub-expressions and only animates what changed. Use it
instead of a blunt `Transform` between two equations.

## Layout: position relative, never by raw pixels

- `.to_edge(UP)`, `.to_corner(UL)`, `.move_to(ORIGIN)`, `.shift(2*RIGHT)`.
- Relative: `b.next_to(a, DOWN, buff=0.3)`, `b.align_to(a, LEFT)`.
- Group and arrange: `VGroup(a, b, c).arrange(DOWN, buff=0.5)`.
- Directions are constants: `UP DOWN LEFT RIGHT ORIGIN UL UR DL DR`, scaled
  by floats (`2*UP`). The frame is ~14.2 units wide × 8 tall; `ORIGIN` is
  center. Don't hardcode `[3.7, -1.2, 0]` — it won't survive a resolution
  change and reads as a magic number.

## Graphs & axes (the bread and butter of math videos)

```python
ax = Axes(x_range=[-3, 3, 1], y_range=[-1, 9, 2], axis_config={"include_tip": True})
graph = ax.plot(lambda x: x**2, color=YELLOW)
label = ax.get_graph_label(graph, MathTex("x^2"))
self.play(Create(ax), Create(graph), Write(label))
moving_dot = Dot(ax.c2p(1, 1))           # c2p = coords-to-point
self.play(MoveAlongPath(moving_dot, graph))
```

`ax.c2p(x, y)` (coords→screen point) and `ax.p2c(point)` are how you place
things *in graph space*. Never eyeball where (1,1) is on the axes.

## Smooth value-driven animation: ValueTracker + updaters

For "as this parameter changes, watch everything respond" (the core 3b1b
move), drive a `ValueTracker` and attach updaters:

```python
t = ValueTracker(0)
dot = always_redraw(lambda: Dot(ax.c2p(t.get_value(), t.get_value()**2)))
self.add(dot)
self.play(t.animate.set_value(3), run_time=3, rate_func=smooth)
```

`always_redraw(fn)` rebuilds the mobject every frame from current state.
Prefer it over manual `.add_updater` when the whole mobject is a pure
function of the tracker — it's less error-prone.

## Timing & easing

- `self.play(..., run_time=2)` — seconds. Default 1.0; bump it for anything
  the viewer must read.
- `rate_func=smooth` (default, ease-in-out), `linear` (constant motion, e.g.
  a sweeping dot), `there_and_back` (pulse), `rush_into`/`rush_from`.
- `self.play(a.animate.shift(RIGHT).scale(2))` — the `.animate` syntax
  animates *any* method call. Clean for moves/scales/recolors.

## Camera (motion that guides attention)

Use `MovingCameraScene` to pan/zoom — focusing the camera is a pedagogical
act ("now look closely here"):

```python
class Zoomed(MovingCameraScene):
    def construct(self):
        ...
        self.play(self.camera.frame.animate.scale(0.5).move_to(dot))
```

For 3D, subclass `ThreeDScene` and use `self.set_camera_orientation(phi=..,
theta=..)` / `self.begin_ambient_camera_rotation(...)`.

## Anti-patterns (the things that make videos bad)

- **Wall of motion.** Five `self.play` with no `wait` between → unreadable.
- **Plain `Text` for math.** Use `MathTex`/`Tex`; `2^n` in `Text` looks wrong
  and won't align. (Reserve `Text` for prose titles/labels.)
- **Absolute coordinates everywhere.** Brittle; use relative positioning.
- **Recoloring with no system.** Color should encode meaning consistently.
- **One giant `construct`.** Break a long video into multiple `Scene`
  classes (one concept each) and concatenate the mp4s — faster to iterate,
  and you can re-render one section without redoing all of it.
- **Rendering at `-qh` while iterating.** Iterate at `-ql` (fast); only go
  high-quality for the final pass. Use `-s` (last frame, PNG) to check
  layout without waiting for a full video render.

## Iteration discipline

1. Write/edit the scene.
2. `render.sh -s scenes/foo.py SceneName` → check the still for layout.
3. `render.sh scenes/foo.py SceneName` (low-q video) → check the motion via
   the extracted `.thumb.png`, or open the mp4.
4. Only bump to `m`/`h` quality once it's right.
