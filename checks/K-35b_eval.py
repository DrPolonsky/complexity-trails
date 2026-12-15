"""K-35, second run (run 379). Evaluator of protocol trees of arena GA-1.

Shares no code with checks/K-35b_arena.c or checks/K-35b_second.py. It reads a file of
blocks

    PAIR m n ftt gtt mode depth
    <tree, preorder>
    END

ftt: bit number v of the integer is f at the vector a with v = sum_i a_i 2^i.
gtt: bit number v is g at the row x with v = sum_j x_j 2^j.
mode 0: the tree must be legal on every pair (X, Y) with F(X) = 1, F(Y) = 0;
mode 1: on every such pair in H (a_i = b_i implies X_i = Y_i, for every row i).
Tree lines: "N A|B V v1,v2,..": the speaker sends 1 iff its inner vector is one of the
listed values; "N A|B R<k> v1,..": 1 iff its row k is one of the listed values; then
the subtree of bit 0, then the subtree of bit 1. "L i j": answer (i, j). "E": a leaf
that no pair may reach.
For every block it checks: each pair of the domain reaches a leaf "L i j" with
X[i][j] != Y[i][j]; the depth of the tree equals the stated depth.
"""
import itertools, sys


def parse(lines, pos):
    t = lines[pos].split()
    if t[0] == "L":
        return ("L", int(t[1]), int(t[2])), pos + 1
    if t[0] == "E":
        return ("E",), pos + 1
    assert t[0] == "N" and t[1] in "AB", lines[pos]
    vals = set(int(v) for v in t[3].split(",")) if len(t) > 3 else set()
    kind = ("V", None) if t[2] == "V" else ("R", int(t[2][1:]))
    c0, pos = parse(lines, pos + 1)
    c1, pos = parse(lines, pos)
    return ("N", t[1], kind, vals, c0, c1), pos


def tdepth(t):
    return 0 if t[0] != "N" else 1 + max(tdepth(t[4]), tdepth(t[5]))


def check(m, n, ftt, gtt, mode, depth, tree):
    g = lambda row: (gtt >> sum(b << j for j, b in enumerate(row))) & 1
    rows = list(itertools.product((0, 1), repeat=n))
    mats = list(itertools.product(rows, repeat=m))
    inner = lambda X: tuple(g(r) for r in X)
    F = lambda X: (ftt >> sum(b << i for i, b in enumerate(inner(X)))) & 1
    ones = [X for X in mats if F(X) == 1]
    zeros = [Y for Y in mats if F(Y) == 0]
    npairs = 0
    for X in ones:
        a = inner(X)
        for Y in zeros:
            b = inner(Y)
            if mode == 1 and any(a[i] == b[i] and X[i] != Y[i] for i in range(m)):
                continue
            npairs += 1
            t = tree
            while t[0] == "N":
                _, sp, (kind, k), vals, c0, c1 = t
                Z, z = (X, a) if sp == "A" else (Y, b)
                v = sum(bit << i for i, bit in enumerate(z)) if kind == "V" else sum(bit << j for j, bit in enumerate(Z[k]))
                t = c1 if v in vals else c0
            if t[0] == "E":
                return False, f"pair reaches an E leaf: {X} {Y}", npairs
            _, i, j = t
            if X[i][j] == Y[i][j]:
                return False, f"wrong answer ({i},{j}) on {X} {Y}", npairs
    d = tdepth(tree)
    if d != depth:
        return False, f"depth {d} != stated {depth}", npairs
    return True, "ok", npairs


def main():
    lines = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    pos = 0
    nok = nbad = 0
    while pos < len(lines):
        h = lines[pos].split()
        assert h[0] == "PAIR", lines[pos]
        m, n, ftt, gtt, mode, depth = map(int, h[1:])
        tree, pos = parse(lines, pos + 1)
        assert lines[pos] == "END"
        pos += 1
        ok, msg, np_ = check(m, n, ftt, gtt, mode, depth, tree)
        print(f"PAIR m={m} n={n} f={ftt} g={gtt} mode={'H' if mode else 'all'} depth={depth}: {msg} ({np_} pairs checked)")
        nok += ok
        nbad += not ok
    print(f"trees verified: {nok}, failed: {nbad}")


if __name__ == "__main__":
    main()
