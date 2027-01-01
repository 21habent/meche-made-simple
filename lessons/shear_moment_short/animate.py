"""YouTube Short (vertical) for lesson 5. python3 lessons/shear_moment_short/animate.py -> output/shear_moment_short.mp4"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../../engine")
import draw as D
D.W, D.H = 1080, 1920
from diagram import *
from shorts import *
S = Cues("shear_moment_short"); CAPS = captions(S); C = Case(8, U=[(4, 0, 4)])
def draw(cv, t):
    e1, s2, s3, s4, s5, s6 = S.end("s1"), S("s2"), S("s3"), S("s4"), S("s5"), S("s6")
    title(cv, 1-ease(t, s2-.1, .25), "Where does it", "bend the MOST?"); title(cv, win(t, s2, s3, .3), "The answer:", "B"); title(cv, win(t, s3, s4, .3), "A and C", "look right", RED); title(cv, win(t, s4, s5, .3), "Follow", "the forces", GREEN); title(cv, win(t, s5, s6, .3), "Hits zero", "at B"); title(cv, ease(t, s6, .3), "Shear Force", "Diagrams")
    k, x0, y = 105, 120, 690; X = lambda m: x0+m*k; sag = 34*ease(t, s2, .6)*(1-ease(t, s4, .5)); n = 60
    P = skia.Path(); P.moveTo(X(0), y); [P.lineTo(X(8*i/n), y+sag*math.sin(math.pi*(i/n)**.9)) for i in range(1, n+1)]; spread(cv, X(0), X(4), y+sag*.35, "4 kN/m", 1, 1, 120, size=56, n=7); cv.drawPath(P, stroke(GREY, TH, 1)); support(cv, X(0), y, 1); support(cv, X(8), y, 1, True)
    hit = ease(t, s2, .3)
    for m, s, f in ((2, "A", .05), (3, "B", 0), (4, "C", .3)):
        bad = s != "B"; c = YEL if not bad else mix(YEL, RED, ease(t, S("s3", f))); pulse = 5*math.sin(t*6)*(1-hit if bad else 1); a = 1-.6*ease(t, s4)*bad; yy = y+150; r = 44+pulse+(12*hit if not bad else 0); line(cv, (X(m), y+24+sag*.9), (X(m), yy-r), c, 6, a, [9, 10]); cv.drawCircle(X(m), yy, r, fill(c if not bad or t < s3 else BG, a)); cv.drawCircle(X(m), yy, r, stroke(c, 6, a)); text(cv, s, X(m), yy+20, 56, BG if not bad or t < s3 else c, a, "Bold", "c")
    up(cv, X(0), y, "12 kN", ease(t, s4, .3), GREEN, 48, 1, 90); up(cv, X(8), y, "4 kN", ease(t, s4, .3), GREEN, 48, 1, 90, "l")
    text(cv, "A: middle of the load", 540, 1060, 58, INK, win(t, S("s3", .03), s4, .3), "Bold", "c"); text(cv, "C: middle of the beam", 540, 1150, 58, INK, win(t, S("s3", .3), s4, .3), "Bold", "c"); text(cv, "Both wrong", 540, 1265, 76, RED, win(t, S("s3", .8), s4, .3), "Bold", "c")
    a = ease(t, s4, .3)*(1-ease(t, s6-.1, .25)); b, vs = 1180, 10; xp = prog(t, [(S("s4", .5), 0), (S("s4", .6), .02), (S("s5", .3), 3), (S("s5", .55), 3.02), (S("s5", .95), 8)])
    if a > 0:
        line(cv, (X(0), b), (X(8), b), MUTE, 5, a); text(cv, "shear", X(8), b-30, 46, GREEN, a, "Bold", "r")
        if t > S("s4", .5): outline(cv, C.v, X, b, vs, xp, GREEN, a, 12); text(cv, "12", X(0)+20, b-135, 54, GREEN, a, "Bold")
        g = a*ease(t, S("s5", .3), .3); line(cv, (X(3), y+205), (X(3), b), YEL, 7, g, [14, 12]); dot(cv, (X(3), b), 20+4*math.sin(t*7), YEL, g); text(cv, "0", X(3)+36, b-26, 72, YEL, g, "Bold"); text(cv, "3 m", X(1.5), b+66, 50, INK, g, "Bold", "c")
    text(cv, "= the biggest bending moment", 540, 1345, 54, YEL, win(t, S("s5", .5), s6, .3), "Bold", "c")
    countdown(cv, t, e1, s2, 1180)
    a = ease(t, s6, .3)
    if a > 0: box(cv, 170, 1080, 740, 210, YEL, a, 30); text(cv, "FULL LESSON", 540, 1172, 78, BG, a, "Bold", "c"); text(cv, "linked below", 540, 1248, 54, BG, a, "Bold", "c")
    show(cv, t, CAPS)
if __name__ == "__main__": main("shear_moment_short", draw, S.total)
