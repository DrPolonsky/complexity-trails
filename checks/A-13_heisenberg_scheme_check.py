#!/usr/bin/env python3
"""A-13. The grid structures of the unrefereed preprint
"Choiceless polynomial time with counting does not capture polynomial time"
(OpenAI, 23 Sep 2026, doi 10.83295/w6f2-js7n), tested against the block points
of this repository's scheme (notes/a/A-04-hypercube-dp.md, section 3.2).

Everything is built from the preprint's definitions (its Section 2 and
Section 3.1, eq. (H-edge-action)); nothing is read from the preprint's files.

Part 1 (side L=2). Build A_b. Relabel the atoms by a random permutation and
  decide the query Q of the preprint's Section 1.1 from the relations alone
  (X, Y, X_t, C(y,a), the incidence test, the equations). Compare with the
  total charge. Expected (preprint Prop. 5): Q(A_b) iff sum_v b_v = 0.
Part 2 (L=2). The action h_{a,k} of H = C_F x K: check on random elements
  that it maps atoms to atoms and preserves every relation (preprint Lemma 6).
Part 3 (L=2). For every block beta = E_j(C) of the subcube family of the
  2x2x2 grid (= Q_3): the candidate block point S_c = {labellings l of beta
  occurring as restrictions of local sections over C, with signed scalar sum
  sigma(l) = c}. Compute its orbit under H and under K by breadth-first search
  over generators, and compare with 3^{[phi|K != 0]} * 9^{rim(beta)}, where
  rim(beta) = number of faces on which the curl of the signed indicator
  phi_beta of beta is nonzero.
Part 4 (L=3..7). Box family (products of intervals). For every block of every
  box: rim(beta). For a sample of blocks: the codimension of the face
  translations that fix S_c, computed as the rank over F_3 of the matrix
  [sigma(h_{a,0} l_i) - sigma(l_i)] over random consistent labellings l_i and
  a basis of face translations a. Expected: codimension = 2 * rim(beta).

Run: python3 -I -u checks/A-13_heisenberg_scheme_check.py
"""
import itertools
import random
import sys
import time

P = 3
HALF = 2  # 1/2 in F_3

T0 = time.time()


def log(*a):
    print(*a)
    sys.stdout.flush()


# ---------------------------------------------------------------- the grid
class Grid:
    def __init__(self, L):
        self.L = L
        self.V = list(itertools.product(range(L), repeat=3))
        self.vid = {v: i for i, v in enumerate(self.V)}
        self.E = []  # (tail, dir)
        for v in self.V:
            for d in range(3):
                if v[d] < L - 1:
                    self.E.append((v, d))
        self.eid = {e: i for i, e in enumerate(self.E)}
        self.F = []  # (lower corner, i, j), i<j
        for v in self.V:
            for i, j in ((0, 1), (0, 2), (1, 2)):
                if v[i] < L - 1 and v[j] < L - 1:
                    self.F.append((v, i, j))
        self.fid = {f: i for i, f in enumerate(self.F)}
        # face boundary vectors c^f: traversal +i, +j, -i, -j from the corner
        self.c = []
        for (v, i, j) in self.F:
            vi = add(v, i)
            vj = add(v, j)
            self.c.append({self.eid[(v, i)]: 1, self.eid[(vi, j)]: 1,
                           self.eid[(vj, i)]: P - 1, self.eid[(v, j)]: P - 1})
        self.Fe = [[] for _ in self.E]
        for f, cf in enumerate(self.c):
            for e in cf:
                self.Fe[e].append(f)
        for lst in self.Fe:
            lst.sort()
        self.inc = [[] for _ in self.V]  # incident edges of a vertex
        for e, (t, d) in enumerate(self.E):
            self.inc[self.vid[t]].append(e)
            self.inc[self.vid[add(t, d)]].append(e)
        self.Fv = [sorted({f for e in self.inc[x] for f in self.Fe[e]})
                   for x in range(len(self.V))]

    def eps(self, x, e):
        """epsilon_{ve}: +1 if v is the head of e, -1 if the tail."""
        t, d = self.E[e]
        if self.vid[t] == x:
            return P - 1
        if self.vid[add(t, d)] == x:
            return 1
        return 0

    def ends(self, e):
        t, d = self.E[e]
        return self.vid[t], self.vid[add(t, d)]


def add(v, d, s=1):
    w = list(v)
    w[d] += s
    return tuple(w)


def omega(p, q):
    return (p[0] * q[1] - p[1] * q[0]) % P


VEC2 = [(x, y) for x in range(P) for y in range(P)]


# ------------------------------------------------- the structure A_b (L=2)
class Structure:
    """Atoms of A_b with their coordinates.  Edge atom: (e, u, z), u a tuple of
    F_3^2 vectors indexed by Fe[e] in order.  Configuration atom: (x, states),
    states a tuple of (u, z) over inc[x] in order."""

    def __init__(self, G, b):
        self.G = G
        self.b = b
        self.atoms = []
        self.edge_atom = {}  # (e, u, z) -> id
        for e in range(len(G.E)):
            for u in itertools.product(VEC2, repeat=len(G.Fe[e])):
                for z in range(P):
                    self.edge_atom[(e, u, z)] = len(self.atoms)
                    self.atoms.append(('E', e, u, z))
        self.nY = len(self.atoms)
        self.conf_atom = {}
        for x in range(len(G.V)):
            Fv = G.Fv[x]
            inc = G.inc[x]
            for uf in itertools.product(VEC2, repeat=len(Fv)):
                fmap = dict(zip(Fv, uf))
                for zs in itertools.product(range(P), repeat=len(inc)):
                    if sum(G.eps(x, e) * z for e, z in zip(inc, zs)) % P != b[x] % P:
                        continue
                    states = tuple((tuple(fmap[f] for f in G.Fe[e]), z)
                                   for e, z in zip(inc, zs))
                    key = (x, states)
                    self.conf_atom[key] = len(self.atoms)
                    self.atoms.append(('C', x, states))
        self.N = len(self.atoms)

    def zdelta(self, e, u, z, u2, z2):
        G = self.G
        s = (z2 - z) % P
        corr = 0
        for f, p, q in zip(G.Fe[e], u, u2):
            corr += G.c[f][e] * omega(p, q)
        return (s - HALF * corr) % P

    def selected(self, aid):
        """edge atoms selected by a configuration atom"""
        _, x, states = self.atoms[aid]
        return [self.edge_atom[(e, u, z)] for e, (u, z) in zip(self.G.inc[x], states)]


def size_formula(G):
    s = sum(3 ** (2 * len(G.Fe[e]) + 1) for e in range(len(G.E)))
    s += sum(3 ** (2 * len(G.Fv[x]) + len(G.inc[x]) - 1) for x in range(len(G.V)))
    return s


# ------------------------------------------- relations, after relabelling
def relational_copy(S, rng):
    """Return the relations of A_b on a randomly relabelled universe, as
    adjacency structures.  Nothing else of the construction is passed on."""
    perm = list(range(S.N))
    rng.shuffle(perm)
    Ed = set()
    Cf = set()
    EBcls = {}
    VBcls = {}
    Inc = {}
    Z = {}
    blocks_e = {}
    for i, at in enumerate(S.atoms):
        if at[0] == 'E':
            Ed.add(perm[i])
            blocks_e.setdefault(at[1], []).append(i)
        else:
            Cf.add(perm[i])
    for e, ids in blocks_e.items():
        cls = frozenset(perm[i] for i in ids)
        for i in ids:
            EBcls[perm[i]] = cls
        for i in ids:
            _, _, u, z = S.atoms[i]
            row = {}
            for j in ids:
                _, _, u2, z2 = S.atoms[j]
                row[perm[j]] = S.zdelta(e, u, z, u2, z2)
            Z[perm[i]] = row
    blocks_v = {}
    for i, at in enumerate(S.atoms):
        if at[0] == 'C':
            blocks_v.setdefault(at[1], []).append(i)
            Inc[perm[i]] = [perm[j] for j in S.selected(i)]
    for x, ids in blocks_v.items():
        cls = frozenset(perm[i] for i in ids)
        for i in ids:
            VBcls[perm[i]] = cls
    return dict(Ed=Ed, Cf=Cf, EB=EBcls, VB=VBcls, I=Inc, Z=Z)


# ---------------------------------------------- GF(3) vectors as bitsets
def v_add(x, y):
    x1, x2 = x
    y1, y2 = y
    zx = ~(x1 | x2)
    zy = ~(y1 | y2)
    s1 = (x1 & zy) | (zx & y1) | (x2 & y2)
    s2 = (x2 & zy) | (zx & y2) | (x1 & y1)
    return (s1, s2)


def v_neg(x):
    return (x[1], x[0])


def v_scale(x, c):
    c %= P
    if c == 0:
        return (0, 0)
    return x if c == 1 else v_neg(x)


def v_get(x, i):
    if (x[0] >> i) & 1:
        return 1
    if (x[1] >> i) & 1:
        return 2
    return 0


def v_from(vals):
    a = b = 0
    for i, t in enumerate(vals):
        t %= P
        if t == 1:
            a |= 1 << i
        elif t == 2:
            b |= 1 << i
    return (a, b)


def v_lowbit(x):
    m = x[0] | x[1]
    if m == 0:
        return -1
    return (m & -m).bit_length() - 1


class Basis:
    """Incremental row-echelon basis over F_3 (pivot -> vector with entry 1)."""

    def __init__(self):
        self.rows = {}

    def reduce(self, x):
        while True:
            p = v_lowbit(x)
            if p < 0 or p not in self.rows:
                return x
            x = v_add(x, v_scale(self.rows[p], P - v_get(x, p)))

    def insert(self, x):
        x = self.reduce(x)
        p = v_lowbit(x)
        if p < 0:
            return False
        x = v_scale(x, v_get(x, p) == 1 and 1 or 2)  # make pivot entry 1
        # keep echelon form: eliminate p from existing rows is not needed for reduce
        self.rows[p] = x
        return True

    def rank(self):
        return len(self.rows)


def rank_mod3(rows):
    B = Basis()
    for r in rows:
        B.insert(v_from(r) if not isinstance(r, tuple) else r)
    return B.rank()


# ------------------------------------------------------------- the query Q
def decide_Q(R):
    """Decide the query of the preprint, Section 1.1, from relations only."""
    Y = R['Ed']
    X = R['Cf']
    classes = {}
    for t in X:
        classes.setdefault(R['VB'][t], None)
    classes = list(classes)
    # equations depend on t only through X_t; one copy per class
    unknown_index = {}
    hulls = []  # per class: (ylist, c0 dict, list of difference vectors)
    y_classes = {}
    for ci, W in enumerate(classes):
        Wl = sorted(W)
        # Y_W: y with the test: exists a in W, x with I(a,x) and EB(y,x)
        YW = set()
        for a in Wl:
            for x in R['I'][a]:
                YW |= R['EB'][x]
        ylist = sorted(YW)
        pos = {y: i for i, y in enumerate(ylist)}
        for y in ylist:
            y_classes.setdefault(y, []).append(ci)
        # c_a(y) = sum over x with I(a,x) of the delta with Z_delta(y,x)
        def cvec(a):
            vals = [0] * len(ylist)
            for x in R['I'][a]:
                for y in R['EB'][x]:
                    if y in pos:
                        vals[pos[y]] = (vals[pos[y]] + R['Z'][y].get(x, 0)) % P
            return vals
        c0 = cvec(Wl[0])
        c0v = v_from(c0)
        B = Basis()
        diffs = []
        for a in Wl[1:]:
            d = v_add(v_from(cvec(a)), v_neg(c0v))
            if B.insert(d):
                diffs.append(d)
        hulls.append((ylist, pos, c0, diffs))
        for k in range(len(diffs)):
            unknown_index[(ci, k)] = len(unknown_index)
    n = len(unknown_index)
    # mu_y = c0^W(y) + sum_k alpha_{W,k} d_{W,k}(y) for every class W of y;
    # eliminating mu_y leaves (count-1) equations per y.
    Bsys = Basis()
    consistent = True
    for y, cls in y_classes.items():
        if len(cls) < 2:
            continue
        base = cls[0]
        for other in cls[1:]:
            row = [0] * (n + 1)
            for sign, ci in ((1, base), (P - 1, other)):
                ylist, pos, c0, diffs = hulls[ci]
                i = pos[y]
                row[n] = (row[n] - sign * c0[i]) % P
                for k, d in enumerate(diffs):
                    row[unknown_index[(ci, k)]] = (row[unknown_index[(ci, k)]] + sign * v_get(d, i)) % P
            r = Bsys.reduce(v_from(row))
            p = v_lowbit(r)
            if p == n:
                consistent = False
            Bsys.insert(r)
    # a pivot in the constant column means 0 = nonzero
    if n in Bsys.rows:
        consistent = False
    dims = [len(h[3]) for h in hulls]
    return consistent, len(classes), dims


# -------------------------------------------------------- the action of H
def act_edge(G, a, k, e, u, z):
    """h_{a,k}(e,u,z), preprint eq. (H-edge-action).  a: dict face -> F_3^2,
    k: dict edge -> F_3 (an element of ker boundary)."""
    nu = []
    corr = 0
    for f, uf in zip(G.Fe[e], u):
        af = a.get(f, (0, 0))
        nu.append(((uf[0] + af[0]) % P, (uf[1] + af[1]) % P))
        corr += G.c[f][e] * omega(af, uf)
    nz = (z + k.get(e, 0) + HALF * corr) % P
    return tuple(nu), nz


def random_k(G, rng):
    k = {}
    for f, cf in enumerate(G.c):
        r = rng.randrange(P)
        if r:
            for e, s in cf.items():
                k[e] = (k.get(e, 0) + r * s) % P
    return k


def check_k_cycle(G, k):
    for x in range(len(G.V)):
        if sum(G.eps(x, e) * k.get(e, 0) for e in G.inc[x]) % P:
            return False
    return True


def check_automorphism(S, a, k):
    G = S.G
    img = [None] * S.N
    for i, at in enumerate(S.atoms):
        if at[0] == 'E':
            _, e, u, z = at
            nu, nz = act_edge(G, a, k, e, u, z)
            img[i] = S.edge_atom[(e, nu, nz)]
        else:
            _, x, states = at
            ns = tuple(act_edge(G, a, k, e, u, z) for e, (u, z) in zip(G.inc[x], states))
            j = S.conf_atom.get((x, ns))
            if j is None:
                return 'configuration not mapped to a configuration'
            img[i] = j
    if len(set(img)) != S.N:
        return 'not injective'
    # I preserved: selected atoms of h(a) = h(selected atoms of a)
    for i, at in enumerate(S.atoms):
        if at[0] == 'C':
            if [img[j] for j in S.selected(i)] != S.selected(img[i]):
                return 'I not preserved'
    # Z_delta preserved on all pairs of every edge block
    byedge = {}
    for i, at in enumerate(S.atoms):
        if at[0] == 'E':
            byedge.setdefault(at[1], []).append(i)
    for e, ids in byedge.items():
        for i in ids:
            _, _, u, z = S.atoms[i]
            _, _, hu, hz = S.atoms[img[i]]
            for j in ids:
                _, _, u2, z2 = S.atoms[j]
                _, _, hu2, hz2 = S.atoms[img[j]]
                if S.zdelta(e, u, z, u2, z2) != S.zdelta(e, hu, hz, hu2, hz2):
                    return 'Z not preserved'
    return 'ok'


# ------------------------------------------------- blocks of a box family
def box_blocks(G, box):
    """box: ((a0,b0),(a1,b1),(a2,b2)).  Returns list of (j, side, edges, signs)
    for each boundary face of the box: edges of direction j leaving the box."""
    L = G.L
    out = []
    for j in range(3):
        (aj, bj) = box[j]
        others = [d for d in range(3) if d != j]
        cross = list(itertools.product(*[range(box[d][0], box[d][1] + 1) for d in others]))
        for side in ('low', 'high'):
            if side == 'low' and aj == 0:
                continue
            if side == 'high' and bj == L - 1:
                continue
            edges = []
            signs = []
            for c in cross:
                v = [0, 0, 0]
                for d, val in zip(others, c):
                    v[d] = val
                if side == 'low':
                    v[j] = aj - 1  # edge from outside (tail) to inside (head)
                    e = G.eid[(tuple(v), j)]
                    inner = G.vid[add(tuple(v), j)]
                else:
                    v[j] = bj  # edge from inside (tail) to outside
                    e = G.eid[(tuple(v), j)]
                    inner = G.vid[tuple(v)]
                edges.append(e)
                signs.append(G.eps(inner, e))
            out.append((j, side, edges, signs))
    return out


def curl_support(G, edges, signs):
    phi = dict(zip(edges, signs))
    faces = set(f for e in edges for f in G.Fe[e])
    rim = [f for f in faces if sum(G.c[f][e] * phi.get(e, 0) for e in G.c[f]) % P]
    return rim, faces


def phi_nonzero_on_K(G, edges, signs):
    """phi restricted to K is nonzero iff some face cycle has nonzero value
    (face cycles span K on the box grid) -- equivalent to a nonempty rim."""
    phi = dict(zip(edges, signs))
    return any(sum(G.c[f][e] * phi.get(e, 0) for e in G.c[f]) % P for f in range(len(G.F)))


def all_boxes(L):
    ivs = [(a, b) for a in range(L) for b in range(a, L)]
    return list(itertools.product(ivs, repeat=3))


def box_vertices(G, box):
    return [G.vid[v] for v in itertools.product(*[range(a, b + 1) for (a, b) in box])]


# --------------------------------------- Part 3: orbits of flux classes, L=2
def local_section_labellings(S, Cverts, beta):
    """Restrictions to beta of all assignments of configuration atoms to the
    vertices of C that select the same edge atom on every edge inside C."""
    G = S.G
    Cset = set(Cverts)
    internal = [e for e in range(len(G.E)) if set(G.ends(e)) <= Cset]
    confs = {x: [] for x in Cverts}
    for key, i in S.conf_atom.items():
        if key[0] in Cset:
            confs[key[0]].append(i)
    sel = {}
    for x in Cverts:
        for i in confs[x]:
            sel[i] = dict(zip(G.inc[x], S.selected(i)))
    # index the configurations at each vertex by their atoms on the internal
    # edges whose other end comes earlier in the order of Cverts
    order = {x: n for n, x in enumerate(Cverts)}
    back = {}
    index = {}
    for x in Cverts:
        back[x] = [e for e in G.inc[x] if e in internal
                   and order[[y for y in G.ends(e) if y != x][0]] < order[x]]
        idx = {}
        for i in confs[x]:
            idx.setdefault(tuple(sel[i][e] for e in back[x]), []).append(i)
        index[x] = idx
    results = set()

    def rec(n, chosen, fixed):
        if n == len(Cverts):
            lab = []
            for e in beta:
                x_in = [x for x in G.ends(e) if x in Cset][0]
                lab.append(sel[chosen[x_in]][e])
            results.add(tuple(lab))
            return
        x = Cverts[n]
        key = tuple(fixed[e] for e in back[x])
        for i in index[x].get(key, []):
            nf = dict(fixed)
            for e, y in sel[i].items():
                if e in internal:
                    nf[e] = y
            chosen[x] = i
            rec(n + 1, chosen, nf)
            del chosen[x]

    rec(0, {}, {})
    return results


def face_rule_labellings(S, Cverts, beta):
    """Labellings of beta whose face coordinates agree on every face that
    contains two edges of beta joined by an edge inside C."""
    G = S.G
    Cset = set(Cverts)
    linked = []
    for f, cf in enumerate(G.c):
        be = [e for e in cf if e in beta]
        if len(be) == 2:
            rest = [e for e in cf if e not in beta]
            if any(set(G.ends(e)) <= Cset for e in rest):
                linked.append((f, be[0], be[1]))
    linked_faces = sorted({f for f, _, _ in linked})
    free = [(e, f) for e in beta for f in G.Fe[e] if f not in linked_faces]
    out = set()
    for lu in itertools.product(VEC2, repeat=len(linked_faces)):
        common = dict(zip(linked_faces, lu))
        for fu in itertools.product(VEC2, repeat=len(free)):
            fmap = dict(zip(free, fu))
            us = [tuple(common[f] if f in common else fmap[(e, f)] for f in G.Fe[e])
                  for e in beta]
            for zs in itertools.product(range(P), repeat=len(beta)):
                out.add(tuple(S.edge_atom[(e, u, z)] for e, u, z in zip(beta, us, zs)))
    return out


def orbit_size(start, gens):
    seen = {start}
    frontier = [start]
    while frontier:
        nxt = []
        for s in frontier:
            for g in gens:
                t = frozenset(tuple(g[i] for i in lab) for lab in s)
                if t not in seen:
                    seen.add(t)
                    nxt.append(t)
        frontier = nxt
    return len(seen)


def edge_perm(S, a, k):
    G = S.G
    perm = list(range(S.N))
    for i in range(S.nY):
        _, e, u, z = S.atoms[i]
        nu, nz = act_edge(G, a, k, e, u, z)
        perm[i] = S.edge_atom[(e, nu, nz)]
    return perm


def sigma(S, lab, signs):
    return sum(s * S.atoms[i][3] for i, s in zip(lab, signs)) % P


# ----------------------------------------------- Part 4: codimension, L>=3
def codim_face_stabiliser(G, Cverts, edges, signs, rng, extra=30):
    Cset = set(Cverts)
    faces = sorted(set(f for e in edges for f in G.Fe[e]))
    linked = {}
    for f in faces:
        be = [e for e in G.c[f] if e in edges]
        if len(be) == 2:
            rest = [e for e in G.c[f] if e not in edges]
            if any(set(G.ends(e)) <= Cset for e in rest):
                linked[f] = be
    cols = [(f, t) for f in faces for t in ((1, 0), (0, 1))]
    nrows = len(cols) + extra
    rows = []
    for _ in range(nrows):
        common = {f: (rng.randrange(P), rng.randrange(P)) for f in linked}
        lab = []
        for e in edges:
            u = tuple(common[f] if f in common else (rng.randrange(P), rng.randrange(P))
                      for f in G.Fe[e])
            lab.append((e, u, rng.randrange(P)))
        row = []
        for f, t in cols:
            a = {f: t}
            diff = 0
            # h_{a,0} leaves the state of an edge unchanged unless f is a face of it
            for (e, u, z), s in zip(lab, signs):
                if f in G.Fe[e]:
                    nu, nz = act_edge(G, a, {}, e, u, z)
                    diff += s * (nz - z)
            row.append(diff % P)
        rows.append(row)
    return rank_mod3(rows), len(cols)


# --------------------------------------------------------------------- main
def main():
    rng = random.Random(20261207)
    log('A-13 check: grid structures of the preprint doi 10.83295/w6f2-js7n')
    log('python', sys.version.split()[0])

    # ---------------- Part 1
    log('\n== Part 1 (L=2): structure, size, query from relations after relabelling')
    G = Grid(2)
    log('grid L=2: |V|=%d |E|=%d |F|=%d; |F(e)| values %s; deg %s' % (
        len(G.V), len(G.E), len(G.F), sorted({len(x) for x in G.Fe}),
        sorted({len(x) for x in G.inc})))
    zero = [0] * len(G.V)
    one = [0] * len(G.V)
    one[0] = 1
    charges = [('b0 = 0', zero), ('b1 = 1_{v*}, v*=(0,0,0)', one)]
    for t in range(4):
        b = [rng.randrange(P) for _ in G.V]
        charges.append(('random b #%d' % t, b))
    b = [rng.randrange(P) for _ in G.V]
    b[-1] = (b[-1] - sum(b)) % P
    charges.append(('random b with sum 0', b))
    b = [rng.randrange(P) for _ in G.V]
    b[-1] = (b[-1] - sum(b) + 2) % P
    charges.append(('random b with sum 2', b))
    S0 = None
    for name, b in charges:
        t1 = time.time()
        S = Structure(G, b)
        if S0 is None:
            S0 = S
        R = relational_copy(S, rng)
        cons, ncls, dims = decide_Q(R)
        log('%-26s sum b = %d | N = %d (formula %d) | classes %d, hull dims %s | Q = %s | expected %s | %s | %.1fs' % (
            name, sum(b) % P, S.N, size_formula(G), ncls, sorted(set(dims)), cons,
            sum(b) % P == 0, 'ok' if cons == (sum(b) % P == 0) else 'MISMATCH', time.time() - t1))

    # ---------------- Part 2
    log('\n== Part 2 (L=2): h_{a,k} is an automorphism (random elements)')
    S = S0
    for t in range(3):
        a = {f: (rng.randrange(P), rng.randrange(P)) for f in range(len(G.F))}
        k = random_k(G, rng)
        log('element %d: k in ker(boundary) %s; automorphism check: %s' % (
            t, check_k_cycle(G, k), check_automorphism(S, a, k)))
    # a non-cycle k must fail (sanity)
    k_bad = {0: 1}
    log('sanity, k = indicator of one edge (not a cycle): %s' % check_automorphism(S, {}, k_bad))

    # ---------------- Part 3
    log('\n== Part 3 (L=2): orbits of the flux classes S_c of the blocks of the subcube family')
    gensH = []
    gensK = []
    for f in range(len(G.F)):
        for t in ((1, 0), (0, 1)):
            gensH.append(edge_perm(S, {f: t}, {}))
    for f in range(len(G.F)):
        kf = dict(G.c[f])
        gensK.append(edge_perm(S, {}, kf))
    gensH += gensK
    # subcubes of {0,1}^3: boxes with intervals (0,0),(1,1),(0,1)
    subcubes = all_boxes(2)
    summary = {}
    t1 = time.time()
    for box in subcubes:
        Cverts = box_vertices(G, box)
        dim = sum(1 for (a, b) in box if a != b)
        for (j, side, edges, signs) in box_blocks(G, box):
            rim, faces = curl_support(G, edges, signs)
            if dim <= 1:
                labs = local_section_labellings(S, Cverts, edges)
            else:
                labs = face_rule_labellings(S, Cverts, edges)
            cross = ''
            if dim == 1:
                cross = 'face rule = sections: %s' % (labs == face_rule_labellings(S, Cverts, edges))
            Sc = frozenset(l for l in labs if sigma(S, l, signs) == 0)
            oH = orbit_size(Sc, gensH)
            oK = orbit_size(Sc, gensK)
            pred = (3 if phi_nonzero_on_K(G, edges, signs) else 1) * 9 ** len(rim)
            key = (dim, len(edges))
            summary.setdefault(key, []).append((len(labs), len(Sc), len(rim), oH, oK, pred, cross))
    for key in sorted(summary):
        rows = summary[key]
        vals = sorted(set(r[:6] for r in rows))
        log('subcube dim %d, block of %d edge(s): %d blocks; (|labellings|, |S_0|, rim, orbit_H, orbit_K, predicted 3^[phi|K!=0]*9^rim) = %s %s' % (
            key[0], key[1], len(rows), vals, sorted(set(r[6] for r in rows if r[6]))))
        ok = all(r[3] == r[5] for r in rows)
        log('   orbit_H equals prediction in every block: %s; max orbit_K = %d' % (ok, max(r[4] for r in rows)))
    log('Part 3 time %.1fs' % (time.time() - t1))

    # ---------------- Part 4
    log('\n== Part 4 (L=3..7): box family; rims of blocks; codimension of the face-translation stabiliser')
    for L in range(3, 8):
        t1 = time.time()
        G = Grid(L)
        N = size_formula(G)
        boxes = all_boxes(L)
        maxrim = 0
        nblocks = 0
        hist = {}
        best = None
        for box in boxes:
            for (j, side, edges, signs) in box_blocks(G, box):
                rim, _ = curl_support(G, edges, signs)
                nblocks += 1
                r = len(rim)
                hist[r] = hist.get(r, 0) + 1
                if r > maxrim:
                    maxrim = r
                    best = (box, j, side)
        # rims along the natural halving chain V -> half -> quarter -> eighth
        h = (L - 1) // 2
        chain = [((0, L - 1), (0, L - 1), (0, L - 1)), ((0, h), (0, L - 1), (0, L - 1)),
                 ((0, h), (0, h), (0, L - 1)), ((0, h), (0, h), (0, h))]
        chain_rims = []
        for box in chain:
            chain_rims.append([len(curl_support(G, ed, sg)[0]) for (_, _, ed, sg) in box_blocks(G, box)])
        log('L=%d: N_L=%d (log_3 N = %.1f); boxes %d; blocks %d; max rim %d (at %s); blocks with rim >= L-1: %d' % (
            L, N, __import__('math').log(N, 3), len(boxes), nblocks, maxrim, best,
            sum(c for r, c in hist.items() if r >= L - 1)))
        log('      halving chain V, half, quarter, eighth: block rims %s' % chain_rims)
        if L <= 5:
            sample = []
            for box in chain[1:] + rng.sample(boxes, 6):
                for blk in box_blocks(G, box):
                    sample.append((box, blk))
            sample = sample[:14]
            okall = True
            out = []
            for box, (j, side, edges, signs) in sample:
                rim, _ = curl_support(G, edges, signs)
                rk, nc = codim_face_stabiliser(G, box_vertices(G, box), edges, signs, rng)
                out.append((len(edges), len(rim), rk))
                okall &= (rk == 2 * len(rim))
            log('      sampled blocks (|beta|, rim, codim): %s; codim = 2*rim in all: %s' % (out, okall))
        log('      time %.1fs' % (time.time() - t1))
    log('\ntotal time %.1fs' % (time.time() - T0))


if __name__ == '__main__':
    main()
