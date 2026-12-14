#!/usr/bin/env python3
"""Audit K-22, third audit (run 331): independent count of the spellings that the
sheet K-22 (section 5.3, third run, column cells) reports for the saved Lean files of
github.com/openai/math at commit 0a7d702ba75db81ba09de7600adeefcd637588c1, folder
lean/OAI/Hierarchy/. Also variants of the sheet's terms (other spacing, Nat.log).

Files are read as text only; nothing is built, run or imported. One file in memory at a
time. For each term: lines and files containing it in the raw text, and in the text with
`--` line comments and `/- -/` block comments removed ("code").
A term is a case-sensitive substring; a term written "w:<t>" is a whole word (regex \\b).

Usage: python3 -I audit_K-22_third_leansearch.py <lean/OAI/Hierarchy directory>
"""
import os
import re
import sys

TERMS = [
    ("(s+2)^2", "15 in 5"), ("(s + 2)^2", "1 in 1"), ("(s + 2) ^ 2", "1 in 1"),
    ("(D+1)^2", "10 in 6"), ("(d+1)^2", "1 in 1"),
    ("(D + 1)^2", "0"), ("(D+1) ^ 2", "0"), ("(d + 1) ^ 2", "0"), ("(d + 1)^2", "0"),
    ("(d+1) ^ 2", "0"), ("(s+1)^2", "0"), ("(s + 1)^2", "0"), ("(s+1) ^ 2", "0"),
    ("(s+2) ^ 2", "0"), ("zariski", "0"), ("affineZariskiClosure", "9 in 6"),
    ("Zariski", "14 in 10"), ("sqrt (Real.log", "2 in 2"), ("Real.sqrt (Real.logb", "2 in 2"),
    ("sqrt(Real.log", "0"), ("√(Real.log", "0"), ("Real.log (2 *", "0"),
    ("Real.log (2*", "6 in 1"), ("log (2 *", "0"), ("log (2*", "8 in 2"),
    ("logb 2 (2 *", "2 in 1"), ("logb 2 (2*", "21 in 10"), ("boundaryEdges", "28 in 7"),
    ("norm_sq", "8 in 3"), ("‖ ^ 2", "6 in 4"), ("‖^2", "9 in 6"),
    ("(1/12)", "0"), ("(1 / 12)", "0"), ("Real.sqrt r", "0"), ("sqrt r", "0"),
    ("Real.sqrt h", "3 in 3"), ("sqrt b", "9 in 4"), ("Real.log(Real.log", "0"),
    ("logb 2 (Real.logb", "0"), ("Nat.log 2 (Nat.log", "0"), ("4 ^ (", "0"),
    ("4^(", "70 in 36"), ("(h+1) ^", "0"), ("(h + 1)^", "1 in 1"), ("(h+1)^", "260 in 80"),
    ("4^d", "4 in 1"), ("d !", "1 in 1"), ("d!", "48 in 18"), ("depth_ge", "0"),
    ("le_depth", "3 in 3"), ("≤ g.depth", "0"), (".depth ≥", "0"), ("Det", "24 in 18"),
    ("BoundedDegree", "5 in 1"), ("IsMinor", "0"), ("contractEdge", "0"), ("edgeContract", "0"),
    ("w:sqrt", "162 in 58 (its regex excludes a preceding dot; see second log)"),
    # auditor's variants
    ("rankSumsOn", "-"), ("meanWidth", "-"), ("Lean proves", "-"),
]


def strip_comments(src):
    # block comments (doc comments included); nesting is handled by repeated removal
    prev = None
    while prev != src:
        prev = src
        src = re.sub(r"/-(?:(?!/-).)*?-/", lambda m: "\n" * m.group(0).count("\n"), src, flags=re.S)
    return re.sub(r"--[^\n]*", "", src)


def matcher(term):
    if term.startswith("w:"):
        rx = re.compile(r"(?<![\w.])" + re.escape(term[2:]) + r"(?![\w])")
        return lambda line: rx.search(line) is not None
    return lambda line: term in line


def main(root):
    files = sorted(f for f in os.listdir(root) if f.endswith(".lean"))
    ms = [(t, exp, matcher(t)) for t, exp in TERMS]
    raw_l = {t: 0 for t, _ in TERMS}
    raw_f = {t: 0 for t, _ in TERMS}
    code_l = {t: 0 for t, _ in TERMS}
    code_f = {t: 0 for t, _ in TERMS}
    where = {t: [] for t, _ in TERMS}
    nlines = 0
    for f in files:
        with open(os.path.join(root, f), encoding="utf-8", errors="replace") as fh:
            src = fh.read()
        lines = src.split("\n")
        nlines += src.count("\n")
        code_lines = strip_comments(src).split("\n")
        for t, _, m in ms:
            c = sum(1 for ln in lines if m(ln))
            if c:
                raw_l[t] += c
                raw_f[t] += 1
                if len(where[t]) < 6:
                    where[t].append(f)
            c2 = sum(1 for ln in code_lines if m(ln))
            if c2:
                code_l[t] += c2
                code_f[t] += 1
    print("files:", len(files), "newlines:", nlines)
    print("term | raw lines in files | code lines in files | sheet reports | first files")
    for t, exp, _ in ms:
        print("%-28s | %5d in %4d | %5d in %4d | %-28s | %s" % (
            repr(t), raw_l[t], raw_f[t], code_l[t], code_f[t], exp, ", ".join(where[t][:4])))


if __name__ == "__main__":
    main(sys.argv[1])
