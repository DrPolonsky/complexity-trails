#!/usr/bin/env python3
"""T-09 sanity computation for Gurevich-Shelah, JSL 61 (1996), Theorem 3.1.

Run (from any directory):
    python3 -I checks/T-09_sanity.py > checks/T-09_sanity.log
Writes checks/T-09_examples.json (explicit odd l-meager hypergraphs with
certificates).  Verify that file with checks/T-09_verify_examples.py.

Parts.
  A. The explicit failure bound F(n) of the note (Section 5) and a threshold n_0
     beyond which F(n) < 1, for (l, eps) = (2, 1/8), (3, 1/10), (5, 1/14).
  B. Random hypergraphs at the proof's parameters p = n^(-2+eps), moderate n:
     how often H is l-meager, how often H is odd, how often the green
     sub-hypergraph is odd and l-meager, and two necessary conditions of
     Thm 2.3.1 (red < n/4; minimum degree >= 2, needed by condition 4 for
     singletons).
  C. Explicit odd l-meager hypergraphs by a random greedy process (not the
     paper's process), for l = 2, 3, 5.

Small cases decide nothing about the theorem.  Fixed seeds; deterministic.
"""
import json
import math
import os
import random
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 20261207


# ---------------------------------------------------------------- tools
def incidence(n, edges):
    inc = [[] for _ in range(n)]
    for i, e in enumerate(edges):
        for v in e:
            inc[v].append(i)
    return inc


def dense_unions(n, edges, l):
    """Unions of connected families F of j <= l distinct hyperedges with
    |union F| <= 2j.  By Lemma 6.1 of the note, H is l-meager iff this is empty,
    and the red blocks are its inclusion-minimal members."""
    inc = incidence(n, edges)
    found = set()
    seen = set()
    stack = []
    for i in range(len(edges)):
        f = frozenset([i])
        seen.add(f)
        stack.append((f, edges[i]))
    while stack:
        fam, U = stack.pop()
        j = len(fam)
        if len(U) <= 2 * j:
            found.add(U)
        if j == l:
            continue
        nb = set()
        for v in U:
            nb.update(inc[v])
        nb -= fam
        for e in nb:
            U2 = U | edges[e]
            if len(U2) > 2 * l:  # no extension to <= l edges can be dense
                continue
            f2 = fam | {e}
            if f2 in seen:
                continue
            seen.add(f2)
            stack.append((f2, U2))
    return found


def red_blocks(n, edges, l):
    D = sorted(dense_unions(n, edges, l), key=len)
    blocks = []
    for X in D:
        if not any(B < X for B in blocks):
            blocks.append(X)
    return blocks


def f2_rank_cert(n, edges):
    """Rank over F2 of the hyperedge vectors in F2^U.  If the rank is n, also
    return for each vertex v a bitmask over edge indices whose sum is {v}."""
    piv = {}
    for i, e in enumerate(edges):
        v = 0
        for x in e:
            v |= 1 << x
        t = 1 << i
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                pv, pt = piv[hb]
                v ^= pv
                t ^= pt
            else:
                piv[hb] = (v, t)
                break
    r = len(piv)
    if r < n:
        return r, None
    red = {}
    for hb in sorted(piv):
        v, t = piv[hb]
        low = v ^ (1 << hb)
        while low:
            b = low.bit_length() - 1
            low ^= 1 << b
            v ^= red[b][0]
            t ^= red[b][1]
        assert v == 1 << hb
        red[hb] = (v, t)
    return r, [red[x][1] for x in range(n)]


def sub_hypergraph(n, edges, keep):
    keep = sorted(keep)
    idx = {v: i for i, v in enumerate(keep)}
    E = [frozenset(idx[v] for v in e) for e in edges if all(v in idx for v in e)]
    return len(keep), E


# ------------------------------------------------- Part A: explicit bound
def consts(l):
    C1 = Fraction(0)
    for m in range(3, 4 * l + 5):
        k = m // 2 + 1
        C1 += Fraction(math.comb(math.comb(m, 3), k), math.factorial(m))
    C2 = Fraction(0)
    for m in range(4, 2 * l + 1):
        j = (m + 1) // 2
        C2 += Fraction(math.comb(math.comb(m, 3), j), math.factorial(m - 1))
    return C1, C2


def F_bound(n, l, eps):
    """F(n) of note Section 5 (valid for n >= 16, 4 | n).  n may be a float."""
    C1, C2 = consts(l)
    delta = 1 - (2 * l + 3) * eps
    t12 = float(C1 + 4 * C2) * n ** (-delta)
    a3 = n * math.log(2) - n ** (1 + eps) / 1536
    t3 = math.exp(a3) if a3 < 700 else math.inf
    x4 = 2 * n * math.exp(-(n ** eps) / 64)
    t4 = math.expm1(x4) if x4 < 700 else math.inf
    return t12, t3, t4, t12 + t3 + t4


def threshold(l, eps):
    """Least n (as a real) with n^eps >= max(1536, 64/eps) and F(n) < 1.
    F is nonincreasing beyond n^eps >= max(1536, 64/eps) (note Section 5)."""
    lo = max(1536.0, 64 / eps) ** (1 / eps)
    if F_bound(lo, l, eps)[3] < 1:
        return lo
    hi = lo
    while F_bound(hi, l, eps)[3] >= 1:
        hi *= 10
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if F_bound(mid, l, eps)[3] < 1:
            hi = mid
        else:
            lo = mid
    return hi


# ---------------------------------------------- Part B: proof's parameters
def sample(n, p, rng):
    m = rng.binomialvariate(math.comb(n, 3), p)
    E = set()
    while len(E) < m:
        E.add(frozenset(rng.sample(range(n), 3)))
    return sorted(E, key=lambda e: tuple(sorted(e)))


def part_b(rng):
    print("== Part B: random H at p = n^(-2+eps) ==")
    print("cols: l eps n trials | mean#edges mean#isolated | frac H l-meager | "
          "frac H odd | frac red<n/4 | frac mindeg>=2 | frac green odd | "
          "frac green l-meager | mean#green")
    for l, eps in [(2, Fraction(1, 8)), (3, Fraction(1, 10)), (5, Fraction(1, 14))]:
        for n, trials in [(16, 200), (40, 200), (100, 100), (200, 50),
                          (400, 30), (1000, 20), (2000, 10)]:
            if l == 5 and n > 1000:
                continue
            p = n ** (-2 + float(eps))
            s = dict(m=0, iso=0, meag=0, odd=0, c2=0, c4=0, godd=0, gmeag=0, gsize=0)
            for _ in range(trials):
                E = sample(n, p, rng)
                deg = [0] * n
                for e in E:
                    for v in e:
                        deg[v] += 1
                s["m"] += len(E)
                s["iso"] += sum(1 for d in deg if d == 0)
                blocks = red_blocks(n, E, l)
                s["meag"] += (len(blocks) == 0)
                s["odd"] += (f2_rank_cert(n, E)[0] == n)
                red = set().union(*blocks) if blocks else set()
                s["c2"] += (len(red) < n / 4)
                s["c4"] += (min(deg) >= 2)
                gn, gE = sub_hypergraph(n, E, set(range(n)) - red)
                s["gsize"] += gn
                if gn > 0:
                    s["godd"] += (f2_rank_cert(gn, gE)[0] == gn)
                    s["gmeag"] += (len(dense_unions(gn, gE, l)) == 0)
            t = trials
            print(f"l={l} eps={eps} n={n} trials={t} | {s['m']/t:.1f} {s['iso']/t:.1f} | "
                  f"{s['meag']/t:.3f} | {s['odd']/t:.3f} | {s['c2']/t:.3f} | "
                  f"{s['c4']/t:.3f} | {s['godd']/t:.3f} | {s['gmeag']/t:.3f} | "
                  f"{s['gsize']/t:.1f}")
            sys.stdout.flush()


# --------------------------------------------- Part C: explicit examples
def close_within(adj_edges, edges, a, targets, hops):
    """True if some vertex in `targets` is within `hops` hyperedge-steps of a."""
    frontier = {a}
    seen = {a}
    for _ in range(hops):
        nxt = set()
        for v in frontier:
            for e in adj_edges[v]:
                for w in edges[e]:
                    if w not in seen:
                        if w in targets:
                            return True
                        seen.add(w)
                        nxt.add(w)
        frontier = nxt
        if not frontier:
            break
    return False


def creates_short_cycle(adj, edges, t, l):
    """Adding t keeps the incidence graph of girth >= 2l+2 iff no two vertices
    of t are within l-1 hyperedge-steps (note Lemma 6.2)."""
    a, b, c = sorted(t)
    return (close_within(adj, edges, a, {b, c}, l - 1)
            or close_within(adj, edges, b, {c}, l - 1))


def greedy(n, l, rng, time_limit):
    """Random greedy: add random triples that keep H l-meager, stop when odd."""
    edges, adj, present = [], [[] for _ in range(n)], set()
    t0 = time.time()
    small = math.comb(n, 3) <= 200000
    pool = None
    if small:
        import itertools
        pool = [frozenset(t) for t in itertools.combinations(range(n), 3)]
        rng.shuffle(pool)
    tries = 0
    next_check = n
    while time.time() - t0 < time_limit:
        if small:
            if tries >= len(pool):
                break
            t = pool[tries]
        else:
            t = frozenset(rng.sample(range(n), 3))
        tries += 1
        if t in present or creates_short_cycle(adj, edges, t, l):
            continue
        i = len(edges)
        edges.append(t)
        present.add(t)
        for v in t:
            adj[v].append(i)
        if len(edges) >= next_check:
            r, cert = f2_rank_cert(n, edges)
            if r == n:
                return edges, cert
            next_check = len(edges) + max(1, (n - r) // 2)
    r, cert = f2_rank_cert(n, edges)
    return (edges, cert) if r == n else (None, None)


def part_c(rng):
    print("== Part C: explicit odd l-meager hypergraphs (random greedy) ==")
    out = []
    plan = [(2, list(range(7, 16)), 20, 5),
            (3, list(range(10, 41)), 20, 10),
            (5, [100, 200, 300, 400, 600, 800, 1000, 1500], 3, 120)]
    for l, ns, seeds, tl in plan:
        done = False
        for n in ns:
            for s in range(seeds):
                r2 = random.Random(SEED * 1000 + l * 100000 + n * 37 + s)
                E, cert = greedy(n, l, r2, tl)
                if E is None:
                    continue
                # in-script recheck by the family method (Lemma 6.1)
                assert len(dense_unions(n, E, l)) == 0
                for v in range(n):
                    acc = 0
                    for i in range(len(E)):
                        if cert[v] >> i & 1:
                            for x in E[i]:
                                acc ^= 1 << x
                    assert acc == 1 << v
                print(f"l={l}: found n={n} with {len(E)} hyperedges (seed index {s})")
                out.append({"l": l, "n": n,
                            "edges": [sorted(e) for e in E],
                            "certificate_hex": [format(c, "x") for c in cert]})
                done = True
                break
            if done:
                break
            print(f"l={l}: none found at n={n} within {seeds} seeds")
            sys.stdout.flush()
        if not done:
            print(f"l={l}: no example found in the planned range")
    with open(os.path.join(HERE, "T-09_examples.json"), "w") as f:
        json.dump({"note": "odd l-meager 3-uniform hypergraphs; vertices 0..n-1; "
                           "certificate_hex[v] is a bitmask over edge indices whose "
                           "mod-2 sum is the unit vector of v",
                   "examples": out}, f)
    print("wrote T-09_examples.json with", len(out), "examples")


def main():
    t0 = time.time()
    print("T-09 sanity computation; seed", SEED)
    print("== Part A: explicit failure bound F(n) and threshold n_0 ==")
    for l, eps in [(2, 1 / 8), (3, 1 / 10), (5, 1 / 14)]:
        C1, C2 = consts(l)
        n0 = threshold(l, eps)
        mono = max(1536.0, 64 / eps) ** (1 / eps)
        e1 = math.ceil(math.log10(n0))
        t = F_bound(10.0 ** e1, l, eps)
        print(f"l={l} eps={eps:.5f} delta={1-(2*l+3)*eps:.5f} C1={float(C1):.4g} "
              f"C2={float(C2):.4g}; F nonincreasing from n ~ 10^{math.log10(mono):.2f}; "
              f"F(n)=1 near n ~ 10^{math.log10(n0):.2f}")
        print(f"   at n_1 = 10^{e1}: terms {t[0]:.4g} {t[1]:.4g} {t[2]:.4g}; "
              f"F(n_1) = {t[3]:.4g} {'< 1' if t[3] < 1 else '>= 1'}")
        for n in [10**6, 10**12, 10**24]:
            t = F_bound(float(n), l, eps)
            print(f"   F(1e{round(math.log10(n))}) terms: {t[0]:.3g} {t[1]:.3g} {t[2]:.3g}"
                  "  (inf: exponent > 700, bound trivial)")
    rng = random.Random(SEED)
    part_b(rng)
    part_c(rng)
    print(f"total time {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
