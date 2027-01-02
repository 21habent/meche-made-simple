"""YouTube Short (vertical) for lesson 6. python3 lessons/centroids_short/animate.py -> output/centroids_short.mp4"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../../engine")
import draw as D
D.W, D.H = 1080, 1920
from section import *
from shorts import *
S = Cues("centroids_short"); CAPS = captions(S); C = (3, 4); PT = dict(A=(1, 8), B=(1, 1), C=(7, 1))
def draw(cv, t):
    e1, s2, s3, s4, s5, s6 = S.end("s1"), S("s2"), S("s3"), S("s4"), S("s5"), S("s6")
    title(cv, 1-ease(t, s2-.1, .25), "Balance it on", "ONE finger"); title(cv, win(t, s2, s3, .3), "None", "of them", RED); title(cv, win(t, s3, s4, .3), "It balances", "in the AIR"); title(cv, win(t, s4, s5, .3), "Each piece", "pulls"); title(cv, win(t, s5, s6, .3), "3 across,", "4 up"); title(cv, ease(t, s6, .3), "Touching", "nothing")
    tl = Tilt(535, 760, 60); a = 1-ease(t, s4-.2, .3)
    if a > 0:
        if s2 < t < s3: u = (t-s2)/(s3-s2)*3; i = min(2, int(u)); u -= i; pin = list(PT.values())[i]; th, drop, f = 1.05*ease(u, .15, .5), 1.1*ease(u, .45, .5), 1-ease(u, .85, .14)
        else: pin, th, drop, f = C, 0, 0, 1
        tl.finger(cv, pin, a*(ease(t, s2, .1) if t < s3 else ease(t, S("s3", .1))), 300); tl.card(cv, LSH, pin, C, th, a*f, drop)
        g = a*(1-ease(t, s2, .15))
        for s, p in PT.items(): q = tl.at(*p); r = 46+5*math.sin(t*6); dot(cv, q, r, YEL, g); text(cv, s, q[0], q[1]+21, 58, BG, g, "Bold", "c")
        for p, q, s, al, dx, dy in (((0, 0), (10, 0), "10 cm", "c", 0, 78), ((0, 0), (0, 12), "12 cm", "r", -36, 0)): u, v = tl.at(*p), tl.at(*q); o = (0, 44) if al == "c" else (-26, 0); line(cv, (u[0]+o[0], u[1]+o[1]), (v[0]+o[0], v[1]+o[1]), MUTE, 5, g); text(cv, s, (u[0]+v[0])/2+dx, (u[1]+v[1])/2+dy+(20 if al == "c" else 0), 48, MUTE, g, "Bold", al)
        g = a*ease(t, S("s3", .08)); cent(cv, tl.at(*C), 38+5*math.sin(t*6), g); b = a*ease(t, S("s3", .45), .3); box(cv, 170, 1140, 740, 200, YEL, b, 30); text(cv, "FULL LESSON", 540, 1228, 78, BG, b, "Bold", "c"); text(cv, "any shape, linked below", 540, 1300, 50, BG, b, "Bold", "c")
    a = ease(t, s4, .3)
    if a > 0:
        V = View(240, 1240, 62); g = ease(t, S("s4", .15)); V.rect(cv, (0, 0, 2, 12), VIO, a, .6, 7); V.rect(cv, (2, 0, 8, 2), ORG, a, .6, 7); m, n, c = V(1, 6), V(6, 1), V(3, 4); k = a*ease(t, S("s4", .2)); k2 = a*ease(t, S("s4", .5)); text(cv, "24", *(V(1, 9)[0], V(1, 9)[1]), 70, INK, k, "Bold", "c"); text(cv, "16", V(8.4, 1)[0], V(8.4, 1)[1]+24, 70, INK, k2, "Bold", "c")
        e = ease(t, S("s4", .7), .6); w = math.sin(t*5)*(1-ease(t, S("s5", .3), .4))*.25*e; p = (c[0]+w*(m[0]-n[0])*.3, c[1]+w*(m[1]-n[1])*.3); arrow(cv, p, m, VIO, .8, a*e, 11, 38); arrow(cv, p, n, ORG, .8, a*e, 11, 38); cent(cv, p, 38, a*e)
        d = a*ease(t, S("s5", .1)); line(cv, V(3, 0), c, YEL, 6, d, [14, 12]); line(cv, V(0, 4), c, YEL, 6, d, [14, 12]); text(cv, "3 cm", V(3, 0)[0], V(3, 0)[1]+62, 54, YEL, d, "Bold", "c"); text(cv, "4 cm", V(0, 4)[0]-20, V(0, 4)[1]+18, 54, YEL, d, "Bold", "r"); V.dimx(cv, 0, 2, 12, "2 cm thick", a*ease(t, S("s5", .7)), -24, 50)
        f = a*ease(t, s6, .3); text(cv, "off the cardboard", c[0]+60, c[1]-60, 58, YEL, f, "Bold")
    countdown(cv, t, e1, s2, 1230); show(cv, t, CAPS)
if __name__ == "__main__": main("centroids_short", draw, S.total)
