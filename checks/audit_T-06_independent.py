"""Audit of T-06 (first audit): independent checks of the finite claims of
notes/t/T-06-table-beyond-F2.md.  Written without reusing the builder's code.

Run:  python3 -I checks/audit_T-06_independent.py > checks/audit_T-06_independent.log

X1  Lemma A and Lemma B, exhaustively on small shapes over Z_4, Z_8, Z_9, and
    Lemma A for non-cyclic G (Z_2xZ_2, Z_2xZ_4, Z_6, Z_3xZ_9) with integer
    matrices.  Also: for square A, ker A and coker A are isomorphic groups
    (Smith-form claim of note 2.2).
X2  Proposition R2: a digit-by-digit solver written here from scratch (it
    lifts a solution mod p^i to mod p^(i+1) by solving one F_p system with the
    matrix A mod p) against brute force over Z_4, Z_8, Z_16, Z_9, Z_27, Z_25.
    Plus the "why trivial kernel matters" remark: an example where the
    stage-0 choice matters when ker(A mod p) != 0.
X3  Proposition T2: F_2-system S -> T(S).  Fixed ring Z_{2^k}: exhaustive on
    small A.  Fixed group G with an element g of order 2 and the 0/1 helper
    encoding of 2x_j = 0 (x_j+w_j=0, x'_j+w_j=0, x_j+x'_j=0): solvability
    equivalence and |ker T(S)| = |ker_F2 A|^r with r = rank of G[2].
X4  Proposition T: H^1 = Z_m^E / <zero-sum vectors on stars>, computed
    directly (not via the boundary map) for several connected graphs and
    m = 4, 8; |H^1| = m and the sum map is an isomorphism; |ker delta|.
X5  Lichter's CFI structures over Z_{2^q} (L, Sec. 5, relations I_{x,y},
    C_{x,y}, E_{e,c} as labelled binary relations): brute-force isomorphism
    classes over K3 (q = 2, 3) and K4 and C4 (q = 2, sampled twists).
    Checks the classification "iso iff sum g = sum f" and the sign
    convention used in note 4.2.
X6  The system (E1)-(E4) of Graedel-Pakusa Lemma 18 / Pakusa thesis
    Lemma 4.36 for CFI_q(G,d) over F_q: kernel size and solvability iff
    sum d = z.  Decides whether those instances lie in row 3 (needed by
    note 4.6).
X7  Row 4 examples over groups: x_1+...+x_p = g with g not in pG.
X8  Fixed G of squarefree exponent (Z_2xZ_2, Z_6, Z_3xZ_3, Z_2xZ_3xZ_5... small):
    solvability over G of 0/1 systems equals solvability of the projected
    systems over the prime fields (support for the defect on the cell
    "Other fixed G: [O]" of note table 3.4, row 3).
Seeds fixed.  Pure Python.
"""
import itertools
import random

random.seed(7122026)
OUT = []


def say(*a):
    print(*a)


# ---------------------------------------------------------------- groups
# A finite abelian group is given by its invariant list (m_1,...,m_t):
# elements are tuples, addition componentwise mod m_i.

def g_elems(G):
    return list(itertools.product(*[range(m) for m in G]))


def g_add(G, a, b):
    return tuple((x + y) % m for x, y, m in zip(a, b, G))


def g_zero(G):
    return tuple(0 for _ in G)


def g_smul(G, n, a):
    return tuple((n * x) % m for x, m in zip(a, G))


def apply_int_matrix(G, A, xs):
    """A integer matrix (rows), xs list of group elements; returns list."""
    out = []
    for row in A:
        acc = g_zero(G)
        for c, x in zip(row, xs):
            if c:
                acc = g_add(G, acc, g_smul(G, c, x))
        out.append(acc)
    return out


def kernel_group(G, A, ncols):
    E = g_elems(G)
    z = [g_zero(G)] * len(A)
    return [xs for xs in itertools.product(E, repeat=ncols)
            if apply_int_matrix(G, A, list(xs)) == z]


def image_set(G, A, ncols):
    E = g_elems(G)
    return {tuple(apply_int_matrix(G, A, list(xs))) for xs in itertools.product(E, repeat=ncols)}


def fp_rank(M, p):
    M = [[v % p for v in row] for row in M]
    r = 0
    if not M:
        return 0
    nc = len(M[0])
    for c in range(nc):
        piv = None
        for i in range(r, len(M)):
            if M[i][c]:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [(v * inv) % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r


def fp_injective(A, ncols, p):
    return fp_rank(A, p) == ncols


def primes_of(n):
    ps, d = [], 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ps.append(n)
    return ps


def group_invariants(elements, add, zero):
    """Elementary divisors (as sorted list of prime powers) of a finite
    abelian group given by its element list; brute force via counting
    |{x : n x = 0}| for prime powers n."""
    N = len(elements)
    def mult(n, x):
        acc = zero
        for _ in range(n):
            acc = add(acc, x)
        return acc
    inv = []
    for p in primes_of(N) if N > 1 else []:
        # number of cyclic factors of order >= p^i is log_p(|G[p^i]|/|G[p^(i-1)]|)
        counts = []
        i = 1
        prev = 1
        while True:
            c = sum(1 for x in elements if mult(p ** i, x) == zero)
            if c == prev:
                break
            k = 0
            t = c // prev
            while t > 1:
                t //= p
                k += 1
            counts.append(k)
            prev = c
            i += 1
        # counts[i-1] = number of factors of order >= p^i
        counts.append(0)
        for i in range(len(counts) - 1):
            for _ in range(counts[i] - counts[i + 1]):
                inv.append(p ** (i + 1))
    return sorted(inv)


# ---------------------------------------------------------------- X1
def x1():
    say("X1: Lemma A, Lemma B, and ker ~ coker for square matrices")
    ok = True
    # cyclic rings, exhaustive shapes
    tot = agreeA = agreeB = iso_ok = iso_tot = 0
    for m, shapes in [(4, [(1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2)]),
                      (8, [(1, 2), (2, 1), (2, 2)]),
                      (9, [(1, 2), (2, 1), (2, 2)])]:
        p = primes_of(m)[0]
        G = (m,)
        for (r, c) in shapes:
            for entries in itertools.product(range(m), repeat=r * c):
                A = [list(entries[i * c:(i + 1) * c]) for i in range(r)]
                ker = kernel_group(G, A, c)
                img = image_set(G, A, c)
                kA = (len(ker) == 1)
                kAbar = fp_injective(A, c, p)
                tot += 1
                agreeA += (kA == kAbar)
                coker = m ** r // len(img)
                agreeB += (len(ker) * m ** r == coker * m ** c)
                if r == c and (m == 4 or (m == 9 and random.random() < 0.08)):
                    iso_tot += 1
                    # ker as group
                    kinv = group_invariants(ker, lambda a, b: tuple(((x[0] + y[0]) % m,) for x, y in zip(a, b)),
                                            tuple((0,) for _ in range(c)))
                    # coker as group: cosets of img in Z_m^r
                    imgs = {tuple(e[0] for e in w) for w in img}
                    allv = list(itertools.product(range(m), repeat=r))
                    rep = {}
                    reps = []
                    for v in allv:
                        if v in rep:
                            continue
                        cls = frozenset(tuple((vi + wi) % m for vi, wi in zip(v, w)) for w in imgs)
                        for u in cls:
                            rep[u] = len(reps)
                        reps.append(v)
                    def cadd(i, j):
                        v = tuple((a + b) % m for a, b in zip(reps[i], reps[j]))
                        return rep[v]
                    cinv = group_invariants(list(range(len(reps))), cadd, rep[tuple([0] * r)])
                    iso_ok += (kinv == cinv)
    say(f"   cyclic rings: Lemma A agrees {agreeA}/{tot}; Lemma B holds {agreeB}/{tot}; "
        f"square: ker ~ coker as groups {iso_ok}/{iso_tot}")
    ok &= (agreeA == tot and agreeB == tot and iso_ok == iso_tot)
    # non-cyclic groups, integer matrices, Lemma A in the G-form
    tot = agree = 0
    for G in [(2, 2), (2, 4), (6,), (3, 9)]:
        order = 1
        for mm in G:
            order *= mm
        ps = primes_of(order)
        coef = range(-2, 4)
        for (r, c) in [(1, 1), (2, 1), (1, 2), (2, 2)]:
            if len(g_elems(G)) ** c > 800:
                continue
            for entries in itertools.product(coef, repeat=r * c):
                A = [list(entries[i * c:(i + 1) * c]) for i in range(r)]
                kG = (len(kernel_group(G, A, c)) == 1)
                kbar = all(fp_injective(A, c, p) for p in ps)
                tot += 1
                agree += (kG == kbar)
    say(f"   non-cyclic G (Z2xZ2, Z2xZ4, Z6, Z3xZ9), integer A: Lemma A agrees {agree}/{tot}")
    ok &= (agree == tot)
    return ok


# ---------------------------------------------------------------- X2
def solve_fp_all(A, b, p):
    """All solutions of A x = b over F_p (brute force over small sizes)."""
    c = len(A[0])
    return [x for x in itertools.product(range(p), repeat=c)
            if all(sum(a * xi for a, xi in zip(row, x)) % p == bi % p for row, bi in zip(A, b))]


def lift_solver(A, b, p, k):
    """Solve A x = b over Z_{p^k} by lifting: x mod p^i known, write
    x = x_i + p^i y, need A y = (b - A x_i)/p^i mod p.  Uses solve_fp_all and
    requires a unique F_p solution at each stage (trivial kernel)."""
    m = p ** k
    c = len(A[0])
    x = [0] * c
    for i in range(k):
        mod_hi = p ** (i + 1)
        resid = [(bi - sum(a * xj for a, xj in zip(row, x))) % mod_hi for row, bi in zip(A, b)]
        if any(r % (p ** i) for r in resid):
            raise AssertionError("lifting invariant broken")
        rhs = [(r // (p ** i)) % p for r in resid]
        sols = solve_fp_all(A, rhs, p)
        if len(sols) > 1:
            raise AssertionError("kernel mod p not trivial")
        if not sols:
            return None
        y = sols[0]
        x = [(xj + (p ** i) * yj) % m for xj, yj in zip(x, y)]
    return tuple(x)


def x2():
    say("X2: Proposition R2 (digit lifting) against brute force")
    ok = True
    tot = agree = solv = 0
    for (p, k) in [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (5, 2)]:
        m = p ** k
        done = 0
        while done < 80:
            c = random.choice([1, 2]) if m > 9 else random.choice([1, 2, 3])
            if m ** c > 1000:
                c = 1 if m ** 2 > 1000 else 2
            r = random.randint(c, c + 2)
            A = [[random.randrange(m) for _ in range(c)] for _ in range(r)]
            if not fp_injective(A, c, p):
                continue
            done += 1
            if random.random() < 0.5:
                x0 = [random.randrange(m) for _ in range(c)]
                b = [sum(a * xi for a, xi in zip(row, x0)) % m for row in A]
            else:
                b = [random.randrange(m) for _ in range(r)]
            brute = [x for x in itertools.product(range(m), repeat=c)
                     if all(sum(a * xi for a, xi in zip(row, x)) % m == bi for row, bi in zip(A, b))]
            got = lift_solver(A, b, p, k)
            tot += 1
            if got is None:
                agree += (brute == [])
            else:
                solv += 1
                agree += (brute == [got])
    say(f"   agreement {agree}/{tot} ({solv} solvable) over Z_4,Z_8,Z_16,Z_9,Z_27,Z_25")
    ok &= (agree == tot)
    # the remark: with ker(A mod p) != 0, stage-0 solutions differ in liftability
    A = [[2, 0], [0, 1]]   # over Z_4: A mod 2 = diag(0,1), kernel (1,0)
    b = [2, 1]
    st0 = solve_fp_all(A, [v % 2 for v in b], 2)
    lift = {s: any(all(sum(a * xi for a, xi in zip(row, x)) % 4 == bi for row, bi in zip(A, b))
                   for x in itertools.product(range(4), repeat=2) if tuple(v % 2 for v in x) == s)
            for s in st0}
    say(f"   remark check, A=[[2,0],[0,1]], b=(2,1) over Z_4: stage-0 solutions {st0}; liftable {lift}")
    # here every stage-0 solution lifts; find one where it matters
    found = None
    for entries in itertools.product(range(4), repeat=4):
        A = [list(entries[0:2]), list(entries[2:4])]
        if fp_injective(A, 2, 2):
            continue
        for b in itertools.product(range(4), repeat=2):
            st0 = solve_fp_all(A, [v % 2 for v in b], 2)
            if len(st0) < 2:
                continue
            lifts = [any(all(sum(a * xi for a, xi in zip(row, x)) % 4 == bi for row, bi in zip(A, b))
                         for x in itertools.product(range(4), repeat=2) if tuple(v % 2 for v in x) == s)
                     for s in st0]
            if any(lifts) and not all(lifts):
                found = (A, b, st0, lifts)
                break
        if found:
            break
    say(f"   an instance where the stage-0 choice matters: {found}")
    ok &= found is not None
    return ok


# ---------------------------------------------------------------- X3
def x3():
    say("X3: Proposition T2 (embedding F_2 -> Z_{2^k} and -> G with an element of order 2)")
    ok = True
    # fixed ring, exhaustive over A in {0,1}^{r x c}, r<=3, c<=2, all b
    tot = good = 0
    for k in [2, 3]:
        m = 2 ** k
        for (r, c) in [(1, 1), (2, 1), (2, 2), (3, 2)]:
            for entries in itertools.product(range(2), repeat=r * c):
                A = [list(entries[i * c:(i + 1) * c]) for i in range(r)]
                kerF2 = len(solve_fp_all(A, [0] * r, 2))
                for b in itertools.product(range(2), repeat=r):
                    solF2 = solve_fp_all(A, list(b), 2)
                    L = A + [[2 if j == jj else 0 for jj in range(c)] for j in range(c)]
                    rhs = [(2 ** (k - 1)) * bi for bi in b] + [0] * c
                    sols = [x for x in itertools.product(range(m), repeat=c)
                            if all(sum(a * xi for a, xi in zip(row, x)) % m == bi % m for row, bi in zip(L, rhs))]
                    kerT = [x for x in itertools.product(range(m), repeat=c)
                            if all(sum(a * xi for a, xi in zip(row, x)) % m == 0 for row in L)]
                    mapped = sorted(tuple((2 ** (k - 1)) * v for v in s) for s in solF2)
                    tot += 1
                    good += (sorted(sols) == mapped and len(kerT) == kerF2)
    say(f"   fixed ring Z_4, Z_8: solution sets and kernels correspond {good}/{tot}")
    ok &= (good == tot)
    # fixed group G with helper variables; variables: x_j, x'_j, w_j per j
    tot = good = 0
    for G, g in [((2, 2), (1, 0)), ((2, 2), (1, 1)), ((2, 4), (0, 2)), ((6,), (3,)), ((2, 4), (1, 2))]:
        E = g_elems(G)
        r2 = 0
        n2 = sum(1 for x in E if g_add(G, x, x) == g_zero(G))
        while 2 ** r2 < n2:
            r2 += 1
        for (r, c) in [(1, 1), (2, 1), (2, 2)]:
            if len(E) ** (3 * c) > 5000:
                continue
            for entries in itertools.product(range(2), repeat=r * c):
                A = [list(entries[i * c:(i + 1) * c]) for i in range(r)]
                kerF2 = len(solve_fp_all(A, [0] * r, 2))
                for b in itertools.product(range(2), repeat=r):
                    solvF2 = len(solve_fp_all(A, list(b), 2)) > 0
                    # variables order: x_0..x_{c-1}, x'_0.., w_0..
                    n = 3 * c
                    rows, rhs = [], []
                    for i in range(r):
                        rows.append(A[i] + [0] * (2 * c))
                        rhs.append(g if b[i] else g_zero(G))
                    for j in range(c):
                        e1 = [0] * n; e1[j] = 1; e1[2 * c + j] = 1
                        e2 = [0] * n; e2[c + j] = 1; e2[2 * c + j] = 1
                        e3 = [0] * n; e3[j] = 1; e3[c + j] = 1
                        rows += [e1, e2, e3]
                        rhs += [g_zero(G)] * 3
                    sols = 0
                    kers = 0
                    zero = [g_zero(G)] * len(rows)
                    for xs in itertools.product(E, repeat=n):
                        v = apply_int_matrix(G, rows, list(xs))
                        if v == rhs:
                            sols += 1
                        if v == zero:
                            kers += 1
                    tot += 1
                    good += ((sols > 0) == solvF2 and kers == kerF2 ** r2)
    say(f"   groups Z2xZ2, Z2xZ4, Z6 with 0/1 helper encoding: solvability and |ker| = |ker_F2|^r correspond {good}/{tot}")
    ok &= (good == tot)
    return ok


# ---------------------------------------------------------------- X4
def smith_count_quotient(gens, n, m):
    """|Z_m^n / <gens>| by brute-force closure (small n, m)."""
    span = {tuple([0] * n)}
    frontier = list(span)
    while frontier:
        new = []
        for v in frontier:
            for g in gens:
                w = tuple((a + b) % m for a, b in zip(v, g))
                if w not in span:
                    span.add(w)
                    new.append(w)
        frontier = new
    return span


def x4():
    say("X4: Proposition T, H^1 = Z_m^E / <zero-sum vectors on stars>, computed directly")
    ok = True
    graphs = {
        "path P3": [(0, 1), (1, 2)],
        "K3": [(0, 1), (1, 2), (0, 2)],
        "C4": [(0, 1), (1, 2), (2, 3), (3, 0)],
        "K4": [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
        "K1,3": [(0, 1), (0, 2), (0, 3)],
    }
    for name, E in graphs.items():
        V = sorted({v for e in E for v in e})
        for m in [4, 8]:
            if m ** len(E) > 300000:
                continue
            gens = []
            for x in V:
                star = [i for i, e in enumerate(E) if x in e]
                for a, b in itertools.combinations(star, 2):
                    v = [0] * len(E); v[a] = 1; v[b] = m - 1
                    gens.append(tuple(v))
                # also a full set of zero-sum generators (redundant)
            span = smith_count_quotient(gens, len(E), m)
            # all zero-sum vectors supported on a star are in span; check sum map kills span
            kills = all(sum(v) % m == 0 for v in span)
            # direct count of the group generated by ALL zero-sum star vectors
            allgens = []
            for x in V:
                star = [i for i, e in enumerate(E) if x in e]
                for vals in itertools.product(range(m), repeat=len(star)):
                    if sum(vals) % m == 0:
                        v = [0] * len(E)
                        for i, t in zip(star, vals):
                            v[i] = t
                        allgens.append(tuple(v))
            span2 = smith_count_quotient(allgens, len(E), m)
            h1 = m ** len(E) // len(span2)
            # ker delta: tuples (c_x) of zero-sum star vectors with sum over x = 0
            # |ker delta| = |domain| / |image|
            dom = 1
            for x in V:
                deg = sum(1 for e in E if x in e)
                dom *= m ** (deg - 1)
            kerd = dom // len(span2)
            cyc = len(E) - len(V) + 1
            line_ok = (h1 == m and kills and span == span2 and kerd == m ** cyc)
            say(f"   {name} over Z_{m}: |H^1| = {h1}; sum map kills span: {kills}; "
                f"pair differences span all: {span == span2}; |ker delta| = {kerd} = m^{cyc}: {kerd == m ** cyc}")
            ok &= line_ok
    return ok


# ---------------------------------------------------------------- X5
def lichter_cfi(V, E, q, g, signed=False):
    """Lichter's CFI_{2^q}(G,g), relations as labelled binary relations.
    Vertices: (x, abar) with abar a dict over N(x) as tuple in order of N(x).
    signed=True is a NEGATIVE CONTROL with the wrong convention
    abar(y) - bbar(x) = c on edges (not Lichter's)."""
    m = 2 ** q
    N = {x: sorted([y for e in E for y in e if x in e and y != x]) for x in V}
    verts = []
    for x in V:
        for t in itertools.product(range(m), repeat=len(N[x])):
            if sum(t) % m == 0:
                verts.append((x, t))
    idx = {v: i for i, v in enumerate(verts)}
    rel = {}
    def add(label, a, b):
        rel.setdefault(label, set()).add((a, b))
    for (x, t) in verts:
        for (x2, t2) in verts:
            if x2 != x:
                continue
            for k, y in enumerate(N[x]):
                if t[k] == t2[k]:
                    add(("I", x, y), idx[(x, t)], idx[(x2, t2)])
                if (t[k] + 1) % m == t2[k]:
                    add(("C", x, y), idx[(x, t)], idx[(x2, t2)])
    for ei, (x, y) in enumerate(E):
        for (xa, ta) in verts:
            if xa != x:
                continue
            for (yb, tb) in verts:
                if yb != y:
                    continue
                if signed:
                    s = (ta[N[x].index(y)] - tb[N[y].index(x)]) % m
                else:
                    s = (ta[N[x].index(y)] + tb[N[y].index(x)]) % m
                # the pair lies in E_{e,s}; L: R_{E,c} = U_e E_{e, c+g(e)}, so c = s - g(e)
                c = (s - g[ei]) % m
                add(("E", c), idx[(xa, ta)], idx[(yb, tb)])
                add(("E", c), idx[(yb, tb)], idx[(xa, ta)])
    origin = [v[0] for v in verts]
    return verts, origin, rel


def isomorphic(S1, S2):
    verts1, orig1, rel1 = S1
    verts2, orig2, rel2 = S2
    if len(verts1) != len(verts2) or set(rel1) != set(rel2):
        return False
    n = len(verts1)
    lab1, lab2 = {}, {}
    for L, pairs in rel1.items():
        for pr in pairs:
            lab1.setdefault(pr, set()).add(L)
    for L, pairs in rel2.items():
        for pr in pairs:
            lab2.setdefault(pr, set()).add(L)
    empty = set()
    order = list(range(n))
    cand = {i: [j for j in range(n) if orig2[j] == orig1[i]] for i in range(n)}
    img = [None] * n
    used = set()
    assigned = []
    def consistent(i, j):
        if lab1.get((i, i), empty) != lab2.get((j, j), empty):
            return False
        for i2 in assigned:
            j2 = img[i2]
            if lab1.get((i, i2), empty) != lab2.get((j, j2), empty):
                return False
            if lab1.get((i2, i), empty) != lab2.get((j2, j), empty):
                return False
        return True
    def bt(k):
        if k == n:
            return True
        i = order[k]
        for j in cand[i]:
            if j in used:
                continue
            if consistent(i, j):
                img[i] = j
                used.add(j)
                assigned.append(i)
                if bt(k + 1):
                    return True
                assigned.pop()
                img[i] = None
                used.discard(j)
        return False
    return bt(0)


def x5():
    say("X5: Lichter's CFI over Z_{2^q}: brute-force isomorphism classes")
    ok = True
    cases = [("K3", [0, 1, 2], [(0, 1), (1, 2), (0, 2)], 2, None),
             ("K3", [0, 1, 2], [(0, 1), (1, 2), (0, 2)], 3, 40),
             ("C4", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (0, 3)], 2, 40),
             ("K4", [0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 2, 12)]
    for name, V, E, q, sample in cases:
        m = 2 ** q
        reps = {}
        for s in range(m):
            g = [0] * len(E)
            g[0] = s
            reps[s] = lichter_cfi(V, E, q, g)
        # representatives pairwise non-isomorphic?
        distinct = all(not isomorphic(reps[s], reps[t]) for s in range(m) for t in range(s + 1, m)
                       if (name != "K4" or (s, t) in [(0, 1), (0, 2), (1, 3)]))
        allg = list(itertools.product(range(m), repeat=len(E)))
        if sample is not None:
            allg = random.sample(allg, sample)
        agree = 0
        for g in allg:
            S = lichter_cfi(V, E, q, list(g))
            s = sum(g) % m
            agree += isomorphic(S, reps[s])
        say(f"   {name}, Z_{m}: {len(allg)} twists, iso to the representative of the same sum: "
            f"{agree}/{len(allg)}; representatives of different sums non-isomorphic (pairs tested): {distinct}")
        ok &= (agree == len(allg) and distinct)
    # negative control: with the signed convention the plain sum is not the invariant
    V, E, q = [0, 1, 2], [(0, 1), (1, 2), (0, 2)], 2
    m = 4
    reps = {s: lichter_cfi(V, E, q, [s, 0, 0], signed=True) for s in range(m)}
    merged = [(s, t) for s in range(m) for t in range(s + 1, m) if isomorphic(reps[s], reps[t])]
    say(f"   negative control (wrong sign convention a(y)-b(x)=c), K3, Z_4: pairs of different sums that "
        f"become isomorphic: {merged} (expected non-empty: the test detects a sign error)")
    ok &= len(merged) > 0
    return ok


# ---------------------------------------------------------------- X6
def gp_system(V, E, q, d, z):
    """System (E1)-(E4) of GP Lemma 18 over F_q for CFI_q(G,d), G=(V,E) with
    V ordered.  Returns (rows, rhs, nvars) over F_q."""
    darts = [(u, v) for (u, v) in E] + [(v, u) for (u, v) in E]
    var = {}
    for e in darts:
        for i in range(q):
            var[("e", e, i)] = len(var)
    for v in V:
        var[("v", v)] = len(var)
    n = len(var)
    rows, rhs = [], []
    def row(coefs, b):
        r = [0] * n
        for key, c in coefs:
            r[var[key]] = (r[var[key]] + c) % q
        rows.append(r)
        rhs.append(b % q)
    for e in darts:
        for i in range(q):
            row([(("e", e, (i + 1) % q), 1), (("e", e, i), -1)], 1)            # (E1)
    for (u, v) in E:
        for i in range(q):
            row([(("e", (u, v), i), 1), (("e", (v, u), (-i) % q), 1)], 0)      # (E2)
    for v in V:
        out = [e for e in darts if e[0] == v]
        for rho in itertools.product(range(q), repeat=len(out)):
            if sum(rho) % q != d[v] % q:
                continue
            coefs = [(("v", v), 1)] + [(("e", e, rho[k]), -1) for k, e in enumerate(out)]
            row(coefs, 0)                                                      # (E3)
    row([(("v", v), 1) for v in V], z)                                         # (E4)
    return rows, rhs, n


def x6():
    say("X6: GP Lemma 18 / Pakusa Lemma 4.36 system: kernel and solvability")
    ok = True
    for name, V, E in [("K3", [0, 1, 2], [(0, 1), (1, 2), (0, 2)]),
                       ("K4", [0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])]:
        for q in [3, 5]:
            if name == "K4" and q == 5:
                continue
            d = {v: random.randrange(q) for v in V}
            res = []
            for z in range(q):
                rows, rhs, n = gp_system(V, E, q, d, z)
                rA = fp_rank(rows, q)
                rAb = fp_rank([r + [b] for r, b in zip(rows, rhs)], q)
                res.append((z, rA == rAb))
            rows, rhs, n = gp_system(V, E, q, d, 0)
            rA = fp_rank(rows, q)
            kdim = n - rA
            sd = sum(d.values()) % q
            corr = all(s == (z == sd) for z, s in res)
            coker_nonzero = len(rows) > rA
            say(f"   {name}, F_{q}: nvars {n}, rank {rA}, dim ker = {kdim} (|E| = {len(E)}); "
                f"coker non-zero: {coker_nonzero}; solvable iff z = sum d: {corr}")
            ok &= (kdim == len(E) and corr and coker_nonzero)
    return ok


# ---------------------------------------------------------------- X7
def x7():
    say("X7: row 4 examples over groups: x_1+...+x_p = g, g not in pG")
    ok = True
    for G, p, g in [((2, 4), 2, (0, 1)), ((6,), 2, (1,)), ((6,), 3, (1,)), ((9,), 3, (1,)), ((3, 3), 3, (1, 0))]:
        E = g_elems(G)
        in_pG = any(g_smul(G, p, x) == g for x in E)
        A = [[1] * p]
        img = image_set(G, A, p)
        coker_trivial = (len(img) == len(E))
        kers = len(kernel_group(G, A, p))
        const = [x for x in E if g_smul(G, p, x) == g]
        say(f"   G={G}, p={p}, g={g}: g in pG {in_pG}; coker trivial {coker_trivial}; |ker| {kers}; constant solutions {const}")
        ok &= (not in_pG and coker_trivial and kers > 1 and const == [])
    return ok


# ---------------------------------------------------------------- X8
def x8():
    say("X8: fixed G of squarefree exponent: solvability over G = solvability of prime-field projections")
    ok = True
    tot = agree = 0
    for G in [(2, 2), (6,), (3, 3), (2, 2, 3)]:
        E = g_elems(G)
        # projections: decompose element by Sylow parts and coordinates
        # for squarefree exponent each invariant m_i is squarefree; coordinate
        # x_i in Z_{m_i} splits by CRT into residues mod the primes of m_i
        comps = [(i, p) for i, mm in enumerate(G) for p in primes_of(mm)]
        for (r, c) in [(1, 2), (2, 2), (3, 2), (2, 1), (3, 1)]:
            if len(E) ** c > 2000:
                continue
            for _ in range(60):
                A = [[random.randrange(2) for _ in range(c)] for _ in range(r)]
                b = [random.choice(E) for _ in range(r)]
                solv = any(apply_int_matrix(G, A, list(xs)) == b for xs in itertools.product(E, repeat=c))
                proj = all(len(solve_fp_all(A, [bi[i] % p for bi in b], p)) > 0 for (i, p) in comps)
                tot += 1
                agree += (solv == proj)
    say(f"   Z2xZ2, Z6, Z3xZ3, Z2xZ2xZ3: agreement {agree}/{tot}")
    ok &= (agree == tot)
    return ok


if __name__ == "__main__":
    res = {}
    for f in [x1, x2, x3, x4, x5, x6, x7, x8]:
        res[f.__name__] = f()
    print("SUMMARY", res, "ALL PASS" if all(res.values()) else "SOME FAIL")
