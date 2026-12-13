#!/usr/bin/env python3
"""Audit of M-10, Claim D1 (notes/m/M-10-threshold-ledger.md, Section 2.0).

Independent of checks/M-10_tn_bounds.py. Parameters of K-04, 1.4 (P2) are computed
with integer arithmetic only: L = floor(log2 N) from bit_length, Lam = ceil(log2 L) by
search, m = L - Lam, k = max{j : m^j <= 2^(L-1)}.

Checks, for N in [128, 2^14] (every N) and N = 2^j + e, e in {-1, 0, 1}, 7 <= j <= 3000:
 (a)  k*log2(m) > log2 N - log2 log2 N - 2                     (Claim D1 (a))
 (b)  m - 1 - log2(4 + log2(m+1)) + 2(k-1) log2(m)
        > 3 log2 N - 5 log2 log2 N - 7 - log2(4 + log2(log2 N + 1))   (Claim D1 (b), no c1)
 (p)  the bound that K-05 Lemma P (proved) gives through K-04 Lemma 2 with all tables
      parity: D(T_N) >= D(parity_{m^k}) >= 2 k log2 m, compared with the bound of (a)
      and with 2(log2 N - log2 log2 N - 2).
Also the intermediate facts used in the proof of (b): m >= ell - lam - 2, log2 m <= lam,
m <= ell, k >= 2.
Real logarithms with mpmath at 80 digits; N up to 2^3001 has ell about 3001.
"""
import mpmath as mp

mp.mp.dps = 80


def p2(N):
    L = N.bit_length() - 1
    Lam = 0
    while (1 << Lam) < L:
        Lam += 1
    m = L - Lam
    k = 0
    while m ** (k + 1) <= (1 << (L - 1)):
        k += 1
    return L, Lam, m, k


def lg(x):
    return mp.log(x, 2)


def check(N):
    L, Lam, m, k = p2(N)
    ell = lg(mp.mpf(N))
    lam = lg(ell)
    lm = lg(m)
    a_lhs = k * lm
    a_rhs = ell - lam - 2
    b_lhs = m - 1 - lg(4 + lg(m + 1)) + 2 * (k - 1) * lm
    b_rhs = 3 * ell - 5 * lam - 7 - lg(4 + lg(ell + 1))
    facts = (m >= ell - lam - 2, lm <= lam, m <= ell, k >= 2, k * (1 << m) + m ** k <= N)
    return a_lhs - a_rhs, b_lhs - b_rhs, 2 * k * lm, facts, m, k, ell


def main():
    cases = list(range(128, (1 << 14) + 1))
    for j in range(7, 3001):
        for e in (-1, 0, 1):
            N = (1 << j) + e
            if N >= 128:
                cases.append(N)
    cases = sorted(set(cases))
    mina = (mp.inf, None)
    minb = (mp.inf, None)
    bad = []
    for N in cases:
        da, db, twok, facts, m, k, ell = check(N)
        if not all(facts):
            bad.append(("facts", N, facts))
        if da <= 0:
            bad.append(("a", N, da))
        if db <= 0:
            bad.append(("b", N, db))
        if da < mina[0]:
            mina = (da, N)
        if db < minb[0]:
            minb = (db, N)
    print("cases:", len(cases))
    print("failures:", bad[:10], "count", len(bad))
    print("min margin (a): %.6f at N with bit length %d" % (float(mina[0]), mina[1].bit_length()))
    print("min margin (b): %.6f at N with bit length %d" % (float(minb[0]), minb[1].bit_length()))
    print("Lemma P route (proved): 2 k log m against the bound k log m of D1 (a)")
    for j in (7, 8, 16, 32, 64, 128, 256, 1024, 3000):
        N = 1 << j
        da, db, twok, facts, m, k, ell = check(N)
        print("  N=2^%d m=%d k=%d  k log m/ell=%.4f  2k log m/ell=%.4f  2(ell-lam-2)/ell=%.4f"
              % (j, m, k, float(twok / 2 / ell), float(twok / ell),
                 float(2 * (ell - lg(ell) - 2) / ell)))


if __name__ == "__main__":
    main()
