"""Third audit of R-01 (run 301): mechanical checks of the diff read.

Read-only. Uses `git show` to read two committed versions of the note.
Run from the root of the worktree:  python3 -I checks/audit_R-01_third_diffread.py

Checks:
  T1  the note at HEAD equals the note at 824e11e;
  T2  Section 2 from "## 2. Four lemmas" up to "**Lemma L4" is identical at f738f08
      and 824e11e (Lemmas L1, Claim N, L2, R);
  T3  every mention of the unverified points of Lemma L4 (counts, P1, P2);
  T4  the number of marks "search record, open at the end", and every place (table
      cell, bullet or paragraph) that names a source taken from R-02 items 6 and 7
      without carrying the mark in the same place;
  T5  words that the rules forbid or that may claim completeness;
  T6  the first word of every entry of Sections 3 and 4.
"""
import re
import subprocess
import sys

NOTE = "notes/r/R-01-reach-table.md"


def show(rev):
    return subprocess.run(["git", "show", f"{rev}:{NOTE}"], capture_output=True,
                          text=True, check=True).stdout


def section2(text):
    a = text.index("## 2. Four lemmas")
    b = text.index("**Lemma L4")
    return text[a:b]


head = open(NOTE, encoding="utf-8").read()
v824 = show("824e11e")
v738 = show("f738f08")

print("T1 note at HEAD == note at 824e11e:", head == v824)
s_old, s_new = section2(v738), section2(v824)
print("T2 Section 2 (L1, Claim N, L2, R) identical f738f08 -> 824e11e:", s_old == s_new,
      f"({len(s_new.splitlines())} lines)")

lines = head.splitlines()

print("\nT3 mentions of the unverified points of Lemma L4")
pat3 = re.compile(r"(\b(two|three|one|four|2|3)\s+(unverified\s+)?points?\b|points? unverified|\bP1\b|\bP2\b|third point)",
                  re.I)
for i, ln in enumerate(lines, 1):
    for m in pat3.finditer(ln):
        a = max(0, m.start() - 50)
        print(f"  l.{i}: ...{ln[a:m.end() + 40]}...")

MARK = "search record, open at the end"
print("\nT4 marks:", head.count(MARK))

# Sources whose statements the note takes from R-02 items 6 and 7 (or the N20 row).
R02_NAMES = [r"\bFLY\b", r"Bogdanov", r"CKKSZ", r"LSTU p\. 6", r"LSTU pp\. 10",
             r"AK10 p\. 14:32", r"GHKK p\. 1[12]", r"GHKK TR16", r"GHKK \(ECCC", r"\bCDJ\b",
             r"RR pp\. 7 to 8", r"\bBR p\. 39", r"\bGK\b", r"CIKK", r"Ball and others",
             r"R-02 items? [67]", r"N20", r"GMWW", r"EIRS", r"Blum"]
pat4 = re.compile("|".join(R02_NAMES))


def places(text):
    """Yield (line number, label, text) for each table cell and each text block."""
    block, start = [], None
    for i, ln in enumerate(text.splitlines(), 1):
        if ln.startswith("|"):
            if block:
                yield start, "block", " ".join(block)
                block = []
            cells = [c.strip() for c in ln.strip().strip("|").split(" | ")]
            for j, c in enumerate(cells):
                yield i, f"cell {j}", c
            continue
        new_item = (not ln.strip()) or ln.startswith("- ") or re.match(r"^\d+\. ", ln) \
            or ln.startswith("#")
        if new_item and block:
            yield start, "block", " ".join(block)
            block = []
        if ln.strip() and not ln.startswith("#"):
            if not block:
                start = i
            block.append(ln.strip())
    if block:
        yield start, "block", " ".join(block)


print("T4 places naming an R-02 item 6/7 source without the mark in the same place:")
n_unmarked = 0
for i, lab, txt in places(head):
    hits = sorted(set(m.group(0) for m in pat4.finditer(txt)))
    if hits and MARK not in txt:
        n_unmarked += 1
        print(f"  l.{i} {lab}: names {hits}; text starts: {txt[:110]!r}")
print("T4 count of such places:", n_unmarked)

print("\nT5 words")
pat5 = re.compile(r"\b(new|novel|not in the literature|complete|completeness|exhaustive|"
                  r"every bound|only through|only route|no other|the best|Claude|GPT|Opus|"
                  r"Sonnet|Haiku|Gemini|LLM)\b", re.I)
for i, ln in enumerate(lines, 1):
    for m in pat5.finditer(ln):
        a = max(0, m.start() - 60)
        print(f"  l.{i} [{m.group(0)}]: ...{ln[a:m.end() + 50]}...")

print("\nT6 entries of Sections 3 and 4 (first 140 characters of each column after the first)")
s3 = head.index("## 3. The wall")
s5 = head.index("## 5. What would fill")
for i, ln in enumerate(lines, 1):
    off = sum(len(x) + 1 for x in lines[:i - 1])
    if not (s3 <= off < s5) or not ln.startswith("| ") or ln.startswith("| Row") \
            or ln.startswith("| ---"):
        continue
    cells = [c.strip() for c in ln.strip().strip("|").split(" | ")]
    print(f"  l.{i} {cells[0]}")
    for j, c in enumerate(cells[1:], 1):
        words = re.findall(r"\*\*(excluded[^*]*|not determined[^*]*|fits[^*]*|speaks against[^*]*)\*\*", c)
        print(f"     col {j}: bold verdicts {words}")
sys.exit(0)
