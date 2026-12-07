"""A-04: dynamic programming over subcubes for the CFI query over Q_n.

Builds, for the CFI graph over the hypercube Q_n, the objects of the scheme in
notes/a/A-04-hypercube-dp.md, as nested Python frozensets over atoms.

Atoms. An edge of Q_n is (b, j): the pair {b, b ^ (1<<j)} with bit j of b equal to 0.
Its two atoms are ('a', b, j, 0) and ('a', b, j, 1). The program below uses atoms only
as opaque tokens: it never reads the last field, except when the input is generated.

Input. For each vertex v, the gadget tau_v: the set of neighbourhoods of the gadget
vertices present, each a frozenset of n atoms (one per edge at v).

Objects.
  PT[(b, D, j)]  : the 2-set of points of the torsor of the edge set E_j(S),
                   S the subcube with base b (bits in D and bit j cleared), free set D.
                   A point is a union over split directions i in D of contracted
                   products of the points of the two halves (glued by the quarter test).
  NU[(b, D)]     : the entry of subcube C=(b,D): a set of tuples, a tuple being a
                   frozenset with one point of PT[(b_j, D, j)] for each j not in D.
                   Leaves NU[(v, 0)] = tau_v. Combination along a split i: join the two
                   halves on their common cut point and contract the other components.
  Read-out       : NU[(0, full)] is {frozenset()} (accept: even) or frozenset() (odd).

Checks (each prints a line; the log records them):
  1. correctness: read-out equals the parity of the charge, all charges for n<=3,
     random charges for n>=4;
  2. TheUnique: the join gives the same set for every split direction;
  3. gluing: the quarter test matches each split element of a point with exactly one
     split element of every other split;
  4. equivariance: for random flips F and random automorphisms pi of Q_n, the program run
     on the image input yields the image of every object (choicelessness test);
  5. counts: distinct objects in the transitive closure, against N = 2^n (n + 2^(n-1));
  6. flip orbits: NU[C] is moved by the flip of edge e iff e lies in the boundary of C;
  7. Pago 2023 Def 17 condition (1) on the points of PT (CFI-symmetry);
  8. Lemma B of the note: NU[C] is the set of all tuples of the right value;
  9. Proposition 3.1 of the note (n <= 4): 4-cycles restricted to every cut have rank
     |L| (d < n) or |L| - 1 (d = n) over F_2.

Run: python3 -I checks/A-04_hypercube_dp.py > checks/A-04_hypercube_dp.log
Plain Python, no numpy. Deterministic seed.
"""
import itertools
import random
import sys

sys.setrecursionlimit(100000)
random.seed(20261207)


def bits(m):
    return [i for i in range(m.bit_length()) if m >> i & 1]


def atom(b, j, c):
    return ('a', b, j, c)


def edge_of(x, j):
    return (x & ~(1 << j), j)


# ---------------------------------------------------------------- input
def gadgets_from_charge(n, t):
    """tau_v for charge t (dict v -> 0/1): neighbourhoods of gadget vertices present."""
    G = {}
    for v in range(1 << n):
        S = set()
        for X in range(1 << n):  # X: subset of directions = edges at v with label 1
            if bin(X).count('1') % 2 == t[v]:
                nb = frozenset(atom(*edge_of(v, j), (X >> j) & 1) for j in range(n))
                S.add(nb)
        G[v] = frozenset(S)
    return G


# ---------------------------------------------------------------- edge torsors
def build_PT(n):
    """PT[(b, D, j)] -> frozenset of its two points. Also SPLIT, KEY, PAIR2PT, stats."""
    PT, KEY, PAIR2PT = {}, {}, {}
    SPLIT = {}  # (point, i) -> split-i element of that point
    glue_ok = True
    full = (1 << n) - 1
    for d in range(0, n):
        for D in range(1 << n):
            if bin(D).count('1') != d:
                continue
            for j in range(n):
                if D >> j & 1:
                    continue
                for b in range(1 << n):
                    if b & D or b >> j & 1:
                        continue
                    key = (b, D, j)
                    if d == 0:
                        pts = frozenset([atom(b, j, 0), atom(b, j, 1)])
                        PT[key] = pts
                        for p in pts:
                            KEY[p] = key
                        continue
                    # split elements for each i in D: the two perfect matchings
                    per_split = {}
                    for i in bits(D):
                        h0 = PT[(b, D & ~(1 << i), j)]
                        h1 = PT[(b | (1 << i), D & ~(1 << i), j)]
                        a, at = tuple(h0)
                        c, ct = tuple(h1)
                        m1 = frozenset([frozenset([a, c]), frozenset([at, ct])])
                        m2 = frozenset([frozenset([a, ct]), frozenset([at, c])])
                        per_split[i] = (m1, m2)  # an unordered pair; order irrelevant

                    def cl(X, i, ip):
                        # class of split-i element X, read through the quarters of split ip
                        out = set()
                        for pair in X:
                            h, hp = tuple(pair)
                            for u in SPLIT[(h, ip)]:
                                for w in SPLIT[(hp, ip)]:
                                    out.add(u | w)
                        return frozenset(out)

                    Ds = bits(D)
                    i0 = Ds[0]
                    points = []
                    for X0 in per_split[i0]:
                        members = {i0: X0}
                        for ip in Ds[1:]:
                            c0 = cl(X0, i0, ip)
                            match = [Y for Y in per_split[ip] if cl(Y, ip, i0) == c0]
                            if len(match) != 1:
                                glue_ok = False
                            members[ip] = match[0]
                        P = frozenset(members.values())
                        points.append((P, members))
                    # consistency: every pair of splits agrees (not only against i0)
                    for P, members in points:
                        for i1, i2 in itertools.combinations(Ds, 2):
                            if cl(members[i1], i1, i2) != cl(members[i2], i2, i1):
                                glue_ok = False
                    PT[key] = frozenset(P for P, _ in points)
                    for P, members in points:
                        KEY[P] = key
                        for i, X in members.items():
                            SPLIT[(P, i)] = X
                            for pair in X:
                                PAIR2PT[pair] = P
    return PT, KEY, PAIR2PT, SPLIT, glue_ok


# ---------------------------------------------------------------- the table
def build_NU(n, G, PT, KEY, PAIR2PT):
    NU = {}
    unique_ok = True
    full = (1 << n) - 1
    for d in range(0, n + 1):
        for D in range(1 << n):
            if bin(D).count('1') != d:
                continue
            for b in range(1 << n):
                if b & D:
                    continue
                if d == 0:
                    NU[(b, 0)] = G[b]
                    continue
                results = set()
                for i in bits(D):
                    C0 = (b, D & ~(1 << i))
                    C1 = (b | (1 << i), D & ~(1 << i))
                    cutkey = (b, D & ~(1 << i), i)

                    def split_tuple(u):
                        p, rest = None, {}
                        for x in u:
                            k = KEY[x]
                            if k == cutkey:
                                p = x
                            else:
                                rest[k[2]] = x  # direction j -> point
                        return p, rest

                    by_p0, by_p1 = {}, {}
                    for u in NU[C0]:
                        p, rest = split_tuple(u)
                        by_p0.setdefault(p, []).append(rest)
                    for w in NU[C1]:
                        p, rest = split_tuple(w)
                        by_p1.setdefault(p, []).append(rest)
                    out = set()
                    for p in by_p0:
                        for r0 in by_p0[p]:
                            for r1 in by_p1.get(p, []):
                                q = frozenset(PAIR2PT[frozenset([r0[j], r1[j]])] for j in r0)
                                out.add(q)
                    results.add(frozenset(out))
                if len(results) != 1:
                    unique_ok = False
                NU[(b, D)] = next(iter(results))
    return NU, unique_ok


def run(n, G):
    PT, KEY, PAIR2PT, SPLIT, glue_ok = build_PT(n)
    NU, unique_ok = build_NU(n, G, PT, KEY, PAIR2PT)
    top = NU[(0, (1 << n) - 1)]
    return PT, NU, glue_ok, unique_ok, top


# ---------------------------------------------------------------- automorphisms
def make_alpha(n, F, sigma, a):
    """alpha = flip F after canonical lift of pi: x -> sigma(x) xor a."""
    def pix(x):
        y = 0
        for i in range(n):
            if x >> i & 1:
                y |= 1 << sigma[i]
        return y ^ a

    def on_atom(at):
        _, b, j, c = at
        x, y = b, b | (1 << j)
        x2, y2 = pix(x), pix(y)
        j2 = sigma[j]
        b2 = min(x2, y2)
        return atom(b2, j2, c ^ F.get((b2, j2), 0))

    memo = {}

    def apply(o):
        if isinstance(o, tuple):
            return on_atom(o)
        r = memo.get(o)
        if r is None:
            r = frozenset(apply(z) for z in o)
            memo[o] = r
        return r

    def on_cube(b, D):
        D2 = 0
        for i in bits(D):
            D2 |= 1 << sigma[i]
        return (pix(b) & ~D2, D2)

    return apply, pix, on_cube


def tc_count(objs):
    seen = set()
    stack = list(objs)
    while stack:
        o = stack.pop()
        if o in seen:
            continue
        seen.add(o)
        if isinstance(o, frozenset):
            stack.extend(o)
    return len(seen)


def main():
    print("A-04 hypercube DP check")
    for n in [2, 3, 4, 5, 6, 7]:
        V = 1 << n
        N = V * (n + V // 2)
        if n <= 3:
            charges = [dict((v, (T >> v) & 1) for v in range(V)) for T in range(1 << V)]
        else:
            charges = [dict((v, random.randint(0, 1)) for v in range(V)) for _ in range({4: 12, 5: 4}.get(n, 2))]
            for k, t in enumerate(charges):  # force both parities to occur
                if sum(t.values()) % 2 != k % 2:
                    t[0] ^= 1
        correct = 0
        glue_all = unique_all = True
        tops = {}
        PT = NU = None
        for t in charges:
            G = gadgets_from_charge(n, t)
            PT, NU, glue_ok, unique_ok, top = run(n, G)
            par = sum(t.values()) % 2
            accept = (len(top) > 0)
            correct += (accept == (par == 0))
            glue_all &= glue_ok
            unique_all &= unique_ok
            tops.setdefault(par, set()).add(top)
        print(f"n={n} |V|={V} N={N} charges={len(charges)} correct={correct}/{len(charges)} "
              f"gluing_ok={glue_all} TheUnique_ok={unique_all} "
              f"top_objects_by_parity={ {k: sorted(len(x) for x in v) for k, v in tops.items()} }")

        # counts on the last input
        allobjs = list(NU.values()) + list(PT.values())
        n_sub = len(NU)
        n_ptkeys = len(PT)
        n_tuples = sum(len(x) for k, x in NU.items() if k[1] != 0)
        n_tc = tc_count(allobjs)
        print(f"   subcubes={n_sub} (3^n={3**n}) edge-torsor keys={n_ptkeys} (n*3^(n-1)={n*3**(n-1)}) "
              f"non-leaf tuples={n_tuples} ((5^n-4^n-1)/2 + [top even] = {(5**n - 4**n - 1)//2} + {len(NU[(0, V - 1)])}) "
              f"|tc(all objects)|={n_tc}  |tc|/N={n_tc/N:.2f}")

        # equivariance under random automorphisms of the full CFI structure
        trials = 6 if n <= 4 else (2 if n == 5 else 1)
        eq_ok = True
        for _ in range(trials):
            t = dict((v, random.randint(0, 1)) for v in range(V))
            G = gadgets_from_charge(n, t)
            PT1, NU1, _, _, _ = run(n, G)
            sigma = list(range(n))
            random.shuffle(sigma)
            a = random.randrange(V)
            F = {}
            for b in range(V):
                for j in range(n):
                    if not b >> j & 1 and random.random() < 0.5:
                        F[(b, j)] = 1
            apply, pix, on_cube = make_alpha(n, F, sigma, a)
            G2 = {}
            for v in range(V):
                G2[pix(v)] = apply(G[v])
            PT2, NU2, _, _, _ = run(n, G2)
            for (b, D), obj in NU1.items():
                if NU2[on_cube(b, D)] != apply(obj):
                    eq_ok = False
            for (b, D, j), pts in PT1.items():
                bb, DD = on_cube(b, D | (1 << j))  # image of the (d+1)-cube with free j
                jj = sigma[j]
                key2 = (bb & ~(1 << jj), DD & ~(1 << jj), jj)
                if PT2[key2] != apply(pts):
                    eq_ok = False
        print(f"   equivariance under {trials} random (flip, cube automorphism) pairs: {eq_ok}")

        # flip orbits of entries: single-edge flips
        t = dict((v, random.randint(0, 1)) for v in range(V))
        G = gadgets_from_charge(n, t)
        PT1, NU1, _, _, _ = run(n, G)
        orb_ok = True
        edges = [(b, j) for b in range(V) for j in range(n) if not b >> j & 1]
        sample_edges = edges if n <= 3 else random.sample(edges, 6)
        for e in sample_edges:
            apply, _, _ = make_alpha(n, {e: 1}, list(range(n)), 0)
            for (b, D), obj in NU1.items():
                Cv = set(b | s for s in range(1 << n) if s & ~D == 0)
                x, y = e[0], e[0] | (1 << e[1])
                in_boundary = (x in Cv) != (y in Cv)
                moved = apply(obj) != obj
                if moved != in_boundary:
                    orb_ok = False
        print(f"   single-edge flips move NU[C] iff the edge is in the boundary of C "
              f"({len(sample_edges)} edges, all subcubes): {orb_ok}")

        # 7. CFI-symmetry condition (1) of Pago 2023 Def 17 on the points of PT.
        # Elements of a point (one split element per direction i) lie in distinct flip
        # classes (different half structure), so its components are singletons. Condition
        # (1): a flip fixes the point iff an even number of components move.
        viol = {}
        for (b, D, j), pts in PT1.items():
            d = bin(D).count('1')
            if d == 0:
                continue
            e = (b, j)  # an edge of E_j(S)
            apply, _, _ = make_alpha(n, {e: 1}, list(range(n)), 0)
            for P in pts:
                moved_P = apply(P) != P
                moved_comp = sum(1 for X in P if apply(X) != X)
                ok = (not moved_P) == (moved_comp % 2 == 0)
                viol.setdefault(d, [0, 0])
                viol[d][0] += 1
                viol[d][1] += (not ok)
        print(f"   Pago Def 17 (1) on edge-torsor points, by dimension d: "
              f"{ {d: f'{v[1]} of {v[0]} violate' for d, v in sorted(viol.items())} }")

        # 8. Lemma B, checked directly with a reference labelling (proof device only):
        # NU[C] is the set of ALL tuples (one point per outside direction) whose values
        # sum to sum_{v in C} t(v); value of a point = parity of the 1-atoms it represents.
        valmemo = {}

        def val(x):
            if isinstance(x, tuple):
                return x[3]
            r = valmemo.get(x)
            if r is None:
                X = next(iter(x))          # a split element
                pair = next(iter(X))       # one of its two pairs
                r = sum(val(y) for y in pair) % 2
                valmemo[x] = r
            return r

        lemB = True
        for (b, D), obj in NU1.items():
            Cv = [b | s for s in range(1 << n) if s & ~D == 0]
            target = sum(t[v] for v in Cv) % 2
            outs = [j for j in range(n) if not D >> j & 1]
            blocks = [PT1[((b & ~(1 << j)), D, j)] for j in outs]
            expect = set()
            for choice in itertools.product(*[tuple(bl) for bl in blocks]):
                if sum(val(q) for q in choice) % 2 == target:
                    expect.add(frozenset(choice))
            if set(obj) != expect:
                lemB = False
        print(f"   Lemma B (entry = all tuples of the right value), all {len(NU1)} subcubes: {lemB}")

        # 9. Proposition 3.1: rank over F_2 of the restrictions of all 4-cycles to the
        # cut L = E_i(C^0) of the split of each subcube C along each i (n <= 4 only).
        if n <= 4:
            fourcycles = []
            for x in range(V):
                for i1 in range(n):
                    for i2 in range(i1 + 1, n):
                        if x >> i1 & 1 or x >> i2 & 1:
                            continue
                        fourcycles.append({edge_of(x, i1), edge_of(x, i2),
                                           edge_of(x | (1 << i1), i2), edge_of(x | (1 << i2), i1)})

            def rank(vecs):
                rows, r = [v for v in vecs if v], 0
                piv = {}
                for v in rows:
                    for p_ in sorted(piv, reverse=True):  # descending: complete reduction
                        if v >> p_ & 1:
                            v ^= piv[p_]
                    if v:
                        piv[v.bit_length() - 1] = v
                        r += 1
                return r

            prop_ok = True
            worst = {}
            for D in range(1, 1 << n):
                d = bin(D).count('1')
                if d < 2:
                    continue
                for b in range(V):
                    if b & D:
                        continue
                    for i in bits(D):
                        L = [edge_of(b | s, i) for s in range(1 << n) if s & ~(D & ~(1 << i)) == 0]
                        idx = {e: k for k, e in enumerate(L)}
                        vecs = []
                        for cyc in fourcycles:
                            v_ = 0
                            for e in cyc:
                                if e in idx:
                                    v_ |= 1 << idx[e]
                            vecs.append(v_)
                        rk = rank(vecs)
                        need = len(L) if d < n else len(L) - 1
                        if rk < need:
                            prop_ok = False
                        worst[d] = (len(L), rk)
            print(f"   Prop 3.1: rank of 4-cycles restricted to each cut >= |L| (d<n) or |L|-1 (d=n): "
                  f"{prop_ok}; (|L|, rank) by d: {worst}")


if __name__ == "__main__":
    main()
