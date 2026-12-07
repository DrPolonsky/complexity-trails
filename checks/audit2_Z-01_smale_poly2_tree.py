"""Second audit of Z-01, B-003: a computation tree for Poly(2) with one branch node.

The first audit argued by Stone-Weierstrass. This is an explicit tree in Smale's model
(J. Complexity 3 (1987), pp. 82-83): root and computation nodes apply rational maps with
integer coefficients, one branch node tests h(x) < 0 with h = Re(a_1^2 - 4 a_0), and each
leaf applies a rational map. Input f = z^2 + a_1 z + a_0, w = a_1^2 - 4 a_0.

  branch: Re(w) < 0 ?
    true  leaf: s_0 = i, s_{j+1} = (s_j^2 + w) / (2 s_j), j < n;  output ((-a_1 + s_n)/2, (-a_1 - s_n)/2)
    false leaf: s_0 = 1, the same iteration.

Newton's map for z^2 - w keeps each of the two open half-planes {Re(z / r) > 0}, r a root of
z^2 = w, so s_j never vanishes when w != 0; for w = 0 it gives s_j = 2^{-j}. s_0 = 1 lies on
a dividing line only for w < 0 real, s_0 = i only for w > 0 real; neither occurs in its
piece. The iterates are rational maps of (Re a, Im a) with integer coefficients.

Test: usable inputs B_K with K = 2 (every monic quadratic with roots in the unit disk has
|a_1| <= 2, |a_0| <= 1). Random and grid inputs, including w = 0 and w on both axes. For
each input: no division by zero, and the output matches the roots in some order to within
eps. This is a numerical test in floating point, not a proof; the proof is the argument
above together with uniform convergence of the iteration on the compact pieces.
"""
import cmath
import random

N_STEPS = 80
EPS = 1e-6


def tree(a1, a0):
    w = a1 * a1 - 4 * a0
    s = 1j if w.real < 0 else 1 + 0j
    for _ in range(N_STEPS):
        if s == 0:
            raise ZeroDivisionError
        s = (s * s + w) / (2 * s)
    return ((-a1 + s) / 2, (-a1 - s) / 2)


def roots(a1, a0):
    r = cmath.sqrt(a1 * a1 - 4 * a0)
    return ((-a1 + r) / 2, (-a1 - r) / 2)


def err(out, true):
    o1, o2 = out
    t1, t2 = true
    return min(max(abs(o1 - t1), abs(o2 - t2)), max(abs(o1 - t2), abs(o2 - t1)))


def rand_disk(R):
    while True:
        z = complex(random.uniform(-R, R), random.uniform(-R, R))
        if abs(z) <= R:
            return z


def main():
    random.seed(1987)
    K = 2.0
    inputs = []
    for _ in range(200000):
        inputs.append((rand_disk(K), rand_disk(K)))
    # w = 0 and w on the axes, near the branch boundary
    for t in [0.0, 1e-12, 1e-6, 1e-3, 0.5, 1.0, 3.0]:
        for a1 in [0j, 1 + 0j, 1j, 0.3 - 0.7j]:
            for w in [complex(t, 0), complex(-t, 0), complex(0, t), complex(0, -t),
                      complex(1e-15, t), complex(-1e-15, t)]:
                a0 = (a1 * a1 - w) / 4
                if abs(a0) <= K:
                    inputs.append((a1, a0))
    worst = 0.0
    divz = 0
    for a1, a0 in inputs:
        try:
            e = err(tree(a1, a0), roots(a1, a0))
        except ZeroDivisionError:
            divz += 1
            continue
        worst = max(worst, e)
    print(f"inputs tested: {len(inputs)}; division by zero: {divz}")
    print(f"worst error over all inputs, best matching of the two roots: {worst:.3e}")
    print(f"all within eps = {EPS}: {worst < EPS}")
    print("branch nodes in the tree: 1")


if __name__ == "__main__":
    main()
