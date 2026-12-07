"""Audit H-01: recompute the shared theorem counter of Pago 2023 (arXiv 2302.05426v1)
from its TeX source, independently of the scout's work.

Usage: python3 -I audit_H-01_numbering.py <path/to/fullVersion.tex>

Rules (from lipics-v2021.cls with option thm-restate): theorem, lemma, corollary,
proposition, definition, example, remark, claim, conjecture, observation, note share
one counter. Starred environments do not count. A restatable environment counts once
where it is declared; its later restatement (\\name*) does not count. Text inside
\\begin{comment}...\\end{comment} and after an unescaped % is ignored.
"""
import re
import sys

KINDS = {"theorem", "lemma", "corollary", "proposition", "definition", "example",
         "remark", "claim", "conjecture", "observation", "note", "exercise"}


def strip(tex):
    out = []
    in_comment = False
    for line in tex.splitlines():
        s = line.strip()
        if s.startswith("\\begin{comment}"):
            in_comment = True
            out.append("")
            continue
        if s.startswith("\\end{comment}"):
            in_comment = False
            out.append("")
            continue
        if in_comment:
            out.append("")
            continue
        out.append(re.sub(r"(?<!\\)%.*$", "", line))
    return out


def main(path):
    lines = strip(open(path, encoding="utf-8", errors="replace").read())
    n = 0
    pat = re.compile(r"\\begin\{(restatable)\}(\[[^\]]*\])?\{([a-z]+)\}\{([A-Za-z]+)\}"
                     r"|\\begin\{([a-z]+)\}(\[[^\]]*\])?")
    for i, line in enumerate(lines, 1):
        for m in pat.finditer(line):
            if m.group(1):
                kind = m.group(3)
                opt = m.group(2) or ""
            else:
                kind = m.group(5)
                opt = m.group(6) or ""
            if kind not in KINDS:
                continue
            n += 1
            rest = line[m.end():].strip()
            lab = re.search(r"\\label\{([^}]*)\}", line[m.end():] + " " +
                            (lines[i] if i < len(lines) else ""))
            print(f"{n:3d}  {kind:12s} line {i:5d}  {opt[:50]:50s} "
                  f"{lab.group(1) if lab else ''}")


if __name__ == "__main__":
    main(sys.argv[1])
