"""Audit of H-08 (Dixon-Mortimer Section 5.2). Independent code, written by the auditor.

Part A  The exceptional groups listed in Thm 5.2A (iii) and Thm 5.2B (iii): build each,
        count its order, test parity, transitivity, primitivity, block size, index, the
        minimum r, and that it is of neither type (i) nor type (ii).
Part B  Case (ii) at r = n/2 - 1 for even n = 6, 8, 10, 12 (groups), and numerically for
        even n up to 400.
Part C  Babai 2015 Thm 8.4.2 at K = Alt_9, H = PGammaL_2(8), r = 4: every hypothesis,
        then the conclusion for every T with |T| < n/2.
Part D  Harman-Kalinov Prop 2.1.1 at N = 12, r = 5, H = Sym_6 wr Sym_2.
Part E  Complete check of Thms 5.2A and 5.2B for n = 5 and n = 6: all subgroups of S_n
        (cyclic-extension method, up to conjugacy), every r, every case.
Part F  Numerical side claims: C1 (k <= n/4), the 5.2B route to DW21 Thm 4.10.

Own permutation code throughout (tuples, BFS closure). sympy is used only as a second
count for the groups of Part B, C, D of degree >= 9.
"""
import itertools, sys, time
from math import comb, factorial

T0 = time.time()

# ---------------- permutations: p[i] is the image of i; (p*q)(i) = q(p(i)) ------------
def mul(p, q):
    return tuple(q[i] for i in p)

def ident(n):
    return tuple(range(n))

def inv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)

def cyc(n, *cycles):
    p = list(range(n))
    for c in cycles:
        for a, b in zip(c, c[1:] + c[:1]):
            p[a] = b
    return tuple(p)

def parity(p):
    seen, s = set(), 0
    for i in range(len(p)):
        if i in seen:
            continue
        j, L = i, 0
        while j not in seen:
            seen.add(j); j = p[j]; L += 1
        s += L - 1
    return s % 2

def closure(gens, n):
    e = ident(n)
    G = {e}
    frontier = [e]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = mul(x, g)
                if y not in G:
                    G.add(y); nxt.append(y)
        frontier = nxt
    return G

def orbits(gens, n):
    seen, out = set(), []
    for i in range(n):
        if i in seen:
            continue
        orb, st = {i}, [i]
        while st:
            x = st.pop()
            for g in gens:
                y = g[x]
                if y not in orb:
                    orb.add(y); st.append(y)
        seen |= orb; out.append(frozenset(orb))
    return out

def min_block(gens, n, a, b):
    # finest block system in which a, b are in one block (union-find closure)
    par = list(range(n))
    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    def union(x, y):
        x, y = f(x), f(y)
        if x != y:
            par[x] = y; return True
        return False
    union(a, b)
    changed = True
    while changed:
        changed = False
        for g in gens:
            # compatibility: x ~ y  =>  g(x) ~ g(y)
            classes = {}
            for x in range(n):
                classes.setdefault(f(x), []).append(x)
            for cl in classes.values():
                for x in cl[1:]:
                    if union(g[cl[0]], g[x]):
                        changed = True
    classes = {}
    for x in range(n):
        classes.setdefault(f(x), []).append(x)
    return sorted(len(c) for c in classes.values())

def block_sizes(gens, n):
    """For a transitive group: the set of sizes of nontrivial blocks containing 0."""
    sizes = set()
    for b in range(1, n):
        s = min_block(gens, n, 0, b)
        if s[0] < n:
            sizes.add(s[0])
    return sizes

def is_transitive(gens, n):
    return len(orbits(gens, n)) == 1

def is_primitive(gens, n):
    return is_transitive(gens, n) and not block_sizes(gens, n)

def three_cycles_alt(n, rest):
    """Generators of Alt(rest) (3-cycles (x0 x1 xi)); empty if |rest| < 3."""
    rest = sorted(rest)
    if len(rest) < 3:
        return []
    return [cyc(n, (rest[0], rest[1], x)) for x in rest[2:]]

def setwise_ok(gens, D):
    D = set(D)
    return all({g[x] for x in D} == D for g in gens)

def type_i(G, gens, n, r):
    """Is there D, |D| < r, with Alt(Omega minus D) <= G <= Sym_{D}? (G a set of perms)"""
    for d in range(r):
        for D in itertools.combinations(range(n), d):
            rest = set(range(n)) - set(D)
            if all(t in G for t in three_cycles_alt(n, rest)) and setwise_ok(gens, D):
                return D
    return None

out = []
def log(*a):
    s = " ".join(str(x) for x in a)
    print(s); out.append(s)

# ---------------- groups ----------------
def affine_line(p, mults):
    n = p
    gens = [tuple((x + 1) % p for x in range(p))]
    for a in mults:
        gens.append(tuple((a * x) % p for x in range(p)))
    return gens

def pgl2_p(p, scalings):
    """Projective line over F_p, points 0..p-1 and p = infinity.
    Generators: x->x+1, x->a x for a in scalings, x->-1/x."""
    INF = p
    def mk(f):
        return tuple(f(x) for x in range(p + 1))
    def t(x):
        return INF if x == INF else (x + 1) % p
    gens = [mk(t)]
    for a in scalings:
        gens.append(mk(lambda x, a=a: INF if x == INF else (a * x) % p))
    def s(x):
        if x == INF:
            return 0
        if x == 0:
            return INF
        return (-pow(x, p - 2, p)) % p
    gens.append(mk(s))
    return gens

def gf8_mul(a, b):
    r = 0
    for i in range(3):
        if (b >> i) & 1:
            r ^= a << i
    for i in (4, 3):
        if (r >> i) & 1:
            r ^= 0b1011 << (i - 3)
    return r

def gf8_inv(a):
    for b in range(1, 8):
        if gf8_mul(a, b) == 1:
            return b

def pgaml2_8():
    INF = 8
    def mk(f):
        return tuple(f(x) for x in range(9))
    gens = [mk(lambda x: INF if x == INF else x ^ 1),
            mk(lambda x: INF if x == INF else gf8_mul(2, x)),
            mk(lambda x: 0 if x == INF else (INF if x == 0 else gf8_inv(x))),
            mk(lambda x: INF if x == INF else gf8_mul(x, x))]
    return gens

def vec_index(v):
    return v[0] + 2 * v[1] + 4 * v[2]

def matvec(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(3)) % 2 for i in range(3))

def transvections():
    Ms = []
    for i in range(3):
        for j in range(3):
            if i != j:
                M = [[int(a == b) for b in range(3)] for a in range(3)]
                M[i][j] = 1
                Ms.append(M)
    return Ms

VECS = [tuple((x >> k) & 1 for k in range(3)) for x in range(8)]

def psl3_2():
    pts = [v for v in VECS if any(v)]
    idx = {v: i for i, v in enumerate(pts)}
    return [tuple(idx[matvec(M, v)] for v in pts) for M in transvections()]

def agl3_2():
    gens = [tuple(vec_index(matvec(M, v)) for v in VECS) for M in transvections()]
    for k in range(3):
        e = tuple(int(i == k) for i in range(3))
        gens.append(tuple(vec_index(tuple((a + b) % 2 for a, b in zip(v, e))) for v in VECS))
    return gens

def wreath_halves(m):
    n = 2 * m
    gens = [cyc(n, (0, 1)), cyc(n, tuple(range(m))),
            tuple((i + m) % n for i in range(n))]
    return gens

def s2_wr_s3():
    n = 6
    return [cyc(n, (0, 1)), cyc(n, (0, 2), (1, 3)), cyc(n, (0, 2, 4), (1, 3, 5))]

def even_part(G):
    return {g for g in G if parity(g) == 0}

def gens_of(G, n):
    """A generating list for a set G of perms (greedy)."""
    gs, H = [], {ident(n)}
    for g in sorted(G):
        if g not in H:
            gs.append(g); H = closure(gs, n)
            if len(H) == len(G):
                break
    return gs

# ---------------- Part A ----------------
log("=== Part A: the listed exceptions ===")
fact = factorial
listA = [  # (label, n, r, index in A_n, builder, primitive?)
    ("5.2A(iii)(a) (S2 wr S3) cap A6", 6, 3, 15, lambda: gens_of(even_part(closure(s2_wr_s3(), 6)), 6), False),
    ("5.2A(iii)(b) 5:2", 5, 2, 6, lambda: affine_line(5, [4]), True),
    ("5.2A(iii)(b) PSL2(5)", 6, 2, 6, lambda: pgl2_p(5, [4]), True),
    ("5.2A(iii)(b) PSL3(2)", 7, 2, 15, psl3_2, True),
    ("5.2A(iii)(b) AGL3(2)", 8, 2, 15, agl3_2, True),
    ("5.2A(iii)(b) PGammaL2(8)", 9, 4, 120, pgaml2_8, True),
]
listB = [  # (label, n, r, index in S_n, builder, primitive?)
    ("5.2B(iii)(a) S2 wr S3", 6, 3, 15, s2_wr_s3, False),
    ("5.2B(iii)(b) 5:4", 5, 2, 6, lambda: affine_line(5, [2]), True),
    ("5.2B(iii)(b) PGL2(5)", 6, 2, 6, lambda: pgl2_p(5, [2]), True),
    ("5.2B(iii)(b) PSL2(5)", 6, 2, 12, lambda: pgl2_p(5, [4]), True),
    ("5.2B(iii)(b) PSL3(2)", 7, 3, 30, psl3_2, True),
    ("5.2B(iii)(b) AGL3(2)", 8, 3, 30, agl3_2, True),
]
okA = True
for which, L in (("A", listA), ("S", listB)):
    for label, n, r, idx, build, prim in L:
        gens = build()
        G = closure(gens, n)
        even = all(parity(g) == 0 for g in gens)
        big = fact(n) // 2 if which == "A" else fact(n)
        index = big // len(G)
        tr = is_transitive(gens, n)
        bs = block_sizes(gens, n) if tr else None
        pr = tr and not bs
        # hypotheses at r and minimality of r
        hyp = index < comb(n, r) and 1 <= r <= n / 2
        minimal = (r == 1) or not (index < comb(n, r - 1))
        ti = type_i(G, gens, n, r)
        m = n // 2
        tii = (n % 2 == 0 and tr and m in (bs or set()) and 2 * index == comb(n, m))
        ok = (index == idx and hyp and minimal and ti is None and not tii and pr == prim
              and (even if which == "A" else True))
        okA &= ok
        log(f"{label}: n={n} |G|={len(G)} in Alt={even} index in {which}_n={index} "
            f"(stated {idx}) C(n,r)={comb(n,r)} C(n,r-1)={comb(n,r-1)} transitive={tr} "
            f"primitive={pr} block sizes={sorted(bs) if bs else bs} type(i)={ti} type(ii)={tii} -> {'OK' if ok else 'MISMATCH'}")
# 5:4, PGL2(5) not in A_n (so they belong to 5.2B only); PGammaL2(8) in S_9
g = pgaml2_8(); G9 = closure(g, 9)
log(f"PGammaL2(8) in S_9: index {fact(9)//len(G9)} vs C(9,4)={comb(9,4)}: hypothesis of 5.2B at r=4 "
    f"{'holds' if fact(9)//len(G9) < comb(9,4) else 'fails'}")
log("Part A all OK:", okA)

# ---------------- Part B ----------------
log("=== Part B: case (ii) at r = n/2 - 1 ===")
try:
    from sympy.combinatorics import Permutation, PermutationGroup
    HAVE_SYMPY = True
except Exception:
    HAVE_SYMPY = False

def sym_group(gens):
    return PermutationGroup([Permutation(list(g)) for g in gens])

okB = True
for m in (3, 4, 5, 6):
    n = 2 * m
    gens = wreath_halves(m)
    if n <= 10:
        W = closure(gens, n); orderW = len(W)
    else:
        W = None; orderW = sym_group(gens).order()
    assert orderW == 2 * fact(m) ** 2
    if HAVE_SYMPY:
        assert sym_group(gens).order() == orderW
    r = m - 1
    idxS = fact(n) // orderW
    odd_in_W = any(parity(x) for x in gens)
    idxA = (fact(n) // 2) // (orderW // 2) if odd_in_W else None
    inrange = 2 * idxS == comb(n, m) and idxS < comb(n, r)
    # type (i) for W and for W cap A_n: any D, |D| < m (covers every r <= m)
    if W is not None:
        WA = even_part(W)
        ti_W = type_i(W, gens, n, m)
        ti_WA = type_i(WA, gens_of(WA, n), n, m)
    else:
        P = sym_group(gens)
        def has_alt(D):
            rest = set(range(n)) - set(D)
            return all(P.contains(Permutation(list(t))) for t in three_cycles_alt(n, rest))
        ti_W = next((D for d in range(m) for D in itertools.combinations(range(n), d) if has_alt(D)), None)
        ti_WA = ti_W  # Alt(Omega minus D) <= W cap A iff <= W, since it is even
    bs = block_sizes(gens, n)
    ok = inrange and odd_in_W and idxA == idxS and ti_W is None and ti_WA is None and m in bs
    okB &= ok
    log(f"n={n} r={r}: |W|={orderW} |S:W|={idxS} = C(n,m)/2 ({comb(n,m)}/2), C(n,r)={comb(n,r)}, "
        f"in range={inrange}; W has odd elements={odd_in_W}, |A:W cap A|={idxA}; block size m in W: {m in bs}; "
        f"type(i) for W: {ti_W}, for W cap A: {ti_WA} -> {'OK' if ok else 'MISMATCH'}")
bad = [n for n in range(6, 401, 2) if not (comb(n, n // 2) < 2 * comb(n, n // 2 - 1))]
log("even n in [6,400] with C(n,m)/2 >= C(n,m-1):", bad)
r2 = [n for n in range(6, 61, 2) if comb(n, n // 2) < 2 * comb(n, n // 2 - 2)]
log("even n in [6,60] where case (ii) is also in range at r = m-2:", r2[:6], "... first", r2[0])
log("Part B all OK:", okB and not bad)

# ---------------- Part C ----------------
log("=== Part C: Babai 2015 Thm 8.4.2 at K = Alt_9, H = PGammaL_2(8), r = 4 ===")
n, r = 9, 4
gens = pgaml2_8(); H = closure(gens, n)
inK = all(parity(x) == 0 for x in gens)          # H <= K = Alt_9
hyp = {"A(Omega) <= K <= S(Omega)": True,          # K = Alt_9
       "H <= K": inK,
       "1 <= r < n/2": 1 <= r < n / 2,
       "n >= 9": n >= 9,
       "|K:H| < C(n,r)": (fact(9) // 2) // len(H) < comb(n, r)}
log(f"|H|={len(H)} (1512 = 2^3 3^3 7: {len(H) == 1512}); |K:H|={(fact(9)//2)//len(H)}; C(9,4)={comb(9,4)}")
if HAVE_SYMPY:
    log("sympy order of H:", sym_group(gens).order(), " sympy is_primitive:", sym_group(gens).is_primitive())
for k, v in hyp.items():
    log(f"  hypothesis {k}: {v}")
witness = [D for d in range(5) for D in itertools.combinations(range(n), d)
           if all(t in H for t in three_cycles_alt(n, set(range(n)) - set(D)))]
log(f"sets T with |T| < n/2 (|T| <= 4) and Alt(Omega)_(T) <= H: {witness} (tested {sum(comb(9,d) for d in range(5))} sets)")
okC = all(hyp.values()) and not witness
log("Part C: all hypotheses hold and the conclusion fails:", okC)

# ---------------- Part D ----------------
log("=== Part D: Harman-Kalinov Prop 2.1.1 at N = 12, r = 5, Sym_6 wr Sym_2 ===")
N, r, m = 12, 5, 6
gens = wreath_halves(m)
ordW = 2 * fact(6) ** 2
if HAVE_SYMPY:
    P = sym_group(gens); assert P.order() == ordW
idx = fact(N) // ordW
log(f"N={N} > 10, r={r} < N/2: {r < N/2}; index {idx} < C(12,5)={comb(12,5)}: {idx < comb(12,5)}")
if HAVE_SYMPY:
    wit = [D for d in range(r) for D in itertools.combinations(range(N), d)
           if all(P.contains(Permutation(list(t))) for t in three_cycles_alt(N, set(range(N)) - set(D)))]
    log(f"sets T, |T| < 5, with Alt(Omega minus T) <= W: {wit} (all conjugates covered, since every T is tested)")
    okD = idx < comb(12, 5) and not wit
else:
    okD = None
log("Part D: hypotheses hold and the conclusion fails:", okD)

# ---------------- Part E ----------------
log("=== Part E: complete check of 5.2A and 5.2B for n = 5, 6 ===")

def all_subgroups(n):
    elems = list(itertools.permutations(range(n)))
    cyclic = {}
    for g in elems:
        C = frozenset(closure([g], n))
        cyclic.setdefault(C, g)
    cyc_list = list(cyclic.items())
    allsubs = {}
    def add_class(K, gens):
        new = []
        for x in elems:
            xi = inv(x)
            Kc = frozenset(mul(mul(xi, k), x) for k in K)
            if Kc not in allsubs:
                allsubs[Kc] = [mul(mul(xi, g), x) for g in gens]
                new.append(Kc)
        return new
    triv = frozenset([ident(n)])
    queue = [(triv, [])]
    add_class(triv, [])
    while queue:
        K, gens = queue.pop()
        for C, g in cyc_list:
            if g in K:
                continue
            ng = gens + [g]
            J = frozenset(closure(ng, n))
            if J not in allsubs:
                add_class(J, ng)
                queue.append((J, ng))
    return allsubs

def check_theorems(n):
    subs = all_subgroups(n)
    log(f"n={n}: {len(subs)} subgroups of S_{n}")
    m = n // 2
    problems, seen_exc = [], set()
    exc_B = {(5, 6, 20), (6, 6, 120), (6, 12, 60)}   # (n, index, order) primitive, 5.2B
    exc_A = {(5, 6, 10), (6, 6, 60)}                 # 5.2A primitive
    for G, gens in subs.items():
        gens = gens or [ident(n)]
        tr = is_transitive(gens, n)
        bs = block_sizes(gens, n) if tr else set()
        pr = tr and not bs
        inA = all(parity(x) == 0 for x in G)
        for which in ("S", "A"):
            if which == "A" and not inA:
                continue
            big = fact(n) if which == "S" else fact(n) // 2
            index = big // len(G)
            for r in range(1, m + 1):
                if not index < comb(n, r):
                    continue
                c1 = type_i(G, gens, n, r)
                if c1 is not None and which == "A":
                    pass  # G <= Sym_{D} and G <= Alt  =>  G <= Alt_{D}
                c2 = (n % 2 == 0 and tr and m in bs and 2 * index == comb(n, m))
                c3a = (n == 6 and r >= 3 and index == 15 and tr and bool(bs)
                       and (which == "A" or 2 in bs))
                c3b = pr and ((n, index, len(G)) in (exc_B if which == "S" else exc_A))
                if c3a or c3b:
                    seen_exc.add((which, n, index, len(G), r))
                if c1 is None and not (c2 or c3a or c3b):
                    problems.append((which, n, r, index, len(G), tr, sorted(bs)))
    log(f"  uncovered (G, r) pairs: {problems}")
    mins = {}
    for which, nn, index, order, r in sorted(seen_exc):
        mins.setdefault((which, nn, index, order), r)
    log(f"  exceptions met (group, n, index, order): minimal r = {mins}")
    return not problems

t = time.time()
okE = check_theorems(5) and check_theorems(6)
log(f"Part E all covered: {okE}  ({time.time()-t:.1f} s)")

# ---------------- Part F ----------------
log("=== Part F: numerical side claims ===")
badF1 = [(n, k) for n in range(9, 401) for k in range(1, n // 4 + 1)
         if not (2 * comb(n, k) <= comb(n, n // 2))]
log("n in [9,400], 1<=k<=n/4 with C(n,k) > C(n,floor(n/2))/2:", badF1[:5])
badF2 = [(n, k) for n in range(9, 401) for k in range(1, n // 4 + 1)
         if not (2 * comb(n, k) <= comb(n, k + 1) and k + 1 <= n / 2)]
log("n in [9,400], 1<=k<=n/4 with 2C(n,k) > C(n,k+1) or k+1 > n/2:", badF2[:5])
log("=> for G <= Alt_Y with [Alt:G] < C(n,k): [Sym:G] < C(n,k+1), so Thm 5.2B applies at r = k+1")
log("Part F all OK:", not badF1 and not badF2)

log(f"ALL: A={okA} B={okB and not bad} C={okC} D={okD} E={okE} F={not badF1 and not badF2}")
log(f"time {time.time()-T0:.1f} s")
