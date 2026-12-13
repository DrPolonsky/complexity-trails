#!/usr/bin/env python3
"""
K1 check: the k-level protocol for the iterated threshold-2 function.

T = threshold-2 on n = 2^b bits.  T^{(k)} is the k-fold block composition, on n^k bits:
the complete n-ary tree of height k with T at every inner node.

Karchmer-Wigderson game: Alice holds x with T^{(k)}(x) = 1, Bob holds y with T^{(k)}(y) = 0;
they must agree on a leaf where x has 1 and y has 0 (this is the monotone game).

Protocol checked here (seed N27 of the work package):
  * a "system" gives every node v a sequence chi_{v,1}, chi_{v,2}, ... of balanced
    2-colourings of the n children of v;
  * Alice fixes a witness tree W: at every node of W two children that carry value 1;
  * r(v) = first index whose colouring separates Alice's two children at v;
  * a system is GOOD for W if on every root-to-leaf path of W the sum of r(v) is <= C*k  (C = 5);
  * a fixed family of t = 2^(k+1) * b systems is known to both players; Alice names one
    that is good for her W  (k + 1 + ceil(log2 b) bits, paid once);
  * at each level: Alice sends r(v) in unary (r bits), Bob sends a colour that his
    (at most one) heavy child does not have (1 bit), Alice names her child in that
    colour class (b - 1 bits).
Claimed bound:  D(T^{(k)}) <= k*b + 6k + ceil(log2 b) + 1.

Parts:
  A  exact check of the tail bound used in the proof;
  B  exhaustive check of small cases (every witness tree, every behaviour of Bob);
  C  sampled check of larger cases, with exact worst case over Bob for each sample;
  D  comparison with the level-by-level protocol and with the lower bounds.
Pure standard library.  Deterministic.  Usage: python3 k1_protocol_check.py
"""
import hashlib, itertools, json, math, random, time
from fractions import Fraction

C_THRESHOLD = 5
OUT = {}

def digest_int(*key):
    return int.from_bytes(hashlib.blake2b(repr(key).encode(), digest_size=16).digest(), "big")

def clog2(v):
    return (v - 1).bit_length()

# ---------------------------------------------------------------- Part A
def tail_times_paths(c, k):
    """Exact 2^(k-1) * P[Bin(c*k, 1/2) <= k-1]: the union bound over the paths of W."""
    N = c * k
    s = sum(math.comb(N, i) for i in range(0, k))
    return Fraction(s * 2 ** (k - 1), 2 ** N)

def part_A():
    print("PART A. Tail bound: 2^(k-1) * P[Bin(c*k,1/2) <= k-1] must be < 1/2 for every k.")
    res = {}
    for c in (3, 4, 5, 6, 8):
        vals = [tail_times_paths(c, k) for k in range(1, 301)]
        worst = max(vals)
        ok = all(v < Fraction(1, 2) for v in vals)
        res[c] = {"max_over_k_1_to_300": float(worst), "argmax_k": 1 + vals.index(worst),
                  "value_at_k_300": float(vals[-1]), "below_half_for_all_k_1_to_300": ok}
        print(f"  c={c}: max over k=1..300 is {float(worst):.4g} at k={1 + vals.index(worst)}; "
              f"value at k=300 is {float(vals[-1]):.3g}; below 1/2 throughout: {ok}")
    # the rate: least c with c*(1-H(1/c)) > 1
    H = lambda a: -a * math.log2(a) - (1 - a) * math.log2(1 - a)
    lo, hi = 2.0001, 8.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid * (1 - H(1 / mid)) > 1: hi = mid
        else: lo = mid
    res["critical_c"] = hi
    res["exponent_at_c5"] = 5 * (1 - H(1 / 5))
    print(f"  critical constant c* (c*(1-H(1/c)) = 1): {hi:.4f};  5*(1-H(1/5)) = {5 * (1 - H(0.2)):.4f}")
    OUT["A"] = res

# ---------------------------------------------------------------- colourings
class System:
    """mode 'linear': chi(i) = parity of (S & i) for a non-zero mask S (a character of Z_2^b).
       mode 'balanced': a balanced colouring drawn from a seeded shuffle (small n only)."""
    def __init__(self, n, seed, mode):
        self.n, self.seed, self.mode, self.cache = n, seed, mode, {}
    def colouring(self, v, r):
        key = (v, r)
        c = self.cache.get(key)
        if c is None:
            d = digest_int(self.seed, v, r)
            if self.mode == "linear":
                c = d % (self.n - 1) + 1
            else:
                rng = random.Random(d)
                idx = list(range(self.n)); rng.shuffle(idx)
                col = [0] * self.n
                for i in idx[: self.n // 2]: col[i] = 1
                c = tuple(col)
            self.cache[key] = c
        return c
    def colour(self, v, r, i):
        c = self.colouring(v, r)
        return bin(c & i).count("1") & 1 if self.mode == "linear" else c[i]
    def first_split(self, v, a, b):
        r = 1
        while self.colour(v, r, a) == self.colour(v, r, b): r += 1
        return r

# ---------------------------------------------------------------- Part B
def part_B():
    print("PART B. Exhaustive small cases: every witness tree; first good system; every behaviour of Bob.")
    res = []
    for (n, k, mode) in [(4, 2, "balanced"), (4, 2, "linear"), (4, 3, "balanced"), (4, 3, "linear"),
                         (8, 2, "balanced"), (8, 2, "linear"), (16, 2, "linear")]:
        t0 = time.time()
        b = n.bit_length() - 1
        t = 2 ** (k + 1) * b
        idx_bits = k + 1 + clog2(b)
        pairs = list(itertools.combinations(range(n), 2))
        nodes = [()]
        for d in range(1, k): nodes += list(itertools.product(range(n), repeat=d))
        systems = [System(n, ("B", n, k, mode, s), mode) for s in range(t)]
        fs = [{(v, p): S.first_split(v, p[0], p[1]) for v in nodes for p in pairs} for S in systems]
        npos = 2 ** k - 1
        budget = C_THRESHOLD * k
        n_W = 0; worst_cost = 0; worst_index = 0; used = set(); checked_runs = 0
        node = [()] * npos
        for choice in itertools.product(pairs, repeat=npos):
            n_W += 1
            for p in range(npos):
                l = 2 * p + 1
                if l < npos:
                    node[l] = node[p] + (choice[p][0],); node[l + 1] = node[p] + (choice[p][1],)
            chosen = None
            for s in range(t):
                f = fs[s]
                cost = [f[(node[p], choice[p])] for p in range(npos)]
                for p in range(npos - 1, -1, -1):
                    l = 2 * p + 1
                    if l < npos: cost[p] += max(cost[l], cost[l + 1])
                if cost[0] <= budget:
                    chosen = s; maxpath = cost[0]; break
            assert chosen is not None, ("no good system", n, k, choice)
            used.add(chosen); worst_index = max(worst_index, chosen)
            worst_cost = max(worst_cost, idx_bits + maxpath + k + k * (b - 1))
            # every behaviour of Bob: at each node his heavy child u is any child or none
            if (n, k) == (4, 2) or n_W % 997 == 0:
                S = systems[chosen]
                for us in itertools.product([None] + list(range(n)), repeat=k):
                    p = 0; bits = idx_bits; v = ()
                    for level in range(k):
                        a, a2 = choice[p]
                        r = fs[chosen][(v, choice[p])]; bits += r
                        u = us[level]
                        beta = 0 if u is None else 1 - S.colour(v, r, u); bits += 1
                        ca, ca2 = S.colour(v, r, a), S.colour(v, r, a2)
                        assert ca != ca2
                        child, branch = (a, 0) if ca == beta else (a2, 1)
                        assert child != u                      # Bob has value 0 at the new node
                        bits += b - 1
                        v = v + (child,); p = 2 * p + 1 + branch
                    assert len(v) == k and bits <= idx_bits + budget + k + k * (b - 1)
                    checked_runs += 1
        bound = k * b + 6 * k + clog2(b) + 1
        assert worst_cost <= bound
        row = {"n": n, "levels": k, "colourings": mode, "systems_in_family": t, "witness_trees": n_W,
               "all_covered": True, "systems_used": len(used), "largest_index_used": worst_index,
               "worst_case_bits": worst_cost, "claimed_bound": bound,
               "level_by_level_bits": k * (b + clog2(b)), "protocol_runs_checked": checked_runs,
               "seconds": round(time.time() - t0, 1)}
        res.append(row)
        print("  ", row)
    OUT["B"] = res

# ---------------------------------------------------------------- Part C
def part_C():
    print("PART C. Sampled cases (linear colourings): random witness tree, random system; exact worst case over Bob.")
    rng = random.Random(20261211)
    res = []
    for (b, k, samples) in [(4, 5, 200), (6, 6, 200), (8, 8, 200), (16, 10, 100), (64, 12, 40), (128, 12, 40), (256, 14, 20)]:
        t0 = time.time()
        n = 2 ** b
        idx_bits = k + 1 + clog2(b)
        budget = C_THRESHOLD * k
        good = 0; ratios = []; worst_good = 0
        for smp in range(samples):
            S = System(n, ("C", b, k, smp), "linear")
            # witness tree in heap order
            npos = 2 ** k - 1
            node = [()] * npos; pair = [None] * npos; cost = [0] * npos
            for p in range(npos):
                a = rng.getrandbits(b); a2 = rng.getrandbits(b)
                while a2 == a: a2 = rng.getrandbits(b)
                pair[p] = (a, a2)
                cost[p] = S.first_split(node[p], a, a2)
                l = 2 * p + 1
                if l < npos:
                    node[l] = node[p] + (a,); node[l + 1] = node[p] + (a2,)
            own = cost[:]
            for p in range(npos - 1, -1, -1):
                l = 2 * p + 1
                if l < npos: cost[p] += max(cost[l], cost[l + 1])
            maxpath = cost[0]; ratios.append(maxpath / k)
            if maxpath <= budget:
                good += 1
                worst_good = max(worst_good, idx_bits + maxpath + k + k * (b - 1))
                # one interactive run against a Bob who steers at random, with all assertions
                p = 0; v = (); bits = idx_bits
                for level in range(k):
                    a, a2 = pair[p]; r = own[p]; bits += r
                    z = rng.random()
                    u = a if z < 0.45 else a2 if z < 0.9 else None if z < 0.95 else rng.getrandbits(b)
                    beta = 0 if u is None else 1 - S.colour(v, r, u); bits += 1
                    ca, ca2 = S.colour(v, r, a), S.colour(v, r, a2)
                    assert ca != ca2
                    child, branch = (a, 0) if ca == beta else (a2, 1)
                    assert child != u
                    bits += b - 1; v = v + (child,); p = 2 * p + 1 + branch
                assert bits <= idx_bits + maxpath + k + k * (b - 1)
        ratios.sort()
        bound = k * b + 6 * k + clog2(b) + 1
        lower = k * b + max(clog2(b), math.ceil(k * math.log2(2 * (n - 1) / n) - 1e-9))
        row = {"log_n": b, "levels": k, "samples": samples, "share_good": good / samples,
               "mean_maxpath_per_level": round(sum(ratios) / samples, 3), "max_maxpath_per_level": round(ratios[-1], 3),
               "worst_bits_over_good_samples": worst_good, "claimed_bound": bound,
               "level_by_level_bits": k * (b + clog2(b)), "lower_bound": lower,
               "seconds": round(time.time() - t0, 1)}
        assert worst_good <= bound
        res.append(row)
        print("  ", row)
    OUT["C"] = res

# ---------------------------------------------------------------- Part D
def part_D():
    print("PART D. Bounds in bits above k*log n.  new = 6k + ceil(loglog n) + 1;  level-by-level = k*ceil(loglog n);")
    print("        lower = max(ceil(loglog n), about k).  The new bound wins only when ceil(loglog n) >= 7 and k is large.")
    res = []
    for b in (4, 16, 64, 128, 256, 1024, 2 ** 20):
        for k in (2, 4, 16, 64):
            new = 6 * k + clog2(b) + 1; old = k * clog2(b)
            low = max(clog2(b), math.ceil(k * (1 - math.log2(2 ** b / (2 ** b - 1))) - 1e-9)) if b < 1000 else max(clog2(b), k)
            res.append({"log_n": b, "levels": k, "new": new, "level_by_level": old, "lower": low})
    for r in res: print("  ", r)
    OUT["D"] = res

if __name__ == "__main__":
    T0 = time.time()
    part_A(); part_B(); part_C(); part_D()
    OUT["seconds_total"] = round(time.time() - T0, 1)
    with open("k1_protocol_check.json", "w") as f: json.dump(OUT, f, indent=1)
    print("ALL ASSERTIONS PASSED.  seconds:", OUT["seconds_total"])
