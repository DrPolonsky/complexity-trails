"""K-35, second run (run 379). Second method for the least cost in arena GA-1.

Shares no code with checks/K-35b_arena.c. Another representation of the states: a
player's state is (S, T_1, ..., T_m), S a set of inner vectors, T_k a set of strings of
row k; the inputs it stands for are the X with g(X) in S and X_k in T_k for every k
(and F(X) equal to the player's value, which S ensures: S lies in f^{-1}(1) for Alice,
in f^{-1}(0) for Bob). A bit of type V splits S, a bit of type R_k splits T_k, into two
nonempty parts. No normalisation; the leaf test enumerates the pairs explicitly.
solvable(sa, sb, d) is computed top down with a cache, by iterative deepening.

Usage: python3 K-35b_second.py m n ftt gtt [ftt gtt ...]
Prints, for every pair and both modes (all pairs; H), the least depth (up to 8).
"""
import itertools, sys
from functools import lru_cache


def run(m, n, ftt, gtt):
    rows = list(itertools.product((0, 1), repeat=n))
    g = {r: (gtt >> sum(b << j for j, b in enumerate(r))) & 1 for r in rows}
    vecs = list(itertools.product((0, 1), repeat=m))
    f = {v: (ftt >> sum(b << i for i, b in enumerate(v))) & 1 for v in vecs}
    out = []
    for mode in (0, 1):

        @lru_cache(maxsize=None)
        def inputs(st):
            S, T = st
            return tuple(X for X in itertools.product(*T) if tuple(g[r] for r in X) in S)

        @lru_cache(maxsize=None)
        def leaf(sa, sb):
            XS, YS = inputs(sa), inputs(sb)
            pairs = []
            for X in XS:
                a = [g[r] for r in X]
                for Y in YS:
                    b = [g[r] for r in Y]
                    if mode == 1 and any(a[i] == b[i] and X[i] != Y[i] for i in range(m)):
                        continue
                    pairs.append((X, Y))
            if not pairs:
                return True
            for i in range(m):
                for j in range(n):
                    if all(X[i][j] != Y[i][j] for X, Y in pairs):
                        return True
            return False

        def splits(st):
            S, T = st
            parts = [("V", None, S)] + [("R", k, T[k]) for k in range(m)]
            for kind, k, U in parts:
                U = sorted(U)
                if len(U) < 2:
                    continue
                first, rest = U[0], U[1:]
                for r in range(0, len(rest)):
                    for Q in itertools.combinations(rest, r):
                        P0 = frozenset((first,) + Q)
                        P1 = frozenset(U) - P0
                        if kind == "V":
                            yield (P0, T), (P1, T)
                        else:
                            T0 = T[:k] + (P0,) + T[k + 1:]
                            T1 = T[:k] + (P1,) + T[k + 1:]
                            yield (S, T0), (S, T1)

        @lru_cache(maxsize=None)
        def solvable(sa, sb, d):
            if leaf(sa, sb):
                return True
            if d == 0:
                return False
            for c0, c1 in splits(sa):
                if solvable(c0, sb, d - 1) and solvable(c1, sb, d - 1):
                    return True
            for c0, c1 in splits(sb):
                if solvable(sa, c0, d - 1) and solvable(sa, c1, d - 1):
                    return True
            return False

        allT = tuple(frozenset(rows) for _ in range(m))
        sa = (frozenset(v for v in vecs if f[v] == 1), allT)
        sb = (frozenset(v for v in vecs if f[v] == 0), allT)
        cost = None
        for d in range(0, 9):
            if solvable(sa, sb, d):
                cost = d
                break
        out.append(cost)
    return out


def main():
    m, n = int(sys.argv[1]), int(sys.argv[2])
    args = list(map(int, sys.argv[3:]))
    for ftt, gtt in zip(args[0::2], args[1::2]):
        ca, ch = run(m, n, ftt, gtt)
        print(f"SECOND m={m} n={n} f={ftt} g={gtt} all={ca} H={ch}", flush=True)


if __name__ == "__main__":
    main()
