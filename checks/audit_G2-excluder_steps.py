"""Judge audit of GA1-A and GA1-B (run 387; notes/k/game/G2-excluder.md and its annex).

Written by the auditor; independent of checks/G2-excluder_and.py and of the K-35b scripts.

Part A. De Morgan formulas (gates AND, OR of fan-in 2, literals at the leaves, no
  constants). Exact L and D of every function on m <= 3 bits by closure; L(S,T), D(S,T)
  of a partial function = least over its total extensions. Checks, for every pair of
  nonempty disjoint S,T in {0,1}^m, m = 2, 3:
  (R1) for L and D, for every split of S (OR) and of T (AND);
  (R2) D(S,T)=0 iff L(S,T)=1 iff one coordinate separates;
  Lemma B.1 of the annex for every k: some c has S^c, T^c nonempty and
  L(S^c,T^c)+2 >= (L(S,T)+2)/2; and the tightest ratio found.
  Sizes: m=3 has 3^8 - 2*2^8 + 1 = 6050 pairs (S,T); 256 functions.
Part B. The family of the sheet's script (Alice all ones, Bob one zero; f=AND_m,
  g=AND_n) by a different method: states are multisets of row counts. (m,n) up to (8,8).
Part C. The family of the proof of Proposition A (annex, section 1): pairs
  (X^{(i,x)}, Y^{(i,y)}), other rows w^1, f = AND_m; exact least depth of a tree with the
  queries of GA-1 that is legal on every pair of the family, by search over the states
  (P_i, Q_i)_i up to permutations of rows. Compared with ceil(log m) + D(g).
  Sizes stated before the run: m in {2,3,4} with all 14 non-constant g on 2 bits
  (at most C(16+4-1,4) = 3876 states); m = 2 with 10 named g on 3 bits (at most
  C(256+1,2) = 32896 states each).
"""
import itertools
import math
import sys
from functools import lru_cache


# ---------------- Part A ----------------
def literals(m):
    N = 1 << m
    lits = []
    for i in range(m):
        pos = sum(1 << v for v in range(N) if (v >> i) & 1)
        lits.append(pos)
        lits.append((N and ((1 << N) - 1)) ^ pos)
    return lits


def sizes_and_depths(m):
    N = 1 << m
    full = (1 << N) - 1
    lits = literals(m)
    L = {}
    by_size = {1: set(lits)}
    for f in lits:
        L[f] = 1
    s = 1
    while len(L) < (1 << N) and s < 40:
        s += 1
        new = set()
        for s1 in range(1, s):
            s2 = s - s1
            if s1 > s2:
                break
            for a in by_size.get(s1, ()):
                for b in by_size.get(s2, ()):
                    for h in (a & b, a | b):
                        if h not in L:
                            new.add(h)
        for h in new:
            L[h] = s
        by_size[s] = new
    D = {f: 0 for f in lits}
    level = set(lits)
    d = 0
    while len(D) < (1 << N):
        d += 1
        cur = list(D.keys())
        new = set()
        for a in cur:
            for b in cur:
                for h in (a & b, a | b):
                    if h not in D:
                        new.add(h)
        for h in new:
            D[h] = d
    assert len(L) == (1 << N) and len(D) == (1 << N)
    return L, D, full


def part_A(m):
    N = 1 << m
    L, D, full = sizes_and_depths(m)
    funcs = list(L.keys())
    # partial measures
    PL, PD = {}, {}
    for S in range(1, 1 << N):
        rest = full ^ S
        T = rest
        while T:
            bl, bd = 99, 99
            for f in funcs:
                if (f & S) == S and (f & T) == 0:
                    if L[f] < bl:
                        bl = L[f]
                    if D[f] < bd:
                        bd = D[f]
            PL[(S, T)] = bl
            PD[(S, T)] = bd
            T = (T - 1) & rest
    npairs = len(PL)
    # (R2)
    def separates(S, T):
        for i in range(m):
            colS = {(v >> i) & 1 for v in range(N) if (S >> v) & 1}
            colT = {(v >> i) & 1 for v in range(N) if (T >> v) & 1}
            if len(colS) == 1 and len(colT) == 1 and colS != colT:
                return True
        return False
    r2_bad = 0
    for (S, T), l in PL.items():
        a = PD[(S, T)] == 0
        b = l == 1
        c = separates(S, T)
        if not (a == b == c):
            r2_bad += 1
    # (R1)
    r1_bad = 0
    r1_checked = 0
    for (S, T), l in PL.items():
        for side in (0, 1):
            U = S if side == 0 else T
            sub = (U - 1) & U
            while sub:
                other = U ^ sub
                if other and sub < other:
                    r1_checked += 1
                    if side == 0:
                        p0, p1 = (sub, T), (other, T)
                    else:
                        p0, p1 = (S, sub), (S, other)
                    if not (l <= PL[p0] + PL[p1] and PD[(S, T)] <= 1 + max(PD[p0], PD[p1])):
                        r1_bad += 1
                sub = (sub - 1) & U
    # Lemma B.1
    b1_bad = 0
    b1_checked = 0
    worst = None
    for (S, T), l in PL.items():
        if l < 2:
            continue
        for k in range(m):
            maskc = [sum(1 << v for v in range(N) if ((v >> k) & 1) == c) for c in (0, 1)]
            best = -1
            for c in (0, 1):
                Sc, Tc = S & maskc[c], T & maskc[c]
                if Sc and Tc:
                    best = max(best, PL[(Sc, Tc)])
            b1_checked += 1
            if best < 0 or best + 2 < (l + 2) / 2:
                b1_bad += 1
            else:
                r = (best + 2) / (l + 2)
                if worst is None or r < worst[0]:
                    worst = (r, S, T, k, l, best)
    return dict(m=m, npairs=npairs, nfuncs=len(funcs), maxL=max(L.values()), maxD=max(D.values()),
                r2_bad=r2_bad, r1_checked=r1_checked, r1_bad=r1_bad,
                b1_checked=b1_checked, b1_bad=b1_bad, worst=worst, L=L, D=D)


# ---------------- Part B ----------------
def part_B(m, n):
    @lru_cache(maxsize=None)
    def md(state):
        tot = sum(state)
        if tot <= 1:
            return 0
        best = 99
        r = len(state)
        # V-bit: split the rows into two nonempty groups
        for mask in range(1, (1 << r) - 1):
            if mask & 1 == 0:
                continue  # each split once
            g0 = tuple(sorted(state[i] for i in range(r) if (mask >> i) & 1))
            g1 = tuple(sorted(state[i] for i in range(r) if not (mask >> i) & 1))
            v = 1 + max(md(g0), md(g1))
            best = min(best, v)
        # R_k-bit: t cells of one row alone, the rest with every other row
        for idx in set(range(r)):
            c = state[idx]
            for t in range(1, c + 1):
                if tot - t < 1:
                    continue
                rest = list(state)
                if c - t == 0:
                    rest.pop(idx)
                else:
                    rest[idx] = c - t
                v = 1 + max(md((t,)), md(tuple(sorted(rest))))
                best = min(best, v)
        return best
    return md(tuple([n] * m))


# ---------------- Part C ----------------
def part_C(m, n, g, w1, Dg):
    """g: truth table on n bits (int), w1 in g^{-1}(1). f = AND_m."""
    N = 1 << n
    ones = [v for v in range(N) if (g >> v) & 1]
    zeros = [v for v in range(N) if not (g >> v) & 1]
    assert w1 in ones

    def leaf_ok(P, Q):
        xs = [ones[t] for t in range(len(ones)) if (P >> t) & 1]
        ys = [zeros[t] for t in range(len(zeros)) if (Q >> t) & 1]
        for j in range(n):
            cx = {(x >> j) & 1 for x in xs}
            cy = {(y >> j) & 1 for y in ys}
            if len(cx) == 1 and len(cy) == 1 and cx != cy:
                return True
        return False

    w1bit = 1 << ones.index(w1)

    def norm(rows):
        return tuple(sorted(r for r in rows if r[0] and r[1]))

    sys.setrecursionlimit(100000)

    @lru_cache(maxsize=None)
    def solve(state):
        if len(state) == 0:
            return 0
        if len(state) == 1 and leaf_ok(*state[0]):
            return 0
        best = 99
        r = len(state)
        # Bob's V-bit: a function of the index i
        for mask in range(1, (1 << r) - 1):
            if mask & 1 == 0:
                continue
            c0 = norm([state[i] for i in range(r) if (mask >> i) & 1])
            c1 = norm([state[i] for i in range(r) if not (mask >> i) & 1])
            best = min(best, 1 + max(solve(c0), solve(c1)))
        for k in range(r):
            P, Q = state[k]
            others = [state[i] for i in range(r) if i != k]
            # Alice's R_k-bit: U subset of P_k without w^1 goes alone
            U = P & ~w1bit
            sub = U
            while sub:
                alone = norm([(sub, Q)])
                rest = norm(others + [(P & ~sub, Q)])
                if alone and rest:
                    best = min(best, 1 + max(solve(alone), solve(rest)))
                elif alone and not rest:
                    pass  # no split of the kept pairs
                sub = (sub - 1) & U
            # Bob's R_k-bit: any subset of Q_k goes alone (w^1 is not in g^{-1}(0))
            sub = Q
            while sub:
                alone = norm([(P, sub)])
                rest = norm(others + [(P, Q & ~sub)])
                if alone and rest:
                    best = min(best, 1 + max(solve(alone), solve(rest)))
                sub = (sub - 1) & Q
            # when one row is left, a split of P_k may put w^1 on either side
            if r == 1:
                sub = P
                while sub:
                    a1 = norm([(sub, Q)])
                    a2 = norm([(P & ~sub, Q)])
                    if a1 and a2:
                        best = min(best, 1 + max(solve(a1), solve(a2)))
                    sub = (sub - 1) & P
        return best

    start = norm([((1 << len(ones)) - 1, (1 << len(zeros)) - 1)] * m)
    v = solve(start)
    states = solve.cache_info().currsize
    solve.cache_clear()
    return v, states


def main():
    print("Part A: (R1), (R2), Lemma B.1 on all partial functions")
    tables = {}
    for m in (2, 3):
        res = part_A(m)
        tables[m] = (res["L"], res["D"])
        print(f" m={m}: {res['nfuncs']} functions, max L {res['maxL']}, max D {res['maxD']}; "
              f"{res['npairs']} pairs (S,T); (R2) failures {res['r2_bad']}; "
              f"(R1) splits checked {res['r1_checked']}, failures {res['r1_bad']}; "
              f"Lemma B.1 cases (S,T,k) with L>=2: {res['b1_checked']}, failures {res['b1_bad']}")
        w = res["worst"]
        print(f"   tightest B.1 ratio (L'+2)/(L+2) = {w[0]:.4f} at S={w[1]:#x}, T={w[2]:#x}, k={w[3]}, L={w[4]}, L'={w[5]}")
    L3, D3 = tables[3]
    L2, D2 = tables[2]
    named = {"AND3": 128, "OR3": 254, "XOR3": 150, "MAJ3": 232}
    for nm, t in named.items():
        print(f"   {nm}: L={L3[t]}, D={D3[t]}")
    print(f"   AND2: L={L2[8]}, D={D2[8]}; XOR2: L={L2[6]}, D={D2[6]}")

    print("Part B: one-zero family of AND_m <> AND_n (row-count states)")
    bad = 0
    for m in range(1, 9):
        for n in range(1, 9):
            v = part_B(m, n)
            a = math.ceil(math.log2(m)) + math.ceil(math.log2(n))
            if v != a:
                bad += 1
                print(f"   differs at (m,n)=({m},{n}): {v} vs {a}")
    print(f"   (m,n) in [1..8]^2: least depth == ceil(log m)+ceil(log n) except at {bad} sizes")
    for (m, n) in [(2, 2), (2, 3), (3, 3), (3, 5), (5, 3), (3, 6), (4, 4)]:
        print(f"   ({m},{n}): {part_B(m, n)}")

    print("Part C: the family of the proof of Proposition A, f = AND_m")
    viol = 0
    for m in (2, 3, 4):
        for g in range(1, 15):
            ones = [v for v in range(4) if (g >> v) & 1]
            for w1 in (ones[0], ones[-1]):
                v, st = part_C(m, 2, g, w1, D2[g])
                bound = math.ceil(math.log2(m)) + D2[g]
                flag = "" if v >= bound else "  BELOW THE BOUND"
                if v < bound:
                    viol += 1
                print(f"   m={m} n=2 g={g:2d} w1={w1} D(g)={D2[g]}: least depth {v}, ceil(log m)+D(g)={bound}, states {st}{flag}")
    for g in (128, 232, 150, 105, 22, 6, 23, 24, 25, 30):
        ones = [v for v in range(8) if (g >> v) & 1]
        w1 = ones[0]
        v, st = part_C(2, 3, g, w1, D3[g])
        bound = 1 + D3[g]
        flag = "" if v >= bound else "  BELOW THE BOUND"
        if v < bound:
            viol += 1
        print(f"   m=2 n=3 g={g:3d} w1={w1} D(g)={D3[g]}: least depth {v}, bound {bound}, states {st}{flag}")
    print(f"Part C: cases below the bound of GA1-A: {viol}")


if __name__ == "__main__":
    main()
