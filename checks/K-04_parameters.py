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
that the floor is right; a tie or a nearer near-tie would stop the script. No claim on
where ties occur is assumed.

Version 2 (run 221, audit ledger/2026-12-08-K-04-auditor-3.md, defect m3):
- every inequality of Lemmas P1 and P2 as stated in the note is checked, item by item
  (labels P1.1 to P1.6, P2.1 to P2.4 in the code);
- every real inequality is rewritten so that both sides are O(log N) or O(1) (e.g.
  2^m <= N/ell as m <= ell - lam), and is checked by geq(): the computed difference
  must exceed TOL (a certified margin, since the computing error is far below TOL);
  if it lies within TOL, an exact integer comparison decides when one exists (cases
  N = 2^a), else the script stops. No tolerance is granted in the permissive
  direction;
- the natural-number forms of P2 (3) and (4), m^k L > 2^(L-1) and L^(k+1) > 2^(L-1),
  are checked in exact integer arithmetic.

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


def ell_lam(N):
    """ell = log2 N, lam = log2 ell; exact when N = 2^a (a) and a = 2^b (b)."""
    a = exact_log2_if_power(N)
    b = None
    if a is not None:
        ell = mp.mpf(a)
        b = exact_log2_if_power(a)
        lam = mp.mpf(b) if b is not None else mp.log(ell, 2)
    else:
        ell = mp.log(N, 2)
        lam = mp.log(ell, 2)
    return ell, lam, a, b


def geq(diff, exact=None, strict=False, label=""):
    """Assert the real number diff is >= 0 (or > 0 if strict).
    Accepted if the computed diff > TOL. If |diff| <= TOL, an exact integer
    comparison (a function returning bool) must decide; else the script stops."""
    if diff > TOL:
        return
    if abs(diff) <= TOL and exact is not None:
        assert exact(), ("exact comparison fails", label)
        return
    raise AssertionError(("not certified", label, diff))


def p1(N):
    set_precision(N)
    ell, lam, a, b = ell_lam(N)
    # exact cases: N = 2^a with a = 2^b, so ell = a and lam = b are integers
    y1 = ell - lam
    y2 = ell / lam
    ex1 = ex2 = None
    if a is not None and b is not None and a >= 2:
        ex1 = a - b
        ex2 = a // b
    m = safe_floor(y1, ex1)
    k = safe_floor(y2, ex2) - 1
    return ell, lam, m, k


def check_p1(N, out):
    ell, lam, m, k = p1(N)
    _, _, a, b = ell_lam(N)
    pw = a is not None                    # N = 2^a, ell = a exact
    ab = pw and b is not None             # also lam = b exact
    # P1.1
    assert m >= 2 and k >= 1, (N, m, k)
    # P1.2: 2^m <= N/ell  <=>  m <= ell - lam ;  m^k <= N/ell  <=>  k log m <= ell - lam
    geq((ell - lam) - m, (lambda: 2**m * a <= N) if pw else None, label="P1.2a")
    geq((ell - lam) - k * mp.log(m, 2), (lambda: m**k * a <= N) if pw else None, label="P1.2b")
    # P1.3: k 2^m + m^k <= N/lam + N/ell <= 3N/4
    n = k * 2**m + m**k
    geq((1 / lam + 1 / ell) - mp.mpf(n) / N, (lambda: n * a * b <= N * (a + b)) if ab else None,
        label="P1.3a")
    geq((mp.mpf(3) / 4) - (1 / lam + 1 / ell), (lambda: 4 * (a + b) <= 3 * a * b) if ab else None,
        label="P1.3b")
    assert 4 * n <= 3 * N and n <= N, (N, n)
    # P1.4: k >= ell/lam - 2
    geq(k - (ell / lam - 2), (lambda: (k + 2) * b >= a) if ab else None, label="P1.4")
    # P1.5: m >= ell - lam - 1, and m >= ceil(ell - lam - 1)
    geq(m - (ell - lam - 1), (lambda: m + 1 >= a - b) if ab else None, label="P1.5a")
    if ab:
        assert m >= a - b - 1
    else:
        assert m >= safe_floor(ell - lam - 1) + 1     # = ceil, since ell-lam is no integer here
    # P1.6 (K1), N >= 256: k log m >= ell - 2 lam - 3
    if N >= 256:
        mp2 = exact_log2_if_power(m)
        geq(k * mp.log(m, 2) - (ell - 2 * lam - 3),
            (lambda: k * mp2 >= a - 2 * b - 3) if (ab and mp2 is not None) else None, label="P1.6")
        gap = k * mp.log(m, 2) - (ell - 2 * lam - 3)
        if out["p1_min_slack"] is None or gap < out["p1_min_slack"]:
            out["p1_min_slack"] = gap
            out["p1_min_slack_N"] = N
    out["p1"] += 1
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
    # P2.1
    assert m >= 4 and k >= 1, (N, m, k)
    # P2.2 (natural numbers)
    assert m ** k <= 2 ** (L - 1) < m ** (k + 1)            # definition of k as a maximum
    assert 2**m * L <= N                                   # 2^m <= N/L
    assert 2 ** L <= N                                     # 2^(L-1) <= N/2
    assert 2 * m**k <= N                                   # m^k <= N/2
    assert 2 * k * 2**m <= N                               # k 2^m <= N/2
    n = k * 2**m + m**k
    assert n <= N, (N, n)
    ell, lam, a, b = ell_lam(N)
    lk = k * mp.log(m, 2)
    # P2.3, natural-number form of the first inequality: m^k L > 2^(L-1)
    assert m**k * L > 2 ** (L - 1)
    # P2.3, real forms: k log m > L - 1 - log L > ell - lam - 2
    geq(lk - (L - 1 - mp.log(L, 2)), lambda: m**k * L > 2 ** (L - 1), strict=True, label="P2.3a")
    geq((L - 1 - mp.log(L, 2)) - (ell - lam - 2), None, strict=True, label="P2.3b")
    geq(lk - (ell - lam - 2), None, strict=True, label="P2.3c")
    # P2.4, natural-number form of the first inequality: L^(k+1) > 2^(L-1)
    assert L ** (k + 1) > 2 ** (L - 1)
    # P2.4, real forms: k > (L-1)/log L - 1 > (ell-2)/lam - 1 ; m >= ell - lam - 2
    geq(k - ((L - 1) / mp.log(L, 2) - 1), lambda: L ** (k + 1) > 2 ** (L - 1), strict=True,
        label="P2.4a")
    geq(((L - 1) / mp.log(L, 2)) - ((ell - 2) / lam), None, strict=True, label="P2.4b")
    geq(k - ((ell - 2) / lam - 1), None, strict=True, label="P2.4c")
    geq(m - (ell - lam - 2), None, label="P2.4d")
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
    print("P1 checked for", out["p1"], "values of N; items P1.1 to P1.6: all assertions hold")
    print("P1 least slack in (K1) for N >= 256 among checked:", mp.nstr(out["p1_min_slack"], 8),
          "at N =", out["p1_min_slack_N"])
    print("P2 checked for", out["p2"], "values of N; items P2.1 to P2.4, real and natural-number forms: all assertions hold")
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
