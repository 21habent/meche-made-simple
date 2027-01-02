"""Lesson 8: bending stress.
python3 lessons/bending_stress/animate.py            -> output/bending_stress.mp4
python3 lessons/bending_stress/animate.py still 60   -> one picture at 60 s"""
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../engine"))
from section import *
S = Cues("bending_stress"); CON = 0xFF9AA5AD; CRK = [(0, 1), (-.10, .82), (.06, .66), (-.05, .5), (.08, .36), (0, .24)]
def concrete(cv, x, y, L, h, sag, a, crack=0):
    bent(cv, x, y, L, h, sag, CON, a); R = random.Random(4)
    for i in range(90): u, v = R.uniform(.02, .98), R.uniform(.08, .92); dot(cv, (x+L*u, y+h*v+sag*math.sin(math.pi*u)), R.uniform(3, 7), R.choice((0xFF7D8890, 0xFFB7C0C6)), a)
    if crack > 0:
        n = len(CRK)-1; k = crack*n; P = [(x+L/2+d*h, y+h*v+sag) for d, v in CRK]
        for i in range(n):
            g = min(1, max(0, k-i))
            if g > 0: p, q = P[i], P[i+1]; line(cv, p, (p[0]+(q[0]-p[0])*g, p[1]+(q[1]-p[1])*g), BG, 16-2.4*i, a)
def hook(cv, t):
    a = 1-ease(t, S("k1")-.45, .4)
    if a <= 0: return
    x, y, L, h = 300, 430, 1320, 190; c = ease(t, S("h2"), .8); sg = 16*ease(t, .3, 2)+12*c+2*math.sin(t*25)*win(t, S("h1", .5), S("h2"), .5); blocks(cv, x, y+h, L, a, 120, 190); concrete(cv, x, y, L, h, sg, a, c); g = ease(t, .2, .5); arrow(cv, (960, y+sg-200), (960, y+sg-12), GREEN, g, a, 26, 66)
    text(cv, "Where will it crack?", 960, 150, 88, INK, a*win(t, .2, S("h2")), "Bold", "c"); text(cv, "At the bottom", 960, 150, 88, YEL, a*win(t, S("h2"), S("h3")), "Bold", "c"); text(cv, "Bending stress", 960, 150, 92, YEL, a*ease(t, S("h3")), "Bold", "c")
    b = a*ease(t, S("h2", .4)); arrow(cv, (900, y+h+sg+60), (690, y+h+sg+60), BLUE, 1, b, 18, 50); arrow(cv, (1020, y+h+sg+60), (1230, y+h+sg+60), BLUE, 1, b, 18, 50); text(cv, "stretched", 960, y+h+sg+150, 60, BLUE, b, "Bold", "c")
def stress(cv, x, y1, y2, yn, s1, s2, a, g=1, lab=("", ""), n=9):
    """stress picture: squash (red, top) and stretch (blue, bottom) as arrows; s1, s2 in pixels"""
    if a <= .004: return
    line(cv, (x, y1), (x, y2), MUTE, 5, a)
    for i in range(n):
        y = y1+(y2-y1)*i/(n-1); u = (yn-y)/(yn-y1)*s1 if y < yn else (y-yn)/(y2-yn)*s2
        if u*g > 14: c, d = (RED, -1) if y < yn else (BLUE, 1); arrow(cv, (x, y), (x+d*u*g, y), c, 1, a, 10, 26)
    line(cv, (x-s1*g, y1), (x+s2*g, y2), INK, 5, a); text(cv, lab[0], x+26, y1+22, 50, RED, a*ease(g, .8, .2), "Bold"); text(cv, lab[1], x-26, y2+6, 50, BLUE, a*ease(g, .8, .2), "Bold", "r")
def why(cv, t):
    a = win(t, S("k1")-.1, S("k3")-.1)
    if a <= 0: return
    heading(cv, "Inside a sagging beam", a); x, y, L, h = 130, 380, 980, 260; g = ease(t, S("k1", .05), .9); sg = 80*g; n = 9; blocks(cv, x, y+h, L, a, 100, 150)
    for i in range(n): u = (i-4)/4; bent(cv, x, y, L, h, sg, mix(GREY, RED if u < 0 else BLUE, abs(u)*g), a, i/n, (i+1)/n+.004)
    arrow(cv, (x+L/2, y+sg-160), (x+L/2, y+sg-12), GREEN, 1, a*g, 16, 46); m = y+h/2; P = skia.Path(); P.addPoly([skia.Point(x+L*i/40, m+sg*math.sin(math.pi*i/40)) for i in range(41)], False); cv.drawPath(P, stroke(YEL, 7, a*ease(t, S("k1", .5)), [18, 12]))
    text(cv, "squashed", x+40, y-30, 50, RED, a*ease(t, S("k1", .22)), "Bold"); text(cv, "stretched", x+L/2, y+h+sg+66, 50, BLUE, a*ease(t, S("k1", .38)), "Bold", "c"); text(cv, "neutral axis", x+L/2, m+sg-22, 50, BG, a*ease(t, S("k1", .8)), "Bold", "c")
    b = a*ease(t, S("k2")); yy = y+60; line(cv, (1260, yy+h/2+20), (1820, yy+h/2+20), YEL, 5, b, [18, 12]); stress(cv, 1540, yy-60, yy+h+100, yy+h/2+20, 230, 230, b, ease(t, S("k2", .25), 1)); text(cv, "0", 1845, yy+h/2+38, 56, YEL, b, "Bold"); text(cv, "biggest", 1570, yy-50, 46, RED, a*ease(t, S("k2", .8)), "Bold"); text(cv, "biggest", 1510, yy+h+112, 46, BLUE, a*ease(t, S("k2", .9)), "Bold", "r")
    note(cv, t, [(S("k2", .05), S("k2", .5), "No stress on the neutral axis", YEL), (S("k2", .5), 1e9, "Biggest stress: the top or bottom edge", INK)], 980, 56)
def formula(cv, t):
    a = win(t, S("k3")-.1, S("a1")-.1)
    if a <= 0: return
    heading(cv, "The bending stress formula", a); z = a*ease(t, S("k3", .2)); text(cv, "σ  =", 690, 395, 170, INK, z, "Bold"); frac(cv, "M y", "I", 1200, 340, 170, YEL, z); text(cv, "stress", 700, 480, 44, MUTE, z, "Bold")
    for i, (f, s, d, w, c) in enumerate(((.02, "M", "bending moment", "from the moment diagram", GREEN), (.24, "y", "distance", "from the centroid to the edge", YEL), (.44, "I", "second moment of area", "from the shape", VIO))): u = a*ease(t, S("k4", f)); x = 130+i*570; box(cv, x, 620, 530, 320, PANEL, u); text(cv, s, x+40, 740, 110, c, u, "Bold"); text(cv, d, x+40, 825, 38, INK, u, "Bold"); text(cv, w, x+40, 885, 32, MUTE, u)
def work(cv, t, a, L, x=1090, y=250, size=52, dy=92): lines(cv, t, x, y, L, a, size, dy)
def ex1(cv, t):
    a = win(t, S("a1")-.1, S("b1")-.1)
    if a <= 0: return
    heading(cv, "Example 1: wooden beam", a); V = View(250, 880, 3.1); V.rect(cv, (0, 0, 90, 200), CARD, a, .75); d = a*ease(t, S("a1", .3)); V.dimx(cv, 0, 90, 0, "90 mm", d, 40); V.dimy(cv, 0, 200, 0, "200", d, -36); line(cv, V(-8, 100), V(178, 100), YEL, 5, a*ease(t, S("a4", .1)), [18, 12]); V.dimy(cv, 100, 200, 90, "100", a*ease(t, S("a4", .6)), 30, 42, YEL)
    stress(cv, 800, V(0, 200)[1], V(0, 0)[1], V(0, 100)[1], 170, 170, a*ease(t, S("a5", .55)), ease(t, S("a5", .55), .9), ("20", "20"))
    work(cv, t, a, [(S("a1", .75), "M = 12 kN·m", INK), (S("a2", .8), "   = 12 000 000 N·mm", GREEN), (S("a3", .1), "I = 90 × 200³ ÷ 12", INK), (S("a3", .7), "   = 60 000 000 mm⁴", VIO), (S("a4", .6), "y = 100 mm", YEL), (S("a5", .05), "σ = 12M × 100 ÷ 60M", INK), (S("a5", .5), "σ = 20 MPa", YEL)], size=54)
    note(cv, t, [(S("a2", .05), S("a3")-.1, "Units first: newtons and millimetres", RED), (S("a5", .05), S("a5", .5), "(12M means 12 million)", MUTE), (S("a5", .5), 1e9, "1 MPa = 1 newton on every square millimetre", MUTE)], 1010, 46)
def ex2(cv, t):
    a = win(t, S("b1")-.1, S("c1")-.1)
    if a <= 0: return
    heading(cv, "Example 2: the same beam, flat", a); r = ease(t, S("b1", .1), .8); k = 2.6; cx, cy = 440, 520; cv.save(); cv.rotate(90*r, cx, cy); V = View(cx-45*k, cy+100*k, k); V.rect(cv, (0, 0, 90, 200), CARD, a, .75); cv.restore(); V = View(cx-100*k, cy+45*k, k); d = a*ease(t, S("b1", .6)); V.dimx(cv, 0, 200, 0, "200 mm", d, 40); V.dimy(cv, 0, 90, 0, "90", d, -36); line(cv, V(-8, 45), V(208, 45), YEL, 5, d, [18, 12]); V.dimy(cv, 45, 90, 200, "45", a*ease(t, S("b2", .7)), 30, 42, YEL)
    work(cv, t, a, [(S("b2", .05), "I = 200 × 90³ ÷ 12", INK), (S("b2", .35), "   = 12 150 000 mm⁴", VIO), (S("b2", .7), "y = 45 mm", YEL), (S("b3", .05), "σ = 12M × 45 ÷ 12.15M", INK), (S("b3", .3), "σ = 44 MPa", YEL)], y=300, size=54)
    for i, (lab, v, c, tt) in enumerate((("upright", 20, GREEN, S("b3", .5)), ("flat", 44.4, RED, S("b3", .65)))): g = a*ease(t, tt); y = 800+i*95; text(cv, lab, 430, y+42, 48, INK, g, "Bold", "r"); box(cv, 460, y, 1000*v/44.4*ease(t, tt, .8)+1, 58, c, g, 10); text(cv, f"{v:.0f} MPa", 480+1000*v/44.4, y+44, 50, c, g, "Bold")
def ex3(cv, t):
    a = win(t, S("c1")-.1, S("p1")-.1)
    if a <= 0: return
    heading(cv, "Example 3: the T from last time", a); V = View(270, 890, 8.4); V.rect(cv, (0, 60, 60, 20), VIO, a, .6); V.rect(cv, (20, 0, 20, 60), ORG, a, .6); g = a*ease(t, S("c2", .1)); line(cv, V(-5, 50), V(94, 50), YEL, 5, g, [18, 12]); cent(cv, V(30, 50), 24, g); V.dimy(cv, 0, 50, 20, "50 mm", a*ease(t, S("c2", .3)), -40, 44, YEL); V.dimy(cv, 50, 80, 0, "30", a*ease(t, S("c2", .8)), -36, 44, YEL); V.dimx(cv, 0, 60, 80, "60 mm", a*ease(t, S("c1", .2)), -24)
    u = ease(t, S("c3", .35), 1); stress(cv, 960, V(0, 80)[1], V(0, 0)[1], V(0, 50)[1], 105, 175, a*ease(t, S("c3", .35)), u, ("30", "50"))
    work(cv, t, a, [(S("c1", .4), "I = 136 cm⁴", INK), (S("c1", .75), "   = 1 360 000 mm⁴", VIO), (S("c3", .05), "M = 1 360 000 N·mm", GREEN), (S("c3", .45), "bottom:  50 MPa stretch", BLUE), (S("c3", .8), "top:  30 MPa squash", RED)], x=1190, y=300, size=50); note(cv, t, [(S("c4"), 1e9, "Check both edges: the far edge gets more", YEL)], 1020, 56)
def practice(cv, t):
    a = win(t, S("p1")-.1, S("q1")-.1)
    if a <= 0: return
    heading(cv, "Your turn", a); r = S("p3"); x0, k, y = 190, 180, 330; X = lambda m: x0+m*k; beam(cv, x0, 4, k, y, a); support(cv, X(0), y, a); support(cv, X(4), y, a, True); down(cv, X(2), y, "6 kN", a, 110, g=ease(t, S("p1", .3))); d = a*ease(t, S("p1", .15)); dim(cv, X(0), X(2), y+100, "2 m", d); dim(cv, X(2), X(4), y+100, "2 m", d); u = a*ease(t, S("p3", .1)); up(cv, X(0), y, "3 kN", u, L=66); up(cv, X(4), y, "3 kN", u, L=66, side="l")
    V = View(370, 930, 3.2); V.rect(cv, (0, 0, 60, 100), CARD, a*ease(t, S("p1", .45)), .75); d = a*ease(t, S("p1", .5)); V.dimx(cv, 0, 60, 0, "60 mm", d, 34); V.dimy(cv, 0, 100, 0, "100", d, -36); h = a*ease(t, S("p5", .2)); line(cv, V(-6, 50), V(74, 50), YEL, 5, h, [18, 12]); V.dimy(cv, 50, 100, 60, "50", h, 40, 44, YEL)
    lines(cv, t, 1090, 330, [(S("p2"), "1.  Biggest moment", INK), (S("p2", .3), "2.  I of the shape", INK), (S("p2", .45), "3.  σ = M y ÷ I", INK), (S("p2", .75), "Pause and try it", YEL)], a*win(t, S("p2"), r-.1), 64, 110); seconds(cv, t, S.end("p2"), r, a)
    work(cv, t, a*ease(t, r), [(S("p3", .55), "M = 3 × 2 = 6 kN·m", INK), (S("p3", .8), "   = 6 000 000 N·mm", GREEN), (S("p4", .1), "I = 60 × 100³ ÷ 12", INK), (S("p4", .7), "   = 5 000 000 mm⁴", VIO), (S("p5", .05), "σ = 6M × 50 ÷ 5M", INK), (S("p5", .7), "σ = 60 MPa", YEL), (S("p6", .05), "Got 120? Use half the height", RED)], y=270, size=54, dy=96)
def recap(cv, t):
    a = win(t, S("q1")-.1, S("q2")-.1)
    if a > 0:
        heading(cv, "Recap", a); text(cv, "σ  =", 300, 560, 150, INK, a, "Bold"); frac(cv, "M y", "I", 740, 510, 150, YEL, a)
        lines(cv, t, 1030, 300, [(S("q1", .1), "M from the diagram", GREEN), (S("q1", .25), "y from the centroid", YEL), (S("q1", .4), "I from the shape", VIO), (S("q1", .55), "newtons and millimetres", INK), (S("q1", .85), "check both edges", RED)], a, 60, 120)
    a = ease(t, S("q2")-.1, .4)
    if a > 0:
        end = ease(t, S("q3"), .5); b = a*(1-end); heading(cv, "Steel where it stretches", b); heading(cv, "Thanks for watching", a*end)
        if b > 0:
            x, y, L, h = 300, 400, 1320, 220; blocks(cv, x, y+h, L, b, 120, 190); concrete(cv, x, y, L, h, 20, b); g = ease(t, S("q2", .5), .9); P = skia.Path(); m = 40; P.addPoly([skia.Point(x+30+(L-60)*g*i/m, y+h-36+20*math.sin(math.pi*(30+(L-60)*g*i/m)/L)) for i in range(m+1)], False); cv.drawPath(P, stroke(BLUE, 20, b)); arrow(cv, (960, 230), (960, 405), GREEN, 1, b, 26, 66); text(cv, "steel bar", 960, 780, 64, BLUE, b*ease(t, S("q2", .55)), "Bold", "c")
        box(cv, 140, 270, 1000, 562, PANEL, a*end, 24, DIM); text(cv, "What should be next?", 640, 540, 62, INK, a*end, "Bold", "c"); text(cv, "you choose", 640, 620, 48, MUTE, a*end, "Bold", "c"); cv.drawCircle(1500, 480, 150, fill(PANEL, a*end)); text(cv, "Subscribe", 1500, 494, 44, MUTE, a*end, "Bold", "c"); text(cv, "Did you get 60?", 1500, 730, 44, INK, a*end, "Bold", "c"); text(cv, "Tell me in the comments", 1500, 790, 40, YEL, a*end, "SemiBold", "c")
def draw(cv, t):
    for s in (hook, why, formula, ex1, ex2, ex3, practice, recap): s(cv, t)
    bar(cv, t, S.total)
if __name__ == "__main__": main("bending_stress", draw, S.total)
