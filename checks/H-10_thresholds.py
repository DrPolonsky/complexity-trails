"""H-10: constants and thresholds of the proof of Lemma 74 (notes/h/H-10-lemma74-proof.md).

Run: python3 -I checks/H-10_thresholds.py > checks/H-10_thresholds.log

Every threshold below is certified by the same two-part argument, written in the note:
  (a) the defining inequality holds at the threshold N (checked here in 60-digit arithmetic);
  (b) the difference function has a derivative that is increasing on [N, oo) (proved in the
      note) and positive at N (checked here). Hence the inequality holds for every real x >= N.
Minimality (that N-1 fails) is printed for information only; the proof never uses it.

Notation (natural logarithms throughout):
  f1(x) = 4 sqrt(x) (ln x)^2        DM96 Thm 5.3A(iii), p. 154
  f2(x) = 72 (ln x)^3               DM96 Thm 5.6A, p. 166
  c_k   = 1/(e 2^k);  q_k = floor(1/c_k) = floor(e 2^k);  L_k = floor(log2(1/c_k))
  h(x)  = c x ln(c x / e) - ln 2    lower bound for ln(ceil(cx)!/2)
"""
from math import comb, factorial, floor, log2
import mpmath as mp

mp.mp.dps = 60
E = mp.e
LN2 = mp.log(2)
LN6 = mp.log(6)


def f1(x):
    return 4 * mp.sqrt(x) * mp.log(x) ** 2


def f2(x):
    return 72 * mp.log(x) ** 3


def df1(x):
    t = mp.log(x)
    return (2 * t ** 2 + 8 * t) / mp.sqrt(x)


def df2(x):
    t = mp.log(x)
    return 216 * t ** 2 / x


def bisect_int(pred, lo, hi):
    """Least integer N in (lo, hi] with pred(N) true, given pred(lo) false, pred(hi) true,
    and pred monotone on [lo, hi]."""
    assert not pred(lo) and pred(hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid
    return hi


out = []
P = out.append

# ---------------------------------------------------------------- T0 constants
P("T0 constants for c_k = 1/(e 2^k)")
for k in range(1, 6):
    c = 1 / (E * 2 ** k)
    q = int(mp.floor(1 / c))
    Lk = int(mp.floor(mp.log(1 / c, 2)))
    P(f"T0 k={k}: c={mp.nstr(c, 8)}, floor(1/c)={q}, alpha=1/{q}!, "
      f"L=floor(log2(1/c))={Lk} (k+1={k+1}), ln(floor(1/c)!)={mp.nstr(mp.log(mp.factorial(q)), 8)}")

# ---------------------------------------------------------------- T1 C0 (Lemma 89')
C0 = 81504
gA = lambda r: (r - 1) * LN6 - f1(r)
gB = lambda r: (r - 1) * LN6 - f2(r)
P("")
P("T1 C0 = 81504: need max(f1(r), f2(r)) <= (r-1) ln 6 for all real r >= C0")
P(f"T1 gA(C0) = {mp.nstr(gA(C0), 10)} > 0: {gA(C0) > 0};  gB(C0) = {mp.nstr(gB(C0), 10)} > 0: {gB(C0) > 0}")
P(f"T1 ln6 - f1'(C0) = {mp.nstr(LN6 - df1(C0), 10)} > 0: {LN6 - df1(C0) > 0};  "
  f"ln6 - f2'(C0) = {mp.nstr(LN6 - df2(C0), 10)} > 0: {LN6 - df2(C0) > 0}")
lastB = max(r for r in range(2, C0) if gB(mp.mpf(r)) <= 0)
P(f"T1 (information) gA(C0-1) = {mp.nstr(gA(C0 - 1), 10)}; last integer failure of gB by scan: {lastB}")
P(f"T1 (information) both conditions hold for every integer r in [{C0}, 200000]: "
  f"{all(gA(mp.mpf(r)) > 0 and gB(mp.mpf(r)) > 0 for r in range(C0, 200001, 1))}")

# ---------------------------------------------------------------- T2 Fact, case (ii) of DM 5.2A (D2)
P("")
P("T2 case (ii) of DM Thm 5.2A at r=2: (1/2) binom(2h,h) >= binom(2h,2)")
P(f"T2 fails exactly for h in {[h for h in range(2, 3001) if comb(2*h, h) < 2 * comb(2*h, 2)]} (h in [2,3000])")
P(f"T2 4^h >= 8 h^3 holds at h=5: {4**5 >= 8 * 125}; induction step needs (1+1/h)^3 <= 4, true for h>=2: "
  f"{all((h + 1) ** 3 <= 4 * h ** 3 for h in range(2, 1000))}")
P(f"T2 8h^3 > (2h+1)(2h)(2h-1) for h in [1,3000]: {all(8*h**3 > (2*h+1)*(2*h)*(2*h-1) for h in range(1, 3001))}")
P("T2 small m (degree, index of the exceptional subgroup, binom(m,2)) from DM Thm 5.2A(iii)(b), r=2: "
  + str([(5, 6, comb(5, 2)), (6, 6, comb(6, 2)), (7, 15, comb(7, 2)), (8, 15, comb(8, 2))])
  + "; the only exception of degree 9 has index 120 >= binom(9,2) = " + str(comb(9, 2)))
P("T2 note: the Fact also fails for m=6 by case (ii) of DM 5.2A: (1/2)binom(6,3) = 10 < 15")

# ---------------------------------------------------------------- T3 Case 2(ab) inequality
P("")
P("T3 Case 2ab: d!/((a!)^b b!) >= (b/e^2)^b for b >= 8, a >= 2, d = ab (exact check, small values)")
bad = []
for b in range(8, 61):
    for a in range(2, 13):
        d = a * b
        lhs = mp.log(factorial(d)) - b * mp.log(factorial(a)) - mp.log(factorial(b))
        rhs = b * (mp.log(b) - 2)
        if lhs < rhs:
            bad.append((a, b))
P(f"T3 failures for 8<=b<=60, 2<=a<=12: {bad}")

# ---------------------------------------------------------------- T4 Case 3 threshold, T5 (H1),(H2), T6 Cor 90, T7 final
P("")
rows = []
for k in range(1, 6):
    c = 1 / (E * 2 ** k)
    q = int(mp.floor(1 / c))
    Lk = int(mp.floor(mp.log(1 / c, 2)))
    h = lambda x: c * x * mp.log(c * x / E) - LN2
    dh = lambda x: c * mp.log(c * x)
    # T4: g_i = h - f_i, derivative dh - df_i is increasing on [17, oo)
    thr = []
    for fi, dfi in ((f1, df1), (f2, df2)):
        g = lambda x: h(x) - fi(x)
        dg = lambda x: dh(x) - dfi(x)
        pred = lambda N: N >= 17 and dg(mp.mpf(N)) > 0 and g(mp.mpf(N)) > 0
        hi = 17
        while not pred(hi):
            hi *= 2
        N = bisect_int(pred, 16, hi) if not pred(17) else 17
        thr.append(N)
    n3 = max(thr)
    # information: last integer failure of h(n) > max(f1, f2) just below n3
    # T5: (H1) c n >= 9 ; (H2) n < c n (c n - 1)/2  <=>  c n > 1 + 2/c
    nH1 = int(mp.ceil(9 / c))
    nH2 = int(mp.floor((1 + 2 / c) / c)) + 1
    # T6: Cor 90 needs n >= C0 / c = C0 e 2^k
    nC90 = int(mp.ceil(C0 / c))
    # T7: final: c n ln(c n / e^2) - L ln(q!) > n k ln 2 ; phi(x) = x ln(x/e^2) - K1 - K2 x, x = c n
    # Precision: n* has up to ~135 digits for k=5, so this step runs at 300 digits.
    with mp.workdps(300):
        cc = 1 / (mp.e * 2 ** k)
        K1 = Lk * mp.log(mp.factorial(q))
        K2 = k * mp.log(2) / cc
        phi = lambda x: x * mp.log(x / mp.e ** 2) - K1 - K2 * x
        xmin = mp.e ** (1 + K2)  # phi' = ln x - 1 - K2 is increasing; phi < 0 on (0, xmin]
        assert phi(xmin) < 0
        xs = mp.findroot(phi, (xmin, xmin * mp.e ** 3), solver="anderson")
        nfin = int(mp.floor(xs / cc)) + 1
        # verify phi(c nfin) > 0 and phi(c (nfin-1)) <= 0, with phi' > 0 there (x > xmin)
        ok_fin = phi(cc * nfin) > 0 and phi(cc * (nfin - 1)) <= 0 and cc * (nfin - 1) > xmin
    n0 = max(n3, nH1, nH2, nC90, nfin)
    rows.append((k, thr, nH1, nH2, nC90, nfin, ok_fin, n0, c, q, Lk))
    P(f"T4 k={k}: Case 3 thresholds (least N>=17 with g_i(N)>0 and g_i'(N)>0): f1 -> {thr[0]}, f2 -> {thr[1]}; n3 = {n3}")
    P(f"T4 k={k}: margins at n3: h-f1 = {mp.nstr(h(n3) - f1(n3), 8)}, h-f2 = {mp.nstr(h(n3) - f2(n3), 8)}, "
      f"h'-f1' = {mp.nstr(dh(n3) - df1(n3), 6)}, h'-f2' = {mp.nstr(dh(n3) - df2(n3), 6)}; "
      f"at n3-1: h-max(f1,f2) = {mp.nstr(h(n3 - 1) - max(f1(n3 - 1), f2(n3 - 1)), 8)}")
    P(f"T5 k={k}: (H1) 9/c -> n >= {nH1};  (H2) (1+2/c)/c = {mp.nstr((1 + 2 / c) / c, 10)} -> n >= {nH2}")
    P(f"T6 k={k}: Cor 90 needs n >= C0 e 2^k = {mp.nstr(C0 / c, 12)} -> n >= {nC90}")
    P(f"T7 k={k}: final inequality: x* = c n* = {mp.nstr(xs, 12)}; n >= {nfin} (= {mp.nstr(mp.mpf(nfin), 6)}); "
      f"phi(c n) > 0 at n and fails at n-1: {ok_fin}")
    P(f"T8 k={k}: n_0(k) = max = {n0}  (= {mp.nstr(mp.mpf(n0), 6)})")
    P("")

# ---------------------------------------------------------------- T9 consistency at n_0
P("T9 all conditions at n = n_0(k), and the bound lambda <= L, recomputed directly")
for (k, thr, nH1, nH2, nC90, nfin, ok_fin, n0, c, q, Lk) in rows:
  with mp.workdps(300):
    c = 1 / (mp.e * 2 ** k)
    n = mp.mpf(n0)
    conds = {
        "H1 cn>=9": c * n >= 9,
        "H2 n<cn(cn-1)/2": n < c * n * (c * n - 1) / 2,
        "H3 h>max(f1,f2)": c * n * mp.log(c * n / mp.e) - mp.log(2) > max(f1(n), f2(n)),
        "C90 cn>=C0": c * n >= C0,
        "Fin": c * n * mp.log(c * n / mp.e ** 2) - Lk * mp.log(mp.factorial(q)) > n * k * mp.log(2),
        "cn>=e^2": c * n >= mp.e ** 2,
    }
    # lambda(x) = #{j>=1 : 2^j c n <= x}; for x <= n it is at most L
    lam_n = 0
    while 2 ** (lam_n + 1) * c * n <= n:
        lam_n += 1
    P(f"T9 k={k}: {conds}; lambda(n) = {lam_n} <= L = {Lk}: {lam_n <= Lk}")

print("\n".join(out))
