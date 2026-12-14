#!/usr/bin/env python3
"""Audit of K-13 (first half): independent checks, written without reading the
builder's code paths. Pure Python, exact arithmetic.

Part A. Brute force over all inputs of T^{<>k} for n^k <= 16: the sets A_k, B_k
        classified by a recursive type function (not built by gluing); sizes; exact
        min and max degrees on both sides; values on A_k, B_k; phi(A_k,B_k) as a
        Fraction; the sensitivities s_0, s_1 of T^{<>k} over all inputs (Prop. 5.2 (ii)).
Part B. max over ALL A in zeros, B in ones of phi(A,B), by exhaustion, for three
        tiny functions (Prop. 5.2 (i)+(ii) at small size).
Part C. The binary-digit formula of Prop. 2.5 for b = 1..4: built, evaluated on all
        inputs, depth and leaves.
Part D. Exact least formula size L by a size DP for T_2^3 and T_2^4 (Fact 2.3 at
        n = 3, 4 against exact values).
Part E. Arithmetic: thresholds of Thm 3.4; ceiling identity; Cor. 2.4 chain;
        Prop. 5.1 against K-12 Thm 27 / Thm 6.1 upper bounds; the claims of section 5
        on which term wins (b = 8, 16); section 6 table against K-15 values typed
        here from K-15 tables 3.2 and 4.4.
"""
import itertools
import math
import sys
from fractions import Fraction

OK = True


def check(cond, msg):
    global OK
    if not cond:
        OK = False
        print("FAIL:", msg)


def clog(m):
    """least d >= 0 with 2^d >= m (m >= 1 integer)."""
    d = 0
    while (1 << d) < m:
        d += 1
    return d


# ---------- Part A
def value_and_type(bits, n, k):
    """bits: tuple of n^k bits. returns (value of T^{<>k}, type in {'A','B',None})."""
    if k == 0:
        return bits[0], ('B' if bits[0] == 1 else 'A')
    w = n ** (k - 1)
    vals, types = [], []
    for j in range(n):
        v, t = value_and_type(bits[j * w:(j + 1) * w], n, k - 1)
        vals.append(v)
        types.append(t)
    val = 1 if sum(vals) >= 2 else 0
    if None in types:
        t = None
    else:
        nb = types.count('B')
        t = 'A' if nb == 1 else ('B' if nb == 2 else None)
    return val, t


def partA():
    print("Part A: brute force over all inputs")
    print("n k N |A| |B| dA_min dA_max dB_min dB_max phi s0 s1 expected:(n-1)^k 2^k (2(n-1))^k")
    for n, k in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (4, 1), (4, 2),
                 (5, 1), (6, 1), (7, 1), (8, 1), (9, 1), (10, 1), (12, 1), (16, 1)]:
        N = n ** k
        val = {}
        typ = {}
        for x in range(1 << N):
            bits = tuple((x >> i) & 1 for i in range(N))
            v, t = value_and_type(bits, n, k)
            val[x] = v
            typ[x] = t
        A = [x for x in val if typ[x] == 'A']
        B = [x for x in val if typ[x] == 'B']
        Bs, As = set(B), set(A)
        check(all(val[a] == 0 for a in A), f"A not in zeros {n},{k}")
        check(all(val[b] == 1 for b in B), f"B not in ones {n},{k}")
        dA = [sum(1 for i in range(N) if (a ^ (1 << i)) in Bs) for a in A]
        dB = [sum(1 for i in range(N) if (b ^ (1 << i)) in As) for b in B]
        E = sum(dA)
        check(E == sum(dB), "edge count")
        phi = Fraction(E * E, len(A) * len(B))
        # sensitivities over all inputs
        s0 = max(sum(1 for i in range(N) if val[x ^ (1 << i)] == 1) for x in val if val[x] == 0)
        s1 = max(sum(1 for i in range(N) if val[x ^ (1 << i)] == 0) for x in val if val[x] == 1)
        # sizes by the recursion |A_k| = n|B||A|^{n-1}, |B_k| = C(n,2)|B|^2|A|^{n-2}
        a_, b_ = 1, 1
        for _ in range(k):
            a_, b_ = n * b_ * a_ ** (n - 1), (n * (n - 1) // 2) * b_ ** 2 * a_ ** (n - 2)
        check(len(A) == a_ and len(B) == b_, f"sizes {n},{k}")
        check(min(dA) == max(dA) == (n - 1) ** k, f"dA {n},{k}")
        check(min(dB) == max(dB) == 2 ** k, f"dB {n},{k}")
        check(phi == (2 * (n - 1)) ** k, f"phi {n},{k}")
        check(s0 == (n - 1) ** k and s1 == 2 ** k, f"sensitivity {n},{k}")
        print(n, k, N, len(A), len(B), min(dA), max(dA), min(dB), max(dB), phi, s0, s1,
              (n - 1) ** k, 2 ** k, (2 * (n - 1)) ** k)


# ---------- Part B
def partB():
    print()
    print("Part B: max phi(A,B) over all A in zeros, B in ones (exhaustive)")
    for n, k in [(3, 1), (4, 1), (2, 2)]:
        N = n ** k
        val = {}
        for x in range(1 << N):
            bits = tuple((x >> i) & 1 for i in range(N))
            val[x] = value_and_type(bits, n, k)[0]
        Z = [x for x in val if val[x] == 0]
        O = [x for x in val if val[x] == 1]
        # adjacency matrix zeros x ones
        adj = [[1 if bin(z ^ o).count('1') == 1 else 0 for o in O] for z in Z]
        best = Fraction(0)
        # iterate over subsets of the smaller side, and for each, the best B is not
        # monotone in general, so exhaust both sides
        for ma in range(1, 1 << len(Z)):
            Ai = [i for i in range(len(Z)) if (ma >> i) & 1]
            col = [sum(adj[i][j] for i in Ai) for j in range(len(O))]
            for mb in range(1, 1 << len(O)):
                e = 0
                cnt = 0
                m = mb
                j = 0
                while m:
                    if m & 1:
                        e += col[j]
                        cnt += 1
                    m >>= 1
                    j += 1
                if e:
                    f = Fraction(e * e, len(Ai) * cnt)
                    if f > best:
                        best = f
        check(best == (2 * (n - 1)) ** k, f"max phi {n},{k}")
        print(f"  n={n} k={k}: |zeros|={len(Z)} |ones|={len(O)} max phi = {best}; (2(n-1))^k = {(2*(n-1))**k}")


# ---------- Part C
def partC():
    print()
    print("Part C: the binary-digit formula of Prop. 2.5")
    # formula as nested tuples: ('v', i) | ('and', f, g) | ('or', f, g)
    def balanced(op, items):
        if len(items) == 1:
            return items[0]
        h = (len(items) + 1) // 2
        return (op, balanced(op, items[:h]), balanced(op, items[h:]))

    def depth(f):
        return 0 if f[0] == 'v' else 1 + max(depth(f[1]), depth(f[2]))

    def leaves(f):
        return 1 if f[0] == 'v' else leaves(f[1]) + leaves(f[2])

    def ev(f, x):
        if f[0] == 'v':
            return (x >> f[1]) & 1
        a, b = ev(f[1], x), ev(f[2], x)
        return (a & b) if f[0] == 'and' else (a | b)

    for b in range(1, 5):
        n = 2 ** b
        terms = []
        for r in range(b):
            zero = [('v', i) for i in range(n) if not (i >> r) & 1]
            one = [('v', i) for i in range(n) if (i >> r) & 1]
            terms.append(('and', balanced('or', zero), balanced('or', one)))
        F = balanced('or', terms)
        good = all(ev(F, x) == (1 if bin(x).count('1') >= 2 else 0) for x in range(1 << n))
        check(good, f"formula b={b}")
        check(depth(F) == b + clog(b), f"depth b={b}")
        print(f"  b={b} n={n}: computes T_2^n on all inputs: {good}; depth {depth(F)} = b+ceil(log b) = {b + clog(b)}; leaves {leaves(F)} = nb = {n*b}")


# ---------- Part D
def size_dp(nv, target, smax):
    full = (1 << (1 << nv)) - 1
    lits = []
    for i in range(nv):
        t = 0
        for x in range(1 << nv):
            if (x >> i) & 1:
                t |= 1 << x
        lits += [t, full ^ t]
    layers = {1: set(lits)}
    seen = set(lits)
    if target in seen:
        return 1
    for s in range(2, smax + 1):
        new = set()
        for i in range(1, s // 2 + 1):
            for g in layers[i]:
                for h in layers[s - i]:
                    for f in (g | h, g & h):
                        if f not in seen:
                            new.add(f)
        seen |= new
        layers[s] = new
        if target in new:
            return s
    return None


def partD():
    print()
    print("Part D: exact L(T_2^n) by size DP")
    for n, smax in [(3, 6), (4, 8)]:
        t = 0
        for x in range(1 << n):
            if bin(x).count('1') >= 2:
                t |= 1 << x
        L = size_dp(n, t, smax)
        check(L is not None and L >= n * math.log2(n), f"L(T_2^{n})")
        print(f"  n={n}: L = {L}; n log2 n = {n*math.log2(n):.4f}; ceil = {clog(n**n)}")


# ---------- Part E
def partE():
    print()
    print("Part E: arithmetic")
    # thresholds: least k >= 1 with 2(n-1)^k <= n^k, i.e. ceil(k log 2(n-1)) < kb + k
    thr = {}
    for b in range(1, 9):
        n = 2 ** b
        k = 1
        while 2 * (n - 1) ** k > n ** k:
            k += 1
        thr[b] = k
    print("  thresholds b=1..8:", [thr[b] for b in range(1, 9)])
    check([thr[b] for b in range(2, 9)] == [3, 6, 11, 22, 45, 89, 178], "thresholds of section 3.3")
    # the ceiling identity and the kb+k criterion, exact
    for b in range(1, 9):
        n = 2 ** b
        for k in range(1, 400):
            lhs = clog((2 * (n - 1)) ** k)
            # floor(k log(n/(n-1))) = largest t with 2^t (n-1)^k <= n^k
            t = 0
            while 2 ** (t + 1) * (n - 1) ** k <= n ** k:
                t += 1
            check(lhs == k * b + k - t, f"identity b={b} k={k}")
            check((lhs == k * b + k) == (2 * (n - 1) ** k > n ** k), f"criterion b={b} k={k}")
            if 2 * k <= n - 1:
                check(lhs == k * b + k, f"seed range b={b} k={k}")
    # Cor 2.4 chain and Prop 5.1 <= K-12 upper bounds (Thm 27 for 2^b; Thm 6.1 general)
    for n in range(2, 65):
        L1 = clog(n ** n)  # ceil(n log n)
        bp = clog(n)       # ceil(log n)
        for k in range(1, 41):
            la = clog(n ** (k - 1) * L1)
            check(la >= math.ceil(k * math.log2(n) + math.log2(math.log2(n)) - 1e-9), f"cor 2.4 chain n={n} k={k}")
            lb = clog((2 * (n - 1)) ** k)
            low = max(la, lb)
            up61 = k * bp + 6 * k + clog(bp) + 1 if bp >= 1 else None
            check(low <= up61, f"lower > Thm 6.1 upper n={n} k={k}")
            if n & (n - 1) == 0:
                b = bp
                check(la == k * b + clog(b), f"(a) form b={b} k={k}")
    # section 5: which term wins
    for b in (8, 16):
        n = 2 ** b
        row = []
        for k in range(1, 8):
            a_ = k * b + clog(b)
            b_ = clog((2 * (n - 1)) ** k)
            row.append('a' if a_ > b_ else ('tie' if a_ == b_ else 'b'))
        print(f"  b={b}: winner for k=1..7: {row}")
    # section 6 table against K-15 values typed here (tables 3.2 and 4.4)
    K15 = {  # n: (L exact or None, L upper, D exact)
        2: (2, 2, 1), 3: (5, 5, 3), 4: (8, 8, 3), 5: (12, 12, 4),
        6: (None, 16, 4), 7: (None, 20, 5), 8: (None, 24, 5)}
    for n, (Lx, Lu, Dx) in K15.items():
        L1 = clog(n ** n)
        check(L1 <= Lu and 2 * (n - 1) <= Lu, f"k=1 L bounds vs K-15 n={n}")
        check(clog(L1) <= Dx and clog(2 * (n - 1)) <= Dx, f"k=1 D bounds vs K-15 n={n}")
        print(f"  n={n} k=1: (a) L>={L1} D>={clog(L1)}; (b) L>={2*(n-1)} D>={clog(2*(n-1))}; K-15 L={Lx} (upper {Lu}) D={Dx}")
    for n, Lx, Lu, Dlo, Dup in [(3, 5, 25, 4, 6), (4, 8, 64, 6, 6)]:
        la = n * Lx
        lb = (2 * (n - 1)) ** 2
        check(max(la, lb) <= Lu and max(clog(la), clog(lb)) <= Dup, f"k=2 n={n}")
        print(f"  n={n} k=2: (a) L>={la} D>={clog(la)}; (b) L>={lb} D>={clog(lb)}; K-15 L<={Lu}, D in [{Dlo},{Dup}]")


if __name__ == "__main__":
    partA()
    partB()
    partC()
    partD()
    partE()
    print()
    print("ALL OK" if OK else "SOME CHECK FAILED")
    sys.exit(0 if OK else 1)
