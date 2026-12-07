"""L-06 statement audit: a line-by-line Python transcription of the Lean definitions of
lean/ComplexityTrails/CFI/Hypercube/{Cube,Objects,Points,Entries}.lean, compared with the
reference implementation of A-04 on the bare input (Team A,
checks/audit_A-04_impl_procedure.py, imported read-only by path).

Objects are nested frozensets; an atom e^b is ('a', e, b) with e = (j, low) as in Lean.
The reference procedure is run on the CFI graph of STATE.md E1 built from the same atom
names, so its objects can be compared with the transcription by equality of sets.

Transcription notes (each is a reading of the Lean source, not a change):
- ptsAux enumerates all labellings of all edges in Lean. Here it enumerates the labellings
  of the block only; ptAux reads the labelling only on the block when d = dim S (checked:
  the labelling is a dict on the block, and any read outside raises KeyError).
- Everything else follows the Lean definitions literally (erase, insert, filter, biUnion,
  theUnique as union of a singleton).
Run: python3 -I audit_L-06_transcription.py <n> [charges]
"""
import itertools
import random
import sys
import importlib.util

REF = "/Users/andrewpolonsky/ai/CT/complexity-trails/.wt/a/checks/audit_A-04_impl_procedure.py"


def load_ref():
    spec = importlib.util.spec_from_file_location("refimpl", REF)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def setup(n):
    V = list(itertools.product((0, 1), repeat=n))

    def upd(x, j, b):
        y = list(x)
        y[j] = b
        return tuple(y)

    def mk(j, x):                       # Edge.mk j x
        return (j, upd(x, j, 0))

    E = sorted({mk(j, x) for j in range(n) for x in V})

    def verts(S):
        free, base = S
        return [x for x in V if all(x[i] == base[i] for i in range(n) if i not in free)]

    def half(S, i, b):
        free, base = S
        return (free - {i}, upd(base, i, b))

    def block(S, j):
        return frozenset(mk(j, x) for x in verts(S))

    def outer(S):
        return frozenset(range(n)) - S[0]

    subcubes = []
    for r in range(n + 1):
        for D in itertools.combinations(range(n), r):
            D = frozenset(D)
            bases = set(tuple(0 if i in D else x[i] for i in range(n)) for x in V)
            for b in bases:
                subcubes.append((D, b))
    top = (frozenset(range(n)), tuple([0] * n))
    return dict(V=V, E=E, mk=mk, verts=verts, half=half, block=block, outer=outer,
                subcubes=subcubes, top=top, upd=upd)


class Lean:
    def __init__(self, n):
        self.n = n
        self.c = setup(n)
        self.memo_pt = {}
        self.memo_pts = {}

    def ptAux(self, d, S, j, ell):
        c = self.c
        if d == 0:
            e = c['mk'](j, S[1])
            return ('a', e, ell[e])
        return frozenset(self.splitElem(d - 1, S, j, i, ell) for i in S[0])

    def ptsAux(self, d, S, j):
        key = (d, S, j)
        if key not in self.memo_pts:
            blk = sorted(self.c['block'](S, j))
            out = set()
            for bits in itertools.product((0, 1), repeat=len(blk)):
                out.add(self.ptAux(d, S, j, dict(zip(blk, bits))))
            self.memo_pts[key] = frozenset(out)
        return self.memo_pts[key]

    def splitElem(self, d, S, j, i, ell):
        h0, h1 = self.c['half'](S, i, 0), self.c['half'](S, i, 1)
        a = self.ptAux(d, h0, j, ell)
        b = self.ptAux(d, h1, j, ell)
        o0 = self.ptsAux(d, h0, j) - {a}
        o1 = self.ptsAux(d, h1, j) - {b}
        return frozenset({frozenset({a, b})} | {frozenset({p1, p2}) for p1 in o0 for p2 in o1})

    def gadget(self, t, v):
        n = self.n
        mk = self.c['mk']
        out = set()
        for g in itertools.product((0, 1), repeat=n):
            if sum(g) % 2 == t[v]:
                out.add(frozenset(('a', mk(j, v), g[j]) for j in range(n)))
        return frozenset(out)

    def joinTuple(self, d, C, i, t0, t1):
        h0, h1 = self.c['half'](C, i, 0), self.c['half'](C, i, 1)
        out = set()
        for j in self.c['outer'](C):
            for q in self.ptsAux(d + 1, C, j):
                ok = any(frozenset({a, b}) in x
                         for a in (t0 & self.ptsAux(d, h0, j))
                         for b in (t1 & self.ptsAux(d, h1, j))
                         for x in q)
                if ok:
                    out.add(q)
        return frozenset(out)

    def join(self, d, C, i, nu0, nu1):
        h0 = self.c['half'](C, i, 0)
        P = self.ptsAux(d, h0, i)
        return frozenset(self.joinTuple(d, C, i, t0, t1)
                         for t0 in nu0 for t1 in nu1
                         if any(p in t0 and p in t1 for p in P))

    def entryAux(self, t, d, C, memo):
        key = (d, C)
        if key in memo:
            return memo[key]
        if d == 0:
            r = self.gadget(t, C[1])
        else:
            s = frozenset(self.join(d - 1, C, i,
                                    self.entryAux(t, d - 1, self.c['half'](C, i, 0), memo),
                                    self.entryAux(t, d - 1, self.c['half'](C, i, 1), memo))
                          for i in C[0])
            r = frozenset().union(*s) if len(s) == 1 else frozenset()
        memo[key] = r
        return r

    def tuplesOfValue(self, t, d, C):
        c = self.c
        bd = sorted(set().union(*[c['block'](C, j) for j in c['outer'](C)])) if c['outer'](C) else []
        cs = sum(t[v] for v in c['verts'](C)) % 2
        out = set()
        for bits in itertools.product((0, 1), repeat=len(bd)):
            if sum(bits) % 2 == cs:
                ell = dict(zip(bd, bits))
                out.add(frozenset(self.ptAux(d, C, j, ell) for j in c['outer'](C)))
        return frozenset(out)


def bare_input(L, t):
    """The CFI graph of STATE.md E1 over Q_n with atoms named as in the transcription."""
    c = L.c
    n = L.n
    U, R = set(), set()
    for e in c['E']:
        U.add(('a', e, 0))
        U.add(('a', e, 1))
    for v in c['V']:
        for g in itertools.product((0, 1), repeat=n):
            if sum(g) % 2 == t[v]:
                gv = ('g', v, g)
                U.add(gv)
                for j in range(n):
                    R.add(frozenset({gv, ('a', c['mk'](j, v), g[j])}))
    return frozenset(U), frozenset(R)


def main():
    n = int(sys.argv[1])
    ncharges = int(sys.argv[2]) if len(sys.argv) > 2 else None
    L = Lean(n)
    c = L.c
    ref = load_ref() if n >= 3 else None
    V = c['V']
    allt = list(itertools.product((0, 1), repeat=len(V)))
    if ncharges is not None and ncharges < len(allt):
        rnd = random.Random(20261207)
        allt = rnd.sample(allt, ncharges)
    # Lemma A, card_points, distinctness of the two points, for every block pair (S, j)
    bad = 0
    for S in c['subcubes']:
        for j in c['outer'](S):
            P = L.ptsAux(len(S[0]), S, j)
            if len(P) != 2:
                bad += 1
            p, q = tuple(P)
            if p == q:
                bad += 1
    print("n=%d: blocks pairs checked %d, card_points failures %d" %
          (n, sum(len(c['outer'](S)) for S in c['subcubes']), bad))
    stats = dict(accept_ok=0, lemmaB_ok=0, ref_eq=0, ref_cmp=0, acc_even=0, acc_odd=0)
    for tt in allt:
        t = dict(zip(V, tt))
        memo = {}
        acc = len(L.entryAux(t, n, c['top'], memo)) > 0
        par = sum(tt) % 2
        stats['accept_ok'] += (acc == (par == 0))
        stats['acc_even' if par == 0 else 'acc_odd'] += acc
        okB = all(L.entryAux(t, len(C[0]), C, memo) == L.tuplesOfValue(t, len(C[0]), C)
                  for C in c['subcubes'])
        stats['lemmaB_ok'] += okB
        if ref is not None:
            U, R = bare_input(L, t)
            racc, _, info = ref.procedure(U, R, record=False)
            # map subcubes: reference subcube = frozenset of stars (star = set of pairs)
            def star(v):
                return frozenset(frozenset({('a', c['mk'](j, v), 0), ('a', c['mk'](j, v), 1)})
                                 for j in range(n))
            eq = racc == acc
            for C in c['subcubes']:
                key = frozenset(star(v) for v in c['verts'](C))
                eq = eq and (info['nu'][key] == L.entryAux(t, len(C[0]), C, memo))
            # block points: reference pts keyed by the block (set of pairs)
            for S in c['subcubes']:
                for j in c['outer'](S):
                    key = frozenset(frozenset({('a', e, 0), ('a', e, 1)}) for e in c['block'](S, j))
                    rp = info['pts'][key]
                    lp = L.ptsAux(len(S[0]), S, j)
                    if len(S[0]) == 0:
                        eq = eq and (rp == lp)       # reference: the pair {e^0, e^1}
                    else:
                        eq = eq and (rp == lp)
            stats['ref_cmp'] += 1
            stats['ref_eq'] += eq
    print("n=%d: charges %d; accepts_iff holds %d; Lemma B (all subcubes) holds %d; "
          "accepting even %d, accepting odd %d; reference compared %d, equal objects %d"
          % (n, len(allt), stats['accept_ok'], stats['lemmaB_ok'], stats['acc_even'],
             stats['acc_odd'], stats['ref_cmp'], stats['ref_eq']))


if __name__ == "__main__":
    main()
