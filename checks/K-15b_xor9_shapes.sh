#!/bin/sh
# K-15b (run 295): parity of 9 bits, an upper-bound probe on block-substitution formulas.
# A shape (s_1,...,s_k), sum 9, each s_i <= 4: formulas F(y_1,...,y_k) for parity of k
# variables in which y_i stands for an optimal formula of parity of s_i bits, of depth
# t_i = D(parity_{s_i}) = 0, 2, 4, 4 for s_i = 1, 2, 3, 4 (checks/K-15b_closure4.log).
# The search gives the least depth of such an F (literals of y_i enter at level t_i).
# Depth <= 7 for some shape would give a formula of depth 7 for parity of 9 bits.
# Usage (from the repository root): sh checks/K-15b_xor9_shapes.sh BUILD_DIR [part2|part3|part4]
B="$1"; mkdir -p "$B"
cc -O2 -o "$B/rect" checks/K-15b_rect.c
LOG=checks/K-15b_xor9_shapes.log
if [ "$2" != "part2" ] && [ "$2" != "part3" ] && [ "$2" != "part4" ]; then
echo "# build: cc -O2 -o rect checks/K-15b_rect.c ($(cc --version | head -1)); $(date)" > $LOG
run() { # shape arrivals k
  echo "### shape $1, arrival levels $2" >> $LOG
  K15B_ARR="$2" caffeinate -i timeout 300 /usr/bin/time -p "$B/rect" "xor$3" all dm 8 >> $LOG 2>&1 || echo "stopped (time limit or error)" >> $LOG
}
run "4,4,1" "4,4,0" 3
run "4,3,2" "4,4,2" 3
run "3,3,3" "4,4,4" 3
run "4,3,1,1" "4,4,0,0" 4
run "4,2,2,1" "4,2,2,0" 4
run "3,3,2,1" "4,4,2,0" 4
run "3,2,2,2" "4,2,2,2" 4
run "4,2,1,1,1" "4,2,0,0,0" 5
run "3,3,1,1,1" "4,4,0,0,0" 5
run "3,2,2,1,1" "4,2,2,0,0" 5
run "2,2,2,2,1" "2,2,2,2,0" 5
fi
# Part 2 (run 295): shapes with 5 blocks, levels 0..6 in full and level 7 by meet in the middle
# (valid: every literal arrives by level 4 <= 6). Only "level 7: top not reached" matters here;
# the run is then stopped by its time limit while it prepares level 8.
run2() { # shape arrivals
  echo "### part 2: shape $1, arrival levels $2, full levels up to 6" >> "$B/p2-$1.log"
  K15B_ARR="$2" caffeinate -i timeout 240 "$B/rect" xor5 all dm 6 >> "$B/p2-$1.log" 2>&1 || echo "stopped (time limit or error)" >> "$B/p2-$1.log"
}
if [ "$2" = "part2" ]; then
  run2 "3,3,1,1,1" "4,4,0,0,0" & run2 "3,2,2,1,1" "4,2,2,0,0" & run2 "2,2,2,2,1" "2,2,2,2,0" & wait
  cat "$B/p2-3,3,1,1,1.log" "$B/p2-3,2,2,1,1.log" "$B/p2-2,2,2,2,1.log" >> $LOG
fi
# Part 3 (run 295): the shapes 3,2,2,1,1 and 2,2,2,2,1: levels 0..5 in full, levels 6 and 7 by
# the full table (valid: every literal arrives by level 4 <= 5).
run3() { # shape arrivals
  echo "### part 3: shape $1, arrival levels $2, levels 0..5 in full, 6 and 7 by K-15b_table16" >> "$B/p3-$1.log"
  K15B_ARR="$2" caffeinate -i timeout 600 "$B/rect" xor5 all dm 5 "dump:$B/L5-$1.bin" >> "$B/p3-$1.log" 2>&1 &&
  caffeinate -i timeout 600 /usr/bin/time -p "$B/table16" "$B/L5-$1.bin" 5 >> "$B/p3-$1.log" 2>&1 || echo "stopped (time limit or error)" >> "$B/p3-$1.log"
  rm -f "$B/L5-$1.bin"
}
if [ "$2" = "part3" ]; then
  cc -O2 -o "$B/table16" checks/K-15b_table16.c
  run3 "3,2,2,1,1" "4,2,2,0,0" & run3 "2,2,2,2,1" "2,2,2,2,0" & wait
  cat "$B/p3-3,2,2,1,1.log" "$B/p3-2,2,2,2,1.log" >> $LOG
fi
# Part 4 (run 295): shapes with a block of 5 to 8 bits (depth 6, by checks/K-15b_xor5_table.log
# and the note, section 4), as a check of the remark of the note, section 5: they cannot give 7.
run4() { # shape arrivals k
  echo "### part 4: shape $1, arrival levels $2" >> $LOG
  K15B_ARR="$2" caffeinate -i timeout 120 "$B/rect" "xor$3" all dm 8 2>&1 | grep -E "^(arrival|level [678]|RESULT)" >> $LOG || echo "stopped (time limit or error)" >> $LOG
}
if [ "$2" = "part4" ]; then
  for a in "5,4 6,4 2" "6,3 6,4 2" "7,2 6,2 2" "8,1 6,0 2" "5,3,1 6,4,0 3" "5,2,2 6,2,2 3" "6,2,1 6,2,0 3" "7,1,1 6,0,0 3" \
           "5,2,1,1 6,2,0,0 4" "6,1,1,1 6,0,0,0 4" "5,1,1,1,1 6,0,0,0,0 5"; do
    set -- $a; run4 "$1" "$2" "$3"
  done
fi
