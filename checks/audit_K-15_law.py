#!/usr/bin/env python3
"""Audit of K-15 part (iv), written independently.
1. Law of M_k for i.i.d. geometric r(v) with parameter p, through the probability mass
   function: M_k = r + max(M', M''), M', M'' independent copies of M_{k-1}.  Floats (math.fsum).
2. c*(p): root c > 1/p of c * D(1/c || p) = 1 (natural logs, converted), by bisection.
3. Monte Carlo of the separation probability of a fixed pair for n = 16, both kinds of colouring.
4. Monte Carlo of M_1 = r(root) for n = 16 (mean), to compare with the builder's part B at k = 1.
"""
import math, random

MM = 260
def law(p, K):
    q = 1 - p
    geo = [0.0] + [p * q ** (j - 1) for j in range(1, MM + 1)]
    pmf = [1.0] + [0.0] * MM           # M_0 = 0
    out = {}
    for k in range(1, K + 1):
        cdf = list(itertools_acc(pmf))
        mx = [cdf[0] ** 2] + [cdf[m] ** 2 - cdf[m - 1] ** 2 for m in range(1, MM + 1)]
        new = [0.0] * (MM + 1)
        for m in range(1, MM + 1):
            new[m] = math.fsum(geo[j] * mx[m - j] for j in range(1, m + 1))
        pmf = new
        cdf = list(itertools_acc(pmf))
        mean = math.fsum(m * pmf[m] for m in range(MM + 1))
        def qu(a): return next(m for m in range(MM + 1) if cdf[m] >= a - 1e-15)
        out[k] = dict(mean_k=mean / k, med_k=qu(0.5) / k, q90_k=qu(0.9) / k, le4k=cdf[4 * k],
                      lecs=cdf[int(math.floor(4.4035 * k))], good=cdf[5 * k], tail=1 - cdf[MM])
    return out

def itertools_acc(xs):
    s = 0.0
    for x in xs:
        s += x; yield s

def union(k):
    from fractions import Fraction
    return Fraction(sum(math.comb(5 * k, i) for i in range(k)) * 2 ** (k - 1), 2 ** (5 * k))

def cstar(p):
    def g(c):
        a = 1 / c
        return c * (a * math.log(a / p) + (1 - a) * math.log((1 - a) / (1 - p))) / math.log(2) - 1
    lo, hi = 1 / p + 1e-9, 60.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if g(mid) > 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2

if __name__ == "__main__":
    for lab, p in (("1/2", 0.5), ("16/30", 16 / 30)):
        L = law(p, 16)
        print(f"p = {lab}")
        for k in range(1, 17):
            r = L[k]
            print(f"  k={k:2d} E/k={r['mean_k']:.4f} med/k={r['med_k']:.3f} q90/k={r['q90_k']:.3f} "
                  f"P[<=4k]={r['le4k']:.6f} P[<=floor(c*k)]={r['lecs']:.6f} P[good]={r['good']:.8f} "
                  f"union={float(union(k)):.4g} 1-good<=union: {1 - r['good'] <= float(union(k)) + 1e-15} "
                  f"strictly: {1 - r['good'] < float(union(k)) - 1e-15} tail={r['tail']:.1e}")
    for lab, p in (("1/2", 0.5), ("16/30", 16 / 30), ("4/6", 4 / 6), ("256/510", 256 / 510)):
        print(f"c*({lab}) = {cstar(p):.4f}")
    rng = random.Random(777)
    n = 16; N = 400000
    for mode in ("linear", "uniform"):
        hit = 0
        for _ in range(N):
            a, a2 = rng.sample(range(n), 2)
            if mode == "linear":
                S = rng.randint(1, n - 1); hit += bin(S & a).count("1") % 2 != bin(S & a2).count("1") % 2
            else:
                perm = list(range(n)); rng.shuffle(perm); cls = set(perm[:n // 2])
                hit += (a in cls) != (a2 in cls)
        print(f"separation probability, n=16, {mode}: {hit / N:.5f} (8/15 = {8 / 15:.5f}, se {math.sqrt(8 / 15 * 7 / 15 / N):.5f})")
    for mode in ("linear", "uniform"):
        tot = 0; M = 100000
        for _ in range(M):
            a, a2 = rng.sample(range(n), 2); r = 1
            while True:
                if mode == "linear":
                    S = rng.randint(1, n - 1); sep = (bin(S & (a ^ a2)).count("1") & 1) == 1
                else:
                    cls = set(rng.sample(range(n), n // 2)); sep = (a in cls) != (a2 in cls)
                if sep: break
                r += 1
            tot += r
        print(f"mean of M_1, n=16, {mode}, {M} samples: {tot / M:.4f} (law 15/8 = 1.875, se {math.sqrt(1.640625 / M):.4f})")
    print("DONE")
