"""K-05: the oracle depth k*ceil(log m) of h^{<>k} against log N, for the parameters P2 of K-04.

P2 (K-04, Section 1.4): N >= 128, L = floor(log2 N), Lam = ceil(log2 L), m = L - Lam,
k = max{ j >= 0 : m^j <= 2^(L-1) }.  w = ceil(log2 m).
Checks, in exact integers:
  (1) m >= 4, k >= 1, m^k <= 2^(L-1)                       (K-04 Lemma P2, items 1, 2)
  (2) 2^(k*w) > N happens (N8's "k w = log(m^k) <= log N" fails), first N and count
  (3) k*w <= (L-1) + k  and  k <= (L-1)/log2 m, i.e. m^k <= 2^(L-1)   (Lemma O3 (b))
  (4) k*w < (1 + 1/log2 m) * log2 N, checked as k*w*log2(m) < (log2 m + 1) * log2 N with a
      margin; floats are used only here, and the margin is printed.
  (5) (added in builder run 2) whether m <= floor(log2(m^k)), i.e. whether a gate of fan-in m
      is allowed, with the fan-in bound l(n) = floor(log2 n) of N8, for the function h^{<>k} on
      n = m^k bits (Lemma M of the note); exact integers: m <= floor(log2(m^k)) iff 2^m <= m^k.
Range: every N in [128, 2^20], and N = 2^j - 1, 2^j, 2^j + 1 for 8 <= j <= 400.
Builder run 2: each N is checked once (the two ranges overlap; run 1 counted 6 values of (2)
twice), and the counts and the largest ratio are reported for each part of the range.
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

first_fail, min_margin = None, float("inf")
stats = {}   # part -> [count, fails, worst_ratio, N_of_worst, covered]
def check(N, part):
    global first_fail, min_margin
    st = stats.setdefault(part, [0, 0, 0.0, None, 0])
    L, Lam, m, k = p2(N)
    assert m >= 4 and k >= 1 and m ** k <= 2 ** (L - 1), N
    w = ceil_log2(m)
    assert 2 ** (w - 1) < m <= 2 ** w
    kw = k * w
    if 2 ** kw > N:                        # k w > log2 N, exactly
        st[1] += 1
        if first_fail is None:
            first_fail = (N, L, m, k, w, kw)
    assert kw <= (L - 1) + k               # since w < log2 m + 1 and k log2 m <= L - 1
    lm = math.log2(m)
    lhs = kw * lm
    rhs = (lm + 1) * math.log2(N)
    margin = rhs - lhs
    assert margin > 1e-9, (N, margin)
    min_margin = min(min_margin, margin)
    r = kw / math.log2(N)
    if r > st[2]:
        st[2], st[3] = r, N
    if 2 ** m <= m ** k:                   # m <= floor(log2(m^k)), exactly
        st[4] += 1
    st[0] += 1

for N in range(128, 2 ** 20 + 1):
    check(N, "[128, 2^20]")
extra = sorted({N for j in range(8, 401) for N in (2 ** j - 1, 2 ** j, 2 ** j + 1)
                if N > 2 ** 20})
for N in extra:
    check(N, "2^j-1, 2^j, 2^j+1 above 2^20 (j <= 400)")
tot = [0, 0, 0]
for part, st in stats.items():
    print("part %s: values of N checked %d; N with k*ceil(log m) > log2 N: %d; "
          "largest k*ceil(log m)/log2 N: %.4f at N = 2^%.3f; "
          "N with m <= floor(log2 m^k): %d" % (part, st[0], st[1], st[2], math.log2(st[3]), st[4]))
    tot[0] += st[0]; tot[1] += st[1]; tot[2] += st[4]
print("all parts, distinct N: values checked %d; N with k*ceil(log m) > log2 N: %d; "
      "N with m <= floor(log2 m^k): %d" % tuple(tot))
print("first N with k*ceil(log m) > log2 N (N, L, m, k, w, k*w):", first_fail)
print("smallest margin in (4): %.4f" % min_margin)
# a table of the first few L
for L in range(7, 21):
    N = 2 ** L
    L_, Lam, m, k = p2(N)
    w = ceil_log2(m)
    print("L=%2d m=%2d k=%d w=%d k*w=%2d log2 N=%d k*log2 m=%.2f m<=floor(log2 m^k): %s"
          % (L, m, k, w, k * w, L, k * math.log2(m), 2 ** m <= m ** k))
print("all assertions hold")
