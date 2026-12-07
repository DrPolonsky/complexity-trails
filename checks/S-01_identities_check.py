#!/usr/bin/env python3
"""S-01: brute-force checks for the note notes/s/S-01-sat-as-augmentation.md.

Pure Python, no dependencies. Deterministic (fixed seed). Run:
    python3 checks/S-01_identities_check.py > checks/S-01_identities_check.log

Conventions (as in the note).
- A context with n variables is {1..n}; in code variables are 0-based.
- An assignment is a tuple of n bits. B_n is the set of subsets of 2^n,
  represented as frozensets of tuples.
- A cube map g: 2^m -> 2^n is a list of n entries, each ('v', j) with 0<=j<m
  or ('c', b) with b in {0,1}.
- A Kleisli map u: [m] -> [n] + {bot} is a list of m entries in range(n) or None.
  u^# : 2^n -> 2^m sends a to (0 if u[j] is None else a[u[j]])_j.
- Faces d_i, degeneracies s_i are 1-based, i in 1..n, as in the note.
"""
import itertools
import random

random.seed(20261207)
FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" : " + detail) if detail else ""))
    if not ok:
        FAIL.append(name)


def cube(n):
    return list(itertools.product((0, 1), repeat=n))


def all_subsets(n):
    pts = cube(n)
    out = []
    for mask in range(1 << len(pts)):
        out.append(frozenset(p for k, p in enumerate(pts) if mask >> k & 1))
    return out


B = {n: all_subsets(n) for n in range(0, 4)}  # |B_3| = 256


# ---------- maps -------------------------------------------------------------
def apply_cube(g, a):
    return tuple(a[x[1]] if x[0] == 'v' else x[1] for x in g)


def cube_maps(m, n):
    entries = [('v', j) for j in range(m)] + [('c', 0), ('c', 1)]
    return [list(t) for t in itertools.product(entries, repeat=n)]


def inv(g, m, S):
    """g^*: B_n -> B_m, inverse image along g: 2^m -> 2^n."""
    return frozenset(a for a in cube(m) if apply_cube(g, a) in S)


def dirimg(g, T):
    """exists_g: B_m -> B_n, direct image."""
    return frozenset(apply_cube(g, a) for a in T)


def forall(g, m, n, T):
    """forall_g: B_m -> B_n."""
    return frozenset(b for b in cube(n)
                     if all(a in T for a in cube(m) if apply_cube(g, a) == b))


def sharp(u, n):
    """u: [m] -> [n]+{None}; returns the cube map u^#: 2^n -> 2^m."""
    return [('c', 0) if x is None else ('v', x) for x in u]


def ex(u, n, S):
    """exists along u^#: B_n -> B_m (simplicial / Kleisli action)."""
    return dirimg(sharp(u, n), S)


def fa(u, n, S):
    return forall(sharp(u, n), n, len(u), S)


def delta(i, n):
    """coface [n-1] -> [n] missing i (1-based)."""
    return [j if j < i - 1 else j + 1 for j in range(n - 1)]


def sigma(i, n):
    """codegeneracy [n+1] -> [n] hitting i (1-based) twice."""
    return [j if j <= i - 1 else j - 1 for j in range(n + 1)]


def d(i, n, S):
    return ex(delta(i, n), n, S)


def s(i, n, S):
    return ex(sigma(i, n), n, S)


def dA(i, n, S):
    return fa(delta(i, n), n, S)


def sA(i, n, S):
    return fa(sigma(i, n), n, S)


def t(n, S):
    """extra degeneracy B_n -> B_{n+1}: new first variable fixed to 0."""
    return ex([None] + list(range(n)), n, S)


def monotone(m, n):
    return [list(c) for c in itertools.combinations_with_replacement(range(n), m)]


def comp(g_outer, g_inner):
    """cube maps compose: (g_outer o g_inner)(a) = g_outer(g_inner(a))."""
    out = []
    for x in g_outer:
        if x[0] == 'c':
            out.append(x)
        else:
            out.append(g_inner[x[1]])
    return out


# ---------- 1. simplicial identities, exists- and forall-structures ----------
def simplicial_identities(dd, ss, label):
    ok = True
    bad = ""
    for n in range(0, 4):
        for S in B[n]:
            # d_i d_j = d_{j-1} d_i, i<j, on B_n (n>=2)
            for j in range(1, n + 1):
                for i in range(1, j):
                    if dd(i, n - 1, dd(j, n, S)) != dd(j - 1, n - 1, dd(i, n, S)):
                        ok, bad = False, f"dd n={n} i={i} j={j} S={sorted(S)}"
            for j in range(1, n + 1):
                sj = ss(j, n, S)  # in B_{n+1}
                for i in range(1, n + 2):
                    lhs = dd(i, n + 1, sj)
                    if i < j:
                        rhs = ss(j - 1, n - 1, dd(i, n, S))
                    elif i == j or i == j + 1:
                        rhs = S
                    else:
                        rhs = ss(j, n - 1, dd(i - 1, n, S))
                    if lhs != rhs:
                        ok, bad = False, f"ds n={n} i={i} j={j}"
                if n <= 2:
                    for i in range(1, j + 1):
                        if ss(i, n + 1, sj) != ss(j + 1, n + 1, ss(i, n, S)):
                            ok, bad = False, f"ss n={n} i={i} j={j}"
    check(f"simplicial identities ({label}) for all S in B_n, n<=3", ok, bad)


simplicial_identities(d, s, "exists")
simplicial_identities(dA, sA, "forall")

# functoriality of exists on all composable monotone maps (augmented, n<=3)
ok = True
for k, m, n in itertools.product(range(0, 4), repeat=3):
    for r in monotone(m, n):
        for r2 in monotone(k, m):
            rr = [r[x] for x in r2]  # r o r2 : [k] -> [n]
            for S in B[n]:
                if ex(rr, n, S) != ex(r2, m, ex(r, n, S)):
                    ok = False
check("exists_{r o r'} = exists_{r'} o exists_r for all monotone r, r', levels <=3", ok)

# augmentation = non-emptiness; forall-augmentation = fullness; complement swaps
ok_aug, ok_taut, ok_comp = True, True, True
for n in range(0, 4):
    full = frozenset(cube(n))
    for S in B[n]:
        e = ex([], n, S)
        if (e == frozenset({()})) != (len(S) > 0):
            ok_aug = False
        a = fa([], n, S)
        if (a == frozenset({()})) != (S == full):
            ok_taut = False
        for m in range(0, 4):
            for r in monotone(m, n):
                fullm = frozenset(cube(m))
                if fa(r, n, S) != fullm - ex(r, n, full - S):
                    ok_comp = False
check("augmentation B_n -> B_0 is S |-> [S nonempty]", ok_aug)
check("forall-augmentation is S |-> [S = 2^n] (TAUT)", ok_taut)
check("forall_r = complement o exists_r o complement for all monotone r", ok_comp)

# exists_r preserves empty and union; counterexamples for intersection and complement
S0, S1 = frozenset({(0,)}), frozenset({(1,)})
check("exists to B_0 does not preserve intersection ({0} cap {1})",
      ex([], 1, S0 & S1) != (ex([], 1, S0) & ex([], 1, S1)))
check("exists to B_0 does not preserve complement",
      ex([], 1, S1) != frozenset({()}) - ex([], 1, S0))

# ---------- 2. adjoint triple, Frobenius, Beck-Chevalley ---------------------
ok_adj, ok_units, ok_frob, ok_shannon = True, True, True, True
for m in range(0, 3):
    for n in range(0, 3):
        for g in cube_maps(m, n):
            for T in B[m]:
                for S in B[n]:
                    if (dirimg(g, T) <= S) != (T <= inv(g, m, S)):
                        ok_adj = False
                    if (inv(g, m, S) <= T) != (S <= forall(g, m, n, T)):
                        ok_adj = False
                    if dirimg(g, T & inv(g, m, S)) != dirimg(g, T) & S:
                        ok_frob = False
                if not (T <= inv(g, m, dirimg(g, T)) and inv(g, m, forall(g, m, n, T)) <= T):
                    ok_units = False
            for S in B[n]:
                if not (dirimg(g, inv(g, m, S)) <= S and S <= forall(g, m, n, inv(g, m, S))):
                    ok_units = False
check("exists_g -| g^* -| forall_g (Galois connections) for all cube maps, m,n<=2", ok_adj)
check("units and counits are inclusions", ok_units)
check("Frobenius exists_g(T cap g^*S) = exists_g T cap S", ok_frob)


def cubical_face(i, eps, n):
    """partial_i^eps: 2^{n-1} -> 2^n, insert eps at position i (1-based)."""
    g = []
    for j in range(n):
        if j < i - 1:
            g.append(('v', j))
        elif j == i - 1:
            g.append(('c', eps))
        else:
            g.append(('v', j - 1))
    return g


for n in range(1, 4):
    for i in range(1, n + 1):
        for S in B[n]:
            lhs = d(i, n, S)
            rhs = inv(cubical_face(i, 0, n), n - 1, S) | inv(cubical_face(i, 1, n), n - 1, S)
            if lhs != rhs:
                ok_shannon = False
check("Shannon: d_i S = (partial_i^0)^* S cup (partial_i^1)^* S, n<=3", ok_shannon)

# simplicial face d_i is exists along the projection p_i; its right adjoint p_i^* adds a dummy
ok = True
for n in range(1, 4):
    for i in range(1, n + 1):
        p = [('v', j) for j in range(n) if j != i - 1]  # p_i: 2^n -> 2^{n-1}
        for S in B[n]:
            if d(i, n, S) != dirimg(p, S):
                ok = False
check("d_i = exists along p_i (drop coordinate i), so d_i -| cubical degeneracy p_i^*", ok)

# Beck-Chevalley for every pullback square of two cube maps f: 2^m->2^k, g: 2^n->2^k (m,n,k<=2)
ok = True
for m, n, k in itertools.product(range(0, 3), repeat=3):
    fs = cube_maps(m, k)
    gs = cube_maps(n, k)
    for f in random.sample(fs, min(len(fs), 6)):
        for g in random.sample(gs, min(len(gs), 6)):
            P = [(a, b) for a in cube(m) for b in cube(n) if apply_cube(f, a) == apply_cube(g, b)]
            for T in B[n]:
                lhs = frozenset(a for a in cube(m) if apply_cube(f, a) in dirimg(g, T))
                rhs = frozenset(a for (a, b) in P if b in T)
                if lhs != rhs:
                    ok = False
check("Beck-Chevalley f^* exists_g = exists_p q^* on set pullbacks of cube maps (sampled)", ok)

# functoriality of the inverse-image (cubical) action on composable cube maps
ok = True
for k, m, n in itertools.product(range(0, 3), repeat=3):
    for g in random.sample(cube_maps(m, n), min(20, len(cube_maps(m, n)))):
        for h in random.sample(cube_maps(k, m), min(20, len(cube_maps(k, m)))):
            gh = comp(g, h)
            for S in random.sample(B[n], min(16, len(B[n]))):
                if inv(gh, k, S) != inv(h, k, inv(g, m, S)):
                    ok = False
check("(g o h)^* = h^* o g^* on cube maps (sampled)", ok)

# ---------- 3. extra degeneracy ---------------------------------------------
ok = True
bad = ""
for n in range(0, 3):
    for S in B[n]:
        tS = t(n, S)
        if d(1, n + 1, tS) != S:
            ok, bad = False, f"d1 t n={n}"
        for j in range(1, n + 1):
            if d(j + 1, n + 1, tS) != t(n - 1, d(j, n, S)):
                ok, bad = False, f"d(j+1) t n={n} j={j}"
            if s(j + 1, n + 1, tS) != t(n + 1, s(j, n, S)):
                ok, bad = False, f"s(j+1) t n={n} j={j}"
        if s(1, n + 1, tS) != t(n + 1, tS):
            ok, bad = False, f"s1 t = t t n={n}"
check("extra degeneracy identities d1 t = id, d_{j+1} t = t d_j, s_{j+1} t = t s_j, s1 t = t t (n<=2)", ok, bad)

# the contraction H(alpha, S) = exists along u_alpha, u_alpha(j) = bot if alpha(j)=0 else j
def H(alpha, n, S):
    u = [None if alpha[j] == 0 else j for j in range(n)]
    return ex(u, n, S)


ok_simp, ok_ends, ok_rel = True, True, True
for n in range(1, 4):
    alphas = [list(a) for a in itertools.combinations_with_replacement((0, 1), n)]
    for S in B[n]:
        if H([1] * n, n, S) != S:
            ok_ends = False
        want = frozenset() if not S else frozenset({(0,) * n})
        if H([0] * n, n, S) != want:
            ok_ends = False
        for alpha in alphas:
            for m in range(1, 4):
                for th in monotone(m, n):
                    lhs = H([alpha[x] for x in th], m, ex(th, n, S))
                    rhs = ex(th, n, H(alpha, n, S))
                    if lhs != rhs:
                        ok_simp = False
    for alpha in alphas:
        for S in (frozenset(), frozenset({(0,) * n})):
            if H(alpha, n, S) != S:
                ok_rel = False
check("H is simplicial: H(alpha o th, th^* S) = th^* H(alpha, S), levels 1..3", ok_simp)
check("H(1,S) = S and H(0,S) = iota(eps(S)) in {empty, {0^n}}", ok_ends)
check("H is constant on the image of iota (strong deformation retraction)", ok_rel)

# chain contraction on the augmented chain complex over Z
def bd(n, chain):
    out = {}
    for S, c in chain.items():
        for i in range(1, n + 1):
            T = d(i, n, S)
            out[T] = out.get(T, 0) + c * (-1) ** (i - 1)
    return {k: v for k, v in out.items() if v}


def tc(n, chain):
    out = {}
    for S, c in chain.items():
        T = t(n, S)
        out[T] = out.get(T, 0) + c
    return out


ok = True
for n in range(0, 4):
    for S in B[n]:
        x = {S: 1}
        a = bd(n + 1, tc(n, x))
        b = tc(n - 1, bd(n, x)) if n >= 1 else {}
        tot = dict(a)
        for k, v in b.items():
            tot[k] = tot.get(k, 0) + v
        tot = {k: v for k, v in tot.items() if v}
        if tot != x:
            ok = False
check("chain contraction: bd t + t bd = id on Z[B_n], n<=3 (augmented complex)", ok)

ok = True
for n in range(2, 4):
    for S in B[n]:
        if bd(n - 1, bd(n, {S: 1})):
            ok = False
check("bd o bd = 0 on Z[B_n], n<=3", ok)

# pi_0: components of the 1-skeleton (vertices B_1, edges B_2)
parent = {S: S for S in B[1]}


def find(x):
    while parent[x] != x:
        x = parent[x]
    return x


for E in B[2]:
    a, b = find(d(1, 2, E)), find(d(2, 2, E))
    if a != b:
        parent[a] = b
comps = {}
for S in B[1]:
    comps.setdefault(find(S), []).append(sorted(S))
check("pi_0 has exactly two classes: {empty} and the nonempty sets", sorted(len(v) for v in comps.values()) == [1, 3],
      str(list(comps.values())))
ok = True
for n in range(1, 4):
    for m in range(0, 4):
        for r in monotone(m, n):
            for S in B[n]:
                if (len(ex(r, n, S)) > 0) != (len(S) > 0):
                    ok = False
check("every structure map preserves emptiness and non-emptiness", ok)

# ---------- 4. monodromy lemma and E6 example ---------------------------------
B1ne = [S for S in B[1] if S]
B2ne = [S for S in B[2] if S]
count_ok = 0
failing = set()
for choice in (0, 1):
    sel1 = {frozenset({(0,)}): (0,), frozenset({(1,)}): (1,), frozenset({(0,), (1,)}): (choice,)}
    good = True
    for S in B2ne:
        if not any(sel1[d(1, 2, S)] == (a[1],) and sel1[d(2, 2, S)] == (a[0],) for a in S):
            good = False
            failing.add(tuple(sorted(S)))
    if good:
        count_ok += 1
check("no selector on B_1, B_2 commutes with both faces (monodromy lemma)", count_ok == 0,
      f"sets with no compatible choice: {sorted(failing)}")
xor = frozenset({(0, 1), (1, 0)})
swap = lambda a: (a[1], a[0])
check("E6 example: swap fixes Sat(x xor y) and fixes neither solution",
      frozenset(swap(a) for a in xor) == xor and all(swap(a) != a for a in xor))

# ---------- 5. formulas: naturality of Sat, sigma, syntactic faces ------------
def rand_formula(n, depth):
    if depth == 0 or random.random() < 0.25:
        if n > 0 and random.random() < 0.8:
            return ('var', random.randrange(n))
        return ('const', random.randrange(2))
    op = random.choice(['not', 'and', 'or'])
    if op == 'not':
        return ('not', rand_formula(n, depth - 1))
    return (op, rand_formula(n, depth - 1), rand_formula(n, depth - 1))


def ev(f, a):
    k = f[0]
    if k == 'var':
        return a[f[1]]
    if k == 'const':
        return f[1]
    if k == 'not':
        return 1 - ev(f[1], a)
    if k == 'and':
        return ev(f[1], a) & ev(f[2], a)
    return ev(f[1], a) | ev(f[2], a)


def Sat(f, n):
    return frozenset(a for a in cube(n) if ev(f, a))


def subst(f, g):
    """g^*: F_n -> F_m for a cube map g: 2^m -> 2^n (list of n entries)."""
    k = f[0]
    if k == 'var':
        x = g[f[1]]
        return ('var', x[1]) if x[0] == 'v' else ('const', x[1])
    if k == 'const':
        return f
    if k == 'not':
        return ('not', subst(f[1], g))
    return (k, subst(f[1], g), subst(f[2], g))


def size(f):
    if f[0] in ('var', 'const'):
        return 1
    return 1 + sum(size(x) for x in f[1:])


ok_nat, ok_size = True, True
for _ in range(300):
    n = random.randrange(0, 4)
    m = random.randrange(0, 4)
    f = rand_formula(n, 4)
    g = random.choice(cube_maps(m, n)) if n > 0 or True else None
    if Sat(subst(f, g), m) != inv(g, m, Sat(f, n)):
        ok_nat = False
    if size(subst(f, g)) != size(f):
        ok_size = False
check("Sat(g^* phi) = g^{-1} Sat(phi) for random phi and cube maps g (300 trials)", ok_nat)
check("size(g^* phi) = size(phi): cube maps preserve formula size", ok_size)


def sigma_rec(f, n, choose):
    if n == 0:
        return ev(f, ())
    i = choose(n)
    return sigma_rec(subst(f, cubical_face(i, 0, n)), n - 1, choose) | \
        sigma_rec(subst(f, cubical_face(i, 1, n)), n - 1, choose)


ok = True
for _ in range(200):
    n = random.randrange(0, 4)
    f = rand_formula(n, 4)
    want = 1 if Sat(f, n) else 0
    for choose in (lambda n: n, lambda n: 1, lambda n: random.randrange(1, n + 1)):
        if sigma_rec(f, n, choose) != want:
            ok = False
check("sigma (any choice of split variable) equals [Sat(phi) nonempty] (200 trials)", ok)


def synface(i, n, f):
    return ('or', subst(f, cubical_face(i, 0, n)), subst(f, cubical_face(i, 1, n)))


def acnorm(f):
    k = f[0]
    if k in ('var', 'const'):
        return f
    if k == 'not':
        return ('not', acnorm(f[1]))
    if k == 'and':
        return ('and', acnorm(f[1]), acnorm(f[2]))
    items = []

    def flat(h):
        if h[0] == 'or':
            flat(h[1])
            flat(h[2])
        else:
            items.append(acnorm(h))
    flat(f)
    return ('OR', tuple(sorted(items, key=repr)))


ok_sem, ok_ac, ok_dbl = True, True, True
syn_diff = 0
for _ in range(300):
    n = random.randrange(2, 4)
    f = rand_formula(n, 4)
    for i in range(1, n + 1):
        if Sat(synface(i, n, f), n - 1) != d(i, n, Sat(f, n)):
            ok_sem = False
        if size(synface(i, n, f)) != 2 * size(f) + 1:
            ok_dbl = False
    for j in range(1, n + 1):
        for i in range(1, j):
            a = synface(i, n - 1, synface(j, n, f))
            b = synface(j - 1, n - 1, synface(i, n, f))
            if a != b:
                syn_diff += 1
            if acnorm(a) != acnorm(b):
                ok_ac = False
check("Sat(phi[0] or phi[1]) = d_i Sat(phi) (syntactic face is a lift of d_i)", ok_sem)
check("size of syntactic face = 2 size + 1", ok_dbl)
check("syntactic d_i d_j = d_{j-1} d_i modulo AC of 'or'", ok_ac)
check("syntactic d_i d_j != d_{j-1} d_i as raw terms in some trials", syn_diff > 0, f"{syn_diff} raw mismatches")
x1, x2 = ('var', 0), ('var', 1)
f0 = ('and', x1, ('not', x2))
a = synface(1, 1, synface(2, 2, f0))
b = synface(1, 1, synface(1, 2, f0))
check("explicit raw mismatch for phi = x1 and not x2", a != b and acnorm(a) == acnorm(b))

# ---------- 6. Davis-Putnam elimination ---------------------------------------
def cnf_sat(cls, n):
    return frozenset(a for a in cube(n) if all(any(a[v] == (1 if pos else 0) for v, pos in c) for c in cls))


ok = True
for _ in range(200):
    n = random.randrange(1, 5)
    cls = []
    for _c in range(random.randrange(0, 7)):
        vs = random.sample(range(n), random.randrange(1, n + 1))
        cls.append(frozenset((v, random.random() < 0.5) for v in vs))
    i = random.randrange(n)
    rest = [c for c in cls if (i, True) not in c and (i, False) not in c]
    pos = [c - {(i, True)} for c in cls if (i, True) in c and (i, False) not in c]
    neg = [c - {(i, False)} for c in cls if (i, False) in c and (i, True) not in c]
    res = [p | q for p in pos for q in neg]
    new = rest + res
    renum = lambda c: frozenset((v if v < i else v - 1, pp) for v, pp in c)
    lhs = cnf_sat([renum(c) for c in new], n - 1)
    rhs = d(i + 1, n, cnf_sat(cls, n)) if n <= 3 else frozenset(
        tuple(a[:i] + a[i + 1:]) for a in cnf_sat(cls, n))
    if lhs != rhs:
        ok = False
check("Davis-Putnam: exists x_i of a CNF = clauses without x_i plus all resolvents on x_i (200 trials)", ok)

# ---------- 7. co-clone counterexample -----------------------------------------
N = 4
Eq = {n: frozenset({(0,) * n, (1,) * n}) for n in range(1, N + 1)}
Gamma = set(Eq.values()) | {frozenset({()})}
ok = True
for R in list(Gamma):
    n = len(next(iter(R)))
    for i in range(1, n + 1):
        if d(i, n, R) not in Gamma:
            ok = False
    if n + 1 <= N and n >= 1:
        for i in range(1, n + 1):
            if s(i, n, R) not in Gamma:
                ok = False
    for perm in itertools.permutations(range(n)):
        if frozenset(tuple(a[p] for p in perm) for a in R) not in Gamma:
            ok = False
    for R2 in Gamma:
        if len(next(iter(R2))) == n and (R & R2) not in Gamma:
            ok = False
full2 = frozenset(cube(2))
check("Gamma = {Eq_n} closed under cap, exists, identification (direct image), permutation; contains Eq_2",
      ok and Eq[2] in Gamma)
check("but 2^2 = cylindrification of Eq_1 is not in Gamma, so Gamma is not a co-clone",
      full2 not in Gamma and inv([('v', 0)], 2, Eq[1]) == full2)

# ---------- 8. cubical B is cosk_0(2): g^{-1} is precomposition of characteristic maps
ok = True
for m in range(0, 3):
    for n in range(0, 3):
        for g in cube_maps(m, n):
            for S in B[n]:
                chi = {b: (1 if b in S else 0) for b in cube(n)}
                pre = frozenset(a for a in cube(m) if chi[apply_cube(g, a)] == 1)
                if pre != inv(g, m, S):
                    ok = False
check("cubical action on B is precomposition chi_S o g (B = cosk_0(2) levelwise)", ok)

print()
print("FAILURES:", FAIL if FAIL else "none")
