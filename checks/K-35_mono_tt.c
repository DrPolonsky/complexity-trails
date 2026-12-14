/* K-35_mono_tt.c  (issue K-35, builder run 366, 14 Dec 2026)
 *
 * Second method for the question "D_m(f<>g) <= 4 ?" for the 25 pairs of K-35.
 * It works with full truth tables on all 512 inputs (512-bit words), not with records on
 * minimal ones and maximal zeros, and it decides the depth-4 question through maximal and
 * minimal elements, not through the bitwise pair test of K-35_mono_compose.c.
 *
 * Conventions as in K-35_mono_compose.c: monotone formulas, AND/OR of fan-in 2, variables
 * at the leaves, no constants, a leaf has depth 0; bit v of the input x is x_v; block i =
 * {x_{3i},x_{3i+1},x_{3i+2}}; (f<>g)(x) = f(g(block 0), g(block 1), g(block 2)).
 *
 * Method, for F = f<>g:
 *  - T_0 = the 9 variables (as 512-bit tables); T_{r+1} = T_r u {a&b, a|b : a,b in T_r}.
 *    T_r is the set of functions of monotone formulas of depth <= r.  T_1, T_2 built in full.
 *  - D_m(F) <= 3 iff F in T_3 iff F in T_2 or F = a&b or a|b for some a,b in T_2.
 *  - B = {t in T_3 : t <= F}, A = {t in T_3 : t >= F}, both collected in full from all
 *    a o b, a,b in T_2 (a = b allowed), in a hash set.
 *  - D_m(F) <= 4 iff F in T_3, or F = t1 | t2 with t1,t2 in T_3 (then both lie in B), or
 *    F = t1 & t2 with t1,t2 in T_3 (then both lie in A).  If t1|t2 = F with t1,t2 in B, then
 *    m1|m2 = F for maximal elements m1 >= t1, m2 >= t2 of B (F >= m1|m2 >= t1|t2 = F); dually
 *    for A with minimal elements.  So the program computes the maximal elements of B and
 *    the minimal elements of A and tests all pairs of them.
 *  - It also checks: no constant function in T_3 (so the empty slot of the hash set, the
 *    zero word, is never a key).
 *  - The sets B and A are built only for the 9 pairs with MAJ3 as f or g (the only pairs
 *    where the formula by substitution has depth > 4).  For the other 16 pairs the program
 *    checks only "F in T_3?".  If B or A passes 3M elements it stops growing and the pair is
 *    reported "not decided"; the program goes on with the next pair.
 *
 * Memory: |T_1| <= 81, |T_2| <= 6561 (array sized 6561 and checked).  Each hash set has 2^22
 * slots of 64 bytes (268 MB each, 537 MB both); a set stops growing at 3M entries (see above).
 * Cases: at most 6561*6562/2 = 21.5M pairs (a,b), two operations each, per target.
 *
 * Build: cc -O3 -o K-35_mono_tt checks/K-35_mono_tt.c
 * Run:   ./K-35_mono_tt
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef uint64_t u64;
typedef struct { u64 w[8]; } T512;

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static T512 tand(T512 a, T512 b) { T512 r; for (int i = 0; i < 8; i++) r.w[i] = a.w[i] & b.w[i]; return r; }
static T512 tor(T512 a, T512 b) { T512 r; for (int i = 0; i < 8; i++) r.w[i] = a.w[i] | b.w[i]; return r; }
static int teq(const T512 *a, const T512 *b) { return !memcmp(a, b, 64); }
static int tle(const T512 *a, const T512 *b) { for (int i = 0; i < 8; i++) if (a->w[i] & ~b->w[i]) return 0; return 1; }
static int tzero(const T512 *a) { for (int i = 0; i < 8; i++) if (a->w[i]) return 0; return 1; }
static int tones(const T512 *a) { for (int i = 0; i < 8; i++) if (a->w[i] != ~0ULL) return 0; return 1; }
static int tpop(const T512 *a) { int c = 0; for (int i = 0; i < 8; i++) c += __builtin_popcountll(a->w[i]); return c; }
static int tcmp(const void *x, const void *y) { return memcmp(x, y, 64); }
static int ucmp(const void *a, const void *b) { u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y; }

/* closure with dedupe by sorting */
static T512 *clos(const T512 *S, size_t n, size_t *out, size_t maxout) {
    size_t cap = n * n + n + 1, k = 0;
    T512 *T = malloc(cap * sizeof(T512));
    if (!T) { printf("out of memory\n"); exit(2); }
    for (size_t i = 0; i < n; i++) {
        T[k++] = S[i];
        for (size_t j = i + 1; j < n; j++) { T[k++] = tand(S[i], S[j]); T[k++] = tor(S[i], S[j]); }
    }
    qsort(T, k, sizeof(T512), tcmp);
    size_t m = k ? 1 : 0;
    for (size_t i = 1; i < k; i++) if (!teq(&T[i], &T[m - 1])) T[m++] = T[i];
    if (m > maxout) { printf("STOP: closure has %zu > %zu elements\n", m, maxout); exit(3); }
    *out = m;
    return T;
}

/* hash set of 512-bit words; the zero word marks an empty slot */
#define HBITS 22
#define HSIZE (1u << HBITS)
#define HMAX 3000000
typedef struct { T512 *slot; size_t n; } HSet;
static u64 hh(const T512 *a) { u64 h = 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 8; i++) { h ^= a->w[i]; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 31; } return h; }
static void hinit(HSet *s) { s->slot = calloc(HSIZE, sizeof(T512)); s->n = 0; if (!s->slot) { printf("out of memory\n"); exit(2); } }
static int overflow;
static void hadd(HSet *s, const T512 *a) {
    if (s->n >= HMAX) { overflow = 1; return; }   /* stop growing; the pair is then reported as not decided */
    size_t i = hh(a) & (HSIZE - 1);
    while (!tzero(&s->slot[i])) { if (teq(&s->slot[i], a)) return; i = (i + 1) & (HSIZE - 1); }
    s->slot[i] = *a; s->n++;
}
static T512 *hlist(HSet *s) { T512 *L = malloc((s->n + 1) * sizeof(T512)); size_t k = 0; for (size_t i = 0; i < HSIZE; i++) if (!tzero(&s->slot[i])) L[k++] = s->slot[i]; return L; }

static int popdesc(const void *x, const void *y) { int a = tpop(x), b = tpop(y); return b - a; }
static int popasc(const void *x, const void *y) { int a = tpop(x), b = tpop(y); return a - b; }
/* maximal elements (dir = 1) or minimal elements (dir = 0) of L[0..n) */
static size_t extremal(T512 *L, size_t n, int dir, T512 *K) {
    qsort(L, n, sizeof(T512), dir ? popdesc : popasc);
    size_t m = 0;
    for (size_t i = 0; i < n; i++) {
        int dom = 0;
        for (size_t j = 0; j < m && !dom; j++) dom = dir ? tle(&L[i], &K[j]) : tle(&K[j], &L[i]);
        if (!dom) K[m++] = L[i];
    }
    return m;
}

static int bit(int tt, int z) { return (tt >> z) & 1; }
static const int REP[5] = {0x80, 0xFE, 0xE8, 0xA8, 0xEA};
static const char *NAME[5] = {"AND3", "OR3", "MAJ3", "x0&(x1|x2)", "x0|(x1&x2)"};

int main(void) {
    double t0 = now();
    T512 V[9];
    for (int v = 0; v < 9; v++) { memset(&V[v], 0, 64); for (int x = 0; x < 512; x++) if ((x >> v) & 1) V[v].w[x >> 6] |= 1ULL << (x & 63); }
    size_t n0 = 9, n1, n2;
    T512 *S0 = malloc(9 * 64); memcpy(S0, V, sizeof V);
    T512 *S1 = clos(S0, n0, &n1, 81);
    T512 *S2 = clos(S1, n1, &n2, 6561);
    printf("T_1: %zu functions, T_2: %zu functions (the same for every target)\n", n1, n2);
    printf("cases per target: %zu pairs (a,b) of T_2 with a <= b in the list, two operations each\n", n2 * (n2 + 1) / 2);
    HSet B, A; hinit(&B); hinit(&A);
    T512 *KB = malloc((size_t)HMAX * 64), *KA = malloc((size_t)HMAX * 64);
    int lo[5][5];
    for (int fi = 0; fi < 5; fi++) for (int gi = 0; gi < 5; gi++) {
        double tp = now();
        int f = REP[fi], g = REP[gi];
        T512 F; memset(&F, 0, 64);
        for (int x = 0; x < 512; x++) {
            int y = 0; for (int i = 0; i < 3; i++) if (bit(g, (x >> (3 * i)) & 7)) y |= 1 << i;
            if (bit(f, y)) F.w[x >> 6] |= 1ULL << (x & 63);
        }
        int in2 = 0, in3 = 0, consts = 0;
        /* the depth-4 phase is run only where the formula of K-35_mono_compose.c has depth > 4,
           that is, for the pairs with MAJ3 as f or g; elsewhere "F not in T_3" is the check */
        int phase4 = (fi == 2 || gi == 2);
        overflow = 0;
        for (size_t i = 0; i < n2; i++) if (teq(&S2[i], &F)) in2 = 1;
        memset(B.slot, 0, (size_t)HSIZE * 64); B.n = 0;
        memset(A.slot, 0, (size_t)HSIZE * 64); A.n = 0;
        for (size_t i = 0; i < n2; i++) for (size_t j = i; j < n2; j++) {
            T512 t[2] = {tand(S2[i], S2[j]), tor(S2[i], S2[j])};
            for (int o = 0; o < 2; o++) {
                if (tzero(&t[o]) || tones(&t[o])) consts++;
                if (teq(&t[o], &F)) in3 = 1;
                if (phase4 && tle(&t[o], &F)) hadd(&B, &t[o]);
                if (phase4 && tle(&F, &t[o])) hadd(&A, &t[o]);
            }
        }
        int res;
        size_t mb = 0, ma = 0, wor = 0, wand = 0;
        if (in3) res = in2 ? 2 : 3;   /* "<= 2" or "== 3"; only used to report */
        else if (!phase4) res = 40;   /* F not in T_3: D_m >= 4; depth-4 phase not run */
        else if (overflow) res = 41;  /* a set passed HMAX: not decided */
        else {
            T512 *LB = hlist(&B), *LA = hlist(&A);
            /* cross-check with K-35_mono_compose.c only (not used for the verdict): the number of
               distinct records of B and of A on the minimal ones and maximal zeros of F; they must
               equal |Z| and |W| printed there */
            {
                int P[64], np1 = 0, np0 = 0, Pz[64];
                for (int x = 0; x < 512; x++) {
                    int fx = (F.w[x >> 6] >> (x & 63)) & 1, mn = fx, mx = !fx;
                    for (int v = 0; v < 9; v++) {
                        int z = x ^ (1 << v), fz = (F.w[z >> 6] >> (z & 63)) & 1;
                        if (((x >> v) & 1) && fz) mn = 0;
                        if (!((x >> v) & 1) && !fz) mx = 0;
                    }
                    if (mn && np1 < 64) P[np1++] = x;
                    if (mx && np0 < 64) Pz[np0++] = x;
                }
                for (int k = 0; k < np0 && np1 + k < 64; k++) P[np1 + k] = Pz[k];
                size_t nr[2];
                for (int side = 0; side < 2; side++) {
                    T512 *L = side ? LA : LB; size_t n = side ? A.n : B.n;
                    u64 *R = malloc((n + 1) * 8);
                    for (size_t i = 0; i < n; i++) { u64 r = 0; for (int k = 0; k < np1 + np0 && k < 64; k++) if ((L[i].w[P[k] >> 6] >> (P[k] & 63)) & 1) r |= 1ULL << k; R[i] = r; }
                    qsort(R, n, 8, ucmp);
                    size_t m = n ? 1 : 0; for (size_t i = 1; i < n; i++) if (R[i] != R[m - 1]) R[m++] = R[i];
                    nr[side] = m; free(R);
                }
                printf("  cross-check: %d minimal ones, %d maximal zeros; distinct records of B: %zu, of A: %zu\n", np1, np0, nr[0], nr[1]);
            }
            mb = extremal(LB, B.n, 1, KB);
            ma = extremal(LA, A.n, 0, KA);
            for (size_t i = 0; i < mb; i++) for (size_t j = i; j < mb; j++) { T512 u = tor(KB[i], KB[j]); if (teq(&u, &F)) wor++; }
            for (size_t i = 0; i < ma; i++) for (size_t j = i; j < ma; j++) { T512 u = tand(KA[i], KA[j]); if (teq(&u, &F)) wand++; }
            free(LB); free(LA);
            res = (wor || wand) ? 4 : 5;
        }
        lo[fi][gi] = res;
        printf("%-11s <> %-11s: F in T_2: %s, F in T_3: %s; constants met: %d; |B| = %zu, |A| = %zu; maximal of B: %zu, minimal of A: %zu; "
               "OR pairs of maximal elements equal to F: %zu, AND pairs of minimal elements: %zu => %s  (%.2f s)\n",
               NAME[fi], NAME[gi], in2 ? "yes" : "no", in3 ? "yes" : "no", consts, B.n, A.n, mb, ma, wor, wand,
               res == 5 ? "D_m >= 5" : res == 4 ? "D_m <= 4 (and >= 4)" : res == 40 ? "D_m >= 4 (depth-4 phase not run)" :
               res == 41 ? "D_m >= 4; depth 4 NOT DECIDED (set too large)" : "D_m <= 3", now() - tp);
        fflush(stdout);
    }
    printf("\nTABLE2 (second method; \">= 5\": no monotone formula of depth <= 4; \"= 4\": not in T_3 and a pair of depth 3 gives F;\n"
           "        \">= 4 (not in T_3)\": no monotone formula of depth <= 3, depth-4 phase not run)\n");
    for (int fi = 0; fi < 5; fi++) for (int gi = 0; gi < 5; gi++)
        printf("TABLE2 %-11s %-11s %s\n", NAME[fi], NAME[gi], lo[fi][gi] == 5 ? ">= 5" : lo[fi][gi] == 4 ? "= 4" :
               lo[fi][gi] == 40 ? ">= 4 (not in T_3)" : lo[fi][gi] == 41 ? ">= 4, depth 4 not decided" : "<= 3");
    printf("total %.2f s\n", now() - t0);
    return 0;
}
