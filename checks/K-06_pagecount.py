"""K-06: typeset the body of notes/k/K-06-bridge-needed.md (parts 1 to 7, up to
"## Annex A") and count its pages.

Layout: LaTeX article, 11pt, A4, 2.5 cm margins, tables in \\small. A minimal
Markdown-to-LaTeX conversion: headings, paragraphs, bullet and numbered lists, pipe
tables, display math, inline math, bold, italics. Run from the repository root:
    python3 checks/K-06_pagecount.py <scratch dir>
It writes body.tex and body.pdf into <scratch dir> and prints the page count.
"""
import re
import subprocess
import sys
from pathlib import Path

NOTE = Path("notes/k/K-06-bridge-needed.md")


def esc_text(s):
    # escape LaTeX specials outside math; keep math segments as they are
    parts = re.split(r"(\$\$.*?\$\$|\$[^$]*\$)", s)
    out = []
    for p in parts:
        if p.startswith("$"):
            out.append(p)
            continue
        p = p.replace("\\", r"\textbackslash{}")
        for a, b in (("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_")):
            p = p.replace(a, b)
        p = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", p)
        p = re.sub(r"\*(.+?)\*", r"\\emph{\1}", p)
        p = re.sub(r"`(.+?)`", r"\\texttt{\1}", p)
        p = p.replace('"', "''")
        out.append(p)
    return "".join(out)


def convert(lines):
    tex = []
    i = 0
    in_list = None
    while i < len(lines):
        ln = lines[i].rstrip("\n")
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [r.strip("|").split(" | ") for r in rows if not re.match(r"^\|\s*-", r)]
            ncol = len(cells[0])
            tex.append(r"{\small\noindent\begin{tabularx}{\linewidth}{" + "X" * ncol + "}")
            for c in cells:
                c = (c + [""] * ncol)[:ncol]
                tex.append(" & ".join(esc_text(x.strip()) for x in c) + r" \\ \hline")
            tex.append(r"\end{tabularx}}" + "\n")
            continue
        if in_list and not (ln.startswith("- ") or re.match(r"^\d+\. ", ln) or ln.startswith("  ")):
            tex.append(r"\end{%s}" % in_list)
            in_list = None
        if ln.startswith("### "):
            tex.append(r"\subsection*{" + esc_text(ln[4:]) + "}" + r"\typeout{K06SEC page \thepage: " + ln[4:12].replace("$", "") + "}")
        elif ln.startswith("## "):
            tex.append(r"\section*{" + esc_text(ln[3:]) + "}" + r"\typeout{K06SEC page \thepage: " + ln[3:12].replace("$", "") + "}")
        elif ln.startswith("# "):
            tex.append(r"{\Large\bfseries " + esc_text(ln[2:]) + r"\par}\medskip")
        elif ln.startswith("- "):
            if in_list != "itemize":
                tex.append(r"\begin{itemize}")
                in_list = "itemize"
            tex.append(r"\item " + esc_text(ln[2:]))
        elif re.match(r"^\d+\. ", ln):
            if in_list != "enumerate":
                tex.append(r"\begin{enumerate}")
                in_list = "enumerate"
            tex.append(r"\item " + esc_text(re.sub(r"^\d+\. ", "", ln)))
        elif ln.startswith("$$"):
            tex.append(r"\[" + ln.strip("$") + r"\]")
        elif ln.strip() == "---":
            pass
        else:
            tex.append(esc_text(ln))
        i += 1
    if in_list:
        tex.append(r"\end{%s}" % in_list)
    return "\n".join(tex)


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    lines = NOTE.read_text(encoding="utf-8").splitlines(True)
    end = next(k for k, l in enumerate(lines) if l.startswith("## Annex A"))
    body = convert(lines[:end])
    doc = (
        "\\documentclass[11pt,a4paper]{article}\n"
        "\\usepackage[margin=2.5cm]{geometry}\n"
        "\\usepackage{amsmath,amssymb,tabularx}\n"
        "\\usepackage{fontspec}\n"
        "\\setlength{\\parindent}{0pt}\\setlength{\\parskip}{4pt}\n"
        "\\begin{document}\n" + body +
        "\n\\par\\typeout{K06END page \\thepage: used \\the\\pagetotal\\space of \\the\\pagegoal}"
        "\n\\end{document}\n"
    )
    (out / "body.tex").write_text(doc, encoding="utf-8")
    r = subprocess.run(
        ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "body.tex"],
        cwd=out, capture_output=True, text=True,
    )
    log = (out / "body.log").read_text(errors="replace")
    m = re.search(r"Output written on body\.pdf \((\d+) pages?", log)
    errors = [l for l in log.splitlines() if l.startswith("!")]
    print("xelatex exit code:", r.returncode)
    print("LaTeX errors:", len(errors))
    for e in errors[:10]:
        print("  ", e)
    print("lines of the note typeset (body):", end)
    for sec in re.findall(r"K06SEC page (\d+): ([^\n]*)", log):
        print("section on page", sec[0] + ":", sec[1])
    for e in re.findall(r"K06END page (\d+): ([^\n]*)", log):
        print("end of body on page", e[0] + ":", e[1])
    print("pages:", m.group(1) if m else "not found")


if __name__ == "__main__":
    main()
