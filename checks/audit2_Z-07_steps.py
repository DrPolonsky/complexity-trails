"""Second audit of Z-07: independent checks of the scout's derived Steps 1-3 and of the
game-level remark, written without reading the scout's code.

No Hall's theorem is used here: Otto's round is solved by enumerating player I's set
and player II's set of the same size; ABD's round by enumerating all bijections.

  OTTO  Otto 1997 (author copy), C^k-game, p. 52: stages (a;a') with a in A^k, a' in A'^k;
        I picks index j and a set in either structure; II a set of the same size in the
        other; I places pebble j in II's set; II answers in I's set; (W) equal atomic types.
  ABD   TCS 410, p. 1670: Spoiler picks pair i; Duplicator a bijection f with f(x_j)=y_j
        for j != i; Spoiler places x_i on a, y_i on f(a); map x -> y must stay a partial
        isomorphism.  Full stages and play from the empty position.
  HELLA Hella 1996, Definition 5.6 with n = 1 (bijection first, then C, D).

Checks on random pairs of small structures (graphs, digraphs, coloured digraphs):
  S1  on full stages, the greatest fixed points of OTTO and ABD coincide (scout Step 1);
  S23 ABD Duplicator wins from the empty position  =>  every k-tuple on each side has an
      OTTO-winning partner (the Corollary 1.34 condition) (scout Steps 2-3);
  R   ABD with k+1 pairs won  =>  HELLA BP^k_1 won  =>  ABD with k pairs won;
      and HELLA BP^1_1 == ABD with 1 pair.
"""
import itertools, random, sys

random.seed(20261207)

def rand_struct(n, kind):
    E = set()
    for u in range(n):
        for v in range(n):
            if u == v: continue
            if kind == 'graph':
                if u < v and random.random() < 0.45:
                    E.add((u, v)); E.add((v, u))
            else:
                if random.random() < 0.35:
                    E.add((u, v))
    U = frozenset(v for v in range(n) if kind == 'coloured' and random.random() < 0.4)
    return (n, frozenset(E), U)

def atp(S, t):
    n, E, U = S
    return (tuple(a == b for a in t for b in t), tuple((a, b) in E for a in t for b in t),
            tuple(a in U for a in t))

def pmap_ok(S, T, pairs):
    d, r = {}, {}
    for a, b in pairs:
        if d.get(a, b) != b or r.get(b, a) != a: return False
        d[a] = b; r[b] = a
    ks = sorted(d)
    return atp(S, tuple(ks)) == atp(T, tuple(d[a] for a in ks))

# ---------- full stages ----------
def full_stages(S, T, k):
    n, m = S[0], T[0]
    return {(s, t) for s in itertools.product(range(n), repeat=k)
            for t in itertools.product(range(m), repeat=k) if atp(S, s) == atp(T, t)}

def otto_gfp(S, T, k):
    n, m = S[0], T[0]
    W = full_stages(S, T, k)
    subsA = [frozenset(c) for r in range(n+1) for c in itertools.combinations(range(n), r)]
    subsB = [frozenset(c) for r in range(m+1) for c in itertools.combinations(range(m), r)]
    bysize_A = {}; bysize_B = {}
    for X in subsA: bysize_A.setdefault(len(X), []).append(X)
    for X in subsB: bysize_B.setdefault(len(X), []).append(X)
    while True:
        bad = set()
        for (s, t) in W:
            for j in range(k):
                good = lambda b, bb: (s[:j]+(b,)+s[j+1:], t[:j]+(bb,)+t[j+1:]) in W
                ok = True
                # I picks X in A; II needs X' in B, |X'|=|X|, every b' in X' has some b in X
                for X in subsA:
                    if not any(all(any(good(b, bb) for b in X) for bb in Y)
                               for Y in bysize_B.get(len(X), [])):
                        ok = False; break
                if ok:
                    for Y in subsB:
                        if not any(all(any(good(b, bb) for bb in Y) for b in X)
                                   for X in bysize_A.get(len(Y), [])):
                            ok = False; break
                if not ok:
                    bad.add((s, t)); break
        if not bad: return W
        W -= bad

def abd_full_gfp(S, T, k):
    n, m = S[0], T[0]
    W = full_stages(S, T, k)
    bij = list(itertools.permutations(range(m))) if n == m else []
    while True:
        bad = set()
        for (s, t) in W:
            for i in range(k):
                ok = False
                for f in bij:
                    if any(f[s[j]] != t[j] for j in range(k) if j != i): continue
                    if all((s[:i]+(a,)+s[i+1:], t[:i]+(f[a],)+t[i+1:]) in W for a in range(n)):
                        ok = True; break
                if not ok:
                    bad.add((s, t)); break
        if not bad: return W
        W -= bad

# ---------- ABD from the empty position (pebbles may be off the board) ----------
def abd_from_empty(S, T, k):
    n, m = S[0], T[0]
    if n != m: return False
    slots = [None] + [(a, b) for a in range(n) for b in range(m)]
    W = {P for P in itertools.product(slots, repeat=k) if pmap_ok(S, T, [x for x in P if x])}
    bij = list(itertools.permutations(range(m)))
    while True:
        bad = set()
        for P in W:
            for i in range(k):
                ok = False
                for f in bij:
                    if any(P[j] is not None and f[P[j][0]] != P[j][1] for j in range(k) if j != i):
                        continue
                    if all(P[:i]+((a, f[a]),)+P[i+1:] in W for a in range(n)):
                        ok = True; break
                if not ok:
                    bad.add(P); break
        if not bad: return tuple([None]*k) in W
        W -= bad

# ---------- Hella BP^k_1 ----------
def hella(S, T, k):
    n, m = S[0], T[0]
    if n != m: return False
    I = set()
    for r in range(k+1):
        for dom in itertools.combinations(range(n), r):
            for img in itertools.permutations(range(m), r):
                p = frozenset(zip(dom, img))
                if pmap_ok(S, T, p): I.add(p)
    bij = list(itertools.permutations(range(m)))
    while True:
        bad = set()
        for p in I:
            pl = sorted(p)
            Cs = [frozenset(c) for r in range(len(pl)+1) for c in itertools.combinations(pl, r)]
            if any(C not in I for C in Cs):
                bad.add(p); continue
            ok = False
            for f in bij:
                if all((C | {(a, f[a])}) in I for a in range(n) for C in Cs
                       if len({x for x, _ in C} | {a}) <= k):
                    ok = True; break
            if not ok: bad.add(p)
        if not bad: return frozenset() in I
        I -= bad

def main():
    out = []
    def say(*a):
        s = " ".join(str(x) for x in a); print(s); out.append(s); sys.stdout.flush()
    # S1 and S23
    stats = {'pairs': 0, 'S1_equal': 0, 'abd_win': 0, 'S23_ok': 0, 'nontrivial': 0}
    cases = []
    for kind in ('graph', 'digraph', 'coloured'):
        for n in (4, 5):
            for _ in range(6):
                A = rand_struct(n, kind)
                # half the time compare with a relabelled copy plus a small perturbation
                perm = list(range(n)); random.shuffle(perm)
                if random.random() < 0.5:
                    B = (n, frozenset((perm[u], perm[v]) for u, v in A[1]), frozenset(perm[u] for u in A[2]))
                else:
                    B = rand_struct(n, kind)
                cases.append((kind, n, A, B))
    # a case of different sizes
    cases.append(('graph', 4, rand_struct(4, 'graph'), rand_struct(5, 'graph')))
    for kind, n, A, B in cases:
        for k in (1, 2):
            Wo = otto_gfp(A, B, k)
            Wa = abd_full_gfp(A, B, k)
            stats['pairs'] += 1
            stats['S1_equal'] += (Wo == Wa)
            if Wo != Wa:
                say('  S1 MISMATCH', kind, n, k)
            full = full_stages(A, B, k)
            if Wo != full and Wo: stats['nontrivial'] += 1
            win = abd_from_empty(A, B, k)
            stats['abd_win'] += win
            lefts = {s for s, _ in Wo}; rights = {t for _, t in Wo}
            cor134 = (lefts == set(itertools.product(range(A[0]), repeat=k)) and
                      rights == set(itertools.product(range(B[0]), repeat=k)))
            if (not win) or cor134: stats['S23_ok'] += 1
            else: say('  S23 VIOLATION', kind, n, k)
    say('S1/S23 on', stats['pairs'], '(structure pair, k) cases, k in {1,2}, sizes 4-5, graphs/digraphs/coloured digraphs, one pair of different sizes')
    say('  S1: Otto full-stage winners == ABD full-stage winners in', stats['S1_equal'], 'of', stats['pairs'])
    say('  cases where the winning set is a nonempty proper subset of atomically equivalent stages:', stats['nontrivial'])
    say('  ABD Duplicator wins from empty position in', stats['abd_win'], 'cases; S23 implication holds in', stats['S23_ok'], 'of', stats['pairs'])
    # k = 3 for S1, a few cases on 4 elements
    c3 = 0; e3 = 0
    for kind in ('graph', 'digraph'):
        for _ in range(3):
            A = rand_struct(4, kind)
            perm = list(range(4)); random.shuffle(perm)
            B = (4, frozenset((perm[u], perm[v]) for u, v in A[1]), A[2]) if random.random() < 0.5 else rand_struct(4, kind)
            c3 += 1; e3 += (otto_gfp(A, B, 3) == abd_full_gfp(A, B, 3))
    say('  S1 at k = 3 (4 elements):', e3, 'of', c3, 'equal')
    # R: game-level remark
    viol1 = viol2 = viol3 = 0; tot = 0
    for kind in ('graph', 'digraph', 'coloured'):
        for _ in range(8):
            A = rand_struct(5, kind)
            perm = list(range(5)); random.shuffle(perm)
            B = (5, frozenset((perm[u], perm[v]) for u, v in A[1]), frozenset(perm[u] for u in A[2])) if random.random() < 0.3 else rand_struct(5, kind)
            tot += 1
            h1, a1 = hella(A, B, 1), abd_from_empty(A, B, 1)
            if h1 != a1: viol1 += 1
            h2, a2, a3 = hella(A, B, 2), abd_from_empty(A, B, 2), abd_from_empty(A, B, 3)
            if a3 and not h2: viol2 += 1
            if h2 and not a2: viol3 += 1
    say('R on', tot, 'random pairs of size 5:')
    say('  HELLA BP^1_1 != ABD(1):', viol1)
    say('  ABD(3) won but HELLA BP^2_1 lost:', viol2)
    say('  HELLA BP^2_1 won but ABD(2) lost:', viol3)
    # C6 vs 2C3 for R
    C6 = (6, frozenset([(i, (i+1) % 6) for i in range(6)] + [((i+1) % 6, i) for i in range(6)]), frozenset())
    T = [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3)]
    C33 = (6, frozenset(T + [(b, a) for a, b in T]), frozenset())
    say('C6 vs 2C3: ABD(2)', abd_from_empty(C6, C33, 2), ' HELLA BP^2_1', hella(C6, C33, 2), ' ABD(3)', abd_from_empty(C6, C33, 3))

if __name__ == '__main__':
    main()
