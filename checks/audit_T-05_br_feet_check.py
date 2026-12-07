"""Audit of T-05 (auditor run, 7 Dec 2026).

Compares the systems A_1, A_2 of Bodirsky and Rydval, arXiv 2002.09451v8,
proof of Proposition 4.21 (pp. 31-32), with the feet-system Sigma(M) of
Proposition U (STATE.md, E2, steps 1-3), on the hypergraph of their
Example 4.20 (segments Z_9) and on random 3-uniform hypergraphs.

Construction as read in the source:
  A'   : one variable per segment, x_a + x_b + x_c = 0 per hyperedge (Def. before Lemma 4.19).
  A_1' : A' plus x_s = 1 for one segment s;  A_2' : its homogeneous companion (x_s = 0).
  G(A) : for each equation x_1+..+x_j = b of A and all a_1..a_j in {0,1},
         x_{1,a_1}+..+x_{j,a_j} = b + a_1+..+a_j   (Atserias-Dawar, p. 31).
Feet-system (STATE.md): feet (t,0),(t,1); a foot triple over a hyperedge is
positive iff its bits sum to 0; z_f + z_f' = 1 per segment; z_a+z_b+z_c = 1 per
positive triple; pin z_f = 1.

Claims tested:
 (1) homogeneous companion of A' has only the trivial solution (Example 4.20);
 (2) G(A_2') has exactly one solution, x_{t,a} = a; G(A_1') has none;
 (3) the variables of G(A_i') are pairs (segment, bit) = feet of the standard
     multipede, and R_{3,0} of G(A_i') is exactly its set of positive triples
     (ordered);
 (4) under z = x + 1 the solution set of G(A_2') equals that of
     Sigma(M) + [z_(s,0) = 1], and G(A_1') corresponds to Sigma(M) + [z_(s,1) = 1].
 (5) on every solvable instance the solution is unique (trivial kernel).
"""
import itertools
import random


def solve_gf2(rows, nvars):
    """rows: list of (set_of_vars, rhs). Return (solvable, particular, kernel_dim)."""
    piv = {}  # pivot var -> (mask, rhs)
    for vs, b in rows:
        m = 0
        for v in vs:
            m ^= 1 << v
        r = b
        for p, (pm, pr) in piv.items():
            if m >> p & 1:
                m ^= pm
                r ^= pr
        if m == 0:
            if r:
                return False, None, None
            continue
        p = m.bit_length() - 1
        # reduce existing pivots
        for q in list(piv):
            qm, qr = piv[q]
            if qm >> p & 1:
                piv[q] = (qm ^ m, qr ^ r)
        piv[p] = (m, r)
    # particular solution with free vars 0
    x = [0] * nvars
    for p, (m, r) in piv.items():
        x[p] = r  # reduced form: other bits in m are free vars, set to 0
    return True, x, nvars - len(piv)


def check(segments, hyperedges, s, label):
    n = len(segments)
    idx = {t: i for i, t in enumerate(segments)}
    # A': ordered tuples, as in Def. 4.14 (closed under permutation)
    Aprime = []
    for h in hyperedges:
        for perm in itertools.permutations(h):
            Aprime.append((tuple(idx[t] for t in perm), 0))
    # (1) homogeneous companion
    ok, x, kd = solve_gf2([(set(v), 0) for v, _ in Aprime], n)
    triv = (kd == 0)
    # G(A_i')
    fv = lambda i, a: 2 * i + a  # variable x_{i,a}
    def G(system):
        rows, rel = [], {}
        for vs, b in system:
            for bits in itertools.product((0, 1), repeat=len(vs)):
                vars_ = tuple(fv(v, a) for v, a in zip(vs, bits))
                rhs = (b + sum(bits)) % 2
                # multiset of vars as GF(2) row
                row = set()
                for w in vars_:
                    row ^= {w}
                rows.append((row, rhs))
                rel.setdefault((len(vs), rhs), set()).add(vars_)
        return rows, rel
    A1p = Aprime + [((idx[s],), 1)]
    A2p = Aprime + [((idx[s],), 0)]
    G1, rel1 = G(A1p)
    G2, rel2 = G(A2p)
    ok1, x1, k1 = solve_gf2(G1, 2 * n)
    ok2, x2, k2 = solve_gf2(G2, 2 * n)
    sol_is_a = ok2 and all(x2[fv(i, a)] == a for i in range(n) for a in (0, 1))
    # (3) positive triples of the standard multipede, as ordered tuples
    pos = set()
    for h in hyperedges:
        for perm in itertools.permutations(h):
            for bits in itertools.product((0, 1), repeat=3):
                if sum(bits) % 2 == 0:
                    pos.add(tuple(fv(idx[t], a) for t, a in zip(perm, bits)))
    r30_is_pos = (rel2[(3, 0)] == pos) and (rel1[(3, 0)] == pos)
    same_ternary = all(rel1[(3, b)] == rel2[(3, b)] for b in (0, 1))
    # (4) feet-system
    def Sigma(pin):
        rows = [({fv(i, 0), fv(i, 1)}, 1) for i in range(n)]
        for tr in pos:
            rows.append((set(tr), 1))
        rows.append(({pin}, 1))
        return rows
    S0 = Sigma(fv(idx[s], 0))
    S1 = Sigma(fv(idx[s], 1))
    okS0, z0, kS0 = solve_gf2(S0, 2 * n)
    okS1, z1, kS1 = solve_gf2(S1, 2 * n)
    corr2 = okS0 and ok2 and kS0 == 0 and k2 == 0 and all(
        z0[v] == (x2[v] + 1) % 2 for v in range(2 * n))
    # G(A_1') unsolvable  <->  Sigma + [z_(s,1)=1] unsolvable (when kernel trivial)
    corr1 = (ok1 == okS1)
    print(f"[{label}] segments={n} hyperedges={len(hyperedges)} "
          f"(1) hom. kernel trivial: {triv} | (2) G(A2') solvable: {ok2}, kernel dim {k2}, "
          f"solution x_(t,a)=a: {sol_is_a}; G(A1') solvable: {ok1} | "
          f"(3) R_(3,0) = positive triples: {r30_is_pos}; A1, A2 same ternary relations: {same_ternary} | "
          f"(4) G(A2') = Sigma+[z_(s,0)=1] after z=x+1: {corr2}; "
          f"G(A1') and Sigma+[z_(s,1)=1] both unsolvable: {(not ok1) and (not okS1)}; agree: {corr1}")
    return triv, ok2, k2, sol_is_a, ok1, r30_is_pos, same_ternary, corr2, corr1


# Example 4.20: SG = Z_9, hyperedges {s in Z_9^3 : exist i,j,k in [3],
# s[i] = s[j]+2 and s[j] = s[k]+3 mod 9}. As sets.
segs = list(range(9))
H = set()
for t in range(9):
    H.add(frozenset({(t + 5) % 9, (t + 3) % 9, t}))
hyper = [tuple(sorted(h)) for h in H]
check(segs, hyper, 0, "BR Example 4.20, s = segment 0")

# Random 3-uniform hypergraphs: keep those with trivial homogeneous kernel (odd).
random.seed(20261207)
found = 0
bad = 0
tries = 0
while found < 200 and tries < 20000:
    tries += 1
    n = random.randint(4, 14)
    m = min(random.randint(n, 3 * n), n * (n - 1) * (n - 2) // 6)
    hy = set()
    while len(hy) < m:
        hy.add(tuple(sorted(random.sample(range(n), 3))))
    hy = list(hy)
    res = None
    # quick oddness test
    ok, x, kd = solve_gf2([(set(h), 0) for h in hy], n)
    if kd != 0:
        continue
    found += 1
    s = random.randrange(n)
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = check(list(range(n)), hy, s, f"random {found}")
    triv, ok2, k2, sol_is_a, ok1, r30, same3, corr2, corr1 = r
    if not (triv and ok2 and k2 == 0 and sol_is_a and not ok1 and r30 and same3 and corr2 and corr1):
        bad += 1
        print(buf.getvalue())
print(f"random odd hypergraphs tested: {found}; failures of (1)-(5): {bad}")
