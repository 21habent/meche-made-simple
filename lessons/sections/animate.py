"""Lesson 2: the method of sections.
python3 lessons/sections/animate.py            -> output/sections.mp4
python3 lessons/sections/animate.py still 60   -> one picture at 60 s"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../engine"))
from truss import *
S = Cues("sections")
J1 = dict(A=(0, 0), B=(4, 0), C=(8, 0), D=(12, 0), E=(16, 0), F=(4, 3), G=(8, 3), H=(12, 3)); M1 = "AB BC CD DE AF FG GH EH BF CG DH CF CH".split()
J2 = {c: (4*i, 0) for i, c in enumerate("ABCDEFG")} | {c: (4*i+4, 3) for i, c in enumerate("HIJKL")}; M2 = "AB BC CD DE EF FG AH HI IJ JK KL GL BH CI DJ EK FL CH DI DK EL".split()
L1 = {j: J1[j] for j in "ABF"}; ML1 = "AB AF BF".split(); R2 = {j: J2[j] for j in "EFGKL"}; MR2 = "EF FG KL GL EK FL EL".split(); L2 = {j: J2[j] for j in "ABH"}; ML2 = "AB AH BH".split()
def loads2(cv, P, a, L=70, s=34): load(cv, P["B"], "24 kN", a, L, s); load(cv, P["C"], "24 kN", a, L, s)
# ---------------------------------------------------------------- scenes
def hook(cv, t):
    a = 1-ease(t, S("i1")-.5, .4)
    if a <= 0: return
    c = S("h2", .82); sp = ease(t, c+.5, .8); k = 66; org = (960-12*k, 640); pu = .72+.28*math.sin(t*4)
    P = truss(cv, t, J2, M2, org, k, a, "AG", {}, dict(JK=pu), (14, 55*sp) if t > c else None, False, w=14); loads2(cv, P, a, 90, 38)
    x = org[0]+14*k; pill(cv, "?", x, org[1]-3*k-62*ease(t, c-.4, .35), 46, YEL, a)
    for i, j in enumerate("GFLEK"):         # the five joints on the long way round
        tt = S("h2", .12+.085*i); b = a*ease(t, tt, .25)*(1-ease(t, c-.3, .3)); p = P[j]
        if b > 0: dot(cv, p, 30, YEL, b); text(cv, str(i+1), p[0], p[1]+14, 40, BG, b, "Bold", "c")
    cutline(cv, x, org[1]-3*k-30, org[1]+80, ease(t, c, .45), a)
    for s, y, z, col_, w0, w1 in (("21 bars. We need one.", 260, 84, INK, S("h1", .3), S("h2")-.1), ("The long way: 5 joints", 260, 84, INK, S("h2"), c-.1), ("The short way: 1 cut", 260, 84, YEL, c, S("h3")-.1), ("Method of Sections", 260, 96, INK, S("h3"), 1e9)): text(cv, s, 960, y, z, col_, a*win(t, w0, w1, .3), "Bold", "c")
    text(cv, "3 steps   +   2 examples   +   1 for you to try", 960, 900, 46, MUTE, a*ease(t, S("h3", .4)), "SemiBold", "c")
def idea(cv, t):
    a = win(t, S("i1")-.1, S("i3")-.1)
    if a > 0:
        heading(cv, "A cut shows you the hidden force", a); c = S("i2", .06); g = ease(t, c+.3, .7); y = 520
        fr = 1-.8*ease(t, S("i2", .45), .5)
        if g == 0: box(cv, 540, y-38, 840, 76, GREY, a, 6)
        for s, b in ((-1, 1), (1, fr)):
            xe, xc = 960+s*(420+110*g), 960+s*140*g; box(cv, min(xe, xc), y-38, abs(xe-xc), 76, GREY, a*b*(g > 0), 6); arrow(cv, (xe+s*20, y), (xe+s*210, y), BLUE, ease(t, S("i1", .3)), a*b, 16, 48)
        q = a*ease(t, S("i1", .65))*(1-ease(t, c, .3)); text(cv, "force inside = ?", 960, y-90, 54, YEL, q, "Bold", "c")
        cutline(cv, 960, y-150, y+150, ease(t, c, .3), a*(1-ease(t, c+1.1, .5)))
        u = ease(t, S("i2", .3), .5); arrow(cv, (840, y), (1050, y), BLUE, u, a, 16, 48)
        text(cv, "The half you keep", 625, y+150, 40, INK, a*ease(t, S("i2", .5)), "SemiBold", "c"); text(cv, "The cut bar pulls it with the hidden force", 960, 850, 50, YEL, a*ease(t, S("i2", .6)), "Bold", "c")
    a = win(t, S("i3")-.1, S("r0")-.1)
    if a > 0:
        heading(cv, "If the whole truss is still, every piece is still", a); k = 76; org = (960-8*k, 600); c = S("i4", .18); sp = ease(t, c+.3, .7); fade = 1-.85*ease(t, S("i4", .5), .5)
        P = truss(cv, t, J1, M1, org, k, a, "AE", cut=(6, 70*sp) if t > c else None, names=False, w=15, right=fade)
        cutline(cv, org[0]+6*k, org[1]-3*k-80, org[1]+90, ease(t, c, .3), a*(1-ease(t, S("i4", .5), .4)))
        for p, u in ((P["F"], (1, 0)), (P["F"], (4, 3)), (P["B"], (1, 0))): force(cv, t, p, u, "", S("i4", .62), a, c=BLUE, L=170)
        text(cv, "Keep one half. Turn the cut bars into forces. Balance it.", 960, 880, 48, YEL, a*ease(t, S("i4", .55)), "Bold", "c")
STEPS = [("Find the reactions", "Treat the whole truss as one object"), ("Cut through the bar you want", "3 equations, so cut 3 unknown bars at most"), ("Balance one side", "Draw cut bars as pulls.   Plus = tension.   Minus = compression")]
def cards(cv, t, a, ts):
    for i, (h, s) in enumerate(STEPS):
        u = ease(t, ts[i], .5)*a; y = 200+i*265; box(cv, 140, y, 1640, 235, PANEL, u); text(cv, str(i+1), 215, y+155, 110, YEL, u, "Bold", "c"); text(cv, h, 310, y+108, 52, INK, u, "Bold"); text(cv, s, 310, y+165, 32, MUTE, u, "SemiBold")
        if u <= 0: continue
        k = 22; o = (1360, y+140); sc = ease(t, ts[i]+.6, .6)
        if i == 0: P = truss(cv, t, J1, M1, o, k, u, names=False, w=6); [arrow(cv, (P[j][0], P[j][1]+72), (P[j][0], P[j][1]+20), GREEN, sc, u, 8, 24) for j in "AE"]
        if i == 1: truss(cv, t, J1, M1, o, k, u, names=False, w=6, hi=dict(FG=1), cut=(6, 14*sc)); cutline(cv, o[0]+6*k, y+30, y+190, sc, u, 5)
        if i == 2:
            P = truss(cv, t, L1, ML1, (o[0]+60, o[1]), k*1.25, u, names=False, w=7); [force(cv, t, P[j], d, "", ts[i]+.6, u, c=YEL, L=80, near=12) for j, d in (("F", (1, 0)), ("F", (4, 3)), ("B", (1, 0)))]
def recipe(cv, t):
    a = win(t, S("r0")-.1, S("a1")-.1)
    if a > 0: heading(cv, "The 3 steps", a); cards(cv, t, a, [S("r1"), S("r2"), S("r3")])
PX, PY, PW, PH = 890, 590, 960, 455
def ex1(cv, t):
    a = win(t, S("a1")-.1, S("m1")-.1)
    if a <= 0: return
    heading(cv, "Example 1", a); key(cv, a*ease(t, S("a8", .8))); c = S("a3", .08); sp = ease(t, S("a4"), .7); k = 78; org = (960-8*k, 420)
    sv = dict(FG=(S("a8", .62), -24), BC=(S("a10", .85), 12), CF=(S("a12", .8), 15)); h = ease(t, S("a1", .88)); cu = ease(t, S("a3", .35), .4)
    P = truss(cv, t, J1, M1, org, k, a, "AE", {}, dict(FG=h, CF=cu*.6, BC=cu*.6), (6, 34*sp) if t > c else None, right=1-.75*ease(t, S("a4", .25)))
    cutline(cv, org[0]+6*k, 130, 500, ease(t, c, .45), a); ra = ease(t, S("a2", .6)); react(cv, P["A"], "9", a*ra, 55); rf = 1-.75*ease(t, S("a4", .25)); react(cv, P["E"], "9", a*ra*rf, 55, g=ra); load(cv, P["C"], "18 kN", a*ease(t, S("a1", .5))*rf, 60, g=ease(t, S("a1", .5)))
    d = a*win(t, S("a1", .15), S("a2")); lever(cv, (org[0], 590), (org[0]+16*k, 590), "16 m", d, (0, 46), MUTE); lever(cv, (org[0]+16*k+110, 420), (org[0]+16*k+110, 420-3*k), "3 m", d, (55, 10), MUTE)
    y = 640
    eqs(cv, t, [B(S("a1", .1), "Given", YEL, 60), N(S("a1", .12), "16 m long, 3 m tall"), N(S("a1", .5), "Load at C: 18 kN"), R(S("a1", .85), "Find the force in FG", YEL)], S("a2"), y)
    eqs(cv, t, [B(S("a2"), "Step 1: reactions"), N(S("a2", .3), "Load in the middle, so half each"), R(S("a2", .6), "18 ÷ 2 = 9 kN each", GREEN)], S("a3"), y)
    eqs(cv, t, [B(S("a3"), "Step 2: cut through FG"), N(S("a3", .4), "Cut bars: FG, CF, BC"), N(S("a3", .8), "3 unknowns, 3 equations  ✓", GREEN)], S("a4"), y)
    eqs(cv, t, [B(S("a4"), "Step 3: balance one side"), N(S("a4", .15), "Keep the left side"), N(S("a4", .5), "Each cut bar becomes a pull")], S("a5"), y)
    eqs(cv, t, [B(S("a5"), "The trick"), N(S("a5", .3), "A force through the pivot"), N(S("a5", .3), "can't turn anything about it"), R(S("a6", .5), "So use C as the pivot", YEL, 14), N(S("a6", .75), "BC and CF disappear")], S("a7"), y)
    eqs(cv, t, [B(S("a7"), "Turning about C"), N(S("a7", .02), "Turning = force × distance", MUTE), N(S("a8", .02), "9 × 8 + FG × 3 = 0"), R(S("a8", .5), "FG = −24", INK), R(S("a8", .8), "FG = 24 kN compression", RED), N(S("a9"), "1 cut, 1 equation", GREEN, 12)], S("a10"), y)
    eqs(cv, t, [B(S("a10", .1), "Turning about F"), N(S("a10", .25), "FG and CF pass through F", MUTE), N(S("a10", .56), "9 × 4 = BC × 3"), R(S("a10", .82), "BC = 12 kN tension", BLUE)], S("a11"), y)
    eqs(cv, t, [B(S("a11"), "Up and down"), N(S("a11", .5), "4 across, 3 down, 5 along", MUTE), N(S("a11", .75), "Vertical part = 3/5 of CF"), N(S("a12", .02), "9 − (3/5) CF = 0", INK, 10), R(S("a12", .72), "CF = 15 kN tension", BLUE)], S("a13"), y)
    eqs(cv, t, [B(S("a13"), "Free check: sideways"), N(S("a13", .2), "CF sideways: (4/5) × 15 = 12", MUTE), N(S("a13", .3), "FG + BC + 12"), R(S("a13", .4), "−24 + 12 + 12 = 0  ✓", GREEN)], S("m1"), y)
    b = a*ease(t, S("a4", .3))
    if b <= 0: return
    box(cv, PX, PY, PW, PH, PANEL, b); K = 72; o = (1010, 910); G = truss(cv, t, L1, ML1, o, K, b, w=11, nsize=34, low="B", up=42); C = (o[0]+8*K, o[1]); F = G["F"]
    force(cv, t, G["A"], (0, -1), "9", S("a4", .35), b, c=GREEN, L=75, off=(-20, 40), near=22)
    ps = S("a6", .1); pc = b*win(t, ps, S("a10", .1)); f = lambda m: S("a4", .55)+{"FG": 0, "CF": .25, "BC": .5}[m]
    gl = b*win(t, S("a5", .3), S("a7")); line(cv, F, C, YEL, 4, max(gl*(t > ps), b*win(t, ps, S("a7"))), [10, 14]); line(cv, G["B"], C, YEL, 4, b*win(t, ps, S("a7")), [10, 14])
    dim = 1-.75*win(t, S("a6", .7), S("a10", .1)); pf = b*win(t, S("a10", .12), S("a11")); dF = 1-.75*win(t, S("a10", .25), S("a11"))
    force(cv, t, F, (1, 0), "FG", f("FG"), b*dF, *sv["FG"], L=165); force(cv, t, F, (4, 3), "CF", f("CF"), b*dim*dF, *sv["CF"], L=150, off=(34, 2)); force(cv, t, G["B"], (1, 0), "BC", f("BC"), b*dim, *sv["BC"], L=115, off=(0, 48))
    dot(cv, C, 14, MUTE, b*(1-ease(t, ps))*.6); text(cv, "C", C[0]+62, C[1]+12, 34, YEL, b*(1-ease(t, S("a10", .1))), "Bold", "c"); pivot(cv, t, C, pc); pivot(cv, t, F, pf)
    q = pc*ease(t, S("a7", .45)); lever(cv, (o[0], o[1]+85), (C[0], o[1]+85), "8 m", q, (125, -14)); q = pc*ease(t, S("a7", .75)); line(cv, (F[0]+270, F[1]), (C[0]+115, F[1]), MUTE, 3, q*(1-ease(t, S("a8", .6))), [8, 10]); lever(cv, (C[0]+115, C[1]), (C[0]+115, F[1]), "3 m", q, (52, 10))
    q = pf*ease(t, S("a10", .5)); lever(cv, (o[0], o[1]+85), (G["B"][0], o[1]+85), "4 m", q, (0, -14)); q = pf*ease(t, S("a10", .66)); lever(cv, (F[0]-60, F[1]), (F[0]-60, G["B"][1]), "3 m", q, (-46, 40))
def slips(cv, t):
    a = win(t, S("m1")-.1, S("b1")-.1)
    if a <= 0: return
    heading(cv, "Two slips to watch for", a)
    b = a; box(cv, 90, 200, 850, 700, PANEL, b); text(cv, "1.  Count every load on your piece", 515, 280, 40, INK, b, "Bold", "c"); o = (200, 610)
    P = truss(cv, t, L2, ML2, o, 78, b, "A", w=12, low="B"); r = ease(t, S("m1", .35)); g = ease(t, S("m1", .8)); load(cv, P["B"], "24 kN", b*r, 80, 38); react(cv, P["A"], "36", b*r, 70, 38)
    for p, u in ((P["H"], (1, 0)), (P["H"], (4, 3)), (P["B"], (1, 0))): force(cv, t, p, u, "", S("m1", .15), b, c=GREY, L=110)
    x = 740; line(cv, (x-60, 330), (x-60, 760), YEL, 5, b, [14, 14]); load(cv, (x+20, 560), "24 kN", b*(1-.5*g), 80, 34, g=1); line(cv, (x-10, 590), (x+140, 690), RED, 9, b*g); line(cv, (x+140, 590), (x-10, 690), RED, 9, b*g)
    text(cv, "Your piece", 360, 850, 36, GREEN, b, "Bold", "c"); text(cv, "Removed", 800, 850, 36, MUTE, b, "Bold", "c")
    b = a*ease(t, S("m2")-.1); box(cv, 980, 200, 850, 700, PANEL, b); text(cv, "2.  The pivot can be off your piece", 1405, 280, 40, INK, b, "Bold", "c"); o = (1080, 640); G = truss(cv, t, L1, ML1, o, 74, b, w=12, low="B"); C = (o[0]+8*74, o[1])
    line(cv, G["F"], C, YEL, 4, b*ease(t, S("m2", .35)), [10, 14]); line(cv, G["B"], C, YEL, 4, b*ease(t, S("m2", .35)), [10, 14])
    for p, u in ((G["F"], (1, 0)), (G["F"], (4, 3)), (G["B"], (1, 0))): force(cv, t, p, u, "", S("m2")-.1, b, c=GREY, L=120)
    q = b*ease(t, S("m2", .3)); pivot(cv, t, C, q); text(cv, "C", C[0], C[1]+72, 40, YEL, q, "Bold", "c"); text(cv, "Not on the piece, and that's fine  ✓", 1405, 850, 36, GREEN, b*ease(t, S("m2", .7)), "Bold", "c")
def ex2(cv, t):
    a = win(t, S("b1")-.1, S("w1")-.1)
    if a <= 0: return
    heading(cv, "Example 2", a); key(cv, a*ease(t, S("b6", .8))); c = S("b3", .08); sp = ease(t, S("b4", .75), .7); k = 58; org = (960-12*k, 385); lf = 1-.75*ease(t, S("b4", .88)); h = ease(t, S("b1", .85)); cu = ease(t, S("b3", .5), .4)
    P = truss(cv, t, J2, M2, org, k, a, "AG", {}, dict(JK=h, DK=cu*.6, DE=cu*.6), (14, 34*sp) if t > c else None, left=lf)
    cutline(cv, org[0]+14*k, 135, 455, ease(t, c, .45), a); l1, l2, l3 = ease(t, S("b1", .45)), ease(t, S("b1", .68)), ease(t, S("b3")-.3); load(cv, P["B"], "24 kN", a*l1*lf, 60, g=l1); load(cv, P["C"], "24 kN", a*l2*lf, 60, g=l2); react(cv, P["G"], "12", a*ease(t, S("b2", .85)), 55); react(cv, P["A"], "36", a*l3*lf, 55, g=l3)
    d = a*win(t, S("b1", .2), S("b2")); lever(cv, (org[0], 555), (org[0]+24*k, 555), "24 m   (6 panels of 4 m, 3 m tall)", d, (0, 46), MUTE); pivot(cv, t, P["A"], a*win(t, S("b2", .12), S("b3")))
    d = a*win(t, S("b2", .2), S("b3")); lever(cv, (org[0], 560), (org[0]+4*k, 560), "4 m", d*ease(t, S("b2", .2)), (0, -14)); lever(cv, (org[0], 610), (org[0]+8*k, 610), "8 m", d*ease(t, S("b2", .4)), (0, -14)); lever(cv, (org[0], 660), (org[0]+24*k, 660), "24 m", d*ease(t, S("b2", .65)), (0, -14))
    y = 640
    eqs(cv, t, [B(S("b1"), "Given", YEL, 60), N(S("b1", .15), "24 m long, 3 m tall"), N(S("b1", .45), "24 kN at B and at C"), R(S("b1", .85), "Find the force in JK", YEL)], S("b2"), y)
    eqs(cv, t, [B(S("b2"), "Step 1: moments about A", YEL, 100), N(S("b2", .2), "24 × 4 + 24 × 8 = G × 24"), R(S("b2", .85), "G = 12 kN up", GREEN)], S("b3"), y)
    eqs(cv, t, [B(S("b3"), "Step 2: cut through JK"), N(S("b3", .35), "Cut bars: JK, DK, DE")], S("b4"), y)
    eqs(cv, t, [B(S("b4"), "Step 3: which side?"), N(S("b4", .33), "Left: 2 loads + 1 support"), N(S("b4", .6), "Right: 1 support"), R(S("b4", .88), "Keep the right side", GREEN)], S("b5"), y)
    eqs(cv, t, [B(S("b5"), "Pick the pivot"), N(S("b5", .25), "DK and DE point through D"), R(S("b5", .65), "So use D as the pivot", YEL)], S("b6"), y)
    eqs(cv, t, [B(S("b6"), "Turning about D"), N(S("b6", .2), "12 × 12 + JK × 3 = 0"), R(S("b6", .55), "JK = −48"), R(S("b6", .8), "JK = 48 kN compression", RED), N(S("b7", .4), "18 bars we never touched", GREEN, 12)], S("b8"), y)
    eqs(cv, t, [B(S("b8", .2), "Turning about K"), N(S("b8", .4), "12 × 8 = DE × 3"), R(S("b8", .78), "DE = 32 kN tension", BLUE)], S("b9"), y)
    eqs(cv, t, [B(S("b9"), "Up and down"), N(S("b9", .2), "12 − (3/5) DK = 0"), R(S("b9", .72), "DK = 20 kN tension", BLUE)], S("b10"), y)
    eqs(cv, t, [B(S("b10"), "Free check: sideways"), N(S("b10", .2), "Right: 48", RED), N(S("b10", .45), "Left: 32 + (4/5) × 20 = 48", BLUE), R(S("b10", .9), "Balanced  ✓", GREEN)], S("w1"), y)
    b = a*ease(t, S("b4", .92))
    if b <= 0: return
    sv = dict(JK=(S("b6", .55), -48), DE=(S("b8", .78), 32), DK=(S("b9", .72), 20)); K = 58; box(cv, PX, PY, PW, PH, PANEL, b); D = (1080, 905); o = (D[0]-12*K, D[1]); G = truss(cv, t, R2, MR2, o, K, b, w=11, nsize=32, names=False); k_ = G["K"]
    for j, dx, dy in (("K", 0, -42), ("L", 0, -42), ("E", 30, 46), ("F", 0, 46), ("G", 42, 10)): text(cv, j, G[j][0]+dx, G[j][1]+dy, 32, YEL, b, "Bold", "c")
    f0 = S("b4", 1)+.1; pd = b*win(t, S("b5", .3), S("b8", .02)); pk = b*win(t, S("b8", .15), S("b9")); dm = 1-.75*win(t, S("b5", .8), S("b8", .02)); dk = 1-.75*win(t, S("b8", .3), S("b9"))
    line(cv, k_, D, YEL, 4, b*win(t, S("b5", .2), S("b6")), [10, 14]); line(cv, G["E"], D, YEL, 4, b*win(t, S("b5", .2), S("b6")), [10, 14])
    force(cv, t, G["G"], (0, 1), "", 1e9, b); react(cv, (G["G"][0], G["G"][1]-44), "12", b, 60, 34, False)
    force(cv, t, k_, (-1, 0), "JK", f0, b*dk, *sv["JK"], L=125, off=(-14, -22) if t < sv["JK"][0]+.2 else (-1, -22)); force(cv, t, k_, (-4, 3), "DK", f0+.2, b*dm*dk, *sv["DK"], L=120, off=(-30, 0)); force(cv, t, G["E"], (-1, 0), "DE", f0+.4, b*dm, *sv["DE"], L=105, off=(0, 50))
    dot(cv, D, 14, MUTE, b*(1-ease(t, S("b5", .3)))*.6); text(cv, "D", D[0]-56, D[1]+12, 34, YEL, b*(1-ease(t, S("b8", .02))), "Bold", "c"); pivot(cv, t, D, pd); pivot(cv, t, k_, pk)
    q = pd*ease(t, S("b6", .02)); lever(cv, (D[0], 1015), (G["G"][0], 1015), "12 m", q, (0, -14)); q = pd*ease(t, S("b6", .3)); lever(cv, (D[0]-92, D[1]), (D[0]-92, k_[1]), "3 m", q, (-38, 50), size=28); line(cv, (D[0]-92, k_[1]), (k_[0]-150, k_[1]), MUTE, 3, q*(1-ease(t, S("b6", .55))), [8, 10])
    q = pk*ease(t, S("b8", .3)); lever(cv, (k_[0], 1015), (G["G"][0], 1015), "8 m", q, (0, -14)); lever(cv, (k_[0]+44, k_[1]+16), (k_[0]+44, G["E"][1]-16), "3 m", pk*ease(t, S("b8", .55)), (44, -20), size=28)
def when(cv, t):
    a = win(t, S("w1")-.1, S("p1")-.1)
    if a <= 0: return
    heading(cv, "Which method should I use?", a)
    for x, ts, h1, h2, s, one in ((90, S("w1", .25), "One or two bars?", "Cut it", "Method of sections", 1), (980, S("w1", .62), "Every bar?", "Go joint by joint", "Method of joints", 0)):
        b = a*ease(t, ts); box(cv, x, 220, 850, 660, PANEL, b); text(cv, h1, x+425, 320, 56, INK, b, "Bold", "c"); k = 40; o = (x+425-8*k, 560); g = ease(t, ts+.5, .6)
        P = truss(cv, t, J1, M1, o, k, b, names=False, w=10, hi=dict(FG=1) if one else {m: ease(t, ts+.3+.1*i, .3) for i, m in enumerate(M1)}, cut=(6, 20*g) if one else None)
        if one: cutline(cv, o[0]+6*k, 400, 600, g, b)
        text(cv, h2, x+425, 740, 64, YEL, b, "Bold", "c"); text(cv, s, x+425, 810, 38, MUTE, b, "SemiBold", "c")
def practice(cv, t):
    a = win(t, S("p1")-.1, S("q1")-.1)
    if a <= 0: return
    heading(cv, "Your turn", a); r = S("p3"); key(cv, a*ease(t, r)); k = 66; org = (960-12*k, 470); cu = ease(t, S("p2", .1), .45); f = S("p3", .85)
    sv = dict(HI=(f, -64)); P = truss(cv, t, J2, M2, org, k, a, "AG", sv, dict(HI=1, CH=.6*cu, BC=.6*cu), names=True, w=13, size=32); loads2(cv, P, a); react(cv, P["A"], "36", a, 60); react(cv, P["G"], "12", a, 60)
    cutline(cv, org[0]+6*k, 190, 508, cu, a*(1-ease(t, f-.3))); pivot(cv, t, P["C"], a*win(t, S("p3", .15), S("p4")))
    b = a*(1-ease(t, r-.4)); text(cv, "What is the force in HI?", 960, 790, 60, YEL, b*ease(t, S("p1", .5)), "Bold", "c"); text(cv, "Hint: cut HI, CH and BC, then find where two of them meet", 960, 870, 42, MUTE, b*ease(t, S("p2", .05)), "SemiBold", "c"); text(cv, "4 m panels, 3 m tall", 960, 940, 36, MUTE, b, "SemiBold", "c")
    e = S.end("p2"); left = r-t
    if e < t < r: cv.drawArc(skia.Rect.MakeXYWH(1640, 770, 150, 150), -90, 360*left/(r-e), False, stroke(YEL, 14, a)); text(cv, str(max(1, math.ceil(left))), 1715, 868, 66, INK, a, "Bold", "c")
    eqs(cv, t, [B(S("p3", .02), "Keep the left side, turn about C"), N(S("p3", .3), "36 × 8 − 24 × 4 + HI × 3 = 0"), N(S("p3", .3), "288 − 96 + HI × 3 = 0", MUTE), R(S("p3", .8), "HI = −64  →  64 kN compression", RED)], S("p4"), 740, 480)
    eqs(cv, t, [B(S("p4"), "Got 96?", RED), N(S("p4", .2), "You left out the load at B"), N(S("p4", .5), "The other two answers are in the description", MUTE, 14)], S("q1"), 760, 480)
def recap(cv, t):
    a = win(t, S("q1")-.1, S("q2")-.1)
    if a > 0: heading(cv, "Recap", a); cards(cv, t, a, [S("q1", .1), S("q1", .25), S("q1", .5)])
    a = ease(t, S("q2")-.1, .4)
    if a > 0:
        end = ease(t, S("q3"), .5); b = a*(1-end); heading(cv, "Next: zero-force members", b); heading(cv, "Thanks for watching", a*end); k = 76; g = S("q2", .45)
        G = truss(cv, t, J1, M1, (960-8*k, 600), k, b, "AE", {m: (g+.3*i, 0) for i, m in enumerate(("BF", "CG", "DH"))}, names=False, w=15, size=40); load(cv, G["C"], "18 kN", b, 90, 38); text(cv, "Which bars can you cross out?", 960, 860, 54, YEL, b*ease(t, g), "Bold", "c")
        c = a*end; box(cv, 140, 270, 1000, 562, PANEL, c, 24, DIM); text(cv, "Coming next", 640, 530, 44, MUTE, c, "Bold", "c"); text(cv, "Zero-Force Members", 640, 605, 60, INK, c, "Bold", "c"); cv.drawCircle(1500, 480, 150, fill(PANEL, c)); text(cv, "Subscribe", 1500, 494, 44, MUTE, c, "Bold", "c")
        text(cv, "Stuck on a statics topic?", 1500, 730, 44, INK, c, "Bold", "c"); text(cv, "Tell me in the comments", 1500, 790, 40, YEL, c, "SemiBold", "c")
def draw(cv, t):
    for s in (hook, idea, recipe, ex1, slips, ex2, when, practice, recap): s(cv, t)
    u = t/S.total; cv.drawRect(skia.Rect.MakeXYWH(0, H-8, W*u, 8), fill(YEL, .85))
if __name__ == "__main__": main("sections", draw, S.total)
