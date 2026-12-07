# line1_twist_check.py -- sanity checks for Line 1 (the CFI twist as a class).
# Standard library only. Run:  python line1_twist_check.py   (writes line1_twist_check.log)
#
# Methods:
# 1. For each test graph build the boundary map d: Z2^E -> Z2^V and compute ranks over F2.
# 2. Build the Cech coboundary delta: C0 = sum_v (even subsets of the edges at v) -> C1 = Z2^E and compute ranks.
# 3. Compare with the claims: ker d = ker delta = cycle space, coker d = one Z2 per component,
#    coker delta = one Z2 per component that has an edge.
# 4. Check that every proper subset of the vertex equations of a Tseitin system is solvable (connected graphs).
# 5. Build actual CFI graphs and test isomorphism by exhaustive backtracking: isomorphic iff total charge agrees.
# 6. Print sizes for hypercubes: CFI graph size N against the order of Aut(Q_n).
import itertools, math, random, sys
LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)

def rank_f2(rows):
    basis = {}; r = 0
    for x in rows:
        while x:
            p = x.bit_length() - 1
            if p in basis: x ^= basis[p]
            else: basis[p] = x; r += 1; break
    return r

def hypercube(n):
    V = list(range(1 << n)); E = [(u, u ^ (1 << i)) for u in V for i in range(n) if u < u ^ (1 << i)]
    return V, E
def complete(n):
    V = list(range(n)); return V, [(i, j) for i in V for j in V if i < j]
def bipartite(a, b):
    V = list(range(a + b)); return V, [(i, a + j) for i in range(a) for j in range(b)]
def cycle(n):
    V = list(range(n)); return V, [(i, (i + 1) % n) for i in V]
def path(n):
    V = list(range(n)); return V, [(i, i + 1) for i in range(n - 1)]
def petersen():
    V = list(range(10)); E = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)]
    return V, E
def union(*gs):
    V = []; E = []; off = 0
    for (v, e) in gs:
        V += [off + x for x in v]; E += [(off + a, off + b) for (a, b) in e]; off += len(v)
    return V, E

def components(V, E):
    par = {v: v for v in V}
    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in E: par[f(a)] = f(b)
    comps = {}
    for v in V: comps.setdefault(f(v), []).append(v)
    with_edge = {f(a) for a, b in E}
    return len(comps), len(with_edge)

def star(V, E):
    st = {v: [] for v in V}
    for k, (a, b) in enumerate(E): st[a].append(k); st[b].append(k)
    return st

out("== 1-3. Ranks over F2: boundary map d and Cech coboundary delta ==")
out("graph            |V|  |E|   c  c1 | rk d  dim ker d  dim coker d | dim C0  rk delta  dim H0  dim H1 | ok")
tests = [("Q2", hypercube(2)), ("Q3", hypercube(3)), ("Q4", hypercube(4)), ("Q5", hypercube(5)), ("Q6", hypercube(6)),
         ("K4", complete(4)), ("K33", bipartite(3, 3)), ("Petersen", petersen()), ("C7", cycle(7)), ("P5 (tree)", path(5)),
         ("K4+C5+K1+K2", union(complete(4), cycle(5), ([0], []), path(2)))]
allok = True
for name, (V, E) in tests:
    st = star(V, E); c, c1 = components(V, E)
    drows = [sum(1 << k for k in st[v]) for v in V]          # row v = incident edges
    rkd = rank_f2(drows)
    c0rows = [(1 << st[v][0]) | (1 << st[v][j]) for v in V for j in range(1, len(st[v]))]   # basis of even subsets of each star
    rkdel = rank_f2(c0rows); dimC0 = len(c0rows)
    kerd = len(E) - rkd; cokerd = len(V) - rkd; H0 = dimC0 - rkdel; H1 = len(E) - rkdel
    ok = (rkd == len(V) - c and kerd == len(E) - len(V) + c and cokerd == c and H0 == kerd and H1 == c1)
    allok &= ok
    out(f"{name:14s} {len(V):5d} {len(E):4d} {c:3d} {c1:3d} | {rkd:4d} {kerd:10d} {cokerd:12d} | {dimC0:6d} {rkdel:9d} {H0:7d} {H1:7d} | {ok}")
out("all rank claims hold:", allok)

out("")
out("== 4. Every proper subset of vertex equations is solvable (connected graphs) ==")
random.seed(20261206); ok4 = True; trials = 0
for name, (V, E) in tests[:10]:
    st = star(V, E); drows = {v: sum(1 << k for k in st[v]) for v in V}
    for _ in range(200):
        U = [v for v in V if random.random() < 0.7]
        if len(U) == len(V): U = U[:-1]
        trials += 1
        ok4 &= (rank_f2([drows[v] for v in U]) == len(U))      # restricted map onto Z2^U
    # and the full system has rank |V|-1: exactly one obstruction
    ok4 &= (rank_f2(list(drows.values())) == len(V) - 1)
out(f"random proper subsets tested: {trials}; restricted boundary map surjective in all, full map has corank 1: {ok4}")

out("")
out("== 5. CFI graphs: isomorphic iff total charge agrees (exhaustive backtracking) ==")
def cfi(V, E, t):
    st = star(V, E); adj = {}
    def add(a, b): adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    for k in range(len(E)):
        adj.setdefault(("e", k, 0), set()); adj.setdefault(("e", k, 1), set())
    for v in V:
        for S in itertools.product((0, 1), repeat=len(st[v])):
            if sum(S) % 2 == t[v] % 2:
                g = ("v", v, S); adj.setdefault(g, set())
                for k, s in zip(st[v], S): add(g, ("e", k, s))
    return adj
class Budget(Exception): pass
def iso(A, B, budget=3_000_000):
    if len(A) != len(B) or sorted(len(x) for x in A.values()) != sorted(len(x) for x in B.values()): return False
    start = next(iter(A)); order = [start]; seen = {start}
    for v in order:
        for w in sorted(A[v], key=repr):
            if w not in seen: seen.add(w); order.append(w)
    if len(order) != len(A): raise ValueError("A not connected")
    mapping = {}; used = set(); steps = [0]
    def rec(i):
        if i == len(order): return True
        v = order[i]; mn = [u for u in A[v] if u in mapping]
        cands = (B[mapping[mn[0]]] - used) if mn else (set(B) - used)
        for w in cands:
            steps[0] += 1
            if steps[0] > budget: raise Budget()
            if len(B[w]) != len(A[v]): continue
            if any(mapping[u] not in B[w] for u in mn): continue
            if sum(1 for x in B[w] if x in used) != len(mn): continue
            mapping[v] = w; used.add(w)
            if rec(i + 1): return True
            del mapping[v]; used.discard(w)
        return False
    sys.setrecursionlimit(10000)
    return rec(0), steps[0]
def run_cfi(name, V, E, charges):
    base = cfi(V, E, [0] * len(V)); good = 0; bad = 0; unk = 0; maxsteps = 0
    for t in charges:
        try:
            res, steps = iso(base, cfi(V, E, t)); maxsteps = max(maxsteps, steps)
            if res == (sum(t) % 2 == 0): good += 1
            else: bad += 1
        except Budget: unk += 1
    out(f"{name:6s} CFI graph vertices {len(base):3d}; charge vectors tested {len(charges):3d}: agree with total-charge rule {good}, disagree {bad}, budget exceeded {unk}; max search steps {maxsteps}")
V, E = complete(4); run_cfi("K4", V, E, [list(t) for t in itertools.product((0, 1), repeat=4)])
V, E = bipartite(3, 3); random.seed(1); run_cfi("K33", V, E, [[random.randint(0, 1) for _ in V] for _ in range(24)])
V, E = hypercube(3); random.seed(2); run_cfi("Q3", V, E, [[random.randint(0, 1) for _ in V] for _ in range(24)])

out("")
out("== 6. Hypercube sizes: CFI graph size N = 2^n (n + 2^(n-1)) against |Aut(Q_n)| = 2^n n! ==")
out("  n   |V|      |E|   cycle rank        N   log2 N   log2|Aut|   log2|Aut|/log2 N   log2 C(n,n/2)")
for n in [3, 4, 5, 6, 8, 10, 12, 16, 20, 32, 64]:
    Vn = 2 ** n; En = n * 2 ** (n - 1); N = Vn * (n + 2 ** (n - 1))
    la = n + math.lgamma(n + 1) / math.log(2); lN = math.log2(N)
    out(f"{n:3d} {Vn:8.3g} {En:8.3g} {En - Vn + 1:10.3g} {N:10.3g} {lN:8.1f} {la:10.1f} {la / lN:16.2f} {math.log2(math.comb(n, n // 2)):14.1f}")
open("line1_twist_check.log", "w").write("\n".join(LOG) + "\n")
