"""Second audit of H-03: independent recount of the P2 test.

For each circuit family, n = 2..5 and group G in {Sym_n, Aut(Q_n)}:
for every gate h, the child orbits of h under the circuit automorphisms over G that
fix h, and the fan-in dimension fd(h) = rank of {X(g) : g child of h} over F_2.
Prints the number of pairs (h, child orbit O) with |O| > fd(h) and the number of
gates h with at least one such O.  Also prints gates, max fd, max children per orbit,
max parents per orbit, sensitivity |X(root)|, so the rows can be compared with
the summary table of checks/H-03_circuits.log.

Written from the definitions in notes/h/H-01-statement-sheet.md Section 3 and the
family descriptions of notes/h/H-03-small-hypercubes.md Section 4.1, not from the
builder's or the first auditor's code.  Nodes are words over {0,1,*}: vertices have
no star, edges one star, subcubes k stars.  Circuit automorphisms are built bottom up
from the leaf map; a gate's image is the unique gate with the image child set.
Plain Python.  Run: python3 -I checks/audit2_H-03_p2count.py
"""
from itertools import permutations, product, combinations


def act(g, w):
    perm, t = g
    out = [None] * len(w)
    for i, c in enumerate(w):
        j = perm[i]
        out[j] = '*' if c == '*' else (c ^ t[j])
    return tuple(out)


def group(n, which):
    perms = list(permutations(range(n)))
    if which == 'Sym':
        return [(p, (0,) * n) for p in perms]
    return [(p, t) for p in perms for t in product((0, 1), repeat=n)]


def edges_of_subcube(w):
    stars = [i for i, c in enumerate(w) if c == '*']
    res = []
    for i in stars:
        others = [j for j in stars if j != i]
        for bits in product((0, 1), repeat=len(others)):
            e = list(w)
            for j, b in zip(others, bits):
                e[j] = b
            res.append(tuple(e))
    return res


def facets(w):
    res = []
    for i, c in enumerate(w):
        if c == '*':
            for b in (0, 1):
                f = list(w); f[i] = b; res.append(tuple(f))
    return res


def all_words(n, k):
    res = []
    for S in combinations(range(n), k):
        rest = [i for i in range(n) if i not in S]
        for bits in product((0, 1), repeat=len(rest)):
            w = ['*'] * n
            for i, b in zip(rest, bits):
                w[i] = b
            res.append(tuple(w))
    return res


def weight(v):
    return sum(1 for c in v if c == 1)


def up_neighbours(v):
    return [tuple(1 if j == i else v[j] for j in range(len(v))) for i in range(len(v)) if v[i] == 0]


def up_edges(v):
    return [tuple('*' if j == i else v[j] for j in range(len(v))) for i in range(len(v)) if v[i] == 0]


def down_edges(v):
    return [tuple('*' if j == i else v[j] for j in range(len(v))) for i in range(len(v)) if v[i] == 1]


def star(v):
    return [tuple('*' if j == i else v[j] for j in range(len(v))) for i in range(len(v))]


def vertices(n):
    return [tuple(b) for b in product((0, 1), repeat=n)]


# A circuit: dict gate_id -> list of children ids; leaves are ('E', edge word).
def L(e):
    return ('E', e)


def f1(n):
    return {('R',): [L(e) for e in all_words(n, 1)]}, ('R',)


def f2(n):
    C = {('R',): [('D', i) for i in range(n)]}
    for i in range(n):
        C[('D', i)] = [L(e) for e in all_words(n, 1) if e[i] == '*']
    return C, ('R',)


def subcube_part(n, C, kmin, kmax):
    for k in range(kmin, kmax + 1):
        for w in all_words(n, k):
            C[('S', w)] = [L(f) for f in facets(w)] if k == 2 else [('S', f) for f in facets(w)]


def f3(n):
    C = {}
    subcube_part(n, C, 2, n)
    return C, ('S', ('*',) * n)


def f4a(n):
    m = n // 2
    C = {}
    for v in vertices(n):
        w = weight(v)
        if w < m - 1:
            C[('V', v)] = [('V', u) for u in up_neighbours(v)]
        elif w == m - 1:
            C[('V', v)] = [L(e) for e in up_edges(v)]
    return C, ('V', (0,) * n)


def f4b(n):
    m = n // 2
    C = {}
    for v in vertices(n):
        w = weight(v)
        if w < m:
            C[('V', v)] = [('V', u) for u in up_neighbours(v)]
        elif w == m:
            C[('V', v)] = [L(e) for e in down_edges(v)]
    return C, ('V', (0,) * n)


def f5(n):
    k = (n - 1) // 2
    C = {('R',): [('V', v) for v in vertices(n) if weight(v) == k]}
    for v in vertices(n):
        if weight(v) == k:
            C[('V', v)] = [L(e) for e in up_edges(v)]
    return C, ('R',)


def f6(n):
    C = {('R',): [('V', v) for v in vertices(n) if weight(v) % 2 == 0]}
    for v in vertices(n):
        if weight(v) % 2 == 0:
            C[('V', v)] = [L(e) for e in star(v)]
    return C, ('R',)


def f8(n):
    C, r = f4a(n)
    if n >= 3:
        subcube_part(n, C, 2, 3)
        C[r] = C[r] + [('S', w) for w in all_words(n, 3)]
    return C, r


FAMILIES = [('F1', f1), ('F2', f2), ('F3', f3), ('F4a', f4a), ('F4b', f4b),
            ('F5', f5), ('F6', f6), ('F8', f8)]


def rank(vecs):
    piv = {}  # leading bit -> basis vector
    for v in vecs:
        while v:
            top = v.bit_length() - 1
            if top in piv:
                v ^= piv[top]
            else:
                piv[top] = v
                break
    return len(piv)


def analyse(n, C, root, G):
    edges = all_words(n, 1)
    eidx = {e: i for i, e in enumerate(edges)}
    gates = list(C)
    # heights
    height = {}

    def h_of(x):
        if x[0] == 'E':
            return 0
        if x not in height:
            height[x] = 1 + max(h_of(c) for c in C[x])
        return height[x]
    for g in gates:
        h_of(g)
    order = sorted(gates, key=lambda g: height[g])
    leaves = sorted({c for g in gates for c in C[g] if c[0] == 'E'}, key=str)
    # X sets
    X = {}
    for c in leaves:
        X[c] = 1 << eidx[c[1]]
    for g in order:
        x = 0
        for c in C[g]:
            x ^= X[c]
        X[g] = x
    # no twins
    by_children = {}
    for g in gates:
        key = frozenset(C[g])
        assert len(key) == len(C[g]), "repeated child"
        by_children.setdefault(key, []).append(g)
    twins = any(len(v) > 1 for v in by_children.values())
    assert not twins
    leafset = set(leaves)
    # extend each group element bottom up
    autos = []
    for g in G:
        s = {}
        ok = True
        for c in leaves:
            im = ('E', act(g, c[1]))
            if im not in leafset:
                ok = False; break
            s[c] = im
        if not ok:
            continue
        for x in order:
            key = frozenset(s[c] for c in C[x])
            cand = by_children.get(key)
            if cand is None:
                ok = False; break
            s[x] = cand[0]
        if ok and s[root] == root:
            autos.append(s)
    nG = len(G)
    orbitC = nG // len(autos)
    parents = {}
    for g in gates:
        for c in C[g]:
            parents.setdefault(c, []).append(g)
    pairs = 0
    p2gates = 0
    max_cpo = 0
    max_ppo = 0
    max_fd = 0
    kinds = {'empty': 0, 'distinct_dependent': 0, 'other': 0}
    for h in gates:
        fd = rank([X[c] for c in C[h]])
        max_fd = max(max_fd, fd)
        stab = [s for s in autos if s[h] == h]
        seen = set()
        exceed = 0
        for c in C[h]:
            if c in seen:
                continue
            orb = {s[c] for s in stab}
            seen |= orb
            max_cpo = max(max_cpo, len(orb))
            if len(orb) > fd:
                exceed += 1
                xs = [X[o] for o in orb]
                if all(x == 0 for x in xs):
                    kinds['empty'] += 1
                elif len(set(xs)) == len(xs) and rank(xs) < len(xs):
                    kinds['distinct_dependent'] += 1
                else:
                    kinds['other'] += 1
        pairs += exceed
        p2gates += 1 if exceed else 0
    for g in list(gates) + leaves:
        if g not in parents:
            continue
        stab = [s for s in autos if s[g] == g]
        seen = set()
        for p in parents[g]:
            if p in seen:
                continue
            orb = {s[p] for s in stab}
            seen |= orb
            max_ppo = max(max_ppo, len(orb))
    sens = bin(X[root]).count('1')
    return dict(gates=len(gates), orbit=orbitC, sens=sens, fd=max_fd, cpo=max_cpo,
                ppo=max_ppo, pairs=pairs, p2gates=p2gates, kinds=kinds)


def main():
    print("audit2 H-03: independent recount of the P2 test (pairs and gates)")
    print("n | family | gates | sens | fd | orbit Sym | cpo Sym | ppo Sym | P2 pairs Sym | P2 gates Sym"
          " | orbit Aut | cpo Aut | ppo Aut | P2 pairs Aut | P2 gates Aut")
    for n in range(2, 6):
        Gs = group(n, 'Sym')
        Ga = group(n, 'Aut')
        for name, f in FAMILIES:
            C, r = f(n)
            a = analyse(n, C, r, Gs)
            b = analyse(n, C, r, Ga)
            assert a['gates'] == b['gates'] and a['sens'] == b['sens'] and a['fd'] == b['fd']
            print(f"{n} | {name} | {a['gates']} | {a['sens']} | {a['fd']} | {a['orbit']} | {a['cpo']} | {a['ppo']}"
                  f" | {a['pairs']} | {a['p2gates']} | {b['orbit']} | {b['cpo']} | {b['ppo']}"
                  f" | {b['pairs']} | {b['p2gates']}")
            if a['pairs'] or b['pairs']:
                print(f"    kinds over pairs: Sym {a['kinds']}; Aut {b['kinds']}")
    # F3 gate count formula
    for n in range(2, 9):
        cnt = sum(len(all_words(n, k)) for k in range(2, n + 1))
        print(f"F3 gates n={n}: {cnt}; 3^n-2^n-n2^(n-1) = {3**n - 2**n - n * 2**(n-1)}")


def matching_row(n=5):
    """Note Section 2.2, matching row, read with 1-based directions:
    edges (u,i) with |u| even, u_i = 0, i = (|u| mod n) + 1."""
    vec = set()
    for u in vertices(n):
        w = weight(u)
        if w % 2:
            continue
        i = (w % n) + 1          # 1-based
        if u[i - 1] == 0:
            e = list(u); e[i - 1] = '*'; vec.add(tuple(e))
    G = group(n, 'Aut')
    stab = [g for g in G if {act(g, e) for e in vec} == vec]
    sym = [g for g in stab if not any(g[1])]
    image = {g[0] for g in stab}

    def sp(perms):
        parent = list(range(n))

        def find(a):
            while parent[a] != a:
                a = parent[a]
            return a
        for p in perms:
            moved = [i for i in range(n) if p[i] != i]
            if len(moved) == 2:
                a, b = moved
                parent[find(a)] = find(b)
        parts = {}
        for i in range(n):
            parts.setdefault(find(i), []).append(i + 1)
        return sorted(sorted(v) for v in parts.values())
    print(f"matching row n={n}: weight {len(vec)}, orbit {len(G) // len(stab)}, |Stab| {len(stab)},"
          f" |Stab cap Sym| {len(sym)}, SP {sp([g[0] for g in sym])}, image {len(image)}, SP {sp(image)}")


if __name__ == "__main__":
    main()
    matching_row(5)
