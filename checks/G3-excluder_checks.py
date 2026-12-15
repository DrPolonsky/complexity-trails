"""K-34, round 3 (sheet notes/k/game/G3-excluder.md).

Part A: an own simulator for item R2-1 of the other line (G2-refuter annex, sections 2, 3):
  m = 2, r = 2, K = F_4, M = 3, registers: pool of m+1 = 3, W1, W2 (s = 5).
  For all 16 kernels h on 2 bits and k = 1, 2, 3: build N_root[o] word for word as the
  annex says, run it on every input x (4, 16, 64 inputs) with 8 random initial contents
  each, and check: R_o gains h^k(x), every other register comes back. Compare the length
  with the bound (4m^2+2m)^(k-1) 2^(m+7) m^3 and with the recursion of the annex.
  Size: 16 kernels x (4+16+64) inputs x 8 contents; programs of length < 10^6.
Part B: R2-2 (b), the edge t = 1: the program "R_1 <- 1*R_1" has length 1 and cleanly
  computes f = 0; the bound gives D(f) <= ceil(log 1)(...) = 0, while D(0) = 1 with no
  constants.
Part C: depth with selector gates on 3 variables. D = De Morgan depth (AND, OR, literals,
  no constants); Dsel = the same with the gate sel_k(F0,F1) = F0 if z_k = 0 else F1, at
  depth cost 1. Check Dsel <= D and D <= Dsel + ceil(log2(Dsel+1)) for all 256 functions,
  and list both for every function. Size: 256 functions, closure by levels.
"""
import itertools, math, random

random.seed(1)

# ---------- Part A ----------
# F_4 = {0,1,w,w+1} as ints 0..3, w = 2, w^2 = w + 1
def gmul(a, b):
    # carry-less multiply mod x^2+x+1
    p = 0
    for i in range(2):
        if (b >> i) & 1:
            p ^= a << i
    if p & 4:
        p ^= 0b111
    return p

W = 2
POW = [1, 2, 3]  # w^0, w^1, w^2
INV = {1: 1, 2: 3, 3: 2}


def leaf_expr(i, bit):
    return ('z', i) if bit == 1 else ('1+z', i)


def build_qh(h, m):
    terms = []
    for a in range(1 << m):
        if (h >> a) & 1:
            bits = [(a >> i) & 1 for i in range(m)]
            leaves = [leaf_expr(i, bits[i]) for i in range(m)]
            # balanced product
            def bal(ls):
                if len(ls) == 1:
                    return ls[0]
                mid = (len(ls) + 1) // 2
                return ('*', bal(ls[:mid]), bal(ls[mid:]))
            terms.append(bal(leaves))
    return terms  # sum of terms


def P(E, a, b, c, C, out):
    t = E[0]
    if t == 'z':
        out.append(('addmul', a, C[E[1]], b))
    elif t == '1+z':
        out.append(('addreg', a, b))
        out.append(('addmul', a, C[E[1]], b))
    elif t == '*':
        E1, E2 = E[1], E[2]
        P(E1, c, b, a, C, out)
        P(E2, a, c, b, C, out)
        P(E1, c, b, a, C, out)
        P(E2, a, c, b, C, out)
    else:
        raise ValueError


def P_sum(terms, a, b, c, C, out):
    for E in terms:
        P(E, a, b, c, C, out)


def Q(terms, a, b, c, C, out):
    P_sum(terms, a, b, c, C, out)
    out.append(('addconst', b, 1))
    P_sum(terms, a, b, c, C, out)
    out.append(('addconst', b, 1))


def N(v_height, v_index, o, pool, W1, W2, terms, m, out):
    # leaves are numbered by v_index at height 0
    if v_height == 0:
        out.append(('addx', o, v_index))
        return
    C = [p for p in pool if p != o]
    assert len(C) == m
    for jp in range(1, 4):  # M = 3
        g = POW[jp % 3]
        for ci in C:
            out.append(('scale', ci, g))
        for i in range(m):
            N(v_height - 1, v_index * m + i, C[i], pool, W1, W2, terms, m, out)
        Q(terms, o, W1, W2, C, out)
        for i in range(m):
            N(v_height - 1, v_index * m + i, C[i], pool, W1, W2, terms, m, out)
        gi = INV[g]
        for ci in C:
            out.append(('scale', ci, gi))


def run(prog, regs, x):
    R = list(regs)
    for ins in prog:
        op = ins[0]
        if op == 'addreg':
            R[ins[1]] ^= R[ins[2]]
        elif op == 'addconst':
            R[ins[1]] ^= ins[2]
        elif op == 'addmul':
            R[ins[1]] ^= gmul(R[ins[2]], R[ins[3]])
        elif op == 'addx':
            R[ins[1]] ^= x[ins[2]]
        elif op == 'scale':
            R[ins[1]] = gmul(ins[2], R[ins[1]])
        else:
            raise ValueError
    return R


def hk(h, m, k, x):
    vals = list(x)
    for _ in range(k):
        vals = [(h >> sum(vals[j * m + i] << i for i in range(m))) & 1 for j in range(len(vals) // m)]
    return vals[0]


m = 2
pool = [0, 1, 2]
W1, W2 = 3, 4
total_runs = 0
bad = 0
for k in (1, 2, 3):
    maxlen = 0
    for h in range(16):
        terms = build_qh(h, m)
        prog = []
        N(k, 0, 0, pool, W1, W2, terms, m, prog)
        maxlen = max(maxlen, len(prog))
        for xi in range(1 << (m ** k)):
            x = [(xi >> e) & 1 for e in range(m ** k)]
            want = hk(h, m, k, x)
            for _ in range(8 if k < 3 else 2):
                tau = [random.randrange(4) for _ in range(5)]
                R = run(prog, tau, x)
                exp = list(tau)
                exp[0] ^= want
                total_runs += 1
                if R != exp:
                    bad += 1
    bound = (4 * m * m + 2 * m) ** (k - 1) * 2 ** (m + 7) * m ** 3
    print(f"(A) m=2 k={k}: longest program {maxlen}, bound {bound}, within: {maxlen <= bound}")
print(f"(A) runs {total_runs}, not clean or wrong: {bad}")
assert bad == 0

# ---------- Part B ----------
prog = [('scale', 0, 1)]
for tau in range(4):
    R = run(prog, [tau], [0])
    assert R == [tau]
print("(B) the program R_1 <- 1*R_1 (length 1) computes f = 0 cleanly; ceil(log 1) = 0; D(0) = 1 without constants")

# ---------- Part C ----------
V = 3
NV = 1 << V
FULL = (1 << NV) - 1
def var(i):
    return sum(1 << x for x in range(NV) if (x >> i) & 1)
VARS = [var(i) for i in range(V)]
lits = set(VARS) | {FULL ^ v for v in VARS}


def closure(with_sel):
    depth = {f: 0 for f in lits}
    level = set(lits)
    d = 0
    while len(depth) < (1 << NV):
        d += 1
        cur = list(level)
        new = set(level)
        for a in cur:
            for b in cur:
                new.add(a & b)
                new.add(a | b)
                if with_sel:
                    for v in VARS:
                        new.add(((FULL ^ v) & a) | (v & b))
        for f in new:
            if f not in depth:
                depth[f] = d
        level = new
    return depth

D = closure(False)
Ds = closure(True)
ok = True
gaps = {}
for f in range(1 << NV):
    if not (Ds[f] <= D[f] <= Ds[f] + math.ceil(math.log2(Ds[f] + 1))):
        ok = False
    gaps[(D[f], Ds[f])] = gaps.get((D[f], Ds[f]), 0) + 1
print("(C) 3 variables: Dsel <= D <= Dsel + ceil(log(Dsel+1)) for all 256 functions:", ok)
print("(C) number of functions by (D, Dsel):", dict(sorted(gaps.items())))
assert ok
# parity and majority
par = sum(1 << x for x in range(NV) if bin(x).count('1') % 2)
maj = sum(1 << x for x in range(NV) if bin(x).count('1') >= 2)
print(f"(C) parity_3: D={D[par]} Dsel={Ds[par]}; maj_3: D={D[maj]} Dsel={Ds[maj]}")
and3 = 1 << (NV - 1)
xor12 = VARS[0] ^ VARS[1]
print(f"(C) and_3: D={D[and3]} Dsel={Ds[and3]}; z1 xor z2: D={D[xor12]} Dsel={Ds[xor12]}")
print("(C) functions with D = 4 and their Dsel:", sorted(set(Ds[f] for f in range(1 << NV) if D[f] == 4)))
print("done")
