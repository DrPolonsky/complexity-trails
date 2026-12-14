"""Second audit of K-06: independent checks of the arithmetic the note uses.

1. Derivation "Cor. M does not reach k=2" (note, part 4; Annex B):
   m > floor(log2(m^2)) iff m >= 5, exact integers, 2 <= m < 10^6.
2. Derivation "no H(t) with t > log n + 6" from K-12 Theorem 27 (note, part 7):
   with n = 2^b, bound(k) = k*b + 6k + ceil(log2 b) + 1. For every b <= 10^4:
   (i) t = b+6 satisfies k*t <= bound(k) for all k (checked k <= 2000);
   (ii) t = b+7 fails at k = ceil(log2 b) + 2.
3. P2 parameters (note, part 3.1): L = floor(log2 N), m = L - ceil(log2 L),
   k = max{j : m^j <= 2^(L-1)}; for N in [128, 2^15) and N = 2^j - 1, 2^j, 2^j + 1
   (15 <= j < 300): n(m,k) = k 2^m + m^k <= N; Claim D1 (a)
   2 k log m > 2 log N - 2 log log N - 4; Lemma O3 (b) k ceil(log m) < (1 + 1/log m) log N;
   and the instance N = 256 of Lemma O3 (c): L=8, m=5, k=3, k ceil(log m) = 9 > 8.
Floating point is used only for the logarithms of item 3, with a margin printed.
Run: python3 checks/audit_K-06_second_derivations.py
"""
import math
from fractions import Fraction


def clog2(x):  # ceil(log2 x) for integer x >= 1
    return (x - 1).bit_length()


def flog2(x):  # floor(log2 x) for integer x >= 1
    return x.bit_length() - 1


# 1
bad = [m for m in range(2, 10**6) if (m > flog2(m * m)) != (m >= 5)]
print("1. m > floor(log2 m^2) iff m >= 5, 2 <= m < 10^6: failures", len(bad), bad[:5])

# 2
f2i = f2ii = 0
for b in range(1, 10**4 + 1):
    c = clog2(b) + 1
    for k in range(1, 2001):
        if k * (b + 6) > k * b + 6 * k + c:
            f2i += 1
    k = clog2(b) + 2
    if not (k * (b + 7) > k * b + 6 * k + c):
        f2ii += 1
print("2. (i) t=b+6 within the bound for all k<=2000, b<=10^4: failures", f2i)
print("   (ii) t=b+7 exceeds the bound at k=ceil(log b)+2, b<=10^4: failures", f2ii)

# 3
def params(N):
    L = flog2(N)
    m = L - clog2(L)
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return L, m, k


Ns = list(range(128, 2**15))
for j in range(15, 300):
    Ns += [2**j - 1, 2**j, 2**j + 1]
fn = fa = fo = 0
mina = mino = float("inf")
for N in Ns:
    L, m, k = params(N)
    if k * 2**m + m**k > N:
        fn += 1
    lN = math.log2(N)
    lhs = 2 * k * math.log2(m)
    rhs = 2 * lN - 2 * math.log2(lN) - 4
    mina = min(mina, lhs - rhs)
    if not lhs > rhs:
        fa += 1
    lo = k * clog2(m)
    ro = (1 + 1 / math.log2(m)) * lN
    mino = min(mino, ro - lo)
    if not lo < ro:
        fo += 1
print("3. values of N checked:", len(Ns))
print("   n(m,k) <= N: failures", fn)
print("   Claim D1 (a): failures", fa, "; least margin %.4f" % mina)
print("   Lemma O3 (b): failures", fo, "; least margin %.4f" % mino)
L, m, k = params(256)
print("   N=256: L,m,k =", (L, m, k), "; k*ceil(log m) =", k * clog2(m))
