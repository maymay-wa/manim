# Calculus on a Matrix — script

**Topic:** Building intuition for matrix calculus by following one thread:
`e^{at}` → set `a = i` → `e^{it}` is a circle → `i` *is* a matrix → any matrix
`A` is the same idea (a velocity field) → the one new rule (non-commutativity).

**Target length:** ~3:10 (≈470 words narration @ 150 wpm)

**Intuition chosen:** The *dynamical-systems* reading of the exponential.
`d/dt e^{at} = a·e^{at}` is not a formula to memorize — it says "your velocity is
`a` times where you are." That reading survives the jump to matrices unchanged:
`d/dt e^{At} = A·e^{At}` says "your velocity is the matrix `A` applied to your
position." The imaginary unit `i` is the perfect on-ramp because multiplying by
`i` is a 90° rotation, `i` literally equals the matrix `[[0,-1],[1,0]]`, and
`e^{it}` (a curve the viewer already trusts — the unit circle) is secretly a
matrix exponential. So the viewer has *already* done calculus on a matrix; we
just rename it. Rejected alternatives: (a) the formal "differentiate entrywise"
definition — true but inert, builds no intuition; (b) Jacobians / gradient-of-a-
matrix-function — that's a different "matrix calculus" and a much heavier lift.
The dynamical reading is the one that makes a matrix *feel* like a verb.

**Palette (load-bearing, keep consistent across all scenes):**
- `YELLOW` = **position** — the moving point / the input (the thing we track)
- `RED`    = **velocity** — the derivative (the arrow)
- `BLUE`   = **the instruction** — the operator `a`, then `i`, then `A`
- `TEAL` (`TEAL_C`) = **the resulting trajectory** — the curve traced out (circle, spiral)
- grey = axes / plane / scaffolding

**Scene classes (render order):**
1. `S1_Hook` — you trust calculus on a curve; "derivative of a matrix" sounds insane
2. `S2_GrowthRate` — the one rule: velocity = a·(position); `e^{at}`
3. `S3_MakeItImaginary` — set `a = i`; multiplying by `i` is a quarter turn
4. `S4_CircleReveal` — `x' = i·x` ⇒ velocity ⊥ position ⇒ a circle (`e^{it}`)
5. `S5_iIsAMatrix` — `i = [[0,-1],[1,0]]`; you've been doing matrix calculus all along
6. `S6_AnyMatrix` — replace `i` with any `A`: a velocity field, same derivative rule
7. `S7_RulesRecap` — rules transfer; the one catch is order (`AB ≠ BA`)

---

## Storyboard

One row = one beat = one idea. One action per beat.

| #  | Scene class | Narration (spoken) | On screen (visual) | Manim objects + verb | sec |
|----|-------------|--------------------|--------------------|----------------------|-----|
| 1  | S1_Hook | "You trust calculus on a curve. Show you a graph, and you can point to its slope — how fast it climbs, which way it's headed." | Faint grey axes; a smooth curve draws left→right (TEAL); a short RED tangent arrow rides along it. | `Axes` + `Create`; `ax.plot` (TEAL) + `Create`; `Arrow` velocity + `MoveAlongPath`/updater | 8 |
| 2  | S1_Hook | "But say *the derivative of a matrix*, and the picture goes blank." | Curve fades; a 2×2 matrix `[[a,b],[c,d]]` (BLUE) appears center, with `d/dt[ ▦ ] = ?` and a big `?`. | `MathTex` matrix + `Write`; `MathTex("?")` + `GrowFromCenter` | 7 |
| 3  | S1_Hook | "By the end, it's the same picture. The bridge between them is one number: `i`." | `?` fades; a glowing `i` (BLUE) appears and pulses. Title "Calculus on a Matrix" writes at top. | `MathTex("i")` + `Write` + `Indicate`; `Text` title + `Write` | 6 |
| 4  | S2_GrowthRate | "Start with the one rule you already know. The derivative of `e^{at}` is `a` times `e^{at}`." | Equation `d/dt e^{at} = a·e^{at}` writes at top; `a` colored BLUE. | `MathTex` split terms + `Write`; color `a` BLUE | 7 |
| 5  | S2_GrowthRate | "Read it as motion. Put a dot on the number line. Its velocity is `a` times where it is." | A horizontal number line; YELLOW dot at x≈1; a RED arrow from the dot, length ∝ position, pointing right. Small label `v = a·x`. | `NumberLine` + `Create`; `Dot` YELLOW; `always_redraw` RED `Arrow`; `MathTex` label | 9 |
| 6  | S2_GrowthRate | "`a` is an instruction: move at a rate proportional to your position. So the dot runs away — and the whole future is that one instruction, followed forever." | Dot accelerates rightward; RED arrow grows as it goes; faint TEAL trace left behind. Solution `x(t)=e^{at}x_0` fades in below. | `ValueTracker` drives position; `TracedPath` TEAL; `MathTex` solution + `FadeIn` | 9 |
| 7  | S3_MakeItImaginary | "Now do something reckless: set `a = i`. What could that even mean?" | Number line fades. Equation `a = i` writes (BLUE), then `x' = i·x`. | `MathTex` + `Write`; `Transform` of the rule | 7 |
| 8  | S3_MakeItImaginary | "Here's the only fact you need. Multiplying by `i` is a quarter turn." | 2D plane fades in; a YELLOW vector at `1` (→). It rotates 90° CCW to point up; ghost of original stays. Label `×i` (BLUE) on the arc. | `NumberPlane` (faint) + `Create`; `Vector` YELLOW; `Rotate(about_point=ORIGIN)`; `Arc` + `MathTex` | 9 |
| 9  | S3_MakeItImaginary | "Do it twice — `i²` — and you've turned halfway around. That's negative one. `i` isn't a point on the line; `i` is a rotation." | Vector rotates another 90° to point left (−1); `i^2 = -1` writes below; the word "rotation" emphasized. | `Rotate` again; `MathTex("i^2=-1")` + `Write`; `Indicate` | 8 |
| 10 | S4_CircleReveal | "So follow the instruction `x' = i·x`. Start at `1`, out to the right. Your velocity is `i` times `1` — rotate it — straight up." | Plane; YELLOW dot at (1,0); RED velocity arrow = position rotated 90° (points up). Rule `x'=ix` pinned top. | `Dot` YELLOW at c2p(1,0); `Arrow` RED ⊥; `MathTex` pinned | 9 |
| 11 | S4_CircleReveal | "Take a step, and your velocity turns with you — always ninety degrees from where you point." | Dot steps along; RED arrow stays perpendicular to the (faint YELLOW) radius at every instant. Short, deliberate. | `ValueTracker` small advance; `always_redraw` dot+arrow+radius | 8 |
| 12 | S4_CircleReveal | "Velocity forever perpendicular to position… that *is* a circle. `e^{it}` doesn't blow up. It goes around." | Dot completes the full unit circle, tracing TEAL; RED arrow stays tangent throughout; `e^{it}=\cos t+i\sin t` fades in. | `ValueTracker` 0→2π; `TracedPath` TEAL circle; `MathTex` + `FadeIn` | 11 |
| 13 | S4_CircleReveal | *(pause — let the circle sit)* | Hold the finished circle + tangent arrow. | `self.wait(1.2)` | 1 |
| 14 | S5_iIsAMatrix | "Here's the twist. That quarter-turn — write it as a matrix." | Circle shrinks to upper-left. Center: `i` morphs into the matrix `J = [[0,-1],[1,0]]` (BLUE). | `Transform`/`ReplacementTransform` `i`→matrix; `MathTex` | 8 |
| 15 | S5_iIsAMatrix | "It sends `(1,0)` to `(0,1)`, and `(0,1)` to `(−1,0)` — it rotates the basis vectors. Exactly what `i` does." | Two small basis vectors shown; matrix multiply animates each 90° turn; results checked. | `Vector` e1/e2; `MathTex` `J e_1=e_2`; `Transform` + `Indicate` | 10 |
| 16 | S5_iIsAMatrix | "Every complex number is secretly a matrix. So `e^{it}` was a *matrix exponential*. You've been doing calculus on matrices this whole time." | `a+bi  ↔  [[a,-b],[b,a]]` dictionary writes; then `e^{it} = e^{Jt}` revealed and circumscribed. | `MathTex` correspondence + `Write`; `MathTex("e^{it}=e^{Jt}")` + `Circumscribe` | 10 |
| 17 | S6_AnyMatrix | "Now take the lid off. Replace `i` with *any* matrix `A`. The meaning doesn't change." | Matrix `A` (BLUE) replaces `J` at top; rule `x' = A·x`. | `ReplacementTransform` `J`→`A`; `MathTex` rule | 6 |
| 18 | S6_AnyMatrix | "At every point, your velocity is `A` times your position — a whole field of arrows." | A vector field fills the plane (BLUE→RED arrows = `A·x` at each point). | `ArrowVectorField(lambda p: A@p)` + `Create`/`LaggedStart` | 9 |
| 19 | S6_AnyMatrix | "`e^{At}` is that field, followed forever, and its derivative is `A` times `e^{At}` — the exact same rule." | A YELLOW dot released at a start point flows along the field, tracing a TEAL spiral. Rule `d/dt e^{At}=A e^{At}` pinned, with `i`→`A` highlighted as the only change. | `MoveAlongPath` on precomputed `e^{At}x_0`; `TracedPath` TEAL; `MathTex` + `Indicate` | 10 |
| 20 | S6_AnyMatrix | "`i` was just the special case where the field is pure rotation. Other matrices spiral, stretch, or shear." | Quick triptych thumbnails: rotation (circle), spiral, shear — three mini fields side by side. | 3× `VGroup` mini-field + `FadeIn` (LaggedStart) | 8 |
| 21 | S7_RulesRecap | "So the rules transfer. Linearity, the exponential, the product rule — all still hold. With one catch." | Clean slate; a short list writes: linearity ✓, `e^{At}` ✓, product rule ✓. | `VGroup` of `MathTex` lines + `LaggedStart(Write)` | 8 |
| 22 | S7_RulesRecap | "Numbers commute. Matrices don't. `AB` is not `BA`." | `AB ≠ BA` writes large (RED ≠); a tiny 2×2 example flashes both products differing. | `MathTex("AB \\neq BA")` + `Write`; `Indicate` the `≠` | 8 |
| 23 | S7_RulesRecap | "So when you differentiate a product, keep the order: `F'G + FG'`, never flipped." | Product rule `d/dt(FG) = F'G + FG'` writes; arrows mark "left stays left." | `MathTex` + `Write`; `Arrow`/`Indicate` on order | 8 |
| 24 | S7_RulesRecap | "A number tells you how much. A matrix tells you how to move. Calculus never changed — you just gave it a richer instruction." | Side-by-side: `e^{at}` (number, line) vs `e^{At}` (matrix, spiral); final line writes; gentle fade. | two mini-panels; `MathTex` closing line + `Write`; `FadeOut(all)` | 9 |

**Section time check:**
Hook 21s · GrowthRate 25s · Imaginary 24s · CircleReveal 29s · iIsAMatrix 28s ·
AnyMatrix 43s · RulesRecap 33s · **total ≈ 3:23** (trim S6 by ~10s if long)

---

## Narration (full, for read-aloud timing)

> You trust calculus on a curve. Show you a graph, and you can point to its
> slope — how fast it's climbing, which way it's headed. That's velocity. But
> say "the derivative of a matrix," and the picture goes blank. By the end of
> this, it'll be the same picture. And the bridge between them is a single
> number: i.
>
> Start with the one rule you already know. The derivative of e-to-the-a-t is a
> times e-to-the-a-t. Read it as motion. Put a dot on the number line; its
> velocity is a times where it is. a is an instruction — move at a rate
> proportional to your position. Big a, fast blow-up. The whole future, e-to-the-
> a-t, is just that one instruction, followed forever.
>
> Now do something reckless. Set a equal to i. What could that mean? Here's the
> only fact you need: multiplying by i is a quarter turn. One i, rotate ninety
> degrees. Do it twice — i-squared — and you've turned halfway around. That's
> negative one. i isn't a point on the line. i is a rotation.
>
> So follow the instruction: x-prime equals i-x. You start at one, out to the
> right. Your velocity is i times one — rotate it — straight up. Take a step, and
> your velocity turns with you, always ninety degrees from where you point.
> Velocity forever perpendicular to position… that is a circle. e-to-the-i-t
> doesn't blow up. It goes around. Same calculus, but the rate is a rotation.
>
> Here's the twist. That quarter-turn — write it as a matrix. i sends one-zero to
> zero-one, and zero-one to negative-one-zero. It rotates the basis vectors —
> exactly what i does. That's this two-by-two: zero, negative one, one, zero.
> Every complex number is secretly a matrix. Which means e-to-the-i-t was a
> matrix exponential. You have been doing calculus on matrices this whole time.
>
> Now take the lid off. Replace i with any matrix A. The meaning doesn't change:
> at every point, your velocity is A times your position — a whole field of
> arrows. e-to-the-A-t is that field, followed forever, and its derivative is A
> times e-to-the-A-t. The exact same rule. i was only the special case where the
> field is pure rotation. Other matrices spiral, stretch, or shear.
>
> So the rules transfer. Linearity, the exponential, the product rule — all still
> hold, with one catch. Numbers commute; matrices don't. A-B is not B-A. So when
> you differentiate a product, keep the order — F-prime-G plus F-G-prime, never
> flipped. That's the whole difference. A number tells you how much. A matrix
> tells you how to move. Calculus never changed — you just gave it a richer
> instruction.

## Implementation notes

- **Reusable scaffolding:** a faint `NumberPlane`/`Axes` centered at ORIGIN is
  shared by S3, S4, S6. Define a helper `faint_plane()`. Unit length on screen
  ≈ 2.2 scene units so the unit circle reads large.
- **Velocity arrow updater (the workhorse, S2/S4/S6):** drive a `ValueTracker t`;
  position `p = traj(t)`, velocity `v = A·p` (or `i·p`, or `a·p`). Build the RED
  arrow with `always_redraw(lambda: Arrow(plane.c2p(*p), plane.c2p(*(p+v_scaled)), color=RED, buff=0))`.
  Scale velocity by ~0.35 so arrows don't overshoot the frame.
- **S4 circle:** `traj(t) = (cos t, sin t)`, `v = (−sin t, cos t)` (= position
  rotated +90°, i.e. `i·p`). Use `TracedPath` on the dot for the TEAL circle.
- **S6 spiral:** pick `A = [[-0.3,-1.0],[1.0,-0.3]]` (spiral *sink*, looks clean).
  Closed form: `e^{At}x_0 = e^{-0.3t}·Rot(t)·x_0`. Build the path by sampling
  `t∈[0, 12]`, `x_0=(2.2,0)`, with `VMobject().set_points_smoothly([...])`, then
  `MoveAlongPath`. For the field use `ArrowVectorField(lambda p: np.array([A@p[:2]…]))`
  — clamp/normalize lengths via `length_func` so it isn't a hairball; color
  by magnitude BLUE→RED.
- **`always_redraw` + `ArrowVectorField`:** field is static (built once); only the
  dot/arrow redraw. Don't put the field in an updater.
- **Color constants:** `POS=YELLOW`, `VEL=RED`, `OP=BLUE`, `TRAJ=TEAL_C`.
- **Tricky beats flagged:** #11/#12 (perpendicularity must read clearly — keep
  the radius line faint YELLOW and the velocity RED, same length as radius);
  #15 (basis-vector rotation — animate one at a time, `Indicate` the result);
  #19 (precompute the spiral path; don't try to integrate live).
- **No `[SORA]` b-roll** — this is pure Manim; the whole point is exactness.
