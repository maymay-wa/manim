# wᵀx is just the weighted sum you already know — script

**Topic:** Why the dot product wᵀx is literally the longhand linear-regression weighted sum (w₁·feature₁ + w₂·feature₂ + … + b), and how stacking that operation becomes matrix multiplication.
**Target length:** ~3:00 (≈450 words narration @ 150 wpm)
**Intuition chosen:** Start from a price estimate everyone can compute by hand — multiply each house feature by a per-unit price, add them up, add a base price. That longhand sum *is* a dot product. Lay the weights and features out as two columns; the transpose tips the weight column onto its side so it lies as a row across the top of the feature column — now matching slots overlap, you multiply down each pair, and sum. Generalizing to many houses just repeats the same row-on-column slide for each house, which is exactly matrix multiplication: a grid of these identical dot products. Chosen over an abstract "project vector a onto vector b" framing because a price estimate is a sum the viewer already trusts, and the transpose earns its keep visually (column tips to row to *line up* against the other column) instead of being a notational rule to memorize.
**"Aha!" Mechanism:** The transpose physically rotates the weight column into a row so its slots sit directly over the feature column's slots; multiply each overlapping pair, drop the products into a running total, and the single number that falls out is the prediction. Matrix multiply is just this same slide-multiply-add done once per (row, column) pair, tiled into a grid.

**Palette:**
- **weights `w` (the per-unit prices we tune) = GOLD/AMBER** — `#F4B942`. The learned knobs.
- **features `x` (the house's measured inputs) = TEAL/CYAN** — `#3FC1C9`. The data.
- **the prediction / output `ŷ` (the thing being explained) = GREEN** — `#5CDB6E`. Result color.
- **bias `b` = soft VIOLET** — `#B48EAD`, a quiet supporting term (the base price).
- supporting labels, axes, brackets = white/grey.
- Identity-preserving rule: every weight stays gold and every feature stays teal *through every transform* — when the column tips to a row, when entries fly into the dot product, when they tile into the matrix. Color = role, never recolored. The running products are GREEN from the instant they're formed (they're partial predictions).

**Scene classes (render order) — one per Act (heavy Acts split):**

1. `S1_Hook`        — Act I: the by-hand house-price estimate
2. `S2_Stack`       — Act II: stack the numbers into two columns (w and x)
3. `S3_Transpose`   — Act III-a: the transpose — tip the weight column onto its side
4. `S4_DotProduct`  — Act III-b: slide, multiply matching slots, sum → one number
5. `S5_Matrix`      — Act IV→ generalize: many houses = a grid of the same dot products
6. `S6_Micro`       — Act IV: zoom into ONE output entry = one row · one column
7. `S7_Formalize`   — Act V: reveal wᵀx + b as the compact transcription; tie to the line

---

## Storyboard (Phase 2)

One row = one beat = one idea. One action per beat. Grouped by Act; `sec` summed
per Act at the bottom. Each row answers: **Visual Action / Color logic / Math-to-geometry link.**

| #  | Scene class    | Narration (spoken) | On screen (visual) | Manim objects + verb | sec |
|----|----------------|--------------------|--------------------|----------------------|-----|
| 1  | S1_Hook        | "Here's a house. How much is it worth?" | A simple line-art house icon fades in, center. A green `?` floats above its roof. | `SVGMobject`/`VGroup` house + `FadeIn`; `MathTex("?")`(GREEN) + `GrowFromCenter` | 5 |
| 2  | S1_Hook        | "You'd guess from a few facts about it: its size, its bedrooms, its age." | Three teal feature chips slide in from the right and stack beside the house: `1800 sqft`, `3 beds`, `20 yrs`. | `VGroup(Rectangle+Text)×3`(TEAL) + `LaggedStart(FadeIn, shift=LEFT)` | 7 |
| 3  | S1_Hook        | "And a price for each: about a hundred dollars a square foot, fifteen thousand per bedroom — and older drags it down." | Gold price tags pop next to each teal chip: `$100/sqft`, `$15k/bed`, `−$800/yr`. | `VGroup(Text)×3`(GOLD) + `LaggedStart(FadeIn)` | 8 |
| 4  | S1_Hook        | "So you just multiply each fact by its price, and add them up." | Longhand line writes across center: `100·1800 + 15000·3 + (−800)·20 + 20000`, gold·teal pairs, violet base at the end. | `MathTex` with colored substrings + `Write` | 8 |
| 5  | S1_Hook        | "That base term at the end is the starting price before any feature — the bias." | The `+20000` term pulses violet; tiny label `bias` writes beneath it. | `Indicate`(VIOLET term); `Text("bias")` + `Write` | 5 |
| 6  | S1_Hook        | "Add it all up — about three hundred thousand. That's your estimate." | Sum resolves to a glowing green `≈ $304,000`; the roof `?` transforms into it. | `MathTex`(GREEN) + `TransformMatchingTex`; `Circumscribe` | 5 |
| 7  | S1_Hook        | *(pause — let the everyday math land)* | Hold the full longhand line + green result. | `self.wait(1)` | 1 |
| 8  | S2_Stack       | "Nothing fancy there. But let's tidy it up. Pull the prices into one column..." | The three gold prices detach from the line and stack into a vertical column on the left, labelled `w`. | `TransformMatchingTex`/`ReplacementTransform` → `Matrix`(GOLD col), `MathTex("w")` + `Write` | 8 |
| 9  | S2_Stack       | "...and the house's facts into a matching column right beside it." | The three teal features stack into a parallel column on the right, labelled `x`, slots aligned row-for-row with `w`. | `ReplacementTransform` → `Matrix`(TEAL col), `MathTex("x")` + `Write` | 7 |
| 10 | S2_Stack       | "Same numbers as before — just lined up. Top pairs with top, middle with middle." | Three faint white guide-lines flash, linking each gold slot to the teal slot in its row. | `DashedLine`×3 + `LaggedStart(Create)`; `FadeOut` | 6 |
| 11 | S2_Stack       | *(pause)* | Hold the two parallel columns. | `self.wait(1)` | 1 |
| 12 | S3_Transpose   | "To multiply them, though, we need them to overlap. So we tip the weight column onto its side." | The gold `w` column rotates 90° about its top slot, sweeping from vertical to horizontal — becoming a row lying across the top. | `Rotate`/`ReplacementTransform`(col → row) on gold `Matrix` | 7 |
| 13 | S3_Transpose   | "That little T — w-transpose — is exactly that move: a column flipped into a row." | Label morphs `w` → `wᵀ` above the new gold row; a small curved arrow echoes the flip. | `TransformMatchingTex("w" → "w^{T}")`; `CurvedArrow`(GOLD) + `Create` | 6 |
| 14 | S3_Transpose   | "Now the gold row sits right on top of the teal column — every weight hovering over its feature." | The gold row slides down to hover directly above the teal `x` column; matching slots align vertically. | `gold_row.animate.next_to(x_col, UP)`; brief `Indicate` on aligned pairs | 6 |
| 15 | S3_Transpose   | *(pause — the geometry of the transpose is the whole point)* | Hold: gold row over teal column, slots stacked. | `self.wait(1)` | 1 |
| 16 | S4_DotProduct  | "Now slide them together. Multiply each matching pair..." | Each gold slot drops onto its teal slot; the pair fuses into a single green product chip: `100·1800`, `15000·3`, `−800·20`. | `ReplacementTransform`(gold+teal pair → GREEN product) ×3, `LaggedStart` | 8 |
| 17 | S4_DotProduct  | "...and add the products up." | The three green products slide into a row with `+` between them, marching toward a running total on the right. | `VGroup.animate` arrange; `MathTex("+")` + `Write`; counter slides | 7 |
| 18 | S4_DotProduct  | "Out falls a single number — the same estimate as before." | Products collapse into one glowing green box `≈ $304,000`; brief flash back to the longhand line to show they're identical. | `TransformMatchingTex` → GREEN box; `Flash`; ghost of beat-4 line `FadeIn`/`FadeOut` | 7 |
| 19 | S4_DotProduct  | "That's the dot product: line up two columns, multiply matching slots, sum. One number out." | Caption writes below: `multiply matching slots · sum · one number`. | `Text` + `Write`; `self.wait(1)` | 6 |
| 20 | S4_DotProduct  | *(pause)* | Hold the green result + caption. | `self.wait(1)` | 1 |
| 21 | S5_Matrix      | "Now — one house was easy. What about a whole street of them?" | Camera pulls back; the single teal `x` column multiplies into many teal columns side by side, forming a wide teal grid `X` (each column = one house). | `MovingCameraScene` zoom out; `LaggedStart(ReplacementTransform)` col → grid `Matrix`(TEAL) | 8 |
| 22 | S5_Matrix      | "The same gold weights, the same w-transpose, sit across the top — unchanged." | The gold `wᵀ` row stays put above the now-wide teal grid, spanning it. | gold row holds; `Indicate`; bracket spans the grid width | 5 |
| 23 | S5_Matrix      | "Run that slide-multiply-add against each house's column in turn." | A gold highlight sweeps left→right, one teal column at a time lighting up; a green output cell drops out beneath each as it's hit. | `ValueTracker` sweep + `always_redraw` highlight; `LaggedStart(FadeIn)` GREEN output row | 9 |
| 24 | S5_Matrix      | "Every house gets its own prediction. A row of golds times a grid of teals gives a row of greens." | The full green output row `ŷ` sits beneath the grid; `wᵀ · X = ŷ` writes faintly. | `MathTex("w^{T}X=\hat{y}")` colored + `Write` | 7 |
| 25 | S5_Matrix      | "That's all matrix multiplication is — a grid packed with these same dot products." | Hold the assembled picture; the green output row pulses once. | `Indicate`(GREEN row); `self.wait(1)` | 4 |
| 26 | S6_Micro       | "Zoom into just one of those green cells. Where did it come from?" | Camera zooms hard onto a single green output cell; it lifts off the grid. | `MovingCameraScene` zoom-in; cell `animate` lift | 6 |
| 27 | S6_Micro       | "One row of weights..." | The gold `wᵀ` row above it highlights and detaches, hovering. | `Indicate` + `animate` lift on gold row(GOLD) | 4 |
| 28 | S6_Micro       | "...times the one column of features beneath it." | The single teal column under the cell highlights and rises to meet the gold row. | `Indicate` + `animate` on teal column(TEAL) | 4 |
| 29 | S6_Micro       | "Same elementary move: multiply the pairs, add them up — that's the entire cell." | Gold row over teal column → the slide-multiply-add replays in miniature → fills the green cell with `w₁x₁+w₂x₂+w₃x₃`. | replay `ReplacementTransform`→GREEN; `MathTex` fills cell | 8 |
| 30 | S6_Micro       | *(pause — one cell = one weighted sum)* | Hold the lit cell with its expanded sum. | `self.wait(1)` | 1 |
| 31 | S7_Formalize   | "So that scary-looking line of notation..." | Zoom back out to clean center; everything fades but a single expression: `wᵀx + b`. | `FadeOut(rest)`; `MathTex("w^{T}x + b")` colored + `Write` | 5 |
| 32 | S7_Formalize   | "...is just the price-per-feature sum, plus the base price, you did by hand at the start." | Below it, the original longhand line from beat 4 fades back in; matching terms glow in sync (gold↔gold, teal↔teal, violet `+b`). | beat-4 `MathTex` + `FadeIn`; paired `Indicate` gold/teal/violet | 8 |
| 33 | S7_Formalize   | "Every prediction is a weighted vote of the features — and a dot product just tallies the votes in one stroke." | A tiny regression scatter + fitted green line slides in at the corner; a teal `x` point maps up to a green `ŷ` on the line via `wᵀx+b`. | `Axes` mini + `Dot`(TEAL) + `Line`(GREEN); `Arrow` map | 8 |
| 34 | S7_Formalize   | "Same simple math. Just written so a computer can do a whole city at once." | `wᵀx + b` re-centers, glowing green-boxed; the wide grid `X` ghosts in faintly behind it then settles. | `MathTex` + `Circumscribe`; faint `Matrix` `FadeIn` behind | 6 |
| 35 | S7_Formalize   | *(pause — end card)* | Hold the formula; slow fade to black. | `self.wait(1.5)` + `FadeOut(all)` | 2 |

**Act time check:**
I (S1) 39s · II (S2) 22s · III-a (S3) 20s · III-b (S4) 29s · IV-gen (S5) 33s · IV-micro (S6) 23s · V (S7) 29s · **total ≈ 195s = 3:15 of event time**

> The `sec` column sums to **~3:15**; the narration block below runs ~455 words ≈
> 3:02 at 150 wpm. The two are close. Trim live: beats 19 and 33 are the softest —
> if the render runs long, shorten beat 19's caption hold and tighten beat 33 to a
> single map arrow. Target rendered total **~3:00–3:10**. Do NOT add new beats to fill.

---

## Narration (full, for read-aloud timing)

> Read aloud at ~150 wpm. ~455 words ≈ 3:02.

Here's a house. How much is it worth? You'd guess from a few facts about it: its
size, its bedrooms, its age. And a price for each: about a hundred dollars a
square foot, fifteen thousand per bedroom — and older drags it down. So you just
multiply each fact by its price, and add them up. That base term at the end is the
starting price before any feature — the bias. Add it all up — about three hundred
thousand. That's your estimate.

Nothing fancy there. But let's tidy it up. Pull the prices into one column, and
the house's facts into a matching column right beside it. Same numbers as before —
just lined up. Top pairs with top, middle with middle.

To multiply them, though, we need them to overlap. So we tip the weight column
onto its side. That little T — w-transpose — is exactly that move: a column
flipped into a row. Now the gold row sits right on top of the teal column — every
weight hovering over its feature.

Now slide them together. Multiply each matching pair, and add the products up. Out
falls a single number — the same estimate as before. That's the dot product: line
up two columns, multiply matching slots, sum. One number out.

Now — one house was easy. What about a whole street of them? The same gold
weights, the same w-transpose, sit across the top — unchanged. Run that
slide-multiply-add against each house's column in turn. Every house gets its own
prediction. A row of golds times a grid of teals gives a row of greens. That's all
matrix multiplication is — a grid packed with these same dot products.

Zoom into just one of those green cells. Where did it come from? One row of
weights, times the one column of features beneath it. Same elementary move:
multiply the pairs, add them up — that's the entire cell.

So that scary-looking line of notation is just the price-per-feature sum, plus the
base price, you did by hand at the start. Every prediction is a weighted vote of
the features — and a dot product just tallies the votes in one stroke. Same simple
math. Just written so a computer can do a whole city at once.

## Implementation strategy (Phase 3 — the bridge to code)

- **Key ValueTrackers.**
  - *S5 sweep* (beat 23): one `ValueTracker` `sweep` ∈ [0, n_houses] drives an
    `always_redraw` gold highlight rectangle over the teal column at
    `floor(sweep)`, and gates the `FadeIn` of each green output cell as the sweep
    passes it. This is the only true continuous-motion tracker; everything else is
    discrete `play` beats.
  - *S6 zoom* (beats 26–30) uses `MovingCameraScene` — animate `camera.frame` to a
    single cell, no tracker needed beyond the camera animation.

- **Object-permanence transforms (the spine — keep references across scenes).**
  - The **three gold price numbers** and **three teal feature numbers** are the
    through-line objects. Define them once (helper `make_w_entries()`,
    `make_x_entries()`); they are the *same* mobjects that: write in the longhand
    line (S1 b4) → detach and stack into the `w`/`x` columns (S2 b8–9) →
    rotate/tip into the `wᵀ` row (S3 b12) → fuse into green products (S4 b16). Use
    `ReplacementTransform` (not FadeOut→FadeIn) at every hop so identity reads.
  - **Transpose (b12)** is the signature beat: `Rotate` the gold column `Matrix`
    −90° about its top-left, OR build target row and `ReplacementTransform` with
    matched submobject order so each gold entry visibly travels from its column
    slot to its row slot. Prefer whichever keeps per-entry identity; flag below.
  - **Label morph (b13):** `TransformMatchingTex("w" → "w^{T}")` so the `T`
    *grows out of* the existing `w`, syncing to the physical flip.
  - **Longhand ↔ dot product equivalence (b18, b32):** keep the beat-4 `MathTex`
    alive (or rebuilt identically) so it can be ghosted back in to prove the dot
    product and `wᵀx+b` equal the hand sum. Index its colored substrings
    (gold coeffs, teal features, violet `+20000`) so paired `Indicate` in b32
    lights gold↔gold, teal↔teal, violet↔violet.
  - **Single column → grid (b21):** `LaggedStart` of `ReplacementTransform` cloning
    the teal `x` column rightward into the columns of a teal `Matrix` `X`; the
    original column becomes the leftmost grid column (permanence).
  - **One grid cell → expanded sum (b26–29):** the green cell lifted in b26 is the
    same mobject whose interior is replaced by `MathTex("w_1x_1+w_2x_2+w_3x_3")`
    in b29 via `ReplacementTransform`.

- **Reusable mobjects.**
  - `make_house()` line-art icon (S1, callback-able).
  - `w_col` (gold `Matrix`), `x_col` (teal `Matrix`), `wT_row` (gold row) — defined
    once, shared S2→S6.
  - The colored longhand `MathTex` from b4 — reused in b18 and b32.
  - Palette constants `W_GOLD`, `X_TEAL`, `Y_GREEN`, `B_VIOLET` in a shared module.

- **[SORA] b-roll prompts.** None. The house is a clean line-art `SVGMobject`/
  `VGroup`, not footage — keep it pure Manim so it color-matches the palette and
  the roof `?`→price transform (b6) works. If an establishing shot is ever wanted:
  `[SORA] slow aerial push-in over a quiet suburban street of similar houses at
  golden hour, soft warm light, shallow depth of field, 6s` — but this is optional
  flavor only, not required.

- **Tricky beats (flag for implementer).**
  - **b12 transpose** is the make-or-break visual. The rotation must read as the
    *column becoming a row*, with each gold number keeping its identity and ending
    directly above its teal partner. Test both `Rotate(w_col, -PI/2, about_point=...)`
    and a hand-built `ReplacementTransform`; pick whichever lands entries in
    column-aligned positions over `x_col`. Budget extra `run_time` (~1.5–2s).
  - **b16 pairwise fuse** — the gold and teal slot for the *same row* must collide
    into *one* green product. Drive three simultaneous `ReplacementTransform`s
    (gold_i, teal_i) → product_i; `LaggedStart` with small lag so the eye tracks
    each pair.
  - **b23 sweep gating** — green output cells must appear *as the sweep passes*,
    not all at once. Tie each cell's opacity to `sweep ≥ its index` via an updater,
    or fire `FadeIn`s on a matched lag to the highlight animation.
  - **Number realism** — keep the arithmetic honest: 100·1800 + 15000·3 + (−800)·20
    + 20000 = 180000 + 45000 − 16000 + 20000 = 229000. **NOTE:** that's ~$229k, not
    $304k. Either change narration to "about two hundred thirty thousand" and the
    box to `≈ $229,000`, or bump base/bedroom prices. **Use $229,000 and update
    beats 6 & 18 narration accordingly** — the exact number isn't load-bearing, but
    it must match the on-screen sum. (Implementer: trust the arithmetic, not the
    placeholder $304k in the draft narration.)
  - **Scene split for re-render** — S3 (transpose) and S5 (single→grid sweep) are
    the fiddliest; render those in isolation first before concat.
