"""Count tokens in Lean files after removing comments and string literals.
Usage: python3 -I count_tokens.py <root> <token> [<token> ...]"""
import os, re, sys

def strip(src):
    out = []; i = 0; n = len(src); depth = 0
    while i < n:
        if depth > 0:
            if src.startswith('/-', i): depth += 1; i += 2; continue
            if src.startswith('-/', i): depth -= 1; i += 2; continue
            if src[i] == '\n': out.append('\n')
            i += 1; continue
        if src.startswith('/-', i): depth = 1; i += 2; continue
        if src.startswith('--', i):
            j = src.find('\n', i); i = n if j < 0 else j; continue
        if src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == '\\' else 1
            out.append('""'); i = j + 1; continue
        if src[i] == "'" and i + 2 < n and src[i+2] == "'":
            out.append("' '"); i += 3; continue
        out.append(src[i]); i += 1
    return ''.join(out)

root = sys.argv[1]; toks = sys.argv[2:]
hits = {t: [] for t in toks}
for dp, dn, fn in os.walk(root):
    if '/.lake' in dp or '/.git' in dp: continue
    for f in fn:
        if not f.endswith('.lean'): continue
        p = os.path.join(dp, f)
        code = strip(open(p, encoding='utf-8', errors='replace').read())
        for ln, line in enumerate(code.split('\n'), 1):
            for t in toks:
                for _ in re.finditer(r'(?<![A-Za-z0-9_.])' + re.escape(t) + r'(?![A-Za-z0-9_])', line):
                    hits[t].append((os.path.relpath(p, root), ln))
for t in toks:
    print(f'{t}: {len(hits[t])}')
    files = {}
    for p, ln in hits[t]: files[p] = files.get(p, 0) + 1
    for p, c in sorted(files.items()): print(f'   {c}  {p}')
