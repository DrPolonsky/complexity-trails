/* K-35_mono_compose.c  (issue K-35, builder run 366, 14 Dec 2026)
 *
 * Monotone depth of f <> g for the monotone functions f, g on 3 bits that depend on all
 * three variables, by the records of N57 (method of checks/K-30_maj3sq_mono_depth.c,
 * generalized to any monotone target on 9 bits; that program is not changed).
 *
 * Conventions.  Monotone formulas: AND, OR of fan-in 2, variables at the leaves, no
 * constants.  A leaf has depth 0.  Input x in [0,512): bit v of x is variable x_v.
 * Block i = {x_{3i}, x_{3i+1}, x_{3i+2}}.  (f<>g)(x) = f(y_0,y_1,y_2), y_i = g(block i).
 * A function h on 3 bits is an 8-bit truth table: h(z) = bit z of the table.
 *
 * Part 1.  All 256 functions on 3 bits: which are monotone, which depend on all three
 * variables, their orbits under the 6 permutations of the variables, and D_m of each by
 * closure over truth tables (L_0 = {x0,x1,x2}, L_{d+1} = L_d u {a&b, a|b : a,b in L_d}).
 *
 * Part 2.  For each of the 25 pairs (f,g) of orbit representatives:
 *  - F = f<>g on 512 inputs.  P1 = minimal ones of F, P0 = maximal zeros of F, both found
 *    by testing all 512 inputs.  Record of a monotone h: bit k (k < n1) = h(P1[k]),
 *    bit n1+k = h(P0[k]).  A monotone h equals F iff its record is the target
 *    (all of P1 accepted, none of P0).  AND/OR act bit by bit on records.
 *  - S_0 = records of the 9 variables; S_{r+1} = S_r u {s&t, s|t : s,t in S_r}, every
 *    pair, nothing pruned (s&s = s is covered by the copy of S_r).  So S_r is exactly the
 *    set of records of monotone formulas of depth <= r.  Built for r <= 3.
 *  - D_m(F) <= 3 iff target in S_3.
 *  - D_m(F) <= 4 iff target in S_3, or target = p|q with p,q in Z = {s in S_3: beta(s)=0},
 *    alpha(p)|alpha(q) = all, or target = p&q with p,q in W = {s in S_3: alpha(s) = all},
 *    beta(p)&beta(q) = 0.  Both cases enumerated in full (p = q allowed).
 *  - A witness of depth 4, if any, is rebuilt as a formula (derivations searched in
 *    S_2, S_1, S_0) and checked against F on all 512 inputs.
 *  - Upper bound: the formula of f of least depth with each variable p replaced by the
 *    formula of g of least depth on block p; checked against F on all 512 inputs.
 *  The depth-5 question is not decided here; it arises only for MAJ3<>MAJ3 (see the note).
 *
 * Memory.  |S_1| <= 9 + 2*36 = 81, |S_2| <= 81 + 81*80 = 6561, so the array for S_3 has at
 * most 6561^2 + 6561 + 1 entries of 8 bytes (344 MB).  The program stops if it would ask
 * for more than 60M entries, and if |Z| or |W| exceeds 200000.
 *
 * Build: cc -O3 -o K-35_mono_compose checks/K-35_mono_compose.c
 * Run:   ./K-35_mono_compose
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef uint64_t u64;

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static int pc64(u64 x) { return __builtin_popcountll(x); }
static int cmp(const void *a, const void *b) { u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y; }
static size_t uniq(u64 *a, size_t n) {
    if (!n) return 0;
    qsort(a, n, 8, cmp);
    size_t m = 1;
    for (size_t i = 1; i < n; i++) if (a[i] != a[m - 1]) a[m++] = a[i];
    return m;
}
#define CAPMAX 60000000ULL
static u64 *closure(const u64 *S, size_t n, size_t *out) {
    size_t cap = n * n + n + 1, k = 0;
    if (cap > CAPMAX) { printf("STOP: closure would need %zu entries (> %llu)\n", cap, CAPMAX); exit(3); }
    u64 *T = malloc(cap * 8);
    if (!T) { printf("out of memory\n"); exit(2); }
    for (size_t i = 0; i < n; i++) {
        T[k++] = S[i];
        for (size_t j = i + 1; j < n; j++) { T[k++] = S[i] & S[j]; T[k++] = S[i] | S[j]; }
    }
    *out = uniq(T, k);
    return T;
}
static int has(const u64 *S, size_t n, u64 x) { return n && bsearch(&x, S, n, 8, cmp) != NULL; }

/* ---------- formula trees ---------- */
#define MAXN 200000
static int ntype[MAXN], nvar[MAXN], nl[MAXN], nr[MAXN], nn = 0;
static int mk(int type, int var, int l, int r) {
    if (nn >= MAXN) { printf("node pool full\n"); exit(4); }
    ntype[nn] = type; nvar[nn] = var; nl[nn] = l; nr[nn] = r; return nn++;
}
static int depth(int u) { if (ntype[u] == 0) return 0; int a = depth(nl[u]), b = depth(nr[u]); return 1 + (a > b ? a : b); }
static int leaves(int u) { return ntype[u] == 0 ? 1 : leaves(nl[u]) + leaves(nr[u]); }
static void tt512(int u, u64 *out) {     /* truth table on 512 inputs, 8 words */
    if (ntype[u] == 0) {
        for (int w = 0; w < 8; w++) { out[w] = 0; for (int b = 0; b < 64; b++) if (((w * 64 + b) >> nvar[u]) & 1) out[w] |= 1ULL << b; }
        return;
    }
    u64 a[8], b[8]; tt512(nl[u], a); tt512(nr[u], b);
    for (int w = 0; w < 8; w++) out[w] = ntype[u] == 1 ? (a[w] & b[w]) : (a[w] | b[w]);
}
static void pr(int u, FILE *fp) {
    if (ntype[u] == 0) { fprintf(fp, "x%d", nvar[u]); return; }
    fprintf(fp, "("); pr(nl[u], fp); fprintf(fp, ntype[u] == 1 ? " & " : " | "); pr(nr[u], fp); fprintf(fp, ")");
}

/* ---------- part 1: functions on 3 bits ---------- */
static int bit(int tt, int z) { return (tt >> z) & 1; }
static int mono3(int tt) { for (int z = 0; z < 8; z++) for (int v = 0; v < 3; v++) if (!((z >> v) & 1) && bit(tt, z) > bit(tt, z | (1 << v))) return 0; return 1; }
static int dep3(int tt, int v) { for (int z = 0; z < 8; z++) if (bit(tt, z) != bit(tt, z ^ (1 << v))) return 1; return 0; }
static const int PERM[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
static int perm3(int tt, const int *p) {  /* (h o sigma)(z) = h(z') with bit p[v] of z' = bit v of z */
    int r = 0;
    for (int z = 0; z < 8; z++) { int z2 = 0; for (int v = 0; v < 3; v++) if ((z >> v) & 1) z2 |= 1 << p[v]; if (bit(tt, z2)) r |= 1 << z; }
    return r;
}
static int dm3[256];
static void depth3(void) {
    for (int t = 0; t < 256; t++) dm3[t] = 99;
    dm3[0xAA] = dm3[0xCC] = dm3[0xF0] = 0;
    for (int d = 1; d <= 6; d++) {
        int nd[256]; memcpy(nd, dm3, sizeof nd);
        for (int a = 0; a < 256; a++) if (dm3[a] < d) for (int b = 0; b < 256; b++) if (dm3[b] < d) {
            if (nd[a & b] > d) nd[a & b] = d;
            if (nd[a | b] > d) nd[a | b] = d;
        }
        memcpy(dm3, nd, sizeof nd);
    }
}
static int build3(int tt, int off) {    /* a monotone formula of least depth for tt, variables shifted by off */
    int d = dm3[tt];
    if (d == 0) return mk(0, off + (tt == 0xAA ? 0 : tt == 0xCC ? 1 : 2), -1, -1);
    for (int a = 0; a < 256; a++) if (dm3[a] < d) for (int b = 0; b < 256; b++) if (dm3[b] < d) {
        if ((a & b) == tt) return mk(1, -1, build3(a, off), build3(b, off));
        if ((a | b) == tt) return mk(2, -1, build3(a, off), build3(b, off));
    }
    printf("build3 failed\n"); exit(5);
}
static int subst(int u, int gtt) {      /* replace leaf x_p of a formula of f by the formula of g on block p */
    if (ntype[u] == 0) return build3(gtt, 3 * nvar[u]);
    return mk(ntype[u], -1, subst(nl[u], gtt), subst(nr[u], gtt));
}

/* ---------- part 2: records ---------- */
static u64 *SS[4]; static size_t NS[4]; static u64 VREC[9];
static int build_rec(u64 s, int r) {
    if (r == 0) { for (int v = 0; v < 9; v++) if (VREC[v] == s) return mk(0, v, -1, -1); printf("build_rec: no variable\n"); exit(6); }
    if (has(SS[r - 1], NS[r - 1], s)) return build_rec(s, r - 1);
    u64 *S = SS[r - 1]; size_t n = NS[r - 1];
    for (size_t i = 0; i < n; i++) for (size_t j = i + 1; j < n; j++) {
        if ((S[i] & S[j]) == s) return mk(1, -1, build_rec(S[i], r - 1), build_rec(S[j], r - 1));
        if ((S[i] | S[j]) == s) return mk(2, -1, build_rec(S[i], r - 1), build_rec(S[j], r - 1));
    }
    printf("build_rec: no derivation\n"); exit(7);
}

static const int REP[5] = {0x80, 0xFE, 0xE8, 0xA8, 0xEA};
static const char *NAME[5] = {"AND3", "OR3", "MAJ3", "x0&(x1|x2)", "x0|(x1&x2)"};

int main(void) {
    double t0 = now();
    /* part 1 */
    depth3();
    int nmono = 0, nfull = 0, orbit_of[256];
    printf("== Part 1: functions on 3 bits ==\n");
    for (int t = 0; t < 256; t++) orbit_of[t] = -1;
    for (int t = 0; t < 256; t++) if (mono3(t)) {
        nmono++;
        if (dep3(t, 0) && dep3(t, 1) && dep3(t, 2)) {
            nfull++;
            int m = 256; for (int p = 0; p < 6; p++) { int u = perm3(t, PERM[p]); if (u < m) m = u; }
            orbit_of[t] = m;
            printf("  monotone, depends on all 3: table 0x%02X, orbit min 0x%02X, D_m = %d\n", t, m, dm3[t]);
        }
    }
    printf("monotone functions on 3 bits: %d; depending on all three: %d\n", nmono, nfull);
    int norb = 0, seen[256] = {0};
    for (int t = 0; t < 256; t++) if (orbit_of[t] >= 0 && !seen[orbit_of[t]]) { seen[orbit_of[t]] = 1; norb++; }
    printf("orbits under permutations of the variables: %d\n", norb);
    int repok = 1, repseen[256] = {0};
    for (int i = 0; i < 5; i++) {
        int t = REP[i];
        if (orbit_of[t] < 0 || repseen[orbit_of[t]]) repok = 0; else repseen[orbit_of[t]] = 1;
        for (int p = 0; p < 6; p++) if (dm3[perm3(t, PERM[p])] != dm3[t]) repok = 0;
        int u = build3(t, 0); u64 T[8]; tt512(u, T);
        int ok = 1; for (int z = 0; z < 512; z++) if ((int)((T[z >> 6] >> (z & 63)) & 1) != bit(t, z & 7)) ok = 0;
        printf("  rep %d: %-11s table 0x%02X  D_m = %d  formula ", i, NAME[i], t, dm3[t]); pr(u, stdout);
        printf("  depth %d, checked on 8 inputs: %s\n", depth(u), ok ? "yes" : "NO");
    }
    printf("the 5 representatives lie in 5 distinct orbits, D_m constant on each orbit: %s\n", (repok && norb == 5) ? "yes" : "NO");

    /* part 2 */
    printf("\n== Part 2: the 25 pairs ==\n");
    int res_lo[5][5], res_hi[5][5];
    for (int fi = 0; fi < 5; fi++) for (int gi = 0; gi < 5; gi++) {
        double tp = now();
        int f = REP[fi], g = REP[gi];
        nn = 0;
        printf("\n-- pair f = %s, g = %s  (D_m(f) = %d, D_m(g) = %d)\n", NAME[fi], NAME[gi], dm3[f], dm3[g]);
        static int Fv[512]; u64 FT[8] = {0};
        for (int x = 0; x < 512; x++) {
            int y = 0; for (int i = 0; i < 3; i++) if (bit(g, (x >> (3 * i)) & 7)) y |= 1 << i;
            Fv[x] = bit(f, y); if (Fv[x]) FT[x >> 6] |= 1ULL << (x & 63);
        }
        int P1[64], P0[64], n1 = 0, n0 = 0;
        for (int x = 0; x < 512; x++) {
            int mn = Fv[x], mx = !Fv[x];
            for (int v = 0; v < 9; v++) {
                if (((x >> v) & 1) && Fv[x & ~(1 << v)]) mn = 0;
                if (!((x >> v) & 1) && !Fv[x | (1 << v)]) mx = 0;
            }
            if (mn) { if (n1 >= 64) { printf("too many points\n"); exit(8); } P1[n1++] = x; }
            if (mx) { if (n0 >= 64) { printf("too many points\n"); exit(8); } P0[n0++] = x; }
        }
        if (n1 + n0 > 64) { printf("records longer than 64 bits; pair skipped\n"); res_lo[fi][gi] = res_hi[fi][gi] = -1; continue; }
        u64 FULL1 = (n1 == 64) ? ~0ULL : ((1ULL << n1) - 1), target = FULL1;
        printf("points: %d minimal ones, %d maximal zeros (found on all 512 inputs)\n", n1, n0);
        for (int v = 0; v < 9; v++) {
            u64 s = 0;
            for (int k = 0; k < n1; k++) if ((P1[k] >> v) & 1) s |= 1ULL << k;
            for (int k = 0; k < n0; k++) if ((P0[k] >> v) & 1) s |= 1ULL << (n1 + k);
            VREC[v] = s;
        }
        u64 S0[9]; memcpy(S0, VREC, sizeof S0);
        SS[0] = malloc(9 * 8); memcpy(SS[0], S0, sizeof S0); NS[0] = uniq(SS[0], 9);
        printf("before the closure: |S_0| = %zu; bounds |S_1| <= 81, |S_2| <= 6561; the array for S_3 has at most %zu entries (%.0f MB)\n",
               NS[0], (size_t)(6561ULL * 6561 + 6561 + 1), (6561.0 * 6561 + 6561 + 1) * 8 / 1e6);
        SS[1] = closure(SS[0], NS[0], &NS[1]);
        printf("  S_2 array: %zu entries\n", NS[1] * NS[1] + NS[1] + 1);
        SS[2] = closure(SS[1], NS[1], &NS[2]);
        printf("  S_3 array: %zu entries (%.0f MB)\n", NS[2] * NS[2] + NS[2] + 1, (NS[2] * NS[2] + NS[2] + 1) * 8.0 / 1e6);
        fflush(stdout);
        SS[3] = closure(SS[2], NS[2], &NS[3]);
        printf("records: |S_0| = %zu, |S_1| = %zu, |S_2| = %zu, |S_3| = %zu\n", NS[0], NS[1], NS[2], NS[3]);
        int lo = 1, wit = -1;
        for (int r = 0; r <= 3; r++) {
            int in = has(SS[r], NS[r], target);
            printf("  target in S_%d: %s\n", r, in ? "YES" : "no");
            if (in && wit < 0) { wit = build_rec(target, r); }
            if (!in) lo = r + 1;
        }
        if (wit < 0) {
            /* depth-4 test */
            size_t nz = 0, nw = 0;
            u64 *Z = malloc(NS[3] * 8), *W = malloc(NS[3] * 8);
            for (size_t i = 0; i < NS[3]; i++) {
                u64 s = SS[3][i];
                if ((s >> n1) == 0) Z[nz++] = s;
                if ((s & FULL1) == FULL1) W[nw++] = s;
            }
            printf("depth-4 test: |Z| (depth<=3, no accepted zero) = %zu, |W| (depth<=3, all ones accepted) = %zu\n", nz, nw);
            printf("  cases: %zu OR pairs, %zu AND pairs (p = q allowed)\n", nz * (nz + 1) / 2, nw * (nw + 1) / 2);
            fflush(stdout);
            if (nz > 200000 || nw > 200000) { printf("STOP: too many cases; pair not decided\n"); res_lo[fi][gi] = lo; res_hi[fi][gi] = -1; continue; }
            size_t cor = 0, cand = 0; int bestor = 0, bestand = 99; size_t wp = 0, wq = 0; int wop = 0;
            for (size_t i = 0; i < nz; i++) for (size_t j = i; j < nz; j++) {
                int c = pc64((Z[i] | Z[j]) & FULL1); if (c > bestor) bestor = c;
                if (((Z[i] | Z[j]) & FULL1) == FULL1) { if (!cor) { wp = i; wq = j; wop = 2; } cor++; }
            }
            for (size_t i = 0; i < nw; i++) for (size_t j = i; j < nw; j++) {
                int c = pc64((W[i] & W[j]) >> n1); if (c < bestand) bestand = c;
                if (((W[i] & W[j]) >> n1) == 0) { if (!cor && !cand) { wp = i; wq = j; wop = 1; } cand++; }
            }
            printf("  top OR: best |alpha_p u alpha_q| = %d of %d; witness pairs: %zu\n", bestor, n1, cor);
            printf("  top AND: least |beta_p n beta_q| = %d of %d; witness pairs: %zu\n", nw ? bestand : -1, n0, cand);
            if (cor || cand) {
                u64 p = wop == 2 ? Z[wp] : W[wp], q = wop == 2 ? Z[wq] : W[wq];
                wit = mk(wop, -1, build_rec(p, 3), build_rec(q, 3));
            } else lo = 5;
            free(Z); free(W);
        }
        /* upper bound by substitution */
        int uf = build3(f, 0), us = subst(uf, g);
        u64 T[8]; tt512(us, T);
        int okS = !memcmp(T, FT, sizeof T);
        int hi = depth(us);
        printf("substitution formula: depth %d, %d leaves, equals F on all 512 inputs: %s\n", hi, leaves(us), okS ? "yes" : "NO");
        printf("  "); pr(us, stdout); printf("\n");
        if (!okS) hi = 99;
        if (wit >= 0) {
            tt512(wit, T);
            int okW = !memcmp(T, FT, sizeof T);
            printf("search witness: depth %d, %d leaves, equals F on all 512 inputs: %s\n", depth(wit), leaves(wit), okW ? "yes" : "NO");
            printf("  "); pr(wit, stdout); printf("\n");
            if (okW && depth(wit) < hi) hi = depth(wit);
        }
        res_lo[fi][gi] = lo; res_hi[fi][gi] = hi;
        printf("RESULT %s <> %s: lower %d (search), upper %d (formula checked on 512 inputs)%s; %.2f s\n",
               NAME[fi], NAME[gi], lo, hi, lo == hi ? ", exact" : "", now() - tp);
        for (int r = 0; r < 4; r++) free(SS[r]);
        fflush(stdout);
    }
    printf("\n== Table: D_m(f), D_m(g), lower, upper of D_m(f<>g) ==\n");
    for (int fi = 0; fi < 5; fi++) for (int gi = 0; gi < 5; gi++)
        printf("TABLE %-11s %-11s %d %d  lower %d upper %d  sum %d%s\n", NAME[fi], NAME[gi], dm3[REP[fi]], dm3[REP[gi]],
               res_lo[fi][gi], res_hi[fi][gi], dm3[REP[fi]] + dm3[REP[gi]],
               (res_hi[fi][gi] >= 0 && res_hi[fi][gi] < dm3[REP[fi]] + dm3[REP[gi]]) ? "  SAVING" : "");
    /* duality: (f<>g)^d = f^d <> g^d; AND3<->OR3, MAJ3<->MAJ3, x0&(x1|x2) <-> x0|(x1&x2) */
    int dual[5] = {1, 0, 2, 4, 3}, dok = 1;
    for (int fi = 0; fi < 5; fi++) for (int gi = 0; gi < 5; gi++) {
        if (res_lo[fi][gi] != res_lo[dual[fi]][dual[gi]] || res_hi[fi][gi] != res_hi[dual[fi]][dual[gi]]) dok = 0;
    }
    for (int i = 0; i < 5; i++) { int t = REP[i], d = 0; for (int z = 0; z < 8; z++) if (!bit(t, 7 - z)) d |= 1 << z; if (d != REP[dual[i]]) dok = 0; }
    printf("dual pairs have equal bounds, and the dual map of the representatives is as stated: %s\n", dok ? "yes" : "NO");
    printf("total %.2f s\n", now() - t0);
    return 0;
}
