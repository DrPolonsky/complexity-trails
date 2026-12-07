#!/usr/bin/env python3
"""Second audit of S-01: independent checks.

Written from the statements of notes/s/S-01-sat-as-augmentation.md (run 2) only;
no code taken from checks/S-01_identities_check.py or checks/audit_S-01_*.

Encoding (deliberately different from the builder's):
- an assignment a in 2^n is an int in [0, 2^n); variable k (1-based) is bit (n-k),
  so integer order is lex order with x_1 most significant;
- a solution set is a frozenset of ints;
- a map u: [m] ~> [n] of Sub is a tuple of length m, entry v >= 1 a variable of [n],
  0 the constant 0 (= bottom in K), -1 the constant 1;
- terms are nested tuples with variable NAMES (strings), contexts are tuples of names.
Run: python3 -I checks/audit2_S-01_check.py
"""
import itertools
import random

random.seed(20261207)
RESULTS = []


def check(name, ok, info=""):
    RESULTS.append(ok)
    print(("PASS " if ok else "FAIL ") + name + (" : " + info if info else ""))


# ---------- assignments and maps ----------
def bit(a, n, k):
    return (a >> (n - k)) & 1


def mk(bits):
    v = 0
    for b in bits:
        v = 2 * v + b
    return v


def sharp(u, n):
    """u^#: 2^n -> 2^m as a dict."""
    m = len(u)
    out = {}
    for a in range(1 << n):
        bs = []
        for k in range(m):
            v = u[k]
            bs.append(bit(a, n, v) if v >= 1 else (0 if v == 0 else 1))
        out[a] = mk(bs)
    return out


def Bex(u, n, S):
    sh = sharp(u, n)
    return frozenset(sh[a] for a in S)


def Bstar(u, n, S):
    """(u^#)^{-1} S, a subset of 2^n, for S a subset of 2^m."""
    sh = sharp(u, n)
    return frozenset(a for a in range(1 << n) if sh[a] in S)


def kl(v, u):
    """Kleisli composite v o u, u: [m]~>[n], v: [n]~>[p]."""
    return tuple(x if x <= 0 else v[x - 1] for x in u)


def delta(i, n):  # [n-1] -> [n], misses i
    return tuple(k if k < i else k + 1 for k in range(1, n))


def sigma(j, n):  # [n+1] -> [n], hits j twice
    return tuple(k if k <= j else k - 1 for k in range(1, n + 2))


def tau(n):  # [n+1] ~> [n], 1 -> bottom, k -> k-1
    return (0,) + tuple(range(1, n + 1))


def allsets(n):
    pts = list(range(1 << n))
    return [frozenset(c) for r in range(len(pts) + 1) for c in itertools.combinations(pts, r)]


BS = {n: allsets(n) for n in range(0, 4)}


# direct descriptions (not via maps), to cross-check the map encoding
def d_direct(i, n, S):
    return frozenset(mk([bit(a, n, k) for k in range(1, n + 1) if k != i]) for a in S)


def s_direct(j, n, S):
    out = set()
    for a in S:
        bs = []
        for k in range(1, n + 1):
            bs.append(bit(a, n, k))
            if k == j:
                bs.append(bit(a, n, k))
        out.add(mk(bs))
    return frozenset(out)


def t_direct(n, S):  # adjoin a first variable fixed to 0: the integer is unchanged
    return frozenset(S)


def t1_direct(n, S):  # first variable fixed to 1
    return frozenset(a + (1 << n) for a in S)


# ---------- A. extra degeneracy (Prop. 7.3) ----------
ok = True
for n in range(0, 9):
    if kl(tau(n), delta(1, n + 1)) != tuple(range(1, n + 1)):
        ok = False
    for j in range(1, n + 1):
        if kl(tau(n), delta(j + 1, n + 1)) != kl(delta(j, n), tau(n - 1)):
            ok = False
        if kl(tau(n), sigma(j + 1, n + 1)) != kl(sigma(j, n), tau(n + 1)):
            ok = False
    if kl(tau(n), sigma(1, n + 1)) != kl(tau(n), tau(n + 1)):
        ok = False
check("A1 E1-E4 as map identities in K (Kleisli), n<=8, all j", ok)

ok = True
for n in range(1, 9):
    for j in range(1, n + 1):
        lhs = kl(tau(n), delta(j + 1, n + 1))
        want = tuple(0 if k == 1 else (k - 1 if k <= j else k) for k in range(1, n + 1))
        if lhs != want or len(lhs) != n:
            ok = False
check("A2 E2 map is [n]~>[n]: 1->bot, k->k-1 (2<=k<=j), k->k (k>j), n<=8",
      ok, "n=4,j=2: " + str(kl(tau(4), delta(3, 5))))

# t_n = B_ex(tau_n) equals the direct description, and the face/degeneracy maps match
ok = True
for n in range(0, 4):
    for S in BS[n]:
        if Bex(tau(n), n, S) != t_direct(n, S):
            ok = False
        for i in range(1, n + 1):
            if Bex(delta(i, n), n, S) != d_direct(i, n, S):
                ok = False
            if Bex(sigma(i, n), n, S) != s_direct(i, n, S):
                ok = False
check("A3 B_ex(tau_n), B_ex(delta_i), B_ex(sigma_j) agree with the direct descriptions, n<=3, all S", ok)


def E_identities(t, nmax, sets):
    ok = True
    for n in range(0, nmax + 1):
        for S in sets(n):
            tS = t(n, S)
            if d_direct(1, n + 1, tS) != S:
                ok = False
            for j in range(1, n + 1):
                if d_direct(j + 1, n + 1, tS) != t(n - 1, d_direct(j, n, S)):
                    ok = False
                if s_direct(j + 1, n + 1, tS) != t(n + 1, s_direct(j, n, S)):
                    ok = False
            if s_direct(1, n + 1, tS) != t(n + 1, tS):
                ok = False
    return ok


def sets_upto4(n):
    if n <= 3:
        return BS[n]
    # n = 4: all 65536 subsets
    return (frozenset(a for a in range(16) if (mask >> a) & 1) for mask in range(1 << 16))


check("A4 E1-E4 on every S in B_n, n<=4 (direct descriptions)", E_identities(t_direct, 4, sets_upto4))
check("A5 Remark 7.3a: t'(S)={(1,a)} satisfies E1-E4, every S in B_n, n<=4", E_identities(t1_direct, 4, sets_upto4))

# mathlib fields, literally, in standard 0-based indexing: X_k = B_{k+1}, X.right = B_0,
# delta^std_i = d_{i+1}, sigma^std_i = s_{i+1}, s' = t_0, s n = t_{n+1}, f >> g = g o f
ok = True
eps1 = lambda S: d_direct(1, 1, S)
for S in BS[0]:
    if eps1(t_direct(0, S)) != S:  # s'_comp_eps
        ok = False
for S in BS[1]:  # s0_comp_delta1: s 0 >> delta 1 = hom.app [0] >> s'
    if d_direct(2, 2, t_direct(1, S)) != t_direct(0, eps1(S)):
        ok = False
for nn in range(0, 3):  # X_nn = B_{nn+1}
    N = nn + 1
    for S in BS[N] if N <= 3 else []:
        if d_direct(1, N + 1, t_direct(N, S)) != S:  # s_comp_delta0
            ok = False
for nn in range(0, 2):  # s_comp_delta: s(nn+1) >> delta(i.succ) = delta i >> s nn, i in Fin(nn+2)
    N = nn + 2  # X_{nn+1} = B_{nn+2}
    for S in BS[N]:
        for i in range(0, nn + 2):
            lhs = d_direct(i + 2, N + 1, t_direct(N, S))
            rhs = t_direct(N - 1, d_direct(i + 1, N, S))
            if lhs != rhs:
                ok = False
for nn in range(0, 3):  # s_comp_sigma: s nn >> sigma(i.succ) = sigma i >> s(nn+1), i in Fin(nn+1)
    N = nn + 1
    for S in BS[N]:
        for i in range(0, nn + 1):
            lhs = s_direct(i + 2, N + 1, t_direct(N, S))
            rhs = t_direct(N + 1, s_direct(i + 1, N, S))
            if lhs != rhs:
                ok = False
check("A6 the five mathlib ExtraDegeneracy equations, read literally with X_k=B_{k+1}, hold (levels <=3)", ok)

# ---------- B. chain contraction (Cor. 7.6) ----------
def bd(n, chain):  # Z[B_n] -> Z[B_{n-1}], sum (-1)^{i-1} d_i ; 0 on Z[B_0]
    out = {}
    if n == 0:
        return out
    for S, c in chain.items():
        for i in range(1, n + 1):
            T = d_direct(i, n, S)
            out[T] = out.get(T, 0) + c * (-1) ** (i - 1)
    return {k: v for k, v in out.items() if v}


def tch(n, chain):
    return {t_direct(n, S): c for S, c in chain.items()}


ok = True
cnt = 0
for n in range(0, 5):
    for S in sets_upto4(n):
        e = {S: 1}
        lhs = bd(n + 1, tch(n, e))
        rhs = tch(n - 1, bd(n, e)) if n >= 1 else {}
        tot = dict(lhs)
        for k, v in rhs.items():
            tot[k] = tot.get(k, 0) + v
        tot = {k: v for k, v in tot.items() if v}
        if tot != e:
            ok = False
        cnt += 1
check("B1 bd t + t bd = id on every basis element of Z[B_n], n<=4", ok, f"{cnt} basis elements")

# ---------- C. Prop. 7.12, least solution ----------
def monotone_maps(m, n):
    return [tuple(c) for c in itertools.combinations_with_replacement(range(1, n + 1), m)]


def initial(r):
    im = sorted(set(r))
    return im == list(range(1, len(im) + 1))


# Hand argument (auditor): l(r^ex S) = l(S) o r for all nonempty S  <=>  the point map
# p |-> p o r is monotone for lex order  <=>  it holds on all 2-element S. So checking
# all pairs is exact. Also exhaustive on all S for n <= 3.
ok = True
nmaps = 0
for n in range(0, 7):
    for m in range(0, 7):
        for r in monotone_maps(m, n):
            nmaps += 1
            sh = sharp(r, n)
            mono = all(sh[a] <= sh[b] for a in range(1 << n) for b in range(a + 1, 1 << n))
            if mono != initial(r):
                ok = False
check("C1 7.12.1: lex-least commutes with B_ex(r) iff im r is an initial segment; all monotone r, m,n<=6 (exact via pairs)",
      ok, f"{nmaps} maps")
ok = True
for n in range(0, 4):
    for m in range(0, 5):
        for r in monotone_maps(m, n):
            comm = all(min(Bex(r, n, S)) == sharp(r, n)[min(S)] for S in BS[n] if S)
            if comm != initial(r):
                ok = False
check("C2 7.12.1 exhaustive on all nonempty S, n<=3, m<=4", ok)
# the counterexample of the 'only if' proof, for every non-initial monotone r, n<=7
ok = True
for n in range(1, 8):
    for m in range(0, 5):
        for r in monotone_maps(m, n):
            if initial(r):
                continue
            im = set(r)
            c = min(k for k in range(1, n + 1) if k not in im)
            cp = min(k for k in im if k > c)
            a = mk([1 if k == cp else 0 for k in range(1, n + 1)])
            b = mk([1 if k == c else 0 for k in range(1, n + 1)])
            S = frozenset({a, b})
            sh = sharp(r, n)
            if not (min(S) == a and sh[b] == 0 and sh[a] != 0 and min(Bex(r, n, S)) != sh[a]):
                ok = False
check("C3 7.12.1 'only if' witness S={a,b} works for every non-initial monotone r, n<=7, m<=4", ok)
ok = all(initial(sigma(j, n)) for n in range(1, 9) for j in range(1, n + 1)) and \
    all(initial(delta(i, n)) == (i == n) for n in range(1, 9) for i in range(1, n + 1))
check("C4 7.12.2: degeneracies and d_n have initial-segment image; d_i, i<n, do not (n<=8)", ok)
# composites of initial-segment maps have initial-segment images
ok = True
for n in range(0, 5):
    for m in range(0, 5):
        for p in range(0, 5):
            for r in monotone_maps(m, n):
                for q in monotone_maps(n, p):
                    if initial(r) and initial(q) and not initial(kl(q, r)):
                        ok = False
check("C5 7.12.2: composite of maps with initial-segment images has one (m,n,p<=4)", ok)
# 7.12.3: all monotone injections m<n<=5, all nonempty S of 2^m
ok = True
cnt = 0
for n in range(1, 6):
    for m in range(0, n):
        for r in itertools.combinations(range(1, n + 1), m):
            sh = sharp(r, n)
            pre = {}
            for a in range(1 << n):  # a in increasing (lex) order
                pre.setdefault(sh[a], a)
            for mask in range(1, 1 << (1 << m)):
                S = [b for b in range(1 << m) if (mask >> b) & 1]
                lT = min(pre[b] for b in S)  # least a with a o r in S
                lS = min(S)
                z = mk([bit(lS, m, r.index(k) + 1) if k in r else 0 for k in range(1, n + 1)])
                if lT != z or sh[lT] != lS:
                    ok = False
                cnt += 1
check("C6 7.12.3: l((r^#)^{-1} S) = l(S) placed on im r, 0 elsewhere; monotone injections m<n<=5, all S",
      ok, f"{cnt} cases")

# ---------- D. selectors (7.9.2, 7.9.3, 7.10, 7.11) ----------
# D1: brute force over ALL selectors on nonempty solution sets over 2 variables
pts2 = range(4)
ne2 = [S for S in BS[2] if S]
swap = (2, 1)  # the bijection exchanging x_1, x_2
sw = sharp(swap, 2)
count_nat = 0
total = 0
for choice in itertools.product(*[sorted(S) for S in ne2]):
    total += 1
    sel = dict(zip(ne2, choice))
    if all(sel[frozenset(sw[a] for a in S)] == sw[sel[S]] for S in ne2):
        count_nat += 1
check("D1 7.9.2: no selector on solution sets over {x1,x2} is natural under the swap (exhaustive)",
      count_nat == 0, f"{total} selectors, {count_nat} natural")
# D2: monodromy 7.9.3, exhaustive over s on B_1, B_2
S = frozenset({mk([0, 1]), mk([1, 0])})
okm = True
for sS in S:
    for s01 in (0, 1):
        if d_direct(1, 2, frozenset({sS})) == frozenset({s01}) and d_direct(2, 2, frozenset({sS})) == frozenset({s01}):
            okm = False
check("D2 7.9.3 monodromy: no choice of s{01,10}, s{0,1} commutes with d_1 and d_2", okm)


# Terms with named variables
def ev(f, env):
    k = f[0]
    if k == 'c':
        return f[1]
    if k == 'v':
        return env[f[1]]
    if k == 'n':
        return 1 - ev(f[1], env)
    if k == 'a':
        return ev(f[1], env) & ev(f[2], env)
    return ev(f[1], env) | ev(f[2], env)


def assigns(ctx):
    return [dict(zip(ctx, bs)) for bs in itertools.product((0, 1), repeat=len(ctx))]


def key(env, ctx):
    return tuple(env[x] for x in ctx)


def Sat(f, ctx):
    return frozenset(key(e, ctx) for e in assigns(ctx) if ev(f, e))


def leaves(f):
    k = f[0]
    if k == 'c':
        return []
    if k == 'v':
        return [f[1]]
    if k == 'n':
        return leaves(f[1])
    return leaves(f[1]) + leaves(f[2])


def first_occ(f):
    seen = []
    for x in leaves(f):
        if x not in seen:
            seen.append(x)
    return seen


def s_fo(f, ctx):
    """Example 7.11; returns a dict name -> value, or None if unsatisfiable."""
    vs = first_occ(f)
    best = None
    for e in assigns(ctx):
        if ev(f, e):
            tup = tuple(e[v] for v in vs)
            if best is None or tup < best:
                best = tup
    if best is None:
        return None
    out = {x: 0 for x in ctx}
    out.update(dict(zip(vs, best)))
    return out


def ren(f, pi):
    k = f[0]
    if k == 'c':
        return f
    if k == 'v':
        return ('v', pi[f[1]])
    if k == 'n':
        return ('n', ren(f[1], pi))
    return (k, ren(f[1], pi), ren(f[2], pi))


def terms(names, maxsize):
    T = {1: [('c', 0), ('c', 1)] + [('v', x) for x in names]}
    for s in range(2, maxsize + 1):
        L = [('n', g) for g in T[s - 1]]
        for i in range(1, s - 1):
            for g in T[i]:
                for h in T[s - 1 - i]:
                    L.append(('a', g, h))
                    L.append(('o', g, h))
        T[s] = L
    return [f for s in T for f in T[s]]


def run_711(ctx, tgt, maxsize):
    """Exhaustive: every term over ctx up to maxsize; every bijection ctx -> tgt."""
    ok_sel = ok_nat = ok_stab = True
    nterms = nsat = 0
    by_sat = {}
    for f in terms(ctx, maxsize):
        nterms += 1
        sf = s_fo(f, ctx)
        if sf is None:
            continue
        nsat += 1
        if not ev(f, sf):
            ok_sel = False
        by_sat.setdefault(Sat(f, ctx), set()).add(key(sf, ctx))
        occ = set(leaves(f))
        for perm in itertools.permutations(tgt):
            pi = dict(zip(ctx, perm))
            g = ren(f, pi)
            sg = s_fo(g, tgt)
            # naturality: s_Y(pi_! f) = s_X(f) o pi^{-1}, i.e. sg[pi[x]] == sf[x]
            if any(sg[pi[x]] != sf[x] for x in ctx):
                ok_nat = False
            if tgt == ctx:
                if (g == f) != all(pi[x] == x for x in occ):
                    ok_stab = False
    nonext = sum(1 for v in by_sat.values() if len(v) > 1)
    return ok_sel, ok_nat, ok_stab, nterms, nsat, nonext


r = run_711(('x', 'y', 'z'), ('x', 'y', 'z'), 6)
check("D3 7.11 selector property, all terms over {x,y,z} of size<=6", r[0], f"{r[3]} terms, {r[4]} satisfiable")
check("D4 7.11 natural under all 6 bijections of {x,y,z}, all terms of size<=6", r[1])
check("D5 7.10.4 pi_! f = f iff pi fixes the occurring variables, all terms of size<=6 over {x,y,z}", r[2])
check("D6 7.11 not extensional: solution sets on which s_fo takes >1 value (size<=6, 3 vars)", r[5] > 0,
      f"{r[5]} such solution sets")
r2 = run_711(('x', 'y', 'z'), ('p', 'q', 'r'), 5)
check("D7 7.11 natural under all bijections {x,y,z} -> {p,q,r} (different context), size<=5", r2[0] and r2[1])
r3 = run_711(('a', 'b', 'c', 'd'), ('a', 'b', 'c', 'd'), 5)
check("D8 7.11 natural under all 24 bijections of a 4-element context, size<=5", r3[0] and r3[1] and r3[2],
      f"{r3[3]} terms")
# the explicit pair of 7.11
phi = ('a', ('o', ('v', 'x'), ('v', 'y')), ('n', ('a', ('v', 'x'), ('v', 'y'))))
psi = ('a', ('o', ('v', 'y'), ('v', 'x')), ('n', ('a', ('v', 'y'), ('v', 'x'))))
ctx = ('x', 'y')
check("D9 7.11 pair: Sat(phi)=Sat(psi)={01,10}; s(phi)=(x0,y1), s(psi)=(x1,y0)",
      Sat(phi, ctx) == Sat(psi, ctx) == frozenset({(0, 1), (1, 0)})
      and s_fo(phi, ctx) == {'x': 0, 'y': 1} and s_fo(psi, ctx) == {'x': 1, 'y': 0})
# D10: on raw terms over {x,y} no term for x xor y is fixed by the swap (exhaustive, size<=9)
ok = True
found = 0
for f in terms(('x', 'y'), 9):
    if Sat(f, ('x', 'y')) == frozenset({(0, 1), (1, 0)}):
        found += 1
        if ren(f, {'x': 'y', 'y': 'x'}) == f:
            ok = False
check("D10 no raw term for x xor y is swap-fixed (all terms over {x,y} of size<=9)", ok and found > 0,
      f"{found} terms for x xor y")
# D11: 7.10.3 CNF as set of sets is swap-fixed; neither solution is
cnf = frozenset({frozenset({('x', 1), ('y', 1)}), frozenset({('x', 0), ('y', 0)})})
sigma_xy = {'x': 'y', 'y': 'x'}
cnf_sw = frozenset(frozenset((sigma_xy[v], p) for v, p in c) for c in cnf)
sols = [e for e in assigns(('x', 'y')) if all(any(e[v] == p for v, p in c) for c in cnf)]
check("D11 7.10.3 CNF {{x,y},{-x,-y}} is swap-fixed, solutions {01,10}, none swap-fixed",
      cnf_sw == cnf and sorted(key(e, ('x', 'y')) for e in sols) == [(0, 1), (1, 0)]
      and all(e['x'] != e['y'] for e in sols))
# D12: 7.10.3 structure P={(x,C1),(y,C1)}, N={(x,C2),(y,C2)} is fixed by the swap of x,y
P = frozenset({('x', 'C1'), ('y', 'C1')})
N = frozenset({('x', 'C2'), ('y', 'C2')})
g = {'x': 'y', 'y': 'x', 'C1': 'C1', 'C2': 'C2'}
check("D12 7.10.3 the structure encoding is fixed by the swap",
      frozenset((g[a], g[b]) for a, b in P) == P and frozenset((g[a], g[b]) for a, b in N) == N)

# ---------- E. homotopy, sections, naturality of eps ----------
def Hh(alpha, S, n):
    return frozenset(mk([bit(a, n, k) if alpha[k - 1] == 1 else 0 for k in range(1, n + 1)]) for a in S)


ok_a = ok_b = True
for n in range(1, 4):
    for m in range(1, 4):
        for u in itertools.product([0] + list(range(1, n + 1)), repeat=m):
            isfun = all(x >= 1 for x in u)
            for alpha in itertools.product((0, 1), repeat=n):
                for c in (0, 1):
                    ah = tuple(c if x == 0 else alpha[x - 1] for x in u)
                    for S in BS[n]:
                        if Hh(ah, Bex(u, n, S), m) != Bex(u, n, Hh(alpha, S, n)):
                            if isfun:
                                ok_a = False
                            else:
                                ok_b = False
check("E1 7.8(a) H natural under all functions [m]->[n], 1<=m,n<=3, all alpha, S", ok_a)
check("E2 7.8(b) identity H_Y(alpha^ o u, u^ex S) = u^ex H_X(alpha,S), all Sub_0 maps, both c", ok_b)
# caution of 7.8: endpoint 1 not preserved by J(u) when u hits 0
one1 = (1,)  # constant 1 on [1]
J_tau = tuple(0 if x == 0 else one1[x - 1] for x in tau(1))  # alpha^ o tau_1, alpha^(bot) = 0
check("E3 7.8 caution: J(tau_1)(const 1) = (0,1) is not constant 1, so endpoint 1 is not natural on K",
      J_tau == (0, 1))
# E4: 7.4 H simplicial for all monotone theta: [m]->[n], all monotone alpha
ok = True
for n in range(1, 4):
    for m in range(1, 4):
        for th in monotone_maps(m, n):
            for z in range(0, n + 1):
                alpha = tuple([0] * z + [1] * (n - z))
                at = tuple(alpha[x - 1] for x in th)
                for S in BS[n]:
                    if Hh(at, Bex(th, n, S), m) != Bex(th, n, Hh(alpha, S, n)):
                        ok = False
                    if z == 0 and Hh(alpha, S, n) != S:
                        ok = False
                    if z == n and Hh(alpha, S, n) != (frozenset({0}) if S else frozenset()):
                        ok = False
check("E4 7.4 H simplicial, H(1,-)=id, H(0,-)=iota eps, levels 1..3", ok)
# E5: 7.9.5 constant section natural under K maps and functions; fails for maps with constant 1
ok_k = True
fail_1 = False
for n in range(1, 4):
    for m in range(1, 4):
        for u in itertools.product([-1, 0] + list(range(1, n + 1)), repeat=m):
            img0 = sharp(u, n)[0]
            if -1 in u:
                if img0 != 0:
                    fail_1 = True
            elif img0 != 0:
                ok_k = False
check("E5 7.9.5 u^#(0^n)=0^m for every Sub_0 map (so K and Fin); fails once a constant 1 occurs", ok_k and fail_1)
# E6: Section 5, eps natural over Sub: eps_m B_ex(u) = eps_n, all u in Sub, m,n<=2
ok = True
for n in range(0, 3):
    for m in range(0, 3):
        for u in itertools.product([-1, 0] + list(range(1, n + 1)), repeat=m):
            for S in BS[n]:
                if (len(Bex(u, n, S)) > 0) != (len(S) > 0):
                    ok = False
check("E6 Section 5: B_ex(u) preserves emptiness and non-emptiness for every u in Sub, m,n<=2", ok)
# E7: 7.9.4 fibres over degeneracies of {0} and {0,1}; 7.9.4(a) two lifts
ok = True
for n in range(1, 5):
    zero = frozenset({0})
    allones = (1 << n) - 1
    if len([a for a in zero]) != 1:
        ok = False
    two = frozenset({0, allones})
    const = tuple([1] * n)  # sigma: [n] -> [1]
    if Bex(const, 1, frozenset({0})) != frozenset({0}) or Bex(const, 1, frozenset({0, 1})) != two:
        ok = False
Sedge = frozenset({mk([0, 0]), mk([0, 1])})
lifts = [a for a in Sedge if d_direct(2, 2, frozenset({a})) == frozenset({0})]
check("E7 7.9.4: degeneracies of {0},{0,1} are {0^n},{0^n,1^n} (fibres 1 and 2 points); edge {00,01} has 2 lifts at ({0},0)",
      ok and d_direct(2, 2, Sedge) == frozenset({0}) and d_direct(1, 2, Sedge) == frozenset({0, 1}) and len(lifts) == 2)

# ---------- N. negative controls (each must detect a failure) ----------
def s_ctxlex(f, ctx):  # lex-least in the order of the context, not of first occurrence
    best = None
    for e in assigns(ctx):
        if ev(f, e):
            tup = key(e, ctx)
            if best is None or tup < best:
                best = tup
    return None if best is None else dict(zip(ctx, best))


bad = 0
for f in terms(('x', 'y'), 8):
    sf = s_ctxlex(f, ('x', 'y'))
    if sf is None:
        continue
    pi = {'x': 'y', 'y': 'x'}
    sg = s_ctxlex(ren(f, pi), ('x', 'y'))
    if any(sg[pi[x]] != sf[x] for x in ('x', 'y')):
        bad += 1
check("N1 control: lex-least in context order is NOT natural under the swap (the D-tests can fail)", bad > 0,
      f"{bad} terms violate naturality")
old_e2 = tuple(0 if k == 1 else (k - 1 if k <= 2 else k - 2) for k in range(1, 5))
check("N2 control: the first run's case 'k>j gives k-2' differs from the true E2 map (n=4, j=2)",
      old_e2 != kl(tau(4), delta(3, 5)), f"old {old_e2} vs true {kl(tau(4), delta(3, 5))}")
wrong = sum(1 for n in range(0, 5) for m in range(0, 5) for r in monotone_maps(m, n)
            if (len(set(r)) == len(r)) != initial(r))
check("N3 control: 'commutes iff r injective' disagrees with the initial-segment criterion on some maps", wrong > 0,
      f"{wrong} maps")
S = frozenset({mk([0, 1]), mk([1, 0])})
check("N4 control: lex-least fails for d_1 on {01,10} and holds for d_2 (n=2)",
      min(d_direct(1, 2, S)) != sharp(delta(1, 2), 2)[min(S)] and min(d_direct(2, 2, S)) == sharp(delta(2, 2), 2)[min(S)])

print()
print("TOTAL", len(RESULTS), "checks;", sum(RESULTS), "PASS;", len(RESULTS) - sum(RESULTS), "FAIL")
