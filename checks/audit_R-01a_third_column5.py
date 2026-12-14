"""Third audit of R-01a (run 330): column 5 as lists, and the changed cells.

Read-only. Run from the root of the worktree:
    python3 -I checks/audit_R-01a_third_column5.py

  Q1  the note at HEAD equals 4339b9d; Section 2 (L1, Claim N, L2, R) and the list
      "Recorded, no row" identical to 882d789; the draft identical to 3e1274e;
  Q2  the changed cells of 1.1 and 1.2 (da1e1a6 -> HEAD), by row and column;
  Q3  per row: the bold entry labels of column 5, against the number of bounds that I
      count in column 4 (my count, written below by hand from reading column 4);
  Q4  each phrase the new cells quote, found (whitespace-normalized) in the file named.
"""
import re
import subprocess

NOTE = "notes/r/R-01-reach-table.md"
DRAFT = "notes/r/R-04-reading-columns-draft.md"


def show(rev, path=NOTE):
    return subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, text=True,
                          check=True).stdout


norm = lambda s: re.sub(r"\s+", " ", s)
head = open(NOTE, encoding="utf-8").read()
old = show("882d789")
s2 = lambda t: t[t.index("## 2. Four lemmas"):t.index("**Lemma L4")]
nr = lambda t: t[t.index("**Recorded, no row**"):t.index("## 2. Four lemmas")]
print("Q1 HEAD == 4339b9d:", head == show("4339b9d"), "| Section 2:", s2(head) == s2(old),
      "| Recorded, no row:", nr(head) == nr(old),
      "| draft == 3e1274e:", open(DRAFT, encoding="utf-8").read() == show("3e1274e", DRAFT))

heads = ["#", "Lemma", "Code class", "Bounds", "Cost where it stops", "Locality",
         "Naturalness", "Relativization"]
o, n = show("da1e1a6").splitlines(), head.splitlines()
print("Q2 changed cells:")
for i, (a, b) in enumerate(zip(o, n), 1):
    if a != b and a.startswith("|"):
        ca = [c.strip() for c in a.strip().strip("|").split(" | ")]
        cb = [c.strip() for c in b.strip().strip("|").split(" | ")]
        for j, (x, y) in enumerate(zip(ca, cb)):
            if x != y:
                print(f"   l.{i} row {cb[0]}, column {j} ({heads[j] if j < 8 else ''})")

# My count of the bounds that column 4 records, row by row (read by hand):
COUNT = {"1": 5, "2a": 2, "2b": 1, "2c": 1, "3": 2, "4a": 3, "4b": 1, "5": 4, "6": 2,
         "7": 2, "8a": 2, "8b": 1, "9": 1, "10": 3, "11": 2}
print("Q3 column 5 entries per row (labels found / my count of column-4 bounds):")
t0 = next(i for i, l in enumerate(n) if l.startswith("| # | Lemma"))
t1 = next(i for i, l in enumerate(n) if l.startswith("### 1.2"))
for ln in n[t0:t1]:
    if re.match(r"^\| (1|2a|2b|2c|3|4a|4b|5|6|7|8a|8b|9|10|11) \|", ln):
        cells = [c.strip() for c in ln.strip().strip("|").split(" | ")]
        labels = re.findall(r"\*\*\((i|ii|iii|iv|v|vi)\)\*\*", cells[4])
        print(f"   row {cells[0]:3s}: {len(labels)} / {COUNT[cells[0]]}  {labels}")

F = {
    "Z-06-A2": "ledger/2026-12-07-Z-06-auditor-2.md",
    "B-037": "catalogue/entries/B-037-karp-lipton-kannan.md",
    "Z-06": "notes/z/Z-06-unrestricted-bridges.md",
    "M-07": "notes/m/M-07-search-superlinear-threshold.md",
    "K-03a": "notes/k/K-03a-composition-table-part-1.md",
    "K-05-PA": "notes/k/K-05-prior-art.md",
    "M-08-PA": "notes/m/M-08-prior-art.md",
    "R-02": "notes/r/R-02-natural-proofs-for-formulas.md",
    "M-02": "notes/m/M-02-chen-tell-2019.md",
}
import glob
F["B-037"] = glob.glob("catalogue/entries/B-037*")[0]
T = {k: norm(open(v, encoding="utf-8").read()) for k, v in F.items()}
P = [
    ("Z-06-A2", "fixed polynomials only"),
    ("B-037", "Fixed-polynomial bounds at level 2 and above. Nothing superpolynomial"),
    ("Z-06", "the rules R0–R2 stop exactly there"),
    ("Z-06", "linear so far"),
    ("M-07", r"every time-$t$ problem has LOGTIME-uniform $O(t\log t)$- size circuits [22]"),
    ("K-03a", 'there are formulas for $A$ of size $O(n^3(\\log n)^{-1})$, "and hence our bounds are close to optimal"'),
    ("K-03a", "None is sourced as a theorem here"),
    ("K-03a", "is tight (for the function $A$) up to the $\\log\\log n$ factor"),
    ("K-03a", "no upper bound on $L(A)$ in Sects. 1, 7, 8; a text search of Sects. 2 to 6 for \"upper bound\" and \"Andreev\" found none"),
    ("K-05-PA", "Khrapchenko's method cannot give larger than quadratic"),
    ("M-08-PA", "tight for Parity"),
    ("M-08-PA", r"$\mathrm{size}_{4h+1}(I_N)\le2^{O_h(\min\{N,N^{1/h}\log N\})}$"),
    ("M-08-PA", "in any fixed binary basis"),
    ("M-08-PA", "The same estimates hold when wires are counted"),
    ("M-08-PA", "This result is tight"),
    ("M-08-PA", "No proof, number or citation is given for the simulation"),
    ("M-08-PA", "Fan-in of the $\\mathsf{NC}_1$ circuits and the size measure: not stated on p. 3"),
    ("R-02", "QuasiP-natural"),
    ("M-02", "Gates: Theorem 2 and Corollary 3 (p. 698)"),
    ("M-07", "Bounds the paper reports"),
]
print("Q4 quoted phrases:")
for f, p in P:
    print(f"   {f:8s} found={norm(p) in T[f]!s:5s} {p[:80]}")
print("   in the note:", {p: (p in norm(head)) for p in
                         ["in any fixed binary basis", "wires are counted", "as the paper reports"]})
