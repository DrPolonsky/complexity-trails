"""A-08, third audit: independent recomputation of the numbers used in note section 10.5.

Usage:  python3 -I checks/audit3_A-08_calc.py

1. Builds the CFI graph of STATE.md E1 over Q_n (n = 2..7) and counts vertices and
   edges; compares with N = 2^n (n + 2^(n-1)).
2. PSS Theorem 6.1 / Schalthoefer Theorem 5.15: for which n does Q_n have a vertex
   of degree >= |V|/k, i.e. n*k >= 2^n, for k = 1..64.
3. PSS Theorem 5.1 (classes <= log2|V|) and Schalthoefer Theorem 5.1 (classes <=
   c*log2|G^T|): the largest class any preorder must allow is compared with the
   bound; in particular the trivial preorder (one class V, always CPT-definable,
   the "single colour class" case of Schalthoefer p. 97).
4. The method of Theorem 6.1 / 5.15 ranges over all 2^|V| subsets: compares
   log2(2^(2^n)) = 2^n with log2(N^c) = c*log2(N), and gives the least n with
   2^n > c*log2 N for c = 1..10.
5. Pakusa Theorem 6.8 (f(n)! in O(n^c)): log2((2^(n-1))!) against log2 N.
"""

import itertools
import math


def cfi_e1(n):
    """CFI graph of E1 over Q_n with charge t = 0: returns (#vertices, #edges)."""
    verts = list(range(2 ** n))
    edges = [(x, x ^ (1 << j)) for x in verts for j in range(n) if x < x ^ (1 << j)]
    eidx = {e: i for i, e in enumerate(edges)}
    nv = 2 * len(edges)  # atoms e^0, e^1
    ne = 0
    for v in verts:
        inc = [eidx[tuple(sorted((v, v ^ (1 << j))))] for j in range(n)]
        for bits in itertools.product((0, 1), repeat=n):
            if sum(bits) % 2 == 0:  # |X| = t(v) = 0 mod 2
                nv += 1
                ne += n  # joined to one atom of each incident edge
    return nv, ne


def main():
    print("1. CFI graph of E1 over Q_n")
    for n in range(2, 8):
        nv, ne = cfi_e1(n)
        formula = 2 ** n * (n + 2 ** (n - 1))
        print("   n=%d  vertices=%d  formula=%d  match=%s  edges=%d  log2N=%.3f  2n-1=%d"
              % (n, nv, formula, nv == formula, ne, math.log2(nv), 2 * n - 1))

    print("2. degree n >= 2^n / k  (fixed k): the n for which it holds")
    for k in [1, 2, 3, 4, 8, 16, 32, 64]:
        ns = [n for n in range(1, 200) if n * k >= 2 ** n]
        print("   k=%2d  n in %s" % (k, ns))

    print("3. class-size bounds against the trivial preorder (one class of 2^n)")
    for n in range(3, 13):
        N = 2 ** n * (n + 2 ** (n - 1))
        print("   n=%2d  |V|=%5d  PSS bound log2|V|=%d  Sch bound/c = log2 N = %.2f"
              % (n, 2 ** n, n, math.log2(N)))
    for c in [1, 2, 5, 10, 100]:
        ns = [n for n in range(1, 40) if 2 ** n <= c * math.log2(2 ** n * (n + 2 ** (n - 1)))]
        print("   Sch Theorem 5.1 with the trivial preorder, c=%3d: holds for n in %s" % (c, ns))

    print("4. all subsets of V (2^(2^n)) against N^c")
    for c in range(1, 11):
        n0 = next(n for n in range(1, 100)
                  if 2 ** n > c * math.log2(2 ** n * (n + 2 ** (n - 1))))
        print("   c=%2d: 2^(2^n) > N^c from n=%d on (and for all larger n)" % (c, n0))
    for n in range(3, 9):
        N = 2 ** n * (n + 2 ** (n - 1))
        print("   n=%d  log2 #subsets=%d  log2 N=%.2f  ratio=%.2f" % (n, 2 ** n, math.log2(N), 2 ** n / math.log2(N)))

    print("5. Pakusa Theorem 6.8: gadget class of 2^(n-1) vertices")
    for n in range(3, 9):
        N = 2 ** n * (n + 2 ** (n - 1))
        lf = math.lgamma(2 ** (n - 1) + 1) / math.log(2)
        print("   n=%d  log2((2^(n-1))!)=%.1f  log2 N=%.2f  ratio=%.1f" % (n, lf, math.log2(N), lf / math.log2(N)))


if __name__ == "__main__":
    main()
