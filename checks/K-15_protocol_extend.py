#!/usr/bin/env python3
"""
K-15 part (i): the k-level protocol of seed N27 for T = threshold-2 on n = 2^b bits,
checked on actual inputs, and its covering part extended.

Independent of checks/K-15_k1_protocol_check.py: own colourings, own family, own runs.

E1  Exhaustive on inputs, (n,k) in (2,2),(2,3),(2,4),(4,2).
    For every x with T^k(x)=1: W(x) (two least heavy children at each node) fits x and
    all its nodes are heavy.  For every distinct W(x) and every y with T^k(y)=0 the
    protocol is run with Bob's message computed from y: at every node of the run the
    node is light for y, Bob has at most one heavy child, the leaf reached is a leaf of
    W (so x=1 there for every x with W(x)=W) and has y=0; bits <= k*b+6k+ceil(log b)+1.
    The transcripts are prefix-free and each determines its leaf.  From the transcripts a
    monotone formula is built (Alice node = OR, Bob node = AND, leaf = x_leaf) and
    compared with T^k on all 2^(n^k) inputs; its depth and leaf count are printed.
E2  Covering: every witness tree of height k has a good system (max path cost <= 5k)
    in the family of t = 2^(k+1) b systems.  Exhaustive over all witness trees by
    distinct capped cost vectors and bit masks (complete: see the note).
E3  Random actual inputs for larger (n,k): x with T^k(x)=1, y with T^k(y)=0.
Pure standard library.  Deterministic.  Per-run time limit: 840 s (SIGALRM).
"""
import itertools, random, signal, sys, time, math

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 840
def _alarm(*a): raise TimeoutError("time limit")
signal.signal(signal.SIGALRM, _alarm); signal.alarm(LIMIT)
T0 = time.time()
C = 5
def clog2(v): return (v - 1).bit_length()

class System:
    def __init__(self, n, seed, mode):
        self.n, self.seed, self.mode, self.cache = n, seed, mode, {}
    def mask(self, v, r):
        key = (v, r); m = self.cache.get(key)
        if m is None:
            rng = random.Random(f"{self.seed}|{v}|{r}")
            n = self.n
            if self.mode == "linear":
                S = rng.randrange(1, n)
                m = sum(((bin(S & i).count("1")) & 1) << i for i in range(n))
            else:
                m = sum(1 << i for i in rng.sample(range(n), n // 2))
            assert bin(m).count("1") == n // 2
            self.cache[key] = m
        return m
    def r(self, v, a, a2):
        r = 1
        while not (((self.mask(v, r) >> a) ^ (self.mask(v, r) >> a2)) & 1): r += 1
        return r

def family(n, k, mode):
    b = n.bit_length() - 1
    return [System(n, f"K15|{mode}|{n}|{k}|{s}", mode) for s in range(2 ** (k + 1) * b)]

def node_values(x, n, k):
    """values at all nodes; leaf (c1..ck) is variable sum c_i n^(k-i)."""
    val = {}
    def rec(v):
        if len(v) == k:
            j = 0
            for c in v: j = j * n + c
            val[v] = (x >> j) & 1; return val[v]
        s = sum(rec(v + (c,)) for c in range(n))
        val[v] = 1 if s >= 2 else 0; return val[v]
    rec(()); return val

def witness(val, n, k):
    npos = 2 ** k - 1; nodes = [()] * npos; pairs = [None] * npos
    for p in range(npos):
        v = nodes[p]; heavy = [c for c in range(n) if val[v + (c,)]]
        pairs[p] = (heavy[0], heavy[1])
        l = 2 * p + 1
        if l < npos: nodes[l] = v + (heavy[0],); nodes[l + 1] = v + (heavy[1],)
    leaves = set()
    for p in range(npos):
        if 2 * p + 1 >= npos:
            leaves.add(nodes[p] + (pairs[p][0],)); leaves.add(nodes[p] + (pairs[p][1],))
    return tuple(pairs), tuple(nodes), leaves

def maxpath(S, pairs, nodes):
    npos = len(pairs); cost = [S.r(nodes[p], *pairs[p]) for p in range(npos)]
    for p in range(npos - 1, -1, -1):
        l = 2 * p + 1
        if l < npos: cost[p] += max(cost[l], cost[l + 1])
    return cost[0]

def first_good(fam, pairs, nodes, k):
    for s, S in enumerate(fam):
        m = maxpath(S, pairs, nodes)
        if m <= C * k: return s, m
    return None, None

def run(fam, s, pairs, nodes, yval, n, k):
    b = n.bit_length() - 1; ib = k + 1 + clog2(b); S = fam[s]
    bits = format(s, f"0{ib}b"); spk = "A" * ib
    p = 0; v = ()
    for level in range(k):
        assert v == nodes[p]
        assert yval[v] == 0, "invariant: node light for y"
        a, a2 = pairs[p]; r = S.r(v, a, a2); m = S.mask(v, r)
        bits += "0" * (r - 1) + "1"; spk += "A" * r
        heavy = [c for c in range(n) if yval[v + (c,)]]
        assert len(heavy) <= 1, "light node with two heavy children"
        beta = 0 if not heavy else 1 - ((m >> heavy[0]) & 1)
        bits += str(beta); spk += "B"
        if (m >> a) & 1 == beta: child, br = a, 0
        else: child, br = a2, 1
        assert (m >> child) & 1 == beta
        cls = [i for i in range(n) if (m >> i) & 1 == beta]
        rank = cls.index(child)
        if b - 1 > 0: bits += format(rank, f"0{b - 1}b"); spk += "A" * (b - 1)
        v = v + (child,); p = 2 * p + 1 + br
    assert yval[v] == 0, "leaf has y=1"
    return bits, spk, v

def E1(n, k, mode):
    t0 = time.time(); b = n.bit_length() - 1; N = n ** k
    fam = family(n, k, mode); bound = k * b + 6 * k + clog2(b) + 1
    ftt = 0; Ws = {}; ys = []
    for x in range(2 ** N):
        val = node_values(x, n, k)
        if val[()]:
            ftt |= 1 << x
            pairs, nodes, leaves = witness(val, n, k)
            for v in nodes: assert val[v] == 1
            for l in leaves: assert val[l] == 1      # W(x) fits x
            Ws[pairs] = (nodes, leaves)
        else:
            ys.append(val)
    trans = {}; runs = 0; maxbits = 0; worstidx = 0
    for pairs, (nodes, leaves) in Ws.items():
        s, mp = first_good(fam, pairs, nodes, k)
        assert s is not None; worstidx = max(worstidx, s)
        for yval in ys:
            bits, spk, leaf = run(fam, s, pairs, nodes, yval, n, k)
            assert leaf in leaves
            assert len(bits) <= bound and len(bits) <= (k + 1 + clog2(b)) + mp + k * b
            j = 0
            for c in leaf: j = j * n + c
            old = trans.get(bits)
            assert old is None or old == (spk, j), "transcript with two outcomes"
            trans[bits] = (spk, j); runs += 1; maxbits = max(maxbits, len(bits))
    ts = sorted(trans)
    for u, w in zip(ts, ts[1:]): assert not w.startswith(u), "not prefix-free"
    # build the formula from the trie of transcripts
    spk_at = {}
    for bits, (spk, j) in trans.items():
        for i in range(len(bits)):
            o = spk_at.setdefault(bits[:i], spk[i]); assert o == spk[i]
    full = (1 << (2 ** N)) - 1
    vt = []
    for j in range(N):
        tt = 0
        for x in range(2 ** N):
            if (x >> j) & 1: tt |= 1 << x
        vt.append(tt)
    def build(pre):
        if pre in trans: return vt[trans[pre][1]], 0, 1
        kids = [build(pre + c) for c in "01" if (pre + c) in spk_at or (pre + c) in trans]
        if len(kids) == 1: return kids[0]
        (t1, d1, l1), (t2, d2, l2) = kids
        tt = (t1 | t2) if spk_at[pre] == "A" else (t1 & t2)
        return tt, 1 + max(d1, d2), l1 + l2
    tt, depth, nleaves = build("")
    assert tt == ftt, "formula from protocol differs from T^k"
    row = dict(n=n, k=k, mode=mode, inputs=2 ** N, ones=bin(ftt).count("1"), zeros=len(ys),
               distinct_W=len(Ws), runs=runs, max_bits=maxbits, bound=bound,
               largest_index_used=worstidx, formula_depth=depth, formula_leaves=nleaves,
               formula_equals_T_on_all_inputs=True, seconds=round(time.time() - t0, 1))
    print("  E1", row, flush=True); return row

def E2(n, k, mode):
    """Exhaustive covering check over all witness trees of height k."""
    t0 = time.time(); b = n.bit_length() - 1; fam = family(n, k, mode); t = len(fam)
    B = C * k; cap = B + 1; pairs = list(itertools.combinations(range(n), 2))
    memo = {}
    def vecs(v, h):
        key = (v, h)
        if key in memo: return memo[key]
        res = set()
        for (a, a2) in pairs:
            rv = [min(cap, S.r(v, a, a2)) for S in fam]
            if h == 1: res.add(tuple(rv)); continue
            U = vecs(v + (a,), h - 1); U2 = vecs(v + (a2,), h - 1)
            for u in U:
                for w in U2:
                    res.add(tuple(min(cap, rv[s] + (u[s] if u[s] > w[s] else w[s])) for s in range(t)))
        memo[key] = res; return res
    worst = 0; ntrees = (len(pairs)) ** (2 ** k - 1)
    for (a, a2) in pairs:
        Bs = [B - S.r((), a, a2) for S in fam]
        if k == 1:
            m = sum(1 << s for s in range(t) if Bs[s] >= 0); assert m
            worst = max(worst, (m & -m).bit_length() - 1); continue
        M1 = {sum(1 << s for s in range(t) if u[s] <= Bs[s]) for u in vecs((a,), k - 1)}
        M2 = {sum(1 << s for s in range(t) if u[s] <= Bs[s]) for u in vecs((a2,), k - 1)}
        for m1 in M1:
            for m2 in M2:
                m = m1 & m2
                assert m, ("uncovered witness tree", n, k, mode)
                worst = max(worst, (m & -m).bit_length() - 1)
    row = dict(n=n, k=k, mode=mode, systems=t, witness_trees=ntrees, all_covered=True,
               largest_first_good_index=worst, seconds=round(time.time() - t0, 1))
    print("  E2", row, flush=True); return row

def E3(n, k, mode, samples, seed):
    t0 = time.time(); b = n.bit_length() - 1; fam = family(n, k, mode); N = n ** k
    bound = k * b + 6 * k + clog2(b) + 1; rng = random.Random(seed)
    def draw(want):
        while True:
            q = rng.uniform(0.05, 0.6); x = 0
            for j in range(N):
                if rng.random() < q: x |= 1 << j
            val = node_values(x, n, k)
            if val[()] == want: return x, val
    maxbits = 0; nogood = 0
    for _ in range(samples):
        x, xv = draw(1); _, yv = draw(0)
        pairs, nodes, leaves = witness(xv, n, k)
        s, mp = first_good(fam, pairs, nodes, k)
        if s is None: nogood += 1; continue
        bits, spk, leaf = run(fam, s, pairs, nodes, yv, n, k)
        assert leaf in leaves and xv[leaf] == 1 and yv[leaf] == 0 and len(bits) <= bound
        maxbits = max(maxbits, len(bits))
    row = dict(n=n, k=k, mode=mode, samples=samples, W_without_good_system=nogood,
               max_bits=maxbits, bound=bound, seconds=round(time.time() - t0, 1))
    print("  E3", row, flush=True); return row

if __name__ == "__main__":
    print("E1. Exhaustive on inputs; formula built from the protocol and compared with T^k.")
    for (n, k) in [(2, 2), (2, 3), (2, 4), (4, 2)]:
        for mode in ("linear", "uniform"):
            E1(n, k, mode)
    print("E2. Covering: every witness tree has a good system in the family (exhaustive).")
    try:
        for (n, k) in [(4, 1), (8, 1), (4, 2), (8, 2), (16, 2), (4, 3), (32, 2), (8, 3), (64, 2), (4, 4)]:
            for mode in ("linear", "uniform"):
                if time.time() - T0 > LIMIT - 120: raise TimeoutError("budget")
                E2(n, k, mode)
    except TimeoutError as e:
        print("  E2 STOPPED:", e, "after", round(time.time() - T0), "s")
    signal.alarm(0); signal.alarm(max(60, LIMIT - int(time.time() - T0)))
    print("E3. Random actual inputs.")
    try:
        for (n, k, smp) in [(4, 3, 300), (8, 2, 300), (16, 2, 300), (8, 3, 100)]:
            for mode in ("linear", "uniform"):
                E3(n, k, mode, smp, f"E3|{n}|{k}|{mode}")
    except TimeoutError as e:
        print("  E3 STOPPED:", e)
    print("ALL ASSERTIONS PASSED IN THE PARTS THAT RAN.  seconds:", round(time.time() - T0, 1))
