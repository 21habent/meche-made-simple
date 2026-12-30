"""Lesson 3: zero-force members.
python3 lessons/zero_force/animate.py            -> output/zero_force.mp4
python3 lessons/zero_force/animate.py still 60   -> one picture at 60 s"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../engine"))
from truss import *
S = Cues("zero_force")
JR = {c: (4*i, 0) for i, c in enumerate("ABCDEFG")} | dict(H=(4, 3), I=(8, 6), J=(12, 9), K=(16, 6), L=(20, 3)); MR = "AB BC CD DE EF FG AH HI IJ JK KL GL BH CI DJ EK FL CH DI DK EL".split()
JF = {c: (4*i, 0) for i, c in enumerate("ABCDE")} | {c: (4*i, 3) for i, c in enumerate("FGHIJ")}; MF = "AB BC CD DE FG GH HI IJ AF BG CH DI EJ AG CG CI EI".split()
NAMES = {**{c: (-50, 56) for c in "BCDEF"}, "A": (-56, 8), "G": (56, 8), "H": (-52, -28), "I": (-52, -28), "J": (-54, 0), "K": (52, -28), "L": (52, -28)}
def names(cv, P, off, a, size=36):
    for j, (dx, dy) in off.items(): text(cv, j, P[j][0]+dx, P[j][1]+dy, size, YEL, a, "Bold", "c")
def peak(cv, p, s, a, L=100, size=36):
    x, y = p; arrow(cv, (x, y-22-L), (x, y-22), GREEN, a, a, 11, 34); text(cv, s, x+26, y-L+8, size, GREEN, a, "Bold")
def glow(cv, P, bars, c, a, w=20):
    for m in bars: line(cv, P[m[0]], P[m[1]], c, w, a)
    for j in {j for m in bars for j in m}: dot(cv, P[j], 14, INK, a); dot(cv, P[j], 7, BG, a)
def note(cv, t, L, y=985, size=46):
    """one centred line at a time: (start, end, text, colour)"""
    for t0, t1, s, c in L: text(cv, s, 960, y, min(size, size*1740/width(s, size, "Bold")), c, win(t, t0, t1, .3), "Bold", "c")
def counter(cv, t, times, total, a):
    n = sum(t >= x for x in times); last = max([x for x in times if t >= x], default=-9); z = 1+.18*(1-ease(t, last, .4))*(n > 0)
    text(cv, str(n), 1640, 150, 110*z, YEL if n else MUTE, a, "Bold", "r"); text(cv, f"of {total}", 1660, 128, 38, MUTE, a, "SemiBold"); text(cv, "crossed out", 1660, 168, 30, MUTE, a, "SemiBold")
# ---------------------------------------------------------------- scenes
RK, RO = 56, (960-12*56, 830)
def hook(cv, t):
    a = 1-ease(t, S("k1")-.5, .4)
    if a <= 0: return
    order = "BH FL CH EL CI EK DI DK DJ".split(); sv = {m: (S("h2", .15)+.42*i, 0) for i, m in enumerate(order)}
    P = truss(cv, t, JR, MR, RO, RK, a, "AG", sv, names=False, w=15, size=34); peak(cv, P["J"], "24 kN", a); counter(cv, t, [v[0] for v in sv.values()], 21, a*ease(t, S("h2")-.2))
    note(cv, t, [(-1, S("h1", .55), "21 bars", INK), (S("h1", .55), S("h2")-.1, "9 of them carry nothing", YEL), (S("h2"), S("h3")-.1, "No equations. One leads to the next.", INK), (S("h3"), 1e9, "2 rules  +  1 check", YEL)], 990, 64)
def person(cv, x, y, c, a, lean=0):
    dot(cv, (x+lean*.35, y-92), 30, c, a); line(cv, (x+lean*.25, y-40), (x-lean*.2, y+30), c, 46, a); line(cv, (x-lean*.2, y+30), (x-lean*.6-16, y+105), c, 18, a); line(cv, (x-lean*.2, y+30), (x-lean*.6+26, y+105), c, 18, a)
def ring(cv, t):
    a = win(t, S("k1")-.1, S("r1")-.1)
    if a <= 0: return
    heading(cv, "Why some bars carry nothing", a); y = 640; mv = S("k3", .38); back = S("k3", .8)
    d = 90*ease(t, mv, 1.0)*(1-ease(t, back, .6)); c = (960+d*.5, y-d); g = a*(1-ease(t, S("k4", .1), .5)); p3 = g*ease(t, S("k3", .05))*(1-.75*ease(t, back, .5))
    line(cv, c, (380, y), BLUE, 12, g*ease(t, S("k2")-.2)); line(cv, c, (1540, y), BLUE, 12, g*ease(t, S("k2")-.2)); top = (1225, 330)
    line(cv, c, top, YEL, 12, p3, [2, 26] if t > back else None)
    person(cv, 330, y+20, BLUE, g*ease(t, S("k2")-.2), -40); person(cv, 1590, y+20, BLUE, g*ease(t, S("k2")-.2), 40); person(cv, 1275, 340, YEL, p3, 40)
    if g > 0: cv.drawCircle(*c, 38, stroke(INK, 14, g))
    text(cv, "0", 1110, 420, 90, YEL, g*ease(t, back), "Bold", "c")
    note(cv, t, [(S("k1", .5), S("k2")-.1, "A ring with ropes tied to it", INK), (S("k2", .45), S("k3")-.1, "Equal pulls along one line: the ring stays put", BLUE), (S("k3", .28), back, "Nobody pulls back, so the ring moves", YEL), (back, S("k4")-.1, "To stay still, the third pull must be zero", YEL)], 960, 50)
    b = a*ease(t, S("k4", .1), .5)
    if b > 0:
        j = (960, 620); [line(cv, j, q, GREY, 30, b) for q in ((420, 620), (1500, 620))]; line(cv, j, (1240, 310), YEL, 30, b, [3, 44]); dot(cv, j, 40, INK, b); dot(cv, j, 20, BG, b)
        text(cv, "0", 1040, 430, 90, YEL, b, "Bold", "c"); text(cv, "joint = ring", 960, 730, 42, INK, b, "SemiBold", "c"); text(cv, "bar = rope", 600, 575, 42, MUTE, b, "SemiBold", "c"); note(cv, t, [(S("k4", .25), S("r1")-.1, "Same idea at a truss joint", INK)], 960, 50)
def star(cv, c, bars, a, w=26):
    for ang, l, col_, z in bars: r = math.radians(ang); line(cv, c, (c[0]+l*math.cos(r), c[1]-l*math.sin(r)), mix(col_, DIM, z), w, a, [3, 40] if z > .5 else None)
    dot(cv, c, 32, INK, a); dot(cv, c, 16, BG, a)
def rules(cv, t):
    a = win(t, S("r1")-.1, S("r4")-.1)
    if a > 0:
        heading(cv, "2 rules and 1 check", a); chk = ease(t, S("r3")-.1)
        for x, ts, n, z, s in ((90, S("r1"), "Rule 1", ease(t, S("r1", .85)), "3 bars, 2 in line: the third is zero"), (980, S("r2"), "Rule 2", ease(t, S("r2", .88)), "2 bars, not in line: both are zero")):
            b = a*ease(t, ts); box(cv, x, 180, 850, 560, PANEL, b); text(cv, n, x+45, 260, 52, YEL, b, "Bold"); text(cv, s, x+425, 690, 42, INK, b, "Bold", "c"); c = (x+425, 510)
            if n == "Rule 1": star(cv, c, [(0, 290, mix(GREY, BLUE, ease(t, S("r1", .45))), 0), (180, 290, mix(GREY, BLUE, ease(t, S("r1", .45))), 0), (55, 250, YEL, z)], b); text(cv, "0", x+640, 340, 84, YEL, b*z, "Bold", "c")
            else: star(cv, (c[0]-120, c[1]), [(0, 300, YEL, z), (55, 260, YEL, z)], b); text(cv, "0", x+570, 340, 84, YEL, b*z, "Bold", "c"); text(cv, "0", x+680, 525, 84, YEL, b*z, "Bold", "c")
        box(cv, 90, 780, 1740, 200, PANEL, a*chk, 18, GREEN); text(cv, "The check: is the joint empty?", 960, 860, 54, GREEN, a*chk, "Bold", "c"); text(cv, "No load.   No support.", 960, 935, 46, INK, a*ease(t, S("r3", .7)), "SemiBold", "c")
    a = win(t, S("r4")-.1, S("a1")-.1)
    if a > 0:
        heading(cv, "The chain reaction", a); g = S("r4", .3); z2 = S("r4", .82); k = 105; o = (330, 760); J = dict(A=(0, 0), B=(4, 0), C=(8, 0), D=(12, 0), H=(4, 3), I=(8, 6)); z = ease(t, g)
        P = truss(cv, t, J, "AB BC CD AH HI BH CH CI".split(), o, k, a, "", dict(BH=(g, 0), CH=(z2, 0)), names=False, w=18, size=44); pivot(cv, t, P["B"], a*(1-ease(t, S("r4", .6))), 40); pivot(cv, t, P["H"], a*ease(t, S("r4", .62)), 40)
        text(cv, "Once a bar is zero, act as if it isn't there", 960, 960, 50, YEL, a*ease(t, S("r4", .35)), "Bold", "c")
Z1 = dict(BH=S("a2", .88), CH=S("a3", .88), CI=S("a4", .85), DI=S("a5", .5), FL=S("a6", .58), EL=S("a6", .7), EK=S("a6", .82), DK=S("a6", .94), DJ=S("a7", .85))
def roof(cv, t):
    a = win(t, S("a1")-.1, S("c1")-.1)
    if a > 0:
        heading(cv, "The roof truss", a); P = truss(cv, t, JR, MR, RO, RK, a, "AG", {m: (v, 0) for m, v in Z1.items()}, names=False, w=13, size=30); peak(cv, P["J"], "24 kN", a); counter(cv, t, Z1.values(), 21, a)
        for s, j, inl, m, f in (("a2", "B", ("AB", "BC"), "BH", .28), ("a3", "H", ("AH", "HI"), "CH", .5), ("a4", "C", ("BC", "CD"), "CI", .4), ("a5", "I", ("HI", "IJ"), "DI", .2), ("a7", "D", ("CD", "DE"), "DJ", .45)):
            e = S.end(s)+.35; glow(cv, P, inl, BLUE, a*win(t, S(s, f), e, .3)); q = a*win(t, S(s, f), Z1[m], .3); glow(cv, P, (m,), YEL, q); pivot(cv, t, P[j], a*win(t, S(s)-.2 if s != "a2" else S("a1", .7), e, .3), 34)
        o = ease(t, S("a8", .55), .5); glow(cv, P, "AB BC CD DE EF FG AH HI IJ JK KL GL".split(), INK, a*o, 16); names(cv, P, NAMES, a)
        note(cv, t, [(S("a1", .6), S("a2")-.1, "Start at joint B", INK), (S("a2"), S("a3")-.1, "AB and BC in line, joint empty:  BH = 0", INK), (S("a3"), S("a4")-.1, "BH is gone. AH and HI in line:  CH = 0", INK), (S("a4"), S("a5")-.1, "CH is gone. BC and CD in line:  CI = 0", INK), (S("a5"), S("a6")-.1, "CI is gone. HI and IJ in line:  DI = 0", INK), (S("a6"), S("a7")-.1, "Mirror image:  FL, EL, EK, DK = 0", INK), (S("a7"), S("a8")-.1, "DI and DK are gone. CD and DE in line:  DJ = 0", INK), (S("a8"), 1e9, "9 of 21 bars, crossed out", YEL)])
    a = win(t, S("c1")-.1, S("b1")-.1)
    if a > 0:
        heading(cv, "Move the load", a); m = S("c1", .72); w = S("c2", .72); sv = {k: (0, 0) for k in Z1}; g = ease(t, m, .5)
        if t > S("c2", .4): sv["DJ"] = (w, 24)
        P = truss(cv, t, JR, MR, RO, RK, a, "AG", sv, names=False, w=13, size=30); peak(cv, P["J"], "24 kN", a*(1-ease(t, S("c1", .42), .4))); load(cv, P["D"], "24 kN", a*g, 70, 36); names(cv, P, NAMES, a); pivot(cv, t, P["D"], a*win(t, S("c2", .22), S("b1")), 36); counter(cv, t, [0]*8+([0] if t < S("c2", .4) else []), 21, a); key(cv, a*ease(t, w), 90, 180)
        note(cv, t, [(S("c1", .5), S("c2")-.1, "Same truss, but the load hangs from D", INK), (S("c2", .02), S("c2", .24), "8 are still zero", INK), (S("c2", .24), w, "Joint D isn't empty, so rule 1 doesn't work there", RED), (w, 1e9, "DJ carries all 24 kN, in tension", BLUE)], 1010)
ZF = dict(AF=S("b3", .78), FG=S("b3", .9), IJ=S("b4", .55), EJ=S("b4", .75), BG=S("b5", .45), DI=S("b5", .9), CH=S("b6", .94))
NF = {**{c: (-50, 56) for c in "BCD"}, "A": (-56, 8), "E": (56, 8), **{c: (0, -50) for c in "FGHIJ"}}
def flat(cv, t):
    a = win(t, S("b1")-.1, S("y1")-.1)
    if a <= 0: return
    heading(cv, "Cross out first, then solve", a); k = 84; o = (960-8*k, 545); hi = ease(t, S("b1", .85))*a; sv = {m: (v, 0) for m, v in ZF.items()}; ans = S("b9", .85); sv["AG"] = (ans, -20)
    P = truss(cv, t, JF, MF, o, k, a, "AE", sv, dict(AG=ease(t, S("b1", .85))), names=False, w=14, size=32); load(cv, P["C"], "24 kN", a*ease(t, S("b1", .5)), 75, 36); names(cv, P, NF, a); counter(cv, t, ZF.values(), 17, a*ease(t, S("b3")-.2))
    glow(cv, P, ("AB", "AF", "AG"), YEL, a*win(t, S("b2", .28), S("b3")-.1, .3), 18)
    foc = ((("A",), S("b2", .1), S("b3")-.1), (("F",), S("b3", .15), S("b4")-.1), (("J",), S("b4", .05), S("b5")-.1), (("B",), S("b5", .12), S("b5", .52)), (("D",), S("b5", .55), S("b6")-.1), (("C",), S("b6", .15), S("b6", .45)), (("H",), S("b6", .48), S("b8")-.1), (("A",), S("b8", .4), S("y1")))
    for js, t0, t1 in foc: [pivot(cv, t, P[j], a*win(t, t0, t1, .3), 36) for j in js]
    for inl, t0, t1 in ((("AB", "BC"), S("b5", .2), S("b5", .5)), (("CD", "DE"), S("b5", .62), S("b6")-.1), (("GH", "HI"), S("b6", .65), S("b7")-.1)): glow(cv, P, inl, BLUE, a*win(t, t0, t1, .3), 18)
    Y = 760
    eqs(cv, t, [B(S("b1", .1), "Given"), N(S("b1", .2), "17 bars, 4 m panels, 3 m tall"), R(S("b1", .85), "Find the force in AG", YEL)], S("b2"), Y)
    eqs(cv, t, [B(S("b2"), "Joint A"), N(S("b2", .3), "Unknown bars: AB, AF, AG"), R(S("b2", .6), "3 unknowns, 2 equations: stuck", RED)], S("b3"), Y)
    eqs(cv, t, [B(S("b3"), "Rule 2 at the corners"), N(S("b3", .35), "F: 2 bars, not in line, empty"), R(S("b3", .78), "AF = 0 and FG = 0", INK), R(S("b4", .55), "IJ = 0 and EJ = 0", INK)], S("b5"), Y)
    eqs(cv, t, [B(S("b5"), "Rule 1 along the bottom"), R(S("b5", .4), "Joint B: BG = 0", INK), R(S("b5", .85), "Joint D: DI = 0", INK)], S("b6"), Y)
    eqs(cv, t, [B(S("b6"), "What about CH?"), N(S("b6", .22), "Bottom end, C: has a load  ✗", RED), N(S("b6", .55), "Top end, H: empty, GH and HI in line  ✓", GREEN), R(S("b6", .92), "CH = 0", INK)], S("b7"), Y)
    eqs(cv, t, [B(S("b7"), "Always try both ends of a bar", YEL, 40)], S("b8"), Y)
    eqs(cv, t, [B(S("b8"), "Joint A again"), N(S("b8", .45), "Unknown bars: AB and AG", INK), R(S("b8", .8), "2 unknowns: solve it  ✓", GREEN)], S("b9"), Y)
    eqs(cv, t, [B(S("b9"), "Up and down at A"), N(S("b9", .05), "Support: 24 ÷ 2 = 12 kN up", GREEN), N(S("b9", .3), "12 + (3/5) AG = 0"), R(ans, "AG = −20  →  20 kN compression", RED)], S("y1"), Y)
    r = a*ease(t, S("b9", .05)); [react(cv, P[j], "12", r, 65) for j in "AE"]
def why(cv, t):
    a = win(t, S("y1")-.1, S("p1")-.1)
    if a <= 0: return
    heading(cv, "Why build them at all?", a)
    b = a; box(cv, 90, 190, 850, 640, PANEL, b); text(cv, "1.  Loads move", 515, 275, 50, INK, b, "Bold", "c"); k = 28; u = (t-S("y1"))*.55; i = int(u) % 3; j = "JDJ"[i]; o = (515-12*k, 690); sv = {m: (0, 0) for m in Z1}
    if j == "D": sv["DJ"] = (0, 24)
    P = truss(cv, t, JR, MR, o, k, b, "AG", sv, names=False, w=9, size=24)
    peak(cv, P["J"], "", b, 70) if j == "J" else load(cv, P["D"], "", b, 50)
    b = a*ease(t, S("y2")-.1); box(cv, 980, 190, 850, 640, PANEL, b); text(cv, "2.  They stop buckling", 1405, 275, 50, INK, b, "Bold", "c"); q = ease(t, S("y2", .22), .9); h = ease(t, S("y2", .62), .4)
    for x, n, amp in ((1215, 1, 95*q), (1595, 2, 14*q)):
        c = b if n == 1 else b*ease(t, S("y2", .55)); pts = [(x+amp*math.sin(math.pi*n*i/40), 410+320*i/40) for i in range(41)]; p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*z) for z in pts[1:]]; cv.drawPath(p, stroke(RED, 16, c))
        for yy in (410, 730): dot(cv, (x, yy), 15, INK, c)
        arrow(cv, (x, 320), (x, 390), GREEN, q, c, 11, 32); text(cv, "bends" if n == 1 else "stays straighter", x, 795, 36, RED if n == 1 else GREEN, c*ease(t, S("y2", .4 if n == 1 else .75)), "Bold", "c")
        if n == 2: line(cv, (x, 570), (x+150, 570), YEL, 12, c*h, [2, 22]); dot(cv, (x, 570), 12, INK, c*h); text(cv, "0", x+165, 548, 44, YEL, c*h, "Bold", "c")
    text(cv, "Cross them out on paper, never in real life", 960, 945, 52, YEL, a*ease(t, S("y3")), "Bold", "c")
ZP = dict(BH=S("p3", .22), CH=S("p3", .42), FL=S("p4", .4), EL=S("p4", .48), EK=S("p4", .55), DK=S("p4", .63))
def practice(cv, t):
    a = win(t, S("p1")-.1, S("q1")-.1)
    if a <= 0: return
    heading(cv, "Your turn", a); r = S("p3"); P = truss(cv, t, JR, MR, RO, RK, a, "AG", {m: (v, 0) for m, v in ZP.items()}, names=False, w=13, size=30); load(cv, P["C"], "24 kN", a*ease(t, S("p1", .5)), 70, 36); names(cv, P, NAMES, a); counter(cv, t, ZP.values(), 21, a*ease(t, r)); pivot(cv, t, P["C"], a*ease(t, S("p3", .6))*(1-ease(t, S("p4")-.1)), 36)
    note(cv, t, [(S("p1", .65), r-.3, "How many bars are zero?", YEL), (r, S("p3", .6), "Left side:  BH = 0,  CH = 0", INK), (S("p3", .6), S("p4")-.1, "Joint C has a load, so the chain stops", RED), (S("p4"), S("p4", .8), "Right side:  FL, EL, EK, DK = 0", INK), (S("p4", .8), 1e9, "6 zero-force members", YEL)], 1010, 52)
    e = S.end("p2"); left = r-t
    if e < t < r: cv.drawArc(skia.Rect.MakeXYWH(1640, 170, 150, 150), -90, 360*left/(r-e), False, stroke(YEL, 14, a)); text(cv, str(max(1, math.ceil(left))), 1715, 268, 66, INK, a, "Bold", "c")
def recap(cv, t):
    a = win(t, S("q1")-.1, S("q2")-.1)
    if a > 0:
        heading(cv, "Recap", a)
        for i, (ts, h, s, bars) in enumerate(((S("q1", .1), "3 bars, 2 in line", "The third one is zero", [(0, 105, BLUE, 0), (180, 105, BLUE, 0), (55, 105, YEL, 1)]), (S("q1", .42), "2 bars, not in line", "Both are zero", [(0, 110, YEL, 1), (60, 110, YEL, 1)]), (S("q1", .75), "Is the joint empty?", "No load and no support, or the rules don't work", None))):
            u = a*ease(t, ts); y = 190+i*270; box(cv, 140, y, 1640, 240, PANEL, u, 18, None if bars else GREEN); text(cv, h, 520, y+110, 58, INK if bars else GREEN, u, "Bold"); text(cv, s, 520, y+175, 40, MUTE, u, "SemiBold")
            if bars: star(cv, (320, y+155), bars, u, 16)
            else: dot(cv, (320, y+95), 24, INK, u); arrow(cv, (320, y+122), (320, y+205), GREEN, 1, u, 11, 32); line(cv, (255, y+60), (385, y+200), RED, 10, u)
    a = ease(t, S("q2")-.1, .4)
    if a > 0:
        end = ease(t, S("q3"), .5); b = a*(1-end); heading(cv, "Next: beams", b); heading(cv, "Thanks for watching", a*end); x0, x1, y = 380, 1540, 560; s = 26*ease(t, S("q2", .5), .8); p = skia.Path(); p.moveTo(x0, y); [p.lineTo(x0+(x1-x0)*i/40, y+s*math.sin(math.pi*i/40)) for i in range(1, 41)]
        if b > 0:
            cv.drawPath(p, stroke(GREY, 34, b))
            for x in (x0+10, x1-10): T = skia.Path(); T.moveTo(x, y+22); T.lineTo(x-34, y+82); T.lineTo(x+34, y+82); T.close(); cv.drawPath(T, stroke(MUTE, 6, b))
            arrow(cv, (960, y-210+s), (960, y-24+s), GREEN, ease(t, S("q2", .35)), b, 16, 48)
        c = a*end; box(cv, 140, 270, 1000, 562, PANEL, c, 24, DIM); text(cv, "Coming next", 640, 530, 44, MUTE, c, "Bold", "c"); text(cv, "Beams", 640, 605, 60, INK, c, "Bold", "c"); cv.drawCircle(1500, 480, 150, fill(PANEL, c)); text(cv, "Subscribe", 1500, 494, 44, MUTE, c, "Bold", "c")
        text(cv, "Did you get 6?", 1500, 730, 44, INK, c, "Bold", "c"); text(cv, "Tell me in the comments", 1500, 790, 40, YEL, c, "SemiBold", "c")
def draw(cv, t):
    for s in (hook, ring, rules, roof, flat, why, practice, recap): s(cv, t)
    u = t/S.total; cv.drawRect(skia.Rect.MakeXYWH(0, H-8, W*u, 8), fill(YEL, .85))
if __name__ == "__main__": main("zero_force", draw, S.total)
