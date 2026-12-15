"""Judge audit of item R2-1 (run 388): an independent simulator.

Shares no code with checks/G2-refuter_registers.py or checks/G3-excluder_checks.py.
Built from the text of notes/k/game/G2-refuter-annex.md, sections 2 and 3, only.

Field GF(2^r) by its own moduli (r=2: z^2+z+1; r=3: z^3+z^2+1), primitive element found
by search. Programs are lists of tuples; each instruction is checked against the
vocabulary V of the sheet ("The arena"): the written register is not read except in a
scaling; at most one input bit; at most two other registers read.

Runs are vectorised over a batch of (input, initial content) pairs by bit-slicing (numpy
is not installed): a register is r Python integers, the i-th holding bit i of the
register in every run, one bit position per run. Field products are done on the planes.

Checks:
  E1  exact length = recurrence of the annex, l_j = M(2m + 2m l_{j-1} + |Q|);
      length <= (4m^2+2m)^(k-1) 2^(m+7) m^3.
  E2  clean computation: R_o = tau_o + h^{<>k}(x), R_i = tau_i (i != o), on every run.
  E3  the length bound in exact integers for h = 1 (the longest case) for m = 2..60,
      k = 1..40, with the bracketing used here and with the other balanced bracketing.
"""
import itertools, random, sys, math

rng = random.Random(388)

# ---------------- field ----------------
MODULI = {2: 0b111, 3: 0b1101, 4: 0b11001}


def field(r):
    q = 1 << r
    mod = MODULI[r]

    def mul(a, b):
        res = 0
        for i in range(r):
            if (b >> i) & 1:
                res ^= a << i
        for d in range(2 * r - 2, r - 1, -1):
            if (res >> d) & 1:
                res ^= mod << (d - r)
        return res

    T = [[mul(a, b) for b in range(q)] for a in range(q)]
    # primitive element by search
    for g in range(2, q):
        p, order = g, 1
        while p != 1:
            p = T[p][g]; order += 1
        if order == q - 1:
            break
    else:
        raise RuntimeError
    inv = [0] * q
    for a in range(1, q):
        inv[a] = [b for b in range(1, q) if T[a][b] == 1][0]
    return q, T, g, inv, mod, r


# ---------------- expressions (annex, section 2) ----------------
# ('z', reg) | ('1z', reg) | ('x', e) | ('1x', e) | ('+', E, E') | ('*', E, E') | ('1+', E)

def P(E, a, b, c):
    """P_E[a,b;c] of the annex."""
    t = E[0]
    if t == 'z':
        return [('mul', a, E[1], b)]
    if t == '1z':
        return [('add', a, b), ('mul', a, E[1], b)]
    if t == 'x':
        return [('xmul', a, E[1], b)]
    if t == '1x':
        return [('add', a, b), ('xmul', a, E[1], b)]
    if t == '+':
        return P(E[1], a, b, c) + P(E[2], a, b, c)
    if t == '1+':
        return [('add', a, b)] + P(E[1], a, b, c)
    if t == '*':
        A = P(E[1], c, b, a)
        Bp = P(E[2], a, c, b)
        return A + Bp + A + Bp
    raise ValueError(t)


def Q(E, a, b, c):
    p = P(E, a, b, c)
    return p + [('const', b, 1)] + p + [('const', b, 1)]


def bal(leaves):
    # split with the smaller half on the left (the refuter's script puts the larger left)
    if len(leaves) == 1:
        return leaves[0]
    h = len(leaves) // 2
    return ('*', bal(leaves[:h]), bal(leaves[h:]))


def bal_other(leaves):
    if len(leaves) == 1:
        return leaves[0]
    h = (len(leaves) + 1) // 2
    return ('*', bal_other(leaves[:h]), bal_other(leaves[h:]))


def q_h(table_h, m, C, bracket=bal):
    """q_h = sum over a in h^{-1}(1) of prod_i lambda_{a_i}(z_i). table_h: dict a->bit."""
    terms = []
    for a in itertools.product((0, 1), repeat=m):
        if table_h[a]:
            terms.append(bracket([('z', C[i]) if a[i] else ('1z', C[i]) for i in range(m)]))
    if not terms:
        return None
    E = terms[0]
    for T_ in terms[1:]:
        E = ('+', E, T_)
    return E


def length_expr(E):
    if E is None:
        return 0
    t = E[0]
    if t in ('z', 'x'):
        return 1
    if t in ('1z', '1x'):
        return 2
    if t == '+':
        return length_expr(E[1]) + length_expr(E[2])
    if t == '1+':
        return 1 + length_expr(E[1])
    return 2 * length_expr(E[1]) + 2 * length_expr(E[2])


# ---------------- the node program (annex, section 3) ----------------

def build(table_h, m, k, r, F):
    q, T, w, inv = F[:4]
    M = q - 1
    pool = list(range(m + 1))
    W1, W2 = m + 1, m + 2
    powers = [1]
    for _ in range(M):
        powers.append(T[powers[-1]][w])
    Qcache = {}

    def N(height, first_leaf, o):
        if height == 0:
            return [('x', o, first_leaf)]
        C = [p for p in pool if p != o]
        kids = [N(height - 1, first_leaf + i * m ** (height - 1), C[i]) for i in range(m)]
        if o not in Qcache:
            E = q_h(table_h, m, C)
            Qcache[o] = Q(E, o, W1, W2) if E is not None else [('const', W1, 1), ('const', W1, 1)]
        Qp = Qcache[o]
        prog = []
        for j in range(1, M + 1):
            prog += [('scale', Ci, powers[j]) for Ci in C]
            for kp in kids:
                prog += kp
            prog += Qp
            for kp in kids:
                prog += kp
            prog += [('scale', Ci, inv[powers[j]]) for Ci in C]
        return prog

    return N(k, 0, 0), M, len(Qcache[0]) if k >= 1 else None


def vocab_ok(prog):
    for ins in prog:
        op = ins[0]
        if op == 'add':      # R_a += R_b
            if ins[1] == ins[2]:
                return False
        elif op == 'mul':    # R_a += R_u R_b
            if ins[1] in (ins[2], ins[3]):
                return False
        elif op == 'xmul':   # R_a += x_e R_b
            if ins[1] == ins[3]:
                return False
        elif op == 'scale':
            if ins[2] == 0:
                return False
        elif op in ('const', 'x'):
            pass
        else:
            return False
    return True


def execute(prog, R, Xp, F, ALL):
    """R: list of registers, each a list of r bit-planes (ints). Xp: list of input planes."""
    q, T, w, inv, mod, r = F
    scale_cache = {}
    for ins in prog:
        op = ins[0]
        if op == 'add':
            a, b = R[ins[1]], R[ins[2]]
            for i in range(r):
                a[i] ^= b[i]
        elif op == 'mul':
            a, u, b = R[ins[1]], R[ins[2]], R[ins[3]]
            c = [0] * (2 * r - 1)
            for i in range(r):
                ui = u[i]
                if ui:
                    for j in range(r):
                        c[i + j] ^= ui & b[j]
            for d in range(2 * r - 2, r - 1, -1):
                if c[d]:
                    for tbit in range(r):
                        if (mod >> tbit) & 1:
                            c[d - r + tbit] ^= c[d]
                    c[d] = 0
            for i in range(r):
                a[i] ^= c[i]
        elif op == 'xmul':
            a, xe, b = R[ins[1]], Xp[ins[2]], R[ins[3]]
            for i in range(r):
                a[i] ^= xe & b[i]
        elif op == 'x':
            R[ins[1]][0] ^= Xp[ins[2]]
        elif op == 'const':
            g = ins[2]
            for i in range(r):
                if (g >> i) & 1:
                    R[ins[1]][i] ^= ALL
        elif op == 'scale':
            g = ins[2]
            if g not in scale_cache:
                # column j: g * z^j
                scale_cache[g] = [T[g][1 << j] for j in range(r)]
            cols = scale_cache[g]
            a = R[ins[1]]
            out = [0] * r
            for j in range(r):
                if a[j]:
                    for i in range(r):
                        if (cols[j] >> i) & 1:
                            out[i] ^= a[j]
            R[ins[1]] = out
    return R


def h_value(table_h, m, k, x):
    vals = list(x)
    for _ in range(k):
        vals = [table_h[tuple(vals[i * m:(i + 1) * m])] for i in range(len(vals) // m)]
    return vals[0]


def run_case(table_h, m, k, xs, taus, F, r):
    """xs: list of input tuples; taus: list of initial-content tuples; every pair is a run."""
    prog, M, Qlen = build(table_h, m, k, r, F)
    assert vocab_ok(prog)
    t = len(prog)
    l = 1
    for _ in range(k):
        l = M * (2 * m + 2 * m * l + Qlen)
    assert t == l, (t, l)
    assert t <= bound(m, k), (m, k, t)
    pairs = [(x, tau) for x in xs for tau in taus]
    n = len(pairs)
    ALL = (1 << n) - 1
    s = m + 3
    R = [[0] * r for _ in range(s)]
    Xp = [0] * (m ** k)
    fplane = 0
    for idx, (x, tau) in enumerate(pairs):
        bit = 1 << idx
        for reg in range(s):
            v = tau[reg]
            for i in range(r):
                if (v >> i) & 1:
                    R[reg][i] |= bit
        for e in range(m ** k):
            if x[e]:
                Xp[e] |= bit
        if h_value(table_h, m, k, x):
            fplane |= bit
    R0 = [list(reg) for reg in R]
    R = execute(prog, R, Xp, F, ALL)
    ok = R[0][0] == (R0[0][0] ^ fplane) and R[0][1:] == R0[0][1:]
    for reg in range(1, s):
        ok = ok and R[reg] == R0[reg]
    return bool(ok), t, n


def bound(m, k):
    return (4 * m * m + 2 * m) ** (k - 1) * 2 ** (m + 7) * m ** 3


def r_of(m):
    return math.ceil(math.log2(m + 2))


def rtaus(q, n, s):
    return [tuple(rng.randrange(q) for _ in range(s)) for _ in range(n)]


def kernel(m, code):
    return {a: (code >> int(''.join(map(str, a)), 2)) & 1 for a in itertools.product((0, 1), repeat=m)}


def main():
    sys.setrecursionlimit(100000)
    total_runs = 0
    all_ok = True

    # ---- E3 first (pure arithmetic) ----
    print("E3: exact longest length (h = 1) against the bound, m = 2..60, k = 1..40, two bracketings")
    worst_ratio = 0.0
    for m in range(2, 61):
        r = r_of(m)
        M = 2 ** r - 1
        assert m + 1 <= M <= 2 * m + 1
        for br in (bal, bal_other):
            C = list(range(1, m + 1))
            # |P_{q_h}| for h = 1: sum over all a of the product length
            # computed by formula: a leaf at depth d with length l contributes l * 2^d
            E_single = br([('L', i) for i in range(m)])
            depths = {}

            def walk(E, d):
                if E[0] == 'L':
                    depths[E[1]] = d
                else:
                    walk(E[1], d + 1); walk(E[2], d + 1)
            walk(E_single, 0)
            # sum over a in {0,1}^m of sum_i l_i 2^{d_i}, l_i = 1 if a_i else 2
            Plen = sum((2 ** (m - 1)) * (1 + 2) * 2 ** depths[i] for i in range(m))
            assert Plen <= 2 ** m * 4 * m * m
            Qlen = 2 * Plen + 2
            l = 1
            for k in range(1, 41):
                l = M * (2 * m + 2 * m * l + Qlen)
                b = bound(m, k)
                assert l <= b, (m, k, l, b)
                worst_ratio = max(worst_ratio, l / b)
    print(f"  all within the bound; largest ratio length/bound {worst_ratio:.4f}")
    # check |P| formula against the built expression for small m
    for m in (2, 3, 4, 5):
        C = list(range(1, m + 1))
        one = {a: 1 for a in itertools.product((0, 1), repeat=m)}
        E = q_h(one, m, C)
        print(f"  m={m}: |P_q| for h=1 by the builder {length_expr(E)}; bound 2^m*4m^2 = {2**m*4*m*m}")

    # ---- Run 1: m = 2 ----
    m, r = 2, r_of(2)
    F = field(r)
    q = F[0]
    print(f"Run 1: m=2, r={r}, field of {q} elements, primitive element {F[2]}, s=5 registers")
    alltaus = list(itertools.product(range(q), repeat=m + 3))
    print(f"  k=1: 16 kernels x 4 inputs x {len(alltaus)} initial contents (all) = {16*4*len(alltaus)} runs")
    print(f"  k=2: 16 kernels x 16 inputs x {len(alltaus)} initial contents (all) = {16*16*len(alltaus)} runs")
    print(f"  k=3: 16 kernels x 256 inputs (all) x 16 random initial contents = {16*256*16} runs")
    for k, taus_fn in ((1, lambda: alltaus), (2, lambda: alltaus),
                       (3, lambda: rtaus(q, 16, m + 3))):
        X = list(itertools.product((0, 1), repeat=m ** k))
        lens = []
        for code in range(16):
            ok, t, n = run_case(kernel(m, code), m, k, X, taus_fn(), F, r)
            all_ok &= ok; total_runs += n; lens.append(t)
            if not ok:
                print(f"  NOT CLEAN: m=2 code={code} k={k}")
        print(f"  k={k}: clean on all: {all_ok}; lengths min {min(lens)} max {max(lens)}; bound {bound(m, k)}")

    # ---- Run 2: m = 3, k = 1, all 256 kernels ----
    m, r = 3, r_of(3)
    F = field(r)
    q = F[0]
    print(f"Run 2: m=3, r={r}, field of {q} elements, s=6; k=1: 256 kernels x 8 inputs x 64 random initial contents = {256*8*64} runs")
    X = list(itertools.product((0, 1), repeat=3))
    lens = []
    for code in range(256):
        taus = rtaus(q, 64, m + 3)
        ok, t, n = run_case(kernel(m, code), m, 1, X, taus, F, r)
        all_ok &= ok; total_runs += n; lens.append(t)
        if not ok:
            print(f"  NOT CLEAN: m=3 code={code}")
    print(f"  clean on all: {all_ok}; lengths min {min(lens)} max {max(lens)}; bound {bound(3, 1)}")

    # ---- Run 3: m = 3, k = 2, four kernels ----
    codes = {'maj3': 0b11101000, 'xor3': 0b10010110, 'or3': 0b11111110, 'code 0b01111110': 0b01111110}
    print(f"Run 3: m=3, k=2: 4 kernels x 512 inputs (all) x 4 random initial contents = {4*512*4} runs")
    X = list(itertools.product((0, 1), repeat=9))
    for name, code in codes.items():
        taus = rtaus(q, 4, m + 3)
        ok, t, n = run_case(kernel(m, code), m, 2, X, taus, F, r)
        all_ok &= ok; total_runs += n
        print(f"  {name}: clean {ok}; length {t}; bound {bound(3, 2)}")

    # ---- Run 4: m = 4, k = 1, a few kernels ----
    m, r = 4, r_of(4)
    F = field(r)
    q = F[0]
    print(f"Run 4: m=4, r={r}, field of {q} elements, s=7; k=1: 6 kernels x 16 inputs x 32 random initial contents = {6*16*32} runs")
    X = list(itertools.product((0, 1), repeat=4))
    ks = {'and4': 1 << 15, 'xor4': sum(1 << i for i in range(16) if bin(i).count('1') % 2),
          'one': (1 << 16) - 1, 'zero': 0, 'rand1': rng.getrandbits(16), 'rand2': rng.getrandbits(16)}
    for name, code in ks.items():
        taus = rtaus(q, 32, m + 3)
        ok, t, n = run_case(kernel(m, code), m, 1, X, taus, F, r)
        all_ok &= ok; total_runs += n
        print(f"  {name}: clean {ok}; length {t}; bound {bound(4, 1)}")

    print(f"TOTAL runs {total_runs}; all clean and right: {all_ok}")
    assert all_ok

    # ---- E4: the chain of inequalities of the annex, section 3, in exact integers ----
    print("E4: annex chain A+2B <= 4m^2+2m+2(2m+1)(2m+2+2^(m+3)m^2) <= 2^(m+7)m^3, m = 2..300")
    for m in range(2, 301):
        M = 2 ** r_of(m) - 1
        Qmax = 2 * (2 ** m * 4 * m * m) + 2
        A, Bv = 2 * m * M, M * (2 * m + Qmax)
        mid = 4 * m * m + 2 * m + 2 * (2 * m + 1) * (2 * m + 2 + 2 ** (m + 3) * m * m)
        assert A <= 4 * m * m + 2 * m and A + 2 * Bv <= mid <= 2 ** (m + 7) * m ** 3, m
    print("  holds for every m in 2..300")

    # ---- E5: the checker has teeth: mutated programs must be caught ----
    print("E5: mutations of the m=2, k=1 program for h = and2 (must all be caught)")
    m, r = 2, 2
    F = field(r)
    h = kernel(2, 0b1000)
    prog, M, Qlen = build(h, m, 1, r, F)
    X = list(itertools.product((0, 1), repeat=2))
    taus = rtaus(F[0], 64, 5)
    caught = 0
    muts = 0
    for pos in range(0, len(prog), 7):
        bad = prog[:pos] + prog[pos + 1:]
        pairs = [(x, tau) for x in X for tau in taus]
        n = len(pairs); ALL = (1 << n) - 1
        R = [[0] * r for _ in range(5)]
        Xp = [0, 0]
        fpl = 0
        for idx, (x, tau) in enumerate(pairs):
            for reg in range(5):
                for i in range(r):
                    if (tau[reg] >> i) & 1:
                        R[reg][i] |= 1 << idx
            for e in range(2):
                if x[e]:
                    Xp[e] |= 1 << idx
            if h[x]:
                fpl |= 1 << idx
        R0 = [list(v) for v in R]
        R = execute(bad, R, Xp, F, ALL)
        ok = R[0][0] == (R0[0][0] ^ fpl) and R[0][1:] == R0[0][1:] and all(R[g] == R0[g] for g in range(1, 5))
        muts += 1
        caught += (not ok)
    print(f"  {caught} of {muts} single-instruction deletions caught")


if __name__ == '__main__':
    main()
