"""K-06: spare room on the last page of the body. Takes the body.tex written by
checks/K-06_pagecount.py and adds vertical space at the top of page 1, by bisection, until
a fifth page appears. Usage: python3 checks/K-06_pagespare.py <dir>/body.tex <work dir>"""
import re, subprocess, sys, shutil
from pathlib import Path
src = Path(sys.argv[1]); work = Path(sys.argv[2]); work.mkdir(exist_ok=True)
tex = src.read_text()
def pages(x):
    t = tex.replace("\\begin{document}\n", "\\begin{document}\n\\vspace*{%dpt}\n" % x, 1)
    (work/"o.tex").write_text(t)
    subprocess.run(["xelatex","-interaction=nonstopmode","o.tex"],cwd=work,capture_output=True)
    m = re.search(r"Output written on o\.pdf \((\d+) page", (work/"o.log").read_text(errors="replace"))
    return int(m.group(1))
lo, hi = 0, 2000
if pages(0) > 4: print("over"); sys.exit()
while hi - lo > 5:
    mid = (lo+hi)//2
    if pages(mid) > 4: hi = mid
    else: lo = mid
print("spare about", lo, "pt (about", round(lo/13.6), "lines at 11pt)")
