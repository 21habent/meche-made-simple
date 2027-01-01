"""Shear force and bending moment diagrams, drawn from left to right as time passes."""
from beam import *
class Case:
    """simply supported beam: P = [(load, x)], U = [(load per metre, from, to)]"""
    def __init__(s, L, P=(), U=()):
        s.L, s.P, s.U = L, P, U; F = [(p, x) for p, x in P]+[(w*(b-a), (a+b)/2) for w, a, b in U]; s.B = sum(p*x for p, x in F)/L; s.A = sum(p for p, _ in F)-s.B
        s.J = [(0, s.A)]+[(x, -p) for p, x in P]+[(L, s.B)]; n = 240
        s.v = [(0, 0)]                                  # shear outline, with both ends of every jump
        for i in range(n+1):
            x = L*i/n; j = [d for q, d in s.J if abs(q-x) < 1e-9]
            if j: s.v.append((x, s.V(x, False)))
            s.v.append((x, s.V(x, True)))
        s.m = [(L*i/n, s.M(L*i/n)) for i in range(n+1)]
    def V(s, x, after=True): return sum(d for q, d in s.J if q < x-1e-9 or (after and q <= x+1e-9))-sum(w*min(max(x-a, 0), b-a) for w, a, b in s.U)
    def M(s, x): return s.A*x-sum(p*max(x-q, 0) for p, q in s.P)-sum(w*min(max(x-a, 0), b-a)*(x-a-min(max(x-a, 0), b-a)/2) for w, a, b in s.U)
def prog(t, K):
    """position along the beam: K = [(time, x), ...]"""
    if t <= K[0][0]: return K[0][1]
    for (t0, x0), (t1, x1) in zip(K, K[1:]):
        if t < t1: return x0+(x1-x0)*(t-t0)/(t1-t0)
    return K[-1][1]
def outline(cv, pts, X, base, sc, xp, c, a, w=9):
    P = skia.Path(); P.moveTo(X(pts[0][0]), base); last = pts[0]
    for q in pts:
        if q[0] > xp+1e-9:
            if q[0] > last[0]: f = (xp-last[0])/(q[0]-last[0]); P.lineTo(X(xp), base-sc*(last[1]+f*(q[1]-last[1])))
            break
        P.lineTo(X(q[0]), base-sc*q[1]); last = q
    cv.drawPath(P, stroke(c, w, a))
def area(cv, pts, X, base, sc, x0, x1, c, a):
    if x1 <= x0 or a <= .004: return
    P = skia.Path(); P.moveTo(X(x0), base); q = [p for p in pts if x0-1e-9 <= p[0] <= x1+1e-9]
    if x0 > 0: q = [p for i, p in enumerate(q) if not (abs(p[0]-x0) < 1e-9 and i+1 < len(q) and abs(q[i+1][0]-x0) < 1e-9)]
    if len(q) > 1 and abs(q[-1][0]-q[-2][0]) < 1e-9: q = q[:-1]
    for p in q: P.lineTo(X(p[0]), base-sc*p[1])
    P.lineTo(X(x1), base); P.close(); cv.drawPath(P, fill(c, a))
def axis(cv, X, L, base, s, a, c, unit): line(cv, (X(0), base), (X(L), base), MUTE, 4, a); text(cv, s, X(0)-70, base+2, 40, c, a, "Bold", "r"); text(cv, unit, X(0)-70, base+42, 30, MUTE, a, "SemiBold", "r")
