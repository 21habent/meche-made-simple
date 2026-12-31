"""YouTube Short (vertical) for lesson 4. python3 lessons/beam_reactions_short/animate.py -> output/beam_reactions_short.mp4"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../../engine")
import draw as D
D.W, D.H = 1080, 1920
from beam import *
from shorts import *
S = Cues("beam_reactions_short"); CAPS = captions(S)
def draw(cv, t):
    e1, s2, s3, s4, s5, s6 = S.end("s1"), S("s2"), S("s3"), S("s4"), S("s5"), S("s6")
    title(cv, 1-ease(t, s2-.1, .25), "Left support:", "UP or DOWN?"); title(cv, win(t, s2, s3, .3), "It's pulling", "DOWN", RED); title(cv, win(t, s3, s4, .3), "Think of", "a seesaw"); title(cv, win(t, s4, s5, .3), "The left end", "wants to lift", RED); title(cv, win(t, s5, s6, .3), "10 kN load,", "15 kN support", GREEN); title(cv, ease(t, s6, .3), "Beam", "Reactions")
    k, x0, y = 135, 135, 880; X = lambda m: x0+m*k; tip = 5*win(t, S("s3", .55), s4+.2, .6)
    support(cv, X(0), y, 1); support(cv, X(4), y, 1, True); cv.save(); cv.rotate(tip, X(4), y); beam(cv, x0-20, 6, k+7, y, 1); down(cv, X(6), y, "10 kN", 1, 210, size=60, side="l", w=18); cv.restore()
    pu = .6+.4*math.sin(t*6); q = 1-ease(t, s2, .2); cv.drawCircle(X(0), y+45, 105, stroke(YEL, 9, q*pu)); text(cv, "?", X(0)+165, y+120, 120, YEL, q, "Bold", "c")
    g = ease(t, s2, .4); up(cv, X(0), y, "5 kN" if t > S("s4", .7) else "", 1, YEL, 60, g, 130, flip=1); up(cv, X(4), y, "15 kN" if t > S("s5", .85) else "", 1, GREEN, 60, ease(t, S("s5", .1)), 130, side="r")
    text(cv, "10 + 5 = 15", 540, 1290, 84, INK, win(t, S("s5", .45), s6, .3), "Bold", "c")
    q = win(t, S("s4", .1), s6, .3); dim(cv, X(0), X(4), 1190, "4 m", q, size=46); dim(cv, X(4), X(6), 1190, "2 m", q, size=46)
    countdown(cv, t, e1, s2, 1265)
    a = ease(t, s6, .3)
    if a > 0: box(cv, 170, 1170, 740, 210, YEL, a, 30); text(cv, "FULL LESSON", 540, 1262, 78, BG, a, "Bold", "c"); text(cv, "linked below", 540, 1338, 54, BG, a, "Bold", "c")
    show(cv, t, CAPS)
if __name__ == "__main__": main("beam_reactions_short", draw, S.total)
