"""Z-02, first audit: independent checks of the computations in the Z-02 hand-in.

Written without reusing code from checks/Z-02_dw20_matchings.py. Sources:
  DW20 = Dawar, Wilsenach, Symmetric Arithmetic Circuits, arXiv 2002.06451v3
         (Theory of Computing 21 (2025) art. 14 has the same text under other numbers).
  AD   = Anderson, Dawar, On Symmetric Circuits and Fixed-Point Logics,
         Theory Comput. Syst. 60 (2017) 521-551, doi 10.1007/s00224-016-9692-2.

Part A. DW20 Section 7.2 (pp. 17-21). Balanced CFI graphs X(G), X~(G) built from the text
        of p. 17. Perfect matchings counted by a profile dynamic programme over single left
        vertices (and, on K4, by an exact bitmask permanent). Uniform matchings counted
        separately as a sum over orientations of products of brute-force counts in the
        relevant subgraphs (p. 20). Compared with Lemma 22, Lemma 26, the proof of
        Theorem 19, and the numbers printed in checks/Z-02_dw20_matchings.log.
Part B. DW20 Theorem 14 (p. 15), read with "bounded by" as "<=". Rigid square symmetric
        circuits are built as DAGs; automorphisms are obtained by propagation from the
        inputs; orbits by closure under generators of Sym_n; supports by brute force.
        B1: the scout's circuit (n=12, k=3). B2: the same with diagonal inputs added.
        B3: OR of the diagonal inputs, n=9, k=1.
Part C. DW20 Theorem 10 (p. 10). C1: Le Verrier's recurrence against determinants by
        exact elimination. C2: does the transposition extend to an automorphism of the
        circuit built in the proof of Theorem 10, for n = 2, 3, 4? Does a simultaneous
        row-column permutation?
Part D. AD Definition 5 (p. 528) against Proposition 1 (p. 528, proof p. 537): a circuit
        that is rigid in the sense of Definition 5 as printed, on which the identity
        permutation induces two automorphisms.
Part E. Small arithmetic claims: the support-theorem threshold at eps = 2/3; proper
        3-colourings and divisibility by 6 (B-005, unique-witness test (a)).

Run: python3 -I audit_Z-02_independent.py
"""
import itertools
import random
from fractions import Fraction
from math import comb

random.seed(7)


# ------------------------------------------------------------------ Part A
def build_balanced_cfi(V, E, special):
    """Left part: inner vertices ('I', v, S). Right part: ('e', e, bit) and ('b', v).
    Inner vertex v_S, S a subset of the edges at v with |S| even (odd at `special`), is
    adjacent to v_b, to e1 for e in S and to e0 for e at v not in S (DW20 p. 17)."""
    at = {v: sorted([e for e in E if v in e]) for v in V}
    left, nbrs = [], {}
    for v in V:
        want = 1 if v == special else 0
        for mask in range(8):
            S = [at[v][t] for t in range(3) if mask >> t & 1]
            if len(S) % 2 != want:
                continue
            u = ("I", v, tuple(S))
            left.append(u)
            nb = [("b", v)] + [("e", e, 1 if e in S else 0) for e in at[v]]
            nbrs[u] = nb
    right = [("b", v) for v in V] + [("e", e, bit) for e in E for bit in (0, 1)]
    return left, right, nbrs


def count_pm_profile(left, right, nbrs):
    """Count perfect matchings of a bipartite graph with |left| = |right|."""
    assert len(left) == len(right)
    last = {}
    for i, u in enumerate(left):
        for r in nbrs[u]:
            last[r] = i
    assert set(last) == set(right)
    closing = {}
    for r, i in last.items():
        closing.setdefault(i, []).append(r)
    states = {frozenset(): 1}
    for i, u in enumerate(left):
        new = {}
        for used, cnt in states.items():
            for r in nbrs[u]:
                if r in used:
                    continue
                nu = used | {r}
                ok = True
                for c in closing.get(i, []):
                    if c not in nu:
                        ok = False
                        break
                if not ok:
                    continue
                nu = nu - frozenset(closing.get(i, []))
                new[nu] = new.get(nu, 0) + cnt
        states = new
    return states.get(frozenset(), 0)


def count_pm_bitmask(left, right, nbrs):
    idx = {r: j for j, r in enumerate(right)}
    dp = {0: 1}
    for u in left:
        nd = {}
        for mask, cnt in dp.items():
            for r in nbrs[u]:
                b = 1 << idx[r]
                if mask & b:
                    continue
                nd[mask | b] = nd.get(mask | b, 0) + cnt
        dp = nd
    return dp.get((1 << len(right)) - 1, 0)


def brute_pm(left, right, nbrs):
    n = 0
    for perm in itertools.permutations(right):
        if all(perm[i] in nbrs[left[i]] for i in range(len(left))):
            n += 1
    return n


def uniform_count(V, E, special):
    """Uniform perfect matchings: for every edge e = {u, v}, one of e0, e1 is matched into
    I_u and the other into I_v. Orient e from u to v when e0 goes to I_u (p. 20). Given the
    orientation the gadgets are independent: multiply the counts of the relevant subgraphs."""
    left, right, nbrs = build_balanced_cfi(V, E, special)
    at = {v: [e for e in E if v in e] for v in V}
    cache = {}
    total = 0
    for bits in itertools.product((0, 1), repeat=len(E)):
        # bits[t] = 0: E[t] = (a, b) oriented a -> b, so e0 matched into I_a, e1 into I_b
        prod = 1
        for v in V:
            avail = [("b", v)]
            for e in at[v]:
                t = E.index(e)
                a, b = e
                tail = a if bits[t] == 0 else b
                avail.append(("e", e, 0 if v == tail else 1))
            key = (v, tuple(avail))
            if key not in cache:
                L = [u for u in left if u[1] == v]
                cache[key] = brute_pm(L, avail, {u: [r for r in nbrs[u] if r in avail] for u in L})
            prod *= cache[key]
            if prod == 0:
                break
        total += prod
    return total


def P_Q(m):
    P = sum(comb(2 * m, s) * 2 ** s * 4 ** (2 * m - s) for s in range(0, 2 * m + 1) if s % 2 == 0)
    Q = sum(comb(2 * m, s) * 2 ** s * 4 ** (2 * m - s) for s in range(0, 2 * m + 1) if s % 2 == 1)
    return P, Q


def gadget_counts_from_text():
    """p. 20: one gadget with edges f, g, h; S takes f0, g0, h0; T takes f0, g0, h1."""
    V = ["v"]
    E = [("v", "f"), ("v", "g"), ("v", "h")]  # three pendant edges at v
    left, right, nbrs = build_balanced_cfi_single(E)
    res = {}
    for name, bits in (("S", (0, 0, 0)), ("T", (0, 0, 1))):
        avail = [("b", "v")] + [("e", E[t], bits[t]) for t in range(3)]
        res[name] = brute_pm(left, avail, {u: [r for r in nbrs[u] if r in avail] for u in left})
    return res


def build_balanced_cfi_single(E):
    left, nbrs = [], {}
    for mask in range(8):
        S = [E[t] for t in range(3) if mask >> t & 1]
        if len(S) % 2:
            continue
        u = ("I", "v", tuple(S))
        left.append(u)
        nbrs[u] = [("b", "v")] + [("e", e, 1 if e in S else 0) for e in E]
    return left, None, nbrs


GRAPHS = {
    "K4": (list(range(4)), [(a, b) for a in range(4) for b in range(a + 1, 4)]),
    "K33": (list(range(6)), [(a, b) for a in range(3) for b in range(3, 6)]),
    "prism": (list(range(6)), [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]),
    "cube": (list(range(8)), sorted({tuple(sorted((a, a ^ (1 << t)))) for a in range(8) for t in range(3)})),
    "Petersen": (list(range(10)), [(i, (i + 1) % 5) for i in range(5)]
                 + [tuple(sorted((5 + i, 5 + (i + 2) % 5))) for i in range(5)]
                 + [(i, i + 5) for i in range(5)]),
}

# numbers printed in checks/Z-02_dw20_matchings.log
SCOUT = {"K4": (23680, 23552), "K33": (2093056, 2094080), "prism": (2174976, 2176000),
         "Petersen": (16531062784, 16531128320)}


def part_a():
    print("Part A: DW20 Section 7.2, independent counts")
    ok = True
    g = gadget_counts_from_text()
    print(f"  gadget subgraphs from the text: S -> {g['S']} (p. 20: 4), T -> {g['T']} (p. 20: 2)")
    ok &= g == {"S": 4, "T": 2}
    lem26 = all(P_Q(m)[0] - P_Q(m)[1] == 4 ** m for m in range(1, 13))
    print(f"  Lemma 26, P_m - Q_m = 4^m, m = 1..12: {lem26}")
    ok &= lem26
    for name, (V, E) in GRAPHS.items():
        E = [tuple(e) for e in E]
        assert all(sum(v in e for e in E) == 3 for v in V)
        m = len(V) // 2
        LX, RX, NX = build_balanced_cfi(V, E, None)
        muX = count_pm_profile(LX, RX, NX)
        muYs = set()
        for x in V:  # Lemma 20: the count must not depend on the special vertex
            LY, RY, NY = build_balanced_cfi(V, E, x)
            muYs.add(count_pm_profile(LY, RY, NY))
        assert len(muYs) == 1, muYs
        muY = muYs.pop()
        uX = uniform_count(V, E, None) if len(E) <= 15 else None
        uY = uniform_count(V, E, V[0]) if len(E) <= 15 else None
        P, Q = P_Q(m)
        exp = (2 ** (m + 1) * P, 2 ** (m + 1) * Q) if len(E) % 2 == 0 else (2 ** (m + 1) * Q, 2 ** (m + 1) * P)
        lem22 = (muX - uX) == (muY - uY)
        unif = (uX, uY) == exp
        diff = abs(muX - muY) == 2 ** (3 * m + 1)
        line = (f"  {name}: |V|={len(V)} |E|={len(E)} mu(X)={muX} mu(X~)={muY} (same for every special vertex) "
                f"uniform={uX},{uY} expected={exp[0]},{exp[1]} Lemma22={lem22} uniform-formula={unif} "
                f"|diff|=2^(3m+1)={diff}")
        if name == "K4":
            bX, bY = count_pm_bitmask(LX, RX, NX), count_pm_bitmask(*build_balanced_cfi(V, E, V[0]))
            line += f" bitmask={bX},{bY} agree={(bX, bY) == (muX, muY)}"
            ok &= (bX, bY) == (muX, muY)
        if name in SCOUT:
            line += f" scout-log-agrees={SCOUT[name] == (muX, muY)}"
            ok &= SCOUT[name] == (muX, muY)
        print(line)
        ok &= lem22 and unif and diff
    return ok


# ------------------------------------------------------------------ Part B
class Circuit:
    """Gates: inputs ('x', i, j) and internal gates (label, frozenset of children)."""

    def __init__(self, n):
        self.n = n
        self.gates = []
        self.children = {}
        self.label = {}

    def add_input(self, i, j):
        g = ("x", i, j)
        self.gates.append(g)
        self.children[g] = frozenset()
        self.label[g] = "input"
        return g

    def add(self, name, label, kids):
        """Adds a gate; a gate with the same label and children as an existing one is merged
        into it (the existing name is returned), as in the rigidification of AD Lemma 7."""
        key = (label, frozenset(kids))
        if not hasattr(self, "_index"):
            self._index = {}
        if key in self._index:
            return self._index[key]
        self._index[key] = name
        self.gates.append(name)
        self.children[name] = frozenset(kids)
        self.label[name] = label
        return name

    def rigid(self):
        seen = set()
        for g in self.gates:
            if self.label[g] == "input":
                continue
            key = (self.label[g], self.children[g])
            if key in seen:
                return False
            seen.add(key)
        return True

    def extend(self, sigma):
        """Propagate an automorphism extending the variable map sigma (a dict on [n] acting
        diagonally, or a callable on (i, j)). Returns the gate map or None."""
        if callable(sigma):
            vmap = sigma
        else:
            vmap = lambda i, j: (sigma[i], sigma[j])
        index = {}
        for g in self.gates:
            if self.label[g] != "input":
                index.setdefault((self.label[g], self.children[g]), []).append(g)
        inputs = {g for g in self.gates if self.label[g] == "input"}
        pi = {}
        for g in self.gates:  # gates were added in topological order
            if g in inputs:
                img = ("x",) + tuple(vmap(g[1], g[2]))
                if img not in inputs:
                    return None
                pi[g] = img
            else:
                key = (self.label[g], frozenset(pi[h] for h in self.children[g]))
                cands = index.get(key, [])
                if len(cands) != 1:
                    return None
                pi[g] = cands[0]
        if len(set(pi.values())) != len(pi):
            return None
        return pi


def sym_generators(n):
    t = {i: i for i in range(n)}
    t[0], t[1] = 1, 0
    c = {i: (i + 1) % n for i in range(n)}
    return [t, c]


def orbits(C, gens):
    maps = [C.extend(s) for s in gens]
    assert all(m is not None for m in maps), "not square symmetric"
    seen, res = set(), []
    for g in C.gates:
        if g in seen:
            continue
        orb, stack = {g}, [g]
        while stack:
            h = stack.pop()
            for m in maps:
                if m[h] not in orb:
                    orb.add(m[h])
                    stack.append(m[h])
        seen |= orb
        res.append((g, len(orb)))
    return res


def min_support(C, g):
    """Least |X|, X subset of [n], with Stab(X) <= Stab(g). Stab(X) = Sym([n] - X) is
    generated by the transpositions of [n] - X."""
    n = C.n
    moved_by = {}
    for a, b in itertools.combinations(range(n), 2):
        s = {i: i for i in range(n)}
        s[a], s[b] = b, a
        pi = C.extend(s)
        moved_by[(a, b)] = pi[g] != g
    for r in range(n + 1):
        for X in itertools.combinations(range(n), r):
            rest = [i for i in range(n) if i not in X]
            if not any(moved_by[(a, b)] for a, b in itertools.combinations(rest, 2)):
                return r
    return None


def theorem14_case(C, k, probe, label):
    n = C.n
    orbs = orbits(C, sym_generators(n))
    ORB = max(o for _, o in orbs)
    sp = min_support(C, probe)
    hyp = (n > 8) and (1 <= k <= n / 4) and ORB <= comb(n, k)
    concl = sp < k
    print(f"  {label}: n={n} k={k} rigid={C.rigid()} ORB={ORB} binom(n,k)={comb(n, k)} "
          f"hypotheses (non-strict) hold={hyp} strict hypothesis ORB<binom={ORB < comb(n, k)} "
          f"min support of probe gate={sp} conclusion 'support < k' holds={concl}")
    return C.rigid() and hyp and not concl


def part_b():
    print("Part B: DW20 Theorem 14 read with '<=' (p. 15)")
    ok = True
    # B1 and B2: n = 12, k = 3
    for diag in (False, True):
        n, k = 12, 3
        C = Circuit(n)
        for i in range(n):
            for j in range(n):
                if i != j or diag:
                    C.add_input(i, j)
        ands = []
        for S in itertools.combinations(range(n), k):
            kids = [("x", i, j) for i in S for j in S if i != j or diag]
            ands.append(C.add(("and", S), "AND", kids))
        C.add("out", "OR", ands)
        ok &= theorem14_case(C, k, ("and", (0, 1, 2)), "B1 scout's circuit" if not diag else "B2 with diagonal inputs")
    # B3: n = 9, k = 1, OR of the diagonal inputs
    n, k = 9, 1
    C = Circuit(n)
    for i in range(n):
        C.add_input(i, i)
    C.add("out", "OR", [("x", i, i) for i in range(n)])
    ok &= theorem14_case(C, k, ("x", 0, 0), "B3 OR of x_ii")
    return ok


# ------------------------------------------------------------------ Part C
def det_elim(M):
    A = [row[:] for row in M]
    n = len(A)
    d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            for t in range(c, n):
                A[r][t] -= f * A[c][t]
    return d


def leverrier_det(M):
    n = len(M)
    s, Pw = [], [row[:] for row in M]
    for k in range(1, n + 1):
        if k > 1:
            Pw = [[sum(Pw[i][a] * M[a][j] for a in range(n)) for j in range(n)] for i in range(n)]
        s.append(sum(Pw[i][i] for i in range(n)))
    p = [Fraction(1)]
    for i in range(1, n + 1):
        # p_i = (1/i)[p_{i-1} s_1 - p_{i-2} s_2 + ... +- s_i]  (DW20 p. 10)
        p.append(sum(((-1) ** (j - 1)) * p[i - j] * s[j - 1] for j in range(1, i + 1)) / i)
    return p[n]


def theorem10_circuit(n):
    """The circuit of the proof of Theorem 10 (p. 10), matrix-power layers and traces:
    (2;i,j) = sum_a x_ia x_aj,  (k;i,j) = sum_a (k-1;i,a) x_aj  for k > 2,
    (Tr,1) = sum_a x_aa,  (Tr,k) = sum_a (k;a,a). One product gate per term. A product
    with two equal factors (x_ii x_ii) is given children ('sq', g) to keep the DAG simple."""
    C = Circuit(n)
    for i in range(n):
        for j in range(n):
            C.add_input(i, j)
    name = {}  # logical name -> gate in the (merged) circuit

    for k in range(2, n + 1):
        for i in range(n):
            for j in range(n):
                terms = []
                for a in range(n):
                    left = ("x", i, a) if k == 2 else name[("pow", k - 1, i, a)]
                    right = ("x", a, j)
                    kids = [left, right]
                    if left == right:  # x_ii * x_ii: keep two wires apart through a wrapper
                        kids = [C.add(("sq", left), "SQ", [left])]
                    terms.append(C.add(("mul", k, i, a, j), "MUL", kids))
                name[("pow", k, i, j)] = C.add(("pow", k, i, j), "ADD", terms)
    C.add(("tr", 1), "ADD", [("x", a, a) for a in range(n)])
    for k in range(2, n + 1):
        C.add(("tr", k), "ADD", [name[("pow", k, a, a)] for a in range(n)])
    return C


def part_c():
    print("Part C: DW20 Theorem 10 (p. 10)")
    ok = True
    good = 0
    for n in range(1, 8):
        for _ in range(8):
            M = [[Fraction(random.randint(-6, 6)) for _ in range(n)] for _ in range(n)]
            good += leverrier_det(M) == det_elim(M)
    print(f"  C1 Le Verrier recurrence = determinant (exact elimination) on {good}/56 random matrices, n = 1..7")
    ok &= good == 56
    for n in (2, 3, 4):
        C = theorem10_circuit(n)
        transpose = C.extend(lambda i, j: (j, i))
        sq_ok = all(C.extend(dict(enumerate(random.sample(range(n), n)))) is not None for _ in range(10))
        print(f"  C2 n={n}: gates={len(C.gates)} rigid={C.rigid()} "
              f"simultaneous row-column permutations extend={sq_ok} transposition extends={transpose is not None}")
        if n == 2:
            ok &= sq_ok and transpose is not None
        else:
            ok &= sq_ok and transpose is None
    return ok


# ------------------------------------------------------------------ Part D
def part_d():
    """Inputs R(1), R(2), R(3) (unary R). g, g2 = AND of all inputs; p = OR(g), p2 = OR(g2);
    output o = OR(p, p2). AD Definition 5 forbids only distinct internal gates with equal label,
    equal output marking, equal children AND equal parents."""
    print("Part D: AD Definition 5 (p. 528) against Proposition 1")
    inputs = ["R1", "R2", "R3"]
    internal = {"g": ("AND", set(inputs)), "g2": ("AND", set(inputs)),
                "p": ("OR", {"g"}), "p2": ("OR", {"g2"}), "o": ("OR", {"p", "p2"})}
    parents = {x: {y for y, (_, ch) in internal.items() if x in ch} for x in list(internal) + inputs}
    out = {"o"}
    rigid_def5 = not any(internal[a][0] == internal[b][0] and (a in out) == (b in out)
                         and internal[a][1] == internal[b][1] and parents[a] == parents[b]
                         for a, b in itertools.combinations(internal, 2))
    rigid_v1 = not any(internal[a][0] == internal[b][0] and (a in out) == (b in out)
                       and internal[a][1] == internal[b][1]
                       for a, b in itertools.combinations(internal, 2))
    names = list(internal)
    autos = 0
    for perm in itertools.permutations(names):
        pi = dict(zip(names, perm))
        pi.update({x: x for x in inputs})  # induced by the identity permutation of [3]
        if pi["o"] != "o":
            continue
        good = all(internal[pi[a]][0] == internal[a][0]
                   and {pi[c] for c in internal[a][1]} == internal[pi[a]][1] for a in names)
        autos += good
    print(f"  rigid in the sense of Definition 5 as printed: {rigid_def5}; "
          f"rigid in the sense of v1 Definition 8 (equal children suffice): {rigid_v1}; "
          f"automorphisms induced by the identity: {autos}")
    return rigid_def5 and not rigid_v1 and autos == 2


# ------------------------------------------------------------------ Part E
def colourings(nv, edges):
    return sum(all(c[a] != c[b] for a, b in edges) for c in itertools.product(range(3), repeat=nv))


def part_e():
    print("Part E: small claims")
    eps = Fraction(2, 3)
    thr_j, thr_v1 = Fraction(96) / eps ** 2, Fraction(56) / eps ** 2
    print(f"  AD Thm 4 threshold exponent at eps=2/3: 96/eps^2 = {thr_j} (entry: 216); v1 56/eps^2 = {thr_v1}")
    ok = thr_j == 216
    one = colourings(1, [])
    print(f"  proper 3-colourings of the one-vertex graph: {one} (a multiple of 6: {one % 6 == 0})")
    bad = 0
    for _ in range(300):
        nv = random.randint(2, 6)
        edges = [e for e in itertools.combinations(range(nv), 2) if random.random() < 0.4]
        if not edges:
            continue
        c = colourings(nv, edges)
        bad += c % 6 != 0
    print(f"  random graphs with at least one edge whose count is not a multiple of 6: {bad}")
    ok &= one % 6 != 0 and bad == 0
    return ok


if __name__ == "__main__":
    a = part_a()
    b = part_b()
    c = part_c()
    d = part_d()
    e = part_e()
    print(f"ALL: A={a} B(non-strict reading of Thm 14 fails)={b} "
          f"C(Le Verrier ok; transposition fails for n>=3)={c} D(Def. 5 admits two automorphisms)={d} E={e}")
