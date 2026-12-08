# Second audit of A-09: rerun, with the first audit's own engine (checks/audit_A-09_independent.py,
# loaded by file path), the instances that the builder's second version added or changed:
# H(2,4), C_5 x C_6, C_4 x C_4, P_3^3, the T1 product, K_8, K_{8,8}, FQ_4; and the new
# automorphism counts C_4 x P_3, P_4 x P_4, K_4..K_7 (all subsets). For each: axioms,
# condition (R) of the factors, the scheme on random charges (both parities), Lemma B,
# |Aut(G)| enumerated from the graph alone, and how many automorphisms move the system.
# For K_{8,8} (|Aut| = 2 (8!)^2) only the 56 one-side transpositions are tested.
#
# Run: python3 -I -u checks/audit2_A-09_rerun.py > checks/audit2_A-09_rerun.log
import importlib.util, itertools, os, sys, time, math
from collections import defaultdict

here = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("eng", os.path.join(here, "audit_A-09_independent.py"))
eng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(eng)
fs = frozenset


def condition_R(F, Sig):
    def rc(s, r):
        for (a, b) in ((s, r), (r, s)):
            for h in a:
                if any(h <= x for x in b):
                    continue
                parts = fs(h & x for x in b)
                if not all(parts) or parts not in Sig.get(h, ()):
                    return False
        return True
    for A in F:
        sps = list(Sig.get(A, ()))
        if len(sps) < 2:
            continue
        adj = defaultdict(set)
        for s, r in itertools.combinations(sps, 2):
            if rc(s, r):
                adj[s].add(r); adj[r].add(s)
        seen = {sps[0]}; st = [sps[0]]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y); st.append(y)
        if len(seen) != len(sps):
            return False
    return True


def sparse_P4():
    P4 = eng.Graph(range(4), [(0, 1), (1, 2), (2, 3)])
    s = lambda *a: fs(a)
    F = [s(0), s(1), s(2), s(3), s(0, 1), s(2, 3), s(0, 1, 2), s(1, 2, 3), s(0, 1, 2, 3)]
    Sig = {C: set() for C in F}
    Sig.update({s(0, 1): {fs([s(0), s(1)])}, s(2, 3): {fs([s(2), s(3)])},
                s(0, 1, 2): {fs([s(0, 1), s(2)])}, s(1, 2, 3): {fs([s(1), s(2, 3)])},
                s(0, 1, 2, 3): {fs([s(0, 1, 2), s(3)]), fs([s(0), s(1, 2, 3)])}})
    return (P4, {e: e for e in P4.E}, F, Sig)


def main():
    print("A-09 audit 2: rerun of the new and changed instances with the first audit's engine")
    K = lambda q: eng.connected_sets_factor(eng.complete_graph(q))
    Cy = lambda m: eng.connected_sets_factor(eng.cycle_graph(m))
    P = lambda m: eng.connected_sets_factor(eng.path_graph(m))
    for name, facs, kw in (
            ("H(2,4) = K_4 x K_4", [K(4), K(4)], {}),
            ("C_5 x C_6, arcs", [Cy(5), Cy(6)], {}),
            ("C_4 x C_4, arcs", [Cy(4), Cy(4)], {}),
            ("grid P_3^3, intervals", [P(3)] * 3, {}),
            ("C_4 x P_3, arcs and intervals", [Cy(4), P(3)], {}),
            ("grid P_4 x P_4, intervals", [P(4)] * 2, {}),
            ("T1: sparse P_4 x K_2", [sparse_P4(), K(2)], {'aut': True})):
        print(f"   (R) of the factors: {[condition_R(f[2], f[3]) for f in facs]}")
        eng.run_instance(name, eng.product(facs), ncharges=6, **kw)
    for m in (4, 5, 6, 7):
        S = eng.System(*K(m))
        eng.check_axioms(S)
        auts = eng.automorphisms(S.G)
        bad = eng.invariance(S, auts)
        print(f"== K_{m}, all subsets: |Aut|={len(auts)}; not preserving F {bad['F']}, labels {bad['labels']}, "
              f"Sigma {bad['Sigma']}")
    eng.run_instance("FQ_4 = K_{4,4}, cosets", eng.cayley_Z2(3, [1, 2, 4, 7]), ncharges=8)
    eng.run_instance("K_8 = Cay(Z_2^3, all nonzero), cosets (all 8! automorphisms enumerated)",
                     eng.cayley_Z2(3, list(range(1, 8))), ncharges=4, aut_time=600)
    odd = [x for x in range(16) if bin(x).count('1') % 2 == 1]
    S = eng.cayley_Z2(4, odd)
    eng.run_instance("K_{8,8} = Cay(Z_2^4, odd vectors), cosets", S, ncharges=4, aut=False)
    even = [x for x in range(16) if bin(x).count('1') % 2 == 0]
    trans = []
    for side in (even, odd):
        for a, b in itertools.combinations(side, 2):
            g = {v: v for v in range(16)}; g[a], g[b] = b, a
            trans.append(g)
    bad = eng.invariance(S, trans)
    print(f"   56 one-side transpositions (automorphisms); not preserving F {bad['F']}, labels {bad['labels']}, "
          f"Sigma {bad['Sigma']}")


if __name__ == '__main__':
    main()
