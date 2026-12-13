#!/usr/bin/env python3
"""M-10: arithmetic check of Claim D1 of notes/m/M-10-threshold-ledger.md.

Version 2 (run 277, after the first audit, defect M1): part (a) is now the bound
2*k*log2(m) that proved statements give (all tables parity; K-05 Lemma P), in place of
the weaker k*log2(m) of version 1.

Claim D1 (derived in the note from proved statements of K-04 and K-05, part (b) on the
Ta-1 reading of K-05, Section 5.3):

  For N >= 128, with the P2 parameters of K-04 (L = floor(log2 N), Lam = ceil(log2 L),
  m = L - Lam, k = max{j : m^j <= 2^(L-1)}), ell = log2 N, lam = log2 log2 N:

  (a) the lower estimate from proved statements  U(N) = 2*k*log2(m)  satisfies
        U(N) > 2*(ell - lam - 2);
  (b) the estimate on the Ta-1 reading, without the constant log2(c1),
        B(N) = (m - 1 - log2(4 + log2(m+1))) + 2*(k-1)*log2(m)
      satisfies
        B(N) > 3*ell - 5*lam - 7 - log2(4 + log2(ell+1)).

This script checks (a) and (b) for N = 2^j - 1, 2^j, 2^j + 1 (7 <= j <= 4000; N >= 128)
and for every N in [128, 2^16]. Integer parameters are computed exactly. Logarithms of
the reals are computed with Python's decimal module at 60 digits for the large cases,
and the margin of each inequality is required to exceed 1e-9. It prints the smallest
margin found and the ratios U/ell and B/ell at a few sizes.
"""
from decimal import Decimal, getcontext
import math

getcontext().prec = 60
LN2 = Decimal(2).ln()


def log2d(x):
    """log2 of a positive integer or Decimal, as Decimal."""
    return Decimal(x).ln() / LN2


def params(N):
    L = N.bit_length() - 1          # floor(log2 N), exact
    Lam = (L - 1).bit_length()      # ceil(log2 L) for L >= 1, exact
    m = L - Lam
    k = 0
    p = 1
    while p * m <= 2 ** (L - 1):
        p *= m
        k += 1
    return L, Lam, m, k


def check(N):
    L, Lam, m, k = params(N)
    assert m >= 4 and k >= 1, (N, m, k)
    assert k * 2 ** m + m ** k <= N, N           # K-04 Lemma P2 (2), rechecked
    ell = log2d(N)
    lam = log2d(ell)
    lm = log2d(m)
    U = 2 * k * lm
    margin_a = U - 2 * (ell - lam - 2)
    B = (m - 1 - log2d(4 + log2d(m + 1))) + 2 * (k - 1) * lm
    rhs_b = 3 * ell - 5 * lam - 7 - log2d(4 + log2d(ell + 1))
    margin_b = B - rhs_b
    return float(margin_a), float(margin_b), float(U / ell), float(B / ell), m, k


def name(N):
    """Short name of N: the number itself if small, else 2^j + e."""
    if N < 10 ** 6:
        return str(N)
    j = N.bit_length() - 1
    e = N - 2 ** j
    if e > 2:
        j += 1
        e = N - 2 ** j
    return f"2^{j}{e:+d}" if e else f"2^{j}"


def main():
    min_a = (math.inf, None)
    min_b = (math.inf, None)
    count = 0
    cases = list(range(128, 2 ** 16 + 1))
    for j in range(7, 4001):
        for N in (2 ** j - 1, 2 ** j, 2 ** j + 1):
            if N >= 128:
                cases.append(N)
    for N in cases:
        a, b, ru, rb, m, k = check(N)
        count += 1
        assert a > 1e-9, ("(a) fails", N, a)
        assert b > 1e-9, ("(b) fails", N, b)
        if a < min_a[0]:
            min_a = (a, N)
        if b < min_b[0]:
            min_b = (b, N)
    print(f"cases checked: {count}")
    print(f"(a) holds in every case; smallest margin {min_a[0]:.6f} at N = {name(min_a[1])}")
    print(f"(b) holds in every case; smallest margin {min_b[0]:.6f} at N = {name(min_b[1])}")
    print("ratios U/log2 N (U = 2 k log2 m) and B/log2 N (B without log2 c1):")
    for j in (8, 16, 32, 64, 128, 256, 1024, 4000):
        a, b, ru, rb, m, k = check(2 ** j)
        print(f"  N = 2^{j}: m = {m}, k = {k}, U/ell = {ru:.4f}, B/ell = {rb:.4f}")


if __name__ == "__main__":
    main()
