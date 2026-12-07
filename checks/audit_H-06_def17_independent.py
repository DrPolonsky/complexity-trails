"""audit_H-06: an independent implementation of Definition 17 of Pago 2023 (arXiv 2302.05426v1,
pp. XX:14-15), written from the text of the source, run on every set that the program Pi_lit of
A-10 section 3.5 activates over Q_n, in Pago's convention.  Written by the auditor of H-06.  It does
not import or copy the builder's script checks/H-06_def17_on_program.py.

Source text used (TeX of arXiv v1, read in full for the passages):
  - flips rho_F, F subset of E, act on HF(E^): e_i -> e_{i + [e in F]} (Section 3.1);
  - Orb_E, Stab_E (Section 3.2); a gadget atom v^X is replaced by its neighbourhood (p. XX:10);
  - x ~_E x' iff x' = rho_F(x) for some F; C(x) = { [z] cap x : z in x } (Section 4);
  - Def 17: a component gamma of x in tc(mu) is CFI-symmetric iff |Orb_E(gamma)| = 2 and for every
    F: rho_F(gamma) = gamma iff for each/any y in gamma the number of components of y moved by
    rho_F is even.  mu is CFI-symmetric iff (1) for every F: rho_F(mu) = mu iff the number of
    components of mu moved by rho_F is even; (2) every component of every x in tc(mu) is
    CFI-symmetric.  tc(mu) is the least transitive set with mu in tc(mu) (p. XX:6).
  - Atoms: the definition gives an atom no components.  Two readings are computed:
      conv : the atom convention of H-01 A6 (an atom has one component, moved iff e in F);
      lit  : literal (an atom has no components; a set {e_i} as a component then fails (ii), and
             an atom as mu fails (1)).

Two independent methods.
  LA (all objects, n = 3..6): exact linear algebra over F_2^E.  Stab_E(x) is kept as the RREF of its
     annihilator; a canonical form of the flip orbit of x and an equivariant coordinate are computed
     by lexicographic minimisation over translations; components are classes of equal canonical
     key; the "for every F" identities are decided exactly (linear part plus enumeration of the
     quotient by the nonlinear indicators).
  BF (n = 3 all objects; n = 4 all objects whose edge support has <= 12 edges): no linear algebra.
     Flips are applied to the objects explicitly, for every F inside the edge support of the
     object (flips outside it fix the object and all of its tc).  Orbits, components, stabilisers
     and Def 17 are evaluated by enumeration.
Self-tests of LA: for random objects and random flips F, rho_F(x) is built and run through LA; x is
fixed iff F is in Stab_E(x); the canonical key and the coordinate move as they must.

Inputs: the A-10 generator pago_structure (Pago's graph G^S, with the e_0 e_1 edges) and the A-10
state machine RunLit (A-07's program with step M0), both unchanged, loaded from the main
checkout's checks/.  Every fired update is recorded by wrapping 'fire' in a subclass; the active
objects are those RunLit marks (BGS 5.1), plus the shifted mode constant 15 of Pi_lit (A-10 3.5).

Run: python3 -I checks/audit_H-06_def17_independent.py [n ...]     (default 3 4 5 6)
Small cases prove nothing for all n.
"""
import hashlib
import importlib.util
import os
import random
import sys
import time
from collections import defaultdict

sys.setrecursionlimit(1000000)
HERE = os.path.dirname(os.path.abspath(__file__))


def find_ref(fname):
    for d in (HERE, os.path.join(HERE, "..", "..", "..", "checks")):
        p = os.path.normpath(os.path.join(d, fname))
        if os.path.exists(p):
            return p
    raise FileNotFoundError(fname)


def load(name, fname):
    p = find_ref(fname)
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, p


def md5(p):
    with open(p, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


A10, A10_PATH = load("a10_ref", "A-10_literature_convention.py")
A07 = A10._a07
FS = frozenset
EMPTY = FS()


def par(x):
    return x.bit_count() & 1


def bits(x):
    while x:
        lb = x & -x
        yield lb.bit_length() - 1
        x ^= lb


# ------------------------------------------------------------------ F_2 linear algebra on ints
def rref_add(B, v):
    """B: dict pivot -> row, fully reduced, pivot = highest bit of its row. Adds v."""
    for p, r in B.items():
        if (v >> p) & 1:
            v ^= r
    if v == 0:
        return False
    p = v.bit_length() - 1
    for q in list(B):
        if (B[q] >> p) & 1:
            B[q] ^= v
    B[p] = v
    return True


def reduce_(B, v):
    for p, r in B.items():
        if (v >> p) & 1:
            v ^= r
    return v


def annihilator(B, coords):
    """Basis of { b supported on coords : <b, r> = 0 for r in B }, B fully reduced, rows on coords."""
    out = []
    for f in bits(coords):
        if f in B:
            continue
        b = 1 << f
        for q, r in B.items():
            if (r >> f) & 1:
                b |= 1 << q
        out.append(b)
    return out


def proj(A, F):
    """A: dict pivot -> functional.  Returns the vector of <A[p], F> placed at the pivots p."""
    v = 0
    for p, a in A.items():
        if par(a & F):
            v |= 1 << p
    return v


def image_of_kernel(A, C):
    """W = { proj(A, F) : F in ker C }, as an RREF dict (subspace of span of the pivots of A)."""
    ech = {}                      # pivot -> (vec, tag); echelon, pivot = highest bit
    wperp = {}
    for p, a in A.items():
        v, t = reduce_(C, a), 1 << p
        for q in sorted(ech, reverse=True):
            if (v >> q) & 1:
                v ^= ech[q][0]
                t ^= ech[q][1]
        if v == 0:
            rref_add(wperp, t)
        else:
            ech[v.bit_length() - 1] = (v, t)
    coords = 0
    for p in A:
        coords |= 1 << p
    W = {}
    for b in annihilator(wperp, coords):
        rref_add(W, b)
    return W


def solve(C, A, w):
    """Some F with <c, F> = 0 for rows c of C and <A[p], F> = w_p for p in A."""
    rows = [(c, 0) for c in C.values()] + [(a, (w >> p) & 1) for p, a in A.items()]
    ech = {}
    for v, r in rows:
        for q in sorted(ech, reverse=True):
            if (v >> q) & 1:
                v ^= ech[q][0]
                r ^= ech[q][1]
        if v == 0:
            assert r == 0, "inconsistent lift"
            continue
        ech[v.bit_length() - 1] = (v, r)
    F = 0
    for q in sorted(ech):
        v, r = ech[q]
        if r ^ par((v ^ (1 << q)) & F):
            F |= 1 << q
    return F


UNDECIDED = [0]


def identity_holds(indicators):
    """indicators: list of row lists R (the annihilator of a subspace S_R); the indicator of R is
    [F not in S_R].  Decides whether the sum mod 2 of all indicators vanishes for every F."""
    lin, nonlin = 0, []
    for R in indicators:
        if len(R) == 1:
            lin ^= R[0]
        elif len(R) >= 2:
            nonlin.append(R)
    if not nonlin:
        return lin == 0
    U = {}
    for R in nonlin:
        for r in R:
            rref_add(U, r)
    if reduce_(U, lin) != 0:
        return False             # some F in every nonlinear stabiliser has lin(F) = 1
    if len(nonlin) == 1:
        return False             # [z != 0] + lambda(z) on F_2^c, c >= 2, is never identically 0
    piv = sorted(U)
    if len(piv) > 22:
        UNDECIDED[0] += 1
        return None

    def coef(v):
        c = 0
        for k, p in enumerate(piv):
            if (v >> p) & 1:
                c |= 1 << k
        return c
    linc = coef(lin)
    nl = [[coef(r) for r in R] for R in nonlin]
    for z in range(1 << len(piv)):
        val = par(linc & z)
        for R in nl:
            if any(par(c & z) for c in R):
                val ^= 1
        if val:
            return False
    return True


# ------------------------------------------------------------------ objects of HF(E^)
class Store:
    def __init__(self, nE):
        self.nE = nE
        self.idx = {}
        self.isatom, self.e, self.i, self.ch, self.supp = [], [], [], [], []
        # LA data
        self.ann, self.ckey, self.pos, self.comps = [], [], [], []
        self.ckeys = {}

    def _new(self, key, isatom, e, i, ch, supp):
        k = len(self.isatom)
        self.idx[key] = k
        self.isatom.append(isatom)
        self.e.append(e)
        self.i.append(i)
        self.ch.append(ch)
        self.supp.append(supp)
        self.ann.append(None)
        self.ckey.append(None)
        self.pos.append(None)
        self.comps.append(None)
        return k

    def atom(self, e, i):
        key = ("A", e, i)
        k = self.idx.get(key)
        if k is None:
            k = self._new(key, True, e, i, (), 1 << e)
        return k

    def set_(self, children):
        cs = tuple(sorted(set(children)))
        key = ("S", cs)
        k = self.idx.get(key)
        if k is None:
            s = 0
            for c in cs:
                s |= self.supp[c]
            k = self._new(key, False, None, None, cs, s)
        return k

    def intern_ckey(self, key):
        k = self.ckeys.get(key)
        if k is None:
            k = len(self.ckeys)
            self.ckeys[key] = k
        return k

    # ---------------- LA
    def la(self, x):
        stack = [x]
        while stack:
            y = stack[-1]
            if self.ann[y] is not None:
                stack.pop()
                continue
            if self.isatom[y]:
                e = self.e[y]
                self.ann[y] = {e: 1 << e}
                self.pos[y] = self.i[y] << e
                self.ckey[y] = self.intern_ckey(("A", e))
                self.comps[y] = None
                stack.pop()
                continue
            todo = [c for c in self.ch[y] if self.ann[c] is None]
            if todo:
                stack.extend(todo)
                continue
            self._la_set(y)
            stack.pop()

    def _la_set(self, x):
        classes = defaultdict(list)
        for c in self.ch[x]:
            classes[self.ckey[c]].append(c)
        comps, total, C, F = [], {}, {}, 0
        config = []
        for O in sorted(classes):
            mem = classes[O]
            A = self.ann[mem[0]]
            for m in mem[1:]:
                assert self.ann[m] == A, "members of one orbit with different stabilisers"
            coords = 0
            for p in A:
                coords |= 1 << p
            P = set(self.pos[m] for m in mem)
            assert len(P) == len(mem), "two members with one coordinate"
            p0 = next(iter(P))
            per = {}
            for p in P:
                d = p ^ p0
                if all((q ^ d) in P for q in P):
                    rref_add(per, d)
            annG = {}
            for b in annihilator(per, coords):
                f = 0
                for p in bits(b):
                    f ^= A[p]
                rref_add(annG, f)
            comps.append((annG, tuple(mem)))
            for r in annG.values():
                rref_add(total, r)
            # canonical translation, class by class
            shift = proj(A, F)
            Pp = [q ^ shift for q in P]
            W = image_of_kernel(A, C)
            reds = [reduce_(W, q) for q in Pp]
            mstar = min(reds)
            best, bw = None, None
            for q, rq in zip(Pp, reds):
                if rq == mstar:
                    w = q ^ mstar
                    cand = tuple(sorted(z ^ w for z in Pp))
                    if best is None or cand < best:
                        best, bw = cand, w
            Fk = solve(C, A, bw)
            assert proj(A, Fk) == bw
            for c in C.values():
                assert par(c & Fk) == 0
            F ^= Fk
            config.append((O, best))
            for r in annG.values():
                rref_add(C, r)
        self.ann[x] = total
        self.ckey[x] = self.intern_ckey(("S", tuple(config)))
        self.pos[x] = proj(total, F)
        self.comps[x] = comps

    def flip(self, x, F, memo):
        F &= self.supp[x]
        if F == 0:
            return x
        key = (x, F)
        r = memo.get(key)
        if r is not None:
            return r
        if self.isatom[x]:
            r = self.atom(self.e[x], self.i[x] ^ ((F >> self.e[x]) & 1))
        else:
            r = self.set_(self.flip(c, F, memo) for c in self.ch[x])
        memo[key] = r
        return r


# ------------------------------------------------------------------ Def 17 from LA data
class Def17LA:
    def __init__(self, st, conv):
        self.st, self.conv = st, conv
        self.c1, self.cs, self.c2 = {}, {}, {}

    def moved_count_inds(self, y):
        st = self.st
        if st.isatom[y]:
            return [[1 << st.e[y]]] if self.conv else []
        return [list(a.values()) for a, _ in st.comps[y]]

    def comp_sym(self, annG, mem):
        if len(annG) != 1:
            return False
        target = list(annG.values())
        res = [identity_holds([target] + self.moved_count_inds(y)) for y in mem[:2]]
        assert len(set(res)) == 1, "Lemma 18 violated?"
        return res[0]

    def cond1(self, mu):
        r = self.c1.get(mu)
        if r is None:
            st = self.st
            if st.isatom[mu]:
                r = self.conv
            else:
                r = identity_holds([list(st.ann[mu].values())] +
                                   [list(a.values()) for a, _ in st.comps[mu]])
            self.c1[mu] = r
        return r

    def compsym_all(self, x):
        r = self.cs.get(x)
        if r is None:
            st = self.st
            r = True if st.isatom[x] else all(self.comp_sym(a, m) for a, m in st.comps[x])
            self.cs[x] = r
        return r

    def cond2(self, mu):
        r = self.c2.get(mu)
        if r is not None:
            return r
        st = self.st
        # iterative post-order
        stack = [mu]
        while stack:
            y = stack[-1]
            if y in self.c2:
                stack.pop()
                continue
            todo = [c for c in st.ch[y] if c not in self.c2]
            if todo:
                stack.extend(todo)
                continue
            self.c2[y] = self.compsym_all(y) and all(self.c2[c] for c in st.ch[y])
            stack.pop()
        return self.c2[mu]


def sup_size(st, x):
    s = 0
    for r in st.ann[x].values():
        s |= r
    return s.bit_count()


# ------------------------------------------------------------------ brute force (no LA)
class BF:
    def __init__(self, st, conv, lim):
        self.st, self.conv, self.lim = st, conv, lim
        self.memo = {}
        self.orb = {}
        self.cmp = {}
        self.res = {}       # x -> (cond1, compsym_all, |sup|, |orb|)
        self.c2 = {}

    def subsets(self, mask):
        F = 0
        while True:
            yield F
            F = (F - mask) & mask
            if F == 0:
                return

    def fl(self, x, F):
        return self.st.flip(x, F, self.memo)

    def orbit(self, y):
        o = self.orb.get(y)
        if o is None:
            o = FS(self.fl(y, F) for F in self.subsets(self.st.supp[y]))
            self.orb[y] = o
        return o

    def comps(self, x):
        c = self.cmp.get(x)
        if c is None:
            left = list(self.st.ch[x])
            c = []
            while left:
                y = left[0]
                o = self.orbit(y)
                cls = tuple(z for z in left if z in o)
                c.append(cls)
                left = [z for z in left if z not in o]
            self.cmp[x] = c
        return c

    def moved_set(self, gamma, F):
        return FS(self.fl(y, F) for y in gamma) != FS(gamma)

    def moved_count(self, y, F):
        st = self.st
        if st.isatom[y]:
            return ((F >> st.e[y]) & 1) if self.conv else 0
        return sum(1 for g in self.comps(y) if self.moved_set(g, F))

    def eval(self, x):
        """(cond1(x), every component of x CFI-symmetric, |sup_CFI(x)|, |Orb_E(x)|) or None."""
        if x in self.res:
            return self.res[x]
        st = self.st
        if st.supp[x].bit_count() > self.lim:
            self.res[x] = None
            return None
        S = st.supp[x]
        sup = sum(1 for e in bits(S) if self.fl(x, 1 << e) != x)
        norb = len(FS(self.fl(x, F) for F in self.subsets(S)))
        if st.isatom[x]:
            r = (self.conv, True, sup, norb)
            self.res[x] = r
            return r
        comps = self.comps(x)
        c1 = True
        for F in self.subsets(S):
            mv = self.fl(x, F) != x
            cnt = sum(1 for g in comps if self.moved_set(g, F))
            if mv != (cnt % 2 == 1):
                c1 = False
                break
        allsym = True
        for g in comps:
            imgs = FS(FS(self.fl(y, F) for y in g) for F in self.subsets(S))
            if len(imgs) != 2:
                allsym = False
                break
            ok = []
            for y in g[:2]:
                good = True
                for F in self.subsets(S):
                    if self.moved_set(g, F) != (self.moved_count(y, F) % 2 == 1):
                        good = False
                        break
                ok.append(good)
            assert len(set(ok)) == 1, "Lemma 18 violated (BF)?"
            if not ok[0]:
                allsym = False
                break
        r = (c1, allsym, sup, norb)
        self.res[x] = r
        return r

    def cond2(self, mu):
        if mu in self.c2:
            return self.c2[mu]
        st = self.st
        r = self.eval(mu)
        if r is None:
            self.c2[mu] = None
            return None
        out = r[1]
        for c in st.ch[mu]:
            v = self.cond2(c)
            if v is None:
                out = None if out is not False else False
            elif v is False:
                out = False
        self.c2[mu] = out
        return out


# ------------------------------------------------------------------ the run and the objects
class RecRunLit(A10.RunLit):
    def __init__(self, U, Rp):
        super().__init__(U, Rp)
        self.log = []

    def fire(self, updates):
        before = self.clashes
        super().fire(updates)
        if self.clashes == before:
            self.log.extend(updates)


def ordinal(k):
    x = EMPTY
    for _ in range(k):
        x = x | FS([x])
    return x


def classify(run, info, mode15):
    """Kinds by role, named as the rows of A-07 5.2 (the builder's row names, for comparison)."""
    kinds = defaultdict(set)
    label = info["label"]
    fr, ex = {}, {}
    for (name, args, val) in run.log:
        if name == "fr":
            fr[args[0]] = val
        if name == "ex":
            ex[args[0]] = val

    def K(o, k):
        kinds[o].add(k)
    for a in run.U:
        K(a, "atom: edge atom" if label[a][0] == "e" else "atom: gadget vertex (as its neighbourhood)")
    ords = [ordinal(k) for k in range(16)]
    for o in ords:
        if o in run.active or o == mode15:
            K(o, "constants and modes (ordinals 0..15)")
    for (name, args, val) in run.log:
        if val == EMPTY:
            # the empty set is active anyway (constant 0); label it nu_V when it is that value
            if name == "nu" and args[0] in fr:
                K(val, "entries nu_C, dim C=%d" % len(fr[args[0]]))
            continue
        if name in ("EA0", "EA", "P", "GV", "Vb", "Dirs", "SC", "BL"):
            K(val, "stored set " + name)
            sub = {"P": "pairs e*", "Vb": "stars", "Dirs": "directions (elements of Dirs)",
                   "SC": "subcubes", "BL": "blocks"}.get(name)
            for z in val:
                if sub:
                    K(z, sub)
        elif name == "PD":
            K(val, "values of PD")
            for z in val:
                K(z, "subsets of directions")
        elif name == "pr":
            K(val, "pairs e*")
        elif name == "st":
            K(val, "stars")
        elif name == "tau":
            K(val, "gadget sets tau_v")
            K(args[0], "stars")
            for z in val:
                K(z, "leaf tuples N(g)")
        elif name == "cl":
            K(val, "values of cl")
            K(args[0], "pairs e*")
        elif name == "R4":
            K(val, "values of R4")
            K(args[0], "stars")
            K(args[1], "subsets of directions")
        elif name in ("fr", "ex"):
            K(val, "subsets of directions")
            K(args[0], "subcubes" if name == "fr" else "blocks")
        elif name == "dr":
            K(val, "directions (elements of Dirs)")
            K(args[0], "blocks")
        elif name == "hv":
            K(val, "half-block 2-sets hv")
            K(args[0], "blocks")
            K(args[1], "directions (elements of Dirs)")
            for z in val:
                K(z, "blocks")
        elif name == "se":
            d = len(ex[args[0]])
            K(val, "se(beta), d=%d" % d)
            for X in val:
                K(X, "split elements, block d=%d" % d)
                for pr_ in X:
                    K(pr_, "pairs in split elements, block d=%d" % d)
        elif name == "sd":
            K(val, "directions (elements of Dirs)")
        elif name == "pts":
            d = len(ex[args[0]])
            K(val, "pts(beta), d=%d" % d)
            for q in val:
                K(q, "points, block d=%d" % d)
            if d == 0:
                K(val, "pairs e*")
        elif name == "pb":
            K(val, "blocks")
        elif name == "nu":
            d = len(fr[args[0]])
            K(val, "entries nu_C, dim C=%d" % d)
            K(args[0], "subcubes")
            for T in val:
                K(T, "leaf tuples N(g)" if d == 0 else "non-leaf tuples, dim C=%d" % d)
        elif name in ("done", "Output", "Halt", "mode"):
            pass
    return kinds


def build(n, S, rng):
    U, Rp, info = A10.pago_structure(n, S, rng)
    run = RecRunLit(U, Rp)
    out = run.run()
    label = info["label"]
    edges = sorted(set(l[1] for l in label.values() if l[0] == "e"))
    eidx = {e: k for k, e in enumerate(edges)}
    st = Store(len(edges))
    nb = defaultdict(set)
    for r in Rp:
        a, b = tuple(r)
        nb[a].add(b)
        nb[b].add(a)
    memo = {}

    def conv(o):
        r = memo.get(o)
        if r is not None:
            return r
        if isinstance(o, FS):
            r = st.set_(conv(z) for z in o)
        else:
            l = label[o]
            if l[0] == "e":
                r = st.atom(eidx[l[1]], l[2])
            else:                                   # Pago p. 10: v^X -> its neighbourhood
                nbh = nb[o]
                assert all(label[z][0] == "e" for z in nbh) and len(nbh) == n
                r = st.set_(conv(z) for z in nbh)
        memo[o] = r
        return r
    mode15 = ordinal(15)
    active = set(run.active)
    added15 = mode15 not in active
    active.add(mode15)
    return dict(U=U, Rp=Rp, info=info, run=run, out=out, st=st, conv=conv, active=active,
                added15=added15, mode15=mode15, eidx=eidx, edges=edges)


# ------------------------------------------------------------------ comparison with the builder's log
def parse_builder_log(path):
    res = {}
    cur = None
    if not os.path.exists(path):
        return res
    with open(path) as f:
        for line in f:
            if line.startswith("=== n="):
                parts = line.split()
                n = int(parts[1].split("=")[1])
                parity = "even" if "(even)" in line else "odd"
                cur = (n, parity)
                res[cur] = {}
            elif cur and line.startswith("  ") and line.count("|") == 7:
                cells = [c.strip() for c in line.split("|")]
                res[cur][cells[0]] = (int(cells[1]), int(cells[2]), int(cells[3]), int(cells[4]),
                                      cells[5], cells[6])
    return res


def fmt_list(xs):
    return "[" + ", ".join(str(x) for x in sorted(xs)) + "]"


def analyse(n, S, rng, builder, out_lines, bf_lim):
    P = print

    def W(s=""):
        P(s)
        out_lines.append(s)
    t0 = time.time()
    B = build(n, S, rng)
    run, st, conv = B["run"], B["st"], B["conv"]
    parity = "even" if len(S) % 2 == 0 else "odd"
    t1 = time.time()
    kinds = classify(run, B["info"], B["mode15"])
    obj_node = {}
    for o in B["active"]:
        obj_node[o] = conv(o)
    for x in set(obj_node.values()):
        st.la(x)
    t2 = time.time()
    D = {"conv": Def17LA(st, True), "lit": Def17LA(st, False)}
    verdict = {}
    for o, x in obj_node.items():
        v = {}
        for nm, d in D.items():
            c1, c2 = d.cond1(x), d.cond2(x)
            v[nm] = (c1, c2, (c1 is True and c2 is True))
        verdict[o] = (x, v, sup_size(st, x), len(st.ann[x]))
    t3 = time.time()
    W("=== n=%d |S|=%d (%s) output=%s steps=%d active objects=%d (A-07 marks %d, +mode 15: %s) |E|=%d "
      "HF(E^) nodes=%d  run %.1fs, LA %.1fs, Def17 %.1fs"
      % (n, len(S), parity, B["out"], run.steps, len(B["active"]), len(run.active), B["added15"],
         len(B["edges"]), len(st.isatom), t1 - t0, t2 - t1, t3 - t2))
    unclassified = [o for o in B["active"] if not kinds.get(o)]
    rows = defaultdict(list)
    for o in B["active"]:
        for k in kinds.get(o, ()):
            rows[k].append(o)
    bl = builder.get((n, parity), {})
    W("  kind | count | (1) | (2) | CFI-sym | |sup| | log2|Orb| || literal: (1) (2) sym || builder row")
    mism = 0
    for k in sorted(rows):
        objs = rows[k]
        c1 = sum(1 for o in objs if verdict[o][1]["conv"][0] is True)
        c2 = sum(1 for o in objs if verdict[o][1]["conv"][1] is True)
        sy = sum(1 for o in objs if verdict[o][1]["conv"][2])
        l1 = sum(1 for o in objs if verdict[o][1]["lit"][0] is True)
        l2 = sum(1 for o in objs if verdict[o][1]["lit"][1] is True)
        ls = sum(1 for o in objs if verdict[o][1]["lit"][2])
        sups = set(verdict[o][2] for o in objs)
        orbs = set(verdict[o][3] for o in objs)
        mine = (len(objs), c1, c2, sy, fmt_list(sups), fmt_list(orbs))
        b = bl.get(k)
        if b is None:
            tag = "NO BUILDER ROW"
            mism += 1
        elif tuple(b) == mine:
            tag = "agrees"
        else:
            tag = "DIFFERS: builder %s" % (b,)
            mism += 1
        W("  %-44s | %6d | %6d | %6d | %6d | %s | %s || %d %d %d || %s"
          % (k, len(objs), c1, c2, sy, fmt_list(sups), fmt_list(orbs), l1, l2, ls, tag))
    for k in bl:
        if k not in rows:
            W("  builder row %r has no counterpart here" % k)
            mism += 1
    W("  active objects without a kind: %d" % len(unclassified))
    W("  rows differing from the builder's log: %d" % mism)
    symobjs = [(verdict[o][2], sorted(kinds[o])) for o in B["active"] if verdict[o][1]["conv"][2]]
    mx = max(s for s, _ in symobjs)
    W("  CFI-symmetric (atom convention) active objects: %d; largest |sup_CFI| %d (2(n-1) = %d); kinds attaining: %s"
      % (len(symobjs), mx, 2 * (n - 1), sorted(set(k for s, ks in symobjs if s == mx for k in ks))))
    lsym = [(verdict[o][2], sorted(kinds[o])) for o in B["active"] if verdict[o][1]["lit"][2]]
    W("  CFI-symmetric (literal, atoms without components) active objects: %d; their kinds: %s; largest |sup| %s"
      % (len(lsym), sorted(set(k for _, ks in lsym for k in ks)), max([s for s, _ in lsym], default=None)))
    W("  undecided identity checks so far: %d" % UNDECIDED[0])
    # self-tests of LA: random flips
    nodes = list(set(obj_node.values()))
    rr = random.Random(1000 + n)
    ok = tot = 0
    memo = {}
    for _ in range(300 if n <= 5 else 120):
        x = rr.choice(nodes)
        F = rr.getrandbits(len(B["edges"]))
        if rr.random() < 0.5:
            # also flips inside Stab_E(x): clear <a_p, F> by toggling pivot bit p (RREF rows)
            for p, a in st.ann[x].items():
                if par(a & F):
                    F ^= 1 << p
        y = st.flip(x, F, memo)
        st.la(y)
        fixed = (y == x)
        instab = all(par(a & F) == 0 for a in st.ann[x].values())
        good = (fixed == instab and st.ckey[y] == st.ckey[x] and st.ann[y] == st.ann[x]
                and st.pos[y] == st.pos[x] ^ proj(st.ann[x], F))
        tot += 1
        ok += good
    W("  LA self-test (random objects, random flips): %d/%d" % (ok, tot))
    # brute force comparison
    if bf_lim:
        tb = time.time()
        for nm, conv_ in (("conv", True), ("lit", False)):
            bf = BF(st, conv_, bf_lim)
            cmpd = agree = skipped = 0
            bad = []
            for o, x in obj_node.items():
                r = bf.eval(x)
                if r is None:
                    skipped += 1
                    continue
                c2 = bf.cond2(x)
                if c2 is None:
                    skipped += 1
                    continue
                v = verdict[o][1][nm]
                mine = (v[0], v[1], verdict[o][2], 1 << verdict[o][3])
                theirs = (r[0], c2, r[2], r[3])
                cmpd += 1
                if mine == theirs:
                    agree += 1
                else:
                    bad.append((sorted(kinds[o]), mine, theirs))
            W("  brute force (%s, support <= %d edges): compared %d active objects, agree %d, skipped %d"
              % (nm, bf_lim, cmpd, agree, skipped))
            for b in bad[:10]:
                W("    BF DISAGREES: %s LA=%s BF=%s" % b)
        W("  brute force time %.1fs" % (time.time() - tb))
    return verdict, kinds, B


def main():
    ns = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6]
    print("audit_H-06: independent Def 17 (Pago 2023) on the active objects of Pi_lit (A-10 3.5)")
    for f in ("A-10_literature_convention.py", "A-07_bgs_program.py", "audit_A-04_impl_procedure.py"):
        p = find_ref(f)
        print("  reference %s md5 %s" % (f, md5(p)))
    blog = os.path.join(HERE, "H-06_def17_on_program.log")
    builder = parse_builder_log(blog)
    b7 = os.path.join(HERE, "H-06_def17_on_program_n7.log")
    builder.update(parse_builder_log(b7))
    print("  builder log rows parsed for (n, parity): %s" % sorted(builder))
    rng = random.Random(77001)
    for n in ns:
        V = 1 << n
        for want in (0, 1):
            while True:
                S = set(v for v in range(V) if rng.random() < 0.5)
                if len(S) % 2 == want:
                    break
            lim = 12 if n <= 4 else 0
            analyse(n, S, rng, builder, [], lim)
            sys.stdout.flush()


if __name__ == "__main__":
    main()
