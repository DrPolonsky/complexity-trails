# Audit of A-09 (auditor 1): an independent generic implementation of the scheme,
# written from notes/a/A-09-which-base-graphs.md section 2 (definition, axioms,
# gluing by transitive closure over commuting pairs, join with carried blocks),
# not from checks/A-09_generic_scheme.py.
#
# For each instance it
#   - checks (A0), (A1), (A2) (and its two consequences), (A3), (A4) as the note states them;
#   - builds block points from atoms by split elements and the transitive-closure gluing
#     (no parity is used to build them; parity is used only to verify);
#   - builds entries by the join (equality on cut blocks, carry, prod) and TheUnique over
#     all splits of a region; reads out nu_V != empty and compares with the true parity;
#   - checks Lemma B (|nu_C| = 2^{|Pi(C)|-1}, every tuple of the right value);
#   - optionally enumerates Aut(G) by backtracking and tests whether the split system
#     (regions, label partition, splits) is Aut(G)-invariant. Invariance is necessary for (D).
#
# Run: python3 -I -u checks/audit_A-09_independent.py > checks/audit_A-09_independent.log
import itertools, random, sys, time
from collections import defaultdict

fs = frozenset

# ---------------------------------------------------------------- graphs
class Graph:
    def __init__(self, V, E):
        self.V = list(V)
        self.E = [fs(e) for e in E]
        assert len(set(self.E)) == len(self.E)
        self.inc = defaultdict(list)
        self.adj = defaultdict(set)
        for e in self.E:
            u, v = tuple(e)
            assert u != v
            self.inc[u].append(e); self.inc[v].append(e)
            self.adj[u].add(v); self.adj[v].add(u)
        self.Vset = fs(self.V)

    def deg(self, v):
        return len(self.inc[v])

    def N_cfi(self):
        return 2 * len(self.E) + sum(2 ** (self.deg(v) - 1) for v in self.V)

    def delta(self, C):
        out = []
        for v in C:
            for e in self.inc[v]:
                (w,) = tuple(e - {v})
                if w not in C:
                    out.append(e)
        return fs(out)

    def cut(self, C0, C1):
        out = []
        for v in C0:
            for e in self.inc[v]:
                (w,) = tuple(e - {v})
                if w in C1:
                    out.append(e)
        return fs(out)

    def triangle_free(self):
        for e in self.E:
            u, v = tuple(e)
            if self.adj[u] & self.adj[v]:
                return False
        return True


# ---------------------------------------------------------------- systems
class System:
    """(lambda, F, Sigma) as in A-09 section 2."""
    def __init__(self, G, lab, F, Sig):
        self.G, self.lab = G, lab
        self.F = set(F)
        self.Sig = {C: set(Sig.get(C, ())) for C in self.F}
        self._delta = {}
        self._Pi = {}

    def delta(self, C):
        if C not in self._delta:
            self._delta[C] = self.G.delta(C)
        return self._delta[C]

    def Pi(self, C):
        if C not in self._Pi:
            cls = defaultdict(set)
            for e in self.delta(C):
                cls[self.lab[e]].add(e)
            self._Pi[C] = fs(fs(s) for s in cls.values())
        return self._Pi[C]


def check_axioms(S):
    G = S.G
    res = {}
    ok = S.G.Vset in S.F and all(fs([v]) in S.F for v in G.V)
    for C in S.F:
        if len(C) >= 2 and not S.Sig[C]:
            ok = False
        for sp in S.Sig[C]:
            C0, C1 = tuple(sp)
            if not (C0 in S.F and C1 in S.F and C0 and C1 and not (C0 & C1) and (C0 | C1) == C):
                ok = False
            if not G.cut(C0, C1):
                ok = False
    res['A0'] = ok
    ok = True
    for v in G.V:
        ls = [S.lab[e] for e in G.inc[v]]
        if len(set(ls)) != len(ls):
            ok = False
    res['A1'] = ok
    ok = True; okc = True
    for C in S.F:
        dl = {S.lab[e] for e in S.delta(C)}
        for sp in S.Sig[C]:
            C0, C1 = tuple(sp)
            cut = G.cut(C0, C1)
            if {S.lab[e] for e in cut} & dl:
                ok = False
            # consequences: cut blocks shared; each block of C carried or split
            cb0 = {b for b in S.Pi(C0) if b <= cut}
            cb1 = {b for b in S.Pi(C1) if b <= cut}
            if cb0 != cb1 or (fs().union(*cb0) if cb0 else fs()) != cut:
                okc = False
            for b in S.Pi(C):
                b0, b1 = b & S.delta(C0), b & S.delta(C1)
                if not b0 or not b1:
                    if not ((b0 and b0 in S.Pi(C0)) or (b1 and b1 in S.Pi(C1))):
                        okc = False
                else:
                    if b0 not in S.Pi(C0) or b1 not in S.Pi(C1):
                        okc = False
    res['A2'] = ok
    res['A2 consequences'] = okc
    # blocks and block splits
    blocks = set()
    SigB = defaultdict(set)
    for C in S.F:
        for b in S.Pi(C):
            blocks.add(b)
    for C in S.F:
        for b in S.Pi(C):
            for sp in S.Sig[C]:
                C0, C1 = tuple(sp)
                b0, b1 = b & S.delta(C0), b & S.delta(C1)
                if b0 and b1:
                    SigB[b].add(fs([b0, b1]))
    S.blocks, S.SigB = blocks, SigB
    res['A3'] = all(SigB[b] for b in blocks if len(b) >= 2)
    # halves of block splits are blocks (needed for Lemma A)
    res['halves are blocks'] = all(h in blocks for b in blocks for sp in SigB[b] for h in sp)
    # A4: commuting graph connected
    ok = True
    S.comm = {}
    for b in blocks:
        sps = list(SigB[b])
        if len(sps) <= 1:
            continue
        adjc = defaultdict(set)
        for s, r in itertools.combinations(sps, 2):
            if commute(S, s, r):
                adjc[s].add(r); adjc[r].add(s)
        S.comm[b] = adjc
        seen = {sps[0]}; stack = [sps[0]]
        while stack:
            x = stack.pop()
            for y in adjc[x]:
                if y not in seen:
                    seen.add(y); stack.append(y)
        if len(seen) != len(sps):
            ok = False
    res['A4'] = ok
    return res


def commute(S, s, r):
    for (a, b) in ((s, r), (r, s)):
        for h in a:
            if any(h <= x for x in b):
                continue
            if fs(h & x for x in b) not in S.SigB[h]:
                return False
    return True


# ---------------------------------------------------------------- points (Lemma A, gluing)
def build_points(S):
    """Build pts[block] from atoms only. Returns (pts, pb, sd, stats)."""
    pts, pb, sd = {}, {}, {}
    stats = {'gluing_two_classes': True, 'one_per_split': True, 'TheUnique_fail': 0,
             'split_elements_distinct': True}
    for b in sorted(S.blocks, key=len):
        if len(b) == 1:
            (e,) = tuple(b)
            a0, a1 = ('atom', e, 0), ('atom', e, 1)
            pts[b] = fs([a0, a1]); pb[a0] = b; pb[a1] = b
            continue
        SE = []
        for sp in S.SigB[b]:
            h0, h1 = tuple(sp)
            a, abar = tuple(pts[h0]); c, cbar = tuple(pts[h1])
            for X in (fs([fs([a, c]), fs([abar, cbar])]), fs([fs([a, cbar]), fs([abar, c])])):
                if X in sd:
                    stats['split_elements_distinct'] = False
                sd[X] = sp
                SE.append(X)
        parent = {X: X for X in SE}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]; x = parent[x]
            return x

        def refine(h, rho):
            H = pb[h]
            if any(H <= r for r in rho):
                return [fs([h])]
            tau = fs(H & r for r in rho)
            cand = [Y for Y in h if sd.get(Y) == tau]
            if len(cand) != 1:
                stats['TheUnique_fail'] += 1
                return []
            return list(cand[0])  # two pairs of points of the quarter blocks

        def Ref(X, rho):
            out = set()
            for pair in X:
                h, h2 = tuple(pair)
                for u in refine(h, rho):
                    for w in refine(h2, rho):
                        out.add(u | w)
            return fs(out)

        bysplit = defaultdict(list)
        for X in SE:
            bysplit[sd[X]].append(X)
        sps = list(bysplit)
        for s, r in itertools.combinations(sps, 2):
            if not commute(S, s, r):
                continue
            for X in bysplit[s]:
                RX = Ref(X, r)
                for Y in bysplit[r]:
                    if RX == Ref(Y, s):
                        parent[find(X)] = find(Y)
        classes = defaultdict(set)
        for X in SE:
            classes[find(X)].add(X)
        cl = list(classes.values())
        if len(cl) != 2:
            stats['gluing_two_classes'] = False
        for c in cl:
            if len({sd[X] for X in c}) != len(c) or len(c) != len(sps):
                stats['one_per_split'] = False
        P = [fs(c) for c in cl]
        pts[b] = fs(P)
        for p in P:
            pb[p] = b
    return pts, pb, sd, stats


def val(x, memo):
    """Value under the reference labelling e -> e^0 (verification only)."""
    if x in memo:
        return memo[x]
    if isinstance(x, tuple):
        v = x[2]
    else:
        vs = set()
        for X in x:
            for pair in X:
                vs.add(sum(val(y, memo) for y in pair) % 2)
        assert len(vs) == 1, "a point mixes parities"
        v = vs.pop()
    memo[x] = v
    return v


# ---------------------------------------------------------------- entries (join, Lemma B)
def run_scheme(S, pts, pb, t, check_lemmaB=True):
    G = S.G
    memo = {}
    prodmap = {}
    for b, P in pts.items():
        if len(b) >= 2:
            d = {}
            for q in P:
                for X in q:
                    for pair in X:
                        d[pair] = q
            prodmap[b] = d
    nu = {}
    stats = {'TheUnique_ok': True, 'lemmaB_ok': True, 'join_pairs': 0}
    for C in sorted(S.F, key=len):
        if len(C) == 1:
            (v,) = tuple(C)
            Ev = G.inc[v]
            tups = set()
            for r in range(len(Ev) + 1):
                if r % 2 != t[v]:
                    continue
                for X in itertools.combinations(Ev, r):
                    Xs = set(X)
                    tups.add(fs(('atom', e, int(e in Xs)) for e in Ev))
            nu[C] = fs(tups)
        else:
            Js = []
            PiC = S.Pi(C)
            for sp in S.Sig[C]:
                C0, C1 = tuple(sp)
                cut = G.cut(C0, C1)
                cutblocks = [b for b in S.Pi(C0) if b <= cut]
                plan = []
                for b in PiC:
                    b0, b1 = b & S.delta(C0), b & S.delta(C1)
                    if not b1:
                        plan.append(('c0', b, b0))
                    elif not b0:
                        plan.append(('c1', b, b1))
                    else:
                        plan.append(('sp', b, (b0, b1)))
                idx = defaultdict(list)
                for B in nu[C1]:
                    comp = {pb[q]: q for q in B}
                    idx[fs(comp[g] for g in cutblocks)].append(comp)
                J = set()
                for A in nu[C0]:
                    compA = {pb[q]: q for q in A}
                    key = fs(compA[g] for g in cutblocks)
                    for compB in idx.get(key, ()):
                        stats['join_pairs'] += 1
                        tup = []
                        for kind, b, data in plan:
                            if kind == 'c0':
                                tup.append(compA[data])
                            elif kind == 'c1':
                                tup.append(compB[data])
                            else:
                                tup.append(prodmap[b][fs([compA[data[0]], compB[data[1]]])])
                        J.add(fs(tup))
                Js.append(fs(J))
            if len(set(Js)) != 1:
                stats['TheUnique_ok'] = False
            nu[C] = Js[0]
        if check_lemmaB and C != G.Vset:
            k = len(S.Pi(C))
            tC = sum(t[v] for v in C) % 2
            if len(nu[C]) != 2 ** (k - 1):
                stats['lemmaB_ok'] = False
            else:
                for T in nu[C]:
                    if sum(val(q, memo) for q in T) % 2 != tC:
                        stats['lemmaB_ok'] = False
                        break
    top = nu[G.Vset]
    accept = len(top) > 0
    return accept, nu, stats


# ---------------------------------------------------------------- automorphisms
def automorphisms(G, cap=None, time_cap=120.0):
    V = G.V
    order = []
    seen = set()
    for s in V:
        if s in seen:
            continue
        seen.add(s); q = [s]
        while q:
            x = q.pop(0); order.append(x)
            for y in sorted(G.adj[x], key=repr):
                if y not in seen:
                    seen.add(y); q.append(y)
    pos = {v: i for i, v in enumerate(order)}
    par = {}
    for v in order[1:]:
        ps = [u for u in G.adj[v] if pos[u] < pos[v]]
        par[v] = min(ps, key=lambda u: pos[u])
    earlier_adj = {v: [u for u in G.adj[v] if pos[u] < pos[v]] for v in order}
    earlier_non = {v: [u for u in order[:pos[v]] if u not in G.adj[v]] for v in order}
    out = []
    t0 = time.time()
    img = {}
    used = set()

    def rec(i):
        if cap and len(out) >= cap:
            return
        if time.time() - t0 > time_cap:
            raise TimeoutError
        if i == len(order):
            out.append(dict(img)); return
        v = order[i]
        cands = V if i == 0 else G.adj[img[par[v]]]
        for w in cands:
            if w in used or G.deg(w) != G.deg(v):
                continue
            if any(img[u] not in G.adj[w] for u in earlier_adj[v]):
                continue
            if any(img[u] in G.adj[w] for u in earlier_non[v]):
                continue
            img[v] = w; used.add(w)
            rec(i + 1)
            del img[v]; used.discard(w)

    sys.setrecursionlimit(10000)
    rec(0)
    return out


def invariance(S, auts):
    """Is (F, label partition, Sigma) invariant under every automorphism given?"""
    G = S.G
    lp = defaultdict(set)
    for e in G.E:
        lp[S.lab[e]].add(e)
    LP = {fs(s) for s in lp.values()}
    sigset = {(C, sp) for C in S.F for sp in S.Sig[C]}
    bad = {'F': 0, 'labels': 0, 'Sigma': 0}
    for g in auts:
        mv = lambda C: fs(g[v] for v in C)
        me = lambda e: fs(g[v] for v in e)
        if any(mv(C) not in S.F for C in S.F):
            bad['F'] += 1
        if any(fs(me(e) for e in cls) not in LP for cls in LP):
            bad['labels'] += 1
        if any((mv(C), fs(mv(H) for H in sp)) not in sigset for (C, sp) in sigset):
            bad['Sigma'] += 1
    return bad


# ---------------------------------------------------------------- families
def connected_sets_factor(G):
    """Regions: connected vertex sets; splits: 2-partitions into connected parts; labels: edges."""
    def connected(C):
        C = set(C)
        if not C:
            return False
        s = next(iter(C)); seen = {s}; st = [s]
        while st:
            x = st.pop()
            for y in G.adj[x]:
                if y in C and y not in seen:
                    seen.add(y); st.append(y)
        return len(seen) == len(C)
    F = [fs(c) for r in range(1, len(G.V) + 1) for c in itertools.combinations(G.V, r) if connected(c)]
    Fs = set(F)
    Sig = {}
    for C in F:
        sps = set()
        L = sorted(C, key=repr)
        first = L[0]
        for r in range(1, len(L)):
            for X in itertools.combinations(L, r):
                if first not in X:
                    continue
                X = fs(X); Y = C - X
                if X in Fs and Y in Fs:
                    sps.add(fs([X, Y]))
        Sig[C] = sps
    lab = {e: e for e in G.E}
    return G, lab, F, Sig


def product(factors):
    """Product system of the note's product lemma. factors: list of (G, lab, F, Sig)."""
    k = len(factors)
    Vs = list(itertools.product(*[f[0].V for f in factors]))
    E = []
    lab = {}
    for x in Vs:
        for i, (Gi, li, Fi, Si) in enumerate(factors):
            for y_i in Gi.adj[x[i]]:
                y = x[:i] + (y_i,) + x[i + 1:]
                e = fs([x, y])
                if e not in lab:
                    E.append(e)
                    lab[e] = (i, li[fs([x[i], y_i])])
    G = Graph(Vs, E)
    F = []
    Sig = {}
    for combo in itertools.product(*[f[2] for f in factors]):
        C = fs(itertools.product(*combo))
        F.append(C)
        sps = set()
        for i, (Gi, li, Fi, Si) in enumerate(factors):
            for sp in Si.get(combo[i], ()):
                A0, A1 = tuple(sp)
                H0 = fs(itertools.product(*(combo[:i] + (A0,) + combo[i + 1:])))
                H1 = fs(itertools.product(*(combo[:i] + (A1,) + combo[i + 1:])))
                sps.add(fs([H0, H1]))
        Sig[C] = sps
    return System(G, lab, F, Sig)


def cayley_Z2(r, S_gens, name=None):
    """Cay(Z_2^r, S) with regions = cosets of subgroups spanned by subsets of S,
    splits = two cosets of an index-2 subgroup spanned by a subset of S, labels = generators."""
    V = list(range(2 ** r))
    E = set()
    lab = {}
    for x in V:
        for g in S_gens:
            e = fs([x, x ^ g])
            E.add(e); lab[e] = g
    G = Graph(V, E)

    def span(T):
        H = {0}
        for g in T:
            H |= {h ^ g for h in H}
        return fs(H)
    subs = {}
    for m in range(len(S_gens) + 1):
        for T in itertools.combinations(S_gens, m):
            H = span(T)
            subs[H] = True
    subs = list(subs)
    F = set(); Sig = defaultdict(set)
    for H in subs:
        for x in V:
            F.add(fs(x ^ h for h in H))
    for H in subs:
        for K in subs:
            if K < H and 2 * len(K) == len(H):
                for x in V:
                    C = fs(x ^ h for h in H)
                    K0 = fs(x ^ h for h in K)
                    Sig[C].add(fs([K0, C - K0]))
    return System(G, lab, F, Sig)


def johnson_slices(n, k):
    """J(n,k) (or any graph on k-subsets with swap labels) with the slice family of A-09 §4."""
    V = [fs(x) for x in itertools.combinations(range(n), k)]
    E = []; lab = {}
    for x, y in itertools.combinations(V, 2):
        if len(x & y) == k - 1:
            e = fs([x, y]); E.append(e); lab[e] = fs(x ^ y)
    G = Graph(V, E)
    F = set(); Sig = defaultdict(set)

    def slice_(F1, D):
        return fs(x for x in V if F1 <= x <= (F1 | D))
    for assign in itertools.product((0, 1, 2), repeat=n):  # 0: F0, 1: F1, 2: D
        F1 = fs(i for i in range(n) if assign[i] == 1)
        D = fs(i for i in range(n) if assign[i] == 2)
        C = slice_(F1, D)
        if not C:
            continue
        F.add(C)
        for c in D:
            H1 = slice_(F1 | {c}, D - {c}); H0 = slice_(F1, D - {c})
            if H1 and H0:
                Sig[C].add(fs([H0, H1]))
    return System(G, lab, F, Sig)


def kneser_slices(n, k):
    """Kneser K(n,k) (disjointness), swap-free labels are not defined; we use the slice regions
    only to test (A0) as the note does for odd graphs."""
    V = [fs(x) for x in itertools.combinations(range(n), k)]
    E = [fs([x, y]) for x, y in itertools.combinations(V, 2) if not (x & y)]
    G = Graph(V, E)
    lab = {e: e for e in E}
    F = set(); Sig = defaultdict(set)

    def slice_(F1, D):
        return fs(x for x in V if F1 <= x <= (F1 | D))
    for assign in itertools.product((0, 1, 2), repeat=n):
        F1 = fs(i for i in range(n) if assign[i] == 1)
        D = fs(i for i in range(n) if assign[i] == 2)
        C = slice_(F1, D)
        if not C:
            continue
        F.add(C)
        for c in D:
            H1 = slice_(F1 | {c}, D - {c}); H0 = slice_(F1, D - {c})
            if H1 and H0:
                Sig[C].add(fs([H0, H1]))
    return System(G, lab, F, Sig)


def path_graph(m):
    return Graph(range(m), [(i, i + 1) for i in range(m - 1)])


def cycle_graph(m):
    return Graph(range(m), [(i, (i + 1) % m) for i in range(m)])


def complete_graph(m):
    return Graph(range(m), list(itertools.combinations(range(m), 2)))


# ---------------------------------------------------------------- driver
def g0(G):
    md = min(G.deg(v) for v in G.V)
    return md >= 3 and (G.triangle_free() or md >= 4)


def run_instance(name, S, charges='random', ncharges=6, seed=1, aut=True, aut_time=120.0):
    t0 = time.time()
    G = S.G
    N = G.N_cfi()
    import math
    print(f"== {name}: |V|={len(G.V)} |E|={len(G.E)} degrees={sorted({G.deg(v) for v in G.V})} "
          f"N={N} log2N={math.log2(N):.2f} (G0)={g0(G)}")
    ax = check_axioms(S)
    print("   axioms: " + "; ".join(f"{k}={v}" for k, v in ax.items()))
    maxPi = max(len(S.Pi(C)) for C in S.F)
    nsig = sum(len(S.Sig[C]) for C in S.F)
    nsigb = sum(len(S.SigB[b]) for b in S.blocks)
    print(f"   regions={len(S.F)} region-splits={nsig} blocks={len(S.blocks)} block-splits={nsigb} "
          f"max|Pi(C)|={maxPi} max|Pi|/log2N={maxPi / math.log2(N):.2f}")
    if not (ax['A0'] and ax['A1'] and ax['A2'] and ax['halves are blocks']):
        print("   axioms fail; scheme not run")
        return
    pts, pb, sd, pst = build_points(S)
    memo = {}
    parity_ok = True
    for b, P in pts.items():
        if len(P) != 2:
            parity_ok = False; continue
        try:
            vs = sorted(val(p, memo) for p in P)
            if vs != [0, 1]:
                parity_ok = False
        except AssertionError:
            parity_ok = False
    print(f"   points: two classes per block={pst['gluing_two_classes']} one element per split="
          f"{pst['one_per_split']} split elements distinct={pst['split_elements_distinct']} "
          f"TheUnique failures in refine={pst['TheUnique_fail']} points have parities 0,1={parity_ok}")
    if not (pst['gluing_two_classes'] and parity_ok):
        print("   gluing fails; scheme not run")
        return
    rng = random.Random(seed)
    V = G.V
    if charges == 'all':
        tlist = [dict(zip(V, bits)) for bits in itertools.product((0, 1), repeat=len(V))]
    else:
        tlist = []
        for i in range(ncharges):
            t = {v: rng.randint(0, 1) for v in V}
            if (sum(t.values()) % 2) != (i % 2):
                t[V[0]] ^= 1
            tlist.append(t)
    correct = 0; tu = True; lb = True; jp = 0
    for j, t in enumerate(tlist):
        acc, nu, st = run_scheme(S, pts, pb, t, check_lemmaB=True)
        even = (sum(t.values()) % 2 == 0)
        if acc == even and ((not even) or nu[G.Vset] == fs([fs()])):
            correct += 1
        tu &= st['TheUnique_ok']; lb &= st['lemmaB_ok']; jp = st['join_pairs']
    print(f"   charges={len(tlist)} correct={correct}/{len(tlist)} TheUnique over splits ok={tu} "
          f"Lemma B ok={lb} join pairs (last charge)={jp}")
    if aut:
        try:
            ta = time.time()
            auts = automorphisms(G, time_cap=aut_time)
            bad = invariance(S, auts)
            print(f"   |Aut(G)|={len(auts)} (enumerated in {time.time() - ta:.1f}s); automorphisms that do not "
                  f"preserve: F {bad['F']}, label partition {bad['labels']}, Sigma {bad['Sigma']}")
        except TimeoutError:
            print("   Aut(G): enumeration over time cap, invariance not tested")
    print(f"   [{time.time() - t0:.1f}s]")
    sys.stdout.flush()


def main():
    print("A-09 audit 1: independent generic scheme")
    K = lambda q: connected_sets_factor(complete_graph(q))
    Cy = lambda m: connected_sets_factor(cycle_graph(m))
    P = lambda m: connected_sets_factor(path_graph(m))
    # sanity
    run_instance("Q_3 = K_2^3 (subcubes)", product([K(2)] * 3), charges='all')
    run_instance("Q_4 = K_2^4 (subcubes)", product([K(2)] * 4), ncharges=8)
    # Hamming
    run_instance("H(2,3) = K_3 x K_3", product([K(3)] * 2), charges='all')
    run_instance("H(3,3) = K_3^3 = C_3^3", product([K(3)] * 3), ncharges=6, aut_time=300)
    run_instance("H(2,4) = K_4 x K_4 [not run by the builder]", product([K(4)] * 2), ncharges=6)
    # tori
    run_instance("torus C_4 x C_4 with arcs (= Q_4 as a graph)", product([Cy(4)] * 2), ncharges=8)
    run_instance("torus C_5 x C_5 with arcs", product([Cy(5)] * 2), ncharges=6)
    run_instance("torus C_5 x C_6 with arcs [not run by the builder]", product([Cy(5), Cy(6)]), ncharges=6)
    # grid
    run_instance("grid P_3^3 with intervals [not run by the builder]", product([P(3)] * 3), ncharges=6)
    # mixed products, non-prime factor
    run_instance("K_3 x C_4 with arcs (C_4 = K_2 x K_2 is not prime)", product([K(3), Cy(4)]), ncharges=6)
    # folded cubes
    run_instance("FQ_4 = Cay(Z_2^3, e1,e2,e3,111) = K_{4,4}, coset system", cayley_Z2(3, [1, 2, 4, 7]), ncharges=8)
    run_instance("FQ_5 = Cay(Z_2^4, e1..e4,1111), coset system", cayley_Z2(4, [1, 2, 4, 8, 15]), ncharges=8)
    run_instance("FQ_6 = Cay(Z_2^5, e1..e5,11111), coset system [not run by the builder]",
                 cayley_Z2(5, [1, 2, 4, 8, 16, 31]), ncharges=4, aut_time=600)
    # halved cube 1/2 Q_5: even vectors of Z_2^5, drop the last coordinate
    gens = []
    for i, j in itertools.combinations(range(5), 2):
        v = (1 << i) | (1 << j)
        gens.append(v & 0b1111)
    run_instance("halved cube 1/2 Q_5, coset system", cayley_Z2(4, gens), ncharges=4)
    # Johnson slices
    run_instance("Johnson J(5,2) = T(5), slice family [not run by the builder]", johnson_slices(5, 2), ncharges=6)
    run_instance("Johnson J(6,3), slice family [not run by the builder]", johnson_slices(6, 3), ncharges=4)
    # odd graph O_3 = Petersen = K(5,2), slice regions: (A0) expected to fail
    run_instance("odd graph O_3 = K(5,2) (Petersen), slice regions", kneser_slices(5, 2), aut=False)


if __name__ == '__main__':
    main()
