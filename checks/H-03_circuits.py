"""H-03, part 3: natural symmetric XOR-circuits over Q_n, n = 2..5, and the
parameters of the gap table of Pago 2023 (arXiv 2302.05426, Thms 67 and 68).

Run: python3 -I checks/H-03_circuits.py > checks/H-03_circuits.log

Definitions used (statement sheet notes/h/H-01-statement-sheet.md, Section 3):
- An XOR-circuit over G: connected DAG, unique root (no parents), leaves (no
  children) carry an injective labelling by edges of G; internal nodes are XOR gates.
- X(leaf) = {label}; X(g) = symmetric difference of X(h) over the children h.
- Sensitivity = |X(root)|. Checked against Lemma 77: leaf l is sensitive iff the
  number of root-to-l paths is odd.
- Fan-in dimension of g (Def 20) = rank of the matrix with rows chi(X(h)), h a child
  of g; for a leaf, rank of chi({label}) = 1. Of the circuit: max over gates. We
  print the max over internal gates. Restricted fan-in dimension: dim of
  {M(g) v : v in cycle space Z} = dim(span{X(h)} + B) - dim B with B = Z^perp the
  cut space.
- Gamma acts on circuits by relabelling leaves. gamma extends to C if there is a DAG
  automorphism sigma with label(sigma l) = gamma(label l) on leaves. Aut(C) = the set
  of such sigma. If no two gates have the same set of children (checked; reported as
  "child sets distinct"), each sigma is determined by gamma, and is computed bottom
  up; then this computation of Aut(C) is exact.
- Orbit of C under Gamma = |Gamma| / |{gamma that extend}|.
- Children per orbit: max over wires (h parent, g child) of |{sigma g : sigma in
  Aut(C), sigma h = h}|; parents per orbit: max of |{sigma h : sigma g = g}|.
- Stab_n(g) = {pi in Sym_n : pi extends to some sigma with sigma g = g}; SP and SP_A
  as in sheet Section 3 (coarsest (alternating) supporting partition).
Gamma is Sym_n (as in Thm 68) and Aut(Q_n) = F_2^n x| Sym_n (as in Thm 67).
Plain Python.
"""
from itertools import permutations, combinations, product
from math import factorial, comb


# ---------------- hypercube and group ----------------------------------------
def setup(n):
    edges = [(u, i) for u in range(1 << n) for i in range(n) if not (u >> i) & 1]
    eidx = {e: k for k, e in enumerate(edges)}
    return edges, eidx


def vmap(pi, t, v, n):
    w = 0
    for i in range(n):
        if (v >> i) & 1:
            w |= 1 << pi[i]
    return w ^ t


def group(n, edges, eidx, translations):
    G = []
    for pi in permutations(range(n)):
        for t in (range(1 << n) if translations else [0]):
            perm = []
            for (u, i) in edges:
                a = vmap(pi, t, u, n)
                j = pi[i]
                lo = a if not (a >> j) & 1 else a ^ (1 << j)
                perm.append(eidx[(lo, j)])
            G.append((pi, t, perm))
    return G


# ---------------- F_2 linear algebra on ints --------------------------------
def rank(vecs):
    piv = {}
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return len(piv), piv


def kernel_basis(rows, m):
    _, piv = rank(rows)
    keys = sorted(piv)
    for h in keys:
        for h2 in keys:
            if h2 != h and (piv[h2] >> h) & 1:
                piv[h2] ^= piv[h]
    free = [k for k in range(m) if k not in piv]
    out = []
    for f in free:
        x = 1 << f
        for p, r in piv.items():
            if (r >> f) & 1:
                x |= 1 << p
        out.append(x)
    return out


# ---------------- supporting partitions ----------------------------------------
def set_partitions(s):
    s = list(s)
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for k in range(len(p)):
            yield p[:k] + [[first] + p[k]] + p[k + 1:]


def gens_ok(H, part, alternating, n):
    for P in part:
        if alternating and len(P) >= 5:
            for a, b, c in combinations(P, 3):
                g = list(range(n)); g[a], g[b], g[c] = b, c, a
                if tuple(g) not in H:
                    return False
        else:
            for a, b in combinations(P, 2):
                g = list(range(n)); g[a], g[b] = b, a
                if tuple(g) not in H:
                    return False
    return True


def refines(p, q):
    return all(any(set(P) <= set(Q) for Q in q) for P in p)


SPCACHE = {}


def coarsest_sp(H, n, alternating):
    key = (frozenset(H), n, alternating)
    if key in SPCACHE:
        return SPCACHE[key]
    good = [p for p in set_partitions(range(n)) if gens_ok(H, p, alternating, n)]
    top = [p for p in good if all(refines(q, p) for q in good)]
    assert len(top) == 1
    r = tuple(sorted(tuple(sorted(P)) for P in top[0]))
    SPCACHE[key] = r
    return r


def shape(p):
    return tuple(sorted((len(P) for P in p), reverse=True))


# ---------------- circuit families -------------------------------------------
class Circuit:
    def __init__(self, name):
        self.name = name
        self.children = []   # list of lists of node ids
        self.label = {}      # leaf node -> edge index
        self.key = []        # descriptive key per node

    def node(self, key):
        self.children.append([])
        self.key.append(key)
        return len(self.children) - 1


def build_leaves(C, edges):
    leaf = {}
    for k, e in enumerate(edges):
        v = C.node(("edge", e))
        C.label[v] = k
        leaf[e] = v
    return leaf


def fam_flat(n, edges, eidx):
    C = Circuit("F1 flat: root -> all edges")
    leaf = build_leaves(C, edges)
    r = C.node("root")
    C.children[r] = [leaf[e] for e in edges]
    return C


def fam_directions(n, edges, eidx):
    C = Circuit("F2 directions: root -> D_i -> edges of direction i")
    leaf = build_leaves(C, edges)
    r = C.node("root")
    for i in range(n):
        d = C.node(("dir", i))
        C.children[d] = [leaf[e] for e in edges if e[1] == i]
        C.children[r].append(d)
    return C


def subcube_edges(w):
    """w: tuple over {0,1,'*'}; edges (u,i) of the subcube."""
    n = len(w)
    stars = [i for i in range(n) if w[i] == '*']
    base = sum(1 << i for i in range(n) if w[i] == 1)
    out = []
    for i in stars:
        others = [j for j in stars if j != i]
        for bits in product((0, 1), repeat=len(others)):
            u = base
            for j, b in zip(others, bits):
                if b:
                    u |= 1 << j
            out.append((u, i))
    return out


def fam_subcube_dag(n, edges, eidx):
    C = Circuit("F3 subcube DAG: k-subcube -> its 2k facets; 2-subcube -> its 4 edges")
    leaf = build_leaves(C, edges)
    node = {}
    words = [w for w in product((0, 1, '*'), repeat=n) if w.count('*') >= 2]
    words.sort(key=lambda w: w.count('*'))
    for w in words:
        node[w] = C.node(("sub", w))
    for w in words:
        k = w.count('*')
        if k == 2:
            C.children[node[w]] = [leaf[e] for e in subcube_edges(w)]
        else:
            ch = []
            for i in range(n):
                if w[i] == '*':
                    for b in (0, 1):
                        w2 = list(w); w2[i] = b
                        ch.append(node[tuple(w2)])
            C.children[node[w]] = ch
    return C


def popc(v):
    return bin(v).count("1")


def fam_halved_a(n, edges, eidx):
    m = n // 2
    C = Circuit(f"F4a halved hypercube (edge version a): vertices of weight <= m-1 = {m - 1};"
                " children = up-neighbours, at weight m-1 the up-edges")
    leaf = build_leaves(C, edges)
    node = {}
    for v in range(1 << n):
        if popc(v) <= m - 1:
            node[v] = C.node(("vertex", v))
    for v in node:
        if popc(v) < m - 1:
            C.children[node[v]] = [node[v | (1 << i)] for i in range(n) if not (v >> i) & 1]
        else:
            C.children[node[v]] = [leaf[(v, i)] for i in range(n) if not (v >> i) & 1]
    return C


def fam_halved_b(n, edges, eidx):
    m = n // 2
    C = Circuit(f"F4b halved hypercube (edge version b): vertices of weight <= m = {m};"
                " children = up-neighbours, at weight m the down-edges")
    leaf = build_leaves(C, edges)
    node = {}
    for v in range(1 << n):
        if popc(v) <= m:
            node[v] = C.node(("vertex", v))
    for v in node:
        if popc(v) < m:
            C.children[node[v]] = [node[v | (1 << i)] for i in range(n) if not (v >> i) & 1]
        else:
            C.children[node[v]] = [leaf[(v ^ (1 << i), i)] for i in range(n) if (v >> i) & 1]
    return C


def fam_layer_cut(n, edges, eidx):
    k = (n - 1) // 2
    C = Circuit(f"F5 layer cut: root -> vertices of weight k = {k} -> their up-edges")
    leaf = build_leaves(C, edges)
    r = C.node("root")
    for v in range(1 << n):
        if popc(v) == k:
            g = C.node(("vertex", v))
            C.children[g] = [leaf[(v, i)] for i in range(n) if not (v >> i) & 1]
            C.children[r].append(g)
    return C


def fam_even_stars(n, edges, eidx):
    C = Circuit("F6 even stars: root -> stars of the even-weight vertices -> their edges")
    leaf = build_leaves(C, edges)
    r = C.node("root")
    for v in range(1 << n):
        if popc(v) % 2 == 0:
            g = C.node(("star", v))
            C.children[g] = [leaf[(v if not (v >> i) & 1 else v ^ (1 << i), i)] for i in range(n)]
            C.children[r].append(g)
    return C


def fam_ordered_tree(n, edges, eidx):
    """Binary recursion in the fixed coordinate order 1..n (a tree, fan-in <= 3).
    A(p) = all edges of the subcube p*...* (p a prefix of length j);
    children A(p0), A(p1), M(p) where M(p) = edges of direction j+1 in that subcube,
    split further by the later coordinates in order."""
    C = Circuit("F7 ordered binary tree (coordinate order fixed; tree, fan-in <= 3)")
    leaf = build_leaves(C, edges)

    def M(p, r):
        # edges (u, j) with u = p | 0 at j | r on the next coords | free
        j = len(p)
        rest = n - j - 1 - len(r)
        if rest == 0:
            u = sum(1 << a for a, b in enumerate(p) if b) + sum(1 << (j + 1 + a) for a, b in enumerate(r) if b)
            return leaf[(u, j)]
        g = C.node(("M", p, r))
        C.children[g] = [M(p, r + (0,)), M(p, r + (1,))]
        return g

    def A(p):
        j = len(p)
        if j == n - 1:
            return M(p, ())
        g = C.node(("A", p))
        C.children[g] = [A(p + (0,)), A(p + (1,)), M(p, ())]
        return g

    A(())
    return C


def fam_padded(n, edges, eidx):
    """F4a with its root given extra children: every 3-subcube gate of F3 (with its
    face gates below it). Each 3-subcube gate computes the empty set (each edge of a
    3-cube lies in two of its faces), so X(root) and the root's fan-in dimension are
    those of F4a, while the root gets many more children."""
    C = fam_halved_a(n, edges, eidx)
    C.name = "F8 F4a padded: root also -> all 3-subcube gates (-> faces -> edges)"
    if n < 3:
        return C
    leaf = {C.key[v][1]: v for v in range(len(C.key)) if isinstance(C.key[v], tuple) and C.key[v][0] == "edge"}
    root = [v for v in range(len(C.key)) if C.key[v] == ("vertex", 0)][0]
    face = {}
    for w in product((0, 1, '*'), repeat=n):
        if w.count('*') == 2:
            face[w] = C.node(("sub", w))
            C.children[face[w]] = [leaf[e] for e in subcube_edges(w)]
    for w in product((0, 1, '*'), repeat=n):
        if w.count('*') == 3:
            g = C.node(("sub", w))
            for i in range(n):
                if w[i] == '*':
                    for b in (0, 1):
                        w2 = list(w); w2[i] = b
                        C.children[g].append(face[tuple(w2)])
            C.children[root].append(g)
    return C


FAMILIES = [fam_flat, fam_directions, fam_subcube_dag, fam_halved_a, fam_halved_b,
            fam_layer_cut, fam_even_stars, fam_ordered_tree, fam_padded]


# ---------------- analysis ----------------------------------------------------
def analyse(C, n, edges, G, Bpiv, gname, out):
    N = len(C.children)
    parents = [[] for _ in range(N)]
    for g in range(N):
        for h in C.children[g]:
            parents[h].append(g)
    roots = [g for g in range(N) if not parents[g]]
    leaves = [g for g in range(N) if not C.children[g]]
    # drop isolated unused leaves (edges that are not inputs of this circuit)
    used = set()
    stack = [g for g in roots if C.children[g]]
    while stack:
        g = stack.pop()
        if g in used:
            continue
        used.add(g)
        stack.extend(C.children[g])
    roots = [g for g in roots if g in used]
    assert len(roots) == 1, "unique root"
    root = roots[0]
    nodes = sorted(used)
    leaves = [g for g in nodes if not C.children[g]]
    gates = [g for g in nodes if C.children[g]]
    labels = [C.label[l] for l in leaves]
    assert len(set(labels)) == len(labels), "injective labelling"
    # heights (topological order)
    height = {}
    for g in sorted(nodes, key=lambda g: 0):
        pass

    def ht(g):
        if g in height:
            return height[g]
        h = 0 if not C.children[g] else 1 + max(ht(c) for c in C.children[g])
        height[g] = h
        return h
    for g in nodes:
        ht(g)
    topo = sorted(nodes, key=lambda g: height[g])
    # X(g)
    X = {}
    for g in topo:
        if not C.children[g]:
            X[g] = 1 << C.label[g]
        else:
            x = 0
            for h in C.children[g]:
                x ^= X[h]
            X[g] = x
    sens = popc(X[root])
    # Lemma 77 check
    paths = {g: 0 for g in nodes}
    paths[root] = 1
    for g in reversed(topo):
        for h in C.children[g]:
            paths[h] += paths[g]
    lemma77 = all(((paths[l] % 2) == 1) == bool((X[root] >> C.label[l]) & 1) for l in leaves)
    # fan-in dimension
    fdim = {g: rank([X[h] for h in C.children[g]])[0] for g in gates}
    dimB = len(Bpiv)
    rdim = {}
    for g in gates:
        r, _ = rank(list(Bpiv.values()) + [X[h] for h in C.children[g]])
        rdim[g] = r - dimB
    # distinct child sets
    cs = {}
    distinct = True
    for g in gates:
        k = frozenset(C.children[g])
        if k in cs:
            distinct = False
        cs[k] = g
    # induced automorphisms
    label_to_leaf = {C.label[l]: l for l in leaves}
    sigmas = []
    for (pi, t, perm) in G:
        s = {}
        ok = True
        for g in topo:
            if not C.children[g]:
                e2 = perm[C.label[g]]
                if e2 not in label_to_leaf:
                    ok = False
                    break
                s[g] = label_to_leaf[e2]
            else:
                k = frozenset(s[h] for h in C.children[g])
                if k not in cs:
                    ok = False
                    break
                s[g] = cs[k]
        if ok:
            sigmas.append((pi, t, s))
    orbit = len(G) // len(sigmas)
    # per-gate stabilizers, child and parent orbits
    max_child_orb = 0
    max_par_orb = 0
    p2_viol = []        # one entry per pair (gate h, child orbit of h) with the orbit larger than fan-in dim of h
    p2_indep_ok = True  # in every child orbit with distinct X's, are they independent?
    sp_profile = {}
    root_sp = None
    stab_of = {}
    for g in nodes:
        stab_of[g] = [s for s in sigmas if s[2][g] == g]
    for h in gates:
        st = stab_of[h]
        seen = set()
        for g in C.children[h]:
            if g in seen:
                continue
            orb = {s[2][g] for s in st}
            seen |= orb
            max_child_orb = max(max_child_orb, len(orb))
            xs = [X[g2] for g2 in orb]
            if len(orb) > fdim[h]:
                p2_viol.append((h, len(orb), fdim[h], len(set(xs)), rank(xs)[0]))
            if len(set(xs)) == len(xs) and 0 not in xs and rank(xs)[0] < len(xs):
                p2_indep_ok = False
    for g in nodes:
        st = stab_of[g]
        seen = set()
        for h in parents[g]:
            if h not in used or h in seen:
                continue
            orb = {s[2][h] for s in st}
            seen |= orb
            max_par_orb = max(max_par_orb, len(orb))
    for g in gates:
        H = set(s[0] for s in stab_of[g] if s[1] == 0)
        sp = coarsest_sp(H, n, True)
        sh = shape(sp)
        sp_profile[sh] = sp_profile.get(sh, 0) + 1
        if g == root:
            root_sp = (coarsest_sp(H, n, False), sp)
    # balance of sensitive edges: min(#ones, #zeros) over both endpoints
    bal = {}
    for l in leaves:
        if (X[root] >> C.label[l]) & 1:
            u, i = edges[C.label[l]]
            b = min(popc(u), n - popc(u ^ (1 << i)))
            bal[b] = bal.get(b, 0) + 1
    fmt = lambda p: "{" + ",".join("{" + "".join(str(a + 1) for a in P) + "}" for P in p) + "}"
    out.append(
        f"  [{gname}] gates {len(gates)}, leaves {len(leaves)}, depth {height[root]}, child sets distinct {distinct},"
        f" |Gamma| {len(G)}, extending {len(sigmas)}, orbit of C {orbit}\n"
        f"      sensitivity {sens} of {len(edges)} (Lemma 77 parity check {lemma77});"
        f" balance min(ones,zeros) of sensitive edges -> count: {dict(sorted(bal.items()))}\n"
        f"      max fan-in {max(len(C.children[g]) for g in gates)}, max fan-out {max(len([p for p in parents[g] if p in used]) for g in nodes)},"
        f" fan-in dim (max over gates) {max(fdim.values())}, restricted fan-in dim {max(rdim.values())},"
        f" root fan-in dim {fdim[root]}\n"
        f"      children per orbit {max_child_orb}, parents per orbit {max_par_orb};"
        f" root SP {fmt(root_sp[0])}, SP_A {fmt(root_sp[1])};"
        f" SP_A shapes over gates {dict(sorted(sp_profile.items()))}\n"
        f"      P2 test: pairs (gate, child orbit) with the orbit larger than the gate's fan-in dim: {len(p2_viol)};"
        f" gates with at least one such child orbit: {len(set(v[0] for v in p2_viol))}"
        + (f" [kinds: all X empty {sum(1 for v in p2_viol if v[3] == 1 and v[4] == 0)},"
           f" distinct but dependent {sum(1 for v in p2_viol if v[3] == v[1] and v[4] < v[1])},"
           f" other {sum(1 for v in p2_viol if not (v[3] == 1 and v[4] == 0) and not (v[3] == v[1] and v[4] < v[1]))};"
           f" (kinds counted over pairs); largest orbit/fan-in dim among them {max((v[1], v[2]) for v in p2_viol)}]" if p2_viol else "")
        + (f" (e.g. orbit {p2_viol[0][1]} > fan-in dim {p2_viol[0][2]}; distinct X {p2_viol[0][3]}, rank {p2_viol[0][4]})" if p2_viol else "")
        + f"; child orbits with distinct nonzero X all independent: {p2_indep_ok}")
    return dict(gates=len(gates), orbit=orbit, sens=sens, fdim=max(fdim.values()), rdim=max(rdim.values()),
                cpo=max_child_orb, ppo=max_par_orb, distinct=distinct, lemma77=lemma77, p2=len(p2_viol),
                p2g=len(set(v[0] for v in p2_viol)))


def main():
    print("H-03 part 3: symmetric XOR-circuits over Q_n")
    summary = []
    for n in range(2, 6):
        edges, eidx = setup(n)
        m = len(edges)
        stars = []
        for v in range(1 << n):
            x = 0
            for i in range(n):
                u = v if not (v >> i) & 1 else v ^ (1 << i)
                x |= 1 << eidx[(u, i)]
            stars.append(x)
        _, Bpiv = rank(stars)
        Gs = group(n, edges, eidx, False)
        Ga = group(n, edges, eidx, True)
        print(f"\n===== n = {n}: |E| = {m}, 2^n/n^1.5 = {2 ** n / n ** 1.5:.2f} =====")
        for fam in FAMILIES:
            C = fam(n, edges, eidx)
            print(f" {C.name}")
            out = []
            rs = analyse(C, n, edges, Gs, Bpiv, "Sym_n", out)
            ra = analyse(C, n, edges, Ga, Bpiv, "Aut(Q_n)", out)
            print("\n".join(out))
            summary.append((n, C.name.split(" ")[0], rs, ra))
    # sensitivity only (no group), n = 6..8, by Lemma 77 path parity and by X(root)
    print("\n===== sensitivity and fan-in dimension without the group, n = 6..8 =====")
    for n in range(6, 9):
        edges, eidx = setup(n)
        for fam in [fam_subcube_dag, fam_halved_a, fam_halved_b, fam_layer_cut]:
            C = fam(n, edges, eidx)
            N = len(C.children)
            par = [0] * N
            for g in range(N):
                for h in C.children[g]:
                    par[h] += 1
            roots = [g for g in range(N) if par[g] == 0 and C.children[g]]
            assert len(roots) == 1
            memo = {}
            def X(g):
                if g in memo:
                    return memo[g]
                if not C.children[g]:
                    r = 1 << C.label[g]
                else:
                    r = 0
                    for h in C.children[g]:
                        r ^= X(h)
                memo[g] = r
                return r
            xr = X(roots[0])
            fd = max(rank([X(h) for h in C.children[g]])[0] for g in range(N) if C.children[g])
            gates = sum(1 for g in range(N) if C.children[g])
            print(f"  n={n} {C.name.split(' ')[0]}: gates {gates}, sensitivity {popc(xr)} of {len(edges)},"
                  f" fan-in dim {fd}, max fan-in {max(len(c) for c in C.children)}")
    print("\n===== summary table =====")
    print("n | family | gates | orbit Sym_n | orbit Aut | sensitivity | fan-in dim | restricted |"
          " children/orbit Sym_n | parents/orbit Sym_n | children/orbit Aut | parents/orbit Aut |"
          " P2 pairs Sym_n | P2 gates Sym_n | P2 pairs Aut | P2 gates Aut")
    print("(P2 pairs: pairs (gate h, child orbit O of h) with |O| > fan-in dim of h; P2 gates: gates h with at least one such O)")
    for n, f, rs, ra in summary:
        print(f"{n} | {f} | {rs['gates']} | {rs['orbit']} | {ra['orbit']} | {rs['sens']} | {rs['fdim']} | {rs['rdim']} |"
              f" {rs['cpo']} | {rs['ppo']} | {ra['cpo']} | {ra['ppo']} | {rs['p2']} | {rs['p2g']} | {ra['p2']} | {ra['p2g']}")


if __name__ == "__main__":
    main()
