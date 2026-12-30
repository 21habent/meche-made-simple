"""Makes the YouTube thumbnail: output/zero_force_thumbnail.png (1280x720)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from animate import *
def thumb(cv, t):
    text(cv, "CROSS OUT 9", 960, 300, 250, YEL, 1, "Bold", "c"); k = 68; o = (960-12*k, 1010); P = truss(cv, 9, JR, MR, o, k, 1, "", {}, names=False, w=24)
    for x, y in ((4, 1.5), (20, 1.5)): p = (o[0]+x*k, o[1]-y*k); [line(cv, (p[0]-60, p[1]-60*s), (p[0]+60, p[1]+60*s), RED, 26) for s in (1, -1)]
im = frame(thumb, 9).resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save("output/zero_force_thumbnail.png", skia.kPNG)
