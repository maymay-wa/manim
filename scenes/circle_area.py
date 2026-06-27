"""Why the area of a circle is pi r^2 — the 3-minute version.

Built from scenes/circle_area.script.md (6 scene classes, one idea each).
Palette is load-bearing:
    BLUE   = radius / the input x
    YELLOW = circumference / the unrolled strips  (the thing being explained)
    GREEN  = the triangle / the result pi r^2
Render each scene, then stitch with `render.sh concat circle_area_full
S1_Hook S2_Rings S3_UnrollOne S4_StackTriangle S5_Reveal S6_Recap`.
"""
from manim import *
import numpy as np

R = 1.6                      # disc radius in scene units; 2*pi*R ~= 10 fits frame
PERIM = YELLOW
RAD = BLUE
RESULT = GREEN


def make_rings(n, center=ORIGIN, r=R, opacity=0.9):
    """Concentric annuli, outer (i=0, yellow) -> inner (blue)."""
    g = VGroup()
    for i in range(n):
        outer = r * (n - i) / n
        inner = r * (n - i - 1) / n
        col = interpolate_color(YELLOW, BLUE, i / (n - 1)) if n > 1 else PERIM
        g.add(Annulus(inner_radius=inner, outer_radius=outer, color=col,
                      fill_opacity=opacity, stroke_width=0).move_to(center))
    return g


class S1_Hook(Scene):
    def construct(self):
        title = MathTex("A = \\pi r^2", font_size=72).to_edge(UP)
        self.play(Write(title), run_time=1.5)
        self.wait(0.5)

        c = 0.3 * DOWN
        circle = Circle(radius=R, color=PERIM).move_to(c)
        radius = Line(c, c + R * RIGHT, color=RAD)
        r_lbl = MathTex("r", color=RAD).next_to(radius, UP, buff=0.12)
        self.play(Create(circle), run_time=1.2)
        self.play(Create(radius), Write(r_lbl), run_time=1.0)
        self.wait(0.4)

        q = MathTex("?", color=RESULT, font_size=96).move_to(c)
        self.play(GrowFromCenter(q), run_time=1.0)
        self.wait(1.5)


class S2_Rings(Scene):
    def construct(self):
        c = 0.3 * DOWN
        N = 9
        rings = make_rings(N, center=c)
        self.play(LaggedStart(*[FadeIn(rg) for rg in rings],
                              lag_ratio=0.12), run_time=2.5)
        self.wait(0.5)

        # Pick one ring partway out (index 3 from the outside).
        k = 3
        chosen = rings[k]
        x_val = R * (N - k - 0.5) / N            # mid-radius of that ring
        self.play(rings.animate.set_opacity(0.25),
                  chosen.animate.set_opacity(1.0), run_time=0.8)
        self.play(Indicate(chosen, scale_factor=1.06, color=WHITE), run_time=1.0)

        xline = Line(c, c + x_val * RIGHT, color=RAD, stroke_width=6)
        x_lbl = MathTex("x", color=RAD).next_to(xline, UP, buff=0.1)
        self.play(Create(xline), Write(x_lbl), run_time=1.2)
        self.wait(0.4)

        length = MathTex("\\text{length} = 2\\pi x", color=PERIM).to_edge(UP)
        self.play(Write(length), run_time=1.5)
        self.wait(1.5)


class S3_UnrollOne(Scene):
    def construct(self):
        c = 1.2 * UP
        N = 9
        k = 3
        x_val = R * (N - k - 0.5) / N
        rings = make_rings(N, center=c).set_opacity(0.25)
        chosen = rings[k].copy().set_opacity(1.0)
        self.add(rings, chosen)
        cap = MathTex("2\\pi x", color=PERIM).next_to(chosen, UP, buff=0.1)
        self.play(Write(cap))
        self.wait(0.3)

        # Cut and straighten: the ring becomes a thin horizontal strip of
        # width 2*pi*x. Keep it the SAME object (Transform, not recreate).
        w = 2 * PI * x_val
        strip = Rectangle(width=w, height=0.18, color=PERIM,
                          fill_opacity=0.95, stroke_width=0).move_to(1.4 * DOWN)
        cap_target = MathTex("2\\pi x", color=PERIM).next_to(strip, UP, buff=0.12)
        self.play(Transform(chosen, strip),
                  Transform(cap, cap_target), run_time=2.0)
        self.wait(0.4)

        # Short ring (center) vs long ring (rim).
        short = Rectangle(width=2 * PI * (0.2 * R), height=0.18, color=PERIM,
                          fill_opacity=0.5, stroke_width=0)
        long = Rectangle(width=2 * PI * R, height=0.18, color=PERIM,
                         fill_opacity=0.5, stroke_width=0)
        grp = VGroup(long, strip.copy(), short).arrange(DOWN, buff=0.18,
                                                        aligned_edge=LEFT)
        grp.move_to(1.6 * DOWN)
        self.play(FadeOut(chosen), FadeOut(cap),
                  FadeIn(grp[0]), FadeIn(grp[2]), run_time=1.2)
        self.wait(1.5)


class S4_StackTriangle(Scene):
    def construct(self):
        N = 30
        x_left = -PI * R
        y_base = -2.3

        bars = VGroup()
        for i in range(N):
            x_i = R * (N - i) / N
            w = 2 * PI * x_i
            h = R / N
            col = interpolate_color(YELLOW, BLUE, i / (N - 1))
            bar = Rectangle(width=w, height=h, color=col,
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([x_left + w / 2, y_base + (i + 0.5) * h, 0])
            bars.add(bar)

        cap = Text("unroll every ring and stack them", font_size=32).to_edge(UP)
        self.play(Write(cap), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(b, shift=0.2 * RIGHT) for b in bars],
                              lag_ratio=0.04), run_time=3.0)
        self.wait(0.5)

        tri = Polygon([x_left, y_base, 0],
                      [x_left + 2 * PI * R, y_base, 0],
                      [x_left, y_base + R, 0],
                      color=RESULT, stroke_width=4)
        self.play(Create(tri), run_time=1.5)
        self.wait(0.3)

        base = Line([x_left, y_base, 0], [x_left + 2 * PI * R, y_base, 0])
        bbrace = Brace(base, DOWN)
        blbl = bbrace.get_tex("2\\pi r")
        blbl.set_color(PERIM)
        self.play(GrowFromCenter(bbrace), Write(blbl), run_time=1.2)

        side = Line([x_left, y_base, 0], [x_left, y_base + R, 0])
        hbrace = Brace(side, LEFT)
        hlbl = hbrace.get_tex("r")
        hlbl.set_color(RAD)
        self.play(GrowFromCenter(hbrace), Write(hlbl), run_time=1.2)
        self.wait(1.5)


class S5_Reveal(Scene):
    def construct(self):
        tri = Polygon([-2.6, -1.4, 0], [2.6, -1.4, 0], [-2.6, 1.0, 0],
                      color=RESULT, stroke_width=4, fill_opacity=0.12)
        self.play(Create(tri), run_time=1.0)

        e1 = MathTex("A", "=", "\\tfrac{1}{2}", "\\cdot", "b", "\\cdot", "h"
                     ).to_edge(UP)
        self.play(Write(e1), run_time=1.5)
        self.wait(0.8)

        e2 = MathTex("A", "=", "\\tfrac{1}{2}", "\\cdot", "2\\pi r", "\\cdot",
                     "r").to_edge(UP)
        e2.set_color_by_tex("2\\pi r", PERIM)
        e2.set_color_by_tex("r", RAD)
        self.play(TransformMatchingTex(e1, e2), run_time=1.5)
        self.wait(0.8)

        self.play(Indicate(e2[2], color=WHITE),
                  Indicate(e2[4][0], color=WHITE), run_time=1.2)

        e3 = MathTex("A", "=", "\\pi r", "\\cdot", "r").to_edge(UP)
        e3.set_color_by_tex("\\pi r", PERIM)
        self.play(TransformMatchingTex(e2, e3), run_time=1.5)
        self.wait(0.5)

        e4 = MathTex("A", "=", "\\pi r^2", color=RESULT, font_size=72).to_edge(UP)
        self.play(TransformMatchingTex(e3, e4), run_time=1.2)
        self.play(Circumscribe(e4, color=RESULT), run_time=1.5)
        self.wait(1.5)


class S6_Recap(Scene):
    def construct(self):
        # Left: the ringed disc.  Right: the triangle.
        disc = make_rings(9, center=3.6 * LEFT + 0.2 * DOWN, r=1.1)

        x_left, y_base = 0.4, -1.3
        tri = Polygon([x_left, y_base, 0], [x_left + 4.2, y_base, 0],
                      [x_left, y_base + 1.1, 0], color=RESULT,
                      stroke_width=4, fill_opacity=0.12)

        self.play(FadeIn(disc), Create(tri), run_time=1.5)
        arrow = Arrow(disc.get_right(), tri.get_left(), color=PERIM, buff=0.3)
        self.play(Create(arrow), run_time=1.0)

        note = Text("the 2π comes from each ring's length",
                    font_size=30, color=PERIM).to_edge(UP)
        self.play(Write(note), run_time=1.5)
        self.wait(1.0)

        formula = MathTex("A = \\pi \\, r \\cdot r", font_size=60).to_edge(DOWN)
        formula.set_color_by_tex("r", RAD)
        self.play(Write(formula), run_time=1.2)
        self.play(Indicate(formula, color=RESULT), run_time=1.0)

        final = MathTex("A = \\pi r^2", color=RESULT, font_size=72)
        self.play(ReplacementTransform(formula, final.to_edge(DOWN)),
                  run_time=1.0)
        self.play(Circumscribe(final, color=RESULT), run_time=1.5)
        self.wait(1.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.0)
