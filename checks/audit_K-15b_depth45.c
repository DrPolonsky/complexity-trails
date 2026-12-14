/*
 * Audit of K-15b (run 336). Independent code: it does not reuse K-15b_rect.c, K-15b_table16.c
 * or K-15b_closure4.c.
 *
 * Model: gates AND, OR of fan-in 2, leaves x_j or ~x_j, depth of a leaf 0.
 *
 * Part 1 (4 variables). S_d = set of 16-bit truth tables of depth <= d, as a bitmap of 65536
 * bits per layer; S_{d+1} = S_d u {g&h, g|h : g,h in S_d}. Prints D of every base function
 * and of the three squares on 4 variables, the number of functions per layer, and a balanced
 * function of depth 5 (used as the positive control of part 2).
 *
 * Part 2 (5 variables, f balanced, 16 true and 16 false inputs). S_0, S_1, S_2 as sorted
 * lists of 32-bit truth tables. S_3 is not listed: each g&h, g|h with g,h in S_2 (and each
 * element of S_2) is written as the pair (A,B) = (g^{-1}(1) cap P1, g^{-1}(0) cap P0) into a
 * table of 2^32 bits; on all inputs this pair determines g. The table is closed downward.
 * Then u[A] = 1 iff some g of depth <= 4 has A <= g^{-1}(1) <= P1, computed from
 * (a) g = g1|g2: A = A1 u A2 with u3[A1], u3[A2] (u3[A] = (A,P0) in the table);
 * (b) g = g1&g2: some B1 with (A,B1) and (A,P0\B1) in the table.
 * top in level 4 iff u[P1]. A formula of depth 5 with OR at the top exists iff
 * u[A] and u[P1\A] for some A. The AND side is the OR side for the complement of f
 * (De Morgan dual), so the program runs the OR side for f and for ~f.
 * Memory: one table of 2^32 bits (512 MiB); the program stops if |S_2| > 400000.
 * Build: cc -O2 -o audit_depth45 checks/audit_K-15b_depth45.c
 * Usage: audit_depth45 TT5   (TT5 = truth table of f on 5 variables, hex, bit x = f(x))
 *        audit_depth45 part1
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int cmpu(const void *a, const void *b) { uint32_t x = *(const uint32_t *)a, y = *(const uint32_t *)b; return x < y ? -1 : x > y; }

static void part1(void) {
  static unsigned char d[65536];
  memset(d, 255, sizeof d);
  uint16_t lit[8]; int nl = 0;
  for (int j = 0; j < 4; j++) { uint16_t p = 0; for (int x = 0; x < 16; x++) if (x >> j & 1) p |= 1 << x; lit[nl++] = p; lit[nl++] = ~p; }
  for (int i = 0; i < 8; i++) d[lit[i]] = 0;
  for (int lev = 1; lev <= 7; lev++) {
    uint16_t *cur = malloc(65536 * 2); int nc = 0;
    for (int t = 0; t < 65536; t++) if (d[t] < lev) cur[nc++] = t;
    int added = 0;
    for (int i = 0; i < nc; i++) for (int j = 0; j < nc; j++) {
      uint16_t a = cur[i] & cur[j], o = cur[i] | cur[j];
      if (d[a] == 255) { d[a] = lev; added++; }
      if (d[o] == 255) { d[o] = lev; added++; }
    }
    free(cur);
    int tot = 0; for (int t = 0; t < 65536; t++) tot += d[t] <= lev;
    printf("depth <= %d: %d functions (added %d)\n", lev, tot, added);
    if (!added) break;
  }
  /* targets, defined here from scratch: bit x of the table = f(x), x_j = bit j of x */
  const char *nm[] = {"and2","or2","and3","or3","and4","or4","xor2","xor3","xor4","ite(x0;x1,x2)","maj3","T2^4","and2.and2","or2.or2","xor2.xor2"};
  int nt = 15;
  for (int k = 0; k < nt; k++) {
    uint16_t t = 0;
    for (int x = 0; x < 16; x++) {
      int b0 = x & 1, b1 = x >> 1 & 1, b2 = x >> 2 & 1, b3 = x >> 3 & 1, v = 0;
      switch (k) {
        case 0: v = b0 && b1; break; case 1: v = b0 || b1; break;
        case 2: v = b0 && b1 && b2; break; case 3: v = b0 || b1 || b2; break;
        case 4: v = b0 && b1 && b2 && b3; break; case 5: v = b0 || b1 || b2 || b3; break;
        case 6: v = b0 ^ b1; break; case 7: v = b0 ^ b1 ^ b2; break; case 8: v = b0 ^ b1 ^ b2 ^ b3; break;
        case 9: v = b0 ? b1 : b2; break; case 10: v = b0 + b1 + b2 >= 2; break; case 11: v = b0 + b1 + b2 + b3 >= 2; break;
        case 12: v = (b0 && b1) && (b2 && b3); break; case 13: v = (b0 || b1) || (b2 || b3); break; case 14: v = (b0 ^ b1) ^ (b2 ^ b3); break;
      }
      if (v) t |= 1 << x;
    }
    printf("D(%s) = %d\n", nm[k], d[t]);
  }
  int mx = 0, nbal5 = 0; uint16_t bal5 = 0;
  for (int t = 1; t < 65535; t++) { if (d[t] > mx) mx = d[t]; if (d[t] == 5 && __builtin_popcount(t) == 8) { nbal5++; if (!bal5) bal5 = t; } }
  printf("largest depth of a non-constant function of 4 variables: %d\n", mx);
  printf("balanced functions of 4 variables of depth 5: %d; first: 0x%04x\n", nbal5, bal5);
}

static uint64_t *T;
static int P1[16], P0[16];
static uint32_t LA[4][256], LB[4][256];
static inline void mark(uint32_t g) {
  uint32_t A = LA[0][g & 255] | LA[1][g >> 8 & 255] | LA[2][g >> 16 & 255] | LA[3][g >> 24];
  uint32_t B = LB[0][g & 255] | LB[1][g >> 8 & 255] | LB[2][g >> 16 & 255] | LB[3][g >> 24];
  uint64_t idx = ((uint64_t)A << 16) | B;
  T[idx >> 6] |= 1ULL << (idx & 63);
}
static inline int in(uint32_t A, uint32_t B) { uint64_t idx = ((uint64_t)A << 16) | B; return T[idx >> 6] >> (idx & 63) & 1; }

static uint32_t *closure_list(uint32_t *s, long n, long *nout, long cap) {
  uint32_t *o = malloc(sizeof(uint32_t) * (n + 2 * n * n + 1)); long k = 0;
  for (long i = 0; i < n; i++) o[k++] = s[i];
  for (long i = 0; i < n; i++) for (long j = i + 1; j < n; j++) { o[k++] = s[i] & s[j]; o[k++] = s[i] | s[j]; }
  qsort(o, k, 4, cmpu); long m = 0;
  for (long i = 0; i < k; i++) if (!m || o[i] != o[m - 1]) o[m++] = o[i];
  if (m > cap) { fprintf(stderr, "list too large: %ld > %ld; stop\n", m, cap); exit(3); }
  *nout = m; return o;
}

/* OR side for the balanced function with truth table f (32 bits). Returns via prints. */
static void orside(uint32_t f, const char *tag) {
  int n1 = 0, n0 = 0;
  for (int x = 0; x < 32; x++) { if (f >> x & 1) P1[n1++] = x; else P0[n0++] = x; }
  if (n1 != 16 || n0 != 16) { fprintf(stderr, "not balanced\n"); exit(1); }
  memset(LA, 0, sizeof LA); memset(LB, 0, sizeof LB);
  for (int i = 0; i < 16; i++) {
    int x = P1[i]; for (int v = 0; v < 256; v++) if (v >> (x & 7) & 1) LA[x >> 3][v] |= 1u << i;
    int y = P0[i]; for (int v = 0; v < 256; v++) if (!(v >> (y & 7) & 1)) LB[y >> 3][v] |= 1u << i;
  }
  /* for bytes not containing a P0 point, LB must contribute 0; for bytes containing it, the
     entry above sets the bit iff g(y) = 0. Same for LA. */
  uint32_t s0[10]; long n = 0;
  for (int j = 0; j < 5; j++) { uint32_t p = 0; for (int x = 0; x < 32; x++) if (x >> j & 1) p |= 1u << x; s0[n++] = p; s0[n++] = ~p; }
  long n1l, n2l;
  uint32_t *s1 = closure_list(s0, n, &n1l, 400000);
  uint32_t *s2 = closure_list(s1, n1l, &n2l, 400000);
  printf("[%s] |S_0| = %ld, |S_1| = %ld, |S_2| = %ld (functions of 5 variables)\n", tag, n, n1l, n2l);
  memset(T, 0, (size_t)1 << 29);
  for (long i = 0; i < n2l; i++) { mark(s2[i]); for (long j = i + 1; j < n2l; j++) { mark(s2[i] & s2[j]); mark(s2[i] | s2[j]); } }
  long raw = 0; for (size_t i = 0; i < ((size_t)1 << 26); i++) raw += __builtin_popcountll(T[i]);
  printf("[%s] |S_3| = %ld (functions of depth <= 3, counted as pairs (A,B))\n", tag, raw);
  int top3 = in(0xFFFF, 0xFFFF);
  /* downward closure: B is the low 16 bits of the index, A the high 16 */
  for (uint32_t A = 0; A < 65536; A++) {
    uint64_t *r = T + ((size_t)A << 10);
    for (int j = 0; j < 16; j++) {
      if (j < 6) { uint64_t m = 0; for (int b = 0; b < 64; b++) if (!(b >> j & 1)) m |= 1ULL << b;
                   for (int w = 0; w < 1024; w++) r[w] |= (r[w] >> (1 << j)) & m; }
      else { int s = 1 << (j - 6); for (int w = 0; w < 1024; w++) if (!(w & s)) r[w] |= r[w | s]; }
    }
  }
  for (int j = 0; j < 16; j++) for (uint32_t A = 0; A < 65536; A++) if (!(A >> j & 1)) {
    uint64_t *r = T + ((size_t)A << 10), *q = T + ((size_t)(A | 1u << j) << 10);
    for (int w = 0; w < 1024; w++) r[w] |= q[w];
  }
  static unsigned char u3[65536], u4[65536];
  for (uint32_t A = 0; A < 65536; A++) u3[A] = in(A, 0xFFFF);
  long c4 = 0;
  for (uint32_t A = 0; A < 65536; A++) {
    int v = u3[A];
    if (!v) for (uint32_t A1 = A;; A1 = (A1 - 1) & A) { if (u3[A1] && u3[A ^ A1]) { v = 1; break; } if (!A1) break; }
    if (!v) for (uint32_t B1 = 0; B1 < 65536; B1++) if (in(A, B1) && in(A, 0xFFFF ^ B1)) { v = 1; break; }
    u4[A] = v; c4 += v;
  }
  long w5 = -1;
  for (uint32_t A = 0; A < 65536; A++) if (u4[A] && u4[0xFFFF ^ A]) { w5 = A; break; }
  printf("[%s] top at depth <= 3: %s; at depth <= 4: %s; #A with u4 = %ld; depth 5 with OR at the top: %s",
         tag, top3 ? "yes" : "no", u4[0xFFFF] ? "yes" : "no", c4, w5 >= 0 ? "yes" : "no");
  if (w5 >= 0) printf(" (A = 0x%04lx)", w5);
  printf("\n");
  free(s1); free(s2);
}

int main(int argc, char **argv) {
  if (argc < 2) return 1;
  if (!strcmp(argv[1], "part1")) { part1(); return 0; }
  uint32_t f = (uint32_t)strtoul(argv[1], 0, 16);
  T = malloc((size_t)1 << 29);
  if (!T) { fprintf(stderr, "no memory\n"); return 2; }
  printf("f = 0x%08x\n", f);
  orside(f, "f, OR at the top");
  orside(~f, "~f, i.e. AND at the top for f");
  return 0;
}
