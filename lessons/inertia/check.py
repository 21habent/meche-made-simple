"""Separate check: every I by adding up thin strips (area x distance squared), not by the formulas in the video."""
import numpy as np
def strips(rects, holes=(), n=200000):
    top = max(y+h for _, y, _, h in rects); y = (np.arange(n)+.5)*top/n; dy = top/n; w = np.zeros(n)
    for s, R in ((1, rects), (-1, holes)):
        for b, y0, _, h in [(r[2], r[1], 0, r[3]) for r in R]: w += s*b*((y > y0) & (y < y0+h))
    A = w.sum()*dy; c = (w*y).sum()*dy/A; return A, c, (w*(y-c)**2).sum()*dy
for name, R, Ho, want in (("plank tall", [(0, 0, 4, 12)], [], (48, 6, 576)), ("plank flat", [(0, 0, 12, 4)], [], (48, 2, 64)), ("I beam", [(0, 0, 12, 16)], [(0, 2, 10, 12)], (72, 8, 2656)),
                          ("T", [(0, 12, 12, 4), (4, 0, 4, 12)], [], (96, 10, 2176)), ("practice", [(0, 6, 6, 2), (2, 0, 2, 6)], [], (24, 5, 136)), ("ruler flat mm", [(0, 0, 30, 3)], [], (90, 1.5, 67.5)), ("ruler edge mm", [(0, 0, 3, 30)], [], (90, 15, 6750))):
    got = strips(R, Ho); assert np.allclose(got, want, rtol=1e-3), (name, got); print(name, np.round(got, 2), "ok")
print("ruler ratio", 6750/67.5, "| plank ratio", 576/64, "| I beam metal", 72/192, "stiffness", round(2656/4096, 3), "| forgot-the-distance answer", 4+36); print("PASS")
