"""Clique -> Independent Set: a reduction, and what NP-completeness means.

Built from scenes/np_reduction.script.md + scenes/np_reduction.brief.md.
Seven scene classes, one Act each:
    S1_Hook        two questions on one friendship graph
    S2_Witness     membership in NP via a witness (find=hard, check=easy)
    S3_NPvsNPC     the landscape: NP vs the NP-complete inner circle
    S4_Reduction   what a reduction accomplishes (hardness flows backward)
    S5_Complement  run the reduction: build the complement, flip every edge
    S6_TriangleFlip  zoom into the mechanism: clique <=> independent set
    S7_Synthesis   the two-step recipe -> Independent Set is NP-complete; why

Palette is load-bearing (see brief):
    BLUE   = a present edge / friendship / "connected"
    YELLOW = the clique  (all-mutually-connected set)
    GREEN  = the independent set (all-mutually-NON-connected) + verification check
    ORANGE = the reduction / translator machine / the witness label
    RED    = hardness / NP-complete
Vertex POSITIONS never move across S1/S5/S6/S7 -- that stillness sells the
"same six people, photographic negative" metaphor.

Render each, then stitch:
    render.sh concat np_reduction_full S1_Hook S2_Witness S3_NPvsNPC \
        S4_Reduction S5_Complement S6_TriangleFlip S7_Synthesis
"""
from manim import *
import numpy as np

# ---- Palette ----
EDGE = BLUE        # a present edge / friendship
CLIQUE = YELLOW    # all-mutually-connected set
INDSET = GREEN     # all-mutually-non-connected set; verification check
REDUCE = ORANGE    # the reduction machine / arrow / witness label
HARD = RED         # hardness / NP-complete

# ---- The one shared friendship graph G (positions never move) ----
LABELS = ["A", "B", "C", "D", "E", "F"]
_ANGLES = {"A": 90, "B": 30, "C": -30, "D": -90, "E": -150, "F": 150}
HEX_R = 2.5
POS = {k: HEX_R * np.array([np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a)), 0.0])
       for k, a in _ANGLES.items()}

# 8 edges: the full hexagon perimeter + two diagonals (BF, AD).
# Clique {A,B,F} needs AB, AF, BF all present -- they are.
G_EDGES = [("A", "B"), ("A", "F"), ("B", "F"), ("B", "C"),
           ("C", "D"), ("D", "E"), ("E", "F"), ("A", "D")]
CLIQUE_SET = ["A", "B", "F"]      # a clique in G
WITNESS_SET = ["A", "C", "E"]     # an independent set in G (no internal edge)


def _norm(e):
    return tuple(sorted(e))


def _all_pairs():
    out = []
    for i in range(len(LABELS)):
        for j in range(i + 1, len(LABELS)):
            out.append((LABELS[i], LABELS[j]))
    return out


# Complement: every pair NOT in G. {A,B,F} has no internal edge here.
_GSET = {_norm(e) for e in G_EDGES}
GBAR_EDGES = [p for p in _all_pairs() if _norm(p) not in _GSET]


def build_vertices(center=ORIGIN, scale=1.0, dot_radius=0.14,
                   font_size=26, label_buff=0.40, show_labels=True):
    """label -> VGroup(Dot[, label]); plus a VGroup of all six."""
    vobs = {}
    for k in LABELS:
        p = center + scale * POS[k]
        dot = Dot(p, radius=dot_radius, color=GREY_B, z_index=2)
        if show_labels:
            outward = normalize(p - center) if not np.allclose(p, center) else UP
            lbl = Text(k, font_size=font_size, color=WHITE, z_index=3
                       ).move_to(p + label_buff * outward)
            vobs[k] = VGroup(dot, lbl)
        else:
            vobs[k] = VGroup(dot)
    grp = VGroup(*[vobs[k] for k in LABELS])
    return vobs, grp


def build_edge(u, v, vobs, color=EDGE, stroke_width=4):
    return Line(vobs[u][0].get_center(), vobs[v][0].get_center(),
                color=color, stroke_width=stroke_width, buff=0.16, z_index=0)


def build_edges(edge_list, vobs, color=EDGE, stroke_width=4):
    d, grp = {}, VGroup()
    for (u, v) in edge_list:
        e = build_edge(u, v, vobs, color=color, stroke_width=stroke_width)
        d[_norm((u, v))] = e
        grp.add(e)
    return d, grp


def mini_graph(center, scale, edge_list, set_color):
    """A small recolored copy for the side-by-side finale (no labels)."""
    vobs, vgrp = build_vertices(center=center, scale=scale, dot_radius=0.09,
                                show_labels=False)
    _, egrp = build_edges(edge_list, vobs, stroke_width=3)
    for k in CLIQUE_SET:
        vobs[k][0].set_color(set_color)
    return VGroup(egrp, vgrp)


# =====================================================================
class S1_Hook(Scene):
    def construct(self):
        vobs, vgrp = build_vertices()
        edict, egrp = build_edges(G_EDGES, vobs)

        # people first, then friendships
        self.play(LaggedStart(*[FadeIn(vobs[k], scale=0.6) for k in LABELS],
                              lag_ratio=0.15), run_time=2.0)
        self.play(LaggedStart(*[Create(e) for e in egrp], lag_ratio=0.12),
                  run_time=2.5)
        self.wait(3.5)

        # Q1: largest clique -- the trio {A,B,F}
        q1 = Text("largest clique?", font_size=30, color=CLIQUE).to_corner(UL)
        self.play(Write(q1), run_time=1.0)
        tri = Polygon(*[vobs[k][0].get_center() for k in CLIQUE_SET],
                      color=CLIQUE, fill_opacity=0.18, stroke_width=0, z_index=-1)
        cl_dots = VGroup(*[vobs[k][0] for k in CLIQUE_SET])
        cl_edges = VGroup(*[edict[_norm(e)] for e in
                            [("A", "B"), ("A", "F"), ("B", "F")]])
        self.play(FadeIn(tri), cl_dots.animate.set_color(CLIQUE),
                  cl_edges.animate.set_color(CLIQUE), run_time=1.2)
        self.play(Indicate(VGroup(cl_dots, cl_edges), color=CLIQUE,
                           scale_factor=1.08), run_time=1.0)
        self.wait(4.0)

        # back to neutral
        self.play(FadeOut(tri), cl_dots.animate.set_color(GREY_B),
                  cl_edges.animate.set_color(EDGE), run_time=0.8)
        self.wait(1.0)

        # Q2: largest independent set -- preview the strangers {A,C,E}
        q2 = Text("largest independent set?", font_size=30,
                  color=INDSET).to_corner(UR)
        self.play(Write(q2), run_time=1.0)
        ind_dots = VGroup(*[vobs[k][0] for k in WITNESS_SET])
        self.play(Indicate(ind_dots, color=INDSET, scale_factor=1.18),
                  run_time=1.2)
        self.wait(4.0)

        hint = Text("secretly the same problem", font_size=26,
                    color=GREY_B).to_edge(DOWN)
        self.play(FadeIn(hint), run_time=1.0)
        self.wait(5.0)


# =====================================================================
class S2_Witness(Scene):
    def construct(self):
        vobs, vgrp = build_vertices()
        edict, egrp = build_edges(G_EDGES, vobs)
        graph = VGroup(egrp, vgrp)
        self.add(graph)
        self.wait(1.5)

        # finding it: the search explodes
        self.play(graph.animate.set_opacity(0.22), run_time=0.8)
        boom = MathTex("2^n", color=HARD, font_size=80).to_edge(UP)
        find_l = Text("finding it: hard", font_size=28,
                      color=HARD).next_to(boom, DOWN, buff=0.2)
        self.play(Write(boom), FadeIn(find_l, shift=0.2 * DOWN), run_time=1.0)
        for combo in [["A", "C"], ["B", "D", "E"], ["C", "F"],
                      ["A", "C", "E"], ["B", "E"]]:
            self.play(*[Indicate(vobs[k][0], color=WHITE, scale_factor=1.3)
                        for k in combo], run_time=0.35)
        self.wait(2.0)
        self.play(FadeOut(boom), FadeOut(find_l), run_time=0.5)

        # the witness: 3 vertices handed to you
        wlabel = Text("witness", font_size=32, color=REDUCE).to_edge(UP)
        self.play(Write(wlabel), run_time=0.7)
        wdots = VGroup(*[vobs[k][0] for k in WITNESS_SET])
        wlabels = VGroup(*[vobs[k][1] for k in WITNESS_SET])
        self.play(wdots.animate.set_color(INDSET).set_opacity(1.0),
                  wlabels.animate.set_opacity(1.0), run_time=1.0)
        self.wait(4.5)

        # verify each of the 3 pairs: probe -> green check
        check_l = Text("checking: easy", font_size=28,
                       color=INDSET).next_to(wlabel, DOWN, buff=0.2)
        self.play(FadeIn(check_l, shift=0.2 * DOWN), run_time=0.5)
        for (u, v) in [("A", "C"), ("C", "E"), ("A", "E")]:
            pu, pv = vobs[u][0].get_center(), vobs[v][0].get_center()
            probe = DashedLine(pu, pv, color=INDSET, stroke_width=3, buff=0.16)
            chk = MathTex(r"\checkmark", color=INDSET, font_size=44
                          ).move_to((pu + pv) / 2)
            self.play(Create(probe), run_time=0.45)
            self.play(FadeOut(probe), FadeIn(chk, scale=0.5), run_time=0.4)
            self.wait(0.8)
        self.wait(2.5)

        # the definition of NP
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.5)
        card = VGroup(
            Text("NP", font_size=44, color=HARD, weight=BOLD),
            Text("if the answer is YES, a short witness", font_size=28),
            Text("lets you VERIFY it quickly", font_size=28),
        ).arrange(DOWN, buff=0.3)
        box = SurroundingRectangle(card, color=HARD, buff=0.4)
        self.play(Write(card), Create(box), run_time=1.6)
        self.play(Circumscribe(box, color=HARD), run_time=1.2)
        self.wait(9.0)


# =====================================================================
class S3_NPvsNPC(Scene):
    def construct(self):
        c = 0.2 * DOWN
        np_blob = Ellipse(width=11, height=6.6, color=HARD, stroke_width=3,
                          fill_opacity=0.04).move_to(c)
        np_lbl = Text("NP", font_size=36, color=HARD).move_to(c + 2.6 * UP + 4.2 * LEFT)
        np_sub = Text("(easy to check)", font_size=20,
                      color=GREY_B).next_to(np_lbl, DOWN, buff=0.1)
        self.play(Create(np_blob), FadeIn(np_lbl), FadeIn(np_sub), run_time=1.2)
        self.wait(3.0)

        offs = [(-3.6, 1.4), (3.5, 1.5), (-4.0, -1.4), (3.8, -1.3),
                (-1.6, 2.0), (2.0, 2.0), (-4.4, 0.3)]
        outer = VGroup(*[Dot(c + np.array([x, y, 0.0]), radius=0.09,
                             color=GREY_B) for (x, y) in offs])
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in outer],
                              lag_ratio=0.1), run_time=1.5)
        self.wait(2.5)

        inner = Ellipse(width=4.4, height=3.0, color=HARD, stroke_width=3,
                        fill_opacity=0.18).move_to(c)
        inner_lbl = Text("NP-complete", font_size=24,
                         color=HARD).move_to(c + 0.95 * UP)
        inner_sub = Text("(the hardest in NP)", font_size=18,
                         color=GREY_B).next_to(inner_lbl, DOWN, buff=0.1)
        self.play(Create(inner), FadeIn(inner_lbl), FadeIn(inner_sub),
                  run_time=1.2)
        self.wait(4.0)

        # every NP problem reduces INTO the inner circle
        arrows = VGroup(*[Arrow(d.get_center(), c, buff=0.2, color=GREY_B,
                                stroke_width=2.5,
                                max_tip_length_to_length_ratio=0.12)
                          for d in outer])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.08),
                  run_time=2.0)
        self.wait(5.0)

        # Clique is inside; Independent Set's status is the question
        self.play(FadeOut(arrows), FadeOut(inner_lbl), FadeOut(inner_sub),
                  run_time=0.5)
        clq = Dot(c + 0.15 * DOWN, radius=0.12, color=HARD)
        clq_l = Text("Clique", font_size=24, color=HARD).next_to(clq, UP, buff=0.12)
        self.play(GrowFromCenter(clq), FadeIn(clq_l), run_time=0.8)
        self.wait(2.5)
        isd = Dot(c + np.array([0.3, -2.5, 0.0]), radius=0.12, color=INDSET)
        isd_l = Text("Independent Set", font_size=24,
                     color=INDSET).next_to(isd, DOWN, buff=0.12)
        q = MathTex("?", font_size=46).next_to(isd, RIGHT, buff=0.25)
        self.play(GrowFromCenter(isd), FadeIn(isd_l), Write(q), run_time=1.0)
        self.play(Indicate(q, color=WHITE), run_time=0.8)
        self.wait(7.0)


# =====================================================================
class S4_Reduction(Scene):
    def construct(self):
        box = RoundedRectangle(width=2.8, height=1.5, corner_radius=0.2,
                               color=REDUCE, stroke_width=4).move_to(0.6 * UP)
        box_l = Text("REDUCTION", font_size=24, color=REDUCE).move_to(box)
        self.play(Create(box), Write(box_l), run_time=1.0)
        self.wait(2.0)

        a = MathTex("A", font_size=56).move_to(box.get_center() + 4.0 * LEFT)
        b = MathTex("B", font_size=56).move_to(box.get_center() + 4.0 * RIGHT)
        ar1 = Arrow(a.get_right(), box.get_left(), buff=0.25, color=WHITE)
        ar2 = Arrow(box.get_right(), b.get_left(), buff=0.25, color=WHITE)

        self.play(FadeIn(a, shift=0.3 * RIGHT), run_time=0.6)
        self.play(GrowArrow(ar1), run_time=0.6)
        a_copy = a.copy()
        self.play(a_copy.animate.move_to(box.get_center()).set_opacity(0.0),
                  run_time=0.7)
        self.remove(a_copy)
        self.play(GrowArrow(ar2), FadeIn(b, shift=0.3 * RIGHT), run_time=0.7)
        self.wait(3.0)

        # answer preserved
        ya = Text("YES", font_size=26, color=INDSET).next_to(a, DOWN, buff=0.5)
        yb = Text("YES", font_size=26, color=INDSET).next_to(b, DOWN, buff=0.5)
        link = Text("answer preserved", font_size=24,
                    color=GREY_B).next_to(box, DOWN, buff=1.7)
        self.play(FadeIn(ya), run_time=0.5)
        self.play(TransformFromCopy(ya, yb), FadeIn(link), run_time=0.9)
        self.wait(4.5)

        # hardness flows backward
        self.play(FadeOut(ya), FadeOut(yb), FadeOut(link), run_time=0.4)
        htxt = Text("hardness flows backward", font_size=26,
                    color=HARD).to_edge(DOWN)
        self.play(FadeIn(htxt), run_time=0.5)
        glow = Dot(color=HARD, radius=0.14).move_to(b.get_center())
        self.add(glow)
        self.play(glow.animate.move_to(box.get_center()), run_time=0.7)
        self.play(glow.animate.move_to(a.get_center()), run_time=0.7)
        self.play(Indicate(a, color=HARD), run_time=0.6)
        self.wait(3.5)

        # relabel to the concrete problems (clear of the arrows)
        clq = Text("Clique", font_size=28, color=HARD).next_to(ar1, LEFT, buff=0.35)
        ind = Text("Independent\nSet", font_size=24, color=INDSET,
                   line_spacing=0.6).next_to(ar2, RIGHT, buff=0.35)
        self.play(FadeOut(glow), ReplacementTransform(a, clq),
                  ReplacementTransform(b, ind), run_time=1.0)
        note = Text("reduce the KNOWN-hard problem TO the new one",
                    font_size=24, color=GREY_B).to_edge(DOWN)
        self.play(ReplacementTransform(htxt, note), run_time=0.8)
        self.wait(6.5)


# =====================================================================
class S5_Complement(Scene):
    def construct(self):
        vobs, vgrp = build_vertices()
        edict, egrp = build_edges(G_EDGES, vobs)
        glabel = Text("G", font_size=40, color=WHITE).to_corner(UL)
        self.add(vgrp, egrp, glabel)
        self.wait(1.5)

        # mark the clique
        tri = Polygon(*[vobs[k][0].get_center() for k in CLIQUE_SET],
                      color=CLIQUE, fill_opacity=0.16, stroke_width=0, z_index=-1)
        cl_dots = VGroup(*[vobs[k][0] for k in CLIQUE_SET])
        cl_edges = VGroup(*[edict[_norm(e)] for e in
                            [("A", "B"), ("A", "F"), ("B", "F")]])
        self.play(FadeIn(tri), cl_dots.animate.set_color(CLIQUE),
                  cl_edges.animate.set_color(CLIQUE), run_time=1.0)
        self.wait(3.5)

        # title G -> complement
        gbar = MathTex(r"\bar{G}", font_size=48).to_corner(UL)
        legend = Text("flip every edge", font_size=26,
                      color=GREY_B).to_edge(UP)
        self.play(Transform(glabel, gbar), FadeIn(legend), run_time=1.0)
        self.wait(2.5)

        # present edges vanish
        self.play(LaggedStart(*[FadeOut(e) for e in egrp], lag_ratio=0.06),
                  run_time=1.5)
        self.wait(5.0)

        # absent edges appear (the complement)
        _, cgrp = build_edges(GBAR_EDGES, vobs)
        self.play(LaggedStart(*[Create(e) for e in cgrp], lag_ratio=0.06),
                  run_time=2.0)
        self.wait(7.0)

        # the magic: the clique is now an independent set
        self.play(FadeOut(tri), FadeOut(legend), run_time=0.5)
        self.play(cl_dots.animate.set_color(INDSET), run_time=1.0)
        ind_l = Text("the clique is now an independent set",
                     font_size=28, color=INDSET).to_edge(DOWN)
        self.play(Indicate(cl_dots, color=INDSET, scale_factor=1.25),
                  FadeIn(ind_l), run_time=1.3)
        self.wait(11.0)


# =====================================================================
class S6_TriangleFlip(Scene):
    def construct(self):
        # an enlarged, isolated triangle of the three clique vertices
        P = {"A": 2.1 * UP, "B": 1.3 * DOWN + 2.5 * RIGHT,
             "F": 1.3 * DOWN + 2.5 * LEFT}
        cen = sum(P.values()) / 3
        dots = {k: Dot(P[k], radius=0.16, color=CLIQUE, z_index=2) for k in P}
        labels = {k: Text(k, font_size=28, z_index=3).move_to(
            P[k] + 0.42 * normalize(P[k] - cen)) for k in P}
        e_AB = Line(P["A"], P["B"], color=EDGE, stroke_width=6, buff=0.18)
        e_AF = Line(P["A"], P["F"], color=EDGE, stroke_width=6, buff=0.18)
        e_BF = Line(P["B"], P["F"], color=EDGE, stroke_width=6, buff=0.18)
        edges = [e_AB, e_AF, e_BF]
        fill = Polygon(P["A"], P["B"], P["F"], color=CLIQUE, fill_opacity=0.16,
                       stroke_width=0, z_index=-1)

        self.play(FadeIn(fill),
                  *[Create(e) for e in edges],
                  *[FadeIn(d) for d in dots.values()],
                  *[FadeIn(l) for l in labels.values()], run_time=1.5)
        cap1 = Text("a clique: every pair connected", font_size=30,
                    color=EDGE).to_edge(UP)
        self.play(Write(cap1), run_time=1.0)
        self.wait(4.5)

        # flip every edge, one at a time: solid blue -> dashed (absent)
        cap2 = Text("flip every edge", font_size=30, color=REDUCE).to_edge(UP)
        self.play(ReplacementTransform(cap1, cap2), run_time=0.6)
        for e in edges:
            dashed = DashedLine(e.get_start(), e.get_end(), color=GREY_D,
                                stroke_width=3, buff=0.18, dash_length=0.12)
            self.play(Transform(e, dashed), run_time=0.6)
        self.play(VGroup(*dots.values()).animate.set_color(INDSET),
                  fill.animate.set_color(INDSET).set_opacity(0.10),
                  run_time=1.0)
        self.wait(2.5)
        cap3 = Text("every pair DISconnected = independent set",
                    font_size=28, color=INDSET).to_edge(UP)
        self.play(ReplacementTransform(cap2, cap3), run_time=0.8)
        self.wait(5.0)

        # the exact equivalence
        iff = MathTex(r"k\text{-clique in } G", r"\iff",
                      r"k\text{-ind. set in } \bar{G}",
                      font_size=38).to_edge(DOWN)
        iff[0].set_color(CLIQUE)
        iff[2].set_color(INDSET)
        self.play(Write(iff), run_time=1.6)
        self.play(Circumscribe(iff, color=WHITE), run_time=1.2)
        self.wait(6.0)


# =====================================================================
class S7_Synthesis(Scene):
    def construct(self):
        # Clique  <=p=  Independent Set
        clq = Text("Clique", font_size=36, color=HARD).move_to(3.6 * LEFT + 2.3 * UP)
        ind = Text("Independent Set", font_size=36,
                   color=INDSET).move_to(3.1 * RIGHT + 2.3 * UP)
        arrow = Arrow(clq.get_right(), ind.get_left(), buff=0.3, color=REDUCE)
        lep = MathTex(r"\leq_p", font_size=34, color=REDUCE).next_to(arrow, UP, buff=0.08)
        self.play(Write(clq), run_time=0.6)
        self.play(GrowArrow(arrow), Write(lep), run_time=0.8)
        self.play(Write(ind), run_time=0.6)
        sub = Text("(build the complement)", font_size=22,
                   color=GREY_B).next_to(arrow, DOWN, buff=0.15)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(3.0)

        # the two-step recipe
        c1 = VGroup(MathTex(r"\checkmark", color=INDSET, font_size=36),
                    Text("in NP   (it has a witness)", font_size=28)
                    ).arrange(RIGHT, buff=0.3)
        c2 = VGroup(MathTex(r"\checkmark", color=INDSET, font_size=36),
                    Text("a known NP-complete problem reduces to it",
                         font_size=28)).arrange(RIGHT, buff=0.3)
        checklist = VGroup(c1, c2).arrange(DOWN, buff=0.45,
                                           aligned_edge=LEFT).move_to(0.2 * DOWN)
        self.play(FadeIn(c1, shift=0.3 * RIGHT), run_time=0.8)
        self.wait(3.0)
        self.play(FadeIn(c2, shift=0.3 * RIGHT), run_time=0.8)
        self.wait(3.5)

        stamp = Text("NP-COMPLETE", font_size=46, color=HARD,
                     weight=BOLD).move_to(2.5 * DOWN)
        badge = SurroundingRectangle(stamp, color=HARD, buff=0.25)
        self.play(Write(stamp), run_time=1.0)
        self.play(Create(badge), run_time=0.6)
        self.play(Circumscribe(badge, color=HARD), run_time=1.2)
        self.wait(5.0)

        # the meta-lesson: never prove hardness from scratch
        self.play(FadeOut(VGroup(clq, ind, arrow, lep, sub, checklist)),
                  VGroup(stamp, badge).animate.to_edge(UP), run_time=0.9)

        gG = mini_graph(4.0 * LEFT + 0.5 * DOWN, 0.55, G_EDGES, CLIQUE)
        gGb = mini_graph(4.0 * RIGHT + 0.5 * DOWN, 0.55, GBAR_EDGES, INDSET)
        lblG = Text("G", font_size=30, color=CLIQUE).next_to(gG, UP, buff=0.2)
        lblGb = MathTex(r"\bar{G}", font_size=34, color=INDSET).next_to(gGb, UP, buff=0.2)
        arr2 = Arrow(gG.get_right(), gGb.get_left(), buff=0.4, color=REDUCE)
        self.play(FadeIn(gG), FadeIn(lblG), run_time=1.0)
        self.play(GrowArrow(arr2), run_time=0.6)
        self.play(FadeIn(gGb), FadeIn(lblGb), run_time=1.0)
        self.wait(2.5)
        final = Text("one problem, wearing a photographic negative",
                     font_size=28, color=GREY_B).to_edge(DOWN)
        self.play(FadeIn(final), run_time=1.0)
        self.wait(7.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.0)
