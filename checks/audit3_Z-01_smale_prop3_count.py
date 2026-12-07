"""Third audit of Z-01: Proposition 3 of Smale 1987 on the relations printed on p. 88.

Written independently of checks/audit_Z-01_smale_prop3.py and
checks/audit2_Z-01_smale_prop3.py (neither was read before this script was run).

Printed relations (p. 88): generators a_{m,k}, m >= 1, k >= 0; a_{m,k}^2 = 0; a product of
distinct generators is zero just when 2^(sum m_i + sum k_i) > d. The vanishing ideal is
spanned by monomials and is closed upward, so the cup length of H*_a (no H^0) is the
largest t with t distinct pairs of total weight sum (m_i + k_i) <= L, L = floor(log2 d).
There are exactly s pairs of weight s (m = 1..s, k = s - m).

Proposition 3 claims cup length c > (log2 d)^(2/3), i.e. c^3 > (log2 d)^2 (c >= 0).
In the block 2^L <= d < 2^(L+1) the cup length is c(L), and log2 d ranges over [L, L+1).
It fails at some d of the block iff c^3 <= (log2(2^(L+1)-1))^2,
and at every d of the block iff c^3 <= L^2.
Exact comparisons: c^3 <= x^2 with x = log2 D  <=>  c^(3/2) <= x  <=>  2^(c^(3/2)) <= D.
If c is a perfect square u^2 this is the integer test 2^(u^3) <= D. Otherwise c^(3/2) is
irrational and is compared with x in Decimal arithmetic at 1500 digits; the gap is checked
to exceed 10^-50.
"""
from decimal import Decimal, getcontext
from itertools import combinations
from math import isqrt

getcontext().prec = 1500
LN2 = Decimal(2).ln()


def cup_length_greedy(L):
    t, total, s = 0, 0, 1
    while True:
        for _ in range(s):
            if total + s > L:
                return t
            total += s
            t += 1
        s += 1


def cup_length_brute(L):
    pairs = [(m, k) for m in range(1, L + 1) for k in range(0, L) if m + k <= L]
    best = 0
    for r in range(len(pairs) + 1):
        if any(sum(m + k for m, k in sub) <= L for sub in combinations(pairs, r)):
            best = r
        else:
            break
    return best


def c32_le_log2(c, D):
    """Exact test of c^(3/2) <= log2(D) for integers c >= 0, D >= 1."""
    u = isqrt(c)
    if u * u == c:
        return (1 << (u ** 3)) <= D
    lhs = Decimal(c) ** 3
    lhs = lhs.sqrt()
    rhs = Decimal(D).ln() / LN2
    gap = abs(lhs - rhs)
    assert gap > Decimal(10) ** -50, ("gap too small", c, D)
    return lhs <= rhs


def main():
    for L in range(0, 7):
        g, b = cup_length_greedy(L), cup_length_brute(L)
        assert g == b, (L, g, b)
    print("greedy = brute force for L = 0..6")

    LMAX = 2000
    fail_some, fail_all = [], []
    for L in range(0, LMAX + 1):
        c = cup_length_greedy(L)
        top = (1 << (L + 1)) - 1
        some = c32_le_log2(c, top)          # fails at d = 2^(L+1) - 1
        if L == 0:
            alls = True                      # d = 1: c = 0, log2 d = 0, "0 > 0" false
        else:
            alls = c ** 3 <= L ** 2          # fails at d = 2^L, exact integers
        if alls:
            assert some
        if some:
            fail_some.append(L)
        if alls:
            fail_all.append(L)

    pos = [L for L in fail_some if L >= 1]
    print("blocks L in 0..%d where Prop. 3 fails at some d: %d" % (LMAX, len(fail_some)))
    print("  of them with L >= 1: %d; largest L: %d" % (len(pos), max(fail_some)))
    print("  any with L >= 133:", any(L >= 133 for L in fail_some))
    print("blocks where it fails at every d (L >= 1): %d" % len([L for L in fail_all if L >= 1]))
    print("L = 0 (d = 1) fails:", 0 in fail_some)
    for d in range(1, 9):
        L = d.bit_length() - 1
        c = cup_length_greedy(L)
        print("d=%d L=%d cup length %d, Prop. 3 holds: %s" % (d, L, c, not c32_le_log2(c, d)))
    print("cup length at L = 1..12:", [cup_length_greedy(L) for L in range(1, 13)])
    print("failing blocks with L >= 1:", pos)


if __name__ == "__main__":
    main()
