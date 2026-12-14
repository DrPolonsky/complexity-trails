/* K-27, builder run 340, 14 Dec 2026.
 * Exact tables for all 65536 Boolean functions of 4 variables:
 *   depth  D(f): least depth of a de Morgan formula (fan-in 2 AND/OR, literals at the
 *                leaves, no constants; a leaf has depth 0);
 *   leaves L(f): least number of leaves of such a formula;
 *   cover  C1(f): least number of subcubes contained in f^{-1}(1) whose union is
 *                f^{-1}(1) (0 for f = 0);
 *   a witness (op, left, right) for the depth, so that a formula of least depth can be
 *   unfolded (op 0 = literal, 1 = AND, 2 = OR).
 * Truth table: bit x of the 16-bit word is f(x), x = x0 + 2 x1 + 4 x2 + 8 x3.
 * Memory: fixed arrays of 65536 entries (under 2 MB). No table grows.
 * Output: binary file, 65536 records of 8 bytes:
 *   int8 depth, int8 leaves, int8 cover, int8 op, uint16 left, uint16 right.
 * Usage: K-27_closure4 OUTFILE
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define NF 65536
static int8_t dep[NF], lev[NF], cov[NF], wop[NF];
static uint16_t wl[NF], wr[NF];
static uint16_t list[NF];

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s OUTFILE\n", argv[0]); return 1; }
    memset(dep, -1, sizeof dep); memset(lev, -1, sizeof lev); memset(cov, -1, sizeof cov);
    uint16_t lit[8];
    for (int i = 0; i < 4; i++) {
        uint16_t t = 0;
        for (int x = 0; x < 16; x++) if ((x >> i) & 1) t |= (uint16_t)(1u << x);
        lit[2*i] = t; lit[2*i+1] = (uint16_t)~t;
    }
    for (int i = 0; i < 8; i++) { dep[lit[i]] = 0; lev[lit[i]] = 1; wop[lit[i]] = 0; wl[lit[i]] = (uint16_t)i; wr[lit[i]] = 0; }

    /* Depth closure: S_{d+1} = S_d u {g&h, g|h : g,h in S_d}. Pairs with both members
       of depth < d were combined at an earlier level, so one member of depth d suffices. */
    for (int d = 0; d < 20; d++) {
        int n = 0;
        for (int f = 0; f < NF; f++) if (dep[f] >= 0 && dep[f] <= d) list[n++] = (uint16_t)f;
        int added = 0;
        for (int a = 0; a < n; a++) {
            uint16_t g = list[a];
            if (dep[g] != d) continue;
            for (int b = 0; b < n; b++) {
                uint16_t h = list[b];
                uint16_t r1 = g & h, r2 = g | h;
                if (dep[r1] < 0) { dep[r1] = (int8_t)(d+1); wop[r1] = 1; wl[r1] = g; wr[r1] = h; added++; }
                if (dep[r2] < 0) { dep[r2] = (int8_t)(d+1); wop[r2] = 2; wl[r2] = g; wr[r2] = h; added++; }
            }
        }
        fprintf(stderr, "depth level %d: |S_%d| = %d, added %d\n", d, d, n, added);
        if (added == 0) break;
    }
    int missing = 0; for (int f = 0; f < NF; f++) if (dep[f] < 0) missing++;
    fprintf(stderr, "functions without depth: %d\n", missing);

    /* Leaf closure: E_s = functions with L = s. L(g op h) <= L(g)+L(h); every formula
       with s >= 2 leaves is g op h with leaf counts a + b = s. */
    for (int s = 2; s < 40; s++) {
        int added = 0;
        for (int a = 1; a <= s/2; a++) {
            int b = s - a;
            int na = 0; static uint16_t la[NF], lb[NF]; int nb = 0;
            for (int f = 0; f < NF; f++) { if (lev[f] == a) la[na++] = (uint16_t)f; if (lev[f] == b) lb[nb++] = (uint16_t)f; }
            for (int i = 0; i < na; i++) for (int j = 0; j < nb; j++) {
                uint16_t r1 = la[i] & lb[j], r2 = la[i] | lb[j];
                if (lev[r1] < 0) { lev[r1] = (int8_t)s; added++; }
                if (lev[r2] < 0) { lev[r2] = (int8_t)s; added++; }
            }
        }
        /* functions found at level s with s-split cannot be smaller; mark done */
        int left = 0; for (int f = 0; f < NF; f++) if (lev[f] < 0) left++;
        fprintf(stderr, "leaf level %d: added %d, left %d\n", s, added, left);
        if (left == 0) break;
    }

    /* Cover number: best[U] = least number of subcubes with union exactly U, by
       breadth-first search over unions. 81 subcubes of {0,1}^4. */
    uint16_t cube[81]; int nc = 0;
    for (int code = 0; code < 81; code++) {      /* each coordinate: 0, 1 or free */
        int c = code; uint16_t t = 0;
        int spec[4]; for (int i = 0; i < 4; i++) { spec[i] = c % 3; c /= 3; }
        for (int x = 0; x < 16; x++) {
            int ok = 1;
            for (int i = 0; i < 4; i++) { int bit = (x >> i) & 1; if (spec[i] < 2 && spec[i] != bit) ok = 0; }
            if (ok) t |= (uint16_t)(1u << x);
        }
        cube[nc++] = t;
    }
    cov[0] = 0;
    for (int k = 0; k < 20; k++) {
        int added = 0;
        for (int U = 0; U < NF; U++) if (cov[U] == k)
            for (int q = 0; q < nc; q++) { uint16_t V = (uint16_t)(U | cube[q]); if (cov[V] < 0) { cov[V] = (int8_t)(k+1); added++; } }
        fprintf(stderr, "cover level %d: added %d\n", k+1, added);
        if (added == 0) break;
    }
    missing = 0; for (int f = 0; f < NF; f++) if (cov[f] < 0) missing++;
    fprintf(stderr, "functions without cover: %d\n", missing);

    FILE *out = fopen(argv[1], "wb");
    if (!out) { perror("fopen"); return 1; }
    for (int f = 0; f < NF; f++) {
        uint8_t rec[8];
        rec[0] = (uint8_t)dep[f]; rec[1] = (uint8_t)lev[f]; rec[2] = (uint8_t)cov[f]; rec[3] = (uint8_t)wop[f];
        rec[4] = (uint8_t)(wl[f] & 255); rec[5] = (uint8_t)(wl[f] >> 8);
        rec[6] = (uint8_t)(wr[f] & 255); rec[7] = (uint8_t)(wr[f] >> 8);
        fwrite(rec, 1, 8, out);
    }
    fclose(out);
    int hd[32] = {0}, hl[64] = {0};
    for (int f = 0; f < NF; f++) { hd[dep[f]]++; hl[lev[f]]++; }
    printf("histogram of D over all 65536 functions of 4 variables:");
    for (int i = 0; i < 32; i++) if (hd[i]) printf(" D=%d:%d", i, hd[i]);
    printf("\nhistogram of L:");
    for (int i = 0; i < 64; i++) if (hl[i]) printf(" L=%d:%d", i, hl[i]);
    printf("\n");
    return 0;
}
