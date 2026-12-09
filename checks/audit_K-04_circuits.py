"""Audit of K-04 (auditor run 3): independent check of Lemma 1 (constructions A, B),
of the gate naming and input map of Lemma 1U (iii), and of Lemmas A, 2, 0(c), 6(a,b)
on small cases.

Written from the text of notes/k/K-04-composition-form.md only; the builder's script
checks/K-04_circuit.py was not imported or copied.

Convention (note, 1.1): leaves are literals z_i, NOT z_i, constants; gates AND, OR of
fan-in 2; size = number of gates; depth = largest number of gates on a leaf-to-output
path.

Rerun: python3 checks/audit_K-04_circuits.py > checks/audit_K-04_circuits.log
"""
import itertools
import math
import random
from fractions import Fraction

# ---------------------------------------------------------------- the function T_{m,k}


def h_tau(tau, a):
    """h_tau(a_1..a_m) = tau[<a>], a_1 the most significant bit (note 1.3)."""
    idx = 0
    for bit in a:
        idx = 2 * idx + bit
    return tau[idx]


def compose_eval(funcs, x):
    """(h_1 <> (h_2 <> ... <> h_k))(x), by the recursive definition of 1.2:
    cut x into m consecutive blocks of length m^(k-1)."""
    if len(funcs) == 1:
        return funcs[0](x)
    m = len(x) ** (1.0 / len(funcs))
    m = round(m)
    blk = m ** (len(funcs) - 1)
    assert m ** len(funcs) == len(x)
    vals = [compose_eval(funcs[1:], x[j * blk:(j + 1) * blk]) for j in range(m)]
    return funcs[0](vals)


def T_direct(m, k, z):
    """T_{m,k}(z) by 1.3: tables tau_i at (i-1)2^m.., x at k2^m..; composition by 1.2."""
    taus = [z[(i - 1) * 2 ** m:i * 2 ** m] for i in range(1, k + 1)]
    x = z[k * 2 ** m:k * 2 ** m + m ** k]
    funcs = [(lambda a, t=t: h_tau(t, a)) for t in taus]
    return compose_eval(funcs, list(x))


def T_words(m, k, z):
    """T_{m,k}(z) by the word indexing of 1.2/1.3: x_w at k2^m + sum (w_i-1) m^(k-i);
    node u of level |u|+1 computes h_{|u|+1} of its children u1..um."""
    def val(u):
        if len(u) == k:
            pos = k * 2 ** m + sum((w - 1) * m ** (k - 1 - r) for r, w in enumerate(u))
            return z[pos]
        i = len(u) + 1
        tau = z[(i - 1) * 2 ** m:i * 2 ** m]
        return h_tau(tau, [val(u + (j,)) for j in range(1, m + 1)])
    return val(())

# ---------------------------------------------------------------- circuits as name -> gate


class Circ:
    """gates: name -> (op, in1, in2); an input is ('lit', pos, sign) or a gate name."""

    def __init__(self):
        self.g = {}

    def depth(self, out):
        memo = {}

        def d(v):
            if isinstance(v, tuple) and v and v[0] == 'lit':
                return 0
            if v in memo:
                return memo[v]
            op, a, b = self.g[v]
            memo[v] = 1 + max(d(a), d(b))
            return memo[v]
        import sys
        sys.setrecursionlimit(100000)
        return d(out)

    def evaluate(self, z, out):
        memo = {}

        def e(v):
            if isinstance(v, tuple) and v and v[0] == 'lit':
                _, pos, sign = v
                return z[pos] if sign else 1 - z[pos]
            if v in memo:
                return memo[v]
            op, a, b = self.g[v]
            r = (e(a) & e(b)) if op == 'AND' else (e(a) | e(b))
            memo[v] = r
            return r
        return e(out)

    def cone(self, out):
        seen = set()
        stack = [out]
        while stack:
            v = stack.pop()
            if isinstance(v, tuple) and v and v[0] == 'lit':
                continue
            if v in seen:
                continue
            seen.add(v)
            _, a, b = self.g[v]
            stack += [a, b]
        return len(seen)


def build_A_from_1U(m, k):
    """Construction A, built only from the gate names (i,p,r,q,s) and the input map
    (iii) of Lemma 1U. Slots: s=0 AND(a_j^+, child 2q+2), s=1 AND(a_j^-, child 2q+1),
    s=2 OR(s0, s1). Heap node q has depth floor(log2(q+1)) = j-1 and reads child j of
    node p. A heap position q' >= 2^m - 1 is table literal b = q' - (2^m - 1) of level i,
    at position (i-1)2^m + b, negated on rail '-'. Child j of node p at level i is node
    p*m + j - 1 of level i+1 (its heap root q=0, slot 2), or, for i = k, the input x at
    k 2^m + p*m + j - 1."""
    C = Circ()
    M = 2 ** m - 1

    def child_rail(i, p, j, sign):
        if i == k:
            return ('lit', k * 2 ** m + p * m + j - 1, sign)
        return (i + 1, p * m + j - 1, '+' if sign else '-', 0, 2)

    def heap_val(i, p, r, qq):
        if qq >= M:
            b = qq - M
            return ('lit', (i - 1) * 2 ** m + b, r == '+')
        return (i, p, r, qq, 2)

    for i in range(1, k + 1):
        for p in range(m ** (i - 1)):
            for r in ('+', '-'):
                for q in range(M):
                    j = (q + 1).bit_length()       # heap depth j-1
                    C.g[(i, p, r, q, 0)] = ('AND', child_rail(i, p, j, True), heap_val(i, p, r, 2 * q + 2))
                    C.g[(i, p, r, q, 1)] = ('AND', child_rail(i, p, j, False), heap_val(i, p, r, 2 * q + 1))
                    C.g[(i, p, r, q, 2)] = ('OR', (i, p, r, q, 0), (i, p, r, q, 1))
    return C, (1, 0, '+', 0, 2)


def build_B(m, k):
    """Construction B of Lemma 1: E_b = AND of m child literals (balanced, halving),
    u^+ = OR_b (tau_b AND E_b), u^- = OR_b (NOT tau_b AND E_b), balanced ORs."""
    C = Circ()
    cnt = [0]

    def new(op, a, b):
        cnt[0] += 1
        name = ('g', cnt[0])
        C.g[name] = (op, a, b)
        return name

    def balanced(op, items):
        if len(items) == 1:
            return items[0]
        h = (len(items) + 1) // 2
        return new(op, balanced(op, items[:h]), balanced(op, items[h:]))

    def node(i, u):  # u = tuple of child indices 1..m, length i-1
        if i == k + 1:
            pos = k * 2 ** m + sum((w - 1) * m ** (k - 1 - r) for r, w in enumerate(u))
            return ('lit', pos, True), ('lit', pos, False)
        kids = [node(i + 1, u + (j,)) for j in range(1, m + 1)]
        pos_t, neg_t = [], []
        for b in range(2 ** m):
            bits = [(b >> (m - 1 - jj)) & 1 for jj in range(m)]   # a_1 most significant
            E = balanced('AND', [kids[jj][0] if bits[jj] else kids[jj][1] for jj in range(m)])
            pos_t.append(new('AND', ('lit', (i - 1) * 2 ** m + b, True), E))
            neg_t.append(new('AND', ('lit', (i - 1) * 2 ** m + b, False), E))
        return balanced('OR', pos_t), balanced('OR', neg_t)

    out, _ = node(1, ())
    return C, out


def clog2(x):
    return (x - 1).bit_length()


def main():
    rng = random.Random(4242)
    print("== Lemma 1: constructions A (from the naming of 1U) and B ==")
    print(" m  k    n | A size (closed) depth (closed) cone | B size (closed) depth (closed) cone | bounds | tests")
    cases = [(m, k) for m in range(2, 7) for k in range(1, 6)
             if m ** k <= 300 and 2 ** m <= 64]
    for (m, k) in cases:
        n = k * 2 ** m + m ** k
        nodes = (m ** k - 1) // (m - 1)
        sA_cf = 6 * (2 ** m - 1) * nodes
        dA_cf = 2 * k * m
        sB_cf = (2 ** m * (m + 3) - 2) * nodes
        dB_cf = k * (m + 1 + clog2(m))
        CA, oA = build_A_from_1U(m, k)
        CB, oB = build_B(m, k)
        sA, dA = len(CA.g), CA.depth(oA)
        sB, dB = len(CB.g), CB.depth(oB)
        assert (sA, dA) == (sA_cf, dA_cf), (m, k, sA, dA, sA_cf, dA_cf)
        assert (sB, dB) == (sB_cf, dB_cf), (m, k, sB, dB, sB_cf, dB_cf)
        assert Fraction(sA) <= Fraction(3 * n * n, 2 * k)
        assert Fraction(sB) <= Fraction(5 * n * n, 4 * k)
        if n <= 14:
            tests = list(itertools.product((0, 1), repeat=n))
            kind = "exh"
        else:
            tests = [tuple(rng.randint(0, 1) for _ in range(n)) for _ in range(400)]
            # structured: all-zero / all-one tables with random x, and one-hot tables
            for _ in range(100):
                z = [rng.randint(0, 1) for _ in range(n)]
                lvl = rng.randint(1, k)
                b = rng.randrange(2 ** m)
                for t in range(2 ** m):
                    z[(lvl - 1) * 2 ** m + t] = 1 if t == b else 0
                tests.append(tuple(z))
            kind = "rand"
        for z in tests:
            want = T_direct(m, k, z)
            assert T_words(m, k, z) == want, ("1.2 vs 1.3", m, k, z)
            assert CA.evaluate(z, oA) == want, ("A", m, k, z)
            assert CB.evaluate(z, oB) == want, ("B", m, k, z)
        print(f"{m:2d} {k:2d} {n:4d} | {sA:6d} ({sA_cf:6d}) {dA:3d} ({dA_cf:3d}) {CA.cone(oA):6d} |"
              f" {sB:6d} ({sB_cf:6d}) {dB:3d} ({dB_cf:3d}) {CB.cone(oB):6d} | ok | {len(tests)} {kind}")
    print("Lemma 1 A/B and the input map of 1U(iii): all assertions hold on", len(cases), "pairs")

    # size bounds of Lemma 1 over a wide range of (m,k), exact rationals
    bad = 0
    for m in range(2, 41):
        for k in range(1, 41):
            n = k * 2 ** m + m ** k
            nodes = (m ** k - 1) // (m - 1)
            if Fraction(6 * (2 ** m - 1) * nodes) > Fraction(3 * n * n, 2 * k):
                bad += 1
            if Fraction((2 ** m * (m + 3) - 2) * nodes) > Fraction(5 * n * n, 4 * k):
                bad += 1
    print("Lemma 1 size bounds for 2<=m<=40, 1<=k<=40: violations =", bad)
    assert bad == 0

    print("== Lemma A (associativity) and h^{<>j}<>h = h<>h^{<>j}, random small functions ==")

    def rand_fun(a):
        tab = [rng.randint(0, 1) for _ in range(2 ** a)]
        return lambda v, tab=tab: h_tau(tab, v)

    def comp2(f, a, g, b):
        def fg(x):
            return f([g(x[i * b:(i + 1) * b]) for i in range(a)])
        return fg
    for trial in range(30):
        a, b, c = rng.randint(1, 3), rng.randint(1, 3), rng.randint(1, 2)
        f, g, u = rand_fun(a), rand_fun(b), rand_fun(c)
        lhs = comp2(comp2(f, a, g, b), a * b, u, c)
        rhs = comp2(f, a, comp2(g, b, u, c), b * c)
        nb = a * b * c
        xs = (itertools.product((0, 1), repeat=nb) if nb <= 12
              else (tuple(rng.randint(0, 1) for _ in range(nb)) for _ in range(3000)))
        for x in xs:
            assert lhs(list(x)) == rhs(list(x))
    for trial in range(10):
        m = rng.randint(2, 3)
        h = rand_fun(m)
        for j in range(1, 3):
            hj = lambda x, j=j: compose_eval([h] * j, x)
            left = comp2(hj, m ** j, h, m)
            nb = m ** (j + 1)
            xs = (itertools.product((0, 1), repeat=nb) if nb <= 12
                  else (tuple(rng.randint(0, 1) for _ in range(nb)) for _ in range(3000)))
            for x in xs:
                x = list(x)
                assert left(x) == compose_eval([h] * (j + 1), x)
    print("Lemma A: all assertions hold")

    print("== Lemma 2: fixing the tables gives h_1<>...<>h_k (encoding of 1.3) ==")
    for trial in range(40):
        m, k = rng.choice([(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 2)])
        taus = [[rng.randint(0, 1) for _ in range(2 ** m)] for _ in range(k)]
        funcs = [(lambda a, t=t: h_tau(t, a)) for t in taus]
        for _ in range(50):
            x = [rng.randint(0, 1) for _ in range(m ** k)]
            z = sum(taus, []) + x
            assert T_words(m, k, z) == compose_eval(funcs, x)
    print("Lemma 2 restriction identity: all assertions hold")

    print("== Lemma 0(c) and Lemma 6(a),(b): exact depths D(h) for m = 2, 3 ==")
    for m in (2, 3):
        full = (1 << (2 ** m)) - 1
        lits = set()
        for i in range(m):
            t = 0
            for v in range(2 ** m):
                if (v >> (m - 1 - i)) & 1:
                    t |= 1 << v
            lits.add(t)
            lits.add(full ^ t)
        lits.add(0)
        lits.add(full)
        level = [set(lits)]
        D = {f: 0 for f in lits}
        d = 0
        while len(D) < 2 ** (2 ** m):
            cur = list(level[-1]) if d == 0 else list(D.keys())
            allf = list(D.keys())
            new = set()
            for x in allf:
                for y in allf:
                    for f in (x & y, x | y):
                        if f not in D:
                            new.add(f)
            d += 1
            for f in new:
                D[f] = d
            level.append(new)
        maxD = max(D.values())
        lb = m - math.log2(1 + math.log2(2 * m + 2))
        print(f"m={m}: max D(h) = {maxD}; Lemma 6a bound m+ceil(log m) = {m + clog2(m)};"
              f" Lemma 6b: some h with D(h) > {lb:.4f}")
        assert maxD <= m + clog2(m) and maxD > lb
        if m == 2:
            assert maxD <= 2   # Lemma 0(c): every binary function has D <= 2
    # Lemma 6b counting inequality: 2^d (1 + log(2m+2)) <= 2^m for d = floor(m - log(1+log(2m+2)))
    for m in range(1, 400):
        y = m - math.log2(1 + math.log2(2 * m + 2))
        d = math.floor(y)
        if d < 0:
            continue
        # 2^(d-m) * (1+log2(2m+2)) <= 1, in floats with margin check
        val = (1 + math.log2(2 * m + 2)) * 2.0 ** (d - m)
        assert val <= 1 + 1e-12, (m, d, val)
    print("Lemma 6b counting inequality holds for 1 <= m < 400 (d < 0 for m = 1: claim trivial there)")
    print("All assertions hold.")


if __name__ == "__main__":
    main()
