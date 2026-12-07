# S05_partial_injection_check.py -- finite checks for the free theorem of notes/s/S-05-name-parametric-terms.md
# Standard library only. Run:  python3 S05_partial_injection_check.py   (writes S05_partial_injection_check.log)
#
# Checks, over name sets A, B of size at most 3 (relations R subset of A x B, all of them):
# 1. The equality test on names preserves R  iff  R is the graph of a partial injection (Lemma 1 of the note).
# 2. For every R: the Egli-Milner lifting to finite sets of names preserves emptiness.
#    Cardinality is preserved by the lifting iff R is a partial injection (Lemma 1, card case).
# 3. For partial injections R: the lifting of R to the types {a}, a x bool, {a x bool} and {{a x bool}}
#    is the graph of a partial injection, and equals the graph of the induced map on values (Lemma 1).
# 4. The no-selector example: for phi = x XOR y, as a CNF {{(x,1),(y,1)},{(x,0),(y,0)}}, over the names {x,y}
#    and {x,y,z}: no model is fixed by the swap (x y), which is an automorphism of phi (Corollary of the note).
# Added after the first audit (second run):
# 5. Hypothesis (H) of the note, section 2.3. With names as tagged atoms, the size |v| = |sub(v)| is preserved by
#    the renaming induced by every partial injection, exhaustively on small values of six types. Without (H)
#    (names are the integers 0, 1, 2, which are also numbers) the size can change: the audit's example (0,0).
# 6. Note 3.1 item 3: for clocked programs a non-injective relation fails even for the identity term
#    (x : {a} |- x, clock p = 3, R = {(a,b),(a',b)}).
# 7. Lemma 2' of the note (unclocked, every relation, fragment without eq, card, case): random well-typed terms,
#    random relations R (not necessarily partial injections), random related inputs; check that both sides
#    evaluate (or both hit the per-loop round limit, 12 rounds, which stands for divergence; it is not the
#    clock) and that the outputs are related. Free variables x (a structure), y and z (names). Power check:
#    the same test with an equality test on names added must find failures for non-injective relations.
import itertools, os, random

LOG = []
def out(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)

def subsets(xs):
    xs = list(xs)
    for r in range(len(xs) + 1):
        for c in itertools.combinations(xs, r):
            yield frozenset(c)

def is_partial_injection(R):
    dom = {}
    cod = {}
    for (a, b) in R:
        if a in dom and dom[a] != b: return False
        if b in cod and cod[b] != a: return False
        dom[a] = b; cod[b] = a
    return True

def eq_preserved(R):
    for (a, b) in R:
        for (a2, b2) in R:
            if (a == a2) != (b == b2): return False
    return True

def em_related(X, Y, rel):
    # Egli-Milner lifting of a relation rel (a predicate) to finite sets
    return all(any(rel(x, y) for y in Y) for x in X) and all(any(rel(x, y) for x in X) for y in Y)

# values of the types used in check 3
def vals_set_names(A): return list(subsets(A))
def vals_lit(A): return [(a, b) for a in A for b in (0, 1)]
def vals_clause(A): return list(subsets(vals_lit(A)))
def vals_cnf(A, maxclauses=2):
    cl = vals_clause(A)
    res = []
    for r in range(maxclauses + 1):
        for c in itertools.combinations(cl, r):
            res.append(frozenset(c))
    return res

def rel_name(R): return lambda a, b: (a, b) in R
def rel_lit(R): return lambda l, m: (l[0], m[0]) in R and l[1] == m[1]
def rel_set(r): return lambda X, Y: em_related(X, Y, r)

def induced(f, v, kind):
    # partial map induced by the partial injection f (a dict) on values; None if undefined
    if kind == 'name': return f.get(v)
    if kind == 'lit':
        b = f.get(v[0]); return None if b is None else (b, v[1])
    if kind.startswith('set:'):
        sub = kind[4:]
        img = [induced(f, x, sub) for x in v]
        return None if any(i is None for i in img) else frozenset(img)
    raise ValueError(kind)

def check_lifting(A, B, R, kind, valsA, valsB, rel):
    f = dict(R)
    pairs = [(x, y) for x in valsA for y in valsB if rel(x, y)]
    ok_pi = is_partial_injection(pairs)
    ok_graph = all((induced(f, x, kind) == y) for (x, y) in pairs) and \
               all(((x, induced(f, x, kind)) in set(pairs)) for x in valsA if induced(f, x, kind) is not None)
    return ok_pi and ok_graph

def main():
    names = ['a', 'b', 'c']
    tot = 0; bad1 = 0; bad2 = 0; card_fail_non_pi = 0; non_pi = 0; bad3 = 0
    for m in range(0, 4):
        for n in range(0, 4):
            A = ['x%d' % i for i in range(m)]; B = ['y%d' % j for j in range(n)]
            AB = [(a, b) for a in A for b in B]
            for R in subsets(AB):
                tot += 1
                pi = is_partial_injection(R)
                # check 1
                if eq_preserved(R) != pi: bad1 += 1
                # check 2
                SA, SB = vals_set_names(A), vals_set_names(B)
                card_ok = True; empt_ok = True
                for X in SA:
                    for Y in SB:
                        if em_related(X, Y, rel_name(R)):
                            if len(X) != len(Y): card_ok = False
                            if (len(X) == 0) != (len(Y) == 0): empt_ok = False
                if not empt_ok: bad2 += 1
                if pi and not card_ok: bad2 += 1
                if not pi:
                    non_pi += 1
                    if not card_ok: card_fail_non_pi += 1
                # check 3 (partial injections only; cnf level only for m, n <= 2 to keep it fast)
                if pi:
                    ok = check_lifting(A, B, R, 'set:name', SA, SB, rel_set(rel_name(R)))
                    ok &= check_lifting(A, B, R, 'lit', vals_lit(A), vals_lit(B), rel_lit(R))
                    ok &= check_lifting(A, B, R, 'set:lit', vals_clause(A), vals_clause(B), rel_set(rel_lit(R)))
                    if m <= 2 and n <= 2:
                        ok &= check_lifting(A, B, R, 'set:set:lit', vals_cnf(A), vals_cnf(B), rel_set(rel_set(rel_lit(R))))
                    if not ok: bad3 += 1
    out("relations checked:", tot)
    out("check 1 (eq preserved iff partial injection): failures =", bad1)
    out("check 2 (emptiness always preserved; card preserved by partial injections): failures =", bad2)
    out("check 2b: relations that are not partial injections:", non_pi, "; of these, card not preserved:", card_fail_non_pi)
    out("check 3 (lifting of a partial injection is the graph of the induced partial injection): failures =", bad3)

    # check 4
    for A in (['x', 'y'], ['x', 'y', 'z']):
        phi = frozenset([frozenset([('x', 1), ('y', 1)]), frozenset([('x', 0), ('y', 0)])])
        swap = {'x': 'y', 'y': 'x'}
        def ren(v): return swap.get(v, v)
        phi_sw = frozenset(frozenset((ren(a), b) for (a, b) in cl) for cl in phi)
        def sat(T):
            return all(any(((a in T) == (b == 1)) for (a, b) in cl) for cl in phi)
        models = [T for T in subsets(A) if sat(T)]
        fixed_models = [T for T in models if frozenset(ren(a) for a in T) == T]
        out("check 4: names", A, "; swap is automorphism:", phi_sw == phi, "; models:",
            sorted(sorted(T) for T in models), "; models fixed by swap:", len(fixed_models))

    ok5 = check5()
    ok6 = check6()
    ok7 = check7() and check7(trials=20000, seed=8, with_eq=True)
    ok = (bad1 == 0 and bad2 == 0 and bad3 == 0 and ok5 and ok6 and ok7)
    out("ALL CHECKS PASS" if ok else "SOME CHECK FAILED")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'S05_partial_injection_check.log'), 'w') as fh:
        fh.write("\n".join(LOG) + "\n")

# ---------- checks 5 to 7 (second run) ----------
# Values under (H): atoms ('atom', i); numbers int; booleans True/False (Python bools are ints, so they are
# tagged as ('bool', b)); unit ('unit',); formal pairs ('pair', v, w); sets frozenset.
def atom(i): return ('atom', i)
TT, FF, UNIT = ('bool', True), ('bool', False), ('unit',)

def sub(v, names_are_ints=False):
    acc = set()
    def go(v):
        if isinstance(v, frozenset):
            acc.add(v); [go(u) for u in v]
        elif isinstance(v, tuple) and v[0] == 'pair':
            acc.add(v); go(v[1]); go(v[2])
        elif isinstance(v, int) and not isinstance(v, bool):
            acc.update(range(v + 1))
        else:
            acc.add(v)
    go(v)
    return acc

def size(v): return len(sub(v))

def rename(v, f, names_are_ints=False):
    """Hat-R of the note. f: dict on names. Returns None if undefined."""
    if isinstance(v, frozenset):
        img = [rename(u, f, names_are_ints) for u in v]
        return None if any(i is None for i in img) else frozenset(img)
    if isinstance(v, tuple) and v[0] == 'pair':
        a, b = rename(v[1], f, names_are_ints), rename(v[2], f, names_are_ints)
        return None if a is None or b is None else ('pair', a, b)
    if isinstance(v, tuple) and v[0] == 'atom':
        return f.get(v)
    if names_are_ints and isinstance(v, int) and v in f:
        return f[v]       # without (H): the renaming cannot tell the name 0 from the number 0 at this point
    return v

def values(ty, names, depth_sets=2):
    if ty == 'a': return list(names)
    if ty == 'b': return [TT, FF]
    if ty == 'n': return [0, 1, 2]
    if ty == 'u': return [UNIT]
    if ty[0] == 'x': return [('pair', v, w) for v in values(ty[1], names) for w in values(ty[2], names)]
    if ty[0] == 's':
        el = values(ty[1], names)
        res = []
        for r in range(min(len(el), depth_sets) + 1):
            res += [frozenset(c) for c in itertools.combinations(el, r)]
        return res

def check5():
    A = [atom(i) for i in range(3)]; B = [atom(10 + j) for j in range(3)]
    types = ['a', ('x', 'a', 'n'), ('x', 'a', 'u'), ('s', 'a'), ('s', ('x', 'a', 'b')), ('x', ('s', 'a'), ('s', 'n'))]
    checked = fails = 0
    pis = [R for R in subsets([(a, b) for a in A for b in B]) if is_partial_injection(R)]
    for R in pis:
        f = dict(R)
        for ty in types:
            for v in values(ty, A):
                w = rename(v, f)
                if w is None: continue
                checked += 1
                if size(w) != size(v): fails += 1
    out("check 5 (H): partial injections:", len(pis), "; values renamed:", checked, "; size changes:", fails)
    # without (H): names are the integers 0,1,2 and also numbers
    v = ('pair', 0, 0); f = {0: 'b'}
    # the renaming must rename the first component (type alpha) and keep the second (type nat)
    w_typed = ('pair', 'b', 0)
    out("check 5 without (H): v = (0,0) with the name 0 equal to the number 0: |v| =", size(v),
        "; |f v| =", size(w_typed), "(size changes:", size(v) != size(w_typed), ")")
    return fails == 0 and size(v) != size(w_typed)

def check6():
    a, a2, b = atom(0), atom(1), atom(10)
    R = {(a, b), (a2, b)}
    X, Y = frozenset([a, a2]), frozenset([b])
    related = em_related(X, Y, lambda x, y: (x, y) in R)
    # cost of evaluating the variable x: 1 + |value|
    cX, cY = 1 + size(X), 1 + size(Y)
    p = 3
    outX = X if cX <= p else None
    outY = Y if cY <= p else None
    ok = related and outX is None and outY is not None
    out("check 6 (clock, non-injective R): inputs related:", related, "; costs:", cX, cY,
        "; outputs:", outX, sorted(outY) if outY else outY, "; counterexample confirmed:", ok)
    return ok

# Lemma 2' test: terms of the fragment without eq, card, case.
ROUNDS = 12
class Diverge(Exception): pass

def ev(t, env):
    k = t[0]
    if k == 'var': return env[t[1]]
    if k == 'tt': return TT
    if k == 'ff': return FF
    if k == 'zero': return 0
    if k == 'succ': return ev(t[1], env) + 1
    if k == 'plus': return ev(t[1], env) + ev(t[2], env)
    if k == 'le': return TT if ev(t[1], env) <= ev(t[2], env) else FF
    if k == 'eqa': return TT if ev(t[1], env) == ev(t[2], env) else FF
    if k == 'if': return ev(t[2], env) if ev(t[1], env) == TT else ev(t[3], env)
    if k == 'pair': return ('pair', ev(t[1], env), ev(t[2], env))
    if k == 'p1': return ev(t[1], env)[1]
    if k == 'p2': return ev(t[1], env)[2]
    if k == 'empty': return frozenset()
    if k == 'sng': return frozenset([ev(t[1], env)])
    if k == 'union': return ev(t[1], env) | ev(t[2], env)
    if k == 'bigu':
        S = ev(t[2], env); res = set()
        for u in S:
            e2 = dict(env); e2[t[1]] = u; res |= ev(t[3], e2)
        return frozenset(res)
    if k == 'iter':
        v = ev(t[2], env)
        for _ in range(ROUNDS):
            e2 = dict(env); e2[t[1]] = v
            if ev(t[3], e2) != TT: return v
            v = ev(t[4], e2)
        raise Diverge()
    raise ValueError(k)

def rel(ty, v, w, R):
    if ty == 'a': return (v, w) in R
    if ty in ('b', 'n', 'u'): return v == w
    if ty[0] == 'x': return rel(ty[1], v[1], w[1], R) and rel(ty[2], v[2], w[2], R)
    if ty[0] == 's':
        return all(any(rel(ty[1], x, y, R) for y in w) for x in v) and all(any(rel(ty[1], x, y, R) for x in v) for y in w)

def sample_related(ty, v, R, rng):
    if ty == 'a':
        c = sorted((b for (a, b) in R if a == v), key=repr)
        return rng.choice(c) if c else None
    if ty in ('b', 'n', 'u'): return v
    if ty[0] == 'x':
        a, b = sample_related(ty[1], v[1], R, rng), sample_related(ty[2], v[2], R, rng)
        return None if a is None or b is None else ('pair', a, b)
    if ty[0] == 's':
        res = set()
        for x in sorted(v, key=repr):   # fixed order, so that the run does not depend on hash seeds
            for _ in range(rng.choice([1, 2])):
                y = sample_related(ty[1], x, R, rng)
                if y is None: return None
                res.add(y)
        return frozenset(res)

TYPES = ['a', 'b', 'n', ('x', 'a', 'b'), ('s', 'a'), ('s', ('x', 'a', 'b')), ('x', 'n', ('s', 'a'))]

WITH_EQ = [False]
def gen(ty, env, d, rng, cnt):
    """env: dict var -> type. Returns a term of type ty (fragment without eq, card, case;
    with WITH_EQ[0] set, also eq on names, for the power check only)."""
    vs = [x for x, tx in env.items() if tx == ty]
    opts = []
    if vs: opts.append('var')
    if ty == 'b': opts += ['tt', 'ff'] + (['le', 'if'] if d > 0 else []) + (['eqa'] * 3 if (d > 0 and WITH_EQ[0]) else [])
    if ty == 'n': opts += ['zero'] + (['succ', 'plus', 'if'] if d > 0 else [])
    if isinstance(ty, tuple) and ty[0] == 'x' and d > 0: opts += ['pair', 'if']
    if isinstance(ty, tuple) and ty[0] == 's': opts += ['empty'] + (['sng', 'union', 'bigu', 'if'] if d > 0 else [])
    if d > 0: opts += ['p1', 'p2', 'iter']
    if not opts:
        # fall back to a projection of the input
        return None
    k = rng.choice(opts)
    if k == 'var': return ('var', rng.choice(vs))
    if k in ('tt', 'ff', 'zero', 'empty'): return (k,)
    if k == 'succ': return ('succ', gen('n', env, d - 1, rng, cnt) or ('zero',))
    if k == 'plus': return ('plus', gen('n', env, d - 1, rng, cnt) or ('zero',), gen('n', env, d - 1, rng, cnt) or ('zero',))
    if k == 'le': return ('le', gen('n', env, d - 1, rng, cnt) or ('zero',), gen('n', env, d - 1, rng, cnt) or ('zero',))
    if k == 'eqa': return ('eqa', gen('a', env, d - 1, rng, cnt), gen('a', env, d - 1, rng, cnt))
    if k == 'if':
        a, b = gen(ty, env, d - 1, rng, cnt), gen(ty, env, d - 1, rng, cnt)
        if a is None or b is None: return a or b
        return ('if', gen('b', env, d - 1, rng, cnt), a, b)
    if k == 'pair':
        a, b = gen(ty[1], env, d - 1, rng, cnt), gen(ty[2], env, d - 1, rng, cnt)
        return None if a is None or b is None else ('pair', a, b)
    if k in ('p1', 'p2'):
        other = rng.choice(TYPES)
        pty = ('x', ty, other) if k == 'p1' else ('x', other, ty)
        a = gen(pty, env, d - 1, rng, cnt)
        return None if a is None else (k, a)
    if k == 'sng':
        a = gen(ty[1], env, d - 1, rng, cnt)
        return None if a is None else ('sng', a)
    if k == 'union':
        a, b = gen(ty, env, d - 1, rng, cnt), gen(ty, env, d - 1, rng, cnt)
        if a is None or b is None: return a or b
        return ('union', a, b)
    if k == 'bigu':
        sty = ('s', rng.choice(TYPES))
        s = gen(sty, env, d - 1, rng, cnt)
        if s is None: return None
        cnt[0] += 1; x = 'v%d' % cnt[0]
        e2 = dict(env); e2[x] = sty[1]
        body = gen(ty, e2, d - 1, rng, cnt)
        return None if body is None else ('bigu', x, s, body)
    if k == 'iter':
        t0 = gen(ty, env, d - 1, rng, cnt)
        if t0 is None: return None
        cnt[0] += 1; x = 'v%d' % cnt[0]
        e2 = dict(env); e2[x] = ty
        c = gen('b', e2, d - 1, rng, cnt); f = gen(ty, e2, d - 1, rng, cnt)
        return None if f is None else ('iter', x, t0, c, f)

def has_none(t):
    if t is None: return True
    return isinstance(t, tuple) and any(has_none(c) for c in t[1:] if not isinstance(c, str))

def check7(trials=100000, seed=7, with_eq=False):
    WITH_EQ[0] = with_eq
    rng = random.Random(seed)
    A = [atom(i) for i in range(3)]; B = [atom(10 + j) for j in range(3)]
    in_ty = ('x', ('s', ('x', 'a', 'b')), ('x', 'a', 'n'))
    stats = dict(trials=0, both=0, both_div=0, def_mismatch=0, unrelated=0, nonpi=0, gen_fail=0)
    for _ in range(trials):
        R = set((a, b) for a in A for b in B if rng.random() < 0.4)   # built in a fixed order
        if not R: continue
        out_ty = rng.choice(TYPES)
        cnt = [0]
        t = gen(out_ty, {'x': in_ty, 'y': 'a', 'z': 'a'}, 4, rng, cnt)
        if t is None or has_none(t):
            stats['gen_fail'] += 1; continue
        X = frozenset(('pair', rng.choice(A), rng.choice([TT, FF])) for _ in range(rng.randint(0, 3)))
        v = ('pair', X, ('pair', rng.choice(A), rng.randint(0, 2)))
        w = sample_related(in_ty, v, R, rng)
        vy, vz = rng.choice(A), rng.choice(A)
        wy, wz = sample_related('a', vy, R, rng), sample_related('a', vz, R, rng)
        if w is None or wy is None or wz is None: continue
        assert rel(in_ty, v, w, R) and rel('a', vy, wy, R) and rel('a', vz, wz, R)
        stats['trials'] += 1
        if not is_partial_injection(R): stats['nonpi'] += 1
        try: o1 = ev(t, {'x': v, 'y': vy, 'z': vz})
        except Diverge: o1 = 'DIV'
        try: o2 = ev(t, {'x': w, 'y': wy, 'z': wz})
        except Diverge: o2 = 'DIV'
        if (o1 == 'DIV') != (o2 == 'DIV'): stats['def_mismatch'] += 1
        elif o1 == 'DIV': stats['both_div'] += 1
        else:
            stats['both'] += 1
            if not rel(out_ty, o1, o2, R): stats['unrelated'] += 1
    if with_eq:
        out("check 7 power (same test with eq on names added; failures expected):", stats)
        return stats['unrelated'] + stats['def_mismatch'] > 0
    out("check 7 (Lemma 2', unclocked, all relations, fragment without eq/card/case):", stats)
    return stats['def_mismatch'] == 0 and stats['unrelated'] == 0

if __name__ == '__main__':
    main()
