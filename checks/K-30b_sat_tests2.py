#!/usr/bin/env python3
"""K-30b, second run: what decides the "expect unsat" tests of checks/K-30_tiny_square_depth.py.

The given program (imported unchanged from a copy named tiny_square_depth.py in the working
directory) calls encode(...) with its option dicts; encode has the default each_var=True
(line 103), so "every variable occurs at least once" is added in every test (lines 146, 161-163).

For each of the 8 small tests of the given stage "sanity", with the options exactly as there:
  (a) the full CNF;
  (b) only the clauses that mention no node-value variable (one-hot leaves, occurrence and
      counting clauses, the root gate unit): if (b) is unsat, the test is decided by counting
      leaves, without any gate clause.
Then each test again with each_var=False and minima=None (root_or, lex, blocks kept as given):
  (c) the full CNF, and (d) its clauses that mention no node-value variable: where (d) is sat
      and (c) is unsat, the gate clauses decide the test.
Cases: 8 tests x 4 variants = 32 CNFs, each with at most 16 leaves on at most 16 inputs.
Run: uv run --with python-sat python K-30b_sat_tests2.py
"""
import tiny_square_depth as T
from pysat.solvers import Solver


def solve(clauses):
    s = Solver(name="cadical195", bootstrap_with=clauses)
    ok = s.solve()
    s.delete()
    return "sat" if ok else "unsat"


def main():
    maj3 = T.table_of(lambda b: sum(b) >= 2, 3)
    xor3 = T.table_of(lambda b: sum(b) % 2 == 1, 3)
    and3 = T.table_of(lambda b: sum(b) == 3, 3)
    t24 = T.table_of(lambda b: sum(b) >= 2, 4)
    lexonly = dict(root_or=False, lex=True, blocks=None, minima=None)
    m3 = dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 5)])
    x3 = dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 9)])
    t4 = dict(root_or=False, lex=True, blocks=[[0, 1, 2, 3]], minima=[((0, 1, 2, 3), 8)])
    tests = [   # as in the given stage "sanity", lines 362 to 369
        ("AND3 depth 1", and3, 3, 1, lexonly, "unsat"),
        ("AND3 depth 2", and3, 3, 2, lexonly, "sat"),
        ("MAJ3 depth 2", maj3, 3, 2, m3, "unsat"),
        ("MAJ3 depth 3", maj3, 3, 3, m3, "sat"),
        ("XOR3 depth 3", xor3, 3, 3, x3, "unsat"),
        ("XOR3 depth 4", xor3, 3, 4, x3, "sat"),
        ("T2of4 depth 2", t24, 4, 2, t4, "unsat"),
        ("T2of4 depth 3", t24, 4, 3, t4, "sat"),
    ]
    print("test            expect  (a) full  (b) counting only        (c) each_var=False, minima=None  (d) its counting part")
    for name, tab, n, d, opts, exp in tests:
        E, t, sel, val, inner, leaves = T.encode(tab, n, d, T.all_lits(n), **opts)
        vv = set(val.values())
        cnt_only = [c for c in E.clauses if not any(abs(l) in vv for l in c)]
        a = solve(E.clauses)
        b = solve(cnt_only)
        o2 = dict(opts)
        o2["minima"] = None
        E2, _, _, val2, _, _ = T.encode(tab, n, d, T.all_lits(n), each_var=False, **o2)
        vv2 = set(val2.values())
        c = solve(E2.clauses)
        dd = solve([cl for cl in E2.clauses if not any(abs(l) in vv2 for l in cl)])
        print("%-15s %-7s %-9s %-6s (%4d of %4d clauses)  %-30s %s" % (name, exp, a, b, len(cnt_only), len(E.clauses), c, dd))


if __name__ == "__main__":
    main()
