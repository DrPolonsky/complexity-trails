/* K-28 (run 345): depth closure of all 65536 functions of 4 variables.
   Mode 0: leaves are the 8 literals and the constants 0, 1 (depth 0): D.
   Mode 1: leaves are the parities x(S), not x(S), S non-empty, and the constants: D_xor.
   S_{d+1} = S_d u {a&b, a|b : a,b in S_d}; every pair enumerated, nothing pruned.
   Output: one line per function, "t D Dxor" (decimal). Independent of K-15b_closure4.c. */
#include <stdio.h>
#include <string.h>
static int lit(int v) { int t = 0; for (int p = 0; p < 16; p++) if ((p >> v) & 1) t |= 1 << p; return t; }
static void closure(int mode, signed char *D) {
  static int S[65536];
  memset(D, -1, 65536);
  D[0] = 0; D[0xFFFF] = 0;
  if (mode == 0) { for (int v = 0; v < 4; v++) { D[lit(v)] = 0; D[0xFFFF ^ lit(v)] = 0; } }
  else { for (int s = 1; s < 16; s++) { int t = 0; for (int v = 0; v < 4; v++) if ((s >> v) & 1) t ^= lit(v); D[t] = 0; D[0xFFFF ^ t] = 0; } }
  for (int d = 0;; d++) {
    int n = 0; for (int t = 0; t < 65536; t++) if (D[t] >= 0) S[n++] = t;
    int added = 0;
    for (int i = 0; i < n; i++) for (int j = i; j < n; j++) {
      int a = S[i] & S[j], o = S[i] | S[j];
      if (D[a] < 0) { D[a] = d + 1; added++; }
      if (D[o] < 0) { D[o] = d + 1; added++; }
    }
    fprintf(stderr, "mode %d layer %d: %d functions of depth <= %d\n", mode, d + 1, n + added, d + 1);
    if (!added) break;
  }
}
int main(void) {
  static signed char D0[65536], D1[65536];
  closure(0, D0); closure(1, D1);
  for (int t = 0; t < 65536; t++) printf("%d %d %d\n", t, D0[t], D1[t]);
  return 0;
}
