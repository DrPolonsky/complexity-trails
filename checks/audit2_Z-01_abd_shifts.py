"""Second audit of Z-01, B-002, unique-witness test (a): the claim of run 2 that the
G-valued circulations d act on E_0^{Hu} by automorphisms x^{v,e}_i -> x^{v,e}_{i+d_{v,e}},
freely and transitively on the solutions.

Independent of the scout's scratch check (not in the repository) and of
checks/audit_Z-01_abd_solutions.py. G = Z_m. Equations (1)-(3) of ABD (journal p. 1670) are
built literally as a set of (sorted tuple of variables, right-hand side). Solutions are
found by Gaussian elimination over GF(m), m prime, on the literal equations, without
assuming the circulation form; every solution is checked against the full equation set.
Then: each circulation shift maps the equation set onto itself (automorphism), the orbit
of the solution x^{v,e}_i = i has one element per circulation (free), and equals the
solution set (transitive).
"""
from itertools import product


def graph(name):
    if name == "K4":
        V = [0, 1, 2, 3]
        E = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    elif name == "prism":
        V = list(range(6))
        E = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    return V, E


def equations(V, E, m, a, u=0):
    inc = {v: [e for e in E if v in e] for v in V}
    eqs = set()
    G = range(m)
    for v in V:
        e1, e2, e3 = inc[v]
        for i, j, k in product(G, repeat=3):
            rhs = (i + j + k + (a if v == u else 0)) % m
            eqs.add((tuple(sorted([(v, e1, i), (v, e2, j), (v, e3, k)])), rhs))
    for e in E:
        v1, v2 = e
        for i, j in product(G, repeat=2):
            eqs.add((tuple(sorted([(v1, e, i), (v2, e, j)])), (i + j) % m))
    return eqs


def satisfies(assign, eqs, m):
    return all(sum(assign[x] for x in xs) % m == r for xs, r in eqs)


def all_solutions(V, E, m, eqs):
    """All solutions over GF(m), m prime, by Gaussian elimination on the literal equation set
    and enumeration of the affine solution space. Does not assume the circulation form."""
    variables = sorted({x for xs, _ in eqs for x in xs})
    idx = {x: n for n, x in enumerate(variables)}
    N = len(variables)
    rows = []
    for xs, r in eqs:
        row = [0] * (N + 1)
        for x in xs:
            row[idx[x]] = (row[idx[x]] + 1) % m
        row[N] = r % m
        rows.append(row)
    piv_cols, rank = [], 0
    for c in range(N):
        pr = next((i for i in range(rank, len(rows)) if rows[i][c] % m), None)
        if pr is None:
            continue
        rows[rank], rows[pr] = rows[pr], rows[rank]
        inv = pow(rows[rank][c], m - 2, m)
        rows[rank] = [(a * inv) % m for a in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][c] % m:
                f = rows[i][c]
                rows[i] = [(a - f * b) % m for a, b in zip(rows[i], rows[rank])]
        piv_cols.append(c)
        rank += 1
    if any(all(a == 0 for a in row[:N]) and row[N] for row in rows):
        return []
    free = [c for c in range(N) if c not in piv_cols]
    sols = []
    for vals in product(range(m), repeat=len(free)):
        x = [0] * N
        for c, v in zip(free, vals):
            x[c] = v
        for r_i, c in enumerate(piv_cols):
            x[c] = (rows[r_i][N] - sum(rows[r_i][f] * x[f] for f in free)) % m
        sols.append(dict(zip(variables, x)))
    return sols


def circulations(V, E, m):
    inc = {v: [e for e in E if v in e] for v in V}
    out = []
    for vals in product(range(m), repeat=len(E)):
        flow = dict(zip(E, vals))  # flow on e from e[0] to e[1]
        d = {}
        for e in E:
            d[(e[0], e)] = flow[e]
            d[(e[1], e)] = (-flow[e]) % m
        if all(sum(d[(v, e)] for e in inc[v]) % m == 0 for v in V):
            out.append(d)
    return out


def shift(eqs, d, m):
    def s(x):
        v, e, i = x
        return (v, e, (i + d[(v, e)]) % m)
    return {(tuple(sorted(s(x) for x in xs)), r) for xs, r in eqs}


def main():
    for name, m in [("K4", 2), ("K4", 3), ("prism", 2), ("prism", 3)]:
        V, E = graph(name)
        eqs = equations(V, E, m, 0)
        circ = circulations(V, E, m)
        expected = m ** (len(E) - len(V) + 1)
        auts = all(shift(eqs, d, m) == eqs for d in circ)
        print(f"{name}, Z_{m}: {len(eqs)} equations; circulations {len(circ)} "
              f"(expected |G|^(|E|-|V|+1) = {expected}); every circulation shift maps the "
              f"equation set onto itself: {auts}")
        # solutions without assuming their form: brute force where feasible
        sols = all_solutions(V, E, m, eqs)
        assert all(satisfies(x, eqs, m) for x in sols)
        print(f"  Gaussian elimination over GF({m}): {len(sols)} solutions, each checked")
        base = {x: x[2] for xs, _ in eqs for x in xs}
        assert satisfies(base, eqs, m)
        orbit = []
        for d in circ:
            img = {(v, e, i): (base[(v, e, (i - d[(v, e)]) % m)]) for (v, e, i) in base}
            assert satisfies(img, eqs, m)
            orbit.append(tuple(sorted(img.items())))
        free = len(set(orbit)) == len(circ)
        print(f"  orbit of the base solution under the shifts: {len(set(orbit))} distinct "
              f"solutions; action free: {free}")
        if sols is not None:
            trans = set(orbit) == {tuple(sorted(s.items())) for s in sols}
            print(f"  orbit equals the full solution set (transitive): {trans}")


if __name__ == "__main__":
    main()
