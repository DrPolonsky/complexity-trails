"""K-06: spare room on the last page of the body. Takes the body.tex written by
checks/K-06_pagecount.py and adds vertical space after the last line of the body
(\\par\\vspace*{X pt}), by bisection on X in steps of 1 pt, until a fifth page appears.
Changed in the third builder run: the space was added at the top of page 1 before, and
the inserted command itself pushed a full page over (the probe then printed "over").
Usage: python3 checks/K-06_pagespare.py <dir>/body.tex <work dir>"""
import re, subprocess, sys
from pathlib import Path
src = Path(sys.argv[1]); work = Path(sys.argv[2]); work.mkdir(exist_ok=True)
tex = src.read_text()
def pages(x):
    t = tex.replace("\\end{document}", "\\par\\vspace*{%dpt}\n\\end{document}" % x, 1)
    (work/"o.tex").write_text(t)
    subprocess.run(["xelatex","-interaction=nonstopmode","o.tex"],cwd=work,capture_output=True)
    m = re.search(r"Output written on o\.pdf \((\d+) page", (work/"o.log").read_text(errors="replace"))
    return int(m.group(1))
base = pages(0)
print("pages with no space added:", base)
if base > 4:
    print("over four pages"); sys.exit()
lo, hi = 0, 800
while hi - lo > 1:
    mid = (lo+hi)//2
    if pages(mid) > 4: hi = mid
    else: lo = mid
print("spare about", lo, "pt (about", round(lo/13.6, 1), "lines at 11pt)")
