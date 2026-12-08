# Audit of L-07: automorphisms of the bare CFI graph of STATE.md E1 (uncoloured, no e^0 e^1 edge,
# gadget vertices as vertices) over Q_n, against the Lean definitions transcribed below.
# For each graph automorphism: does it map atoms to atoms, and is its restriction to the atoms
# of the form flipAtom F o pi.atom with t(pi v) = t(v) + bdry F (pi v) (Lean's
# input_aut_eq_flipAtom_comp_cubeAut)? Also counts the colour-preserving automorphisms
# (atoms to atoms), which are the Lean notion: bijections of atoms preserving the neighbourhood family.
# Run: python3 -I audit_L-07_autos.py
import itertools, sys
def cube(n): return list(itertools.product((0, 1), repeat=n))
def mk(j, x): x = list(x); x[j] = 0; return (j, tuple(x))
def build(n, t):
    V = cube(n)
    E = sorted({mk(j, x) for x in V for j in range(n)})
    atoms = [(e, b) for e in E for b in (0, 1)]
    gad = []
    for v in V:
        for g in itertools.product((0, 1), repeat=n):
            if sum(g) % 2 == t[v]:
                gad.append(('g', v, g))
    verts = atoms + gad
    idx = {x: i for i, x in enumerate(verts)}
    adj = [set() for _ in verts]
    for (_, v, g) in gad:
        for j in range(n):
            a = (mk(j, v), g[j])
            adj[idx[('g', v, g)]].add(idx[a]); adj[idx[a]].add(idx[('g', v, g)])
    return V, E, atoms, gad, verts, idx, adj
def automorphisms(adj, colour=None):
    N = len(adj)
    deg = [len(a) for a in adj]
    col = colour or [0] * N
    # order: BFS from vertex 0 over components
    order, seen = [], set()
    for s in range(N):
        if s in seen: continue
        q = [s]; seen.add(s)
        while q:
            u = q.pop(0); order.append(u)
            for w in sorted(adj[u]):
                if w not in seen: seen.add(w); q.append(w)
    res = []
    m = {}; used = set()
    def rec(k):
        if k == N:
            res.append(dict(m)); return
        u = order[k]
        for c in range(N):
            if c in used or deg[c] != deg[u] or col[c] != col[u]: continue
            ok = True
            for w, cw in m.items():
                if (w in adj[u]) != (cw in adj[c]): ok = False; break
            if ok:
                m[u] = c; used.add(c); rec(k + 1); del m[u]; used.discard(c)
    rec(0)
    return res
def lean_form(n, t, V, E, phi):
    # phi: dict atom -> atom. Try every CubeAut (shift a, perm sigma).
    for sigma in itertools.permutations(range(n)):
        sinv = [sigma.index(k) for k in range(n)]
        for a in V:
            vert = lambda x: tuple((x[sinv[k]] + a[k]) % 2 for k in range(n))
            edge = lambda e: mk(sigma[e[0]], vert(e[1]))
            F = {}
            ok = True
            for e in E:
                for b in (0, 1):
                    img = phi[(e, b)]
                    if img[0] != edge(e): ok = False; break
                    f = (img[1] - b) % 2
                    if F.setdefault(edge(e), f) != f: ok = False; break
                if not ok: break
            if not ok: continue
            # F is indexed by edges (flip after pi.atom): flipAtom F (pi.atom (e,b)) = (pi e, b + F(pi e))
            bd = lambda w: sum(F.get(mk(j, w), 0) for j in range(n)) % 2
            if all(t[vert(v)] == (t[v] + bd(vert(v))) % 2 for v in V):
                return True
    return False
out = []
ok_all = True
for n, label, tfun in [(3, 't=0', lambda v: 0), (3, 't=delta_000', lambda v: 1 if v == (0, 0, 0) else 0),
                       (2, 't=0', lambda v: 0), (2, 't=delta_00', lambda v: 1 if v == (0, 0) else 0)]:
    V = cube(n); t = {v: tfun(v) for v in V}
    V, E, atoms, gad, verts, idx, adj = build(n, t)
    na = len(atoms)
    auts = automorphisms(adj)
    colour = [0] * na + [1] * len(gad)
    cauts = automorphisms(adj, colour)
    mixing = [m for m in auts if any(m[i] >= na for i in range(na))]
    restr = {tuple(m[i] for i in range(na)) for m in cauts}
    lean_ok = 0
    for r in restr:
        phi = {atoms[i]: atoms[r[i]] for i in range(na)}
        lean_ok += lean_form(n, t, V, E, phi)
    line = (f'n={n} {label}: vertices {len(verts)} (atoms {na}, gadget vertices {len(gad)}); '
            f'graph automorphisms {len(auts)}; mixing atoms and gadget vertices {len(mixing)}; '
            f'colour-preserving {len(cauts)}; distinct restrictions to atoms {len(restr)}; '
            f'of Lean form rho_F o pi^ with the charge condition {lean_ok}')
    print(line)
    if n == 3:
        ok_all &= (len(mixing) == 0 and len(auts) == len(cauts) == len(restr) == lean_ok)
print('n=3: every graph automorphism keeps atoms on atoms and its restriction has the Lean form:', ok_all)
