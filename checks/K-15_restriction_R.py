#!/usr/bin/env python3
"""K-15 part (ii): the arithmetic of step (R) of the note: L(T_2^n) >= ceil(n L(T_2^(n-1)) / (n-1)),
started from the exact values L(T_2^5) = 12 and L_m(T_2^6) = 16 (logs of K-15_restricted.py and
K-15_small_exact.py).  Exact integer arithmetic."""
def up(n, prev): return -(-n * prev // (n - 1))
L = {5: 12}
for n in (6, 7, 8): L[n] = up(n, L[n - 1])
Lm = {6: 16}
for n in (7, 8): Lm[n] = up(n, Lm[n - 1])
print("L lower bounds by (R):", L)
print("Lm lower bounds by (R):", Lm)
