#!/usr/bin/env python3
"""A-06: test of C^n-homogeneity for pairs in preordered CFI graphs.

Claim tested (note notes/a/A-06-thm40-gap.md, Part 3a):
  If the base graph G has a 2-edge cut {e,f}, then the pairs (e^0,f^0) and
  (e^1,f^0) of the preordered CFI graph G^T lie in different orbits of
  Aut(G^T) (= flips by the cycle space, ker d), but they can have the same
  C^2-type and the same C^3-type.

Method.
  * Atoms: gadget vertices v^X (X subset of E(v), |X| = t(v) mod 2) and edge
    atoms e^0, e^1. v^X is adjacent to e^1 for e in X and to e^0 for e in
    E(v)\\X (Def. 1 and 3 of Dawar, Richerby, Rossman 2008).
  * The preorder is encoded by colouring every atom with the index of its
    class (v^* or e^*). The classes are definable from the preorder in C^2,
    so this does not change C^2- or C^3-types.
  * Orbits: a flip F maps (e^0,f^0) to (e^1,f^0) iff F_e=1, F_f=0. We solve
    dF = 0, F_e = 1, F_f = 0 over GF(2).
  * C^2-types: colour refinement (1-WL) run in lockstep on the two pinned
    structures with a shared colour palette.
  * C^3-types: folklore 2-WL on pairs, in lockstep, shared palette. Equal
    stable colour histograms <=> the two pinned structures are C^3-equivalent
    (Cai, Fuerer, Immerman 1992; standard, not re-proved here).
  * Positive control: the same test on bases where one side of the cut is
    small, where the pins should be distinguished.
"""
import itertools, sys, time

def petersen():
    outer = [(i, (i + 1) % 5) for i in range(5)]
    spokes = [(i, i + 5) for i in range(5)]
    inner = [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return 10, outer + spokes + inner

def k4():
    return 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

def k33():
    return 6, [(i, j) for i in range(3) for j in range(3, 6)]

def glue(part1, part2):
    """Two copies of 3-regular graphs, each minus one edge (a,b), joined by
    a-a' and b-b'. Returns (n, edges, e, f) with {e,f} the 2-edge cut."""
    n1, E1 = part1
    n2, E2 = part2
    a, b = E1[0]
    a2, b2 = E2[0]
    edges = [tuple(sorted(x)) for x in E1[1:]]
    edges += [tuple(sorted((x + n1, y + n1))) for (x, y) in E2[1:]]
    e = tuple(sorted((a, a2 + n1)))
    f = tuple(sorted((b, b2 + n1)))
    edges += [e, f]
    return n1 + n2, sorted(edges), e, f

def cfi(n, edges, T):
    """Atoms and adjacency of G^T. Returns atoms list, class index, adj set."""
    inc = {v: [e for e in edges if v in e] for v in range(n)}
    atoms, cls = [], []
    for v in range(n):
        for r in range(len(inc[v]) + 1):
            for X in itertools.combinations(inc[v], r):
                if r % 2 == (1 if v in T else 0):
                    atoms.append(('v', v, frozenset(X)))
                    cls.append(v)
    for i, e in enumerate(edges):
        for bit in (0, 1):
            atoms.append(('e', e, bit))
            cls.append(n + i)
    idx = {a: i for i, a in enumerate(atoms)}
    adj = set()
    for a in atoms:
        if a[0] == 'v':
            _, v, X = a
            for e in inc[v]:
                b = idx[('e', e, 1 if e in X else 0)]
                adj.add((idx[a], b)); adj.add((b, idx[a]))
    return atoms, cls, adj, idx

def cycle_flip_exists(n, edges, e, f):
    """Is there F in ker(d) with F_e = 1 and F_f = 0? Gaussian elimination."""
    m = len(edges)
    rows = []
    for v in range(n):
        rows.append([1 if v in ed else 0 for ed in edges] + [0])
    ie, jf = edges.index(e), edges.index(f)
    r = [0] * (m + 1); r[ie] = 1; r[m] = 1; rows.append(r)
    r = [0] * (m + 1); r[jf] = 1; r[m] = 0; rows.append(r)
    # solve over GF(2)
    piv = 0
    for c in range(m):
        p = next((i for i in range(piv, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[piv], rows[p] = rows[p], rows[piv]
        for i in range(len(rows)):
            if i != piv and rows[i][c]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[piv])]
        piv += 1
    return not any(all(x == 0 for x in row[:m]) and row[m] for row in rows)

def lockstep_1wl(structs):
    palette = {}
    cols = []
    for (N, cls, adj, pins) in structs:
        cols.append([palette.setdefault(('init', cls[x], pins.get(x, 0)), len(palette)) for x in range(N)])
    nbrs = [[[y for y in range(N) if (x, y) in adj] for x in range(N)] for (N, _, adj, _) in structs]
    while True:
        new = []
        for s, (N, _, _, _) in enumerate(structs):
            sig = [(cols[s][x], tuple(sorted(cols[s][y] for y in nbrs[s][x]))) for x in range(N)]
            new.append([palette.setdefault(sg, len(palette)) for sg in sig])
        if all(len(set(new[s])) == len(set(cols[s])) for s in range(len(structs))):
            cols = new
            break
        cols = new
    return [sorted(c) for c in cols]

def lockstep_2wl(structs):
    palette = {}
    cols = []
    for (N, cls, adj, pins) in structs:
        c = {}
        for x in range(N):
            for y in range(N):
                key = ('init', cls[x], cls[y], x == y, (x, y) in adj, pins.get(x, 0), pins.get(y, 0))
                c[(x, y)] = palette.setdefault(key, len(palette))
        cols.append(c)
    rounds = 0
    while True:
        rounds += 1
        new = []
        for s, (N, _, _, _) in enumerate(structs):
            c = cols[s]
            nc = {}
            for x in range(N):
                for y in range(N):
                    ms = tuple(sorted((c[(x, z)], c[(z, y)]) for z in range(N)))
                    nc[(x, y)] = palette.setdefault((c[(x, y)], ms), len(palette))
            new.append(nc)
        stable = all(len(set(new[s].values())) == len(set(cols[s].values())) for s in range(len(structs)))
        cols = new
        if stable:
            break
    return [sorted(c.values()) for c in cols], rounds

def run(name, part1, part2, do2wl=True):
    n, edges, e, f = glue(part1, part2)
    T = set()  # even CFI graph; the orbit question does not depend on T
    atoms, cls, adj, idx = cfi(n, edges, T)
    N = len(atoms)
    flip = cycle_flip_exists(n, edges, e, f)
    pinsA = {idx[('e', e, 0)]: 1, idx[('e', f, 0)]: 2}
    pinsB = {idx[('e', e, 1)]: 1, idx[('e', f, 0)]: 2}
    sA = (N, cls, adj, pinsA)
    sB = (N, cls, adj, pinsB)
    h1 = lockstep_1wl([sA, sB])
    eq1 = h1[0] == h1[1]
    line = f"{name}: |V|={n} |E|={len(edges)} atoms={N} cut={{{e},{f}}} flip_maps_pair={flip} C2_equal={eq1}"
    if do2wl:
        t0 = time.time()
        h2, rounds = lockstep_2wl([sA, sB])
        eq2 = h2[0] == h2[1]
        line += f" C3_equal={eq2} (2-WL rounds={rounds}, {time.time()-t0:.1f}s)"
    print(line, flush=True)
    return flip, eq1

if __name__ == '__main__':
    print("A-06 tuple-homogeneity check. Pairs (e^0,f^0) vs (e^1,f^0), {e,f} a 2-edge cut.")
    print("flip_maps_pair=False means: different orbits of Aut(G^T) (cycle-space flips).")
    print("C2_equal / C3_equal = True means: same C^2- / C^3-type of the pair.")
    run("K4-e + K4-e (control, small sides)", k4(), k4())
    run("K33-e + K33-e", k33(), k33())
    run("K4-e + Petersen-e (control, one small side)", k4(), petersen())
    run("Petersen-e + Petersen-e", petersen(), petersen())
