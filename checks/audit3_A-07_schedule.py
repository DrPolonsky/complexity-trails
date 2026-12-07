"""A-07, third audit: mechanical check of the schedule of note A-07 section 4
("Schedule of the run", (O_i), Lemma 7, Lemma 8 (a)).

Part 1 (symbolic, n = 3..400): the step ranges of the schedule tile 1..T in order, with
L = ceil(log2(n-1)) computed in integers, t0 = 12+L+2n, T = 5n+L+15 = t0+3n+3, and the
per-phase counts of note section 5.1.

Part 2 (runs, n given on the command line): the input is generated here, with
coordinates. The EXPECTED action of every step i (mode in S_{i-1}; every location written;
every value) is built from coordinates only:
  - preprocessing values from the definitions P1-P7 read in coordinates;
  - the block points Pt(beta) by the recursive definition of A-04 section 3.2
    (pt_{S,j}, x_i), with representatives "all e^0" and "one e^1 at the least vertex";
  - the split elements Sp(beta,m) = {x_m(l) : both parities};
  - nu_C by the formula of A-04 Lemma B (tuples of points whose parities sum to the
    charge of C);
  - the step numbers by the schedule table of the note.
This expected action is compared with the action actually fired by two runners of the
program text: the second audit's interpreter (checks/audit2_A-07_interpreter.py, class
Machine) and the builder's script (checks/A-07_bgs_program.py, class Run). Both are
imported unchanged; only their method `fire` is wrapped to record the action of each step.
After each step the whole state (extent of every dynamic function) is compared with the
state predicted by (O_i): the last scheduled write of each location.

Run: python3 -I checks/audit3_A-07_schedule.py 3 4 5 6
"""
import importlib.util
import itertools
import os
import random
import sys
import time

FS = frozenset
E = FS()
ONE = FS([E])
HERE = os.path.dirname(os.path.abspath(__file__))
MODENAMES = "M1 M2 M3 M4 M5 M6 M7 M8 M9 M10 M11 M12 M13a M13b M14".split()


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, fname))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def vn(k):
    x = E
    for _ in range(k):
        x = x | FS([x])
    return x


MODEV = {nm: vn(i) for i, nm in enumerate(MODENAMES)}


def ceil_log2(m):          # integer ceil(log2 m), m >= 1
    return (m - 1).bit_length()


# ------------------------------------------------------------------ the schedule (note §4)
def schedule_rows(n):
    """Rows of the schedule table, as (first step, last step, mode, label)."""
    L = ceil_log2(n - 1)
    t0 = 12 + L + 2 * n
    T = t0 + 3 * n + 3
    rows = [(1, 1, "M1", "EA"), (2, 2, "M2", "P,GV"), (3, 3, "M3", "pr"), (4, 4, "M4", "st"),
            (5, 5, "M5", "Vb,tau"), (6, 6, "M6", "cl0")]
    rows += [(6 + s, 6 + s, "M7", ("cl", s)) for s in range(1, L + 1)]
    rows += [(7 + L, 7 + L, "M7", "Dirs,PD")]
    rows += [(7 + L + s, 7 + L + s, "M8", ("PD", s)) for s in range(1, n + 1)]
    rows += [(8 + L + n, 8 + L + n, "M8", "R0")]
    rows += [(8 + L + n + s, 8 + L + n + s, "M9", ("R", s)) for s in range(1, n + 1)]
    rows += [(9 + L + 2 * n, 9 + L + 2 * n, "M9", "SC"), (10 + L + 2 * n, 10 + L + 2 * n, "M10", "fr"),
             (11 + L + 2 * n, 11 + L + 2 * n, "M11", "BL"), (t0, t0, "M12", "dr,ex,hv"),
             (t0 + 1, t0 + 1, "M13a", ("leaf",)), (t0 + 2, t0 + 2, "M13b", ("none",))]
    for r in range(2, n + 1):
        rows += [(t0 + 2 * r - 1, t0 + 2 * r - 1, "M13a", ("se", r)),
                 (t0 + 2 * r, t0 + 2 * r, "M13b", ("pts", r))]
    rows.sort()
    rows += [(t0 + 2 * n + 1, t0 + 2 * n + 1, "M13a", "toM14")]
    rows += [(t0 + 2 * n + 1 + k, t0 + 2 * n + 1 + k, "M14", ("nu", k)) for k in range(1, n + 2)]
    rows += [(T, T, "M14", "out")]
    return L, t0, T, rows


def part1(nmax=400):
    bad = []
    for n in range(3, nmax + 1):
        L, t0, T, rows = schedule_rows(n)
        steps = [i for (a, b, _, _) in rows for i in range(a, b + 1)]
        ok = steps == list(range(1, T + 1)) and T == 5 * n + L + 15 == t0 + 3 * n + 3
        # section 5.1 counts per phase
        cnt = {}
        for (a, b, md, _) in rows:
            key = {"M13a": "M13", "M13b": "M13"}.get(md, md)
            cnt[key] = cnt.get(key, 0) + (b - a + 1)
        ok = ok and cnt["M7"] == L + 1 and cnt["M8"] == n + 1 and cnt["M9"] == n + 1 \
            and cnt["M13"] == 2 * n + 1 and cnt["M14"] == n + 2 \
            and sum(cnt[m] for m in ("M1", "M2", "M3", "M4", "M5", "M6")) == 6 \
            and sum(cnt[m] for m in ("M10", "M11", "M12")) == 3
        # L: least s with 2^s >= n-1 (Lemma 4 exact count)
        ok = ok and min(s for s in range(0, 64) if 2 ** s >= n - 1) == L
        if not ok:
            bad.append(n)
    return bad


# ------------------------------------------------------------------ input with coordinates
class Atm:
    __slots__ = ("key",)

    def __init__(self, key):
        self.key = key


def make(n, t, rng):
    V = 1 << n
    at = {}
    for x in range(V):
        for j in range(n):
            if not (x >> j) & 1:
                for b in (0, 1):
                    at[("e", x, j, b)] = Atm(("e", x, j, b))
    gad = {}
    R = set()
    for v in range(V):
        for X in range(1 << n):
            if bin(X).count("1") % 2 != t[v]:
                continue
            g = Atm(("g", v, X))
            gad[(v, X)] = g
            for j in range(n):
                R.add(FS([g, at[("e", v & ~(1 << j), j, (X >> j) & 1)]]))
    U = list(at.values()) + list(gad.values())
    rng.shuffle(U)
    R = list(R)
    rng.shuffle(R)
    return at, gad, U, R


def popc(x):
    return bin(x).count("1")


class Expect:
    """Objects of the note, built from coordinates."""

    def __init__(self, n, t, at, gad):
        self.n, self.t, self.at, self.gad = n, t, at, gad
        V = 1 << n
        self.V = V
        self.pair = {(x, j): FS([at[("e", x, j, 0)], at[("e", x, j, 1)]])
                     for x in range(V) for j in range(n) if not (x >> j) & 1}
        self.star = {v: FS(self.pair[(v & ~(1 << j), j)] for j in range(n)) for v in range(V)}
        self.Dir = {j: FS(self.pair[(x, j)] for x in range(V) if not (x >> j) & 1) for j in range(n)}
        self.nbr = {g: FS(at[("e", v & ~(1 << j), j, (X >> j) & 1)] for j in range(n))
                    for (v, X), g in gad.items()}
        self._pt = {}

    def free(self, D):
        return FS(self.Dir[j] for j in range(self.n) if (D >> j) & 1)

    def verts(self, a, D):
        return [y for y in range(self.V) if (y & ~D) == a]

    def sc(self, a, D):
        return FS(self.star[y] for y in self.verts(a, D))

    def subcubes(self):
        for D in range(1 << self.n):
            for a in range(self.V):
                if a & D == 0:
                    yield a, D

    def blocks(self):          # (a, D, j): j not in D, a zero on D and on j (lower face)
        for D in range(1 << self.n):
            for j in range(self.n):
                if (D >> j) & 1:
                    continue
                for a in range(self.V):
                    if a & D == 0 and not (a >> j) & 1:
                        yield a, D, j

    def blk(self, a, D, j):
        return FS(self.pair[(y, j)] for y in self.verts(a, D))

    def halves(self, a, D, m):
        D2 = D & ~(1 << m)
        return (a, D2), (a | (1 << m), D2)

    # A-04 §3.2: pt_{S,j}(l); representative labelling: all e^0, and for parity 1 one e^1
    # on the edge at the least vertex a of S (which lies in the 0-half of every split).
    def pt(self, a, D, j, par):
        key = (a, D, j, par)
        if key in self._pt:
            return self._pt[key]
        if D == 0:
            val = self.at[("e", a, j, par)]
        else:
            val = FS(self.x(a, D, j, i, par) for i in range(self.n) if (D >> i) & 1)
        self._pt[key] = val
        return val

    def x(self, a, D, j, i, par):      # x_i(l) = {{a,b},{abar,bbar}}
        (a0, D2), (a1, _) = self.halves(a, D, i)
        A, Ab = self.pt(a0, D2, j, par), self.pt(a0, D2, j, 1 - par)
        B, Bb = self.pt(a1, D2, j, 0), self.pt(a1, D2, j, 1)
        return FS([FS([A, B]), FS([Ab, Bb])])

    def Pt(self, a, D, j):
        return FS([self.pt(a, D, j, 0), self.pt(a, D, j, 1)])

    def Sp(self, a, D, j, m):
        return FS([self.x(a, D, j, m, 0), self.x(a, D, j, m, 1)])

    def nu(self, a, D):                 # A-04 Lemma B, right-hand side
        O = [j for j in range(self.n) if not (D >> j) & 1]
        ch = sum(self.t[v] for v in self.verts(a, D)) % 2
        out = set()
        for pars in itertools.product((0, 1), repeat=len(O)):
            if sum(pars) % 2 != ch:
                continue
            out.add(FS(self.pt(a & ~(1 << j), D, j, p) for j, p in zip(O, pars)))
        return FS(out)

    # -------------------------------------------------------------- scheduled actions
    def actions(self):
        """dict step -> (mode name in S_{i-1}, {(f, args): value})"""
        n, V = self.n, self.V
        L, t0, T, rows = schedule_rows(n)
        EA = FS(self.at.values())
        GV = FS(self.gad.values())
        P = FS(self.pair.values())
        Vb = FS(self.star.values())
        pr_of = {}
        for (x, j), p in self.pair.items():
            for a in p:
                pr_of[a] = p
        out = {}

        def M(nm):
            return MODEV[nm]

        def cl(s):
            r = 2 ** s
            return {("cl", (self.pair[(x, j)],)): FS(self.pair[(y, j)] for y in range(V)
                                                       if not (y >> j) & 1 and popc(x ^ y) <= r)
                    for (x, j) in self.pair}

        def PD(s):
            return FS(self.free(D) for D in range(1 << n) if popc(D) <= s)

        def R(s):
            d = {}
            for x in range(V):
                for D in range(1 << n):
                    d[("R4", (self.star[x], self.free(D)))] = FS(
                        self.star[y] for y in range(V) if (x ^ y) & ~D == 0 and popc(x ^ y) <= s)
            return d

        for (i, _, md, lab) in rows:
            w = {}
            if lab == "EA":
                w = {("EA", ()): EA, ("mode", ()): M("M2")}
            elif lab == "P,GV":
                w = {("P", ()): P, ("GV", ()): GV, ("mode", ()): M("M3")}
            elif lab == "pr":
                w = {("pr", (a,)): pr_of[a] for a in EA}
                w[("mode", ())] = M("M4")
            elif lab == "st":
                w = {("st", (g,)): self.star[v] for (v, X), g in self.gad.items()}
                w[("mode", ())] = M("M5")
            elif lab == "Vb,tau":
                w = {("Vb", ()): Vb}
                for v in range(V):
                    w[("tau", (self.star[v],))] = FS(self.nbr[g] for (u, X), g in self.gad.items() if u == v)
                w[("mode", ())] = M("M6")
            elif lab == "cl0":
                w = cl(0)
                w[("mode", ())] = M("M7")
            elif isinstance(lab, tuple) and lab[0] == "cl":
                w = cl(lab[1])
            elif lab == "Dirs,PD":
                w = {("Dirs", ()): FS(self.Dir.values()), ("PD", ()): PD(0), ("mode", ()): M("M8")}
            elif isinstance(lab, tuple) and lab[0] == "PD":
                w = {("PD", ()): PD(lab[1])}
            elif lab == "R0":
                w = R(0)
                w[("mode", ())] = M("M9")
            elif isinstance(lab, tuple) and lab[0] == "R":
                w = R(lab[1])
            elif lab == "SC":
                w = {("SC", ()): FS(self.sc(a, D) for a, D in self.subcubes()), ("mode", ()): M("M10")}
            elif lab == "fr":
                w = {("fr", (self.sc(a, D),)): self.free(D) for a, D in self.subcubes()}
                w[("mode", ())] = M("M11")
            elif lab == "BL":
                w = {("BL", ()): FS(self.blk(a, D, j) for a, D, j in self.blocks()), ("mode", ()): M("M12")}
            elif lab == "dr,ex,hv":
                for a, D, j in self.blocks():
                    b = self.blk(a, D, j)
                    w[("dr", (b,))] = self.Dir[j]
                    w[("ex", (b,))] = self.free(D)
                    for m in range(n):
                        if (D >> m) & 1:
                            (a0, D2), (a1, _) = self.halves(a, D, m)
                            w[("hv", (b, self.Dir[m]))] = FS([self.blk(a0, D2, j), self.blk(a1, D2, j)])
                w[("mode", ())] = M("M13a")
            elif lab == ("leaf",):
                for a, D, j in self.blocks():
                    if D == 0:
                        b = self.blk(a, D, j)
                        w[("pts", (b,))] = self.Pt(a, D, j)
                        for q in self.Pt(a, D, j):
                            w[("pb", (q,))] = b
                w[("mode", ())] = M("M13b")
            elif lab == ("none",):
                w = {("mode", ()): M("M13a")}
            elif isinstance(lab, tuple) and lab[0] == "se":
                r = lab[1]
                for a, D, j in self.blocks():
                    if popc(D) == r - 1:
                        b = self.blk(a, D, j)
                        se = set()
                        for m in range(n):
                            if (D >> m) & 1:
                                for X in self.Sp(a, D, j, m):
                                    se.add(X)
                                    w[("sd", (X,))] = self.Dir[m]
                        w[("se", (b,))] = FS(se)
                w[("mode", ())] = M("M13b")
            elif isinstance(lab, tuple) and lab[0] == "pts":
                r = lab[1]
                for a, D, j in self.blocks():
                    if popc(D) == r - 1:
                        b = self.blk(a, D, j)
                        w[("pts", (b,))] = self.Pt(a, D, j)
                        for q in self.Pt(a, D, j):
                            w[("pb", (q,))] = b
                w[("mode", ())] = M("M13a")
            elif lab == "toM14":
                w = {("mode", ()): M("M14")}
            elif isinstance(lab, tuple) and lab[0] == "nu":
                k = lab[1]
                for a, D in self.subcubes():
                    if popc(D) == k - 1:
                        C = self.sc(a, D)
                        w[("done", (C,))] = ONE
                        w[("nu", (C,))] = self.nu(a, D)
            elif lab == "out":
                w = {("Output", ()): ONE if sum(self.t) % 2 == 0 else E, ("Halt", ()): ONE}
            out[i] = (md, w)
        return L, t0, T, out


# ------------------------------------------------------------------ recording wrappers
def record_audit2(mod, U, R):
    class Rec(mod.Machine):
        def fire(self, up):
            act = {}
            dup = False
            for name, args, val in up:
                k = (name, tuple(args))
                if k in act and act[k] != val:
                    dup = True
                act[k] = val
            self.rec.append((self.trace[-1], act, dup))
            super().fire(up)
            self.states.append({nm: {a: v for a, v in tab.items() if v != E} for nm, tab in self.f.items()})

    m = Rec(set(U), set(R), "vn")
    m.rec, m.states = [], []
    out = m.run()
    return m.rec, m.states, out, dict(m.ufail), m.clashes


def record_builder(mod, U, R):
    class Rec(mod.Run):
        def step(self):
            self.cur = mod.MODENAME[self.get("mode")]
            super().step()

        def fire(self, updates):
            act = {}
            dup = False
            for name, args, val in updates:
                k = (name, tuple(args))
                if k in act and act[k] != val:
                    dup = True
                act[k] = val
            self.rec.append((self.cur, act, dup))
            super().fire(updates)
            self.states.append({nm: {a: v for a, v in tab.items() if v != E} for nm, tab in self.f.items()})

    m = Rec(FS(U), FS(FS(r) for r in R))
    m.rec, m.states = [], []
    out = m.run()
    return m.rec, m.states, out, m.unique_fail, m.clashes


def compare(n, exp_actions, T, rec, states, noop_ok=False):
    """Returns (ok, first problem, omitted no-op updates). Checks mode, location set and
    values of every step, and after every step the whole state against (O_i). With
    noop_ok, a scheduled update may be missing from the run's action if it rewrites the
    value the location already has (then the sequel state is the same, BGS 4.6); such
    omissions are counted per function."""
    omitted = {}
    if len(rec) != T:
        return False, "number of steps %d != T=%d" % (len(rec), T), omitted
    state = {}
    for i in range(1, T + 1):
        md, w = exp_actions[i]
        rmd, act, dup = rec[i - 1]
        if rmd != md:
            return False, "step %d: mode %s, schedule %s" % (i, rmd, md), omitted
        if dup:
            return False, "step %d: clashing updates" % i, omitted
        extra = set(act) - set(w)
        miss = set(w) - set(act)
        if noop_ok and not extra:
            really = {k for k in miss if state.get(k[0], {}).get(k[1], E) != w[k]}
            for k in miss - really:
                omitted[k[0]] = omitted.get(k[0], 0) + 1
            miss = really
        if extra or miss:
            return False, "step %d (%s): locations differ; extra in run %s, missing %s" % (
                i, md, sorted({k[0] for k in extra}), sorted({k[0] for k in miss})), omitted
        w = {k: v for k, v in w.items() if k in act or not noop_ok}
        for k in w:
            if act[k] != w[k]:
                return False, "step %d (%s): value differs at %s" % (i, md, k[0]), omitted
        for (nm, args), v in exp_actions[i][1].items():
            state.setdefault(nm, {})[args] = v
        pred = {nm: {a: v for a, v in tab.items() if v != E} for nm, tab in state.items()}
        pred = {nm: tab for nm, tab in pred.items() if tab}
        got = {nm: tab for nm, tab in states[i - 1].items() if tab}
        if pred != got:
            return False, "step %d: state differs from (O_i)" % i, omitted
        halt = got.get("Halt", {}).get((), E)
        if (halt != E) != (i == T):
            return False, "step %d: Halt %s" % (i, halt != E), omitted
    return True, "", omitted


def main():
    sys.setrecursionlimit(100000)
    a2 = load("a2", "audit2_A-07_interpreter.py")
    bp = load("bp", "A-07_bgs_program.py")
    print("A-07 audit 3: schedule of note section 4 against actual runs")
    bad = part1()
    print("part 1: schedule rows tile 1..T, T=5n+L+15=t0+3n+3, section 5.1 counts, L exact, n=3..400:",
          "pass" if not bad else "FAIL at n=%s" % bad[:10])
    ns = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6]
    rng = random.Random(20261208)
    print("n L t0 T parity runner steps schedule_match(mode,locations,values,state O_i,Halt) "
          "TheUnique_fail clashes output_ok first_problem omitted_noop_updates secs")
    print("(audit2: exact match of every action required; builder: scheduled updates that"
          " rewrite an unchanged value may be omitted, and are counted)")
    for n in ns:
        V = 1 << n
        reps = {3: 3, 4: 2}.get(n, 1)
        for par in (0, 1):
            for _ in range(reps):
                t = [rng.randint(0, 1) for _ in range(V)]
                if sum(t) % 2 != par:
                    t[rng.randrange(V)] ^= 1
                at, gad, U, R = make(n, t, rng)
                ex = Expect(n, t, at, gad)
                L, t0, T, acts = ex.actions()
                for name, fn, mod in (("audit2", record_audit2, a2), ("builder", record_builder, bp)):
                    s0 = time.time()
                    rec, states, out, uf, cl = fn(mod, U, R)
                    if name == "audit2" and not getattr(main, "neg_done", False):
                        main.neg_done = True
                        res = []
                        # negative controls: each mutated schedule must be rejected
                        m1 = dict(acts); m1[t0 + 3] = ("M13b", acts[t0 + 3][1])
                        res.append(compare(n, m1, T, rec, states)[0])
                        m2 = dict(acts); w2 = dict(acts[t0 + 3][1])
                        w2.pop(next(k for k in w2 if k[0] == "sd")); m2[t0 + 3] = (acts[t0 + 3][0], w2)
                        res.append(compare(n, m2, T, rec, states)[0])
                        kk = T - 1; w3 = dict(acts[kk][1])
                        k3 = next(k for k in w3 if k[0] == "nu"); w3[k3] = E if w3[k3] != E else ONE
                        m3 = dict(acts); m3[kk] = (acts[kk][0], w3)
                        res.append(compare(n, m3, T, rec, states)[0])
                        m4 = dict(acts); w4 = dict(acts[t0 + 4][1])
                        k4 = next(k for k in w4 if k[0] == "pb"); w4[k4] = E
                        m4[t0 + 4] = (acts[t0 + 4][0], w4)
                        res.append(compare(n, m4, T, rec, states)[0])
                        print("negative controls (mode, missing sd, wrong nu, wrong pb) rejected:",
                              "pass" if not any(res) else "FAIL %s" % res, flush=True)
                    ok, why, om = compare(n, acts, T, rec, states, noop_ok=(name == "builder"))
                    print(n, L, t0, T, par, name, len(rec), ok, uf or 0, cl, out == (par == 0),
                          why or "-", om or "-", round(time.time() - s0, 1), flush=True)


if __name__ == "__main__":
    main()
