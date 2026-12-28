"""YouTube Short (vertical). Run the main truss lesson's voice step first: it shares that lesson's truss drawing."""
import os, sys
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, R+"/../../engine"); sys.path.insert(0, R+"/../truss")
import draw as D
D.W, D.H = 1080, 1920
from draw import *
from animate import truss, load, J1, M1, V1, mini
S = Cues("truss_short"); X = 540
def title(cv, a, l1, l2, c2=YEL, z=92):
    text(cv, l1, X, 270, z, INK, a, "Bold", "c"); text(cv, l2, X, 270+z*1.15, z, c2, a, "Bold", "c")
CAP = []
for c in S.c.values():      # big on-screen captions, a few words at a time
    ph, cur = [], ""
    for w in c["text"].split():
        cur = (cur+" "+w).strip()
        if len(cur) >= 19 or w[-1] in ".?,": ph.append(cur); cur = ""
    if cur: ph.append(cur)
    out = []
    for p in ph:
        if out and len(out[-1])+len(p) < 25 and out[-1][-1] not in ".?" or (out and len(p) < 11 and out[-1][-1] not in ".?"): out[-1] += " "+p
        else: out.append(p)
    tot = sum(len(p)+3 for p in out); u = c["start"]
    for p in out: v = u+(c["end"]-c["start"])*(len(p)+3)/tot; CAP.append((u, v, p)); u = v
def panel(cv, a): box(cv, 110, 1010, 860, 330, PANEL, a, 26)
def draw(cv, t):
    e1, s2, s3, s4, s5, s6, s7 = S.end("s1"), S("s2"), S("s3"), S("s4"), S("s5"), S("s6"), S("s7")
    title(cv, 1-ease(t, s2-.1, .25), "Which bar", "carries ZERO load?"); title(cv, win(t, s2, s5, .3), "The middle bar", "carries nothing"); title(cv, win(t, s5, s6, .3), "The 3-bar", "trick"); title(cv, win(t, s6, s7, .3), "Move the load...", "and it carries it all", GREEN); title(cv, ease(t, s7, .3), "Solve the whole", "truss in 3 steps")
    solved = {}
    if t >= s2: solved = {m: (s4+.3, v) for m, v in V1.items()}; solved["BD"] = (S("s4", .85), 0)
    m = ease(t, S("s6", .3), .35)
    if t >= s6: solved = {k: (0, v) for k, v in V1.items()}
    if t >= S("s6", .3): solved["BD"] = (S("s6", .62), 24)
    def pulse(b):
        if t < s2: u = max(0, t-.2)/.42 % 5; i = ["AB", "AD", "BD", "CD", "BC"].index(b); d = min(abs(u-i), 5-abs(u-i)); return max(0, 1-d)
        return (.65+.35*math.sin(t*9))*(b == "BD") if t < S("s4", .85) else 0
    foc = ("B", win(t, S("s3", .15), s6)) if S("s3", .15) < t < s6 else None
    P = truss(cv, t, J1, M1, "AC", 140, 890, 100, 1, solved, foc, names=False, size=38, w=20, pulse=pulse)
    load(cv, P, "D", "24 kN", 1-m, L=95); load(cv, P, "B", "24 kN", m, False, L=95)
    text(cv, "T = pulled (tension)     C = pushed (compression)", X, 984, 32, MUTE, win(t, s4+.3, s6, .3), "SemiBold", "c")
    a = win(t, e1, s2+.05, .15)          # 3-2-1
    if a > 0:
        left = s2-t; cv.drawArc(skia.Rect.MakeXYWH(X-125, 1050, 250, 250), -90, 360*max(0, left)/(s2-e1), False, stroke(YEL, 20, a)); text(cv, str(min(3, max(1, math.ceil(left)))), X, 1222, 140, INK, a, "Bold", "c")
    a = win(t, s3, s5, .3)               # forces on the bottom joint
    if a > 0:
        panel(cv, a); c = (X, 1230); L = 230
        g = ease(t, S("s3", .42), .4); arrow(cv, (X-40, c[1]), (X-40-L, c[1]), BLUE, g, a, 16, 48); text(cv, "16", X-L-70, c[1]+18, 50, BLUE, a*g, "Bold", "r")
        g = ease(t, S("s3", .62), .4); arrow(cv, (X+40, c[1]), (X+40+L, c[1]), BLUE, g, a, 16, 48); text(cv, "16", X+L+70, c[1]+18, 50, BLUE, a*g, "Bold")
        z = ease(t, S("s4", .85), .3); g = ease(t, S("s4", .12), .4); arrow(cv, (X, c[1]-40), (X, c[1]-190), mix(YEL, GREY, z), g, a*(1-.6*z), 16, 48); text(cv, "?", X+35, c[1]-120, 64, YEL, a*g*(1-z), "Bold"); text(cv, "= 0", X+35, c[1]-120, 64, YEL, a*z, "Bold")
        dot(cv, c, 34, INK, a)
    a = win(t, s5, s6, .3)               # the rule
    if a > 0:
        panel(cv, a); z = ease(t, S("s5", .88), .3); c = (X, 1265); g1, g2 = ease(t, S("s5", .22), .3), ease(t, S("s5", .42), .3)
        mini(cv, c, [(0, 330, mix(GREY, BLUE, g2), 0), (180, 330, mix(GREY, BLUE, g2), 0), (62, 220, mix(YEL, DIM, z), z > .5)], t, a*g1); text(cv, "0", X+140, 1130, 96, YEL, a*z, "Bold")
    a = ease(t, s7, .3)
    if a > 0: box(cv, 170, 1050, 740, 220, YEL, a, 30); text(cv, "FULL LESSON", X, 1145, 78, BG, a, "Bold", "c"); text(cv, "linked below", X, 1222, 54, BG, a, "Bold", "c")
    for u, v, p in CAP:
        if u <= t < v+.05*(v < u): text(cv, p, X, 1455, min(64, 64*900/width(p, 64, "Bold")), INK, 1, "Bold", "c")
if __name__ == "__main__": main("truss_short", draw, S.total)
