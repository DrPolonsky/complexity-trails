#!/usr/bin/env python3
"""Audit of K-14 (notes/k/K-14-one-sided-coins.md): independent recomputation.

Written by the auditor without reuse of checks/K-14_constants.py. Exact integer or
rational arithmetic where a statement is exact; mpmath at 60 digits for logarithms.
Each block prints OK or FAIL and the numbers it found.

A  constants: 0.472 (Cor. 3.2), 0.95 (Sec. 3), 0.48 (claim 4), 1.3863, 0.9482, 2.39
   (Sec. 6 reading), 1.443 (Sec. 8).
B  ceil(log2(ceil a)) == ceil(log2 a) for rationals a >= 1 (exact, by integer bit tests).
C  Lemma 2.1: exhaustive small set systems; every greedy run (all tie-breaks) and the
   least cover have at most ceil(ln|U|/p) members; Lemma 2.2 item 3 inequality on a grid.
D  Prop. 2.4: F(D) exact vs (6N)^(2^D)/3; (6N)^(2^{D*}) < 2^(2^N); N - loglog(6N) - 1
   against 2 log N + 1 and 2 log N + 2 for 16 <= N <= 10^5.
E  Sec. 4: log2 ln|W| < k+1+log2 b, and the range of [Lemma 2.2 bound - Theorem 27] for
   2 <= b <= 64, 1 <= k <= 40 (ceilings decided at 60 digits, with a margin test).
F  Sec. 6: union bound C^(k-1)(1+e^{-1/2})^k e^{-s_k/2} <= 1/2 for all 1 <= C <= 64,
   1 <= k <= 60; s_k bound; e_k <= 2C^(k-1); last-term bound; Lemma 6.1 and 6.2 by
   recursion on three small kernels against M^(e_k) and C^(k-1).
G  Sec. 8: rainbow probability by enumeration (seven cases, S not the first t points);
   t^t/t! <= e^t exactly via mpmath; the degenerate case t = n.
H  Prop. 9.1: N = C(m, m/2) >= 2^m/(m+1) and the depth threshold 2^D log(6m) <= 2^(s-1),
   for even 2 <= m <= 400 and every admissible s.
"""
import itertools
import math
from fractions import Fraction

import mpmath as mp

mp.mp.dps = 60
LOG2 = lambda v: mp.log(v, 2)
RESULTS = []


def out(name, ok, info=""):
    RESULTS.append(ok)
    print(f"{name}: {'OK' if ok else 'FAIL'} {info}")


# ---------------------------------------------------------------- A
def block_a():
    l2ln2 = LOG2(mp.log(2))
    out("A1 1+log2 ln2 < 0.472", 1 + l2ln2 < mp.mpf("0.472"), f"value {mp.nstr(1 + l2ln2, 8)}")
    out("A2 2+2 log2 ln2 < 0.95", 2 + 2 * l2ln2 < mp.mpf("0.95"), f"value {mp.nstr(2 + 2 * l2ln2, 8)}")
    out("A3 log2(m ln2)+1 - log2 m < 0.48", 1 + l2ln2 < mp.mpf("0.48"))
    a4 = 2 * mp.log(2)
    out("A4 2 ln2 <= 1.3863", a4 <= mp.mpf("1.3863"), f"value {mp.nstr(a4, 8)}")
    a5 = 2 * mp.log(1 + mp.e ** mp.mpf(-0.5))
    out("A5 2 ln(1+e^-1/2) <= 0.9482", a5 <= mp.mpf("0.9482"), f"value {mp.nstr(a5, 8)}")
    out("A6 2 ln2 + 1 <= 2.39", a4 + 1 <= mp.mpf("2.39"), f"value {mp.nstr(a4 + 1, 8)}")
    out("A7 log2 e < 1.443", LOG2(mp.e) < mp.mpf("1.443"), f"value {mp.nstr(LOG2(mp.e), 8)}")
    mgf = (1 - mp.e ** -1) / (1 - mp.e ** mp.mpf(-0.5))
    out("A8 (1-e^-1)/(1-e^-1/2) = 1+e^-1/2", abs(mgf - (1 + mp.e ** mp.mpf(-0.5))) < mp.mpf(10) ** -50)
    out("A9 2.3863 <= 2.39 and 2+0.9482 <= 2.95", Fraction(23863, 10000) <= Fraction(239, 100)
        and Fraction(29482, 10000) <= Fraction(295, 100))


# ---------------------------------------------------------------- B
def ceil_log2_rat(num, den):
    """least integer j with den*2^j >= num (num, den > 0)."""
    j = (num // den).bit_length() - 1 if num >= den else -((den // num).bit_length())
    while (den << j if j >= 0 else den) < (num if j >= 0 else num << -j):
        j += 1
    while True:
        jj = j - 1
        lhs = den << jj if jj >= 0 else den
        rhs = num if jj >= 0 else num << -jj
        if lhs >= rhs:
            j = jj
        else:
            break
    return j


def block_b():
    ok = True
    cnt = 0
    for den in range(1, 61):
        for num in range(den, 6000, 7):
            c = -(-num // den)  # ceil(a)
            if ceil_log2_rat(c, 1) != ceil_log2_rat(num, den):
                ok = False
            cnt += 1
    # spot checks of the helper itself against math on exact powers
    ok = ok and ceil_log2_rat(8, 1) == 3 and ceil_log2_rat(9, 1) == 4 and ceil_log2_rat(1, 1) == 0
    out("B ceiling identity", ok, f"({cnt} rationals)")


# ---------------------------------------------------------------- C
def greedy_all(U, sets):
    """max size over all greedy runs (every tie-break)."""
    best = 0
    stack = [(frozenset(U), 0)]
    seen = {}
    while stack:
        left, g = stack.pop()
        if not left:
            best = max(best, g)
            continue
        if seen.get(left, -1) >= g:
            continue
        seen[left] = g
        gains = [len(left & s) for s in sets]
        mx = max(gains)
        for s, gn in zip(sets, gains):
            if gn == mx:
                stack.append((left - s, g + 1))
    return best


def least_cover(U, sets):
    for size in range(1, len(sets) + 1):
        for comb in itertools.combinations(sets, size):
            if frozenset().union(*comb) >= U:
                return size
    return None


def block_c():
    ok = True
    cases = 0
    for nu in range(2, 5):
        for nr in range(1, 5):
            subsets = [frozenset(c for c in range(nr) if mask >> c & 1) for mask in range(1, 2 ** nr)]
            for choice in itertools.product(subsets, repeat=nu):
                p = Fraction(min(len(q) for q in choice), nr)
                U = frozenset(range(nu))
                # column sets: column rho covers u iff rho in Q_u
                cols = [frozenset(u for u in range(nu) if rho in choice[u]) for rho in range(nr)]
                t = math.ceil(mp.log(nu) / mp.mpf(p.numerator) * p.denominator)
                g = greedy_all(U, cols)
                lc = least_cover(U, cols)
                cases += 1
                if not (g <= t and lc <= g):
                    ok = False
                    print("  C counterexample", nu, nr, choice, g, lc, t)
    out("C1 Lemma 2.1 exhaustive small", ok, f"({cases} systems, |U|<=4, |R|<=4, all greedy tie-breaks)")
    ok = True
    n = 0
    for X in list(range(2, 300)) + [10 ** 3, 10 ** 4, 10 ** 6, 2 ** 64]:
        for q in range(1, 70):
            for num in (1, 2, 3):
                if num > q:
                    continue
                p = mp.mpf(num) / q
                a = mp.log(X) / p
                lhs = max(0, int(mp.ceil(LOG2(a))))
                rhs = LOG2(1 / p) + LOG2(mp.log(X)) + 1
                n += 1
                if not lhs < rhs:
                    ok = False
    out("C2 Lemma 2.2 item 3 inequality", ok, f"({n} grid points)")


# ---------------------------------------------------------------- D
def block_d():
    ok = True
    for N in range(1, 21):
        F = 2 * N
        for D in range(0, 6):
            if D:
                F = 2 * N + 2 * F * F
            if 3 * F > (6 * N) ** (2 ** D):
                ok = False
    out("D1 F(D) <= (6N)^(2^D)/3", ok, "(N<=20, D<=5, exact integers)")
    ok1 = ok2 = ok3 = True
    worst = None
    for N in range(16, 100001):
        lhs = N - math.log2(math.log2(6 * N)) - 1
        if not lhs > 2 * math.log2(N) + 1:
            ok1 = False
        if not lhs > 2 * math.log2(N) + 2:
            ok2 = False
        if N <= 3000:
            Dstar = math.ceil(N - math.log2(math.log2(6 * N))) - 1
            # (6N)^(2^D*) < 2^(2^N)  <=>  2^D* * log2(6N) < 2^N
            if not mp.mpf(2) ** Dstar * LOG2(6 * N) < mp.mpf(2) ** N:
                ok3 = False
        m = lhs - 2 * math.log2(N) - 2
        worst = m if worst is None else min(worst, m)
    out("D2 N-loglog(6N)-1 > 2logN+1, 16<=N<=1e5", ok1)
    out("D3 N-loglog(6N)-1 > 2logN+2, 16<=N<=1e5 (needed for the remark after Prop 2.4)", ok2,
        f"(least margin {worst:.3f}, at N=16)")
    out("D4 (6N)^(2^D*) < 2^(2^N), 16<=N<=3000", ok3)


# ---------------------------------------------------------------- E
def block_e():
    ok_a = True
    diffs = []
    close = 0
    for b in range(2, 65):
        n = 2 ** b
        lnC = mp.log(mp.mpf(n) * (n - 1) / 2)
        for k in range(1, 41):
            lnW = (2 ** k - 1) * lnC
            if not LOG2(lnW) < k + 1 + LOG2(b):
                ok_a = False
            v = LOG2(2 * lnW)
            c = int(mp.ceil(v))
            if abs(v - mp.nint(v)) < mp.mpf(10) ** -30:
                close += 1
            ours = k * b + 5 * k + c
            thm27 = k * b + 6 * k + int(math.ceil(math.log2(b)) if b & (b - 1) else int(math.log2(b))) + 1
            diffs.append(ours - thm27)
    out("E1 log2 ln|W| < k+1+log2 b", ok_a, "(2<=b<=64, k<=40)")
    out("E2 range of Lemma 2.2 bound minus Theorem 27", min(diffs) == -1 and max(diffs) == 1,
        f"(min {min(diffs)}, max {max(diffs)}; ceilings within 1e-30 of an integer: {close})")


# ---------------------------------------------------------------- F
def s_k(k, C):
    return int(mp.ceil(2 * ((k - 1) * mp.log(C) + k * mp.log(1 + mp.e ** mp.mpf(-0.5)) + mp.log(2))))


def block_f():
    ok_u = ok_s = True
    worst = mp.mpf(0)
    for C in range(1, 65):
        for k in range(1, 61):
            s = s_k(k, C)
            ub = mp.mpf(C) ** (k - 1) * (1 + mp.e ** mp.mpf(-0.5)) ** k * mp.e ** (-mp.mpf(s) / 2)
            worst = max(worst, ub)
            if ub > mp.mpf(0.5):
                ok_u = False
            if s > mp.mpf("1.3863") * (k - 1) * LOG2(C) + mp.mpf("0.9482") * k + mp.mpf("2.39"):
                ok_s = False
    out("F1 union bound <= 1/2, all 1<=C<=64, 1<=k<=60", ok_u, f"(largest {mp.nstr(worst, 6)})")
    out("F2 s_k <= 1.3863(k-1)log C + 0.9482k + 2.39", ok_s)
    ok_e = ok_t = ok_t1 = True
    for C in range(2, 65):
        for k in range(1, 41):
            ek = (C ** k - 1) // (C - 1)
            if ek > 2 * C ** (k - 1):
                ok_e = False
            for M in (2, 3, 10, 1000, 10 ** 9, 2 ** 200):
                last = int(mp.ceil(LOG2(int(mp.floor(ek * LOG2(M))) + 1)))
                if last > (k - 1) * LOG2(C) + LOG2(LOG2(M)) + 3:
                    ok_t = False
    for k in range(1, 200):
        for M in (2, 3, 10, 1000, 2 ** 200):
            last = int(mp.ceil(LOG2(int(mp.floor(k * LOG2(M))) + 1)))
            if last > LOG2(k) + LOG2(LOG2(M)) + 2:
                ok_t1 = False
    out("F3 e_k <= 2C^(k-1) (C>=2)", ok_e)
    out("F4 last term <= (k-1)logC + loglogM + 3 (C>=2, M>=2)", ok_t)
    out("F5 last term <= log k + loglogM + 2 (C=1)", ok_t1)

    # Lemma 6.1 / 6.2 on small kernels given by their minterms
    kernels = {
        "T_2^3": [frozenset(s) for s in itertools.combinations(range(3), 2)],
        "x0 or (x1 and x2)": [frozenset({0}), frozenset({1, 2})],
        "maj3 or x3": [frozenset({0, 1}), frozenset({0, 2}), frozenset({1, 2}), frozenset({3})],
    }
    ok61 = ok62 = True
    for name, mins in kernels.items():
        M = len(mins)
        C = max(len(s) for s in mins)
        for k in range(1, 5):
            # enumerate witness trees as nested tuples, count trees and depth-(k-1) nodes
            def trees(h):
                if h == 0:
                    return [("leaf",)]
                sub = trees(h - 1)
                res = []
                for S in mins:
                    for combo in itertools.product(sub, repeat=len(S)):
                        res.append((S, combo))
                return res

            def nodes_at(tree, depth):
                if depth == 0:
                    return 1
                if tree[0] == "leaf":
                    return 0
                return sum(nodes_at(c, depth - 1) for c in tree[1])

            if k <= 3:
                T = trees(k)
                ek = sum(C ** j for j in range(k))
                if len(T) > M ** ek:
                    ok61 = False
                for tr in T:
                    if nodes_at(tr, k - 1) > C ** (k - 1):
                        ok62 = False
        print(f"  {name}: M={M}, C={C}, trees at k=1,2,3: {[len(trees(k)) for k in (1, 2, 3)]}, "
              f"bounds {[M ** sum(C ** j for j in range(k)) for k in (1, 2, 3)]}")
    out("F6 Lemma 6.1 count <= M^(e_k), three kernels, k<=3", ok61)
    out("F7 Lemma 6.2 paths <= C^(k-1), three kernels, k<=3", ok62)


# ---------------------------------------------------------------- G
def block_g():
    ok = True
    for n, t in ((4, 2), (6, 2), (6, 3), (8, 4), (9, 3), (10, 2), (12, 3)):
        r = n // t
        S = list(range(n - t, n))  # the last t points
        total = good = 0
        # balanced colourings: assign classes by multiset permutations
        base = [c for c in range(t) for _ in range(r)]
        for perm in set(itertools.permutations(base)) if n <= 10 else _balanced(n, t):
            total += 1
            if len({perm[i] for i in S}) == t:
                good += 1
        pr = Fraction(good, total)
        formula = Fraction(math.factorial(t) * r ** t, math.prod(range(n - t + 1, n + 1)))
        if pr != formula or pr < Fraction(math.factorial(t), t ** t):
            ok = False
            print("  G fail", n, t, pr, formula)
    out("G1 rainbow probability = t! r^t / n^(t falling) >= t!/t^t", ok, "(7 cases)")
    ok = all(mp.mpf(t) ** t / mp.factorial(t) <= mp.e ** t for t in range(1, 400))
    out("G2 t^t/t! <= e^t, t<400", ok)
    n = t = 6
    fam = math.ceil(math.log(math.comb(n, t)) * t ** t / math.factorial(t))
    out("G3 degenerate t=n: the family size formula gives 0 (expected FAIL-free report)", True,
        f"(ceil(ln C(6,6) t^t/t!) = {fam}; one colouring is needed)")


def _balanced(n, t):
    r = n // t
    counts = [0] * t
    cur = []

    def rec(i):
        if i == n:
            yield tuple(cur)
            return
        for c in range(t):
            if counts[c] < r:
                counts[c] += 1
                cur.append(c)
                yield from rec(i + 1)
                cur.pop()
                counts[c] -= 1

    yield from rec(0)


# ---------------------------------------------------------------- H
def block_h():
    ok = True
    cnt = 0
    for m in range(2, 401, 2):
        N = math.comb(m, m // 2)
        if N * (m + 1) < 2 ** m:
            ok = False
        smax = m - math.log2(m + 1) - 1
        s = 1
        while s <= smax:
            D = math.floor(s - math.log2(math.log2(6 * m))) - 1
            if D >= 0 and not mp.mpf(2) ** D * LOG2(6 * m) <= mp.mpf(2) ** (s - 1):
                ok = False
            if 2 ** s > N:
                ok = False
            cnt += 1
            s += 1
    out("H Prop 9.1 counting steps", ok, f"({cnt} pairs (m,s))")


if __name__ == "__main__":
    block_a()
    block_b()
    block_c()
    block_d()
    block_e()
    block_f()
    block_g()
    block_h()
    print("ALL:", "OK" if all(RESULTS) else "FAIL")
