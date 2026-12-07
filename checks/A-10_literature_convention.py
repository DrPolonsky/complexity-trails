"""A-10: the scheme of A-04 / the program of A-07 on CFI graphs in the literature's convention.

Literature's convention (Pago 2023, arXiv 2302.05426, Section 3, PDF p. 8; dissertation
doi 10.18154/RWTH-2023-08153, Section 5.1, p. 90): universe  E^ (two atoms e_0, e_1 per base
edge) together with the vertex gadgets v^X, X subset of E(v), |X| even if v not in S and odd
if v in S; edges {v^X, e_i} with i = |X cap {e}|, and {e_0, e_1} for every base edge e.
One binary relation, nothing else.

Translation T (note A-10, part 3, route (a)):
  EA0 := { x : x has four distinct neighbours and there are distinct neighbours y, z of x
               with N'(y) cap N'(z) = {x} }          (N' = neighbourhood in the input R')
  R   := { r in R' : r not a subset of EA0 }         (drop the edges e_0 e_1)
and run the existing procedure/program on (U, R).

Checks, for each n and each charge (both parities):
  C1 EA0 is the set of edge atoms; the dropped edges are exactly the e_0 e_1 edges;
     (U, R) is the CFI graph of STATE.md E1 for t = 1_S, built independently on the same atoms.
  C2 the reference procedure (checks/audit_A-04_impl_procedure.py) on T(U, R') gives the
     right output.
  C3 its objects nu(C), pts(beta) equal those of the reference procedure run on the E1 graph
     built directly on the same atoms.
  C4 the A-07 program (checks/A-07_bgs_program.py, class Run, not modified) with one step M0
     prepended that stores EA0 and the term N(x) replaced by N'(x) minus EA0 (for x in EA0):
     right output, objects equal to the reference, steps = A-07 formula + 1, no clash, no
     TheUnique failure; active objects compared with the A-07 run on the E1 graph.
  C5 renaming: a fresh random bijection sigma of the atoms; the translated reference procedure
     on sigma(U, R') builds exactly sigma(objects built on (U, R')).
  C6 reverse translation: from the E1 graph, the pairs defined by A-07 (P2) added back as
     edges give R' exactly.
  C7 route (b) (class RunLitB, uniform for n >= 2): M1 and M2 of A-07 replaced by
     EA := psi' and Three' and (Four' or no atom has Four'), and P := R'-edges inside EA.
     For n >= 3: right output, objects equal to the reference, steps = A-07 formula,
     active objects = A-07 run on the E1 graph.
  n = 2: the formula of EA0 is evaluated and the degrees are reported (route (a) fails at
     M0); route (b) is run on all 16 charge sets, each also renamed.
Small cases prove nothing for all n.
Run: python3 -I checks/A-10_literature_convention.py [n ...]   (default 2 3 4 5 6)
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


_aud = _load("aud_ref", "audit_A-04_impl_procedure.py")
_a07 = _load("a07_prog", "A-07_bgs_program.py")
FS = frozenset
EMPTY = FS()
TRUE = _a07.TRUE
Atom = _aud.Atom          # opaque atoms, hashed by identity


def popcount(x):
    return bin(x).count("1")


# ------------------------------------------------------------------ generator (knows labels)
def pago_structure(n, S, rng):
    """The CFI graph G^S of Pago 2023 Section 3 over Q_n.  S is a set of base vertices.
    Atoms are created in a random order and R is shuffled.  Returns (U, Rp, info);
    info holds the labels and is used by the checks only, never by the procedure."""
    V = 1 << n
    edges = [(x, j) for x in range(V) for j in range(n) if not (x >> j) & 1]
    keys = [("e", e, i) for e in edges for i in (0, 1)]
    for v in range(V):
        par = 1 if v in S else 0
        for X in range(1 << n):
            if popcount(X) % 2 == par:
                keys.append(("v", v, X))
    rng.shuffle(keys)
    atom = {k: Atom() for k in keys}
    label = {a: k for k, a in atom.items()}
    Rp, pair_edges, e1_edges = [], set(), set()
    for e in edges:
        r = FS([atom[("e", e, 0)], atom[("e", e, 1)]])
        Rp.append(r)
        pair_edges.add(r)
    for v in range(V):
        star = [(v & ~(1 << j), j) for j in range(n)]       # the edge of direction j at v
        for X in range(1 << n):
            if ("v", v, X) not in atom:
                continue
            g = atom[("v", v, X)]
            for j in range(n):
                i = (X >> j) & 1                              # i = |X cap {e}|
                r = FS([g, atom[("e", star[j], i)]])
                Rp.append(r)
    rng.shuffle(Rp)
    U = FS(atom.values())
    # the E1 graph for t = 1_S on the same atoms, from the text of STATE.md E1:
    # gadget vertex X at v (|X| = t(v) mod 2) joined to e^1 for e in X and e^0 otherwise.
    for v in range(V):
        star = [(v & ~(1 << j), j) for j in range(n)]
        for X in range(1 << n):
            if popcount(X) % 2 != (1 if v in S else 0):
                continue
            g = atom[("v", v, X)]
            for j in range(n):
                e1_edges.add(FS([g, atom[("e", star[j], 1 if (X >> j) & 1 else 0)]]))
    info = dict(label=label, edge_atoms=FS(atom[k] for k in keys if k[0] == "e"),
                pair_edges=FS(pair_edges), e1_edges=FS(e1_edges))
    return U, FS(Rp), info


# ------------------------------------------------------------------ the translation T
def nbrs(U, R):
    adj = {x: set() for x in U}
    for r in R:
        a, b = tuple(r)
        adj[a].add(b)
        adj[b].add(a)
    return {x: FS(s) for x, s in adj.items()}


def ea0(U, Np):
    """P1 of A-07 evaluated on the input relation R' (no counting: 'four distinct
    neighbours' is existential)."""
    out = set()
    for x in U:
        Nx = Np[x]
        if len(Nx) < 4:              # Four(x) fails
            continue
        if any(y is not z and (Np[y] & Np[z]) == FS([x]) for y in Nx for z in Nx):
            out.add(x)
    return FS(out)


def translate(U, Rp):
    Np = nbrs(U, Rp)
    EA0 = ea0(U, Np)
    R = FS(r for r in Rp if not r <= EA0)
    return R, EA0, Np


# ------------------------------------------------------------------ route (a) as a program
class RunLit(_a07.Run):
    """The A-07 program with one step M0 prepended (stores EA0) and the term N(x) replaced
    by  {y in Atoms : R'(x,y) and not (x in EA0 and y in EA0)}.  Nothing else changes."""

    def __init__(self, U, Rp):
        super().__init__(U, Rp)          # self.adj is N' (the input relation R')
        self.Np = self.adj

    def run(self, max_steps=10 ** 6):
        self.mark(EMPTY)
        self.mark(TRUE)
        for a in self.U:
            self.mark(a)
        EA0 = ea0(self.U, self.Np)
        self.fire([("EA0", (), EA0)])    # step M0 (its mode constant is not modelled)
        E = self.get("EA0")
        self.adj = {x: (self.Np[x] - E if x in E else self.Np[x]) for x in self.U}
        while self.get("Halt") != TRUE and self.steps < max_steps:
            self.step()
        return self.get("Output") == TRUE


class RunLitB(_a07.Run):
    """Route (b), uniform for n >= 2: the A-07 program with M1 and M2 replaced.
    M1: EA := { x : psi'(x) and Three'(x) and (Four'(x) or no atom has Four') }
    M2: P  := { {x,y} : x, y in EA, x != y, R'(x,y) };  GV := Atoms \\ EA
    and N(x) := N'(x) minus EA for x in EA (only N(g), g in GV, is used after M2)."""

    def __init__(self, U, Rp):
        super().__init__(U, Rp)
        self.Np = self.adj

    def step(self):
        mode = _a07.MODENAME[self.get("mode")]
        U = self.U
        if mode == "M1":
            Np = self.Np

            def k_distinct(Nx, k):
                return len(Nx) >= k        # "k pairwise distinct neighbours": existential

            any_four = any(k_distinct(Np[w], 4) for w in U)

            def psi(x):
                Nx = Np[x]
                return any(y is not z and (Np[y] & Np[z]) == FS([x]) for y in Nx for z in Nx)
            EA = FS(x for x in U if psi(x) and k_distinct(Np[x], 3)
                    and (k_distinct(Np[x], 4) or not any_four))
            self.fire([("EA", (), EA), ("mode", (), _a07.MODE["M2"])])
            E = self.get("EA")
            self.adj = {x: (Np[x] - E if x in E else Np[x]) for x in U}
        elif mode == "M2":
            EA = self.get("EA")
            P = FS(FS([x, y]) for x in EA for y in self.Np[x] if y in EA and y is not x)
            self.fire([("P", (), P), ("GV", (), U - EA), ("mode", (), _a07.MODE["M3"])])
        else:
            super().step()


# ------------------------------------------------------------------ helpers
def rename(U, R):
    sig = {a: Atom() for a in U}
    return sig, FS(sig.values()), FS(FS(sig[a] for a in r) for r in R)


def hf_map(sig):
    memo = {}

    def f(x):
        if isinstance(x, FS):
            y = memo.get(x)
            if y is None:
                y = FS(f(z) for z in x)
                memo[x] = y
            return y
        return sig[x]
    return f


def pairs_P2(U, R):
    """P2 of A-07 on an E1 graph: edge atoms by P1, pairs by M(x) = M(y)."""
    N = nbrs(U, R)
    EA = ea0(U, N)
    M = {x: FS(y for g in N[x] for y in N[g]) - {x} for x in EA}
    return FS(FS([x, y]) for x in EA for y in EA if x is not y and M[x] == M[y])


# ------------------------------------------------------------------ main
def main():
    rng = random.Random(20261207 + 10)
    ns = [int(a) for a in sys.argv[1:]] or [2, 3, 4, 5, 6]
    print("A-10: literature convention (edge e_0 e_1 present), translated to E1, input (U,R') only")
    for n in ns:
        V = 1 << n
        N = V * (n + V // 2)
        t0 = time.time()
        if n <= 2:
            S = {0}
            U, Rp, info = pago_structure(n, S, rng)
            Np = nbrs(U, Rp)
            degs_e = sorted(set(len(Np[a]) for a in info["edge_atoms"]))
            degs_g = sorted(set(len(Np[a]) for a in U - info["edge_atoms"]))
            E0 = ea0(U, Np)
            print(f"n={n}: N={N}  degrees: edge atoms {degs_e}, gadget vertices {degs_g}; "
                  f"|EA0|={len(E0)} (edge atoms: {len(info['edge_atoms'])}) -> route (a), M0 fails at n={n}")
            # route (b) at n = 2: every charge set S, plus a renaming of each input
            okb = ren = 0
            stepsb, ufb, clb, eab, actb = set(), 0, 0, 0, set()
            for Sm in range(1 << V):
                S = {v for v in range(V) if (Sm >> v) & 1}
                U, Rp, info = pago_structure(n, S, rng)
                r = RunLitB(U, Rp)
                out = r.run()
                okb += (r.get("Halt") == TRUE and out == (len(S) % 2 == 0))
                eab += (r.f["EA"][()] == info["edge_atoms"])
                stepsb.add(r.steps)
                actb.add(len(r.active))
                ufb += r.unique_fail
                clb += r.clashes
                sig, U2, Rp2 = rename(U, Rp)
                r2 = RunLitB(U2, Rp2)
                out2 = r2.run()
                f = hf_map(sig)
                ren += (out2 == out and {f(k[0]): f(v) for k, v in r.f["nu"].items()}
                        == {k[0]: v for k, v in r2.f["nu"].items()})
            print(f"   route (b) at n={n}: EA = edge atoms {eab}/{1 << V}; right output {okb}/{1 << V} "
                  f"(all charge sets S); steps {sorted(stepsb)} (5n+ceil(log2(n-1))+15 = "
                  f"{5 * n + math.ceil(math.log2(n - 1)) + 15}); TheUnique failures {ufb}; clashes {clb}; "
                  f"renaming: nu objects mapped exactly {ren}/{1 << V}; active objects {sorted(actb)} (20N^2 = {20 * N * N})")
            continue
        k = {3: 8, 4: 4}.get(n, 2)
        stats = dict(C1=0, C2=0, C3=0, C4=0, C5=0, C5_tried=0, C6=0)
        steps, act_lit, act_e1, uf, cl = set(), [], [], 0, 0
        degs = None
        for c in range(k):
            S = {v for v in range(V) if rng.random() < 0.5}
            if len(S) % 2 != c % 2:
                S ^= {0}
            even = (len(S) % 2 == 0)
            U, Rp, info = pago_structure(n, S, rng)
            R, EA0, Np = translate(U, Rp)
            if degs is None:
                degs = (sorted(set(len(Np[a]) for a in info["edge_atoms"])),
                        sorted(set(len(Np[a]) for a in U - info["edge_atoms"])))
            # C1
            ok1 = (EA0 == info["edge_atoms"] and (Rp - R) == info["pair_edges"]
                   and R == info["e1_edges"])
            stats["C1"] += ok1
            # C2, C3
            acc, built, inf = _aud.procedure(U, R)
            stats["C2"] += (acc == even)
            acc_d, built_d, inf_d = _aud.procedure(U, info["e1_edges"])
            stats["C3"] += (acc_d == acc and inf_d["nu"] == inf["nu"] and inf_d["pts"] == inf["pts"]
                            and built_d == built)
            # C4
            r = RunLit(U, Rp)
            out = r.run()
            halted = r.get("Halt") == TRUE
            same = (halted and out == even
                    and inf["nu"] == {key[0]: v for key, v in r.f["nu"].items()}
                    and all(inf["pts"][b] == r.f["pts"][(b,)] for b in inf["pts"]))
            stats["C4"] += same
            steps.add(r.steps)
            uf += r.unique_fail
            cl += r.clashes
            act_lit.append(len(r.active))
            r1 = _a07.Run(U, info["e1_edges"])
            r1.run()
            act_e1.append(len(r1.active))
            # route (b) for n >= 3 as well: objects equal to the reference
            rb = RunLitB(U, Rp)
            outb = rb.run()
            stats.setdefault("B", 0)
            stats["B"] += (rb.get("Halt") == TRUE and outb == even and rb.unique_fail == 0
                           and rb.clashes == 0 and rb.steps == 5 * n + math.ceil(math.log2(n - 1)) + 15
                           and len(rb.active) == len(r1.active)
                           and inf["nu"] == {key[0]: v for key, v in rb.f["nu"].items()}
                           and all(inf["pts"][b] == rb.f["pts"][(b,)] for b in inf["pts"]))
            # C5 (renaming), n <= 5
            if n <= 5:
                stats["C5_tried"] += 1
                sig, U2, Rp2 = rename(U, Rp)
                R2, _, _ = translate(U2, Rp2)
                acc2, built2, inf2 = _aud.procedure(U2, R2)
                f = hf_map(sig)
                stats["C5"] += (acc2 == acc and FS(f(x) for x in built) == FS(built2))
            # C6 reverse translation
            stats["C6"] += ((info["e1_edges"] | pairs_P2(U, info["e1_edges"])) == Rp)
        formula = 5 * n + math.ceil(math.log2(n - 1)) + 15
        print(f"n={n}: N={N}  charges={k} (both parities)  degrees in R': edge atoms {degs[0]}, "
              f"gadget vertices {degs[1]}")
        print(f"   C1 translation exact {stats['C1']}/{k}   C2 right output {stats['C2']}/{k}   "
              f"C3 objects = reference on E1 graph {stats['C3']}/{k}")
        print(f"   C4 A-07 program with M0: right and objects equal {stats['C4']}/{k}; steps {sorted(steps)} "
              f"(A-07 formula {formula}, +1 = {formula + 1}); TheUnique failures {uf}; clashes {cl}")
        print(f"   C4 active objects (literature input, with M0) {act_lit}; A-07 on E1 input {act_e1}; "
              f"differences {[a - b for a, b in zip(act_lit, act_e1)]}; max/N^2 {max(act_lit) / N ** 2:.4f}")
        print(f"   C5 renaming invariance {stats['C5']}/{stats['C5_tried']}   "
              f"C6 reverse translation exact {stats['C6']}/{k}   "
              f"C7 route (b): right, objects equal to reference, steps = A-07 formula, active = A-07, no failure "
              f"{stats.get('B', 0)}/{k}   time {time.time() - t0:.1f}s")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
