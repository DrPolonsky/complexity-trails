# a01_drr_restatement_check.py -- sanity checks for issue A-01 (notes/a/A-01-drr2008.md, part 3).
# Standard library only. Run:  python3 a01_drr_restatement_check.py   (writes a01_drr_restatement_check.log)
#
# It implements the objects of Section 5 of Dawar, Richerby, Rossman (preprint of 13 Aug 2007,
# journal version doi 10.1016/j.apal.2007.11.011): tau_i, tau~_i (Def. 8), mu_i, mu~_i (Def. 10),
# the substitution B and the parity function p, on small ordered base graphs, and tests:
#  (1) Lemma 12 at k = n: mu_n^S = mu_n^T iff |S| = |T| mod 2.
#  (2) Corollary 13: mu_n^T is fixed by every flip F in Z2^E.
#  (3) Claim R1 of the note: a flip F maps mu_k^T to mu_k^T if chi_k(F) = 0 and to mu~_k^T if chi_k(F) = 1,
#      where chi_k(F) = |F cap cut(P_k)| mod 2 and P_k = {v_1..v_k}. Same for tau_v with (dF)(v).
#  (4) Claim R2 of the note: for every labelling l in Z2^E, p(B_l(mu_k^T)) = sum_{i<=k} (t + dl)(v_i) mod 2,
#      and p(B_l(mu~_k^T)) = 1 + that. At k = n this is |T| mod 2 for every l (Lemma 16 for all T).
#  (5) Claim R3 of the note: the same contracted product along a balanced binary tree of vertex blocks
#      (tuples ordered left/right) gives a flip-invariant root whose p(B_l(.)) is |T| mod 2.
# Objects are hash-consed so that shared sub-objects are not copied.
import itertools, random, sys

LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)

# ---------- hash-consed hereditarily finite objects with tuples and atoms ----------
TABLE = {}   # key -> id
NODES = []   # id -> key
def intern(key):
    i = TABLE.get(key)
    if i is None:
        i = len(NODES); TABLE[key] = i; NODES.append(key)
    return i
def atom(label): return intern(('A', label))
def tup(ids): return intern(('T', tuple(ids)))
def fset(ids): return intern(('S', frozenset(ids)))
ZERO = atom(('bit', 0)); ONE = atom(('bit', 1))
def edge_atom(j, b): return atom(('e', j, b))

def flip(F, x, memo):
    """Apply the flip F (a set of edge indices) to object x."""
    if x in memo: return memo[x]
    k = NODES[x]
    if k[0] == 'A':
        lab = k[1]
        r = edge_atom(lab[1], lab[2] ^ 1) if (lab[0] == 'e' and lab[1] in F) else x
    elif k[0] == 'T':
        r = tup(flip(F, y, memo) for y in k[1])
    else:
        r = fset(flip(F, y, memo) for y in k[1])
    memo[x] = r; return r

def subst(l, x, memo):
    """B_l: replace atom e^b by the bit b xor l(e), for all edges at once."""
    if x in memo: return memo[x]
    k = NODES[x]
    if k[0] == 'A':
        lab = k[1]
        r = (ONE if (lab[2] ^ l[lab[1]]) else ZERO) if lab[0] == 'e' else x
    elif k[0] == 'T':
        r = tup(subst(l, y, memo) for y in k[1])
    else:
        r = fset(subst(l, y, memo) for y in k[1])
    memo[x] = r; return r

def par(x, memo):
    """The parity function p of the paper: bits, tuples by xor, sets by product (and)."""
    if x in memo: return memo[x]
    k = NODES[x]
    if k[0] == 'A':
        assert k[1][0] == 'bit'; r = k[1][1]
    elif k[0] == 'T':
        r = 0
        for y in k[1]: r ^= par(y, memo)
    else:
        r = 1
        for y in k[1]: r &= par(y, memo)
    memo[x] = r; return r

# ---------- graphs ----------
def path(n): return list(range(n)), [(i, i + 1) for i in range(n - 1)]
def cycle(n): return list(range(n)), [tuple(sorted((i, (i + 1) % n))) for i in range(n)]
def complete(n): return list(range(n)), [(i, j) for i in range(n) for j in range(i + 1, n)]
def hypercube(d):
    V = list(range(1 << d)); return V, sorted((u, u ^ (1 << i)) for u in V for i in range(d) if u < u ^ (1 << i))
def petersen():
    E = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return list(range(10)), sorted(tuple(sorted(e)) for e in E)

def star(V, E):
    """E(v) as the list of edge indices at v, in the lexicographic order of E."""
    S = {v: [] for v in V}
    for j, (a, b) in enumerate(E): S[a].append(j); S[b].append(j)
    return S

def tau_pair(St, v, tv):
    """(tau_v, tau~_v): neighbour tuples of gadget vertices v^X with |X| = tv mod 2, and the rest."""
    js = St[v]; even, odd = [], []
    for bits in itertools.product((0, 1), repeat=len(js)):
        t = tup(edge_atom(j, b) for j, b in zip(js, bits))
        (odd if sum(bits) % 2 else even).append(t)
    A, B = fset(even), fset(odd)
    return (B, A) if tv else (A, B)

def contract(a, at, b, bt):
    """Contracted product of the two 2-point torsors {a, at} and {b, bt} (Def. 10 shape)."""
    return fset([tup([a, b]), tup([at, bt])]), fset([tup([a, bt]), tup([at, b])])

def mus(V, E, T):
    """mu_k, mu~_k for k = 1..n along the order of V (Def. 10)."""
    St = star(V, E); res = []
    m, mt = tau_pair(St, V[0], int(V[0] in T)); res.append((m, mt))
    for v in V[1:]:
        t, tt = tau_pair(St, v, int(v in T))
        m, mt = contract(m, mt, t, tt); res.append((m, mt))
    return res

def tree_mu(V, E, T, block):
    """Balanced binary tree over the ordered vertex list; returns the root pair."""
    St = star(V, E)
    if len(block) == 1:
        v = block[0]; return tau_pair(St, v, int(v in T))
    h = len(block) // 2
    a, at = tree_mu(V, E, T, block[:h]); b, bt = tree_mu(V, E, T, block[h:])
    return contract(a, at, b, bt)

def boundary(E, F, V):
    d = {v: 0 for v in V}
    for j in F:
        a, b = E[j]; d[a] ^= 1; d[b] ^= 1
    return d

def all_or_sample(m, cap, rng):
    if 2 ** m <= cap:
        for bits in itertools.product((0, 1), repeat=m):
            yield {j for j in range(m) if bits[j]}
    else:
        for _ in range(cap):
            yield {j for j in range(m) if rng.random() < 0.5}

def run(name, V, E, rng, cap=512):
    n, m = len(V), len(E)
    fails = 0
    # (1) Lemma 12 at k = n, over random pairs S, T
    Ts = [set(v for v in V if rng.random() < 0.5) for _ in range(6)] + [set(), {V[-1]}]
    roots = {frozenset(T): mus(V, E, T)[-1][0] for T in Ts}
    for S in Ts:
        for T in Ts:
            same = roots[frozenset(S)] == roots[frozenset(T)]
            if same != (len(S) % 2 == len(T) % 2): fails += 1
    for T in Ts[:3]:
        seq = mus(V, E, T)
        root_tree = tree_mu(V, E, T, list(V))
        for F in all_or_sample(m, cap, rng):
            memo = {}
            d = boundary(E, F, V)
            # (2) super-symmetry of mu_n
            if flip(F, seq[-1][0], memo) != seq[-1][0]: fails += 1
            # (3) characters of tau_v and mu_k
            St = star(V, E)
            for k in range(n):
                v = V[k]
                tv, tvt = tau_pair(St, v, int(v in T))
                want = tvt if d[v] else tv
                if flip(F, tv, memo) != want: fails += 1
                chi = sum(d[V[i]] for i in range(k + 1)) % 2
                mk, mkt = seq[k]
                if flip(F, mk, memo) != (mkt if chi else mk): fails += 1
            # (5) tree version is flip-invariant
            if flip(F, root_tree[0], memo) != root_tree[0]: fails += 1
        # (4) valuations under labellings
        for l_set in all_or_sample(m, 64, rng):
            l = [1 if j in l_set else 0 for j in range(m)]
            dl = boundary(E, l_set, V)
            smemo, pmemo = {}, {}
            acc = 0
            for k in range(n):
                v = V[k]; acc ^= (int(v in T) ^ dl[v])
                mk, mkt = seq[k]
                if par(subst(l, mk, smemo), pmemo) != acc: fails += 1
                if par(subst(l, mkt, smemo), pmemo) != acc ^ 1: fails += 1
            if acc != len(T) % 2: fails += 1
            if par(subst(l, root_tree[0], smemo), pmemo) != len(T) % 2: fails += 1
    mode = "all" if 2 ** m <= cap else f"{cap} random"
    out(f"{name:12s} n={n:3d} m={m:3d}  flips per T: {mode:10s} labellings per T: "
        f"{'all' if 2 ** m <= 64 else '64 random':9s} T tested: 3 (8 for Lemma 12)  failures={fails}")
    return fails

def main():
    rng = random.Random(20261207)
    graphs = [("P4", path(4)), ("C5", cycle(5)), ("K4", complete(4)), ("K5", complete(5)),
              ("Q3", hypercube(3)), ("Petersen", petersen()), ("Q4", hypercube(4))]
    total = 0
    for name, (V, E) in graphs:
        total += run(name, V, E, rng)
    out("TOTAL failures:", total)
    out("objects interned:", len(NODES))
    with open(__file__.replace('.py', '.log'), 'w') as fh:
        fh.write("\n".join(LOG) + "\n")
    return 0 if total == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
