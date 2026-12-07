"""Audit of Z-01, entry B-002: count the solutions of the systems E_a H^u of
Atserias, Bulatov, Dawar (preprint NI07002, Section 3, equations (1) to (3);
TCS 2009, Definition 6 and equations (1) to (3)).

Run: python3 -I checks/audit_Z-01_abd_solutions.py > checks/audit_Z-01_abd_solutions.log

The system is built literally from equations (1), (2), (3) over G = Z_{m_1} x ... x Z_{m_r}.
It has integer coefficients, so it splits into one system over Z_{m_s} per factor.
Each is solved by elimination over Z_{p^k} (full pivoting on minimal p-adic valuation),
which needs m_s to be a prime power. The number of solutions is the product over factors.

Compared with the hand-in's claim: for connected H, E_0 H^u has |G|^(|E|-|V|+1)
solutions; and with Lemma 5: E_a H^u is unsatisfiable for a != 0.
No use is made of the circulation argument.
"""
import itertools


def factor_prime_power(m):
    for p in range(2, m + 1):
        if m % p == 0:
            k = 0
            mm = m
            while mm % p == 0:
                mm //= p
                k += 1
            if mm != 1:
                raise ValueError("not a prime power")
            return p, k
    raise ValueError(m)


def val(x, p, k):
    """p-adic valuation of x in Z_{p^k}; k for zero."""
    x %= p ** k
    if x == 0:
        return k
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def count_solutions(rows, rhs, nvars, m):
    """Number of x in Z_m^nvars with rows x = rhs (mod m), m a prime power."""
    p, k = factor_prime_power(m)
    A = [[c % m for c in r] + [b % m] for r, b in zip(rows, rhs)]
    nrows = len(A)
    cols = list(range(nvars))
    r = 0
    diag_vals = []
    active_cols = cols[:]
    while r < nrows and active_cols:
        best = None
        for i in range(r, nrows):
            for j in active_cols:
                if A[i][j] % m:
                    v = val(A[i][j], p, k)
                    if best is None or v < best[0]:
                        best = (v, i, j)
                        if v == 0:
                            break
            if best is not None and best[0] == 0:
                break
        if best is None:
            break
        v, i, j = best
        A[r], A[i] = A[i], A[r]
        piv = A[r][j]
        u = piv // (p ** v)  # unit part
        uinv = pow(u, -1, m)
        # eliminate column j from other rows (pivot valuation is minimal, so it divides)
        for i2 in range(nrows):
            if i2 != r and A[i2][j] % m:
                f = (A[i2][j] // (p ** v)) * uinv % m
                A[i2] = [(a - f * b) % m for a, b in zip(A[i2], A[r])]
        # column operations on the remaining entries of row r are change of variables;
        # they do not change the count, so clear them conceptually: the row reduces to
        # piv * y_j = b_r after the substitution y_j = x_j + sum (A[r][c]/piv') x_c,
        # which is valid because every A[r][c] has valuation >= v.
        for c in active_cols:
            if c != j:
                assert val(A[r][c], p, k) >= v
        diag_vals.append((v, A[r][-1]))
        active_cols.remove(j)
        r += 1
    # remaining rows: all coefficients on active columns are zero mod m
    for i in range(r, nrows):
        assert all(A[i][c] % m == 0 for c in active_cols)
        if A[i][-1] % m:
            return 0
    total = 1
    for v, b in diag_vals:
        if val(b, p, k) < v:
            return 0
        total *= p ** v
    total *= m ** len(active_cols)
    return total


def system(edges, u, G, a):
    """Equations (1)-(3) for graph (V, edges), distinguished vertex u, group G given as
    a list of moduli, charge a (a tuple). Returns (variables, equations) with each equation
    a (list of variables, rhs tuple)."""
    elems = list(itertools.product(*[range(m) for m in G]))
    add = lambda *xs: tuple(sum(c) % m for c, m in zip(zip(*xs), G))
    V = sorted({v for e in edges for v in e})
    inc = {v: [e for e in edges if v in e] for v in V}
    var = {}
    for v in V:
        assert len(inc[v]) == 3, "H must be 3-regular"
        for e in inc[v]:
            for i in elems:
                var[(v, e, i)] = len(var)
    eqs = []
    for v in V:
        e1, e2, e3 = inc[v]
        for i, j, k in itertools.product(elems, repeat=3):
            rhs = add(i, j, k) if v != u else add(i, j, k, a)
            eqs.append(([var[(v, e1, i)], var[(v, e2, j)], var[(v, e3, k)]], rhs))
    for e in edges:
        v1, v2 = e
        for i, j in itertools.product(elems, repeat=2):
            eqs.append(([var[(v1, e, i)], var[(v2, e, j)]], add(i, j)))
    return var, eqs


def count(edges, u, G, a):
    var, eqs = system(edges, u, G, a)
    n = len(var)
    total = 1
    for s, m in enumerate(G):
        rows = []
        rhs = []
        for vs, b in eqs:
            r = [0] * n
            for x in vs:
                r[x] += 1
            rows.append(r)
            rhs.append(b[s])
        total *= count_solutions(rows, rhs, n, m)
    return total


def connected(edges):
    V = sorted({v for e in edges for v in e})
    seen = {V[0]}
    stack = [V[0]]
    while stack:
        x = stack.pop()
        for e in edges:
            if x in e:
                y = e[0] if e[1] == x else e[1]
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
    return len(seen) == len(V)


GRAPHS = {
    "K4": [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
    "K33": [(a, b) for a in (0, 1, 2) for b in (3, 4, 5)],
    "prism": [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)],
    "two K4 (disconnected)": [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
                              (4, 5), (4, 6), (4, 7), (5, 6), (5, 7), (6, 7)],
}
GROUPS = {"Z2": [2], "Z3": [3], "Z4": [4], "Z2xZ2": [2, 2], "Z5": [5]}


def main():
    for gname, edges in GRAPHS.items():
        V = {v for e in edges for v in e}
        E = len(edges)
        for Gname, G in GROUPS.items():
            if gname == "two K4 (disconnected)" and Gname not in ("Z2", "Z3"):
                continue
            order = 1
            for m in G:
                order *= m
            zero = tuple(0 for _ in G)
            n0 = count(edges, 0, G, zero)
            predicted = order ** (E - len(V) + 1)
            nonzero = [a for a in itertools.product(*[range(m) for m in G]) if any(a)]
            sat_nonzero = [a for a in nonzero if count(edges, 0, G, a) > 0]
            print(f"{gname:22s} |V|={len(V):2d} |E|={E:2d} connected={connected(edges)!s:5s} G={Gname:6s} "
                  f"#sol(E_0)={n0} claimed |G|^(|E|-|V|+1)={predicted} match={n0 == predicted} "
                  f"E_a solvable for some a!=0: {bool(sat_nonzero)}")


if __name__ == "__main__":
    main()
