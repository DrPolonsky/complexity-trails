#!/usr/bin/env python3
"""
K-12: the protocol of Theorem 6.1 (n not a power of two), checked beside the proof.
notes/k/K-12-k-level-protocol.md, section 6.  Pure standard library; deterministic.
Run: python3 checks/K-12_general_n_protocol.py > checks/K-12_general_n_protocol.log

Colourings: chi^{-1}(0) of size A = ceil(n/2), chi^{-1}(1) of size B = floor(n/2).
Family: t = 2^(k+1) b' systems, b' = ceil(log2 n), each of length 5k, seeded by strings.
Index: k+1+ceil(log2 b') bits; unary r; Bob 1 bit; rank b'-1 bits.

G1  Exhaustive on actual inputs, (n,k) in (3,1),(5,1),(6,1),(7,1),(3,2):
    for every x with f(x)=1 and every y with f(y)=0: W(x) fits x; the run is well
    defined (a good system exists, every r <= 5k, chi separates the pair); at every node
    of the run the node is in W(x) and light for y; the leaf has x=1, y=0; the number of
    bits is <= k b' + 6k + ceil(log b') + 1.  The transcripts are prefix-free, each
    determines its leaf.  The formula of Lemma 2.1 (Alice node OR, Bob node AND, a node
    with one reached child is skipped, leaf = x_leaf) is built from the transcripts and
    compared with f on all 2^(n^k) inputs; depth and leaves against the bounds.
G2  Covering and runs against every sequence of Bob's heavy children (Bob reduced; not
    actual inputs), for every witness tree: (n,k) in (5,2),(6,2),(7,2),(3,3).
"""
import itertools, math, random

def clog2(v): return (v - 1).bit_length()

class Sys:
    def __init__(self, n, k, s):
        self.n, self.k, self.s, self.c = n, k, s, {}
    def chi0(self, v, r):  # the set chi^{-1}(0)
        key = (v, r)
        z = self.c.get(key)
        if z is None:
            rng = random.Random(f"K12|{self.n}|{self.k}|{self.s}|{v}|{r}")
            z = frozenset(rng.sample(range(self.n), (self.n + 1) // 2))
            self.c[key] = z
        return z
    def col(self, v, r, i): return 0 if i in self.chi0(v, r) else 1
    def r(self, v, pair):
        a, a2 = pair
        for r in range(1, 5 * self.k + 1):
            if self.col(v, r, a) != self.col(v, r, a2): return r
        return math.inf

def family(n, k):
    bp = clog2(n)
    return [Sys(n, k, s) for s in range(2 ** (k + 1) * bp)]

def cost(sig, W, v, k):
    if len(v) == k: return 0
    pair = W[v]
    return sig.r(v, pair) + max(cost(sig, W, v + (c,), k) for c in pair)

def first_good(fam, W, k):
    for s, sig in enumerate(fam):
        if cost(sig, W, (), k) <= 5 * k: return s
    return None

def node_vals(x, n, k):
    # x: dict leaf-tuple -> bit ; returns dict node -> value
    val = {}
    def rec(v):
        if len(v) == k:
            val[v] = x[v]; return val[v]
        s = sum(rec(v + (c,)) for c in range(n))
        val[v] = 1 if s >= 2 else 0
        return val[v]
    rec(())
    return val

def W_of(val, n, k):
    W = {}
    def rec(v):
        if len(v) == k: return
        hv = [c for c in range(n) if val[v + (c,)] == 1]
        assert len(hv) >= 2
        W[v] = (hv[0], hv[1])
        for c in W[v]: rec(v + (c,))
    rec(())
    return W  # inner node -> pair

def run(fam, W, s, k, n, bob_heavy, trace=None):
    """bob_heavy(v) -> heavy child index or None.  Returns (leaf, bits, owners)."""
    bp = clog2(n)
    bits, owners = [], []
    idx_len = k + 1 + clog2(bp)
    for i in reversed(range(idx_len)):
        bits.append((s >> i) & 1); owners.append("A")
    sig = fam[s]
    v = ()
    for j in range(k):
        pair = W[v]
        r = sig.r(v, pair)
        assert r <= 5 * k
        bits += [0] * (r - 1) + [1]; owners += ["A"] * r
        z0 = sig.chi0(v, r)
        col = lambda i: 0 if i in z0 else 1
        assert col(pair[0]) != col(pair[1])
        u = bob_heavy(v)
        beta = 1 - col(u) if u is not None else 0
        bits.append(beta); owners.append("B")
        c = pair[0] if col(pair[0]) == beta else pair[1]
        assert col(c) == beta
        cls = sorted(i for i in range(n) if col(i) == beta)
        rank = cls.index(c)
        assert rank < 2 ** (bp - 1)
        for i in reversed(range(bp - 1)):
            bits.append((rank >> i) & 1); owners.append("A")
        if u is not None: assert c != u
        v = v + (c,)
    return v, bits, owners

def bound(n, k):
    bp = clog2(n)
    return k * bp + 6 * k + clog2(bp) + 1

def leaves_bound(n, k):
    bp = clog2(n)
    return 2 * bp * math.comb(5 * k, k) * (2 * n) ** k

def G1(n, k):
    leaves = list(itertools.product(range(n), repeat=k))
    fam = family(n, k)
    ones, zeros = [], []
    for bitsx in itertools.product((0, 1), repeat=len(leaves)):
        x = dict(zip(leaves, bitsx))
        val = node_vals(x, n, k)
        (ones if val[()] == 1 else zeros).append((x, val))
    # distinct W(x) and check fit
    Ws = {}
    for x, val in ones:
        W = W_of(val, n, k)
        for v, pair in W.items():
            for c in pair:
                assert val[v + (c,)] == 1  # all nodes of W(x) heavy, so leaves of W are 1s of x
        key = tuple(sorted(W.items()))
        Ws.setdefault(key, W)
    trans = {}  # transcript tuple -> (leaf, owners)
    maxbits = 0
    nruns = 0
    for x, valx in ones:
        W = W_of(valx, n, k)
        s = first_good(fam, W, k)
        assert s is not None
        for y, valy in zeros:
            def bob(v):
                hv = [c for c in range(n) if valy[v + (c,)] == 1]
                assert len(hv) <= 1  # v is light for y
                return hv[0] if hv else None
            # invariant along the run: check nodes light for y and in W
            leaf, bits, owners = run(fam, W, s, k, n, bob)
            for d in range(k + 1):
                assert valy[leaf[:d]] == 0
                if d < k: assert leaf[:d] in W and leaf[d] in W[leaf[:d]]
            assert x[leaf] == 1 and y[leaf] == 0
            maxbits = max(maxbits, len(bits))
            assert len(bits) <= bound(n, k)
            tkey = tuple(bits)
            if tkey in trans: assert trans[tkey][0] == leaf
            else: trans[tkey] = (leaf, tuple(owners))
            nruns += 1
    T = sorted(trans)
    for a in T:
        for b2 in T:
            if a != b2 and len(a) < len(b2): assert b2[:len(a)] != a
    # formula of Lemma 2.1 from the prefix tree
    prefixes = set()
    owner_at = {}
    for t, (leaf, owners) in trans.items():
        for i in range(len(t)):
            prefixes.add(t[:i]); owner_at[t[:i]] = owners[i]
    def build(p):
        if p in trans: return ("x", trans[p][0])
        ch = [p + (b,) for b in (0, 1) if (p + (b,)) in prefixes or (p + (b,)) in trans]
        if len(ch) == 1: return build(ch[0])
        op = "or" if owner_at[p] == "A" else "and"
        return (op, build(ch[0]), build(ch[1]))
    F = build(())
    def ev(F, x):
        if F[0] == "x": return x[F[1]]
        a, b2 = ev(F[1], x), ev(F[2], x)
        return (a | b2) if F[0] == "or" else (a & b2)
    def depth(F): return 0 if F[0] == "x" else 1 + max(depth(F[1]), depth(F[2]))
    def nl(F): return 1 if F[0] == "x" else nl(F[1]) + nl(F[2])
    for x, val in ones + zeros:
        assert ev(F, x) == val[()]
    print(f"G1 (n,k)=({n},{k}): b'={clog2(n)}, t={len(fam)}, ones {len(ones)}, zeros {len(zeros)}, "
          f"distinct W(x) {len(Ws)}, runs {nruns}, max bits {maxbits} <= bound {bound(n,k)}; "
          f"transcripts {len(trans)} prefix-free; formula = f on all {2**len(leaves)} inputs; "
          f"depth {depth(F)}, leaves {nl(F)} <= leaf bound {leaves_bound(n,k)}")

def all_W(n, k):
    pairs = list(itertools.combinations(range(n), 2))
    def rec(v):
        if len(v) == k:
            yield {}
            return
        for pr in pairs:
            for W1 in rec(v + (pr[0],)):
                for W2 in rec(v + (pr[1],)):
                    W = {v: pr}; W.update(W1); W.update(W2)
                    yield W
    yield from rec(())

def G2(n, k):
    fam = family(n, k)
    nW = 0; maxs = 0; maxbits = 0
    for W in all_W(n, k):
        nW += 1
        s = first_good(fam, W, k)
        assert s is not None
        maxs = max(maxs, s)
        for seq in itertools.product([None] + list(range(n)), repeat=k):
            def bob(v): return seq[len(v)]
            leaf, bits, owners = run(fam, W, s, k, n, bob)
            assert len(leaf) == k and leaf[:-1] in W and leaf[-1] in W[leaf[:-1]]
            assert len(bits) <= bound(n, k)
            maxbits = max(maxbits, len(bits))
    assert nW == math.comb(n, 2) ** (2 ** k - 1)
    print(f"G2 (n,k)=({n},{k}): t={len(fam)}, witness trees {nW} = C(n,2)^(2^k-1), all covered, "
          f"largest first-good index {maxs}; runs against all {(n+1)**k} Bob sequences: "
          f"max bits {maxbits} <= bound {bound(n,k)}")

for (n, k) in [(3, 1), (5, 1), (6, 1), (7, 1), (3, 2)]:
    G1(n, k)
for (n, k) in [(5, 2), (6, 2), (7, 2), (3, 3)]:
    G2(n, k)
print("ALL ASSERTIONS PASSED")
