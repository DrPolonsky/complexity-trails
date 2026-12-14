#!/usr/bin/env python3
"""K-14: exact and numerical checks beside the proofs of notes/k/K-14-one-sided-coins.md.

Every check prints PASS or FAIL. Nothing here is a step of a proof; each check sits
beside a statement that the note proves by hand.

C1  ceil(log2(ceil(a))) == ceil(log2(a)) for rationals a >= 1 (grid, exact arithmetic).
C2  Covering step of Lemma 29.1: for random 0/1 goodness matrices with row density >= p,
    the greedy family has at most ceil(ln|X|/p) members (and a brute-force least cover
    is never larger than the greedy one).  Small sizes, exhaustive least cover.
C3  The reading of N27 (section 4 of the note): for n = 2^b, 1 <= b <= 64, 1 <= k <= 40,
    log2 ln |W| < k + 1 + log2 b, with |W| = C(n,2)^(2^k - 1); and the bound of Lemma 2.2,
    item 2 (exact ceiling form), against Theorem 27 of K-12.
C4  Theorem 6.5: E[e^{q/2}] = 1 + e^{-1/2} for Pr[q >= j] = e^{-j}; and the exact
    negative-binomial tail times C^(k-1) is at most 1/2 at s = s_k, for 1 <= k <= 60 and
    C in {2, 3, 4, 8, 16, 64} (tail computed with plain double-precision floats; the
    Markov bound used in the proof is also checked to dominate it).
C5  Threshold t: the probability that a uniform balanced t-colouring of [n] is injective
    on a fixed t-set equals t! (n/t)^t / n^(t falling), by enumeration for small (n, t);
    and t! (n/t)^t / n^(t falling) >= t!/t^t; log2(t^t/t!) <= t log2 e.
C6  N34 claim 3: the number of De Morgan formulas (no constants) of depth <= D on m
    variables is at most (6m)^(2^D)/3, by the recursion F(0)=2m, F(D)=2m+2F(D-1)^2
    (exact integers, m <= 6, D <= 4).
C7  Proposition 2.4: N - log2 log2(6N) - 1 > 2 log2 N + 2 for 16 <= N <= 10^4 (floats;
    beside the derivative argument of the note).
C8  Section 5.3: floor(log2 r) + 1 == ceil(log2(r + 1)) for 1 <= r <= 10^5 (exact
    integers); and Lemma 2.1' (weighted greedy) on random small weighted matrices: the
    greedy family covers within t' = least j >= 1 with |U|(1-p)^j < 1 (exact rationals).
C9  Section 8: log2(t^t/t!) >= t log2 e - log2 e - log2 t for 1 <= t <= 199 (floats).
C10 Section 2, the example with the minimum D^1: for q = 9, every non-zero y in F_2^q has
    exactly 2^(q-1) = 256 non-zero a with <a,y> = 1 (exhaustive, exact), so p = 256/511;
    and log2(511/256) + log2 ln 3 + 2 < 4 (floats).
Revised in the second run of K-14: C3b now tests both sides of the difference
(-1 <= diff <= 1); C7 to C9 added. Third run: the label "Lemma 29.1'" of C3 renamed
"Lemma 2.2 item 2" (the note's Lemma 2.1' is the weighted covering lemma); C8 allows
zero weights and picks only strings of positive weight.
"""
import itertools
import math
import random
from fractions import Fraction

ALL_OK = True


def report(name, ok, detail=""):
    global ALL_OK
    ALL_OK = ALL_OK and ok
    print(f"{name}: {'PASS' if ok else 'FAIL'} {detail}")


def ceil_log2_frac(a: Fraction) -> int:
    """Exact ceil(log2(a)) for a rational a > 0."""
    j = 0
    if a >= 1:
        while Fraction(2) ** j < a:
            j += 1
        return j
    while Fraction(2) ** (j - 1) >= a:
        j -= 1
    return j


def c1():
    ok = True
    count = 0
    for num in range(1, 3000):
        for den in (1, 2, 3, 7, 10, 64, 97):
            a = Fraction(num, den)
            if a < 1:
                continue
            ca = math.ceil(a)
            if ceil_log2_frac(Fraction(ca)) != ceil_log2_frac(a):
                ok = False
            count += 1
    report("C1", ok, f"({count} rationals a >= 1)")


def least_cover(rows, cols_sets):
    """Size of a least family of columns covering all rows (exhaustive)."""
    ncol = len(cols_sets)
    for size in range(1, ncol + 1):
        for comb in itertools.combinations(range(ncol), size):
            cov = set()
            for c in comb:
                cov |= cols_sets[c]
            if cov >= rows:
                return size
    return None


def c2():
    rng = random.Random(14)
    ok = True
    trials = 0
    for _ in range(400):
        nx = rng.randint(2, 9)
        nr = rng.randint(2, 10)
        p = Fraction(rng.randint(1, nr), nr)
        need = math.ceil(p * nr)  # each row has at least `need` good columns: density >= p
        good = []
        for _x in range(nx):
            k = rng.randint(need, nr)
            good.append(set(rng.sample(range(nr), k)))
        cols = [set(x for x in range(nx) if c in good[x]) for c in range(nr)]
        # greedy
        left = set(range(nx))
        g = 0
        while left:
            best = max(range(nr), key=lambda c: len(cols[c] & left))
            left -= cols[best]
            g += 1
        bound = math.ceil(math.log(nx) / float(p))
        lc = least_cover(set(range(nx)), cols)
        trials += 1
        if not (g <= bound and lc <= g):
            ok = False
            print("  counterexample", nx, nr, p, g, bound, lc)
    report("C2", ok, f"({trials} random matrices; greedy <= ceil(ln|X|/p), least <= greedy)")


def c3():
    ok = True
    worst_gap = None
    least_gap = None
    rows = []
    # b = 1: n = 2, C(2,2) = 1, |W| = 1, nothing to name; handled in the note.
    for b in range(2, 65):
        n = 2 ** b
        lnC = math.log(n * (n - 1) / 2)
        for k in range(1, 41):
            ln_W = (2 ** k - 1) * lnC
            lhs = math.log2(ln_W)
            rhs = k + 1 + math.log2(b)
            if not lhs < rhs:
                ok = False
            # Lemma 2.2, item 2, with p = 1/2: index ceil(log2(ln|W| / p))
            idx = math.ceil(math.log2(2 * ln_W))
            ours = k * b + 5 * k + idx
            k12 = k * b + 6 * k + math.ceil(math.log2(b)) + 1 if b > 1 else k * b + 6 * k + 1
            gap = ours - k12
            worst_gap = gap if worst_gap is None else max(worst_gap, gap)
            least_gap = gap if least_gap is None else min(least_gap, gap)
            if b in (2, 3, 8, 64) and k in (1, 2, 10, 40):
                rows.append((b, k, round(lhs, 4), round(rhs, 4), ours, k12, gap))
    report("C3a", ok, "(log2 ln|W| < k+1+log2 b for 2<=b<=64, k<=40)")
    print("  b  k  log2ln|W|  k+1+log2b  Lemma2.2(2)  Thm27(K-12)  diff")
    for r in rows:
        print("  ", *r)
    report("C3b", worst_gap is not None and worst_gap <= 1 and least_gap >= -1,
           f"(Lemma 2.2 item 2 via ln|W|/p minus Theorem 27 lies in [{least_gap}, {worst_gap}], "
           f"tested: -1 <= diff <= 1)")


def negbin_tail(k, s, q=math.exp(-1)):
    """Pr[sum of k iid geometric (Pr[g>=j]=q^j) >= s] = Pr[Bin(s+k-1, 1-q) <= k-1]."""
    nn = s + k - 1
    pr = 1 - q
    tot = 0.0
    for j in range(0, k):
        tot += math.comb(nn, j) * (pr ** j) * (q ** (nn - j))
    return tot


def s_k(k, C):
    return math.ceil(2 * ((k - 1) * math.log(C) + k * math.log(1 + math.exp(-0.5)) + math.log(2)))


def c4():
    # E e^{q/2}
    q = math.exp(-1)
    mgf = sum(math.exp(j / 2) * (q ** j) * (1 - q) for j in range(0, 400))
    report("C4a", abs(mgf - (1 + math.exp(-0.5))) < 1e-12, f"(E e^(q/2) = {mgf:.12f}, 1+e^-1/2 = {1+math.exp(-0.5):.12f})")
    ok = True
    worst = 0.0
    for k in range(1, 61):
        for C in (2, 3, 4, 8, 16, 64):
            s = s_k(k, C)
            tail = negbin_tail(k, s)
            cher = (1 + math.exp(-0.5)) ** k * math.exp(-s / 2)
            val = C ** (k - 1) * tail
            worst = max(worst, val)
            if not (val <= 0.5 and tail <= cher * (1 + 1e-9)):
                ok = False
                print("  fail", k, C, s, val, tail, cher)
    report("C4b", ok, f"(C^(k-1) * tail(s_k) <= 1/2; largest value {worst:.4f})")


def c5():
    ok = True
    cases = 0
    for n, t in ((4, 2), (6, 2), (6, 3), (8, 2), (8, 4), (9, 3)):
        r = n // t
        # all balanced t-colourings of [n]
        cols = []
        for perm in set(itertools.permutations([c for c in range(t) for _ in range(r)])):
            cols.append(perm)
        S = list(range(t))  # fixed t-set (by symmetry any)
        good = sum(1 for chi in cols if len(set(chi[i] for i in S)) == t)
        pr = Fraction(good, len(cols))
        falling = math.prod(range(n - t + 1, n + 1))
        formula = Fraction(math.factorial(t) * r ** t, falling)
        lower = Fraction(math.factorial(t), t ** t)
        cases += 1
        if not (pr == formula and pr >= lower):
            ok = False
            print("  fail", n, t, pr, formula, lower)
    for t in range(1, 200):
        if not math.log2(t ** t / math.factorial(t)) <= t * math.log2(math.e) + 1e-12:
            ok = False
    report("C5", ok, f"({cases} cases (n,t) enumerated; t <= 199 for the last inequality)")


def c6():
    ok = True
    for m in range(1, 7):
        F = 2 * m
        for D in range(0, 5):
            if D > 0:
                F = 2 * m + 2 * F * F
            if not 3 * F <= (6 * m) ** (2 ** D):
                ok = False
    report("C6", ok, "(F(D) <= (6m)^(2^D)/3 for m <= 6, D <= 4)")


def c7():
    ok = True
    for N in range(16, 10001):
        if not N - math.log2(math.log2(6 * N)) - 1 > 2 * math.log2(N) + 2:
            ok = False
    report("C7", ok, "(N - log log 6N - 1 > 2 log N + 2 for 16 <= N <= 10^4)")


def c8():
    ok = True
    for r in range(1, 100001):
        floor_log = r.bit_length() - 1
        # ceil(log2(r+1)): least j with 2^j >= r+1
        j = 0
        while (1 << j) < r + 1:
            j += 1
        if floor_log + 1 != j:
            ok = False
    rng = random.Random(303)
    trials = 0
    zero_weight_cases = 0
    for _ in range(300):
        nu = rng.randint(1, 9)
        nr = rng.randint(1, 8)
        # weights may be zero (n6 of the second audit); at least one is positive
        w = [Fraction(rng.randint(0, 5)) for _ in range(nr)]
        if sum(w) == 0:
            w[rng.randrange(nr)] = Fraction(1)
        tot = sum(w)
        mu = [x / tot for x in w]
        support = [c for c in range(nr) if mu[c] > 0]
        zero_weight_cases += 1 if len(support) < nr else 0
        Q = []
        for _u in range(nu):
            k = rng.randint(1, nr)
            q = set(rng.sample(range(nr), k))
            if not any(c in support for c in q):
                q.add(rng.choice(support))
            Q.append(q)
        p = min(sum(mu[c] for c in q) for q in Q)
        tprime = 1
        while nu * (1 - p) ** tprime >= 1:
            tprime += 1
        left = set(range(nu))
        picks = 0
        while left:
            def score(c):
                return len([u for u in left if c in Q[u]])
            best = max(support, key=score)  # Lemma 2.1': picks have positive weight
            if score(best) < p * len(left):
                ok = False
            left = {u for u in left if best not in Q[u]}
            picks += 1
        trials += 1
        if picks > tprime:
            ok = False
            print("  fail", nu, nr, p, picks, tprime)
    report("C8", ok, f"(identity for r <= 10^5; weighted greedy within t' on {trials} random cases, {zero_weight_cases} with zero weights)")


def c9():
    ok = True
    for t in range(1, 200):
        lhs = math.log2(t ** t / math.factorial(t))
        rhs = t * math.log2(math.e) - math.log2(math.e) - math.log2(t)
        if not lhs >= rhs - 1e-9:
            ok = False
    report("C9", ok, "(log2(t^t/t!) >= t log2 e - log2 e - log2 t for t <= 199)")


def c10():
    q = 9
    vecs = range(1, 2 ** q)
    ok = all(sum(1 for a in vecs if bin(a & y).count("1") % 2 == 1) == 2 ** (q - 1) for y in vecs)
    val = math.log2(511 / 256) + math.log2(math.log(3)) + 2
    ok = ok and val < 4
    report("C10", ok, f"(q = 9: 256 good coins for every y; D^1 bound + log ln 3 + 2 = {val:.4f} < 4)")


if __name__ == "__main__":
    c1()
    c2()
    c3()
    c4()
    c5()
    c6()
    c7()
    c8()
    c9()
    c10()
    print("ALL:", "PASS" if ALL_OK else "FAIL")
