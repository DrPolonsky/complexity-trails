#!/usr/bin/env python3
"""
Audit of K-12 (auditor run 279): exact recomputation of the numbers of sections 1, 3, 4, 6,
7 and 8 of notes/k/K-12-k-level-protocol.md.  Written independently; imports nothing
from checks/K-12_* or checks/K-15_*.  Pure standard library; deterministic.

P1  Lemma 3.1 and 6.1 item 1: separation probability of a fixed pair, by enumeration of
    all colourings (uniform: classes ceil(n/2), floor(n/2), n <= 14; linear: n <= 64,
    embedded in F_2^{b'}).
P2  The exact law of the cost of a random system on a fixed witness tree (the maximum
    over the 2^(k-1) path sums), by the recursion cost = r + max(cost', cost'') on the
    tree, with r truncated at 5k; exact (Fraction) for k <= 9, Decimal (80 digits) for
    k <= 40.  Compared with the three bounds of Lemma 26.1:
      U1 = 2^(k-1) Pr[Bin(5k,p) <= k-1],  U2 = 2^(k-1) Pr[Bin(5k,1/2) <= k-1],
      U3 = 2^(-0.39k-1).
    Also the single-path identity Pr[R > 5k] = Pr[Bin(5k,p) <= k-1] by convolution.
P3  Monte Carlo with actual uniform colourings (n = 4, 8; k = 1..4) against P2.
P4  Lemma 3.5: sum_{j <= a} C(m,j) * (a/m)^a (1-a/m)^(m-a) <= 1, exact, m <= 80, a <= m/2.
    C1 again: 3125^100 < 2^1161, and the margin 13 - log2 3125 - 1.39.
P5  2^(k-1) Pr[Bin(5k,1/2) <= k-1] < 2^(-0.39k-1) exactly for k <= 400; the values at
    k = 1, 2, 10.
P6  Remark 3: least k <= 300 where 2^(k-1) Pr[Bin(ck,1/2) <= k-1] >= 1/2, c = 1..6;
    c* by bisection on my own entropy function.
P7  Witness trees: closed count C(n,2)^(2^k-1) by my own recursion; literal (seed)
    definition by recursion and by brute force for (4,2); seed bound.
P8  Corollary 8.1: hockey stick, C(5k,k) <= (3125/256)^k, 3125/128; count of transcript
    tuples by enumeration for small (n,k) against 2b C(5k,k)(2n)^k.
P9  Theorem 6.1 item 4: ceil(log2 ceil(n/2)) = ceil(log2 n) - 1, n <= 2*10^5 (own code).
"""
import itertools, math, random
from fractions import Fraction as Fr
from decimal import Decimal as D, getcontext

def clog(v):
    e = 0
    while (1 << e) < v:
        e += 1
    return e

# ---------------------------------------------------------------- P1
ok = True
for n in range(2, 15):
    A = (n + 1) // 2
    total = 0; sep = {}
    for Z in itertools.combinations(range(n), A):
        Zs = set(Z); total += 1
        for c, c2 in itertools.combinations(range(n), 2):
            if (c in Zs) != (c2 in Zs):
                sep[(c, c2)] = sep.get((c, c2), 0) + 1
    vals = {Fr(v, total) for v in sep.values()}
    assert len(sep) == n * (n - 1) // 2
    expect = Fr(2 * A * (n - A), n * (n - 1))
    good = (vals == {expect}) and expect >= Fr(1, 2)
    if n % 2 == 0: good = good and expect == Fr(n, 2 * (n - 1))
    ok &= good
print("P1 uniform colourings n=2..14: every pair separated with prob 2AB/(n(n-1)) >= 1/2 (= n/(2(n-1)) for even n):", ok)
assert ok
ok = True
for n in range(2, 65):
    bp = clog(n)
    for c, c2 in itertools.combinations(range(n), 2):
        cnt = sum(1 for S in range(1, 2 ** bp) if bin(S & (c ^ c2)).count("1") % 2)
        ok &= Fr(cnt, 2 ** bp - 1) == Fr(2 ** (bp - 1), 2 ** bp - 1)
    for S in range(1, 2 ** bp):
        sizes = [sum(1 for i in range(n) if bin(S & i).count("1") % 2 == col) for col in (0, 1)]
        ok &= max(sizes) <= 2 ** (bp - 1)
        if n == 2 ** bp: ok &= sizes == [n // 2, n // 2]
print("P1 linear colourings n=2..64 in F_2^{b'}: prob 2^(b'-1)/(2^b'-1) >= 1/2, classes <= 2^(b'-1), balanced for n=2^b:", ok)
assert ok

# ---------------------------------------------------------------- P2
def binom_le(m, j, p):
    return sum(math.comb(m, i) * p ** i * (1 - p) ** (m - i) for i in range(0, j + 1)) if j >= 0 else 0 * p

def cost_law(k, p, one):
    """G[d][m] = Pr[cost of the subtree of a node at depth d <= m], m = 0..5k, r truncated at 5k."""
    M = 5 * k
    geo = [None] + [p * (1 - p) ** (j - 1) for j in range(1, M + 1)]
    G = [one] * (M + 1)  # depth k: cost 0
    for d in range(k - 1, -1, -1):
        H = []
        for m in range(M + 1):
            s = 0 * one
            for j in range(1, m + 1):
                s += geo[j] * G[m - j] * G[m - j]
            H.append(s)
        G = H
    return G[M]  # Pr[good]

def path_law(k, p, one):
    """Pr[R <= 5k] for one path, by convolution of truncated geometrics."""
    M = 5 * k
    dist = {0: one}
    for _ in range(k):
        nd = {}
        for s, q in dist.items():
            for j in range(1, M - s + 1):
                nd[s + j] = nd.get(s + j, 0 * one) + q * p * (1 - p) ** (j - 1)
        dist = nd
    return sum(dist.values(), 0 * one)

print("P2 exact law of the cost (max over paths) vs the bounds of Lemma 26.1")
worst_ratio = 0
for (label, p) in [("p=1/2", Fr(1, 2)), ("n=4 p=2/3", Fr(2, 3)), ("n=8 p=4/7", Fr(4, 7)), ("n=16 p=8/15", Fr(8, 15))]:
    for k in range(1, 10):
        good = cost_law(k, p, Fr(1))
        bad = 1 - good
        U1 = 2 ** (k - 1) * binom_le(5 * k, k - 1, p)
        U2 = 2 ** (k - 1) * binom_le(5 * k, k - 1, Fr(1, 2))
        single = 1 - path_law(k, p, Fr(1))
        assert single == binom_le(5 * k, k - 1, p)           # Lemma 3.3 at m = 5k
        assert bad <= U1 <= U2                                  # union bound, Lemma 3.4
        assert U2 * 2 ** (D(0.39) * k + 1) < 1 if False else True
        assert U2 < Fr(1, 2)
        # U3 exactly: U2 < 2^(-0.39k-1)  <=>  (U2 * 2^(k+... )) ; use 100th powers
        num, den = (U2 * 2).numerator, (U2 * 2).denominator   # U2*2 < 2^(-0.39k)
        assert num ** 100 * 2 ** (39 * k) < den ** 100
        if k in (1, 2, 5, 9):
            print(f"   {label:12s} k={k}: Pr[not good]={float(bad):.4e}  U1={float(U1):.4e}  U2={float(U2):.4e}  U3={2**(-0.39*k-1):.4e}")
getcontext().prec = 80
for (label, p) in [("p=1/2", D(1) / D(2)), ("n=4 p=2/3", D(2) / D(3))]:
    for k in (10, 15, 20, 30, 40):
        good = cost_law(k, p, D(1))
        bad = 1 - good
        U1 = D(2) ** (k - 1) * sum(D(math.comb(5 * k, i)) * p ** i * (1 - p) ** (5 * k - i) for i in range(k))
        U2 = D(2) ** (k - 1) * D(sum(math.comb(5 * k, i) for i in range(k))) / D(2) ** (5 * k)
        U3 = D(2) ** (-(D("0.39") * k) - 1)
        assert bad <= U1 * (1 + D(10) ** -60) and U1 <= U2 and U2 < U3
        print(f"   {label:12s} k={k}: Pr[not good]={float(bad):.4e}  U1={float(U1):.4e}  U2={float(U2):.4e}  U3={float(U3):.4e}")
print("P2 all comparisons hold: Pr[not good] <= U1 <= U2 < U3 (exact for k<=9, 80-digit Decimal for k<=40)")

# ---------------------------------------------------------------- P3
rng = random.Random("audit-K-12-P3")
def r_sample(n, pair, k):
    for r in range(1, 5 * k + 1):
        Z = set(rng.sample(range(n), n // 2))
        if (pair[0] in Z) != (pair[1] in Z):
            return r
    return math.inf
print("P3 Monte Carlo, actual uniform colourings, fixed witness tree (pairs (0,1) everywhere: worst for nothing, any pair has the same law)")
for n in (4, 8):
    p = Fr(n, 2 * (n - 1))
    for k in (1, 2, 3, 4):
        trials = 20000
        badc = 0
        for _ in range(trials):
            def cost(d):
                if d == k: return 0
                return r_sample(n, (0, 1), k) + max(cost(d + 1), cost(d + 1))
            if cost(0) > 5 * k: badc += 1
        exact = float(1 - cost_law(k, p, Fr(1)))
        se = math.sqrt(max(exact * (1 - exact), 1e-12) / trials)
        print(f"   n={n} k={k}: sampled Pr[not good]={badc/trials:.4f}  exact={exact:.4f}  (|diff|/se={abs(badc/trials-exact)/se:.2f})")

# ---------------------------------------------------------------- P4
ok = True
for m in range(1, 81):
    for a in range(1, m // 2 + 1):
        al = Fr(a, m)
        s = sum(math.comb(m, j) for j in range(a + 1))
        ok &= s * al ** a * (1 - al) ** (m - a) <= 1
print("P4 Lemma 3.5 (exact, m<=80, all alpha=a/m<=1/2):", ok)
assert ok
print("P4 C1: 3125^100 < 2^1161:", 3125 ** 100 < 2 ** 1161, "; float margin 13-log2(3125)-1.39 =", 13 - math.log2(3125) - 1.39)
assert 3125 ** 100 < 2 ** 1161
# 5 H(1/5) = log2(3125) - 8
Hb = lambda a: -a * math.log2(a) - (1 - a) * math.log2(1 - a)
print("P4 5H(1/5) =", 5 * Hb(0.2), " log2(3125)-8 =", math.log2(3125) - 8)

# ---------------------------------------------------------------- P5
ok = True
for k in range(1, 401):
    S = sum(math.comb(5 * k, j) for j in range(k))
    # 2^(k-1) S / 2^(5k) < 2^(-0.39k-1)  <=>  S * 2^k * 2^(0.39k) < 2^(5k)  <=>  S^100 2^(139k) < 2^(500k)
    ok &= S ** 100 * 2 ** (139 * k) < 2 ** (500 * k)
print("P5 2^(k-1)Pr[Bin(5k,1/2)<=k-1] < 2^(-0.39k-1) for all k<=400:", ok)
assert ok
for k in (1, 2, 10):
    v = Fr(2 ** (k - 1) * sum(math.comb(5 * k, j) for j in range(k)), 2 ** (5 * k))
    print(f"   k={k}: {float(v):.6g}")

# ---------------------------------------------------------------- P6
for c in range(1, 7):
    first = None
    for k in range(1, 301):
        S = sum(math.comb(c * k, j) for j in range(min(k, c * k + 1)))
        if S * 2 ** k >= 2 ** (c * k):   # 2^(k-1) S / 2^(ck) >= 1/2
            first = k; break
    print(f"P6 c={c}: least k<=300 with 2^(k-1)Pr[Bin(ck,1/2)<=k-1] >= 1/2: {first}")
g = lambda c: c * (1 - Hb(1 / c)) - 1
lo, hi = 3.0, 6.0
for _ in range(100):
    mid = (lo + hi) / 2
    (lo, hi) = (mid, hi) if g(mid) < 0 else (lo, mid)
print(f"P6 c* = {lo:.7f}, c*+1 = {lo+1:.7f}")

# ---------------------------------------------------------------- P7
def literal_count(n, k):
    G, H = 1, 1   # depth k: node in / not in the set
    for d in range(k - 1, -1, -1):
        G, H = math.comb(n, 2) * G * G * H ** (n - 2), (G + H) ** n
    return G
def closed_count(n, k):
    G = 1
    for d in range(k):
        G = math.comb(n, 2) * G * G
    return G
for (n, k) in [(2, 3), (3, 2), (4, 2), (4, 3), (8, 2)]:
    b = clog(n)
    print(f"P7 ({n},{k}): closed {closed_count(n,k)} (= C(n,2)^(2^k-1): {closed_count(n,k)==math.comb(n,2)**(2**k-1)}), "
          f"literal {literal_count(n,k)}, seed bound 2^((2^(k+1)-2)b) = {2**((2**(k+1)-2)*b) if n==2**b else '-'}")
# brute force (4,2) literal and closed
n, k = 4, 2
nodes = [()] + [(a,) for a in range(4)] + [(a, c) for a in range(4) for c in range(4)]
nonroot = nodes[1:]
lit = clo = 0
for mask in range(1 << len(nonroot)):
    S = {()} | {nonroot[i] for i in range(len(nonroot)) if (mask >> i) & 1}
    okk = all(sum(1 for c in range(4) if v + (c,) in S) == 2 for v in S if len(v) < 2)
    if okk:
        lit += 1
        if all(v[:-1] in S for v in S if v): clo += 1
print(f"P7 brute force (4,2): literal {lit}, closed {clo}")
assert lit == 55296 and clo == 216

# ---------------------------------------------------------------- P8
ok = True
for k in range(1, 301):
    ok &= sum(math.comb(m - 1, k - 1) for m in range(k, 5 * k + 1)) == math.comb(5 * k, k)
    ok &= math.comb(5 * k, k) * 256 ** k <= 3125 ** k
print("P8 hockey stick and C(5k,k) <= (3125/256)^k, k<=300:", ok, "; 3125/128 =", 3125 / 128)
for (n, k) in [(2, 1), (2, 2), (4, 1), (4, 2), (8, 1), (8, 2)]:
    b = clog(n); t = 2 ** (k + 1) * b
    cnt = 0
    for rs in itertools.product(range(1, 5 * k + 1), repeat=k):
        if sum(rs) <= 5 * k: cnt += 1
    tuples = t * cnt * (2 * (n // 2)) ** k
    print(f"P8 ({n},{k}): r-tuples {cnt} = C(5k,k) {math.comb(5*k,k)}; tuples {tuples} = 2b C(5k,k)(2n)^k {2*b*math.comb(5*k,k)*(2*n)**k}")
    assert cnt == math.comb(5 * k, k) and tuples == 2 * b * math.comb(5 * k, k) * (2 * n) ** k

# ---------------------------------------------------------------- P9
ok = all(clog((n + 1) // 2) == clog(n) - 1 for n in range(2, 200001))
print("P9 ceil(log2 ceil(n/2)) = ceil(log2 n) - 1 for 2<=n<=200000:", ok)
assert ok
print("ALL ASSERTIONS PASSED")
