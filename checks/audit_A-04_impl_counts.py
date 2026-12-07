"""A-04 audit: object counts of the independent implementation against the note's formulas.
Run: python3 -I checks/audit_A-04_impl_counts.py [nmax]"""
import importlib.util
import os
import random
import sys
import time

_d = os.path.dirname(os.path.abspath(__file__))


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_d, fn))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


P = _load("p", "audit_A-04_impl_procedure.py")
T = _load("t", "audit_A-04_impl_tests.py")


def tc(objs):
    seen = set()
    for x in objs:
        T.tc_size(x, seen)
    return len(seen)


def main(nmax):
    rng = random.Random(7)
    print("n N subcubes(3^n) blocks(n3^(n-1)) points splitelems nonleaf_tuples formula(+1 even) "
          "leaf_tuples(2^n 2^(n-1)) |tc(entries)| |tc(entries+points)| |tc(entries)|/N |tc(e+p)|/N "
          "|tc(e+p)|/5^n time", flush=True)
    for n in range(3, nmax + 1):
        t0 = time.time()
        V = 1 << n
        t = [0] * V
        U, R, coord = T.make_input(n, t, rng)
        acc, built, info = P.procedure(U, R)
        N = V * (n + V // 2)
        subs = info["Subcubes"]
        nu = info["nu"]
        sd = info["sub_dirs"]
        nonleaf = sum(len(nu[S]) for S in subs if len(sd[S]) >= 1)
        leaf = sum(len(nu[S]) for S in subs if len(sd[S]) == 0)
        pts = info["pts"]
        blocks = len(pts)
        allpts = [q for Bk in pts for q in pts[Bk]]
        selems = sum(len(q) for Bk in pts for q in pts[Bk] if isinstance(q, frozenset))
        form = (5 ** n - 4 ** n - 1) // 2 + (1 if acc else 0)
        te = tc(nu.values())
        tep = tc(list(nu.values()) + allpts)
        print(n, N, len(subs), 3 ** n, blocks, n * 3 ** (n - 1), len(allpts), selems, nonleaf, form,
              leaf, 2 ** n * 2 ** (n - 1), te, tep, "%.2f" % (te / N), "%.2f" % (tep / N),
              "%.3f" % (tep / 5 ** n), "%.1fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
