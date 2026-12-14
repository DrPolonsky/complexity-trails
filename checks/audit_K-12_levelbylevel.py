#!/usr/bin/env python3
"""
Audit of K-12 (auditor run 279): the level-by-level protocol of note section 5.5 (claims
1 and 3 of N24), played on real inputs.  Independent code; standard library; deterministic.
Per round: Alice sends the least digit r in {1..b} where her pair differs, with ceil(log b)
bits; Bob sends beta = 1 - beta_r(u) for his heavy child u, or 0; Alice sends the rank of
the element of colour beta in its class with b-1 bits.  Checks: invariant, leaf (x=1, y=0),
exactly k(b + ceil(log b)) bits, number of transcripts <= (nb)^k, formula of Lemma 2.1 = f.
"""
import itertools, random

def clog(v):
    e = 0
    while (1 << e) < v: e += 1
    return e

def levels(x, n, k):
    lv = [None] * (k + 1); lv[k] = list(x)
    for d in range(k - 1, -1, -1):
        lv[d] = [1 if sum(lv[d + 1][i * n:(i + 1) * n]) >= 2 else 0 for i in range(n ** d)]
    return lv

def digit(i, r, b):  # r-th binary digit, r = 1..b (1 = most significant)
    return (i >> (b - r)) & 1

def run(n, k, lvx, lvy):
    b = clog(n); bits = []; owners = ""; i = 0
    for d in range(k):
        assert lvx[d][i] == 1 and lvy[d][i] == 0
        hx = [c for c in range(n) if lvx[d + 1][i * n + c] == 1]
        c, c2 = hx[0], hx[1]
        r = next(r for r in range(1, b + 1) if digit(c, r, b) != digit(c2, r, b))
        L = clog(b)
        for q in reversed(range(L)): bits.append(((r - 1) >> q) & 1); owners += "A"
        hy = [u for u in range(n) if lvy[d + 1][i * n + u] == 1]
        assert len(hy) <= 1
        beta = 1 - digit(hy[0], r, b) if hy else 0
        bits.append(beta); owners += "B"
        e = c if digit(c, r, b) == beta else c2
        cls = [z for z in range(n) if digit(z, r, b) == beta]
        rk = cls.index(e)
        for q in reversed(range(b - 1)): bits.append((rk >> q) & 1); owners += "A"
        if hy: assert e != hy[0]
        i = i * n + e
    assert lvx[k][i] == 1 and lvy[k][i] == 0
    assert len(bits) == k * (b + clog(b))
    return tuple(bits), i, owners

def check(n, k, mode):
    N = n ** k; b = clog(n)
    allx = list(itertools.product((0, 1), repeat=N)) if mode == "all" else None
    rng = random.Random(f"lbl|{n}|{k}")
    if mode == "all":
        # one x per witness tree W(x): Alice's messages depend on x only through W(x)
        reps = {}
        zeros = []
        for x in allx:
            lv = levels(x, n, k)
            if lv[0][0] == 0: zeros.append(x); continue
            key = []
            def rec(d, i):
                if d == k: return
                h = [c for c in range(n) if lv[d + 1][i * n + c] == 1][:2]
                key.append((d, i, tuple(h)))
                for c in h: rec(d + 1, i * n + c)
            rec(0, 0)
            reps.setdefault(tuple(key), x)
        ones = list(reps.values())
    else:
        ones, zeros = [], []
        while len(ones) < 300:
            x = tuple(1 if rng.random() < 0.8 else 0 for _ in range(N))
            if levels(x, n, k)[0][0] == 1: ones.append(x)
        while len(zeros) < 300:
            y = tuple(1 if rng.random() < rng.choice([0.1, 0.3, 0.5]) else 0 for _ in range(N))
            if levels(y, n, k)[0][0] == 0: zeros.append(y)
    lz = [levels(y, n, k) for y in zeros]
    trans = {}
    for x in ones:
        lvx = levels(x, n, k)
        for y, lvy in zip(zeros, lz):
            t, leaf, own = run(n, k, lvx, lvy)
            if t in trans: assert trans[t][0] == leaf
            else: trans[t] = (leaf, own)
    assert len(trans) <= (n * b) ** k
    ok = None
    if mode == "all":
        owner = {}
        for t, (leaf, own) in trans.items():
            for p in range(len(t)): owner[t[:p]] = own[p]
        def build(p):
            if p in trans: return ("v", trans[p][0])
            ch = [p + (q,) for q in (0, 1) if p + (q,) in owner or p + (q,) in trans]
            if len(ch) == 1: return build(ch[0])
            return ("or" if owner[p] == "A" else "and", build(ch[0]), build(ch[1]))
        F = build(())
        def ev(G, x):
            if G[0] == "v": return x[G[1]]
            a, c = ev(G[1], x), ev(G[2], x)
            return a | c if G[0] == "or" else a & c
        ok = all(ev(F, x) == levels(x, n, k)[0][0] for x in allx)
        assert ok
    print(f"5.5 ({n},{k}) mode={mode}: runs={len(ones)*len(zeros)}, every run exactly {k*(b+clog(b))} bits = k(b+ceil(log b)); "
          f"transcripts {len(trans)} <= (nb)^k = {(n*b)**k}; formula = f on all inputs: {ok}")

for (n, k, m) in [(2, 1, "all"), (2, 3, "all"), (4, 1, "all"), (4, 2, "all"), (8, 1, "all"), (16, 1, "all"), (8, 2, "sampled"), (4, 3, "sampled")]:
    check(n, k, m)
print("ALL ASSERTIONS PASSED")
