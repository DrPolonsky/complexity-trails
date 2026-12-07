"""T-06 checks: small computations behind cells of the table beyond F_2.

Run: python3 -I checks/T-06_table_checks.py > checks/T-06_table_checks.log

C1  Over Z_{p^k}: ker A = 0  iff  (A mod p) has trivial kernel over F_p.
C2  For A: G^J -> G^I (G = Z_m), |ker A| * |G|^|I| = |coker A| * |G|^|J|.
C3  Digit-by-digit (Hensel) solver for systems over Z_{p^k} whose kernel is 0:
    it decides solvability and finds the solution, agreeing with brute force.
    Each step solves an F_p system with matrix (A mod p) and uses the
    self-reduction "x_j = c iff the system plus [x_j = c] is solvable".
C4  Embedding of F_2-systems into Z_{2^k}-systems: x_j in Z_{2^k}, equations
    2 x_j = 0 and A x = 2^{k-1} b.  Solution sets correspond bijectively.
C5  Row 4 symmetry examples: x_1+...+x_p = 1 over Z_{p^k} has no solution that is
    constant on the variables; x+y = 1 over Z_p (p odd) has one (x=y=1/2).
C6  The oriented boundary map d: Z_m^E -> Z_m^V of a connected graph has
    coker isomorphic to Z_m (the total sum), and ker of size m^(|E|-|V|+1).
    The class 2^{q-1} in coker = Z_{2^q} lies in 2*coker for q >= 2.
Seeds are fixed. Pure python, no numpy.
"""
import itertools
import random

random.seed(20261207)


def mat_vec(A, x, m):
    return tuple(sum(a * xi for a, xi in zip(row, x)) % m for row in A)


def all_vectors(n, m):
    return itertools.product(range(m), repeat=n)


def kernel_size(A, ncols, m):
    zero = tuple(0 for _ in A)
    return sum(1 for x in all_vectors(ncols, m) if mat_vec(A, x, m) == zero)


def image_size(A, ncols, m):
    return len({mat_vec(A, x, m) for x in all_vectors(ncols, m)})


def solutions(A, b, ncols, m):
    b = tuple(bi % m for bi in b)
    return [x for x in all_vectors(ncols, m) if mat_vec(A, x, m) == b]


def rand_matrix(r, c, m):
    return [[random.randrange(m) for _ in range(c)] for _ in range(r)]


# ---------- F_p elimination (used by the Hensel solver) ----------
def solve_mod_p_unique(A, b, p):
    """Return (solvable, solution or None) for A x = b over F_p, assuming
    A has trivial kernel over F_p. Uses Gaussian elimination."""
    rows = [list(r) + [bi] for r, bi in zip(A, b)]
    nr, nc = len(rows), len(A[0])
    piv_cols = []
    r = 0
    for c in range(nc):
        pr = next((i for i in range(r, nr) if rows[i][c] % p), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [(v * inv) % p for v in rows[r]]
        for i in range(nr):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(vi - f * vr) % p for vi, vr in zip(rows[i], rows[r])]
        piv_cols.append(c)
        r += 1
    assert len(piv_cols) == nc, "kernel over F_p is not trivial"
    for i in range(r, nr):
        if rows[i][nc] % p:
            return False, None
    x = [0] * nc
    for i, c in enumerate(piv_cols):
        x[c] = rows[i][nc] % p
    return True, tuple(x)


def hensel_solve(A, b, p, k):
    """Solve A x = b over Z_{p^k} when (A mod p) has trivial kernel."""
    m = p ** k
    Ap = [[a % p for a in row] for row in A]
    resid = [bi % m for bi in b]
    x = [0] * len(A[0])
    for i in range(k):
        ok, d = solve_mod_p_unique(Ap, [r % p for r in resid], p)
        if not ok:
            return False, None
        for j in range(len(x)):
            x[j] += (p ** i) * d[j]
        Ad = mat_vec(A, d, m)
        # resid := (resid - A d) / p, computed in Z_{p^{k-i}} then lifted
        resid = [((r - a) % m) for r, a in zip(resid, Ad)]
        assert all(r % p == 0 for r in resid)
        resid = [r // p for r in resid]
    x = tuple(v % m for v in x)
    return True, x


def c1():
    print("C1: ker over Z_{p^k} trivial iff ker of (A mod p) over F_p trivial")
    n_ok = n = 0
    for (p, k) in [(2, 2), (2, 3), (3, 2)]:
        m = p ** k
        for _ in range(150):
            r = random.randint(1, 3)
            c = random.randint(1, 3)
            if m ** c > 800:
                c = 2
            A = rand_matrix(r, c, m)
            if random.random() < 0.3:  # bias towards non-units
                A = [[(p * a) % m if random.random() < 0.5 else a for a in row] for row in A]
            t1 = kernel_size(A, c, m) == 1
            t2 = kernel_size([[a % p for a in row] for row in A], c, p) == 1
            n += 1
            n_ok += (t1 == t2)
    print(f"   agreement {n_ok}/{n}")
    return n_ok == n


def c2():
    print("C2: |ker| * m^|I| == |coker| * m^|J| for A: Z_m^J -> Z_m^I")
    n_ok = n = 0
    for m in [2, 3, 4, 6, 8, 9]:
        for _ in range(60):
            r = random.randint(1, 3)
            c = random.randint(1, 3)
            while m ** c > 800:
                c -= 1
            A = rand_matrix(r, c, m)
            ker = kernel_size(A, c, m)
            coker = m ** r // image_size(A, c, m)
            n += 1
            n_ok += (ker * m ** r == coker * m ** c)
    print(f"   identity holds {n_ok}/{n}")
    return n_ok == n


def c3():
    print("C3: Hensel solver = brute force on systems with trivial kernel over Z_{p^k}")
    n_ok = n = solvable = 0
    for (p, k) in [(2, 2), (2, 3), (3, 2), (5, 2)]:
        m = p ** k
        tries = 0
        while tries < 120:
            c = random.randint(1, 3)
            while m ** c > 1000:
                c -= 1
            r = random.randint(c, c + 2)
            A = rand_matrix(r, c, m)
            if kernel_size([[a % p for a in row] for row in A], c, p) != 1:
                continue
            tries += 1
            # right-hand sides: half from the image, half random
            if random.random() < 0.5:
                x0 = tuple(random.randrange(m) for _ in range(c))
                b = mat_vec(A, x0, m)
            else:
                b = tuple(random.randrange(m) for _ in range(r))
            sols = solutions(A, b, c, m)
            ok, x = hensel_solve(A, b, p, k)
            n += 1
            assert len(sols) <= 1
            if ok:
                solvable += 1
                n_ok += (sols == [x])
            else:
                n_ok += (sols == [])
    print(f"   agreement {n_ok}/{n} ({solvable} solvable)")
    return n_ok == n


def c4():
    print("C4: F_2 system  ->  Z_{2^k} system {2 x_j = 0, A x = 2^{k-1} b}")
    n_ok = n = 0
    for k in [2, 3]:
        m = 2 ** k
        for _ in range(100):
            c = random.randint(1, 3)
            r = random.randint(1, 4)
            A = rand_matrix(r, c, 2)
            b = tuple(random.randrange(2) for _ in range(r))
            s2 = solutions(A, b, c, 2)
            # lifted system over Z_{2^k}
            L = [list(row) for row in A] + [[2 if j == jj else 0 for jj in range(c)] for j in range(c)]
            rhs = tuple((2 ** (k - 1)) * bi for bi in b) + tuple(0 for _ in range(c))
            sm = solutions(L, rhs, c, m)
            mapped = sorted(tuple(v * 2 ** (k - 1) for v in s) for s in s2)
            n += 1
            n_ok += (sorted(sm) == mapped)
    print(f"   solution sets correspond {n_ok}/{n}")
    return n_ok == n


def c5():
    print("C5: row 4 symmetry examples")
    res = True
    for (p, k) in [(2, 1), (2, 2), (3, 1), (3, 2), (5, 1)]:
        m = p ** k
        const = [c for c in range(m) if (p * c) % m == 1 % m]
        A = [[1] * p]
        nsol = len(solutions(A, (1,), p, m)) if m ** p <= 4000 else None
        print(f"   x_1+...+x_{p} = 1 over Z_{m}: constant solutions {const}; "
              f"number of solutions {nsol}")
        res &= (const == [])
    for p in [3, 5, 7]:
        half = pow(2, p - 2, p)
        ok = (2 * half) % p == 1
        print(f"   x+y = 1 over Z_{p}: symmetric solution x=y={half}: {ok}")
        res &= ok
    return res


def smith_invariants(M):
    """Invariant factors of an integer matrix (list of nonzero diagonal entries)."""
    M = [row[:] for row in M]
    nr, nc = len(M), len(M[0])
    diag = []
    t = 0
    while t < min(nr, nc):
        nz = [(abs(M[i][j]), i, j) for i in range(t, nr) for j in range(t, nc) if M[i][j]]
        if not nz:
            break
        _, i, j = min(nz)
        M[t], M[i] = M[i], M[t]
        for row in M:
            row[t], row[j] = row[j], row[t]
        done = False
        while not done:
            done = True
            for i in range(t + 1, nr):
                q = M[i][t] // M[t][t]
                if q:
                    M[i] = [a - q * b for a, b in zip(M[i], M[t])]
                if M[i][t]:
                    done = False
            for j in range(t + 1, nc):
                q = M[t][j] // M[t][t]
                if q:
                    for row in M:
                        row[j] -= q * row[t]
                if M[t][j]:
                    done = False
            if not done:
                nz = [(abs(M[i][j]), i, j) for i in range(t, nr) for j in range(t, nc)
                      if M[i][j] and (i == t or j == t)]
                _, i, j = min(nz)
                M[t], M[i] = M[i], M[t]
                for row in M:
                    row[t], row[j] = row[j], row[t]
                continue
            # divisibility condition
            bad = [(i, j) for i in range(t + 1, nr) for j in range(t + 1, nc) if M[i][j] % M[t][t]]
            if bad:
                i, _ = bad[0]
                M[t] = [a + b for a, b in zip(M[t], M[i])]
                done = False
        diag.append(abs(M[t][t]))
        t += 1
    return diag


def c6():
    print("C6: oriented boundary map of connected graphs over Z_m")
    res = True
    graphs = {
        "K4": [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
        "C5": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)],
        "K33": [(a, b) for a in range(3) for b in range(3, 6)],
        "Q3": [(u, u ^ (1 << i)) for u in range(8) for i in range(3) if u < u ^ (1 << i)],
    }
    for name, E in graphs.items():
        V = sorted({v for e in E for v in e})
        D = [[(1 if e[1] == v else -1 if e[0] == v else 0) for e in E] for v in V]
        inv = smith_invariants(D)
        nonunit = [d for d in inv if d != 1]
        zero_rows = len(V) - len(inv)
        # over Z: coker = Z^{zero_rows} + sum Z/d ; expect all invariant factors 1, one zero row
        ok = (nonunit == [] and zero_rows == 1)
        for m in [2, 3, 4, 8]:
            # over Z_m: coker = Z_m (one zero row); |ker| = m^{|E| - rank} = m^{|E|-|V|+1}
            pass
        print(f"   {name}: |V|={len(V)} |E|={len(E)} invariant factors over Z all 1: "
              f"{nonunit == []}; zero rows {zero_rows}; so coker over Z_m = Z_m, "
              f"|ker| = m^{len(E) - len(V) + 1}")
        res &= ok
    # brute-force confirmation on C5 over Z_4 (|E|=5, 4^5 = 1024 vectors)
    E = graphs["C5"]
    V = sorted({v for e in E for v in e})
    D = [[(1 if e[1] == v else -1 if e[0] == v else 0) for e in E] for v in V]
    m = 4
    ker = kernel_size(D, len(E), m)
    img = image_size(D, len(E), m)
    coker = m ** len(V) // img
    print(f"   C5 over Z_4 by brute force: |ker| = {ker}, |coker| = {coker}")
    res &= (ker == 4 and coker == 4)
    for q in [1, 2, 3, 4]:
        m = 2 ** q
        t = 2 ** (q - 1)
        in_2coker = (t % 2 == 0) if q >= 2 else False
        print(f"   q={q}: class 2^(q-1)={t} in Z_{m}; lies in 2*Z_{m}: {in_2coker}; "
              f"order {m // __import__('math').gcd(t, m)}")
    return res


if __name__ == "__main__":
    results = {}
    for f in [c1, c2, c3, c4, c5, c6]:
        results[f.__name__] = f()
    print("SUMMARY", results, "ALL PASS" if all(results.values()) else "SOME FAIL")
