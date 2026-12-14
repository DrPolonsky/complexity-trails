#!/usr/bin/env python3
"""K-30b: run the SAT program checks/K-30_tiny_square_depth.py with ONE worker.

The given program runs two instances side by side (run_batch(par=2)); the memory rule of
this run allows one job at a time.  This wrapper imports the given program unchanged (as a
module, from a copy in the working directory) and calls its own functions with par=1.

Usage (from the scratch folder, where a copy of the program is named tiny_square_depth.py):
  uv run --with python-sat python K-30b_run_sat.py sanity LIMIT_S
  uv run --with python-sat python K-30b_run_sat.py d5ref LIMIT_S     # depth 5, refinement from 54 points
  uv run --with python-sat python K-30b_run_sat.py d5full LIMIT_S    # depth 5, all 512 inputs at once
The log is written by the program itself to tiny_square_depth.log in the working directory.
"""
import sys
import time

import tiny_square_depth as T


def main():

    which = sys.argv[1]
    limit = float(sys.argv[2])
    T.say("=== K-30b wrapper, one worker; stage:", which, "limit per instance %.0f s" % limit,
          time.strftime("%Y-%m-%d %H:%M:%S"))
    maj3 = T.table_of(lambda b: sum(b) >= 2, 3)
    xor3 = T.table_of(lambda b: sum(b) % 2 == 1, 3)
    and3 = T.table_of(lambda b: sum(b) == 3, 3)
    t24 = T.table_of(lambda b: sum(b) >= 2, 4)
    n3 = ["a", "b", "c"]
    n4 = ["a", "b", "c", "d"]
    n9 = ["x%d%d" % (i, j) for i in range(3) for j in range(3)]
    F = T.compose_table(maj3, 3)
    rows = [[3 * i + j for j in range(3)] for i in range(3)]
    cols = [[3 * i + j for i in range(3)] for j in range(3)]
    full = dict(root_or=True, lex=True, blocks=rows, minima=[(r, 5) for r in rows] + [(c, 5) for c in cols])
    lexonly = dict(root_or=False, lex=True, blocks=None, minima=None)
    m3opt = dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 5)])
    x3opt = dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 9)])
    t4opt = dict(root_or=False, lex=True, blocks=[[0, 1, 2, 3]], minima=[((0, 1, 2, 3), 8)])
    mins = [x for x in range(512) if F[x] and all(not F[x & ~(1 << p)] for p in range(9) if (x >> p) & 1)]
    maxs = [x for x in range(512) if not F[x] and all(F[x | (1 << p)] for p in range(9) if not (x >> p) & 1)]
    gen = dict(full)
    gen["start_inputs"] = mins + maxs

    if which == "sanity":
        jobs = [
            ("AND3 depth 1 (expect unsat)", and3, 3, 1, T.all_lits(3), lexonly, n3, "unsat"),
            ("AND3 depth 2 (expect sat)", and3, 3, 2, T.all_lits(3), lexonly, n3, "sat"),
            ("MAJ3 depth 2 (expect unsat)", maj3, 3, 2, T.all_lits(3), m3opt, n3, "unsat"),
            ("MAJ3 depth 3 (expect sat)", maj3, 3, 3, T.all_lits(3), m3opt, n3, "sat"),
            ("XOR3 depth 3 (expect unsat)", xor3, 3, 3, T.all_lits(3), x3opt, n3, "unsat"),
            ("XOR3 depth 4 (expect sat)", xor3, 3, 4, T.all_lits(3), x3opt, n3, "sat"),
            ("T2of4 depth 2 (expect unsat)", t24, 4, 2, T.all_lits(4), t4opt, n4, "unsat"),
            ("T2of4 depth 3 (expect sat)", t24, 4, 3, T.all_lits(4), t4opt, n4, "sat"),
            ("d6 general, refinement from 54 points (expect sat)", F, 9, 6, T.all_lits(9), gen, n9, "sat"),
        ]
        r = T.run_batch([j[:7] for j in jobs], limit_s=limit, par=1)
        bad = {j[0]: r[j[0]]["status"] for j in jobs if r[j[0]]["status"] != j[7]}
        T.say("   sanity:", "all as expected" if not bad else "NOT AS EXPECTED: " + str(bad))
    elif which == "d5ref":
        T.run_batch([("d5 general, all options, refinement from 54 points", F, 9, 5, T.all_lits(9), gen, n9)],
                    limit_s=limit, par=1)
    elif which == "d5full":
        T.run_batch([("d5 general, all options, all 512 inputs", F, 9, 5, T.all_lits(9), full, n9)],
                    limit_s=limit, par=1)
    T.say("=== K-30b wrapper finished after %.0f s" % (time.time() - T.T00))


if __name__ == "__main__":   # the worker processes are started by spawn and re-import this file
    main()
