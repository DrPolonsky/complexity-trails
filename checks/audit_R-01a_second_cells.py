"""Second audit of R-01a (run 326): the changed cells against their files.

Read-only. Run from the root of the worktree:
    python3 -I checks/audit_R-01a_second_cells.py

  P1  the note at HEAD equals da1e1a6; the note at 92e61be equals 3e1274e;
  P2  Section 2 (L1, Claim N, L2, R) and the list "Recorded, no row" identical to 882d789;
      the draft identical to 3e1274e;
  P3  each phrase that a changed cell quotes is found, whitespace-normalized, in the file
      the cell names (or, for the restored weighing, in the note at 882d789);
  P4  every changed cell of 1.1 (92e61be -> HEAD), printed with its row and column.
"""
import re
import subprocess

NOTE = "notes/r/R-01-reach-table.md"


def show(rev, path=NOTE):
    return subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, text=True,
                          check=True).stdout


def norm(s):
    return re.sub(r"\s+", " ", s)


head = open(NOTE, encoding="utf-8").read()
print("P1 HEAD == da1e1a6:", head == show("da1e1a6"),
      "| 92e61be == 3e1274e:", show("92e61be") == show("3e1274e"))
old = show("882d789")
sec2 = lambda t: t[t.index("## 2. Four lemmas"):t.index("**Lemma L4")]
norow = lambda t: t[t.index("**Recorded, no row**"):t.index("## 2. Four lemmas")]
DRAFT = "notes/r/R-04-reading-columns-draft.md"
print("P2 Section 2 == 882d789:", sec2(head) == sec2(old),
      "| Recorded, no row == 882d789:", norow(head) == norow(old),
      "| draft == 3e1274e:", open(DRAFT, encoding="utf-8").read() == show("3e1274e", DRAFT))

F = {
    "M-07": "notes/m/M-07-search-superlinear-threshold.md",
    "Z-06": "notes/z/Z-06-unrestricted-bridges.md",
    "B-030": "catalogue/entries/B-030-gate-elimination-affine-dispersers.md",
    "K-05-PA": "notes/k/K-05-prior-art.md",
    "K-05": "notes/k/K-05-oracle-gates-and-the-atom.md",
    "R-02": "notes/r/R-02-natural-proofs-for-formulas.md",
    "M-06": "notes/m/M-06-chen-et-al-2022-locality.md",
    "M-08-PA": "notes/m/M-08-prior-art.md",
    "note": NOTE,
}
text = {k: norm(open(v, encoding="utf-8").read()) for k, v in F.items()}
text["note@882d789"] = norm(old)
PHRASES = [
    ("M-07", r"every time-$t$ problem has LOGTIME-uniform $O(t\log t)$- size circuits [22]"),
    ("M-07", "non-constructive and relativizing (pp. 8:2, 8:20)"),
    ("Z-06", "linear so far"),
    ("Z-06", r"$\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$ for each fixed $k$"),
    ("B-030", "circuits may also use gates for a fixed oracle language $A$"),
    ("B-030", "Lemma: does not survive when $A$ computes the disperser (one gate suffices; derived)"),
    ("K-05-PA", "every gate has fan-in $k$ and computes an arbitrary function of its inputs"),
    ("K-05-PA", "the least number of leaves of a formula of fan-in at most $k$"),
    ("K-05-PA", "our methods cannot prove formula lower bounds that are better than cubic"),
    ("K-05-PA", "Khrapchenko's method cannot give larger than quadratic"),
    ("K-05", r"$\beta=\max\big(1,\log\ell(n)/w(n)\big)$"),
    ("R-02", "Nechiporuk's quadratic bound for $B_2$ (full binary basis) formulas"),
    ("R-02", "Shrinkage bounds for Andreev's function"),
    ("R-02", "Håstad's nearly cubic formula bound"),
    ("R-02", "Cubic bounds for $U_2$ (De Morgan) formulas [And87; IN93; PZ93; Hås98; Tal14]"),
    ("R-02", "bounds of Furst, Saxe, Sipser, Yao, Håstad thesis"),
    ("R-02", "the switching-lemma proof for parity"),
    ("M-06", "regardless of the function computed by these oracles"),
    ("M-06", r"(D3$^{\mathcal O}$) Theorem 48 (2)"),
    ("M-08-PA", "which implies that $\\mathsf{NC}_1$-PRFs of depth $c\\log n$ can also be computed"),
    ("note", "In unbounded fan-in depth an AND of any fan-in is one level and one gate, so (u) and (a) agree here"),
    ("note@882d789", "M-06 1.2 records the prose of p. 25:8: the arguments of items A3 to E3 handle "
                     "oracles of small fan-in \"regardless of the function computed by these oracles\". "
                     "That sentence does not say whether two gates of one fan-in in one formula may "
                     "compute different functions, and it is not the statement of Thm 48 (2)"),
]
for f, p in PHRASES:
    print(f"P3 {f:13s} found={norm(p) in text[f]!s:5s} {p[:80]}")

o = show("92e61be").splitlines()
n = head.splitlines()
heads = ["#", "Lemma", "Code class", "Bounds", "Cost where it stops", "Locality",
         "Naturalness", "Relativization"]
print("P4 changed cells of 1.1 and changed text lines:")
for i, (a, b) in enumerate(zip(o, n), 1):
    if a == b:
        continue
    if a.startswith("|") and b.startswith("|"):
        ca = [c.strip() for c in a.strip().strip("|").split(" | ")]
        cb = [c.strip() for c in b.strip().strip("|").split(" | ")]
        for j, (x, y) in enumerate(zip(ca, cb)):
            if x != y:
                print(f"   l.{i} row {cb[0]}, {heads[j]}")
    else:
        print(f"   l.{i} text: {b.strip()[:90]}")
