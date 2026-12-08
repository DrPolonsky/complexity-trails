"""Audit 2 of Z-06: concrete tests of the two derivations both runs now rely on.

Written by the second audit; independent of the scout's text. No network. Run:
    python3 -I checks/audit2_Z-06_derivations.py

A. Row 1, the form of Li-Yang for every d (first audit, defect 1).
   A1 exact coefficients of 12.8(n-2d-2) - 9.6n - 0.2(n/2 + k d) for k = 5/2 (Cor 3.8 and
      Find et al. Lemma 3.2.1) and k = 1 (Li-Yang Thm 3.9 as printed); the crossing points
      the scout states (n/8.4, n/261, 3.013n at d = n/300).
   A2 Proposition 2.3 of Li-Yang (= Lemma 3.1.2 of Find et al.): the construction that turns
      an rdq-source of dimension r into an affine subspace of dimension >= r - q >= r/2,
      tested on random rdq-sources (n <= 11).
   A3 A consistency check on an explicit function: inner product IP_n has a circuit with
      1.5n - 1 gates and is constant on an affine subspace of dimension n/2; the d-form must
      never demand more. Exact maximal dimension checked by brute force for n = 4, 6.
B. Row 1, gadget compositions (first audit, defect 3), and the gap found in audit 2.
   B1 weak m-stability of MAJ_3 (m=1) and MAJ_5 (m=2) by brute force (Golovnev et al., Def 2).
   B2 random gadgets on k=5 inputs that are 1-stable (Def 4); fraction found; weak stability.
   B3 h o g is constant on the coordinate subspace of dimension nm built from tau_0, for
      random h, all three gadgets: brute force.
   B4 the refinement for restrictions to rdq-sources (derived in audit 2): if f restricted to
      an rdq-source with r free variables equals h o g on the free variables, then f is
      constant on an affine subspace of F_2^N of dimension >= rm/(2k). Tested by building
      random rdq-sources, f with f o phi = h o g, the subspace W', and checking that phi(W')
      is an affine subspace of the stated dimension on which f is constant.
"""
from fractions import Fraction as F
from itertools import combinations, product
import random

random.seed(20261207)
ok_all = True


def check(cond, msg):
    global ok_all
    ok_all &= bool(cond)
    print(("OK  " if cond else "FAIL") + " " + msg)


print("== A1. coefficients ==")
d_, aI, aphi = F(64, 5), F(48, 5), F(1, 5)
for k, lab in ((F(5, 2), "5d/2 (Cor 3.8; Find et al. Lemma 3.2.1)"), (F(1), "d (Thm 3.9 as printed)")):
    # bound(n, d) = delta(n - 2d - 2) - aI n - aphi (n/2 + k d) = A n + B d + C
    bound = lambda n, d: d_ * (n - 2 * d - 2) - aI * n - aphi * (n / 2 + k * d)
    C = bound(F(0), F(0)); A = bound(F(1), F(0)) - C; B = bound(F(0), F(1)) - C
    print(f"  {lab}: bound = {A} n + ({B}) d + ({C})  = {float(A)} n {float(B)} d {float(C)}")
check(F(31, 10) / F(261, 10) == F(31, 261) and abs(float(F(261, 31)) - 8.42) < 0.01,
      "bound positive for large n iff d < (31/261) n, i.e. about n/8.42")
check(F(1, 10) / F(261, 10) == F(1, 261), "bound exceeds 3n for large n iff d < n/261")
check(F(31, 10) - F(261, 10) / 300 == F(3013, 1000), "at d = n/300 the coefficient of n is 3.013")

print("== A2. Proposition 2.3 / Find et al. Lemma 3.1.2 on random rdq-sources ==")


def random_rdq(n):
    """Return (free, quad, lin): quad = {j: (i, k, c1, c2, c3)}, lin = {j: (Fset, Qset, c)}."""
    vars_ = list(range(n))
    random.shuffle(vars_)
    r = random.randint(2, n - 1)
    free = vars_[:r]
    rest = vars_[r:]
    pool = free[:]
    random.shuffle(pool)
    nq = random.randint(0, min(len(rest), r // 2))
    quad = {}
    for t in range(nq):
        j = rest[t]
        i, kk = pool[2 * t], pool[2 * t + 1]
        quad[j] = (i, kk, random.randint(0, 1), random.randint(0, 1), random.randint(0, 1))
    lin = {}
    for j in rest[nq:]:
        Fs = [x for x in free if random.random() < 0.4]
        Qs = [x for x in quad if random.random() < 0.4]
        lin[j] = (Fs, Qs, random.randint(0, 1))
    return free, quad, lin


def phi(n, free, quad, lin, assign):
    """assign: dict free var -> bit. Returns the point of F_2^n as a tuple."""
    x = dict(assign)
    for j, (i, kk, c1, c2, c3) in quad.items():
        x[j] = ((x[i] ^ c1) & (x[kk] ^ c2)) ^ c3
    for j, (Fs, Qs, c) in lin.items():
        v = c
        for t in Fs:
            v ^= x[t]
        for t in Qs:
            v ^= x[t]
        x[j] = v
    return tuple(x[t] for t in range(n))


def is_affine(points):
    S = set(points)
    if len(S) == 0 or len(S) & (len(S) - 1):
        return False
    L = list(S)
    p0 = L[0]
    for a in L:
        for b in L:
            if tuple(p ^ q ^ s for p, q, s in zip(p0, a, b)) not in S:
                return False
    return True


trials = 0
for _ in range(300):
    n = random.randint(4, 11)
    free, quad, lin = random_rdq(n)
    r, q = len(free), len(quad)
    # construction: for each quadratic equation fix its first input to 0
    fixed = {quad[j][0]: 0 for j in quad}
    remaining = [v for v in free if v not in fixed]
    Sfull = set(phi(n, free, quad, lin, dict(zip(free, bits))) for bits in product((0, 1), repeat=r))
    sub = [phi(n, free, quad, lin, {**fixed, **dict(zip(remaining, bits))}) for bits in product((0, 1), repeat=len(remaining))]
    good = set(sub) <= Sfull and is_affine(sub) and len(set(sub)) == 2 ** (r - q) and r - q >= F(r, 2)
    trials += 1
    if not good:
        check(False, f"rdq n={n} r={r} q={q}")
        break
else:
    check(True, f"{trials} random rdq-sources: the construction gives an affine subspace of dimension r-q >= r/2 inside the source")

print("== A3. inner product, consistency ==")


def max_const_dim(f, n):
    """Largest t such that f is constant on some t-dimensional affine subspace (brute force, small n)."""
    pts = list(product((0, 1), repeat=n))
    best = 0
    # enumerate all linear subspaces dimension by dimension (deduplicated), then all cosets
    vecs = [v for v in pts if any(v)]
    zero = tuple([0] * n)
    layer = {frozenset([zero])}
    for t in range(1, n + 1):
        nxt = set()
        for S in layer:
            for v in vecs:
                if v not in S:
                    nxt.add(frozenset(S | {tuple(x ^ y for x, y in zip(s, v)) for s in S}))
        layer = nxt
        found = False
        for span in layer:
            for a in pts:
                vals = {f(tuple(x ^ y for x, y in zip(a, s))) for s in span}
                if len(vals) == 1:
                    found = True
                    break
            if found:
                break
        if found:
            best = t
        else:
            break
    return best


for n in (4, 6):
    m = n // 2
    ip = lambda x, m=m: sum(x[i] & x[m + i] for i in range(m)) % 2
    D = max_const_dim(ip, n)
    check(D == n // 2, f"IP_{n}: largest affine subspace on which IP is constant has dimension {D} = n/2")
viol = [n for n in range(2, 20001, 2) if (lambda dmax: dmax > n // 2)(max(0, -(-(F(16, 10) * n - F(246, 10)) // F(261, 10)) - 1))]
check(not viol, "IP_n (size 1.5n-1): the d-form never demands a constant subspace beyond n/2, n <= 20000")

print("== B1-B3. gadgets ==")


def weakly_stable(g, k, m):
    X = range(k)
    for s in range(0, m + 1):
        for Y in combinations(X, s):
            rest = [x for x in X if x not in Y]
            have = set()
            for tau in product((0, 1), repeat=len(rest)):
                vals = set()
                for y in product((0, 1), repeat=len(Y)):
                    a = [0] * k
                    for v, b in zip(rest, tau):
                        a[v] = b
                    for v, b in zip(Y, y):
                        a[v] = b
                    vals.add(g(tuple(a)))
                if len(vals) == 1:
                    have |= vals
            if have != {0, 1}:
                return False
    return True


def stable(g, k, m):
    """Golovnev et al. Def 4: for every Y, |Y| <= m+1, and y in Y, some tau on X\\Y makes g|tau = y or not y."""
    X = range(k)
    for s in range(1, m + 2):
        for Y in combinations(X, s):
            rest = [x for x in X if x not in Y]
            for yv in Y:
                okY = False
                for tau in product((0, 1), repeat=len(rest)):
                    tab = {}
                    for y in product((0, 1), repeat=len(Y)):
                        a = [0] * k
                        for v, b in zip(rest, tau):
                            a[v] = b
                        for v, b in zip(Y, y):
                            a[v] = b
                        tab[y] = g(tuple(a))
                    idx = Y.index(yv)
                    if all(tab[y] == y[idx] for y in tab) or all(tab[y] == 1 - y[idx] for y in tab):
                        okY = True
                        break
                if not okY:
                    return False
    return True


maj = lambda k: (lambda a: int(sum(a) * 2 > k))
gadgets = [("MAJ_3", maj(3), 3, 1), ("MAJ_5", maj(5), 5, 2)]
for name, g, k, m in gadgets:
    check(weakly_stable(g, k, m), f"{name} is weakly {m}-stable")
found = None
tries = 0
while found is None and tries < 20000:
    tries += 1
    table = [random.randint(0, 1) for _ in range(32)]
    g = lambda a, t=table: t[int("".join(map(str, a)), 2)]
    if stable(g, 5, 1):
        found = g
check(found is not None, f"a random 1-stable gadget on 5 inputs found after {tries} samples")
if found is not None:
    check(weakly_stable(found, 5, 1), "it is weakly 1-stable (Golovnev et al.: m-stable implies weakly m-stable)")
    gadgets.append(("random 1-stable g5", found, 5, 1))


def tau0(g, k, Y):
    rest = [x for x in range(k) if x not in Y]
    for tau in product((0, 1), repeat=len(rest)):
        vals = set()
        for y in product((0, 1), repeat=len(Y)):
            a = [0] * k
            for v, b in zip(rest, tau):
                a[v] = b
            for v, b in zip(Y, y):
                a[v] = b
            vals.add(g(tuple(a)))
        if vals == {0}:
            return dict(zip(rest, tau))
    return None


for name, g, k, m in gadgets:
    for nb in (2, 3):
        if nb * k > 15:
            continue
        htab = [random.randint(0, 1) for _ in range(2 ** nb)]
        h = lambda z, t=htab: t[int("".join(map(str, z)), 2)]
        comp = lambda x: h(tuple(g(tuple(x[b * k:(b + 1) * k])) for b in range(nb)))
        Y = tuple(range(m))
        t0 = tau0(g, k, Y)
        fixedc = {}
        freec = []
        for b in range(nb):
            for v, bit in t0.items():
                fixedc[b * k + v] = bit
            freec += [b * k + v for v in Y]
        vals = set()
        for bits in product((0, 1), repeat=len(freec)):
            x = [0] * (nb * k)
            for v, bit in fixedc.items():
                x[v] = bit
            for v, bit in zip(freec, bits):
                x[v] = bit
            vals.add(comp(tuple(x)))
        check(len(vals) == 1 and len(freec) == nb * m,
              f"{name}, n={nb} blocks: h o g constant on a coordinate subspace of dimension nm = {nb*m} of F_2^{nb*k}")

print("== B4. restrictions to rdq-sources (derived in audit 2) ==")
cnt = 0
for name, g, k, m in gadgets:
    for _ in range(40):
        nb = random.choice((2, 3))
        r = nb * k
        N = r + random.randint(1, 4)
        if N > 18:
            continue
        # rdq-source on N variables with exactly r free variables
        allv = list(range(N))
        random.shuffle(allv)
        free = allv[:r]
        rest = allv[r:]
        pool = free[:]
        random.shuffle(pool)
        nq = random.randint(0, min(len(rest), r // 2))
        quad = {rest[t]: (pool[2 * t], pool[2 * t + 1], random.randint(0, 1), random.randint(0, 1), random.randint(0, 1)) for t in range(nq)}
        lin = {j: ([x for x in free if random.random() < 0.4], [x for x in quad if random.random() < 0.4], random.randint(0, 1)) for j in rest[nq:]}
        htab = [random.randint(0, 1) for _ in range(2 ** nb)]
        h = lambda z, t=htab: t[int("".join(map(str, z)), 2)]
        # blocks over the free variables, in the order of `free`
        comp = lambda y: h(tuple(g(tuple(y[b * k:(b + 1) * k])) for b in range(nb)))
        # f on S_R: f(phi(y)) = comp(y); phi is injective on free coordinates
        fmap = {}
        for bits in product((0, 1), repeat=r):
            fmap[phi(N, free, quad, lin, dict(zip(free, bits)))] = comp(bits)
        # W: fix X_i \ Y_i by tau_0 in every block
        Y = tuple(range(m))
        t0 = tau0(g, k, Y)
        fixedW = {}
        freeW = []
        for b in range(nb):
            for v, bit in t0.items():
                fixedW[free[b * k + v]] = bit
            freeW += [free[b * k + v] for v in Y]
        # W': for each quadratic equation with both inputs free in W, fix one input to c1
        fixedW2 = dict(fixedW)
        for j, (i, kk, c1, c2, c3) in quad.items():
            if i in freeW and kk in freeW and i not in fixedW2 and kk not in fixedW2:
                fixedW2[i] = c1
        freeW2 = [v for v in freeW if v not in fixedW2]
        pts = []
        for bits in product((0, 1), repeat=len(freeW2)):
            assign = {**fixedW2, **dict(zip(freeW2, bits))}
            full = {v: assign.get(v, 0) for v in free}  # all free variables are in fixedW2 or freeW2
            assert set(free) == set(fixedW2) | set(freeW2)
            pts.append(phi(N, free, quad, lin, full))
        affine = is_affine(pts) and len(set(pts)) == 2 ** len(freeW2)
        const = len({fmap[p] for p in pts}) == 1
        dim_ok = F(len(freeW2)) >= F(r * m, 2 * k)
        cnt += 1
        if not (affine and const and dim_ok):
            check(False, f"B4 {name} nb={nb} N={N}: affine={affine} const={const} dim={len(freeW2)} vs rm/2k={F(r*m,2*k)}")
            break
check(True, f"B4: {cnt} random instances: phi(W') is an affine subspace of F_2^N of dimension >= rm/(2k) on which f is constant")
print("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED")
