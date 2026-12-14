/* maj3sq_mono_depth.c
 *
 * Question: does F = MAJ3 <> MAJ3 (majority of three majorities of three, 9 variables)
 * have a MONOTONE formula (AND, OR, fan-in 2, variables at the leaves) of depth 5?
 *
 * Method (exhaustive, no SAT solver):
 *  - A monotone function g equals F iff g = 1 on the 27 minimal ones of F and g = 0 on the
 *    27 maximal zeros of F.  So g is represented by a 54-bit signature (alpha, beta):
 *    alpha = set of minimal ones accepted, beta = set of maximal zeros accepted (errors).
 *    Signatures of AND / OR are the bitwise AND / OR of signatures.
 *  - S_r = signatures of monotone formulas of depth <= r.  S_0 .. S_3 are computed in full.
 *  - F has depth <= 5 iff F = g1 OR g2 (the AND case is dual, F is self-dual) with g1, g2 of
 *    depth <= 4, beta(g1) = beta(g2) = 0 and alpha(g1) | alpha(g2) = everything.
 *    A depth-4 function with beta = 0 is p OR q (p, q in S_3, both beta = 0)   [set G_or]
 *    or p AND q (p, q in S_3, beta(p) & beta(q) = 0)                           [set G_and].
 *  - The program computes the largest alpha in G_or, searches G_and for all alpha with at
 *    least T accepted minimal ones, and, if any exist, looks for a partner covering the rest.
 *
 * Build:  gcc -O3 -march=native -fopenmp -o maj3sq_mono_depth maj3sq_mono_depth.c
 * Run:    ./maj3sq_mono_depth [time limit in seconds, default 240] [threshold T, default 14]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <omp.h>
typedef uint64_t u64;
typedef uint32_t u32;
#define A27 ((1ULL << 27) - 1)
static inline u32 al(u64 s) { return (u32)(s & A27); }
static inline u32 be(u64 s) { return (u32)(s >> 27); }
static inline int pc(u32 x) { return __builtin_popcount(x); }
static int cmp(const void *a, const void *b) {
    u64 x = *(const u64 *)a, y = *(const u64 *)b;
    return x < y ? -1 : x > y;
}
static size_t uniq(u64 *a, size_t n) {
    if (!n) return 0;
    qsort(a, n, 8, cmp);
    size_t m = 1;
    for (size_t i = 1; i < n; i++) if (a[i] != a[m - 1]) a[m++] = a[i];
    return m;
}
static u64 *closure(const u64 *S, size_t n, size_t *out) {
    size_t cap = n * n + n + 1, k = 0;
    u64 *T = malloc(cap * 8);
    if (!T) { fprintf(stderr, "out of memory (%zu entries)\n", cap); exit(2); }
    for (size_t i = 0; i < n; i++) {
        T[k++] = S[i];
        for (size_t j = i + 1; j < n; j++) { T[k++] = S[i] & S[j]; T[k++] = S[i] | S[j]; }
    }
    *out = uniq(T, k);
    return T;
}
static int has(const u64 *S, size_t n, u64 x) { return bsearch(&x, S, n, 8, cmp) != NULL; }
static int maj3(int b) { return pc((u32)b) >= 2; }

int main(int argc, char **argv) {
    double TL = argc > 1 ? atof(argv[1]) : 240.0;
    double t0 = omp_get_wtime();
    int pts1[27], pts0[27], n1 = 0, n0 = 0;
    int pr[3][2] = {{0, 1}, {0, 2}, {1, 2}};
    for (int a = 0; a < 3; a++) for (int b = a + 1; b < 3; b++)
        for (int p = 0; p < 3; p++) for (int q = 0; q < 3; q++)
            pts1[n1++] = (1 << (3 * a + pr[p][0])) | (1 << (3 * a + pr[p][1])) |
                         (1 << (3 * b + pr[q][0])) | (1 << (3 * b + pr[q][1]));
    for (int c = 0; c < 3; c++) {
        int a = (c + 1) % 3, b = (c + 2) % 3;
        for (int j = 0; j < 3; j++) for (int k = 0; k < 3; k++)
            pts0[n0++] = (7 << (3 * c)) | (1 << (3 * a + j)) | (1 << (3 * b + k));
    }
    /* check the points against the definition of F */
    for (int k = 0; k < 27; k++) {
        int x = pts1[k], y = pts0[k];
        int fx = maj3(maj3(x & 7) | (maj3((x >> 3) & 7) << 1) | (maj3((x >> 6) & 7) << 2));
        int fy = maj3(maj3(y & 7) | (maj3((y >> 3) & 7) << 1) | (maj3((y >> 6) & 7) << 2));
        if (!fx || fy) { printf("point check FAILED\n"); return 1; }
        for (int v = 0; v < 9; v++) {
            if ((x >> v) & 1) { int z = x & ~(1 << v);
                if (maj3(maj3(z & 7) | (maj3((z >> 3) & 7) << 1) | (maj3((z >> 6) & 7) << 2))) { printf("minimality FAILED\n"); return 1; } }
            if (!((y >> v) & 1)) { int z = y | (1 << v);
                if (!maj3(maj3(z & 7) | (maj3((z >> 3) & 7) << 1) | (maj3((z >> 6) & 7) << 2))) { printf("maximality FAILED\n"); return 1; } }
        }
    }
    printf("points: 27 minimal ones, 27 maximal zeros, checked against the definition\n");
    u64 S0[9];
    for (int v = 0; v < 9; v++) {
        u64 s = 0;
        for (int k = 0; k < 27; k++) {
            if ((pts1[k] >> v) & 1) s |= 1ULL << k;
            if ((pts0[k] >> v) & 1) s |= 1ULL << (27 + k);
        }
        S0[v] = s;
    }
    size_t n1s, n2s, n3s;
    u64 *S1 = closure(S0, 9, &n1s);
    u64 *S2 = closure(S1, n1s, &n2s);
    u64 *S3 = closure(S2, n2s, &n3s);
    printf("signatures: depth<=1: %zu   depth<=2: %zu   depth<=3: %zu   (%.1f s)\n", n1s, n2s, n3s, omp_get_wtime() - t0);
    /* sanity: the inner majorities are in S_3, and the textbook depth-6 formula has the target signature */
    u64 sg[3];
    for (int b = 0; b < 3; b++) {
        u64 s = 0;
        for (int k = 0; k < 27; k++) {
            if (maj3((pts1[k] >> (3 * b)) & 7)) s |= 1ULL << k;
            if (maj3((pts0[k] >> (3 * b)) & 7)) s |= 1ULL << (27 + k);
        }
        sg[b] = s;
        printf("  MAJ3(block %d): in S_3: %s  in S_2: %s  accepts %d ones, %d zeros\n", b,
               has(S3, n3s, s) ? "yes" : "NO", has(S2, n2s, s) ? "YES(?)" : "no", pc(al(s)), pc(be(s)));
    }
    u64 comp = (sg[0] & sg[1]) | (sg[2] & (sg[0] | sg[1]));
    printf("  composed depth-6 formula: signature is the target: %s\n", comp == A27 ? "yes" : "NO");
    u64 target = A27;
    printf("  target in S_3: %s\n", has(S3, n3s, target) ? "YES" : "no");

    /* G_or */
    size_t nz = 0; u32 *Z = malloc(n3s * 4);
    for (size_t i = 0; i < n3s; i++) if (be(S3[i]) == 0) Z[nz++] = al(S3[i]);
    int mz = 0, mor = 0;
    for (size_t i = 0; i < nz; i++) if (pc(Z[i]) > mz) mz = pc(Z[i]);
    for (size_t i = 0; i < nz; i++) for (size_t j = i; j < nz; j++) { int c = pc(Z[i] | Z[j]); if (c > mor) mor = c; }
    printf("depth<=3 functions below F (no accepted zero): %zu, best accepts %d of 27 ones\n", nz, mz);
    printf("depth<=4 with top OR below F: best accepts %d of 27 ones\n", mor);

    /* G_and: pairs p, q in S_3 with disjoint error sets */
    int T = 27 - mor < 14 ? 27 - mor : 14;
    if (T < 1) T = 1;
    if (argc > 2) T = atoi(argv[2]);   /* optional: another threshold, to find the exact maximum */
    size_t np = 0, nq = 0;
    u32 *PA = malloc(n3s * 4), *PB = malloc(n3s * 4), *QA = malloc(n3s * 4), *QB = malloc(n3s * 4);
    for (size_t i = 0; i < n3s; i++) {
        u32 a = al(S3[i]), b = be(S3[i]);
        if (pc(a) >= T) { QA[nq] = a; QB[nq] = b; nq++; if (pc(b) <= 13) { PA[np] = a; PB[np] = b; np++; } }
    }
    printf("threshold T = %d accepted ones; candidates: %zu with at most 13 errors, %zu in all; pair checks: %.3g\n",
           T, np, nq, (double)np * (double)nq);
    fflush(stdout);
    int best = 0; size_t found = 0, capL = 1 << 20, nL = 0; int aborted = 0;
    u32 *Lst = malloc(capL * 4);
    double t1 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 16)
    for (size_t i = 0; i < np; i++) {
        if (aborted) continue;
        if ((i & 255) == 0 && omp_get_wtime() - t1 > TL) { aborted = 1; continue; }
        u32 pa = PA[i], pb = PB[i];
        int lb = 0; size_t lf = 0;
        for (size_t j = 0; j < nq; j++) {
            if (pb & QB[j]) continue;
            int c = pc(pa & QA[j]);
            if (c > lb) lb = c;
            if (c >= T) {
                lf++;
                #pragma omp critical
                { if (nL < capL) Lst[nL++] = pa & QA[j]; }
            }
        }
        #pragma omp critical
        { if (lb > best) best = lb; found += lf; }
    }
    printf("pair search %s after %.1f s: among candidates accepting at least T = %d ones, the best top-AND depth-4 function below F accepts %d of 27; pairs reaching T: %zu\n",
           aborted ? "ABORTED (time limit)" : "complete", omp_get_wtime() - t1, T, best, found);
    if (argc > 2) { printf("(threshold given on the command line: no verdict printed)\n"); return 0; }
    if (aborted) { printf("RESULT: not settled (time limit)\n"); return 0; }
    if (found == 0) {
        int two_or = 2 * mor >= 27;
        if (!two_or) {
            printf("RESULT: no monotone formula of depth 5 for MAJ3<>MAJ3.\n");
            printf("  reason: a depth-5 formula is g1 OR g2 (or dually AND); a top-OR g accepts at most %d ones,\n", mor);
            printf("  no top-AND g accepts %d or more (so at most %d); two parts accept at most %d < 27.\n", T, T - 1, 2 * (T - 1));
        } else printf("RESULT: needs the OR-OR case (not expected)\n");
        return 0;
    }
    /* second phase: find a partner covering the rest */
    u64 *L64 = malloc(nL * 8);
    for (size_t i = 0; i < nL; i++) L64[i] = Lst[i];
    size_t nd = uniq(L64, nL);
    printf("distinct large top-AND sets: %zu%s\n", nd, nL == capL ? " (list was capped)" : "");
    int witness = 0;
    for (size_t i = 0; i < nd && !witness; i++) {
        u32 R = (u32)(A27 & ~L64[i]);
        for (size_t a = 0; a < nz && !witness; a++) for (size_t b = a; b < nz; b++)
            if (((Z[a] | Z[b]) & R) == R) { witness = 1; break; }
        if (witness) break;
        size_t nc = 0;
        for (size_t j = 0; j < n3s; j++) if ((al(S3[j]) & R) == R) nc++;
        u32 *CB = malloc((nc + 1) * 4); nc = 0;
        for (size_t j = 0; j < n3s; j++) if ((al(S3[j]) & R) == R) CB[nc++] = be(S3[j]);
        for (size_t a = 0; a < nc && !witness; a++) for (size_t b = a; b < nc; b++)
            if (!(CB[a] & CB[b])) { witness = 1; break; }
        free(CB);
        if (omp_get_wtime() - t1 > 3 * TL) { printf("second phase ABORTED (time limit) at %zu of %zu\n", i, nd); printf("RESULT: not settled\n"); return 0; }
    }
    if (witness) printf("RESULT: a monotone formula of depth 5 EXISTS (signature witness found)%s\n", "");
    else if (nL == capL) printf("RESULT: not settled (list capped)\n");
    else printf("RESULT: no monotone formula of depth 5 for MAJ3<>MAJ3 (large top-AND parts exist, none has a partner)\n");
    return 0;
}
