"""A-08, fourth audit: orbit counts behind the answer to "can A-04 be obtained from the
theorems of Abu Zaid, Graedel, Grohe, Pakusa 2014 by a short argument?".

Usage:  python3 -I checks/audit4_A-08_orbit_check.py

Brute force over Aut(Q_n) = F_2^n x| Sym_n (sigma(v) = pi(v) xor w) for small n:
 (a) the automorphisms that fix every edge of Q_n setwise (claim: only the identity,
     n >= 2), so a linear order of E(Q_n) -- the variable order of the standard CES or
     2-bounded encoding of the CFI query -- has orbit |Aut(Q_n)| = 2^n n!;
 (b) the stabiliser in Sym_n of the choice function "split each subcube through 0 along
     its smallest free direction" (one bracketing per subcube; claim: trivial, so orbit
     n!);
 (c) the stabiliser in Sym_n of a preorder of the directions into classes of size <= q
     (consecutive blocks), against the bound (q!)^(n/q);
 (d) growth: log2(n!) and n*log2(n/(e*q)) against c*log2 N, N = 2^n (n + 2^(n-1)).
"""

import itertools
import math


def perm_vertex(pi, w, v, n):
    # coordinate i of the image is coordinate pi^{-1}(i) of v; then xor w
    out = 0
    for i in range(n):
        if (v >> i) & 1:
            out |= 1 << pi[i]
    return out ^ w


def edges(n):
    return [frozenset((v, v ^ (1 << j))) for v in range(2 ** n) for j in range(n) if v < v ^ (1 << j)]


def part_a(n):
    E = edges(n)
    count = 0
    for pi in itertools.permutations(range(n)):
        for w in range(2 ** n):
            if all(frozenset(perm_vertex(pi, w, x, n) for x in e) == e for e in E):
                count += 1
    return count


def part_b(n):
    # subcubes through 0: free sets D (nonempty); choice f(D) = min(D)
    count = 0
    for pi in itertools.permutations(range(n)):
        ok = True
        for r in range(1, n + 1):
            for D in itertools.combinations(range(n), r):
                img = tuple(sorted(pi[i] for i in D))
                if pi[min(D)] != min(img):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            count += 1
    return count


def part_c(n, q):
    classes = [set(range(i, min(i + q, n))) for i in range(0, n, q)]
    count = 0
    for pi in itertools.permutations(range(n)):
        if all({pi[i] for i in C} == C for C in classes):
            count += 1
    bound = 1
    for C in classes:
        bound *= math.factorial(len(C))
    return count, bound


def main():
    print("(a) automorphisms of Q_n fixing every edge setwise")
    for n in range(2, 6):
        print("   n=%d  |Aut|=%d  edge-fixing automorphisms=%d" % (n, 2 ** n * math.factorial(n), part_a(n)))
    print("(b) Sym_n-stabiliser of 'smallest free direction' choice on subcubes through 0")
    for n in range(2, 8):
        print("   n=%d  stabiliser order=%d  orbit=%d" % (n, part_b(n), math.factorial(n) // part_b(n)))
    print("(c) Sym_n-stabiliser of a preorder of directions with classes of size <= q")
    for n in range(4, 9):
        for q in (1, 2, 3):
            s, b = part_c(n, q)
            print("   n=%d q=%d  stabiliser=%d  product of class factorials=%d" % (n, q, s, b))
    print("(d) growth against N^c, log2 scale")
    for n in (8, 16, 32, 64, 128, 256):
        N = 2 ** n * (n + 2 ** (n - 1))
        lf = math.lgamma(n + 1) / math.log(2)
        lq2 = n * math.log2(n / (math.e * 2))
        print("   n=%3d  log2 n!=%8.1f  log2 (n/2e)^n=%8.1f  log2 N=%6.1f  ratio log2 n!/log2 N=%.2f"
              % (n, lf, lq2, math.log2(N), lf / math.log2(N)))


if __name__ == "__main__":
    main()
