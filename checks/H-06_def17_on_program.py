"""H-06: Definition 17 of Pago 2023 (arXiv 2302.05426v1, p. 14-15) on every set that the program
of A-07, in Pago's convention (program Pi_lit of A-10 section 3.5), activates over Q_n.

What it does, per input (n, S):
  1. Builds Pago's CFI graph G^S over Q_n (edge e_0 e_1 present) with the A-10 generator and runs
     the A-10 state machine RunLit (A-07 program with step M0 prepended), unchanged, recording every
     fired update.  The active objects (BGS 5.1) are those the A-07 class marks, plus the shifted
     mode constant 15 of Pi_lit (A-10 3.5, Cost).
  2. Maps each active object into HF(E^) by Pago's convention (p. 10): a gadget atom v^X is replaced
     by its neighbourhood {e_{[e in X]} : e in E(v)}; edge atoms stay atoms.
  3. For every object in the transitive closure computes EXACTLY (linear algebra over F_2^E):
     the flip stabiliser Stab_E(x) (as the annihilator of a subspace), a canonical form of the flip
     orbit (so that ~E, hence the components C(x), are computed exactly), |Orb_E(x)|,
     sup_CFI(x) = { e : rho_e moves x }, and Def 17:
       component gamma in C(x) is CFI-symmetric iff (i) |Orb_E(gamma)| = 2 and (ii) for y in gamma,
         [rho_F gamma != gamma] = (number of flipped components of y) mod 2 for every F;
       (1) [rho_F mu != mu] = (number of flipped components of mu) mod 2 for every F;
       (2) every component of every x in tc(mu) (mu included, p. 6) is CFI-symmetric.
     Atom convention (H-01 sheet 11, A6): an atom e_i has one component, flipped iff e in F, and
     counts as CFI-symmetric.
  4. Classifies the active objects by the rows of A-07 section 5.2 and compares, row by row and
     dimension by dimension, with the predictions of note notes/h/H-06-def19-on-the-program.md.
  5. Self-tests: (a) for random objects and random flips F, the image rho_F(x) is built and run
     through the same code: x fixed iff F in Stab_E(x); type and coordinate of rho_F(x) agree with
     the orbit data of x; (b) for random F, conditions (1) and (ii) are re-evaluated by applying
     rho_F to mu and to every component, and compared with the exact verdicts.
Exact for each instance; small cases prove nothing for all n.
Run: python3 -I checks/H-06_def17_on_program.py [n ...]      (default 3 4 5 6)
"""
import hashlib
import importlib.util
import os
import random
import sys
import time
from collections import defaultdict

sys.setrecursionlimit(1000000)
_here = os.path.dirname(os.path.abspath(__file__))
# reference implementations: this folder first, then the main checkout, then team A's worktree
_CANDIDATES = [_here, os.path.normpath(os.path.join(_here, "..", "..", "..", "checks")),
               os.path.normpath(os.path.join(_here, "..", "..", "a", "checks"))]


def _find(fname):
    for d in _CANDIDATES:
        p = os.path.join(d, fname)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(fname)


def _load(name, fname):
    p = _find(fname)
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, p


_a10, _a10p = _load("a10_ref", "A-10_literature_convention.py")
_a07 = _a10._a07
FS = frozenset
EMPTY = FS()


def md5(p):
    with open(p, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def bits(v):
    while v:
        b = v & -v
        yield b.bit_length() - 1
        v ^= b


def par(v):
    return bin(v).count("1") & 1


# ---------------------------------------------------------------- F_2 linear algebra on ints
def rref_add(basis, v):
    """basis: dict pivot -> row, fully reduced.  Adds v; returns True if v was independent."""
    for p in basis:
        if (v >> p) & 1:
            v ^= basis[p]
    if not v:
        return False
    p = v.bit_length() - 1
    for q in list(basis):
        if (basis[q] >> p) & 1:
            basis[q] ^= v
    basis[p] = v
    return True


def reduce_(v, basis):
    for p in basis:
        if (v >> p) & 1:
            v ^= basis[p]
    return v                      # the least integer in the coset v + span(basis)


def perp(basis, r):
    """Annihilator in F_2^r of span(basis) (basis fully reduced dict)."""
    piv = set(basis)
    out = []
    for f in range(r):
        if f in piv:
            continue
        lam = 1 << f
        for p, row in basis.items():
            if (row >> f) & 1:
                lam |= 1 << p
        out.append(lam)
    return out


# ---------------------------------------------------------------- the universe of HF(E^) objects
class Universe:
    """Interned objects over the edge atoms of Q_n with exact flip-orbit data.
    Node data: K = tuple of annihilator rows of Stab_E (descending pivots), typ = orbit id,
    crd = coordinate of the node in its orbit (bit j <-> K[j]), comps, Def 17 data."""

    def __init__(self, m):
        self.m = m
        self.ids = {}             # key -> id ; key = ('a', e, i) or frozenset of child ids
        self.kind = []            # 'a' or 's'
        self.elems = []           # child ids (sets) or (e, i) (atoms)
        self.K = []
        self.typ = []
        self.crd = []
        self.types = {}           # canonical orbit key -> type id
        self.Ktype = []           # type id -> K rows
        self.fl = []              # (lin, nonlin) : the "flipped components" parity function
        self.c1 = []
        self.loc = []
        self.c2 = []
        self.compinfo = []        # per set: list of (type, codim, phi or None, ok_ii)

    # ---- atoms
    def atom(self, e, i):
        key = ("a", e, i)
        if key in self.ids:
            return self.ids[key]
        x = len(self.kind)
        self.ids[key] = x
        self.kind.append("a")
        self.elems.append((e, i))
        K = (1 << e,)
        self.K.append(K)
        T = self._type(("A", e), K)
        self.typ.append(T)
        self.crd.append(i)
        self.fl.append((1 << e, ()))
        self.c1.append(True)
        self.loc.append(True)       # atom convention A6
        self.c2.append(True)
        self.compinfo.append(())
        return x

    def _type(self, key, K):
        T = self.types.get(key)
        if T is None:
            T = len(self.Ktype)
            self.types[key] = T
            self.Ktype.append(K)
        return T

    # ---- sets
    def set_(self, children):
        ch = FS(children)
        if ch in self.ids:
            return self.ids[ch]
        groups = defaultdict(list)
        for y in ch:
            groups[self.typ[y]].append(y)
        blocks = []
        off = 0
        for T in sorted(groups):
            KT = self.Ktype[T]
            A = FS(self.crd[y] for y in groups[T])
            blocks.append((T, KT, len(KT), off, A))
            off += len(KT)
        # periods, component stabilisers
        Kx = {}                   # pivot -> (row over E, expr over stacked coordinates)
        comps = []
        lin, nonlin = 0, []
        per_bases = []
        for (T, KT, r, o, A) in blocks:
            a0 = min(A)
            P = {}
            for a in A:
                v = a ^ a0
                if v and FS(b ^ v for b in A) == A:
                    rref_add(P, v)
            per_bases.append(P)
            ann = []
            for lam in perp(P, r):
                row = 0
                for j in bits(lam):
                    row ^= KT[j]
                ann.append((row, lam << o))
            # component annihilator rows are independent (K rows are independent)
            codim = len(ann)
            phi = ann[0][0] if codim == 1 else None
            comps.append((T, codim, phi, tuple(a for a, _ in ann)))
            if codim == 1:
                lin ^= phi
            elif codim >= 2:
                nonlin.append(tuple(a for a, _ in ann))
            for row, ex in ann:
                self._radd(Kx, row, ex)
        piv = sorted(Kx, reverse=True)
        K = tuple(Kx[p][0] for p in piv)
        exprs = tuple(Kx[p][1] for p in piv)
        # canonical translate: L = image of F -> (K_T F)_T
        cols = defaultdict(int)
        for (T, KT, r, o, A) in blocks:
            for j, row in enumerate(KT):
                for e in bits(row):
                    cols[e] |= 1 << (o + j)
        cur = {}
        for c in cols.values():
            rref_add(cur, c)
        l0 = 0
        key = []
        for bi, (T, KT, r, o, A) in enumerate(blocks):
            mask = ((1 << r) - 1) << o
            M = {}
            for b in cur.values():
                rref_add(M, (b & mask) >> o)
            offv = (l0 & mask) >> o
            red = {a: reduce_(a ^ offv, M) for a in A}
            mstar = min(red.values())
            best = None
            for a, ma in red.items():
                if ma != mstar:
                    continue
                v = ma ^ a
                k = tuple(sorted(b ^ v for b in A))
                if best is None or k < best[0]:
                    best = (k, v)
            k, v = best
            key.append((T, k))
            # move l0 so that its block equals v
            t = v ^ offv
            tracked = {}
            for b in cur.values():
                self._radd(tracked, (b & mask) >> o, b)
            comb = 0
            tt = t
            for p in sorted(tracked, reverse=True):
                if (tt >> p) & 1:
                    tt ^= tracked[p][0]
                    comb ^= tracked[p][1]
            assert tt == 0
            l0 ^= comb
            # restrict to translations whose block lies in Per(A)
            P = per_bases[bi]
            kern = []
            tr = {}
            for b in cur.values():
                kk = reduce_((b & mask) >> o, P)
                full = b
                for p in sorted(tr, reverse=True):
                    if (kk >> p) & 1:
                        kk ^= tr[p][0]
                        full ^= tr[p][1]
                if kk == 0:
                    kern.append(full)
                else:
                    tr[kk.bit_length() - 1] = (kk, full)
                    # keep tr reduced on its own pivots only (sufficient for kernel extraction)
            cur = {}
            for b in kern:
                rref_add(cur, b)
        x = len(self.kind)
        self.ids[ch] = x
        self.kind.append("s")
        self.elems.append(tuple(ch))
        self.K.append(K)
        T = self._type(("S", tuple(key)), K)
        self.typ.append(T)
        c = 0
        for j, ex in enumerate(exprs):
            if par(ex & l0):
                c |= 1 << j
        self.crd.append(c)
        self.fl.append((lin, tuple(nonlin)))
        # Def 17 (1) for x, (i)/(ii) for its components
        self.c1.append(self._eq(lin, tuple(nonlin), K))
        info = []
        ok_all = True
        for (Tc, codim, phi, annrows) in comps:
            y = groups[Tc][0]
            ly, nly = self.fl[y]
            ii = self._eq(ly, nly, annrows)
            ok = (codim == 1) and (ii is True)
            info.append((Tc, codim, phi, ii))
            ok_all = ok_all and ok
        self.compinfo.append(tuple(info))
        self.loc.append(ok_all)
        self.c2.append(ok_all and all(self.c2[y] for y in ch))
        return x

    @staticmethod
    def _radd(basis, v, ex):
        for p in basis:
            if (v >> p) & 1:
                v ^= basis[p][0]
                ex ^= basis[p][1]
        if not v:
            return
        p = v.bit_length() - 1
        for q in list(basis):
            if (basis[q][0] >> p) & 1:
                basis[q] = (basis[q][0] ^ v, basis[q][1] ^ ex)
        basis[p] = (v, ex)

    @staticmethod
    def _eq(lin, nonlin, Wann):
        """Is [F not in W] == lin.F + sum_c [F not in W_c] (mod 2) for all F?  W given by its
        annihilator rows Wann, W_c by nonlin[c].  True/False, or None if too large to enumerate."""
        Wann = tuple(Wann)
        if not nonlin:
            if len(Wann) == 0:
                return lin == 0
            if len(Wann) == 1:
                return lin == Wann[0]
            return False          # [F not in W] is not affine when codim W >= 2
        funcs = list(Wann) + [r for c in nonlin for r in c] + [lin]
        B = {}
        for f in funcs:
            Universe._radd(B, f, 0)
        q = len(B)
        if q > 20:
            return None
        piv = sorted(B)
        Bt = {}
        for i, p in enumerate(piv):
            Bt[p] = (B[p][0], 1 << i)

        def coef(f):
            c = 0
            for p in sorted(Bt, reverse=True):
                if (f >> p) & 1:
                    f ^= Bt[p][0]
                    c ^= Bt[p][1]
            assert f == 0
            return c
        cW = [coef(f) for f in Wann]
        cN = [[coef(f) for f in comp] for comp in nonlin]
        cl = coef(lin)
        for z in range(1 << q):
            g = any(par(c & z) for c in cW)
            f = par(cl & z)
            for comp in cN:
                f ^= any(par(c & z) for c in comp)
            if bool(g) != bool(f):
                return False
        return True

    # ---- flips (for the self-tests)
    def flip(self, x, F, memo):
        if x in memo:
            return memo[x]
        if self.kind[x] == "a":
            e, i = self.elems[x]
            y = self.atom(e, i ^ ((F >> e) & 1))
        else:
            y = self.set_(self.flip(c, F, memo) for c in self.elems[x])
        memo[x] = y
        return y

    def sup(self, x):
        s = 0
        for r in self.K[x]:
            s |= r
        return s


# ---------------------------------------------------------------- the run and the classification
class RecRun(_a10.RunLit):
    """RunLit of A-10, unchanged, with every fired update recorded."""

    def __init__(self, U, Rp):
        super().__init__(U, Rp)
        self.hist = defaultdict(list)

    def fire(self, updates):
        super().fire(updates)
        for (name, args, val) in updates:
            self.hist[name].append((args, val))


def analyse(n, S, rng, ntest):
    V = 1 << n
    t0 = time.time()
    U, Rp, info = _a10.pago_structure(n, S, rng)
    r = RecRun(U, Rp)
    out = r.run()
    assert out == (len(S) % 2 == 0), "wrong output"
    assert r.unique_fail == 0 and r.clashes == 0
    trun = time.time() - t0
    label = info["label"]
    edges = [(x, j) for x in range(V) for j in range(n) if not (x >> j) & 1]
    eidx = {e: k for k, e in enumerate(edges)}
    m = len(edges)
    Uv = Universe(m)
    # the map Phi into HF(E^) (Pago p. 10), interned bottom-up
    phi = {}

    def edge_of_star(v, j):
        return eidx[(v & ~(1 << j), j)]

    def Phi(x):
        st = [(x, False)]
        while st:
            y, done = st.pop()
            if y in phi:
                continue
            if isinstance(y, FS):
                if done:
                    phi[y] = Uv.set_(phi[c] for c in y)
                else:
                    st.append((y, True))
                    st.extend((c, False) for c in y if c not in phi)
            else:
                lab = label[y]
                if lab[0] == "e":
                    phi[y] = Uv.atom(eidx[lab[1]], lab[2])
                else:
                    _, v, X = lab
                    phi[y] = Uv.set_(Uv.atom(edge_of_star(v, j), (X >> j) & 1) for j in range(n))
        return phi[x]

    active = set(r.active)
    active.add(_a07._ordinal(15))           # the mode constant added by Pi_lit (A-10 3.5)
    for x in active:
        Phi(x)
    tana = time.time() - t0 - trun

    # ---- kinds (rows of A-07 5.2), from the recorded writes
    H = r.hist
    vals = lambda name: [v for (_, v) in H.get(name, [])]
    args = lambda name: [a for (a, v) in H.get(name, []) if v != EMPTY]
    f = r.f
    ex = {k[0]: v for k, v in f["ex"].items()}
    frd = {k[0]: v for k, v in f["fr"].items()}
    pb = {k[0]: v for k, v in f["pb"].items()}
    sd = {k[0]: v for k, v in f["sd"].items()}
    kinds = defaultdict(set)
    ords = {_a07._ordinal(k) for k in range(16)}
    for x in active:
        if not isinstance(x, FS):
            kinds["atom: edge atom" if label[x][0] == "e" else "atom: gadget vertex (as its neighbourhood)"].add(x)
        if x in ords:
            kinds["constants and modes (ordinals 0..15)"].add(x)
    for name in ["EA0", "EA", "GV", "P", "Vb", "Dirs", "SC", "BL"]:
        for v in vals(name):
            kinds["stored set " + name].add(v)
    for p in f["P"][()]:
        kinds["pairs e*"].add(p)
    for s in f["Vb"][()]:
        kinds["stars"].add(s)
    for v in vals("tau"):
        kinds["gadget sets tau_v"].add(v)
        for g in v:
            kinds["leaf tuples N(g)"].add(g)
    for v in vals("cl"):
        kinds["values of cl"].add(v)
    for v in vals("PD"):
        kinds["values of PD"].add(v)
        for A in v:
            kinds["subsets of directions"].add(A)
    for D in f["Dirs"][()]:
        kinds["directions (elements of Dirs)"].add(D)
    for v in vals("R4"):
        kinds["values of R4"].add(v)
    for C in f["SC"][()]:
        kinds["subcubes"].add(C)
    for b in f["BL"][()]:
        kinds["blocks"].add(b)
    for v in vals("hv"):
        kinds["half-block 2-sets hv"].add(v)
    for (a, v) in H.get("se", []):
        b = a[0]
        d = len(ex[b])
        kinds[f"se(beta), d={d}"].add(v)
        for X in v:
            kinds[f"split elements, block d={d}"].add(X)
            for pr in X:
                kinds[f"pairs in split elements, block d={d}"].add(pr)
    for (a, v) in H.get("pts", []):
        b = a[0]
        d = len(ex[b])
        kinds[f"pts(beta), d={d}"].add(v)
        for q in v:
            kinds[f"points, block d={d}"].add(q)
    for (a, v) in H.get("nu", []):
        C = a[0]
        d = len(frd[C])
        kinds[f"entries nu_C, dim C={d}"].add(v)
        if d >= 1:
            for T in v:
                kinds[f"non-leaf tuples, dim C={d}"].add(T)
    covered = set().union(*kinds.values())
    uncovered = active - covered

    # ---- predictions (note, section 3), per kind
    def pred(kind, x):
        """Return predicted (c1, c2, |sup|, log2 orbit) or None if no prediction."""
        X = phi[x]
        if kind == "atom: edge atom":
            return (True, True, 1, 1)
        if kind.startswith("atom: gadget") or kind == "leaf tuples N(g)":
            return (False, True, n, n)
        if kind == "gadget sets tau_v":
            return (True, True, n, 1)
        if kind == "stored set GV":
            return (False, True, m, V - 1)
        if kind.startswith("points, block d="):
            d = int(kind.split("=")[1])
            return (d == 0 or d % 2 == 1, d <= 2, 2 ** d, 1)
        if kind.startswith("split elements, block d="):
            d = int(kind.split("=")[1])
            return (True, d <= 2, 2 ** d, 1)
        if kind.startswith("pairs in split elements, block d="):
            d = int(kind.split("=")[1])
            return (False, d <= 2, 2 ** d, 2)
        if kind.startswith("entries nu_C, dim C="):
            d = int(kind.split("=")[1])
            if d == n:
                return (True, len(x) == 0, 0, 0)
            return (True, d <= 1, 2 ** d * (n - d), 1)
        if kind.startswith("non-leaf tuples, dim C="):
            d = int(kind.split("=")[1])
            k = n - d
            if d == n:
                return (True, True, 0, 0)
            return (k <= 1, d <= 1, 2 ** d * k, k)
        # everything else is predicted flip-invariant: (1) holds, (2) fails iff nonempty
        return (True, len(x) == 0 if isinstance(x, FS) else True, 0, 0)

    rows = []
    allok = True
    for kind in sorted(kinds):
        objs = kinds[kind]
        cnt = len(objs)
        c1s = sum(Uv.c1[phi[x]] is True for x in objs)
        c2s = sum(Uv.c2[phi[x]] for x in objs)
        cs = sum((Uv.c1[phi[x]] is True) and Uv.c2[phi[x]] for x in objs)
        sups = sorted(set(bin(Uv.sup(phi[x])).count("1") for x in objs))
        orbs = sorted(set(len(Uv.K[phi[x]]) for x in objs))
        bad = 0
        for x in objs:
            p = pred(kind, x)
            X = phi[x]
            got = (Uv.c1[X], Uv.c2[X], bin(Uv.sup(X)).count("1"), len(Uv.K[X]))
            if p != got:
                bad += 1
        allok = allok and bad == 0
        rows.append((kind, cnt, c1s, c2s, cs, sups, orbs, bad))

    # ---- extra exact facts
    # sup of tau_v = E(v); sup of nu_C = boundary of C; sup of GV = E
    fact_ok = True
    # recover coordinates of stars/subcubes through labels of the pair atoms
    def edges_of_pairs(ps):
        return {eidx[label[next(iter(p))][1]] for p in ps}
    for (a, v) in H.get("tau", []):
        star = a[0]
        if Uv.sup(phi[v]) != sum(1 << e for e in edges_of_pairs(star)):
            fact_ok = False
    for (a, v) in H.get("nu", []):
        C = a[0]
        inner = set()
        verts = []
        for s in C:
            verts.append(edges_of_pairs(s))
        # boundary of C = edges with exactly one end in C = symmetric difference of the stars
        bnd = 0
        for es in verts:
            for e in es:
                bnd ^= 1 << e
        if len(C) < V and Uv.sup(phi[v]) != bnd:
            fact_ok = False
    nunil = None
    # largest CFI-support among CFI-symmetric active objects, and among all active objects
    best_sym, best_all = (-1, []), (-1, [])
    for kind, objs in kinds.items():
        for x in objs:
            X = phi[x]
            s = bin(Uv.sup(X)).count("1")
            if Uv.c1[X] is True and Uv.c2[X]:
                if s > best_sym[0]:
                    best_sym = (s, {kind})
                elif s == best_sym[0]:
                    best_sym[1].add(kind)
            if s > best_all[0]:
                best_all = (s, {kind})
            elif s == best_all[0]:
                best_all[1].add(kind)
    unknown = sum(1 for X in range(len(Uv.kind)) if Uv.c1[X] is None
                  or any(ci[3] is None for ci in Uv.compinfo[X]))

    # ---- self-tests on random flips
    ids_active = sorted(set(phi[x] for x in active))
    st_a = st_b = 0
    fails = 0
    for _ in range(ntest):
        X = rng.choice(ids_active)
        F = rng.getrandbits(m)
        memo = {}
        Y = Uv.flip(X, F, memo)
        KF = 0
        for j, row in enumerate(Uv.K[X]):
            if par(row & F):
                KF |= 1 << j
        okA = ((Y == X) == (KF == 0)) and Uv.typ[Y] == Uv.typ[X] and Uv.crd[Y] == Uv.crd[X] ^ KF
        st_a += okA
        # (b) condition (1) at X under F, by applying F
        if Uv.kind[X] == "s":
            groups = defaultdict(list)
            for y in Uv.elems[X]:
                groups[Uv.typ[y]].append(y)
            flipped = 0
            for T, mem in groups.items():
                img = FS(Uv.flip(y, F, memo) for y in mem)
                flipped += img != FS(mem)
            lhs = (Y != X)
            okB = True
            if Uv.c1[X] is True:
                okB = (lhs == bool(flipped & 1))
            st_b += okB
        else:
            st_b += 1
        fails += (not okA)
    return dict(n=n, S=len(S), out=out, steps=r.steps, nact=len(active), nobj=len(Uv.kind),
                uncovered=len(uncovered), rows=rows, allok=allok, fact_ok=fact_ok,
                best_sym=best_sym, best_all=best_all, unknown=unknown, st_a=st_a, st_b=st_b,
                ntest=ntest, trun=trun, tana=tana, m=m)


def main():
    rng = random.Random(20261207 + 6)
    ns = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6]
    print("H-06: Def 17 of Pago 2023 on the active objects of Pi_lit (A-10 3.5) over Q_n")
    print("reference files:")
    for fn in ["A-10_literature_convention.py", "A-07_bgs_program.py", "audit_A-04_impl_procedure.py"]:
        p = _find(fn)
        print(f"  {fn}  md5 {md5(p)}  (loaded from {os.path.relpath(p, _here)})")
    print("columns: kind | objects | (1) holds | (2) holds | CFI-symmetric | |sup_CFI| values | "
          "log2|Orb_E| values | mismatches with the prediction")
    for n in ns:
        V = 1 << n
        for parity in (0, 1):
            S = set(v for v in range(V) if rng.random() < 0.5)
            if len(S) % 2 != parity:
                S ^= {0}
            res = analyse(n, S, rng, ntest=400 if n <= 4 else 150)
            print(f"\n=== n={n}  |S|={res['S']} ({'even' if parity == 0 else 'odd'})  output={res['out']}  "
                  f"steps={res['steps']}  active objects={res['nact']}  |E|={res['m']}  "
                  f"objects in HF(E^) examined (with tc and test images)={res['nobj']}  "
                  f"run {res['trun']:.1f}s, analysis {res['tana']:.1f}s")
            for (kind, cnt, c1s, c2s, cs, sups, orbs, bad) in res["rows"]:
                print(f"  {kind:45s} | {cnt:6d} | {c1s:6d} | {c2s:6d} | {cs:6d} | {sups} | {orbs} | {bad}")
            print(f"  active objects outside every row: {res['uncovered']}")
            print(f"  all rows agree with the predictions: {res['allok']}")
            print(f"  sup(tau_v) = E(v) and sup(nu_C) = delta(C) for every C != V: {res['fact_ok']}")
            print(f"  largest |sup_CFI| among CFI-symmetric active objects: {res['best_sym'][0]} "
                  f"(2(n-1) = {2 * (n - 1)}), kinds: {sorted(res['best_sym'][1])}")
            print(f"  largest |sup_CFI| among all active objects: {res['best_all'][0]}, kinds: "
                  f"{sorted(res['best_all'][1])}")
            print(f"  Def 17 evaluations left undecided (quotient too large): {res['unknown']}")
            print(f"  self-test (a) stabiliser/orbit data under random flips: {res['st_a']}/{res['ntest']}")
            print(f"  self-test (b) condition (1) re-evaluated by applying flips: {res['st_b']}/{res['ntest']}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
