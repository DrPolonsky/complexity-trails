#!/usr/bin/env python3
"""
K-15 part (iii): T_2^m o T_2^m for m = 3, 4.

1. Formulas by composition of the prefix-code formulas of T_2^m (leaves 5 and 8, depth 3)
   with themselves; written to K-15_composed_formulas.txt; verify them with
   K-15_verify_formulas.py.
2. The sets A_k, B_k of seed N25 (b), k = 1, 2, built and checked on actual inputs:
   A_k inside the zeros, B_k inside the ones; the least number d_A of neighbours in B_k of
   a point of A_k and the least number d_B of neighbours in A_k of a point of B_k
   (Hamming distance 1); the product d_A d_B; also |E(A_k,B_k)|^2 / (|A_k| |B_k|).
   The bound L >= d_A d_B is Khrapchenko's theorem, taken from memory here (to be sourced).
Usage: python3 K-15_composed.py
"""
import itertools, math
from fractions import Fraction

def thr2_formula(m, var):
    if m == 3: return f"(({var(0)} | {var(1)}) & {var(2)}) | ({var(0)} & {var(1)})"
    if m == 4: return f"(({var(0)} | {var(1)}) & ({var(2)} | {var(3)})) | (({var(0)} | {var(2)}) & ({var(1)} | {var(3)}))"

def composed(m):
    inner = lambda i: "(" + thr2_formula(m, lambda j: f"x{m * i + j}") + ")"
    return "(" + thr2_formula(m, inner) + ")"

def f_comp(m):
    msk = (1 << m) - 1
    return lambda x: sum(1 for i in range(m) if bin((x >> (m * i)) & msk).count("1") >= 2) >= 2

def sets(m, k):
    """A_k, B_k of N25 (b) as sets of ints on m^k variables (block i = variables m^(k-1) i ...)."""
    if k == 0: return {0}, {1}
    A1, B1 = sets(m, k - 1); w = m ** (k - 1)
    A, B = set(), set()
    for pos in range(m):                       # exactly one child in B
        for choice in itertools.product(*[(B1 if i == pos else A1) for i in range(m)]):
            A.add(sum(c << (w * i) for i, c in enumerate(choice)))
    for pos in itertools.combinations(range(m), 2):
        for choice in itertools.product(*[(B1 if i in pos else A1) for i in range(m)]):
            B.add(sum(c << (w * i) for i, c in enumerate(choice)))
    return A, B

def f_iter(m, k):
    def f(x, k=k):
        if k == 0: return x & 1
        w = m ** (k - 1); msk = (1 << w) - 1
        return 1 if sum(f((x >> (w * i)) & msk, k - 1) for i in range(m)) >= 2 else 0
    return f

if __name__ == "__main__":
    with open("K-15_composed_formulas.txt", "w") as fh:
        for m in (3, 4):
            fh.write(f"T2_{m} prefix-code\t{m}\tT2_{m}\t({thr2_formula(m, lambda j: f'x{j}')})\n")
            fh.write(f"T2_{m}o{m} composed\t{m * m}\tT2_{m}o{m}\t{composed(m)}\n")
    print("Formulas written to K-15_composed_formulas.txt")
    for m in (3, 4):
        for k in (1, 2):
            N = m ** k; f = f_iter(m, k); A, B = sets(m, k)
            assert all(f(a) == 0 for a in A) and all(f(b) == 1 for b in B)
            if k == 2:
                g = f_comp(m); assert all(g(a) == 0 for a in A) and all(g(b) == 1 for b in B)
            degA = [sum(1 for j in range(N) if (a ^ (1 << j)) in B) for a in A]
            degB = [sum(1 for j in range(N) if (b ^ (1 << j)) in A) for b in B]
            E = sum(degA); assert E == sum(degB)
            kh = Fraction(E * E, len(A) * len(B))
            print(f"m={m} k={k}: |A|={len(A)} |B|={len(B)} d_A={min(degA)} (max {max(degA)}) "
                  f"d_B={min(degB)} (max {max(degB)}) d_A*d_B={min(degA) * min(degB)} "
                  f"(2(m-1))^k={(2 * (m - 1)) ** k}  |E|^2/(|A||B|)={kh} = {float(kh):.3f}  "
                  f"ceil(log2(d_A d_B))={math.ceil(math.log2(min(degA) * min(degB)))}")
    print("DONE")
