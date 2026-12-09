#!/usr/bin/env python3
"""Audit of R-01 (notes/r/R-01-reach-table.md), independent checks. Auditor run 1.

Part 1. Lemma L1, the counting chain, redone in exact integer arithmetic (no floats):
  for 4 <= n <= 200 and 2 <= l <= n-2 with s0 >= 0:
    count(s0) := 2^(2^(l+1)) * a^(s0+1),  a = 17 l (n+s0)^l
  and the claim count(s0) <= 2^(2^n - 1), checked as
    2^(l+1) + (s0+1) * log2ceil(a) <= 2^n - 1   (log2ceil by bit_length, an upper bound).
Part 2. Lemma L1 under convention (a): the proof's last step "a circuit of cost at most s0
  has at most s0 gates". Under (a) an oracle gate of fan-in m costs m-1 binary gates, so a
  fan-in-1 oracle gate costs 0. A chain of k fan-in-1 oracle gates (h_1 = NOT) has cost 0
  and k gates. Printed: smallest (n, l) where s0 >= 0, and the chain with k = s0 + 1.
Part 3. Lemma L2, built recursively (top-down split into at most m nearly equal parts),
  a different construction from the builder's level-by-level one, to check that the
  depth ceil(log_m n) is attainable by another tree too, and the builder's tree rebuilt
  here and evaluated on random inputs for 13 <= n <= 300.
Part 4. Arithmetic used in the note's cells:
  (i)  nu_d recurrence of IPS (nu_1=1, nu_2=3, nu_{i+2}=2nu_{i+1}+nu_i) and the ratio of
       the exponent 1/(nu_d - 1) (IPS reach) to phi^{-d} (Paturi-Saks upper bound form):
       the reach is not at the upper bound (row 10, columns 5 and Section 3/4).
  (ii) log2 of Tal's bound n^3/(log^2 n loglog n) against 3 log2 n (row 7 arithmetic).
"""
import math
import random


def part1():
    checked = 0
    worst = None
    for n in range(4, 201):
        for l in range(2, n - 1):
            s0 = (2 ** (n - 1) - 1) // (2 * l * (n + 1)) - 1
            if s0 < 0:
                continue
            a = 17 * l * (n + s0) ** l
            log2a_up = a.bit_length()  # 2^(bitlen-1) <= a < 2^bitlen
            lhs = 2 ** (l + 1) + (s0 + 1) * log2a_up
            rhs = 2 ** n - 1
            assert lhs <= rhs, (n, l)
            slack = rhs - lhs
            worst = slack if worst is None else min(worst, slack)
            checked += 1
    print(f"P1: L1 counting chain, exact, 4<=n<=200: {checked} pairs ok; min slack {worst}")


def part2():
    for n in range(4, 40):
        for l in range(2, n - 1):
            s0 = (2 ** (n - 1) - 1) // (2 * l * (n + 1)) - 1
            if s0 >= 0:
                k = s0 + 1
                cost_a = 0 * k  # each fan-in-1 oracle gate costs m-1 = 0 under (a)
                print(f"P2: n={n}, l={l}, s0={s0}: a chain of k={k} fan-in-1 oracle gates "
                      f"has cost {cost_a} <= s0 under (a) and {k} > s0 gates; "
                      f"the step 'cost <= s0 implies gates <= s0' fails")
                return


def build_recursive(leaves, m):
    """Top-down: split into min(m, len) nearly equal parts. Returns (tree, depth, gates)."""
    if len(leaves) == 1:
        return leaves[0], 0, 0
    parts = min(m, len(leaves))
    size = len(leaves)
    chunks = []
    start = 0
    for i in range(parts):
        end = start + (size - start) // (parts - i)
        chunks.append(leaves[start:end])
        start = end
    kids = [build_recursive(c, m) for c in chunks]
    depth = 1 + max(k[1] for k in kids)
    gates = 1 + sum(k[2] for k in kids)
    return ("xor", [k[0] for k in kids]), depth, gates


def ceil_log(n, m):
    d, p = 0, 1
    while p < n:
        p *= m
        d += 1
    return d


def ev(t, x):
    if isinstance(t, int):
        return x[t]
    v = 0
    for c in t[1]:
        v ^= ev(c, x)
    return v


def fanins(t, out):
    if isinstance(t, int):
        return
    out.append(len(t[1]))
    for c in t[1]:
        fanins(c, out)


def builder_tree(n, m):
    level = list(range(n))
    depth = 0
    while len(level) > 1:
        nxt = []
        for s in range(0, len(level), m):
            b = level[s:s + m]
            nxt.append(b[0] if len(b) == 1 else ("xor", b))
        level = nxt
        depth += 1
    return level[0], depth


def part3():
    rng = random.Random(20261209)
    cnt = 0
    for n in range(2, 301):
        for m in range(2, 13):
            t, d, g = build_recursive(list(range(n)), m)
            fi = []
            fanins(t, fi)
            assert all(2 <= f <= m for f in fi)
            assert g == len(fi) <= n - 1
            assert sum(fi) <= 2 * n - 2 and sum(f - 1 for f in fi) == n - 1
            assert d == ceil_log(n, m), (n, m, d)
            bt, bd = builder_tree(n, m)
            assert bd == ceil_log(n, m)
            for _ in range(20):
                x = [rng.randint(0, 1) for _ in range(n)]
                assert ev(t, x) == sum(x) % 2 == ev(bt, x)
            cnt += 1
    print(f"P3: L2 by a second construction and by the builder's, 2<=n<=300, 2<=m<=12: "
          f"{cnt} pairs ok (fan-in, gates, total fan-in, depth = ceil(log_m n), 20 random "
          f"inputs each)")


def part4():
    phi = (1 + 5 ** 0.5) / 2
    nu = {1: 1, 2: 3}
    for i in range(1, 19):
        nu[i + 2] = 2 * nu[i + 1] + nu[i]
    print("P4(i): d, nu_d, IPS exponent 1/(nu_d-1), phi^(-d), ratio phi^(-d)/(1/(nu_d-1))")
    for d in range(2, 13):
        e_ips = 1 / (nu[d] - 1)
        e_up = phi ** (-d)
        print(f"  d={d:2d} nu_d={nu[d]:7d} ips={e_ips:.3e} phi^-d={e_up:.3e} ratio={e_up / e_ips:.2f}")
    print("P4(ii): log2 of n^3/(log2^2 n * log2 log2 n) divided by log2 n")
    for k in (10, 20, 40, 80, 160):
        n = 2.0 ** k
        val = 3 * k - 2 * math.log2(k) - math.log2(math.log2(k))
        print(f"  n=2^{k}: ratio {val / k:.4f}")


if __name__ == "__main__":
    part1()
    part2()
    part3()
    part4()
    print("DONE")
