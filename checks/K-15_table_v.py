#!/usr/bin/env python3
"""
K-15 part (v): the table of item 4 of seed N28.  Exact integer arithmetic.

n = 2^b, k levels, L = ceil(log2 b).
Depth.  N27:  kb + 6k + L + 1.   Level by level (N24 claim 3):  k(b + L).
        N27 is strictly below iff (k-1)L > 6k+1.
Size.   N27 remark 1:  2b * C(5k,k) * (2n)^k.   Level by level:  (nb)^k.
        Divide by n^k:  N27 strictly below iff 2b * C(5k,k) * 2^k < b^k.
For every b the script finds the least k with a strict win, and checks that the win
holds for every larger k in the scanned range (k <= KMAX).
Pure standard library.  Usage: python3 K-15_table_v.py
"""
import math

def clog2(v): return (v - 1).bit_length()
KMAX = 2000

print("DEPTH.  N27 = kb+6k+L+1 vs level by level k(b+L), L = ceil(log2 b).")
print("  L    b range          least k with N27 < LbL   (checked for k <= 400)")
seen = {}
for L in range(0, 21):
    lo = 1 if L == 0 else 2 ** (L - 1) + 1; hi = 2 ** L
    b = lo  # the comparison depends on b only through L
    wins = [k for k in range(1, 401) if k * b + 6 * k + L + 1 < k * (b + L)]
    for k in range(1, 401):  # sanity: same answer for the largest b with this L
        assert (k * hi + 6 * k + L + 1 < k * (hi + L)) == (k in wins)
        assert (k in wins) == ((k - 1) * L > 6 * k + 1)
    least = wins[0] if wins else None
    if least is not None: assert wins == list(range(least, 401))
    print(f"  {L:2d}   b in [{lo}, {hi}]".ljust(30), least if least else "none for k <= 400")
    seen[L] = least

print()
print("SIZE.  N27 remark 1: 2b C(5k,k) (2n)^k  vs  level by level (nb)^k.")
print("  b    least k with N27 < LbL (k <= %d)   holds for all larger k <= %d   max_k b^k/(2b C(5k,k) 2^k) if never" % (KMAX, KMAX))
first_b = None
for b in range(1, 41):
    binom = 1  # C(5k,k) for k=0
    least = None; always_after = True; best = None
    for k in range(1, KMAX + 1):
        binom = math.comb(5 * k, k)
        lhs = 2 * b * binom * 2 ** k; rhs = b ** k
        win = lhs < rhs
        if win and least is None: least = k
        if least is not None and not win: always_after = False
        if b <= 24 and k <= 400:
            from fractions import Fraction
            q = Fraction(rhs, lhs)
            if best is None or q > best[0]: best = (q, k)
    if least is not None and first_b is None: first_b = b
    extra = "" if least is not None else f"max ratio {float(best[0]):.4g} at k={best[1]} (k<=400)"
    print(f"  {b:3d}  {str(least):>8}                        {always_after if least else '-'}        {extra}")
print()
print("Least b with a size win for some k <= %d:" % KMAX, first_b)
print("Limit of C(5k+5,k+1)/C(5k,k):", 5 ** 5 / 4 ** 4, " so 2*limit =", 2 * 5 ** 5 / 4 ** 4)
print("DONE")
