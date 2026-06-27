"""The Perceptron is Just a Line — how a perceptron works and why its core is
linear regression.  (See scenes/perceptron.script.md.)

Thread: both a perceptron and linear regression are built on the SAME atom,
the weighted sum z = w·x + b.  A perceptron = that core + a step on the output
+ a "separate the classes" goal.  Linear regression = the same core + identity
output + least-squares.  Strip the step, train on MSE, and a perceptron *is*
linear regression.

Palette (load-bearing):
    BLUE   = inputs x        (and class-0 points)
    YELLOW = weights/bias    w, b   (the learned knobs)
    ORANGE = the weighted sum z = w·x + b   (the shared core)
    GREEN  = the line        (decision boundary / best-fit line)
    RED    = the decision    (step, firing output, class-1 points)

Render order:
    S1_Hook S2_Anatomy S3_WeightedSum S4_Boundary S5_Regression
    S6_SameMachine S7_Recap
"""
from manim import *
import numpy as np

INP = BLUE
WGT = YELLOW
SUM_C = ORANGE
LINE = GREEN
DEC = RED


# ------------------------------------------------------ shared diagram
def make_perceptron(step=True):
    """A left-to-right perceptron diagram. Returns a dict of named parts so
    scenes can animate pieces individually; d['group'] is the whole thing."""
    d = {}
    x1 = Circle(radius=0.42, color=INP, fill_opacity=0.15).move_to([-4.3, 1.3, 0])
    x2 = Circle(radius=0.42, color=INP, fill_opacity=0.15).move_to([-4.3, -1.3, 0])
    lx1 = MathTex("x_1", color=INP).scale(0.8).move_to(x1)
    lx2 = MathTex("x_2", color=INP).scale(0.8).move_to(x2)
    summ = Circle(radius=0.6, color=SUM_C, fill_opacity=0.12).move_to([-0.5, 0, 0])
    sig = MathTex(r"\Sigma", color=SUM_C).scale(1.2).move_to(summ)
    e1 = Line(x1.get_right(), summ.get_left() + 0.18 * UP, color=GREY_B,
              stroke_width=3)
    e2 = Line(x2.get_right(), summ.get_left() + 0.18 * DOWN, color=GREY_B,
              stroke_width=3)
    lw1 = MathTex("w_1", color=WGT).scale(0.72).move_to(
        e1.point_from_proportion(0.5) + 0.32 * UP)
    lw2 = MathTex("w_2", color=WGT).scale(0.72).move_to(
        e2.point_from_proportion(0.5) + 0.32 * DOWN)
    barrow = Arrow(summ.get_bottom() + 1.05 * DOWN, summ.get_bottom(),
                   color=GREY_B, buff=0.05, stroke_width=3)
    lb = MathTex("b", color=WGT).scale(0.8).next_to(barrow, LEFT, buff=0.12)
    d.update(x1=x1, x2=x2, lx1=lx1, lx2=lx2, summ=summ, sig=sig, e1=e1, e2=e2,
             lw1=lw1, lw2=lw2, barrow=barrow, lb=lb)

    if step:
        sax = Axes(x_range=[-1.4, 1.4, 1], y_range=[-0.2, 1.3, 1],
                   x_length=1.3, y_length=0.95,
                   axis_config={"include_tip": False, "stroke_width": 1.5,
                                "stroke_color": GREY}).move_to([2.4, 0, 0])
        sl = sax.plot(lambda x: 0.0, x_range=[-1.4, 0], color=DEC, stroke_width=4)
        sr = sax.plot(lambda x: 1.0, x_range=[0, 1.4], color=DEC, stroke_width=4)
        sris = DashedLine(sax.c2p(0, 0), sax.c2p(0, 1), color=DEC, stroke_width=3)
        sgraph = VGroup(sax, sl, sris, sr)
        srect = SurroundingRectangle(sgraph, color=DEC, buff=0.12,
                                     corner_radius=0.08)
        stepbox = VGroup(sgraph, srect)
        d["step_graph"] = sgraph
        d["step_rect"] = srect
    else:
        rect = RoundedRectangle(width=1.5, height=1.0, color=LINE,
                                corner_radius=0.1).move_to([2.4, 0, 0])
        idl = MathTex("z", color=SUM_C).scale(0.9).move_to(rect)
        stepbox = VGroup(rect, idl)
    d["stepbox"] = stepbox

    arrow_s = Arrow(summ.get_right(), stepbox.get_left(), color=GREY_B,
                    buff=0.1, stroke_width=3)
    out = Circle(radius=0.42, color=DEC, fill_opacity=0.12).move_to([4.7, 0, 0])
    arrow_o = Arrow(stepbox.get_right(), out.get_left(), color=GREY_B,
                    buff=0.1, stroke_width=3)
    lout = MathTex("y", color=DEC).scale(0.85).move_to(out)
    d.update(arrow_s=arrow_s, out=out, arrow_o=arrow_o, lout=lout)

    d["group"] = VGroup(e1, e2, barrow, arrow_s, arrow_o, x1, x2, lx1, lx2,
                        summ, sig, lw1, lw2, lb, stepbox, out, lout)
    return d


def z_terms(scale=1.0):
    """z = w_1 x_1 + w_2 x_2 + b, split & colored for indexing."""
    eq = MathTex("z", "=", "w_1", "x_1", "+", "w_2", "x_2", "+", "b").scale(scale)
    eq[0].set_color(SUM_C)
    for i in (2, 5, 8):
        eq[i].set_color(WGT)
    for i in (3, 6):
        eq[i].set_color(INP)
    return eq


# ------------------------------------------------------------ S1_Hook
class S1_Hook(Scene):
    def construct(self):
        title = Text("The Perceptron", font_size=46).to_edge(UP)
        d = make_perceptron()
        d["group"].scale(0.9).shift(0.3 * DOWN)
        self.play(Write(title))
        self.play(Create(d["x1"]), Create(d["x2"]), Write(d["lx1"]),
                  Write(d["lx2"]))
        self.play(Create(d["e1"]), Create(d["e2"]), Create(d["summ"]),
                  Write(d["sig"]), Write(d["lw1"]), Write(d["lw2"]))
        self.wait(1.2)
        self.play(Create(d["barrow"]), Write(d["lb"]), Create(d["arrow_s"]),
                  FadeIn(d["stepbox"]), Create(d["arrow_o"]), Create(d["out"]),
                  Write(d["lout"]), run_time=1.6)
        self.wait(1.8)

        tease = MathTex("y", "=", "w", "x", "+", "b").scale(1.3).to_edge(DOWN,
                                                                         buff=0.7)
        tease[2].set_color(WGT)
        tease[3].set_color(INP)
        tease[5].set_color(WGT)
        line_word = Text("...it's just a straight line", font_size=30,
                         color=LINE).next_to(tease, UP, buff=0.35)
        self.play(d["group"].animate.set_opacity(0.3))
        self.wait(0.5)
        self.play(FadeIn(line_word), FadeIn(tease, shift=0.3 * UP))
        self.wait(3.0)


# --------------------------------------------------------- S2_Anatomy
class S2_Anatomy(Scene):
    def construct(self):
        d = make_perceptron()
        d["group"].scale(0.82).shift(UP * 1.35)
        self.play(FadeIn(d["group"]))
        self.wait(1.2)

        # weights matter
        self.play(Indicate(d["lw1"], color=WGT, scale_factor=1.6),
                  Indicate(d["lw2"], color=WGT, scale_factor=1.6))
        self.wait(1.8)

        # inputs flow into the sum
        dot1 = Dot(d["e1"].get_start(), color=INP, radius=0.09)
        dot2 = Dot(d["e2"].get_start(), color=INP, radius=0.09)
        self.play(MoveAlongPath(dot1, d["e1"]), MoveAlongPath(dot2, d["e2"]),
                  run_time=1.6)
        self.play(Indicate(d["summ"], color=SUM_C, scale_factor=1.3),
                  FadeOut(dot1), FadeOut(dot2))
        self.wait(1.4)
        bdot = Dot(d["barrow"].get_start(), color=WGT, radius=0.09)
        self.play(MoveAlongPath(bdot, d["barrow"]), run_time=0.9)
        self.play(FadeOut(bdot))
        self.wait(1.0)

        # the running total
        eq = z_terms(1.0).shift(DOWN * 1.5)
        self.play(Write(eq))
        self.wait(2.2)

        # the decision: z > 0 -> fire
        dec = MathTex("z > 0", r"\;\Rightarrow\;", r"\text{fire } 1").scale(0.95)
        dec[0].set_color(SUM_C)
        dec[2].set_color(DEC)
        dec.next_to(eq, DOWN, buff=0.5)
        self.play(Indicate(d["step_graph"], color=DEC), FadeIn(dec))
        self.wait(1.6)
        self.play(Indicate(d["out"], color=DEC), Indicate(d["lout"], color=DEC))
        self.wait(1.6)

        words = Text("multiply · add · threshold", font_size=30,
                     color=GREY_A).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(words))
        self.wait(2.5)


# ----------------------------------------------------- S3_WeightedSum
class S3_WeightedSum(Scene):
    def construct(self):
        eq = z_terms(1.3).shift(UP * 0.6)
        self.play(Write(eq))
        self.wait(1.5)

        eq2 = MathTex("z", "=", r"\mathbf{w}", r"\cdot", r"\mathbf{x}", "+", "b"
                      ).scale(1.3).move_to(eq)
        eq2[0].set_color(SUM_C)
        eq2[2].set_color(WGT)
        eq2[4].set_color(INP)
        eq2[6].set_color(WGT)
        self.play(TransformMatchingTex(eq, eq2))
        dotp = Text("a weighted sum — a dot product", font_size=28,
                    color=SUM_C).next_to(eq2, UP, buff=0.5)
        self.play(FadeIn(dotp))
        self.wait(2.0)

        # same shape as a line
        line = MathTex("y", "=", "m", "x", "+", "b").scale(1.3)
        line[2].set_color(WGT)
        line[3].set_color(INP)
        line[5].set_color(WGT)
        line.next_to(eq2, DOWN, buff=1.2)
        self.play(Write(line))
        self.wait(1.5)
        self.play(Indicate(eq2[2], color=WGT), Indicate(line[2], color=WGT))
        self.play(Indicate(eq2[4], color=INP), Indicate(line[3], color=INP))
        self.wait(1.0)

        note = Text("linear — no squares, no curves", font_size=32,
                    color=LINE).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note))
        self.wait(2.6)


# -------------------------------------------------------- S4_Boundary
class S4_Boundary(Scene):
    def construct(self):
        plane = NumberPlane(
            x_range=[-4, 4, 1], y_range=[-3, 3, 1], x_length=8.4, y_length=6.0,
            background_line_style={"stroke_color": GREY, "stroke_width": 1,
                                   "stroke_opacity": 0.2},
            axis_config={"stroke_color": GREY_B, "stroke_opacity": 0.6,
                         "include_tip": False}).shift(0.3 * DOWN)
        xl = MathTex("x_1", color=INP).scale(0.7).next_to(plane.x_axis.get_right(),
                                                          UP, buff=0.15)
        yl = MathTex("x_2", color=INP).scale(0.7).next_to(plane.y_axis.get_top(),
                                                          RIGHT, buff=0.15)
        self.play(Create(plane), Write(xl), Write(yl), run_time=1.2)
        self.wait(1.0)

        red_pts = [(1.5, 2), (2.5, 1), (2, 2.4), (3, 0.9), (1.1, 1.4), (2.3, 2.2)]
        blue_pts = [(-1.5, -1), (-2, -1.9), (-1, -2), (-2.5, -0.6),
                    (-0.9, -1.3), (-2.2, -1.4)]
        reds = VGroup(*[Dot(plane.c2p(x, y), color=DEC, radius=0.1)
                        for x, y in red_pts])
        blues = VGroup(*[Dot(plane.c2p(x, y), color=INP, radius=0.1)
                         for x, y in blue_pts])
        self.play(LaggedStart(*[GrowFromCenter(p) for p in (*blues, *reds)],
                              lag_ratio=0.06), run_time=1.6)

        aT = ValueTracker(0.45)   # slope of boundary (starts wrong)
        cT = ValueTracker(1.6)    # intercept (starts wrong)

        def boundary():
            a, c = aT.get_value(), cT.get_value()
            return Line(plane.c2p(-2.8, a * -2.8 + c),
                        plane.c2p(2.8, a * 2.8 + c), color=LINE, stroke_width=5)

        bl = always_redraw(boundary)
        blabel = MathTex(r"\mathbf{w}\cdot\mathbf{x}+b=0", color=LINE
                         ).scale(0.8).to_corner(UR).shift(0.2 * DOWN)
        self.play(Create(bl), Write(blabel))
        self.wait(2.0)

        # tilt & shift to separate
        self.wait(1.2)
        self.play(aT.animate.set_value(-1.0), cT.animate.set_value(0.0),
                  run_time=4.0)
        self.wait(1.5)

        zpos = MathTex("z>0", color=DEC).scale(0.8).move_to(plane.c2p(2.6, 2.6))
        zneg = MathTex("z<0", color=INP).scale(0.8).move_to(plane.c2p(-2.6, -2.4))
        self.play(FadeIn(zpos), FadeIn(zneg))
        self.wait(1.5)
        cap = Text("training tilts the line until it separates the classes",
                   font_size=27, color=LINE).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(cap))
        self.wait(3.0)


# ------------------------------------------------------ S5_Regression
class S5_Regression(Scene):
    def construct(self):
        title = Text("Linear Regression", font_size=40).to_edge(UP)
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 6, 1], x_length=7.2,
                  y_length=5.0,
                  axis_config={"include_tip": False, "stroke_color": GREY_B}
                  ).to_edge(DOWN, buff=0.6)
        xl = ax.get_x_axis_label(MathTex("x", color=INP))
        yl = ax.get_y_axis_label(MathTex("y"))
        self.play(Write(title), Create(ax), Write(xl), Write(yl), run_time=1.2)

        w, b = 0.8, 0.7
        xs = [0.5, 1.2, 2.0, 2.7, 3.4, 4.1, 4.8, 5.4]
        off = [0.5, -0.6, 0.35, -0.7, 0.55, -0.35, 0.5, -0.45]
        pts = VGroup(*[Dot(ax.c2p(x, w * x + b + o), color=INP, radius=0.09)
                       for x, o in zip(xs, off)])
        self.play(LaggedStart(*[GrowFromCenter(p) for p in pts],
                              lag_ratio=0.08), run_time=1.6)
        self.wait(1.5)

        fit = ax.plot(lambda x: w * x + b, x_range=[0.2, 5.7], color=LINE,
                      stroke_width=5)
        self.play(Create(fit), run_time=1.2)
        self.wait(1.5)

        resids = VGroup(*[Line(ax.c2p(x, w * x + b + o), ax.c2p(x, w * x + b),
                               color=DEC, stroke_width=3)
                          for x, o in zip(xs, off)])
        self.play(LaggedStart(*[Create(r) for r in resids], lag_ratio=0.08),
                  run_time=1.6)
        note = Text("minimize total squared distance", font_size=26,
                    color=DEC).next_to(title, DOWN, buff=0.1)
        self.play(FadeIn(note))
        self.wait(1.8)

        eq = MathTex("y", "=", "w", "x", "+", "b").scale(1.1).move_to([4.7, 0.9, 0])
        eq[2].set_color(WGT)
        eq[3].set_color(INP)
        eq[5].set_color(WGT)
        self.play(Write(eq))
        self.wait(1.0)
        self.play(Indicate(eq, color=LINE))
        self.wait(2.2)


# ----------------------------------------------------- S6_SameMachine
class S6_SameMachine(Scene):
    def construct(self):
        def lbox(label, color, w=2.6, h=1.0):
            r = RoundedRectangle(width=w, height=h, color=color,
                                 corner_radius=0.12, stroke_width=3)
            label.move_to(r)
            return VGroup(r, label)

        core_t = lbox(MathTex(r"\mathbf{w}\cdot\mathbf{x}+b", color=SUM_C),
                      SUM_C).move_to([-3.7, 1.5, 0])
        step = lbox(Text("step", font_size=30, color=DEC), DEC, w=1.9
                    ).move_to([0.4, 1.5, 0])
        out_t = Text("class  0 / 1", font_size=30, color=DEC).move_to([3.6, 1.5, 0])
        a_t1 = Arrow(core_t.get_right(), step.get_left(), buff=0.15,
                     color=GREY_B, stroke_width=3)
        a_t2 = Arrow(step.get_right(), out_t.get_left(), buff=0.15,
                     color=GREY_B, stroke_width=3)
        plabel = Text("Perceptron", font_size=26).next_to(core_t, UP, buff=0.3)

        core_b = lbox(MathTex(r"\mathbf{w}\cdot\mathbf{x}+b", color=SUM_C),
                      SUM_C).move_to([-3.7, -1.5, 0])
        ident = lbox(Text("identity", font_size=26, color=LINE), LINE, w=1.9
                     ).move_to([0.4, -1.5, 0])
        out_b = Text("a number", font_size=30, color=LINE).move_to([3.6, -1.5, 0])
        a_b1 = Arrow(core_b.get_right(), ident.get_left(), buff=0.15,
                     color=GREY_B, stroke_width=3)
        a_b2 = Arrow(ident.get_right(), out_b.get_left(), buff=0.15,
                     color=GREY_B, stroke_width=3)
        rlabel = Text("Regression", font_size=26).next_to(core_b, DOWN, buff=0.3)

        self.play(FadeIn(plabel), Create(core_t), Create(a_t1), Create(step),
                  Create(a_t2), FadeIn(out_t), run_time=1.6)
        self.wait(2.2)
        self.play(FadeIn(rlabel), Create(core_b), Create(a_b1), Create(ident),
                  Create(a_b2), FadeIn(out_b), run_time=1.6)
        self.wait(2.2)

        # the cores are identical
        same = MathTex("=", color=WHITE).scale(1.4).move_to([-3.7, 0, 0])
        self.play(Indicate(core_t[0], color=SUM_C),
                  Indicate(core_b[0], color=SUM_C), Write(same))
        idn = Text("same core", font_size=26, color=SUM_C).next_to(same, RIGHT,
                                                                   buff=0.25)
        self.play(FadeIn(idn))
        self.wait(2.4)

        # delete the step -> regression
        self.play(FadeOut(same), FadeOut(idn))
        x = Cross(step, color=RED, stroke_width=8)
        self.play(Create(x))
        self.wait(1.6)
        punch = MathTex(r"\text{perceptron} - \text{step} + \text{MSE}",
                        "=", r"\text{linear regression}").scale(0.85)
        punch[2].set_color(LINE)
        punch.to_edge(DOWN, buff=0.5)
        self.play(Write(punch))
        self.wait(1.5)
        self.play(Circumscribe(punch, color=LINE))
        self.wait(2.8)


# ------------------------------------------------------------ S7_Recap
class S7_Recap(Scene):
    def construct(self):
        # left panel: split ; right panel: fit
        lp = NumberPlane(x_range=[-2.5, 2.5, 1], y_range=[-2.5, 2.5, 1],
                         x_length=3.4, y_length=3.4,
                         background_line_style={"stroke_opacity": 0.12},
                         axis_config={"stroke_opacity": 0.4,
                                      "include_tip": False}).shift(3.4 * LEFT + 0.4 * UP)
        reds = VGroup(*[Dot(lp.c2p(x, y), color=DEC, radius=0.07)
                        for x, y in [(1, 1.3), (1.6, 0.7), (0.8, 1.8), (1.7, 1.6)]])
        blues = VGroup(*[Dot(lp.c2p(x, y), color=INP, radius=0.07)
                         for x, y in [(-1.2, -1), (-1.6, -1.6), (-0.8, -1.5),
                                      (-1.7, -0.7)]])
        split = Line(lp.c2p(-2.2, 2.2), lp.c2p(2.2, -2.2), color=LINE,
                     stroke_width=4)
        lcap = Text("split", font_size=30, color=LINE).next_to(lp, DOWN, buff=0.2)

        rp = Axes(x_range=[0, 4, 1], y_range=[0, 4, 1], x_length=3.4,
                  y_length=3.4, axis_config={"include_tip": False,
                                             "stroke_color": GREY_B}
                  ).shift(3.4 * RIGHT + 0.4 * UP)
        rpts = VGroup(*[Dot(rp.c2p(x, 0.8 * x + 0.5 + o), color=INP, radius=0.07)
                        for x, o in [(0.6, 0.3), (1.3, -0.4), (2.0, 0.35),
                                     (2.7, -0.3), (3.3, 0.3)]])
        fit = rp.plot(lambda x: 0.8 * x + 0.5, x_range=[0.3, 3.5], color=LINE,
                      stroke_width=4)
        rcap = Text("fit", font_size=30, color=LINE).next_to(rp, DOWN, buff=0.2)

        self.play(Create(lp), Create(rp), run_time=1.0)
        self.play(LaggedStart(*[GrowFromCenter(p) for p in (*blues, *reds, *rpts)],
                              lag_ratio=0.04), run_time=1.2)
        self.wait(1.0)
        self.play(Create(split), Create(fit), FadeIn(lcap), FadeIn(rcap),
                  run_time=1.2)
        self.wait(1.5)

        shared = MathTex(r"\mathbf{w}\cdot\mathbf{x}+b", color=SUM_C).scale(0.9)
        shared.move_to([0, 0.6, 0])
        sl = Arrow(shared.get_left(), lp.get_right() + 0.5 * UP, buff=0.15,
                   color=GREY_B, stroke_width=2)
        sr = Arrow(shared.get_right(), rp.get_left() + 0.5 * UP, buff=0.15,
                   color=GREY_B, stroke_width=2)
        self.play(Write(shared), Create(sl), Create(sr))
        self.play(Indicate(shared, color=SUM_C, scale_factor=1.3))
        self.wait(2.0)

        self.play(FadeOut(VGroup(lp, rp, reds, blues, rpts, split, fit, lcap,
                                 rcap, sl, sr)))
        atom = Text("the weighted sum is the atom of machine learning",
                    font_size=30).move_to(shared).shift(0.8 * DOWN)
        self.play(shared.animate.move_to(0.6 * UP).scale(1.2), FadeIn(atom))
        self.wait(1.5)
        deep = Text("stack millions  →  deep learning", font_size=30,
                    color=SUM_C).next_to(atom, DOWN, buff=0.4)
        self.play(FadeIn(deep))
        self.wait(2.5)
        self.play(FadeOut(Group(*self.mobjects)))
