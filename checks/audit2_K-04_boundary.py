"""Second audit of K-04 (diff read): the changed checks of checks/K-04_parameters.py
at the smallest N each lemma allows and the values just below.

Independent of the builder's script: every item of Lemmas P1 and P2 is decided here
with sympy, in exact arithmetic where the value is exact (N = 2^a, a = 2^b) and else by
evaluation at 80 digits with a margin of 10^-60 (no tie lies that close for N <= 2^10;
the script stops if one does). Then the builder's check_p1 / check_p2 are run on the
same N, and the two verdicts (pass, or the first failing item) are compared.
Also: the builder's geq() is fed a margin just below zero, to see that it refuses.

Rerun: python3 checks/audit2_K-04_boundary.py > checks/audit2_K-04_boundary.log
"""
import importlib.util
import os
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("bp", os.path.join(HERE, "K-04_parameters.py"))
bp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bp)

EPS = sp.Rational(1, 10**60)


def sgn(expr):
    """Sign of a real sympy expression: exact if it simplifies to a number, else by
    evaluation at 80 digits with margin EPS."""
    e = sp.nsimplify(expr) if expr.is_Rational else sp.simplify(expr)
    if e.is_Rational:
        return int(bool(e > 0)) - int(bool(e < 0))
    v = sp.N(e, 80)
    assert abs(v) > EPS, ("near tie", expr)
    return 1 if v > 0 else -1


def le(a, b):
    return sgn(b - a) >= 0


def lt(a, b):
    return sgn(b - a) > 0


def p1_items(N):
    ell = sp.log(sp.Integer(N), 2)
    lam = sp.log(ell, 2)
    m = int(sp.floor(ell - lam))
    k = int(sp.floor(ell / lam)) - 1
    n = k * 2**m + m**k if k >= 0 else None
    res = {}
    res["P1.1"] = m >= 2 and k >= 1
    res["P1.2a"] = le(sp.Integer(2)**m, N / ell)
    res["P1.2b"] = le(sp.Integer(m)**k, N / ell) if k >= 0 else False
    res["P1.3a"] = le(n, N / lam + N / ell) if n is not None else False
    res["P1.3b"] = le(N / lam + N / ell, sp.Rational(3, 4) * N)
    res["P1.4"] = le(ell / lam - 2, k)
    res["P1.5"] = le(ell - lam - 1, m) and m >= int(sp.ceiling(ell - lam - 1))
    # (K1) is claimed for N >= 256 only; it is evaluated at every N here, for information
    res["P1.6"] = (m >= 1) and le(ell - 2 * lam - 3, k * sp.log(m, 2))
    return m, k, res


def p2_items(N):
    L = N.bit_length() - 1
    Lam = 0
    while 2**Lam < L:
        Lam += 1
    m = L - Lam
    res = {"P2.1": False}
    if m <= 1:
        return m, None, res
    k = 0
    while m**(k + 1) <= 2**(L - 1):
        k += 1
    ell = sp.log(sp.Integer(N), 2)
    lam = sp.log(ell, 2)
    lm, lL = sp.log(m, 2), sp.log(L, 2)
    res["P2.1"] = m >= 4 and k >= 1
    res["P2.2"] = (2**m * L <= N and m**k <= 2**(L - 1) and 2**L <= N
                   and 2 * k * 2**m <= N and k * 2**m + m**k <= N)
    res["P2.3a"] = lt(L - 1 - lL, k * lm)
    res["P2.3b"] = lt(ell - lam - 2, L - 1 - lL)
    res["P2.3nat"] = m**k * L > 2**(L - 1)
    res["P2.4a"] = lt((L - 1) / lL - 1, k)
    res["P2.4b"] = lt((ell - 2) / lam - 1, (L - 1) / lL - 1)
    res["P2.4nat"] = L**(k + 1) > 2**(L - 1)
    res["P2.4d"] = le(ell - lam - 2, m)
    return m, k, res


def builder(fn, N):
    out = {"p1": 0, "p2": 0, "p1_min_slack": None, "p1_min_slack_N": None}
    try:
        fn(N, out)
        return "pass"
    except (AssertionError, ZeroDivisionError, ValueError, TypeError) as e:
        return "fail " + repr(e)[:70]


def main():
    print("Lemma P1 (claimed for N >= 16; (K1) for N >= 256)")
    for N in list(range(5, 21)) + list(range(250, 261)):
        m, k, r = p1_items(N)
        bad = [x for x, v in r.items() if not v]
        mine = "all hold" if not bad else "fail " + ",".join(bad)
        b = builder(bp.check_p1, N) if N >= 5 else "-"
        print(f"  N={N:4d} m={m} k={k}: mine: {mine:28s} builder: {b}")
    print("Lemma P2 (claimed for N >= 128)")
    for N in [16, 32, 64] + list(range(120, 136)) + [255, 256, 257, 511, 512, 513]:
        m, k, r = p2_items(N)
        bad = [x for x, v in r.items() if not v]
        mine = "all hold" if not bad else "fail " + ",".join(bad)
        b = builder(bp.check_p2, N)
        print(f"  N={N:4d} m={m} k={k}: mine: {mine:28s} builder: {b}")
    print("geq() in the permissive direction")
    bp.set_precision(10**6)
    for d, ex in [(-bp.TOL / 2, None), (-bp.TOL / 2, lambda: False), (bp.TOL / 2, None),
                  (-bp.TOL * 10, lambda: True), (bp.TOL * 10, None)]:
        try:
            bp.geq(d, ex, label="test")
            r = "accepted"
        except AssertionError:
            r = "refused"
        print(f"  diff={bp.mp.nstr(d, 3)}, exact={'none' if ex is None else ex()}: {r}")


if __name__ == "__main__":
    main()
