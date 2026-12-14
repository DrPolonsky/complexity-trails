#!/usr/bin/env python3
"""audit_K-30_classes.py -- auditor's own recount for K-30, part (iv) (run 354).

Written without reusing checks/K-30b_classes3.py.  Convention as in the note: a function h on
3 bits is the 8-bit word with bit x equal to h(x); variable p is bit p of x.
Model: De Morgan formulas, fan-in 2 AND/OR, leaves are literals, no constants.

Method (different from the builder's closure by levels):
- D and L by fixpoint relaxation over all 256 x 256 pairs (Bellman-Ford style):
  D(f) = min(D(a) AND/OR D(b)) = min over a op b = f of 1 + max(D(a), D(b)),
  L(f) = min over a op b = f of L(a) + L(b); literals have D = 0, L = 1.  Iterate until no
  value changes.  Cases: 256 functions, 65536 ordered pairs per sweep, two operations.
- Classes by canonical forms (least word in the orbit) under G = S_3 x {id, duality}
  (order 12) and under NPN (order 96), with the group elements applied to input points.
  Burnside counts are printed as a second count of the classes.
- For each G-class: the bounds on the square used in the note, recomputed:
  upper 2 D(h), L(h)^2; lower max(9, ceil(Khrapchenko over the 255 sets W^3), restriction
  bound min sum_i max(l, 3 m_i) over m_i >= 1, sum m_i >= l), and D >= max(4, ceil(log2 L_low)).
  Khrapchenko recomputed here with the edge count taken from the ones' side.
- The rows are compared with the lines of checks/K-30b_classes3.log.
Run: python3 audit_K-30_classes.py <path of K-30b_classes3.log>
"""
import itertools
import math
import re
import sys

FULL = 255
lit = []
for p in range(3):
    w = 0
    for x in range(8):
        if (x >> p) & 1:
            w |= 1 << x
    lit += [w, FULL ^ w]
INF = 99
D = [INF] * 256
L = [INF] * 256
for w in lit:
    D[w] = 0
    L[w] = 1
changed = True
while changed:
    changed = False
    for a in range(256):
        if D[a] == INF and L[a] == INF:
            continue
        for b in range(256):
            if D[b] == INF and L[b] == INF:
                continue
            for f in (a & b, a | b):
                if D[a] < INF and D[b] < INF and 1 + max(D[a], D[b]) < D[f]:
                    D[f] = 1 + max(D[a], D[b]); changed = True
                if L[a] < INF and L[b] < INF and L[a] + L[b] < L[f]:
                    L[f] = L[a] + L[b]; changed = True
assert max(D) < INF and max(L) < INF
print("D distribution:", {v: D.count(v) for v in sorted(set(D))})
print("L distribution:", {v: L.count(v) for v in sorted(set(L))})
MAJ, XOR = 0b11101000, 0b10010110
print("D(MAJ3)=%d L(MAJ3)=%d D(XOR3)=%d L(XOR3)=%d" % (D[MAJ], L[MAJ], D[XOR], L[XOR]))


def val(h, x):
    return (h >> x) & 1


def apply(h, perm, neg_in, neg_out):
    # g(x) = neg_out XOR h(y), y_p = x_{perm[p]} XOR neg_in_p
    g = 0
    for x in range(8):
        y = 0
        for p in range(3):
            y |= (((x >> perm[p]) & 1) ^ ((neg_in >> p) & 1)) << p
        g |= (val(h, y) ^ neg_out) << x
    return g


PERMS = list(itertools.permutations(range(3)))
Gelems = [(s, 0, 0) for s in PERMS] + [(s, 7, 1) for s in PERMS]    # duality = negate all inputs and the output
NPNelems = [(s, a, o) for s in PERMS for a in range(8) for o in (0, 1)]
allvars = [h for h in range(256) if all(any(val(h, x) != val(h, x ^ (1 << p)) for x in range(8)) for p in range(3))]
print("functions depending on all 3 variables:", len(allvars))
canG = {h: min(apply(h, *g) for g in Gelems) for h in allvars}
canN = {h: min(apply(h, *g) for g in NPNelems) for h in allvars}
repsG = sorted(set(canG.values()))
repsN = sorted(set(canN.values()))
S = set(allvars)
burnG = sum(sum(1 for h in allvars if apply(h, *g) == h) for g in Gelems) / len(Gelems)
burnN = sum(sum(1 for h in allvars if apply(h, *g) == h) for g in NPNelems) / len(NPNelems)
print("G-classes: %d (Burnside %.3f); NPN classes: %d (Burnside %.3f)" % (len(repsG), burnG, len(repsN), burnN))
for c in repsG:
    orb = {apply(c, *g) for g in Gelems}
    assert len({D[h] for h in orb}) == 1 and len({L[h] for h in orb}) == 1
for c in repsN:
    orb = {apply(c, *g) for g in NPNelems}
    assert len({D[h] for h in orb}) == 1 and len({L[h] for h in orb}) == 1


def square(h):
    return [val(h, sum(val(h, (x >> (3 * i)) & 7) << i for i in range(3))) for x in range(512)]


def khr(tab):
    best = 0.0
    for W in range(1, 256):
        inW = [(z >> 0) for z in range(8) if (W >> z) & 1]
        Q = [x for x in range(512) if all(((x >> (3 * i)) & 7) in inW for i in range(3))]
        ones = [x for x in Q if tab[x]]
        zs = set(x for x in Q if not tab[x])
        if not ones or not zs:
            continue
        e = sum(1 for x in ones for p in range(9) if (x ^ (1 << p)) in zs)
        best = max(best, e * e / (len(ones) * len(zs)))
    return best


def restr(l):
    return min(sum(max(l, 3 * m) for m in ms) for ms in itertools.product(range(1, l + 1), repeat=3) if sum(ms) >= l)


mine = {}
for c in repsG:
    k = khr(square(c))
    Llow = max(9, math.ceil(k - 1e-9), restr(L[c]))
    Dlow = max(4, math.ceil(math.log2(Llow)))
    mine[c] = (D[c], L[c], Dlow, 2 * D[c], Llow, L[c] ** 2, canN[c])
# NPN rows of the note: G-reps grouped by NPN class
byN = {}
for c in repsG:
    byN.setdefault(canN[c], []).append(c)
for n in sorted(byN, key=lambda n: (D[n], L[n], n)):
    cs = byN[n]
    print("NPN class of %3d: G-classes %s; D(h)=%d L(h)=%d; D(sq) lower %s upper %d; L(sq) lower %s upper %d" % (
        n, cs, D[n], L[n], sorted({mine[c][2] for c in cs}), 2 * D[n], sorted({mine[c][4] for c in cs}), L[n] ** 2))
# examples of the note
ite = sum(((x & 1) and ((x >> 1) & 1) or (not (x & 1)) and ((x >> 2) & 1)) << x for x in range(8))
ex = {"AND3": 0b10000000, "x0&(x1|x2)": sum((((x & 1) and ((x >> 1) & 1 or (x >> 2) & 1)) and 1 or 0) << x for x in range(8)),
      "ite(x0,x1,x2)": ite, "MAJ3": MAJ, "XOR3": XOR}
for k, h in ex.items():
    print("example %-14s word %3d, NPN class of %3d, G-class of %3d, D=%d L=%d" % (k, h, canN[h], canG[h], D[h], L[h]))
print("functions with D=2 and L=4 that depend on all 3 variables: %d, in G-classes %s" % (
    sum(1 for h in allvars if D[h] == 2 and L[h] == 4), sorted({canG[h] for h in allvars if D[h] == 2 and L[h] == 4})))
print("D(h)=3 kernels: restriction bound values %s" % sorted({restr(L[h]) for h in allvars if D[h] == 3}))
# compare with the builder's log
if len(sys.argv) > 1:
    rx = re.compile(r"^\s*(\d+) ([01]{8}) \|G\|=\s*(\d+) npn=\s*(\d+) mono=(\d) sd=(\d)\s+D=(\d) L=\s*(\d+)\s+D\(sq\) in \[(\d+),(\d+)\]\s+L\(sq\) in \[(\d+),(\d+)\]")
    theirs = {}
    for line in open(sys.argv[1]):
        m = rx.match(line)
        if m:
            g = list(map(int, [m.group(1)] + list(m.groups()[2:])))
            theirs[g[0]] = (g[5], g[6], g[7], g[8], g[9], g[10])
    diff = [c for c in repsG if c not in theirs or theirs[c] != mine[c][:6]]
    print("rows in the builder's log: %d; my G-representatives: %d; rows that differ (D, L, D(sq) lo/hi, L(sq) lo/hi): %s" % (
        len(theirs), len(repsG), diff if diff else "none"))
    print("G-representatives equal as sets:", set(theirs) == set(repsG))

# Part (iii): the 25-leaf formula, built as a tree, evaluated on all 512 inputs.
def M5(a, b, c):                      # (a AND b) OR (c AND (a OR b)), trees as tuples
    return ("or", ("and", a, b), ("and", c, ("or", a, b)))


def ev_t(t, x):
    if t[0] == "var":
        return (x >> t[1]) & 1
    l, r = ev_t(t[1], x), ev_t(t[2], x)
    return (l & r) if t[0] == "and" else (l | r)


def leaves_t(t):
    return 1 if t[0] == "var" else leaves_t(t[1]) + leaves_t(t[2])


def depth_t(t):
    return 0 if t[0] == "var" else 1 + max(depth_t(t[1]), depth_t(t[2]))


inner = [M5(("var", 3 * i), ("var", 3 * i + 1), ("var", 3 * i + 2)) for i in range(3)]
f25 = M5(*inner)
FT = square(MAJ)
print("25-leaf formula: leaves %d, depth %d, monotone, equals MAJ3<>MAJ3 on all 512 inputs: %s" % (
    leaves_t(f25), depth_t(f25), all(ev_t(f25, x) == FT[x] for x in range(512))))

# Section 2 of the note: the squares of the four G-classes of the MAJ3 family.
for h in (23, 43, 142):
    s = square(h)
    masks = [c for c in range(512) if all(s[x] == FT[x ^ c] for x in range(512))]
    print("square of %3d equals MAJ3<>MAJ3 with the inputs in the masks %s negated (bit p of the mask = input p)" % (
        h, [format(c, "09b")[::-1] for c in masks]))
