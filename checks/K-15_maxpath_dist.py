#!/usr/bin/env python3
"""
K-15 part (iv): the largest path cost M_k of a random system on a witness tree of height k.

Definitions as in seed N26.  W has 2^k - 1 inner nodes (heap order); at inner node v the
system tries colourings chi_{v,1}, chi_{v,2}, ...; r(v) is the index of the first one that
separates the pair of W at v; M_k = max over the 2^(k-1) root-to-bottom paths of the sum
of r(v) over the k inner nodes of the path.

A. Law of M_k when the r(v) are independent with P[r = j] = p (1-p)^(j-1):
   F_k(m) = P[M_k <= m] = sum_{j=1}^{m} p (1-p)^(j-1) F_{k-1}(m-j)^2,  F_0(m) = 1 (m >= 0).
   Computed with Decimal at 60 digits, for p = 1/2 and p = n/(2(n-1)), n = 16.
   (Both kinds of colouring separate a fixed pair with probability n/(2(n-1)); colourings at
   distinct nodes, and at distinct indices of one node, are drawn independently; so the
   r(v) on one W are independent with this p.  This is the model of A; part B tests it.)
B. Samples with actual colourings, n = 16: linear chi_S(i) = <S,i> mod 2, S uniform
   non-zero; uniform = a uniformly random balanced colouring.  (a) one fixed witness tree W
   per k, many systems; (b) a fresh random W per sample.
Usage: python3 K-15_maxpath_dist.py
"""
import math, random, signal, sys, time
from decimal import Decimal, getcontext
getcontext().prec = 60
LIMIT = 840
def _alarm(*a): raise TimeoutError("time limit")
signal.signal(signal.SIGALRM, _alarm); signal.alarm(LIMIT)
T0 = time.time()
KMAX = 16; MMAX = 12 * KMAX
CSTAR = 4.4035

def law(p):
    p = Decimal(p); q = 1 - p
    geo = [Decimal(0)] + [p * q ** (j - 1) for j in range(1, MMAX + 1)]
    F = [[Decimal(1)] * (MMAX + 1)]
    for k in range(1, KMAX + 1):
        prev = F[-1]; sq = [v * v for v in prev]
        F.append([sum((geo[j] * sq[m - j] for j in range(1, m + 1)), Decimal(0)) for m in range(MMAX + 1)])
    return F

def summary(F, k):
    Fk = F[k]
    mean = sum((1 - Fk[m]) for m in range(MMAX + 1))       # E[M] = sum_{m>=0} P[M > m]
    tail = 1 - Fk[MMAX]
    def q(alpha): return next(m for m in range(MMAX + 1) if Fk[m] >= alpha)
    return dict(mean_per_level=float(mean) / k, tail_beyond_MMAX=float(tail),
                q10=q(Decimal("0.1")), median=q(Decimal("0.5")), q90=q(Decimal("0.9")),
                P_good=float(Fk[5 * k]), P_le_4k=float(Fk[4 * k]),
                P_le_cstar_k=float(Fk[int(math.floor(CSTAR * k))]))

def union_bound(k):
    from fractions import Fraction
    N = 5 * k
    return float(Fraction(sum(math.comb(N, i) for i in range(k)) * 2 ** (k - 1), 2 ** N))

def sample(n, k, mode, fixedW, nsamp, rng):
    b = n.bit_length() - 1; npos = 2 ** k - 1
    def rand_pair():
        a = rng.randrange(n); a2 = rng.randrange(n - 1); a2 += (a2 >= a); return a, a2
    W0 = [rand_pair() for _ in range(npos)]
    out = []
    for _ in range(nsamp):
        W = W0 if fixedW else [rand_pair() for _ in range(npos)]
        cost = [0] * npos
        for p in range(npos):
            a, a2 = W[p]; r = 1
            while True:
                if mode == "linear":
                    S = rng.randrange(1, n); sep = bin(S & (a ^ a2)).count("1") & 1
                else:
                    cls = set(rng.sample(range(n), n // 2)); sep = (a in cls) != (a2 in cls)
                if sep: break
                r += 1
            cost[p] = r
        for p in range(npos - 1, -1, -1):
            l = 2 * p + 1
            if l < npos: cost[p] += max(cost[l], cost[l + 1])
        out.append(cost[0])
    return out

if __name__ == "__main__":
    n = 16
    print(f"A. Law of M_k (independent geometric r, MMAX = {MMAX}).  c* = {CSTAR}.")
    for label, p in (("p=1/2", Decimal(1) / 2), (f"p=n/(2(n-1)), n={n}", Decimal(n) / (2 * (n - 1)))):
        F = law(p)
        print(f"  {label}")
        for k in range(1, KMAX + 1):
            s = summary(F, k)
            print(f"    k={k:2d} mean/k={s['mean_per_level']:.4f} q10/k={s['q10'] / k:.3f} median/k={s['median'] / k:.3f} "
                  f"q90/k={s['q90'] / k:.3f} P[M<=4k]={s['P_le_4k']:.6f} P[M<=floor(c* k)]={s['P_le_cstar_k']:.6f} "
                  f"P[good: M<=5k]={s['P_good']:.8f} union-bound 2^(k-1)P[Bin(5k,1/2)<=k-1]={union_bound(k):.3g} "
                  f"(1-P[good] <= union bound: {1 - s['P_good'] <= union_bound(k) + 1e-15}) tail>MMAX={s['tail_beyond_MMAX']:.1e}", flush=True)
            if label == "p=1/2": assert 1 - s["P_good"] <= union_bound(k) + 1e-12
        if label.startswith("p=n"): FN = F
    print(f"B. Samples with actual colourings, n = {n}.  Columns: mean/k, min/k, max/k, share good, "
          f"and the law of A (p = n/(2(n-1))) for comparison.")
    rng = random.Random(20261213)
    try:
        for k in range(1, KMAX + 1):
            nsamp = 1000 if k <= 8 else 200 if k <= 12 else 40
            for mode in ("linear", "uniform"):
                for fixedW in (True, False):
                    xs = sample(n, k, mode, fixedW, nsamp, rng)
                    sA = summary(FN, k)
                    print(f"    k={k:2d} {mode:7s} {'fixed W ' if fixedW else 'random W'} samples={nsamp:4d} "
                          f"mean/k={sum(xs) / len(xs) / k:.4f} min/k={min(xs) / k:.3f} max/k={max(xs) / k:.3f} "
                          f"good={sum(1 for x in xs if x <= 5 * k) / len(xs):.4f}   law: mean/k={sA['mean_per_level']:.4f} "
                          f"P[good]={sA['P_good']:.4f}  {round(time.time() - T0)} s", flush=True)
    except TimeoutError:
        print("  STOPPED at the time limit", flush=True)
    print("DONE. seconds:", round(time.time() - T0, 1))
