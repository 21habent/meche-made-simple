"""YouTube Short (vertical) for lesson 3. python3 lessons/zero_force_short/animate.py -> output/zero_force_short.mp4"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../../engine")
import draw as D
D.W, D.H = 1080, 1920
from truss import *
from shorts import *
S = Cues("zero_force_short"); CAPS = captions(S)
J = {c: (4*i, 0) for i, c in enumerate("ABCDE")} | dict(F=(4, 3), G=(8, 6), H=(12, 3)); M = "AB BC CD DE AF FG GH EH BF CG DH CF CH".split()
def draw(cv, t):
    e1, s2, s3, s4, s5, s6 = S.end("s1"), S("s2"), S("s3"), S("s4"), S("s5"), S("s6")
    title(cv, 1-ease(t, s2-.1, .25), "Is the yellow bar", "ZERO?"); title(cv, win(t, s2, s3, .3), "Said yes?", "It's a trap", RED); title(cv, win(t, s3, s4, .3), "It looks like", "the 3-bar rule"); title(cv, win(t, s4, s5, .3), "But this joint", "has a LOAD", RED); title(cv, win(t, s5, s6, .3), "It carries", "all 18 kN", BLUE); title(cv, ease(t, s6, .3), "Zero-Force", "Members")
    x = S("s3", .3); sv = {m: (x+.15*i, 0) for i, m in enumerate(("CF", "CH", "BF", "DH"))}
    if t > S("s5", .75): sv["CG"] = (S("s5", .75), 18)
    k = 55; org = (540-8*k, 960); pu = .75+.25*math.sin(t*5); P = truss(cv, t, J, M, org, k, 1, "AE", sv, dict(CG=pu), names=False, w=16, size=38)
    a = win(t, S("s3", .68), s4, .3); [line(cv, P[p], P[q], BLUE, 22, a) for p, q in ("BC", "CD")]; [(dot(cv, P[j], 15, INK, a), dot(cv, P[j], 7, BG, a)) for j in "BCD"]
    load(cv, P["C"], "18 kN", 1, 105, 46); a = win(t, S("s3", .45), s6, .3); pivot(cv, t, P["C"], a, 42)
    if s4 < t < s6: b = win(t, s4, s6, .3); r = 6*math.sin(t*6); cv.drawRoundRect(skia.Rect.MakeXYWH(480-r, 975-r, 260+2*r, 145+2*r), 24, 24, stroke(RED, 9, b*(t < s5)))
    text(cv, "Rule: 3 bars, 2 in line = 0", X, 1250, 60, YEL, win(t, S("s3", .68), s4, .3), "Bold", "c"); text(cv, "Only on an EMPTY joint", X, 1250, 66, RED, win(t, S("s4", .15), s5, .3), "Bold", "c"); text(cv, "Pulled with 18 kN (tension)", X, 1250, 60, BLUE, win(t, S("s5", .6), s6, .3), "Bold", "c")
    countdown(cv, t, e1, s2, 1265)
    a = ease(t, s6, .3)
    if a > 0: box(cv, 170, 1150, 740, 220, YEL, a, 30); text(cv, "FULL LESSON", X, 1245, 78, BG, a, "Bold", "c"); text(cv, "linked below", X, 1322, 54, BG, a, "Bold", "c")
    show(cv, t, CAPS)
if __name__ == "__main__": main("zero_force_short", draw, S.total)
