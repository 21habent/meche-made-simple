"""Shared drawing tools for every lesson."""
import json, math, os, re, subprocess, sys
from multiprocessing import Pool
import skia
W, H, FPS = 1920, 1080, 30
BG, PANEL, INK, MUTE, GREY = 0xFF10202E, 0xFF1B3143, 0xFFF2F5F7, 0xFF8FA3B3, 0xFFB9C6D0
RED, BLUE, GREEN, YEL, DIM = 0xFFFF6B6B, 0xFF5BB8FF, 0xFF5FD99A, 0xFFFFCB4D, 0xFF4A6072
F = {w: skia.Typeface.MakeFromFile(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf") for w in ("Regular", "SemiBold", "Bold")}
def ease(t, t0, dur=.5):
    x = min(1, max(0, (t-t0)/dur)); return x*x*(3-2*x)
def win(t, a, b, f=.4): return ease(t, a, f)*(1-ease(t, b-f, f))
def col(c, a=1): return (int(((c >> 24) & 255)*max(0, min(1, a))) << 24) | (c & 0xFFFFFF)
def mix(c, d, k): return 0xFF000000 | sum(int(((c >> s) & 255)*(1-k)+((d >> s) & 255)*k) << s for s in (0, 8, 16))
def fill(c, a=1): return skia.Paint(Color=col(c, a), AntiAlias=True)
def stroke(c, w, a=1, dash=None):
    p = skia.Paint(Color=col(c, a), AntiAlias=True, StrokeWidth=w, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
    if dash: p.setPathEffect(skia.DashPathEffect.Make(dash, 0))
    return p
def width(s, size, w="SemiBold"): return skia.Font(F[w], size).measureText(s)
def text(cv, s, x, y, size, c=INK, a=1, w="SemiBold", al="l"):
    if a <= .004: return
    f = skia.Font(F[w], size); f.setSubpixel(True)
    if al != "l": x -= f.measureText(s)*(.5 if al == "c" else 1)
    cv.drawString(s, x, y, f, fill(c, a))
def line(cv, p, q, c, w, a=1, dash=None):
    if a > .004: cv.drawLine(*p, *q, stroke(c, w, a, dash))
def box(cv, x, y, w, h, c=PANEL, a=1, r=18, edge=None):
    if a <= .004: return
    R = skia.Rect.MakeXYWH(x, y, w, h); cv.drawRoundRect(R, r, r, fill(c, a))
    if edge: cv.drawRoundRect(R, r, r, stroke(edge, 4, a))
def dot(cv, p, r, c, a=1):
    if a > .004: cv.drawCircle(*p, r, fill(c, a))
def arrow(cv, p, q, c, g=1, a=1, w=9, head=30):
    """arrow from p to q (head at q); g grows it 0..1"""
    dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy); l = L*g
    if l < 4 or a <= .004: return
    ux, uy = dx/L, dy/L; h = min(head, l*.7); b = h*.5; ex, ey = p[0]+ux*l, p[1]+uy*l
    pt = stroke(c, w, a); pt.setStrokeCap(skia.Paint.kButt_Cap); cv.drawLine(p[0], p[1], ex-ux*h*.8, ey-uy*h*.8, pt)
    P = skia.Path(); P.moveTo(ex, ey); P.lineTo(ex-ux*h-uy*b, ey-uy*h+ux*b); P.lineTo(ex-ux*h+uy*b, ey-uy*h-ux*b); P.close(); cv.drawPath(P, fill(c, a))
def pill(cv, s, x, y, size, c, a=1):
    if a <= .004: return
    w = width(s, size, "Bold")+size*.7; box(cv, x-w/2, y-size*.72, w, size*1.44, BG, a, size*.4, c); text(cv, s, x, y+size*.36, size, c, a, "Bold", "c")
class Cues:
    def __init__(s, name):
        D = json.load(open(f"build/{name}/cues.json")); s.c = {c["id"]: c for c in D["cues"]}; s.total = D["total"]
    def __call__(s, i, f=0.): c = s.c[i]; return c["start"]+f*(c["end"]-c["start"])
    def end(s, i): return s.c[i]["end"]
def frame(draw, t):
    s = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)); cv = s.getCanvas(); cv.clear(BG); draw(cv, t)
    return s.makeImageSnapshot()
_draw = None
def _chunk(j):
    out, a, b = j
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
        "-c:v", "libx264", "-threads", "1", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
    for n in range(a, b): p.stdin.write(frame(_draw, n/FPS).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError("ffmpeg failed")
def main(name, draw, total):
    global _draw; _draw = draw; B = f"build/{name}"
    if sys.argv[1:2] == ["still"]:
        for s in sys.argv[2:]: frame(draw, float(s)).save(f"{B}/still_{float(s):06.1f}.png", skia.kPNG)
        return
    N = math.ceil(total*FPS); k = 24; e = [N*i//k for i in range(k+1)]; J = [(f"{B}/part{i:02}.mp4", e[i], e[i+1]) for i in range(k)]
    def ok(j): return subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", j[0]], capture_output=True, text=True).stdout.strip() == str(j[2]-j[1])
    todo = [j for j in J if not (sys.argv[1:2] == ["resume"] and ok(j))]   # "resume" redraws only unfinished parts
    print("drawing", len(todo), "of", k, "parts")
    with Pool(4) as p: p.map(_chunk, todo, chunksize=1)
    open(f"{B}/parts.txt", "w").write("".join(f"file '{os.path.basename(j[0])}'\n" for j in J))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{B}/parts.txt", "-i", f"{B}/voice.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"output/{name}.mp4"], check=True)
    print("frames", N, "->", f"output/{name}.mp4")
