#!/usr/bin/env python3
"""Audit of K-28 (run 360): independent checks of the note notes/k/K-28-one-bit-obstruction.md.

Written by the auditor, not derived from checks/K-28_small_cases.py. Pure Python, exact
arithmetic where it matters (fractions). Deterministic (fixed seeds).

Parts:
  1. constants of sections 2.2 and 4 (Props 4.4, 4.6, 4.7; Lemma 4.5; K-14 figures)
  2. Lemma 4.3 (rank >= |U|/2) on random instances, by Gaussian elimination
  3. Prop 4.7 method at s = m-1 (the note says the range s >= m-1 is out of reach)
  4. Lemma 2.1, item 4 (Markov property) for biased product distributions, m=2, k=2
  5. Corollary 3.4 (2) at k = 1: the trivial factorization nu = h, rho = id
  6. Prop 5.3: the syndrome protocol on shortened codes, all pairs, N = 4..7
  7. Prop 6.4 (2): the example F = (y1 & ~y2) | (~y1 & y2), context y2 = 0
"""
import itertools, math, random
from fractions import Fraction as Fr

def log(*a):
    print(*a, flush=True)

# ------------------------------------------------------------------ 1. constants
log("1. constants")
l43 = math.log2(4 / 3)
log(f"  (1/8) log2(4/3) = {l43 / 8:.10f}; note states >= 0.05188: {l43 / 8 >= 0.05188}")
a46 = Fr(3, 256) + Fr(1, 64)
log(f"  Prop 4.6: 3/(128*2) + 1/64 = {float(a46):.10f}; note states <= 0.02735: {a46 <= Fr(2735, 100000)}")
log(f"  Prop 4.6 rate with exact values: {l43 / 8 - float(a46):.10f} >= 0.0245: {l43 / 8 - float(a46) >= 0.0245}")
log(f"  Prop 4.6 rate with the note's rounded values: {0.05188 - 0.02735:.5f}")
a47 = Fr(3, 128) + Fr(1, 32)
log(f"  Prop 4.7: 3/(64*2)... = 3/128 + 1/32 = {float(a47):.10f} < 0.0547: {a47 < Fr(547, 10000)}")
log(f"  Prop 4.7: 0.125 - {float(a47):.7f} = {0.125 - float(a47):.7f} >= 0.07: {0.125 - float(a47) >= 0.07}")
ok45 = all(4 * (m * m + 1) <= 8 * m * m for m in range(1, 1000))
log(f"  Lemma 4.5: 2(2m^2+2) <= 8 m^2 for 1 <= m < 1000: {ok45}")
lln2 = math.log2(math.log(2))
log(f"  K-14 figures: log2 ln 2 = {lln2:.6f}; 1 + log2 ln 2 = {1 + lln2:.6f} (< 0.472: {1 + lln2 < 0.472}); "
    f"2 + 2 log2 ln 2 = {2 + 2 * lln2:.6f} (< 0.95: {2 + 2 * lln2 < 0.95})")
for m in range(3, 8):
    T = 2 ** (m - 3)
    b1 = Fr(3, 4) ** T + Fr(1, 2) ** T
    b2 = 2 * Fr(3, 4) ** T
    log(f"  m={m}: (3/4)^T + 2^-T = {float(b1):.6f} (<1: {b1 < 1}); 2 (3/4)^T = {float(b2):.6f} (<1: {b2 < 1})")
# the bound on d in Prop 4.6 is >= 0 from which m on
for m in range(4, 40):
    if m - math.log2(m) - math.log2(math.log2(m)) - 7 >= 0:
        log(f"  Prop 4.6: the range of d is non-empty from m = {m} on (first m with m - log m - log log m - 7 >= 0)")
        break

# ------------------------------------------------------------------ 2. Lemma 4.3
log("\n2. Lemma 4.3: random instances (W, U, phi), rank over GF(2) by elimination")
def rank_gf2(vecs):
    piv = {}
    r = 0
    for v in vecs:
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                v ^= piv[hb]
            else:
                piv[hb] = v; r += 1; break
    return r
rng = random.Random(360)
worst = 9.0; ninst = 0
for n in (2, 3, 4, 5, 6):
    P = 1 << n
    for _ in range(3000):
        W = set(rng.sample(range(P), rng.randrange(0, P // 2 + 1)))
        rest = [p for p in range(P) if p not in W]
        U = rng.sample(rest, rng.randrange(1, len(rest) + 1)) if rest else []
        if not U:
            continue
        mode = rng.randrange(3)
        forms = []
        for u in U:
            if mode == 0:          # arbitrary phi(u) != u
                f = rng.choice([p for p in range(P) if p != u])
            elif mode == 1:        # phi into U (many cycles)
                cand = [p for p in U if p != u]
                f = rng.choice(cand) if cand else rng.choice([p for p in range(P) if p != u])
            else:                  # pair up: 2-cycles where possible
                i = U.index(u); f = U[i ^ 1] if (i ^ 1) < len(U) else rng.choice([p for p in range(P) if p != u])
            v = 1 << u
            if f not in W:
                v ^= 1 << f
            forms.append(v)
        rk = rank_gf2(forms)
        ninst += 1
        assert 2 * rk >= len(U), (n, W, U, forms)
        worst = min(worst, rk / len(U))
log(f"  {ninst} instances, n = 2..6: rank >= |U|/2 in all; least ratio rank/|U| = {worst:.3f} (tight at 1/2)")

# ------------------------------------------------------------------ 3. Prop 4.7 at s = m-1
log("\n3. Prop 4.7 method at s = m-1 (independent class equations)")
for m in (4, 5, 6):
    T = 2 ** (m - 3); s = m - 1
    cnt_bound = 2 ** m - 2 * T - 2 ** s
    least = None
    for salt in range(5):
        r2 = random.Random(1000 * m + salt)
        pts = list(range(1 << m)); r2.shuffle(pts)
        pairs = [(pts[2 * t], pts[2 * t + 1]) for t in range(T)]
        W = set(p for pr in pairs for p in pr)
        table = {}
        for (r, rp) in pairs:
            kap = []
            for c in range(1 << m):
                X = tuple(rp if (c >> i) & 1 else r for i in range(m))
                if X not in table:
                    table[X] = r2.randrange(1 << s)
                kap.append(table[X])
            for flip in (0, (1 << m) - 1):
                cls = {}
                for c in range(1 << m):
                    cls.setdefault(kap[c], []).append(c ^ flip)
                forms = []
                for C in cls.values():
                    Cv = [u for u in C if u not in W]
                    forms += [(1 << u) ^ (1 << Cv[0]) for u in Cv[1:]]
                rk = rank_gf2(forms)
                least = rk if least is None else min(least, rk)
    log(f"  m={m}, s={s}: count bound 2^m - 2T - 2^s = {cnt_bound} (> 0); least rank over 5 random Sigma, all pairs, both orientations: {least}")
    assert least >= cnt_bound > 0

# ------------------------------------------------------------------ 4. Lemma 2.1 item 4
log("\n4. Lemma 2.1 (4): Markov property for biased product distributions, m=2, k=2")
# leaves 0..3; node () root, node (0,) covers leaves 0,1; node (1,) covers leaves 2,3
viol = 0; ncell = 0
for hidx in range(16):
    h = [(hidx >> p) & 1 for p in range(4)]      # h(a0,a1) = h[a0 + 2 a1]
    H = lambda a0, a1: h[a0 + 2 * a1]
    for trial in range(5):
        rr = random.Random(97 * hidx + trial)
        q = [Fr(rr.randrange(1, 10), 10) for _ in range(4)]   # Pr[x_l = 1]
        def pr(x):
            p = Fr(1)
            for l in range(4):
                p *= q[l] if x[l] else 1 - q[l]
            return p
        for v in (0, 1):                     # node (v,), height 1
            lam = (2 * v, 2 * v + 1)
            for b in (0, 1):
                joint = {}; tot = Fr(0)
                for x in itertools.product((0, 1), repeat=4):
                    val0 = H(x[0], x[1]); val1 = H(x[2], x[3])
                    vv = val0 if v == 0 else val1
                    if vv != b:
                        continue
                    zroot = (val0, val1)        # z_{O_v}: the label of the root
                    inside = (x[lam[0]], x[lam[1]])
                    joint[(zroot, inside)] = joint.get((zroot, inside), Fr(0)) + pr(x)
                    tot += pr(x)
                if tot == 0:
                    continue
                A = {}; B = {}
                for (zr, ins), p in joint.items():
                    A[zr] = A.get(zr, 0) + p; B[ins] = B.get(ins, 0) + p
                for zr in A:
                    for ins in B:
                        ncell += 1
                        if joint.get((zr, ins), Fr(0)) * tot != A[zr] * B[ins]:
                            viol += 1
log(f"  16 kernels x 5 product distributions x 2 nodes x 2 values: {ncell} cells, violations {viol}")
assert viol == 0

# ------------------------------------------------------------------ 5. Corollary 3.4 (2) at k = 1
log("\n5. Corollary 3.4 (2) at k = 1")
def depth_table(n):
    P = 1 << n; FULL = (1 << P) - 1
    D = {0: 0, FULL: 0}
    for v in range(n):
        t = sum(1 << p for p in range(P) if (p >> v) & 1)
        D[t] = 0; D[FULL ^ t] = 0
    d = 0
    while len(D) < (1 << P):
        cur = list(D.items()); new = {}
        for a, da in cur:
            for b, db in cur:
                for c in (a & b, a | b):
                    if c not in D and c not in new:
                        new[c] = d + 1
        D.update(new); d += 1
    return D
D2 = depth_table(2)
AND2 = 0b1000
Dh = D2[AND2]
# trivial factorization R = {0,1}, nu = h, rho = id: D(rho) = 0, D(nu) = D(h); M = h on R^2 = {0,1}^2
B1 = 0 + 0 * Dh + Dh                     # k = 1
delta = 1
hyp = B1 <= 1 * Dh - 0 * delta
concl = Dh <= Dh + 0 - delta             # D(nu o rho) = D(M_1) = D(h) <= D(nu) + D(rho) - delta ?
log(f"  h = and2, D(h) = {Dh}; k=1, R={{0,1}}, nu=h, rho=id: B = {B1}; hypothesis B <= kD(h)-(k-1)delta with delta=1: {hyp};"
    f" conclusion D(nu_1 <> rho) <= D(nu_1)+D(rho)-delta: {concl}")
assert hyp and not concl

# ------------------------------------------------------------------ 6. Prop 5.3 on shortened codes
log("\n6. Prop 5.3: syndrome protocol, shortened BCH, all pairs at distance <= d")
def gf_mul(a, b, s, poly):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1; a <<= 1
        if a >> s:
            a ^= poly
    return r
def gf_pow(a, e, s, poly):
    r = 1
    for _ in range(e):
        r = gf_mul(r, a, s, poly)
    return r
polys = {2: 0b111, 3: 0b1011}
for N in range(2, 8):
    s = math.ceil(math.log2(N + 1)); poly = polys[s]
    alphas = list(range(1, N + 1))           # distinct non-zero field elements (not powers of a generator)
    for d in (1, 2):
        def syn(x):
            out = []
            for t in range(1, 2 * d, 2):
                acc = 0
                for i in range(N):
                    if x[i]:
                        acc ^= gf_pow(alphas[i], t, s, poly)
                out.append(acc)
            return tuple(out)
        xs = list(itertools.product((0, 1), repeat=N))
        S = {x: syn(x) for x in xs}
        bad = 0; npairs = 0
        for x in xs:
            for y in xs:
                dist = sum(a != b for a, b in zip(x, y))
                if dist == 0 or dist > d:
                    continue
                npairs += 1
                cands = [z for z in xs if S[z] == S[x] and sum(a != b for a, b in zip(z, y)) <= d]
                if cands != [x]:
                    bad += 1
        log(f"  N={N}, s={s}, d={d}: {npairs} pairs, Bob decodes x uniquely in all but {bad}; cost d*s + ceil(log N) = {d * s + math.ceil(math.log2(N))}")
        assert bad == 0

# ------------------------------------------------------------------ 7. Prop 6.4 (2) example
log("\n7. Prop 6.4 (2): F = (y1 & ~y2) | (~y1 & y2), context y2 = 0")
# formula as nested tuples; simplify bottom-up
def restrict(F, fix):
    if F[0] == "lit":
        return ("c", fix[F[1]] ^ F[2]) if F[1] in fix else F
    a, b = restrict(F[1], fix), restrict(F[2], fix)
    for x, y in ((a, b), (b, a)):
        if x[0] == "c":
            if F[0] == "and":
                return ("c", 0) if x[1] == 0 else y
            return y if x[1] == 0 else ("c", 1)
    return (F[0], a, b)
F = ("or", ("and", ("lit", 1, 0), ("lit", 2, 1)), ("and", ("lit", 1, 1), ("lit", 2, 0)))
log(f"  simplified F|y2=0 = {restrict(F, {2: 0})}")
assert restrict(F, {2: 0}) == ("lit", 1, 0)

# ------------------------------------------------------------------ 8. the attack sheet, GO-4, m = 3
log("\n8. G1-refuter, GO-4: h_3 = y1 xor (y2 and y3), composed formula F_3 o F_3, kept sets of row 1")
# leaves carry (variable, negated, uid) so that kept leaves can be identified
uid = [0]
def L(v, n=0):
    uid[0] += 1; return ("lit", v, n, uid[0])
def dualf(G):
    if G[0] == "lit":
        return ("lit", G[1], 1 - G[2], G[3])
    return ("or" if G[0] == "and" else "and", dualf(G[1]), dualf(G[2]))
def evalf(G, a):
    if G[0] == "lit":
        return a[G[1]] ^ G[2]
    if G[0] == "c":
        return G[1]
    x, y = evalf(G[1], a), evalf(G[2], a)
    return x & y if G[0] == "and" else x | y
def F3(vs):   # (y1 & ~A) | (~y1 & A), A = y2 & y3, ~A = ~y2 | ~y3; vs = variable indices
    a, b, c = vs
    return ("or", ("and", L(a), ("or", L(b, 1), L(c, 1))), ("and", L(a, 1), ("and", L(b), L(c))))
def compose(i_row):   # copy of F3 on row i (variables 3i, 3i+1, 3i+2)
    return F3([3 * i_row, 3 * i_row + 1, 3 * i_row + 2])
def outer():
    # outer F3 with leaf y_i replaced by a copy on row i, ~y_i by the dual of a copy
    def leaf(i, neg):
        G = compose(i); return dualf(G) if neg else G
    return ("or", ("and", leaf(0, 0), ("or", leaf(1, 1), leaf(2, 1))),
            ("and", leaf(0, 1), ("and", leaf(1, 0), leaf(2, 0))))
Phi = outer()
h3 = lambda y: y[0] ^ (y[1] & y[2])
okc = all(evalf(Phi, X) == h3([h3(X[0:3]), h3(X[3:6]), h3(X[6:9])])
          for X in itertools.product((0, 1), repeat=9))
def restrict2(G, fix):
    if G[0] == "lit":
        return ("c", fix[G[1]] ^ G[2]) if G[1] in fix else G
    a, b = restrict2(G[1], fix), restrict2(G[2], fix)
    for x, y in ((a, b), (b, a)):
        if x[0] == "c":
            if G[0] == "and":
                return ("c", 0) if x[1] == 0 else y
            return y if x[1] == 0 else ("c", 1)
    return (G[0], a, b)
def uids(G):
    if G[0] == "lit":
        return [G[3]]
    if G[0] == "c":
        return []
    return uids(G[1]) + uids(G[2])
def nleaves(G):
    return 1 if G[0] == "lit" else nleaves(G[1]) + nleaves(G[2])
row1 = [u for u in uids(Phi) if True]
kept_sets = set()
for Z in itertools.product((0, 1), repeat=6):
    fix = {3 + j: Z[j] for j in range(6)}
    R = restrict2(Phi, fix)
    ks = frozenset(uids(R))
    kept_sets.add(ks)
sets = sorted(kept_sets, key=lambda s: min(s))
log(f"  Phi computes h3<>h3 on all 512 inputs: {okc}; leaves of Phi: {nleaves(Phi)} (4 m^2 = 36)")
log(f"  64 contexts of row 1: {len(sets)} distinct kept sets, sizes {[len(s) for s in sets]}, "
    f"disjoint: {len(sets) == 2 and not (sets[0] & sets[1])}")
assert okc and nleaves(Phi) == 36 and len(sets) == 2 and not (sets[0] & sets[1])
log("\nall audit checks done")
