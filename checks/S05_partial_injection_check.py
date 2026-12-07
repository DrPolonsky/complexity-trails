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
import itertools, os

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

    ok = (bad1 == 0 and bad2 == 0 and bad3 == 0)
    out("ALL CHECKS PASS" if ok else "SOME CHECK FAILED")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'S05_partial_injection_check.log'), 'w') as fh:
        fh.write("\n".join(LOG) + "\n")

if __name__ == '__main__':
    main()
