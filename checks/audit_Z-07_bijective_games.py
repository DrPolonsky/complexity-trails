"""Audit of Z-07: Hella's printed game BP^k_1 against ABD's bijective k-pebble game.

Written by the auditor, independent of the scout's code (the scout kept none).

Definitions implemented literally:
  Hella 1996, Definition 5.6 and the game BP^k_n (pp. 9-11): in each round player II
  plays ONE bijection f; only then player I chooses C <= dom(p) and D <= A with
  |D| <= n, |C u D| <= k; new position (p|C) u (f|D).  Greatest fixed point I^k.
  ABD, TCS 410 (2009), p. 1670: Spoiler first chooses a pebble pair i; Duplicator
  chooses a bijection f with f(x_j)=y_j for j != i; Spoiler puts x_i on a, y_i on f(a).

Checks:
  (A) k=2, C6 against 2C3: both games; the L^2(Q_1) sentence of Hella's syntax
      (Definition 3.1 allows a quantifier to bind different variables in different
      formulas) "Ex Ey (E(x,y) & Q x,y (E(x,y), E(x,y)))", q = {(A,P1,P2): P1 n P2 != 0};
      a direct proof of C^2-equivalence (atomic-type counts).
  (B) k=3, 4x4 rook graph against Shrikhande graph: SRG parameters, K4 sentence of
      Hella's syntax, direct C^3-equivalence check (3-type counts over each pair type).
  (C) all graphs on 5 and 6 vertices, k=2: in each colour-refinement class, compare
      Hella's game, ABD's game and colour refinement.
"""
import itertools, sys
from collections import Counter

# ---------- graphs ----------
def graph(n, edges):
    adj = [[False]*n for _ in range(n)]
    for (u, v) in edges:
        adj[u][v] = adj[v][u] = True
    return (n, adj)

def cycle(n, off=0):
    return [(off+i, off+(i+1) % n) for i in range(n)]

C6 = graph(6, cycle(6))
TWO_C3 = graph(6, cycle(3) + cycle(3, 3))

def is_partial_iso(G, H, pairs):
    """pairs: iterable of (a,b). Injective function preserving E and equality."""
    n, A = G; m, B = H
    dom = {}; rng = {}
    for a, b in pairs:
        if a in dom and dom[a] != b: return False
        if b in rng and rng[b] != a: return False
        dom[a] = b; rng[b] = a
    items = list(dom.items())
    for (a1, b1) in items:
        for (a2, b2) in items:
            if A[a1][a2] != B[b1][b2]: return False
    return True

# ---------- bipartite perfect matching ----------
def has_perfect_matching(n, allowed):
    """allowed[a] = list of b. Kuhn's algorithm."""
    match_b = [-1]*n
    def try_a(a, seen):
        for b in allowed[a]:
            if not seen[b]:
                seen[b] = True
                if match_b[b] == -1 or try_a(match_b[b], seen):
                    match_b[b] = a
                    return True
        return False
    for a in range(n):
        if not try_a(a, [False]*n):
            return False
    return True

# ---------- Hella's BP^k_1, Definition 5.6 with n = 1 ----------
def hella_I(G, H, k):
    n = G[0]
    assert H[0] == n
    pos = set()
    for size in range(0, k+1):
        for dom in itertools.combinations(range(n), size):
            for img in itertools.permutations(range(n), size):
                p = frozenset(zip(dom, img))
                if is_partial_iso(G, H, p):
                    pos.add(p)
    I = set(pos)
    while True:
        newI = set()
        for p in I:
            pl = sorted(p)
            subsets = [frozenset(c) for r in range(len(pl)+1) for c in itertools.combinations(pl, r)]
            # D empty: (p|C) must stay in I
            if any(C not in I for C in subsets):
                continue
            allowed = []
            for a in range(n):
                row = []
                for b in range(n):
                    ok = True
                    for C in subsets:
                        domC = {x for (x, _) in C}
                        if len(domC | {a}) > k:
                            continue
                        if (C | {(a, b)}) not in I:
                            ok = False; break
                    if ok: row.append(b)
                allowed.append(row)
            if has_perfect_matching(n, allowed):
                newI.add(p)
        if newI == I:
            return I
        I = newI

def hella_II_wins(G, H, k):
    return frozenset() in hella_I(G, H, k)

# ---------- ABD's form ----------
def abd_W(G, H, k):
    n = G[0]
    slots = [None] + [(a, b) for a in range(n) for b in range(n)]
    W = set()
    for P in itertools.product(slots, repeat=k):
        if is_partial_iso(G, H, [s for s in P if s is not None]):
            W.add(P)
    while True:
        newW = set()
        for P in W:
            good = True
            for i in range(k):
                allowed = []
                for a in range(n):
                    row = []
                    for b in range(n):
                        Q = P[:i] + ((a, b),) + P[i+1:]
                        if Q in W: row.append(b)
                    allowed.append(row)
                # Duplicator's bijection must satisfy f(x_j)=y_j for j != i: implied,
                # since a placement contradicting another pebble is not a partial iso.
                if not has_perfect_matching(n, allowed):
                    good = False; break
            if good: newW.add(P)
        if newW == W:
            return W
        W = newW

def abd_dup_wins(G, H, k):
    return tuple([None]*k) in abd_W(G, H, k)

# ---------- colour refinement ----------
def cr_signature(G):
    n, A = G
    col = [0]*n
    for _ in range(n+1):
        col = [(col[v], tuple(sorted(col[u] for u in range(n) if A[v][u]))) for v in range(n)]
    return tuple(sorted(col))

# ---------- Hella-syntax sentences ----------
def triangle_sentence(G):
    """Ex Ey (E(x,y) & Q x,y (E(x,y), E(x,y))), Q of type (1,1), q: P1 n P2 nonempty.
    Definition 3.2: at (x:=a, y:=b), P1 = {c : E(c,b)} (x bound in psi_1, y free),
    P2 = {c : E(a,c)} (y bound in psi_2, x free)."""
    n, A = G
    for a in range(n):
        for b in range(n):
            if A[a][b]:
                P1 = {c for c in range(n) if A[c][b]}
                P2 = {c for c in range(n) if A[a][c]}
                if P1 & P2: return True
    return False

def k4_sentence(G):
    """Ex1 Ex2 Ex3 (E12 & E23 & E13 & Q x1,x2 (E(x1,x2) & E(x1,x3), E(x2,x1))),
    Q of type (1,1), q: P1 n P2 nonempty. At (a,b,c): P1 = N(b) n N(c), P2 = N(a)."""
    n, A = G
    for a in range(n):
        for b in range(n):
            for c in range(n):
                if A[a][b] and A[b][c] and A[a][c]:
                    P1 = {z for z in range(n) if A[z][b] and A[z][c]}
                    P2 = {z for z in range(n) if A[z][a]}   # psi_2 = E(x2,x1), x2 bound, x1 := a
                    if P1 & P2: return True
    return False

# ---------- direct C^k-equivalence certificates ----------
def atomic_type(G, tup):
    n, A = G
    return tuple((tup[i] == tup[j], A[tup[i]][tup[j]]) for i in range(len(tup)) for j in range(len(tup)))

def count_profile(G, k):
    """For every (k-1)-tuple t, the multiset over z of atomic_type(t + (z,)), grouped by
    atomic_type(t).  If, for each atomic type of t, this multiset is the same in G and H
    (and the same for every t of that type), then by induction on C^k formulas the
    truth value of a C^k formula under an assignment depends only on the atomic type of
    the assigned k-tuple, the same in G and H; hence G and H are C^k-equivalent."""
    n = G[0]
    prof = {}
    for t in itertools.product(range(n), repeat=k-1):
        key = atomic_type(G, t)
        cnt = tuple(sorted(Counter(atomic_type(G, t + (z,)) for z in range(n)).items()))
        prof.setdefault(key, set()).add(cnt)
    return prof

def certifies_Ck_equiv(G, H, k):
    pG, pH = count_profile(G, k), count_profile(H, k)
    if set(pG) != set(pH): return False
    return all(len(pG[t]) == 1 and pG[t] == pH[t] for t in pG)

# ---------- SRG pair ----------
def rook4():
    idx = lambda i, j: 4*i + j
    E = [(idx(i, j), idx(i2, j2)) for i in range(4) for j in range(4) for i2 in range(4) for j2 in range(4)
         if (i, j) < (i2, j2) and (i == i2 or j == j2)]
    return graph(16, E)

def shrikhande():
    idx = lambda i, j: 4*i + j
    D = [(0, 1), (0, 3), (1, 0), (3, 0), (1, 1), (3, 3)]
    E = set()
    for i in range(4):
        for j in range(4):
            for (di, dj) in D:
                u, v = idx(i, j), idx((i+di) % 4, (j+dj) % 4)
                E.add((min(u, v), max(u, v)))
    return graph(16, sorted(E))

def srg_params(G):
    n, A = G
    deg = {sum(A[v]) for v in range(n)}
    lam = {sum(A[u][w] and A[v][w] for w in range(n)) for u in range(n) for v in range(n) if u != v and A[u][v]}
    mu = {sum(A[u][w] and A[v][w] for w in range(n)) for u in range(n) for v in range(n) if u != v and not A[u][v]}
    return n, deg, lam, mu

def has_k4(G):
    n, A = G
    return any(all(A[x][y] for x, y in itertools.combinations(q, 2)) for q in itertools.combinations(range(n), 4))

# ---------- all graphs on n vertices ----------
def all_graph_classes(n):
    pairs = list(itertools.combinations(range(n), 2))
    perms = list(itertools.permutations(range(n)))
    seen = {}
    for mask in range(1 << len(pairs)):
        E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
        Es = frozenset(E)
        canon = min(tuple(sorted(tuple(sorted((p[u], p[v]))) for (u, v) in Es)) for p in perms)
        if canon not in seen:
            seen[canon] = graph(n, list(canon))
    return list(seen.values())

def main():
    out = []
    say = lambda *a: (print(*a), out.append(" ".join(str(x) for x in a)))
    say("(A) k = 2, C6 against 2C3")
    say("  colour refinement signatures equal:", cr_signature(C6) == cr_signature(TWO_C3))
    say("  direct C^2-equivalence certificate (atomic-type counts):", certifies_Ck_equiv(C6, TWO_C3, 2))
    say("  ABD form, Duplicator wins with 2 pebble pairs:", abd_dup_wins(C6, TWO_C3, 2))
    say("  Hella BP^2_1 as printed, player II wins:", hella_II_wins(C6, TWO_C3, 2))
    say("  Hella-syntax L^2(Q_1) triangle sentence: C6 =", triangle_sentence(C6), " 2C3 =", triangle_sentence(TWO_C3))
    say("  k = 1 control: ABD", abd_dup_wins(C6, TWO_C3, 1), " Hella", hella_II_wins(C6, TWO_C3, 1))
    say("  k = 3 control: ABD", abd_dup_wins(C6, TWO_C3, 3), " Hella", hella_II_wins(C6, TWO_C3, 3))

    say("(B) k = 3, rook 4x4 against Shrikhande")
    R, S = rook4(), shrikhande()
    say("  SRG parameters rook:", srg_params(R), " Shrikhande:", srg_params(S))
    say("  contains K4: rook", has_k4(R), " Shrikhande", has_k4(S))
    say("  Hella-syntax L^3(Q_1) K4 sentence: rook", k4_sentence(R), " Shrikhande", k4_sentence(S))
    say("  direct C^3-equivalence certificate (3-type counts over each pair):", certifies_Ck_equiv(R, S, 3))
    say("  direct C^2-equivalence certificate:", certifies_Ck_equiv(R, S, 2))

    for n in (5, 6):
        say("(C) all graphs on", n, "vertices, k = 2")
        gs = all_graph_classes(n)
        say("  isomorphism types:", len(gs))
        byc = {}
        for g in gs:
            byc.setdefault(cr_signature(g), []).append(g)
        npairs = agree_cr_abd = hella_win = 0
        diff = []
        imp_viol = 0
        for cls in byc.values():
            for g, h in itertools.combinations(cls, 2):
                npairs += 1
                a = abd_dup_wins(g, h, 2)
                hw = hella_II_wins(g, h, 2)
                agree_cr_abd += a
                hella_win += hw
                if hw and not a: imp_viol += 1
                if a != hw: diff.append((g, h))
        say("  non-isomorphic pairs with equal colour refinement:", npairs)
        say("  of these, ABD Duplicator wins (should be all, by C^2 = colour refinement):", agree_cr_abd)
        say("  of these, Hella BP^2_1 player II wins:", hella_win)
        say("  pairs where Hella II wins but ABD Duplicator loses (should be 0):", imp_viol)
        for g, h in diff[:3]:
            say("   example: edges", [(u, v) for u in range(n) for v in range(u+1, n) if g[1][u][v]],
                "vs", [(u, v) for u in range(n) for v in range(u+1, n) if h[1][u][v]],
                " triangle sentence:", triangle_sentence(g), triangle_sentence(h))
    return out

if __name__ == "__main__":
    main()
