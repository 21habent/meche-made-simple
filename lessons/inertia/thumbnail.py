"""Makes the YouTube thumbnail: output/inertia_thumbnail.png (1280x720)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from animate import *
def thumb(cv, t):
    text(cv, "100× STIFFER", 960, 290, 232, YEL, 1, "Bold", "c"); ruler(cv, 90, 520, 760, 24, 230, 1); arrow(cv, (470, 520), (470, 738), GREEN, 1, 1, 34, 90); ruler(cv, 1070, 600, 760, 200, 0, 1); arrow(cv, (1450, 400), (1450, 592), GREEN, 1, 1, 34, 90); text(cv, "same ruler", 960, 1000, 110, INK, 1, "Bold", "c")
im = frame(thumb, 9).resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save("output/inertia_thumbnail.png", skia.kPNG)
