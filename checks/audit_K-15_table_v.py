#!/usr/bin/env python3
"""Audit of K-15 part (v), written independently.  Exact integer / rational arithmetic.
Depth: N27 bound kb+6k+l+1 against level by level k(b+l), l = ceil(log2 b).
Size:  2b C(5k,k) (2n)^k against (nb)^k, i.e. 2b C(5k,k) 2^k < b^k.
"""
from fractions import Fraction
from math import comb

def clog(b):
    l = 0
    while (1 << l) < b: l += 1
    return l

print("DEPTH: least k (k <= 1000) with N27 strictly below, for every b in each range of l")
for l in range(0, 21):
    bs = [b for b in ((1 << (l - 1)) + 1 if l else 1, 1 << l)]
    res = set()
    for b in bs:
        assert clog(b) == l
        ks = [k for k in range(1, 1001) if k * b + 6 * k + l + 1 < k * (b + l)]
        if ks: assert ks == list(range(ks[0], 1001))
        res.add(ks[0] if ks else None)
    assert len(res) == 1
    closed = (l + 1) // (l - 6) + 1 if l > 6 else None   # least k with k(l-6) > l+1
    r = res.pop(); assert r == closed
    print(f"  l={l:2d} b in [{bs[0]},{bs[-1]}]: least k = {r}  (closed form {closed})")

print("SIZE: b <= 40, k <= 2000")
for b in range(1, 41):
    least = None; after = True; best = (Fraction(0), 0)
    for k in range(1, 2001):
        lhs = 2 * b * comb(5 * k, k) * 2 ** k; rhs = b ** k
        if lhs < rhs:
            if least is None: least = k
        elif least is not None: after = False
        if k <= 400 and least is None:
            q = Fraction(rhs, lhs)
            if q > best[0]: best = (q, k)
    print(f"  b={b:2d}: least k = {least}, win for all larger k <= 2000: {after if least else '-'}"
          + ("" if least else f", max ratio for k<=400 = {float(best[0]):.4f} at k={best[1]}"))

r = Fraction(5 ** 5, 4 ** 4)
print("limit of C(5k+5,k+1)/C(5k,k) =", r, "=", float(r), "; times 2 =", 2 * r, "=", float(2 * r))
for k in (10, 100, 1000, 10000):
    print(f"  k={k}: ratio C(5k+5,k+1)/C(5k,k) = {float(Fraction(comb(5*k+5, k+1), comb(5*k, k))):.6f}")
print("C(5k,k) <= (5^5/4^4)^k for k <= 300:", all(comb(5 * k, k) * 4 ** (4 * k) <= 5 ** (5 * k) for k in range(1, 301)))
print("DONE")
