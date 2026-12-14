#!/usr/bin/env python3
"""The chair's check of the cut of run 332 (ruling 2 on K-22, item 2). Standard library only.

Run from the worktree of team K:  python3 checks/chair_K-22_cut_check.py
It checks (a) that the draft for K-22a holds section 5.3 of the sheet at commit b617e8f
word for word, and (b) lists every place where the sheet differs from that commit.
"""
import difflib
import subprocess

SHEET = "notes/k/K-22-state-sum-separations.md"
DRAFT = "notes/k/K-22a-lean-counterparts-draft.md"
old = subprocess.run(["git", "show", "b617e8f:" + SHEET], capture_output=True, text=True, check=True).stdout.split("\n")
new = open(SHEET, encoding="utf-8").read().split("\n")
draft = open(DRAFT, encoding="utf-8").read().split("\n")

a = next(i for i, l in enumerate(old) if l.startswith("### 5.3"))
b = next(i for i, l in enumerate(old) if l.startswith("## 6."))
sec = old[a:b]
while sec and sec[-1] == "":
    sec.pop()
print("section 5.3 at b617e8f: lines %d to %d (%d lines without trailing blanks)" % (a + 1, b, len(sec)))
i = draft.index(sec[0])
tail = draft[i:]
while tail and tail[-1] == "":
    tail.pop()
print("(a) the draft holds section 5.3 word for word:", tail == sec, "| head of the draft: %d lines" % i)

sm = difflib.SequenceMatcher(a=old, b=new, autojunk=False)
n = 0
print("(b) places where the sheet differs from b617e8f:")
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    n += 1
    sect = [l for l in old[:i1 + 1] if l.startswith("## ") or l.startswith("### ")]
    where = sect[-1][:60] if sect else "(head)"
    print("  %d. %s old %d-%d -> new %d-%d | under: %s" % (n, tag, i1 + 1, i2, j1 + 1, j2, where))
print("places changed:", n)
ok = tail == sec
print("RESULT:", "the cut is word for word; the changed places are listed above" if ok else "THE DRAFT DIFFERS FROM SECTION 5.3")
