"""A-08, fourth scout run: full-text term search in three sources.

Usage:
    python3 -I checks/A-08_scout4_fulltext_search.py <pdf_dir> <scratch_dir>

<pdf_dir> holds the three PDFs named below (the repository's sources/pdf).
<scratch_dir> is an empty folder for the extracted text; nothing is run from it.

Each PDF is extracted page by page with Ghostscript (txtwrite device). Each page
is normalised: invalid UTF-8 replaced, ligatures expanded, lower case, all
whitespace removed (the extraction often drops spaces between words). Each term is
normalised the same way and counted per page. Pages are PDF pages.
"""

import os
import subprocess
import sys

SOURCES = [
    ("SCH", "Schalthoefer-2019-PhD-thesis-choiceless-computation-and-logic-RWTH-780280.pdf"),
    ("PAK", "Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-Pakusa16.pdf"),
    ("PSS", "Pakusa-Schalthoefer-Selman-2018-definability-CFI-CPT-TOCL19-published-ACM.pdf"),
]

TERMS = [
    # asked for in the dispatch
    "hypercube", "cube", "unordered", "CFI", "Cai", "degree", "logarithm",
    "linear degree", "open", "conjecture", "symmetric", "dynamic programming",
    "decomposition", "treewidth", "tree-width",
    # German equivalents (only the abstracts are in German)
    "Würfel", "Hyperwürfel", "ungeordnet", "offen", "Vermutung", "Zerlegung",
    # further terms for the construction and for the hypotheses
    "subcube", "Q_n", "n-dimensional", "logarithmic degree", "maximal degree",
    "large degree", "bounded degree", "three-regular", "cubic", "torsor",
    "halv", "parallel edges", "all decompositions", "all possible decompositions",
    "for some (all)", "union over",
]

LIG = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"}


def norm(s):
    for k, v in LIG.items():
        s = s.replace(k, v)
    return "".join(s.lower().split())


def page_count(pdf):
    out = subprocess.run(
        ["gs", "-q", "-dNODISPLAY", "-dNOSAFER", "-c",
         "(%s) (r) file runpdfbegin pdfpagecount = quit" % pdf],
        capture_output=True, text=True, check=True).stdout
    return int(out.strip().split()[-1])


def extract(pdf, outdir):
    os.makedirs(outdir, exist_ok=True)
    n = page_count(pdf)
    pages = []
    for p in range(1, n + 1):
        f = os.path.join(outdir, "p%03d.txt" % p)
        subprocess.run(
            ["gs", "-q", "-dSAFER", "-dNOPAUSE", "-dBATCH", "-sDEVICE=txtwrite",
             "-dFirstPage=%d" % p, "-dLastPage=%d" % p, "-sOutputFile=" + f, pdf],
            capture_output=True, check=True)
        with open(f, "rb") as fh:
            pages.append(norm(fh.read().decode("utf-8", errors="replace")))
    return pages


def main():
    pdf_dir, scratch = sys.argv[1], sys.argv[2]
    for tag, name in SOURCES:
        pdf = os.path.join(pdf_dir, name)
        pages = extract(pdf, os.path.join(scratch, tag))
        empty = [i + 1 for i, t in enumerate(pages) if len(t) < 50]
        print("== %s  %s" % (tag, name))
        print("   pages: %d; pages with (almost) no text layer: %s" % (len(pages), empty))
        for term in TERMS:
            t = norm(term)
            hits = [(i + 1, pg.count(t)) for i, pg in enumerate(pages) if t in pg]
            total = sum(c for _, c in hits)
            print("   %-28s %4d  pages %s" % (term, total, [p for p, _ in hits]))
        print()


if __name__ == "__main__":
    main()
