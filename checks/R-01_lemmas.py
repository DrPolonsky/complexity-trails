#!/usr/bin/env python3
"""R-01, builder runs 1 and 2: checks for Lemmas L1 and L2 of notes/r/R-01-reach-table.md.

Parts A and B are those of run 1, unchanged. Parts C and D were added in run 2 (run 284).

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

Part C (Lemma L1 under convention (a), run 2):
  (C1) for each of the four functions h on 1 bit and 0 <= k <= 20: h^k is id or h;
  (C2) the normalization of Claim N: random circuits on n in {4,5,6} inputs, with a
       random tuple (h_1,...,h_l), l in {2,3}, random binary gates (any of the 16) and
       oracle gates of fan-in 1..l, with many fan-in-1 gates; the normalized circuit
       is built as in the proof; checked: same truth table; same number G2 of gates of
       fan-in >= 2; at most n + G2 gates of fan-in 1; (a)-cost of the original >= G2;
  (C3) run 1's step "(a)-cost <= s0 implies at most s0 gates" fails: n=6, l=2, s0=0,
       a chain of k fan-in-1 oracle gates has (a)-cost 0 and k gates;
  (C4) for 4 <= n <= 200, 2 <= l <= n-2: s0a = floor((s0-n)/2) satisfies n + 2*s0a <= s0
       (exact), and the pairs with s0a >= 0 are counted.

Part D (row 10, run 2): nu_1=1, nu_2=3, nu_{i+2}=2nu_{i+1}+nu_i; the IPS exponent
  1/(nu_d - 1) against phi^(-d), phi=(1+sqrt5)/2, for 2 <= d <= 16; the ratio
  phi^(-d)*(nu_d - 1) is checked to increase from d=2 on.
"""
import random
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


def one_bit_functions():
    # a function on 1 bit as the pair (value at 0, value at 1)
    return {"zero": (0, 0), "one": (1, 1), "id": (0, 1), "not": (1, 0)}


def compose_power(h, k):
    f = (0, 1)
    for _ in range(k):
        f = (h[f[0]], h[f[1]])
    return f


def part_c1():
    for name, h in one_bit_functions().items():
        for k in range(0, 21):
            hk = compose_power(h, k)
            assert hk in ((0, 1), h), (name, k, hk)
    print("C1: h^k in {id, h} for the four 1-bit h and 0 <= k <= 20: ok")


def random_circuit(rng, n, l, ngates):
    """Nodes 0..n-1 are inputs. A gate is (kind, func, inputs):
    kind 'b': func is a 4-bit table index 0..15, inputs a pair;
    kind 'o': oracle gate of fan-in m = len(inputs), computes h_m."""
    gates = []
    for g in range(ngates):
        avail = n + g
        r = rng.random()
        if r < 0.45:  # fan-in-1 oracle gate, often
            gates.append(("o", None, (rng.randrange(avail),)))
        elif r < 0.75:
            gates.append(("b", rng.randrange(16), (rng.randrange(avail), rng.randrange(avail))))
        else:
            m = rng.randint(2, l)
            gates.append(("o", None, tuple(rng.randrange(avail) for _ in range(m))))
    return gates


def eval_circuit(gates, n, tup, x):
    vals = list(x)
    for kind, func, ins in gates:
        if kind == "b":
            a, b = vals[ins[0]], vals[ins[1]]
            vals.append((func >> (2 * a + b)) & 1)
        else:
            m = len(ins)
            idx = 0
            for i in ins:
                idx = 2 * idx + vals[i]
            vals.append(tup[m][idx])
    return vals


def normalize(gates, n, tup):
    """Claim N: every node computes h1^k(b) for a base node b; rebuild with one
    h1-gate after each base node. Returns the new gate list and the map
    node -> new node index for the output."""
    h1 = (tup[1][0], tup[1][1])
    # rep[v] = (b, k mod form): the base node b and the 1-bit function h1^k as a pair
    rep = {}
    for i in range(n):
        rep[i] = (i, (0, 1))
    for g, (kind, func, ins) in enumerate(gates):
        v = n + g
        if kind == "o" and len(ins) == 1:
            b, f = rep[ins[0]]
            rep[v] = (b, (h1[f[0]], h1[f[1]]))
        else:
            rep[v] = (v, (0, 1))
    for v, (b, f) in rep.items():
        assert f in ((0, 1), h1)
    # build: new index of base node b, and of its h1-gate
    new_gates = []
    new_index = {}
    h1_index = {}
    def place_h1(b):
        new_gates.append(("o", None, (new_index[b],)))
        h1_index[b] = n + len(new_gates) - 1
    for i in range(n):
        new_index[i] = i
    for i in range(n):
        place_h1(i)
    def source(u):
        b, f = rep[u]
        return new_index[b] if f == (0, 1) else h1_index[b]
    for g, (kind, func, ins) in enumerate(gates):
        v = n + g
        if kind == "o" and len(ins) == 1:
            continue
        new_gates.append((kind, func, tuple(source(u) for u in ins)))
        new_index[v] = n + len(new_gates) - 1
        place_h1(v)
    return new_gates, source


def part_c2():
    rng = random.Random(20261213)
    trials = 0
    for n in (4, 5, 6):
        for l in (2, 3):
            for _ in range(150):
                tup = {m: [rng.randrange(2) for _ in range(2 ** m)] for m in range(1, l + 1)}
                ngates = rng.randint(1, 40)
                gates = random_circuit(rng, n, l, ngates)
                out = n + ngates - 1
                new_gates, source = normalize(gates, n, tup)
                new_out = source(out)
                g2 = sum(1 for k, f, ins in gates if len(ins) >= 2)
                g2_new = sum(1 for k, f, ins in new_gates if len(ins) >= 2)
                g1_new = sum(1 for k, f, ins in new_gates if len(ins) == 1)
                cost_a = sum(1 if k == "b" else len(ins) - 1 for k, f, ins in gates)
                assert g2_new == g2 and g1_new <= n + g2 and cost_a >= g2
                assert len(new_gates) <= n + 2 * cost_a
                for x in itertools.product((0, 1), repeat=n):
                    va = eval_circuit(gates, n, tup, x)
                    vb = eval_circuit(new_gates, n, tup, x)
                    assert va[out] == vb[new_out], (n, l, x)
                    # every node, not only the output
                    for v in range(n + ngates):
                        assert va[v] == vb[source(v)]
                trials += 1
    print(f"C2: {trials} random circuits normalized; truth tables of all nodes equal; "
          "gates of fan-in >= 2 unchanged; fan-in-1 gates <= n + G2; (a)-cost >= G2: ok")


def part_c3():
    n, l = 6, 2
    s0 = (2 ** (n - 1) - 1) // (2 * l * (n + 1)) - 1
    assert s0 == 0
    for k in range(1, 6):
        gates = [("o", None, (0,))] + [("o", None, (n + j,)) for j in range(k - 1)]
        cost_a = sum(len(ins) - 1 for _, _, ins in gates)
        assert cost_a == 0 <= s0 and len(gates) == k > s0
    print("C3: n=6, l=2, s0=0: chains of k=1..5 fan-in-1 oracle gates have (a)-cost 0 "
          "and k > s0 gates: run 1's step fails")


def part_c4():
    count = nonneg = 0
    first = {}
    for n in range(4, 201):
        for l in range(2, n - 1):
            s0 = (2 ** (n - 1) - 1) // (2 * l * (n + 1)) - 1
            s0a = (s0 - n) // 2
            assert n + 2 * s0a <= s0
            count += 1
            if s0a >= 0:
                nonneg += 1
                first.setdefault(l, n)
    print(f"C4: {count} pairs (n, l), 4<=n<=200: n + 2*s0a <= s0 ok; s0a >= 0 for {nonneg}; "
          f"smallest n with s0a >= 0 at l=2: {first.get(2)}")


def part_d():
    phi = (1 + 5 ** 0.5) / 2
    nu = {1: 1, 2: 3}
    for i in range(3, 17):
        nu[i] = 2 * nu[i - 1] + nu[i - 2]
    prev = None
    for d in range(2, 17):
        ips = 1 / (nu[d] - 1)
        r = phi ** (-d) / ips
        if prev is not None:
            assert r > prev
        prev = r
        if d in (2, 3, 4, 6, 8, 10, 12, 16):
            print(f"D: d={d:2d} nu_d={nu[d]:8d} 1/(nu_d-1)={ips:.3e} phi^-d={phi ** (-d):.3e} ratio={r:.2f}")
    print("D: ratio phi^(-d)*(nu_d-1) increases for 2<=d<=16: ok")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c1()
    part_c2()
    part_c3()
    part_c4()
    part_d()
    print("ALL OK")
