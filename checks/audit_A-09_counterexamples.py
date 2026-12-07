# Audit of A-09 (auditor 1): targeted tests of individual claims of
# notes/a/A-09-which-base-graphs.md. Uses the engine of checks/audit_A-09_independent.py
# (loaded by file path).
#
#  T1  Product lemma (note §2): "each factor carries (A0)-(A4)  =>  product satisfies (A0)-(A4)".
#      Factor P_4 with a legal but sparse split system and labels = edges (so its (A3), (A4) are
#      vacuous), times K_2. Test (A4) of the product, and what the gluing does.
#  T2  Note §2: "two splits of the full cycle commute only if they share a cut edge".
#      Classify the block splits that come from the splits of the full C_m (m = 6, 7) in C_m x K_2.
#  T3  Note §4, Cayley row: "elementary abelian 2-groups: admits when (A4) holds and |S| = O(log N)".
#      K_{8,8} = Cay(Z_2^4, odd-weight vectors): |S| = 8; check (A0)-(A4), size, the scheme, and
#      invariance under the full Aut(G) (necessary for (D)). Note §3 says K_{m,m} does not admit.
#  T4  Builder's three random Cay(Z_2^4, S), |S| = 6: invariance under the full Aut(G).
#  T5  Q_3 object counts for several charges (note §4 says "n = 3, 4: same counts as A-04").
#
# Run: python3 -I -u checks/audit_A-09_counterexamples.py > checks/audit_A-09_counterexamples.log
import importlib.util, itertools, math, os, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("eng", os.path.join(here, "audit_A-09_independent.py"))
eng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(eng)
fs = frozenset


def T1():
    print("== T1 product lemma: P_4 (sparse split system, labels = edges) x K_2")
    P4 = eng.Graph(range(4), [(0, 1), (1, 2), (2, 3)])
    s = lambda *a: fs(a)
    F = [s(0), s(1), s(2), s(3), s(0, 1), s(2, 3), s(0, 1, 2), s(1, 2, 3), s(0, 1, 2, 3)]
    Sig = {s(0, 1): {fs([s(0), s(1)])}, s(2, 3): {fs([s(2), s(3)])},
           s(0, 1, 2): {fs([s(0, 1), s(2)])}, s(1, 2, 3): {fs([s(1), s(2, 3)])},
           s(0, 1, 2, 3): {fs([s(0, 1, 2), s(3)]), fs([s(0), s(1, 2, 3)])}}
    S1 = eng.System(P4, {e: e for e in P4.E}, F, Sig)
    print("   factor P_4 axioms:", eng.check_axioms(S1))
    K2 = eng.connected_sets_factor(eng.complete_graph(2))
    S2 = eng.System(*K2)
    print("   factor K_2 axioms:", eng.check_axioms(S2))
    Sp = eng.product([(P4, {e: e for e in P4.E}, F, Sig), K2])
    ax = eng.check_axioms(Sp)
    print("   product axioms:", ax)
    bad = [b for b in Sp.blocks if len(Sp.SigB[b]) >= 2 and len(b) >= 2]
    for b in bad:
        sps = list(Sp.SigB[b])
        nc = sum(1 for x, y in itertools.combinations(sps, 2) if eng.commute(Sp, x, y))
        print(f"   block of {len(b)} edges: {len(sps)} splits, commuting pairs {nc}")
    pts, pb, sd, st = eng.build_points(Sp)
    print("   gluing by transitive closure over commuting pairs:", st,
          "classes per bad block:", sorted({len(pts[b]) for b in bad}))


def T2():
    for m in (6, 7):
        print(f"== T2 commuting splits of the full cycle C_{m} (inside C_{m} x K_2, block over the full cycle)")
        Sp = eng.product([eng.connected_sets_factor(eng.cycle_graph(m)), eng.connected_sets_factor(eng.complete_graph(2))])
        eng.check_axioms(Sp)
        full = fs(range(m))
        # the block: K_2-edges over the full cycle
        C = fs((x, 0) for x in range(m))
        (b,) = [bb for bb in Sp.Pi(C)]
        sps = list(Sp.SigB[b])

        def cutedges(sp):
            h0, h1 = tuple(sp)
            A = {e_[0] for e in h0 for e_ in e if e_[1] == 0}
            # A: cycle vertices under h0; cut edges of the cycle between A and complement
            return fs(fs([x, (x + 1) % m]) for x in range(m) if (x in A) != ((x + 1) % m in A))

        kinds = {}
        for x, y in itertools.combinations(sps, 2):
            cx, cy = cutedges(x), cutedges(y)
            if cx & cy:
                kind = 'share a cut edge'
            else:
                # interleaved iff the two cut edges of y lie on different arcs of x
                h0, _ = tuple(x)
                A = {e_[0] for e in h0 for e_ in e if e_[1] == 0}
                sides = set()
                for e in cy:
                    u, v = tuple(e)
                    sides.add((u in A) and (v in A))
                kind = 'interleaved' if len(sides) == 2 else 'nested (disjoint, not interleaved)'
            c = eng.commute(Sp, x, y)
            kinds.setdefault(kind, [0, 0])[0 if c else 1] += 1
        print(f"   {len(sps)} splits; pairs by kind: [commute, do not commute]:", kinds)


def T3():
    print("== T3 K_{8,8} = Cay(Z_2^4, the 8 odd-weight vectors), coset system")
    odd = [x for x in range(16) if bin(x).count('1') % 2 == 1]
    S = eng.cayley_Z2(4, odd)
    eng.run_instance("K_{8,8} as Cay(Z_2^4, odd vectors)", S, ncharges=4, aut=False)
    # |Aut(K_{8,8})| = 2 (8!)^2: too many to enumerate. Every transposition of two vertices on one
    # side is an automorphism; test invariance under all of them.
    even = [x for x in range(16) if bin(x).count('1') % 2 == 0]
    trans = []
    for side in (even, odd):
        for a, b in itertools.combinations(side, 2):
            g = {v: v for v in range(16)}; g[a], g[b] = b, a
            assert all(fs(g[v] for v in e) in set(S.G.E) for e in S.G.E)
            trans.append(g)
    bad = eng.invariance(S, trans)
    print(f"   {len(trans)} transpositions within a side (all automorphisms); not preserving: F {bad['F']}, "
          f"labels {bad['labels']}, Sigma {bad['Sigma']}")


def T4():
    for gens in ([6, 9, 10, 11, 12, 14], [3, 5, 9, 11, 14, 15], [4, 5, 7, 8, 9, 12]):
        S = eng.cayley_Z2(4, gens)
        eng.check_axioms(S)
        auts = eng.automorphisms(S.G, time_cap=300)
        bad = eng.invariance(S, auts)
        print(f"== T4 Cay(Z_2^4, {gens}): |Aut(G)|={len(auts)}; automorphisms not preserving F {bad['F']}, "
              f"labels {bad['labels']}, Sigma {bad['Sigma']}")


def T5():
    print("== T5 Q_3 counts of non-leaf tuples and |tc(entries, point sets)| for several charges")
    S = eng.product([eng.connected_sets_factor(eng.complete_graph(2))] * 3)
    eng.check_axioms(S)
    pts, pb, sd, st = eng.build_points(S)
    V = S.G.V

    def tc(objs):
        seen, stack = set(), list(objs)
        while stack:
            o = stack.pop()
            if o in seen:
                continue
            seen.add(o)
            if isinstance(o, frozenset):
                stack.extend(o)
        return len(seen)
    for name, t in (("t = 0", {v: 0 for v in V}), ("t = 1 everywhere (even total)", {v: 1 for v in V}),
                    ("t = e_0 (odd)", {v: int(v == V[0]) for v in V}),
                    ("t = 1 except one vertex (odd)", {v: int(v != V[0]) for v in V})):
        acc, nu, _ = eng.run_scheme(S, pts, pb, t, check_lemmaB=False)
        nl = sum(len(x) for C, x in nu.items() if len(C) > 1)
        print(f"   {name}: accept={acc} non-leaf tuples={nl} |tc|={tc(list(nu.values()) + list(pts.values()))}")


def T6():
    """Note §2: 'One choice works in every factor: regions the connected vertex sets, splits the
    2-partitions into connected parts, labels the edges. (A0)-(A3) hold for every connected factor.
    (A4) must be checked per factor.' With labels = edges every block of the factor is one edge, so
    the factor's own (A4) is vacuous. What the product needs is that the splits of each factor
    REGION commute in a connected way. Search connected graphs on 5 vertices for a region where
    this fails; then test (A4) and the gluing in H x K_2."""
    print("== T6 connected-sets factors: is the commuting graph on the splits of every region connected?")
    found = []
    pairs = list(itertools.combinations(range(5), 2))
    seen_degseq = set()
    for mask in range(1, 1 << len(pairs)):
        E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
        H = eng.Graph(range(5), E)
        if len(H.adj) < 5:
            continue
        G, lab, F, Sig = eng.connected_sets_factor(H)
        if fs(range(5)) not in set(F):
            continue
        Fs = set(F)

        def rcommute(s, r):
            for (a, b) in ((s, r), (r, s)):
                for h in a:
                    if any(h <= x for x in b):
                        continue
                    if fs(h & x for x in b) not in Sig[h]:
                        return False
            return True
        bad_region = None
        for A in F:
            sps = list(Sig[A])
            if len(sps) < 2:
                continue
            adj = {s: set() for s in sps}
            for s, r in itertools.combinations(sps, 2):
                if rcommute(s, r):
                    adj[s].add(r); adj[r].add(s)
            seen = {sps[0]}; st = [sps[0]]
            while st:
                x = st.pop()
                for y in adj[x]:
                    if y not in seen:
                        seen.add(y); st.append(y)
            if len(seen) != len(sps):
                bad_region = A
                break
        if bad_region is not None:
            key = tuple(sorted(sorted(len(H.adj[v]) for v in range(5))))
            if key not in seen_degseq:
                seen_degseq.add(key)
                found.append((E, bad_region))
    print(f"   graphs on 5 vertices with such a region (one per degree sequence): {len(found)}")
    for E, A in found[:3]:
        print(f"   edges {E}: region {sorted(A)}")
    if found:
        E, A = min(found, key=lambda x: len(x[0]))
        H = eng.Graph(range(5), E)
        Sp = eng.product([eng.connected_sets_factor(H), eng.connected_sets_factor(eng.complete_graph(2))])
        ax = eng.check_axioms(Sp)
        print(f"   H x K_2 with H = {E} (connected sets x K_2): axioms {ax}")
        pts, pb, sd, st = eng.build_points(Sp)
        print("   gluing:", st, "max classes per block:", max(len(p) for p in pts.values()))


def T7():
    """Note §3: 'K_m as a Cayley graph of Z_2^r (m = 2^r) satisfies (A0)-(A4) and (S); not Sym_m-invariant.'"""
    print("== T7 K_8 = Cay(Z_2^3, all 7 nonzero vectors), coset system")
    S = eng.cayley_Z2(3, list(range(1, 8)))
    eng.run_instance("K_8 as Cay(Z_2^3, Z_2^3 - 0)", S, ncharges=4, aut=False)
    trans = []
    for a, b in itertools.combinations(range(8), 2):
        g = {v: v for v in range(8)}; g[a], g[b] = b, a
        trans.append(g)
    bad = eng.invariance(S, trans)
    print(f"   28 transpositions (automorphisms of K_8); not preserving: F {bad['F']}, labels {bad['labels']}, "
          f"Sigma {bad['Sigma']}")


def T8():
    """Note §5(a): 'on Q_n ... the total is O(5^n) = O(|V|^{2.33}) objects ... polynomial in |V|, not only
    in N ~ |V|^2/2'. Compare with the active-object counts of A-07 §6 (even input), copied from that note."""
    print("== T8 A-07 active objects (even input, from notes/a/A-07 §6) against 5^n, |V|^2.33 and N")
    a07 = {3: 480, 4: 2248, 5: 10090, 6: 44398, 7: 190836}
    for n, act in a07.items():
        V = 2 ** n; N = V * (n + V // 2)
        print(f"   n={n}: |V|={V} N={N} N/|V|^2={N / V ** 2:.3f} active={act} active/5^n={act / 5 ** n:.2f} "
              f"active/|V|^2.33={act / V ** 2.33:.2f} active/N^(log_4 5)={act / N ** math.log(5, 4):.2f}")


if __name__ == '__main__':
    T1(); T2(); T3(); T4(); T5(); T6(); T7(); T8()
