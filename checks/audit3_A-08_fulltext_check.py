"""A-08, third audit: independent full-text check of three sources (and Pago 2401.07147).

Usage:
    python3 -I checks/audit3_A-08_fulltext_check.py <pdf_dir> <empty_scratch_dir>

Independent of checks/A-08_scout4_fulltext_search.py:
- Ghostscript txtwrite, one call per page (same extractor; no other is installed);
- matching by regular expressions over the raw page text, with optional whitespace
  between every character of the pattern (instead of deleting all whitespace), so
  that a hit must occur in order but may be split by the extractor;
- a second, wider list of terms aimed at hypotheses that could reach hypercubes
  (vertex-transitive, Hamming, {0,1}^n, n-cube, grid, logarithmic, polylog,
  sufficiently large, exponential size, padding, colour class) and at the
  construction (subcube, halving, parallel, torsor, union over, all splits);
- for each hit, the page and 70 characters of context are printed, so that each
  hit can be read; nothing is inferred from counts alone.

Pages are PDF pages. For Pakusa printed = PDF - 8; for PSS printed 7:N = PDF N;
for Schalthoefer printed = PDF.
"""

import os
import re
import subprocess
import sys

SOURCES = [
    ("PSS", "Pakusa-Schalthoefer-Selman-2018-definability-CFI-CPT-TOCL19-published-ACM.pdf"),
    ("SCH", "Schalthoefer-2019-PhD-thesis-choiceless-computation-and-logic-RWTH-780280.pdf"),
    ("PAK", "Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-Pakusa16.pdf"),
    ("PAGO21", "Pago-2024-choiceless-computation-symmetry-limitations-arXiv2401.07147.pdf"),
]

TERMS = [
    "hypercube", "cube", "subcube", "n-cube", "Hamming", "vertex-transitive",
    "vertex transitive", "Cayley", "grid", "torus", "product graph",
    "logarithmic degree", "degree log", "log |V|", "logarithmic size",
    "polylog", "sufficiently large", "exponential size", "large enough",
    "padding", "linear maximal degree", "maximal degree", "large degree",
    "vertex of degree", "colour classes of", "unordered", "general graphs",
    "arbitrary graphs", "remains open", "is open", "still open", "open question",
    "open problem", "three-regular", "cubic", "bounded degree",
    "halving", "halves", "parallel", "torsor", "union over", "all splits",
    "all decompositions", "all possible decompositions", "any decomposition",
    "for some (all)", "dynamic programming", "subsets of V",
]

LIG = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"}


def clean(s):
    for k, v in LIG.items():
        s = s.replace(k, v)
    return s


def pattern(term):
    chars = [c for c in term if not c.isspace()]
    return re.compile(r"\s*".join(re.escape(c) for c in chars), re.IGNORECASE)


def page_count(pdf):
    out = subprocess.run(
        ["gs", "-q", "-dNODISPLAY", "-dNOSAFER", "-c",
         "(%s) (r) file runpdfbegin pdfpagecount = quit" % pdf],
        capture_output=True, text=True, check=True).stdout
    return int(out.strip().split()[-1])


def extract(pdf, outdir):
    os.makedirs(outdir, exist_ok=True)
    pages = []
    for p in range(1, page_count(pdf) + 1):
        f = os.path.join(outdir, "page%04d.txt" % p)
        subprocess.run(
            ["gs", "-q", "-dSAFER", "-dNOPAUSE", "-dBATCH", "-sDEVICE=txtwrite",
             "-dFirstPage=%d" % p, "-dLastPage=%d" % p, "-sOutputFile=" + f, pdf],
            capture_output=True, check=True)
        with open(f, "rb") as fh:
            pages.append(clean(fh.read().decode("utf-8", errors="replace")))
    return pages


def main():
    pdf_dir, scratch = sys.argv[1], sys.argv[2]
    for tag, name in SOURCES:
        pages = extract(os.path.join(pdf_dir, name), os.path.join(scratch, tag))
        print("== %s  %s  (%d pages)" % (tag, name, len(pages)))
        for term in TERMS:
            pat = pattern(term)
            hits = []
            for i, pg in enumerate(pages):
                for m in pat.finditer(pg):
                    a, b = max(0, m.start() - 70), min(len(pg), m.end() + 70)
                    ctx = " ".join(pg[a:b].split())
                    hits.append((i + 1, ctx))
            print("  [%s] %d hit(s)" % (term, len(hits)))
            for p, ctx in hits:
                print("     p%d: %s" % (p, ctx))
        print()


if __name__ == "__main__":
    main()
