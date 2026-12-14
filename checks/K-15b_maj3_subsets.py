#!/usr/bin/env python3
"""
K-15b (run 295): majority of 3 composed with itself (9 variables, block i = x_{3i}..x_{3i+2}),
De Morgan depth. Lower bounds from subsets of inputs.

For a set P = P1 u P0 of inputs with f = 1 on P1 and f = 0 on P0, |P1| = |P0| = 16:
K-15b_rect (list:FILE) builds levels 0..3 of maximal rectangles over P in full and writes
level 3; K-15b_table16 then decides exactly whether some formula of depth <= 4, <= 5 agrees
with f on P. Every formula computing f agrees with f on P. So "top in R_5: no" for one P
proves D(f) >= 6.

Subsets: drawn with Python's random.Random(seed) from three pools:
  mm  : the 27 minimal true points and the 27 maximal false points;
  blk : inputs whose every block has weight 1 or 2;
  all : all inputs.
Usage: python3 K-15b_maj3_subsets.py BUILD_DIR FIRST_SEED LAST_SEED [WORKERS]
(BUILD_DIR holds the binaries rect and table16, built from checks/K-15b_rect.c and
checks/K-15b_table16.c with cc -O2.)
"""
import os, random, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

def maj(w): return int(w >= 2)
def f(x): return maj(sum(maj(bin((x >> (3 * i)) & 7).count("1")) for i in range(3)))
def blocks(x): return [bin((x >> (3 * i)) & 7).count("1") for i in range(3)]

ALL1 = [x for x in range(512) if f(x)]
ALL0 = [x for x in range(512) if not f(x)]
def minimal_true(x): return f(x) and all(not f(x & ~(1 << i)) for i in range(9) if (x >> i) & 1)
def maximal_false(x): return (not f(x)) and all(f(x | (1 << i)) for i in range(9) if not (x >> i) & 1)
MM1 = [x for x in ALL1 if minimal_true(x)]
MM0 = [x for x in ALL0 if maximal_false(x)]
BLK1 = [x for x in ALL1 if all(w in (1, 2) for w in blocks(x))]
BLK0 = [x for x in ALL0 if all(w in (1, 2) for w in blocks(x))]
assert len(MM1) == len(MM0) == 27
POOLS = {"mm": (MM1, MM0), "blk": (BLK1, BLK0), "all": (ALL1, ALL0)}

def job(args):
    bd, pool, seed = args
    r = random.Random(f"K-15b-{pool}-{seed}")
    p1, p0 = POOLS[pool]
    pts = sorted(r.sample(p1, 16) + r.sample(p0, 16))
    tag = f"{pool}-{seed}"
    lf = os.path.join(bd, f"pts-{tag}.txt"); df = os.path.join(bd, f"L3-{tag}.bin")
    with open(lf, "w") as fh: fh.write("\n".join(map(str, pts)) + "\n")
    a = subprocess.run(["timeout", "600", os.path.join(bd, "rect"), "sq_maj3", "list:" + lf, "dm", "3", "dump:" + df],
                       capture_output=True, text=True)
    if "RESULT exact depth" in a.stdout:   # a formula of depth <= 3 agrees on P: no dump written
        res = [l for l in a.stdout.splitlines() if l.startswith("RESULT")][0]
        return tag, pts, [res], "top in R_5: yes (" + res + ")"
    b = subprocess.run(["timeout", "600", os.path.join(bd, "table16"), df, "3"], capture_output=True, text=True)
    if os.path.exists(df): os.remove(df)
    lines = [l for l in (a.stdout + b.stdout).splitlines() if l.startswith(("level 3", "top in", "function"))]
    r5 = [l for l in lines if l.startswith("top in R_5")]
    return tag, pts, lines, (r5[0] if r5 else "ERROR " + a.stderr + b.stderr)

def main():
    bd = sys.argv[1]; s0, s1 = int(sys.argv[2]), int(sys.argv[3])
    nw = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    jobs = [(bd, pool, s) for s in range(s0, s1 + 1) for pool in ("mm", "blk", "all")]
    found = []
    with ThreadPoolExecutor(nw) as ex:
        for tag, pts, lines, r5 in ex.map(job, jobs):
            print(f"### subset {tag}: points {pts}")
            for l in lines: print("   ", l)
            print(f"    -> {r5}", flush=True)
            if r5.startswith("top in R_5: no"): found.append(tag)
    print(f"subsets with no formula of depth <= 5 agreeing on them: {found if found else 'none'}")

if __name__ == "__main__":
    main()
