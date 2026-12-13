#!/usr/bin/env python3
"""Audit of K-15 part (iii), section 4.2, written independently.
Sets A_k, B_k of seed N25 (b) for T_2^m composed k times, m = 3, 4, k = 1, 2.
Inputs are tuples of bits (leaf order: block by block).  Checks A_k in zeros, B_k in ones
of an own evaluator of the tree function; computes degrees and |E|^2/(|A||B|) exactly.
"""
import itertools
from fractions import Fraction

def tree_val(x, m, k):
    if k == 0: return x[0]
    w = m ** (k - 1)
    return int(sum(tree_val(x[i * w:(i + 1) * w], m, k - 1) for i in range(m)) >= 2)

def AB(m, k):
    if k == 0: return {(0,)}, {(1,)}
    A1, B1 = AB(m, k - 1); A, B = set(), set()
    for blocks in itertools.product(*[[("A", a) for a in A1] + [("B", b) for b in B1]] * m):
        nb = sum(1 for t, _ in blocks if t == "B")
        x = tuple(itertools.chain.from_iterable(v for _, v in blocks))
        if nb == 1: A.add(x)
        elif nb == 2: B.add(x)
    return A, B

for m in (3, 4):
    for k in (1, 2):
        A, B = AB(m, k)
        assert all(tree_val(a, m, k) == 0 for a in A) and all(tree_val(b, m, k) == 1 for b in B)
        def nb(x, S): return sum(1 for j in range(len(x)) if x[:j] + (1 - x[j],) + x[j + 1:] in S)
        dA = [nb(a, B) for a in A]; dB = [nb(b, A) for b in B]
        E = sum(dA); assert E == sum(dB)
        print(f"m={m} k={k}: |A|={len(A)} |B|={len(B)} d_A in [{min(dA)},{max(dA)}] d_B in [{min(dB)},{max(dB)}] "
              f"d_A d_B={min(dA) * min(dB)} (2(m-1))^k={(2 * (m - 1)) ** k} |E|^2/(|A||B|)={Fraction(E * E, len(A) * len(B))}")
print("DONE")
