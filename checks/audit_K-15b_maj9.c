/*
 * Audit of K-15b (run 336). Independent code (does not reuse K-15b_rect.c): is there a De Morgan
 * formula of depth <= 4 for f = maj3 o maj3 on 9 variables (block i = x_{3i}, x_{3i+1}, x_{3i+2})?
 *
 * Functions of 9 variables are split by the 256 true and 256 false inputs of f: (v1, v0), the
 * values on P1 and on P0, 4 words each. S_0 = 18 literals, S_1, S_2 listed in full (sorted,
 * duplicates removed; no dominance pruning). A formula of depth <= 4 with OR at the top is
 * g | h with g, h of depth <= 3 and g, h <= f. Every g <= f of depth <= 3 is: an element of
 * S_2 that is 0 on P0; a|b with a, b such; or a&b with a, b in S_2 and a&b = 0 on P0. All such
 * g (as their 256-bit part on P1) are collected in a hash set, reduced to the maximal ones,
 * and every pair is tested for union = P1. The AND side is the OR side for ~f (De Morgan dual).
 * Memory bound: the hash set holds at most 2^25 entries of 32 bytes (1 GiB); the program stops
 * with "CAP" if more are needed. Lists: |S_2| <= 200000 or stop.
 * Positive control: the argument "ite" replaces f by ite o ite (ite(y0;y1,y2) = y1 if y0 else y2).
 * Build: cc -O2 -o audit_maj9 checks/audit_K-15b_maj9.c.  Usage: audit_maj9 [neg] [ite]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef struct { uint64_t w[8]; } F;   /* w[0..3] values on P1, w[4..7] values on P0 */
static int P1[256], P0[256];
static int cmpF(const void *a, const void *b) { return memcmp(a, b, sizeof(F)); }
static int maj(int w) { return w >= 2; }
static int ITE;
static int ite3(int y) { return (y & 1) ? (y >> 1 & 1) : (y >> 2 & 1); }
static int f9(int x) { if (ITE) { int y = 0; for (int i = 0; i < 3; i++) y |= ite3(x >> (3 * i) & 7) << i; return ite3(y); } int s = 0; for (int i = 0; i < 3; i++) s += maj(__builtin_popcount(x >> (3 * i) & 7)); return maj(s); }

static F *closure(F *s, long n, long *out) {
  F *o = malloc(sizeof(F) * (n + n * (n - 1) + 1)); long k = 0;
  for (long i = 0; i < n; i++) o[k++] = s[i];
  for (long i = 0; i < n; i++) for (long j = i + 1; j < n; j++) {
    F a, b; for (int t = 0; t < 8; t++) { a.w[t] = s[i].w[t] & s[j].w[t]; b.w[t] = s[i].w[t] | s[j].w[t]; }
    o[k++] = a; o[k++] = b;
  }
  qsort(o, k, sizeof(F), cmpF); long m = 0;
  for (long i = 0; i < k; i++) if (!m || memcmp(&o[i], &o[m - 1], sizeof(F))) o[m++] = o[i];
  if (m > 200000) { printf("list too large (%ld); stop\n", m); exit(3); }
  *out = m; return o;
}

#define HBITS 25
static uint64_t (*H)[4]; static unsigned char *Hused; static long Hn;
static void hins(const uint64_t *v) {
  uint64_t h = (v[0] * 0x9E3779B97F4A7C15ULL) ^ (v[1] * 0xC2B2AE3D27D4EB4FULL) ^ (v[2] * 0x165667B19E3779F9ULL) ^ (v[3] * 0x27D4EB2F165667C5ULL);
  uint64_t i = (h ^ (h >> 29)) & ((1ULL << HBITS) - 1);
  while (Hused[i]) { if (!memcmp(H[i], v, 32)) return; i = (i + 1) & ((1ULL << HBITS) - 1); }
  if (Hn >= (1L << HBITS) * 3 / 4) { printf("CAP: hash set full; stop\n"); exit(4); }
  memcpy(H[i], v, 32); Hused[i] = 1; Hn++;
}
static int pc4(const uint64_t *v) { return __builtin_popcountll(v[0]) + __builtin_popcountll(v[1]) + __builtin_popcountll(v[2]) + __builtin_popcountll(v[3]); }
static uint64_t (*K)[4]; static int *Kp;
static int cmpK(const void *a, const void *b) { long i = *(const long *)a, j = *(const long *)b; return Kp[j] - Kp[i]; }

int main(int argc, char **argv) {
  int neg = argc > 1 && !strcmp(argv[1], "neg"), mono = (argc > 1 && !strcmp(argv[argc - 1], "mono"));
  for (int a = 1; a < argc; a++) if (!strcmp(argv[a], "ite")) ITE = 1;   /* positive control: ite o ite (D = 4) */
  int n1 = 0, n0 = 0;
  for (int x = 0; x < 512; x++) { int v = f9(x) ^ neg; if (v) P1[n1++] = x; else P0[n0++] = x; }
  printf("f = %s%s; |P1| = %d, |P0| = %d; %s; OR at the top%s\n", neg ? "~" : "", ITE ? "ite o ite" : "maj3 o maj3", n1, n0, mono ? "monotone" : "De Morgan", neg ? " (= AND at the top for f)" : "");
  F lit[18]; long nl = 0;
  for (int j = 0; j < 9; j++) for (int s = 0; s < (mono ? 1 : 2); s++) {
    F a; memset(&a, 0, sizeof a);
    for (int i = 0; i < 256; i++) { if (((P1[i] >> j) & 1) ^ s) a.w[i >> 6] |= 1ULL << (i & 63); if (((P0[i] >> j) & 1) ^ s) a.w[4 + (i >> 6)] |= 1ULL << (i & 63); }
    lit[nl++] = a;
  }
  long ns1, ns2; F *s1 = closure(lit, nl, &ns1); F *s2 = closure(s1, ns1, &ns2);
  printf("|S_0| = %ld, |S_1| = %ld, |S_2| = %ld\n", nl, ns1, ns2);
  H = calloc(1L << HBITS, 32); Hused = calloc(1L << HBITS, 1);
  if (!H || !Hused) { printf("no memory\n"); return 2; }
  long nz = 0; F *z = malloc(sizeof(F) * ns2);
  for (long i = 0; i < ns2; i++) if (!(s2[i].w[4] | s2[i].w[5] | s2[i].w[6] | s2[i].w[7])) { z[nz++] = s2[i]; hins(s2[i].w); }
  for (long i = 0; i < nz; i++) for (long j = i + 1; j < nz; j++) { uint64_t v[4]; for (int t = 0; t < 4; t++) v[t] = z[i].w[t] | z[j].w[t]; hins(v); }
  for (long i = 0; i < ns2; i++) for (long j = i + 1; j < ns2; j++) {
    const uint64_t *a = s2[i].w, *b = s2[j].w;
    if ((a[4] & b[4]) | (a[5] & b[5]) | (a[6] & b[6]) | (a[7] & b[7])) continue;
    uint64_t v[4]; for (int t = 0; t < 4; t++) v[t] = a[t] & b[t]; hins(v);
  }
  printf("functions g <= f of depth <= 3 (distinct parts on P1): %ld\n", Hn);
  K = malloc(Hn * 32); Kp = malloc(Hn * sizeof(int)); long nk = 0;
  for (long i = 0; i < (1L << HBITS); i++) if (Hused[i]) { memcpy(K[nk], H[i], 32); Kp[nk] = pc4(H[i]); nk++; }
  free(H); free(Hused);
  long *idx = malloc(nk * sizeof(long)); for (long i = 0; i < nk; i++) idx[i] = i;
  qsort(idx, nk, sizeof(long), cmpK);
  long *mx = malloc(nk * sizeof(long)); long nm = 0;
  for (long t = 0; t < nk; t++) {
    const uint64_t *v = K[idx[t]]; int dom = 0;
    for (long q = 0; q < nm && !dom; q++) { const uint64_t *u = K[mx[q]]; if (!((v[0] & ~u[0]) | (v[1] & ~u[1]) | (v[2] & ~u[2]) | (v[3] & ~u[3]))) dom = 1; }
    if (!dom) mx[nm++] = idx[t];
  }
  int full3 = Kp[mx[0]] == 256;
  printf("maximal ones: %ld; depth <= 3: %s\n", nm, full3 ? "yes" : "no");
  long found = 0;
  for (long i = 0; i < nm && !found; i++) for (long j = i; j < nm; j++) {
    const uint64_t *u = K[mx[i]], *v = K[mx[j]];
    if (((u[0] | v[0]) & (u[1] | v[1]) & (u[2] | v[2]) & (u[3] | v[3])) == ~0ULL) { found = 1; break; }
  }
  printf("depth <= 4 with OR at the top: %s\n", found ? "yes" : "no");
  return 0;
}
