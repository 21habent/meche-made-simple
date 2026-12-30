"""Checks every zero-force count and value in the lesson and its Short by solving each truss completely."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../sections"))
from check import solve
R = {c: (4*i, 0) for i, c in enumerate("ABCDEFG")} | dict(H=(4, 3), I=(8, 6), J=(12, 9), K=(16, 6), L=(20, 3)); MR = "AB BC CD DE EF FG AH HI IJ JK KL GL BH CI DJ EK FL CH DI DK EL".split()
F = {c: (4*i, 0) for i, c in enumerate("ABCDE")} | {c: (4*i, 3) for i, c in enumerate("FGHIJ")}; MF = "AB BC CD DE FG GH HI IJ AF BG CH DI EJ AG CG CI EI".split()
T = {c: (4*i, 0) for i, c in enumerate("ABCDE")} | dict(F=(4, 3), G=(8, 6), H=(12, 3)); MT = "AB BC CD DE AF FG GH EH BF CG DH CF CH".split()
def zeros(r, M): return {m for m in M if abs(r[m]) < 1e-9}
a, c, p, f, t = solve(R, MR, "AG", dict(J=24)), solve(R, MR, "AG", dict(D=24)), solve(R, MR, "AG", dict(C=24)), solve(F, MF, "AE", dict(C=24)), solve(T, MT, "AE", dict(C=18))
nine = set("BH CH CI DI FL EL EK DK DJ".split())
assert len(MR) == 21 and zeros(a, MR) == nine
assert zeros(c, MR) == nine-{"DJ"} and abs(c["DJ"]-24) < 1e-9
assert zeros(p, MR) == set("BH CH FL EL EK DK".split())
assert len(MF) == 17 and zeros(f, MF) == set("AF FG IJ EJ BG DI CH".split()) and abs(f["RA"]-12) < 1e-9 and abs(f["AG"]+20) < 1e-9
assert zeros(t, MT) == set("BF DH CF CH".split()) and abs(t["CG"]-18) < 1e-9
print("all zero-force counts and values match")
