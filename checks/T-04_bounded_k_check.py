# T-04_bounded_k_check.py -- exploratory computation for the open point "small covers" of
# notes/t/T-04-twist-note.md, Section 5.4. Standard library only.
#   python3 T-04_bounded_k_check.py   (writes T-04_bounded_k_check.log next to this file)
#
# Question: on the cover of V(G^0) by all subsets of size <= k, with the presheaf S of
# colour-preserving partial isomorphisms G^0 -> G^t (colour = fibre of pi), is the empty section
# Z_2-extendable, i.e. is there a family r_U in Z_2[S(U)], |U| <= k, compatible under restriction,
# with coefficient sum 1?  If it is NOT, then no section at all is Z_2- or Z-extendable.
# If it IS, nothing follows for Z (only Z_2 is computed here).
# Compatibility for a downward-closed cover is equivalent to r_U|_{U - u} = r_{U - u} for all U, u.
import itertools, os, sys, time

LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); LOG.append(s)

def star(n, E):
    st = {v: [] for v in range(n)}
    for k, (a, b) in enumerate(E): st[a].append(k); st[b].append(k)
    return st

def cfi(n, E, t):
    st = star(n, E); adj = {}; col = {}
    for k in range(len(E)):
        for i in (0, 1):
            x = ('e', k, i); adj[x] = set(); col[x] = ('E', k)
    for v in range(n):
        for r in range(len(st[v]) + 1):
            for S in itertools.combinations(st[v], r):
                if r % 2 != t[v] % 2: continue
                g = ('g', v, frozenset(S)); adj[g] = set(); col[g] = ('V', v)
                for k in st[v]:
                    x = ('e', k, 1 if k in S else 0); adj[g].add(x); adj[x].add(g)
    return adj, col

def solvable_f2(rows, nvar):
    """rows: ints, bit 0 = right-hand side, bits 1..nvar = variables. True iff consistent."""
    basis = {}
    for x in rows:
        while x > 1:
            p = x.bit_length() - 1
            if p in basis: x ^= basis[p]
            else: basis[p] = x; break
        if x == 1: return False          # reduced to 0 = 1
    return True

def empty_section_extendable(n, E, t, k):
    A, cA = cfi(n, E, [0] * n); B, cB = cfi(n, E, t)
    VA = sorted(A, key=repr); byc = {}
    for y in B: byc.setdefault(cB[y], []).append(y)
    secs = {}                            # U (tuple) -> list of sections (tuple of images)
    for size in range(k + 1):
        for U in itertools.combinations(VA, size):
            res = []
            for img in itertools.product(*[byc[cA[u]] for u in U]):
                if len(set(img)) < size: continue
                ok = True
                for i in range(size):
                    for j in range(i + 1, size):
                        if (U[j] in A[U[i]]) != (img[j] in B[img[i]]): ok = False; break
                    if not ok: break
                if ok: res.append(img)
            secs[U] = res
    var = {}
    for U, L in secs.items():
        for s in L: var[(U, s)] = len(var) + 1
    rows = []
    for U, L in secs.items():
        for i in range(len(U)):
            W = U[:i] + U[i + 1:]
            for w in secs[W]:
                row = 1 << var[(W, w)]
                for s in L:
                    if s[:i] + s[i + 1:] == w: row ^= 1 << var[(U, s)]
                rows.append(row)
    rows.append((1 << var[((), ())]) | 1)  # coefficient of the empty map = 1
    return solvable_f2(rows, len(var)), len(var), len(rows)

cases = [("C3", 3, [(0, 1), (1, 2), (2, 0)]),
         ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
         ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])]
plan = {"C3": [1, 2, 3, 4, 5, 6], "C4": [1, 2, 3, 4], "K4": [1, 2, 3]}
for name, n, E in cases:
    st = star(n, E); Xmax = max(2 ** (len(st[v]) - 1) + 2 * len(st[v]) for v in range(n))
    for k in plan[name]:
        for t in ([0] * n, [1] + [0] * (n - 1)):
            t0 = time.time()
            ok, nv, nr = empty_section_extendable(n, E, t, k)
            out(f"{name} (max |X_v| = {Xmax}) k={k} total charge {sum(t) % 2}: empty section Z_2-extendable: {ok}"
                f"   [variables {nv}, equations {nr}, {time.time() - t0:.1f}s]")

here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, "T-04_bounded_k_check.log"), "w").write("\n".join(LOG) + "\n")
