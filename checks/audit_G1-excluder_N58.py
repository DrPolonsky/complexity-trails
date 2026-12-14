"""Judge audit of GO-7a to GO-7c (run 362): independent checks of the annex
notes/k/game/G1-excluder-annex-N58.md and of part 4 of notes/k/game/G1-excluder.md.

Written by the auditor, independent of checks/G1-excluder_small.py.
Model: De Morgan formulas (AND, OR of fan-in 2, literals at the leaves, no constants),
depth in gates, as in section 0 of the annex.

Sizes, stated before the run:
 (1) exact closure of depth classes for m = 1, 2, 3 (all functions, at most 256), and for
     m = 4 up to depth 2 (at most 136^2 pairs at the last step);
 (2) to (4) closed-form numbers, m up to 10^5;
 (5) Monte Carlo at m = 8: 4000 random kernels, 1120 subcubes of dimension 4 each
     (numpy array 4000 x 256 booleans, about 1 MB);
 (6) small kernels of the test set, m <= 7, all subcubes enumerated.
"""
import itertools, math
from fractions import Fraction

log2 = math.log2


def T(d, m):
    return 2 ** d * (3 + log2(m)) + 2 * m


# ---------- (1) counts of functions of depth <= d, against (1/2)(4m)^(2^d) -----------
def closure(m, dmax):
    full = (1 << (1 << m)) - 1
    def var(i):
        return sum(1 << x for x in range(1 << m) if (x >> i) & 1)
    lits = set()
    for i in range(m):
        lits.add(var(i)); lits.add(full ^ var(i))
    levels = [set(lits)]
    cur = set(lits)
    for d in range(1, dmax + 1):
        lst = list(cur)
        nxt = set(cur)
        for a in lst:
            for b in lst:
                nxt.add(a & b); nxt.add(a | b)
        levels.append(nxt)
        if len(nxt) == len(cur):
            break
        cur = nxt
    return levels, full

print("(1) number of functions with D <= d, and the bound (1/2)(4m)^(2^d) of Lemma A.1(i)")
for m, dmax in ((1, 6), (2, 6), (3, 6), (4, 2)):
    levels, full = closure(m, dmax)
    for d, L in enumerate(levels):
        bound = Fraction(1, 2) * (4 * m) ** (2 ** d)
        assert len(L) <= bound
        # largest number of inputs accepted by a function of depth <= d (relevant for h = 1)
        acc = max(bin(f).count("1") for f in L)
        print(f"    m={m} d={d}: {len(L)} functions <= {bound}; max accepted {acc}; T_d = {T(d, m):.3f}")

# ---------- (2) the sum of Lemma A.1(iv) and the constants of Remark A.9 ----------------
s = Fraction(0)
for d in range(0, 7):
    s += Fraction(1, 2 ** (2 ** d))
tail = Fraction(2, 2 ** (2 ** 7))  # sum over d >= 7 is below 2 * 2^(-128)
print(f"(2) sum_(d>=0) 2^(-2^d) in [{float(s):.10f}, {float(s + tail):.10f}]; < 0.8165: {s + tail < Fraction(8165, 10000)}")
assert s + tail < Fraction(8165, 10000)
print(f"    Lemma A.1: 2 * (1/2) * sum = {float(s + tail):.6f} < 0.82: {s + tail < Fraction(82, 100)}")
a9 = 0.5 * float(s + tail) * math.pi ** 2 / 6
print(f"    Remark A.9: (1/2) * sum * pi^2/6 = {a9:.6f} < 0.68: {a9 < 0.68}; doubled {2 * a9:.6f} < 1.35: {2 * a9 < 1.35}")
assert a9 < 0.68 and 2 * a9 < 1.35
# the exponent of Remark A.9: log2[(1/2)(4m)^(2^d) 2^(-T(d,s)) (s+1) 2^(ms)] = -1 - 2^d - 2m - 2 log(s+1)
for m in (2, 5, 17):
    for d in (0, 3):
        for s_ in (0, 1, 9):
            Tds = 2 ** d * (3 + log2(m)) + s_ * m + 3 * log2(s_ + 1) + 2 * m
            e = -1 + 2 ** d * log2(4 * m) - Tds + log2(s_ + 1) + m * s_
            assert abs(e - (-1 - 2 ** d - 2 * m - 2 * log2(s_ + 1))) < 1e-9
print("    exponent of Remark A.9 checked at 18 points")

# the seed's count of formulas, F_0 = 2m, F_d = 2m + 2 F_(d-1)^2 <= (8m)^(2^d) / 4
for m in range(1, 11):
    F = 2 * m
    for d in range(1, 6):
        F = 2 * m + 2 * F * F
        assert 4 * F <= (8 * m) ** (2 ** d)
print("(2) seed's count F_d <= (8m)^(2^d)/4: checked for 1 <= m <= 10, 1 <= d <= 5")

# ---------- (3) the counterexample to the seed's claim 2: constant h ---------------------
print("(3) constant h = 1: does it meet (G1), and is #G >= 4m possible (#G <= 2^m)?")
for m in range(2, 9):
    # for h = 1 every function lies below h; the largest acceptance at depth d is
    # 2^(m-1) at d = 0 (a literal) and 2^m at d >= 1 (the constant 1 = z or not z)
    g1 = (2 ** (m - 1) < T(0, m)) and all(2 ** m < T(d, m) for d in range(1, m + 2))
    print(f"    m={m}: meets (G1): {g1}; 2^m >= 4m: {2 ** m >= 4 * m}; bound log(2^m) - loglog m - 3 = {m - log2(log2(m)) - 3:.3f}")
# and h = 1 at m = 4: the bound is 0 and the empty game costs 0, so 'cost > 0' fails

# ---------- (4) numbers used in the proofs ------------------------------------------------
# A.4: 1 + log(3 + log m) <= loglog m + 3  iff  m >= 2
assert all(1 + log2(3 + log2(m)) <= log2(log2(m)) + 3 + 1e-12 for m in range(2, 100001))
# A.5: log(m - ceil log m) >= log m - loglog m - 1 for all m >= 2; seed's log m - 1 fails only at 3, 5
ok = all(m - math.ceil(log2(m)) >= m / (2 * log2(m)) - 1e-12 for m in range(2, 100001))
bad = [m for m in range(2, 100001) if m - math.ceil(log2(m)) < m / 2]
print(f"(4) A.5 second inequality for 2<=m<=1e5: {ok}; seed's 'log m - 1' fails at m in {bad}")
assert ok and bad == [3, 5]
# A.5 for small m by hand values
print("    A.5 values m=2..7:", [(m, m - math.ceil(log2(m)), round(m / (2 * log2(m)), 3)) for m in range(2, 8)])
# A.7: log(1 - 1/m) >= -2/m for m >= 2
assert all(log2(1 - 1 / m) >= -2 / m for m in range(2, 100001))
# A.8: #h^-1(b) >= 2^(m-1)(1-1/m) >= 4m from m = 6 on, not at m = 5
print("(4) A.8: 2^(m-1)(1-1/m) >= 4m:", [(m, 2 ** (m - 1) * (1 - 1 / m) >= 4 * m) for m in range(2, 10)])
# A.8 exact form: m - loglog m - 4 - a/N - 2/m >= D - ceil log m - loglog m - 4 - 2/m when a/N <= 1 and D <= m - 1 + ceil log m
for m in range(2, 2000):
    D = m - 1 + math.ceil(log2(m))
    lhs = m - log2(log2(m)) - 4 - 1 - 2 / m
    rhs = D - math.ceil(log2(m)) - log2(log2(m)) - 4 - 2 / m
    assert lhs >= rhs - 1e-9
print("(4) exact form after A.8 checked for 2 <= m < 2000")
# Lemma A.2 numbers (D5 of the sheet's script)
for m in (8, 16, 32):
    print(f"(4) A.2 bound at m={m}: {0.82 * 2 ** (-2 * m) + 2 * 0.75 ** m + m * m * 2.0 ** (-m):.4e}")
# the subcube count of A.2: sum_k C(m,k) 2^(m-k) = 3^m, and 2^kappa >= 2m
for m in range(2, 64):
    kap = math.ceil(log2(m)) + 1
    assert kap <= m and math.comb(m, kap) * 2 ** (m - kap) <= 3 ** m and 2 ** kap >= 2 * m
print("(4) A.2: kappa <= m, C(m,kappa)2^(m-kappa) <= 3^m, 2^kappa >= 2m for 2 <= m < 64")
# T1 of part 4: parity fails (G1) once 2^(m-1) >= T(2 ceil log m, m); and the sheet's weaker form
first_ok = [m for m in range(2, 200) if 2 ** (m - 1) >= T(2 * math.ceil(log2(m)), m)]
weak_ok = [m for m in range(2, 200) if 2 ** (m - 1) > 4 * m * m * (3 + log2(m)) + 2 * m]
print(f"(4) T1: parity fails (G1) via phi = parity at m in {first_ok[:12]}...; sheet's inequality 2^(m-1) > 4m^2(3+log m)+2m from m = {weak_ok[0]} (all m up to 199: {weak_ok == list(range(weak_ok[0], 200))})")

# ---------- (5) Monte Carlo for Lemma A.2 at m = 8 ---------------------------------------
import random
rng = random.Random(362)
m = 8; n = 1 << m; kap = math.ceil(log2(m)) + 1
cubes = []
for free in itertools.combinations(range(m), kap):
    fixed = [i for i in range(m) if i not in free]
    for vals in range(1 << len(fixed)):
        base = 0
        for j, i in enumerate(fixed):
            if (vals >> j) & 1:
                base |= 1 << i
        pts = []
        for sub in range(1 << kap):
            x = base
            for j, i in enumerate(free):
                if (sub >> j) & 1:
                    x |= 1 << i
            pts.append(x)
        cubes.append(sum(1 << p for p in pts))
S = 4000
f2 = f3 = 0
thr = 2 ** (m - 1) * (1 - 1 / m)
for _ in range(S):
    h = rng.getrandbits(n)
    if any((h & c) == 0 or (h & c) == c for c in cubes):
        f2 += 1
    o = bin(h).count("1")
    if o < thr or (n - o) < thr:
        f3 += 1
print(f"(5) m=8, {S} random h, {len(cubes)} subcubes of dim {kap}: fail (G2) {f2 / S:.4f} (bound {2 * 0.75 ** m:.4f}); fail (G3) {f3 / S:.4f} (bound {m * m * 2.0 ** (-m):.4f})")

# ---------- (6) the test set: small kernels against (G1), (G2), (G3) ---------------------
def tt(fun, m):
    return [fun([(x >> i) & 1 for i in range(m)]) for x in range(1 << m)]

def g2_holds(t, m):
    kap = math.ceil(log2(m)) + 1
    if kap > m:
        return True
    for free in itertools.combinations(range(m), kap):
        fixed = [i for i in range(m) if i not in free]
        for vals in itertools.product([0, 1], repeat=len(fixed)):
            seen = set()
            for sub in itertools.product([0, 1], repeat=kap):
                x = 0
                for i, v in zip(fixed, vals):
                    x |= v << i
                for i, v in zip(free, sub):
                    x |= v << i
                seen.add(t[x])
            if len(seen) == 1:
                return False
    return True

def g3_holds(t, m):
    o = sum(t); thr = 2 ** (m - 1) * (1 - 1 / m)
    return o >= thr and (len(t) - o) >= thr

print("(6) test set: (G2), (G3); (G1) is empty for m <= 3 since T_0 > 2^m:", [(m, T(0, m) > 2 ** m) for m in (2, 3, 4)])
for m in range(2, 8):
    a = tt(lambda b: int(all(b)), m)
    print(f"    AND_{m}: (G2) {g2_holds(a, m)}, (G3) {g3_holds(a, m)}")
for nn in range(2, 8):
    t2 = tt(lambda b: int(sum(b) >= 2), nn)
    print(f"    T_2^{nn}: (G2) {g2_holds(t2, nn)}, (G3) {g3_holds(t2, nn)}")
maj = tt(lambda b: int(sum(b) >= 2), 3)
print(f"    maj_3: (G2) {g2_holds(maj, 3)}, (G3) {g3_holds(maj, 3)}; (G1) empty at m=3 -> maj_3 in G_3")
# T_2^5 and (G1) at m = 5: below h = T_2^5 a function of depth <= 1 accepts at most 8 (z_i and z_j)
print(f"    m=5: T_0={T(0,5):.2f}, T_1={T(1,5):.2f}, T_2={T(2,5):.2f}")
print("done")
