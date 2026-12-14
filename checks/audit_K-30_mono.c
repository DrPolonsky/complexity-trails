/* audit_K-30_mono.c -- auditor's own check of N57, claims 1 to 3 (K-30, run 354).
 *
 * Written independently of checks/K-30_maj3sq_mono_depth.c and K-30_maj3sq_mono_check.py.
 * Differences in method: the 54 points are found by brute force over 512 inputs and put in
 * the order zeros-first (bits 0..26 = maximal zeros, bits 27..53 = minimal ones); the
 * closure S_{r+1} = S_r u {s&t, s|t} uses an open-addressing hash set, not sort-and-unique;
 * the top-AND search is the same pair search as in A and B (p with at most 13 errors), coded
 * anew, and it also counts unordered pairs and distinct sets alpha_p & alpha_q.
 * Build: cc -O3 -o audit_K-30_mono audit_K-30_mono.c      Run: ./audit_K-30_mono
 * Cases: |S_3| = 2283029 records (claimed); pair tests 3.4e9, 4.8e9, 1.4e10 for T = 14, 13, 12.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int maj(int b) { return __builtin_popcount(b) >= 2; }
static int F(int x) { return maj(maj(x & 7) | maj((x >> 3) & 7) << 1 | maj((x >> 6) & 7) << 2); }
#define HBITS 23
#define HSIZE (1u << HBITS)
static u64 *H; static size_t hn;
static const u64 EMPTY = ~0ULL;
static void hclear(void) { for (size_t i = 0; i < HSIZE; i++) H[i] = EMPTY; hn = 0; }
static void hadd(u64 x) {
    u64 h = (x * 0x9E3779B97F4A7C15ULL) >> (64 - HBITS);
    while (H[h] != EMPTY) { if (H[h] == x) return; h = (h + 1) & (HSIZE - 1); }
    H[h] = x; hn++;
}
static u64 *dump(size_t *n) {
    u64 *a = malloc(hn * 8); size_t k = 0;
    for (size_t i = 0; i < HSIZE; i++) if (H[i] != EMPTY) a[k++] = H[i];
    *n = k; return a;
}
static u64 *step(u64 *S, size_t n, size_t *out) {
    hclear();
    for (size_t i = 0; i < n; i++) { hadd(S[i]); for (size_t j = 0; j < n; j++) { hadd(S[i] & S[j]); hadd(S[i] | S[j]); } }
    return dump(out);
}
#define LO27 ((1ULL << 27) - 1)
static inline unsigned ER(u64 s) { return (unsigned)(s & LO27); }        /* errors: maximal zeros accepted */
static inline unsigned AC(u64 s) { return (unsigned)(s >> 27); }         /* accepted minimal ones */
static int cmpu(const void *a, const void *b) { unsigned x = *(const unsigned *)a, y = *(const unsigned *)b; return x < y ? -1 : x > y; }
int main(void) {
    int zeros[27], ones[27], nz = 0, no = 0;
    for (int x = 0; x < 512; x++) {
        int mn = F(x), mx = !F(x);
        for (int v = 0; v < 9; v++) {
            if (((x >> v) & 1) && F(x & ~(1 << v))) mn = 0;
            if (!((x >> v) & 1) && !F(x | (1 << v))) mx = 0;
        }
        if (mn) { if (no == 27) { printf("too many minimal ones\n"); return 1; } ones[no++] = x; }
        if (mx) { if (nz == 27) { printf("too many maximal zeros\n"); return 1; } zeros[nz++] = x; }
    }
    printf("minimal ones %d, maximal zeros %d\n", no, nz);
    H = malloc((size_t)HSIZE * 8);
    u64 S0[9];
    for (int v = 0; v < 9; v++) {
        u64 s = 0;
        for (int k = 0; k < 27; k++) { s |= (u64)((zeros[k] >> v) & 1) << k; s |= (u64)((ones[k] >> v) & 1) << (27 + k); }
        S0[v] = s;
    }
    size_t n1, n2, n3;
    u64 *S1 = step(S0, 9, &n1), *S2 = step(S1, n1, &n2), *S3 = step(S2, n2, &n3);
    printf("|S1| = %zu, |S2| = %zu, |S3| = %zu\n", n1, n2, n3);
    /* depth <= 3 below F */
    unsigned *Z = malloc(n3 * 4); size_t zn = 0; int bz = 0;
    for (size_t i = 0; i < n3; i++) if (ER(S3[i]) == 0) { Z[zn++] = AC(S3[i]); if (__builtin_popcount(AC(S3[i])) > bz) bz = __builtin_popcount(AC(S3[i])); }
    int bor = 0;
    for (size_t i = 0; i < zn; i++) for (size_t j = 0; j < zn; j++) { int c = __builtin_popcount(Z[i] | Z[j]); if (c > bor) bor = c; }
    printf("records of depth <= 3 with no error: %zu; best accepts %d; best top OR (depth 4): %d\n", zn, bz, bor);
    /* top AND: p with at most 13 errors (disjoint error sets of 27 points cannot both have
       14 or more), q any; both accept >= T.  Ordered pairs counted; pairs with both sides
       at most 13 errors counted separately, to get the number of unordered pairs. */
    for (int T = 14; T >= 12; T--) {
        size_t nq = 0, np = 0;
        unsigned *QA = malloc(n3 * 4), *QE = malloc(n3 * 4), *PA = malloc(n3 * 4), *PE = malloc(n3 * 4);
        for (size_t i = 0; i < n3; i++) {
            unsigned a = AC(S3[i]), e = ER(S3[i]);
            if (__builtin_popcount(a) >= T) { QA[nq] = a; QE[nq] = e; nq++; if (__builtin_popcount(e) <= 13) { PA[np] = a; PE[np] = e; np++; } }
        }
        int best = 0; unsigned long long ordered = 0, both = 0, self = 0;
        unsigned *meets = malloc(sizeof(unsigned) * (1u << 20)); size_t nm = 0;
        for (size_t i = 0; i < np; i++) for (size_t j = 0; j < nq; j++) {
            if (PE[i] & QE[j]) continue;
            int c = __builtin_popcount(PA[i] & QA[j]);
            if (c > best) best = c;
            if (c >= T) {
                ordered++;
                if (PA[i] == QA[j] && PE[i] == QE[j]) self++;
                else if (__builtin_popcount(QE[j]) <= 13) both++;
                if (nm < (1u << 20)) meets[nm++] = PA[i] & QA[j];
            }
        }
        qsort(meets, nm, 4, cmpu);
        size_t nd = nm ? 1 : 0; for (size_t i = 1; i < nm; i++) if (meets[i] != meets[i - 1]) nd++;
        printf("T = %d: candidates %zu with <= 13 errors, %zu in all; best top AND %d; ordered pairs reaching T: %llu "
               "(p = q: %llu; both sides <= 13 errors, p != q: %llu, so unordered pairs: %llu); distinct sets alpha_p & alpha_q: %zu\n",
               T, np, nq, best, ordered, self, both, ordered - both / 2, nd);
        fflush(stdout);
        free(QA); free(QE); free(PA); free(PE); free(meets);
    }
    return 0;
}
