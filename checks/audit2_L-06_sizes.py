# Audit 2 of the L-06 proofs: the size statements of Sizes.lean against direct enumeration
# (independent of the Lean code) and against the table of note A-04, part 7.
# Run: python3 -I audit2_L-06_sizes.py
from itertools import product
def subcubes(n):
    # word over {*,0,1}: free set and base (0 on the free set)
    for w in product((None, 0, 1), repeat=n):
        free = frozenset(k for k in range(n) if w[k] is None)
        base = tuple(0 if w[k] is None else w[k] for k in range(n))
        yield free, base
def verts(n, free, base):
    return [x for x in product((0, 1), repeat=n) if all(x[i] == base[i] for i in range(n) if i not in free)]
def edge(j, x):
    x = list(x); x[j] = 0; return (j, tuple(x))
def lean(n):
    return dict(edges=n * 2 ** (n - 1) if n else 0, atoms=n * 2 ** n, subcubes=3 ** n,
                blocks=n * 3 ** (n - 1) if n else 0, blockPairs=2 * n * 3 ** (n - 1) if n else 0,
                gadget=2 ** (n - 1) if n >= 1 else None, sumEntries=max(5 ** n - 4 ** n - 1, 0))
table = {2: (9, 6, 5), 3: (27, 27, 31), 4: (81, 108, 184), 5: (243, 405, 1050), 6: (729, 1458, 5764), 7: (2187, 5103, 30870)}
table_even_last = {2: True, 3: True, 4: False, 5: False, 6: False, 7: False}
ok = True
for n in range(0, 7):
    S = list(subcubes(n))
    E = {edge(j, x) for x in product((0, 1), repeat=n) for j in range(n)}
    pairs = [(f, b, j) for (f, b) in S for j in range(n) if j not in f]
    blocks = {frozenset(edge(j, x) for x in verts(n, f, b)) for (f, b, j) in pairs}
    gad = sum(1 for g in product((0, 1), repeat=n) if sum(g) % 2 == 0) if n >= 1 else None
    # entries: |nu_C| = 2^(n - dim C - 1) for dim C < n (card_entry); sum over 1 <= dim < n, times 2
    s2 = 2 * sum(2 ** (n - len(f) - 1) for (f, b) in S if 1 <= len(f) < n)
    got = dict(edges=len(E), atoms=2 * len(E), subcubes=len(S), blocks=len(blocks),
               blockPairs=len(pairs), gadget=gad, sumEntries=s2)
    exp = lean(n)
    match = got == exp
    ok &= match
    print(f'n={n}: enumerated {got}; Lean right sides {exp}; equal: {match}')
    if n in table:
        sc, bl, nl = table[n]
        nonleaf = s2 // 2 + (1 if table_even_last[n] else 0)
        t_ok = (sc == len(S), bl == len(blocks), nl == nonleaf)
        ok &= all(t_ok)
        print(f'      A-04 table: subcubes {sc}, blocks {bl}, non-leaf tuples {nl} '
              f'(= (5^n-4^n-1)/2 + [last charge even] = {nonleaf}): {t_ok}')
print('ALL OK' if ok else 'MISMATCH')
