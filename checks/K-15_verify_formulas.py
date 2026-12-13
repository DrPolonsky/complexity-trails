#!/usr/bin/env python3
"""
K-15: verify every formula in the given files on ALL inputs.

Line format: name <TAB> N <TAB> formula            (target T_2^N)
        or:  name <TAB> N <TAB> target <TAB> formula
target: T2_<n> (threshold 2 on n = N variables) or T2_<m>o<m> (T_2^m o T_2^m on N = m^2
variables, block i = variables m*i .. m*i+m-1).
Grammar: x<j> | ~x<j> | ( F & F ) | ( F | F ).  Prints depth, leaves, monotone, verdict.
Usage: python3 K-15_verify_formulas.py FILE...
"""
import re, sys

def target(name, N):
    m = re.fullmatch(r"T2_(\d+)o(\d+)", name)
    if m:
        k = int(m.group(1)); assert k * k == N
        msk = (1 << k) - 1
        return lambda x: sum(1 for i in range(k) if bin((x >> (k * i)) & msk).count("1") >= 2) >= 2
    m = re.fullmatch(r"T2_(\d+)", name); assert m and int(m.group(1)) == N
    return lambda x: bin(x).count("1") >= 2

def parse(s):
    toks = re.findall(r"~x\d+|x\d+|[()&|]", s); pos = 0
    assert "".join(toks) == s.replace(" ", ""), "unparsed characters"
    def expr():
        nonlocal pos
        t = toks[pos]
        if t == "(":
            pos += 1; a = expr(); op = toks[pos]; pos += 1; b = expr()
            assert toks[pos] == ")"; pos += 1
            return (op, a, b)
        pos += 1
        return ("nx", int(t[2:])) if t.startswith("~") else ("x", int(t[1:]))
    e = expr(); assert pos == len(toks); return e

def stats(e):
    if e[0] in ("x", "nx"): return 0, 1, e[0] == "x"
    d1, l1, m1 = stats(e[1]); d2, l2, m2 = stats(e[2]); return 1 + max(d1, d2), l1 + l2, m1 and m2

def tt_eval(e, N, vt, full):
    if e[0] == "x": return vt[e[1]]
    if e[0] == "nx": return full & ~vt[e[1]]
    a = tt_eval(e[1], N, vt, full); b = tt_eval(e[2], N, vt, full)
    return a & b if e[0] == "&" else a | b

def main(files):
    cache = {}; bad = 0; total = 0
    for fn in files:
        for line in open(fn):
            if not line.strip(): continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) == 3: name, N, s = parts; tgt = None
            else: name, N, tgt, s = parts
            N = int(N); tgt = tgt or f"T2_{N}"
            if N not in cache:
                vt = []
                for j in range(N):
                    blk = (1 << (1 << j)) - 1          # 2^j zeros then 2^j ones, repeated
                    pat = blk << (1 << j); period = 1 << (j + 1); tt = 0; x = 0
                    rep = pat; size = period
                    while size < (1 << N): rep |= rep << size; size *= 2
                    vt.append(rep & ((1 << (1 << N)) - 1))
                cache[N] = vt
            vt = cache[N]; full = (1 << (1 << N)) - 1
            f = target(tgt, N); T = 0
            for x in range(1 << N):
                if f(x): T |= 1 << x
            e = parse(s); d, l, mono = stats(e)
            ok = tt_eval(e, N, vt, full) == T
            total += 1; bad += (not ok)
            print(f"{fn.split('/')[-1]}: {name}: target {tgt}, N={N}, depth {d}, leaves {l}, monotone {mono}, correct on all 2^{N} inputs: {ok}")
    print(f"{total} formulas, {bad} wrong")
    assert bad == 0

if __name__ == "__main__":
    main(sys.argv[1:])
