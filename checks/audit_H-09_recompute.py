"""Audit of H-09 (first audit): independent recomputation of the thresholds in
notes/h/H-09-lemma74-inputs.md. Written without reuse of checks/H-09_thresholds.py.

Run: python3 -I checks/audit_H-09_recompute.py > checks/audit_H-09_recompute.log

Bounds of Dixon-Mortimer (DM96), natural log (DM p. 166: "log 6 > 1.79"; p. 163:
"log n > 5.37 for all n >= 216"):
  5.3A(iii) primitive, not 2-transitive: |G| < exp(4 sqrt(n) (log n)^2)
  5.6A      proper 2-transitive:         |G| <= exp(72 (log n)^3)

U1  n1: least n such that both bounds are <= 6^(n-1) for all N >= n (exhaustive scan,
    boundary in 60-digit arithmetic, tail by derivatives).
U2  DM Exercise 5.2.1 in exact integers.
U3  Case (ii) of DM Thm 5.2A with r = 2: (1/2) binom(2h, h) < binom(2h, 2)?
U4  Case 3 replacement: last n with ln(ceil(c n)!/2) <= max of the two bounds,
    exhaustive, c = 1/(e 2^k); tail by derivatives.
U5  Cor 90 threshold C0 e 2^k.
U6  |GL_d(2)| = m!/2 ?  (d <= 60)
U7  The Fact at L88-1b fails for m = 5, 6, 7, 8: brute force for m = 5, 6; DM's list
    for 7, 8; and the exclusion of all exceptions for m >= 9 with r = 2.
U8  L88-1b thresholds: least n0 with ceil(c n) >= 9 and binom(ceil(c n), 2) > n for all
    n >= n0, compared with the note's max(9/c, (2/c+1)/c).
"""
import math
import itertools
from mpmath import mp, mpf, log, sqrt, loggamma, digamma, e as E

mp.dps = 60
LN6 = math.log(6.0)


def A(n):
    return 4.0 * math.sqrt(n) * math.log(n) ** 2


def B(n):
    return 72.0 * math.log(n) ** 3


def u1(N=4_000_000):
    lastA = lastB = None
    for n in range(2, N + 1):
        r = (n - 1) * LN6
        if A(n) > r:
            lastA = n
        if B(n) > r:
            lastB = n
    # boundary in high precision
    def dA(n):
        n = mpf(n)
        return (n - 1) * log(6) - 4 * sqrt(n) * log(n) ** 2

    def dB(n):
        n = mpf(n)
        return (n - 1) * log(6) - 72 * log(n) ** 3

    n1 = max(lastA, lastB) + 1
    print(f"U1 last n with 4 sqrt(n) ln^2 n > (n-1) ln 6: {lastA}; "
          f"last n with 72 ln^3 n > (n-1) ln 6: {lastB}; scanned to {N}")
    print(f"U1 high precision: dA({lastA}) = {mp.nstr(dA(lastA), 8)}, "
          f"dA({lastA + 1}) = {mp.nstr(dA(lastA + 1), 8)}; dB({lastB}) = {mp.nstr(dB(lastB), 8)}, "
          f"dB({lastB + 1}) = {mp.nstr(dB(lastB + 1), 8)}")
    # tail: derivatives of dA, dB are increasing for n > e^4; positive at N => increasing beyond
    x = mpf(N)
    dAp = log(6) - (2 * log(x) ** 2 + 8 * log(x)) / sqrt(x)
    dBp = log(6) - 216 * log(x) ** 2 / x
    print(f"U1 tail: dA({N}) = {mp.nstr(dA(N), 8)} > 0, dB({N}) = {mp.nstr(dB(N), 8)} > 0, "
          f"dA'({N}) = {mp.nstr(dAp, 6)} > 0, dB'({N}) = {mp.nstr(dBp, 6)} > 0 "
          f"(derivative terms decrease for n > e^4)")
    print(f"U1 n1 = {n1}")
    return n1


def u2(N=3000):
    fails = [n for n in range(5, N + 1)
             if not (math.factorial((n + 1) // 2) > 2 * math.comb(n, n // 2))]
    print(f"U2 n in [5,{N}] where (1/2) floor((n+1)/2)! > binom(n, floor(n/2)) fails: {fails}")


def u3(N=3000):
    fails = [h for h in range(3, N + 1) if math.comb(2 * h, h) < 2 * math.comb(2 * h, 2)]
    print(f"U3 h in [3,{N}] (degree 2h) with (1/2) binom(2h,h) < binom(2h,2), i.e. case (ii) "
          f"possible for r=2: {fails}")
    # all h: binom(2h,h) >= 4^h/(2h+1) (largest of 2h+1 terms summing to 4^h);
    # 4^h >= (2h+1) 2h (2h-1) for h >= 6, and the ratio 4^h / ((2h+1)2h(2h-1)) increases.
    ok = all(4 ** h >= (2 * h + 1) * 2 * h * (2 * h - 1) for h in range(6, N + 1))
    print(f"U3 tail: 4^h >= (2h+1)2h(2h-1) for 6 <= h <= {N}: {ok} (ratio increasing beyond)")


def u4(N=6_000_000):
    out = {}
    for k in (1, 2, 3):
        c = 1.0 / (math.e * 2 ** k)
        last = None
        for n in range(10, N + 1):
            m = math.ceil(c * n)
            lhs = math.lgamma(m + 1) - math.log(2.0)
            if lhs <= max(A(n), B(n)):
                last = n
        # high-precision check at the boundary
        cm = 1 / (E * 2 ** k)

        def F(n):
            n = mpf(n)
            m = mp.ceil(cm * n)
            return loggamma(m + 1) - log(2) - max(4 * sqrt(n) * log(n) ** 2, 72 * log(n) ** 3)

        # tail for real x >= N: lgamma(c x + 1) >= ..., derivative c*psi(c x + 1) > c ln(c x)
        x = mpf(N)
        Fx = loggamma(cm * x + 1) - log(2) - max(4 * sqrt(x) * log(x) ** 2, 72 * log(x) ** 3)
        lhsp = cm * log(cm * x)
        rhsp = max((2 * log(x) ** 2 + 8 * log(x)) / sqrt(x), 216 * log(x) ** 2 / x)
        print(f"U4 k={k}: c={mp.nstr(cm, 6)}; last failing n = {last}; F({last}) = "
              f"{mp.nstr(F(last), 6)}, F({last + 1}) = {mp.nstr(F(last + 1), 6)}; "
              f"tail at {N}: F = {mp.nstr(Fx, 6)}, lhs' >= {mp.nstr(lhsp, 5)}, rhs' <= {mp.nstr(rhsp, 5)}")
        out[k] = last + 1
    return out


def u5(n1):
    for k in (1, 2, 3):
        t = mpf(n1) * E * 2 ** k
        print(f"U5 k={k}: C0 e 2^k = {mp.nstr(t, 12)}; Cor 90 (uniform) needs n >= {int(mp.floor(t)) + 1}")


def u6(dmax=60):
    fact_half = {}
    f = 1
    for m in range(1, 400):
        f *= m
        if m >= 3:
            fact_half[f // 2] = m
    hits = []
    for d in range(2, dmax + 1):
        o = 1
        for i in range(d):
            o *= 2 ** d - 2 ** i
        if o in fact_half:
            hits.append((d, fact_half[o]))
    print(f"U6 d in [2,{dmax}] with |GL_d(2)| = m!/2: {hits}")


def perm_mul(p, q):  # apply p then q
    return tuple(q[i] for i in p)


def alt_group(m):
    G = []
    for p in itertools.permutations(range(m)):
        inv = sum(1 for i in range(m) for j in range(i + 1, m) if p[i] > p[j])
        if inv % 2 == 0:
            G.append(p)
    return G


def gen_subgroup(gens, m):
    ident = tuple(range(m))
    S = {ident}
    frontier = [ident]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = perm_mul(x, g)
                if y not in S:
                    S.add(y)
                    new.append(y)
        frontier = new
    return frozenset(S)


def conj_action(G, H0, m):
    inv = lambda p: tuple(sorted(range(m), key=lambda i: p[i]))
    orbit = {H0}
    frontier = [H0]
    while frontier:
        new = []
        for H in frontier:
            for g in G[:]:
                gi = inv(g)
                K = frozenset(perm_mul(perm_mul(gi, h), g) for h in H)
                if K not in orbit:
                    orbit.add(K)
                    new.append(K)
        frontier = new
    pts = list(orbit)
    kernel = 0
    for g in G:
        gi = inv(g)
        if all(frozenset(perm_mul(perm_mul(gi, h), g) for h in H) == H for H in pts):
            kernel += 1
    return len(pts), kernel


def u7():
    A5 = alt_group(5)
    P5 = gen_subgroup([(1, 2, 3, 4, 0)], 5)                  # Sylow 5-subgroup
    deg5, ker5 = conj_action(A5, P5, 5)
    A6 = alt_group(6)
    P3 = gen_subgroup([(1, 2, 0, 3, 4, 5), (0, 1, 2, 4, 5, 3)], 6)  # Sylow 3-subgroup, order 9
    deg6, ker6 = conj_action(A6, P3, 6)
    print(f"U7 Alt_5 on its Sylow 5-subgroups: degree {deg5} (< binom(5,2) = 10), kernel size {ker5}; "
          f"transitive by construction")
    print(f"U7 Alt_6 on its Sylow 3-subgroups (order {len(P3)}): degree {deg6} (< binom(6,2) = 15), "
          f"kernel size {ker6}")
    print("U7 m = 7, 8 from DM Thm 5.2A(iii)(b): PSL_3(2) < A_7 index 15 < 21; AGL_3(2) < A_8 index "
          "15 < 28 (statement on p. 147, not recomputed)")
    exc = [(5, 2, 6), (6, 2, 6), (7, 2, 15), (8, 2, 15), (9, 4, 120), (6, 3, 15)]
    rel = [(n, r, i) for (n, r, i) in exc if n >= 9 and i < math.comb(n, 2)]
    print(f"U7 DM exceptions of degree >= 9 with index < binom(n,2): {rel}")


def u8(N=10 ** 6):
    for k in (1, 2, 3):
        c = 1.0 / (math.e * 2 ** k)
        last_bad = 0
        for n in range(1, N + 1):
            m = math.ceil(c * n)
            if not (m >= 9 and math.comb(m, 2) > n):
                last_bad = n
        claim = max(9 / c, (2 / c + 1) / c)
        print(f"U8 k={k}: least n0 with the property for all n in [n0,{N}] = {last_bad + 1}; "
              f"note's sufficient bound max(9/c,(2/c+1)/c) = {claim:.2f}")


if __name__ == "__main__":
    n1 = u1()
    u2()
    u3()
    u4()
    u5(n1)
    u6()
    u7()
    u8()
