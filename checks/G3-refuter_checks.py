"""K-33, round 3 of the game, refuter line (move sheet notes/k/game/G3-refuter.md).

Part A (reply to GA1-B; the seven orbits of K-35b, (m,n)=(2,3), f = XOR_2, D(g) >= 3,
  that the search left open). Khrapchenko's measure on pairs at distance 1, all of which
  lie in the hard family H. For sets A' in F^{-1}(1), B' in F^{-1}(0) with E the pairs at
  Hamming distance 1 between them, every protocol legal on those pairs has at least
  |E|^2/(|A'||B'|) leaves (annex, Lemma 1.1). Search over the product sets
  A' = U1 x V0 u U0 x V1, B' = U0 x V0 u U1 x V1 (U1, V1 in g^{-1}(1); U0, V0 in g^{-1}(0)),
  then a local search over arbitrary A', B'. The best sets are rechecked by explicit
  enumeration (F values, distance 1, membership in H).
Part B (item R3-1). The binary-search protocol of GA-2 for AND_m <> AND_n, and its k-level
  form for AND_b^{<>k} with messages that see the node inputs on one root-to-leaf path.
  Checks: depth ceil(log2(cells)); every answer is a cell with Y = 0 (Alice holds all
  ones); every query is evaluated from the allowed data only (b and one row; the node
  inputs on one path).
"""
import itertools, math, random

random.seed(314159)

# ---------- Part A ----------
N3 = 3
def bits(v, n):
    return tuple((v >> j) & 1 for j in range(n))

def gval(g, x):
    return (g >> sum(b << j for j, b in enumerate(x))) & 1

def cube_edges(S, T):
    e = 0
    for s in S:
        for j in range(N3):
            t = tuple(s[k] ^ (1 if k == j else 0) for k in range(N3))
            if t in T:
                e += 1
    return e

def subsets(lst):
    for r in range(len(lst) + 1):
        for c in itertools.combinations(lst, r):
            yield frozenset(c)

def product_best(g):
    pts = [bits(v, N3) for v in range(8)]
    ones = [x for x in pts if gval(g, x)]
    zeros = [x for x in pts if not gval(g, x)]
    rowchoices = []
    for U1 in subsets(ones):
        for U0 in subsets(zeros):
            rowchoices.append((U1, U0, cube_edges(U1, U0)))
    best = (0, None)
    for (U1, U0, eU) in rowchoices:
        for (V1, V0, eV) in rowchoices:
            A = len(U1) * len(V0) + len(U0) * len(V1)
            B = len(U0) * len(V0) + len(U1) * len(V1)
            if A == 0 or B == 0:
                continue
            E = eU * (len(V0) + len(V1)) + eV * (len(U0) + len(U1))
            K = E * E / (A * B)
            if K > best[0]:
                best = (K, (U1, U0, V1, V0))
    return best

def F_of(g):
    # f = XOR_2 on the two rows; a matrix is a pair of rows (x0, x1)
    return lambda X: gval(g, X[0]) ^ gval(g, X[1])

def explicit_K(g, Aset, Bset):
    F = F_of(g)
    E = 0
    for X in Aset:
        assert F(X) == 1
        for r in range(2):
            for j in range(N3):
                row = tuple(X[r][k] ^ (1 if k == j else 0) for k in range(N3))
                Y = (row, X[1]) if r == 0 else (X[0], row)
                if Y in Bset:
                    assert F(Y) == 0
                    # membership in H: rows with equal inner values are equal
                    for i in range(2):
                        if gval(g, X[i]) == gval(g, Y[i]):
                            assert X[i] == Y[i]
                    E += 1
    return E, E * E / (len(Aset) * len(Bset))

def local_search(g, A0, B0, rounds=4000):
    F = F_of(g)
    pts = [bits(v, N3) for v in range(8)]
    allA = [(x, y) for x in pts for y in pts if F((x, y)) == 1]
    allB = [(x, y) for x in pts for y in pts if F((x, y)) == 0]
    A, B = set(A0), set(B0)
    cur = explicit_K(g, A, B)[1]
    for _ in range(rounds):
        side = random.random() < 0.5
        el = random.choice(allA if side else allB)
        S = A if side else B
        if el in S:
            if len(S) == 1:
                continue
            S.remove(el)
        else:
            S.add(el)
        new = explicit_K(g, A, B)[1]
        if new >= cur:
            cur = new
        else:
            if el in S:
                S.remove(el)
            else:
                S.add(el)
    return cur

def partA():
    print("Part A: the seven open orbits of K-35b at (m,n)=(2,3), f = XOR_2")
    orbits = [(48, 6, 3), (51, 22, 4), (52, 23, 3), (53, 24, 3), (54, 25, 3), (56, 30, 3), (58, 105, 4)]
    print(f"  cases: {len(orbits)} orbits; per orbit {2**8}^2 product choices and a local search of 4000 steps")
    for (orb, g, Dg) in orbits:
        K, sets = product_best(g)
        U1, U0, V1, V0 = sets
        Aset = {(u, v) for u in U1 for v in V0} | {(u, v) for u in U0 for v in V1}
        Bset = {(u, v) for u in U0 for v in V0} | {(u, v) for u in U1 for v in V1}
        E, Kx = explicit_K(g, Aset, Bset)
        assert abs(Kx - K) < 1e-9
        Kl = max(K, local_search(g, Aset, Bset))
        target = 2 + Dg  # D(f) + D(g)
        lb = math.ceil(math.log2(Kl) - 1e-12)
        verdict = "decided: no saving" if lb >= target else f"not decided (needs K > 2^{target-1} = {2**(target-1)})"
        fmt = lambda S: '{' + ','.join(''.join(map(str, x)) for x in sorted(S)) + '}'
        print(f"    sets (rows written x0x1x2): U1={fmt(U1)} U0={fmt(U0)} V1={fmt(V1)} V0={fmt(V0)}")
        print(f"  orbit {orb}, g = {g}, D(g) = {Dg}: product K = {K:.4f} (|A'|={len(Aset)}, |B'|={len(Bset)}, |E|={E}); "
              f"after local search K >= {Kl:.4f}; depth >= {lb}; D(f)+D(g) = {target}: {verdict}")

# ---------- Part B ----------
def gaa2_and_and(m, n):
    """Binary search over the cells in row-major order; Bob speaks; returns (depth, ok)."""
    cells = m * n
    depth = math.ceil(math.log2(cells)) if cells > 1 else 0
    worst = 0
    count = 0
    for v in range(2 ** cells):
        Y = [[(v >> (i * n + j)) & 1 for j in range(n)] for i in range(m)]
        b = [int(all(row)) for row in Y]
        if all(b):
            continue  # F(Y) = 1: not an input of Bob
        count += 1
        L, R = 0, cells - 1
        q = 0
        while L < R:
            p = (L + R) // 2
            ip, jp = divmod(p, n)
            # the query sees b and the row ip only
            def query(bvec, row, ip=ip, jp=jp):
                istar = bvec.index(0)
                if istar != ip:
                    return int(istar < ip)
                jstar = row.index(0)
                return int(jstar <= jp)
            bit = query(tuple(b), tuple(Y[ip]))
            q += 1
            if bit:
                R = p
            else:
                L = p + 1
        i, j = divmod(L, n)
        assert Y[i][j] == 0, (m, n, v)
        worst = max(worst, q)
    assert worst <= depth
    return worst, count

def kl_and(bb, k, samples):
    """k levels of AND_bb; leaves in lexicographic order; Bob's target is the
    lexicographically least path through first zero children."""
    nleaves = bb ** k
    depth = math.ceil(math.log2(nleaves))
    worst = 0
    for _ in range(samples):
        x = [random.randint(0, 1) if random.random() < 0.9 else 0 for _ in range(nleaves)]
        if all(x):
            x[random.randrange(nleaves)] = 0
        # node values bottom-up: vals[level][index]; level 0 = leaves
        vals = [x]
        for lev in range(k):
            prev = vals[-1]
            vals.append([int(all(prev[i * bb:(i + 1) * bb])) for i in range(len(prev) // bb)])
        # z_v (the input vector of node v at height h, index t) = vals[h-1][t*bb:(t+1)*bb]
        def z(height, idx):
            return tuple(vals[height - 1][idx * bb:(idx + 1) * bb])
        def query(p):
            # digits of p (most significant first), and the data on p's path only
            digits = [(p // bb ** (k - 1 - l)) % bb for l in range(k)]
            idx = 0
            for l in range(k):
                zv = z(k - l, idx)          # the node on p's path at depth l
                t = zv.index(0)             # first child with value 0
                if t != digits[l]:
                    return int(t < digits[l])
                idx = idx * bb + digits[l]
            return 1
        L, R = 0, nleaves - 1
        q = 0
        while L < R:
            p = (L + R) // 2
            if query(p):
                R = p
            else:
                L = p + 1
            q += 1
        assert x[L] == 0
        worst = max(worst, q)
    assert worst <= depth
    return worst, depth

def partB():
    print("Part B: item R3-1, binary search with one-row (one-path) messages")
    for (m, n) in [(2, 2), (3, 2), (2, 3), (3, 3), (3, 5), (5, 3), (3, 6), (4, 4)]:
        worst, count = gaa2_and_and(m, n)
        Df, Dg = math.ceil(math.log2(m)), math.ceil(math.log2(n))
        print(f"  AND_{m} <> AND_{n}: all {count} inputs of Bob; depth used {worst} = ceil(log2 {m*n}); "
              f"D(f)+D(g) = {Df+Dg}; saving {Df+Dg-worst}")
    for (bb, k, s) in [(3, 2, 3000), (3, 3, 3000), (3, 5, 2000), (3, 8, 500), (5, 3, 500)]:
        worst, depth = kl_and(bb, k, s)
        Dh = math.ceil(math.log2(bb))
        print(f"  AND_{bb}^(<>{k}): {s} random inputs of Bob; depth used {worst} <= {depth} = ceil({k} log2 {bb}); "
              f"k*D(h) = {k*Dh}; saving {k*Dh-depth}")

if __name__ == '__main__':
    partA()
    partB()
    print("done")
