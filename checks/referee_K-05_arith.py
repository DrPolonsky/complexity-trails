"""Blind referee of K-05: independent arithmetic checks.

Written without reading any K-05 script. Exact integer arithmetic where the claim
is about integers; mpmath (80 digits) where real logarithms enter.

Parts:
  A  P2 counts behind Lemma O3 (b), (c) and "What Corollary M does not say" (1).
  B  Lemma O3 (b') under P1, for 16 <= N <= 2^16 and N = 2^j-1, 2^j, 2^j+1, j <= 200.
  C  Corollary M (b): k = ceil(m / log m) lies in K(m) in N8's case, 2 <= m <= 3000.
  D  Lemma R0: log log n + n + 1 <= 2^(n-1), 4 <= n <= 2000; the bound at n = 4..8.
  E  delta(x) = 1 + log(1 + log(2x+2)): the three facts used in Section 6.
  F  Lemma F and Corollary C thresholds.
"""
import math
from mpmath import mp, mpf, log as mlog, ceil as mceil, floor as mfloor

mp.dps = 80


def lg(x):
    return mlog(mpf(x), 2)


def P2(N):
    L = N.bit_length() - 1
    Lam = (L - 1).bit_length()          # ceil(log2 L) for L >= 2
    assert 2 ** Lam >= L and (Lam == 0 or 2 ** (Lam - 1) < L)
    m = L - Lam
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return L, m, k


def clog(m):  # ceil(log2 m), m >= 1
    c = (m - 1).bit_length()
    assert 2 ** c >= m and (c == 0 or 2 ** (c - 1) < m)
    return c


out = []


def say(s):
    print(s)
    out.append(s)


# ---------------------------------------------------------------- A
say("== A. P2 counts ==")
Ns = list(range(128, 2 ** 20 + 1))
above = []
for j in range(20, 401):
    for N in (2 ** j - 1, 2 ** j, 2 ** j + 1):
        if N > 2 ** 20:
            above.append(N)
assert len(set(above)) == len(above)
say(f"values: {len(Ns)} in [128,2^20], {len(above)} above, total {len(Ns)+len(above)}")
cache = {}
cnt_in = cnt_above = 0
best_in = (0, None)
best_above = (0, None)
allowed = 0
first = None
fail_examples = []
b_mid_ok = True
for N in Ns + above:
    L = N.bit_length() - 1
    if L not in cache:
        cache[L] = P2(N)
    L, m, k = cache[L]
    K = k * clog(m)
    # (b) first: k log m <= L-1  <=> m^k <= 2^(L-1)
    assert m ** k <= 2 ** (L - 1)
    # (b) middle: K < (1+1/log m)(L-1) <=> (K-L+1) log m < L-1
    e = K - L + 1
    if e > 0:
        # log m < (L-1)/e  <=> m^e < 2^(L-1)
        if not (m ** e < 2 ** (L - 1)):
            b_mid_ok = False
    # (c): K > log N  <=> 2^K > N
    if 2 ** K > N:
        if N <= 2 ** 20:
            cnt_in += 1
        else:
            cnt_above += 1
        if first is None:
            first = (N, L, m, k, K)
        r = K / math.log2(N) if N < 2 ** 1000 else None
        rr = mpf(K) / lg(N)
        if N <= 2 ** 20:
            if rr > best_in[0]:
                best_in = (rr, N)
        else:
            if rr > best_above[0]:
                best_above = (rr, N)
    # Cor M "does not say" (1): gate allowed iff 2^m <= m^k
    if 2 ** m <= m ** k:
        allowed += 1
    elif len(fail_examples) < 3 or N == 2 ** 14:
        fail_examples.append((N, m, k))
say(f"(b) middle inequality holds on the whole range: {b_mid_ok}")
say(f"(c) first N with k*ceil(log m) > log N: {first}")
say(f"(c) count: {cnt_in} in [128,2^20], {cnt_above} above, total {cnt_in+cnt_above}")
say(f"(c) largest ratio in [128,2^20]: {mp.nstr(best_in[0], 8)} at N={best_in[1]}")
say(f"(c) largest ratio above 2^20: {mp.nstr(best_above[0], 8)} at N=2^{best_above[1].bit_length()-1}{'+-1' if best_above[1] & 1 else ''}")
say(f"Cor M (1): 2^m <= m^k for {allowed} of {len(Ns)+len(above)}; some failures {fail_examples[:4]}")
assert (16384, 10, 3) in fail_examples
# P2 parameters at the stated points
say(f"P2 at 256: {P2(256)}, at 2^22: {P2(2**22)}, at 2^14: {P2(2**14)}, at 128: {P2(128)}")

# ---------------------------------------------------------------- B
say("== B. Lemma O3 (b') under P1 ==")
badB = 0
Ns1 = list(range(16, 2 ** 16 + 1)) + [2 ** j + d for j in range(17, 201) for d in (-1, 0, 1)]
minmarg1 = minmarg2 = None
for N in Ns1:
    ell = lg(N)
    lam = lg(ell)
    mm = int(mfloor(ell - lam))
    kk = int(mfloor(ell / lam)) - 1
    # guard against floors at near-integers
    for v in (ell - lam, ell / lam):
        if abs(v - mp.nint(v)) < mpf(10) ** -60 and N & (N - 1):
            raise SystemExit(f"near-integer floor at N={N}")
    lhs1 = kk * lg(mm)
    rhs1 = ell - lam
    lhs2 = kk * clog(mm)
    rhs2 = ell - lam + ell / lam - 1
    m1 = rhs1 - lhs1
    m2 = rhs2 - lhs2
    if m1 < -mpf(10) ** -50 or m2 <= 0:
        badB += 1
    minmarg1 = m1 if minmarg1 is None or m1 < minmarg1 else minmarg1
    minmarg2 = m2 if minmarg2 is None or m2 < minmarg2 else minmarg2
say(f"(b') violations: {badB} over {len(Ns1)} values; min margin first {mp.nstr(minmarg1,6)}, second {mp.nstr(minmarg2,6)}")

# ---------------------------------------------------------------- C
say("== C. Corollary M (b) ==")
badC = 0
for m in range(2, 3001):
    # k = least integer with k log m >= m  <=> m^k >= 2^m
    k = 1
    while m ** k < 2 ** m:
        k += 1
    kc = int(mceil(mpf(m) / lg(m)))
    if kc != k:
        badC += 1
        say(f"  ceil mismatch at m={m}: {k} vs {kc}")
    n = m ** k
    ellf = n.bit_length() - 1        # floor(log2 n)
    ok = (m <= ellf) and (n >= 2 ** m) and (n >= 4) and (n <= 4 ** m) and (n < m * 2 ** m)
    if not ok:
        badC += 1
        say(f"  failure at m={m}")
say(f"m in [2,3000]: failures {badC}")

# ---------------------------------------------------------------- D
say("== D. Lemma R0 ==")
badD = 0
for n in range(4, 2001):
    lhs = lg(lg(n)) + n + 1
    if lhs > mpf(2) ** (n - 1):
        badD += 1
say(f"log log n + n + 1 <= 2^(n-1), 4<=n<=2000: failures {badD}")
for n in range(4, 9):
    say(f"  n={n}: (n-2-log log(2n+6)) = {mp.nstr(n-2-lg(lg(2*n+6)),6)}; floor(log n)={n.bit_length()-1}; log log n={mp.nstr(lg(lg(n)),6)}")
# the exponent identity at the chosen d
for n in (4, 10, 50):
    bd = n - 2 - lg(lg(2 * n + 6))
    say(f"  n={n}: 2^(bd+1) log(2n+6) = {mp.nstr(mpf(2)**(bd+1)*lg(2*n+6),12)} vs 2^(n-1) = {2**(n-1)}")

# ---------------------------------------------------------------- E
say("== E. delta ==")


def delta(x):
    return 1 + lg(1 + lg(2 * x + 2))


def ddelta(x):
    x = mpf(x)
    return 1 / ((mlog(2)) ** 2 * (x + 1) * (1 + lg(2 * x + 2)))


say(f"delta(1)={mp.nstr(delta(1),8)}, delta(2)={mp.nstr(delta(2),8)}, delta(3)={mp.nstr(delta(3),20)}")
say(f"1-delta'(1) = {mp.nstr(1-ddelta(1),6)}; derivative of 2log x+delta-x at 4 = {mp.nstr(2/(4*mlog(2))+ddelta(4)-1,6)}")
# numerical derivative check of ddelta
h = mpf(10) ** -20
for x in (1, 3, 10, 100):
    num = (delta(mpf(x) + h) - delta(mpf(x) - h)) / (2 * h)
    assert abs(num - ddelta(x)) < mpf(10) ** -15
badE = 0
prev = None
for i in range(0, 4001):
    x = 1 + mpf(i) / 4
    v = x - delta(x)
    if prev is not None and v <= prev:
        badE += 1
    prev = v
prev = None
for i in range(0, 4001):
    x = 4 + mpf(i) / 4
    v = 2 * lg(x) + delta(x) - x
    if prev is not None and v >= prev:
        badE += 1
    prev = v
for m in range(3, 3001):
    if m - delta(m) < -mpf(10) ** -60:
        badE += 1
say(f"monotonicity and sign checks: failures {badE}")
say(f"m - delta(m) for m=1..5: {[mp.nstr(m-delta(m),5) for m in range(1,6)]}")

# ---------------------------------------------------------------- F
say("== F. Lemma F, Corollary C ==")
for r in range(1, 8):
    a = 1 + lg(16 * (r + 1)) < 2 ** r
    b = 1 + lg(16 * (r + 1)) <= 2 ** (r - 1)
    say(f"  r={r}: S>=1 in (a): {a}; S>=1 in (b): {b}")
# Catalan bound and the geometric sum ratio
for s in range(1, 30):
    C = math.comb(2 * (s - 1), s - 1) // s
    assert C <= 4 ** (s - 1)
say("Catalan C_{s-1} <= 4^(s-1) for s<=29: ok")

# 2 ceil(log m) < 2 log m + 2 and ceil(log m) <= 2 log m (m>=2)
bad = 0
for m in range(2, 100000):
    if not (clog(m) <= 2 * math.log2(m) + 1e-12):
        bad += 1
say(f"ceil(log m) <= 2 log m for 2<=m<1e5: failures {bad}")
with open(__file__.replace(".py", ".log"), "w") as fh:
    fh.write("\n".join(out) + "\n")

# ---------------------------------------------------------------- G (added)
say("== G. Under P1 (N7's parameters): does k*ceil(log m) exceed log N? ==")
firstP1 = None
cntP1 = 0
for N in list(range(16, 2 ** 18 + 1)) + [2 ** j + d for j in range(19, 401) for d in (-1, 0, 1)]:
    ell = lg(N)
    lam = lg(ell)
    mm = int(mfloor(ell - lam))
    kk = int(mfloor(ell / lam)) - 1
    if kk >= 1 and kk * clog(mm) > ell:
        cntP1 += 1
        if firstP1 is None:
            firstP1 = (N, mm, kk, kk * clog(mm))
say(f"P1: N in [16,2^18] and 2^j+-1, j<=400: count with k*ceil(log m) > log N: {cntP1}; first: {firstP1 if firstP1 is None or firstP1[0] < 2**64 else ('2^%d' % (firstP1[0].bit_length()-1), firstP1[1], firstP1[2], firstP1[3])}")
with open(__file__.replace(".py", ".log"), "w") as fh:
    fh.write("\n".join(out) + "\n")
