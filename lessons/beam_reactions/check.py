"""Checks every reaction in the lesson and its Short by solving the two balance equations with numpy.
Spread loads are added up as 20,000 thin slices, so the 'one arrow at the middle' shortcut is tested too."""
import numpy as np
def solve(a, b, point=(), spread=()):
    """supports at a and b; point = (load, x); spread = (load per metre, from, to). Returns A, B (up is positive)."""
    P = [p for p in point]
    for w, s, e in spread: d = (e-s)/20000; P += [(w*d, s+(i+.5)*d) for i in range(20000)]
    W = np.array(P); return np.linalg.solve([[1, 1], [a, b]], [W[:, 0].sum(), (W[:, 0]*W[:, 1]).sum()])
def same(r, A, B, why): assert np.allclose(r, (A, B), atol=1e-6), (why, r); print("ok", why, A, B)
same(solve(0, 4, [(600, 2)]), 300, 300, "hook, middle"); same(solve(0, 4, [(600, 3)]), 150, 450, "hook, after the walk")
same(solve(0, 8, [(40, 6)]), 10, 30, "example 1")
same(solve(0, 8, [(16, 5)], [(6, 0, 4)]), 24, 16, "example 2")
same(solve(0, 6, [(12, 9)]), -6, 18, "past the support")
same(solve(0, 10, [(10, 2)], [(4, 5, 10)]), 13, 17, "practice")
same(solve(0, 10, [(10, 2), (20, 5)]), 18, 12, "practice, wrong arrow place (pinned comment)")
same(solve(0, 4, [(10, 6)]), -5, 15, "Short")
assert 30*1 == 10*3 and 40*6 == 240 and 24*2+16*5 == 128 and 12*9 == 108 and 10*2+20*7.5 == 170
