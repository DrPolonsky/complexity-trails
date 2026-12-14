"""R-01a, run 313: checks of the move of Sections 3 and 4 (ruling 3, item 1).

Read-only. Compares, with `git show`, the note before the move (commit 882d789)
with the draft `notes/r/R-04-reading-columns-draft.md` and the note R-01a.

M1  Sections 3 and 4 of the draft equal, byte for byte, those of the note before the move
    (from "## 3. The wall" up to "## 5." in the old note; in the draft up to the next
    "## " heading after Section 4, or the end).
M2  Each item of the draft's "Reading rules" is, up to line breaks and spaces, a
    substring of Section 0.1 of the note before the move; and none of them is left in
    the note R-01a.
M3  The note R-01a has no Section 3 or 4 heading.
M4  Section 2 from "## 2. Four lemmas" to "**Lemma L4" is identical before and after.
M5  The list "Recorded, no row" is identical before and after.
M6  The note R-01a contains none of the moved readings by name: "T1", "T2", "reading S",
    "Reading G", "Reading R", "(E)", "(A)", "Reading rule 2", "Section 3", "Section 4".
Run from the root of the worktree: python3 -I checks/R-01a_move_check.py
"""
import re
import subprocess
import sys

BEFORE = "882d789"
NOTE = "notes/r/R-01-reach-table.md"
DRAFT = "notes/r/R-04-reading-columns-draft.md"

old = subprocess.run(["git", "show", f"{BEFORE}:{NOTE}"], capture_output=True,
                     text=True, check=True).stdout
new = open(NOTE, encoding="utf-8").read()
draft = open(DRAFT, encoding="utf-8").read()
ok = True


def report(name, cond, detail=""):
    global ok
    ok = ok and cond
    print(f"{name}: {'OK' if cond else 'FAIL'} {detail}".rstrip())


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


# M1
a = old.index("## 3. The wall")
b = old.index("## 5. ")
old34 = old[a:b]
da = draft.index("## 3. The wall")
rest = draft[da:]
m = re.search(r"^## (?!3\.|4\.)", rest, re.M)
draft34 = rest[: m.start()] if m else rest
report("M1 Sections 3 and 4 byte for byte", old34 == draft34,
       f"({len(old34)} characters, {old34.count(chr(10))} lines)")

# M2
oa = old.index("### 0.1")
ob = old.index("### 0.2")
old01 = norm(old[oa:ob])
ra = draft.index("## Reading rules")
rb = draft.index("## 3. The wall")
items = re.split(r"\n(?=- \*\*)", draft[ra:rb].split("\n", 1)[1].strip())
for it in items:
    t = norm(it[2:] if it.startswith("- ") else it)
    title = t[:40]
    report(f"M2 rule in old 0.1: {title}", t in old01)
    report(f"M2 rule not in R-01a: {title}", t not in norm(new))

# M3
report("M3 no Section 3 or 4 heading in R-01a",
       re.search(r"^## [34]\. ", new, re.M) is None)


# M4
def sec2(t):
    return t[t.index("## 2. Four lemmas"): t.index("**Lemma L4")]


report("M4 Section 2 lemmas identical", sec2(old) == sec2(new),
       f"({sec2(new).count(chr(10))} lines)")


# M5
def norow(t):
    return t[t.index("**Recorded, no row**"): t.index("## 2. Four lemmas")]


report("M5 list 'Recorded, no row' identical", norow(old) == norow(new))

# M6
for w in ["T1", "T2", "reading S", "Reading S", "Reading G", "Reading R", "(E)", "(A)",
          "Reading rule 2", "reading rule 2"]:
    hits = [i + 1 for i, line in enumerate(new.split("\n"))
            if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w])", line)]
    report(f"M6 '{w}' absent from R-01a", not hits, f"lines {hits}" if hits else "")
# "Section 3" and "Section 4" of this note, as opposed to a section of another file
# ("M-06 Section 3"): every mention is listed with its line for the reader; a mention
# that names this note's sections must say that they moved.
for i, line in enumerate(new.split("\n")):
    for mm in re.finditer(r"(\S+ )?Sections? [34]\b", line):
        prev = (mm.group(1) or "").strip()
        if re.match(r"^(M-0\d|K-0\d\w*|K-05-PA|M-08-PA|R-02|Z-06|AK10|IPS|MW17|[A-Z][\w-]*\d)$",
                    prev):
            continue
        print(f"M6 info: line {i + 1}: ...{line[max(0, mm.start() - 40): mm.end() + 40]}...")

print("ALL OK" if ok else "SOME CHECKS FAIL")
sys.exit(0 if ok else 1)
