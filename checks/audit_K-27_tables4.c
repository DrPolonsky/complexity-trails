/* Audit of K-27 (auditor run 361, 14 Dec 2026). Independent tables for all 65536
 * Boolean functions of 4 variables, written without reading the builder's program
 * line by line:
 *   D  least depth of a de Morgan formula (fan-in 2 AND/OR, literals, no constants);
 *   L  least number of leaves of such a formula;
 *   C1 least number of subcubes inside f^{-1}(1) with union f^{-1}(1) (0 for f = 0).
 * Method: D by levels on bitsets (all pairs with one member new); L by sums of leaf
 * counts; C1 by a fixed-point iteration best[U | Q] <= best[U] + 1 over all 81 cubes
 * (Bellman-Ford style, run until no change), not by levels.
 * Truth table: bit x is f(x), x = x0 + 2x1 + 4x2 + 8x3.
 * Output: text file, one line per function: f D L C1.
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define NF 65536
static int D[NF], L[NF], C[NF];
static uint16_t buf1[NF], buf2[NF];

int main(int argc, char **argv) {
    if (argc < 2) return 1;
    for (int f = 0; f < NF; f++) { D[f] = 99; L[f] = 99; C[f] = 99; }
    uint16_t var[4];
    for (int i = 0; i < 4; i++) { var[i] = 0; for (int x = 0; x < 16; x++) if (x >> i & 1) var[i] |= 1u << x; }
    for (int i = 0; i < 4; i++) { D[var[i]] = 0; D[(uint16_t)~var[i]] = 0; L[var[i]] = 1; L[(uint16_t)~var[i]] = 1; }
    /* depth */
    for (int d = 1; d < 10; d++) {
        int nold = 0, nnew = 0;
        for (int f = 0; f < NF; f++) { if (D[f] <= d - 1) buf1[nold++] = f; if (D[f] == d - 1) buf2[nnew++] = f; }
        int add = 0;
        for (int a = 0; a < nnew; a++) for (int b = 0; b < nold; b++) {
            uint16_t p = buf2[a] & buf1[b], q = buf2[a] | buf1[b];
            if (D[p] > d) { D[p] = d; add++; }
            if (D[q] > d) { D[q] = d; add++; }
        }
        if (!add) break;
    }
    /* leaves */
    for (int s = 2; s <= 40; s++) {
        int add = 0;
        for (int a = 1; a < s; a++) {
            int b = s - a; if (a > b) break;
            int na = 0, nb = 0;
            for (int f = 0; f < NF; f++) { if (L[f] == a) buf1[na++] = f; if (L[f] == b) buf2[nb++] = f; }
            for (int i = 0; i < na; i++) for (int j = 0; j < nb; j++) {
                uint16_t p = buf1[i] & buf2[j], q = buf1[i] | buf2[j];
                if (L[p] > s) { L[p] = s; add++; }
                if (L[q] > s) { L[q] = s; add++; }
            }
        }
        int left = 0; for (int f = 0; f < NF; f++) if (L[f] == 99) left++;
        if (!left) break;
    }
    /* cover: fixed point */
    uint16_t cube[81]; int nc = 0;
    for (int fix = 0; fix < 16; fix++)          /* which coordinates are fixed */
        for (int val = 0; val < 16; val++) {
            if (val & ~fix) continue;
            uint16_t t = 0;
            for (int x = 0; x < 16; x++) if ((x & fix) == val) t |= 1u << x;
            cube[nc++] = t;
        }
    C[0] = 0;
    for (int changed = 1; changed;) {
        changed = 0;
        for (int U = 0; U < NF; U++) if (C[U] < 99)
            for (int q = 0; q < nc; q++) { int V = U | cube[q]; if (C[V] > C[U] + 1) { C[V] = C[U] + 1; changed = 1; } }
    }
    FILE *o = fopen(argv[1], "w");
    for (int f = 0; f < NF; f++) fprintf(o, "%d %d %d %d\n", f, D[f], L[f], C[f]);
    fclose(o);
    int hd[100] = {0}, hl[100] = {0}, hc[100] = {0};
    for (int f = 0; f < NF; f++) { hd[D[f]]++; hl[L[f]]++; hc[C[f]]++; }
    printf("cubes %d\nD:", nc); for (int i = 0; i < 100; i++) if (hd[i]) printf(" %d:%d", i, hd[i]);
    printf("\nL:"); for (int i = 0; i < 100; i++) if (hl[i]) printf(" %d:%d", i, hl[i]);
    printf("\nC1:"); for (int i = 0; i < 100; i++) if (hc[i]) printf(" %d:%d", i, hc[i]);
    printf("\n");
    return 0;
}
