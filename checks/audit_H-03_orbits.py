"""Audit of H-03 (auditor 1): independent recomputation of the orbit numbers.

Run: python3 -I checks/audit_H-03_orbits.py > checks/audit_H-03_orbits.log

Written from the definitions, not from checks/H-03_*.py.
Representation: a vertex is a tuple of n bits; an edge is a frozenset {u, v} of two
vertices at Hamming distance 1. A group element is a pair (s, t), s a permutation of
the positions and t a vertex: v -> w with w[s[i]] = v[i], then w = w xor t.
Sym_n = elements with t = 0.

  A. Number of orbits of F_2^E under Aut(Q_n) and under Sym_n: Burnside, n = 2..5
     (n = 6 as an extra). By weight for n = 2..5 (coefficients of the averaged
     product of (1 + x^len) over edge cycles).
  B. n = 2, 3: orbits by union-find over all 2^|E| vectors (no Burnside).
  C. Structured vectors at n = 4, 5: the orbit is computed as a set (closure under
     generators), the stabiliser by testing every element; |orbit| * |stab| = |G| is
     checked. Stab cap Sym_n and the image of Stab in Sym_n; SP = components of the
     graph of transpositions contained in the group (a group contains Sym(P) for each
     component P of its transposition graph, and no transposition joins two
     components); SP_A for n <= 5: SP, except that the whole set is one part when
     |part| = 5 would need only Alt_5 <= H.
"""
from itertools import permutations, product
from math import factorial
import sys


def cube(n):
    V = list(product((0, 1), repeat=n))
    E = []
    for v in V:
        for i in range(n):
            if v[i] == 0:
                w = list(v); w[i] = 1
                E.append(frozenset((v, tuple(w))))
    idx = {e: k for k, e in enumerate(E)}
    return V, E, idx


def apply(s, t, v):
    w = [0] * len(v)
    for i, b in enumerate(v):
        w[s[i]] = b
    return tuple(a ^ b for a, b in zip(w, t))


def elements(n, translations=True):
    Ts = list(product((0, 1), repeat=n)) if translations else [tuple([0] * n)]
    for s in permutations(range(n)):
        for t in Ts:
            yield s, t


def edge_perm(n, E, idx, s, t):
    out = []
    for e in E:
        a, b = tuple(e)
        out.append(idx[frozenset((apply(s, t, a), apply(s, t, b)))])
    return out


def ncycles(p):
    seen = bytearray(len(p))
    c = []
    for i in range(len(p)):
        if not seen[i]:
            L = 0
            j = i
            while not seen[j]:
                seen[j] = 1
                j = p[j]
                L += 1
            c.append(L)
    return c


def burnside(n, E, idx, translations, by_weight):
    m = len(E)
    total = 0
    count = 0
    poly_tot = [0] * (m + 1)
    for s, t in elements(n, translations):
        p = edge_perm(n, E, idx, s, t)
        cyc = ncycles(p)
        total += 2 ** len(cyc)
        count += 1
        if by_weight:
            poly = [1] + [0] * m
            for L in cyc:
                new = poly[:]
                for k in range(m + 1 - L):
                    if poly[k]:
                        new[k + L] += poly[k]
                poly = new
            for k in range(m + 1):
                poly_tot[k] += poly[k]
    assert total % count == 0
    if by_weight:
        assert all(x % count == 0 for x in poly_tot)
        return total // count, [x // count for x in poly_tot], count
    return total // count, None, count


def unionfind_orbits(n, E, idx):
    m = len(E)
    perms = [edge_perm(n, E, idx, s, t) for s, t in elements(n, True)]
    gens = perms  # all elements; fine for n <= 3

    def act(p, x):
        y = 0
        for k in range(m):
            if (x >> k) & 1:
                y |= 1 << p[k]
        return y
    parent = list(range(1 << m))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for x in range(1 << m):
        for p in gens:
            y = act(p, x)
            ra, rb = find(x), find(y)
            if ra != rb:
                parent[ra] = rb
    reps = {}
    for x in range(1 << m):
        r = find(x)
        if r not in reps:
            reps[r] = bin(x).count("1")
    byw = [0] * (m + 1)
    for w in reps.values():
        byw[w] += 1
    return len(reps), byw


# ---------------- structured vectors -------------------------------------------
def vec_of(edges, idx):
    x = 0
    for e in edges:
        x |= 1 << idx[e]
    return x


def walk(n, dirs):
    v = tuple([0] * n)
    es = []
    for d in dirs:
        w = list(v); w[d] ^= 1; w = tuple(w)
        es.append(frozenset((v, w)))
        v = w
    assert v == tuple([0] * n), "walk not closed"
    assert len(set(es)) == len(es), "walk repeats an edge"
    return es


def direction(e):
    a, b = tuple(e)
    return [i for i in range(len(a)) if a[i] != b[i]][0]


def low(e):
    a, b = tuple(e)
    return a if sum(a) < sum(b) else b


def structured(n, V, E):
    z = tuple([0] * n)
    out = []
    out.append(("star at 0", [e for e in E if z in e]))
    out.append(("E_1", [e for e in E if direction(e) == 0]))
    out.append(("E_1+E_2", [e for e in E if direction(e) in (0, 1)]))
    out.append(("all edges J", list(E)))
    out.append(("one edge", [frozenset((z, tuple([1] + [0] * (n - 1))))]))
    for k in range(2, n):
        out.append((f"edges of {k}-subcube", [e for e in E if all(all(v[i] == 0 for i in range(k, n)) for v in e)]))
    for k in range(1, n):
        ins = lambda v: all(v[i] == 0 for i in range(k, n))
        out.append((f"cut of {k}-subcube", [e for e in E if sum(1 for v in e if ins(v)) == 1]))
    for j in range(n):
        out.append((f"layer edges {j}-{j+1}", [e for e in E if sum(low(e)) == j]))
    out.append(("4-cycle", walk(n, [0, 1, 0, 1])))
    if n >= 3:
        out.append(("6-cycle two faces 121323", walk(n, [0, 1, 0, 2, 1, 2])))
        out.append(("6-cycle antipodal 123123", walk(n, [0, 1, 2, 0, 1, 2])))
        out.append(("8-cycle Gray 3-cube 12131213", walk(n, [0, 1, 0, 2, 0, 1, 0, 2])))
    if n >= 4:
        out.append(("8-cycle 12341234", walk(n, [0, 1, 2, 3, 0, 1, 2, 3])))
    if n >= 5:
        out.append(("10-cycle 1234512345", walk(n, [0, 1, 2, 3, 4, 0, 1, 2, 3, 4])))
    # reflected Gray code: flip direction = index of lowest set bit of k (0-indexed), last flip closes
    dirs = []
    for k in range(1, 1 << n):
        dirs.append((k & -k).bit_length() - 1)
    dirs.append(n - 1)
    out.append(("Hamiltonian reflected Gray", walk(n, dirs)))
    # matching: lower endpoint u of even weight, direction i = |u| mod n (0-indexed)
    out.append(("matching |u| even, i=|u| mod n", [e for e in E if sum(low(e)) % 2 == 0 and direction(e) == sum(low(e)) % n]))
    return out


def sp_components(H, n):
    """Components of the transposition graph of the permutation group H (tuples)."""
    parent = list(range(n))

    def f(a):
        while parent[a] != a:
            a = parent[a]
        return a
    for a in range(n):
        for b in range(a + 1, n):
            g = list(range(n)); g[a], g[b] = b, a
            if tuple(g) in H:
                parent[f(a)] = f(b)
    comp = {}
    for a in range(n):
        comp.setdefault(f(a), []).append(a)
    return sorted(sorted(c) for c in comp.values())


def contains_alt(H, P, n):
    # Alt(P) generated by 3-cycles (a b c) with a fixed a = P[0]
    a = P[0]
    for b in P[1:]:
        for c in P[1:]:
            if b != c:
                g = list(range(n)); g[a], g[b], g[c] = b, c, a
                if tuple(g) not in H:
                    return False
    return True


def sp_alt(H, n):
    sp = sp_components(H, n)
    if n >= 5 and len(sp) > 1 and contains_alt(H, list(range(n)), n) and n == 5:
        return [list(range(n))]
    # (for n <= 5 a part of size >= 5 is all of [5]; other parts are as in SP)
    return sp


def fmt(p):
    return "{" + ",".join("{" + "".join(str(a + 1) for a in P) + "}" for P in p) + "}"


def main():
    print("Audit H-03: independent orbit computations")
    for n in range(2, 7):
        V, E, idx = cube(n)
        m = len(E)
        bw = n <= 5
        oa, wa, ga = burnside(n, E, idx, True, bw)
        os_, _, gs = burnside(n, E, idx, False, False)
        print(f"\nn={n}: |V|={len(V)} |E|={m} |Aut|={ga} (2^n n! = {2 ** n * factorial(n)}) |Sym_n|={gs}")
        print(f"  orbits under Aut(Q_n): {oa}")
        print(f"  orbits under Sym_n:   {os_}")
        if bw:
            print(f"  Aut-orbits by weight: {wa}")
            print(f"  symmetric under w -> |E|-w: {wa == wa[::-1]}; sum = {sum(wa)}")
        if n <= 3:
            no, byw = unionfind_orbits(n, E, idx)
            print(f"  union-find over all vectors: {no} orbits; by weight {byw}; agrees with Burnside: {no == oa and byw == wa}")
        if n in (3, 4, 5):
            G = [(s, t, edge_perm(n, E, idx, s, t)) for s, t in elements(n, True)]
            gens = [g[2] for g in G if (g[0] == tuple(range(n)) and sum(g[1]) == 1) or
                    (sum(g[1]) == 0 and sum(1 for i in range(n) if g[0][i] != i) == 2)]

            def act(p, x):
                y = 0
                k = 0
                while x:
                    if x & 1:
                        y |= 1 << p[k]
                    x >>= 1
                    k += 1
                return y
            print("  structured vectors: name | weight | |orbit| (as a set) | |Stab| | |Stab cap Sym_n| SP SP_A | |image in Sym_n| SP SP_A")
            for name, es in structured(n, V, E):
                x = vec_of(es, idx)
                orb = {x}
                fr = [x]
                while fr:
                    y = fr.pop()
                    for p in gens:
                        z = act(p, y)
                        if z not in orb:
                            orb.add(z); fr.append(z)
                stab = [g for g in G if act(g[2], x) == x]
                assert len(orb) * len(stab) == len(G)
                H1 = {g[0] for g in stab if sum(g[1]) == 0}
                H2 = {g[0] for g in stab}
                print(f"   {name} | {bin(x).count('1')} | {len(orb)} | {len(stab)} | {len(H1)} {fmt(sp_components(H1, n))} {fmt(sp_alt(H1, n))}"
                      f" | {len(H2)} {fmt(sp_components(H2, n))} {fmt(sp_alt(H2, n))}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
