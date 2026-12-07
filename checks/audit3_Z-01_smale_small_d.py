"""Third audit of Z-01: small-degree and one-witness checks on Smale 1987 (B-003).

Independent of the second audit's scripts (not read before this one was run). The second
audit's Poly(2) tree branched on Re w and started Newton at 1 or i. This one branches on
Im w and starts at 1+i or 1-i. Floating point: a test, not a proof. The proofs are in the
hand-in ledger/2026-12-07-Z-01-auditor-3.md.

Part A. Poly(1): leaf z = -a0, no branch. Exact.
Part B. Poly(2): one branch node, h = Im w = 2 Re(a1) Im(a1) - 4 Im(a0) (integer
        polynomial in the real input coordinates), w = a1^2 - 4 a0.
        h >= 0: n Newton steps s <- (s^2 + w) / (2 s) from s0 = 1 + i.
        h <  0: the same from s0 = 1 - i.
        Leaf: z1 = (-a1 + s)/2, z2 = (-a1 - s)/2.
        Checked: no s = 0 on the way; the error to the true roots in the matching order.
Part C. One-witness subfamily (z - c)^d: exact Gaussian-rational arithmetic; the leaf
        -a_{d-1}/d returns c exactly; the number of orderings d!/(m_1!...m_r!) is 1
        exactly when r = 1.
"""
import cmath
import random
from fractions import Fraction as Fr
from math import comb, factorial


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield []
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield [p] + rest


def part_a(rng):
    worst = 0.0
    for _ in range(20000):
        a0 = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
        z = -a0
        worst = max(worst, abs(z + a0))  # root of z + a0 is -a0
    return worst


def tree2(a1, a0, n):
    w = a1 * a1 - 4 * a0
    h = 2 * a1.real * a1.imag - 4 * a0.imag  # = Im w
    s = complex(1, 1) if h >= 0 else complex(1, -1)
    for _ in range(n):
        if s == 0:
            raise ZeroDivisionError
        s = (s * s + w) / (2 * s)
    return (-a1 + s) / 2, (-a1 - s) / 2, w


def part_b(rng, n=70):
    inputs = []
    # random inputs in B_2 (K(2) = 2 suffices: roots in the unit disk give |a1|<=2, |a0|<=1)
    for _ in range(150000):
        a1 = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
        a0 = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
        inputs.append((a1, a0))
    # w = 0 (double roots), and w on the axes and near the branch line Im w = 0
    for _ in range(20000):
        a1 = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
        for w in (0j, complex(rng.uniform(-4, 4), 0), complex(0, rng.uniform(-4, 4)),
                  complex(rng.uniform(-4, 4), rng.choice([1e-12, -1e-12, 1e-300, -1e-300]))):
            inputs.append((a1, (a1 * a1 - w) / 4))
    worst = 0.0
    for a1, a0 in inputs:
        z1, z2, w = tree2(a1, a0, n)
        # true roots, both orders; the tree must match one order within the error
        r = cmath.sqrt(w)
        p, q = (-a1 + r) / 2, (-a1 - r) / 2
        e = min(max(abs(z1 - p), abs(z2 - q)), max(abs(z1 - q), abs(z2 - p)))
        worst = max(worst, e)
    return len(inputs), worst


def gauss_mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def part_c(rng):
    checked = 0
    for d in range(1, 13):
        for _ in range(40):
            c = (Fr(rng.randint(-50, 50), 50), Fr(rng.randint(-50, 50), 50))
            # coefficients of (z - c)^d: a_i = C(d, i) (-c)^(d-i)
            mc = (-c[0], -c[1])
            pw = (Fr(1), Fr(0))
            coeffs = {}
            for j in range(0, d + 1):  # pw = (-c)^j
                i = d - j
                coeffs[i] = (comb(d, i) * pw[0], comb(d, i) * pw[1])
                pw = gauss_mul(pw, mc)
            assert coeffs[d] == (1, 0)
            out = (-coeffs[d - 1][0] / d, -coeffs[d - 1][1] / d)
            assert out == c, (d, c, out)
            checked += 1
    for d in range(1, 13):
        for mult in partitions(d):
            n_ord = factorial(d)
            for m in mult:
                n_ord //= factorial(m)
            assert (n_ord == 1) == (len(mult) == 1), (d, mult)
    return checked


def main():
    rng = random.Random(20261207)
    print("Part A, Poly(1), no branch: worst error", part_a(rng))
    n, worst = part_b(rng)
    print("Part B, Poly(2), one branch on Im w, 70 Newton steps: %d inputs, no division by zero, worst error %.3e" % (n, worst))
    print("Part C, (z-c)^d, d=1..12: %d exact checks of -a_(d-1)/d = c; orderings = 1 iff one distinct root: ok" % part_c(rng))


if __name__ == "__main__":
    main()
