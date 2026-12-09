"""K-05, second audit: independent checks of the statements changed in builder run 2.

Written without the builder's code. Parts:
 (1) exact depth D of every function on n <= 3 variables (fan-in-2 AND/OR, literal and
     constant leaves, K-04 1.1), by closure; the classes of depth <= 3 on 4 variables and
     of depth <= 2 on 6 variables; then
     - Lemma T' (D(h<>g) >= D(h)) and D(h<>g) >= D(g) (non-constant h, g) on every pair with
       (m,m') in {(1,1),(1,2),(1,3),(2,1),(3,1),(2,2),(2,3),(3,2)}; on 6 variables a lower
       bound is tested only up to 3 (class of depth <= 2);
     - the restriction of the proof of Lemma T' (g turned into x_p or not x_p, the same in
       every block) for every h on m <= 3 bits and every non-constant g on m' <= 3 bits;
       D(h(not z)) = D(h) for m <= 3;
     - Lemma T2 and K-04 Lemma 6a for m <= 3.
 (2) Remark 1 of Sect. 3, (N') and the dependence part of (O1'): for k = 2, 3 and m = 2
     (all non-constant h_1, h_2, h_3) and m = 3 (sampled), the restriction of
     h'_1 <> ... <> h'_k equals h_1 <> ... <> h_k on the free leaves.
 (3) Corollary M (b), exact integers, 2 <= m <= 4000: k* = least k with m^k >= 2^m equals
     ceil(m / log2 m); floor(log2(m^k*)) >= m; k* log2 m <= 2m (m^k* <= 4^m).
 (4) Lemma R0, the count with no slack, exact integers, n = 4..14, c in {1/4, 1/2, 1, 2}.
     A random test of the leaf bound 2^(beta d) on random h-circuit trees.
 (5) Lemma O3 counts and "What Corollary M does not say" count, by intervals in L
     (not by a loop over N).
 (6) N9 sentence 5: case (i) parity arithmetic (all a, j with a^(3j) <= 2^m, m <= 45),
     random-g arithmetic; case (iii) monotonicity of x - delta(x) and the FMT-1 comparison
     on a grid; m - delta(m) >= 0 for m >= 3; a check of where 2 ceil(log m) <= m - delta(m).
"""
import itertools, math, random, sys

random.seed(20261209)
out = []
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s); out.append(s)

# ---------------------------------------------------------------- (1) depth classes
def levels(n, dmax):
    """Lev[d] = set of truth tables (ints, bit x = value at input x) of depth <= d on n vars."""
    N = 1 << n
    full = (1 << N) - 1
    lits = []
    for i in range(n):
        t = 0
        for x in range(N):
            if (x >> i) & 1:
                t |= 1 << x
        lits += [t, full ^ t]
    Lev = [set(lits + [0, full])]
    for d in range(1, dmax + 1):
        prev = list(Lev[-1])
        cur = set(prev)
        for i, a in enumerate(prev):
            for b in prev[i:]:
                cur.add(a & b); cur.add(a | b)
        Lev.append(cur)
    return Lev

def exact_depth_table(n):
    Lev = levels(n, 6)
    assert len(Lev[-1]) == 1 << (1 << n)
    D = {}
    for d in range(len(Lev) - 1, -1, -1):
        for f in Lev[d]:
            D[f] = d
    return D

DT = {n: exact_depth_table(n) for n in (1, 2, 3)}
for n in (1, 2, 3):
    hist = {}
    for f, d in DT[n].items():
        hist[d] = hist.get(d, 0) + 1
    say("(1) n=%d: exact depths, counts by depth %s" % (n, sorted(hist.items())))

def tt(fun, n):
    t = 0
    for x in range(1 << n):
        bits = [(x >> i) & 1 for i in range(n)]
        if fun(bits):
            t |= 1 << x
    return t

def ev(t, bits):
    x = sum(b << i for i, b in enumerate(bits))
    return (t >> x) & 1

def compose(h, m, g, mp):
    # (h <> g)(x) = h(g(x_1), ..., g(x_m)), consecutive blocks of length mp (K-04 1.2)
    return tt(lambda b: ev(h, [ev(g, b[i * mp:(i + 1) * mp]) for i in range(m)]), m * mp)

def nonconst(t, n):
    return t != 0 and t != (1 << (1 << n)) - 1

# Lemma T' and the lower bounds of Lemma T on compositions with 2 to 6 variables.
# A lower bound D(c) >= e is tested as: c is not in the class of depth <= e-1 (classes up to
# depth 2 for 6 variables, up to depth 3 for 4 variables).
LV = {1: levels(1, 1), 2: levels(2, 3), 3: levels(3, 5), 4: levels(4, 3), 6: levels(6, 2)}
say("(1) class sizes: n=4 depth<=3: %d; n=6 depth<=2: %d" % (len(LV[4][3]), len(LV[6][2])))
def depth_at_least(c, n, e):
    top = len(LV[n]) - 1
    e = min(e, top + 1)
    return e <= 0 or c not in LV[n][e - 1]
cnt = 0; capped = 0
for m, mp in [(1, 1), (1, 2), (1, 3), (2, 1), (3, 1), (2, 2), (2, 3), (3, 2)]:
    for h in range(1 << (1 << m)):
        for g in range(1 << (1 << mp)):
            if not nonconst(g, mp):
                continue
            c = compose(h, m, g, mp); n = m * mp
            dh, dg = DT[m][h], DT[mp][g]
            assert depth_at_least(c, n, dh), ("T'", m, mp, h, g)
            if nonconst(h, m):
                assert depth_at_least(c, n, dg), ("T >= D(g)", m, mp, h, g)
            if max(dh, dg) > len(LV[n]) - 1:
                capped += 1
            cnt += 1
say("(1) Lemma T' (D(h<>g) >= D(h)) and D(h<>g) >= D(g) for non-constant h, on all pairs with"
    " (m,m') in (1,1..3),(2,1),(3,1),(2,2),(2,3),(3,2):", cnt, "pairs, no failure;",
    capped, "pairs tested only up to the class depth (depth 3 on 6 variables)")

# the restriction of the proof of Lemma T', m, m' <= 3
cnt = 0
for m in range(1, 4):
    for mp in range(1, 4):
        for h in range(1 << (1 << m)):
            for g in range(1 << (1 << mp)):
                if not nonconst(g, mp):
                    continue
                found = None
                for p in range(mp):
                    for rest in itertools.product((0, 1), repeat=mp - 1):
                        b0 = list(rest[:p]) + [0] + list(rest[p:])
                        b1 = list(rest[:p]) + [1] + list(rest[p:])
                        if ev(g, b0) != ev(g, b1):
                            found = (p, rest, ev(g, b1)); break
                    if found: break
                assert found
                p, rest, pos = found
                def restricted(z):
                    x = []
                    for i in range(m):
                        x += list(rest[:p]) + [z[i]] + list(rest[p:])
                    return ev(h, [ev(g, x[i * mp:(i + 1) * mp]) for i in range(m)])
                r = tt(restricted, m)
                hneg = tt(lambda z: ev(h, [1 - v for v in z]), m)
                assert r == (h if pos == 1 else hneg)
                assert DT[m][hneg] == DT[m][h]
                cnt += 1
say("(1) restriction of the proof of Lemma T', m, m' <= 3:", cnt,
    "pairs (h, g); the restriction is h(z) or h(not z), of the same depth")
for m in (1, 2, 3):
    thr = m - 1 - math.log2(1 + math.log2(2 * m + 2))
    low = sum(1 for f, d in DT[m].items() if d <= thr)
    frac = low / (1 << (1 << m))
    assert frac < 2 ** (-(2 ** (m - 1))), (m, frac)
    mx = max(DT[m].values())
    assert mx <= m + (m - 1).bit_length()
    say("(1) Lemma T2, m=%d: fraction with D <= %.3f is %.5f < %.5f; K-04 6a: max D = %d <= %d"
        % (m, thr, frac, 2 ** (-(2 ** (m - 1))), mx, m + (m - 1).bit_length()))

# ---------------------------------------------------------------- (2) Remark 1 (N'), (O1')
def comp_eval(hs, m, x):
    # h_1 <> ... <> h_k on m^k bits; x a list of length m^k
    vals = x
    for h in reversed(hs):
        vals = [ev(h, vals[i * m:(i + 1) * m]) for i in range(len(vals) // m)]
    return vals[0]

def relevant(h, m):
    S = []
    for j in range(m):
        for x in range(1 << m):
            if ((h >> x) & 1) != ((h >> (x ^ (1 << j))) & 1):
                S.append(j); break
    return S

def prime(h, m):
    S = relevant(h, m)
    return tt(lambda b: ev(h, b) & all(b[j] for j in range(m) if j not in S), m)

def check_Nprime(hs, m):
    k = len(hs)
    Ss = [relevant(h, m) for h in hs]
    hp = [prime(h, m) for h in hs]
    for h in hp:
        assert relevant(h, m) == list(range(m))
    # e_i: an input of length m^(k-i+1) on which h'_i <> ... <> h'_k is 1 (1-based i), e_{k+1} = [1]
    # built top-down: a v-input of h'_i, then for each child a matching input of the rest
    def sat(i, v):
        if i == k + 1:
            return [v]
        y = next([(x >> t) & 1 for t in range(m)] for x in range(1 << m)
                 if ((hp[i - 1] >> x) & 1) == v)
        return [b for j in range(m) for b in sat(i + 1, y[j])]
    e = {i: sat(i, 1) for i in range(1, k + 2)}
    for i in range(1, k + 1):
        assert comp_eval(hp[i - 1:], m, e[i]) == 1
    n = m ** k
    # leaf index -> path digits (most significant = child of the root)
    fixed = {}
    for leaf in range(n):
        digits = [(leaf // m ** (k - 1 - t)) % m for t in range(k)]
        for t in range(k):
            if digits[t] not in Ss[t]:
                # node u = digits[:t] is reached through S; child u digits[t] not in S_{t+1}
                # subtree at depth t+1 gets e_{t+2}; position of this leaf in that subtree
                pos = leaf % (m ** (k - 1 - t))
                fixed[leaf] = e[t + 2][pos]
                break
    free = [l for l in range(n) if l not in fixed]
    assert len(free) == math.prod(len(S) for S in Ss)
    tests = itertools.product((0, 1), repeat=n) if n <= 12 else \
        (tuple(random.randint(0, 1) for _ in range(n)) for _ in range(400))
    for x in tests:
        y = list(x)
        for l, v in fixed.items():
            y[l] = v
        # restricted h'-composition = h-composition there; h-composition ignores fixed leaves
        assert comp_eval(hp, m, y) == comp_eval(hs, m, y), (hs, x)
        assert comp_eval(hs, m, y) == comp_eval(hs, m, list(x)), (hs, x)
    return True

cnt = 0
nc2 = [h for h in range(16) if nonconst(h, 2)]
for k in (2, 3):
    for hs in itertools.product(nc2, repeat=k):
        check_Nprime(list(hs), 2); cnt += 1
nc3 = [h for h in range(256) if nonconst(h, 3)]
for _ in range(150):
    check_Nprime([random.choice(nc3) for _ in range(2)], 3); cnt += 1
# bias towards functions with dummy variables
few3 = [h for h in nc3 if len(relevant(h, 3)) < 3]
for _ in range(150):
    check_Nprime([random.choice(few3) for _ in range(2)], 3); cnt += 1
for _ in range(20):
    check_Nprime([random.choice(few3) for _ in range(3)], 3); cnt += 1
say("(2) Remark 1 (N'): restriction of h'_1<>...<>h'_k equals h_1<>...<>h_k and h_1<>...<>h_k"
    " ignores fixed leaves:", cnt, "tuples (m=2: all, k=2,3; m=3: sampled, k=2,3)")
# dependence of compositions of all-variable functions on all m^k variables (O1')
alldep2 = [h for h in range(16) if relevant(h, 2) == [0, 1]]
for hs in itertools.product(alldep2, repeat=3):
    n = 8
    for v in range(n):
        dep = any(comp_eval(list(hs), 2, [(x >> t) & 1 for t in range(n)]) !=
                  comp_eval(list(hs), 2, [((x ^ (1 << v)) >> t) & 1 for t in range(n)])
                  for x in range(1 << n))
        assert dep
say("(2) (O1') dependence on all 8 variables: all", len(alldep2) ** 3, "triples on 2 bits")

# ---------------------------------------------------------------- (3) Corollary M (b)
for m in range(2, 4001):
    two_m = 1 << m
    k, p = 1, m
    while p < two_m:
        p *= m; k += 1
    kc = math.ceil(m / math.log2(m))
    assert k == kc, (m, k, kc)
    assert p.bit_length() - 1 >= m            # floor(log2 m^k) >= m
    assert p <= 1 << (2 * m)                  # k log2 m <= 2m
say("(3) Corollary M (b): k* = ceil(m/log m), floor(log2 m^k*) >= m, k* log2 m <= 2m, exact, 2 <= m <= 4000")

# ---------------------------------------------------------------- (4) Lemma R0
from fractions import Fraction
worst = None
for c in (0.25, 0.5, 1.0, 2.0):
    for n in range(4, 15):
        ell = int(math.floor(math.log2(n)))
        w = c * math.log2(math.log2(n))
        beta = max(1.0, math.log2(ell) / w)
        bd = n - 2 - math.log2(math.log2(2 * n + 6))    # beta * d
        S = math.floor(2 ** bd)
        b = 2 * n + 6
        per = sum(b ** j for j in range(1, 2 * S))      # trees with <= 2S-1 nodes
        pairs = sum(2 ** (2 ** mm) for mm in range(1, ell + 1))
        total = pairs * per
        half = 2 ** (2 ** n - 1)
        assert total < half, (c, n)
        r = math.log2(total) - (2 ** n - 1)
        worst = r if worst is None else max(worst, r)
say("(4) Lemma R0 count, exact, n=4..14, c in {1/4,1/2,1,2}: pairs*trees < 2^(2^n-1); "
    "largest log2(count) - (2^n - 1) = %.1f" % worst)
# leaf bound on random trees with fan-in-2 gates (charge 1) and m-ary gates (charge w)
for trial in range(3000):
    m = random.randint(2, 8); w = random.uniform(0.05, 4.0)
    beta = max(1.0, math.log2(m) / w)
    def build(depth):
        if depth == 0 or random.random() < 0.3:
            return (0.0, 1)
        if random.random() < 0.5:
            kids = [build(depth - 1) for _ in range(2)]; cost = 1.0
        else:
            kids = [build(depth - 1) for _ in range(m)]; cost = w
        return (cost + max(k[0] for k in kids), sum(k[1] for k in kids))
    wd, leaves = build(random.randint(1, 5))
    assert leaves <= 2 ** (beta * wd) * (1 + 1e-9), (m, w, wd, leaves)
say("(4) leaf bound 2^(beta*wd) on 3000 random trees: no failure")

# ---------------------------------------------------------------- (5) Lemma O3 and P2 counts, by intervals
def p2_of_L(L):
    Lam = math.ceil(math.log2(L)) if L & (L - 1) else L.bit_length() - 1
    m = L - Lam
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return m, k

def count_range(lo, hi):
    # N in [lo, hi]: number with k*ceil(log m) > log2 N, i.e. N < 2^(k w); number with 2^m <= m^k
    a = b = 0; worst = (0, None)
    for L in range(lo.bit_length() - 1, hi.bit_length()):
        s, t = max(lo, 1 << L), min(hi, (1 << (L + 1)) - 1)
        if s > t: continue
        m, k = p2_of_L(L)
        w = (m - 1).bit_length()
        a += max(0, min(t, (1 << (k * w)) - 1) - s + 1)
        if 2 ** m <= m ** k: b += t - s + 1
        r = k * w / math.log2(s)
        if r > worst[0]: worst = (r, s)
    return a, b, worst

a1, b1, w1 = count_range(128, 2 ** 20)
extra = sorted({N for j in range(8, 401) for N in (2 ** j - 1, 2 ** j, 2 ** j + 1) if N > 2 ** 20})
a2 = b2 = 0; w2 = (0, None)
for N in extra:
    L = N.bit_length() - 1
    m, k = p2_of_L(L); w = (m - 1).bit_length()
    a2 += (1 << (k * w)) > N
    b2 += 2 ** m <= m ** k
    r = k * w / math.log2(N)
    if r > w2[0]: w2 = (r, N)
say("(5) [128,2^20]: %d values; k*ceil(log m) > log N for %d; ratio max %.4f at log2 N=%.3f; gate allowed for %d"
    % (2 ** 20 - 127, a1, w1[0], math.log2(w1[1]), b1))
say("(5) above 2^20: %d values; %d; ratio max %.4f at log2 N=%.3f; gate allowed for %d"
    % (len(extra), a2, w2[0], math.log2(w2[1]), b2))
say("(5) total distinct: %d values; %d; gate allowed for %d" % (2 ** 20 - 127 + len(extra), a1 + a2, b1 + b2))

# ---------------------------------------------------------------- (6) N9 sentence 5 arithmetic
def delta(x):
    return 1 + math.log2(1 + math.log2(2 * x + 2))
# case (i), parity
for m in range(1, 46):
    for a in range(2, 2 ** 31):
        if a ** 3 > 2 ** m: break
        j = 1
        while (a ** j) ** 3 <= 2 ** m:
            cl = (a ** j - 1).bit_length()          # ceil(log2 a^j)
            assert 3 * 2 * cl <= 2 * m + 6 + 0, (m, a, j)   # 2 ceil <= 2m/3 + 2
            j += 1
say("(6)(i) parity: 2 ceil(j log a) <= 2m/3 + 2 whenever a^j <= 2^(m/3), m <= 45, all a, j")
# case (i), random g on floor(m/2) bits: m - delta(m) - (m' + ceil log m') >= ceil(m/2) - ceil(log m) - delta(m)
first_pos = None
for m in range(2, 100001):
    mp = m // 2
    lhs = m - delta(m) - (mp + (mp - 1).bit_length())
    rhs = -(-m // 2) - (m - 1).bit_length() - delta(m)
    assert lhs >= rhs - 1e-9
    if first_pos is None and rhs > 0: first_pos = m
say("(6)(i) random g on floor(m/2) bits: bound holds, 2 <= m <= 10^5; bound > 0 from m =", first_pos)
# case (iii): monotonicity, FMT comparison
xs = list(range(1, 3001))
v = [x - delta(x) for x in xs]
assert all(v[i] < v[i + 1] for i in range(len(v) - 1))
assert all(m - delta(m) >= -1e-12 for m in range(3, 100001))
for m in range(4, 600):
    for mp in range(m, 1200, 7):
        lhs = m + (m - 1).bit_length() + 2 * math.log2(mp) - (mp - delta(mp))
        assert lhs <= (m - 1).bit_length() + 2 * math.log2(m) + delta(m) + 1e-9, (m, mp)
say("(6)(iii) x - delta(x) increasing on 1..3000; m - delta(m) >= 0 for 3 <= m <= 10^5; "
    "FMT-1 comparison bound on 4 <= m < 600, m <= m' < 1200: no failure")
# where can a parity satisfy D > m - delta(m)? (upper bound 2 ceil(log m) vs m - delta(m))
last = max(m for m in range(3, 200) if 2 * (m - 1).bit_length() > m - delta(m))
say("(6)(iii) 2 ceil(log m) > m - delta(m) for some m up to", last, "(so for such m parity may lie in the class of h_2)")
say("all assertions hold")
