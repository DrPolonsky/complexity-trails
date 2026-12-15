#!/usr/bin/env python3
"""Referee's own check of the arithmetic of Corollary M' (b), the comparison with
K-05 Corollary M (b), Part B (one-function trees, m=k=2) and Part D (P2 counts).
Exact integers in every assertion; floats only in printed reports.
"""
import itertools
import math
import sys
import time

T = time.time()


def clog2(k):  # ceil(log2 k), k >= 1, by a loop (not bit_length)
    b = 0
    while (1 << b) < k:
        b += 1
    return b


def flog2(n):  # floor(log2 n), n >= 1 (exact: bit length minus one)
    return n.bit_length() - 1


print("own check of the bounds; python", sys.version.split()[0])

# ---------------------------------------------------------------- Corollary M' (b)
M = 4000
viol_Hprime_vs_H = []       # m where H' route with k_min is worse than c(1+log m)
kmin_better = []            # m where k_min gives a bound < c(1+log m)
for m in range(2, M + 1):
    # k* = ceil(2m / log m) = least k with m^k >= 2^(2m)
    k = 1
    while m ** k < 4 ** m:
        k += 1
    ks = k
    # cross-check with the real formula where floats are safe
    if m < 200:
        assert ks == math.ceil(2 * m / math.log2(m) - 1e-12) or abs(2 * m / math.log2(m) - round(2 * m / math.log2(m))) < 1e-9
    n = m ** ks
    assert ks <= 2 * m and ks <= 2 ** m and clog2(ks) <= m
    assert m + clog2(ks) <= flog2(n)               # fan-in: m + ceil log k* <= floor log n
    assert n >= 2 ** (2 * m) and n >= 16          # n >= n1 when 2m >= log n1
    assert n < 4 ** m * m                         # k* log m < 2m + log m
    assert m <= 2 ** m                            # 2m + log m <= 3m
    if m >= 3:
        assert 3 * m <= m * m                     # log 3m <= 2 log m
    # the least k in K'(m) (N8's case, q = a = infinity, n1 aside)
    kk = 1
    while not (m + clog2(kk) <= flog2(m ** kk)):
        kk += 1
    assert kk <= ks
    # bound c log(kk log m) against c(1 + log m) = c log(2m): kk log m <= 2m iff m^kk <= 4^m
    if m ** kk > 4 ** m:
        viol_Hprime_vs_H.append(m)
    elif m ** kk < 4 ** m:
        kmin_better.append(m)
print(f"Cor. M' (b): all integer assertions hold for 2 <= m <= {M}")
print(f"  least k in K'(m) gives c log(k log m) > c(1+log m) at m in {viol_Hprime_vs_H[:40]}"
      f"{' ...' if len(viol_Hprime_vs_H) > 40 else ''} ({len(viol_Hprime_vs_H)} values)")
print(f"  ... and < c(1+log m) at {len(kmin_better)} values of m; largest m with '>' : "
      f"{max(viol_Hprime_vs_H) if viol_Hprime_vs_H else None}")
for m in (2, 3, 4, 5, 8, 10, 16, 20, 50, 100, 1000):
    k = 1
    while m ** k < 4 ** m:
        k += 1
    kk = 1
    while not (m + clog2(kk) <= flog2(m ** kk)):
        kk += 1
    kh = 1
    while m ** kh < 2 ** m:
        kh += 1
    lm = math.log2(m)
    print(f"  m={m}: k*={k}, k_min(K')={kk}, k_H(K-05)={kh}; in units of c: "
          f"log(k* log m)={math.log2(k*lm):.3f}, log(k_min log m)={math.log2(kk*lm):.3f}, "
          f"bound H' {math.log2(2*m+lm):.3f}, K-05 stated 1+log m={1+lm:.3f}, "
          f"K-05 log(k_H log m)={math.log2(kh*lm):.3f}")

# additive term log(1 + log m/(2m)) is largest at m = 3 over integers m >= 2:
# log m / m < log 3 / 3  iff  m^3 < 3^m  (m >= 4);  log 2/2 < log 3/3 iff 8 < 9
assert 2 ** 3 < 3 ** 2
for m in range(4, 5000):
    assert m ** 3 < 3 ** m
print("  additive term largest at m=3 over 2<=m<5000 (exact comparison m^3 < 3^m): OK;"
      f" value {math.log2(1 + math.log2(3) / 6):.4f}, at m=2,4: {math.log2(1.25):.4f}")

# ---------------------------------------------------------------- Part B
print("\nPart B (own): trees of K-05's shape, one gate function g on 2 bits, m=k=2")
F2 = list(itertools.product((0, 1), repeat=4))


def ev(h, a, b):
    return h[2 * a + b]


def tt(fun):
    return tuple(fun(*x) for x in itertools.product((0, 1), repeat=4))


trees = set()
for g in F2:
    for t0, t1, t2 in itertools.product((0, 1), repeat=3):
        for p in itertools.product((0, 1), repeat=4):
            trees.add(tt(lambda a, b, c, d: ev(g, ev(g, a ^ p[0], b ^ p[1]) ^ t1,
                                              ev(g, c ^ p[2], d ^ p[3]) ^ t2) ^ t0))
comps = {}
for h1 in F2:
    for h2 in F2:
        comps[(h1, h2)] = tt(lambda a, b, c, d: ev(h1, ev(h2, a, b), ev(h2, c, d)))
ok = sum(1 for v in comps.values() if v in trees)
AND, XOR = (0, 0, 0, 1), (0, 1, 1, 0)
print(f"  functions computed by such trees: {len(trees)}")
print(f"  distinct compositions h1<>h2: {len(set(comps.values()))}")
print(f"  pairs whose composition is computed by such a tree: {ok} of 256")
print(f"  AND<>XOR computed: {comps[(AND, XOR)] in trees}")
# with constants also allowed at leaves (a wider class)
trees_c = set()
lits = [lambda v, i=i: v for i in range(1)]
for g in F2:
    for t0, t1, t2 in itertools.product((0, 1), repeat=3):
        for p in itertools.product(range(4), repeat=4):  # 0: x, 1: not x, 2: const 0, 3: const 1
            def L(v, s):
                return v if s == 0 else (1 - v if s == 1 else s - 2)
            trees_c.add(tt(lambda a, b, c, d: ev(g, ev(g, L(a, p[0]), L(b, p[1])) ^ t1,
                                                ev(g, L(c, p[2]), L(d, p[3])) ^ t2) ^ t0))
ok_c = sum(1 for v in comps.values() if v in trees_c)
print(f"  (with constant leaves also allowed: {len(trees_c)} functions, {ok_c} pairs)")

# ---------------------------------------------------------------- Part D
print("\nPart D (own): P2 counts")


def p2(N):
    L = flog2(N)
    Lam = clog2(L)
    m = L - Lam
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return L, m, k


Ns = set(range(128, 2 ** 20 + 1))
Ns.add(2 ** 20 + 1)
for j in range(21, 401):
    Ns.update((2 ** j - 1, 2 ** j, 2 ** j + 1))
print(f"  size of the set: {len(Ns)}")
weight = {}
for N in Ns:
    L = N.bit_length() - 1
    weight[L] = weight.get(L, 0) + 1
condH, condS = {}, {}
for L in sorted(weight):
    _, m, k = p2(2 ** L)
    condH[L] = 2 ** m <= m ** k
    condS[L] = 2 ** (m + clog2(k)) <= m ** k
    # slack claim: floor(k log m) - m <= ceil(log L) - 1
    assert flog2(m ** k) - m <= clog2(L) - 1
cH = sum(weight[L] for L in weight if condH[L])
cS = sum(weight[L] for L in weight if condS[L])
print(f"  N with 2^m <= m^k: {cH};  N with 2^(m+ceil log k) <= m^k: {cS}")
print(f"  weights: L=7..19 -> 2^L each; L=20 -> {weight[20]}; L=21..399 -> {weight[21]}; L=400 -> {weight[400]}")
small = [L for L in range(7, 21) if condS[L]]
big_fit = [L for L in range(21, 401) if condS[L]]
big_fitH = [L for L in range(21, 401) if condH[L]]
print(f"  L in 7..20 where sigma fits: {small}; share of N <= 2^20 in the count: "
      f"{sum(weight[L] for L in range(7, 21) if condS[L])}")
print(f"  L in 21..400 where sigma fits: {len(big_fit)} of 380; where h fits: {len(big_fitH)} of 380")
first = None
for N in range(128, 2 ** 12):
    L, m, k = p2(N)
    if 2 ** m <= m ** k and not 2 ** (m + clog2(k)) <= m ** k:
        first = (N, L, m, k)
        break
print(f"  first N where sigma does not fit and h does: {first}")
fail_list = sorted(L for L in weight if not condS[L])
print(f"  L where sigma fails (count {len(fail_list)}): first ones {fail_list[:12]}")
# trend for larger L (fraction of L in blocks where sigma fits)
for lo, hi in ((7, 100), (100, 400), (400, 1000), (1000, 3000)):
    f = sum(1 for L in range(lo, hi) if (lambda t: 2 ** (t[1] + clog2(t[2])) <= t[1] ** t[2])(p2(2 ** L)))
    fh = sum(1 for L in range(lo, hi) if (lambda t: 2 ** t[1] <= t[1] ** t[2])(p2(2 ** L)))
    print(f"  L in [{lo},{hi}): sigma fits for {f} of {hi - lo}; h fits for {fh}")
print(f"\ndone in {time.time() - T:.1f} s")
