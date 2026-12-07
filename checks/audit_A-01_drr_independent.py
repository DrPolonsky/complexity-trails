# audit_A-01_drr_independent.py -- auditor's independent check of part 3 of notes/a/A-01-drr2008.md
# (Dawar, Richerby, Rossman, doi 10.1016/j.apal.2007.11.011, Section 5). Standard library only.
# Run:  python3 -I audit_A-01_drr_independent.py   (writes audit_A-01_drr_independent.log next to itself)
#
# Written without reuse of checks/a01_drr_restatement_check.py. Differences of method:
#  * the CFI structure G^T is built explicitly (gadget atoms, adjacency, preorder); tau_v^T is read off
#    the adjacency of the gadget atoms present in G^T, not from a parity rule; tau~_v^T is the complement
#    of tau_v^T in the product of the pairs e^* (the construction proposed in the note, part 2);
#  * objects are plain nested Python values (atoms, ('tup', ...) tuples, frozensets), no hash-consing;
#  * flip invariance is checked on the generators (single-edge flips) of Z_2^E, which is exhaustive
#    because F -> rho_F is a homomorphism; orbits are computed by closure under the generators;
#  * Lemma 12 is checked for every k and every pair S, T on small graphs; Lemma 15 is run literally
#    (TheUnique edge by edge) and the singleton property is recorded;
#  * R3 is checked on random binary trees with random leaf order and random child order.
import itertools, random, sys

LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)

# ---------------- graphs (vertices 0..n-1 in their linear order; edges sorted lexicographically) ----
def mk(n, edges):
    E = sorted(tuple(sorted(e)) for e in edges)
    assert len(set(E)) == len(E)
    return list(range(n)), E
def connected(V, E):
    seen = {V[0]}; st = [V[0]]
    while st:
        u = st.pop()
        for a, b in E:
            for x, y in ((a, b), (b, a)):
                if x == u and y not in seen: seen.add(y); st.append(y)
    return len(seen) == len(V)
def rand_conn(n, extra, rng):
    while True:
        E = set()
        for v in range(1, n): E.add((rng.randrange(v), v))      # random tree
        while len(E) < n - 1 + extra:
            a, b = rng.sample(range(n), 2); E.add(tuple(sorted((a, b))))
        perm = list(range(n)); rng.shuffle(perm)                 # random vertex order
        V, E2 = mk(n, [(perm[a], perm[b]) for a, b in E])
        if connected(V, E2): return V, E2

def graphs(rng):
    G = []
    G.append(("P2", mk(2, [(0, 1)])))
    G.append(("P4", mk(4, [(0, 1), (1, 2), (2, 3)])))
    G.append(("K1,3", mk(4, [(0, 1), (0, 2), (0, 3)])))
    G.append(("C4", mk(4, [(0, 1), (1, 2), (2, 3), (0, 3)])))
    G.append(("K4", mk(4, [(a, b) for a in range(4) for b in range(a + 1, 4)])))
    G.append(("2tri+bridge", mk(6, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5), (3, 5)])))
    G.append(("K5", mk(5, [(a, b) for a in range(5) for b in range(a + 1, 5)])))
    G.append(("K2,3", mk(5, [(a, b) for a in (0, 1) for b in (2, 3, 4)])))
    G.append(("Q3", mk(8, [(u, u ^ (1 << i)) for u in range(8) for i in range(3) if u < u ^ (1 << i)])))
    pet = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    G.append(("Petersen", mk(10, pet)))
    for t in range(3):
        G.append((f"rand{t}", rand_conn(6 + t, 3 + t, rng)))
    return G

# ---------------- the CFI structure G^T --------------------------------------------------------------
def star(V, E):
    return {v: [j for j, e in enumerate(E) if v in e] for v in V}

def cfi(V, E, T):
    """Atoms and adjacency of G^T (Defs 1-3): gadget atom ('g', v, X) for X subset E(v), |X| = [v in T] mod 2;
    edge atoms ('e', j, b). ('g',v,X) ~ ('e',j,1) for j in X, ~ ('e',j,0) for j in E(v) minus X."""
    St = star(V, E); adj = {}
    for j in range(len(E)):
        for b in (0, 1): adj[('e', j, b)] = set()
    for v in V:
        for r in range(len(St[v]) + 1):
            for X in itertools.combinations(St[v], r):
                if r % 2 != (1 if v in T else 0): continue
                u = ('g', v, frozenset(X)); adj[u] = set()
                for j in St[v]:
                    w = ('e', j, 1 if j in X else 0)
                    adj[u].add(w); adj[w].add(u)
    return adj

def preorder_key(a):
    # gadget atoms by vertex, then edge atoms by edge index (Def. 2); classes v^* and e^*
    return (0, a[1]) if a[0] == 'g' else (1, a[1])

def tup(*xs): return ('tup',) + tuple(xs)

def taus(V, E, T):
    """tau_v^T: neighbour tuples (in the preorder) of the gadget atoms present; tau~: complement in prod e^*."""
    adj = cfi(V, E, T); St = star(V, E); res = {}
    for v in V:
        present = [u for u in adj if u[0] == 'g' and u[1] == v]
        t = frozenset(tup(*sorted(adj[u], key=preorder_key)) for u in present)
        allt = frozenset(tup(*[('e', j, b) for j, b in zip(St[v], bits)])
                         for bits in itertools.product((0, 1), repeat=len(St[v])))
        assert t <= allt and len(t) * 2 == len(allt)
        res[v] = (t, allt - t)
    return res

def chain(V, E, T):
    tz = taus(V, E, T); m, mt = tz[V[0]]; out_ = [(m, mt)]
    for v in V[1:]:
        t, tt = tz[v]
        m, mt = frozenset([tup(m, t), tup(mt, tt)]), frozenset([tup(m, tt), tup(mt, t)])
        out_.append((m, mt))
    return out_

def tree_root(V, E, T, rng):
    """Random binary tree: random leaf order, random split points, random child order."""
    tz = taus(V, E, T); leaves = [tz[v] for v in V]; rng.shuffle(leaves)
    def build(L):
        if len(L) == 1: return L[0]
        h = rng.randrange(1, len(L))
        (a, at), (b, bt) = build(L[:h]), build(L[h:])
        if rng.random() < 0.5: (a, at), (b, bt) = (b, bt), (a, at)
        return frozenset([tup(a, b), tup(at, bt)]), frozenset([tup(a, bt), tup(at, b)])
    return build(leaves)

# ---------------- actions on objects ----------------------------------------------------------------
def act(fa, x):
    """Apply an atom map fa to an object."""
    if isinstance(x, frozenset): return frozenset(act(fa, y) for y in x)
    if x[0] == 'tup': return ('tup',) + tuple(act(fa, y) for y in x[1:])
    return fa(x)
def flipper(F):
    return lambda a: ('e', a[1], a[2] ^ 1) if (a[0] == 'e' and a[1] in F) else a
def subst_l(l):            # B_l: e^b -> bit b + l(e)
    return lambda a: ('bit', a[2] ^ l[a[1]]) if a[0] == 'e' else a
def subst_one(j, i):       # B_{e_j^i}: e^i -> 0, e^{1-i} -> 1, other atoms fixed
    return lambda a: ('bit', 0 if a[2] == i else 1) if (a[0] == 'e' and a[1] == j) else a
def p(x):
    if isinstance(x, frozenset):
        r = 1
        for y in x: r &= p(y)
        return r
    if x[0] == 'tup':
        r = 0
        for y in x[1:]: r ^= p(y)
        return r
    assert x[0] == 'bit'; return x[1]
def rank(x):
    if isinstance(x, frozenset): return 1 + max(rank(y) for y in x) if x else 0
    if x[0] == 'tup': return 1 + max(rank(y) for y in x[1:])
    return 0
def tc(x, acc):
    if isinstance(x, frozenset): it = x
    elif x[0] == 'tup': it = x[1:]
    else: return
    for y in it:
        if y not in acc: acc.add(y); tc(y, acc)

def boundary(V, E, F):
    d = {v: 0 for v in V}
    for j in F:
        a, b = E[j]; d[a] ^= 1; d[b] ^= 1
    return d

def check_structure_map(V, E, T, F):
    """rho_F maps G^T onto G^{T + dF} as a graph (the claim of p. 7, used in R0/R1)."""
    adj = cfi(V, E, T); d = boundary(V, E, F)
    T2 = {v for v in V if (v in T) ^ d[v]}; adj2 = cfi(V, E, T2)
    def img(a):
        if a[0] == 'e': return flipper(F)(a)
        return ('g', a[1], frozenset(set(a[2]) ^ {j for j in F if a[1] in E[j]}))
    mapped = {img(a): {img(b) for b in nb} for a, nb in adj.items()}
    return mapped == adj2

# ---------------- the run ----------------------------------------------------------------------------
def run(name, V, E, rng):
    n, m = len(V), len(E); fails = {}
    def bad(key): fails[key] = fails.get(key, 0) + 1
    subsets = [set(c) for r in range(n + 1) for c in itertools.combinations(V, r)]
    Ts = subsets if n <= 6 else [set(v for v in V if rng.random() < .5) for _ in range(10)] + [set(), {V[-1]}]
    chains = {frozenset(T): chain(V, E, T) for T in Ts}
    # Lemma 12, every k, every pair
    for S in Ts:
        for T in Ts:
            cs, ct = chains[frozenset(S)], chains[frozenset(T)]
            for k in range(n):
                same = (len(S & set(V[:k + 1])) - len(T & set(V[:k + 1]))) % 2 == 0
                if (cs[k][0] == ct[k][0]) != same: bad('L12a')
                if (cs[k][0] == ct[k][1]) != (not same): bad('L12b')
    cut = [{j for j, (a, b) in enumerate(E) if (a in V[:k + 1]) != (b in V[:k + 1])} for k in range(n)]
    for T in Ts[:6]:
        ch = chains[frozenset(T)]
        # structure map and equivariance, on single-edge flips and a few random F
        Fs = [{j} for j in range(m)] + [set(j for j in range(m) if rng.random() < .5) for _ in range(5)]
        for F in Fs:
            if not check_structure_map(V, E, T, F): bad('struct')
            d = boundary(V, E, F); T2 = {v for v in V if (v in T) ^ d[v]}
            ch2 = chain(V, E, T2)
            for k in range(n):
                mu, mut = ch[k]; f = flipper(F)
                if act(f, mu) != ch2[k][0] or act(f, mut) != ch2[k][1]: bad('equivariance')
                chi = len(F & cut[k]) % 2
                if act(f, mu) != (mut if chi else mu): bad('R1-character')
                if act(f, mut) != (mu if chi else mut): bad('R1-character~')
        # orbit of mu_k under all flips (closure under generators): size 1 iff k = n, else 2
        for k in range(n):
            orb = {ch[k][0]}; frontier = [ch[k][0]]
            while frontier:
                x = frontier.pop()
                for j in range(m):
                    y = act(flipper({j}), x)
                    if y not in orb: orb.add(y); frontier.append(y)
            if len(orb) != (1 if k == n - 1 else 2): bad('R1-orbit')
            if rank(ch[k][0]) != 2 * (k + 1): bad('rank')
        # flip orbit of the input section s = (tau_v^T)_v has 2^(n-1) elements
        if n <= 8:
            tz = taus(V, E, T); s0 = tuple(tz[v][0] for v in V); orb = {s0}; frontier = [s0]
            while frontier:
                x = frontier.pop()
                for j in range(m):
                    y = tuple(act(flipper({j}), c) for c in x)
                    if y not in orb: orb.add(y); frontier.append(y)
            if len(orb) != 2 ** (n - 1): bad('section-orbit')
        # R2: valuations under labellings
        Ls = itertools.product((0, 1), repeat=m) if m <= 10 else ([rng.randrange(2) for _ in range(m)] for _ in range(300))
        for l in Ls:
            l = list(l); dl = boundary(V, E, {j for j in range(m) if l[j]}); acc = 0
            for k in range(n):
                acc ^= (1 if V[k] in T else 0) ^ dl[V[k]]
                if p(act(subst_l(l), ch[k][0])) != acc: bad('R2')
                if p(act(subst_l(l), ch[k][1])) != acc ^ 1: bad('R2~')
            if acc != len(T) % 2: bad('R2-end')
        # Lemma 15 run literally: TheUnique edge by edge, in the order e_1 < ... < e_m
        b = ch[-1][0]
        for j in range(m):
            cand = {act(subst_one(j, 0), b), act(subst_one(j, 1), b)}
            if len(cand) != 1: bad('L15-not-singleton'); break
            b = cand.pop()
        else:
            if p(b) != len(T) % 2: bad('L16')
        # the same step on mu_k, k < n, must fail at some cut edge (super-symmetry is needed)
        for k in range(n - 1):
            x = ch[k][0]
            if all(act(subst_one(j, 0), x) == act(subst_one(j, 1), x) for j in cut[k]): bad('L14-converse')
        # R3: random trees
        for _ in range(4):
            seed = rng.randrange(10 ** 9)
            root, roott = tree_root(V, E, T, random.Random(seed))
            for j in range(m):
                if act(flipper({j}), root) != root: bad('R3-invariance')
            for _ in range(20):
                l = [rng.randrange(2) for _ in range(m)]
                if p(act(subst_l(l), root)) != len(T) % 2: bad('R3-value')
            # same tree shape for another T: equal roots iff equal parity
            T2 = set(v for v in V if rng.random() < .5)
            root2, _ = tree_root(V, E, T2, random.Random(seed))
            if (root2 == root) != ((len(T2) - len(T)) % 2 == 0): bad('R3-class')
        acc = set(); tc(ch[-1][0], acc)
        tcsize = len(acc) + 1
    St = star(V, E)
    bound = sum(2 ** len(St[v]) * len(St[v]) for v in V) + n
    out(f"{name:12s} n={n:2d} m={m:2d} T tested={len(Ts):3d} |TC(mu_n)|={tcsize:5d} "
        f"(note's bound sum 2^deg*deg+n = {bound})  failures={sum(fails.values())} {fails if fails else ''}")
    return sum(fails.values())

def main():
    rng = random.Random(7121)
    total = 0
    for name, (V, E) in graphs(rng):
        total += run(name, V, E, rng)
    out("TOTAL failures:", total)
    with open(__file__.replace('.py', '.log'), 'w') as fh:
        fh.write("\n".join(LOG) + "\n")
    return 0 if total == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
