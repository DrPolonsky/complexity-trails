#!/usr/bin/env python3
"""Audit of T-09 (first audit): independent verifier of checks/T-09_examples.json.

Run:  python3 -I checks/audit_T-09_verify.py > checks/audit_T-09_verify.log

Written from the definitions (Gurevich and Shelah, JSL 61 (1996), Defs 2.1.1 and
2.3.1), not from the builder's scripts.  Pure Python, no third-party packages.

Definitions used.
  [X]   = number of hyperedges h with h a subset of X.
  dense : X nonempty and |X| <= 2[X].
  l-meager : no dense X with |X| <= 2l.
  odd   : every nonempty X has a hyperedge h with |h cap X| odd.

Checks.
  S  structure: each hyperedge a 3-set of distinct vertices in 0..n-1, no repeats.
  O1 odd by F2 rank: the hyperedge vectors 1_h span F2^n (rank n).  Oddness is
     equivalent: X -> (|h cap X| mod 2)_h is linear with kernel {X : no odd h}.
  O2 odd by definition, every nonempty X, for n <= 24 (Gray-code walk over all X,
     keeping the parity vector (|h cap X| mod 2)_h as a bit mask).
  O3 the builder's certificates, recomputed (each listed sum must be {v}).
  M1 meager by definition, every X with 1 <= |X| <= 2l, when that is feasible.
  M2 meager by a reduction proved in the audit hand-in (Point 4):
       a minimal dense set X' is the union of the hyperedges inside it, and those
       hyperedges form a connected family.  So H has a dense set of size <= 2l
       iff some union W of a connected family of hyperedges with |W| <= 2l is
       dense.  M2 enumerates every connected family whose union has <= 2l
       vertices (no bound on the number of hyperedges), and tests each union W
       for density with the weight [W] counted over ALL hyperedges of H.
  M3 incidence girth (shortest cycle in the vertex-hyperedge incidence graph),
     to compare with the builder's Lemma 6.2 (girth >= 2l+2 iff l-meager).
  Teeth: each method is run on perturbed copies that must FAIL.
"""
import itertools
import json
import os
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))


def masks(edges):
    out = []
    for e in edges:
        m = 0
        for v in e:
            m |= 1 << v
        out.append(m)
    return out


def check_structure(n, edges):
    seen = set()
    for e in edges:
        if len(e) != 3 or len(set(e)) != 3:
            return False
        if not all(isinstance(v, int) and 0 <= v < n for v in e):
            return False
        key = frozenset(e)
        if key in seen:
            return False
        seen.add(key)
    return True


def f2_rank(n, edges):
    """Rank of the rows 1_h over F2, by plain row reduction on a list."""
    rows = masks(edges)
    rank = 0
    for col in range(n):
        bit = 1 << col
        piv = None
        for i in range(rank, len(rows)):
            if rows[i] & bit:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i] & bit:
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def odd_by_definition(n, edges):
    """Gray-code walk over all X != 0.  par = bit mask over hyperedges, bit i set
    iff |h_i cap X| is odd.  Toggling vertex v flips the bits of the hyperedges
    containing v.  X is a witness of non-oddness iff par == 0."""
    col = [0] * n
    for i, e in enumerate(edges):
        for v in e:
            col[v] |= 1 << i
    par = 0
    X = 0
    for k in range(1, 1 << n):
        v = (k & -k).bit_length() - 1  # vertex toggled at step k
        X ^= 1 << v
        par ^= col[v]
        if par == 0:
            return False, X
    return True, None


def check_certificates(n, edges, cert_hex):
    em = masks(edges)
    if len(cert_hex) != n:
        return False
    for v in range(n):
        c = int(cert_hex[v], 16)
        acc = 0
        for i in range(len(edges)):
            if c >> i & 1:
                acc ^= em[i]
        if c >> len(edges):
            return False
        if acc != 1 << v:
            return False
    return True


def weight(X, em):
    return sum(1 for m in em if m & X == m)


def meager_by_definition(n, edges, l):
    em = masks(edges)
    count = 0
    for size in range(1, 2 * l + 1):
        for S in itertools.combinations(range(n), size):
            X = 0
            for v in S:
                X |= 1 << v
            count += 1
            if size <= 2 * weight(X, em):
                return False, S, count
    return True, None, count


def meager_by_connected_unions(n, edges, l):
    """M2.  Enumerate connected families of hyperedges with union of size <= 2l.
    Growth: add a hyperedge meeting the current union.  Every connected family
    has an order in which each prefix is connected (breadth-first order), and the
    union only grows, so pruning at |union| > 2l loses no family with
    |union| <= 2l."""
    em = masks(edges)
    inc = [[] for _ in range(n)]
    for i, e in enumerate(edges):
        for v in e:
            inc[v].append(i)
    seen = set()
    unions = set()
    stack = []
    for i in range(len(edges)):
        f = frozenset([i])
        seen.add(f)
        stack.append((f, em[i]))
    while stack:
        fam, U = stack.pop()
        unions.add(U)
        cand = set()
        x = U
        while x:
            b = x & -x
            cand.update(inc[b.bit_length() - 1])
            x ^= b
        for i in cand:
            if i in fam:
                continue
            U2 = U | em[i]
            if bin(U2).count("1") > 2 * l:
                continue
            f2 = fam | {i}
            if f2 in seen:
                continue
            seen.add(f2)
            stack.append((f2, U2))
    for W in unions:
        s = bin(W).count("1")
        if s <= 2 * weight(W, em):
            return False, sorted(v for v in range(n) if W >> v & 1), len(seen), len(unions)
    return True, None, len(seen), len(unions)


def incidence_girth(n, edges):
    """Shortest cycle in the bipartite incidence graph; BFS from every node.
    Returns infinity for a forest."""
    N = n + len(edges)
    adj = [[] for _ in range(N)]
    for i, e in enumerate(edges):
        for v in e:
            adj[v].append(n + i)
            adj[n + i].append(v)
    best = float("inf")
    for s in range(N):
        dist = {s: 0}
        parent = {s: None}
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    parent[w] = u
                    dq.append(w)
                elif w != parent[u]:
                    c = dist[u] + dist[w] + 1
                    if c < best:
                        best = c
    return best


def run_example(ex, tag, do_teeth=True):
    l, n, edges = ex["l"], ex["n"], [list(e) for e in ex["edges"]]
    print(f"[{tag}] l={l} n={n} hyperedges={len(edges)}")
    ok = True
    s = check_structure(n, edges)
    print(f"  S  structure: {'ok' if s else 'FAIL'}")
    ok &= s
    deg = [0] * n
    for e in edges:
        for v in e:
            deg[v] += 1
    print(f"     degrees: min {min(deg)} max {max(deg)}")
    r = f2_rank(n, edges)
    print(f"  O1 F2 rank = {r}, need {n}: {'ok' if r == n else 'FAIL'}")
    ok &= (r == n)
    if n <= 24:
        o2, w = odd_by_definition(n, edges)
        print(f"  O2 odd by definition (all {2**n-1} nonempty sets): "
              f"{'ok' if o2 else 'FAIL at X=' + bin(w)}")
        ok &= o2
    else:
        print("  O2 odd by definition: not run (n > 24); O1 decides")
    if "certificate_hex" in ex:
        c = check_certificates(n, edges, ex["certificate_hex"])
        print(f"  O3 builder's certificates: {'ok' if c else 'FAIL'}")
        ok &= c
    from math import comb
    nsets = sum(comb(n, k) for k in range(1, 2 * l + 1))
    if nsets <= 3_000_000:
        m1, w, cnt = meager_by_definition(n, edges, l)
        print(f"  M1 {l}-meager by definition ({cnt} sets examined of {nsets}): "
              f"{'ok' if m1 else 'FAIL, dense set ' + str(w)}")
        ok &= m1
    else:
        print(f"  M1 by definition: not run ({nsets} sets)")
    m2, w, fams, uns = meager_by_connected_unions(n, edges, l)
    print(f"  M2 {l}-meager by connected unions ({fams} connected families with "
          f"union <= {2*l}, {uns} distinct unions): "
          f"{'ok' if m2 else 'FAIL, dense set ' + str(w)}")
    ok &= m2
    g = incidence_girth(n, edges)
    print(f"  M3 incidence girth = {g}; Lemma 6.2 needs >= {2*l+2}: "
          f"{'ok' if g >= 2*l+2 else 'FAIL'}")
    ok &= (g >= 2 * l + 2)
    if do_teeth:
        teeth(ex)
    return ok


def teeth(ex):
    """Perturbations that must be detected."""
    l, n, edges = ex["l"], ex["n"], [list(e) for e in ex["edges"]]
    # (i) drop one hyperedge: rank must fall below n (|T| = n here).
    r = f2_rank(n, edges[1:])
    print(f"  teeth (i) drop a hyperedge: rank {r} < {n}: "
          f"{'detected' if r < n else 'NOT DETECTED'}")
    # (ii) add a triple closing a short cycle: take h0 = {a,b,c}; walk from a
    # through hyperedges to a vertex d at incidence distance 2(l-1) from a that
    # avoids h0, and add {b, c', d}-style triple {a, d, z} with z fresh-ish.
    em = masks(edges)
    inc = [[] for _ in range(n)]
    for i, e in enumerate(edges):
        for v in e:
            inc[v].append(i)
    a = edges[0][0]
    dist = {a: 0}
    dq = deque([a])
    while dq:
        u = dq.popleft()
        for i in inc[u]:
            for w in edges[i]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    dq.append(w)
    far = [v for v, d in dist.items() if d == l - 1]
    if not far:
        print("  teeth (ii) skipped: no vertex at hyperedge distance l-1")
        return
    d = far[0]
    present = {frozenset(e) for e in edges}
    z = next(v for v in range(n) if v not in (a, d)
             and frozenset((a, d, v)) not in present)
    bad = edges + [[a, d, z]]
    m2, w, _, _ = meager_by_connected_unions(n, bad, l)
    g = incidence_girth(n, bad)
    res = f"M2 {'NOT DETECTED' if m2 else 'detected (dense ' + str(w) + ')'}; girth {g}"
    if sum(__import__('math').comb(n, k) for k in range(1, 2 * l + 1)) <= 3_000_000:
        m1, w1, _ = meager_by_definition(n, bad, l)
        res += f"; M1 {'NOT DETECTED' if m1 else 'detected'}"
    print(f"  teeth (ii) add {{{a},{d},{z}}} (a,d at hyperedge distance {l-1}): {res}")


def main():
    path = os.path.join(HERE, "T-09_examples.json")
    with open(path) as f:
        data = json.load(f)
    allok = True
    for k, ex in enumerate(data["examples"]):
        allok &= run_example(ex, f"example {k}")
    # Control: K_4^(3) (4 vertices, all 4 triples) is odd and not 2-meager.
    ctrl = {"l": 2, "n": 4, "edges": [list(t) for t in itertools.combinations(range(4), 3)]}
    m1, w, _ = meager_by_definition(4, ctrl["edges"], 2)
    m2, w2, _, _ = meager_by_connected_unions(4, ctrl["edges"], 2)
    print(f"[control K4^(3)] M1 says meager={m1} (dense {w}); M2 says meager={m2}; "
          f"rank {f2_rank(4, ctrl['edges'])}")
    allok &= crossval()
    print("ALL OK" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1


def crossval():
    """M1 (definition) against M2 (connected unions) and M3 (girth >= 2l+2) on
    random small hypergraphs; also F2 rank against O2 (definition of odd)."""
    import random
    rng = random.Random(20261207)
    disagree = 0
    stats = {"meager": 0, "not": 0, "odd": 0, "notodd": 0}
    trials = 0
    for n in range(6, 15):
        triples = [list(t) for t in itertools.combinations(range(n), 3)]
        for k in range(80):
            m = rng.randint(1, n // 2 + 1) if k % 2 == 0 else rng.randint(n, 2 * n)
            edges = rng.sample(triples, min(m, len(triples)))
            for l in (2, 3):
                trials += 1
                m1, _, _ = meager_by_definition(n, edges, l)
                m2, _, _, _ = meager_by_connected_unions(n, edges, l)
                m3 = incidence_girth(n, edges) >= 2 * l + 2
                if not (m1 == m2 == m3):
                    disagree += 1
                    print(f"  DISAGREE n={n} l={l} M1={m1} M2={m2} M3={m3} {edges}")
                stats["meager" if m1 else "not"] += 1
            o1 = f2_rank(n, edges) == n
            o2, _ = odd_by_definition(n, edges)
            if o1 != o2:
                disagree += 1
                print(f"  DISAGREE odd n={n} rank-odd={o1} def-odd={o2}")
            stats["odd" if o2 else "notodd"] += 1
    print(f"[cross-validation] {trials} (hypergraph, l) pairs, n = 6..14, l = 2, 3: "
          f"meager {stats['meager']}, not meager {stats['not']}; "
          f"odd {stats['odd']}, not odd {stats['notodd']}; disagreements {disagree}")
    return disagree == 0


if __name__ == "__main__":
    sys.exit(main())
