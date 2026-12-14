"""Audit of K-27 (auditor run 361, 14 Dec 2026). Independent small cases.
Usage: python3 -I checks/audit_K-27_small.py ATAB TABLE4
  ATAB   text table of checks/audit_K-27_tables4.c (f D L C1 per line)
  TABLE4 binary table of the builder's checks/K-27_closure4.c (compared, not used)
Sizes are printed before each part. No table grows beyond 2^16 entries per case.
"""
import sys, itertools, math, random

random.seed(361)
D = [0] * 65536; L = [0] * 65536; C = [0] * 65536
for line in open(sys.argv[1]):
    f, d, l, c = map(int, line.split()); D[f] = d; L[f] = l; C[f] = c
data = open(sys.argv[2], 'rb').read()
mism = sum(1 for f in range(65536) if (data[8*f], data[8*f+1], data[8*f+2]) != (D[f], L[f], C[f]))
print(f"== tables: functions where the builder's (D,L,C1) differ from the auditor's: {mism} of 65536")
clog = lambda x: (x - 1).bit_length() if x > 1 else 0
fails = 0

def tt4(fn):   # truth table on 4 variables of fn(x), x in 0..15
    return sum((fn(x) & 1) << x for x in range(16))

def depends_all(t, k):
    return all(any(((t >> x) & 1) != ((t >> (x ^ (1 << i))) & 1) for x in range(1 << k)) for i in range(k))

def allf(k, mode):
    out = []
    for t in range(1 << (1 << k)):
        if mode == 'all' and not depends_all(t, k): continue
        if mode == 'nonconst' and t in (0, (1 << (1 << k)) - 1): continue
        out.append(t)
    return out

def emb(t, k):   # function of the first k of 4 variables
    return tt4(lambda x: (t >> (x & ((1 << k) - 1))) & 1)

# spot values
x0 = lambda x: x & 1
spot = {'xor2': tt4(lambda x: (x ^ (x >> 1)) & 1), 'xor3': tt4(lambda x: bin(x & 7).count('1') & 1),
        'xor4': tt4(lambda x: bin(x).count('1') & 1), 'maj3': tt4(lambda x: int(bin(x & 7).count('1') >= 2)),
        'T2^4': tt4(lambda x: int(bin(x).count('1') >= 2)), 'and4': tt4(lambda x: int(x == 15))}
for k, t in spot.items(): print(f"  {k}: D={D[t]} L={L[t]} C1={C[t]}")

# N48.2 (b): D(f) <= clog C1 + clog m, equality counts
print("== Prop 3.3 (b): all f depending on all m inputs, m=1..4")
for m in (1, 2, 3, 4):
    fs = allf(m, 'all'); v = e = 0
    for t in fs:
        T = emb(t, m); r = clog(C[T]) + clog(m)
        v += D[T] > r; e += D[T] == r
    print(f"  m={m}: {len(fs)} functions, violations {v}, equality {e}"); fails += v

# N47.3 for m=n=2
print("== Prop 4.3 (c): m=n=2, 100 pairs")
f2 = allf(2, 'all'); v = e = 0
for tf in f2:
    for tg in f2:
        g = lambda z: (tg >> z) & 1
        T = tt4(lambda x: (tf >> (g(x & 3) | (g(x >> 2) << 1))) & 1)
        b = max(2 * L[emb(tg, 2)], 2 * L[emb(tf, 2)])
        v += L[T] < b; e += L[T] == b
print(f"  violations {v}, equality {e}"); fails += v

# Prop 3.2, not tested by the builder: every non-constant f on m bits, non-constant g on n
# bits, 1 <= t <= m, t*n + (m-t) <= 4.  X_i = variables i*n..i*n+n-1 (i<t), y after them.
print("== Prop 3.2: D(F) <= t + clog(t+1) + max(D(g), max_c D(f_c)), all shapes with t*n+m-t <= 4")
tot = v = e = 0; sub = sube = 0   # sub: the subset of G1-excluder part B (f, g depend on all inputs, at most 3 variables)
for m in (1, 2, 3, 4):
    fsm = allf(m, 'nonconst')
    for t in range(1, m + 1):
        for n in range(1, 5):
            if t * n + (m - t) > 4: continue
            gs = allf(n, 'nonconst'); ny = m - t
            cases = len(fsm) * len(gs)
            for tf in fsm:
                # D(f_c) for each c: f_c(y) = f(c, y), c = first t bits
                dfc = 0
                for c in range(1 << t):
                    fc = sum(((tf >> (c | (y << t))) & 1) << y for y in range(1 << ny))
                    if fc in (0, (1 << (1 << ny)) - 1): continue
                    dfc = max(dfc, D[emb(fc, ny)])
                for tg in gs:
                    def F(x):
                        a = 0
                        for i in range(t): a |= ((tg >> ((x >> (i * n)) & ((1 << n) - 1))) & 1) << i
                        y = (x >> (t * n)) & ((1 << ny) - 1)
                        return (tf >> (a | (y << t))) & 1
                    T = tt4(F)
                    bound = t + clog(t + 1) + max(D[emb(tg, n)], dfc)
                    tot += 1; v += D[T] > bound; e += D[T] == bound
                    if t * n + m - t <= 3 and depends_all(tf, m) and depends_all(tg, n):
                        sub += 1; sube += D[T] == bound
print(f"  {tot} cases (m,t,n) x f x g; violations {v}; equality {e}"); fails += v
print(f"  of these, f and g depending on all inputs and at most 3 variables: {sub} cases, equality {sube}")

# N49.2: kernels
print("== Lemma 2.2: kernels for c=1,2,3 (2, 24, 40320 permutations)")
def kern(p, c):
    q = [0] * len(p)
    for a, b in enumerate(p): q[b] = a
    return tuple(p[q[u] ^ q[w]] for u in range(1 << c) for w in range(1 << c))
for c in (1, 2, 3):
    cnt = {}
    for p in itertools.permutations(range(1 << c)):
        k = kern(p, c); cnt[k] = cnt.get(k, 0) + 1
    gl = 1
    for i in range(c): gl *= (1 << c) - (1 << i)
    sizes = set(cnt.values())
    print(f"  c={c}: kernels {len(cnt)}, fibre sizes {sizes}, |GL|={gl}, 2^c!/|GL|={math.factorial(1 << c) // gl}")
    fails += (len(cnt) != math.factorial(1 << c) // gl) + (sizes != {gl})
# "pi = A o rho does not keep the kernel in general": c=3, count rho, A with H_{A rho} = H_rho
c = 3; N = 8
GL = []
for cols in itertools.product(range(1, N), repeat=3):
    A = [0] * N
    for x in range(N):
        for i in range(3):
            if x >> i & 1: A[x] ^= cols[i]
    if len(set(A)) == N: GL.append(A)
keep = tot = 0
for _ in range(300):
    rho = list(range(N)); random.shuffle(rho); A = random.choice(GL)
    tot += 1; keep += kern([A[rho[x]] for x in range(N)], c) == kern(rho, c)
print(f"  c=3: |GL| found {len(GL)}; A o rho keeps the kernel in {keep} of {tot} random (rho, A)")

# N48.4: the protocol with real encodings, both accountings
print("== Prop 3.1: protocol with Bob's first message encoded; costs with and without promise")
def run(X, Y, m, n, promise):
    rows = lambda Z: [(Z >> (n * i)) & ((1 << n) - 1) for i in range(m)]
    RX, RY = rows(X), rows(Y)
    SA = 0; SB = 0
    for r in RX: SA ^= r
    for r in RY: SB ^= r
    bits = n
    if SA == SB:
        return None, bits + (0 if promise else clog(n + 1))
    j = min(i for i in range(n) if (SA ^ SB) >> i & 1)
    bits += clog(n) if promise else clog(n + 1)
    I = list(range(m))
    while len(I) > 1:
        h = (len(I) + 1) // 2; I1, I2 = I[:h], I[h:]
        pa = sum(RX[i] >> j & 1 for i in I1) & 1; pb = sum(RY[i] >> j & 1 for i in I1) & 1
        bits += 2
        I = I1 if pa != pb else I2
    return (I[0], j), bits
for m, n in [(2, 2), (2, 3), (3, 2), (3, 3), (4, 2), (2, 4)]:
    mp = mnp = 0; wrong = 0
    for X in range(1 << (m * n)):
        for Y in range(1 << (m * n)):
            a, b1 = run(X, Y, m, n, True); _, b2 = run(X, Y, m, n, False)
            if a is not None:
                mp = max(mp, b1)
                i, j = a
                wrong += ((X >> (n * i + j)) & 1) == ((Y >> (n * i + j)) & 1)
            mnp = max(mnp, b2)
    print(f"  (m,n)=({m},{n}): wrong {wrong}; max on promise {mp} (claim {n + clog(n) + 2 * clog(m)}); "
          f"max without promise {mnp} (claim {n + clog(n + 1) + 2 * clog(m)})")
    fails += wrong + (mp != n + clog(n) + 2 * clog(m)) + (mnp != n + clog(n + 1) + 2 * clog(m))

# Prop 4.1 (c): random rectangles inside H, m=n=2, f,g depending on all inputs
print("== Prop 4.1 (c): m=n=2, all 100 (f,g), 40 random rectangles inside H each")
bad = rects = 0
for tf in f2:
    for tg in f2:
        g = lambda z: (tg >> z) & 1
        val = lambda Z: (tf >> (g(Z & 3) | (g(Z >> 2) << 1))) & 1
        ones = [Z for Z in range(16) if val(Z)]; zeros = [Z for Z in range(16) if not val(Z)]
        def inH(X, Y):
            for i in range(2):
                xi = (X >> 2 * i) & 3; yi = (Y >> 2 * i) & 3
                if xi != yi and g(xi) == g(yi): return False
            return True
        for _ in range(40):
            XS = random.sample(ones, random.randint(1, len(ones)))
            cand = [Y for Y in zeros if all(inH(X, Y) for X in XS)]
            if not cand: continue
            YS = random.sample(cand, random.randint(1, len(cand)))
            rects += 1
            VA = [{g((X >> 2 * i) & 3) for X in XS} for i in range(2)]
            VB = [{g((Y >> 2 * i) & 3) for Y in YS} for i in range(2)]
            if any(not (VA[i] & VB[i]) for i in range(2)):
                continue          # case 1: KW_g on that row, correct by Lemma 0c
            # case 2: for each row and each common value v, one string z
            z = {}
            for i in range(2):
                for v in VA[i] & VB[i]:
                    s = {(X >> 2 * i) & 3 for X in XS if g((X >> 2 * i) & 3) == v} | \
                        {(Y >> 2 * i) & 3 for Y in YS if g((Y >> 2 * i) & 3) == v}
                    if len(s) != 1: bad += 1
                    z[(i, v)] = min(s)
            vi = [min(VA[i] & VB[i]) for i in range(2)]
            for X in XS:
                for Y in YS:
                    for i in range(2):
                        xi = (X >> 2 * i) & 3; yi = (Y >> 2 * i) & 3
                        if g(xi) == g(yi): continue     # KW_f may return any row that differs
                        zi = z[(i, vi[i])]
                        holder, other = (xi, yi) if g(xi) == vi[i] else (yi, xi)
                        if holder != zi: bad += 1
                        js = [j for j in range(2) if (other >> j & 1) != (zi >> j & 1)]
                        if not js or (xi >> js[0] & 1) == (yi >> js[0] & 1): bad += 1
print(f"  rectangles {rects}; failures {bad}"); fails += bad

# Prop 2.4: numbers
print("== Prop 2.4: algebra and asymptotics")
le = math.log2(math.e)
for c in (2, 3, 4, 8, 16, 32, 64, 256):
    eps = 1 / c
    d = c - math.log2(math.log2(32 * c)) + math.log2(1 - eps) + math.log2(1 - le / c)
    lhs = c * 2 ** d * math.log2(32 * c) + c * c - (c - le) * 2 ** c
    rhs = c * c - eps * (c - le) * 2 ** c
    approx = c - math.log2(math.log2(c)) - math.log2(1 + 5 / math.log2(c)) if c > 1 else float('nan')
    lf = math.lgamma(2 ** c + 1) / math.log(2) if c <= 32 else float('nan')
    print(f"  c={c}: d_1/c={d:.4f}; c-loglog c-log(1+5/log c)={approx:.4f}; diff*c={(approx - d) * c:.3f}; "
          f"exponent identity rel.err={abs(lhs - rhs) / max(1, abs(rhs)):.1e}; "
          f"log(2^c!)-(c-log e)2^c={lf - (c - le) * 2 ** c if c <= 32 else float('nan'):.3f}")
print("TOTAL FAILURES:", fails)
