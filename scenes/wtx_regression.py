"""wᵀx is just the weighted sum you already know.

Seven scenes (one per Act) for the linear-regression / dot-product explainer.
Render order: S1_Hook S2_Stack S3_Transpose S4_DotProduct S5_Matrix S6_Micro S7_Formalize
Palette is role-based and identity-preserving:
    weights w   = GOLD     #F4B942
    features x  = TEAL     #3FC1C9
    prediction  = GREEN    #5CDB6E
    bias b      = VIOLET   #B48EAD
Background #0E1116. The honest total is $229,000 everywhere.
"""

from manim import *

# ---- palette -------------------------------------------------------------
BG = "#0E1116"
W_GOLD = "#F4B942"      # weights
X_TEAL = "#3FC1C9"      # features
Y_GREEN = "#5CDB6E"     # prediction / output
B_VIOLET = "#B48EAD"    # bias
WARM = "#E8EAED"        # neutral / structure
SLATE = "#5A6270"       # guides

# anchor house numbers
W_VALS = [100, 15000, -800]
X_VALS = [1800, 3, 20]
BIAS = 20000
# 100*1800 + 15000*3 + (-800)*20 = 209000 ; + 20000 bias = 229000


# ---- helpers -------------------------------------------------------------
def add_brackets(entries, color=WARM, buff=0.18, tick=0.13):
    """Square matrix brackets hugging a VGroup of entries."""
    h = entries.height + 2 * buff
    lb = VGroup(
        Line([0, h / 2, 0], [0, -h / 2, 0]),
        Line([0, h / 2, 0], [tick, h / 2, 0]),
        Line([0, -h / 2, 0], [tick, -h / 2, 0]),
    ).set_stroke(color, 2.2)
    rb = lb.copy().rotate(PI)
    lb.next_to(entries, LEFT, buff=buff)
    rb.next_to(entries, RIGHT, buff=buff)
    return VGroup(lb, rb)


def col_vector(values, color, scale=1.0, buff=0.34):
    entries = VGroup(*[MathTex(str(v)) for v in values]).arrange(DOWN, buff=buff)
    entries.set_color(color).scale(scale)
    br = add_brackets(entries)
    return VGroup(entries, br)   # grp[0] = entries, grp[1] = brackets


def row_vector(values, color, scale=1.0, buff=0.5):
    entries = VGroup(*[MathTex(str(v)) for v in values]).arrange(RIGHT, buff=buff)
    entries.set_color(color).scale(scale)
    br = add_brackets(entries)
    return VGroup(entries, br)


def make_house(color=WARM):
    """Simple line-art house icon."""
    body = Rectangle(width=1.6, height=1.2, color=color, stroke_width=2.4)
    roof = Polygon([-1.0, 0.6, 0], [1.0, 0.6, 0], [0, 1.5, 0],
                   color=color, stroke_width=2.4)
    door = Rectangle(width=0.4, height=0.6, color=color, stroke_width=2.4)
    door.align_to(body, DOWN).shift(UP * 0.0)
    win = Square(side_length=0.3, color=color, stroke_width=2.0).shift(0.45 * RIGHT + 0.25 * UP)
    return VGroup(body, roof, door, win)


# ==========================================================================
# S1 — Hook & Anchor: the by-hand house-price estimate
# ==========================================================================
class S1_Hook(Scene):
    def construct(self):
        self.camera.background_color = BG

        # --- beat 1: house + ? ------------------------------------------
        house = make_house().scale(1.0).to_edge(LEFT, buff=1.2).shift(DOWN * 0.4)
        q = MathTex("?", color=Y_GREEN).scale(1.4).next_to(house, UP, buff=0.3)
        self.play(FadeIn(house, run_time=0.8))
        self.play(GrowFromCenter(q))
        self.wait(0.4)

        # --- beat 2: teal feature chips ---------------------------------
        feats = ["1800 sqft", "3 beds", "20 yrs"]
        chips = VGroup()
        for f in feats:
            label = Text(f, font_size=26, color=X_TEAL)
            box = SurroundingRectangle(label, color=X_TEAL, buff=0.18,
                                       corner_radius=0.12, stroke_width=2)
            chips.add(VGroup(box, label))
        chips.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        chips.next_to(house, RIGHT, buff=1.0).shift(UP * 0.1)
        self.play(LaggedStart(*[FadeIn(c, shift=LEFT) for c in chips], lag_ratio=0.3))
        self.wait(0.3)

        # --- beat 3: gold price tags ------------------------------------
        tags_txt = [r"\$100/\text{sqft}", r"\$15\text{k}/\text{bed}", r"-\$800/\text{yr}"]
        tags = VGroup()
        for t, c in zip(tags_txt, chips):
            tag = MathTex(t, color=W_GOLD).scale(0.62)
            tag.next_to(c, RIGHT, buff=0.45)
            tags.add(tag)
        self.play(LaggedStart(*[FadeIn(t, scale=1.2) for t in tags], lag_ratio=0.3))
        self.wait(0.5)

        # --- beat 4: longhand line --------------------------------------
        line = MathTex(
            "100", r"\cdot", "1800", "+",
            "15000", r"\cdot", "3", "+",
            "(-800)", r"\cdot", "20", "+",
            "20000",
        ).scale(0.85).to_edge(DOWN, buff=1.6)
        # color: gold coeffs, teal features, violet bias
        for i in [0, 4, 8]:
            line[i].set_color(W_GOLD)
        for i in [2, 6, 10]:
            line[i].set_color(X_TEAL)
        line[12].set_color(B_VIOLET)
        self.play(Write(line), run_time=2.2)
        self.wait(0.4)

        # --- beat 5: bias label -----------------------------------------
        bias_lbl = Text("bias", font_size=22, color=B_VIOLET).next_to(line[12], DOWN, buff=0.25)
        self.play(Indicate(line[12], color=B_VIOLET, scale_factor=1.25),
                  Write(bias_lbl))
        self.wait(0.5)

        # --- beat 6: sum resolves to green box --------------------------
        result = MathTex(r"\approx \$229{,}000", color=Y_GREEN).scale(1.1)
        box = SurroundingRectangle(result, color=Y_GREEN, buff=0.22,
                                   corner_radius=0.12, stroke_width=3)
        res_grp = VGroup(result, box).move_to([house.get_center()[0], q.get_center()[1] + 0.4, 0])
        self.play(
            ReplacementTransform(q.copy(), result),
            FadeIn(box),
            run_time=1.0,
        )
        self.play(Circumscribe(box, color=Y_GREEN, run_time=1.2))
        self.play(FadeOut(q))
        self.wait(1.0)


# ==========================================================================
# S2 — Stack the numbers into two columns
# ==========================================================================
class S2_Stack(Scene):
    def construct(self):
        self.camera.background_color = BG

        # rebuild the longhand line (continuity from S1)
        line = MathTex(
            "100", r"\cdot", "1800", "+",
            "15000", r"\cdot", "3", "+",
            "(-800)", r"\cdot", "20", "+",
            "20000",
        ).scale(0.85).to_edge(UP, buff=1.2)
        for i in [0, 4, 8]:
            line[i].set_color(W_GOLD)
        for i in [2, 6, 10]:
            line[i].set_color(X_TEAL)
        line[12].set_color(B_VIOLET)
        self.add(line)
        self.wait(0.5)

        # target columns
        w_col = col_vector(W_VALS, W_GOLD).move_to(LEFT * 2.2 + DOWN * 0.4)
        x_col = col_vector(X_VALS, X_TEAL).move_to(RIGHT * 2.2 + DOWN * 0.4)
        w_lbl = MathTex("w", color=W_GOLD).scale(1.0).next_to(w_col, DOWN, buff=0.3)
        x_lbl = MathTex("x", color=X_TEAL).scale(1.0).next_to(x_col, DOWN, buff=0.3)

        # the operators/bias dim out; the gold & teal numbers fly to columns
        rest = VGroup(*[line[i] for i in (1, 3, 5, 7, 9, 11, 12)])
        self.play(rest.animate.set_opacity(0.18))

        # gold coeffs detach into w column
        self.play(
            ReplacementTransform(line[0], w_col[0][0]),
            ReplacementTransform(line[4], w_col[0][1]),
            ReplacementTransform(line[8], w_col[0][2]),
            FadeIn(w_col[1]),
            run_time=1.4,
        )
        self.play(Write(w_lbl))
        self.wait(0.3)

        # teal features detach into x column
        self.play(
            ReplacementTransform(line[2], x_col[0][0]),
            ReplacementTransform(line[6], x_col[0][1]),
            ReplacementTransform(line[10], x_col[0][2]),
            FadeIn(x_col[1]),
            run_time=1.4,
        )
        self.play(Write(x_lbl), FadeOut(rest))
        self.wait(0.4)

        # row-pairing dashed guides
        guides = VGroup()
        for i in range(3):
            g = DashedLine(
                w_col[0][i].get_right(), x_col[0][i].get_left(),
                color=SLATE, stroke_width=1.5,
            ).set_opacity(0.6)
            guides.add(g)
        self.play(LaggedStart(*[Create(g) for g in guides], lag_ratio=0.3))
        self.wait(0.6)
        self.play(FadeOut(guides))
        self.wait(0.8)


# ==========================================================================
# S3 — The transpose: tip the weight column onto its side
# ==========================================================================
class S3_Transpose(Scene):
    def construct(self):
        self.camera.background_color = BG

        w_col = col_vector(W_VALS, W_GOLD).move_to(LEFT * 2.6 + DOWN * 0.3)
        x_col = col_vector(X_VALS, X_TEAL).move_to(RIGHT * 2.6 + DOWN * 0.3)
        w_lbl = MathTex("w", color=W_GOLD).next_to(w_col, DOWN, buff=0.3)
        x_lbl = MathTex("x", color=X_TEAL).next_to(x_col, DOWN, buff=0.3)
        self.add(w_col, x_col, w_lbl, x_lbl)
        self.wait(0.5)

        # The transpose tips the gold column onto its side into a horizontal
        # ROW that stays on the LEFT, sitting beside the teal column — so the
        # picture reads "wᵀ (row, left) · x (column, right)".
        wT_entries = VGroup(*[MathTex(str(v), color=W_GOLD) for v in W_VALS]).arrange(RIGHT, buff=0.45)
        wT_entries.move_to([-2.0, x_col.get_center()[1], 0])
        wT_br = add_brackets(wT_entries)
        wT_row = VGroup(wT_entries, wT_br)

        curve = CurvedArrow(
            w_col.get_top() + UP * 0.1, wT_entries.get_top() + UP * 0.25,
            color=W_GOLD, angle=-PI / 2, stroke_width=2.5,
        )

        # the tip: gold entries travel on an arc from column to row
        self.play(
            ReplacementTransform(w_col[0], wT_entries, path_arc=-PI / 2),
            ReplacementTransform(w_col[1], wT_br),
            FadeOut(w_lbl),
            Create(curve),
            run_time=1.8,
        )
        self.play(FadeOut(curve))

        # label morph w -> w^T
        wT_lbl = MathTex("w^{T}", color=W_GOLD).next_to(wT_row, LEFT, buff=0.35)
        self.play(Write(wT_lbl))
        self.wait(0.4)

        # pairing: row entry i (from the left) connects to column entry i
        # (on the right) — the row·column rule, shown left-to-right.
        conn = VGroup()
        for i in range(3):
            p = CurvedArrow(
                wT_entries[i].get_right() + RIGHT * 0.05,
                x_col[0][i].get_left() + LEFT * 0.05,
                color=SLATE, stroke_width=1.6, angle=-PI / 6, tip_length=0.12,
            ).set_opacity(0.6)
            conn.add(p)
        self.play(LaggedStart(*[Create(p) for p in conn], lag_ratio=0.25))
        self.play(LaggedStart(*[Indicate(VGroup(wT_entries[i], x_col[0][i]), color=WARM)
                                for i in range(3)], lag_ratio=0.2))
        self.wait(0.5)
        self.play(FadeOut(conn))
        self.wait(0.8)


# ==========================================================================
# S4 — The dot product: slide, multiply matching slots, sum
# ==========================================================================
class S4_DotProduct(Scene):
    def construct(self):
        self.camera.background_color = BG

        # row on the LEFT, column on the RIGHT — the row·column picture
        x_col = col_vector(X_VALS, X_TEAL).move_to(RIGHT * 2.6 + DOWN * 0.3)
        x_lbl = MathTex("x", color=X_TEAL).next_to(x_col, DOWN, buff=0.3)
        wT_entries = VGroup(*[MathTex(str(v), color=W_GOLD) for v in W_VALS]).arrange(RIGHT, buff=0.45)
        wT_entries.move_to([-2.0, x_col.get_center()[1], 0])
        wT_br = add_brackets(wT_entries)
        wT_row = VGroup(wT_entries, wT_br)
        wT_lbl = MathTex("w^{T}", color=W_GOLD).next_to(wT_row, LEFT, buff=0.35)
        self.add(x_col, x_lbl, wT_row, wT_lbl)
        self.wait(0.5)

        # fade brackets/labels; each product pulls its row entry (from the
        # left) and its column entry (from the right) together into the centre.
        self.play(FadeOut(wT_br), FadeOut(wT_lbl), FadeOut(x_lbl), FadeOut(x_col[1]))

        prod_tex = [r"100\cdot 1800", r"15000\cdot 3", r"-800\cdot 20"]
        products = VGroup(*[MathTex(t, color=Y_GREEN).scale(0.8) for t in prod_tex])
        for i, p in enumerate(products):
            p.move_to([0, 0.85 - 0.85 * i, 0])

        anims = []
        for i in range(3):
            pair = VGroup(wT_entries[i], x_col[0][i])
            anims.append(ReplacementTransform(pair, products[i], path_arc=0.4))
        self.play(LaggedStart(*anims, lag_ratio=0.45), run_time=2.6)
        self.wait(0.5)

        # rewrite products as their values, then sum + bias -> 229,000
        vals = VGroup(
            MathTex("180000", color=Y_GREEN),
            MathTex("+", color=WARM),
            MathTex("45000", color=Y_GREEN),
            MathTex("+", color=WARM),
            MathTex("(-16000)", color=Y_GREEN),
            MathTex("+", color=B_VIOLET),
            MathTex("20000", color=B_VIOLET),
        ).scale(0.8).arrange(RIGHT, buff=0.25).move_to(DOWN * 0.3)
        self.play(
            ReplacementTransform(products[0], vals[0]),
            ReplacementTransform(products[1], vals[2]),
            ReplacementTransform(products[2], vals[4]),
            FadeIn(vals[1]), FadeIn(vals[3]), FadeIn(vals[5]), FadeIn(vals[6]),
            run_time=1.5,
        )
        self.wait(0.6)

        # collapse to the green box
        result = MathTex(r"\$229{,}000", color=Y_GREEN).scale(1.2)
        box = SurroundingRectangle(result, color=Y_GREEN, buff=0.22,
                                   corner_radius=0.12, stroke_width=3)
        res_grp = VGroup(result, box).move_to(UP * 0.2)
        self.play(
            ReplacementTransform(vals, result),
            FadeIn(box),
            Flash(ORIGIN + UP * 0.2, color=Y_GREEN, line_length=0.4),
            run_time=1.4,
        )

        # caption
        cap = Text("multiply matching slots  ·  sum  ·  one number",
                   font_size=24, color=SLATE).next_to(res_grp, DOWN, buff=0.7)
        self.play(Write(cap))
        self.wait(1.2)


# ==========================================================================
# S5 — Many houses: a grid of the same dot products  (matrix multiply)
# ==========================================================================
class S5_Matrix(MovingCameraScene):
    def construct(self):
        self.camera.background_color = BG

        houses = [
            [1800, 3, 20],
            [1200, 2, 8],
            [2400, 4, 35],
            [950, 1, 5],
        ]
        outs = ["229k", "164k", "292k", "126k"]
        n = len(houses)

        col_xs = [-1.0 + 1.7 * j for j in range(n)]   # grid sits right of centre
        row_ys = [0.85, 0.0, -0.85]

        # teal grid X (on the RIGHT)
        grid = VGroup()
        cells = [[None] * 3 for _ in range(n)]
        for j in range(n):
            for i in range(3):
                c = MathTex(str(houses[j][i]), color=X_TEAL).scale(0.62)
                c.move_to([col_xs[j], row_ys[i], 0])
                cells[j][i] = c
                grid.add(c)
        grid_br = add_brackets(grid, buff=0.28)
        X_lbl = MathTex("X", color=X_TEAL).next_to(grid_br, UP, buff=0.25)

        # gold weight ROW on the LEFT, vertically centred on the grid
        wT_entries = VGroup(*[MathTex(str(v), color=W_GOLD).scale(0.62) for v in W_VALS]).arrange(RIGHT, buff=0.4)
        wT_entries.move_to([-4.3, 0, 0])
        wT_br = add_brackets(wT_entries)
        wT_row = VGroup(wT_entries, wT_br)
        wT_lbl = MathTex("w^{T}", color=W_GOLD).scale(0.9).next_to(wT_row, LEFT, buff=0.25)

        # start: gold row (left) + single house column (right), side by side
        single = VGroup(*[cells[0][i] for i in range(3)])
        single_br = add_brackets(single, buff=0.28)
        self.add(wT_row, wT_lbl, single, single_br)
        self.wait(0.6)

        # camera pulls back; clone the single column rightward into the grid
        self.play(self.camera.frame.animate.scale(1.12).move_to(RIGHT * 0.3), run_time=1.0)
        self.play(FadeOut(single_br))
        clone_anims = []
        for j in range(1, n):
            for i in range(3):
                clone_anims.append(FadeIn(cells[j][i], shift=RIGHT * 0.4))
        self.play(LaggedStart(*clone_anims, lag_ratio=0.04), run_time=1.6)
        self.play(FadeIn(grid_br), Write(X_lbl))
        self.wait(0.4)

        # the row is the operator — keep it boxed so the eye holds it on the left
        row_box = SurroundingRectangle(wT_row, color=W_GOLD, buff=0.12, stroke_width=2)
        self.play(Create(row_box))

        # green output cells (invisible, gated by the sweep), below the grid
        out_y = row_ys[-1] - 1.6
        out_cells = VGroup()
        for j in range(n):
            oc = MathTex(outs[j], color=Y_GREEN).scale(0.62)
            oc.move_to([col_xs[j], out_y, 0])
            oc.set_opacity(0)
            out_cells.add(oc)
        out_br = add_brackets(out_cells, buff=0.28)
        out_br.set_opacity(0)
        self.add(out_cells, out_br)

        # the sweep: highlight each column (right) — the boxed row (left) feeds it
        sweep = ValueTracker(-0.5)

        def make_hl():
            j = int(np.clip(np.floor(sweep.get_value() + 0.5), 0, n - 1))
            col = VGroup(*[cells[j][i] for i in range(3)])
            box = SurroundingRectangle(col, color=Y_GREEN, buff=0.18, stroke_width=3)
            link = Line(wT_row.get_right() + RIGHT * 0.1, box.get_left(),
                        color=SLATE, stroke_width=1.8).set_opacity(0.5)
            return VGroup(link, box)
        hl = always_redraw(make_hl)
        self.add(hl)

        for j in range(n):
            out_cells[j].add_updater(
                lambda m, j=j: m.set_opacity(1.0 if sweep.get_value() >= j else 0.0)
            )

        self.play(sweep.animate.set_value(n - 1), run_time=3.4, rate_func=linear)
        for oc in out_cells:
            oc.clear_updaters()
        self.remove(hl)
        self.play(out_br.animate.set_opacity(1.0))
        y_lbl = MathTex(r"\hat{y}", color=Y_GREEN).next_to(out_br, LEFT, buff=0.3)
        self.play(Write(y_lbl))

        # the equation: row (gold) times grid (teal) = row of predictions (green)
        eq = MathTex("w^{T}", "X", "=", r"\hat{y}").scale(0.95)
        eq[0].set_color(W_GOLD)
        eq[1].set_color(X_TEAL)
        eq[3].set_color(Y_GREEN)
        eq.next_to(self.camera.frame.get_top(), DOWN, buff=0.6)
        self.play(Write(eq))
        self.play(Indicate(out_cells, color=Y_GREEN))
        self.wait(1.0)


# ==========================================================================
# S6 — Zoom into ONE cell = one row · one column
# ==========================================================================
class S6_Micro(MovingCameraScene):
    def construct(self):
        self.camera.background_color = BG

        # gold ROW on the left, teal COLUMN on the right (row·column)
        x_col = col_vector(X_VALS, X_TEAL, scale=0.9).move_to(RIGHT * 1.8 + DOWN * 0.2)
        wT_entries = VGroup(*[MathTex(str(v), color=W_GOLD).scale(0.9) for v in W_VALS]).arrange(RIGHT, buff=0.45)
        wT_entries.move_to([-1.6, x_col.get_center()[1], 0])
        wT_br = add_brackets(wT_entries)

        # the green cell, lifted above
        cell_val = MathTex("229k", color=Y_GREEN).scale(0.9)
        cell_box = SurroundingRectangle(cell_val, color=Y_GREEN, buff=0.22, stroke_width=2.5)
        cell = VGroup(cell_box, cell_val).move_to(UP * 2.2)

        wT_lbl = MathTex("w^{T}", color=W_GOLD).next_to(wT_entries, LEFT, buff=0.35)
        x_lbl = MathTex("x", color=X_TEAL).next_to(x_col, DOWN, buff=0.25)

        self.add(cell)
        self.play(self.camera.frame.animate.scale(0.95).move_to(RIGHT * 0.2 + UP * 0.2))
        self.wait(0.3)

        # bring in the row (left) and column (right) that made it
        self.play(FadeIn(wT_entries), FadeIn(wT_br), Write(wT_lbl))
        self.play(FadeIn(x_col), Write(x_lbl))
        self.wait(0.4)

        # replay the multiply-add in miniature -> symbolic sum inside the cell
        expanded = MathTex("w_1x_1", "+", "w_2x_2", "+", "w_3x_3").scale(0.7)
        for i in [0, 2, 4]:
            expanded[i][:2].set_color(W_GOLD)
            expanded[i][2:].set_color(X_TEAL)
        expanded.move_to(DOWN * 1.8)

        pairs = VGroup()
        for i in range(3):
            pairs.add(VGroup(wT_entries[i].copy(), x_col[0][i].copy()))
        self.play(
            ReplacementTransform(VGroup(*[p[0] for p in pairs]), VGroup(expanded[0][:2], expanded[2][:2], expanded[4][:2])),
            ReplacementTransform(VGroup(*[p[1] for p in pairs]), VGroup(expanded[0][2:], expanded[2][2:], expanded[4][2:])),
            FadeIn(expanded[1]), FadeIn(expanded[3]),
            run_time=1.6,
        )
        self.wait(0.4)

        # tie it back to the cell
        arrow = Arrow(expanded.get_top(), cell.get_bottom(), color=Y_GREEN, buff=0.2,
                      stroke_width=2.5)
        self.play(Create(arrow), Indicate(cell, color=Y_GREEN))
        self.wait(1.0)


# ==========================================================================
# S7 — Synthesis: wᵀx + b as the compact transcription
# ==========================================================================
class S7_Formalize(Scene):
    def construct(self):
        self.camera.background_color = BG

        # the formula, center
        formula = MathTex("w^{T}", "x", "+", "b").scale(1.8)
        formula[0].set_color(W_GOLD)
        formula[1].set_color(X_TEAL)
        formula[3].set_color(B_VIOLET)
        formula.move_to(UP * 1.6)
        self.play(Write(formula), run_time=1.2)
        self.wait(0.5)

        # the original hand-sum below, color-matched
        line = MathTex(
            "100", r"\cdot", "1800", "+",
            "15000", r"\cdot", "3", "+",
            "(-800)", r"\cdot", "20", "+",
            "20000",
        ).scale(0.7).move_to(DOWN * 0.2)
        for i in [0, 4, 8]:
            line[i].set_color(W_GOLD)
        for i in [2, 6, 10]:
            line[i].set_color(X_TEAL)
        line[12].set_color(B_VIOLET)
        self.play(FadeIn(line, shift=UP * 0.3))
        self.wait(0.3)

        # paired indicate: gold, teal, violet
        self.play(Indicate(formula[0], color=W_GOLD),
                  *[Indicate(line[i], color=W_GOLD) for i in [0, 4, 8]])
        self.play(Indicate(formula[1], color=X_TEAL),
                  *[Indicate(line[i], color=X_TEAL) for i in [2, 6, 10]])
        self.play(Indicate(formula[3], color=B_VIOLET),
                  Indicate(line[12], color=B_VIOLET))
        self.wait(0.6)

        # mini regression scatter in the corner
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 5, 1], x_length=2.6, y_length=2.2,
                  axis_config={"include_tip": False, "stroke_color": SLATE,
                               "stroke_width": 2}).to_corner(DR, buff=0.6)
        fit = ax.plot(lambda t: 0.7 * t + 0.6, x_range=[0.3, 4.6], color=Y_GREEN)
        pts = VGroup(*[Dot(ax.c2p(x, 0.7 * x + 0.6 + d), radius=0.04, color=X_TEAL)
                       for x, d in [(0.8, 0.4), (1.6, -0.3), (2.4, 0.3),
                                    (3.2, -0.2), (4.0, 0.25)]])
        self.play(Create(ax), FadeOut(line))
        self.play(Create(fit), FadeIn(pts))

        # map one x up to y-hat on the line
        xp = ax.c2p(2.4, 0)
        yp = ax.c2p(2.4, 0.7 * 2.4 + 0.6)
        dot_x = Dot(xp, radius=0.05, color=X_TEAL)
        dot_y = Dot(yp, radius=0.05, color=Y_GREEN)
        up_arrow = Arrow(xp, yp, color=WARM, buff=0.05, stroke_width=2)
        self.play(FadeIn(dot_x), GrowArrow(up_arrow), FadeIn(dot_y))
        self.wait(0.4)

        # final: box the formula
        box = SurroundingRectangle(formula, color=Y_GREEN, buff=0.3,
                                   corner_radius=0.15, stroke_width=3)
        self.play(formula.animate.move_to(UP * 0.3).scale(1.0))
        box = SurroundingRectangle(formula, color=Y_GREEN, buff=0.3,
                                   corner_radius=0.15, stroke_width=3)
        self.play(Circumscribe(box, color=Y_GREEN, run_time=1.4))
        self.wait(1.5)
        self.play(*[FadeOut(m) for m in self.mobjects])
