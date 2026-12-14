#!/bin/sh
# K-15b (run 295): the medium runs (each under 15 minutes), with their logs.
# Usage (from the repository root): sh checks/K-15b_run_medium.sh BUILD_DIR
# BUILD_DIR must be outside the repository. Memory: up to about 9 GB (sq_maj3 De Morgan).
# How the filed logs were made: run 295 ran these same commands by hand, in parallel, in its
# scratch folder, and copied each output into the log named here (lines of /usr/bin/time -l
# kept for time and memory, its other counters dropped). This script itself was not run as a
# whole. Running it reproduces the logs up to the times.
set -e
B="$1"; mkdir -p "$B"
cc -O2 -o "$B/rect" checks/K-15b_rect.c
cc -O2 -o "$B/table16" checks/K-15b_table16.c
T="caffeinate -i timeout 840"
# 1. parity of 5: levels 0..3 in full, levels 4 and 5 by the full table (2^32 bits)
{ echo "# build: cc -O2 (rect, table16) ($(cc --version | head -1))"
  $T "$B/rect" xor5 all dm 3 "dump:$B/xor5_L3.bin"
  $T /usr/bin/time -l "$B/table16" "$B/xor5_L3.bin" 3
  echo "# control: parity of x0..x3 read on 5 variables (depth 4), from level 2 and from level 3"
  $T "$B/rect" xor4p5 all dm 2 "dump:$B/c2.bin"; $T "$B/table16" "$B/c2.bin" 2
  $T "$B/rect" xor4p5 all dm 3 "dump:$B/c3.bin"; $T "$B/table16" "$B/c3.bin" 3
} > checks/K-15b_xor5_table.log 2>&1
# 2. parity of 5 again: levels 4 and 5 by meet in the middle, both sides (independent of table16)
$T /usr/bin/time -l "$B/rect" xor5 all dm 3 > checks/K-15b_xor5_mitm.log 2>&1 || true
# 3. majority of 3 composed: monotone, minimal true and maximal false points (exact for D_m)
$T /usr/bin/time -l "$B/rect" sq_maj3 minmax mono 3 > checks/K-15b_maj3_mono.log 2>&1 || true
# 4. majority of 3 composed: De Morgan on the same 54 points (a lower bound for D)
$T /usr/bin/time -l "$B/rect" sq_maj3 minmax dm 3 > checks/K-15b_maj3_dm54.log 2>&1 || true
