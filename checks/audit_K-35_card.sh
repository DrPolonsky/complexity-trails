#!/bin/sh
# audit_K-35_card.sh  (audit of K-35, run 371, 14 Dec 2026)
# Own method of the auditor for D_m(MAJ3<>MAJ3) >= 6, used when the direct SAT search at
# depth 5 (audit_K-35_sat.sh) is not decided in its time limit.
# Argument (derived, checked by the auditor): F = MAJ3<>MAJ3 is self-dual (computed in
# audit_K-35_own.py style below); the dual of a formula of depth 5 with top AND is one of
# depth 5 with top OR for F^d = F. With top OR, F = G1 | G2, G_i of depth <= 4, G_i <= F;
# so each G_i is 0 on the 27 maximal zeros, and the two together accept all 27 minimal
# ones, so one accepts at least 14. The CNF of checks/audit_K-35_own.py ("card") asks for
# a complete tree of depth 4 that is 0 on the maximal zeros and 1 on at least K minimal
# ones. UNSAT for K = 14 gives D_m(F) >= 6. K = 12 is a control (expected SAT; the model is
# decoded and checked on all 512 inputs).
# Mode "cardfix" adds two symmetry breakings (see audit_K-35_own.py): G accepts the first
# minimal one (the permutations that keep F act transitively on the minimal ones, checked),
# and at every gate the left child is >= the right child in lexicographic order on the points.
# Usage: sh checks/audit_K-35_card.sh <scratch dir> <K> [card|cardfix]
S="$1"; K="$2"; M="${3:-card}"
F="$S/k35_${M}_K$K.cnf"
python3 -I checks/audit_K-35_own.py "$M" MAJ3,MAJ3 4 "$K" "$F"
/opt/homebrew/bin/kissat -q --time=290 "$F" > "$F.out"
R=$?
case $R in
  10) echo "kissat: SATISFIABLE (exit 10)"; python3 -I checks/audit_K-35_own.py decodecard MAJ3,MAJ3 4 "$K" "$F.out" ;;
  20) echo "kissat: UNSATISFIABLE (exit 20): no depth-4 G <= F accepts $K or more minimal ones" ;;
  *)  echo "kissat: NOT DECIDED (exit $R)"; grep -v "^v" "$F.out" | tail -3 ;;
esac
rm -f "$F" "$F.out"
