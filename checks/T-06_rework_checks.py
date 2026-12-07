#!/usr/bin/env python3
"""T-06, builder run 2: checks for the changes after the first audit.

Run:  python3 -I checks/T-06_rework_checks.py > checks/T-06_rework_checks.log

R0  The elimination routine over Z_{p^k} used below agrees with brute force
    (kernel size, cokernel size, solvability) on small random matrices.
R1  (D1) Over a fixed G of squarefree exponent, a 0/1 system A x = b is solvable
    over G iff every coordinate system A y = pi_{p,t}(b) over F_p is solvable,
    and |ker_G A| = prod_p |ker_{F_p} A|^{r_p}.  Brute force over G.
R2  (D2) The system (E4.1)-(E4.4) of Pakusa's thesis p. 108 (= Graedel-Pakusa
    Lemma 18), built from the structure CFI_q(G,d) of p. 99.  For every z:
    solvable iff sum(d) = z; the matrix does not depend on z; |ker| = q^{|E|}
    (|E| = undirected edges); |coker| > 1.  So every instance lies in row 3.
    Also run over Z_4 and Z_8 (the same construction with q replaced by m;
    this is not Lichter's construction).
R3  (m1) Proposition T computed directly: H^1 = Z_m^E / <zero-sum vectors on
    stars> has m elements, and the sum map kills every generator.
    And 2^{q-1} lies in 2 Z_{2^q} for q >= 2, computed, not hard-coded.
R4  (3.2, row 3, other primes) The embedding S -> T_p(S) from F_p to Z_{p^k}:
    equations p x_j = 0 and A x = p^{k-1} b.  Solution sets correspond, so
    solvability and kernel size are preserved.  Brute force.
"""
import itertools
import random

random.seed(20261207)


# ---------- linear algebra over Z_{p^k} (a local principal ideal ring) ----------
def val(a, p, k):
    """p-adic valuation of a in Z_{p^k}; k for a = 0."""
    a %= p ** k
    if a == 0:
        return k
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def diag_valuations(M, p, k):
    """Diagonalise M over Z_{p^k} by row and column operations.
    Returns the valuations e_i < k of the non-zero diagonal entries."""
    m = p ** k
    A = [[x % m for x in row] for row in M]
    rows = len(A)
    cols = len(A[0]) if rows else 0
    out = []
    r = 0
    active_cols = list(range(cols))
    active_rows = list(range(rows))
    while True:
        best = None
        for i in active_rows:
            for j in active_cols:
                if A[i][j] % m:
                    v = val(A[i][j], p, k)
                    if best is None or v < best[0]:
                        best = (v, i, j)
                        if v == 0:
                            break
            if best and best[0] == 0:
                break
        if best is None:
            break
        v, i0, j0 = best
        piv = A[i0][j0]
        u = piv // (p ** v)              # unit part
        uinv = pow(u, -1, m)
        # clear column j0 in the other rows
        for i in active_rows:
            if i != i0 and A[i][j0] % m:
                f = (A[i][j0] // (p ** v)) * uinv % m
                A[i] = [(A[i][j] - f * A[i0][j]) % m for j in range(cols)]
        # clear row i0 in the other columns
        for j in active_cols:
            if j != j0 and A[i0][j] % m:
                f = (A[i0][j] // (p ** v)) * uinv % m
                for i in range(rows):
                    A[i][j] = (A[i][j] - f * A[i][j0]) % m
        out.append(v)
        active_rows.remove(i0)
        active_cols.remove(j0)
        r += 1
    return out


def ker_coker_size(M, ncols, p, k):
    m = p ** k
    rows = len(M)
    if rows == 0:
        return m ** ncols, 1
    es = diag_valuations(M, p, k)
    r = len(es)
    t = p ** sum(es)
    return t * m ** (ncols - r), t * m ** (rows - r)


def solvable(M, b, ncols, p, k):
    """b in im M iff adding b as a column does not change |coker|."""
    if not M:
        return True
    aug = [row + [bi] for row, bi in zip(M, b)]
    return ker_coker_size(M, ncols, p, k)[1] == ker_coker_size(aug, ncols + 1, p, k)[1]


def brute(M, b, ncols, m):
    nsol = 0
    nker = 0
    for x in itertools.product(range(m), repeat=ncols):
        ax = [sum(a * xi for a, xi in zip(row, x)) % m for row in M]
        if ax == [bi % m for bi in b]:
            nsol += 1
        if all(v == 0 for v in ax):
            nker += 1
    return nsol, nker


def r0():
    print("R0: elimination over Z_{p^k} against brute force")
    ok = tot = 0
    for (p, k) in [(2, 1), (3, 1), (2, 2), (2, 3), (3, 2), (5, 1)]:
        m = p ** k
        for _ in range(60):
            nr, nc = random.randint(1, 4), random.randint(1, 3)
            M = [[random.randrange(m) for _ in range(nc)] for _ in range(nr)]
            b = [random.randrange(m) for _ in range(nr)]
            nsol, nker = brute(M, b, nc, m)
            kk, cc = ker_coker_size(M, nc, p, k)
            # |coker| from |im| = m^nc / |ker|
            cc_brute = m ** nr // (m ** nc // nker)
            tot += 1
            ok += (kk == nker and cc == cc_brute and solvable(M, b, nc, p, k) == (nsol > 0))
    print(f"   agreement {ok}/{tot}")
    return ok == tot


# ---------- R1: squarefree exponent, splitting into prime-field coordinates ----------
def r1():
    print("R1: fixed G of squarefree exponent; G-solvability = all F_p coordinate systems")
    # G given as a list of primes, one per cyclic factor of prime order (fixed basis)
    groups = {"Z2^2": [2, 2], "Z6": [2, 3], "Z3^2": [3, 3], "Z2xZ5": [2, 5],
              "Z2^2xZ3": [2, 2, 3], "Z15": [3, 5]}
    ok = tot = row3 = 0
    for name, ps in groups.items():
        elems = list(itertools.product(*[range(p) for p in ps]))
        for _ in range(70):
            nr, nc = random.randint(1, 4), random.randint(1, 3)
            if len(elems) ** nc > 20000:
                nc = 2
            A = [[random.randint(0, 1) for _ in range(nc)] for _ in range(nr)]
            b = [random.choice(elems) for _ in range(nr)]
            # brute force over G
            nsol = nker = 0
            for x in itertools.product(elems, repeat=nc):
                ax = [tuple(sum(A[i][j] * x[j][t] for j in range(nc)) % ps[t]
                            for t in range(len(ps))) for i in range(nr)]
                if ax == b:
                    nsol += 1
                if all(all(c == 0 for c in v) for v in ax):
                    nker += 1
            # coordinates: one F_p system per factor t
            coord_ok = all(solvable(A, [bi[t] for bi in b], nc, ps[t], 1)
                           for t in range(len(ps)))
            kprod = 1
            for t in range(len(ps)):
                kprod *= ker_coker_size(A, nc, ps[t], 1)[0]
            cok_nontriv = any(ker_coker_size(A, nc, ps[t], 1)[1] > 1 for t in range(len(ps)))
            if nker > 1 and cok_nontriv:
                row3 += 1
            tot += 1
            ok += ((nsol > 0) == coord_ok and nker == kprod)
    print(f"   agreement {ok}/{tot}; of these {row3} lie in row 3")
    return ok == tot


# ---------- R2: Pakusa's CFI_q(G,d) and the system (E4.1)-(E4.4) ----------
def cfi_structure(V, E, q, d):
    """V: ordered list of vertices; E: undirected edges as pairs.  Pakusa p. 99.
    Returns edge nodes, equation nodes and the relations C, I, R."""
    dE = [(v, w) for (v, w) in E] + [(w, v) for (v, w) in E]
    Eout = {v: [e for e in dE if e[0] == v] for v in V}
    edge_nodes = [(e, i) for e in dE for i in range(q)]
    eq_nodes = []
    R = []
    for v in V:
        for rho in itertools.product(range(q), repeat=len(Eout[v])):
            if sum(rho) % q == d[v] % q:
                node = (v, rho)
                eq_nodes.append(node)
                for e, val_ in zip(Eout[v], rho):
                    R.append((node, (e, val_)))
    C = [((e, i), (e, (i + 1) % q)) for e in dE for i in range(q)]
    I = [((e, x), ((e[1], e[0]), y)) for e in dE for x in range(q) for y in range(q)
         if (x + y) % q == 0]
    return edge_nodes, eq_nodes, C, I, R


def cfi_system(V, E, q, d, z):
    """The system of Pakusa p. 108, read off the relations of the structure.
    Variables: edge nodes and vertices.  Returns (matrix, rhs, nvars)."""
    edge_nodes, eq_nodes, C, I, R = cfi_structure(V, E, q, d)
    var = {x: n for n, x in enumerate(edge_nodes)}
    for v in V:
        var[("vertex", v)] = len(var)
    nv = len(var)
    rows, rhs = [], []

    def eq(coeffs, c):
        row = [0] * nv
        for x, a in coeffs:
            row[var[x]] = (row[var[x]] + a) % q
        rows.append(row)
        rhs.append(c % q)
    for (a, b) in C:                       # (E4.1)  e_{i+1} - e_i = 1
        eq([(b, 1), (a, -1)], 1)
    for (a, b) in I:                       # (E4.2)  e_i + f_{-i} = 0
        eq([(a, 1), (b, 1)], 0)
    by_node = {}
    for (node, en) in R:
        by_node.setdefault(node, []).append(en)
    for node in eq_nodes:                  # (E4.3)  v - sum_e e_{rho(e)} = 0
        eq([(("vertex", node[0]), 1)] + [(en, -1) for en in by_node[node]], 0)
    eq([(("vertex", v), 1) for v in V], z)  # (E4.4)  sum_v v = z
    return rows, rhs, nv


def r2():
    print("R2: system (E4.1)-(E4.4) of Pakusa p. 108 on CFI_q(G,d)")
    graphs = {
        "K3": ([0, 1, 2], [(0, 1), (0, 2), (1, 2)]),
        "C4": ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (0, 3)]),
        "K4": ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
    }
    allok = True
    for (p, k) in [(2, 1), (3, 1), (5, 1), (2, 2), (2, 3)]:
        q = p ** k
        for gname, (V, E) in graphs.items():
            if gname == "K4" and q > 4:
                continue
            ds = list(itertools.product(range(q), repeat=len(V)))
            if len(ds) > 30:
                ds = random.sample(ds, 30)
            n_inst = n_ok = 0
            ker_ok = coker_ok = mat_ok = True
            for dt in ds:
                d = dict(zip(V, dt))
                mats = []
                for z in range(q):
                    M, b, nv = cfi_system(V, E, q, d, z)
                    mats.append(M)
                    s = solvable(M, b, nv, p, k)
                    n_inst += 1
                    n_ok += (s == (sum(dt) % q == z))
                kk, cc = ker_coker_size(mats[0], nv, p, k)
                ker_ok &= (kk == q ** len(E))
                coker_ok &= (cc > 1)
                mat_ok &= all(Mz == mats[0] for Mz in mats)
            line_ok = (n_ok == n_inst) and ker_ok and coker_ok and mat_ok
            allok &= line_ok
            print(f"   Z_{q} {gname}: solvable iff sum d = z in {n_ok}/{n_inst}; "
                  f"|ker| = {q}^{len(E)}: {ker_ok}; |coker| > 1: {coker_ok}; "
                  f"matrix independent of z: {mat_ok}")
    return allok


# ---------- R3: Proposition T, the quotient itself ----------
def r3():
    print("R3: H^1 = Z_m^E / <zero-sum vectors on stars>, computed directly")
    graphs = {
        "P3": ([0, 1, 2], [(0, 1), (1, 2)]),
        "K3": ([0, 1, 2], [(0, 1), (0, 2), (1, 2)]),
        "C4": ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (0, 3)]),
        "K4": ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        "K13": ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3)]),
    }
    allok = True
    for (p, k) in [(2, 2), (2, 3), (3, 2)]:
        m = p ** k
        for gname, (V, E) in graphs.items():
            gens = []
            for x in V:
                star = [n for n, e in enumerate(E) if x in e]
                for a, b in itertools.combinations(star, 2):
                    g = [0] * len(E)
                    g[a], g[b] = 1, m - 1
                    gens.append(g)
            # matrix with rows = edges, columns = generators; H^1 = its cokernel
            M = [[g[n] for g in gens] for n in range(len(E))]
            _, h1 = ker_coker_size(M, len(gens), p, k)
            sum_kills = all(sum(g) % m == 0 for g in gens)
            ok = (h1 == m) and sum_kills
            allok &= ok
            print(f"   Z_{m} {gname}: |H^1| = {h1} (expected {m}); sum map kills generators: {sum_kills}")
    for qq in range(1, 6):
        mod = 2 ** qq
        t = 2 ** (qq - 1)
        in2 = any((2 * y) % mod == t for y in range(mod))
        order = next(n for n in range(1, mod + 1) if (n * t) % mod == 0)
        expect = qq >= 2
        allok &= (in2 == expect) and order == 2
        print(f"   q={qq}: 2^(q-1)={t} in 2*Z_{mod}: {in2} (computed); order {order}")
    return allok


# ---------- R4: F_p -> Z_{p^k} embedding ----------
def r4():
    print("R4: S over F_p  ->  T_p(S) over Z_{p^k}: {p x_j = 0, A x = p^(k-1) b}")
    ok = tot = 0
    for (p, k) in [(3, 2), (2, 2), (5, 2), (3, 3)]:
        m = p ** k
        for _ in range(50):
            nr, nc = random.randint(1, 3), random.randint(1, 3)
            if m ** nc > 30000:
                nc = 2
            A = [[random.randrange(p) for _ in range(nc)] for _ in range(nr)]
            b = [random.randrange(p) for _ in range(nr)]
            nsol_s, nker_s = brute(A, b, nc, p)
            TA = [[(p if j == jj else 0) for j in range(nc)] for jj in range(nc)] + A
            Tb = [0] * nc + [(p ** (k - 1)) * bi for bi in b]
            nsol_t, nker_t = brute(TA, Tb, nc, m)
            tot += 1
            ok += (nsol_s == nsol_t and nker_s == nker_t)
    print(f"   solution counts and kernel sizes equal in {ok}/{tot}")
    return ok == tot


if __name__ == "__main__":
    res = {"r0": r0(), "r1": r1(), "r2": r2(), "r3": r3(), "r4": r4()}
    print("SUMMARY", res, "ALL PASS" if all(res.values()) else "SOME FAIL")
