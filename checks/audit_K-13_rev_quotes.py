#!/usr/bin/env python3
"""Third audit of K-13 (copy of audit_K-13_diff_quotes.py, unchanged in logic): the rows of section 7 of the note against the sheet K-11.

For each row of the two tables of section 7 of notes/k/K-13-lower-bounds.md that names a
row of K-11, find the row of K-11 (section 7 or section 8) whose FIRST cell equals the
note's quoted sub-claim, and compare cell by cell (not as a substring anywhere in the
file). A dash in the note stands for an empty cell of the sheet.
Also lists the K-11 rows of sections 7 and 8 on N24 claim 2, N24 definitions, N25 and N28
that the note does not quote.
"""
import re
import sys

NOTE = "notes/k/K-13-lower-bounds.md"
SHEET = "notes/k/K-11-prior-art-kernel-K1.md"


def rows_of_section(lines, start_pat, end_pat):
    inside, out = False, []
    for ln in lines:
        if re.match(start_pat, ln):
            inside = True
            continue
        if inside and re.match(end_pat, ln):
            break
        if inside and ln.startswith("|") and not ln.startswith("| ---"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            out.append(cells)
    return out


def split_row(ln):
    return [c.strip() for c in ln.strip().strip("|").split("|")]


sheet = open(SHEET, encoding="utf-8").read().split("\n")
note = open(NOTE, encoding="utf-8").read().split("\n")
s7 = rows_of_section(sheet, r"^## 7\.", r"^## 8\.")
s8 = rows_of_section(sheet, r"^## 8\.", r"^## 9\.")
s7 = [r for r in s7 if r[0] != "Seed, sub-claim"]
s8 = [r for r in s8 if r[0] != "Seed sentence"]
sheet7 = {r[0]: r for r in s7}
sheet8 = {r[0]: r for r in s8}

# note section 7
n7 = rows_of_section(note, r"^## 7\.", r"^## 8\.")
ok = True
quoted7, quoted8 = set(), set()
print("Table 1 of the note's section 7 (against K-11 section 7):")
for r in n7:
    if r[0] in ("Statement of this note", "Seed sentence, as in the sheet"):
        continue
    if len(r) == 5:
        stmt, sub, verdict, src, depth = r
        if sub.startswith("the sheet has no"):
            print(f"  [no row claimed] {stmt}: {sub}")
            continue
        if sub not in sheet7:
            ok = False
            print(f"  FAIL no K-11 §7 row with first cell = {sub!r}")
            continue
        quoted7.add(sub)
        sr = sheet7[sub]
        exp = [sr[1], sr[2] if sr[2] else "—", sr[3] if sr[3] else "—"]
        got = [verdict, src, depth]
        same = exp == got
        ok = ok and same
        print(f"  {'OK  ' if same else 'DIFF'} {stmt} <- {sub}")
        if not same:
            for e, g, name in zip(exp, got, ["verdict", "source", "depth"]):
                if e != g:
                    print(f"       {name}: sheet={e!r}\n       {name}: note ={g!r}")
    elif len(r) == 3:
        sent, verdict, where = r
        if sent not in sheet8:
            ok = False
            print(f"  FAIL no K-11 §8 row with first cell = {sent!r}")
            continue
        quoted8.add(sent)
        sr = sheet8[sent]
        same = [sr[1], sr[2]] == [verdict, where]
        ok = ok and same
        print(f"  {'OK  ' if same else 'DIFF'} §8 row: {sent}")
        if not same:
            print(f"       sheet={sr[1:]!r}\n       note ={[verdict, where]!r}")
    else:
        print("  ? row with", len(r), "cells:", r[:2])

print()
print("K-11 §7 rows on N24 (defs, claim 2), N25, N28 that the note does not quote:")
for k in sheet7:
    if re.match(r"^(N24 def|N24\.2|N25|N28)", k) and k not in quoted7:
        print("  ", k, "|", sheet7[k][1])
print("K-11 §8 rows on N24, N25, N28 that the note does not quote:")
for k in sheet8:
    if re.match(r"^(N24|N25|N28)", k) and k not in quoted8:
        print("  ", k[:90], "|", sheet8[k][1][:90])
print()
print("ALL QUOTED CELLS MATCH" if ok else "SOME CELL DIFFERS")
sys.exit(0 if ok else 1)
