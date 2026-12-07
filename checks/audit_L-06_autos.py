"""L-06 statement audit, two side checks.

1. Negative control for audit_L-06_transcription.py: the comparison with the reference
   detects a wrong charge (objects of t against reference objects of t + one vertex).
2. exists_eq_flipAtom_comp_cubeAut (Entries.lean), n = 2, 3: count the bijections of the
   atoms that map the input (the set of gadget neighbourhoods) to itself, by backtracking,
   and compare with the number of maps rho_F o pi-hat with dF = t + pi t (built from the
   Lean definitions of flipAtom, CubeAut.atom, bdry), and check that the two sets coincide.
Run: python3 -I audit_L-06_autos.py
"""
import itertools
import importlib.util
import sys

HERE = "/Users/andrewpolonsky/ai/CT/complexity-trails/.wt/l/checks/audit_L-06_transcription.py"
spec = importlib.util.spec_from_file_location("tr", HERE)
tr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tr)


def negative_control():
    n = 3
    L = tr.Lean(n)
    c = L.c
    ref = tr.load_ref()
    V = c['V']
    t = {v: 0 for v in V}
    t2 = dict(t)
    t2[V[0]] = 1
    U, R = tr.bare_input(L, t2)
    _, _, info = ref.procedure(U, R, record=False)

    def star(v):
        return frozenset(frozenset({('a', c['mk'](j, v), 0), ('a', c['mk'](j, v), 1)})
                         for j in range(n))
    memo = {}
    diff = sum(info['nu'][frozenset(star(v) for v in c['verts'](C))] !=
               L.entryAux(t, len(C[0]), C, memo) for C in c['subcubes'])
    print(flush=True, *["negative control n=3: subcubes whose entries differ (t vs t+e_v0): %d of %d"
          % (diff, len(c['subcubes']))])


def automorphisms(n, t):
    L = tr.Lean(n)
    c = L.c
    atoms = [('a', e, b) for e in c['E'] for b in (0, 1)]
    inp = set()
    for v in c['V']:
        inp |= L.gadget(t, v)
    inp = frozenset(inp)
    by_atom = {a: [X for X in inp if a in X] for a in atoms}
    sols = []

    subs = set()
    for X in inp:
        for r in range(1, len(X) + 1):
            for c_ in itertools.combinations(X, r):
                subs.add(frozenset(c_))

    def consistent(phi, a):
        # the hyperedges through the newly mapped atom: a fully mapped one must map to a
        # hyperedge; a partially mapped one must map inside some hyperedge
        for X in by_atom[a]:
            img = [phi[x] for x in X if x in phi]
            s = frozenset(img)
            if len(s) != len(img):
                return False
            if len(img) == len(X):
                if s not in inp:
                    return False
            elif s not in subs:
                return False
        return True

    def bt(k, phi, used):
        if k == len(atoms):
            sols.append(dict(phi))
            return
        a = atoms[k]
        for b in atoms:
            if b in used:
                continue
            phi[a] = b
            if consistent(phi, a):
                used.add(b)
                bt(k + 1, phi, used)
                used.discard(b)
            del phi[a]

    # search order: breadth first over co-occurrence, so each atom meets a mapped atom early
    order = [atoms[0]]
    seen = {atoms[0]}
    k = 0
    while len(order) < len(atoms):
        if k == len(order):
            nxt = next(a for a in atoms if a not in seen)
            order.append(nxt)
            seen.add(nxt)
            continue
        a = order[k]
        k += 1
        for X in by_atom[a]:
            for b in sorted(X):
                if b not in seen:
                    seen.add(b)
                    order.append(b)
    atoms_search = order

    def bt2(k, phi, used):
        if k == len(atoms_search):
            sols.append(dict(phi))
            return
        a = atoms_search[k]
        for b in atoms:
            if b in used:
                continue
            phi[a] = b
            if consistent(phi, a):
                used.add(b)
                bt2(k + 1, phi, used)
                used.discard(b)
            del phi[a]

    bt2(0, {}, set())
    # the maps rho_F o pi-hat with dF = t + pi t, from the Lean definitions
    mk = c['mk']
    V = c['V']
    E = c['E']

    def cvertex(shift, perm, x):          # CubeAut.vertex: k -> x(perm^-1 k) + shift k
        inv = {perm[k]: k for k in range(n)}
        return tuple((x[inv[k]] + shift[k]) % 2 for k in range(n))

    def cedge(shift, perm, e):            # CubeAut.edge
        return mk(perm[e[0]], cvertex(shift, perm, e[1]))
    good = set()
    for shift in itertools.product((0, 1), repeat=n):
        for perm in itertools.permutations(range(n)):
            for Fb in itertools.product((0, 1), repeat=len(E)):
                F = dict(zip(E, Fb))
                bd = {v: sum(F[mk(j, v)] for j in range(n)) % 2 for v in V}
                if all(t[cvertex(shift, perm, v)] == (t[v] + bd[cvertex(shift, perm, v)]) % 2
                       for v in V):
                    m = tuple((cedge(shift, perm, a[1]), (a[2] + F[cedge(shift, perm, a[1])]) % 2)
                              for a in atoms)
                    good.add(m)
    found = set(tuple((phi[a][1], phi[a][2]) for a in atoms) for phi in sols)
    print("n=%d t=%s: atom bijections preserving the input %d; maps rho_F pi-hat with dF=t+pi t %d;"
          " equal sets %s" % (n, "".join(str(t[v]) for v in V), len(found), len(good), found == good))


if __name__ == "__main__":
    negative_control()
    for n in (2, 3):
        c = tr.setup(n)
        V = c['V']
        t0 = {v: 0 for v in V}
        t1 = dict(t0)
        t1[V[0]] = 1
        for t in (t0, t1):
            automorphisms(n, t)
