"""YouTube Short (vertical) for lesson 7. python3 lessons/inertia_short/animate.py -> output/inertia_short.mp4"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../../engine")
import draw as D
D.W, D.H = 1080, 1920
from section import *
from shorts import *
S = Cues("inertia_short"); CAPS = captions(S); RUL = 0xFFF2D27A
def draw(cv, t):
    e1, s2, s3, s4, s5, s6 = S.end("s1"), S("s2"), S("s3"), S("s4"), S("s5"), S("s6")
    title(cv, 1-ease(t, s2-.1, .25), "How many times", "STIFFER?"); title(cv, win(t, s2, s3, .3), "100 times", "stiffer"); title(cv, win(t, s3, s4, .3), "You only", "TURNED it"); title(cv, win(t, s4, s5, .3), "Height", "CUBED"); title(cv, win(t, s5, s6, .3), "1000 ÷ 10", "= 100"); title(cv, ease(t, s6, .3), "Stand it", "up tall")
    a = 1-ease(t, s4-.2, .3); back = ease(t, s6, .3); aa = max(a, back)
    for y, h, lab, s0, f in ((590, 10, "flat", 120, .12), (900, 100, "on its edge", 1.2, .3)):
        x, L = 170, 740; g = ease(t, S("s1", f), .5); sg = s0*g*(.85+.15*math.sin(t*5)); blocks(cv, x, y+h, L, aa, 80, 90); bent(cv, x, y, L, h, sg, RUL, aa)
        if h > 40: [line(cv, (x+L*i/30, y+6), (x+L*i/30, y+(36 if i % 5 == 0 else 20)), BG, 4, aa*.7) for i in range(1, 30)]
        arrow(cv, (540, y+sg-120), (540, y+sg-10), GREEN, 1, aa*g, 16, 46); text(cv, lab, x-20, y-60, 54, INK, aa, "Bold")
    text(cv, "30 mm × 3 mm ruler", 540, 1085, 46, MUTE, a*(1-ease(t, s2, .2)), "Bold", "c"); g = a*win(t, S("s1", .55), e1+.05, .2)
    for i, s in enumerate(("10×", "30×", "100×")): box(cv, 130+i*290, 1140, 240, 140, PANEL, a*win(t, S("s1", .62+.1*i), e1+.1, .15), 26, YEL); text(cv, s, 250+i*290, 1232, 76, YEL, a*win(t, S("s1", .62+.1*i), e1+.1, .15), "Bold", "c")
    k = ease(t, s2, .9); text(cv, f"{max(1, round(100*k))}×", 540, 1290, 210+8*math.sin(t*8)*(1-k), YEL, a*win(t, s2, S("s3", .45), .2), "Bold", "c"); b = a*ease(t, S("s3", .48), .3); box(cv, 170, 1130, 740, 200, YEL, b, 30); text(cv, "FULL LESSON", 540, 1218, 78, BG, b, "Bold", "c"); text(cv, "any beam, linked below", 540, 1290, 50, BG, b, "Bold", "c")
    a = ease(t, s4, .3)*(1-back)
    if a > 0:
        V = View(190, 880, 14); V2 = View(735, 880, 14); V.rect(cv, (0, 0, 30, 3), RUL, a, .8, 5); V2.rect(cv, (0, 0, 3, 30), RUL, a, .8, 5); V.dimy(cv, 0, 3, 0, "3", a, -26, 50); V2.dimy(cv, 0, 30, 3, "30 mm", a*ease(t, S("s4", .6)), 30, 50); V.dimx(cv, 0, 30, 0, "30 mm wide", a, 34, 46); V2.dimx(cv, 0, 3, 0, "3", a, 34, 46)
        g = win(t, S("s4", .25), s5, .3); text(cv, "width × height³", 540, 1130, 84, YEL, a*g, "Bold", "c"); text(cv, "10× taller", 540, 1250, 76, INK, a*g*ease(t, S("s4", .75)), "Bold", "c")
        for i, (f, s, c) in enumerate(((.02, "10× taller:  10³ = 1000", INK), (.38, "10× narrower:  ÷ 10", INK), (.78, "= 100× stiffer", YEL))): text(cv, s, 540, 1090+i*110, 72, c, a*ease(t, S("s5", f)), "Bold", "c")
    countdown(cv, t, e1, s2, 1262); show(cv, t, CAPS)
if __name__ == "__main__": main("inertia_short", draw, S.total)
