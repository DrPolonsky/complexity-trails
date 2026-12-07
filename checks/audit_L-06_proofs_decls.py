# Compare the reviewed declarations with the current ones, declaration by declaration.
import re, sys, os
rev, cur = sys.argv[1], sys.argv[2]
KW = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(def|theorem|lemma|abbrev|structure|instance|class|inductive|opaque|axiom)\b')
def strip_comments(s):
    s = re.sub(r'/-.*?-/', '', s, flags=re.S)
    s = re.sub(r'--[^\n]*', '', s)
    return s
def blocks(text):
    lines = text.split('\n'); out = []; cur = None
    for ln in lines:
        top = not ln.startswith((' ', '\t')) and ln.strip() != ''
        if top:
            if cur: out.append(cur); cur = None
            m = KW.match(ln)
            if m: cur = [ln]
        elif cur is not None:
            cur.append(ln)
    if cur: out.append(cur)
    res = {}
    for b in out:
        t = strip_comments('\n'.join(b))
        kind = KW.match(b[0]).group(1)
        mm = re.match(r'^.*?\b' + kind + r'\s+([^\s:({\[]+)', b[0])
        name = mm.group(1) if mm else norm(b[0])
        res[(kind, name)] = t
    return res
def norm(s): return ' '.join(s.split())
def sig(t):
    # statement: text up to the first ':=' at depth 0 (or 'where')
    i = t.find(':=');
    return norm(t[:i] if i >= 0 else t)
tot = 0; bad = 0
for f in ['Cube', 'Objects', 'Points', 'Entries', 'Sizes']:
    R = blocks(open(os.path.join(rev, f + '.lean')).read())
    C = blocks(open(os.path.join(cur, f + '.lean')).read())
    for (k, nm), t in R.items():
        tot += 1
        if (k, nm) not in C:
            print('MISSING', f, k, nm); bad += 1; continue
        c = C[(k, nm)]
        if k in ('theorem', 'lemma'):
            if sig(t) != sig(c):
                print('STATEMENT CHANGED', f, nm); print(' rev:', sig(t)); print(' cur:', sig(c)); bad += 1
        else:
            if norm(t) != norm(c):
                print('DEFINITION CHANGED', f, k, nm); print(' rev:', norm(t)); print(' cur:', norm(c)); bad += 1
    new = [x for x in C if x not in R]
    print(f, 'reviewed decls:', len(R), 'current decls:', len(C), 'new:', [f"{k} {n}" for k, n in new])
print('checked', tot, 'reviewed declarations;', bad, 'differences')
