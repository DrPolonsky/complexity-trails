"""Audit of Z-01, entry B-003: Proposition 3 of Smale 1987 for small d.

Run: python3 -I checks/audit_Z-01_smale_prop3.py > checks/audit_Z-01_smale_prop3.log

Input taken from the source only (J. Complexity 3 (1987), p. 88, proof of Proposition 3,
as printed): generators a_{m,k} (m >= 1, k >= 0) of H^*_a(P_d - Sigma; Z_2), relations
a_{m,k}^2 = 0, and a_{m1,k1} ... a_{mt,kt} = 0 just when 2^(m1+...+mt+k1+...+kt) > d.
Under these relations a product of t distinct generators is nonzero iff
sum (m_i + k_i) <= log2 d, and the cup length is the largest such t.
(Whether Smale's paraphrase of Fuchs 1970 is exact is not checked here.)

Proposition 3 claims: cup length > (log2 d)^(2/3).
The cup length depends on d only through L = floor(log2 d), since the sums are integers.
For each L the worst d in [2^L, 2^(L+1)) is d = 2^(L+1) - 1.
"""
import math


def cup_length(L):
    """Largest t such that t distinct pairs (m,k), m>=1, k>=0, have sum of (m+k) <= L.
    The value s = m+k is taken by exactly s pairs; take the cheapest pairs first."""
    t = 0
    cost = 0
    s = 1
    while True:
        for _ in range(s):
            if cost + s > L:
                return t
            cost += s
            t += 1
        s += 1


def main():
    fails = []
    for L in range(1, 2001):
        t = cup_length(L)
        lo_d = 2 ** L
        hi_d = 2 ** (L + 1) - 1
        bound_lo = L ** (2 / 3)
        bound_hi = math.log2(hi_d) ** (2 / 3)
        fail_lo = not (t > bound_lo)
        fail_hi = not (t > bound_hi)
        if fail_lo or fail_hi:
            fails.append((L, t, round(bound_lo, 3), round(bound_hi, 3), fail_lo, fail_hi))
    print("Proposition 3 as printed, with the relations as printed on p. 88.")
    print("Each line: L = floor(log2 d), cup length t, (log2 d)^(2/3) at d = 2^L and at d = 2^(L+1)-1,")
    print("and whether 't > bound' fails at d = 2^L and at d = 2^(L+1)-1.")
    for row in fails[:40]:
        print(row)
    print("number of L in 1..2000 with some failing d:", len(fails))
    if fails:
        print("largest such L:", fails[-1][0])
    print("d = 2: cup length", cup_length(1), "; (log2 2)^(2/3) =", 1.0, "; claim 'greater than' holds:", cup_length(1) > 1.0)


if __name__ == "__main__":
    main()
