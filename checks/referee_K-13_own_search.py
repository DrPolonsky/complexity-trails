#!/usr/bin/env python3
"""Referee's exhaustive search: least leaves and least depth of a De Morgan formula
(fan-in 2, gates AND/OR, leaves literals x_j or not x_j, no constants) and of a monotone
formula, for T^{<>k} on N <= 4 variables: (n,k) = (2,1), (3,1), (4,1), (2,2).

Truth tables are integers of 2^N bits. Size: layer s = all functions of least size s,
built from pairs (layer i, layer s-i); a function of least size s has a least formula
G o H with L(G)+L(H) = s, and G, H may be taken least for their functions, so the layers
are complete. Depth: S_0 = literals, S_{d+1} = S_d plus all g o h with g, h in S_d; then
S_d is exactly the set of functions of depth <= d.
Case count, bounded before running: at most 2^16 = 65536 functions on 4 variables; the
number of pairs per layer is printed, and the search stops if a layer would need more than
2*10^8 pairs.
"""
import sys

PAIR_CAP = 2 * 10 ** 8


def literals(N, monotone):
    M = 1 << N
    full = (1 << M) - 1
    lits = []
    for v in range(N):
        t = 0
        for x in range(M):
            if (x >> v) & 1:
                t |= 1 << x
        lits.append(t)
        if not monotone:
            lits.append(full ^ t)
    return lits


def least_size(target, N, monotone, smax):
    layers = {1: set(literals(N, monotone))}
    seen = set(layers[1])
    if target in seen:
        return 1, [len(layers[1])]
    sizes = [len(layers[1])]
    for s in range(2, smax + 1):
        pairs = sum(len(layers[i]) * len(layers[s - i]) for i in range(1, s // 2 + 1))
        if pairs > PAIR_CAP:
            return None, sizes
        new = set()
        for i in range(1, s // 2 + 1):
            Li, Lj = layers[i], list(layers[s - i])
            for g in Li:
                for h in Lj:
                    a = g & h
                    o = g | h
                    if a not in seen:
                        new.add(a)
                    if o not in seen:
                        new.add(o)
        layers[s] = new
        seen |= new
        sizes.append(len(new))
        if target in new:
            return s, sizes
    return None, sizes


def least_depth(target, N, monotone, dmax):
    S = set(literals(N, monotone))
    if target in S:
        return 0, [len(S)]
    sizes = [len(S)]
    for d in range(1, dmax + 1):
        L = list(S)
        if len(L) ** 2 > PAIR_CAP:
            return None, sizes
        new = set(S)
        for i, g in enumerate(L):
            for h in L[i:]:
                new.add(g & h)
                new.add(g | h)
        S = new
        sizes.append(len(S))
        if target in S:
            return d, sizes
    return None, sizes


def T_table(n, k):
    N = n ** k
    t = 0
    for x in range(1 << N):
        vals = [(x >> i) & 1 for i in range(N)]
        for _ in range(k):
            vals = [1 if sum(vals[i:i + n]) >= 2 else 0 for i in range(0, len(vals), n)]
        if vals[0]:
            t |= 1 << x
    return N, t


if __name__ == "__main__":
    print("n k N | L L_m D D_m (exhaustive) | layer sizes")
    for n, k in [(2, 1), (3, 1), (2, 2), (4, 1)]:
        N, t = T_table(n, k)
        L, sz = least_size(t, N, False, 12)
        Lm, szm = least_size(t, N, True, 12)
        D, dz = least_depth(t, N, False, 4)
        Dm, dzm = least_depth(t, N, True, 4)
        print(n, k, N, "|", L, Lm, D, Dm, "|", sz, szm, dz, dzm, flush=True)
