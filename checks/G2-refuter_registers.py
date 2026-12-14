"""K-33, round 2 of the game, refuter line (move sheet notes/k/game/G2-refuter.md).

Arena GA-5: register programs over F_{2^r} in the vocabulary V of the sheet:
  ('add', a, b)        R_a += R_b                (a != b)
  ('addc', a, c)       R_a += c                  (c a constant)
  ('addmul', a, u, b)  R_a += R_u * R_b          (a not in {u, b})
  ('addx', a, e)       R_a += x_e                (x_e in {0,1}, one input bit)
  ('addmulx', a, e, b) R_a += x_e * R_b          (a != b, one input bit)
  ('scale', a, c)      R_a *= c                  (c != 0)
Characteristic 2: '+' is XOR, every instruction is its own kind of inverse, and a clean
program that computes f is its own inverse.

Part A (item R2-1): the program N_k(h) for h^{<>k}, with m+3 registers over F_{2^r},
  r = ceil(log2(m+2)). Checks: clean computation (R_o = tau_o + f(x), all other registers
  back to tau) for every input x tested and several initial assignments tau; exact
  length against the bound t <= (4m^2+2m)^(k-1) * 2^(m+7) * m^3.
Part B (item R2-2, first half): the three-register program over F_2 from a De Morgan
  formula of depth D; clean computation on all inputs and all 8 initial assignments;
  length against 8 * 4^D.
Part C (item R2-2, second half): from a program to a formula, by composing state maps;
  checked on the programs of part B (m small): the depth bound is evaluated, and the
  state-map composition is executed to confirm it returns f.
"""
import itertools, random, sys

random.seed(20261214)

# ---------- GF(2^r) ----------
MOD = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011}

def make_field(r):
    q = 1 << r
    mod = MOD[r]
    def mul(a, b):
        p = 0
        while b:
            if b & 1:
                p ^= a
            b >>= 1
            a <<= 1
            if a & q:
                a ^= mod
        return p
    table = [[mul(a, b) for b in range(q)] for a in range(q)]
    # primitive element: x (=2) for these moduli when r >= 2; for r = 1, omega = 1
    omega = 2 if r >= 2 else 1
    order = 1
    p = omega
    while p != 1:
        p = table[p][omega]
        order += 1
    assert order == q - 1, (r, order)
    inv = [0] * q
    for a in range(1, q):
        for b in range(1, q):
            if table[a][b] == 1:
                inv[a] = b
    return q, table, omega, inv

def run(prog, regs, x, table):
    R = list(regs)
    for ins in prog:
        op = ins[0]
        if op == 'add':
            R[ins[1]] ^= R[ins[2]]
        elif op == 'addc':
            R[ins[1]] ^= ins[2]
        elif op == 'addmul':
            R[ins[1]] ^= table[R[ins[2]]][R[ins[3]]]
        elif op == 'addx':
            R[ins[1]] ^= x[ins[2]]
        elif op == 'addmulx':
            if x[ins[2]]:
                R[ins[1]] ^= R[ins[3]]
        elif op == 'scale':
            R[ins[1]] = table[R[ins[1]]][ins[2]]
        else:
            raise ValueError(op)
    return R

def check_vocab(prog):
    for ins in prog:
        op = ins[0]
        if op == 'add':
            assert ins[1] != ins[2]
        elif op == 'addmul':
            assert ins[1] not in (ins[2], ins[3])
        elif op == 'addmulx':
            assert ins[1] != ins[3]
        elif op == 'scale':
            assert ins[2] != 0

# ---------- P_f[a,b] with aux c: R_a += f * R_b, clean otherwise ----------
# expression over register values: ('var', reg) | ('onevar', reg) = 1 + R_reg |
# ('x', e) | ('onex', e) = 1 + x_e | ('prod', f, g) | ('sum', [f...]) | ('one+', f) = 1 + f
def P(f, a, b, c):
    t = f[0]
    if t == 'var':
        return [('addmul', a, f[1], b)]
    if t == 'onevar':
        return [('add', a, b), ('addmul', a, f[1], b)]
    if t == 'x':
        return [('addmulx', a, f[1], b)]
    if t == 'onex':
        return [('add', a, b), ('addmulx', a, f[1], b)]
    if t == 'one+':
        return [('add', a, b)] + P(f[1], a, b, c)
    if t == 'sum':
        out = []
        for g in f[1]:
            out += P(g, a, b, c)
        return out
    if t == 'prod':
        F, G = f[1], f[2]
        pf = P(F, c, b, a)   # R_c += F * R_b   (aux a)
        pg = P(G, a, c, b)   # R_a += G * R_c   (aux b)
        return pf + pg + pf + pg   # char 2: each is its own inverse
    raise ValueError(t)

def clean_add(f, o, w1, w2):
    """R_o += f cleanly (f takes values in {0,1} on the points used), with workspace w1, w2."""
    p = P(f, o, w1, w2)
    return p + [('addc', w1, 1)] + p + [('addc', w1, 1)]

def balanced_prod(leaves):
    if len(leaves) == 1:
        return leaves[0]
    h = (len(leaves) + 1) // 2
    return ('prod', balanced_prod(leaves[:h]), balanced_prod(leaves[h:]))

def q_expr(hfun, m, child_regs):
    terms = []
    for a in itertools.product((0, 1), repeat=m):
        if hfun(a):
            terms.append(balanced_prod([('var', child_regs[i]) if a[i] else ('onevar', child_regs[i]) for i in range(m)]))
    return ('sum', terms)

# ---------- Part A: the node program ----------
def build_N(hfun, m, k, field):
    q, table, omega, inv = field
    M = q - 1
    pool = list(range(m + 1))     # registers 0..m
    W1, W2 = m + 1, m + 2         # workspace
    cache_Q = {}
    powers = [1]
    for _ in range(M):
        powers.append(table[powers[-1]][omega])
    def Qprog(o, child_regs):
        key = (o, tuple(child_regs))
        if key not in cache_Q:
            cache_Q[key] = clean_add(q_expr(hfun, m, child_regs), o, W1, W2)
        return cache_Q[key]
    def N(j, offset, o):
        if j == 0:
            return [('addx', o, offset)]
        child_regs = [r for r in pool if r != o]
        width = m ** (j - 1)
        kids = [N(j - 1, offset + i * width, child_regs[i]) for i in range(m)]
        Qp = Qprog(o, child_regs)
        out = []
        for jj in range(1, M + 1):
            w = powers[jj]
            wi = inv[w]
            out += [('scale', cr, w) for cr in child_regs]
            for kp in kids:
                out += kp
            out += Qp
            for kp in kids:
                out += kp
            out += [('scale', cr, wi) for cr in child_regs]
        return out
    return N(k, 0, 0), m + 3

def iterate(hfun, m, k, x):
    vals = list(x)
    for _ in range(k):
        vals = [hfun(tuple(vals[i * m:(i + 1) * m])) for i in range(len(vals) // m)]
    return vals[0]

def length_bound(m, k):
    return (4 * m * m + 2 * m) ** (k - 1) * 2 ** (m + 7) * m ** 3

def partA():
    print("Part A: item R2-1, the program N_k(h), m+3 registers over F_{2^r}, r = ceil(log2(m+2))")
    cases = []
    # m = 2, r = 2 (F_4): all 16 kernels, k = 1, 2 on all inputs; k = 3 for 4 kernels on 48 random inputs
    for code in range(16):
        cases.append((2, code, 1, 'all', 4))
        cases.append((2, code, 2, 'all', 2))
    for code in (0b0110, 0b1000, 0b1110, 0b1001):
        cases.append((2, code, 3, 48, 1))
    # m = 3, r = 3 (F_8): all 256 kernels at k = 1 on all inputs; maj3, parity3 and two others at k = 2 on 24 random inputs
    for code in range(256):
        cases.append((3, code, 1, 'all', 2))
    for code in (0b11101000, 0b10010110, 0b01111110, 0b00010111):
        cases.append((3, code, 2, 24, 1))
    print(f"  cases (m, kernel, k): {len(cases)}; runs at most {sum((2**(m**k) if s == 'all' else s) * nt for m, c, k, s, nt in cases)}")
    fields = {}
    worst = {}
    nruns = 0
    for (m, code, k, sel, ntau) in cases:
        r = (m + 1).bit_length()  # ceil(log2(m+2)) for m >= 1
        while (1 << r) - 1 <= m:
            r += 1
        if r not in fields:
            fields[r] = make_field(r)
        field = fields[r]
        hfun = lambda a, code=code, m=m: (code >> int(''.join(map(str, a)), 2)) & 1
        prog, s = build_N(hfun, m, k, field)
        check_vocab(prog)
        t = len(prog)
        assert t <= length_bound(m, k), (m, k, t)
        key = (m, k, r)
        worst[key] = max(worst.get(key, 0), t)
        n = m ** k
        xs = list(itertools.product((0, 1), repeat=n)) if sel == 'all' else [tuple(random.randint(0, 1) for _ in range(n)) for _ in range(sel)]
        for x in xs:
            fx = iterate(hfun, m, k, x)
            for _ in range(ntau):
                tau = [random.randrange(field[0]) for _ in range(s)]
                R = run(prog, tau, x, field[1])
                assert R[0] == tau[0] ^ fx, (m, code, k, x)
                assert R[1:] == tau[1:], (m, code, k, x)
                nruns += 1
    for (m, k, r), t in sorted(worst.items()):
        print(f"  m={m}, k={k}: registers {m+3}, field F_(2^{r}), largest length {t}, bound {length_bound(m, k)}, "
              f"2^{t.bit_length()-1} <= length < 2^{t.bit_length()}")
    print(f"  clean computation confirmed in all {nruns} runs")

# ---------- Part B: three registers over F_2 from a De Morgan formula ----------
# formula: ('lit', e, neg) | ('and', F, G) | ('or', F, G)
def arith(F):
    if F[0] == 'lit':
        return ('onex', F[1]) if F[2] else ('x', F[1])
    if F[0] == 'and':
        return ('prod', arith(F[1]), arith(F[2]))
    # f or g = 1 + (1+f)(1+g)
    return ('one+', ('prod', ('one+', arith(F[1])), ('one+', arith(F[2]))))

def depth(F):
    return 0 if F[0] == 'lit' else 1 + max(depth(F[1]), depth(F[2]))

def evalF(F, x):
    if F[0] == 'lit':
        return x[F[1]] ^ F[2]
    a, b = evalF(F[1], x), evalF(F[2], x)
    return a & b if F[0] == 'and' else a | b

def lit(e, n=0):
    return ('lit', e, n)

def xor(F, G):
    def neg(H):
        if H[0] == 'lit':
            return ('lit', H[1], 1 - H[2])
        return ('or' if H[0] == 'and' else 'and', neg(H[1]), neg(H[2]))
    return ('or', ('and', F, neg(G)), ('and', neg(F), G))

def maj3(a, b, c):
    return ('or', ('and', a, ('or', b, c)), ('and', b, c))

def partB():
    print("Part B: item R2-2 (a), three registers over F_2 from a De Morgan formula")
    field = make_field(1)
    forms = {
        'x0': lit(0),
        'and2': ('and', lit(0), lit(1)),
        'or2': ('or', lit(0), lit(1)),
        'xor2': xor(lit(0), lit(1)),
        'xor4': xor(xor(lit(0), lit(1)), xor(lit(2), lit(3))),
        'maj3': maj3(lit(0), lit(1), lit(2)),
        'maj3<>maj3': maj3(maj3(lit(0), lit(1), lit(2)), maj3(lit(3), lit(4), lit(5)), maj3(lit(6), lit(7), lit(8))),
    }
    out = {}
    for name, F in forms.items():
        n = max_var(F) + 1
        prog = clean_add(arith(F), 0, 1, 2)
        check_vocab(prog)
        D = depth(F)
        t = len(prog)
        assert t <= 8 * 4 ** D, (name, t, D)
        cnt = 0
        for x in itertools.product((0, 1), repeat=n):
            fx = evalF(F, x)
            for tau in itertools.product((0, 1), repeat=3):
                R = run(prog, list(tau), x, field[1])
                assert R[0] == tau[0] ^ fx and R[1:] == list(tau[1:]), (name, x, tau)
                cnt += 1
        print(f"  {name}: depth {D}, length {t}, bound 8*4^D = {8 * 4 ** D}; clean on all {cnt} (input, tau) pairs")
        out[name] = (F, prog, n)
    return out

def max_var(F):
    if F[0] == 'lit':
        return F[1]
    return max(max_var(F[1]), max_var(F[2]))

# ---------- Part C: from a program to a formula (state maps) ----------
def partC(progs):
    print("Part C: item R2-2 (b), program -> formula by composing state maps")
    field = make_field(1)
    for name in ('xor2', 'maj3', 'xor4'):
        F, prog, n = progs[name]
        s, r = 3, 1
        B = s * r
        t = len(prog)
        logt = (t - 1).bit_length()
        bound = logt * (B + (B).bit_length())  # ceil(log2(B+1)) = bit_length(B)
        # execute the divide-and-conquer composition on every input: state maps Q -> Q
        Q = list(itertools.product(range(field[0]), repeat=s))
        idx = {qq: i for i, qq in enumerate(Q)}
        def smap(lo, hi, x):
            if hi - lo == 1:
                return [idx[tuple(run([prog[lo]], list(qq), x, field[1]))] for qq in Q]
            mid = (lo + hi + 1) // 2
            A = smap(lo, mid, x)
            Bm = smap(mid, hi, x)
            return [Bm[A[i]] for i in range(len(Q))]
        ok = True
        for x in itertools.product((0, 1), repeat=n):
            phi = smap(0, t, x)
            final = Q[phi[idx[(0,) * s]]]
            ok &= (final[0] == evalF(F, x))
        print(f"  {name}: length {t}, ceil(log t) = {logt}, B = sr = {B}, depth bound ceil(log t)*(B+ceil(log(B+1))) = {bound} "
              f">= D(f) (formula depth used: {depth(F)}); composition from state 0 returns f on all inputs: {ok}")
        assert ok and bound >= depth(F)

if __name__ == '__main__':
    sys.setrecursionlimit(100000)
    partA()
    progs = partB()
    partC(progs)
    print("done")
