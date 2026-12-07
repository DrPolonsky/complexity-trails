"""Second audit of Z-01, B-003: Smale 1987, Proposition 3, on the relations as printed on p. 88.

Written independently of checks/audit_Z-01_smale_prop3.py (not read before this was run).

Printed relations (p. 88): generators a_{m,k}, m >= 1, k >= 0; a_{m,k}^2 = 0; a product of
distinct generators a_{m_1,k_1} ... a_{m_t,k_t} is zero just when 2^{sum m_i + sum k_i} > d.
So the cup length of H^*_a is c(d) = max t such that t distinct pairs have
sum (m_i + k_i) <= floor(log2 d) =: L.  There are exactly j pairs with m + k = j (m = 1..j).

Part 1: c as a function of L, by brute force over pair sets for small L (independent check of
        the greedy count), and by the greedy count for all L.
Part 2: for each L in 0..2000, does the strict inequality c(d) > (log2 d)^{2/3} fail for some
        integer d with 2^L <= d < 2^{L+1}?  The right side grows with d and c is constant on
        the block, so: fails at some d of the block <=> c^3 <= (log2(2^{L+1}-1))^2, evaluated
        with mpmath at 900 significant digits (enough to separate log2(2^{L+1}-1) from L+1 for
        L <= 2000); fails at every d of the block <=> c^3 <= L^2, exact in integers.
Part 3: small d, the strict inequality evaluated directly.
"""
from itertools import combinations
import mpmath
mpmath.mp.dps = 900


def pairs_up_to(J):
    return [(m, j - m) for j in range(1, J + 1) for m in range(1, j + 1)]


def c_greedy(L):
    # take pairs in order of m+k; j copies of weight j
    total, t, j = 0, 0, 1
    while True:
        for _ in range(j):
            if total + j > L:
                return t
            total += j
            t += 1
        j += 1


def c_brute(L):
    P = pairs_up_to(L)  # pairs with m+k > L can never be used
    best = 0
    for t in range(len(P) + 1):
        ok = any(sum(m + k for (m, k) in S) <= L for S in combinations(P, t))
        if ok:
            best = t
        else:
            break
    return best


def main():
    print("Part 1: greedy against brute force, L = 0..9")
    for L in range(0, 10):
        g, b = c_greedy(L), c_brute(L)
        print(f"  L={L}: greedy {g}, brute {b}, {'agree' if g == b else 'DISAGREE'}")
        assert g == b

    print("Part 2: blocks 2^L <= d < 2^(L+1) where c(d) > (log2 d)^(2/3) fails")
    some, every = [], []
    for L in range(0, 2001):
        c = c_greedy(L)
        dmax = 2 ** (L + 1) - 1
        lg = mpmath.log(mpmath.mpf(dmax), 2)
        if mpmath.mpf(c) ** 3 <= lg ** 2:
            some.append(L)
        if c ** 3 <= L * L:
            every.append(L)
    print("  fails at some d, L in 0..2000:", len(some), "blocks")
    print("  of which with L >= 1:", len([L for L in some if L >= 1]))
    print("  largest such L:", max(some))
    print("  list:", some)
    print("  fails at every d of the block:", len(every), "blocks:", every)
    print("  none with 133 <= L <= 2000:", all(L <= 132 for L in some))

    print("Part 3: small d")
    for d in (1, 2, 3, 4, 5, 7, 8):
        L = d.bit_length() - 1
        c = c_greedy(L)
        # c > (log2 d)^{2/3}  <=>  c^3 > (log2 d)^2
        holds = mpmath.mpf(c) ** 3 > mpmath.log(mpmath.mpf(d), 2) ** 2
        print(f"  d={d}: L={L}, cup length on printed relations {c}, strict inequality holds: {holds}")


if __name__ == "__main__":
    main()
