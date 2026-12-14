#!/usr/bin/env python3
"""Third audit of K-13: checks of the reworded statements and changed proofs.

(a) Lemma 1.1 as reworded: random formulas with constant leaves, random restrictions.
    The simplification of the proof is implemented; checked: F' computes F|rho; F' is a
    constant leaf or has no constant leaf; IF F' is not a constant leaf, its leaves are a
    sub-multiset of the leaves of F on unfixed variables (with their literals); depth and
    monotonicity. Also counts the cases where F' is a constant leaf, where the OLD clause
    ("the leaves of F' are some of the leaves of F on unfixed variables") fails.
(b) Lemma 1.3 (ii), the identity T^{j+k}(x) = T^j(y(x)) with y_v = T^k(x^[v]) on the
    consecutive blocks of n^k bits: exhaustive for n^{j+k} <= 16, random inputs otherwise.
(c) Part 3b thresholds: least k with 2(n-1)^k <= n^k, n = 2^b, b = 1..14, by exact
    binary search on big integers (the predicate is monotone in k).
(d) Proposition 5.2 (i) for random non-constant f on 4 variables and random A, B.
Pure Python, exact arithmetic, fixed seed.
"""
import random
import sys
from collections import Counter
from fractions import Fraction

random.seed(20261214)
OK = True


def check(c, msg):
    global OK
    if not c:
        OK = False
        print("FAIL:", msg)


# ---------- (a) Lemma 1.1
def rand_formula(nv, size, allow_const=True, monotone=False):
    if size == 1:
        r = random.random()
        if allow_const and r < 0.15:
            return ('c', random.randint(0, 1))
        v = random.randrange(nv)
        neg = 0 if monotone else random.randint(0, 1)
        return ('l', v, neg)
    s = random.randint(1, size - 1)
    return (random.choice(['and', 'or']), rand_formula(nv, s, allow_const, monotone),
            rand_formula(nv, size - s, allow_const, monotone))


def ev(F, x):
    t = F[0]
    if t == 'c':
        return F[1]
    if t == 'l':
        return ((x >> F[1]) & 1) ^ F[2]
    a, b = ev(F[1], x), ev(F[2], x)
    return a & b if t == 'and' else a | b


def simplify(F, rho):
    t = F[0]
    if t == 'c':
        return F
    if t == 'l':
        if F[1] in rho:
            return ('c', rho[F[1]] ^ F[2])
        return F
    G, H = simplify(F[1], rho), simplify(F[2], rho)
    gc, hc = G[0] == 'c', H[0] == 'c'
    if not gc and not hc:
        return (t, G, H)
    if gc and hc:
        return ('c', (G[1] & H[1]) if t == 'and' else (G[1] | H[1]))
    c, other = (G, H) if gc else (H, G)
    if t == 'and':
        return other if c[1] == 1 else ('c', 0)
    return ('c', 1) if c[1] == 1 else other


def leaves(F):
    if F[0] in ('c', 'l'):
        return [F]
    return leaves(F[1]) + leaves(F[2])


def depth(F):
    return 0 if F[0] in ('c', 'l') else 1 + max(depth(F[1]), depth(F[2]))


def has_const(F):
    return any(l[0] == 'c' for l in leaves(F))


def is_monotone(F):
    return all(l[0] == 'c' or l[2] == 0 for l in leaves(F))


def part_a():
    nv = 5
    const_out = 0
    old_clause_fails = 0
    trials = 20000
    for _ in range(trials):
        mono = random.random() < 0.3
        F = rand_formula(nv, random.randint(1, 12), allow_const=True, monotone=mono)
        rho = {v: random.randint(0, 1) for v in range(nv) if random.random() < 0.4}
        Fp = simplify(F, rho)
        # computes the restriction
        for x in range(1 << nv):
            y = x
            for v, c in rho.items():
                y = (y & ~(1 << v)) | (c << v)
            if ev(Fp, x) != ev(F, y):
                check(False, "restriction value")
                break
        check(Fp[0] == 'c' or not has_const(Fp), "constant leaf left inside")
        check(depth(Fp) <= depth(F), "depth")
        if mono:
            check(is_monotone(Fp), "monotone")
        unfixed = Counter(l for l in leaves(F) if l[0] == 'l' and l[1] not in rho)
        if Fp[0] == 'c':
            const_out += 1
            if not (Counter(leaves(Fp)) <= unfixed):
                old_clause_fails += 1
        else:
            check(Counter(leaves(Fp)) <= unfixed, "new clause on leaves")
    print(f"(a) Lemma 1.1: {trials} random formulas and restrictions; F' a constant leaf in {const_out}; "
          f"old clause fails in {old_clause_fails} of these; new clause holds in every non-constant case")
    check(old_clause_fails > 0, "expected the old clause to fail somewhere")


# ---------- (b) Lemma 1.3 (ii) identity
def Tk(bits, n, k):
    vals = list(bits)
    for _ in range(k):
        vals = [1 if sum(vals[i:i + n]) >= 2 else 0 for i in range(0, len(vals), n)]
    return vals[0]


def part_b():
    cases = 0
    for n, j, k in [(2, 0, 3), (2, 1, 2), (2, 2, 1), (2, 3, 1), (2, 1, 3), (3, 1, 1), (3, 0, 2),
                    (3, 2, 0), (4, 1, 1), (2, 2, 2), (3, 1, 2), (3, 2, 1), (5, 1, 1), (4, 1, 2)]:
        N = n ** (j + k)
        w = n ** k
        if N <= 16:
            xs = range(1 << N)
        else:
            xs = [random.getrandbits(N) for _ in range(20000)]
        for x in xs:
            bits = [(x >> i) & 1 for i in range(N)]
            y = [Tk(bits[v * w:(v + 1) * w], n, k) for v in range(n ** j)]
            check(Tk(bits, n, j + k) == Tk(y, n, j), f"identity n={n} j={j} k={k}")
            cases += 1
    print(f"(b) Lemma 1.3 (ii) identity: {cases} inputs over 14 triples (n,j,k): all agree")


# ---------- (c) thresholds
def part_c():
    got = []
    for b in range(1, 15):
        n = 2 ** b
        pred = lambda k: 2 * (n - 1) ** k <= n ** k  # monotone: once true, stays true
        lo, hi = 1, 1
        while not pred(hi):
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if pred(mid):
                hi = mid
            else:
                lo = mid + 1
        got.append(lo)
    print("(c) thresholds b=1..14:", got)
    check(got[1:] == [3, 6, 11, 22, 45, 89, 178, 355, 710, 1420, 2839, 5678, 11357], "thresholds")
    check(got[0] == 1, "b=1")


# ---------- (d) Prop 5.2 (i)
def part_d():
    nv = 4
    cnt = 0
    for _ in range(3000):
        tt = random.getrandbits(1 << nv)
        if tt == 0 or tt == (1 << (1 << nv)) - 1:
            continue
        f = [(tt >> x) & 1 for x in range(1 << nv)]
        Z = [x for x in range(1 << nv) if f[x] == 0]
        O = [x for x in range(1 << nv) if f[x] == 1]
        s0 = max(sum(1 for i in range(nv) if f[z ^ (1 << i)] == 1) for z in Z)
        s1 = max(sum(1 for i in range(nv) if f[o ^ (1 << i)] == 0) for o in O)
        A = [z for z in Z if random.random() < 0.6] or [Z[0]]
        B = [o for o in O if random.random() < 0.6] or [O[0]]
        E = sum(1 for a in A for b in B if bin(a ^ b).count('1') == 1)
        check(Fraction(E * E, len(A) * len(B)) <= s0 * s1, "Prop 5.2 (i)")
        cnt += 1
    print(f"(d) Proposition 5.2 (i): {cnt} random non-constant f on 4 variables with random A, B: phi <= s0 s1 in all")


part_a()
part_b()
part_c()
part_d()
print("ALL OK" if OK else "SOME CHECK FAILED")
sys.exit(0 if OK else 1)
