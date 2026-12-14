/*
 * K-15b (run 295): exact De Morgan depth of every Boolean function of 4 variables, by a
 * full layered closure of truth tables. Independent of K-15b_rect.c.
 *
 * Model: gates AND, OR of fan-in 2; leaves are literals x_j or ~x_j (j = 0..3); no
 * constants; a leaf has depth 0. A truth table is a 16-bit word, bit x = value on input x,
 * where x_j = bit j of x.
 * S_0 = the 8 literals. S_{d+1} = S_d u { g&h, g|h : g, h in S_d }. By induction
 * S_d = { f : D(f) <= d } (a formula of depth d+1 is a gate on two formulas of depth <= d).
 * Every pair (g,h) of S_d is enumerated; nothing is pruned. The loop stops when a layer
 * adds nothing. The constants enter at layer 1 as x & ~x and x | ~x; a constant subformula
 * never lowers the depth of a non-constant function (g|0 = g, g&1 = g, the others are
 * constant), so the depths of non-constant functions are those of the model.
 * A function on fewer variables, read as a function of 4 variables, has the same depth:
 * setting an unused variable to 0 and removing the constants does not raise depth.
 * Build: cc -O2 -o closure4 checks/K-15b_closure4.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

static unsigned char dep[65536];
static uint16_t list[65536];

static uint16_t tt(int (*f)(int)) { uint16_t t = 0; for (int x = 0; x < 16; x++) if (f(x)) t |= 1u << x; return t; }
static int w(int x) { return __builtin_popcount(x & 15); }
static int f_and2(int x) { return (x & 3) == 3; }
static int f_and3(int x) { return (x & 7) == 7; }
static int f_and4(int x) { return (x & 15) == 15; }
static int f_or2(int x) { return (x & 3) != 0; }
static int f_or3(int x) { return (x & 7) != 0; }
static int f_or4(int x) { return (x & 15) != 0; }
static int f_xor2(int x) { return __builtin_popcount(x & 3) & 1; }
static int f_xor3(int x) { return __builtin_popcount(x & 7) & 1; }
static int f_xor4(int x) { return w(x) & 1; }
static int f_ite(int x) { return (x & 1) ? ((x >> 1) & 1) : ((x >> 2) & 1); }
static int f_maj3(int x) { return __builtin_popcount(x & 7) >= 2; }
static int f_t24(int x) { return w(x) >= 2; }
/* base o base for b = 2: block i = variables 2i, 2i+1 */
static int sq(int (*g)(int), int x) { int y = g(x & 3) | (g((x >> 2) & 3) << 1); return g(y); }
static int f_sq_and2(int x) { return sq(f_and2, x); }
static int f_sq_or2(int x) { return sq(f_or2, x); }
static int f_sq_xor2(int x) { return sq(f_xor2, x); }

int main(void) {
  for (int i = 0; i < 65536; i++) dep[i] = 255;
  long n = 0;
  for (int j = 0; j < 4; j++) {
    uint16_t p = 0; for (int x = 0; x < 16; x++) if ((x >> j) & 1) p |= 1u << x;
    uint16_t q = (uint16_t)~p;
    if (dep[p] == 255) { dep[p] = 0; list[n++] = p; }
    if (dep[q] == 255) { dep[q] = 0; list[n++] = q; }
  }
  printf("layer 0: %ld functions\n", n);
  for (int d = 0; d < 16; d++) {
    long m = n;
    for (long i = 0; i < m; i++) for (long k = i; k < m; k++) {
      uint16_t a = list[i] & list[k], o = list[i] | list[k];
      if (dep[a] == 255) { dep[a] = d + 1; list[n++] = a; }
      if (dep[o] == 255) { dep[o] = d + 1; list[n++] = o; }
    }
    printf("layer %d: %ld functions of depth <= %d (added %ld)\n", d + 1, n, d + 1, n - m);
    if (n == m) break;
  }
  struct { const char *name; int (*f)(int); } T[] = {
    {"and2", f_and2}, {"and3", f_and3}, {"and4", f_and4}, {"or2", f_or2}, {"or3", f_or3}, {"or4", f_or4},
    {"xor2", f_xor2}, {"xor3", f_xor3}, {"xor4", f_xor4}, {"ite", f_ite}, {"maj3", f_maj3}, {"t24", f_t24},
    {"sq_and2", f_sq_and2}, {"sq_or2", f_sq_or2}, {"sq_xor2", f_sq_xor2}};
  for (unsigned i = 0; i < sizeof T / sizeof T[0]; i++) {
    uint16_t t = tt(T[i].f);
    printf("D(%s) = %d   (truth table 0x%04x)\n", T[i].name, dep[t], t);
  }
  int mx = 0; for (int i = 1; i < 65535; i++) if (dep[i] > mx) mx = dep[i];
  printf("largest depth of a non-constant function of 4 variables: %d\n", mx);
  return 0;
}
