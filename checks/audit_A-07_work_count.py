"""Audit of A-07, note part 5.3 (work inside a step).

The note counts "membership tests, equality tests of stored objects, and formation of a set
element", and abbreviates  E v in r g(v)  as  {v : v in r : g(v)} != 0  and  x <= y  as
A z in x (z in y)  (note part 1). Under that count, evaluate three subterms of the
program exactly as written, and compare with the claimed total O(n^3 9^n) = O(N^1.6):

  (a) Four(x) in M1, "four pairwise distinct neighbours" as an existential formula over
      N(x): one evaluation of the body per 4-tuple of N(x): sum_x deg(x)^4.
  (b) the subterm  H <= C  of halves(C,m) in the ready condition of M14, ONE round:
      sum over C in SC, m in fr(C), H in SC of |H| membership tests
      = (sum_C |fr(C)|) * (sum_H |H|).
  (c) the join pairs 2n 9^(n-1) (the note's own count), for reference.

(b) is measured on the objects built by the independent run (checks/audit_A-07_program_rerun.py)
for n = 3, 4, 5 and compared with the closed form n 3^(n-1) 4^n. Then the closed forms are
compared with n^3 9^n for growing n.
Run: python3 -I checks/audit_A-07_work_count.py
"""
import importlib.util
import math
import os
import random

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rr", os.path.join(here, "audit_A-07_program_rerun.py"))
rr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rr)


def closed(n):
    V = 1 << n
    N = V * (n + V // 2)
    four = n * V * (1 << (n - 1)) ** 4 + (V * V // 2) * n ** 4
    sub = n * 3 ** (n - 1) * 4 ** n
    join = 2 * n * 9 ** (n - 1)
    return N, four, sub, join


print("measured on the run (one M14 round, subterm H <= C):")
rng = random.Random(5)
for n in (3, 4, 5):
    t = [0] * (1 << n)
    U, R, gt = rr.gen(n, t, rng)
    m = rr.Machine(U, R)
    assert m.run()
    SC = m.g("SC")
    sfr = sum(len(m.g("fr", C)) for C in SC)
    sH = sum(len(H) for H in SC)
    sdeg4 = sum(len(m.N(x)) ** 4 for x in U)
    N, four, sub, join = closed(n)
    print(f"n={n} N={N} sum|fr|={sfr} (n3^(n-1)={n*3**(n-1)}) sum|H|={sH} (4^n={4**n}) "
          f"subset-tests={sfr*sH} closed={sub}  sum deg^4={sdeg4} closed={four}")

print()
print("closed forms against the claimed total n^3 9^n, and exponents against N:")
print("n  N  four/(n^3 9^n)  subset/(n^3 9^n)  log_N(four)  log_N(subset)  log_N(join)")
for n in (3, 5, 8, 12, 16, 24, 32, 48, 64):
    N, four, sub, join = closed(n)
    c = n ** 3 * 9 ** n
    print(n, N, f"{four / c:.3g}", f"{sub / c:.3g}", f"{math.log(four) / math.log(N):.3f}",
          f"{math.log(sub) / math.log(N):.3f}", f"{math.log(join) / math.log(N):.3f}")
