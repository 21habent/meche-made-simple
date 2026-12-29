"""Makes the YouTube thumbnail: output/sections_thumbnail.png (1280x720)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from animate import *
def thumb(cv, t):
    text(cv, "1 CUT", 960, 420, 430, YEL, 1, "Bold", "c"); k = 69; o = (960-12*k, 900)
    truss(cv, 0, J2, M2, o, k, 1, "", {}, dict(JK=1), (14, 62), False, w=26); x = o[0]+14*k
    line(cv, (x, 680), (x, 1000), INK, 14, 1, [34, 30]); box(cv, x-85, 475, 170, 170, YEL, 1, 30); text(cv, "?", x, 622, 170, BG, 1, "Bold", "c")
im = frame(thumb, 0).resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save("output/sections_thumbnail.png", skia.kPNG)
