"""Audit of R-01a (run 318): independent checks of the split of R-01 (ruling 3).

Read-only. Uses `git show` for the note before the move (882d789).
Run from the root of the worktree:  python3 -I checks/audit_R-01a_split.py

  S1  the moved Sections 3 and 4: old note from "## 3. The wall" to "## 5." against the
      draft from "## 3. The wall" to "## Lines removed"; exact bytes;
  S2  each reading rule of the draft, whitespace-normalized, is a substring of old 0.1
      (Reading S may start inside the old Locality bullet); and the remaining 0.1 of
      R-01a holds no sentence of a moved rule (sentence-level check);
  S3  each code block of the draft's last section is, whitespace-normalized, a substring
      of the old note;
  S4  Section 2 (L1, Claim N, L2, R) and the list "Recorded, no row": identical;
  S5  the mentions of the L4 points in R-01a;
  S6  table cells of 1.1 holding class words as the note's own word: survive(s),
      excluded, fits, passes, fails, kills, not applicable, stops, wall;
  S7  every "not recorded" / "to be sourced" place in 1.1 and whether the same cell
      says what would have to be read;
  S8  words that point to the moved text, anywhere in R-01a.
"""
import re
import subprocess

NOTE = "notes/r/R-01-reach-table.md"
DRAFT = "notes/r/R-04-reading-columns-draft.md"
old = subprocess.run(["git", "show", f"882d789:{NOTE}"], capture_output=True, text=True,
                     check=True).stdout
new = open(NOTE, encoding="utf-8").read()
draft = open(DRAFT, encoding="utf-8").read()


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


o34 = old[old.index("## 3. The wall"):old.index("## 5. ")]
d34 = draft[draft.index("## 3. The wall"):draft.index("## Lines removed")]
print("S1 moved Sections 3 and 4 identical:", o34 == d34, len(o34), len(d34))

old01 = old[old.index("### 0.1"):old.index("### 0.2")]
new01 = new[new.index("### 0.1"):new.index("### 0.2")]
rules = draft[draft.index("## Reading rules"):draft.index("## 3. The wall")]
items = re.split(r"\n(?=- \*\*)", rules.split("\n", 1)[1].strip())
for it in items:
    t = norm(it[2:] if it.startswith("- ") else it)
    print(f"S2 rule '{t[:30]}': in old 0.1: {t in norm(old01)}")
    sents = [s.strip() for s in re.split(r"(?<=[.;:])\s", t) if len(s.strip()) > 40]
    left = [s for s in sents if s in norm(new01)]
    print(f"   sentences of it still in R-01a 0.1: {len(left)} {[s[:60] for s in left]}")

tail = draft[draft.index("## Lines removed"):]
blocks = re.findall(r"```\n(.*?)\n```", tail, re.S)
for b in blocks:
    print(f"S3 block '{norm(b)[:50]}': in old note: {norm(b) in norm(old)}")


def sec2(t):
    return t[t.index("## 2. Four lemmas"):t.index("**Lemma L4")]


def norow(t):
    return t[t.index("**Recorded, no row**"):t.index("## 2. Four lemmas")]


print("S4 Section 2 identical:", sec2(old) == sec2(new), "| Recorded, no row identical:",
      norow(old) == norow(new))

lines = new.splitlines()
print("S5 L4 points:")
for i, ln in enumerate(lines, 1):
    if re.search(r"two (unverified )?points|points unverified|P1, P2|P1 and P2|three points", ln, re.I):
        print(f"   l.{i}: {ln.strip()[:110]}")

t0 = next(i for i, l in enumerate(lines) if l.startswith("| # | Lemma"))
t1 = next(i for i, l in enumerate(lines) if l.startswith("### 1.2"))
heads = ["#", "Lemma", "Code class", "Bounds", "Cost where it stops", "Locality",
         "Naturalness", "Relativization"]
CLASS = re.compile(r"\b(survives?|surviving|does not survive|excluded|fits|passes|fails|"
                   r"kills|not applicable|stops?|walls?|localizes|localiz\w+)\b", re.I)
print("S6 class words in 1.1 cells (each hit with context):")
for i in range(t0 + 2, t1):
    ln = lines[i]
    if not ln.startswith("| "):
        continue
    cells = [c.strip() for c in ln.strip().strip("|").split(" | ")]
    for j, c in enumerate(cells):
        for m in CLASS.finditer(c):
            a = max(0, m.start() - 70)
            print(f"   row {cells[0]} col {heads[j]}: ...{c[a:m.end() + 40]}...")
print("S7 'not recorded' / 'to be sourced' in 1.1 without what to read in the same cell:")
READ = re.compile(r"[Tt]o be (sourced|read|shown)\b.{3}|Section 5 item|to be read|"
                  r"\*\*[Tt]o be sourced\*\*:")
for i in range(t0 + 2, t1):
    ln = lines[i]
    if not ln.startswith("| "):
        continue
    cells = [c.strip() for c in ln.strip().strip("|").split(" | ")]
    for j, c in enumerate(cells):
        if re.search(r"not recorded|to be sourced", c, re.I):
            bare = re.fullmatch(r"\*\*to be sourced\*\*", c.strip())
            if bare or not READ.search(c):
                print(f"   row {cells[0]} col {heads[j]}: {c[:120]!r}")
print("S8 pointers to the moved text in R-01a:")
for i, ln in enumerate(lines, 1):
    for m in re.finditer(r"\b(rule 2|second kind|first kind|X2 entry|reading [GRS]\b|"
                         r"cubic clause|T1|T2|\(E\)|\(A\)|Section [34]\b(?!\.\d)|"
                         r"Sections 3 and 4)", ln):
        a = max(0, m.start() - 50)
        print(f"   l.{i}: ...{ln[a:m.end() + 30]}...")
