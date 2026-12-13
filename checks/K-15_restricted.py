#!/usr/bin/env python3
"""
K-15 parts (ii) and (iii): exact search on a restriction to a set P of points.

Model as in K-15_small_exact.py (De Morgan, fan-in 2, literals at the leaves, no constants;
L = leaves, D = depth).  A function is replaced by its vector of values on P.  The map
g -> g|P commutes with AND and OR, so the sets "restrictions of functions with L <= s"
and "restrictions of functions with D <= d" are computed exactly by the same DPs.

  Monotone, P = minimal true points  u  maximal false points of the monotone target T.
    A monotone formula computes T iff it agrees with T on P.  So the DP on P gives
    L_m(T) and D_m(T) exactly.
  Non-monotone, same P.  A formula for T agrees with T on P, so the least size (depth) of
    a formula agreeing on P is a LOWER bound for L(T) (D(T)).  It is exact when a formula
    of that size (depth) for T itself is known (verified on all inputs elsewhere).
  A size DP stopped after layer s without reaching T proves the bound "> s" (complete).

Targets: T_2^n (P = inputs of weight 1 and 2), T_2^3 o T_2^3 (9 variables, 54 points).
Formulas found are appended to K-15_formulas_restricted.txt and verified on all inputs
by K-15_verify_formulas.py (a monotone formula found here is correct by the argument above;
a non-monotone one is a candidate only).
Usage: python3 K-15_restricted.py [seconds per part]
"""
import itertools, signal, sys, time

PART_LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 240
def _alarm(*a): raise TimeoutError("time limit")
signal.signal(signal.SIGALRM, _alarm)
T0 = time.time(); FORMULAS = []; RESULTS = {}

def thr2(n): return lambda x: bin(x).count("1") >= 2
def comp(n):
    m = (1 << n) - 1
    return lambda x: sum(1 for i in range(n) if bin((x >> (n * i)) & m).count("1") >= 2) >= 2

def point_set(N, f):
    ones = [x for x in range(2 ** N) if f(x)]; oset = set(ones)
    zeros = [x for x in range(2 ** N) if not f(x)]
    p1 = [x for x in ones if not any((x & ~(1 << j)) in oset for j in range(N) if (x >> j) & 1)]
    p0 = [x for x in zeros if not any((x | (1 << j)) not in oset for j in range(N) if not (x >> j) & 1)]
    return p1, p0

def setup(N, f, monotone):
    p1, p0 = point_set(N, f); P = p1 + p0
    T = (1 << len(p1)) - 1                       # 1 on p1, 0 on p0
    full = (1 << len(P)) - 1
    lit = {}
    for j in range(N):
        v = sum(1 << i for i, x in enumerate(P) if (x >> j) & 1)
        lit.setdefault(v, ("x", j))
        if not monotone: lit.setdefault(full & ~v, ("nx", j))
    return P, T, full, lit, len(p1)

def fstr(par, f):
    p = par[f]
    if p[0] == "x": return f"x{p[1]}"
    if p[0] == "nx": return f"~x{p[1]}"
    return "(" + fstr(par, p[1]) + (" & " if p[0] == "&" else " | ") + fstr(par, p[2]) + ")"

def size_dp(name, N, f, monotone, smax):
    P, T, full, lit, n1 = setup(N, f, monotone)
    tag = "Lm" if monotone else "L|P"
    print(f"  {tag}({name}): |P| = {len(P)} ({n1} true, {len(P) - n1} false)", flush=True)
    par = dict(lit); layer = {1: list(par)}; done = 1
    if T in par: return 1
    try:
        signal.alarm(PART_LIMIT)
        for s in range(2, smax + 1):
            new = []
            for i in range(1, s // 2 + 1):
                A, B = layer[i], layer[s - i]
                for g in A:
                    for h in B:
                        o = g | h
                        if o not in par: par[o] = ("|", g, h); new.append(o)
                        a = g & h
                        if a not in par: par[a] = ("&", g, h); new.append(a)
            layer[s] = new; done = s
            print(f"    size {s}: {len(new)} new, {len(par)} in all, {round(time.time() - T0)} s", flush=True)
            if T in par:
                signal.alarm(0)
                FORMULAS.append((f"{name} {tag}={s}", N, name, fstr(par, T)))
                RESULTS[(tag, name)] = ("exact" if monotone else "lower bound", s)
                print(f"  {tag}({name}) = {s}", flush=True); return s
    except TimeoutError:
        print(f"    STOPPED at the time limit during size {done + 1}", flush=True)
    signal.alarm(0)
    RESULTS[(tag, name)] = (">", done)
    print(f"  {tag}({name}) > {done}  (complete for sizes <= {done})", flush=True)
    return None

def maximal(xs):
    xs = sorted(set(xs), key=lambda v: -bin(v).count("1")); out = []
    for v in xs:
        if not any(v & ~w == 0 for w in out): out.append(v)
    return out

def depth(name, N, f, monotone, dfull):
    P, T, full, lit, n1 = setup(N, f, monotone)
    tag = "Dm" if monotone else "D|P"
    print(f"  {tag}({name}): |P| = {len(P)}", flush=True)
    par = dict(lit); S = [list(par)]
    try:
        signal.alarm(PART_LIMIT)
        for d in range(1, dfull + 1):
            prev = S[-1]; seen = set(prev); cur = list(prev)
            for i, g in enumerate(prev):
                for h in prev[i:]:
                    for o, op in ((g | h, "|"), (g & h, "&")):
                        if o not in seen: seen.add(o); par[o] = (op, g, h); cur.append(o)
            S.append(cur); print(f"    |S_{d}| = {len(cur)}, {round(time.time() - T0)} s", flush=True)
            if T in seen:
                signal.alarm(0); RESULTS[(tag, name)] = ("=", d)
                FORMULAS.append((f"{name} {tag}={d}", N, name, fstr(par, T)))
                print(f"  {tag}({name}) = {d}", flush=True); return
        Sd = S[-1]; t1 = T; t0 = full & ~T
        G = maximal([g for g in Sd if g & ~T == 0])
        Hc = maximal([full & ~g for g in Sd if T & ~g == 0])
        print(f"    cover: {len(G)} maximal below, {len(Hc)} maximal complements above", flush=True)
        for i, g in enumerate(G):
            for h in G[i:]:
                if g | h == T:
                    par[T] = ("|", g, h); signal.alarm(0)
                    FORMULAS.append((f"{name} {tag}={dfull + 1}", N, name, fstr(par, T)))
                    RESULTS[(tag, name)] = ("=", dfull + 1); print(f"  {tag}({name}) = {dfull + 1}", flush=True); return
        for i, g in enumerate(Hc):
            for h in Hc[i:]:
                if g | h == t0:
                    par[T] = ("&", full & ~g, full & ~h); signal.alarm(0)
                    FORMULAS.append((f"{name} {tag}={dfull + 1}", N, name, fstr(par, T)))
                    RESULTS[(tag, name)] = ("=", dfull + 1); print(f"  {tag}({name}) = {dfull + 1}", flush=True); return
        signal.alarm(0); RESULTS[(tag, name)] = (">=", dfull + 2)
        print(f"  {tag}({name}) >= {dfull + 2}  (complete)", flush=True)
    except TimeoutError:
        signal.alarm(0); RESULTS[(tag, name)] = ("stopped", len(S) - 1)
        print(f"    STOPPED at the time limit after S_{len(S) - 1}", flush=True)

if __name__ == "__main__":
    what = sys.argv[2] if len(sys.argv) > 2 else "all"
    if what in ("all", "size"):
        print("SIZE, monotone (exact):")
        for n in (5, 6, 7, 8): size_dp(f"T2_{n}", n, thr2(n), True, 40)
        print("SIZE, non-monotone on P (lower bound):")
        for n in (4, 5, 6, 7, 8): size_dp(f"T2_{n}", n, thr2(n), False, 40)
    if what in ("all", "depth"):
        print("DEPTH, non-monotone on P (lower bound), S_3 built, cover for depth 4:")
        for n in (5, 6, 7, 8): depth(f"T2_{n}", n, thr2(n), False, 3)
    if what in ("all", "comp"):
        print("T_2^3 o T_2^3 (9 variables):")
        depth("T2_3o3", 9, comp(3), True, 3)
        depth("T2_3o3", 9, comp(3), False, 2)
        size_dp("T2_3o3", 9, comp(3), True, 40)
        size_dp("T2_3o3", 9, comp(3), False, 40)
    with open(f"K-15_formulas_restricted_{what}.txt", "w") as fh:
        for name, N, tgt, s in FORMULAS: fh.write(f"{name}\t{N}\t{tgt}\t{s}\n")
    print("RESULTS", RESULTS)
    print("DONE. seconds:", round(time.time() - T0, 1))
