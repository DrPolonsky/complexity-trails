#!/usr/bin/env python3
"""Audit of A-13 (first audit).  Independent code; it does not import or read
checks/A-13_heisenberg_scheme_check.py.

Built from the definitions of the unrefereed preprint doi 10.83295/w6f2-js7n
(read in the PDF: Section 2.1 eq. (5),(6); Section 2.2 eq. (8); Section 3.1
eq. (10),(12); Lemma 6).

Part A (L=2).  Configurations at each vertex; sections over every subcube
  region C of the 2x2x2 grid enumerated by backtracking; R_beta = restrictions
  of sections to each boundary block beta (edges of one direction on one side).
  S_0 = {l in R_beta : sigma(l) = 0}, sigma(l) = sum_e s_e z_e, s_e the
  incidence sign at the endpoint in C.  Orbit of S_0 under H and under K by
  breadth-first search.  Generators of K: a basis of ker(boundary) found by
  Gaussian elimination (not the face cycles).  Generators of H: elementary
  face translations, the K basis, and five random elements.  Compared with
  3^[rim>0] * 9^rim.  Done for b = 0 and for b = 1_{(0,0,0)}.
Part B (L=2..7, quarter box up to L=40).  Rims of all blocks of all boxes.
Part C (L=3..6).  For every block of every box: the exact codimension of the
  face translations a with sigma(h_{a,0} l) - sigma(l) = 0 for all l in R_beta,
  computed from the tie classes of the face coordinates (no sampling); and
  whether phi_beta restricted to K is nonzero (rank test against a K basis).
Part D (item 3 of the audit).  Contact rims for other hierarchies of
  connected regions: slabs then rows then points; corner-cap onion with
  sheets; vertex peeling; boxes.  A contact is E(C, D) for a region C and
  an ancestor-sibling D.
"""
import itertools
import random
import sys
import time

P = 3
TWO = 2  # 1/2 in F_3


def log(*a):
    print(*a)
    sys.stdout.flush()


# ------------------------------------------------------------------ grid
class Box:
    def __init__(self, L):
        self.L = L
        self.verts = [(x, y, z) for x in range(L) for y in range(L) for z in range(L)]
        self.vi = {v: n for n, v in enumerate(self.verts)}
        self.edges = []
        for v in self.verts:
            for d in range(3):
                if v[d] + 1 < L:
                    self.edges.append((v, d))
        self.ei = {e: n for n, e in enumerate(self.edges)}
        self.faces = []
        self.cf = []  # list of dict edge-index -> coefficient
        for v in self.verts:
            for (i, j) in ((0, 1), (0, 2), (1, 2)):
                if v[i] + 1 < L and v[j] + 1 < L:
                    vi_ = sh(v, i)
                    vj_ = sh(v, j)
                    # traversal +i, +j, -i, -j from the lower corner v
                    c = {self.ei[(v, i)]: 1, self.ei[(vi_, j)]: 1,
                         self.ei[(vj_, i)]: -1 % P, self.ei[(v, j)]: -1 % P}
                    self.faces.append((v, i, j))
                    self.cf.append(c)
        self.Fe = [[] for _ in self.edges]
        for f, c in enumerate(self.cf):
            for e in c:
                self.Fe[e].append(f)
        self.head = [self.vi[sh(v, d)] for (v, d) in self.edges]
        self.tail = [self.vi[v] for (v, d) in self.edges]
        self.inc = [[] for _ in self.verts]
        for e in range(len(self.edges)):
            self.inc[self.tail[e]].append(e)
            self.inc[self.head[e]].append(e)
        self.Fv = []
        for x in range(len(self.verts)):
            s = set()
            for e in self.inc[x]:
                s.update(self.Fe[e])
            self.Fv.append(sorted(s))

    def eps(self, x, e):
        if self.head[e] == x:
            return 1
        if self.tail[e] == x:
            return P - 1
        return 0


def sh(v, d, s=1):
    w = list(v)
    w[d] += s
    return tuple(w)


def omega(p, q):
    return (p[0] * q[1] - p[1] * q[0]) % P


VEC = [(a, b) for a in range(P) for b in range(P)]


# --------------------------------------------------------- linear algebra
def nullspace_mod3(rows, ncols):
    """rows: list of lists (equations).  Returns a basis of {x : rows x = 0}."""
    M = [list(r) for r in rows]
    piv_cols = []
    r = 0
    for c in range(ncols):
        p = None
        for i in range(r, len(M)):
            if M[i][c] % P:
                p = i
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 if M[r][c] % P == 1 else 2
        M[r] = [(t * inv) % P for t in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % P:
                fac = M[i][c]
                M[i] = [(a - fac * b) % P for a, b in zip(M[i], M[r])]
        piv_cols.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for fc in free:
        x = [0] * ncols
        x[fc] = 1
        for i, pc in enumerate(piv_cols):
            x[pc] = (-M[i][fc]) % P
        basis.append(x)
    return basis


def rank_mod3(rows, ncols):
    return ncols - len(nullspace_mod3(rows, ncols)) if rows else 0


def K_basis(G):
    rows = []
    for x in range(len(G.verts)):
        rows.append([G.eps(x, e) for e in range(len(G.edges))])
    return nullspace_mod3(rows, len(G.edges))


# --------------------------------------------------------------- blocks
def boundary_blocks(G, region):
    """Blocks of a region = boundary edges grouped by (direction, side).
    Returns list of (key, [edges], [signs])."""
    R = set(region)
    blocks = {}
    for e, (v, d) in enumerate(G.edges):
        t, h = G.tail[e], G.head[e]
        if (t in R) != (h in R):
            inner = t if t in R else h
            key = (d, 'high' if inner == t else 'low')
            blocks.setdefault(key, ([], []))
            blocks[key][0].append(e)
            blocks[key][1].append(G.eps(inner, e))
    return [(k, v[0], v[1]) for k, v in sorted(blocks.items())]


def rim_of(G, edges, signs):
    phi = {}
    for e, s in zip(edges, signs):
        phi[e] = (phi.get(e, 0) + s) % P
    faces = set()
    for e in phi:
        faces.update(G.Fe[e])
    return sorted(f for f in faces if sum(G.cf[f][e] * phi.get(e, 0) for e in G.cf[f]) % P)


def contact(G, C, D):
    """Edges between C and D with the incidence sign at the endpoint in C."""
    Cs, Ds = set(C), set(D)
    small, other, small_is_C = (Cs, Ds, True) if len(Cs) <= len(Ds) else (Ds, Cs, False)
    edges, signs = [], []
    for x in small:
        for e in G.inc[x]:
            y = G.head[e] if G.tail[e] == x else G.tail[e]
            if y in other:
                c_end = x if small_is_C else y
                edges.append(e)
                signs.append(G.eps(c_end, e))
    return edges, signs


def box_vertices(G, box):
    return [G.vi[(x, y, z)] for x in range(box[0][0], box[0][1] + 1)
            for y in range(box[1][0], box[1][1] + 1) for z in range(box[2][0], box[2][1] + 1)]


def all_boxes(L):
    iv = [(a, b) for a in range(L) for b in range(a, L)]
    return [(p, q, r) for p in iv for q in iv for r in iv]


# ------------------------------------------- Part A: sections, orbits, L=2
def configurations(G, x, b):
    """All configuration atoms at vertex x: dict edge -> (u-tuple over Fe[e], z)."""
    out = []
    Fv = G.Fv[x]
    inc = G.inc[x]
    for us in itertools.product(VEC, repeat=len(Fv)):
        um = dict(zip(Fv, us))
        for zs in itertools.product(range(P), repeat=len(inc) - 1):
            # last scalar determined by the divergence equation
            partial = sum(G.eps(x, e) * z for e, z in zip(inc[:-1], zs)) % P
            el = inc[-1]
            zl = ((b - partial) * G.eps(x, el)) % P  # eps = +-1 is its own inverse
            zall = list(zs) + [zl]
            assert sum(G.eps(x, e) * z for e, z in zip(inc, zall)) % P == b % P
            out.append({e: (tuple(um[f] for f in G.Fe[e]), z) for e, z in zip(inc, zall)})
    return out


def restrictions(G, region, beta_edges, b):
    """Set of restrictions to beta of sections over the region."""
    R = list(region)
    Rs = set(R)
    confs = {x: configurations(G, x, b[x]) for x in R}
    # order the region by BFS so that each vertex after the first has a placed neighbour
    order = [R[0]]
    seen = {R[0]}
    while len(order) < len(R):
        for x in list(order):
            for e in G.inc[x]:
                y = G.head[e] if G.tail[e] == x else G.tail[e]
                if y in Rs and y not in seen:
                    seen.add(y)
                    order.append(y)
    internal = [e for e in range(len(G.edges)) if G.tail[e] in Rs and G.head[e] in Rs]
    # index configurations at each vertex by their states on internal edges to earlier vertices
    pos = {x: n for n, x in enumerate(order)}
    back = {}
    idx = {}
    for x in order:
        back[x] = [e for e in G.inc[x] if e in internal and
                   pos[G.head[e] if G.tail[e] == x else G.tail[e]] < pos[x]]
        d = {}
        for c in confs[x]:
            d.setdefault(tuple(c[e] for e in back[x]), []).append(c)
        idx[x] = d
    inner = {}
    for e in beta_edges:
        inner[e] = G.tail[e] if G.tail[e] in Rs else G.head[e]
    out = set()
    chosen = {}

    def rec(n):
        if n == len(order):
            out.add(tuple(chosen[inner[e]][e] for e in beta_edges))
            return
        x = order[n]
        key = []
        for e in back[x]:
            y = G.head[e] if G.tail[e] == x else G.tail[e]
            key.append(chosen[y][e])
        for c in idx[x].get(tuple(key), []):
            chosen[x] = c
            rec(n + 1)
        del chosen[x]

    rec(0)
    return out


def act_state(G, e, st, a, k):
    u, z = st
    nu = []
    corr = 0
    for f, uf in zip(G.Fe[e], u):
        af = a.get(f, (0, 0))
        nu.append(((uf[0] + af[0]) % P, (uf[1] + af[1]) % P))
        corr += G.cf[f][e] * omega(af, uf)
    return (tuple(nu), (z + k.get(e, 0) + TWO * corr) % P)


def orbit(G, beta, Sset, gens):
    """Breadth-first orbit of the set Sset of labellings of beta.  Each
    generator is tabulated once per edge of beta (state index -> state index)."""
    states = {}
    for e in beta:
        lst = [(u, z) for u in itertools.product(VEC, repeat=len(G.Fe[e])) for z in range(P)]
        states[e] = (lst, {s: n for n, s in enumerate(lst)})
    tabs = []
    for (a, k) in gens:
        tabs.append([[states[e][1][act_state(G, e, s, a, k)] for s in states[e][0]] for e in beta])
    start = frozenset(tuple(states[e][1][st] for e, st in zip(beta, lab)) for lab in Sset)
    seen = {start}
    front = [start]
    pos = list(range(len(beta)))
    while front:
        nxt = []
        for s in front:
            for tab in tabs:
                t = frozenset(tuple(tab[p][lab[p]] for p in pos) for lab in s)
                if t not in seen:
                    seen.add(t)
                    nxt.append(t)
        front = nxt
    return len(seen)


def part_A(rng):
    log('== Part A (L=2): sections, restrictions, orbits of S_0 (independent code)')
    G = Box(2)
    Kb = K_basis(G)
    log('|V|=%d |E|=%d |F|=%d dim K=%d (expected |E|-|V|+1=%d)' % (
        len(G.verts), len(G.edges), len(G.faces), len(Kb), len(G.edges) - len(G.verts) + 1))
    gensK = [({}, {e: c for e, c in enumerate(k) if c}) for k in Kb]
    gensH = []
    for f in range(len(G.faces)):
        for t in ((1, 0), (0, 1)):
            gensH.append(({f: t}, {}))
    gensH += gensK
    for _ in range(5):
        a = {f: (rng.randrange(P), rng.randrange(P)) for f in range(len(G.faces))}
        coeffs = [rng.randrange(P) for _ in Kb]
        k = {}
        for c, kv in zip(coeffs, Kb):
            for e, t in enumerate(kv):
                if t:
                    k[e] = (k.get(e, 0) + c * t) % P
        gensH.append((a, k))
    for bname, b, every in (('b = 0', [0] * 8, 1), ('b = 1_(0,0,0)', [1] + [0] * 7, 4)):
        # for the second charge, orbits on every 4th block of each kind only (time)
        t0 = time.time()
        rows = {}
        count = {}
        for box in all_boxes(2):
            reg = box_vertices(G, box)
            dim = sum(1 for (lo, hi) in box if lo != hi)
            if dim == 3:
                continue
            for key, edges, signs in boundary_blocks(G, reg):
                count[dim] = count.get(dim, 0) + 1
                if (count[dim] - 1) % every:
                    continue
                Rb = restrictions(G, reg, edges, b)
                S0 = [lab for lab in Rb if sum(s * st[1] for s, st in zip(signs, lab)) % P == 0]
                rim = len(rim_of(G, edges, signs))
                oH = orbit(G, edges, S0, gensH)
                oK = orbit(G, edges, S0, gensK)
                pred = (3 if rim > 0 else 1) * 9 ** rim
                rows.setdefault((dim, len(edges)), []).append((len(Rb), len(S0), rim, oH, oK, pred))
        nb = sum(len(v) for v in rows.values())
        log('%s: %d blocks' % (bname, nb))
        for kk in sorted(rows):
            vals = sorted(set(rows[kk]))
            log('  region dim %d, block of %d edge(s), %d blocks: (|R_beta|, |S_0|, rim, orbit_H, orbit_K, 3^[rim>0]9^rim) = %s; orbit_H = prediction in all: %s' % (
                kk[0], kk[1], len(rows[kk]), vals, all(r[3] == r[5] for r in rows[kk])))
        log('  time %.1fs' % (time.time() - t0))


# --------------------------------------------- Part B: rims of all boxes
def part_B():
    log('\n== Part B: rims of all blocks of all boxes')
    for L in range(2, 8):
        G = Box(L)
        mx, arg, nb = 0, None, 0
        for box in all_boxes(L):
            for key, edges, signs in boundary_blocks(G, box_vertices(G, box)):
                r = len(rim_of(G, edges, signs))
                nb += 1
                if r > mx:
                    mx, arg = r, (box, key)
        h = (L - 1) // 2
        chain = [((0, h), (0, L - 1), (0, L - 1)), ((0, h), (0, h), (0, L - 1)), ((0, h), (0, h), (0, h))]
        cr = [[len(rim_of(G, ed, sg)) for (_, ed, sg) in boundary_blocks(G, box_vertices(G, bx))] for bx in chain]
        log('L=%d: boxes %d, blocks %d, max rim %d (4(L-2)=%d, 2L=%d) at %s; half, quarter, eighth rims %s' % (
            L, len(all_boxes(L)), nb, mx, 4 * (L - 2), 2 * L, arg, cr))
    out = []
    for L in list(range(2, 21)) + [30, 40]:
        G = Box(L)
        h = (L - 1) // 2
        q = ((0, h), (0, h), (0, L - 1))
        rims = [len(rim_of(G, ed, sg)) for (_, ed, sg) in boundary_blocks(G, box_vertices(G, q))]
        out.append((L, rims))
    log('quarter box ((0,h),(0,h),(0,L-1)), h=(L-1)//2: block rims by L: %s' % out)
    log('quarter rims equal [L, L] for every L listed: %s' % all(r == [L, L] for L, r in out))


# ------------------------------- Part C: exact codimension of the stabiliser
def tie_groups(G, Cs, beta, f):
    """Tie classes, inside face f, of the face coordinates u_{e,f} for e in beta.
    Two edges of f share their f-coordinate in every section over C when they
    are joined through vertices of C along edges of f (an edge of f at a
    vertex x of C carries the configuration's common coordinate u_f at x)."""
    fe = list(G.cf[f].keys())
    parent = {e: e for e in fe}

    def find(e):
        while parent[e] != e:
            parent[e] = parent[parent[e]]
            e = parent[e]
        return e
    # edges of f meeting at a vertex of C are tied there
    for e1, e2 in itertools.combinations(fe, 2):
        common = {G.tail[e1], G.head[e1]} & {G.tail[e2], G.head[e2]}
        if common and next(iter(common)) in Cs:
            parent[find(e1)] = find(e2)
    groups = {}
    for e in beta:
        if e in G.cf[f]:
            groups.setdefault(find(e), []).append(e)
    return list(groups.values())


def codim_stab(G, region, edges, signs):
    """Exact codimension in C_F of {a : sigma(h_{a,0} l) = sigma(l) for all l in R_beta}.
    sigma(h_{a,0} l) - sigma(l) = (1/2) sum_e s_e sum_f c^f_e omega(a_f, u_{e,f}).
    The u-variables of R_beta are free per (face, tie class), so the change
    vanishes identically iff a_f = 0 for every face f having a tie class with
    nonzero coefficient sum."""
    Cs = set(region)
    sgn = dict(zip(edges, signs))
    faces = set()
    for e in edges:
        faces.update(G.Fe[e])
    bad = 0
    for f in faces:
        for grp in tie_groups(G, Cs, edges, f):
            if sum(sgn[e] * G.cf[f][e] for e in grp) % P:
                bad += 1
                break
    return 2 * bad


def phi_on_K_nonzero(G, edges, signs, Kb):
    sgn = dict(zip(edges, signs))
    return any(sum(sgn.get(e, 0) * t for e, t in enumerate(k)) % P for k in Kb)


def part_C():
    log('\n== Part C: exact codimension of the face-translation stabiliser of S_c, all blocks of all boxes')
    for L in range(3, 7):
        t0 = time.time()
        G = Box(L)
        Kb = K_basis(G) if L <= 5 else None
        nb = ok = okK = 0
        mism = []
        for box in all_boxes(L):
            reg = box_vertices(G, box)
            for key, edges, signs in boundary_blocks(G, reg):
                r = len(rim_of(G, edges, signs))
                cd = codim_stab(G, reg, edges, signs)
                nb += 1
                if cd == 2 * r:
                    ok += 1
                else:
                    mism.append((box, key, r, cd))
                if Kb is not None:
                    if phi_on_K_nonzero(G, edges, signs, Kb) == (r > 0):
                        okK += 1
        log('L=%d: blocks %d; codim = 2*rim in %d; phi|K != 0 iff rim > 0 in %s; mismatches %s; %.1fs' % (
            L, nb, ok, okK if Kb is not None else 'not run', mism[:3], time.time() - t0))


# -------------------------------- Part D: other hierarchies (audit item 3)
def hierarchy_report(G, name, tree):
    """tree: nested tuples (region_vertex_list, child0, child1) or (region,) for leaves.
    For each region, its ancestor-siblings; contacts E(C, D); their rims."""
    maxrim = 0
    argmax = None
    maxcontacts = 0
    stack = [(tree, [])]
    nreg = 0
    while stack:
        node, sibs = stack.pop()
        reg = node[0]
        nreg += 1
        ncont = 0
        for D in sibs:
            ed, sg = contact(G, reg, D)
            if ed:
                ncont += 1
                r = len(rim_of(G, ed, sg))
                if r > maxrim:
                    maxrim, argmax = r, (len(reg), len(D))
        maxcontacts = max(maxcontacts, ncont)
        if len(node) == 3:
            c0, c1 = node[1], node[2]
            stack.append((c0, sibs + [c1[0]]))
            stack.append((c1, sibs + [c0[0]]))
    return nreg, maxrim, argmax, maxcontacts


def connected(G, reg):
    Rs = set(reg)
    start = reg[0]
    seen = {start}
    st = [start]
    while st:
        x = st.pop()
        for e in G.inc[x]:
            y = G.head[e] if G.tail[e] == x else G.tail[e]
            if y in Rs and y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen) == len(Rs)


def all_connected(G, tree):
    st = [tree]
    while st:
        n = st.pop()
        if not connected(G, n[0]):
            return False
        if len(n) == 3:
            st += [n[1], n[2]]
    return True


def box_tree(G, box, rule):
    """Binary hierarchy of boxes below `box`.  rule(box) -> direction to halve."""
    reg = box_vertices(G, box)
    if len(reg) == 1:
        return (reg,)
    d = rule(box)
    lo, hi = box[d]
    mid = (lo + hi) // 2
    b0 = list(box)
    b1 = list(box)
    b0[d] = (lo, mid)
    b1[d] = (mid + 1, hi)
    return (reg, box_tree(G, tuple(b0), rule), box_tree(G, tuple(b1), rule))


def longest(box):
    return max(range(3), key=lambda t: box[t][1] - box[t][0])


def z_then_y_then_x(box):
    for d in (2, 1, 0):
        if box[d][1] > box[d][0]:
            return d


def onion(G):
    """V = [0,L)^3 -> [0,L-1)^3 and the shell {max = L-1}; recursively.  A shell
    {max = m} is split into its face x=m and the rest; the rest into its face
    y=m and the face z=m; each face, a 2D box, by halving its longest side."""
    L = G.L

    def shell(m):
        Fx = ((m, m), (0, m), (0, m))
        Fy = ((0, m - 1), (m, m), (0, m))
        Fz = ((0, m - 1), (0, m - 1), (m, m))
        tx = box_tree(G, Fx, longest)
        ty = box_tree(G, Fy, longest)
        tz = box_tree(G, Fz, longest)
        rest = (ty[0] + tz[0], ty, tz)
        return (tx[0] + rest[0], tx, rest)

    def cube(m):  # [0,m)^3
        reg = box_vertices(G, ((0, m - 1), (0, m - 1), (0, m - 1)))
        if m == 1:
            return (reg,)
        return (reg, cube(m - 1), shell(m - 1))
    return cube(L)


def peel(G):
    V = G.verts
    order = sorted(range(len(V)), key=lambda i: V[i])
    node = ([order[-1]],)
    for k in range(len(order) - 2, -1, -1):
        node = (order[k:], ([order[k]],), node)
    return node


def part_D():
    log('\n== Part D: contact rims of other hierarchies of connected regions')
    log('   (max contact rim r_c; max number of contacts per region k_c; max block rim >= r_c / k_c)')
    for L in (4, 6, 8, 10, 12, 16):
        G = Box(L)
        full = ((0, L - 1), (0, L - 1), (0, L - 1))
        fams = [
            ('slabs, rows, points', box_tree(G, full, z_then_y_then_x)),
            ('boxes, longest side halved', box_tree(G, full, longest)),
            ('corner-cap onion with sheets', onion(G)),
        ]
        if L <= 10:
            fams.append(('vertex peeling (lex order)', peel(G)))
        for name, tree in fams:
            t0 = time.time()
            conn = all_connected(G, tree)
            nreg, mr, arg, mc = hierarchy_report(G, name, tree)
            log('L=%2d %-30s regions %6d all connected %s | max contact rim %3d (|C|,|D|)=%s | max contacts per region %4d | %.1fs' % (
                L, name, nreg, conn, mr, arg, mc, time.time() - t0))


def corrected_diff(G, e, s1, s2):
    """scalar coordinate of s1^{-1} s2 in P_e, preprint eq. (7)."""
    (u, z), (u2, z2) = s1, s2
    return (z2 - z - TWO * sum(G.cf[f][e] * omega(p, q) for f, p, q in zip(G.Fe[e], u, u2))) % P


def part_E():
    log('\n== Part E: face translations and flows are automorphisms (preprint Lemma 6), independent check')
    for L in range(2, 8):
        G = Box(L)
        ok = all(sum(G.eps(x, e) * c for e, c in G.cf[f].items()) % P == 0
                 for f in range(len(G.faces)) for x in range(len(G.verts)))
        log('L=%d: boundary of every face vector is 0: %s' % (L, ok))
    G = Box(2)
    Kb = K_basis(G)
    gens = [({f: t}, {}) for f in range(len(G.faces)) for t in ((1, 0), (0, 1))]
    gens += [({}, {e: c for e, c in enumerate(k) if c}) for k in Kb]
    for b in ([0] * 8, [1] + [0] * 7):
        confs = {x: configurations(G, x, b[x]) for x in range(8)}
        keys = {x: set(tuple(sorted(c.items())) for c in confs[x]) for x in range(8)}
        bad_conf = bad_z = 0
        for (a, k) in gens:
            for x in range(8):
                for c in confs[x]:
                    img = tuple(sorted((e, act_state(G, e, st, a, k)) for e, st in c.items()))
                    if img not in keys[x]:
                        bad_conf += 1
            for e in range(len(G.edges)):
                sts = [(u, z) for u in itertools.product(VEC, repeat=len(G.Fe[e])) for z in range(P)]
                for s1 in sts:
                    i1 = act_state(G, e, s1, a, k)
                    for s2 in sts[::7]:
                        if corrected_diff(G, e, s1, s2) != corrected_diff(G, e, i1, act_state(G, e, s2, a, k)):
                            bad_z += 1
        log('L=2, b=%s: %d generators; configurations not mapped to configurations: %d; Z_delta violations (every 7th partner): %d' % (
            b, len(gens), bad_conf, bad_z))


def main():
    t0 = time.time()
    rng = random.Random(77713)
    log('audit A-13: independent check; python %s' % sys.version.split()[0])
    parts = sys.argv[1] if len(sys.argv) > 1 else 'ABCD'
    if 'A' in parts:
        part_A(rng)
    if 'B' in parts:
        part_B()
    if 'C' in parts:
        part_C()
    if 'D' in parts:
        part_D()
    if 'E' in parts:
        part_E()
    log('\ntotal %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
