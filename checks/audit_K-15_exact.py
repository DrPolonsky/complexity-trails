#!/usr/bin/env python3
"""
Audit of K-15 part (ii) and the filed formulas.  Written independently of the builder's scripts.

A. L and L_m of T_2^n, n = 2,3,4: size DP on full truth tables (best size per function).
B. Size DP restricted to P = inputs of weight 1 and 2: L|P(T_2^5), L_m(T_2^5), L_m(T_2^6).
C. D and D_m of T_2^n, n = 2..6: depth sets S_0, S_1, S_2 on full truth tables; membership
   of T in S_3 decided by brute force over ALL pairs g, h of S_2 with g <= T (for OR) and
   g >= T (for AND) -- no reduction to maximal elements.
D. Every formula in the filed formula files: own parser, evaluated input by input on all
   inputs against an own definition of the target; leaves and depth counted.
Usage: python3 audit_K-15_exact.py <checks dir>
"""
import itertools, sys, time, os

T0 = time.time()
def say(*a): print(*a, flush=True)

def thr2(n):  # truth table as int: bit x set iff weight(x) >= 2
    t = 0
    for x in range(1 << n):
        if bin(x).count("1") >= 2: t |= 1 << x
    return t

def literals(n, mono):
    full = (1 << (1 << n)) - 1; out = []
    for j in range(n):
        v = 0
        for x in range(1 << n):
            if x >> j & 1: v |= 1 << x
        out.append(v)
        if not mono: out.append(full ^ v)
    return out

# ---------------- A, B: size DP (generic over a list of literal vectors)
def least_size(lits, target, smax):
    best = {}
    by = {1: []}
    for v in lits:
        if v not in best: best[v] = 1; by[1].append(v)
    if target in best: return 1
    for s in range(2, smax + 1):
        by[s] = []
        for i in range(1, s // 2 + 1):
            j = s - i
            for g in by[i]:
                for h in by[j]:
                    for o in (g | h, g & h):
                        if o not in best: best[o] = s; by[s].append(o)
        if target in best: return s
    return None

def restrict_P(n, mono):
    P = [x for x in range(1 << n) if bin(x).count("1") in (1, 2)]
    P.sort(key=lambda x: (bin(x).count("1"), x))
    lits = []
    full = (1 << len(P)) - 1
    for j in range(n):
        v = sum(1 << i for i, x in enumerate(P) if x >> j & 1)
        lits.append(v)
        if not mono: lits.append(full ^ v)
    T = sum(1 << i for i, x in enumerate(P) if bin(x).count("1") >= 2)
    return lits, T, len(P)

# ---------------- C: depth
def depth_sets(lits, dmax):
    S = [set(lits)]
    for d in range(1, dmax + 1):
        prev = list(S[-1]); cur = set(prev)
        for a in range(len(prev)):
            g = prev[a]
            for b in range(a, len(prev)):
                h = prev[b]; cur.add(g | h); cur.add(g & h)
        S.append(cur)
    return S

def in_next(Sd, T):
    """Is T = g|h or g&h with g, h in Sd?  Brute force over all admissible pairs."""
    G = [g for g in Sd if g & ~T == 0]
    for a in range(len(G)):
        need = T & ~G[a]
        for b in range(a, len(G)):
            if G[b] & need == need: return True
    H = [g for g in Sd if T & ~g == 0]
    for a in range(len(H)):
        for b in range(a, len(H)):
            if H[a] & H[b] == T: return True
    return False

def least_depth(n, mono, dcap):
    T = thr2(n); S = depth_sets(literals(n, mono), 2)
    for d in range(3):
        if T in S[d]: return ("=", d)
    if in_next(S[2], T): return ("=", 3)
    return (">=", 4)

# ---------------- D: formulas
def parse(s):
    s = s.replace(" ", ""); i = 0
    def node():
        nonlocal i
        if s[i] == "(":
            i += 1; a = node(); op = s[i]; i += 1; b = node()
            assert s[i] == ")"; i += 1; return (op, a, b)
        neg = False
        if s[i] == "~": neg = True; i += 1
        assert s[i] == "x"; i += 1; j = i
        while i < len(s) and s[i].isdigit(): i += 1
        return ("lit", int(s[j:i]), neg)
    t = node(); assert i == len(s); return t

def ev(t, x):
    if t[0] == "lit": return (x >> t[1] & 1) ^ t[2]
    a = ev(t[1], x)
    if t[0] == "&": return a and ev(t[2], x)
    return a or ev(t[2], x)

def shape(t):
    if t[0] == "lit": return 1, 0, not t[2]
    l1, d1, m1 = shape(t[1]); l2, d2, m2 = shape(t[2])
    return l1 + l2, 1 + max(d1, d2), m1 and m2

def target_fn(name, N):
    if "o" in name:
        m = int(name.split("_")[1].split("o")[0]); assert m * m == N
        return lambda x: int(sum(1 for i in range(m) if bin(x >> (m * i) & ((1 << m) - 1)).count("1") >= 2) >= 2)
    n = int(name.split("_")[1]); assert n == N
    return lambda x: int(bin(x).count("1") >= 2)

if __name__ == "__main__":
    cdir = sys.argv[1] if len(sys.argv) > 1 else "checks"
    say("A. Full truth tables, size DP")
    for n in (2, 3, 4):
        for mono in (False, True):
            s = least_size(literals(n, mono), thr2(n), 12)
            say(f"  {'L_m' if mono else 'L  '}(T_2^{n}) = {s}   ({round(time.time() - T0, 1)} s)")
    say("B. Restricted to weight-1 and weight-2 inputs")
    for n, mono, smax in ((4, False, 12), (5, False, 12), (5, True, 12), (6, True, 16)):
        lits, T, np_ = restrict_P(n, mono)
        s = least_size(lits, T, smax)
        say(f"  {'L_m' if mono else 'L|P'}(T_2^{n}) on |P|={np_}: least size {s}   ({round(time.time() - T0, 1)} s)")
    say("C. Depth, full truth tables (S_2 built, S_3 membership by brute force over pairs)")
    for n in (2, 3, 4, 5, 6):
        for mono in (False, True):
            r = least_depth(n, mono, 3)
            say(f"  {'D_m' if mono else 'D  '}(T_2^{n}): {r[0]} {r[1]}   ({round(time.time() - T0, 1)} s)")
    say("D. Filed formulas, evaluated input by input")
    files = ["K-15_formulas.txt", "K-15_formulas_restricted_size.txt", "K-15_formulas_restricted_depth.txt",
             "K-15_formulas_restricted_comp.txt", "K-15_composed_formulas.txt"]
    nbad = 0; ntot = 0
    for fn in files:
        path = os.path.join(cdir, fn)
        if not os.path.exists(path): say(f"  {fn}: MISSING"); continue
        for line in open(path):
            if not line.strip(): continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) == 3: name, N, f = parts; tgt = "T2_" + N
            else: name, N, tgt, f = parts
            N = int(N); t = parse(f); g = target_fn(tgt, N)
            ok = all(bool(ev(t, x)) == bool(g(x)) for x in range(1 << N))
            l, d, m = shape(t); ntot += 1; nbad += not ok
            say(f"  {fn}: {name}: target {tgt}, leaves {l}, depth {d}, monotone {m}, correct on all 2^{N}: {ok}")
    say(f"  {ntot} formulas, {nbad} wrong")
    say("DONE", round(time.time() - T0, 1), "s")
