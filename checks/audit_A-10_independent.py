"""A-10 audit: independent check of notes/a/A-10-literature-convention.md.

Written by the auditor from the sources, not from the builder's script.

Generator (gen_lit): the CFI graph G^S of Pago 2023 (arXiv 2302.05426v1, TeX source
Section 3, lines 574-591 of fullVersion.tex; same text in the MFCS version p. 5 and the
dissertation p. 90), over the hypercube Q_n = ({0,1}^n, Hamming distance one):
  universe  E^ = {e_0, e_1 : e in E}  and  v^X for X subset of E(v), |X| even if v not in S,
            odd if v in S;
  edges     {v^X, e_i} for e in E(v), i = |X cap {e}|   (the source's next sentence: "for
            every v, we connect each v^X with the edge-gadgets of all edges e in E(v)")
            and {e_0, e_1} for every e in E.
Atoms are fresh opaque objects (class Atom of the reference procedure, hashed by identity),
created in random order; the edge list is shuffled. Labels are kept for the checks only.

E1 graph (gen_e1): STATE.md E1 on the same atoms: gadget vertex X at v joined to e^1 for
e in X and e^0 for the other edges at v; no e^0 e^1 edge.

Translation (note A-10 part 3.2/3.3, route (a)), written here from the note's formulas:
  EA' = {x : Four'(x) and exists y != z in N'(x) with N'(y) cap N'(z) = {x}}
  phi(x, y) = R'(x, y) and not (x in EA' and y in EA').
Route (b) (note part 3.7):
  EA_b = {x : psi'(x) and Three'(x) and (Four'(x) or no atom has Four')},
  P_b  = {{x, y} : x, y in EA_b, x != y, R'(x, y)},  GV_b = U - EA_b.

Checks:
  T1  F1-F3 and degrees; EA' = edge atoms (L1), for n = 3..NMAX_L1.
  T2  phi equals the E1 relation for t = 1_S exactly (L2); for n = 3..NMAX_L1.
  T3  reference procedure (checks/audit_A-04_impl_procedure.py, unchanged) on (U, phi):
      output = (|S| even); for n = 3..NMAX_RUN, twists at several places, both parities.
  T4  renaming: fresh atoms through a random bijection sigma; built objects map exactly.
  T5  route (b) preprocessing (L5) for n = 2..NMAX_L1: EA_b = edge atoms, P_b = mate pairs,
      N'(g) = N_E1(g) on gadget vertices.
  T6  n = 2: degrees, EA' (route (a)), cycle structure of the E1 graph; and a variant of the
      reference procedure whose preprocessing lines I1/I2 are replaced by EA_b and P_b
      (everything else verbatim), on all 16 charge sets, with renaming.
  T7  reverse translation (L3) with the reference procedure's own pair definition I2
      (N2(x) - {x} = N2(y) - {y}) on the E1 graph: adding those pairs gives R'.
Small cases prove nothing for all n.
Run: python3 -I checks/audit_A-10_independent.py
"""
import importlib.util
import itertools
import os
import random
import sys
import time

sys.setrecursionlimit(100000)
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "audit_A-04_impl_procedure.py")


def load_ref():
    spec = importlib.util.spec_from_file_location("ref_proc", REF)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ref = load_ref()
Atom = ref.Atom
FS = frozenset


def load_variant():
    """The reference procedure with the preprocessing lines I1 (edge atoms) and I2 (pairs)
    replaced by given sets. Every other line is the reference text, unchanged."""
    src = open(REF).read()
    a = src.index("    def is_edge_atom(x):")
    b = src.index("    EA = frozenset(x for x in U if is_edge_atom(x))\n")
    b_end = b + len("    EA = frozenset(x for x in U if is_edge_atom(x))\n")
    assert src.count("    def is_edge_atom(x):") == 1
    src = src[:a] + "    EA = GIVEN_EA\n" + src[b_end:]
    c = src.index("    grp = {}\n")
    d = src.index("    Pairs = frozenset(frozenset(s) for s in grp.values())\n")
    d_end = d + len("    Pairs = frozenset(frozenset(s) for s in grp.values())\n")
    src = src[:c] + "    Pairs = GIVEN_PAIRS\n" + src[d_end:]
    src = src.replace("def procedure(U, R, record=True, control=False):",
                      "def procedure(U, R, GIVEN_EA, GIVEN_PAIRS, record=True, control=False):")
    ns = {"__name__": "ref_variant"}
    exec(compile(src, "ref_variant", "exec"), ns)
    return ns["procedure"]


proc_b = load_variant()


# ---------------------------------------------------------------- generators
def hypercube(n):
    V = list(range(1 << n))
    E = [FS((v, v ^ (1 << j))) for v in V for j in range(n) if not (v >> j) & 1]
    Ev = {v: [e for e in E if v in e] for v in V}
    return V, E, Ev


def gen_lit(n, S, rng):
    V, E, Ev = hypercube(n)
    keys = []
    for e in E:
        keys += [("e", e, 0), ("e", e, 1)]
    for v in V:
        par = 1 if v in S else 0
        for r in range(len(Ev[v]) + 1):
            if r % 2 != par:
                continue
            for X in itertools.combinations(Ev[v], r):
                keys.append(("g", v, FS(X)))
    rng.shuffle(keys)
    atom = {k: Atom() for k in keys}
    R = []
    for k in keys:
        if k[0] == "g":
            _, v, X = k
            for e in Ev[v]:
                R.append(FS((atom[k], atom[("e", e, 1 if e in X else 0)])))
    for e in E:
        R.append(FS((atom[("e", e, 0)], atom[("e", e, 1)])))
    rng.shuffle(R)
    U = FS(atom.values())
    return U, FS(R), atom, (V, E, Ev)


def gen_e1(n, t, atom, base):
    """STATE.md E1 on the same atoms (gadget vertex X at v exists iff |X| = t(v) mod 2)."""
    V, E, Ev = base
    R = set()
    for k, a in atom.items():
        if k[0] == "g":
            _, v, X = k
            assert len(X) % 2 == t[v]
            for e in Ev[v]:
                R.add(FS((a, atom[("e", e, 1 if e in X else 0)])))
    return FS(R)


def adjacency(U, R):
    adj = {x: set() for x in U}
    for r in R:
        a, b = tuple(r)
        adj[a].add(b)
        adj[b].add(a)
    return {x: FS(s) for x, s in adj.items()}


def psi(x, adj):
    N = adj[x]
    for y in N:
        for z in N:
            if y is not z and (adj[y] & adj[z]) == FS((x,)):
                return True
    return False


def ea_prime(U, adj):
    # Four'(x): four pairwise distinct neighbours (on a set, this is |N'(x)| >= 4)
    return FS(x for x in U if len(adj[x]) >= 4 and psi(x, adj))


def translate(U, Rp):
    adj = adjacency(U, Rp)
    EA = ea_prime(U, adj)
    phi = FS(r for r in Rp if not (r <= EA))
    return EA, phi


def route_b(U, Rp):
    adj = adjacency(U, Rp)
    anyfour = any(len(adj[w]) >= 4 for w in U)
    EA = FS(x for x in U if psi(x, adj) and len(adj[x]) >= 3 and (len(adj[x]) >= 4 or not anyfour))
    P = FS(FS((x, y)) for x in EA for y in adj[x] if y in EA and y is not x)
    return EA, P, adj


def rename(obj, sigma, memo):
    if obj in memo:
        return memo[obj]
    if isinstance(obj, Atom):
        r = sigma[obj]
    else:
        r = FS(rename(o, sigma, memo) for o in obj)
    memo[obj] = r
    return r


def fresh_copy(U, R, rng):
    L = list(U)
    rng.shuffle(L)
    sigma = {a: Atom() for a in L}
    return FS(sigma.values()), FS(FS(sigma[a] for a in r) for r in R), sigma


def twist_sets(n, rng):
    V = list(range(1 << n))
    out = [set(), {0}, {V[-1]}, {rng.choice(V)}, {0, 1}, {0, V[-1]}, set(V)]
    for _ in range(3):
        out.append(set(v for v in V if rng.random() < 0.5))
    return out


def ncycles(U, R):
    adj = adjacency(U, R)
    seen = set()
    sizes = []
    for x in U:
        if x in seen:
            continue
        stack = [x]
        seen.add(x)
        c = 0
        while stack:
            y = stack.pop()
            c += 1
            for z in adj[y]:
                if z not in seen:
                    seen.add(z)
                    stack.append(z)
        sizes.append(c)
    return sorted(sizes)


def main():
    rng = random.Random(20261207)
    NMAX_L1 = int(os.environ.get("NMAX_L1", "7"))
    NMAX_RUN = int(os.environ.get("NMAX_RUN", "5"))
    NMAX_REN = int(os.environ.get("NMAX_REN", "5"))
    print("A-10 audit, independent check. seed 20261207")
    # ---------------- T1, T2, T5, T7
    for n in range(int(os.environ.get("NMIN_L1", "2")), NMAX_L1 + 1):
        t0 = time.time()
        for S in [set(), {0}, set(v for v in range(1 << n) if rng.random() < 0.5)]:
            U, Rp, atom, base = gen_lit(n, S, rng)
            V, E, Ev = base
            Nsz = len(U)
            assert Nsz == (1 << n) * (n + (1 << (n - 1))), "size"
            adj = adjacency(U, Rp)
            edge_atoms = FS(a for k, a in atom.items() if k[0] == "e")
            gadg = U - edge_atoms
            mates = FS(FS((atom[("e", e, 0)], atom[("e", e, 1)])) for e in E)
            degE = set(len(adj[a]) for a in edge_atoms)
            degG = set(len(adj[g]) for g in gadg)
            # F3: atom-atom edges are exactly the mates; no gadget-gadget edge
            F3 = (FS(r for r in Rp if r <= edge_atoms) == mates and not any(r <= gadg for r in Rp))
            t = {v: (1 if v in S else 0) for v in V}
            R1 = gen_e1(n, t, atom, base)
            line = "n=%d N=%d |S|=%d deg(edge atom)=%s deg(gadget)=%s F3=%s" % (
                n, Nsz, len(S), sorted(degE), sorted(degG), F3)
            EA, phi = translate(U, Rp)
            line += " | L1 EA'=edge atoms: %s (|EA'|=%d) | L2 phi=E1: %s" % (
                EA == edge_atoms, len(EA), phi == R1)
            EAb, Pb, _ = route_b(U, Rp)
            adj1 = adjacency(U, R1)
            L5 = (EAb == edge_atoms and Pb == mates and all(adj[g] == adj1[g] for g in gadg))
            line += " | L5 route(b): %s" % L5
            if n >= 3:
                # T7: reverse translation with the reference procedure's I2 on E1
                grp = {}
                for x in edge_atoms:
                    n2 = FS().union(*(adj1[g] for g in adj1[x])) - FS((x,))
                    grp.setdefault(n2, set()).add(x)
                P2 = FS(FS(s) for s in grp.values())
                line += " | L3 (I2 pairs on E1)+E1 = R': %s" % ((R1 | P2) == Rp)
            if n == 2:
                line += " | E1 component sizes %s; lit component sizes %s" % (ncycles(U, R1), ncycles(U, Rp))
            print(line + "  [%.1fs]" % (time.time() - t0))
            sys.stdout.flush()
    # ---------------- T3, T4: route (a) with the reference procedure
    NMIN_RUN = int(os.environ.get("NMIN_RUN", "3"))
    NTW = int(os.environ.get("NTW", "10"))
    for n in range(NMIN_RUN, NMAX_RUN + 1):
        t0 = time.time()
        ok = tot = ren_ok = ren_tot = 0
        for S in twist_sets(n, rng)[:NTW]:
            U, Rp, atom, base = gen_lit(n, S, rng)
            EA, phi = translate(U, Rp)
            acc, built, info = ref.procedure(U, phi)
            even = (len(S) % 2 == 0)
            tot += 1
            ok += (acc == even)
            if n <= NMAX_REN:
                U2, Rp2, sigma = fresh_copy(U, Rp, rng)
                EA2, phi2 = translate(U2, Rp2)
                acc2, built2, info2 = ref.procedure(U2, phi2)
                memo = {}
                mapped = FS(rename(o, sigma, memo) for o in built)
                ren_tot += 1
                ren_ok += (mapped == FS(built2) and acc2 == acc)
        print("route (a) n=%d: output right %d/%d; renaming exact %d/%d  [%.1fs]" % (
            n, ok, tot, ren_ok, ren_tot, time.time() - t0))
        sys.stdout.flush()
    # ---------------- T6: n = 2
    n = 2
    V = list(range(4))
    okb = renb = 0
    allS = [set(c) for r in range(5) for c in itertools.combinations(V, r)]
    fails = []
    for S in allS:
        U, Rp, atom, base = gen_lit(n, S, rng)
        EA, phi = translate(U, Rp)
        assert EA == FS(), "route (a) EA' at n=2"
        EAb, Pb, _ = route_b(U, Rp)
        R = FS(r for r in Rp if not (r <= EAb))
        try:
            acc, built, info = proc_b(U, R, EAb, Pb)
        except ref.Fail as ex:
            fails.append((sorted(S), str(ex)))
            continue
        okb += (acc == (len(S) % 2 == 0))
        U2, Rp2, sigma = fresh_copy(U, Rp, rng)
        EAb2, Pb2, _ = route_b(U2, Rp2)
        R2 = FS(r for r in Rp2 if not (r <= EAb2))
        acc2, built2, info2 = proc_b(U2, R2, EAb2, Pb2)
        memo = {}
        renb += (FS(rename(o, sigma, memo) for o in built) == FS(built2) and acc2 == acc)
    print("n=2 route (a): EA' empty on all 16 charge sets (asserted)")
    print("n=2 route (b), reference procedure with I1/I2 replaced: output right %d/16; renaming exact %d/16; Fail %s" % (
        okb, renb, fails))
    # the reference procedure unchanged on the E1 graph at n = 2 (expected to fail)
    U, Rp, atom, base = gen_lit(2, set(), rng)
    t = {v: 0 for v in V}
    R1 = gen_e1(2, t, atom, base)
    try:
        ref.procedure(U, R1)
        print("n=2 reference procedure on E1: no Fail")
    except ref.Fail as ex:
        print("n=2 reference procedure on E1: Fail (%s)" % ex)


if __name__ == "__main__":
    main()
