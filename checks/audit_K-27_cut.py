"""Audit of K-27 (auditor run 361, 14 Dec 2026). Proposition 4.2 (the cut at depth tau)
on formulas of least depth, which the builder did not test by script.
Usage: python3 -I checks/audit_K-27_cut.py TABLE4 ATAB
  TABLE4: binary table of checks/K-27_closure4.c; only its depth witnesses are used, and
          every unfolded formula is checked here to compute its function with depth D.
  ATAB:   text table of checks/audit_K-27_tables4.c (D used for the bounds).
Part A: n = 1, g = x: f o g = f, for every f on 4 variables depending on all inputs
        (64594 functions), every tau from 0 to D(f): some part depends on >= T rows.
Part B: m = n = 2, all 100 pairs (f, g) depending on all inputs, a least-depth formula
        for f o g, every tau: Prop 4.2 (a) on rows and (b) on the entries of each row.
"""
import sys

data = open(sys.argv[1], 'rb').read()
D = [0] * 65536
for line in open(sys.argv[2]):
    f, d, l, c = map(int, line.split()); D[f] = d
clog = lambda x: (x - 1).bit_length() if x > 1 else 0
VAR = [sum(1 << x for x in range(16) if x >> i & 1) for i in range(4)]
LIT = [VAR[i // 2] if i % 2 == 0 else 0xFFFF ^ VAR[i // 2] for i in range(8)]

def unfold(f):
    op = data[8 * f + 3]; l = data[8 * f + 4] | data[8 * f + 5] << 8; r = data[8 * f + 6] | data[8 * f + 7] << 8
    if op == 0: return ('l', LIT[l])
    return ('and' if op == 1 else 'or', unfold(l), unfold(r))

def val(t):
    if t[0] == 'l': return t[1]
    a, b = val(t[1]), val(t[2])
    return a & b if t[0] == 'and' else a | b

def depth(t): return 0 if t[0] == 'l' else 1 + max(depth(t[1]), depth(t[2]))

def parts(t, tau, d=0):
    if d == tau or t[0] == 'l': return [t]
    return parts(t[1], tau, d + 1) + parts(t[2], tau, d + 1)

def depvars(tt):
    return {i for i in range(4) if any(((tt >> x) & 1) != ((tt >> (x ^ (1 << i))) & 1) for x in range(16))}

def Tleast(r):     # least T >= 1 with T - 1 + clog(T) >= r
    T = 1
    while T - 1 + clog(T) < r: T += 1
    return T

bad = 0
# Part A
nf = 0; checks = 0
for f in range(65536):
    if len(depvars(f)) != 4: continue
    nf += 1
    phi = unfold(f)
    if val(phi) != f or depth(phi) != D[f]: bad += 1; continue
    for tau in range(D[f] + 1):
        rows = max(len(depvars(val(p))) for p in parts(phi, tau))
        checks += 1
        if rows < Tleast(D[f] - tau) or rows < D[f] - tau - clog(4) + 1: bad += 1
print(f"Part A: {nf} functions, {checks} cuts; failures {bad}")

# Part B
def dep_all2(t): return all(any(((t >> x) & 1) != ((t >> (x ^ (1 << i))) & 1) for x in range(4)) for i in range(2))
f2 = [t for t in range(16) if dep_all2(t)]
emb2 = lambda t: sum(((t >> (x & 3)) & 1) << x for x in range(16))
badB = 0; cutsB = 0
for tf in f2:
    for tg in f2:
        g = lambda z: (tg >> z) & 1
        T = sum(((tf >> (g(x & 3) | (g(x >> 2) << 1))) & 1) << x for x in range(16))
        phi = unfold(T)
        if val(phi) != T or depth(phi) != D[T]: badB += 1; continue
        Df, Dg = D[emb2(tf)], D[emb2(tg)]
        for tau in range(D[T] + 1):
            ps = [depvars(val(p)) for p in parts(phi, tau)]
            rows = max(len({v // 2 for v in s}) for s in ps)
            cutsB += 1
            if rows < Tleast(Df - tau) or rows < Df - tau - 1 + 1: badB += 1
            for i in range(2):
                ent = max(len({v for v in s if v // 2 == i}) for s in ps)
                if ent < Dg - tau - 1 + 1: badB += 1
print(f"Part B: 100 pairs, {cutsB} cuts; failures {badB}")
print("TOTAL FAILURES:", bad + badB)
