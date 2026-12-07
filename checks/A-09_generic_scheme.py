"""A-09: the scheme of A-04 on other base graphs, through a generic engine.

The engine takes a base graph G = (V, E), an edge labelling lab, a family F of vertex
sets (regions) and, for each region, a set of splits (unordered pairs of regions that
partition it). From these it forms, exactly as in notes/a/A-09-which-base-graphs.md part 2:
  - the boundary partition Pi(C): the edges of delta(C) grouped by label;
  - the blocks: all members of all Pi(C);
  - the block splits Sigma(beta): induced by the region splits;
then checks the axioms (A0)-(A5) of that note, builds the two point objects of every block
(Lemma A, with the gluing by common refinements, closed transitively), the entries nu_C
(Lemma B, with carried blocks and cuts made of several blocks) and the read-out.

Like checks/A-04_hypercube_dp.py, the families are built from coordinates, not from the
bare CFI graph. So this tests the objects and the lemmas, not the preprocessing.

Checks per instance:
  axioms        : (A0)-(A5) of the note, each reported;
  correctness   : read-out equals the parity of the charge, for the charges tested;
  TheUnique     : the join gives the same entry for every split;
  gluing        : every block gets exactly two point classes, one element per split;
  Lemma B       : each entry is the set of all tuples of the right value;
  equivariance  : for random (flip, automorphism) pairs that preserve the data, the run
                  on the image input gives the image of every entry and every point set;
  sizes         : N, regions, blocks, max |Pi(C)|, non-leaf tuples, |tc| of all objects.

Run: python3 -I checks/A-09_generic_scheme.py > checks/A-09_generic_scheme.log
Plain Python, no numpy. Deterministic seed.
"""
import itertools
import random
import sys
import time
from collections import defaultdict

sys.setrecursionlimit(100000)
random.seed(20261207)


class Fail(Exception):
    pass


def atom(e, b):
    return ('a', e, b)


def components(nodes, links):
    parent = {x: x for x in nodes}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b in links:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    cls = defaultdict(set)
    for x in nodes:
        cls[find(x)].add(x)
    return [frozenset(c) for c in cls.values()]


# ------------------------------------------------------------------ the system
class System:
    def __init__(self, V, E, lab, F, SPL):
        self.V, self.E, self.lab, self.F, self.SPL = V, E, lab, F, SPL
        self.Vset = frozenset(V)
        inc = defaultdict(list)
        for e in E:
            for v in e:
                inc[v].append(e)
        self.inc = inc
        self.delta = {}
        self.PI = {}
        for C in F:
            d = frozenset(e for v in C for e in inc[v] if not e <= C)
            self.delta[C] = d
            g = defaultdict(set)
            for e in d:
                g[lab[e]].add(e)
            self.PI[C] = frozenset(frozenset(s) for s in g.values())
        self.B = set()
        for C in F:
            self.B |= self.PI[C]
        # induced block splits
        self.BS = defaultdict(set)
        self.joininfo = {}
        for C in F:
            for sp in SPL.get(C, ()):
                C0, C1 = tuple(sp)
                for beta in self.PI[C]:
                    b0 = frozenset(e for e in beta if e & C0)
                    b1 = frozenset(e for e in beta if e & C1)
                    if b0 and b1:
                        self.BS[beta].add(frozenset([b0, b1]))

    def check_axioms(self):
        ax = {}
        F, SPL, PI = self.F, self.SPL, self.PI
        # A0 regions: V, singletons, splits partition, halves in F, cut nonempty
        ok = self.Vset in F and all(frozenset([v]) in F for v in self.V)
        for C in F:
            sps = SPL.get(C, set())
            if len(C) >= 2 and not sps:
                ok = False
            for sp in sps:
                C0, C1 = tuple(sp)
                if C0 | C1 != C or C0 & C1 or C0 not in F or C1 not in F:
                    ok = False
                if not any((e & C0) and (e & C1) for e in self.delta[C0]):
                    ok = False
        ax['A0 regions, splits, nonempty cuts'] = ok
        # A1 leaves: blocks of a singleton are single edges
        ax['A1 leaves'] = all(all(len(b) == 1 for b in PI[frozenset([v])]) for v in self.V)
        # A2 cut = union of blocks shared by both halves; A3 carry/split
        ok2 = ok3 = True
        for C in F:
            for sp in SPL.get(C, ()):
                C0, C1 = tuple(sp)
                cut = frozenset(e for e in self.delta[C0] if e & C1)
                k0 = frozenset(b for b in PI[C0] if b & cut)
                k1 = frozenset(b for b in PI[C1] if b & cut)
                if k0 != k1 or any(not b <= cut for b in k0) or frozenset().union(*k0) != cut:
                    ok2 = False
                for beta in PI[C]:
                    for Ca in (C0, C1):
                        part = frozenset(e for e in beta if e & Ca)
                        if part and part not in PI[Ca]:
                            ok3 = False
        ax['A2 shared cut blocks'] = ok2
        ax['A3 carry or split'] = ok3
        # A4 every block of size >= 2 has a split
        ax['A4 block splits exist'] = all(self.BS.get(b) for b in self.B if len(b) >= 2)
        # A5 gluing graph connected
        ok5 = True
        for b in self.B:
            sps = list(self.BS.get(b, ()))
            if len(sps) >= 2:
                links = [(s, t) for s, t in itertools.combinations(sps, 2) if self.commute(s, t)]
                if len(components(sps, links)) != 1:
                    ok5 = False
        ax['A5 gluing graph connected'] = ok5
        return ax

    def restrict(self, h, tau):
        """None if h lies in a half of tau; else the restricted split of h (or False)."""
        for t in tau:
            if h <= t:
                return None
        r = frozenset(h & t for t in tau)
        return r if r in self.BS.get(h, ()) else False

    def commute(self, s, t):
        for a, b in ((s, t), (t, s)):
            for h in a:
                if self.restrict(h, b) is False:
                    return False
        return True

    # -------------------------------------------------------------- points
    def build_points(self):
        PT, KEY, SP, P2PT = {}, {}, {}, {}
        glue_ok = True
        for beta in sorted(self.B, key=len):        # by size: an invariant
            if len(beta) == 1:
                (e,) = beta
                pts = frozenset([atom(e, 0), atom(e, 1)])
                PT[beta] = pts
                for p in pts:
                    KEY[p] = beta
                continue
            sdir = {}
            for s in self.BS[beta]:
                h0, h1 = tuple(s)
                a, ab = tuple(PT[h0])
                c, cb = tuple(PT[h1])
                for X in (frozenset([frozenset([a, c]), frozenset([ab, cb])]),
                          frozenset([frozenset([a, cb]), frozenset([ab, c])])):
                    sdir[X] = s

            def refine(h, tau):
                r = self.restrict(KEY[h], tau)
                if r is None:
                    return [frozenset([h])]
                return list(SP[(h, r)])

            def Q(X, tau):
                out = set()
                for pair in X:
                    h, hp = tuple(pair)
                    for u in refine(h, tau):
                        for w in refine(hp, tau):
                            out.add(u | w)
                return frozenset(out)
            allX = list(sdir)
            links = []
            for X, Y in itertools.combinations(allX, 2):
                s, t = sdir[X], sdir[Y]
                if s != t and self.commute(s, t) and Q(X, t) == Q(Y, s):
                    links.append((X, Y))
            classes = components(allX, links)
            if len(classes) != 2:
                glue_ok = False
                raise Fail("block with %d point classes" % len(classes))
            for c in classes:
                # one element per split: the splits of the class are all splits, without repetition
                if set(sdir[X] for X in c) != set(self.BS[beta]) or len(c) != len(self.BS[beta]):
                    glue_ok = False
            PT[beta] = frozenset(classes)
            for P in classes:
                KEY[P] = beta
                for X in P:
                    SP[(P, sdir[X])] = X
                    for pair in X:
                        P2PT[pair] = P
        return PT, KEY, P2PT, glue_ok

    # -------------------------------------------------------------- entries
    def build_entries(self, tau, KEY, P2PT):
        NU = {}
        unique_ok = True
        pairs_examined = 0
        for C in sorted(self.F, key=len):
            if len(C) == 1:
                (v,) = C
                NU[C] = tau[v]
                continue
            results = set()
            for sp in self.SPL[C]:
                C0, C1 = tuple(sp)
                cut = frozenset(e for e in self.delta[C0] if e & C1)
                cutblocks = [b for b in self.PI[C0] if b <= cut]
                plan = []
                for beta in self.PI[C]:
                    b0 = frozenset(e for e in beta if e & C0)
                    b1 = frozenset(e for e in beta if e & C1)
                    plan.append((b0, b1))
                g1 = defaultdict(list)
                for T in NU[C1]:
                    d = {KEY[q]: q for q in T}
                    g1[frozenset(d[b] for b in cutblocks)].append(d)
                out = set()
                for T in NU[C0]:
                    d0 = {KEY[q]: q for q in T}
                    for d1 in g1.get(frozenset(d0[b] for b in cutblocks), []):
                        pairs_examined += 1
                        tup = []
                        for b0, b1 in plan:
                            if not b1:
                                tup.append(d0[b0])
                            elif not b0:
                                tup.append(d1[b1])
                            else:
                                tup.append(P2PT[frozenset([d0[b0], d1[b1]])])
                        out.add(frozenset(tup))
                results.add(frozenset(out))
            if len(results) != 1:
                unique_ok = False
            NU[C] = next(iter(results))
        return NU, unique_ok, pairs_examined


def gadgets(S, t):
    tau = {}
    for v in S.V:
        Ev = S.inc[v]
        out = set()
        for bitsv in itertools.product((0, 1), repeat=len(Ev)):
            if sum(bitsv) % 2 == t[v]:
                out.add(frozenset(atom(e, b) for e, b in zip(Ev, bitsv)))
        tau[v] = frozenset(out)
    return tau


def tc_count(objs):
    seen, stack = set(), list(objs)
    while stack:
        o = stack.pop()
        if o in seen:
            continue
        seen.add(o)
        if isinstance(o, frozenset):
            stack.extend(o)
    return len(seen)


def make_apply(pi, Fl):
    memo = {}

    def ap(o):
        if isinstance(o, tuple):
            _, e, b = o
            e2 = frozenset(pi[x] for x in e)
            return atom(e2, b ^ (1 if e2 in Fl else 0))
        r = memo.get(o)
        if r is None:
            r = frozenset(ap(z) for z in o)
            memo[o] = r
        return r
    return ap


def run_instance(name, S, auts, n_charges=8, all_charges=False, preproc_note=""):
    t0 = time.time()
    N = 2 * len(S.E) + sum(2 ** (len(S.inc[v]) - 1) for v in S.V)
    degs = sorted(set(len(S.inc[v]) for v in S.V))
    print(f"== {name}: |V|={len(S.V)} |E|={len(S.E)} degrees={degs} N={N} {preproc_note}")
    ax = S.check_axioms()
    print("   axioms: " + "; ".join(f"{k}={v}" for k, v in ax.items()))
    maxpi = max(len(p) for p in S.PI.values())
    nsplits = sum(len(S.SPL.get(C, ())) for C in S.F)
    nbs = sum(len(S.BS.get(b, ())) for b in S.B)
    print(f"   regions={len(S.F)} region-splits={nsplits} blocks={len(S.B)} block-splits={nbs} "
          f"max|Pi(C)|={maxpi} 2^(max|Pi|-1)={2 ** (maxpi - 1)} log2N={N.bit_length() - 1}")
    if not all(ax.values()):
        print("   an axiom fails: the scheme is not run on this instance")
        return
    try:
        PT, KEY, P2PT, glue_ok = S.build_points()
    except Fail as ex:
        print(f"   points: FAIL ({ex})")
        return
    V = list(S.V)
    if all_charges:
        charges = [dict(zip(V, bitsv)) for bitsv in itertools.product((0, 1), repeat=len(V))]
    else:
        charges = []
        for k in range(n_charges):
            t = {v: random.randint(0, 1) for v in V}
            if sum(t.values()) % 2 != k % 2:
                t[V[0]] ^= 1
            charges.append(t)
    correct = 0
    uniq_all = True
    lemB = True
    pairs = 0
    tuples = 0
    tcn = 0
    for idx, t in enumerate(charges):
        tau = gadgets(S, t)
        NU, uok, pairs = S.build_entries(tau, KEY, P2PT)
        uniq_all &= uok
        accept = len(NU[S.Vset]) > 0
        correct += (accept == (sum(t.values()) % 2 == 0))
        if idx < 2:   # Lemma B on the first two charges (one of each parity)
            vm = {}

            def val(x):
                if isinstance(x, tuple):
                    return x[2]
                r = vm.get(x)
                if r is None:
                    X = next(iter(x))
                    pr = next(iter(X))
                    r = sum(val(y) for y in pr) % 2
                    vm[x] = r
                return r
            for C, obj in NU.items():
                target = sum(t[v] for v in C) % 2
                blocks = list(S.PI[C])
                exp = set()
                for ch in itertools.product(*[tuple(PT[b]) for b in blocks]):
                    if sum(val(q) for q in ch) % 2 == target:
                        exp.add(frozenset(ch))
                if set(obj) != exp:
                    lemB = False
            tuples = sum(len(x) for C, x in NU.items() if len(C) > 1)
            tcn = tc_count(list(NU.values()) + list(PT.values()))
    print(f"   charges={len(charges)} correct={correct}/{len(charges)} TheUnique_ok={uniq_all} "
          f"gluing_ok={glue_ok} LemmaB_ok={lemB}")
    print(f"   non-leaf tuples={tuples} join pairs={pairs} |tc(entries, point sets)|={tcn} "
          f"|tc|/N={tcn / N:.2f}")
    # equivariance
    eq_ok = True
    ntested = 0
    for pi in auts:
        # does pi preserve the data?
        Fm = {C: frozenset(pi[v] for v in C) for C in S.F}
        if set(Fm.values()) != set(S.F):
            continue
        good = True
        for C in S.F:
            if {frozenset(Fm[H] for H in sp) for sp in S.SPL.get(C, ())} != set(S.SPL.get(Fm[C], ())):
                good = False
                break
            if {frozenset(frozenset(frozenset(pi[x] for x in e) for e in b)) for b in S.PI[C]} != set(S.PI[Fm[C]]):
                good = False
                break
        if not good:
            continue
        ntested += 1
        t = {v: random.randint(0, 1) for v in V}
        Fl = frozenset(e for e in S.E if random.random() < 0.5)
        tau = gadgets(S, t)
        NU1, _, _ = S.build_entries(tau, KEY, P2PT)
        ap = make_apply(pi, Fl)
        tau2 = {pi[v]: ap(tau[v]) for v in V}
        NU2, _, _ = S.build_entries(tau2, KEY, P2PT)
        for C, obj in NU1.items():
            if NU2[Fm[C]] != ap(obj):
                eq_ok = False
        for b, pts in PT.items():
            b2 = frozenset(frozenset(pi[x] for x in e) for e in b)
            if PT[b2] != ap(pts):
                eq_ok = False
    print(f"   equivariance under {ntested} (flip, automorphism) pairs: {eq_ok}   [{time.time() - t0:.1f}s]")


# ------------------------------------------------------------------ factors
def factor_complete(q):
    V = list(range(q))
    E = [frozenset(p) for p in itertools.combinations(V, 2)]
    R = [frozenset(c) for r in range(1, q + 1) for c in itertools.combinations(V, r)]
    S = {}
    for A in R:
        sps = set()
        if len(A) >= 2:
            L = sorted(A)
            for r in range(1, len(L)):
                for c in itertools.combinations(L, r):
                    A0 = frozenset(c)
                    sps.add(frozenset([A0, A - A0]))
        S[A] = sps
    auts = [dict(zip(V, p)) for p in itertools.permutations(V)]
    return V, E, R, S, auts


def factor_cycle(m):
    V = list(range(m))
    E = [frozenset([x, (x + 1) % m]) for x in V]
    arc = lambda s, l: frozenset((s + k) % m for k in range(l))
    R = set(arc(s, l) for s in V for l in range(1, m)) | {frozenset(V)}
    S = {}
    for A in R:
        sps = set()
        if len(A) == m:
            for s, t in itertools.combinations(V, 2):
                sps.add(frozenset([arc(s, t - s), arc(t, m - (t - s))]))
        elif len(A) >= 2:
            s = next(x for x in A if (x - 1) % m not in A)
            for k in range(1, len(A)):
                sps.add(frozenset([arc(s, k), arc((s + k) % m, len(A) - k)]))
        S[A] = sps
    auts = [{x: (a + x) % m for x in V} for a in V] + [{x: (a - x) % m for x in V} for a in V]
    return V, E, list(R), S, auts


def factor_path(m):
    V = list(range(m))
    E = [frozenset([x, x + 1]) for x in range(m - 1)]
    iv = lambda s, l: frozenset(range(s, s + l))
    R = [iv(s, l) for l in range(1, m + 1) for s in range(0, m - l + 1)]
    S = {A: set(frozenset([iv(min(A), k), iv(min(A) + k, len(A) - k)]) for k in range(1, len(A))) for A in R}
    auts = [{x: x for x in V}, {x: m - 1 - x for x in V}]
    return V, E, R, S, auts


def product(factors, n_auts=6, swap_equal=True):
    k = len(factors)
    V = list(itertools.product(*[f[0] for f in factors]))
    E, lab = [], {}
    for i, f in enumerate(factors):
        for fe in f[1]:
            a, y = tuple(fe)
            for z in V:
                if z[i] == a:
                    w = z[:i] + (y,) + z[i + 1:]
                    e = frozenset([z, w])
                    E.append(e)
                    lab[e] = (i, fe, z[:i] + z[i + 1:])
    # label: the edge class (coordinate, factor edge); z_{-i} dropped below
    lab = {e: (l[0], l[1]) for e, l in lab.items()}
    F, SPL, key = set(), {}, {}
    for regs in itertools.product(*[f[2] for f in factors]):
        C = frozenset(itertools.product(*regs))
        F.add(C)
        key[C] = regs
    for C, regs in key.items():
        sps = set()
        for i, f in enumerate(factors):
            for sp in f[3][regs[i]]:
                A0, A1 = tuple(sp)
                H0 = frozenset(itertools.product(*(regs[:i] + (A0,) + regs[i + 1:])))
                H1 = frozenset(itertools.product(*(regs[:i] + (A1,) + regs[i + 1:])))
                sps.add(frozenset([H0, H1]))
        SPL[C] = sps
    S = System(V, E, lab, F, SPL)
    auts = []
    for _ in range(n_auts):
        phis = [random.choice(f[4]) for f in factors]
        perm = list(range(k))
        if swap_equal and all(f[0] == factors[0][0] and f[1] == factors[0][1] for f in factors):
            random.shuffle(perm)
        pi = {}
        for z in V:
            w = [None] * k
            for i in range(k):
                w[perm[i]] = phis[i][z[i]]
            pi[z] = tuple(w)
        auts.append(pi)
    return S, auts


def cayley_z2(k, gens, n_auts=6):
    V = list(range(2 ** k))
    E, lab = [], {}
    for x in V:
        for s in gens:
            if x < x ^ s:
                e = frozenset([x, x ^ s])
                E.append(e)
                lab[e] = s
    subs = {frozenset([0])}
    frontier = [frozenset([0])]
    while frontier:
        nxt = []
        for H in frontier:
            for s in gens:
                if s not in H:
                    H2 = H | frozenset(h ^ s for h in H)
                    if H2 not in subs:
                        subs.add(H2)
                        nxt.append(H2)
        frontier = nxt
    F, SPL = set(), defaultdict(set)
    for H in subs:
        for x in V:
            F.add(frozenset(x ^ h for h in H))
    for Hp in subs:
        for H in subs:
            if len(H) == 2 * len(Hp) and Hp <= H:
                s = next(iter(H - Hp))
                for x in V:
                    R = frozenset(x ^ h for h in H)
                    SPL[R].add(frozenset([frozenset(x ^ h for h in Hp), frozenset(x ^ s ^ h for h in Hp)]))
    S = System(V, E, lab, F, dict(SPL))
    # automorphisms: translations composed with linear maps preserving gens (brute force, k <= 4)
    lin = []
    gs = set(gens)
    if k <= 4:
        for imgs in itertools.product(range(1, 2 ** k), repeat=k):
            def L(x, imgs=imgs):
                y = 0
                for i in range(k):
                    if x >> i & 1:
                        y ^= imgs[i]
                return y
            if len(set(L(x) for x in V)) == len(V) and set(L(s) for s in gens) == gs:
                lin.append(L)
    auts = []
    for _ in range(n_auts):
        a = random.randrange(2 ** k)
        L = random.choice(lin) if lin else (lambda x: x)
        auts.append({x: L(x) ^ a for x in V})
    return S, auts, len(lin)


def main():
    print("A-09 generic scheme check")
    K2 = factor_complete(2)
    for n in (3, 4):
        S, auts = product([K2] * n)
        run_instance(f"Q_{n} as K_2^{n} (sanity; compare A-04 log)", S, auts, n_charges=8)
    K3 = factor_complete(3)
    S, auts = product([K3, K3])
    run_instance("H(2,3) = K_3 x K_3 (rook graph)", S, auts, all_charges=True,
                 preproc_note="(triangles; min degree 4)")
    S, auts = product([K3, K3, K3], n_auts=3)
    run_instance("H(3,3) = K_3^3", S, auts, n_charges=4, preproc_note="(triangles; min degree 6)")
    C5 = factor_cycle(5)
    S, auts = product([C5, C5], n_auts=4)
    run_instance("torus C_5 x C_5", S, auts, n_charges=6)
    C4 = factor_cycle(4)
    S, auts = product([K3, C4], n_auts=4)
    run_instance("K_3 x C_4 (unequal factors)", S, auts, n_charges=6)
    S, auts = product([C4, factor_path(3)], n_auts=4)
    run_instance("C_4 x P_3 (a factor with ends)", S, auts, n_charges=6,
                 preproc_note="(min degree 3)")
    P4 = factor_path(4)
    S, auts = product([P4, P4], n_auts=4)
    run_instance("grid P_4 x P_4", S, auts, n_charges=6,
                 preproc_note="(min degree 2: the preprocessing of A-07 does not apply)")
    for m in (4, 5, 6, 7):
        S, auts = product([factor_complete(m)], n_auts=2)
        run_instance(f"K_{m}, regions all vertex subsets", S, auts, n_charges=2)
    S, auts, nl = cayley_z2(4, [1, 2, 4, 8, 15])
    run_instance(f"folded cube FQ_5 = Cay(Z_2^4, e_1..e_4, 1111) [{nl} linear maps]", S, auts, n_charges=8)
    hg = [1, 2, 4, 8] + [a ^ b for a, b in itertools.combinations([1, 2, 4, 8], 2)]
    S, auts, nl = cayley_z2(4, hg, n_auts=3)
    run_instance(f"halved cube 1/2 Q_5 = Cay(Z_2^4, 10 generators) [{nl} linear maps]", S, auts, n_charges=4,
                 preproc_note="(triangles; degree 10)")
    for trial in range(3):
        while True:
            g = sorted(random.sample(range(1, 16), 6))
            span = {0}
            for s in g:
                span |= {x ^ s for x in span}
            if len(span) == 16:
                break
        S, auts, nl = cayley_z2(4, g, n_auts=3)
        run_instance(f"random Cay(Z_2^4, {g}) [{nl} linear maps]", S, auts, n_charges=4)


if __name__ == "__main__":
    main()
