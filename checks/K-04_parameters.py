"""K-04: checks of the parameter lemmas P1 (seed's choice) and P2 (integer choice).

Note: notes/k/K-04-composition-form.md, Sections 3 and 4.
Logarithms are base 2.

P1 (seed N7, claim 3): ell = log2 N, lam = log2 ell (real),
    m = floor(ell - lam), k = floor(ell/lam) - 1.
P2 (integer choice): L = floor(log2 N), Lam = ceil(log2 L), m = L - Lam,
    k = max{ j >= 0 : m^j <= 2^(L-1) }.

Checked for every N in [16, 2^18] (P1) and [128, 2^18] (P2), and for N = 2^j - 1,
2^j, 2^j + 1 (j up to 1200) and 3000 random N of up to 1200 bits.
For N = 2^a, ell = a is used exactly; for N = 2^(2^b) both floors are computed exactly.
For every other N the script works at 0.302 * (bits of N) + 80 digits and asserts that
the real quantity is at distance > 10^-(0.302 * bits + 40) from the nearest integer, so
that the floor is right; a tie or a nearer near-tie would stop the script. No claim on where ties occur is assumed.

Rerun: python3 checks/K-04_parameters.py > checks/K-04_parameters.log
"""
import random
import mpmath as mp

mp.mp.dps = 80
TOL = mp.mpf(10) ** -40


def set_precision(N):
    """Working precision grows with N: near N = 2^j +- 1 the real quantities lie
    within about 2^-j of an integer, so 0.302 * bits + 80 digits are used and the
    tie tolerance is 10^-(0.302 * bits + 40)."""
    global TOL
    b = N.bit_length()
    mp.mp.dps = int(0.302 * b) + 80
    TOL = mp.mpf(10) ** -(int(0.302 * b) + 40)


def exact_log2_if_power(x):
    """x a positive integer; return a if x == 2^a else None."""
    a = x.bit_length() - 1
    return a if x == (1 << a) else None


def safe_floor(y, exact_int=None):
    if exact_int is not None:
        return exact_int
    f = mp.floor(y)
    frac = y - f
    assert frac > TOL and 1 - frac > TOL, ("near tie", y)
    return int(f)


def p1(N):
    set_precision(N)
    a = exact_log2_if_power(N)
    if a is not None:
        ell = mp.mpf(a)
        b = exact_log2_if_power(a)
        lam = mp.mpf(b) if b is not None else mp.log(ell, 2)
    else:
        ell = mp.log(N, 2)
        lam = mp.log(ell, 2)
    # exact cases: N = 2^a with a = 2^b, so ell = a and lam = b are integers
    y1 = ell - lam
    y2 = ell / lam
    ex1 = ex2 = None
    if a is not None and exact_log2_if_power(a) is not None and a >= 2:
        b = exact_log2_if_power(a)
        ex1 = a - b
        ex2 = a // b
    m = safe_floor(y1, ex1)
    k = safe_floor(y2, ex2) - 1
    return ell, lam, m, k


def check_p1(N, out):
    ell, lam, m, k = p1(N)
    assert m >= 2 and k >= 1, (N, m, k)
    n = k * 2**m + m**k
    assert n <= N, (N, n)
    assert 4 * n <= 3 * N, (N, n)                       # n <= 3N/4
    assert 2**m * ell <= N + TOL                         # 2^m <= N/ell
    assert m**k * ell <= N + TOL                         # m^k <= N/ell
    assert k >= ell / lam - 2 - TOL                      # k >= ell/lam - 2
    assert m >= ell - lam - 1 - TOL                      # m >= ell - lam - 1
    assert m >= mp.ceil(ell - lam - 1 - TOL)             # m >= ceil(ell-lam-1)
    if ell >= 8:
        assert k * mp.log(m, 2) >= ell - 2 * lam - 3 - TOL   # inequality (K1)
    out["p1"] += 1
    if ell >= 8:
        gap = k * mp.log(m, 2) - (ell - 2 * lam - 3)
        if out["p1_min_slack"] is None or gap < out["p1_min_slack"]:
            out["p1_min_slack"] = gap
            out["p1_min_slack_N"] = N
    return m, k, n


def p2(N):
    L = N.bit_length() - 1
    Lam = (L - 1).bit_length()  # ceil(log2 L) for L >= 1
    assert 2 ** Lam >= L and (Lam == 0 or 2 ** (Lam - 1) < L)
    m = L - Lam
    cap = 1 << (L - 1)
    if m <= 1:
        return L, Lam, m, None   # k undefined (unbounded) for m <= 1; below the range of P2
    k, p = 0, 1
    while p * m <= cap:
        p *= m
        k += 1
    return L, Lam, m, k


def check_p2(N, out):
    set_precision(N)
    L, Lam, m, k = p2(N)
    assert m >= 4 and k >= 1, (N, m, k)
    assert m ** k <= 2 ** (L - 1) < m ** (k + 1)
    n = k * 2**m + m**k
    assert n <= N, (N, n)
    assert 2**m * L <= N                                   # 2^m <= N/L
    assert 2 * k * 2**m <= N                               # k 2^m <= N/2
    assert 2 * m**k <= N                                   # m^k <= N/2
    ell = mp.log(N, 2)
    lam = mp.log(ell, 2)
    lk = k * mp.log(m, 2)
    assert lk > L - 1 - mp.log(L, 2) - TOL                 # inequality (K2), first form
    assert lk > ell - lam - 2 - TOL                        # inequality (K2)
    assert k > (L - 1) / mp.log(L, 2) - 1 - TOL            # lower bound on k
    assert m >= ell - lam - 2 - TOL
    out["p2"] += 1
    return L, Lam, m, k, n


def main():
    import time
    t0 = time.time()
    out = {"p1": 0, "p2": 0, "p1_min_slack": None, "p1_min_slack_N": None}
    # P1 below 16: show where it degenerates
    print("P1 for N < 16 (m, k): ", [(N, p1(N)[2], p1(N)[3]) for N in range(4, 16)])
    print("P2 for N < 128 (m, k): ", [(N, p2(N)[2], p2(N)[3]) for N in (4, 8, 16, 32, 64, 100, 127)])
    for N in range(16, 2**18 + 1):
        check_p1(N, out)
    for N in range(128, 2**18 + 1):
        check_p2(N, out)
    rng = random.Random(20261208)
    big = []
    for j in range(8, 1201):
        big += [2**j - 1, 2**j, 2**j + 1]
    big += [rng.getrandbits(rng.randint(8, 1200)) | (1 << 7) for _ in range(3000)]
    for N in big:
        if N >= 16:
            check_p1(N, out)
        if N >= 128:
            check_p2(N, out)
    print("P1 checked for", out["p1"], "values of N; all assertions hold")
    print("P1 least slack in (K1) for N >= 256 among checked:", mp.nstr(out["p1_min_slack"], 8),
          "at N =", out["p1_min_slack_N"])
    print("P2 checked for", out["p2"], "values of N; all assertions hold")
    print()
    print("Sample table (P1 seed choice; P2 integer choice):")
    print(" log2N |  P1: m   k   n/N     k/(ell/lam)  | P2: m   k   n/N    k*log2(m)/log2(N)")
    for j in (16, 20, 32, 64, 128, 256, 512, 1024):
        N = 2**j + 1
        ell, lam, m1, k1 = p1(N)
        n1 = k1 * 2**m1 + m1**k1
        L, Lam, m2, k2 = p2(N)
        n2 = k2 * 2**m2 + m2**k2
        print(f" {j:5d} | {m1:5d} {k1:4d} {mp.nstr(mp.mpf(n1)/N, 4):>9} {mp.nstr(k1/(ell/lam), 4):>9}"
              f"  | {m2:5d} {k2:4d} {mp.nstr(mp.mpf(n2)/N, 4):>9} {mp.nstr(k2*mp.log(m2,2)/ell, 4):>9}")
    print(f"runtime {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
