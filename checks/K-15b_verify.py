#!/usr/bin/env python3
"""
K-15b: verify formulas on ALL inputs, against targets named as in K-15b_rect.c.

Line format: name <TAB> target <TAB> formula
target: and<b> or<b> xor<b> ite maj3 t24, or sq_<base> (base o base, block i = variables
b*i .. b*i+b-1). ite(x0,x1,x2) = x1 if x0 else x2.
Grammar: x<j> | ~x<j> | ( F & F ) | ( F | F ). The parser follows checks/K-15_verify_formulas.py
(first run of K-15), rewritten for these targets. Prints depth, leaves, monotone, verdict.
Usage: python3 K-15b_verify.py FILE...
"""
import re, sys

def base(name):
    if name.startswith("and"): b = int(name[3:]); return b, lambda x: x == (1 << b) - 1
    if name.startswith("or"): b = int(name[2:]); return b, lambda x: x != 0
    if name.startswith("xor"): b = int(name[3:]); return b, lambda x: bin(x).count("1") % 2 == 1
    if name == "ite": return 3, lambda x: (x >> 1) & 1 if x & 1 else (x >> 2) & 1
    if name in ("maj3", "t24"): return (3 if name == "maj3" else 4), lambda x: bin(x).count("1") >= 2
    raise ValueError(name)

def target(name):
    if name.startswith("sq_"):
        b, g = base(name[3:]); msk = (1 << b) - 1
        return b * b, lambda x: int(g(sum(int(g((x >> (b * i)) & msk)) << i for i in range(b))))
    b, g = base(name)
    return b, lambda x: int(g(x))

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

def ev(e, x):
    if e[0] == "x": return (x >> e[1]) & 1
    if e[0] == "nx": return 1 - ((x >> e[1]) & 1)
    a = ev(e[1], x); b = ev(e[2], x)
    return a & b if e[0] == "&" else a | b

def main(files):
    bad = 0; total = 0
    for fn in files:
        for line in open(fn):
            if not line.strip() or line.startswith("#"): continue
            name, tgt, s = line.rstrip("\n").split("\t")
            N, f = target(tgt); e = parse(s)
            wrong = sum(1 for x in range(1 << N) if ev(e, x) != f(x))
            d, l, m = stats(e); total += 1; bad += wrong > 0
            print(f"{name}\t{tgt}\tN={N}\tdepth={d}\tleaves={l}\tmonotone={m}\t"
                  f"{'CORRECT on all ' + str(1 << N) + ' inputs' if wrong == 0 else 'WRONG on ' + str(wrong)}")
    print(f"{total} formulas, {bad} wrong")

if __name__ == "__main__":
    main(sys.argv[1:])
