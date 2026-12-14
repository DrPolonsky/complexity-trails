"""K-34, round 1 (sheet notes/k/game/G1-excluder.md, annex G1-excluder-annex-N58.md).

Small checks, each a few seconds:
 (A) exact De Morgan depth (gates AND, OR of fan-in 2, literals at the leaves, no
     constants) of every function on 3 variables, by closure;
 (B) Proposition 3.2 of notes/k/K-27 (item GD-5, seed N48 claim 1) on every case with
     at most 3 variables: f on m bits and g on n bits both depending on all inputs,
     1 <= t <= m, t*n + (m - t) <= 3;
 (C) the count used in the annex, Lemma A.1: functions of depth <= d on 3 variables
     number at most 2^(2^d - 1) (2m)^(2^d) with m = 3;
 (D) the numerical inequalities used in the annex.
Size of (B), stated before the run: (m,n) in {(1,1),(1,2),(1,3),(2,1),(3,1),(2,2) with t=1};
at most 2 * 218 * 3 + 10 * 10 + small = under 2000 cases.
"""
import itertools, math

V = 3
FULL = (1 << (1 << V)) - 1


def var(i):
    t = 0
    for x in range(1 << V):
        if (x >> i) & 1:
            t |= 1 << x
    return t


lits = set()
for i in range(V):
    lits.add(var(i)); lits.add(FULL ^ var(i))
depth = {f: 0 for f in lits}
level = set(lits)
d = 0
counts = {0: len(level)}
while len(depth) < (1 << (1 << V)):
    d += 1
    cur = list(level)
    new = set(level)
    for a in cur:
        for b in cur:
            new.add(a & b); new.add(a | b)
    for f in new:
        if f not in depth:
            depth[f] = d
    level = new
    counts[d] = len(level)
print("(A) functions on 3 variables by depth <=d:", counts, " max depth", max(depth.values()))
assert depth[0] == 1 and depth[FULL] == 1

# (C) count bound with m = 3 variables
for dd, c in counts.items():
    bound = 2 ** (2 ** dd - 1) * (2 * V) ** (2 ** dd)
    print(f"(C) d={dd}: {c} functions <= bound {bound}: {c <= bound}")
    assert c <= bound


def table(fun, nv):
    """truth table over the first nv of V variables, embedded in V variables"""
    t = 0
    for x in range(1 << V):
        bits = [(x >> i) & 1 for i in range(nv)]
        if fun(bits):
            t |= 1 << x
    return t


def D(fun, nv):
    t = table(fun, nv)
    return depth[t]


def depends_on_all(tt, k):
    for i in range(k):
        for x in range(1 << k):
            if ((tt >> x) & 1) != ((tt >> (x ^ (1 << i))) & 1):
                break
        else:
            return False
    return True


def funcs(k):
    return [tt for tt in range(1 << (1 << k)) if depends_on_all(tt, k)]


def ev(tt, bits):
    x = sum(b << i for i, b in enumerate(bits))
    return (tt >> x) & 1


cases = 0
tight = 0
worst = None
for m in range(1, 4):
    for n in range(1, 4):
        for t in range(1, m + 1):
            nv = t * n + (m - t)
            if nv > V:
                continue
            for f in funcs(m):
                for g in funcs(n):
                    F = lambda b, f=f, g=g, t=t, n=n, m=m: ev(f, [ev(g, b[i * n:(i + 1) * n]) for i in range(t)] + b[t * n:t * n + (m - t)])
                    dF = D(F, nv)
                    dg = D(lambda b, g=g: ev(g, b), n)
                    dfc = 0
                    for c in itertools.product([0, 1], repeat=t):
                        fc = lambda y, f=f, c=c: ev(f, list(c) + y)
                        tt = table(fc, m - t)
                        if tt in (0, FULL):
                            continue  # constant: read as 0
                        dfc = max(dfc, depth[tt])
                    bound = t + math.ceil(math.log2(t + 1)) + max(dg, dfc)
                    cases += 1
                    assert dF <= bound, (m, n, t, f, g, dF, bound)
                    if dF == bound:
                        tight += 1
print(f"(B) Proposition 3.2 of K-27: {cases} cases, no violation; bound attained in {tight}")

# (D) numerical inequalities
s = sum(2.0 ** (-(2 ** k)) for k in range(0, 12))
print(f"(D1) sum_(d>=0) 2^(-2^d) = {s:.6f} < 0.82: {s < 0.82}")
assert s < 0.82
ok = all(1 + math.log2(3 + math.log2(m)) <= math.log2(math.log2(m)) + 3 + 1e-12 for m in range(2, 100001))
print("(D2) 1+log(3+log m) <= log log m + 3 for 2<=m<=100000:", ok)
assert ok
ok = all(m - math.ceil(math.log2(m)) >= m / (2 * math.log2(m)) for m in range(2, 100001))
print("(D3) m - ceil(log m) >= m/(2 log m) for 2<=m<=100000:", ok)
assert ok
ok = all(math.log2(1 - 1 / m) >= -2 / m for m in range(2, 100001))
print("(D4) log(1-1/m) >= -2/m for 2<=m<=100000:", ok)
assert ok
for m in (8, 16, 32, 64, 128):
    fail = 0.82 * 2 ** (-2 * m) + 2 * (0.75) ** m + m * m * 2.0 ** (-m)
    print(f"(D5) m={m}: bound on the fraction of non-generic h: {fail:.3e}")
# (E) the constant h = 1 on m = 4 bits meets property (G1) of the annex (claim 1 of N58):
# every function of depth <= d accepts fewer than 2^d (3 + log m) + 2m inputs. For d >= 2
# the threshold is at least 28 > 16; check d = 0 and d = 1 by enumeration of all
# formulas of depth <= 1 on 4 variables.
m4 = 4
N4 = 1 << m4
def var4(i):
    return sum(1 << x for x in range(N4) if (x >> i) & 1)
F4 = (1 << N4) - 1
l4 = [var4(i) for i in range(m4)] + [F4 ^ var4(i) for i in range(m4)]
d1 = set(l4) | {a & b for a in l4 for b in l4} | {a | b for a in l4 for b in l4}
acc0 = max(bin(f).count("1") for f in l4)
acc1 = max(bin(f).count("1") for f in d1)
T = lambda d: 2 ** d * (3 + math.log2(m4)) + 2 * m4
print(f"(E) m=4, h=1: depth 0 accepts at most {acc0} < {T(0)}: {acc0 < T(0)}; depth <=1 at most {acc1} < {T(1)}: {acc1 < T(1)}; d>=2: 16 < {T(2)}")
assert acc0 < T(0) and acc1 < T(1) and 16 < T(2)
print("(E) so h = 1 meets (G1) at m = 4; with G = {0,1}^4 (16 = 4m points) the game on G x h^-1(0) is empty,")
print("    a protocol of cost 0 solves it, and log 16 - log log 4 - 3 = %.1f: cost 0 is not more than that." % (4 - 1 - 3))
print("done")
