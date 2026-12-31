"""Lesson 4: beam support reactions.
python3 lessons/beam_reactions/animate.py            -> output/beam_reactions.mp4
python3 lessons/beam_reactions/animate.py still 60   -> one picture at 60 s"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../engine"))
from beam import *
S = Cues("beam_reactions")
def scale(cv, x, y, s, a):
    box(cv, x-105, y, 210, 26, GREY, a, 8); box(cv, x-130, y+26, 260, 120, PANEL, a, 18, MUTE); box(cv, x-95, y+46, 190, 78, BG, a, 10); text(cv, s, x, y+103, 48, GREEN, a, "Bold", "c")
def spot(t):
    """where the person stands on the 4 m plank"""
    return 2+ease(t, S("h2", .05), 2.2)*1.0-ease(t, S("h3", .12), 2.0)*2.0+ease(t, S("h3", .55), 2.0)*1.6
def hook(cv, t):
    a = 1-ease(t, S("k1", .12), .5)
    if a <= 0: return
    x0, k, y = 420, 270, 640; p = spot(t); moving = abs(spot(t+.05)-p) > .002; r = round(600*p/4/10)*10
    box(cv, x0-60, y-15, 4*k+120, 30, GREY, a, 8); scale(cv, x0, y+15, f"{600-r} N", a); scale(cv, x0+4*k, y+15, f"{r} N", a); person(cv, x0+p*k, y-15, a, YEL, t*9 if moving else 0, 1.25, 6 if moving else 0)
    b = a*(1-ease(t, S("h3")-.1)); text(cv, f"{600-r} + {r} = 600 N", 960, 190, 84, INK, b*ease(t, S("h1", .6)), "Bold", "c")
    b = a*ease(t, S("h3")); text(cv, "How much does each end carry?", 960, 110, 70, INK, b, "Bold", "c"); text(cv, "2 equations", 960, 200, 70, YEL, b*ease(t, S("h3", .28)), "Bold", "c")
    text(cv, "The person weighs 600 N. We ignore the plank's own weight.", 960, 985, 36, MUTE, a*(1-ease(t, S("k1")-.1)), "SemiBold", "c")
def paper(cv, t):
    a = ease(t, S("k1", .12), .5)*(1-ease(t, S("e1")-.4, .35))
    if a <= 0: return
    heading(cv, "From plank to beam", a); x0, k, y = 420, 270, 560; xA, xB = x0, x0+4*k; g = S("k2", .1); beam(cv, x0-20, 4, k+10, y, a); support(cv, xA, y, a*ease(t, S("k1", .3))); support(cv, xB, y, a*ease(t, S("k1", .3)), True); down(cv, x0+3*k, y, "load", a, 170, size=46)
    n = a*(1-ease(t, g, .3)); text(cv, "pin", xA, y+150, 46, INK, n*ease(t, S("k1", .62)), "Bold", "c"); text(cv, "roller", xB, y+165, 46, INK, n*ease(t, S("k1", .85)), "Bold", "c")
    up(cv, xA, y, "A", a, g=ease(t, g+.3), size=60, L=130); up(cv, xB, y, "B", a, g=ease(t, g+.5), size=60, L=130)
    sd = S("k3", .05); q = a*win(t, sd, 1e9); arrow(cv, (xA-250, y), (xA-40, y), INK, ease(t, sd), q*(1-.65*ease(t, S("k3", .75))), 13, 40); text(cv, "sideways = 0", xA-20, y-60, 46, INK, a*ease(t, S("k3", .75)), "Bold", "r")
    note(cv, t, [(S("k2", .45), S("k3")-.1, "Reactions: the supports pushing back", GREEN)], 960, 54)
def equations(cv, t):
    a = win(t, S("e1")-.1, S("e3")-.1)
    if a > 0:
        heading(cv, "Equation 1", a); x0, k, y = 460, 125, 470; beam(cv, x0, 8, k, y, a); support(cv, x0, y, a); support(cv, x0+8*k, y, a, True); g = ease(t, S("e1", .55)); h = ease(t, S("e1", .82)); down(cv, x0+6*k, y, "40", a, 150, g=.35+.65*h, size=54); j = ease(t, S("e2", .55))-ease(t, S("e2", .8), .01)*0
        two = t > S("e2", .78); show = ease(t, S("e2", .52)); va, vb = (("10", "30") if two else ("20", "20")) if t > S("e2", .52) else ("A", "B"); up(cv, x0, y, va, a, YEL if show > .5 else GREEN, 56, g); up(cv, x0+8*k, y, vb, a, YEL if show > .5 else GREEN, 56, g)
        text(cv, "up = down", 960, 850, 76, GREEN, a*win(t, S("e1", .6), S("e2")-.1), "Bold", "c"); b = a*ease(t, S("e2", .2)); text(cv, "A + B = 40", 960, 830, 76, INK, b, "Bold", "c"); text(cv, "2 unknowns, 1 equation: not enough yet", 960, 930, 50, RED, a*ease(t, S("e2", .5)), "Bold", "c")
    a = win(t, S("e3")-.1, S("e5")-.1)
    if a > 0:
        heading(cv, "Equation 2", a); c = (960, 620); s4 = S("e4", .1); w = math.sin((t-S("e3"))*2.2)*5*(1-ease(t, s4, .8)); u = 150
        T = skia.Path(); T.moveTo(960, 640); T.lineTo(900, 745); T.lineTo(1020, 745); T.close(); cv.drawPath(T, stroke(MUTE, 7, a))
        cv.save(); cv.rotate(w, *c); box(cv, c[0]-3.5*u, c[1]-17, 7*u, 34, GREY, a, 8); dot(cv, c, 12, BG, a)
        m = 1-ease(t, s4, .5); down(cv, c[0]+3*u, c[1], "force", a*m*ease(t, S("e3", .5)), 150, size=50); n = 1-m
        down(cv, c[0]+3*u, c[1], "10", a*n, 95, size=54); down(cv, c[0]-u, c[1], "30", a*n, 210, size=54, side="l", w=20); cv.restore()
        d = a*ease(t, S("e3", .72)); dim(cv, c[0], c[0]+3*u, 800, "distance" if n < .5 else "3 m", d, YEL, 46); dim(cv, c[0]-u, c[0], 800, "1 m", a*n, YEL, 46); turn(cv, c, 150, a*m*ease(t, S("e3", .3)), YEL)
        text(cv, "moment = force × distance", 960, 940, 66, YEL, a*win(t, S("e3", .6), S("e4", .3)), "Bold", "c"); text(cv, "30 × 1  =  10 × 3", 960, 940, 72, INK, a*ease(t, S("e4", .45)), "Bold", "c")
    a = win(t, S("e5")-.1, S("a1")-.1)
    if a > 0:
        heading(cv, "The trick: turn about a support", a); x0, k, y = 460, 125, 470; beam(cv, x0, 8, k, y, a); support(cv, x0, y, a); support(cv, x0+8*k, y, a, True); down(cv, x0+6*k, y, "load", a, 150, size=50); z = ease(t, S("e5", .8)); up(cv, x0, y, "A", a*(1-.8*z), GREEN, 56); up(cv, x0+8*k, y, "B", a, GREEN, 56); pivot(cv, t, (x0, y), a*ease(t, S("e5", .22)), 44)
        text(cv, "turning point", x0-70, y+10, 42, YEL, a*ease(t, S("e5", .3)), "Bold", "r"); text(cv, "A × 0 = 0", 960, 850, 80, YEL, a*ease(t, S("e5", .62)), "Bold", "c"); text(cv, "Only B is left to find", 960, 940, 54, INK, a*ease(t, S("e5", .85)), "Bold", "c")
Y, CY = 290, 700
def cards(cv, t, a, t2, L2, t1, L1, end):
    card(cv, t, 90, CY, 1010, 330, "Equation 2: moments about A", L2, a*ease(t, t2)); card(cv, t, 1140, CY, 690, 330, "Equation 1: up = down", L1, a*ease(t, t1), None)
def ex1(cv, t):
    a = win(t, S("a1")-.1, S("b1")-.1)
    if a <= 0: return
    heading(cv, "Example 1: one load", a); x0, k, y = 400, 140, Y; X = lambda m: x0+m*k; vb, va = S("a4", .88), S("a5", .82); beam(cv, x0, 8, k, y, a); support(cv, X(0), y, a); support(cv, X(8), y, a, True); down(cv, X(6), y, "40 kN", a, g=ease(t, S("a1", .35)))
    sa, sb = "A = 10 kN" if t > va else "A = ?", "B = 30 kN" if t > vb else "B = ?"; up(cv, X(0), y, sa, a, YEL if t > va else GREEN, side="l"); up(cv, X(8), y, sb, a, YEL if t > vb else GREEN)
    r = a*ease(t, S("a1", .15)); dim(cv, X(0), X(6), y+245, "6 m", r*ease(t, S("a1", .5)), YEL if S("a3", .5) < t < S("a4") else INK); dim(cv, X(0), X(8), y+355, "8 m", r*(1-.0), YEL if S("a4", .2) < t < S("a5") else INK); pivot(cv, t, (X(0), y), a*win(t, S("a3"), S("a5")), 40)
    turn(cv, (X(3), y-30), 105, a*win(t, S("a3", .35), S("a4")-.1), GREEN, True); turn(cv, (X(3), y-30), 105, a*win(t, S("a4"), S("a5")-.1), INK, False)
    note(cv, t, [(S("a1", .8), S("a2", .1), "Which side carries more?", YEL), (S("a2", .1), S("a3")-.1, "Load closer to B, so B should be bigger", INK)], 870, 64)
    cards(cv, t, a, S("a3"), [(S("a3", .5), "Load:  40 × 6 = 240", GREEN), (S("a4", .3), "B × 8 = 240", INK), (vb, "B = 30 kN", YEL)], S("a5"), [(S("a5", .3), "A + 30 = 40", INK), (va, "A = 10 kN", YEL), (S("a6", .2), "B is bigger  ✓", GREEN)], 0)
def ex2(cv, t):
    a = win(t, S("b1")-.1, S("c1")-.1)
    if a <= 0: return
    heading(cv, "Example 2: a spread load", a); x0, k, y = 400, 140, Y; X = lambda m: x0+m*k; vb, va = S("b5", .9), S("b6", .82); m = ease(t, S("b2", .1), .7); beam(cv, x0, 8, k, y, a); support(cv, X(0), y, a); support(cv, X(8), y, a, True)
    spread(cv, X(0), X(4), y, "6 kN/m" if m < .5 else "", a*(1-.72*m), ease(t, S("b1", .12), .9)); down(cv, X(2), y, "24 kN", a*m, 130); down(cv, X(5), y, "16 kN", a, g=ease(t, S("b1", .7)))
    up(cv, X(0), y, "A = 24 kN" if t > va else "A = ?", a, YEL if t > va else GREEN, side="l"); up(cv, X(8), y, "B = 16 kN" if t > vb else "B = ?", a, YEL if t > vb else GREEN); pivot(cv, t, (X(0), y), a*win(t, S("b4"), S("b6")), 40)
    dim(cv, X(0), X(4), y+245, "4 m", a*win(t, S("b1", .3), S("b3")-.1)); dim(cv, X(0), X(2), y+245, "2 m", a*ease(t, S("b3", .6)), YEL); dim(cv, X(0), X(5), y+300, "5 m", a*ease(t, S("b1", .85)), YEL if S("b4", .4) < t < S("b5") else INK); dim(cv, X(0), X(8), y+355, "8 m", a, YEL if S("b5") < t < S("b6") else INK)
    line(cv, (X(4), y-150), (X(4), y+40), RED, 6, a*win(t, S("b3", .3), S("b4")-.1), [14, 14]); text(cv, "✗ middle of the beam", X(4)+20, y-190, 38, RED, a*win(t, S("b3", .3), S("b4")-.1), "Bold")
    note(cv, t, [(S("b2", .25), S("b3")-.1, "6 kN/m × 4 m = 24 kN, at the middle of the spread", INK), (S("b3"), S("b4")-.1, "The middle of the load, not the middle of the beam", YEL)], 860, 60)
    cards(cv, t, a, S("b4"), [(S("b4", .25), "24 × 2 = 48     16 × 5 = 80", INK), (S("b4", .75), "B × 8 = 48 + 80 = 128", INK), (vb, "B = 16 kN", YEL)], S("b6"), [(S("b6", .1), "24 + 16 = 40 kN down", INK), (S("b6", .4), "A + 16 = 40", INK), (va, "A = 24 kN", YEL)], 0)
def over(cv, t):
    a = win(t, S("c1")-.1, S("p1")-.1)
    if a <= 0: return
    heading(cv, "Past the support", a); x0, k, y = 420, 125, Y; X = lambda m: x0+m*k; vb, va = S("c2", .62), S("c3", .82); f = ease(t, S("c4", .3), .7); tip = 3.2*win(t, S("c4", .7), S("c5")-.1, .8)
    support(cv, X(0), y, a*(1-ease(t, S("c5")))); support(cv, X(6), y, a*(1-ease(t, S("c5"))), True); cv.save(); cv.rotate(tip, X(6), y); b1 = a*(1-ease(t, S("c5"))); beam(cv, x0, 9, k, y, b1); down(cv, X(9), y, "12 kN", b1, 120, g=ease(t, S("c1", .55)), side="l"); cv.restore()
    s = "A = ?" if t < va else "A = −6 kN"; up(cv, X(0), y, s, b1, YEL if t > va else GREEN, side="l", flip=f); up(cv, X(6), y, "B = 18 kN" if t > vb else "B = ?", b1, YEL if t > vb else GREEN)
    text(cv, "pulls down", X(0)-28, y+225, 38, YEL, b1*f, "Bold", "r"); dim(cv, X(0), X(6), y+245, "6 m", b1*ease(t, S("c1", .3)), YEL if S("c2", .45) < t < S("c3") else INK); dim(cv, X(0), X(9), y+355, "9 m", b1*ease(t, S("c1", .8)), YEL if S("c2", .15) < t < S("c2", .45) else INK); pivot(cv, t, (X(0), y), a*win(t, S("c2"), S("c3")), 40)
    cards(cv, t, b1, S("c2")-.1, [(S("c2", .15), "Load:  12 × 9 = 108", INK), (S("c2", .42), "B × 6 = 108", INK), (vb, "B = 18 kN  (more than the load!)", YEL)], S("c3"), [(S("c3", .1), "A + 18 = 12", INK), (va, "A = −6 kN", YEL), (S("c4", .3), "Minus = pulls down", GREEN)], 0)
    b = a*ease(t, S("c5"))
    if b > 0:   # the plank tips over the right scale
        px, py = 1180, 640; th = -9*ease(t, S("c5", .12), 1.0); tilt = -th; cv.save(); cv.rotate(tilt, px, py-15); box(cv, px-760, py-15, 1180, 30, GREY, b, 8); person(cv, px+330, py-15, b, YEL, 0, 1.0); cv.restore(); scale(cv, px, py+15, "all", b); scale(cv, px-700, py+15, "0 N", b)
        text(cv, "A scale can't pull down, so the plank tips", 960, 240, 56, INK, b, "Bold", "c"); text(cv, "A real beam must be held down at A", 960, 960, 56, YEL, b*ease(t, S("c5", .55)), "Bold", "c")
def practice(cv, t):
    a = win(t, S("p1")-.1, S("q1")-.1)
    if a <= 0: return
    heading(cv, "Your turn: find A and B", a); x0, k, y = 380, 116, Y; X = lambda m: x0+m*k; r = S("p3"); vb, va = S("p4", .92), S("p5", .82); m = ease(t, S("p3", .3), .7); beam(cv, x0, 10, k, y, a); support(cv, X(0), y, a); support(cv, X(10), y, a, True)
    down(cv, X(2), y, "10 kN", a, g=ease(t, S("p1", .2))); spread(cv, X(5), X(10), y, "4 kN/m" if m < .5 else "", a*(1-.72*m), ease(t, S("p1", .45), .9)); down(cv, X(7.5), y, "20 kN", a*m, 130)
    up(cv, X(0), y, "A = 13 kN" if t > va else "A = ?", a, YEL if t > va else GREEN, side="l"); up(cv, X(10), y, "B = 17 kN" if t > vb else "B = ?", a, YEL if t > vb else GREEN)
    dim(cv, X(0), X(2), y+245, "2 m", a*ease(t, S("p1", .3))); dim(cv, X(5), X(10), y+245, "5 m", a*ease(t, S("p1", .7))*(1-m)); dim(cv, X(0), X(7.5), y+300, "7.5 m", a*ease(t, S("p3", .7)), YEL); dim(cv, X(0), X(10), y+355, "10 m", a)
    text(cv, "Pause and try it", 960, 880, 70, YEL, a*win(t, S("p2"), r-.1), "Bold", "c"); note(cv, t, [(S("p3", .15), S("p4")-.1, "4 kN/m × 5 m = 20 kN, at 7.5 m from A", INK)], 880, 60)
    cards(cv, t, a, S("p4"), [(S("p4", .2), "10 × 2 = 20     20 × 7.5 = 150", INK), (S("p4", .66), "B × 10 = 20 + 150 = 170", INK), (vb, "B = 17 kN", YEL)], S("p5"), [(S("p5", .1), "10 + 20 = 30 kN down", INK), (S("p5", .45), "A + 17 = 30", INK), (va, "A = 13 kN", YEL)], 0)
    e = S.end("p2"); left = r-t
    if e < t < r: cv.drawArc(skia.Rect.MakeXYWH(1640, 60, 150, 150), -90, 360*left/(r-e), False, stroke(YEL, 14, a)); text(cv, str(max(1, math.ceil(left))), 1715, 158, 66, INK, a, "Bold", "c")
def recap(cv, t):
    a = win(t, S("q1")-.1, S("q2")-.1)
    if a > 0:
        heading(cv, "Recap", a)
        for i, (ts, h, s) in enumerate(((S("q1", .1), "Spread load?  One arrow", "At the middle of the load"), (S("q1", .38), "Moments about one support", "Gives you the other reaction"), (S("q1", .75), "Up = down", "Gives you the last one"))):
            u = a*ease(t, ts); y = 190+i*270; box(cv, 140, y, 1640, 240, PANEL, u); text(cv, str(i+1), 260, y+160, 120, YEL, u, "Bold", "c"); text(cv, h, 400, y+110, 58, INK, u, "Bold"); text(cv, s, 400, y+175, 42, MUTE, u, "SemiBold")
    a = ease(t, S("q2")-.1, .4)
    if a > 0:
        end = ease(t, S("q3"), .5); b = a*(1-end); heading(cv, "Next: inside the beam", b); heading(cv, "Thanks for watching", a*end)
        if b > 0:
            x0, k = 460, 125; y = 290; beam(cv, x0, 8, k, y, b); support(cv, x0, y, b); support(cv, x0+8*k, y, b, True); down(cv, x0+6*k, y, "", b, 80); g = ease(t, S("q2", .3), 1.2)
            for yy, pts, c, s in ((560, [(0, 10), (6, 10), (6, -30), (8, -30)], GREEN, "shear force"), (930, [(0, 0), (6, 60), (8, 0)], YEL, "bending moment")):
                z = 3.2 if c == GREEN else 2.6; line(cv, (x0, yy), (x0+8*k, yy), MUTE, 4, b); p = skia.Path(); p.moveTo(x0, yy); [p.lineTo(x0+m*k, yy-v*z) for m, v in pts]; p.lineTo(x0+8*k, yy); cv.save(); cv.clipRect(skia.Rect.MakeXYWH(x0-10, 420, (8*k+20)*g, 600)); cv.drawPath(p, fill(c, .22*b)); cv.drawPath(p, stroke(c, 9, b)); cv.restore(); text(cv, s, x0-40, yy+4, 42, c, b, "Bold", "r")
        c = a*end; box(cv, 140, 270, 1000, 562, PANEL, c, 24, DIM); text(cv, "Coming next", 640, 510, 44, MUTE, c, "Bold", "c"); text(cv, "Shear and moment diagrams", 640, 590, 56, INK, c, "Bold", "c"); cv.drawCircle(1500, 480, 150, fill(PANEL, c)); text(cv, "Subscribe", 1500, 494, 44, MUTE, c, "Bold", "c")
        text(cv, "Did you get 13 and 17?", 1500, 730, 44, INK, c, "Bold", "c"); text(cv, "Tell me in the comments", 1500, 790, 40, YEL, c, "SemiBold", "c")
def draw(cv, t):
    for s in (hook, paper, equations, ex1, ex2, over, practice, recap): s(cv, t)
    u = t/S.total; cv.drawRect(skia.Rect.MakeXYWH(0, H-8, W*u, 8), fill(YEL, .85))
if __name__ == "__main__": main("beam_reactions", draw, S.total)
