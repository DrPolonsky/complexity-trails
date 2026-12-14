#!/usr/bin/env python3
"""K-28, second builder run (run 364): every rounded numerical constant of
notes/k/K-28-one-bit-obstruction.md, checked in exact arithmetic (integers and
fractions), or with a bound whose direction is proved in the comment beside it.
No floating point is used in any assertion. Run: python3 checks/K-28_constants.py
"""
from fractions import Fraction as Fr
import itertools, sys

def log(*a):
    print(*a); sys.stdout.flush()

# A rigorous upper bound U for ln 2: ln 2 = sum_{k>=1} 1/(k 2^k); the tail after n terms is
# at most sum_{k>n} 1/((n+1) 2^k) = 1/((n+1) 2^n). So S_n < ln 2 <= S_n + 1/((n+1)2^n) = U.
n = 40
S = sum(Fr(1, k * 2 ** k) for k in range(1, n + 1))
U = S + Fr(1, (n + 1) * 2 ** n)
Lo = S
log("0. ln 2 enclosed:", f"{float(Lo):.12f} < ln 2 <= {float(U):.12f} (series, tail bound proved in the comment)")

# ---------------------------------------------------------------- part 1
log("\n1. Section 4, Props 4.6 and 4.7; section 2.2 (K-14 figures)")
# (1/8) log2(4/3) >= 0.05187  <=>  log2(4/3) >= 0.41496  <=>  (4/3)^100000 >= 2^41496
#   <=>  2^(200000-41496) >= 3^100000
lhs = 2 ** (200000 - 41496); rhs = 3 ** 100000
ok1 = lhs >= rhs
log("  (1/8) log2(4/3) >= 0.05187 (rounded down): 2^158504 >= 3^100000:", ok1)
assert ok1
# the first version's constant: (1/8) log2(4/3) >= 0.05188 <=> 2^(200000-41504) >= 3^100000
ok_old = 2 ** (200000 - 41504) >= 3 ** 100000
log("  first version, (1/8) log2(4/3) >= 0.05188: 2^158496 >= 3^100000:", ok_old, "(false, as the audit found: D3)")
assert not ok_old
# run 370 (second audit, N2): the decimal value the note writes, (1/8) log2(4/3) = 0.0518796...,
# by a proved enclosure: ln(4/3) = 2 artanh(1/7) = 2 sum_{j>=0} 7^-(2j+1)/(2j+1); the tail after J terms
# is at most 2 * 7^-(2J+1)/(2J+1) * 1/(1 - 1/49); with Lo <= ln 2 <= U from part 0.
J = 30
L43 = 2 * sum(Fr(1, (2 * j + 1) * 7 ** (2 * j + 1)) for j in range(J))
U43 = L43 + 2 * Fr(1, (2 * J + 1) * 7 ** (2 * J + 1)) * Fr(49, 48)
xlo = L43 / (8 * U); xhi = U43 / (8 * Lo)
ok3 = xlo >= Fr(518796, 10 ** 7) and xhi < Fr(518797, 10 ** 7)
log(f"  (1/8) log2(4/3) enclosed in [{float(xlo):.10f}, {float(xhi):.10f}]: 0.0518796 <= value < 0.0518797: {ok3}")
assert ok3
a = Fr(3, 256) + Fr(1, 64)
log("  3/(128*2) + 1/64 =", a, "<= 0.02735 (rounded up):", a <= Fr(2735, 100000))
assert a == Fr(7, 256) and a <= Fr(2735, 100000)
# for log m >= 2: 3/(128 log m) <= 3/256 (monotone in log m)
r = Fr(5187, 100000) - Fr(2735, 100000)
log("  0.05187 - 0.02735 =", float(r), ">= 0.0245:", r >= Fr(245, 10000))
assert r == Fr(2452, 100000) and r >= Fr(245, 10000)
b = Fr(3, 128) + Fr(1, 32)
log("  Prop 4.7: 3/128 + 1/32 =", b, "< 0.0547 (rounded up):", b < Fr(547, 10000))
assert b == Fr(7, 128) and b < Fr(547, 10000)
c = Fr(1, 8) - Fr(547, 10000)
log("  Prop 4.7: 0.125 - 0.0547 =", float(c), ">= 0.07:", c >= Fr(7, 100))
assert c == Fr(703, 10000) and c >= Fr(7, 100)
# K-14 figures quoted in section 2.2: 1 + log2 ln 2 < 0.472 <=> log2 ln 2 < -0.528
#   <=> ln 2 < 2^(-0.528) <= U^1000 < 2^(-528); it suffices that U^1000 * 2^528 < 1 (U >= ln 2)
ok2 = U ** 1000 * 2 ** 528 < 1
log("  1 + log2 ln 2 < 0.472: U^1000 * 2^528 < 1 with U >= ln 2:", ok2)
assert ok2
log("  2 + 2 log2 ln 2 < 2 - 1.056 = 0.944 < 0.95: follows from the line above:", Fr(2) - Fr(1056, 1000) < Fr(95, 100))
# log2 ln 2 > -0.53 (so the figure 0.472 is not wasteful by more than 0.002): Lo^1000 * 2^530 > 1
log("  and 1 + log2 ln 2 > 0.47: Lo^1000 * 2^530 > 1:", Lo ** 1000 * 2 ** 530 > 1)

# ---------------------------------------------------------------- part 2
log("\n2. Section 4, Prop 4.4: the bound (3/4)^T + 2^-T and the seed's 2 (3/4)^T, T = 2^(m-3)")
for m in range(3, 9):
    T = 2 ** (m - 3)
    v = Fr(3, 4) ** T + Fr(1, 2 ** T)
    w = 2 * Fr(3, 4) ** T
    assert v <= w
    log(f"  m={m}: (3/4)^T+2^-T = {v if T <= 2 else float(v)} (<1: {v < 1}); 2(3/4)^T = {w if T <= 4 else float(w)} (<1: {w < 1})")
assert Fr(3, 4) ** 2 + Fr(1, 4) == Fr(13, 16) and 2 * Fr(3, 4) ** 2 == Fr(9, 8) and 2 * Fr(3, 4) ** 4 < 1
assert Fr(3, 4) + Fr(1, 2) > 1
log("  so (3/4)^T+2^-T < 1 exactly from m=4 on, 2(3/4)^T < 1 exactly from m=5 on (both decrease in T)")

# ---------------------------------------------------------------- part 3
log("\n3. Lemma 4.5: 2(2m^2+2) = 4(m^2+1) <= 8 m^2 for m >= 1 (proof: m^2 >= 1); checked for m <= 10^4")
assert all(4 * (m * m + 1) <= 8 * m * m for m in range(1, 10001))
log("  True")

# ---------------------------------------------------------------- part 4
log("\n4. Props 4.4, 4.7, 4.7': the counts of equations")
for m in range(3, 12):
    T = 2 ** (m - 3)
    U4 = 2 ** (m - 1) - 2 * T            # Prop 4.4: |U| >= 2^(m-1) - 2T
    assert U4 == 2 ** (m - 2) and U4 // 2 == T
    for s, need in [(m - 2, 2 ** (m - 1)), (m - 1, 2 ** (m - 2))]:
        cnt = 2 ** m - 2 * T - 2 ** s
        assert cnt == need, (m, s, cnt)
log("  m=3..11: |U| >= 2^(m-2), rank >= T; s=m-2: 2^(m-1) equations; s=m-1: 2^(m-2) equations: True")

# ---------------------------------------------------------------- part 5
log("\n5. Corollary 3.4 (3): the example at k=1 (h = and2, R = {0,1}, nu = h, rho = id, delta = 1)")
# depth table on 2 variables by full closure (literals and constants at depth 0)
def closure2():
    lit = [0b1010, 0b1100]
    D = {0: 0, 15: 0}
    for t in lit:
        D[t] = 0; D[15 ^ t] = 0
    d = 0
    while True:
        S = [t for t in D if D[t] <= d]
        add = {}
        for x, y in itertools.product(S, S):
            for z in (x & y, x | y):
                if z not in D and z not in add:
                    add[z] = d + 1
        if not add:
            return D
        D.update(add); d += 1
D2 = closure2()
D_and2 = D2[0b1000]; D_id = 0      # rho = id on one bit: a literal, depth 0
B = D_id + 0 + D_and2              # k = 1: B = D(rho) + 0*D(M) + D(nu)
log(f"  D(and2) = {D_and2}, B = {B}; hypothesis B <= kD(h) - (k-1)delta = {D_and2}: {B <= D_and2}; "
    f"conclusion D(nu1<>rho) = {D_and2} <= D(nu1)+D(rho)-delta = {D_and2 + D_id - 1}: {D_and2 <= D_and2 + D_id - 1}")
assert B <= D_and2 and not (D_and2 <= D_and2 + D_id - 1)

# ---------------------------------------------------------------- part 6
log("\n6. Section 5, Prop 5.1: the expected cost of phase 1 is exactly 4 (2 bits a round, rounds geometric with mean 2)")
# sum_{r>=1} 2r 2^-r = 4; partial sums up to R plus the tail sum_{r>R} 2r 2^-r = (2R+4) 2^-R
for R in (10, 50):
    part = sum(Fr(2 * r, 2 ** r) for r in range(1, R + 1))
    assert part + Fr(2 * R + 4, 2 ** R) == 4
log("  partial sum + closed-form tail = 4 exactly (R = 10, 50): True")

# ---------------------------------------------------------------- part 7
log("\n7. Section 2.2: log ln|X| < k log m + log ln 2 when |X| <= 2^(m^k) - 1 (ln is increasing; ln(2^N - 1) < N ln 2)")
log("  algebra only; no rounded constant beyond part 1")

log("\nall constant checks passed")
