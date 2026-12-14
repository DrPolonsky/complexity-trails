#!/usr/bin/env python3
"""Audit of K-15 part (i), E2 and E1, written independently of K-15_protocol_extend.py.

The FAMILY is the builder's (it is the object the claim is about): system s of mode M for
(n,k) draws colouring (v,r) from random.Random(f"K15|{M}|{n}|{k}|{s}|{v}|{r}"); linear:
S = randrange(1,n), colour(i) = parity(S & i); uniform: the class of colour 1 is
sample(range(n), n//2).  Everything else is own code.

COVER: enumerate every witness tree of height k directly (no vectors, no masks), compute the
largest path cost under each system in order, record the first good one (cost <= 5k).
Cases (4,1),(8,1),(4,2),(8,2),(4,3),(16,2).

PROTO: (n,k) = (4,2), both modes: for every x with f(x)=1 and every y with f(y)=0
(all 59411 x 6125 pairs would be 3.6e8 runs; Alice's moves depend on x only through W(x),
so one x per W(x) is used, and for each W all y), play N27: index, unary r, Bob's bit from y,
rank of Alice's child in its class.  Check: node light for y, leaf has x=1 for EVERY x with
that W (via leaves of W), y=0 at the leaf, bits <= kb+6k+ceil(log b)+1, prefix-free set of
transcripts, each transcript with one leaf.
"""
import itertools, random, time, sys

T0 = time.time()
def colour_class(n, k, mode, s, v, r, cache):
    key = (s, v, r)
    c = cache.get(key)
    if c is None:
        rng = random.Random(f"K15|{mode}|{n}|{k}|{s}|{v}|{r}")
        if mode == "linear":
            S = rng.randrange(1, n); c = frozenset(i for i in range(n) if bin(S & i).count("1") % 2 == 1)
        else:
            c = frozenset(rng.sample(range(n), n // 2))
        assert len(c) == n // 2
        cache[key] = c
    return c

def rr(n, k, mode, s, v, a, a2, cache):
    r = 1
    while (a in colour_class(n, k, mode, s, v, r, cache)) == (a2 in colour_class(n, k, mode, s, v, r, cache)): r += 1
    return r

def cover(n, k, mode):
    b = n.bit_length() - 1; t = 2 ** (k + 1) * b; pairs = list(itertools.combinations(range(n), 2))
    cache = {}; rmemo = {}
    def R(s, v, p):
        key = (s, v, p)
        if key not in rmemo: rmemo[key] = rr(n, k, mode, s, v, p[0], p[1], cache)
        return rmemo[key]
    # a witness tree as a dict node -> pair, built level by level
    def trees(v, h):
        if h == 0: yield {}; return
        for p in pairs:
            for L in trees(v + (p[0],), h - 1):
                for Rt in trees(v + (p[1],), h - 1):
                    d = {v: p}; d.update(L); d.update(Rt); yield d
    def cost(s, W, v):
        if v not in W: return 0
        p = W[v]
        return R(s, v, p) + max(cost(s, W, v + (p[0],)), cost(s, W, v + (p[1],)))
    worst = 0; cnt = 0
    for W in trees((), k):
        cnt += 1
        for s in range(t):
            if cost(s, W, ()) <= 5 * k: worst = max(worst, s); break
        else:
            print("  UNCOVERED", n, k, mode, W); return
    print(f"  COVER (n,k)=({n},{k}) {mode}: trees {cnt}, all covered, largest first-good index {worst}, {round(time.time() - T0)} s", flush=True)

def tree_vals(x, n, k):
    val = {}
    def rec(v):
        if len(v) == k:
            j = 0
            for c in v: j = j * n + c
            val[v] = x >> j & 1; return val[v]
        val[v] = int(sum(rec(v + (c,)) for c in range(n)) >= 2); return val[v]
    rec(()); return val

def proto(n, k, mode):
    b = n.bit_length() - 1; t = 2 ** (k + 1) * b; N = n ** k; cache = {}
    lb = (b - 1).bit_length(); ib = k + 1 + lb; bound = k * b + 6 * k + lb + 1
    Ws = {}; zeros = []
    for x in range(1 << N):
        val = tree_vals(x, n, k)
        if val[()]:
            W = {}
            for v in sorted((u for u in val if len(u) < k and val[u]), key=len):
                if v != () and (v[:-1] not in W or v[-1] not in W[v[:-1]]): continue
                hv = [c for c in range(n) if val[v + (c,)]]; W[v] = (hv[0], hv[1])
            leaves = {v + (c,) for v, p in W.items() if len(v) == k - 1 for c in p}
            assert all(val[l] for l in leaves)
            key = tuple(sorted(W.items()))
            Ws.setdefault(key, (W, leaves))
        else:
            zeros.append(val)
    def cost(s, W, v):
        if v not in W: return 0
        p = W[v]; return rr(n, k, mode, s, v, p[0], p[1], cache) + max(cost(s, W, v + (p[0],)), cost(s, W, v + (p[1],)))
    trans = {}; runs = 0; maxbits = 0
    for key, (W, leaves) in Ws.items():
        s = next(s for s in range(t) if cost(s, W, ()) <= 5 * k)
        for yv in zeros:
            v = (); msg = format(s, f"0{ib}b")
            for lev in range(k):
                assert yv[v] == 0
                a, a2 = W[v]; r = rr(n, k, mode, s, v, a, a2, cache); cl = colour_class(n, k, mode, s, v, r, cache)
                msg += "0" * (r - 1) + "1"
                hy = [c for c in range(n) if yv[v + (c,)]]
                beta = 0 if not hy else 1 - (hy[0] in cl)
                msg += str(beta)
                child = a if (a in cl) == bool(beta) else a2
                assert (child in cl) == bool(beta)
                members = sorted(c for c in range(n) if (c in cl) == bool(beta))
                if b > 1: msg += format(members.index(child), f"0{b - 1}b")
                v = v + (child,)
            assert v in leaves and yv[v] == 0 and len(msg) <= bound
            assert trans.get(msg, v) == v
            trans[msg] = v; runs += 1; maxbits = max(maxbits, len(msg))
    keys = sorted(trans)
    pf = all(not keys[i + 1].startswith(keys[i]) for i in range(len(keys) - 1))
    print(f"  PROTO (n,k)=({n},{k}) {mode}: distinct W {len(Ws)}, zeros {len(zeros)}, runs {runs}, max bits {maxbits}, "
          f"bound {bound}, prefix-free {pf}, {round(time.time() - T0)} s", flush=True)

if __name__ == "__main__":
    for (n, k) in ((4, 1), (8, 1), (4, 2), (8, 2), (4, 3), (16, 2)):
        for mode in ("linear", "uniform"):
            cover(n, k, mode)
    for mode in ("linear", "uniform"):
        proto(4, 2, mode)
    print("DONE", round(time.time() - T0, 1), "s")
