"""A-10, second audit: independent checks of note A-10 section 7 and of the corrections.

Written by the auditor from the source texts and the note; it does not import the builder's
scripts (A-10_literature_convention.py, A-10_presentations.py) nor the A-07 builder's script.
The A-07 program is modelled by the second A-07 auditor's interpreter
(checks/audit2_A-07_interpreter.py, class Machine, imported unchanged); route (a) and route (b)
are my own subclasses of it, written from note A-10 sections 3.5 and 3.7.

Q1  Generators, each written from its text, with labels (kind, base object, index):
      DRR   Def. 1 (G*), Def. 2 (preorder), Def. 3 (induced subgraph on E^ and the v^T);
      PSS   Section 3 (graph G, v*_T, G^T induced), preorder optional;
      E1    STATE.md E1 (charge t);
      Pago  Pago 2023 Section 3 (E1 rule plus {e0,e1}).
    Check: DRR with the preorder dropped == PSS == E1 (t = 1_T) as labelled graphs;
    Pago == E1 plus exactly the pair edges.  n = 2 and 3 all charge sets, larger n random.
Q2  Lemma L6 on E1 (opaque atoms, shuffled): EA' (P1 with Four as 'four distinct
    neighbours') equals the set of edge atoms for n >= 3, phi equals R; at n = 2 EA' is empty.
    Also the two counts used in the proof: degree of an edge atom 2^(n-1); for a gadget vertex
    and two distinct neighbours, |N(y) cap N(z)| = 2^(n-3) exactly.
Q3  Route (a) (Pi_lit: M0 prepended, N substituted, mode constants shifted) against A-07's Pi,
    both on the same E1 input (Corollary of note 7.4) and on Pago inputs (Pi on the E1 graph
    with the same atoms): output, steps, trace, every nu and pts, TheUnique failures, clashes,
    and active objects WITH the mode constants modelled, in two encodings:
      vn     M1..M14 = von Neumann 0..14 (A-07 section 1 and its script); Pi_lit: M0 = 0,
             Mk -> k+1;
      chain  z_0 = {}, z_(i+1) = {z_i} (the reading of note A-10 section 3.5); Pi_lit: shift.
    Reported: the difference of active objects and the objects that are new.
Q4  Route (b) (M1, M2 replaced as in note A-10 section 3.7) on E1 inputs and on Pago inputs:
    EA, P, output for both parities, steps, TheUnique failures.
Q5  n = 2, all 16 charge sets: cycle structure of E1, rotation by one step on every cycle is
    an automorphism swapping edge atoms and gadget vertices; Pago degrees; EA' on Pago.
Q6  Universe of the survey's CFI[Q_n, 2, lambda] counted by enumerating the zero-sum vectors,
    against |U| of E1.
Small cases prove nothing for all n.
Run: python3 -I checks/audit2_A-10_independent.py [n ...]   (machine runs; default 3 4 5 6)
"""
import importlib.util
import itertools
import math
import os
import random
import sys
import time

sys.setrecursionlimit(100000)
_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("a07i", os.path.join(_here, "audit2_A-07_interpreter.py"))
I7 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(I7)
FS = frozenset
EMPTY = FS()


class Atom:
    __slots__ = ()


# ------------------------------------------------------------------ base graph Q_n
def qn(n):
    V = list(itertools.product((0, 1), repeat=n))
    E = []
    for v in V:
        for j in range(n):
            if v[j] == 0:
                w = v[:j] + (1,) + v[j + 1:]
                E.append(FS([v, w]))
    Ev = {v: FS(e for e in E if v in e) for v in V}
    return V, E, Ev


def subsets(s):
    s = list(s)
    for k in range(len(s) + 1):
        for c in itertools.combinations(s, k):
            yield FS(c)


# ------------------------------------------------------------------ Q1 generators (labelled)
def drr(n, T):
    """DRR Def. 1-3.  Returns (universe, edges, preorder) on labels.  The preorder is that of
    Def. 2 for the lexicographic order of the tuples; it is returned and then dropped."""
    V, E, Ev = qn(n)
    Vhat = [("v", v, X) for v in V for X in subsets(Ev[v])]
    Ehat = [("e", e, i) for e in E for i in (0, 1)]
    Gstar = set()
    for (_, v, X) in Vhat:
        for e in X:
            Gstar.add(FS([("v", v, X), ("e", e, 1)]))
        for e in Ev[v] - X:
            Gstar.add(FS([("v", v, X), ("e", e, 0)]))
    keep = set(Ehat)
    for v in V:
        for X in subsets(Ev[v]):
            if (len(X) % 2 == 1) == (v in T):
                keep.add(("v", v, X))
    edges = FS(r for r in Gstar if r <= keep)

    def key(x):          # Def. 2: all v^X below all e^i; v^X by v; e^i by e (lexicographic)
        return (0, x[1]) if x[0] == "v" else (1, tuple(sorted(x[1])))
    # the preorder is a separate relation, given here by its key; dropping it leaves 'edges'
    return FS(keep), edges, key


def pss(n, T):
    """PSS Section 3: vertex gadget v* = {v^X : X subset E(v)}, edge gadget {e0, e1};
    edges {v^X,e^1}, e in X, and {v^X,e^0}, e in E(v)\\X; G^T induced by E^ and the v*_T."""
    V, E, Ev = qn(n)
    vstar = {v: [("v", v, X) for X in subsets(Ev[v])] for v in V}
    big = set()
    for v in V:
        for (_, _, X) in vstar[v]:
            for e in Ev[v]:
                big.add(FS([("v", v, X), ("e", e, 1 if e in X else 0)]))
    U = {("e", e, i) for e in E for i in (0, 1)}
    for v in V:
        odd = v in T
        U |= {x for x in vstar[v] if (len(x[2]) % 2 == 1) == odd}
    return FS(U), FS(r for r in big if r <= U)


def e1(n, t):
    """STATE.md E1: two vertices e^0, e^1 per edge; for each v one gadget vertex per set S of
    edges at v with |S| = t(v) mod 2, joined to e^1 for e in S and e^0 for the other edges at v."""
    V, E, Ev = qn(n)
    U = {("e", e, b) for e in E for b in (0, 1)}
    R = set()
    for v in V:
        for S in subsets(Ev[v]):
            if len(S) % 2 != t[v]:
                continue
            g = ("v", v, S)
            U.add(g)
            for e in Ev[v]:
                R.add(FS([g, ("e", e, 1 if e in S else 0)]))
    return FS(U), FS(R)


def pago(n, S):
    """Pago 2023 Section 3: v*_S by parity, edges {v^X, e_i} with i = |X cap {e}| (e in E(v)),
    and {e_0, e_1} for every e."""
    V, E, Ev = qn(n)
    U = {("e", e, i) for e in E for i in (0, 1)}
    R = set(FS([("e", e, 0), ("e", e, 1)]) for e in E)
    for v in V:
        for X in subsets(Ev[v]):
            if (len(X) % 2 == 1) != (v in S):
                continue
            U.add(("v", v, X))
            for e in Ev[v]:
                R.add(FS([("v", v, X), ("e", e, len(X & {e}))]))
    return FS(U), FS(R)


def opaque(U, R, rng):
    """Replace labels by fresh opaque atoms in random order; shuffle the edges."""
    keys = list(U)
    rng.shuffle(keys)
    at = {k: Atom() for k in keys}
    R2 = [FS(at[x] for x in r) for r in R]
    rng.shuffle(R2)
    return at, set(at.values()), set(R2)


def nbrs(U, R):
    adj = {x: set() for x in U}
    for r in R:
        a, b = tuple(r)
        adj[a].add(b)
        adj[b].add(a)
    return {x: FS(s) for x, s in adj.items()}


def four(Nx):
    for _ in itertools.combinations(Nx, 4):
        return True
    return False


def ea_prime(U, N):
    return FS(x for x in U if four(N[x]) and any(
        y is not z and (N[y] & N[z]) == FS([x]) for y in N[x] for z in N[x]))


# ------------------------------------------------------------------ Q3, Q4 machines
def z_vn(i):
    return I7.vn(i)


def z_chain(i):
    x = EMPTY
    for _ in range(i):
        x = FS([x])
    return x


def set_modes(m, names, enc, offset):
    m.M = {nm: enc(i + offset) for i, nm in enumerate(names)}
    m.MN = {v: k for k, v in m.M.items()}
    assert len(m.MN) == len(names)


class Pi(I7.Machine):
    def __init__(self, U, R, enc):
        super().__init__(U, R, "vn")
        set_modes(self, I7.MODENAMES, enc, 0)


class PiLit(I7.Machine):
    """Note A-10 section 3.5: M0 fires EA0 := P1 on the input relation; mode := M1.  N(x) is
    {y in Atoms : R'(x,y) and not (x in EA0 and y in EA0)}, read from the state each time.
    Mode constants: M0 = z_0, A-07's constant of index i -> z_(i+1)."""

    def __init__(self, U, R, enc):
        super().__init__(U, R, "vn")
        set_modes(self, ["M0"] + I7.MODENAMES, enc, 0)

    def N(self, x):
        if isinstance(x, frozenset):
            return EMPTY
        EA0 = self.g("EA0")
        Nx = self.Nx.get(x, EMPTY)
        if x in EA0:
            return FS(y for y in Nx if y not in EA0)
        return Nx

    def step(self):
        if self.MN.get(self.g("mode")) == "M0":
            self.trace.append("M0")
            Np = self.Nx
            EA0 = FS(x for x in self.U if four(Np[x]) and any(
                y != z and (Np[y] & Np[z]) == FS([x]) for y in Np[x] for z in Np[x]))
            self.fire([("EA0", (), EA0), ("mode", (), self.M["M1"])])
        else:
            super().step()


class RouteB(I7.Machine):
    """Note A-10 section 3.7: M1: EA := {x : psi'(x) and Three'(x) and (Four'(x) or no atom
    has Four')}; M2: P := union over x in EA of {Pair(x,y) : y in N'(x) : y in EA, y != x};
    GV := Atoms \\ EA.  Elsewhere N = N' (only N(g), g in GV, is used after M2)."""

    def __init__(self, U, R):
        super().__init__(U, R, "vn")

    def step(self):
        mn = self.MN.get(self.g("mode"))
        Np = self.Nx
        if mn == "M1":
            self.trace.append("M1")

            def k_dist(Nx, k):
                for _ in itertools.combinations(Nx, k):
                    return True
                return False
            anyfour = any(k_dist(Np[w], 4) for w in self.U)
            EA = FS(x for x in self.U
                    if any(y != z and (Np[y] & Np[z]) == FS([x]) for y in Np[x] for z in Np[x])
                    and k_dist(Np[x], 3) and (k_dist(Np[x], 4) or not anyfour))
            self.fire([("EA", (), EA), ("mode", (), self.M["M2"])])
        elif mn == "M2":
            self.trace.append("M2")
            EA = self.g("EA")
            P = FS(itertools.chain.from_iterable(
                [FS(FS([x, y]) for y in Np[x] if y in EA and y != x) for x in EA]))
            self.fire([("P", (), P), ("GV", (), self.U - EA), ("mode", (), self.M["M3"])])
        else:
            super().step()


def nupts(m):
    return ({k[0]: v for k, v in m.f.get("nu", {}).items()},
            {k[0]: v for k, v in m.f.get("pts", {}).items()})


def run(m):
    try:
        out = m.run()
        return out, None
    except I7.Clash as c:
        return None, str(c)


# ------------------------------------------------------------------ main
def main():
    rng = random.Random(907)
    ns = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6]
    print("A-10 audit 2: independent checks")

    print("Q1 DRR (preorder dropped) == PSS == E1(t = 1_T); Pago == E1 + pair edges (labelled)")
    for n, k in [(2, None), (3, None), (4, 64), (5, 8), (6, 3), (7, 1)]:
        t0 = time.time()
        V, E, Ev = qn(n)
        if k is None:
            Ts = [FS(c) for c in subsets(V)]
        else:
            Ts = [FS(v for v in V if rng.random() < 0.5) for _ in range(k)]
        ok = 0
        prekind = set()
        for T in Ts:
            t = {v: (1 if v in T else 0) for v in V}
            Ud, Rd, pre = drr(n, T)
            Up, Rp = pss(n, T)
            Ue, Re = e1(n, t)
            Ug, Rg = pago(n, T)
            pairs = FS(FS([("e", e, 0), ("e", e, 1)]) for e in E)
            # Def. 2: the classes of the preorder are exactly the gadgets v^T and e*
            classes = {}
            for x in Ud:
                classes.setdefault(pre(x), set()).add(x)
            prekind.add(sorted(len(c) for c in classes.values()) ==
                        sorted([1 << (n - 1)] * (1 << n) + [2] * len(E)))
            N = (1 << n) * (n + (1 << (n - 1)))
            ok += (Ud == Up == Ue == Ug and Rd == Rp == Re and Rg == Re | pairs
                   and not (Re & pairs) and len(Ue) == N)
        print(f"  n={n}: charge sets {len(Ts)}{' (all)' if k is None else ' (random)'}: equal {ok}/{len(Ts)};"
              f" DRR preorder classes = gadgets v^T and e*: {prekind}; {time.time() - t0:.1f}s", flush=True)

    print("Q2 Lemma L6 on E1 (opaque atoms): EA' = edge atoms, phi = R; counts used in the proof")
    for n, k in [(2, 16), (3, 256), (4, 16), (5, 4), (6, 2), (7, 2)]:
        t0 = time.time()
        V, E, Ev = qn(n)
        ok = 0
        degs, inter = set(), set()
        for c in range(k):
            if n == 2 or n == 3:
                t = {v: (c >> i) & 1 for i, v in enumerate(V)}
            else:
                t = {v: rng.randint(0, 1) for v in V}
            Ul, Rl = e1(n, t)
            at, U, R = opaque(Ul, Rl, rng)
            N = nbrs(U, R)
            atoms = FS(at[x] for x in Ul if x[0] == "e")
            EA = ea_prime(U, N)
            phi = FS(r for r in R if not r <= EA)
            if n == 2:
                ok += (EA == EMPTY)
            else:
                ok += (EA == atoms and phi == FS(R))
            degs |= {("atom", len(N[a])) for a in atoms} | {("gadget", len(N[g])) for g in U - atoms}
            if c < 2 and n >= 3:
                for g in list(U - atoms)[:200]:
                    for y, z in itertools.combinations(N[g], 2):
                        inter.add(len(N[y] & N[z]))
        tag = "EA' empty" if n == 2 else "EA' = atoms and phi = R"
        print(f"  n={n}: {tag}: {ok}/{k}; degrees {sorted(degs)}; |N(y) cap N(z)| for gadget x, "
              f"y != z in N(x): {sorted(inter) or '-'} (2^(n-3) = {2 ** (n - 3) if n >= 3 else '-'});"
              f" {time.time() - t0:.1f}s", flush=True)

    print("Q3/Q4 machines (interpreter of A-07 audit 2; Pi_lit and route (b) are my subclasses)")
    print("  columns: input n parity | Pi: steps out | Pi_lit: steps out trace=M0+Pi same_nu_pts "
          "uf clashes | active Pi/Pi_lit/diff/new (vn) | active Pi/Pi_lit/diff/new (chain) | "
          "route(b): EA=atoms |P| steps out right uf")
    for n in ns:
        V, E, Ev = qn(n)
        L = math.ceil(math.log2(n - 1))
        formula = 5 * n + L + 15
        reps = {3: 3, 4: 2}.get(n, 1)
        for kind in ("E1", "Pago"):
            for par in (0, 1):
                for _ in range(reps):
                    t0 = time.time()
                    t = {v: rng.randint(0, 1) for v in V}
                    if sum(t.values()) % 2 != par:
                        t[V[rng.randrange(len(V))]] ^= 1
                    T = FS(v for v in V if t[v])
                    Ue, Re = e1(n, t)
                    if kind == "E1":
                        at, U, R = opaque(Ue, Re, rng)
                        Rin = R
                    else:
                        Ug, Rg = pago(n, T)
                        at, U, Rin = opaque(Ug, Rg, rng)
                        R = set(FS(at[x] for x in r) for r in Re)     # E1 on the same atoms
                    atoms = FS(at[x] for x in Ue if x[0] == "e")
                    want = (par == 0)
                    res = {}
                    for encn, enc in (("vn", z_vn), ("chain", z_chain)):
                        if encn == "chain" and n > 4:
                            continue
                        p = Pi(U, R, enc)
                        op, cp = run(p)
                        q = PiLit(U, Rin, enc)
                        oq, cq = run(q)
                        new = q.seen - p.seen
                        res[encn] = (p, op, q, oq, len(p.seen), len(q.seen), len(new),
                                     new == {enc(15)}, cp or cq)
                    p, op, q, oq = res["vn"][:4]
                    same = nupts(p) == nupts(q)
                    act = " | ".join(f"{a}/{b}/{b - a}/{'z15' if ok else 'OTHER'}"
                                     for (_, _, _, _, a, b, _, ok, _) in res.values())
                    rb = RouteB(U, Rin)
                    ob, cb = run(rb)
                    EAb, Pb = rb.g("EA"), rb.g("P")
                    if kind == "Pago":
                        pb_ok = (nupts(rb) == nupts(p) and len(rb.seen) == len(p.seen))
                    else:
                        pb_ok = "-"
                    print(f"  {kind} n={n} par={par} | {p.steps} {op == want} | {q.steps} {oq == want} "
                          f"{q.trace == ['M0'] + p.trace and q.steps == p.steps + 1 and p.steps == formula} "
                          f"{same} {dict(q.ufail) or 0} {q.clashes + p.clashes} | {act} | "
                          f"EA=atoms {EAb == atoms} |P|={len(Pb)} {rb.steps} out={ob} right={ob == want} "
                          f"uf={dict(rb.ufail) or 0} clash={cb} same_as_Pi={pb_ok} | "
                          f"{time.time() - t0:.1f}s", flush=True)

    print("Q5 n = 2, all 16 charge sets")
    n = 2
    V, E, Ev = qn(n)
    tally = {}
    rot = 0
    pago_deg = set()
    pago_ea = 0
    for c in range(16):
        t = {v: (c >> i) & 1 for i, v in enumerate(V)}
        Ul, Rl = e1(n, t)
        N = nbrs(Ul, Rl)
        seen, comps = set(), []
        for s in sorted(Ul, key=repr):
            if s in seen:
                continue
            cyc = [s]
            seen.add(s)
            prev, cur = None, s
            while True:
                nx = [y for y in sorted(N[cur], key=repr) if y != prev and y not in seen]
                if not nx:
                    break
                prev, cur = cur, nx[0]
                seen.add(cur)
                cyc.append(cur)
            comps.append(cyc)
        reg = all(len(N[x]) == 2 for x in Ul)
        closed = all(cy[0] in N[cy[-1]] for cy in comps)
        key = (sum(t.values()) % 2, tuple(sorted(len(cy) for cy in comps)), reg and closed)
        tally[key] = tally.get(key, 0) + 1
        rho = {cy[i]: cy[(i + 1) % len(cy)] for cy in comps for i in range(len(cy))}
        aut = FS(FS(rho[a] for a in r) for r in Rl) == Rl and len(set(rho.values())) == len(Ul)
        swap = all((rho[a][0] == "e") != (a[0] == "e") for a in Ul)
        rot += aut and swap
        S = FS(v for v in V if t[v])
        Ug, Rg = pago(n, S)
        Ng = nbrs(Ug, Rg)
        pago_deg |= {(x[0], len(Ng[x])) for x in Ug}
        pago_ea += (ea_prime(Ug, Ng) == EMPTY)
    for key in sorted(tally):
        print(f"  parity {key[0]}: cycle lengths {list(key[1])}, 2-regular and closed {key[2]}: "
              f"{tally[key]} charge sets")
    print(f"  rotation by one step of every cycle: automorphism swapping atoms and gadgets {rot}/16")
    print(f"  Pago at n=2: degrees (kind, degree) {sorted(pago_deg)}; EA' empty {pago_ea}/16")

    print("Q6 survey universe (zero-sum vectors over the neighbours) against |U| of E1")
    for n in range(3, 9):
        V, E, Ev = qn(n)
        deg = n
        Bv = sum(1 for a in itertools.product((0, 1), repeat=deg) if sum(a) % 2 == 0)
        B = Bv * len(V)
        N = (1 << n) * (n + (1 << (n - 1)))
        print(f"  n={n}: |B| = {B} (2^(2n-1) = {2 ** (2 * n - 1)}), E1 |U| = {N}, "
              f"difference {N - B} (n 2^n = {n * 2 ** n})")


if __name__ == "__main__":
    main()
