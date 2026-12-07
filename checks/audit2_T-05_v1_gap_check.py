"""T-05, second audit (7 Dec 2026). Independent check of the gap claimed by the scout
(run 2) in the proof of Proposition 4.10 of Bodirsky, Pakusa, Rydval, arXiv
2002.09451v1, pp. 30-31.

Written without reuse of checks/T-05_v1_transposition_check.py. Differences from that
script: general 3-multipedes (a random parity class per hyperedge, not only the
standard form); M2 is not assumed but derived from Def. 4.3 + Def. 4.8 by enumerating
every admissible set of positive triples; isomorphisms M1 -> M2 are counted by brute
force over all maps that respect <, E (segments fixed, feet swapped or not); A'x = b'
is solved by Gaussian elimination for every order-preserving f, not by plugging in one
vector; the repaired version of v8 (constants on the two feet of one segment) is
checked too.

v1 Def. 4.3 (p. 29): signature {<, E, H}; < a linear order on segments; E the graph of
seg: Ft -> Sg, two feet per segment; H totally symmetric; over each hyperedge exactly
four of the eight foot triples are positive, and any two positive triples over it
differ in an even number of places.
v1 Def. 4.8 (p. 30): M1, M2 are 3-multipedes with the same domain and relations except
that a positive triple t of M1 is positive in M2 iff s is not a segment of t.
v1 proof of Prop. 4.10 (p. 31): "every isomorphism M1 -> M2 yields a non-trivial
automorphism of M1 ... Hence M1 and M2 are non-isomorphic. But then A'x = b' cannot
have a solution due to Observation 4.11."
"""
import itertools
import random
import sys


def is_odd(n, hyper):
    # odd iff the incidence matrix (rows = hyperedges, cols = segments) has rank n
    rows = [sum(1 << t for t in h) for h in hyper]
    return gf2_rank(rows) == n


def gf2_rank(rows):
    rows = list(rows)
    r = 0
    for bit in range(64):
        piv = None
        for i in range(r, len(rows)):
            if rows[i] >> bit & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> bit & 1:
                rows[i] ^= rows[r]
        r += 1
    return r


def gf2_solve(n, eqs):
    """eqs: list of (mask over n variables, rhs). Returns (solvable, number of
    solutions as a power of two exponent or None)."""
    aug = [(m, b) for m, b in eqs]
    rank = 0
    pivots = []
    for col in range(n):
        piv = None
        for i in range(rank, len(aug)):
            if aug[i][0] >> col & 1:
                piv = i
                break
        if piv is None:
            continue
        aug[rank], aug[piv] = aug[piv], aug[rank]
        for i in range(len(aug)):
            if i != rank and aug[i][0] >> col & 1:
                aug[i] = (aug[i][0] ^ aug[rank][0], aug[i][1] ^ aug[rank][1])
        pivots.append(col)
        rank += 1
    for m, b in aug[rank:]:
        if m == 0 and b == 1:
            return False, None
    return True, n - rank


def classes(h):
    """The two admissible positive sets over hyperedge h (a sorted triple of
    segments), as sets of frozensets of feet; feet are (segment, label)."""
    out = []
    for c in (0, 1):
        out.append(frozenset(frozenset(zip(h, bits))
                             for bits in itertools.product((0, 1), repeat=3)
                             if sum(bits) % 2 == c))
    return out


def admissible_positive_sets(h):
    """All 4-element sets of foot triples over h with pairwise even differences
    (Def. 4.3), found by brute force over all 4-subsets of the 8 triples."""
    alltr = [tuple(zip(h, bits)) for bits in itertools.product((0, 1), repeat=3)]
    res = []
    for S in itertools.combinations(alltr, 4):
        ok = all(sum(1 for a, b in zip(s1, s2) if a != b) % 2 == 0
                 for s1, s2 in itertools.combinations(S, 2))
        if ok:
            res.append(frozenset(frozenset(s) for s in S))
    return res


def make_M1(hyper, rng):
    return {h: classes(h)[rng.randrange(2)] for h in hyper}


def derive_M2(hyper, M1, g):
    """Def. 4.8 + Def. 4.3: for hyperedges with g, the positive set of M2 must be
    admissible and disjoint from M1's; for the others it equals M1's. Returns the
    M2 if the choice is forced, else raises."""
    M2 = {}
    for h in hyper:
        if g in h:
            cands = [P for P in admissible_positive_sets(h) if not (P & M1[h])]
            if len(cands) != 1:
                raise RuntimeError("M2 not determined")
            M2[h] = cands[0]
        else:
            M2[h] = M1[h]
    return M2


def apply_swap(Y, tr):
    return frozenset((t, 1 - a) if t in Y else (t, a) for t, a in tr)


def isomorphisms(n, hyper, Ma, Mb, const_a=None, const_b=None):
    """All maps respecting <, E (segments fixed since < is the same linear order)
    that send Ma's positive triples onto Mb's, and const_a to const_b if given."""
    found = []
    for bits in itertools.product((0, 1), repeat=n):
        Y = {t for t in range(n) if bits[t]}
        if const_a is not None:
            img = (const_a[0], 1 - const_a[1]) if const_a[0] in Y else const_a
            if img != const_b:
                continue
        if all(frozenset(apply_swap(Y, tr) for tr in Ma[h]) == Mb[h] for h in hyper):
            found.append(frozenset(Y))
    return found


def one_case(n, hyper, rng, g, log):
    M1 = make_M1(hyper, rng)
    M2 = derive_M2(hyper, M1, g)
    isos = isomorphisms(n, hyper, M1, M2)
    autos = isomorphisms(n, hyper, M1, M1)
    # every order-preserving bijection f: segments fixed, feet swapped on a set F
    solv_all = True
    for fbits in itertools.product((0, 1), repeat=n):
        F = {t for t in range(n) if fbits[t]}
        bprime = []
        for h in hyper:
            img = frozenset(apply_swap(F, tr) for tr in M1[h])
            bprime.append(0 if img == M2[h] else 1)
        eqs = [(sum(1 << t for t in h), b) for h, b in zip(hyper, bprime)]
        ok, free = gf2_solve(n, eqs)
        if not (ok and free == 0):
            solv_all = False
    # v8 repair: constants on the two feet of segment g in M1
    rep = isomorphisms(n, hyper, M1, M1, const_a=(g, 0), const_b=(g, 1))
    # constants on one foot in M1 and M2
    m12c = isomorphisms(n, hyper, M1, M2, const_a=(g, 0), const_b=(g, 0))
    return {
        "isos M1->M2": len(isos),
        "iso is sigma_g": isos == [frozenset({g})],
        "autos of M1": len(autos),
        "A'x=b' uniquely solvable for every order-preserving f": solv_all,
        "isos (M1,(g,0)) -> (M1,(g,1))": len(rep),
        "isos (M1,(g,0)) -> (M2,(g,0))": len(m12c),
    }


def main():
    out = []
    p = lambda *a: out.append(" ".join(str(x) for x in a))
    # admissible sets: exactly the two parity classes
    h0 = (0, 1, 2)
    adm = admissible_positive_sets(h0)
    p("Def. 4.3: admissible positive sets over one hyperedge:", len(adm),
      "; equal to the two parity classes:", set(adm) == set(classes(h0)))
    # v1 Example 4.7: segments Z_9, hyperedges {s, s+2, s+5}
    hyper = sorted({tuple(sorted({s, (s + 2) % 9, (s + 5) % 9})) for s in range(9)})
    p("Example 4.7: hyperedges", len(hyper), "odd:", is_odd(9, hyper))
    rng = random.Random(20261207)
    for g in range(9):
        p("Example 4.7, random parity classes, g =", g, one_case(9, hyper, rng, g, p))
    # random odd hypergraphs
    bad = 0
    tested = 0
    while tested < 60:
        n = rng.randint(5, 11)
        m = min(rng.randint(n, 2 * n + 2), n * (n - 1) * (n - 2) // 6)
        hy = set()
        while len(hy) < m:
            hy.add(tuple(sorted(rng.sample(range(n), 3))))
        hy = sorted(hy)
        if not is_odd(n, hy):
            continue
        tested += 1
        g = rng.randrange(n)
        r = one_case(n, hy, rng, g, p)
        expect = (r["isos M1->M2"] == 1 and r["iso is sigma_g"] and r["autos of M1"] == 1
                  and r["A'x=b' uniquely solvable for every order-preserving f"]
                  and r["isos (M1,(g,0)) -> (M1,(g,1))"] == 0
                  and r["isos (M1,(g,0)) -> (M2,(g,0))"] == 0)
        if not expect:
            bad += 1
            p("EXCEPTION", n, hy, g, r)
    p("random odd hypergraphs (general multipedes):", tested, "; exceptions:", bad)
    # the other reading: M2 keeps no positive triple over hyperedges with g
    M1 = make_M1(hyper, rng)
    M2x = {h: (frozenset() if 0 in h else M1[h]) for h in hyper}
    ok43 = all(len(M2x[h]) == 4 for h in hyper)
    p("Literal-deletion reading (no positive triples left over hyperedges with g=0):",
      "M2 satisfies Def. 4.3:", ok43, "; isos M1->M2:",
      len(isomorphisms(9, hyper, M1, M2x)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
