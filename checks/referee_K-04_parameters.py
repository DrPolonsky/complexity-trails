#!/usr/bin/env python3
"""Blind referee of notes/k/K-04-composition-form.md: the parameter lemmas P1, P2,
Corollary 1 (depth and size), the two-sided bound of Section 9, and the remarks on
uniformity of P1. Written from the note's text only, without reading any script of the
repository.

Arithmetic: rigorous interval arithmetic (mpmath.iv) with adaptive precision. Logarithms
of powers of 2 are exact. A floor or an inequality is accepted only when the interval
decides it; otherwise the precision is doubled (up to 1 << 16 bits); an undecided case
is reported, never accepted.
"""
import math
import random
import sys
import time
from mpmath import iv
import mpmath

random.seed(1209)
T0 = time.time()
FAILS = []
UNDECIDED = []
PRECS = [128, 512, 2048, 8192, 32768, 65536]


def is_pow2(x):
    return x > 0 and (x & (x - 1)) == 0


class Ctx:
    def __init__(self, N, prec):
        iv.prec = prec
        self.N = N
        self.prec = prec
        self.l = self.log2int(N)
        if is_pow2(N) and is_pow2(N.bit_length() - 1):
            self.lam = iv.mpf(((N.bit_length() - 1).bit_length() - 1))
        else:
            self.lam = iv.log(self.l) / iv.log(2)

    def log2int(self, x):
        if is_pow2(x):
            return iv.mpf(x.bit_length() - 1)
        return iv.log(iv.mpf(x)) / iv.log(2)


def _floor_mpf_tuple(t):
    """exact floor of an mpf given by its raw tuple (sign, man, exp, bc)."""
    sign, man, exp, bc = t
    if man == 0:
        if exp != 0:  # inf or nan
            raise ValueError("special value")
        return 0
    v = -man if sign else man
    return v << exp if exp >= 0 else v >> (-exp)  # >> floors for negative v


def exact_floor_endpoints(v):
    """floors of the two endpoints of an mpmath interval, exactly, from the raw
    endpoints (no conversion through the working precision of mpmath.mp)."""
    a, b = v._mpi_
    return _floor_mpf_tuple(a), _floor_mpf_tuple(b)


def floor_of(N, fn):
    for p in [max(q, 4 * N.bit_length() + 64) for q in PRECS]:
        c = getctx(N, p)
        v = fn(c)
        lo, hi = exact_floor_endpoints(v)
        if lo == hi:
            return lo
    raise RuntimeError(f"floor undecided at N={N}")


_CACHE = {}


def getctx(N, p):
    key = (N, p)
    if key not in _CACHE:
        if len(_CACHE) > 4000:
            _CACHE.clear()
        _CACHE[key] = Ctx(N, p)
    iv.prec = p
    return _CACHE[key]


def holds(N, fn, rel, name, record=True):
    """fn(c) -> (lhs, rhs) intervals or ints; rel in '<=', '<', '>=', '>'."""
    for p in [max(q, 4 * N.bit_length() + 64) for q in PRECS]:
        c = getctx(N, p)
        lhs, rhs = fn(c)
        lhs = iv.mpf(lhs) if not isinstance(lhs, type(iv.mpf(1))) else lhs
        rhs = iv.mpf(rhs) if not isinstance(rhs, type(iv.mpf(1))) else rhs
        d = rhs - lhs
        if rel == '<=':
            r = d >= 0
        elif rel == '<':
            r = d > 0
        elif rel == '>=':
            r = d <= 0
        else:
            r = d < 0
        if r is not None:
            if not r and record:
                FAILS.append((name, N))
            return r
    UNDECIDED.append((name, N))
    return None


def P1(N):
    m = floor_of(N, lambda c: c.l - c.lam)
    k = floor_of(N, lambda c: c.l / c.lam) - 1
    return m, k


def P2(N):
    L = N.bit_length() - 1
    Lam = (L - 1).bit_length() if L >= 1 else 0  # ceil(log2 L)
    m = L - Lam
    k = 0
    if m >= 2:
        while m ** (k + 1) <= 2 ** (L - 1):
            k += 1
    return L, Lam, m, k


def sizeA(m, k):
    return 6 * (2 ** m - 1) * ((m ** k - 1) // (m - 1))


def check_P1(N, report=False):
    m, k = P1(N)
    out = {}
    out['1'] = (m >= 2 and k >= 1)
    if not out['1']:
        FAILS.append(("P1.1", N))
        return m, k, out
    # 2
    out['2a'] = holds(N, lambda c: (2 ** m, iv.mpf(N) / c.l), '<=', 'P1.2a 2^m<=N/l')
    out['2b'] = holds(N, lambda c: (m ** k, iv.mpf(N) / c.l), '<=', 'P1.2b m^k<=N/l')
    # 3
    out['3a'] = holds(N, lambda c: (k * 2 ** m + m ** k, iv.mpf(N) / c.lam + iv.mpf(N) / c.l), '<=', 'P1.3a')
    out['3b'] = holds(N, lambda c: (iv.mpf(N) / c.lam + iv.mpf(N) / c.l, iv.mpf(3) * N / 4), '<=', 'P1.3b')
    out['3int'] = 4 * (k * 2 ** m + m ** k) <= 3 * N
    if not out['3int']:
        FAILS.append(("P1.3 natural", N))
    # 4
    out['4'] = holds(N, lambda c: (k, c.l / c.lam - 2), '>=', 'P1.4')
    # 5
    out['5'] = holds(N, lambda c: (m, c.l - c.lam - 1), '>=', 'P1.5')
    ce = floor_of(N, lambda c: -(c.l - c.lam - 1))
    ce = -ce  # ceil(l - lam - 1)
    out['5c'] = m >= ce
    if not out['5c']:
        FAILS.append(("P1.5 ceil", N))
    # 6 (claimed for N >= 256)
    if m >= 2:
        r6 = holds(N, lambda c: (k * c.log2int(m), c.l - 2 * c.lam - 3), '>=',
                   'P1.6', record=(N >= 256))
        out['6'] = r6
    # Corollary 1 under P1: size <= 3/2 N^2, depth 2km <= l^2
    out['cor_size'] = 2 * sizeA(m, k) <= 3 * N * N
    if not out['cor_size']:
        FAILS.append(("Cor1 size P1", N))
    out['cor_depth'] = holds(N, lambda c: (2 * k * m, c.l * c.l), '<=', 'Cor1 depth P1')
    # Prop 3a: k >= (1 - 2 lam/l) (l/lam)  (same as item 4)
    out['prop3a'] = holds(N, lambda c: (k, (1 - 2 * c.lam / c.l) * (c.l / c.lam)), '>=', 'Prop3a')
    return m, k, out


def check_P2(N):
    L, Lam, m, k = P2(N)
    out = {}
    ok1 = m >= 4 and k >= 1
    if not ok1:
        FAILS.append(("P2.1", N))
        return L, Lam, m, k, out
    # 2 (naturals)
    c2 = [2 ** m * L <= N, m ** k <= 2 ** (L - 1), 2 * 2 ** (L - 1) <= N, 2 * k * 2 ** m <= N,
          k * 2 ** m + m ** k <= N]
    if not all(c2):
        FAILS.append(("P2.2", N, c2))
    # maximality of k
    if not m ** (k + 1) > 2 ** (L - 1):
        FAILS.append(("P2 k max", N))
    # 3: k log m > L-1-log L  (natural form m^k L > 2^(L-1)) ; > l - lam - 2
    holds(N, lambda c: (k * c.log2int(m), (L - 1) - c.log2int(L)), '>', 'P2.3a')
    if not m ** k * L > 2 ** (L - 1):
        FAILS.append(("P2.3a natural", N))
    holds(N, lambda c: ((L - 1) - c.log2int(L), c.l - c.lam - 2), '>', 'P2.3b')
    # 4: k > (L-1)/log L - 1 (natural: L^(k+1) > 2^(L-1)) > (l-2)/lam - 1 ; m >= l - lam - 2
    holds(N, lambda c: (k, iv.mpf(L - 1) / c.log2int(L) - 1), '>', 'P2.4a')
    if not L ** (k + 1) > 2 ** (L - 1):
        FAILS.append(("P2.4a natural", N))
    holds(N, lambda c: (iv.mpf(L - 1) / c.log2int(L) - 1, (c.l - 2) / c.lam - 1), '>', 'P2.4b')
    holds(N, lambda c: (m, c.l - c.lam - 2), '>=', 'P2.4c')
    # Corollary 1 under P2
    if not 2 * sizeA(m, k) <= 3 * N * N:
        FAILS.append(("Cor1 size P2", N))
    if not 2 * k * m <= L * L:
        FAILS.append(("Cor1 depth P2 (L^2)", N))
    # Section 9: l - lam - 2 < k log m <= l
    holds(N, lambda c: (c.l - c.lam - 2, k * c.log2int(m)), '<', 'Sec9 lower')
    holds(N, lambda c: (k * c.log2int(m), c.l), '<=', 'Sec9 upper')
    return L, Lam, m, k, out


# ------------------------------------------------------------------ 1. small N, degeneracy
print("== Below the ranges ==")
for N in range(2, 16):
    try:
        m, k = P1(N)
    except ZeroDivisionError:
        m, k = None, None
    except Exception as e:
        m, k = ("err", str(e)[:30]), None
    L, Lam, m2, k2 = P2(N)
    print(f"N={N}: P1 m={m} k={k}; P2 L={L} Lambda={Lam} m={m2}")
print("P1 for N in [16, 20]:", [(N,) + P1(N) for N in range(16, 21)])
print("P2 for N in [120, 130]:", [(N,) + P2(N)[2:] for N in range(120, 131)])

# P1 item 6 below 256: does it hold?
below6 = []
for N in range(16, 256):
    m, k = P1(N)
    r = holds(N, lambda c: (k * c.log2int(m), c.l - 2 * c.lam - 3), '>=', 'probe', record=False)
    if r is False:
        below6.append(N)
print("P1 item 6 fails below 256 at", len(below6), "values of N, e.g.", below6[:10])

# P2 items for N < 128 (informative)
b2 = []
for N in range(16, 128):
    L, Lam, m, k = P2(N)
    if m < 4 or k < 1 or k * 2 ** m + m ** k > N:
        b2.append((N, m, k, k * 2 ** m + m ** k))
print("P2 items 1-2 fail for N in [16,128) at", len(b2), "values; e.g.", b2[:3], b2[-2:])
sys.stdout.flush()

# ------------------------------------------------------------------ 2. exhaustive range
LIM = 1 << 16
print(f"\n== Exhaustive: P1 for 16 <= N <= {LIM}, P2 for 128 <= N <= {LIM} ==")
t = time.time()
for N in range(16, LIM + 1):
    check_P1(N)
    if N >= 128:
        check_P2(N)
print(f"done in {time.time() - t:.0f} s; failures so far {len(FAILS)}; undecided {len(UNDECIDED)}")
sys.stdout.flush()

# ------------------------------------------------------------------ 3. near powers of 2
print("\n== N = 2^j - 1, 2^j, 2^j + 1 for 17 <= j <= 1100 ==")
t = time.time()
for j in range(17, 1101):
    for N in (2 ** j - 1, 2 ** j, 2 ** j + 1):
        check_P1(N)
        check_P2(N)
print(f"done in {time.time() - t:.0f} s; failures so far {len(FAILS)}; undecided {len(UNDECIDED)}")
sys.stdout.flush()


# ------------------------------------------------------------------ 4. transitions of m1, k1
def exact_transition(pred, approx):
    """smallest N with pred(N) (pred monotone), searched around approx by galloping."""
    a = max(2, approx)
    step = 1
    if pred(a):
        while pred(a - step) if a - step >= 2 else False:
            a -= step
            step *= 2
        lo, hi = max(2, a - step), a
    else:
        while not pred(a + step):
            a += step
            step *= 2
        lo, hi = a, a + step
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


print("\n== Transition points of P1: m1 jumps (l - lam = M) and k1 jumps (l/lam = j) ==")
t = time.time()
cnt = 0
for M in range(3, 700):
    mpmath.mp.prec = 2 * M + 200
    A = mpmath.mpf(2) ** M
    x = A * M
    for _ in range(80):  # Newton for x = 2^M log2 x
        x = x - (x - A * mpmath.log(x, 2)) / (1 - A / (x * mpmath.log(2)))
    approx = int(mpmath.ceil(x))
    N0 = exact_transition(lambda N: floor_of(N, lambda c: c.l - c.lam) >= M, approx)
    assert floor_of(N0 - 1, lambda c: c.l - c.lam) < M <= floor_of(N0, lambda c: c.l - c.lam)
    for N in (N0 - 1, N0, N0 + 1):
        if N >= 16:
            check_P1(N)
            if N >= 128:
                check_P2(N)
            cnt += 1
print(f"m1 transitions for M < 700 done; {cnt} values")
for j in range(3, 110):
    mpmath.mp.prec = 200
    y = mpmath.mpf(j * j)
    for _ in range(80):
        y = j * mpmath.log(y, 2)
    mpmath.mp.prec = 2 * int(y) + 300
    for _ in range(80):  # Newton for y = j log2 y
        y = y - (y - j * mpmath.log(y, 2)) / (1 - j / (y * mpmath.log(2)))
    approx = int(mpmath.ceil(mpmath.mpf(2) ** y))
    N0 = exact_transition(lambda N: floor_of(N, lambda c: c.l / c.lam) >= j, approx)
    assert floor_of(N0 - 1, lambda c: c.l / c.lam) < j <= floor_of(N0, lambda c: c.l / c.lam)
    for N in (N0 - 1, N0, N0 + 1):
        if N >= 16:
            check_P1(N)
            if N >= 128:
                check_P2(N)
            cnt += 1
print(f"{cnt} values; done in {time.time() - t:.0f} s; failures so far {len(FAILS)}; undecided {len(UNDECIDED)}")
sys.stdout.flush()

# ------------------------------------------------------------------ 5. random large N
print("\n== 1500 random N of 8 to 1100 bits ==")
t = time.time()
for _ in range(1500):
    b = random.randint(8, 1100)
    N = random.getrandbits(b) | (1 << (b - 1))
    if N >= 16:
        check_P1(N)
    if N >= 128:
        check_P2(N)
print(f"done in {time.time() - t:.0f} s; failures so far {len(FAILS)}; undecided {len(UNDECIDED)}")

# ------------------------------------------------------------------ 6. remarks of Section 2 on P1
print("\n== Section 2 remark: m1 = max{m : N^(2^m) <= 2^N}, k1+1 = max{j : (log N)^j <= N} ==")
bad = []
for N in range(16, 3001):
    m, k = P1(N)
    mm = 0
    while N ** (2 ** (mm + 1)) <= 2 ** N:
        mm += 1
    jj = 0
    while holds(N, lambda c: (c.l ** (jj + 1), N), '<=', 'probe-j', record=False):
        jj += 1
    if mm != m or jj != k + 1:
        bad.append((N, m, mm, k, jj))
print("mismatches:", bad[:5])
if bad:
    FAILS.append(("Section 2 remark", bad[:3]))

# ------------------------------------------------------------------ 7. the claim about 2^256 - 1
iv.prec = 2000
N = 2 ** 256 - 1
c = Ctx(N, 2000)
v = c.l - c.lam
print("\n2^256-1: l - lam - 248 lies in", mpmath.nstr(mpmath.mpf((v - 248).a.a), 6), mpmath.nstr(mpmath.mpf((v - 248).b.b), 6))

print(f"\nTOTAL failures: {len(FAILS)}; undecided: {len(UNDECIDED)}; time {time.time() - T0:.0f} s")
for f in FAILS[:30]:
    print("FAIL", f)
for u in UNDECIDED[:30]:
    print("UNDECIDED", u)
