# wᵀx is just the weighted sum you already know — Art Director's Brief

**Topic:** Why the dot product wᵀx is literally the longhand linear-regression weighted sum (w₁·feature₁ + … + b), and how stacking that operation becomes matrix multiplication.
**Companion script:** `scenes/wtx_regression.script.md`
**Reconciliation note:** Follows the script as written, with two hardenings the implementer must obey. (1) **The total is `$229,000`, never `$304,000`.** The draft narration's "$304k" is a placeholder the author already flagged as wrong; every on-screen number and any spoken/captioned total uses **$229,000** (= 180000 + 45000 − 16000 + 20000). (2) The palette is honored exactly; this brief only adds dim-state values, glow/stroke specs, and a fixed background. No metaphor change — the column-tips-to-row transpose is the right anchor and earns its keep visually.

---

## Phase 1 — Conceptual distillation

- **Subject:** The dot product wᵀx (+ b) as the *same* by-hand "price × feature, summed" estimate, and matrix multiply as that one move tiled across many houses.
- **Core intuition:** A transpose tips the weight column onto its side so each gold weight hovers directly over its teal feature; multiply down each overlapping pair, add, and the single number that drops out is the prediction. A matrix multiply is just this slide-multiply-add run once per column.
- **Visual metaphor:** Two physical columns of numbers — gold (prices/weights) and teal (facts/features) — that must be made to *overlap* before they can be multiplied. The transpose is the literal rotation that achieves the overlap. This is the cleanest choice because the viewer already trusts the hand sum; the transpose stops being a notation rule and becomes a visible "rotate so the slots line up" gesture.

## Phase 2 — Design system & color palette

- **Global aesthetic:** Deep near-black background, generous negative space, thin crisp strokes. Numbers and chips float as flat color-coded tokens with a soft glow only on the *currently active* object. One saturated color on a dim field at all times — the eye is never asked to choose between two bright things.
- **Background:** `#0E1116` (set `self.camera.background_color`). Not pure black — a hair of warmth so the GOLD and VIOLET don't vibrate.

- **Semantic color map** (one color = one concept, never reused):

  | Color (hex) | Means | Appears as |
  |---|---|---|
  | `#F4B942` GOLD | a **weight** `w` (per-unit price — the tunable knob) | gold price tags (b3), the `w` column (b8), the `wᵀ` row (b12–13), the gold half of each product, every weight in S5/S6 |
  | `#3FC1C9` TEAL | a **feature** `x` (the house's measured fact — the data) | teal feature chips (b2), the `x` column (b9), the teal grid `X` (b21), every feature beneath a cell |
  | `#5CDB6E` GREEN | the **prediction / output** `ŷ` (the thing being explained) | roof `?` (b1), green products (b16), the `$229,000` box (b6/b18), the output row `ŷ` and every output cell (b23–24) |
  | `#B48EAD` VIOLET | the **bias** `b` (base price before any feature) | the `+20000` term (b4–5), the `+ b` in `wᵀx + b` (b31–34) |
  | `#E8EAED` WARM-WHITE | structural / neutral | titles, the house line-art, matrix brackets, `+`/`=` operators, axes |
  | `#5A6270` SLATE-GREY | guide lines & connectors | the dashed row-link guides (b10), the regression scatter axes (b33) |

- **Dim / focal-isolation state:** dimming means `.set_opacity(0.18)` on a `VGroup` of everything not in the current step (the script's 0.2 target, tuned to 0.18 against this background). **Color is never desaturated to dim** — a dimmed gold token is still gold, just faint, so identity survives. The active object sits at full opacity `1.0` and may carry a glow (see below). Bias VIOLET is *quiet by design*: even when present it lives at ~0.85 opacity and never glows except in its own beats (b5, b32) — it is a supporting term, not a star.

- **Glow & stroke spec:**
  - Active token: stroke width `2.5`, plus a soft glow — implement as a duplicated copy behind it at `set_opacity(0.35)`, `scale(1.12)`, blurred via a `VGroup` set_stroke at low width; or simply `Indicate(color=<own color>, scale_factor=1.15)` for a pulse. Glow color = the token's own semantic color, never white.
  - Resting token: stroke width `1.5`, opacity `1.0`, no glow.
  - The `$229,000` result box (b6/b18/b34): GREEN rounded rectangle, stroke `3`, with a one-shot `Circumscribe(color=GREEN)`; it is the brightest thing on screen in those beats and nothing else competes.
  - Connectors/guides: SLATE-GREY, `DashedLine`, stroke `1.5`, opacity `0.6`, always `FadeOut` after they've made their point — they are scaffolding, never permanent.

- **Typography & layout:**
  - **Math is `MathTex`/`Matrix`; prose is `Text`.** The only `Text` are: the title-ish narration anchors, the `bias` micro-label (b5), and the b19 caption. Everything numeric/algebraic is `MathTex`.
  - **Geometry/columns live center-stage.** The longhand line (S1) writes across horizontal center. The two columns (S2) sit just left and right of center with a clear gutter. The result box resolves slightly above-center where the roof `?` was, so the answer lands where the question was asked.
  - In S5 the grid is centered with the `wᵀ` row pinned across its top and the green `ŷ` row pinned across its bottom — a clean three-band stack (gold row / teal grid / green row).
  - **Number styling:** dollar amounts use `MathTex` with `\$` and comma grouping: `\$229{,}000`. Per-unit tags read `\$100/\text{sqft}`, `\$15\text{k}/\text{bed}`, `-\$800/\text{yr}`. Keep the leading `100\cdot1800` form in the longhand line so the gold·teal pairing is literally side-by-side.

## Phase 3 — Animation scaffold (per Scene class)

### `S1_Hook` — Act I: the by-hand estimate
- **Initial state:** Empty `#0E1116` field. Only the warm-white house line-art and a green `?` over its roof. Nothing else exists yet.
- **Directing the eye:** The green `?` is the single saturated mark on a near-empty field — the eye locks to the unknown. Teal chips then *enter from the right* (motion draws the eye outward to the data); gold tags *pop in place* next to each teal chip (a small scale-pop says "and here's its price").
- **Spatial transformation:** Chips slide in via `LaggedStart(FadeIn, shift=LEFT)`. The longhand line (b4) `Write`s left-to-right so the reader's eye tracks the build: `100·1800 + 15000·3 + (−800)·20 + 20000`. Gold coefficients and teal features are colored *in place* so the line is visibly "gold·teal + gold·teal + … + violet." The `+20000` is VIOLET. b6: the longhand sum `TransformMatchingTex` into the GREEN `\$229{,}000` box, and the roof `?` flies into that box (it *becomes* the answer).
- **Math synchronization:** Each price tag's gold color is the *exact* gold that coefficient takes in the line — so when the line writes, the viewer recognizes "that 100 is the $100/sqft tag." b5: `Indicate` the violet `+20000` and `Write` a small grey `bias` label beneath it, synced to the word "bias."
- **Cognitive purpose:** Establish the palette as syntax (gold=price, teal=fact, green=answer, violet=base) and prove the answer is *just arithmetic you can do by hand*. End on a 1s rest holding line + green box.

### `S2_Stack` — Act II: stack into two columns
- **Initial state:** The full longhand line + green `$229,000` box held from S1.
- **Directing the eye:** As the narration says "pull the prices into one column," the three **gold** numbers brighten (the rest of the line dims to 0.18) and *detach upward/leftward* — motion isolates them. Then the three **teal** numbers do the same to the right.
- **Spatial transformation:** `ReplacementTransform` the three gold coefficients out of the line into a vertical GOLD `Matrix` `w` on the left; the three teal features into a parallel TEAL `Matrix` `x` on the right, **slots aligned row-for-row** (top-gold level with top-teal, etc.). These are the *same mobjects* from b4 — object permanence is mandatory here. b10: three SLATE-GREY `DashedLine`s flash linking each gold slot to its teal partner, then `FadeOut`.
- **Math synchronization:** `MathTex("w")` writes under/over the gold column, `MathTex("x")` over the teal column, the instant each column lands.
- **Cognitive purpose:** "Same numbers, just lined up." Establish the two columns and the row-pairing that the transpose will exploit. 1s rest on the two parallel columns.

### `S3_Transpose` — Act III-a: tip the weight column onto its side  ⚠ MAKE-OR-BREAK
- **Initial state:** Gold `w` column (left) and teal `x` column (right), slots row-aligned. Everything else gone.
- **Directing the eye:** Only the gold column moves; the teal column holds perfectly still and stays full-opacity as a *landing reference*. The eye watches gold rotate against a fixed teal anchor.
- **Spatial transformation (explicit choreography):**
  1. The gold column **pivots about its TOP slot**, sweeping 90° from vertical to horizontal, so the top gold entry stays put and the lower entries swing up and to the right — the column lies down into a horizontal row. Budget `run_time ≈ 1.8s`, `rate_func=smooth`.
  2. **Critical alignment:** after the tip, slide the gold row (b14) so it hovers **directly above the teal column**, and each gold entry sits in the *same horizontal x-position as its teal partner* — gold-slot-1 directly over teal-slot-1, etc. The vertical gold→teal correspondence from S2 must now read as vertical stacking. Use whichever of `Rotate(about_point=top_slot)` or a hand-built `ReplacementTransform` (target row with matched submobject order) lands the entries in column-aligned x-positions; the *deliverable test* is: drop a vertical plumb line through any gold entry and it must pass through its teal partner.
  3. Each gold entry keeps its identity through the rotation (same mobject, never a fade-swap).
  4. b13: `TransformMatchingTex("w" → "w^{T}")` so the `T` grows out of the existing `w`, synced to the flip; a small GOLD `CurvedArrow` echoes the rotation direction, then fades.
- **Math synchronization:** The `wᵀ` label appears *as* the column finishes lying down, not before. A brief `Indicate` ripples across the now-vertically-aligned gold/teal pairs to confirm the lineup.
- **Cognitive purpose:** The transpose is a physical "rotate so the slots overlap," not a notation rule. **Hold a full 1s rest** — this geometry is the whole video. What must stay aligned: every gold entry's x-position == its teal partner's x-position; the top slot is the pivot so the eye has a fixed anchor.

### `S4_DotProduct` — Act III-b: slide, multiply, sum  ⚠ MAKE-OR-BREAK (pairwise fuse)
- **Initial state:** Gold `wᵀ` row hovering directly above the teal `x` column, slots vertically stacked.
- **Directing the eye:** Three vertical "collisions" happen on a small `LaggedStart` lag so the eye tracks pair 1, then 2, then 3 — never all at once.
- **Spatial transformation (pairwise fuse choreography):** For each row `i`, the gold entry `wᵢ` **drops straight down** onto its teal entry `xᵢ`; the two simultaneously `ReplacementTransform` into **one** GREEN product chip (`100·1800`, `15000·3`, `−800·20`). The product is GREEN *from the instant of fusion* — it's a partial prediction. Two sources (gold + teal of the same row) → one green target; run three of these with a small stagger. Then (b17) the three green products `arrange` into a row with white `+` operators between them and march toward a running total; (b18) they `TransformMatchingTex` into the single GREEN `\$229{,}000` box, with a `Flash`, and a ghost of the b4 longhand line fades in then out to prove identity.
- **Math synchronization:** The `+` operators `Write` in only after all three green products exist. The b19 grey caption `multiply matching slots · sum · one number` writes below after the box resolves.
- **Cognitive purpose:** The dot product *is* multiply-matching-slots-then-sum, and it yields the **same $229,000** as the hand sum. 1s rest on green box + caption.

### `S5_Matrix` — Act IV (generalize): a grid of the same dot products  ⚠ MAKE-OR-BREAK (single col → grid + sweep)
- **Initial state:** The single teal `x` column and the gold `wᵀ` row above it (carried from S4, products cleared).
- **Directing the eye:** Camera pulls back (`MovingCameraScene`), opening room on the right. The teal column *clones rightward* — motion to the right says "more houses." Then a single gold highlight rectangle sweeps left→right; the eye follows the one bright moving thing, and a green cell *drops out* exactly as the sweep clears each column.
- **Spatial transformation (single col → grid + sweep choreography):**
  1. **Single → grid:** `LaggedStart(ReplacementTransform)` cloning the teal `x` column rightward into the columns of a wide TEAL `Matrix` `X`. The original column **becomes the leftmost grid column** (permanence — it does not fade and respawn). Each column = one house.
  2. **Row holds:** the gold `wᵀ` row stays pinned across the top, unchanged, and a warm-white bracket stretches to span the full grid width (b22) — visually "the same weights apply to every house."
  3. **The sweep (b23):** one `ValueTracker` `sweep ∈ [0, n_houses]` drives an `always_redraw` GOLD highlight rectangle positioned over column `floor(sweep)`. As the highlight clears each column, that column's GREEN output cell `FadeIn`s in the bottom band. **The green cells must appear *as the sweep passes*, gated on `sweep ≥ column_index` — never all at once.** `rate_func=linear` for the sweep so it reads as a steady scan.
  4. b24: the full GREEN `ŷ` row sits beneath the grid; `MathTex("w^{T}X=\hat{y}")` writes faintly (gold `wᵀ`, teal `X`, green `ŷ`).
- **Math synchronization:** Each green output cell's fade-in is tied to the sweep tracker, so number and motion are locked. The `wᵀX=ŷ` equation writes only after the whole output row exists.
- **Cognitive purpose:** Matrix multiply = the same dot product tiled once per column. Final three-band picture (gold row / teal grid / green row); the green row pulses once on a 1s rest.

### `S6_Micro` — Act IV: zoom into ONE cell = one row · one column
- **Initial state:** The full S5 three-band assembly.
- **Directing the eye:** `MovingCameraScene` zooms *hard* onto one green output cell; everything outside the zoom naturally falls away. The cell lifts off the grid (a small `animate` rise) to say "let's inspect this one."
- **Spatial transformation:** The gold `wᵀ` row above it highlights and detaches to hover (b27); the single teal column beneath it highlights and rises to meet the row (b28). Then the slide-multiply-add of S4 **replays in miniature** (`ReplacementTransform` gold+teal → green) and fills the lifted cell's interior with `MathTex("w_1x_1+w_2x_2+w_3x_3")` (b29) — the *same cell mobject*, interior replaced.
- **Math synchronization:** The expanded sum appears inside the cell as the miniature replay completes, so the cell and its formula are one object.
- **Cognitive purpose:** Every grid cell is just one weighted sum — the micro confirms the macro. 1s rest on the lit cell with its expanded sum.

### `S7_Formalize` — Act V: reveal wᵀx + b as the compact transcription
- **Initial state:** Zoom back out to a clean center; everything `FadeOut` except a single centered `MathTex("w^{T}x + b")` — gold `wᵀ`, teal `x`, violet `+ b`.
- **Directing the eye:** First the lone formula center-stage. Then the b4 longhand line fades back in below it, and **paired `Indicate`** lights matching terms in sync: gold↔gold, teal↔teal, violet `+b`↔violet `+20000` — the eye ping-pongs between formula and hand-sum and sees they're the same.
- **Spatial transformation:** A tiny regression scatter + fitted GREEN line slides into a corner (b33); a TEAL `x` point maps up via an `Arrow` to a GREEN `ŷ` on the line. Finally (b34) `wᵀx + b` re-centers, GREEN-boxed with a `Circumscribe`, and the wide teal grid `X` ghosts in faintly behind it (`set_opacity` low) then settles.
- **Math synchronization:** The paired `Indicate`s (b32) must hit gold/teal/violet in the *same order* in both expressions. The corner scatter's `ŷ` is the same green as everywhere.
- **Cognitive purpose:** The "scary notation" is a compact transcription of the hand sum; close the loop the video opened. Hold the formula 1.5s, then slow `FadeOut(all)` to black.

## Phase 4 — "Watch out" warnings

1. **The transpose must read as a *rotation*, not a teleport (S3).** If gold entries fade out of the column and fade into a row, the whole point — "a column flipped into a row" — is lost. Keep each gold entry the *same mobject* through the 90° tip, pivot about the top slot so the eye has a fixed anchor, and verify the deliverable test (a plumb line through any gold entry passes through its teal partner). Hide the S2 dashed guide-lines *before* rotating — a rotating line over a static dashed grid reads as clutter.

2. **Never let two bright things compete, especially during the S5 sweep.** Dim non-active columns to 0.18 (but keep them their true teal), let exactly one gold highlight be the moving star, and gate each green output cell to appear *only as the sweep clears its column*. If all green cells appear at once, the viewer can't connect output to the slide-multiply-add that produced it. Bias VIOLET must stay quiet throughout — never glow it outside b5 and b32, or it competes with the gold/teal/green story.

3. **The number on screen is `$229,000` everywhere — distrust the draft's "$304k."** 100·1800 + 15000·3 + (−800)·20 + 20000 = 229000. Beats 6, 18, and any spoken/captioned total say "about two hundred thirty thousand" / `\$229{,}000`. A mismatched total between the hand sum (S1) and the dot product (S4) would silently break the entire "they're identical" payoff — the equivalence beats (b18, b32) only land if both sides literally show $229,000.
