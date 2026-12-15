"""Audit of K-35b (run 382): least depth in arena GA-1 by the auditor's own search.
Shares no code with checks/K-35b_*.

Method. A protocol tree is legal on a set P of pairs (X,Y) iff each pair reaches a leaf
whose cell differs on it; so the least depth c(P) depends on the set P of pairs alone.
The state is P itself (a bit set over the list of pairs of the domain: all pairs with
F(X)=1, F(Y)=0, or those in H). c(P)=0 iff P is empty or some cell differs on every pair
of P. Otherwise a root bit of Alice of type V sends pair p to the side beta(a(X_p)); so
the children are P cap {a(X) in S}, P cap {a(X) not in S} for a set S of values; the
same for rows and for Bob. A split with an empty side is useless. So
c(P) = 1 + min over splits into two nonempty parts of max(c(P0), c(P1)).
No normalisation is needed: pairs outside the domain are never in P.
Iterative deepening with a memo of (lower, upper) bounds per state; a cap on the memo.

Usage: [AUD_ONLY_H=1] python3 audit_K-35b_search.py MAXSTATES m n f g [m n f g ...]
(AUD_ONLY_H=1: mode H only.)
For each pair (f,g) and both modes: prints the number of pairs of the domain and of the
classes at the root (the cases), then the least depth, or the depths excluded before
the cap.
"""
import os, sys

sys.setrecursionlimit(10000)


def setup(m, n, f, g, mode):
    rm = (1 << n) - 1
    info = []
    for M in range(1 << (m * n)):
        rows = [(M >> (i * n)) & rm for i in range(m)]
        inn = [(g >> r) & 1 for r in rows]
        a = sum(inn[i] << i for i in range(m))
        info.append((M, rows, inn, a, (f >> a) & 1))
    X1 = [t for t in info if t[4]]
    Y0 = [t for t in info if not t[4]]
    pairs = []
    for x in X1:
        for y in Y0:
            if mode == 1 and any(x[2][i] == y[2][i] and x[1][i] != y[1][i] for i in range(m)):
                continue
            pairs.append((x, y))
    # masks: for side s (0 Alice, 1 Bob), type t (-1 = V, k = row k), value v
    cls = []
    for s in (0, 1):
        for t in [-1] + list(range(m)):
            d = {}
            for p, xy in enumerate(pairs):
                z = xy[s]
                v = z[3] if t < 0 else z[1][t]
                d[v] = d.get(v, 0) | (1 << p)
            cls.append(list(d.values()))
    diff = []
    for c in range(m * n):
        mk = 0
        for p, (x, y) in enumerate(pairs):
            if ((x[0] >> c) & 1) != ((y[0] >> c) & 1):
                mk |= 1 << p
        diff.append(mk)
    return pairs, cls, diff


class Full(Exception):
    pass


def solver(cls, diff, cap):
    memo = {}

    def isleaf(P):
        if P == 0:
            return True
        for mk in diff:
            if P & ~mk == 0:
                return True
        return False

    def ok(P, d):
        e = memo.get(P)
        if e is None:
            if len(memo) >= cap:
                raise Full()
            e = [0, 0] if isleaf(P) else [1, 99]
            memo[P] = e
        if e[1] <= d:
            return True
        if e[0] > d:
            return False
        for groups in cls:
            parts = [P & mk for mk in groups]
            parts = [q for q in parts if q]
            k = len(parts)
            if k < 2:
                continue
            for sub in range(1, 1 << (k - 1)):
                one = 0
                for q in range(1, k):
                    if (sub >> (q - 1)) & 1:
                        one |= parts[q]
                zero = P & ~one
                if ok(zero, d - 1) and ok(one, d - 1):
                    e[1] = d
                    return True
        e[0] = d + 1
        return False

    return ok, memo


def main():
    cap = int(sys.argv[1])
    a = list(map(int, sys.argv[2:]))
    for q in range(0, len(a), 4):
        m, n, f, g = a[q:q + 4]
        for mode in ((1,) if os.environ.get('AUD_ONLY_H') else (0, 1)):
            pairs, cls, diff = setup(m, n, f, g, mode)
            P = (1 << len(pairs)) - 1
            roots = [len([mk for mk in grp if mk & P]) for grp in cls]
            nsplits = sum((1 << (k - 1)) - 1 for k in roots if k >= 2)
            print(f"CASES m={m} n={n} f={f} g={g} mode={'H' if mode else 'all'}: {len(pairs)} pairs; "
                  f"{nsplits} splits at the root; memo cap {cap} states", flush=True)
            ok, memo = solver(cls, diff, cap)
            d = 0
            res = None
            try:
                while True:
                    if ok(P, d):
                        res = d
                        break
                    d += 1
            except Full:
                pass
            if res is None:
                print(f"AUD m={m} n={n} f={f} g={g} mode={'H' if mode else 'all'} undecided: depths < {d} excluded; states {len(memo)}", flush=True)
            else:
                print(f"AUD m={m} n={n} f={f} g={g} mode={'H' if mode else 'all'} cost {res}; states {len(memo)}", flush=True)


if __name__ == "__main__":
    main()
