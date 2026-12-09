"""K-05: the oracle depth k*ceil(log m) of h^{<>k} against log N, for the parameters P2 of K-04.

P2 (K-04, Section 1.4): N >= 128, L = floor(log2 N), Lam = ceil(log2 L), m = L - Lam,
k = max{ j >= 0 : m^j <= 2^(L-1) }.  w = ceil(log2 m).
Checks, in exact integers:
  (1) m >= 4, k >= 1, m^k <= 2^(L-1)                       (K-04 Lemma P2, items 1, 2)
  (2) 2^(k*w) > N happens (N8's "k w = log(m^k) <= log N" fails), first N and count
  (3) k*w <= (L-1) + k  and  k <= (L-1)/log2 m, i.e. m^k <= 2^(L-1)   (Lemma O3 (b))
  (4) k*w < (1 + 1/log2 m) * log2 N, checked as k*w*log2(m) < (log2 m + 1) * log2 N with a
      margin; floats are used only here, and the margin is printed.
Range: every N in [128, 2^20], and N = 2^j - 1, 2^j, 2^j + 1 for 8 <= j <= 400.
"""
import math

def p2(N):
    L = N.bit_length() - 1                 # floor(log2 N)
    Lam = (L - 1).bit_length()             # ceil(log2 L) for L >= 1
    m = L - Lam
    k, p = 0, 1
    while p * m <= 2 ** (L - 1):
        p *= m
        k += 1
    return L, Lam, m, k

def ceil_log2(x):
    return (x - 1).bit_length()

first_fail, fails, worst_ratio, min_margin, count = None, 0, 0.0, float("inf"), 0
def check(N):
    global first_fail, fails, worst_ratio, min_margin, count
    L, Lam, m, k = p2(N)
    assert m >= 4 and k >= 1 and m ** k <= 2 ** (L - 1), N
    w = ceil_log2(m)
    assert 2 ** (w - 1) < m <= 2 ** w
    kw = k * w
    if 2 ** kw > N:                        # k w > log2 N, exactly
        fails += 1
        if first_fail is None:
            first_fail = (N, L, m, k, w, kw)
    assert kw <= (L - 1) + k               # since w < log2 m + 1 and k log2 m <= L - 1
    lm = math.log2(m)
    lhs = kw * lm
    rhs = (lm + 1) * math.log2(N)
    margin = rhs - lhs
    assert margin > 1e-9, (N, margin)
    min_margin = min(min_margin, margin)
    worst_ratio = max(worst_ratio, kw / math.log2(N))
    count += 1

for N in range(128, 2 ** 20 + 1):
    check(N)
for j in range(8, 401):
    for N in (2 ** j - 1, 2 ** j, 2 ** j + 1):
        if N >= 128:
            check(N)
print("values of N checked:", count)
print("N with k*ceil(log m) > log2 N:", fails)
print("first such N (N, L, m, k, w, k*w):", first_fail)
print("largest k*ceil(log m)/log2 N seen: %.4f" % worst_ratio)
print("smallest margin in (4): %.4f" % min_margin)
# a table of the first few L
for L in range(7, 21):
    N = 2 ** L
    L_, Lam, m, k = p2(N)
    w = ceil_log2(m)
    print("L=%2d m=%2d k=%d w=%d k*w=%2d log2 N=%d k*log2 m=%.2f" % (L, m, k, w, k * w, L, k * math.log2(m)))
print("all assertions hold")
