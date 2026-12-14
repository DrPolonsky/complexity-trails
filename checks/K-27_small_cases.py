"""K-27, builder run 340, 14 Dec 2026. Small cases for N47 to N49.
Usage: python3 checks/K-27_small_cases.py TABLE4   (TABLE4 written by checks/K-27_closure4.c)
Sizes, stated before each part, are printed in the log.
Memory: every table is at most 2^18 entries or 65536 records; no table grows.
"""
import sys, itertools, random, math

random.seed(340)
data = open(sys.argv[1], 'rb').read()
D4 = [data[8 * f] for f in range(65536)]
L4 = [data[8 * f + 1] for f in range(65536)]
C4 = [data[8 * f + 2] for f in range(65536)]
clog = lambda x: (x - 1).bit_length() if x > 1 else 0   # ceil(log2 x), with clog(1)=0


def embed(fn, k):
    """truth table on 4 variables of a function of the first k variables"""
    return sum(fn(x & ((1 << k) - 1)) << x for x in range(16))


def depends_all(fn, k):
    return all(any(fn(x) != fn(x ^ (1 << i)) for x in range(1 << k)) for i in range(k))


def funcs(k):
    out = []
    for t in range(1 << (1 << k)):
        fn = (lambda t: (lambda x: (t >> x) & 1))(t)
        if depends_all(fn, k):
            out.append((t, fn))
    return out

fail = 0

# ---------------- N49, claim 2: when do two permutations give the same kernel -------------
print("== N49.2: kernels H_pi(u,v) = pi(pi^-1(u) xor pi^-1(v)) ==")
def kernel(p, c):
    q = [0] * (1 << c)
    for a, b in enumerate(p): q[b] = a
    return tuple(p[q[u] ^ q[v]] for u in range(1 << c) for v in range(1 << c))

def is_additive(al, c):
    return all(al[a ^ b] == al[a] ^ al[b] for a in range(1 << c) for b in range(1 << c))

def gl_order(c):
    r = 1
    for i in range(c): r *= (1 << c) - (1 << i)
    return r

for c in (1, 2, 3):
    N = 1 << c
    print(f"c={c}: {math.factorial(N)} permutations, |GL(c,2)|={gl_order(c)}")
    classes = {}
    for p in itertools.permutations(range(N)):
        classes.setdefault(kernel(p, c), []).append(p)
    ok = True
    for H, ps in classes.items():
        p0 = ps[0]; q0 = [0] * N
        for a, b in enumerate(p0): q0[b] = a
        for p in ps:                       # alpha = p0^{-1} o p must be additive
            al = [q0[p[a]] for a in range(N)]
            if not is_additive(al, c): ok = False
        if len(ps) != gl_order(c): ok = False
    expect = math.factorial(N) // gl_order(c)
    print(f"  distinct kernels {len(classes)}, expected 2^c!/|GL| = {expect}; every class is p0 o GL: {ok}")
    if len(classes) != expect or not ok: fail += 1

c = 4; N = 16; agree = differ = 0; bad = 0
print("c=4: 200 random pi; for each a random invertible linear A, a random translation t != 0, a random permutation s")
for _ in range(200):
    p = list(range(N)); random.shuffle(p)
    while True:
        cols = [random.randrange(N) for _ in range(4)]
        A = [0] * N
        for x in range(N):
            for i in range(4):
                if (x >> i) & 1: A[x] ^= cols[i]
        if len(set(A)) == N: break
    t = random.randrange(1, N)
    s = list(range(N)); random.shuffle(s)
    H = kernel(p, c)
    if kernel([p[A[x]] for x in range(N)], c) != H: bad += 1
    if kernel([p[x ^ t] for x in range(N)], c) == H: bad += 1
    if (kernel([p[s[x]] for x in range(N)], c) == H) != is_additive(s, c): bad += 1
print(f"  violations of 'H_pi = H_rho iff pi^-1 rho is linear': {bad}")
fail += bad

# ---------------- N49, claim 2: depth of H for c = 2 (outputs are functions of 4 bits) -----
print("== N49: exact D(H) and L(H) for c=2 (u = x0 + 2 x1, v = x2 + 2 x3) ==")
seen = {}
for p in itertools.permutations(range(4)):
    H = kernel(p, 2)
    if H in seen: continue
    bits = []
    for l in range(2):
        tt = sum(((H[(x & 3) * 4 + (x >> 2)] >> l) & 1) << x for x in range(16))
        bits.append((D4[tt], L4[tt]))
    seen[H] = bits
    print(f"  pi={p}: output bits (D,L) = {bits}; D(H) = {max(b[0] for b in bits)}")

# ---------------- N49, claim 1: the identity and the formula, built and checked -----------
print("== N49.1: formula for H^k built as in the note, checked on all inputs ==")
class F:
    __slots__ = ('op', 'a', 'b', 'v', 'neg', 'd', 'tt')

def lit(v, neg):
    n = F(); n.op = 'l'; n.v = v; n.neg = neg; n.d = 0; n.tt = None; return n

def gate(op, a, b):
    n = F(); n.op = op; n.a = a; n.b = b; n.d = 1 + max(a.d, b.d); n.tt = None; return n

def neg(x, memo):
    if id(x) in memo: return memo[id(x)]
    r = lit(x.v, not x.neg) if x.op == 'l' else gate('or' if x.op == 'and' else 'and', neg(x.a, memo), neg(x.b, memo))
    memo[id(x)] = r; return r

def balanced(op, xs):
    while len(xs) > 1:
        xs = [gate(op, xs[i], xs[i + 1]) if i + 1 < len(xs) else xs[i] for i in range(0, len(xs), 2)]
    return xs[0]

def func_formula(phi, k, P, NP):
    """formula for phi (list of 2^k bits) over inputs with formulas P[j], NP[j] = not P[j]"""
    ones = [x for x in range(1 << k) if phi[x]]
    if len(ones) <= (1 << k) // 2:
        return balanced('or', [balanced('and', [P[j] if (x >> j) & 1 else NP[j] for j in range(k)]) for x in ones])
    zeros = [x for x in range(1 << k) if not phi[x]]
    return balanced('and', [balanced('or', [NP[j] if (x >> j) & 1 else P[j] for j in range(k)]) for x in zeros])

def evaluate(x, masks, full):
    if x.tt is not None: return x.tt
    if x.op == 'l': r = (full ^ masks[x.v]) if x.neg else masks[x.v]
    elif x.op == 'and': r = evaluate(x.a, masks, full) & evaluate(x.b, masks, full)
    else: r = evaluate(x.a, masks, full) | evaluate(x.b, masks, full)
    x.tt = r; return r

def build(p, c, k):
    N = 1 << c; q = [0] * N
    for a, b in enumerate(p): q[b] = a
    nb = 1 << k; nv = c * nb; memo = {}
    S = []                                      # S[j] = (P, NP): bit j of pi^-1(x_i), i = 1..nb
    pairs = [[None] * c for _ in range(nb)]
    for i in range(nb):
        P = [lit(c * i + j, False) for j in range(c)]; NP = [lit(c * i + j, True) for j in range(c)]
        for j in range(c):
            phi = [(q[x] >> j) & 1 for x in range(N)]
            f = func_formula(phi, c, P, NP); pairs[i][j] = (f, neg(f, memo))
    sig = []
    for j in range(c):
        cur = [pairs[i][j] for i in range(nb)]
        while len(cur) > 1:
            nxt = []
            for i in range(0, len(cur), 2):
                (a, na), (b, nbf) = cur[i], cur[i + 1]
                nxt.append((gate('or', gate('and', a, nbf), gate('and', na, b)),
                            gate('or', gate('and', a, b), gate('and', na, nbf))))
            cur = nxt
        sig.append(cur[0])
    outs = []
    for l in range(c):
        phi = [(p[x] >> l) & 1 for x in range(N)]
        outs.append(func_formula(phi, c, [s[0] for s in sig], [s[1] for s in sig]))
    return outs, nv

def reference(p, c, k, nv):
    N = 1 << c; q = [0] * N
    for a, b in enumerate(p): q[b] = a
    tts = [0] * c
    for x in range(1 << nv):
        blocks = [(x >> (c * i)) & (N - 1) for i in range(1 << k)]
        while len(blocks) > 1:                 # H applied level by level, as the tree
            blocks = [p[q[blocks[i]] ^ q[blocks[i + 1]]] for i in range(0, len(blocks), 2)]
        for l in range(c):
            if (blocks[0] >> l) & 1: tts[l] |= 1 << x
    return tts

for c, k, npi in [(1, 1, 2), (1, 2, 2), (1, 3, 2), (1, 4, 2), (2, 1, 24), (2, 2, 24), (2, 3, 3), (3, 1, 5), (3, 2, 3)]:
    worst = 0; okall = True
    perms = list(itertools.permutations(range(1 << c)))
    random.shuffle(perms)
    for p in perms[:npi]:
        outs, nv = build(list(p), c, k)
        full = (1 << (1 << nv)) - 1
        masks = [sum(1 << x for x in range(1 << nv) if (x >> v) & 1) for v in range(nv)]
        got = [evaluate(o, masks, full) for o in outs]
        if got != reference(list(p), c, k, nv): okall = False
        worst = max(worst, max(o.d for o in outs))
    bound = 2 * c - 2 + 2 * clog(c) + 2 * k
    print(f"  c={c} k={k}: {npi} permutations, {c * (1 << k)} input bits; correct on all inputs: {okall}; "
          f"largest depth {worst}; bound 2c-2+2ceil(log c)+2k = {bound}; seed's bound {2 * c + 2 * clog(c) + 2 * k}")
    if not okall or worst > bound: fail += 1

# ---------------- N48, claim 4: the protocol by the sum mod 2 of the rows -----------------
print("== N48.4: protocol by the sum of rows, all pairs of matrices ==")
def protocol(X, Y, m, n):
    rowmask = (1 << n) - 1
    SA = 0; SB = 0
    for i in range(m): SA ^= (X >> (n * i)) & rowmask; SB ^= (Y >> (n * i)) & rowmask
    bits = n
    diff = SA ^ SB
    if diff == 0: return None, bits
    j = (diff & -diff).bit_length() - 1; bits += clog(n)
    lo, hi = 0, m                               # parity of column j differs on rows lo..hi-1
    while hi - lo > 1:
        mid = lo + (hi - lo + 1) // 2
        pa = sum((X >> (n * i + j)) & 1 for i in range(lo, mid)) & 1
        pb = sum((Y >> (n * i + j)) & 1 for i in range(lo, mid)) & 1
        bits += 2
        if pa != pb: hi = mid
        else: lo = mid
    return (lo, j), bits

for m, n in [(2, 2), (2, 3), (3, 2), (3, 3), (4, 2), (2, 4)]:
    tot = 1 << (2 * m * n); good = 0; none_ok = 0; maxbits = 0; wrong = 0
    for X in range(1 << (m * n)):
        for Y in range(1 << (m * n)):
            ans, bits = protocol(X, Y, m, n)
            maxbits = max(maxbits, bits)
            if ans is None: none_ok += 1; continue
            i, j = ans
            if ((X >> (n * i + j)) & 1) != ((Y >> (n * i + j)) & 1): good += 1
            else: wrong += 1
    bound = n + clog(n) + 2 * clog(m)
    print(f"  (m,n)=({m},{n}): {tot} pairs; answered {good}, wrong {wrong}, no odd column {none_ok}; "
          f"max bits {maxbits}, bound n+ceil(log n)+2 ceil(log m) = {bound}")
    if wrong or maxbits > bound: fail += 1

print("  strong composition: pairs with no mute row and an odd column; is the answer in a live row")
for m, n in [(2, 2), (3, 2), (2, 3)]:
    gs = funcs(n); badl = 0; cnt = 0
    for t, g in gs:
        for X in range(1 << (m * n)):
            a = [g((X >> (n * i)) & ((1 << n) - 1)) for i in range(m)]
            for Y in range(1 << (m * n)):
                rows_ok = True
                for i in range(m):
                    xi = (X >> (n * i)) & ((1 << n) - 1); yi = (Y >> (n * i)) & ((1 << n) - 1)
                    if xi != yi and a[i] == g(yi): rows_ok = False; break
                if not rows_ok: continue
                ans, _ = protocol(X, Y, m, n)
                if ans is None: continue
                cnt += 1
                i = ans[0]
                if a[i] == g((Y >> (n * i)) & ((1 << n) - 1)): badl += 1
    print(f"  (m,n)=({m},{n}), all {len(gs)} g depending on all inputs: {cnt} pairs; answers in a non-live row: {badl}")
    fail += badl

# ---------------- N48, claim 2: D(f) <= ceil(log C1(f)) + ceil(log m) ---------------------
print("== N48.2: D(f) <= ceil(log2 C1(f)) + ceil(log2 m), all f depending on all m inputs ==")
for m in (1, 2, 3, 4):
    fs = funcs(m); worst = None; viol = 0; tight = 0
    for t, fn in fs:
        T = embed(fn, m)
        lhs = D4[T]; rhs = clog(C4[T]) + clog(m)
        if lhs > rhs: viol += 1
        if lhs == rhs: tight += 1
    print(f"  m={m}: {len(fs)} functions; violations {viol}; cases with equality {tight}")
    fail += viol

# ---------------- N47, claim 3: L(f o g) >= max(m L(g), n L(f)), m = n = 2 ----------------
print("== N47.3: L(f o g) >= max(m L(g), n L(f)) for m = n = 2 (row i = variables 2i, 2i+1) ==")
f2 = funcs(2); viol = 0; eq = 0
for tf, f in f2:
    for tg, g in f2:
        T = sum(f(g(x & 3) | (g(x >> 2) << 1)) << x for x in range(16))
        lf = L4[embed(f, 2)]; lg = L4[embed(g, 2)]
        if L4[T] < max(2 * lg, 2 * lf): viol += 1
        if L4[T] == max(2 * lg, 2 * lf): eq += 1
print(f"  {len(f2) ** 2} pairs (f,g); violations {viol}; equality in {eq}")
fail += viol

print("TOTAL FAILURES:", fail)
