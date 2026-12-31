"""Beam drawing shared by lessons: beams, supports, loads, reactions, spread loads, walking person, working-out cards."""
from truss import *
TH = 34   # beam thickness
def beam(cv, x0, L, k, y, a, c=GREY): box(cv, x0, y-TH/2, L*k, TH, c, a, 8)
def support(cv, x, y, a, roller=False, held=0, c=MUTE):
    s = 30; y += TH/2; T = skia.Path(); T.moveTo(x, y+2); T.lineTo(x-s, y+s*1.6); T.lineTo(x+s, y+s*1.6); T.close(); cv.drawPath(T, stroke(c, 6, a)); yy = y+s*1.6+4
    if roller: [dot(cv, (x+d, yy+9), 8, c, a) for d in (-17, 17)]; yy += 20
    line(cv, (x-s*1.5, yy), (x+s*1.5, yy), c, 6, a); [line(cv, (x+d, yy+3), (x+d-10, yy+14), c, 4, a) for d in (-34, -12, 10, 32)]
def down(cv, x, y, s, a, L=130, c=GREEN, size=42, g=1, side="r", w=13):
    arrow(cv, (x, y-TH/2-8-L), (x, y-TH/2-8), c, g, a, w, 40); text(cv, s, x+(24 if side == "r" else -24), y-TH/2-L+22, size, c, a*g, "Bold", "l" if side == "r" else "r")
def up(cv, x, y, s, a, c=GREEN, size=42, g=1, L=80, side="r", flip=0):
    """reaction under a support; flip 0..1 turns it into a pull downwards"""
    y0 = y+112; p, q = (x, y0+L), (x, y0)
    if flip < .5: arrow(cv, p, q, c, g*(1-2*flip), a, 13, 40)
    else: arrow(cv, q, p, c, g*(2*flip-1), a, 13, 40)
    text(cv, s, x+(28 if side == "r" else -28), y0+L*.72, size, c, a*g, "Bold", "l" if side == "r" else "r")
def spread(cv, x1, x2, y, s, a, g=1, h=75, c=GREEN, size=42, n=9):
    if a*g <= .004: return
    yb = y-TH/2-8; box(cv, x1, yb-h, x2-x1, h, c, .14*a*g, 0); line(cv, (x1, yb-h), (x1+(x2-x1)*g, yb-h), c, 6, a)
    for i in range(n): x = x1+(x2-x1)*i/(n-1); arrow(cv, (x, yb-h), (x, yb), c, ease(g, .8*i/n, .3), a, 7, 24)
    text(cv, s, (x1+x2)/2, yb-h-22, size, c, a*g, "Bold", "c")
def dim(cv, xa, xb, y, s, a, c=INK, size=36, g=1): lever(cv, (xa, y), (xa+(xb-xa)*g, y), s if g > .6 else "", a, (0, -16), c, size)
def person(cv, x, y, a, c=YEL, walk=0, z=1.0, lean=0):
    """feet at (x, y); walk is a running phase, 0 when standing"""
    s = math.sin(walk) if walk else .4; q = lambda dx, dy: (x+dx*z, y+dy*z)
    for k in (s, -s): line(cv, q(0, -120), q(36*k, -4), c, 20*z, a)
    line(cv, q(0, -125), q(lean, -205), c, 46*z, a); line(cv, q(lean, -205), q(-32*s+lean-8, -135), c, 15*z, a); line(cv, q(lean, -205), q(32*s+lean+8, -135), c, 15*z, a); dot(cv, q(lean*1.4, -272), 32*z, c, a)
def turn(cv, c, r, a, col_, cw=True, g=1, w=10):
    """curved arrow around c"""
    if a*g <= .004: return
    s0, sw = (-150, 120*g) if cw else (-30, -120*g); cv.drawArc(skia.Rect.MakeXYWH(c[0]-r, c[1]-r, 2*r, 2*r), s0, sw, False, stroke(col_, w, a)); e = math.radians(s0+sw); p = (c[0]+r*math.cos(e), c[1]+r*math.sin(e)); d = 1 if cw else -1; u = (-math.sin(e)*d, math.cos(e)*d); P = skia.Path(); h = 34
    P.moveTo(p[0]+u[0]*h*.8, p[1]+u[1]*h*.8); P.lineTo(p[0]-u[1]*h*.55, p[1]+u[0]*h*.55); P.lineTo(p[0]+u[1]*h*.55, p[1]-u[0]*h*.55); P.close(); cv.drawPath(P, fill(col_, a))
def card(cv, t, x, y, w, h, head, L, a, edge=None):
    """panel with a title and lines of working: (time, text, colour)"""
    if a <= .004: return
    box(cv, x, y, w, h, PANEL, a, 18, edge); text(cv, head, x+40, y+66, 42, YEL, a, "Bold"); yy = y+136
    for tt, s, c in L: e = ease(t, tt, .35); z = min(46, 46*(w-80)/width(s, 46, "Bold")); text(cv, s, x+40+18*(1-e), yy, z, c, a*e, "Bold"); yy += 66
def note(cv, t, L, y=985, size=46):
    for t0, t1, s, c in L: text(cv, s, 960, y, min(size, size*1740/width(s, size, "Bold")), c, win(t, t0, t1, .3), "Bold", "c")
