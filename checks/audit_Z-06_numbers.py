"""Audit Z-06: independent checks of the numbers used in notes/z/Z-06-unrestricted-bridges.md.

Written by the auditor, not derived from the scout's code. No network. Run:
    python3 -I checks/audit_Z-06_numbers.py

1. Li-Yang LP (ECCC TR21-023, Thm 4.1 p. 18, proof of Thm 1.1 p. 19): exact vertex
   enumeration over the rationals; optimum and optimal point.
2. The non-asymptotic form: Thm 3.9 (first clause, p. 15) + Thm 4.1 (p. 18) + Cor 3.8
   (p. 15) with the LP values give |C| >= 3.1 n - c_d d - c_0 for a circuit computing an
   affine disperser for dimension d, for every d. Compute c_d, c_0 (with Cor 3.8's 5d/2 and
   with Thm 3.9's printed d), and the largest eps with linear dimension d = eps n above 3n.
3. 2cos(pi/7): root of c^3 - c^2 - 2c + 1 (Williams TR07-036 Thm 1.2, 7.3; Buss-Williams).
4. Bresler-Huang kappa* = min iota(beta), iota(beta) = beta / (1 - beta e^{-(beta-1)})
   (arXiv 2106.02129v3, p. 5), and beta* solving beta^2 e^{-(beta-1)} = 1.
5. Tseitin: number of solutions of the parity system on a connected graph, odd and even
   charge, by brute force (B-033, unique-witness test, part (a)).
"""
from fractions import Fraction as F
from itertools import combinations, product
import math

print("== 1. Li-Yang LP, exact ==")
# Variables x = (a, q, m) with a = alpha_phi, q = alpha_Q, m = delta - alpha_I.
# Objective: delta - alpha_phi/2 - alpha_I = m - a/2.
# The term alpha_I/3 in the min is met by taking alpha_I >= 3m (alpha_I has no other role
# in the objective after the substitution), so it is dropped and alpha_I := 3m at the end.
# Constraints written as  c . x <= rhs.
cons = [
    ((F(2), F(-1), F(1)), F(2)),      # m <= 2 - 2a + q
    ((F(4), F(0), F(1)), F(4)),       # m <= 4 - 4a
    ((F(-1), F(0), F(1)), F(3)),      # m <= 3 + a
    ((F(0), F(1), F(1)), F(5)),       # m <= 5 - q
    ((F(2), F(-1), F(2)), F(5)),      # 2m <= 5 - 2a + q
    ((F(-1), F(0), F(0)), F(0)),      # a >= 0
    ((F(1), F(0), F(0)), F(1, 2)),    # a <= 1/2
    ((F(0), F(-1), F(0)), F(0)),      # q >= 0
]


def solve3(rows):
    # Cramer's rule over the rationals.
    A = [list(r[0]) for r in rows]
    b = [r[1] for r in rows]

    def det(M):
        return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
                - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    D = det(A)
    if D == 0:
        return None
    sol = []
    for j in range(3):
        M = [row[:] for row in A]
        for i in range(3):
            M[i][j] = b[i]
        sol.append(det(M) / D)
    return sol


best = None
for trip in combinations(cons, 3):
    s = solve3(trip)
    if s is None:
        continue
    if all(sum(c * x for c, x in zip(cc, s)) <= r for cc, r in cons):
        val = s[2] - s[0] / 2
        if best is None or val > best[0]:
            best = (val, s)
# boundedness: m <= 4 - 4a <= 4 and a >= 0, so the objective is bounded by 4.
val, (a, q, m) = best
print(f"optimum m - a/2 = {val} = {float(val)}; a = {a}, q = {q}, m = {m}; alpha_I = 3m = {3*m}; delta = alpha_I + m = {4*m}")
print("source values: alpha_phi=0.2, alpha_I=9.6, alpha_Q=1.8, delta=12.8, bound 3.1")
src = (F(1, 5), F(9, 5), F(16, 5))
terms = [F(48, 5) / 3, 2 - 2 * src[0] + src[1], 4 - 4 * src[0], 3 + src[0], 5 - src[1], (5 - 2 * src[0] + src[1]) / 2]
print("the six terms of the min at the source values:", [str(t) for t in terms], "min =", min(terms))
print("objective at source values:", F(64, 5) - src[0] / 2 - F(48, 5))
assert val == F(31, 10)

print()
print("== 2. Non-asymptotic form of Li-Yang (derived here from Thms 3.9, 4.1 and Cor 3.8) ==")
delta, aI, aphi = F(64, 5), F(48, 5), F(1, 5)
# |C| >= delta (n - 2d - 2) - aI n - aphi (n/2 + k d), k = 5/2 (Cor 3.8) or k = 1 (Thm 3.9 as printed)
for k, lab in ((F(5, 2), "Cor 3.8: Phi <= n/2 + 5d/2"), (F(1), "Thm 3.9 as printed: n/2 + d")):
    cn = delta - aI - aphi / 2
    cd = 2 * delta + aphi * k
    c0 = 2 * delta
    print(f"{lab}: |C| >= {cn} n - {cd} d - {c0}   (= {float(cn)} n - {float(cd)} d - {float(c0)})")
    eps_max = (cn - 3) / cd
    print(f"   bound exceeds 3n for large n whenever d <= eps n with eps < {eps_max} = {float(eps_max):.6f}")
    for eps in (F(1, 300), F(1, 1000)):
        print(f"   eps = {eps}: coefficient of n = {cn - cd*eps} = {float(cn - cd*eps):.4f}")
print("Contrapositive: a B2 circuit of size < 3.1n - 26.1d - 25.6 computes a function that is")
print("constant on some affine subspace of dimension d; d may be linear in n (e.g. n/300 at size < 3.013n - 25.6).")

print()
print("== 3. 2cos(pi/7) ==")
r = 2 * math.cos(math.pi / 7)
p = lambda c: c ** 3 - c ** 2 - 2 * c + 1
print(f"2cos(pi/7) = {r:.10f}; p(r) = {p(r):.3e}")
other = sorted([2 * math.cos(3 * math.pi / 7), 2 * math.cos(5 * math.pi / 7)])
print("other roots 2cos(3pi/7), 2cos(5pi/7):", [f"{x:.6f}" for x in other], "p there:", [f"{p(x):.1e}" for x in other])
grid = [1 + i / 10000 for i in range(10001)]
neg = [c for c in grid if p(c) < 0]
print(f"on [1,2] (step 1e-4): p<0 exactly for c in [{min(neg):.4f}, {max(neg):.4f}]")
assert abs(p(r)) < 1e-12 and abs(max(neg) - r) < 2e-4
# Williams' Theorem 11.1 sequence d_0 = 2, d_k = 1 + d_{k-1}/c converges to c/(c-1) for c < 2
for c in (1.5, 1.8):
    d = 2.0
    for _ in range(200):
        d = 1 + d / c
    print(f"c={c}: d_k -> {d:.6f}, c/(c-1) = {c/(c-1):.6f}")

print()
print("== 4. Bresler-Huang kappa* ==")
iota = lambda b: b / (1 - b * math.exp(-(b - 1)))
lo, hi = 1.0001, 50.0
for _ in range(300):  # ternary search on a strictly convex function
    m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
    if iota(m1) < iota(m2):
        hi = m2
    else:
        lo = m1
bstar = (lo + hi) / 2
print(f"argmin beta* = {bstar:.6f}, kappa* = iota(beta*) = {iota(bstar):.6f}")
g = lambda b: b * b * math.exp(-(b - 1)) - 1
lo, hi = 2.0, 10.0
for _ in range(200):
    mid = (lo + hi) / 2
    if g(lo) * g(mid) <= 0:
        hi = mid
    else:
        lo = mid
print(f"root of beta^2 e^-(beta-1) = 1 in (1, inf): {lo:.6f}")

print()
print("== 5. Tseitin parity systems: solution counts by brute force ==")


def count(V, E, charge):
    n = 0
    for x in product((0, 1), repeat=len(E)):
        ok = True
        for v in V:
            s = sum(x[i] for i, (a_, b_) in enumerate(E) if v in (a_, b_)) % 2
            if s != charge[v]:
                ok = False
                break
        n += ok
    return n


graphs = {
    "K4": (range(4), [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
    "cycle C5": (range(5), [(i, (i + 1) % 5) for i in range(5)]),
    "prism (3-regular, 6 v)": (range(6), [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
    "path P4": (range(4), [(0, 1), (1, 2), (2, 3)]),
}
for name, (V, E) in graphs.items():
    V = list(V)
    even = {v: 0 for v in V}
    odd = {v: (1 if v == 0 else 0) for v in V}
    ce, co = count(V, E, even), count(V, E, odd)
    pred = 2 ** (len(E) - len(V) + 1)
    print(f"{name}: |V|={len(V)} |E|={len(E)}: even charge {ce} (2^(|E|-|V|+1) = {pred}), odd charge {co}")
    assert ce == pred and co == 0
print("ALL CHECKS PASSED")
