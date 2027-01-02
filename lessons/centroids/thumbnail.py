"""Makes the YouTube thumbnail: output/centroids_thumbnail.png (1280x720)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from animate import *
def thumb(cv, t):
    V = View(90, 980, 74); V.poly(cv, LSH, CARD, 1); cent(cv, V(3, 4), 64, 1); text(cv, "WHERE", 1410, 400, 210, INK, 1, "Bold", "c"); text(cv, "DOES IT", 1410, 610, 210, INK, 1, "Bold", "c"); text(cv, "BALANCE?", 1410, 820, 178, YEL, 1, "Bold", "c")
im = frame(thumb, 9).resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save("output/centroids_thumbnail.png", skia.kPNG)
