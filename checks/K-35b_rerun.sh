#!/bin/sh
# K-35, second run (run 379). Reruns every computation of
# notes/k/K-35b-separated-messages-small-cases.md, one job at a time, through the watch.
# Usage: sh checks/K-35b_rerun.sh BUILD_DIR   (from the root of the worktree)
set -e
# Time limits: the runs of run 379 used limits of 3 to 9 minutes; a limit shows in a log
# only when it is reached (K-35b_second32.log). W below uses 10 minutes.
B=${1:?build dir}
W="python3 ../../tools/mem_watch.py run --gb 8 --minutes 10 --"
[ -f ../../tools/mem_watch.py ] || W="python3 tools/mem_watch.py run --gb 8 --minutes 10 --"
W5=$(echo "$W" | sed "s/--minutes 10/--minutes 5/")
cc -O2 -Wall -DW=1 -DLOGT=22 -o $B/arena_w1 checks/K-35b_arena.c
cc -O2 -Wall -DW=1 -DLOGT=24 -o $B/arena_w1_24 checks/K-35b_arena.c
cc -O2 -Wall -DW=1 -DLOGT=25 -o $B/arena_w1_25 checks/K-35b_arena.c
# (2,2): all 196 pairs, both modes
$W python3 checks/K-35b_driver.py 2 2 $B/arena_w1 all > checks/K-35b_run22.log 2>&1
# (3,2): one pair per orbit, both modes, upper bound first, 1e7 calls per pair and mode
K35B_TOPFIRST=1 K35B_BUDGET=10000000 $W python3 checks/K-35b_driver.py 3 2 $B/arena_w1_24 reps > checks/K-35b_run32.log 2>&1
# (2,3): one pair per orbit, both modes, 1e7 calls; then the 28 orbits left, 1.5e7 calls, upper bound first
K35B_BUDGET=10000000 $W python3 checks/K-35b_driver.py 2 3 $B/arena_w1_24 reps > checks/K-35b_run23.log 2>&1
K35B_TOPFIRST=1 K35B_BUDGET=15000000 $W python3 checks/K-35b_driver.py 2 3 $B/arena_w1_25 reps /dev/null 2,5,6,7,8,10,15,16,22,25,26,27,28,30,32,38,45,46,48,49,51,52,53,54,55,56,57,58 > checks/K-35b_run23b.log 2>&1
# tables
python3 checks/K-35b_table.py 2 2 checks/K-35b_run22.log > checks/K-35b_table22.log
python3 checks/K-35b_table.py 3 2 checks/K-35b_run32.log > checks/K-35b_table32.log
# (2,3), mode H only, the orbits with f = xor_2 still open
K35B_ONLY_H=1 K35B_TOPFIRST=1 K35B_BUDGET=60000000 $W python3 checks/K-35b_driver.py 2 3 $B/arena_w1_25 reps /dev/null 46,49,55,57 > checks/K-35b_run23c.log 2>&1
K35B_ONLY_H=1 K35B_TOPFIRST=1 K35B_BUDGET=100000000 $W python3 checks/K-35b_driver.py 2 3 $B/arena_w1_25 reps /dev/null 48,52,53,54,56,51,58 > checks/K-35b_run23d.log 2>&1
python3 checks/K-35b_table.py 2 3 checks/K-35b_run23.log checks/K-35b_run23b.log checks/K-35b_run23c.log checks/K-35b_run23d.log > checks/K-35b_table23.log
# second method
$W python3 checks/K-35b_second.py 2 2 1 1 1 3 1 6 1 7 2 1 2 3 2 6 3 1 3 3 3 6 6 1 6 3 6 6 > checks/K-35b_second22.log 2>&1
# trees of least depth, written by method 1 and run by the evaluator
$W python3 checks/K-35b_dump.py $B/arena_w1 checks/K-35b_trees22.txt 2 2 5 1 1 1 3 1 6 1 7 2 1 2 3 2 6 3 1 3 3 3 6 6 1 6 3 6 6 > checks/K-35b_dump22.log 2>&1
$W python3 checks/K-35b_eval.py checks/K-35b_trees22.txt > checks/K-35b_eval22.log 2>&1
# (3,2): trees of least depth for the 89 orbits, and the evaluator
A32=$(grep "^orbit " checks/K-35b_run32.log | sed -E 's/.* f= *([0-9]+) g= *([0-9]+) .*/\1 \2/' | tr '\n' ' ')
$W python3 checks/K-35b_dump.py $B/arena_w1_24 checks/K-35b_trees32.txt 3 2 7 $A32 > checks/K-35b_dump32.log 2>&1
$W python3 checks/K-35b_eval.py checks/K-35b_trees32.txt > checks/K-35b_eval32.log 2>&1
# (2,3): trees for the 40 exact orbits (upper bound first), and the evaluator
# The 40 pairs exact in both modes before run23c (run 383: fixed list, as filed in
# K-35b_dump23.log; the list built from the final table would hold 44 orbits).
A23="1 1 1 3 1 7 1 15 1 23 1 27 1 30 1 31 1 60 1 61 1 63 1 107 1 111 1 126 1 127 2 1 2 3 2 6 2 7 2 15 2 23 2 25 2 27 2 30 2 60 3 1 3 3 3 6 3 7 3 15 3 22 3 23 3 24 3 25 3 27 3 30 3 60 3 105 6 3 6 15"
K35B_TOPFIRST=1 $W python3 checks/K-35b_dump.py $B/arena_w1_24 checks/K-35b_trees23.txt 2 3 6 $A23 > checks/K-35b_dump23.log 2>&1
$W python3 checks/K-35b_eval.py checks/K-35b_trees23.txt > checks/K-35b_eval23.log 2>&1
for k in 22 32 23; do python3 checks/K-35b_dumpcheck.py checks/K-35b_table$k.log checks/K-35b_dump$k.log > checks/K-35b_dumpcheck$k.log; done
# second method on (3,2), as it was run in run 379: all 89 orbits under a limit of 5
# minutes; the watch stops it. The filed log holds the 40 orbits (0 to 39) that finished
# before the stop; on another machine or load the number that finishes may differ
# (run 383).
$W5 python3 checks/K-35b_second.py 3 2 $A32 > checks/K-35b_second32.log 2>&1 || true
python3 checks/K-35b_compare.py checks/K-35b_table22.log checks/K-35b_second22.log > checks/K-35b_compare22.log
python3 checks/K-35b_compare.py checks/K-35b_table32.log checks/K-35b_second32.log > checks/K-35b_compare32.log
# (2,3): trees for orbits 46, 49, 55, 57, and the evaluator
K35B_TOPFIRST=1 K35B_BUDGET=60000000 $W python3 checks/K-35b_dump.py $B/arena_w1_25 checks/K-35b_trees23c.txt 2 3 5 6 1 6 7 6 27 6 60 > checks/K-35b_dump23c.log 2>&1
python3 checks/K-35b_eval.py checks/K-35b_trees23c.txt > checks/K-35b_eval23c.log
python3 checks/K-35b_dumpcheck.py checks/K-35b_table23.log checks/K-35b_dump23c.log > checks/K-35b_dumpcheck23c.log
# run 383: mode-H trees for the seven exact values c_H of orbits 2, 7, 8, 15, 25, 27, 32 of (2,3)
K35B_ONLY_H=1 K35B_TOPFIRST=1 $W python3 checks/K-35b_dump.py $B/arena_w1_25 checks/K-35b_trees23e.txt 2 3 6 1 6 1 24 1 25 1 105 2 22 2 24 2 105 > checks/K-35b_dump23e.log 2>&1
$W python3 checks/K-35b_eval.py checks/K-35b_trees23e.txt > checks/K-35b_eval23e.log 2>&1
python3 checks/K-35b_dumpcheck.py checks/K-35b_table23.log checks/K-35b_dump23e.log > checks/K-35b_dumpcheck23e.log
# run 383: the grouping of section 4.2, and D, L against notes/k/K-30-tiny-squares.md
python3 checks/K-35b_group.py checks/K-35b_table32.log > checks/K-35b_group32.log
python3 checks/K-35b_k30.py > checks/K-35b_k30.log
