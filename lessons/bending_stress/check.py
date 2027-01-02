"""Separate check: pile up thin strips with stress proportional to height, and see what edge stress balances the moment."""
import numpy as np
def edges(rects, M, n=400000):
    top = max(y+h for y, b, h in rects); y = (np.arange(n)+.5)*top/n; dy = top/n; w = sum(b*((y > y0) & (y < y0+h)) for y0, b, h in rects).astype(float)
    c = (w*y).sum()/w.sum(); k = M/((w*(y-c)**2).sum()*dy); f = k*(c-y)*w*dy; assert abs(f.sum()) < 1e-3*abs(f).sum(); return k*c, k*(top-c)   # bottom stretch, top squash (N/mm2)
for name, R, M, want in (("upright", [(0, 90, 200)], 12e6, (20, 20)), ("flat", [(0, 200, 90)], 12e6, (44.444, 44.444)), ("T", [(60, 60, 20), (0, 20, 60)], 1.36e6, (50, 30)), ("practice", [(0, 60, 100)], 6e6, (60, 60))):
    got = edges(R, M); assert np.allclose(got, want, rtol=2e-3), (name, got); print(name, np.round(got, 2), "ok")
x = np.linspace(0, 4, 4001); print("practice peak moment", np.where(x < 2, 3*x, 3*x-6*(x-2)).max(), "kNm | flat I", 200*90**3/12, "| full height mistake", 6e6*100/5e6); print("PASS")
