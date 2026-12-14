#!/usr/bin/env python3
"""
Audit of K-12 (auditor run 279): the k-level protocol of Theorem 27 / Theorem 6.1 played
on real inputs.  Written independently of checks/K-12_*.py and checks/K-15_*.py; it
imports neither.  Pure standard library; deterministic (seeded).

For each case (n,k,kind):
  * b' = ceil(log2 n), t = 2^(k+1) b', systems of length 5k.
  * Family found by search, ADVERSARIAL: the first systems of the family are deliberately
    bad (constant colourings, or colourings that never separate some pairs), so that the
    index s(x) is often > 0; the rest are random; resampled until every witness tree of
    height k has a good system (checked over ALL witness trees, enumerated).
  * The protocol is run as rules: a referee that knows only the public data (family,
    n, k) parses the transcript bit by bit and says who speaks next and when the run is
    over; Alice's bit is a function of x and the referee state only; Bob's of y and the
    referee state only.  Real inputs x (f(x)=1) and y (f(y)=0).
  * Checks at every run: invariant at every node (v_j in W(x), v_j light for y), the
    cases where Bob has no heavy child counted; leaf has x=1, y=0; bit count term by term
    (index k+1+ceil(log b'), then per round r_j + 1 + (b'-1)) and against the bound
    k b' + 6k + ceil(log b') + 1.
  * Lemma 5.2: for every x used, the largest sum of r_j over the y used equals the cost
    of sigma_s on W(x) (exact when all zeros of f are used); and the note's explicit y for
    every root-to-leaf path is built and checked (f(y)=0, the run follows the path).
  * Transcripts: prefix-free; the protocol tree of section 1.3 and the formula of
    Lemma 2.1 built from it (OR at Alice nodes, AND at Bob nodes, a node with one reached
    child replaced by that child), evaluated on ALL inputs where 2^(n^k) is small; depth
    and leaves against the bounds of Theorem 27 / Corollary 8.1 / Theorem 6.1.
"""
import itertools, math, random, sys
from fractions import Fraction as Fr

def clog(v):
    e = 0
    while (1 << e) < v:
        e += 1
    return e

# ---------------------------------------------------------------- the function
def levels_of(x, n, k):
    """x: tuple of n^k bits (leaves in lexicographic order). Returns list of levels."""
    lv = [None] * (k + 1)
    lv[k] = list(x)
    for d in range(k - 1, -1, -1):
        below = lv[d + 1]
        lv[d] = [1 if sum(below[i * n:(i + 1) * n]) >= 2 else 0 for i in range(n ** d)]
    return lv

def W_of(lv, n, k):
    W = {}
    def rec(d, i):
        if d == k:
            return
        heavy = [c for c in range(n) if lv[d + 1][i * n + c] == 1]
        assert len(heavy) >= 2
        W[(d, i)] = (heavy[0], heavy[1])
        for c in W[(d, i)]:
            rec(d + 1, i * n + c)
    rec(0, 0)
    return W

def all_W(n, k):
    pairs = list(itertools.combinations(range(n), 2))
    def rec(d, i):
        if d == k:
            yield {}
            return
        for (c, c2) in pairs:
            for A in rec(d + 1, i * n + c):
                for B in rec(d + 1, i * n + c2):
                    D = {(d, i): (c, c2)}
                    D.update(A); D.update(B)
                    yield D
    yield from rec(0, 0)

def x_of_W(W, n, k):
    x = [0] * (n ** k)
    def rec(d, i):
        if d == k:
            x[i] = 1; return
        for c in W[(d, i)]:
            rec(d + 1, i * n + c)
    rec(0, 0)
    return tuple(x)

# ---------------------------------------------------------------- colourings
def uniform_colouring(n, rng):
    A = (n + 1) // 2
    zeros = set(rng.sample(range(n), A))
    return tuple(0 if i in zeros else 1 for i in range(n))

def linear_colouring(n, rng):
    bp = clog(n)
    S = rng.randrange(1, 2 ** bp)
    return tuple(bin(S & i).count("1") % 2 for i in range(n))

def make_system(n, k, rng, kind, bad=None):
    sys_ = {}
    for d in range(k):
        for i in range(n ** d):
            for r in range(1, 5 * k + 1):
                if bad == "const":
                    # the same colouring everywhere: never separates pairs inside a class
                    col = tuple(0 if c < (n + 1) // 2 else 1 for c in range(n))
                elif bad == "parity":
                    col = tuple(c % 2 for c in range(n))
                    if kind == "uniform" and n % 2 == 1:
                        col = tuple(0 if c % 2 == 0 else 1 for c in range(n))
                else:
                    col = uniform_colouring(n, rng) if kind == "uniform" else linear_colouring(n, rng)
                sys_[(d, i, r)] = col
    return sys_

def r_of(sig, d, i, pair, k):
    c, c2 = pair
    for r in range(1, 5 * k + 1):
        col = sig[(d, i, r)]
        if col[c] != col[c2]:
            return r
    return math.inf

def cost_of(sig, W, n, k, d=0, i=0):
    if d == k:
        return 0
    pair = W[(d, i)]
    return r_of(sig, d, i, pair, k) + max(cost_of(sig, W, n, k, d + 1, i * n + c) for c in pair)

def first_good(fam, W, n, k):
    for s, sig in enumerate(fam):
        if cost_of(sig, W, n, k) <= 5 * k:
            return s
    return None

def find_family(n, k, kind, seed, nbad):
    bp = clog(n)
    t = 2 ** (k + 1) * bp
    rng = random.Random(seed)
    Ws = list(all_W(n, k))
    assert len(Ws) == math.comb(n, 2) ** (2 ** k - 1)
    for attempt in range(50):
        fam = []
        for s in range(t):
            if s < nbad:
                fam.append(make_system(n, k, rng, kind, bad=("const" if s % 2 == 0 else "parity")))
            else:
                fam.append(make_system(n, k, rng, kind))
        firsts = [first_good(fam, W, n, k) for W in Ws]
        if all(f is not None for f in firsts):
            return fam, Ws, firsts, attempt
    raise RuntimeError("no covering family found")

# ---------------------------------------------------------------- the rules
class Referee:
    """Public state, a function of the transcript only."""
    def __init__(self, fam, n, k):
        self.fam, self.n, self.k = fam, n, k
        self.bp = clog(n)
        self.idx_len = k + 1 + clog(self.bp)
        self.bits = []
        self.phase = "index"; self.cnt = 0; self.s = 0
        self.j = 0; self.d_i = (0, 0); self.r = 0; self.beta = None; self.rank = 0
        self.path = [(0, 0)]
        self.round_bits = []
    def speaker(self):
        if self.phase == "over": return None
        if self.phase in ("index", "unary", "rank"): return "A"
        return "B"
    def colouring(self):
        d, i = self.d_i
        return self.fam[self.s][(d, i, self.r)]
    def push(self, bit):
        assert bit in (0, 1)
        self.bits.append(bit)
        if self.phase == "index":
            self.s = 2 * self.s + bit; self.cnt += 1
            if self.cnt == self.idx_len:
                assert self.s < len(self.fam)
                self.phase = "unary"; self.r = 0
                if self.k == 0: self.phase = "over"
            return
        if self.phase == "unary":
            self.r += 1
            if bit == 1:
                self.phase = "bob"
            return
        if self.phase == "bob":
            self.beta = bit; self.phase = "rank"; self.cnt = 0; self.rank = 0
            if self.bp - 1 == 0:
                self._finish_round()
            return
        if self.phase == "rank":
            self.rank = 2 * self.rank + bit; self.cnt += 1
            if self.cnt == self.bp - 1:
                self._finish_round()
            return
        raise AssertionError("bit after the end")
    def _finish_round(self):
        col = self.colouring()
        cls = [c for c in range(self.n) if col[c] == self.beta]
        assert self.rank < len(cls), "rank out of range"
        c = cls[self.rank]
        d, i = self.d_i
        self.round_bits.append((self.r, self.beta, self.rank))
        self.d_i = (d + 1, i * self.n + c)
        self.path.append(self.d_i)
        self.j += 1
        if self.j == self.k:
            self.phase = "over"
        else:
            self.phase = "unary"; self.r = 0

def alice_bit(ref, Wx, sx):
    if ref.phase == "index":
        return (sx >> (ref.idx_len - 1 - ref.cnt)) & 1
    d, i = ref.d_i
    pair = Wx[(d, i)]
    if ref.phase == "unary":
        rr = r_of(ref.fam[ref.s], d, i, pair, ref.k)
        assert rr <= 5 * ref.k
        return 1 if ref.r + 1 == rr else 0
    if ref.phase == "rank":
        col = ref.colouring()
        assert col[pair[0]] != col[pair[1]]
        c = pair[0] if col[pair[0]] == ref.beta else pair[1]
        cls = [e for e in range(ref.n) if col[e] == ref.beta]
        rk = cls.index(c)
        assert rk < 2 ** (ref.bp - 1)
        return (rk >> (ref.bp - 2 - ref.cnt)) & 1
    raise AssertionError

def bob_bit(ref, lvy):
    d, i = ref.d_i
    heavy = [c for c in range(ref.n) if lvy[d + 1][i * ref.n + c] == 1]
    assert len(heavy) <= 1
    col = ref.colouring()
    return (1 - col[heavy[0]]) if heavy else 0

def play(fam, n, k, x, lvx, Wx, sx, y, lvy, stats):
    ref = Referee(fam, n, k)
    while True:
        who = ref.speaker()
        if who is None:
            break
        # invariant at the current node, checked whenever a round starts
        if ref.phase == "unary" and ref.r == 0:
            d, i = ref.d_i
            assert (d, i) in Wx or d == k
            assert lvy[d][i] == 0
            heavy = [c for c in range(n) if lvy[d + 1][i * n + c] == 1]
            if not heavy: stats["no_heavy_child_nodes"] += 1
        b = alice_bit(ref, Wx, sx) if who == "A" else bob_bit(ref, lvy)
        ref.push(b)
        assert len(ref.bits) <= 10 ** 4
    # leaf
    d, i = ref.d_i
    assert d == k
    for (dd, ii) in ref.path:
        assert lvy[dd][ii] == 0
        if dd < k: assert (dd, ii) in Wx
    assert x[i] == 1 and y[i] == 0
    # bit count term by term
    bp = clog(n)
    assert ref.s == sx
    expected = (k + 1 + clog(bp)) + sum(r + 1 + (bp - 1) for (r, _, _) in ref.round_bits)
    assert expected == len(ref.bits)
    bound = k * bp + 6 * k + clog(bp) + 1
    assert len(ref.bits) <= bound
    sum_r = sum(r for (r, _, _) in ref.round_bits)
    assert sum_r <= 5 * k
    return tuple(ref.bits), i, sum_r, [p for p in ref.path]

def f_value(x, n, k):
    return levels_of(x, n, k)[0][0]

# ---------------------------------------------------------------- Lemma 5.2 construction
def y_for_path(W, path_children, n, k):
    """path_children: list c_0..c_{k-1}. y_l = 1 iff l lies at/below some v_j c'_j."""
    y = [0] * (n ** k)
    i = 0
    for d in range(k):
        pair = W[(d, i)]
        c = path_children[d]
        c2 = pair[0] if pair[1] == c else pair[1]
        # the subtree of (d+1, i*n+c2): leaves with indices in a block
        node = i * n + c2
        span = n ** (k - d - 1)
        for l in range(node * span, (node + 1) * span):
            y[l] = 1
        i = i * n + c
    return tuple(y)

def paths_of(W, n, k):
    out = []
    def rec(d, i, acc):
        if d == k:
            out.append(list(acc)); return
        for c in W[(d, i)]:
            rec(d + 1, i * n + c, acc + [c])
    rec(0, 0, [])
    return out

# ---------------------------------------------------------------- formula of Lemma 2.1
def formula_check(trans, n, k, inputs_all):
    """trans: dict transcript -> (leaf, owners string).  Builds the prefix tree and the
    formula; returns (depth, leaves, ok) where ok compares with f on inputs_all."""
    owner = {}
    for t, (leaf, own) in trans.items():
        for p in range(len(t)):
            owner[t[:p]] = own[p]
    nodes = set(owner)
    one_child = 0
    def build(p):
        nonlocal one_child
        if p in trans:
            return ("v", trans[p][0])
        ch = [p + (b,) for b in (0, 1) if (p + (b,)) in nodes or (p + (b,)) in trans]
        assert ch
        if len(ch) == 1:
            one_child += 1
            return build(ch[0])
        return ("or" if owner[p] == "A" else "and", build(ch[0]), build(ch[1]))
    F = build(())
    def depth(G): return 0 if G[0] == "v" else 1 + max(depth(G[1]), depth(G[2]))
    def leaves(G): return 1 if G[0] == "v" else leaves(G[1]) + leaves(G[2])
    ok = None
    if inputs_all is not None:
        N = len(inputs_all)
        # bit-parallel: variable l -> integer mask over all inputs
        masks = [0] * (n ** k)
        for idx, x in enumerate(inputs_all):
            for l in range(n ** k):
                if x[l]: masks[l] |= (1 << idx)
        def ev(G):
            if G[0] == "v": return masks[G[1]]
            a, b = ev(G[1]), ev(G[2])
            return (a | b) if G[0] == "or" else (a & b)
        target = 0
        for idx, x in enumerate(inputs_all):
            if f_value(x, n, k): target |= (1 << idx)
        ok = (ev(F) == target)
    return depth(F), leaves(F), ok, one_child

# ---------------------------------------------------------------- one case
def case(n, k, kind, nbad, mode, seed=1, n_random_x=50, n_random_y=3000):
    bp = clog(n); t = 2 ** (k + 1) * bp
    fam, Ws, firsts, attempt = find_family(n, k, kind, f"audit|{n}|{k}|{kind}|{seed}", nbad)
    stats = {"no_heavy_child_nodes": 0}
    N = n ** k
    rng = random.Random(f"inputs|{n}|{k}|{seed}")
    if mode == "all":
        inputs_all = list(itertools.product((0, 1), repeat=N))
        ones = [x for x in inputs_all if f_value(x, n, k) == 1]
        zeros = [x for x in inputs_all if f_value(x, n, k) == 0]
        xs = ones
        ys = zeros
        y_exhaustive = True
    elif mode == "allzeros":
        inputs_all = list(itertools.product((0, 1), repeat=N))
        zeros = [x for x in inputs_all if f_value(x, n, k) == 0]
        ones = [x for x in inputs_all if f_value(x, n, k) == 1]
        xs = [x_of_W(W, n, k) for W in Ws] + rng.sample(ones, min(n_random_x, len(ones)))
        ys = zeros
        y_exhaustive = True
    else:  # sampled: x = one per witness tree (or a sample of them) + random; y random zeros
        inputs_all = None
        WsS = Ws if len(Ws) <= 400 else rng.sample(Ws, 400)
        xs = [x_of_W(W, n, k) for W in WsS]
        cnt = 0
        while cnt < n_random_x:
            x = tuple(1 if rng.random() < 0.8 else 0 for _ in range(N))
            if f_value(x, n, k): xs.append(x); cnt += 1
        ys = []
        while len(ys) < n_random_y:
            pr = rng.choice([0.1, 0.3, 0.5])
            y = tuple(1 if rng.random() < pr else 0 for _ in range(N))
            if f_value(y, n, k) == 0: ys.append(y)
        y_exhaustive = False
    lvys = [levels_of(y, n, k) for y in ys]
    trans = {}
    runs = 0; maxbits = 0; s_hist = {}
    lemma52_equal = 0; lemma52_total = 0
    max_trans = 0
    for x in xs:
        lvx = levels_of(x, n, k)
        assert lvx[0][0] == 1
        Wx = W_of(lvx, n, k)
        # every node of W(x) heavy for x
        for (d, i), pr in Wx.items():
            assert lvx[d][i] == 1
            for c in pr: assert lvx[d + 1][i * n + c] == 1
        sx = first_good(fam, Wx, n, k)
        assert sx is not None
        s_hist[sx] = s_hist.get(sx, 0) + 1
        costW = cost_of(fam[sx], Wx, n, k)
        worst = 0
        for y, lvy in zip(ys, lvys):
            tr, leaf, sum_r, path = play(fam, n, k, x, lvx, Wx, sx, y, lvy, stats)
            runs += 1
            maxbits = max(maxbits, len(tr))
            worst = max(worst, sum_r)
            if tr in trans:
                assert trans[tr][0] == leaf
            else:
                # owners from a referee replay (public only)
                ref = Referee(fam, n, k); own = []
                for b in tr:
                    own.append(ref.speaker()); ref.push(b)
                assert ref.speaker() is None
                trans[tr] = (leaf, "".join(own))
        assert worst <= costW
        lemma52_total += 1
        if worst == costW: lemma52_equal += 1
        # Lemma 5.2 explicit construction, for every path of W(x)
        for pc in paths_of(Wx, n, k):
            y = y_for_path(Wx, pc, n, k)
            lvy = levels_of(y, n, k)
            assert lvy[0][0] == 0
            tr, leaf, sum_r, path = play(fam, n, k, x, lvx, Wx, sx, y, lvy, stats)
            # follows the path
            i = 0
            for d in range(k):
                i = i * n + pc[d]
            assert leaf == i
            worst = max(worst, sum_r)
        assert worst == costW, (worst, costW)
    # prefix-freeness
    T = sorted(trans)
    for a, b in zip(T, T[1:]):
        assert b[:len(a)] != a or a == b
    # stronger: no transcript is a prefix of another
    ts = set(trans)
    for a in trans:
        for p in range(len(a)):
            assert a[:p] not in ts
    depthF, leavesF, ok, one_child = formula_check(trans, n, k, inputs_all if mode in ("all", "allzeros") else None)
    bound_depth = k * bp + 6 * k + clog(bp) + 1
    bound_leaves = 2 * bp * math.comb(5 * k, k) * (2 * n) ** k
    assert maxbits <= bound_depth and depthF <= maxbits and leavesF <= len(trans) <= bound_leaves
    if ok is not None: assert ok
    print(f"({n},{k}) {kind:7s} mode={mode:8s} t={t} bad-first={nbad} attempts={attempt+1} "
          f"x-used={len(xs)} y-used={len(ys)} runs={runs} | index s(x) histogram={dict(sorted(s_hist.items()))} | "
          f"Bob-no-heavy-child node visits={stats['no_heavy_child_nodes']} | max bits={maxbits} <= {bound_depth} | "
          f"Lemma 5.2: max_y sum r = cost(sigma,W) for {lemma52_equal}/{lemma52_total} x over the y used"
          f"{' (all zeros)' if y_exhaustive else ' (sample)'}; =cost for all x once the path-y's are added | "
          f"transcripts={len(trans)} prefix-free | formula depth={depthF}, leaves={leavesF} <= transcripts; "
          f"one-child nodes skipped={one_child}; formula = f on all inputs: {ok}")
    sys.stdout.flush()

if __name__ == "__main__":
    # n = 2^b, uniform and linear
    case(2, 1, "uniform", 1, "all")
    case(2, 2, "uniform", 2, "all")
    case(2, 3, "uniform", 3, "all")
    case(4, 1, "uniform", 3, "all")
    case(4, 1, "linear", 3, "all")
    case(8, 1, "uniform", 4, "all")
    case(8, 1, "linear", 4, "all")
    case(4, 2, "uniform", 6, "allzeros", n_random_x=30)
    case(4, 2, "linear", 6, "allzeros", n_random_x=30)
    case(16, 1, "uniform", 6, "allzeros", n_random_x=200)
    case(8, 2, "uniform", 8, "sampled", n_random_x=40, n_random_y=600)
    case(4, 3, "uniform", 2, "sampled", n_random_x=40, n_random_y=600)
    # n not a power of two (Theorem 6.1)
    case(3, 1, "uniform", 2, "all")
    case(5, 1, "uniform", 3, "all")
    case(6, 1, "uniform", 3, "all")
    case(7, 1, "uniform", 3, "all")
    case(3, 2, "uniform", 4, "all")
    case(3, 2, "linear", 4, "all")
    case(5, 2, "uniform", 6, "sampled", n_random_x=40, n_random_y=1000)
    case(6, 2, "linear", 6, "sampled", n_random_x=40, n_random_y=1000)
    case(3, 3, "uniform", 6, "sampled", n_random_x=40, n_random_y=1000)
    print("ALL ASSERTIONS PASSED")
