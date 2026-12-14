#!/usr/bin/env python3
"""Audit of K-37 (run 378): independent checks of notes/k/K-37-corollary-M-for-H-prime.md.

Written without reusing code of checks/K-37_selector_tree.py.

A. Lemma T0 / Lemma U. The sigma-circuit is built as an explicit node list (constant
   leaves, literal leaves, sigma-gates); it is evaluated as a circuit on bit-parallel truth
   tables (Python ints, one bit per input) or input by input, and compared with
   the composition computed from the definition of K-04, 1.2 by block decomposition.
   Counted: oracle gates; oracle gates on every path from a variable leaf and from a
   constant leaf (each constant leaf separately); weighted depth with charge w=1.
B. K-05's tree shape with gates for ONE function g on 2 bits (g- or not-g-gates, leaf w a
   literal of x_w): which h1<>h2 (h1,h2 on 2 bits) are computed.
C. The arithmetic of Corollary M' (b) and the comparison with K-05's Corollary M (b),
   exact integers; logs with the decimal module (60 digits) only for reported values.
D. P2 (K-04, 1.4), own implementation: counts over K-05's set of N of the N where the
   gate of fan-in m fits (2^m <= m^k) and where sigma fits (2^(m+ceil log k) <= m^k);
   the slack claim of Section 4.
"""
import itertools
import random
import sys
import time
from decimal import Decimal, getcontext

getcontext().prec = 60
rng = random.Random(378)
START = time.time()
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("  FAIL:", msg)


def clog(k):
    """ceil(log2 k), k>=1, by search."""
    b = 0
    while (1 << b) < k:
        b += 1
    return b


def flog(x):
    """floor(log2 x), x>=1 integer."""
    return x.bit_length() - 1


# truth table of a function on r bits: list of length 2^r, entry at sum a_j 2^(r-j)
def fn_index(bits):
    r = 0
    for b in bits:
        r = (r << 1) | b
    return r


def all_tables(r):
    return [tuple((code >> i) & 1 for i in range(1 << r)) for code in range(1 << (1 << r))]


# ---------------- composition from the definition (K-04, 1.2), input by input ----------
def compose_value(hs, m, xbits):
    """xbits: tuple of length m^k. Blocks of consecutive length m^(k-1)."""
    if len(hs) == 1:
        return hs[0][fn_index(xbits)]
    B = len(xbits) // m
    inner = [compose_value(hs[1:], m, xbits[j * B:(j + 1) * B]) for j in range(m)]
    return hs[0][fn_index(inner)]


# ---------------- sigma and the circuit of Lemma U, built independently ----------------
def make_sigma(hs, m):
    k = len(hs)
    b = clog(k)
    tab = [0] * (1 << (m + b))
    for s in range(1 << b):
        i = min(s + 1, k)            # h_{min(<s>+1,k)}
        for y in range(1 << m):
            tab[(s << m) | y] = hs[i - 1][y]
    return tab, b


def build_circuit(hs, m):
    """Nodes: ('c',bit) | ('x',pos) | ('g', [input ids], word). Returns nodes, root id."""
    k = len(hs)
    sig, b = make_sigma(hs, m)
    nodes = []
    # iterative construction over words, deepest level first
    ids = {}
    for length in range(k, -1, -1):
        for word in itertools.product(range(1, m + 1), repeat=length):
            if length == k:
                pos = 0
                for i, wi in enumerate(word):
                    pos += (wi - 1) * m ** (k - 1 - i)
                nodes.append(('x', pos))
                ids[word] = len(nodes) - 1
            else:
                code = length            # beta_{|v|+1} has value |v|
                ins = []
                for j in range(b):
                    nodes.append(('c', (code >> (b - 1 - j)) & 1))
                    ins.append(len(nodes) - 1)
                ins += [ids[word + (j,)] for j in range(1, m + 1)]
                nodes.append(('g', ins, word))
                ids[word] = len(nodes) - 1
    return nodes, ids[()], sig, b


VARS = {}


def var_masks(n):
    if n not in VARS:
        N = 1 << n
        var = []
        for p in range(n):
            sh = n - 1 - p
            mask = 0
            for v in range(N):
                if (v >> sh) & 1:
                    mask |= 1 << v
            var.append(mask)
        VARS[n] = var
    return VARS[n]


def eval_tt(nodes, root, sig, n):
    """bit-parallel evaluation over all 2^n inputs; input v has x_p = bit (n-1-p) of v."""
    N = 1 << n
    full = (1 << N) - 1
    var = var_masks(n)
    val = [0] * len(nodes)
    for i, nd in enumerate(nodes):
        if nd[0] == 'c':
            val[i] = full if nd[1] else 0
        elif nd[0] == 'x':
            val[i] = var[nd[1]]
        else:
            ins = [val[j] for j in nd[1]]
            r = len(ins)
            out = 0
            for a in range(1 << r):
                if sig[a]:
                    t = full
                    for j in range(r):
                        bit = (a >> (r - 1 - j)) & 1
                        t &= ins[j] if bit else (full ^ ins[j])
                        if not t:
                            break
                    out |= t
            val[i] = out
    return val[root]


def eval_one(nodes, root, sig, xbits):
    val = [0] * len(nodes)
    for i, nd in enumerate(nodes):
        if nd[0] == 'c':
            val[i] = nd[1]
        elif nd[0] == 'x':
            val[i] = xbits[nd[1]]
        else:
            val[i] = sig[fn_index([val[j] for j in nd[1]])]
    return val[root]


def path_counts(nodes, root):
    """For every leaf: max and min number of gates on a path from it to the root.
    Returns (gates, set of counts from var leaves, dict word->count for const leaves,
    weighted depth with w=1)."""
    parents = {i: [] for i in range(len(nodes))}
    for i, nd in enumerate(nodes):
        if nd[0] == 'g':
            for j in nd[1]:
                parents[j].append(i)
    # longest and shortest gate count to the root, by recursion upward
    memo_max, memo_min = {}, {}

    def up(i):
        if i in memo_max:
            return memo_max[i], memo_min[i]
        g = 1 if nodes[i][0] == 'g' else 0
        if i == root:
            res = (g, g)
        else:
            ups = [up(p) for p in parents[i]]
            res = (g + max(u[0] for u in ups), g + min(u[1] for u in ups))
        memo_max[i], memo_min[i] = res
        return res

    sys.setrecursionlimit(100000)
    gates = sum(1 for nd in nodes if nd[0] == 'g')
    var_counts = set()
    const_counts = {}
    for i, nd in enumerate(nodes):
        if nd[0] == 'x':
            var_counts.add(up(i))
        elif nd[0] == 'c':
            # the gate it feeds
            p = parents[i][0]
            word = nodes[p][2]
            const_counts.setdefault(len(word), set()).add(up(i))
    # weighted depth, charge 1 per gate
    wd = [0] * len(nodes)
    for i, nd in enumerate(nodes):
        if nd[0] == 'g':
            wd[i] = 1 + max(wd[j] for j in nd[1])
    return gates, var_counts, const_counts, wd[root]


INNER = {}
TO01 = bytes.maketrans(bytes([0, 1]), b"01")


def inner_index(rest, m):
    """For the tuple rest=(h_2..h_k): bytes over all inputs v of the index
    <g(x_1),...,g(x_m)> fed to h_1, g = h_2<>...<>h_k computed input by input from the
    definition (compose_value)."""
    key = (tuple(rest), m)
    if key not in INNER:
        k = len(rest) + 1
        n = m ** k
        B = n // m
        out = bytearray(1 << n)
        for v in range(1 << n):
            xb = tuple((v >> (n - 1 - p)) & 1 for p in range(n))
            idx = 0
            for j in range(m):
                idx = (idx << 1) | compose_value(list(rest), m, xb[j * B:(j + 1) * B])
            out[v] = idx
        INNER[key] = bytes(out)
    return INNER[key]


def reference_tt(hs, m):
    """truth table (bit v = value on input v) of h_1<>...<>h_k from the definition."""
    n = m ** len(hs)
    if len(hs) == 1:
        vals = bytes(hs[0][v] for v in range(1 << n))
    else:
        tab = bytes(list(hs[0]) + [0] * (256 - len(hs[0])))
        vals = inner_index(hs[1:], m).translate(tab)
    return int(vals.translate(TO01)[::-1], 2)


def test_U(hs, m, mode, inputs=None):
    k = len(hs)
    nodes, root, sig, b = build_circuit(hs, m)
    # sigma(beta_i, y) = h_i(y)
    for i in range(1, k + 1):
        for y in range(1 << m):
            check(sig[((i - 1) << m) | y] == hs[i - 1][y], "sigma(beta_i,.)=h_i")
    gates, vc, cc, wd = path_counts(nodes, root)
    check(gates == sum(m ** i for i in range(k)), "gate count")
    check(vc == {(k, k)}, f"var paths {vc}")
    for lvl, s in cc.items():
        check(s == {(lvl + 1, lvl + 1)}, f"const paths at level {lvl}: {s}")
    check(wd == k, "weighted depth")
    n = m ** k
    if mode == 'all':
        check(eval_tt(nodes, root, sig, n) == reference_tt(hs, m), f"function {hs}")
    else:
        for xb in inputs:
            check(eval_one(nodes, root, sig, xb) == compose_value(hs, m, xb), "value")
    return b, cc


print("Audit of K-37: independent checks")
print("python", sys.version.split()[0])

print("\nPart A: Lemma T0 and Lemma U")
T2, T3 = all_tables(2), all_tables(3)
AND2, OR2, XOR2 = (0, 0, 0, 1), (0, 1, 1, 1), (0, 1, 1, 0)
MAJ3 = tuple(1 if bin(a).count('1') >= 2 else 0 for a in range(8))
XOR3 = tuple(bin(a).count('1') & 1 for a in range(8))
AND3 = tuple(1 if a == 7 else 0 for a in range(8))
named = [([AND2, XOR2], 2), ([XOR2, AND2], 2), ([AND2, XOR2, OR2], 2),
         ([OR2, AND2, XOR2, AND2], 2), ([MAJ3, XOR3], 3), ([XOR3, AND3], 3)]
for hs, m in named:
    b, cc = test_U(hs, m, 'all')
    print(f"  named: m={m}, k={len(hs)}: sigma on {m + b} bits, all {2 ** (m ** len(hs))} inputs;"
          f" gates on a path from a constant leaf at a node of length |v|: "
          f"{ {l: sorted(s)[0][0] for l, s in sorted(cc.items())} }")
T1 = all_tables(1)
for k in (1, 2, 3, 4):
    cnt = 0
    for hs in itertools.product(T1, repeat=k):
        test_U(list(hs), 1, 'all')
        cnt += 1
    print(f"  m=1, k={k}: all {cnt} tuples, all 2 inputs (Lemma U is stated for m>=1)")
for k in (1, 2, 3):
    cnt = 0
    for hs in itertools.product(T2, repeat=k):
        test_U(list(hs), 2, 'all')
        cnt += 1
    print(f"  m=2, k={k}: all {cnt} tuples, all {2 ** (2 ** k)} inputs")
cnt = 0
for h1 in T3:
    for h2 in T3:
        test_U([h1, h2], 3, 'all')
        cnt += 1
print(f"  m=3, k=2: all {cnt} pairs, all 512 inputs")
for _ in range(40):
    test_U([rng.choice(T2) for _ in range(4)], 2, 'all')
print("  m=2, k=4 (b=2): 40 random 4-tuples, all 65536 inputs")
for k in (5, 6):
    for _ in range(30):
        hs = [rng.choice(T2) for _ in range(k)]
        ins = [tuple(rng.getrandbits(1) for _ in range(2 ** k)) for _ in range(200)]
        test_U(hs, 2, 'random', ins)
    print(f"  m=2, k={k} (b=3, unused codes): 30 random tuples, 200 random inputs")
ins27 = [tuple(rng.getrandbits(1) for _ in range(27)) for _ in range(1000)]
for _ in range(100):
    test_U([rng.choice(T3) for _ in range(3)], 3, 'random', ins27)
print("  m=3, k=3: 100 random triples, 1000 random inputs")
test_U([MAJ3, XOR3, AND3], 3, 'random', ins27)
print("  m=3, k=3: (MAJ3, XOR3, AND3), 1000 random inputs")
print("  Note, l. 230 to 231, says a path from a constant leaf at node v meets k-|v| gates;")
print("  counted above: |v|+1 (both are <= k).")

print("\nPart B: K-05's tree shape, gates for one function g on 2 bits, m=2, k=2")
funcs = set()
for g in T2:
    for neg in itertools.product((0, 1), repeat=3):
        for pol in itertools.product((0, 1), repeat=4):
            t = 0
            for v in range(16):
                x = [((v >> (3 - p)) & 1) ^ pol[p] for p in range(4)]
                left = g[(x[0] << 1) | x[1]] ^ neg[1]
                right = g[(x[2] << 1) | x[3]] ^ neg[2]
                if g[(left << 1) | right] ^ neg[0]:
                    t |= 1 << v
            funcs.add(t)
pairs_in = 0
not_in = []
for h1 in T2:
    for h2 in T2:
        if reference_tt([h1, h2], 2) in funcs:
            pairs_in += 1
        else:
            not_in.append((h1, h2))
print(f"  functions computed: {len(funcs)}; pairs whose h1<>h2 is computed: {pairs_in} of 256;"
      f" not computed: {256 - pairs_in}")
print(f"  AND<>XOR computed: {reference_tt([AND2, XOR2], 2) in funcs}")
distinct = len({reference_tt([h1, h2], 2) for h1 in T2 for h2 in T2})
print(f"  distinct functions h1<>h2 over the 256 pairs: {distinct}")

print("\nPart C: Corollary M' (b) against K-05's Corollary M (b), 2 <= m <= 3000")
LN2 = Decimal(2).ln()


def lg(x):
    return Decimal(x).ln() / LN2


max_excess = (Decimal(-1), 0)
max_gap_exact = (Decimal(-1), 0)
for m in range(2, 3001):
    # one pass over k with P = m^k: k* (least k with m^k >= 4^m), the least k in K'(m)
    # (m + ceil log k <= floor log m^k, m^k >= 4) and the least k in K(m) (m <= floor log m^k)
    ks = kp = kh = None
    k, P = 0, 1
    while ks is None or kp is None or kh is None:
        k += 1
        P *= m
        if ks is None and P >= 4 ** m:
            ks = k
        if kp is None and m + clog(k) <= flog(P) and P >= 4:
            kp = k
        if kh is None and m <= flog(P) and P >= 4:
            kh = k
    Pks = m ** ks
    check(ks <= 2 * m and ks <= 2 ** m and clog(ks) <= m, f"k* bounds m={m}")
    check(m + clog(ks) <= flog(Pks), f"fan-in m={m}")          # ell(m^k*) = floor log
    check(Pks >= 16 and Pks >= 4 ** m, f"size m={m}")          # >= n_1 if 2m >= log n_1
    check(Pks < m * 4 ** m, f"k* log m < 2m + log m, m={m}")
    if m >= 3:
        check(3 * m <= m * m, f"3m<=m^2 m={m}")
    check(kp <= ks, f"k' <= k* m={m}")
    lm = lg(m)
    Wp = lg(kp * lm)        # in units of c: w(m^k) = c log(k log m)
    Wh = lg(kh * lm)
    bound_p = lg(2 * m + lm)
    check(lg(ks * lm) < bound_p, f"strict bound m={m}")
    ex = bound_p - (1 + lm)
    if ex > max_excess[0]:
        max_excess = (ex, m)
    if Wp - Wh > max_gap_exact[0]:
        max_gap_exact = (Wp - Wh, m)
    if m in (2, 3, 4, 8, 16, 100, 1000, 3000):
        print(f"  m={m}: k*={ks}, least k in K'(m)={kp}, least k in K(m)={kh}; "
              f"W'(m)/c={float(Wp):.4f}, W(m)/c={float(Wh):.4f}, "
              f"note's bound log(2m+log m)={float(bound_p):.4f}, K-05's 1+log m={float(1 + lm):.4f}")
print(f"  largest log(2m+log m)-(1+log m): {float(max_excess[0]):.4f} at m={max_excess[1]}")
print(f"  largest W'(m)/c - W(m)/c (exact infima, N8's case, n_1 <= 4): "
      f"{float(max_gap_exact[0]):.4f} at m={max_gap_exact[1]}")

print("\nPart D: P2, K-05's set of N")


def p2_params(L):
    Lam = clog(L)
    m = L - Lam
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return m, k


# number of N in K-05's set with floor(log N) = L
count_L = {}
for L in range(7, 20):
    count_L[L] = 2 ** L                      # all N in [2^L, 2^(L+1)-1], L=7..19
count_L[20] = 2 + 1                          # 2^20, 2^20+1, 2^21-1
for L in range(21, 400):
    count_L[L] = 3                           # 2^L, 2^L+1, 2^(L+1)-1
count_L[400] = 2                             # 2^400, 2^400+1
total = sum(count_L.values())
cH = cS = 0
failL = []
first_fail = None
slack_ok = True
for L in sorted(count_L):
    m, k = p2_params(L)
    fitH = (1 << m) <= m ** k
    fitS = (1 << (m + clog(k))) <= m ** k
    cH += count_L[L] * fitH
    cS += count_L[L] * fitS
    if not fitS:
        failL.append(L)
        if first_fail is None:
            first_fail = (2 ** L, L, m, k, fitH)
    slack = flog(m ** k) - m
    if slack > clog(L) - 1:
        slack_ok = False
    # sigma fits iff clog(k) <= slack
    check(fitS == (clog(k) <= slack), f"fits iff slack, L={L}")
print(f"  values of N: {total}")
print(f"  gate of fan-in m fits (2^m <= m^k): {cH}")
print(f"  sigma fits (2^(m+ceil log k) <= m^k): {cS}")
print(f"  first N where sigma does not fit: N={first_fail[0]} (L={first_fail[1]}, m={first_fail[2]},"
      f" k={first_fail[3]}; gate of fan-in m fits: {first_fail[4]})")
print(f"  L where sigma does not fit: {len(failL)} values of L in 7..400; first ones {failL[:10]}")
print(f"  slack floor(k log m)-m <= ceil(log L)-1 for every L in 7..400: {slack_ok}")
print(f"  share of N (sigma fits): {cS / total:.4f}; of L in 21..400 where sigma fits: "
      f"{sum(1 for L in range(21, 401) if L not in failL)} of 380")

print(f"\nfailures: {len(FAIL)}")
print(f"done in {time.time() - START:.1f} s")
sys.exit(1 if FAIL else 0)
