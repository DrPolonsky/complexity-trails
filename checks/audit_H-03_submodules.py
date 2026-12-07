"""Audit of H-03 (auditor 1): independent recomputation of the invariant subspaces.

Run: python3 -I checks/audit_H-03_submodules.py > checks/audit_H-03_submodules.log

Written from the definitions, not from checks/H-03_submodules.py.
F = F_2^E for Q_n, vectors as ints over a list of edges (frozensets of two vertices).

  A. Named subspaces, n = 2..5: Z = kernel of the boundary map (computed as the
     solution space of the vertex equations), B = span of the stars, J, W = even
     weight, D = span of the direction classes, D0 = even sums of them. Dimensions of
     Z, B, D, D0, Z cap B, Z + B, D cap Z; D in B; all-ones in Z; B = Z^perp (dims and
     orthogonality); Z = span of 4-cycles; vectors fixed by all translations = D.
  B. n = 2, 3: all invariant subspaces WITHOUT the p-group fact: every submodule is a
     sum of cyclic submodules span(G x); enumerate all x, then close under sums.
  C. n = 2..5: lattice by covers. A cover N of M (N/M simple) contains x with x + M
     fixed by a Sylow 2-subgroup P, and then N = M + span(G x). So the covers of M are
     the inclusion-minimal members of {M + span(G x) : x + M nonzero and P-fixed}.
     Breadth-first search over covers from 0. Gives the count, the counts by
     dimension, the minimal and maximal submodules, the socle, and the composition
     factor dimensions along two different maximal chains.
"""
from itertools import permutations, product
import time
import sys


def cube(n):
    V = list(product((0, 1), repeat=n))
    E = []
    for v in V:
        for i in range(n):
            if v[i] == 0:
                w = list(v); w[i] = 1
                E.append(frozenset((v, tuple(w))))
    return V, E, {e: k for k, e in enumerate(E)}


def apply(s, t, v):
    w = [0] * len(v)
    for i, b in enumerate(v):
        w[s[i]] = b
    return tuple(a ^ b for a, b in zip(w, t))


def eperm(E, idx, s, t):
    out = []
    for e in E:
        a, b = tuple(e)
        out.append(idx[frozenset((apply(s, t, a), apply(s, t, b)))])
    return out


_TAB = {}


def act(p, x):
    """Apply the edge permutation p (a list) to the vector x, by byte lookup tables."""
    T = _TAB.get(id(p))
    if T is None:
        m = len(p)
        T = []
        for b in range(0, m, 8):
            row = []
            for byte in range(256):
                y = 0
                for j in range(8):
                    if (byte >> j) & 1 and b + j < m:
                        y |= 1 << p[b + j]
                row.append(y)
            T.append(row)
        _TAB[id(p)] = T
        _KEEP.append(p)
    y = 0
    i = 0
    while x:
        y |= T[i][x & 255]
        x >>= 8
        i += 1
    return y


_KEEP = []


# ---------- F_2 linear algebra: a subspace is a reduced echelon dict {pivot: row},
# every row has its pivot as its highest bit, and no row has a bit at another pivot.
def insert(S, v):
    """Add v to the reduced echelon S in place; return True if the dimension grew."""
    for p in sorted(S, reverse=True):
        if (v >> p) & 1:
            v ^= S[p]
    if not v:
        return False
    h = v.bit_length() - 1
    for p in list(S):
        if (S[p] >> h) & 1:
            S[p] ^= v
    S[h] = v
    return True


def nf(S, v):
    """Normal form of v modulo the span of S (linear in v)."""
    for p in sorted(S, reverse=True):
        if (v >> p) & 1:
            v ^= S[p]
    return v


def key(S):
    return frozenset(S.values())


def span(vs):
    S = {}
    for v in vs:
        insert(S, v)
    return S


def closure(S0, xs, gens):
    S = dict(S0)
    todo = [x for x in xs if insert(S, x)]
    # the rows added are linear combinations of x's and S0; apply generators to the
    # added vectors as they were inserted (before reduction): store originals
    stack = list(xs)
    seen_dim = len(S)
    stack = list(xs)
    while stack:
        v = stack.pop()
        for g in gens:
            w = act(g, v)
            if insert(S, w):
                stack.append(w)
    return S


def subset(A, B):
    return all(nf(B, v) == 0 for v in A.values())


def dot(a, b):
    return bin(a & b).count("1") & 1


def main():
    print("Audit H-03: invariant subspaces, independent code")
    for n in range(2, 6):
        t0 = time.time()
        V, E, idx = cube(n)
        m = len(E)
        ident = tuple(range(n))
        zero = tuple([0] * n)
        unit = [tuple(1 if j == i else 0 for j in range(n)) for i in range(n)]
        transp = []
        for a in range(n):
            for b in range(a + 1, n):
                s = list(range(n)); s[a], s[b] = b, a
                transp.append(tuple(s))
        # generators of Aut(Q_n): translation by e_1, transposition (1 2), the n-cycle
        ncyc = tuple((i + 1) % n for i in range(n))
        gens = [eperm(E, idx, ident, unit[0]), eperm(E, idx, transp[0], zero), eperm(E, idx, ncyc, zero)]
        allg = [eperm(E, idx, ident, u) for u in unit] + [eperm(E, idx, s, zero) for s in transp]
        Gset = {tuple(range(m))}
        fr = [tuple(range(m))]
        while fr:
            p = fr.pop()
            for g in gens:
                q = tuple(g[p[k]] for k in range(m))
                if q not in Gset:
                    Gset.add(q); fr.append(q)
        print(f"   group generated by the 3 generators: order {len(Gset)}")
        tr = [eperm(E, idx, ident, u) for u in unit]
        # Sylow 2-subgroup of Sym_n: n=2,3: <(1 2)>; n=4,5: dihedral <(1 2 3 4), (1 3)>
        if n <= 3:
            sylS = [(1, 0) + tuple(range(2, n))]
        else:
            c4 = (1, 2, 3, 0) + tuple(range(4, n))
            r = (2, 1, 0, 3) + tuple(range(4, n))
            sylS = [c4, r]
        Pg = tr + [eperm(E, idx, s, zero) for s in sylS]
        # order of P by closure on edge permutations
        Pset = {tuple(range(m))}
        fr = [tuple(range(m))]
        while fr:
            p = fr.pop()
            for g in Pg:
                q = tuple(g[p[k]] for k in range(m))
                if q not in Pset:
                    Pset.add(q); fr.append(q)
        print(f"\n===== n={n}, |E|={m}; |P| = {len(Pset)} =====")
        # ---------- A. named subspaces
        E_ = lambda e: 1 << idx[e]
        stars = [sum(E_(e) for e in E if v in e) for v in V]
        B = span(stars)
        # Z: x with even degree at every vertex: kernel of the vertex-incidence system
        # solve by elimination over the 'stars' as linear forms
        Z = kernel_of(stars, m)
        faces = []
        for v in V:
            for i in range(n):
                for j in range(i + 1, n):
                    if v[i] == 0 and v[j] == 0:
                        dirs = [i, j, i, j]
                        x = 0
                        w = v
                        for d in dirs:
                            u = list(w); u[d] ^= 1; u = tuple(u)
                            x |= E_(frozenset((w, u)))
                            w = u
                        faces.append(x)
        Fc = span(faces)
        dirc = [sum(E_(e) for e in E if [k for k in range(n) if tuple(e)[0][k] != tuple(e)[1][k]][0] == i) for i in range(n)]
        D = span(dirc)
        D0 = span([dirc[i] ^ dirc[i + 1] for i in range(n - 1)])
        allones = (1 << m) - 1
        J = span([allones])
        W = span([(1 << k) | (1 << (k + 1)) for k in range(m - 1)])

        def d_sum(a, b):
            return len(span(list(a.values()) + list(b.values())))

        def d_cap(a, b):
            return len(a) + len(b) - d_sum(a, b)
        orth = all(dot(z, b) == 0 for z in Z.values() for b in B.values())
        Tfix = kernel_map(tr, m)
        print(f"A. dim Z {len(Z)} (|E|-|V|+1 = {m - len(V) + 1}); dim B {len(B)}; Z = span of faces: {key(Z) == key(Fc)};"
              f" Z orth B and dims add to |E|: {orth and len(Z) + len(B) == m}")
        print(f"   dim D {len(D)}, dim D0 {len(D0)}, dim J {len(J)}, dim W {len(W)}; dim(Z cap B) {d_cap(Z, B)};"
              f" dim(Z+B) {d_sum(Z, B)}; dim(D cap Z) {d_cap(D, Z)}; D in B: {subset(D, B)}; J in Z: {nf(Z, allones) == 0};"
              f" T-fixed = D: {key(Tfix) == key(D)}")
        # invariance of the named subspaces
        named = {"Z": Z, "B": B, "D": D, "D0": D0, "J": J, "W": W}
        for nm, S in named.items():
            assert all(nf(S, act(g, v)) == 0 for g in allg for v in S.values()), nm
        # ---------- A2. closure of the named list under +, cap, perp
        Fsp = span([1 << k for k in range(m)])
        cl = {}
        for S in [{}, Fsp, Z, B, J, W, D, D0]:
            cl[key(S)] = S
        changed = True
        while changed:
            changed = False
            items = list(cl.values())
            new = []
            for S1 in items:
                new.append(perp(S1, m))
                for S2 in items:
                    new.append(span(list(S1.values()) + list(S2.values())))
                    new.append(perp(span(list(perp(S1, m).values()) + list(perp(S2, m).values())), m))
            for S in new:
                if key(S) not in cl:
                    cl[key(S)] = S; changed = True
        print(f"A2. closure of {{0,F,Z,B,J,W,D,D0}} under +, cap, perp: {len(cl)} subspaces; dims {sorted(len(S) for S in cl.values())}")
        # ---------- B. exhaustive for n <= 3
        if n <= 3:
            cyc = {}
            for x in range(1, 1 << m):
                S = closure({}, [x], gens)
                cyc[key(S)] = S
            allsub = {key({}): {}}
            allsub.update(cyc)
            changed = True
            while changed:
                changed = False
                ks = list(allsub.items())
                for k1, S1 in ks:
                    for k2, S2 in ks:
                        S = span(list(S1.values()) + list(S2.values()))
                        k = key(S)
                        if k not in allsub:
                            allsub[k] = S; changed = True
            print(f"B. exhaustive: {len(cyc)} distinct nonzero cyclic submodules; {len(allsub)} submodules in all")
            exhaustive = set(allsub)
        # ---------- C. covers
        found = {key({}): {}}
        covers = {}
        queue = [key({})]
        maxfix = 0
        while queue:
            k = queue.pop()
            M = found[k]
            K = fixed_mod(Pg, M, m)  # basis of a complement of M in {x : g x + x in M}
            maxfix = max(maxfix, len(K))
            cands = {}
            for mask in range(1, 1 << len(K)):
                x = 0
                for j in range(len(K)):
                    if (mask >> j) & 1:
                        x ^= K[j]
                N = closure(M, [x], gens)
                cands[key(N)] = N
            mins = [kk for kk, N in cands.items()
                    if not any(len(N2) < len(N) and subset(N2, N) for kk2, N2 in cands.items())]
            covers[k] = mins
            for kk in mins:
                if kk not in found:
                    found[kk] = cands[kk]
                    queue.append(kk)
        dims = {}
        for k, S in found.items():
            dims[len(S)] = dims.get(len(S), 0) + 1
        print(f"C. lattice by covers: {len(found)} invariant subspaces; max dim of P-fixed quotient {maxfix}")
        print(f"   by dimension: {dict(sorted(dims.items()))}")
        if n <= 3:
            print(f"   equals the exhaustive set: {set(found) == exhaustive}")
        zk = key({})
        minimal = covers[zk]
        print(f"   minimal nonzero: dims {sorted(len(found[k]) for k in minimal)};"
              f" J minimal: {key(J) in minimal}; D0 minimal: {key(D0) in minimal}")
        soc = span([v for k in minimal for v in found[k].values()])
        print(f"   socle dim {len(soc)}; socle = D: {key(soc) == key(D)}; socle = J: {key(soc) == key(J)}")
        Fk = key(span([1 << k for k in range(m)]))
        maximal = [k for k, c in covers.items() if Fk in c]
        print(f"   maximal proper: dims {sorted(len(found[k]) for k in maximal)}; W maximal: {key(W) in maximal};"
              f" D0^perp maximal: {any(len(found[k]) == m - len(D0) and all(dot(v, d) == 0 for v in found[k].values() for d in D0.values()) for k in maximal)}")
        # two maximal chains: always the first / the last cover
        for pick in (0, -1):
            k = zk
            dl = [0]
            while k != Fk:
                cs = sorted(covers[k], key=lambda kk: (len(found[kk]), sorted(found[kk].values())))
                k = cs[pick]
                dl.append(len(found[k]))
            facs = [dl[i + 1] - dl[i] for i in range(len(dl) - 1)]
            mult = {}
            for f in facs:
                mult[f] = mult.get(f, 0) + 1
            print(f"   maximal chain ({'first' if pick == 0 else 'last'} covers): length {len(facs)}, factor dims {dict(sorted(mult.items()))}")
        print(f"   named subspaces in the lattice: {all(key(S) in found for S in named.values())}")
        # perp-closed
        pc = all(key(perp(S, m)) in found for S in found.values())
        print(f"   lattice closed under perp: {pc}; time {time.time() - t0:.1f}s")
        sys.stdout.flush()


def kernel_of(forms, m):
    """Basis (as echelon dict) of {x in F_2^m : f.x = 0 for all f in forms}."""
    R = span(forms)  # reduced echelon of the forms
    piv = set(R)
    basis = []
    for f in range(m):
        if f in piv:
            continue
        x = 1 << f
        for p, r in R.items():
            if (r >> f) & 1:
                x |= 1 << p
        basis.append(x)
    K = span(basis)
    assert all(dot(x, r) == 0 for x in K.values() for r in forms)
    assert len(K) + len(R) == m
    return K


def perp(S, m):
    return kernel_of(list(S.values()), m)


def kernel_map(gs, m):
    """{x : g x = x for all g}."""
    # solve linear system: for each g, (g x + x) = 0. Columns: images of unit vectors.
    cols = []
    for k in range(m):
        e = 1 << k
        c = 0
        for j, g in enumerate(gs):
            c |= (act(g, e) ^ e) << (j * m)
        cols.append(c)
    return nullspace(cols, m)


def nullspace(cols, m):
    rows = {}
    ker = []
    for k in range(m):
        v, u = cols[k], 1 << k
        while v:
            h = v.bit_length() - 1
            if h in rows:
                v ^= rows[h][0]
                u ^= rows[h][1]
            else:
                rows[h] = (v, u)
                break
        if not v:
            ker.append(u)
    return span(ker)


def fixed_mod(gs, M, m):
    """Complement of M in {x : g x + x in M for all g in gs}, as a list of vectors."""
    cols = []
    for k in range(m):
        e = 1 << k
        c = 0
        for j, g in enumerate(gs):
            c |= nf(M, act(g, e) ^ e) << (j * m)
        cols.append(c)
    K = nullspace(cols, m)
    S = dict(M)
    comp = []
    for v in K.values():
        if insert(S, v):
            comp.append(v)
    return comp


if __name__ == "__main__":
    main()
