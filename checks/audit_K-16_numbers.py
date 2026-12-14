"""Audit of K-16 (first audit): independent check of the numbers of the page
notes/k/K-16-what-K1-says.md. Own code; it does not import the builder's script.

High-precision arithmetic (mpmath, 80 digits) for every logarithm of a real number;
exact integers where an integer ceiling of log2 of an integer is taken.

 1. Sec. 1, l. 24: "the one-level part [log2 ln C(n,2)], below log b + 0.47".
 2. Sec. 5, l. 81-82: "iterated, the term is < k+1+log b", the term being
    log2 ln|W_k| + 1 (defined on l. 78), |W_k| = C(n,2)^(2^k-1).
 3. Sec. 5 / Annex A l. 136-138: c0 + log2(1/p) = log2(2(n-1)) at t = 2; the
    perfect-hashing bound minus b + ceil(log2 b) is 1 or 2 for 2 <= b <= 64.
 4. Sec. 1, l. 15-16: ceil(log2 2(n-1)) = b+1 and the excess ceil(log2 b) - 1.
 5. Sec. 5, l. 76-78: for K1 iterated, cost of the K-14 sec. 4 protocol minus the
    Khrapchenko bound A (the O(k) part that Lemma 2.2 adds to the union-bound term).
 6. Sec. 3, l. 52-54: (k-1) ceil(log2 b) - 6k - 1 > 0 only for b >= 65 (n > 2^64).
 7. Sec. 1, l. 24: each step of log2 ln|W_k| from k to k+1 is above 1, tends to 1.
 8. Sec. 3 and 5: the two inequalities derived by the builder, as algebra on
    random samples (D >= k t, D - D1 < k log m + 0.472, A <= 2k log m).
"""
import random
from mpmath import mp, mpf, log, ln, ceil, binomial

mp.dps = 80
ok = True

def lg(x):
    return log(x, 2)

def clog2(m):
    return (m - 1).bit_length()  # exact ceil(log2 m), integer m >= 1

LOG2LN2 = lg(ln(2))
print("log2 ln 2 =", mp.nstr(LOG2LN2, 12), "; 1 + log2 ln 2 =", mp.nstr(1 + LOG2LN2, 12))

# 1.
print("Part 1: log2 ln C(n,2) against log2 b + 0.47, n = 2^b")
first_fail = None
for b in range(2, 5001):
    n = 2 ** b
    v = lg(ln(mpf(n) * (n - 1) / 2))
    if not v < lg(b) + mpf("0.47"):
        first_fail = b
        break
print(" least b with log2 ln C(n,2) >= log2 b + 0.47:", first_fail)
for b in (2, 64, 584, 585, 586, 1000, 10**6):
    n = mpf(2) ** b
    v = lg(ln(n * (n - 1) / 2))
    print(f"  b={b}: log2 ln C(n,2) - log2 b = {mp.nstr(v - lg(b), 10)}")
# the bound that holds: log2 ln C(n,2) < log2(2b-1) + log2 ln 2 < log2 b + 1 + log2 ln 2
for b in list(range(2, 200)) + [10**3, 10**6]:
    n = mpf(2) ** b
    v = lg(ln(n * (n - 1) / 2))
    if not v < lg(b) + 1 + LOG2LN2:
        ok = False; print("FAIL 1 bound", b)

# 2.
print("Part 2: term log2 ln|W_k| + 1 against k + 1 + log2 b and k + 2 + log2 b")
fails = []
for b in range(2, 65):
    n = 2 ** b
    lnC = ln(mpf(n) * (n - 1) / 2)
    for k in range(1, 61):
        term = lg((mpf(2) ** k - 1) * lnC) + 1
        if not term < k + 1 + lg(b):
            fails.append((b, k))
        if not term < k + 2 + lg(b):
            ok = False; print("FAIL 2 k+2", b, k)
print(f" pairs (b,k), 2<=b<=64, 1<=k<=60, with term >= k+1+log2 b: {len(fails)} of {63*60}")
print(" least k for b = 3, 4, 8, 16, 64:",
      [min([k for (bb, k) in fails if bb == b], default=None) for b in (3, 4, 8, 16, 64)])
print(" b = 2 among them:", any(bb == 2 for (bb, k) in fails))
for (b, k) in [(3, 2), (8, 1), (8, 3), (16, 10)]:
    n = 2 ** b
    lnC = ln(mpf(n) * (n - 1) / 2)
    term = lg((mpf(2) ** k - 1) * lnC) + 1
    print(f"  b={b}, k={k}: term = {mp.nstr(term, 8)}, k+1+log2 b = {mp.nstr(k + 1 + lg(b), 8)}")
# K-14 sec. 4's own statement: log2 ln|W_k| < k + 1 + log2 b (without the +1)
for b in range(2, 65):
    n = 2 ** b
    lnC = ln(mpf(n) * (n - 1) / 2)
    for k in range(1, 61):
        if not lg((mpf(2) ** k - 1) * lnC) < k + 1 + lg(b):
            ok = False; print("FAIL 2 K-14 form", b, k)
print(" K-14 sec. 4 form log2 ln|W_k| < k+1+log2 b: holds on the whole range")

# 3.
print("Part 3: coins of K-14 sec. 8 at t = 2")
diffs = {}
for b in range(2, 65):
    n = 2 ** b
    r = n // 2
    c0 = clog2(2) + clog2(r)
    # p = t! r^t / n^(falling t) = 2 r^2 / (n (n-1))
    pn, pd = 2 * r * r, n * (n - 1)
    if c0 != b:
        ok = False; print("FAIL 3 c0", b)
    # 2^c0 / p == 2(n-1) exactly
    if 2 ** c0 * pd != 2 * (n - 1) * pn:
        ok = False; print("FAIL 3 cost", b)
    x = ln(binomial(n, 2)) * pd / pn
    e = int(ceil(lg(x)))
    # guard: x must not be a power of two within the precision
    if abs(lg(x) - round(float(lg(x)))) < mpf(10) ** -40:
        ok = False; print("FAIL 3 guard", b)
    ph = c0 + e
    d = ph - (b + clog2(b))
    diffs[b] = d
    if d not in (1, 2):
        ok = False; print("FAIL 3 range", b, d)
print(" perfect-hashing bound minus (b + ceil(log2 b)), b = 2..64:", sorted(set(diffs.values())))
print(" b with difference 1:", [b for b in diffs if diffs[b] == 1])

# 4.
print("Part 4: one level")
for b in range(2, 65):
    n = 2 ** b
    if clog2(2 * (n - 1)) != b + 1:
        ok = False; print("FAIL 4 A", b)
    if (b + clog2(b)) - (b + 1) != clog2(b) - 1:
        ok = False; print("FAIL 4 excess", b)
print(" ceil(log2 2(n-1)) = b+1 and excess ceil(log2 b)-1 for 2<=b<=64: checked")
print(" on at most 16 bits (b<=4): excess", [clog2(b) - 1 for b in (2, 3, 4)])

# 5.
print("Part 5: K1 iterated, (c0 + log2 1/p) of K-14 sec. 4 minus A = ceil(k log2 2(n-1))")
for b in (2, 3, 8, 16):
    n = 2 ** b
    row = []
    for k in (1, 2, 5, 10, 20):
        A = clog2((2 * (n - 1)) ** k)
        cost = k * b + 5 * k + 1
        lnW = (2 ** k - 1) * ln(binomial(n, 2))
        term = lg(lnW) + 1
        row.append((k, cost - A, mp.nstr(term, 5)))
    print(f"  b={b}: (k, cost - A, union-bound term)", row)

# 6.
print("Part 6: (k-1) ceil(log2 b) - 6k - 1 > 0")
least_b = None
for b in range(1, 3000):
    if any((k - 1) * clog2(b) - 6 * k - 1 > 0 for k in range(1, 400)):
        least_b = b; break
print(" least b with some k <= 399:", least_b, "; n > 2^64 iff b >= 65")
if least_b != 65:
    ok = False; print("FAIL 6")

# 7.
print("Part 7: steps log2((2^(k+1)-1)/(2^k-1))")
steps = [lg(mpf(2 ** (k + 1) - 1) / (2 ** k - 1)) for k in range(1, 41)]
if not all(s > 1 for s in steps):
    ok = False; print("FAIL 7")
print(" k=1..5:", [mp.nstr(s, 6) for s in steps[:5]], "; k=40:", mp.nstr(steps[-1], 6),
      "; total log2(2^k-1) < k: ", all(lg(mpf(2) ** k - 1) < k for k in range(1, 200)))

# 8.
print("Part 8: the builder's two inequalities, as algebra on random samples")
rnd = random.Random(16)
for _ in range(50000):
    m = rnd.randint(2, 10 ** 6)
    k = rnd.randint(1, 1000)
    t = mpf(rnd.uniform(0, 200))
    lm = lg(m)
    D = k * t + rnd.uniform(0, 50)
    # D1 >= D - k log m - 0.472 (infimum of the ceiling, K-14 Cor. 3.2)
    D1 = D - k * lm - mpf("0.472") + rnd.uniform(0, 5)
    if not D1 > k * (t - lm - 1):
        ok = False; print("FAIL 8a", m, k, t); break
    A = 2 * k * lm - rnd.uniform(0, 5)  # A <= 2k log m (K-05 Lemma A, unrounded)
    c = D - k * lm - mpf("0.472") + rnd.uniform(1e-9, 5)  # strict in Cor. 3.2
    if not c - A > k * (t - 3 * lm) - mpf("0.472"):
        ok = False; print("FAIL 8b", m, k, t); break
print(" D1 > k(t - log m - 1) and c - A > k(t - 3 log m) - 0.472: no failure in 50000 samples")
# with A rounded to an integer depth bound, ceil(2k log m), the constant may reach -1.472
worst = max(clog2(m ** (2 * k)) - 2 * k * lg(m) for m in range(2, 200) for k in range(1, 20))
print(" largest ceil(2k log2 m) - 2k log2 m, 2<=m<200, k<20:", mp.nstr(worst, 6))

print("ALL OK" if ok else "SOME CHECK FAILED")
