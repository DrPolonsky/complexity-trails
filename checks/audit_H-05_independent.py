"""Audit of H-05 (auditor, 7 Dec 2026). Independent of checks/H-05_index_inequalities.py.

No sympy group code: groups are closed by breadth-first search as sets of tuples.

Part C (finite steps of Theorem U, small n, exhaustive over set partitions).
  For G <= Sym_n (n <= 6), enumerate ALL set partitions of [n], keep those that are
  alternating supporting partitions (Def 70: Sym(P) <= G for |P| < 5, Alt(P) <= G for
  |P| >= 5, all parts at once). Check
  (C0) there is a unique coarsest one, and every one refines it (Lemma 71, small n);
  (C1) S1: [Sym(Delta):H] <= [Sym_n:G], H = G^{(B)} restricted to Delta, B = [n] - Delta;
  (C2) Delta is G-invariant (Lemma 73) and binom(n,|Delta|)[Sym(Delta):H] <= [Sym_n:G];
  (C3) no A in Delta with |A| >= 5 has Alt(A) <= H (contrapositive of S3 + S4).
Part D (the diagonal example against the base case of Lemma 88, abstract reading).
  Alt_5 acting diagonally on two copies of [5] (d = 10): it is isomorphic to Alt_5,
  and no A with |A| >= 5 has Alt(A) <= G (as permutations of [10]).
Part E (inequalities, exact integer arithmetic where possible).
  (E1) binom(d,j) * j^j >= d^j, 1 <= j <= d <= 200 (exact).
  (E2) (d!/floor(d/2)!)^2 >= (2d/e)^d, 2 <= d <= 400, with e replaced by a rational
       lower bound (so the right side is over-estimated).
  (E3) Case 1b(ii) chain: for w = d - d' >= cn, c^2 n >= 2 e alpha, d <= n:
       log(d!/d'!) >= (cn/2) log(2 d alpha / e), on a grid of (c, n, d, d').
  (E4) The fact needed at L88-1b, counting part: for 2 <= r <= m/2,
       binom(m,r) >= binom(m,2); for a, b >= 2, ab = m, m >= 8, the number of block
       systems m!/((a!)^b b!) >= binom(m,2); and floor((m+1)/2)!/2 >= binom(m,2)
       from some m on (the Bochert bound, not verified here).
  (E5) Cor 90 repair: n! < (2^k C)^n forces C > n/(e 2^k): check (n/e)^n <= n!.
"""
import itertools
import math
import random
from fractions import Fraction


def compose(p, q):  # (p*q)(x) = p(q(x))
    return tuple(p[x] for x in q)


def closure(gens, n):
    idt = tuple(range(n))
    seen = {idt}
    frontier = [idt]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = compose(s, g)
                if h not in seen:
                    seen.add(h)
                    new.append(h)
        frontier = new
    return seen


def cyc(n, cycles):
    p = list(range(n))
    for c in cycles:
        for i, x in enumerate(c):
            p[x] = c[(i + 1) % len(c)]
    return tuple(p)


def full_on(G, n, P):
    P = sorted(P)
    if len(P) < 2:
        return True
    if len(P) < 5:
        gens = [cyc(n, [P[:2]])] + ([cyc(n, [P])] if len(P) > 2 else [])
    else:
        gens = [cyc(n, [[P[0], P[1], P[i]]]) for i in range(2, len(P))]
    return all(g in G for g in gens)


def set_partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def refines(p, q):  # every part of p inside a part of q
    return all(any(set(a) <= set(b) for b in q) for a in p)


def part_c():
    rng = random.Random(7122026)
    stats = dict(groups=0, c0=0, c1=0, c2=0, c3=0, nontriv=0)
    for n in range(3, 7):
        parts_all = list(set_partitions(list(range(n))))
        for trial in range(45):
            kind = trial % 5
            if kind == 0:
                gens = [tuple(rng.sample(range(n), n)) for _ in range(rng.randrange(1, 3))]
            elif kind == 1:
                pts = list(range(n)); rng.shuffle(pts)
                gens = []; i = 0
                while i < n:
                    s = rng.randrange(1, n - i + 1); B = pts[i:i + s]
                    if len(B) >= 3:
                        gens += [cyc(n, [[B[0], B[1], B[j]]]) for j in range(2, len(B))]
                    if len(B) >= 2 and rng.random() < 0.5:
                        gens.append(cyc(n, [B[:2]]))
                    i += s
            elif kind == 2:
                gens = [cyc(n, [list(range(n))])]
            elif kind == 3:
                k = rng.randrange(2, n + 1); S = rng.sample(range(n), k)
                gens = [cyc(n, [S[:2]])] if k == 2 else [cyc(n, [[S[0], S[1], S[j]]]) for j in range(2, k)]
                rest = [x for x in range(n) if x not in S]
                if len(rest) >= 2:
                    gens.append(cyc(n, [S[:2], rest[:2]]))
            else:
                gens = [tuple(rng.sample(range(n), n))]
                gens.append(cyc(n, [[0, 1]]))
            if not gens:
                gens = [tuple(range(n))]
            G = closure(gens, n)
            stats['groups'] += 1
            asps = [p for p in parts_all if all(full_on(G, n, P) for P in p)]
            coarsest = [p for p in asps if all(refines(q, p) for q in asps)]
            if len(coarsest) != 1:
                stats['c0'] += 1; print('C0 FAIL', n, gens); continue
            SP = coarsest[0]
            Delta = sorted(P[0] for P in SP if len(P) == 1)
            B = [x for x in range(n) if x not in Delta]
            K = [g for g in G if all(g[x] == x for x in B)]
            d = len(Delta)
            if d >= 2:
                stats['nontriv'] += 1
            idxG = Fraction(math.factorial(n), len(G))
            idxH = Fraction(math.factorial(d), len(K))
            if not idxH <= idxG:
                stats['c1'] += 1; print('C1 FAIL', n, gens)
            inv = all({g[x] for x in Delta} == set(Delta) for g in G)
            if not (inv and math.comb(n, d) * idxH <= idxG):
                stats['c2'] += 1; print('C2 FAIL', n, gens)
            Kset = set(K)
            for r in range(5, d + 1):
                for A in itertools.combinations(Delta, r):
                    if full_on(Kset, n, list(A)):
                        stats['c3'] += 1; print('C3 FAIL', n, gens, A)
    print("Part C:", stats)


def part_d():
    m, n = 5, 10
    a = list(range(5)); b = list(range(5, 10))
    gens = [cyc(n, [[a[0], a[1], a[2]], [b[0], b[1], b[2]]]),
            cyc(n, [a, b])]
    G = closure(gens, n)
    found = []
    for r in range(5, n + 1):
        for A in itertools.combinations(range(n), r):
            if full_on(G, n, list(A)):
                found.append(A)
    # simplicity proxy: order 60 and generated by elements acting on copy 1 as Alt_5
    proj = {tuple(g[x] for x in a) for g in G}
    print(f"Part D: |G| = {len(G)}, |G restricted to copy 1| = {len(proj)}, "
          f"sets A with |A|>=5 and Alt(A) <= G: {found}")


def part_e():
    e1 = all(math.comb(d, j) * j ** j >= d ** j for d in range(1, 201) for j in range(1, d + 1))
    print(f"(E1) binom(d,j) j^j >= d^j, 1<=j<=d<=200 (exact): {e1}")
    elo = Fraction(2718281828, 10 ** 9)  # e > elo, so (2d/elo)^d > (2d/e)^d
    e2 = all((Fraction(math.factorial(d), math.factorial(d // 2))) ** 2 >= (2 * d / elo) ** d
             for d in range(2, 401))
    print(f"(E2) (d!/floor(d/2)!)^2 >= (2d/e)^d, 2<=d<=400 (exact, e bounded below): {e2}")
    bad = 0; tested = 0
    for c in [0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0]:
        alpha = 1 / math.factorial(math.floor(1 / c))
        for n in [50, 100, 300, 1000, 3000]:
            if c * c * n < 2 * math.e * alpha:
                continue
            cn = c * n
            for d in sorted({int(math.ceil(cn)), (int(cn) + n) // 2, n}):
                for dp in range(0, d + 1, max(1, d // 37)):
                    if d - dp < cn:
                        continue
                    tested += 1
                    lhs = math.lgamma(d + 1) - math.lgamma(dp + 1)
                    rhs = (cn / 2) * math.log(2 * d * alpha / math.e)
                    if lhs < rhs - 1e-9:
                        bad += 1
    print(f"(E3) case 1b(ii) chain: {tested} grid points, failures {bad}")
    e4a = all(math.comb(m, r) >= math.comb(m, 2) for m in range(4, 301) for r in range(2, m // 2 + 1))
    e4b = []
    for m in range(4, 301):
        for a_ in range(2, m // 2 + 1):
            if m % a_:
                continue
            b_ = m // a_
            cnt = math.factorial(m) // (math.factorial(a_) ** b_ * math.factorial(b_))
            if cnt < math.comb(m, 2):
                e4b.append((m, a_, b_, cnt))
    first_bochert = next(m for m in range(5, 100)
                         if all(math.factorial((mm + 1) // 2) // 2 >= math.comb(mm, 2) for mm in range(m, 400)))
    print(f"(E4) binom(m,r) >= binom(m,2) for 2<=r<=m/2, 4<=m<=300: {e4a}")
    print(f"(E4) block systems with count < binom(m,2), 4<=m<=300: {e4b}")
    print(f"(E4) floor((m+1)/2)!/2 >= binom(m,2) for all m from {first_bochert} to 399")
    e5 = all(math.lgamma(n + 1) >= n * (math.log(n) - 1) for n in range(1, 10001))
    print(f"(E5) n! >= (n/e)^n for 1<=n<=10000: {e5}")


if __name__ == "__main__":
    part_c()
    part_d()
    part_e()
