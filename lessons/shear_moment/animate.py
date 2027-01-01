"""Lesson 5: shear force and bending moment diagrams.
python3 lessons/shear_moment/animate.py            -> output/shear_moment.mp4
python3 lessons/shear_moment/animate.py still 60   -> one picture at 60 s"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../engine"))
from diagram import *
S = Cues("shear_moment"); WOOD = 0xFFD9A25F
def defl(x, a=1/3):
    """shape of a simply supported stick pushed at a (length 1, biggest sag about 1)"""
    b = 1-a; f = lambda x, a, b: b*x*(1-b*b-x*x); return (f(x, a, b) if x <= a else f(1-x, b, a))/.0935/1.2
def curve(cv, pts, c, w, a): P = skia.Path(); P.moveTo(*pts[0]); [P.lineTo(*q) for q in pts[1:]]; cv.drawPath(P, stroke(c, w, a))
def block(cv, x, y, a): box(cv, x-60, y, 120, 130, PANEL, a, 12, MUTE)
def hand(cv, x, y, a): box(cv, x-34, y-150, 68, 120, YEL, a, 26); arrow(cv, (x, y-70), (x, y), YEL, 1, a, 34, 52)
def hook(cv, t):
    a = 1-ease(t, S("k1")-.45, .4)
    if a <= 0: return
    x0, L = 400, 1120; up_ = ease(t, S("h3"), .7); y = 560-250*up_; sn = S("h2", .28); xa = x0+L/3; bend = 105*ease(t, .2, sn-.3)+10*math.sin(t*30)*win(t, sn-.8, sn, .3); g = ease(t, sn, .18); sm = 1-.35*up_
    block(cv, x0, y+14, a); block(cv, x0+L, y+14, a)
    if t < sn: curve(cv, [(x0-50+(L+100)*i/80, y+bend*defl(min(1, max(0, (-50+(L+100)*i/80)/L)))) for i in range(81)], WOOD, 26, a); hand(cv, xa, y+bend*defl(1/3)-14, a)
    else:
        d = (105+75*g)*sm; line(cv, (x0-50, y-d*50*3/L), (xa-12, y+d), WOOD, 26, a); line(cv, (xa+12, y+d), (x0+L+50, y-d*50*1.5/L), WOOD, 26, a); hand(cv, xa, y+d-14, a*(1-up_)); s = win(t, sn-.02, sn+.55, .15)
        for i in range(7): r = math.radians(200+i*23); line(cv, (xa+50*math.cos(r), y+d+50*math.sin(r)), (xa+120*math.cos(r), y+d+120*math.sin(r)), YEL, 9, a*s)
    q = a*ease(t, S("h1", .6))*(1-ease(t, S("h2"), .2)); text(cv, "Where does it break?", 960, 200, 84, INK, q, "Bold", "c")
    for x, s in ((xa, "here?"), (x0+L/2, "middle?")): text(cv, s, x+(-50 if x == xa else 60), y+210, 54, YEL, q*ease(t, S("h1", .8)), "Bold", "c"); arrow(cv, (x, y+160), (x, y+118), YEL, 1, q*ease(t, S("h1", .8)), 9, 28)
    b = a*win(t, S("h2"), S("h3")); text(cv, "Not the middle: right under the push", 960, 200, 70, YEL, b, "Bold", "c")
    b = a*ease(t, S("h3", .05)); X = lambda m: x0+L*m/3
    if b > 0:
        C = Case(3, [(1, 1)]); xp = 3*ease(t, S("h3", .1), 2.2); 
        for base, pts, sc, c, s in ((690, C.v, 95, GREEN, "shear force"), (985, C.m, 235, YEL, "bending moment")):
            line(cv, (x0, base), (x0+L, base), MUTE, 4, b); area(cv, pts, X, base, sc, 0, min(xp, 3), c, .2*b); outline(cv, pts, X, base, sc, xp, c, b); text(cv, s, x0-40, base-8, 40, c, b, "Bold", "r")
        line(cv, (xa, y+150), (xa, 985), INK, 4, b*ease(t, S("h3", .45)), [12, 14]); text(cv, "No calculus", 960, 110, 70, INK, b*ease(t, S("h3", .85)), "Bold", "c")
def slice_(cv, t):
    a = win(t, S("k1")-.1, S("a1")-.1)
    if a <= 0: return
    heading(cv, "What's inside the beam?", a); y = 440; h = 110; c0 = 900; cut = ease(t, S("k1", .35), .4); sh = math.sin((t-S("k2"))*3.2)*46*win(t, S("k2"), S("k3"), .5); fo = (.5-.5*math.cos((t-S("k3"))*3))*11*win(t, S("k3"), S("k4"), .5); gp = 16*cut+20*win(t, S("k2"), S("k4"), .4)
    z = 1-ease(t, S("k4")-.1, .5); b = a*z
    if b > 0:
        for s, xe in ((-1, 420), (1, 1500)):
            cv.save(); cv.translate(0, -s*sh); cv.rotate(-s*fo, c0, y-h/2); x1, x2 = (xe, c0-gp) if s < 0 else (c0+gp, xe); box(cv, x1, y-h/2, x2-x1, h, GREY, b, 8)
            e = x2 if s < 0 else x1; line(cv, (e, y-h/2+4), (e, y+h/2-4), YEL, 8, b*cut); cv.restore()
        line(cv, (c0, y-170), (c0, y+170), YEL, 6, b*win(t, S("k1", .3), S("k2"), .3), [16, 14])
        q = b*win(t, S("k2"), S("k3")); arrow(cv, (c0-90, y+190), (c0-90, y+90), GREEN, 1, q, 13, 38); arrow(cv, (c0+90, y-190), (c0+90, y-90), GREEN, 1, q, 13, 38)
        note(cv, t, [(S("k1", .55), S("k2")-.1, "Something inside holds the two pieces together", INK), (S("k2"), S("k3")-.1, "Shear force: stops the pieces sliding", GREEN), (S("k3"), S("k4")-.1, "Bending moment: stops the beam folding", YEL)], 860, 62)
    b = a*(1-z)
    if b > 0:
        X = lambda m: 460+m*1000/6; C = Case(6, [(9, 2)]); beam(cv, 460, 6, 1000/6, 270, b); xp = 6*ease(t, S("k4", .1), 2.6)
        for base, pts, sc, c, s in ((560, C.v, 15, GREEN, "shear force"), (920, C.m, 15, YEL, "bending moment")): line(cv, (X(0), base), (X(6), base), MUTE, 4, b); outline(cv, pts, X, base, sc, xp, c, b); text(cv, s, X(0)-40, base+4, 42, c, b, "Bold", "r")
        line(cv, (X(xp), 200), (X(xp), 940), INK, 4, b, [12, 12])
YB, YV, YM = 262, 582, 905
def strips(cv, t, a, C, k, x0, head, tl, sl, vs, ms, kv, km, areas, kms, peak=None, unit=True, load=1, reac=("", "")):
    """beam, shear and moment stacked; kv/km = time -> position for each drawing; areas = (start, x0, x1, label, label x, dy); kms = (time, x, label, al)"""
    X = lambda m: x0+m*k; heading(cv, head, a); beam(cv, x0, C.L, k, YB, a); support(cv, X(0), YB, a); support(cv, X(C.L), YB, a, True)
    for w, p, q in C.U: spread(cv, X(p), X(q), YB, f"{w} kN/m", a, ease(t, tl, .8), 62)
    for i, (p, x) in enumerate(C.P): down(cv, X(x), YB, f"{p} kN", a, 100, g=ease(t, tl+.5*i))
    up(cv, X(0), YB, reac[0], a, g=ease(t, reac[2]), L=72, side="l"); up(cv, X(C.L), YB, reac[1], a, g=ease(t, reac[2]), L=72)
    xv, xm = prog(t, kv), prog(t, km); av = a*ease(t, kv[0][0]-.5); am = a*ease(t, km[0][0]-.5); axis(cv, X, C.L, YV, "Shear", av, GREEN, "kN"); axis(cv, X, C.L, YM, "Moment", am, YEL, "kN·m")
    for ts, p, q, s, lx, ly, c in areas: g = ease(t, ts, .5); area(cv, C.v, X, YV, vs, p, p+(q-p)*g, c, .33*a); text(cv, s, X(lx), YV+ly, 40, INK, a*g, "Bold", "c")
    if t >= kv[0][0]: outline(cv, C.v, X, YV, vs, xv, GREEN, a)
    if t >= km[0][0]: area(cv, C.m, X, YM, ms, 0, xm, YEL, .16*a); outline(cv, C.m, X, YM, ms, xm, YEL, a)
    for tt, x, y, s, al, c in kms: text(cv, s, X(x), y, 42, c, a*ease(t, tt), "Bold", al)
    for K, on in ((kv, kv[0][0]-.2 < t < kv[-1][0]+.3), (km, km[0][0]-.2 < t < km[-1][0]+.3)):
        if on: x = X(prog(t, K)); line(cv, (x, YB+25), (x, YM if K is km else YV+110), YEL, 4, a*.8, [10, 12])
    if peak: ts, x = peak; g = a*ease(t, ts); line(cv, (X(x), YV), (X(x), YM-ms*C.M(x)), INK, 5, g, [12, 12]); dot(cv, (X(x), YV), 15, YEL, g); cv.drawCircle(X(x), YM-ms*C.M(x), 20+3*math.sin(t*5), stroke(INK, 6, g))
NB = lambda cv, t, L: note(cv, t, L, 1015, 50)
C1, C2, C3, C4 = Case(6, [(9, 2)]), Case(6, U=[(4, 0, 6)]), Case(8, U=[(6, 0, 4)]), Case(8, [(10, 2), (6, 6)])
def ex1(cv, t):
    a = win(t, S("a1")-.1, S("b1")-.1)
    if a <= 0: return
    k, x0 = 180, 440; X = lambda m: x0+m*k; vs, ms = 14, 12.5
    dim(cv, X(0), X(2), YB+112, "2 m", a*ease(t, S("a1", .3)), size=34); dim(cv, X(2), X(6), YB+112, "4 m", a*ease(t, S("a1", .3)), size=34)
    kv = [(S("a2", .8), 0), (S("a3", .02), .02), (S("a3", .5), 2), (S("a4"), 2.02), (S("a4", .35), 6)]; km = [(S("a6", .4), 0), (S("a6", .97), 2), (S("a7", .4), 2), (S("a7", .97), 6)]
    strips(cv, t, a, C1, k, x0, "Example 1: one load", S("a1", .15), 0, vs, ms, kv, km, [(S("a6"), 0, 2, "6 × 2 = 12", 1, -24, GREEN), (S("a7", .1), 2, 6, "3 × 4 = 12", 4, 88, MUTE)],
        [(S("a2", .9), 0, YV-96, "6", "r", GREEN), (S("a3", .9), 6.1, YV+54, "−3", "l", GREEN), (S("a6", .9), 2.15, YM-150, "12 kN·m", "l", YEL)], (S("a9", .2), 2), reac=("6 kN", "3 kN", S("a1", .8)))
    NB(cv, t, [(S("a2"), S("a3")-.1, "Shear: follow the arrows, left to right", GREEN), (S("a3", .55), S("a4")-.1, "6 − 9 = −3", INK), (S("a4", .3), S("a5")-.1, "−3 + 3 = 0  ✓", GREEN), (S("a5"), S("a6")-.1, "Moment = area under the shear so far", YEL), (S("a6"), S("a7")-.1, "0 + 12 = 12", INK), (S("a7"), S("a8")-.1, "12 − 12 = 0  ✓", INK), (S("a8"), S("a9")-.1, "Biggest moment: 12 kN·m, under the load", YEL), (S("a9"), 1e9, "Peak moment = where the shear crosses zero", YEL)])
def ex2(cv, t):
    a = win(t, S("b1")-.1, S("c1")-.1)
    if a <= 0: return
    k, x0 = 180, 440; X = lambda m: x0+m*k; vs, ms = 7.6, 8.6; dim(cv, X(0), X(6), YB+112, "6 m", a*ease(t, S("b1", .4)), size=34)
    kv = [(S("b2", .1), 0), (S("b2", .35), .02), (S("b2", .97), 5.97), (S("b3", .3), 5.99), (S("b3", .6), 6)]; km = [(S("b5"), 0), (S("b5", .95), 6)]
    strips(cv, t, a, C2, k, x0, "Example 2: a spread load", S("b1", .1), 0, vs, ms, kv, km, [(S("b4", .5), 0, 3, "18", .8, -18, GREEN), (S("b5", .55), 3, 6, "−18", 5.2, 46, MUTE)],
        [(S("b2", .15), -.08, YV-80, "12", "r", GREEN), (S("b2", .95), 6.1, YV+98, "−12", "l", GREEN), (S("b4", .05), 3.1, YV-22, "3 m", "l", YEL), (S("b5", .5), 3.3, YM-176, "18 kN·m", "l", YEL)], (S("b4", .12), 3) if t > S("b5", .5) else None, reac=("12 kN", "12 kN", S("b1", .8)))
    dot(cv, (X(3), YV), 15, YEL, a*ease(t, S("b4", .08)))
    NB(cv, t, [(S("b2", .5), S("b3")-.1, "Spread load: the shear slopes down 4 kN every metre", GREEN), (S("b3"), S("b4")-.1, "−12 + 12 = 0  ✓", GREEN), (S("b4", .4), S("b5")-.1, "Triangle:  ½ × 3 × 12 = 18", INK), (S("b5"), 1e9, "Big shear: climbs fast.  Zero shear: flat.", YEL)])
def ex3(cv, t):
    a = win(t, S("c1")-.1, S("p1")-.1)
    if a <= 0: return
    k, x0 = 135, 440; X = lambda m: x0+m*k; vs, ms = 5.1, 5.7; dim(cv, X(0), X(4), YB+112, "4 m", a*ease(t, S("c1", .3)), size=34); dim(cv, X(4), X(8), YB+112, "4 m", a*ease(t, S("c1", .5)), size=34)
    kv = [(S("c3"), 0), (S("c3", .2), .02), (S("c3", .8), 3), (S("c4"), 3.05), (S("c4", .3), 8)]; km = [(S("c4", .35), 0), (S("c4", .9), 3), (S("c5"), 3.02), (S("c5", .85), 8)]
    strips(cv, t, a, C3, k, x0, "Example 3", S("c1", .1), 0, vs, ms, kv, km, [(S("c4", .1), 0, 3, "27", .8, -18, GREEN), (S("c5", .1), 3, 4, "−3", 3.6, 72, MUTE), (S("c5", .4), 4, 8, "−24", 6, 72, MUTE)],
        [(S("c3", .1), -.1, YV-80, "18", "r", GREEN), (S("c4", .25), 8.15, YV+45, "−6", "l", GREEN), (S("c3", .85), 3.12, YV-20, "3 m", "l", YEL), (S("c4", .8), 3.3, YM-174, "27 kN·m", "l", YEL)], (S("c3", .85), 3) if t > S("c4", .8) else None, reac=("18 kN", "6 kN", S("c1", .8)))
    for m, f, s in ((4, .3, "middle of the beam"), (2, .7, "middle of the load")): q = a*win(t, S("c2", f), S("c3")+.2); arrow(cv, (X(m), 700), (X(m), 470), RED, 1, q, 11, 36); text(cv, "✗ "+s, X(m)+(0 if m == 2 else 40), 760 if m == 2 else 830, 46, RED, q, "Bold", "c")
    dot(cv, (X(3), YV), 15, YEL, a*ease(t, S("c3", .85)))
    NB(cv, t, [(S("c2", .05), S("c2", .3), "Where's the peak?", YEL), (S("c3", .45), S("c4")-.1, "18 ÷ 6 = 3 m", INK), (S("c4"), S("c5")-.1, "Triangle:  ½ × 3 × 18 = 27", INK), (S("c5"), 1e9, "27 − 3 − 24 = 0  ✓", GREEN)])
def practice(cv, t):
    a = win(t, S("p1")-.1, S("q1")-.1)
    if a <= 0: return
    k, x0 = 135, 440; X = lambda m: x0+m*k; r = S("p3"); vs, ms = 9.2, 8.2
    for p, q, s, f in ((0, 2, "2 m", .25), (2, 6, "4 m", .5), (6, 8, "2 m", .5)): dim(cv, X(p), X(q), YB+112, s, a*ease(t, S("p1", f)), size=34)
    kv = [(S("p3", .45), 0), (S("p3", .55), 1.9), (S("p3", .72), 2.02), (S("p3", .85), 5.98), (S("p3", .97), 8)]; km = [(S("p4", .35), 0), (S("p4", .62), 2), (S("p5"), 2.02), (S("p5", .5), 6), (S("p5", .9), 8)]
    strips(cv, t, a, C4, k, x0, "Your turn", S("p1", .15), 0, vs, ms, kv, km, [(S("p4", .3), 0, 2, "18", 1, -28, GREEN), (S("p5", .2), 2, 6, "−4", 4, 58, MUTE), (S("p5", .5), 6, 8, "−14", 7, 46, MUTE)],
        [(S("p3", .5), -.1, YV-74, "9", "r", GREEN), (S("p3", .8), 2.12, YV+54, "−1", "l", GREEN), (S("p3", .95), 8.15, YV+70, "−7", "l", GREEN), (S("p4", .6), 2.2, YM-155, "18 kN·m", "l", YEL)], (S("p4", .1), 2) if t > S("p4", .6) else None, reac=("9 kN" if t > r else "?", "7 kN" if t > r else "?", S("p1", .6)))
    dot(cv, (X(2), YV), 15, YEL, a*ease(t, S("p4", .1)))
    q = a*win(t, S("p2"), r-.1)
    for i, (s, f) in enumerate((("1.  Supports", .0), ("2.  Shear", .25), ("3.  Areas", .4))): text(cv, s, 760, 600+i*90, 66, INK, q*ease(t, S("p2", f)), "Bold")
    text(cv, "Pause and try it", 960, 940, 70, YEL, q*ease(t, S("p2", .7)), "Bold", "c")
    e = S.end("p2"); left = r-t
    if e < t < r: cv.drawArc(skia.Rect.MakeXYWH(1640, 50, 150, 150), -90, 360*left/(r-e), False, stroke(YEL, 14, a)); text(cv, str(max(1, math.ceil(left))), 1715, 148, 66, INK, a, "Bold", "c")
    NB(cv, t, [(S("p4", .35), S("p5")-.1, "9 × 2 = 18 kN·m, at 2 m", YEL), (S("p5"), 1e9, "18 − 4 − 14 = 0  ✓", GREEN)])
def recap(cv, t):
    a = win(t, S("q1")-.1, S("q2")-.1)
    if a > 0:
        heading(cv, "Recap", a)
        for i, (ts, h, s, c) in enumerate(((S("q1", .1), "Shear:  follow the arrows", "Left to right, and end at zero", GREEN), (S("q1", .42), "Moment:  add up the areas", "Below the line takes away", YEL), (S("q1", .68), "Peak:  shear crosses zero", "That's where the beam bends the hardest", INK))):
            u = a*ease(t, ts); y = 190+i*270; box(cv, 140, y, 1640, 240, PANEL, u); text(cv, h, 560, y+110, 58, c, u, "Bold"); text(cv, s, 560, y+175, 42, MUTE, u, "SemiBold"); X = lambda m: 200+m*48; b = y+(125 if i != 1 else 190); pts, sc = (C1.m, 9) if i == 1 else (C1.v, 12); g = 6*ease(t, ts+.2, 1)
            line(cv, (X(0), b), (X(6), b), MUTE, 4, u); area(cv, pts, X, b, sc, 0, g, c, .2*u); outline(cv, pts, X, b, sc, g, c, u, 7)
            if i == 2: dot(cv, (X(2), b), 14, YEL, u)
    a = ease(t, S("q2")-.1, .4)
    if a > 0:
        end = ease(t, S("q3"), .5); b = a*(1-end); heading(cv, "Next: stress in the beam", b); heading(cv, "Thanks for watching", a*end)
        if b > 0:
            box(cv, 560, 330, 200, 420, GREY, b, 6); g = ease(t, S("q2", .45), .8); line(cv, (1000, 330), (1000, 750), MUTE, 5, b)
            for i in range(9): y = 330+i*52.5; l = (i-4)*55*g; line(cv, (1000, y), (1000+l, y), RED if l < 0 else BLUE, 16, b)
            line(cv, (1000-220*g, 330), (1000+220*g, 750), INK, 6, b); text(cv, "squashed", 960, 300, 46, RED, b*g, "Bold", "r"); text(cv, "stretched", 1040, 810, 46, BLUE, b*g, "Bold"); text(cv, "slice", 660, 810, 46, MUTE, b, "Bold", "c")
        c = a*end; box(cv, 140, 270, 1000, 562, PANEL, c, 24, DIM); text(cv, "Coming next", 640, 510, 44, MUTE, c, "Bold", "c"); text(cv, "Bending stress", 640, 590, 60, INK, c, "Bold", "c"); cv.drawCircle(1500, 480, 150, fill(PANEL, c)); text(cv, "Subscribe", 1500, 494, 44, MUTE, c, "Bold", "c")
        text(cv, "Did you get 18?", 1500, 730, 44, INK, c, "Bold", "c"); text(cv, "Tell me in the comments", 1500, 790, 40, YEL, c, "SemiBold", "c")
def draw(cv, t):
    for s in (hook, slice_, ex1, ex2, ex3, practice, recap): s(cv, t)
    u = t/S.total; cv.drawRect(skia.Rect.MakeXYWH(0, H-8, W*u, 8), fill(YEL, .85))
if __name__ == "__main__": main("shear_moment", draw, S.total)
