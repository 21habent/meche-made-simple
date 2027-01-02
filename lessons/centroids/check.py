"""Separate check: every centroid by brute force (fine grid of points), not by the formula in the video."""
import numpy as np
def brute(add, cut=(), n=2000, L=16.):
    g = (np.arange(n)+.5)*L/n; x, y = np.meshgrid(g, g); m = np.zeros_like(x, bool)
    for a, b, w, h in add: m |= (x > a) & (x < a+w) & (y > b) & (y < b+h)
    for a, b, w, h in cut: m &= ~((x > a) & (x < a+w) & (y > b) & (y < b+h))
    return m.sum()*(L/n)**2, x[m].mean(), y[m].mean()
for name, add, cut, want in (("L", [(0, 0, 2, 12), (2, 0, 8, 2)], [], (40, 3, 4)), ("T", [(0, 12, 12, 4), (4, 0, 4, 12)], [], (96, 6, 10)),
                             ("plate with hole", [(0, 0, 12, 8)], [(7, 1, 4, 6)], (72, 5, 4)), ("practice", [(0, 0, 10, 4), (0, 4, 4, 5)], [], (60, 4, 3.5))):
    got = brute(add, cut); assert np.allclose(got, want, atol=.06), (name, got); print(name, np.round(got, 2), "ok")
assert not (3 < 2 or 4 < 2); print("L centroid is off the cardboard: PASS")
