"""Third audit of T-05: independent check of the two one-line derivations of (a4).

(a4) (STATE.md E1): for connected G=(V,E) and every proper U < V, the composite
Z_2^E -> Z_2^V -> Z_2^U (boundary map, then restriction) is surjective.

Checked by brute force over all labelled simple graphs:
 A. For connected G (n <= 6): im(boundary) = even-sum vectors (the content of
    Lemma 2.12 of Itsykson-Riazanov-Smirnov 2022 for one component), and (a4) holds.
 B. Vertex-level minimal unsatisfiability (n <= 6): for every odd-sum charge c and
    every v, the system without P_v is solvable. Equivalence with (a4) checked.
 C. Clause-level minimal unsatisfiability (Lemma 2.18 there), n <= 5: for every
    odd-sum c, every v and every wrong-parity pattern alpha on E(v), some x has
    x|E(v)=alpha and (dx)(u)=c(u) for u != v. Recorded per class:
    standard 2-connected (n>=3, no cut vertex), connected not 2-connected,
    and the paper's literal definition (p. 6:5: more than k vertices and G\\S
    connected for every S of size at most k, here k=2).
All linear algebra is Gaussian elimination over GF(2) on bitmasks; no use is made
of the parity criterion itself.
"""
import itertools


def solvable(rows, rhs):
    """rows: list of int bitmasks (equations), rhs: list of bits. GF(2)."""
    piv = {}  # pivot bit -> (row, rhs)
    for r, b in zip(rows, rhs):
        while r:
            p = r.bit_length() - 1
            if p in piv:
                pr, pb = piv[p]
                r ^= pr
                b ^= pb
            else:
                piv[p] = (r, b)
                break
        else:
            if b:
                return False
    return True


def connected(n, edges, removed=()):
    verts = [v for v in range(n) if v not in removed]
    if not verts:
        return True
    adj = {v: set() for v in verts}
    for (a, b) in edges:
        if a in adj and b in adj:
            adj[a].add(b)
            adj[b].add(a)
    seen = {verts[0]}
    stack = [verts[0]]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == len(verts)


def graphs(n):
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        yield [pairs[i] for i in range(len(pairs)) if mask >> i & 1]


def incidence(n, edges):
    inc = [0] * n
    for i, (a, b) in enumerate(edges):
        inc[a] |= 1 << i
        inc[b] |= 1 << i
    return inc


def two_conn_standard(n, edges):
    return n >= 3 and connected(n, edges) and all(
        connected(n, edges, (v,)) for v in range(n))


def two_conn_literal(n, edges):
    # p. 6:5: "more than k vertices, and for each vertex subset S of size at most k,
    # the graph G \ S is connected", k = 2.
    if n <= 2 or not connected(n, edges):
        return False
    for s in itertools.chain(itertools.combinations(range(n), 1),
                             itertools.combinations(range(n), 2)):
        if not connected(n, edges, s):
            return False
    return True


def image_vectors(n, edges):
    inc = incidence(n, edges)
    m = len(edges)
    img = set()
    # boundary of each basis vector e: bits of its endpoints
    cols = []
    for i in range(m):
        col = 0
        for v in range(n):
            if inc[v] >> i & 1:
                col |= 1 << v
        cols.append(col)
    span = {0}
    for c in cols:
        span |= {s ^ c for s in span}
    return span


def main():
    print(__doc__.strip().splitlines()[0])
    # A and B
    for n in range(1, 7):
        cnt = 0
        for edges in graphs(n):
            if not connected(n, edges):
                continue
            cnt += 1
            img = image_vectors(n, edges)
            even = {c for c in range(1 << n) if bin(c).count("1") % 2 == 0}
            assert img == even, (n, edges)
            full = (1 << n) - 1
            for U in range(full):  # proper subsets
                proj = {c & U for c in img}
                assert len(proj) == 1 << bin(U).count("1"), (n, edges, U)
            # B: vertex level, by linear algebra
            inc = incidence(n, edges)
            for c in range(1 << n):
                if bin(c).count("1") % 2 == 0:
                    continue
                for v in range(n):
                    rows = [inc[u] for u in range(n) if u != v]
                    rhs = [c >> u & 1 for u in range(n) if u != v]
                    assert solvable(rows, rhs), (n, edges, c, v)
        print(f"n={n}: {cnt} connected labelled graphs; im d = even-sum vectors; "
              f"(a4) holds for every proper U; vertex-level holds for every odd c, v")
    # C
    for n in range(3, 6):
        stats = {}
        for edges in graphs(n):
            if not connected(n, edges):
                continue
            inc = incidence(n, edges)
            m = len(edges)
            holds = True
            for c in range(1 << n):
                if bin(c).count("1") % 2 == 0:
                    continue
                for v in range(n):
                    ev = [i for i in range(m) if inc[v] >> i & 1]
                    for bits in itertools.product((0, 1), repeat=len(ev)):
                        if sum(bits) % 2 == (c >> v & 1):
                            continue  # alpha must violate P_v (a clause of P_v)
                        rows = [inc[u] for u in range(n) if u != v]
                        rhs = [c >> u & 1 for u in range(n) if u != v]
                        for i, bit in zip(ev, bits):
                            rows.append(1 << i)
                            rhs.append(bit)
                        if not solvable(rows, rhs):
                            holds = False
                            break
                    if not holds:
                        break
                if not holds:
                    break
            key = ("2conn" if two_conn_standard(n, edges) else "conn-not-2conn",
                   "literal-2conn" if two_conn_literal(n, edges) else "not-literal")
            stats.setdefault(key, [0, 0])
            stats[key][0 if holds else 1] += 1
        for key in sorted(stats):
            print(f"n={n} {key}: clause-level holds in {stats[key][0]}, fails in "
                  f"{stats[key][1]}")
    # an explicit example: the 4-cycle is 2-connected but not in the literal sense
    c4 = [(0, 1), (1, 2), (2, 3), (0, 3)]
    print("C4: standard 2-connected:", two_conn_standard(4, c4),
          "; literal (p. 6:5) 2-connected:", two_conn_literal(4, c4))
    print("done")


if __name__ == "__main__":
    main()
