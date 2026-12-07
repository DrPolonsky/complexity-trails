"""Audit T-07, first audit.  Standard library only.  Run: python3 -I <this file>

Part A. Parameter elimination for fixed points (Otto 1997, Lemma 1.28; note T-07,
Lemma 4.3, Step 0).  Claim under test: for an operator family (F_z) indexed by a
parameter z, the fixed point of the combined operator
    G(Z) = { (z, a) : a in F_z(Z_z) },  Z_z = { a : (z, a) in Z },
has as z-slice the fixed point of F_z, "for ifp, lfp and pfp alike".
  A1. The explicit formula phi(X,x,z) = (E(z,z) & ~X x) | (~E(z,z) & x = x) on the
      structure ({0,1}, E = {(0,0)}): slice-wise pfp vs pfp of the combined operator.
  A2. Random operators on small sets: ifp always agrees slice-wise; lfp of random
      monotone operators always agrees; pfp disagrees in some cases.
Part B. CFI 1992, proof of Remark 7.2: "sigma_n in C_k, k the number of distinct
variables of sigma".  sigma = forall x forall y [lfp_{X,x}(x = y | exists y (X y & E y x))](x)
uses two variables and expresses connectivity.  The 6-cycle and two disjoint triangles
are C^2-equivalent (joint stable colouring of pairs, the C^2 refinement of Otto 1997,
Prop. 2.15 / Thm 2.28), yet sigma separates them.  So sigma_6 is not in C^2.
Mutation: replace the second graph by a 6-cycle; then the check must report no
separation.
"""
import itertools
import random

random.seed(20261207)
fails = 0


def report(name, ok, detail=""):
    global fails
    if not ok:
        fails += 1
    print(("PASS " if ok else "FAIL ") + name + ((" : " + detail) if detail else ""))


# ---------------- Part A ----------------
def pfp(F, start=frozenset()):
    seen = []
    X = start
    while X not in seen:
        seen.append(X)
        Y = F(X)
        if Y == X:
            return X
        X = Y
    return frozenset()  # cycle without a stationary stage


def ifp(F):
    X = frozenset()
    while True:
        Y = X | F(X)
        if Y == X:
            return X
        X = Y


def lfp_iter(F):
    X = frozenset()
    while True:
        Y = F(X)
        if Y == X:
            return X
        X = Y


def combined(Fs):
    """Fs: dict z -> operator on subsets of A.  Returns operator on subsets of Z x A."""
    def G(Z):
        out = set()
        for z, F in Fs.items():
            slice_z = frozenset(a for (zz, a) in Z if zz == z)
            out |= {(z, a) for a in F(slice_z)}
        return frozenset(out)
    return G


def slice_of(Z, z):
    return frozenset(a for (zz, a) in Z if zz == z)


# A1: the explicit formula
A = [0, 1]
E = {(0, 0)}


def F_phi(z):
    def F(X):
        if (z, z) in E:
            return frozenset(x for x in A if x not in X)
        return frozenset(A)
    return F


Fs = {z: F_phi(z) for z in A}
G = combined(Fs)
P = pfp(G)
slicewise = {z: pfp(Fs[z]) for z in A}
combined_slices = {z: slice_of(P, z) for z in A}
print("A1 slice-wise pfp:", {z: sorted(v) for z, v in slicewise.items()})
print("A1 combined pfp slices:", {z: sorted(v) for z, v in combined_slices.items()})
report("A1 pfp parameter elimination fails on ({0,1},E={(0,0)}), z=1",
       slicewise[1] == frozenset(A) and combined_slices[1] == frozenset())
I_ = ifp(G)
report("A1 control: ifp slices agree", all(slice_of(I_, z) == ifp(Fs[z]) for z in A))

# A2: random operators
subsets = lambda U: [frozenset(c) for r in range(len(U) + 1) for c in itertools.combinations(U, r)]


def random_op(U):
    table = {S: frozenset(random.sample(U, random.randint(0, len(U)))) for S in subsets(U)}
    return lambda X: table[X]


def random_monotone_op(U):
    # monotone: F(S) = union of g(a) over a in S, union a constant set
    g = {a: frozenset(random.sample(U, random.randint(0, len(U)))) for a in U}
    c = frozenset(random.sample(U, random.randint(0, 1)))
    def F(X):
        out = set(c)
        for a in X:
            out |= g[a]
        return frozenset(out)
    return F


trials, ifp_bad, lfp_bad, pfp_bad = 2000, 0, 0, 0
for t in range(trials):
    U = list(range(random.randint(1, 3)))
    zs = list(range(random.randint(2, 3)))
    Fs = {z: random_op(U) for z in zs}
    G = combined(Fs)
    if any(slice_of(ifp(G), z) != ifp(Fs[z]) for z in zs):
        ifp_bad += 1
    if any(slice_of(pfp(G), z) != pfp(Fs[z]) for z in zs):
        pfp_bad += 1
    Ms = {z: random_monotone_op(U) for z in zs}
    H = combined(Ms)
    if any(slice_of(lfp_iter(H), z) != lfp_iter(Ms[z]) for z in zs):
        lfp_bad += 1
print(f"A2 {trials} random cases: ifp mismatches {ifp_bad}, lfp mismatches {lfp_bad}, pfp mismatches {pfp_bad}")
report("A2 ifp slice-wise always", ifp_bad == 0)
report("A2 lfp (monotone) slice-wise always", lfp_bad == 0)
report("A2 pfp slice-wise fails in some cases", pfp_bad > 0)


# ---------------- Part B ----------------
def cycle(n, offset=0):
    return {(offset + i, offset + (i + 1) % n) for i in range(n)} | {(offset + (i + 1) % n, offset + i) for i in range(n)}


def c2_equivalent(V1, E1, V2, E2):
    """Joint stable colouring of ordered pairs over the disjoint union (C^2 refinement).
    Pairs (a,b) with a,b in the same graph.  Initial colour: atomic type.
    Refinement: colour(a,b) + multiset of colours of (c,b) over c, and of (a,c) over c."""
    graphs = [(0, V1, E1), (1, V2, E2)]
    pairs = [(g, a, b) for (g, V, Eg) in graphs for a in V for b in V]
    Edict = {0: E1, 1: E2}
    col = {p: (p[1] == p[2], (p[1], p[2]) in Edict[p[0]], (p[2], p[1]) in Edict[p[0]]) for p in pairs}
    Vd = {0: V1, 1: V2}
    while True:
        sig = {}
        for (g, a, b) in pairs:
            m1 = tuple(sorted(repr(col[(g, c, b)]) for c in Vd[g]))
            m2 = tuple(sorted(repr(col[(g, a, c)]) for c in Vd[g]))
            sig[(g, a, b)] = (repr(col[(g, a, b)]), m1, m2)
        names = {s: i for i, s in enumerate(sorted(set(sig.values())))}
        new = {p: names[sig[p]] for p in pairs}
        if len(set(new.values())) == len(set(col.values())):
            col = new
            break
        col = new
    h1 = sorted(col[p] for p in pairs if p[0] == 0)
    h2 = sorted(col[p] for p in pairs if p[0] == 1)
    return h1 == h2


def sigma_connectivity(V, Eg):
    """forall x forall y [lfp_{X,x}(x = y | exists y (X y & E y x))](x), y the parameter."""
    for yv in V:
        def F(X):
            return frozenset(x for x in V if x == yv or any((w in X) and ((w, x) in Eg) for w in V))
        R = lfp_iter(F)
        if any(x not in R for x in V):
            return False
    return True


V6 = list(range(6))
C6 = cycle(6)
T2 = cycle(3) | cycle(3, 3)
eq = c2_equivalent(V6, C6, V6, T2)
s1, s2 = sigma_connectivity(V6, C6), sigma_connectivity(V6, T2)
print(f"B C6 vs 2C3: C2-equivalent {eq}; sigma on C6 {s1}, on 2C3 {s2}")
report("B sigma (2 variables) separates two C2-equivalent graphs of size 6", eq and s1 and not s2)
# control: C^2 refinement does separate a triangle plus isolated... (path P3 vs triangle)
P3 = {(0, 1), (1, 0), (1, 2), (2, 1)}
report("B control: refinement separates P3 from C3", not c2_equivalent([0, 1, 2], P3, [0, 1, 2], cycle(3)))
# mutation: second graph replaced by C6 -> no separation may be reported
eqm = c2_equivalent(V6, C6, V6, C6)
sm = sigma_connectivity(V6, C6)
report("B mutation: C6 vs C6 gives no separation", eqm and (s1 == sm))

print(f"TOTAL FAILURES {fails}")
