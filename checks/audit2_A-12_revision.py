#!/usr/bin/env python3
"""
A-12, second referee audit (of the revision after A-12): independent checks.

Part 1. Lemma F, Lemma G (G1)-(G3) and Proposition C of notes/a/A-04-hypercube-dp.md
section 3.2, implemented from the text of the note, from coordinates, for every block of
Q_n, n = 2..NMAX.  The builder's script checks/A-04_gluing_check.py is not imported.
Points are built per face (S, j), so Lemma F is tested on the two faces separately.
Proposition C is built from the atoms with labels only (no coordinates are used inside
the recursion except to name the half blocks, which the program gets from hv).

Part 2. The program text of notes/a/A-07-choiceless-program.md section 4.
  (a) The update rules, guards and do-forall ranges of the revised text are compared
      with those of the pre-revision text (the copy in the main worktree, which is the
      revision diff reverse-applied; checked by blob hash in the hand-in).
  (b) The revised text is parsed with its bracketing convention (endif, enddo, elseif
      chain closed by one endif). Every update rule gets its path of enclosing branches
      and do-foralls. The paths are compared with the structure of the interpreter
      checks/audit_A-12_independent.py (written down by hand below).

Run: python3 -I audit2_A-12_revision.py [NMAX]   (default 6)
"""
import sys, re, random, itertools
from collections import Counter

FS = frozenset
ROOT = '/Users/andrewpolonsky/ai/CT/complexity-trails'
NEW = ROOT + '/.wt/a/notes/a/A-07-choiceless-program.md'
OLD = ROOT + '/notes/a/A-07-choiceless-program.md'


def Pair(a, b):
    return FS((a, b))


# ------------------------------------------------------------------------------------
# Part 1
# ------------------------------------------------------------------------------------

class Cube:
    def __init__(self, n):
        self.n = n

    def atom(self, x, j, b):
        """atom e^b of the edge {x, x+e_j} (x reduced to bit j = 0)."""
        return ('atom', x & ~(1 << j), j, b)

    def subcube(self, base, D):
        return [base | s for s in range(1 << self.n) if s & ~D == 0]


def bits(D, n):
    return [i for i in range(n) if (D >> i) & 1]


class Points:
    """pt_{S,j}(par) per face, by the recursion of A-04 (definition with Lemma A)."""

    def __init__(self, cube):
        self.c = cube
        self.memo = {}
        self.label = {}        # split element -> (block key, direction)

    def block_key(self, base, D, j):
        # the block E_j(S) as a set of edges (face-free key)
        return (base & ~(1 << j), D, j)

    def pt(self, base, D, j, par):
        """base: a face S (bit j may be 0 or 1), zeros on D."""
        key = (base, D, j, par)
        if key in self.memo:
            return self.memo[key]
        n = self.c.n
        if D == 0:
            val = self.c.atom(base, j, par)
        else:
            out = []
            for i in bits(D, n):
                out.append(self.split(base, D, j, i, par))
            val = FS(out)
        self.memo[key] = val
        return val

    def split(self, base, D, j, i, par):
        D2 = D & ~(1 << i)
        b0, b1 = base, base | (1 << i)
        a = {r: self.pt(b0, D2, j, r) for r in (0, 1)}
        b = {r: self.pt(b1, D2, j, r) for r in (0, 1)}
        X = FS([Pair(a[r], b[r ^ par]) for r in (0, 1)])     # M^i_par
        self.label[X] = (self.block_key(base, D, j), i)
        return X


def val_of_point(P, q, base, D, j):
    if q == P.pt(base, D, j, 0):
        return 0
    if q == P.pt(base, D, j, 1):
        return 1
    raise AssertionError('not a point of the block')


def part1(NMAX):
    print('Part 1: Lemma F, Lemma G (G1)-(G3), Proposition C, from the text of A-04 3.2')
    for n in range(2, NMAX + 1):
        cube = Cube(n)
        P = Points(cube)
        cnt = Counter()
        blocks = []
        for j in range(n):
            for D in range(1 << n):
                if (D >> j) & 1:
                    continue
                for base in range(1 << n):
                    if base & D or (base >> j) & 1:
                        continue
                    blocks.append((base, D, j))
        assert len(blocks) == n * 3 ** (n - 1)
        # Lemma F and Lemma A (A1) separation, both faces
        for (base, D, j) in blocks:
            for par in (0, 1):
                assert P.pt(base, D, j, par) == P.pt(base | (1 << j), D, j, par), 'Lemma F'
                if D:
                    for i in bits(D, n):
                        assert P.split(base, D, j, i, par) == P.split(base | (1 << j), D, j, i, par)
            assert P.pt(base, D, j, 0) != P.pt(base, D, j, 1)
            if D:
                assert not (P.pt(base, D, j, 0) & P.pt(base, D, j, 1)), '(A1) common element'
            cnt['F'] += 1
        # Lemma G
        for (base, D, j) in blocks:
            d = bin(D).count('1')
            if d < 2:
                continue
            dirs = bits(D, n)
            for m in dirs:
                for m2 in dirs:
                    if m2 == m:
                        continue
                    # quarter blocks, as faces of S (same face as beta)
                    Dq = D & ~(1 << m) & ~(1 << m2)
                    quarter = {}
                    for c in (0, 1):
                        for c2 in (0, 1):
                            quarter[(c, c2)] = base | (c << m) | (c2 << m2)
                    T = {0: set(), 1: set()}
                    for vals in itertools.product((0, 1), repeat=4):
                        qs = [P.pt(quarter[k], Dq, j, vals[t]) for t, k in
                              enumerate([(0, 0), (0, 1), (1, 0), (1, 1)])]
                        T[sum(vals) % 2].add(FS(qs))
                    assert len(T[0]) == 8 and len(T[1]) == 8 and not (T[0] & T[1])
                    assert all(len(t) == 4 for t in T[0] | T[1])
                    for sigma in (0, 1):
                        X = P.split(base, D, j, m, sigma)
                        Q = set()
                        for pi in X:
                            for h in pi:
                                h2 = next(iter(pi - {h}))
                                Us = [Y for Y in h if P.label[Y][1] == m2]
                                Ws = [Y for Y in h2 if P.label[Y][1] == m2]
                                assert len(Us) == 1 and len(Ws) == 1, '(sp) uniqueness'
                                for u in Us[0]:
                                    for w in Ws[0]:
                                        Q.add(u | w)
                        assert Q == T[sigma], '(G1)'
                        cnt['G1'] += 1
                        for tau in (0, 1):
                            Y = P.split(base, D, j, m2, tau)
                            QY = set()
                            for pi in Y:
                                for h in pi:
                                    h2 = next(iter(pi - {h}))
                                    U = [Z for Z in h if P.label[Z][1] == m][0]
                                    W = [Z for Z in h2 if P.label[Z][1] == m][0]
                                    for u in U:
                                        for w in W:
                                            QY.add(u | w)
                            assert (Q == QY) == (sigma == tau), '(G2)'
                            cnt['G2'] += 1
        # (G3) and Proposition C: the recursion from atoms with labels only
        PC = {}
        lab = {}
        for d in range(0, n):
            for (base, D, j) in blocks:
                if bin(D).count('1') != d:
                    continue
                key = (base, D, j)
                if d == 0:
                    PC[key] = FS([cube.atom(base, j, 0), cube.atom(base, j, 1)])
                    continue
                SE = []
                for i in bits(D, n):
                    D2 = D & ~(1 << i)
                    H0, H1 = (base, D2, j), (base | (1 << i), D2, j)
                    A, B = PC[H0], PC[H1]
                    Si = set()
                    for (Ha, Hb) in ((A, B), (B, A)):        # symmetric in the halves
                        for a in Ha:
                            abar = next(iter(Ha - {a}))
                            for b in Hb:
                                bbar = next(iter(Hb - {b}))
                                Si.add(FS([Pair(a, b), Pair(abar, bbar)]))
                    assert len(Si) == 2
                    for X in Si:
                        assert lab.get(X, i) == i
                        lab[X] = i
                        SE.append(X)
                SE = set(SE)

                def sp(h, i2):
                    c = [Y for Y in (h if isinstance(h, frozenset) else ()) if lab.get(Y) == i2]
                    return c[0] if len(c) == 1 else None

                def Qf(X, i2):
                    out = set()
                    for pi in X:
                        for h in pi:
                            h2 = next(iter(pi - {h}))
                            u_, w_ = sp(h, i2), sp(h2, i2)
                            assert u_ is not None and w_ is not None
                            for u in u_:
                                for w in w_:
                                    out.add(u | w)
                    return FS(out)

                def Cls(X):
                    return FS(Y for Y in SE if Y == X or
                              (lab[Y] != lab[X] and Qf(X, lab[Y]) == Qf(Y, lab[X])))
                PC[key] = FS(Cls(X) for X in SE)
                for X in SE:
                    sig = 0 if X in P.pt(base, D, j, 0) else 1
                    assert X in P.pt(base, D, j, sig)
                    assert Cls(X) == P.pt(base, D, j, sig), '(G3)'
                    cnt['G3'] += 1
        for (base, D, j) in blocks:
            assert PC[(base, D, j)] == FS([P.pt(base, D, j, 0), P.pt(base, D, j, 1)]), 'Prop C'
            cnt['PropC'] += 1
        print(' n=%d blocks=%d: Lemma F %d, (G1) %d, (G2) %d, (G3) %d, Prop C %d: all hold'
              % (n, len(blocks), cnt['F'], cnt['G1'], cnt['G2'], cnt['G3'], cnt['PropC']),
              flush=True)


# ------------------------------------------------------------------------------------
# Part 2
# ------------------------------------------------------------------------------------

FUN = ('mode|Halt|Output|EA|P|GV|Vb|Dirs|PD|SC|BL|pr|st|tau|cl|fr|dr|ex|se|sd|pb|pts|'
       'nu|done|R4|hv')
UPD = re.compile(r'\b(' + FUN + r')\b(\([^\s:{}=]*?\))?\s*:=')


def code_block(path, marker):
    txt = open(path, encoding='utf-8').read()
    k = txt.index(marker)
    a = txt.index('```', k)
    b = txt.index('```', a + 3)
    return txt[a + 3:b].strip('\n').split('\n')


def norm(s):
    return re.sub(r'\s+', ' ', s).strip().rstrip(';').strip()


def updates_old(lines):
    ups = []
    for ln in lines:
        if ln.strip().startswith('where'):
            continue
        for seg in ln.split(';'):
            m = UPD.search(seg)
            if m:
                ups.append(norm(seg[m.start():]))
    return ups


def guards(lines):
    out = []
    for ln in lines:
        for m in re.finditer(r'\b(?:if|elseif)\s+(.*?)(?:\s+then\b|$)', ln):
            g = norm(m.group(1))
            if g.startswith('mode ='):
                continue
            out.append(g)
    return out


def ranges(lines):
    out = []
    for ln in lines:
        for m in re.finditer(r'do forall\s+(.*?)(?::|$)', ln):
            out.append(norm(m.group(1)))
    return out


def parse_new(lines):
    """Parse with the bracketing convention. Returns list of (update, mode, path)."""
    stack = []          # entries: ['if', guard, branch, chained] or ['for', range]
    res = []
    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        if s.startswith('elseif ') and s.endswith(' then'):
            assert stack and stack[-1][0] == 'if'
            stack[-1][2] = 'E'
            stack.append(['if', norm(s[7:-5]), 'T', True])
        elif s.startswith('if ') and s.endswith(' then'):
            stack.append(['if', norm(s[3:-5]), 'T', False])
        elif s == 'else':
            assert stack and stack[-1][0] == 'if'
            stack[-1][2] = 'E'
        elif s == 'endif':
            while True:
                top = stack.pop()
                assert top[0] == 'if', 'endif closes a do-forall'
                if not top[3]:
                    break
        elif s.startswith('do forall '):
            stack.append(['for', norm(s[10:])])
        elif s == 'enddo':
            top = stack.pop()
            assert top[0] == 'for', 'enddo closes an if'
        else:
            m = UPD.search(s)
            assert m and m.start() == 0, 'unparsed line: ' + s
            mode = None
            path = []
            for e in stack:
                if e[0] == 'if' and e[1].startswith('mode = '):
                    if e[2] == 'T':
                        mode = e[1][7:]
                    continue
                path.append(('F:' + e[1].split(' ∈')[0]) if e[0] == 'for' else e[2])
            res.append((norm(s), mode, tuple(path)))
    assert not stack, 'unbalanced'
    return res


# Structure of checks/audit_A-12_independent.py, Program.rule (lines 298-465), written
# down by reading it: for each mode, the update rules with their branch path.
# T/E = then/else branch of a conditional; F:v = inside "do forall v".
INTERP = {
    'M1': [('EA', ()), ('mode', ())],
    'M2': [('P', ()), ('GV', ()), ('mode', ())],
    'M3': [('pr', ('F:a',)), ('mode', ())],
    'M4': [('st', ('F:g',)), ('mode', ())],
    'M5': [('Vb', ()), ('tau', ('F:g',)), ('mode', ())],
    'M6': [('cl', ('F:p',)), ('mode', ())],
    'M7': [('Dirs', ('T',)), ('PD', ('T',)), ('mode', ('T',)), ('cl', ('E', 'F:p'))],
    'M8': [('R4', ('T', 'F:w', 'F:A')), ('mode', ('T',)), ('PD', ('E',))],
    'M9': [('SC', ('T',)), ('mode', ('T',)), ('R4', ('E', 'F:w', 'F:A'))],
    'M10': [('fr', ('F:C',)), ('mode', ())],
    'M11': [('BL', ()), ('mode', ())],
    'M12': [('dr', ('F:β',)), ('ex', ('F:β',)), ('hv', ('F:β', 'F:m')), ('mode', ())],
    'M13a': [('mode', ('T',)),
             ('pts', ('E', 'F:β', 'T', 'T')), ('pb', ('E', 'F:β', 'T', 'T', 'F:a')),
             ('se', ('E', 'F:β', 'T', 'E')), ('sd', ('E', 'F:β', 'T', 'E', 'F:m', 'F:X')),
             ('mode', ('E',))],
    'M13b': [('pts', ('F:β', 'T')), ('pb', ('F:β', 'T', 'F:X')), ('mode', ())],
    'M14': [('Output', ('T',)), ('Halt', ('T',)), ('done', ('E', 'F:C', 'T')),
            ('nu', ('E', 'F:C', 'T', 'T')), ('nu', ('E', 'F:C', 'T', 'E'))],
}


def part2():
    print('\nPart 2: program text of A-07 section 4, revised against pre-revision')
    old = code_block(OLD, '## 4. The program')
    new = code_block(NEW, '**Bracketing convention**')
    uo = Counter(updates_old(old))
    parsed = parse_new(new)
    un = Counter(u for (u, _, _) in parsed)
    print(' update rules: old %d, new %d; equal as multisets: %s' %
          (sum(uo.values()), sum(un.values()), uo == un))
    if uo != un:
        print('  only old:', dict(uo - un))
        print('  only new:', dict(un - uo))
    go, gn = Counter(guards(old)), Counter(guards(new))
    print(' guards (other than mode tests): old %d, new %d; equal: %s' %
          (sum(go.values()), sum(gn.values()), go == gn))
    if go != gn:
        print('  only old:', dict(go - gn))
        print('  only new:', dict(gn - go))
    ro, rn = Counter(ranges(old)), Counter(ranges(new))
    # the old text writes "do forall w ∈ Vb, A ∈ PD" for two nested do-foralls
    ro2 = Counter()
    for r, k in ro.items():
        if r == 'w ∈ Vb, A ∈ PD':
            ro2['w ∈ Vb'] += k
            ro2['A ∈ PD'] += k
        else:
            ro2[r] += k
    print(' do-forall ranges: old %d (two-variable split), new %d; equal: %s' %
          (sum(ro2.values()), sum(rn.values()), ro2 == rn))
    if ro2 != rn:
        print('  only old:', dict(ro2 - rn))
        print('  only new:', dict(rn - ro2))
    # structure
    got = {}
    for (u, mode, path) in parsed:
        f = UPD.search(u).group(1)
        got.setdefault(mode, []).append((f, path))
    ok = True
    for mode in INTERP:
        a = Counter(INTERP[mode])
        b = Counter(got.get(mode, []))
        same = a == b
        ok &= same
        if not same:
            print('  mode %s differs: interpreter %s, text %s' % (mode, dict(a), dict(b)))
    print(' modes in text: %s' % sorted(got, key=lambda m: list(INTERP).index(m)
                                         if m in INTERP else 99))
    print(' every update rule has the same branch path in the text and in the '
          'interpreter: %s' % ok)
    modes_w = [(m, p) for (u, m, p) in parsed if u.startswith('mode :=')]
    infor = [x for x in modes_w if any(s.startswith('F:') for s in x[1])]
    print(' "mode :=" rules inside a do-forall: %d' % len(infor))
    per_branch = Counter()
    for (m, p) in modes_w:
        per_branch[(m, p)] += 1
    print(' at most one "mode :=" per branch path: %s' % all(v == 1 for v in per_branch.values()))
    # Step abbreviation
    txt = open(NEW, encoding='utf-8').read()
    step_new = norm(re.search(r'\\mathrm\{Step\}\(w,A\)=(.*?)\$', txt).group(1))
    oldtxt = open(OLD, encoding='utf-8').read()
    step_old = norm(re.search(r'where Step\(w,A\) = (.*)', oldtxt).group(1))
    print(' Step(w,A), old:', step_old)
    print(' Step(w,A), new (LaTeX):', step_new)


if __name__ == '__main__':
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    part2()
    part1(NMAX)
    print('done')
