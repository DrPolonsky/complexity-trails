#!/usr/bin/env python3
"""audit_K-30_exact_cells.py -- auditor's check of the upper bounds behind the cells that
notes/k/K-30-tiny-squares.md, section 2, calls "exact by bounds" (K-30, run 354).

For each of the 13 G-class representatives with D(h) = 2 (NPN classes 0, 2, 7 of the note):
find a formula of h of depth 2 and one of ~h of depth 2 (exhaustive over complete trees of
depth 2: 2^3 gate choices x 6^4 leaf choices = 10368 trees), substitute them into the
depth-2 formula of h (outer), and check on all 512 inputs that the result computes h<>h and
has depth 4.  For the 10 representatives with L(h) = 3: the same with formulas of 3 leaves
(exhaustive over the two tree shapes with 3 leaves), giving a formula of 9 leaves.
Cases: 13 + 10 representatives; at most 10368 trees per search.
Run: python3 audit_K-30_exact_cells.py
"""
import itertools

REPS_D2 = [1, 2, 8, 128, 7, 11, 14, 42, 138, 168, 27, 46, 172]
REPS_L3 = [1, 2, 8, 128, 7, 11, 14, 42, 138, 168]
LITS = [("lit", p, s) for p in range(3) for s in (0, 1)]


def ev(t, x, base=0):
    if t[0] == "lit":
        return ((x >> (base + t[1])) & 1) ^ t[2]
    a, b = ev(t[1], x, base), ev(t[2], x, base)
    return a & b if t[0] == "and" else a | b


def word(t):
    return sum(ev(t, x) << x for x in range(8))


def depth(t):
    return 0 if t[0] == "lit" else 1 + max(depth(t[1]), depth(t[2]))


def leaves(t):
    return 1 if t[0] == "lit" else leaves(t[1]) + leaves(t[2])


def trees_depth2():
    for g in itertools.product(("and", "or"), repeat=3):
        for l in itertools.product(LITS, repeat=4):
            yield (g[0], (g[1], l[0], l[1]), (g[2], l[2], l[3]))


def trees_3leaves():
    for g in itertools.product(("and", "or"), repeat=2):
        for l in itertools.product(LITS, repeat=3):
            yield (g[0], l[0], (g[1], l[1], l[2]))
            yield (g[0], (g[1], l[0], l[1]), l[2])


def find(gen, w):
    for t in gen():
        if word(t) == w:
            return t
    return None


def subst(outer, f_pos, f_neg):
    """outer: formula in y_0..y_2; replace y_i by f_pos on block i, ~y_i by f_neg on block i."""
    if outer[0] == "lit":
        i, s = outer[1], outer[2]
        return ("blk", i, f_neg if s else f_pos)
    return (outer[0], subst(outer[1], f_pos, f_neg), subst(outer[2], f_pos, f_neg))


def ev9(t, x):
    if t[0] == "blk":
        return ev(t[2], x, 3 * t[1])
    a, b = ev9(t[1], x), ev9(t[2], x)
    return a & b if t[0] == "and" else a | b


def d9(t):
    return depth(t[2]) if t[0] == "blk" else 1 + max(d9(t[1]), d9(t[2]))


def l9(t):
    return leaves(t[2]) if t[0] == "blk" else l9(t[1]) + l9(t[2])


def square(h):
    return [(h >> sum(((h >> ((x >> (3 * i)) & 7)) & 1) << i for i in range(3))) & 1 for x in range(512)]


for name, reps, gen, want in (("depth", REPS_D2, trees_depth2, "depth 4"), ("leaves", REPS_L3, trees_3leaves, "9 leaves")):
    ok = 0
    for h in reps:
        fp, fn = find(gen, h), find(gen, 255 ^ h)
        assert fp is not None and fn is not None, h
        s = subst(fp, fp, fn)
        good = all(ev9(s, x) == v for x, v in enumerate(square(h)))
        print("%-6s rep %3d: substituted formula computes h<>h on all 512 inputs: %s; depth %d; leaves %d" % (name, h, good, d9(s), l9(s)))
        ok += good and (d9(s) <= 4 if name == "depth" else l9(s) <= 9)
    print("%s: %d of %d representatives have a verified formula with %s or less" % (name, ok, len(reps), want))
