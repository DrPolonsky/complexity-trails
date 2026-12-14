"""K-06: check that each quotation of the note K-05 (and of the sheets) used in
notes/k/K-06-bridge-needed.md (part 4, Against (1) and (2), Annex E) occurs word for
word in its file, and print the lines where it starts and ends. Whitespace is
normalized; "..." in a quotation splits it into parts that must occur in order.
Run from the repository root: python3 checks/K-06_quotes.py"""
import re
from pathlib import Path

K05 = "notes/k/K-05-oracle-gates-and-the-atom.md"
QUOTES = [
    (K05, "I derive no depth gain from any of them."),
    (K05, "What the sheets record for class (iii). Formula-size bounds with a general inner function: FMT-1, FMT-3 (every non-constant $g$, measured by $\\mathrm{Adv}_s(g)$ or $\\mathrm{Khr}(g)$; K-03b), FMT-2 ($g$ with $\\mathrm{Adv}_s^2(g)\\ge L(g)^{1-O(1/\\sqrt{\\log L(g)})}$); with inner majority or majority-like functions: Gál, Tal, Trejo Nuñez Thms 3.1, 4.2 (K-05-PA 2.8, row B5 b); a communication bound with the multiplexer function as inner function: MS-1 (K-03b), whose proof rests on the bound KM-3, with its proof deferred to a version not found (K-03b, scout's remarks). I derive no depth gain from any of them."),
    (K05, "MS-1, with the equality of depth and the communication complexity of the Karchmer–Wigderson relation and an upper bound $D(M_n)\\le n+O(\\log n)$, might give one for $g=M_n$; neither step is taken from a sheet or written out here, so I make no claim either way for $g=M_n$."),
    (K05, "For $g$ uniformly random on $m'\\ge m$ bits, FMT-1 cannot give one (my comparison)"),
    (K05, "**No source found** that states a gain $D(h\\diamond g)\\ge D(g)+\\omega(\\log m)$ for $g$ uniformly random on $m'\\ge m$ bits, or for $g=h_2^{\\diamond j}$ with $h_2$ as above, after a search under: S6 to S9; T5, T10 (K-05-PA Section 0); and the sources of K-03a and K-03b. For the other functions of class (iii) I make no claim either way."),
    (K05, "(ii) *Inner parity of every size* (**Ta-1 reading**, Section 5.3). For every non-constant $h$ on $m$ bits and every $m'\\ge1$: $D(h\\diamond\\oplus_{m'})-D(\\oplus_{m'})>\\log L(h)+\\log c_1-2$ (Lemma C). For the $h$ of Lemma F (a), $m\\ge3$: $>m-3-\\log(4+\\log(m+1))+\\log c_1$ (Corollary C a), which is $\\omega(\\log m)$, for every $m'$, also when $D(\\oplus_{m'})\\ge D(h)$"),
    (K05, "inner parity of every size gets $\\log L(h)-O(1)$ (Lemma C, Ta-1 reading)"),
    (K05, "It charges for one level, the outer one; it gets the inner level's cost from the easy parity, whose iterates are themselves parity (c), so it gives no gain for a second hard level."),
    (K05, "Formula size. Filmus, Meir, Tal, Thm 8.1, p. 33, with Remark 7.8, p. 31 (K-05-PA 2.15): ... so it gives at most $L(h)/O(m^2)$ on the right, less than $L(h)\\le L(h\\diamond g)$, which restriction already gives (Lemma T's argument for formulas). My reading: it gives nothing for two random levels. Tal's Lemma 7.1 and GTT need inner parity or majority."),
    (K05, "Wu-4 ...: outer the universal relation $U_m$, inner a random $f$ on $n$ bits ... Chukhin and others, Cor. 2, p. 26:3: outer $\\mathrm{XOR}_m$, inner random, strong composition. Me-1 (K-03b): outer every $f$, inner some $g$, strong composition. KM-2 (K-03a): $U_m\\diamond U_n$. None has two random functions."),
    (K05, "My reading: it gives nothing for two random levels"),
    (K05, "None has two random functions"),
    (K05, "no gain for a second hard level"),
    (K05, "the case $k=2$ of the step of K-04 Lemma 7 (variant with distinct functions)"),
    (K05, "shows nothing for large $k$"),
    ("notes/k/K-03b-composition-table-part-2.md", "the conjecture \"holds when either $f$ or $g$ is the AND or the OR function\" (no citation given)"),
    ("notes/k/K-05-prior-art.md", "stated on p. 3 without a theorem number or a citation in that sentence"),
    ("ledger/2026-12-09-K-05-auditor-6.md", "The note makes no claim about it"),
]

def norm(t):
    return re.sub(r"\s+", " ", t)

def find(path, quote):
    raw = Path(path).read_text(encoding="utf-8")
    # normalized text with the line number of every kept character
    flat, lines_of, line, prev_space = [], [], 1, False
    for ch in raw:
        if ch.isspace():
            if not prev_space:
                flat.append(" "); lines_of.append(line)
            prev_space = True
        else:
            flat.append(ch); lines_of.append(line); prev_space = False
        if ch == "\n":
            line += 1
    flat = "".join(flat)
    parts = [norm(p).strip() for p in quote.split("...") if p.strip()]
    at, first, last = 0, None, None
    for p in parts:
        j = flat.find(p, at)
        if j < 0:
            return None
        first = j if first is None else first
        last = j + len(p) - 1
        at = last + 1
    return lines_of[first], lines_of[last]

ok = True
for path, q in QUOTES:
    r = find(path, q)
    label = q[:60].replace("\n", " ")
    if r is None:
        ok = False
        print("NOT FOUND", path, "|", label)
    else:
        print("found", path, "l. %d to %d" % r, "|", label)
print("all found" if ok else "SOME NOT FOUND")
