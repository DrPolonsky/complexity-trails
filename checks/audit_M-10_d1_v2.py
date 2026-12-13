#!/usr/bin/env python3
"""Second audit of M-10 (run 277 revision), Claim D1 and the arithmetic around it.

Independent of checks/M-10_tn_bounds.py. P2 parameters (K-04, 1.4) by integer search.
Reals with mpmath at 80 digits.

For N in [128, 2^14] (all) and N = 2^j + e, e in {-1,0,1}, 7 <= j <= 3000:
 (a2)  2 k log m > 2 log N - 2 log log N - 4         (Claim D1 (a), run 277)
 (b)   m - 1 - log(4+log(m+1)) + 2(k-1) log m
         > 3 log N - 5 log log N - 7 - log(4 + log(log N + 1))   (D1 (b), without log c1)
 (dm)  for the DM-1 remark of Section 2.0:  m + (k-1) log m <= 2 log N,
       and m + 2(k-1) log m >= 3 log N - 5 log log N - 6.
 (x)   the sentence of the paragraph "Computed": the estimate of (a) is the larger one at
       N = 2^8, and the (b) estimate WITHOUT log c1 is the larger one "from N = 2^16 on".
       We report the last N below 2^16 and the first N at or above 2^16 where the order
       differs from that sentence, within the tested set.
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
    return L, m, k


def lg(x):
    return mp.log(x, 2)


def main():
    cases = list(range(128, (1 << 14) + 1))
    for j in range(7, 3001):
        for e in (-1, 0, 1):
            N = (1 << j) + e
            if N >= 128:
                cases.append(N)
    cases = sorted(set(cases))
    fail = []
    min_a = (mp.inf, None)
    min_b = (mp.inf, None)
    order_viol_after = []
    first_b_bigger = None
    for N in cases:
        L, m, k = p2(N)
        ell = lg(mp.mpf(N))
        lam = lg(ell)
        lm = lg(m)
        U = 2 * k * lm
        da = U - (2 * ell - 2 * lam - 4)
        B = m - 1 - lg(4 + lg(m + 1)) + 2 * (k - 1) * lm
        db = B - (3 * ell - 5 * lam - 7 - lg(4 + lg(ell + 1)))
        if da <= 0:
            fail.append(("a2", N))
        if db <= 0:
            fail.append(("b", N))
        if not (m + (k - 1) * lm <= 2 * ell):
            fail.append(("dm1", N))
        if not (m + 2 * (k - 1) * lm >= 3 * ell - 5 * lam - 6):
            fail.append(("dm2", N))
        if da < min_a[0]:
            min_a = (da, N)
        if db < min_b[0]:
            min_b = (db, N)
        if B > U and first_b_bigger is None:
            first_b_bigger = N
        if N >= (1 << 16) and not (B > U):
            order_viol_after.append(N)
    print("cases:", len(cases))
    print("failures:", fail[:10], "count", len(fail))
    print("min margin (a2): %.6f at N of bit length %d" % (float(min_a[0]), min_a[1].bit_length()))
    print("min margin (b):  %.6f at N of bit length %d" % (float(min_b[0]), min_b[1].bit_length()))
    print("first tested N with B (no log c1) > 2k log m:", first_b_bigger)
    print("tested N >= 2^16 with B <= 2k log m:", order_viol_after[:5], len(order_viol_after))
    for j in (8, 12, 13, 14, 16, 4000 if False else 3000):
        N = 1 << j
        L, m, k = p2(N)
        ell = lg(mp.mpf(N))
        lm = lg(m)
        U = 2 * k * lm
        B = m - 1 - lg(4 + lg(m + 1)) + 2 * (k - 1) * lm
        print("  N=2^%d m=%d k=%d 2klogm/ell=%.4f B/ell=%.4f" % (j, m, k, float(U / ell), float(B / ell)))


if __name__ == "__main__":
    main()
