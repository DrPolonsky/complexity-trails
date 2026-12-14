"""audit_K-35_own.py  (audit of K-35, run 371, 14 Dec 2026)

Own code of the auditor. It shares no code with checks/K-35_mono_compose.c,
checks/K-35_mono_tt.c or checks/K-30_maj3sq_mono_depth.c. Pure Python, no packages.

Part 1. Functions on 3 bits, from their definitions as Python expressions (not from
tables): which of the 256 are monotone, which depend on all 3 variables, the orbits under
the 6 permutations of the variables. D_m of the 5 classes by enumerating all complete
trees of depth 1 (18 trees) and depth 2 (2^3 * 3^4 = 648 trees); a formula of depth <= d
can be padded to a complete tree of depth d (replace a leaf x by x AND x).

Part 2. For the 25 pairs: F = f<>g from the definitions; dependence on each of the 9
variables (so D_m >= 4: a formula of depth 3 has at most 8 leaves); the number of minimal
ones and maximal zeros (compared with |P_1|, |P_0| of the note).

Part 3. Every formula printed in checks/K-35_mono_compose.log after "substitution
formula" and "search witness" is parsed by an own parser, evaluated on all 512 inputs
against F, and its depth is counted.

Part 4 (only with the argument "cnf <pair> <depth> <file>"): writes a CNF for "a monotone
formula of depth <= d computes F on all 512 inputs" (complete binary tree, gate type per
inner node, one-hot leaf selector), and "decode <pair> <depth> <cnf> <model>" decodes and
checks a model. Used by checks/audit_K-35_sat.sh with the solver kissat.

Conventions as in the note: bit v of x in [0,512) is x_v; block i = x_{3i..3i+2}; a
function on 3 bits takes (z0, z1, z2) with z_p the variable p.
"""
import itertools
import re
import sys

DEF = {
    "AND3": lambda a, b, c: a & b & c,
    "OR3": lambda a, b, c: a | b | c,
    "MAJ3": lambda a, b, c: int(a + b + c >= 2),
    "A": lambda a, b, c: a & (b | c),
    "O": lambda a, b, c: a | (b & c),
}
ORDER = ["AND3", "OR3", "MAJ3", "A", "O"]
LOGNAME = {"AND3": "AND3", "OR3": "OR3", "MAJ3": "MAJ3", "A": "x0&(x1|x2)", "O": "x0|(x1&x2)"}
PTS3 = list(itertools.product([0, 1], repeat=3))  # (z0, z1, z2)


def tt3(h):
    return tuple(h(*z) for z in PTS3)


def bits9(x):
    return [(x >> v) & 1 for v in range(9)]


def compose(fn, gn):
    f, g = DEF[fn], DEF[gn]
    out = []
    for x in range(512):
        b = bits9(x)
        y = [g(b[3 * i], b[3 * i + 1], b[3 * i + 2]) for i in range(3)]
        out.append(f(*y))
    return out


def part1():
    print("== Part 1: functions on 3 bits ==")
    idx = {z: k for k, z in enumerate(PTS3)}
    allf = list(itertools.product([0, 1], repeat=8))  # value on PTS3[k]
    def mono(t):
        return all(t[idx[z]] <= t[idx[w]] for z in PTS3 for w in PTS3 if all(a <= b for a, b in zip(z, w)))
    def dep(t, v):
        return any(t[idx[z]] != t[idx[tuple(z[u] ^ (u == v) for u in range(3))]] for z in PTS3)
    mon = [t for t in allf if mono(t)]
    full = [t for t in mon if all(dep(t, v) for v in range(3))]
    perms = list(itertools.permutations(range(3)))
    def act(t, p):
        return tuple(t[idx[tuple(z[p[u]] for u in range(3))]] for z in PTS3)
    orbits = {}
    for t in full:
        key = min(act(t, p) for p in perms)
        orbits.setdefault(key, set()).add(t)
    print("functions: 256 (enumerated: %d); monotone: %d; monotone and depending on all 3: %d" % (len(allf), len(mon), len(full)))
    print("orbits under the 6 permutations: %d, sizes %s" % (len(orbits), sorted(len(o) for o in orbits.values())))
    named = {}
    for n in ORDER:
        t = tt3(DEF[n])
        o = [k for k, s in orbits.items() if t in s]
        named[n] = o[0] if o else None
        print("  %-5s truth values on (z0,z1,z2) in lexicographic order %s; in an orbit: %s, orbit size %d" % (n, t, bool(o), len(orbits[o[0]]) if o else 0))
    print("the 5 names lie in 5 distinct orbits: %s" % (len(set(named.values())) == 5 and None not in named.values()))
    # complete trees of depth 1 and 2
    var = [tt3(lambda a, b, c: a), tt3(lambda a, b, c: b), tt3(lambda a, b, c: c)]
    ops = [lambda u, w: tuple(p & q for p, q in zip(u, w)), lambda u, w: tuple(p | q for p, q in zip(u, w))]
    d1 = set()
    for o in ops:
        for l1 in var:
            for l2 in var:
                d1.add(o(l1, l2))
    d2 = set()
    n2 = 0
    for o0, o1, o2 in itertools.product(ops, repeat=3):
        for l in itertools.product(var, repeat=4):
            d2.add(o0(o1(l[0], l[1]), o2(l[2], l[3])))
            n2 += 1
    print("complete trees: depth 1: 18 trees, %d functions; depth 2: %d trees, %d functions" % (len(d1), n2, len(d2)))
    dm = {}
    for n in ORDER:
        t = tt3(DEF[n])
        dm[n] = 0 if t in var else 1 if t in d1 else 2 if t in d2 else None
    # MAJ3 upper bound 3 by an explicit formula
    maj_formula = tt3(lambda a, b, c: (a & b) | ((a & c) | (b & c)))
    if dm["MAJ3"] is None and maj_formula == tt3(DEF["MAJ3"]):
        dm["MAJ3"] = 3
    for n in ORDER:
        print("  D_m(%s) = %s" % (n, dm[n]))
    # D_m on each whole orbit: every member of the orbit of a name has the same status
    for n in ORDER:
        t = tt3(DEF[n])
        mem = orbits[named[n]]
        print("  orbit of %-5s: members in depth-1 set %s, in depth-2 set %s" % (n, sorted(int(m in d1) for m in mem), sorted(int(m in d2) for m in mem)))
    return dm


def parse(s):
    toks = re.findall(r"x\d|\(|\)|&|\|", s)
    pos = [0]
    def node():
        t = toks[pos[0]]
        if t == "(":
            pos[0] += 1
            a = node()
            op = toks[pos[0]]
            pos[0] += 1
            b = node()
            assert toks[pos[0]] == ")"
            pos[0] += 1
            return (op, a, b)
        pos[0] += 1
        return ("v", int(t[1]))
    r = node()
    assert pos[0] == len(toks), "trailing tokens"
    return r


def ev(t, b):
    if t[0] == "v":
        return b[t[1]]
    a, c = ev(t[1], b), ev(t[2], b)
    return a & c if t[0] == "&" else a | c


def dep_of(t):
    return 0 if t[0] == "v" else 1 + max(dep_of(t[1]), dep_of(t[2]))


def leaves(t):
    return 1 if t[0] == "v" else leaves(t[1]) + leaves(t[2])


def part2_3(dm):
    print("\n== Part 2 and 3: the 25 pairs ==")
    log = open("checks/K-35_mono_compose.log").read().split("\n")
    forms = {}
    cur = None
    for k, line in enumerate(log):
        m = re.match(r"-- pair f = (\S+), g = (\S+)", line)
        if m:
            cur = (m.group(1), m.group(2))
        m2 = re.match(r"(substitution formula|search witness): depth (\d+)", line)
        if m2:
            forms.setdefault(cur, []).append((m2.group(1), int(m2.group(2)), k + 2, log[k + 1].strip()))
    inv = {v: k for k, v in LOGNAME.items()}
    nform = 0
    for fn in ORDER:
        for gn in ORDER:
            F = compose(fn, gn)
            deps = [any(F[x] != F[x ^ (1 << v)] for x in range(512)) for v in range(9)]
            n1 = sum(1 for x in range(512) if F[x] and all(not F[x & ~(1 << v)] for v in range(9) if (x >> v) & 1))
            n0 = sum(1 for x in range(512) if not F[x] and all(F[x | (1 << v)] for v in range(9) if not (x >> v) & 1))
            ups = []
            for kind, dclaimed, line, s in forms[(LOGNAME[fn], LOGNAME[gn])]:
                t = parse(s)
                ok = all(ev(t, bits9(x)) == F[x] for x in range(512))
                ups.append("%s line %d: depth %d (log %d), %d leaves, equals F on 512: %s" % (
                    "subst" if kind.startswith("sub") else "witness", line, dep_of(t), dclaimed, leaves(t), ok))
                nform += 1
            best = min(int(u.split("depth ")[1].split()[0]) for u in ups if u.endswith("True"))
            print("PAIR %-4s %-4s  D_m(f)+D_m(g) = %d; depends on all 9: %s (so D_m >= 4); |P1| = %d, |P0| = %d; best checked upper %d"
                  % (fn, gn, dm[fn] + dm[gn], all(deps), n1, n0, best))
            for u in ups:
                print("    " + u)
    print("formulas parsed and checked: %d" % nform)


# ---------------- CNF (part 4) ----------------
def cnf(fn, gn, d, path, top=None):
    # top: None, "OR" (top gate fixed to OR), or "ORpts" (top gate OR, and the inputs are
    # only the minimal ones and maximal zeros of F; this uses the reduction to points)
    F = compose(fn, gn)
    if top == "ORpts":
        n1 = [x for x in range(512) if F[x] and all(not F[x & ~(1 << v)] for v in range(9) if (x >> v) & 1)]
        n0 = [x for x in range(512) if not F[x] and all(F[x | (1 << v)] for v in range(9) if not (x >> v) & 1)]
        XS = n1 + n0
    else:
        XS = list(range(512))
    ninner = 2 ** d - 1
    nnodes = 2 ** (d + 1) - 1
    nv = [0]
    def new():
        nv[0] += 1
        return nv[0]
    typ = {v: new() for v in range(1, ninner + 1)}          # true: AND, false: OR
    sel = {(l, j): new() for l in range(ninner + 1, nnodes + 1) for j in range(9)}
    val = {(v, x): new() for v in range(1, nnodes + 1) for x in XS}
    cl = []
    for l in range(ninner + 1, nnodes + 1):
        cl.append([sel[(l, j)] for j in range(9)])
        for j in range(9):
            for k in range(j + 1, 9):
                cl.append([-sel[(l, j)], -sel[(l, k)]])
        for x in XS:
            b = bits9(x)
            ones = [j for j in range(9) if b[j]]
            for j in range(9):
                cl.append([-sel[(l, j)], val[(l, x)] if b[j] else -val[(l, x)]])
            cl.append([-val[(l, x)]] + [sel[(l, j)] for j in ones])
    for v in range(1, ninner + 1):
        t = typ[v]
        for x in XS:
            c, a, b = val[(v, x)], val[(2 * v, x)], val[(2 * v + 1, x)]
            cl += [[-t, -c, a], [-t, -c, b], [-t, c, -a, -b], [t, c, -a], [t, c, -b], [t, -c, a, b]]
    for x in XS:
        cl.append([val[(1, x)] if F[x] else -val[(1, x)]])
    if top in ("OR", "ORpts"):
        cl.append([-typ[1]])
    with open(path, "w") as fp:
        fp.write("p cnf %d %d\n" % (nv[0], len(cl)))
        for c in cl:
            fp.write(" ".join(map(str, c)) + " 0\n")
    print("CNF %s<>%s depth %d%s: %d variables, %d clauses; trees: 2^%d gate types x 9^%d leaf choices"
          % (fn, gn, d, {None: "", "OR": " (top OR)", "ORpts": " (top OR; only the %d minimal ones and maximal zeros)" % len(XS)}[top], nv[0], len(cl), ninner, ninner + 1))
    return typ, sel


FIX = False


def cnf_card(fn, gn, d, K, path):
    """A complete tree G of depth d (top gate free) with G = 0 on every maximal zero of F
    and G = 1 on at least K of the minimal ones of F. Only points are constrained; every
    G <= F satisfies the first condition, as the maximal zeros are zeros of F."""
    F = compose(fn, gn)
    P1 = [x for x in range(512) if F[x] and all(not F[x & ~(1 << v)] for v in range(9) if (x >> v) & 1)]
    P0 = [x for x in range(512) if not F[x] and all(F[x | (1 << v)] for v in range(9) if not (x >> v) & 1)]
    XS = P1 + P0
    ninner = 2 ** d - 1
    nnodes = 2 ** (d + 1) - 1
    nv = [0]
    def new():
        nv[0] += 1
        return nv[0]
    typ = {v: new() for v in range(1, ninner + 1)}
    sel = {(l, j): new() for l in range(ninner + 1, nnodes + 1) for j in range(9)}
    val = {(v, x): new() for v in range(1, nnodes + 1) for x in XS}
    cl = []
    for l in range(ninner + 1, nnodes + 1):
        cl.append([sel[(l, j)] for j in range(9)])
        for j in range(9):
            for k in range(j + 1, 9):
                cl.append([-sel[(l, j)], -sel[(l, k)]])
        for x in XS:
            b = bits9(x)
            for j in range(9):
                cl.append([-sel[(l, j)], val[(l, x)] if b[j] else -val[(l, x)]])
            cl.append([-val[(l, x)]] + [sel[(l, j)] for j in range(9) if b[j]])
    for v in range(1, ninner + 1):
        t = typ[v]
        for x in XS:
            c, a, b = val[(v, x)], val[(2 * v, x)], val[(2 * v + 1, x)]
            cl += [[-t, -c, a], [-t, -c, b], [-t, c, -a, -b], [t, c, -a], [t, c, -b], [t, -c, a, b]]
    for x in P0:
        cl.append([-val[(1, x)]])
    if FIX:
        # symmetry breaking: if the permutations of the 9 variables that keep F act
        # transitively on P1, a G that accepts some minimal one can be renamed to accept P1[0]
        grp = []
        for pb in itertools.permutations(range(3)):
            for p0 in itertools.permutations(range(3)):
                for p1 in itertools.permutations(range(3)):
                    for p2 in itertools.permutations(range(3)):
                        pw = (p0, p1, p2)
                        grp.append([3 * pb[i] + pw[i][j] for i in range(3) for j in range(3)])
        def img(x, g):
            return sum(1 << g[v] for v in range(9) if (x >> v) & 1)
        keeps = all(F[img(x, g)] == F[x] for g in grp for x in range(512))
        orbit = {img(P1[0], g) for g in grp}
        print("  %d permutations of the variables; all keep F: %s; orbit of P1[0] = P1: %s" % (len(grp), keeps, orbit == set(P1)))
        if keeps and orbit == set(P1):
            cl.append([val[(1, P1[0])]])
        # symmetry breaking: swapping the two children of a gate keeps the function, so ask
        # that the vector of values of the left child on XS be >= that of the right child
        # in lexicographic order (e[i]: the two vectors agree on the first i points)
        for v in range(1, ninner + 1):
            a, b = 2 * v, 2 * v + 1
            e = [None] + [new() for _ in XS]
            for i, x in enumerate(XS):
                ai, bi = val[(a, x)], val[(b, x)]
                ei = [] if i == 0 else [-e[i]]
                cl.append(ei + [ai, -bi])
                if i + 1 < len(XS):
                    cl.append(ei + [-ai, -bi, e[i + 1]])
                    cl.append(ei + [ai, bi, e[i + 1]])
    # at most k = |P1| - K of the literals "x in P1 rejected" (Sinz sequential counter)
    lits = [-val[(1, x)] for x in P1]
    n, k = len(lits), len(P1) - K
    if k < 0:
        cl.append([])
    elif k == 0:
        cl += [[-l] for l in lits]
    else:
        s = {(i, j): new() for i in range(1, n) for j in range(1, k + 1)}
        cl.append([-lits[0], s[(1, 1)]])
        for j in range(2, k + 1):
            cl.append([-s[(1, j)]])
        for i in range(2, n):
            xi = lits[i - 1]
            cl.append([-xi, s[(i, 1)]])
            cl.append([-s[(i - 1, 1)], s[(i, 1)]])
            for j in range(2, k + 1):
                cl.append([-xi, -s[(i - 1, j - 1)], s[(i, j)]])
                cl.append([-s[(i - 1, j)], s[(i, j)]])
            cl.append([-xi, -s[(i - 1, k)]])
        cl.append([-lits[n - 1], -s[(n - 1, k)]])
    with open(path, "w") as fp:
        fp.write("p cnf %d %d\n" % (nv[0], len(cl)))
        for c in cl:
            fp.write(" ".join(map(str, c)) + " 0\n")
    print("CNF-card %s<>%s depth %d: G = 0 on %d maximal zeros, G = 1 on at least %d of %d minimal ones: %d variables, %d clauses; trees: 2^%d x 9^%d"
          % (fn, gn, d, len(P0), K, len(P1), nv[0], len(cl), ninner, ninner + 1))
    return typ, sel, val, P1, P0


def decode_card(fn, gn, d, K, modelpath):
    typ, sel, val, P1, P0 = cnf_card(fn, gn, d, K, "/dev/null")
    true = set()
    for line in open(modelpath):
        if line.startswith("v"):
            true |= {int(z) for z in line.split()[1:] if int(z) > 0}
    ninner = 2 ** d - 1
    def tree(v):
        if v > ninner:
            return ("v", [j for j in range(9) if sel[(v, j)] in true][0])
        return ("&" if typ[v] in true else "|", tree(2 * v), tree(2 * v + 1))
    t = tree(1)
    F = compose(fn, gn)
    below = all(ev(t, bits9(x)) <= F[x] for x in range(512))
    acc = sum(ev(t, bits9(x)) for x in P1)
    print("decoded G: depth %d; G <= F on all 512 inputs: %s; accepts %d of %d minimal ones" % (dep_of(t), below, acc, len(P1)))


def decode(fn, gn, d, modelpath):
    typ, sel = cnf(fn, gn, d, "/dev/null")
    true = set()
    for line in open(modelpath):
        if line.startswith("v"):
            true |= {int(z) for z in line.split()[1:] if int(z) > 0}
    ninner = 2 ** d - 1
    def tree(v):
        if v > ninner:
            js = [j for j in range(9) if sel[(v, j)] in true]
            return ("v", js[0])
        return ("&" if typ[v] in true else "|", tree(2 * v), tree(2 * v + 1))
    t = tree(1)
    F = compose(fn, gn)
    ok = all(ev(t, bits9(x)) == F[x] for x in range(512))
    print("decoded formula of depth %d, %d leaves, equals F on all 512 inputs: %s" % (dep_of(t), leaves(t), ok))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "cnf":
        fn, gn = sys.argv[2].split(",")
        cnf(fn, gn, int(sys.argv[3]), sys.argv[4], top=(sys.argv[5] if len(sys.argv) > 5 else None))
    elif len(sys.argv) > 1 and sys.argv[1] in ("card", "cardfix"):
        FIX = sys.argv[1] == "cardfix"
        fn, gn = sys.argv[2].split(",")
        cnf_card(fn, gn, int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif len(sys.argv) > 1 and sys.argv[1] == "decodecard":
        fn, gn = sys.argv[2].split(",")
        decode_card(fn, gn, int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif len(sys.argv) > 1 and sys.argv[1] == "decode":
        fn, gn = sys.argv[2].split(",")
        decode(fn, gn, int(sys.argv[3]), sys.argv[4])
    else:
        dm = part1()
        part2_3(dm)
