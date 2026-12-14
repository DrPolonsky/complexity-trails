/*
 * K-15b: decide depth <= m+1 and depth <= m+2 over a point set with |P1| = |P0| = 16, from the
 * maximal rectangles of level m (file written by K-15b_rect ... dump:FILE), by a full table.
 *
 * T[A][B] (2^32 bits) is the indicator of the downward closure R_m of the dumped rectangles:
 * (A,B) in R_m iff some formula of depth <= m is 1 on A and 0 on B (A subset of P1, B of P0).
 * It is filled by marking the dumped rectangles and closing downward, one bit at a time.
 * Then, for X = P1 (all 16 bits) and Y = P0:
 *   h[A] = 1 iff (A,Y) in R_{m+1}: (A,Y) in R_m; or A = A1 u A2 with (A1,Y),(A2,Y) in R_m;
 *          or Y = B1 u B2 with (A,B1),(A,B2) in R_m (it suffices to take B2 = Y \ B1, by
 *          downward closure).
 *   k[B] = 1 iff (X,B) in R_{m+1}: the dual.
 *   top in R_{m+1} iff h[X] (equivalently k[Y]);
 *   top in R_{m+2} iff h[A] and h[X\A] for some A (OR at the top), or k[B] and k[Y\B] for
 *   some B (AND at the top). Every split is enumerated; nothing is pruned.
 * Build: cc -O2 -o K-15b_table16 K-15b_table16.c.  Usage: K-15b_table16 FILE m
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static uint64_t *T;   /* row A: 1024 words, bit B */
#define ROW(A) (T + ((size_t)(A) << 10))
static inline int get(uint32_t A, uint32_t B) { return (ROW(A)[B >> 6] >> (B & 63)) & 1; }

int main(int argc, char **argv) {
  if (argc < 3) return 1;
  int m = atoi(argv[2]);
  T = calloc((size_t)1 << 26, 8);
  if (!T) { fprintf(stderr, "no memory\n"); return 2; }
  FILE *fi = fopen(argv[1], "rb"); uint32_t ab[2]; long cnt = 0;
  while (fread(ab, 4, 2, fi) == 2) { ROW(ab[0])[ab[1] >> 6] |= 1ULL << (ab[1] & 63); cnt++; }
  fclose(fi);
  printf("read %ld maximal rectangles of level %d\n", cnt, m);
  /* downward closure over the 16 bits of B */
  static const uint64_t msk[6] = {0x5555555555555555ULL, 0x3333333333333333ULL, 0x0F0F0F0F0F0F0F0FULL,
                                  0x00FF00FF00FF00FFULL, 0x0000FFFF0000FFFFULL, 0x00000000FFFFFFFFULL};
  for (uint32_t A = 0; A < 65536; A++) {
    uint64_t *r = ROW(A);
    for (int j = 0; j < 6; j++) for (int k = 0; k < 1024; k++) r[k] |= (r[k] >> (1 << j)) & msk[j];
    for (int j = 6; j < 16; j++) { int s = 1 << (j - 6); for (int k = 0; k < 1024; k++) if (!(k & s)) r[k] |= r[k | s]; }
  }
  /* downward closure over the 16 bits of A */
  for (int j = 0; j < 16; j++)
    for (uint32_t A = 0; A < 65536; A++) if (!(A & (1u << j))) {
      uint64_t *r = ROW(A), *q = ROW(A | (1u << j));
      for (int k = 0; k < 1024; k++) r[k] |= q[k];
    }
  long tot = 0; for (size_t i = 0; i < ((size_t)1 << 26); i++) tot += __builtin_popcountll(T[i]);
  printf("|R_%d| = %ld rectangles (A,B) in the downward closure\n", m, tot);
  const uint32_t X = 0xFFFF, Y = 0xFFFF;
  static unsigned char h0[65536], k0[65536], h[65536], k[65536];
  for (uint32_t A = 0; A < 65536; A++) h0[A] = get(A, Y);
  for (uint32_t B = 0; B < 65536; B++) k0[B] = get(X, B);
  printf("top in R_%d: %s\n", m, get(X, Y) ? "yes" : "no");
  for (uint32_t A = 0; A < 65536; A++) {
    int v = h0[A];
    for (uint32_t A1 = A; !v; A1 = (A1 - 1) & A) { if (h0[A1] && h0[A & ~A1]) v = 1; if (A1 == 0) break; }
    for (uint32_t B1 = 0; !v && B1 < 65536; B1++) if (get(A, B1) && get(A, Y & ~B1)) v = 1;
    h[A] = v;
  }
  for (uint32_t B = 0; B < 65536; B++) {
    int v = k0[B];
    for (uint32_t B1 = B; !v; B1 = (B1 - 1) & B) { if (k0[B1] && k0[B & ~B1]) v = 1; if (B1 == 0) break; }
    for (uint32_t A1 = 0; !v && A1 < 65536; A1++) if (get(A1, B) && get(X & ~A1, B)) v = 1;
    k[B] = v;
  }
  long nh = 0, nk = 0; for (int i = 0; i < 65536; i++) { nh += h[i]; nk += k[i]; }
  printf("level %d: |{A : (A,P0) in R}| = %ld, |{B : (P1,B) in R}| = %ld\n", m + 1, nh, nk);
  printf("top in R_%d: %s (from h), %s (from k)\n", m + 1, h[X] ? "yes" : "no", k[Y] ? "yes" : "no");
  long wa = -1, wb = -1;
  for (uint32_t A = 0; A < 65536 && wa < 0; A++) if (h[A] && h[X & ~A]) wa = A;
  for (uint32_t B = 0; B < 65536 && wb < 0; B++) if (k[B] && k[Y & ~B]) wb = B;
  printf("top in R_%d: %s", m + 2, (wa >= 0 || wb >= 0) ? "yes" : "no");
  if (wa >= 0) printf("; OR at the top, A1 = 0x%04lx, A2 = 0x%04lx", wa, X & ~wa);
  if (wb >= 0) printf("; AND at the top, B1 = 0x%04lx, B2 = 0x%04lx", wb, Y & ~wb);
  printf("\n");
  return 0;
}
