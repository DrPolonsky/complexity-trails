"""T-03 audit: independent check of the proof of Prop. 4.10 of arXiv 2002.09451v1.

Written from the definitions of v1 as read on the page images (pp. 29-32):
- Def. 4.3: a 3-multipede is a structure with signature {<, E, H}; the domain is
  Sg + Ft; < is a linear order on Sg; E is the graph of seg: Ft -> Sg, two feet per
  segment; H is totally symmetric, holds only of triples of distinct elements; a
  tuple of H is a hyperedge (entries in Sg) or a positive triple (entries in Ft);
  seg of a positive triple is a hyperedge; over each hyperedge exactly four of the
  eight foot triples are positive, pairwise at even Hamming distance.
- Def. 4.8: M2 is obtained from M1 by transposing the feet of s if domains and
  relations coincide except that a positive triple t of M1 is positive in M2 iff
  s is not among seg(t[1]), seg(t[2]), seg(t[3]).
- Construction before Obs. 4.11: f: M1 -> M2 a bijection preserving <; A'[i,j]=1
  iff the i-th hyperedge contains the j-th segment; b'[i]=0 iff f preserves the
  positive triples of M1 at the i-th hyperedge.
- p. 32: Ax=b contains, for each equation x_{i1}+x_{i2}+x_{i3}=b'_i of A'x=b' and
  all a1,a2,a3, the equation x^{a1}_{i1}+x^{a2}_{i2}+x^{a3}_{i3}=b'_i+a1+a2+a3.

It does not import or read checks/T-02_feet_interpretation_check.py.
Run: python3 -I checks/T-03_v1_prop410_check.py [--mutate]
"""
import itertools
import random
import sys

SEED = 3031207
MUTATE = "--mutate" in sys.argv


def solve_gf2(rows, nvars):
    """rows: list of (set_of_var_indices, rhs). Returns (solvable, kernel_dim)."""
    piv = {}  # pivot var -> (mask, rhs)
    ok = True
    for vs, r in rows:
        mask = 0
        for v in vs:
            mask ^= 1 << v
        while mask:
            p = mask.bit_length() - 1
            if p in piv:
                pm, pr = piv[p]
                mask ^= pm
                r ^= pr
            else:
                piv[p] = (mask, r)
                break
        else:
            if r:
                ok = False
    return ok, nvars - len(piv)


def is_odd(n, edges):
    rows = [(set(e), 0) for e in edges]
    _, kdim = solve_gf2(rows, n)
    # oddness of the hypergraph: ker of the incidence map (segments -> hyperedges) is 0
    return kdim == 0


def meager_unordered(n, edges, l):
    """Gurevich-Shelah / v8 reading: no nonempty X, |X|<=2l, with |X| <= 2[X]."""
    es = [frozenset(e) for e in edges]
    for size in range(1, min(2 * l, n) + 1):
        for X in itertools.combinations(range(n), size):
            Xs = set(X)
            w = sum(1 for e in es if e <= Xs)
            if size <= 2 * w:
                return False
    return True


def meager_v1_literal(n, edges, l):
    """v1 Def. 4.4 literally: |X| > 2*|H cap X^3|, H totally symmetric (6 tuples per edge)."""
    es = [frozenset(e) for e in edges]
    for size in range(1, min(2 * l, n) + 1):
        for X in itertools.combinations(range(n), size):
            Xs = set(X)
            w = 6 * sum(1 for e in es if e <= Xs)
            if not size > 2 * w:
                return False
    return True


def build_multipede(n, edges, cls):
    """Elements: ('s',i) segments, ('f',i,b) feet. cls[e] in {0,1}: the positive
    triples over hyperedge e are those whose bits sum to cls[e] mod 2."""
    Sg = [('s', i) for i in range(n)]
    Ft = [('f', i, b) for i in range(n) for b in (0, 1)]
    less = {(('s', i), ('s', j)) for i in range(n) for j in range(n) if i < j}
    E = {(('f', i, b), ('s', i)) for i in range(n) for b in (0, 1)}
    H = set()
    for e in edges:
        for perm in itertools.permutations(e):
            H.add(tuple(('s', i) for i in perm))
        for bits in itertools.product((0, 1), repeat=3):
            if sum(bits) % 2 == cls[frozenset(e)]:
                t = tuple(('f', e[k], bits[k]) for k in range(3))
                for perm in itertools.permutations(range(3)):
                    H.add(tuple(t[p] for p in perm))
    return {'U': Sg + Ft, 'Sg': Sg, 'Ft': Ft, '<': less, 'E': E, 'H': H}


def seg(x):
    return ('s', x[1])


def check_3multipede(M, edges):
    """Def. 4.3, clause by clause."""
    Sg, Ft, H = set(M['Sg']), set(M['Ft']), M['H']
    if Sg & Ft:
        return False
    for t in H:
        if len(set(t)) != 3:
            return False
        for p in itertools.permutations(range(3)):
            if tuple(t[q] for q in p) not in H:
                return False
        if all(x in Sg for x in t):
            continue
        if not all(x in Ft for x in t):
            return False
        if tuple(seg(x) for x in t) not in H:
            return False
    for e in edges:
        feet = [[('f', i, 0), ('f', i, 1)] for i in e]
        pos = [bits for bits in itertools.product((0, 1), repeat=3)
               if tuple(feet[k][bits[k]] for k in range(3)) in H]
        if len(pos) != 4:
            return False
        for a, b in itertools.combinations(pos, 2):
            if sum(x != y for x, y in zip(a, b)) % 2:
                return False
    return True


def transpose(M1, edges, g, cls):
    """M2 by Def. 4.8. Over hyperedges through g, M2 must have four positive
    triples (Def. 4.3) and none of M1's, so it has the other parity class."""
    cls2 = {}
    for e in edges:
        fe = frozenset(e)
        cls2[fe] = cls[fe] ^ (1 if g in e else 0)
    if MUTATE:
        # deliberately wrong M2: also flip one hyperedge not through g
        for e in edges:
            if g not in e:
                cls2[frozenset(e)] ^= 1
                break
    return build_multipede(len(M1['Sg']), edges, cls2)


def satisfies_def48(M1, M2, g):
    if set(M1['U']) != set(M2['U']) or M1['<'] != M2['<'] or M1['E'] != M2['E']:
        return False
    Sg = set(M1['Sg'])
    hyp1 = {t for t in M1['H'] if t[0] in Sg}
    hyp2 = {t for t in M2['H'] if t[0] in Sg}
    if hyp1 != hyp2:
        return False
    for t in M1['H']:
        if t[0] in Sg:
            continue
        through = ('s', g) in {seg(x) for x in t}
        if (t in M2['H']) == through:
            return False
    return True


def is_iso(phi, M1, M2):
    if sorted(phi[x] for x in M1['U']) != sorted(M2['U']):
        return False
    for R in ('<', 'E'):
        if {(phi[a], phi[b]) for a, b in M1[R]} != M2[R]:
            return False
    if {tuple(phi[x] for x in t) for t in M1['H']} != M2['H']:
        return False
    return True


def swap_map(M, X):
    """f_X with f = id: swap the two feet of every segment in X."""
    phi = {x: x for x in M['U']}
    for i in X:
        phi[('f', i, 0)] = ('f', i, 1)
        phi[('f', i, 1)] = ('f', i, 0)
    return phi


def system_Ab(M1, M2, f, n):
    """A'x=b' over ordered hyperedge tuples of M1 (rows), segments (columns)."""
    Sg = set(M1['Sg'])
    rows = []
    for t in sorted(x for x in M1['H'] if x[0] in Sg):
        idx = [x[1] for x in t]
        pos1 = [p for p in M1['H'] if p[0] not in Sg
                and tuple(seg(x) for x in p) == t]
        preserved = all(tuple(f[x] for x in p) in M2['H'] for p in pos1)
        rows.append((idx, 0 if preserved else 1))
    return rows


def double(rows):
    """Atserias-Dawar doubling as on v1 p. 32; variable (i,a) -> 2i+a."""
    out = []
    for idx, r in rows:
        for a in itertools.product((0, 1), repeat=len(idx)):
            out.append(([2 * idx[k] + a[k] for k in range(len(idx))],
                        r ^ (sum(a) % 2)))
    return out


def random_odd(rng, n, m):
    while True:
        es = set()
        while len(es) < m:
            es.add(tuple(sorted(rng.sample(range(n), 3))))
        es = sorted(es)
        if is_odd(n, es):
            return es


def main():
    rng = random.Random(SEED)
    cases = []
    z9 = sorted({tuple(sorted((x % 9, (x + 2) % 9, (x + 5) % 9))) for x in range(9)})
    cases.append(('Z9 Ex.4.7', 9, z9))
    for _ in range(30):
        n = rng.randint(4, 8)
        m = rng.randint(n, min(2 * n + 2, n * (n - 1) * (n - 2) // 6))
        cases.append(('random', n, random_odd(rng, n, m)))
    fails = {k: 0 for k in ('def43', 'def48', 'sigma_iso', 'id_not_iso',
                            'iso_count', 'obs411', 'bprime_eq_Aeg',
                            'Aprime_solvable', 'A_doubled_solvable',
                            'A0_trivial_kernel', 'any_f_solvable')}
    pairs = 0
    lines = []
    z9_unord = meager_unordered(9, z9, 2)
    z9_lit = meager_v1_literal(9, z9, 2)
    lines.append('Z9 example: odd=%s, 2-meager (unordered count)=%s, '
                 '2-meager (v1 Def 4.4 literal, ordered count)=%s'
                 % (is_odd(9, z9), z9_unord, z9_lit))
    for name, n, edges in cases:
        cls = {frozenset(e): rng.randint(0, 1) for e in edges}
        M1 = build_multipede(n, edges, cls)
        if not check_3multipede(M1, edges):
            fails['def43'] += 1
        for g in range(n):
            pairs += 1
            M2 = transpose(M1, edges, g, cls)
            if not check_3multipede(M2, edges):
                fails['def43'] += 1
            if not satisfies_def48(M1, M2, g):
                fails['def48'] += 1
            sigma = swap_map(M1, [g])
            if not is_iso(sigma, M1, M2):
                fails['sigma_iso'] += 1
            ident = swap_map(M1, [])
            if is_iso(ident, M1, M2):
                fails['id_not_iso'] += 1
            # all segment-fixing isomorphisms M1 -> M2 (2^n maps f_X)
            isos = [X for r in range(n + 1) for X in itertools.combinations(range(n), r)
                    if is_iso(swap_map(M1, X), M1, M2)]
            if isos != [(g,)]:
                fails['iso_count'] += 1
            rows = system_Ab(M1, M2, ident, n)
            # Observation 4.11 for every X
            for r in range(n + 1):
                for X in itertools.combinations(range(n), r):
                    tX = set(X)
                    sol = all((sum(1 for i in idx if i in tX) % 2) == b for idx, b in rows)
                    if sol != is_iso(swap_map(M1, X), M1, M2):
                        fails['obs411'] += 1
            # b' = A' e_g
            if any(b != (1 if g in idx else 0) for idx, b in rows):
                fails['bprime_eq_Aeg'] += 1
            ok, _ = solve_gf2([(set(i), b) for i, b in rows], n)
            if not ok:
                fails['Aprime_solvable'] += 1
            D = double(rows)
            ok2, _ = solve_gf2([(set(i), b) for i, b in D], 2 * n)
            if not ok2:
                fails['A_doubled_solvable'] += 1
            D0 = double([(i, 0) for i, _ in rows])
            _, k0 = solve_gf2([(set(i), b) for i, b in D0], 2 * n)
            if k0 != 0:
                fails['A0_trivial_kernel'] += 1
            # any bijection f preserving <, E (f = f_Y for random Y): still solvable
            Y = [i for i in range(n) if rng.random() < 0.5]
            rowsY = system_Ab(M1, M2, swap_map(M1, Y), n)
            okY, _ = solve_gf2([(set(i), b) for i, b in rowsY], n)
            if not okY:
                fails['any_f_solvable'] += 1
    lines.append('mutation: %s' % MUTATE)
    lines.append('hypergraphs: %d (1 Z9 + %d random odd, 4..8 segments); pairs (M1, g): %d'
                 % (len(cases), len(cases) - 1, pairs))
    for k, v in fails.items():
        lines.append('%-20s failures: %d' % (k, v))
    lines.append('total failures: %d' % sum(fails.values()))
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
