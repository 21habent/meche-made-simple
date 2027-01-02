"""YouTube Short (vertical) for lesson 8. python3 lessons/bending_stress_short/animate.py -> output/bending_stress_short.mp4"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../../engine")
import draw as D
D.W, D.H = 1080, 1920
from section import *
from shorts import *
S = Cues("bending_stress_short"); CAPS = captions(S); CON = 0xFF9AA5AD; CRK = [(0, 1), (-.10, .82), (.06, .66), (-.05, .5), (.08, .36), (0, .24)]
def draw(cv, t):
    e1, s2, s3, s4, s5, s6 = S.end("s1"), S("s2"), S("s3"), S("s4"), S("s5"), S("s6")
    title(cv, 1-ease(t, s2-.1, .25), "Where will it", "CRACK first?"); title(cv, win(t, s2, s3, .3), "C:", "the bottom"); title(cv, win(t, s3, s4, .3), "C:", "the bottom"); title(cv, win(t, s4, s5, .3), "Top squashed,", "bottom stretched", BLUE, 84); title(cv, win(t, s5, s6, .3), "Hates being", "STRETCHED"); title(cv, ease(t, s6, .3), "So they add", "STEEL")
    x, y, L, h = 110, 660, 860, 250; fix = ease(t, s6, .4); c = ease(t, s2, .7)*(1-fix); col4 = ease(t, s4, .5)*(1-ease(t, s5, .4)); sg = 14*ease(t, .3, 2)+26*max(c, col4)+2*math.sin(t*26)*win(t, S("s1", .2), s2, .4); blocks(cv, x, y+h, L, 1, 110, 130); bent(cv, x, y, L, h, sg, CON, 1); R = random.Random(4)
    for i in range(70): u, v = R.uniform(.02, .98), R.uniform(.08, .92); dot(cv, (x+L*u, y+h*v+sg*math.sin(math.pi*u)), R.uniform(3, 7), R.choice((0xFF7D8890, 0xFFB7C0C6)))
    if col4 > 0: [bent(cv, x, y, L, h, sg, mix(GREY, RED if i < 4 else BLUE, abs(i-4)/4), col4, i/9, (i+1)/9+.004) for i in range(9)]
    n = len(CRK)-1; P = [(x+L/2+d*h, y+h*v+sg) for d, v in CRK]
    for i in range(n):
        g = min(1, max(0, c*n-i)); p, q = P[i], P[i+1]
        if g > 0: line(cv, p, (p[0]+(q[0]-p[0])*g, p[1]+(q[1]-p[1])*g), BG, 18-2.6*i, 1-fix)
    arrow(cv, (540, y+sg-165), (540, y+sg-10), GREEN, ease(t, .2, .4), 1, 24, 62)
    for s, dx, v in (("A", 0, .15), ("B", 0, .5), ("C", 0, .86)): a = win(t, S("s1", .45+.12*"ABC".index(s)), s2+.1, .2); dot(cv, (540, y+sg+h*v), 42+3*math.sin(t*6), YEL, a); text(cv, s, 540, y+sg+h*v+19, 52, BG, a, "Bold", "c")
    b = ease(t, s2, .3)*(1-ease(t, s4-.1, .2)); yy = y+h+sg+55; arrow(cv, (490, yy), (330, yy), BLUE, 1, b, 18, 50); arrow(cv, (590, yy), (750, yy), BLUE, 1, b, 18, 50)
    b = win(t, S("s3", .05), s4, .3); box(cv, 170, 1110, 740, 200, YEL, b, 30); text(cv, "FULL LESSON", 540, 1198, 78, BG, b, "Bold", "c"); text(cv, "find the stress, linked below", 540, 1270, 48, BG, b, "Bold", "c")
    b = win(t, s4, s5, .3); text(cv, "squashed", 190, 610, 60, RED, b*ease(t, S("s4", .4)), "Bold"); text(cv, "stretched", 540, 1060, 60, BLUE, b*ease(t, S("s4", .75)), "Bold", "c")
    b = win(t, s5, s6, .3)
    for i, (lab, w, cc, f) in enumerate((("squash strength", 760, RED, .1), ("stretch strength", 76, BLUE, .6))): g = b*ease(t, S("s5", f)); yy = 1120+i*130; text(cv, lab, 160, yy, 50, INK, g, "Bold"); box(cv, 160, yy+16, w*ease(t, S("s5", f), .7)+1, 48, cc, g, 10)
    g = ease(t, S("s6", .35), .8)
    if g > 0: Q = skia.Path(); m = 40; Q.addPoly([skia.Point(x+25+(L-50)*g*i/m, y+h-36+sg*math.sin(math.pi*(25+(L-50)*g*i/m)/L)) for i in range(m+1)], False); cv.drawPath(Q, stroke(BLUE, 22, 1)); text(cv, "steel takes the stretch", 540, 1150, 66, BLUE, g, "Bold", "c")
    countdown(cv, t, e1, s2, 1200); show(cv, t, CAPS)
if __name__ == "__main__": main("bending_stress_short", draw, S.total)
