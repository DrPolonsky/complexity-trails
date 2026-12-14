#!/usr/bin/env python3
"""K-28 (run 345): small cases for N51 to N55 (note notes/k/K-28-one-bit-obstruction.md).

Independent code. Conventions of the note, section 1: de Morgan formulas, fan-in 2,
literals and constants at the leaves, D(constant)=0. Truth tables of functions of 4
variables are 16-bit integers; bit p is the value at the point p, variable v is bit v
of p. Run from the worktree root: python3 checks/K-28_small_cases.py. It compiles and runs
checks/K-28_closure4.c with cc for the depth tables. Pure Python otherwise. Deterministic.
"""
import itertools, math, os, random, subprocess, sys, tempfile, time

T0 = time.time()
random.seed(28345)
FULL = 0xFFFF
def lit_tt(v, n=4):
    t = 0
    for p in range(1 << n):
        if (p >> v) & 1:
            t |= 1 << p
    return t

def log(*a):
    print(*a); sys.stdout.flush()

# ---------------------------------------------------------------- A. closures (4 vars)
log("A. depth closures of all 65536 functions of 4 variables (checks/K-28_closure4.c)")
here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as td:
    exe = os.path.join(td, "k28c")
    subprocess.run(["cc", "-O2", "-o", exe, os.path.join(here, "K-28_closure4.c")], check=True)
    r = subprocess.run([exe], check=True, capture_output=True, text=True)
for line in r.stderr.splitlines():
    log("  " + line)
Dt = [0] * 65536; Dx = [0] * 65536
for line in r.stdout.splitlines():
    t, d0, d1 = map(int, line.split()); Dt[t] = d0; Dx[t] = d1
assert min(Dt) >= 0 and min(Dx) >= 0
LITS = [lit_tt(v) for v in range(4)] + [FULL ^ lit_tt(v) for v in range(4)]
names = {"and2": lit_tt(0) & lit_tt(1), "xor2": lit_tt(0) ^ lit_tt(1),
         "xor3": lit_tt(0) ^ lit_tt(1) ^ lit_tt(2), "xor4": lit_tt(0) ^ lit_tt(1) ^ lit_tt(2) ^ lit_tt(3),
         "and4": lit_tt(0) & lit_tt(1) & lit_tt(2) & lit_tt(3),
         "maj3": (lit_tt(0) & lit_tt(1)) | (lit_tt(0) & lit_tt(2)) | (lit_tt(1) & lit_tt(2))}
for k, t in names.items():
    log(f"  D({k}) = {Dt[t]}, D_xor({k}) = {Dx[t]}")
# controls against the audited sheet K-15b, section 3: and2 1, xor2 2, xor3 4, xor4 4, maj3 3, and4 2
assert [Dt[names[k]] for k in ["and2", "xor2", "xor3", "xor4", "maj3", "and4"]] == [1, 2, 4, 4, 3, 2]
log("  controls agree with K-15b section 3 (and2 1, xor2 2, xor3 4, xor4 4, maj3 3, and4 2)")

_cache = {}
def Dpartial(target, care):
    """least depth of a 4-variable function agreeing with target on the points of care:
    the minimum of D over all extensions (enumerated over the free points)."""
    key = (target & care, care)
    if key in _cache:
        return _cache[key]
    free = [p for p in range(16) if not (care >> p) & 1]
    base = target & care
    best = 99
    for bits in range(1 << len(free)):
        t = base
        for q, p in enumerate(free):
            if (bits >> q) & 1:
                t |= 1 << p
        if Dt[t] < best:
            best = Dt[t]
    _cache[key] = best
    return best

# ---------------------------------------------------------------- B. N51 (m=2, c=2)
log("\nB. N51 for kernels on m=2 bits, factorizations through R in {0,1}^2 (c=2)")
pts2 = [0, 1, 2, 3]                       # point p of {0,1}^2: bit0 = coordinate 1
subsets = [R for r in range(2, 5) for R in itertools.combinations(pts2, r)]
ncase = sum(len(R) ** 4 * 2 ** len(R) for R in subsets)
log(f"  search size: {len(subsets)} sets R, {ncase} pairs (nu, rho) per kernel, 14 non-constant kernels")
def tt2_as4(vals):  # function of x0,x1 given as list over p in 0..3, read on 4 variables
    t = 0
    for p in range(16):
        if vals[p & 3]:
            t |= 1 << p
    return t
def compose_tt(h):  # h diamond h on 4 variables: block 1 = x0,x1, block 2 = x2,x3
    t = 0
    for p in range(16):
        a, b = p & 3, p >> 2
        if h[h[a] | (h[b] << 1)]:
            t |= 1 << p
    return t
stats = []
viol = 0
for hidx in range(1, 15):
    h = [(hidx >> p) & 1 for p in range(4)]
    Dh = Dt[tt2_as4(h)]
    Dhh = Dt[compose_tt(h)]
    minB = 99; count = 0
    for R in subsets:
        careR = 0
        for p in range(16):
            if (p & 3) in R:
                careR |= 1 << p
        careRR = 0
        for p in range(16):
            if (p & 3) in R and (p >> 2) in R:
                careRR |= 1 << p
        for nu in itertools.product(R, repeat=4):
            for rv in itertools.product([0, 1], repeat=len(R)):
                rho = dict(zip(R, rv))
                if any(rho[nu[p]] != h[p] for p in range(4)):
                    continue
                count += 1
                # identity of Prop 3.1 (1) for k=2: rho(M(nu(a),nu(b))) = h(h(a),h(b))
                M = lambda r1, r2: nu[rho[r1] | (rho[r2] << 1)]
                for a in range(4):
                    for b in range(4):
                        assert rho[M(nu[a], nu[b])] == h[h[a] | (h[b] << 1)]
                Drho = Dpartial(tt2_as4([rho.get(p, 0) for p in range(4)]), careR)
                Dnu = [Dt[tt2_as4([(nu[p] >> j) & 1 for p in range(4)])] for j in range(2)]
                DM = []
                for j in range(2):
                    t = 0
                    for p in range(16):
                        if (p & 3) in R and (p >> 2) in R and (M(p & 3, p >> 2) >> j) & 1:
                            t |= 1 << p
                    DM.append(Dpartial(t, careRR))
                DMm = max(DM)
                ok = (DMm >= max(Drho, max(Dnu)) and 2 * max(Drho, max(Dnu)) >= Dh
                      and Drho + max(Dnu) >= Dh)
                # finer form: D(M_j) >= D(nu_j) for all j; D(M_j) >= D(rho) for j with nu_j non-constant
                for j in range(2):
                    nuj = [(nu[p] >> j) & 1 for p in range(4)]
                    ok = ok and DM[j] >= Dnu[j]
                    if len(set(nuj)) == 2:
                        ok = ok and DM[j] >= Drho
                B2 = Drho + DMm + max(Dnu)
                ok = ok and B2 >= Dhh and 2 * B2 >= 3 * Dh   # Prop 3.1(2) at k=2 vs exact; Cor 3.4(1)
                if not ok:
                    viol += 1
                minB = min(minB, B2)
    stats.append((hidx, Dh, Dhh, count, minB))
    log(f"  h={h}: D(h)={Dh}, D(h<>h)={Dhh}, factorizations={count}, least B at k=2: {minB}")
log(f"  violations of Prop 3.1(2) vs exact D(h<>h), Prop 3.3, Cor 3.4(1): {viol}")
assert viol == 0
# the hypothesis 'h not constant' is needed: h = 0, R = {0,1}^2, nu constant 0, rho = xor2
rho = {0: 0, 1: 1, 2: 1, 3: 0}
Drho = Dpartial(tt2_as4([rho[p] for p in range(4)]), FULL)
log(f"  constant kernel h=0, nu=const 00, rho=xor2 on all of R: D(M)=0, D(rho)={Drho} (first inequality fails)")
assert Drho == 2

# ---------------------------------------------------------------- C. N52 claim 1
log("\nC. N52, Lemma 2.1, exhaustive for (m,k) in {(2,2),(2,3),(3,2)}, every kernel on m bits")
def tree_nodes(m, k):
    # inner nodes as tuples (path from root); height of node = k - len(path)
    return [p for L in range(k) for p in itertools.product(range(m), repeat=L)]
def labels_of(x, h, m, k):
    def val(path):
        if len(path) == k:
            idx = 0
            for c in path:
                idx = idx * m + c
            return x[idx]
        z = tuple(val(path + (i,)) for i in range(m))
        return h[z]
    z = {}
    for p in tree_nodes(m, k):
        z[p] = tuple(val(p + (i,)) for i in range(m))
    return z
nviol = 0; ntested = 0
for (m, k) in [(2, 2), (2, 3), (3, 2)]:
    nin = 2 ** (m ** k)
    pts = list(itertools.product([0, 1], repeat=m))
    log(f"  (m,k)=({m},{k}): {2 ** (2 ** m)} kernels x {nin} inputs")
    for hidx in range(2 ** (2 ** m)):
        h = {z: (hidx >> i) & 1 for i, z in enumerate(pts)}
        const = len(set(h.values())) == 1
        labs = [labels_of(x, h, m, k) for x in itertools.product([0, 1], repeat=m ** k)]
        nodes = tree_nodes(m, k)
        # bijection: distinct labellings, all consistent, and number of consistent labellings = 2^(m^k)
        keys = set(tuple(l[p] for p in nodes) for l in labs)
        assert len(keys) == nin
        def consistent(l):
            return all(h[l[p + (i,)]] == l[p][i] for p in nodes for i in range(m) if p + (i,) in l)
        assert all(consistent(l) for l in labs)
        if (m, k) != (2, 3):   # full count of consistent labellings (4096 or 64 labellings)
            cnt = 0
            for combo in itertools.product(pts, repeat=len(nodes)):
                l = dict(zip(nodes, combo))
                cnt += consistent(l)
            assert cnt == nin
        # product count and support, at every node v
        for v in nodes:
            j = k - len(v) - 1                # height of v is j+1
            sub = [p for p in nodes if p[:len(v)] == v]
            out = [p for p in nodes if p[:len(v)] != v]
            def nj(b):
                if j == 0:
                    return 1
                # inputs of h^{<>j} with value b
                c = 0
                for y in itertools.product([0, 1], repeat=m ** j):
                    zz = labels_of(y, h, m, j)
                    c += h[zz[()]] == b
                return c
            nn = {0: nj(0), 1: nj(1)}
            groups = {}
            for l in labs:
                key = (tuple(l[p] for p in out), l[v])
                groups[key] = groups.get(key, 0) + 1
            outs = set(key[0] for key in groups)
            if len(v) > 0:
                pidx = out.index(v[:-1]); ci = v[-1]
            for o in outs:
                b_v = o[pidx][ci] if len(v) > 0 else None   # value the outside gives to v
                for a in pts:
                    if b_v is not None and h[a] != b_v:
                        continue
                    pred = 1
                    for ai in a:
                        pred *= nn[ai]
                    got = groups.get((o, a), 0)
                    ntested += 1
                    if got != pred:
                        nviol += 1
                    if not const and got == 0:
                        nviol += 1      # support claim for non-constant h
log(f"  product-count and support checks: {ntested} cells, violations {nviol}")
assert nviol == 0
# the support claim fails for a constant kernel: h = 0 on m=2, k=2, node 0 (height 1 below the root): only a=00 occurs
h0 = {z: 0 for z in itertools.product([0, 1], repeat=2)}
seen = set(labels_of(x, h0, 2, 2)[()] for x in itertools.product([0, 1], repeat=4))
log(f"  constant kernel h=0, m=2, k=2: labels at the root that occur: {sorted(seen)} (not all of h^-1(0))")
assert seen == {(0, 0)}

# ---------------------------------------------------------------- D. N55
log("\nD. N55: Lemmas 4.2, 4.3 and the bound of Proposition 4.4")
def rank_gf2(rows):
    rows = [r for r in rows if r]
    rank = 0
    piv = {}
    for r in rows:
        while r:
            hb = r.bit_length() - 1
            if hb in piv:
                r ^= piv[hb]
            else:
                piv[hb] = r; rank += 1; break
    return rank
def sigma_random(m, salt):
    cache = {}
    def s(X):  # X a tuple of m rows (ints); pseudo-random fixed function
        key = X
        if key not in cache:
            cache[key] = random.Random(hash((salt,) + X) & 0xFFFFFFFF).randrange(1 << m)
        return cache[key]
    return s
def sigma_firstcol(m):
    return lambda X: sum(((X[i] >> 0) & 1) << i for i in range(m))
def sigma_rowxor(m):
    def s(X):
        r = 0
        for x in X:
            r ^= x
        return r
    return s
def sigma_diag(m):
    return lambda X: sum(((X[i] >> i) & 1) << i for i in range(m))
worst_ratio = 99.0
for m in [4, 5, 6]:
    T = 2 ** (m - 3)
    sigmas = [("random%d" % s, sigma_random(m, s)) for s in range(3)] + [
        ("first column", sigma_firstcol(m)), ("xor of rows", sigma_rowxor(m)), ("diagonal", sigma_diag(m))]
    log(f"  m={m}: T={T} disjoint pairs, {len(sigmas)} maps sigma, the case of Lemma 4.2 chosen per pair")
    for nm, s in sigmas:
        pairs = [(2 * t, 2 * t + 1) for t in range(T)]   # random points would do as well
        perm = list(range(1 << m)); random.shuffle(perm)
        pairs = [(perm[2 * t], perm[2 * t + 1]) for t in range(T)]
        W = set(p for pr in pairs for p in pr)
        minrank = 10 ** 9
        for (r, rp) in pairs:
            def X(c):
                return tuple(rp if (c >> i) & 1 else r for i in range(m))
            tau = [s(X(c)) for c in range(1 << m)]
            nA = sum(tau[c] != c for c in range(1 << m))
            nB = sum(tau[c] != ((1 << m) - 1) ^ c for c in range(1 << m))
            assert nA + nB >= 2 ** m                      # Lemma 4.2
            case = "A" if nA >= 2 ** (m - 1) else "B"
            psi = (lambda c: c) if case == "A" else (lambda c: ((1 << m) - 1) ^ c)
            forms = []
            nU = 0
            for c in range(1 << m):
                u = psi(c); fu = tau[c]
                if fu == u or u in W:
                    continue
                nU += 1
                vec = 1 << u
                if fu not in W:
                    vec ^= 1 << fu
                forms.append(vec)
            assert nU >= 2 ** (m - 2)
            rk = rank_gf2(forms)
            assert 2 * rk >= nU                           # Lemma 4.3
            minrank = min(minrank, rk)
        assert minrank >= T
        worst_ratio = min(worst_ratio, minrank / T)
        log(f"    sigma={nm}: least rank over the pairs {minrank} >= T={T}")
# Proposition 4.7: Sigma with s = m-2 output bits; rank of the class equations >= 2^(m-1)
# Proposition 4.7' (run 364): s = m-1 output bits; rank >= 2^m - 2T - 2^(m-1) = 2^(m-2)
for m, sb in [(4, 2), (5, 3), (6, 4), (4, 3), (5, 4), (6, 5)]:
    T = 2 ** (m - 3)
    need = 2 ** m - 2 * T - 2 ** sb
    prop = "Prop 4.7" if sb == m - 2 else "Prop 4.7'"   # run 370: the note's names (second audit, N5)
    log(f"  {prop}: m={m}, s={sb}, 3 pseudo-random maps Sigma, {T} pairs, both orientations")
    for salt in range(3):
        Sg = sigma_random(m, 1000 + salt)
        perm = list(range(1 << m)); random.Random(salt).shuffle(perm)
        pairs = [(perm[2 * t], perm[2 * t + 1]) for t in range(T)]
        W = set(p_ for pr in pairs for p_ in pr)
        least = 10 ** 9
        for (r, rp) in pairs:
            kap = [Sg(tuple(rp if (c >> i) & 1 else r for i in range(m))) % (1 << sb) for c in range(1 << m)]
            for flip in (0, 1):
                classes = {}
                for c in range(1 << m):
                    u = c ^ (((1 << m) - 1) if flip else 0)
                    classes.setdefault(kap[c], []).append(u)
                formsP = []
                for C in classes.values():
                    Cv = [u for u in C if u not in W]
                    for u in Cv[1:]:
                        formsP.append((1 << u) ^ (1 << Cv[0]))
                rk = rank_gf2(formsP)
                least = min(least, rk)
        assert least >= need
        log(f"    Sigma=random{salt} (s={sb} bits: value mod 2^s): least rank {least} >= {need}")
# exact probability at m=4 for the six maps (all 65536 kernels, early exit)
m = 4
log("  exact count at m=4: 6 maps sigma x 65536 kernels, each tested until the first failing X")
Xs = None
for nm, s in [("random%d" % s, sigma_random(4, s)) for s in range(3)] + [
        ("first column", sigma_firstcol(4)), ("xor of rows", sigma_rowxor(4)), ("diagonal", sigma_diag(4))]:
    rng = random.Random(7)
    order = [tuple(rng.randrange(16) for _ in range(4)) for _ in range(64)]
    allX = order + list(itertools.product(range(16), repeat=4))
    good = 0
    for hidx in range(1 << 16):
        hv = [(hidx >> p) & 1 for p in range(16)]
        ok = True
        for Xm in allX:
            inner = sum(hv[Xm[i]] << i for i in range(4))
            if hv[inner] != hv[s(Xm)]:
                ok = False; break
        good += ok
    bound = 0.75 ** 2 + 0.5 ** 2
    log(f"    sigma={nm}: {good} kernels satisfy the identity, fraction {good / 65536:.6f}; bound {bound:.4f}")
    assert good / 65536 <= bound

# ---------------------------------------------------------------- E. N53
log("\nE. N53")
log("  claim 1: exact expected cost of the protocol for every difference pattern, N=1..7")
for N in range(1, 8):
    worst = 0.0
    for delta in range(1, 1 << N):
        tot = 0.0; cnt = 0
        for S in range(1 << N):
            if bin(S & delta).count("1") % 2 == 0:
                continue
            cur = [i for i in range(N) if (S >> i) & 1]
            rounds = 0
            while len(cur) >= 2:
                h1 = cur[:(len(cur) + 1) // 2]
                odd = sum((delta >> i) & 1 for i in h1) % 2
                cur = h1 if odd else cur[(len(cur) + 1) // 2:]
                rounds += 1
            assert (delta >> cur[0]) & 1                 # correct answer
            assert rounds <= math.ceil(math.log2(N)) if N > 1 else rounds == 0
            tot += 2 * rounds; cnt += 1
        worst = max(worst, 4 + tot / cnt)
    bound = 2 * math.ceil(math.log2(N)) + 4 if N > 1 else 4
    log(f"    N={N}: worst expected cost {worst:.4f} <= {bound}")
    assert worst <= bound + 1e-9
log("  claim 2: D_xor <= D <= D_xor + 2 ceil(log N) for all functions on N=2,3,4 variables")
for N in [2, 3, 4]:
    bad = 0; tight = 0; nf = 0
    for t in range(1 << 16):
        # function of the first N variables only?
        ok = True
        for p in range(16):
            if p >> N:
                if ((t >> p) & 1) != ((t >> (p & ((1 << N) - 1))) & 1):
                    ok = False; break
        if not ok:
            continue
        nf += 1
        if not (Dx[t] <= Dt[t] <= Dx[t] + 2 * math.ceil(math.log2(N))):
            bad += 1
        if Dt[t] == Dx[t] + 2 * math.ceil(math.log2(N)):
            tight += 1
    log(f"    N={N}: {nf} functions, violations {bad}, cases with equality on the right {tight}")
    assert bad == 0
log("  claim 3 (Lemma 5.4): no non-zero vector of weight <= 2d has syndrome 0")
def gf_tables(s):
    prim = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101}[s]
    exp = [0] * (2 * (1 << s)); x = 1
    for i in range((1 << s) - 1):
        exp[i] = x; x <<= 1
        if x >> s:
            x ^= prim
    for i in range((1 << s) - 1, 2 * (1 << s)):
        exp[i] = exp[i - ((1 << s) - 1)]
    return exp
for s, dmax in [(2, 1), (3, 3), (4, 3), (5, 2)]:
    exp = gf_tables(s); Nn = (1 << s) - 1
    assert len(set(exp[:Nn])) == Nn                     # alpha primitive: distinct non-zero powers
    for d in range(1, dmax + 1):
        ncheck = sum(math.comb(Nn, w) for w in range(1, min(2 * d, Nn) + 1))
        zero = 0
        for w in range(1, min(2 * d, Nn) + 1):
            for E in itertools.combinations(range(Nn), w):
                synd = []
                for t in range(1, 2 * d, 2):
                    acc = 0
                    for i in E:
                        acc ^= exp[(i * t) % Nn]
                    synd.append(acc)
                if not any(synd):
                    zero += 1
        log(f"    s={s}, N={Nn}, d={d}: {ncheck} vectors of weight 1..{2 * d}, with syndrome 0: {zero}; syndrome bits {d * s}")
        assert zero == 0

# ---------------------------------------------------------------- F. N54
log("\nF. N54: composed formulas, leaf counts, contexts")
def ev(F, a):
    t = F[0]
    if t == "lit":
        return a[F[1]] ^ F[2]
    if t == "const":
        return F[1]
    x, y = ev(F[1], a), ev(F[2], a)
    return (x & y) if t == "and" else (x | y)
def dual(F):
    t = F[0]
    if t == "lit":
        return ("lit", F[1], 1 - F[2])
    if t == "const":
        return ("const", 1 - F[1])
    return ("or" if t == "and" else "and", dual(F[1]), dual(F[2]))
def subst(F, G_of):  # replace leaf y_i by G_of(i), not y_i by dual
    t = F[0]
    if t == "lit":
        G = G_of(F[1]); return G if F[2] == 0 else dual(G)
    if t == "const":
        return F
    return (t, subst(F[1], G_of), subst(F[2], G_of))
def relabel(G, i, n):
    t = G[0]
    if t == "lit":
        return ("lit", i * n + G[1], G[2])
    if t == "const":
        return G
    return (t, relabel(G[1], i, n), relabel(G[2], i, n))
def restrict(F, fixed):
    t = F[0]
    if t == "lit":
        return ("const", fixed[F[1]] ^ F[2]) if F[1] in fixed else F
    if t == "const":
        return F
    a, b = restrict(F[1], fixed), restrict(F[2], fixed)
    for x, y in [(a, b), (b, a)]:
        if x[0] == "const":
            if t == "and":
                return ("const", 0) if x[1] == 0 else y
            return y if x[1] == 0 else ("const", 1)
    return (t, a, b)
def leaves(F):
    if F[0] == "lit":
        return [F[1]]
    if F[0] == "const":
        return []
    return leaves(F[1]) + leaves(F[2])
L_ = lambda v, n=0: ("lit", v, n)
A_ = lambda a, b: ("and", a, b)
O_ = lambda a, b: ("or", a, b)
forms = {"and2": (2, A_(L_(0), L_(1))), "or2": (2, O_(L_(0), L_(1))),
         "xor2": (2, O_(A_(L_(0), L_(1, 1)), A_(L_(0, 1), L_(1)))),
         "maj3": (3, O_(A_(L_(0), L_(1)), A_(L_(2), O_(L_(0), L_(1)))))}
Lmin = {"and2": 2, "or2": 2, "xor2": 4, "maj3": 5}
# check L values by a leaf-size closure on 3 variables
def leafsize_closure(n):
    pts = 1 << n; FULLn = (1 << pts) - 1
    lits = []
    for v in range(n):
        t = sum(1 << p for p in range(pts) if (p >> v) & 1); lits += [t, FULLn ^ t]
    best = {t: 1 for t in lits}
    by = {1: set(lits)}
    for s in range(2, 9):
        cur = set()
        for a_ in range(1, s):
            for x in by.get(a_, ()):
                for y in by.get(s - a_, ()):
                    for z in (x & y, x | y):
                        if z not in best:
                            best[z] = s; cur.add(z)
        by[s] = cur
    return best
Lc = leafsize_closure(3)
def tt_of(F, n):
    return sum(1 << p for p in range(1 << n) if ev(F, [(p >> v) & 1 for v in range(n)]))
for nm, (n, F) in forms.items():
    assert all(ev(F, list(a)) == {"and2": lambda a: a[0] & a[1], "or2": lambda a: a[0] | a[1],
               "xor2": lambda a: a[0] ^ a[1], "maj3": lambda a: int(sum(a) >= 2)}[nm](a)
               for a in itertools.product([0, 1], repeat=n))
    t = tt_of(F, n)
    # read on 3 variables
    t3 = sum(1 << p for p in range(8) if (t >> (p & ((1 << n) - 1))) & 1)
    assert Lc[t3] == Lmin[nm] == len(leaves(F)), (nm, Lc.get(t3))
log("  L(and2)=L(or2)=2, L(xor2)=4, L(maj3)=5 by a leaf-size closure; the formulas used are optimal")
ncomb = 0
for fn, (m_, F) in forms.items():
    for gn, (n_, G) in forms.items():
        Phi = subst(F, lambda i: relabel(G, i, n_))
        fF = lambda a: ev(F, a); fG = lambda a: ev(G, a)
        # correctness of the composed formula
        for X in itertools.product([0, 1], repeat=m_ * n_):
            inner = [fG(list(X[i * n_:(i + 1) * n_])) for i in range(m_)]
            assert ev(Phi, list(X)) == fF(inner)
        o = [[0] * n_ for _ in range(m_)]
        for v in leaves(Phi):
            o[v // n_][v % n_] += 1
        of = [leaves(F).count(i) for i in range(m_)]; og = [leaves(G).count(j) for j in range(n_)]
        assert all(o[i][j] == of[i] * og[j] for i in range(m_) for j in range(n_))
        assert all(sum(o[i]) >= Lmin[gn] for i in range(m_))
        assert all(sum(o[i][j] for i in range(m_)) >= Lmin[fn] for j in range(n_))
        # every row context with f live at row i keeps >= L(g) leaves, all in row i
        for i in range(m_):
            for Z in itertools.product([0, 1], repeat=(m_ - 1) * n_):
                fixed = {}; idx = 0
                for i2 in range(m_):
                    if i2 == i:
                        continue
                    for j in range(n_):
                        fixed[i2 * n_ + j] = Z[idx]; idx += 1
                c = {i2: fG([fixed[i2 * n_ + j] for j in range(n_)]) for i2 in range(m_) if i2 != i}
                live = len({fF([c.get(q, y) for q in range(m_)]) for y in (0, 1)}) == 2
                if live:
                    R_ = restrict(Phi, fixed)
                    lv = leaves(R_)
                    assert all(v // n_ == i for v in lv) and len(lv) >= Lmin[gn]
                    ncomb += 1
log(f"  composed formulas: 16 pairs (f,g); o_ij = o^f_i o^g_j, row and column sums, and {ncomb} live row contexts checked")
# column context with a dead row: f=and2, g=and2, column 0, row 0 made constant 1 by a_0... g(a,t) with a=1 is t (live),
# take g=or2 and a_0=1: row 0 constant 1, row 1 live: kept leaves 1 < L(and2)=2
F = forms["and2"][1]; G = forms["or2"][1]
Phi = subst(F, lambda i: relabel(G, i, 2))
R_ = restrict(Phi, {1: 1, 3: 0})   # entries outside column 0: X_01=1 (row 0 dead), X_11=0 (row 1 live)
log(f"  column context with a dead row (f=and2, g=or2): kept leaves {len(leaves(R_))} < L(and2)=2")
assert len(leaves(R_)) == 1

# ---------------------------------------------------------------- F'. run 364 (first audit, m11, m12)
log("\nF'. N54 (run 364): Lemma 6.1 (2) on live column contexts; the count q of Prop 6.4 (2); its xor2 example; m12")
nlive_col = 0; nq = 0
for fn, (m_, F) in forms.items():
    for gn, (n_, G) in forms.items():
        Phi = subst(F, lambda i: relabel(G, i, n_))
        fG = lambda a: ev(G, a)
        nG = len(leaves(G))
        def const_leaves(Fm):   # number of constant leaves of a formula (run 370, second audit, N5)
            if Fm[0] == "const":
                return 1
            if Fm[0] == "lit":
                return 0
            return const_leaves(Fm[1]) + const_leaves(Fm[2])
        assert const_leaves(G) == 0  # G has no constant leaf: every leaf is tested
        # Lemma 6.1 (2): every column context with every row live keeps >= L(f) leaves, all in column j
        for j in range(n_):
            others = [(i, jj) for i in range(m_) for jj in range(n_) if jj != j]
            for Z in itertools.product([0, 1], repeat=len(others)):
                fixed = {i * n_ + jj: z for (i, jj), z in zip(others, Z)}
                live = all(len({fG([fixed.get(i * n_ + jj, t) if jj != j else t for jj in range(n_)]) for t in (0, 1)}) == 2
                           for i in range(m_))
                if not live:
                    continue
                lv = leaves(restrict(Phi, fixed))
                assert all(v % n_ == j for v in lv) and len(lv) >= Lmin[fn]
                nlive_col += 1
        # Prop 6.4 (2): a live row context keeps exactly q copies of G, q = y_i-leaves of simplified F|c
        for i in range(m_):
            for Z in itertools.product([0, 1], repeat=(m_ - 1) * n_):
                fixed = {}; idx = 0
                for i2 in range(m_):
                    if i2 == i:
                        continue
                    for jj in range(n_):
                        fixed[i2 * n_ + jj] = Z[idx]; idx += 1
                c = {i2: fG([fixed[i2 * n_ + jj] for jj in range(n_)]) for i2 in range(m_) if i2 != i}
                Fc = restrict(F, c)
                if len({ev(Fc, [y if q_ == i else 0 for q_ in range(m_)]) for y in (0, 1)}) < 2:
                    continue
                q = leaves(Fc).count(i)
                assert 1 <= q <= leaves(F).count(i)
                assert len(leaves(restrict(Phi, fixed))) == q * nG
                nq += 1
log(f"  {nlive_col} column contexts with every row live: kept >= L(f), all in the column; {nq} live row contexts: kept = q * |leaves(G)|, 1 <= q <= o^f_i")
Fx = forms["xor2"][1]
ex = restrict(Fx, {1: 0})
log(f"  Prop 6.4 (2) example: xor2 formula with y2 = 0 simplifies to {ex} (q = 1, o^f_1 = 2)")
assert ex == ("lit", 0, 0) and leaves(Fx).count(0) == 2
# m12: f = and3 (L = 3), g = or2, composed formula; column 0; rows 1, 2 dead (entry of column 1 is 1), row 0 live
F3 = A_(A_(L_(0), L_(1)), L_(2)); G2 = forms["or2"][1]
Phi3 = subst(F3, lambda i: relabel(G2, i, 2))
col0 = sum(1 for v in leaves(Phi3) if v % 2 == 0)
R3 = restrict(Phi3, {1: 0, 3: 1, 5: 1})
kept = len(leaves(R3))
log(f"  m12: and3 <> or2, column 0 has {col0} leaves = L(and3) <= 2C L(f) at C=1; a context with rows 2, 3 dead keeps {kept} leaf: fraction 1/{col0} < 1/(2C) = 1/2")
assert col0 == 3 and kept == 1

log(f"\nall checks passed; time {time.time() - T0:.1f} s")
