# T-02_feet_interpretation_check.py -- checks for notes/t/T-02-proposition-U.md (lemmas of Section 4).
# Standard library only. Run:  python3 -I checks/T-02_feet_interpretation_check.py
# Writes checks/T-02_feet_interpretation_check.log next to this file.
#
# What it does (statement numbers refer to the note):
#  C1  builds odd 3-uniform hypergraphs H (random, plus the Z_9 example of arXiv 2002.09451v1, Ex. 4.7) and the
#      2-multipede M(H) in standard form; checks every clause of Defs 4.1-4.3 of Gurevich-Shelah and oddness.
#  C2  evaluates the defining formulas of the interpretation I (dimension 3, parameter p) of Section 2
#      LITERALLY, by brute force over all 3-tuples of M (the existential "exists w E(y,w)" is evaluated
#      by a loop over the universe), and builds the system structures I_0(M) and I(M,p) for every foot p.
#  C3  L4.1-L4.3: the solutions of I_0(M) are exactly the orientations (all 2^n labellings enumerated);
#      there is exactly one, the standard one.
#  C4  L4.4: for every foot p, I(M,p) has at most one solution, and is solvable iff p = (s,0).
#  C5  L4.2 "iff": on random hypergraphs, odd and non-odd, I_0(M) has <= 1 solution iff H is odd.
#  C6  Section 7: arXiv 2002.09451v1, Def 4.8 / proof of Prop 4.10: M2 := M1 with the feet of g transposed
#      is isomorphic to M1 by the swap sigma, and the system A'x=b' built with f = id is solvable (x = e_g).
#  C7  Section 7: arXiv 2002.09451v8, proof of Prop 4.21: A_i = G(A_i'); under z = x+1 the solution set of
#      A_2 equals that of I(M,(s,0)) and A_1, I(M,(s,1)) are both unsolvable.
#  M   mutation: a wrong Occ formula (third slot of a slave tuple forgotten) must produce failures.
# Small cases cannot be meager enough to test Proposition U itself (note, statement 6.6).
import itertools, random, os

LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)

# ---------- linear algebra over F_2 ----------
def solve(rows, nvars):
    """rows: list of (mask, rhs). Returns (number_of_solutions as int, one solution mask or None)."""
    piv = {}
    for mask, rhs in rows:
        while mask:
            p = mask.bit_length() - 1
            if p in piv:
                m2, r2 = piv[p]; mask ^= m2; rhs ^= r2
            else:
                piv[p] = (mask, rhs); break
        else:
            if rhs: return 0, None
    x = 0
    for p in sorted(piv):
        mask, rhs = piv[p]
        val = rhs ^ (bin(mask & ~(1 << p) & x).count("1") & 1)
        if val: x |= 1 << p
    return 2 ** (nvars - len(piv)), x

def is_odd(n, edges):
    # odd iff incidence map F2^n -> F2^edges is injective iff rank n
    rows = []
    for j in range(n):
        m = 0
        for i, h in enumerate(edges):
            if j in h: m |= 1 << i
        rows.append((m, 0))
    # rank of the n column vectors
    piv = {}
    for mask, _ in rows:
        while mask:
            p = mask.bit_length() - 1
            if p in piv: mask ^= piv[p]
            else: piv[p] = mask; break
    return len(piv) == n

# ---------- multipede in standard form ----------
class Multipede:
    def __init__(self, n, edges, twist=None):
        # segments 0..n-1, foot (s,b) is element n+2s+b ; twist[h] in {0,1}: positive iff bits sum to twist
        self.n, self.edges = n, [tuple(sorted(h)) for h in edges]
        self.U = list(range(3 * n))
        self.E = {(n + 2 * s + b, s) for s in range(n) for b in (0, 1)}
        self.T = set()
        for i, h in enumerate(self.edges):
            for perm in itertools.permutations(h): self.T.add(perm)
            t = 0 if twist is None else twist[i]
            for bits in itertools.product((0, 1), repeat=3):
                if sum(bits) % 2 == t:
                    feet = tuple(n + 2 * s + b for s, b in zip(h, bits))
                    for perm in itertools.permutations(feet): self.T.add(perm)
    def foot(self, s, b): return self.n + 2 * s + b
    def seg(self, a): return (a - self.n) // 2

def check_multipede(M):
    n, U, E, T = M.n, M.U, M.E, M.T
    D = {a for a, _ in E}; R = {s for _, s in E}
    ok = D.isdisjoint(R) and D | R == set(U)
    ok &= all(sum(1 for (a2, _) in E if a2 == a) == 1 for a in D)
    ok &= all(sum(1 for (_, s2) in E if s2 == s) == 2 for s in R)
    S = {a: s for a, s in E}
    for t in T:
        ok &= len(set(t)) == 3
        ok &= all(x in R for x in t) or all(x in D for x in t)
        if all(x in D for x in t): ok &= tuple(S[x] for x in t) in T
    for h in M.edges:  # exactly four positive slaves, forming one class
        slaves = [fs for fs in itertools.product(*[[M.foot(s, 0), M.foot(s, 1)] for s in h])]
        pos = [fs for fs in slaves if fs in T]
        ok &= len(pos) == 4
        ok &= all(sum(1 for x, y in zip(p, q) if x != y) % 2 == 0 for p in pos for q in pos)
    return ok

# ---------- the interpretation of Section 2, evaluated literally ----------
def interpret(M, p=None, occ_mutant=False):
    U, E, T = M.U, M.E, M.T
    def Ft(y): return any((y, w) in E for w in U)          # exists w E(y,w)
    def Sg(y): return any((w, y) in E for w in U)          # exists w E(w,y)
    def dV(y): return y[0] == y[1] == y[2] and Ft(y[0])
    def dS(y): return y[0] == y[1] == y[2] and Sg(y[0])
    def dP(y): return y in T and Ft(y[0])
    def dX(y): return p is not None and y[0] == p and y[1] == p and (p, y[2]) in E
    dom = [y for y in itertools.product(U, repeat=3) if dV(y) or dS(y) or dP(y) or dX(y)]
    var = [y for y in dom if dV(y)]
    eqs = [y for y in dom if dS(y) or dP(y) or dX(y)]
    one = set(eqs)                                          # One := Eq
    def Occ(y, z):
        if not dV(y): return False
        if dS(z) and (y[0], z[0]) in E: return True
        if dP(z) and (y[0] == z[0] or y[0] == z[1] or (y[0] == z[2] and not occ_mutant)): return True
        if dX(z) and y[0] == z[0]: return True
        return False
    occ = {(y, z) for y in var for z in eqs if Occ(y, z)}
    return dom, var, eqs, occ, one

def solve_system(var, eqs, occ, one):
    idx = {y: i for i, y in enumerate(var)}
    rows = []
    for z in eqs:
        m = 0
        for y in var:
            if (y, z) in occ: m |= 1 << idx[y]
        rows.append((m, 1 if z in one else 0))
    cnt, sol = solve(rows, len(var))
    return cnt, sol, idx

def orientations(M):
    """all labellings l: feet -> {0,1}, different on the two feet of each segment, with a foot triple
    positive iff its labels sum to 0; returned as the set O = l^{-1}(0)."""
    res = []
    for choice in itertools.product((0, 1), repeat=M.n):   # choice[s] = bit of the foot labelled 0
        O = {M.foot(s, choice[s]) for s in range(M.n)}
        lab = lambda a: 0 if a in O else 1
        good = True
        for h in M.edges:
            for bits in itertools.product((0, 1), repeat=3):
                fs = tuple(M.foot(s, b) for s, b in zip(h, bits))
                if (fs in M.T) != (sum(lab(a) for a in fs) % 2 == 0): good = False
        if good: res.append(frozenset(O))
    return res

def random_hypergraph(n, m, rng):
    allt = list(itertools.combinations(range(n), 3))
    return rng.sample(allt, min(m, len(allt)))

def br_example():
    # Bodirsky-Pakusa-Rydval, arXiv 2002.09451v1, Example 4.7 (p. 30): segments Z_9, hyperedges the
    # sets {x, x+2, x+5} for x in Z_9; positive triples: bits sum to 0 (standard form).
    return 9, [tuple(sorted({x, (x + 2) % 9, (x + 5) % 9})) for x in range(9)]

def main():
    rng = random.Random(20261207)
    cases = [br_example()]
    while len(cases) < 40:
        n = rng.randint(4, 8); m = rng.randint(n, 2 * n)
        e = random_hypergraph(n, m, rng)
        if is_odd(n, e): cases.append((n, e))
    out("== C1-C4 on", len(cases), "odd hypergraphs (first: Z_9 example of arXiv 2002.09451v1, Ex. 4.7) ==")
    out("Z_9 example odd:", is_odd(*br_example()), "; segments per case:", sorted(set(n for n, _ in cases)))
    bad = {"C1": 0, "C2": 0, "C3": 0, "C4": 0}
    nfeet = 0
    for n, e in cases:
        M = Multipede(n, e)
        if not check_multipede(M): bad["C1"] += 1
        dom, var, eqs, occ, one = interpret(M)
        # C2: the variable tuples are exactly (a,a,a) for feet a; each equation is as intended
        if sorted(y[0] for y in var) != list(range(n, 3 * n)): bad["C2"] += 1
        cnt, sol, idx = solve_system(var, eqs, occ, one)
        Os = orientations(M)
        std = frozenset(M.foot(s, 0) for s in range(n))
        solset = None if sol is None else frozenset(y[0] for y in var if sol >> idx[y] & 1)
        if not (cnt == 1 and len(Os) == 1 and Os[0] == std and solset == std): bad["C3"] += 1
        for a in range(n, 3 * n):
            nfeet += 1
            dom, var, eqs, occ, one = interpret(M, p=a)
            cnt, sol, idx = solve_system(var, eqs, occ, one)
            want = (a - n) % 2 == 0          # a = (s,0)
            if cnt > 1 or (cnt == 1) != want: bad["C4"] += 1
    out("C1 multipede axioms (Defs 4.1-4.3) failures:", bad["C1"])
    out("C2 variable tuples = feet failures:", bad["C2"])
    out("C3 solutions of I_0(M) = orientations = {standard} failures:", bad["C3"])
    out("C4 self-reduction, feet tested:", nfeet, "failures:", bad["C4"])

    out("== C5: I_0(M) has at most one solution iff H odd (random, odd and non-odd) ==")
    agree = disagree = nodd = 0
    for _ in range(150):
        n = rng.randint(3, 8); m = rng.randint(1, 2 * n)
        e = random_hypergraph(n, m, rng)
        M = Multipede(n, e)
        dom, var, eqs, occ, one = interpret(M)
        cnt, sol, idx = solve_system(var, eqs, occ, one)
        o = is_odd(n, e); nodd += o
        if (cnt <= 1) == o: agree += 1
        else: disagree += 1
    out("C5 cases 150, odd among them", nodd, "agreements", agree, "failures", disagree)

    out("== C6: BPR v1 Def 4.8 / Prop 4.10 proof: transposition is an isomorphism, A'x=b' solvable ==")
    bad6 = 0
    for n, e in cases:
        M1 = Multipede(n, e)
        for g in range(n):
            # M2: positive triples of M1 through g are no longer positive; the other class is (Def 4.8 + 3-multipede axioms)
            tw = [1 if g in h else 0 for h in M1.edges]
            M2 = Multipede(n, e, twist=tw)
            # sigma swaps the two feet of g
            sig = {x: x for x in M1.U}; sig[M1.foot(g, 0)] = M1.foot(g, 1); sig[M1.foot(g, 1)] = M1.foot(g, 0)
            iso = {(sig[a], sig[b]) for a, b in M1.E} == M2.E and {tuple(sig[x] for x in t) for t in M1.T} == M2.T
            # b' with f = id: b'[i] = 0 iff id preserves positive triples at the i-th hyperedge
            rows = []
            for h in M1.edges:
                pres = all(((tuple(M1.foot(s, b) for s, b in zip(h, bits)) in M1.T) ==
                            (tuple(M1.foot(s, b) for s, b in zip(h, bits)) in M2.T))
                           for bits in itertools.product((0, 1), repeat=3))
                m = sum(1 << s for s in h)
                rows.append((m, 0 if pres else 1))
            cnt, sol = solve(rows, n)
            if not (iso and cnt == 1 and sol == 1 << g): bad6 += 1
    out("C6 (hypergraph, segment) pairs:", sum(n for n, _ in cases), "failures:", bad6)

    out("== C7: BR v8 proof of Prop 4.21: G(A_i') vs I(M,(s,0)), I(M,(s,1)) under z = x+1 ==")
    bad7 = 0
    for n, e in cases:
        M = Multipede(n, e)
        s0 = 0                                   # 'first segment'
        # A_1' : Hx = 0 plus x_{s0} = 1 ; A_2' : its homogeneous companion (x_{s0} = 0)
        for rhs_pin, which in ((1, "A1"), (0, "A2")):
            eqsA = [(h, 0) for h in M.edges] + [((s0,), rhs_pin)]
            # G(A): variables x_{t,a} (index 2t+a); for each equation and all a-vectors
            rows = []
            for vars_, b in eqsA:
                for avec in itertools.product((0, 1), repeat=len(vars_)):
                    m = 0
                    for t, a in zip(vars_, avec): m ^= 1 << (2 * t + a)
                    rows.append((m, (b + sum(avec)) % 2))
            # substitute x = z + 1: an equation with r variables, rhs c, becomes rhs c + r
            rowsz = [(m, (c + bin(m).count("1")) % 2) for m, c in rows]
            cntz, solz = solve(rowsz, 2 * n)
            p = M.foot(s0, 0) if which == "A2" else M.foot(s0, 1)
            dom, var, eqs, occ, one = interpret(M, p=p)
            cnt, sol, idx = solve_system(var, eqs, occ, one)
            if which == "A2":
                setz = frozenset(M.n + i for i in range(2 * n) if solz >> i & 1) if cntz == 1 else None
                seti = frozenset(y[0] for y in var if sol >> idx[y] & 1) if cnt == 1 else None
                if not (cntz == 1 and cnt == 1 and setz == seti): bad7 += 1
            else:
                if not (cntz == 0 and cnt == 0): bad7 += 1
    out("C7 cases:", len(cases), "failures:", bad7)

    out("== M: mutation of Occ (third slot of a slave tuple forgotten) ==")
    badm = 0
    for n, e in cases[:10]:
        M = Multipede(n, e)
        dom, var, eqs, occ, one = interpret(M, occ_mutant=True)
        cnt, sol, idx = solve_system(var, eqs, occ, one)
        std = frozenset(M.foot(s, 0) for s in range(n))
        solset = None if sol is None or cnt != 1 else frozenset(y[0] for y in var if sol >> idx[y] & 1)
        if not (cnt == 1 and solset == std): badm += 1
    out("M mutated runs: 10, runs where C3 fails (expected > 0):", badm)

    out("== Meagerness of the cases (Section 6.6) ==")
    def dense_free_upto(n, e, l):   # l-meager: no dense X with 1 <= |X| <= 2l
        for size in range(1, min(2 * l, n) + 1):
            for X in itertools.combinations(range(n), size):
                Xs = set(X); w = sum(1 for h in e if set(h) <= Xs)
                if size <= 2 * w: return False
        return True
    best = []
    for n, e in cases:
        l = 0
        while l + 1 <= n and dense_free_upto(n, e, l + 1): l += 1
        best.append(l)
    out("largest l with H l-meager, per case: max", max(best), "; counts", {v: best.count(v) for v in sorted(set(best))})
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "T-02_feet_interpretation_check.log"), "w") as f:
        f.write("\n".join(LOG) + "\n")

main()
