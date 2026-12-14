#!/usr/bin/env python3
"""K-30b: does MAJ3<>MAJ3 have a De Morgan formula of depth 5?  A half-cover test by SAT.

Argument (written out in notes/k/K-30-tiny-squares.md, section 3).  F = MAJ3<>MAJ3 is self-dual,
so a formula of depth <= 5 for F may be taken with an OR at the top: F = g1 OR g2 with D(g_i) <= 4.
Then g_i <= F (g_i is 0 on every zero of F), and g1, g2 together accept every one of F.  Fix a set
Q of ones of F.  One of g1, g2 accepts at least ceil(|Q|/2) points of Q.  So if NO formula g of
depth <= 4 is 0 on every zero of F and accepts at least t = ceil(|Q|/2) points of Q, then D(F) >= 6.
This program asks a SAT solver exactly that question ("half-cover instance").

Encoding: the encoder `encode` of the given program checks/K-30_tiny_square_depth.py (imported,
unchanged) on the inputs Z u Q, Z = all 256 zeros of F (root = 0), with the root constraints on Q
removed and replaced by a totalizer "at least t of the root values on Q are 1".
Options used, each keeps a solution whenever one exists, because the constraint set
{g = 0 on Z, |g^{-1}(1) n Q| >= t} is invariant under the symmetries used:
  lex    : children ordered by their value vectors (gates are commutative);
  blocks : leaf counts sorted inside each block and block totals sorted; valid because Z and Q are
           invariant under the group S3 wr S3 (permutations inside blocks, permutations of blocks).
NOT used: root_or (the dual of g is not of the same kind), each_var and minima (g need not depend
on every variable).
Controls (same code path):
  C1  monotone literals, Z = the 27 maximal zeros, Q = the 27 minimal ones, t = 12: expect sat
      (part (i): the best depth-4 monotone function below F accepts exactly 12);
  C2  the same with t = 13: expect unsat;
  C3  all literals, Z = all zeros, Q = Q81, t = 27: expect sat (MAJ(block0) AND MAJ(block1) accepts
      the 27 points of Q81 with block majorities 110).
Main:
  M1  all literals, Z = all 256 zeros, Q = Q81 (81 ones: every block of weight 1 or 2 and exactly two
      block majorities equal to 1), t = 41.
Usage: uv run --with python-sat python K-30b_half_cover.py STAGE LIMIT_S   (STAGE: controls | main | all1)
Needs a copy of the given program named tiny_square_depth.py in the working directory.
"""
import multiprocessing as mp
import sys
import time

import tiny_square_depth as T


def build(F, d, lits, Z, Q, t, blocks):
    XS = list(Z) + list(Q)
    table = list(F)
    E, tv, sel, val, inner, leaves = T.encode(table, 9, d, lits, root_or=False, lex=True, blocks=blocks,
                                               minima=None, each_var=False, inputs=XS)
    qset = set(Q)
    drop = set()
    for x in Q:
        assert F[x] == 1
        drop.add((val[(1, x)],))
    for x in Z:
        assert F[x] == 0
    before = len(E.clauses)
    E.clauses = [c for c in E.clauses if not (len(c) == 1 and (c[0],) in drop)]
    assert before - len(E.clauses) == len(Q), (before, len(E.clauses), len(Q))
    out = T.totalizer(E, [val[(1, x)] for x in Q])
    if t >= 1:
        E.add(out[t - 1])
    return E, tv, sel, val, inner, leaves


def worker(q, F, d, lits, Z, Q, t, blocks):
    try:
        from pysat.solvers import Solver
        t0 = time.time()
        E, tv, sel, val, inner, leaves = build(F, d, lits, Z, Q, t, blocks)
        s = Solver(name="cadical195", bootstrap_with=E.clauses)
        ok = s.solve()
        out = {"status": "sat" if ok else "unsat", "vars": E.n, "clauses": len(E.clauses), "solve_s": round(time.time() - t0, 1)}
        if ok:
            m = set(x for x in s.get_model() if x > 0)
            gate = {v: ("and" if tv[v] in m else "or") for v in inner}
            leaf = {l: [a for a in lits if sel[(l, a)] in m][0] for l in leaves}
            g = [T.evaluate(gate, leaf, d, x) for x in range(512)]
            out["below_F_on_all_inputs"] = all(g[x] <= F[x] for x in range(512))
            out["zero_on_Z"] = all(g[x] == 0 for x in Z)
            out["accepted_in_Q"] = sum(g[x] for x in Q)
            out["accepted_ones_of_F"] = sum(g[x] for x in range(512) if F[x])
            n9 = ["x%d%d" % (i, j) for i in range(3) for j in range(3)]
            out["formula"] = T.show(gate, leaf, d, n9)
        q.put(out)
    except Exception as ex:
        q.put({"status": "error", "error": repr(ex)[:300]})


def run(label, limit, *args):
    q = mp.Queue()
    p = mp.Process(target=worker, args=(q,) + args)
    t0 = time.time()
    p.start()
    out = None
    while time.time() - t0 < limit:
        try:
            out = q.get(timeout=0.5)
            break
        except Exception:
            if not p.is_alive():
                break
    if out is None:
        p.terminate()
        p.join(5)
        out = {"status": "timeout"}
    else:
        p.join(5)
    out["wall_s"] = round(time.time() - t0, 1)
    T.say("  %-60s %s" % (label, out))
    return out


def main():
    stage = sys.argv[1]
    limit = float(sys.argv[2])
    T.LOGF = "half_cover.log"
    maj3 = T.table_of(lambda b: sum(b) >= 2, 3)
    F = T.compose_table(maj3, 3)
    rows = [[3 * i + j for j in range(3)] for i in range(3)]
    w = lambda x, i: bin((x >> (3 * i)) & 7).count("1")
    mins = [x for x in range(512) if F[x] and all(not F[x & ~(1 << p)] for p in range(9) if (x >> p) & 1)]
    maxs = [x for x in range(512) if not F[x] and all(F[x | (1 << p)] for p in range(9) if not (x >> p) & 1)]
    Zall = [x for x in range(512) if not F[x]]
    Q81 = [x for x in range(512) if all(1 <= w(x, i) <= 2 for i in range(3)) and sum(w(x, i) == 2 for i in range(3)) == 2]
    assert len(mins) == 27 and len(maxs) == 27 and len(Zall) == 256 and len(Q81) == 81
    T.say("=== K-30b half cover, stage %s, limit %.0f s per instance, %s" % (stage, limit, time.strftime("%Y-%m-%d %H:%M:%S")))
    res = {}
    if stage in ("controls", "all1"):
        res["C1"] = run("C1 monotone, 27 max zeros, 27 min ones, t=12 (expect sat)", limit, F, 4, T.pos_lits(9), maxs, mins, 12, rows)
        res["C2"] = run("C2 monotone, 27 max zeros, 27 min ones, t=13 (expect unsat)", limit, F, 4, T.pos_lits(9), maxs, mins, 13, rows)
        res["C3"] = run("C3 De Morgan, all zeros, Q81, t=27 (expect sat)", limit, F, 4, T.all_lits(9), Zall, Q81, 27, rows)
        exp = {"C1": "sat", "C2": "unsat", "C3": "sat"}
        T.say("  controls:", "all as expected" if all(res[k]["status"] == v for k, v in exp.items()) else "NOT AS EXPECTED")
    if stage in ("main", "all1"):
        res["M1"] = run("M1 De Morgan, all zeros, Q81, t=41", limit, F, 4, T.all_lits(9), Zall, Q81, 41, rows)
        if res["M1"]["status"] == "unsat":
            T.say("  M1 unsat: no formula of depth <= 4 that is 0 on every zero of F accepts 41 of Q81;"
                  " so no formula of depth 5 computes F (argument in the note).")
    T.say("=== finished after %.0f s" % (time.time() - T.T00))


if __name__ == "__main__":
    main()
