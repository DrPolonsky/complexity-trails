#!/usr/bin/env python3
"""
K-15b: upper-bound formulas built by substitution, for the cells on 9 and 16 variables and
for parity of 9 bits. Writes lines in the format of checks/K-15b_verify.py to stdout.

- and16, or16: balanced trees, depth 4.
- xor16, xor9_balanced: xor of a list S: split into halves L,R (|L| = ceil(|S|/2)) and use
  (F_L & ~F_R) | (~F_L & F_R), where ~ is pushed to the leaves (De Morgan). Depth 2*ceil(log|S|).
- sq_maj3, sq_t24: a depth-3 formula of the base substituted into itself; depth 6.
- xor9 from a formula F5 for xor5 (read from the file given as argv[1], line "xor5<TAB>xor5<TAB>F"):
  (X4 & ~F5') | (~X4 & F5'), X4 the balanced formula of xor on x0..x3 (depth 4), F5' = F5 with
  x_j renamed to x_{j+4}. Depth 2 + max(4, depth F5).
Usage: python3 K-15b_compose.py [FILE_WITH_XOR5_FORMULA]
"""
import re, sys

def lit(j): return ("x", j)
def neg(e):
    if e[0] == "x": return ("nx", e[1])
    if e[0] == "nx": return ("x", e[1])
    return ("|" if e[0] == "&" else "&", neg(e[1]), neg(e[2]))
def AND(a, b): return ("&", a, b)
def OR(a, b): return ("|", a, b)
def bal(op, es):
    if len(es) == 1: return es[0]
    h = (len(es) + 1) // 2
    return (op, bal(op, es[:h]), bal(op, es[h:]))
def xor2(a, b): return OR(AND(a, neg(b)), AND(neg(a), b))
def xorbal(es):
    if len(es) == 1: return es[0]
    h = (len(es) + 1) // 2
    return xor2(xorbal(es[:h]), xorbal(es[h:]))
def subst(e, m):
    if e[0] == "x": return m[e[1]]
    if e[0] == "nx": return neg(m[e[1]])
    return (e[0], subst(e[1], m), subst(e[2], m))
def show(e):
    if e[0] == "x": return f"x{e[1]}"
    if e[0] == "nx": return f"~x{e[1]}"
    return f"( {show(e[1])} {e[0]} {show(e[2])} )"
def parse(s):
    toks = re.findall(r"~x\d+|x\d+|[()&|]", s); pos = 0
    def ex():
        nonlocal pos
        t = toks[pos]
        if t == "(":
            pos += 1; a = ex(); op = toks[pos]; pos += 1; b = ex(); pos += 1
            return (op, a, b)
        pos += 1
        return ("nx", int(t[2:])) if t.startswith("~") else ("x", int(t[1:]))
    return ex()
def rename(e, k):
    if e[0] in ("x", "nx"): return (e[0], e[1] + k)
    return (e[0], rename(e[1], k), rename(e[2], k))

out = []
out.append(("and16_balanced", "sq_and4", bal("&", [lit(j) for j in range(16)])))
out.append(("or16_balanced", "sq_or4", bal("|", [lit(j) for j in range(16)])))
out.append(("xor16_balanced", "sq_xor4", xorbal([lit(j) for j in range(16)])))
out.append(("xor9_balanced", "sq_xor3", xorbal([lit(j) for j in range(9)])))
out.append(("xor5_balanced", "xor5", xorbal([lit(j) for j in range(5)])))   # added in run 295
maj = AND(AND(OR(lit(0), lit(1)), OR(lit(0), lit(2))), OR(lit(1), lit(2)))
out.append(("maj3_composed", "sq_maj3",
            subst(maj, {i: subst(maj, {j: lit(3 * i + j) for j in range(3)}) for i in range(3)})))
t24 = OR(AND(OR(lit(0), lit(1)), OR(lit(2), lit(3))), AND(OR(lit(0), lit(2)), OR(lit(1), lit(3))))
out.append(("t24_composed", "sq_t24",
            subst(t24, {i: subst(t24, {j: lit(4 * i + j) for j in range(4)}) for i in range(4)})))
if len(sys.argv) > 1:
    for line in open(sys.argv[1]):
        p = line.rstrip("\n").split("\t")
        if len(p) == 3 and p[1] == "xor5":
            F5 = rename(parse(p[2]), 4)
            out.append(("xor9_from_xor5_" + p[0], "sq_xor3", xor2(xorbal([lit(j) for j in range(4)]), F5)))
for name, tgt, e in out:
    print(f"{name}\t{tgt}\t{show(e)}")
