"""Cardinality of Infinity — Cantor's Diagonal.

Built from scenes/cardinality.script.md + scenes/cardinality.brief.md.
Six scene classes, one Act each:
    S1_TheListGoldStandard  pairing, not counting; build the List (the ruler)
    S2_IntegersOnTheList    ZZ loads onto the List by zig-zag  ("twice infinity")
    S3_RationalsOnTheList   QQ loads via the diagonal sweep of a lattice (dense)
    S4_TheRealsResist       grant a complete list of reals; build d's empty vessel
    S5_TheDiagonal          THE AHA — diagonalize; the honest dual-rep catch
    S6_NoBiggestList        uncountable; aleph_0 < |R|; the power-set tower

Palette is load-bearing (one color = one concept, never reused):
    NAT  = YELLOW  the Naturals / the List / row indices  (the ruler)
    INT  = BLUE    the Integers
    RAT  = GREEN   the Rationals
    REAL = RED     the Reals / the uncountable "other"
    DIAG = GOLD    the constructed diagonal number d  (the only glow in frame)
    PAIR = GREY_B  the pairing arrows (the bijection itself)
A set keeps its color through every transform; GOLD tints only d.

Render each, then stitch:
    render.sh concat cardinality_full S1_TheListGoldStandard S2_IntegersOnTheList \
        S3_RationalsOnTheList S4_TheRealsResist S5_TheDiagonal S6_NoBiggestList
"""
from manim import *
import numpy as np

# ---- Palette ----
NAT = YELLOW      # naturals / the List / row indices
INT = BLUE        # integers
RAT = GREEN       # rationals
REAL = RED        # reals / the uncountable
DIAG = GOLD       # the constructed diagonal number d
PAIR = GREY_B     # pairing arrows
DIM = GREY_D      # retired information
BG = "#0E0E12"    # deep near-black background


# ---------------------------------------------------------------------------
# Shared helpers (the recurring objects of the whole video)
# ---------------------------------------------------------------------------
def make_list(n=5, font_size=34, slot_w=1.7, slot_h=0.6, row_buff=0.42):
    """The infinite numbered List: yellow index rows + an empty slot each.

    Returns a VGroup with attributes .indices, .slots, .rows, .vdots so later
    scenes drop values into the *same* geometry. Lives on the left third.
    """
    rows = VGroup()
    indices, slots = [], []
    for i in range(1, n + 1):
        idx = MathTex(rf"{i}.", color=NAT, font_size=font_size)
        slot = RoundedRectangle(
            width=slot_w, height=slot_h, corner_radius=0.08,
            stroke_color=DIM, stroke_width=1.5, fill_opacity=0.0,
        )
        row = VGroup(idx, slot).arrange(RIGHT, buff=0.28)
        rows.add(row)
        indices.append(idx)
        slots.append(slot)
    rows.arrange(DOWN, buff=row_buff, aligned_edge=LEFT)
    vdots = MathTex(r"\vdots", color=NAT, font_size=font_size)
    vdots.next_to(rows, DOWN, buff=0.18).align_to(indices[0], LEFT).shift(RIGHT * 0.06)

    group = VGroup(rows, vdots)
    group.indices = VGroup(*indices)
    group.slots = VGroup(*slots)
    group.rows = rows
    group.vdots = vdots
    return group


def make_decimal_rows(matrix, color=REAL, font_size=30, digit_buff=0.1, row_buff=0.5):
    """Rows of infinite decimals 0.d d d d ... on a real digit grid.

    Returns (rows VGroup, cells) where cells[i][j] is the j-th digit MathTex of
    row i, so the diagonal is exactly [cells[k][k] for k in range(n)].
    """
    rows = VGroup()
    cells = []
    for r in matrix:
        prefix = MathTex("0.", color=color, font_size=font_size)
        digit_mobs = [MathTex(str(d), color=color, font_size=font_size) for d in r]
        tail = MathTex(r"\ldots", color=color, font_size=font_size)
        row = VGroup(prefix, *digit_mobs, tail).arrange(RIGHT, buff=digit_buff)
        rows.add(row)
        cells.append(digit_mobs)
    rows.arrange(DOWN, buff=row_buff, aligned_edge=LEFT)
    return rows, cells


def gold_halo(mob, buff=0.14):
    """A soft gold halo — the only 'heat' in the video, reserved for d."""
    return SurroundingRectangle(
        mob, color=DIAG, buff=buff, corner_radius=0.1, stroke_width=2.5,
    ).set_opacity(0.85)


# The 5x5 decimal grid shared by S4 and S5 (rebuilt per scene; each renders
# independently).  Diagonal = 3,7,5,2,5.  Rule d_k = 4 if diag_k==5 else 5
# gives d = 0.5 5 4 5 4  -- digits in {4,5} ONLY (never 0 or 9), so d has a
# unique decimal expansion and the 0.4(9)=0.5(0) twin can never rescue a row.
DECIMAL_MATRIX = [
    [3, 1, 4, 1, 5],
    [2, 7, 1, 8, 2],
    [1, 4, 5, 9, 2],
    [7, 1, 8, 2, 8],
    [9, 0, 4, 5, 5],
]
DIAG_DIGITS = [DECIMAL_MATRIX[k][k] for k in range(5)]      # 3,7,5,2,5
D_DIGITS = [4 if d == 5 else 5 for d in DIAG_DIGITS]        # 5,5,4,5,4
assert all(x in (4, 5) for x in D_DIGITS), "d's digits must be 4 or 5 only"


# ---------------------------------------------------------------------------
# S1 — Hook & Anchor
# ---------------------------------------------------------------------------
class S1_TheListGoldStandard(Scene):
    def construct(self):
        self.camera.background_color = BG

        # --- Beat 1: two unlabeled clusters of 5 dots, equal weight ---
        left = VGroup(*[Dot(color=GREY_A, radius=0.13) for _ in range(5)])
        left.arrange(DOWN, buff=0.5).shift(3.2 * LEFT)
        right = VGroup(*[Dot(color=GREY_A, radius=0.13) for _ in range(5)])
        right.arrange(DOWN, buff=0.5).shift(3.2 * RIGHT)
        # gentle jitter so they read as "clusters", not a tidy column
        for grp in (left, right):
            for d in grp:
                d.shift(np.array([np.random.uniform(-0.4, 0.4),
                                  np.random.uniform(-0.15, 0.15), 0]))
        q = Text("Which group is bigger?", font_size=34, color=GREY_A).to_edge(UP)

        self.play(FadeIn(q, shift=0.3 * DOWN))
        self.play(LaggedStart(*[GrowFromCenter(d) for d in (*left, *right)],
                              lag_ratio=0.08), run_time=1.6)
        self.wait(0.8)

        # --- Beat 2: pair them up, one at a time, nothing left over ---
        arrows = VGroup(*[
            Arrow(l.get_center(), r.get_center(), buff=0.18,
                  color=PAIR, stroke_width=3, max_tip_length_to_length_ratio=0.06)
            for l, r in zip(left, right)
        ])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows],
                              lag_ratio=0.4), run_time=2.6)
        self.wait(0.8)

        # --- Beat 3: the thesis card -> shrinks to a corner note ---
        thesis = Text("same size  =  perfect pairing", font_size=40, color=WHITE)
        self.play(FadeOut(arrows), FadeOut(left), FadeOut(right), FadeOut(q))
        self.play(Write(thesis))
        self.wait(0.8)
        corner = Text("same size = perfect pairing", font_size=22, color=GREY_B)
        corner.to_corner(UR, buff=0.4)
        self.play(Transform(thesis, corner))
        self.wait(0.3)

        # --- Beat 4: build the List (the ruler) on the left third ---
        lst = make_list(5).to_edge(LEFT, buff=0.9).shift(UP * 0.2)
        self.play(LaggedStart(*[Write(idx) for idx in lst.indices],
                              lag_ratio=0.35), run_time=2.2)
        self.play(Write(lst.vdots))
        self.wait(0.3)
        self.play(LaggedStart(*[Create(s) for s in lst.slots],
                              lag_ratio=0.25), run_time=2.0)
        self.wait(0.5)

        # --- Beat 5: the word 'countable' under a brace ---
        brace = Brace(lst.rows, RIGHT, color=NAT)
        word = Text("countable", font_size=30, color=NAT)
        word.next_to(lst.rows, DOWN, buff=0.9).align_to(lst.rows, LEFT).shift(RIGHT * 0.3)
        self.play(GrowFromCenter(brace))
        self.play(Write(word))
        self.wait(0.6)

        # --- Beat 6: rest frame — the empty slots invite ---
        self.play(FadeOut(brace))
        self.play(LaggedStart(*[Indicate(s, color=NAT, scale_factor=1.08)
                                for s in lst.slots], lag_ratio=0.2), run_time=2.0)
        self.wait(1.2)


# ---------------------------------------------------------------------------
# S2 — Deconstruction I: the integers ("twice as many")
# ---------------------------------------------------------------------------
class S2_IntegersOnTheList(Scene):
    def construct(self):
        self.camera.background_color = BG

        # The List, waiting (slightly dim — never fill the slots)
        lst = make_list(5).to_edge(LEFT, buff=0.9).shift(UP * 0.2)
        lst.indices.set_opacity(0.6)
        lst.vdots.set_opacity(0.6)
        lst.slots.set_stroke(opacity=0.5)
        self.add(lst)
        self.play(lst.indices.animate.set_opacity(1.0),
                  lst.vdots.animate.set_opacity(1.0),
                  lst.slots.animate.set_stroke(opacity=1.0), run_time=0.6)

        # --- Beat 1: the blue number line ---
        nl = NumberLine(
            x_range=[-3, 3, 1], length=6.6, include_numbers=True, color=INT,
            label_direction=UP, font_size=24,
        ).to_edge(UP, buff=1.1).shift(RIGHT * 1.6)
        nl.numbers.set_color(INT)
        title = Text("the integers", font_size=28, color=INT).next_to(nl, UP, buff=0.35)
        self.play(Create(nl), FadeIn(title, shift=0.2 * DOWN))
        self.wait(0.5)

        # --- Beat 2: bias the viewer wrong -> "x2?" ---
        neg = VGroup(*[nl.numbers[i] for i in range(3)])  # -3,-2,-1
        ghost = Text("×2 ?", font_size=44, color=GREY_B).set_opacity(0.55)
        ghost.next_to(nl, DOWN, buff=0.5).shift(LEFT * 1.5)
        self.play(Indicate(neg, color=PINK, scale_factor=1.2))
        self.play(FadeIn(ghost, scale=1.2))
        self.wait(0.6)
        self.play(FadeOut(ghost))

        # --- Beat 3: the zig-zag path 0 -> +1 -> -1 -> +2 -> -2 ---
        order = [0, 1, -1, 2, -2]
        arcs = VGroup()
        for a, b in zip(order, order[1:]):
            arc = ArcBetweenPoints(
                nl.n2p(a) + 0.12 * UP, nl.n2p(b) + 0.12 * UP,
                angle=-PI / 2, color=INT, stroke_width=3,
            )
            arcs.add(arc)
        self.play(LaggedStart(*[Create(a) for a in arcs],
                              lag_ratio=0.5), run_time=3.0)
        self.wait(0.6)

        # --- Beat 4: load each integer into a yellow row slot ---
        tokens = VGroup(*[
            MathTex(str(v), color=INT, font_size=34).move_to(nl.n2p(v) + 0.55 * DOWN)
            for v in order
        ])
        self.play(LaggedStart(*[FadeIn(t, scale=0.7) for t in tokens],
                              lag_ratio=0.15), run_time=1.2)
        moves = [t.animate.move_to(lst.slots[i].get_center())
                 for i, t in enumerate(tokens)]
        self.play(LaggedStart(*moves, lag_ratio=0.4), run_time=3.2)
        self.play(FadeOut(arcs))
        self.wait(0.6)

        # --- Beat 5: every integer has an address (-1000) ---
        tok = MathTex("-1000", color=INT, font_size=36).to_edge(RIGHT, buff=1.2).shift(UP * 0.5)
        self.play(FadeIn(tok, shift=0.3 * DOWN))
        arrow = Arrow(tok.get_left(), lst.slots[4].get_right(),
                      color=PAIR, buff=0.2, stroke_width=3)
        addr = MathTex(r"\to\ \text{row } 2001", color=GREY_B, font_size=26)
        addr.next_to(tok, DOWN, buff=0.3)
        check = Text("✓", font_size=40, color=RAT).next_to(addr, RIGHT, buff=0.25)
        self.play(GrowArrow(arrow), Write(addr))
        self.play(Write(check))
        self.wait(0.6)

        # --- Beat 6: ZZ is countable ---
        self.play(FadeOut(arrow), FadeOut(tok), FadeOut(addr), FadeOut(check))
        cap = Text("ℤ is countable", font_size=32, color=INT)
        cap.next_to(lst.rows, DOWN, buff=0.9).align_to(lst.rows, LEFT)
        self.play(Indicate(nl, color=INT, scale_factor=1.03),
                  Indicate(lst.indices, color=NAT, scale_factor=1.05))
        self.play(Write(cap))
        self.wait(1.2)


# ---------------------------------------------------------------------------
# S3 — Deconstruction II / Generalize: the rationals ("infinitely dense")
# ---------------------------------------------------------------------------
class S3_RationalsOnTheList(MovingCameraScene):
    def construct(self):
        self.camera.background_color = BG

        # The List, waiting (dim indices/strokes only — never fill the slots)
        lst = make_list(5).to_edge(LEFT, buff=0.9).shift(UP * 0.2)
        lst.indices.set_opacity(0.55)
        lst.vdots.set_opacity(0.55)
        lst.slots.set_stroke(opacity=0.5)
        self.add(lst)

        # --- Beat 1: the dense cloud of fractions on 0->1 ---
        seg = NumberLine(x_range=[0, 1, 1], length=6.0, color=RAT,
                         include_numbers=True, font_size=24).shift(RIGHT * 2 + UP * 1.0)
        cloud = VGroup()
        for (p, q) in [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5),
                       (2, 5), (3, 5), (4, 5), (1, 6), (5, 6)]:
            x = p / q
            dot = Dot(seg.n2p(x), color=RAT, radius=0.05)
            lab = MathTex(rf"\tfrac{{{p}}}{{{q}}}", color=RAT, font_size=22)
            lab.next_to(dot, UP, buff=0.12)
            cloud.add(VGroup(dot, lab))
        title = Text("the rationals", font_size=28, color=RAT).next_to(seg, UP, buff=0.6)
        self.play(Create(seg), FadeIn(title, shift=0.2 * DOWN))
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cloud],
                              lag_ratio=0.12), run_time=2.4)
        self.wait(0.5)

        # --- Beat 2: zoom into the gap 0 -> 1/2; it never empties ---
        self.camera.frame.save_state()
        more = VGroup()
        for (p, q) in [(1, 7), (1, 8), (1, 9), (2, 7), (2, 9), (3, 7), (1, 10), (3, 10)]:
            x = p / q
            if x < 0.52:
                dot = Dot(seg.n2p(x), color=RAT, radius=0.03)
                more.add(dot)
        self.play(self.camera.frame.animate.scale(0.42).move_to(seg.n2p(0.25) + 0.3 * UP),
                  run_time=2.0)
        self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in more],
                              lag_ratio=0.1), run_time=1.8)
        self.wait(0.6)
        self.play(Restore(self.camera.frame), run_time=1.6)

        # --- Beat 3a: cloud slides aside & dims; a better organization ---
        cue = Text("organize all of them", font_size=26, color=GREY_B)
        cue.next_to(seg, DOWN, buff=0.4)
        self.play(cloud.animate.set_opacity(0.3), FadeOut(more),
                  FadeIn(cue, shift=0.2 * UP))
        self.wait(0.4)
        self.play(FadeOut(cloud), FadeOut(seg), FadeOut(title), FadeOut(cue))

        # --- Beat 3b: the lattice grows fresh (numerator x denominator) ---
        N = 4
        grid = VGroup()
        cell_pos = {}
        for q in range(1, N + 1):          # denominator -> row
            for p in range(1, N + 1):      # numerator   -> col
                m = MathTex(rf"\tfrac{{{p}}}{{{q}}}", color=RAT, font_size=30)
                m.move_to(np.array([1.0 + (p - 1) * 1.15, 1.6 - (q - 1) * 1.15, 0]))
                grid.add(m)
                cell_pos[(p, q)] = m
        num_lbl = MathTex(r"p \to", color=GREY_B, font_size=26).next_to(
            cell_pos[(N, 1)], RIGHT, buff=0.3)
        den_lbl = MathTex(r"q \downarrow", color=GREY_B, font_size=26).next_to(
            VGroup(cell_pos[(1, 1)], cell_pos[(1, N)]), LEFT, buff=0.35)
        self.play(LaggedStart(*[FadeIn(m, scale=0.6) for m in grid],
                              lag_ratio=0.05), run_time=2.4)
        self.play(FadeIn(num_lbl), FadeIn(den_lbl))
        # the [0,1] fractions were a subset all along
        self.play(*[Indicate(cell_pos[k], color=RAT, scale_factor=1.25)
                    for k in [(1, 2), (1, 3), (2, 3)]], run_time=1.2)
        self.wait(0.5)

        # --- Beat 4: the diagonal sweep through the lattice ---
        sweep_order = [(1, 1), (2, 1), (1, 2), (3, 1), (2, 2), (1, 3),
                       (4, 1), (3, 2), (2, 3), (1, 4)]
        path = VMobject(color=RAT, stroke_width=3)
        path.set_points_as_corners([cell_pos[k].get_center() for k in sweep_order])
        self.play(Create(path), run_time=2.6)
        self.wait(0.4)

        # --- Beat 5: peel off into rows; skip the duplicates (2/2) ---
        loaded, slot_i = [], 0
        anims = []
        for (p, q) in sweep_order:
            if np.gcd(p, q) != 1:                      # duplicate (e.g. 2/2)
                anims.append(cell_pos[(p, q)].animate.set_opacity(0.2))
                continue
            if slot_i < 5:
                cp = cell_pos[(p, q)].copy()
                anims.append(cp.animate.move_to(lst.slots[slot_i].get_center()).scale(0.9))
                loaded.append(cp)
                self.add(cp)
                slot_i += 1
        self.play(lst.indices.animate.set_opacity(1.0),
                  lst.slots.animate.set_stroke(opacity=1.0), run_time=0.4)
        self.play(LaggedStart(*anims, lag_ratio=0.35), run_time=4.0)
        self.wait(0.6)

        # --- Beat 6: negatives ride along; QQ is countable ---
        mirror = Text("…and the negatives, by the same zig-zag", font_size=22,
                      color=GREY_B).to_edge(DOWN, buff=1.3)
        self.play(FadeIn(mirror, shift=0.2 * UP))
        checks = VGroup(
            Text("ℕ ✓", font_size=30, color=NAT),
            Text("ℤ ✓", font_size=30, color=INT),
            Text("ℚ ✓", font_size=30, color=RAT),
        ).arrange(RIGHT, buff=0.7).to_edge(DOWN, buff=0.5)
        self.play(LaggedStart(*[Write(c) for c in checks], lag_ratio=0.4),
                  run_time=1.8)
        self.wait(0.4)

        # --- Beat 7: false certainty held; the reals wait offstage ---
        glow = VGroup(*[Dot(np.array([np.random.uniform(-5, 5), -3.9, 0]),
                            color=REAL, radius=0.05).set_opacity(0.5)
                        for _ in range(28)])
        self.play(LaggedStart(*[Indicate(c, scale_factor=1.15) for c in checks],
                              lag_ratio=0.2),
                  FadeIn(glow, shift=0.3 * UP), run_time=1.5)
        self.wait(1.5)


# ---------------------------------------------------------------------------
# S4 — Micro view / setup: grant a complete list of reals
# ---------------------------------------------------------------------------
class S4_TheRealsResist(Scene):
    def construct(self):
        self.camera.background_color = BG

        # --- Beat 1: the reals on [0,1], as full decimals ---
        nl = NumberLine(x_range=[0, 1, 0.25], length=6.0, color=REAL,
                        include_numbers=True, font_size=22).to_edge(UP, buff=1.0).shift(RIGHT * 1.5)
        title = Text("the reals on [0, 1]", font_size=28, color=REAL).next_to(nl, UP, buff=0.35)
        samples = VGroup()
        for x, s in [(0.31415, r"0.31415\ldots"), (0.5, r"0.50000\ldots"),
                     (0.71828, r"0.71828\ldots")]:
            dot = Dot(nl.n2p(x), color=REAL, radius=0.06)
            lab = MathTex(s, color=REAL, font_size=24).next_to(dot, DOWN, buff=0.15)
            samples.add(VGroup(dot, lab))
        self.play(Create(nl), FadeIn(title, shift=0.2 * DOWN))
        self.play(LaggedStart(*[FadeIn(s, scale=0.7) for s in samples],
                              lag_ratio=0.25), run_time=1.8)
        self.wait(0.6)
        self.play(FadeOut(samples), FadeOut(nl), FadeOut(title))

        # --- Beat 2 & 3: refill the List, each row a red infinite decimal ---
        rows, cells = make_decimal_rows(DECIMAL_MATRIX, REAL)
        rows.move_to(LEFT * 1.6 + UP * 0.4)
        indices = VGroup()
        for i, row in enumerate(rows):
            idx = MathTex(rf"{i + 1}.", color=NAT, font_size=32).next_to(row, LEFT, buff=0.4)
            indices.add(idx)
        vdots = MathTex(r"\vdots", color=REAL, font_size=32).next_to(rows, DOWN, buff=0.2)
        vdots.align_to(rows, LEFT).shift(RIGHT * 0.4)

        self.play(LaggedStart(*[Write(idx) for idx in indices], lag_ratio=0.2),
                  LaggedStart(*[Write(row) for row in rows], lag_ratio=0.2),
                  run_time=3.0)
        self.play(Write(vdots))
        self.wait(0.5)

        stamp = Text("assume complete", font_size=30, color=REAL)
        stamp.rotate(12 * DEGREES).to_edge(DOWN, buff=0.8).shift(LEFT * 1.5)
        box = SurroundingRectangle(stamp, color=REAL, buff=0.18, stroke_width=2.5)
        box.rotate(12 * DEGREES, about_point=stamp.get_center())
        self.stamp_group = VGroup(stamp, box)
        self.play(FadeIn(stamp, scale=1.3), Create(box))
        self.wait(0.6)

        # --- Beat 4: positions matter — glint down column 1 ---
        col1 = VGroup(*[cells[i][0] for i in range(5)])
        rest = VGroup(*[cells[i][j] for i in range(5) for j in range(1, 5)])
        self.play(rest.animate.set_opacity(0.3))
        self.play(LaggedStart(*[Indicate(c, color=DIAG, scale_factor=1.3)
                                for c in col1], lag_ratio=0.2), run_time=1.8)
        self.play(rest.animate.set_opacity(1.0))
        self.wait(0.4)

        # --- Beat 5: d's empty vessel — the only glow in frame ---
        slot = RoundedRectangle(width=2.6, height=0.7, corner_radius=0.1,
                                stroke_color=DIAG, stroke_width=2.5, fill_opacity=0.0)
        slot.to_edge(RIGHT, buff=1.2).shift(UP * 0.4)
        halo = gold_halo(slot, buff=0.16)
        qmark = MathTex("?", color=DIAG, font_size=40).move_to(slot)
        label = Text("the number your list forgot?", font_size=20, color=DIAG)
        label.next_to(slot, DOWN, buff=0.35)
        self.play(Create(slot), FadeIn(halo), Write(qmark))
        self.play(FadeIn(label, shift=0.2 * UP))
        self.wait(1.2)


# ---------------------------------------------------------------------------
# S5 — THE AHA: Cantor's diagonal (with the honest dual-rep catch)
# ---------------------------------------------------------------------------
class S5_TheDiagonal(Scene):
    def construct(self):
        self.camera.background_color = BG

        # Rebuild the complete red decimal grid (slightly left, given room).
        rows, cells = make_decimal_rows(DECIMAL_MATRIX, REAL)
        rows.move_to(LEFT * 2.4 + UP * 0.5)
        indices = VGroup()
        for i, row in enumerate(rows):
            idx = MathTex(rf"{i + 1}.", color=NAT, font_size=32).next_to(row, LEFT, buff=0.35)
            indices.add(idx)
        vdots = MathTex(r"\vdots", color=REAL, font_size=32).next_to(rows, DOWN, buff=0.2)
        vdots.align_to(rows, LEFT).shift(RIGHT * 0.4)
        grid_group = VGroup(indices, rows, vdots)
        # desaturate the yellow indices so GOLD owns all the heat
        indices.set_color(GREY_B)
        self.add(grid_group)

        # gold vessel on the right (carried over from S4)
        slot = RoundedRectangle(width=3.0, height=0.7, corner_radius=0.1,
                                stroke_color=DIAG, stroke_width=2.5, fill_opacity=0.0)
        slot.to_edge(RIGHT, buff=0.9).shift(UP * 1.2)
        halo = gold_halo(slot, buff=0.16)
        self.add(slot, halo)

        # --- Beat 1: step the diagonal; lift & glow each hit digit ---
        diag_cells = [cells[k][k] for k in range(5)]
        line = Line(diag_cells[0].get_center(), diag_cells[-1].get_center(),
                    color=DIAG, stroke_width=3)
        self.play(Create(line), run_time=1.5)
        self.play(LaggedStart(*[Circumscribe(c, color=DIAG, fade_out=True)
                                for c in diag_cells], lag_ratio=0.4), run_time=3.0)
        self.wait(0.5)

        # --- Beat 2: assemble the diagonal number 0.d1 d2 ... in the slot ---
        prefix = MathTex("0.", color=DIAG, font_size=40)
        diag_copies = [c.copy().set_color(DIAG) for c in diag_cells]
        target = VGroup(prefix, *diag_copies).arrange(RIGHT, buff=0.12).move_to(slot)
        self.play(
            FadeIn(prefix),
            *[ReplacementTransform(cells[k][k].copy().set_color(DIAG), diag_copies[k])
              for k in range(5)],
            run_time=2.0,
        )
        self.wait(0.5)

        # --- Beat 3: the bounded rule -> every digit becomes a 4 or a 5 ---
        rule = MathTex(r"\text{diag}=5 \rightarrow 4,\quad \text{else} \rightarrow 5",
                       color=DIAG, font_size=30)
        rule.next_to(slot, UP, buff=0.7)
        self.play(Write(rule))
        self.wait(0.4)
        new_digits = [MathTex(str(D_DIGITS[k]), color=DIAG, font_size=40)
                      for k in range(5)]
        for k in range(5):
            new_digits[k].move_to(diag_copies[k])
        self.play(LaggedStart(*[Transform(diag_copies[k], new_digits[k])
                                for k in range(5)], lag_ratio=0.3), run_time=2.4)
        d_label = MathTex("d", color=DIAG, font_size=40).next_to(slot, LEFT, buff=0.3)
        self.play(Write(d_label))
        # pulse {4,5} digits so the eye registers: no 0, no 9 anywhere
        self.play(LaggedStart(*[Indicate(diag_copies[k], color=DIAG, scale_factor=1.3)
                                for k in range(5)], lag_ratio=0.15), run_time=1.6)
        self.wait(0.5)

        # --- Beat 4: could d be row 1?  align first digits ---
        r1box = SurroundingRectangle(rows[0], color=REAL, buff=0.1, stroke_width=2)
        pair = VGroup(
            SurroundingRectangle(cells[0][0], color=DIAG, buff=0.06, stroke_width=2.5),
            SurroundingRectangle(diag_copies[0], color=DIAG, buff=0.06, stroke_width=2.5),
        )
        self.play(Create(r1box))
        self.play(Create(pair))
        self.wait(0.6)
        self.play(FadeOut(r1box), FadeOut(pair))

        # --- Beat 5: the red X march down the diagonal ---
        crosses = VGroup(*[
            Cross(cells[k][k], stroke_color=REAL, stroke_width=5).scale(1.3)
            for k in range(5)
        ])
        self.play(LaggedStart(*[Create(x) for x in crosses],
                              lag_ratio=0.45), run_time=3.0)
        self.wait(0.6)

        # --- Beat 6: d matches nothing; it sits apart, gold and alone ---
        self.play(rows.animate.set_opacity(0.45), indices.animate.set_opacity(0.45),
                  Indicate(VGroup(prefix, *diag_copies, d_label),
                           color=DIAG, scale_factor=1.08))
        self.wait(0.8)

        # --- Beat 7: the honest catch — the secret twin ---
        warn = MathTex(r"0.4\overline{9} \;=\; 0.5\overline{0}",
                       color=ORANGE, font_size=40).to_edge(DOWN, buff=1.4)
        link = MathTex(r"=\,?", color=ORANGE, font_size=34).next_to(warn, RIGHT, buff=0.4)
        self.play(Write(warn))
        self.play(FadeIn(link, shift=0.2 * LEFT))
        self.wait(1.0)

        # --- Beat 8: defuse it — d is all 4s and 5s, unique expansion ---
        crossout = Cross(warn, stroke_color=GREY_B, stroke_width=5)
        self.play(warn.animate.set_opacity(0.4), link.animate.set_opacity(0.0),
                  Create(crossout))
        self.play(LaggedStart(*[Indicate(diag_copies[k], color=DIAG, scale_factor=1.3)
                                for k in range(5)], lag_ratio=0.12), run_time=1.6)
        no_twin = Text("no 9, no 0  →  one unique value", font_size=22, color=GREY_B)
        no_twin.next_to(warn, UP, buff=0.3)
        self.play(FadeIn(no_twin, shift=0.2 * UP))
        self.wait(0.8)

        # --- Beat 9: the 'assume complete' assumption breaks; held silence ---
        stamp = Text("assume complete", font_size=30, color=REAL)
        stamp.rotate(12 * DEGREES).to_corner(UL, buff=0.6)
        sbox = SurroundingRectangle(stamp, color=REAL, buff=0.18, stroke_width=2.5)
        sbox.rotate(12 * DEGREES, about_point=stamp.get_center())
        sg = VGroup(stamp, sbox)
        self.play(FadeIn(sg, scale=1.2))
        self.wait(0.5)
        self.play(FadeOut(warn), FadeOut(link), FadeOut(crossout), FadeOut(no_twin))
        self.play(Wiggle(sg), run_time=0.8)
        self.play(FadeOut(sg, scale=0.7))
        # lonely gold d over the dimmed, crossed-out list
        self.play(Indicate(VGroup(prefix, *diag_copies, d_label),
                           color=DIAG, scale_factor=1.1))
        self.wait(1.8)


# ---------------------------------------------------------------------------
# S6 — Synthesis & formalize: no biggest infinity
# ---------------------------------------------------------------------------
class S6_NoBiggestList(Scene):
    def construct(self):
        self.camera.background_color = BG

        # --- Beat 1: any list, same fate — three candidates each escape ---
        title = Text("any list — same fate", font_size=30, color=GREY_B).to_edge(UP, buff=0.5)
        self.play(FadeIn(title, shift=0.2 * DOWN))

        def mini_list(seed):
            rng = np.random.default_rng(seed)
            mat = [[int(x) for x in rng.integers(0, 9, size=3)] for _ in range(3)]
            rows, cells = make_decimal_rows(mat, REAL, font_size=26, row_buff=0.4)
            return rows, cells

        prev = None
        for s in range(3):
            rows, cells = mini_list(s)
            rows.move_to(LEFT * 2.0)
            d = MathTex(r"d = 0.5\overline{45}\ldots", color=DIAG, font_size=30)
            d.next_to(rows, RIGHT, buff=1.2)
            halo = gold_halo(d, buff=0.18)
            line = Line(cells[0][0].get_center(), cells[2][2].get_center(),
                        color=DIAG, stroke_width=3)
            grp = VGroup(rows, line, d, halo)
            if prev is None:
                self.play(FadeIn(rows), run_time=0.6)
                self.play(Create(line), FadeIn(d), FadeIn(halo), run_time=0.8)
            else:
                self.play(ReplacementTransform(prev, grp), run_time=0.9)
            prev = grp
            self.wait(0.4)
        self.play(FadeOut(prev), FadeOut(title))

        # --- Beat 2: the standoff — list vs the refusing point-cloud ---
        lst = make_list(4, slot_w=1.2).scale(0.85).to_edge(LEFT, buff=1.0)
        rng = np.random.default_rng(7)
        cloud = VGroup(*[
            Dot(np.array([rng.uniform(2.0, 5.5), rng.uniform(-2.5, 2.5), 0]),
                color=REAL, radius=0.05)
            for _ in range(60)
        ])
        self.play(FadeIn(lst), LaggedStart(*[GrowFromCenter(d) for d in cloud],
                                           lag_ratio=0.02), run_time=2.0)
        arrows = VGroup(*[
            Arrow(lst.slots[i].get_right(),
                  np.array([rng.uniform(2.2, 5.0), rng.uniform(-2.0, 2.0), 0]),
                  color=PAIR, buff=0.1, stroke_width=2,
                  max_tip_length_to_length_ratio=0.04)
            for i in range(4)
        ])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3),
                  run_time=2.0)
        miss = Text("always lands between points", font_size=22, color=REAL)
        miss.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(miss, shift=0.2 * UP))
        self.wait(0.8)
        self.play(FadeOut(lst), FadeOut(cloud), FadeOut(arrows), FadeOut(miss))

        # --- Beat 3: name them ---
        eq = MathTex(r"|\mathbb{N}|", "=", r"|\mathbb{Z}|", "=", r"|\mathbb{Q}|",
                     "=", r"\aleph_0", font_size=52)
        eq[0].set_color(NAT)
        eq[2].set_color(INT)
        eq[4].set_color(RAT)
        eq[6].set_color(NAT)
        eq.shift(UP * 1.0)
        lt = MathTex(r"\aleph_0", "<", r"|\mathbb{R}|", font_size=52)
        lt[0].set_color(NAT)
        lt[2].set_color(REAL)
        lt.next_to(eq, DOWN, buff=0.7)
        self.play(Write(eq))
        self.wait(0.5)
        self.play(Write(lt))
        self.wait(0.8)
        self.play(FadeOut(eq), FadeOut(lt))

        # --- Beat 4: Cantor's theorem & the unbounded tower ---
        thm = MathTex(r"|S| \;<\; |\mathcal{P}(S)|", color=WHITE, font_size=48)
        thm.shift(UP * 1.5)
        cue = Text("the same diagonal trick", font_size=24, color=GREY_B)
        cue.next_to(thm, DOWN, buff=0.3)
        self.play(Write(thm))
        self.play(FadeIn(cue, shift=0.2 * UP))
        self.wait(0.6)

        tower = MathTex(r"\aleph_0", r"<", r"|\mathbb{R}|", r"<",
                        r"|\mathcal{P}(\mathbb{R})|", r"<", r"\dots",
                        font_size=46)
        tower[0].set_color(NAT)
        tower[2].set_color(REAL)
        tower[4].set_color(PINK)
        tower.next_to(cue, DOWN, buff=0.7)
        self.play(LaggedStart(*[Write(t) for t in tower], lag_ratio=0.3),
                  run_time=2.4)
        self.play(tower.animate.shift(UP * 0.5).set_opacity(0.0),
                  FadeOut(thm), FadeOut(cue), run_time=1.5)

        no_biggest = Text("there is no biggest infinity", font_size=34, color=WHITE)
        self.play(Write(no_biggest))
        self.wait(1.0)
        self.play(FadeOut(no_biggest))

        # --- Beat 5: callback to the pairing image; the reals refuse ---
        left = VGroup(*[Dot(color=GREY_A, radius=0.12) for _ in range(4)])
        left.arrange(DOWN, buff=0.55).shift(3.0 * LEFT)
        right = VGroup(*[Dot(color=REAL, radius=0.12) for _ in range(4)])
        right.arrange(DOWN, buff=0.55).shift(3.0 * RIGHT)
        extra = Dot(color=REAL, radius=0.12).next_to(right, DOWN, buff=0.55)
        self.play(FadeIn(left), FadeIn(right), FadeIn(extra))
        arrows = VGroup(*[
            Arrow(l.get_center(), r.get_center(), buff=0.18, color=PAIR,
                  stroke_width=3, max_tip_length_to_length_ratio=0.06)
            for l, r in zip(left, right)
        ])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3),
                  run_time=1.8)
        qx = Cross(extra, stroke_color=REAL, stroke_width=4).scale(1.4)
        self.play(Create(qx), Indicate(extra, color=REAL, scale_factor=1.4))
        self.wait(0.6)

        self.play(VGroup(left, right, extra, arrows, qx).animate.set_opacity(0.35))
        title = Text("Cantor's Diagonal", font_size=44, color=WHITE)
        self.play(Write(title))
        self.wait(2.0)
