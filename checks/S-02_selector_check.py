"""S-02 (second run) check for Lemma Q and Proposition S of
notes/s/S-02-schaefer-symmetric.md.

Lemma Q: a Boolean clone with neither constant, nor AND, nor OR consists of
self-dual operations. The proof takes a non-self-dual f and a witness a with
f(a) = f(not a) and forms g(x, y) = f(t), t_i = x if a_i = 1 else y.

Part 1 checks the case analysis of that proof for every non-self-dual operation
of arity <= 4 and every witness: either a = constant tuple and f(x,...,x) is a
constant, or g is AND, OR (f idempotent on the diagonal), or NAND, NOR
(f(x,...,x) = not x, so g(x,x) = not x and the clone also contains AND or OR).

Part 2 (evidence, not proof) checks Proposition S on single relations R of arity
<= 3 with no polymorphism among const 0, const 1, AND, OR: it searches for a
pp-definition of x != y with at most two R-atoms and at most two existential
variables, then builds the symmetrised instance and confirms by brute force that
it is satisfiable and that the swap automorphism fixes no solution.
"""
import itertools


def ops(n):
    for bits in range(1 << (1 << n)):
        yield n, bits


def val(f, x):
    n, bits = f
    idx = 0
    for i, b in enumerate(x):
        idx |= b << i
    return (bits >> idx) & 1


def part1():
    bad = 0
    total = 0
    for n in range(1, 5):
        for f in ops(n):
            witnesses = [a for a in itertools.product((0, 1), repeat=n)
                         if val(f, a) == val(f, tuple(1 - b for b in a))]
            if not witnesses:
                continue  # self-dual
            for a in witnesses:
                total += 1
                d0, d1 = val(f, (0,) * n), val(f, (1,) * n)
                if all(b == a[0] for b in a):
                    ok = (d0 == d1)  # constant on the diagonal
                else:
                    g = {(x, y): val(f, tuple(x if b else y for b in a))
                         for x in (0, 1) for y in (0, 1)}
                    AND = {(x, y): x & y for x in (0, 1) for y in (0, 1)}
                    OR = {(x, y): x | y for x in (0, 1) for y in (0, 1)}
                    NAND = {k: 1 - v for k, v in AND.items()}
                    NOR = {k: 1 - v for k, v in OR.items()}
                    if d0 == d1:
                        ok = True  # constant on the diagonal
                    elif (d0, d1) == (0, 1):
                        ok = g in (AND, OR)
                    else:
                        ok = g in (NAND, NOR)
                if not ok:
                    bad += 1
    print(f"part1: (operation, witness) pairs checked = {total}; case analysis fails = {bad}")
    return bad == 0


def preserved(R, k, f):
    # f: function on tuples of length k -> {0,1}; R: set of tuples of arity r
    for rows in itertools.product(sorted(R), repeat=k):
        out = tuple(f(tuple(row[i] for row in rows)) for i in range(len(rows[0])))
        if out not in R:
            return False
    return True


def part2():
    tested = found = sym_ok = 0
    missing = []
    for r in (1, 2, 3):
        tuples = list(itertools.product((0, 1), repeat=r))
        for mask in range(1, 1 << len(tuples)):
            R = {t for i, t in enumerate(tuples) if (mask >> i) & 1}
            if preserved(R, 1, lambda t: 0) or preserved(R, 1, lambda t: 1):
                continue
            if preserved(R, 2, lambda t: t[0] & t[1]) or preserved(R, 2, lambda t: t[0] | t[1]):
                continue
            tested += 1
            hit = search_ne(R, r)
            if hit is None:
                missing.append(sorted(R))
                continue
            found += 1
            if check_symmetrised(R, hit):
                sym_ok += 1
    print(f"part2: relations tested = {tested}; pp-definition of != found = {found}; "
          f"symmetrised instance satisfiable with no invariant solution = {sym_ok}; "
          f"no small definition found for = {missing}")
    return found == tested == sym_ok


def search_ne(R, r):
    names = ["x", "y", "z1", "z2"]
    atoms = list(itertools.product(names, repeat=r))
    for natoms in (1, 2):
        for combo in itertools.combinations_with_replacement(atoms, natoms):
            used = {v for a in combo for v in a}
            if not {"x", "y"} <= used:
                continue
            ex = [v for v in ["z1", "z2"] if v in used]
            sat = set()
            for xv, yv in itertools.product((0, 1), repeat=2):
                for zs in itertools.product((0, 1), repeat=len(ex)):
                    env = {"x": xv, "y": yv, **dict(zip(ex, zs))}
                    if all(tuple(env[v] for v in a) in R for a in combo):
                        sat.add((xv, yv))
                        break
            if sat == {(0, 1), (1, 0)}:
                return combo
    return None


def check_symmetrised(R, combo):
    # copy 1: atoms as given; copy 2: x<->y and zi -> zi' ; swap is an automorphism
    def rename(v, flip):
        if not flip:
            return v
        return {"x": "y", "y": "x"}.get(v, v + "'")
    cons = [tuple(rename(v, False) for v in a) for a in combo] + \
           [tuple(rename(v, True) for v in a) for a in combo]
    vars_ = sorted({v for a in cons for v in a})
    sigma = {v: rename(v, True) if "'" not in v else v[:-1] for v in vars_}
    sigma["x"], sigma["y"] = "y", "x"
    consset = set(cons)
    assert {tuple(sigma[v] for v in a) for a in consset} == consset
    sols = []
    for vals in itertools.product((0, 1), repeat=len(vars_)):
        env = dict(zip(vars_, vals))
        if all(tuple(env[v] for v in a) in R for a in cons):
            sols.append(env)
    invariant = [s for s in sols if all(s[v] == s[sigma[v]] for v in vars_)]
    return len(sols) > 0 and len(invariant) == 0


if __name__ == "__main__":
    ok1 = part1()
    ok2 = part2()
    print("RESULT:", "all checks pass" if ok1 and ok2 else "SEE ABOVE")
