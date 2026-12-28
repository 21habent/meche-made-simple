"""STEP 2: draw every frame, timed to the narration. 4 workers each draw a quarter of the video.
   python3 2_animate.py            -> full video (silent)
   python3 2_animate.py still 25   -> one picture at 25 seconds, for checking"""
import json, math, subprocess, sys
from multiprocessing import Pool
import skia
W, H, FPS, WORKERS = 1920, 1080, 30, 4
D = json.load(open("build/cues.json")); C = {c["id"]: c for c in D["cues"]}; TOTAL = D["total"]
BG, INK, MUTE, CRATE = 0xFF10202E, 0xFFF2F5F7, 0xFF8FA3B3, 0xFFC98F4E
RED, BLUE, GREEN, YEL = 0xFFFF6B6B, 0xFF5BB8FF, 0xFF5FD99A, 0xFFFFCB4D
def face(w):
    return skia.Typeface.MakeFromFile(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf")
F = {w: face(w) for w in ("Regular", "SemiBold", "Bold")}
S = lambda i: C[i]["start"]
def at(i, frac): return C[i]["start"] + frac*(C[i]["end"]-C[i]["start"])
def ease(t, t0, dur=.6):
    x = min(1, max(0, (t-t0)/dur)); return x*x*(3-2*x)
def col(c, a): return (int(((c >> 24) & 255)*a) << 24) | (c & 0xFFFFFF)
late = lambda g: max(0, (g-.65)/.35)   # labels wait for their arrow
def text(cv, s, x, y, size, c=INK, a=1, w="SemiBold", align="l"):
    if a <= 0: return
    f = skia.Font(F[w], size); f.setSubpixel(True)
    if align != "l": x -= f.measureText(s)*(.5 if align == "c" else 1)
    cv.drawString(s, x, y, f, skia.Paint(Color=col(c, a), AntiAlias=True))
def line(cv, x0, y0, x1, y1, c, w, a=1, dash=None):
    if a <= 0: return
    p = skia.Paint(Color=col(c, a), AntiAlias=True, StrokeWidth=w, Style=skia.Paint.kStroke_Style)
    if dash: p.setPathEffect(skia.DashPathEffect.Make(dash, 0))
    cv.drawLine(x0, y0, x1, y1, p)
def arrow(cv, x, y, dx, dy, c, g, w=11, a=1, dash=None):
    """force arrow from (x,y); g grows it from 0 to 1"""
    L = math.hypot(dx, dy)*g
    if L < 4 or a <= 0: return
    ux, uy = dx/math.hypot(dx, dy), dy/math.hypot(dx, dy); h = min(34, L*.7); b = h*.5
    ex, ey = x+ux*L, y+uy*L
    line(cv, x, y, ex-ux*h*.8, ey-uy*h*.8, c, w, a, dash)
    p = skia.Path(); p.moveTo(ex, ey); p.lineTo(ex-ux*h-uy*b, ey-uy*h+ux*b); p.lineTo(ex-ux*h+uy*b, ey-uy*h-ux*b); p.close()
    cv.drawPath(p, skia.Paint(Color=col(c, a), AntiAlias=True))
CX, CY, HW, HH = 1290, 560, 110, 90          # crate centre and half-size
K = 3.7                                      # pixels per newton: arrows are to scale
T30 = math.radians(30)
def crate(cv, a, ghost):
    r = skia.Rect.MakeLTRB(CX-HW, CY-HH, CX+HW, CY+HH)
    cv.drawRoundRect(r, 8, 8, skia.Paint(Color=col(CRATE, a*(1-.72*ghost)), AntiAlias=True))
    cv.drawRoundRect(r, 8, 8, skia.Paint(Color=col(0xFFE9B97C, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5))
    pa = a*(1-ghost)
    for i in (-1, 1): line(cv, CX-HW+4, CY+i*34, CX+HW-4, CY+i*34, 0xFF9A6A35, 4, pa)
    text(cv, "10 kg", CX, CY+14, 40, 0xFF2B1B08, pa, "Bold", "c")
def draw(cv, t):
    cv.clear(BG)
    # --- title card ---
    ta = 1-ease(t, S("setup1")-.45, .4)
    if ta > 0:
        text(cv, "Free-Body Diagrams", W/2, 520, 128, INK, ta*ease(t, .1), "Bold", "c")
        g = ease(t, at("hook1", .6), .7); line(cv, W/2-330*g, 575, W/2+330*g, 575, YEL, 8, ta)
        text(cv, "Statics in one minute", W/2, 665, 50, MUTE, ta*ease(t, .7), "Regular", "c")
    m = ease(t, S("setup1")-.1, .5)
    if m <= 0: return
    # --- left panel: the three steps ---
    text(cv, "Free-body diagram", 110, 150, 60, INK, m, "Bold")
    rec = S("recap")
    steps = [("Isolate the object", "Remove the floor and rope", S("iso"), S("weight"), at("recap", .16)),
             ("Add the weight", "W = mg = 10 × 9.81 = 98.1 N", S("weight"), S("contact"), at("recap", .45)),
             ("Replace each contact", "Rope → tension.  Floor → N and f", S("contact"), S("mistake1"), at("recap", .63))]
    for i, (h, sub, t0, t1, tr) in enumerate(steps):
        a = m*ease(t, t0-.1); y = 270+i*135
        on = ease(t, t0-.1, .3)*(1-ease(t, t1-.1, .3)) if t < rec else ease(t, tr, .3)
        br = .55+.45*on
        cv.drawCircle(140, y-14, 32, skia.Paint(Color=col(YEL, a*br), AntiAlias=True))
        text(cv, str(i+1), 140, y+1, 40, BG, a, "Bold", "c")
        text(cv, h, 200, y, 46, INK, a*br, "Bold"); text(cv, sub, 200, y+46, 34, MUTE, a*(.7+.3*on), "Regular")
    sa = m*ease(t, S("setup2"))*(1-ease(t, S("iso")-.5, .4))
    text(cv, "Given", 110, 270, 46, YEL, m*(1-ease(t, S("iso")-.5, .4)), "Bold")
    text(cv, "Crate: 10 kg, rough floor", 110, 335, 40, INK, m*(1-ease(t, S("iso")-.5, .4)), "Regular")
    text(cv, "Rope: 50 N at 30°", 110, 395, 40, INK, sa, "Regular")
    text(cv, "Crate stays still", 110, 455, 40, INK, sa*ease(t, at("setup2", .75)), "Regular")
    # --- the real scene, which gets removed in step one ---
    off = ease(t, at("iso", .4), 1.0); w = m*(1-off); fy = CY+HH+3+off*120
    line(cv, CX-430, fy, CX+430, fy, MUTE, 6, w)
    for x in range(CX-420, CX+430, 34): line(cv, x, fy+4, x-22, fy+28, MUTE, 3, w)
    rg = ease(t, S("setup2")+.1, .8); ra = w
    ex, ey = CX+HW+300*math.cos(T30)*rg+off*120, CY-300*math.sin(T30)*rg-off*70
    line(cv, CX+HW+off*120, CY-off*70, ex, ey, 0xFFD9C7A0, 10, ra*(rg > 0))
    aa = ra*ease(t, at("setup2", .45))
    line(cv, CX+HW, CY, CX+HW+190, CY, MUTE, 3, aa, [10, 8])
    if aa > 0:
        cv.drawArc(skia.Rect.MakeLTRB(CX+HW-120, CY-120, CX+HW+120, CY+120), -30, 30, False,
                   skia.Paint(Color=col(YEL, aa), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4))
    text(cv, "30°", CX+HW+134, CY-22, 36, YEL, aa); text(cv, "50 N", ex+18, ey+6, 44, INK, ra*ease(t, at("setup2", .25)))
    crate(cv, m, ease(t, S("weight")-.5, .5))
    # --- the forces ---
    pulse = lambda i: 11+5*max(0, 1-abs(t-S(i)-1.1)/.5)
    gw = ease(t, at("weight", .3), .8); arrow(cv, CX, CY, 0, 98.1*K, RED, gw, pulse("weight"))
    text(cv, "W = 98.1 N", CX+30, CY+98.1*K-20, 44, RED, late(gw), "Bold")
    gt = ease(t, at("tension", .3), .8); tx, ty = 50*K*math.cos(T30), -50*K*math.sin(T30)
    arrow(cv, CX, CY, tx, ty, YEL, gt, pulse("tension")); text(cv, "T = 50 N", CX+tx+20, CY+ty+4, 44, YEL, late(gt), "Bold")
    gn = ease(t, at("normal", .55), .8); arrow(cv, CX, CY, 0, -73.1*K, BLUE, gn, pulse("normal"))
    k = ease(t, at("mistake2", .72), .4)
    text(cv, "N", CX+30, CY-73.1*K+26, 44, BLUE, late(gn)*(1-k), "Bold"); text(cv, "N = 73.1 N", CX+30, CY-73.1*K+26, 44, BLUE, k, "Bold")
    gf = ease(t, at("friction", .1), .8); arrow(cv, CX, CY, -50*math.cos(T30)*K, 0, GREEN, gf, pulse("friction"))
    text(cv, "f", CX-50*math.cos(T30)*K-24, CY+15, 48, GREEN, late(gf), "Bold", "r")
    if gw > 0: cv.drawCircle(CX, CY, 13, skia.Paint(Color=col(INK, gw), AntiAlias=True))
    text(cv, "Forces drawn to scale from the crate's centre", CX, 1010, 28, MUTE, gw, "Regular", "c")
    # --- the common mistake ---
    q = ease(t, S("mistake1")); 
    if q > 0:
        cv.drawRoundRect(skia.Rect.MakeLTRB(100, 660, 820, 960), 20, 20, skia.Paint(Color=col(0xFF1B3143, q), AntiAlias=True))
        text(cv, "Common mistake", 140, 725, 36, RED, q, "Bold")
        text(cv, "N = W", 140, 795, 52, INK, q, "Bold"); x = ease(t, at("mistake1", .55), .4)
        line(cv, 132, 778, 132+175*x, 778, RED, 7, q*(x > 0))
        v = ease(t, at("mistake2", .1)); text(cv, "Rope lifts:  50 sin 30° = 25 N", 140, 862, 38, YEL, v)
        text(cv, "N = 98.1 − 25 = 73.1 N", 140, 922, 42, BLUE, ease(t, at("mistake2", .6)), "Bold")
        # upward part of the tension
        line(cv, CX+tx, CY, CX, CY, YEL, 4, v*.8*(1-ease(t, rec)), [10, 8])
        arrow(cv, CX+tx, CY, 0, ty, YEL, v, 6, 1-ease(t, rec)); text(cv, "25 N", CX+tx+18, CY-28, 34, YEL, v*(1-ease(t, rec)))
def render(n):
    s = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    draw(s.getCanvas(), n/FPS); return s
def chunk(j):
    i, a, b = j; out = f"build/part{i}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-threads", "1", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
    for n in range(a, b): p.stdin.write(render(n).makeImageSnapshot().tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit("ffmpeg failed")
    return out
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]:
        for s in sys.argv[2:]: render(int(float(s)*FPS)).makeImageSnapshot().save(f"build/still_{s}.png", skia.kPNG)
        sys.exit()
    N = math.ceil(TOTAL*FPS); e = [N*i//WORKERS for i in range(WORKERS+1)]
    with Pool(WORKERS) as p: parts = p.map(chunk, [(i, e[i], e[i+1]) for i in range(WORKERS)])
    open("build/parts.txt", "w").write("".join(f"file '{x.split('/')[1]}'\n" for x in parts))
    print("frames", N)
