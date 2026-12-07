"""Audit of H-02, Section 2.2 (d), (e) and the table of Section 3.2.

Independent brute force over Aut(Q_n) = F_2^n x| Sym_n for small n.
An element (t, p) acts by v -> p(v) + t with p(v)_i = v_{p^{-1}(i)}.
For a subgroup H (the stabiliser of an object) compute
  - the index [Aut : H],
  - for every origin x, G_x(H) = t_x (H cap Stab(x)) t_x as a subgroup of Sym_n,
  - the coarsest alternating supporting partition SP_A(G_x) (Pago 2023, Def 70):
    the coarsest partition P with prod_{|P|<5} Sym(P) x prod_{|P|>=5} Alt(P) <= G_x,
    found by testing all set partitions of [n] (generators: transpositions inside
    parts of size < 5, 3-cycles inside parts of size >= 5).
Run: python3 -I audit_H-02_examples.py
"""
import itertools, math, sys

def compose(p, q):  # (p o q)(i) = p[q[i]]
    return tuple(p[q[i]] for i in range(len(q)))

def act_perm(p, v):  # p(v)_i = v_{p^{-1}(i)}  <=>  p(v)_{p(j)} = v_j
    n = len(v); w = [0]*n
    for j in range(n):
        w[p[j]] = v[j]
    return tuple(w)

def act(g, v):
    t, p = g
    w = act_perm(p, v)
    return tuple(a ^ b for a, b in zip(w, t))

def set_partitions(s):
    s = list(s)
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for part in set_partitions(rest):
        for i in range(len(part)):
            yield part[:i] + [[first] + part[i]] + part[i+1:]
        yield [[first]] + part

def gens_of_partition(P, n):
    gens = []
    for B in P:
        if len(B) < 5:
            for a, b in itertools.combinations(B, 2):
                p = list(range(n)); p[a], p[b] = b, a; gens.append(tuple(p))
        else:
            for a, b, c in itertools.combinations(B, 3):
                p = list(range(n)); p[a], p[b], p[c] = b, c, a; gens.append(tuple(p))
    return gens

def coarser_eq(P, Q):  # P is as coarse as Q: every part of Q inside a part of P
    return all(any(set(q) <= set(p) for p in P) for q in Q)

def sp_alt(G, n):
    good = [P for P in set_partitions(range(n)) if all(g in G for g in gens_of_partition(P, n))]
    maxi = [P for P in good if not any(Q is not P and coarser_eq(Q, P) and not coarser_eq(P, Q) for Q in good)]
    assert len(maxi) == 1, ("coarsest not unique", maxi)
    return sorted(sorted(b) for b in maxi[0])

def odd(p):
    n = len(p); seen = [False]*n; s = 0
    for i in range(n):
        if not seen[i]:
            j = i; L = 0
            while not seen[j]:
                seen[j] = True; j = p[j]; L += 1
            s += L - 1
    return s % 2

def run(n):
    V = list(itertools.product((0, 1), repeat=n))
    perms = list(itertools.permutations(range(n)))
    Aut = [(t, p) for t in V for p in perms]
    order = len(Aut)
    zero = tuple([0]*n); ones = tuple([1]*n)
    e = lambda i: tuple(1 if j == i else 0 for j in range(n))
    xor = lambda a, b: tuple(x ^ y for x, y in zip(a, b))

    def act_obj(g, o):  # o is a vertex (tuple) or a frozenset of objects
        if isinstance(o, tuple):
            return act(g, o)
        return frozenset(act_obj(g, u) for u in o)

    def stab_set_of_sets(objs):  # setwise stabiliser of the set objs of objects
        objs = frozenset(objs)
        return [g for g in Aut if act_obj(g, objs) == objs]

    def G_x(H, x):
        # t_x (H cap Stab(x)) t_x ; t_x h t_x fixes 0; its permutation part is p
        out = set()
        for (t, p) in H:
            if act((t, p), x) == x:
                # conjugate: v -> p(v + x) + t + x = p(v) + p(x) + t + x; translation must be 0
                tr = xor(xor(act_perm(p, x), t), x)
                assert tr == zero
                out.add(p)
        return out

    y = tuple([1, 0] * (n // 2) + [1] * (n % 2))  # a non-trivial base vertex
    D = list(range(n // 2)); Dc = [i for i in range(n) if i not in D]
    edges_dir = lambda Ds: [frozenset({v, xor(v, e(i))}) for v in V for i in Ds]
    sub = frozenset(v for v in V if all(v[j] == y[j] for j in range(n) if j not in D))
    m = 3 if n % 3 == 0 else None

    cases = {
        "vertex y": ([frozenset({y})], 2**n),
        "edge {y,y+e_0}": ([frozenset({y, xor(y, e(0))})], n * 2**(n-1)),
        "antipodal {y,y+1}": ([frozenset({y, xor(y, ones)})], 2**(n-1)),
        "direction class 0": ([frozenset(edges_dir([0]))], n),
        "direction set D, |D|=n//2": ([frozenset(edges_dir(D))], math.comb(n, len(D))),
        "subcube on D through y": ([sub], 2**(n-len(D)) * math.comb(n, len(D))),
    }
    if n % 2 == 0:
        # unordered partition {D, Dc} of directions: object = set of the two direction classes
        cases["unordered halves {D,Dc}"] = ([frozenset(edges_dir(D)), frozenset(edges_dir(Dc))],
                                             math.comb(n, n//2)//2)
    if m:
        blocks = [list(range(k*(n//m), (k+1)*(n//m))) for k in range(m)]
        # ordered partition: stabilise each block's direction class separately
        H = [g for g in Aut if all(frozenset(frozenset(act(g, v) for v in o) for o in edges_dir(B)) ==
                                   frozenset(edges_dir(B)) for B in blocks)]
        cases["ordered partition, m=3"] = (H, math.factorial(n) // math.factorial(n//m)**m)

    print(f"n = {n}, |Aut| = {order}, base vertex y = {y}, D = {D}")
    for name, (obj, claimed) in cases.items():
        if name == "ordered partition, m=3":
            H = obj
        else:
            H = stab_set_of_sets(obj)
        idx = order // len(H)
        assert order % len(H) == 0
        if name.startswith("subcube"):
            assert len(H) == 2**len(D) * math.factorial(len(D)) * math.factorial(n-len(D))
        sps = {}
        for x in V:
            sp = sp_alt(G_x(H, x), n)
            sps.setdefault(tuple(sorted(len(b) for b in sp)), []).append(x)
        print(f"  {name}: index {idx}, claimed {claimed}, {'OK' if idx == claimed else 'MISMATCH'}")
        for shape, xs in sorted(sps.items()):
            print(f"     SP_A part sizes {shape} at {len(xs)} origins, e.g. x = {xs[0]}")
        if name.startswith("subcube"):
            for x in [y, xor(y, ones)]:
                print(f"     origin {x}: SP_A = {sp_alt(G_x(H, x), n)}")
        if name.startswith("vertex"):
            for x in [y, zero]:
                print(f"     origin {x}: SP_A = {sp_alt(G_x(H, x), n)}  (D(x+y) = {[i for i in range(n) if (x[i]^y[i])]})")

    # twisted complement
    St = [((ones if odd(p) else zero), p) for p in perms]
    Sset = set(St)
    # closure check: (t1,p1)(t2,p2) = (p1(t2)+t1, p1 p2)
    for (t1, p1) in St:
        for (t2, p2) in St[:50]:
            prod = (xor(act_perm(p1, t2), t1), compose(p1, p2))
            assert prod in Sset
    idx = order // len(St)
    fixed = [x for x in V if all(act(g, x) == x for g in St)]
    G0 = G_x(St, zero)
    alt = {p for p in perms if not odd(p)}
    # conjugate of Sym_n by t_x contains (ij) with translation (x_i+x_j)(e_i+e_j); compare
    conj_equal = []
    for x in V:
        C = set()
        for p in perms:
            tr = xor(act_perm(p, x), x)
            C.add((tr, p))
        conj_equal.append(C == Sset)
    print(f"  twisted complement: subgroup (partial closure check) OK, index {idx} (claimed {2**n}),"
          f" fixed vertices {len(fixed)}, G_0 == Alt_n: {G0 == alt},"
          f" equal to some t_x Sym_n t_x: {any(conj_equal)}")
    sps = {}
    for x in V:
        sp = sp_alt(G_x(St, x), n)
        sps.setdefault(tuple(sorted(len(b) for b in sp)), []).append(x)
    for shape, xs in sorted(sps.items()):
        print(f"     SP_A part sizes {shape} at {len(xs)} origins, e.g. x = {xs[0]}")

def subcube_exponent():
    # max over d of log2(2^{n-d} C(n,d)) / log2 N, N = 2^n (n + 2^{n-1})
    print("Exponents of N (log index / log N):")
    for n in (20, 60, 200, 1000):
        logN = n + math.log2(n + 2**(n-1))
        best = max((n - d + math.log2(math.comb(n, d)), d) for d in range(n+1))
        half = math.log2(math.comb(n, n//2))
        q = math.log2(math.comb(n, n//4))
        print(f"  n={n}: max_d subcube {best[0]/logN:.4f} at d={best[1]}; (1/2)log2 3 = {0.5*math.log2(3):.4f};"
              f" C(n,n/2) {half/logN:.4f}; C(n,n/4) {q/logN:.4f}; 2^n {n/logN:.4f}")

if __name__ == "__main__":
    for n in (4, 5, 6):
        run(n)
    subcube_exponent()
