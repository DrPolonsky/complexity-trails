#!/usr/bin/env python3
"""Audit of T-09 (first audit): rigorous recomputation of F(n), note Section 5.

Run:  python3 -I checks/audit_T-09_bound.py > checks/audit_T-09_bound.log

  F(n) = (C1 + 4 C2) n^(-delta) + exp(n log 2 - n^(1+eps)/1536)
         + (exp(2 n exp(-n^eps/64)) - 1),
  C1 = sum_{m=3}^{4l+4} binom(binom(m,3), floor(m/2)+1) / m!,
  C2 = sum_{m=4}^{2l}   binom(binom(m,3), ceil(m/2))    / (m-1)!,
  delta = 1 - (2l+3) eps.

Method E (exact): every quantity is bracketed by rationals.
  - 10^(a r/s) is bracketed by integer s-th roots of powers of 10.
  - log 2 < 7/10.
  - exp(-y) <= K!/y^K for y > 0 (from e^y >= y^K/K!), or (10/27)^floor(y)
    (from e > 27/10), whichever is computable.
  - exp(g) - 1 <= g/(1-g) for 0 <= g < 1.
  Upper bound of F = sum of upper bounds; lower bound of F >= lower bound of the
  first term (the other two terms are >= 0).
Method I (interval): mpmath's interval context at 120 digits, as a cross-check.

Also checked exactly: n_1^eps >= max(1536, 64/eps) (the start of monotonicity in
note Section 5), and the elementary inequalities (E4) for n up to 10^5.
"""
import math
import sys
from fractions import Fraction as Fr


def consts(l):
    C1 = sum(Fr(math.comb(math.comb(m, 3), m // 2 + 1), math.factorial(m))
             for m in range(3, 4 * l + 5))
    C2 = sum(Fr(math.comb(math.comb(m, 3), (m + 1) // 2), math.factorial(m - 1))
             for m in range(4, 2 * l + 1))
    return C1, C2


def pow10_bracket(num, den, D=60):
    """Bracket 10^(num/den), num an integer (any sign), den > 0, by rationals
    lo <= 10^(num/den) <= hi, each with denominator 10^D."""
    e = D * den + num
    assert e >= 0
    K = iroot(10 ** e, den)
    return Fr(K, 10 ** D), Fr(K + 1, 10 ** D)


def iroot(x, k):
    """floor(x^(1/k)) for integers x >= 0, k >= 1, by Newton's method."""
    if x < 2:
        return x
    r = 1 << ((x.bit_length() + k - 1) // k)
    while True:
        s = ((k - 1) * r + x // r ** (k - 1)) // k
        if s >= r:
            break
        r = s
    while r ** k > x:
        r -= 1
    while (r + 1) ** k <= x:
        r += 1
    return r


def exp_neg_upper(y):
    """Rational upper bound of exp(-y) for rational y > 0."""
    if y <= 0:
        raise ValueError
    if y < 200000:
        return Fr(10, 27) ** math.floor(y)
    K = 1000
    return Fr(math.factorial(K)) / (y ** K)


def F_exact(l, eps, a):
    """eps = Fraction, n = 10^a.  Returns (T1lo, T1hi, T2hi, T3hi, Flo, Fhi)."""
    C1, C2 = consts(l)
    delta = 1 - (2 * l + 3) * eps
    n = 10 ** a
    # T1 = (C1 + 4C2) * 10^(-a*delta)
    x = -a * delta
    lo, hi = pow10_bracket(x.numerator, x.denominator)
    T1lo, T1hi = (C1 + 4 * C2) * lo, (C1 + 4 * C2) * hi
    # T2 = exp(n log2 - n^(1+eps)/1536) <= exp(7n/10 - L/1536)
    x = a * (1 + eps)
    L, _ = pow10_bracket(x.numerator, x.denominator, D=0)
    y2 = L / 1536 - Fr(7, 10) * n
    assert y2 > 0
    T2hi = Fr(math.factorial(10)) / y2 ** 10
    # T3 = exp(g) - 1, g = 2n exp(-n^eps/64)
    x = a * eps
    L3, _ = pow10_bracket(x.numerator, x.denominator, D=0)
    g = 2 * n * exp_neg_upper(L3 / 64)
    assert g < 1
    T3hi = g / (1 - g)
    return T1lo, T1hi, T2hi, T3hi, T1lo, T1hi + T2hi + T3hi


def F_interval(l, eps, a):
    from mpmath import iv
    iv.dps = 120
    C1, C2 = consts(l)
    C = iv.mpf(C1.numerator) / C1.denominator + 4 * (iv.mpf(C2.numerator) / C2.denominator)
    e = iv.mpf(eps.numerator) / eps.denominator
    delta = 1 - (2 * l + 3) * e
    n = iv.mpf(10) ** a
    t1 = C * iv.exp(-delta * iv.log(n))
    t2 = iv.exp(n * iv.log(2) - iv.exp((1 + e) * iv.log(n)) / 1536)
    t3 = iv.exp(2 * n * iv.exp(-iv.exp(e * iv.log(n)) / 64)) - 1
    return t1, t2, t3, t1 + t2 + t3


def fmt(q, digits=6):
    """Decimal string of a positive Fraction (scientific), rounding not used for
    decisions."""
    if q == 0:
        return "0"
    e = math.floor(math.log10(q.numerator) - math.log10(q.denominator))
    m = q / Fr(10) ** e
    while m >= 10:
        m /= 10
        e += 1
    while m < 1:
        m *= 10
        e -= 1
    return f"{float(m):.{digits}f}e{e}"


def log10_upper(q):
    return math.log10(q.numerator) - math.log10(q.denominator)


def main():
    print("Audit T-09: F(n) of note Section 5, rigorous")
    cases = [(2, Fr(1, 8), 33), (3, Fr(1, 10), 60), (5, Fr(1, 14), 133)]
    allok = True
    for l, eps, a in cases:
        C1, C2 = consts(l)
        print(f"l={l} eps={eps} delta={1-(2*l+3)*eps} C1={C1} (= {fmt(C1)}) C2={C2}")
        # monotonicity start: n^eps >= max(1536, 64/eps), i.e. n >= max(...)^(1/eps)
        q = 1 / eps
        assert q.denominator == 1
        q = int(q)
        b = max(Fr(1536), 64 / eps)
        mono_ok = Fr(10) ** a >= b ** q
        print(f"  n_1 = 10^{a}: 4 | n_1: {10**a % 4 == 0}; n_1 >= 16: True; "
              f"n_1^eps >= max(1536, 64/eps) = {b}: {mono_ok} "
              f"(threshold 10^{q*math.log10(float(b)):.3f})")
        T1lo, T1hi, T2hi, T3hi, Flo, Fhi = F_exact(l, eps, a)
        print(f"  E: term1 in [{fmt(T1lo)}, {fmt(T1hi)}]; term2 <= 10^{log10_upper(T2hi):.1f}; "
              f"term3 <= 10^{log10_upper(T3hi):.1f}")
        ok = Fhi < 1
        print(f"  E: F(n_1) in [{fmt(Flo)}, {fmt(Fhi)}]; F(n_1) < 1: {ok}")
        allok &= ok and mono_ok
        t1, t2, t3, F = F_interval(l, eps, a)
        print(f"  I: term1 = [{float(t1.a):.12g}, {float(t1.b):.12g}]; "
              f"term2 hi = {iv_hi_str(t2)}; term3 hi = {iv_hi_str(t3)}")
        print(f"  I: F(n_1) = [{float(F.a):.12g}, {float(F.b):.12g}]; < 1: {F.b < 1}")
        allok &= bool(F.b < 1)
        # one power of 10 below: F >= term1 > 1?
        x = -(a - 1) * (1 - (2 * l + 3) * eps)
        T1lo_b = (C1 + 4 * C2) * pow10_bracket(x.numerator, x.denominator)[0]
        print(f"  E: at 10^{a-1}: term1 >= {fmt(T1lo_b)}; so F(10^{a-1}) > 1: {T1lo_b > 1}")
    # (E4): binom(n/4,3) >= n^3/1536 for n >= 16, binom(n/4,2) >= n^2/64 for n >= 8
    bad3 = [n for n in range(16, 100001, 4) if 1536 * math.comb(n // 4, 3) < n ** 3]
    bad2 = [n for n in range(8, 100001, 4) if 64 * math.comb(n // 4, 2) < n ** 2]
    print(f"(E4) exact check, n = 16..100000 (4 | n): cubic failures {bad3[:5]}; "
          f"n = 8..100000: quadratic failures {bad2[:5]}")
    print(f"(E4) the cubic bound at n = 12: 1536*binom(3,3) = 1536 < 1728 = 12^3: "
          f"{1536 * math.comb(3, 3) < 12 ** 3} (so n >= 16 is needed)")
    allok &= not bad3 and not bad2
    print("ALL OK" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1


def iv_hi_str(x):
    from mpmath import mpf, log10
    b = x.b
    if b == 0:
        return "0"
    return f"10^{float(log10(mpf(b))):.1f}"


if __name__ == "__main__":
    sys.exit(main())
