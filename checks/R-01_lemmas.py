#!/usr/bin/env python3
"""R-01, builder run 1: checks for Lemmas L1 and L2 of notes/r/R-01-reach-table.md.

Part A (Lemma L1): for 4 <= n <= 60 and 2 <= l <= n-2, with
  s0 = floor((2^(n-1)-1)/(2 l (n+1))) - 1,
checks the two inequalities used in the proof, in exact integer form where possible:
  (A1) log2(17 l) + l*log2(n+s0) <= 2 l (n+1)          [float logs, margin reported]
  (A2) (s0+1) * 2 l (n+1) <= 2^(n-1) - 1                [exact integers]
  (A3) 2^(l+1) <= 2^(n-1)                               [exact]
and the counting inequality behind "a + sum_{s'=1}^{s} a^{s'} <= a^{s+1}" for a >= 3,
s in 1..6, a in 3..50 (exact).

Part B (Lemma L2): the level-by-level parity tree for 2 <= n <= 300, 2 <= m <= 12:
  each variable is a leaf exactly once; every gate has fan-in in [2, m];
  number of gates <= n-1; total gate fan-in <= 2n-2; depth == ceil(log_m n)
  (computed with integers); exhaustive evaluation against parity for n <= 12.
"""
import itertools
import math


def part_a():
    worst_margin = None
    count = 0
    for n in range(4, 61):
        for l in range(2, n - 1):
            s0 = (2 ** (n - 1) - 1) // (2 * l * (n + 1)) - 1
            if s0 < 0:
                continue
            lhs = math.log2(17 * l) + l * math.log2(n + s0)
            rhs = 2 * l * (n + 1)
            assert lhs <= rhs, (n, l, lhs, rhs)
            margin = rhs - lhs
            worst_margin = margin if worst_margin is None else min(worst_margin, margin)
            assert (s0 + 1) * 2 * l * (n + 1) <= 2 ** (n - 1) - 1, (n, l)
            assert 2 ** (l + 1) <= 2 ** (n - 1), (n, l)
            assert s0 < 2 ** n
            count += 1
    for a in range(3, 51):
        for s in range(1, 7):
            assert a + sum(a ** t for t in range(1, s + 1)) <= a ** (s + 1), (a, s)
    print(f"A: {count} pairs (n, l) checked; smallest margin in (A1): {worst_margin:.3f}")
    print("A: a + sum_{s'=1}^{s} a^{s'} <= a^{s+1} for 3<=a<=50, 1<=s<=6: ok")


def build_tree(n, m):
    """Return (gates, root, depth). Nodes: ('x', i) leaves; gates are lists of children."""
    level = [("x", i) for i in range(n)]
    gates = []
    depth = 0
    while len(level) > 1:
        nxt = []
        for start in range(0, len(level), m):
            block = level[start:start + m]
            if len(block) == 1:
                nxt.append(block[0])
            else:
                gates.append(block)
                nxt.append(("g", len(gates) - 1))
        level = nxt
        depth += 1
    return gates, level[0], depth


def leaves_below(node, gates):
    if node[0] == "x":
        return [node[1]]
    out = []
    for ch in gates[node[1]]:
        out.extend(leaves_below(ch, gates))
    return out


def evaluate(node, gates, x):
    if node[0] == "x":
        return x[node[1]]
    v = 0
    for ch in gates[node[1]]:
        v ^= evaluate(ch, gates, x)
    return v


def ceil_log(n, m):
    d, p = 0, 1
    while p < n:
        p *= m
        d += 1
    return d


def part_b():
    checked = 0
    for n in range(2, 301):
        for m in range(2, 13):
            gates, root, depth = build_tree(n, m)
            assert sorted(leaves_below(root, gates)) == list(range(n)), (n, m)
            assert all(2 <= len(g) <= m for g in gates), (n, m)
            assert len(gates) <= n - 1, (n, m)
            assert sum(len(g) for g in gates) <= 2 * n - 2, (n, m)
            assert sum(len(g) - 1 for g in gates) == n - 1, (n, m)
            assert depth == ceil_log(n, m), (n, m, depth)
            if n <= 12:
                for x in itertools.product((0, 1), repeat=n):
                    assert evaluate(root, gates, x) == sum(x) % 2, (n, m, x)
            checked += 1
    print(f"B: {checked} pairs (n, m) checked; exhaustive evaluation for n <= 12: ok")


if __name__ == "__main__":
    part_a()
    part_b()
    print("ALL OK")
