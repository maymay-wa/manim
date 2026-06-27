# Clique → Independent Set reduction — Art Director's Brief

**Topic:** The complement-graph reduction Clique → Independent Set, and what it proves about NP-completeness.
**Companion script:** `scenes/np_reduction.script.md`
**Reconciliation note:** Follows the script as written. One hardening: the script's "the 3 anchor vertices change YELLOW→GREEN" is promoted to the **single most important visual event in the video** — every scene is composed so that recolor reads cleanly. Also: the graph G's vertex *positions never move* across S1/S5/S6/S7; only the wiring and the colors change. That stillness is what sells "same six people, photographic negative."

## Phase 1 — Conceptual distillation

- **Subject:** Reductions and NP-completeness, taught through one friendship graph.
- **Core intuition:** A clique is a set where *every* pair is connected; flip every edge and *every* pair is now disconnected — so the same set is an independent set. Clique and Independent Set are the same problem under "flip all edges."
- **Visual metaphor:** A **photographic negative** of a friendship graph. The graph never moves; the edges invert and the highlighted trio flips from "the warm, all-connected clique" (yellow) to "the cool, all-disconnected strangers" (green). The negative metaphor is cleaner than any Venn/box diagram because the *same dots stay put* — the eye sees identity preserved while the relationship inverts.

## Phase 2 — Design system & color palette

- **Global aesthetic:** Deep near-black background (Manim default `#000000`). Thin, crisp lines; soft glow on the focal set via a slightly thicker stroke + `Indicate`. Vertices are calm light-gray discs with white labels; the screen is mostly negative space with one graph living center-stage. Venn-landscape scenes (S3/S7) use flat translucent fills, no gradients. Never more than ~8 edges + 6 nodes lit at full opacity at once.

- **Semantic color map** (one color = one concept, never reused):

  | Color (Manim const) | Means | Appears as |
  |---|---|---|
  | `BLUE` (`#58C4DD`) | a present edge / friendship / "connected" | every edge line in G and in Ḡ; the legend "connected" |
  | `YELLOW` (`#FFFF00`) | the **clique** — an *all-mutually-connected* set | the 3 anchor vertices when shown as a clique; the filled triangle; the word "clique" |
  | `GREEN` (`#83C167`) | the **independent set** — an *all-mutually-non-connected* set; also verification ✓ | the same 3 vertices after the flip; check-marks; the word "independent set" |
  | `ORANGE` (`#FF862F`) | the **reduction / translation machine** | the REDUCTION box, the `≤ₚ` arrow, the word "witness" label, the flip action's motion accent |
  | `RED` (`#FC6255`) | **hardness / NP-complete** | the NP & NP-complete region outlines, the backward "hardness" glow, the "NP-COMPLETE" stamp |
  | `GREY`/`WHITE` | neutral / un-highlighted | vertices at rest, vertex labels, dimmed graph at 25% |

  Note the one deliberate overlap: GREEN serves both "independent set" and "verification ✓". These are the *same idea* in this video — checking a witness IS confirming an independent set — so they reinforce, not collide.

- **Typography & layout:** Geometry (the graph) lives **center**, ~vertical center, sized to a hexagon of radius ~2.5 units. Titles/labels (`Text`) go `to_edge(UP)` or a corner; math (`MathTex` only — `\bar G`, `2^n`, `\iff`, `\leq_p`) resolves top or bottom edge, never on top of the graph. Definition cards (NP definition, the iff, the checklist) are `Text`/`MathTex` in a thin rounded `Rectangle`. Keep ≤ one equation on screen at a time.

## Phase 3 — Animation scaffold (per Scene class)

### `S1_Hook` — the two questions
- **Initial state:** empty stage. Six gray vertices fade in on hexagon positions with white A–F labels; *then* BLUE edges draw in via `LaggedStart(Create)` — nodes before edges, so the eye learns "people, then friendships."
- **Directing the eye:** when posing "clique," the trio {A,B,F} is the only saturated thing — recolor YELLOW + fill their triangle YELLOW(0.2) + a single `Indicate`. For "independent set," return them neutral and pulse a *non-adjacent* trio GREEN briefly (preview, don't dwell).
- **Spatial transformation:** none yet — this is establishment. The two questions land as corner labels with a `?` between.
- **Math sync:** "largest clique?" (YELLOW) upper-left, "largest independent set?" (GREEN) upper-right appear exactly as each is spoken.
- **Cognitive purpose:** install the anchor graph + the two color-coded questions. Plant "same problem" as a promise.

### `S2_Witness` — membership in NP
- **Initial state:** the same graph, dimmed to 25% — we're now talking *about* it, not *in* it.
- **Directing the eye:** a faint `2^n` ticks/flickers over the dim graph (the explosion of candidate sets) — deliberately overwhelming for ~1.5s, then it all clears and ONLY the 3 witness vertices light GREEN. Contrast = relief.
- **Spatial transformation:** the verification is a **probe**: a short `DashedLine` reaches across each of the 3 pairs, finds nothing, and resolves into a green `\checkmark`. Three probes via `LaggedStart` — "none, none, none."
- **Math sync:** the word "witness" (ORANGE) tags the trio as they light up; the NP definition card writes on only after all 3 checks pass, then `Circumscribe`.
- **Cognitive purpose:** *find = hard (2^n), check = easy (3 glances).* That gap is NP.

### `S3_NPvsNPC` — the landscape
- **Initial state:** graph gone. Black stage.
- **Directing the eye:** a large RED-outlined translucent ellipse "NP" fades in with scattered white problem-dots; then a smaller RED inner ellipse "NP-complete" appears — the eye is pulled inward by containment.
- **Spatial transformation:** arrows from many outer NP dots all `GrowArrow` *inward* to the inner circle (every problem reduces into the hardest ones). Then label one inner dot "Clique" (RED), and place an "Independent Set" dot *outside* the inner circle with a floating `?`.
- **Math sync:** labels only; keep it a picture, not algebra.
- **Cognitive purpose:** NP = big club (easy to check); NP-complete = inner circle (hardest, all-connected by reductions); Clique is in it, Independent Set's status is the open question.

### `S4_Reduction` — what a reduction accomplishes
- **Initial state:** an ORANGE rounded `Rectangle` center labeled "REDUCTION", empty.
- **Directing the eye:** an input card `MathTex("A")` slides in from the left, passes *through* the box, and emerges on the right `Transform`ed into `MathTex("B")`. Motion left→right = "translation."
- **Spatial transformation:** then build the solver chain: `A → [REDUCTION] → B → [fast solver for B] → answer`, lighting left-to-right with `LaggedStart(Indicate)`. Finally a RED "hardness" glow `Dot` travels the A→B arrow **backwards** (B→A), and the cards relabel A=Clique, B=Independent Set.
- **Math sync:** "YES" stamps mirror on A and B as "answer preserved" is said. `≤ₚ` notation deferred to S7.
- **Cognitive purpose:** a reduction = answer-preserving translator; owning B's solver solves A; therefore hardness flows *backward*; so reduce the KNOWN-hard problem TO the new one.

### `S5_Complement` — run the reduction
- **Initial state:** graph G returns to its exact S1 position, BLUE edges, clean, labeled "G" (corner). The {A,B,F} clique is markable (light YELLOW + faint triangle).
- **Directing the eye:** title morphs `G` → `\bar G`. Then the **flip is the whole show**: all present BLUE edges `FadeOut` together (vanish), beat, then all previously-absent edges `Create` in (appear). Vertices do NOT move — the anchor of the metaphor.
- **Spatial transformation:** the headline moment — the trio {A,B,F}, after the flip, has *no edges among them*; recolor them YELLOW→GREEN with `.animate.set_color` and drop the YELLOW triangle. `Indicate` the now-empty space between them.
- **Math sync:** a tiny legend "flip: connected ↔ not" near the title during the flip; remove after.
- **Cognitive purpose:** the construction is concrete and fast (one pass), and the clique literally becomes an independent set on the same dots.

### `S6_TriangleFlip` — zoom into the mechanism (`MovingCameraScene`)
- **Initial state:** inherit the flipped graph; camera `scale(~0.5).move_to` the {A,B,F} triangle so it fills the frame — everything else dims/leaves.
- **Directing the eye:** the 3 internal edges flip **one at a time** (solid BLUE → dashed faint), each flip pulsing, while the fill morphs YELLOW→GREEN — the "all-connected → all-disconnected" claim made literal, edge by edge.
- **Spatial transformation:** then pull back to a side-by-side: YELLOW filled triangle (in G) ⇄ GREEN no-edge triple (in Ḡ) joined by a `DoubleArrow`.
- **Math sync:** the iff writes on last: `\text{k-clique in } G \iff \text{k-ind. set in } \bar G`, then `Circumscribe`.
- **Cognitive purpose:** the equivalence is exact and bidirectional — *why* the reduction is valid, not just *that* it happens.

### `S7_Synthesis` — the two-step recipe & why
- **Initial state:** clean stage; "Clique" and "Independent Set" labels.
- **Directing the eye:** draw the ORANGE `≤ₚ` reduction arrow Clique→Independent Set. Then a checklist builds: ✓ "in NP (witness)" [GREEN check], ✓ "Clique ≤ₚ it" [GREEN check] — two ticks, then the RED "NP-COMPLETE" stamp `Circumscribe`s into being.
- **Spatial transformation:** recall the S3 landscape; slide the "Independent Set" dot from outside *into* the RED inner circle — it joins the hardest club. Final shot: G and Ḡ side by side, the trio YELLOW vs GREEN, held on a slow `wait`, then fade all.
- **Math sync:** `\leq_p` on the arrow; checklist is `Text` + green `\checkmark`.
- **Cognitive purpose:** the payoff — NP membership + reduction-from-known-NPC = NP-complete; and the meta-lesson: never prove hardness from scratch.

## Phase 4 — "Watch out" warnings

1. **Don't let the complement edges read as clutter.** G has 8 edges, Ḡ has 7; if you draw both at once it's spaghetti. Always `FadeOut` G's edges *fully* before `Create`-ing Ḡ's, and never label individual complement edges — the flip must read as one clean inversion, not a new random graph.
2. **The YELLOW→GREEN recolor is sacred — protect it.** Nothing else on screen may be yellow or green during S5's flip. Dim/neutralize all other vertices and edges (gray/blue) so the trio's color change is the only chromatic event. If a stray label is green, the "aha" is muddied.
3. **Keep vertex positions pixel-identical across S1/S5/S6/S7.** Factor positions into one module-level dict and reuse it. If the hexagon drifts even slightly between scenes, the "same six people" illusion breaks and the negative metaphor dies. Also: nodes-before-edges on every build, and never animate more than one transform per beat (no simultaneous flip + zoom + relabel).
