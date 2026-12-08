# Issue L-08 (adapted from checks/L-07_decls.py). Compare the statement-stage copy of
# InputGraph.lean with the final file,
# declaration by declaration, with comments and whitespace removed.
# Theorems: statement text up to the first ':='. Other declarations: full text.
# Also compares the import lines, and prints SHA-256 hashes of both copies.
# Usage: python3 L-08_decls.py OLD_DIR NEW_DIR (each holding InputGraph.lean)
import re, sys, os, hashlib
old_dir, new_dir = sys.argv[1], sys.argv[2]
KW = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*'
                r'(def|theorem|lemma|abbrev|structure|instance|class|inductive|opaque|axiom)\b')
def strip_comments(s):
    s = re.sub(r'/-.*?-/', '', s, flags=re.S)
    return re.sub(r'--[^\n]*', '', s)
def norm(s): return ' '.join(s.split())
def blocks(text):
    out, cur, ns = [], None, []
    for ln in text.split('\n'):
        top = not ln.startswith((' ', '\t')) and ln.strip() != ''
        if top:
            if cur: out.append(cur); cur = None
            m = re.match(r'^namespace\s+(\S+)', ln)
            if m: ns.append(m.group(1))
            if re.match(r'^end\b', ln) and ns: ns.pop()
            if KW.match(ln): cur = (list(ns), [ln])
        elif cur is not None:
            cur[1].append(ln)
    if cur: out.append(cur)
    res = {}
    for nsl, b in out:
        t = strip_comments('\n'.join(b))
        kind = KW.match(b[0]).group(1)
        mm = re.match(r'^.*?\b' + kind + r'\s+([^\s:({\[]+)', b[0])
        name = '.'.join(nsl[1:] + [mm.group(1)]) if mm else norm(b[0])
        res[(kind, name)] = t
    return res
def stmt(kind, t):
    if kind in ('theorem', 'lemma'):
        i = t.find(':=')
        return norm(t[:i] if i >= 0 else t)
    return norm(t)
tot = bad = 0
for f in ['InputGraph']:
    a = open(os.path.join(old_dir, f + '.lean')).read()
    b = open(os.path.join(new_dir, f + '.lean')).read()
    print(f, 'sha256 old', hashlib.sha256(a.encode()).hexdigest())
    print(f, 'sha256 new', hashlib.sha256(b.encode()).hexdigest())
    ia = [l for l in a.split('\n') if 'import' in l and not l.startswith(('--', ' '))]
    ib = [l for l in b.split('\n') if 'import' in l and not l.startswith(('--', ' '))]
    print(f, 'imports', 'equal' if ia == ib else 'DIFFER: %s -> %s' % (ia, ib))
    A, B = blocks(a), blocks(b)
    for key, t in A.items():
        tot += 1
        if key not in B:
            print('MISSING', f, *key); bad += 1
        elif stmt(key[0], t) != stmt(key[0], B[key]):
            print('CHANGED', f, *key); bad += 1
    new = [k for k in B if k not in A]
    print(f, 'new declarations (%d):' % len(new), ', '.join('%s %s' % k for k in new))
print('old declarations compared: %d; changed or missing: %d' % (tot, bad))
