#!/usr/bin/env python3
"""Audit K-22, second audit (run 324): independent rerun of the text searches that the
revised sheet K-22 (section 5.3, search record) reports for the saved Lean files of
github.com/openai/math at commit 0a7d702ba75db81ba09de7600adeefcd637588c1, folder
lean/OAI/Hierarchy/. Also variants of the sheet's terms (other spacing, Nat.log).

Files are read as text only; nothing is built, run or imported. One file in memory at a
time. For each term: lines and files containing it in the raw text, and in the text with
`--` line comments and `/- -/` block comments removed ("code").
A term is a case-sensitive substring; a term written "w:<t>" is a whole word (regex \\b).

Usage: python3 -I audit_K-22_second_leansearch.py <lean/OAI/Hierarchy directory>
"""
import os
import re
import sys

TERMS = [
    # the sheet's terms, with the counts it reports (lines in files, raw; code if given)
    ("sorry", "0"), ("w:axiom", "1 in 1; code 0"), ("SpectralPlacementPrices", "89 in 46"),
    ("log (2", "9 in 3"), ("w:sqrt", "162 in 58"), ("Zariski", "14 in 10; code 9 in 6"),
    ("edgeBoundary", "0"), ("w:boundary", "764 in 262"), ("√", "1"),
    ("1 / 12", "0"), ("1/12", "0"), ("(D + 1) ^ 2", "0"), ("(s + 1) ^ 2", "0"),
    ("4 ^ d", "0"), ("(h + 1) ^", "0"), ("factorial", "1"), ("Delta", "39 in 17"),
    ("diagonal", "160 in 59"), ("split", "4397 in 1613"), ("address", "6563 in 2515"),
    ("placement", "7812 in 1727"), ("Placement", "1968 in 973"), ("cluster", "84 in 39"),
    ("scale", "5215 in 1078"), ("dyadic", "900 in 370"), ("w:det", "11 in 2"),
    ("determinant", "0"), ("Matrix.det", "0"), ("w:minor", "5 in 5"), ("w:Minor", "0"),
    ("obstruction", "3 in 2; code 0"), ("flattening", "30 in 17"),
    ("GraphUpperBounds", "2 in 1"), ("GraphBorderNecessity", "5 in 3"),
    ("LowDegreeGraphTheorem", "5 in 5"),
    ("log (Real.log", "0 (part of the sheet's regex)"), ("log(log", "0 (regex)"),
    ("loglog", "0 (regex)"), ("log log", "0 (regex)"),
    # variants (auditor's)
    ("(D+1)^2", "-"), ("(s+1)^2", "-"), ("(d + 1) ^ 2", "-"), ("(d+1)^2", "-"),
    ("(s + 1) * (D + 1)", "-"), ("4^d", "-"), ("(h+1)^", "-"), ("Nat.log 2 (Nat.log", "-"),
    ("log 2 (Nat.log", "-"), ("Real.log (Real.log", "-"), ("logb", "-"), ("w:loglog", "-"),
    ("1 / 6", "-"), ("1 / 3", "-"), ("w:Real.sqrt", "-"),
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
