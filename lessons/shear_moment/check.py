"""Checks every number in the lesson and its Short. Each beam is solved from balance, then the shear and the moment are found
by looking at the forces on the piece left of a slice (not by the area trick), so the area trick itself is tested too."""
import numpy as np
def beam(L, P=(), S=()):
    F = [(p, x) for p, x in P]+[(w*(b-a), (a+b)/2) for w, a, b in S]
    B = sum(p*x for p, x in F)/L; A = sum(p for p, x in F)-B; x = np.linspace(0, L, 80001)
    V = A-sum((p*(x >= q) for p, q in P), 0*x)-sum((w*np.clip(x-a, 0, b-a) for w, a, b in S), 0*x)
    M = A*x-sum((p*np.clip(x-q, 0, None) for p, q in P), 0*x)
    for w, a, b in S: c = np.clip(x-a, 0, b-a); M = M-w*c*(x-a-c/2)
    area = np.concatenate([[0], np.cumsum((V[1:]+V[:-1])/2*np.diff(x))]); assert np.allclose(area, M, atol=2e-2), "area trick"
    assert abs(V[-1]+B) < 1e-6 and abs(M[-1]) < 1e-6
    return A, B, x, V, M
def near(a, b, why): assert abs(a-b) < 1e-2, (why, a, b)
def at(r, arr, q): return np.interp(q, r[2], arr)
r = beam(6, [(9, 2)]); near(r[0], 6, "A"); near(r[1], 3, "B"); near(at(r, r[3], 1), 6, "V"); near(at(r, r[3], 4), -3, "V"); near(r[4].max(), 12, "M"); near(r[2][r[4].argmax()], 2, "peak"); print("ok example 1")
r = beam(6, S=[(4, 0, 6)]); near(r[0], 12, "A"); near(r[1], 12, "B"); near(r[4].max(), 18, "M"); near(r[2][r[4].argmax()], 3, "peak"); near(at(r, r[3], 1), 8, "slope"); print("ok example 2")
r = beam(8, S=[(6, 0, 4)]); near(r[0], 18, "A"); near(r[1], 6, "B"); near(r[4].max(), 27, "M"); near(r[2][r[4].argmax()], 3, "peak"); near(at(r, r[4], 4), 24, "27-3"); near(at(r, r[3], 6), -6, "V"); print("ok example 3")
r = beam(8, [(10, 2), (6, 6)]); near(r[0], 9, "A"); near(r[1], 7, "B"); near(at(r, r[3], 4), -1, "V"); near(at(r, r[3], 7), -7, "V"); near(r[4].max(), 18, "M"); near(r[2][r[4].argmax()], 2, "peak"); near(at(r, r[4], 6), 14, "18-4"); print("ok practice")
r = beam(8, S=[(4, 0, 4)]); near(r[0], 12, "A"); near(r[1], 4, "B"); near(r[2][r[4].argmax()], 3, "peak"); assert at(r, r[4], 3) > at(r, r[4], 2) and at(r, r[4], 3) > at(r, r[4], 4); print("ok Short", at(r, r[4], 2), at(r, r[4], 3), at(r, r[4], 4))
r = beam(3, [(1, 1)]); near(r[2][r[4].argmax()], 1, "hook: stick bends most under the push"); print("ok hook")
