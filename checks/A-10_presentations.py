"""A-10, builder run 2: other presentations of the CFI graph over Q_n.

P1  The CFI graph of Dawar, Richerby, Rossman 2008 (Def. 1 and Def. 3, author copy pp. 6-7)
    and of Pakusa, Schalthoefer, Selman 2018 (TOCL 19(2) Art. 7, Section 3, pp. 7:6-7:7),
    without the preorder (unordered base graph Q_n).  Both texts give the same construction:
      G*  : atoms v^X for every X subset of E(v), atoms e^0, e^1 for every edge e;
            edges {v^X, e^1} for e in X and {v^X, e^0} for e in E(v) minus X;
      G^T : the subgraph of G* induced by E^ together with, for each v, the v^X with |X| odd
            if v in T and |X| even otherwise.
    It is built here by that route (all of G*, then the induced subgraph) and compared with the
    graph of STATE.md E1 for t = 1_T, built separately from the text of E1 on the same atoms.
P2  The translation T of note A-10 (EA0 and phi, imported from A-10_literature_convention.py)
    applied to G^T: EA0 is the set of edge atoms and phi is the input relation itself.
P3  The program Pi_lit (class RunLit of A-10_literature_convention.py: M0 prepended and N(x)
    substituted) on G^T, against the A-07 program (class Run of A-07_bgs_program.py) on the same
    input: right output, steps = A-07 steps + 1, every nu(C) and pts(beta) equal, active objects
    equal (the mode constants are not modelled), no TheUnique failure, no clash.
P4  Route (b) of note A-10 (class RunLitB) on G^T: EA and the stored pair set P.  Route (b)
    reads the pairs off the e_0 e_1 edges, which G^T does not have.
P5  n = 2, all 16 charge sets: the cycle structure of the E1 graph (defect D4 of audit 1), and
    a rotation by one step of every cycle, checked to be an automorphism that maps edge atoms
    to gadget vertices.
P6  Sizes: the universe of the 2024 survey's CFI[G,2,lambda] over Q_n (2^(deg v - 1) vectors per
    vertex, no edge atoms) against N = 2^n (n + 2^(n-1)).
Small cases prove nothing for all n.
Run: python3 -I checks/A-10_presentations.py [n ...]   (default 3 4 5 6; P1, P2 go to n = 8)
"""
import importlib.util
import math
import os
import random
import sys
import time

sys.setrecursionlimit(100000)
_here = os.path.dirname(os.path.abspath(__file__))


def _load(name, fname):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_here, fname))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_lit = _load("a10_lit", "A-10_literature_convention.py")
_a07 = _lit._a07
FS = frozenset
TRUE = _a07.TRUE
Atom = _lit.Atom


def popcount(x):
    return bin(x).count("1")


def star(v, n):
    """The edge of direction j at v, for j < n; an edge is (lower end, direction)."""
    return [(v & ~(1 << j), j) for j in range(n)]


# ------------------------------------------------------------------ P1 generator
def drr_pss_structure(n, T, rng):
    """G^T of DRR Def. 3 / PSS Section 3 over Q_n, without the preorder.
    Built as G* first, then the induced subgraph.  Returns (U, R, info)."""
    V = 1 << n
    edges = [(x, j) for x in range(V) for j in range(n) if not (x >> j) & 1]
    keys = [("e", e, i) for e in edges for i in (0, 1)]
    keys += [("v", v, X) for v in range(V) for X in range(1 << n)]      # all of V^ (G*)
    rng.shuffle(keys)
    atom = {k: Atom() for k in keys}
    Gstar = []
    for v in range(V):
        st = star(v, n)
        for X in range(1 << n):
            for j in range(n):
                i = 1 if (X >> j) & 1 else 0          # e in X -> e^1, e in E(v) \ X -> e^0
                Gstar.append(FS([atom[("v", v, X)], atom[("e", st[j], i)]]))
    keep = set(atom[("e", e, i)] for e in edges for i in (0, 1))
    for v in range(V):
        par = 1 if v in T else 0
        for X in range(1 << n):
            if popcount(X) % 2 == par:
                keep.add(atom[("v", v, X)])
    U = FS(keep)
    R = [r for r in Gstar if r <= U]                   # induced subgraph
    rng.shuffle(R)
    # E1 for t = 1_T, from the text of STATE.md E1, on the same atoms
    e1 = set()
    for v in range(V):
        t = 1 if v in T else 0
        st = star(v, n)
        for X in range(1 << n):
            if popcount(X) % 2 != t:
                continue
            g = atom[("v", v, X)]
            for j in range(n):
                e1.add(FS([g, atom[("e", st[j], 1 if (X >> j) & 1 else 0)]]))
    e1_universe = FS(a for r in e1 for a in r)
    info = dict(edge_atoms=FS(atom[("e", e, i)] for e in edges for i in (0, 1)),
                e1_edges=FS(e1), e1_universe=e1_universe,
                pairs=FS(FS([atom[("e", e, 0)], atom[("e", e, 1)]]) for e in edges))
    return U, FS(R), info


def random_T(V, parity, rng):
    T = {v for v in range(V) if rng.random() < 0.5}
    if len(T) % 2 != parity:
        T ^= {0}
    return T


# ------------------------------------------------------------------ P5 helpers
def cycles(U, R):
    adj = _lit.nbrs(U, R)
    seen, out = set(), []
    for s in U:
        if s in seen:
            continue
        cyc = [s]
        seen.add(s)
        prev, cur = None, s
        while True:
            nxt = [y for y in adj[cur] if y is not prev and y not in seen]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            seen.add(cur)
            cyc.append(cur)
        out.append(cyc)
    return out, adj


def main():
    rng = random.Random(20261207 + 20)
    ns = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6]
    print("A-10 builder 2: DRR 2008 / PSS 2018 presentation (unordered reduct) over Q_n")

    # P1, P2 for n = 2..8
    print("P1 (G^T built as an induced subgraph of G* equals E1 for t = 1_T) and "
          "P2 (translation T of note A-10 on G^T: EA0 = edge atoms, phi = input relation)")
    for n in range(2, 9):
        V = 1 << n
        N = V * (n + V // 2)
        k = {2: 4, 3: 4, 4: 4, 5: 2, 6: 2}.get(n, 1) if n <= 6 else 2
        ok1 = ok2 = 0
        t0 = time.time()
        degs = set()
        for c in range(k):
            T = random_T(V, c % 2, rng)
            U, R, info = drr_pss_structure(n, T, rng)
            ok1 += (R == info["e1_edges"] and U == info["e1_universe"] and len(U) == N)
            Rt, EA0, Np = _lit.translate(U, R)
            degs |= {("edge atom", len(Np[a])) for a in info["edge_atoms"]}
            degs |= {("gadget", len(Np[a])) for a in U - info["edge_atoms"]}
            ok2 += (EA0 == info["edge_atoms"] and Rt == R)
        print(f"  n={n}: N={N}  degrees {sorted(degs)}  P1 {ok1}/{k}  P2 {ok2}/{k}"
              f"{'  (n=2: EA0 is empty, so P2 is expected to fail)' if n == 2 else ''}"
              f"  time {time.time() - t0:.1f}s")
        sys.stdout.flush()

    # P3, P4
    print("P3 (Pi_lit = A-07 with M0 and N substituted, on G^T, against A-07 on G^T) and "
          "P4 (route (b) on G^T)")
    for n in ns:
        V = 1 << n
        N = V * (n + V // 2)
        k = {3: 8, 4: 4}.get(n, 2)
        t0 = time.time()
        ok3, steps, act, uf, cl = 0, set(), [], 0, 0
        p4 = []
        formula = 5 * n + math.ceil(math.log2(n - 1)) + 15
        for c in range(k):
            even = (c % 2 == 0)
            T = random_T(V, 0 if even else 1, rng)
            U, R, info = drr_pss_structure(n, T, rng)
            r = _lit.RunLit(U, R)
            out = r.run()
            r0 = _a07.Run(U, R)
            out0 = r0.run()
            same = (r.get("Halt") == TRUE and r0.get("Halt") == TRUE and out == even and out0 == even
                    and r.steps == r0.steps + 1 and r0.steps == formula
                    and r.f["nu"] == r0.f["nu"] and r.f["pts"] == r0.f["pts"]
                    and len(r.active) == len(r0.active))
            ok3 += same
            steps.add((r0.steps, r.steps))
            act.append((len(r0.active), len(r.active)))
            uf += r.unique_fail + r0.unique_fail
            cl += r.clashes + r0.clashes
            # P4: route (b)
            rb = _lit.RunLitB(U, R)
            try:
                rb.step()          # M1
                rb.step()          # M2
                EA = rb.get("EA")
                P = rb.get("P")
                note = (f"EA = edge atoms: {EA == info['edge_atoms']}; |P| = {len(P)} "
                        f"(pairs: {len(info['pairs'])})")
                try:
                    outb = rb.run(max_steps=500)
                    note += (f"; then halted: {rb.get('Halt') == TRUE}; |T| "
                             f"{'even' if even else 'odd'}, Output {outb}, right: "
                             f"{outb == even}; TheUnique failures {rb.unique_fail}")
                except Exception as ex:  # noqa: BLE001 - reported, not hidden
                    note += f"; then the run raised {type(ex).__name__}"
            except Exception as ex:  # noqa: BLE001
                note = f"route (b) raised {type(ex).__name__} in M1/M2"
            p4.append(note)
        print(f"  n={n}: N={N}  inputs {k} (both parities)  P3 right, objects equal, steps = A-07 + 1, "
              f"active equal: {ok3}/{k}; steps (A-07, Pi_lit) {sorted(steps)} (A-07 formula {formula}); "
              f"active (A-07, Pi_lit) {act}; TheUnique failures {uf}; clashes {cl}; time {time.time() - t0:.1f}s")
        for i, note in enumerate(sorted(set(p4))):
            print(f"     P4 route (b): {note}  [{p4.count(note)} of {k}]")
        sys.stdout.flush()

    # P5
    print("P5 (n = 2, E1 graph, all 16 charge sets t = 1_T)")
    n, V = 2, 4
    tally = {}
    rot_ok = 0
    for Tm in range(1 << V):
        T = {v for v in range(V) if (Tm >> v) & 1}
        U, R, info = drr_pss_structure(n, T, rng)
        assert R == info["e1_edges"]
        cyc, adj = cycles(U, R)
        lengths = tuple(sorted(len(c) for c in cyc))
        regular = all(len(adj[x]) == 2 for x in U)
        closed = all(c[0] in adj[c[-1]] for c in cyc)
        alternate = all((c[i] in info["edge_atoms"]) != (c[(i + 1) % len(c)] in info["edge_atoms"])
                        for c in cyc for i in range(len(c)))
        key = ("odd" if len(T) % 2 else "even", lengths, regular and closed and alternate)
        tally[key] = tally.get(key, 0) + 1
        # rotation by one step along every cycle
        rho = {c[i]: c[(i + 1) % len(c)] for c in cyc for i in range(len(c))}
        is_aut = FS(FS(rho[a] for a in r) for r in R) == R
        swaps = all((rho[a] in info["edge_atoms"]) != (a in info["edge_atoms"]) for a in U)
        rot_ok += (is_aut and swaps)
    for key in sorted(tally):
        print(f"  |T| {key[0]}: cycle lengths {list(key[1])}, 2-regular, closed, edge atoms and gadget "
              f"vertices alternate: {key[2]}  [{tally[key]} charge sets]")
    print(f"  rotation by one step of every cycle is an automorphism mapping every edge atom to a "
          f"gadget vertex and back: {rot_ok}/16")

    # P6
    print("P6 (sizes: survey CFI[Q_n, 2, lambda] universe 2^n * 2^(n-1), against N)")
    for n in range(3, 9):
        V = 1 << n
        N = V * (n + V // 2)
        print(f"  n={n}: survey universe {V * (1 << (n - 1))}, E1/Pago universe N = {N}, "
              f"edge atoms {n * V}")


if __name__ == "__main__":
    main()
