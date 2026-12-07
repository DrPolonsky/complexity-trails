"""Audit of hand-in A-02 (auditor run, 7 Dec 2026).

Independent rebuild of the objects of Section 5 of
Pakusa, Schalthoefer, Selman, CSL 2016, doi 10.4230/LIPIcs.CSL.2016.19
(Defs 2, 3, 4, 6, 8, 9, 12), on real CFI graphs over small connected
base graphs with random total preorders. Tests Lemma 5, Lemma 7,
Lemma 10 (1)-(4), Lemma 13, the count of the index family of Def 3,
the bound |mu_M| <= |C_i|, distinctness of the mu_M, the
initial-segment reading of Def 3, and the invariance claim 4.2(4) of
the note notes/a/A-02-preorders.md.

Def 6 is tested in two readings:
  R1 (as printed): j = i + |cut_hat & N(v^X)| mod 2   (z does not occur)
  R2 (with z):     j = i + |z & cut_hat & N(v^X)| mod 2
Lemma 10(3) is tested in both tilde placements:
  P (printed):  nu_M = B_{E[M]}(mu~_M),  nu~_M = B_{E[M]}(mu_M)
  U (as used in the proof of Lemma 13): nu_M = B_{E[M]}(mu_M)

Representation: a leaf <z,i> is ('L', z, i) with z a frozenset of atoms
(e, b) = e^b; a pair <x1,x2> is ('P', x1, x2); a set is a frozenset.
Object counts are node counts of this representation (a proxy for |tc|,
which depends on the encoding of tuples).

Run: python3 -I checks/audit_A-02_pss_objects.py
"""
import itertools
import random
import sys

sys.setrecursionlimit(100000)


def connected(n, E):
    adj = {v: set() for v in range(n)}
    for (a, b) in E:
        adj[a].add(b)
        adj[b].add(a)
    seen = {0}
    st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen) == n


def random_graph(rng, n, maxdeg):
    while True:
        pairs = list(itertools.combinations(range(n), 2))
        rng.shuffle(pairs)
        deg = [0] * n
        E = []
        p = rng.uniform(0.3, 0.9)
        for (a, b) in pairs:
            if deg[a] < maxdeg and deg[b] < maxdeg and rng.random() < p:
                E.append((a, b))
                deg[a] += 1
                deg[b] += 1
        if connected(n, E):
            return sorted(E)


def random_preorder(rng, n, maxclass):
    verts = list(range(n))
    rng.shuffle(verts)
    classes = []
    i = 0
    while i < n:
        s = rng.randint(1, maxclass)
        classes.append(frozenset(verts[i:i + s]))
        i += s
    return classes


class Instance:
    def __init__(self, n, E, classes, readingB):
        self.n = n
        self.E = E  # list of edges, index = edge name
        self.classes = classes
        self.reading = readingB
        self.Ev = {v: [k for k, (a, b) in enumerate(E) if v in (a, b)] for v in range(n)}
        # Def 3
        fam = set()
        prefix = frozenset()
        for C in classes:
            for r in range(len(C) + 1):
                for A in itertools.combinations(sorted(C), r):
                    fam.add(prefix | frozenset(A))
            prefix = prefix | C
        self.fam = fam
        self.cls_of = {}
        for idx, C in enumerate(classes):
            for v in C:
                self.cls_of[v] = idx

    def N(self, v, X):
        return frozenset((e, 1 if e in X else 0) for e in self.Ev[v])

    def subsets(self, v):
        Ev = self.Ev[v]
        for r in range(len(Ev) + 1):
            for X in itertools.combinations(Ev, r):
                yield frozenset(X)

    def tau(self, v, T):
        t = 1 if v in T else 0
        a = frozenset(('L', self.N(v, X), 0) for X in self.subsets(v) if len(X) % 2 == t)
        b = frozenset(('L', self.N(v, X), 0) for X in self.subsets(v) if len(X) % 2 != t)
        return a, b  # tau_v^T, tau~_v^T

    def cut(self, N, v):
        return [k for k in self.Ev[v] if (set(self.E[k]) - {v}) <= N]

    def EM(self, M):
        return [k for k, (a, b) in enumerate(self.E) if a in M and b in M]


def B_vX(x, cutatoms, NvX, reading):
    t = x if isinstance(x, frozenset) else None
    if t is not None:
        return frozenset(B_vX(y, cutatoms, NvX, reading) for y in x)
    if x[0] == 'L':
        z, i = x[1], x[2]
        if reading == 'R1':
            j = (i + len(cutatoms & NvX)) % 2
        else:
            j = (i + len(z & cutatoms & NvX)) % 2
        return ('L', z - cutatoms, j)
    return ('P', B_vX(x[1], cutatoms, NvX, reading), B_vX(x[2], cutatoms, NvX, reading))


def B_e(x, e):
    if isinstance(x, frozenset):
        return frozenset(B_e(y, e) for y in x)
    if x[0] == 'L':
        z, i = x[1], x[2]
        j = 1 if (e, 1) in z else 0
        return ('L', z - {(e, 0), (e, 1)}, (i + j) % 2)
    return ('P', B_e(x[1], e), B_e(x[2], e))


def B_F(x, F):
    for e in F:
        x = B_e(x, e)
    return x


def rho(x, F):
    if isinstance(x, frozenset):
        return frozenset(rho(y, F) for y in x)
    if x[0] == 'L':
        z = frozenset((e, b ^ 1) if e in F else (e, b) for (e, b) in x[1])
        return ('L', z, x[2])
    return ('P', rho(x[1], F), rho(x[2], F))


def p(x):
    if isinstance(x, frozenset):
        r = 1
        for y in x:
            r *= p(y)
        return r
    if x[0] == 'L':
        return x[2]
    return (p(x[1]) + p(x[2])) % 2


def nodes(x, seen):
    key = x
    if key in seen:
        return
    seen.add(key)
    if isinstance(x, frozenset):
        for y in x:
            nodes(y, seen)
    elif x[0] == 'P':
        nodes(x[1], seen)
        nodes(x[2], seen)


def build_mu(I, T):
    tau = {v: I.tau(v, T) for v in range(I.n)}
    mu = {}
    for M in sorted((M for M in I.fam if M), key=len):
        if len(M) == 1:
            (v,) = tuple(M)
            mu[M] = tau[v]
            continue
        a, b = set(), set()
        for w in M:
            Nn = M - {w}
            if Nn in I.fam and Nn:
                m, mt = mu[Nn]
                t, tt = tau[w]
                a.add(frozenset({('P', m, t), ('P', mt, tt)}))
                b.add(frozenset({('P', m, tt), ('P', mt, t)}))
        mu[M] = (frozenset(a), frozenset(b))
    return mu, tau


def build_nu(I, T, stats):
    tau = {v: I.tau(v, T) for v in range(I.n)}
    nu = {}
    for M in sorted((M for M in I.fam if M), key=len):
        if len(M) == 1:
            (v,) = tuple(M)
            nu[M] = tau[v]
            continue
        a, b = set(), set()
        for w in M:
            Nn = M - {w}
            if Nn in I.fam and Nn:
                m, mt = nu[Nn]
                t, tt = tau[w]
                pr = frozenset({('P', m, t), ('P', mt, tt)})
                prt = frozenset({('P', m, tt), ('P', mt, t)})
                cutE = I.cut(Nn, w)
                cutatoms = frozenset((e, b2) for e in cutE for b2 in (0, 1))
                # Lemma 10(2): rho_e fixes nu_{N,w} for e in the cut
                for e in cutE:
                    stats['L10.2 tests'] += 1
                    if rho(pr, {e}) != pr or rho(prt, {e}) != prt:
                        stats['L10.2 FAIL'] += 1
                # Lemma 7: B_{w^X,N} independent of X
                imgs = set()
                imgst = set()
                for X in I.subsets(w):
                    NvX = I.N(w, X)
                    imgs.add(B_vX(pr, cutatoms, NvX, I.reading))
                    imgst.add(B_vX(prt, cutatoms, NvX, I.reading))
                stats['L7 tests'] += 1
                if len(imgs) != 1 or len(imgst) != 1:
                    stats['L7 FAIL'] += 1
                a.add(next(iter(imgs)))
                b.add(next(iter(imgst)))
        nu[M] = (frozenset(a), frozenset(b))
    return nu, tau


def parity(S, M):
    return len(S & M) % 2


def run_instance(I, Ts, stats, rng, full):
    mus = {}
    nus = {}
    for T in Ts:
        mus[T] = build_mu(I, T)[0]
        nus[T] = build_nu(I, T, stats)[0]
    V = frozenset(range(I.n))
    nonempty = [M for M in I.fam if M]
    # Lemma 5 and Lemma 10(4)
    for S in Ts:
        for T in Ts:
            for M in nonempty:
                eq = parity(S, M) == parity(T, M)
                for name, obj in (('L5', mus), ('L10.4', nus)):
                    stats[name + ' tests'] += 1
                    x, xt = obj[T][M]
                    y, yt = obj[S][M]
                    ok = ((x == y) == eq and (xt == yt) == eq and
                          (x == yt) == (not eq) and (xt == y) == (not eq))
                    if not ok:
                        stats[name + ' FAIL'] += 1
    # Lemma 10(3), both placements; Lemma 13
    for T in Ts:
        for M in nonempty:
            if len(M) == 1:
                continue
            EM = I.EM(M)
            m, mt = mus[T][M]
            v, vt = nus[T][M]
            Bm, Bmt = B_F(m, EM), B_F(mt, EM)
            stats['L10.3 tests'] += 1
            if not (v == Bmt and vt == Bm):
                stats['L10.3 printed (nu=B(mu~)) FAIL'] += 1
            if not (v == Bm and vt == Bmt):
                stats['L10.3 used (nu=B(mu)) FAIL'] += 1
        stats['L13 tests'] += 1
        if p(nus[T][V][0]) != len(T) % 2:
            stats['L13 FAIL'] += 1
    # invariance claim 4.2(4) of the note: rho_F(nu^T_M) = nu^T_M iff parity on M kept
    for T in Ts[:4]:
        for _ in range(6):
            F = frozenset(e for e in range(len(I.E)) if rng.random() < 0.5)
            S = set(T)
            for e in F:
                S ^= set(I.E[e])
            for M in nonempty:
                if len(M) == 1:
                    continue
                v, vt = nus[T][M]
                stats['4.2(4) tests'] += 1
                img = rho(v, F)
                if parity(frozenset(S), M) == parity(T, M):
                    if img != v:
                        stats['4.2(4) FAIL'] += 1
                else:
                    if img != vt:
                        stats['4.2(4) FAIL (odd case)'] += 1
    if not full:
        return
    # counts
    T0 = Ts[0]
    cnt = len(I.fam)
    formula = sum(2 ** len(C) - 1 for C in I.classes)
    stats['count tests'] += 1
    if cnt != formula + 1:
        stats['count: |Def3 family| != 1+sum(2^|C_i|-1)'] += 1
    if len(nonempty) != formula:
        stats['count: |nonempty members| != sum(2^|C_i|-1)'] += 1
    if cnt == formula:
        stats['count: |Def3 family| == sum (note formula literal)'] += 1
    # initial segments of linear extensions
    exts = set()
    if I.n <= 7:
        for perm_parts in itertools.product(*[list(itertools.permutations(sorted(C))) for C in I.classes]):
            order = [x for part in perm_parts for x in part]
            for k in range(I.n + 1):
                exts.add(frozenset(order[:k]))
        stats['init-seg tests'] += 1
        if exts != I.fam:
            stats['init-seg FAIL'] += 1
    # |mu_M| <= |C_i| for M in M_i (every i with M in M_i), |M|>1
    prefix = frozenset()
    for idx, C in enumerate(I.classes):
        for M in nonempty:
            if prefix <= M <= prefix | C and len(M) > 1:
                stats['size tests'] += 1
                if len(mus[T0][M][0]) > len(C):
                    stats['size: |mu_M| > |C_i| for some i with M in M_i'] += 1
                    if M == prefix:
                        stats['  of which M is the full prefix C_1..C_(i-1)'] += 1
                # the bound with the top class actually used: |mu_M| <= |M & C_top|
                top = M - prefix if M != prefix else None
                if top is not None:
                    stats['size tests (top class)'] += 1
                    if len(mus[T0][M][0]) != len(top):
                        stats['size: |mu_M| != |M & C_i| (M not a full prefix)'] += 1
        prefix = prefix | C
    # every M in M_i with |M|>1 : |mu_M| <= max |C_j| over j with M in M_j
    # distinctness of mu_M over M, and membership in tc(mu_V)
    seen = set()
    nodes(mus[T0][V][0], seen)
    vals = [mus[T0][M][0] for M in nonempty]
    stats['distinct tests'] += 1
    if len(set(vals)) != len(vals):
        stats['distinct FAIL'] += 1
    if not all(x in seen for x in vals):
        stats['tc(mu_V) misses some mu_M'] += 1
    # sizes
    s_mu = set()
    nodes(mus[T0][V][0], s_mu)
    s_nu = set()
    nodes(nus[T0][V][0], s_nu)
    stats['max nodes mu_V'] = max(stats.get('max nodes mu_V', 0), len(s_mu))
    stats['max nodes nu_V'] = max(stats.get('max nodes nu_V', 0), len(s_nu))
    if len(s_nu) > len(s_mu):
        stats['nodes(nu_V) > nodes(mu_V)'] += 1


def main():
    from collections import defaultdict
    print('audit_A-02_pss_objects: rebuild of PSS CSL 2016, Section 5')
    for reading in ('R2', 'R1'):
        rng = random.Random(20261207)
        stats = defaultdict(int)
        for k in ('L5 FAIL', 'L7 FAIL', 'L10.2 FAIL', 'L10.4 FAIL', 'L13 FAIL',
                  'L10.3 printed (nu=B(mu~)) FAIL', 'L10.3 used (nu=B(mu)) FAIL',
                  '4.2(4) FAIL', '4.2(4) FAIL (odd case)',
                  'count: |Def3 family| != 1+sum(2^|C_i|-1)',
                  'count: |nonempty members| != sum(2^|C_i|-1)',
                  'count: |Def3 family| == sum (note formula literal)',
                  'init-seg FAIL', 'distinct FAIL', 'tc(mu_V) misses some mu_M',
                  'nodes(nu_V) > nodes(mu_V)',
                  'size: |mu_M| != |M & C_i| (M not a full prefix)'):
            stats[k] = 0
        ninst = 0
        examples = []
        for trial in range(60):
            n = rng.randint(3, 6)
            E = random_graph(rng, n, 3)
            classes = random_preorder(rng, n, 3)
            I = Instance(n, E, classes, reading)
            allT = [frozenset(c) for r in range(n + 1) for c in itertools.combinations(range(n), r)]
            if len(allT) > 16:
                Ts = [frozenset()] + rng.sample(allT[1:], 15)
            else:
                Ts = allT
            before = dict(stats)
            run_instance(I, Ts, stats, rng, full=True)
            ninst += 1
            if len(examples) < 2 and any(k.endswith('FAIL') and stats[k] > before.get(k, 0) for k in stats):
                examples.append((n, E, [sorted(C) for C in classes]))
        print()
        print('Def 6 reading', reading, '; instances', ninst)
        for k in sorted(stats):
            print('  %-55s %d' % (k, stats[k]))
        for ex in examples:
            print('  example with a failure: n=%d E=%s classes=%s' % ex)
    # a minimal explicit case for Lemma 10(3): path a-b, one class {a,b}
    print()
    print('Minimal case: base graph = one edge {0,1}; preorder: one class {0,1}.')
    for reading in ('R2', 'R1'):
        I = Instance(2, [(0, 1)], [frozenset({0, 1})], reading)
        from collections import defaultdict
        st = defaultdict(int)
        T = frozenset()
        mu = build_mu(I, T)[0]
        nu = build_nu(I, T, st)[0]
        M = frozenset({0, 1})
        m, mt = mu[M]
        v, vt = nu[M]
        Bm, Bmt = B_F(m, [0]), B_F(mt, [0])
        print('  reading %s: nu_M == B_E(mu_M): %s; nu_M == B_E(mu~_M): %s; p(nu_V^empty) = %d (Lemma 13 wants 0)'
              % (reading, v == Bm, v == Bmt, p(v)))
    # count example from the note
    print()
    I = Instance(4, [(0, 1), (1, 2), (2, 3)], [frozenset({0, 1}), frozenset({2, 3})], 'R2')
    print('Def 3 family for classes {0,1} < {2,3}:', sorted(sorted(M) for M in I.fam))
    print('  |family| =', len(I.fam), '; sum(2^|C_i|-1) =', sum(2 ** len(C) - 1 for C in I.classes),
          '; empty set in family:', frozenset() in I.fam)


if __name__ == '__main__':
    main()
