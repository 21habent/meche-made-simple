"""Makes the YouTube thumbnail: output/shear_moment_thumbnail.png (1280x720)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from animate import *
def thumb(cv, t):
    text(cv, "NO CALCULUS", 960, 290, 236, YEL, 1, "Bold", "c"); X = lambda m: 180+m*260; b = 720
    area(cv, C1.v, X, b, 46, 0, 2, GREEN, .55); line(cv, (X(0), b), (X(6), b), INK, 10); outline(cv, C1.v, X, b, 46, 6, GREEN, 1, 26); text(cv, "AREA", X(1), b-92, 150, INK, 1, "Bold", "c")
im = frame(thumb, 9).resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save("output/shear_moment_thumbnail.png", skia.kPNG)
