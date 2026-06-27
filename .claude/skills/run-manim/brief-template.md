# <Video title> — Art Director's Brief

**Topic:** <one line>
**Companion script:** `scenes/<slug>.script.md`
**Reconciliation note:** <only if your audit changed the author's metaphor or palette — say what changed and why, so it's settled before code. Otherwise: "follows the script as written.">

## Phase 1 — Conceptual distillation

- **Subject:** <what we're explaining>
- **Core intuition:** <the one-sentence "aha">
- **Visual metaphor:** <the geometric object being manipulated, and why it's the cleanest choice>

## Phase 2 — Design system & color palette

- **Global aesthetic:** <one line — e.g. "deep-space background, thin neon lines, glowing intersections">
- **Semantic color map** (one color = one concept, never reused):

  | Color (hex / Manim const) | Means | Appears as |
  |---|---|---|
  | `#3BB4C4` (teal) | the derivative / `dx` | the symbol `dx`, the area sliver, the tangent line |
  | `BLUE` | input | the moving point, the input bracket |
  | `YELLOW` | the quantity being explained | … |
  | `GREEN` | the result | … |

- **Typography & layout:** <where geometry lives; where math resolves; `MathTex` for math, `Text` for prose titles>

## Phase 3 — Animation scaffold (per Scene class)

One block per Scene/Act in the script — **use the same class names** so the
implementer can align brief ↔ script ↔ code.

### `S1_Hook` — Act I: Hook & Anchor
- **Initial state:** <what's on screen; what's hidden / dimmed>
- **Directing the eye:** <where they look; how you pull them there>
- **Spatial transformation:** <the exact physical morph — the "verb">
- **Math synchronization:** <when/how the text appears to match the visual>
- **Cognitive purpose:** <what the viewer learns in this window>

### `S2_Deconstruct` — Act II: Geometric deconstruction
- **Initial state:** …
- **Directing the eye:** …
- **Spatial transformation:** …
- **Math synchronization:** …
- **Cognitive purpose:** …

### `S3_Limit` — Act III: Limit / generalization
- …

### `S4_Micro` — Act IV: Zoom into the mechanism
- …

### `S5_Formalize` — Act V: Synthesis & formalization
- …

## Phase 4 — "Watch out" warnings

1. <topic-specific visual pitfall + the fix>
2. <…>
3. <…>
