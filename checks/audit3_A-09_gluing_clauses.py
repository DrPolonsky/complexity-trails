# Third audit of A-09: the generalized lemmas of notes/a/A-09-which-base-graphs.md §2.2,
# checked clause by clause.
#
# Points are built FROM THE DEFINITION (Lemma A*: pt_beta(l) = {x_sigma(l) : sigma in
# Sigma(beta)}, by recursion over labellings), not by the gluing. Values are the parities of
# the labellings. Then, for every block and every ordered pair sigma != tau of its splits:
#   commuting (block level, note §2); pieces (R1)-(R3); (sp*);
#   (g1a) R(X,tau) = T_{val X}(sigma,tau);  (g1b) every element a k-set, k = #pieces in {3,4};
#   (g1c) |T_0| = |T_1| = 2^(k-1);  (g1d) T_0, T_1 disjoint;
#   (g2)  R(X,tau) = R(Y,sigma) iff val X = val Y   (all X in Sp(sigma), Y in Sp(tau)).
# R uses BGS semantics: sp(h,rho) = TheUnique{Y in h : split(Y) = rho}, which is the empty
# set when no element has that split; a ref set is then empty.
# Per block: (a1) two points, disjoint, equal iff same parity (random labellings);
# (a2) support; (a3) split elements distinct across splits; (g3) the classes of the
# transitive closure of ~ are exactly the two points; C*: the construction of the first
# audit's engine (build_points) returns the same 2-set.
# Examples that satisfy the hypotheses, and examples built to fail one at a time:
#   commuting fails (pairwise): nested pairs of the full cycle (C_6 x K_2), T1;
#   (A4) fails: T1 (sparse P_4 x K_2);
#   (A2) fails: C_4 with arcs and direction labels, times K_2;
#   (A1) fails (not used by G*): C_4 with two equal labels at one vertex.
#
# Run: python3 -I -u checks/audit3_A-09_gluing_clauses.py > checks/audit3_A-09_gluing_clauses.log
import importlib.util, itertools, os, random, sys, time
from collections import defaultdict

here = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("eng", os.path.join(here, "audit_A-09_independent.py"))
eng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(eng)
fs = frozenset
rng = random.Random(7)


class Undefined(Exception):
    pass


class Checker:
    def __init__(self, S):
        self.S = S
        self.blocks = S.blocks
        self.SigB = S.SigB
        self.memo = {}
        self.val = {}
        self.Ptm = {}
        self.suppm = {}
        self.a1_fail = 0
        self.h2_fail = set()

    def pt(self, b, ones):
        key = (b, ones)
        if key in self.memo:
            return self.memo[key]
        if len(b) == 1:
            (e,) = tuple(b)
            r = ('atom', e, 1 if e in ones else 0)
        else:
            if b not in self.blocks:
                self.h2_fail.add(b)
                raise Undefined('half is not a block')
            if not self.SigB[b]:
                raise Undefined('block without split')
            el = set()
            for sp in self.SigB[b]:
                h0, h1 = tuple(sp)
                a = self.pt(h0, ones & h0); c = self.pt(h1, ones & h1)
                abar = self.other(h0, a); cbar = self.other(h1, c)
                el.add(fs([fs([a, c]), fs([abar, cbar])]))
            r = fs(el)
        par = len(ones) % 2
        if r in self.val and self.val[r] != par:
            self.a1_fail += 1
        self.val[r] = par
        self.memo[key] = r
        return r

    def Pt(self, h):
        if h not in self.Ptm:
            e0 = min(h, key=lambda e: sorted(map(repr, e)))
            P = fs([self.pt(h, fs()), self.pt(h, fs([e0]))])
            if len(P) != 2:
                self.a1_fail += 1
                raise Undefined('one point only')
            self.Ptm[h] = P
        return self.Ptm[h]

    def other(self, h, a):
        P = self.Pt(h)
        if a not in P:
            raise Undefined('point not in Pt')
        (o,) = tuple(P - {a})
        return o

    def supp(self, y):
        if isinstance(y, tuple):
            return fs([y[1]])
        if y not in self.suppm:
            s = set()
            for z in y:
                s |= self.supp(z)
            self.suppm[y] = fs(s)
        return self.suppm[y]

    def split_of(self, X):
        return fs(self.supp(a) for pair in X for a in pair)

    def ref(self, h, tau):
        H = self.supp(h)
        if any(H <= r for r in tau):
            return [fs([h])]
        rho = fs(H & r for r in tau)
        cand = [Y for Y in h if self.split_of(Y) == rho]
        if len(cand) != 1:
            return []          # TheUnique of a non-singleton is the empty set
        return list(cand[0])

    def R(self, X, tau):
        out = set()
        for pair in X:
            h, h2 = tuple(pair)
            for U in self.ref(h, tau):
                for W in self.ref(h2, tau):
                    out.add(U | W)
        return fs(out)

    def T(self, pieces, v):
        Ps = [list(self.Pt(p)) for p in pieces]
        return fs(fs(ch) for ch in itertools.product(*Ps) if sum(self.val[q] for q in ch) % 2 == v)


def check(name, S, construction=True, max_pairs=None):
    t0 = time.time()
    ax = eng.check_axioms(S)
    C = Checker(S)
    st = defaultdict(int)
    big = [b for b in C.blocks if len(b) >= 2]
    for b in big:
        try:
            P = C.Pt(b)
        except Undefined as ex:
            st['blocks: points undefined (' + str(ex) + ')'] += 1
            continue
        p0, p1 = sorted(P, key=lambda p: C.val[p])
        ok = (C.val[p0], C.val[p1]) == (0, 1) and not (p0 & p1)
        for _ in range(3):
            ones = fs(e for e in b if rng.random() < 0.5)
            try:
                q = C.pt(b, ones)
            except Undefined:
                ok = False; break
            if q != (p1 if len(ones) % 2 else p0):
                ok = False
        st['(a1) ok'] += ok; st['(a1) fails'] += (not ok)
        st['(a2) ok'] += (C.supp(p0) == b and C.supp(p1) == b)
        sp_of = defaultdict(set)
        for p in P:
            for X in p:
                sp_of[C.split_of(X)].add(X)
        st['(a3) ok'] += (set(sp_of) == set(C.SigB[b]) and all(len(v) == 2 for v in sp_of.values()))
        # pairs
        sps = list(C.SigB[b])
        pairs = list(itertools.permutations(sps, 2))
        if max_pairs and len(pairs) > max_pairs:
            pairs = rng.sample(pairs, max_pairs)
        rel = []
        for sg, tu in pairs:
            comm = eng.commute(S, sg, tu)
            pieces = [h & r for h in sg for r in tu if h & r]
            k = len(pieces)
            tag = 'commuting' if comm else 'non-commuting'
            st[f'{tag} pairs'] += 1
            if comm:
                st[f'commuting, k={k}'] += 1
                # (R1)-(R3)
                r3 = all(p in C.blocks for p in pieces) and len(set(pieces)) == k
                st['(R3) pieces are distinct blocks: ok'] += r3
                st['(R2) pieces symmetric: ok'] += (set(pieces) == {r & h for r in tu for h in sg if r & h})
            Xs = [X for X in sp_of[sg]]
            Ys = [Y for Y in sp_of[tu]]
            Tdef = all(len(p) == 1 or p in C.blocks for p in pieces)
            if Tdef:
                try:
                    T0 = C.T(pieces, 0); T1 = C.T(pieces, 1)
                except Undefined:
                    Tdef = False
            g1 = Tdef
            for X in Xs:
                a, c = tuple(next(iter(X)))
                vX = (C.val[a] + C.val[c]) % 2
                RX = C.R(X, tu)
                if not Tdef or RX != (T1 if vX else T0):
                    g1 = False
                if Tdef and not all(len(u) == k for u in RX):
                    g1 = False
            if Tdef and not (len(T0) == len(T1) == 2 ** (k - 1) and not (T0 & T1)):
                g1 = False
            g2 = True
            for X in Xs:
                a, c = tuple(next(iter(X))); vX = (C.val[a] + C.val[c]) % 2
                for Y in Ys:
                    a2, c2 = tuple(next(iter(Y))); vY = (C.val[a2] + C.val[c2]) % 2
                    if (C.R(X, tu) == C.R(Y, sg)) != (vX == vY):
                        g2 = False
                    if comm and C.R(X, tu) == C.R(Y, sg):
                        rel.append((X, Y))
            st[f'{tag}: (g1) holds'] += g1
            st[f'{tag}: (g2) holds'] += g2
        # (g3): transitive closure of ~ over commuting pairs
        allX = [X for v in sp_of.values() for X in v]
        par = {X: X for X in allX}

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        for X, Y in rel:
            par[find(X)] = find(Y)
        cls = defaultdict(set)
        for X in allX:
            cls[find(X)].add(X)
        g3 = {fs(c) for c in cls.values()} == set(P)
        st['(g3) classes = the two points'] += g3
        st['(g3) fails'] += (not g3)
        st['(A4) holds at this block'] += (len(sps) < 2 or S.comm.get(b) is not None and _connected(sps, S.comm[b]))
    line = "; ".join(f"{k}: {v}" for k, v in sorted(st.items()))
    print(f"== {name}")
    print(f"   axioms: " + "; ".join(f"{k}={v}" for k, v in ax.items()))
    print(f"   blocks with >=2 edges: {len(big)}; halves that are not blocks: {len(C.h2_fail)}; value clashes: {C.a1_fail}")
    print(f"   {line}")
    if construction and ax['A2'] and ax['halves are blocks']:
        pts, pb, sd, cst = eng.build_points(S)
        same = sum(1 for b in big if b in C.Ptm and pts.get(b) == C.Ptm[b])
        print(f"   C*: construction (first audit's engine) = definition on {same} of {len(big)} blocks")
    print(f"   [{time.time() - t0:.1f}s]")
    sys.stdout.flush()


def scheme_demo(name, S, ncharges=4):
    """Lemma B*: run the first audit's join and read-out; report right, wrong, or undefined."""
    ax = eng.check_axioms(S)
    res = defaultdict(int)
    try:
        pts, pb, sd, cst = eng.build_points(S)
    except Exception as ex:
        print(f"   Lemma B* demo on {name}: points not built ({type(ex).__name__})")
        return
    V = S.G.V
    for i in range(ncharges):
        t = {v: rng.randint(0, 1) for v in V}
        if sum(t.values()) % 2 != i % 2:
            t[V[0]] ^= 1
        try:
            acc, nu, sst = eng.run_scheme(S, pts, pb, t, check_lemmaB=False)
            res['right' if acc == (sum(t.values()) % 2 == 0) else 'WRONG'] += 1
        except Exception as ex:
            res['undefined (' + type(ex).__name__ + ')'] += 1
    print(f"   Lemma B* demo on {name}: " + ", ".join(f"{k} {v}" for k, v in sorted(res.items())))


def h2_fail_system():
    """(A2) fails at one split in a way that makes a half of a block split a non-block (H2 fails)."""
    E = {('x1', 'o1'): 'L', ('x2', 'o2'): 'L', ('y1', 'o3'): 'L', ('y2', 'o4'): 'L', ('x3', 'y3'): 'L',
         ('x1', 'x2'): 'P', ('x2', 'x3'): 'Q', ('y1', 'y2'): 'P', ('y2', 'y3'): 'Q',
         ('o1', 'o2'): 'R', ('o2', 'o3'): 'S', ('o3', 'o4'): 'R'}
    G = eng.Graph(sorted({v for e in E for v in e}), list(E))
    lab = {fs(e): l for e, l in E.items()}
    s = lambda *a: fs(a)
    sp = {
        s('x1', 'x2', 'x3', 'y1', 'y2', 'y3', 'o1', 'o2', 'o3', 'o4'): [(s('x1', 'x2', 'x3', 'y1', 'y2', 'y3'), s('o1', 'o2', 'o3', 'o4'))],
        s('x1', 'x2', 'x3', 'y1', 'y2', 'y3'): [(s('x1', 'x2', 'x3'), s('y1', 'y2', 'y3'))],
        s('x1', 'x2', 'x3'): [(s('x1'), s('x2', 'x3'))], s('x2', 'x3'): [(s('x2'), s('x3'))],
        s('y1', 'y2', 'y3'): [(s('y1', 'y2'), s('y3'))], s('y1', 'y2'): [(s('y1'), s('y2'))],
        s('o1', 'o2', 'o3', 'o4'): [(s('o1'), s('o2', 'o3', 'o4'))], s('o2', 'o3', 'o4'): [(s('o2'), s('o3', 'o4'))],
        s('o3', 'o4'): [(s('o3'), s('o4'))]}
    F = set(sp) | {s(v) for v in G.V}
    Sig = {C: {fs(p) for p in sp.get(C, [])} for C in F}
    return eng.System(G, lab, F, Sig)


def _connected(sps, adj):
    seen = {sps[0]}; st = [sps[0]]
    while st:
        x = st.pop()
        for y in adj.get(x, ()):
            if y not in seen:
                seen.add(y); st.append(y)
    return len(seen) == len(sps)


def main():
    print("A-09 audit 3: (a1)-(a3), (R1)-(R3), (g1), (g2), (g3) and C* clause by clause")
    K = lambda q: eng.connected_sets_factor(eng.complete_graph(q))
    Cy = lambda m: eng.connected_sets_factor(eng.cycle_graph(m))
    P = lambda m: eng.connected_sets_factor(eng.path_graph(m))
    print("--- examples that satisfy the hypotheses")
    check("Q_3 (subcubes)", eng.product([K(2)] * 3))
    check("H(2,3)", eng.product([K(3)] * 2))
    check("H(3,3)", eng.product([K(3)] * 3))
    check("torus C_5 x C_5", eng.product([Cy(5)] * 2))
    check("torus C_5 x C_6", eng.product([Cy(5), Cy(6)]))
    check("three factors K_3 x C_5 x P_3", eng.product([K(3), Cy(5), P(3)]))
    check("three factors C_5 x P_3 x K_2", eng.product([Cy(5), P(3), K(2)]))
    check("grid P_3^3", eng.product([P(3)] * 3))
    check("FQ_5, cosets", eng.cayley_Z2(4, [1, 2, 4, 8, 15]))
    gens = [((1 << i) | (1 << j)) & 0b1111 for i, j in itertools.combinations(range(5), 2)]
    check("halved cube 1/2 Q_5, cosets", eng.cayley_Z2(4, gens), max_pairs=None)
    check("Johnson J(5,2), slices", eng.johnson_slices(5, 2))
    check("Johnson J(6,3), slices", eng.johnson_slices(6, 3))
    SK4 = eng.cayley_Z2(2, [1, 2, 3])
    check("K_4 = Cay(Z_2^2, {1,2,3}), cosets (note §4, F4 example)", SK4)
    auts = eng.automorphisms(SK4.G)
    bad = eng.invariance(SK4, auts)
    print(f"   K_4 cosets: |Aut|={len(auts)}; not preserving F {bad['F']}, labels {bad['labels']}, Sigma {bad['Sigma']}; "
          f"(G0)={eng.g0(SK4.G)}")
    print("--- examples built to fail one hypothesis")
    check("commuting fails for nested pairs: C_6 x K_2 (full cycle)", eng.product([Cy(6), K(2)]))
    s = lambda *a: fs(a)
    P4 = eng.Graph(range(4), [(0, 1), (1, 2), (2, 3)])
    F = [s(0), s(1), s(2), s(3), s(0, 1), s(2, 3), s(0, 1, 2), s(1, 2, 3), s(0, 1, 2, 3)]
    Sig = {C: set() for C in F}
    Sig.update({s(0, 1): {fs([s(0), s(1)])}, s(2, 3): {fs([s(2), s(3)])},
                s(0, 1, 2): {fs([s(0, 1), s(2)])}, s(1, 2, 3): {fs([s(1), s(2, 3)])},
                s(0, 1, 2, 3): {fs([s(0, 1, 2), s(3)]), fs([s(0), s(1, 2, 3)])}})
    check("(A4) fails: T1, sparse P_4 x K_2", eng.product([(P4, {e: e for e in P4.E}, F, Sig), K(2)]),
          construction=False)
    C4 = eng.cycle_graph(4)
    G4, lab4, F4, S4 = eng.connected_sets_factor(C4)
    dirlab = {e: ('a' if min(e) in (0, 2) and max(e) - min(e) == 1 else 'b') for e in C4.E}
    S2 = eng.product([(G4, dirlab, F4, S4), K(2)])
    check("(A2) fails, but (H2) still holds: C_4 with arcs and direction labels, times K_2", S2, construction=False)
    scheme_demo("this (A2)-failing system", eng.product([(G4, dirlab, F4, S4), K(2)]))
    check("(A2) fails so that (H2) fails: a half of a block split is no block", h2_fail_system(), construction=False)
    # (A1) fails at vertex 1 of C_4; (A0), (A2) hold
    G = eng.Graph(range(4), [(0, 1), (1, 2), (2, 3), (3, 0)])
    lab = {fs([0, 1]): 'p', fs([1, 2]): 'p', fs([2, 3]): 's', fs([3, 0]): 't'}
    F = [s(0), s(1), s(2), s(3), s(0, 2, 3), s(0, 3), s(0, 1, 2, 3)]
    Sig = {C: set() for C in F}
    Sig.update({s(0, 1, 2, 3): {fs([s(1), s(0, 2, 3)])}, s(0, 2, 3): {fs([s(0, 3), s(2)])},
                s(0, 3): {fs([s(0), s(3)])}})
    check("(A1) fails at one vertex (not a hypothesis of G*): C_4, two labels p at vertex 1",
          eng.System(G, lab, F, Sig), construction=False)
    scheme_demo("this (A1)-failing system", eng.System(G, lab, F, Sig))


if __name__ == '__main__':
    main()
