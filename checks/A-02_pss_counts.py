"""A-02 (second run): counts for Pakusa, Schalthoefer, Selman, CSL 2016, Section 5.

Checks, on CFI graphs over small connected base graphs with random total preorders:
  (a) |Def 3 family| = 1 + sum_i (2^c_i - 1)          (empty set included)
  (b) number of decompositions (N, w) used by Def 4 = sum_i c_i 2^(c_i - 1) - c_1
  (c) number of distinct new objects created by Def 4 (sets mu_M, mu~_M for |M| > 1,
      sets mu_{N,w}, mu~_{N,w}, and the four pairs per decomposition; a pair is one node)
      = 2 (m - c_1) + 6 D, where m = number of nonempty members and D as in (b)
  (d) entry size: for |M| > 1, |mu_M| = |M cap C_t|, t the last class meeting M
      (full prefixes included); for M = {v}, |mu_M| = 2^(deg v - 1)
  (e) the exception |V| = 2: with one edge, tau_0 = tau_1 can hold.
Only Defs 2, 3, 4 are used; tau_v is built from real neighbourhoods in the full CFI graph.
Hash-consing: every object is interned to an integer id, so equal objects get equal ids.
Run: python3 -I checks/A-02_pss_counts.py
"""
import itertools
import random

TAB = {}


def intern(kind, payload):
    key = (kind, payload)
    if key not in TAB:
        TAB[key] = len(TAB)
    return TAB[key]


def build(n, E, classes, T):
    TAB.clear()
    Ev = {v: [e for e in E if v in e] for v in range(n)}
    tau, taut = {}, {}
    for v in range(n):
        a, b = [], []
        for r in range(len(Ev[v]) + 1):
            for X in itertools.combinations(Ev[v], r):
                nb = intern('N', frozenset((e, int(e in X)) for e in Ev[v]))
                el = intern('pair', (nb, intern('bit', 0)))
                (a if (len(X) % 2) == int(v in T) else b).append(el)
        tau[v], taut[v] = intern('set', frozenset(a)), intern('set', frozenset(b))
    before = len(TAB)
    fam = set()
    pre = frozenset()
    for c in classes:
        for r in range(len(c) + 1):
            for S in itertools.combinations(c, r):
                fam.add(pre | frozenset(S))
        pre = pre | frozenset(c)
    mu, mut, decs = {}, {}, 0
    for M in sorted((M for M in fam if M), key=len):
        if len(M) == 1:
            (v,) = M
            mu[M], mut[M] = tau[v], taut[v]
            continue
        a, b = [], []
        for w in M:
            N = M - {w}
            if N in fam and N:
                decs += 1
                p1 = intern('pair', (mu[N], tau[w]))
                p2 = intern('pair', (mut[N], taut[w]))
                p3 = intern('pair', (mu[N], taut[w]))
                p4 = intern('pair', (mut[N], tau[w]))
                a.append(intern('set', frozenset((p1, p2))))
                b.append(intern('set', frozenset((p3, p4))))
        mu[M], mut[M] = intern('set', frozenset(a)), intern('set', frozenset(b))
    created = len(TAB) - before
    sizes = {}
    for M in mu:
        payload = [k for k, i in TAB.items() if i == mu[M]][0][1]
        sizes[M] = len(payload)
    return fam, decs, created, sizes, tau, taut


def random_connected(n, rng):
    while True:
        E = [e for e in itertools.combinations(range(n), 2) if rng.random() < 0.5]
        adj = {v: set() for v in range(n)}
        for (x, y) in E:
            adj[x].add(y)
            adj[y].add(x)
        seen, stack = {0}, [0]
        while stack:
            x = stack.pop()
            for y in adj[x] - seen:
                seen.add(y)
                stack.append(y)
        if len(seen) == n and all(len(adj[v]) <= 4 for v in range(n)):
            return E


def main():
    rng = random.Random(20261207)
    stats = dict(inst=0, famfail=0, decfail=0, objfail=0, sizetests=0, sizefail=0,
                 prefixtests=0, singletests=0, singlefail=0, gt_ci=0)
    for _ in range(80):
        n = rng.randint(3, 7)
        E = random_connected(n, rng)
        vs = list(range(n))
        rng.shuffle(vs)
        classes, k = [], 0
        while k < n:
            s = rng.randint(1, min(4, n - k))
            classes.append(vs[k:k + s])
            k += s
        T = frozenset(v for v in range(n) if rng.random() < 0.5)
        fam, decs, created, sizes, tau, taut = build(n, E, classes, T)
        cs = [len(c) for c in classes]
        m = sum(2 ** c - 1 for c in cs)
        D = sum(c * 2 ** (c - 1) for c in cs) - cs[0]
        stats['inst'] += 1
        stats['famfail'] += int(len(fam) != 1 + m)
        stats['decfail'] += int(decs != D)
        stats['objfail'] += int(created != 2 * (m - cs[0]) + 6 * D)
        deg = {v: sum(1 for e in E if v in e) for v in range(n)}
        prefixes = set()
        acc = frozenset()
        for c in classes:
            acc = acc | frozenset(c)
            prefixes.add(acc)
        for M, sz in sizes.items():
            if len(M) == 1:
                (v,) = M
                stats['singletests'] += 1
                stats['singlefail'] += int(sz != 2 ** (deg[v] - 1))
                continue
            t = max(i for i, c in enumerate(classes) if set(c) & M)
            stats['sizetests'] += 1
            stats['prefixtests'] += int(M in prefixes)
            stats['sizefail'] += int(sz != len(M & set(classes[t])))
            # the bound |mu_M| <= |C_i| for every i with M in M_i
            for i, c in enumerate(classes):
                lo = set().union(*[set(x) for x in classes[:i]]) if i else set()
                hi = lo | set(c)
                if lo <= M <= hi and sz > len(c):
                    stats['gt_ci'] += 1
    for k, v in stats.items():
        print('%-58s %d' % (k, v))
    # (e) the exception |V| = 2
    fam, decs, created, sizes, tau, taut = build(2, [(0, 1)], [[0, 1]], frozenset())
    print('one edge, one class {0,1}, T empty: tau_0 == tau_1:', tau[0] == tau[1],
          '; |mu_{0,1}| =', sizes[frozenset({0, 1})], '(formula |M cap C_t| = 2)')
    fam, decs, created, sizes, tau, taut = build(2, [(0, 1)], [[0, 1]], frozenset({0}))
    print('one edge, one class {0,1}, T = {0}: tau_0 == tau_1:', tau[0] == tau[1],
          '; tau_0 == taut_1:', tau[0] == taut[1], '; |mu_{0,1}| =', sizes[frozenset({0, 1})])


if __name__ == '__main__':
    main()
