#!/bin/sh
# K-15b: the short runs of K-15b_rect.c (each well under a minute), with their logs.
# Usage (from the repository root): sh checks/K-15b_run_small.sh BUILD_DIR
# Builds checks/K-15b_rect.c into BUILD_DIR (outside the repository), runs every case on all
# inputs (De Morgan), writes checks/K-15b_small.log, and collects the printed formulas into
# checks/K-15b_formulas_small.txt in the format of checks/K-15b_verify.py.
set -e
B="$1"; mkdir -p "$B"
cc -O2 -o "$B/rect" checks/K-15b_rect.c
LOG=checks/K-15b_small.log; FOR=checks/K-15b_formulas_small.txt
echo "# build: cc -O2 -o rect checks/K-15b_rect.c ($(cc --version | head -1))" > $LOG
: > $FOR
run() { # name func points mode full [h]
  echo "### $1: rect $2 $3 $4 $5 $6" >> $LOG
  timeout 600 "$B/rect" $2 $3 $4 $5 $6 > "$B/out.txt"
  cat "$B/out.txt" >> $LOG
  f=$(grep '^FORMULA ' "$B/out.txt" | sed 's/^FORMULA //')
  if [ -n "$f" ]; then printf '%s\t%s\t%s\n' "$1" "$2" "$f" >> $FOR; fi
}
for g in and2 and3 and4 or2 or3 or4 xor2 xor3 xor4 ite maj3 t24; do run "$g" "$g" all dm 4; done
for g in sq_and2 sq_or2 sq_xor2; do run "$g" "$g" all dm 4; done
for g in sq_and3 sq_or3 sq_ite; do run "$g" "$g" all dm 2; done
run sq_maj3_depth4 sq_maj3 all dm 2
run sq_maj3_mono_depth4 sq_maj3 minmax mono 2
python3 checks/K-15b_verify.py $FOR >> $LOG
