#!/usr/bin/env python3
"""K-28, third builder run (run 370; second audit, N2; ruling K-28-chair-1, item 3).

Every number that notes/k/K-28-one-bit-obstruction.md gives as the output of a script is
compared here with the filed log. For each entry: the note must contain the snippet (once),
and the named log line (found by its label, the beginning of the line, after an optional
header line) must contain the value. The script prints one line per number: the number, the
line of the note, the log and its line. It reads files only; it runs no other script.
Run from the worktree root: python3 checks/K-28_note_numbers.py
"""
import re, sys
from fractions import Fraction as Fr

NOTE = "notes/k/K-28-one-bit-obstruction.md"
SC = "checks/K-28_small_cases.log"
CO = "checks/K-28_constants.log"
AU = "checks/audit_K-28_constants.log"
KB = "checks/K-15b_closure4.log"
note = open(NOTE).read().split("\n")
logs = {f: open(f).read().split("\n") for f in (SC, CO, AU, KB)}
bad = 0; rows = 0

def note_line(snip):
    hits = [i + 1 for i, l in enumerate(note) if snip in l]
    if len(hits) != 1:
        raise SystemExit(f"note snippet not found exactly once ({len(hits)}): {snip!r}")
    return hits[0]

def log_line(f, label, after=None):
    L = logs[f]; start = 0
    if after is not None:
        start = [i for i, l in enumerate(L) if l.strip().startswith(after)][0] + 1
    for i in range(start, len(L)):
        if L[i].strip().startswith(label):
            return i + 1, L[i]
    raise SystemExit(f"log line not found: {f}: {label!r} after {after!r}")

def check(number, snip, f, label, value, after=None):
    global bad, rows
    nl = note_line(snip)
    ll, text = log_line(f, label, after)
    ok = value in text
    rows += 1; bad += not ok
    print(f"{number} | note line {nl} | {f} line {ll} ({label!r}) | {'ok' if ok else 'MISMATCH'}")

def block(f, header, pattern, n):
    """the n lines after the header line, values of the regex pattern (first group, int)."""
    L = logs[f]
    i0 = [i for i, l in enumerate(L) if l.strip().startswith(header)][0]
    vals = []; lines = []
    for i in range(i0 + 1, i0 + 1 + n):
        m = re.search(pattern, L[i]); vals.append(int(m.group(1))); lines.append(i + 1)
    return vals, lines

def check_range(number, snip, f, header, pattern, n, lo, hi):
    global bad, rows
    nl = note_line(snip)
    vals, lines = block(f, header, pattern, n)
    ok = (min(vals), max(vals)) == (lo, hi)
    rows += 1; bad += not ok
    print(f"{number} | note line {nl} | {f} lines {lines[0]} to {lines[-1]} (after {header!r}; values {vals}) | {'ok' if ok else 'MISMATCH'}")

print("number | line of the note | log and its line | result")
# section 3, Corollary 3.4 (3)
check("B=1", "$\\delta=1$ it holds ($B=1=D(h)$)", CO, "D(and2) = 1, B = 1", "B = 1")
check("D(nu_1)+D(rho)-delta=0", "D(\\nu_1)+D(\\rho)-\\delta=0$ (first audit, D1;", CO, "D(and2) = 1, B = 1", "delta = 0: False")
# section 4, Prop 4.4, difference from the seed
check("13/16 (m=4)", "($13/16$ at $m=4$)", CO, "m=4:", "(3/4)^T+2^-T = 13/16")
check("9/8 (m=4)", "($9/8$ at $m=4$,", CO, "m=4:", "2(3/4)^T = 9/8")
check("81/128 (m=5)", "$81/128$ at $m=5$); both exact", CO, "m=5:", "2(3/4)^T = 81/128")
# Prop 4.6, proof
check("7/256", "\\le2^m\\cdot\\frac7{256}$ for", CO, "3/(128*2) + 1/64 = 7/256", "7/256 <= 0.02735 (rounded up): True")
check("0.0518796...", "$\\frac18\\log\\frac43=0.0518796\\ldots\\ge0.05187$", CO, "(1/8) log2(4/3) enclosed in", "0.0518796 <= value < 0.0518797: True")
check("0.05187, 2^158504 >= 3^100000", "$2^{158504}\\ge3^{100000}$). So", CO, "(1/8) log2(4/3) >= 0.05187", "2^158504 >= 3^100000: True")
check("0.05188 false", "$\\frac18\\log\\frac43\\ge0.05188$, which is false.", CO, "first version", "False")
check("0.02452", "1-0.02452\\cdot2^m\\le", CO, "0.05187 - 0.02735 = 0.02452", ">= 0.0245: True")
# Prop 4.7, proof
check("7/128", "=\\frac7{128}2^m=0.0546875\\cdot2^m", CO, "Prop 4.7: 3/128 + 1/32 = 7/128", "< 0.0547 (rounded up): True")
check("0.0703", "(m-1)\\,2^{1-(0.125-0.0547)2^m}=(m-1)\\,2^{1-0.0703\\cdot2^m}", CO, "Prop 4.7: 0.125 - 0.0547 = 0.0703", ">= 0.07: True")
# Prop 4.7', the first audit's part 3
for m_, s_, v in [(4, 3, "4"), (5, 4, "9"), (6, 5, "18")]:
    check(f"least rank {v} (m={m_})", "least rank 4, 9, 18 at $m=4,5,6$", AU, f"m={m_}, s={s_}:", f"both orientations: {v}")
check_range("Prop 4.7' ranks 4 to 6 (m=4)", "least ranks 4 to 6, 9 to 10, 18 to 22 against 4, 8, 16", SC, "Prop 4.7': m=4", r"least rank (\d+)", 3, 4, 6)
check_range("Prop 4.7' ranks 9 to 10 (m=5)", "least ranks 4 to 6, 9 to 10, 18 to 22 against 4, 8, 16", SC, "Prop 4.7': m=5", r"least rank (\d+)", 3, 9, 10)
check_range("Prop 4.7' ranks 18 to 22 (m=6)", "least ranks 4 to 6, 9 to 10, 18 to 22 against 4, 8, 16", SC, "Prop 4.7': m=6", r"least rank (\d+)", 3, 18, 22)
# section 6, the m12 example
check("1 leaf of 3 (m=3)", "\"m12: and3 <> or2\", at $m=3$)", SC, "m12: and3 <> or2", "column 0 has 3 leaves")
check("1 leaf kept (m=3)", "\"m12: and3 <> or2\", at $m=3$)", SC, "m12: and3 <> or2", "keeps 1 leaf")
# section 7, opening
check("peak 0.05 GB, 8 s", "memory watch: peak 0.05 GB, 8 s", SC, "mem_watch: peak", "peak 0.05 GB of a cap of 4.0 GB (read about once a second); 8 s")
# row A
for d, v in [(1, "58"), (2, "742"), (3, "17806"), (4, "65440"), (5, "65536")]:
    check(f"{v} (depth <= {d})", "depth at most 1 to 5: 58, 742, 17806, 65440, 65536 functions", SC, f"mode 0 layer {d}:", f": {v} functions")
    check(f"{v} (depth <= {d}, K-15b)", "depth at most 1 to 5: 58, 742, 17806, 65440, 65536 functions", KB, f"layer {d}:", f": {v} functions")
for nm, v in [("and2", "1"), ("xor2", "2"), ("xor3", "4"), ("xor4", "4"), ("maj3", "3"), ("and4", "2")]:
    check(f"D({nm})={v}", "controls $\\wedge_2$ 1, $\\oplus_2$ 2, $\\oplus_3$ 4, $\\oplus_4$ 4, $\\mathrm{maj}_3$ 3, $\\wedge_4$ 2", SC, f"D({nm}) =", f"D({nm}) = {v},")
# row B
check("14 kernels, 7072 pairs", "| 14 kernels, 7072 pairs each, 276 to 348 factorizations each |", SC, "search size:", "7072 pairs (nu, rho) per kernel, 14 non-constant kernels")
check_range("276 to 348 factorizations", "| 14 kernels, 7072 pairs each, 276 to 348 factorizations each |", SC, "search size:", r"factorizations=(\d+)", 14, 276, 348)
vals_B, lines_B = block(SC, "search size:", r"D\(h<>h\)=(\d+)", 14)
vals_L, _ = block(SC, "search size:", r"least B at k=2: (\d+)", 14)
ok = vals_B == vals_L; rows += 1; bad += not ok
print(f"least B = D(h<>h) for every kernel | note line {note_line('The least $B$ at $k=2$ equals $D(h\\diamond h)$ for every kernel')} | {SC} lines {lines_B[0]} to {lines_B[-1]} | {'ok' if ok else 'MISMATCH'}")
check("least B 2 (and2)", "($2$ for $\\wedge_2$-like, $4$ for $\\oplus_2$)", SC, "h=[0, 0, 0, 1]:", "least B at k=2: 2")
check("least B 4 (xor2)", "($2$ for $\\wedge_2$-like, $4$ for $\\oplus_2$)", SC, "h=[0, 1, 1, 0]:", "least B at k=2: 4")
check("D(M)=0, D(rho)=2", "gives $D(M)=0<D(\\rho)=2$", SC, "constant kernel h=0, nu=const 00", "D(M)=0, D(rho)=2")
# row C
check("414336 cells", "support in 414336 cells: no violation", SC, "product-count and support checks:", "414336 cells, violations 0")
# row D, Lemmas 4.2, 4.3
allr = []
for hdr in ["m=4: T=2", "m=5: T=4", "m=6: T=8"]:
    v, ln = block(SC, hdr, r"least rank over the pairs (\d+)", 6); allr += v
ok = (min(allr), max(allr)) == (8, 46); rows += 1; bad += not ok
print(f"least ranks 8 to 46 | note line {note_line('least ranks 8 to 46 against $T=2,4,8$')} | {SC} the 18 lines after 'm=4: T=2', 'm=5: T=4', 'm=6: T=8' (values {sorted(set(allr))}) | {'ok' if ok else 'MISMATCH'}")
# row D, Prop 4.7: equal to 2^(m-1)
for m_, need in [(4, 8), (5, 16), (6, 32)]:
    v, ln = block(SC, f"Prop 4.7: m={m_}", r"least rank (\d+)", 3)
    ok = all(x == need for x in v); rows += 1; bad += not ok
    print(f"Prop 4.7 rank = {need} (m={m_}) | note line {note_line('(equal to it in every case)')} | {SC} lines {ln[0]} to {ln[-1]} | {'ok' if ok else 'MISMATCH'}")
# row D, exact probability
check_range("2 to 6 kernels", "| 2 to 6 kernels satisfy the identity", SC, "exact count at m=4", r"(\d+) kernels satisfy", 6, 2, 6)
check("bound 0.8125", "below the bound $13/16=0.8125$ of Prop 4.4", SC, "sigma=random0: 2 kernels", "bound 0.8125", after="exact count at m=4")
check("13/16 (row D)", "below the bound $13/16=0.8125$ of Prop 4.4", CO, "m=4:", "= 13/16")
check("9/8 (row D)", "the seed's form $2(3/4)^2=9/8$ is not", CO, "m=4:", "2(3/4)^T = 9/8")
# row E, claim 2
for N, v in [(2, "2"), (3, "2"), (4, "10")]:
    check(f"equality on the right, N={N}: {v}", "equality on the right for 2, 2, 10 functions", SC, f"N={N}: ", f"cases with equality on the right {v}", after="claim 2:")
# row E, Lemma 5.4
L = logs[SC]
pairs = sorted({(int(a), int(b)) for a, b in re.findall(r"s=(\d), N=\d+, d=(\d):", "\n".join(L))})
ok = pairs == [(2, 1), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (4, 3), (5, 1), (5, 2)]; rows += 1; bad += not ok
print(f"(s,d) list of Lemma 5.4 | note line {note_line('$(s,d)\\in\\{(2,1),(3,1),(3,2),(3,3),(4,1),(4,2),(4,3),(5,1),(5,2)\\}$')} | {SC} lines 's=2, N=3, d=1:' to 's=5, N=31, d=2:' ({pairs}) | {'ok' if ok else 'MISMATCH'}")
# rows F, F'
check("236 (row F)", "236 live row contexts keep at least $L(g)$ leaves, all in the row", SC, "composed formulas: 16 pairs", "236 live row contexts checked")
check("1 leaf < L(and2)=2", "a column context with a dead row keeps 1 leaf $<L(\\wedge_2)=2$", SC, "column context with a dead row", "kept leaves 1 < L(and2)=2")
check("116", "116 column contexts with every row live keep", SC, "116 column contexts", "116 column contexts with every row live")
check("236 (row F')", "in 236 live row contexts the kept leaves are exactly $q$ copies", SC, "116 column contexts", "236 live row contexts")
check("q=1", "the $\\oplus_2$ example gives $q=1$", SC, "Prop 6.4 (2) example:", "(q = 1, o^f_1 = 2)")
check("1 of 3", "the $C=1$ example keeps 1 of 3 column leaves", SC, "m12: and3 <> or2", "column 0 has 3 leaves")
# section 7, closing paragraph
check("D(xor4)=4", "$D(\\oplus_4)=4$, $D(\\wedge_4)=2$, the lines", SC, "D(xor4) =", "D(xor4) = 4,")
check("D(and4)=2", "$D(\\oplus_4)=4$, $D(\\wedge_4)=2$, the lines", SC, "D(and4) =", "D(and4) = 2,")
# decimals that the note derives by exact arithmetic from a logged fraction
for frac, dec in [(Fr(7, 256), "0.02734375"), (Fr(7, 128), "0.0546875"), (Fr(13, 16), "0.8125")]:
    ok = frac == Fr(dec); rows += 1; bad += not ok
    print(f"{frac} = {dec} (exact) | note | - | {'ok' if ok else 'MISMATCH'}")

print(f"\n{rows} numbers compared; mismatches: {bad}")
assert bad == 0
