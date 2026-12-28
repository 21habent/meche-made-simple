"""Lesson 1: how to solve a truss (method of joints).
python3 lessons/truss/animate.py            -> output/truss.mp4
python3 lessons/truss/animate.py still 60   -> one picture at 60 s"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../engine"))
from draw import *
S = Cues("truss")
J1 = dict(A=(0, 0), B=(4, 0), C=(8, 0), D=(4, 3)); M1 = ["AB", "BC", "AD", "CD", "BD"]
J2 = dict(A=(0, 0), B=(4, 0), C=(8, 0), D=(12, 0), E=(4, 3), F=(8, 3)); M2 = ["AB", "BC", "CD", "AE", "EF", "DF", "BE", "CF", "CE"]
def tc(v): return DIM if v == 0 else BLUE if v > 0 else RED
def lab(v): return "0" if v == 0 else f"{abs(v)} T" if v > 0 else f"{abs(v)} C"
def truss(cv, t, J, M, sup, ox, oy, k, a=1, solved={}, focus=None, names=True, size=30, w=12, pulse=None):
    """solved: {bar: (time, value)}; focus: joint to ring; (ox,oy) = pixel position of joint A"""
    P = {j: (ox+x*k, oy-y*k) for j, (x, y) in J.items()}
    if a <= .004: return P
    for i, j in enumerate(sup):           # pin on the left, roller on the right
        x, y = P[j]; s = k*.0+24
        T = skia.Path(); T.moveTo(x, y); T.lineTo(x-s, y+s*1.5); T.lineTo(x+s, y+s*1.5); T.close(); cv.drawPath(T, stroke(MUTE, 5, a))
        yy = y+s*1.5+4
        if i: dot(cv, (x-13, yy+8), 7, MUTE, a); dot(cv, (x+13, yy+8), 7, MUTE, a); yy += 19
        line(cv, (x-s*1.5, yy), (x+s*1.5, yy), MUTE, 5, a)
    for m in M:
        p, q = P[m[0]], P[m[1]]; tt, v = solved.get(m, (1e9, 0)); g = ease(t, tt, .4); c = mix(GREY, tc(v), g)
        if pulse and pulse(m) > 0: c = mix(c, YEL, pulse(m))
        line(cv, p, q, c, w, a, [2, 26] if (v == 0 and g > .5) else None)
    for m in M:
        tt, v = solved.get(m, (1e9, 0)); g = ease(t, tt, .4); p, q = P[m[0]], P[m[1]]
        c = GREY if v == 0 else tc(v); pill(cv, lab(v), (p[0]+q[0])/2, (p[1]+q[1])/2, size, c, a*g)
    for j, p in P.items():
        dot(cv, p, 15, INK, a); dot(cv, p, 8, BG, a)
        if names:
            up = J[j][1] > 0; left = p[0] <= ox+4.1*k
            if j in sup: dx, dy = (-54 if j == sup[0] else 54), -14
            elif up: dx, dy = (-46 if left else 46), -24
            else: dx, dy = -42, 54
            text(cv, j, p[0]+dx, p[1]+dy, 38, YEL, a, "Bold", "c")
    if focus:
        j, f = focus
        cv.drawCircle(*P[j], 34+3*math.sin(t*5), stroke(YEL, 6, a*f))
    return P
def load(cv, P, j, s, a, up_from=True, L=100):
    x, y = P[j]
    if up_from: arrow(cv, (x, y-L-20), (x, y-20), GREEN, a, a, 11, 34); text(cv, s, x+22, y-L+6, 34, GREEN, a, "Bold")
    else: arrow(cv, (x, y+20), (x, y+L+20), GREEN, a, a, 11, 34); text(cv, s, x+24, y+L+14, 34, GREEN, a, "Bold")
def react(cv, P, j, s, a, L=80):
    x, y = P[j]; y += 66; arrow(cv, (x, y+L), (x, y), GREEN, a, a, 10, 30); text(cv, s, x+(22 if j != "A" else -22), y+L-8, 32, GREEN, a, "Bold", "l" if j != "A" else "r")
def dims(cv, P, a, w, h, x0, x1, top, k):
    y = P["A"][1]+150
    line(cv, (P[x0][0], y), (P[x1][0], y), MUTE, 3, a); [line(cv, (P[q][0], y-12), (P[q][0], y+12), MUTE, 3, a) for q in (x0, x1)]
    text(cv, w, (P[x0][0]+P[x1][0])/2, y+42, 32, MUTE, a, "SemiBold", "c")
def heading(cv, s, a, step=None): text(cv, s, 90, 120, 54, INK, a, "Bold")
def eqs(cv, t, L, t1, y=215, x=90):
    """L: (time, text, size, colour, weight, extra gap)"""
    out = 1-ease(t, t1-.35, .35)
    for (tt, s, z, c, w, g) in L:
        y += g; a = ease(t, tt, .35)*out; text(cv, s, x+18*(1-ease(t, tt, .35)), y, z, c, a, w); y += z*1.45
N = lambda tt, s, c=INK, g=0: (tt, s, 40, c, "SemiBold", g)
B = lambda tt, s, c=YEL, g=0: (tt, s, 44, c, "Bold", g)
R = lambda tt, s, c=INK, g=0: (tt, s, 46, c, "Bold", g)
Q = lambda tt, s, g=0: (tt, s, 32, MUTE, "Regular", g)
FC, FR = (1360, 800), 165
def fbd(cv, t, name, L, t0, t1, c0=FC):
    """L: (dx, dy (y up), label, time shown, time solved or None, value, colour) ; arrows flip if value<0"""
    a = win(t, t0, t1); 
    if a <= .004: return
    box(cv, 890, 610, 960, 420, PANEL, a); text(cv, "Joint "+name, 920, 660, 34, YEL, a, "Bold")
    for dx, dy, s, ts, tv, v, c in L:
        n = math.hypot(dx, dy); ux, uy = dx/n, -dy/n; g = ease(t, ts, .5); near = (c0[0]+ux*26, c0[1]+uy*26); far = (c0[0]+ux*FR, c0[1]+uy*FR)
        k = ease(t, tv, .5) if tv else 0; cc = mix(c or GREY, c or tc(v), k)
        inward = v < 0
        if inward: arrow(cv, near, far, GREY, g, a*(1-k)*(g > 0)); arrow(cv, far, near, c or RED, 1, a*k*g)
        else: arrow(cv, near, far, cc, g, a)
        s1 = s if not tv else s; lx, ly = c0[0]+ux*(FR+22), c0[1]+uy*(FR+22)
        al = "l" if ux > .3 else "r" if ux < -.3 or s == "CF" else "l"
        if abs(ux) <= .3: lx += -24 if s == 'CF' else 24; ly = c0[1]+uy*(FR-12)
        txt = s if k < .5 or c else f"{s} = {abs(v)} {'T' if v > 0 else 'C'}" if v else f"{s} = 0"
        text(cv, txt, lx, ly+13, 36, cc if not inward else mix(GREY, c or RED, k), a*g, "Bold", al)
    dot(cv, c0, 26, INK, a); text(cv, name, c0[0], c0[1]+13, 34, BG, a, "Bold", "c")
def key(cv, a):
    y = 1030; line(cv, (95, y), (145, y), BLUE, 10, a); text(cv, "T = tension", 162, y+10, 28, MUTE, a); line(cv, (350, y), (400, y), RED, 10, a); text(cv, "C = compression", 417, y+10, 28, MUTE, a)

# ---------------------------------------------------------------- scenes
def hook(cv, t):
    a = win(t, -1, S("t1")-.1); t2 = S("h2")
    s = ease(t, t2-.2, .8); k = 125-15*s; ox, oy = 460+0*s, 780-150*s
    def pulse(m):
        i = ["AB", "AD", "BD", "CD", "BC"].index(m); u = (t-S("h1", .72))/.38; return max(0, 1-abs(u-i)*.9) if t < t2 else 0
    P = truss(cv, t, J1, M1, "AC", ox+ (960-460-4*k), oy, k, a, names=False, w=16, pulse=pulse)
    if P: load(cv, P, "D", "24 kN", a*ease(t, .5), L=130)
    q = win(t, S("h1", .62), t2+.1); text(cv, "Which bar carries zero load?", 960, 1000, 60, YEL, a*q, "Bold", "c")
    text(cv, "Solve a truss in 3 steps", 960, 880, 76, INK, a*ease(t, S("h2", .45)), "Bold", "c")
    text(cv, "2 worked examples  +  1 for you to try", 960, 960, 44, MUTE, a*ease(t, S("h3")), "SemiBold", "c")
def intro(cv, t):
    a = win(t, S("t1")-.1, S("t2")-.1)
    if a > 0:
        heading(cv, "What is a truss?", a); g = ease(t, S("t1")+.2, 1.6); y = 720; n = 6; k = 230; x0 = 270; top = y-200
        bp = [(x0+i*k, y) for i in range(n+1)]; tp = [(x0+i*k, top) for i in range(1, n)]
        seg = [(bp[i], bp[i+1]) for i in range(n)]+[(tp[i], tp[i+1]) for i in range(n-2)]+[(bp[0], tp[0]), (tp[-1], bp[-1])]+[(bp[i+1], tp[i]) for i in range(n-1)]+[(tp[0], bp[2]), (tp[1], bp[3]), (tp[3], bp[3]), (tp[4], bp[4])]
        for i, (p, q) in enumerate(seg):
            u = min(1, max(0, g*len(seg)-i))
            if u > 0: line(cv, p, (p[0]+(q[0]-p[0])*u, p[1]+(q[1]-p[1])*u), GREY, 12, a)
        for p in bp+tp: dot(cv, p, 12, YEL, a*g)
        for x in (bp[0][0], bp[-1][0]): cv.drawRect(skia.Rect.MakeXYWH(x-45, y+18, 90, 190), fill(DIM, a))
        tx = 200+(t-S("t1"))*170; box(cv, tx, y-88, 150, 62, GREEN, a, 8); box(cv, tx+156, y-66, 48, 40, GREEN, a, 8); [dot(cv, (tx+d, y-24), 14, INK, a) for d in (35, 115, 180)]
        text(cv, "Straight bars, joined at their ends", 960, 1000, 44, MUTE, a, "SemiBold", "c")
    a = win(t, S("t2")-.1, S("t3")-.1)
    if a > 0:
        heading(cv, "Two assumptions", a)
        b = a*ease(t, S("t2", .33)); box(cv, 140, 260, 780, 600, PANEL, b); c = (530, 520); th = .5*math.sin(t*1.6)
        line(cv, (c[0]-270, c[1]), c, GREY, 34, b); line(cv, c, (c[0]+250*math.cos(th), c[1]-250*math.sin(th)), GREY, 34, b); dot(cv, c, 34, INK, b); dot(cv, c, 16, BG, b)
        text(cv, "1.  Joints act like smooth pins", 530, 800, 40, INK, b, "Bold", "c")
        b = a*ease(t, S("t2", .68)); box(cv, 1000, 260, 780, 600, PANEL, b); L, Rr, T = (1160, 640), (1620, 640), (1390, 440)
        for p, q in ((L, Rr), (L, T), (T, Rr)): line(cv, p, q, GREY, 18, b)
        for p in (L, Rr, T): dot(cv, p, 18, INK, b)
        arrow(cv, (1390, 300), (1390, 415), GREEN, 1, b, 12, 36); text(cv, "2.  Loads act only at the joints", 1390, 800, 40, INK, b, "Bold", "c")
    a = win(t, S("t3")-.1, S("t5")-.1)
    if a > 0:
        heading(cv, "Every bar is pulled or pushed", a)
        for i, (y, c, n, ts) in enumerate(((420, BLUE, "Tension: pulled, trying to stretch", S("t4")), (760, RED, "Compression: squashed, trying to shorten", S("t4", .5)))):
            u = ease(t, ts, .6); d = (24 if i == 0 else -24)*u*(1+.15*math.sin(t*4)); x0, x1 = 610-d, 1310+d
            box(cv, x0, y-30, x1-x0, 60, mix(GREY, c, u), a, 12)
            if i == 0: arrow(cv, (x0-20, y), (x0-190, y), c, u, a, 14, 42); arrow(cv, (x1+20, y), (x1+190, y), c, u, a, 14, 42)
            else: arrow(cv, (x0-190, y), (x0-20, y), c, u, a, 14, 42); arrow(cv, (x1+190, y), (x1+20, y), c, u, a, 14, 42)
            text(cv, n, 960, y+110, 44, c, a*u, "Bold", "c")
    a = win(t, S("t5")-.1, S("r0")-.1)
    if a > 0:
        heading(cv, "Draw forces on the joint, not the bar", a)
        for x, c, n1, n2, ts in ((530, BLUE, "Tension", "arrow points away from the joint", S("t6")), (1390, RED, "Compression", "arrow points into the joint", S("t7"))):
            u = ease(t, ts, .5); box(cv, x-390, 260, 780, 600, PANEL, a); j = (x-200, 500)
            line(cv, j, (x+320, 500), DIM, 46, a); dot(cv, j, 48, INK, a); text(cv, "joint", j[0], j[1]+105, 34, MUTE, a, "SemiBold", "c"); text(cv, "bar", x+230, 575, 34, MUTE, a, "SemiBold", "c")
            if c == BLUE: arrow(cv, (j[0]+54, 500), (j[0]+330, 500), c, u, a, 16, 48)
            else: arrow(cv, (j[0]+330, 500), (j[0]+54, 500), c, u, a, 16, 48)
            text(cv, n1, x, 740, 50, c, a*u, "Bold", "c"); text(cv, n2, x, 800, 36, INK, a*u, "SemiBold", "c")
STEPS = [("Find the reactions", "Treat the whole truss as one object"), ("Pick a joint with 2 unknowns or fewer", "You only get 2 equations per joint: ΣFx = 0 and ΣFy = 0"), ("Assume tension, then solve", "Positive = tension.   Negative = compression.   Then repeat")]
def cards(cv, t, a, ts):
    for i, (h, s) in enumerate(STEPS):
        u = ease(t, ts[i], .5); y = 250+i*235; box(cv, 200, y+20*(1-u), 1520, 200, PANEL, a*u); dot(cv, (310, y+100), 52, YEL, a*u)
        text(cv, str(i+1), 310, y+122, 62, BG, a*u, "Bold", "c"); text(cv, h, 410, y+90, 54, INK, a*u, "Bold"); text(cv, s, 410, y+150, 36, MUTE, a*u, "SemiBold")
def recipe(cv, t):
    a = win(t, S("r0")-.1, S("a1")-.1)
    if a > 0: heading(cv, "The 3-step recipe", a); cards(cv, t, a, [S("r1"), S("r2"), S("r3")])
V1 = dict(AB=16, BC=16, AD=-20, CD=-20, BD=0)
def ex1(cv, t):
    t0, t1 = S("a1")-.1, S("z1")-.1; a = win(t, t0, t1)
    if a <= 0: return
    heading(cv, "Example 1", a); key(cv, a*ease(t, S("a7")))
    sv = dict(AD=(S("a7", .75), -20), AB=(S("a8", .72), 16), CD=(S("a10", .4), -20), BC=(S("a10", .72), 16), BD=(S("a12", .8), 0))
    f = [("A", win(t, S("a3"), S("a10"))), ("C", win(t, S("a10", .2), S("a11"))), ("B", win(t, S("a11", .25), S("z1")))]
    foc = next((x for x in f if x[1] > 0), None)
    big = 1-ease(t, S("a3")-.2, .9); k = 98+6*big; ox = 1370-4*k-60*big; oy = 440+200*big
    P = truss(cv, t, J1, M1, "AC", ox, oy, k, a, sv, foc)
    load(cv, P, "D", "24 kN", a*ease(t, S("a1", .6)), L=100)
    da = a*ease(t, S("a1", .1))*(1-ease(t, S("a2", .4))); dims(cv, P, da, "8 m", "3 m", "A", "C", "D", k)
    x = P["C"][0]+100; line(cv, (x, P["C"][1]), (x, P["D"][1]), MUTE, 3, da); text(cv, "3 m", x+18, (P["C"][1]+P["D"][1])/2+10, 32, MUTE, da)
    react(cv, P, "A", "12", a*ease(t, S("a2", .6))); react(cv, P, "C", "12", a*ease(t, S("a2", .8)))
    eqs(cv, t, [B(S("a1", .1), "Given"), N(S("a1", .1), "Width 8 m, height 3 m"), N(S("a1", .6), "Load at D: 24 kN")], S("a2"))
    eqs(cv, t, [B(S("a2"), "Step 1: reactions"), N(S("a2", .15), "Load is in the middle,"), N(S("a2", .15), "so each support takes half"), R(S("a2", .6), "A = C = 24 ÷ 2 = 12 kN", GREEN, 14)], S("a3"))
    eqs(cv, t, [B(S("a3"), "Step 2: pick a joint"), N(S("a3", .15), "Joint A has 2 unknowns:"), R(S("a3", .5), "AB and AD")], S("a4"))
    eqs(cv, t, [B(S("a4"), "Step 3: solve joint A"), N(S("a4", .55), "Assume both bars are in tension"), B(S("a5", .3), "3-4-5 triangle", YEL, 14), N(S("a5", .62), "Vertical part = 3/5 of AD"), N(S("a5", .82), "Horizontal part = 4/5 of AD")], S("a6"))
    eqs(cv, t, [B(S("a6"), "Vertical forces at A"), N(S("a6", .3), "12 + (3/5) AD = 0"), R(S("a6", .78), "AD = −20 kN"), N(S("a7", .1), "Minus = we guessed wrong", MUTE), R(S("a7", .72), "AD = 20 kN compression", RED),
        B(S("a8"), "Horizontal forces at A", YEL, 26), N(S("a8", .25), "AB + (4/5) AD = 0"), N(S("a8", .5), "AB + (4/5)(−20) = 0"), R(S("a8", .72), "AB = +16 kN tension", BLUE)], S("a10"))
    q = win(t, S("a9"), S("a10")); box(cv, 90, 890, 720, 110, PANEL, a*q, 18, RED); text(cv, "Keep the minus sign!", 450, 960, 44, RED, a*q, "Bold", "c")
    eqs(cv, t, [B(S("a10"), "Right side matches"), N(S("a10", .1), "The truss is symmetrical"), R(S("a10", .45), "CD = 20 kN compression", RED), R(S("a10", .78), "BC = 16 kN tension", BLUE)], S("a11"))
    eqs(cv, t, [B(S("a11"), "Joint B"), N(S("a11", .4), "Horizontal: 16 − 16 = 0"), N(S("a12", .05), "Vertical: only BD acts here", INK, 14), R(S("a12", .75), "BD = 0", YEL), R(S("a13"), "The mystery bar!", INK, 30)], t1)
    fbd(cv, t, "A", [(0, -1, "12", S("a4", .3), S("a4", .3)-1, -1, GREEN), (4, 3, "AD", S("a4", .62), S("a7", .5), -20, None), (1, 0, "AB", S("a4", .72), S("a8", .72), 16, None)], S("a4"), S("a10"))
    fbd(cv, t, "B", [(-1, 0, "16", S("a11", .4), S("a11", .4), 16, BLUE), (1, 0, "16", S("a11", .65), S("a11", .65), 16, BLUE), (0, 1, "BD", S("a12", .3), S("a12", .75), 0, None)], S("a11"), t1)
def mini(cv, c, bars, t, a, extra=None):
    for ang, l, cc, dash in bars:
        r = math.radians(ang); line(cv, c, (c[0]+l*math.cos(r), c[1]-l*math.sin(r)), cc, 20, a, [2, 34] if dash else None)
    dot(cv, c, 26, INK, a); dot(cv, c, 13, BG, a)
def zero(cv, t):
    a = win(t, S("z1")-.1, S("z5")-.1)
    if a > 0:
        heading(cv, "Zero-force members: 2 quick rules", a)
        q = a*(1-ease(t, S("z2")-.45, .35))
        if q > 0:
            P = truss(cv, t, J1, M1, "AC", 460, 760, 125, q, {m: (0, v) for m, v in V1.items()}, size=36, w=16); load(cv, P, "D", "24 kN", q, L=130)
            cv.drawOval(skia.Rect.MakeXYWH(P["D"][0]-75, P["D"][1]+60, 150, 255), stroke(YEL, 7, q)); text(cv, "BD is a zero-force member", 960, 930, 48, YEL, q, "Bold", "c")
        b = a*ease(t, S("z2")-.1); z = ease(t, S("z2", .85), .4); box(cv, 140, 230, 780, 560, PANEL, b); text(cv, "Rule 1", 180, 300, 44, YEL, b, "Bold")
        mini(cv, (530, 560), [(0, 270, GREY, 0), (180, 270, GREY, 0), (60, 230, mix(GREY, DIM, z), z > .5)], t, b); text(cv, "0", 680, 400, 60, YEL, b*z, "Bold"); text(cv, "3 bars, 2 in line: the third is zero", 530, 730, 38, INK, b, "SemiBold", "c")
        b = a*ease(t, S("z3")-.1); z = ease(t, S("z3", .85), .4); box(cv, 1000, 230, 780, 560, PANEL, b); text(cv, "Rule 2", 1040, 300, 44, YEL, b, "Bold")
        mini(cv, (1300, 560), [(0, 270, mix(GREY, DIM, z), z > .5), (60, 230, mix(GREY, DIM, z), z > .5)], t, b); text(cv, "0", 1450, 390, 60, YEL, b*z, "Bold"); text(cv, "0", 1590, 575, 60, YEL, b*z, "Bold"); text(cv, "2 bars, not in line: both are zero", 1390, 730, 38, INK, b, "SemiBold", "c")
        text(cv, "Only works if the joint has no outside load and no support", 960, 900, 44, GREEN, a*ease(t, S("z4")), "Bold", "c")
    a = win(t, S("z5")-.1, S("b1")-.1)
    if a > 0:
        heading(cv, "Why build a zero-force bar?  Loads move", a); m = ease(t, S("z5", .45), .4); k = 125; tb = S("z5", .85)
        sv = dict(AB=(0, 16), BC=(0, 16), AD=(0, -20), CD=(0, -20)); sv["BD"] = (tb, 24) if t > S("z5", .45) else (0, 0)
        P = truss(cv, t, J1, M1, "AC", 460, 730, k, a, sv, None, size=36, w=16); load(cv, P, "D", "24 kN", a*(1-m), L=130); load(cv, P, "B", "24 kN", a*m, False, L=110)
        key(cv, a)
def ex2(cv, t):
    t0, t1 = S("b1")-.1, S("p1")-.1; a = win(t, t0, t1)
    if a <= 0: return
    heading(cv, "Example 2", a); key(cv, a)
    sv = dict(AE=(S("b4", .5), -20), AB=(S("b4", .8), 16), BE=(S("b6", .5), 18), BC=(S("b6", .85), 16), CE=(S("b9", .8), -10), EF=(S("b10", .85), -8), DF=(S("b11", .7), -10), CD=(S("b11", .9), 8), CF=(S("b12", .88), 6))
    f = [("A", win(t, S("b4"), S("b5"))), ("E", win(t, S("b5", .15), S("b5", .62))), ("B", win(t, S("b5", .62), S("b7"))), ("E", win(t, S("b7"), S("b11"))), ("D", win(t, S("b11", .2), S("b12"))), ("F", win(t, S("b12", .15), S("b13"))), ("C", win(t, S("c1", .25), t1))]
    foc = next((x for x in f if x[1] > 0), None); k = 74; P = truss(cv, t, J2, M2, "AD", 926, 400, k, a, sv, foc, size=27)
    load(cv, P, "B", "18 kN", a*ease(t, S("b1", .7)), False, 70); react(cv, P, "D", "6", a*ease(t, S("b2", .85)), 70); react(cv, P, "A", "12", a*ease(t, S("b3", .6)), 70)
    g = a*win(t, S("b1", .2), S("b4")); y = 640
    line(cv, (P["A"][0], y), (P["D"][0], y), MUTE, 3, g); [line(cv, (P[q][0], y-12), (P[q][0], y+12), MUTE, 3, g) for q in "ABCD"]; [text(cv, "4 m", P["A"][0]+(2+4*i)*k, y+42, 32, MUTE, g, "SemiBold", "c") for i in range(3)]; text(cv, "Height 3 m", 1370, y+100, 32, MUTE, g, "SemiBold", "c")
    eqs(cv, t, [B(S("b1"), "Given"), N(S("b1", .15), "9 bars, 12 m long, 3 m tall"), N(S("b1", .7), "Load at B: 18 kN")], S("b2"))
    eqs(cv, t, [B(S("b2"), "Step 1: reactions"), N(S("b2", .3), "Moments about A:"), N(S("b2", .5), "18 × 4 = D × 12"), R(S("b2", .85), "D = 6 kN up", GREEN), N(S("b3"), "Vertical: A + 6 = 18", INK, 14), R(S("b3", .6), "A = 12 kN up", GREEN)], S("b4"))
    eqs(cv, t, [B(S("b4"), "Joint A"), N(S("b4", .1), "Same as Example 1"), R(S("b4", .5), "AE = 20 kN compression", RED), R(S("b4", .8), "AB = 16 kN tension", BLUE)], S("b5"))
    eqs(cv, t, [B(S("b5"), "Which joint next?"), N(S("b5", .2), "Joint E: 3 unknowns  ✗", RED), N(S("b5", .65), "Joint B: 2 unknowns  ✓", GREEN)], S("b6"))
    eqs(cv, t, [B(S("b6"), "Joint B"), N(S("b6", .1), "Vertical: BE − 18 = 0"), R(S("b6", .45), "BE = 18 kN tension", BLUE), N(S("b6", .65), "Horizontal: BC − 16 = 0", INK, 14), R(S("b6", .85), "BC = 16 kN tension", BLUE)], S("b7"))
    eqs(cv, t, [B(S("b7"), "Joint E"), N(S("b7", .5), "Unknowns: EF and CE"), Q(S("b8", .1), "AE pushes up: (3/5) × 20 = 12"), Q(S("b8", .75), "BE pulls down: 18"), N(S("b9"), "12 − 18 − (3/5) CE = 0", INK, 10), R(S("b9", .72), "CE = −10 → compression", RED),
        Q(S("b10", .05), "AE pushes right: (4/5) × 20 = 16", 14), N(S("b10", .35), "16 + EF + (4/5)(−10) = 0"), R(S("b10", .8), "EF = −8 → compression", RED)], S("b11"))
    eqs(cv, t, [B(S("b11"), "Joint D"), N(S("b11", .25), "Support pushes up with 6"), N(S("b11", .42), "Same 3-4-5 triangle"), R(S("b11", .7), "DF = 10 kN compression", RED), R(S("b11", .9), "CD = 8 kN tension", BLUE)], S("b12"))
    eqs(cv, t, [B(S("b12"), "Joint F"), Q(S("b12", .3), "DF pushes up: (3/5) × 10 = 6"), N(S("b12", .6), "6 − CF = 0"), R(S("b12", .85), "CF = 6 kN tension", BLUE), R(S("b13"), "All 9 bars solved", GREEN, 30)], S("c1"))
    eqs(cv, t, [B(S("c1"), "Free check: joint C"), N(S("c2", .05), "Horizontal", MUTE), R(S("c2", .3), "−16 + 8 + 8 = 0  ✓", GREEN), N(S("c3", .02), "Vertical", MUTE, 14), R(S("c3", .3), "+6 − 6 = 0  ✓", GREEN)], t1)
    fbd(cv, t, "B", [(-1, 0, "16", S("b6"), S("b6"), 16, BLUE), (0, -1, "18", S("b6"), None, 1, GREEN), (0, 1, "BE", S("b6", .2), S("b6", .45), 18, None), (1, 0, "BC", S("b6", .65), S("b6", .85), 16, None)], S("b6"), S("b7"))
    fbd(cv, t, "E", [(-4, -3, "AE = 20 C", S("b8", .05), S("b8", .05)-1, -20, RED), (0, -1, "18", S("b8", .75), S("b8", .75), 18, BLUE), (4, -3, "CE", S("b7", .6), S("b9", .72), -10, None), (1, 0, "EF", S("b7", .35), S("b10", .8), -8, None)], S("b7"), S("b11"), (1360, 775))
    fbd(cv, t, "D", [(0, -1, "6", S("b11", .25), S("b11", .2)-1, -1, GREEN), (-4, 3, "DF", S("b11", .42), S("b11", .7), -10, None), (-1, 0, "CD", S("b11", .42), S("b11", .9), 8, None)], S("b11"), S("b12"))
    fbd(cv, t, "F", [(-1, 0, "EF = 8 C", S("b12", .1), S("b12", .1)-1, -8, RED), (4, -3, "DF = 10 C", S("b12", .3), S("b12", .3)-1, -10, RED), (0, -1, "CF", S("b12", .55), S("b12", .85), 6, None)], S("b12"), S("c1"), (1360, 780))
    fbd(cv, t, "C", [(-1, 0, "16", S("c2", .1), S("c2", .1), 16, BLUE), (1, 0, "8", S("c2", .45), S("c2", .45), 8, BLUE), (-4, 3, "CE = 10 C", S("c2", .68), S("c2", .68)-1, -10, RED), (0, 1, "6", S("c3", .1), S("c3", .1), 6, BLUE)], S("c1"), t1, (1360, 850))
def practice(cv, t):
    a = win(t, S("p1")-.1, S("q1")-.1)
    if a <= 0: return
    heading(cv, "Your turn", a); r = S("p3"); k = 108
    V = dict(AB=8, BC=8, CD=16, AE=-10, EF=-16, DF=-20, BE=0, CF=12, CE=10); sv = {m: (r+3.4+.12*i, v) for i, (m, v) in enumerate(V.items())}; sv["BE"] = (S("p3", .1), 0); sv["EF"] = (S("p3", .45), -16)
    P = truss(cv, t, J2, M2, "AD", 960-6*k, 610, k, a, sv, None, size=34, w=14); load(cv, P, "C", "18 kN", a*ease(t, S("p1", .75)), False, 95); key(cv, a*ease(t, r))
    b = a*(1-ease(t, r-.4)); text(cv, "1.  Which bar is a zero-force member?", 960, 890, 48, YEL, b*ease(t, S("p2")), "Bold", "c"); text(cv, "2.  What is the force in EF?", 960, 960, 48, YEL, b*ease(t, S("p2", .42)), "Bold", "c")
    e = S.end("p2"); left = r-t
    if e < t < r:
        cv.drawArc(skia.Rect.MakeXYWH(1690, 850, 120, 120), -90, 360*left/(r-e), False, stroke(YEL, 12, a)); text(cv, str(max(1, math.ceil(left))), 1750, 929, 54, INK, a, "Bold", "c")
    text(cv, "BE = 0          EF = 16 kN compression", 960, 910, 52, INK, a*ease(t, S("p3", .45)), "Bold", "c"); text(cv, "Every answer is in the description", 960, 980, 38, MUTE, a*ease(t, S("p3", .7)), "SemiBold", "c")
def recap(cv, t):
    a = win(t, S("q1")-.1, S("q2")-.1)
    if a > 0: heading(cv, "Recap", a); cards(cv, t, a, [S("q1", .2), S("q1", .38), S("q1", .62)])
    a = ease(t, S("q2")-.1, .4)
    if a > 0:
        end = ease(t, S("q3"), .5); b = a*(1-end); heading(cv, "Next: the method of sections", b); heading(cv, "Thanks for watching", a*end)
        P = truss(cv, t, J2, M2, "AD", 960-6*108, 700, 108, b, {}, None, names=False, w=14); g = ease(t, S("q2", .35), .8); line(cv, (1000, 300), (1000-0*g, 300+500*g), YEL, 7, b*(g > 0), [18, 16])
        # end screen: leave clear space for YouTube's video + subscribe buttons
        c = a*end; box(cv, 140, 270, 1000, 562, PANEL, c, 24, DIM); text(cv, "Coming next", 640, 530, 44, MUTE, c, "Bold", "c"); text(cv, "Method of Sections", 640, 605, 60, INK, c, "Bold", "c"); cv.drawCircle(1500, 480, 150, fill(PANEL, c)); text(cv, "Subscribe", 1500, 494, 44, MUTE, c, "Bold", "c")
        text(cv, "Stuck on a statics topic?", 1500, 730, 44, INK, c, "Bold", "c"); text(cv, "Tell me in the comments", 1500, 790, 40, YEL, c, "SemiBold", "c")
def draw(cv, t):
    for s in (hook, intro, recipe, ex1, zero, ex2, practice, recap): s(cv, t)
    u = t/S.total; cv.drawRect(skia.Rect.MakeXYWH(0, H-8, W*u, 8), fill(YEL, .85))
if __name__ == "__main__": main("truss", draw, S.total)
