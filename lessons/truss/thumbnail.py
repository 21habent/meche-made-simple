"""Makes the YouTube thumbnail: output/truss_thumbnail.png (1280x720)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from animate import *
def thumb(cv, t):
    text(cv, "WHICH BAR", 90, 235, 190, INK, 1, "Bold"); text(cv, "DOES NOTHING?", 90, 425, 190, YEL, 1, "Bold")
    k = 135; P = truss(cv, 9, J1, M1, "AC", 420, 975, k, 1, {}, names=False, w=30)
    [dot(cv, P[j], 30, INK) for j in P]; [dot(cv, P[j], 14, BG) for j in P]
    text(cv, "?", 838, 925, 180, YEL, 1, "Bold", "c"); text(cv, "?", 1082, 925, 180, YEL, 1, "Bold", "c")
    box(cv, 1500, 560, 340, 140, YEL, 1, 26); text(cv, "3 STEPS", 1670, 654, 70, BG, 1, "Bold", "c")
im = frame(thumb, 9).resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save("output/truss_thumbnail.png", skia.kPNG)
