#!/usr/bin/env python3
"""T-08: small-case checks for Lemma 4.2 (journal form, segment-hypergraph reading).

Run: python3 -I checks/T-08_lemma42_check.py > checks/T-08_lemma42_check.log
Standard library only. Fixed seed 20261207.

Parts.
  H. Hypergraphs: meagerness by brute force over vertex sets; rigid segments
     (e_s in the row space of the incidence matrix over F_2).
  R. C^k refinement on k-tuples (k = 3, 4): the feet a=(s,0), b=(s,1) are compared
     by the stable colours of (a,...,a) and (b,...,b).
  S. The Duplicator invariant of the note (Key Lemma, note section 6): for every
     safe regular partial automorphism eta with |D(eta)| <= k-1, the map f is a
     bijection and eta + (y, f(y)) is again a safe partial automorphism, for every y.
  M. Mutation: the same tests on non-meager hypergraphs, to show they can fail.

Small cases decide nothing in general.
"""
import itertools
import random
import sys
import time
import functools

print = functools.partial(print, flush=True)

SEED = 20261207


# ---------------------------------------------------------------- hypergraphs
def edges_inside(edges, Xset):
    return sum(1 for h in edges if h <= Xset)


def min_dense_size(n, edges, maxsize):
    """Least size of a nonempty dense set (|X| <= 2[X]) of size <= maxsize, or None."""
    for s in range(1, maxsize + 1):
        for X in itertools.combinations(range(n), s):
            if s <= 2 * edges_inside(edges, frozenset(X)):
                return s
    return None


def meagerness(n, edges):
    """Largest l such that H is l-meager (no dense set of size <= 2l); capped at n//2+1."""
    d = min_dense_size(n, edges, n)
    if d is None:
        return None  # l-meager for every l
    return (d - 1) // 2


def rowspace_basis(n, edges):
    basis = {}  # pivot -> mask
    for h in edges:
        v = 0
        for x in h:
            v |= 1 << x
        for p in sorted(basis, reverse=True):
            if v >> p & 1:
                v ^= basis[p]
        if v:
            p = v.bit_length() - 1
            # keep reduced
            for q in list(basis):
                if basis[q] >> p & 1:
                    basis[q] ^= v
            basis[p] = v
    return basis


def in_rowspace(basis, v):
    for p in sorted(basis, reverse=True):
        if v >> p & 1:
            v ^= basis[p]
    return v == 0


def rigid_segments(n, edges):
    B = rowspace_basis(n, edges)
    return [s for s in range(n) if in_rowspace(B, 1 << s)]


def is_odd(n, edges):
    return len(rigid_segments(n, edges)) == n


# ---------------------------------------------------------------- multipedes
class Multipede:
    """Segments 0..n-1; feet n+2s+b. Positive slaves of h: bit sum == twist[h]."""

    def __init__(self, n, edges, twist=None):
        self.n = n
        self.edges = [frozenset(h) for h in edges]
        self.N = 3 * n
        self.twist = twist or {h: 0 for h in self.edges}
        self.seg = [None] * self.N  # S(x)
        for s in range(n):
            self.seg[s] = s
            self.seg[n + 2 * s] = s
            self.seg[n + 2 * s + 1] = s
        self.Eset = set()
        for s in range(n):
            self.Eset.add((n + 2 * s, s))
            self.Eset.add((n + 2 * s + 1, s))
        self.T = set(self.edges)
        self.pos = {}  # h -> set of positive slaves
        for h in self.edges:
            hs = sorted(h)
            P = set()
            for bits in itertools.product((0, 1), repeat=3):
                if sum(bits) % 2 == self.twist[h]:
                    P.add(frozenset(n + 2 * s + b for s, b in zip(hs, bits)))
            self.pos[h] = P
            self.T |= P
        self.edges_at = {s: [h for h in self.edges if s in h] for s in range(n)}

    def foot(self, s, b):
        return self.n + 2 * s + b

    def is_foot(self, x):
        return x >= self.n

    def E(self, u, v):
        return (u, v) in self.Eset

    def Tr(self, u, v, w):
        return frozenset((u, v, w)) in self.T if len({u, v, w}) == 3 else False

    def check_axioms(self):
        """Defs 4.1-4.3 of the journal, checked literally."""
        n = self.n
        # 1-multipede
        D = {u for (u, v) in self.Eset}
        R = {v for (u, v) in self.Eset}
        assert D.isdisjoint(R) and D | R == set(range(self.N))
        for u in D:
            assert sum(1 for (x, y) in self.Eset if x == u) == 1
        for v in R:
            assert sum(1 for (x, y) in self.Eset if y == v) == 2
        for h in self.T:
            assert len(h) == 3
            kinds = {self.is_foot(x) for x in h}
            assert len(kinds) == 1
            if self.is_foot(next(iter(h))):
                assert frozenset(self.seg[x] for x in h) in self.T
        for h in self.edges:
            P = self.pos[h]
            assert len(P) == 4
            # the four are equivalent: closed under swapping feet of two segments
            for A in P:
                for s1, s2 in itertools.combinations(sorted(h), 2):
                    B = set()
                    for x in A:
                        s = self.seg[x]
                        if s in (s1, s2):
                            B.add(self.foot(s, 1 - (x - n - 2 * s)))
                        else:
                            B.add(x)
                    assert frozenset(B) in P
        return True


# ---------------------------------------------------------------- part R: C^k refinement
def stable_colours(M, k):
    """Stable colouring of M^k by: atomic type, then for each i the multiset of
    colours of the tuples obtained by replacing coordinate i. Returns dict tuple->colour
    as a list indexed by the base-N encoding."""
    N = M.N
    idx_pows = [N ** (k - 1 - i) for i in range(k)]
    tuples = list(itertools.product(range(N), repeat=k))
    # atomic types
    pairs = [(i, j) for i in range(k) for j in range(k)]
    triples = [(i, j, l) for i in range(k) for j in range(k) for l in range(k)
               if i < j < l]
    ids = {}
    col = []
    for t in tuples:
        key = (tuple(t[i] == t[j] for (i, j) in pairs),
               tuple(M.E(t[i], t[j]) for (i, j) in pairs),
               tuple(M.Tr(t[i], t[j], t[l]) for (i, j, l) in triples))
        col.append(ids.setdefault(key, len(ids)))
    ncl = len(ids)
    rounds = 0
    while True:
        rounds += 1
        # multiset along each axis
        fib = []
        for i in range(k):
            fid = {}
            fcol = {}
            others = [j for j in range(k) if j != i]
            for rest in itertools.product(range(N), repeat=k - 1):
                base = 0
                for j, r in zip(others, rest):
                    base += r * idx_pows[j]
                ms = tuple(sorted(col[base + y * idx_pows[i]] for y in range(N)))
                fcol[base] = fid.setdefault(ms, len(fid))
            fib.append(fcol)
        ids = {}
        new = [0] * len(col)
        for code, t in enumerate(tuples):
            key = [col[code]]
            for i in range(k):
                key.append(fib[i][code - t[i] * idx_pows[i]])
            new[code] = ids.setdefault(tuple(key), len(ids))
        col = new
        if len(ids) == ncl:
            break
        ncl = len(ids)
    return col, ncl, rounds


def diag_code(N, k, a):
    return sum(a * N ** i for i in range(k))


def feet_equivalence(M, k):
    col, ncl, rounds = stable_colours(M, k)
    res = {}
    for s in range(M.n):
        a, b = M.foot(s, 0), M.foot(s, 1)
        res[s] = col[diag_code(M.N, k, a)] == col[diag_code(M.N, k, b)]
    return res, ncl, rounds


# ---------------------------------------------------------------- part S: the strategy
def hyp_closure(M, segs):
    """Closure (Def 2.4.1) in the segment hypergraph."""
    C = set(segs)
    changed = True
    while changed:
        changed = False
        for h in M.edges:
            inside = h & C
            if len(inside) == 2:
                C |= h
                changed = True
    return C


def mp_closure_segments(M, D):
    return hyp_closure(M, {M.seg[x] for x in D})


def is_partial_aut(M, eta):
    """eta: dict. Injective, preserves E and T both ways on its domain."""
    vals = list(eta.values())
    if len(set(vals)) != len(vals):
        return False
    dom = list(eta)
    for u in dom:
        for v in dom:
            if M.E(u, v) != M.E(eta[u], eta[v]):
                return False
    for u, v, w in itertools.combinations(dom, 3):
        if M.Tr(u, v, w) != M.Tr(eta[u], eta[v], eta[w]):
            return False
    return True


def regular_from_flips(M, segs, flip):
    eta = {}
    for s in segs:
        eta[s] = s
        for b in (0, 1):
            eta[M.foot(s, b)] = M.foot(s, b ^ flip[s])
    return eta


def is_regular(M, eta):
    for x, y in eta.items():
        if not M.is_foot(x):
            if y != x:
                return False
        else:
            if not M.is_foot(y) or M.seg[y] != M.seg[x]:
                return False
    return True


def regular_extensions(M, eta):
    """All regular partial automorphisms on the closure of D(eta) extending eta."""
    if not is_regular(M, eta):
        return []
    C = sorted(mp_closure_segments(M, eta))
    forced = {}
    for x, y in eta.items():
        if M.is_foot(x):
            forced[M.seg[x]] = 0 if x == y else 1
    free = [s for s in C if s not in forced]
    Cset = set(C)
    inner = [h for h in M.edges if h <= Cset]
    out = []
    # the closure is small (< 2k segments), so brute force over the free flips.
    # Fast filter: parity on the hyperedges inside the closure (note, Lemma 4.3);
    # every survivor is then checked literally as a partial automorphism, and a
    # sample of rejected ones is checked literally to fail (counted in LITERAL_MISMATCH).
    for bits in itertools.product((0, 1), repeat=len(free)):
        flip = dict(forced)
        flip.update(zip(free, bits))
        par_ok = all(sum(flip[s] for s in h) % 2 == 0 for h in inner)
        if par_ok or STATS["filter_checks"] < 2000:
            g = regular_from_flips(M, C, flip)
            lit = all(g[x] == y for x, y in eta.items()) and is_partial_aut(M, g)
            agrees_eta = all(g[x] == y for x, y in eta.items())
            if not par_ok:
                STATS["filter_checks"] += 1
                if lit:
                    STATS["literal_mismatch"] += 1
            elif agrees_eta and not lit:
                STATS["literal_mismatch"] += 1
            if lit:
                out.append(g)
    return out


STATS = {"filter_checks": 0, "literal_mismatch": 0}


def is_safe(M, eta):
    return is_partial_aut(M, eta) and len(regular_extensions(M, eta)) > 0


def enumerate_regular_maps(M, maxdom):
    N = M.N
    for size in range(1, maxdom + 1):
        for D in itertools.combinations(range(N), size):
            fsegs = sorted({M.seg[x] for x in D if M.is_foot(x)})
            for bits in itertools.product((0, 1), repeat=len(fsegs)):
                fl = dict(zip(fsegs, bits))
                eta = {}
                for x in D:
                    if M.is_foot(x):
                        s = M.seg[x]
                        eta[x] = M.foot(s, (x - M.n - 2 * s) ^ fl[s])
                    else:
                        eta[x] = x
                yield eta


def strategy_check(M, k, sample=None, rng=None):
    """Key Lemma of the note: for every safe eta with |D| <= k-1, the map f
    (alpha-bar on the closure of the repletion, identity elsewhere) is a bijection,
    and eta + {y -> f(y)} is a safe partial automorphism for every y.
    Also checks Claim 4.1 (uniqueness of the regular extension to the closure)."""
    etas = list(enumerate_regular_maps(M, k - 1))
    if sample is not None and len(etas) > sample:
        etas = rng.sample(etas, sample)
    n_safe = n_fail = n_nonunique = 0
    first_fail = None
    for eta in etas:
        if not is_safe(M, eta):
            continue
        n_safe += 1
        exts = regular_extensions(M, eta)
        # Claim 4.1 (note form): for each regular extension gamma, its restriction
        # alpha to the repletion X of D(eta) has exactly one regular extension to the
        # closure (domains that are not replete may have several; that is allowed).
        segsD = {M.seg[x] for x in eta}
        Xrep = set(segsD) | {M.foot(s, b) for s in segsD for b in (0, 1)}
        for g in exts:
            alpha = {x: g[x] for x in Xrep}
            if len(regular_extensions(M, alpha)) != 1:
                n_nonunique += 1
        abar = exts[0]
        f = {x: abar.get(x, x) for x in range(M.N)}
        if sorted(f.values()) != list(range(M.N)):
            n_fail += 1
            continue
        for y in range(M.N):
            new = dict(eta)
            if y in new and new[y] != f[y]:
                n_fail += 1
                first_fail = first_fail or (eta, y)
                break
            new[y] = f[y]
            if not is_safe(M, new):
                n_fail += 1
                first_fail = first_fail or (eta, y)
                break
    return len(etas), n_safe, n_nonunique, n_fail, first_fail


# ---------------------------------------------------------------- hypergraph families
def from_graph(nodes, gedges, dangling_node):
    """Hypergraph whose vertices are the graph edges (plus one dangling vertex at
    dangling_node) and whose hyperedges are the nodes (their incident edges)."""
    verts = list(gedges) + [("dangle",)]
    vid = {e: i for i, e in enumerate(verts)}
    H = []
    for v in nodes:
        h = [vid[e] for e in gedges if v in e]
        if v == dangling_node:
            h.append(vid[("dangle",)])
        assert len(h) == 3, (v, h)
        H.append(frozenset(h))
    return len(verts), H, vid[("dangle",)]


def random_degree_graph(m, rng, girth_min, tries=20000):
    """Random simple graph on m nodes, degrees 3 except node 0 with degree 2,
    with no cycles shorter than girth_min. Configuration model with rejection."""
    deg = [3] * m
    deg[0] = 2
    for _ in range(tries):
        stubs = [v for v in range(m) for _ in range(deg[v])]
        rng.shuffle(stubs)
        E = set()
        ok = True
        for i in range(0, len(stubs), 2):
            u, v = stubs[i], stubs[i + 1]
            if u == v or frozenset((u, v)) in E:
                ok = False
                break
            E.add(frozenset((u, v)))
        if not ok:
            continue
        if girth(m, E) >= girth_min:
            return [tuple(sorted(e)) for e in E]
    return None


def girth(m, E):
    adj = {v: [] for v in range(m)}
    for e in E:
        u, v = tuple(e)
        adj[u].append(v)
        adj[v].append(u)
    best = 10 ** 9
    for s in range(m):
        dist = {s: 0}
        par = {s: None}
        q = [s]
        for x in q:
            for y in adj[x]:
                if y not in dist:
                    dist[y] = dist[x] + 1
                    par[y] = x
                    q.append(y)
                elif par[x] != y:
                    best = min(best, dist[x] + dist[y] + 1)
    return best


def random_small_odd(rng, n, m):
    for _ in range(1000):
        E = set()
        while len(E) < m:
            E.add(frozenset(rng.sample(range(n), 3)))
        E = list(E)
        if is_odd(n, E):
            return E
    return None


# ---------------------------------------------------------------- main
def main():
    rng = random.Random(SEED)
    t0 = time.time()
    print("T-08 check of Lemma 4.2 (segment-hypergraph reading), seed", SEED)
    print("python", sys.version.split()[0])
    total_fail = 0

    # Observation: C^2 cannot mention T non-trivially (T holds of distinct triples only),
    # so k = 2 tests nothing. We start at k = 3.

    # ---- positive family: 3-meager hypergraphs with a rigid segment
    print("\n== Part R/S, positive cases: hypergraphs with meagerness >= k ==")
    cases = []
    for m in (7, 9):
        found = 0
        for attempt in range(200):
            G = random_degree_graph(m, rng, girth_min=4)
            if G is None:
                break
            n, H, s_d = from_graph(list(range(m)), G, 0)
            cases.append(("graph-built m=%d #%d" % (m, found), n, H))
            found += 1
            if found >= 2:
                break
    # one with girth >= 5 (for k = 4), m = 11
    G = random_degree_graph(11, rng, girth_min=5, tries=200000)
    if G is not None:
        n, H, _ = from_graph(list(range(11)), G, 0)
        cases.append(("graph-built m=11 girth>=5", n, H))

    for name, n, H in cases:
        l = meagerness(n, H)
        rig = rigid_segments(n, H)
        print("\n-- %s: %d segments, %d hyperedges, meagerness %s, odd %s, rigid segments %s"
              % (name, n, len(H), l, is_odd(n, H), rig))
        ks = [3]
        if l is not None and l >= 4 and 3 * n <= 51:
            ks.append(4)
        for twist_kind in ("standard", "random twist"):
            if twist_kind == "standard":
                tw = {h: 0 for h in H}
            else:
                tw = {h: rng.randrange(2) for h in H}
            M = Multipede(n, H, tw)
            M.check_axioms()
            for k in ks:
                if l is not None and l < k:
                    continue
                if k == 4 and twist_kind != "standard":
                    continue
                t1 = time.time()
                if 3 * n > 36 and k == 4:
                    print("   k=4 refinement skipped (size %d)" % (3 * n))
                    res = None
                else:
                    res, ncl, rounds = feet_equivalence(M, k)
                if res is not None:
                    same = [s for s in range(n) if res[s]]
                    diff = [s for s in range(n) if not res[s]]
                    nontriv = [s for s in rig if res[s]]
                    print("   %s, R k=%d: %d classes of %d-tuples after %d rounds;"
                          " feet C^%d-equivalent for %d of %d segments; distinguished: %s;"
                          " rigid segments covered: %d (%.1fs)"
                          % (twist_kind, k, ncl, k, rounds, k, len(same), n, diff,
                             len(nontriv), time.time() - t1))
                    total_fail += len(diff)
                if twist_kind != "standard" and M.N > 33:
                    continue
                t1 = time.time()
                sample = None if k == 3 else 400
                tot, nsafe, nnon, nfail, ff = strategy_check(M, k, sample, rng)
                print("   %s, S k=%d: %d regular maps tried, %d safe, Claim 4.1 non-unique %d,"
                      " invariant failures %d (%.1fs)"
                      % (twist_kind, k, tot, nsafe, nnon, nfail, time.time() - t1))
                total_fail += nfail + nnon

    # ---- mutation / teeth: non-meager hypergraphs
    print("\n== Part M, non-meager cases (the tests must be able to fail) ==")
    teeth = []
    K43 = [frozenset(c) for c in itertools.combinations(range(4), 3)]
    teeth.append(("K_4^(3)", 4, K43))
    for n, m in ((5, 6), (6, 7), (6, 8), (7, 8)):
        E = random_small_odd(rng, n, m)
        if E:
            teeth.append(("random odd n=%d m=%d" % (n, m), n, E))
    for name, n, H in teeth:
        l = meagerness(n, H)
        rig = rigid_segments(n, H)
        M = Multipede(n, H)
        M.check_axioms()
        line = "-- %s: meagerness %s, odd %s;" % (name, l, is_odd(n, H))
        for k in (3, 4):
            if M.N ** k > 400000:
                continue
            res, ncl, rounds = feet_equivalence(M, k)
            diff = [s for s in range(n) if not res[s]]
            line += " C^%d distinguishes the feet of %d of %d segments;" % (k, len(diff), n)
        tot, nsafe, nnon, nfail, ff = strategy_check(M, 3)
        line += " S k=3: %d safe maps, invariant failures %d" % (nsafe, nfail)
        print(line)

    # the 3-meager cases at k = 4 (not 4-meager): does C^4 separate?
    print("\n== Part M2, the positive cases one level up ==")
    for name, n, H in cases:
        l = meagerness(n, H)
        if l is None or l >= 4 or 3 * n > 33:
            continue
        M = Multipede(n, H)
        t1 = time.time()
        res, ncl, rounds = feet_equivalence(M, 4)
        diff = [s for s in range(n) if not res[s]]
        tot, nsafe, nnon, nfail, ff = strategy_check(M, 4, 400, rng)
        print("-- %s (meagerness %s): C^4 distinguishes the feet of %d of %d segments %s;"
              " S k=4 (sample of 400 maps): %d safe, invariant failures %d (%.1fs)"
              % (name, l, len(diff), n, diff, nsafe, nfail, time.time() - t1))

    print("\nLemma 4.3 filter: %d rejected flip sets checked literally; literal mismatches %d"
          % (STATS["filter_checks"], STATS["literal_mismatch"]))
    total_fail += STATS["literal_mismatch"]
    print("\nFAILURES in the positive cases (expected 0):", total_fail)
    print("elapsed %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
