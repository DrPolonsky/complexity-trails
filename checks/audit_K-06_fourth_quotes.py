"""Fourth audit of K-06: independent check of the quotations, taken from the note itself.

checks/K-06_quotes.py holds its own copies of the quotations. This script instead
extracts every double-quoted string from notes/k/K-06-bridge-needed.md (body and annexes),
after joining the lines, and looks for it, word for word after collapsing whitespace, in
a set of candidate files. A "..." inside a quotation splits it into parts that must occur
in order. For each quotation it prints the line of the note, the files where it occurs,
and the first line there; quotations found nowhere are listed at the end.
Run from the repository root: python3 checks/audit_K-06_fourth_quotes.py
"""
import re
from pathlib import Path

NOTE = Path("notes/k/K-06-bridge-needed.md")
CANDIDATES = [
    "notes/k/K-05-oracle-gates-and-the-atom.md",
    "notes/k/K-03b-composition-table-part-2.md",
    "notes/k/K-03a-composition-table-part-1.md",
    "notes/k/K-05-prior-art.md",
    "notes/k/K-04-composition-form.md",
    "notes/k/K-04-prior-art.md",
    "notes/k/K-02-karchmer-raz-wigderson-1995.md",
    "notes/k/K-18-self-composition-table.md",
    "notes/k/K-12-k-level-protocol.md",
    "notes/m/M-10-threshold-ledger.md",
    "notes/m/M-08-constant-depth-and-padding.md",
    "notes/m/M-03-lipton-williams-2013.md",
    "notes/r/R-02-natural-proofs-for-formulas.md",
    "ledger/2026-12-09-K-05-auditor-6.md",
    "ledger/2026-12-09-K-05-chair-2.md",
    "ledger/2026-12-09-K-04-chair-2.md",
    "ledger/2026-12-13-K-12-chair-1.md",
]


def flat_with_lines(raw):
    flat, lines_of, line, prev = [], [], 1, False
    for ch in raw:
        if ch.isspace():
            if not prev:
                flat.append(" ")
                lines_of.append(line)
            prev = True
        else:
            flat.append(ch)
            lines_of.append(line)
            prev = False
        if ch == "\n":
            line += 1
    return "".join(flat), lines_of


TEXTS = {p: flat_with_lines(Path(p).read_text(encoding="utf-8")) for p in CANDIDATES}


def find(flat, quote):
    parts = [re.sub(r"\s+", " ", p).strip() for p in quote.split("...") if p.strip()]
    at, first = 0, None
    for p in parts:
        j = flat.find(p, at)
        if j < 0:
            return None
        if first is None:
            first = j
        at = j + len(p)
    return first


note_raw = NOTE.read_text(encoding="utf-8")
note_flat, note_lines = flat_with_lines(note_raw)
missing = []
n = 0
for mt in re.finditer(r'"([^"]{3,})"', note_flat):
    q = mt.group(1)
    n += 1
    where = []
    for p, (flat, lines_of) in TEXTS.items():
        j = find(flat, q)
        if j is not None:
            where.append("%s l. %d" % (Path(p).name[:12], lines_of[j]))
    line = note_lines[mt.start()]
    print("note l. %d | %s | %s" % (line, q[:70], "; ".join(where) if where else "NOT FOUND"))
    if not where:
        missing.append((line, q))
print("quotations:", n, "; found nowhere:", len(missing))
for line, q in missing:
    print("  note l. %d: %s" % (line, q))
