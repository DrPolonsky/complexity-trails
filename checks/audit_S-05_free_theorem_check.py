# audit_S-05_free_theorem_check.py -- independent audit code for notes/s/S-05-name-parametric-terms.md
# Written by the auditor of S-05 without reusing the builder's script. Standard library only.
# Run:  python3 -I audit_S-05_free_theorem_check.py > audit_S-05_free_theorem_check.log
#
# Part A. Relations R subset of A x B, |A|,|B| <= 3, enumerated as bit masks.
#   A1  the term eq_alpha(pi1 x, pi2 x) at x : alpha x alpha is related to itself  iff  R is a partial injection
#   A2  card at {alpha} is preserved by the Egli-Milner lifting                     iff  R is a partial injection
# Part B. Lemma 1 by exhaustion: for partial injections R, the Egli-Milner lifting at a type is exactly the
#   graph of renaming, and renaming preserves size |sub(v)|.
# Part C. Lemma 2 (fundamental lemma, same cost) by random testing: an evaluator for the calculus N of the note
#   (every term former, the cost c = 1 + premise costs + |value|), random well-typed terms, random inputs, random
#   partial injections f with nm(input) in dom f. Checks: both sides evaluate or neither (iter is cut at a fixed
#   number of rounds on both sides), the value on the right is the renaming of the value on the left, costs equal.
# Part E. The counterexamples of defects D1 and D2 (untagged values, as in the note).
# Part D. Power check: with relations that are NOT partial injections (a non-injective total map), some random
#   term breaks the value equation or the cost equation, so Part C is not vacuous.
import itertools, random

def say(*a):
    print(" ".join(str(x) for x in a))

# ---------------- values (tagged, so that names, booleans, numbers never collide) ----------------
def NM(a): return ('n', a)
TT, FF, UNIT = ('b', True), ('b', False), ('u',)
def NAT(k): return ('N', k)
def PAIR(v, w): return ('p', v, w)
def SET(xs): return ('s', frozenset(xs))

def sub(v, acc=None):
    if acc is None: acc = set()
    if v in acc: return acc
    t = v[0]
    if t == 'N':
        for i in range(v[1] + 1): acc.add(('N', i))
        return acc
    acc.add(v)
    if t == 'p': sub(v[1], acc); sub(v[2], acc)
    elif t == 's':
        for u in v[1]: sub(u, acc)
    return acc

def size(v): return len(sub(v))

def names(v):
    t = v[0]
    if t == 'n': return {v[1]}
    if t == 'p': return names(v[1]) | names(v[2])
    if t == 's':
        s = set()
        for u in v[1]: s |= names(u)
        return s
    return set()

def rename(v, f):
    t = v[0]
    if t == 'n': return ('n', f[v[1]]) if v[1] in f else None
    if t == 'p':
        a, b = rename(v[1], f), rename(v[2], f)
        return None if a is None or b is None else ('p', a, b)
    if t == 's':
        img = [rename(u, f) for u in v[1]]
        return None if any(i is None for i in img) else ('s', frozenset(img))
    return v

def em(X, Y, rel):
    return all(any(rel(x, y) for y in Y) for x in X) and all(any(rel(x, y) for x in X) for y in Y)

# ---------------- Part A ----------------
def all_relations(m, n):
    pairs = [(i, j) for i in range(m) for j in range(n)]
    for mask in range(1 << len(pairs)):
        yield frozenset(p for k, p in enumerate(pairs) if mask >> k & 1)

def is_pinj(R):
    return len({a for a, _ in R}) == len(R) == len({b for _, b in R})

def part_A():
    total = npi = bad1 = bad2 = 0
    for m in range(4):
        for n in range(4):
            subsA = [frozenset(c) for r in range(m + 1) for c in itertools.combinations(range(m), r)]
            subsB = [frozenset(c) for r in range(n + 1) for c in itertools.combinations(range(n), r)]
            for R in all_relations(m, n):
                total += 1
                pi = is_pinj(R)
                npi += pi
                # A1: (a1,a2) related to (b1,b2) iff a1 R b1 and a2 R b2; eq must give equal booleans
                eq_ok = all((a1 == a2) == (b1 == b2) for (a1, b1) in R for (a2, b2) in R)
                if eq_ok != pi: bad1 += 1
                # A2: card under Egli-Milner lifting at {alpha}
                card_ok = all(len(X) == len(Y) for X in subsA for Y in subsB
                              if em(X, Y, lambda x, y: (x, y) in R))
                if card_ok != pi: bad2 += 1
    say("A: relations enumerated:", total, "; partial injections:", npi, "; others:", total - npi)
    say("A1: eq preserved iff partial injection, mismatches =", bad1)
    say("A2: card preserved by the Egli-Milner lifting iff partial injection, mismatches =", bad2)
    return bad1 == 0 and bad2 == 0 and total == 689 and npi == 90

# ---------------- types, value enumeration, Egli-Milner relation by type ----------------
ALPHA, BOOL, NATT, UNITT = 'alpha', 'bool', 'nat', 'unit'
def X(s, t): return ('x', s, t)
def S(t): return ('set', t)

def values(ty, A):
    if ty == ALPHA: return [NM(a) for a in A]
    if ty == BOOL: return [TT, FF]
    if ty == UNITT: return [UNIT]
    if ty[0] == 'x': return [PAIR(v, w) for v in values(ty[1], A) for w in values(ty[2], A)]
    if ty[0] == 'set':
        el = values(ty[1], A)
        return [SET(c) for r in range(len(el) + 1) for c in itertools.combinations(el, r)]
    raise ValueError(ty)

def related(ty, v, w, R):
    if ty == ALPHA: return (v[1], w[1]) in R
    if ty in (BOOL, UNITT, NATT): return v == w
    if ty[0] == 'x': return related(ty[1], v[1], w[1], R) and related(ty[2], v[2], w[2], R)
    if ty[0] == 'set': return em(v[1], w[1], lambda x, y: related(ty[1], x, y, R))
    raise ValueError(ty)

def part_B():
    bad = checked = 0
    cases = [(S(ALPHA), 3), (X(ALPHA, BOOL), 3), (S(X(ALPHA, BOOL)), 2), (S(X(ALPHA, ALPHA)), 2),
             (S(S(ALPHA)), 2), (S(S(X(ALPHA, BOOL))), 1)]
    for ty, k in cases:
        for m in range(k + 1):
            for n in range(k + 1):
                A = ['a%d' % i for i in range(m)]; B = ['b%d' % j for j in range(n)]
                VA, VB = values(ty, A), values(ty, B)
                for R0 in all_relations(m, n):
                    if not is_pinj(R0): continue
                    R = {(A[i], B[j]) for (i, j) in R0}
                    f = dict(R)
                    for v in VA:
                        rv = rename(v, f)
                        rel = [w for w in VB if related(ty, v, w, R)]
                        exp = [] if rv is None else [rv]
                        checked += 1
                        if rel != exp: bad += 1
                        if rv is not None and size(rv) != size(v): bad += 1
    say("B: Lemma 1 (lifting = graph of renaming; size preserved), values checked =", checked, "; failures =", bad)
    return bad == 0

# ---------------- the calculus N: evaluator with cost ----------------
FUEL = 6   # iter rounds; a run that needs more is treated as having no derivation (on both sides)

class NoDeriv(Exception):
    pass

def ev(t, rho):
    """returns (value, cost); cost = 1 + sum of premise costs + |value|"""
    k = t[0]
    if k == 'var': v, c = rho[t[1]], 0
    elif k == 'unit': v, c = UNIT, 0
    elif k == 'tt': v, c = TT, 0
    elif k == 'ff': v, c = FF, 0
    elif k == 'zero': v, c = NAT(0), 0
    elif k == 'if':
        b, c0 = ev(t[1], rho)
        v, c1 = ev(t[2] if b == TT else t[3], rho); c = c0 + c1
    elif k == 'pair':
        v1, c1 = ev(t[1], rho); v2, c2 = ev(t[2], rho); v, c = PAIR(v1, v2), c1 + c2
    elif k == 'p1':
        w, c = ev(t[1], rho); v = w[1]
    elif k == 'p2':
        w, c = ev(t[1], rho); v = w[2]
    elif k == 'empty': v, c = SET([]), 0
    elif k == 'sng':
        w, c = ev(t[1], rho); v = SET([w])
    elif k == 'union':
        v1, c1 = ev(t[1], rho); v2, c2 = ev(t[2], rho); v, c = SET(v1[1] | v2[1]), c1 + c2
    elif k == 'bigu':   # ('bigu', body, var, source)
        Sv, c = ev(t[3], rho); acc = set()
        for u in Sv[1]:
            r2 = dict(rho); r2[t[2]] = u
            W, cu = ev(t[1], r2); acc |= W[1]; c += cu
        v = SET(acc)
    elif k == 'case':   # ('case', source, var, t1, t2)
        Sv, c = ev(t[1], rho)
        if len(Sv[1]) == 1:
            (u,) = tuple(Sv[1]); r2 = dict(rho); r2[t[2]] = u
            v, c1 = ev(t[3], r2)
        else:
            v, c1 = ev(t[4], rho)
        c += c1
    elif k == 'eq':
        v1, c1 = ev(t[1], rho); v2, c2 = ev(t[2], rho); v, c = (TT if v1 == v2 else FF), c1 + c2
    elif k == 'card':
        Sv, c = ev(t[1], rho); v = NAT(len(Sv[1]))
    elif k == 'succ':
        w, c = ev(t[1], rho); v = NAT(w[1] + 1)
    elif k == 'plus':
        v1, c1 = ev(t[1], rho); v2, c2 = ev(t[2], rho); v, c = NAT(v1[1] + v2[1]), c1 + c2
    elif k == 'le':
        v1, c1 = ev(t[1], rho); v2, c2 = ev(t[2], rho); v, c = (TT if v1[1] <= v2[1] else FF), c1 + c2
    elif k == 'iter':   # ('iter', var, t0, cond, body)
        cur, c = ev(t[2], rho)
        rounds = 0
        while True:
            r2 = dict(rho); r2[t[1]] = cur
            b, cb = ev(t[3], r2); c += cb
            if b != TT: break
            rounds += 1
            if rounds > FUEL: raise NoDeriv()
            cur, cf = ev(t[4], r2); c += cf
        v = cur
    else:
        raise ValueError(k)
    if v[0] == 'N' and v[1] > 3000:   # cap on numbers, to keep runs short; applies to both sides alike
        raise NoDeriv()
    return v, 1 + c + size(v)

# ---------------- random well-typed terms ----------------
SMALL = [ALPHA, BOOL, NATT, UNITT, X(ALPHA, ALPHA), X(ALPHA, BOOL), S(ALPHA), S(X(ALPHA, BOOL)), X(ALPHA, NATT)]
_ctr = [0]
def fresh():
    _ctr[0] += 1; return 'y%d' % _ctr[0]

def gen(ty, ctx, d, rnd):
    vs = [x for x, s in ctx if s == ty]
    if d <= 0 or rnd.random() < 0.15:
        leaf = []
        if vs: leaf.append(('var', rnd.choice(vs)))
        if ty == UNITT: leaf.append(('unit',))
        if ty == BOOL: leaf += [('tt',), ('ff',)]
        if ty == NATT: leaf.append(('zero',))
        if ty[0] == 'set': leaf.append(('empty',))
        if leaf: return rnd.choice(leaf)
        if ty[0] == 'x': return ('pair', gen(ty[1], ctx, 0, rnd), gen(ty[2], ctx, 0, rnd))
        raise RuntimeError('no leaf for ' + str(ty))
    opts = ['if', 'p1', 'p2', 'case', 'iter']
    if vs: opts.append('var')
    if ty == BOOL: opts += ['eq', 'eq', 'le', 'tt']
    if ty == NATT: opts += ['card', 'card', 'succ', 'plus', 'zero']
    if ty == UNITT: opts += ['unit']
    if ty[0] == 'x': opts += ['pair', 'pair']
    if ty[0] == 'set': opts += ['sng', 'union', 'bigu', 'bigu', 'empty']
    o = rnd.choice(opts)
    if o == 'var': return ('var', rnd.choice(vs))
    if o in ('tt', 'unit', 'zero', 'empty'): return (o,)
    if o == 'if': return ('if', gen(BOOL, ctx, d - 1, rnd), gen(ty, ctx, d - 1, rnd), gen(ty, ctx, d - 1, rnd))
    if o == 'p1': return ('p1', gen(X(ty, rnd.choice(SMALL)), ctx, d - 1, rnd))
    if o == 'p2': return ('p2', gen(X(rnd.choice(SMALL), ty), ctx, d - 1, rnd))
    if o == 'case':
        s = rnd.choice(SMALL); y = fresh()
        return ('case', gen(S(s), ctx, d - 1, rnd), y, gen(ty, ctx + [(y, s)], d - 1, rnd), gen(ty, ctx, d - 1, rnd))
    if o == 'iter':
        y = fresh(); c2 = ctx + [(y, ty)]
        return ('iter', y, gen(ty, ctx, d - 1, rnd), gen(BOOL, c2, d - 1, rnd), gen(ty, c2, d - 1, rnd))
    if o == 'eq':
        s = rnd.choice(SMALL); return ('eq', gen(s, ctx, d - 1, rnd), gen(s, ctx, d - 1, rnd))
    if o == 'le': return ('le', gen(NATT, ctx, d - 1, rnd), gen(NATT, ctx, d - 1, rnd))
    if o == 'card': return ('card', gen(S(rnd.choice(SMALL)), ctx, d - 1, rnd))
    if o == 'succ': return ('succ', gen(NATT, ctx, d - 1, rnd))
    if o == 'plus': return ('plus', gen(NATT, ctx, d - 1, rnd), gen(NATT, ctx, d - 1, rnd))
    if o == 'pair': return ('pair', gen(ty[1], ctx, d - 1, rnd), gen(ty[2], ctx, d - 1, rnd))
    if o == 'sng': return ('sng', gen(ty[1], ctx, d - 1, rnd))
    if o == 'union': return ('union', gen(ty, ctx, d - 1, rnd), gen(ty, ctx, d - 1, rnd))
    if o == 'bigu':
        s = rnd.choice(SMALL); y = fresh()
        return ('bigu', gen(ty, ctx + [(y, s)], d - 1, rnd), y, gen(S(s), ctx, d - 1, rnd))
    raise ValueError(o)

def rand_value(ty, A, rnd, depth=0):
    if ty == ALPHA: return NM(rnd.choice(A))
    if ty == BOOL: return rnd.choice([TT, FF])
    if ty == NATT: return NAT(rnd.randrange(4))
    if ty[0] == 'x': return PAIR(rand_value(ty[1], A, rnd), rand_value(ty[2], A, rnd))
    if ty[0] == 'set': return SET(rand_value(ty[1], A, rnd) for _ in range(rnd.randrange(4)))
    raise ValueError(ty)

INPUT_TYPES = [S(ALPHA), S(X(ALPHA, ALPHA)), S(S(X(ALPHA, BOOL))), X(S(ALPHA), S(X(ALPHA, ALPHA)))]

def run(t, rho):
    try:
        return ev(t, rho)
    except NoDeriv:
        return None
    except RecursionError:
        return 'RECURSION'

def part_C(trials, seed, inject=True):
    rnd = random.Random(seed)
    stats = dict(trials=0, both_eval=0, both_none=0, mismatch_def=0, bad_value=0, bad_cost=0, skipped=0,
                 nontrivial=0)
    kinds = set()
    for _ in range(trials):
        ity = rnd.choice(INPUT_TYPES); oty = rnd.choice(SMALL + [S(S(X(ALPHA, BOOL)))])
        ctx = [('x', ity), ('z', ALPHA)]
        t = gen(oty, ctx, rnd.randint(2, 5), rnd)
        A = ['a%d' % i for i in range(rnd.randint(1, 4))]
        B = ['b%d' % i for i in range(rnd.randint(1, 5))]
        v = rand_value(ity, A, rnd); z = NM(rnd.choice(A))
        used = sorted(names(v) | {z[1]})
        if inject:
            if len(B) < len(used): B = B + ['b%d' % i for i in range(len(B), len(used))]
            img = rnd.sample(B, len(used))
            f = dict(zip(used, img))
            extra = [a for a in A if a not in f]
            for a in extra:          # sometimes extend f beyond nm(input), still injective
                free = [b for b in B if b not in f.values()]
                if free and rnd.random() < 0.5: f[a] = rnd.choice(free)
        else:
            # a non-injective total map: identify two names when possible
            img = [rnd.choice(B[:2]) for _ in used]
            f = dict(zip(used, img))
        rho = {'x': v, 'z': z}
        rho2 = {'x': rename(v, f), 'z': rename(z, f)}
        r1, r2 = run(t, rho), run(t, rho2)
        stats['trials'] += 1
        if r1 == 'RECURSION' or r2 == 'RECURSION': stats['skipped'] += 1; continue
        if (r1 is None) != (r2 is None): stats['mismatch_def'] += 1; continue
        if r1 is None: stats['both_none'] += 1; continue
        stats['both_eval'] += 1
        (w1, c1), (w2, c2) = r1, r2
        if names(w1): stats['nontrivial'] += 1
        if rename(w1, f) != w2: stats['bad_value'] += 1
        if c1 != c2: stats['bad_cost'] += 1
        kinds |= set(term_kinds(t))
    return stats, kinds

def term_kinds(t):
    out = [t[0]]
    for s in t[1:]:
        if isinstance(s, tuple): out += term_kinds(s)
    return out


# ---------------- Part E: the two counterexamples of the audit (defects D1, D2) ----------------
def part_E():
    # untagged values, as in the note: names are just elements of A, numbers are elements of N
    def usub(v, acc):
        if isinstance(v, bool) or v == '()': acc.add(v); return acc
        if isinstance(v, int):
            acc.update(range(v + 1)); return acc
        if isinstance(v, tuple): acc.add(v); usub(v[0], acc); usub(v[1], acc); return acc
        if isinstance(v, frozenset):
            acc.add(v)
            for u in v: usub(u, acc)
            return acc
        acc.add(v); return acc          # a name that is not a number
    def clocked_var(v, p):              # t = x : cost 1 + |v|
        c = 1 + len(usub(v, set()))
        return v if c <= p else None
    # D2: A = {0} (the name 0 is also the number 0), f = {0 -> 'b'}, v = (name 0, number 0) : alpha x nat
    v = (0, 0); fv = ('b', 0)
    l, r = clocked_var(v, 3), clocked_var(fv, 3)
    say("E/D2: |v| =", len(usub(v, set())), "; |f v| =", len(usub(fv, set())),
        "; [[x,3]](f v) =", r, "; f([[x,3]] v) =", None if l is None else ('b', l[1]))
    okD2 = r is None and l is not None
    # D1: R = {(a,b),(a',b)} not injective; x : {alpha}; t = x; p = 3
    X1, X2 = frozenset(['a', "a'"]), frozenset(['b'])
    l, r = clocked_var(X1, 3), clocked_var(X2, 3)
    say("E/D1: [[x,3]]({a,a'}) =", l, "; [[x,3]]({b}) =", sorted(r) if r else r,
        "; related outputs required, but one side is undefined:", (l is None) != (r is None))
    okD1 = (l is None) != (r is None)
    say("E: both counterexamples confirmed" if okD2 and okD1 else "E: counterexample NOT confirmed")
    return okD1 and okD2

def main():
    ok = True
    ok &= part_A()
    ok &= part_B()
    st, kinds = part_C(100000, 20261207, inject=True)
    say("C: Lemma 2 with partial injections:", st)
    say("C: term formers exercised:", sorted(kinds))
    okC = st['mismatch_def'] == 0 and st['bad_value'] == 0 and st['bad_cost'] == 0 and st['both_eval'] > 50000
    say("C: verdict", "PASS" if okC else "FAIL")
    ok &= okC
    st2, _ = part_C(5000, 7, inject=False)
    say("D: power check with a non-injective map (failures expected):", st2)
    okD = (st2['bad_value'] + st2['bad_cost'] + st2['mismatch_def']) > 0
    say("D: verdict", "PASS (test detects non-injective maps)" if okD else "FAIL (test has no power)")
    ok &= okD
    ok &= part_E()
    say("ALL AUDIT CHECKS PASS" if ok else "SOME AUDIT CHECK FAILED")

if __name__ == '__main__':
    import sys
    sys.setrecursionlimit(10000)
    main()
