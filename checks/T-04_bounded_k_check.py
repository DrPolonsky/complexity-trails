# T-04_bounded_k_check.py -- computations for Theorem 5.6 and Corollary 5.7 of
# notes/t/T-04-twist-note.md (Section 5.3). Standard library only.
#   python3 T-04_bounded_k_check.py   (writes T-04_bounded_k_check.log next to this file)
#
# Question: on the cover of V(G^0) by all subsets of size <= k, with the presheaf S of
# colour-preserving partial isomorphisms G^0 -> G^t (colour = fibre of pi), is the empty section
# Z_2-extendable, i.e. is there a family r_U in Z_2[S(U)], |U| <= k, compatible under restriction,
# with coefficient sum 1?  If it is NOT, then no section at all is Z_2- or Z-extendable.
# If it IS, nothing follows for Z (only Z_2 is computed here).
# Compatibility for a downward-closed cover is equivalent to r_U|_{U - u} = r_{U - u} for all U, u.
# Part 2 (added in run 2) tests Corollary 5.7 of the note: single sections on V(G^0)^{<=2}.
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


# ---------- Part 2 (run 2): Corollary 5.7, single sections on V(G^0)^{<=2} ----------
# For every set C of size <= 2 and every section s on C: Z_2-extendable on V(G^0)^{<=2}
# (Gaussian elimination: homogeneous compatibility rows reduced once, then the constraint
# rows r_C = s added to a copy of the basis) against "extends to a flip phi_F with boundary t".
def build(n, E, t, k):
    A, cA = cfi(n, E, [0] * n); B, cB = cfi(n, E, t)
    VA = sorted(A, key=repr); byc = {}
    for y in B: byc.setdefault(cB[y], []).append(y)
    secs = {}
    for size in range(k + 1):
        for U in itertools.combinations(VA, size):
            res = []
            for img in itertools.product(*[byc[cA[u]] for u in U]):
                if len(set(img)) < size: continue
                if all((U[j] in A[U[i]]) == (img[j] in B[img[i]]) for i in range(size) for j in range(i + 1, size)):
                    res.append(img)
            secs[U] = res
    var = {}
    for U, L in secs.items():
        for sct in L: var[(U, sct)] = len(var) + 1
    basis = {}
    def insert(bs, x):
        while x > 1:
            p = x.bit_length() - 1
            if p in bs: x ^= bs[p]
            else: bs[p] = x; return True
        return x != 1                      # False iff the row reduced to 0 = 1
    for U, L in secs.items():
        for i in range(len(U)):
            W = U[:i] + U[i + 1:]
            for w in secs[W]:
                row = 1 << var[(W, w)]
                for sct in L:
                    if sct[:i] + sct[i + 1:] == w: row ^= 1 << var[(U, sct)]
                insert(basis, row)
    return secs, var, basis, insert

def flip_image(x, F, st):
    if x[0] == 'e': return ('e', x[1], x[2] ^ (1 if x[1] in F else 0))
    return ('g', x[1], frozenset(x[2] ^ (F & set(st[x[1]]))))

def boundary(n, E, F):
    t = [0] * n
    for k in F: a, b = E[k]; t[a] ^= 1; t[b] ^= 1
    return t

out("")
out("== Part 2: single sections on V(G^0)^{<=2}: Z_2-extendable iff extends to an isomorphism over G ==")
cases2 = [("P3", 3, [(0, 1), (1, 2)]), ("K13", 4, [(0, 1), (0, 2), (0, 3)]),
          ("C3", 3, [(0, 1), (1, 2), (2, 0)]), ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
          ("paw", 4, [(0, 1), (1, 2), (2, 0), (0, 3)]), ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])]
all_ok = True
for name, n, E in cases2:
    st = star(n, E)
    for t in ([0] * n, [1] + [0] * (n - 1)):
        t0 = time.time()
        secs, var, basis, insert = build(n, E, t, 2)
        flips = [set(F) for r in range(len(E) + 1) for F in itertools.combinations(range(len(E)), r)
                 if boundary(n, E, F) == t]
        tested = ext = agree = 0
        for C, L in secs.items():
            for sct in L:
                bs = dict(basis); ok = True
                for s2 in L:
                    if not insert(bs, (1 << var[(C, s2)]) | (1 if s2 == sct else 0)): ok = False; break
                gen = any(all(flip_image(C[j], F, st) == sct[j] for j in range(len(C))) for F in flips)
                tested += 1; ext += ok; agree += (ok == gen)
        all_ok &= (agree == tested)
        out(f"{name} total charge {sum(t) % 2}: sections {tested}; Z_2-extendable {ext}; agree with genuine extension {agree}"
            f"   [{time.time() - t0:.1f}s]")
out(f"Corollary 5.7 holds in all cases: {all_ok}")

here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, "T-04_bounded_k_check.log"), "w").write("\n".join(LOG) + "\n")
