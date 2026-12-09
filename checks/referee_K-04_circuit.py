#!/usr/bin/env python3
"""Blind referee of notes/k/K-04-composition-form.md: circuits for T_{m,k}.

Written from the note's text only (Sections 1.1 to 1.4, Lemma 1, Lemma 1U (iii)),
without reading any script of the repository.

Convention of the note, 1.1: leaves are literals z_i, not z_i, or constants; gates are
AND/OR of fan-in 2; size = number of gates; depth = largest number of gates on a path
from a leaf to the output.

Checks:
 1. Two independent direct evaluations of T_{m,k}: (a) by the recursive definition of
    the composition with consecutive blocks; (b) by the tree of words of 1.2.
 2. Construction A (mux trees, two rails) and construction B (minterms, two rails),
    built by my own code; construction A' built from the gate naming of Lemma 1U (iii)
    as the note writes it. Each is evaluated bit-parallel and compared with (a).
 3. Size and depth against the closed forms and bounds of Lemma 1 (A), (B).
 4. Corollary 1 (size <= 3/2 N^2, depth <= log^2 N) for P1 and P2 by closed forms.
 5. Lemma 0(c): every two-argument function and its negation in the listed forms.
 6. Small exhaustive depth table for m <= 3 (Lemma 6 (a), (b) sanity).
"""
import math
import random
import sys
import time

random.seed(20261209)
T0 = time.time()
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)


# ---------------------------------------------------------------- direct evaluation
def h_tau(tau, a):
    # tau: list of 2^m bits; a: list of m bits, a[0] most significant
    idx = 0
    for bit in a:
        idx = 2 * idx + bit
    return tau[idx]


def compose_eval(taus, x, m):
    """(h_{tau_1} <> ... <> h_{tau_k})(x), by the recursive definition with blocks."""
    k = len(taus)
    if k == 1:
        assert len(x) == m
        return h_tau(taus[0], x)
    bl = m ** (k - 1)
    assert len(x) == m * bl
    vals = [compose_eval(taus[1:], x[i * bl:(i + 1) * bl], m) for i in range(m)]
    return h_tau(taus[0], vals)


def tree_eval(taus, x, m):
    """Evaluation by the tree of words: node u (|u|<k) computes h_{|u|+1} of children."""
    k = len(taus)

    def pos(word):  # word: tuple of letters in 1..m, length k
        return sum((w - 1) * m ** (k - 1 - i) for i, w in enumerate(word))

    def val(word):
        if len(word) == k:
            return x[pos(word)]
        return h_tau(taus[len(word)], [val(word + (j,)) for j in range(1, m + 1)])

    return val(())


def T_direct(z, m, k):
    n = k * 2 ** m + m ** k
    assert len(z) >= n
    taus = [z[i * 2 ** m:(i + 1) * 2 ** m] for i in range(k)]
    x = z[k * 2 ** m:n]
    return compose_eval(taus, x, m)


# ---------------------------------------------------------------- circuits
class Circuit:
    """Leaves: ('v', pos, neg) or ('c', bit). Gates: ('and'|'or', ref, ref)."""

    def __init__(self):
        self.gates = []
        self.depth = []

    def leafdepth(self, ref):
        return 0 if ref[0] in ('v', 'c') else self.depth[ref[1]]

    def gate(self, op, a, b):
        self.gates.append((op, a, b))
        self.depth.append(1 + max(self.leafdepth(a), self.leafdepth(b)))
        return ('g', len(self.gates) - 1)

    def size(self):
        return len(self.gates)

    def evaluate(self, out, varmasks, full):
        vals = [0] * len(self.gates)

        def rv(ref):
            if ref[0] == 'v':
                v = varmasks[ref[1]]
                return (full ^ v) if ref[2] else v
            if ref[0] == 'c':
                return full if ref[1] else 0
            return vals[ref[1]]

        for i, (op, a, b) in enumerate(self.gates):
            vals[i] = (rv(a) & rv(b)) if op == 'and' else (rv(a) | rv(b))
        return rv(out)

    def outdepth(self, out):
        return self.leafdepth(out)


def lit(pos, neg=False):
    return ('v', pos, 1 if neg else 0)


def balanced(C, op, items):
    """Balanced tree; depth ceil(log2 len), len-1 gates."""
    if len(items) == 1:
        return items[0]
    h = (len(items) + 1) // 2
    return C.gate(op, balanced(C, op, items[:h]), balanced(C, op, items[h:]))


def build_A(m, k):
    """My construction A: per node, two mux trees (positive and negative rail)."""
    C = Circuit()
    xoff = k * 2 ** m
    # rails[level][p] = (pos_ref, neg_ref); level k+1 = leaves x
    below = [(lit(xoff + p), lit(xoff + p, True)) for p in range(m ** k)]
    for i in range(k, 0, -1):  # level i, 1 = root
        toff = (i - 1) * 2 ** m
        cur = []
        for p in range(m ** (i - 1)):
            a = below[p * m:(p + 1) * m]  # a[j-1] = rails of child j

            def sel(neg, j, base):
                # selects among table entries with first j bits fixed (base = prefix value)
                if j == m:
                    return lit(toff + base, neg)
                lo = sel(neg, j + 1, 2 * base)      # bit a_{j+1} = 0
                hi = sel(neg, j + 1, 2 * base + 1)  # bit a_{j+1} = 1
                g1 = C.gate('and', a[j][0], hi)
                g0 = C.gate('and', a[j][1], lo)
                return C.gate('or', g1, g0)

            cur.append((sel(False, 0, 0), sel(True, 0, 0)))
        below = cur
    return C, below[0][0]


def build_B(m, k):
    """My construction B: shared minterms, two OR trees."""
    C = Circuit()
    xoff = k * 2 ** m
    below = [(lit(xoff + p), lit(xoff + p, True)) for p in range(m ** k)]
    for i in range(k, 0, -1):
        toff = (i - 1) * 2 ** m
        cur = []
        for p in range(m ** (i - 1)):
            a = below[p * m:(p + 1) * m]
            E = []
            for b in range(2 ** m):
                bits = [(b >> (m - 1 - j)) & 1 for j in range(m)]  # b_1 most significant
                E.append(balanced(C, 'and', [a[j][0] if bits[j] else a[j][1] for j in range(m)]))
            pos = balanced(C, 'or', [C.gate('and', lit(toff + b), E[b]) for b in range(2 ** m)])
            neg = balanced(C, 'or', [C.gate('and', lit(toff + b, True), E[b]) for b in range(2 ** m)])
            cur.append((pos, neg))
        below = cur
    return C, below[0][0]


def build_from_naming(m, k):
    """Construction A' from the gate names of Lemma 1U (ii), (iii), as the note writes:
    name (i,p,r,q,s); heap children 2q+1 (first bit 0) and 2q+2; heap position
    q' >= 2^m-1 is table literal b = q'-(2^m-1) of level i at input (i-1)2^m+b; the heap
    node at depth j-1 reads child j of node p = node pm+j-1 of level i+1, or input x at
    k2^m+pm+j-1 when i = k. Slots: two AND, one OR (my reading: s=0 AND with the
    0-branch and NOT a_j, s=1 AND with the 1-branch and a_j, s=2 OR)."""
    C = Circuit()
    names = {}
    order = []
    # create gates in an order where inputs exist: levels from k down, heap from leaves up
    for i in range(k, 0, -1):
        for p in range(m ** (i - 1)):
            for r in ('+', '-'):
                for q in range(2 ** m - 2, -1, -1):
                    j = int(math.floor(math.log2(q + 1))) + 1  # heap depth j-1

                    def child_ref(qq):
                        if qq >= 2 ** m - 1:
                            b = qq - (2 ** m - 1)
                            return lit((i - 1) * 2 ** m + b, r == '-')
                        return names[(i, p, r, qq, 2)]

                    if i == k:
                        apos = lit(k * 2 ** m + p * m + j - 1)
                        aneg = lit(k * 2 ** m + p * m + j - 1, True)
                    else:
                        c = p * m + j - 1
                        apos = names[(i + 1, c, '+', 0, 2)]
                        aneg = names[(i + 1, c, '-', 0, 2)]
                    g0 = C.gate('and', aneg, child_ref(2 * q + 1))
                    names[(i, p, r, q, 0)] = g0
                    g1 = C.gate('and', apos, child_ref(2 * q + 2))
                    names[(i, p, r, q, 1)] = g1
                    names[(i, p, r, q, 2)] = C.gate('or', g0, g1)
    # check name field bounds of (ii)
    n = k * 2 ** m + m ** k
    for (i, p, r, q, s) in names:
        check(i <= k and p < m ** (i - 1) and q < 2 ** m - 1 and s < 3 and max(i, p, q) <= n,
              f"name bounds m={m} k={k} {(i, p, r, q, s)}")
    return C, names[(1, 0, '+', 0, 2)]


# ---------------------------------------------------------------- test harness
def masks_exhaustive(n):
    S = 1 << n
    full = (1 << S) - 1
    masks = []
    for i in range(n):
        blk = 1 << i
        pat = ((1 << blk) - 1) << blk  # length 2*blk: zeros then ones
        length = 2 * blk
        while length < S:
            pat |= pat << length
            length *= 2
        masks.append(pat & full)
    samples = None
    return masks, full, S, samples


def masks_random(n, S):
    samples = [[random.getrandbits(1) for _ in range(n)] for _ in range(S)]
    masks = []
    for i in range(n):
        v = 0
        for s in range(S):
            if samples[s][i]:
                v |= 1 << s
        masks.append(v)
    return masks, (1 << S) - 1, S, samples


def run_pair(m, k, exhaustive_limit=18, nrand=2000):
    n = k * 2 ** m + m ** k
    if n <= exhaustive_limit:
        masks, full, S, _ = masks_exhaustive(n)
        samples = [[(s >> i) & 1 for i in range(n)] for s in range(S)]
        mode = "exhaustive"
    else:
        masks, full, S, samples = masks_random(n, nrand)
        mode = f"random {nrand}"
    # direct values, two ways
    want = 0
    for s, z in enumerate(samples):
        v1 = T_direct(z, m, k)
        if s < 300:
            taus = [z[i * 2 ** m:(i + 1) * 2 ** m] for i in range(k)]
            v2 = tree_eval(taus, z[k * 2 ** m:n], m)
            check(v1 == v2, f"words vs blocks m={m} k={k} sample {s}")
        if v1:
            want |= 1 << s
    nodes = (m ** k - 1) // (m - 1)
    res = []
    for name, builder in (("A", build_A), ("A'(1U naming)", build_from_naming), ("B", build_B)):
        C, out = builder(m, k)
        got = C.evaluate(out, masks, full)
        ok = (got == want)
        check(ok, f"circuit {name} wrong m={m} k={k}")
        size, depth = C.size(), C.outdepth(out)
        if name.startswith("A"):
            sz_closed = 6 * (2 ** m - 1) * nodes
            d_closed = 2 * k * m
            bound = 3 * n * n / (2 * k)
        else:
            sz_closed = (2 ** m * (m + 3) - 2) * nodes
            d_closed = k * (m + 1 + math.ceil(math.log2(m)))
            bound = 5 * n * n / (4 * k)
        check(size == sz_closed, f"{name} size {size} != closed {sz_closed} m={m} k={k}")
        check(depth == d_closed, f"{name} depth {depth} != closed {d_closed} m={m} k={k}")
        check(size <= bound, f"{name} size {size} > bound {bound} m={m} k={k}")
        res.append(f"{name}: ok={ok} size={size} (closed {sz_closed}, bound {bound:.1f}) depth={depth} (closed {d_closed})")
    print(f"m={m} k={k} n={n} [{mode}]")
    for r in res:
        print("   ", r)


print("== Section 1: circuits for T_{m,k} against direct evaluation ==")
pairs = [(2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (3, 1), (3, 2), (3, 3), (3, 4),
         (4, 1), (4, 2), (4, 3), (5, 1), (5, 2), (5, 3), (6, 1), (6, 2), (7, 1), (7, 2)]
for (m, k) in pairs:
    run_pair(m, k)
    sys.stdout.flush()

# ---------------------------------------------------------------- padded family check
print("\n== Padded T_N: one N under P2 and one under P1, random z of length N ==")


def P2_params(N):
    L = N.bit_length() - 1
    Lam = (L - 1).bit_length()  # ceil(log2 L) for L >= 1
    m = L - Lam
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return L, Lam, m, k


for N in (128, 200, 255, 256, 300):
    L, Lam, m, k = P2_params(N)
    n = k * 2 ** m + m ** k
    C, out = build_A(m, k)
    masks, full, S, samples = masks_random(N, 300)
    want = 0
    for s, z in enumerate(samples):
        if T_direct(z, m, k):
            want |= 1 << s
    got = C.evaluate(out, masks, full)
    check(got == want, f"padded P2 N={N}")
    print(f"N={N}: L={L} Lambda={Lam} m={m} k={k} n={n} <= N: {n <= N}; circuit A ok: {got == want}; "
          f"size {C.size()} <= 1.5N^2={1.5 * N * N}: {C.size() <= 1.5 * N * N}; depth {C.outdepth(out)} <= log^2 N={math.log2(N) ** 2:.2f}")

# ---------------------------------------------------------------- Lemma 0(c)
print("\n== Lemma 0(c): two-argument functions and their negations ==")
# a function of (u,w) as a 4-bit table over (u,w) in 00,01,10,11
lits = {}
for name, tab in (("u", 0b1100), ("~u", 0b0011), ("w", 0b1010), ("~w", 0b0101)):
    lits[name] = tab
forms = {0b0000: "0", 0b1111: "1"}
for a, ta in lits.items():
    forms.setdefault(ta, a)
for a, ta in lits.items():
    for b, tb in lits.items():
        forms.setdefault(ta & tb, f"{a}&{b}")
        forms.setdefault(ta | tb, f"{a}|{b}")
for a, ta in lits.items():
    for b, tb in lits.items():
        for c, tc in lits.items():
            for d, td in lits.items():
                forms.setdefault((ta & tb) | (tc & td), f"({a}&{b})|({c}&{d})")
missing = [t for t in range(16) if t not in forms]
check(not missing, f"Lemma 0(c) missing forms {missing}")
print("all 16 two-argument functions have a form of depth <= 2:", not missing)

# ---------------------------------------------------------------- exact depths, m <= 3
print("\n== Exact D(h) for all h on m <= 3 bits (convention 1.1) ==")


def depth_table(m):
    S = 2 ** m
    full = (1 << S) - 1
    var = []
    for j in range(m):
        t = 0
        for x in range(S):
            if (x >> (m - 1 - j)) & 1:
                t |= 1 << x
        var.append(t)
    level = set([0, full] + var + [full ^ v for v in var])
    D = {f: 0 for f in level}
    d = 0
    while len(D) < 2 ** S:
        d += 1
        cur = list(D.keys())
        new = set()
        for i, a in enumerate(cur):
            for b in cur[i:]:
                for c in (a & b, a | b):
                    if c not in D:
                        new.add(c)
        for c in new:
            D[c] = d
    return D


for m in (1, 2, 3):
    D = depth_table(m)
    mx = max(D.values())
    ub = m + math.ceil(math.log2(m)) if m > 1 else 1
    lb = m - math.log2(1 + math.log2(2 * m + 2))
    check(mx <= ub, f"Lemma 6a m={m}")
    check(mx > lb, f"Lemma 6b m={m}")
    print(f"m={m}: max D(h) = {mx}; Lemma 6a bound m+ceil(log m) = {ub}; Lemma 6b: some h has D > {lb:.3f}")

# Lemma 0 (b), (c) on all functions of m <= 3 bits: D <= D' <= D+1 and D <= 2 D_B2
print("\n== Lemma 0 (b), (c): exact D, D' (NOT gates counted), D_B2 for all h on m <= 3 bits ==")


def depth_table_general(m, mode):
    S = 2 ** m
    full = (1 << S) - 1
    var = []
    for j in range(m):
        t = 0
        for x in range(S):
            if (x >> (m - 1 - j)) & 1:
                t |= 1 << x
        var.append(t)
    start = set([0, full] + var)  # leaves: variables and constants
    D = {f: 0 for f in start}
    d = 0
    while len(D) < 2 ** S:
        d += 1
        cur = list(D.keys())
        new = set()
        for a in cur:
            if mode == "dprime":
                c = full ^ a
                if c not in D:
                    new.add(c)
            for b in cur:
                if mode == "dprime":
                    outs = (a & b, a | b)
                else:  # all 16 two-argument gates
                    outs = (a & b, a | b, a ^ b, full ^ (a & b), full ^ (a | b), full ^ (a ^ b),
                            a & (full ^ b), (full ^ a) & b, a | (full ^ b), (full ^ a) | b,
                            a, b, full ^ a, full ^ b, 0, full)
                for c in outs:
                    if c not in D:
                        new.add(c)
        for c in new:
            D[c] = d
    return D


for m in (1, 2, 3):
    D = depth_table(m)
    Dp = depth_table_general(m, "dprime")
    Db = depth_table_general(m, "b2")
    okb = all(D[f] <= Dp[f] <= D[f] + 1 for f in D)
    okc = all(D[f] <= 2 * Db[f] for f in D)
    check(okb, f"Lemma 0b m={m}")
    check(okc, f"Lemma 0c m={m}")
    print(f"m={m}: D<=D'<=D+1 for all {len(D)} functions: {okb}; D<=2 D_B2: {okc}; "
          f"max D={max(D.values())}, max D'={max(Dp.values())}, max D_B2={max(Db.values())}")

# Lemma 6(b) counting inequality for m up to 2000, in exact integer form where possible
print("\n== Lemma 6(b) counting: with d = floor(m - log(1+log(2m+2))), 2^d (1+log(2m+2)) <= 2^m ==")
bad = []
for m in range(2, 2001):
    y = m - math.log2(1 + math.log2(2 * m + 2))
    d = math.floor(y)
    # check with a margin; floats suffice here since y is far from integers or we verify exactly
    # 2^d (1+log(2m+2)) <= 2^m in log form: d + log(1+log(2m+2)) <= m
    if not d + math.log2(1 + math.log2(2 * m + 2)) <= m + 1e-12:
        bad.append(m)
    if m >= 2 and d < 0:
        bad.append(("d<0", m))
    # and the count bound 2^(2^d - 1) (2m+2)^(2^d) < 2^(2^d (1+log(2m+2))): log form
    # count bound 2^(2^d-1)(2m+2)^(2^d) < 2^(2^d(1+log(2m+2))): exponent difference is -1
    # (exact: the left exponent is 2^d - 1 + 2^d log(2m+2), the right 2^d + 2^d log(2m+2))
check(not bad, f"Lemma 6b counting fails at {bad[:5]}")
print("violations:", bad[:5])

print(f"\nTotal failures: {len(FAIL)}; time {time.time() - T0:.1f} s")
