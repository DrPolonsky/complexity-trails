"""Audit of A-04 (proofs side): independent adversarial test of the subcube scheme.

Written from notes/a/A-04-hypercube-dp.md alone; no code of the builder is reused.

The procedure sees ONLY an unordered graph on random integer names (Pago's
convention: e0 adjacent to e1). The generator uses coordinates and then forgets them.
From the graph the procedure finds atoms (by degree), pairs (adjacent atoms), gadgets
(gadget vertices touching the same pairs), the base graph, the direction classes
(opposite edges of 4-cycles, closed transitively) and the subcubes (reachability
through a set of direction classes). Then it builds the block points (unions over all
splits, glued by the quarter test of the note) and the entries nu_C (equality join on
the shared cut point, TheUnique over splits). Accept iff nu_V is nonempty.

Checks:
  A  acceptance = parity, on adversarial charges (single twist at every vertex, two
     twists at every pair of vertices for small n, random charges), n = 1..5;
  B  per split: nu_V^(i) is {{}} for even and {} for odd, for EVERY split i;
  C  Lemma A by full expansion (n <= 4): each point represents exactly one parity class
     of transversals, the same through every split, and the two points differ;
  D  quarter-test gluing agrees with full expansion (n <= 4);
  E  invariance: the activated family is closed under random automorphisms of the
     input (cycle flips composed with lifted cube automorphisms), checked object by object;
  F  ablation: drop the equality test (join regardless of the cut point): the read-out
     no longer separates the parities (so the equality test carries the information);
  G  sizes: |tc| of the whole family, the largest |tc| of a single entry, against N.
Run: python3 -I checks/audit_A-04_proofs_adversarial.py
"""
import itertools
import random
import sys

sys.setrecursionlimit(100000)
R = random.Random(704)


# ------------------------------------------------------------ generator (coordinates)
def cfi_graph(n, t):
    """Return (adjacency dict on random int names, hidden maps for the harness)."""
    V = 1 << n
    verts = []
    atom_of = {}
    for x in range(V):
        for j in range(n):
            if not x >> j & 1:
                for c in (0, 1):
                    atom_of[(x, j, c)] = len(verts)
                    verts.append(('atom', x, j, c))
    gad_of = {}
    for v in range(V):
        for X in range(1 << n):
            if bin(X).count('1') % 2 == t[v]:
                gad_of[(v, X)] = len(verts)
                verts.append(('gad', v, X))
    names = list(range(len(verts)))
    R.shuffle(names)
    adj = {names[k]: set() for k in range(len(verts))}

    def link(a, b):
        adj[names[a]].add(names[b])
        adj[names[b]].add(names[a])

    for x in range(V):
        for j in range(n):
            if not x >> j & 1:
                link(atom_of[(x, j, 0)], atom_of[(x, j, 1)])
    for (v, X), k in gad_of.items():
        for j in range(n):
            e = v & ~(1 << j)
            link(k, atom_of[(e, j, (X >> j) & 1)])
    hidden = {'verts': verts, 'names': names, 'atom_of': atom_of}
    return adj, hidden


# ------------------------------------------------------------ the procedure (graph only)
class Scheme:
    def __init__(self, adj, join_mode='equality'):
        self.adj = adj
        self.join_mode = join_mode
        degs = sorted(set(len(s) for s in adj.values()))
        assert len(degs) == 2, degs
        hi = degs[1]
        self.atoms = frozenset(u for u, s in adj.items() if len(s) == hi)
        gv = [u for u in adj if u not in self.atoms]
        # pairs: adjacent atoms
        self.pair_of = {}
        for a in self.atoms:
            for b in adj[a]:
                if b in self.atoms:
                    self.pair_of[a] = frozenset([a, b])
        # gadget vertex -> neighbourhood; gadget = vertices touching the same pairs
        self.nb = {u: frozenset(adj[u]) for u in gv}
        gad = {}
        for u in gv:
            key = frozenset(self.pair_of[a] for a in self.nb[u])
            gad.setdefault(key, []).append(u)
        self.gadgets = {}  # base vertex (frozenset of its pairs) -> tau
        for key, us in gad.items():
            self.gadgets[key] = frozenset(self.nb[u] for u in us)
        self.bverts = list(self.gadgets)
        # base edges = pairs; endpoints = the two gadgets that touch the pair
        self.ends = {}
        for v in self.bverts:
            for p in v:
                self.ends.setdefault(p, []).append(v)
        self.bedges = list(self.ends)
        assert all(len(x) == 2 for x in self.ends.values())
        self.nbr = {v: {} for v in self.bverts}  # v -> {w: pair}
        for p, (v, w) in self.ends.items():
            self.nbr[v][w] = p
            self.nbr[w][v] = p
        # directions: opposite edges of 4-cycles, transitive closure (union-find)
        par = {p: p for p in self.bedges}

        def find(p):
            while par[p] != p:
                par[p] = par[par[p]]
                p = par[p]
            return p

        for v in self.bverts:
            for w1, w2 in itertools.combinations(self.nbr[v], 2):
                for z in self.nbr[w1]:
                    if z != v and z in self.nbr[w2]:
                        # 4-cycle v w1 z w2: edge v-w1 opposite z-w2, v-w2 opposite z-w1
                        for e, f in ((self.nbr[v][w1], self.nbr[z][w2]),
                                     (self.nbr[v][w2], self.nbr[z][w1])):
                            ra, rb = find(e), find(f)
                            if ra != rb:
                                par[ra] = rb
        cls = {}
        for p in self.bedges:
            cls.setdefault(find(p), set()).add(p)
        self.dirs = [frozenset(s) for s in cls.values()]  # each direction = its pair set
        self.dir_of = {p: d for d in self.dirs for p in d}
        self.n = len(self.dirs)
        # subcubes: (vertex set) for each vertex and set of direction classes
        self.sub = {}  # frozenset(vertices) -> frozenset(directions)
        for Dt in itertools.chain.from_iterable(
                itertools.combinations(self.dirs, r) for r in range(self.n + 1)):
            Dset = frozenset(Dt)
            seen = set()
            for v in self.bverts:
                if v in seen:
                    continue
                comp, stack = {v}, [v]
                while stack:
                    x = stack.pop()
                    for y, p in self.nbr[x].items():
                        if self.dir_of[p] in Dset and y not in comp:
                            comp.add(y)
                            stack.append(y)
                seen |= comp
                self.sub[frozenset(comp)] = Dset
        self.PTS = {}      # block (frozenset of pairs) -> frozenset of its 2 points
        self.BLOCK = {}    # point -> block
        self.SPLIT = {}    # (point, split direction) -> split element
        self.PAIR2PT = {}  # frozenset{a, b} of half points -> point of the block
        self.glue_fail = 0

    # ----- subcube helpers
    def halves(self, C, i):
        D = self.sub[C]
        Di = D - {i}
        out = []
        rest = set(C)
        while rest:
            v = next(iter(rest))
            comp, stack = {v}, [v]
            while stack:
                x = stack.pop()
                for y, p in self.nbr[x].items():
                    if self.dir_of[p] in Di and y in C and y not in comp:
                        comp.add(y)
                        stack.append(y)
            out.append(frozenset(comp))
            rest -= comp
        assert len(out) == 2
        return out

    def block(self, S, j):
        return frozenset(p for v in S for w, p in self.nbr[v].items() if self.dir_of[p] == j)

    # ----- block points
    def points(self, S, j):
        B = self.block(S, j)
        if B in self.PTS:
            return self.PTS[B]
        D = self.sub[S]
        if not D:
            (p,) = tuple(B)
            pts = frozenset(p)
            for a in pts:
                self.BLOCK[a] = B
            self.PTS[B] = pts
            return pts
        per = {}
        for i in D:
            H0, H1 = self.halves(S, i)
            A = tuple(self.points(H0, j))
            Bb = tuple(self.points(H1, j))
            a, ab = A
            b, bb = Bb
            per[i] = (frozenset([frozenset([a, b]), frozenset([ab, bb])]),
                      frozenset([frozenset([a, bb]), frozenset([ab, b])]))
        Dl = list(D)

        def cl(X, i, ip):
            out = set()
            for pair in X:
                h, hp = tuple(pair)
                for u in self.SPLIT[(h, ip)]:
                    for w in self.SPLIT[(hp, ip)]:
                        out.add(u | w)
            return frozenset(out)

        # equivalence on all split elements by the quarter test (all pairs of splits)
        elems = [(i, X) for i in Dl for X in per[i]]
        same = {}
        for (i, X), (ip, Y) in itertools.combinations(elems, 2):
            if i == ip:
                continue
            same[(X, Y)] = same[(Y, X)] = (cl(X, i, ip) == cl(Y, ip, i))
        groups = []
        for i, X in elems:
            for g in groups:
                gi, gX = g[0]
                if gi != i and same[(X, gX)]:
                    g.append((i, X))
                    break
                if gi == i and gX != X:
                    continue
            else:
                if not any((i, X) in g for g in groups):
                    groups.append([(i, X)])
        # every group must hold exactly one element per split, all mutually 'same'
        if len(groups) != 2 or any(sorted(i for i, _ in g) != sorted(Dl) for g in groups):
            self.glue_fail += 1
        for g in groups:
            for (i, X), (ip, Y) in itertools.combinations(g, 2):
                if not same[(X, Y)]:
                    self.glue_fail += 1
        pts = []
        for g in groups:
            P = frozenset(X for _, X in g)
            pts.append(P)
            self.BLOCK[P] = B
            for i, X in g:
                self.SPLIT[(P, i)] = X
                for pair in X:
                    self.PAIR2PT[pair] = P
        pts = frozenset(pts)
        self.PTS[B] = pts
        return pts

    # ----- entries
    def build(self):
        self.NU, self.NUI = {}, {}
        order = sorted(self.sub, key=len)
        for C in order:
            D = self.sub[C]
            out_dirs = [j for j in self.dirs if j not in D]
            for j in out_dirs:
                self.points(C, j)
            if not D:
                (v,) = tuple(C)
                self.NU[C] = self.gadgets[v]
                continue
            res = {}
            for i in D:
                C0, C1 = self.halves(C, i)
                L = self.block(C0, i)
                assert L == self.block(C1, i)

                def split(u, Ch):
                    p, rest = None, {}
                    for x in u:
                        Bx = self.BLOCK[x]
                        if Bx == L:
                            p = x
                        else:
                            rest[self.dir_of[next(iter(Bx))]] = x
                    return p, rest

                T0 = [split(u, C0) for u in self.NU[C0]]
                T1 = [split(w, C1) for w in self.NU[C1]]
                out = set()
                for p0, r0 in T0:
                    for p1, r1 in T1:
                        if self.join_mode == 'equality' and p0 != p1:
                            continue
                        out.add(frozenset(self.PAIR2PT[frozenset([r0[j], r1[j]])] for j in r0))
                res[i] = frozenset(out)
            self.NUI[C] = res
            vals = set(res.values())
            assert len(vals) == 1, "TheUnique fails"
            self.NU[C] = vals.pop()
        self.top = self.NU[frozenset(self.bverts)]
        return len(self.top) > 0


def tc(objs, atoms):
    seen, stack = set(), list(objs)
    while stack:
        o = stack.pop()
        if o in seen:
            continue
        seen.add(o)
        if isinstance(o, frozenset):
            stack.extend(o)
    return seen


def expand(P, sch):
    """Full expansion: set of transversals (frozensets of atoms) represented by P,
    through every split separately; returns dict split -> set."""
    if not isinstance(P, frozenset):
        return {None: {frozenset([P])}}
    res = {}
    for X in P:
        i = next(k[1] for k in sch.SPLIT if k[0] == P and sch.SPLIT[k] == X)
        s = set()
        for pair in X:
            h, hp = tuple(pair)
            Eh = set().union(*expand(h, sch).values()) if isinstance(h, frozenset) else {frozenset([h])}
            Ehp = set().union(*expand(hp, sch).values()) if isinstance(hp, frozenset) else {frozenset([hp])}
            for U in Eh:
                for W in Ehp:
                    s.add(U | W)
        res[i] = s
    return res


def main():
    print("audit A-04 (proofs side): adversarial test, graph-only procedure")
    for n in [2, 3, 4, 5, 6, 7]:  # n=1: degrees do not separate atoms (degenerate)
        V = 1 << n
        N = V * (n + V // 2)
        charges = [('zero', [0] * V)]
        for v in range(V):
            t = [0] * V
            t[v] = 1
            charges.append((f'twist@{v}', t))
        if n <= 3:
            for v, w in itertools.combinations(range(V), 2):
                t = [0] * V
                t[v] = t[w] = 1
                charges.append((f'twist@{v},{w}', t))
        for k in range({1: 4, 2: 8, 3: 8, 4: 6, 5: 4, 6: 2, 7: 1}[n]):
            charges.append(('random', [R.randint(0, 1) for _ in range(V)]))
        if n == 6:
            charges = charges[:1] + R.sample(charges[1:V + 1], 6) + charges[-2:]
        if n == 7:
            charges = charges[:1] + R.sample(charges[1:V + 1], 2) + charges[-1:]
        ok = 0
        per_split_ok = True
        glue_fail = 0
        abl = {}
        for name, t in charges:
            adj, hid = cfi_graph(n, t)
            sch = Scheme(adj)
            acc = sch.build()
            par = sum(t) % 2
            ok += (acc == (par == 0))
            want = frozenset([frozenset()]) if par == 0 else frozenset()
            for i, X in sch.NUI[frozenset(sch.bverts)].items():
                if X != want:
                    per_split_ok = False
            glue_fail += sch.glue_fail
            if n <= 4:
                sab = Scheme(adj, join_mode='ignore-cut-point')
                abl.setdefault(par, set()).add(sab.build())
        print(f"n={n} N={N} inputs={len(charges)} correct={ok}/{len(charges)} "
              f"per-split read-out ok={per_split_ok} quarter-test glue failures={glue_fail}")
        if n <= 4:
            print(f"   F ablation (no equality test): read-out by parity {dict((k, sorted(v)) for k, v in abl.items())}")

        # C, D: Lemma A by full expansion on the last scheme
        adj, hid = cfi_graph(n, [R.randint(0, 1) for _ in range(V)])
        sch = Scheme(adj)
        sch.build()
        if n <= 4:
            lemA = True
            for B, pts in sch.PTS.items():
                exps = []
                for P in pts:
                    ex = expand(P, sch)
                    sets = list(ex.values())
                    if any(s != sets[0] for s in sets):
                        lemA = False
                    exps.append(sets[0])
                # the two points: disjoint, together all 2^|B| transversals, each of one parity
                allT = set()
                for combo in itertools.product(*[tuple(p) for p in B]):
                    allT.add(frozenset(combo))
                if exps[0] & exps[1] or (exps[0] | exps[1]) != allT or len(exps[0]) != len(allT) // 2:
                    lemA = False
                # parity homogeneity: two transversals in one point differ in an even number of atoms
                for e in exps:
                    T0 = next(iter(e))
                    if any(len(T - T0) % 2 for T in e):
                        lemA = False
            print(f"   C,D Lemma A by full expansion, all {len(sch.PTS)} blocks: {lemA}")

        # E: invariance of the activated family under automorphisms of the input
        verts, names, atom_of = hid['verts'], hid['names'], hid['atom_of']
        t = None
        # recover the charge from the hidden description (harness only)
        name2v = {names[k]: verts[k] for k in range(len(verts))}
        gadX = {}
        for u, desc in name2v.items():
            if desc[0] == 'gad':
                gadX.setdefault(desc[1], []).append(desc[2])
        t = [bin(gadX[v][0]).count('1') % 2 for v in range(V)]
        v2name = {verts[k]: names[k] for k in range(len(verts))}
        family = tc(list(sch.NU.values()) + list(sch.PTS.values()), sch.atoms)
        inv_ok = True
        trials = {1: 4, 2: 6, 3: 6, 4: 4, 5: 2, 6: 1, 7: 1}[n]
        for _ in range(trials):
            sigma = list(range(n))
            R.shuffle(sigma)
            a = R.randrange(V)

            def pix(x):
                y = 0
                for i in range(n):
                    if x >> i & 1:
                        y |= 1 << sigma[i]
                return y ^ a

            # flip F with boundary t + pi t: start from a path system, then add a random cycle
            target = [t[v] ^ t[[x for x in range(V) if pix(x) == v][0]] for v in range(V)]
            F = set()
            # random cycle-space element: random set of 4-cycles
            for x in range(V):
                for i1, i2 in itertools.combinations(range(n), 2):
                    if not x >> i1 & 1 and not x >> i2 & 1 and R.random() < 0.5:
                        for e in [(x, i1), (x, i2), (x | 1 << i1, i2), (x | 1 << i2, i1)]:
                            F ^= {e}
            # fix boundary: connect odd vertices in pairs along direction-0..n paths to vertex 0
            for v in range(V):
                if target[v]:
                    x = v
                    for i in range(n):
                        if x >> i & 1:
                            F ^= {(x & ~(1 << i), i)}
                            x &= ~(1 << i)

            def on_name(u):
                d = name2v[u]
                if d[0] == 'atom':
                    _, x, j, c = d
                    y = x | 1 << j
                    x2, y2 = pix(x), pix(y)
                    j2 = sigma[j]
                    b2 = min(x2, y2)
                    c2 = c ^ (1 if (b2, j2) in F else 0)
                    return v2name[('atom', b2, j2, c2)]
                raise ValueError

            # check it is an automorphism of the input graph (on gadget neighbourhoods)
            taus = set(sch.gadgets[v] for v in sch.bverts)
            alltau = set().union(*taus)
            memo = {}

            def app(o):
                if not isinstance(o, frozenset):
                    return on_name(o)
                r = memo.get(o)
                if r is None:
                    r = frozenset(app(z) for z in o)
                    memo[o] = r
                return r

            if set(app(nb) for nb in alltau) != alltau:
                print("   harness error: not an automorphism")
                inv_ok = False
                continue
            for o in family:
                if app(o) not in family:
                    inv_ok = False
                    break
        print(f"   E invariance: family of {len(family)} objects closed under {trials} random automorphisms: {inv_ok}")

        # G sizes
        maxent = max(len(tc([x], sch.atoms)) for x in sch.NU.values())
        print(f"   G sizes: |tc(family)|={len(family)} N={N} ratio={len(family)/N:.2f} "
              f"5^n={5**n}; largest |tc(nu_C)|={maxent}; blocks={len(sch.PTS)} (n3^(n-1)={n*3**(n-1) if n else 0}) "
              f"subcubes={len(sch.sub)}")


if __name__ == "__main__":
    main()
