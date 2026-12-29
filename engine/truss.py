"""Truss drawing shared by lessons: whole trusses, cut trusses, force arrows, pivots and lever arms."""
from draw import *
def tc(v): return DIM if v == 0 else BLUE if v > 0 else RED
def lab(v): return "0" if v == 0 else f"{abs(v)} T" if v > 0 else f"{abs(v)} C"
def truss(cv, t, J, M, org, k, a=1, sup="", solved={}, hi={}, cut=None, names=True, size=30, w=12, nsize=36, left=1, right=1, low="", up=28):
    """solved {bar: (time, value)}; hi {bar: 0..1 yellow}; cut (x in metres, half gap in px); left/right = opacity of each side; low = joints named underneath; up = height of the top names"""
    ox, oy = org; xc, gap = cut or (1e9, 0)
    side = lambda x: -1 if x < xc else 1
    P = {j: (ox+x*k+(side(x)*gap if cut else 0), oy-y*k) for j, (x, y) in J.items()}; A = {j: a*(left if side(x) < 0 or not cut else right) for j, (x, y) in J.items()}
    if a <= .004: return P
    for i, j in enumerate(sup):
        if j == "-": continue
        x, y = P[j]; s, b = 22, A[j]; T = skia.Path(); T.moveTo(x, y); T.lineTo(x-s, y+s*1.5); T.lineTo(x+s, y+s*1.5); T.close(); cv.drawPath(T, stroke(MUTE, 5, b)); yy = y+s*1.5+4
        if i: dot(cv, (x-12, yy+7), 6, MUTE, b); dot(cv, (x+12, yy+7), 6, MUTE, b); yy += 17
        line(cv, (x-s*1.5, yy), (x+s*1.5, yy), MUTE, 5, b)
    pills = []
    for m in M:
        (x1, y1), (x2, y2) = J[m[0]], J[m[1]]; tt, v = solved.get(m, (1e9, 0)); g = ease(t, tt, .4); c = mix(mix(GREY, YEL, hi.get(m, 0)), tc(v), g)
        if cut and side(x1) != side(x2):
            f = (xc-x1)/(x2-x1); q = (ox+xc*k, oy-(y1+f*(y2-y1))*k)
            for j in m: s = side(J[j][0]); line(cv, P[j], (q[0]+s*gap, q[1]), c, w, A[j])
        else: line(cv, P[m[0]], P[m[1]], c, w, A[m[0]], [2, 26] if v == 0 and g > .5 else None)
        pills.append((m, v, g))
    for m, v, g in pills:
        p, q = P[m[0]], P[m[1]]; pill(cv, lab(v), (p[0]+q[0])/2, (p[1]+q[1])/2, size, GREY if v == 0 else tc(v), min(A[m[0]], A[m[1]])*g)
    lo, hi_ = min(y for _, y in J.values()), max(y for _, y in J.values()); xs = [x for x, _ in J.values()]
    for j, p in P.items():
        dot(cv, p, 14, INK, A[j]); dot(cv, p, 7, BG, A[j])
        if names:
            x, y = J[j]; dx, dy = (0, -up) if y > lo else (-34, 46)
            if y == lo and x == min(xs) and j not in low: dx, dy = -56, 8
            if y == lo and x == max(xs) and j not in low: dx, dy = 56, 8
            text(cv, j, p[0]+dx, p[1]+dy, nsize, YEL, A[j], "Bold", "c")
    return P
def load(cv, p, s, a, L=80, size=34, g=None):
    x, y = p; arrow(cv, (x, y+20), (x, y+20+L), GREEN, a if g is None else g, a, 11, 34); text(cv, s, x+24, y+L+14, size, GREEN, a, "Bold")
def react(cv, p, s, a, L=70, size=34, right=True, g=None):
    x, y = p; y += 66; arrow(cv, (x, y+L), (x, y), GREEN, a if g is None else g, a, 11, 32); text(cv, s, x+(24 if right else -24), y+L-4, size, GREEN, a, "Bold", "l" if right else "r")
def cutline(cv, x, y0, y1, g, a=1, w=7):
    if g > 0: line(cv, (x, y0), (x, y0+(y1-y0)*g), YEL, w, a, [18, 16])
def force(cv, t, p, u, s, ts, a, tv=None, v=None, c=None, L=130, size=34, off=None, near=22):
    """force on joint p along u (screen direction, y down), drawn as a pull; at time tv it takes its value and flips if negative"""
    n = math.hypot(*u); u = (u[0]/n, u[1]/n); g = ease(t, ts, .45)*(a > 0); k = ease(t, tv, .45) if tv else 0; A, B_ = (p[0]+u[0]*near, p[1]+u[1]*near), (p[0]+u[0]*(near+L), p[1]+u[1]*(near+L))
    if v is not None and v < 0: arrow(cv, A, B_, c or GREY, g, a*(1-k)); arrow(cv, B_, A, RED, 1, a*k*g)
    else: arrow(cv, A, B_, mix(c or GREY, c or tc(v or 0), k), g, a)
    e = off or (u[0]*18, u[1]*18+12); q = f"{s} = {lab(v)}" if tv and v is not None and k > .5 else s
    text(cv, q, B_[0]+e[0], B_[1]+e[1], size, mix(c or GREY, c or tc(v or 0), k), a*g, "Bold", "l" if e[0] > 6 else "r" if e[0] < -6 else "c")
def pivot(cv, t, p, a, r=30):
    if a > .004: cv.drawCircle(*p, r+3*math.sin(t*5), stroke(YEL, 6, a)); dot(cv, p, 9, YEL, a)
def lever(cv, p, q, s, a, off=(0, 40), c=INK, size=30):
    """dimension line p to q"""
    if a <= .004: return
    n = math.hypot(q[0]-p[0], q[1]-p[1]); u = (-(q[1]-p[1])/n*11, (q[0]-p[0])/n*11); line(cv, p, q, c, 4, a)
    for e in (p, q): line(cv, (e[0]-u[0], e[1]-u[1]), (e[0]+u[0], e[1]+u[1]), c, 4, a)
    text(cv, s, (p[0]+q[0])/2+off[0], (p[1]+q[1])/2+off[1], size, c, a, "Bold", "c")
def eqs(cv, t, L, t1, y, x=90):
    """lines of working: (time, text, size, colour, weight, extra gap)"""
    out = 1-ease(t, t1-.35, .35)
    for tt, s, z, c, w, g in L:
        y += g; e = ease(t, tt, .35); text(cv, s, x+18*(1-e), y, z, c, e*out, w); y += z*1.42
N = lambda tt, s, c=INK, g=0: (tt, s, 40, c, "SemiBold", g)
B = lambda tt, s, c=YEL, g=0: (tt, s, 44, c, "Bold", g)
R = lambda tt, s, c=INK, g=0: (tt, s, 46, c, "Bold", g)
Q = lambda tt, s, g=0: (tt, s, 32, MUTE, "Regular", g)
def heading(cv, s, a): text(cv, s, 90, 110, 54, INK, a, "Bold")
def key(cv, a, x=1255, y=100):
    line(cv, (x, y), (x+45, y), BLUE, 10, a); text(cv, "T = tension", x+60, y+10, 28, MUTE, a); line(cv, (x+255, y), (x+300, y), RED, 10, a); text(cv, "C = compression", x+315, y+10, 28, MUTE, a)
