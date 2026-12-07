#!/usr/bin/env python3
"""Audit of T-08 (first audit): independent checks of Lemma A
(journal Lemma 4.2 of Gurevich-Shelah, read on the segment hypergraph).

Written by the auditor without the builder's code. Standard library only.
Run: python3 -I checks/audit_T-08_independent.py > checks/audit_T-08_independent.log

Parts
  A  Hypergraph lemmas by brute force: Lemma 2.4.1 bound, Theorem 2.4.1
     (p < k, unique witnesses) on random k-meager hypergraphs; the same
     tests on (k-1)-meager, non-k-meager hypergraphs must be able to fail.
  B  Key Lemma 5.1 (Duplicator step) with safety decided LITERALLY:
     a map is safe iff some regular map on the closure of its domain
     (all 2^#segments flips enumerated) is a partial isomorphism, checked
     on all pairs and T-triples. No parity criterion is used.
  C  Exact C^k-equivalence of the two feet of a segment: oblivious k-dim
     refinement of k-tuples (atomic types, then for each position i the
     multiset of colours over the i-th coordinate), to the stable partition.
     Feet a, b are compared on (a,...,a) and (b,...,b).
     Rigidity (no automorphism exchanges the feet) is decided exactly:
     every automorphism of a 2-multipede is (pi, x) with pi in Aut(H) and
     theta(s,b) = (pi s, b + x_s); it preserves T iff
     c_h + sum_{t in h} x_t = c_{pi h} for every segment hyperedge h.
     Aut(H) is enumerated by backtracking; the linear system is solved
     over F_2. Cross-checked on small cases by a generic backtracking
     search for an automorphism with (s,0) -> (s,1).

Small cases decide nothing in general.
"""
import itertools
import random
import sys
import time
import functools

print = functools.partial(print, flush=True)
SEED = 7120
T0 = time.time()


# ----------------------------------------------------------------- hypergraphs
def closure(edges_at, X):
    """Least closed set containing X (attraction: {x1,x2,y} hyperedge, x1,x2 in set)."""
    Z = set(X)
    changed = True
    while changed:
        changed = False
        for x in list(Z):
            for h in edges_at.get(x, ()):
                out = [v for v in h if v not in Z]
                if len(out) == 1:
                    Z.add(out[0])
                    changed = True
    return Z


def chain(edges_at, Y, rng=None):
    """Attraction chain from Y: list of (z_j, Z_{j-1} as frozenset)."""
    Z = set(Y)
    out = []
    while True:
        cands = set()
        for x in Z:
            for h in edges_at.get(x, ()):
                o = [v for v in h if v not in Z]
                if len(o) == 1:
                    cands.add(o[0])
        if not cands:
            return out, Z
        z = sorted(cands)[0] if rng is None else rng.choice(sorted(cands))
        out.append((z, frozenset(Z)))
        Z.add(z)


def min_dense(n, edges, cap):
    """Least size of a nonempty dense set (|X| <= 2[X]) with size <= cap, else None.
    Minimal dense sets are unions of the hyperedges they contain, so it is enough
    to search vertex sets; done by brute force over vertex subsets."""
    masks = [sum(1 << v for v in h) for h in edges]
    for s in range(3, cap + 1):
        for X in itertools.combinations(range(n), s):
            m = 0
            for v in X:
                m |= 1 << v
            w = 0
            for hm in masks:
                if hm & m == hm:
                    w += 1
            if s <= 2 * w:
                return s
    return None


def meagerness(n, edges, cap=None):
    """Largest l with H l-meager, capped: returns l or '>=cap' marker."""
    if cap is None:
        cap = n
    d = min_dense(n, edges, cap)
    if d is None:
        return (cap - 1) // 2 if cap < n else 10 ** 9, d
    return (d - 1) // 2, d


def gauss_solve(rows, n):
    """rows: list of (mask, rhs). Return a solution mask or None."""
    piv = {}
    for m, r in rows:
        for p, (pm, pr) in piv.items():
            if m >> p & 1:
                m ^= pm
                r ^= pr
        if m == 0:
            if r:
                return None
            continue
        p = m.bit_length() - 1
        for q in list(piv):
            qm, qr = piv[q]
            if qm >> p & 1:
                piv[q] = (qm ^ m, qr ^ r)
        piv[p] = (m, r)
    x = 0
    for p, (m, r) in piv.items():
        if r:
            x |= 1 << p
    return x


def hyper_auts(n, edges):
    """All automorphisms of the hypergraph (as tuples), by backtracking."""
    E = set(frozenset(h) for h in edges)
    at = {v: [h for h in E if v in h] for v in range(n)}
    deg = [len(at[v]) for v in range(n)]
    # BFS order for pruning
    order, seen = [], set()
    for st in range(n):
        if st in seen:
            continue
        q = [st]
        seen.add(st)
        while q:
            v = q.pop(0)
            order.append(v)
            for h in at[v]:
                for w in h:
                    if w not in seen:
                        seen.add(w)
                        q.append(w)
    res = []
    pi = {}
    used = set()

    def bt(i):
        if i == n:
            res.append(tuple(pi[v] for v in range(n)))
            return
        v = order[i]
        for w in range(n):
            if w in used or deg[w] != deg[v]:
                continue
            pi[v] = w
            ok = True
            for h in at[v]:
                if all(x in pi for x in h):
                    if frozenset(pi[x] for x in h) not in E:
                        ok = False
                        break
            if ok:
                used.add(w)
                bt(i + 1)
                used.discard(w)
            del pi[v]

    bt(0)
    return res


# ----------------------------------------------------------------- multipedes
class MP:
    """2-multipede over hypergraph (n, edges) with twist c_h:
    segments 0..n-1, feet n+2s+b, positive slaves of h = bit sum == c_h."""

    def __init__(self, n, edges, twist=None):
        self.n = n
        self.edges = [frozenset(h) for h in edges]
        self.c = dict(twist) if twist else {h: 0 for h in self.edges}
        self.N = 3 * n
        self.E = set()
        for s in range(n):
            self.E.add((n + 2 * s, s))
            self.E.add((n + 2 * s + 1, s))
        self.T = set(self.edges)
        for h in self.edges:
            hs = sorted(h)
            for bits in itertools.product((0, 1), repeat=3):
                if sum(bits) % 2 == self.c[h]:
                    self.T.add(frozenset(n + 2 * s + b for s, b in zip(hs, bits)))
        self.edges_at = {}
        for h in self.edges:
            for v in h:
                self.edges_at.setdefault(v, []).append(h)

    def seg(self, x):
        return x if x < self.n else (x - self.n) // 2

    def isfoot(self, x):
        return x >= self.n

    def feet(self, s):
        return (self.n + 2 * s, self.n + 2 * s + 1)

    def Tr(self, u, v, w):
        return len({u, v, w}) == 3 and frozenset((u, v, w)) in self.T

    def check_axioms(self):
        """Journal Defs 4.1-4.3, literally."""
        N = self.N
        D = {u for u, v in self.E}
        R = {v for u, v in self.E}
        assert D.isdisjoint(R) and D | R == set(range(N))
        for u in D:
            assert sum(1 for a, b in self.E if a == u) == 1
        for v in R:
            assert sum(1 for a, b in self.E if b == v) == 2
        S = {u: v for u, v in self.E}
        for h in self.T:
            kinds = {x in D for x in h}
            assert len(kinds) == 1
            if True in kinds:
                assert frozenset(S[x] for x in h) in self.T and len({S[x] for x in h}) == 3
        for X in self.edges:
            xs = sorted(X)
            slaves = [frozenset(p) for p in itertools.product(*[self.feet(s) for s in xs])]
            pos = [A for A in slaves if A in self.T]
            assert len(pos) == 4
            # equivalent: identical or obtained by permuting the feet of two segments
            for A, B in itertools.combinations(pos, 2):
                diff = sum(1 for s in xs if (set(self.feet(s)) & A) != (set(self.feet(s)) & B))
                assert diff == 2
        return True


def mp_auts_exchanging(mp, s, hauts):
    """Is there an automorphism of mp exchanging the feet of s? Uses the (pi,x) form."""
    n = mp.n
    for pi in hauts:
        if pi[s] != s:
            continue
        rows = []
        for h in mp.edges:
            m = 0
            for t in h:
                m |= 1 << t
            ph = frozenset(pi[t] for t in h)
            rows.append((m, mp.c[h] ^ mp.c[ph]))
        rows.append((1 << s, 1))
        x = gauss_solve(rows, n)
        if x is not None:
            return (pi, x)
    return None


def apply_aut(mp, pi, x):
    n = mp.n
    th = {}
    for s in range(n):
        th[s] = pi[s]
        for b in (0, 1):
            th[n + 2 * s + b] = n + 2 * pi[s] + (b ^ (x >> s & 1))
    return th


def is_automorphism(mp, th):
    if sorted(th.values()) != list(range(mp.N)):
        return False
    for (u, v) in mp.E:
        if (th[u], th[v]) not in mp.E:
            return False
    for A in mp.T:
        if frozenset(th[a] for a in A) not in mp.T:
            return False
    return True


def generic_aut_search(mp, a, b, limit=10 ** 7):
    """Generic backtracking: automorphism with a -> b? Returns True/False/None(limit)."""
    N = mp.N
    nb = {x: set() for x in range(N)}
    for u, v in mp.E:
        nb[u].add(v)
        nb[v].add(u)
    tri_at = {x: [] for x in range(N)}
    for A in mp.T:
        for x in A:
            tri_at[x].append(A)
            for y in A:
                if y != x:
                    nb[x].add(y)
    order, seen = [], {a}
    q = [a]
    while q:
        v = q.pop(0)
        order.append(v)
        for w in sorted(nb[v]):
            if w not in seen:
                seen.add(w)
                q.append(w)
    for v in range(N):
        if v not in seen:
            order.append(v)
    isf = [mp.isfoot(x) for x in range(N)]
    th = {}
    used = set()
    cnt = [0]

    def ok(v):
        w = th[v]
        for u in th:
            if ((u, v) in mp.E) != ((th[u], w) in mp.E):
                return False
            if ((v, u) in mp.E) != ((w, th[u]) in mp.E):
                return False
        for A in tri_at[v]:
            if all(y in th for y in A):
                if frozenset(th[y] for y in A) not in mp.T:
                    return False
        # reflect T: every T-triple through w among images must come from a T-triple
        inv = {th[u]: u for u in th}
        for A in tri_at[w]:
            if all(y in inv for y in A):
                if frozenset(inv[y] for y in A) not in mp.T:
                    return False
        return True

    def bt(i):
        cnt[0] += 1
        if cnt[0] > limit:
            raise TimeoutError
        if i == N:
            return True
        v = order[i]
        cands = [b] if i == 0 else range(N)
        for w in cands:
            if w in used or isf[w] != isf[v]:
                continue
            th[v] = w
            if ok(v):
                used.add(w)
                if bt(i + 1):
                    return True
                used.discard(w)
            del th[v]
        return False

    try:
        return bt(0)
    except TimeoutError:
        return None


# ----------------------------------------------------- exact C^k refinement
def ck_refine(N, k, E, T, max_rounds=60):
    """Stable oblivious k-dim refinement. Returns (colour list over N^k, rounds, classes)."""
    Eb = [[1 if (u, v) in E else 0 for v in range(N)] for u in range(N)]
    Ts = T

    def tri_code(a, b, c):
        return (a == b, a == c, b == c,
                Eb[a][b], Eb[b][a], Eb[a][c], Eb[c][a], Eb[b][c], Eb[c][b],
                Eb[a][a], Eb[b][b], Eb[c][c],
                1 if (len({a, b, c}) == 3 and frozenset((a, b, c)) in Ts) else 0)

    if k == 2:
        d = {}
        C = []
        for a in range(N):
            for b in range(N):
                key = (a == b, Eb[a][b], Eb[b][a], Eb[a][a], Eb[b][b])
                C.append(d.setdefault(key, len(d)))
    else:
        d3 = {}
        A3 = []
        for a in range(N):
            for b in range(N):
                for c in range(N):
                    A3.append(d3.setdefault(tri_code(a, b, c), len(d3)))
        if k == 3:
            C = A3
        else:
            pos_triples = list(itertools.combinations(range(k), 3))
            d = {}
            C = []
            N2 = N * N
            for t in itertools.product(range(N), repeat=k):
                key = tuple(A3[t[i] * N2 + t[j] * N + t[l]] for (i, j, l) in pos_triples)
                C.append(d.setdefault(key, len(d)))
    size = N ** k
    ncls = len(set(C))
    rounds = 0
    while rounds < max_rounds:
        rounds += 1
        Fs = []
        for i in range(k):
            s = N ** (k - 1 - i)
            block = s * N
            F = [0] * size
            d = {}
            for hi in range(0, size, block):
                for lo in range(s):
                    r = hi + lo
                    key = tuple(sorted(C[r:r + block:s]))
                    fid = d.get(key)
                    if fid is None:
                        fid = len(d)
                        d[key] = fid
                    F[r:r + block:s] = [fid] * N
            Fs.append(F)
        d = {}
        C = [d.setdefault(key, len(d)) for key in zip(C, *Fs)]
        del Fs
        if len(d) == ncls:
            break
        ncls = len(d)
    return C, rounds, ncls


def diag_index(N, k, a):
    return sum(a * N ** i for i in range(k))


def feet_separated(mp, k, segs=None):
    C, rounds, ncls = ck_refine(mp.N, k, mp.E, mp.T)
    if segs is None:
        segs = range(mp.n)
    sep = []
    for s in segs:
        a, b = mp.feet(s)
        if C[diag_index(mp.N, k, a)] != C[diag_index(mp.N, k, b)]:
            sep.append(s)
    return sep, rounds, ncls


# --------------------------------------------- literal safety and Lemma 5.1
class Safety:
    def __init__(self, mp):
        self.mp = mp

    def repl(self, D):
        mp = self.mp
        segs = {mp.seg(x) for x in D}
        return segs, set(segs) | {f for s in segs for f in mp.feet(s)}

    def clos(self, D):
        mp = self.mp
        segs = closure(mp.edges_at, {mp.seg(x) for x in D})
        return segs, set(segs) | {f for s in segs for f in mp.feet(s)}

    def is_pa(self, g):
        """Literal partial isomorphism M -> M on the finite map g (dict)."""
        mp = self.mp
        dom = list(g)
        if len(set(g.values())) != len(dom):
            return False
        for u in dom:
            for v in dom:
                if ((u, v) in mp.E) != ((g[u], g[v]) in mp.E):
                    return False
        for u, v, w in itertools.combinations(dom, 3):
            if mp.Tr(u, v, w) != mp.Tr(g[u], g[v], g[w]):
                return False
        return True

    def regular_maps_on(self, segs, dom, eta):
        """All regular maps on dom (replete, segment set segs) extending eta that are
        literal partial isomorphisms. dom is replete, so a regular map on it is a
        permutation of it; T-preservation is checked on all T-triples inside dom, and
        reflection follows because the map permutes the 3-subsets of dom."""
        mp = self.mp
        segs = sorted(segs)
        dset = set(dom)
        tin = [A for A in mp.T if A <= dset]
        out = []
        for bits in itertools.product((0, 1), repeat=len(segs)):
            g = {}
            for s, bt in zip(segs, bits):
                g[s] = s
                f0, f1 = mp.feet(s)
                g[f0], g[f1] = (f1, f0) if bt else (f0, f1)
            if any(g[x] != y for x, y in eta.items()):
                continue
            ok = True
            for (u, v) in mp.E:
                if u in dset and v in dset and (g[u], g[v]) not in mp.E:
                    ok = False
                    break
            if ok:
                for A in tin:
                    if frozenset(g[a] for a in A) not in mp.T:
                        ok = False
                        break
            if ok:
                out.append(g)
        return out

    def safe(self, eta):
        if not self.is_pa(eta):
            return False
        # regular?
        mp = self.mp
        for x, y in eta.items():
            if mp.isfoot(x) != mp.isfoot(y) or mp.seg(x) != mp.seg(y):
                return False
            if not mp.isfoot(x) and x != y:
                return False
        segs, cl = self.clos(eta.keys())
        return len(self.regular_maps_on(segs, cl, eta)) > 0

    def lemma51(self, eta):
        """Returns (n_gamma, failures list). eta must be safe."""
        mp = self.mp
        fails = []
        segs, cl = self.clos(eta.keys())
        gammas = self.regular_maps_on(segs, cl, eta)
        rsegs, X = self.repl(eta.keys())
        for gam in gammas:
            alpha = {x: gam[x] for x in X}
            # Claim 4.1, literally: exactly one regular extension of alpha to the closure
            ext = self.regular_maps_on(segs, cl, alpha)
            if len(ext) != 1:
                fails.append(('claim41', len(ext)))
            f = {y: (gam[y] if y in cl else y) for y in range(mp.N)}
            if sorted(f.values()) != list(range(mp.N)):
                fails.append(('not bijection',))
                continue
            for y in range(mp.N):
                if y in eta and eta[y] != f[y]:
                    fails.append(('not function', y))
                    continue
                ey = dict(eta)
                ey[y] = f[y]
                if not self.safe(ey):
                    fails.append(('unsafe', y))
        return len(gammas), fails


def all_regular_maps(mp, size, rng=None, sample=None):
    """Regular partial maps with exactly `size` domain elements (all, or a sample)."""
    N = mp.N
    if sample is None:
        for D in itertools.combinations(range(N), size):
            choices = [((x,) if not mp.isfoot(x) else mp.feet(mp.seg(x))) for x in D]
            for img in itertools.product(*choices):
                yield dict(zip(D, img))
    else:
        for _ in range(sample):
            D = rng.sample(range(N), size)
            yield {x: (x if not mp.isfoot(x) else rng.choice(mp.feet(mp.seg(x)))) for x in D}


# -------------------------------------------------------------- constructions
def graph_hyper(V, Eg, half):
    """Graph with every vertex of degree 3 (counting half-edges) -> hypergraph:
    segments = edges and half-edges, hyperedges = the 3 segments at a vertex."""
    segs = []
    at = {v: [] for v in V}
    for (u, v) in Eg:
        i = len(segs)
        segs.append((u, v))
        at[u].append(i)
        at[v].append(i)
    for u in half:
        i = len(segs)
        segs.append((u,))
        at[u].append(i)
    for v in V:
        assert len(at[v]) == 3, (v, at[v])
    return len(segs), [frozenset(at[v]) for v in V]


def subdivide_with_half(V, Eg, e):
    """Subdivide edge e=(u,v) by a new vertex w and put a half-edge at w."""
    u, v = e
    w = max(V) + 1
    Eg2 = [x for x in Eg if x != e and x != (v, u)] + [(u, w), (w, v)]
    return V + [w], Eg2, [w]


def K33():
    V = list(range(6))
    return V, [(i, j) for i in range(3) for j in range(3, 6)]


def K4():
    V = list(range(4))
    return V, list(itertools.combinations(V, 2))


def prism():
    V = list(range(6))
    return V, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]


def cube():
    V = list(range(8))
    return V, [(a, b) for a in V for b in V if a < b and bin(a ^ b).count('1') == 1]


def petersen():
    V = list(range(10))
    Eg = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] \
        + [(i, i + 5) for i in range(5)]
    return V, [tuple(sorted(e)) for e in Eg]


def girth(V, Eg):
    adj = {v: set() for v in V}
    for u, v in Eg:
        adj[u].add(v)
        adj[v].add(u)
    best = 10 ** 9
    for s in V:
        dist = {s: 0}
        par = {s: None}
        q = [s]
        while q:
            x = q.pop(0)
            for y in adj[x]:
                if y not in dist:
                    dist[y] = dist[x] + 1
                    par[y] = x
                    q.append(y)
                elif par[x] != y:
                    best = min(best, dist[x] + dist[y] + 1)
    return best


def random_linear_tf(n, m, rng, tries=2000, triangle_free=True):
    """Random linear 3-uniform hypergraph, optionally with no Berge triangle."""
    E = []
    for _ in range(tries):
        if len(E) >= m:
            break
        h = frozenset(rng.sample(range(n), 3))
        if h in E:
            continue
        if any(len(h & g) >= 2 for g in E):
            continue
        E2 = E + [h]
        if triangle_free and min_dense(n, E2, 6) is not None:
            continue
        E = E2
    return E


def rigid_std(n, edges):
    """Segments s with e_s in the row space of A_H (standard form: feet not exchangeable)."""
    rows = []
    res = []
    for s in range(n):
        # e_s in rowspace iff the system sum_h y_h [s' in h] = [s'==s] is solvable in y
        m_rows = []
        for t in range(n):
            mask = 0
            for i, h in enumerate(edges):
                if t in h:
                    mask |= 1 << i
            m_rows.append((mask, 1 if t == s else 0))
        if gauss_solve(m_rows, len(edges)) is not None:
            res.append(s)
    return res


# ======================================================================= main
def main():
    rng = random.Random(SEED)
    print("Audit T-08: independent checks, seed", SEED, "python", sys.version.split()[0])
    fails_pos = 0

    # ------------------------------------------------------------ sanity of C^k
    print("\n== Sanity of the refinement: graph C6 + C3 + C3 (one structure) ==")
    V = list(range(12))
    Eg = [(i, (i + 1) % 6) for i in range(6)] + [(6, 7), (7, 8), (6, 8), (9, 10), (10, 11), (9, 11)]
    Es = set()
    for u, v in Eg:
        Es.add((u, v))
        Es.add((v, u))
    for k in (2, 3):
        C, r, nc = ck_refine(12, k, Es, set())
        sep = C[diag_index(12, k, 0)] != C[diag_index(12, k, 6)]
        print(f"  k={k}: C6-vertex vs C3-vertex separated: {sep} (expected {k == 3}); rounds {r}, classes {nc}")
        if sep != (k == 3):
            fails_pos += 1

    # ------------------------------------------------------------ Part A
    print("\n== Part A: hypergraph lemmas by brute force ==")
    for (k, trials) in ((3, 60), (4, 40)):
        okA = 0
        badA = 0
        teeth = 0
        tested_teeth = 0
        teeth_km1 = [0, 0, 0]  # hypergraphs with meagerness exactly k-1: count, tests, failures
        for tr in range(trials):
            n = rng.randint(9, 14)
            E = random_linear_tf(n, rng.randint(4, 9), rng, triangle_free=rng.random() < 0.6)
            l, d = meagerness(n, E, cap=min(n, 2 * k + 2))
            at = {}
            for h in E:
                for v in h:
                    at.setdefault(v, []).append(h)
            viol = 0
            if l == k - 1:
                teeth_km1[0] += 1
            for sz in range(0, k):
                for X in itertools.combinations(range(n), sz):
                    clX = closure(at, X)
                    if sz >= 1 and l >= sz and not len(clX) < 2 * sz:
                        viol += 1  # Lemma 2.4.1 with l
                    for z0 in range(n):
                        if z0 in clX:
                            continue
                        Y = clX | {z0}
                        for rr in (None, rng):
                            ch, Z = chain(at, Y, rr)
                            if Z != closure(at, set(X) | {z0}):
                                viol += 1
                            p = len(ch)
                            uniq = True
                            for z, Zp in ch:
                                wit = [h for h in E if z in h and len(h - {z}) == 2 and (h - {z}) <= Zp]
                                if len(wit) != 1:
                                    uniq = False
                            if l >= k:
                                if not (p < k and uniq):
                                    viol += 1
                            else:
                                tested_teeth += 1
                                if l == k - 1:
                                    teeth_km1[1] += 1
                                if not (p < k and uniq):
                                    teeth += 1
                                    if l == k - 1:
                                        teeth_km1[2] += 1
            if l >= k:
                if viol:
                    badA += 1
                else:
                    okA += 1
        print(f"  k={k}: {okA + badA} random hypergraphs with meagerness >= k: violations in {badA}; "
              f"{tested_teeth} (X,z0,chain) tests on non-k-meager ones, {teeth} fail p<k or uniqueness; "
              f"of these, on the {teeth_km1[0]} hypergraphs of meagerness exactly k-1: "
              f"{teeth_km1[1]} tests, {teeth_km1[2]} failures")
        fails_pos += badA

    # ------------------------------------------------------------ cases
    cases = []
    for name, G in (("K4-sub", K4()), ("prism-sub", prism()), ("K33-sub", K33()),
                    ("cube-sub", cube()), ("Petersen-sub", petersen())):
        V, Eg = G
        e = Eg[0]
        V2, Eg2, half = subdivide_with_half(list(V), list(Eg), e)
        n, edges = graph_hyper(V2, Eg2, half)
        cases.append((name, n, edges, girth(V2, Eg2)))
    # random augmentation of K33-sub and cube-sub keeping meagerness >= 3
    for base in ("K33-sub", "cube-sub"):
        nm, n, edges, g = [c for c in cases if c[0] == base][0]
        for rep in range(2):
            E = list(edges)
            added = 0
            for _ in range(400):
                h = frozenset(rng.sample(range(n), 3))
                if h in E or any(len(h & x) >= 2 for x in E):
                    continue
                if min_dense(n, E + [h], 6) is None:
                    E.append(h)
                    added += 1
                    if added >= 2:
                        break
            if added:
                cases.append((f"{base}+{added}random#{rep}", n, E, None))
    # random odd hypergraphs, small (non-meager): separation expected at k=4
    odd_cases = []
    while len(odd_cases) < 4:
        n = rng.randint(5, 7)
        E = list({frozenset(rng.sample(range(n), 3)) for _ in range(rng.randint(n, n + 2))})
        if len(rigid_std(n, E)) == n:
            odd_cases.append((f"random-odd n={n} m={len(E)}", n, E, None))
    K43 = [frozenset(c) for c in itertools.combinations(range(4), 3)]
    odd_cases.insert(0, ("K4^(3)", 4, K43, None))

    print("\n== Cases ==")
    info = {}
    for name, n, edges, g in cases + odd_cases:
        l, d = meagerness(n, edges, cap=min(n, 12))
        mp = MP(n, edges)
        mp.check_axioms()
        hauts = hyper_auts(n, edges)
        rig = [s for s in range(n) if mp_auts_exchanging(mp, s, hauts) is None]
        info[name] = (n, edges, l, hauts, rig)
        lstr = str(l) if l < 10 ** 8 else ">=cap"
        print(f"  {name}: {n} segments, {len(edges)} hyperedges, graph girth {g}, "
              f"meagerness {lstr} (least dense set size {d}), |Aut H| {len(hauts)}, rigid segments {rig}, "
              f"row-space rigid {rigid_std(n, edges)}")
        # cross-check of the (pi,x) method by a generic search on small cases
        if mp.N <= 33:
            gen = []
            for s in range(n):
                a, b = mp.feet(s)
                gen.append(generic_aut_search(mp, a, b))
            agree = all((gen[s] is False) == (s in rig) for s in range(n) if gen[s] is not None)
            print(f"     generic automorphism search agrees with (pi,x): {agree} "
                  f"(undecided {sum(1 for x in gen if x is None)})")
            if not agree:
                fails_pos += 1
        # sanity: an exchanging automorphism, when found, is literally an automorphism
        for s in range(n):
            w = mp_auts_exchanging(mp, s, hauts)
            if w is not None:
                th = apply_aut(mp, *w)
                a, b = mp.feet(s)
                if not (is_automorphism(mp, th) and th[a] == b):
                    print("     ERROR: (pi,x) automorphism fails literally", s)
                    fails_pos += 1
                break

    # ------------------------------------------------------------ Part C
    print("\n== Part C: exact C^k on the feet ==")
    plan = []
    for name, n, edges, g in cases:
        n, edges, l, hauts, rig = info[name]
        plan.append((name, 3))
        if 3 * n <= 51:
            plan.append((name, 4))
    for name, n, edges, g in odd_cases:
        plan.append((name, 3))
        plan.append((name, 4))
    for name, k in plan:
        n, edges, l, hauts, rig = info[name]
        for tw in ("standard", "twist"):
            if tw == "twist":
                if k == 4 and 3 * n > 42:
                    continue
                c = {h: rng.randint(0, 1) for h in edges}
                mp = MP(n, edges, c)
                mp.check_axioms()
                rig_t = [s for s in range(n) if mp_auts_exchanging(mp, s, hauts) is None]
            else:
                mp = MP(n, edges)
                rig_t = rig
            t1 = time.time()
            sep, rounds, ncls = feet_separated(mp, k)
            within = l >= k
            rig_sep = [s for s in rig_t if s in sep]
            nonrig_sep = [s for s in sep if s not in rig_t]
            tag = "WITHIN hypothesis" if within else f"OUTSIDE (meagerness {l} < k)"
            print(f"  {name} [{tw}] k={k} {tag}: rigid {rig_t}; feet separated for {sep}; "
                  f"rounds {rounds}, classes {ncls}, {time.time() - t1:.1f}s")
            if nonrig_sep:
                print("     ERROR: separated feet that an automorphism exchanges", nonrig_sep)
                fails_pos += 1
            if within and sep:
                print("     COUNTEREXAMPLE to Lemma A")
                fails_pos += 1

    # ------------------------------------------------------------ Part B
    print("\n== Part B: Lemma 5.1 with literal safety ==")
    bplan = [("K33-sub", 3, None), ("cube-sub", 3, 600), ("Petersen-sub", 3, 600),
             ("Petersen-sub", 4, 250), ("K33-sub+2random#0", 3, 600),
             ("K4-sub", 3, None), ("prism-sub", 3, None), ("K4^(3)", 3, None)]
    for name, k, sample in bplan:
        if name not in info:
            continue
        n, edges, l, hauts, rig = info[name]
        for tw in ("standard", "twist"):
            if tw == "twist" and sample is None and name in ("K4-sub", "prism-sub"):
                pass
            c = None if tw == "standard" else {h: rng.randint(0, 1) for h in edges}
            mp = MP(n, edges, c)
            sf = Safety(mp)
            t1 = time.time()
            tried = safe_n = 0
            nfail = 0
            kinds = {}
            for size in range(1, k):
                gen = all_regular_maps(mp, size) if sample is None else \
                    all_regular_maps(mp, size, rng, sample // (k - 1))
                for eta in gen:
                    tried += 1
                    if not sf.safe(eta):
                        continue
                    safe_n += 1
                    ng, fl = sf.lemma51(eta)
                    if fl:
                        nfail += 1
                        for f in fl:
                            kinds[f[0]] = kinds.get(f[0], 0) + 1
            within = l >= k
            tag = "WITHIN" if within else f"OUTSIDE (meagerness {l})"
            mode = "all" if sample is None else f"sample {sample}"
            print(f"  {name} [{tw}] k={k} {tag}, maps with 1..{k - 1} elements ({mode}): "
                  f"{tried} regular maps, {safe_n} safe, {nfail} with a failure {kinds}; {time.time() - t1:.1f}s")
            if within and nfail:
                fails_pos += 1

    # ------------------------------------------------------------ Part D
    print("\n== Part D: further probes ==")

    def run_case(name, n, edges, k, l, twist=False, cap_note=""):
        nonlocal fails_pos
        c = {h: rng.randint(0, 1) for h in edges} if twist else None
        mp = MP(n, edges, c)
        mp.check_axioms()
        hauts = hyper_auts(n, edges)
        rig = [s for s in range(n) if mp_auts_exchanging(mp, s, hauts) is None]
        t1 = time.time()
        sep, rounds, ncls = feet_separated(mp, k, rig)
        within = l >= k
        tag = "WITHIN" if within else f"OUTSIDE (meagerness {l} < k)"
        print(f"  {name} [{'twist' if twist else 'standard'}] k={k} {tag}{cap_note}: {n} segments, "
              f"rigid {rig}; rigid feet separated {sep}; rounds {rounds}, classes {ncls}, "
              f"{time.time() - t1:.1f}s")
        if within and sep:
            print("     COUNTEREXAMPLE to Lemma A")
            fails_pos += 1
        return sep, rig

    # D1. a 4-meager case, twisted, at k=4; and random 4-meager augmentations
    nm, n, edges, g = [c for c in cases if c[0] == "Petersen-sub"][0]
    run_case("Petersen-sub", n, edges, 4, info[nm][2], twist=True)
    for rep in range(2):
        E = list(edges)
        added = 0
        for _ in range(600):
            h = frozenset(rng.sample(range(n), 3))
            if h in E or any(len(h & x) >= 2 for x in E):
                continue
            if min_dense(n, E + [h], 8) is None:
                E.append(h)
                added += 1
                if added >= 2:
                    break
        if added:
            run_case(f"Petersen-sub+{added}random#{rep}", n, E, 4, 4, twist=bool(rep),
                     cap_note=" (no dense set of size <= 8)")

    # D2. Heawood graph (girth 6), subdivided, with a half-edge: 5-meager; k=4
    V = list(range(14))
    Eg = sorted({tuple(sorted((i, (i + 1) % 14))) for i in V} |
                {tuple(sorted((i, (i + 5) % 14))) for i in V if i % 2 == 0})
    assert len(Eg) == 21 and girth(V, Eg) == 6
    V2, Eg2, half = subdivide_with_half(V, Eg, Eg[0])
    n, edges = graph_hyper(V2, Eg2, half)
    d8 = min_dense(n, edges, 8)
    print(f"  Heawood-sub: {n} segments, {len(edges)} hyperedges, girth {girth(V2, Eg2)}, "
          f"dense set of size <= 8: {d8}")
    run_case("Heawood-sub", n, edges, 4, 4 if d8 is None else (d8 - 1) // 2,
             cap_note=" (no dense set of size <= 8)")

    # D3. random non-graph 3-meager hypergraphs with rigid segments, k=3
    cnt = 0
    tries = 0
    while cnt < 12 and tries < 3000:
        tries += 1
        n = rng.randint(9, 13)
        E = random_linear_tf(n, rng.randint(5, 10), rng, triangle_free=True)
        if any(sum(1 for h in E if v in h) == 3 for v in range(n)) and rigid_std(n, E):
            l, d = meagerness(n, E, cap=min(n, 8))
            run_case(f"random-3-meager#{cnt}", n, E, 3, l, twist=bool(cnt % 2))
            cnt += 1

    # D4. C^3 on random small hypergraphs of any meagerness (probe at k=3)
    tot = sepc = 0
    for _ in range(40):
        n = rng.randint(5, 8)
        E = list({frozenset(rng.sample(range(n), 3)) for _ in range(rng.randint(n - 1, n + 3))})
        mp = MP(n, E, {h: rng.randint(0, 1) for h in E})
        hauts = hyper_auts(n, E)
        rig = [s for s in range(n) if mp_auts_exchanging(mp, s, hauts) is None]
        if not rig:
            continue
        sep, _, _ = feet_separated(mp, 3, rig)
        tot += 1
        sepc += bool(sep)
    print(f"  C^3 on {tot} random small twisted multipedes with rigid segments (meagerness 1 or 2): "
          f"rigid feet separated in {sepc}")

    # D5. linear odd hypergraphs (2-meager) at k=3 and k=4
    found = 0
    for _ in range(20000):
        if found >= 2:
            break
        n = rng.choice((8, 9))
        E = random_linear_tf(n, n + 1, rng, tries=200, triangle_free=False)
        if len(E) >= n and len(rigid_std(n, E)) == n:
            l, d = meagerness(n, E)
            run_case(f"linear-odd n={n} m={len(E)}", n, E, 3, l)
            run_case(f"linear-odd n={n} m={len(E)}", n, E, 4, l)
            found += 1
    if not found:
        print("  no linear odd hypergraph on 8 or 9 vertices found by the random search")

    # D6. C^5 just outside, small: K4-sub (2-meager) and K4^(3)
    nm, n, edges, g = [c for c in cases if c[0] == "K4-sub"][0]
    run_case("K4-sub", n, edges, 5, info[nm][2])
    run_case("K4^(3)", 4, K43, 5, 1)

    print(f"\nFAILURES where the lemma or a sanity check applies (expected 0): {fails_pos}")
    print(f"elapsed {time.time() - T0:.1f}s")


if __name__ == "__main__":
    main()
