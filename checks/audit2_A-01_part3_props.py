"""Second audit of A-01, part 3 (notes/a/A-01-drr2008.md, section 3).

Independent code. It builds the preordered CFI structure G*, reads the neighbour
tuples off the adjacency of G* (Def. 1, 2, 8 of Dawar, Richerby, Rossman 2008,
doi 10.1016/j.apal.2007.11.011), builds the chain of Def. 10 and the tree objects
of R3, and tests, as stated in the note:

  Fact C, R0, Lemma E, Lemma P, Proposition R1 (with its consequences and the
  orbit count), Proposition R2, Proposition R3 (T1, T2, T3 and the root claims),
  Lemma 14/15 run literally on the root object of R3,
  the 2-edge-cut orbit claim of note section 7 (iii),
  |ker d| = 2^(m-n+1) (note O3).

Exhaustive over all T, all flips F and all labellings l when 2^(n+m) is small;
otherwise random samples (stated in the log).  Vertex orders are random
permutations, so the tests are not tied to one order.

Run: python3 -I checks/audit2_A-01_part3_props.py > checks/audit2_A-01_part3_props.log
"""
import itertools
import random
import sys
import time

random.seed(20261207)

# ---------------------------------------------------------------- HF+ objects
# atom of the edge pair e^b : ('A', e, b)   (e an index into the edge list)
# bit 0/1                   : ('B', b)
# tuple                     : ('T', (x1, ..., xk))
# set                       : frozenset


def is_set(x):
    return isinstance(x, frozenset)


def flip(x, F):
    """rho_F: e^b -> e^(b + [e in F]); componentwise; elementwise."""
    if is_set(x):
        return frozenset(flip(y, F) for y in x)
    tag = x[0]
    if tag == 'A':
        return ('A', x[1], x[2] ^ (1 if x[1] in F else 0))
    if tag == 'T':
        return ('T', tuple(flip(y, F) for y in x[1]))
    return x


def subst(x, lab):
    """B_l: e^b -> bit b + l(e)."""
    if is_set(x):
        return frozenset(subst(y, lab) for y in x)
    tag = x[0]
    if tag == 'A':
        return ('B', x[2] ^ lab[x[1]])
    if tag == 'T':
        return ('T', tuple(subst(y, lab) for y in x[1]))
    return x


def subst_one(x, e, i):
    """The paper's B_{e^i}: e^i -> 0, e^(1-i) -> 1, other atoms unchanged."""
    if is_set(x):
        return frozenset(subst_one(y, e, i) for y in x)
    tag = x[0]
    if tag == 'A':
        if x[1] == e:
            return ('B', 0 if x[2] == i else 1)
        return x
    if tag == 'T':
        return ('T', tuple(subst_one(y, e, i) for y in x[1]))
    return x


def pval(x):
    """The paper's p on HF+(empty): bit; tuple = sum mod 2; set = product."""
    if is_set(x):
        r = 1
        for y in x:
            r &= pval(y)
        return r
    tag = x[0]
    if tag == 'B':
        return x[1]
    if tag == 'T':
        return sum(pval(y) for y in x[1]) % 2
    raise ValueError('atom left after substitution')


# ---------------------------------------------------------------- the structure
class CFI:
    def __init__(self, name, n, edges, order):
        """order: list of vertex names, order[0] < order[1] < ..."""
        self.name = name
        self.n = n
        pos = {v: i for i, v in enumerate(order)}
        # relabel vertices by their position in the order: v_1 < ... < v_n
        E = []
        for (a, b) in edges:
            a, b = pos[a], pos[b]
            E.append((min(a, b), max(a, b)))
        E = sorted(set(E))          # lexicographic order induced by the vertex order
        self.E = E
        self.m = len(E)
        self.inc = {v: [j for j, e in enumerate(E) if v in e] for v in range(n)}
        # G*: gadget vertices ('g', v, X) for all X subset of E(v); adjacency explicit
        self.adj = {}
        for v in range(n):
            Ev = self.inc[v]
            for r in range(len(Ev) + 1):
                for X in itertools.combinations(Ev, r):
                    X = frozenset(X)
                    u = ('g', v, X)
                    nb = []
                    for e in Ev:
                        nb.append(('A', e, 1 if e in X else 0))
                    self.adj[u] = set(nb)
        # the preorder on edge atoms: e^i <= f^j iff e <= f (edge index order)

    def N_tuple(self, u):
        nb = sorted(self.adj[u], key=lambda a: a[1])
        # the restriction of the preorder to N(u) must be linear
        assert len({a[1] for a in nb}) == len(nb)
        return ('T', tuple(nb))

    def tau(self, i, T, tilde=False):
        """Def. 8: {N(v_i^X) : X subset E(v_i), X even <=> v_i not in T} (tilde: <=> v_i in T)."""
        out = []
        for u in self.adj:
            if u[1] != i:
                continue
            X = u[2]
            even = (len(X) % 2 == 0)
            cond = (i in T) if tilde else (i not in T)
            if even == cond:
                out.append(self.N_tuple(u))
        return frozenset(out)

    def chain(self, T):
        """Def. 10: lists mu[k], mut[k] for k = 1..n (index k-1)."""
        mu = [self.tau(0, T)]
        mut = [self.tau(0, T, True)]
        for i in range(1, self.n):
            t, tt = self.tau(i, T), self.tau(i, T, True)
            a, at = mu[-1], mut[-1]
            mu.append(frozenset([('T', (a, t)), ('T', (at, tt))]))
            mut.append(frozenset([('T', (a, tt)), ('T', (at, t))]))
        return mu, mut

    def boundary(self, F):
        """d F as a vertex set."""
        out = set()
        for v in range(self.n):
            if sum(1 for e in self.inc[v] if e in F) % 2:
                out.add(v)
        return frozenset(out)

    def cut(self, P):
        return frozenset(j for j, (a, b) in enumerate(self.E) if (a in P) != (b in P))

    def connected(self):
        seen = {0}
        stack = [0]
        while stack:
            v = stack.pop()
            for (a, b) in self.E:
                for (x, y) in ((a, b), (b, a)):
                    if x == v and y not in seen:
                        seen.add(y)
                        stack.append(y)
        return len(seen) == self.n


def subsets(universe):
    universe = list(universe)
    for r in range(len(universe) + 1):
        for c in itertools.combinations(universe, r):
            yield frozenset(c)


# ---------------------------------------------------------------- trees for R3
def all_trees(leaves):
    """All rooted binary trees with ordered children, leaves labelled bijectively."""
    leaves = tuple(leaves)
    if len(leaves) == 1:
        yield leaves[0]
        return
    first = leaves[0]
    rest = leaves[1:]
    # split into an ordered pair (left, right) of non-empty sets; enumerate unordered
    # splits with `first` on the left, then both child orders.
    for r in range(0, len(rest)):
        for c in itertools.combinations(rest, r):
            L = (first,) + c
            R = tuple(x for x in rest if x not in c)
            if not R:
                continue
            for tl in all_trees(L):
                for tr in all_trees(R):
                    yield (tl, tr)
                    yield (tr, tl)


def random_tree(leaves):
    leaves = list(leaves)
    random.shuffle(leaves)
    nodes = list(leaves)
    while len(nodes) > 1:
        i, j = random.sample(range(len(nodes)), 2)
        a, b = nodes[i], nodes[j]
        nodes = [x for k, x in enumerate(nodes) if k not in (i, j)]
        nodes.append((a, b))
    return nodes[0]


def tree_leaves(t):
    if isinstance(t, int):
        return {t}
    return tree_leaves(t[0]) | tree_leaves(t[1])


def tree_nodes(t):
    yield t
    if not isinstance(t, int):
        yield from tree_nodes(t[0])
        yield from tree_nodes(t[1])


def tree_obj(G, t, T, cache):
    key = (t, T)
    if key in cache:
        return cache[key]
    if isinstance(t, int):
        r = (G.tau(t, T), G.tau(t, T, True))
    else:
        my, myt = tree_obj(G, t[0], T, cache)
        mz, mzt = tree_obj(G, t[1], T, cache)
        r = (frozenset([('T', (my, mz)), ('T', (myt, mzt))]),
             frozenset([('T', (my, mzt)), ('T', (myt, mz))]))
    cache[key] = r
    return r


# ---------------------------------------------------------------- tests
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
        if len(fails) < 30:
            print('FAIL:', msg)


def run_graph(name, n, edges, exhaustive_limit=14, samples=400, tree_mode='auto'):
    order = list(range(n))
    random.shuffle(order)
    G = CFI(name, n, edges, order)
    assert G.connected(), name
    m = G.m
    Vs = list(range(n))
    allT = list(subsets(Vs))
    exhaustive = (n + m) <= exhaustive_limit
    if exhaustive:
        Fs = list(subsets(range(m)))
        labs = [dict(zip(range(m), bits)) for bits in itertools.product((0, 1), repeat=m)]
        pairs_TF = [(T, F) for T in allT for F in Fs]
    else:
        Fs = [frozenset(j for j in range(m) if random.random() < 0.5) for _ in range(samples)]
        Fs += [frozenset([j]) for j in range(m)] + [frozenset()]
        labs = [{j: random.randint(0, 1) for j in range(m)} for _ in range(samples)]
        labs.append({j: 0 for j in range(m)})
        pairs_TF = [(random.choice(allT), F) for F in Fs]
    counts = dict(T=len(allT), F=len(Fs), lab=len(labs), TF=len(pairs_TF))
    degs = [len(G.inc[v]) for v in Vs]

    # Fact C: im d = ker eps, by enumeration (always exhaustive over F when m <= 16)
    if m <= 16:
        im = {G.boundary(F) for F in subsets(range(m))}
        ker_eps = {S for S in allT if len(S) % 2 == 0}
        check(im == ker_eps, f'{name}: Fact C')
        kerd = [F for F in subsets(range(m)) if not G.boundary(F)]
        check(len(kerd) == 2 ** (m - n + 1), f'{name}: |ker d| = 2^(m-n+1)')
    else:
        kerd = None

    # R0: N(v^X) = nu_v(X); tau, tau~ non-empty, disjoint; Lemma 9 pattern
    for v in Vs:
        Ev = G.inc[v]
        for X in subsets(Ev):
            nu = ('T', tuple(('A', f, 1 if f in X else 0) for f in Ev))
            check(G.N_tuple(('g', v, X)) == nu, f'{name}: R0 nu at v{v}')
        t0, t0t = G.tau(v, frozenset()), G.tau(v, frozenset(), True)
        check(len(t0) > 0 and len(t0t) > 0 and not (t0 & t0t), f'{name}: R0 nonempty/disjoint v{v}')
        check(len(t0) == 2 ** (len(Ev) - 1), f'{name}: R0 size v{v}')
        for T in allT:
            t, tt = G.tau(v, T), G.tau(v, T, True)
            if v in T:
                check((t, tt) == (t0t, t0), f'{name}: R0 swap v{v}')
            else:
                check((t, tt) == (t0, t0t), f'{name}: R0 same v{v}')

    chains = {T: G.chain(T) for T in allT}
    A, At = chains[frozenset()]

    # Lemma P
    for k in range(1, n + 1):
        check(A[k - 1] != At[k - 1], f'{name}: Lemma P distinct k={k}')
        for T in allT:
            mu, mut = chains[T]
            par = len([v for v in T if v < k]) % 2
            want = (A[k - 1], At[k - 1]) if par == 0 else (At[k - 1], A[k - 1])
            check((mu[k - 1], mut[k - 1]) == want, f'{name}: Lemma P k={k} T={sorted(T)}')
        for S in allT:
            for T in allT:
                eq = chains[S][0][k - 1] == chains[T][0][k - 1]
                par = (len([v for v in S if v < k]) - len([v for v in T if v < k])) % 2 == 0
                check(eq == par, f'{name}: Lemma 12 (1) k={k}')
                eq2 = chains[S][0][k - 1] == chains[T][1][k - 1]
                check(eq2 == (not par), f'{name}: Lemma 12 (2) k={k}')

    # Lemma E and Proposition R1
    for (T, F) in pairs_TF:
        dF = G.boundary(F)
        T2 = T ^ dF
        mu, mut = chains[T]
        mu2, mut2 = chains[T2]
        for v in Vs:
            check(flip(G.tau(v, T), F) == G.tau(v, T2), f'{name}: Lemma E tau')
            check(flip(G.tau(v, T, True), F) == G.tau(v, T2, True), f'{name}: Lemma E tau~')
        for k in range(1, n + 1):
            fm, fmt = flip(mu[k - 1], F), flip(mut[k - 1], F)
            check(fm == mu2[k - 1] and fmt == mut2[k - 1], f'{name}: Lemma E mu k={k}')
            P = frozenset(range(k))
            chi = len(dF & P) % 2
            check(chi == len(F & G.cut(P)) % 2, f'{name}: R1 cut formula k={k}')
            if chi == 0:
                check(fm == mu[k - 1] and fmt == mut[k - 1], f'{name}: R1 fix k={k}')
            else:
                check(fm == mut[k - 1] and fmt == mu[k - 1], f'{name}: R1 swap k={k}')
            if not dF:
                check(fm == mu[k - 1], f'{name}: R1 ker d fixes mu_k k={k}')

    # R1 consequences: orbit of mu_k under all flips; section orbit size
    for T in [frozenset(), frozenset([n - 1]), frozenset(random.sample(Vs, random.randint(0, n)))]:
        mu, mut = chains[T]
        for k in range(1, n + 1):
            orb = {flip(mu[k - 1], frozenset([j])) for j in range(m)} | {mu[k - 1]}
            # single-edge flips generate; the orbit of a 2-element invariant pair
            if k == n:
                check(orb == {mu[k - 1]}, f'{name}: R1 k=n invariant')
            else:
                check(orb == {mu[k - 1], mut[k - 1]}, f'{name}: R1 k<n orbit k={k}')
        if m <= 16:
            sect = {T ^ G.boundary(F) for F in subsets(range(m))}
            check(len(sect) == 2 ** (n - 1), f'{name}: section orbit size')
            check(sect == {S for S in allT if len(S) % 2 == len(T) % 2}, f'{name}: section orbit')

    # Proposition R2
    for T in allT:
        mu, mut = chains[T]
        labsT = labs if exhaustive else random.sample(labs, min(40, len(labs)))
        for lab in labsT:
            t_l = [((1 if v in T else 0) + sum(lab[e] for e in G.inc[v])) % 2 for v in Vs]
            for k in range(1, n + 1):
                s = sum(t_l[:k]) % 2
                check(pval(subst(mu[k - 1], lab)) == s, f'{name}: R2 mu k={k}')
                check(pval(subst(mut[k - 1], lab)) == (s + 1) % 2, f'{name}: R2 mu~ k={k}')
            check(pval(subst(mu[n - 1], lab)) == len(T) % 2, f'{name}: R2 k=n')

    # Proposition R3
    if tree_mode == 'auto':
        tree_mode = 'all' if n <= 4 else 'random'
    if tree_mode == 'all':
        trees = list(all_trees(Vs))
    else:
        trees = [random_tree(Vs) for _ in range(12)]
    # include the caterpillar of Def. 10 and check it reproduces the chain
    cat = 0
    for i in range(1, n):
        cat = (cat, i)
    trees.append(cat)
    for T in allT:
        cache = {}
        check(tree_obj(G, cat, T, cache) == (chains[T][0][-1], chains[T][1][-1]),
              f'{name}: caterpillar = chain')
    tree_checks = 0
    for tr in trees:
        cacheT = {T: {} for T in allT}
        for x in tree_nodes(tr):
            L = tree_leaves(x)
            b0, b0t = tree_obj(G, x, frozenset(), cacheT[frozenset()])
            check(b0 != b0t, f'{name}: R3 T1 distinct')
            for T in allT:
                mx, mxt = tree_obj(G, x, T, cacheT[T])
                par = len(T & L) % 2
                check((mx, mxt) == ((b0, b0t) if par == 0 else (b0t, b0)), f'{name}: R3 T1')
            # per node: all (T, F) for the caterpillar, a sample of 64 otherwise
            TFs = pairs_TF if (tr is cat and exhaustive) else random.sample(pairs_TF, min(64, len(pairs_TF)))
            for (T, F) in TFs:
                T2 = T ^ G.boundary(F)
                mx, mxt = tree_obj(G, x, T, cacheT[T])
                m2, m2t = tree_obj(G, x, T2, cacheT[T2])
                check(flip(mx, F) == m2 and flip(mxt, F) == m2t, f'{name}: R3 T2')
                tree_checks += 1
            labsX = labs if (exhaustive and m <= 6) else random.sample(labs, min(16, len(labs)))
            for T in (allT if (exhaustive and n <= 4) else random.sample(allT, min(8, len(allT)))):
                mx, mxt = tree_obj(G, x, T, cacheT[T])
                for lab in labsX:
                    s = sum(((1 if v in T else 0) + sum(lab[e] for e in G.inc[v])) % 2 for v in L) % 2
                    check(pval(subst(mx, lab)) == s, f'{name}: R3 T3')
                    check(pval(subst(mxt, lab)) == (s + 1) % 2, f'{name}: R3 T3~')
        # root claims, and Lemmas 14/15 run literally on the root object
        for T in allT:
            r, rt = tree_obj(G, tr, T, cacheT[T])
            for j in range(m):
                check(flip(r, frozenset([j])) == r, f'{name}: R3 root invariant')
            for S in allT:
                rS = tree_obj(G, tr, S, cacheT[S])[0]
                check((rS == r) == (len(S) % 2 == len(T) % 2), f'{name}: R3 root classes')
            b = r
            for j in range(m):
                c0, c1 = subst_one(b, j, 0), subst_one(b, j, 1)
                check(c0 == c1, f'{name}: Lemma 15 TheUnique on R3 root, edge {j}')
                b = c0
            check(pval(b) == len(T) % 2, f'{name}: read-out on R3 root')
    return dict(name=name, n=n, m=m, degs=degs, exhaustive=exhaustive, trees=len(trees),
                tree_TF_checks=tree_checks, **counts)


def two_edge_cut_check():
    """Note 7 (iii), orbit half: two triangles joined by two disjoint edges."""
    # triangle a=0,1,2 and triangle 3,4,5; cut edges {0,3} and {1,4}
    edges = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4)]
    G = CFI('2cut', 6, edges, list(range(6)))
    e = G.E.index((0, 3))
    f = G.E.index((1, 4))
    check(G.cut(frozenset([0, 1, 2])) == frozenset([e, f]), '2cut: cut')
    bad = 0
    for F in subsets(range(G.m)):
        if G.boundary(F):
            continue
        if (e in F) != (f in F):
            bad += 1
    check(bad == 0, '2cut: a cycle flip meets the 2-edge cut oddly')
    return bad


def negative_controls():
    """Mutations that must make the tests fail; shows the tests have power.
    (a) Def. 10 with tau in place of tau~ in the second pair: Lemma P must fail.
    (b) sets in place of neighbour tuples (O2): R2 must fail for some labelling.
    (c) the character with P_(k+1) in place of P_k: R1 must fail."""
    G = CFI('C4', 4, [(0, 1), (1, 2), (2, 3), (0, 3)], [0, 1, 2, 3])
    allT = list(subsets(range(4)))
    # (a)
    bad_a = 0
    A0 = None
    for T in allT:
        mu = [G.tau(0, T)]
        mut = [G.tau(0, T, True)]
        for i in range(1, 4):
            t = G.tau(i, T)
            a, at = mu[-1], mut[-1]
            mu.append(frozenset([('T', (a, t)), ('T', (at, t))]))
            mut.append(frozenset([('T', (a, t)), ('T', (at, t))]))
        if A0 is None:
            A0 = (mu, mut)
        if mu[-1] == mut[-1]:
            bad_a += 1
    # (b)
    bad_b = 0
    for T in allT:
        for bits in itertools.product((0, 1), repeat=G.m):
            lab = dict(zip(range(G.m), bits))
            for v in range(4):
                s = frozenset(frozenset(y[1]) for y in G.tau(v, T))  # tuples -> sets
                t_l = ((1 if v in T else 0) + sum(lab[e] for e in G.inc[v])) % 2
                if pval(subst(s, lab)) != t_l:
                    bad_b += 1
    # (c)
    bad_c = 0
    for T in allT:
        mu, mut = G.chain(T)
        for F in subsets(range(G.m)):
            for k in range(1, 4):
                chi = len(G.boundary(F) & frozenset(range(k + 1))) % 2
                fixed = flip(mu[k - 1], F) == mu[k - 1]
                if fixed != (chi == 0):
                    bad_c += 1
    return bad_a, bad_b, bad_c


GRAPHS = [
    ('P2 (one edge)', 2, [(0, 1)]),
    ('P3', 3, [(0, 1), (1, 2)]),
    ('P4', 4, [(0, 1), (1, 2), (2, 3)]),
    ('K13 star', 4, [(0, 1), (0, 2), (0, 3)]),
    ('C3', 3, [(0, 1), (1, 2), (0, 2)]),
    ('paw (C3 + pendant)', 4, [(0, 1), (1, 2), (0, 2), (2, 3)]),
    ('C4', 4, [(0, 1), (1, 2), (2, 3), (0, 3)]),
    ('diamond', 4, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)]),
    ('K4', 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
    ('C5', 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
    ('K23', 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
    ('bull', 5, [(0, 1), (1, 2), (0, 2), (1, 3), (2, 4)]),
    ('two triangles + bridge', 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (2, 3)]),
    ('K4 minus edge + 2 pendants', 6, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2), (1, 4), (3, 5)]),
    ('prism C3xK2', 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]),
    ('K5', 5, [(a, b) for a in range(5) for b in range(a + 1, 5)]),
]


def main():
    t0 = time.time()
    print('audit2_A-01_part3_props: second audit of A-01, part 3')
    print('python', sys.version.split()[0], '; seed 20261207')
    rows = []
    for (name, n, edges) in GRAPHS:
        before = len(fails)
        info = run_graph(name, n, edges)
        rows.append(info)
        print(f"{info['name']}: n={info['n']} m={info['m']} degrees={info['degs']} "
              f"{'exhaustive' if info['exhaustive'] else 'sampled'} "
              f"T={info['T']} F={info['F']} labellings={info['lab']} trees={info['trees']} "
              f"failures={len(fails) - before}")
    bad = two_edge_cut_check()
    print(f'2-edge-cut orbit check (note 7 (iii)): cycle flips meeting the cut oddly = {bad}')
    na, nb, nc = negative_controls()
    print('negative controls on C4 (each count must be > 0; not added to the failures):')
    print(f'  (a) mutated Def. 10, mu_n = mu~_n: {na} of 16 T')
    print(f'  (b) sets for tuples, R2 at a leaf wrong: {nb} cases')
    print(f'  (c) character with P_(k+1), R1 wrong: {nc} cases')
    check(na > 0 and nb > 0 and nc > 0, 'a negative control did not fail')
    print(f'total failures: {len(fails)}')
    print(f'time: {time.time() - t0:.1f} s')


if __name__ == '__main__':
    main()
