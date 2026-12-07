"""A-07: the choiceless program of notes/a/A-07-choiceless-program.md, run as a state machine.

The program is executed as Blass-Gurevich-Shelah 1999 define a run (arXiv math/9705225,
sections 4.5-4.7 and 5.1): a state holds dynamic functions with finite extent; one step
evaluates every update of the rule for the current mode against the OLD state, then fires
them all at once. Terms are evaluated by Python comprehensions over frozensets; their
values are not stored unless an update stores them (BGS: only objects in the transitive
closure of critical objects are active).

Input: (U, R), U a set of opaque atoms, R a set of 2-sets: the CFI graph of STATE.md E1
(no e^0 e^1 edge, no colours) over Q_n, n >= 3. The program never sees coordinates or n.
The generator below knows coordinates and is used only to make inputs and to check.

Checks, per run:
  1. output = parity of the charge;
  2. TheUnique never fails where the program applies it to a non-singleton (counted);
  3. the objects nu(C) and pts(beta) are equal, as sets, to those built by the second
     auditor's independent procedure checks/audit_A-04_impl_procedure.py on the same input;
  4. number of steps against the exact count 5n + ceil(log2(n-1)) + 15 of the note;
  5. number of active objects (BGS 5.1) against N^2, and the work of the join (number of
     pairs of tuples examined) against the formula of the note.
Run: python3 -I checks/A-07_bgs_program.py > checks/A-07_bgs_program.log
"""
import importlib.util
import itertools
import math
import os
import random
import sys

sys.setrecursionlimit(100000)
_spec = importlib.util.spec_from_file_location(
    "aud", os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit_A-04_impl_procedure.py"))
_aud = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_aud)

FS = frozenset
EMPTY = FS()
TRUE = FS([EMPTY])          # BGS: true is 1 = {0}, false is 0 = {} (section 4.2)
FALSE = EMPTY


def _ordinal(k):
    x = EMPTY
    for _ in range(k):
        x = x | FS([x])
    return x


# modes as von Neumann ordinals (HF sets built from the empty set); M1 is the initial 0
_MODES = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10", "M11", "M12",
          "M13a", "M13b", "M14"]
MODE = {name: _ordinal(k) for k, name in enumerate(_MODES)}
MODENAME = {v: k for k, v in MODE.items()}


class Atom:
    __slots__ = ()


# ------------------------------------------------------------------ generator (coordinates)
def make_input(n, t, rng):
    edges = [(x, j) for x in range(1 << n) for j in range(n) if not (x >> j) & 1]
    ea = {(e, b): Atom() for e in edges for b in (0, 1)}
    R = []
    for v in range(1 << n):
        star = [(v & ~(1 << j), j) for j in range(n)]
        for X in range(1 << n):
            if bin(X).count("1") % 2 != t[v]:
                continue
            g = Atom()
            for j in range(n):
                R.append(FS([g, ea[(star[j], (X >> j) & 1)]]))
    rng.shuffle(R)
    U = FS(a for r in R for a in r)
    return U, FS(R)


# ------------------------------------------------------------------ the program
class Run:
    def __init__(self, U, R):
        self.U, self.R = U, R
        self.adj = {x: set() for x in U}
        for r in R:
            a, b = tuple(r)
            self.adj[a].add(b)
            self.adj[b].add(a)
        self.adj = {x: FS(s) for x, s in self.adj.items()}  # N(x): a term over the input relation
        self.f = {}            # dynamic functions: name -> {args: value}
        self.steps = 0
        self.active = set()    # objects active at some state (BGS 5.1)
        self.unique_fail = 0
        self.clashes = 0
        self.join_pairs = 0
        self._memo = {}        # memo of pure terms over stored data; changes no value

    # --- state access
    def get(self, name, *args):
        return self.f.get(name, {}).get(args, EMPTY)

    def N(self, x):
        return self.adj[x]

    def unique(self, s):
        if len(s) != 1:
            self.unique_fail += 1
            return EMPTY
        return next(iter(s))

    # --- one step: collect updates from the old state, then fire
    def fire(self, updates):
        """BGS 4.6: an action is a set of updates; if two updates of it have the same
        location and different values it is inconsistent and does nothing."""
        act = {}
        for (name, args, val) in updates:
            loc = (name, args)
            if loc in act and act[loc] != val:
                self.clashes += 1
                self.steps += 1
                return
            act[loc] = val
        for (name, args), val in act.items():
            self.f.setdefault(name, {})[args] = val
            if val != EMPTY:      # BGS 5.1: values, and components of locations with a value
                self.mark(val)
                for a in args:
                    self.mark(a)
        self.steps += 1

    def mark(self, x):
        stack = [x]
        while stack:
            y = stack.pop()
            if y in self.active:
                continue
            self.active.add(y)
            if isinstance(y, FS):
                stack.extend(y)

    # --- terms used by several modes
    def ends(self, p):
        key = ("ends", p)
        if key not in self._memo:
            self._memo[key] = FS(v for v in self.get("Vb") if p in v)
        return self._memo[key]

    def adjv(self, v, w):
        return v != w and len(v & w) > 0

    def opp(self, p, q):
        ep, eq = self.ends(p), self.ends(q)
        return (not (ep & eq)) and all(any(self.adjv(a, c) for c in eq) for a in ep)

    def halves(self, C, m):
        key = ("halves", C, m)
        if key not in self._memo:
            fC = self.get("fr", C)
            self._memo[key] = FS(H for H in self.get("SC") if H <= C and self.get("fr", H) == fC - {m})
        return self._memo[key]

    def blk(self, C, D):
        return FS(p for p in D if self.ends(p) & C)

    def SE(self, beta, m):
        out = set()
        for H in self.get("hv", beta, m):
            (H2,) = tuple(self.get("hv", beta, m) - {H})
            P1, P2 = self.get("pts", H), self.get("pts", H2)
            for a in P1:
                abar = self.unique(P1 - {a})
                for b in P2:
                    bbar = self.unique(P2 - {b})
                    out.add(FS([FS([a, b]), FS([abar, bbar])]))
        return FS(out)

    def sp(self, h, m):
        return self.unique(FS(Y for Y in h if self.get("sd", Y) == m))

    def Q(self, X, m):
        out = set()
        for hh in X:
            h1, h2 = tuple(hh)
            for u in self.sp(h1, m):
                for w in self.sp(h2, m):
                    out.add(u | w)
        return FS(out)

    def comp(self, T, D):
        return self.unique(FS(q for q in T if self.get("dr", self.get("pb", q)) == D))

    def prod(self, beta, a, b):
        ab = FS([a, b])
        return self.unique(FS(q for q in self.get("pts", beta) if any(ab in X for X in q)))

    # --- the rule, by mode
    def step(self):
        mode = MODENAME[self.get("mode")]
        U, up = self.U, []
        if mode == "M1":                                    # M1: edge atoms (I1)
            def i1(x):
                Nx = self.N(x)
                # Four(x): "there are four pairwise distinct neighbours" (existential)
                if next(itertools.combinations(Nx, 4), None) is None:
                    return False
                return any(y != z and (self.N(y) & self.N(z)) == FS([x]) for y in Nx for z in Nx)
            up.append(("EA", (), FS(x for x in U if i1(x))))
            up.append(("mode", (), MODE["M2"]))
        elif mode == "M2":                                  # M2: pairs (I2), gadget vertices
            EA = self.get("EA")

            Mx = {x: FS(w for g in self.N(x) for w in self.N(g) if w != x) for x in EA}
            P = FS(FS([x, y]) for x in EA for y in EA if x != y and Mx[x] == Mx[y])
            up += [("P", (), P), ("GV", (), U - EA), ("mode", (), MODE["M3"])]
        elif mode == "M3":                                  # M3: pair of an edge atom
            P = self.get("P")
            for a in FS().union(*P):
                up.append(("pr", (a,), self.unique(FS(p for p in P if a in p))))
            up.append(("mode", (), MODE["M4"]))
        elif mode == "M4":                                  # M4: stars
            for g in self.get("GV"):
                up.append(("st", (g,), FS(self.get("pr", a) for a in self.N(g))))
            up.append(("mode", (), MODE["M5"]))
        elif mode == "M5":                                  # M5: base vertices, gadgets
            GV = self.get("GV")
            Vb = FS(self.get("st", g) for g in GV)
            up.append(("Vb", (), Vb))
            for v in Vb:
                up.append(("tau", (v,), FS(self.N(g) for g in GV if self.get("st", g) == v)))
            up.append(("mode", (), MODE["M6"]))
        elif mode == "M6":                                  # M6: initial direction sets
            P = self.get("P")
            for p in P:
                up.append(("cl", (p,), FS([p]) | FS(q for q in P if q != p and self.opp(p, q))))
            up.append(("mode", (), MODE["M7"]))
        elif mode == "M7":                                  # M7: closure by squaring
            P = self.get("P")
            new = {p: FS().union(*(self.get("cl", q) for q in self.get("cl", p))) for p in P}
            if all(new[p] == self.get("cl", p) for p in P):
                up += [("Dirs", (), FS(self.get("cl", p) for p in P)),
                       ("PD", (), FS([EMPTY])), ("mode", (), MODE["M8"])]
            else:
                up += [("cl", (p,), new[p]) for p in P]
        elif mode == "M8":                                  # M8: subsets of directions
            PD, Dirs = self.get("PD"), self.get("Dirs")
            PD2 = PD | FS(A | FS([D]) for A in PD for D in Dirs)
            if PD2 == PD:
                up += [("R4", (v, A), FS([v])) for v in self.get("Vb") for A in PD]
                up.append(("mode", (), MODE["M9"]))
            else:
                up.append(("PD", (), PD2))
        elif mode == "M9":                                  # M9: subcubes by reachability
            PD, Vb = self.get("PD"), self.get("Vb")
            P = self.get("P")
            stable = True
            for v in Vb:
                for A in PD:
                    cur = self.get("R4", v, A)
                    UA = FS().union(*A) if A else EMPTY
                    nxt = cur.union(*[self.ends(p) for p in UA if self.ends(p) & cur])
                    if nxt != cur:
                        stable = False
                        up.append(("R4", (v, A), nxt))
            if stable:
                up = [("SC", (), FS(self.get("R4", v, A) for v in Vb for A in PD)), ("mode", (), MODE["M10"])]
        elif mode == "M10":                                 # M10: free directions
            Dirs = self.get("Dirs")
            for C in self.get("SC"):
                up.append(("fr", (C,), FS(D for D in Dirs if any(self.ends(p) <= C for p in D))))
            up.append(("mode", (), MODE["M11"]))
        elif mode == "M11":                                 # M11: blocks
            Dirs = self.get("Dirs")
            BL = FS(self.blk(C, D) for C in self.get("SC") for D in Dirs - self.get("fr", C))
            up += [("BL", (), BL), ("mode", (), MODE["M12"])]
        elif mode == "M12":                                 # M12: direction, extent, halves of blocks
            Dirs, SC = self.get("Dirs"), self.get("SC")
            for beta in self.get("BL"):
                D = self.unique(FS(D for D in Dirs if beta <= D))
                K = FS().union(*(self.ends(p) for p in beta))
                ex = self.get("fr", K) - FS([D])
                up += [("dr", (beta,), D), ("ex", (beta,), ex)]
                for m in ex:
                    Hs = self.halves(K, m)
                    up.append(("hv", (beta, m), FS(FS(p for p in beta if self.ends(p) <= H) for H in Hs)))
            up.append(("mode", (), MODE["M13a"]))
        elif mode == "M13a":                                # M13a: points, part 1
            BL = self.get("BL")
            if all(self.get("pts", b) != EMPTY for b in BL):
                up.append(("mode", (), MODE["M14"]))
            else:
                for beta in BL:
                    if self.get("pts", beta) != EMPTY or self.get("se", beta) != EMPTY:
                        continue
                    ex = self.get("ex", beta)
                    if not all(self.get("pts", h) != EMPTY for m in ex for h in self.get("hv", beta, m)):
                        continue
                    if ex == EMPTY:
                        p = self.unique(beta)
                        up.append(("pts", (beta,), p))
                        up += [("pb", (a,), beta) for a in p]
                    else:
                        allse = set()
                        for m in ex:
                            S = self.SE(beta, m)
                            allse |= S
                            up += [("sd", (X,), m) for X in S]
                        up.append(("se", (beta,), FS(allse)))
                up.append(("mode", (), MODE["M13b"]))
        elif mode == "M13b":                                # M13b: points, part 2 (gluing)
            for beta in self.get("BL"):
                se = self.get("se", beta)
                if self.get("pts", beta) != EMPTY or se == EMPTY:
                    continue
                cls = set()
                for X in se:
                    cls.add(FS(Y for Y in se if Y == X or (
                        self.get("sd", Y) != self.get("sd", X)
                        and self.Q(X, self.get("sd", Y)) == self.Q(Y, self.get("sd", X)))))
                pts = FS(cls)
                up.append(("pts", (beta,), pts))
                up += [("pb", (q,), beta) for q in pts]
            up.append(("mode", (), MODE["M13a"]))
        elif mode == "M14":                                 # M14: entries
            SC, Dirs = self.get("SC"), self.get("Dirs")
            if all(self.get("done", C) != EMPTY for C in SC):
                top = self.unique(FS(C for C in SC if self.get("fr", C) == Dirs))
                out = TRUE if self.get("nu", top) != EMPTY else FALSE
                up += [("Output", (), out), ("Halt", (), TRUE)]
            else:
                for C in SC:
                    if self.get("done", C) != EMPTY:
                        continue
                    fC = self.get("fr", C)
                    if not all(self.get("done", H) != EMPTY for m in fC for H in self.halves(C, m)):
                        continue
                    if fC == EMPTY:
                        val = self.get("tau", self.unique(C))
                    else:
                        cands = set()
                        for m in fC:
                            Hs = self.halves(C, m)
                            res = set()
                            for H in Hs:
                                H2 = self.unique(Hs - {H})
                                for A in self.get("nu", H):
                                    for B in self.get("nu", H2):
                                        self.join_pairs += 1
                                        if self.comp(A, m) != self.comp(B, m):
                                            continue
                                        res.add(FS(self.prod(self.blk(C, D), self.comp(A, D), self.comp(B, D))
                                                   for D in Dirs - fC))
                            cands.add(FS(res))
                        val = self.unique(FS(cands))
                    up += [("nu", (C,), val), ("done", (C,), TRUE)]
        self.fire(up)

    def run(self, max_steps=10 ** 6):
        self.mark(EMPTY)
        self.mark(TRUE)
        for a in self.U:
            self.mark(a)
        while self.get("Halt") != TRUE and self.steps < max_steps:
            self.step()
        return self.get("Output") == TRUE


def main():
    rng = random.Random(20261207)
    print("A-07 BGS-program run (E1 convention, input (U,R) only)")
    # self-test of the clash rule (BGS 4.6): an inconsistent action must change nothing
    t = Run(FS(), FS())
    t.fire([("f", (), TRUE), ("g", (), TRUE), ("f", (), FALSE)])
    print("self-test: inconsistent action refused:", t.f == {} and t.clashes == 1)
    print("columns: n  N  charges  correct(halted and right)  agree_with_auditor2  steps(all runs)  "
          "5n+ceil(log2(n-1))+15  active(each run, BGS 5.1)  max_active/N^2  join_pairs(last run)  "
          "2n*9^(n-1)  TheUnique_fail(all runs)  clashes(all runs)")
    for n in [int(x) for x in (sys.argv[1:] or ["3", "4", "5", "6"])]:
        V = 1 << n
        N = V * (n + V // 2)
        k = {3: 8, 4: 4}.get(n, 2)
        rows = []
        correct = agree = 0
        for c in range(k):
            t = [rng.randint(0, 1) for _ in range(V)]
            if sum(t) % 2 != c % 2:
                t[0] ^= 1
            U, R = make_input(n, t, rng)
            r = Run(U, R)
            acc = r.run()
            halted = (r.get("Halt") == TRUE)   # a clash would freeze the mode and prevent halting
            correct += (halted and acc == (sum(t) % 2 == 0))
            acc2, built, info = _aud.procedure(U, R, record=False)
            same = (acc2 == acc and info["nu"] == {key[0]: v for key, v in r.f["nu"].items()}
                    and all(info["pts"][b] == r.f["pts"][(b,)] for b in info["pts"]))
            agree += same
            rows.append(r)
        r = rows[-1]
        steps_all = sorted(set(x.steps for x in rows))
        clashes_all = sum(x.clashes for x in rows)
        unique_all = sum(x.unique_fail for x in rows)
        bound = 5 * n + math.ceil(math.log2(n - 1)) + 15   # exact count claimed in note 5.1
        formula = 2 * n * 9 ** (n - 1)   # sum_d C(n,d) 2^(n-d) * 2d * (2^(n-d))^2
        print(f"{n}  {N}  {k}  {correct}/{k}  {agree}/{k}  {steps_all}  {bound}  "
              f"{[len(x.active) for x in rows]}  {max(len(x.active) for x in rows) / N ** 2:.4f}  "
              f"{r.join_pairs}  {formula}  {unique_all}  {clashes_all}")


if __name__ == "__main__":
    main()
