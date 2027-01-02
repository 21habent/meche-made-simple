"""Lesson 7: area moment of inertia.
python3 lessons/inertia/animate.py            -> output/inertia.mp4
python3 lessons/inertia/animate.py still 60   -> one picture at 60 s"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../engine"))
from section import *
S = Cues("inertia"); RUL = 0xFFF2D27A
def ruler(cv, x, y, L, h, sag, a):
    bent(cv, x, y, L, h, sag, RUL, a)
    if h > 40:
        for i in range(1, 30): u = i/30; p = x+L*u; q = y+sag*math.sin(math.pi*u); line(cv, (p, q+6), (p, q+(40 if i % 5 == 0 else 22)), BG, 4, a*.7)
def hook(cv, t):
    a = 1-ease(t, S("k1")-.45, .4)
    if a <= 0: return
    push = lambda t0: ease(t, t0, .6)
    for x, h, f, lab, s0 in ((170, 11, 0, "flat", 150), (1030, 110, .55, "on its edge", 1.5)):
        b = a*ease(t, S("h1", f), .3) if f else a; t0 = S("h1", f+.13); sg = s0*push(t0)*(.9+.1*math.sin(t*4)); y = 480; L = 720; blocks(cv, x, y+h, L, b); ruler(cv, x, y, L, h, sg, b); arrow(cv, (x+L/2, y+sg-170), (x+L/2, y+sg-12), GREEN, 1, b*push(t0-.2), 16, 46); text(cv, lab, x+L/2, 850, 62, INK, b, "Bold", "c")
    text(cv, "Same push", 960, 150, 84, INK, a*win(t, .2, S("h2")), "Bold", "c"); g = a*win(t, S("h2"), S("h3")); text(cv, "Same ruler, same plastic", 960, 150, 76, INK, g, "Bold", "c"); k = ease(t, S("h2", .6), .9); text(cv, f"{max(1, round(100*k))}× stiffer", 1390, 960, 84, YEL, a*ease(t, S("h2", .55)), "Bold", "c")
    g = a*ease(t, S("h3")); text(cv, "Moment of inertia, I", 960, 150, 84, YEL, g, "Bold", "c"); text(cv, "(second moment of area)", 960, 225, 46, INK, g*ease(t, S("h3", .25)), "Bold", "c")
def why(cv, t):
    a = win(t, S("k1")-.1, S("k3")-.1)
    if a <= 0: return
    heading(cv, "Why turning it matters", a); g = ease(t, S("k1", .2), 1); sg = 110*g*(.93+.07*math.sin(t*3)); x, y, L, h = 360, 330, 1200, 230; blocks(cv, x, y+h, L, a); n = 9; q = ease(t, S("k2"), .6)
    for i in range(n):
        u = (i-(n-1)/2)/((n-1)/2); c = mix(GREY, RED if u < 0 else BLUE, abs(u)*g); bent(cv, x, y, L, h, sg, c, a*(1-q*.75*(abs(u) < .6)), i/n, (i+1)/n+.004)
    arrow(cv, (960, y+sg-170), (960, y+sg-12), GREEN, 1, a*g, 16, 46); m = y+h/2; P = skia.Path(); P.addPoly([skia.Point(x+L*i/40, m+sg*math.sin(math.pi*i/40)) for i in range(41)], False); cv.drawPath(P, stroke(YEL, 6, a*ease(t, S("k1", .7)), [18, 12]))
    text(cv, "squashed", 1090, y-22, 54, RED, a*ease(t, S("k1", .3)), "Bold"); text(cv, "stretched", 960, y+h+sg+74, 54, BLUE, a*ease(t, S("k1", .48)), "Bold", "c"); text(cv, "same length", x+L+30, m+18, 46, YEL, a*ease(t, S("k1", .7)), "Bold")
    note(cv, t, [(S("k2"), 1e9, "The outside does the work. The middle hardly helps.", YEL)], 940, 58)
def measure(cv, t):
    a = win(t, S("k3")-.1, S("k4")-.1)
    if a > 0:
        heading(cv, "I: distance counts squared", a); x, y, w, h = 300, 190, 260, 720; n = 12; sh = h/n; mid = y+h/2
        for i in range(n):
            d = abs(i+.5-n/2); g = ease(t, S("k3", .28)+.07*abs(d), .5); c = mix(DIM, VIO, (d/(n/2))**1.2); box(cv, x, y+i*sh+2, w, sh-4, c, a, 4); box(cv, 760, y+i*sh+6, 26*d*d*g+4, sh-12, c, a*g, 6)
        line(cv, (x-60, mid), (x+w+60, mid), YEL, 6, a, [18, 12]); text(cv, "middle line", x-80, mid-26, 1, YEL, 0); text(cv, "how much each strip adds to I", 760, 165, 40, MUTE, a*ease(t, S("k3", .3)), "Bold")
        g = a*ease(t, S("k3", .62)); text(cv, "2× further away", 1180, mid-20, 60, INK, g, "Bold"); text(cv, "= 4× the help", 1180, mid+60, 60, YEL, a*ease(t, S("k3", .82)), "Bold")
    a = win(t, S("k4")-.1, S("a1")-.1)
    if a > 0:
        heading(cv, "I of a rectangle", a); V = View(330, 880, 52); V.rect(cv, (0, 0, 6, 12), VIO, a, .6); line(cv, V(-.9, 6), V(6.9, 6), YEL, 5, a, [18, 12]); V.dimx(cv, 0, 6, 0, "b", a*ease(t, S("k4", .25)), 46, 64); V.dimy(cv, 0, 12, 0, "h", a*ease(t, S("k4", .4)), -50, 64); arrow(cv, V(3, 14.4), V(3, 12.15), GREEN, 1, a*ease(t, S("k4", .7)), 16, 46)
        text(cv, "I  =", 1030, 535, 130, INK, a*ease(t, S("k4", .15)), "Bold"); frac(cv, "b h³", "12", 1420, 490, 130, YEL, a*ease(t, S("k4", .22))); text(cv, "h lines up with the push", 1030, 790, 54, GREEN, a*ease(t, S("k4", .7)), "Bold")
def ex1(cv, t):
    a = win(t, S("a1")-.1, S("b1")-.1)
    if a <= 0: return
    heading(cv, "Example 1: one plank, two ways", a); b = a*ease(t, S("a3"), .4); V = View(330, 700, 38); V2 = View(1170, 700, 38); V.rect(cv, (0, 0, 4, 12), VIO, a, .6); V.dimx(cv, 0, 4, 0, "4 cm", a*ease(t, S("a1", .4)), 40); V.dimy(cv, 0, 12, 0, "12", a*ease(t, S("a1", .7)), -40); V2.rect(cv, (0, 0, 12, 4), ORG, b, .6); V2.dimx(cv, 0, 12, 0, "12 cm", b, 40); V2.dimy(cv, 0, 4, 0, "4", b, -40)
    for VV, x, y, aa in ((V, 2, 12.2, a), (V2, 6, 4.2, b)): arrow(cv, VV(x, y+2.0), VV(x, y), GREEN, 1, aa, 14, 42)
    text(cv, "4 × 12³ ÷ 12", 406, 880, 54, INK, a*ease(t, S("a2", .1)), "Bold", "c"); text(cv, "I = 576 cm⁴", 406, 960, 66, YEL, a*ease(t, S("a2", .55)), "Bold", "c"); text(cv, "12 × 4³ ÷ 12", 1398, 880, 54, INK, b*ease(t, S("a3", .4)), "Bold", "c"); text(cv, "I = 64 cm⁴", 1398, 960, 66, YEL, b*ease(t, S("a3", .85)), "Bold", "c")
    g = a*ease(t, S("a4", .35)); text(cv, "9×", 850, 440, 170, YEL, g, "Bold", "c"); text(cv, "stiffer standing up", 850, 520, 44, INK, g, "Bold", "c")
I_OUT = (0, 0, 12, 16)
def ex2(cv, t):
    a = win(t, S("b1")-.1, S("c1")-.1)
    if a <= 0: return
    heading(cv, "Example 2: an I beam", a); V = View(260, 920, 44); full = win(t, S("b2"), S("b3", .1)); cutg = ease(t, S("b3", .1))
    pts = [(0, 0), (12, 0), (12, 2), (7, 2), (7, 14), (12, 14), (12, 16), (0, 16), (0, 14), (5, 14), (5, 2), (0, 2)]; V.poly(cv, pts, GREY, a*(1-full*.0), .85); V.rect(cv, I_OUT, VIO, a*full, .55)
    for r in ((0, 2, 5, 12), (7, 2, 5, 12)): V.rect(cv, r, RED, a*cutg*(1-.75*ease(t, S("b4"))), .2, 6, [16, 12])
    d = a*ease(t, S("b1", .4)); V.dimx(cv, 0, 12, 0, "12 cm", d, 36); V.dimy(cv, 0, 16, 0, "16", d, -40); text(cv, "2", V(12.5, 15)[0], V(0, 15)[1]+14, 40, INK, d, "Bold"); text(cv, "2", V(6, 5)[0], V(0, 5)[1]+14, 40, BG, d*(1-full), "Bold", "c"); line(cv, V(-.5, 8), V(12.5, 8), YEL, 5, a*ease(t, S("b3", .7))*.9, [18, 12]); text(cv, "5", V(2.5, 9)[0], V(0, 9)[1], 44, RED, a*cutg, "Bold", "c"); text(cv, "5", V(9.5, 9)[0], V(0, 9)[1], 44, RED, a*cutg, "Bold", "c")
    lines(cv, t, 1000, 290, [(S("b2"), "full:  12 × 16³ ÷ 12 = 4096", VIO), (S("b3", .25), "empty:  10 × 12³ ÷ 12 = 1440", RED), (S("b4", .1), "I = 4096 − 1440", INK), (S("b4", .4), "I = 2656 cm⁴", YEL)], a, 54, 92)
    for i, (lab, f, c, s, tt) in enumerate((("metal used", 72/192, GREY, "38%", S("b5", .1)), ("stiffness kept", 2656/4096, YEL, "65%", S("b5", .5)))): g = a*ease(t, tt); y = 700+i*130; text(cv, lab, 1000, y, 42, INK, g, "Bold"); box(cv, 1000, y+18, 700, 44, PANEL, g, 10); box(cv, 1000, y+18, 700*f*ease(t, tt, .9)+1, 44, c, g, 10); text(cv, s, 1725, y+55, 48, c, g, "Bold")
def tee(cv, t, a, V, r1, r2, c): V.rect(cv, r1, VIO, a, .6); V.rect(cv, r2, ORG, a, .6)
TC = [("piece", 0), ("own I", 220), ("area × d²", 500)]
def ex3(cv, t):
    a = win(t, S("c1")-.1, S("p1")-.1)
    if a <= 0: return
    heading(cv, "Example 3: a T beam", a); V = View(250, 940, 44); tee(cv, t, a, V, (0, 12, 12, 4), (4, 0, 4, 12), 10); d = a*ease(t, S("c1", .5)); V.dimx(cv, 0, 12, 16, "12 cm", d, -24); V.dimy(cv, 12, 16, 0, "4", d, -34); V.dimy(cv, 0, 12, 4, "12", d, -34); text(cv, "4", V(6, 0)[0], V(0, 0)[1]+44, 38, INK, d, "Bold", "c")
    g = a*ease(t, S("c1", .7)); line(cv, V(-1, 10), V(13, 10), YEL, 5, g, [18, 12]); cent(cv, V(6, 10), 24, g); text(cv, "centroid", V(8.4, 10)[0], V(0, 10)[1]+52, 42, YEL, g, "Bold"); e = a*ease(t, S("c2", .2)); dot(cv, V(6, 14), 13, INK, e); dot(cv, V(6, 6), 13, INK, e); k = a*ease(t, S("c3", .1)); V.dimy(cv, 10, 14, 6, "4", k, 32, 46, YEL); V.dimy(cv, 6, 10, 6, "4", k, 32, 46, YEL)
    table(cv, t, 1120, 250, TC, [(VIO, [(S("c2"), "top"), (S("c2", .5), "64"), (S("c3", .6), "48 × 4² = 768")]), (ORG, [(S("c2", .1), "stem"), (S("c2", .8), "576"), (S("c3", .95), "48 × 4² = 768")])], a, 46, 92)
    lines(cv, t, 1030, 600, [(S("c4", .02), "64 + 576 + 768 + 768", INK), (S("c4", .25), "I = 2176 cm⁴", YEL)], a, 60, 96); u = a*ease(t, S("c4", .62)); box(cv, 1020, 760, 800, 190, PANEL, u); text(cv, "Parallel axis theorem", 1060, 830, 52, YEL, u, "Bold"); text(cv, "I = own I + area × d²", 1060, 905, 52, INK, u, "Bold")
def practice(cv, t):
    a = win(t, S("p1")-.1, S("q1")-.1)
    if a <= 0: return
    heading(cv, "Your turn", a); V = View(290, 890, 84); r = S("p3"); sp = ease(t, r, .4); V.poly(cv, [(2, 0), (4, 0), (4, 6), (6, 6), (6, 8), (0, 8), (0, 6), (2, 6)], GREY, a*ease(t, S("p1", .15))*(1-sp), .8); tee(cv, t, a*sp, V, (0, 6, 6, 2), (2, 0, 2, 6), 5)
    d = a*ease(t, S("p1", .3)); V.dimx(cv, 0, 6, 8, "6 cm", d, -24); V.dimy(cv, 6, 8, 0, "2", d, -36); V.dimy(cv, 0, 6, 2, "6", d, -36); V.dimx(cv, 2, 4, 0, "2", d, 34)
    q = a*win(t, S("p2"), r-.1); lines(cv, t, 1030, 400, [(S("p1", .75), "1.  Find the centroid", INK), (S("p2"), "2.  Own I of each piece", INK), (S("p2", .3), "3.  Add area × d²", INK), (S("p2", .75), "Pause and try it", YEL)], a*win(t, S("p1", .7), r-.1), 62, 100); seconds(cv, t, S.end("p2"), r, a)
    dot(cv, V(3, 7), 13, INK, a*ease(t, S("p3", .25))); dot(cv, V(3, 3), 13, INK, a*ease(t, S("p3", .3))); g = a*ease(t, S("p3", .55)); line(cv, V(-.6, 5), V(6.6, 5), YEL, 5, g, [18, 12]); cent(cv, V(3, 5), 26, g); k = a*ease(t, S("p3", .8)); V.dimy(cv, 5, 7, 3, "2", k, 36, 46, YEL); V.dimy(cv, 3, 5, 3, "2", k, 36, 46, YEL)
    table(cv, t, 1120, 250, TC, [(VIO, [(r, "top"), (S("p4", .25), "4"), (S("p4", .7), "12 × 2² = 48")]), (ORG, [(r, "stem"), (S("p4", .38), "36"), (S("p4", .9), "12 × 2² = 48")])], a*ease(t, r), 46, 92)
    lines(cv, t, 1030, 600, [(S("p5", .05), "4 + 36 + 48 + 48", INK), (S("p5", .6), "I = 136 cm⁴", YEL)], a, 62, 100); text(cv, "Got 40? You forgot the distance part", 1030, 830, 46, RED, a*ease(t, S("p6", .05)), "Bold")
def recap(cv, t):
    a = win(t, S("q1")-.1, S("q2")-.1)
    if a > 0:
        heading(cv, "Recap", a)
        for i, (f, h, s) in enumerate(((.08, "Far from the middle counts most", "distance counts squared"), (.38, "Rectangle:  b h³ ÷ 12", "h lines up with the push"), (.66, "Off the centroid?  Add area × d²", "the parallel axis theorem"))):
            u = a*ease(t, S("q1", f)); y = 190+i*270; box(cv, 140, y, 1640, 240, PANEL, u); text(cv, h, 560, y+110, 58, YEL, u, "Bold"); text(cv, s, 560, y+178, 42, MUTE, u)
            if i == 0: [box(cv, 260, y+30+j*23, 160, 19, mix(DIM, VIO, abs(j-3.5)/3.5), u, 3) for j in range(8)]
            if i == 1: V = View(290, y+215, 16); V.rect(cv, (0, 0, 6, 12), VIO, u, .6, 4); line(cv, V(-1.5, 6), V(7.5, 6), YEL, 4, u, [10, 8])
            if i == 2: V = View(260, y+215, 12); V.rect(cv, (0, 12, 12, 4), VIO, u, .6, 4); V.rect(cv, (4, 0, 4, 12), ORG, u, .6, 4); line(cv, V(-2, 10), V(14, 10), YEL, 4, u, [10, 8])
    a = ease(t, S("q2")-.1, .4)
    if a > 0:
        end = ease(t, S("q3"), .5); b = a*(1-end); heading(cv, "Next: stress inside the beam", b); heading(cv, "Thanks for watching", a*end); g = ease(t, S("q2", .3), .8)
        if b > 0:
            box(cv, 420, 320, 260, 480, GREY, b, 6); line(cv, (360, 560), (1500, 560), YEL, 5, b, [18, 12])
            for i in range(11): y = 332+i*45.6; l = (i-5)*62*g; arrow(cv, (1110, y), (1110+l, y), RED if l < 0 else BLUE, 1, b, 12, 30)
            line(cv, (1110, 320), (1110, 800), MUTE, 5, b); text(cv, "squashed", 1160, 372, 50, RED, b*g, "Bold"); text(cv, "stretched", 1060, 790, 50, BLUE, b*g, "Bold", "r")
        outro(cv, t, 0, "Bending stress", "Did you get 136?", a*end)
def draw(cv, t):
    for s in (hook, why, measure, ex1, ex2, ex3, practice, recap): s(cv, t)
    bar(cv, t, S.total)
if __name__ == "__main__": main("inertia", draw, S.total)
