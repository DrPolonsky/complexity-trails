"""Fourth audit of R-01 (run 310): mechanical checks of the diff read.

Read-only. Uses `git show` to read committed versions of the note.
Run from the root of the worktree:  python3 -I checks/audit_R-01_fourth_diffread.py

  U1  the note at HEAD equals the note at 08ae651; the note at d19e9e0 equals the note
      audited in run 301 (824e11e);
  U2  Section 2 from "## 2. Four lemmas" to "**Lemma L4" is identical at d19e9e0 and
      08ae651 (Lemmas L1, Claim N, L2, R);
  U3  every mention of the unverified points of Lemma L4;
  U4  the marks "search record, open at the end", and places (table cell or text block)
      of Sections 1 to 4 that name an R-02 item 6/7 source without the mark;
  U5  every "not determined" in Sections 1 to 4 whose place (cell or block) carries no
      "to be shown / read / settled / sourced" and no "To settle";
  U6  universal words in Sections 0 to 4 (all, every, each, none, only, no row, ...);
  U7  per row of Sections 3 and 4: which of T1, T2, "reading S" occur in each cell.
"""
import re
import subprocess

NOTE = "notes/r/R-01-reach-table.md"


def show(rev):
    return subprocess.run(["git", "show", f"{rev}:{NOTE}"], capture_output=True,
                          text=True, check=True).stdout


def section2(text):
    return text[text.index("## 2. Four lemmas"):text.index("**Lemma L4")]


head = open(NOTE, encoding="utf-8").read()
v4, v3, v824 = show("08ae651"), show("d19e9e0"), show("824e11e")
print("U1 HEAD == 08ae651:", head == v4, "| d19e9e0 == 824e11e:", v3 == v824)
print("U2 Section 2 (L1, Claim N, L2, R) identical d19e9e0 -> 08ae651:",
      section2(v3) == section2(v4), f"({len(section2(v4).splitlines())} lines)")

lines = head.splitlines()
end4 = next(i for i, l in enumerate(lines) if l.startswith("## 5."))  # index of Section 5


def places(text_lines, lo, hi):
    block, start = [], None
    for i in range(lo, hi):
        ln = text_lines[i]
        n = i + 1
        if ln.startswith("|"):
            if block:
                yield start, "block", " ".join(block)
                block = []
            for j, c in enumerate(c.strip() for c in ln.strip().strip("|").split(" | ")):
                yield n, f"cell {j}", c
            continue
        if (not ln.strip() or ln.startswith("- ") or ln.startswith("#")
                or re.match(r"^\d+\. ", ln)) and block:
            yield start, "block", " ".join(block)
            block = []
        if ln.strip() and not ln.startswith("#"):
            if not block:
                start = n
            block.append(ln.strip())
    if block:
        yield start, "block", " ".join(block)


print("\nU3 mentions of the L4 points")
for i, ln in enumerate(lines, 1):
    for m in re.finditer(r"(\b(two|three)\s+(unverified\s+)?points?\b|points? unverified|"
                         r"\(P1|P1,|P1\b|third point)", ln):
        a = max(0, m.start() - 40)
        print(f"  l.{i}: ...{ln[a:m.end() + 30]}...")
        break

MARK = "search record, open at the end"
print("\nU4 marks in the note:", head.count(MARK))
R02 = re.compile(r"\bFLY\b|Bogdanov|CKKSZ|LSTU p\. 6|LSTU pp\. 10|AK10 p\. 14:32|GHKK p\. 1[12]|"
                 r"GHKK TR16|\bCDJ\b|RR pp\. 7 to 8|\bBR p\. 39|\bGK\b|CIKK|Ball and others|"
                 r"R-02 items? [67]|N20")
first = next(i for i, l in enumerate(lines) if l.startswith("## 1."))
n_un = 0
for n, lab, txt in places(lines, first, end4):
    hits = sorted(set(m.group(0) for m in R02.finditer(txt)))
    if hits and MARK not in txt:
        n_un += 1
        print(f"  l.{n} {lab}: {hits}: {txt[:90]!r}")
print("U4 unmarked places in Sections 1 to 4:", n_un)

print("\nU5 'not determined' without what to show or read, Sections 1 to 4")
TOSHOW = re.compile(r"[Tt]o be (shown|read|settled|sourced)|To settle|To be shown or read|"
                    r"to be read then|would have to be shown|to speak against X2|"
                    r"Fits by relativization if|What would have to be shown|"
                    r"It would (fit|speak)|for the reasons and with what")
n5 = 0
for n, lab, txt in places(lines, first, end4):
    if re.search(r"not determined", txt) and not TOSHOW.search(txt):
        n5 += 1
        print(f"  l.{n} {lab}: {txt[:140]!r}")
print("U5 count:", n5)

print("\nU6 universal words, Sections 0 to 4")
U = re.compile(r"\b(all|every|each|none|nothing|only|no row|any row|always|never|whole|"
               r"entire|no file|no source|neither|the files record|the files name|"
               r"of the table|in the files)\b", re.I)
for i in range(0, end4):
    for m in U.finditer(lines[i]):
        a = max(0, m.start() - 55)
        print(f"  l.{i + 1} [{m.group(0)}]: ...{lines[i][a:m.end() + 45]}...")

print("\nU7 T1 / T2 / reading S per row of Sections 3 and 4")
s3 = next(i for i, l in enumerate(lines) if l.startswith("## 3."))
for i in range(s3, end4):
    ln = lines[i]
    if not ln.startswith("| ") or ln.startswith("| Row") or ln.startswith("| ---"):
        continue
    cells = [c.strip() for c in ln.strip().strip("|").split(" | ")]
    tags = []
    for j, c in enumerate(cells[1:], 1):
        t = [k for k, p in (("T1", r"\bT1\b"), ("T2", r"\bT2\b"), ("S", r"reading S|with S|without S"))
             if re.search(p, c)]
        tags.append(f"col{j}:{','.join(t) or '-'}")
    print(f"  l.{i + 1} {cells[0][:28]:28s} " + " ".join(tags))
