from manim import *


class PythagoreanIntro(Scene):
    """A short pedagogical scene: introduce a right triangle, label its sides,
    then reveal a^2 + b^2 = c^2 with term-by-term emphasis."""

    def construct(self):
        # Right triangle via explicit vertices (clear, controllable geometry).
        a, b = 3.0, 2.0
        tri = Polygon(
            [-a / 2, -b / 2, 0],
            [a / 2, -b / 2, 0],
            [a / 2, b / 2, 0],
            color=BLUE,
        )
        tri.set_fill(BLUE, opacity=0.25)

        # Build the figure first, in silence, so the reveal is a clean beat.
        self.play(Create(tri), run_time=1.2)
        self.wait(0.3)

        # The equation: one Mobject, so we can color individual terms.
        eq = MathTex("a^2", "+", "b^2", "=", "c^2").scale(1.4)
        eq.to_edge(UP)
        eq[0].set_color(GREEN)
        eq[2].set_color(YELLOW)
        eq[4].set_color(RED)

        # Write reveals the equation as if being drawn — good for "new idea".
        self.play(Write(eq), run_time=1.5)

        # Emphasis: pulse each term so the eye tracks the algebra.
        for term in (eq[0], eq[2], eq[4]):
            self.play(Indicate(term, scale_factor=1.3), run_time=0.6)

        self.wait(0.5)


class PlainTextCard(Scene):
    """Text() uses Pango (no LaTeX needed) — good fallback for titles."""

    def construct(self):
        title = Text("Manim works", font_size=72, gradient=(BLUE, YELLOW))
        self.play(FadeIn(title, shift=UP), run_time=1.0)
        self.wait(0.5)
