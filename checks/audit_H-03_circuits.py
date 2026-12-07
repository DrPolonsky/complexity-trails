"""Audit of H-03 (auditor 1): the circuit families rebuilt from the note's text.

Run: python3 -I checks/audit_H-03_circuits.py > checks/audit_H-03_circuits.log

Written from notes/h/H-03-small-hypercubes.md Section 4.1 and the definitions of
notes/h/H-01-statement-sheet.md Section 3, not from checks/H-03_circuits.py.

Node keys: ("e", edge) for a leaf (edge = frozenset of two vertex tuples), ("sub", w)
for a subcube word over {0,1,'*'}, ("v", vertex), ("root",), ("dir", i),
("star", v), ("A", prefix), ("M", prefix, rest).

For each circuit and Gamma in {Sym_n, Aut(Q_n)}:
  gates (internal nodes reachable from the root); orbit of C = |Gamma| / #(elements
  that extend); sensitivity |X(r)|; fan-in dimension = max over internal gates of
  rank{X(h)}; restricted fan-in dimension = max over gates of the rank of the matrix
  (X(h) . z) with h the children and z a basis of the cycle space Z (computed here as
  the kernel of the vertex-incidence forms); children per orbit
  max_{h, g child} |{s g : s in Aut(C), s h = h}|; parents per orbit
  max_{g, h parent} |{s h : s g = g}|; root-to-leaf path parity against X(r).
Extension of a group element: leaves move with the edge action; a gate goes to the gate
whose set of children is the image set; this is exact when no two gates have the same
set of children (checked, printed as 'twins').
Then n = 6..8 without the group for F3, F4a, F4b, F5, with the path counts per leaf
compared with (n-1)! (F3, from the root), (m-1)! (F4a), m! (F4b).
"""
from itertools import permutations, product
from math import factorial, comb
import sys


def cube(n):
    V = list(product((0, 1), repeat=n))
    E = []
    for v in V:
        for i in range(n):
            if v[i] == 0:
                w = list(v); w[i] = 1
                E.append(frozenset((v, tuple(w))))
    return V, E


def flip(v, i):
    w = list(v); w[i] ^= 1
    return tuple(w)


def edge(v, i):
    return frozenset((v, flip(v, i)))


def wt(v):
    return sum(v)


def sub_edges(w):
    n = len(w)
    st = [i for i in range(n) if w[i] == '*']
    out = []
    for i in st:
        others = [j for j in st if j != i]
        for bits in product((0, 1), repeat=len(others)):
            v = [0 if c == '*' else c for c in w]
            for j, b in zip(others, bits):
                v[j] = b
            v[i] = 0
            out.append(edge(tuple(v), i))
    return out


def facets(w):
    out = []
    for i, c in enumerate(w):
        if c == '*':
            for b in (0, 1):
                w2 = list(w); w2[i] = b
                out.append(tuple(w2))
    return out


# ---------------- families, from the note's Section 4.1 ------------------------
def F1(n, V, E):
    return {("root",): [("e", e) for e in E]}


def F2(n, V, E):
    ch = {("root",): [("dir", i) for i in range(n)]}
    for i in range(n):
        ch[("dir", i)] = [("e", e) for e in E if direction(e) == i]
    return ch


def direction(e):
    a, b = tuple(e)
    return [i for i in range(len(a)) if a[i] != b[i]][0]


def F3(n, V, E):
    ch = {}
    for w in product((0, 1, '*'), repeat=n):
        k = w.count('*')
        if k == 2:
            ch[("sub", w)] = [("e", e) for e in sub_edges(w)]
        elif k > 2:
            ch[("sub", w)] = [("sub", f) for f in facets(w)]
    return ch


def F4a(n, V, E):
    m = n // 2
    ch = {}
    for v in V:
        if wt(v) < m - 1:
            ch[("v", v)] = [("v", flip(v, i)) for i in range(n) if v[i] == 0]
        elif wt(v) == m - 1:
            ch[("v", v)] = [("e", edge(v, i)) for i in range(n) if v[i] == 0]
    return ch


def F4b(n, V, E):
    m = n // 2
    ch = {}
    for v in V:
        if wt(v) < m:
            ch[("v", v)] = [("v", flip(v, i)) for i in range(n) if v[i] == 0]
        elif wt(v) == m:
            ch[("v", v)] = [("e", edge(v, i)) for i in range(n) if v[i] == 1]
    return ch


def F5(n, V, E):
    k = (n - 1) // 2
    ch = {("root",): []}
    for v in V:
        if wt(v) == k:
            ch[("root",)].append(("v", v))
            ch[("v", v)] = [("e", edge(v, i)) for i in range(n) if v[i] == 0]
    return ch


def F6(n, V, E):
    ch = {("root",): []}
    for v in V:
        if wt(v) % 2 == 0:
            ch[("root",)].append(("star", v))
            ch[("star", v)] = [("e", edge(v, i)) for i in range(n)]
    return ch


def F7(n, V, E):
    ch = {}

    def M(p, r):
        j = len(p)
        if j + 1 + len(r) == n:
            v = tuple(p) + (0,) + tuple(r)
            return ("e", edge(v, j))
        key = ("M", p, r)
        ch[key] = [M(p, r + (0,)), M(p, r + (1,))]
        return key

    def A(p):
        if len(p) == n - 1:
            return M(p, ())
        key = ("A", p)
        ch[key] = [A(p + (0,)), A(p + (1,)), M(p, ())]
        return key
    A(())
    return ch


def F8(n, V, E):
    ch = F4a(n, V, E)
    root = ("v", tuple([0] * n))
    if n >= 3:
        for w in product((0, 1, '*'), repeat=n):
            if w.count('*') == 3:
                ch[root] = ch[root] + [("sub", w)]
                ch[("sub", w)] = [("sub", f) for f in facets(w)]
                for f in facets(w):
                    ch[("sub", f)] = [("e", e) for e in sub_edges(f)]
    return ch


FAMS = [("F1", F1), ("F2", F2), ("F3", F3), ("F4a", F4a), ("F4b", F4b), ("F5", F5),
        ("F6", F6), ("F7", F7), ("F8", F8)]


# ---------------- linear algebra ----------------------------------------------
def rank(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return len(piv)


def cycle_basis(V, E, eidx):
    """Basis of Z = {x : every vertex has even degree in x}."""
    m = len(E)
    # Gauss-Jordan on the vertex forms
    rows = []
    for v in V:
        rows.append(sum(1 << eidx[e] for e in E if v in e))
    piv = {}
    for r in rows:
        for p in sorted(piv, reverse=True):
            if (r >> p) & 1:
                r ^= piv[p]
        if r:
            h = r.bit_length() - 1
            for p in list(piv):
                if (piv[p] >> h) & 1:
                    piv[p] ^= r
            piv[h] = r
    basis = []
    for f in range(m):
        if f in piv:
            continue
        x = 1 << f
        for p, r in piv.items():
            if (r >> f) & 1:
                x |= 1 << p
        basis.append(x)
    for x in basis:
        for r in rows:
            assert bin(x & r).count("1") % 2 == 0
    assert len(basis) == m - len(V) + 1
    return basis


def dot(a, b):
    return bin(a & b).count("1") & 1


# ---------------- analysis ----------------------------------------------------
def analyse(n, V, E, ch, groups, Zb, deep=True):
    eidx = {e: k for k, e in enumerate(E)}
    nodes = set(ch)
    for g in ch:
        nodes.update(ch[g])
    par = {x: [] for x in nodes}
    for g in ch:
        for h in ch[g]:
            par[h].append(g)
    roots = [x for x in nodes if not par[x]]
    assert len(roots) == 1, roots
    root = roots[0]
    # reachable from root (all nodes are, by construction; check)
    reach = set()
    st = [root]
    while st:
        x = st.pop()
        if x in reach:
            continue
        reach.add(x)
        st.extend(ch.get(x, []))
    assert reach == nodes
    gates = [x for x in nodes if x in ch]
    leaves = [x for x in nodes if x not in ch]
    assert all(x[0] == "e" for x in leaves)
    # X by memo
    X = {}

    def getX(x):
        if x in X:
            return X[x]
        if x[0] == "e":
            r = 1 << eidx[x[1]]
        else:
            r = 0
            for h in ch[x]:
                r ^= getX(h)
        X[x] = r
        return r
    sys.setrecursionlimit(10000)
    getX(root)
    for g in gates:
        getX(g)
    sens = bin(X[root]).count("1")
    # paths from the root
    order = []
    seen = set()

    def topo(x):
        if x in seen:
            return
        seen.add(x)
        for h in ch.get(x, []):
            topo(h)
        order.append(x)
    topo(root)
    paths = {x: 0 for x in nodes}
    paths[root] = 1
    for x in reversed(order):
        for h in ch.get(x, []):
            paths[h] += paths[x]
    parity_ok = all((paths[l] % 2 == 1) == bool((X[root] >> eidx[l[1]]) & 1) for l in leaves)
    fd = {g: rank([X[h] for h in ch[g]]) for g in gates}
    rfd = {}
    for g in gates:
        rows = []
        for h in ch[g]:
            r = 0
            for j, z in enumerate(Zb):
                if dot(X[h], z):
                    r |= 1 << j
            rows.append(r)
        rfd[g] = rank(rows)
    res = dict(gates=len(gates), sens=sens, fd=max(fd.values()), rfd=max(rfd.values()), parity=parity_ok,
               paths=paths, leaves=leaves, X=X, root=root)
    if not deep:
        return res
    # twins
    sig = {}
    twins = False
    for g in gates:
        k = frozenset(ch[g])
        if k in sig:
            twins = True
        sig[k] = g
    res["twins"] = twins
    leafset = set(leaves)
    up = sorted(gates, key=lambda g: order.index(g))  # children before parents
    for gname, G in groups:
        sigmas = []
        for (s, t) in G:
            def img(v):
                w = [0] * n
                for i, b in enumerate(v):
                    w[s[i]] = b
                return tuple(a ^ b for a, b in zip(w, t))
            sg = {}
            ok = True
            for l in leaves:
                a, b = tuple(l[1])
                l2 = ("e", frozenset((img(a), img(b))))
                if l2 not in leafset:
                    ok = False
                    break
                sg[l] = l2
            if not ok:
                continue
            for g in up:
                k = frozenset(sg[h] for h in ch[g])
                if k not in sig:
                    ok = False
                    break
                sg[g] = sig[k]
            if ok:
                sigmas.append(sg)
        orbitC = len(G) // len(sigmas)
        cpo = 0
        ppo = 0
        p2 = 0
        p2g = set()
        for h in gates:
            stab = [sg for sg in sigmas if sg[h] == h]
            done = set()
            for g in ch[h]:
                if g in done:
                    continue
                o = {sg[g] for sg in stab}
                done |= o
                cpo = max(cpo, len(o))
                if len(o) > fd[h]:
                    p2 += 1
                    p2g.add(h)
        for g in nodes:
            stab = [sg for sg in sigmas if sg[g] == g]
            done = set()
            for h in par[g]:
                if h in done:
                    continue
                o = {sg[h] for sg in stab}
                done |= o
                ppo = max(ppo, len(o))
        res[gname] = dict(orbit=orbitC, cpo=cpo, ppo=ppo, p2=p2, p2g=len(p2g))
    return res


def main():
    print("Audit H-03: circuit families rebuilt from the note, independent code")
    print("n | fam | gates | orbit Sym/Aut | sens | fd | rfd | children/orbit Sym/Aut | parents/orbit Sym/Aut |"
          " #(h, child orbit) with orbit > fd(h), Sym/Aut | #gates h with such an orbit, Sym/Aut | twins | path parity = X(r)")
    for n in range(2, 6):
        V, E = cube(n)
        eidx = {e: k for k, e in enumerate(E)}
        Zb = cycle_basis(V, E, eidx)
        zero = tuple([0] * n)
        Gs = [(s, zero) for s in permutations(range(n))]
        Ga = [(s, t) for s in permutations(range(n)) for t in product((0, 1), repeat=n)]
        for name, F in FAMS:
            ch = F(n, V, E)
            r = analyse(n, V, E, ch, [("Sym", Gs), ("Aut", Ga)], Zb)
            print(f"{n} | {name} | {r['gates']} | {r['Sym']['orbit']}/{r['Aut']['orbit']} | {r['sens']} | {r['fd']} | {r['rfd']} |"
                  f" {r['Sym']['cpo']}/{r['Aut']['cpo']} | {r['Sym']['ppo']}/{r['Aut']['ppo']} | {r['Sym']['p2']}/{r['Aut']['p2']} |"
                  f" {r['Sym']['p2g']}/{r['Aut']['p2g']} |"
                  f" {r['twins']} | {r['parity']}")
            sys.stdout.flush()
    print("\nn = 6..8, no group: gates, sensitivity, fd; path counts per leaf against the formula")
    for n in range(6, 9):
        V, E = cube(n)
        m = n // 2
        for name, F, formula in [("F3", F3, factorial(n - 1)), ("F4a", F4a, factorial(m - 1)),
                                 ("F4b", F4b, factorial(m)), ("F5", F5, 1)]:
            ch = F(n, V, E)
            r = analyse(n, V, E, ch, [], [], deep=False) if False else None
            # restricted fan-in not needed here: pass an empty cycle basis
            r = analyse(n, V, E, ch, [], [0], deep=False)
            pc = {r['paths'][l] for l in r['leaves']}
            print(f"  n={n} {name}: gates {r['gates']}, sensitivity {r['sens']} of {len(E)}, fd {r['fd']},"
                  f" path counts per leaf {sorted(pc)} (formula {formula}), parity check {r['parity']}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
