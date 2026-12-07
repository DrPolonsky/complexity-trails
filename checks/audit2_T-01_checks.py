"""Second audit of T-01: independent checks.

Written without reading checks/audit_T-01_multipede_checks.py.

P. Standard-form multipedes over random odd 3-uniform hypergraphs:
   the feet-system has exactly one solution, z_(s,0)=1, z_(s,1)=0, and
   Sigma(M)+[z_f=1] is solvable iff f=(s,0) (Gaussian elimination over F_2).
Q. arXiv Lemma 4.2: the swap sigma of the feet of one segment x maps M onto N
   (N = M with positive and negative slaves exchanged over every h containing x).
R. Whole-hypergraph reading of "k-meager": the six feet over a segment hyperedge
   carry exactly 4 foot hyperedges (dense, size 6 <= 2*3). Also: for k<=2 the
   whole-hypergraph and segment-hypergraph readings agree (brute force).
S. Constants as unary predicates without extra variables: random formulas over
   {E,T} with segment constants and counting quantifiers, using at most 3
   variable names; the translation replacing each constant c by a bound variable
   guarded by P_c, chosen from the same 3 names, is checked to be equivalent.
Run: python3 -I checks/audit2_T-01_checks.py
"""
import itertools
import random

rng = random.Random(20261207)


def rank_f2(rows, ncols):
    rows = [r for r in rows]
    rank = 0
    for c in range(ncols):
        piv = None
        for i in range(rank, len(rows)):
            if rows[i] >> c & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i] >> c & 1:
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def solve_f2(eqs, n):
    """eqs: list of (mask, rhs). Returns list of all solutions (n small)."""
    # Gaussian elimination, then enumerate free variables.
    rows = [(m, b) for m, b in eqs]
    piv_cols = []
    r = 0
    for c in range(n):
        p = None
        for i in range(r, len(rows)):
            if rows[i][0] >> c & 1:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][0] >> c & 1:
                rows[i] = (rows[i][0] ^ rows[r][0], rows[i][1] ^ rows[r][1])
        piv_cols.append(c)
        r += 1
    for i in range(r, len(rows)):
        if rows[i][0] == 0 and rows[i][1] == 1:
            return []
    free = [c for c in range(n) if c not in piv_cols]
    sols = []
    for bits in itertools.product([0, 1], repeat=len(free)):
        x = 0
        for c, b in zip(free, bits):
            if b:
                x |= 1 << c
        for i, c in enumerate(piv_cols):
            m, b = rows[i]
            val = b ^ (bin(m & x & ~(1 << c)).count("1") & 1)
            if val:
                x |= 1 << c
        sols.append(x)
    return sols


def random_odd_hypergraph(n, m):
    while True:
        triples = list(itertools.combinations(range(n), 3))
        H = rng.sample(triples, min(m, len(triples)))
        rows = [sum(1 << v for v in h) for h in H]
        if rank_f2(rows, n) == n:
            return H


def standard_multipede(n, H):
    """Feet of segment s: 2s (bit 0) and 2s+1 (bit 1). Positive iff bits sum 0."""
    pos = []
    for h in H:
        for bits in itertools.product([0, 1], repeat=3):
            if sum(bits) % 2 == 0:
                pos.append(frozenset(2 * s + b for s, b in zip(h, bits)))
    return pos


# ---------- P ----------
p_fail = 0
p_tests = 0
for trial in range(40):
    n = rng.randint(4, 8)
    m = rng.randint(n, n + 6)
    H = random_odd_hypergraph(n, m)
    pos = standard_multipede(n, H)
    nf = 2 * n
    eqs = [((1 << 2 * s) | (1 << 2 * s + 1), 1) for s in range(n)]
    eqs += [(sum(1 << f for f in A), 1) for A in pos]
    sols = solve_f2(eqs, nf)
    expect = sum(1 << 2 * s for s in range(n))
    p_tests += 1
    if sols != [expect]:
        p_fail += 1
    for f in range(nf):
        s2 = solve_f2(eqs + [(1 << f, 1)], nf)
        solvable = len(s2) > 0
        if solvable != (f % 2 == 0) or len(s2) > 1:
            p_fail += 1
print("P. odd hypergraphs:", p_tests, "; failures:", p_fail, "(expected 0)")

# ---------- Q ----------
q_fail = 0
for trial in range(100):
    n = rng.randint(3, 7)
    m = rng.randint(1, 8)
    triples = list(itertools.combinations(range(n), 3))
    H = rng.sample(triples, min(m, len(triples)))
    # random admissible choice of positive class per hyperedge
    pos = set()
    for h in H:
        par = rng.randint(0, 1)
        for bits in itertools.product([0, 1], repeat=3):
            if sum(bits) % 2 == par:
                pos.add(frozenset(2 * s + b for s, b in zip(h, bits)))
    for x in range(n):
        N = set()
        for h in H:
            slaves = [frozenset(2 * s + b for s, b in zip(h, bits))
                      for bits in itertools.product([0, 1], repeat=3)]
            for A in slaves:
                inM = A in pos
                if x in h:
                    inM = not inM
                if inM:
                    N.add(A)
        sw = {2 * x: 2 * x + 1, 2 * x + 1: 2 * x}
        sigmaM = {frozenset(sw.get(f, f) for f in A) for A in pos}
        if sigmaM != N:
            q_fail += 1
print("Q. sigma(M) != N in", q_fail, "cases (expected 0)")

# ---------- R ----------
r_fail = 0
for trial in range(50):
    n = rng.randint(3, 6)
    triples = list(itertools.combinations(range(n), 3))
    H = rng.sample(triples, rng.randint(1, min(5, len(triples))))
    pos = standard_multipede(n, H)
    for h in H:
        feet = {2 * s + b for s in h for b in (0, 1)}
        w = sum(1 for A in pos if A <= feet)
        if w != 4:
            r_fail += 1


def max_meager(vertices, edges, lmax):
    """Largest l <= lmax with no dense nonempty set of size <= 2l."""
    best = lmax
    for size in range(1, 2 * lmax + 1):
        for X in itertools.combinations(vertices, size):
            Xs = set(X)
            w = sum(1 for e in edges if e <= Xs)
            if size <= 2 * w:
                return min(best, (size - 1) // 2)
    return best


agree = 0
disagree = 0
for trial in range(60):
    n = rng.randint(3, 6)
    triples = [frozenset(t) for t in itertools.combinations(range(n), 3)]
    H = rng.sample(triples, rng.randint(1, min(4, len(triples))))
    pos = standard_multipede(n, H)
    seg_vertices = list(range(n))
    seg_l = max_meager(seg_vertices, [frozenset(h) for h in H], 2)
    # whole hypergraph: segments are 100+s, feet 2s+b
    whole_vertices = [100 + s for s in range(n)] + list(range(2 * n))
    whole_edges = [frozenset(100 + s for s in h) for h in H] + [frozenset(A) for A in pos]
    whole_l = max_meager(whole_vertices, whole_edges, 2)
    if seg_l == whole_l:
        agree += 1
    else:
        disagree += 1
print("R. six feet over a segment hyperedge, weight != 4 in", r_fail,
      "cases (expected 0); readings agree for l<=2 in", agree,
      "cases, disagree in", disagree, "(expected 0)")

# ---------- S ----------
VARS = ["x", "y", "z"]


def rand_term(free, consts):
    if free and rng.random() < 0.6:
        return ("v", rng.choice(sorted(free)))
    return ("c", rng.choice(consts))


def rand_formula(depth, free, consts):
    if depth == 0 or rng.random() < 0.25:
        rel = rng.choice(["E", "T", "="])
        ar = 3 if rel == "T" else 2
        return ("atom", rel, tuple(rand_term(free, consts) for _ in range(ar)))
    op = rng.choice(["not", "and", "or", "cnt"])
    if op == "not":
        return ("not", rand_formula(depth - 1, free, consts))
    if op in ("and", "or"):
        return (op, rand_formula(depth - 1, free, consts),
                rand_formula(depth - 1, free, consts))
    v = rng.choice(VARS)
    m = rng.randint(1, 3)
    return ("cnt", m, v, rand_formula(depth - 1, free | {v}, consts))


def ev(phi, st, asg):
    U, E, T, P = st
    t = phi[0]
    if t == "atom":
        _, rel, terms = phi
        vals = []
        for kind, a in terms:
            if kind == "v":
                vals.append(asg[a])
            elif kind == "c":
                vals.append(a)
        if rel == "=":
            return vals[0] == vals[1]
        if rel == "E":
            return (vals[0], vals[1]) in E
        if rel == "T":
            return len(set(vals)) == 3 and frozenset(vals) in T
        if rel == "P":
            return vals[0] == P[terms[1][1]]
    if t == "not":
        return not ev(phi[1], st, asg)
    if t == "and":
        return ev(phi[1], st, asg) and ev(phi[2], st, asg)
    if t == "or":
        return ev(phi[1], st, asg) or ev(phi[2], st, asg)
    if t == "cnt":
        _, m, v, psi = phi
        c = 0
        for u in U:
            a2 = dict(asg)
            a2[v] = u
            if ev(psi, st, a2):
                c += 1
        return c >= m
    raise ValueError(t)


def vars_of(phi):
    t = phi[0]
    if t == "atom":
        return {a for k, a in phi[2] if k == "v"}
    if t == "not":
        return vars_of(phi[1])
    if t in ("and", "or"):
        return vars_of(phi[1]) | vars_of(phi[2])
    return {phi[2]} | vars_of(phi[3])


def translate(phi):
    """Replace each constant by a fresh bound variable from VARS guarded by P_c."""
    t = phi[0]
    if t == "atom":
        _, rel, terms = phi
        used = {a for k, a in terms if k == "v"}
        spare = [v for v in VARS if v not in used]
        new_terms = []
        guards = []
        cmap = {}
        for kind, a in terms:
            if kind == "c":
                if a not in cmap:
                    cmap[a] = spare.pop(0)
                    guards.append((cmap[a], a))
                new_terms.append(("v", cmap[a]))
            else:
                new_terms.append((kind, a))
        out = ("atom", rel, tuple(new_terms))
        for v, c in reversed(guards):
            # exists v (P_c(v) and out)
            out = ("cnt", 1, v, ("and", ("atom", "P", (("v", v), ("pc", c))), out))
        return out
    if t == "not":
        return ("not", translate(phi[1]))
    if t in ("and", "or"):
        return (t, translate(phi[1]), translate(phi[2]))
    return ("cnt", phi[1], phi[2], translate(phi[3]))


s_fail = 0
s_tests = 0
s_maxvars = 0
for trial in range(300):
    n = rng.randint(3, 4)
    segs = list(range(n))
    feet = [(s, b) for s in segs for b in (0, 1)]
    U = segs + feet
    E = {((s, b), s) for s, b in feet}
    triples = list(itertools.combinations(segs, 3))
    H = rng.sample(triples, rng.randint(1, len(triples)))
    T = set(frozenset(h) for h in H)
    for h in H:
        par = rng.randint(0, 1)
        for bits in itertools.product([0, 1], repeat=3):
            if sum(bits) % 2 == par:
                T.add(frozenset((s, b) for s, b in zip(h, bits)))
    P = {s: s for s in segs}
    st = (U, E, T, P)
    phi = rand_formula(4, {"x"}, segs)
    psi = translate(phi)
    s_maxvars = max(s_maxvars, len(vars_of(psi) | {"x"}))
    for u in U:
        s_tests += 1
        if ev(phi, st, {"x": u}) != ev(psi, st, {"x": u}):
            s_fail += 1
print("S. formula/element pairs:", s_tests, "; failures:", s_fail,
      "(expected 0); variable names used after translation:", s_maxvars, "(<= 3)")
