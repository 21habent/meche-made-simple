"""Makes the YouTube thumbnail: output/beam_reactions_thumbnail.png (1280x720)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from animate import *
def thumb(cv, t):
    text(cv, "WHICH SIDE?", 960, 270, 240, YEL, 1, "Bold", "c"); y = 690; box(cv, 160, y-35, 1600, 70, GREY, 1, 12); arrow(cv, (1330, 340), (1330, y-42), GREEN, 1, 1, 50, 130)
    for x, c in ((260, INK), (1660, INK)): T = skia.Path(); T.moveTo(x, y+40); T.lineTo(x-75, y+165); T.lineTo(x+75, y+165); T.close(); cv.drawPath(T, fill(BLUE)); text(cv, "?", x+(170 if x < 900 else -170), y+260, 260, c, 1, "Bold", "c")
im = frame(thumb, 9).resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save("output/beam_reactions_thumbnail.png", skia.kPNG)
