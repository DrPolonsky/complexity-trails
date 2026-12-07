# audit2_S-05_check.py -- second audit of S-05 (notes/s/S-05-name-parametric-terms.md).
# Independent of checks/S05_partial_injection_check.py and checks/audit_S-05_free_theorem_check.py:
# own value representation, own evaluator with the note's cost model and clock, own term generator.
# Standard library only. Deterministic (fixed seeds, no iteration over unordered sets where order matters).
# Run: python3 -I audit2_S-05_check.py > audit2_S-05_check.log
#
# Parts
#  A  Free theorem under (H) (note 3.3): [[t,p]]_B(f v) = f([[t,p]]_A v) for random terms with ALL term formers,
#     random partial injections f, clocks chosen at and next to the true cost; Lemma 2 cost equality;
#     consequence (b) no invented names.
#  B  Without (H): for each sort (number, boolean, unit, empty set, formal pair) a name equal to an object of
#     that sort changes the size under renaming, and t = x with a constant clock breaks the theorem, in both
#     directions (size grows, size shrinks).
#  C  Without (H), names = numbers, TYPED renaming: the unclocked theorem on random terms (values only), and the
#     clocked theorem on the same terms (failures expected).
#  D  Lemma 2' (note 3.2): arbitrary relations, unclocked, eq/card/case allowed at alpha-free types (this is what
#     the lemma states; the builder's check 7 omits them). Power check: eq/card/case at all types.
#  E  Note 3.1 item 3: every relation on |A|,|B| <= 3 that is not a partial injection relates two sets of names
#     of different sizes, hence breaks the clocked identity program.
#  F  E6 corollary (note 3.4): random terms of type Cnf -> Asg on x XOR y give only {}, {x,y} or bottom.
import itertools, random, sys

sys.setrecursionlimit(10000)
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s)

# ---------------- universe ----------------
# ('A',k) atom; ('N',k) number; ('B',b) boolean; ('U',) unit; ('P',v,w) formal pair; ('S',frozenset) set
def A_(k): return ('A', k)
def N_(k): return ('N', k)
TT, FF, UNIT = ('B', True), ('B', False), ('U',)
EMPTY = ('S', frozenset())
def S_(xs): return ('S', frozenset(xs))
def P_(v, w): return ('P', v, w)

def sub(v, acc=None):
    if acc is None: acc = set()
    if v in acc and v[0] != 'N': return acc
    k = v[0]
    if k == 'N':
        for i in range(v[1] + 1): acc.add(N_(i))
    elif k == 'P':
        acc.add(v); sub(v[1], acc); sub(v[2], acc)
    elif k == 'S':
        acc.add(v)
        for u in v[1]: sub(u, acc)
    else:
        acc.add(v)
    return acc
def size(v): return len(sub(v))

def names_H(v):
    """nm(v) under (H): atoms occurring hereditarily."""
    k = v[0]
    if k == 'A': return {v}
    if k == 'P': return names_H(v[1]) | names_H(v[2])
    if k == 'S':
        r = set()
        for u in v[1]: r |= names_H(u)
        return r
    return set()

def ren_H(v, f):
    """hat R of the note (untyped, needs (H)). None if undefined."""
    k = v[0]
    if k == 'A': return f.get(v)
    if k == 'P':
        a, b = ren_H(v[1], f), ren_H(v[2], f)
        return None if a is None or b is None else P_(a, b)
    if k == 'S':
        im = [ren_H(u, f) for u in v[1]]
        return None if any(i is None for i in im) else S_(im)
    return v

def ren_T(ty, v, f):
    """typed renaming R_tau (needs no (H))."""
    if ty == 'a': return f.get(v)
    if ty in ('b', 'n', 'u'): return v
    if ty[0] == 'x':
        a, b = ren_T(ty[1], v[1], f), ren_T(ty[2], v[2], f)
        return None if a is None or b is None else P_(a, b)
    im = [ren_T(ty[1], u, f) for u in v[1]]
    return None if any(i is None for i in im) else S_(im)

def names_T(ty, v):
    if ty == 'a': return {v}
    if ty in ('b', 'n', 'u'): return set()
    if ty[0] == 'x': return names_T(ty[1], v[1]) | names_T(ty[2], v[2])
    r = set()
    for u in v[1]: r |= names_T(ty[1], u)
    return r

def related(ty, v, w, R):
    """[[ty]]_R for an arbitrary relation R (a set of pairs)."""
    if ty == 'a': return (v, w) in R
    if ty in ('b', 'n', 'u'): return v == w
    if ty[0] == 'x': return related(ty[1], v[1], w[1], R) and related(ty[2], v[2], w[2], R)
    X, Y = v[1], w[1]
    return all(any(related(ty[1], x, y, R) for y in Y) for x in X) and \
           all(any(related(ty[1], x, y, R) for x in X) for y in Y)

# ---------------- evaluator with the note's cost model ----------------
class Over(Exception): pass       # cost exceeded the clock
class Div(Exception): pass        # round cap hit (stands for divergence; unclocked runs only)

def ev(t, env, budget, cap):
    """returns (value, cost); cost = 1 + sum of premise costs + |value| (note 2.3)."""
    k = t[0]
    def fin(v, c):
        c = c + 1 + size(v)
        if c > budget: raise Over()
        return v, c
    if k == 'var': return fin(env[t[1]], 0)
    if k == 'unit': return fin(UNIT, 0)
    if k == 'tt': return fin(TT, 0)
    if k == 'ff': return fin(FF, 0)
    if k == 'zero': return fin(N_(0), 0)
    if k == 'succ':
        v, c = ev(t[1], env, budget, cap); return fin(N_(v[1] + 1), c)
    if k == 'plus':
        v1, c1 = ev(t[1], env, budget, cap); v2, c2 = ev(t[2], env, budget - c1, cap)
        return fin(N_(v1[1] + v2[1]), c1 + c2)
    if k == 'le':
        v1, c1 = ev(t[1], env, budget, cap); v2, c2 = ev(t[2], env, budget - c1, cap)
        return fin(TT if v1[1] <= v2[1] else FF, c1 + c2)
    if k == 'if':
        b, c0 = ev(t[1], env, budget, cap)
        v, c1 = ev(t[2] if b == TT else t[3], env, budget - c0, cap)
        return fin(v, c0 + c1)
    if k == 'pair':
        v1, c1 = ev(t[1], env, budget, cap); v2, c2 = ev(t[2], env, budget - c1, cap)
        return fin(P_(v1, v2), c1 + c2)
    if k in ('p1', 'p2'):
        v, c = ev(t[1], env, budget, cap); return fin(v[1] if k == 'p1' else v[2], c)
    if k == 'empty': return fin(EMPTY, 0)
    if k == 'sng':
        v, c = ev(t[1], env, budget, cap); return fin(S_([v]), c)
    if k == 'union':
        v1, c1 = ev(t[1], env, budget, cap); v2, c2 = ev(t[2], env, budget - c1, cap)
        return fin(('S', v1[1] | v2[1]), c1 + c2)
    if k == 'bigu':
        _, x, s, body = t
        S, c = ev(s, env, budget, cap); acc = set()
        for u in sorted(S[1], key=repr):
            e = dict(env); e[x] = u
            W, cu = ev(body, e, budget - c, cap); c += cu; acc |= W[1]
        return fin(('S', frozenset(acc)), c)
    if k == 'case':
        _, s, x, t1, t2 = t
        S, c = ev(s, env, budget, cap)
        if len(S[1]) == 1:
            e = dict(env); e[x] = next(iter(S[1])); v, c1 = ev(t1, e, budget - c, cap)
        else:
            v, c1 = ev(t2, env, budget - c, cap)
        return fin(v, c + c1)
    if k == 'eq':
        v1, c1 = ev(t[1], env, budget, cap); v2, c2 = ev(t[2], env, budget - c1, cap)
        return fin(TT if v1 == v2 else FF, c1 + c2)
    if k == 'card':
        v, c = ev(t[1], env, budget, cap); return fin(N_(len(v[1])), c)
    if k == 'iter':
        _, x, t0, cond, body = t
        v, c = ev(t0, env, budget, cap)
        rounds = 0
        while True:
            e = dict(env); e[x] = v
            b, cb = ev(cond, e, budget - c, cap); c += cb
            if b != TT: break
            rounds += 1
            if rounds > cap: raise Div()
            v, cf = ev(body, e, budget - c, cap); c += cf
        return fin(v, c)
    raise ValueError(k)

INF = float('inf')
def clocked(t, x, v, p, extra=None):
    """[[t,p]](v) with environment x := v (and extra bindings); None for bottom."""
    env = {x: v}
    if extra: env.update(extra)
    try:
        return ev(t, env, p(size(v)), 10 ** 9)
    except Over:
        return None

# ---------------- types, values, terms ----------------
POOL = ['a', 'b', 'n', 'u', ('x', 'a', 'b'), ('x', 'a', 'n'), ('s', 'a'), ('s', 'n'), ('s', ('x', 'a', 'b')),
        ('s', ('s', 'a')), ('x', ('s', 'a'), 'n'), ('s', 'u')]
def has_alpha(ty):
    if ty == 'a': return True
    if ty in ('b', 'n', 'u'): return False
    return any(has_alpha(c) for c in ty[1:])

def rand_val(ty, names, rng, d=0):
    if ty == 'a': return rng.choice(names)
    if ty == 'b': return rng.choice([TT, FF])
    if ty == 'n': return N_(rng.randint(0, 3))
    if ty == 'u': return UNIT
    if ty[0] == 'x': return P_(rand_val(ty[1], names, rng, d + 1), rand_val(ty[2], names, rng, d + 1))
    return S_([rand_val(ty[1], names, rng, d + 1) for _ in range(rng.randint(0, 3 if d < 2 else 1))])

class Gen:
    def __init__(self, rng, mode):
        # mode 'all': every former at every type; 'frag': eq/card/case only at alpha-free types;
        self.rng, self.mode, self.cnt = rng, mode, 0
    def fresh(self):
        self.cnt += 1; return 'w%d' % self.cnt
    def fallback(self, ty, env):
        vs = sorted(x for x, tx in env.items() if tx == ty)
        if vs: return ('var', vs[0])
        if ty == 'a': return ('var', 'y')
        if ty == 'b': return ('tt',)
        if ty == 'n': return ('zero',)
        if ty == 'u': return ('unit',)
        if ty[0] == 'x': return ('pair', self.fallback(ty[1], env), self.fallback(ty[2], env))
        return ('empty',)
    def ok_type(self, ty):
        return self.mode == 'all' or not has_alpha(ty)
    def paths(self, env):
        """projection paths from the variables in scope, with their types (depth <= 3)."""
        res = []
        def go(term, ty, depth):
            res.append((term, ty))
            if depth < 3 and isinstance(ty, tuple) and ty[0] == 'x':
                go(('p1', term), ty[1], depth + 1); go(('p2', term), ty[2], depth + 1)
        for x in sorted(env): go(('var', x), env[x], 0)
        return res
    def pick_set_path(self, env):
        c = [(t, ty) for t, ty in self.paths(env) if isinstance(ty, tuple) and ty[0] == 's' and self.ok_type(ty[1])]
        return self.rng.choice(c) if c else None
    def gen(self, ty, env, d):
        r = self.rng
        same = [t for t, tt in self.paths(env) if tt == ty]
        if d <= 0 or r.random() < 0.15:
            if same and r.random() < 0.85: return r.choice(same)
            return self.fallback(ty, env)
        if same and r.random() < 0.3: return r.choice(same)
        if r.random() < 0.35:
            k = r.choice(['bigu', 'case', 'eq', 'card'] if True else [])
            if k == 'bigu' and isinstance(ty, tuple) and ty[0] == 's':
                sp = self.pick_set_path(env) if self.mode == 'all' else \
                    (lambda c: r.choice(c) if c else None)([(t, tt) for t, tt in self.paths(env)
                                                             if isinstance(tt, tuple) and tt[0] == 's'])
                if sp:
                    x = self.fresh(); e2 = dict(env); e2[x] = sp[1][1]
                    return ('bigu', x, sp[0], self.gen(ty, e2, d - 1))
            if k == 'case':
                sp = self.pick_set_path(env)
                if sp:
                    x = self.fresh(); e2 = dict(env); e2[x] = sp[1][1]
                    return ('case', sp[0], x, self.gen(ty, e2, d - 1), self.gen(ty, env, d - 1))
            if k == 'eq' and ty == 'b':
                c = sorted({tt for _, tt in self.paths(env) if self.ok_type(tt)}, key=repr)
                if c:
                    tt = r.choice(c); return ('eq', self.gen(tt, env, d - 1), self.gen(tt, env, d - 1))
            if k == 'card' and ty == 'n':
                sp = self.pick_set_path(env)
                if sp: return ('card', sp[0])
        opts = ['if', 'p1', 'p2', 'iter', 'case', 'var']
        if ty == 'b': opts += ['tt', 'ff', 'le', 'eq', 'eq', 'eq']
        if ty == 'n': opts += ['zero', 'succ', 'plus', 'card', 'card']
        if ty == 'u': opts += ['unit']
        if isinstance(ty, tuple) and ty[0] == 'x': opts += ['pair', 'pair']
        if isinstance(ty, tuple) and ty[0] == 's': opts += ['empty', 'sng', 'union', 'bigu', 'bigu', 'bigu']
        k = r.choice(opts)
        g = lambda tt: self.gen(tt, env, d - 1)
        if k == 'var': return self.gen(ty, env, 0)
        if k in ('tt', 'ff', 'zero', 'unit', 'empty'): return (k,)
        if k == 'succ': return ('succ', g('n'))
        if k in ('plus', 'le'): return (k, g('n'), g('n'))
        if k == 'if': return ('if', g('b'), g(ty), g(ty))
        if k == 'pair': return ('pair', g(ty[1]), g(ty[2]))
        if k in ('p1', 'p2'):
            o = r.choice(POOL); pt = ('x', ty, o) if k == 'p1' else ('x', o, ty)
            return (k, g(pt))
        if k == 'sng': return ('sng', g(ty[1]))
        if k == 'union': return ('union', g(ty), g(ty))
        if k == 'bigu':
            el = r.choice(POOL); x = self.fresh(); e2 = dict(env); e2[x] = el
            return ('bigu', x, g(('s', el)), self.gen(ty, e2, d - 1))
        if k == 'eq':
            tt = r.choice([q for q in POOL if self.ok_type(q)])
            return ('eq', g(tt), g(tt))
        if k == 'card':
            tt = r.choice([q for q in POOL if q[0] == 's' and self.ok_type(q[1])])
            return ('card', g(tt))
        if k == 'case':
            el = r.choice([q for q in POOL if self.ok_type(q)]); x = self.fresh(); e2 = dict(env); e2[x] = el
            return ('case', g(('s', el)), x, self.gen(ty, e2, d - 1), g(ty))
        if k == 'iter':
            x = self.fresh(); e2 = dict(env); e2[x] = ty
            return ('iter', x, g(ty), self.gen('b', e2, d - 1), self.gen(ty, e2, d - 1))
        raise ValueError(k)

IN_TY = ('x', ('s', ('x', 'a', 'b')), ('x', ('s', 'a'), 'n'))
OUT_TYS = ['a', 'b', 'n', ('s', 'a'), ('x', 'a', 'b'), ('s', ('x', 'a', 'b')), ('s', ('s', 'a')), ('s', 'n')]

def rand_pinj(dom_needed, A, B, rng):
    dom = sorted(set(dom_needed) | {a for a in A if rng.random() < 0.3}, key=repr)
    img = rng.sample(B, len(dom))
    return dict(zip(dom, img))

# ---------------- Part A ----------------
def partA(trials=6000, seed=20261207):
    rng = random.Random(seed)
    A = [A_(i) for i in range(4)]
    st = dict(terms=0, both_def=0, both_bot=0, mismatch=0, cost_mismatch=0, invented=0, boundary_hits=0,
              perm_cases=0)
    cov = {}
    for _ in range(trials):
        same = rng.random() < 0.3                 # f a permutation-like map into the same name set
        B = A if same else [A_(10 + j) for j in range(5)]
        out_ty = rng.choice(OUT_TYS)
        G = Gen(rng, 'all')
        t = G.gen(out_ty, {'x': IN_TY, 'y': 'a'}, 5)
        v = rand_val(IN_TY, A, rng); vy = rng.choice(A)
        f = rand_pinj(names_H(v) | {vy}, A, B, rng)
        if same: st['perm_cases'] += 1
        w, wy = ren_H(v, f), f[vy]
        # true cost, unclocked (cap rounds; skip terms that hit the cap)
        try: (o_true, c_true) = ev(t, {'x': v, 'y': vy}, INF, 25)
        except Div:
            o_true, c_true = None, None
        if c_true is None:
            # use a linear clock; divergence then means bottom on both sides
            a_, b_ = rng.randint(1, 4), rng.randint(0, 40)
            p = lambda n, a_=a_, b_=b_: a_ * n + b_
        else:
            k = rng.choice([c_true, c_true - 1, c_true + 1, c_true * 2])
            if k in (c_true, c_true - 1): st['boundary_hits'] += 1
            p = lambda n, k=k: k
        st['terms'] += 1
        rs = repr(t)
        for kk in ("'bigu'", "'case'", "'eq'", "'card'", "'iter'"):
            cov[kk.strip("'")] = cov.get(kk.strip("'"), 0) + (kk in rs)
        try: r1 = ev(t, {'x': v, 'y': vy}, p(size(v)), 10 ** 6)
        except Over: r1 = None
        try: r2 = ev(t, {'x': w, 'y': wy}, p(size(w)), 10 ** 6)
        except Over: r2 = None
        if r1 is None and r2 is None: st['both_bot'] += 1; continue
        if (r1 is None) != (r2 is None): st['mismatch'] += 1; continue
        st['both_def'] += 1
        if ren_H(r1[0], f) != r2[0]: st['mismatch'] += 1
        if r1[1] != r2[1]: st['cost_mismatch'] += 1
        if not names_H(r1[0]) <= (names_H(v) | {vy}): st['invented'] += 1
    say("A (free theorem under (H), all formers, clocks at/next to the true cost):", st)
    say("A terms containing each former:", cov)
    return st['mismatch'] == 0 and st['cost_mismatch'] == 0 and st['invented'] == 0 and st['both_def'] > 1000 \
        and st['both_bot'] > 100

# ---------------- Part B ----------------
def partB():
    ok = True
    b = A_(99)                                   # a genuine atom as the image
    cases = [  # (sort, the name, the type sigma, the value v of type sigma, typed: names in v)
        ('number', N_(0), ('x', 'a', 'n'), P_(N_(0), N_(0))),
        ('boolean', TT, ('x', 'a', 'b'), P_(TT, TT)),
        ('unit', UNIT, ('x', 'a', 'u'), P_(UNIT, UNIT)),
        ('empty set', EMPTY, ('x', 'a', ('s', 'n')), P_(EMPTY, EMPTY)),
        ('formal pair', P_(N_(0), N_(0)), ('x', 'a', ('x', 'n', 'n')), P_(P_(N_(0), N_(0)), P_(N_(0), N_(0)))),
    ]
    t = ('var', 'x')
    for sort, nm, ty, v in cases:
        f = {nm: b}
        w = ren_T(ty, v, f)
        sv, sw = size(v), size(w)
        k = 1 + sv                                # constant clock = cost of t = x on v
        r1 = clocked(t, 'x', v, lambda n: k); r2 = clocked(t, 'x', w, lambda n: k)
        broken = (r1 is not None) and (r2 is None)
        # reverse direction: the name is a genuine atom, renamed INTO the other sort (size shrinks)
        g = {b: nm}
        v2 = P_(b, v[2]); w2 = ren_T(ty, v2, g)
        k2 = 1 + size(w2)
        s1 = clocked(t, 'x', v2, lambda n: k2); s2 = clocked(t, 'x', w2, lambda n: k2)
        broken2 = (s1 is None) and (s2 is not None)
        say("B name is a %-11s: |v|=%d |f v|=%d clock %d: theorem broken=%s ; reverse |v|=%d |g v|=%d clock %d: broken=%s"
            % (sort, sv, sw, k, broken, size(v2), size(w2), k2, broken2))
        ok &= (sv != sw) and broken and broken2
    # with (H): the same shapes with a genuine atom never change size
    a = A_(1)
    for ty, v in [(('x', 'a', 'n'), P_(a, N_(0))), (('x', 'a', 'b'), P_(a, TT)), (('x', 'a', 'u'), P_(a, UNIT)),
                  (('x', 'a', ('s', 'n')), P_(a, EMPTY))]:
        ok &= size(v) == size(ren_H(v, {a: b}))
    say("B with (H) the same shapes keep their size:", ok)
    return ok

# ---------------- Part C ----------------
def partC(trials=4000, seed=7):
    rng = random.Random(seed)
    A = [N_(i) for i in range(3)]                 # names ARE numbers: (H) fails
    B = [N_(5 + j) for j in range(4)]
    st = dict(terms=0, unclocked_both=0, unclocked_mismatch=0, unclocked_div=0, clocked_fail=0)
    for _ in range(trials):
        out_ty = rng.choice(OUT_TYS)
        G = Gen(rng, 'all')
        t = G.gen(out_ty, {'x': IN_TY, 'y': 'a'}, 5)
        v = rand_val(IN_TY, A, rng); vy = rng.choice(A)
        f = rand_pinj(names_T(IN_TY, v) | {vy}, A, B, rng)
        w, wy = ren_T(IN_TY, v, f), f[vy]
        st['terms'] += 1
        try: r1 = ev(t, {'x': v, 'y': vy}, INF, 25)
        except Div: r1 = 'DIV'
        try: r2 = ev(t, {'x': w, 'y': wy}, INF, 25)
        except Div: r2 = 'DIV'
        if r1 == 'DIV' or r2 == 'DIV':
            if (r1 == 'DIV') != (r2 == 'DIV'): st['unclocked_mismatch'] += 1
            else: st['unclocked_div'] += 1
            continue
        st['unclocked_both'] += 1
        if ren_T(out_ty, r1[0], f) != r2[0]: st['unclocked_mismatch'] += 1
        # clocked at the left cost: the right side must be defined with the same value for the theorem
        k = r1[1]
        try: q2 = ev(t, {'x': w, 'y': wy}, k, 10 ** 6)
        except Over: q2 = None
        if q2 is None or r2[1] != r1[1]: st['clocked_fail'] += 1
    say("C names = numbers, typed renaming: unclocked values", st)
    return st['unclocked_mismatch'] == 0 and st['unclocked_both'] > 1000 and st['clocked_fail'] > 0

# ---------------- Part D ----------------
def sample_rel(ty, v, R, rng):
    if ty == 'a':
        c = sorted((b for (a, b) in R if a == v), key=repr)
        return rng.choice(c) if c else None
    if ty in ('b', 'n', 'u'): return v
    if ty[0] == 'x':
        a, b = sample_rel(ty[1], v[1], R, rng), sample_rel(ty[2], v[2], R, rng)
        return None if a is None or b is None else P_(a, b)
    res = []
    for x in sorted(v[1], key=repr):
        for _ in range(rng.choice([1, 1, 2, 3])):
            y = sample_rel(ty[1], x, R, rng)
            if y is None: return None
            res.append(y)
    return S_(res)

def is_pinj(R):
    return len({a for a, _ in R}) == len(R) == len({b for _, b in R})

def partD(trials=12000, seed=11, mode='frag'):
    rng = random.Random(seed)
    A = [A_(i) for i in range(3)]; B = [A_(10 + j) for j in range(3)]
    st = dict(trials=0, nonpinj=0, both=0, both_div=0, def_mismatch=0, unrelated=0, used_eq_card_case=0)
    for _ in range(trials):
        R = {(a, b) for a in A for b in B if rng.random() < 0.45}
        if not R: continue
        out_ty = rng.choice(OUT_TYS)
        G = Gen(rng, mode)
        t = G.gen(out_ty, {'x': IN_TY, 'y': 'a'}, 5)
        v = rand_val(IN_TY, A, rng); vy = rng.choice(A)
        w = sample_rel(IN_TY, v, R, rng); wy = sample_rel('a', vy, R, rng)
        if w is None or wy is None: continue
        assert related(IN_TY, v, w, R) and related('a', vy, wy, R)
        st['trials'] += 1
        st['nonpinj'] += (not is_pinj(R))
        s = repr(t); st['used_eq_card_case'] += any(k in s for k in ("'eq'", "'card'", "'case'"))
        try: o1 = ev(t, {'x': v, 'y': vy}, INF, 12)
        except Div: o1 = 'DIV'
        try: o2 = ev(t, {'x': w, 'y': wy}, INF, 12)
        except Div: o2 = 'DIV'
        if (o1 == 'DIV') != (o2 == 'DIV'): st['def_mismatch'] += 1
        elif o1 == 'DIV': st['both_div'] += 1
        else:
            st['both'] += 1
            if not related(out_ty, o1[0], o2[0], R): st['unrelated'] += 1
    say("D (Lemma 2', mode=%s):" % mode, st)
    if mode == 'frag':
        return st['def_mismatch'] == 0 and st['unrelated'] == 0 and st['used_eq_card_case'] > 1000
    return st['def_mismatch'] + st['unrelated'] > 0

# ---------------- Part E ----------------
def partE():
    total = nonpi = witnessed = 0
    for m in range(4):
        for n in range(4):
            A = [A_(i) for i in range(m)]; B = [A_(10 + j) for j in range(n)]
            pairs = [(a, b) for a in A for b in B]
            for r in range(len(pairs) + 1):
                for R in itertools.combinations(pairs, r):
                    total += 1
                    if is_pinj(R): continue
                    nonpi += 1
                    found = False
                    for X in itertools.chain.from_iterable(itertools.combinations(A, i) for i in range(1, m + 1)):
                        for Y in itertools.chain.from_iterable(itertools.combinations(B, j) for j in range(1, n + 1)):
                            vX, vY = S_(X), S_(Y)
                            if related(('s', 'a'), vX, vY, set(R)) and size(vX) != size(vY):
                                k = 1 + min(size(vX), size(vY))
                                r1 = clocked(('var', 'x'), 'x', vX, lambda q: k)
                                r2 = clocked(('var', 'x'), 'x', vY, lambda q: k)
                                if (r1 is None) != (r2 is None): found = True; break
                        if found: break
                    witnessed += found
    say("E relations:", total, "; not partial injections:", nonpi, "; with a clocked counterexample for t = x:", witnessed)
    return nonpi == witnessed and nonpi > 0

# ---------------- Part F ----------------
def partF(trials=4000, seed=3):
    rng = random.Random(seed)
    x, y, z = A_(0), A_(1), A_(2)
    lit = lambda a, s: P_(a, TT if s else FF)
    phi = S_([S_([lit(x, 1), lit(y, 1)]), S_([lit(x, 0), lit(y, 0)])])
    CNF = ('s', ('s', ('x', 'a', 'b'))); ASG = ('s', 'a')
    swap = {x: y, y: x, z: z}
    assert ren_H(phi, swap) == phi
    outs = {}; bad = 0; models = 0
    for _ in range(trials):
        G = Gen(rng, 'all')
        t = G.gen(ASG, {'x': CNF, 'y': 'a'}, 5)
        # y is bound to a name of the formula, as the theorem allows; to keep phi's symmetry the extra variable
        # must also be fixed by the swap, so use z (a name not in phi) -- then nm(input) includes z
        try: r = ev(t, {'x': phi, 'y': z}, INF, 25)
        except Div: r = None
        o = None if r is None else r[0]
        key = 'bottom' if o is None else str(sorted(i[1] for i in o[1]))
        outs[key] = outs.get(key, 0) + 1
        if o is not None:
            T = o[1]
            if ren_H(o, swap) != o: bad += 1
            sat = all(any(((l[1] in T) == (l[2] == TT)) for l in cl[1]) for cl in phi[1])
            models += sat
    say("F outputs of random Cnf->Asg terms on x XOR y (names 0=x, 1=y, 2=z bound to the extra variable):",
        dict(sorted(outs.items())), "; outputs not fixed by the swap:", bad, "; outputs that are models:", models)
    return bad == 0 and models == 0

if __name__ == '__main__':
    res = dict(A=partA(), B=partB(), C=partC(), D=partD(), Dpower=partD(trials=4000, seed=12, mode='all'),
               E=partE(), F=partF())
    say("results:", res)
    say("ALL AUDIT-2 CHECKS PASS" if all(res.values()) else "SOME AUDIT-2 CHECK FAILED")
