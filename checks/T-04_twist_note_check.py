# T-04_twist_note_check.py -- computations behind notes/t/T-04-twist-note.md.
# Standard library only. Run from any folder:
#   python3 T-04_twist_note_check.py      (writes T-04_twist_note_check.log next to this file)
#
# Parts:
#  A. Theorem 1.7, Lemma 1.5, Corollary 1.8 (isomorphisms over G are exactly the flips): for every connected graph G
#     with 2..5 vertices (up to isomorphism), every charge vector t and t' in {0, delta_0}, count the
#     isomorphisms G^t -> G^t' that preserve the projection pi (colour = fibre), by plain backtracking
#     that knows only colours and adjacency. Expected count: 2^(|E|-|V|+1) if sum t = sum t', else 0.
#  B. Uncoloured graphs (Remark 1.10 of the note): for the same base graphs, search for a plain graph
#     isomorphism G^0 -> G^(delta_v) with no colours at all (initial colours: refined degrees only).
#  C. Q9 (Theorem 5.3): on the cover {X_v}, decide Z_2-extendability of every local
#     section s in P_{v0}(t) by Gaussian elimination over GF(2), and genuine extendability by brute force
#     over flips. Expected: if sum t = 1 no section is Z_2-extendable.
#  E. Proposition 1.11: count fibre-partition-preserving isomorphisms G^t -> G^t' as a sum over
#     automorphisms psi of the subdivision Sd(G) of isomorphisms over psi; compare with those over
#     some sigma in Aut(G) (psi maps vertex nodes to vertex nodes).
import itertools, os, sys

LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)

# ---------- base graphs ----------
def connected(n, E):
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in E: par[f(a)] = f(b)
    return len({f(v) for v in range(n)}) == 1

def all_connected_graphs(n):
    pairs = list(itertools.combinations(range(n), 2)); seen = set(); res = []
    perms = list(itertools.permutations(range(n)))
    for mask in range(1 << len(pairs)):
        E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
        if not connected(n, E): continue
        canon = min(tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in E)) for p in perms)
        if canon in seen: continue
        seen.add(canon); res.append(E)
    return res

def star(n, E):
    st = {v: [] for v in range(n)}
    for k, (a, b) in enumerate(E): st[a].append(k); st[b].append(k)
    return st

# ---------- CFI graph of the note (Definition 1.1) ----------
def cfi(n, E, t):
    """Vertices: ('e',k,i) and ('g',v,S) with S a frozenset of edge indices at v, |S| = t(v) mod 2.
    Returns adjacency dict and colour dict (colour = fibre of the projection pi)."""
    st = star(n, E); adj = {}; col = {}
    for k in range(len(E)):
        for i in (0, 1):
            x = ('e', k, i); adj[x] = set(); col[x] = ('E', k)
    for v in range(n):
        for r in range(len(st[v]) + 1):
            for S in itertools.combinations(st[v], r):
                if r % 2 != t[v] % 2: continue
                g = ('g', v, frozenset(S)); adj[g] = set(); col[g] = ('V', v)
                for k in st[v]:
                    x = ('e', k, 1 if k in S else 0); adj[g].add(x); adj[x].add(g)
    return adj, col

class Budget(Exception): pass

def refine(adjs, cols):
    """Colour refinement run jointly on several graphs (so colours are comparable). Returns dicts."""
    cur = [dict(c) for c in cols]
    while True:
        sigs = []
        for adj, c in zip(adjs, cur):
            sigs.append({x: (c[x], tuple(sorted(repr(c[y]) for y in adj[x]))) for x in adj})
        allsig = sorted({repr(s) for sg in sigs for s in sg.values()})
        idx = {s: i for i, s in enumerate(allsig)}
        new = [{x: idx[repr(s)] for x, s in sg.items()} for sg in sigs]
        if all(len(set(n.values())) == len(set(c.values())) for n, c in zip(new, cur)):
            return new
        cur = new

def iso_search(A, cA, B, cB, count_all=False, budget=5_000_000):
    """Backtracking over colour-preserving, adjacency-preserving bijections A -> B.
    Returns number of isomorphisms found (stops at 1 unless count_all). Raises Budget."""
    if len(A) != len(B): return 0
    if sorted(map(repr, cA.values())) != sorted(map(repr, cB.values())): return 0
    rA, rB = refine([A, B], [cA, cB])
    if sorted(rA.values()) != sorted(rB.values()): return 0
    # order A's vertices greedily: next = the vertex with most already-ordered neighbours,
    # ties broken by rarest refined colour (any order gives a complete search; this one prunes early)
    freq = {}
    for x in rA: freq[rA[x]] = freq.get(rA[x], 0) + 1
    order = []; inord = set(); cnt = {x: 0 for x in A}
    while len(order) < len(A):
        v = min((x for x in A if x not in inord), key=lambda x: (-cnt[x], freq[rA[x]], repr(x)))
        order.append(v); inord.add(v)
        for w in A[v]: cnt[w] += 1
    byc = {}
    for y in B: byc.setdefault(rB[y], []).append(y)
    m = {}; used = set(); steps = [0]; found = [0]
    sys.setrecursionlimit(100000)
    def rec(i):
        if i == len(order):
            found[0] += 1; return not count_all
        v = order[i]; mapped_nb = [u for u in A[v] if u in m]
        cands = (B[m[mapped_nb[0]]] if mapped_nb else byc[rA[v]])
        for w in list(cands):
            steps[0] += 1
            if steps[0] > budget: raise Budget()
            if w in used or rB[w] != rA[v]: continue
            if any(m[u] not in B[w] for u in mapped_nb): continue
            # non-edges: w must not be adjacent to images of mapped non-neighbours
            if sum(1 for y in B[w] if y in used) != len(mapped_nb): continue
            m[v] = w; used.add(w)
            if rec(i + 1): return True
            del m[v]; used.discard(w)
        return False
    rec(0)
    return found[0]

def rank_f2(rows):
    basis = {}; r = 0
    for x in rows:
        while x:
            p = x.bit_length() - 1
            if p in basis: x ^= basis[p]
            else: basis[p] = x; r += 1; break
    return r

graphs = []
for n in range(2, 6):
    for E in all_connected_graphs(n): graphs.append((n, E))
out(f"connected base graphs with 2..5 vertices, up to isomorphism: {len(graphs)}")

# ---------- Part A ----------
out("")
out("== A. Isomorphisms over G (colour = fibre of pi): count against 2^(|E|-|V|+1) or 0 ==")
okA = True; tested = 0; maxc = 0
for n, E in graphs:
    tvecs = list(itertools.product((0, 1), repeat=n))
    base = {t: cfi(n, E, t) for t in tvecs}
    cyc = len(E) - n + 1
    for t in tvecs:
        for t2 in (tuple([0] * n), tuple([1] + [0] * (n - 1))):
            (A, cA), (B, cB) = base[t], base[t2]
            try:
                c = iso_search(A, cA, B, cB, count_all=True)
            except Budget:
                c = -1; out("budget exceeded:", n, E, t, t2)
            exp = 2 ** cyc if sum(t) % 2 == sum(t2) % 2 else 0
            tested += 1; maxc = max(maxc, c)
            if c != exp:
                okA = False; out("MISMATCH", n, E, t, t2, c, exp)
out(f"pairs (G, t, t') tested: {tested}; all counts equal 2^(cycle rank) or 0 as predicted: {okA}; largest count {maxc}")

# ---------- Part B ----------
out("")
out("== B. Uncoloured graphs: is G^0 isomorphic to G^(delta_v) as a plain graph? ==")
plain_iso = 0; plain_non = 0; plain_unk = 0
for n, E in graphs:
    A, _ = cfi(n, E, [0] * n)
    for v in range(n):
        t = [0] * n; t[v] = 1
        B, _ = cfi(n, E, t)
        try:
            c = iso_search(A, {x: 0 for x in A}, B, {x: 0 for x in B}, budget=3_000_000)
            if c: plain_iso += 1; out("plain isomorphism found:", n, E, "twist at", v)
            else: plain_non += 1
        except Budget:
            plain_unk += 1; out("budget exceeded:", n, E, "twist at", v)
out(f"(G, v) pairs: plain-isomorphic {plain_iso}, not isomorphic {plain_non}, undecided {plain_unk}")

# ---------- Part C ----------
out("")
out("== C. Q9: Z_2-extendability of local sections on the cover {X_v} ==")
def boundary(n, E, Fmask):
    t = [0] * n
    for k, (a, b) in enumerate(E):
        if Fmask >> k & 1: t[a] ^= 1; t[b] ^= 1
    return t

extra = [("K4", 4, [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]),
         ("K33", 6, [(i, 3 + j) for i in range(3) for j in range(3)]),
         ("Q3", 8, [(u, u ^ (1 << i)) for u in range(8) for i in range(3) if u < u ^ (1 << i)]),
         ("Petersen", 10, [(i, (i+1) % 5) for i in range(5)] + [(5+i, 5+(i+2) % 5) for i in range(5)] + [(i, 5+i) for i in range(5)])]
cases = [(f"G{idx}", n, E) for idx, (n, E) in enumerate(graphs)] + extra
tw_ext = 0; tw_tot = 0; un_tot = 0; un_agree = 0; un_z2_not_genuine = 0; un_genuine_not_z2 = 0
mindeg2_tot = 0; mindeg2_agree = 0
for name, n, E in cases:
    st = star(n, E); m = len(E)
    for t in ([0] * n, [1] + [0] * (n - 1)):
        # P_v(t): subsets F of E(v) (as bitmasks over E) with |F| = t(v) mod 2
        P = {v: [sum(1 << st[v][j] for j in range(len(st[v])) if bits >> j & 1)
                 for bits in range(1 << len(st[v])) if bin(bits).count("1") % 2 == t[v]] for v in range(n)}
        var = {};
        for v in range(n):
            for F in P[v]: var[(v, F)] = len(var)
        NV = len(var)
        base_rows = []
        for k, (a, b) in enumerate(E):
            for bit in (0, 1):
                row = 0
                for v in (a, b):
                    for F in P[v]:
                        if (F >> k & 1) == bit: row ^= 1 << var[(v, F)]
                base_rows.append(row)          # homogeneous equation (rhs 0)
        # genuine global isomorphisms: flips F with boundary t
        genuine = [Fm for Fm in range(1 << m) if boundary(n, E, Fm) == list(t)] if m <= 15 else None
        mindeg = min(len(st[v]) for v in range(n))
        for v0 in range(n):
            for s in P[v0]:
                rows = list(base_rows)
                # constraints alpha_{v0,F} = [F == s]; rhs stored in bit NV
                for F in P[v0]:
                    rows.append((1 << var[(v0, F)]) | ((1 if F == s else 0) << NV))
                solvable = rank_f2(rows) == rank_f2([r & ((1 << NV) - 1) for r in rows])
                emask = sum(1 << k for k in st[v0])
                gen = any((Fm & emask) == s for Fm in genuine) if genuine is not None else None
                if sum(t) % 2 == 1:
                    tw_tot += 1; tw_ext += solvable
                else:
                    un_tot += 1; un_agree += (solvable == gen)
                    un_z2_not_genuine += (solvable and not gen); un_genuine_not_z2 += (gen and not solvable)
                    if mindeg >= 2: mindeg2_tot += 1; mindeg2_agree += (solvable == gen)
out(f"base graphs: {len(cases)} (all connected graphs on 2..5 vertices, and K4, K33, Q3, Petersen)")
out(f"twisted (sum t = 1): local sections tested {tw_tot}; Z_2-extendable {tw_ext}  (Theorem 5.3 predicts 0)")
out(f"untwisted (sum t = 0): local sections tested {un_tot}; Z_2-extendable iff genuinely extendable: {un_agree}/{un_tot}")
out(f"   Z_2-extendable but not genuinely: {un_z2_not_genuine};  genuinely but not Z_2-extendable: {un_genuine_not_z2}")
out(f"   restricted to base graphs of minimum degree >= 2: agreement {mindeg2_agree}/{mindeg2_tot}")


# ---------- Part E ----------
out("")
out("== E. Proposition 1.11: isomorphisms that preserve the fibre partition ==")
def sd_automorphisms(n, E):
    """All automorphisms of the subdivision Sd(G): nodes ('V',v) and ('E',k)."""
    nodes = [('V', v) for v in range(n)] + [('E', k) for k in range(len(E))]
    adj = {x: set() for x in nodes}
    for k, (a, b) in enumerate(E):
        for v in (a, b): adj[('V', v)].add(('E', k)); adj[('E', k)].add(('V', v))
    res = []; m = {}; used = set()
    def rec(i):
        if i == len(nodes): res.append(dict(m)); return
        x = nodes[i]
        for y in nodes:
            if y in used or len(adj[y]) != len(adj[x]): continue
            if any((z in adj[x]) != (m[z] in adj[y]) for z in m): continue
            m[x] = y; used.add(y); rec(i + 1); del m[x]; used.discard(y)
    rec(0)
    return res
okE = True; swap_graphs = []
for n, E in graphs:
    is_cycle = all(sum(1 for e in E if v in e) == 2 for v in range(n))
    auts = sd_automorphisms(n, E)
    zero = [0] * n; one = [1] + [0] * (n - 1)
    for t, t2 in ((zero, zero), (one, one), (zero, one)):
        A, cA = cfi(n, E, t); B, cB = cfi(n, E, t2)
        tot = 0; over_sigma = 0
        for psi in auts:
            c = iso_search(A, {x: psi[cA[x]] for x in A}, B, cB, count_all=True)
            tot += c
            if all(psi[('V', v)][0] == 'V' for v in range(n)): over_sigma += c
        if t == t2:
            # (a): equality iff not a cycle; (b): strictly more for cycles
            if (tot == over_sigma) == is_cycle: okE = False; out("MISMATCH (a/b)", n, E, t, tot, over_sigma)
            if is_cycle and t == zero: swap_graphs.append((n, tot, over_sigma))
        else:
            if tot != 0: okE = False; out("MISMATCH (c)", n, E, tot)
out(f"graphs {len(graphs)}: fibre-partition-preserving automorphisms are all over some sigma iff G is not a cycle,")
out(f"   and none G^0 -> G^(delta_0) exists: {okE}")
out(f"   cycles (n, fibre-partition-preserving, over some sigma) for t = 0: {swap_graphs}")

here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, "T-04_twist_note_check.log"), "w").write("\n".join(LOG) + "\n")
