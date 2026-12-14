#!/usr/bin/env python3
"""audit_K-30_sat_tests.py -- auditor's check of the "expect unsat" tests of
checks/K-30_tiny_square_depth.py (K-30, run 354).

Question: which of the four "expect unsat" tests of the given program are decided by the
leaf-counting clauses alone (one-hot leaves, occurrence counters, each_var, minima), without
any clause on node values (gate clauses, root clauses, leaf-value links, lex)?

Method: build each test's CNF with the given `encode` (imported unchanged from a copy named
tiny_square_depth.py in the working directory), with exactly the options of the given test.
(a) solve it as is; (b) delete every clause that contains a node-value variable val[(v, x)]
or a lex auxiliary, and solve the rest; (c) for AND3 depth 1, also solve with each_var=False.
If (b) is unsat, the test is decided by counting leaves alone.
Cases: 4 tests, 3 CNFs each at most; each CNF has at most a few hundred variables.
Run: uv run --with python-sat python audit_K-30_sat_tests.py   (from the folder of the copy)
"""
import tiny_square_depth as T
from pysat.solvers import Solver

maj3 = T.table_of(lambda b: sum(b) >= 2, 3)
xor3 = T.table_of(lambda b: sum(b) % 2 == 1, 3)
and3 = T.table_of(lambda b: sum(b) == 3, 3)
t24 = T.table_of(lambda b: sum(b) >= 2, 4)
lexonly = dict(root_or=False, lex=True, blocks=None, minima=None)       # as in the given program
m3 = dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 5)])
x3 = dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 9)])
t4 = dict(root_or=False, lex=True, blocks=[[0, 1, 2, 3]], minima=[((0, 1, 2, 3), 8)])
tests = [("AND3 depth 1", and3, 3, 1, lexonly), ("MAJ3 depth 2", maj3, 3, 2, m3),
         ("XOR3 depth 3", xor3, 3, 3, x3), ("T2of4 depth 2", t24, 4, 2, t4)]


def solve(cl):
    s = Solver(name="cadical195", bootstrap_with=cl)
    r = s.solve()
    s.delete()
    return "sat" if r else "unsat"


for name, tab, n, d, opts in tests:
    E, t, sel, val, inner, leaves = T.encode(tab, n, d, T.all_lits(n), **opts)
    valvars = set(val.values())
    # lex auxiliaries: created right after the root/gate part; recover them as the variables
    # that occur only in clauses together with value variables.  Simpler and safe: drop every
    # clause that mentions a value variable, then drop every clause whose variables are not
    # all among those still constrained by counting (sel, occ, totalizer); lex clauses all
    # mention a value variable, so the first rule removes them.
    count_only = [c for c in E.clauses if not any(abs(l) in valvars for l in c)]
    a = solve(E.clauses)
    b = solve(count_only)
    extra = ""
    if name == "AND3 depth 1":
        E2 = T.encode(tab, n, d, T.all_lits(n), each_var=False, **opts)[0]
        extra = "; with each_var=False: %s" % solve(E2.clauses)
    print("%-14s options %s each_var=%s: full CNF %s; only the counting clauses (%d of %d clauses, no value variable): %s%s"
          % (name, opts, "default True", a, len(count_only), len(E.clauses), b, extra))
