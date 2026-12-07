"""A-07, second audit: an independent interpreter of the program text of
notes/a/A-07-choiceless-program.md, part 4, written from the note only.

Semantics (BGS arXiv math/9705225, 4.6): in each step every update of the fired rule is
evaluated in the current state; if two updates give one location different values the
action is inconsistent, NOTHING is changed, and the clash is reported (the run then stops,
since the state would repeat forever).

Objects: atoms are instances of class At (identity hash, no order); every other object is a
frozenset. 0 = frozenset(), 1 = {0}. Modes are von Neumann ordinals 0..14 (M1 = 0, the
initial value of every dynamic function). A second run of the active-object count uses the
other encoding 0, {1}^k (as in the first audit's script) to explain the difference of 2.

Values of pure terms (N(x), ends, halves) may be computed with sharing inside one step;
this changes no value. Nothing is cached across steps.

Reported per run: steps vs 5n+ceil(log2(n-1))+15, mode trace, clashes, TheUnique applied to a
non-singleton (per use site; Boolean conjunctions are evaluated left to right with
short-circuit, see the hand-in), output vs parity, agreement of every pts(beta) and nu(C) with
checks/audit_A-04_impl_procedure.py, active objects (BGS 5.1) with a breakdown.
"""
import importlib.util
import itertools
import math
import os
import random
import sys
import time
from collections import Counter

FS = frozenset
E = FS()
ONE = FS([E])
TRUE, FALSE = ONE, E


class At:
    __slots__ = ()


def vn(k):
    x = E
    for _ in range(k):
        x = x | FS([x])
    return x


def chain(k):  # 0 for k=0, else {..{1}..} with k-1 braces around 1 (first-audit style)
    if k == 0:
        return E
    x = ONE
    for _ in range(k):
        x = FS([x])
    return x


MODENAMES = "M1 M2 M3 M4 M5 M6 M7 M8 M9 M10 M11 M12 M13a M13b M14".split()


def elems(x):
    return x if isinstance(x, frozenset) else E


class Clash(Exception):
    pass


class Machine:
    def __init__(self, U, R, enc="vn", full=False):
        self.full = full
        self.U = FS(U)
        self.adj = {x: set() for x in U}
        for r in R:
            a, b = tuple(r)
            self.adj[a].add(b)
            self.adj[b].add(a)
        self.Nx = {x: FS(s) for x, s in self.adj.items()}   # value of {y in Atoms : R(x,y)}
        self.enc = enc
        self.M = {nm: (vn(i) if enc == "vn" else (E if i == 0 else chain(i + 1)))
                  for i, nm in enumerate(MODENAMES)}
        self.MN = {v: k for k, v in self.M.items()}
        self.f = {}
        self.steps = 0
        self.trace = []
        self.clashes = 0
        self.ufail = Counter()
        self.seen = set()
        self.crit_kinds = Counter()

    # ---- state access
    def g(self, name, *args):
        return self.f.get(name, {}).get(tuple(args), E)

    def TU(self, x, site):
        x = elems(x)
        if len(x) == 1:
            return next(iter(x))
        self.ufail[site] += 1
        return E

    # ---- pure terms of part 3
    def N(self, x):
        return self.Nx.get(x, E) if not isinstance(x, frozenset) else E

    def ends(self, p):
        Vb = self.g("Vb")
        return FS(w for w in Vb if p in w)

    def adjb(self, w, w2):
        return w != w2 and bool(w & w2)

    def Opp(self, p, q, ends):
        ep, eq = ends[p], ends[q]
        if ep & eq:
            return False
        return all(any(self.adjb(a, c) for c in eq) for a in ep)

    def blk(self, C, D, ends):
        return FS(p for p in D if ends[p] & C)

    def K(self, beta, ends):
        return FS(itertools.chain.from_iterable(ends[p] for p in beta))

    def halves(self, C, m, byfr):
        target = self.g("fr", C) - FS([m])
        return FS(H for H in byfr.get(target, ()) if H <= C)

    # ---- one step
    def step(self):
        mode = self.g("mode")
        mn = self.MN.get(mode)
        if mn is None:
            raise RuntimeError("mode value is not a mode constant")
        self.trace.append(mn)
        up = []

        def u(name, args, val):
            up.append((name, tuple(args), val))

        U = self.U
        if mn == "M1":
            def four(x):
                Nx = self.N(x)
                for a, b, c, d in itertools.combinations(Nx, 4):   # four pairwise distinct
                    return True
                return False
            EA = FS(x for x in U if four(x) and any(
                y != z and (self.N(y) & self.N(z)) == FS([x]) for y in self.N(x) for z in self.N(x)))
            u("EA", (), EA); u("mode", (), self.M["M2"])
        elif mn == "M2":
            EA = self.g("EA")

            def Mx(x):
                return FS(itertools.chain.from_iterable(self.N(g) for g in self.N(x))) - FS([x])
            Mv = {x: Mx(x) for x in EA}
            P = FS(itertools.chain.from_iterable(
                [FS(FS([x, y]) for y in EA if y != x and Mv[x] == Mv[y]) for x in EA]))
            u("P", (), P); u("GV", (), U - EA); u("mode", (), self.M["M3"])
        elif mn == "M3":
            P = self.g("P")
            for a in FS(itertools.chain.from_iterable(elems(p) for p in P)):
                u("pr", (a,), self.TU(FS(p for p in P if a in p), "pr"))
            u("mode", (), self.M["M4"])
        elif mn == "M4":
            for g in self.g("GV"):
                u("st", (g,), FS(self.g("pr", a) for a in self.N(g)))
            u("mode", (), self.M["M5"])
        elif mn == "M5":
            GV = self.g("GV")
            u("Vb", (), FS(self.g("st", g) for g in GV))
            for g in GV:
                s = self.g("st", g)
                u("tau", (s,), FS(self.N(g2) for g2 in GV if self.g("st", g2) == s))
            u("mode", (), self.M["M6"])
        elif mn == "M6":
            P = self.g("P")
            ends = {p: self.ends(p) for p in P}
            for p in P:
                u("cl", (p,), FS([p]) | FS(q for q in P if self.Opp(p, q, ends)))
            u("mode", (), self.M["M7"])
        elif mn == "M7":
            P = self.g("P")
            new = {p: FS(itertools.chain.from_iterable(self.g("cl", q) for q in self.g("cl", p))) for p in P}
            if all(new[p] == self.g("cl", p) for p in P):
                u("Dirs", (), FS(self.g("cl", p) for p in P)); u("PD", (), FS([E]))
                u("mode", (), self.M["M8"])
            else:
                for p in P:
                    u("cl", (p,), new[p])
        elif mn == "M8":
            PD, Dirs = self.g("PD"), self.g("Dirs")
            nxt = PD | FS(A | FS([D]) for A in PD for D in Dirs)
            if nxt == PD:
                for w in self.g("Vb"):
                    for A in PD:
                        u("R4", (w, A), FS([w]))
                u("mode", (), self.M["M9"])
            else:
                u("PD", (), nxt)
        elif mn == "M9":
            Vb, PD = self.g("Vb"), self.g("PD")
            ends = {p: self.ends(p) for p in self.g("P")}

            def Step(w, A):
                r = self.g("R4", w, A)
                pa = FS(itertools.chain.from_iterable(elems(D) for D in A))
                return r | FS(itertools.chain.from_iterable(ends[p] for p in pa if ends[p] & r))
            st = {(w, A): Step(w, A) for w in Vb for A in PD}
            if all(st[(w, A)] == self.g("R4", w, A) for w in Vb for A in PD):
                u("SC", (), FS(self.g("R4", w, A) for w in Vb for A in PD))
                u("mode", (), self.M["M10"])
            else:
                for w in Vb:
                    for A in PD:
                        u("R4", (w, A), st[(w, A)])
        elif mn == "M10":
            ends = {p: self.ends(p) for p in self.g("P")}
            for C in self.g("SC"):
                u("fr", (C,), FS(D for D in self.g("Dirs") if any(ends[p] <= C for p in D)))
            u("mode", (), self.M["M11"])
        elif mn == "M11":
            ends = {p: self.ends(p) for p in self.g("P")}
            Dirs = self.g("Dirs")
            BL = FS(itertools.chain.from_iterable(
                [FS(self.blk(C, D, ends) for D in Dirs - self.g("fr", C)) for C in self.g("SC")]))
            u("BL", (), BL); u("mode", (), self.M["M12"])
        elif mn == "M12":
            ends = {p: self.ends(p) for p in self.g("P")}
            Dirs, SC = self.g("Dirs"), self.g("SC")
            byfr = {}
            for H in SC:
                byfr.setdefault(self.g("fr", H), []).append(H)
            for beta in self.g("BL"):
                drt = self.TU(FS(D for D in Dirs if beta <= D), "dr")
                u("dr", (beta,), drt)
                Kb = self.K(beta, ends)
                exv = self.g("fr", Kb) - FS([drt])
                u("ex", (beta,), exv)
                for m in exv:
                    HV = FS(FS(p for p in beta if ends[p] <= H) for H in self.halves(Kb, m, byfr))
                    u("hv", (beta, m), HV)
            u("mode", (), self.M["M13a"])
        elif mn == "M13a":
            BL = self.g("BL")
            if all(self.g("pts", b) != E for b in BL):
                u("mode", (), self.M["M14"])
            else:
                for beta in BL:
                    exb = self.g("ex", beta)
                    if (self.g("pts", beta) == E and self.g("se", beta) == E
                            and all(self.g("pts", b2) != E for m in exb for b2 in self.g("hv", beta, m))):
                        if exb == E:
                            pv = self.TU(beta, "leaf")
                            u("pts", (beta,), pv)
                            for a in elems(pv):
                                u("pb", (a,), beta)
                        else:
                            SEm = {m: self.SE(beta, m) for m in exb}
                            u("se", (beta,), FS(itertools.chain.from_iterable(SEm.values())))
                            for m in exb:
                                for X in SEm[m]:
                                    u("sd", (X,), m)
                u("mode", (), self.M["M13b"])
        elif mn == "M13b":
            for beta in self.g("BL"):
                se = self.g("se", beta)
                if self.g("pts", beta) == E and se != E:
                    u("pts", (beta,), FS(self.Cls(beta, X) for X in se))
                    for X in se:
                        u("pb", (self.Cls(beta, X),), beta)
            u("mode", (), self.M["M13a"])
        elif mn == "M14":
            SC, Dirs = self.g("SC"), self.g("Dirs")
            if all(self.g("done", C) != E for C in SC):
                top = self.TU(FS(C for C in SC if self.g("fr", C) == Dirs), "top")
                u("Output", (), TRUE if self.g("nu", top) != E else FALSE)
                u("Halt", (), TRUE)
            else:
                ends = {p: self.ends(p) for p in self.g("P")}
                byfr = {}
                for H in SC:
                    byfr.setdefault(self.g("fr", H), []).append(H)
                for C in SC:
                    frC = self.g("fr", C)
                    if self.g("done", C) == E and all(self.g("done", H) != E for m in frC
                                                      for H in self.halves(C, m, byfr)):
                        u("done", (C,), TRUE)
                        if frC == E:
                            u("nu", (C,), self.g("tau", self.TU(C, "leafvertex")))
                        else:
                            u("nu", (C,), self.TU(FS(self.J(C, m, ends, byfr) for m in frC), "nu"))
        self.fire(up)

    # ---- terms of the main part
    def SE(self, beta, m):
        hv = self.g("hv", beta, m)
        out = set()
        for H in hv:
            H2 = self.TU(hv - FS([H]), "H'")
            pH, pH2 = self.g("pts", H), self.g("pts", H2)
            for a in elems(pH):
                abar = self.TU(pH - FS([a]), "abar")
                for b in elems(pH2):
                    bbar = self.TU(pH2 - FS([b]), "bbar")
                    out.add(FS([FS([a, b]), FS([abar, bbar])]))
        return FS(out)

    def sp(self, h, m):
        return self.TU(FS(Y for Y in elems(h) if self.g("sd", Y) == m), "sp")

    def Q(self, X, m2):
        out = set()
        for pi in X:
            for h in pi:
                h2 = self.TU(pi - FS([h]), "partner")
                for uu in elems(self.sp(h, m2)):
                    for ww in elems(self.sp(h2, m2)):
                        out.add(uu | ww)
        return FS(out)

    def Cls(self, beta, X):
        se = self.g("se", beta)
        sx = self.g("sd", X)
        if self.full:   # every subterm of the guard evaluated (BGS: every term has a value)
            out = []
            for Y in se:
                c1 = (Y == X)
                c2 = (self.g("sd", Y) != sx)
                c3 = (self.Q(X, self.g("sd", Y)) == self.Q(Y, sx))
                if c1 or (c2 and c3):
                    out.append(Y)
            return FS(out)
        return FS(Y for Y in se if Y == X or (self.g("sd", Y) != sx
                                               and self.Q(X, self.g("sd", Y)) == self.Q(Y, sx)))

    def comp(self, T, D):
        return self.TU(FS(q for q in elems(T) if self.g("dr", self.g("pb", q)) == D), "comp")

    def prod(self, beta, a, b):
        pr = FS([a, b])
        return self.TU(FS(q for q in self.g("pts", beta) if any(pr in X for X in elems(q))), "prod")

    def J(self, C, m, ends, byfr):
        Dirs = self.g("Dirs")
        out = set()
        hs = self.halves(C, m, byfr)
        outside = Dirs - self.g("fr", C)
        for H in hs:
            H2 = self.TU(hs - FS([H]), "H'J")
            for A in elems(self.g("nu", H)):
                cAm = self.comp(A, m)
                for Bt in elems(self.g("nu", H2)):
                    self.joinpairs += 1
                    if cAm == self.comp(Bt, m):
                        out.add(FS(self.prod(self.blk(C, D, ends), self.comp(A, D), self.comp(Bt, D))
                                   for D in outside))
        return FS(out)

    # ---- BGS 4.6: consistent action fires, inconsistent action does nothing
    def fire(self, up):
        loc = {}
        for name, args, val in up:
            k = (name, args)
            if k in loc and loc[k] != val:
                self.clashes += 1
                raise Clash("clash at %s in step %d (mode %s)" % (name, self.steps + 1, self.trace[-1]))
            loc[k] = val
        for (name, args), val in loc.items():
            self.f.setdefault(name, {})[args] = val
        self.steps += 1
        self.mark()

    # ---- BGS 5.1 active objects (union over the run)
    def mark(self):
        crit = set(self.U) | {E, ONE}
        for name, tab in self.f.items():
            for args, val in tab.items():
                crit.add(val)
                if val != E:
                    crit.update(args)
        st = [x for x in crit if x not in self.seen]
        while st:
            y = st.pop()
            if y in self.seen:
                continue
            self.seen.add(y)
            if isinstance(y, frozenset):
                st.extend(z for z in y if z not in self.seen)

    def run(self, maxsteps=10000):
        self.joinpairs = 0
        self.mark()
        while self.g("Halt") == E and self.steps < maxsteps:
            self.step()
        return self.g("Output") != E


def gen(n, t, rng):
    """CFI graph of STATE.md E1 over Q_n with charge t (no e0-e1 edge, no colours)."""
    V = 1 << n
    edges = [(x, j) for x in range(V) for j in range(n) if not (x >> j) & 1]
    at = {(e, b): At() for e in edges for b in (0, 1)}
    R = set()
    for v in range(V):
        Ev = [((v & ~(1 << j)), j) for j in range(n)]
        for bits in range(1 << n):
            if bin(bits).count("1") % 2 != t[v]:
                continue
            g = At()
            at[("g", v, bits)] = g
            for i, e in enumerate(Ev):
                R.add(FS([g, at[(e, (bits >> i) & 1)]]))
    U = list(at.values())
    rng.shuffle(U)
    R = list(R)
    rng.shuffle(R)
    return set(U), set(R)


def main():
    sys.setrecursionlimit(100000)
    here = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location("ref", os.path.join(here, "audit_A-04_impl_procedure.py"))
    ref = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ref)
    rng = random.Random(20261207)
    ns = [int(a) for a in sys.argv[1:]] or [3, 4, 5]
    print("A-07 audit 2: interpreter of the program text, strict clash rule (BGS 4.6)")
    # self-test of the clash rule: an inconsistent action changes nothing and is reported
    mt = Machine(set(), set())
    mt.f = {"x": {(): ONE}}
    mt.trace = ["selftest"]
    try:
        mt.fire([("x", (), E), ("x", (), ONE), ("y", (), ONE)])
        st_ok = False
    except Clash:
        st_ok = (mt.f == {"x": {(): ONE}} and mt.steps == 0 and mt.clashes == 1)
    mt.fire([("x", (), E), ("x", (), E), ("y", (), ONE)])
    st_ok = st_ok and mt.f == {"x": {(): E}, "y": {(): ONE}}
    print("self-test of the clash rule:", "pass" if st_ok else "FAIL")
    print("n N parity steps formula trace_ok clashes TheUnique_nonsingleton output_ok "
          "agree_ref active(vn) active(chain) joinpairs 2n9^(n-1) secs "
          "[full-evaluation run of Cls: TheUnique on non-singletons, same output and pts]")
    for n in ns:
        V = 1 << n
        N = V * (n + V // 2)
        L = math.ceil(math.log2(n - 1))
        formula = 5 * n + L + 15
        exp = (["M1", "M2", "M3", "M4", "M5", "M6"] + ["M7"] * (L + 1) + ["M8"] * (n + 1)
               + ["M9"] * (n + 1) + ["M10", "M11", "M12"] + ["M13a", "M13b"] * n + ["M13a"]
               + ["M14"] * (n + 2))
        reps = {3: 4, 4: 2}.get(n, 1)
        for par in (0, 1):
            for _ in range(reps):
                t0 = time.time()
                t = [rng.randint(0, 1) for _ in range(V)]
                if sum(t) % 2 != par:
                    t[rng.randrange(V)] ^= 1
                U, R = gen(n, t, rng)
                res = {}
                for enc in ("vn", "chain") if n <= 4 else ("vn",):
                    m = Machine(U, R, enc)
                    try:
                        out = m.run()
                    except Clash as c:
                        print("CLASH", c)
                        out = None
                    res[enc] = (m, out)
                m, out = res["vn"]
                acc, built, info = ref.procedure(U, R, record=False)
                nu = {k[0]: v for k, v in m.f.get("nu", {}).items()}
                pts = {k[0]: v for k, v in m.f.get("pts", {}).items()}
                agree = (acc == out and info["nu"] == nu and info["pts"] == pts)
                ach = len(res["chain"][0].seen) if "chain" in res else "-"
                extra = ""
                if n <= 5:
                    mf = Machine(U, R, "vn", full=True)
                    outf = mf.run()
                    extra = "[full: %s, same=%s]" % (dict(mf.ufail) or 0,
                                                     outf == out and mf.f.get("pts") == m.f.get("pts")
                                                     and mf.f.get("nu") == m.f.get("nu"))
                print(n, N, par, m.steps, formula, m.trace == exp, m.clashes,
                      dict(m.ufail) or 0, out == (par == 0), agree, len(m.seen), ach,
                      m.joinpairs, 2 * n * 9 ** (n - 1), round(time.time() - t0, 1), extra, flush=True)


if __name__ == "__main__":
    main()
