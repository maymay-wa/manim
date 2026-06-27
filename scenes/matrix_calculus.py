"""Calculus on a Matrix — building the intuition through i.

Thread (see scenes/matrix_calculus.script.md):
    e^{at}  -> set a=i  -> e^{it} is a circle  -> i IS a matrix
    -> any matrix A is the same idea (a velocity field)  -> AB != BA.

Palette is load-bearing:
    POS  = YELLOW  position / the moving point we track
    VEL  = RED     velocity / the derivative (the arrow)
    OP   = BLUE    the instruction: the operator a, then i, then A
    TRAJ = TEAL_C  the trajectory traced out (circle, spiral)

Render order:
    S1_Hook S2_GrowthRate S3_MakeItImaginary S4_CircleReveal
    S5_iIsAMatrix S6_AnyMatrix S7_RulesRecap
Stitch:  render.sh concat matrix_calculus_full S1_Hook ... S7_RulesRecap
"""
from manim import *
import numpy as np

POS = YELLOW
VEL = RED
OP = BLUE
TRAJ = TEAL_C


def small_plane():
    """Faint square plane centered at ORIGIN; ~1.15 screen units per coord."""
    return NumberPlane(
        x_range=[-2.6, 2.6, 1], y_range=[-2.6, 2.6, 1],
        x_length=6.0, y_length=6.0,
        background_line_style={"stroke_color": GREY, "stroke_width": 1,
                               "stroke_opacity": 0.22},
        axis_config={"stroke_color": GREY_B, "stroke_width": 2,
                     "stroke_opacity": 0.5, "include_tip": False},
    )


def ovec(plane, x, y, color):
    """An arrow from the plane origin to coord (x, y)."""
    return Arrow(plane.c2p(0, 0), plane.c2p(x, y), color=color, buff=0,
                 stroke_width=6, max_tip_length_to_length_ratio=0.28)


# ---------------------------------------------------------------- S1_Hook
class S1_Hook(Scene):
    def construct(self):
        # Beat 1: calculus on a curve — slope is velocity.
        ax = Axes(x_range=[0, 3.8, 1], y_range=[-0.5, 4, 1],
                  x_length=7.5, y_length=4.3,
                  axis_config={"stroke_color": GREY_B, "include_tip": False,
                               "stroke_opacity": 0.7}).to_edge(DOWN, buff=0.7)
        f = lambda x: 0.55 * np.exp(0.6 * x) - 0.4
        curve = ax.plot(f, x_range=[0, 3.4], color=TRAJ, stroke_width=5)
        self.play(Create(ax), run_time=0.8)
        self.play(Create(curve), run_time=1.6)

        t = ValueTracker(0.3)

        def tangent():
            x = t.get_value()
            d = np.array([1.0, 0.6 * 0.55 * np.exp(0.6 * x), 0.0])
            d /= np.linalg.norm(d)
            p = ax.c2p(x, f(x))
            return Arrow(p, p + 1.2 * d, color=VEL, buff=0, stroke_width=6,
                         max_tip_length_to_length_ratio=0.3)

        arr = always_redraw(tangent)
        tag = Text("slope = velocity", font_size=28, color=VEL).to_corner(UR)
        self.play(FadeIn(arr), FadeIn(tag))
        self.play(t.animate.set_value(3.2), run_time=2.5, rate_func=linear)
        self.wait(0.3)
        self.play(*[FadeOut(m) for m in (ax, curve, arr, tag)])

        # Beat 2: ...but "the derivative of a matrix" is a blank.
        mat = Matrix([["a", "b"], ["c", "d"]]).set_color(OP)
        dl = MathTex(r"\frac{d}{dt}").next_to(mat, LEFT, buff=0.2)
        eqq = MathTex("=").next_to(mat, RIGHT, buff=0.35)
        q = MathTex("?", font_size=120, color=GREY_B).next_to(eqq, RIGHT, buff=0.4)
        block = VGroup(dl, mat, eqq, q).move_to(ORIGIN)
        self.play(Write(VGroup(dl, mat)))
        self.play(Write(eqq), GrowFromCenter(q))
        self.wait(0.9)
        self.play(FadeOut(block))

        # Beat 3: the bridge is i.
        title = Text("Calculus on a Matrix", font_size=46).to_edge(UP)
        i = MathTex("i", font_size=150, color=OP)
        self.play(Write(title))
        self.play(Write(i))
        self.play(Indicate(i, scale_factor=1.3, color=WHITE), run_time=1.2)
        self.wait(1.0)


# ---------------------------------------------------------- S2_GrowthRate
class S2_GrowthRate(Scene):
    def construct(self):
        rule = MathTex(r"\frac{d}{dt}", "e^{at}", "=", "a", r"\,e^{at}"
                       ).to_edge(UP)
        rule[3].set_color(OP)
        self.play(Write(rule))
        self.wait(0.8)

        nl = NumberLine(x_range=[-1, 5, 1], length=11, color=GREY_B,
                        stroke_opacity=0.7).shift(0.3 * DOWN)
        self.play(Create(nl))

        a, x0, cap = 0.5, 0.8, 4.6
        t = ValueTracker(0.0)
        xpos = lambda: min(x0 * np.exp(a * t.get_value()), cap)

        trace = TracedPath(lambda: nl.n2p(xpos()), stroke_color=TRAJ,
                           stroke_width=5)
        dot = always_redraw(lambda: Dot(nl.n2p(xpos()), color=POS, radius=0.13))

        def vel():
            x = xpos()
            end = min(x + 0.9 * a * x, 4.9)
            return Arrow(nl.n2p(x), nl.n2p(end), color=VEL, buff=0,
                         stroke_width=7, max_tip_length_to_length_ratio=0.4)

        varr = always_redraw(vel)
        vlbl = MathTex("v", "=", "a", "x").next_to(nl, UP, buff=0.9).shift(LEFT)
        vlbl[0].set_color(VEL)
        vlbl[2].set_color(OP)
        vlbl[3].set_color(POS)

        self.add(trace, dot, varr)
        self.play(Write(vlbl))
        self.wait(0.8)
        self.play(t.animate.set_value(3.7), run_time=9.0, rate_func=linear)

        sol = MathTex("x(t)=", "e^{at}", "x_0").next_to(nl, DOWN, buff=0.9)
        self.play(FadeIn(sol, shift=0.3 * UP))
        self.wait(0.6)
        self.play(Indicate(rule[1], color=TRAJ), Indicate(sol[1], color=TRAJ),
                  run_time=1.6)
        self.wait(1.6)


# --------------------------------------------------- S3_MakeItImaginary
class S3_MakeItImaginary(Scene):
    def construct(self):
        seta = MathTex("a", "=", "i").to_edge(UP)
        seta[0].set_color(OP)
        seta[2].set_color(OP)
        rule = MathTex("x'", "=", "i", "x").next_to(seta, DOWN, buff=0.35)
        rule[2].set_color(OP)
        self.play(Write(seta))
        self.play(Write(rule))
        self.wait(0.3)

        plane = small_plane()
        self.play(Create(plane), run_time=1.0)

        vec = ovec(plane, 1, 0, POS)
        l1 = MathTex("1", color=POS).next_to(vec, DOWN, buff=0.15)
        self.play(GrowArrow(vec), Write(l1))
        self.wait(1.5)

        # First quarter turn -> i.
        self.add(vec.copy().set_opacity(0.25))
        arc = Arc(radius=0.7, start_angle=0, angle=PI / 2, color=OP,
                  arc_center=plane.c2p(0, 0))
        timesi = MathTex(r"\times i", color=OP).move_to(plane.c2p(0.9, 0.9))
        self.play(Rotate(vec, PI / 2, about_point=plane.c2p(0, 0)),
                  Create(arc), FadeIn(timesi), run_time=2.2)
        l2 = MathTex("i", color=POS).next_to(vec, LEFT, buff=0.15)
        self.play(Write(l2))
        self.wait(2.0)

        # Second quarter turn -> -1.
        self.add(vec.copy().set_opacity(0.25))
        self.play(Rotate(vec, PI / 2, about_point=plane.c2p(0, 0)), run_time=2.2)
        i2 = MathTex("i^2", "=", "-1", color=OP).to_edge(DOWN)
        self.play(Write(i2))
        self.wait(0.8)
        self.play(Indicate(i2, color=WHITE, scale_factor=1.2), run_time=1.6)
        self.wait(3.0)


# ------------------------------------------------------ S4_CircleReveal
class S4_CircleReveal(Scene):
    def construct(self):
        rule = MathTex("x'", "=", "i", "x").to_edge(UP)
        rule[2].set_color(OP)
        self.play(Write(rule))
        plane = small_plane()
        self.play(Create(plane), run_time=0.8)

        t = ValueTracker(0.0)
        pos = lambda: np.array([np.cos(t.get_value()), np.sin(t.get_value())])

        radius = always_redraw(lambda: Line(
            plane.c2p(0, 0), plane.c2p(*pos()), color=POS,
            stroke_opacity=0.45, stroke_width=4))
        dot = always_redraw(lambda: Dot(plane.c2p(*pos()), color=POS,
                                        radius=0.1))

        def vel():
            p = pos()
            v = np.array([-np.sin(t.get_value()), np.cos(t.get_value())])  # i*p
            return Arrow(plane.c2p(*p), plane.c2p(*(p + 0.95 * v)), color=VEL,
                         buff=0, stroke_width=6,
                         max_tip_length_to_length_ratio=0.3)

        varr = always_redraw(vel)
        trace = TracedPath(lambda: plane.c2p(*pos()), stroke_color=TRAJ,
                           stroke_width=5)

        note = Text("velocity = position, turned 90°", font_size=26,
                    color=VEL).to_corner(DR)
        self.add(radius, dot, varr)
        self.play(FadeIn(note))
        self.wait(3.0)

        self.add(trace)
        self.play(t.animate.set_value(TAU), run_time=15.0, rate_func=linear)

        eq = MathTex("e^{it}", "=", r"\cos t", "+", "i", r"\sin t").to_edge(DOWN)
        eq[4].set_color(OP)
        self.play(FadeIn(eq, shift=0.3 * UP))
        self.play(Circumscribe(eq, color=TRAJ), run_time=1.6)
        self.wait(2.6)


# -------------------------------------------------------- S5_iIsAMatrix
class S5_iIsAMatrix(Scene):
    def construct(self):
        # i equals a 2x2 rotation matrix.
        eq = VGroup(
            MathTex("i", font_size=64, color=OP),
            MathTex("=", font_size=64),
            Matrix([["0", "-1"], ["1", "0"]]).set_color(OP),
        ).arrange(RIGHT, buff=0.35).to_edge(UP)
        self.play(Write(eq[0]))
        self.play(Write(eq[1]), Write(eq[2]))
        self.wait(0.4)

        # It rotates the basis vectors, just like i does.
        plane = small_plane().scale(0.78).shift(0.7 * DOWN)
        self.play(Create(plane), run_time=0.8)

        e1 = ovec(plane, 1, 0, POS)
        e1l = MathTex(r"Je_1=e_2", font_size=34, color=POS).to_corner(DL)
        self.play(GrowArrow(e1))
        self.play(Rotate(e1, PI / 2, about_point=plane.c2p(0, 0)),
                  FadeIn(e1l), run_time=1.7)
        self.wait(1.6)

        e2 = ovec(plane, 0, 1, GREEN)
        e2l = MathTex(r"Je_2=-e_1", font_size=34, color=GREEN).to_corner(DR)
        self.play(GrowArrow(e2))
        self.play(Rotate(e2, PI / 2, about_point=plane.c2p(0, 0)),
                  FadeIn(e2l), run_time=1.7)
        self.wait(1.8)

        self.play(FadeOut(plane), FadeOut(e1), FadeOut(e2),
                  FadeOut(e1l), FadeOut(e2l))

        # The dictionary, then the punchline.
        corr = MathTex("a+bi", r"\;\longleftrightarrow\;",
                       r"\begin{bmatrix} a & -b \\ b & a \end{bmatrix}")
        self.play(eq.animate.shift(0.4 * UP))
        self.play(Write(corr))
        self.wait(2.0)

        punch = MathTex("e^{it}", "=", "e^{Jt}", font_size=64).shift(1.6 * DOWN)
        punch[0].set_color(TRAJ)
        punch[2].set_color(OP)
        self.play(Write(punch))
        self.play(Circumscribe(punch, color=OP), run_time=1.8)
        self.wait(2.8)


# -------------------------------------------------------- S6_AnyMatrix
class S6_AnyMatrix(Scene):
    def construct(self):
        rule = MathTex("x'", "=", "A", "x").to_edge(UP)
        rule[2].set_color(OP)
        self.play(Write(rule))
        plane = small_plane()
        self.play(Create(plane), run_time=0.8)

        A = np.array([[-0.3, -1.0], [1.0, -0.3]])

        # Velocity field: a fixed-length arrow at each grid point, colored
        # by how fast the flow is there.
        arrows = VGroup()
        for gx in np.arange(-2.1, 2.2, 0.6):
            for gy in np.arange(-2.1, 2.2, 0.6):
                v = A @ np.array([gx, gy])
                n = np.linalg.norm(v)
                if n < 1e-3:
                    continue
                vh = v / n
                start = plane.c2p(gx, gy)
                end = plane.c2p(gx + 0.42 * vh[0], gy + 0.42 * vh[1])
                col = interpolate_color(OP, VEL, min(n / 3.0, 1.0))
                arrows.add(Arrow(start, end, buff=0, color=col, stroke_width=3,
                                 max_tip_length_to_length_ratio=0.45,
                                 max_stroke_width_to_length_ratio=12))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows],
                              lag_ratio=0.004), run_time=2.5)
        self.wait(0.3)

        # Release a particle; it flows along the field (a spiral sink).
        def spiral(tt):
            decay = np.exp(-0.3 * tt)
            c, s = np.cos(tt), np.sin(tt)
            x = decay * np.array([c * 2.0 - s * 0.0, s * 2.0 + c * 0.0])
            return plane.c2p(x[0], x[1])

        path = VMobject(color=TRAJ, stroke_width=5)
        path.set_points_smoothly([spiral(tt) for tt in np.linspace(0, 12, 220)])
        dot = Dot(spiral(0), color=POS, radius=0.11)

        def moving_vel():
            xc = plane.p2c(dot.get_center())
            v = A @ np.array([xc[0], xc[1]])
            end = plane.c2p(xc[0] + 0.4 * v[0], xc[1] + 0.4 * v[1])
            return Arrow(dot.get_center(), end, color=VEL, buff=0,
                         stroke_width=6, max_tip_length_to_length_ratio=0.3)

        varr = always_redraw(moving_vel)
        self.add(dot, varr)
        self.play(Create(path), MoveAlongPath(dot, path), run_time=5.5,
                  rate_func=linear)

        deriv = MathTex(r"\frac{d}{dt}", "e^{At}", "=", "A", r"\,e^{At}"
                        ).to_edge(DOWN)
        deriv[3].set_color(OP)
        self.play(FadeIn(deriv, shift=0.3 * UP))
        self.play(Indicate(deriv[3], color=OP, scale_factor=1.5), run_time=1.2)
        self.wait(0.6)

        # i was just the special case: pure rotation. Others spiral / stretch.
        self.play(FadeOut(arrows), FadeOut(path), FadeOut(dot), FadeOut(varr),
                  FadeOut(plane), FadeOut(rule), FadeOut(deriv))

        def thumb(points, label, center, col=TRAJ):
            c = VMobject(color=col, stroke_width=3)
            c.set_points_smoothly([np.array([x, y, 0]) for x, y in points])
            c.move_to(center)
            lab = Text(label, font_size=24).next_to(c, DOWN, buff=0.2)
            return VGroup(c, lab)

        rot = [(0.8 * np.cos(u), 0.8 * np.sin(u)) for u in np.linspace(0, TAU, 60)]
        spi = [(0.85 * np.exp(-0.12 * u) * np.cos(u),
                0.85 * np.exp(-0.12 * u) * np.sin(u))
               for u in np.linspace(0, 4 * PI, 90)]
        sad = [(0.55 * np.cosh(u), 0.55 * np.sinh(u))
               for u in np.linspace(-1.1, 1.1, 40)]
        g = VGroup(
            thumb(rot, "rotation", 4.2 * LEFT),
            thumb(spi, "spiral", ORIGIN),
            thumb(sad, "stretch", 4.2 * RIGHT),
        )
        cap = Text("i was just one of these — pure rotation",
                   font_size=30).to_edge(UP)
        self.play(Write(cap))
        self.play(LaggedStart(*[FadeIn(t, shift=0.3 * UP) for t in g],
                              lag_ratio=0.3), run_time=2.4)
        self.wait(1.4)


# ------------------------------------------------------- S7_RulesRecap
class S7_RulesRecap(Scene):
    def construct(self):
        title = Text("The rules transfer", font_size=42).to_edge(UP)
        self.play(Write(title))
        items = VGroup(
            MathTex(r"\text{linearity}\quad (cF)' = cF'"),
            MathTex(r"\text{exponential}\quad \tfrac{d}{dt}e^{At}=A\,e^{At}"),
            MathTex(r"\text{product rule}\quad (FG)' = F'G + FG'"),
        ).arrange(DOWN, buff=0.55, aligned_edge=LEFT).next_to(title, DOWN,
                                                              buff=0.7)
        self.play(LaggedStart(*[Write(m) for m in items], lag_ratio=0.4),
                  run_time=3.0)
        self.wait(0.6)
        self.play(FadeOut(items), FadeOut(title))

        # The one catch: matrices don't commute.
        catch = MathTex("AB", r"\neq", "BA", font_size=96)
        catch[1].set_color(VEL)
        self.play(Write(catch))
        self.play(Indicate(catch[1], color=VEL, scale_factor=1.4), run_time=1.0)

        ex = MathTex(
            r"\begin{bmatrix}1&1\\0&1\end{bmatrix}"
            r"\begin{bmatrix}1&0\\1&1\end{bmatrix}"
            r"=\begin{bmatrix}2&1\\1&1\end{bmatrix}",
            r"\ne",
            r"\begin{bmatrix}1&1\\1&2\end{bmatrix}"
            r"=\begin{bmatrix}1&0\\1&1\end{bmatrix}"
            r"\begin{bmatrix}1&1\\0&1\end{bmatrix}",
            font_size=34,
        ).next_to(catch, DOWN, buff=0.7)
        ex[1].set_color(VEL)
        self.play(FadeIn(ex, shift=0.3 * UP))
        self.wait(1.2)
        self.play(FadeOut(catch), FadeOut(ex))

        # Keep the order when you differentiate a product.
        pr = MathTex("(FG)'", "=", "F'G", "+", "FG'", font_size=60)
        self.play(Write(pr))
        keep = Text("keep the order — left stays left", font_size=30,
                    color=VEL).next_to(pr, DOWN, buff=0.6)
        self.play(Write(keep))
        self.wait(1.2)
        self.play(FadeOut(pr), FadeOut(keep))

        # Closing.
        l1 = Text("A number tells you how much.", font_size=36)
        l2 = Text("A matrix tells you how to move.", font_size=36, color=OP)
        VGroup(l1, l2).arrange(DOWN, buff=0.45).shift(0.6 * UP)
        self.play(Write(l1))
        self.play(Write(l2))
        self.wait(0.4)
        close = MathTex("e^{at}", r"\;\longrightarrow\;", "e^{At}",
                        font_size=72).shift(1.6 * DOWN)
        close[0].set_color(GREY_B)
        close[2].set_color(OP)
        self.play(Write(close))
        self.play(Circumscribe(close, color=OP), run_time=1.6)
        self.wait(1.2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.0)
