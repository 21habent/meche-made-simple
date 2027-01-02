"""Makes the YouTube thumbnail: output/bending_stress_thumbnail.png (1280x720)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from animate import *
def thumb(cv, t):
    concrete(cv, 120, 190, 1680, 330, 40, 1, 1); text(cv, "CRACKS HERE", 960, 900, 236, YEL, 1, "Bold", "c"); arrow(cv, (960, 715), (960, 590), YEL, 1, 1, 40, 90)
im = frame(thumb, 9).resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save("output/bending_stress_thumbnail.png", skia.kPNG)
