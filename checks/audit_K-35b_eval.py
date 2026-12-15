"""Audit of K-35b (run 382): an evaluator of the filed protocol trees, written by the
auditor, sharing no code with checks/K-35b_*.

Usage: python3 audit_K-35b_eval.py TREEFILE [TREEFILE ...]

File format (as documented in checks/K-35b_arena.c): blocks
  PAIR m n f g mode depth / preorder tree / END
  node: "N A|B V|R<k> v1,v2,..." (bit 1 iff the value is listed), then child 0, child 1;
  "L i j": answer cell (i,j); "E": a leaf that no pair may reach.
Conventions (note, section 0): bit v of f is f(a) with v = sum_i a_i 2^i; bit v of g is
g(row) with v = sum_j x_j 2^j.

For each block this checks, by itself:
 - the node format: the type is V or R<k> with 0 <= k < m; each listed value is an inner
   vector (< 2^m) for V, a row (< 2^n) for R<k>; so the bit is a function of the inner
   vector alone, or of one row alone, and speaker and type are fixed by the node;
 - every pair of the domain (mode 0: all (X,Y), F(X)=1, F(Y)=0; mode 1: those in H)
   reaches a leaf "L i j" with X_ij != Y_ij (never an "E");
 - the depth (number of N nodes on the longest root-leaf path) equals the stated depth.
"""
import sys


def read_blocks(path):
    blocks = []
    cur = None
    for raw in open(path):
        s = raw.strip()
        if not s:
            continue
        if s.startswith("PAIR"):
            cur = {"hdr": [int(t) for t in s.split()[1:]], "body": []}
        elif s == "END":
            blocks.append(cur)
            cur = None
        else:
            cur["body"].append(s)
    return blocks


def build(body, m, n):
    """returns tree as nested lists; raises on a malformed node"""
    it = iter(body)

    def rec():
        s = next(it)
        w = s.split()
        if w[0] == "L":
            i, j = int(w[1]), int(w[2])
            if not (0 <= i < m and 0 <= j < n):
                raise ValueError("cell out of range: " + s)
            return ["L", i, j]
        if w[0] == "E":
            return ["E"]
        if w[0] != "N" or w[1] not in ("A", "B"):
            raise ValueError("bad node: " + s)
        if w[2] == "V":
            typ, lim = -1, 1 << m
        elif w[2][0] == "R":
            typ, lim = int(w[2][1:]), 1 << n
            if not (0 <= typ < m):
                raise ValueError("row type out of range: " + s)
        else:
            raise ValueError("bad type: " + s)
        vals = frozenset(int(t) for t in w[3].split(",")) if len(w) > 3 else frozenset()
        if any(not (0 <= v < lim) for v in vals):
            raise ValueError("value out of range: " + s)
        z = rec()
        o = rec()
        return ["N", w[1], typ, vals, z, o]

    t = rec()
    rest = list(it)
    if rest:
        raise ValueError("trailing lines")
    return t


def depth(t):
    if t[0] != "N":
        return 0
    return 1 + max(depth(t[4]), depth(t[5]))


def domain(m, n, f, g, mode):
    rowmask = (1 << n) - 1
    mats = []
    for M in range(1 << (m * n)):
        rows = [(M >> (i * n)) & rowmask for i in range(m)]
        inner = [(g >> r) & 1 for r in rows]
        av = sum(inner[i] << i for i in range(m))
        mats.append((M, rows, inner, av, (f >> av) & 1))
    ones = [t for t in mats if t[4] == 1]
    zeros = [t for t in mats if t[4] == 0]
    pairs = []
    for x in ones:
        for y in zeros:
            if mode == 1:
                mute = False
                for i in range(m):
                    if x[2][i] == y[2][i] and x[1][i] != y[1][i]:
                        mute = True
                        break
                if mute:
                    continue
            pairs.append((x, y))
    return pairs


def run(t, x, y, n):
    while t[0] == "N":
        who = x if t[1] == "A" else y
        val = who[3] if t[2] < 0 else who[1][t[2]]
        t = t[5] if val in t[3] else t[4]
    return t


def main():
    tot = bad = 0
    for path in sys.argv[1:]:
        for b in read_blocks(path):
            m, n, f, g, mode, d = b["hdr"]
            tot += 1
            try:
                t = build(b["body"], m, n)
            except Exception as e:
                bad += 1
                print(f"FAIL {path} {b['hdr']}: format: {e}")
                continue
            ps = domain(m, n, f, g, mode)
            err = None
            for x, y in ps:
                leaf = run(t, x, y, n)
                if leaf[0] == "E":
                    err = f"pair reaches E: X={x[0]} Y={y[0]}"
                    break
                i, j = leaf[1], leaf[2]
                c = i * n + j
                if ((x[0] >> c) & 1) == ((y[0] >> c) & 1):
                    err = f"wrong cell ({i},{j}) on X={x[0]} Y={y[0]}"
                    break
            if err is None and depth(t) != d:
                err = f"depth {depth(t)} != stated {d}"
            if err:
                bad += 1
                print(f"FAIL {path} m={m} n={n} f={f} g={g} mode={mode} d={d}: {err}")
            else:
                print(f"ok   {path.split('/')[-1]} m={m} n={n} f={f} g={g} mode={'H' if mode else 'all'} depth={d} pairs={len(ps)}")
    print(f"auditor evaluator: {tot} trees, {tot - bad} legal and of the stated depth, {bad} failed")


if __name__ == "__main__":
    main()
