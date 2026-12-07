#!/usr/bin/env python3
"""T-09: verify the hypergraphs in checks/T-09_examples.json.

Run:  python3 -I checks/T-09_verify_examples.py > checks/T-09_verify_examples.log

For each example (l, n, edges, certificate):
  1. Structure: every hyperedge is a 3-element subset of {0..n-1}; no repeats.
  2. l-meager, method D (definition, used when feasible): every vertex set X with
     1 <= |X| <= 2l satisfies |X| > 2[X].
  3. l-meager, method G (note Lemma 6.2): the vertex-hyperedge incidence graph
     has girth >= 2l+2.  Computed by breadth-first search from every node.
  4. Odd, method C (certificate): for every vertex v, the listed hyperedges sum
     to {v} mod 2.  Then for nonempty X and v in X, the sum over the listed h of
     |h cap X| is odd, so some listed h has |h cap X| odd.
  5. Odd, method B (definition, used when n <= 20): every nonempty X has a
     hyperedge h with |h cap X| odd.
This file shares no code with T-09_sanity.py.
"""
import itertools
import json
import os
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))


def check_structure(n, edges):
    seen = set()
    for e in edges:
        assert len(e) == 3 and len(set(e)) == 3, e
        assert all(isinstance(v, int) and 0 <= v < n for v in e), e
        k = tuple(sorted(e))
        assert k not in seen, e
        seen.add(k)
    return seen


def meager_by_definition(n, edgeset, l):
    for size in range(1, 2 * l + 1):
        for X in itertools.combinations(range(n), size):
            w = sum(1 for t in itertools.combinations(X, 3) if t in edgeset)
            if size <= 2 * w:
                return False, X
    return True, None


def incidence_girth(n, edges):
    # nodes 0..n-1 are vertices, n..n+m-1 are hyperedges
    m = len(edges)
    adj = [[] for _ in range(n + m)]
    for i, e in enumerate(edges):
        for v in e:
            adj[v].append(n + i)
            adj[n + i].append(v)
    best = float("inf")
    for s in range(n + m):
        dist = [-1] * (n + m)
        par = [-1] * (n + m)
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            if 2 * dist[u] + 1 >= best:
                break
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    par[w] = u
                    q.append(w)
                elif par[u] != w:
                    best = min(best, dist[u] + dist[w] + 1)
    return best


def odd_by_certificate(n, edges, cert_hex):
    vec = []
    for e in edges:
        x = 0
        for v in e:
            x |= 1 << v
        vec.append(x)
    assert len(cert_hex) == n
    for v in range(n):
        c = int(cert_hex[v], 16)
        assert c >> len(edges) == 0
        acc = 0
        i = 0
        while c:
            if c & 1:
                acc ^= vec[i]
            c >>= 1
            i += 1
        if acc != 1 << v:
            return False, v
    return True, None


def odd_by_definition(n, edges):
    vec = []
    for e in edges:
        x = 0
        for v in e:
            x |= 1 << v
        vec.append(x)
    for X in range(1, 1 << n):
        if not any(bin(h & X).count("1") % 2 for h in vec):
            return False, X
    return True, None


def main():
    with open(os.path.join(HERE, "T-09_examples.json")) as f:
        data = json.load(f)
    allok = True
    for ex in data["examples"]:
        l, n, edges = ex["l"], ex["n"], ex["edges"]
        edgeset = check_structure(n, edges)
        print(f"example l={l} n={n} hyperedges={len(edges)}")
        g = incidence_girth(n, edges)
        okG = g >= 2 * l + 2
        print(f"  incidence girth = {g}; need >= {2*l+2}: {'ok' if okG else 'FAIL'}")
        n_sets = sum(__import__('math').comb(n, k) for k in range(1, 2 * l + 1))
        if n_sets <= 2_000_000:
            okD, w = meager_by_definition(n, edgeset, l)
            print(f"  l-meager by definition ({n_sets} sets): {'ok' if okD else 'FAIL at '+str(w)}")
        else:
            okD = True
            print(f"  l-meager by definition: skipped ({n_sets} sets); method G only")
        okC, w = odd_by_certificate(n, edges, ex["certificate_hex"])
        print(f"  odd by certificate: {'ok' if okC else 'FAIL at vertex '+str(w)}")
        if n <= 20:
            okB, w = odd_by_definition(n, edges)
            print(f"  odd by definition (all {2**n-1} nonempty sets): {'ok' if okB else 'FAIL at '+bin(w)}")
        else:
            okB = True
            print("  odd by definition: skipped (n > 20); certificate only")
        allok &= okG and okD and okC and okB
    print("ALL OK" if allok else "SOME CHECK FAILED")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
