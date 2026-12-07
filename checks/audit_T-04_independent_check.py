# audit_T-04_independent_check.py -- auditor's independent recomputation for the T-04 twist note.
# Standard library only. Written without reusing code from checks/T-04_*.py.
#   python3 -I audit_T-04_independent_check.py      (writes audit_T-04_independent_check.log next to this file)
#
# Parts
#  1. Isomorphisms over G between G^t and G^t' (E1 graphs, colour = fibre of pi), counted by a plain
#     backtracking search with no colour refinement. Expected 2^(|E|-|V|+1) iff sum t = sum t', else 0.
#  2. The 1992 construction itself (four vertices per edge, twisted edge set T, base of colour class
#     size one): isomorphism counts between X_T(G) and X_T'(G), and the dictionary of note Section 4
#     items 1-2 (E1 graph with each e^i split in two  vs  X_T(G): isomorphic iff sum t = |T| mod 2).
#  3. Ranks over GF(2): dim H^0(G;A) and dim H^1(G;A) (note Theorem 2.5); local triviality:
#     res_U o boundary onto Z_2^U and H^1(G[U];A|_U) = 0 for every proper U (Prop 3.1, Prop 3.3).
#  4. Corollary 3.2: G^t[X_U] and G^t'[X_U] isomorphic over G for every proper U.
#  5. The gap named after Proposition 1.9: automorphisms of G^t that map the fibre partition onto itself
#     but are over no automorphism of G.
#  6. Single sections on the cover V(G^0)^{<=2}: Z_2-extendability against genuine extendability,
#     for every section, untwisted and twisted (note Section 5.4, first conjecture).
import itertools, os, sys, time

LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); LOG.append(s)

# ---------------- base graphs ----------------
def is_connected(n, E):
    if n == 0: return True
    adj = {v: set() for v in range(n)}
    for a, b in E: adj[a].add(b); adj[b].add(a)
    seen = {0}; stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); stack.append(y)
    return len(seen) == n

def connected_graphs(n):
    """All connected simple graphs on n labelled vertices, one per isomorphism class (canonical form by brute force)."""
    pairs = list(itertools.combinations(range(n), 2)); seen = set(); res = []
    perms = list(itertools.permutations(range(n)))
    for r in range(n - 1, len(pairs) + 1):
        for E in itertools.combinations(pairs, r):
            if not is_connected(n, E): continue
            key = min(tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in E)) for p in perms)
            if key in seen: continue
            seen.add(key); res.append(list(E))
    return res

def stars(n, E):
    st = [[] for _ in range(n)]
    for idx, (a, b) in enumerate(E): st[a].append(idx); st[b].append(idx)
    return st

# ---------------- E1 graph, own encoding ----------------
# vertex ids: ('x', e, i) for edge vertices; ('g', v, mask) with mask a bitmask over the GLOBAL edge index set,
# restricted to the star of v, popcount(mask) = t(v) mod 2.
def e1_graph(n, E, t):
    st = stars(n, E); adj = {}; col = {}
    def add(x, c): adj[x] = set(); col[x] = c
    for e in range(len(E)):
        for i in (0, 1): add(('x', e, i), ('E', e))
    for v in range(n):
        for r in range(len(st[v]) + 1):
            if r % 2 != t[v] % 2: continue
            for S in itertools.combinations(st[v], r):
                mask = sum(1 << e for e in S); g = ('g', v, mask); add(g, ('V', v))
                for e in st[v]:
                    x = ('x', e, (mask >> e) & 1); adj[g].add(x); adj[x].add(g)
    return adj, col

def count_isos(A, cA, B, cB, stop_at=None):
    """Plain backtracking over colour-preserving bijections preserving adjacency and non-adjacency. No refinement."""
    if len(A) != len(B): return 0
    from collections import Counter
    if Counter(cA.values()) != Counter(cB.values()): return 0
    byc = {}
    for y in B: byc.setdefault(cB[y], []).append(y)
    # order: BFS over A, components one after another, start of each component = vertex of smallest colour class
    order = []; placed = set()
    rest = sorted(A, key=lambda x: (len(byc[cA[x]]), repr(x)))
    for s0 in rest:
        if s0 in placed: continue
        queue = [s0]; placed.add(s0)
        while queue:
            x = queue.pop(0); order.append(x)
            for y in sorted(A[x], key=repr):
                if y not in placed: placed.add(y); queue.append(y)
    prev = [[u for u in order[:i]] for i in range(len(order))]
    m = {}; used = set(); cnt = [0]
    def rec(i):
        if i == len(order):
            cnt[0] += 1
            return stop_at is not None and cnt[0] >= stop_at
        v = order[i]
        for w in byc[cA[v]]:
            if w in used: continue
            ok = True
            for u in prev[i]:
                if (u in A[v]) != (m[u] in B[w]): ok = False; break
            if not ok: continue
            m[v] = w; used.add(w)
            if rec(i + 1): return True
            del m[v]; used.discard(w)
        return False
    sys.setrecursionlimit(10000)
    rec(0)
    return cnt[0]

def charge_sum(t): return sum(t) % 2

graphs = {n: connected_graphs(n) for n in range(2, 6)}
out("connected graphs per n (2..5):", {n: len(g) for n, g in graphs.items()})

# ---------------- Part 1 ----------------
out("")
out("== 1. Isomorphisms over G between E1 graphs G^t -> G^t' (no refinement, plain backtracking) ==")
t0 = time.time(); tested = 0; bad = 0
for n in range(2, 6):
    for E in graphs[n]:
        cyc = len(E) - n + 1
        tv = list(itertools.product((0, 1), repeat=n))
        cache = {t: e1_graph(n, E, t) for t in tv}
        if n <= 4:
            pairs = [(t, u) for t in tv for u in tv]
        else:
            # n = 5: fewer pairs (no refinement makes dense graphs slow); both total charges on each side
            us = [tuple([0] * n), tuple([1] + [0] * (n - 1))]
            ts = [tuple([0] * n), tuple([1] + [0] * (n - 1)), tuple([0] * (n - 1) + [1]), tuple([1, 1] + [0] * (n - 2))]
            if len(E) <= 6: ts = tv
            pairs = [(t, u) for t in ts for u in us]
        for t, u in pairs:
            (A, cA), (B, cB) = cache[t], cache[u]
            c = count_isos(A, cA, B, cB)
            exp = 2 ** cyc if charge_sum(t) == charge_sum(u) else 0
            tested += 1
            if c != exp:
                bad += 1; out("MISMATCH", n, E, t, u, c, exp)
out(f"pairs tested {tested}; mismatches {bad}; {time.time() - t0:.1f}s")

# ---------------- Part 2 ----------------
out("")
out("== 2. The 1992 construction X_T(G) and the dictionary of note Section 4 ==")
def cfi_1992(n, E, T):
    """Middle vertices m(v,S), S even subset of the star of v; pair vertices a(v,e), b(v,e);
    m(v,S)-a(v,e) for e in S, m(v,S)-b(v,e) for e not in S; straight edge: a-a, b-b; twisted (e in T): a-b, b-a.
    Colours: ('M',v) for middle vertices, ('P',v,e) for the pair of v at e (base of colour class size one)."""
    st = stars(n, E); adj = {}; col = {}
    def add(x, c): adj[x] = set(); col[x] = c
    def link(x, y): adj[x].add(y); adj[y].add(x)
    for v in range(n):
        for e in st[v]:
            add(('a', v, e), ('P', v, e)); add(('b', v, e), ('P', v, e))
        for r in range(0, len(st[v]) + 1, 2):
            for S in itertools.combinations(st[v], r):
                m = ('m', v, frozenset(S)); add(m, ('M', v))
                for e in st[v]: link(m, ('a', v, e) if e in S else ('b', v, e))
    for e, (v, w) in enumerate(E):
        if e in T: link(('a', v, e), ('b', w, e)); link(('b', v, e), ('a', w, e))
        else: link(('a', v, e), ('a', w, e)); link(('b', v, e), ('b', w, e))
    return adj, col

def e1_split(n, E, t):
    """E1 graph with each e^i split into two adjacent vertices s(e,i,v), s(e,i,w); the gadget vertex of v is joined to
    s(e,[e in S],v). Colours chosen to match cfi_1992 under a <-> e^1, b <-> e^0."""
    st = stars(n, E); adj = {}; col = {}
    def add(x, c): adj[x] = set(); col[x] = c
    def link(x, y): adj[x].add(y); adj[y].add(x)
    for e, (v, w) in enumerate(E):
        for i in (0, 1):
            add(('s', e, i, v), ('P', v, e)); add(('s', e, i, w), ('P', w, e)); link(('s', e, i, v), ('s', e, i, w))
    for v in range(n):
        for r in range(len(st[v]) + 1):
            if r % 2 != t[v] % 2: continue
            for S in itertools.combinations(st[v], r):
                g = ('g', v, frozenset(S)); add(g, ('M', v))
                for e in st[v]: link(g, ('s', e, 1 if e in S else 0, v))
    return adj, col

extra = {"K4": (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
         "K33": (6, [(i, 3 + j) for i in range(3) for j in range(3)])}
cases2 = [(f"n{n}#{k}", n, E) for n in range(3, 6) for k, E in enumerate(graphs[n])
          if min(len(s) for s in stars(n, E)) >= 2 and len(E) <= 7 and not (n == 4 and len(E) == 6)] + [(k, n, E) for k, (n, E) in extra.items()]
t0 = time.time(); n2 = 0; bad2 = 0; nd = 0; badd = 0
for name, n, E in cases2:
    m = len(E); cyc = m - n + 1
    Ts = sorted({frozenset(), frozenset([0]), frozenset([0, 1]), frozenset([m - 1])}, key=sorted)
    X = {T: cfi_1992(n, E, T) for T in Ts}
    for T in Ts:
        for U in Ts:
            c = count_isos(*X[T], *X[U])
            exp = 2 ** cyc if len(T) % 2 == len(U) % 2 else 0
            n2 += 1
            if c != exp: bad2 += 1; out("MISMATCH 1992", name, sorted(T), sorted(U), c, exp)
    for t in [tuple([0] * n), tuple([1] + [0] * (n - 1)), tuple([1, 1] + [0] * (n - 2))]:
        Y = e1_split(n, E, t)
        for T in Ts:
            c = count_isos(*Y, *X[T], stop_at=1)
            exp = 1 if charge_sum(t) == len(T) % 2 else 0
            nd += 1
            if c != exp: badd += 1; out("MISMATCH dictionary", name, t, sorted(T), c, exp)
out(f"base graphs with min degree >= 2: {len(cases2)}; pairs (T,T') {n2}, mismatches {bad2}; "
    f"dictionary pairs (t,T) {nd}, mismatches {badd}; {time.time() - t0:.1f}s")

# ---------------- Part 3 ----------------
out("")
out("== 3. Ranks over GF(2): H^0, H^1 of the local automorphism system; local triviality ==")
def rank2(vecs):
    piv = {}; r = 0
    for x in vecs:
        while x:
            h = x.bit_length() - 1
            if h in piv: x ^= piv[h]
            else: piv[h] = x; r += 1; break
    return r

def even_basis(star):
    """basis of even subsets of a star (as edge bitmasks): {e0,e_j}, j>=1"""
    return [(1 << star[0]) | (1 << star[j]) for j in range(1, len(star))]

def H_dims(n, E, U=None):
    """dims of H^0, H^1 of A restricted to G[U] (U = all vertices by default). A_u = even subsets of the FULL star of u."""
    st = stars(n, E)
    U = list(range(n)) if U is None else list(U)
    Uset = set(U)
    inner = [e for e, (a, b) in enumerate(E) if a in Uset and b in Uset]
    pos = {e: k for k, e in enumerate(inner)}
    cols = []
    for u in U:
        for F in (even_basis(st[u]) if st[u] else []):
            img = 0
            for e in inner:
                if F >> e & 1: img |= 1 << pos[e]
            cols.append(img)
    r = rank2(cols)
    return len(cols) - r, len(inner) - r

tests3 = 0; bad3 = 0; tests31 = 0; bad31 = 0; tests33 = 0; bad33 = 0
allg = [(n, E) for n in range(2, 7) for E in (graphs[n] if n <= 5 else [])]
allg += [(6, extra["K33"][1]), (8, [(u, u ^ (1 << i)) for u in range(8) for i in range(3) if u < u ^ (1 << i)]),
         (10, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)]),
         (5, [(0, 1), (1, 2), (2, 3), (3, 4)]), (6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)])]
for n, E in allg:
    h0, h1 = H_dims(n, E)
    tests3 += 1
    if (h0, h1) != (len(E) - n + 1, 1): bad3 += 1; out("MISMATCH H", n, E, h0, h1)
    for r in range(0, n):
        for U in itertools.combinations(range(n), r):
            # Prop 3.1: boundary map restricted to rows U has rank |U|
            rows = []
            for e, (a, b) in enumerate(E):
                vec = 0
                for x in (a, b):
                    if x in U: vec |= 1 << U.index(x)
                rows.append(vec)
            tests31 += 1
            if rank2(rows) != len(U): bad31 += 1; out("MISMATCH 3.1", n, E, U)
            tests33 += 1
            if H_dims(n, E, U)[1] != 0: bad33 += 1; out("MISMATCH 3.3", n, E, U)
out(f"graphs {tests3}: (dim H^0, dim H^1) = (cycle rank, 1) failures {bad3}")
out(f"proper subsets U: Prop 3.1 tests {tests31} failures {bad31}; Prop 3.3 tests {tests33} failures {bad33}")
# degenerate cases
out("degenerate: one vertex, no edges -> H^1 =", H_dims(1, [])[1], "(note Theorem 2.5 requires E nonempty)")
out("degenerate: disconnected K2+K2 -> (dim H^0, dim H^1) =", H_dims(4, [(0, 1), (2, 3)]), "(one Z_2 per component)")

# ---------------- Part 4 ----------------
out("")
out("== 4. Corollary 3.2: G^t[X_U] isomorphic over G to G^t'[X_U] for proper U ==")
def induced(adj, col, keep):
    return {x: adj[x] & keep for x in keep}, {x: col[x] for x in keep}
t0 = time.time(); n4 = 0; bad4 = 0
for n in range(2, 5):
    for E in graphs[n]:
        st = stars(n, E)
        G0 = e1_graph(n, E, [0] * n)
        for v in range(n):
            t = [0] * n; t[v] = 1; Gt = e1_graph(n, E, t)
            for r in range(1, n):
                for U in itertools.combinations(range(n), r):
                    keepA = {x for x in G0[0] if (x[0] == 'g' and x[1] in U) or (x[0] == 'x' and (E[x[1]][0] in U or E[x[1]][1] in U))}
                    keepB = {x for x in Gt[0] if (x[0] == 'g' and x[1] in U) or (x[0] == 'x' and (E[x[1]][0] in U or E[x[1]][1] in U))}
                    c = count_isos(*induced(*G0, keepA), *induced(*Gt, keepB), stop_at=1)
                    n4 += 1
                    if c != 1: bad4 += 1; out("MISMATCH 3.2", n, E, t, U)
out(f"(G, t = delta_v, U proper) tested {n4}; not isomorphic {bad4}; {time.time() - t0:.1f}s")

# ---------------- Part 5 ----------------
out("")
out("== 5. Gap after Proposition 1.9: fibre-partition-preserving automorphisms over no automorphism of G ==")
def all_isos(A, cA, B, cB):
    res = []
    byc = {}
    for y in B: byc.setdefault(cB[y], []).append(y)
    order = []; placed = set()
    for s0 in sorted(A, key=repr):
        if s0 in placed: continue
        queue = [s0]; placed.add(s0)
        while queue:
            x = queue.pop(0); order.append(x)
            for y in sorted(A[x], key=repr):
                if y not in placed: placed.add(y); queue.append(y)
    m = {}; used = set()
    def rec(i):
        if i == len(order): res.append(dict(m)); return
        v = order[i]
        for w in byc[cA[v]]:
            if w in used: continue
            if any((u in A[v]) != (m[u] in B[w]) for u in order[:i]): continue
            m[v] = w; used.add(w); rec(i + 1); del m[v]; used.discard(w)
    rec(0); return res

def fibre_of(x): return ('E', x[1]) if x[0] == 'x' else ('V', x[1])
def base_auts(n, E):
    Es = {frozenset(e) for e in E}; res = []
    for p in itertools.permutations(range(n)):
        if all(frozenset((p[a], p[b])) in Es for a, b in E): res.append(p)
    return res

for name, n, E in [("C3", 3, [(0, 1), (1, 2), (2, 0)]), ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
                   ("K4-minus-edge (min deg 2, not a cycle)", 4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)])]:
    for t in ([0] * n, [1] + [0] * (n - 1)):
        A, cA = e1_graph(n, E, t)
        # plain automorphisms with initial colour = degree only would be large; restrict to those preserving the fibre partition
        fib = {}
        for x in A: fib.setdefault(fibre_of(x), set()).add(x)
        blocks = list(fib.values())
        # search: colours = degree (plain automorphisms preserve degree), then filter by partition
        deg = {x: len(A[x]) for x in A}
        if len(A) > 40: out(name, "skipped (size)"); continue
        auts = all_isos(A, deg, A, deg)
        part = [f for f in auts if all(frozenset(f[x] for x in b) in {frozenset(c) for c in blocks} for b in blocks)]
        Eidx = {frozenset(e): k for k, e in enumerate(E)}
        over = 0; notover = 0
        for f in part:
            # induced map on fibres
            ind = {}
            for b in blocks:
                x = next(iter(b)); ind[fibre_of(x)] = fibre_of(f[x])
            okv = all(ind[('V', v)][0] == 'V' for v in range(n))
            if okv:
                p = tuple(ind[('V', v)][1] for v in range(n))
                oke = all(ind[('E', k)] == ('E', Eidx[frozenset((p[a], p[b]))]) for k, (a, b) in enumerate(E)) if p in set(base_auts(n, E)) else False
            else:
                oke = False
            if oke: over += 1
            else: notover += 1
        cyc = len(E) - n + 1
        out(f"{name} t={t}: plain automorphisms {len(auts)}, preserving the fibre partition {len(part)}, "
            f"over some sigma in Aut(G) {over} (expected |ker d|*|Aut G| = {2**cyc * len(base_auts(n, E))}), over none {notover}")

# ---------------- Part 6 ----------------
out("")
out("== 6. Single sections on the cover V(G^0)^{<=2}: Z_2-extendable  vs  extends to an isomorphism over G ==")
def sections_k(n, E, t, k):
    A, cA = e1_graph(n, E, [0] * n); B, cB = e1_graph(n, E, t)
    VA = sorted(A, key=repr); byc = {}
    for y in B: byc.setdefault(cB[y], []).append(y)
    secs = {}
    for size in range(k + 1):
        for U in itertools.combinations(VA, size):
            L = []
            for img in itertools.product(*[byc[cA[u]] for u in U]):
                if len(set(img)) < size: continue
                if all((U[j] in A[U[i]]) == (img[j] in B[img[i]]) for i in range(size) for j in range(i + 1, size)):
                    L.append(img)
            secs[U] = L
    return A, B, secs

def genuine_flips(n, E, t):
    st = stars(n, E); res = []
    for F in range(1 << len(E)):
        if all(sum((F >> e) & 1 for e in st[v]) % 2 == t[v] for v in range(n)): res.append(F)
    return res

def flip_image(F, x):
    if x[0] == 'x': return ('x', x[1], x[2] ^ ((F >> x[1]) & 1))
    v, mask = x[1], x[2]
    return ('g', v, mask ^ (F & mask_star[v]))

t0 = time.time()
summary6 = []
for name, n, E in [("P3 (path, tree)", 3, [(0, 1), (1, 2)]), ("K13 (star)", 4, [(0, 1), (0, 2), (0, 3)]),
                   ("C3", 3, [(0, 1), (1, 2), (2, 0)]), ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
                   ("paw", 4, [(0, 1), (1, 2), (2, 0), (2, 3)]), ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])]:
    st = stars(n, E); mask_star = [sum(1 << e for e in st[v]) for v in range(n)]
    for t in ([0] * n, [1] + [0] * (n - 1)):
        A, B, secs = sections_k(n, E, t, 2)
        var = {}
        for U, L in secs.items():
            for s in L: var[(U, s)] = len(var)
        NV = len(var)
        # homogeneous compatibility rows: r_U restricted to U - u equals r_{U-u}
        rows = []
        for U, L in secs.items():
            for i in range(len(U)):
                W = U[:i] + U[i + 1:]
                for w in secs[W]:
                    row = 1 << var[(W, w)]
                    for s in L:
                        if s[:i] + s[i + 1:] == w: row ^= 1 << var[(U, s)]
                    rows.append(row)
        piv = {}
        for x in rows:
            while x:
                h = x.bit_length() - 1
                if h in piv: x ^= piv[h]
                else: piv[h] = x; break
        RHS = 1 << NV
        gen = genuine_flips(n, E, t)
        agree = 0; z2_only = 0; gen_only = 0; tot = 0; z2_count = 0
        for (C, s), idx in var.items():
            # extra rows: alpha_{C,s'} = [s' = s] for all s' in S(C)
            p2 = dict(piv); ok = True
            for s2 in secs[C]:
                x = (1 << var[(C, s2)]) | (RHS if s2 == s else 0)
                while x and x != RHS:
                    h = (x & (RHS - 1)).bit_length() - 1
                    if h in p2: x ^= p2[h]
                    else: p2[h] = x; break
                if x == RHS: ok = False; break
            # coefficient of the empty section is forced by compatibility; for C = () it is the row above
            z2 = ok
            real = any(all(flip_image(F, C[j]) == s[j] for j in range(len(C))) for F in gen)
            tot += 1; z2_count += z2
            if z2 == real: agree += 1
            elif z2: z2_only += 1
            else: gen_only += 1
        summary6.append((name, sum(t) % 2, tot, agree, z2_only, gen_only))
        out(f"{name} total charge {sum(t) % 2}: sections on sets of size <= 2: {tot}; Z_2-extendable {z2_count}; "
            f"agree with genuine {agree}; Z_2-ext but not genuine {z2_only}; genuine but not Z_2-ext {gen_only}")
out(f"part 6 time {time.time() - t0:.1f}s")

here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, "audit_T-04_independent_check.log"), "w").write("\n".join(LOG) + "\n")
