"""Lesson 6: centroids of composite shapes.
python3 lessons/centroids/animate.py            -> output/centroids.mp4
python3 lessons/centroids/animate.py still 60   -> one picture at 60 s"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../engine"))
from section import *
S = Cues("centroids")
def hook(cv, t):
    a = 1-ease(t, S("k1")-.45, .4)
    if a <= 0: return
    T = Tilt(930, 640, 58); c = (3, 4); t2 = S("h2"); tries = [(.2, (1, 7)), (1/3+.13, (1, 1)), (2/3+.1, (6, 1))]; t0 = .5; D = t2-t0
    i = min(2, max(0, int((t-t0)/D*3))); pin = [(1, 7), (1, 1), (6, 1)][i]; u = ((t-t0)/D*3) % 1 if t0 < t < t2 else (0 if t <= t0 else 1)
    if t < t2: th = 1.0*ease(u, .3, .5); drop = 3*ease(u, .55, .4); f = 1-ease(u, .8, .18); g = 1
    else: th = 0; drop = 0; f = ease(t, t2+.1, .4); g = 0; pin = c
    fa = a if t < t2 else a*ease(t, S("h2", .5), .4); T.finger(cv, pin, fa); T.card(cv, LSH, pin, c, th, a*f, drop)
    if t < t2: q = T.at(*pin); cv.drawCircle(*q, 16, fill(RED, a*(1-ease(u, .3, .1)))); text(cv, "✗", 1560, 560, 190, RED, a*win(u, .5, 1, .1), "Bold", "c")
    q = T.at(*c); p = a*ease(t, S("h2", .55)); cent(cv, q, 30+4*math.sin(t*6), p)
    text(cv, "One finger. Where?", 960, 150, 84, INK, a*win(t, .2, t2), "Bold", "c"); text(cv, "The balance point is in the air", 960, 150, 76, YEL, a*win(t, t2+.2, S("h3")), "Bold", "c")
    b = a*ease(t, S("h3")); text(cv, "The centroid", 960, 150, 92, YEL, b, "Bold", "c"); text(cv, "any shape, 3 steps", 960, 225, 50, INK, b*ease(t, S("h3", .5)), "Bold", "c")
def why(cv, t):
    a = win(t, S("k1")-.1, S("k4")-.1)
    if a <= 0: return
    b = a*(1-ease(t, S("k3")-.1, .4)); y = 640; k = ease(t, S("k2", .1), .8); L = 560; cx = 960; w1, w2 = 90, 90+80*k; h2 = 110+80*k; px = cx-L/2+(L)*(.5-.22*k); rock = .05*math.sin((t-S("k2"))*6)*win(t, S("k2"), S("k2")+1.6, .5)
    if b > 0:
        heading(cv, "Why is it out there?", b); cv.save(); cv.rotate(math.degrees(rock), px, y); box(cv, cx-L/2-110, y-14, L+220, 28, GREY, b, 10); box(cv, cx-L/2-w2/2, y-14-h2, w2, h2, VIO, b, 10); box(cv, cx+L/2-45, y-124, 90, 110, ORG, b, 10); cv.restore()
        P = skia.Path(); P.moveTo(px, y+16); P.lineTo(px-60, y+130); P.lineTo(px+60, y+130); P.close(); cv.drawPath(P, fill(YEL, b)); note(cv, t, [(S("k1", .55), S("k2")-.1, "Equal weights: balance in the middle", INK), (S("k2", .1), S("k3")-.1, "Heavier side pulls the balance point over", YEL)], 920, 60)
    b = a*ease(t, S("k3"), .4)
    if b > 0:
        V = View(660, 800, 50); g = ease(t, S("k3", .35), .9); V.rect(cv, (0, 0, 2, 12), VIO, b, .7); V.rect(cv, (2, 0, 8, 2), ORG, b, .7); m, n, c = V(1, 6), V(6, 1), V(3, 4); line(cv, m, n, INK, 4, b*g, [12, 12]); dot(cv, m, 13, VIO, b); dot(cv, n, 13, ORG, b)
        mid = ((m[0]+n[0])/2, (m[1]+n[1])/2); p = (mid[0]+(c[0]-mid[0])*ease(t, S("k3", .6), .9), mid[1]+(c[1]-mid[1])*ease(t, S("k3", .6), .9)); cent(cv, p, 26, b*g); text(cv, "24", V(-.5, 6)[0], V(0, 6)[1]+18, 60, VIO, b, "Bold", "r"); text(cv, "16", V(6, 0)[0], V(0, 0)[1]+70, 60, ORG, b, "Bold", "c"); note(cv, t, [(S("k3", .4), 1e9, "The bigger piece pulls it closer", YEL)], 970, 60)
def steps(cv, t):
    a = win(t, S("k4")-.1, S("a1")-.1)
    if a <= 0: return
    heading(cv, "3 steps", a)
    for i, (f, h, s) in enumerate(((.03, "1.  Split it into rectangles", "simple shapes you already know"), (.3, "2.  Area and centre of each", "measured from one corner"), (.6, "3.  Multiply, add, divide", "area × distance, added up, ÷ total area"))):
        u = a*ease(t, S("k4", f)); y = 190+i*270; box(cv, 140, y, 1640, 240, PANEL, u); text(cv, h, 560, y+110, 62, YEL, u, "Bold"); text(cv, s, 560, y+178, 42, MUTE, u); V = View(270, y+215, 16); g = 12*ease(t, S("k4", f)+.3, .5)
        V.rect(cv, (0, 0, 2, 12), VIO, u, .7, 4); V.rect(cv, (2+(.8 if i == 0 else 0), 0, 8, 2), ORG, u, .7, 4)
        if i == 1: dot(cv, V(1, 6), 9, INK, u); dot(cv, V(6, 1), 9, INK, u)
        if i == 2: cent(cv, V(3, 4), 14, u)
def axes(cv, V, a, L=13, M=13): arrow(cv, V(0, 0), V(L, 0), MUTE, 1, a, 5, 22); arrow(cv, V(0, 0), V(0, M), MUTE, 1, a, 5, 22); dot(cv, V(0, 0), 10, MUTE, a)
COL = [("piece", 0), ("area", 210), ("across", 430), ("up", 640)]
def ex1(cv, t):
    a = win(t, S("a1")-.1, S("b1")-.1)
    if a <= 0: return
    heading(cv, "Example 1: the L", a); V = View(270, 868, 54); cut = ease(t, S("a1", .78), .4); ax = a*ease(t, S("a3", .25))
    V.poly(cv, LSH, CARD, a*(1-cut)); V.rect(cv, (0, 0, 2, 12), VIO, a*cut, .6); V.rect(cv, (2, 0, 8, 2), ORG, a*cut, .6)
    d = a*ease(t, S("a1", .2)); V.dimx(cv, 0, 10, 0, "10 cm", d, 44); V.dimy(cv, 0, 12, 0, "12", d, -46); V.dimx(cv, 0, 2, 12, "2", d, -24); V.dimy(cv, 0, 2, 10, "2", d, 34)
    axes(cv, V, ax, 11.6, 13.2)
    g1, g2 = a*ease(t, S("a3", .55)), a*ease(t, S("a4", .4)); m, n = V(1, 6), V(6, 1); dot(cv, m, 14, INK, g1); dot(cv, n, 14, INK, g2); text(cv, "(1, 6)", m[0]+75, m[1]+14, 44, VIO, g1*(1-ease(t, S("a6", .5))), "Bold"); text(cv, "(6, 1)", n[0]+20, n[1]-76, 44, ORG, g2, "Bold", "c")
    table(cv, t, 1130, 200, COL, [(VIO, [(S("a2"), "tall"), (S("a2", .4), "24"), (S("a3", .7), "1"), (S("a3", .9), "6")]), (ORG, [(S("a2", .6), "foot"), (S("a2", .9), "16"), (S("a4", .7), "6"), (S("a4", .9), "1")]), (INK, [(S("a6", .1), "total"), (S("a6", .3), "40"), (1e9, ""), (1e9, "")])], a)
    lines(cv, t, 1040, 580, [(S("a5", .5), "across:  24×1 + 16×6 = 120", INK), (S("a6", .5), "120 ÷ 40 = 3 cm", YEL), (S("a7", .2), "up:  24×6 + 16×1 = 160", INK), (S("a7", .8), "160 ÷ 40 = 4 cm", YEL)], a, 50, 84)
    c = V(3, 4); gx, gy = a*ease(t, S("a6", .6)), a*ease(t, S("a7", .85)); line(cv, (c[0], V(0, 0)[1]), (c[0], V(0, 12)[1]), YEL, 5, gx*(1-.6*ease(t, S("a8"))), [14, 12]); line(cv, V(0, 4), V(10, 4), YEL, 5, gy*(1-.6*ease(t, S("a8"))), [14, 12]); cent(cv, c, 26+4*math.sin(t*5), gy); text(cv, "(3, 4)", c[0]+42, c[1]-32, 52, YEL, gy, "Bold")
    note(cv, t, [(S("a8", .5), 1e9, "Off the cardboard: you can't balance it", YEL)], 1035, 50)
def ex2(cv, t):
    a = win(t, S("b1")-.1, S("c1")-.1)
    if a <= 0: return
    heading(cv, "Example 2: a T", a); V = View(230, 950, 45); cut = ease(t, S("b2", .1), .4)
    V.poly(cv, [(4, 0), (8, 0), (8, 12), (12, 12), (12, 16), (0, 16), (0, 12), (4, 12)], GREY, a*(1-cut), .8); V.rect(cv, (0, 12, 12, 4), VIO, a*cut, .6); V.rect(cv, (4, 0, 4, 12), ORG, a*cut, .6)
    line(cv, V(6, -.7), V(6, 16.9), YEL, 5, a*ease(t, S("b1", .45)), [18, 12]); d = a*ease(t, S("b2", .3)); V.dimx(cv, 0, 12, 16, "", 0); V.dimy(cv, 12, 16, 12, "4", d, 36); V.dimy(cv, 0, 12, 8, "12", d, 56); text(cv, "12", *(lambda p: (p[0], p[1]-20))(V(3, 16)), 38, INK, d, "Bold", "c"); text(cv, "4", *(lambda p: (p[0], p[1]+44))(V(5, 0)), 38, INK, d, "Bold", "c")
    g1, g2 = a*ease(t, S("b2", .75)), a*ease(t, S("b3", .7)); dot(cv, V(6, 14), 14, INK, g1); dot(cv, V(6, 6), 14, INK, g2); text(cv, "14 up", V(6.6, 14)[0], V(0, 14)[1]+16, 46, INK, g1, "Bold"); text(cv, "6", V(6.5, 6)[0], V(0, 6)[1]+16, 46, INK, g2, "Bold")
    lines(cv, t, 1040, 260, [(S("b1", .2), "Left and right match", INK), (S("b1", .55), "so it's on the centre line  ✓", YEL)], a, 52, 74)
    table(cv, t, 1160, 470, [("piece", 0), ("area", 240), ("up", 480)], [(VIO, [(S("b2", .15), "top"), (S("b2", .5), "48"), (S("b2", .85), "14")]), (ORG, [(S("b3"), "stem"), (S("b3", .4), "48"), (S("b3", .8), "6")])], a)
    lines(cv, t, 1040, 790, [(S("b4", .1), "Equal areas: halfway", INK), (S("b4", .65), "(14 + 6) ÷ 2 = 10 cm up", YEL)], a, 52, 80); g = a*ease(t, S("b4", .6)); c = V(6, 10); cent(cv, c, 28+3*math.sin(t*5), g); text(cv, "10", V(8.4, 10)[0]+80, c[1]+16, 52, YEL, g, "Bold"); line(cv, (c[0]+40, c[1]), (V(8.4, 10)[0]+60, c[1]), YEL, 5, g, [12, 10])
def ex3(cv, t):
    a = win(t, S("c1")-.1, S("p1")-.1)
    if a <= 0: return
    heading(cv, "Example 3: a hole", a); V = View(170, 830, 66); pre = win(t, S("c2"), S("c3")); g3 = ease(t, S("c3", .1)); op = ease(t, S("c1", .7))
    V.rect(cv, (0, 0, 12, 8), VIO, a, .5); h = (7, 1, 4, 6); b = a*op*(1-pre*.95); p = V(7, 7); cv.drawRect(skia.Rect.MakeXYWH(*p, 4*66, 6*66), fill(BG, b)); V.rect(cv, h, mix(VIO, RED, g3), b, .0+.22*g3, 6, [16, 12] if g3 > .5 else None)
    d = a*ease(t, S("c1", .35)); V.dimx(cv, 0, 12, 0, "12 cm", d, 40); V.dimy(cv, 0, 8, 0, "8", d, -32); d = a*ease(t, S("c3", .25)); V.dimx(cv, 7, 11, 8, "4", d, -24); V.dimy(cv, 1, 7, 12, "6", d, 32)
    g1, g2 = a*ease(t, S("c2", .7)), a*ease(t, S("c3", .75)); dot(cv, V(6, 4), 14, INK, g1); dot(cv, V(9, 4), 14, RED, g2); text(cv, "6", V(6, 4)[0], V(6, 4)[1]-30, 48, INK, g1, "Bold", "c"); text(cv, "9", V(9, 4)[0], V(9, 4)[1]-30, 48, RED, g2, "Bold", "c")
    table(cv, t, 1210, 230, [("piece", 0), ("area", 240), ("across", 480)], [(VIO, [(S("c2"), "full plate"), (S("c2", .5), "96"), (S("c2", .85), "6")]), (RED, [(S("c3", .05), "hole"), (S("c3", .55), "−24"), (S("c3", .85), "9")]), (INK, [(S("c4", .6), "left"), (S("c4", .75), "72"), (1e9, "")])], a)
    lines(cv, t, 1115, 640, [(S("c4", .1), "96×6 − 24×9 = 360", INK), (S("c4", .8), "360 ÷ 72 = 5 cm across", YEL)], a, 54, 86); g = a*ease(t, S("c4", .85)); q = ease(t, S("c4", .88), .9); cent(cv, V(6-q, 4), 28+3*math.sin(t*5), g); text(cv, "5", V(5, 4)[0], V(5, 4)[1]-44, 52, YEL, a*q, "Bold", "c"); note(cv, t, [(S("c5", .1), 1e9, "It moves away from the hole  ✓", GREEN)], 1030, 54)
def practice(cv, t):
    a = win(t, S("p1")-.1, S("q1")-.1)
    if a <= 0: return
    heading(cv, "Your turn", a); V = View(230, 850, 68); r = S("p3"); sp = ease(t, r, .4); st = [(0, 0), (10, 0), (10, 4), (4, 4), (4, 9), (0, 9)]
    V.poly(cv, st, GREY, a*ease(t, S("p1", .1))*(1-sp), .8); V.rect(cv, (0, 0, 10, 4), VIO, a*sp, .6); V.rect(cv, (0, 4, 4, 5), ORG, a*sp, .6); d = a*ease(t, S("p1", .2)); e = a*ease(t, S("p1", .5)); V.dimx(cv, 0, 10, 0, "10 cm", d, 44); V.dimy(cv, 0, 4, 10, "4", d, 36); V.dimx(cv, 0, 4, 9, "4", e, -24); V.dimy(cv, 4, 9, 4, "5", e, 36)
    q = a*win(t, S("p2"), r-.1); lines(cv, t, 1120, 400, [(S("p2"), "1.  Split it", INK), (S("p2", .2), "2.  Areas and centres", INK), (S("p2", .45), "3.  Multiply, add, divide", INK), (S("p2", .75), "Pause and try it", YEL)], q, 62, 100); seconds(cv, t, S.end("p2"), r, a)
    dot(cv, V(5, 2), 14, INK, a*ease(t, S("p3", .5))); dot(cv, V(2, 6.5), 14, INK, a*ease(t, S("p3", .85)))
    table(cv, t, 1160, 210, COL, [(VIO, [(r, "bottom"), (S("p3", .15), "40"), (S("p3", .45), "5"), (S("p3", .55), "2")]), (ORG, [(r, "top"), (S("p3", .25), "20"), (S("p3", .75), "2"), (S("p3", .92), "6.5")])], a*ease(t, r))
    lines(cv, t, 1060, 520, [(S("p4", .1), "across:  200 + 40 = 240", INK), (S("p4", .75), "240 ÷ 60 = 4", YEL), (S("p5", .1), "up:  80 + 130 = 210", INK), (S("p5", .75), "210 ÷ 60 = 3.5", YEL)], a, 54, 84); cent(cv, V(4, 3.5), 28+3*math.sin(t*5), a*ease(t, S("p5", .8))); text(cv, "(4, 3.5)", V(4, 0)[0]+46, V(0, 3.5)[1]+64, 50, YEL, a*ease(t, S("p5", .8)), "Bold")
    w = a*ease(t, S("p6", .05)); m = V(3.5, 4.25); text(cv, "✗", m[0]-28, m[1]-16, 60, RED, w, "Bold", "c"); note(cv, t, [(S("p6", .05), 1e9, "Got 3.5 across? You forgot to use the areas", RED)], 1020, 52)
def recap(cv, t):
    a = win(t, S("q1")-.1, S("q2")-.1)
    if a > 0:
        heading(cv, "Recap", a); V = View(200, 850, 54); V.rect(cv, (0, 0, 2, 12), VIO, a, .6); V.rect(cv, (2+.8*win(t, S("q1", .15), S("q1", .3), .3), 0, 8, 2), ORG, a, .6); g = a*ease(t, S("q1", .3)); dot(cv, V(1, 6), 13, INK, g); dot(cv, V(6, 1), 13, INK, g); cent(cv, V(3, 4), 28+3*math.sin(t*5), a*ease(t, S("q1", .55)))
        lines(cv, t, 930, 330, [(S("q1", .15), "1.  Split the shape", INK), (S("q1", .3), "2.  Area and centre of each", INK), (S("q1", .5), "3.  Multiply, add, divide by the total", YEL), (S("q1", .85), "Hole?  Subtract it", RED)], a, 54, 130)
    a = ease(t, S("q2")-.1, .4)
    if a > 0:
        end = ease(t, S("q3"), .5); b = a*(1-end); heading(cv, "Next: why shape matters", b); heading(cv, "Thanks for watching", a*end)
        if b > 0:
            g = ease(t, S("q2", .6), .7)*(.8+.2*math.sin(t*4))
            for x, h, sg, lab in ((230, 16, 130, "flat"), (1090, 90, 6, "on its edge")):
                P = skia.Path(); N = 40; top = [(x+600*i/N, 480+sg*g*math.sin(math.pi*i/N)) for i in range(N+1)]; P.addPoly([skia.Point(*p) for p in top]+[skia.Point(p[0], p[1]+h) for p in top[::-1]], True); cv.drawPath(P, fill(CARD, b)); [box(cv, xx-40, 480+h, 80, 150, PANEL, b, 8, MUTE) for xx in (x+40, x+560)]; arrow(cv, (x+300, 330+sg*g), (x+300, 470+sg*g), GREEN, 1, b, 13, 40); text(cv, lab, x+300, 800, 60, INK, b, "Bold", "c")
        outro(cv, t, 0, "Moment of inertia", "Did you get 4 across?", a*end)
def draw(cv, t):
    for s in (hook, why, steps, ex1, ex2, ex3, practice, recap): s(cv, t)
    bar(cv, t, S.total)
if __name__ == "__main__": main("centroids", draw, S.total)
