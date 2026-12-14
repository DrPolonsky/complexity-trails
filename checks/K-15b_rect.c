/*
 * K-15b: exact least formula depth over a point set, by a closure of maximal rectangles.
 *
 * Model: De Morgan formulas, gates AND/OR of fan-in 2, leaves literals x_j or ~x_j
 * (monotone mode: x_j only), no constants. Depth of a leaf is 0.
 *
 * Let f be a Boolean function on n variables and P a set of inputs; P1 = P cap f^{-1}(1),
 * P0 = P cap f^{-1}(0). For a formula F put rect(F) = (F^{-1}(1) cap P1, F^{-1}(0) cap P0).
 * Then rect(F|G) = (A_F u A_G, B_F n B_G) and rect(F&G) = (A_F n A_G, B_F u B_G), and both
 * operations are monotone in each argument under componentwise inclusion.
 * G_0 = {rect(literal)}; G_{d+1} = G_d u {r|s, r&s : r,s in G_d}, reduced to its maximal
 * elements. By induction the downward closure of G_d is {(A,B) : A <= A_F, B <= B_F for a
 * formula F of depth <= d}. Hence f agrees on P with a formula of depth <= d iff the top
 * (P1,P0) is in G_d. Dropping a dominated element loses nothing, by monotonicity.
 * Every element carries its provenance, so a formula is printed when the top is reached.
 *
 * The last two levels are decided without building them in full (meet in the middle):
 *   top in G_{m+1} iff (r|s = top or r&s = top) for some r,s in G_m;
 *   top in G_{m+2} iff two elements of H_{m+1} = {(A,B) in G_{m+1} : B = P0} have
 *   A u A' = P1, or the dual with K_{m+1} = {(A,B) in G_{m+1} : A = P1}; H_{m+1} is generated
 *   by: elements of G_m with B = P0, r|s with r,s such, and r&s with B_r u B_s = P0.
 *
 * Usage: K-15b_rect FUNC POINTS MODE FULL
 *   FUNC   : and<b> or<b> xor<b> ite maj3 t24, xor4p5 (parity of x0..x3 on 5 variables, a
 *            control case added in run 295), or sq_<base> for base o base (block i =
 *            variables b*i .. b*i+b-1), e.g. sq_xor3, sq_maj3.
 *   POINTS : all | minmax (minimal true and maximal false points; for monotone f)
 *            | w:<list> (inputs of the listed Hamming weights, e.g. w:3,4,5)
 *            | blk:<list> (for sq_ functions: inputs whose every block has a weight in the list)
 *            | khr (for sq_maj3: every block of weight 1 or 2, and 1 or 2 blocks of weight 2;
 *              the sets A_2, B_2 of N25 (b) as computed in the first run, section 4.2)
 *            | list:FILE (run 295: the inputs listed in FILE, one integer per line; the value
 *              of each is f of it)
 *   MODE   : dm (De Morgan) | mono (positive literals only)
 *   FULL   : the largest level m built in full; levels m+1, m+2 by meet in the middle.
 *   [dump:FILE] : optional 5th argument: build levels up to m, write the maximal rectangles
 *            of level m to FILE (pairs of uint32 A,B; only when |P1|,|P0| <= 32) and stop.
 *   [h]    : optional 5th argument: at level m+2 try only the side H (OR at the top). This is
 *            complete when the AND side is the image of the OR side under a symmetry of the
 *            problem (argued in notes/k/K-15b-tiny-bases.md for xor5 and sq_maj3).
 * Arrival times (added in run 295): if the environment variable K15B_ARR = "t0,t1,..." is set,
 *            the literals of variable v enter at level t_v instead of level 0 (variable v then
 *            stands for a subformula of depth t_v). Level d+1 is then built from the pairs of
 *            level d and the literals with t_v = d+1; the same argument shows that level d holds
 *            the maximal rectangles of formulas in which every leaf on v has depth at most
 *            d - t_v. Use it only with FULL at least the largest depth asked (no meet in the
 *            middle: the last two levels do not inject literals).
 * Build: cc -O2 -o K-15b_rect K-15b_rect.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

static int n, NP1, NP0, WA, WB, W, monotone;
static uint32_t P1[1 << 16], P0[1 << 16];

typedef struct { int op, a, b; } Prov;   /* op 0 literal (a var, b neg), 1 copy, 2 or, 3 and */
typedef struct { long cnt; uint64_t *r; int *pc; Prov *pv; } Level;
static Level LV[32];
static int nlev;
static int ARR[32];   /* arrival level of the literals of each variable (run 295); 0 by default */
static void push_literals(void *c, int lev);

static int base_arity(const char *s) {
  if (!strcmp(s, "maj5")) return 5;
  if (!strcmp(s, "xor4p5")) return 5;   /* control (run 295): parity of x0..x3, read on 5 variables */
  if (!strncmp(s, "and", 3) || !strncmp(s, "xor", 3)) return atoi(s + 3);
  if (!strncmp(s, "or", 2)) return atoi(s + 2);
  if (!strcmp(s, "ite") || !strcmp(s, "maj3")) return 3;
  if (!strcmp(s, "t24")) return 4;
  fprintf(stderr, "unknown function %s\n", s); exit(1);
}
static int base_eval(const char *s, uint32_t x, int b) {
  int w = __builtin_popcount(x & ((1u << b) - 1));
  if (!strcmp(s, "xor4p5")) return __builtin_popcount(x & 15) & 1;
  if (!strncmp(s, "and", 3)) return w == b;
  if (!strncmp(s, "or", 2)) return w >= 1;
  if (!strncmp(s, "xor", 3)) return w & 1;
  if (!strcmp(s, "ite")) return (x & 1) ? ((x >> 1) & 1) : ((x >> 2) & 1);
  if (!strcmp(s, "maj3")) return w >= 2;
  if (!strcmp(s, "maj5")) return w >= 3;
  if (!strcmp(s, "t24")) return w >= 2;
  return -1;
}
static const char *FN; static int SQ, BA;
static int feval(uint32_t x) {
  if (!SQ) return base_eval(FN, x, BA);
  uint32_t y = 0;
  for (int i = 0; i < BA; i++) y |= (uint32_t)base_eval(FN, (x >> (BA * i)) & ((1u << BA) - 1), BA) << i;
  return base_eval(FN, y, BA);
}

static inline uint64_t *R(Level *l, long i) { return l->r + i * W; }
static int popc(const uint64_t *r) { int c = 0; for (int k = 0; k < W; k++) c += __builtin_popcountll(r[k]); return c; }
static uint64_t fullA[8], fullB[8];
static int is_topA(const uint64_t *r) { for (int k = 0; k < WA; k++) if (r[k] != fullA[k]) return 0; return 1; }
static int is_topB(const uint64_t *r) { for (int k = 0; k < WB; k++) if (r[WA + k] != fullB[k]) return 0; return 1; }
static int leq(const uint64_t *r, const uint64_t *s) { for (int k = 0; k < W; k++) if (r[k] & ~s[k]) return 0; return 1; }

/* candidates */
typedef struct { long cnt, cap; uint64_t *r; int *pc; Prov *pv; } Cand;
static void cpush(Cand *c, const uint64_t *r, Prov p) {
  if (c->cnt == c->cap) {
    c->cap = c->cap ? 2 * c->cap : 1024;
    c->r = realloc(c->r, c->cap * W * 8); c->pc = realloc(c->pc, c->cap * sizeof(int)); c->pv = realloc(c->pv, c->cap * sizeof(Prov));
    if (!c->r || !c->pc || !c->pv) { fprintf(stderr, "out of memory\n"); exit(2); }
  }
  memcpy(c->r + c->cnt * W, r, W * 8); c->pc[c->cnt] = popc(r); c->pv[c->cnt] = p; c->cnt++;
}
static Cand *SC;
static int cmpidx(const void *x, const void *y) {
  long i = *(const long *)x, j = *(const long *)y;
  if (SC->pc[i] != SC->pc[j]) return SC->pc[j] - SC->pc[i];
  return memcmp(SC->r + i * W, SC->r + j * W, W * 8);
}
/* reduce candidates to maximal elements (an antichain), into a level */
static void reduce(Cand *c, Level *out) {
  long *idx = malloc(c->cnt * sizeof(long));
  for (long i = 0; i < c->cnt; i++) idx[i] = i;
  SC = c; qsort(idx, c->cnt, sizeof(long), cmpidx);
  out->r = malloc((c->cnt + 1) * W * 8); out->pc = malloc((c->cnt + 1) * sizeof(int)); out->pv = malloc((c->cnt + 1) * sizeof(Prov));
  out->cnt = 0;
  for (long t = 0; t < c->cnt; t++) {
    long i = idx[t]; uint64_t *r = c->r + i * W;
    if (t > 0 && !memcmp(r, c->r + idx[t - 1] * W, W * 8)) continue;
    int dom = 0;
    for (long k = 0; k < out->cnt && out->pc[k] > c->pc[i]; k++) if (leq(r, R(out, k))) { dom = 1; break; }
    if (dom) continue;
    memcpy(R(out, out->cnt), r, W * 8); out->pc[out->cnt] = c->pc[i]; out->pv[out->cnt] = c->pv[i]; out->cnt++;
  }
  free(idx);
}
static void combine(const uint64_t *r, const uint64_t *s, uint64_t *o, int isand) {
  for (int k = 0; k < WA; k++) o[k] = isand ? (r[k] & s[k]) : (r[k] | s[k]);
  for (int k = WA; k < W; k++) o[k] = isand ? (r[k] | s[k]) : (r[k] & s[k]);
}
static void next_level(int d) {
  Level *l = &LV[d]; Cand c = {0};
  uint64_t o[16];
  for (long i = 0; i < l->cnt; i++) cpush(&c, R(l, i), (Prov){1, (int)i, 0});
  push_literals(&c, d + 1);
  for (long i = 0; i < l->cnt; i++)
    for (long j = i + 1; j < l->cnt; j++)
      for (int a = 0; a < 2; a++) {
        combine(R(l, i), R(l, j), o, a);
        if (leq(o, R(l, i)) || leq(o, R(l, j))) continue;
        cpush(&c, o, (Prov){a ? 3 : 2, (int)i, (int)j});
      }
  reduce(&c, &LV[d + 1]);
  free(c.r); free(c.pc); free(c.pv);
}
static void pform(int d, long i) {
  Prov p = LV[d].pv[i];
  if (p.op == 0) { printf("%sx%d", p.b ? "~" : "", p.a); return; }
  if (p.op == 1) { pform(d - 1, p.a); return; }
  printf("( "); pform(d - 1, p.a); printf(p.op == 3 ? " & " : " | "); pform(d - 1, p.b); printf(" )");
}

static void push_literals(void *cv, int lev) {
  Cand *c = cv; uint64_t o[16];
  for (int v = 0; v < n; v++) if (ARR[v] == lev)
    for (int neg = 0; neg < (monotone ? 1 : 2); neg++) {
      memset(o, 0, sizeof o);
      for (int i = 0; i < NP1; i++) { int lv = ((P1[i] >> v) & 1) ^ neg; if (lv) o[i / 64] |= 1ULL << (i % 64); }
      for (int i = 0; i < NP0; i++) { int lv = ((P0[i] >> v) & 1) ^ neg; if (!lv) o[WA + i / 64] |= 1ULL << (i % 64); }
      cpush(c, o, (Prov){0, v, neg});
    }
}

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage\n"); return 1; }
  const char *fn = argv[1], *pts = argv[2];
  monotone = !strcmp(argv[3], "mono"); int full = atoi(argv[4]);
  if (!strncmp(fn, "sq_", 3)) { SQ = 1; FN = fn + 3; } else FN = fn;
  BA = base_arity(FN); n = SQ ? BA * BA : BA;
  clock_t t0 = clock();
  NP1 = NP0 = 0;
  int wsel[40] = {0}, usew = 0;
  static unsigned char inlist[1 << 16]; int uselist = 0;
  if (!strncmp(pts, "list:", 5)) {
    FILE *fl = fopen(pts + 5, "r"); unsigned long u; uselist = 1;
    if (!fl) { fprintf(stderr, "cannot open %s\n", pts + 5); return 1; }
    while (fscanf(fl, "%lu", &u) == 1) inlist[u] = 1;
    fclose(fl);
  }
  if (!strncmp(pts, "w:", 2)) { usew = 1; char *s = strdup(pts + 2); for (char *t = strtok(s, ","); t; t = strtok(NULL, ",")) wsel[atoi(t)] = 1; }
  for (uint32_t x = 0; x < (1u << n); x++) {
    int v = feval(x), keep = 1;
    if (usew) keep = wsel[__builtin_popcount(x)];
    if (uselist) keep = inlist[x];
    if (!strncmp(pts, "blk:", 4) || !strcmp(pts, "khr")) {
      int okw[40] = {0}; if (!strcmp(pts, "khr")) { okw[1] = okw[2] = 1; } else { char *s2 = strdup(pts + 4); for (char *t = strtok(s2, ","); t; t = strtok(NULL, ",")) okw[atoi(t)] = 1; }
      int c2 = 0; keep = 1;
      for (int i = 0; i < BA; i++) { int wt = __builtin_popcount((x >> (BA * i)) & ((1u << BA) - 1)); if (!okw[wt]) keep = 0; if (wt == 2) c2++; }
      if (!strcmp(pts, "khr") && (c2 < 1 || c2 > 2)) keep = 0;
    }
    if (!strcmp(pts, "minmax")) {
      keep = 1;
      for (int i = 0; i < n; i++) {
        uint32_t y = x ^ (1u << i);
        if (v && ((x >> i) & 1) && feval(y)) keep = 0;      /* not minimal true */
        if (!v && !((x >> i) & 1) && !feval(y)) keep = 0;   /* not maximal false */
      }
    }
    if (!keep) continue;
    if (v) P1[NP1++] = x; else P0[NP0++] = x;
  }
  WA = (NP1 + 63) / 64; WB = (NP0 + 63) / 64; W = WA + WB;
  for (int k = 0; k < WA; k++) fullA[k] = (k < NP1 / 64) ? ~0ULL : ((1ULL << (NP1 % 64)) - 1);
  for (int k = 0; k < WB; k++) fullB[k] = (k < NP0 / 64) ? ~0ULL : ((1ULL << (NP0 % 64)) - 1);
  printf("function %s on n=%d variables; points %s: |P1|=%d |P0|=%d; mode %s; full levels up to %d\n",
         fn, n, pts, NP1, NP0, monotone ? "monotone" : "De Morgan", full);
  /* level 0 */
  Cand c = {0}; uint64_t o[16];
  if (getenv("K15B_ARR")) {
    char *s3 = strdup(getenv("K15B_ARR")); int v = 0;
    for (char *t = strtok(s3, ","); t && v < n; t = strtok(NULL, ",")) ARR[v++] = atoi(t);
    printf("arrival levels of the literals:"); for (int u = 0; u < n; u++) printf(" %d", ARR[u]); printf("\n");
  }
  push_literals(&c, 0);
  reduce(&c, &LV[0]); free(c.r); free(c.pc); free(c.pv);
  for (int d = 0;; d++) {
    long ti = -1;
    for (long i = 0; i < LV[d].cnt; i++) if (is_topA(R(&LV[d], i)) && is_topB(R(&LV[d], i))) { ti = i; break; }
    printf("level %d: %ld maximal rectangles; top reached: %s  (%.1f s)\n", d, LV[d].cnt, ti >= 0 ? "yes" : "no",
           (double)(clock() - t0) / CLOCKS_PER_SEC);
    fflush(stdout);
    if (ti >= 0) { printf("RESULT exact depth over P = %d\nFORMULA ", d); pform(d, ti); printf("\n"); return 0; }
    if (d == full) break;
    next_level(d);
  }
  if (argc > 5 && !strncmp(argv[5], "dump:", 5)) {
    FILE *fo = fopen(argv[5] + 5, "wb");
    if (W != 2 || NP1 > 32 || NP0 > 32) { fprintf(stderr, "dump needs |P1|,|P0| <= 32\n"); return 1; }
    for (long i = 0; i < LV[full].cnt; i++) { uint32_t ab[2] = {(uint32_t)R(&LV[full], i)[0], (uint32_t)R(&LV[full], i)[1]}; fwrite(ab, 4, 2, fo); }
    fclose(fo); printf("dumped level %d: %ld rectangles to %s\n", full, LV[full].cnt, argv[5] + 5); return 0;
  }
  /* meet in the middle from level m = full */
  int m = full; Level *l = &LV[m];
  /* depth m+1 */
  for (long i = 0; i < l->cnt; i++) for (long j = i + 1; j < l->cnt; j++) for (int a = 0; a < 2; a++) {
    combine(R(l, i), R(l, j), o, a);
    if (is_topA(o) && is_topB(o)) {
      printf("RESULT exact depth over P = %d\nFORMULA ( ", m + 1); pform(m, i); printf(a ? " & " : " | "); pform(m, j); printf(" )\n"); return 0;
    }
  }
  printf("level %d: top not reached (all pairs of level %d tried)  (%.1f s)\n", m + 1, m, (double)(clock() - t0) / CLOCKS_PER_SEC);
  fflush(stdout);
  /* depth m+2: H (B full) and K (A full) */
  int sides = (argc > 5 && !strcmp(argv[5], "h")) ? 1 : 2;
  if (sides == 1) printf("level %d: side H only (OR at the top)\n", m + 2);
  for (int side = 0; side < sides; side++) {      /* side 0: H, combine with OR at top; side 1: K, AND at top */
    Cand h = {0};
    for (long i = 0; i < l->cnt; i++) {
      const uint64_t *r = R(l, i);
      if (side == 0 ? is_topB(r) : is_topA(r)) cpush(&h, r, (Prov){1, (int)i, 0});
    }
    for (long i = 0; i < l->cnt; i++) for (long j = i + 1; j < l->cnt; j++) {
      const uint64_t *r = R(l, i), *s = R(l, j);
      /* side 0: r&s needs B_r u B_s full; r|s needs both B full. side 1 dual. */
      for (int a = 0; a < 2; a++) {
        combine(r, s, o, a);
        if (side == 0 ? is_topB(o) : is_topA(o)) cpush(&h, o, (Prov){a ? 3 : 2, (int)i, (int)j});
      }
    }
    Level hl; reduce(&h, &hl); free(h.r); free(h.pc); free(h.pv);
    LV[m + 1] = hl;
    printf("level %d, %s: %ld maximal rectangles  (%.1f s)\n", m + 1, side == 0 ? "B full" : "A full", hl.cnt,
           (double)(clock() - t0) / CLOCKS_PER_SEC);
    fflush(stdout);
    for (long i = 0; i < hl.cnt; i++) for (long j = i; j < hl.cnt; j++) {
      combine(R(&hl, i), R(&hl, j), o, side);
      if (is_topA(o) && is_topB(o)) {
        printf("RESULT exact depth over P = %d\nFORMULA ( ", m + 2); pform(m + 1, i); printf(side ? " & " : " | "); pform(m + 1, j); printf(" )\n");
        return 0;
      }
    }
    free(hl.r); free(hl.pc); free(hl.pv);
  }
  printf("RESULT depth over P > %d%s  (%.1f s)\n", m + 2, sides == 1 ? " (side H only)" : "", (double)(clock() - t0) / CLOCKS_PER_SEC);
  return 0;
}
