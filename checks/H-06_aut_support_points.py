"""H-06, second run (audit m1): the Aut(G^S)-support of the points of blocks of dimension n-2.

Claim checked (note notes/h/H-06-def19-on-the-program.md, section 4, Lemma 5; derived):
for a point p of a block beta = E_j(S_0), dim S_0 = n-2, with i the other outside direction,
the 2^(n-2) four-cycles Z_x = {x, x+e_j, x+e_i+e_j, x+e_i}, x in S_0, partition the vertex set,
are pairwise edge-disjoint, lie in the cycle space, and meet beta in exactly one edge each; so
every cycle flip rho_{Z_x} is an automorphism of G^S that moves p, and an atom set T fixed
pointwise by rho_{Z_x} exists for every |T| < 2^(n-2).  Hence s(p) >= 2^(n-2).

Per input (Pago's convention, the A-10 generator and RunLit, unchanged) and per point p of every
activated block of dimension n-2:
  A. sup_CFI(p) = beta (single-edge flips applied to p in HF(E^));
  B. the Z_x: vertex partition, edge-disjointness, even degrees, |Z_x cap beta| = 1;
  C. rho_{Z_x}(p) != p for every x (flip applied to the object);
  D. for atom sets T of size 2^(n-2) - 1 (random, and adversarial: one gadget atom in each of
     2^(n-2)-1 of the cycles' vertex sets), some Z_x is untouched; its flip, applied to the atoms
     of the input as an automorphism, fixes every atom of T and moves p;
  E. p fails Def 17 (Universe of checks/H-06_def17_on_program.py): (1), (2) as predicted for
     d = n-2 (n >= 4).
Run: python3 -I checks/H-06_aut_support_points.py [n ...]     (default 4 5 6)
"""
import importlib.util
import os
import random
import sys

sys.setrecursionlimit(1000000)
_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("h06", os.path.join(_here, "H-06_def17_on_program.py"))
h06 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(h06)
_a10 = h06._a10
FS = frozenset


def main():
    rng = random.Random(20261207 + 66)
    ns = [int(a) for a in sys.argv[1:]] or [4, 5, 6]
    print("H-06 (m1): Aut-support of points of (n-2)-dimensional blocks, Pago's convention")
    for n in ns:
        V = 1 << n
        for parity in (0, 1):
            S = set(v for v in range(V) if rng.random() < 0.5)
            if len(S) % 2 != parity:
                S ^= {0}
            U, Rp, info = _a10.pago_structure(n, S, rng)
            r = _a10.RunLit(U, Rp)
            out = r.run()
            assert out == (len(S) % 2 == 0)
            label = info["label"]
            atom_of = {lab: a for a, lab in label.items()}
            edges = [(x, j) for x in range(V) for j in range(n) if not (x >> j) & 1]
            eidx = {e: k for k, e in enumerate(edges)}
            m = len(edges)

            def ekey(y, d):                       # the edge {y, y+e_d} as (lower end, d)
                return (y & ~(1 << d), d)

            def flip_atom(a, F):                  # F: set of edges (lower end, direction)
                lab = label[a]
                if lab[0] == "e":
                    return atom_of[("e", lab[1], lab[2] ^ (lab[1] in F))]
                _, v, X = lab
                mask = 0
                for d in range(n):
                    if ekey(v, d) in F:
                        mask |= 1 << d
                return atom_of.get(("v", v, X ^ mask))   # None if outside G^S

            def flip(x, F, memo):
                if x in memo:
                    return memo[x]
                y = FS(flip(c, F, memo) for c in x) if isinstance(x, FS) else flip_atom(x, F)
                memo[x] = y
                return y

            ex = {k[0]: v for k, v in r.f["ex"].items()}
            blocks = [b for b in r.f["BL"][()] if len(ex[b]) == n - 2]
            Uv = h06.Universe(m)

            def Phi(x):                            # points contain edge atoms only
                if isinstance(x, FS):
                    return Uv.set_(Phi(c) for c in x)
                lab = label[x]
                return Uv.atom(eidx[lab[1]], lab[2])

            cntp = okA = okB = okC = okD = okE = 0
            for b in blocks:
                bedges = set()
                for pr in b:
                    bedges.add(label[next(iter(pr))][1])
                j = next(iter(bedges))[1]
                S0 = sorted(x for (x, d) in bedges)       # lower ends: the face with x_j = 0
                fixed = [d for d in range(n) if d != j and len(set((x >> d) & 1 for x in S0)) == 1]
                assert len(fixed) == 1
                i = fixed[0]
                Z = {}
                for x in S0:
                    Z[x] = {ekey(x, j), ekey(x ^ (1 << j), i), ekey(x ^ (1 << i), j), ekey(x, i)}
                # B
                verts = [frozenset([x, x ^ (1 << j), x ^ (1 << i), x ^ (1 << i) ^ (1 << j)]) for x in S0]
                allv = set().union(*verts)
                eds = [e for x in S0 for e in Z[x]]
                deg_even = all(all(sum(1 for (y, d) in Z[x] if w in (y, y | (1 << d))) % 2 == 0
                                   for w in verts[k]) for k, x in enumerate(S0))
                B = (len(allv) == V and sum(len(v) for v in verts) == V and len(set(eds)) == len(eds)
                     and deg_even and all(len(Z[x] & bedges) == 1 for x in S0))
                for p in r.f["pts"][(b,)]:
                    cntp += 1
                    okB += B
                    # A: CFI-support via single-edge flips in HF(E^)
                    P = Phi(p)
                    supp = {edges[e] for e in range(m) if (Uv.sup(P) >> e) & 1}
                    okA += (supp == bedges)
                    # C
                    okC += all(flip(p, Z[x], {}) != p for x in S0)
                    # D
                    good = True
                    tries = []
                    gad = [a for a in U if label[a][0] == "v"]
                    eat = [a for a in U if label[a][0] == "e"]
                    size = (1 << (n - 2)) - 1
                    tries.append(rng.sample(gad + eat, size))
                    tries.append(rng.sample(gad, size))
                    adv = []
                    for x in S0[:size]:                  # one gadget atom in each of size cycles
                        cand = [a for a in gad if label[a][1] == x]
                        adv.append(rng.choice(cand))
                    tries.append(adv)
                    for T in tries:
                        pinned = set()
                        for a in T:
                            lab = label[a]
                            if lab[0] == "e":
                                pinned.add(lab[1])
                            else:
                                pinned |= {ekey(lab[1], d) for d in range(n)}
                        free = [x for x in S0 if not (Z[x] & pinned)]
                        if not free:
                            good = False
                            continue
                        F = Z[free[0]]
                        fixesT = all(flip_atom(a, F) is a for a in T)
                        auto = all(flip_atom(a, F) is not None for a in U)
                        good = good and fixesT and auto and flip(p, F, {}) != p
                    okD += good
                    # E
                    okE += (Uv.c1[P] == ((n - 2) % 2 == 1)) and (Uv.c2[P] == (n - 2 <= 2)) and not (
                        Uv.c1[P] is True and Uv.c2[P])
            print(f"n={n} |S|={len(S)} ({'even' if parity == 0 else 'odd'}) output={out}: "
                  f"blocks of dim n-2: {len(blocks)}, points: {cntp}; 2^(n-2) = {1 << (n - 2)}; "
                  f"A sup_CFI = beta: {okA}/{cntp}; B cycles partition V, edge-disjoint, even, "
                  f"one edge in beta: {okB}/{cntp}; C every Z_x-flip moves p: {okC}/{cntp}; "
                  f"D |T| = 2^(n-2)-1 leaves a cycle flip fixing T, moving p (3 sets T each): "
                  f"{okD}/{cntp}; E not CFI-symmetric, (1),(2) as row D: {okE}/{cntp}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
