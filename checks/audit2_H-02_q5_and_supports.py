r"""Second audit of H-02 (auditor 2). Independent checks, written without the scout's code.

Part A. The disputed quotation Q5 (Babai 2015, arXiv 1512.03547 v2, Thm 8.4.2, p. 64), as printed:
  Alt(Omega) <= K <= Sym(Omega), H <= K, 1 <= r < n/2, n = |Omega| >= 9, |K:H| < C(n,r)
  ==> there is a unique T subset Omega, |T| < n/2, with Alt(Omega)_(T) <= H <= Sym(Omega)_{T},
      and |T| < r.
  Test case: n = 10, H = Sym_5 wr Sym_2 (stabiliser of the partition {A, B}), K = Sym_10 and K = Alt_10.
  |H| is counted by enumerating all of Sym_10 (no formula used).
  For each T with |T| < n/2, test Alt(Omega \ T) <= H through the 3-cycles on Omega \ T.

Part B. Ranges of the five quotations: where the two-halves index sits relative to C(n, r).

Part C. Part 3 of the note, the vertex-support remarks of 3.3 (reading (ii)), by brute force in
  Aut(Q_n) = F_2^n x| Sym_n acting on {0,1}^n, for n = 5, 6.
  C1. Stabiliser of a direction set D has the vertex support {0^n, 1_D}.
  C2. Stabiliser of a subcube y + span(e_D) has the vertex support {y, y + 1_D}.
  C3. Stabiliser of an ordered partition (P_1..P_m) has the vertex support {0, 1_P1, .., 1_P(m-1)}.
  C4. t_x Alt_n t_x and the twisted complement S~ have no vertex support of size k when 2^k < n.
  C5. Indices 2^(n+1), 2^n versus the note's bound "orbit <= 2 N^(1/2)", N = 2^n (n + 2^(n-1)).
"""
import itertools
import math
import sys

out = []


def log(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)


# ---------------- Part A ----------------
def sign(p):
    n = len(p)
    seen = [False] * n
    s = 0
    for i in range(n):
        if not seen[i]:
            j = i
            L = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                L += 1
            s += L - 1
    return s % 2  # 0 even, 1 odd


n = 10
A = frozenset(range(5))
B = frozenset(range(5, 10))


def preserves(p):
    img = frozenset(p[a] for a in A)
    return img == A or img == B


cntH = 0
cntH_even = 0
total = 0
for p in itertools.permutations(range(n)):
    total += 1
    if preserves(p):
        cntH += 1
        if sign(p) == 0:
            cntH_even += 1
log("A1 |Sym_10| enumerated =", total, "(10! =", math.factorial(10), ")")
log("A2 |H| = |Sym_5 wr Sym_2| counted =", cntH, "; formula 2*120^2 =", 2 * 120 * 120)
idx = total // cntH
log("A3 [Sym_10 : H] =", idx, "; C(10,4) =", math.comb(10, 4), "; index < C(10,4):", idx < math.comb(10, 4))
idxA = (total // 2) // cntH_even
log("A4 [Alt_10 : H cap Alt_10] =", idxA, "; < C(10,4):", idxA < math.comb(10, 4))
log("A5 hypotheses of Thm 8.4.2: n=10>=9, r=4, 1<=r<n/2=5:", 1 <= 4 < n / 2)


def three_cycle(a, b, c):
    p = list(range(n))
    p[a], p[b], p[c] = b, c, a
    return tuple(p)


bad_T = []
good_T = []
for t in range(0, 5):  # |T| < n/2 = 5
    for T in itertools.combinations(range(n), t):
        S = [i for i in range(n) if i not in T]
        ok = True
        for a, b, c in itertools.permutations(S, 3):
            if not preserves(three_cycle(a, b, c)):
                ok = False
                break
        (good_T if ok else bad_T).append(T)
log("A6 subsets T with |T| < 5 tested:", len(good_T) + len(bad_T),
    "; with Alt(Omega\\T) <= H:", len(good_T))
log("A7 conclusion of Thm 8.4.2 as printed holds for this H:", len(good_T) > 0)
# also for H cap Alt_10 inside K = Alt_10 (3-cycles are even, membership test is the same)
log("A8 same for H cap Alt_10 (3-cycles are even): holds:", len(good_T) > 0)
log("A9 for n = 10 the only admissible r with C(10,r) > 126 and r < 5 is r = 4:",
    [r for r in range(1, 5) if math.comb(10, r) > idx])

# ---------------- Part B ----------------
log("B1 even n: is (1/2) C(n, n/2) < C(n, n/2 - 1), i.e. two-halves index inside Q5's printed range?")
for m in range(5, 21):
    nn = 2 * m
    half = math.comb(nn, m) // 2
    log("   n=%d  (1/2)C(n,m)=%d  C(n,m-1)=%d  inside=%s" % (nn, half, math.comb(nn, m - 1), half < math.comb(nn, m - 1)))
log("B2 window not covered by Q3's Thm A.1 or Q4 but covered by the DM full form quoted in Q3's proof:")
for nn in (9, 10, 11, 20, 21, 40, 41):
    lo = math.comb(nn, nn // 2) / 2
    hi = math.comb(nn, nn // 2)
    log("   n=%d  [%.0f, %d)  ratio %.2f" % (nn, lo, hi, hi / lo))

# ---------------- Part C ----------------


def act(g, v, nn):
    t, pi = g
    w = 0
    for j in range(nn):
        if (v >> j) & 1:
            w |= 1 << pi[j]
    return w ^ t


def compose(g, h, nn):  # g after h
    t1, p1 = g
    t2, p2 = h
    p = tuple(p1[p2[j]] for j in range(nn))
    # g(h(v)) = p1(p2 v + t2) + t1 = p v + p1(t2) + t1
    return (act((0, p1), t2, nn) ^ t1, p)


def all_aut(nn):
    for pi in itertools.permutations(range(nn)):
        for t in range(1 << nn):
            yield (t, pi)


def mask(S):
    m = 0
    for i in S:
        m |= 1 << i
    return m


def pointwise_stab_subset_of(nn, support, in_group):
    """True iff every g in Aut(Q_nn) fixing every vertex of support lies in the group.
    For nonempty support, g = (t, pi) fixes s_1 iff t = s_1 + pi(s_1), so t is forced by pi."""
    support = list(support)
    if not support:
        return all(in_group(g) for g in all_aut(nn))
    s1 = support[0]
    for pi in itertools.permutations(range(nn)):
        t = act((0, pi), s1, nn) ^ s1
        g = (t, pi)
        if all(act(g, s, nn) == s for s in support):
            if not in_group(g):
                return False
    return True


def stabilises_vertex_set(g, X, nn):
    return frozenset(act(g, x, nn) for x in X) == X


res = {}
for nn in (5, 6):
    full = (1 << nn) - 1
    # C1 direction set D
    D = tuple(range(nn // 2))
    def in_stab_dirs(g, D=D):
        return frozenset(g[1][i] for i in D) == frozenset(D)
    res[("C1", nn)] = pointwise_stab_subset_of(nn, [0, mask(D)], in_stab_dirs)
    # C2 subcube through y on D
    y = 0b10110 & full if nn == 5 else 0b110100
    sub = frozenset(y ^ s for s in range(1 << nn) if s & ~mask(D) == 0)
    def in_stab_sub(g, sub=sub):
        return stabilises_vertex_set(g, sub, nn)
    res[("C2", nn)] = pointwise_stab_subset_of(nn, [y, y ^ mask(D)], in_stab_sub)
    # C3 ordered partition into m blocks
    blocks = [tuple(range(0, 2)), tuple(range(2, 4)), tuple(range(4, nn))]
    def in_stab_part(g, blocks=blocks):
        return all(frozenset(g[1][i] for i in b) == frozenset(b) for b in blocks)
    res[("C3", nn)] = pointwise_stab_subset_of(nn, [0] + [mask(b) for b in blocks[:-1]], in_stab_part)
    # C4 no vertex support of size k with 2^k < n, for t_x Alt t_x and S~
    k = 2  # 2^2 = 4 < 5, 6
    x = 0b00011
    def in_conj_alt(g, x=x):
        # g in t_x Alt t_x  iff  g = (x + pi x, pi) with pi even
        t, pi = g
        return sign(pi) == 0 and t == (act((0, pi), x, nn) ^ x)
    def in_Stilde(g):
        t, pi = g
        return t == (full if sign(pi) == 1 else 0)
    verts = list(range(1 << nn))
    found_conj = False
    found_st = False
    # a vertex set S is a support iff its pointwise stabiliser lies in the group; test all k-sets
    # (the pointwise stabiliser of a set of size < k is larger, so size exactly k and below suffice)
    for size in range(0, k + 1):
        for S in itertools.combinations(verts, size):
            if not found_conj and pointwise_stab_subset_of(nn, S, in_conj_alt):
                found_conj = True
            if not found_st and pointwise_stab_subset_of(nn, S, in_Stilde):
                found_st = True
        # stop early if both found
    res[("C4 conjAlt has support of size <=2", nn)] = found_conj
    res[("C4 Stilde has support of size <=2", nn)] = found_st
    # group orders and indices
    oc = sum(1 for g in all_aut(nn) if in_conj_alt(g))
    os_ = sum(1 for g in all_aut(nn) if in_Stilde(g))
    tot = (1 << nn) * math.factorial(nn)
    res[("C5 index conjAlt", nn)] = (tot // oc, 2 ** (nn + 1))
    res[("C5 index Stilde", nn)] = (tot // os_, 2 ** nn)

for key in sorted(res, key=str):
    log(key, res[key])

log("C6 note's bound 'orbit <= 2 N^(1/2)' against index 2^(n+1) of t_x Alt_n t_x:")
for nn in (3, 4, 5, 10, 20, 40):
    N = 2 ** nn * (nn + 2 ** (nn - 1))
    log("   n=%d  2^(n+1)=%d  2*sqrt(N)=%.1f  holds=%s" % (nn, 2 ** (nn + 1), 2 * math.sqrt(N), 2 ** (nn + 1) <= 2 * math.sqrt(N)))

# ---------------- Part D ----------------
# A sixth quotation found in this audit: Harman, Kalinov, arXiv 1901.05080, Section 2.1, p. 9.
# Prop 2.1.1 as printed: N > 10, r < N/2, [S_N : G] < C(N, r) ==> up to conjugation G >= A_{N-j}, j < r.
# Thm 2.1.3 as printed: [S_N : G] < C(N, r), N > 2r + 8 ==> G conj. to S_{N-j} x H or A_{N-j} x H, j <= r.
# Test G = S_m wr S_2, N = 2m. Its index is the number of unordered balanced bipartitions, counted here.
def balanced_bipartitions(NN):
    m = NN // 2
    cnt = 0
    for A_ in itertools.combinations(range(NN), m):
        if 0 in A_:  # unordered: fix the block containing 0
            cnt += 1
    return cnt


NN = 12
ix = balanced_bipartitions(NN)
log("D1 N=12: [S_12 : S_6 wr S_2] (counted bipartitions) =", ix, "; C(12,5) =", math.comb(12, 5),
    "; r=5 < N/2=6, N>10; index < C(12,5):", ix < math.comb(12, 5))
# does G contain Alt(S) for some S with |S| >= N - 4 = 8 (j < 5)?  3-cycle test on every 8-set
Ah = frozenset(range(6))


def pres12(p):
    img = frozenset(p[a] for a in Ah)
    return img == Ah or img == frozenset(range(6, 12))


def cyc12(a, b, c):
    p = list(range(12))
    p[a], p[b], p[c] = b, c, a
    return p


found = False
for S in itertools.combinations(range(12), 8):
    if all(pres12(cyc12(a, b, c)) for a, b, c in itertools.permutations(S, 3)):
        found = True
        break
log("D2 S_6 wr S_2 contains Alt on some 8 points (Prop 2.1.1 conclusion, j<5):", found)
for NN, r in ((100, 45), (200, 95)):
    half = math.comb(NN, NN // 2) // 2
    log("D3 Thm 2.1.3 hypotheses N=%d, r=%d: N > 2r+8: %s; (1/2)C(N,N/2) < C(N,r): %s"
        % (NN, r, NN > 2 * r + 8, half < math.comb(NN, r)))

log("DONE")
