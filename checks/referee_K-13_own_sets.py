#!/usr/bin/env python3
"""Referee's own check of Proposition 3.3, Theorem 3.4 (leaf bound) and Proposition 5.2 (ii).

Pure Python (no numpy on this machine). Independent of the manuscript's script: the sets
A_k, B_k are NOT built by gluing elements. Every point x of the full cube {0,1}^N, N = n^k,
is classified at once, by truth tables held as integers of 2^N bits (bit x of the integer is
the value at the point x; variable v is bit v of x; blocks are consecutive), straight from
the definition in section 3.2: A = "exactly one block of type B, all others of type A";
B = "exactly two blocks of type B, all others of type A". The value of T^{<>k} is computed
separately ("at least two blocks of value 1"). Then, over the whole cube and exactly:
  - A_k inside f^{-1}(0), B_k inside f^{-1}(1), both non-empty;
  - every degree (neighbours in B_k of each a in A_k, in A_k of each b in B_k), by
    bit-sliced counters: the check is that the degree is the same number at every point;
  - |E| from both sides, phi(A_k,B_k) = |E|^2/(|A||B|) as a Fraction, against (2(n-1))^k;
  - the sensitivities s_0, s_1 of f over the whole cube, against (n-1)^k and 2^k;
  - |A_k|, |B_k| against the recursion n|B||A|^{n-1}, C(n,2)|B|^2|A|^{n-2}.
Case count: the cube has 2^N points; largest case N = 27 (n=3, k=3): integers of 2^27 bits
(16 MB each), about 40 of them alive at once.
"""
import sys
from fractions import Fraction
from itertools import combinations
from math import comb


def var_masks(N):
    M = 1 << N
    masks = []
    for v in range(N):
        h = 1 << v
        r = ((1 << h) - 1) << h  # 2^v zeros then 2^v ones (low to high)
        length = 2 * h
        while length < M:
            r |= r << length
            length *= 2
        masks.append(r)
    return masks


def classify(masks, full, lo, n, k):
    """types and value of T^{<>k} on variables lo .. lo+n^k-1: (isA, isB, val)."""
    if k == 0:
        x = masks[lo]
        return full ^ x, x, x
    w = n ** (k - 1)
    parts = [classify(masks, full, lo + j * w, n, k - 1) for j in range(n)]
    tA = [p[0] for p in parts]
    tB = [p[1] for p in parts]
    vv = [p[2] for p in parts]
    # all-A except given positions
    isA = 0
    for j in range(n):
        t = tB[j]
        for l in range(n):
            if l != j:
                t &= tA[l]
        isA |= t
    isB = 0
    val = 0
    for j1, j2 in combinations(range(n), 2):
        t = tB[j1] & tB[j2]
        for l in range(n):
            if l not in (j1, j2):
                t &= tA[l]
        isB |= t
        val |= vv[j1] & vv[j2]
    return isA, isB, val


def flip(f, mv, h, full):
    """truth table of x -> f(x xor 2^v), mv = mask of variable v, h = 2^v."""
    return ((f & mv) >> h) | ((f & (full ^ mv)) << h)


def add_bit(counter, x):
    """bit-sliced counter += indicator x."""
    carry = x
    for t in range(len(counter)):
        if not carry:
            break
        c = counter[t]
        counter[t] = c ^ carry
        carry = c & carry
    if carry:
        counter.append(carry)


def value_sets(counter, support, full, maxv):
    """the set of counter values taken on `support`, with the number of points of each."""
    out = {}
    for d in range(maxv + 1):
        if d >> len(counter):
            break
        ind = support
        for t in range(len(counter)):
            ind &= counter[t] if (d >> t) & 1 else (full ^ counter[t])
        c = ind.bit_count()
        if c:
            out[d] = c
    return out


def run(n, k):
    N = n ** k
    full = (1 << (1 << N)) - 1
    masks = var_masks(N)
    isA, isB, val = classify(masks, full, 0, n, k)
    nA, nB = isA.bit_count(), isB.bit_count()
    ok_vals = (isA & val) == 0 and (isB & (full ^ val)) == 0
    cA, cB, cS = [], [], []
    for v in range(N):
        h = 1 << v
        add_bit(cA, isA & flip(isB, masks[v], h, full))
        add_bit(cB, isB & flip(isA, masks[v], h, full))
        add_bit(cS, val ^ flip(val, masks[v], h, full))
    dA = value_sets(cA, isA, full, N)
    dB = value_sets(cB, isB, full, N)
    E = sum(d * c for d, c in dA.items())
    E2 = sum(d * c for d, c in dB.items())
    s0 = max(value_sets(cS, full ^ val, full, N))
    s1 = max(value_sets(cS, val, full, N))
    return dict(nA=nA, nB=nB, ok_vals=ok_vals, dA=sorted(dA), dB=sorted(dB), E=E, E2=E2,
                phi=Fraction(E * E, nA * nB), s0=s0, s1=s1)


def closed_sizes(n, k):
    a, b = 1, 1
    for _ in range(k):
        a, b = n * b * a ** (n - 1), comb(n, 2) * b * b * a ** (n - 2)
    return a, b


def main(cases):
    allok = True
    print("n k N |A| |B| closed|A| closed|B| vals_ok degrees_A degrees_B |E| |E|(B side) phi (2(n-1))^k s0 (n-1)^k s1 2^k ok")
    for n, k in cases:
        r = run(n, k)
        ca, cb = closed_sizes(n, k)
        ok = (r["ok_vals"] and r["nA"] > 0 and r["nB"] > 0 and r["nA"] == ca and r["nB"] == cb
              and r["dA"] == [(n - 1) ** k] and r["dB"] == [2 ** k] and r["E"] == r["E2"]
              and r["phi"] == (2 * (n - 1)) ** k and r["s0"] == (n - 1) ** k and r["s1"] == 2 ** k)
        allok = allok and ok
        print(n, k, n ** k, r["nA"], r["nB"], ca, cb, r["ok_vals"], r["dA"], r["dB"], r["E"], r["E2"],
              r["phi"], (2 * (n - 1)) ** k, r["s0"], (n - 1) ** k, r["s1"], 2 ** k, ok, flush=True)
    print("ALL OK" if allok else "SOME CHECK FAILED")


if __name__ == "__main__":
    big = len(sys.argv) > 1 and sys.argv[1] == "big"
    cases = [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 0), (3, 1), (3, 2), (4, 1), (4, 2),
             (5, 1), (6, 1), (7, 1), (8, 1), (9, 1), (12, 1), (16, 1)]
    if big:
        cases = [(5, 2), (3, 3)]
    main(cases)
