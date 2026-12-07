"""Audit of A-07: independent run of the program of notes/a/A-07-choiceless-program.md, part 4.

Written by the auditor from the note's text, not from checks/A-07_bgs_program.py.
Differences from the builder's script, on purpose:
- own generator of the E1 graph (STATE.md E1), atoms are fresh objects, R is a set of 2-sets;
- N(x) is the term {y in Atoms : R(x,y)}, evaluated from R (memoized: a pure term);
- modes, true, false are hereditarily finite sets built from 0 = {} (as in BGS 4.2, 4.5);
- every step builds the full action of the rule on the old state and checks CONSISTENCY
  (BGS 4.6: an inconsistent action does nothing): clashes are counted;
- M9 updates every location (the program text), not only those that change;
- active objects per BGS 5.1: at every state, critical = atoms, 0, 1, values of dynamic
  functions, components of locations with a value != 0; active = union of TC({y}).
  Counted as the union over all states of the run;
- every preprocessing definition is compared with the ground truth from coordinates
  (known to the generator only): EA, P, pr, st, Vb, tau, Dirs, SC, fr, BL, dr, ex, hv;
- points and entries are compared, set for set, with checks/audit_A-04_impl_procedure.py.
Run: python3 -I checks/audit_A-07_program_rerun.py [n ...]
"""
import importlib.util
import itertools
import math
import os
import random
import sys

FS = frozenset
ZERO = FS()
ONE = FS([ZERO])
TRUE, FALSE = ONE, ZERO


def hf_const(k):
    """k-th mode constant: 1, {1}, {{1}}, ... (distinct HF sets built from 0)."""
    x = ONE
    for _ in range(k):
        x = FS([x])
    return x


MODES = {name: hf_const(i + 1) for i, name in enumerate(
    "M1 M2 M3 M4 M5 M6 M7 M8 M9 M10 M11 M12 M13a M13b M14".split())}
MODES["M1"] = ZERO  # initial state: mode = 0
INV = {v: k for k, v in MODES.items()}


class At:
    __slots__ = ()


def gen(n, t, rng):
    """CFI graph of STATE.md E1 over Q_n with charge t. Returns U, R and the ground truth."""
    V = 1 << n
    edges = [(x, j) for x in range(V) for j in range(n) if not x >> j & 1]
    atom = {(e, b): At() for e in edges for b in (0, 1)}
    R = set()
    gad = {}
    for v in range(V):
        star = [(v & ~(1 << j), j) for j in range(n)]
        for X in range(1 << n):
            if bin(X).count("1") % 2 != t[v]:
                continue
            g = At()
            gad[(v, X)] = g
            for j in range(n):
                R.add(FS([g, atom[(star[j], X >> j & 1)]]))
    U = set(atom.values()) | set(gad.values())
    Rl = list(R)
    rng.shuffle(Rl)
    return FS(U), FS(Rl), dict(edges=edges, atom=atom, gad=gad, V=V)


class Machine:
    def __init__(self, U, R):
        self.U, self.R = U, R
        self.f = {}
        self.steps = 0
        self.clashes = 0
        self.unique_fail = 0
        self.active = set()
        self._N = {}
        self._ends = {}
        self.trace = []

    # ---- state
    def g(self, name, *args):
        return self.f.get(name, {}).get(args, ZERO)

    def unique(self, s):
        if len(s) != 1:
            self.unique_fail += 1
            return ZERO
        (x,) = s
        return x

    # ---- input term N(x) = {y in Atoms : R(x,y)}
    def N(self, x):
        if x not in self._N:
            self._N[x] = FS(y for y in self.U if FS([x, y]) in self.R)
        return self._N[x]

    # ---- BGS 5.1 active objects
    def mark_state(self):
        crit = set(self.U) | {ZERO, ONE}
        for name, tab in self.f.items():
            for args, val in tab.items():
                crit.add(val)
                if val != ZERO:
                    crit.update(args)
        stack = list(crit)
        while stack:
            y = stack.pop()
            if y in self.active:
                continue
            self.active.add(y)
            if isinstance(y, FS):
                stack.extend(y)

    # ---- one step: action on the old state, consistency check, fire
    def fire(self, action):
        loc = {}
        clash = False
        for (name, args, val) in action:
            k = (name, args)
            if k in loc and loc[k] != val:
                clash = True
            loc[k] = val
        if clash:
            self.clashes += 1      # BGS 4.6: inconsistent action does nothing
        else:
            for (name, args), val in loc.items():
                self.f.setdefault(name, {})[args] = val
        self.steps += 1
        self.mark_state()

    # ---- terms of part 3 and 4 of the note
    def ends(self, p):
        if p not in self._ends:
            self._ends[p] = FS(w for w in self.g("Vb") if p in w)
        return self._ends[p]

    def M(self, x):
        out = set()
        for gg in self.N(x):
            out |= self.N(gg)
        return FS(out) - {x}

    def Four(self, x):
        return any(True for _ in itertools.combinations(self.N(x), 4))

    def Opp(self, p, q):
        ep, eq = self.ends(p), self.ends(q)
        if ep & eq:
            return False
        return all(any(a != c and (a & c) for c in eq) for a in ep)

    def halves(self, C, m):
        fC = self.g("fr", C)
        return FS(H for H in self.g("SC") if H <= C and self.g("fr", H) == fC - {m})

    def blk(self, C, D):
        return FS(p for p in D if self.ends(p) & C)

    def K(self, beta):
        return FS(w for p in beta for w in self.ends(p))

    def HV(self, beta, m):
        return FS(FS(p for p in beta if self.ends(p) <= H) for H in self.halves(self.K(beta), m))

    def SE(self, beta, m):
        hv = self.g("hv", beta, m)
        out = set()
        for H in hv:
            H2 = self.unique(hv - {H})
            for a in self.g("pts", H):
                abar = self.unique(self.g("pts", H) - {a})
                for b in self.g("pts", H2):
                    bbar = self.unique(self.g("pts", H2) - {b})
                    out.add(FS([FS([a, b]), FS([abar, bbar])]))
        return FS(out)

    def sp(self, h, m):
        return self.unique(FS(Y for Y in h if self.g("sd", Y) == m))

    def Q(self, X, m):
        out = set()
        for pair in X:
            for h in pair:
                h2 = self.unique(pair - {h})
                for u in self.sp(h, m):
                    for w in self.sp(h2, m):
                        out.add(u | w)
        return FS(out)

    def Cls(self, beta, X):
        se = self.g("se", beta)
        return FS(Y for Y in se if Y == X or (self.g("sd", Y) != self.g("sd", X) and
                                              self.Q(X, self.g("sd", Y)) == self.Q(Y, self.g("sd", X))))

    def comp(self, T, D):
        return self.unique(FS(q for q in T if self.g("dr", self.g("pb", q)) == D))

    def prod(self, beta, a, b):
        ab = FS([a, b])
        return self.unique(FS(q for q in self.g("pts", beta) if any(ab in X for X in q)))

    def J(self, C, m):
        Dirs, fC = self.g("Dirs"), self.g("fr", C)
        hs = self.halves(C, m)
        out = set()
        for H in hs:
            H2 = self.unique(hs - {H})
            for A in self.g("nu", H):
                for B in self.g("nu", H2):
                    if self.comp(A, m) == self.comp(B, m):
                        out.add(FS(self.prod(self.blk(C, D), self.comp(A, D), self.comp(B, D))
                                   for D in Dirs - fC))
        return FS(out)

    # ---- the rule
    def rule(self):
        mode = INV.get(self.g("mode"), "?")
        U, act = self.U, []
        up = lambda name, args, val: act.append((name, tuple(args), val))
        if mode == "M1":
            EA = FS(x for x in U if self.Four(x) and any(
                y != z and (self.N(y) & self.N(z)) == FS([x]) for y in self.N(x) for z in self.N(x)))
            up("EA", (), EA); up("mode", (), MODES["M2"])
        elif mode == "M2":
            EA = self.g("EA")
            P = FS(FS([x, y]) for x in EA for y in EA if y != x and self.M(x) == self.M(y))
            up("P", (), P); up("GV", (), U - EA); up("mode", (), MODES["M3"])
        elif mode == "M3":
            P = self.g("P")
            for a in FS().union(*P):
                up("pr", (a,), self.unique(FS(p for p in P if a in p)))
            up("mode", (), MODES["M4"])
        elif mode == "M4":
            for gg in self.g("GV"):
                up("st", (gg,), FS(self.g("pr", a) for a in self.N(gg)))
            up("mode", (), MODES["M5"])
        elif mode == "M5":
            GV = self.g("GV")
            up("Vb", (), FS(self.g("st", gg) for gg in GV))
            for gg in GV:
                up("tau", (self.g("st", gg),), FS(self.N(g2) for g2 in GV if self.g("st", g2) == self.g("st", gg)))
            up("mode", (), MODES["M6"])
        elif mode == "M6":
            P = self.g("P")
            for p in P:
                up("cl", (p,), FS([p]) | FS(q for q in P if self.Opp(p, q)))
            up("mode", (), MODES["M7"])
        elif mode == "M7":
            P = self.g("P")
            sq = {p: FS().union(*[self.g("cl", q) for q in self.g("cl", p)]) for p in P}
            if all(sq[p] == self.g("cl", p) for p in P):
                up("Dirs", (), FS(self.g("cl", p) for p in P)); up("PD", (), FS([ZERO]))
                up("mode", (), MODES["M8"])
            else:
                for p in P:
                    up("cl", (p,), sq[p])
        elif mode == "M8":
            PD, Dirs = self.g("PD"), self.g("Dirs")
            new = PD | FS(A | FS([D]) for A in PD for D in Dirs)
            if new == PD:
                for w in self.g("Vb"):
                    for A in PD:
                        up("R4", (w, A), FS([w]))
                up("mode", (), MODES["M9"])
            else:
                up("PD", (), new)
        elif mode == "M9":
            Vb, PD = self.g("Vb"), self.g("PD")

            def Step(w, A):
                cur = self.g("R4", w, A)
                UA = FS().union(*A) if A else ZERO
                return cur | FS().union(*[self.ends(p) for p in UA if self.ends(p) & cur])
            st = {(w, A): Step(w, A) for w in Vb for A in PD}
            if all(st[k] == self.g("R4", *k) for k in st):
                up("SC", (), FS(self.g("R4", w, A) for w in Vb for A in PD)); up("mode", (), MODES["M10"])
            else:
                for (w, A), v in st.items():
                    up("R4", (w, A), v)
        elif mode == "M10":
            Dirs = self.g("Dirs")
            for C in self.g("SC"):
                up("fr", (C,), FS(D for D in Dirs if any(self.ends(p) <= C for p in D)))
            up("mode", (), MODES["M11"])
        elif mode == "M11":
            Dirs = self.g("Dirs")
            up("BL", (), FS(self.blk(C, D) for C in self.g("SC") for D in Dirs - self.g("fr", C)))
            up("mode", (), MODES["M12"])
        elif mode == "M12":
            Dirs = self.g("Dirs")
            for b in self.g("BL"):
                d = self.unique(FS(D for D in Dirs if b <= D))
                up("dr", (b,), d)
                ex = self.g("fr", self.K(b)) - FS([d])
                up("ex", (b,), ex)
                for m in ex:
                    up("hv", (b, m), self.HV(b, m))
            up("mode", (), MODES["M13a"])
        elif mode == "M13a":
            BL = self.g("BL")
            if all(self.g("pts", b) != ZERO for b in BL):
                up("mode", (), MODES["M14"])
            else:
                for b in BL:
                    ex = self.g("ex", b)
                    if (self.g("pts", b) == ZERO and self.g("se", b) == ZERO and
                            all(self.g("pts", b2) != ZERO for m in ex for b2 in self.g("hv", b, m))):
                        if ex == ZERO:
                            up("pts", (b,), self.unique(b))
                            for a in self.unique(b):
                                up("pb", (a,), b)
                        else:
                            up("se", (b,), FS().union(*[self.SE(b, m) for m in ex]))
                            for m in ex:
                                for X in self.SE(b, m):
                                    up("sd", (X,), m)
                up("mode", (), MODES["M13b"])
        elif mode == "M13b":
            for b in self.g("BL"):
                if self.g("pts", b) == ZERO and self.g("se", b) != ZERO:
                    up("pts", (b,), FS(self.Cls(b, X) for X in self.g("se", b)))
                    for X in self.g("se", b):
                        up("pb", (self.Cls(b, X),), b)
            up("mode", (), MODES["M13a"])
        elif mode == "M14":
            SC = self.g("SC")
            if all(self.g("done", C) != ZERO for C in SC):
                top = self.unique(FS(C for C in SC if self.g("fr", C) == self.g("Dirs")))
                up("Output", (), TRUE if self.g("nu", top) != ZERO else FALSE)
                up("Halt", (), TRUE)
            else:
                for C in SC:
                    fC = self.g("fr", C)
                    if self.g("done", C) == ZERO and all(self.g("done", H) != ZERO
                                                          for m in fC for H in self.halves(C, m)):
                        up("done", (C,), TRUE)
                        if fC == ZERO:
                            up("nu", (C,), self.g("tau", self.unique(C)))
                        else:
                            up("nu", (C,), self.unique(FS(self.J(C, m) for m in fC)))
        else:
            raise RuntimeError("unknown mode")
        self.trace.append(mode)
        self.fire(act)

    def run(self, cap=10000):
        self.mark_state()
        while self.g("Halt") != TRUE and self.steps < cap:
            self.rule()
        return self.g("Output") == TRUE


def ground_truth_check(m, n, gt):
    """Compare preprocessing objects with coordinates. Returns list of failures."""
    fails = []
    atom, gad, edges, V = gt["atom"], gt["gad"], gt["edges"], gt["V"]
    EA = FS(atom.values())
    if m.g("EA") != EA:
        fails.append("EA")
    pair = {e: FS([atom[(e, 0)], atom[(e, 1)]]) for e in edges}
    if m.g("P") != FS(pair.values()):
        fails.append("P")
    for (e, b), a in atom.items():
        if m.g("pr", a) != pair[e]:
            fails.append("pr"); break
    star = {v: FS(pair[(v & ~(1 << j), j)] for j in range(n)) for v in range(V)}
    for (v, X), gg in gad.items():
        if m.g("st", gg) != star[v]:
            fails.append("st"); break
    if m.g("Vb") != FS(star.values()):
        fails.append("Vb")
    for v in range(V):
        want = FS(m.N(gg) for (v2, X), gg in gad.items() if v2 == v)
        if m.g("tau", star[v]) != want or len(want) != 1 << (n - 1):
            fails.append("tau"); break
    dirs = {j: FS(pair[e] for e in edges if e[1] == j) for j in range(n)}
    if m.g("Dirs") != FS(dirs.values()):
        fails.append("Dirs")
    # subcubes: (base point b with zeros on A, A)
    sub = {}
    for Amask in range(1 << n):
        for b in range(V):
            if b & Amask:
                continue
            verts = FS(star[b | s] for s in range(V) if s & ~Amask == 0)
            sub[(b, Amask)] = verts
    if m.g("SC") != FS(sub.values()) or len(sub) != 3 ** n:
        fails.append("SC")
    for (b, Amask), C in sub.items():
        if m.g("fr", C) != FS(dirs[j] for j in range(n) if Amask >> j & 1):
            fails.append("fr"); break
    blocks = {}
    for (b, Amask), C in sub.items():
        for j in range(n):
            if Amask >> j & 1:
                continue
            bl = FS(pair[(x & ~(1 << j), j)] for x in range(V) if star[x] in C)
            blocks[(b & ~(1 << j), Amask, j)] = bl
    if m.g("BL") != FS(blocks.values()) or len(set(blocks.values())) != n * 3 ** (n - 1):
        fails.append("BL")
    for (b, Amask, j), bl in blocks.items():
        if m.g("dr", bl) != dirs[j]:
            fails.append("dr"); break
        if m.g("ex", bl) != FS(dirs[i] for i in range(n) if Amask >> i & 1):
            fails.append("ex"); break
        for i in range(n):
            if not Amask >> i & 1:
                continue
            want = FS(blocks[((b | s) & ~(1 << j), Amask & ~(1 << i), j)] for s in (0, 1 << i))
            if m.g("hv", bl, dirs[i]) != want:
                fails.append("hv"); return fails
    return fails


def main():
    sys.setrecursionlimit(100000)
    here = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location("aud", os.path.join(here, "audit_A-04_impl_procedure.py"))
    aud = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(aud)
    rng = random.Random(7120607)
    ns = [int(a) for a in sys.argv[1:]] or [3, 4, 5]
    print("audit A-07: independent run of the program text (note part 4)")
    print("n N parity steps formula clashes unique_fail preproc_vs_coords output_ok agree_A04aud active active/N^2 trace_ok")
    for n in ns:
        V = 1 << n
        N = V * (n + V // 2)
        reps = {3: 3, 4: 2}.get(n, 1)
        for par in (0, 1):
            for _ in range(reps):
                t = [rng.randint(0, 1) for _ in range(V)]
                if sum(t) % 2 != par:
                    t[rng.randrange(V)] ^= 1
                U, R, gt = gen(n, t, rng)
                m = Machine(U, R)
                out = m.run()
                ok = out == (par == 0)
                pre = ground_truth_check(m, n, gt)
                acc2, built, info = aud.procedure(U, R, record=False)
                agree = (acc2 == out
                         and info["nu"] == {k[0]: v for k, v in m.f["nu"].items()}
                         and set(info["pts"]) == {k[0] for k in m.f["pts"]}
                         and all(info["pts"][b] == m.f["pts"][(b,)] for b in info["pts"]))
                formula = 5 * n + math.ceil(math.log2(n - 1)) + 15
                # expected mode trace
                L = math.ceil(math.log2(n - 1))
                exp = (["M1", "M2", "M3", "M4", "M5", "M6"] + ["M7"] * (L + 1) + ["M8"] * (n + 1)
                       + ["M9"] * (n + 1) + ["M10", "M11", "M12"] + ["M13a", "M13b"] * n + ["M13a"]
                       + ["M14"] * (n + 2))
                print(n, N, par, m.steps, formula, m.clashes, m.unique_fail, pre or "ok", ok, agree,
                      len(m.active), round(len(m.active) / N ** 2, 4), m.trace == exp, flush=True)


if __name__ == "__main__":
    main()
