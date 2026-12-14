#!/usr/bin/env python3
"""Audit of K-37, run 381 (diff read): the comparison of the bound for H' with the bound
for H, as Section 0, item 1 and Section 4 of the note now state it.

e(m) = log2(2m + log2 m) - (1 + log2 m) = log2(1 + log2(m)/(2m)), in units of c.
Checked with the decimal module (50 digits): the identity, the values at m = 2, 3, 4,
the largest value over 2 <= m <= 10^5 and where it is attained, strict decrease for
3 <= m <= 10^5, and the cruder forms log2(2m+log2 m) <= log2(3m) (m >= 1) and
log2(3m) <= 2 log2 m (m >= 3; integer form 3m <= m^2).
"""
from decimal import Decimal, getcontext

getcontext().prec = 50
LN2 = Decimal(2).ln()


def lg(x):
    return Decimal(x).ln() / LN2


bad = 0
prev = None
best = (Decimal(-1), 0)
for m in range(2, 100001):
    lm = lg(m)
    e1 = lg(2 * m + lm) - (1 + lm)
    e2 = lg(1 + lm / (2 * m))
    if abs(e1 - e2) > Decimal(10) ** -40:
        bad += 1
    if e1 > best[0]:
        best = (e1, m)
    if m >= 4 and not (e1 < prev):
        bad += 1
    prev = e1
    if not (2 * m + lm <= 3 * m):
        bad += 1
    if m >= 3 and not (3 * m <= m * m):
        bad += 1
    if m in (2, 3, 4, 10, 100, 1000, 100000):
        print(f"m={m}: excess/c = {float(e1):.6f}")
print(f"largest excess/c over 2<=m<=100000: {float(best[0]):.6f} at m={best[1]}")
print(f"log2(5/4) = {float(lg(Decimal(5) / 4)):.6f}; log2(1+log2(3)/6) = "
      f"{float(lg(1 + lg(3) / 6)):.6f}")
print(f"failures: {bad}")
