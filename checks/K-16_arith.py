"""K-16: arithmetic behind the page notes/k/K-16-what-K1-says.md.

Every number here is arithmetic on statements of audited or ruled notes; the script
proves nothing about formulas. Exact integer arithmetic where a ceiling of a binary
logarithm of an integer is taken (ceil(log2 m) = (m-1).bit_length()); floats, with a
guard against values near an integer, elsewhere.

Parts:
 A. n = 2^b, 1 <= b <= 2000 (second run; 64 in the first): ceil(log2(2(n-1))) (Khrapchenko in depth, one level, K-13
    Thm 3.4 at k = 1); the excess of one level b + ceil(log2 b) (K-13 Cor. 2.4 and
    Prop. 2.5, under Fact 2.3) over it.
 B. The coin protocol of K-14 section 8 at t = 2: c0 = ceil(log2 2) + ceil(log2(n/2)) = b,
    p = 2 (n/2)^2 / (n(n-1)); c0 + log2(1/p) against log2(2(n-1)). The one-level bound by
    perfect hashing (K-14 section 8): b + ceil(log2(ln C(n,2) / p)), against b + ceil(log2 b).
 C. lambda_k = log2 ln |W_k| with |W_k| = C(n,2)^(2^k - 1) (K-12 Lemma 4.1): the total
    growth lambda_k - lambda_1 = log2(2^k - 1) is below k (each single step is above 1);
    lambda_k < k + 1 + log2 b (K-14 section 4) and the Lemma 2.2 term lambda_k + 1 <
    k + 2 + log2 b (the page, section 5). 2 <= b <= 64, 1 <= k <= 40 (as first run).
 (Second run: parts F to I test the page's bounds over b <= 2000, k <= 200.)
 D. Upper bound of K-12 Thm 27 minus the Khrapchenko bound of K-13 Thm 3.4, n = 2^b:
    6k + ceil(log2 b) + 1 - ceil(k log2(2(n-1)/n)); equals 5k + ceil(log2 b) + 1 when
    2(n-1)^k > n^k. 1 <= b <= 20, 1 <= k <= 60.
 E. The tiny cells of K-15b table 8 and K-15 table 4.4: D(beta o beta) - 2 D(beta).
"""
import math
from fractions import Fraction

def clog2_int(m):
    """ceil(log2 m) for an integer m >= 1, exactly."""
    assert m >= 1
    return (m - 1).bit_length()

def clog2_real(x, guard=1e-9):
    """ceil(log2 x) for a real x > 0, with a guard against values near an integer."""
    v = math.log2(x)
    assert abs(v - round(v)) > guard, ("too near an integer to decide in floats", x, v)
    return math.ceil(v)

ok = True
print("Part A: one level, n = 2^b")
print(" b  ceil(log2 2(n-1))  b+ceil(log2 b)  excess")
for b in range(1, 2001):
    n = 2 ** b
    kh = clog2_int(2 * (n - 1))
    one = b + clog2_int(b)
    exc = one - kh
    want_kh = b + 1 if b >= 2 else 1
    if kh != want_kh:
        ok = False; print("FAIL A kh", b)
    if b >= 2 and exc != clog2_int(b) - 1:
        ok = False; print("FAIL A excess", b)
    if b in (1, 2, 3, 4, 8, 16, 32, 64):
        print(f"{b:3d} {kh:10d} {one:15d} {exc:9d}")

print("Part B: the coin protocol of K-14 section 8 at t = 2")
print(" b  c0+log2(1/p) - log2(2(n-1))  perfect-hashing bound  b+ceil(log2 b)  difference")
for b in range(2, 65):
    n = 2 ** b
    c0 = clog2_int(2) + clog2_int(n // 2)
    p = Fraction(2 * (n // 2) ** 2, n * (n - 1))
    if p != Fraction(n, 2 * (n - 1)):
        ok = False; print("FAIL B p", b)
    # c0 + log2(1/p) = b + log2(2(n-1)/n) = log2(2(n-1)) exactly: compare 2^c0 / p with 2(n-1)
    if Fraction(2 ** c0) / p != 2 * (n - 1):
        ok = False; print("FAIL B cost", b)
    lnC = math.log(n * (n - 1) // 2)
    ph = c0 + clog2_real(lnC / float(p))
    one = b + clog2_int(b)
    if b in (2, 3, 4, 5, 6, 8, 16, 32, 64):
        print(f"{b:3d} {0:20d} {ph:24d} {one:15d} {ph - one:11d}")
    if not (1 <= ph - one <= 2):
        ok = False; print("FAIL B range", b, ph - one)

print("Part C: union-bound term log2 ln|W_k|, |W_k| = C(n,2)^(2^k-1)")
worst_growth = 0.0
for b in range(2, 65):
    n = 2 ** b
    lnC = math.log(n * (n - 1) // 2)
    prev = None
    for k in range(1, 41):
        val = math.log2((2 ** k - 1) * lnC)
        if not val < k + 1 + math.log2(b):
            ok = False; print("FAIL C bound", b, k)
        # total growth beyond the one-level term log2 ln C(n,2): log2(2^k - 1) < k
        if not val - math.log2(lnC) < k:
            ok = False; print("FAIL C total growth", b, k)
        if prev is not None:
            worst_growth = max(worst_growth, val - prev)
        prev = val
print(f" growth beyond the one-level term after k levels is log2(2^k-1) < k: checked")
print(f" largest single step k -> k+1 (2<=b<=64, k<=40): {worst_growth:.6f}"
      f" (= log2 3, from k=1 to k=2; each step is log2((2^(k+1)-1)/(2^k-1)), above 1, tending to 1)")
for b in (4, 8, 16, 64):
    n = 2 ** b
    lnC = math.log(n * (n - 1) // 2)
    row = [f"{math.log2((2**k-1)*lnC):.3f}" for k in (1, 2, 3, 4, 8)]
    print(f" b={b:2d}: log2 ln|W_k| for k=1,2,3,4,8: {row}")

print("Part D: Thm 27 minus Khrapchenko, n = 2^b")
for b in range(1, 21):
    n = 2 ** b
    for k in range(1, 61):
        up = k * b + 6 * k + clog2_int(b) + 1
        # ceil(k log2(2(n-1))) exactly: least integer e with 2^e >= (2(n-1))^k
        lo = clog2_int((2 * (n - 1)) ** k)
        gap = up - lo
        if 2 * (n - 1) ** k > n ** k:
            if gap != 5 * k + clog2_int(b) + 1:
                ok = False; print("FAIL D", b, k)
        if gap < 0:
            ok = False; print("FAIL D negative", b, k)
for b in (2, 8, 16):
    n = 2 ** b
    print(f" b={b:2d}: gap for k=1..6:",
          [k * b + 6 * k + clog2_int(b) + 1 - clog2_int((2 * (n - 1)) ** k) for k in range(1, 7)])

print("Part E: tiny cells, D(beta o beta) - 2 D(beta) (values typed from K-15b table 8, K-15 table 4.4)")
cells = [
    ("and2/or2", 1, (2, 2)), ("and3/or3", 2, (4, 4)), ("and4/or4", 2, (4, 4)),
    ("xor2", 2, (4, 4)), ("xor4", 4, (8, 8)), ("xor3", 4, (7, 8)), ("ite", 2, (4, 4)),
    ("maj3 = T_2^3 (De Morgan)", 3, (5, 6)), ("maj3 = T_2^3 (monotone)", 3, (6, 6)),
    ("T_2^4", 3, (6, 6)),
]
for name, d, (lo, hi) in cells:
    print(f" {name:26s} D(beta)={d}  D(sq) in [{lo},{hi}]  excess in [{lo-2*d},{hi-2*d}]")
print(" Khrapchenko beside: T_2^4 o T_2^4: L >= 36, D >= ceil(log2 36) =", clog2_int(36),
      "; T_2^3 o T_2^3: L >= 16, D >= ceil(log2 16) =", clog2_int(16))

# ---- second run (K-16 builder 2): the bounds of the repaired page, wider ranges ----
LN2 = math.log(2)
def lam1(b):
    n = 2 ** b
    return math.log2(math.log(n * (n - 1) // 2))   # math.log is accurate on big ints
def log2_n_over_nm1(b):
    return -math.log1p(-2.0 ** (-b)) / LN2         # log2(n/(n-1)), n = 2^b

print("Part F: lambda_1 < log2 b + 1 + log2 ln 2 < log2 b + 0.4713, 2 <= b <= 2000")
worst = -1e9
for b in range(2, 2001):
    d = lam1(b) - math.log2(b)
    worst = max(worst, d)
    if not d < 1 + math.log2(LN2) < 0.4713:
        ok = False; print("FAIL F", b, d)
print(f" largest lambda_1 - log2 b: {worst:.7f}; 1 + log2 ln 2 = {1 + math.log2(LN2):.7f}")

print("Part C2: lambda_k < k+1+log2 b and lambda_k + 1 < k+2+log2 b, lambda_k - lambda_1 < k; 2<=b<=2000, 1<=k<=200")
cnt_ge = 0; tot = 0
for b in range(2, 2001):
    l1 = lam1(b)
    for k in range(1, 201):
        lk = math.log2(2 ** k - 1) + l1
        tot += 1
        if not lk < k + 1 + math.log2(b):
            ok = False; print("FAIL C2 K-14 form", b, k)
        if not lk + 1 < k + 2 + math.log2(b):
            ok = False; print("FAIL C2 page form", b, k)
        # lambda_k - lambda_1 = log2(2^k - 1) < k, tested exactly as 2^k - 1 < 2^k
        # (in floats log2(2^k - 1) rounds to k for k >= 49)
        if not (2 ** k - 1 < 2 ** k):
            ok = False; print("FAIL C2 growth", b, k)
        if lk + 1 >= k + 1 + math.log2(b):
            cnt_ge += 1
print(f" pairs where lambda_k + 1 >= k+1+log2 b (so the old sentence of the page was false): {cnt_ge} of {tot}")

print("Part G: (k-1)ceil(log2 b) - 6k - 1 > 0 for some k iff b >= 65; 1 <= b <= 2000")
for b in range(1, 2001):
    l = clog2_int(b)
    # closed form k(l-6) - l - 1: negative for all k if l <= 6; positive at k = l + 2 if l >= 7
    some = any((k - 1) * l - 6 * k - 1 > 0 for k in range(1, 1001))
    if some != (b >= 65):
        ok = False; print("FAIL G", b)
    if l >= 7 and not ((l + 2 - 1) * l - 6 * (l + 2) - 1 > 0):
        ok = False; print("FAIL G witness", b)
print(" checked; for ceil(log2 b) <= 6 the value k(l-6)-l-1 is negative for every k >= 1")

print("Part H: one level, excess over unrounded Khrapchenko, ceil(log2 b)-1+log2(n/(n-1)) < lambda_1 + 1, 2<=b<=2000")
for b in range(2, 2001):
    exc = clog2_int(b) - 1 + log2_n_over_nm1(b)
    if not exc < lam1(b) + 1:
        ok = False; print("FAIL H", b, exc, lam1(b) + 1)
print(" checked")

print("Part I: Delta_k = (kb+5k+1) - k log2(2(n-1)) = 4k+1+k log2(n/(n-1)) <= 5k+1; 2<=b<=2000, 1<=k<=200")
for b in range(2, 2001):
    for k in range(1, 201):
        lhs = (k * b + 5 * k + 1) - k * (b + 1 - log2_n_over_nm1(b))   # log2 2(n-1) = b+1-log2(n/(n-1))
        rhs = 4 * k + 1 + k * log2_n_over_nm1(b)
        if abs(lhs - rhs) > 1e-9 * max(1, k * b) or not rhs <= 5 * k + 1:
            ok = False; print("FAIL I", b, k)
print(" checked (an identity; the floats confirm the bookkeeping only)")
print(" one level, K-14 section 8 coins: Delta = c0 + log2(1/p) - log2(2(n-1)) = 0 exactly (part B)")

print("Part J: for b <= 4 (at most 16 bits) the excess ceil(log2 b) - 1 <= 1:",
      [clog2_int(b) - 1 for b in range(2, 5)])
if any(clog2_int(b) - 1 > 1 for b in range(2, 5)):
    ok = False

print("ALL OK" if ok else "SOME CHECK FAILED")
