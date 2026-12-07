# audit2_T-04_check.py -- second audit of notes/t/T-04-twist-note.md (run 2 of the builder).
# Independent code (own encoding, plain backtracking, own GF(2) routines). Standard library only.
#   python3 -I audit2_T-04_check.py   (writes audit2_T-04_check.log next to this file)
#
# Part 1. Proposition 1.11 from scratch: enumerate ALL plain graph isomorphisms G^t -> G^t'
#         (no colours), keep those that map every fibre onto a fibre, and test (a), (b), (c).
# Part 2. Corollary 5.7: on two covers (all sets of size <= 2; and the minimal cover of
#         Theorem 5.6: empty set, singletons, incident pairs {c, e^i}), every section s on every
#         C in the cover: Z_2-extendable iff extends to a flip phi_F with dF = t.
#         Method: affine space of compatible families with r_empty = 1, projected to C.
# Part 3. Degenerate cases: |V| = 1; Theorem 2.5(a) "for every simple G" (isolated vertices,
#         disconnected graphs), with A_v computed by brute force as automorphisms of G^t[X_v].
# Part 4. Section 4 item 3: CFI graphs X^_T(G) with magenta middles and chartreuse mates c(v,w);
#         all colour-preserving isomorphisms are over some sigma in Aut(G); counts.
import itertools, os, time

LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)

# ---------- E1 graphs ----------
def e1(n, E, t):
    """Return adjacency dict and projection for G^t. Vertices ('E',k,i), ('G',v,frozenset)."""
    inc = {v: [k for k, (a, b) in enumerate(E) if v in (a, b)] for v in range(n)}
    adj = {}
    proj = {}
    for k in range(len(E)):
        for i in (0, 1):
            adj[('E', k, i)] = set(); proj[('E', k, i)] = ('E', k)
    for v in range(n):
        for r in range(len(inc[v]) + 1):
            for S in itertools.combinations(inc[v], r):
                if len(S) % 2 != t[v] % 2: continue
                x = ('G', v, frozenset(S)); adj[x] = set(); proj[x] = ('V', v)
                for k in inc[v]:
                    y = ('E', k, 1 if k in S else 0)
                    adj[x].add(y); adj[y].add(x)
    return adj, proj, inc

def all_isos(A, B, colA=None, colB=None, cap=None):
    """All graph isomorphisms A -> B (dict adjacency); optional colours must be preserved."""
    if len(A) != len(B): return []
    if sorted(len(v) for v in A.values()) != sorted(len(v) for v in B.values()): return []
    # order: BFS from max degree, component by component
    order = []; seen = set()
    for s in sorted(A, key=lambda x: (-len(A[x]), repr(x))):
        if s in seen: continue
        q = [s]; seen.add(s)
        while q:
            x = q.pop(0); order.append(x)
            for y in sorted(A[x], key=repr):
                if y not in seen: seen.add(y); q.append(y)
    Bl = list(B); res = []; m = {}; used = set()
    def rec(i):
        if cap is not None and len(res) >= cap: return
        if i == len(order): res.append(dict(m)); return
        x = order[i]
        # candidates: neighbours of the image of an already mapped neighbour, if any
        mn = [z for z in A[x] if z in m]
        cands = B[m[mn[0]]] if mn else Bl
        for y in cands:
            if y in used or len(B[y]) != len(A[x]): continue
            if colA is not None and colA[x] != colB[y]: continue
            ok = True
            for z, w in m.items():
                if (z in A[x]) != (w in B[y]): ok = False; break
            if not ok: continue
            m[x] = y; used.add(y); rec(i + 1); del m[x]; used.discard(y)
    rec(0)
    return res

def aut_base(n, E):
    Es = set(frozenset(e) for e in E); res = []
    for p in itertools.permutations(range(n)):
        if all(frozenset((p[a], p[b])) in Es for a, b in E): res.append(p)
    return res

def is_cycle(n, E):
    deg = [sum(1 for e in E if v in e) for v in range(n)]
    return n >= 3 and all(d == 2 for d in deg) and len(E) == n  # connected graphs only below

GRAPHS = [
    ("K2", 2, [(0, 1)]),
    ("P3", 3, [(0, 1), (1, 2)]),
    ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
    ("K13", 4, [(0, 1), (0, 2), (0, 3)]),
    ("spider", 5, [(0, 1), (0, 2), (0, 3), (3, 4)]),
    ("C3", 3, [(0, 1), (1, 2), (2, 0)]),
    ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
    ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    ("C6", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]),
    ("paw", 4, [(0, 1), (1, 2), (2, 0), (0, 3)]),
    ("diamond", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
    ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
    ("K23", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
    ("C4+pendant", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4)]),
]

# ---------- Part 1 ----------
def part1():
    out("== Part 1. Proposition 1.11 by enumeration of all plain isomorphisms ==")
    allok = True
    for name, n, E in GRAPHS:
        t0 = time.time()
        cyc = is_cycle(n, E); AutG = aut_base(n, E)
        charges = [list(c) for c in itertools.product((0, 1), repeat=n)]
        targets = [[0] * n, [1] + [0] * (n - 1)]
        n_pairs = 0; fpp_tot = 0; over_tot = 0; swap_seen = {0: False, 1: False}
        plain_cross = 0; bad = []
        for t in charges:
            A, pA, _ = e1(n, E, t)
            for t2 in targets:
                B, pB, _ = e1(n, E, t2)
                isos = all_isos(A, B)
                n_pairs += 1
                same = (sum(t) % 2) == (sum(t2) % 2)
                if not same and isos: plain_cross += 1
                fibA = {}
                for x, p in pA.items(): fibA.setdefault(p, []).append(x)
                fibB = {}
                for x, p in pB.items(): fibB.setdefault(p, set()).add(x)
                nf = 0; no = 0
                for phi in isos:
                    psi = {}; fpp = True
                    for f, xs in fibA.items():
                        img = set(phi[x] for x in xs)
                        tgt = pB[phi[xs[0]]]
                        if img != fibB[tgt]: fpp = False; break
                        psi[f] = tgt
                    if not fpp: continue
                    nf += 1
                    over = False
                    if all(psi[('V', v)][0] == 'V' for v in range(n)):
                        sig = tuple(psi[('V', v)][1] for v in range(n))
                        if sig in AutG:
                            over = all(psi[('E', k)] == ('E', E.index(next(e for e in E if set(e) == {sig[a], sig[b]})))
                                       for k, (a, b) in enumerate(E))
                    no += over
                    if any(psi[('V', v)][0] == 'E' for v in range(n)) and t == t2:
                        swap_seen[sum(t) % 2] = True
                fpp_tot += nf; over_tot += no
                # (a): not a cycle => all fpp are over some sigma
                if not cyc and nf != no: bad.append(("a", t, t2, nf, no))
                # (c): fpp exists iff same total charge
                if (nf > 0) != same: bad.append(("c", t, t2, nf))
                # over-sigma count from Prop 1.9: |Aut G| * 2^(|E|-|V|+1) if same, else 0
                exp = len(AutG) * 2 ** (len(E) - n + 1) if same else 0
                if no != exp: bad.append(("1.9", t, t2, no, exp))
        if cyc and not (swap_seen[0] and swap_seen[1]): bad.append(("b", swap_seen))
        allok &= not bad
        out(f"{name}: cycle={cyc}; pairs (t,t') {n_pairs}; fibre-partition-preserving {fpp_tot}, "
            f"over some sigma {over_tot}; vertex/edge swap seen (Sigma t=0,1) {swap_seen if cyc else '-'}; "
            f"plain isos across total charges {plain_cross}; defects {bad[:3]}  [{time.time()-t0:.1f}s]")
    out(f"Part 1: Proposition 1.11 (a), (b), (c) and the count of Proposition 1.9 hold on all graphs: {allok}")
    return allok

# ---------- GF(2) helpers ----------
def rref(rows):
    """rows: int bitmasks. Echelon by highest bit, then full back-reduction. Returns pivot->row."""
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in piv: r ^= piv[p]
            else: piv[p] = r; break
    for p in sorted(piv):
        r = piv[p]; low = r ^ (1 << p)
        while low:
            q = low.bit_length() - 1; low ^= 1 << q
            if q in piv and q != p:
                r ^= piv[q]; low = (r ^ (1 << p)) & ((1 << q) - 1)
        piv[p] = r
    return piv

# ---------- Part 2 ----------
def sections(A, pA, B, pB, U):
    """partial isomorphisms U -> B preserving the projection colour."""
    byc = {}
    for y, p in pB.items(): byc.setdefault(p, []).append(y)
    res = []
    for img in itertools.product(*[byc[pA[u]] for u in U]):
        if len(set(img)) < len(U): continue
        if all((U[j] in A[U[i]]) == (img[j] in B[img[i]]) for i in range(len(U)) for j in range(i + 1, len(U))):
            res.append(img)
    return res

def part2():
    out("")
    out("== Part 2. Corollary 5.7: single sections, Z_2-extendable iff genuinely extendable ==")
    allok = True
    cases = [g for g in GRAPHS if g[0] in ("K2", "P3", "P4", "K13", "C3", "C4", "C5", "paw", "diamond")]
    for name, n, E in cases:
        for cover in ("all<=2", "minimal"):
            for t in ([0] * n, [1] + [0] * (n - 1), [1, 1] + [0] * (n - 2)):
                t0 = time.time()
                A, pA, inc = e1(n, E, [0] * n); B, pB, _ = e1(n, E, t)
                VA = sorted(A, key=repr)
                if cover == "all<=2":
                    M = [()] + [(x,) for x in VA] + list(itertools.combinations(VA, 2))
                else:
                    M = [()] + [(x,) for x in VA]
                    for c in VA:
                        if c[0] != 'G': continue
                        for k in inc[c[1]]:
                            for i in (0, 1):
                                M.append(tuple(sorted((c, ('E', k, i)), key=repr)))
                Mset = set(M)
                S = {U: sections(A, pA, B, pB, U) for U in M}
                var = {}
                for U in M:
                    for s in S[U]: var[(U, s)] = len(var)
                N = len(var)
                rows = []
                # compatibility on every pairwise intersection = for every U and every W subset of U in M
                for U in M:
                    for r in range(len(U)):
                        for W in itertools.combinations(U, r):
                            assert W in Mset
                            idx = [U.index(w) for w in W]
                            for sw in S[W]:
                                row = 1 << var[(W, sw)]
                                for s in S[U]:
                                    if tuple(s[i] for i in idx) == sw: row ^= 1 << var[(U, s)]
                                rows.append(row << 1)        # bit 0 = right-hand side
                rows.append((1 << var[((), ())]) << 1 | 1)   # r_empty = 1
                piv = rref(rows)
                consistent = 0 not in piv
                pivcols = {p - 1: r for p, r in piv.items() if p >= 1}
                free = [j for j in range(N) if j not in pivcols]
                part = 0
                for j, r in pivcols.items():
                    if r & 1: part |= 1 << j
                kern = []
                for f in free:
                    vec = 1 << f
                    for j, r in pivcols.items():
                        if r >> (f + 1) & 1: vec |= 1 << j
                    kern.append(vec)
                flips = [set(F) for rr in range(len(E) + 1) for F in itertools.combinations(range(len(E)), rr)
                         if all(sum(1 for k in F if v in E[k]) % 2 == t[v] for v in range(n))]
                def flip(x, F):
                    if x[0] == 'E': return ('E', x[1], x[2] ^ (x[1] in F))
                    return ('G', x[1], frozenset(x[2] ^ (F & set(inc[x[1]]))))
                tested = ext = agree = 0
                for C in M:
                    if not S[C]: continue
                    cols = [var[(C, s)] for s in S[C]]
                    if consistent:
                        p0 = sum((part >> c & 1) << i for i, c in enumerate(cols))
                        kb = rref([sum((v >> c & 1) << i for i, c in enumerate(cols)) for v in kern])
                    for i, s in enumerate(S[C]):
                        tested += 1
                        z2 = False
                        if consistent:
                            x = (1 << i) ^ p0
                            while x:
                                p = x.bit_length() - 1
                                if p in kb: x ^= kb[p]
                                else: break
                            z2 = (x == 0)
                        gen = any(all(flip(C[j], F) == s[j] for j in range(len(C))) for F in flips)
                        ext += z2; agree += (z2 == gen)
                ok = (agree == tested); allok &= ok
                out(f"{name} cover={cover} t={t} (Sigma {sum(t)%2}): sets {len(M)}, variables {N}, sections {tested}, "
                    f"Z_2-extendable {ext}, agree {agree}  [{time.time()-t0:.1f}s]")
    out(f"Part 2: Corollary 5.7 holds in all cases: {allok}")
    return allok

# ---------- Part 3 ----------
def local_group(n, E, t, v):
    """A_v by brute force: fibre-preserving automorphisms of G^t[X_v], as sets of swapped edge fibres."""
    adj, proj, inc = e1(n, E, t)
    X = [x for x in adj if proj[x] == ('V', v) or (proj[x][0] == 'E' and proj[x][1] in inc[v])]
    sub = {x: adj[x] & set(X) for x in X}
    col = {x: proj[x] for x in X}
    if not X: return [frozenset()]
    res = set()
    for phi in all_isos(sub, sub, col, col):
        res.add(frozenset(k for k in inc[v] if phi[('E', k, 0)] == ('E', k, 1)))
    return sorted(res, key=sorted)

def part3():
    out("")
    out("== Part 3. Degenerate cases ==")
    allok = True
    # |V| = 1
    A0, _, _ = e1(1, [], [0]); A1, _, _ = e1(1, [], [1])
    i00 = len(all_isos(A0, A0)); i11 = len(all_isos(A1, A1)); i01 = len(all_isos(A0, A1))
    ok = (len(A0), len(A1), i00, i11, i01) == (1, 0, 1, 1, 0)
    allok &= ok
    out(f"|V|=1: |G^0|={len(A0)}, |G^1|={len(A1)}; isos 0->0: {i00}, 1->1: {i11}, 0->1: {i01} "
        f"(Theorem 1.7 and Corollary 1.8 hold; P_v(1) is empty, so the torsor of Section 2 is not defined): {ok}")
    # Theorem 2.5(a) for every simple G: H^0(G;A) = compatible families of A_v  ~  ker(boundary)
    cases = [("K1+K1", 2, []), ("K2+K1", 3, [(0, 1)]), ("K2+K2", 4, [(0, 1), (2, 3)]),
             ("C3+K1", 4, [(0, 1), (1, 2), (2, 0)]), ("P3+C3", 6, [(0, 1), (1, 2), (3, 4), (4, 5), (5, 3)])]
    for name, n, E in cases:
        for t in itertools.product((0, 1), repeat=n):
            t = list(t)
            Av = {v: local_group(n, E, t, v) for v in range(n)}
            even_ok = all(set(Av[v]) == {frozenset(F) for r in range(0, len([k for k in range(len(E)) if v in E[k]]) + 1, 2)
                                          for F in itertools.combinations([k for k in range(len(E)) if v in E[k]], r)}
                          for v in range(n))
            # H^0: families (a_v) with a_v in A_v, compatible on every edge
            h0 = 0
            for fam in itertools.product(*[Av[v] for v in range(n)]):
                if all((k in fam[a]) == (k in fam[b]) for k, (a, b) in enumerate(E)): h0 += 1
            ker = sum(1 for rr in range(len(E) + 1) for F in itertools.combinations(range(len(E)), rr)
                      if all(sum(1 for k in F if v in E[k]) % 2 == 0 for v in range(n)))
            ok = even_ok and h0 == ker
            allok &= ok
            if not ok: out("MISMATCH", name, t, h0, ker, even_ok)
        out(f"{name}: Theorem 2.5(a) (A_v = even subsets of E(v); |H^0| = |ker d|) for all {2**n} charges: "
            f"{allok}")
    out(f"Part 3: all degenerate checks as predicted: {allok}")
    return allok

# ---------- Part 4 ----------
def cfi(n, E, T, chartreuse=True):
    """CFI 1992: X(v) copies of X_k, pairs a(v,k), b(v,k) per incident edge k, middle m(v,S) with
    S an even subset of the incident edges, joined to a(v,k) for k in S and b(v,k) otherwise;
    edges a-a, b-b between the two pairs of edge k, reversed (a-b, b-a) for k in T.
    Colours: middle 'M'; pair vertices 'P'; mates c(v,k) 'C' joined to a(v,k), b(v,k)."""
    inc = {v: [k for k, (a, b) in enumerate(E) if v in (a, b)] for v in range(n)}
    adj = {}; col = {}; proj = {}
    def add(x, c, p): adj[x] = set(); col[x] = c; proj[x] = p
    def edge(x, y): adj[x].add(y); adj[y].add(x)
    for v in range(n):
        for k in inc[v]:
            add(('a', v, k), 'P', ('pair', v, k)); add(('b', v, k), 'P', ('pair', v, k))
            if chartreuse:
                add(('c', v, k), 'C', ('pair', v, k)); edge(('c', v, k), ('a', v, k)); edge(('c', v, k), ('b', v, k))
        for r in range(0, len(inc[v]) + 1, 2):
            for S in itertools.combinations(inc[v], r):
                x = ('m', v, frozenset(S)); add(x, 'M', ('gad', v))
                for k in inc[v]: edge(x, ('a' if k in S else 'b', v, k))
    for k, (v, w) in enumerate(E):
        if k in T: edge(('a', v, k), ('b', w, k)); edge(('b', v, k), ('a', w, k))
        else: edge(('a', v, k), ('a', w, k)); edge(('b', v, k), ('b', w, k))
    return adj, col, proj

def part4():
    out("")
    out("== Part 4. Section 4 item 3: colour-preserving isomorphisms of the 1992 graphs are over some sigma ==")
    allok = True
    cases = [g for g in GRAPHS if g[0] in ("C3", "C4", "C5", "diamond", "K4", "K23")]
    for name, n, E in cases:
        t0 = time.time(); AutG = aut_base(n, E)
        Ts = [set(), {0}, {0, 1}]
        line = []
        for T in Ts:
            A, cA, pA = cfi(n, E, T)
            for T2 in (set(), {len(E) - 1}):
                B, cB, pB = cfi(n, E, T2)
                isos = all_isos(A, B, cA, cB)
                over = 0
                for phi in isos:
                    # induced map on gadgets and pairs
                    psi = {}
                    good = True
                    for x, p in pA.items():
                        q = pB[phi[x]]
                        if psi.setdefault(p, q) != q: good = False; break
                    if not good: continue
                    sig = tuple(psi[('gad', v)][1] for v in range(n))
                    if sig in AutG and all(psi[('pair', v, k)][1] == sig[v] and
                                           set(E[psi[('pair', v, k)][2]]) == {sig[a] for a in E[k]}
                                           for v in range(n) for k in range(len(E)) if v in E[k]):
                        over += 1
                exp = len(AutG) * 2 ** (len(E) - n + 1) if len(T) % 2 == len(T2) % 2 else 0
                ok = (over == len(isos) == exp); allok &= ok
                line.append(f"|T|={len(T)},|T'|={len(T2)}: {len(isos)} isos, over sigma {over}, expected {exp}")
        out(f"{name}: " + "; ".join(line) + f"  [{time.time()-t0:.1f}s]")
    # without the chartreuse mates and without pair colours, on C4: are pairs still preserved?
    A, cA, pA = cfi(4, GRAPHS[6][2], set(), chartreuse=False)
    isos = all_isos(A, A, cA, cA)
    pairs_kept = sum(1 for phi in isos if all(pA[phi[('a', v, k)]] == pA[phi[('b', v, k)]]
                                              for v in range(4) for k in range(4) if v in GRAPHS[6][2][k]))
    out(f"C4 without mates c(v,w): {len(isos)} colour-preserving automorphisms, of which {pairs_kept} map every pair "
        f"onto a pair (the premise 'pairs go to pairs' needs the mates or pair colours)")
    out(f"Part 4: all colour-preserving isomorphisms (with mates) are over some sigma, counts as predicted: {allok}")
    return allok

if __name__ == "__main__":
    T0 = time.time()
    r = [part1(), part2(), part3(), part4()]
    out("")
    out(f"ALL PARTS OK: {all(r)}   total {time.time()-T0:.0f}s")
    here = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here, "audit2_T-04_check.log"), "w").write("\n".join(LOG) + "\n")
