"""Audit of K-04 (auditor run 3): independent check of Lemmas P1, P2 and of the depth
and size bounds of Corollary 1, with rigorous interval arithmetic (mpmath.iv).

Written from the text of notes/k/K-04-composition-form.md only; the builder's script
checks/K-04_parameters.py was not imported or copied.

Method. Every real comparison is decided by an enclosing interval. If the interval
contains 0 the precision is doubled; if it is a single point 0 (exact equality, which
occurs only for N a power of 2 with log N a power of 2), the comparison is decided as
an equality. Exact values: for N = 2^a, ell = a; for a = 2^b also lam = b. The integers
m, k are computed twice: as the floors of the note's formulas, and as maxima
(m_1 = max{m : 2^m ell <= N}, k_1 + 1 = max{j : ell^j <= N}); the two must agree.

Rerun: python3 checks/audit_K-04_parameters.py > checks/audit_K-04_parameters.log
"""
import random
import time
from mpmath import iv


class Undecided(Exception):
    pass


def pow2_exp(x):
    a = x.bit_length() - 1
    return a if x == (1 << a) else None


def logs(N):
    """ell = log2 N, lam = log2 ell as intervals (exact when possible)."""
    a = pow2_exp(N)
    if a is not None:
        ell = iv.mpf(a)
        b = pow2_exp(a) if a >= 1 else None
        lam = iv.mpf(b) if b is not None else iv.log(ell) / iv.log(2)
    else:
        ell = iv.log(iv.mpf(N)) / iv.log(2)
        lam = iv.log(ell) / iv.log(2)
    return ell, lam


def sgn(x):
    if x.a > 0:
        return 1
    if x.b < 0:
        return -1
    if x.a == 0 and x.b == 0:
        return 0
    raise Undecided


def run_at_precision(fn, N):
    for prec in (64, 160, 400, 1000, 2500, 6000, 15000):
        iv.prec = prec
        try:
            return fn(N)
        except Undecided:
            continue
    raise RuntimeError(("undecided at all precisions", N))


def floor_iv(x):
    """floor of a real given by interval x; Undecided if x straddles an integer
    (unless x is that exact integer)."""
    lo = x.a
    # candidate
    c = int(float(lo)) if abs(float(lo)) < 1e15 else None
    if c is None:
        raise RuntimeError("too large")
    for cand in (c - 1, c, c + 1):
        if sgn(x - cand) >= 0 and sgn(x - (cand + 1)) < 0:
            return cand
    raise Undecided


def p1_all(N):
    """Returns the dict of checks of Lemma P1 and Corollary 1 at N (any N >= 2)."""
    ell, lam = logs(N)
    m = floor_iv(ell - lam)
    k = floor_iv(ell / lam) - 1
    # second computation, as maxima
    mm = 0
    while sgn(N - (2 ** (mm + 1)) * ell) >= 0:
        mm += 1
    if sgn(N - (2 ** mm) * ell) < 0:
        mm = None   # no m >= 0 (cannot occur for N >= 2)
    jj = 0
    while sgn(N - ell ** (jj + 1)) >= 0:
        jj += 1
    r = {"m": m, "k": k}
    r["max_form_agrees"] = (mm == m) and (jj - 1 == k)
    r["1"] = m >= 2 and k >= 1
    if k >= 0 and m >= 0:
        n = k * 2 ** m + m ** k
        r["n<=N"] = n <= N
        r["2a"] = sgn(N / ell - 2 ** m) >= 0
        r["2b"] = sgn(N / ell - iv.mpf(m) ** k) >= 0
        r["3a"] = sgn(N / lam + N / ell - n) >= 0
        r["3b"] = sgn(iv.mpf(3 * N) / 4 - N / lam - N / ell) >= 0
        r["4"] = sgn(k - (ell / lam - 2)) >= 0
        r["5"] = sgn(m - (ell - lam - 1)) >= 0
        if m >= 1 and k >= 0:
            r["6"] = sgn(k * (iv.log(iv.mpf(m)) / iv.log(2)) - (ell - 2 * lam - 3)) >= 0
        if m >= 2 and k >= 1:
            nodes = (m ** k - 1) // (m - 1)
            r["cor1_size"] = 2 * 6 * (2 ** m - 1) * nodes <= 3 * N * N
            r["cor1_depth"] = sgn(ell * ell - 2 * k * m) >= 0
    return r


def p2_all(N):
    L = N.bit_length() - 1
    Lam = 0
    while (1 << Lam) < L:
        Lam += 1                      # Lam = ceil(log2 L)
    m = L - Lam
    r = {"m": m}
    if m <= 1:
        r["k"] = None
        r["1"] = False
        return r
    k = 0
    while m ** (k + 1) <= 2 ** (L - 1):
        k += 1
    r["k"] = k
    r["1"] = m >= 4 and k >= 1
    n = k * 2 ** m + m ** k
    r["2"] = (2 ** m * L <= N) and (2 * m ** k <= N) and (2 * k * 2 ** m <= N) and n <= N
    ell, lam = logs(N)
    logm = iv.log(iv.mpf(m)) / iv.log(2)
    logL = iv.log(iv.mpf(L)) / iv.log(2)
    r["3a"] = m ** k * L > 2 ** (L - 1)                                 # k log m > L-1-log L
    r["3b"] = sgn((L - 1 - logL) - (ell - lam - 2)) > 0
    r["3c"] = sgn(k * logm - (ell - lam - 2)) > 0
    r["4a"] = L ** (k + 1) > 2 ** (L - 1)                               # k > (L-1)/log L - 1
    r["4b"] = sgn(((L - 1) / logL - 1) - ((ell - 2) / lam - 1)) > 0
    r["4c"] = sgn(k - ((ell - 2) / lam - 1)) > 0
    r["4d"] = sgn(m - (ell - lam - 2)) >= 0
    nodes = (m ** k - 1) // (m - 1)
    r["cor1_size"] = 2 * 6 * (2 ** m - 1) * nodes <= 3 * N * N
    r["cor1_depth"] = sgn(ell * ell - 2 * k * m) >= 0
    return r


ITEMS1 = ["max_form_agrees", "1", "n<=N", "2a", "2b", "3a", "3b", "4", "5", "6", "cor1_size", "cor1_depth"]
ITEMS2 = ["1", "2", "3a", "3b", "3c", "4a", "4b", "4c", "4d", "cor1_size", "cor1_depth"]


def check(N, out):
    if N >= 4:
        r1 = run_at_precision(p1_all, N)
        claimed = {it for it in ITEMS1 if it != "6"} if N >= 16 else set()
        if N >= 256:
            claimed.add("6")
        for it in ITEMS1:
            if it in r1:
                v = r1[it]
                if it in claimed or it == "max_form_agrees":
                    if not v:
                        out["fail"].append(("P1", N, it))
                elif not v:
                    out["below1"].setdefault(it, []).append(N)
            elif it in claimed:
                out["fail"].append(("P1", N, it, "missing"))
        out["n1"] += 1
    if N >= 4:
        r2 = run_at_precision(p2_all, N)
        for it in ITEMS2:
            if it in r2:
                if N >= 128 and not r2[it]:
                    out["fail"].append(("P2", N, it))
                if N < 128 and not r2[it]:
                    out["below2"].setdefault(it, []).append(N)
            elif N >= 128:
                out["fail"].append(("P2", N, it, "missing"))
        if N >= 128:
            out["n2"] += 1


def main():
    t0 = time.time()
    out = {"fail": [], "below1": {}, "below2": {}, "n1": 0, "n2": 0}
    for N in range(4, 2 ** 18 + 1):
        check(N, out)
    print("exhaustive range 4 <= N <= 2^18 done;", out["n1"], "P1 evaluations,", out["n2"], "P2 evaluations in range")
    rng = random.Random(77)
    big = []
    for j in range(5, 1300):
        big += [2 ** j - 2, 2 ** j - 1, 2 ** j, 2 ** j + 1, 2 ** j + 2]
    big += [rng.getrandbits(rng.randint(19, 1300)) | (1 << 18) for _ in range(1500)]
    # N near the jumps of m_1 (2^m ell = N) and of k_1 (ell^j = N), for larger N
    for mm in range(18, 200):
        # N ~ 2^m (m + log m): solve N = 2^m log N by iteration
        x = 2 ** mm * (mm + 6)
        for _ in range(60):
            x = int(2 ** mm * (x.bit_length() - 1 + 1))
        for d in range(-3, 4):
            big.append(x + d)
    for j in range(3, 60):
        # N = (log N)^j: iterate N <- (log N)^j starting large
        lo, hi = 2, 2 ** 4000
        # bisection on g(N) = (log2 N)^j - N, decreasing for large N
        from math import log2
        for _ in range(4000):
            mid = (lo + hi) // 2
            if mid <= lo:
                break
            if (mid.bit_length() - 1) ** j >= mid:   # rough
                lo = mid
            else:
                hi = mid
        for d in range(-3, 4):
            if lo + d > 2 ** 18:
                big.append(lo + d)
    for N in big:
        if N > 2 ** 18:
            check(N, out)
    print("large N checked:", len([N for N in big if N > 2 ** 18]))
    print("P1 evaluations total:", out["n1"], " P2 evaluations in range total:", out["n2"])
    print("Failures inside the claimed ranges:", out["fail"][:20], "count", len(out["fail"]))
    print("P1 items that fail below their claimed range (N < 16; item 6: N < 256), first 12 N each:")
    for it, Ns in sorted(out["below1"].items()):
        print("   ", it, Ns[:12], "... count", len(Ns), "largest", max(Ns))
    print("P2 items that fail below the range (N < 128), first 12 N each:")
    for it, Ns in sorted(out["below2"].items()):
        print("   ", it, Ns[:12], "... count", len(Ns), "largest", max(Ns))
    print(f"runtime {time.time() - t0:.0f} s")
    assert not out["fail"]
    print("All assertions hold.")


if __name__ == "__main__":
    main()
