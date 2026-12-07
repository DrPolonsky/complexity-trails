"""Independent counter: strip Lean comments (nested /- -/, --) and string literals,
then count tokens. Also report raw matches and where they sit."""
import os, re, sys
from collections import Counter, defaultdict

def strip(src):
    out = []
    i, n = 0, len(src)
    depth = 0
    while i < n:
        c = src[i]
        if depth > 0:
            if src.startswith('/-', i):
                depth += 1; i += 2; continue
            if src.startswith('-/', i):
                depth -= 1; i += 2; continue
            out.append('\n' if c == '\n' else ' '); i += 1; continue
        if src.startswith('/-', i):
            depth = 1; i += 2; continue
        if src.startswith('--', i):
            j = src.find('\n', i)
            if j < 0: j = n
            out.append(' ' * (j - i)); i = j; continue
        if c == '"':
            # string literal with escapes
            j = i + 1
            while j < n and src[j] != '"':
                if src[j] == '\\': j += 2
                else: j += 1
            seg = src[i:j+1]
            out.append(''.join('\n' if ch == '\n' else ' ' for ch in seg)); i = j + 1; continue
        if c == "'" and i + 2 < n and src[i+2] == "'" and src[i+1] != '\\':
            out.append('   '); i += 3; continue
        if c == "'" and i + 3 < n and src[i+1] == '\\' and src[i+3] == "'":
            out.append('    '); i += 4; continue
        out.append(c); i += 1
    return ''.join(out)

PATS = {
    'native_decide': re.compile(r'(?<![\w.])native_decide(?![\w])'),
    'decide_native': re.compile(r'decide\s*\+\s*native|native\s*:=\s*true'),
    'ofReduceBool': re.compile(r'ofReduceBool|trustCompiler'),
    'sorry': re.compile(r'(?<![\w.])sorry(?![\w])'),
    'admit': re.compile(r'(?<![\w.])admit(?![\w])'),
    'axiom_decl': re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*axiom\s', re.M),
}

root = sys.argv[1]
counts = Counter(); files = defaultdict(Counter); raw = Counter()
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d not in ('.git', '.lake')]
    for f in fn:
        if not f.endswith('.lean'): continue
        p = os.path.join(dp, f)
        try: s = open(p, encoding='utf-8').read()
        except Exception as e: print('ERR', p, e); continue
        raw['native_decide'] += len(re.findall(r'native_decide', s))
        t = strip(s)
        for k, pat in PATS.items():
            m = pat.findall(t)
            if m:
                counts[k] += len(m); files[k][os.path.relpath(p, root)] += len(m)
print('root', root)
print('raw substring native_decide:', raw['native_decide'])
for k in PATS:
    print(k, counts[k], dict(sorted(files[k].items())) if counts[k] < 40 else f'{len(files[k])} files')
