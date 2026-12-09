"""Blind referee of K-05: exact depths of small functions, with and without oracle gates.

Written without reading any K-05 script. Functions on n variables are truth tables
(ints with 2^n bits). D is the depth of Section 1.1 of K-04: fan-in-2 AND/OR, literals
and constants at the leaves. D_{h,w}: h- and not-h-gates of fan-in m with charge w,
computed exactly by a Dijkstra over weighted depth (values i + j*w, exact Fractions).

Parts:
  G1  n = 3, every h on 2 bits, w in {0, 1/2, 1, 3/2, 2, 3}: Lemma O0 (a)-(e), Lemma O2 (a), (b).
  G2  n = 3, h in {AND3, MAJ3, XOR3}, w in {3/2, 2, 3}: Lemma O0 (c), O2 (a) at w >= log 3
      and its failure at w < log 3.
  G3  Lemma O1 example (arithmetic); exact D(AND3), D(XOR3) on 3 bits; ceil(log m), m <= 8.
  H1  n = 4: the sets of depth <= 3; Lemma T, T' for m = 2 (and m, m' in {1,2}); the claim
      of Section 7 at m = 2; D(XOR_3), and D(XOR_4) >= 4.
  H2  Definition R in N8's case at n = 4 (l(4) = 2, w(4) = c): degenerate cases, exact
      weighted depths up to 2c for gates AND2 and XOR2, c in {1, 1/2}.
  H3  Lemma N for m = 3: all 36 h with 1 <= r(h) <= 2; k = 2 on all 512 inputs, k = 3 on
      300 random inputs.
"""
import heapq
import itertools
import math
import random
from fractions import Fraction as Fr

out = []


def say(s):
    print(s)
    out.append(s)


def var(n, i):
    t = 0
    for a in range(2 ** n):
        if (a >> i) & 1:
            t |= 1 << a
    return t


def leaves(n):
    full = (1 << (2 ** n)) - 1
    L = [0, full]
    for i in range(n):
        v = var(n, i)
        L += [v, full ^ v]
    return L, full


def apply_h(htab, m, args, full):
    """bitwise h(args) on truth tables; htab: int with 2^m bits, bit b = h(b), b_i = bit i."""
    res = 0
    for b in range(2 ** m):
        if (htab >> b) & 1:
            t = full
            for i in range(m):
                t &= args[i] if (b >> i) & 1 else (full ^ args[i])
            res |= t
    return res


def depths(n, gates, bound=None):
    """gates: list of (cost, arity, function(args)->table[, symmetric]). Exact Dijkstra on
    weighted depth (a gate's value is its cost plus the largest value of its inputs).
    With a bound, only functions of weighted depth <= bound are returned (exactly)."""
    L, full = leaves(n)
    best = {}
    tent = {f: Fr(0) for f in L}
    heap = [(Fr(0), f) for f in set(L)]
    heapq.heapify(heap)
    fin = []
    total = 2 ** (2 ** n)
    while heap and len(best) < total:
        v, f = heapq.heappop(heap)
        if bound is not None and v > bound:
            break
        if f in best or tent.get(f) != v:
            continue
        best[f] = v
        fin.append(f)
        for gate in gates:
            cost, ar, fn = gate[0], gate[1], gate[2]
            sym = len(gate) > 3 and gate[3]
            nv = v + cost
            cands = []
            if ar == 2:
                for g in fin:
                    cands.append(fn((f, g)))
                    if not sym:
                        cands.append(fn((g, f)))
            else:
                positions = [0] if sym else range(ar)
                for pos in positions:
                    for rest in (itertools.combinations_with_replacement(fin, ar - 1) if sym else itertools.product(fin, repeat=ar - 1)):
                        args = list(rest[:pos]) + [f] + list(rest[pos:])
                        cands.append(fn(args))
            for r in cands:
                if r not in best and (r not in tent or nv < tent[r]):
                    tent[r] = nv
                    heapq.heappush(heap, (nv, r))
    return best


def plain_gates(full):
    return [(Fr(1), 2, lambda a: a[0] & a[1], True), (Fr(1), 2, lambda a: a[0] | a[1], True)]


FAST = {}


def oracle_gates(htab, m, w, full):
    g = plain_gates(full)
    if (htab, m) in FAST:
        fn, sym = FAST[(htab, m)]
        g.append((w, m, fn, sym))
        g.append((w, m, lambda a: full ^ fn(a), sym))
        return g
    g.append((w, m, lambda a, h=htab: apply_h(h, m, a, full)))
    g.append((w, m, lambda a, h=htab: full ^ apply_h(h, m, a, full)))
    return g


def relevant(f, n):
    r = 0
    for i in range(n):
        for a in range(2 ** n):
            if not (a >> i) & 1:
                if ((f >> a) & 1) != ((f >> (a | (1 << i))) & 1):
                    r += 1
                    break
    return r


def restrict(f, n, i, c):
    """fix x_i = c; result as a function on n vars (x_i dummy)."""
    g = 0
    for a in range(2 ** n):
        a2 = (a | (1 << i)) if c else (a & ~(1 << i))
        if (f >> a2) & 1:
            g |= 1 << a
    return g


def D_of_h(htab, m):
    """D of h on m bits, m <= 3."""
    _, full = leaves(m)
    return depths(m, plain_gates(full))[htab]


# ---------------------------------------------------------------- G1
say("== G1. n = 3, h on 2 bits ==")
n = 3
_, full3 = leaves(3)
D3 = depths(3, plain_gates(full3))
assert len(D3) == 256
say(f"D on 3 bits: max {max(D3.values())}; distribution {sorted(__import__('collections').Counter(D3.values()).items())}")
ws = [Fr(0), Fr(1, 2), Fr(1), Fr(3, 2), Fr(2), Fr(3)]
viol = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0, "O2a": 0}
strict_when_small = 0
O2_fail_examples = []
for htab in range(16):
    Dh = D_of_h(htab, 2)
    prev = None
    for w in ws:
        Dw = depths(3, oracle_gates(htab, 2, w, full3))
        assert len(Dw) == 256
        for f in range(256):
            if Dw[f] > D3[f]:
                viol["a"] += 1
            if prev is not None and Dw[f] < prev[f]:
                viol["b"] += 1
            if Dw[full3 ^ f] != Dw[f]:
                viol["d"] += 1
            for i in range(3):
                for c in (0, 1):
                    if Dw[restrict(f, 3, i, c)] > Dw[f]:
                        viol["e"] += 1
            r = relevant(f, 3)
            if w >= 1 and r >= 1 and r > 2 ** float(Dw[f]) + 1e-9:
                viol["O2a"] += 1
            if w < 1 and r >= 1 and r > 2 ** float(Dw[f]) + 1e-9 and len(O2_fail_examples) < 2:
                O2_fail_examples.append((htab, str(w), f, r, str(Dw[f])))
        if w >= Dh:
            if any(Dw[f] != D3[f] for f in range(256)):
                viol["c"] += 1
        else:
            if any(Dw[f] != D3[f] for f in range(256)):
                strict_when_small += 1
        prev = Dw
say(f"violations of O0 (a),(b),(c),(d),(e), O2(a) [w>=1]: {viol}")
say(f"(h,w) with w < D(h) where some f gets a smaller depth: {strict_when_small}")
say(f"O2 (a) fails for w < log m, examples (h, w, f, r(f), D_hw(f)): {O2_fail_examples}")

# ---------------------------------------------------------------- G2
say("== G2. n = 3, h on 3 bits ==")
AND3 = 1 << 7
MAJ3 = sum(1 << b for b in range(8) if bin(b).count('1') >= 2)
XOR3 = sum(1 << b for b in range(8) if bin(b).count('1') % 2 == 1)
FAST[(AND3, 3)] = (lambda a: a[0] & a[1] & a[2], True)
FAST[(MAJ3, 3)] = (lambda a: (a[0] & a[1]) | (a[0] & a[2]) | (a[1] & a[2]), True)
FAST[(XOR3, 3)] = (lambda a: a[0] ^ a[1] ^ a[2], True)
for name, htab in (("AND3", AND3), ("MAJ3", MAJ3), ("XOR3", XOR3)):
    Dh = D_of_h(htab, 3)
    for w in (Fr(3, 2), Fr(2), Fr(3)):
        Dw = depths(3, oracle_gates(htab, 3, w, full3))
        badO2 = sum(1 for f in range(256) if relevant(f, 3) >= 1 and relevant(f, 3) > 2 ** float(Dw[f]) + 1e-9)
        eq = all(Dw[f] == D3[f] for f in range(256))
        say(f"  {name}: D(h)={Dh}, w={w}: D_hw(h)={Dw[htab]}, all equal to D: {eq}, O2(a) failures {badO2} (w>=log3: {float(w)>=math.log2(3)})")

# ---------------------------------------------------------------- G3
say("== G3. AND and the Lemma O1 example ==")
for m in range(1, 9):
    say(f"  ceil(log {m}) = {(m-1).bit_length()}")
say(f"  D(AND3) = {D3[AND3]}, D(XOR3) = {D3[XOR3]}, 2 log 3 = {2*math.log2(3):.4f}")
say("  Lemma O1 example: h = AND3, k = 3: h^3 = AND27, D(AND27) = ceil(log 27) = 5 < 6 = 3*ceil(log 3); lower end 3 log 3 = %.4f" % (3 * math.log2(3)))

# ---------------------------------------------------------------- H1
say("== H1. n = 4 ==")
L4, full4 = leaves(4)
levels = [set(L4)]
for d in range(1, 4):
    S = levels[-1]
    new = set(S)
    Sl = list(S)
    for a in Sl:
        for b in Sl:
            new.add(a & b)
            new.add(a | b)
    levels.append(new)
    say(f"  |S_{d}| (functions on 4 bits with D <= {d}) = {len(new)}")


def D4(f):
    for d, S in enumerate(levels):
        if f in S:
            return d
    return ">=4"


XOR4 = sum(1 << b for b in range(16) if bin(b).count('1') % 2 == 1)
XOR3_4 = sum(1 << b for b in range(16) if bin(b & 7).count('1') % 2 == 1)
say(f"  D(XOR_3) = {D3[XOR3]} (n=3), D(XOR_4) {D4(XOR4)}; Lemma P: 2 log m <= D <= 2 ceil(log m): m=3: {2*math.log2(3):.3f} <= 4 <= 4; m=4: 4 <= D <= 4")


def compose(htab, m, gtab, mp_, n):
    """(h <> g) on m*mp_ bits; block i = variables i*mp_..i*mp_+mp_-1."""
    t = 0
    for a in range(2 ** n):
        ys = 0
        for i in range(m):
            blk = (a >> (i * mp_)) & ((1 << mp_) - 1)
            if (gtab >> blk) & 1:
                ys |= 1 << i
        if (htab >> ys) & 1:
            t |= 1 << a
    return t


_, full2 = leaves(2)
D2 = depths(2, plain_gates(full2))
_, full1 = leaves(1)
D1 = depths(1, plain_gates(full1))
badT = badTp = 0
cnt_event = 0
cnt_ge = 0
for h in range(16):
    for g in range(16):
        f = compose(h, 2, g, 2, 4)
        d = D4(f)
        dv = 4 if d == ">=4" else d
        nonconst_h = h not in (0, 15)
        nonconst_g = g not in (0, 15)
        if nonconst_h and nonconst_g:
            if not (max(D2[h], D2[g]) <= dv) or (d != ">=4" and d > D2[h] + D2[g]):
                badT += 1
        if nonconst_g and not (dv >= D2[h]):
            badTp += 1
        if dv >= D2[g]:
            cnt_ge += 1
        # Section 7 event at m = 2: m - delta(m) < D <= 2(m+ceil log m), D(h<>g) >= D(g)
        if dv >= D2[g] and (d == ">=4" or d <= 6):
            cnt_event += 1
# T' with m, m' in {1, 2} (h on m bits, g on m' bits)
for m, mp_ in ((1, 1), (1, 2), (2, 1)):
    Dm = D1 if m == 1 else D2
    Dmp = D1 if mp_ == 1 else D2
    nn = m * mp_
    _, fulln = leaves(nn)
    Dn = depths(nn, plain_gates(fulln))
    for h in range(2 ** (2 ** m)):
        for g in range(2 ** (2 ** mp_)):
            if g in (0, (1 << (2 ** mp_)) - 1):
                continue
            if Dn[compose(h, m, g, mp_, nn)] < Dm[h]:
                badTp += 1
say(f"  Lemma T (m=2, non-constant h,g): failures {badT}; Lemma T' (m,m' <= 2): failures {badTp}")
say(f"  Section 7 at m=2: event holds for {cnt_event}/256 pairs (claimed probability > 1 - 2*2^-2 = 1/2); D(h<>g) >= D(g) for {cnt_ge}/256")

# ---------------------------------------------------------------- H2
say("== H2. Definition R, N8's case, n = 4: l(4) = 2, w(4) = c log log 4 = c ==")
AND2 = 1 << 3
XOR2 = 0b0110
f_pad = sum(1 << a for a in range(16) if bin(a & 3).count('1') % 2 == 1)   # XOR of x1,x2, padded to 4 bits
AND4 = 1 << 15
for c in (Fr(1), Fr(1, 2)):
    for hname, htab in (("AND2", AND2), ("XOR2", XOR2)):
        Dw4 = depths(4, oracle_gates(htab, 2, c, full4), bound=2 * c)
        def val(f):
            return Dw4.get(f, "> %s" % (2 * c))
        say(f"  c={c}, gate {hname}: exact D_hw: padded XOR2 {val(f_pad)} (D = {D4(f_pad)}); AND4 {val(AND4)} (D = {D4(AND4)}); XOR4 {val(XOR4)} (D = {D4(XOR4)})")
        # log r robustness on the functions of weighted depth <= 2c
        bad = [(f, relevant(f, 4), str(v)) for f, v in Dw4.items() if relevant(f, 4) >= 1 and math.log2(relevant(f, 4)) > float(v) + 1e-9]
        say(f"     functions f with log r(f) > D_hw(f) among weighted depth <= {2*c}: {len(bad)}")
say("  case (i): h = f needs n <= floor(log n): never for n >= 1; checked n <= 10^6: %s" % all(n > (n.bit_length() - 1) for n in range(1, 10 ** 6)))
say("  case (iii): padding f on n bits to n' bits allows h = f iff n <= floor(log n') iff n' >= 2^n: %s" % all(((nn <= (np_.bit_length() - 1)) == (np_ >= 2 ** nn)) for nn in range(1, 12) for np_ in range(1, 5000)))

# ---------------------------------------------------------------- H3
say("== H3. Lemma N: h' = h AND (AND of the irrelevant variables), m = 3 ==")


def ev(htab, m, k, x, pos=0):
    """value of h^{<>k} on the word-indexed input x (list of m^k bits), block of the root."""
    if k == 0:
        return x[pos]
    size = m ** (k - 1)
    ys = 0
    for i in range(m):
        if ev(htab, m, k - 1, x, pos + i * size):
            ys |= 1 << i
    return (htab >> ys) & 1


def relset(htab, m):
    S = []
    for i in range(m):
        if any(((htab >> a) & 1) != ((htab >> (a ^ (1 << i))) & 1) for a in range(2 ** m)):
            S.append(i)
    return S


rng = random.Random(5)
cntN = badN = 0
for htab in range(256):
    S = relset(htab, 3)
    if not (1 <= len(S) <= 2):
        continue
    cntN += 1
    hp = 0
    for a in range(8):
        if (htab >> a) & 1 and all((a >> j) & 1 for j in range(3) if j not in S):
            hp |= 1 << a
    if relset(hp, 3) != [0, 1, 2]:
        badN += 1
    for k in (2, 3):
        # e_i: an input on which h'^{<>i} is 1 (search)
        e = {0: [1]}
        for i in range(1, k):
            for a in range(2 ** (3 ** i)):
                xx = [(a >> t) & 1 for t in range(3 ** i)]
                if ev(hp, 3, i, xx):
                    e[i] = xx
                    break
        def fixed(word_prefix_len, child_height):
            return e[child_height]
        trials = range(2 ** 9) if k == 2 else range(300)
        for t in trials:
            if k == 2:
                x = [(t >> b) & 1 for b in range(9)]
            else:
                x = [rng.randint(0, 1) for _ in range(27)]
            # build the restricted input for h'^{<>k}: copy x, then overwrite blocks below u j (j not in S)
            y = list(x)
            def walk(pos, height):
                if height == 0:
                    return
                size = 3 ** (height - 1)
                for j in range(3):
                    if j in S:
                        walk(pos + j * size, height - 1)
                    else:
                        y[pos + j * size: pos + (j + 1) * size] = e[height - 1]
            walk(0, k)
            if ev(hp, 3, k, y) != ev(htab, 3, k, x):
                badN += 1
say(f"  functions h with 1 <= r(h) <= 2: {cntN}; failures (dependence of h', restriction = h^k on all 512 inputs for k=2, 300 random for k=3): {badN}")

with open(__file__.replace(".py", ".log"), "w") as fh:
    fh.write("\n".join(out) + "\n")
