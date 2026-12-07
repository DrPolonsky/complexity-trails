"""Audit of Z-04 (first audit): independent checks of finite claims in the note and entries.

(A) Atserias-Ochremiak Lemma 23 (as used in B-020 and the note, section 2): for a connected
    directed graph H and sigma: V -> Z_q, the Tseitin system A(H, sigma) is solvable iff
    sum(sigma) = 0. Also B-020, unique-witness test (a): a solvable system has exactly
    q^(|E|-|V|+1) solutions. Brute force over small graphs and q in {2, 3, 4}.
(B) Lemma 24 (local triviality): for W inducing a connected subgraph, an assignment to the
    boundary edges extends to the equations at W iff it satisfies the summed equation.
(C) Rossman 2010, p. 12: a hyperplane of an n-dimensional space over F_p has smallest
    support size n-1 under GL(V) (support = set B of vectors whose pointwise stabilizer
    stabilizes the hyperplane). Brute force for (p, n) in {(2,2), (2,3), (3,2), (2,4)}.
(D) The note's twist criterion (i): every system Ax = b has the solvable partner Ax = 0.
    Shown by the trivial assignment; recorded to make the point explicit.
(E) Narrowing 4: 2^(q-1) has order 2 in Z_(2^q) and lies in 2 Z_(2^q) for q >= 2.

Run: python3 -I checks/audit_Z-04_checks.py      Log: checks/audit_Z-04_checks.log
"""
import itertools


# ---------- (A), (B) Tseitin systems over Z_q ----------
def tseitin_solutions(V, E, sigma, q):
    """E: list of directed edges (u, v). Equation at w: sum_out x_e - sum_in x_e = sigma(w)."""
    sols = 0
    for x in itertools.product(range(q), repeat=len(E)):
        ok = True
        for w in V:
            s = 0
            for (e, (a, b)) in enumerate(E):
                if a == w:
                    s += x[e]
                if b == w:
                    s -= x[e]
            if (s - sigma[w]) % q:
                ok = False
                break
        if ok:
            sols += 1
    return sols


GRAPHS = {
    "triangle": ([0, 1, 2], [(0, 1), (1, 2), (2, 0)]),
    "path3": ([0, 1, 2], [(0, 1), (1, 2)]),
    "K4": ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
    "C4+chord": ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
}


def check_A():
    bad = 0
    n = 0
    for name, (V, E) in GRAPHS.items():
        for q in (2, 3, 4):
            if q ** len(E) > 5000:
                continue
            for sig in itertools.product(range(q), repeat=len(V)):
                sigma = dict(zip(V, sig))
                s = tseitin_solutions(V, E, sigma, q)
                solvable = s > 0
                pred = sum(sig) % q == 0
                exp = q ** (len(E) - len(V) + 1) if pred else 0
                n += 1
                if solvable != pred or s != exp:
                    bad += 1
                    print("  MISMATCH", name, q, sig, s, exp)
    print(f"(A) Lemma 23 and solution count q^(|E|-|V|+1): {n} cases, {bad} mismatches")


def check_B():
    # K4, W = {0,1,2} (connected), boundary edges are those touching 3.
    V, E = GRAPHS["K4"]
    W = [0, 1, 2]
    inner = [i for i, (a, b) in enumerate(E) if a in W and b in W]
    bnd = [i for i, (a, b) in enumerate(E) if (a in W) != (b in W)]
    bad = n = 0
    for q in (2, 3):
        for sig in itertools.product(range(q), repeat=len(W)):
            sigma = dict(zip(W, sig))
            for f in itertools.product(range(q), repeat=len(bnd)):
                # summed equation: sum over boundary edges, out of W minus into W
                tot = 0
                for (val, i) in zip(f, bnd):
                    a, b = E[i]
                    tot += val if a in W else -val
                summed = (tot - sum(sig)) % q == 0
                ext = False
                for g in itertools.product(range(q), repeat=len(inner)):
                    x = {}
                    x.update(zip(bnd, f))
                    x.update(zip(inner, g))
                    good = True
                    for w in W:
                        s = sum(x[i] for i, (a, b) in enumerate(E) if a == w) - \
                            sum(x[i] for i, (a, b) in enumerate(E) if b == w)
                        if (s - sigma[w]) % q:
                            good = False
                            break
                    if good:
                        ext = True
                        break
                n += 1
                if ext != summed:
                    bad += 1
    print(f"(B) Lemma 24 on K4 with W = {{0,1,2}}: {n} cases, {bad} mismatches")


# ---------- (C) support size of a hyperplane under GL(V) ----------
def vectors(p, n):
    return list(itertools.product(range(p), repeat=n))


def matmul_vec(M, v, p):
    return tuple(sum(M[i][j] * v[j] for j in range(len(v))) % p for i in range(len(M)))


def det_nonzero(M, p):
    n = len(M)
    A = [list(r) for r in M]
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] % p), None)
        if piv is None:
            return False
        A[c], A[piv] = A[piv], A[c]
        inv = pow(A[c][c], p - 2, p)
        for r in range(c + 1, n):
            f = A[r][c] * inv % p
            A[r] = [(A[r][k] - f * A[c][k]) % p for k in range(n)]
    return True


def gl(p, n):
    out = []
    for entries in itertools.product(range(p), repeat=n * n):
        M = [entries[i * n:(i + 1) * n] for i in range(n)]
        if det_nonzero(M, p):
            out.append(M)
    return out


def check_C():
    for (p, n) in [(2, 2), (3, 2), (2, 3), (2, 4)]:
        G = gl(p, n)
        Vs = vectors(p, n)
        # hyperplane W = {x : x_0 = 0}
        Wset = frozenset(v for v in Vs if v[0] == 0)
        best = None
        for k in range(0, n + 1):
            found = False
            for B in itertools.combinations(Vs, k):
                stab = [M for M in G if all(matmul_vec(M, b, p) == b for b in B)]
                if all(frozenset(matmul_vec(M, w, p) for w in Wset) == Wset for M in stab):
                    found = True
                    break
            if found:
                best = k
                break
        print(f"(C) p={p}, n={n}: |GL|={len(G)}, least support size of a hyperplane = {best} (claim n-1 = {n-1})")


def check_D():
    # trivial: x = 0 solves Ax = 0 for every A
    print("(D) Ax = 0 is solved by x = 0 for every A: criterion (i) of the note is always met")


def check_E():
    for q in range(2, 9):
        m = 2 ** q
        t = 2 ** (q - 1)
        order = next(k for k in range(1, m + 1) if (k * t) % m == 0)
        in2 = any((2 * y) % m == t for y in range(m))
        assert order == 2 and in2
    print("(E) for q = 2..8, 2^(q-1) has order 2 in Z_(2^q) and lies in 2 Z_(2^q): ok")


if __name__ == "__main__":
    check_A()
    check_B()
    check_C()
    check_D()
    check_E()
