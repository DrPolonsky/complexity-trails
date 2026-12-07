"""A-04 audit: generator (knows coordinates) and tests of the independent implementation.

Run: python3 -I checks/audit_A-04_impl_tests.py [nmax]
The procedure (audit_A-04_impl_procedure.py) sees only (U, R) with fresh opaque atoms.
"""
import os
import random
import sys
import time

import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "audit_impl_procedure",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit_A-04_impl_procedure.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
procedure, Atom, Fail = _mod.procedure, _mod.Atom, _mod.Fail


def make_input(n, t, rng, edge_atoms=None):
    """CFI graph of STATE.md E1 over Q_n with charge t (list of 0/1 per vertex).
    Returns (U, R, coord) ; coord is used by the tests only."""
    edges = [(x, j) for x in range(1 << n) for j in range(n) if not (x >> j) & 1]
    if edge_atoms is None:
        edge_atoms = {(e, b): Atom() for e in edges for b in (0, 1)}
    gv = {}
    R = []
    for v in range(1 << n):
        star = [(v & ~(1 << j), j) for j in range(n)]
        for X in range(1 << n):
            if bin(X).count("1") % 2 != t[v]:
                continue
            g = Atom()
            gv[(v, X)] = g
            for j in range(n):
                R.append(frozenset([g, edge_atoms[(star[j], (X >> j) & 1)]]))
    rng.shuffle(R)
    U = frozenset(list(edge_atoms.values()) + list(gv.values()))
    return U, frozenset(R), dict(edge_atoms=edge_atoms, gv=gv, edges=edges)


def img(x, phi, memo):
    r = memo.get(x)
    if r is not None:
        return r
    if isinstance(x, frozenset):
        r = frozenset(img(y, phi, memo) for y in x)
    else:
        r = phi[x]
    memo[x] = r
    return r


def random_aut(n, t, coord, rng):
    """A random automorphism rho_F hat-sigma of G^t, as a map on atoms."""
    perm = list(range(n))
    rng.shuffle(perm)
    s = rng.randrange(1 << n)

    def sig(x):
        y = 0
        for j in range(n):
            if (x >> j) & 1:
                y |= 1 << perm[j]
        return y ^ s

    inv = {sig(x): x for x in range(1 << n)}
    c = [t[v] ^ t[inv[v]] for v in range(1 << n)]
    F = set()
    for v in range(1 << n):
        if c[v]:
            x = v
            for j in range(n):          # path from v to 0
                if (x >> j) & 1:
                    F ^= {(x & ~(1 << j), j)}
                    x &= ~(1 << j)
    # add a random element of ker(boundary): a random sum of 4-cycles
    for x in range(1 << n):
        for a in range(n):
            for b in range(a + 1, n):
                if not (x >> a) & 1 and not (x >> b) & 1 and rng.randrange(2):
                    F ^= {(x, a), (x | (1 << a), b), (x | (1 << b), a), (x, b)}

    def sig_edge(e):
        x, j = e
        a, b = sig(x), sig(x | (1 << j))
        return (min(a, b), perm[j])

    phi = {}
    ea = coord["edge_atoms"]
    for (e, b), a in ea.items():
        f = sig_edge(e)
        phi[a] = ea[(f, b ^ (1 if f in F else 0))]
    for (v, X), g in coord["gv"].items():
        w = sig(v)
        Y = 0
        for j in range(n):
            if (X >> j) & 1:
                Y |= 1 << perm[j]
        for j in range(n):
            if ((w & ~(1 << j)), j) in F:
                Y ^= 1 << j
        phi[g] = coord["gv"][(w, Y)]
    return phi


def tc_size(x, seen):
    stack = [x]
    while stack:
        y = stack.pop()
        if y in seen:
            continue
        seen.add(y)
        if isinstance(y, frozenset):
            stack.extend(y)
    return len(seen)


def log(*a):
    print(*a, flush=True)


def run(nmax):
    rng = random.Random(20261207)
    T0 = time.time()
    log("A-04 audit, independent implementation. seed 20261207")
    # n = 2: the procedure's preprocessing on the uncoloured graph
    for t in ([0, 0, 0, 0], [1, 0, 0, 0]):
        U, R, coord = make_input(2, t, rng)
        try:
            procedure(U, R)
            log("n=2 t=%s: preprocessing succeeded (unexpected)" % t)
        except Fail as e:
            log("n=2 t=%s: procedure stops: %s" % (t, e))
        degs = {}
        for r in R:
            for a in r:
                degs[a] = degs.get(a, 0) + 1
        log("n=2 t=%s: degree set of the CFI graph %s (edge atoms and gadget vertices both degree 2)"
            % (t, sorted(set(degs.values()))))

    # correctness
    plan = {3: "all", 4: 16, 5: 8, 6: 4, 7: 2, 8: 2}
    for n in range(3, nmax + 1):
        V = 1 << n
        if plan.get(n) == "all":
            charges = [[(c >> v) & 1 for v in range(V)] for c in range(1 << V)]
        else:
            charges = []
            k = plan.get(n, 2)
            for i in range(k):
                t = [rng.randrange(2) for _ in range(V)]
                if sum(t) % 2 != i % 2:        # alternate parities, twist at a random place
                    t[rng.randrange(V)] ^= 1
                charges.append(t)
        ok = 0
        t1 = time.time()
        for t in charges:
            U, R, coord = make_input(n, t, rng)
            acc, built, info = procedure(U, R, record=False)
            if acc == (sum(t) % 2 == 0):
                ok += 1
            else:
                log("WRONG OUTPUT n=%d t=%s accept=%s" % (n, t, acc))
        log("n=%d correctness: %d/%d charges correct (%s), %.1fs" %
            (n, ok, len(charges), "all" if plan.get(n) == "all" else "random, both parities",
             time.time() - t1))

    # invariance, growth, degeneracy
    log("")
    log("growth table: n, N, |built|, |tc(built)| (distinct objects incl. atoms), "
        "sum of |x| over built, max |x|, max |tc(nu_C)|, |tc|/N")
    for n in range(3, nmax + 1):
        V = 1 << n
        N = (1 << n) * (n + (1 << (n - 1)))
        for par in (0, 1):
            t = [rng.randrange(2) for _ in range(V)]
            if sum(t) % 2 != par:
                t[rng.randrange(V)] ^= 1
            U, R, coord = make_input(n, t, rng)
            acc, built, info = procedure(U, R)
            assert acc == (par == 0)
            # renaming test: fresh atoms, random bijection
            reps = 2 if n <= 5 else 1
            for _ in range(reps):
                atoms = list(U)
                fresh = [Atom() for _ in atoms]
                rng.shuffle(fresh)
                pi = dict(zip(atoms, fresh))
                memo = {}
                R2 = list(frozenset(pi[a] for a in r) for r in R)
                rng.shuffle(R2)
                acc2, built2, _ = procedure(frozenset(fresh), frozenset(R2))
                same = (frozenset(img(x, pi, memo) for x in built) == frozenset(built2))
                log("n=%d par=%d renaming test: family equal to image: %s; output %s/%s"
                    % (n, par, same, acc, acc2))
            # automorphism test: phi in Aut(G^t), family must be closed
            for _ in range(reps + 1):
                phi = random_aut(n, t, coord, rng)
                okR = frozenset(frozenset(phi[a] for a in r) for r in R) == R
                memo = {}
                fam = frozenset(built)
                same = frozenset(img(x, phi, memo) for x in fam) == fam
                log("n=%d par=%d automorphism test: phi preserves R: %s; family closed under phi: %s"
                    % (n, par, okR, same))
            if par == 0:
                seen = set()
                for x in built:
                    tc_size(x, seen)
                tot = len(seen)
                summ = sum(len(x) for x in built)
                mx = max(len(x) for x in built)
                Vtop = max(info["Subcubes"], key=lambda S: len(S))
                facets = [S for S in info["Subcubes"] if len(info["sub_dirs"][S]) == n - 1]
                mtc = max(tc_size(info["nu"][S], set()) for S in facets[:2])
                log("GROWTH n=%d N=%d |built|=%d |tc|=%d sum|x|=%d max|x|=%d max|tc(nu_facet)|=%d |tc|/N=%.2f"
                    % (n, N, len(built), tot, summ, mx, mtc, tot / N))
        # degeneracy: same edge atoms, charges differing at one vertex w
        t = [rng.randrange(2) for _ in range(V)]
        if sum(t) % 2:
            t[0] ^= 1
        w = rng.randrange(V)
        t2 = list(t)
        t2[w] ^= 1
        U, R, coord = make_input(n, t, rng)
        U2, R2, coord2 = make_input(n, t2, rng, edge_atoms=coord["edge_atoms"])
        a1, b1, i1 = procedure(U, R, record=False)
        a2, b2, i2 = procedure(U2, R2, record=False)
        assert i1["Subcubes"] == i2["Subcubes"]
        same_pts = all(i1["pts"][Bk] == i2["pts"][Bk] for Bk in i1["pts"])
        # w's star
        ea = coord["edge_atoms"]
        star_w = frozenset(frozenset([ea[((w & ~(1 << j), j), 0)], ea[((w & ~(1 << j), j), 1)]])
                           for j in range(n))
        differ = [S for S in i1["Subcubes"] if i1["nu"][S] != i2["nu"][S]]
        contain = [S for S in i1["Subcubes"] if star_w in S]
        mind = min(len(i1["sub_dirs"][S]) for S in differ) if differ else None
        log("n=%d degeneracy: outputs %s/%s; block points identical: %s; entries differ at %d subcubes, "
            "subcubes containing w: %d, sets equal: %s; lowest dimension where they differ: %s"
            % (n, a1, a2, same_pts, len(differ), len(contain), set(differ) == set(contain), mind))
    # negative control: a procedure with a deliberate choice must fail the automorphism test
    for n in (3, 4):
        t = [0] * (1 << n)
        U, R, coord = make_input(n, t, rng)
        acc, built, info = procedure(U, R, control=True)
        fam = frozenset(built)
        res = []
        for _ in range(5):
            phi = random_aut(n, t, coord, rng)
            res.append(frozenset(img(x, phi, {}) for x in fam) == fam)
        log("NEGATIVE CONTROL n=%d (one split chosen by iteration order): output %s; "
            "family closed under 5 random automorphisms: %s" % (n, acc, res))
    log("total time %.1fs" % (time.time() - T0))


if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
