# Audit of L-08: compare the evaluated Lean graph `inputGraph t` (output of audit_L-08_eval.lean)
# with (i) the reference generator gadgets_from_charge of checks/A-04_hypercube_dp.py (main
# repository, read only) and (ii) my own transcription of STATE.md E1, written from its text:
# "two vertices e^0, e^1 for each edge, and for each vertex v one gadget vertex for each set S of
# edges at v with |S| = t(v) mod 2. The gadget vertex S is joined to e^1 for e in S and to e^0 for
# the other edges at v." Same naming for all three; exact equality of vertex sets and edge sets.
# Run: python3 -I audit_L-08_compare.py <lean output> <path to A-04_hypercube_dp.py>
import sys, importlib.util, itertools
out, ref = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location('a04ref', ref)
a04 = importlib.util.module_from_spec(spec); spec.loader.exec_module(a04)

def parse(line):
    head, body = line.split(' :: ')
    f = dict(kv.split('=') for kv in head.split())
    pairs = [p.split('|') for p in body.split(';')] if body else []
    return int(f['n']), int(f['m']), f, pairs

def tok(s):
    p = s.split(); return (p[0],) + tuple(int(x) for x in p[1:])

def reference(n, m):
    t = {v: (m >> v) & 1 for v in range(1 << n)}
    G = a04.gadgets_from_charge(n, t)
    atoms = {('A', b, j, c) for x in range(1 << n) for j in range(n)
             for (b, jj) in [a04.edge_of(x, j)] for c in (0, 1)}
    gad, edges = set(), set()
    for v, nbs in G.items():
        for nb in nbs:
            X = sum(c << j for (_, b, j, c) in nb)
            g = ('G', v, X); gad.add(g)
            for (_, b, j, c) in nb: edges.add(frozenset([('A', b, j, c), g]))
    return atoms | gad, edges

def e1(n, m):
    # my transcription of E1, by edge sets and subsets of edges, then renamed
    t = {v: (m >> v) & 1 for v in range(1 << n)}
    E = {frozenset([x, x ^ (1 << j)]) for x in range(1 << n) for j in range(n)}
    name_e = lambda e: (min(e), (min(e) ^ max(e)).bit_length() - 1)
    verts, edges = set(), set()
    for e in E:
        for c in (0, 1): verts.add(('A',) + name_e(e) + (c,))
    for v in range(1 << n):
        Ev = [e for e in E if v in e]
        for r in range(len(Ev) + 1):
            for S in itertools.combinations(Ev, r):
                if len(S) % 2 != t[v]: continue
                X = sum(1 << name_e(e)[1] for e in S)
                g = ('G', v, X); verts.add(g)
                for e in Ev:
                    c = 1 if e in S else 0
                    edges.add(frozenset([('A',) + name_e(e) + (c,), g]))
    return verts, edges

lines = [l for l in open(out).read().split('\n') if l.startswith('n=')]
ok = True; stats = {}
for l in lines:
    n, m, f, pairs = parse(l)
    lv = set()
    # the Lean vertex list is implicit in the pairs; vertex count from the header
    ordered = {(tok(a), tok(b)) for a, b in pairs}
    sym = all((b, a) in ordered for (a, b) in ordered)
    bip = all(a[0] != b[0] for (a, b) in ordered)
    ledges = {frozenset(p) for p in ordered}
    rv, re = reference(n, m)
    mv, me = e1(n, m)
    nverts = int(f['vertices']); card = int(f['card_type'])
    isolated_ok = (nverts == len(rv) == len(mv) == card)
    lean_vertices_in_edges = {x for e in ledges for x in e}
    res = (sym, bip, ledges == re == me, isolated_ok, lean_vertices_in_edges == rv == mv)
    ok &= all(res)
    stats.setdefault(n, [0, 0]); stats[n][0] += 1; stats[n][1] += all(res)
    if not all(res): print('MISMATCH', n, m, res)
for n, (a, b) in sorted(stats.items()):
    print(f'n={n}: {a} charges; Lean graph equal to the reference generator and to the E1 transcription '
          f'(vertex sets, edge sets, symmetric, no atom-atom or gadget-gadget edge): {b}/{a}')
print('ALL EQUAL' if ok else 'MISMATCH')
