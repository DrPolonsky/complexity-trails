#!/usr/bin/env python3
"""K-13: checks for the lower bounds of seed N25 (note notes/k/K-13-lower-bounds.md).

Part 1. The sets A_k, B_k of N25 (b), built for small (n, k). Checks:
  A_k is inside the zeros and B_k inside the ones of T^{<>k} (evaluated directly);
  least degrees d_A, d_B against (n-1)^k and 2^k; |E|^2/(|A||B|).
Part 1b (added after the first audit). For the same cases, in exact integers:
  |E| = (n-1)^k |A| and |E| = 2^k |B|. With the least degrees of part 1 this shows that
  every point of A_k has exactly (n-1)^k, and every point of B_k exactly 2^k, neighbours
  on the other side; and |E|^2 = (2(n-1))^k |A||B|, so phi(A_k,B_k) = (2(n-1))^k exactly.
Part 2. The bounds of the note, in exact integer arithmetic, against the exact
  values of the audited note K-15 (copied by hand from its tables 3.2 and 4.4).
Part 3. Identities used in the note, checked on a grid:
  ceil(k log 2(n-1)) = kb + ceil(k log(2(n-1)/n)) for n = 2^b;
  ceil(k log 2(n-1)) = kb + k  iff  (1-1/n)^k > 1/2  (and the seed's range k <= (n-1)/2
  lies inside it);  lower bound <= upper bound of Theorem 27 of K-12
  (kb+6k+ceil(log b)+1; for n = 2^b it is also the bound of Theorem 6.1 of K-12).
  The "iff" is checked at every point of the grid, n = 2 included (the skip at n = 2 of
  the first version was removed after the referee's report; it changed no printed line).
  For b >= 9 the grid k < 200 lies below the threshold, so there part 3 tests one side.
Part 3b (added after the referee's report). The "iff" on both sides of the threshold:
  for n = 2^b, 1 <= b <= 14, every k <= min(3n+5, 12000), in exact integers
  (incremental powers): ceil(k log 2(n-1)) = kb + k  iff  2(n-1)^k > n^k. Prints the
  threshold (least k where equality fails) and how many k were tested on each side.
Pure Python, no third-party modules. Sizes are bounded before building (cap below).
"""
import itertools
import math
import sys

CAP = 2_000_000  # largest set built in part 1


def ceil_log2_int(m):
    """least d >= 0 with 2^d >= m, for an integer m >= 1 (exact)."""
    assert m >= 1
    return (m - 1).bit_length()


def T2(vals):
    return 1 if sum(vals) >= 2 else 0


def evaluate(x, n, k):
    """value of T^{<>k} at x, an integer of n^k bits (bit i = input i; blocks consecutive)."""
    vals = [(x >> i) & 1 for i in range(n ** k)]
    for _ in range(k):
        vals = [T2(vals[i:i + n]) for i in range(0, len(vals), n)]
    assert len(vals) == 1
    return vals[0]


def build_sets(n, k):
    """A_k, B_k of N25 (b) as sets of integers of n^k bits."""
    A, B = {0}, {1}
    for lev in range(k):
        w = n ** lev  # bits per block at this step
        sizeA = n * len(B) * len(A) ** (n - 1)
        sizeB = (n * (n - 1) // 2) * len(B) ** 2 * len(A) ** (n - 2)
        if sizeA > CAP or sizeB > CAP:
            return None
        A_list, B_list = list(A), list(B)

        def glue(parts):
            v = 0
            for j, p in enumerate(parts):
                v |= p << (j * w)
            return v
        newA, newB = set(), set()
        for j in range(n):  # the one block in B
            for parts in itertools.product(*[(B_list if i == j else A_list) for i in range(n)]):
                newA.add(glue(parts))
        for j1, j2 in itertools.combinations(range(n), 2):
            for parts in itertools.product(*[(B_list if i in (j1, j2) else A_list) for i in range(n)]):
                newB.add(glue(parts))
        assert len(newA) == sizeA and len(newB) == sizeB
        A, B = newA, newB
    return A, B


def degrees(S, other, N):
    """least number of neighbours (Hamming distance 1) in `other`, and the edge count."""
    least, edges = None, 0
    for x in S:
        d = 0
        for i in range(N):
            if (x ^ (1 << i)) in other:
                d += 1
        edges += d
        least = d if least is None else min(least, d)
    return least, edges


def part1():
    print("Part 1. The sets of N25 (b)")
    print("n k |A| |B| d_A d_B (n-1)^k 2^k d_A*d_B (2(n-1))^k |E|^2/(|A||B|) values_ok")
    cases = [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (5, 1), (5, 2), (6, 1), (6, 2)]
    allok = True
    exact = []  # (n, k, |E|, |A|, |B|) for part 1b
    for n, k in cases:
        res = build_sets(n, k)
        if res is None:
            print(f"{n} {k} skipped: a set would exceed the cap {CAP}")
            continue
        A, B = res
        ok = all(evaluate(a, n, k) == 0 for a in A) and all(evaluate(b, n, k) == 1 for b in B)
        dA, eA = degrees(A, B, n ** k)
        dB, eB = degrees(B, A, n ** k)
        assert eA == eB
        kh = eA * eA / (len(A) * len(B))
        ok = ok and dA >= (n - 1) ** k and dB >= 2 ** k and dA * dB >= (2 * (n - 1)) ** k
        allok = allok and ok
        exact.append((n, k, eA, len(A), len(B), dA, dB))
        print(n, k, len(A), len(B), dA, dB, (n - 1) ** k, 2 ** k, dA * dB, (2 * (n - 1)) ** k,
              f"{kh:.4f}", ok)
    print("part 1 all ok:", allok)
    print()
    print("Part 1b. Exact degrees, in integers: |E| = (n-1)^k |A| = 2^k |B|, least degrees as in part 1")
    print("n k |E| (n-1)^k*|A| 2^k*|B| |E|^2==(2(n-1))^k*|A|*|B| exact_ok")
    ok1b = True
    for n, k, e, a, bb, dA, dB in exact:
        c1 = (e == (n - 1) ** k * a) and dA >= (n - 1) ** k
        c2 = (e == 2 ** k * bb) and dB >= 2 ** k
        c3 = (e * e == (2 * (n - 1)) ** k * a * bb)
        ok = c1 and c2 and c3
        ok1b = ok1b and ok
        print(n, k, e, (n - 1) ** k * a, 2 ** k * bb, c3, ok)
    print("part 1b all ok:", ok1b)
    return allok and ok1b


# Exact values from the audited note K-15 (tables 3.2 and 4.4). None = not exact there.
K15_L = {2: 2, 3: 5, 4: 8, 5: 12}
K15_Lm = {2: 2, 3: 5, 4: 8, 5: 12, 6: 16}
K15_L_upper = {6: 16, 7: 20, 8: 24}
K15_D = {2: 1, 3: 3, 4: 3, 5: 4, 6: 4, 7: 5, 8: 5}
K15_comp = {  # (n, k=2): (L upper, L lower complete or derived, D upper, D lower, D_m lower)
    3: dict(L_up=25, D_up=6, D_lo=4, Dm_lo=5),
    4: dict(L_up=64, D_up=6, D_lo=6, Dm_lo=6),
}


def L1_lower(n):
    """ceil(n log2 n) = least m with 2^m >= n^n (exact)."""
    return ceil_log2_int(n ** n)


def bound_a(n, k, L1):
    """N25 (a): L(T^{<>k}) >= n^(k-1) L1; returns (leaf bound, depth bound)."""
    lb = n ** (k - 1) * L1
    return lb, ceil_log2_int(lb)


def bound_b(n, k):
    lb = (2 * (n - 1)) ** k
    return lb, ceil_log2_int(lb)


def part2():
    print()
    print("Part 2. Bounds against the exact values of K-15")
    ok = True
    print("k=1: n | ceil(n log n) | 2(n-1) | K-15 L | K-15 L_m | K-15 L upper | depth lower (a) | depth lower (b) | K-15 D")
    for n in range(2, 9):
        L1 = L1_lower(n)
        _, da = bound_a(n, 1, L1)
        _, db = bound_b(n, 1)
        exL, exLm, upL, exD = K15_L.get(n), K15_Lm.get(n), K15_L_upper.get(n), K15_D.get(n)
        if exL is not None:
            ok = ok and L1 <= exL and 2 * (n - 1) <= exL
        if exLm is not None:
            ok = ok and L1 <= exLm
        if upL is not None:
            ok = ok and L1 <= upL
        ok = ok and max(da, db) <= exD
        print(n, L1, 2 * (n - 1), exL, exLm, upL, da, db, exD)
    print("Remark: where ceil(n log n) equals the K-15 upper bound, the value is then pinned (sourced lower bound + computed formula).")
    for n in range(2, 9):
        up = K15_L.get(n) or K15_L_upper.get(n)
        print(f"  n={n}: ceil(n log n)={L1_lower(n)}, K-15 upper {up}, equal: {L1_lower(n) == up}")
    print("k=2:")
    for n in (3, 4):
        L1 = K15_L[n]
        la, da = bound_a(n, 2, L1)
        lb_, db = bound_b(n, 2)
        c = K15_comp[n]
        ok = ok and max(la, lb_) <= c["L_up"] and max(da, db) <= c["D_up"]
        print(f"  n={n}: (a) L>={la}, D>={da}; (b) L>={lb_}, D>={db}; K-15: L<={c['L_up']}, D in [{c['D_lo']},{c['D_up']}], D_m>={c['Dm_lo']}")
    print("part 2 all ok:", ok)
    return ok


def part3():
    print()
    print("Part 3. Identities on a grid")
    ok = True
    for b in range(1, 21):
        n = 2 ** b
        thr = None  # least k with ceil(k log 2(n-1)) != kb + k
        for k in range(1, 3 * n + 3 if n <= 64 else 200):
            lhs = ceil_log2_int((2 * (n - 1)) ** k)
            # kb + ceil(k log(2(n-1)/n)): least d with 2^d >= (2(n-1))^k / n^k, i.e. 2^d n^k >= (2(n-1))^k
            d = 0
            while (2 ** d) * n ** k < (2 * (n - 1)) ** k:
                d += 1
            ok = ok and lhs == k * b + d
            eq = (lhs == k * b + k)
            crit = 2 * (n - 1) ** k > n ** k  # (1-1/n)^k > 1/2
            ok = ok and (eq == crit)
            if n == 2:
                ok = ok and lhs == k  # 2(n-1)=2
            if 2 * k <= n - 1:
                ok = ok and eq
            if not eq and thr is None:
                thr = k
            # lower bound <= upper bound of K-12 Theorem 27 (n = 2^b)
            lowA = ceil_log2_int(n ** (k - 1) * L1_lower(n)) if b <= 6 else k * b + ceil_log2_int(b)
            low = max(lowA, lhs)
            up = k * b + 6 * k + ceil_log2_int(b) + 1
            ok = ok and low <= up
        if b <= 12:
            print(f"  b={b}: least k with ceil(k log 2(n-1)) < kb+k: {thr}; seed's range k <= (n-1)/2 = {(n - 1) / 2}; 1/log2(n/(n-1)) = {1 / math.log2(n / (n - 1)) if n > 2 else 'n=2'}")
    print("part 3 all ok:", ok)
    print()
    print("Table: best lower bound of the note, n = 2^b: max((a), (b)) and which one wins")
    print("b k (a)=kb+ceil(log b) (b)=ceil(k log 2(n-1)) max  upper(K-12 Thm 27)")
    for b in (1, 2, 3, 4, 5, 6, 8, 16):
        n = 2 ** b
        for k in (1, 2, 3, 4, 5, 8):
            la = k * b + ceil_log2_int(b)
            lb = ceil_log2_int((2 * (n - 1)) ** k)
            print(b, k, la, lb, max(la, lb), k * b + 6 * k + ceil_log2_int(b) + 1)
    return ok


def part3b():
    print()
    print("Part 3b. The iff of Theorem 3.4 on both sides of the threshold, n = 2^b, 1 <= b <= 14")
    print("b kmax threshold(least k with ceil(k log 2(n-1)) < kb+k) k_tested_equal k_tested_below 1/log2(n/(n-1))")
    ok = True
    for b in range(1, 15):
        n = 2 ** b
        kmax = min(3 * n + 5, 12000)
        M = 1  # (2(n-1))^k
        P = 1  # (n-1)^k
        thr, n_eq, n_ne = None, 0, 0
        for k in range(1, kmax + 1):
            M *= 2 * (n - 1)
            P *= (n - 1)
            lhs = ceil_log2_int(M)
            eq = (lhs == k * b + k)
            crit = 2 * P > (1 << (b * k))  # 2(n-1)^k > n^k
            ok = ok and (eq == crit)
            if eq:
                n_eq += 1
            else:
                n_ne += 1
                if thr is None:
                    thr = k
            if thr is not None and eq:
                ok = False  # equality must not come back after the threshold
        side_ok = (n_ne > 0) and (n_eq > 0 or b == 1)
        ok = ok and side_ok
        print(b, kmax, thr, n_eq, n_ne, (1 / math.log2(n / (n - 1))) if n > 2 else "n=2")
    print("part 3b all ok:", ok)
    return ok


if __name__ == "__main__":
    r1 = part1()
    r2 = part2()
    r3 = part3()
    r3b = part3b()
    print()
    print("ALL OK" if (r1 and r2 and r3 and r3b) else "SOME CHECK FAILED")
    sys.exit(0 if (r1 and r2 and r3 and r3b) else 1)
