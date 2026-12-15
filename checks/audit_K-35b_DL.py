"""Audit of K-35b (run 382): D, L of all functions on 2 and 3 bits, the orbits of pairs
(f,g), and the columns of the tables of the note, by the auditor's own code (no code
shared with checks/K-35b_*).

D(h): least depth of a De Morgan formula (fan-in 2 AND/OR, literals at the leaves, no
constants): level sets by depth. L(h): least number of leaves: sets by exact leaf count.
Orbits: closure under the five generators of the note, section 3, each implemented by
evaluating the functions on points (not by bit tricks on truth tables).
Then every row of checks/K-35b_table22.log, _table32.log, _table23.log is checked:
size, A, D(f), D(g), L(f), D(f)+D(g), GA1-A, GA1-B (real and rounded), and the orbit
order (orbit number = rank of the least pair (f,g) of the orbit).

Usage: python3 audit_K-35b_DL.py   (from the root of the worktree)
"""
import itertools, math


def tt(k, fn):
    return sum(1 << v for v in range(1 << k) if fn(tuple((v >> i) & 1 for i in range(k))))


def literals(k):
    out = set()
    for i in range(k):
        out.add(tt(k, lambda x, i=i: x[i] == 1))
        out.add(tt(k, lambda x, i=i: x[i] == 0))
    return out


def depths(k):
    full = (1 << (1 << k)) - 1
    D = {}
    cur = set(literals(k))
    d = 0
    while True:
        for h in cur:
            D.setdefault(h, d)
        if all(h in D for h in range(1, full)):
            return D
        nxt = set(cur)
        for u in cur:
            for v in cur:
                nxt.add(u & v)
                nxt.add(u | v)
        cur = nxt
        d += 1


def leaves(k):
    full = (1 << (1 << k)) - 1
    by = {1: set(literals(k))}
    L = {h: 1 for h in by[1]}
    s = 1
    while not all(h in L for h in range(1, full)):
        s += 1
        new = set()
        for i in range(1, s // 2 + 1):
            for u in by[i]:
                for v in by[s - i]:
                    new.add(u & v)
                    new.add(u | v)
        by[s] = new
        for h in new:
            L.setdefault(h, s)
    return L


def ev(h, x):
    return (h >> sum(b << i for i, b in enumerate(x))) & 1


def pts(k):
    return [tuple((v >> i) & 1 for i in range(k)) for v in range(1 << k)]


def images(m, n, f, g):
    P, Q = pts(m), pts(n)
    yield (tt(m, lambda a: 1 - ev(f, a)), g)                                   # s1
    for pi in itertools.permutations(range(m)):
        yield (tt(m, lambda a: ev(f, tuple(a[pi[i]] for i in range(m)))), g)    # s2
    for sg in itertools.permutations(range(n)):
        yield (f, tt(n, lambda x: ev(g, tuple(x[sg[j]] for j in range(n)))))    # s3
    for c in Q:
        yield (f, tt(n, lambda x: ev(g, tuple(x[j] ^ c[j] for j in range(n)))))  # s4
    yield (tt(m, lambda a: ev(f, tuple(1 - t for t in a))), tt(n, lambda x: 1 - ev(g, x)))  # s5


def orbits(m, n):
    fs = range(1, (1 << (1 << m)) - 1)
    gs = range(1, (1 << (1 << n)) - 1)
    left = set((f, g) for f in fs for g in gs)
    orbs = []
    while left:
        start = min(left)
        comp = {start}
        todo = [start]
        while todo:
            p = todo.pop()
            for q in images(m, n, *p):
                if q not in comp:
                    comp.add(q)
                    todo.append(q)
        left -= comp
        orbs.append(sorted(comp))
    orbs.sort(key=lambda o: o[0])
    return orbs


def ga1b(L, Dg):
    k = 0
    while 3 * 2 ** k < L + 2:
        k += 1
    return math.log2((L + 2) / 3) + Dg, k + Dg


def main():
    D = {2: depths(2), 3: depths(3)}
    L = {2: leaves(2), 3: leaves(3)}
    for k in (2, 3):
        print(f"k={k}: max D {max(D[k].values())}, max L {max(L[k].values())}; "
              f"D(and)={D[k][1 << ((1 << k) - 1)]} D(or)={D[k][(1 << (1 << k)) - 2]} "
              f"D(xor)={D[k][tt(k, lambda x: sum(x) % 2)]} L(xor)={L[k][tt(k, lambda x: sum(x) % 2)]}")
    print(f"D(maj3)={D[3][232]} L(maj3)={L[3][232]} D(ite)={D[3][tt(3, lambda x: x[1] if x[0] else x[2])]} "
          f"L(ite)={L[3][tt(3, lambda x: x[1] if x[0] else x[2])]} L(and3)={L[3][128]} L(f=22)={L[3][22]} D(f=22)={D[3][22]}")
    # K-30, section 2: G-class representatives with (D, L)
    k30 = {(2, 3): [1, 2, 8, 128, 7, 11, 14, 42, 138, 168], (2, 4): [27, 46, 172],
           (3, 5): [6, 9, 40, 130, 23, 43, 142, 232, 25, 26, 44, 62, 110, 152],
           (3, 6): [24, 126, 30, 45, 106, 154], (4, 8): [22, 41, 104, 134], (4, 10): [105, 150]}
    mism = [(h, dl, (D[3][h], L[3][h])) for dl, hs in k30.items() for h in hs if (D[3][h], L[3][h]) != dl]
    print(f"against K-30 section 2 (D, L of {sum(len(v) for v in k30.values())} representatives): mismatches {mism}")
    for (m, n) in ((2, 2), (2, 3), (3, 2), (3, 3)):
        orbs = orbits(m, n)
        print(f"(m,n)=({m},{n}): {len(orbs)} orbits of {sum(len(o) for o in orbs)} pairs")
        bad = [o for o in orbs if len({(D[m][f], D[n][g], L[m][f]) for f, g in o}) > 1]
        print(f"  orbits on which D(f), D(g), L(f) are not constant: {len(bad)}")
        if (m, n) == (3, 3):
            continue
        andor = {1 << ((1 << m) - 1), (1 << (1 << m)) - 2}
        rows = {}
        for ln in open(f"checks/K-35b_table{m}{n}.log"):
            if ln.startswith("| ") and "orbit" not in ln and "---" not in ln:
                c = [x.strip() for x in ln.split("|")[1:-1]]
                rows[int(c[0])] = c
        nerr = 0
        for oi, o in enumerate(orbs):
            f, g = o[0]
            A = any(p[0] in andor for p in o)
            br, bi = ga1b(L[m][f], D[n][g])
            ga1a = (math.ceil(math.log2(m)) + D[n][g]) if A else None
            want = [str(oi), str(len(o)), str(f), str(g), "yes" if A else "no", str(D[m][f]), str(D[n][g]),
                    str(L[m][f]), str(D[m][f] + D[n][g]), str(ga1a) if A else "-", f"{br:.3f}; {bi}"]
            got = rows.get(oi)
            if got is None or got[:11] != want:
                nerr += 1
                print("  ROW MISMATCH", oi, "mine:", want, "table:", None if got is None else got[:11])
        print(f"  rows of the table checked: {len(rows)}; mismatches in columns 1 to 11: {nerr}")
        if (m, n) == (3, 2):
            grp = {}
            for oi, o in enumerate(orbs):
                f, g = o[0]
                grp[(D[3][f], L[3][f])] = grp.get((D[3][f], L[3][f]), 0) + 1
            print("  orbits by (D(f), L(f)):", sorted(grp.items()))


if __name__ == "__main__":
    main()
