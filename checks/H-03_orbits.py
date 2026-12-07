"""H-03, part 1: the edge space of Q_n under Aut(Q_n) = F_2^n x| Sym_n, n = 2..5.

Run: python3 -I checks/H-03_orbits.py > checks/H-03_orbits.log

Computes
  A. sizes: |V|, |E|, |Aut(Q_n)|, dim cycle space, dim cut space (E3 check).
  B. number of orbits of vectors of F_2^E under Aut(Q_n) and under Sym_n
     (Burnside: average of 2^{#cycles}), and the orbit counts by Hamming weight
     (cycle index evaluated at 1 + x^k). For n <= 3 also by direct enumeration.
  C. structured vectors: orbit size, stabilizer order, the Sym_n part of the
     stabilizer (two readings: Stab cap Sym_n, and the image of Stab in Sym_n),
     and its supporting partition SP and alternating supporting partition SP_A.

Conventions. Vertices are integers 0..2^n-1 (bit i = coordinate i). An edge is
(u, i) with bit i of u equal to 0; it joins u and u ^ (1 << i). A group element is
(pi, t): v -> pi(v) xor t, where pi moves bit i to bit pi[i]. Sym_n is the set of
elements with t = 0 (it fixes the vertex 0^n).
Plain Python, no external packages.
"""
from itertools import permutations, combinations
from math import factorial


def setup(n):
    edges = [(u, i) for u in range(1 << n) for i in range(n) if not (u >> i) & 1]
    eidx = {e: k for k, e in enumerate(edges)}
    return edges, eidx


def vmap(pi, t, v, n):
    w = 0
    for i in range(n):
        if (v >> i) & 1:
            w |= 1 << pi[i]
    return w ^ t


def group(n):
    """All elements of Aut(Q_n) as (pi, t, edge permutation list)."""
    edges, eidx = setup(n)
    G = []
    for pi in permutations(range(n)):
        for t in range(1 << n):
            perm = []
            for (u, i) in edges:
                a = vmap(pi, t, u, n)
                j = pi[i]
                lo = a if not (a >> j) & 1 else a ^ (1 << j)
                perm.append(eidx[(lo, j)])
            G.append((pi, t, perm))
    return edges, eidx, G


def act(perm, x):
    y = 0
    k = 0
    while x:
        if x & 1:
            y |= 1 << perm[k]
        x >>= 1
        k += 1
    return y


def cycles(perm):
    seen = [False] * len(perm)
    out = []
    for s in range(len(perm)):
        if not seen[s]:
            L = 0
            j = s
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                L += 1
            out.append(L)
    return out


def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i + j] += x * y
    return c


def weight_orbit_counts(G, m):
    tot = [0] * (m + 1)
    for (_, _, perm) in G:
        p = [1]
        for L in cycles(perm):
            q = [0] * (L + 1)
            q[0] = 1
            q[L] = 1
            p = polymul(p, q)
        for k in range(m + 1):
            tot[k] += p[k]
    assert all(v % len(G) == 0 for v in tot)
    return [v // len(G) for v in tot]


# ---------- supporting partitions -------------------------------------------

def set_partitions(s):
    s = list(s)
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for k in range(len(p)):
            yield p[:k] + [[first] + p[k]] + p[k + 1:]


def compose_gens_ok(H, part, alternating):
    """Is prod Sym(P) (or Alt(P) for |P|>=5 if alternating) contained in H?
    H is a set of tuples (images of 0..n-1). Generators: transpositions inside
    parts (3-cycles (a b c) inside parts of size >= 5 when alternating)."""
    n = len(next(iter(H)))
    for P in part:
        if alternating and len(P) >= 5:
            for a, b, c in combinations(P, 3):
                g = list(range(n))
                g[a], g[b], g[c] = b, c, a
                if tuple(g) not in H:
                    return False
        else:
            for a, b in combinations(P, 2):
                g = list(range(n))
                g[a], g[b] = b, a
                if tuple(g) not in H:
                    return False
    return True


def finer_or_equal(p, q):
    """p refines q."""
    return all(any(set(P) <= set(Q) for Q in q) for P in p)


def coarsest_sp(H, n, alternating):
    good = [p for p in set_partitions(range(n)) if compose_gens_ok(H, p, alternating)]
    top = [p for p in good if all(finer_or_equal(q, p) for q in good)]
    assert len(top) == 1, "no unique coarsest supporting partition"
    return sorted(sorted(P) for P in top[0])


def fmt_part(p):
    return "{" + ",".join("{" + "".join(str(a + 1) for a in P) + "}" for P in p) + "}"


# ---------- structured vectors ----------------------------------------------

def vec(edges_set, eidx):
    x = 0
    for e in edges_set:
        x |= 1 << eidx[e]
    return x


def edge_of(a, b):
    d = a ^ b
    assert d and d & (d - 1) == 0
    i = d.bit_length() - 1
    lo = a if not (a >> i) & 1 else b
    return (lo, i)


def cycle_vec(walk, eidx):
    """walk: list of vertices v0..v_{L-1}, closed."""
    es = [edge_of(walk[k], walk[(k + 1) % len(walk)]) for k in range(len(walk))]
    assert len(set(es)) == len(es)
    return vec(es, eidx)


def walk_from_dirs(dirs):
    v = 0
    w = [0]
    for d in dirs:
        v ^= 1 << d
        w.append(v)
    assert w[-1] == 0
    return w[:-1]


def structured(n, edges, eidx):
    S = []
    alle = set(edges)
    S.append(("star at 0^n", vec([e for e in edges if e[0] == 0], eidx)))
    S.append(("direction class E_1", vec([e for e in edges if e[1] == 0], eidx)))
    S.append(("E_1 + E_2", vec([e for e in edges if e[1] in (0, 1)], eidx)) if n >= 2 else None)
    S.append(("all edges", vec(edges, eidx)))
    for k in range(1, n + 1):
        # subcube spanned by the first k directions, through 0
        mask = (1 << k) - 1
        sub = [e for e in edges if (e[0] & ~mask) == 0 and e[1] < k]
        S.append((f"edges of a {k}-subcube", vec(sub, eidx)))
    for k in range(1, n):
        mask = (1 << k) - 1
        inside = lambda v: (v & ~mask) == 0
        cut = [e for e in edges if inside(e[0]) != inside(e[0] ^ (1 << e[1]))]
        S.append((f"cut of a {k}-subcube (edge boundary)", vec(cut, eidx)))
    pc = lambda v: bin(v).count("1")
    for k in range(n):
        S.append((f"layer edges {k}-{k + 1}", vec([e for e in edges if pc(e[0]) == k], eidx)))
    # cycles
    if n >= 2:
        S.append(("4-cycle (face)", cycle_vec(walk_from_dirs([0, 1, 0, 1]), eidx)))
    if n >= 3:
        S.append(("6-cycle, two adjacent faces (dirs 1,2,1,3,2,3)",
                  cycle_vec(walk_from_dirs([0, 1, 0, 2, 1, 2]), eidx)))
        S.append(("6-cycle, antipodal hexagon (dirs 1,2,3,1,2,3)",
                  cycle_vec(walk_from_dirs([0, 1, 2, 0, 1, 2]), eidx)))
    if n >= 3:
        S.append(("8-cycle Gray code of a 3-subcube (1,2,1,3,1,2,1,3)",
                  cycle_vec(walk_from_dirs([0, 1, 0, 2, 0, 1, 0, 2]), eidx)))
    if n >= 4:
        S.append(("8-cycle (1,2,3,4,1,2,3,4)", cycle_vec(walk_from_dirs([0, 1, 2, 3, 0, 1, 2, 3]), eidx)))
        S.append(("8-cycle (1,2,3,1,4,3,2,4)", cycle_vec(walk_from_dirs([0, 1, 2, 0, 3, 2, 1, 3]), eidx)))
    if n >= 5:
        S.append(("10-cycle (1,2,3,4,5,1,2,3,4,5)",
                  cycle_vec(walk_from_dirs([0, 1, 2, 3, 4, 0, 1, 2, 3, 4]), eidx)))
    # reflected Gray code Hamiltonian cycle of Q_n
    if n >= 2:
        g = [k ^ (k >> 1) for k in range(1 << n)]
        S.append(("Hamiltonian cycle (reflected Gray code)", cycle_vec(g, eidx)))
    # middle-layer cut (Sym_n invariant)
    m = n // 2
    S.append((f"cut of the ball of radius {m} around 0^n",
              vec([e for e in edges if pc(e[0]) == m], eidx)))
    # perfect matching of edges from even-weight vertices in direction by parity of weight
    S.append(("matching: edge (u,i) with |u| even and i = |u| mod n",
              vec([e for e in edges if pc(e[0]) % 2 == 0 and e[1] == pc(e[0]) % n], eidx)))
    return [s for s in S if s is not None]


def main():
    print("H-03 part 1: orbits of vectors of the edge space of Q_n")
    for n in range(2, 6):
        edges, eidx, G = group(n)
        m = len(edges)
        V = 1 << n
        print(f"\n===== n = {n} =====")
        print(f"A. |V| = {V}, |E| = {m} (= n 2^(n-1) = {n * 2 ** (n - 1)}), |Aut(Q_n)| = {len(G)}"
              f" (= 2^n n! = {2 ** n * factorial(n)}), dim cycle space = |E|-|V|+1 = {m - V + 1},"
              f" dim cut space = |V|-1 = {V - 1}, N = 2^n(n+2^(n-1)) = {2 ** n * (n + 2 ** (n - 1))}")
        from math import log2
        print(f"   log2|Aut| / log2 N = {log2(len(G)) / log2(2 ** n * (n + 2 ** (n - 1))):.3f}")
        # faithfulness on edges
        perms = set(tuple(p) for (_, _, p) in G)
        print(f"   distinct edge permutations: {len(perms)} (faithful: {len(perms) == len(G)})")
        Sn = [g for g in G if g[1] == 0]
        # B. Burnside
        tot_G = sum(2 ** len(cycles(p)) for (_, _, p) in G)
        tot_S = sum(2 ** len(cycles(p)) for (_, _, p) in Sn)
        assert tot_G % len(G) == 0 and tot_S % len(Sn) == 0
        print(f"B. orbits on F_2^E: under Aut(Q_n): {tot_G // len(G)}; under Sym_n: {tot_S // len(Sn)};"
              f" 2^|E|/|Aut| = {2 ** m / len(G):.4g}")
        wc = weight_orbit_counts(G, m)
        print(f"   Aut(Q_n)-orbits by weight 0..{m}: {wc}")
        if n <= 3:
            # direct enumeration
            seen = set()
            norb = 0
            byw = [0] * (m + 1)
            for x in range(1 << m):
                if x in seen:
                    continue
                orb = set(act(p, x) for (_, _, p) in G)
                seen |= orb
                norb += 1
                byw[bin(x).count("1")] += 1
            print(f"   direct enumeration: {norb} orbits; by weight {byw}; agrees: {norb == tot_G // len(G) and byw == wc}")
        # C. structured vectors
        print("C. structured vectors: weight | orbit under Aut | |Stab_Aut| | |Stab cap Sym_n| |"
              " SP, SP_A of Stab cap Sym_n | |image of Stab in Sym_n| | SP, SP_A of the image | Sym_n-orbit")
        for name, x in structured(n, edges, eidx):
            stab = [g for g in G if act(g[2], x) == x]
            orb = len(G) // len(stab)
            H1 = set(g[0] for g in stab if g[1] == 0)
            H2 = set(g[0] for g in stab)
            sp1 = fmt_part(coarsest_sp(H1, n, False))
            spa1 = fmt_part(coarsest_sp(H1, n, True))
            sp2 = fmt_part(coarsest_sp(H2, n, False))
            spa2 = fmt_part(coarsest_sp(H2, n, True))
            sorb = factorial(n) // len(H1)
            print(f"   {name}: w={bin(x).count('1')} | orbit {orb} | stab {len(stab)} | {len(H1)} |"
                  f" SP {sp1}, SP_A {spa1} | {len(H2)} | SP {sp2}, SP_A {spa2} | {sorb}")


if __name__ == "__main__":
    main()
