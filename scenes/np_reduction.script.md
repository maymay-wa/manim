# Clique → Independent Set: a reduction, and what NP-completeness means — script

**Topic:** Why Clique and Independent Set are secretly the same problem — and how that proves Independent Set is NP-complete. Covers: what a reduction accomplishes, NP vs NP-complete, membership in NP via a witness, then the reduction to a known NP-complete problem, and *why* you'd ever do that.
**Target length:** ~5:00 (≈750–800 words narration @ ~150 wpm; TTS runs brisk so waits pad to ~5 min)

## Educational Blueprint (Phase 1)

- **Core Concept:** To prove a new problem (Independent Set) is NP-complete you do two things — (1) show it's in NP by exhibiting a *witness* you can verify fast, and (2) reduce a *known* NP-complete problem (Clique) to it. The Clique→Independent-Set reduction is the **complement graph**: flip every edge, and a clique becomes an independent set on the same vertices.
- **Tangible Anchor:** ONE concrete friendship graph of 6 people (A–F). "Clique" = a group who are *all* mutual friends; "Independent Set" = a group of *total strangers*. Everything is taught on this one graph — including the edge-flip into its complement.
- **"Aha!" Mechanism:** A clique = *every* internal pair is connected. Flip every edge and *every* one of those pairs becomes disconnected — so the all-connected set becomes the all-disconnected set. Clique-in-G ⇔ Independent-Set-in-Ḡ, exactly, on the same vertices.
- **Palette:** present edge / friendship = **BLUE**; the clique (all-mutually-connected) = **YELLOW**; the independent set (all-mutually-non-connected) = **GREEN**; the reduction/flip machine = **ORANGE**; hardness / NP-complete = **RED**. One color = one concept everywhere. The 3 anchor vertices are colored YELLOW as a clique in G and recolored GREEN as an independent set in Ḡ — the color change *is* the lesson.

**Scene classes (render order) — one per Act (heavy Acts split):**

1. `S1_Hook`        — Act I: the two questions on one friendship graph
2. `S2_Witness`     — Act II: membership in NP — hard to find, easy to *check* (the witness)
3. `S3_NPvsNPC`     — Act II→III: NP vs NP-complete (the landscape; the inner circle)
4. `S4_Reduction`   — Act III: what a reduction *accomplishes* (the translator; hardness flows backward)
5. `S5_Complement`  — Act IV: run the reduction — build the complement Ḡ, edge-flip
6. `S6_TriangleFlip`— Act IV: zoom into the mechanism — clique ⇔ independent set, the iff
7. `S7_Synthesis`   — Act V: the two-step recipe → Independent Set is NP-complete; *why* you'd do this

---

## Storyboard (Phase 2)

One row = one beat = one idea. Times sum per Act at the bottom.

| #  | Scene class    | Narration (spoken) | On screen (visual) | Manim objects + verb | sec |
|----|----------------|--------------------|--------------------|----------------------|-----|
| 1  | S1_Hook | "Here's a network — six people, and a line between two of them means they're friends." | 6 labeled dots (A–F) fade in around a hexagon; BLUE friendship edges draw in one by one | `Dot`+`Text` labels in `VGroup`; `Line`(BLUE) + `LaggedStart(Create)` | 9 |
| 2  | S1_Hook | "First question: what's the largest *clique* — a group who are ALL friends with each other? These three all know one another." | the 3 clique vertices {A,B,F} glow YELLOW; the triangle of their 3 edges fills YELLOW | `VGroup` recolor; `Polygon`(YELLOW, fill 0.2) + `Create`; `Indicate` | 9 |
| 3  | S1_Hook | "Second question, the mirror image: the largest *independent set* — total strangers, where NO two are friends." | clique fades back to neutral; a different non-adjacent pair/triple pulses GREEN briefly | recolor back; `Indicate`(GREEN) on a stranger pair | 7 |
| 4  | S1_Hook | "Different-sounding questions. By the end you'll see they're secretly the same problem — and that's the key to what makes a problem *hard*." | both phrases "largest clique?" / "largest independent set?" sit top corners; `?` between | `MathTex`/`Text` to corners; `self.wait` | 6 |
| 5  | S2_Witness | "Focus on independent set. *Finding* the biggest one looks brutal — the groups to check explode exponentially." | graph dims to 25%; a counter `2^n` ticks up / many faint candidate subsets flicker | `.set_opacity(0.25)`; `MathTex("2^n")`; `Indicate` flickers | 8 |
| 6  | S2_Witness | "But suppose I *claim* there's an independent set of size three, and hand you these three vertices. Could you check it?" | 3 vertices arrive highlighted GREEN with a label "witness"; rest stays dim | `VGroup` GREEN; `Text("witness", ORANGE)`; `FadeIn` | 8 |
| 7  | S2_Witness | "Easily. Is there an edge between any pair? None. None. None. Verified — in seconds." | check each of 3 pairs: a dashed line probes each pair, turns into a green ✓; "no edge" | `DashedLine` probe + `Checkmark`/`MathTex(\checkmark)`; `LaggedStart` | 9 |
| 8  | S2_Witness | "That handed-over answer is a *witness*. And that's the definition of NP: if the answer is YES, a short witness lets you VERIFY fast — even when FINDING it is hard." | box: "NP = verify a YES with a short witness, quickly"; "find = hard / check = easy" | `Text` definition card; `Circumscribe` | 8 |
| 9  | S3_NPvsNPC | "So NP is the club of problems whose solutions are easy to *check*. It's enormous." | big RED-outlined region labeled "NP" fades in; scattered dots = problems inside | big rounded `Rectangle`/`Ellipse` "NP"; many small `Dot`s | 7 |
| 10 | S3_NPvsNPC | "But inside sits an inner circle: the NP-complete problems — the *hardest* in NP." | a smaller inner blob labeled "NP-complete" (RED) appears inside NP; some dots move into it | inner `Ellipse`(RED); `Dot`s `.animate.move_to` | 8 |
| 11 | S3_NPvsNPC | "Hard in a precise sense: EVERY problem in NP translates into them. Crack one fast, you crack them all." | arrows from outer NP dots all funnel INTO the inner circle | many `Arrow`s `LaggedStart(GrowArrow)` | 8 |
| 12 | S3_NPvsNPC | "Clique is one of these known NP-complete problems. Is independent set just as hard? To find out: a reduction." | "Clique" dot labeled inside inner circle (RED); "Independent Set" dot sits OUTSIDE with a `?` | label two dots; `MathTex("?")`; `self.wait` | 8 |
| 13 | S4_Reduction | "What *is* a reduction? A translator machine. It rewrites any instance of problem A as an instance of B — fast." | box "REDUCTION" (ORANGE); input card "A" slides in left, comes out right as "B" | `Rectangle`(ORANGE) machine; `MathTex("A")`→`MathTex("B")` `Transform` through box | 9 |
| 14 | S4_Reduction | "And it preserves the answer: A says YES exactly when B says YES." | "YES" stamp on A mirrors to "YES" on B; "answer preserved" | `Text("YES")` both sides; `Indicate` | 7 |
| 15 | S4_Reduction | "Why powerful? If I own a fast solver for B, I can solve A: translate, solve, done. So B is at least as hard as A." | A → [reduction] → B → [solver for B] → answer; chain lights up left-to-right | flow `VGroup` of boxes + `Arrow`s; `LaggedStart(Indicate)` | 9 |
| 16 | S4_Reduction | "Hardness flows *backward* along the arrow. So to prove independent set is hard, take a problem KNOWN hard — clique — and reduce it TO independent set." | arrow A→B with a RED "hardness" glow travelling B→A (backward); relabel A=Clique, B=Ind.Set | backward-moving glow `Dot` along arrow; relabel `Transform` | 9 |
| 17 | S5_Complement | "Here's the translation, and it's beautiful. Take clique on graph G." | the S1 graph G returns center, clean, BLUE edges; label "G" corner; clique still markable | recall graph `VGroup`; `Text("G")` | 7 |
| 18 | S5_Complement | "Build the *complement*: same vertices, flip every connection. Friends become strangers; strangers become friends." | title "complement Ḡ"; rule shown: BLUE edge ↔ (no edge) | `MathTex(r"\bar{G}")`; small legend | 6 |
| 19 | S5_Complement | "Watch: present edges vanish…" | every existing BLUE edge fades out together | `LaggedStart(FadeOut)` on all G edges | 6 |
| 20 | S5_Complement | "…and absent edges appear. That's Ḡ. One pass over the pairs — clearly fast." | every previously-absent edge draws in (a different shade BLUE); graph re-densifies | `LaggedStart(Create)` on complement edges | 8 |
| 21 | S5_Complement | "Now the magic: our three friends — the clique — were all connected. After the flip… they're all DISconnected. The clique became an independent set." | the 3 anchor vertices recolor YELLOW→GREEN; show no edges among them now | `VGroup` recolor YELLOW→GREEN; `Indicate`; remove triangle | 10 |
| 22 | S6_TriangleFlip | "Zoom into why this always works. A clique means every pair inside is connected." | camera zooms to just the 3 vertices as a triangle, BLUE edges, YELLOW fill | `MovingCameraScene` zoom; small triangle | 8 |
| 23 | S6_TriangleFlip | "Flip every edge, and every 'connected' pair becomes 'not-connected'. All-connected → all-DISconnected." | the 3 BLUE edges flip to dashed/absent one at a time; fill YELLOW→GREEN | per-edge `Transform`(solid→dashed/`FadeOut`); fill recolor | 9 |
| 24 | S6_TriangleFlip | "That's exactly an independent set. And it runs in reverse: any independent set in Ḡ is a clique back in G." | double arrow ⇄ between a YELLOW triangle (G) and GREEN no-edge triple (Ḡ) | side-by-side mini graphs; `DoubleArrow` | 9 |
| 25 | S6_TriangleFlip | "So a clique of size k in G exists if and only if an independent set of size k exists in Ḡ. The translator is exact." | the iff equation writes on | `MathTex(r"\text{k-clique in }G \iff \text{k-ind.set in }\bar G")`; `Circumscribe` | 8 |
| 26 | S7_Synthesis | "Step back. To find a k-clique in ANY graph, build its complement and find a k-independent-set. Clique reduces to independent set." | `Clique` --ORANGE reduction arrow--> `Independent Set` | two labels + `Arrow`(ORANGE, "≤ₚ"); `Write` | 8 |
| 27 | S7_Synthesis | "Add what we showed at the start: independent set is in NP, with its witness." | checklist item 1 ✓ "in NP (witness)" appears | `Text` checklist; green `\checkmark`; `FadeIn` | 7 |
| 28 | S7_Synthesis | "So: it's in NP, AND a known NP-complete problem reduces to it. That two-step recipe makes it NP-complete too." | checklist item 2 ✓ "Clique ≤ₚ it"; then stamp "NP-COMPLETE" (RED) | second ✓; `Text("NP-COMPLETE", RED)` + `Circumscribe` | 9 |
| 29 | S7_Synthesis | "THIS is why reductions matter: you never prove hardness from scratch — you stand on a problem already known hard, and let difficulty flow across the arrow." | the NP / NP-complete landscape returns; Ind.Set dot slides INTO inner circle | recall landscape; `Dot` `.animate.move_to` inner; `Indicate` | 9 |
| 30 | S7_Synthesis | "Clique and independent set were never two problems. They were one — wearing a photographic negative." | final: graph G and its complement Ḡ side by side, the 3 vertices YELLOW vs GREEN | side-by-side; `FadeIn`; slow `self.wait`; fade all | 9 |

**Act time check:**
I (1–4) = 31s · II witness (5–8) = 33s · NP/NPC (9–12) = 31s · reduction (13–16) = 34s · complement (17–21) = 37s · mechanism (22–25) = 34s · synthesis (26–30) = 42s · **total ≈ 4:22 of animation** (TTS narration ~5:00 with the brisk read + the muxer freeze-pads video to the longer audio).

---

## Narration (full, for read-aloud timing)

**S1_Hook.** Here's a network — six people, and a line between two of them means they're friends. I'm going to ask two questions about this group. First: what's the largest *clique* — a set of people who are ALL friends with each other? Here, these three all know one another. Second, the mirror image: what's the largest *independent set* — a group of total strangers, where NO two are friends? Two very different-sounding questions. By the end of this video you'll see they're secretly the exact same problem — and that fact is the key to understanding what makes a problem hard.

**S2_Witness.** Let's focus on independent set. Finding the biggest one looks brutal — with enough people, the number of groups you'd have to check explodes exponentially. But here's the strange thing. Suppose I *claim* there's an independent set of size three, and I hand you these three vertices. Could you check my claim? Easily. You just look: is there an edge between any two of them? No edge here, none here, none here. Verified, in seconds. That handed-over answer is called a *witness* — or a certificate. And this is the definition of the class NP: problems where, if the answer is YES, there's a short witness that lets you VERIFY it quickly — even if FINDING it is hard.

**S3_NPvsNPC.** So NP is the club of problems whose solutions are easy to check. It's an enormous club. But inside it sits a special inner circle: the NP-complete problems. These are the hardest problems in NP — hard in a very precise sense. Every single problem in NP can be translated into them. So if you ever found a fast algorithm for just ONE NP-complete problem, you'd instantly have one for ALL of NP. They're all chained together. Clique is one of these known NP-complete problems. The question we care about: is independent set also this hard? To find out, we use a reduction.

**S4_Reduction.** What is a reduction? Think of it as a translator machine. It takes any instance of problem A and rewrites it as an instance of problem B — fast — so that the answer is preserved: A says yes exactly when B says yes. Why is that powerful? If I have a fast solver for B, I can now solve A: translate, solve, done. So B is at least as hard as A. Hardness flows backward through the arrow. That's the move. To prove independent set is hard, I'll take a problem already KNOWN to be hard — clique — and reduce it TO independent set.

**S5_Complement.** Here's the translation, and it's beautiful. Take the clique problem on this graph G. I build a new graph called the complement — same vertices, but I flip every connection. Every pair that was friends becomes strangers; every pair that were strangers becomes friends. Watch: present edges vanish, and absent edges appear. This new graph is G-bar. The whole construction is just one pass over the pairs — clearly fast. And now the magic. Look at our three friends from before, the clique in G. They were all connected. After flipping every edge… they're all DISconnected. The clique just became an independent set — on the very same three vertices.

**S6_TriangleFlip.** Let's zoom into why this always works. A clique means every pair inside it is connected. Flipping every edge turns every one of those connected pairs into a not-connected pair. So a set that was all-connected becomes all-DISconnected — which is exactly an independent set. And it runs in reverse too: any independent set in G-bar is a clique back in G. So a clique of size k in G exists if and only if an independent set of size k exists in G-bar. The translator is exact — no information lost.

**S7_Synthesis.** Now step back and see what we built. To find a k-clique in ANY graph, just build its complement and find a k-independent-set there. Clique reduces to independent set. Combine that with what we showed at the start — independent set is in NP, with its witness. So: it's in NP, AND a known NP-complete problem reduces to it. That's the two-step recipe, and it makes independent set NP-complete too. THIS is why reductions matter. You never prove a new problem is hard from scratch. You stand on the shoulders of one already known to be hard, and let the difficulty flow across the arrow. Clique and independent set were never two problems. They were one — wearing a photographic negative.

## Implementation strategy (Phase 3 — the bridge to code)

- **Shared graph object.** Define the 6-vertex friendship graph G ONCE: positions on a hexagon (radius ~2.5), `VERTS = {A..F}` with `Dot`+`Text` labels, and an explicit `G_EDGES` list. A helper `build_graph(edges, ...)` returns a `VGroup` of edge `Line`s keyed by frozenset pair so scenes can address individual edges. Anchor clique = `{A, B, F}` (edges AB, AF, BF all present in G).
- **`G_EDGES`** (8): AB, AF, BF, BC, CD, DE, EF, AD. Complement `Ḡ_EDGES` (7) = all pairs minus G_EDGES = AC, AE, BD, BE, CE, CF, DF. Verify {A,B,F} has no internal edge in the complement (it doesn't — that's the point).
- **Identity-preserving recolor.** The 3 anchor vertices are the load-bearing actors: YELLOW when shown as the clique (S1, S5, S6), recolored to GREEN at the flip to show the *same vertices* are now the independent set. Use `.animate.set_color(GREEN)` on the shared `VGroup`, not a fade-swap.
- **Edge-flip transform (S5/S6).** Don't `FadeOut`→`FadeIn` to a fresh graph. Flip in place: `LaggedStart(FadeOut(all G edges))` then `LaggedStart(Create(complement edges))`, keeping vertices fixed so the eye tracks "same six people, different wiring." In the S6 micro-view, flip the 3 internal edges one at a time (`Transform` solid BLUE → dashed faint) so the all-connected→all-disconnected logic is literal.
- **NP / NP-complete landscape (S3, reused in S7).** Two nested `Ellipse`s (NP outer, RED-outline NP-complete inner) + scattered `Dot`s for problems; `Arrow`s funnel inward. Build as a helper so S7 can recall it and slide the Independent-Set dot into the inner circle.
- **Reduction machine (S4).** An ORANGE `Rectangle` labelled "REDUCTION"; an input `MathTex("A")` passes through and `Transform`s to `MathTex("B")` on the far side. A RED glow `Dot` travels the arrow *backward* (B→A) to visualize "hardness flows backward."
- **`MovingCameraScene`** only for S6 (zoom to the triangle). All others plain `Scene`.
- **Tricky beats:** (1) keep vertex positions identical across S1/S5/S6/S7 so recall reads as the same graph; factor positions into a module-level dict. (2) The witness checks in S7's recall and S2 should reuse the same 3 GREEN vertices for consistency. (3) Don't clutter S5 with all 7 complement edge labels — show the flip as motion, label only Ḡ.
- **No [SORA] b-roll** — pure Manim; the whole video lives on one graph and two Venn-like blobs.
