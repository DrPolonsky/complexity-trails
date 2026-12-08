#!/usr/bin/env python3
"""
A-12 audit (third referee): an independent implementation of the program of
notes/a/A-07-choiceless-program.md (section 4) for the scheme of
notes/a/A-04-hypercube-dp.md (section 3.2), written from the text of the two notes
only. No other script of the repository was read or imported.

The program sees only (U, R): a set of opaque integer atoms (random values) and the
term N(x) = {y in Atoms : R(x,y)}. Hidden coordinates are used only by the checker.

HF sets are Python frozensets, atoms are Python ints. 0 = frozenset(), 1 = {0}.
Modes are the von Neumann ordinals 0..14 (A-07 section 1).

Semantics (BGS section 4.6): the rule is evaluated on the old state, giving an action
(a list of updates). If two updates have the same location and different values the
action is refused and counted. Otherwise all updates fire at once.

TheUnique returns 0 on a non-singleton and counts the failure by context.

Two evaluation modes:
  literal : comprehensions evaluated as written (no grouping, no tables).
  fast    : value-equivalent grouping and lookup tables for P, pr, tau, ends,
            halves, comp, prod and the join J.  Checked equal to literal on the full
            final state for n = 3, 4.

Run: python3 -I audit_A-12_independent.py [main|n7|corrupt|aut3]
"""
import sys, random, time, math
from collections import defaultdict, Counter

sys.setrecursionlimit(100000)

EMPTY = frozenset()
ONE = frozenset([EMPTY])


def ordinal(k):
    o = EMPTY
    for _ in range(k):
        o = o | frozenset([o])
    return o


MODE_NAMES = ['M1', 'M2', 'M3', 'M4', 'M5', 'M6', 'M7', 'M8', 'M9', 'M10', 'M11', 'M12',
              'M13a', 'M13b', 'M14']
MODE = {name: ordinal(i) for i, name in enumerate(MODE_NAMES)}
MODE_OF = {v: k for k, v in MODE.items()}


def is_set(x):
    return isinstance(x, frozenset)


def elems(x):
    return x if is_set(x) else EMPTY


def BU(x):
    """BGS big union: union of the set elements of x; atoms contribute nothing."""
    out = set()
    for z in elems(x):
        if is_set(z):
            out |= z
    return frozenset(out)


def Pair(a, b):
    return frozenset((a, b))


def Sing(a):
    return frozenset((a,))


def Bool(v):
    return ONE if v else EMPTY


# ----------------------------------------------------------------------------------
# The program (A-07 section 4), as a BGS state machine
# ----------------------------------------------------------------------------------

class State:
    def __init__(self):
        self.f = defaultdict(dict)

    def get(self, name, *args):
        return self.f[name].get(args, EMPTY)


class Program:
    def __init__(self, atoms, nbr, literal=False):
        self.atoms = frozenset(atoms)
        self.nbr = nbr
        self.literal = literal
        self.fail = Counter()
        self.clashes = 0
        self.cache = {}

    # -- primitives
    def TU(self, x, ctx):
        if is_set(x) and len(x) == 1:
            for z in x:
                return z
        self.fail[ctx] += 1
        return EMPTY

    def N(self, x):
        if is_set(x):
            return EMPTY
        return self.nbr.get(x, EMPTY)

    # -- P1, P2
    def Four(self, x):
        # "x has four pairwise distinct neighbours" (an existential formula)
        return len(self.N(x)) >= 4

    def EAclause(self, x):
        Nx = self.N(x)
        sx = Sing(x)
        for y in Nx:
            Ny = self.N(y)
            for z in Nx:
                if y != z and (Ny & self.N(z)) == sx:
                    return True
        return False

    def M(self, x):
        return BU(frozenset(self.N(g) for g in self.N(x))) - Sing(x)

    # -- terms that depend on the state; cached within one step only
    def ends(self, S, p):
        c = self.cache.setdefault('ends', {})
        if self.literal:
            if p not in c:
                c[p] = frozenset(w for w in S.get('Vb') if p in elems(w))
            return c[p]
        if '_endsidx' not in self.cache:
            idx = defaultdict(set)
            for w in S.get('Vb'):
                for p2 in elems(w):
                    idx[p2].add(w)
            self.cache['_endsidx'] = {k: frozenset(v) for k, v in idx.items()}
        return self.cache['_endsidx'].get(p, EMPTY)

    def halves(self, S, C, m):
        key = ('halves', C, m)
        if key in self.cache:
            return self.cache[key]
        target = S.get('fr', C) - Sing(m)
        if self.literal:
            val = frozenset(H for H in S.get('SC') if H <= C and S.get('fr', H) == target)
        else:
            if '_byfr' not in self.cache:
                idx = defaultdict(list)
                for H in S.get('SC'):
                    idx[S.get('fr', H)].append(H)
                self.cache['_byfr'] = idx
            val = frozenset(H for H in self.cache['_byfr'].get(target, ()) if H <= C)
        self.cache[key] = val
        return val

    def blk(self, S, C, D):
        key = ('blk', C, D)
        if key not in self.cache:
            self.cache[key] = frozenset(p for p in elems(D) if self.ends(S, p) & C)
        return self.cache[key]

    def K(self, S, beta):
        return BU(frozenset(self.ends(S, p) for p in beta))

    def HV(self, S, beta, m):
        Kb = self.K(S, beta)
        return frozenset(frozenset(p for p in beta if self.ends(S, p) <= H)
                         for H in self.halves(S, Kb, m))

    def Opp(self, S, p, q):
        ep, eq = self.ends(S, p), self.ends(S, q)
        if ep & eq:
            return False
        for a in ep:
            if not any((a != c and bool(a & c)) for c in eq):
                return False
        return True

    # -- M13 terms
    def SE(self, S, beta, m):
        hvb = S.get('hv', beta, m)
        out = set()
        for H in elems(hvb):
            H2 = self.TU(hvb - Sing(H), 'SE:H2')
            pH, pH2 = S.get('pts', H), S.get('pts', H2)
            for a in elems(pH):
                abar = self.TU(pH - Sing(a), 'SE:abar')
                for b in elems(pH2):
                    bbar = self.TU(pH2 - Sing(b), 'SE:bbar')
                    out.add(frozenset([Pair(a, b), Pair(abar, bbar)]))
        return frozenset(out)

    def sp(self, S, h, m, ctx):
        return self.TU(frozenset(Y for Y in elems(h) if S.get('sd', Y) == m), ctx)

    def Q(self, S, X, m2, used):
        ctx = 'Q:used' if used else 'Q:discarded'
        out = set()
        for pi in elems(X):
            for h in elems(pi):
                h2 = self.TU(pi - Sing(h), ctx + ':partner')
                for u in elems(self.sp(S, h, m2, ctx + ':sp')):
                    for w in elems(self.sp(S, h2, m2, ctx + ':sp')):
                        out.add(BU(Pair(u, w)))
        return frozenset(out)

    def Cls(self, S, beta, X):
        key = ('Cls', beta, X)
        if key in self.cache:
            return self.cache[key]
        out = set()
        sdX = S.get('sd', X)
        for Y in S.get('se', beta):
            sdY = S.get('sd', Y)
            used = (sdY != sdX)
            # full evaluation of every subterm (no short circuit), A-07 remark on Cls
            q1 = self.Q(S, X, sdY, used)
            q2 = self.Q(S, Y, sdX, used)
            if Y == X or (used and q1 == q2):
                out.add(Y)
        val = frozenset(out)
        self.cache[key] = val
        return val

    # -- M14 terms
    def comp(self, S, T, D):
        if self.literal:
            return self.TU(frozenset(q for q in elems(T)
                                     if S.get('dr', S.get('pb', q)) == D), 'comp')
        c = self.cache.setdefault('_comp', {})
        if T not in c:
            groups = defaultdict(list)
            for q in elems(T):
                groups[S.get('dr', S.get('pb', q))].append(q)
            c[T] = groups
        g = c[T].get(D, [])
        if len(g) == 1:
            return g[0]
        self.fail['comp'] += 1
        return EMPTY

    def prod(self, S, beta, a, b):
        pab = Pair(a, b)
        if self.literal:
            return self.TU(frozenset(q for q in elems(S.get('pts', beta))
                                     if any(pab in elems(X) for X in elems(q))), 'prod')
        c = self.cache.setdefault('_prod', {})
        if beta not in c:
            tab = defaultdict(set)
            for q in elems(S.get('pts', beta)):
                for X in elems(q):
                    for pr in elems(X):
                        tab[pr].add(q)
            c[beta] = tab
        s = c[beta].get(pab, ())
        if len(s) == 1:
            for z in s:
                return z
        self.fail['prod'] += 1
        return EMPTY

    def J(self, S, C, m):
        hs = self.halves(S, C, m)
        outdirs = S.get('Dirs') - S.get('fr', C)
        out = set()
        self.join_pairs_examined = getattr(self, 'join_pairs_examined', 0)
        for H in hs:
            H2 = self.TU(hs - Sing(H), 'J:H2')
            nuH, nuH2 = S.get('nu', H), S.get('nu', H2)
            if self.literal:
                for A in elems(nuH):
                    for Bt in elems(nuH2):
                        self.join_pairs_examined += 1
                        if self.comp(S, A, m) == self.comp(S, Bt, m):
                            out.add(frozenset(
                                self.prod(S, self.blk(S, C, D), self.comp(S, A, D),
                                          self.comp(S, Bt, D)) for D in outdirs))
            else:
                byp = defaultdict(list)
                for Bt in elems(nuH2):
                    byp[self.comp(S, Bt, m)].append(Bt)
                self.join_pairs_examined += len(elems(nuH)) * len(elems(nuH2))
                for A in elems(nuH):
                    for Bt in byp.get(self.comp(S, A, m), ()):
                        out.add(frozenset(
                            self.prod(S, self.blk(S, C, D), self.comp(S, A, D),
                                      self.comp(S, Bt, D)) for D in outdirs))
        return frozenset(out)

    # -- the rule
    def rule(self, S):
        self.cache = {}
        g = S.get
        mode = g('mode')
        U = []
        name = MODE_OF.get(mode)
        if name == 'M1':
            EA = frozenset(x for x in self.atoms if self.Four(x) and self.EAclause(x))
            U += [('EA', (), EA), ('mode', (), MODE['M2'])]
        elif name == 'M2':
            EA = g('EA')
            Mx = {x: self.M(x) for x in EA}
            if self.literal:
                P = frozenset(Pair(x, y) for x in EA for y in EA if y != x and Mx[x] == Mx[y])
            else:
                grp = defaultdict(list)
                for x in EA:
                    grp[Mx[x]].append(x)
                P = frozenset(Pair(x, y) for L in grp.values() for x in L for y in L if x != y)
            GV = frozenset(z for z in self.atoms if z not in EA)
            U += [('P', (), P), ('GV', (), GV), ('mode', (), MODE['M3'])]
        elif name == 'M3':
            P = g('P')
            if self.literal:
                for a in BU(P):
                    U.append(('pr', (a,), self.TU(frozenset(p for p in P if a in p), 'pr')))
            else:
                idx = defaultdict(set)
                for p in P:
                    for a in p:
                        idx[a].add(p)
                for a in BU(P):
                    U.append(('pr', (a,), self.TU(frozenset(idx[a]), 'pr')))
            U.append(('mode', (), MODE['M4']))
        elif name == 'M4':
            for x in g('GV'):
                U.append(('st', (x,), frozenset(g('pr', a) for a in self.N(x))))
            U.append(('mode', (), MODE['M5']))
        elif name == 'M5':
            GV = g('GV')
            U.append(('Vb', (), frozenset(g('st', x) for x in GV)))
            if self.literal:
                for x in GV:
                    U.append(('tau', (g('st', x),),
                              frozenset(self.N(x2) for x2 in GV if g('st', x2) == g('st', x))))
            else:
                grp = defaultdict(list)
                for x2 in GV:
                    grp[g('st', x2)].append(x2)
                val = {k: frozenset(self.N(x2) for x2 in L) for k, L in grp.items()}
                for x in GV:
                    U.append(('tau', (g('st', x),), val[g('st', x)]))
            U.append(('mode', (), MODE['M6']))
        elif name == 'M6':
            P = g('P')
            for p in P:
                U.append(('cl', (p,), Sing(p) | frozenset(q for q in P if self.Opp(S, p, q))))
            U.append(('mode', (), MODE['M7']))
        elif name == 'M7':
            P = g('P')
            new = {p: BU(frozenset(g('cl', q) for q in g('cl', p))) for p in P}
            if all(new[p] == g('cl', p) for p in P):
                U += [('Dirs', (), frozenset(g('cl', p) for p in P)),
                      ('PD', (), Sing(EMPTY)), ('mode', (), MODE['M8'])]
            else:
                for p in P:
                    U.append(('cl', (p,), new[p]))
        elif name == 'M8':
            PD, Dirs = g('PD'), g('Dirs')
            new = PD | frozenset(A | Sing(D) for A in PD for D in Dirs)
            if new == PD:
                for w in g('Vb'):
                    for A in PD:
                        U.append(('R4', (w, A), Sing(w)))
                U.append(('mode', (), MODE['M9']))
            else:
                U.append(('PD', (), new))
        elif name == 'M9':
            Vb, PD = g('Vb'), g('PD')
            step = {}
            for A in PD:
                UA = BU(A)
                eA = [self.ends(S, p) for p in UA]
                for w in Vb:
                    r = g('R4', w, A)
                    acc = set(r)
                    for e in eA:
                        if e & r:
                            acc |= e
                    step[(w, A)] = frozenset(acc)
            if all(step[k] == g('R4', *k) for k in step):
                U += [('SC', (), frozenset(g('R4', w, A) for w in Vb for A in PD)),
                      ('mode', (), MODE['M10'])]
            else:
                for k, v in step.items():
                    U.append(('R4', k, v))
        elif name == 'M10':
            Dirs = g('Dirs')
            for C in g('SC'):
                U.append(('fr', (C,), frozenset(D for D in Dirs
                                                if any(self.ends(S, p) <= C for p in D))))
            U.append(('mode', (), MODE['M11']))
        elif name == 'M11':
            Dirs = g('Dirs')
            U.append(('BL', (), BU(frozenset(
                frozenset(self.blk(S, C, D) for D in (Dirs - g('fr', C))) for C in g('SC')))))
            U.append(('mode', (), MODE['M12']))
        elif name == 'M12':
            Dirs = g('Dirs')
            for beta in g('BL'):
                drv = self.TU(frozenset(D for D in Dirs if beta <= D), 'dr')
                U.append(('dr', (beta,), drv))
                Kb = self.K(S, beta)
                drv2 = self.TU(frozenset(D for D in Dirs if beta <= D), 'dr')
                exv = g('fr', Kb) - Sing(drv2)
                U.append(('ex', (beta,), exv))
                for m in exv:
                    U.append(('hv', (beta, m), self.HV(S, beta, m)))
            U.append(('mode', (), MODE['M13a']))
        elif name == 'M13a':
            BL = g('BL')
            if all(g('pts', b) != EMPTY for b in BL):
                U.append(('mode', (), MODE['M14']))
            else:
                for b in BL:
                    exb = g('ex', b)
                    ready = (g('pts', b) == EMPTY and g('se', b) == EMPTY and
                             all(g('pts', b2) != EMPTY for m in exb for b2 in elems(g('hv', b, m))))
                    if ready:
                        if exb == EMPTY:
                            tb = self.TU(b, 'leafblock')
                            U.append(('pts', (b,), tb))
                            for a in elems(tb):
                                U.append(('pb', (a,), b))
                        else:
                            ses = {m: self.SE(S, b, m) for m in exb}
                            U.append(('se', (b,), BU(frozenset(ses.values()))))
                            for m in exb:
                                for X in ses[m]:
                                    U.append(('sd', (X,), m))
                U.append(('mode', (), MODE['M13b']))
        elif name == 'M13b':
            for b in g('BL'):
                if g('pts', b) == EMPTY and g('se', b) != EMPTY:
                    seb = g('se', b)
                    U.append(('pts', (b,), frozenset(self.Cls(S, b, X) for X in seb)))
                    for X in seb:
                        U.append(('pb', (self.Cls(S, b, X),), b))
            U.append(('mode', (), MODE['M13a']))
        elif name == 'M14':
            SC = g('SC')
            if all(g('done', C) != EMPTY for C in SC):
                top = self.TU(frozenset(C for C in SC if g('fr', C) == g('Dirs')), 'top')
                U += [('Output', (), Bool(g('nu', top) != EMPTY)), ('Halt', (), ONE)]
            else:
                for C in SC:
                    frC = g('fr', C)
                    if g('done', C) == EMPTY and all(g('done', H) != EMPTY
                                                     for m in frC for H in self.halves(S, C, m)):
                        U.append(('done', (C,), ONE))
                        if frC == EMPTY:
                            U.append(('nu', (C,), g('tau', self.TU(C, 'leafC'))))
                        else:
                            U.append(('nu', (C,), self.TU(
                                frozenset(self.J(S, C, m) for m in frC), 'nu')))
        else:
            raise RuntimeError('unknown mode')
        return U

    def run(self, max_steps, verbose=False):
        S = State()
        critical = set(self.atoms) | {EMPTY, ONE}
        steps = 0
        trace = []
        while steps < max_steps and S.get('Halt') != ONE:
            trace.append(MODE_OF.get(S.get('mode')))
            ups = self.rule(S)
            locval = {}
            clash = False
            for (f, args, v) in ups:
                k = (f, args)
                if k in locval and locval[k] != v:
                    clash = True
                    break
                locval[k] = v
            steps += 1
            if clash:
                self.clashes += 1
                continue
            for (f, args), v in locval.items():
                if v == EMPTY:
                    S.f[f].pop(args, None)
                else:
                    S.f[f][args] = v
                    critical.add(v)
                    critical.update(args)
            if verbose:
                print('  step', steps, trace[-1], len(ups), flush=True)
        self.state = S
        self.steps = steps
        self.trace = trace
        self.critical = critical
        self.halted = S.get('Halt') == ONE
        self.output = (S.get('Output') == ONE) if self.halted else None
        return S


def transitive_closure(objs):
    seen = set()
    stack = list(objs)
    while stack:
        x = stack.pop()
        if x in seen:
            continue
        seen.add(x)
        if is_set(x):
            for z in x:
                if z not in seen:
                    stack.append(z)
    return seen


# ----------------------------------------------------------------------------------
# Hidden construction of the CFI graph (STATE.md E1) and the checker
# ----------------------------------------------------------------------------------

class CFI:
    def __init__(self, n, t, rng, ids=None):
        self.n, self.t = n, t
        V = 1 << n
        self.V = V
        self.edges = [(x, j) for x in range(V) for j in range(n) if not (x >> j) & 1]
        self.eidx = {e: i for i, e in enumerate(self.edges)}
        labels = []
        for i in range(len(self.edges)):
            labels += [('e', i, 0), ('e', i, 1)]
        for v in range(V):
            Ev = [self.edge_at(v, j) for j in range(n)]
            for mask in range(1 << n):
                if bin(mask).count('1') % 2 == t[v]:
                    labels.append(('g', v, frozenset(Ev[j] for j in range(n) if (mask >> j) & 1)))
        self.labels = labels
        Nn = len(labels)
        if ids is None:
            ids = rng.sample(range(50 * Nn), Nn)
        self.atom_of = {lab: ids[k] for k, lab in enumerate(labels)}
        self.info = {ids[k]: lab for k, lab in enumerate(labels)}
        nbr = defaultdict(set)
        for lab in labels:
            if lab[0] == 'g':
                _, v, X = lab
                for j in range(n):
                    e = self.edge_at(v, j)
                    a = self.atom_of[('e', e, 1 if e in X else 0)]
                    gv = self.atom_of[lab]
                    nbr[gv].add(a)
                    nbr[a].add(gv)
        self.nbr = {k: frozenset(v) for k, v in nbr.items()}
        atoms = list(ids)
        rng.shuffle(atoms)
        self.atoms = atoms
        self.N = Nn

    def edge_at(self, v, j):
        return self.eidx[(v & ~(1 << j), j)]

    def edge_ends(self, i):
        x, j = self.edges[i]
        return (x, x | (1 << j))

    # direct construction of block points from coordinates (A-04 section 3.2)
    def P(self, base, D, j, par, memo):
        key = (base, D, j, par)
        if key in memo:
            return memo[key]
        if D == 0:
            val = self.atom_of[('e', self.eidx[(base, j)], par)]
        else:
            out = []
            for i in range(self.n):
                if (D >> i) & 1:
                    D2 = D & ~(1 << i)
                    b0, b1 = base, base | (1 << i)
                    out.append(frozenset([Pair(self.P(b0, D2, j, 0, memo), self.P(b1, D2, j, par, memo)),
                                          Pair(self.P(b0, D2, j, 1, memo), self.P(b1, D2, j, 1 ^ par, memo))]))
            val = frozenset(out)
        memo[key] = val
        return val

    def block_edges(self, base, D, j):
        res = []
        for sub in range(1 << self.n):
            if sub & ~D == 0:
                res.append(self.eidx[(base | sub, j)])
        return res

    # A-04 definition read with an explicit labelling ell (dict edge -> bit); the bar is
    # computed as the point of an odd change of the half labelling at a random edge.
    def pt_lab(self, base, D, j, ell, rng):
        if D == 0:
            e = self.eidx[(base, j)]
            return self.atom_of[('e', e, ell[e])]
        out = []
        for i in range(self.n):
            if (D >> i) & 1:
                D2 = D & ~(1 << i)
                b0, b1 = base, base | (1 << i)
                E0, E1 = self.block_edges(b0, D2, j), self.block_edges(b1, D2, j)
                a = self.pt_lab(b0, D2, j, ell, rng)
                b = self.pt_lab(b1, D2, j, ell, rng)
                l0 = dict(ell); f0 = rng.choice(E0); l0[f0] ^= 1
                l1 = dict(ell); f1 = rng.choice(E1); l1[f1] ^= 1
                abar = self.pt_lab(b0, D2, j, l0, rng)
                bbar = self.pt_lab(b1, D2, j, l1, rng)
                out.append(frozenset([Pair(a, b), Pair(abar, bbar)]))
        return frozenset(out)


def subcube_of_vertices(n, vs):
    vs = list(vs)
    v0 = vs[0]
    D = 0
    for v in vs:
        D |= v ^ v0
    base = v0 & ~D
    expect = {base | s for s in range(1 << n) if s & ~D == 0}
    assert set(vs) == expect, 'not a subcube'
    return base, D


def check_run(cfi, prog, rng, lemmaA_maxd=4, full_lemmaA_maxd=2):
    """Compare the program's final state with the objects of A-04, built from coordinates."""
    S = prog.state
    n = cfi.n
    rep = Counter()
    info = cfi.info
    # preprocessing values
    EA = S.get('EA')
    assert EA == frozenset(a for a, lab in info.items() if lab[0] == 'e'), 'EA'
    P = S.get('P')
    pairs = {}
    for i in range(len(cfi.edges)):
        p = Pair(cfi.atom_of[('e', i, 0)], cfi.atom_of[('e', i, 1)])
        pairs[p] = i
    assert P == frozenset(pairs), 'P'
    star_v = {}
    for w in S.get('Vb'):
        es = [pairs[p] for p in w]
        common = set(cfi.edge_ends(es[0]))
        for e in es[1:]:
            common &= set(cfi.edge_ends(e))
        assert len(common) == 1 and len(es) == n
        star_v[w] = common.pop()
    assert len(star_v) == cfi.V
    Dirs = S.get('Dirs')
    assert len(Dirs) == n
    dir_j = {}
    for D in Dirs:
        js = {cfi.edges[pairs[p]][1] for p in D}
        assert len(js) == 1 and len(D) == 1 << (n - 1)
        dir_j[D] = js.pop()
    SC = S.get('SC')
    assert len(SC) == 3 ** n, 'SC size'
    BL = S.get('BL')
    assert len(BL) == n * 3 ** (n - 1), 'BL size'
    memo = {}
    # blocks: pts equal to the two points of A-04, pb and sd as claimed
    for beta in BL:
        es = [pairs[p] for p in beta]
        js = {cfi.edges[e][1] for e in es}
        assert len(js) == 1
        j = js.pop()
        low = [cfi.edges[e][0] for e in es]
        base, D = subcube_of_vertices(n, low)
        assert not (D >> j) & 1
        assert dir_j[S.get('dr', beta)] == j
        assert {dir_j[m] for m in S.get('ex', beta)} == {i for i in range(n) if (D >> i) & 1}
        p0, p1 = cfi.P(base, D, j, 0, memo), cfi.P(base, D, j, 1, memo)
        assert p0 != p1
        assert S.get('pts', beta) == frozenset([p0, p1]), 'pts(beta) differs from A-04 points'
        for par, q in ((0, p0), (1, p1)):
            assert S.get('pb', q) == beta
            for i in range(n):
                if (D >> i) & 1:
                    D2 = D & ~(1 << i)
                    b0, b1 = base, base | (1 << i)
                    Xi = frozenset([Pair(cfi.P(b0, D2, j, 0, memo), cfi.P(b1, D2, j, par, memo)),
                                    Pair(cfi.P(b0, D2, j, 1, memo), cfi.P(b1, D2, j, 1 ^ par, memo))])
                    assert Xi in q
                    assert dir_j[S.get('sd', Xi)] == i, 'sd'
                    rep['sd_checked'] += 1
            if D:
                assert len(q) == bin(D).count('1')
        if D:
            assert S.get('se', beta) == BU(frozenset([p0, p1]))
        d = bin(D).count('1')
        rep['blocks_dim_%d' % d] += 1
        # Lemma A with arbitrary labellings, odd changes at random edges
        if d <= lemmaA_maxd:
            E = cfi.block_edges(base, D, j)
            for _ in range(3):
                ell = {e: rng.randint(0, 1) for e in E}
                par = sum(ell.values()) % 2
                assert cfi.pt_lab(base, D, j, ell, rng) == (p1 if par else p0), 'Lemma A'
                rep['lemmaA_random_labellings'] += 1
        if d <= full_lemmaA_maxd:
            E = cfi.block_edges(base, D, j)
            allpts = set()
            for mask in range(1 << len(E)):
                ell = {e: (mask >> k) & 1 for k, e in enumerate(E)}
                allpts.add(cfi.pt_lab(base, D, j, ell, rng))
            assert allpts == {p0, p1}
            rep['lemmaA_exhaustive_blocks'] += 1
    # entries: Lemma B
    for C in SC:
        vs = [star_v[w] for w in C]
        base, D = subcube_of_vertices(n, vs)
        assert {dir_j[m] for m in S.get('fr', C)} == {i for i in range(n) if (D >> i) & 1}
        O = [j for j in range(n) if not (D >> j) & 1]
        tsum = sum(cfi.t[v] for v in vs) % 2
        expect = set()
        for mask in range(1 << len(O)):
            pars = [(mask >> k) & 1 for k in range(len(O))]
            if sum(pars) % 2 == tsum:
                expect.add(frozenset(cfi.P(base & ~(1 << j), D, j, pars[k], memo)
                                     for k, j in enumerate(O)))
        assert S.get('nu', C) == frozenset(expect), 'Lemma B fails at a subcube'
        assert S.get('done', C) == ONE
        rep['entries_checked'] += 1
    return rep


# ----------------------------------------------------------------------------------
# Automorphisms of the input: rho_F composed with a lifted cube automorphism
# ----------------------------------------------------------------------------------

def random_automorphism(cfi, rng):
    n, V = cfi.n, cfi.V
    perm = list(range(n)); rng.shuffle(perm)
    c = rng.randrange(V)

    def pi(x):
        y = 0
        for i in range(n):
            if (x >> i) & 1:
                y |= 1 << perm[i]
        return y ^ c

    def pi_e(e):
        x, j = cfi.edges[e]
        a, b = pi(x), pi(x | (1 << j))
        jj = perm[j]
        return cfi.eidx[(min(a, b), jj)]

    pinv = {pi(x): x for x in range(V)}
    target = [cfi.t[w] ^ cfi.t[pinv[w]] for w in range(V)]
    F = set(e for e in range(len(cfi.edges)) if rng.random() < 0.5)
    deg = [0] * V
    for e in F:
        a, b = cfi.edge_ends(e)
        deg[a] ^= 1; deg[b] ^= 1
    bad = [w for w in range(V) if deg[w] != target[w]]
    assert len(bad) % 2 == 0
    for k in range(0, len(bad), 2):
        u, w = bad[k], bad[k + 1]
        x = u
        for i in range(n):
            if ((x ^ w) >> i) & 1:
                e = cfi.edge_at(x, i)
                F ^= {e}
                x ^= 1 << i
    sigma = {}
    for lab, a in cfi.atom_of.items():
        if lab[0] == 'e':
            _, e, b = lab
            e2 = pi_e(e)
            sigma[a] = cfi.atom_of[('e', e2, b ^ (1 if e2 in F else 0))]
        else:
            _, v, X = lab
            v2 = pi(v)
            X2 = frozenset(pi_e(e) for e in X) ^ frozenset(e for e in F if v2 in cfi.edge_ends(e))
            sigma[a] = cfi.atom_of[('g', v2, X2)]
    # verify it is an automorphism of (U, R)
    assert len(set(sigma.values())) == len(sigma)
    for a, Na in cfi.nbr.items():
        assert frozenset(sigma[b] for b in Na) == cfi.nbr[sigma[a]]
    return sigma


def map_obj(x, sigma, memo):
    if not is_set(x):
        return sigma[x]
    r = memo.get(x)
    if r is None:
        r = frozenset(map_obj(z, sigma, memo) for z in x)
        memo[x] = r
    return r


def map_state(S, sigma):
    memo = {}
    out = {}
    for f, tab in S.f.items():
        out[f] = {tuple(map_obj(a, sigma, memo) for a in args): map_obj(v, sigma, memo)
                  for args, v in tab.items()}
    return out, memo


# ----------------------------------------------------------------------------------
# Drivers
# ----------------------------------------------------------------------------------

def formula_steps(n):
    return 5 * n + math.ceil(math.log2(n - 1)) + 15


def one_run(n, t, rng, literal=False, check=True, lemmaA_maxd=4):
    cfi = CFI(n, t, rng)
    prog = Program(cfi.atoms, cfi.nbr, literal=literal)
    t0 = time.time()
    prog.run(max_steps=cfi.N)
    dt = time.time() - t0
    act = transitive_closure(prog.critical)
    rep = check_run(cfi, prog, rng, lemmaA_maxd=lemmaA_maxd) if check else Counter()
    return cfi, prog, act, rep, dt


def main(ns=(3, 4, 5, 6), per_n=None):
    rng = random.Random(20261207)
    per_n = per_n or {3: 256, 4: 12, 5: 6, 6: 4}
    print('A-12 independent implementation; seed 20261207')
    print('columns: n N charges correct steps(formula) active(min..max) max_active/N^2 '
          'bound20n^2 5^n join_pairs(2n9^(n-1)) TU_failures clashes')
    for n in ns:
        V = 1 << n
        charges = []
        if n == 3:
            charges = [[(m >> v) & 1 for v in range(V)] for m in range(1 << V)]
        else:
            for k in range(per_n[n]):
                t = [rng.randint(0, 1) for _ in range(V)]
                if sum(t) % 2 != k % 2:
                    t[rng.randrange(V)] ^= 1
                charges.append(t)
        correct = 0
        steps = set()
        acts = []
        fails = Counter()
        clashes = 0
        joins = set()
        reps = Counter()
        par_seen = Counter()
        t0 = time.time()
        for t in charges:
            cfi, prog, act, rep, dt = one_run(n, t, rng)
            par = sum(t) % 2
            par_seen[par] += 1
            ok = prog.halted and prog.output == (par == 0)
            correct += ok
            steps.add(prog.steps)
            acts.append(len(act))
            fails.update(prog.fail)
            clashes += prog.clashes
            joins.add(prog.join_pairs_examined)
            reps.update(rep)
        N = CFI(n, [0] * V, rng).N
        print(n, N, len(charges), '(even %d, odd %d)' % (par_seen[0], par_seen[1]), correct,
              sorted(steps), '(%d)' % formula_steps(n), '%d..%d' % (min(acts), max(acts)),
              '%.4f' % (max(acts) / N ** 2), 20 * n * n * 5 ** n,
              sorted(joins), '(%d)' % (2 * n * 9 ** (n - 1)), dict(fails), clashes,
              '%.1fs' % (time.time() - t0), flush=True)
        print('   checker:', dict(reps), flush=True)


def literal_vs_fast(ns=(3, 4)):
    print('\nLiteral evaluation versus fast evaluation (full final state equal?)')
    for n in ns:
        V = 1 << n
        for par in (0, 1):
            seed = 1000 * n + par
            rng = random.Random(seed)
            t = [rng.randint(0, 1) for _ in range(V)]
            if sum(t) % 2 != par:
                t[0] ^= 1
            cfiA = CFI(n, t, random.Random(seed))
            pa = Program(cfiA.atoms, cfiA.nbr, literal=True); pa.run(cfiA.N)
            pb = Program(cfiA.atoms, cfiA.nbr, literal=False); pb.run(cfiA.N)
            same = ({f: dict(tb) for f, tb in pa.state.f.items() if tb} ==
                    {f: dict(tb) for f, tb in pb.state.f.items() if tb})
            print(' n=%d parity=%d literal output=%s fast output=%s states equal=%s '
                  'TU failures literal=%s fast=%s' % (n, par, pa.output, pb.output, same,
                                                      dict(pa.fail), dict(pb.fail)), flush=True)


def invariance(ns=(3, 4, 5, 6), autos=4):
    print('\nInvariance: random automorphisms sigma = rho_F . pi^ of the input '
          '(verified to preserve R); and isomorphic relabelled copies')
    rng = random.Random(777)
    for n in ns:
        V = 1 << n
        for par in (0, 1):
            t = [rng.randint(0, 1) for _ in range(V)]
            if sum(t) % 2 != par:
                t[rng.randrange(V)] ^= 1
            cfi = CFI(n, t, rng)
            prog = Program(cfi.atoms, cfi.nbr); prog.run(cfi.N)
            act = transitive_closure(prog.critical)
            ok_act = ok_state = 0
            nontriv = 0
            for _ in range(autos):
                sigma = random_automorphism(cfi, rng)
                nontriv += any(sigma[a] != a for a in sigma)
                mstate, memo = map_state(prog.state, sigma)
                same_state = all(mstate[f] == dict(prog.state.f[f]) for f in prog.state.f)
                mact = {map_obj(x, sigma, memo) for x in act}
                ok_act += (mact == act)
                ok_state += same_state
            # isomorphic copy with fresh atom names
            ids2 = rng.sample(range(50 * cfi.N, 100 * cfi.N), cfi.N)
            cfi2 = CFI(n, t, rng, ids=ids2)
            phi = {cfi.atom_of[lab]: cfi2.atom_of[lab] for lab in cfi.labels}
            prog2 = Program(cfi2.atoms, cfi2.nbr); prog2.run(cfi2.N)
            mstate, memo = map_state(prog.state, phi)
            same2 = all(mstate[f] == dict(prog2.state.f[f]) for f in
                        set(prog.state.f) | set(prog2.state.f) if prog.state.f.get(f) or prog2.state.f.get(f))
            act2 = transitive_closure(prog2.critical)
            same_act2 = {map_obj(x, phi, memo) for x in act} == act2
            print(' n=%d parity=%d |active|=%d automorphisms tested=%d (nontrivial %d): '
                  'active set invariant %d/%d, final state invariant %d/%d; '
                  'relabelled copy: state maps %s, active maps %s' %
                  (n, par, len(act), autos, nontriv, ok_act, autos, ok_state, autos, same2,
                   same_act2), flush=True)


def corrupt(ns=(3, 4, 5), trials=6):
    print('\nCorrupted inputs (outside K; no claim): one adjacency g-a moved to g-a\'')
    rng = random.Random(4242)
    for n in ns:
        V = 1 << n
        for kind in ('twin', 'edge-atom', 'gadget', 'swap-degree-preserving'):
            res = Counter()
            for k in range(trials):
                par = k % 2
                t = [rng.randint(0, 1) for _ in range(V)]
                if sum(t) % 2 != par:
                    t[rng.randrange(V)] ^= 1
                cfi = CFI(n, t, rng)
                nbr = {a: set(s) for a, s in cfi.nbr.items()}
                gvs = [a for a, lab in cfi.info.items() if lab[0] == 'g']
                eas = [a for a, lab in cfi.info.items() if lab[0] == 'e']
                g = rng.choice(gvs)
                a = rng.choice(sorted(nbr[g]))
                if kind == 'twin':
                    _, e, b = cfi.info[a]
                    a2 = cfi.atom_of[('e', e, 1 - b)]
                elif kind == 'edge-atom':
                    a2 = rng.choice([x for x in eas if x not in nbr[g]])
                elif kind == 'gadget':
                    a2 = rng.choice([x for x in gvs if x != g and x not in nbr[g]])
                if kind == 'swap-degree-preserving':
                    # g-a, g2-a2 -> g-a2, g2-a, with g2 not adjacent to a and g not to a2
                    while True:
                        g2 = rng.choice(gvs)
                        a2 = rng.choice(sorted(nbr[g2]))
                        if g2 != g and a2 != a and a2 not in nbr[g] and a not in nbr[g2]:
                            break
                    nbr[g].discard(a); nbr[a].discard(g)
                    nbr[g2].discard(a2); nbr[a2].discard(g2)
                    nbr[g].add(a2); nbr[a2].add(g)
                    nbr[g2].add(a); nbr[a].add(g2)
                else:
                    nbr[g].discard(a); nbr[a].discard(g)
                    nbr[g].add(a2); nbr[a2].add(g)
                nbrf = {x: frozenset(s) for x, s in nbr.items()}
                prog = Program(cfi.atoms, nbrf)
                try:
                    prog.run(max_steps=cfi.N)
                    if prog.halted:
                        res['halt output=%s (orig parity %d)' % (prog.output, par)] += 1
                    else:
                        res['no halt within p(N)=N steps; last mode %s' % prog.trace[-1]] += 1
                except Exception as ex:
                    res['exception %s' % type(ex).__name__] += 1
                other = {k: v for k, v in prog.fail.items() if k != 'Q:discarded:sp'}
                if other:
                    res['runs with TheUnique failures outside the discarded Cls subterm'] += 1
                if prog.halted:
                    # where does the accepting/rejecting run depart from Lemma B?
                    try:
                        check_run(cfi, prog, rng, lemmaA_maxd=0, full_lemmaA_maxd=-1)
                        res['final state equals the A-04 objects of the uncorrupted graph'] += 1
                    except AssertionError as ex:
                        res['final state differs from uncorrupted A-04 objects (%s)' % ex] += 1
                if prog.clashes:
                    res['runs with clashes'] += 1
            print(' n=%d kind=%s: %s' % (n, kind, dict(res)), flush=True)


def aut_count_n3():
    """Brute-force count of Aut(U,R) for n = 3; compare with 2^{|E|-|V|+1} 2^n n!."""
    print('\nBrute-force automorphism count of the bare input, n=3')
    rng = random.Random(5)
    for par in (0, 1):
        t = [0] * 8
        t[0] = par
        cfi = CFI(3, t, rng)
        nbr = cfi.nbr
        verts = list(nbr)
        # BFS order
        order = [verts[0]]
        seen = {verts[0]}
        k = 0
        while k < len(order):
            for y in sorted(nbr[order[k]]):
                if y not in seen:
                    seen.add(y); order.append(y)
            k += 1
        pos = {v: i for i, v in enumerate(order)}
        parent = {}
        for v in order[1:]:
            parent[v] = min((pos[u], u) for u in nbr[v] if pos[u] < pos[v])[1]
        count = 0
        img = {}
        used = set()

        def bt(i):
            nonlocal count
            if i == len(order):
                count += 1
                return
            v = order[i]
            cands = verts if i == 0 else nbr[img[parent[v]]]
            for w in cands:
                if w in used or len(nbr[w]) != len(nbr[v]):
                    continue
                ok = True
                for u in nbr[v]:
                    if u in img and img[u] not in nbr[w]:
                        ok = False; break
                if ok:
                    # non-adjacency to mapped vertices
                    for u in order[:i]:
                        if u not in nbr[v] and img[u] in nbr[w]:
                            ok = False; break
                if ok:
                    img[v] = w; used.add(w)
                    bt(i + 1)
                    del img[v]; used.discard(w)
        bt(0)
        n = 3
        E = n * 2 ** (n - 1)
        expect = 2 ** (E - 2 ** n + 1) * 2 ** n * math.factorial(n)
        print(' parity %d: |Aut| = %d, expected 2^(|E|-|V|+1) * 2^n n! = %d' % (par, count, expect))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'main'
    if what == 'main':
        main()
        literal_vs_fast()
        invariance()
    elif what == 'n7':
        main(ns=(7,), per_n={7: 2})
        invariance(ns=(7,), autos=2)
    elif what == 'corrupt':
        corrupt()
    elif what == 'aut3':
        aut_count_n3()
