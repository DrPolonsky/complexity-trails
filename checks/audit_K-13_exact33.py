#!/usr/bin/env python3
"""Audit of K-13: exact degree distribution of A_3, B_3 for n = 3 (27 bits), and of
A_2, B_2 for n = 5 (25 bits). Checks the word "exactly" of Prop. 3.3 (2) and of
section 6, part 1, which the builder's log certifies only through the least degree
and a float rounded to four decimals. Sets are built here from the definition by
listing, for each choice of the blocks in B_{k-1}, all products (own code).
Bounded: |A|,|B| <= 2e6 each (asserted before building).
"""
import sys
from itertools import combinations, product
from collections import Counter


def build(n, k):
    A, B = [0], [1]
    for lev in range(1, k + 1):
        w = n ** (lev - 1)
        sa = n * len(B) * len(A) ** (n - 1)
        sb = n * (n - 1) // 2 * len(B) ** 2 * len(A) ** (n - 2)
        assert sa <= 2_000_000 and sb <= 2_000_000, (sa, sb)
        newA, newB = [], []
        for heavy in range(n):
            pools = [B if j == heavy else A for j in range(n)]
            for parts in product(*pools):
                newA.append(sum(p << (j * w) for j, p in enumerate(parts)))
        for h1, h2 in combinations(range(n), 2):
            pools = [B if j in (h1, h2) else A for j in range(n)]
            for parts in product(*pools):
                newB.append(sum(p << (j * w) for j, p in enumerate(parts)))
        A, B = newA, newB
    return A, B


ok = True
for n, k in [(3, 3), (5, 2)]:
    A, B = build(n, k)
    N = n ** k
    As, Bs = set(A), set(B)
    ok = ok and len(As) == len(A) and len(Bs) == len(B) and not (As & Bs)
    cA = Counter(sum(1 for i in range(N) if (a ^ (1 << i)) in Bs) for a in A)
    cB = Counter(sum(1 for i in range(N) if (b ^ (1 << i)) in As) for b in B)
    good = (cA == Counter({(n - 1) ** k: len(A)})) and (cB == Counter({2 ** k: len(B)}))
    ok = ok and good
    print(f"n={n} k={k}: |A|={len(A)} |B|={len(B)} degree counts A->B {dict(cA)} B->A {dict(cB)}; exactly (n-1)^k={(n-1)**k}, 2^k={2**k}: {good}")
print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
