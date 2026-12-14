"""K-33, round 1 of the game (move sheet notes/k/game/G1-refuter.md).

Checks on small cases, pure Python, no external package.

Part A (GO-4, the reading of N54, claim 4). Kernel h_m(y) = y_1 XOR AND(y_2..y_m).
  Formula F_m = (y_1 AND notA) OR (not y_1 AND A), A = AND-tree of y_2..y_m,
  notA = OR-tree of the negated literals. Composed formula Phi = F o F (every leaf y_i
  of the outer copy replaced by a copy of F on row i, every leaf not y_i by the dual).
  For every row context of row 1 (an assignment of rows 2..m): restrict, simplify,
  record the set of kept leaves (non-constant leaves after simplification).
  Checks: Phi computes h o h on all inputs; leaf count 4 m^2; every context is live and
  keeps exactly 2m leaves of row 1, half of the 4m leaves of row 1; the kept sets are
  exactly two, and they are disjoint.
Part B (GO-4, contrast). maj_3 with F = (y1 & (y2 | y3)) | (y2 & y3); composed formula,
  all live contexts of each row; number of distinct kept sets per row.
Part C (GO-6 = N36, claims 4 and 5). Claim 5: for b = 2, 3 and every beta on b bits,
  beta<>beta = beta o diag (as functions of a b x b matrix) iff beta is constant or a
  projection. Claim 4: the positions read by the diagonal recursion are c(n-1)/(b-1).
"""
import itertools, sys

# ---------- formulas ----------
# node: ('lit', var, neg, leaf_id) | ('and', a, b) | ('or', a, b) | ('const', v)
_leaf_counter = [0]

def lit(var, neg):
    _leaf_counter[0] += 1
    return ('lit', var, neg, _leaf_counter[0])

def tree(op, xs):
    xs = list(xs)
    while len(xs) > 1:
        ys = []
        for i in range(0, len(xs) - 1, 2):
            ys.append((op, xs[i], xs[i + 1]))
        if len(xs) % 2:
            ys.append(xs[-1])
        xs = ys
    return xs[0]

def dual(t):
    if t[0] == 'lit':
        return lit(t[1], not t[2])
    if t[0] == 'const':
        return ('const', 1 - t[1])
    return ('or' if t[0] == 'and' else 'and', dual(t[1]), dual(t[2]))

def subst(F, G_of):
    """Replace leaf y_i by G_of(i), leaf not y_i by dual(G_of(i)); fresh leaf ids."""
    if F[0] == 'lit':
        G = G_of(F[1])
        return dual(G) if F[2] else G
    if F[0] == 'const':
        return F
    return (F[0], subst(F[1], G_of), subst(F[2], G_of))

def leaves(t):
    if t[0] == 'lit':
        return [t]
    if t[0] == 'const':
        return []
    return leaves(t[1]) + leaves(t[2])

def evalf(t, x):
    if t[0] == 'lit':
        v = x[t[1]]
        return 1 - v if t[2] else v
    if t[0] == 'const':
        return t[1]
    a = evalf(t[1], x)
    if t[0] == 'and':
        return 0 if a == 0 else evalf(t[2], x)
    return 1 if a == 1 else evalf(t[2], x)

def restrict(t, asg):
    """Substitute constants for the variables in asg, simplify bottom-up."""
    if t[0] == 'lit':
        if t[1] in asg:
            v = asg[t[1]]
            return ('const', 1 - v if t[2] else v)
        return t
    if t[0] == 'const':
        return t
    a = restrict(t[1], asg)
    b = restrict(t[2], asg)
    if t[0] == 'and':
        if a == ('const', 0) or b == ('const', 0):
            return ('const', 0)
        if a == ('const', 1):
            return b
        if b == ('const', 1):
            return a
        return ('and', a, b)
    if a == ('const', 1) or b == ('const', 1):
        return ('const', 1)
    if a == ('const', 0):
        return b
    if b == ('const', 0):
        return a
    return ('or', a, b)

def kept_ids(t):
    return frozenset(l[3] for l in leaves(t))

# ---------- Part A ----------
def F_xor_and(m, var):
    """Formula for y_1 xor AND(y_2..y_m); var(i) gives the variable name of y_i (i from 0)."""
    A = tree('and', [lit(var(i), False) for i in range(1, m)])
    nA = tree('or', [lit(var(i), True) for i in range(1, m)])
    return ('or', ('and', lit(var(0), False), nA), ('and', lit(var(0), True), A))

def h_xor_and(y):
    return y[0] ^ int(all(y[1:]))

def partA(m):
    print(f"Part A, m={m}: kernel y1 xor AND(y2..y{m})")
    F = F_xor_and(m, lambda i: ('y', i))
    # F computes h on all 2^m inputs
    for y in itertools.product((0, 1), repeat=m):
        assert evalf(F, {('y', i): y[i] for i in range(m)}) == h_xor_and(y)
    LF = len(leaves(F))
    print(f"  F has {LF} leaves (2m = {2*m}); F computes h on all {2**m} inputs")
    Phi = subst(F, lambda v: F_xor_and(m, lambda j, i=v[1]: (i, j)))
    L = leaves(Phi)
    print(f"  composed formula: {len(L)} leaves (4m^2 = {4*m*m}); C = L/(m*m) <= {len(L)/(m*m)} using L(h) >= m")
    ids = set(l[3] for l in L)
    assert len(ids) == len(L)
    # correctness of Phi on all inputs, only if 2^(m^2) <= 2^16
    if m * m <= 16:
        cnt = 0
        for bits in itertools.product((0, 1), repeat=m * m):
            x = {(i, j): bits[i * m + j] for i in range(m) for j in range(m)}
            inner = [h_xor_and(bits[i * m:(i + 1) * m]) for i in range(m)]
            assert evalf(Phi, x) == h_xor_and(inner)
            cnt += 1
        print(f"  Phi = h<>h checked on all {cnt} inputs")
    row1 = [l for l in L if l[1][0] == 0]
    print(f"  leaves of row 1: {len(row1)} (4m = {4*m})")
    ncontexts = 2 ** (m * (m - 1))
    print(f"  row-1 contexts to enumerate: {ncontexts}")
    kept_sets = {}
    for bits in itertools.product((0, 1), repeat=m * (m - 1)):
        asg = {(i, j): bits[(i - 1) * m + j] for i in range(1, m) for j in range(m)}
        c = tuple(h_xor_and(bits[(i - 1) * m:i * m]) for i in range(1, m))
        # live: h depends on y1 at (y1, c) -- always, since h = y1 xor A(c)
        R = restrict(Phi, asg)
        K = kept_ids(R)
        assert all(l[1][0] == 0 for l in leaves(R)), "kept leaf outside row 1"
        assert len(K) == 2 * m, (len(K), c)
        kept_sets.setdefault(K, set()).add(int(all(c)))
    print(f"  distinct kept sets: {len(kept_sets)}; sizes {[len(K) for K in kept_sets]}; "
          f"value of A(c) per set: {[sorted(v) for v in kept_sets.values()]}")
    Ks = list(kept_sets)
    assert len(Ks) == 2 and not (Ks[0] & Ks[1])
    print("  the two kept sets are disjoint; each is half of the leaves of row 1")

# ---------- Part B ----------
def F_maj(var):
    y = lambda i, n=False: lit(var(i), n)
    return ('or', ('and', y(0), ('or', y(1), y(2))), ('and', y(1), y(2)))

def maj(y):
    return int(sum(y) >= 2)

def partB():
    print("Part B: maj3 with F = (y1 & (y2 | y3)) | (y2 & y3), composed formula")
    F = F_maj(lambda i: ('y', i))
    for y in itertools.product((0, 1), repeat=3):
        assert evalf(F, {('y', i): y[i] for i in range(3)}) == maj(y)
    Phi = subst(F, lambda v: F_maj(lambda j, i=v[1]: (i, j)))
    L = leaves(Phi)
    for bits in itertools.product((0, 1), repeat=9):
        x = {(i, j): bits[i * 3 + j] for i in range(3) for j in range(3)}
        assert evalf(Phi, x) == maj([maj(bits[3 * i:3 * i + 3]) for i in range(3)])
    print(f"  composed formula: {len(L)} leaves; Phi = maj3<>maj3 on all 512 inputs")
    for r in range(3):
        others = [i for i in range(3) if i != r]
        kept = {}
        live = 0
        for bits in itertools.product((0, 1), repeat=6):
            asg = {}
            for t, i in enumerate(others):
                for j in range(3):
                    asg[(i, j)] = bits[3 * t + j]
            c = [maj(bits[0:3]), maj(bits[3:6])]
            if c[0] == c[1]:
                continue  # maj3 does not depend on row r here
            live += 1
            R = restrict(Phi, asg)
            assert all(l[1][0] == r for l in leaves(R))
            kept.setdefault(kept_ids(R), set()).add(tuple(c))
        rowleaves = sum(1 for l in L if l[1][0] == r)
        print(f"  row {r+1}: {rowleaves} leaves; {live} live contexts; distinct kept sets: {len(kept)}; "
              f"sizes {[len(K) for K in kept]}; context values per set {[sorted(v) for v in kept.values()]}; "
              f"pairwise disjoint: {all(not (a & b) for a, b in itertools.combinations(list(kept), 2))}")

# ---------- Part C ----------
def partC():
    print("Part C: N36, claim 5 (fixed points) and claim 4 (positions)")
    for b in (2, 3):
        nfun = 2 ** (2 ** b)
        print(f"  b={b}: {nfun} functions, {2**(b*b)} matrices each")
        fixed = []
        for code in range(nfun):
            beta = lambda y, code=code: (code >> int(''.join(map(str, y)), 2)) & 1
            ok = True
            for bits in itertools.product((0, 1), repeat=b * b):
                rows = [bits[b * i:b * i + b] for i in range(b)]
                lhs = beta([beta(r) for r in rows])
                rhs = beta([rows[i][i] for i in range(b)])
                if lhs != rhs:
                    ok = False
                    break
            if ok:
                fixed.append(code)
        # constants and projections
        expect = set()
        expect.add(0); expect.add(nfun - 1)
        for i in range(b):
            code = 0
            for idx in range(2 ** b):
                y = [int(ch) for ch in format(idx, f'0{b}b')]
                if y[i]:
                    code |= 1 << idx
            expect.add(code)
        print(f"    fixed points: {len(fixed)}; constants and projections: {len(expect)}; equal sets: {set(fixed) == expect}")
        assert set(fixed) == expect
    for b in (2, 3):
        P = {b: list(range(b))}
        n = b
        for _ in range(3):
            m = n
            n = m * m
            P[n] = [p * (m + 1) for p in P[m]]
            want = [c * (n - 1) // (b - 1) for c in range(b)]
            assert all(c * (n - 1) % (b - 1) == 0 for c in range(b))
            assert P[n] == want, (b, n, P[n], want)
        print(f"  b={b}: positions c(n-1)/(b-1) confirmed for n = {sorted(P)[1:]}")

if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    for m in (3, 4):
        partA(m)
    partB()
    partC()
    print("done")
