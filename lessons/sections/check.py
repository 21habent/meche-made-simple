"""Checks every number in the lesson: solves both trusses completely (all joints at once), then compares with the script's answers."""
import numpy as np
def solve(J, M, sup, loads):
    j = list(J); A = np.zeros((2*len(j), len(M)+3)); b = np.zeros(2*len(j))
    for k, m in enumerate(M):
        p, q = np.array(J[m[0]], float), np.array(J[m[1]], float); u = (q-p)/np.linalg.norm(q-p); A[2*j.index(m[0]):2*j.index(m[0])+2, k] = u; A[2*j.index(m[1]):2*j.index(m[1])+2, k] = -u
    n = len(M); a, c = (2*j.index(s) for s in sup); A[a, n] = A[a+1, n+1] = A[c+1, n+2] = 1
    for x, w in loads.items(): b[2*j.index(x)+1] = w
    return dict(zip(M+["Rx", "R"+sup[0], "R"+sup[1]], np.linalg.solve(A, b)))
J1 = dict(A=(0, 0), B=(4, 0), C=(8, 0), D=(12, 0), E=(16, 0), F=(4, 3), G=(8, 3), H=(12, 3)); M1 = "AB BC CD DE AF FG GH EH BF CG DH CF CH".split()
J2 = {c: (4*i, 0) for i, c in enumerate("ABCDEFG")} | {c: (4*i+4, 3) for i, c in enumerate("HIJKL")}; M2 = "AB BC CD DE EF FG AH HI IJ JK KL GL BH CI DJ EK FL CH DI DK EL".split()
r1, r2 = solve(J1, M1, "AE", dict(C=18)), solve(J2, M2, "AG", dict(B=24, C=24))
for r, want in ((r1, dict(RA=9, RE=9, FG=-24, BC=12, CF=15)), (r2, dict(RA=36, RG=12, JK=-48, DE=32, DK=20, HI=-64, BC=48, CH=20))):
    for m, v in want.items(): assert abs(r[m]-v) < 1e-9, (m, r[m], v)
print("all answers match; bars:", len(M1), len(M2))
