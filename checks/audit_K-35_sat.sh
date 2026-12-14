#!/bin/sh
# audit_K-35_sat.sh  (audit of K-35, run 371, 14 Dec 2026)
# Own method of the auditor for lower bounds: SAT. For a pair f,g and a depth d,
# checks/audit_K-35_own.py writes a CNF for "a complete binary tree of depth d with AND/OR
# gates and variables at the leaves equals f<>g on all 512 inputs" (no reduction to minimal
# ones and maximal zeros is used). A formula of depth <= d pads to such a tree (a leaf x
# becomes x AND x), so UNSAT means D_m(f<>g) > d. kissat decides it; each call is limited to
# 290 s; the whole batch runs under tools/mem_watch.py with a cap of 2 GB.
# A satisfiable instance is decoded and the formula is checked on all 512 inputs.
# Usage: sh checks/audit_K-35_sat.sh <scratch dir> <pair> <depth> [OR]   (pair as MAJ3,A)
S="$1"; P="$2"; D="$3"; T="$4"
F="$S/k35_$(echo $P | tr ',' '_')_d$D$T.cnf"
python3 -I checks/audit_K-35_own.py cnf "$P" "$D" "$F" $T
/opt/homebrew/bin/kissat -q --time=290 "$F" > "$F.out"
R=$?
case $R in
  10) echo "kissat: SATISFIABLE (exit 10)"; python3 -I checks/audit_K-35_own.py decode "$P" "$D" "$F.out" ;;
  20) echo "kissat: UNSATISFIABLE (exit 20): no monotone formula of depth <= $D for $P" ;;
  *)  echo "kissat: NOT DECIDED (exit $R)"; grep -v "^v" "$F.out" | tail -3 ;;
esac
rm -f "$F" "$F.out"
