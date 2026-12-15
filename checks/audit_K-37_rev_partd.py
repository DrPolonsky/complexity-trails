#!/usr/bin/env python3
"""Audit of K-37, run 394 (diff read of builder run 3): independent checks, exact integers.

1. Corollary M' (d), N8's case (ell(n) = floor(log2 n), q = a = infinity):
   for 4 <= m <= 6000, k_m = least k with m^k >= 2^(m + ceil(log2 m)); checks
   k_m <= m, ceil(log2 k_m) <= ceil(log2 m), fan-in m + ceil(log2 k_m) <= floor(log2 m^k_m),
   m^k_m >= 2^m and >= 64, and the value: k_m log m <= 2m  <=>  m^k_m <= 4^m (strict:
   m^k_m < 4^m), k_m log m < m + 2 log m + 1  <=>  m^k_m < 2^(m+1) m^2.
   m = 2 with k = 4. m = 3: every k in K'(3) (n_1 <= 8) is >= 4 and 3^4 > 2^6.
2. The least elements of K'(m) and K(m) (n_1 <= 2^m), 2 <= m <= 3000: how often equal.
3. W'(m) <= c(1+log m) exactly, for 2 <= m <= 6000: where does it fail (m^k' > 4^m)?
4. Part D2 of the builder's script: by L, P2 (K-04 l. 325 to 326), the condition for
   sigma (2^(m+ceil log k) <= m^k) and for h (2^m <= m^k): sets for 7 <= L <= 20, counts
   for 21 <= L <= 400 and 1000 <= L < 3000; the weights of K-05's set and the 229504/309.
"""
import sys

fails = []


def chk(c, msg):
    if not c:
        fails.append(msg)
        print("  FAIL", msg)


def clog(x):          # ceil(log2 x), x >= 1, by search
    b = 0
    while (1 << b) < x:
        b += 1
    return b


def flog(x):          # floor(log2 x), x >= 1
    return x.bit_length() - 1


print("1. Corollary M' (d)")
eq_cases, strict_viol = [], []
for m in range(4, 6001):
    lam = clog(m)
    k, P = 1, m
    while P < (1 << (m + lam)):
        k += 1
        P *= m
    km = k
    chk(km <= m, f"k_m<=m m={m}")
    chk(clog(km) <= lam, f"clog k_m m={m}")
    chk(m + clog(km) <= flog(P), f"fan-in m={m}")
    chk(P >= (1 << m) and P >= 64, f"size m={m}")
    chk(P <= 4 ** m, f"value <=2m m={m}")
    if P == 4 ** m:
        eq_cases.append(m)
    if m >= 7 and not P < 4 ** m:
        strict_viol.append(m)
    chk(P < (1 << (m + 1)) * m * m, f"second claim m={m}")
    if m in (4, 5, 6, 7, 8):
        print(f"  m={m}: k_m={km}, m^k_m={P}, 4^m={4 ** m}, fan-in {m + clog(km)} <= {flog(P)}")
print(f"  4<=m<=6000: all checks; m with m^k_m = 4^m (equality): {eq_cases}; "
      f"m>=7 with m^k_m >= 4^m: {strict_viol}")
# m = 2, k = 4
chk(2 + clog(4) <= flog(2 ** 4), "m=2 fan-in")
print(f"  m=2, k=4: fan-in {2 + clog(4)} <= {flog(16)}; w(16)/c = log log 16 = 2 = 1+log 2")
# m = 3
for k in (1, 2, 3, 4):
    print(f"  m=3, k={k}: 3+ceil(log k) = {3 + clog(k)}, floor(log 3^k) = {flog(3 ** k)}, "
          f"in K'(3): {3 + clog(k) <= flog(3 ** k)}")
chk(3 ** 4 > 2 ** 6, "3^4>2^6")

print("\n2. least elements of K'(m) and K(m), n_1 <= 2^m")
agree = 0
gap_m = []
leastp = {}
for m in range(2, 6001):
    kp = kh = None
    k, P = 0, 1
    while kp is None or kh is None:
        k += 1
        P *= m
        if kh is None and m <= flog(P):
            kh = k
        if kp is None and m + clog(k) <= flog(P):
            kp = k
    leastp[m] = kp
    if m <= 3000 and kp == kh:
        agree += 1
print(f"  agree for {agree} of the 2999 values 2<=m<=3000")

print("\n3. W'(m) <= c(1+log m), i.e. m^k' <= 4^m with k' = least of K'(m)")
bad = [m for m in range(2, 6001) if m ** leastp[m] > 4 ** m]
print(f"  fails for m in 2..6000 at: {bad}")

print("\n4. Part D2")


def p2(L):
    m = L - clog(L)
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    return m, k


def conds(L):
    m, k = p2(L)
    return (1 << (m + clog(k))) <= m ** k, (1 << m) <= m ** k


s_small = [L for L in range(7, 21) if conds(L)[0]]
h_small = [L for L in range(7, 21) if conds(L)[1]]
print(f"  7<=L<=20: sigma holds at {s_small}; h holds at all but {sorted(set(range(7, 21)) - set(h_small))}")
cs = sum(conds(L)[0] for L in range(21, 401))
ch = sum(conds(L)[1] for L in range(21, 401))
print(f"  21<=L<=400: sigma {cs}, h {ch} of 380")
cs2 = sum(conds(L)[0] for L in range(1000, 3000))
ch2 = sum(conds(L)[1] for L in range(1000, 3000))
print(f"  1000<=L<3000: sigma {cs2}, h {ch2} of 2000")
weight = {L: 2 ** L for L in range(7, 20)}
weight[20] = 3
for L in range(21, 400):
    weight[L] = 3
weight[400] = 2
tot = sum(weight.values())
s_tot = sum(weight[L] for L in weight if conds(L)[0])
small = sum(weight[L] for L in (7, 15, 16, 17))
high = sum(weight[L] for L in weight if L >= 21 and conds(L)[0])
print(f"  set size {tot}; sigma total {s_tot}; from L in {{7,15,16,17}}: {small}; from L>=21: {high}")
print(f"\nfailures: {len(fails)}")
sys.exit(1 if fails else 0)
