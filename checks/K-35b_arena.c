/* K-35, second run (run 379). Least cost in arena GA-1 (separated messages).
 *
 * Arena (notes/k/game/RULES.md, sec. 8; notes/k/game/G2-excluder.md, part 0):
 * f on m bits, g on n bits, F = f<>g on N = m*n bits. Alice holds X with F(X)=1,
 * Bob holds Y with F(Y)=0. A node has a speaker and a type V or R_k; the bit is a
 * function of the speaker's inner vector a=g(X) (type V) or of row k (type R_k).
 * A leaf answers a cell (i,j); it must have X_ij != Y_ij on every pair that reaches it
 * (mode "all") or on every pair of the hard family H that reaches it (mode "H"):
 * H = pairs with a_i = b_i  =>  X_i = Y_i for every row i.
 *
 * Encoding. A matrix is an integer x < 2^N; row i is (x >> i*n) & (2^n - 1); cell
 * (i,j) is bit i*n+j. An inner vector a has bit i = g(row i). Truth tables: f(a) is
 * bit a of ftt; g(r) is bit r of gtt.
 *
 * State of the search: the pair (A,B) of the sets of Alice's and Bob's inputs that
 * reach a node, each a bit set over the list of Alice's (resp. Bob's) inputs. In mode
 * H the state is normalised: an input with no partner in H on the other side is
 * deleted (it lies in no pair of H at this node nor below, and every split restricts
 * to the remaining inputs). solve(A,B,d) = "some protocol of the arena of depth <= d
 * is legal on the pairs (A x B) (in H)". Recursion: leaf test; otherwise a bit of
 * Alice of type V is a partition of A by the value of a, one of type R_k a partition
 * of A by row k, and the same for Bob. Every partition into two nonempty parts by the
 * value of a (resp. row k) is tried once (the part holding the first present value is
 * the child of bit 0).
 *
 * Memo: open addressing, fixed table of 2^LOGT entries, never moved; a pair is
 * abandoned ("undecided") when the table holds more than 3/4 of its entries.
 *
 * Input lines on stdin:  m n ftt gtt mode dmax tree   (mode 0 = all, 1 = H; tree 0/1)
 * Output per line: RES m n ftt gtt mode cost   (cost = least depth, or -1: > dmax,
 * or -2: table full, or -3: budget of calls spent; then the depth reached is lost), then the tree if asked and found.
 * Tree format, preorder: "N A|B V|R<k> v1,v2,..." = node, speaker, type, the values
 * (inner vectors or row strings, as integers) whose bit is 1; then child 0, child 1.
 * "L i j" = leaf with answer (i,j). "E" = leaf reached by no pair.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#ifndef W
#define W 1
#endif
#ifndef LOGT
#define LOGT 22
#endif
#define TSIZE (1ull << LOGT)

typedef struct { uint64_t w[W]; } set_t;

static int m, n, N, mode;
static int ftt, nmat;
static uint64_t gtt[8]; /* up to 512 bits for n <= 9; we use n <= 3 */
static int xs[2][512], P[2];
static set_t vmask[2][8], rmask[2][3][8], col1[2][9];
static set_t hpart[2][512]; /* hpart[0][x] = Bob inputs y with (x,y) in H; hpart[1][y] = Alice x */
static int full_flag;
static uint64_t calls, budget = 0; /* budget of calls to solve per pair (0 = none); env K35B_BUDGET */

static inline int gval(int r) { return (gtt[r >> 6] >> (r & 63)) & 1; }
static inline int rowv(int x, int i) { return (x >> (i * n)) & ((1 << n) - 1); }
static inline int avec(int x) { int a = 0; for (int i = 0; i < m; i++) a |= gval(rowv(x, i)) << i; return a; }

static inline void s_clear(set_t *s) { memset(s, 0, sizeof *s); }
static inline void s_add(set_t *s, int k) { s->w[k >> 6] |= 1ull << (k & 63); }
static inline int s_has(const set_t *s, int k) { return (s->w[k >> 6] >> (k & 63)) & 1; }
static inline set_t s_and(set_t a, set_t b) { set_t r; for (int i = 0; i < W; i++) r.w[i] = a.w[i] & b.w[i]; return r; }
static inline set_t s_or(set_t a, set_t b) { set_t r; for (int i = 0; i < W; i++) r.w[i] = a.w[i] | b.w[i]; return r; }
static inline set_t s_minus(set_t a, set_t b) { set_t r; for (int i = 0; i < W; i++) r.w[i] = a.w[i] & ~b.w[i]; return r; }
static inline int s_empty(set_t a) { for (int i = 0; i < W; i++) if (a.w[i]) return 0; return 1; }
static inline int s_eq(set_t a, set_t b) { for (int i = 0; i < W; i++) if (a.w[i] != b.w[i]) return 0; return 1; }
static inline int s_sub(set_t a, set_t b) { for (int i = 0; i < W; i++) if (a.w[i] & ~b.w[i]) return 0; return 1; }

/* ---------- memo ---------- */
typedef struct { set_t a, b; uint32_t gen; uint8_t lb, ub, tested; } ent_t;
static ent_t *tab; static uint32_t curgen = 0; static uint64_t used;

static uint64_t hsh(set_t a, set_t b) {
  uint64_t h = 0x9E3779B97F4A7C15ull;
  for (int i = 0; i < W; i++) { h ^= a.w[i]; h *= 0xff51afd7ed558ccdull; h ^= h >> 33; h ^= b.w[i] + 0x632be59bd9b4e019ull; h *= 0xc4ceb9fe1a85ec53ull; h ^= h >> 29; }
  return h;
}
static ent_t *lookup(set_t a, set_t b) {
  uint64_t i = hsh(a, b) & (TSIZE - 1);
  for (;;) {
    ent_t *e = &tab[i];
    if (e->gen != curgen) {
      if (used * 4 >= TSIZE * 3) { full_flag = 1; return NULL; }
      e->gen = curgen; e->a = a; e->b = b; e->lb = 1; e->ub = 255; e->tested = 0; used++; return e;
    }
    if (s_eq(e->a, a) && s_eq(e->b, b)) return e;
    i = (i + 1) & (TSIZE - 1);
  }
}

/* ---------- leaf test ---------- */
static int leaf_cell(set_t A, set_t B) { /* returns cell index, or -1 */
  if (s_empty(A) || s_empty(B)) return N; /* N = reached by no pair */
  if (mode == 0) {
    for (int c = 0; c < N; c++) {
      if (s_sub(A, col1[0][c]) && s_empty(s_and(B, col1[1][c]))) return c;
      if (s_empty(s_and(A, col1[0][c])) && s_sub(B, col1[1][c])) return c;
    }
    return -1;
  }
  set_t U0[9], U1[9];
  for (int c = 0; c < N; c++) { s_clear(&U0[c]); s_clear(&U1[c]); }
  for (int k = 0; k < P[0]; k++) if (s_has(&A, k)) {
    int x = xs[0][k];
    for (int c = 0; c < N; c++) { if ((x >> c) & 1) U1[c] = s_or(U1[c], hpart[0][k]); else U0[c] = s_or(U0[c], hpart[0][k]); }
  }
  for (int c = 0; c < N; c++) {
    set_t B1 = s_and(B, col1[1][c]), B0 = s_minus(B, col1[1][c]);
    if (s_empty(s_and(U1[c], B1)) && s_empty(s_and(U0[c], B0))) return c;
  }
  return -1;
}

static void normalise(set_t *A, set_t *B) {
  if (mode == 0) return;
  for (;;) {
    set_t A2, B2; s_clear(&A2); s_clear(&B2);
    for (int k = 0; k < P[0]; k++) if (s_has(A, k) && !s_empty(s_and(hpart[0][k], *B))) s_add(&A2, k);
    for (int k = 0; k < P[1]; k++) if (s_has(B, k) && !s_empty(s_and(hpart[1][k], A2))) s_add(&B2, k);
    int same = s_eq(A2, *A) && s_eq(B2, *B);
    *A = A2; *B = B2;
    if (same) return;
  }
}

/* ---------- moves ---------- */
/* groups of side s for type t (t = 0: V, t = 1+k: R_k) restricted to S: fills masks
   and values; returns the count of nonempty groups */
static int groups(int s, int t, set_t S, set_t *gm, int *gv) {
  int cnt = 0;
  if (t == 0) { for (int v = 0; v < (1 << m); v++) { set_t q = s_and(S, vmask[s][v]); if (!s_empty(q)) { gm[cnt] = q; gv[cnt] = v; cnt++; } } }
  else { int k = t - 1; for (int v = 0; v < (1 << n); v++) { set_t q = s_and(S, rmask[s][k][v]); if (!s_empty(q)) { gm[cnt] = q; gv[cnt] = v; cnt++; } } }
  return cnt;
}

static int solve(set_t A, set_t B, int d);

/* tries all moves; if found and out != NULL, writes the move */
typedef struct { int side, type; uint32_t sub; int gv[8]; int cnt; } move_t;
static int try_moves(set_t A, set_t B, int d, move_t *out) {
  for (int s = 0; s < 2; s++) for (int t = 0; t <= m; t++) {
    set_t gm[8]; int gv[8];
    int cnt = groups(s, t, s == 0 ? A : B, gm, gv);
    if (cnt < 2) continue;
    /* subsets 'sub' of groups 1..cnt-1 form child 1; group 0 always in child 0 */
    for (uint32_t sub = 1; sub < (1u << (cnt - 1)); sub++) {
      set_t c1; s_clear(&c1);
      for (int q = 1; q < cnt; q++) if ((sub >> (q - 1)) & 1) c1 = s_or(c1, gm[q]);
      set_t S = s == 0 ? A : B, c0 = s_minus(S, c1);
      set_t A0 = A, B0 = B, A1 = A, B1 = B;
      if (s == 0) { A0 = c0; A1 = c1; } else { B0 = c0; B1 = c1; }
      normalise(&A0, &B0); normalise(&A1, &B1);
      if (solve(A0, B0, d - 1) && solve(A1, B1, d - 1)) {
        if (out) { out->side = s; out->type = t; out->sub = sub; out->cnt = cnt; memcpy(out->gv, gv, sizeof gv); }
        return 1;
      }
      if (full_flag) return 0;
    }
  }
  return 0;
}

static int solve(set_t A, set_t B, int d) {
  if (full_flag) return 0;
  if (budget && ++calls > budget) { full_flag = 2; return 0; }
  ent_t *e = lookup(A, B);
  if (!e) return 0;
  if (!e->tested) { e->tested = 1; if (leaf_cell(A, B) >= 0) { e->lb = 0; e->ub = 0; } } /* first visit: leaf test, a leaf is stored as lb = ub = 0 */
  if (e->ub <= d) return 1;
  if (e->lb > d) return 0;
  if (try_moves(A, B, d, NULL)) { if (d < e->ub) e->ub = d; return 1; }
  if (full_flag) return 0;
  if (d + 1 > e->lb) e->lb = d + 1;
  return 0;
}

static void print_tree(set_t A, set_t B, int d) {
  int c = leaf_cell(A, B);
  if (c == N) { printf("E\n"); return; }
  if (c >= 0) { printf("L %d %d\n", c / n, c % n); return; }
  move_t mv;
  if (!try_moves(A, B, d, &mv)) { printf("ERROR\n"); return; }
  printf("N %c ", mv.side == 0 ? 'A' : 'B');
  if (mv.type == 0) printf("V "); else printf("R%d ", mv.type - 1);
  int first = 1;
  for (int q = 1; q < mv.cnt; q++) if ((mv.sub >> (q - 1)) & 1) { printf(first ? "%d" : ",%d", mv.gv[q]); first = 0; }
  printf("\n");
  /* rebuild children */
  set_t gm[8]; int gv[8];
  int cnt = groups(mv.side, mv.type, mv.side == 0 ? A : B, gm, gv);
  (void)cnt;
  set_t c1; s_clear(&c1);
  for (int q = 1; q < mv.cnt; q++) if ((mv.sub >> (q - 1)) & 1) c1 = s_or(c1, gm[q]);
  set_t S = mv.side == 0 ? A : B, c0 = s_minus(S, c1);
  set_t A0 = A, B0 = B, A1 = A, B1 = B;
  if (mv.side == 0) { A0 = c0; A1 = c1; } else { B0 = c0; B1 = c1; }
  normalise(&A0, &B0); normalise(&A1, &B1);
  print_tree(A0, B0, d - 1);
  print_tree(A1, B1, d - 1);
}

static void setup(void) {
  N = m * n; nmat = 1 << N;
  P[0] = P[1] = 0;
  for (int x = 0; x < nmat; x++) { int F = (ftt >> avec(x)) & 1; int s = F ? 0 : 1; xs[s][P[s]++] = x; }
  if (P[0] > 64 * W || P[1] > 64 * W) { fprintf(stderr, "W too small\n"); exit(2); }
  for (int s = 0; s < 2; s++) {
    for (int v = 0; v < 8; v++) s_clear(&vmask[s][v]);
    for (int k = 0; k < 3; k++) for (int v = 0; v < 8; v++) s_clear(&rmask[s][k][v]);
    for (int c = 0; c < 9; c++) s_clear(&col1[s][c]);
    for (int k = 0; k < P[s]; k++) {
      int x = xs[s][k];
      s_add(&vmask[s][avec(x)], k);
      for (int i = 0; i < m; i++) s_add(&rmask[s][i][rowv(x, i)], k);
      for (int c = 0; c < N; c++) if ((x >> c) & 1) s_add(&col1[s][c], k);
    }
  }
  for (int k = 0; k < P[0]; k++) s_clear(&hpart[0][k]);
  for (int k = 0; k < P[1]; k++) s_clear(&hpart[1][k]);
  for (int p = 0; p < P[0]; p++) for (int q = 0; q < P[1]; q++) {
    int x = xs[0][p], y = xs[1][q], ok = 1;
    for (int i = 0; i < m; i++) if (gval(rowv(x, i)) == gval(rowv(y, i)) && rowv(x, i) != rowv(y, i)) ok = 0;
    if (ok) { s_add(&hpart[0][p], q); s_add(&hpart[1][q], p); }
  }
}

int main(void) {
  tab = calloc(TSIZE, sizeof(ent_t));
  if (getenv("K35B_BUDGET")) budget = strtoull(getenv("K35B_BUDGET"), NULL, 10);
  if (!tab) { fprintf(stderr, "no memory\n"); return 2; }
  fprintf(stderr, "table: %llu entries of %zu bytes = %.1f MB\n", (unsigned long long)TSIZE, sizeof(ent_t), TSIZE * sizeof(ent_t) / 1e6);
  int dmax, wanttree; unsigned long long gin;
  while (scanf("%d %d %d %llu %d %d %d", &m, &n, &ftt, &gin, &mode, &dmax, &wanttree) == 7) {
    memset(gtt, 0, sizeof gtt); gtt[0] = gin;
    setup();
    curgen++; used = 0; full_flag = 0; calls = 0;
    set_t A, B; s_clear(&A); s_clear(&B);
    for (int k = 0; k < P[0]; k++) s_add(&A, k);
    for (int k = 0; k < P[1]; k++) s_add(&B, k);
    normalise(&A, &B);
    int cost = -1, lbound = 0; /* lbound: every depth below it is excluded */
    int ubound = -1; /* with K35B_TOPFIRST: depth dmax-1 is tried first, with its own budget */
    if (getenv("K35B_TOPFIRST") && dmax >= 1) {
      if (solve(A, B, dmax - 1)) ubound = dmax - 1;
      full_flag = 0; calls = 0; /* the table keeps only exact facts, so it stays valid */
    }
    for (int d = 0; d <= dmax; d++) {
      if (ubound >= 0 && d == ubound) { cost = d; lbound = d; break; }
      if (solve(A, B, d)) { cost = d; lbound = d; break; }
      if (!full_flag) lbound = d + 1;
      if (full_flag) { cost = -1 - full_flag; break; } /* -2: table full; -3: budget spent */
    }
    printf("RES %d %d %d %llu %d %d entries %llu lb %d ub %d\n", m, n, ftt, gin, mode, cost, (unsigned long long)used, lbound, ubound);
    if (wanttree && cost >= 0) { printf("TREE\n"); print_tree(A, B, cost); printf("END\n"); }
    fflush(stdout);
  }
  return 0;
}
