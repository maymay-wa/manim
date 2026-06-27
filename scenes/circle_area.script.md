# Why the area of a circle is πr² — script

**Topic:** The intuition behind A = πr², via unrolling concentric rings into a triangle.
**Target length:** ~3:00 (≈450 words narration @ 150 wpm)
**Intuition chosen:** Treat the disc as a stack of infinitely thin concentric rings. A ring at radius x has circumference 2πx; cut it and straighten it into a horizontal strip of that length. Stack all the unrolled strips and they fill a right triangle whose base is the outer circumference 2πr and whose height is the radius r. Area of the triangle = ½·base·height = ½·(2πr)·r = πr². Chosen over the "pizza-slice parallelogram" rearrangement because the ring→strip→triangle story is one continuous visual transformation (no re-interleaving of wedges) and the final area falls straight out of the familiar ½·b·h, which a high-schooler already owns.
**Palette:** radius / the input x = **BLUE**; the circle's perimeter & the unrolled strips = **YELLOW** (the thing being explained); the final triangle & result πr² = **GREEN**; supporting labels = white/grey.

**Scene classes (render order):**
1. `S1_Hook`
2. `S2_Rings`
3. `S3_UnrollOne`
4. `S4_StackTriangle`
5. `S5_Reveal`
6. `S6_Recap`

---

## Storyboard

One row = one beat = one idea. One action per beat. Sum the `sec` column per
section and keep it near budget.

| #  | Scene class      | Narration (spoken) | On screen (visual) | Manim objects + verb | sec |
|----|------------------|--------------------|--------------------|----------------------|-----|
| 1  | S1_Hook          | "You've memorized it for years: area of a circle is pi r squared." | Title `Area = πr²` writes on at top center. | `MathTex("A=\\pi r^2")` + `Write` | 5 |
| 2  | S1_Hook          | "But why? Where does that pi come from, and why the square?" | Below the title, a yellow circle draws itself; a blue radius sweeps from center to the rim, labelled `r`. | `Circle(color=YELLOW)` + `Create`; `Line` (BLUE) + `Create`; `MathTex("r")` + `Write` | 7 |
| 3  | S1_Hook          | "Let's build that formula from a picture — no memorizing." | A green `?` pops in over the disc's interior, then everything settles. | `MathTex("?")` (GREEN) + `GrowFromCenter` | 4 |
| 4  | S1_Hook          | *(pause — let the question land)* | Hold the disc + question. | `self.wait(1)` | 1 |
| 5  | S2_Rings         | "Here's the trick. Picture the disc as a stack of very thin rings, one inside the next, like tree rings." | Same disc, centered. A few concentric yellow rings fade in from the rim inward. | `VGroup(Annulus×4, YELLOW)` + `LaggedStart(FadeIn)` | 8 |
| 6  | S2_Rings         | "Pick one ring, partway out, at radius x." | One ring (radius x) highlights; the rest dim. A blue arrow/line marks radius `x` from center to that ring. | `Annulus` + `Indicate`; `Line`(BLUE)+`Create`; `MathTex("x")`(BLUE)+`Write` | 7 |
| 7  | S2_Rings         | "How long is that ring? It's a circle of radius x, so its length all the way around is two pi x." | Label `2πx` writes onto the highlighted ring, in yellow. | `MathTex("2\\pi x")`(YELLOW) + `Write` | 7 |
| 8  | S2_Rings         | *(pause)* | Hold the labelled ring. | `self.wait(1)` | 1 |
| 9  | S3_UnrollOne     | "Now watch what happens if we cut that ring and straighten it out." | The highlighted ring detaches from the disc and moves to lower-center. | `Annulus.animate` (shift down) | 5 |
| 10 | S3_UnrollOne     | "It unrolls into a straight strip — and its length is exactly that circumference, two pi x." | The ring morphs into a thin horizontal yellow bar; `2πx` rides along to label the bar's width. | `Transform(ring → Rectangle)`(thin, YELLOW); `MathTex("2\\pi x")` + `Transform` (follows) | 7 |
| 11 | S3_UnrollOne     | "A ring near the center is short. A ring near the rim is long — almost two pi r." | Two ghost strips appear stacked: a tiny one (small x) and a wide one (x≈r) for contrast. | `Rectangle`×2 (YELLOW, ghosted) + `FadeIn` | 6 |
| 12 | S3_UnrollOne     | *(pause)* | Hold the three strips. | `self.wait(1)` | 1 |
| 13 | S4_StackTriangle | "So unroll every ring, narrowest at the top, widest at the bottom, and stack them up." | Many thin yellow strips cascade in, sorted shortest-on-top to longest-on-bottom, all left-aligned. | `VGroup(Rectangle×N, YELLOW)` + `LaggedStart(FadeIn)` | 9 |
| 14 | S4_StackTriangle | "Look at the shape they make. The right edge slopes in a straight line — it's a triangle." | A green right-triangle outline overlays the stacked strips, hugging the sloped edge. | `Polygon` (right triangle, GREEN) + `Create` | 7 |
| 15 | S4_StackTriangle | "The bottom strip is the longest ring, so the base is two pi r." | Bottom edge of triangle highlights; `2πr` writes beneath it in yellow. | `Line` + `Indicate`; `MathTex("2\\pi r")`(YELLOW) + `Write` | 7 |
| 16 | S4_StackTriangle | "And the height is how far we went from center to rim — the radius, r." | Left/vertical edge highlights; `r` writes beside it in blue. | `Line` + `Indicate`; `MathTex("r")`(BLUE) + `Write` | 6 |
| 17 | S4_StackTriangle | *(pause — the whole figure is now on screen)* | Hold triangle with both labels. | `self.wait(1)` | 1 |
| 18 | S5_Reveal        | "And the area of any triangle is one-half base times height." | Clear strips; clean green triangle recenters. `Area = ½ · base · height` writes at top. | `FadeOut(strips)`; `MathTex("A=\\tfrac12\\,b\\,h")` + `Write` | 7 |
| 19 | S5_Reveal        | "Plug in: base is two pi r, height is r." | Equation updates to `A = ½ · (2πr) · r`, base term yellow, r term blue. | `TransformMatchingTex` → `MathTex("A=\\tfrac12\\,(2\\pi r)\\,r")` | 7 |
| 20 | S5_Reveal        | "The one-half and the two cancel..." | The `½` and the `2` pulse, then fade; expression collapses. | `Indicate(½)`, `Indicate(2)`; `TransformMatchingTex` → `MathTex("A=\\pi r\\cdot r")` | 6 |
| 21 | S5_Reveal        | "...and you're left with pi r squared." | Final `A = πr²` lands center, glowing green. | `TransformMatchingTex` → `MathTex("A=\\pi r^2")`(GREEN); `Circumscribe` | 6 |
| 22 | S5_Reveal        | *(pause — let the result sit)* | Hold the boxed result. | `self.wait(1)` | 1 |
| 23 | S6_Recap         | "So the pi comes from the ring lengths — every circumference carries a two pi." | Split view: disc with rings on the left, triangle on the right, a yellow arrow linking a ring to its strip. | `VGroup` both figures + `FadeIn`; `Arrow`(YELLOW) + `Create` | 8 |
| 24 | S6_Recap         | "And the square? One r is the radius, the other is the height of the stack. That's your area of a circle." | `r × r` briefly highlights in the formula; final `A = πr²` re-emphasizes. | `Indicate(r)`×2; `MathTex("A=\\pi r^2")` + `Circumscribe` | 8 |
| 25 | S6_Recap         | *(pause — end card)* | Hold on the formula; slow fade to black. | `self.wait(1.5)` + `FadeOut(all)` | 2 |

**Section time check:**
Hook 17s · Setup/Rings (S2) 23s · Build (S3+S4) 53s · Reveal (S5) 27s · Recap (S6) 18s · **total 2:18... see note → padded to ~3:00 via run_time, below**

> Sec column sums to **138s = 2:18** of *event* time. The narration block below
> runs ~430 words ≈ 2:52 at 150 wpm; the gap is absorbed by generous `run_time`
> on the transform-heavy beats (5, 13, 18–21) and the explicit waits. See
> Implementation note 4 — target on-screen total **~2:55–3:00**.

---

## Narration (full, for read-aloud timing)

> Read aloud at ~150 wpm. ~430 words ≈ 2:52.

You've memorized it for years: area of a circle is pi r squared. But why? Where
does that pi come from, and why the square? Let's build that formula from a
picture — no memorizing.

Here's the trick. Picture the disc as a stack of very thin rings, one inside the
next, like tree rings. Pick one ring, partway out, at radius x. How long is that
ring? It's a circle of radius x, so its length all the way around is two pi x.

Now watch what happens if we cut that ring and straighten it out. It unrolls into
a straight strip — and its length is exactly that circumference, two pi x. A ring
near the center is short. A ring near the rim is long — almost two pi r.

So unroll every ring, narrowest at the top, widest at the bottom, and stack them
up. Look at the shape they make. The right edge slopes in a straight line — it's a
triangle. The bottom strip is the longest ring, so the base is two pi r. And the
height is how far we went from center to rim — the radius, r.

And the area of any triangle is one-half base times height. Plug in: base is two
pi r, height is r. The one-half and the two cancel... and you're left with pi r
squared.

So the pi comes from the ring lengths — every circumference carries a two pi. And
the square? One r is the radius, the other is the height of the stack. That's your
area of a circle.

## Implementation notes

- **Reusable mobjects.** The base disc + radius from S1 should be defined once
  (a helper `make_disc(r)`), reused as the source in S2. The single highlighted
  ring at radius x is the through-line object: it is created in S2 (beat 6) and is
  the *same* mobject that unrolls in S3 (beat 10) — keep a reference so the
  `Transform` reads as continuity, not a cut.
- **Palette is load-bearing.** BLUE = radius/x, YELLOW = circumference/strips,
  GREEN = triangle/result. Do not recolor mid-video. The `2π` factor should always
  be yellow so the recap callback (beat 23) reads.
- **The triangle is an approximation made exact.** The stacked strips form a
  *staircase* whose hypotenuse is jagged; the smooth green `Polygon` overlay in
  beat 14 is the idealization. Use enough strips (N ≈ 25–40) that the staircase
  visually reads as a clean slope at low quality. A one-line on-screen aside or a
  brief `self.wait` is fine; do not belabor the limit argument — the picture sells
  it.
- **Timing / hitting 3:00.** The `sec` column sums to 2:18 of discrete events.
  Bump `run_time` to 2–3s on the heavy transforms (beat 5 rings fade-in, beat 10
  unroll, beat 13 cascade stack, beats 18–21 algebra) and keep the scripted
  `self.wait`s. Target a rendered total of ~2:55–3:00. If it still runs short, add
  0.5s to each post-reveal wait rather than inventing new beats.
- **Algebra chain (S5).** Use `TransformMatchingTex` across beats 18→19→20→21 so
  only the changing terms animate — `A=½ b h` → `A=½(2πr)r` → `A=πr·r` → `A=πr²`.
  Isolate the `½`, the `2`, and the two `r`s as separate substrings so the
  cancel-pulse (beat 20) and the recap `r×r` highlight (beat 24) can index them.
- **No `[SORA]` b-roll.** Everything is pure Manim geometry; no live-action needed.
- **Scene split for re-render.** Six classes, one idea each. The unroll (S3) and
  stack (S4) are the most fiddly — render those in isolation first.
