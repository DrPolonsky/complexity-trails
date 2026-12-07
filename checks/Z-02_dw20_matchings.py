"""Z-02: checks on Dawar and Wilsenach, Symmetric Arithmetic Circuits, arXiv 2002.06451v3.

Part A. Section 7.2 (pp. 16-21). For small 3-regular 2-connected graphs Gamma, build the
balanced CFI graphs X(Gamma) and X~(Gamma) exactly as the source defines them (p. 17), count
perfect matchings, split them into uniform and non-uniform (p. 18), and compare with
  - Lemma 22: the numbers of non-uniform matchings agree;
  - the uniform counts 2^{|V|/2+1} P_m and 2^{|V|/2+1} Q_m (p. 20, with |V| = 2m);
  - Lemma 26: P_m - Q_m = 4^m;
  - proof of Theorem 19: |mu(X) - mu(X~)| = 2^{3m+1};
  - the gadget counts on p. 20: S has 4 perfect matchings, T has 2.

Part B. Theorem 14 of the source restates [16, Theorem 4.10] with "bounded by binom(n,k)".
arXiv 1804.02939v2, Theorem 4.8, has the strict "<". This part exhibits a rigid square
symmetric circuit with n = 12, k = 3, maximal orbit size exactly binom(12,3), in which a gate
has no support of size < 3. So the non-strict reading fails at equality.

Part C. Le Verrier's recurrence as printed on p. 10 (Theorem 10) computes det on random
integer matrices (exact rational arithmetic).

Run: python3 -I Z-02_dw20_matchings.py
"""
import itertools
import random
from fractions import Fraction
from math import comb
from functools import lru_cache


# ---------------------------------------------------------------- Part A
def balanced_cfi(V, E, special=None):
    """Left side: inner vertices; right side: edge vertices e0,e1 and balance vertices.
    Returns (left list, right list, adjacency dict left -> list of right, info)."""
    inc = {v: [e for e in E if v in e] for v in V}
    for v in V:
        assert len(inc[v]) == 3, "graph must be 3-regular"
    left, adj = [], {}
    for v in V:
        par = 1 if v == special else 0
        for r in range(4):
            for S in itertools.combinations(inc[v], r):
                if len(S) % 2 != par:
                    continue
                node = ("in", v, frozenset(S))
                left.append(node)
                nb = [("b", v)]
                for e in inc[v]:
                    nb.append(("e", e, 1 if e in S else 0))
                adj[node] = nb
    right = [("b", v) for v in V] + [("e", e, i) for e in E for i in (0, 1)]
    return left, right, adj


def all_perfect_matchings(left, right, adj):
    """Enumerate perfect matchings as dicts left -> right (graphs here are small)."""
    out = []
    used = set()
    cur = {}

    def rec(i):
        if i == len(left):
            out.append(dict(cur))
            return
        u = left[i]
        for w in adj[u]:
            if w not in used:
                used.add(w)
                cur[u] = w
                rec(i + 1)
                del cur[u]
                used.discard(w)

    assert len(left) == len(right)
    rec(0)
    return out


def PQ(m):
    P = sum(comb(2 * m, s) * 2 ** s * 4 ** (2 * m - s) for s in range(0, 2 * m + 1, 2))
    Q = sum(comb(2 * m, s) * 2 ** s * 4 ** (2 * m - s) for s in range(1, 2 * m + 1, 2))
    return P, Q


def gadget_counts():
    # One gadget at v with edges f,g,h; subgraph S = I_v + v_b + {f0,g0,h0}, T = I_v + v_b + {f0,g0,h1}
    V = ["v"]
    inc = ["f", "g", "h"]
    res = {}
    for name, ends in (("S", {"f": 0, "g": 0, "h": 0}), ("T", {"f": 0, "g": 0, "h": 1})):
        left = [frozenset(S) for r in (0, 2) for S in itertools.combinations(inc, r)]
        right = ["b"] + [(e, ends[e]) for e in inc]
        adj = {}
        for S in left:
            nb = ["b"]
            for e in inc:
                bit = 1 if e in S else 0
                if bit == ends[e]:
                    nb.append((e, bit))
            adj[S] = nb
        res[name] = len(all_perfect_matchings(left, right, adj))
    return res


GRAPHS = {
    "K4": ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
    "K33": ([0, 1, 2, 3, 4, 5], [(a, b) for a in (0, 1, 2) for b in (3, 4, 5)]),
    "prism": ([0, 1, 2, 3, 4, 5], [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]),
    "Petersen": (list(range(10)),
                 [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
                 + [(i, i + 5) for i in range(5)]),
}


def gadget_dp(V, E, special=None):
    """Count perfect matchings of the balanced CFI graph, total and uniform, by a dynamic
    programme over the gadgets in the order of V. Each inner vertex of gadget v has its
    neighbours in {v_b} and {e0,e1 : e at v}; v_b has neighbours only in I_v. So a perfect
    matching is a choice, for every gadget, of an injective map from I_v to these neighbours
    that covers v_b, such that every edge vertex is covered exactly once overall.
    A matching is uniform iff for every v and every e at v exactly one of e0, e1 is matched
    into I_v (p. 18)."""
    inc = {v: [e for e in E if v in e] for v in V}
    pos = {v: i for i, v in enumerate(V)}
    local = {}
    for v in V:
        par = 1 if v == special else 0
        inner = [frozenset(S) for r in range(4) for S in itertools.combinations(inc[v], r)
                 if len(S) % 2 == par]
        nb = {S: ["b"] + [(e, 1 if e in S else 0) for e in inc[v]] for S in inner}
        opts = []
        for choice in itertools.product(*[nb[S] for S in inner]):
            if len(set(choice)) < 4 or "b" not in choice:
                continue
            used = frozenset(c for c in choice if c != "b")
            uni = all(sum(1 for c in used if c[0] == e) == 1 for e in inc[v])
            opts.append((used, uni))
        local[v] = opts
    # edge e is closed after both endpoints are processed
    close = {v: [e for e in inc[v] if max(pos[e[0]], pos[e[1]]) == pos[v]] for v in V}
    state = {frozenset(): (1, 1)}
    for v in V:
        new = {}
        for used, (tot, uni) in state.items():
            for lu, luni in local[v]:
                if used & lu:
                    continue
                nu = used | lu
                bad = False
                for e in close[v]:
                    if (e, 0) not in nu or (e, 1) not in nu:
                        bad = True
                        break
                if bad:
                    continue
                key = frozenset(c for c in nu if c[0] not in close[v])
                t, u = new.get(key, (0, 0))
                new[key] = (t + tot, u + (uni if luni else 0))
        state = new
    assert list(state.keys()) == [frozenset()] or not state
    return state.get(frozenset(), (0, 0))


def part_a():
    ok = True
    print("Part A: balanced CFI graphs of DW20 Section 7.2")
    g = gadget_counts()
    print(f"  gadget subgraphs: S has {g['S']} perfect matchings (source: 4), T has {g['T']} (source: 2)")
    ok &= g == {"S": 4, "T": 2}
    for m in range(1, 8):
        P, Q = PQ(m)
        ok &= (P - Q == 4 ** m)
    print(f"  Lemma 26, P_m - Q_m = 4^m for m = 1..7: {ok}")
    for name, (V, E) in GRAPHS.items():
        E = [tuple(e) for e in E]
        m = len(V) // 2
        special = V[0]
        muX, uX = gadget_dp(V, E, None)
        muY, uY = gadget_dp(V, E, special)
        P, Q = PQ(m)
        exp_uX = 2 ** (m + 1) * (P if len(E) % 2 == 0 else Q)
        exp_uY = 2 ** (m + 1) * (Q if len(E) % 2 == 0 else P)
        lemma22 = (muX - uX) == (muY - uY)
        unif = (uX, uY) == (exp_uX, exp_uY)
        diff = abs(muX - muY) == 2 ** (3 * m + 1)
        line = (f"  {name}: |V|={len(V)} |E|={len(E)}  mu(X)={muX} mu(X~)={muY}  "
                f"uniform {uX},{uY} (expected {exp_uX},{exp_uY})  non-uniform {muX-uX},{muY-uY}  "
                f"Lemma22={lemma22} uniform-formula={unif} |diff|=2^(3m+1):{diff}")
        if len(V) <= 4:
            # independent count by plain enumeration on the smallest graph
            LX, RX, AX = balanced_cfi(V, E, None)
            LY, RY, AY = balanced_cfi(V, E, special)
            eX = len(all_perfect_matchings(LX, RX, AX))
            eY = len(all_perfect_matchings(LY, RY, AY))
            line += f"  enumeration: {eX},{eY} agree={ (eX, eY) == (muX, muY) }"
            ok &= (eX, eY) == (muX, muY)
        print(line)
        ok &= lemma22 and unif and diff
    return ok


# ---------------------------------------------------------------- Part B
def part_b():
    n, k = 12, 3
    print(f"Part B: n={n}, k={k}; non-strict reading of DW20 Theorem 14")
    pts = list(range(n))
    inputs = [(i, j) for i in pts for j in pts if i != j]          # orbit size n(n-1)
    gates = [frozenset(S) for S in itertools.combinations(pts, k)]  # g_S = AND of x_ij, i != j in S
    # Orbit of g_S under Sym_n acting on rows and columns simultaneously: the k-subsets.
    orb_inputs = len(inputs)
    orb_gates = len(gates)
    orb_out = 1
    ORB = max(orb_inputs, orb_gates, orb_out)
    print(f"  orbit sizes: inputs {orb_inputs}, AND gates {orb_gates}, output 1; ORB(C) = {ORB}; "
          f"binom(n,k) = {comb(n, k)}; n/4 = {n/4}")
    # Rigidity: distinct AND gates have distinct child sets; the output is unique.
    child = {S: frozenset((i, j) for i in S for j in S if i != j) for S in gates}
    rigid = len(set(child.values())) == len(gates)
    # Minimal support of g_S, S = {0,1,2}: X supports g_S iff Stab(X) <= SetStab(S).
    # Stab(X) = Sym([n] minus X) is generated by the transpositions of [n] minus X,
    # so X supports g_S iff every such transposition maps S to S.
    S = frozenset(range(k))

    def supports(X):
        rest = [a for a in pts if a not in X]
        for a, b in itertools.combinations(rest, 2):
            img = frozenset(b if x == a else a if x == b else x for x in S)
            if img != S:
                return False
        return True

    smallest = None
    for r in range(0, n + 1):
        if any(supports(set(X)) for X in itertools.combinations(pts, r)):
            smallest = r
            break
    print(f"  rigid: {rigid}; minimal support size of g_S: {smallest}; "
          f"hypothesis ORB <= binom(n,k) holds: {ORB <= comb(n, k)}; conclusion SP < k holds: {smallest < k}")
    return rigid and ORB == comb(n, k) and smallest == k


# ---------------------------------------------------------------- Part C
def det(M):
    n = len(M)
    tot = Fraction(0)
    for p in itertools.permutations(range(n)):
        sgn = 1
        for i in range(n):
            for j in range(i + 1, n):
                if p[i] > p[j]:
                    sgn = -sgn
        prod = Fraction(1)
        for i in range(n):
            prod *= M[i][p[i]]
        tot += sgn * prod
    return tot


def leverrier(M):
    n = len(M)
    def mul(A, B):
        return [[sum(A[i][a] * B[a][j] for a in range(n)) for j in range(n)] for i in range(n)]
    s, P = [None], M
    for kk in range(1, n + 1):
        if kk > 1:
            P = mul(P, M)
        s.append(sum(P[a][a] for a in range(n)))
    p = [Fraction(1)]
    for i in range(1, n + 1):
        # p_i = (1/i) [ p_{i-1} s_1 - p_{i-2} s_2 + ... +- s_i ]  (p. 10, with p_0 = 1)
        acc = Fraction(0)
        for j in range(1, i + 1):
            acc += (-1) ** (j - 1) * p[i - j] * s[j]
        p.append(acc / i)
    return p[n]


def part_c():
    random.seed(20261207)
    ok = True
    for n in range(1, 7):
        for _ in range(5):
            M = [[Fraction(random.randint(-5, 5)) for _ in range(n)] for _ in range(n)]
            ok &= (leverrier(M) == det(M))
    print(f"Part C: Le Verrier recurrence of p. 10 equals det on 30 random integer matrices, n = 1..6: {ok}")
    return ok


if __name__ == "__main__":
    a = part_a()
    b = part_b()
    c = part_c()
    print(f"ALL: A={a} B(counterexample to the non-strict reading found)={b} C={c}")
