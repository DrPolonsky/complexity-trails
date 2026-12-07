"""Second audit of A-02 (notes/a/A-02-preorders.md), 7 Dec 2026.

Independent code, written from the source texts:
  Pakusa, Schalthoefer, Selman, ACM TOCL 19(2) 2018, doi 10.1145/3154456
  (Defs 5.2, 5.3, 5.4, 5.6, 5.8, 5.9, Lemma 5.10 and its proof; Defs 6.2, 6.4),
  which repeat Defs 2, 3, 4, 6, 8, 9 and Lemma 10 of the CSL 2016 version.

Checks
  C1  family size |M| = 1 + sum(2^c_i - 1); nonempty m = sum(2^c_i - 1)
  C2  decompositions D = sum c_i 2^(c_i - 1) - c_1
  C3  distinct objects above the tau level = 2(m - c_1) + 6D  (pair = one node)
  C4  |mu_M| = |M cap C_t(M)| for |M| > 1;  |mu_{v}| = 2^(deg v - 1)
  C5  M in family  <=>  M initial segment of a linear extension (enumerated)
  C6  mu_M pairwise distinct over nonempty M; all in tc(mu_V)
  C7  |V| = 2: both preorders {0}<{1} and {0,1}, all T
  C8  Thm 6.1 objects (Def 6.2): |mu_M| = 2^(|M|-1) for |M| >= 2
  C9  journal proof of Lemma 5.10(3): B_{v^X,N}(nu_(N,v)) = B_{(N,{v})}(nu_(N,v))
      for all X, in reading R1 (Def 5.6 as printed) and R2 (z inside the count)
  C10 Lemma 5.10(3): nu_M = B_E[M](mu_M) (untilded) vs B_E[M](mu~_M) (printed)
  C11 invariance (note 4.2): for phi = rho_F o lift(pi), pi a preorder-preserving
      automorphism of the base graph: phi(nu^T_M) = nu^S_{pi(M)};
      if pi(M) = M: phi(nu^T_M) = nu^T_M iff |S cap M| = |T cap M| mod 2;
      the two-element set {nu_M, nu~_M} is fixed setwise whenever pi(M) = M
  C12 bounds under c_i <= log2|V|: m <= |V|^2, D <= |V|^2 log2|V| (all compositions)
  C13 |G^T| over Q_n equals 2^n (n + 2^(n-1)), built for n = 2..5

Representation: atom e^b = ('E', u, w, b) with u < w; a check pair <z,i> = ('C', z, i)
with z a frozenset of atoms; a pair <x1,x2> = ('P', x1, x2); a set = frozenset.
Run: python3 -I checks/audit2_A-02_check.py
"""
import itertools
import math
import random
import sys
from collections import Counter

sys.setrecursionlimit(100000)
STATS = Counter()
EXAMPLES = []


def note(key, bad):
    STATS[key + ' tests'] += 1
    if bad:
        STATS[key + ' FAIL'] += 1


# ---------- base graphs and preorders ----------

def is_connected(n, E):
    adj = {v: set() for v in range(n)}
    for u, w in E:
        adj[u].add(w)
        adj[w].add(u)
    seen, st = {0}, [0]
    while st:
        x = st.pop()
        for y in adj[x] - seen:
            seen.add(y)
            st.append(y)
    return len(seen) == n


def rand_graph(rng, n, maxdeg):
    while True:
        E = []
        deg = [0] * n
        for u, w in itertools.combinations(range(n), 2):
            if deg[u] < maxdeg and deg[w] < maxdeg and rng.random() < 0.55:
                E.append((u, w))
                deg[u] += 1
                deg[w] += 1
        if E and is_connected(n, E):
            return E


def rand_classes(rng, n, cap):
    vs = list(range(n))
    rng.shuffle(vs)
    out, k = [], 0
    while k < n:
        s = rng.randint(1, min(cap, n - k))
        out.append(tuple(sorted(vs[k:k + s])))
        k += s
    return out


def family(classes):
    fam, pre = set(), frozenset()
    for c in classes:
        for r in range(len(c) + 1):
            for S in itertools.combinations(c, r):
                fam.add(pre | frozenset(S))
        pre = pre | frozenset(c)
    return fam


# ---------- CFI objects ----------

class CFI:
    def __init__(self, n, E):
        self.n, self.E = n, [tuple(sorted(e)) for e in E]
        self.Ev = {v: [e for e in self.E if v in e] for v in range(n)}

    def nbhd(self, v, X):
        return frozenset(('E', e[0], e[1], int(e in X)) for e in self.Ev[v])

    def taus(self, T):
        tau, taut = {}, {}
        for v in range(self.n):
            a, b = set(), set()
            for r in range(len(self.Ev[v]) + 1):
                for X in itertools.combinations(self.Ev[v], r):
                    leaf = ('C', self.nbhd(v, set(X)), 0)
                    (a if r % 2 == int(v in T) else b).add(leaf)
            tau[v], taut[v] = frozenset(a), frozenset(b)
        return tau, taut

    def gt_size(self, T):
        return sum(2 ** (len(self.Ev[v]) - 1) for v in range(self.n)) + 2 * len(self.E)


def mu_objects(fam, tau, taut):
    """Def 5.4. Returns mu, mut (dicts over nonempty M), number of decompositions,
    and the set of objects created above the tau level."""
    mu, mut, D, created = {}, {}, 0, set()
    for M in sorted((M for M in fam if M), key=lambda s: (len(s), sorted(s))):
        if len(M) == 1:
            (v,) = M
            mu[M], mut[M] = tau[v], taut[v]
            continue
        a, b = set(), set()
        for w in sorted(M):
            N = M - {w}
            if N in fam:
                D += 1
                p = [('P', mu[N], tau[w]), ('P', mut[N], taut[w]),
                     ('P', mu[N], taut[w]), ('P', mut[N], tau[w])]
                s1, s2 = frozenset(p[:2]), frozenset(p[2:])
                created.update(p)
                created.update([s1, s2])
                a.add(s1)
                b.add(s2)
        mu[M], mut[M] = frozenset(a), frozenset(b)
        created.update([mu[M], mut[M]])
    return mu, mut, D, created


def tc(x, acc=None):
    if acc is None:
        acc = set()
    if isinstance(x, frozenset):
        for y in x:
            if y not in acc:
                acc.add(y)
                tc(y, acc)
    elif isinstance(x, tuple) and x[0] == 'P':
        for y in x[1:]:
            if y not in acc:
                acc.add(y)
                tc(y, acc)
    return acc


# ---------- labelling maps ----------

def map_obj(x, leaf_fn, memo):
    if x in memo:
        return memo[x]
    if isinstance(x, frozenset):
        r = frozenset(map_obj(y, leaf_fn, memo) for y in x)
    elif x[0] == 'C':
        r = leaf_fn(x[1], x[2])
    elif x[0] == 'P':
        r = ('P', map_obj(x[1], leaf_fn, memo), map_obj(x[2], leaf_fn, memo))
    else:
        raise ValueError(x)
    memo[x] = r
    return r


def cut_atoms(cfi, N, v):
    cut = [e for e in cfi.Ev[v] if (e[0] if e[1] == v else e[1]) in N]
    return cut, frozenset(('E', e[0], e[1], b) for e in cut for b in (0, 1))


def B_vX(cfi, v, X, N, reading, x):
    """Def 5.6. reading 'R1': as printed; 'R2': z inside the count."""
    cut, cuth = cut_atoms(cfi, N, v)
    nb = cfi.nbhd(v, X)

    def leaf(z, i):
        if reading == 'R1':
            j = (i + len(cuth & nb)) % 2
        else:
            j = (i + len(z & cuth & nb)) % 2
        return ('C', z - cuth, j)
    return map_obj(x, leaf, {})


def B_F(F, x):
    """Def 5.9, composed over the edge set F."""
    Fh = frozenset(('E', e[0], e[1], b) for e in F for b in (0, 1))
    ones = frozenset(('E', e[0], e[1], 1) for e in F)

    def leaf(z, i):
        return ('C', z - Fh, (i + len(z & ones)) % 2)
    return map_obj(x, leaf, {})


def nu_objects(cfi, fam, tau, taut, reading, stats_key=None):
    """Def 5.8, with B_{v,N} computed for all X (Lemma 5.7 checked)."""
    nu, nut = {}, {}
    for M in sorted((M for M in fam if M), key=lambda s: (len(s), sorted(s))):
        if len(M) == 1:
            (v,) = M
            nu[M], nut[M] = tau[v], taut[v]
            continue
        a, b = set(), set()
        for v in sorted(M):
            N = M - {v}
            if N not in fam:
                continue
            x = frozenset([('P', nu[N], tau[v]), ('P', nut[N], taut[v])])
            xt = frozenset([('P', nu[N], taut[v]), ('P', nut[N], tau[v])])
            cut, _ = cut_atoms(cfi, N, v)
            ra, rb = set(), set()
            for r in range(len(cfi.Ev[v]) + 1):
                for X in itertools.combinations(cfi.Ev[v], r):
                    ra.add(B_vX(cfi, v, set(X), N, reading, x))
                    rb.add(B_vX(cfi, v, set(X), N, reading, xt))
            if stats_key:
                note(stats_key + ' L5.7 (one value over X)', len(ra) != 1 or len(rb) != 1)
                if cut:
                    bc = B_F(cut, x)
                    note(stats_key + ' C9 B_{v^X,N}(nu_(N,v)) = B_(N,{v})(nu_(N,v)) all X',
                         ra != {bc})
            a.add(sorted(ra, key=repr)[0])
            b.add(sorted(rb, key=repr)[0])
        nu[M], nut[M] = frozenset(a), frozenset(b)
    return nu, nut


# ---------- automorphisms ----------

def base_auts(n, E, classes):
    Es = set(tuple(sorted(e)) for e in E)
    cls = {v: i for i, c in enumerate(classes) for v in c}
    out = []
    for p in itertools.permutations(range(n)):
        if any(cls[p[v]] != cls[v] for v in range(n)):
            continue
        if all(tuple(sorted((p[u], p[w]))) in Es for (u, w) in Es):
            out.append(p)
    return out


def apply_phi(p, F, x, memo):
    """phi = rho_F o lift(p) on objects."""
    if x in memo:
        return memo[x]
    if isinstance(x, frozenset):
        r = frozenset(apply_phi(p, F, y, memo) for y in x)
    elif x[0] == 'E':
        u, w = sorted((p[x[1]], p[x[2]]))
        r = ('E', u, w, x[3] ^ int((u, w) in F))
    elif x[0] == 'C':
        r = ('C', apply_phi(p, F, x[1], memo), x[2])
    elif x[0] == 'P':
        r = ('P', apply_phi(p, F, x[1], memo), apply_phi(p, F, x[2], memo))
    else:
        raise ValueError(x)
    memo[x] = r
    return r


# ---------- main checks ----------

def check_counts(rng, inst, nlo, nhi, maxdeg, cap):
    for _ in range(inst):
        n = rng.randint(nlo, nhi)
        E = rand_graph(rng, n, maxdeg)
        classes = rand_classes(rng, n, cap)
        cfi = CFI(n, E)
        T = frozenset(v for v in range(n) if rng.random() < 0.5)
        tau, taut = cfi.taus(T)
        fam = family(classes)
        cs = [len(c) for c in classes]
        m = sum(2 ** c - 1 for c in cs)
        Dform = sum(c * 2 ** (c - 1) for c in cs) - cs[0]
        mu, mut, D, created = mu_objects(fam, tau, taut)
        note('C1 family size', len(fam) != 1 + m)
        note('C1 nonempty members', len([M for M in fam if M]) != m)
        note('C2 decompositions', D != Dform)
        # created objects above the tau level: exclude tau's and anything in their tc
        base = set()
        for v in range(n):
            base.add(tau[v])
            base.add(taut[v])
            tc(tau[v], base)
            tc(taut[v], base)
        newobj = created - base
        note('C3 objects 2(m-c1)+6D', len(newobj) != 2 * (m - cs[0]) + 6 * Dform)
        # every created object lies in tc(mu_V) or tc(mu~_V) or is one of them
        V = frozenset(range(n))
        reach = tc(mu[V]) | tc(mut[V]) | {mu[V], mut[V]}
        note('C3 created objects all reachable from mu_V, mu~_V', not newobj <= reach)
        deg = {v: len(cfi.Ev[v]) for v in range(n)}
        cls_of = {v: i for i, c in enumerate(classes) for v in c}
        for M in mu:
            if len(M) == 1:
                (v,) = M
                note('C4 singleton |mu_v| = 2^(deg-1)', len(mu[M]) != 2 ** (deg[v] - 1))
            else:
                t = max(cls_of[v] for v in M)
                note('C4 |mu_M| = |M cap C_t| (|M|>1)', len(mu[M]) != len(M & set(classes[t])))
                full = M == frozenset(v for c in classes[:t + 1] for v in c)
                if full:
                    note('C4 ... of which full prefixes', len(mu[M]) != len(classes[t]))
        # C5: initial segments of linear extensions
        segs = set()
        for perm in itertools.product(*[list(itertools.permutations(c)) for c in classes]):
            order = [v for blk in perm for v in blk]
            for k in range(n + 1):
                segs.add(frozenset(order[:k]))
        note('C5 family = initial segments of linear extensions', segs != fam)
        # C6 distinctness and reachability of all mu_M
        vals = [mu[M] for M in mu]
        note('C6 mu_M pairwise distinct', len(set(vals)) != len(vals))
        tcV = tc(mu[V]) | {mu[V]}
        note('C6 all mu_M in tc(mu_V)', any(mu[M] not in tcV for M in mu))
        # C8 Theorem 6.1 objects (Def 6.2), flat sets
        for M in [frozenset(s) for r in range(2, n + 1) for s in itertools.combinations(range(n), r)]:
            choice_sets = set()
            for bits in itertools.product((0, 1), repeat=len(M)):
                if sum(bits) % 2 == 0:
                    choice_sets.add(frozenset((taut[v] if b else tau[v]) for v, b in zip(sorted(M), bits)))
            note('C8 Def 6.2 |mu_M| = 2^(|M|-1)', len(choice_sets) != 2 ** (len(M) - 1))


def check_two_vertices():
    cfi = CFI(2, [(0, 1)])
    for classes in ([(0,), (1,)], [(0, 1)]):
        for T in (frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1})):
            tau, taut = cfi.taus(T)
            fam = family(classes)
            mu, mut, D, created = mu_objects(fam, tau, taut)
            M = frozenset({0, 1})
            cls_of = {v: i for i, c in enumerate(classes) for v in c}
            t = max(cls_of[v] for v in M)
            formula = len(M & set(classes[t]))
            vals = [mu[X] for X in mu]
            line = ('C7 |V|=2 classes=%s T=%s: |mu_{0,1}|=%d formula=%d; mu_M distinct=%s; '
                    'tau_0==tau_1:%s tau_0==taut_1:%s'
                    % (classes, sorted(T), len(mu[M]), formula, len(set(vals)) == len(vals),
                       tau[0] == tau[1], tau[0] == taut[1]))
            EXAMPLES.append(line)
    # C8 on |V| = 2 (Theorem 6.1 allows it: max degree 1 >= 2/k for k >= 2)
    for T in (frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1})):
        tau, taut = cfi.taus(T)
        even = set()
        for bits in itertools.product((0, 1), repeat=2):
            if sum(bits) % 2 == 0:
                even.add(frozenset((taut[v] if b else tau[v]) for v, b in zip((0, 1), bits)))
        EXAMPLES.append('C8 |V|=2 T=%s: |mu_V| (Def 6.2) = %d, formula 2^(|M|-1) = 2'
                        % (sorted(T), len(even)))


def check_labelled(rng, inst):
    for _ in range(inst):
        n = rng.randint(3, 5)
        E = rand_graph(rng, n, 3)
        classes = rand_classes(rng, n, 2)
        cfi = CFI(n, E)
        fam = family(classes)
        for T in [frozenset(s) for r in range(n + 1) for s in itertools.combinations(range(n), r)][:12]:
            tau, taut = cfi.taus(T)
            mu, mut, _, _ = mu_objects(fam, tau, taut)
            for reading in ('R1', 'R2'):
                nu, nut = nu_objects(cfi, fam, tau, taut, reading, stats_key='C9 ' + reading)
                for M in nu:
                    if len(M) < 2:
                        continue
                    EM = [e for e in cfi.E if e[0] in M and e[1] in M]
                    note('C10 %s nu_M = B_E[M](mu_M) (untilded)' % reading, nu[M] != B_F(EM, mu[M]))
                    note('C10 %s nu_M = B_E[M](mu~_M) (as printed)' % reading, nu[M] != B_F(EM, mut[M]))


def symmetric_instances():
    """Small base graphs with nontrivial preorder-preserving automorphisms."""
    C4 = [(0, 1), (1, 2), (2, 3), (0, 3)]
    C5 = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]
    K4 = list(itertools.combinations(range(4), 2))
    K23 = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]
    P4 = [(0, 1), (1, 2), (2, 3)]
    return [
        (4, C4, [(0, 2), (1, 3)]),
        (4, C4, [(0, 1, 2, 3)]),
        (5, C5, [(0,), (1, 4), (2, 3)]),
        (4, K4, [(0, 1), (2, 3)]),
        (5, K23, [(0, 1), (2, 3, 4)]),
        (5, K23, [(2, 3, 4), (0, 1)]),
        (4, P4, [(0, 3), (1, 2)]),
        (4, P4, [(1, 2), (0, 3)]),
    ]


def check_invariance(rng):
    for n, E, classes in symmetric_instances():
        cfi = CFI(n, E)
        fam = family(classes)
        auts = base_auts(n, E, classes)
        STATS['C11 preorder-preserving base automorphisms (sum over instances)'] += len(auts)
        Es = cfi.E
        Fs = [frozenset(F) for r in range(len(Es) + 1) for F in itertools.combinations(Es, r)]
        rng.shuffle(Fs)
        Fs = Fs[:6]
        nus = {}
        for T in [frozenset(s) for r in range(n + 1) for s in itertools.combinations(range(n), r)]:
            tau, taut = cfi.taus(T)
            nus[T] = nu_objects(cfi, fam, tau, taut, 'R2')
        for T in nus:
            nu, nut = nus[T]
            for p in auts:
                for F in Fs:
                    odd = {v for v in range(n) if len([e for e in cfi.Ev[v] if e in F]) % 2}
                    S = frozenset(p[v] for v in T) ^ frozenset(odd)
                    memo = {}
                    for M in nu:
                        pM = frozenset(p[v] for v in M)
                        img = apply_phi(p, F, nu[M], memo)
                        note('C11 phi(nu^T_M) = nu^S_pi(M)', img != nus[S][0][pM])
                        if pM == M:
                            fixed = img == nu[M]
                            par = len(S & M) % 2 == len(T & M) % 2
                            note('C11 pi(M)=M: phi fixes nu^T_M iff parity', fixed != par)
                            if p != tuple(range(n)):
                                note('C11 ... with pi != id', fixed != par)
                            pair = frozenset([nu[M], nut[M]])
                            imgpair = frozenset([img, apply_phi(p, F, nut[M], memo)])
                            note('C11 pi(M)=M: entry {nu_M, nu~_M} fixed setwise', imgpair != pair)
                            if not par:
                                STATS['C11 cases pi(M)=M where nu^T_M moves but the entry is fixed'] += int(imgpair == pair)


def check_bounds():
    worst_m, worst_D = 0.0, 0.0
    for n in range(2, 65):
        L = int(math.floor(math.log2(n)))
        best_m = best_D = 0
        # m and D depend only on the multiset of parts and on c_1; maximise over multisets
        seen = set()

        def parts(k, mx):
            if k == 0:
                yield []
                return
            for s in range(min(mx, k), 0, -1):
                for rest in parts(k - s, s):
                    yield [s] + rest
        for P in parts(n, L):
            key = tuple(P)
            if key in seen:
                continue
            seen.add(key)
            m = sum(2 ** c - 1 for c in P)
            D = sum(c * 2 ** (c - 1) for c in P) - min(P)
            best_m, best_D = max(best_m, m), max(best_D, D)
        note('C12 m <= |V|^2', best_m > n * n)
        note('C12 D <= |V|^2 log2|V|', best_D > n * n * math.log2(n))
        worst_m = max(worst_m, best_m / (n * n))
        worst_D = max(worst_D, best_D / (n * n))
    EXAMPLES.append('C12 max over n<=64 of m/|V|^2 = %.3f ; of D/|V|^2 = %.3f' % (worst_m, worst_D))


def check_hypercube():
    for d in range(2, 6):
        n = 2 ** d
        E = [(u, u ^ (1 << i)) for u in range(n) for i in range(d) if u < u ^ (1 << i)]
        cfi = CFI(n, E)
        note('C13 |G^T| = 2^n(n+2^(n-1)) on Q_n', cfi.gt_size(frozenset()) != n * (d + 2 ** (d - 1)))


def main():
    rng = random.Random(7120612)
    check_counts(rng, 120, 3, 8, 4, 4)
    check_counts(rng, 40, 4, 8, 5, 2)   # classes of size <= 2 <= log2|V| for |V| >= 4
    check_two_vertices()
    check_labelled(rng, 25)
    check_invariance(rng)
    check_bounds()
    check_hypercube()
    for k in sorted(STATS):
        print('%-78s %d' % (k, STATS[k]))
    for line in EXAMPLES:
        print(line)


if __name__ == '__main__':
    main()
