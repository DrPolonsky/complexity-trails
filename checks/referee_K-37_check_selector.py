#!/usr/bin/env python3
"""Referee's own check of Lemma T0 and Lemma U (K-37, Section 3.2).

Independent of the manuscript's script: bit-parallel truth tables as Python ints.
- composition by the recursive definition with consecutive blocks (K-04, 1.2);
- the sigma-circuit built as a DAG keyed by words v in [m]^{<k}, leaves x_w at
  position sum_i (w_i - 1) m^(k-i), selector inputs = SHARED constant leaves 0 and 1
  (fan-out unbounded), and also a variant with private constant leaves per gate;
- gate count, min/max number of oracle gates on paths from variable leaves and
  from constant leaves, weighted depth in units of w;
- sigma(beta_i, y) = h_i(y) for all i, y; fan-in m + ceil(log2 k).
Functions on m bits are tuples of length 2^m indexed by <a> = sum a_j 2^(m-j).
"""
import itertools
import random
import sys
import time

random.seed(20261214)
T = time.time()


def ceil_log2(k):
    b = 0
    while (1 << b) < k:
        b += 1
    return b


def sigma_fn(hs, m):
    k = len(hs)
    b = ceil_log2(k)

    def s(bits):  # bits: tuple of b + m bits, selector first
        sel = 0
        for j in range(b):
            sel = sel * 2 + bits[j]
        y = 0
        for j in range(m):
            y = y * 2 + bits[b + j]
        i = min(sel + 1, k)
        return hs[i - 1][y]
    return s, b


def apply_fn(fn, r, ins, full):
    """bit-parallel: value of fn(ins[0..r-1]) where ins are masks; full = all-ones."""
    out = 0
    for pat in itertools.product((0, 1), repeat=r):
        if fn(pat):
            t = full
            for j in range(r):
                t &= ins[j] if pat[j] else (full ^ ins[j])
            out |= t
    return out


def table_fn(h, m):
    def f(bits):
        y = 0
        for bt in bits:
            y = 2 * y + bt
        return h[y]
    return f


def compose_def(hs, m, xs, full):
    """(h_1 <> (h_2 <> ... <> h_k)) on the masks xs (length m^k), consecutive blocks."""
    k = len(hs)
    if k == 1:
        return apply_fn(table_fn(hs[0], m), m, xs, full)
    blk = m ** (k - 1)
    inner = [compose_def(hs[1:], m, xs[j * blk:(j + 1) * blk], full) for j in range(m)]
    return apply_fn(table_fn(hs[0], m), m, inner, full)


def build_U(hs, m, shared_consts=True):
    """DAG: list of nodes ('c', bit) | ('x', pos) | ('g', [input ids]); returns nodes, out."""
    k = len(hs)
    b = ceil_log2(k)
    nodes = []
    const_id = {}
    if shared_consts:
        for bit in (0, 1):
            nodes.append(('c', bit))
            const_id[bit] = len(nodes) - 1
    memo = {}

    def node(v):  # v a word (tuple) of length <= k
        if v in memo:
            return memo[v]
        if len(v) == k:
            pos = sum((v[i] - 1) * m ** (k - 1 - i) for i in range(k))
            nodes.append(('x', pos))
        else:
            lev = len(v) + 1           # level, 1 = root
            code = lev - 1             # <beta_lev> = lev - 1
            sel_bits = [(code >> (b - 1 - j)) & 1 for j in range(b)]
            ins = []
            for bit in sel_bits:
                if shared_consts:
                    ins.append(const_id[bit])
                else:
                    nodes.append(('c', bit))
                    ins.append(len(nodes) - 1)
            ins += [node(v + (j,)) for j in range(1, m + 1)]
            nodes.append(('g', ins))
        memo[v] = len(nodes) - 1
        return memo[v]

    out = node(())
    return nodes, out, b


def eval_dag(nodes, out, sig, r, xs, full):
    val = [None] * len(nodes)
    for i, nd in enumerate(nodes):
        if nd[0] == 'c':
            val[i] = full if nd[1] else 0
        elif nd[0] == 'x':
            val[i] = xs[nd[1]]
        else:
            val[i] = apply_fn(sig, r, [val[j] for j in nd[1]], full)
    return val[out]


def path_counts(nodes, out):
    """For the output: (#gates, max/min gates on paths from var leaves,
    max/min gates on paths from const leaves)."""
    INF = 10 ** 9
    mxv, mnv, mxc, mnc = [], [], [], []
    gates = 0
    for nd in nodes:
        if nd[0] == 'x':
            mxv.append(0); mnv.append(0); mxc.append(-INF); mnc.append(INF)
        elif nd[0] == 'c':
            mxv.append(-INF); mnv.append(INF); mxc.append(0); mnc.append(0)
        else:
            gates += 1
            ins = nd[1]
            mxv.append(1 + max(mxv[j] for j in ins))
            mnv.append(1 + min(mnv[j] for j in ins))
            mxc.append(1 + max(mxc[j] for j in ins))
            mnc.append(1 + min(mnc[j] for j in ins))
    return gates, mxv[out], mnv[out], mxc[out], mnc[out]


def all_funcs(m):
    return list(itertools.product((0, 1), repeat=2 ** m))


def exhaustive_masks(n):
    """mask of variable p over all 2^n inputs (input v has x_p = bit p of v)."""
    full = (1 << (1 << n)) - 1
    xs = []
    for p in range(n):
        mk = 0
        for v in range(1 << n):
            if (v >> p) & 1:
                mk |= 1 << v
        xs.append(mk)
    return xs, full


def random_masks(n, width):
    full = (1 << width) - 1
    return [random.getrandbits(width) for _ in range(n)], full


def check_tuple(hs, m, xs, full, stats):
    k = len(hs)
    sig, b = sigma_fn(hs, m)
    assert b == ceil_log2(k) and (1 << b) >= k
    # sigma(beta_i, y) = h_i(y)
    for i in range(1, k + 1):
        beta = tuple(((i - 1) >> (b - 1 - j)) & 1 for j in range(b))
        for y in itertools.product((0, 1), repeat=m):
            yi = 0
            for bt in y:
                yi = 2 * yi + bt
            assert sig(beta + y) == hs[i - 1][yi]
    want = compose_def(hs, m, xs, full)
    for shared in (True, False):
        nodes, out, b2 = build_U(hs, m, shared)
        got = eval_dag(nodes, out, sig, b + m, xs, full)
        assert got == want, (hs, m, shared)
        g, mxv, mnv, mxc, mnc = path_counts(nodes, out)
        assert g == sum(m ** i for i in range(k)), (g, m, k)
        assert mxv == k and mnv == k, (mxv, mnv, k)
        if b > 0:
            assert mxc <= k and mnc >= 1
            stats.setdefault((m, k, shared), set()).add((mxc, mnc))
        else:
            assert mxc < 0  # no constant leaves at all when k = 1
    return b


def run_exhaustive(m, k, xs_full=None):
    n = m ** k
    xs, full = xs_full if xs_full else exhaustive_masks(n)
    stats = {}
    cnt = 0
    for hs in itertools.product(all_funcs(m), repeat=k):
        check_tuple(list(hs), m, xs, full, stats)
        cnt += 1
    return cnt, stats


print("own check of Lemma T0 and Lemma U; python", sys.version.split()[0])
TAIL_ONLY = len(sys.argv) > 1 and sys.argv[1] == 'tail'
if TAIL_ONLY:
    print("tail only: the random cases from m=5, k=2 on (the rest ran in the first run)")
# m = 1: all tuples up to k = 7
for k in (range(1, 8) if not TAIL_ONLY else []):
    cnt, st = run_exhaustive(1, k)
    print(f"m=1 k={k}: all {cnt} tuples, all 2 inputs: OK; const-path (max,min) {sorted(st.get((1,k,True),[]))}")
# m = 2: k = 1..3 exhaustive tuples and inputs
for k in ((1, 2, 3) if not TAIL_ONLY else ()):
    cnt, st = run_exhaustive(2, k)
    print(f"m=2 k={k}: all {cnt} tuples, all {2 ** (2 ** k)} inputs: OK; "
          f"const-path (max,min) shared {sorted(st.get((2,k,True),[]))} private {sorted(st.get((2,k,False),[]))}")
sys.stdout.flush()
# m = 3, k = 1, 2 exhaustive
for k in ((1, 2) if not TAIL_ONLY else ()):
    cnt, st = run_exhaustive(3, k)
    print(f"m=3 k={k}: all {cnt} tuples, all {2 ** (3 ** k)} inputs: OK")
    sys.stdout.flush()
# m = 2, k = 4: all 65536 tuples on all 2^16 inputs
if not TAIL_ONLY:
    t0 = time.time()
    xs16 = exhaustive_masks(16)
    cnt, st = run_exhaustive(2, 4, xs16)
    print(f"m=2 k=4: all {cnt} tuples, all 65536 inputs: OK ({time.time() - t0:.0f} s)")
sys.stdout.flush()
# random: m=3,k=3; m=2,k=5..9; m=4,k=2; m=5,k=2
for (m, k, ntup, width) in [(3, 3, 1500, 4096), (2, 5, 400, 4096), (2, 6, 200, 4096),
                            (2, 7, 100, 2048), (2, 8, 40, 1024), (2, 9, 20, 512),
                            (4, 2, 300, 4096), (3, 4, 60, 1024), (5, 2, 40, 2048)]:
    st = {}
    if TAIL_ONLY and (m, k) != (5, 2):
        continue
    for _ in range(ntup):
        # random functions drawn bit by bit (all_funcs(5) would list 2^32 tuples)
        hs = [tuple(random.getrandbits(1) for _ in range(2 ** m)) for _ in range(k)]
        xs, full = random_masks(m ** k, width)
        check_tuple(hs, m, xs, full, st)
    print(f"m={m} k={k}: {ntup} random tuples, {width} random inputs each: OK")
    sys.stdout.flush()
# k = 2 with h_1 != h_2 on 2 and 3 bits, a direct listing of a few cases
AND2, XOR2, OR2 = (0, 0, 0, 1), (0, 1, 1, 0), (0, 1, 1, 1)
for hs in ([AND2, XOR2], [XOR2, AND2], [OR2, AND2]):
    s, b = sigma_fn(hs, 2)
    tab = [s(bits) for bits in itertools.product((0, 1), repeat=3)]
    print(f"  sigma for {hs}: table over (s,y1,y2) = {tab}")
print(f"done in {time.time() - T:.1f} s")
