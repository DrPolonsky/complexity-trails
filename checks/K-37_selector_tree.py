#!/usr/bin/env python3
"""K-37: sanity checks for notes/k/K-37-corollary-M-for-H-prime.md.

A. Lemma T0 and Lemma U on small cases: the sigma-circuit with the level hardwired by
   constant leaves computes h_1 <> ... <> h_k (K-04, 1.2), with sum_{i<k} m^i oracle
   gates and k oracle gates on every path from a variable leaf, at most k on any path.
B. The step that fails as written: for m=2, k=2, which h_1 <> h_2 are computed by the
   tree of K-05's shape with gates for ONE function g on 2 bits (g- or not-g-gates,
   each leaf a literal of its own variable)?
C. The arithmetic of Corollary M' (b), 2 <= m <= 3000, exact integers.
D. Under P2: count the N with 2^m <= m^k (K-05's condition) and with
   2^(m + ceil(log k)) <= m^k (the condition here), over K-05's set of N.

Truth tables: a function on m bits is a tuple of length 2^m, indexed by
<a> = sum_j a_j 2^(m-j), a_1 the most significant bit (K-04, 1.3).
Deterministic: fixed random seed. No floating point in any assertion.
"""
import itertools
import math
import random
import sys
import time

random.seed(37)
T0 = time.time()


def idx(bits):
    v = 0
    for b in bits:
        v = 2 * v + b
    return v


def h_eval(h, bits):
    return h[idx(bits)]


def compose_eval(hs, m, x):
    """(h_1 <> (h_2 <> ... <> h_k))(x) by the recursive definition of K-04, 1.2."""
    k = len(hs)
    if k == 1:
        return h_eval(hs[0], x)
    blk = m ** (k - 1)
    vals = [compose_eval(hs[1:], m, x[j * blk:(j + 1) * blk]) for j in range(m)]
    return h_eval(hs[0], vals)


def clog2(k):
    """ceil(log2 k) for k >= 1, exact."""
    return (k - 1).bit_length()


def sigma_table(hs, m):
    k = len(hs)
    b = clog2(k)
    tab = []
    for s in range(2 ** b):
        hsel = hs[min(s + 1, k) - 1]
        for y in range(2 ** m):
            tab.append(hsel[y])
    return tuple(tab), b


def build_lemma_U(hs, m):
    """The sigma-circuit of Lemma U. Nodes: ('const', bit), ('var', pos), ('gate', [ids])."""
    k = len(hs)
    sig, b = sigma_table(hs, m)
    nodes = []

    def new(node):
        nodes.append(node)
        return len(nodes) - 1

    def build(v):
        if len(v) == k:
            pos = sum((v[i] - 1) * m ** (k - 1 - i) for i in range(k))
            return new(('var', pos))
        level = len(v) + 1
        code = level - 1  # <beta_level> = level - 1
        consts = [new(('const', (code >> (b - 1 - j)) & 1)) for j in range(b)]
        kids = [build(v + (j,)) for j in range(1, m + 1)]
        return new(('gate', consts + kids))

    out = build(())
    return nodes, out, sig, b


def eval_circuit(nodes, out, sig, x):
    val = [None] * len(nodes)
    for i, nd in enumerate(nodes):  # children are created before parents
        if nd[0] == 'const':
            val[i] = nd[1]
        elif nd[0] == 'var':
            val[i] = x[nd[1]]
        else:
            val[i] = sig[idx([val[j] for j in nd[1]])]
    return val[out]


def path_stats(nodes, out):
    INF = float('inf')
    mx_var, mn_var, mx_all = [0] * len(nodes), [0] * len(nodes), [0] * len(nodes)
    gates = 0
    for i, nd in enumerate(nodes):
        if nd[0] == 'const':
            mx_var[i], mn_var[i], mx_all[i] = -INF, INF, 0
        elif nd[0] == 'var':
            mx_var[i], mn_var[i], mx_all[i] = 0, 0, 0
        else:
            gates += 1
            ins = nd[1]
            mx_var[i] = 1 + max(mx_var[j] for j in ins)
            mn_var[i] = 1 + min(mn_var[j] for j in ins)
            mx_all[i] = 1 + max(mx_all[j] for j in ins)
    return gates, mx_var[out], mn_var[out], mx_all[out]


def check_U(hs, m, inputs):
    k = len(hs)
    nodes, out, sig, b = build_lemma_U(hs, m)
    assert len(sig) == 2 ** (m + b)
    for i in range(k):  # sigma(beta_i, y) = h_i(y)
        for y in range(2 ** m):
            assert sig[i * 2 ** m + y] == hs[i][y]
    gates, mxv, mnv, mxa = path_stats(nodes, out)
    assert gates == sum(m ** i for i in range(k)), (gates, m, k)
    assert mxv == k and mnv == k and mxa == k, (mxv, mnv, mxa, k)
    for x in inputs:
        assert eval_circuit(nodes, out, sig, x) == compose_eval(hs, m, x)
    return b


def all_inputs(n):
    return [tuple((v >> (n - 1 - i)) & 1 for i in range(n)) for v in range(2 ** n)]


def all_funcs(m):
    return [tuple((v >> j) & 1 for j in range(2 ** m)) for v in range(2 ** (2 ** m))]


print("K-37 sanity checks")
print("python", sys.version.split()[0])

# ---------------------------------------------------------------- Part A
print("\nPart A: Lemma T0 and Lemma U")
F2 = all_funcs(2)
for k in (1, 2, 3):
    inputs = all_inputs(2 ** k)
    cnt = 0
    for hs in itertools.product(F2, repeat=k):
        b = check_U(list(hs), 2, inputs)
        cnt += 1
    print(f"  m=2, k={k}: all {cnt} tuples, all {len(inputs)} inputs each; "
          f"sigma fan-in m+b={2 + b}; gates={sum(2 ** i for i in range(k))}, "
          f"k oracle gates on every variable path, at most k on any path: OK")
F3 = all_funcs(3)
inputs = all_inputs(9)
for _ in range(3000):
    hs = [random.choice(F3) for _ in range(2)]
    check_U(hs, 3, inputs)
print(f"  m=3, k=2: 3000 random pairs, all {len(inputs)} inputs each: OK")
rand_inputs = [tuple(random.getrandbits(1) for _ in range(27)) for _ in range(2000)]
for _ in range(200):
    hs = [random.choice(F3) for _ in range(3)]
    check_U(hs, 3, rand_inputs)
print("  m=3, k=3: 200 random triples, 2000 random inputs each: OK")
# k=5 so that sigma has b=3 selector bits and an unused code (min(<s>+1,k))
for _ in range(50):
    hs = [random.choice(F2) for _ in range(5)]
    check_U(hs, 2, [tuple(random.getrandbits(1) for _ in range(32)) for _ in range(300)])
print("  m=2, k=5 (b=3): 50 random 5-tuples, 300 random inputs each: OK")

# ---------------------------------------------------------------- Part B
print("\nPart B: the tree of K-05's shape with gates for one function g (m=2, k=2)")


def tt4(fun):
    """truth table of a function of 4 bits as an int, x indexed as in K-04."""
    t = 0
    for v in range(16):
        x = [(v >> (3 - i)) & 1 for i in range(4)]
        if fun(x):
            t |= 1 << v
    return t


one_g = set()
for g in F2:
    for types in itertools.product((0, 1), repeat=3):
        for pol in itertools.product((0, 1), repeat=4):
            def fun(x, g=g, types=types, pol=pol):
                lits = [x[i] ^ pol[i] for i in range(4)]
                c1 = g[idx(lits[0:2])] ^ types[1]
                c2 = g[idx(lits[2:4])] ^ types[2]
                return g[idx([c1, c2])] ^ types[0]
            one_g.add(tt4(fun))
pairs_ok = 0
for h1 in F2:
    for h2 in F2:
        t = tt4(lambda x: compose_eval([h1, h2], 2, x))
        if t in one_g:
            pairs_ok += 1
AND = (0, 0, 0, 1)
XOR = (0, 1, 1, 0)
t_ax = tt4(lambda x: compose_eval([AND, XOR], 2, x))
print(f"  functions computed by such trees: {len(one_g)}")
print(f"  pairs (h1,h2) on 2 bits whose h1<>h2 is computed by such a tree: "
      f"{pairs_ok} of 256")
print(f"  AND<>XOR computed by such a tree: {t_ax in one_g}")
assert t_ax not in one_g

# ---------------------------------------------------------------- Part C
print("\nPart C: Corollary M' (b), 2 <= m <= 3000")
worst = None
for m in range(2, 3001):
    k = 1
    while m ** k < 4 ** m:  # k* = least k with k log m >= 2m
        k += 1
    assert m ** (k - 1) < 4 ** m <= m ** k
    assert k <= 2 * m and k <= 2 ** m
    assert clog2(k) <= m
    # fan-in: m + ceil(log k*) <= floor(k* log m)  <=>  2^(m+ceil log k*) <= m^k*
    assert 2 ** (m + clog2(k)) <= m ** k
    # m^k* >= 2^(2m) >= 16 ; k* log m < 2m + log m  <=>  m^k* < 4^m * m
    assert m ** k >= 16 and m ** k < 4 ** m * m
    # 2m + log m <= 3m  <=>  m <= 2^m ; for m >= 3: 3m <= m^2
    assert m <= 2 ** m
    if m >= 3:
        assert 3 * m <= m * m
    gap = math.log2(2 * m + math.log2(m)) - (1 + math.log2(m))  # report only
    if worst is None or gap > worst[0]:
        worst = (gap, m)
print("  all integer assertions hold")
print(f"  largest log(2m+log m) - (1+log m) over the range: {worst[0]:.4f} at m={worst[1]}"
      " (floating point, reported only)")

# ---------------------------------------------------------------- Part D
print("\nPart D: P2, the gate of K-05 (fan-in m) against sigma (fan-in m+ceil log k)")


def p2(N):
    L = N.bit_length() - 1
    Lam = clog2(L)
    m = L - Lam
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return L, m, k


cache = {}
Ns = list(range(128, 2 ** 20 + 1)) + [2 ** 20 + 1]
for j in range(21, 401):
    Ns += [2 ** j - 1, 2 ** j, 2 ** j + 1]
assert len(Ns) == len(set(Ns)) == 1049590
cntH = cntHp = 0
fail_Hp_examples = []
fail_L = set()
for N in Ns:
    L = N.bit_length() - 1
    if L not in cache:
        _, m, k = p2(N)
        cache[L] = (m, k, 2 ** m <= m ** k, 2 ** (m + clog2(k)) <= m ** k)
    m, k, cH, cHp = cache[L]
    cntH += cH
    cntHp += cHp
    assert cH or not cHp
    if not cHp:
        fail_L.add(L)
        if len(fail_Hp_examples) < 3 or (cH and len(fail_Hp_examples) < 6):
            fail_Hp_examples.append((N, L, m, k, cH))
print(f"  values of N: {len(Ns)}")
print(f"  2^m <= m^k (K-05's condition; K-05's log: 1033146): {cntH}")
print(f"  2^(m+ceil log k) <= m^k (Lemma M' fits): {cntHp}")
print(f"  values of L = floor(log N) where sigma does not fit: {sorted(fail_L)}")
for (N, L, m, k, cH) in fail_Hp_examples:
    print(f"    e.g. N={N}: L={L}, m={m}, k={k}, K-05's gate fits: {cH}")
assert cntH == 1033146

# ---------------------------------------------------------------- Part D2 (run 3)
# What the count of Part D is made of: both conditions depend on L only.
print("\nPart D2 (added in run 3): the count of Part D by L = floor(log N)")
weight = {}
for N in Ns:
    L = N.bit_length() - 1
    weight[L] = weight.get(L, 0) + 1
assert sum(weight.values()) == len(Ns)
assert all(weight[L] == 2 ** L for L in range(7, 20))
assert all(weight[L] == 3 for L in range(20, 400)) and weight[400] == 2
print("  weights: 2^L for 7 <= L <= 19; 3 for 20 <= L <= 399; 2 for L = 400")
small_Hp = [L for L in range(7, 21) if cache[L][3]]
small_H = [L for L in range(7, 21) if cache[L][2]]
print(f"  7 <= L <= 20: sigma condition holds at L in {small_Hp}; "
      f"K-05's at L in {small_H}")
from_small = sum(weight[L] for L in small_Hp)
print(f"  of the {cntHp} values of N, {from_small} come from L in {small_Hp}, "
      f"{cntHp - from_small} from L >= 21")
assert from_small + sum(weight[L] for L in range(21, 401) if cache[L][3]) == cntHp
nHp = sum(1 for L in range(21, 401) if cache[L][3])
nH = sum(1 for L in range(21, 401) if cache[L][2])
print(f"  21 <= L <= 400 (380 values of L): sigma condition at {nHp}, K-05's at {nH}")


def p2_L(L):
    Lam = clog2(L)
    m = L - Lam
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return m, k


nHp2 = nH2 = 0
for L in range(1000, 3000):
    m, k = p2_L(L)
    nH2 += (2 ** m <= m ** k)
    nHp2 += (2 ** (m + clog2(k)) <= m ** k)
print(f"  1000 <= L < 3000 (2000 values of L): sigma condition at {nHp2}, K-05's at {nH2}")

# ---------------------------------------------------------------- Part E (run 3)
# Corollary M' (d): k_m = least k with m^k >= 2^(m + ceil log m) lies in K'(m)
# (N8's case, m >= log n_1) and m^(k_m) <= 4^m, so W'(m) <= c log(2m) = c(1 + log m).
print("\nPart E (added in run 3): Corollary M' (d), exact integers")
for m in range(4, 3001):
    lam = clog2(m)
    k = 1
    while m ** k < 2 ** (m + lam):
        k += 1
    assert m ** (k - 1) < 2 ** (m + lam) <= m ** k          # k = k_m, least
    assert k <= m <= 2 ** lam                                # so ceil(log k) <= lam
    assert clog2(k) <= lam
    assert 2 ** (m + clog2(k)) <= m ** k                     # fan-in: m + b <= floor(log m^k)
    assert m ** k >= 2 ** m and m ** k >= 64                 # size: >= n_1 if m >= log n_1
    assert m ** k <= 4 ** m                                  # k log m <= 2m
    if m in (4, 5, 6):
        print(f"  m={m}: k_m={k}, m^k_m={m ** k} <= 4^m={4 ** m}; "
              f"m+ceil(log k_m)={m + clog2(k)} <= floor(log m^k_m)={(m ** k).bit_length() - 1}")
    if m >= 7:
        assert 2 * m * m <= 2 ** m                           # 2 log m + 1 <= m
print("  4 <= m <= 3000: k_m <= m, fan-in, m^k_m >= 2^m, m^k_m <= 4^m: all hold")
# m = 2: k = 4 lies in K'(2) when n_1 <= 16; w = c log log 16 = 2c = c(1 + log 2)
assert 2 + clog2(4) <= (2 ** 4).bit_length() - 1 == 4
print("  m=2: k=4: 2+ceil(log 4)=4 <= floor(log 16)=4; log log 16 = 2 = 1 + log 2")
# m = 3: no k <= 3 lies in K'(3); k = 4 does; 3^4 = 81 > 64 = 2^(1 + log 3 + ... ) i.e. 4 log 3 > 6
for k in (1, 2, 3):
    assert 3 + clog2(k) > (3 ** k).bit_length() - 1
assert 3 + clog2(4) <= (3 ** 4).bit_length() - 1 and 3 ** 4 > 2 ** 6
print("  m=3: k=1,2,3 not in K'(3); k=4 is; 3^4=81 > 64, so c log(4 log 3) > c log 6 = c(1+log 3)")
# where the least k of K'(m) equals the least k of K(m) (N8's case, n_1 <= 2^m):
same = 0
for m in range(2, 3001):
    kH = 1
    while (m ** kH).bit_length() - 1 < m:
        kH += 1
    kHp = 1
    while (m ** kHp).bit_length() - 1 < m + clog2(kHp):
        kHp += 1
    assert kHp >= kH
    same += (kHp == kH)
print(f"  2 <= m <= 3000: least k of K'(m) equals least k of K(m) (n_1 small) for {same} values of m")
print(f"\nall checks done in {time.time() - T0:.1f} s")
