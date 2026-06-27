"""Why a chord is root + third + fifth — the harmonic series.

Built from scenes/overtones.script.md (6 scene classes, one idea each).
The major triad is harmonics 4:5:6 of a single vibrating string.

Palette is load-bearing:
    BLUE   = the fundamental / root (the input)            -> RAD
    YELLOW = the overtones / harmonic series (explained)   -> OVER
    GREEN  = the chord / result (the three notes 4:5:6)     -> CHORD
    string, walls, ladder, generic labels = white/grey

Render each scene, then stitch with `render.sh concat overtones_full
S1_Hook S2_String S3_Harmonics S4_Ladder S5_Triad S6_Why`.
"""
from manim import *
import numpy as np

RAD = BLUE          # fundamental / root
OVER = YELLOW       # overtones / harmonic series
CHORD = GREEN       # the resulting triad


# ----------------------------------------------------------------------------- helpers
def standing_wave(n, t, amp, y0, xL, xR, color, sw=4):
    """Mode n of a string pinned at x=xL, xR: sin(n*pi*x/L)*cos(n*t).

    Higher harmonics oscillate n times faster (phase n*t), which is the
    physical fact we want the eye to see. Pinned ends => y=y0 at both ends.
    """
    L = xR - xL
    return FunctionGraph(
        lambda x: y0 + amp * np.sin(n * PI * (x - xL) / L) * np.cos(n * t),
        x_range=[xL, xR, 0.02], color=color, stroke_width=sw,
    )


def make_keyboard(num_octaves=1, w=0.62, h=2.4, extra_top_c=True):
    """A piano keyboard. Returns (group, white, black, key_by_name).

    key_by_name maps e.g. "C0","E0","G0","C1" -> the key mobject so scenes
    can light a key by note name. Black keys sit after C,D,F,G,A.
    """
    names = ["C", "D", "E", "F", "G", "A", "B"]
    black_after = {0: "C#", 1: "D#", 3: "F#", 4: "G#", 5: "A#"}
    n_white = 7 * num_octaves + (1 if extra_top_c else 0)
    white = VGroup()
    key_by_name = {}
    for i in range(n_white):
        rect = Rectangle(width=w, height=h, stroke_width=1.6,
                         stroke_color=GREY_D, fill_color=WHITE, fill_opacity=1)
        rect.move_to(RIGHT * (i * w))
        white.add(rect)
        key_by_name[names[i % 7] + str(i // 7)] = rect
    black = VGroup()
    bw, bh = w * 0.58, h * 0.6
    for i in range(7 * num_octaves):
        idx = i % 7
        if idx in black_after:
            br = Rectangle(width=bw, height=bh, stroke_width=1.4,
                           stroke_color=BLACK, fill_color="#101010",
                           fill_opacity=1)
            br.move_to([i * w + w / 2, h / 2 - bh / 2, 0])
            black.add(br)
            key_by_name[black_after[idx] + str(i // 7)] = br
    kb = VGroup(white, black)
    kb.move_to(ORIGIN)
    return kb, white, black, key_by_name


# ----------------------------------------------------------------------------- S1
class S1_Hook(Scene):
    def construct(self):
        title = Text("Why these three notes?", font_size=46).to_edge(UP)
        self.play(Write(title), run_time=1.5)
        self.wait(0.3)

        # A tiny staff with C-E-G noteheads stacked in thirds.
        s = 0.32
        staff = VGroup(*[Line(2.2 * LEFT, 2.2 * RIGHT, color=GREY_D,
                              stroke_width=2).shift(UP * (k - 2) * s)
                         for k in range(5)]).shift(0.4 * DOWN)
        self.play(Create(staff), run_time=1.0)

        cy = staff.get_center()[1]
        heads = VGroup()
        for k, nm in zip((0, 1, 2), ("root", "third", "fifth")):
            head = Ellipse(width=0.36, height=0.26, color=CHORD,
                           fill_color=CHORD, fill_opacity=1, stroke_width=2)
            head.move_to([-0.6, cy + (k - 1) * 2 * s, 0])
            heads.add(head)
        self.play(LaggedStart(*[GrowFromCenter(h) for h in heads],
                              lag_ratio=0.3), run_time=1.6)

        lbls = VGroup(*[Text(t, font_size=26, color=CHORD)
                        for t in ("root", "third", "fifth")])
        for lab, h in zip(lbls, heads):
            lab.next_to(h, RIGHT, buff=0.9)
        self.play(LaggedStart(*[FadeIn(l, shift=0.2 * RIGHT) for l in lbls],
                              lag_ratio=0.25), run_time=1.4)

        brace = Brace(heads, LEFT, buff=0.25)
        btxt = brace.get_text("one chord")
        btxt.scale(0.8)
        self.play(GrowFromCenter(brace), FadeIn(btxt), run_time=1.0)
        self.wait(0.6)

        # Shift focus: the chord shrinks away; a string fades in center.
        chord_grp = VGroup(staff, heads, lbls, brace, btxt)
        self.play(chord_grp.animate.scale(0.45).to_corner(UR), run_time=1.2)

        string = Line(3.2 * LEFT, 3.2 * RIGHT, color=GREY_B, stroke_width=5)
        pins = VGroup(Dot(string.get_start(), color=WHITE),
                      Dot(string.get_end(), color=WHITE))
        hint = Text("...it's hiding inside one plucked string",
                    font_size=30).next_to(string, DOWN, buff=0.6)
        self.play(Create(string), FadeIn(pins), run_time=1.2)
        self.play(FadeIn(hint, shift=0.2 * UP), run_time=1.0)
        self.wait(1.2)


# ----------------------------------------------------------------------------- S2
class S2_String(Scene):
    def construct(self):
        xL, xR, y0 = -3.4, 3.4, 0.4
        wallL = Line(0.4 * DOWN, 0.4 * UP, color=GREY_B, stroke_width=8
                     ).move_to([xL, y0, 0])
        wallR = wallL.copy().move_to([xR, y0, 0])
        pinL = Dot([xL, y0, 0], color=WHITE)
        pinR = Dot([xR, y0, 0], color=WHITE)
        flat = Line([xL, y0, 0], [xR, y0, 0], color=GREY_B, stroke_width=4)
        self.play(Create(flat), FadeIn(VGroup(wallL, wallR, pinL, pinR)),
                  run_time=1.2)

        brace = Brace(flat, DOWN, buff=0.3)
        Llbl = brace.get_tex("L")
        self.play(GrowFromCenter(brace), Write(Llbl), run_time=1.0)
        self.wait(0.3)

        # Pluck: draw the fundamental arch, then let it oscillate.
        amp = 0.95
        arch = standing_wave(1, 0.0, amp, y0, xL, xR, RAD, sw=5)
        self.play(FadeOut(flat), Create(arch), run_time=1.2)

        t = ValueTracker(0.0)
        wave = always_redraw(
            lambda: standing_wave(1, t.get_value(), amp, y0, xL, xR, RAD, sw=5))
        self.remove(arch)
        self.add(wave)
        self.play(t.animate.set_value(6 * PI), run_time=5.0, rate_func=linear)

        flbl = MathTex("f", color=RAD, font_size=52).next_to(
            [xR, y0, 0], UR, buff=0.2)
        sub = Text("fundamental = the root", font_size=32, color=RAD
                   ).to_edge(DOWN).shift(0.2 * UP)
        self.play(Write(flbl), FadeIn(sub, shift=0.2 * UP), run_time=1.2)
        self.play(t.animate.set_value(12 * PI), run_time=4.0, rate_func=linear)
        self.wait(0.8)


# ----------------------------------------------------------------------------- S3
class S3_Harmonics(Scene):
    def construct(self):
        xL, xR = -3.6, 1.4
        amp = 0.32
        rows = [(1, 2.4, RAD), (2, 1.2, OVER), (3, 0.0, OVER), (4, -1.2, OVER)]

        title = Text("one string, many shapes at once", font_size=34
                     ).to_edge(UP)
        self.play(Write(title), run_time=1.2)

        # Static arches first (the "pluck" of each mode), drawn in sequence.
        statics = VGroup(*[standing_wave(n, 0.0, amp, y, xL, xR, c, sw=4)
                           for (n, y, c) in rows])
        pins = VGroup()
        for (n, y, c) in rows:
            pins.add(Dot([xL, y, 0], color=WHITE, radius=0.045),
                     Dot([xR, y, 0], color=WHITE, radius=0.045))
        self.play(FadeIn(pins),
                  LaggedStart(*[Create(s) for s in statics], lag_ratio=0.3),
                  run_time=3.0)
        self.wait(0.3)

        # Swap to live oscillators (identical at t=0) and vibrate together,
        # mode n at n times the speed.
        t = ValueTracker(0.0)
        live = VGroup(*[
            always_redraw(lambda n=n, y=y, c=c:
                          standing_wave(n, t.get_value(), amp, y, xL, xR, c, 4))
            for (n, y, c) in rows])
        self.remove(statics)
        self.add(live)
        self.play(t.animate.set_value(6 * PI), run_time=6.0, rate_func=linear)

        # Frequency labels f, 2f, 3f, 4f, 5f, 6f to the right.
        freq_rows = [(1, 2.4, RAD), (2, 1.2, OVER), (3, 0.0, OVER),
                     (4, -1.2, OVER), (5, -2.2, OVER), (6, -2.95, OVER)]
        labels = VGroup()
        for (n, y, c) in freq_rows:
            tex = "f" if n == 1 else f"{n}f"
            labels.add(MathTex(tex, color=c, font_size=40).move_to([2.7, y, 0]))
        self.play(LaggedStart(*[Write(l) for l in labels], lag_ratio=0.15),
                  run_time=2.4)

        note = Text("overtones = exact whole-number multiples",
                    font_size=28, color=OVER).to_edge(DOWN)
        self.play(FadeIn(note), run_time=1.0)
        self.play(LaggedStart(*[Indicate(l, color=WHITE) for l in labels],
                              lag_ratio=0.08), run_time=1.8)
        # Keep the whole stack vibrating while the narration lands the point.
        self.play(t.animate.set_value(16 * PI), run_time=5.0, rate_func=linear)
        self.wait(0.8)


# ----------------------------------------------------------------------------- S4
class S4_Ladder(Scene):
    def construct(self):
        title = Text("which note is each harmonic?", font_size=34).to_edge(UP)
        self.play(Write(title), run_time=1.2)

        # Frequency ladder (left): rungs 1..6, height grows with frequency.
        x0, ybot, dy = -4.6, -2.6, 0.78
        rungs, rlabels = VGroup(), VGroup()
        for i in range(6):
            n = i + 1
            y = ybot + i * dy
            rung = Line([x0, y, 0], [x0 + 1.1, y, 0], color=GREY_B,
                        stroke_width=5)
            lab = MathTex("f" if n == 1 else f"{n}f", font_size=34
                          ).next_to(rung, LEFT, buff=0.2)
            rungs.add(rung)
            rlabels.add(lab)
        rail = Line(rungs[0].get_start(), rungs[5].get_start(),
                    color=GREY_D, stroke_width=2)
        self.play(Create(rail),
                  LaggedStart(*[Create(r) for r in rungs], lag_ratio=0.12),
                  LaggedStart(*[Write(l) for l in rlabels], lag_ratio=0.12),
                  run_time=3.0)

        # Keyboard (bottom-right).
        kb, white, black, K = make_keyboard(1)
        kb.scale(0.92).to_edge(DOWN, buff=0.35).shift(2.7 * RIGHT)
        self.play(FadeIn(kb, shift=0.3 * UP), run_time=1.0)

        def light(name, color):
            self.play(K[name].animate.set_fill(color, 1.0), run_time=0.45)

        def key_label(name, text, color):
            lab = Text(text, font_size=24, color=color
                       ).next_to(K[name], UP, buff=0.12)
            self.play(FadeIn(lab, shift=0.1 * UP), run_time=0.5)
            return lab

        # The octave rule: harmonics 1, 2, 4 are all the root.
        rule = MathTex(r"\times 2 \;=\; \text{octave (same note)}",
                       font_size=34, color=RAD).next_to(title, DOWN, buff=0.35)
        self.play(Write(rule), run_time=1.3)
        self.play(Indicate(rungs[0], color=RAD), Indicate(rungs[1], color=RAD),
                  Indicate(rungs[3], color=RAD), run_time=1.6)
        light("C0", RAD)
        light("C1", RAD)
        key_label("C0", "C = root", RAD)
        self.wait(1.4)
        self.play(FadeOut(rule), run_time=0.5)

        # Harmonic 2 -> the root again, one octave up.
        self.play(Indicate(rungs[1], color=RAD),
                  Indicate(K["C1"], color=RAD), run_time=1.2)
        self.wait(0.8)

        # Harmonic 3 -> the fifth (G).
        self.play(Indicate(rungs[2], color=OVER), run_time=1.1)
        light("G0", OVER)
        key_label("G0", "G = 5th", OVER)
        self.wait(1.4)

        # Harmonic 4 -> the root once more.
        self.play(Indicate(rungs[3], color=RAD),
                  Indicate(K["C0"], color=RAD), run_time=1.2)
        self.wait(1.0)

        # Harmonic 5 -> the major third (E).
        self.play(Indicate(rungs[4], color=OVER), run_time=1.1)
        light("E0", OVER)
        key_label("E0", "E = 3rd", OVER)
        self.wait(1.4)

        # Harmonic 6 -> the fifth again.
        self.play(Indicate(rungs[5], color=OVER), run_time=1.1)
        self.play(K["G0"].animate.set_fill(OVER, 1.0), Indicate(K["G0"]),
                  run_time=0.9)
        self.wait(1.5)


# ----------------------------------------------------------------------------- S5
class S5_Triad(Scene):
    def construct(self):
        title = Text("throw away the repeated octaves", font_size=34
                     ).to_edge(UP)
        self.play(Write(title), run_time=1.2)

        kb, white, black, K = make_keyboard(1)
        kb.scale(1.05).move_to(0.6 * DOWN)
        self.play(FadeIn(kb), run_time=1.0)

        # Start from the S4 end-state colours.
        K["C0"].set_fill(RAD, 1.0)
        K["C1"].set_fill(RAD, 1.0)
        K["G0"].set_fill(OVER, 1.0)
        K["E0"].set_fill(OVER, 1.0)
        self.add(kb)
        self.wait(0.4)

        # Discard the duplicate octave C.
        self.play(K["C1"].animate.set_fill(WHITE, 1.0), run_time=0.8)
        self.wait(0.9)

        # Three notes remain -> the triad, in green.
        self.play(K["C0"].animate.set_fill(CHORD, 1.0),
                  K["E0"].animate.set_fill(CHORD, 1.0),
                  K["G0"].animate.set_fill(CHORD, 1.0), run_time=1.0)
        labs = VGroup(
            Text("root", font_size=24, color=CHORD).next_to(K["C0"], UP, buff=0.12),
            Text("third", font_size=24, color=CHORD).next_to(K["E0"], UP, buff=0.12),
            Text("fifth", font_size=24, color=CHORD).next_to(K["G0"], UP, buff=0.12),
        )
        self.play(LaggedStart(*[FadeIn(l, shift=0.1 * UP) for l in labs],
                              lag_ratio=0.2), run_time=1.4)
        self.wait(1.5)

        # The ratio 4:5:6, tied to the three keys.
        ratio = MathTex("4", ":", "5", ":", "6", font_size=80, color=CHORD
                        ).next_to(kb, UP, buff=0.0).move_to(2.5 * UP)
        self.play(Write(ratio), run_time=1.3)
        connectors = VGroup(
            Line(ratio[0].get_bottom(), K["C0"].get_top(), color=CHORD,
                 stroke_width=2),
            Line(ratio[2].get_bottom(), K["E0"].get_top(), color=CHORD,
                 stroke_width=2),
            Line(ratio[4].get_bottom(), K["G0"].get_top(), color=CHORD,
                 stroke_width=2),
        )
        self.play(LaggedStart(*[Create(c) for c in connectors],
                              lag_ratio=0.2), run_time=1.2)
        self.wait(1.2)

        cap = Text("the major chord", font_size=30, color=CHORD
                   ).to_edge(DOWN)
        self.play(FadeIn(cap),
                  Circumscribe(VGroup(K["C0"], K["E0"], K["G0"]), color=CHORD),
                  run_time=1.6)
        self.wait(2.5)


# ----------------------------------------------------------------------------- S6
class S6_Why(Scene):
    def construct(self):
        title = Text("why it sounds settled", font_size=36).to_edge(UP)
        self.play(Write(title), run_time=1.2)

        # Two overtone ladders. Root harmonics at 1..6; the fifth's
        # fundamental is 1.5f, so its harmonics land at 1.5, 3, 4.5, 6 --
        # and 3 & 6 coincide with the root's. Shared overtones = consonance.
        ybot, k = -2.4, 0.66
        xr, xf = -2.6, 2.6

        def ladder(freqs, x, color):
            g = VGroup()
            ticks = {}
            for fr in freqs:
                y = ybot + k * fr
                t = Line([x - 0.7, y, 0], [x + 0.7, y, 0], color=color,
                         stroke_width=5)
                g.add(t)
                ticks[fr] = t
            return g, ticks

        root_g, root_t = ladder([1, 2, 3, 4, 5, 6], xr, RAD)
        fifth_g, fifth_t = ladder([1.5, 3, 4.5, 6], xf, OVER)
        root_lbl = Text("root", font_size=26, color=RAD).next_to(root_g, DOWN)
        fifth_lbl = Text("fifth", font_size=26, color=OVER).next_to(fifth_g, DOWN)

        self.play(Create(root_g), Write(root_lbl), run_time=1.5)
        self.play(Create(fifth_g), Write(fifth_lbl), run_time=1.5)
        self.wait(0.4)

        # Coinciding overtones: root's 3 == fifth's 3, root's 6 == fifth's 6.
        links = VGroup(
            DashedLine(root_t[3].get_right(), fifth_t[3].get_left(),
                       color=CHORD, stroke_width=3),
            DashedLine(root_t[6].get_right(), fifth_t[6].get_left(),
                       color=CHORD, stroke_width=3),
        )
        self.play(Create(links), run_time=1.2)
        self.play(Indicate(root_t[3], color=CHORD),
                  Indicate(fifth_t[3], color=CHORD),
                  Indicate(root_t[6], color=CHORD),
                  Indicate(fifth_t[6], color=CHORD), run_time=1.2)
        note = Text("simple ratios -> shared overtones -> no clash",
                    font_size=28, color=CHORD).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=1.0)
        self.wait(1.0)

        # End card.
        self.play(FadeOut(VGroup(root_g, fifth_g, root_lbl, fifth_lbl,
                                 links, note)), run_time=0.8)
        final = MathTex(r"\text{root}", ":", r"\text{third}", ":",
                        r"\text{fifth}", "=", "4", ":", "5", ":", "6",
                        font_size=60, color=CHORD).move_to(0.6 * UP)
        self.play(Write(final), run_time=1.6)
        tag = Text("the chord was inside the note all along",
                   font_size=30).next_to(final, DOWN, buff=0.6)
        self.play(FadeIn(tag, shift=0.2 * UP),
                  Circumscribe(final, color=CHORD), run_time=1.6)
        self.wait(1.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.0)
