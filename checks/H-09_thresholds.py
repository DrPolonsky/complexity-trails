"""H-09: numerical thresholds used in notes/h/H-09-lemma74-inputs.md.

Run: python3 -I checks/H-09_thresholds.py > checks/H-09_thresholds.log

T1  Threshold n1 such that every proper primitive group of degree n >= n1 has
    order <= 6^(n-1), using the bounds of Dixon-Mortimer (DM96):
    Thm 5.3A(iii): primitive, not 2-transitive => |G| < exp(4 sqrt(n) (ln n)^2);
    Thm 5.6A:      proper 2-transitive        => |G| <= exp(72 (ln n)^3).
    (DM uses natural log: p. 166 writes "log n >= log 6 > 1.79".)
T2  DM Exercise 5.2.1: (1/2) floor((n+1)/2)! > binom(n, floor(n/2)) for n >= 15 and n = 13.
T3  (1/2) binom(2m, m) >= binom(2m, 2) for m >= 4, so case (ii) of DM Thm 5.2A
    cannot occur with r = 2 once the degree is >= 8.
T4  Case 3 replacement: least n2 (searched on a grid) beyond which
    ln(ceil(c n)!/2) > max(4 sqrt(n) (ln n)^2, 72 (ln n)^3), for c = 1/(e 2^k).
T5  Cor 90 with Lemma 89': the threshold C0 * e * 2^k.
T6  |PSL_d(2)| is not m!/2 for 5 <= d <= 40 (example separating "section" from
    "composition factor" in Section 3 of the note).
"""
import math

LN6 = math.log(6.0)


def lnB(n):
    ln = math.log(n)
    return max(4.0 * math.sqrt(n) * ln * ln, 72.0 * ln ** 3)


def t1(limit=3_000_000):
    last_fail = None
    for n in range(2, limit + 1):
        if lnB(n) > (n - 1) * LN6:
            last_fail = n
    n1 = last_fail + 1
    # Monotonicity beyond the limit: both (ln n)^2/sqrt(n) and ln n/sqrt(n) and
    # (ln n)^2/n are decreasing for n > e^4, so the derivatives
    #   g'(n) = ln6 - (2 (ln n)^2 + 8 ln n)/sqrt(n)   for (n-1)ln6 - 4 sqrt(n)(ln n)^2
    #   h'(n) = ln6 - 216 (ln n)^2 / n                for (n-1)ln6 - 72 (ln n)^3
    # are increasing there; it suffices that both are > 0 at n1 and the
    # inequality holds on [n1, limit].
    ln = math.log(n1)
    gp = LN6 - (2 * ln * ln + 8 * ln) / math.sqrt(n1)
    hp = LN6 - 216 * ln * ln / n1
    print(f"T1 last failing n = {last_fail}; n1 = {n1}; g'(n1) = {gp:.4f} > 0: {gp > 0}; "
          f"h'(n1) = {hp:.4f} > 0: {hp > 0}; checked up to {limit}")
    # for n < n1: n! <= n^(n-1) <= C0^(n-1) with C0 = max(6, n1)
    C0 = max(6, n1)
    print(f"T1 C0 = max(6, n1) = {C0}")
    return C0


def t2(limit=3000):
    bad = []
    for n in range(5, limit + 1):
        lhs2 = math.factorial((n + 1) // 2)          # 2 * lhs
        rhs2 = 2 * math.comb(n, n // 2)
        if not lhs2 > rhs2:
            bad.append(n)
    print(f"T2 n in [5,{limit}] where (1/2)floor((n+1)/2)! > binom(n,floor(n/2)) FAILS: {bad}")


def t3(limit=3000):
    bad = [m for m in range(2, limit + 1) if not math.comb(2 * m, m) >= 2 * math.comb(2 * m, 2)]
    print(f"T3 m in [2,{limit}] where (1/2)binom(2m,m) >= binom(2m,2) FAILS: {bad}")


def t4():
    for k in (1, 2, 3):
        c = 1.0 / (math.e * 2 ** k)
        # scan n on a multiplicative grid, then refine linearly
        def ok(n):
            m = math.ceil(c * n)
            return math.lgamma(m + 1) - math.log(2) > lnB(n)
        last_fail = None
        n = 10
        while n < 10 ** 9:
            if not ok(n):
                last_fail = n
            n = int(n * 1.01) + 1
        # linear refinement above the last grid failure
        lo = last_fail
        n = lo
        lf = lo
        while n < lo * 1.05 + 10:
            if not ok(n):
                lf = n
            n += 1
        # check the grid holds from lf+1 up to 1e9 (already scanned on grid)
        print(f"T4 k={k}, c=1/(e*2^k)={c:.5f}: last failing n (grid then linear) = {lf}; "
              f"n2 ~ {lf + 1}")


def t5(C0):
    for k in (1, 2, 3):
        print(f"T5 k={k}: Cor 90 via Lemma 89' holds for n > C0*e*2^k = {C0 * math.e * 2 ** k:.0f}")


def t6(dmax=40):
    """|PSL_d(2)| = |GL_d(2)| is not m!/2 for any m, for 5 <= d <= dmax
    (so PSL_d(2) is not isomorphic to an alternating group; A_8 = PSL_4(2) is d = 4)."""
    clash = []
    for d in range(4, dmax + 1):
        order = 1
        for i in range(d):
            order *= (2 ** d - 2 ** i)
        m, f = 1, 1
        while f // 2 < order or m < 3:
            m += 1
            f *= m
        if f // 2 == order and m >= 3:
            clash.append((d, m))
    print(f"T6 d in [4,{dmax}] with |PSL_d(2)| = m!/2 for some m: {clash}")


if __name__ == "__main__":
    C0 = t1()
    t2()
    t3()
    t4()
    t5(C0)
    t6()
