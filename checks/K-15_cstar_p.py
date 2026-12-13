#!/usr/bin/env python3
"""K-15 part (iv): the first-moment constant c*(p): the root c > 1/p of c * D(1/c || p) = 1,
D the binary Kullback-Leibler divergence in bits.  P[Bin(ck,p) < k] = 2^(-k c D(1/c||p) + o(k)),
so c*(p) is where the union bound over 2^(k-1) paths stops decaying.  c*(1/2) is the c* of N27
remark 3 (c (1 - H(1/c)) = 1).  Bisection in floating point."""
import math
def D(a, p): return a * math.log2(a / p) + (1 - a) * math.log2((1 - a) / (1 - p))
def cstar(p):
    lo, hi = 1 / p + 1e-12, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid * D(1 / mid, p) > 1: hi = mid
        else: lo = mid
    return hi
for label, p in (("1/2", 0.5), ("16/30 (n=16)", 16 / 30), ("4/6 (n=4)", 4 / 6), ("256/510 (n=256)", 256 / 510)):
    print(f"p = {label}: c*(p) = {cstar(p):.4f}")
