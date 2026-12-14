#!/usr/bin/env python3
"""Second audit of R-01 (run 289): independent checks of Lemma L1 (a), Claim N.

Written without the builder's script. Truth tables are ints of 2^n bits (bit x = value
at input x). Gates: ('b', g, (u, v)) binary, g a 4-bit table indexed 2*f(u)+f(v);
('o', None, ins) oracle gate of fan-in len(ins) computing h[len(ins)].

Q1 Exhaustive: n = 2, l = 2, every circuit of 1 to 4 ORACLE gates (fan-in 1 or 2, inputs
   any earlier nodes), every tuple (h1, h2) (4 * 16): build C' by the recipe of Claim N
   (step (3)), with my own code: chains of fan-in-1 gates are followed to their basic node
   b with their length k; h1^k is computed by iteration and the wire is taken from b or
   from the new h1-gate over b only if the TABLE equals; otherwise the check fails (this
   tests point (1) instance by instance). Checked: every node of C computes the same table
   as its image in C'; C' has the same G2 gates of fan-in >= 2 and n + G2 fan-in-1 gates;
   (a)-cost of C >= G2.
Q2 Random circuits with binary gates too: n in 3..7, l in 2..4, up to 60 gates, the same
   checks.
Q3 The arithmetic: s0 and s0a in exact integers; n + 2*s0a <= s0 for 4 <= n <= 300,
   2 <= l <= n-2; s0 at n=6, l=2; smallest n with s0a >= 0 for l = 2, 3, 4.
Q4 The cost-0 gates under (a): binary gates cost 1, oracle gates cost m-1; so cost 0
   iff fan-in 1 (enumerated for m <= 8).
"""
import itertools, random

def var_tables(n):
    N = 1 << n
    return [sum(((x >> i) & 1) << x for x in range(N)) for i in range(n)]

def ev(gates, n, h):
    N = 1 << n
    vals = var_tables(n)
    for kind, g, ins in gates:
        out = 0
        for x in range(N):
            bits = [(vals[i] >> x) & 1 for i in ins]
            if kind == 'b':
                y = (g >> (2 * bits[0] + bits[1])) & 1
            else:
                idx = 0
                for b in bits:
                    idx = 2 * idx + b
                y = h[len(ins)][idx]
            out |= y << x
        vals.append(out)
    return vals

def apply_h1(h1, t, N):
    return sum(h1[(t >> x) & 1] << x for x in range(N))

def normalize(gates, n, h):
    """Claim N, step (3), my implementation. Returns (new_gates, image) where image[v]
    is the node of C' that must compute what v computes in C."""
    N = 1 << n
    vals = ev(gates, n, h)
    base, k = {}, {}
    for v in range(n):
        base[v], k[v] = v, 0
    for j, (kind, g, ins) in enumerate(gates):
        v = n + j
        if kind == 'o' and len(ins) == 1:
            base[v], k[v] = base[ins[0]], k[ins[0]] + 1
        else:
            base[v], k[v] = v, 0
    new, pos, hpos = [], {}, {}
    def add(gate):
        new.append(gate); return n + len(new) - 1
    def wire(u):
        b = base[u]
        t = vals[b]
        for _ in range(k[u]):
            t = apply_h1(h[1], t, N)
        if t == vals[b]:
            return pos[b]
        if t == apply_h1(h[1], vals[b], N):
            return hpos[b]
        raise AssertionError("point (1) fails")
    for v in range(n):
        pos[v] = v
        hpos[v] = add(('o', None, (v,)))
    for j, (kind, g, ins) in enumerate(gates):
        v = n + j
        if kind == 'o' and len(ins) == 1:
            continue
        pos[v] = add((kind, g, tuple(wire(u) for u in ins)))
        hpos[v] = add(('o', None, (pos[v],)))
    image = {v: wire(v) for v in range(n + len(gates))}
    return new, image

def check(gates, n, h):
    vals = ev(gates, n, h)
    new, image = normalize(gates, n, h)
    nv = ev(new, n, h)
    for v, w in image.items():
        assert vals[v] == nv[w]
    G2 = sum(1 for _, _, ins in gates if len(ins) >= 2)
    assert sum(1 for _, _, ins in new if len(ins) >= 2) == G2
    assert sum(1 for _, _, ins in new if len(ins) == 1) == n + G2
    cost_a = sum(1 if kind == 'b' else len(ins) - 1 for kind, _, ins in gates)
    assert cost_a >= G2
    assert len(new) <= n + 2 * cost_a

def q1():
    n = 2
    tuples = [{1: (a, b), 2: tuple((t >> i) & 1 for i in range(4))}
              for a in (0, 1) for b in (0, 1) for t in range(16)]
    count = 0
    def choices(i):
        av = n + i
        return [('o', None, (u,)) for u in range(av)] + \
               [('o', None, (u, w)) for u in range(av) for w in range(av)]
    for size in range(1, 5):
        for gates in itertools.product(*[choices(i) for i in range(size)]):
            for h in tuples:
                check(list(gates), n, h)
                count += 1
    print(f"Q1: n=2, l=2: {count} (circuit, tuple) pairs, all circuits of 1 to 4 oracle gates: ok")

def q2():
    rng = random.Random(289)
    count = 0
    for n in range(3, 8):
        for l in range(2, 5):
            for _ in range(40):
                h = {m: tuple(rng.randrange(2) for _ in range(1 << m)) for m in range(1, l + 1)}
                gates = []
                for j in range(rng.randint(1, 60)):
                    av = n + j; r = rng.random()
                    if r < 0.5:
                        gates.append(('o', None, (rng.randrange(av),)))
                    elif r < 0.75:
                        gates.append(('b', rng.randrange(16), (rng.randrange(av), rng.randrange(av))))
                    else:
                        m = rng.randint(2, l)
                        gates.append(('o', None, tuple(rng.randrange(av) for _ in range(m))))
                check(gates, n, h)
                count += 1
    print(f"Q2: {count} random circuits, n=3..7, l=2..4, binary and oracle gates: ok")

def q3():
    first = {}
    pairs = 0
    for n in range(4, 301):
        for l in range(2, n - 1):
            s0 = (2 ** (n - 1) - 1) // (2 * l * (n + 1)) - 1
            s0a = (s0 - n) // 2
            assert n + 2 * s0a <= s0
            pairs += 1
            if s0a >= 0:
                first.setdefault(l, n)
    s06 = (2 ** 5 - 1) // (2 * 2 * 7) - 1
    s04 = (2 ** 3 - 1) // (2 * 2 * 5) - 1
    print(f"Q3: {pairs} pairs: n + 2*s0a <= s0 ok; s0(n=6,l=2)={s06}; s0(n=4,l=2)={s04}; "
          f"smallest n with s0a>=0: l=2: {first[2]}, l=3: {first[3]}, l=4: {first[4]}")

def q4():
    zero = [m for m in range(1, 9) if m - 1 == 0]
    print(f"Q4: oracle fan-ins m<=8 with (a)-cost m-1 = 0: {zero}; binary gates cost 1: ok")

if __name__ == "__main__":
    q3(); q4(); q2(); q1(); print("ALL OK")
