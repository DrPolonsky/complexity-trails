#!/usr/bin/env python3
"""
K-12: exact finite checks beside the proofs of notes/k/K-12-k-level-protocol.md.
Pure standard library, exact arithmetic (Fraction, int) except where marked FLOAT.
Deterministic.  Run: python3 checks/K-12_exact_checks.py > checks/K-12_exact_checks.log

C1  The constant of Lemma 26.1: 5(1-H(1/5)) > 1.39, as the exact inequality
    3125^100 < 2^1161  (5 H(1/5) = log2(3125/256)).
    C1b (run 285): 2^(-1.39) < 0.382, as 382^100 * 2^139 > 1000^100.
C2  Lemma 26.1 beside the proof: for k <= 300,
    S_k := sum_{j<=k-1} C(5k,j) satisfies S_k^100 < 2^(361 k),
    i.e. 2^(k-1) Pr[Bin(5k,1/2) <= k-1] < 2^(-0.39k-1).  Also the exact value of
    2^(k-1) Pr[Bin(5k,1/2)<=k-1] for k <= 10.
C3  Negative binomial identity: for p in {1/2, 2/3, 4/7, 8/15, 5/8} (five distinct values; run 285: 8/14 = 4/7 replaced by 8/15), k <= 6, m <= 30:
    Pr[r_1+...+r_k <= m] (exact convolution of geometric laws) = Pr[Bin(m,p) >= k].
C4  Separation probabilities, exhaustive:
    (a) uniform colourings with classes of sizes ceil(n/2), floor(n/2), 2 <= n <= 12:
        for every pair, Pr = 2*ceil(n/2)*floor(n/2)/(n(n-1)) >= 1/2;
    (b) linear colourings chi_S, S != 0 in F_2^B, B <= 6, restricted to [n] for every
        2 <= n <= 2^B with B = ceil(log n): Pr = 2^(B-1)/(2^B-1) >= 1/2 and every
        class inside [n] has at most 2^(B-1) elements.
C5  Witness trees: brute force over all subsets of nodes for (n,k) in
    (2,1),(2,2),(2,3),(3,1),(3,2),(4,1),(4,2): the number of sets that satisfy the
    definition closed under parents equals C(n,2)^(2^k-1); the number of sets that
    satisfy the seed's literal definition (no closure under parents) is printed.
C6  Hockey stick sum_{m=k}^{5k} C(m-1,k-1) = C(5k,k), and C(5k,k)*256^k <= 3125^k,
    for k <= 300.
C7  ceil(log2 ceil(n/2)) = ceil(log2 n) - 1 for 2 <= n <= 10^6.
C8  Remark 3 of N27: for c = 3..6, the k <= 300 with 2^(k-1) Pr[Bin(ck,1/2)<=k-1] >= 1/2
    (exact); the root c* of c(1-H(1/c)) = 1 (FLOAT, bisection).
    C8b (run 285): the exact value at (c,k) = (4,18), a step of section 7.
"""
import itertools, math
from fractions import Fraction as F

def clog2(v):  # ceil(log2 v) for integer v >= 1
    return (v - 1).bit_length()

def binom_cdf_le(m, j, p):  # Pr[Bin(m,p) <= j], exact
    return sum(math.comb(m, i) * p**i * (1 - p)**(m - i) for i in range(0, j + 1))

print("C1  3125^100 < 2^1161:", 3125**100 < 2**1161)
assert 3125**100 < 2**1161
# also: 5(1-H(1/5)) = 5 - log2(3125/256) = 13 - log2(3125)
print("    FLOAT 5(1-H(1/5)) =", 13 - math.log2(3125))
# C1b (added in run 285): 2^(-1.39) < 0.382, as 382^100 * 2^139 > 1000^100
print("C1b 2^(-1.39) < 0.382, i.e. 382^100 * 2^139 > 1000^100:", 382**100 * 2**139 > 1000**100)
assert 382**100 * 2**139 > 1000**100

# C2
ok = True
for k in range(1, 301):
    S = sum(math.comb(5 * k, j) for j in range(0, k))
    if not (S**100 < 2**(361 * k)):
        ok = False; print("    C2 fails at k =", k)
print("C2  S_k^100 < 2^(361k) for all k <= 300:", ok)
assert ok
for k in range(1, 11):
    val = F(2**(k - 1)) * binom_cdf_le(5 * k, k - 1, F(1, 2))
    print(f"    k={k:2d}  2^(k-1) Pr[Bin(5k,1/2)<=k-1] = {float(val):.6e}   2^(-0.39k-1) = {2**(-0.39*k-1):.6e}")

# C3
def geom_sum_cdf(k, m, p):
    # law of r_1+...+r_k, r_i iid geometric on {1,2,...}: Pr[r=j] = p(1-p)^(j-1)
    dist = {0: F(1)}
    for _ in range(k):
        nd = {}
        for s, q in dist.items():
            for j in range(1, m - s + 1):
                nd[s + j] = nd.get(s + j, F(0)) + q * p * (1 - p)**(j - 1)
        dist = nd
    return sum(q for s, q in dist.items() if s <= m)

ok = True
for p in [F(1, 2), F(2, 3), F(4, 7), F(8, 15), F(5, 8)]:
    for k in range(1, 7):
        for m in range(0, 31):
            lhs = geom_sum_cdf(k, m, p)
            rhs = 1 - binom_cdf_le(m, k - 1, p)
            if lhs != rhs:
                ok = False; print("    C3 fails", p, k, m)
print("C3  Pr[sum of k geometrics <= m] = Pr[Bin(m,p) >= k] (exact, all cases):", ok)
assert ok

# C4 (a)
ok = True
for n in range(2, 13):
    A, B = (n + 1) // 2, n // 2
    cols = [set(c) for c in itertools.combinations(range(n), A)]  # chi^{-1}(0)
    for a, a2 in itertools.combinations(range(n), 2):
        sep = sum(1 for Z in cols if (a in Z) != (a2 in Z))
        pr = F(sep, len(cols))
        if pr != F(2 * A * B, n * (n - 1)) or pr < F(1, 2):
            ok = False; print("    C4a fails", n, a, a2, pr)
print("C4a uniform colourings, classes ceil(n/2), floor(n/2), 2<=n<=12: Pr = 2AB/(n(n-1)) >= 1/2 for every pair:", ok)
assert ok
# C4 (b)
ok = True
for n in range(2, 65):
    Bb = clog2(n)
    Ss = range(1, 2**Bb)
    for a, a2 in itertools.combinations(range(n), 2):
        sep = sum(1 for S in Ss if bin(S & (a ^ a2)).count("1") % 2 == 1)
        pr = F(sep, len(Ss))
        if pr != F(2**(Bb - 1), 2**Bb - 1) or pr < F(1, 2):
            ok = False; print("    C4b fails", n, a, a2, pr)
    for S in Ss:
        for beta in (0, 1):
            cls = [i for i in range(n) if bin(S & i).count("1") % 2 == beta]
            if len(cls) > 2**(Bb - 1):
                ok = False; print("    C4b class too big", n, S, beta)
            if n == 2**Bb and len(cls) != n // 2:
                ok = False; print("    C4b not balanced", n, S, beta)
print("C4b linear colourings on [n] inside F_2^B, B=ceil(log n), 2<=n<=64: Pr = 2^(B-1)/(2^B-1) >= 1/2; classes <= 2^(B-1); balanced when n=2^B:", ok)
assert ok

# C5
def nodes(n, k):
    out = []
    for d in range(k + 1):
        out += list(itertools.product(range(n), repeat=d))
    return out

def count_sets(n, k):
    V = nodes(n, k)
    idx = {v: i for i, v in enumerate(V)}
    children = {v: [v + (c,) for c in range(n)] for v in V if len(v) < k}
    closed = literal = 0
    root = ()
    for mask in range(1 << len(V)):
        if not (mask >> idx[root]) & 1:
            continue
        good = True
        for v, ch in children.items():
            if (mask >> idx[v]) & 1:
                if sum((mask >> idx[c]) & 1 for c in ch) != 2:
                    good = False; break
        if not good:
            continue
        literal += 1
        if all(((mask >> idx[v[:-1]]) & 1) for v in V if v and (mask >> idx[v]) & 1):
            closed += 1
    return closed, literal

for (n, k) in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1), (4, 2)]:
    closed, literal = count_sets(n, k)
    formula = math.comb(n, 2)**(2**k - 1)
    seed_bound = F(2)**((2**(k + 1) - 2) * clog2(n)) if n & (n - 1) == 0 else None
    print(f"C5  (n,k)=({n},{k}): closed under parents {closed}, C(n,2)^(2^k-1) = {formula}, "
          f"equal: {closed == formula};  literal definition: {literal};  "
          f"seed bound 2^((2^(k+1)-2)b) = {seed_bound}")
    assert closed == formula

# C6
ok = True
for k in range(1, 301):
    if sum(math.comb(m - 1, k - 1) for m in range(k, 5 * k + 1)) != math.comb(5 * k, k):
        ok = False
    if not (math.comb(5 * k, k) * 256**k <= 3125**k):
        ok = False
print("C6  hockey stick and C(5k,k) <= (3125/256)^k for k <= 300:", ok)
assert ok

# C7
ok = all(clog2((n + 1) // 2) == clog2(n) - 1 for n in range(2, 10**6 + 1))
print("C7  ceil(log2 ceil(n/2)) = ceil(log2 n) - 1 for 2 <= n <= 10^6:", ok)
assert ok

# C8
for c in range(3, 7):
    bad = []
    for k in range(1, 301):
        val = F(2**(k - 1)) * binom_cdf_le(c * k, k - 1, F(1, 2))
        if val >= F(1, 2):
            bad.append(k)
    first = bad[0] if bad else None
    print(f"C8  c={c}: number of k<=300 with 2^(k-1)Pr[Bin(ck,1/2)<=k-1] >= 1/2: {len(bad)}; least such k: {first}")

def Hb(a): return -a * math.log2(a) - (1 - a) * math.log2(1 - a)
lo, hi = 2.5, 6.0
g = lambda c: c * (1 - Hb(1 / c)) - 1
assert g(lo) < 0 < g(hi)
for _ in range(200):
    mid = (lo + hi) / 2
    if g(mid) < 0: lo = mid
    else: hi = mid
print(f"C8  FLOAT c* (root of c(1-H(1/c))=1) = {lo:.6f};  c*+1 = {lo+1:.6f}")
# C8b (added in run 285): the exact value used as a step in section 7 of the note
v418 = F(2**17) * binom_cdf_le(72, 17, F(1, 2))
print(f"C8b exact 2^17 Pr[Bin(72,1/2)<=17] = {v418.numerator}/{v418.denominator} ~ {float(v418):.6f}; >= 1/2: {v418 >= F(1, 2)}")
assert v418 >= F(1, 2)
print("ALL ASSERTIONS PASSED")
