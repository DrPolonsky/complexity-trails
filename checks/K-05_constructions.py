"""K-05: small-case checks of two constructions of notes/k/K-05-oracle-gates-and-the-atom.md.

(A) Lemma N (a witness that depends on all its variables). For m = 3 and every h on 3 bits
    that depends on exactly r variables, 1 <= r < 3, with S its relevant set and h_r its
    restriction to S: h'(x) = h(x) AND (AND of x_j, j not in S). Check: h' depends on all 3
    variables when h is not identically 0; and the restriction of h'^{<>k} (k = 2, 3) that
    fixes every subtree hanging at a child j not in S to an input on which it outputs 1
    equals h^{<>k} on every input (h^{<>k} depends only on the leaves in S^k).
(B) Lemma P (parity). The two-rail circuit u+ = (a+ & b-) | (a- & b+), u- = (a+ & b+) | (a- & b-)
    over a balanced split computes XOR_m and its negation with depth 2*ceil(log2 m), m = 1..64;
    correctness exhaustive for m <= 14, on 2000 random inputs above.
(C) (added in builder run 2) arithmetic facts used in the repaired note, with
    delta(x) = 1 + log2(1 + log2(2x + 2)):
    (C1) x - delta(x) increases on the integers 1..10^6, and its derivative
         1 - 1/((ln 2)^2 (x+1)(1 + log2(2x+2))) is positive at x = 1 (it increases in x);
    (C2) 2 log2 x + delta(x) - x decreases on the integers 4..10^6, and its derivative
         2/(x ln 2) + 1/((ln 2)^2 (x+1)(1 + log2(2x+2))) - 1 is negative at x = 4 (both
         fractions decrease in x);
    (C3) m - delta(m) >= 0 for m = 3..10^6 (value 0 at m = 3), and < 0 at m = 1, 2;
    (C4) Lemma R0: log2 log2 n + n + 1 <= 2^(n-1) for n = 4..2000;
    (C5) Corollary M (b): for m = 2..3000 and k = ceil(m / log2 m): 2^m <= m^k (exact
         integers) and k log2 m <= 2m.
    Floats are used in C1 to C4 (values far from the bounds); C5's first test is exact.
"""
import itertools, random

def compose_eval(h, m, k, x):
    """(h^{<>k})(x), x a tuple of length m^k, blocks consecutive (K-04, 1.2)."""
    if k == 0:
        return x[0]
    size = m ** (k - 1)
    return h(tuple(compose_eval(h, m, k - 1, x[i * size:(i + 1) * size]) for i in range(m)))

def depends(f, n, i):
    for x in itertools.product((0, 1), repeat=n):
        y = list(x); y[i] ^= 1
        if f(x) != f(tuple(y)):
            return True
    return False

def check_A():
    m, cases = 3, 0
    for tab in range(256):
        h = lambda a, tab=tab: (tab >> (a[0] * 4 + a[1] * 2 + a[2])) & 1
        S = [i for i in range(m) if depends(h, m, i)]
        r = len(S)
        if r == 0 or r == m:
            continue
        hp = lambda a, h=h, S=S: h(a) & int(all(a[j] for j in range(m) if j not in S))
        assert all(depends(hp, m, i) for i in range(m)), tab
        for k in (2, 3):
            # an input of length m^j on which hp^{<>j} outputs 1, for j = 0..k-1
            ones = {0: (1,)}
            for j in range(1, k):
                for z in itertools.product((0, 1), repeat=m ** j) if m ** j <= 9 else []:
                    if compose_eval(hp, m, j, z) == 1:
                        ones[j] = z; break
                if j not in ones:   # search randomly for larger j
                    while True:
                        z = tuple(random.randint(0, 1) for _ in range(m ** j))
                        if compose_eval(hp, m, j, z) == 1:
                            ones[j] = z; break
            free = []   # positions of leaves in S^k
            def build(prefix_pos, level, assign):
                # prefix_pos: start position of the current subtree, level: its height
                if level == 0:
                    free.append(prefix_pos); return
                size = m ** (level - 1)
                for j in range(m):
                    start = prefix_pos + j * size
                    if j in S:
                        build(start, level - 1, assign)
                    else:
                        for t, v in enumerate(ones[level - 1]):
                            assign[start + t] = v
            assign = {}
            build(0, k, assign)
            assert len(free) == r ** k
            for trial in range(300):
                x = [0] * (m ** k)
                for p, v in assign.items():
                    x[p] = v
                for p in free:
                    x[p] = random.randint(0, 1)
                y = [random.randint(0, 1) for _ in range(m ** k)]   # h^{<>k} on another input that agrees on S^k
                for p in free:
                    y[p] = x[p]
                assert compose_eval(hp, m, k, tuple(x)) == compose_eval(h, m, k, tuple(y)), (tab, k)
            cases += 1
    return cases

def parity_circuit(m):
    """Return (eval function on a tuple of m bits giving (u+, u-), depth)."""
    if m == 1:
        return (lambda x: (x[0], 1 - x[0])), 0
    a = (m + 1) // 2
    fa, da = parity_circuit(a)
    fb, db = parity_circuit(m - a)
    def f(x):
        ap, an = fa(x[:a]); bp, bn = fb(x[a:])
        return ((ap & bn) | (an & bp), (ap & bp) | (an & bn))
    return f, 2 + max(da, db)

def check_B():
    for m in range(1, 65):
        f, d = parity_circuit(m)
        w = (m - 1).bit_length()
        assert d == 2 * w, (m, d)
        inputs = itertools.product((0, 1), repeat=m) if m <= 14 else \
            (tuple(random.randint(0, 1) for _ in range(m)) for _ in range(2000))
        for x in inputs:
            p, n = f(x)
            assert p == sum(x) % 2 and n == 1 - p
    return 64

import math

def delta(x):
    return 1 + math.log2(1 + math.log2(2 * x + 2))

def check_C():
    ln2 = math.log(2)
    d1 = lambda x: 1 - 1 / (ln2 ** 2 * (x + 1) * (1 + math.log2(2 * x + 2)))
    d2 = lambda x: 2 / (x * ln2) + 1 / (ln2 ** 2 * (x + 1) * (1 + math.log2(2 * x + 2))) - 1
    assert d1(1) > 0 and d2(4) < 0, (d1(1), d2(4))
    prev = 1 - delta(1)
    for x in range(2, 10 ** 6 + 1):
        v = x - delta(x)
        assert v > prev, x
        prev = v
    prev = 2 * math.log2(4) + delta(4) - 4
    for x in range(5, 10 ** 6 + 1):
        v = 2 * math.log2(x) + delta(x) - x
        assert v < prev, x
        prev = v
    assert abs(3 - delta(3)) < 1e-12 and 1 - delta(1) < 0 and 2 - delta(2) < 0
    assert all(m - delta(m) >= -1e-12 for m in range(3, 10 ** 6 + 1))
    assert all(math.log2(math.log2(n)) + n + 1 <= 2 ** (n - 1) for n in range(4, 2001))
    for m in range(2, 3001):
        k = math.ceil(m / math.log2(m))
        assert 2 ** m <= m ** k, m
        assert k * math.log2(m) <= 2 * m, m
    return "d1(1) = %.4f, d2(4) = %.4f" % (d1(1), d2(4))

random.seed(5)
print("(A) functions h on 3 bits with 1 <= r < 3 checked, k = 2 and 3:", check_A())
print("(B) parity two-rail circuit, depth 2*ceil(log2 m), m = 1..", check_B())
print("(C) arithmetic facts C1 to C5 hold;", check_C())
print("all assertions hold")
