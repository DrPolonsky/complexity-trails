"""Z-07, scout run 2: independent recheck of the first audit's claims (1) to (3).

Written without reading the auditor's code (only its log). Pure Python 3, no imports
beyond the standard library. Run: python3 -I checks/Z-07_scout_recheck.py

What is implemented, each literally from the text named:
  HELLA  Hella 1996, Definition 5.6 and the game BP^k_n (pp. 9-11), with n = 1:
         II plays ONE bijection f; then I picks C <= dom(p), D <= A, |D| <= 1,
         |C u D| <= k; new position (p|C) u (f|D); I wins if it is not a partial
         isomorphism. Greatest fixed point over partial isomorphisms of size <= k.
  ABD    Atserias-Bulatov-Dawar, TCS 410 (2009) p. 1670: Spoiler picks a pebble pair
         i; Duplicator a bijection f agreeing with the other placed pebbles; Spoiler
         puts x_i on a, y_i on f(a). Positions as partial maps of size <= k; a free
         pair is available when fewer than k pairs are placed.
  OTTO   Otto 1997, the C^k-game (p. 52): all k pebbles placed; I picks an index j
         and a subset of one structure; II a subset of the same size of the other;
         I places pebble j in II's subset; II answers in I's subset. Condition (W):
         equal atomic types. Structures compared by Corollary 1.34 (p. 36): equal
         sets of realized types of k-tuples.
  CERT   A direct sufficient condition for C^k-equivalence, proved in the note:
         for every (k-1)-tuple t the multiset {atp(t,z) : z} depends only on
         atp(t), with the same map in both structures.
  SEM    Hella's Definition 3.2: Q y_1..y_l (psi_1, ..., psi_l) holds at an
         assignment s iff q holds of (A, P_1, ..., P_l), P_i = {c : psi_i true at
         s[y_i := c]}. Each formula binds its own variable (Definition 3.1, p. 5).
"""
import itertools


# ---------------- structures ----------------
class Struct:
    def __init__(self, name, n, unary=None, binary=None):
        self.name = name
        self.n = n
        self.unary = unary or {}      # name -> set of elements
        self.binary = binary or {}    # name -> set of ordered pairs

    def atp(self, t):
        """Atomic type of a tuple: equalities, unary and binary atoms (with loops)."""
        m = len(t)
        eq = tuple(t[i] == t[j] for i in range(m) for j in range(m))
        un = tuple(t[i] in self.unary[u] for u in sorted(self.unary) for i in range(m))
        bi = tuple((t[i], t[j]) in self.binary[r]
                   for r in sorted(self.binary) for i in range(m) for j in range(m))
        return (eq, un, bi)


def undirected(name, n, edges, unary=None):
    e = set()
    for u, v in edges:
        e.add((u, v)); e.add((v, u))
    return Struct(name, n, unary, {'E': e})


def cycle_edges(n, off=0):
    return [(off + i, off + (i + 1) % n) for i in range(n)]


C6 = undirected('C6', 6, cycle_edges(6))
TWO_C3 = undirected('2C3', 6, cycle_edges(3) + cycle_edges(3, 3))

# Otto 1997, Example 2.6 (p. 54): coloured directed 6-cycle against two coloured
# directed triangles 0,1,2 and 3,4,5. green {0,3}, red {1,4}, blue {2,5}.
_col = {'g': {0, 3}, 'r': {1, 4}, 'b': {2, 5}}
OTTO_G = Struct('Otto G', 6, dict(_col), {'E': {(i, (i + 1) % 6) for i in range(6)}})
OTTO_G2 = Struct("Otto G'", 6, dict(_col),
                 {'E': {(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)}})


def rook4():
    V = [(i, j) for i in range(4) for j in range(4)]
    idx = {v: k for k, v in enumerate(V)}
    E = [(idx[a], idx[b]) for a in V for b in V
         if a != b and (a[0] == b[0] or a[1] == b[1])]
    return undirected('rook 4x4', 16, E)


def shrikhande():
    V = [(i, j) for i in range(4) for j in range(4)]
    idx = {v: k for k, v in enumerate(V)}
    S = {(1, 0), (3, 0), (0, 1), (0, 3), (1, 1), (3, 3)}
    E = [(idx[a], idx[b]) for a in V for b in V
         if ((b[0] - a[0]) % 4, (b[1] - a[1]) % 4) in S]
    return undirected('Shrikhande', 16, E)


# ---------------- partial isomorphisms ----------------
def is_partial_iso(A, B, pairs):
    dom, rng = {}, {}
    for a, b in pairs:
        if dom.get(a, b) != b or rng.get(b, a) != a:
            return False
        dom[a] = b; rng[b] = a
    items = sorted(dom.items())
    return A.atp([a for a, _ in items]) == B.atp([b for _, b in items])


def all_positions(A, B, k):
    out = set()
    for r in range(k + 1):
        for dom in itertools.combinations(range(A.n), r):
            for img in itertools.permutations(range(B.n), r):
                p = frozenset(zip(dom, img))
                if is_partial_iso(A, B, p):
                    out.add(p)
    return out


def perfect_matching(n, allowed):
    """allowed[a]: iterable of b. Augmenting paths."""
    match = {}
    def aug(a, seen):
        for b in allowed[a]:
            if b in seen:
                continue
            seen.add(b)
            if b not in match or aug(match[b], seen):
                match[b] = a
                return True
        return False
    return all(aug(a, set()) for a in range(n))


def subsets(xs):
    xs = list(xs)
    for r in range(len(xs) + 1):
        for c in itertools.combinations(xs, r):
            yield c


# ---------------- Hella BP^k_1, literal ----------------
def hella_wins(A, B, k):
    if A.n != B.n:
        return False
    W = all_positions(A, B, k)
    while True:
        bad = []
        for p in W:
            pd = dict(p)
            dom = list(pd)
            Cs = list(subsets(dom))
            # D empty: (p|C) must stay in W
            if any(frozenset((c, pd[c]) for c in C) not in W for C in Cs):
                bad.append(p); continue
            allowed = []
            for d in range(A.n):
                ok = []
                for e in range(B.n):
                    if all(frozenset([(c, pd[c]) for c in C] + [(d, e)]) in W
                           for C in Cs if len(set(C) | {d}) <= k):
                        ok.append(e)
                allowed.append(ok)
            if not perfect_matching(A.n, allowed):
                bad.append(p)
        if not bad:
            return frozenset() in W
        W -= set(bad)


# ---------------- ABD bijective game, literal ----------------
def abd_wins(A, B, k):
    if A.n != B.n:
        return False
    W = all_positions(A, B, k)
    while True:
        bad = []
        for p in W:
            bases = [p] if len(p) < k else []
            bases += [p - {pair} for pair in p]
            for q in bases:
                allowed = [[e for e in range(B.n) if frozenset(q | {(d, e)}) in W]
                           for d in range(A.n)]
                if not perfect_matching(A.n, allowed):
                    bad.append(p); break
        if not bad:
            return frozenset() in W
        W -= set(bad)


# ---------------- Otto's C^k-game on full stages, literal ----------------
def otto_stages(A, B, k):
    W = set()
    TA = {t: A.atp(t) for t in itertools.product(range(A.n), repeat=k)}
    TB = {t: B.atp(t) for t in itertools.product(range(B.n), repeat=k)}
    for s, x in TA.items():
        for t, y in TB.items():
            if x == y:
                W.add((s, t))
    while True:
        bad = []
        for (s, t) in W:
            for j in range(k):
                def good(b, bb):
                    s2 = s[:j] + (b,) + s[j + 1:]
                    t2 = t[:j] + (bb,) + t[j + 1:]
                    return (s2, t2) in W
                G = [[bb for bb in range(B.n) if good(b, bb)] for b in range(A.n)]
                Ginv = [[b for b in range(A.n) if good(b, bb)] for bb in range(B.n)]
                ok = True
                # I proposes S in A: II needs |N(S)| >= |S|; and symmetrically.
                for S in subsets(range(A.n)):
                    if len(set().union(*[set(G[b]) for b in S]) if S else set()) < len(S):
                        ok = False; break
                if ok:
                    for S in subsets(range(B.n)):
                        if len(set().union(*[set(Ginv[bb]) for bb in S]) if S else set()) < len(S):
                            ok = False; break
                if not ok:
                    bad.append((s, t)); break
        if not bad:
            return W
        W -= set(bad)


def otto_equiv(A, B, k):
    W = otto_stages(A, B, k)
    left = {s for s, _ in W}
    right = {t for _, t in W}
    allA = set(itertools.product(range(A.n), repeat=k))
    allB = set(itertools.product(range(B.n), repeat=k))
    # Corollary 1.34 with Theorem 2.2: every k-tuple of each side has a partner.
    return left == allA and right == allB, W


def abd_full_stage_winners(A, B, k):
    """ABD's game restricted to full stages (k-tuples), for comparison with Otto's."""
    W = otto_stages_init(A, B, k)
    while True:
        bad = []
        for (s, t) in W:
            for j in range(k):
                allowed = [[bb for bb in range(B.n)
                            if (s[:j] + (b,) + s[j + 1:], t[:j] + (bb,) + t[j + 1:]) in W]
                           for b in range(A.n)]
                if not perfect_matching(A.n, allowed):
                    bad.append((s, t)); break
        if not bad:
            return W
        W -= set(bad)


def otto_stages_init(A, B, k):
    TB = {}
    for t in itertools.product(range(B.n), repeat=k):
        TB.setdefault(B.atp(t), []).append(t)
    return {(s, t) for s in itertools.product(range(A.n), repeat=k)
            for t in TB.get(A.atp(s), [])}


# ---------------- direct certificate for C^k-equivalence ----------------
def cert(A, B, k):
    def table(S):
        m = {}
        for t in itertools.product(range(S.n), repeat=k - 1):
            ms = tuple(sorted(map(repr, (S.atp(t + (z,)) for z in range(S.n)))))
            key = S.atp(t)
            if m.setdefault(key, ms) != ms:
                return None
        return m
    ta, tb = table(A), table(B)
    return ta is not None and tb is not None and ta == tb


# ---------------- Hella's semantics (Definition 3.2) ----------------
def holds(S, f, s):
    op = f[0]
    if op == 'E':
        return (s[f[1]], s[f[2]]) in S.binary['E']
    if op == 'not':
        return not holds(S, f[1], s)
    if op == 'and':
        return all(holds(S, g, s) for g in f[1:])
    if op == 'exists':
        return any(holds(S, f[2], {**s, f[1]: c}) for c in range(S.n))
    if op == 'Q':      # ('Q', pred, [(var_i, psi_i), ...])
        Ps = [frozenset(c for c in range(S.n) if holds(S, psi, {**s, v: c}))
              for v, psi in f[2]]
        return f[1](S.n, Ps)
    raise ValueError(op)


def variables(f):
    op = f[0]
    if op == 'E':
        return {f[1], f[2]}
    if op == 'not':
        return variables(f[1])
    if op == 'and':
        return set().union(*map(variables, f[1:]))
    if op == 'exists':
        return {f[1]} | variables(f[2])
    if op == 'Q':
        return set().union(*[{v} | variables(p) for v, p in f[2]])


def meets(n, Ps):          # q = {(A, P1, P2) : P1 n P2 != empty}, type (1,1)
    return bool(Ps[0] & Ps[1])


# triangle, undirected: Ex Ey (E(x,y) & Q x,y (E(x,y), E(x,y)))
TRI = ('exists', 'x', ('exists', 'y', ('and', ('E', 'x', 'y'),
       ('Q', meets, [('x', ('E', 'x', 'y')), ('y', ('E', 'x', 'y'))]))))
# directed triangle a->b->c->a: Ex Ey (E(x,y) & Q x,y (E(y,x), E(y,x)))
DTRI = ('exists', 'x', ('exists', 'y', ('and', ('E', 'x', 'y'),
        ('Q', meets, [('x', ('E', 'y', 'x')), ('y', ('E', 'y', 'x'))]))))
# K4: Ex1x2x3 (triangle & Q x1,x2 (E(x1,x2) & E(x1,x3), E(x2,x1)))
K4 = ('exists', 'x1', ('exists', 'x2', ('exists', 'x3', ('and',
      ('E', 'x1', 'x2'), ('E', 'x1', 'x3'), ('E', 'x2', 'x3'),
      ('Q', meets, [('x1', ('and', ('E', 'x1', 'x2'), ('E', 'x1', 'x3'))),
                    ('x2', ('E', 'x2', 'x1'))])))))


def has_triangle(S, directed=False):
    E = S.binary['E']
    for a, b, c in itertools.permutations(range(S.n), 3):
        if (a, b) in E and (b, c) in E and (c, a) in E:
            return True
    return False


def has_k4(S):
    E = S.binary['E']
    return any(all((u, v) in E for u, v in itertools.combinations(q, 2))
               for q in itertools.combinations(range(S.n), 4))


def main():
    print('Z-07 scout recheck')
    print('(1)+(2) k = 2: C6 against 2C3')
    for k in (1, 2, 3):
        print('  k=%d  Hella BP^k_1 II wins: %s   ABD Duplicator wins: %s   certificate C^k: %s'
              % (k, hella_wins(C6, TWO_C3, k), abd_wins(C6, TWO_C3, k),
                 cert(C6, TWO_C3, k) if k >= 2 else 'n/a'))
    perm = [3, 0, 5, 1, 4, 2]
    C6b = undirected('C6 relabelled', 6, [(perm[u], perm[v]) for u, v in cycle_edges(6)])
    print('  control, C6 against a relabelled C6: Hella k=2 %s, k=3 %s; ABD k=2 %s, k=3 %s'
          % (hella_wins(C6, C6b, 2), hella_wins(C6, C6b, 3),
             abd_wins(C6, C6b, 2), abd_wins(C6, C6b, 3)))
    eq, W = otto_equiv(C6, TWO_C3, 2)
    print('  Otto C^2-game (Thm 2.2 + Cor 1.34) says C^2-equivalent: %s' % eq)
    Wabd = abd_full_stage_winners(C6, TWO_C3, 2)
    print('  full stages: Otto winners == ABD winners: %s  (%d stages)' % (W == Wabd, len(W)))
    print('  triangle sentence TRI: variables %s; C6 %s, 2C3 %s; direct triangle test C6 %s, 2C3 %s'
          % (sorted(variables(TRI)), holds(C6, TRI, {}), holds(TWO_C3, TRI, {}),
             has_triangle(C6), has_triangle(TWO_C3)))
    print('(1b) k = 2: Otto Example 2.6, coloured directed G against G\'')
    print('  Hella BP^2_1 II wins: %s   ABD Duplicator wins: %s   certificate C^2: %s'
          % (hella_wins(OTTO_G, OTTO_G2, 2), abd_wins(OTTO_G, OTTO_G2, 2),
             cert(OTTO_G, OTTO_G2, 2)))
    eq, W = otto_equiv(OTTO_G, OTTO_G2, 2)
    print('  Otto C^2-game says C^2-equivalent: %s' % eq)
    print('  directed-triangle sentence DTRI: variables %s; G %s, G\' %s; direct test G %s, G\' %s'
          % (sorted(variables(DTRI)), holds(OTTO_G, DTRI, {}), holds(OTTO_G2, DTRI, {}),
             has_triangle(OTTO_G), has_triangle(OTTO_G2)))
    print('(3) k = 3: rook 4x4 against Shrikhande')
    R, Sh = rook4(), shrikhande()
    deg = lambda S: sorted({sum((a, b) in S.binary['E'] for b in range(S.n)) for a in range(S.n)})
    print('  degrees: rook %s, Shrikhande %s' % (deg(R), deg(Sh)))
    print('  certificate C^3: %s   certificate C^2: %s' % (cert(R, Sh, 3), cert(R, Sh, 2)))
    print('  K4 sentence: variables %s; rook %s, Shrikhande %s; direct K4 test rook %s, Shrikhande %s'
          % (sorted(variables(K4)), holds(R, K4, {}), holds(Sh, K4, {}), has_k4(R), has_k4(Sh)))


if __name__ == '__main__':
    main()
