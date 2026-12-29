"""Shared pieces for vertical Shorts: two-line title, countdown and big captions."""
from draw import *
X = 540
def title(cv, a, l1, l2, c2=YEL, z=92): text(cv, l1, X, 270, z, INK, a, "Bold", "c"); text(cv, l2, X, 270+z*1.15, z, c2, a, "Bold", "c")
def captions(S):
    out = []
    for c in S.c.values():
        ph, cur = [], ""
        for w in c["text"].split():
            if cur and len(cur+" "+w) > 25: ph.append(cur); cur = w
            else: cur = (cur+" "+w).strip()
            if cur[-1] in ".?" or (cur[-1] == "," and len(cur) > 10): ph.append(cur); cur = ""
        if cur: ph.append(cur)
        for i in range(len(ph)-1, 0, -1):      # no one-word leftovers: share the words with the line before
            if len(ph[i]) < 13 and ph[i-1][-1] not in ".?,": w = (ph[i-1]+" "+ph[i]).split(); h = min(range(1, len(w)), key=lambda n: abs(len(" ".join(w[:n]))-len(" ".join(w[n:])))); ph[i-1], ph[i] = " ".join(w[:h]), " ".join(w[h:])
        tot = sum(len(p)+3 for p in ph); u = c["start"]
        for p in ph: v = u+(c["end"]-c["start"])*(len(p)+3)/tot; out.append((u, v, p)); u = v
    return out
def show(cv, t, caps):
    for u, v, p in caps:
        if u <= t < v: text(cv, p, X, 1455, min(64, 64*900/width(p, 64, "Bold")), INK, 1, "Bold", "c")
def countdown(cv, t, t0, t1, y=1175):
    a = win(t, t0, t1+.05, .15); left = t1-t
    if a > 0: cv.drawArc(skia.Rect.MakeXYWH(X-125, y-125, 250, 250), -90, 360*max(0, left)/(t1-t0), False, stroke(YEL, 20, a)); text(cv, str(min(3, max(1, math.ceil(left)))), X, y+47, 140, INK, a, "Bold", "c")
