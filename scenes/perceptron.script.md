# The Perceptron is Just a Line — script

**Topic:** How a perceptron works, and why its core is linear regression.

**Target length:** ~3:05 (≈465 words narration @ 150 wpm)

**Intuition chosen:** Both a perceptron and linear regression are built on the
*same atom*: the weighted sum `z = w·x + b`. A perceptron is that linear core
with two additions — a **step** on the output, and a **separation** training
goal. Linear regression is the same core with an **identity** output and a
**least-squares** goal. So: *strip the step off a perceptron, train it on
squared error, and you have linear regression.* The whole video drives toward
that one substitution. Rejected alternatives: (a) leading with the biological-
neuron analogy — cute but it hides the math; (b) the perceptron *learning rule*
vs gradient descent — interesting but a different story (training, not
structure). The structural identity `z = w·x + b` is the cleanest, most honest
"why it's basically linear regression."

**Palette (load-bearing, consistent across all scenes):**
- `BLUE`   = **inputs** `x` (and class-0 points)
- `YELLOW` = **weights / bias** `w, b` (the learned knobs)
- `ORANGE` = **the weighted sum** `z = w·x + b` (the shared core — the protagonist)
- `GREEN`  = **the line** (decision boundary in the perceptron, best-fit line in regression)
- `RED`    = **the decision** (step function, the firing output, and class-1 points)
- grey     = axes / scaffolding

**Scene classes (render order):**
1. `S1_Hook` — the neuron diagram; claim "inside is a straight line"
2. `S2_Anatomy` — the forward pass with concrete numbers: ×w, sum, +b, step
3. `S3_WeightedSum` — `z = w·x + b` is a dot product, and it's *linear* (a line)
4. `S4_Boundary` — input plane: `w·x+b=0` is the decision boundary; training tilts it
5. `S5_Regression` — best-fit line, residuals, `y = wx + b` (same two knobs)
6. `S6_SameMachine` — side by side; delete the step → linear regression
7. `S7_Recap` — split vs fit; the weighted sum is the atom of ML

---

## Storyboard

| #  | Scene class | Narration (spoken) | On screen (visual) | Manim objects + verb | sec |
|----|-------------|--------------------|--------------------|----------------------|-----|
| 1  | S1_Hook | "This is a perceptron — the original artificial neuron, the seed of every neural network." | Two BLUE input dots (left) wired into an ORANGE node, RED output arrow (right). Title "The Perceptron" on top. | `Circle`×3 + `Create`; `Line` edges + `Create`; `Arrow` + `GrowArrow`; `Text` title | 8 |
| 2  | S1_Hook | "Strip away the biology, and inside is something from a stats class. A straight line. Let's open it up." | Diagram dims; a small GREEN line `y = wx+b` fades in beneath, as a teaser. | `MathTex("y=wx+b")` GREEN + `FadeIn`; dim diagram | 7 |
| 3  | S2_Anatomy | "Here's everything it does. Take inputs x₁, x₂. Multiply each by a weight, w₁, w₂ — how much each input matters." | Clean diagram: nodes `x_1,x_2` (BLUE) with values; edges labeled `w_1,w_2` (YELLOW). Edges pulse. | `VGroup` nodes+edges; `MathTex` labels; `Indicate` weights | 10 |
| 4  | S2_Anatomy | "Add them up. Add one more number — the bias b. That running total is z." | Values flow along edges into Σ node (ORANGE); `z` appears; build `z = w_1x_1 + w_2x_2 + b` below. | dots travel (`MoveAlongPath`); `MathTex` builds with `Write` | 10 |
| 5  | S2_Anatomy | "Then one decision: if z is above zero, the neuron fires — output one. Below zero, silence — zero." | Arrow from Σ to a RED step-function box (little step graph); output `→ 1`. Flash the step. | step `ax.plot` (RED); `Arrow`; `MathTex("1")`; `Indicate` | 9 |
| 6  | S2_Anatomy | "Multiply, add, threshold. That's the whole machine." | Hold full labeled diagram; three words tick under it. | `self.wait`; `Text` ticks via `LaggedStart` | 4 |
| 7  | S3_WeightedSum | "Look at that total. z equals w₁x₁ plus w₂x₂ plus b — a weighted sum, a dot product of weights and inputs." | Center the equation big; rewrite RHS as `w·x + b` (ORANGE). | `MathTex` + `TransformMatchingTex` to `w·x+b` | 9 |
| 8  | S3_WeightedSum | "And that expression is linear. No squares, no curves. It's the shape of a line: slope times input, plus intercept." | Below `z=w·x+b`, line up `y = mx + b`; color-match `slope↔w`, `intercept↔b`. Underline "linear." | `MathTex("y=mx+b")`; `Indicate`/`Underline`; matching colors | 9 |
| 9  | S4_Boundary | "What does that line do? Put your inputs on a plane. The equation w·x + b = 0 carves it in two." | `NumberPlane` (x₁,x₂). GREEN line drawn across; faint shading of the two half-planes. | `NumberPlane`; `Line`/`ax.plot` GREEN; two `Polygon` fills (faint) | 10 |
| 10 | S4_Boundary | "One side, z positive — it fires. Other side, negative — silence. That's the decision boundary." | Scatter BLUE points (z<0 side) and RED points (z>0 side); label `z>0` / `z<0`; `w·x+b=0` on the line. | `Dot`×N (BLUE/RED); `MathTex` side labels | 9 |
| 11 | S4_Boundary | "Training a perceptron just tilts and shifts this line until it separates the classes. Learning is finding the right line." | Line starts mis-placed (cuts through both colors), then rotates/shifts to cleanly separate. | `ValueTracker` slope+intercept; `always_redraw` line; `Rotate` feel | 10 |
| 12 | S5_Regression | "Now forget neurons. Here's linear regression — the first thing you meet in statistics." | New plane (x,y). Scatter BLUE points trending upward. Title "Linear Regression". | `Axes`; `Dot`×N BLUE; `Text` | 8 |
| 13 | S5_Regression | "You draw the line that fits best — smallest total squared distance, vertically, to the points." | GREEN best-fit line drops in; RED vertical residual segments from each point to the line. | `ax.plot` GREEN; `Line` residuals (RED) + `Create`; `Indicate` | 11 |
| 14 | S5_Regression | "You tune a slope and an intercept: y = wx + b. Same two knobs. Same equation." | Equation `y = wx + b` (w,b YELLOW). Briefly wobble the line to show fit improving. | `MathTex`; `ValueTracker` small wobble; settle | 9 |
| 15 | S6_SameMachine | "Side by side. The perceptron: weighted sum, then a step, giving a class." | Left column: mini-diagram `Σ → step → class`. Core `z=w·x+b` boxed ORANGE. | `VGroup` mini-diagram; `SurroundingRectangle` ORANGE | 9 |
| 16 | S6_SameMachine | "Linear regression: weighted sum, then nothing — the sum is the answer." | Right column: `Σ → (identity) → value`. Same `z=w·x+b` boxed ORANGE. Draw `=` between the two cores. | mirror `VGroup`; `MathTex("=")` linking cores; `Indicate` both boxes | 9 |
| 17 | S6_SameMachine | "Same core. The only differences: the perceptron caps its output with a threshold, and they chase different goals." | A tiny 3-row table: core (same), output (step vs identity), trained-to (separate vs fit). | `Table`/`VGroup` of `MathTex`; color rows | 9 |
| 18 | S6_SameMachine | "Delete the step, train on squared error, and your perceptron is literally linear regression." | Red ✗ crosses out the step box on the left; left diagram morphs to match the right. | `Cross`/`Line` strike; `Transform` step→identity | 8 |
| 19 | S7_Recap | "So that's the secret. A perceptron is a linear model wearing a switch." | Two small panels: GREEN boundary splitting two colors (left) vs GREEN best-fit line through points (right). Both labeled `w·x+b`. | two mini-scenes side by side; `MathTex` labels | 9 |
| 20 | S7_Recap | "Regression fits a line through the data; the perceptron splits the data with one. Underneath, both are a weighted sum." | Captions "fit" / "split" under the panels; pulse the shared `w·x+b`. | `Text`; `Indicate` shared core | 7 |
| 21 | S7_Recap | "That little dot product is the atom of machine learning. Stack millions, and you get deep learning." | Single neuron multiplies into a faint grid/network of neurons; fade to the line equation. | `VGroup` neuron → `LaggedStart` copies (faint); `FadeOut` to `MathTex` | 9 |

**Section time check:**
Hook 15s · Anatomy 33s · WeightedSum 18s · Boundary 29s · Regression 28s ·
SameMachine 35s · Recap 25s · **total ≈ 3:03**

---

## Narration (full, for read-aloud timing)

> This is a perceptron — the original artificial neuron, the seed of every
> neural network. Inputs come in, something fires out, and it looks like a
> little piece of a brain. But strip away the biology, and inside is something
> you already know from a stats class. A straight line. Let's open it up.
>
> Here's everything it does. Take your inputs, x one and x two. Multiply each by
> a weight, w one and w two — the weights say how much each input matters. Add
> them up. Add one more number, the bias b. That running total is z. Then a
> single decision: if z is above zero, the neuron fires — output one. Below zero,
> it stays silent — output zero. Multiply, add, threshold. That's the whole
> machine.
>
> Look at that total. z equals w one x one, plus w two x two, plus b — a weighted
> sum, a dot product of weights and inputs. And that expression is linear. No
> squares, no curves. It's the exact shape of a line: slope times input, plus
> intercept.
>
> What does that line do? Put your inputs on a plane. The equation w dot x plus b
> equals zero carves it in two. On one side z is positive, and the neuron fires;
> on the other it's negative, and there's silence. That dividing line is the
> decision boundary. Training a perceptron just tilts and shifts this line until
> it separates the two classes. Learning is finding the right line.
>
> Now forget neurons. Here's linear regression, the first thing you meet in
> statistics. Scattered points, and you draw the line that fits them best — the
> smallest total squared distance, vertically, to the points. You're tuning a
> slope and an intercept: y equals w x plus b. Same two knobs. Same equation.
>
> Put them side by side. The perceptron: weighted sum, then a step, giving a
> class. Linear regression: weighted sum, then nothing — the sum is the answer.
> Same core, z equals w dot x plus b. The only differences: the perceptron caps
> its output with a threshold, and the two are trained to chase different goals.
> Delete the step function, train on squared error, and your perceptron is
> literally linear regression.
>
> So that's the secret. A perceptron is a linear model wearing a switch.
> Regression fits a line through the data; the perceptron splits the data with
> one. Underneath, both are just a weighted sum — w dot x plus b. That little dot
> product is the atom of machine learning. Stack millions of them, and you get
> deep learning.

## Implementation notes

- **Reusable perceptron diagram** — build a helper `perceptron_diagram()` that
  returns a VGroup (input nodes, weight edges, Σ node, step box, output) so S1,
  S2, S6 share one consistent picture. Positions via `next_to`/`shift`, never raw
  pixels.
- **Concrete numbers (S2):** `x_1=2, x_2=1, w_1=1.5, w_2=-1, b=0.5` ⇒
  `z = 1.5·2 + (-1)·1 + 0.5 = 2.5 > 0` ⇒ fires `1`. Lets the flow animation carry
  real values.
- **Step function graph:** small `Axes`, `ax.plot` of a Heaviside via two
  segments (or `np.heaviside`), RED.
- **S4 boundary + S5 fit share the "a line" idea but in different spaces** — keep
  axes labels honest: S4 axes are `x_1,x_2` (input space, boundary); S5 axes are
  `x,y` (data vs prediction, fit). Both lines GREEN, both `w·x+b`.
- **S4 separation animation:** drive boundary by `ValueTracker`s for slope and
  intercept; `always_redraw` the GREEN line; start tangled, end separated.
- **S5 residuals:** for each `Dot`, a thin RED `Line` from the point down to the
  fitted line (`ax.c2p(x, w*x+b)`); group and `Create` together.
- **No `[SORA]`** — pure Manim.
- **Voice: DEFAULT Chatterbox speaker** (no `--audio-prompt`). Batch TTS with
  `--exaggeration 0.45 --cfg 0.4`, mux, concat.
