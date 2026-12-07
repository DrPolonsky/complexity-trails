"""Audit of H-10 (auditor run 1): independent recomputation of every constant and threshold
in notes/h/H-10-lemma74-proof.md.  Written without reusing checks/H-10_thresholds.py.

Run: python3 -I checks/audit_H-10_recompute.py > checks/audit_H-10_recompute.log

Methods differ from the builder's script on purpose:
  * roots of the smooth threshold functions by mp.findroot (secant/Newton), not bisection;
  * the root of phi in (Fin) in closed form through the Lambert W function;
  * the Case 3 threshold also with the exact log-factorial ln(ceil(cn)!/2) (loggamma);
  * exact integer arithmetic for the binomial tail of Lemma F and for Case 2ab on a grid.
Natural logarithms throughout.
"""
from math import comb
import mpmath as mp

mp.mp.dps = 80
E, LN2, LN6 = mp.e, mp.log(2), mp.log(6)


def f1(x):  # DM Thm 5.3A(iii): |G| < exp(4 sqrt(n) (ln n)^2)
    return 4 * mp.sqrt(x) * mp.log(x) ** 2


def f2(x):  # DM Thm 5.6A: |G| <= exp(72 (ln n)^3)
    return 72 * mp.log(x) ** 3


def d1(x):
    return mp.diff(f1, x)  # numerical derivative, independent of the builder's closed form


def d2(x):
    return mp.diff(f2, x)


def cd1(x):  # closed form of f1', checked against d1 in part A
    t = mp.log(x)
    return (2 * t * t + 8 * t) / mp.sqrt(x)


def cd2(x):  # closed form of f2', checked against d2 in part A
    t = mp.log(x)
    return 216 * t * t / x


out = []
P = out.append

# ------------------------------------------------------------------ A. item M (derivatives)
P("A. Item M: f1', f2' decreasing on [17, oo); closed forms checked against numeric derivatives")
ok = True
for x in [17, 18, 50, 1e3, 1e5, 1e9, 1e30]:
    x = mp.mpf(x)
    t = mp.log(x)
    ok &= abs(d1(x) - (2 * t * t + 8 * t) / mp.sqrt(x)) < mp.mpf(10) ** -30
    ok &= abs(d2(x) - 216 * t * t / x) < mp.mpf(10) ** -30
P(f"A closed forms of f1', f2' agree with numeric derivatives: {ok}")
P(f"A e^sqrt(8) = {mp.nstr(mp.e ** mp.sqrt(8), 8)} < 17: {mp.e ** mp.sqrt(8) < 17};  e^2 < 17: {mp.e ** 2 < 17}")
mono = all(d1(mp.mpf(x)) > d1(mp.mpf(x) + 1) and d2(mp.mpf(x)) > d2(mp.mpf(x) + 1)
           for x in list(range(17, 2000, 7)) + [10 ** j for j in range(4, 40)])
P(f"A sampled: f1'(x) > f1'(x+1) and f2'(x) > f2'(x+1) on 17..2000 step 7 and 10^4..10^39: {mono}")

# ------------------------------------------------------------------ B. C0 of Lemma 89'
P("")
P("B. Lemma 89': least real r with (r-1) ln 6 - f_i(r) > 0 and positive derivative beyond")
gA = lambda r: (r - 1) * LN6 - f1(r)
gB = lambda r: (r - 1) * LN6 - f2(r)
rA = mp.findroot(gA, 81000)
rB = mp.findroot(gB, 51000)
P(f"B root of gA = {mp.nstr(rA, 15)}  -> least integer {int(mp.ceil(rA))}; gA'(root) = {mp.nstr(LN6 - d1(rA), 8)}")
P(f"B root of gB (largest) = {mp.nstr(rB, 15)} -> least integer {int(mp.ceil(rB))}; gB'(root) = {mp.nstr(LN6 - d2(rB), 8)}")
P(f"B gA(81503) = {mp.nstr(gA(81503), 10)}, gA(81504) = {mp.nstr(gA(81504), 10)}; gB(81504) = {mp.nstr(gB(81504), 10)}")
C0 = 81504
P(f"B C0 = 81504 confirmed: {int(mp.ceil(rA)) == C0 and gA(C0) > 0 and gB(C0) > 0 and LN6 - d1(C0) > 0 and LN6 - d2(C0) > 0}")
# r < C0 branch: r! <= r^(r-1)
P(f"B r! <= r^(r-1) for 1 <= r <= 400 (exact): {all(mp.factorial(r) <= mp.mpf(r) ** (r - 1) for r in range(1, 401))}")

# ------------------------------------------------------------------ C. Lemma F, case (ii)
P("")
P("C. Lemma F: (1/2) binom(2h,h) >= binom(2h,2) (exact integers)")
fails = [h for h in range(1, 5001) if comb(2 * h, h) < 2 * comb(2 * h, 2)]
P(f"C failures for 1 <= h <= 5000: {fails}")
P(f"C 4^h > (2h+1)(2h)(2h-1) for 5 <= h <= 5000: {all(4 ** h > (2*h+1)*(2*h)*(2*h-1) for h in range(5, 5001))};"
  f" at h=4: {4**4 > 9*8*7}")
P(f"C binom(2h,h) >= 4^h/(2h+1) for 1 <= h <= 2000: {all(comb(2*h, h) * (2*h+1) >= 4 ** h for h in range(1, 2001))}")
P(f"C (9,4,120): 120 >= binom(9,2) = {comb(9, 2)}: {120 >= comb(9, 2)}")

# ------------------------------------------------------------------ D. Case 2ab chain
P("")
P("D. Case 2ab: d!/((a!)^b b!) >= (b/e^2)^b, a >= 2, b >= 9, d = ab; each link of the chain")
bad = []
links_bad = []
for b in range(9, 301):
    for a in range(2, 41):
        d = a * b
        lhs = mp.loggamma(d + 1) - b * mp.loggamma(a + 1) - mp.loggamma(b + 1)
        l1 = d * (mp.log(d) - 1) - d * mp.log(a) - b * mp.log(b)          # ln (d/e)^d/(a^d b^b)
        l2 = (d - b) * mp.log(b) - d                                     # ln b^{d-b}/e^d
        l3 = d * (mp.log(b) / 2 - 1)                                     # ln (sqrt b / e)^d
        l4 = b * (mp.log(b) - 2)                                         # ln (b/e^2)^b
        if lhs < l4:
            bad.append((a, b))
        tol = mp.mpf(10) ** -40  # for a = 2 the last two links are equalities (d = 2b)
        if not (lhs >= l1 - tol and abs(l1 - l2) < tol and l2 >= l3 - tol and l3 >= l4 - tol):
            links_bad.append((a, b))
P(f"D failures of the final inequality, 2<=a<=40, 9<=b<=300: {bad}; failures of some link "
  f"(tolerance 1e-40; links 3 and 4 are equalities when a = 2): {links_bad}")

# ------------------------------------------------------------------ E. thresholds per k
P("")
P("E. Thresholds for c = 1/(e 2^k)")


def thresholds(k, verbose=True):
    c = 1 / (E * 2 ** k)
    q = int(mp.floor(1 / c))
    L = int(mp.floor(mp.log(1 / c) / LN2))
    h = lambda x: c * x * mp.log(c * x / E) - LN2
    res = {"c": c, "q": q, "L": L}
    # (H3) by findroot of h - f_i; then check derivative positive at the root and beyond (item M)
    roots = []
    for fi in (f1, f2):
        g = lambda x: h(x) - fi(x)
        # bracket: scan powers of 2 from 17 upward for sign change to + with g' > 0
        lo = mp.mpf(17)
        hi = lo
        while not (g(hi) > 0 and mp.diff(g, hi) > 0):
            lo, hi = hi, hi * 2
        r = mp.findroot(g, (lo, hi), solver="illinois") if g(lo) < 0 else lo
        roots.append(r)
    nH3 = max(int(mp.floor(roots[0])) + 1, int(mp.floor(roots[1])) + 1, 17)
    gpos = all(h(nH3) - fi(nH3) > 0 and mp.diff(lambda x: h(x) - fi(x), nH3) > 0 for fi in (f1, f2))
    res["nH3"] = nH3
    res["H3_ok_at"] = gpos
    res["H3_fail_below"] = not (h(nH3 - 1) > max(f1(nH3 - 1), f2(nH3 - 1)))
    # exact variant: ln(ceil(cn)!/2) > max(f1, f2): last failure near the root
    def exact_ok(n):
        m = mp.ceil(c * n)
        return mp.loggamma(m + 1) - LN2 > max(f1(n), f2(n))
    n = nH3
    while exact_ok(n - 1):
        n -= 1
    # n is now the least integer in a downward run of successes; record the last failure
    res["nH3_exact"] = n
    # (H1), (H2), Cor 90-U
    res["nH1"] = int(mp.ceil(9 / c))
    xH2 = (1 + 2 / c) / c
    res["nH2"] = int(mp.floor(xH2)) + 1
    res["nC90"] = int(mp.ceil(C0 / c))
    # (Fin) via Lambert W: x (ln x - 2 - K2) = K1  =>  x = e^{2+K2} * s / W(s), s = K1 e^{-(2+K2)}
    with mp.workdps(400):
        cc = 1 / (mp.e * 2 ** k)
        K1 = L * mp.log(mp.factorial(q))
        K2 = k * mp.log(2) / cc
        s = K1 * mp.e ** (-(2 + K2))
        w = mp.lambertw(s)
        xstar = mp.e ** (2 + K2) * s / w if s != 0 else mp.e ** (2 + K2)
        phi = lambda x: x * mp.log(x / mp.e ** 2) - K1 - K2 * x
        nfin = int(mp.floor(xstar / cc)) + 1
        res["nfin"] = nfin
        res["fin_ok"] = phi(cc * nfin) > 0 and phi(cc * (nfin - 1)) <= 0
        res["xstar"] = xstar
        res["xmin"] = mp.e ** (1 + K2)
        n0 = max(res["nH3"], res["nH1"], res["nH2"], res["nC90"], nfin)
        res["n0"] = n0
        # all conditions directly at n0 and at a few larger n
        def allconds(n):
            n = mp.mpf(n)
            return {
                "H1": cc * n >= 9,
                "H2": n < cc * n * (cc * n - 1) / 2,
                "H3": cc * n * mp.log(cc * n / mp.e) - mp.log(2) > max(f1(n), f2(n)),
                "C90": cc * n >= C0,
                "Fin": cc * n * mp.log(cc * n / mp.e ** 2) - (k + 1) * mp.log(mp.factorial(q)) > n * k * mp.log(2),
            }
        res["at_n0"] = allconds(n0)
        res["at_bigger"] = all(all(allconds(n0 * f + j).values()) for f in (1, 2, 10, 10 ** 6) for j in (0, 1, 7))
        res["at_n0_minus_1"] = allconds(n0 - 1)
    return res


expected = {1: 443102, 2: 282630568, 3: 6995169486823194497306,
            4: 7537076417865101130549172414112251962915694960411226248}
for k in range(1, 6):
    r = thresholds(k)
    P(f"E k={k}: c={mp.nstr(r['c'], 10)}, floor(1/c)={r['q']}, L={r['L']} (k+1={k+1}: {r['L'] == k + 1})")
    P(f"E k={k}: (H3) least n via roots: {r['nH3']} (holds there with positive derivatives: {r['H3_ok_at']}; "
      f"fails at n-1: {r['H3_fail_below']}); exact ln(ceil(cn)!/2) variant: holds from {r['nH3_exact']} "
      f"(last failure {r['nH3_exact'] - 1})")
    P(f"E k={k}: (H1) n >= {r['nH1']}; (H2) n >= {r['nH2']}; Cor 90-U n >= {r['nC90']}")
    P(f"E k={k}: (Fin) x* = {mp.nstr(r['xstar'], 15)} (> e^(1+K2) = {mp.nstr(r['xmin'], 6)}: {r['xstar'] > r['xmin']}); "
      f"n_fin = {r['nfin']}; boundary exact: {r['fin_ok']}")
    P(f"E k={k}: n0 = {r['n0']}; equals builder's value: {expected.get(k, r['n0']) == r['n0']}")
    P(f"E k={k}: all conditions at n0: {r['at_n0']}; at n0*f+j (f in 1,2,10,1e6; j in 0,1,7): {r['at_bigger']}")
    P(f"E k={k}: conditions at n0-1 (information): {r['at_n0_minus_1']}")
    P("")

# ------------------------------------------------------------------ F. binding threshold for k >= 2
P("F. Is (Fin) the binding threshold for k >= 2?  n_fin > e^(1+K2)/c always (phi<0 on (0,e^(1+K2)]).")
P("F For each k check that (H3), (H1), (H2), Cor 90-U all hold at X = e^(1+K2)/c (hence their least")
P("F thresholds are <= X < n_fin), for 2 <= k <= 60.")
allbind = True
for k in range(2, 61):
    with mp.workdps(60):
        c = 1 / (mp.e * 2 ** k)
        K2 = k * mp.log(2) / c
        X = mp.e ** (1 + K2) / c
        h = lambda x: c * x * mp.log(c * x / mp.e) - mp.log(2)
        okk = (c * X >= 9 and X > (1 + 2 / c) / c and c * X >= C0
               and all(h(X) - fi(X) > 0 for fi in (f1, f2))
               and all(c * mp.log(c * X) - dfi(X) > 0 for dfi in (cd1, cd2)))
    allbind &= bool(okk)
P(f"F result for 2 <= k <= 60: {allbind}.  For k = 1: n_fin = 1792 < Cor 90-U threshold 443102 (binding: Cor 90-U).")

print("\n".join(out))
