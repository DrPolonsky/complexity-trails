"""Audit T-01: independent checks of three arguments in notes/t/T-01-statement-sheet.md.

Written by the T-01 auditor from the definitions in Gurevich and Shelah,
"On finite rigid structures" (arXiv math/9411236; JSL 61 (1996) 549-562),
Defs 4.1-4.3, and from STATE.md E2 steps 1-3. It does not reuse code of the hand-in
(the hand-in has none).

Checks
  A. [sheet 4, "arXiv statement holds trivially"] For random 2-multipedes M and every
     segment x: the map sigma that swaps the two feet of x is an isomorphism from M onto
     the multipede N of the arXiv text (positive and negative slaves of every segment
     hyperedge containing x exchanged), and it fixes every segment.
  B. [sheet 6, "arXiv Claim 4.1 fails"] For a safe map alpha whose domain holds a
     segment without its feet, count the regular partial isomorphisms M -> N on the
     closure that extend alpha. Case B1: domain {x}. Case B2: domain {x,y,z} plus the
     feet of y and z, with {x,y,z} a segment hyperedge.
  C. [sheet 8, change 3] On odd hypergraphs, the feet-system Sigma(M) of a standard-form
     multipede has exactly one solution, z_(s,0)=1, z_(s,1)=0; Sigma(M)+[z_f=1] is
     solvable iff f=(s,0).
"""
import itertools
import random
import sys


def all_hyperedges(n, m, rng):
    triples = list(itertools.combinations(range(n), 3))
    return [frozenset(t) for t in rng.sample(triples, m)]


def build_multipede(n, H, sign):
    """Segments 0..n-1 as ('s',i); feet ('f',i,b). Positive slaves of h: bit sum == sign[h]."""
    E = {(('f', i, b), ('s', i)) for i in range(n) for b in (0, 1)}
    T = set(frozenset(('s', i) for i in h) for h in H)
    for h in H:
        hs = sorted(h)
        for bits in itertools.product((0, 1), repeat=3):
            if sum(bits) % 2 == sign[h]:
                T.add(frozenset(('f', hs[j], bits[j]) for j in range(3)))
    return E, T


def flip_segment(n, H, sign, x):
    """arXiv construction of N: exchange positive and negative slaves of every h containing x."""
    s2 = dict(sign)
    for h in H:
        if x in h:
            s2[h] = 1 - s2[h]
    return s2


def apply_map(f, E, T):
    return ({(f[a], f[b]) for (a, b) in E}, {frozenset(f[u] for u in t) for t in T})


def check_A(rng, trials=200):
    bad = 0
    for _ in range(trials):
        n = rng.randint(3, 8)
        m = rng.randint(1, min(10, n * (n - 1) * (n - 2) // 6))
        H = all_hyperedges(n, m, rng)
        sign = {h: rng.randint(0, 1) for h in H}
        EM, TM = build_multipede(n, H, sign)
        for x in range(n):
            EN, TN = build_multipede(n, H, flip_segment(n, H, sign, x))
            univ = [('s', i) for i in range(n)] + [('f', i, b) for i in range(n) for b in (0, 1)]
            sigma = {u: u for u in univ}
            sigma[('f', x, 0)] = ('f', x, 1)
            sigma[('f', x, 1)] = ('f', x, 0)
            if apply_map(sigma, EM, TM) != (EN, TN):
                bad += 1
    return bad


def closure_segments(H, X):
    X = set(X)
    changed = True
    while changed:
        changed = False
        for h in H:
            inside = [v for v in h if v in X]
            if len(inside) == 2:
                X |= set(h)
                changed = True
    return X


def is_partial_iso(f, EM, TM, EN, TN):
    dom = set(f)
    if len(set(f.values())) != len(dom):
        return False
    for (a, b) in itertools.product(dom, repeat=2):
        if ((a, b) in EM) != ((f[a], f[b]) in EN):
            return False
    for t in itertools.combinations(dom, 3):
        if (frozenset(t) in TM) != (frozenset(f[u] for u in t) in TN):
            return False
    return True


def regular_extensions(alpha, segs_closure, EM, TM, EN, TN):
    """All regular partial isomorphisms on the closure (segments fixed) that extend alpha."""
    free = [s for s in segs_closure if ('f', s, 0) not in alpha]
    out = []
    for choice in itertools.product((0, 1), repeat=len(free)):
        f = dict(alpha)
        for s in segs_closure:
            f[('s', s)] = ('s', s)
        for s, c in zip(free, choice):
            f[('f', s, 0)] = ('f', s, c)
            f[('f', s, 1)] = ('f', s, 1 - c)
        if is_partial_iso(f, EM, TM, EN, TN):
            out.append(f)
    return out


def check_B():
    # Segment hypergraph: one hyperedge {0,1,2}, plus an isolated segment 3.
    n = 4
    H = [frozenset({0, 1, 2})]
    sign = {H[0]: 0}
    EM, TM = build_multipede(n, H, sign)
    EN, TN = build_multipede(n, H, flip_segment(n, H, sign, 0))  # N: feet of segment 0 permuted
    res = {}
    # B1: domain {segment 3} only.
    alpha = {('s', 3): ('s', 3)}
    cl = closure_segments(H, {3})
    res['B1_domain_{x}_closure'] = sorted(cl)
    res['B1_number_of_regular_extensions'] = len(regular_extensions(alpha, cl, EM, TM, EN, TN))
    # B2: domain {0,1,2} and feet of 1 and 2 (identity on them); segment 0 without its feet.
    alpha = {('s', i): ('s', i) for i in (0, 1, 2)}
    for i in (1, 2):
        for b in (0, 1):
            alpha[('f', i, b)] = ('f', i, b)
    assert is_partial_iso(alpha, EM, TM, EN, TN)
    cl = closure_segments(H, {0, 1, 2})
    res['B2_closure'] = sorted(cl)
    res['B2_number_of_regular_extensions'] = len(regular_extensions(alpha, cl, EM, TM, EN, TN))
    return res


def gf2_solutions(rows, nvars):
    """rows: list of (set_of_vars, rhs). Return list of all solutions (brute force, small)."""
    sols = []
    for bits in itertools.product((0, 1), repeat=nvars):
        if all(sum(bits[v] for v in S) % 2 == r for S, r in rows):
            sols.append(bits)
    return sols


def is_odd(n, H):
    for r in range(1, n + 1):
        for X in itertools.combinations(range(n), r):
            Xs = set(X)
            if not any(len(h & Xs) % 2 == 1 for h in H):
                return False
    return True


def check_C(rng, want=5):
    found, bad = 0, 0
    tries = 0
    while found < want and tries < 20000:
        tries += 1
        n = rng.randint(4, 7)
        m = min(rng.randint(n, n + 4), n * (n - 1) * (n - 2) // 6)
        H = all_hyperedges(n, m, rng)
        if not is_odd(n, H):
            continue
        found += 1
        var = {(i, b): 2 * i + b for i in range(n) for b in (0, 1)}
        rows = [({var[(i, 0)], var[(i, 1)]}, 1) for i in range(n)]
        for h in H:
            hs = sorted(h)
            for bits in itertools.product((0, 1), repeat=3):
                if sum(bits) % 2 == 0:  # standard form: positive iff bit sum 0
                    rows.append(({var[(hs[j], bits[j])] for j in range(3)}, 1))
        sols = gf2_solutions(rows, 2 * n)
        expected = tuple(1 if b == 0 else 0 for i in range(n) for b in (0, 1))
        if sols != [expected]:
            bad += 1
        for (i, b), v in var.items():
            s2 = gf2_solutions(rows + [({v}, 1)], 2 * n)
            if (len(s2) == 1) != (b == 0):
                bad += 1
    return found, bad


def check_D():
    """Literal reading of 'k-meager 2-multipede' on the whole hypergraph (U,T): the six
    feet under one segment hyperedge carry four foot hyperedges, so they form a dense
    set of size 6 <= 2*3. Return (size, weight) of that set."""
    n = 3
    H = [frozenset({0, 1, 2})]
    _, T = build_multipede(n, H, {H[0]: 0})
    X = {('f', i, b) for i in range(n) for b in (0, 1)}
    weight = sum(1 for t in T if t <= X)
    return len(X), weight


if __name__ == '__main__':
    rng = random.Random(20261207)
    size, weight = check_D()
    print('D. feet of one segment hyperedge: size', size, 'weight', weight,
          '; dense (size <= 2*weight):', size <= 2 * weight, '; size <= 2*3:', size <= 6)
    a = check_A(rng)
    print('A. sigma(M) != N in', a, 'cases (expected 0)')
    b = check_B()
    for k, v in b.items():
        print('B.', k, '=', v)
    found, bad = check_C(rng)
    print('C. odd hypergraphs tested:', found, '; failures:', bad, '(expected 0)')
    sys.exit(0 if a == 0 and bad == 0 else 1)
