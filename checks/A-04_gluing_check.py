#!/usr/bin/env python3
"""A-04 gluing check (issue A-04 / A-07, revision after the referee audit A-12).

Sanity check, not a proof. It tests, on the block objects of A-04 section 3.2 built from
cube coordinates, the statements that A-04 section 3.2 proves in writing:

  Lemma A  (one recursion with the definition of the points):
           exhaustively over all labellings for every block of dimension <= 3 in Q_4,
           and for every block of dimension 4 in Q_5 (2^16 labellings each):
           (A1) pt(l) = pt(l') iff l, l' have the same parity; exactly two points;
           (A2) the edge support of every point is the block;
           (A3) x_i(l) depends only on the parity, the two values differ, and
                x_i(l) != x_i'(l') for i != i'.
  Lemma F  (face independence): pt_{S,j} = pt_{S+e_j,j} on both parities, every block,
           n <= NMAX.
  Lemma G  (quarter-set gluing), every block of dimension >= 2, every ordered pair of
           distinct directions m, m', both split elements, n <= NMAX:
           (G1) Q(X,m') is exactly the set of the 8 transversals of the four quarter
                blocks of value val(X), and these are 4-sets;
           (G2) Q(X,m') = Q(Y,m) iff val(X) = val(Y), for X along m, Y along m';
           (G3) Cls(beta,X) is the point of value val(X).
  Prop C   (choiceless construction): the 2-sets built by matchings and Cls from the
           atoms alone, by dimension, equal the 2-sets of points of the definition,
           for every block, n <= NMAX.
  Side check for the H-06 corrections to A-04 section 3.2 / section 4 (not the gluing):
           rank of the boundary map of Q_n is 2^n - 1 (so the stored set GV, read through
           neighbourhoods, has flip orbit 2^(2^n - 1)); and for every block of dimension 2,
           a single-edge flip of the block moves its point and both of its split
           elements (the parity rule (ii) of Pago Def 17 fails at {q}).

Objects are Python frozensets; atoms are tuples ('a', edge, bit), never frozensets.
The reference labelling (all e^0) is used for val only, as in the proofs.
Run: python3 -I A-04_gluing_check.py [NMAX]   (default NMAX = 6)
"""
import itertools
import sys
import time

FS = frozenset


def atom(e, b):
    return ('a', e, b)


def is_atom(x):
    return isinstance(x, tuple)


def free(S):
    return tuple(i for i, c in enumerate(S) if c == '*')


def setc(S, i, c):
    L = list(S)
    L[i] = c
    return tuple(L)


def vertices(S):
    D = free(S)
    for bits in itertools.product((0, 1), repeat=len(D)):
        x = list(S)
        for i, b in zip(D, bits):
            x[i] = b
        yield tuple(x)


def edge_of(x, j):
    """edge {x, x+e_j}, keyed by its end with coordinate j = 0"""
    return (setc(x, j, 0), j)


def edges(S, j):
    return FS(edge_of(x, j) for x in vertices(S))


def support(obj):
    """set of edges with an atom in {obj} u TC(obj)"""
    if is_atom(obj):
        return FS([obj[1]])
    out = set()
    for z in obj:
        out |= support(z)
    return FS(out)


# ---------------------------------------------------------------- the definition

class Points:
    """pt_{S,j}(l) by the recursion of A-04 Lemma A; l given as the set F of edges
    labelled 1. 'bar' is the other element of Pt(half), computed by mode:
      exhaustive: Pt(half) = image of all labellings of the half block;
      two:        Pt(half) = {pt(half, {}), pt(half, {e})} (uses Lemma A below)."""

    def __init__(self, exhaustive):
        self.exhaustive = exhaustive
        self.memo = {}
        self.ptsmemo = {}

    def Pt(self, S, j):
        key = (S, j)
        if key not in self.ptsmemo:
            E = sorted(edges(S, j))
            if self.exhaustive:
                imgs = set()
                for r in range(len(E) + 1):
                    for F in itertools.combinations(E, r):
                        imgs.add(self.pt(S, j, FS(F)))
                self.ptsmemo[key] = FS(imgs)
            else:
                self.ptsmemo[key] = FS([self.pt(S, j, FS()), self.pt(S, j, FS([E[0]]))])
        return self.ptsmemo[key]

    def other(self, S, j, q):
        P = self.Pt(S, j)
        rest = P - {q}
        assert len(P) == 2 and len(rest) == 1, "Lemma A fails below"
        return next(iter(rest))

    def x(self, S, j, F, i):
        H0, H1 = setc(S, i, 0), setc(S, i, 1)
        a = self.pt(H0, j, F & edges(H0, j))
        b = self.pt(H1, j, F & edges(H1, j))
        ab, bb = self.other(H0, j, a), self.other(H1, j, b)
        return FS([FS([a, b]), FS([ab, bb])])

    def pt(self, S, j, F):
        key = (S, j, F)
        if key in self.memo:
            return self.memo[key]
        D = free(S)
        if not D:
            (e,) = tuple(edges(S, j))
            v = atom(e, 1 if e in F else 0)
        else:
            v = FS(self.x(S, j, F, i) for i in D)
        self.memo[key] = v
        return v


def blocks(n):
    """all pairs (S, j), S a subcube, j not free in S, with S[j] = 0 (one face)"""
    for S in itertools.product((0, 1, '*'), repeat=n):
        for j in range(n):
            if S[j] == 0:
                yield S, j


# ---------------------------------------------------------------- tests

def test_lemma_A_exhaustive(n, dims, log):
    P = Points(exhaustive=True)
    count = 0
    for S, j in blocks(n):
        D = free(S)
        if len(D) not in dims:
            continue
        E = sorted(edges(S, j))
        img = {}
        xs = {}
        for r in range(len(E) + 1):
            for F in itertools.combinations(E, r):
                F = FS(F)
                par = len(F) % 2
                q = P.pt(S, j, F)
                img.setdefault(par, set()).add(q)
                for i in D:
                    xs.setdefault((i, par), set()).add(P.x(S, j, F, i))
        # (A1)
        assert len(img[0]) == 1 and len(img[1]) == 1, (S, j)
        q0, q1 = next(iter(img[0])), next(iter(img[1]))
        assert q0 != q1
        # (A2)
        assert support(q0) == FS(E) and support(q1) == FS(E)
        # (A3)
        for i in D:
            assert len(xs[(i, 0)]) == 1 and len(xs[(i, 1)]) == 1
            assert xs[(i, 0)] != xs[(i, 1)]
        for i, i2 in itertools.permutations(D, 2):
            for p, p2 in itertools.product((0, 1), repeat=2):
                assert xs[(i, p)] != xs[(i2, p2)]
        count += 1
    log("Lemma A exhaustive: n=%d, block dimensions %s: %d blocks pass" % (n, sorted(dims), count))
    return count


def flip(F, obj):
    if is_atom(obj):
        _, e, b = obj
        return atom(e, b ^ 1) if e in F else obj
    return FS(flip(F, z) for z in obj)


def run_n(n, log):
    t = time.time()
    P = Points(exhaustive=False)
    val = {}
    PtB = {}
    nblocks = 0
    for S, j in sorted(blocks(n), key=lambda b: len(free(b[0]))):
        E = sorted(edges(S, j))
        q0, q1 = P.pt(S, j, FS()), P.pt(S, j, FS([E[0]]))
        assert q0 != q1
        val[q0], val[q1] = 0, 1
        PtB[(S, j)] = FS([q0, q1])
        nblocks += 1
        # Lemma F: the other face S + e_j gives the same objects
        S2 = setc(S, j, 1)
        assert edges(S2, j) == edges(S, j)
        assert P.pt(S2, j, FS()) == q0 and P.pt(S2, j, FS([E[0]])) == q1
        # a third labelling of each parity, as a check of A1 at large dimension
        if len(E) >= 3:
            assert P.pt(S, j, FS(E[:2])) == q0 and P.pt(S, j, FS(E[:3])) == q1
    log("n=%d: %d blocks; Lemma F holds on both parities for every block" % (n, nblocks))

    # ---- Prop C: the choiceless construction, from atoms only
    Pc = {}
    sd = {}
    SEb = {}
    nG1 = nG2 = 0
    for S, j in sorted(blocks(n), key=lambda b: len(free(b[0]))):
        D = free(S)
        if not D:
            (e,) = tuple(edges(S, j))
            Pc[(S, j)] = FS([atom(e, 0), atom(e, 1)])
            continue
        SE = {}
        for m in D:
            P0, P1 = Pc[(setc(S, m, 0), j)], Pc[(setc(S, m, 1), j)]
            out = set()
            for a in P0:
                ab = next(iter(P0 - {a}))
                for b in P1:
                    bb = next(iter(P1 - {b}))
                    out.add(FS([FS([a, b]), FS([ab, bb])]))
            assert len(out) == 2
            SE[m] = FS(out)
            for X in out:
                assert sd.get(X, m) == m, "sd written twice with different values"
                sd[X] = m
        allSE = FS().union(*SE.values())
        assert len(allSE) == 2 * len(D)

        def sp(h, mm):
            c = [Y for Y in h if sd.get(Y) == mm]
            assert len(c) == 1
            return c[0]

        def Q(X, mm):
            out = set()
            for pair in X:
                h, h2 = tuple(pair)
                for u in sp(h, mm):
                    for w in sp(h2, mm):
                        out.add(u | w)
            return FS(out)

        def vX(X):
            s = {(val[a] + val[b]) % 2 for (a, b) in (tuple(p) for p in X)}
            assert len(s) == 1
            return s.pop()

        if len(D) >= 2:
            # (G1): Q(X, m') = transversals of value val(X)
            for m, m2 in itertools.permutations(D, 2):
                quarters = [PtB[(setc(setc(S, m, c), m2, c2), j)] for c in (0, 1) for c2 in (0, 1)]
                allq = FS().union(*quarters)
                assert len(allq) == 8
                T = {0: set(), 1: set()}
                for combo in itertools.product(*[sorted(qq, key=lambda z: val[z]) for qq in quarters]):
                    T[sum(val[z] for z in combo) % 2].add(FS(combo))
                assert len(T[0]) == 8 and len(T[1]) == 8 and not (T[0] & T[1])
                for X in SE[m]:
                    QX = Q(X, m2)
                    assert all(len(z) == 4 for z in QX)
                    assert QX == FS(T[vX(X)]), (S, j, m, m2)
                    nG1 += 1
            # (G2)
            for m, m2 in itertools.permutations(D, 2):
                for X in SE[m]:
                    for Y in SE[m2]:
                        assert (Q(X, m2) == Q(Y, m)) == (vX(X) == vX(Y))
                        nG2 += 1
        # Cls and (G3)
        pts = set()
        for X in allSE:
            cls = FS(Y for Y in allSE if Y == X or (sd[Y] != sd[X] and Q(X, sd[Y]) == Q(Y, sd[X])))
            pts.add(cls)
            target = [q for q in PtB[(S, j)] if val[q] == vX(X)]
            assert cls == target[0], (S, j)
        Pc[(S, j)] = FS(pts)
        assert Pc[(S, j)] == PtB[(S, j)]
        SEb[(S, j)] = allSE
    log("n=%d: Prop C: the constructed 2-set equals the 2-set of points for all %d blocks"
        % (n, len(Pc)))
    log("n=%d: G1 checked for %d (X, m') ; G2 for %d (X, Y) pairs; G3 for every split element"
        % (n, nG1, nG2))

    # ---- side checks for the H-06 corrections
    # rank over F_2 of the boundary map F -> (|F cap E(v)| mod 2)_v
    V = list(itertools.product((0, 1), repeat=n))
    idx = {v: k for k, v in enumerate(V)}
    rows = []
    for x in V:
        for jj in range(n):
            if x[jj] == 0:
                y = setc(x, jj, 1)
                rows.append((1 << idx[x]) | (1 << idx[y]))
    rank, basis = 0, []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
            rank += 1
    assert rank == 2 ** n - 1
    log("n=%d: rank of the boundary map = %d = 2^n - 1, so GV has flip orbit 2^%d"
        % (n, rank, rank))
    k2 = 0
    for S, j in blocks(n):
        if len(free(S)) != 2:
            continue
        for e in edges(S, j):
            for q in PtB[(S, j)]:
                q2 = flip(FS([e]), q)
                assert q2 != q
                assert all(flip(FS([e]), X) != X for X in q)
                # the two split elements of q lie in different flip orbits: their
                # pairs have elements with different supports, and flips keep supports
                X1, X2 = tuple(q)
                s1 = {support(z) for p in X1 for z in p}
                s2 = {support(z) for p in X2 for z in p}
                assert s1 != s2
            k2 += 1
    log("n=%d: dimension-2 blocks: %d (block, edge) cases; the single-edge flip moves the point"
        " and both split elements (2 moved components, an even number)" % (n, k2))
    log("n=%d: done in %.1f s" % (n, time.time() - t))


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    lines = []

    def log(s):
        print(s, flush=True)
        lines.append(s)

    log("A-04 gluing check. Sanity check, not a proof. NMAX = %d" % nmax)
    test_lemma_A_exhaustive(4, {0, 1, 2, 3}, log)
    test_lemma_A_exhaustive(5, {4}, log)
    for n in range(2, nmax + 1):
        run_n(n, log)
    log("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
