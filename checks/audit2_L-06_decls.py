# Audit 2 of the L-06 proofs: compare the reviewed files (commit 619972e, read from the object
# store by audit_L-06_proofs_readobj.py) with the current files, declaration by declaration.
# Theorems: text up to the first ':='. Other declarations: full text. Comments and whitespace removed.
# Names are qualified by the enclosing namespaces. Imports and other top-level commands are compared.
import re, sys, os, hashlib
rev, cur = sys.argv[1], sys.argv[2]
KW = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(def|theorem|lemma|abbrev|structure|instance|class|inductive|opaque|axiom)\b')
def strip_comments(s):
    s = re.sub(r'/-.*?-/', '', s, flags=re.S)
    return re.sub(r'--[^\n]*', '', s)
def norm(s): return ' '.join(s.split())
def parse(text):
    text = strip_comments(text)
    decls, other, ns = {}, [], []
    cur = None
    def close():
        nonlocal cur
        if cur:
            t = '\n'.join(cur[2]); decls[cur[0]] = (cur[1], t)
        cur = None
    for ln in text.split('\n'):
        top = ln.strip() != '' and not ln.startswith((' ', '\t'))
        if not top:
            if cur is not None: cur[2].append(ln)
            continue
        close()
        m = re.match(r'namespace (\S+)', ln)
        if m: ns.append(m.group(1)); other.append(norm(ln)); continue
        m = re.match(r'end(?:\s+(\S+))?\s*$', ln)
        if m:
            if m.group(1) and ns and ns[-1] == m.group(1): ns.pop()
            other.append(norm(ln)); continue
        m = KW.match(ln)
        if m:
            kind = m.group(1)
            mm = re.match(r'^.*?\b' + kind + r'\s+([^\s:({\[]+)', ln)
            nm = mm.group(1) if mm else 'anon:' + norm(ln)
            q = '.'.join(ns + [nm]); cur = [q, kind, [ln]]; continue
        other.append(norm(ln))
    close()
    return decls, other
def sig(t):
    i = t.find(':=')
    return norm(t[:i] if i >= 0 else t)
tot = bad = 0
for f in ['Cube', 'Objects', 'Points', 'Entries', 'Sizes']:
    a = open(os.path.join(rev, f + '.lean')).read(); b = open(os.path.join(cur, f + '.lean')).read()
    print(f'## {f}: sha256 reviewed {hashlib.sha256(a.encode()).hexdigest()[:16]}..., current {hashlib.sha256(b.encode()).hexdigest()[:16]}...')
    R, Ro = parse(a); C, Co = parse(b)
    for q, (k, t) in R.items():
        tot += 1
        if q not in C: print('  MISSING', k, q); bad += 1; continue
        k2, t2 = C[q]
        if k2 != k: print('  KIND CHANGED', q, k, k2); bad += 1; continue
        if k in ('theorem', 'lemma'):
            if sig(t) != sig(t2): print('  STATEMENT CHANGED', q, '\n   rev:', sig(t), '\n   cur:', sig(t2)); bad += 1
        elif norm(t) != norm(t2):
            print('  DEFINITION CHANGED', k, q, '\n   rev:', norm(t), '\n   cur:', norm(t2)); bad += 1
    imp_r = [x for x in Ro if 'import' in x]; imp_c = [x for x in Co if 'import' in x]
    print('  imports equal:', imp_r == imp_c, '' if imp_r == imp_c else (imp_r, imp_c))
    oth_r = [x for x in Ro if 'import' not in x]; oth_c = [x for x in Co if 'import' not in x]
    added = [x for x in oth_c if x not in oth_r]
    print('  other top-level commands added:', added)
    new = [(C[q][0], q) for q in C if q not in R]
    print(f'  reviewed decls {len(R)}, current decls {len(C)}, new {len(new)}')
    for k, q in new: print('    new', k, q)
print(f'checked {tot} reviewed declarations; {bad} differences')
