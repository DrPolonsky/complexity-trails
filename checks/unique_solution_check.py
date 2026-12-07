# unique_solution_check.py -- sanity checks for the (ker, coker) table of the main expedition.
# Standard library only. Run:  python unique_solution_check.py   (writes unique_solution_check.log)
#
# Methods:
# 1. Draw random 3-uniform hypergraphs (segments S, hyperedges H) and keep the odd ones: incidence map M: F2^S -> F2^H injective.
# 2. For a twist t in F2^H build the 2-multipede: two feet per segment; a foot triple over a hyperedge h is positive iff its bits sum to t_h.
# 3. Build the canonical feet-system: one variable per foot; z_f + z_f' = 1 per segment; z_a + z_b + z_c = 1 per positive triple.
# 4. Check: the feet-system has at most one solution; it is solvable iff t lies in the image of M; the solution is the orientation.
# 5. Check the self-reduction: adding z_f = 1 keeps at most one solution and is solvable iff f is the chosen foot.
# 6. Check that the normal-equations matrix A^T A of the feet-system is singular, with the two feet of any segment in its kernel.
# 7. Square case: for random nonsingular I x J matrices, A^T A is nonsingular and (A^T A)^-1 A^T b solves A x = b.
# 8. Overdetermined injective random matrices: how often A^T A is singular over F2.
import itertools, random
LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)

def solve(rows, ncols):
    """rows: list of (mask, rhs). Returns (rank, consistent, solution or None if not unique/inconsistent)."""
    piv = {}
    consistent = True
    for mask, rhs in rows:
        while mask:
            p = mask.bit_length() - 1
            if p in piv:
                m2, r2 = piv[p]; mask ^= m2; rhs ^= r2
            else:
                piv[p] = (mask, rhs); break
        else:
            if rhs: consistent = False
    rank = len(piv)
    sol = None
    if consistent and rank == ncols:
        x = 0
        for p in sorted(piv):            # back-substitution from low pivots up
            mask, rhs = piv[p]
            rest = mask & ~(1 << p)
            val = rhs ^ (bin(rest & x).count("1") & 1)
            if val: x |= (1 << p)
        sol = x
    return rank, consistent, sol

def rank_only(masks):
    return solve([(m, 0) for m in masks], 0)[0]

def odd_hypergraph(nS, nH, rng):
    triples = list(itertools.combinations(range(nS), 3))
    while True:
        H = rng.sample(triples, nH)
        cols = [sum(1 << j for j, h in enumerate(H) if s in h) for s in range(nS)]   # M as columns: segment -> hyperedges
        if rank_only(cols) == nS:
            return H

def feet_system(nS, H, t):
    var = lambda s, b: 2 * s + b
    rows = [((1 << var(s, 0)) | (1 << var(s, 1)), 1) for s in range(nS)]
    for j, h in enumerate(H):
        for bits in itertools.product((0, 1), repeat=3):
            if sum(bits) % 2 == t[j]:
                rows.append((sum(1 << var(s, b) for s, b in zip(h, bits)), 1))
    return rows

rng = random.Random(20261206)
out("== 1-6. Multipede feet-systems over odd hypergraphs ==")
out("  |S| |H| | systems | at most one solution | solvable iff twist in im M | solution = orientation | self-reduction ok | A^T A singular, feet pairs in kernel")
allok = True
for nS, extra in [(8, 3), (10, 4), (12, 4), (14, 5), (16, 6)]:
    nH = nS + extra; c = dict(n=0, uniq=0, iff=0, ori=0, red=0, ata=0)
    for trial in range(40):
        H = odd_hypergraph(nS, nH, rng)
        Mrows = [sum(1 << s for s in h) for h in H]                         # equations of M x = t
        for kind in ("orientable", "random twist"):
            if kind == "orientable":
                x0 = rng.getrandbits(nS); t = [bin(m & x0).count("1") & 1 for m in Mrows]
            else:
                t = [rng.getrandbits(1) for _ in H]
            rM, consM, solM = solve(list(zip(Mrows, t)), nS)
            rows = feet_system(nS, H, t); nv = 2 * nS
            r, cons, sol = solve(rows, nv)
            c["n"] += 1
            c["uniq"] += (r == nv)
            c["iff"] += (cons == consM)
            if cons:
                expect = sum(1 << (2 * s + ((solM >> s) & 1)) for s in range(nS))
                c["ori"] += (sol == expect)
                f = rng.randrange(nv)
                r2, cons2, _ = solve(rows + [(1 << f, 1)], nv)
                c["red"] += (r2 == nv and cons2 == bool((sol >> f) & 1))
            else:
                c["ori"] += 1
                f = rng.randrange(nv)
                r2, cons2, _ = solve(rows + [(1 << f, 1)], nv)
                c["red"] += (r2 == nv and not cons2)
            # A^T A as rows over the variables
            ata = [0] * nv
            for mask, _ in rows:
                for i in range(nv):
                    if (mask >> i) & 1: ata[i] ^= mask
            pair_in_kernel = all(all((bin(ata[i] & (3 << (2 * s))).count("1") & 1) == 0 for i in range(nv)) for s in range(nS))
            c["ata"] += (rank_only(ata) < nv and pair_in_kernel)
    ok = all(c[k] == c["n"] for k in ("uniq", "iff", "ori", "red", "ata")); allok &= ok
    out(f"  {nS:3d} {nH:3d} | {c['n']:7d} | {c['uniq']:20d} | {c['iff']:25d} | {c['ori']:22d} | {c['red']:17d} | {c['ata']:8d}   {'ok' if ok else 'FAIL'}")
out("all multipede checks hold:", allok)

out("")
out("== 7. Square nonsingular systems: x = (A^T A)^-1 A^T b ==")
def matvec(rows, x): return sum(((bin(r & x).count("1") & 1) << i) for i, r in enumerate(rows))
def transpose(rows, ncols): return [sum(((rows[i] >> j) & 1) << i for i in range(len(rows))) for j in range(ncols)]
good = 0; tot = 0
for n in (6, 10, 14, 18):
    for _ in range(100):
        while True:
            A = [rng.getrandbits(n) for _ in range(n)]
            if rank_only(A) == n: break
        At = transpose(A, n)
        AtA = [sum(((bin(At[i] & At[j]).count("1") & 1) << j) for j in range(n)) for i in range(n)]   # (A^T A)_{ij} = <col i, col j>
        b = rng.getrandbits(n); Atb = matvec(At, b)
        r, cons, x = solve([(AtA[i], (Atb >> i) & 1) for i in range(n)], n)
        tot += 1; good += (r == n and cons and matvec(A, x) == b)
out(f"square nonsingular systems tested: {tot}; A^T A nonsingular and the formula solves A x = b in {good}")

out("")
out("== 8. Overdetermined injective matrices (m rows, n columns): how often is A^T A singular? ==")
for n, m in [(8, 10), (8, 12), (12, 16), (12, 24)]:
    sing = 0; tot = 0
    while tot < 400:
        A = [rng.getrandbits(n) for _ in range(m)]
        At = transpose(A, n)
        if rank_only(At) < n: continue
        AtA = [sum(((bin(At[i] & At[j]).count("1") & 1) << j) for j in range(n)) for i in range(n)]
        tot += 1; sing += (rank_only(AtA) < n)
    out(f"  n = {n:2d}, m = {m:2d}: injective samples {tot}, with A^T A singular {sing} ({100 * sing / tot:.0f}%)")
open("unique_solution_check.log", "w").write("\n".join(LOG) + "\n")
