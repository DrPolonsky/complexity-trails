#!/usr/bin/env python3
"""
K-15 parts (ii) and (iii): exact formula size and depth of small threshold-2 functions.

Model.  De Morgan formulas: fan-in 2 gates AND, OR; leaves are literals x_j or not x_j
(monotone: x_j only); no constants.  L = number of leaves, D = depth (a leaf has depth 0).
Truth tables are Python ints: bit x is f(x), input x has x_j = (x >> j) & 1.

Methods (complete, see the note):
  SIZE DP.   layer[s] = functions whose least L is s.  layer[1] = literals;
             layer[s] = {g op h : g in layer[i], h in layer[s-i]} minus earlier layers.
  DEPTH DP.  S_0 = literals, S_{d+1} = S_d u {g op h : g, h in S_d}.
  COVER.     T in S_{d+1} iff T in S_d, or T = g|h with g,h in max(S_d n [0,T]),
             or T = g&h with g,h in min(S_d n [T,1]).
Every formula found is written to K-15_formulas.txt and re-verified by K-15_verify_formulas.py.
Usage: python3 K-15_small_exact.py [seconds per part]
"""
import itertools, signal, sys, time, math

PART_LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 600
def _alarm(*a): raise TimeoutError("time limit")
signal.signal(signal.SIGALRM, _alarm)
T0 = time.time()
FORMULAS = []

def var_tt(N, j):
    tt = 0
    for x in range(2 ** N):
        if (x >> j) & 1: tt |= 1 << x
    return tt

def thr2_tt(N):
    tt = 0
    for x in range(2 ** N):
        if bin(x).count("1") >= 2: tt |= 1 << x
    return tt

def lits(N, monotone):
    full = (1 << (2 ** N)) - 1; L = {}
    for j in range(N):
        t = var_tt(N, j); L.setdefault(t, ("x", j))
        if not monotone: L.setdefault(full & ~t, ("nx", j))
    return L

def fstr(par, f):
    p = par[f]
    if p[0] == "x": return f"x{p[1]}"
    if p[0] == "nx": return f"~x{p[1]}"
    return "(" + fstr(par, p[1]) + (" & " if p[0] == "&" else " | ") + fstr(par, p[2]) + ")"

def fdepth_leaves(par, f):
    p = par[f]
    if p[0] in ("x", "nx"): return 0, 1
    d1, l1 = fdepth_leaves(par, p[1]); d2, l2 = fdepth_leaves(par, p[2])
    return 1 + max(d1, d2), l1 + l2

def size_dp(N, target, monotone, smax):
    par = dict(); layer = {}
    for t, p in lits(N, monotone).items(): par[t] = p
    layer[1] = list(par)
    if target in par: return 1, par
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
        layer[s] = new
        print(f"    size {s}: {len(new)} new functions, {len(par)} in all, {round(time.time() - T0)} s", flush=True)
        if target in par: return s, par
    return None, par

def depth_sets(N, monotone, dmax):
    par = dict(lits(N, monotone)); S = [list(par)]
    for d in range(1, dmax + 1):
        prev = S[-1]; cur = list(prev); seen = set(prev)
        for i, g in enumerate(prev):
            for h in prev[i:]:
                for o, op in ((g | h, "|"), (g & h, "&")):
                    if o not in seen: seen.add(o); par[o] = (op, g, h); cur.append(o)
        S.append(cur)
        print(f"    |S_{d}| = {len(cur)}, {round(time.time() - T0)} s", flush=True)
    return S, par

def maximal(xs):
    xs = sorted(set(xs), key=lambda v: -bin(v).count("1")); out = []
    for v in xs:
        if not any(v & ~w == 0 for w in out): out.append(v)
    return out

def points(T, N, monotone):
    """pts1: points where an OR-cover must hit; pts0: points where an AND-cover must hit.
    Non-monotone: all true / all false points.  Monotone: minimal true / maximal false points
    (enough, since then g, h and g|h, g&h are monotone)."""
    ones = [x for x in range(2 ** N) if (T >> x) & 1]
    zeros = [x for x in range(2 ** N) if not (T >> x) & 1]
    if not monotone: return ones, zeros
    oset = set(ones)
    p1 = [x for x in ones if not any((x & ~(1 << j)) in oset for j in range(N) if (x >> j) & 1)]
    p0 = [x for x in zeros if not any((x | (1 << j)) not in oset for j in range(N) if not (x >> j) & 1)]
    return p1, p0

def proj(g, pts):
    m = 0
    for i, x in enumerate(pts):
        if (g >> x) & 1: m |= 1 << i
    return m

def cover(T, Sd, full, N, monotone):
    """Is T = g|h or g&h with g,h in Sd?  Returns (op, g, h) or None.  Complete:
    T = g|h forces g,h <= T, and then g|h = T iff the projections onto pts1 cover pts1;
    a maximal projection can replace a smaller one.  Dually for AND with pts0 and zeros."""
    p1, p0 = points(T, N, monotone)
    all1 = (1 << len(p1)) - 1; all0 = (1 << len(p0)) - 1
    rep = {}
    for g in Sd:
        if g & ~T == 0: rep.setdefault(proj(g, p1), g)
    G = maximal(list(rep))
    print(f"      OR-cover: {len(rep)} distinct projections, {len(G)} maximal", flush=True)
    for i, g in enumerate(G):
        for h in G[i:]:
            if g | h == all1: return ("|", rep[g], rep[h])
    rep0 = {}
    for g in Sd:
        if T & ~g == 0: rep0.setdefault(proj(full & ~g, p0), g)
    H = maximal(list(rep0))
    print(f"      AND-cover: {len(rep0)} distinct projections, {len(H)} maximal", flush=True)
    for i, g in enumerate(H):
        for h in H[i:]:
            if g | h == all0: return ("&", rep0[g], rep0[h])
    return None

def record(name, par, f, N, extra=""):
    d, l = fdepth_leaves(par, f)
    FORMULAS.append((name, N, fstr(par, f)))
    print(f"    formula for {name}: depth {d}, leaves {l} {extra}", flush=True)
    return d, l

def prefix_code_formula(N):
    """OR over coordinates r of (OR of x_i with code bit 0) & (OR of x_i with code bit 1),
    codes = a complete prefix code with N words (Huffman tree of equal weights)."""
    words = [""]
    while len(words) < N:            # split the shortest word: lengths floor/ceil of log N
        w = min(words, key=len); words.remove(w); words += [w + "0", w + "1"]
    words.sort()
    L = max(map(len, words)); terms = []
    for r in range(L):
        z = [i for i, w in enumerate(words) if len(w) > r and w[r] == "0"]
        o = [i for i, w in enumerate(words) if len(w) > r and w[r] == "1"]
        if z and o: terms.append((z, o))
    def bal_or(xs): return xs[0] if len(xs) == 1 else "(" + bal_or(xs[:len(xs) // 2]) + " | " + bal_or(xs[len(xs) // 2:]) + ")"
    parts = ["(" + bal_or([f"x{i}" for i in z]) + " & " + bal_or([f"x{i}" for i in o]) + ")" for z, o in terms]
    leaves = sum(len(z) + len(o) for z, o in terms)
    return bal_or(parts), leaves, sum(len(w) for w in words)

def remembered(n):
    f = n.bit_length() - 1
    return n * f + 2 * (n - 2 ** f)

def part(fn, *args):
    signal.alarm(PART_LIMIT)
    try:
        return fn(*args)
    except TimeoutError:
        print("    STOPPED at the time limit of this part", flush=True); return None
    finally:
        signal.alarm(0)

RESULTS = {}

def exact_size(n, monotone):
    T = thr2_tt(n); s, par = size_dp(n, T, monotone, 40)
    tag = "Lm" if monotone else "L"
    record(f"T2_{n} {tag}-optimal", par, T, n)
    RESULTS[(tag, n)] = s; print(f"  {tag}(T_2^{n}) = {s}  (exact, size DP)", flush=True)

def exact_depth(n, monotone, dfull, T=None, name=None):
    """Enumerate S_0..S_dfull fully; then one cover check for depth dfull+1."""
    if T is None: T = thr2_tt(n)
    name = name or f"T_2^{n}"
    full = (1 << (2 ** n)) - 1; tag = "Dm" if monotone else "D"
    S, par = depth_sets(n, monotone, dfull)
    for d in range(dfull + 1):
        if T in set(S[d]):
            record(f"{name} {tag}-optimal", par, T, n)
            RESULTS[(tag, name)] = ("exact", d); print(f"  {tag}({name}) = {d}  (exact)", flush=True); return
    c = cover(T, S[dfull], full, n, monotone)
    if c is not None:
        op, g, h = c; par[T] = (op, g, h)
        assert (g | h if op == "|" else g & h) == T
        record(f"{name} {tag}-depth{dfull + 1}", par, T, n)
        RESULTS[(tag, name)] = ("at most", dfull + 1, "and at least", dfull + 1)
        print(f"  {tag}({name}) = {dfull + 1}  (exact: not in S_{dfull}, found in S_{dfull + 1})", flush=True); return
    RESULTS[(tag, name)] = ("at least", dfull + 2)
    print(f"  {tag}({name}) >= {dfull + 2}  (complete: not in S_{dfull + 1})", flush=True)

if __name__ == "__main__":
    print("PART II. Threshold 2.  Remembered value n*floor(log n) + 2(n - 2^floor(log n)):",
          {n: remembered(n) for n in range(2, 9)})
    print("  Upper bounds from the prefix-code formula (monotone):")
    for n in range(2, 9):
        s, leaves, epl = prefix_code_formula(n)
        FORMULAS.append((f"T2_{n} prefix-code", n, s))
        print(f"    n={n}: leaves {leaves}, external path length {epl}, remembered {remembered(n)}", flush=True)
    print("  L exact (non-monotone), n = 2,3,4:")
    for n in (2, 3, 4): part(exact_size, n, False)
    print("  Lm exact (monotone), n = 2,...,5:")
    for n in (2, 3, 4, 5): part(exact_size, n, True)
    print("  D exact (non-monotone):")
    for n, dfull in ((2, 1), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)): part(exact_depth, n, False, dfull)
    print("  Dm exact (monotone):")
    for n, dfull in ((2, 1), (3, 2), (4, 2), (5, 3), (6, 3), (7, 3), (8, 3)): part(exact_depth, n, True, dfull)
    with open("K-15_formulas.txt", "w") as fh:
        for name, N, s in FORMULAS: fh.write(f"{name}\t{N}\t{s}\n")
    print("RESULTS", RESULTS)
    print("DONE. seconds:", round(time.time() - T0, 1))
