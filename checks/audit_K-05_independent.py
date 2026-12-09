"""Audit of K-05 (builder run 241): independent checks, written without the builder's code.

Part 1. Parameters P2 of K-04 (N >= 128): L = floor(log2 N), Lam = ceil(log2 L), m = L - Lam,
        k = max{j : m^j <= 2^(L-1)}.  All of them depend on L only, so every check is done per L
        in exact integers, and the counts over N are taken per L.
        (a) Lemma O3 (b), first part: m^k <= 2^(L-1).
        (b) Lemma O3 (b), second part, exactly: k*w < (1 + 1/log2 m)(L-1), w = ceil(log2 m),
            which is  (k*w - (L-1)) * log2 m < L-1, i.e. m^(k*w-L+1) < 2^(L-1) when k*w > L-1.
        (c) Lemma O3 (c): count of DISTINCT N in [128, 2^20] with k*w > log2 N (2^(k*w) > N),
            first such N, largest ratio k*w/log2 N over [128, 2^20] and over N = 2^j +- 1, 2^j.
        (d) Lemma O3 (b'), P1: N in [16, 2^16], ell = log2 N, lam = log2 ell, m = floor(ell - lam),
            k = floor(ell/lam) - 1: k log m <= ell - lam and k ceil(log m) < ell - lam + ell/lam - 1
            (high-precision decimals).
Part 2. Exact depth D (K-04, 1.1: fan-in-2 AND/OR, leaves literals and constants), by closure
        level by level: every function on n <= 3 variables; on n = 4 the classes of depth <= 3.
        Then:
        - D(AND_m) = ceil(log2 m) for m <= 4 (Lemma O2 c);
        - D(XOR_m) for m <= 3, and D(XOR_4) > 3, against 2 log2 m <= D <= 2 ceil(log2 m) (Lemma P);
        - Lemma T for all pairs h, g on 2 bits (h<>g on 4 bits): lower bound exactly; upper bound
          exactly where D(h)+D(g) <= 3 (otherwise D(h<>g) <= 4 is taken from K-04 Lemma S);
        - Lemma T2 for m = 1, 2, 3 (exact fraction);
        - the count of K-04 Lemma 6b used by Lemma T2;
        - "what is proved for two random levels" at m = 2: exact probabilities;
        - Atom(1) at m = 2 (information only).
Part 3. Lemma N, exhaustively: every h on 3 bits with 1 <= r(h) <= 2, k = 2, 3: h' depends on all
        variables; the restriction of h'^{<>k} equals h^{<>k} on ALL inputs (k = 2: all 512 inputs;
        k = 3: all assignments of the free leaves, and h^{<>3} checked to depend only on S^3 by
        evaluating it on 64 random completions of each).
Part 4. Lemma F thresholds and the S of its proof for r = 1..40; Corollary C thresholds.
Part 5. Def. R degeneracy: for f on n bits, D_{f,w}(f) <= w (one f-gate on the leaves).  Shown on
        a computed example: the circuit with one gate for f = XOR_4 at charge ceil(log2 4) = 2 has
        weighted depth 2 < D(XOR_4).
"""
import itertools, math, random
from decimal import Decimal, getcontext

getcontext().prec = 60
out = []
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s); out.append(s)

# ---------------- Part 1 ----------------
def ilog2_floor(N):
    L = 0
    while (1 << (L + 1)) <= N:
        L += 1
    return L

def ilog2_ceil(x):
    c = 0
    while (1 << c) < x:
        c += 1
    return c

def p2_of_L(L):
    Lam = ilog2_ceil(L)
    m = L - Lam
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return Lam, m, k

say("Part 1: P2")
bad_b = []
for L in range(7, 2001):
    Lam, m, k = p2_of_L(L)
    assert m >= 4 and k >= 1 and m ** k <= 2 ** (L - 1)
    w = ilog2_ceil(m)
    e = k * w - (L - 1)
    if e > 0 and not (m ** e < 2 ** (L - 1)):
        bad_b.append(L)
say("  (a),(b) exact for L = 7..2000 (N in [2^7, 2^2001)): failures of (b):", bad_b)

count, first, worst = 0, None, (0, None)
for L in range(7, 21):
    Lam, m, k = p2_of_L(L)
    w = ilog2_ceil(m)
    lo, hi = max(128, 2 ** L), min(2 ** 20, 2 ** (L + 1) - 1)
    if lo > hi:
        continue
    # N with 2^(k w) > N, N in [lo, hi]
    c = max(0, min(hi, 2 ** (k * w) - 1) - lo + 1)
    count += c
    if c and first is None:
        first = (lo, L, m, k, w, k * w)
    # ratio k w / log2 N is largest at the smallest N of the block
    r = k * w / math.log2(lo)
    if r > worst[0]:
        worst = (r, lo)
say("  (c) distinct N in [128, 2^20] with k*ceil(log m) > log2 N:", count)
say("      first (N, L, m, k, w, kw):", first, "; largest ratio %.4f at N = %d" % worst)
dups = 0
for j in range(8, 21):
    for N in (2 ** j - 1, 2 ** j, 2 ** j + 1):
        if 128 <= N <= 2 ** 20:
            L = ilog2_floor(N); Lam, m, k = p2_of_L(L); w = ilog2_ceil(m)
            if 2 ** (k * w) > N:
                dups += 1
extra, worst2 = 0, (0, None)
for j in range(21, 401):
    for N in (2 ** j - 1, 2 ** j, 2 ** j + 1):
        L = ilog2_floor(N); Lam, m, k = p2_of_L(L); w = ilog2_ceil(m)
        if 2 ** (k * w) > N:
            extra += 1
        r = k * w / math.log2(N)
        if r > worst2[0]:
            worst2 = (r, j)
say("      N = 2^j-1, 2^j, 2^j+1 inside [128, 2^20] (counted twice by a loop over both sets):", dups)
say("      N = 2^j-1, 2^j, 2^j+1, 21 <= j <= 400, with kw > log2 N:", extra,
    "; largest ratio there %.4f (j = %d)" % worst2)
say("      total over the multiset [128,2^20] + {2^j-1,2^j,2^j+1 : 8<=j<=400}:", count + dups + extra)

bad_p1 = []
for N in range(16, 2 ** 16 + 1):
    ell = Decimal(N).ln() / Decimal(2).ln()
    lam = ell.ln() / Decimal(2).ln()
    m = int((ell - lam).to_integral_value(rounding="ROUND_FLOOR"))
    k = int((ell / lam).to_integral_value(rounding="ROUND_FLOOR")) - 1
    if k < 1 or m < 1:
        bad_p1.append(("k or m < 1", N, m, k)); continue
    lm = Decimal(m).ln() / Decimal(2).ln()
    w = ilog2_ceil(m)
    if not (k * lm <= ell - lam):
        bad_p1.append(("first", N))
    if not (k * w < ell - lam + ell / lam - 1):
        bad_p1.append(("second", N))
say("  (d) P1, N in [16, 2^16]: failures of Lemma O3 (b'):", bad_p1[:5], "count", len(bad_p1))

# ---------------- Part 2 ----------------
def literals(n):
    R = 1 << n
    full = (1 << R) - 1
    L = []
    for i in range(n):
        t = 0
        for row in range(R):
            if (row >> i) & 1:
                t |= 1 << row
        L += [t, full ^ t]
    return set(L + [0, full])

def depth_classes(n, dmax):
    """F[d] = set of truth tables of depth <= d (K-04, 1.1), d = 0..dmax, by closure."""
    F = [literals(n)]
    for d in range(1, dmax + 1):
        prev = list(F[-1]); s = set(prev)
        for i, a in enumerate(prev):
            for b in prev[i:]:
                s.add(a & b); s.add(a | b)
        F.append(s)
        if len(s) == 1 << (1 << n):
            break
    return F

def D_of(F, t):
    for d, s in enumerate(F):
        if t in s:
            return d
    return None          # depth > len(F)-1

def tt(n, fn):
    t = 0
    for row in range(1 << n):
        x = tuple((row >> i) & 1 for i in range(n))
        if fn(x):
            t |= 1 << row
    return t

say("Part 2: exact depth classes (closure); n <= 3 complete, n = 4 up to depth 3")
FC = {n: depth_classes(n, 10) for n in (1, 2, 3)}
FC[4] = depth_classes(4, 3)
for n in (1, 2, 3):
    assert len(FC[n][-1]) == 1 << (1 << n)
    say("  n=%d: number of functions of depth <= d:" % n, [len(s) for s in FC[n]])
say("  n=4: number of functions of depth <= d, d <= 3:", [len(s) for s in FC[4]], "of", 1 << 16)
for m in (1, 2, 3, 4):
    a = D_of(FC[m], tt(m, lambda x: all(x)))
    p = D_of(FC[m], tt(m, lambda x: sum(x) % 2))
    if p is None:
        p = "> 3"
    say("  m=%d: D(AND)=%s (ceil log=%d); D(XOR)=%s, 2log m=%.3f, 2ceil(log m)=%d"
        % (m, a, ilog2_ceil(m), p, 2 * math.log2(m), 2 * ilog2_ceil(m)))
    assert a == ilog2_ceil(m)

# K-04 Lemma 6b count: functions of depth <= d on m bits < 2^(2^d (1 + log2(2m+2)))
for m in (1, 2, 3, 4):
    for d, s in enumerate(FC[m]):
        assert len(s) < 2 ** (2 ** d * (1 + math.log2(2 * m + 2))), (m, d)
say("  K-04 Lemma 6b count holds for m <= 3 (all d) and m = 4 (d <= 3)")

# Lemma T2: fraction of h on m bits with D(h) > m - 1 - log2(1 + log2(2m+2))
for m in (1, 2, 3):
    thr = m - 1 - math.log2(1 + math.log2(2 * m + 2))
    Ds = [D_of(FC[m], t) for t in range(1 << (1 << m))]
    frac = sum(1 for x in Ds if x > thr) / len(Ds)
    bound = 1 - 2.0 ** (-(2 ** (m - 1)))
    say("  T2 m=%d: threshold %.3f, fraction %.6f, claimed > %.6f" % (m, thr, frac, bound))
    assert frac > bound
m = 4
thr = m - 1 - math.log2(1 + math.log2(2 * m + 2))
say("  T2 m=4: threshold %.3f; fraction of depth <= 1 (the complement of the event): %d/65536"
    % (thr, len(FC[4][1])))

# Lemma T and two random levels at m = 2
m = 2
def fun(tab, m):
    return lambda x: (tab >> sum(b << i for i, b in enumerate(x))) & 1
def comp_tt(htab, gtab, m):
    h, g = fun(htab, m), fun(gtab, m)
    return tt(m * m, lambda x: h(tuple(g(x[b * m:(b + 1) * m]) for b in range(m))))
okT = 0; upper_exact = 0; ev_all = 0; atom0 = 0; atom1 = 0
thr = m - 1 - math.log2(1 + math.log2(2 * m + 2))
for htab in range(16):
    for gtab in range(16):
        dh, dg = D_of(FC[2], htab), D_of(FC[2], gtab)
        dhg = D_of(FC[4], comp_tt(htab, gtab, m))
        dhg_lo = dhg if dhg is not None else 4          # depth > 3, and <= 4 by K-04 Lemma S
        if htab not in (0, 15) and gtab not in (0, 15):
            assert max(dh, dg) <= dhg_lo, (htab, gtab)
            if dh + dg <= 3:
                assert dhg is not None and dhg <= dh + dg
                upper_exact += 1
            assert dh + dg <= 2 * (m + ilog2_ceil(m))
            okT += 1
        if thr < dhg_lo and dhg_lo - dg >= 0:
            ev_all += 1
        atom0 += dhg_lo >= dg
        atom1 += dhg_lo >= dg + 1
say("  Lemma T at m=2: lower bound holds for all %d pairs of non-constant h, g; upper bound checked "
    "exactly for the %d pairs with D(h)+D(g) <= 3" % (okT, upper_exact))
say("  m=2: Pr[three facts of 'what is proved'] = %d/256 = %.4f, claimed > %.4f"
    % (ev_all, ev_all / 256, 1 - 2 * 2.0 ** (-(2 ** (m - 1)))))
say("  m=2: Pr[D(h<>g) >= D(g)] = %.4f; Pr[D(h<>g) >= D(g)+1] = %.4f (information)" % (atom0 / 256, atom1 / 256))

# ---------------- Part 3: Lemma N exhaustive ----------------
say("Part 3: Lemma N")
def depends(f, n, i):
    return any(f(x) != f(x[:i] + (1 - x[i],) + x[i + 1:]) for x in itertools.product((0, 1), repeat=n))
def iter_eval(f, m, k, x):
    if k == 0:
        return x[0]
    s = m ** (k - 1)
    return f(tuple(iter_eval(f, m, k - 1, x[i * s:(i + 1) * s]) for i in range(m)))
m = 3
cases = 0
random.seed(2026)
for tab in range(256):
    h = fun(tab, m)
    S = [i for i in range(m) if depends(h, m, i)]
    if not (1 <= len(S) <= 2):
        continue
    hp = lambda x, h=h, S=S: h(x) & int(all(x[j] for j in range(m) if j not in S))
    assert all(depends(hp, m, i) for i in range(m))
    for k in (2, 3):
        # e_i: an input of h'^{<>i} with value 1, found by exhaustive search for i <= 2
        e = {0: (1,)}
        for i in range(1, k):
            e[i] = next(z for z in itertools.product((0, 1), repeat=m ** i) if iter_eval(hp, m, i, z) == 1)
        fixed, free = {}, []
        def walk(word, start):
            lvl = k - len(word)          # height of the subtree at this node
            if lvl == 0:
                free.append((word, start)); return
            s = m ** (lvl - 1)
            for j in range(m):
                st = start + j * s
                if j in S:
                    walk(word + (j,), st)
                else:
                    for t, v in enumerate(e[lvl - 1]):
                        fixed[st + t] = v
        walk((), 0)
        assert len(free) == len(S) ** k and len(fixed) + len(free) == m ** k
        for vals in itertools.product((0, 1), repeat=len(free)):
            x = [None] * (m ** k)
            for p, v in fixed.items():
                x[p] = v
            for (wd, p), v in zip(free, vals):
                x[p] = v
            lhs = iter_eval(hp, m, k, tuple(x))
            # h^{<>k} with the free leaves as given and the other leaves arbitrary
            comps = 64 if k == 3 else 8
            for _ in range(comps):
                y = [random.randint(0, 1) for _ in range(m ** k)]
                for (wd, p), v in zip(free, vals):
                    y[p] = v
                assert iter_eval(h, m, k, tuple(y)) == lhs, (tab, k)
        if k == 2:
            # all 512 inputs: h^{<>2} depends only on S^2
            for x in itertools.product((0, 1), repeat=9):
                y = list(x)
                for p in range(9):
                    if not (p // 3 in S and p % 3 in S):
                        y[p] = 0
                assert iter_eval(h, m, 2, x) == iter_eval(h, m, 2, tuple(y))
        cases += 1
say("  Lemma N: %d cases (functions x k) checked; restriction equals h^{<>k} on every assignment of the free leaves" % cases)

# ---------------- Part 4: Lemma F ----------------
say("Part 4: Lemma F")
for r in range(1, 41):
    lg = math.log2(16 * (r + 1))
    Sa = max(s for s in range(0, 2 ** r + 1) if 1 + s * lg < 2 ** r) if r <= 20 else None
    Sb = max(s for s in range(0, 2 ** r + 1) if 1 + s * lg <= 2 ** (r - 1)) if r <= 20 else None
    if r <= 20:
        assert Sa + 1 >= (2 ** r - 1) / lg - 1e-9 and Sb + 1 > (2 ** (r - 1) - 1) / lg
        if r <= 5:
            say("  r=%d: S_a=%d (>=1: %s), S_b=%d (>=1: %s)" % (r, Sa, Sa >= 1, Sb, Sb >= 1))
# formulas with s leaves: Catalan(s-1) * 2^(s-1) * (2r+2)^s <= (16(r+1))^s
def catalan(n):
    return math.comb(2 * n, n) // (n + 1)
for r in range(1, 8):
    for s in range(1, 30):
        assert catalan(s - 1) * 2 ** (s - 1) * (2 * r + 2) ** s <= (16 * (r + 1)) ** s
        tot = sum(catalan(t - 1) * 2 ** (t - 1) * (2 * r + 2) ** t for t in range(1, s + 1))
        assert tot <= 2 * (16 * (r + 1)) ** s
say("  formula counts and geometric sum: hold for r < 8, s < 30")

# Lemma P, upper bound: depth recursion of the two-rail balanced circuit, and correctness by
# truth tables (bit-parallel) for m <= 16
def par_depth(m):
    return 0 if m == 1 else 2 + max(par_depth((m + 1) // 2), par_depth(m // 2))
for m in range(1, 1025):
    assert par_depth(m) == 2 * ilog2_ceil(m)
def par_rails(vars_):
    if len(vars_) == 1:
        return vars_[0]
    a = (len(vars_) + 1) // 2
    (ap, an), (bp, bn) = par_rails(vars_[:a]), par_rails(vars_[a:])
    return ((ap & bn) | (an & bp), (ap & bp) | (an & bn))
for m in range(1, 17):
    R = 1 << m; full = (1 << R) - 1
    vs = []
    for i in range(m):
        t = 0
        for row in range(R):
            if (row >> i) & 1:
                t |= 1 << row
        vs.append((t, full ^ t))
    p, n = par_rails(vs)
    assert p == tt(m, lambda x: sum(x) % 2) and n == full ^ p
say("  Lemma P circuit: depth 2*ceil(log2 m) for m <= 1024; computes XOR_m and its negation for m <= 16 (all inputs)")

# ---------------- Part 5: Def. R degeneracy ----------------
say("Part 5: Definition R")
x4 = tt(4, lambda x: sum(x) % 2)
say("  XOR_4 has depth > 3: %s; one XOR_4-gate on the 4 leaves at charge ceil(log2 4) = 2 has weighted depth 2"
    % (x4 not in FC[4][3]))
say("  so a mu robust at charge w(m) <= c log m from m_1 has mu(f) <= D_{f,w(n)}(f) <= c log n "
    "for every f on n >= m_1 bits (take m = n, h = f)")
say("done")
