"""Cross-sections and flat shapes: rectangles on a grid, centroid marker, working table. Used from lesson 6 on."""
from beam import *
VIO, ORG, CARD = 0xFFA99BFF, 0xFFFFA45C, 0xFFD9A25F
class View:
    """grid of shape units; (x0, y0) is the bottom left corner on screen, k pixels per unit"""
    def __init__(s, x0, y0, k): s.x0, s.y0, s.k = x0, y0, k
    def __call__(s, x, y): return (s.x0+x*s.k, s.y0-y*s.k)
    def rect(s, cv, r, c, a, f=.35, edge=6, dash=None):
        if a <= .004: return
        x, y, w, h = r; p = s(x, y+h); R = skia.Rect.MakeXYWH(*p, w*s.k, h*s.k); cv.drawRect(R, fill(c, f*a)); cv.drawRect(R, stroke(c, edge, a, dash))
    def poly(s, cv, pts, c, a, f=1, edge=None):
        if a <= .004: return
        P = skia.Path(); P.addPoly([skia.Point(*s(*q)) for q in pts], True); cv.drawPath(P, fill(c, f*a)); edge and cv.drawPath(P, stroke(edge, 6, a))
    def dimx(s, cv, x1, x2, y, lab, a, off=46, size=38, c=INK):
        p, q = s(x1, y), s(x2, y); yy = p[1]+off; line(cv, (p[0], yy), (q[0], yy), c, 4, a); [line(cv, (x, yy-12), (x, yy+12), c, 4, a) for x in (p[0], q[0])]; text(cv, lab, (p[0]+q[0])/2, yy+(48 if off > 0 else -18), size, c, a, "Bold", "c")
    def dimy(s, cv, y1, y2, x, lab, a, off=-46, size=38, c=INK):
        p, q = s(x, y1), s(x, y2); xx = p[0]+off; line(cv, (xx, p[1]), (xx, q[1]), c, 4, a); [line(cv, (xx-12, y), (xx+12, y), c, 4, a) for y in (p[1], q[1])]; text(cv, lab, xx+(-20 if off < 0 else 20), (p[1]+q[1])/2+13, size, c, a, "Bold", "r" if off < 0 else "l")
def cent(cv, p, r=26, a=1, c=YEL):
    """centroid marker: quartered circle"""
    if a <= .004: return
    dot(cv, p, r+5, BG, a); R = skia.Rect.MakeXYWH(p[0]-r, p[1]-r, 2*r, 2*r); pt = fill(c, a); cv.drawArc(R, 0, 90, True, pt); cv.drawArc(R, 180, 90, True, pt); cv.drawCircle(*p, r, stroke(c, 5, a))
def table(cv, t, x, y, cols, rows, a, size=46, dy=84):
    """cols = [(head, x offset)]; rows = [(colour, [(time, text), ...])]"""
    for h, dx in cols: text(cv, h, x+dx, y, 38, MUTE, a, "Bold", "c")
    line(cv, (x+cols[0][1]-90, y+24), (x+cols[-1][1]+90, y+24), DIM, 4, a)
    for i, (c, cells) in enumerate(rows):
        for (h, dx), (tt, s) in zip(cols, cells): text(cv, s, x+dx, y+24+(i+.85)*dy, size, c, a*ease(t, tt, .35), "Bold", "c")
def lines(cv, t, x, y, L, a, size=52, dy=78, al="l"):
    """(time, text, colour) lines that appear and stay"""
    for i, (tt, s, c) in enumerate(L): e = ease(t, tt, .35); text(cv, s, x+18*(1-e), y+i*dy, size, c, a*e, "Bold", al)
def seconds(cv, t, t0, t1, a, x=1715, y=125):
    if t0 < t < t1: left = t1-t; cv.drawArc(skia.Rect.MakeXYWH(x-75, y-75, 150, 150), -90, 360*left/(t1-t0), False, stroke(YEL, 14, a)); text(cv, str(max(1, math.ceil(left))), x, y+23, 66, INK, a, "Bold", "c")
def outro(cv, t, t0, soon, l1, a):
    box(cv, 140, 270, 1000, 562, PANEL, a, 24, DIM); text(cv, "Coming next", 640, 510, 44, MUTE, a, "Bold", "c"); text(cv, soon, 640, 590, 60, INK, a, "Bold", "c"); cv.drawCircle(1500, 480, 150, fill(PANEL, a)); text(cv, "Subscribe", 1500, 494, 44, MUTE, a, "Bold", "c"); text(cv, l1, 1500, 730, 44, INK, a, "Bold", "c"); text(cv, "Tell me in the comments", 1500, 790, 40, YEL, a, "SemiBold", "c")
def bar(cv, t, total): cv.drawRect(skia.Rect.MakeXYWH(0, H-8, W*t/total, 8), fill(YEL, .85))
class Tilt:
    """a thin flat card seen from above at an angle; it can tip about a fingertip"""
    def __init__(s, cx, cy, k, mid=(5, 6)): s.cx, s.cy, s.k, s.mid = cx, cy, k, mid
    def at(s, x, y, z=0): x, y = x-s.mid[0], y-s.mid[1]; return (s.cx+(x+.32*y)*s.k, s.cy-.62*y*s.k-z*s.k)
    def tip(s, q, pin, c, th, drop=0):
        """where card point q goes when the card tips by th (radians) about pin, towards the centroid c"""
        n = math.hypot(c[0]-pin[0], c[1]-pin[1]) or 1; d = ((c[0]-pin[0])/n, (c[1]-pin[1])/n); u = (q[0]-pin[0])*d[0]+(q[1]-pin[1])*d[1]; v = u*(math.cos(th)-1); return s.at(q[0]+v*d[0], q[1]+v*d[1], -u*math.sin(th)-drop)
    def card(s, cv, pts, pin, c, th, a, drop=0, col_=CARD):
        if a <= .004: return
        Q = [s.tip(q, pin, c, th, drop) for q in pts]
        for dy, cc in ((14, mix(col_, BG, .45)), (0, col_)): P = skia.Path(); P.addPoly([skia.Point(x, y+dy) for x, y in Q], True); cv.drawPath(P, fill(cc, a))
    def finger(s, cv, p, a, L=230, c=0xFFF0B48C):
        if a <= .004: return
        x, y = s.at(*p); box(cv, x-27, y-8, 54, L, c, a, 27); box(cv, x-15, y+2, 30, 34, 0xFFFAD9C4, a, 13)
LSH = [(0, 0), (10, 0), (10, 2), (2, 2), (2, 12), (0, 12)]
def bent(cv, x, y, L, h, sag, c, a, f0=0., f1=1., n=48):
    """side view of a beam sagging by `sag`; f0..f1 picks a layer of the height (0 = top)"""
    if a <= .004: return
    top = [(x+L*i/n, y+sag*math.sin(math.pi*i/n)) for i in range(n+1)]; P = skia.Path(); P.addPoly([skia.Point(p, q+h*f0) for p, q in top]+[skia.Point(p, q+h*f1) for p, q in top[::-1]], True); cv.drawPath(P, fill(c, a))
def blocks(cv, x, y, L, a, w=90, h=170): [box(cv, xx-w/2, y, w, h, PANEL, a, 10, MUTE) for xx in (x+w*.4, x+L-w*.4)]
def frac(cv, top, bot, x, y, size, c, a):
    """top over bot, centred on x"""
    w = max(width(top, size, "Bold"), width(bot, size, "Bold"))+20; text(cv, top, x, y-size*.32, size, c, a, "Bold", "c"); line(cv, (x-w/2, y), (x+w/2, y), c, max(4, size*.08), a); text(cv, bot, x, y+size*1.0, size, c, a, "Bold", "c"); return w
