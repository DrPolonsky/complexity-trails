#!/usr/bin/env python3
"""Audit K-22 (run 304): text search of the saved Lean files of github.com/openai/math
(commit 0a7d702ba7), directory lean/OAI/Hierarchy/, for the declaration names that the
statement sheet K-22 (section 5.3) reports, and for `sorry`, `admit`, `axiom`.

The files are read as text only. Nothing is built, run or imported. One file in memory
at a time (largest file about 0.1 MB).

Usage: python3 -I audit_K-22_leannames.py <lean/OAI/Hierarchy directory> <file with names>
The names file has lines "<name> <expected file or ->".
"""
import os
import re
import sys

DECL = r"(?:theorem|lemma|def|abbrev|structure|class|inductive|instance|noncomputable def|opaque)"


def strip_comments(src):
    # remove block comments (incl. doc comments) and line comments; nesting ignored
    src = re.sub(r"/-.*?-/", " ", src, flags=re.S)
    src = re.sub(r"--[^\n]*", " ", src)
    return src


def main(root, names_file):
    names = []
    with open(names_file, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            n, f = line.split()
            names.append((n, f))
    files = sorted(f for f in os.listdir(root) if f.endswith(".lean"))
    print("files:", len(files))
    found = {n: [] for n, _ in names}
    pats = {}
    for n, _ in names:
        last = n.split(".")[-1]
        # declaration of n, possibly written with a namespace prefix
        pats[n] = re.compile(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*"
                             + DECL + r"\s+(?:[\w.]*\.)?" + re.escape(last) + r"(?![\w'])")
    sorry_files, admit_files, axiom_decl, axiom_word = [], [], [], []
    gub = []  # occurrences of GraphUpperBounds / GraphBorderNecessity in code
    for f in files:
        with open(os.path.join(root, f), encoding="utf-8", errors="replace") as fh:
            src = fh.read()
        code = strip_comments(src)
        for n, _ in names:
            if pats[n].search(src):
                found[n].append(f)
        if re.search(r"\bsorry\b", code):
            sorry_files.append(f)
        if re.search(r"\badmit\b", code):
            admit_files.append(f)
        if re.search(r"(?m)^\s*(?:private\s+|protected\s+)?axiom\s", code):
            axiom_decl.append(f)
        if re.search(r"\baxiom\b", src):
            axiom_word.append(f)
        for m in re.finditer(r"\b(GraphUpperBounds|GraphBorderNecessity)\b", code):
            ln = code.count("\n", 0, m.start()) + 1
            line = code.splitlines()[ln - 1].strip()
            gub.append((f, ln, line[:150]))
    print("\n# declarations")
    for n, exp in names:
        fs = found[n]
        ok = (exp == "-" and not fs) or (exp in fs)
        print(("OK  " if ok else "DIFF"), n, "expected:", exp, "found in:", fs[:6], "(%d)" % len(fs))
    print("\n# sorry in code (comments stripped):", len(sorry_files), sorry_files[:10])
    print("# admit in code:", len(admit_files), admit_files[:10])
    print("# axiom declarations:", len(axiom_decl), axiom_decl[:10])
    print("# files with the word axiom anywhere:", len(axiom_word), axiom_word[:10])
    print("\n# GraphUpperBounds / GraphBorderNecessity in code:", len(gub))
    for f, ln, line in gub:
        print("  %s:%d: %s" % (f, ln, line))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
