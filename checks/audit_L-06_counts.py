"""L-06 statement audit: Sizes.lean and flip equivariance on the transcription of
audit_L-06_transcription.py, for n = 3, 4 (beyond the formalizer's n <= 2).
Run: python3 -I audit_L-06_counts.py
"""
import importlib.util
import itertools
import random

HERE = "/Users/andrewpolonsky/ai/CT/complexity-trails/.wt/l/checks/audit_L-06_transcription.py"
spec = importlib.util.spec_from_file_location("tr", HERE)
tr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tr)


def mapobj(f, d, q):                    # PointTy.map
    if d == 0:
        return f(q)
    return frozenset(frozenset(frozenset(mapobj(f, d - 1, p) for p in pr) for pr in x) for x in q)


for n in (3, 4):
    L = tr.Lean(n)
    c = L.c
    pairs = [(S, j) for S in c['subcubes'] for j in range(n) if j not in S[0]]
    blocks = {c['block'](S, j) for S, j in pairs}
    rnd = random.Random(7 + n)
    t = {v: rnd.randint(0, 1) for v in c['V']}
    memo = {}
    tot = sum(len(L.entryAux(t, len(C[0]), C, memo)) for C in c['subcubes']
              if 1 <= len(C[0]) < n)
    ce = all(len(L.entryAux(t, len(C[0]), C, memo)) == 2 ** (n - len(C[0]) - 1)
             for C in c['subcubes'] if len(C[0]) < n)
    cse = all(len(L.ptAux(len(S[0]), S, j, {e: 0 for e in c['block'](S, j)})) == len(S[0])
              for S, j in pairs if len(S[0]) >= 1)
    print("n=%d: |subcubes| %d (3^n %d); block pairs %d (2n3^(n-1) %d); blocks %d (n3^(n-1) %d);"
          " 2*sum|nu_C| over 1<=dim<n = %d (5^n-4^n-1 = %d); card_entry %s; card_splitElems %s"
          % (n, len(c['subcubes']), 3 ** n, len(pairs), 2 * n * 3 ** (n - 1), len(blocks),
             n * 3 ** (n - 1), 2 * tot, 5 ** n - 4 ** n - 1, ce, cse))
    # map_flipAtom_entryAux on 3 random flips
    ok = 0
    for _ in range(3):
        F = {e: rnd.randint(0, 1) for e in c['E']}
        t2 = {v: (t[v] + sum(F[c['mk'](j, v)] for j in range(n))) % 2 for v in c['V']}
        memo2 = {}
        f = lambda a: ('a', a[1], (a[2] + F[a[1]]) % 2)
        ok += all(frozenset(frozenset(mapobj(f, len(C[0]), q) for q in tau)
                            for tau in L.entryAux(t, len(C[0]), C, memo)) ==
                  L.entryAux(t2, len(C[0]), C, memo2) for C in c['subcubes'])
    print("n=%d: map_flipAtom_entryAux holds for %d of 3 random flips" % (n, ok))

# ptAux_ne_of_ne at n = 3, 4, including blocks of one direction that overlap
for n in (3, 4):
    L = tr.Lean(n)
    c = L.c
    owner = {}
    clash = 0
    overl = 0
    pairs = [(S, j) for S in c['subcubes'] for j in range(n) if j not in S[0]]
    for S, j in pairs:
        for p in L.ptsAux(len(S[0]), S, j):
            b = c['block'](S, j)
            if p in owner and owner[p] != b:
                clash += 1
            owner[p] = b
    for (S, j), (S2, j2) in itertools.combinations(pairs, 2):
        b, b2 = c['block'](S, j), c['block'](S2, j2)
        if len(S[0]) == len(S2[0]) and b != b2 and b & b2:
            overl += 1
    print("n=%d: ptAux_ne_of_ne: points shared by different blocks %d; pairs of overlapping "
          "different blocks of equal dimension %d" % (n, clash, overl))
