"""YouTube Short (vertical) for lesson 2. python3 lessons/sections_short/animate.py -> output/sections_short.mp4"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../../engine")
import draw as D
D.W, D.H = 1080, 1920
from truss import *
from shorts import *
S = Cues("sections_short"); CAPS = captions(S)
J = {c: (4*i, 0) for i, c in enumerate("ABCDEFG")} | {c: (4*i+4, 3) for i, c in enumerate("HIJKL")}; M = "AB BC CD DE EF FG AH HI IJ JK KL GL BH CI DJ EK FL CH DI DK EL".split()
JR = {j: J[j] for j in "EFGKL"}; MR = "EF FG KL GL EK FL EL".split()
def draw(cv, t):
    e1, s2, s3, s4, s5, s6 = S.end("s1"), S("s2"), S("s3"), S("s4"), S("s5"), S("s6"); c = S("s2", .72)
    title(cv, 1-ease(t, s2-.1, .25), "Is the yellow bar", "PULLED or PUSHED?"); title(cv, win(t, s2, c, .3), "PUSHED", "with 48 kN", RED); title(cv, win(t, c, s4, .3), "Prove it", "with ONE cut"); title(cv, win(t, s4, s5, .3), "These two bars", "drop out"); title(cv, win(t, s5, s6, .3), "Two forces left.", "Balance them"); title(cv, ease(t, s6, .3), "The Method", "of Sections")
    z = ease(t, S("s3", .42), .9); sp = ease(t, S("s3", .05), .5); k = 37+25*z; org = ((540-12*37)*(1-z)+(205-12*62)*z, 780+70*z); f0 = S("s3", .42)+1; col_ = win(t, s2, s3, .3)
    if t < f0:
        pu = .72+.28*math.sin(t*5); P = truss(cv, t, J, M, org, k, 1, "AG", {}, dict(JK=pu), (14, 24*sp*(1-z)) if t > c else None, False, w=12+4*z, left=(1-.7*sp)*(1-z))
        if col_ > 0 and t < s3: line(cv, P["J"], P["K"], RED, 14, col_); dot(cv, P["J"], 14, INK); dot(cv, P["K"], 14, INK); dot(cv, P["J"], 7, BG); dot(cv, P["K"], 7, BG)
        x = org[0]+14*k; pill(cv, "?" if t < s2 else "48", x, org[1]-3*k-62, 48, YEL if t < s2 else RED, 1-ease(t, s3, .3)); l = (1-.7*sp)*(1-z)
        for j in "BC": load(cv, P[j], "24", l, 70, 38, g=1)
        cutline(cv, x, org[1]-3*k-30, org[1]+70, ease(t, c, .4), 1-z, 8)
    else: P = truss(cv, t, JR, MR, org, k, 1, "-G", names=False, w=16)
    a = ease(t, S("s3", .62)); react(cv, P["G"], "12", a*(z > 0), 85, 48, False)
    if t >= f0:
        K, E = P["K"], P["E"]; Dp = (org[0]+12*k, org[1]); dm = 1-.75*ease(t, S("s4", .75)); fin = 1-ease(t, s6, .3)
        q = ease(t, S("s4", .3))*(1-ease(t, s5, .3)); line(cv, K, Dp, YEL, 6, q, [12, 16]); line(cv, E, Dp, YEL, 6, q, [12, 16])
        force(cv, t, K, (-4, 3), "", f0, dm, c=GREY, L=135); force(cv, t, E, (-1, 0), "", f0+.15, dm, c=GREY, L=125)
        arrow(cv, (K[0]-190, K[1]), (K[0]-24, K[1]), YEL if t < S("s5", .85) else RED, ease(t, f0, .4), 1, 16, 48); text(cv, "?" if t < S("s5", .85) else "48", K[0]-215, K[1]+18, 54, YEL if t < S("s5", .85) else RED, ease(t, f0), "Bold", "r")
        pivot(cv, t, Dp, ease(t, S("s4", .35)), 36)
        q = ease(t, S("s5", .22)); lever(cv, (Dp[0], 1050), (P["G"][0], 1050), "12 m", q, (0, -18), size=44); q = ease(t, S("s5", .5)); lever(cv, (Dp[0]-70, Dp[1]), (Dp[0]-70, K[1]), "3 m", q*fin, (-58, 40), size=40)
        for tt, s, w0, w1, cc in ((S("s5", .22), "12 × 12", S("s5", .22), S("s5", .55), INK), (0, "12 × 12 = bar × 3", S("s5", .5), S("s5", .72), INK), (0, "12 × 12 ÷ 3 = 48 kN", S("s5", .72), s6, RED)): text(cv, s, X, 1220, 72, cc, win(t, w0, w1, .25), "Bold", "c")
    countdown(cv, t, e1, s2)
    a = ease(t, s6, .3)
    if a > 0: box(cv, 170, 1110, 740, 220, YEL, a, 30); text(cv, "FULL LESSON", X, 1205, 78, BG, a, "Bold", "c"); text(cv, "linked below", X, 1282, 54, BG, a, "Bold", "c")
    show(cv, t, CAPS)
if __name__ == "__main__": main("sections_short", draw, S.total)
