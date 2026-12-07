"""T-03 audit: independent recomputation for notes/t/T-02-proposition-U.md.

Written from the definitions of the note (Sections 1, 2, 3, 4) and of Gurevich and
Shelah (journal Defs 2.1.1, 2.3.1, 4.1-4.3), not from checks/T-02_*.py.
Plain Python, standard library only. Run: python3 -I checks/T-03_independent_check.py

Checks
 A  M(H) satisfies the clauses of a 2-multipede (Defs 4.1-4.3), from the definitions.
 B  The interpretation of note 2.2, evaluated as first-order formulas over {E,T}
    (with an explicit loop for the bound variable w), equals, as a set of tuples, the
    system built directly from M and the foot a (6 ordered copies per positive slave).
 C  Solutions of Sigma(M) are the orientations (note 1.6), for M(H) and for random
    non-standard 2-multipedes over the same H; at most one iff H odd (given one exists).
 D  For every foot a: I(M,a) has at most one solution, and is solvable iff a=(s,0)
    (standard form); for non-standard M: iff a lies in the orientation.
 E  Tuple counting (note 3.1): the formulas Cnt_m, built as finite formulas with the
    disjunction over Seq(m) truncated (justified in the comments), agree with counting.
 F  Composition (note 3.2-3.3): random sentences theta of C^{k0} over tau with k0<=2;
    I(M,a) |= theta iff M |= theta^I[a]; theta^I has at most 3k0+2 variable names.
 G  Meagerness of the test hypergraphs (largest l with H l-meager).
 M  Mutations that must make B and D fail.
"""
import itertools
import random

rng = random.Random(3032026)

# ----------------------------------------------------------------- hypergraphs

def rank_f2(rows, ncols):
    """rows: list of int bitmasks; returns rank over F2."""
    piv = {}
    r = 0
    for v in rows:
        x = v
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                r += 1
                break
    return r


def is_odd_bruteforce(n, edges):
    """Def 2.3.1 literally: every nonempty X has an edge meeting it oddly."""
    for mask in range(1, 1 << n):
        if not any(sum((mask >> v) & 1 for v in h) % 2 == 1 for h in edges):
            return False
    return True


def weight(X, edges):
    return sum(1 for h in edges if set(h) <= X)


def meager_level(n, edges, lmax=6):
    """Largest l<=lmax such that no nonempty X with |X|<=2l is dense (|X|<=2[X])."""
    best = 0
    for l in range(1, lmax + 1):
        ok = True
        for size in range(1, min(2 * l, n) + 1):
            for X in itertools.combinations(range(n), size):
                if size <= 2 * weight(set(X), edges):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            best = l
        else:
            break
    return best


def random_hypergraph(n, m):
    allt = list(itertools.combinations(range(n), 3))
    return sorted(rng.sample(allt, min(m, len(allt))))


def odd_hypergraphs():
    cases = []
    # Z_9 example {x, x+2, x+5} (v1 Ex. 4.7, as quoted in the note)
    z9 = sorted({tuple(sorted(((x) % 9, (x + 2) % 9, (x + 5) % 9))) for x in range(9)})
    cases.append((9, z9))
    while len(cases) < 30:
        n = rng.randint(4, 8)
        m = rng.randint(n, min(n + 4, n * (n - 1) * (n - 2) // 6))
        e = random_hypergraph(n, m)
        if is_odd_bruteforce(n, e):
            cases.append((n, e))
    return cases


def non_odd_hypergraphs(count):
    out = []
    while len(out) < count:
        n = rng.randint(4, 7)
        m = rng.randint(1, n + 2)
        e = random_hypergraph(n, m)
        if not is_odd_bruteforce(n, e):
            out.append((n, e))
    return out

# ----------------------------------------------------------------- multipedes

class Struct:
    """Universe 0..N-1; E set of pairs; T set of ordered triples (symmetric)."""
    def __init__(self, N, E, T):
        self.N, self.E, self.T = N, set(E), set(T)


def multipede(n, edges, positive_class=None):
    """Segments 0..n-1, foot (s,b) = n + 2s + b.  positive_class[h] in {0,1}: the
    positive slaves of h are those with bit sum == positive_class[h] mod 2.
    Standard form (note 1.7): all classes 0."""
    N = 3 * n
    foot = lambda s, b: n + 2 * s + b
    E = {(foot(s, b), s) for s in range(n) for b in (0, 1)}
    T = set()
    pos = {}
    for i, h in enumerate(edges):
        c = 0 if positive_class is None else positive_class[i]
        for perm in itertools.permutations(h):
            T.add(perm)
        P = []
        for bits in itertools.product((0, 1), repeat=3):
            if sum(bits) % 2 == c:
                sl = tuple(foot(h[j], bits[j]) for j in range(3))
                P.append(frozenset(sl))
                for perm in itertools.permutations(sl):
                    T.add(perm)
        pos[h] = P
    return Struct(N, E, T), foot, pos


def check_multipede_axioms(M):
    """Defs 4.1-4.3, literally, from the structure only."""
    U = range(M.N)
    D = {x for (x, y) in M.E}
    R = {y for (x, y) in M.E}
    if D & R or (D | R) != set(U):
        return "1-multipede: D,R"
    for x in D:
        if sum(1 for (a, b) in M.E if a == x) != 1:
            return "foot out-degree"
    for y in R:
        if sum(1 for (a, b) in M.E if b == y) != 2:
            return "segment in-degree"
    S = {x: y for (x, y) in M.E}
    for y in R:
        S[y] = y
    hyper = {frozenset(t) for t in M.T}
    for t in M.T:
        if len(set(t)) != 3:
            return "T not on distinct triples"
        for perm in itertools.permutations(t):
            if perm not in M.T:
                return "T not symmetric"
    for h in hyper:
        if not (h <= D or h <= R):
            return "mixed hyperedge"
        if h <= D:
            Sh = frozenset(S[x] for x in h)
            if Sh not in hyper:
                return "S(h) not a hyperedge"
    feet_of = {y: sorted(x for x in D if S[x] == y) for y in R}
    for X in hyper:
        if not X <= R:
            continue
        Xl = sorted(X)
        slaves = [frozenset(c) for c in itertools.product(*[feet_of[y] for y in Xl])]
        positive = [A for A in slaves if A in hyper]
        if len(positive) != 4:
            return "not four positive slaves"
        # equivalence: generated by swapping the feet of two segments of X
        def swap2(A, y1, y2):
            B = set(A)
            for y in (y1, y2):
                f = [x for x in A if S[x] == y][0]
                g = [x for x in feet_of[y] if x != f][0]
                B.remove(f)
                B.add(g)
            return frozenset(B)
        cls = {positive[0]}
        frontier = [positive[0]]
        while frontier:
            A = frontier.pop()
            for y1, y2 in itertools.combinations(Xl, 2):
                B = swap2(A, y1, y2)
                if B not in cls:
                    cls.add(B)
                    frontier.append(B)
        if cls != set(positive):
            return "positive slaves not one class"
    return None

# ----------------------------------------------------------------- formulas
# AST: ('eq',u,v) ('E',u,v) ('T',u,v,w) ('not',f) ('and',[..]) ('or',[..])
#      ('exists_ge',m,var,f)  ('cnt',m,(vars),f)  [semantic tuple count, used in F]

def ev(M, f, asg):
    op = f[0]
    if op == 'eq':
        return asg[f[1]] == asg[f[2]]
    if op == 'E':
        return (asg[f[1]], asg[f[2]]) in M.E
    if op == 'T':
        return (asg[f[1]], asg[f[2]], asg[f[3]]) in M.T
    if op == 'not':
        return not ev(M, f[1], asg)
    if op == 'and':
        return all(ev(M, g, asg) for g in f[1])
    if op == 'or':
        return any(ev(M, g, asg) for g in f[1])
    if op == 'exists_ge':
        m, x, g = f[1], f[2], f[3]
        if m <= 0:
            return True
        c = 0
        old = asg.get(x, None)
        for a in range(M.N):
            asg[x] = a
            if ev(M, g, asg):
                c += 1
                if c >= m:
                    break
        if old is None:
            del asg[x]
        else:
            asg[x] = old
        return c >= m
    if op == 'delta_memo':
        # the formula delta(tri, p) of note 2.2, evaluated literally once per
        # (triple, parameter) and then memoised; this changes no truth value
        key = (id(M), tuple(asg[v] for v in f[1]), asg[f[2]])
        if key not in DELTA_CACHE:
            DELTA_CACHE[key] = ev(M, delta(f[1], f[2]), asg)
        return DELTA_CACHE[key]
    if op == 'cnt':
        m, xs, g = f[1], f[2], f[3]
        if m <= 0:
            return True
        olds = [asg.get(x, None) for x in xs]
        c = 0
        for t in itertools.product(range(M.N), repeat=len(xs)):
            for x, a in zip(xs, t):
                asg[x] = a
            if ev(M, g, asg):
                c += 1
                if c >= m:
                    break
        for x, o in zip(xs, olds):
            if o is None:
                del asg[x]
            else:
                asg[x] = o
        return c >= m
    raise ValueError(op)


DELTA_CACHE = {}


def variables(f):
    op = f[0]
    if op == 'delta_memo':
        return variables(delta(f[1], f[2]))
    if op in ('eq', 'E', 'T'):
        return set(f[1:])
    if op == 'not':
        return variables(f[1])
    if op in ('and', 'or'):
        s = set()
        for g in f[1]:
            s |= variables(g)
        return s
    if op == 'exists_ge':
        return {f[2]} | variables(f[3])
    if op == 'cnt':
        return set(f[2]) | variables(f[3])
    raise ValueError(op)

# The formulas of note 2.2, transcribed literally.  w is the bound variable.

def Ft(y):
    return ('exists_ge', 1, 'w', ('E', y, 'w'))


def Sg(y):
    return ('exists_ge', 1, 'w', ('E', 'w', y))


def dV(y):
    return ('and', [('eq', y[0], y[1]), ('eq', y[1], y[2]), Ft(y[0])])


def dS(y):
    return ('and', [('eq', y[0], y[1]), ('eq', y[1], y[2]), Sg(y[0])])


def dP(y):
    return ('and', [('T', y[0], y[1], y[2]), Ft(y[0])])


def dX(y, p):
    return ('and', [('eq', y[0], p), ('eq', y[1], p), ('E', p, y[2])])


def delta(y, p, with_pin=True):
    parts = [dV(y), dS(y), dP(y)] + ([dX(y, p)] if with_pin else [])
    return ('or', parts)


def phi_Var(y, p, with_pin=True):
    return dV(y)


def phi_Eq(y, p, with_pin=True):
    return ('or', [dS(y), dP(y)] + ([dX(y, p)] if with_pin else []))


phi_One = phi_Eq


def phi_Occ(y, yp, p, with_pin=True, mutate=False):
    slave_slots = [('eq', y[0], yp[0]), ('eq', y[0], yp[1])]
    if not mutate:
        slave_slots.append(('eq', y[0], yp[2]))
    alts = [('and', [dS(yp), ('E', y[0], yp[0])]),
            ('and', [dP(yp), ('or', slave_slots)])]
    if with_pin:
        alts.append(('and', [dX(yp, p), ('eq', y[0], yp[0])]))
    return ('and', [dV(y), ('or', alts)])

# ----------------------------------------------------------------- interpretation

def interpret(M, a, with_pin=True, mutate=False):
    """I(M,a) by evaluating the formulas on all triples.  Returns a tau-structure as a
    dict of sets of tuples of triples."""
    Y = ('y1', 'y2', 'y3')
    Yp = ("y1'", "y2'", "y3'")
    dom = []
    for t in itertools.product(range(M.N), repeat=3):
        asg = dict(zip(Y, t))
        asg['p'] = a
        if ev(M, delta(Y, 'p', with_pin), asg):
            dom.append(t)
    Var, Eq, One, Occ = set(), set(), set(), set()
    for t in dom:
        asg = dict(zip(Y, t))
        asg['p'] = a
        if ev(M, phi_Var(Y, 'p', with_pin), asg):
            Var.add(t)
        if ev(M, phi_Eq(Y, 'p', with_pin), asg):
            Eq.add(t)
        if ev(M, phi_One(Y, 'p', with_pin), asg):
            One.add(t)
    for t in dom:
        for u in dom:
            asg = dict(zip(Y, t))
            asg.update(zip(Yp, u))
            asg['p'] = a
            if ev(M, phi_Occ(Y, Yp, 'p', with_pin, mutate), asg):
                Occ.add((t, u))
    return {'dom': set(dom), 'Var': Var, 'Eq': Eq, 'One': One, 'Occ': Occ}


def direct_system(M, n, foot, pos, a, with_pin=True):
    """The intended system, built from the data of M without formulas."""
    feet = [foot(s, b) for s in range(n) for b in (0, 1)]
    Var = {(f, f, f) for f in feet}
    Eq = {(s, s, s) for s in range(n)}
    Occ = set()
    for s in range(n):
        for b in (0, 1):
            f = foot(s, b)
            Occ.add(((f, f, f), (s, s, s)))
    for h, P in pos.items():
        for sl in P:
            for perm in itertools.permutations(sorted(sl)):
                Eq.add(perm)
                for f in perm:
                    Occ.add(((f, f, f), perm))
    if with_pin and a >= n:
        segment_of_a = (a - n) // 2
        pin = (a, a, segment_of_a)
        Eq.add(pin)
        Occ.add(((a, a, a), pin))
    One = set(Eq)
    return {'dom': Var | Eq, 'Var': Var, 'Eq': Eq, 'One': One, 'Occ': Occ}


def is_system(S):
    return (S['Var'] | S['Eq'] == S['dom'] and not (S['Var'] & S['Eq'])
            and all(x in S['Var'] and e in S['Eq'] for (x, e) in S['Occ'])
            and S['One'] <= S['Eq'])


def solutions(S):
    """All solutions, by Gaussian elimination over F2 (independent of brute force)."""
    vs = sorted(S['Var'])
    idx = {v: i for i, v in enumerate(vs)}
    nv = len(vs)
    rows = []
    for e in S['Eq']:
        mask = 0
        for (x, ee) in S['Occ']:
            if ee == e:
                mask |= 1 << idx[x]
        rhs = 1 if e in S['One'] else 0
        rows.append(mask | (rhs << nv))
    # eliminate
    piv = []
    rows = list(rows)
    r = 0
    pivcols = []
    for c in range(nv):
        sel = None
        for i in range(r, len(rows)):
            if (rows[i] >> c) & 1:
                sel = i
                break
        if sel is None:
            continue
        rows[r], rows[sel] = rows[sel], rows[r]
        for i in range(len(rows)):
            if i != r and (rows[i] >> c) & 1:
                rows[i] ^= rows[r]
        pivcols.append(c)
        r += 1
    for i in range(r, len(rows)):
        if rows[i] & ((1 << nv) - 1) == 0 and (rows[i] >> nv) & 1:
            return [], vs
    free = [c for c in range(nv) if c not in pivcols]
    sols = []
    for bits in itertools.product((0, 1), repeat=len(free)):
        z = [0] * nv
        for c, b in zip(free, bits):
            z[c] = b
        for i, c in enumerate(pivcols):
            val = (rows[i] >> nv) & 1
            for c2 in free:
                if (rows[i] >> c2) & 1:
                    val ^= z[c2]
            z[c] = val
        sols.append(tuple(z))
        if len(sols) > 4:
            break
    return sols, vs


def brute_solutions(S):
    vs = sorted(S['Var'])
    eqs = []
    for e in S['Eq']:
        occ = [x for (x, ee) in S['Occ'] if ee == e]
        eqs.append((occ, 1 if e in S['One'] else 0))
    out = []
    for bits in itertools.product((0, 1), repeat=len(vs)):
        z = dict(zip(vs, bits))
        if all(sum(z[x] for x in occ) % 2 == r for occ, r in eqs):
            out.append(bits)
    return out, vs


def orientations(n, foot, pos):
    """Note 1.6, by enumeration of one foot per segment."""
    out = []
    for choice in itertools.product((0, 1), repeat=n):
        O = {foot(s, choice[s]) for s in range(n)}
        if all(len(sl & O) % 2 == 1 for P in pos.values() for sl in P):
            out.append(frozenset(O))
    return out

# ----------------------------------------------------------------- C^k sentences

def rand_formula(k0, depth, bound):
    """Random formula over tau in variables x0..x{k0-1}; atoms use bound vars only."""
    xs = ['x%d' % i for i in range(k0)]
    if depth == 0 or (bound and rng.random() < 0.3):
        if not bound:
            return ('true',)
        kind = rng.choice(['Var', 'Eq', 'One', 'Occ', 'eq'])
        if kind in ('Var', 'Eq', 'One'):
            return (kind, rng.choice(bound))
        return (kind, rng.choice(bound), rng.choice(bound))
    r = rng.random()
    if r < 0.15:
        return ('not', rand_formula(k0, depth - 1, bound))
    if r < 0.35:
        return (rng.choice(['and', 'or']), [rand_formula(k0, depth - 1, bound),
                                            rand_formula(k0, depth - 1, bound)])
    x = rng.choice(xs)
    m = rng.choice([1, 1, 2, 3, 6, 7, 13])
    return ('cq', m, x, rand_formula(k0, depth - 1, sorted(set(bound) | {x})))


def quant_depth(f):
    op = f[0]
    if op == 'cq':
        return 1 + quant_depth(f[3])
    if op == 'not':
        return quant_depth(f[1])
    if op in ('and', 'or'):
        return max([quant_depth(g) for g in f[1]] + [0])
    return 0


def ev_tau(S, f, asg):
    op = f[0]
    if op == 'true':
        return True
    if op in ('Var', 'Eq', 'One'):
        return asg[f[1]] in S[op]
    if op == 'Occ':
        return (asg[f[1]], asg[f[2]]) in S['Occ']
    if op == 'eq':
        return asg[f[1]] == asg[f[2]]
    if op == 'not':
        return not ev_tau(S, f[1], asg)
    if op == 'and':
        return all(ev_tau(S, g, asg) for g in f[1])
    if op == 'or':
        return any(ev_tau(S, g, asg) for g in f[1])
    if op == 'cq':
        m, x, g = f[1], f[2], f[3]
        old = asg.get(x)
        c = 0
        for t in S['dom']:
            asg[x] = t
            if ev_tau(S, g, asg):
                c += 1
                if c >= m:
                    break
        if old is None:
            asg.pop(x, None)
        else:
            asg[x] = old
        return c >= m
    raise ValueError(op)


def translate(f):
    """Note 3.2: x_i -> (x_i_1, x_i_2, x_i_3); counting quantifier -> Cnt over the
    triple (evaluated as a tuple count; note 3.1 is checked separately in E)."""
    op = f[0]
    tri = lambda x: (x + '_1', x + '_2', x + '_3')
    if op == 'true':
        return ('and', [])
    if op == 'Var':
        return phi_Var(tri(f[1]), 'p')
    if op in ('Eq', 'One'):
        return phi_Eq(tri(f[1]), 'p')
    if op == 'Occ':
        return phi_Occ(tri(f[1]), tri(f[2]), 'p')
    if op == 'eq':
        a, b = tri(f[1]), tri(f[2])
        return ('and', [('eq', a[r], b[r]) for r in range(3)])
    if op == 'not':
        return ('not', translate(f[1]))
    if op in ('and', 'or'):
        return (op, [translate(g) for g in f[1]])
    if op == 'cq':
        m, x, g = f[1], f[2], f[3]
        return ('cnt', m, tri(x), ('and', [('delta_memo', tri(x), 'p'), translate(g)]))
    raise ValueError(op)


def cnt_formula(m, us, chi, N):
    """Note 3.1 built as a finite formula.  Truncation: on a universe of size N a
    conjunct exists^{>=c_j} u Cnt_j[...] with c_j > N is false; Cnt_j for
    j > N^{len(rest)} is false at every element, so a sequence with a nonzero entry
    beyond that length fails; zero entries are true and can be dropped.  So Seq(m) may
    be restricted to entries in 1..N and length <= N^{len(rest)} without changing the
    truth value on structures of size N."""
    if len(us) == 1:
        return ('exists_ge', m, us[0], chi)
    u, rest = us[0], us[1:]
    L = N ** len(rest)
    disj = []
    if m <= 0:
        disj.append(('and', []))

    def seqs(prefix, total):
        if total >= m and prefix:
            yield tuple(prefix)
        if len(prefix) == L:
            return
        for c in range(1, N + 1):
            yield from seqs(prefix + [c], total + c)
    seen = set()
    for c in seqs([], 0):
        if sum(c) < m or c in seen:
            continue
        seen.add(c)
        disj.append(('and', [('exists_ge', c[j], u, cnt_formula(j + 1, rest, chi, N))
                             for j in range(len(c))]))
    return ('or', disj)

# ----------------------------------------------------------------- run

def main():
    cases = odd_hypergraphs()
    print("cases: %d odd hypergraphs, segments %s" % (len(cases), sorted({n for n, _ in cases})))
    fails = {k: 0 for k in 'ABCDEFG'}

    # A
    for n, e in cases:
        M, foot, pos = multipede(n, e)
        if check_multipede_axioms(M):
            fails['A'] += 1
        pc = [rng.randint(0, 1) for _ in e]
        M2, _, _ = multipede(n, e, pc)
        if check_multipede_axioms(M2):
            fails['A'] += 1
    print("A  multipede axioms (standard and random non-standard): failures", fails['A'])

    # B, D on standard form; C, D on non-standard
    feet_tested = 0
    Bcount = [0, 0]
    for idx_case, (n, e) in enumerate(cases):
        if n > 6:
            continue  # the literal triple-evaluation is slow; larger cases are done in C, D
        M, foot, pos = multipede(n, e)
        alist = range(M.N) if n <= 5 else [0, n, n + 1, M.N - 1]
        Bcount[0] += 1
        Bcount[1] += len(alist)
        for a in alist:
            I = interpret(M, a)
            Dsys = direct_system(M, n, foot, pos, a)
            if I != Dsys or not is_system(I):
                fails['B'] += 1
        I0 = interpret(M, 0, with_pin=False)
        if I0 != direct_system(M, n, foot, pos, None, with_pin=False):
            fails['B'] += 1
    print("B  interpreted structure == direct system: %d cases (n<=6), %d parameters (all elements for n<=5), failures %d"
          % (Bcount[0], Bcount[1], fails['B']))

    nonstd = 0
    no_orient = [0]
    for n, e in cases:
        for variant in range(3):
            pc = None if variant == 0 else [rng.randint(0, 1) for _ in e]
            M, foot, pos = multipede(n, e, pc)
            S0 = direct_system(M, n, foot, pos, None, with_pin=False)
            sols, vs = solutions(S0)
            ors = orientations(n, foot, pos)
            solsets = {frozenset(v[0] for v, b in zip(vs, z) if b == 1) for z in sols}
            # note 4.1/4.2: solutions = orientations, at most one (odd H); note 4.3:
            # exactly one in standard form.  A non-standard multipede over an odd H
            # may have none (the positive classes need not lie in the image of A_H).
            if solsets != set(ors) or len(ors) > 1 or (variant == 0 and len(ors) != 1):
                fails['C'] += 1
            if variant > 0 and not ors:
                no_orient[0] += 1
            if n <= 6:
                bs, _ = brute_solutions(S0)
                if sorted(bs) != sorted(sols):
                    fails['C'] += 1
            O = ors[0] if ors else frozenset()
            if variant == 0 and O != frozenset(foot(s, 0) for s in range(n)):
                fails['C'] += 1
            nonstd += (variant > 0)
            for a in range(n, M.N):
                Sa = direct_system(M, n, foot, pos, a)
                sa, _ = solutions(Sa)
                feet_tested += 1
                if len(sa) > 1 or (len(sa) == 1) != (a in O):
                    fails['D'] += 1
    # converse of note 4.2 on non-odd hypergraphs with an orientation
    conv = 0
    for n, e in non_odd_hypergraphs(60):
        M, foot, pos = multipede(n, e)
        ors = orientations(n, foot, pos)
        sols, vs = solutions(direct_system(M, n, foot, pos, None, with_pin=False))
        if len(ors) >= 1:
            conv += 1
            if len(ors) < 2 or len(sols) < 2:
                fails['C'] += 1
    print("C  solutions of Sigma(M) = orientations, exactly one when odd; converse on %d non-odd: failures %d"
          % (conv, fails['C']))
    print("D  every foot (standard + %d non-standard multipedes, %d of them without orientation): feet %d, failures %d"
          % (nonstd, no_orient[0], feet_tested, fails['D']))

    # E  tuple counting, 2 and 3 levels, on tiny random relations
    class Tiny:
        pass
    trials = 0
    for trial in range(60):
        N = rng.choice([2, 3]) if trial % 2 else 2
        nv = 2 if trial % 2 else 3
        if nv == 3:
            N = 2
        R = {t for t in itertools.product(range(N), repeat=nv) if rng.random() < 0.5}
        S = Struct(N, set(), set())
        # encode chi as membership in R through a tiny relation: use T or E
        if nv == 2:
            S.E = R
            chi = ('E', 'u1', 'u2')
            us = ('u1', 'u2')
        else:
            S.T = R
            chi = ('T', 'u1', 'u2', 'u3')
            us = ('u1', 'u2', 'u3')
        for m in range(0, N ** nv + 2):
            f = cnt_formula(m, us, chi, N)
            if ev(S, f, {}) != (len(R) >= m):
                fails['E'] += 1
            if variables(f) - set(us):
                fails['E'] += 1
            trials += 1
    print("E  tuple counting Cnt_m vs count: %d trials, failures %d" % (trials, fails['E']))

    # F  composition on random sentences
    small = [(n, e) for n, e in cases if n <= 5][:2]
    nform = 0
    maxvars = {}
    for n, e in small:
        M, foot, pos = multipede(n, e)
        params = [foot(0, 0), foot(0, 1), foot(n - 1, 1)]
        Is = {a: interpret(M, a) for a in params}
        for k0 in (1, 2):
            for _ in range(16):
                th = rand_formula(k0, 3, [])
                if quant_depth(th) > 2:
                    continue
                thI = translate(th)
                vs = variables(thI)
                maxvars[k0] = max(maxvars.get(k0, 0), len(vs))
                if len(vs) > 3 * k0 + 2:
                    fails['F'] += 1
                for a in params:
                    lhs = ev_tau(Is[a], th, {})
                    rhs = ev(M, thI, {'p': a})
                    nform += 1
                    if lhs != rhs:
                        fails['F'] += 1
    print("F  composition: %d (sentence, parameter) pairs, max variable names %s (bound 3k0+2), failures %d"
          % (nform, maxvars, fails['F']))

    # G meagerness
    lv = [meager_level(n, e) for n, e in cases]
    print("G  largest l with H l-meager over the cases: max %d, distribution %s"
          % (max(lv), {l: lv.count(l) for l in sorted(set(lv))}))

    # M mutations
    n, e = [c for c in cases if c[0] <= 6][0]
    M, foot, pos = multipede(n, e)
    mutB = sum(1 for a in range(M.N)
               if interpret(M, a, mutate=True) != direct_system(M, n, foot, pos, a))
    # mutated D: claim solvable iff a=(s,1)
    O = orientations(n, foot, pos)[0]
    mutD = sum(1 for a in range(n, M.N)
               if (len(solutions(direct_system(M, n, foot, pos, a))[0]) == 1) != (a not in O))
    print("M  mutation (third slave slot dropped in Occ): B mismatches %d of %d (expect > 0)"
          % (mutB, M.N))
    print("M  mutation (claim solvable iff foot NOT in orientation): D mismatches %d of %d (expect > 0)"
          % (mutD, 2 * n))
    # mutation of F: drop the relativisation to the domain formula delta in the
    # translation of counting quantifiers; the composition must then fail somewhere
    def translate_unrel(f):
        if f[0] == 'cq':
            tri = lambda x: (x + '_1', x + '_2', x + '_3')
            return ('cnt', f[1], tri(f[2]), translate_unrel(f[3]))
        if f[0] in ('not',):
            return ('not', translate_unrel(f[1]))
        if f[0] in ('and', 'or'):
            return (f[0], [translate_unrel(g) for g in f[1]])
        return translate(f)
    n, e = small[0]
    M, foot, pos = multipede(n, e)
    a = foot(0, 0)
    Ia = interpret(M, a)
    probes = [('cq', 1, 'x0', ('not', ('Var', 'x0'))),
              ('cq', 200, 'x0', ('true',)),
              ('cq', 1, 'x0', ('not', ('or', [('Var', 'x0'), ('Eq', 'x0')])))]
    mutF = sum(1 for th in probes if ev_tau(Ia, th, {}) != ev(M, translate_unrel(th), {'p': a}))
    print("M  mutation (no relativisation to delta in the translation): F mismatches %d of %d probes (expect > 0)"
          % (mutF, len(probes)))
    # mutation of E: build Cnt with the wrong threshold m+1
    S = Struct(2, {(0, 0), (1, 1), (0, 1)}, set())
    mutE = sum(1 for m in range(0, 5)
               if ev(S, cnt_formula(m + 1, ('u1', 'u2'), ('E', 'u1', 'u2'), 2), {}) != (3 >= m))
    print("M  mutation (Cnt built with threshold m+1): E mismatches %d of 5 (expect > 0)" % mutE)
    print("TOTAL failures:", sum(fails.values()))


if __name__ == '__main__':
    main()
