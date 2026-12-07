#!/usr/bin/env python3
"""Independent audit check for S-01 ("SAT as augmentation").

Written by the auditor without reading checks/S-01_identities_check.py.
Encoding (record indexing, 1-based variables):
  - an assignment in 2^n is a tuple of n bits, coordinate k at position k-1;
  - an element of B_n is a frozenset of assignments;
  - a map u: [m] ~> [n] of K / Sub_0 / Fin is a tuple of length m whose entries are
    in {1..n} or None (None = the constant 0, written bottom in the note);
  - Kleisli composition (v o u)(k) = None if u(k) is None else v(u(k)).
  - B_ex(u)(S) = { u^#(a) : a in S }, u^#(a)(k) = a(u(k)) or 0.
Pure Python 3, no randomness except in section P (fixed seed).
"""
import itertools
import random

FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ((" : " + str(info)) if info else ""))
    if not ok:
        FAILS.append(name)


def cube(n):
    return list(itertools.product((0, 1), repeat=n))


def powerset(xs):
    xs = list(xs)
    out = []
    for r in range(len(xs) + 1):
        for c in itertools.combinations(xs, r):
            out.append(frozenset(c))
    return out


BN = {n: powerset(cube(n)) for n in range(0, 4)}


def sharp(u, a):
    return tuple(a[x - 1] if x is not None else 0 for x in u)


def bex(u, S):
    return frozenset(sharp(u, a) for a in S)


def kcomp(v, u):
    """v o u : first u then v (Kleisli)."""
    return tuple(None if x is None else v[x - 1] for x in u)


def monotone_K(m, n):
    """monotone maps [m] -> {bottom < 1 < ... < n}."""
    vals = [None] + list(range(1, n + 1))
    out = []
    for c in itertools.combinations_with_replacement(range(n + 1), m):
        out.append(tuple(vals[i] for i in c))
    return out


def monotone_D(m, n):
    return [u for u in monotone_K(m, n) if None not in u]


def delta(n, i):  # [n-1] -> [n], misses i
    return tuple(k if k < i else k + 1 for k in range(1, n))


def sigma(n, j):  # [n+1] -> [n], hits j twice
    return tuple(k if k <= j else k - 1 for k in range(1, n + 2))


def tau(n):  # [n+1] ~> [n], 1 -> bottom, k+1 -> k
    return tuple([None] + list(range(1, n + 1)))


def d(n, i, S):
    return bex(delta(n, i), S)


def s(n, j, S):
    return bex(sigma(n, j), S)


def t(n, S):
    return bex(tau(n), S)


# ---------------------------------------------------------------- A. map identities
ok = True
bad = []
for n in range(2, 6):
    for j in range(2, n + 1):
        for i in range(1, j):
            if kcomp(delta(n, j), delta(n - 1, i)) != kcomp(delta(n, i), delta(n - 1, j - 1)):
                ok = False; bad.append(("S1", n, i, j))
check("A1 S1 map identity delta_j delta_i = delta_i delta_{j-1}, i<j, n<=5", ok, bad)

ok = True; bad = []
for n in range(1, 6):
    for j in range(1, n + 1):
        for i in range(1, n + 2):
            # d_i s_j on B_n: sigma_j: [n+1]->[n], delta_i: [n]->[n+1]
            lhs = kcomp(sigma(n, j), delta(n + 1, i))
            if i < j:
                rhs = kcomp(delta(n, i), sigma(n - 1, j - 1))
            elif i == j or i == j + 1:
                rhs = tuple(range(1, n + 1))
            else:
                rhs = kcomp(delta(n, i - 1), sigma(n - 1, j))
            if lhs != rhs:
                ok = False; bad.append((n, i, j))
check("A2 S2,S3,S4 map identities, n<=5", ok, bad)

ok = True; bad = []
for n in range(1, 6):
    for j in range(1, n + 1):
        for i in range(1, j + 1):
            # s_i s_j on B_n: sigma_j:[n+1]->[n], sigma_i:[n+2]->[n+1]
            lhs = kcomp(sigma(n, j), sigma(n + 1, i))
            rhs = kcomp(sigma(n, i), sigma(n + 1, j + 1))
            if lhs != rhs:
                ok = False; bad.append((n, i, j))
check("A3 S5 map identity sigma_j sigma_i = sigma_i sigma_{j+1}, i<=j, n<=5", ok, bad)

# extra degeneracy map identities in K
ok = True; bad = []
for n in range(0, 6):
    if kcomp(tau(n), delta(n + 1, 1)) != tuple(range(1, n + 1)):
        ok = False; bad.append(("E1", n))
    for j in range(1, n + 1):
        lhs = kcomp(tau(n), delta(n + 1, j + 1))
        rhs = kcomp(delta(n, j), tau(n - 1))
        if lhs != rhs:
            ok = False; bad.append(("E2", n, j))
        lhs = kcomp(tau(n), sigma(n + 1, j + 1))
        rhs = kcomp(sigma(n, j), tau(n + 1))
        if lhs != rhs:
            ok = False; bad.append(("E3", n, j))
    if kcomp(tau(n), sigma(n + 1, 1)) != kcomp(tau(n), tau(n + 1)):
        ok = False; bad.append(("E4", n))
check("A4 E1-E4 map identities in K, n<=5", ok, bad)

# the explicit values of the E2 map, to compare with the note's proof of 7.3
n, j = 4, 2
e2 = kcomp(tau(n), delta(n + 1, j + 1))
print("INFO E2 map tau_n delta_{j+1} for n=4, j=2 (domain [4], entries in {None}+[4]):", e2)
check("A5 E2 map is [n]~>[n] with k -> k for k>j (note's proof says [n]~>[n-1], k -> k-2)",
      len(e2) == n and all(e2[k - 1] == k for k in range(j + 1, n + 1)))

# ---------------------------------------------------------------- B. identities on B
ok = True
for n in range(2, 4):
    for S in BN[n]:
        for j in range(2, n + 1):
            for i in range(1, j):
                if d(n - 1, i, d(n, j, S)) != d(n - 1, j - 1, d(n, i, S)):
                    ok = False
check("B1 S1 on all S in B_n, n<=3", ok)

ok = True
for n in range(1, 4):
    for S in BN[n]:
        for j in range(1, n + 1):
            sj = s(n, j, S)
            for i in range(1, n + 2):
                lhs = d(n + 1, i, sj)
                if i < j:
                    rhs = s(n - 1, j - 1, d(n, i, S))
                elif i in (j, j + 1):
                    rhs = S
                else:
                    rhs = s(n - 1, j, d(n, i - 1, S))
                if lhs != rhs:
                    ok = False
            for i in range(1, j + 1):
                if s(n + 1, i, sj) != s(n + 1, j + 1, s(n, i, S)):
                    ok = False
check("B2 S2-S5 on all S in B_n, n<=3", ok)

ok = True
for n in range(0, 4):
    for S in BN[n]:
        tS = t(n, S)
        if tS != frozenset((0,) + a for a in S):
            ok = False
        if d(n + 1, 1, tS) != S:
            ok = False
        for j in range(1, n + 1):
            if d(n + 1, j + 1, tS) != t(n - 1, d(n, j, S)):
                ok = False
            if s(n + 1, j + 1, tS) != t(n + 1, s(n, j, S)):
                ok = False
        if s(n + 1, 1, tS) != t(n + 1, tS):
            ok = False
check("B3 E1-E4 on all S in B_n, n<=3, and t_n(S) = {(0,a)}", ok)

# non-uniqueness: the constant 1 gives a second extra degeneracy
ok = True
t1 = lambda n, S: frozenset((1,) + a for a in S)
for n in range(0, 4):
    for S in BN[n]:
        tS = t1(n, S)
        if d(n + 1, 1, tS) != S:
            ok = False
        for j in range(1, n + 1):
            if d(n + 1, j + 1, tS) != t1(n - 1, d(n, j, S)):
                ok = False
            if s(n + 1, j + 1, tS) != t1(n + 1, s(n, j, S)):
                ok = False
        if s(n + 1, 1, tS) != t1(n + 1, tS):
            ok = False
check("B4 'first variable fixed to 1' also satisfies E1-E4 (extra degeneracy not unique)", ok)

# augmentation
ok = all((bex((), S) == frozenset({()})) == (len(S) > 0) for n in range(4) for S in BN[n])
check("B5 augmentation B_n -> B_0 is non-emptiness, n<=3", ok)

# ---------------------------------------------------------------- C. functoriality on K
ok = True
for m in range(0, 4):
    for n in range(0, 4):
        for p in range(0, 4):
            for u in monotone_K(m, n):
                for v in monotone_K(n, p):
                    vu = kcomp(v, u)
                    # composite is monotone in K
                    if vu not in set(monotone_K(m, p)):
                        ok = False
                    for S in BN[p]:
                        if bex(vu, S) != bex(u, bex(v, S)):
                            ok = False
check("C1 K closed under Kleisli composition and B_ex(v o u) = B_ex(u) B_ex(v), levels<=3", ok)

# ---------------------------------------------------------------- D. adjoint triple
def cube_maps(m, n):
    """cube maps 2^m -> 2^n as coordinate lists, entry j in 1..m or ('c',0/1)."""
    choices = [("v", j) for j in range(1, m + 1)] + [("c", 0), ("c", 1)]
    return list(itertools.product(choices, repeat=n))


def apply_cube(g, a):
    return tuple(a[x - 1] if tag == "v" else x for (tag, x) in g)


def image(f, T):
    return frozenset(f(x) for x in T)


def preimage(f, dom, S):
    return frozenset(x for x in dom if f(x) in S)


def forall_(f, dom, cod, T):
    return frozenset(y for y in cod if all(x in T for x in dom if f(x) == y))


ok_gal = ok_tri = ok_frob = True
for m in range(0, 3):
    for n in range(0, 3):
        A, A2 = cube(m), cube(n)
        PA, PA2 = powerset(A), powerset(A2)
        for g in cube_maps(m, n):
            f = lambda a, g=g: apply_cube(g, a)
            ex = lambda T: image(f, T)
            pre = lambda S: preimage(f, A, S)
            fa = lambda T: forall_(f, A, A2, T)
            for T in PA:
                for S in PA2:
                    if (ex(T) <= S) != (T <= pre(S)):
                        ok_gal = False
                    if (pre(S) <= T) != (S <= fa(T)):
                        ok_gal = False
                    if ex(T & pre(S)) != (ex(T) & S):
                        ok_frob = False
            for T in PA:
                if not (T <= pre(ex(T)) and pre(fa(T)) <= T):
                    ok_tri = False
                if ex(pre(ex(T))) != ex(T) or fa(pre(fa(T))) != fa(T):
                    ok_tri = False
            for S in PA2:
                if not (ex(pre(S)) <= S and S <= fa(pre(S))):
                    ok_tri = False
                if pre(ex(pre(S))) != pre(S) or pre(fa(pre(S))) != pre(S):
                    ok_tri = False
check("D1 exists_g -| g^-1 -| forall_g for all cube maps m,n<=2", ok_gal)
check("D2 units/counits are inclusions; four triangle equalities", ok_tri)
check("D3 Frobenius for all cube maps m,n<=2", ok_frob)

# Beck-Chevalley on set pullbacks of all pairs of cube maps into 2^k, dims<=2
ok = True
count = 0
for k in range(0, 3):
    Z = cube(k)
    for mx in range(0, 3):
        for my in range(0, 3):
            X, Y = cube(mx), cube(my)
            for fg in cube_maps(mx, k):
                for gg in cube_maps(my, k):
                    f = lambda a, fg=fg: apply_cube(fg, a)
                    g = lambda a, gg=gg: apply_cube(gg, a)
                    P = [(x, y) for x in X for y in Y if f(x) == g(y)]
                    for T in powerset(Y):
                        lhs = preimage(f, X, image(g, T))
                        rhs = frozenset(p[0] for p in P if p[1] in T)
                        count += 1
                        if lhs != rhs:
                            ok = False
check("D4 Beck-Chevalley f^-1 exists_g = exists_p q^-1 on all set pullbacks, dims<=2", ok, count)

# 0,1 : 2^0 -> 2^1 have no commuting cone in the cube category
check("D5 constants 0,1: 2^0 -> 2^1 differ on the (nonempty) 2^0, so no cone",
      apply_cube((("c", 0),), ()) != apply_cube((("c", 1),), ()))

# ---------------------------------------------------------------- F. homotopy H
def alphas(n):
    return [tuple([0] * k + [1] * (n - k)) for k in range(n + 1)]


def H(alpha, S):
    return frozenset(tuple(a[k] if alpha[k] == 1 else 0 for k in range(len(alpha))) for a in S)


ok_nat = ok_end = ok_rel = True
for n in range(1, 4):
    for S in BN[n]:
        for al in alphas(n):
            for m in range(1, 4):
                for th in monotone_D(m, n):
                    al_th = tuple(al[x - 1] for x in th)
                    if H(al_th, bex(th, S)) != bex(th, H(al, S)):
                        ok_nat = False
        if H(tuple([1] * n), S) != S:
            ok_end = False
        iota = frozenset({tuple([0] * n)}) if S else frozenset()
        if H(tuple([0] * n), S) != iota:
            ok_end = False
    for al in alphas(n):
        for S in (frozenset(), frozenset({tuple([0] * n)})):
            if H(al, S) != S:
                ok_rel = False
check("F1 H is simplicial: H(alpha theta, theta^ex S) = theta^ex H(alpha,S), levels 1..3", ok_nat)
check("F2 H(1,-) = id, H(0,-) = iota eps", ok_end)
check("F3 H constant on the image of iota", ok_rel)

# 7.8: naturality under all functions (Fin) and under Sub_0 maps, alpha arbitrary
def all_maps_sub0(m, n):
    return list(itertools.product([None] + list(range(1, n + 1)), repeat=m))


ok_fin = True
ok_sub0 = {0: True, 1: True}
for n in range(0, 4):
    for S in BN[n]:
        for al in itertools.product((0, 1), repeat=n):
            HS = H(al, S)
            for m in range(0, 4):
                for u in all_maps_sub0(m, n):
                    for bot in (0, 1):
                        al_u = tuple(bot if x is None else al[x - 1] for x in u)
                        if H(al_u, bex(u, S)) != bex(u, HS):
                            if None in u:
                                ok_sub0[bot] = False
                            else:
                                ok_fin = False
check("F4 (7.8) H natural under all functions of contexts (Fin), levels<=3", ok_fin)
check("F5 (7.8) H natural under Sub_0 maps, interval extended by alpha(0):=0", ok_sub0[0])
check("F6 (7.8) H natural under Sub_0 maps, interval extended by alpha(0):=1", ok_sub0[1])

# 7.9.1: the same homotopy on pointed solution sets E, natural under all Sub_0 maps;
# alpha = 0 gives the single point ({0^n}, 0^n)
ok = True
for n in range(1, 4):
    for S in BN[n]:
        for a in S:
            for al in itertools.product((0, 1), repeat=n):
                HE = (H(al, S), tuple(a[k] if al[k] else 0 for k in range(n)))
                for m in range(0, 4):
                    for u in all_maps_sub0(m, n):
                        al_u = tuple(0 if x is None else al[x - 1] for x in u)
                        lhs = (H(al_u, bex(u, S)), tuple(
                            sharp(u, a)[k] if al_u[k] else 0 for k in range(m)))
                        if lhs != (bex(u, HE[0]), sharp(u, HE[1])):
                            ok = False
            if (H(tuple([0] * n), S), tuple([0] * n)) != (frozenset({tuple([0] * n)}), tuple([0] * n)):
                ok = False
check("F7 (7.9.1) homotopy on E natural under Sub_0 maps; alpha=0 lands on ({0^n},0^n)", ok)

# the 'section up to homotopy' of 7.9: constant section c(S) = ({0^n},0^n) satisfies
# pi c = H(0,-) on nonempty S, so pi c is homotopic to id by H
ok = all(H(tuple([0] * n), S) == frozenset({tuple([0] * n)})
         for n in range(1, 4) for S in BN[n] if S)
check("F8 pi o (constant section) = H(0,-) on nonempty sets (section up to homotopy)", ok)

# ---------------------------------------------------------------- H. chain contraction
def bd(n, chain):
    out = {}
    for S, c in chain.items():
        for i in range(1, n + 1):
            T = d(n, i, S)
            out[T] = out.get(T, 0) + (-1) ** (i - 1) * c
    return {k: v for k, v in out.items() if v}


def tch(n, chain):
    out = {}
    for S, c in chain.items():
        T = t(n, S)
        out[T] = out.get(T, 0) + c
    return {k: v for k, v in out.items() if v}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


ok = ok2 = True
for n in range(0, 4):
    for S in BN[n]:
        e = {S: 1}
        lhs = bd(n + 1, tch(n, e))
        if n >= 1:
            lhs = add(lhs, tch(n - 1, bd(n, e)))
        if lhs != e:
            ok = False
        if n >= 2 and bd(n - 1, bd(n, e)) != {}:
            ok2 = False
check("H1 bd t + t bd = id on Z[B_n], n<=3 (bd = 0 on Z[B_0])", ok)
check("H2 bd bd = 0, n<=3", ok2)

# ---------------------------------------------------------------- I. pi_0 and fibres
parent = {S: S for S in BN[1]}


def find(x):
    while parent[x] != x:
        x = parent[x]
    return x


for e in BN[2]:
    a, b = find(d(2, 1, e)), find(d(2, 2, e))
    parent[a] = b
classes = {}
for S in BN[1]:
    classes.setdefault(find(S), []).append(sorted(S))
check("I1 pi_0(X) has two classes: {empty} and the nonempty sets", len(classes) == 2,
      sorted(classes.values()))


def degen_of_vertex(v, n):
    return bex(tuple([1] * n), v)


ok = True
for n in range(1, 4):
    f0 = [(degen_of_vertex(frozenset({(0,)}), n), a) for a in degen_of_vertex(frozenset({(0,)}), n)]
    f01 = [(degen_of_vertex(frozenset({(0,), (1,)}), n), a)
           for a in degen_of_vertex(frozenset({(0,), (1,)}), n)]
    if len(f0) != 1 or len(f01) != 2:
        ok = False
check("I2 fibre of pi over {0} has 1 simplex per level, over {0,1} has 2, levels 1..3", ok)

# unique path lifting fails along the edge {00,01} from {0} to {0,1}
e = frozenset({(0, 0), (0, 1)})
lifts = [a for a in e if a[0] == 0]
check("I3 edge {00,01}: d1 = {0,1}, d2 = {0}; the vertex ({0},0) has 2 lifts (pi not a covering)",
      d(2, 1, e) == frozenset({(0,), (1,)}) and d(2, 2, e) == frozenset({(0,)}) and len(lifts) == 2)

# ---------------------------------------------------------------- J/K. selectors
S = frozenset({(0, 1), (1, 0)})
ok = True
for choice in S:
    for c1 in [(0,), (1,)]:
        if (choice[1],) == c1 and (choice[0],) == c1:
            ok = False
check("J1 monodromy: no choice of s(S), s{0,1} with s(d_i S) = d_i s(S), i=1,2", ok)
swapS = bex((2, 1), S)
check("K1 E6 on solution sets: swap fixes {01,10}, fixes neither solution",
      swapS == S and all(sharp((2, 1), a) != a for a in S))

# ---------------------------------------------------------------- L. least solution
def lexmin(S):
    return min(S)


nat = {}
for n in range(1, 5):
    BNn = powerset(cube(n)) if n == 4 else BN[n]
    nonempty = [S for S in BNn if S]
    for m in range(1, 5):
        for r in monotone_D(m, n):
            good = all(lexmin(bex(r, S)) == sharp(r, lexmin(S)) for S in nonempty)
            nat[(m, n, r)] = good
pred = {k: (set(k[2]) == set(range(1, max(k[2]) + 1))) for k in nat}
check("L1 lex-least solution commutes with B_ex(r), r monotone [m]->[n], m,n<=4, "
      "iff image(r) is an initial segment", all(nat[k] == pred[k] for k in nat))
nontriv = [k for k in nat if nat[k] and not (k[0] == k[1] and k[2] == tuple(range(1, k[1] + 1)))]
check("L2 lex-least is natural for non-identity maps (e.g. last face, all degeneracies)",
      len(nontriv) > 0, "%d non-identity maps, e.g. %s" % (len(nontriv), nontriv[:4]))
check("L3 lex-least fails for the first face on {01,10}",
      lexmin(d(2, 1, S)) != (lexmin(S)[1],) and lexmin(d(2, 2, S)) == (lexmin(S)[0],))
# degeneracies and last faces explicitly
ok = all(nat[(n + 1, n, sigma(n, j))] for n in range(1, 4) for j in range(1, n + 1))
ok = ok and all(nat[(n - 1, n, delta(n, n))] for n in range(2, 5))
check("L4 lex-least commutes with every degeneracy s_j and every last face d_n", ok)
# substitution reading: inverse image along monotone injections (adding dummy variables)
ok = True
for m in range(1, 4):
    for n in range(m, 5):
        for r in monotone_D(m, n):
            if len(set(r)) != m:
                continue
            for Sm in BN[m]:
                if not Sm:
                    continue
                pre = frozenset(a for a in cube(n) if sharp(r, a) in Sm)
                if sharp(r, lexmin(pre)) != lexmin(Sm):
                    ok = False
check("L5 lex-least natural under inverse image along all monotone injections (dummy variables)", ok)

# ---------------------------------------------------------------- N. co-clone example
def Eq(n):
    return frozenset({tuple([0] * n), tuple([1] * n)})


Gamma = {n: [Eq(n)] if n >= 1 else [frozenset({()})] for n in range(0, 6)}
inG = lambda R, n: R in Gamma[n]
ok = True
for n in range(0, 5):
    for R in Gamma[n]:
        for R2 in Gamma[n]:
            ok &= inG(R & R2, n)
        for i in range(1, n + 1):
            ok &= inG(d(n, i, R), n - 1)
        for perm in itertools.permutations(range(1, n + 1)):
            ok &= inG(bex(perm, R), n)
        for j in range(1, n + 1):  # direct image along monotone surjection
            ok &= inG(s(n, j, R), n + 1)
        if n >= 2:  # identification R(x,x,y): inverse image along the diagonal
            for i in range(1, n):
                diag = sigma(n - 1, i)  # [n] -> [n-1]
                pre = frozenset(a for a in cube(n - 1) if sharp(diag, a) in R)
                ok &= inG(pre, n - 1)
check("N1 Gamma={Eq_n} u {{()}} closed under same-arity cap, exists, permutations, "
      "direct-image identification AND inverse-image identification R(x,x,y)", ok)
cyl = frozenset(a for a in cube(2) if (a[1],) in Eq(1))
check("N2 adding a dummy variable to Eq_1 gives 2^2, not in Gamma", cyl == frozenset(cube(2))
      and not inG(cyl, 2))

# ---------------------------------------------------------------- O. cubical homotopy 8.2(b)
ok = True
for m in range(0, 3):
    for n in range(0, 3):
        Iint = [("v", j) for j in range(1, n + 1)] + [("c", 0), ("c", 1)]
        for g in cube_maps(m, n):
            for Sx in powerset(cube(n)):
                for iv in Iint:
                    ev = lambda a, iv=iv: a[iv[1] - 1] if iv[0] == "v" else iv[1]
                    h = frozenset(a for a in Sx if ev(a) == 0)
                    # pull back along g: B^*(g) and I(g)
                    gS = frozenset(b for b in cube(m) if apply_cube(g, b) in Sx)
                    giv = g[iv[1] - 1] if iv[0] == "v" else iv
                    evg = lambda b, giv=giv: b[giv[1] - 1] if giv[0] == "v" else giv[1]
                    hg = frozenset(b for b in gS if evg(b) == 0)
                    if hg != frozenset(b for b in cube(m) if apply_cube(g, b) in h):
                        ok = False
check("O1 8.2(b): h(S, i) = S cap {i = 0} is a map of presheaves on the cube category, m,n<=2", ok)

# ---------------------------------------------------------------- P. formulas
random.seed(20261207)


def rand_formula(n, depth):
    if depth == 0 or random.random() < 0.25:
        r = random.randrange(n + 2)
        return ("var", r + 1) if r < n else ("const", r - n)
    op = random.choice(["not", "and", "or"])
    if op == "not":
        return ("not", rand_formula(n, depth - 1))
    return (op, rand_formula(n, depth - 1), rand_formula(n, depth - 1))


def ev(phi, a):
    tag = phi[0]
    if tag == "var":
        return a[phi[1] - 1]
    if tag == "const":
        return phi[1]
    if tag == "not":
        return 1 - ev(phi[1], a)
    x, y = ev(phi[1], a), ev(phi[2], a)
    return x & y if tag == "and" else x | y


def sat(phi, n):
    return frozenset(a for a in cube(n) if ev(phi, a) == 1)


def subst(phi, u):
    """u: [n] -> [m] u {('c',0),('c',1)}; returns formula over [m]."""
    tag = phi[0]
    if tag == "var":
        x = u[phi[1] - 1]
        return ("const", x[1]) if isinstance(x, tuple) else ("var", x)
    if tag == "const":
        return phi
    if tag == "not":
        return ("not", subst(phi[1], u))
    return (tag, subst(phi[1], u), subst(phi[2], u))


def size(phi):
    return 1 + sum(size(c) for c in phi[1:] if isinstance(c, tuple))


def restrict(phi, n, i, c):  # x_i := c, renumber, result over [n-1]
    u = [k if k < i else k - 1 for k in range(1, n + 1)]
    u[i - 1] = ("c", c)
    return subst(phi, u)


def ex_syn(phi, n, i):
    return ("or", restrict(phi, n, i, 0), restrict(phi, n, i, 1))


def ac_normal(phi):
    tag = phi[0]
    if tag in ("var", "const"):
        return phi
    if tag == "not":
        return ("not", ac_normal(phi[1]))
    if tag == "and":
        return ("and", ac_normal(phi[1]), ac_normal(phi[2]))
    # flatten or, sort
    items = []
    stack = [phi]
    while stack:
        p = stack.pop()
        if p[0] == "or":
            stack.extend([p[1], p[2]])
        else:
            items.append(ac_normal(p))
    return ("OR", tuple(sorted(items, key=repr)))


ok_nat = ok_size = ok_face = ok_ac = True
raw_diff = 0
ok_sigma = True
for trial in range(300):
    n = random.randrange(1, 4)
    phi = rand_formula(n, 4)
    m = random.randrange(0, 4)
    u = tuple(random.choice(list(range(1, m + 1)) + [("c", 0), ("c", 1)]) for _ in range(n))
    # g = u^#: 2^m -> 2^n
    gsh = lambda b: tuple(b[x - 1] if not isinstance(x, tuple) else x[1] for x in u)
    if sat(subst(phi, u), m) != frozenset(b for b in cube(m) if gsh(b) in sat(phi, n)):
        ok_nat = False
    if size(subst(phi, u)) != size(phi):
        ok_size = False
    for i in range(1, n + 1):
        e = ex_syn(phi, n, i)
        if sat(e, n - 1) != d(n, i, sat(phi, n)):
            ok_face = False
        if size(e) != 2 * size(phi) + 1:
            ok_size = False
    if n >= 2:
        for j in range(2, n + 1):
            for i in range(1, j):
                lhs = ex_syn(ex_syn(phi, n, j), n - 1, i)
                rhs = ex_syn(ex_syn(phi, n, i), n - 1, j - 1)
                if ac_normal(lhs) != ac_normal(rhs):
                    ok_ac = False
                if lhs != rhs:
                    raw_diff += 1
    # sigma recursion with split variable chosen at random at each level
    def sig(phi, n):
        if n == 0:
            return ev(phi, ())
        i = random.randrange(1, n + 1)
        return sig(restrict(phi, n, i, 0), n - 1) | sig(restrict(phi, n, i, 1), n - 1)
    if sig(phi, n) != (1 if sat(phi, n) else 0):
        ok_sigma = False
check("P1 Sat(u_! phi) = (u^#)^-1 Sat(phi), 300 random formulas and substitutions", ok_nat)
check("P2 substitution preserves size; syntactic face has size 2|phi|+1", ok_size)
check("P3 Sat(exists_i phi) = d_i Sat(phi)", ok_face)
check("P4 syntactic d_i d_j = d_{j-1} d_i modulo AC of or; raw differences exist", ok_ac and raw_diff > 0,
      raw_diff)
check("P5 sigma recursion with random split variables = non-emptiness of Sat", ok_sigma)
phi = ("and", ("var", 1), ("not", ("var", 2)))
lhs = ex_syn(ex_syn(phi, 2, 2), 1, 1)
rhs = ex_syn(ex_syn(phi, 2, 1), 1, 1)
check("P6 phi = x1 and not x2: raw terms differ, AC normal forms agree",
      lhs != rhs and ac_normal(lhs) == ac_normal(rhs))

# Davis-Putnam on random CNFs (clauses as sets of literals)
ok = True
for trial in range(300):
    n = random.randrange(1, 5)
    clauses = []
    for _ in range(random.randrange(0, 6)):
        k = random.randrange(1, 4)
        cl = frozenset((random.randrange(1, n + 1), random.randrange(2)) for _ in range(k))
        clauses.append(cl)
    evc = lambda cls, a: all(any(a[v - 1] == pol for (v, pol) in cl) for cl in cls)
    S0 = frozenset(a for a in cube(n) if evc(clauses, a))
    i = random.randrange(1, n + 1)
    taut = lambda cl: any((v, 1 - p) in cl for (v, p) in cl)
    cls = [cl for cl in clauses if not taut(cl)]
    c0 = [cl for cl in cls if all(v != i for (v, p) in cl)]
    pos = [frozenset(l for l in cl if l[0] != i) for cl in cls if (i, 1) in cl]
    neg = [frozenset(l for l in cl if l[0] != i) for cl in cls if (i, 0) in cl]
    res = c0 + [A | C for A in pos for C in neg]
    ren = lambda cl: frozenset((v if v < i else v - 1, p) for (v, p) in cl)
    res = [ren(cl) for cl in res]
    S1 = frozenset(a for a in cube(n - 1) if evc(res, a))
    if S1 != d(n, i, S0):
        ok = False
check("P7 Davis-Putnam: d_i Sat(Phi) = Sat(Phi_0 and all resolvents), 300 random CNFs", ok)

# Scope of 7.9.2 versus STATE E6: on raw terms (no equations) a selector natural under
# all bijections exists: lex-least solution in the order of first occurrence of the
# variables in the term, unused variables set to 0.
def first_occ(phi, acc):
    if phi[0] == "var":
        if phi[1] not in acc:
            acc.append(phi[1])
    elif phi[0] != "const":
        for c in phi[1:]:
            first_occ(c, acc)
    return acc


def raw_selector(phi, n):
    order = first_occ(phi, [])
    sols = sat(phi, n)
    if not sols:
        return None
    return min(sols, key=lambda a: (tuple(a[v - 1] for v in order), a))


ok = True
tested = 0
for trial in range(400):
    n = random.randrange(1, 5)
    phi = rand_formula(n, 4)
    if not sat(phi, n):
        continue
    perm = list(range(1, n + 1))
    random.shuffle(perm)
    beta = tuple(perm)  # x_k -> x_beta(k)
    bphi = subst(phi, beta)
    sp = raw_selector(phi, n)
    # b with b o beta = s(phi): b(beta(k)) = sp(k)
    b = [0] * n
    for k in range(1, n + 1):
        b[beta[k - 1] - 1] = sp[k - 1]
    tested += 1
    if raw_selector(bphi, n) != tuple(b):
        ok = False
xor = ("or", ("and", ("var", 1), ("not", ("var", 2))), ("and", ("not", ("var", 1)), ("var", 2)))
sw = subst(xor, (2, 1))
check("K2 on raw terms a bijection-natural selector exists (first-occurrence lex-least); "
      "x xor y written as a term is not fixed by the swap",
      ok and sw != xor and raw_selector(xor, 2) == (0, 1) and raw_selector(sw, 2) == (1, 0),
      "%d random formulas and permutations" % tested)

print()
print("FAILURES: " + (", ".join(FAILS) if FAILS else "none"))
