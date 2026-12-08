"""Audit of A-11 (first audit): independent check of the worked example (note §4.5),
Diagrams 1-3, the statements of §5 at small n, and the numerical bounds of §1, §5.7, §7.

Written from the text of A-04 §3.2 and A-11, not from any repository script. The objects
are built by the labelling recursion of A-04 (definition of pt with "the other point"),
and, separately, by the labelling-free recursion of Proposition C (SE, sp, Q, Cls). At
the end both are compared object by object with the reference implementation
checks/A-04_hypercube_dp.py (main repository), which is loaded read-only by path.

Encoding (shared with the reference only so that objects can be compared):
  vertex x in {0,1}^n as an integer, coordinate x_k (1-based, as in A-11) = bit k-1;
  edge = (lower end with bit j cleared, j), j 0-based direction;
  atom = ('a', lower end, j, label).
The A-11 string "abc" means x1=a, x2=b, x3=c.

Run: python3 -I checks/audit_A-11_worked_example.py > checks/audit_A-11_worked_example.log
"""
import importlib.util
import itertools
import math
import sys
from fractions import Fraction

OK = True


def check(name, cond):
    global OK
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        OK = False


def vx(s):
    """A-11 vertex string 'x1x2x3' -> integer."""
    return sum(int(c) << k for k, c in enumerate(s))


def edge(x, j):
    return (x & ~(1 << j), j)


def atom(e, c):
    return ('a', e[0], e[1], c)


def bitsof(m):
    return [i for i in range(m.bit_length()) if m >> i & 1]


# ------------------------------------------------------------ subcubes and blocks
def subcubes(n):
    out = []
    for D in range(1 << n):
        for b in range(1 << n):
            if b & D == 0:
                out.append((b, D))
    return out


def verts(S):
    b, D = S
    return [b | sum(1 << i for i, on in zip(bitsof(D), bits) if on)
            for bits in itertools.product([0, 1], repeat=len(bitsof(D)))]


def block(S, j):
    return frozenset(edge(x, j) for x in verts(S))


def half(S, i, c):
    b, D = S
    return ((b & ~(1 << i)) | (c << i), D & ~(1 << i))


# ------------------------------------------------------------ A-04 definition of points
_pts_cache = {}


def pt(S, j, lab):
    """pt_{S,j}(l) by the A-04 recursion; lab: dict edge -> 0/1 on the block."""
    b, D = S
    if D == 0:
        e = edge(b, j)
        return atom(e, lab[e])
    xs = []
    for i in bitsof(D):
        H0, H1 = half(S, i, 0), half(S, i, 1)
        l0 = {e: lab[e] for e in block(H0, j)}
        l1 = {e: lab[e] for e in block(H1, j)}
        a, bb = pt(H0, j, l0), pt(H1, j, l1)
        P0, P1 = Pts(H0, j), Pts(H1, j)
        assert len(P0) == 2 and len(P1) == 2   # Lemma A at d-1 (checked below too)
        abar = next(iter(P0 - {a}))
        bbar = next(iter(P1 - {bb}))
        xs.append(frozenset([frozenset([a, bb]), frozenset([abar, bbar])]))
    return frozenset(xs)


def labellings(beta):
    beta = sorted(beta)
    for bits in itertools.product([0, 1], repeat=len(beta)):
        yield dict(zip(beta, bits))


def Pts(S, j):
    key = (S, j)
    if key not in _pts_cache:
        _pts_cache[key] = frozenset(pt(S, j, l) for l in labellings(block(S, j)))
    return _pts_cache[key]


def par(lab):
    return sum(lab.values()) % 2


def splitel(S, j, i, lab):
    """x_i(l) of A-04."""
    H0, H1 = half(S, i, 0), half(S, i, 1)
    a = pt(H0, j, {e: lab[e] for e in block(H0, j)})
    bb = pt(H1, j, {e: lab[e] for e in block(H1, j)})
    abar = next(iter(Pts(H0, j) - {a}))
    bbar = next(iter(Pts(H1, j) - {bb}))
    return frozenset([frozenset([a, bb]), frozenset([abar, bbar])])


def support(y):
    if isinstance(y, tuple):
        return {(y[1], y[2])}
    s = set()
    for z in y:
        s |= support(z)
    return s


# ------------------------------------------------------------ Proposition C (no labelling)
_P_cache, _label = {}, {}


def P_free(S, j):
    """P(beta) of Proposition C, from atoms alone; records labels dir(X)."""
    key = (block(S, j), j)
    if key in _P_cache:
        return _P_cache[key]
    b, D = S
    if D == 0:
        e = edge(b, j)
        res = frozenset([atom(e, 0), atom(e, 1)])
        _P_cache[key] = res
        return res
    SE = {}
    for i in bitsof(D):
        A0 = P_free(half(S, i, 0), j)
        A1 = P_free(half(S, i, 1), j)
        mats = set()
        for a in A0:
            for bb in A1:
                abar = next(iter(A0 - {a}))
                bbar = next(iter(A1 - {bb}))
                mats.add(frozenset([frozenset([a, bb]), frozenset([abar, bbar])]))
        SE[i] = mats
        for X in mats:
            _label[X] = i
    allSE = set().union(*SE.values())

    def sp(h, ip):
        c = [Y for Y in h if _label.get(Y) == ip]
        assert len(c) == 1
        return c[0]

    def Q(X, ip):
        out = set()
        for pair in X:
            h, hp = tuple(pair)
            for u in sp(h, ip):
                for w in sp(hp, ip):
                    out.add(u | w)
        return frozenset(out)

    def approx(X, Y):
        if X == Y:
            return True
        if _label[X] == _label[Y]:
            return False
        return Q(X, _label[Y]) == Q(Y, _label[X])

    res = frozenset(frozenset(Y for Y in allSE if approx(X, Y)) for X in allSE)
    _P_cache[key] = res
    return res


# ------------------------------------------------------------ input and entries
def gadgets(n, t):
    G = {}
    for v in range(1 << n):
        G[v] = frozenset(
            frozenset(atom(edge(v, j), (X >> j) & 1) for j in range(n))
            for X in range(1 << n) if bin(X).count('1') % 2 == t[v])
    return G


def val_point(q):
    """val under the reference labelling e -> e^0, for proofs only."""
    if isinstance(q, tuple):
        return q[3]
    X = next(iter(q))
    # value of split element: sum of the values in either pair
    pair = next(iter(X))
    return sum(val_point(z) for z in pair) % 2


def point_key(q, n):
    """(edge set, direction) of the block of a point, through its support."""
    sup = support(q)
    j = next(iter(sup))[1]
    return frozenset(sup), j


def entries(n, t):
    G = gadgets(n, t)
    blocks_pts = {}
    for S in subcubes(n):
        for j in range(n):
            if not S[1] >> j & 1:
                blocks_pts[(block(S, j), j)] = P_free(S, j)
    pair2pt = {}
    for (beta, j), P in blocks_pts.items():
        for q in P:
            if isinstance(q, tuple):
                continue
            for X in q:
                for pr in X:
                    pair2pt[pr] = q
    NU = {}
    for d in range(n + 1):
        for S in subcubes(n):
            b, D = S
            if bin(D).count('1') != d:
                continue
            if d == 0:
                NU[S] = G[b]
                continue
            results = set()
            for i in bitsof(D):
                C0, C1 = half(S, i, 0), half(S, i, 1)
                L = block(C0, i)
                assert L == block(C1, i)       # E_i(C^0) = E_i(C^1)

                def split(u):
                    p, rest = None, {}
                    for x in u:
                        beta, jj = point_key(x, n)
                        if beta == L and jj == i:
                            p = x
                        else:
                            rest[jj] = x
                    return p, rest

                out = set()
                for u in NU[C0]:
                    p0, r0 = split(u)
                    for w in NU[C1]:
                        p1, r1 = split(w)
                        if p0 == p1:              # the equality test
                            out.add(frozenset(pair2pt[frozenset([r0[jj], r1[jj]])]
                                              for jj in r0))
                results.add(frozenset(out))
            assert len(results) == 1, "TheUnique over splits"
            NU[S] = next(iter(results))
    return NU


def main():
    print("Audit A-11: worked example n=3, diagrams, small-n lemmas, bounds")
    n = 3
    # ---------------------------------------------------- sizes at n = 3 (note §4.5)
    E = {edge(x, j) for x in range(8) for j in range(3)}
    N = 2 * len(E) + 8 * 4
    check("n=3: 24 edge atoms, 32 gadget vertices, N=56 = 2^n(n+2^(n-1))",
          2 * len(E) == 24 and N == 56 == 2 ** n * (n + 2 ** (n - 1)))
    check("n=3: 27 subcubes", len(subcubes(3)) == 27)
    blocks3 = {(block(S, j), j) for S in subcubes(3) for j in range(3) if not S[1] >> j & 1}
    check("n=3: 27 blocks (distinct edge sets) = n 3^(n-1)", len(blocks3) == 27)

    # ---------------------------------------------------- Diagram 1
    f = {ab: edge(vx(ab + "0"), 2) for ab in ["00", "10", "01", "11"]}
    check("Diagram 1: f00={000,001}, f10={100,101}, f01={010,011}, f11={110,111}",
          f["00"] == edge(vx("001"), 2) and f["10"] == edge(vx("101"), 2)
          and f["01"] == edge(vx("011"), 2) and f["11"] == edge(vx("111"), 2))
    check("Diagram 1: 001-101 is direction 1, 001-011 direction 2",
          (vx("001") ^ vx("101")) == 1 and (vx("001") ^ vx("011")) == 2)
    C = (vx("000"), 1)            # C = {000,100}, D(C) = {1}
    check("C={000,100}: vertices", set(verts(C)) == {vx("000"), vx("100")})
    check("E_2(C) = {{000,010},{100,110}}",
          block(C, 1) == {edge(vx("000"), 1), edge(vx("100"), 1)}
          and edge(vx("000"), 1) == edge(vx("010"), 1))
    check("E_3(C) = {f00, f10}", block(C, 2) == {f["00"], f["10"]})
    B = (0, 0b011)                # face x3 = 0, D = {1,2}
    Ltop = (vx("001"), 0b011)     # face x3 = 1
    L = block(B, 2)
    check("L = E_3(bottom) = E_3(top) = {f00,f10,f01,f11}",
          L == block(Ltop, 2) == frozenset(f.values()))
    check("L is the cut of the split of Q_3 along 3",
          L == {edge(x, 2) for x in range(8)} and block(half((0, 7), 2, 0), 2) == L)

    # ---------------------------------------------------- the two points of E_3(C)
    A = lambda e, c: atom(e, c)
    Pplus = frozenset([frozenset([frozenset([A(f["00"], 0), A(f["10"], 0)]),
                                  frozenset([A(f["00"], 1), A(f["10"], 1)])])])
    Pminus = frozenset([frozenset([frozenset([A(f["00"], 0), A(f["10"], 1)]),
                                   frozenset([A(f["00"], 1), A(f["10"], 0)])])])
    check("Pt(E_3(C)) = {P+, P-} (labelling recursion)", Pts(C, 2) == {Pplus, Pminus})
    check("Pt(E_3(C)) = {P+, P-} (Proposition C, no labelling)", P_free(C, 2) == {Pplus, Pminus})

    def flip(obj, F):
        if isinstance(obj, tuple):
            e = (obj[1], obj[2])
            return ('a', obj[1], obj[2], obj[3] ^ (1 if e in F else 0))
        return frozenset(flip(z, F) for z in obj)
    check("flip of f00 alone swaps P+ and P-",
          flip(Pplus, {f["00"]}) == Pminus and flip(Pminus, {f["00"]}) == Pplus)
    check("flip of f00 and f10 fixes each",
          flip(Pplus, {f["00"], f["10"]}) == Pplus and flip(Pminus, {f["00"], f["10"]}) == Pminus)

    # ---------------------------------------------------- the leaf and the join at C
    h = edge(vx("000"), 0)
    check("shared block of the split of C along 1 is the edge h={000,100}",
          block(half(C, 0, 0), 0) == {h} == block(half(C, 0, 1), 0))
    leaf_ok = True
    join_ok = True
    for tbits in itertools.product([0, 1], repeat=8):
        t = dict(enumerate(tbits))
        G = gadgets(3, t)
        for v in [vx("000"), vx("100")]:
            g, fv = edge(v, 1), edge(v, 2)
            want = frozenset(frozenset([A(h, b1), A(g, b2), A(fv, b3)])
                             for b1, b2, b3 in itertools.product([0, 1], repeat=3)
                             if (b1 + b2 + b3) % 2 == t[v])
            leaf_ok &= (G[v] == want and len(want) == 4)
    check("leaf at v in C: the four 3-sets {h^b1, g_v^b2, f_v^b3}, b1+b2+b3=t(v), all 256 charges",
          leaf_ok)
    check("f00^c ._1 f10^c' is P+ iff c=c'",
          all(((Pplus if c == cp else Pminus) ==
               next(q for q in [Pplus, Pminus]
                    if any(frozenset([A(f["00"], c), A(f["10"], cp)]) in X for X in q)))
              for c in (0, 1) for cp in (0, 1)))

    # ---------------------------------------------------- the gluing on L (Diagram 2)
    halves1 = {block(half(B, 0, c), 2) for c in (0, 1)}
    halves2 = {block(half(B, 1, c), 2) for c in (0, 1)}
    check("Diagram 2: halves along 1 are {f00,f01} | {f10,f11}",
          halves1 == {frozenset([f["00"], f["01"]]), frozenset([f["10"], f["11"]])})
    check("Diagram 2: halves along 2 are {f00,f10} | {f01,f11}",
          halves2 == {frozenset([f["00"], f["10"]]), frozenset([f["01"], f["11"]])})
    Hh = half(B, 0, 0)  # {000,010}: block {f00,f01}
    for c in (0, 1):
        # a+b=c: take a=0, b=c (the other choice a=1, b=1-c gives the same set)
        a, b = 0, c
        want = frozenset([frozenset([frozenset([A(f["00"], a), A(f["01"], b)]),
                                     frozenset([A(f["00"], 1 - a), A(f["01"], 1 - b)])])])
        got = next(q for q in Pts(Hh, 2) if val_point(q) == c)
        check(f"Diagram 2: point of {{f00,f01}} of value {c}", got == want)
    # quarter sets
    trans = {p: frozenset(frozenset([A(f["00"], a), A(f["10"], b), A(f["01"], cc), A(f["11"], d)])
                          for a, b, cc, d in itertools.product([0, 1], repeat=4)
                          if (a + b + cc + d) % 2 == p) for p in (0, 1)}

    # Q of A-04, with sp(h, m') read off the supports (split direction = the coordinate
    # that separates the supports of the two elements of a pair)
    def Q(X, ip, S, j):
        out = set()
        for pair in X:
            hh, hp = tuple(pair)
            sph = [Y for Y in hh if _split_dir(Y, S, j) == ip]
            sphp = [Y for Y in hp if _split_dir(Y, S, j) == ip]
            assert len(sph) == 1 and len(sphp) == 1      # (sp): exactly one element
            for u in sph[0]:
                for w in sphp[0]:
                    out.add(u | w)
        return frozenset(out)

    def _split_dir(Y, S, j):
        pr = next(iter(Y))
        s0 = support(next(iter(pr)))
        s1 = support(list(pr)[1])
        for i in range(n):
            # direction i separates the two supports iff the lower ends differ exactly in bit i
            x0 = {e[0] for e in s0}
            x1 = {e[0] for e in s1}
            if all(((u >> i) & 1) != ((w >> i) & 1) for u in x0 for w in x1) and \
               len({(u >> i) & 1 for u in x0}) == 1 and len({(w >> i) & 1 for w in x1}) == 1:
                return i
        return None

    glue_ok = True
    for lab in labellings(L):
        p = par(lab)
        X1 = splitel(B, 2, 0, lab)
        X2 = splitel(B, 2, 1, lab)
        glue_ok &= (Q(X1, 1, B, 2) == trans[p]) and (Q(X2, 0, B, 2) == trans[p])
        glue_ok &= len(trans[p]) == 8
    check("Q(x_1 of value p, along 2) = Q(x_2 of value p, along 1) = the 8 transversals of value p",
          glue_ok)
    vals = {}
    for lab in labellings(L):
        vals.setdefault(par(lab), set()).add((splitel(B, 2, 0, lab), splitel(B, 2, 1, lab)))
    glued = all(Q(x1, 1, B, 2) == Q(x2, 0, B, 2)
                for p in (0, 1) for (x1, _) in vals[p] for (_, x2) in vals[p])
    notglued = all(Q(x1, 1, B, 2) != Q(x2, 0, B, 2)
                   for (x1, _) in vals[0] for (_, x2) in vals[1])
    check("x_1 and x_2 glued iff same value", glued and notglued)

    # ---------------------------------------------------- entries; Diagram 3; Lemma B
    ref = None
    try:
        spec = importlib.util.spec_from_file_location(
            "refdp", "/Users/andrewpolonsky/ai/CT/complexity-trails/checks/A-04_hypercube_dp.py")
        ref = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ref)
    except Exception as ex:  # pragma: no cover
        print("reference not loaded:", ex)
    C_ok = D3_ok = LB_ok = ref_ok = True
    top_face, bot_face = (vx("001"), 0b011), (0, 0b011)
    if ref is not None:
        PTr, KEYr, PAIRr, SPLITr, gl = ref.build_PT(3)
    for tbits in itertools.product([0, 1], repeat=8):
        t = dict(enumerate(tbits))
        NU = entries(3, t)
        # entry of C
        want = frozenset(frozenset([q2, q3]) for q2 in Pts(C, 1) for q3 in Pts(C, 2)
                         if (val_point(q2) + val_point(q3)) % 2 == (t[vx("000")] + t[vx("100")]) % 2)
        C_ok &= NU[C] == want and len(want) == 2
        # Diagram 3
        pb = next(q for q in Pts(B, 2) if val_point(q) ==
                  (t[vx("000")] + t[vx("100")] + t[vx("010")] + t[vx("110")]) % 2)
        pt_ = next(q for q in Pts(Ltop, 2) if val_point(q) ==
                   (t[vx("001")] + t[vx("101")] + t[vx("011")] + t[vx("111")]) % 2)
        D3_ok &= NU[bot_face] == {frozenset([pb])} and NU[top_face] == {frozenset([pt_])}
        even = sum(tbits) % 2 == 0
        D3_ok &= (NU[(0, 7)] == {frozenset()}) if even else (NU[(0, 7)] == frozenset())
        D3_ok &= (pb == pt_) == even
        # Lemma B for every subcube
        for S in subcubes(3):
            b, D = S
            outs = [j for j in range(3) if not D >> j & 1]
            k = len(outs)
            if D == 0:
                continue
            want = frozenset(frozenset(qs) for qs in itertools.product(*[Pts(S, j) for j in outs])
                             if sum(val_point(q) for q in qs) % 2 == sum(t[v] for v in verts(S)) % 2)
            LB_ok &= NU[S] == want and (k == 0 or len(want) == 2 ** (k - 1))
        if ref is not None:
            G = ref.gadgets_from_charge(3, t)
            NUr, uok = ref.build_NU(3, G, PTr, KEYr, PAIRr)
            ref_ok &= uok and all(NUr[S] == NU[S] for S in subcubes(3))
    check("entry of C={000,100}: {{q2,q3}: val q2 + val q3 = t(000)+t(100)}, two tuples, 256 charges",
          C_ok)
    check("Diagram 3: bottom/top entries {{p}}, {{p'}}; nu_V = {{}} iff p=p' iff even; 256 charges",
          D3_ok)
    check("Lemma B and |nu_C| = 2^(k-1), every subcube, 256 charges", LB_ok)
    if ref is not None:
        same_pts = all(PTr[(b, D, j)] == Pts((b, D), j)
                       for (b, D) in subcubes(3) for j in range(3)
                       if not D >> j & 1 and not b >> j & 1)
        check("reference A-04_hypercube_dp.py: same points for every block at n=3", same_pts and gl)
        check("reference A-04_hypercube_dp.py: same entries for every subcube, all 256 charges", ref_ok)

    # ---------------------------------------------------- Lemma A, F, Prop C at n=3,4
    for nn in (3, 4):
        _pts_cache.clear()
        A1 = A2 = A3a = A3b = A3c = F_ok = C_ok2 = True
        nblocks = 0
        for S in subcubes(nn):
            b, D = S
            for j in range(nn):
                if D >> j & 1:
                    continue
                nblocks += 1
                beta = block(S, j)
                labs = list(labellings(beta))
                P = Pts(S, j)
                A1 &= len(P) == 2
                bypar = {}
                for l in labs:
                    bypar.setdefault(par(l), set()).add(pt(S, j, l))
                A1 &= all(len(v) == 1 for v in bypar.values()) and len(bypar) == 2
                if D:
                    p0, p1 = next(iter(bypar[0])), next(iter(bypar[1]))
                    A1 &= not (p0 & p1)
                for q in P:
                    A2 &= support(q) == set(beta)
                if D:
                    for i in bitsof(D):
                        sp_by = {}
                        for l in labs:
                            sp_by.setdefault(par(l), set()).add(splitel(S, j, i, l))
                        A3a &= all(len(v) == 1 for v in sp_by.values()) and sp_by[0] != sp_by[1]
                        hb0 = set(block(half(S, i, 0), j))
                        hb1 = set(block(half(S, i, 1), j))
                        for X in set().union(*sp_by.values()):
                            for pr in X:
                                sups = sorted([support(z) for z in pr], key=lambda s: sorted(s))
                                A3b &= len(pr) == 2 and {frozenset(s) for s in sups} == {frozenset(hb0), frozenset(hb1)}
                    alls = {}
                    for i in bitsof(D):
                        alls[i] = {splitel(S, j, i, l) for l in labs}
                    for i, ip in itertools.combinations(bitsof(D), 2):
                        A3c &= not (alls[i] & alls[ip])
                Sp = (b ^ (1 << j), D)
                F_ok &= all(pt(S, j, l) == pt(Sp, j, l) for l in labs)
                C_ok2 &= P_free(S, j) == P
        check(f"n={nn}: Lemma A (A1) exactly two points, equal iff parity, no common element", A1)
        check(f"n={nn}: Lemma A (A2) support of every point is the block", A2)
        check(f"n={nn}: Lemma A (A3) x_i depends on parity only; pairs one point per half; x_i != x_i'",
              A3a and A3b and A3c)
        check(f"n={nn}: Lemma F (the face does not matter)", F_ok)
        check(f"n={nn}: Proposition C, P(beta) = Pt(beta) for all {nblocks} block-face pairs", C_ok2)

    # ---------------------------------------------------- numbers
    def Nf(m):
        return 2 ** m * (m + 2 ** (m - 1))

    def T(m):
        return 5 * m + math.ceil(math.log2(m - 1)) + 15
    check("T(3)=31, Pago T(3)+1=32", T(3) == 31)
    check("T <= N and T+1 <= N for 3 <= n <= 200", all(T(m) + 1 <= Nf(m) for m in range(3, 201)))
    check("20 n^2 5^n <= 20 N^2 for 3 <= n <= 400 (exact integers)",
          all(m * m * 5 ** m <= Nf(m) ** 2 for m in range(3, 401)))
    check("n=3: 20 n^2 5^n = 22500, 20 N^2 = 62720", 20 * 9 * 125 == 22500 and 20 * 56 ** 2 == 62720)
    check("4n^2 <= 3.2^n for n >= 4 (n<=400) and N^2 >= 16^n/4",
          all(4 * m * m * 10 ** m <= 32 ** m for m in range(4, 401))
          and all(4 * Nf(m) ** 2 >= 16 ** m for m in range(1, 401)))
    check("log_4 3 <= 0.80 and log_4 5 < 1.17", math.log(3, 4) <= 0.80 and math.log(5, 4) < 1.17)
    check("N >= 2^(2n-1) and c^n <= (2N)^(log_4 c) for c=3,5, n=1..300",
          all(Nf(m) >= 2 ** (2 * m - 1) for m in range(1, 301))
          and all(m * math.log(c) <= math.log(2 * Nf(m)) * math.log(c, 4) + 1e-9
                  for c in (3, 5) for m in range(1, 301)))
    ok_counts = True
    for m in range(2, 9):
        sc = [(b, D) for D in range(1 << m) for b in range(1 << m) if b & D == 0]
        nb = sum(m - bin(D).count('1') for (b, D) in sc) // 2   # pairs (S,j) / 2
        ntup = sum(2 ** (m - bin(D).count('1') - 1) for (b, D) in sc
                   if 0 < bin(D).count('1') < m)
        ok_counts &= len(sc) == 3 ** m and nb == m * 3 ** (m - 1) and 2 * ntup == 5 ** m - 4 ** m - 1
    check("3^n subcubes, n 3^(n-1) blocks, 2 n 3^(n-1) points, (5^n-4^n-1)/2 non-leaf tuples, n=2..8",
          ok_counts)
    Em, Vm = 3 * 4, 8
    check("|Aut| at n=3 = 2^(|E|-|V|+1) * 2^n n! = 1536",
          2 ** (Em - Vm + 1) * 8 * 6 == 1536)
    check("per-block row (6n-2) n 3^(n-1) <= 4 n^2 3^n",
          all((6 * m - 2) * m * 3 ** (m - 1) <= 4 * m * m * 3 ** m for m in range(1, 200)))
    # Proposition 3.1 bound, d >= 2: 2^(2^(d-1)-1)
    check("Prop 3.1 at d=2: orbit bound 2 ; d=3: 8", 2 ** (2 ** 1 - 1) == 2 and 2 ** (2 ** 2 - 1) == 8)
    # A-07 row of R4 and others: every row <= n^2 5^n for n >= 3 (the rows of A-07 §5.2)
    rows_ok = True
    for m in range(3, 200):
        Lm = math.ceil(math.log2(m - 1))
        rows = [Nf(m), 15, 7, m * 2 ** (m - 1), 2 ** m, 2 ** (2 * m - 1), 2 ** m,
                m * 2 ** (m - 1) * (Lm + 1), m + 1, 2 ** m, (m + 1) * 4 ** m, 3 ** m,
                m * 3 ** (m - 1), m * m * 3 ** (m - 1), 3 ** m,
                (5 ** m - 4 ** m - 1) // 2]
        rows_ok &= all(r <= m * m * 5 ** m for r in rows)
        rows_ok &= sum(rows) + (6 * m - 2) * m * 3 ** (m - 1) <= 20 * m * m * 5 ** m
    check("A-07 §5.2: 16 rows each <= n^2 5^n, per-block row <= 4n^2 3^n, total <= 20 n^2 5^n (n=3..199)",
          rows_ok)
    print("ALL CHECKS PASSED" if OK else "SOME CHECKS FAILED")


if __name__ == "__main__":
    main()
