#!/usr/bin/env python3
"""Audit of A-06 (independent of checks/A-06_tuple_homogeneity_check.py).

Question: in the pre-ordered CFI graph G^T of Dawar, Richerby, Rossman 2008
(Def. 1-3, journal p. 34), over a base graph G with a 2-edge cut {e,f}, do the
pairs (e^0,f^0) and (e^1,f^0)
  (i)  lie in one orbit of Aut(G^T, edge relation, pre-order)?
  (ii) have the same C^2-type, the same C^3-type?
Type is taken as in DRR p. 46: the C^m sentences true in (I, a-bar), i.e. the
tuple entries are constants.

Independent choices (not taken from the builder's script):
  * Base graphs built with other labellings: K_{3,3} as bipartite graph on
    {0,1,2}x{0,1,2} labels, Petersen as the Kneser graph K(5,2); the removed
    edge is the LAST edge of a sorted list, not the first.
  * The pre-order of Def. 2 is put in as a binary relation (not as class colours);
    the WL procedures use the atomic type of pairs (=, E, pre-order both ways).
  * Orbits: no use of the cycle-space description. For each base vertex v the
    allowed local swap patterns on E(v) are found by brute force over all
    permutations of the gadget v^T; then a backtracking search over swap bits on
    the edges decides whether some automorphism swaps e and fixes f. The search
    also counts |Aut| for a cross-check.
  * C^2: colour refinement with pair atomic types; C^3: folklore 2-WL; both run
    on the two individualised structures together, stopping only when the
    number of colours over BOTH structures stops growing.
"""
import itertools, sys, time

# ---------- base graphs ----------
def K33():
    L = [('L', i) for i in range(3)]; R = [('R', j) for j in range(3)]
    return L + R, [(a, b) for a in L for b in R]

def petersen_kneser():
    V = list(itertools.combinations(range(5), 2))
    E = [(a, b) for a, b in itertools.combinations(V, 2) if not set(a) & set(b)]
    return V, E

def K4():
    V = list(range(4)); return V, list(itertools.combinations(V, 2))

def cube():
    V = list(itertools.product((0, 1), repeat=3))
    E = [(a, b) for a, b in itertools.combinations(V, 2) if sum(x != y for x, y in zip(a, b)) == 1]
    return V, E

def join_two(g1, g2):
    """Remove the last edge (a,b) of each copy, add a1-a2 and b1-b2."""
    V1, E1 = g1; V2, E2 = g2
    a1, b1 = sorted(E1)[-1]; a2, b2 = sorted(E2)[-1]
    V = [('A', v) for v in V1] + [('B', v) for v in V2]
    E = [frozenset({('A', x), ('A', y)}) for (x, y) in E1 if (x, y) != (a1, b1)]
    E += [frozenset({('B', x), ('B', y)}) for (x, y) in E2 if (x, y) != (a2, b2)]
    e = frozenset({('A', a1), ('B', a2)}); f = frozenset({('A', b1), ('B', b2)})
    E += [e, f]
    deg = {v: sum(v in ed for ed in E) for v in V}
    assert all(d == 3 for d in deg.values()), deg
    # check {e,f} is a cut: removing it disconnects
    rest = [ed for ed in E if ed not in (e, f)]
    seen = {V[0]}; stack = [V[0]]
    while stack:
        u = stack.pop()
        for ed in rest:
            if u in ed:
                (w,) = tuple(ed - {u})
                if w not in seen: seen.add(w); stack.append(w)
    assert seen == {v for v in V if v[0] == V[0][0]}
    return V, E, e, f

# ---------- DRR Def. 1-3 ----------
def drr_cfi(V, E, T):
    order_v = {v: i for i, v in enumerate(V)}           # a linear order on V
    def ekey(ed):                                        # lexicographic order on E
        return tuple(sorted(order_v[x] for x in ed))
    Es = sorted(E, key=ekey)
    order_e = {ed: i for i, ed in enumerate(Es)}
    Ev = {v: [ed for ed in Es if v in ed] for v in V}
    atoms = []
    for v in V:
        for r in range(len(Ev[v]) + 1):
            for X in itertools.combinations(Ev[v], r):
                if len(X) % 2 == (1 if v in T else 0):
                    atoms.append(('v', v, frozenset(X)))
    for ed in Es:
        atoms += [('e', ed, 0), ('e', ed, 1)]
    n = len(atoms)
    ix = {a: i for i, a in enumerate(atoms)}
    adj = [[False] * n for _ in range(n)]
    for a in atoms:
        if a[0] == 'v':
            for ed in Ev[a[1]]:
                b = ix[('e', ed, 1 if ed in a[2] else 0)]
                adj[ix[a]][b] = adj[b][ix[a]] = True
    def pre(a, b):  # a <= b in the pre-order of Def. 2
        if a[0] == 'v' and b[0] == 'v': return order_v[a[1]] <= order_v[b[1]]
        if a[0] == 'v' and b[0] == 'e': return True
        if a[0] == 'e' and b[0] == 'v': return False
        return order_e[a[1]] <= order_e[b[1]]
    le = [[pre(a, b) for b in atoms] for a in atoms]
    return atoms, ix, adj, le, Ev, Es

# ---------- orbits, without the cycle-space description ----------
def classes_linear(atoms, le):
    n = len(atoms)
    cls = {}
    for i in range(n):
        key = frozenset(j for j in range(n) if le[i][j] and le[j][i])
        cls.setdefault(key, None)
    C = list(cls)
    for A, B in itertools.combinations(C, 2):
        a, b = next(iter(A)), next(iter(B))
        assert le[a][b] != le[b][a]   # strictly comparable: linear order of classes
    return C

def local_patterns(atoms, ix, adj, Ev, v):
    gad = [ix[a] for a in atoms if a[0] == 'v' and a[1] == v]
    pats = {}
    for s in itertools.product((0, 1), repeat=len(Ev[v])):
        cnt = 0
        for perm in itertools.permutations(gad):
            ok = True
            for a, pa in zip(gad, perm):
                for ed, se in zip(Ev[v], s):
                    for i in (0, 1):
                        if adj[a][ix[('e', ed, i)]] != adj[pa][ix[('e', ed, i ^ se)]]:
                            ok = False; break
                    if not ok: break
                if not ok: break
            if ok: cnt += 1
        if cnt: pats[s] = cnt
    return pats

def orbit_search(V, atoms, ix, adj, Ev, Es, forced):
    """Return (exists automorphism with swap bits 'forced', |Aut|)."""
    pats = {v: local_patterns(atoms, ix, adj, Ev, v) for v in V}
    # order edges by BFS so vertex constraints close early
    order = []; seenv = [V[0]]; done = set()
    q = [V[0]]
    while q:
        u = q.pop(0)
        for ed in Ev[u]:
            if ed not in done: done.add(ed); order.append(ed)
            (w,) = tuple(ed - {u})
            if w not in seenv: seenv.append(w); q.append(w)
    pos = {ed: i for i, ed in enumerate(order)}
    closes = {i: [] for i in range(len(order))}
    for v in V:
        closes[max(pos[ed] for ed in Ev[v])].append(v)
    bits = {}
    total = [0]; found = [False]
    def check(v):
        return tuple(bits[ed] for ed in Ev[v]) in pats[v]
    def rec(i, constrained):
        if i == len(order):
            if constrained: found[0] = True
            else:
                m = 1
                for v in V: m *= pats[v][tuple(bits[ed] for ed in Ev[v])]
                total[0] += m
            return
        ed = order[i]
        choices = [forced[ed]] if (constrained and ed in forced) else [0, 1]
        for b in choices:
            bits[ed] = b
            if all(check(v) for v in closes[i]):
                rec(i + 1, constrained)
                if constrained and found[0]: return
        del bits[ed]
    rec(0, True)
    exists = found[0]
    bits.clear(); rec(0, False)
    return exists, total[0]

# ---------- WL on individualised structures ----------
def atp(adj, le, pins, x, y):
    return (x == y, adj[x][y], le[x][y], le[y][x], pins.get(x, 0), pins.get(y, 0))

def wl1(structs):
    pal = {}
    cols = [[pal.setdefault(('i', atp(adj, le, p, x, x)), len(pal)) for x in range(len(adj))]
            for (adj, le, p) in structs]
    while True:
        new = []
        for (adj, le, p), c in zip(structs, cols):
            n = len(adj)
            new.append([pal.setdefault((c[x], tuple(sorted((atp(adj, le, p, x, y), c[y]) for y in range(n)))), len(pal))
                        for x in range(n)])
        if len(set(sum(new, []))) == len(set(sum(cols, []))):
            cols = new; break
        cols = new
    return [sorted(c) for c in cols]

def wl2(structs):
    pal = {}
    cols = []
    for (adj, le, p) in structs:
        n = len(adj)
        cols.append([[pal.setdefault(('i', atp(adj, le, p, x, y)), len(pal)) for y in range(n)] for x in range(n)])
    rounds = 0
    while True:
        rounds += 1
        new = []
        for (adj, le, p), c in zip(structs, cols):
            n = len(adj)
            nc = []
            for x in range(n):
                cx = c[x]; row = []
                for y in range(n):
                    ms = sorted((cx[z], c[z][y]) for z in range(n))
                    row.append(pal.setdefault((cx[y], tuple(ms)), len(pal)))
                nc.append(row)
            new.append(nc)
        old_n = len({v for c in cols for r in c for v in r})
        new_n = len({v for c in new for r in c for v in r})
        cols = new
        if new_n == old_n: break
    return [sorted(v for r in c for v in r) for c in cols], rounds

def test(name, base, T_choice, do_wl2=True):
    V, E, e, f = join_two(*base)
    T = set() if T_choice == 0 else {V[0]}
    atoms, ix, adj, le, Ev, Es = drr_cfi(V, E, T)
    classes_linear(atoms, le)
    t0 = time.time()
    swap_e_fix_f, autsize = orbit_search(V, atoms, ix, adj, Ev, Es, {e: 1, f: 0})
    swap_both, _ = orbit_search(V, atoms, ix, adj, Ev, Es, {e: 1, f: 1})
    cyc_dim = len(E) - len(V) + 1
    pA = {ix[('e', e, 0)]: 1, ix[('e', f, 0)]: 2}
    pB = {ix[('e', e, 1)]: 1, ix[('e', f, 0)]: 2}
    pC = {ix[('e', e, 1)]: 1, ix[('e', f, 1)]: 2}
    h = wl1([(adj, le, pA), (adj, le, pB)])
    c2 = h[0] == h[1]
    out = (f"{name} T={'{}' if not T else '{v0}'}: |V|={len(V)} |E|={len(E)} atoms={len(atoms)} "
           f"|Aut|={autsize} (2^{cyc_dim}={2**cyc_dim}) "
           f"orbit(e0f0->e1f0)={swap_e_fix_f} orbit(e0f0->e1f1)={swap_both} C2_same={c2}")
    if do_wl2:
        h2, r = wl2([(adj, le, pA), (adj, le, pB)])
        out += f" C3_same={h2[0] == h2[1]} (2-WL rounds {r})"
        h3, r3 = wl2([(adj, le, pA), (adj, le, pC)])
        out += f" control_C3_same(e0f0 vs e1f1)={h3[0] == h3[1]}"
    out += f" [{time.time()-t0:.1f}s]"
    print(out, flush=True)

if __name__ == '__main__':
    print("audit A-06: pairs (e^0,f^0) vs (e^1,f^0) over a 2-edge cut {e,f}")
    for T in (0, 1):
        test("K4-e + K4-e", (K4(), K4()), T)
        test("K33-e + K33-e", (K33(), K33()), T)
        test("K4-e + K33-e", (K4(), K33()), T)
        test("cube-e + cube-e", (cube(), cube()), T)
        test("Petersen-e + Petersen-e", (petersen_kneser(), petersen_kneser()), T)
