# Audit of L-08: the statement-stage copy of InputGraph.lean (SHA-256 db4660fd..., found in the
# session's scratch folder) against the final file, with the parser of audit2_L-06_decls.py.
# Run: python3 -I audit_L-08_stmt_decls.py <stage copy> <final file> <path to audit2_L-06_decls.py>
import sys, hashlib
old, new, lib = sys.argv[1], sys.argv[2], sys.argv[3]
code = open(lib).read(); code = code[:code.index('tot = bad = 0')]
ns = {'__name__': 'lib'}; sys.argv = ['x', '.', '.']; exec(code, ns)
a, b = open(old).read(), open(new).read()
print('stage copy sha256', hashlib.sha256(a.encode()).hexdigest())
print('final file sha256', hashlib.sha256(b.encode()).hexdigest())
R, Ro = ns['parse'](a); Cd, Co = ns['parse'](b)
bad = 0
for q, (k, t) in R.items():
    if q not in Cd: print('MISSING', q); bad += 1; continue
    k2, t2 = Cd[q]
    if k in ('theorem', 'lemma'):
        if ns['sig'](t) != ns['sig'](t2): print('STATEMENT CHANGED', q); bad += 1
    elif ns['norm'](t) != ns['norm'](t2): print('DEFINITION CHANGED', q); bad += 1
print('imports equal:', [x for x in Ro if 'import' in x] == [x for x in Co if 'import' in x])
print('stage declarations', len(R), '; changed or missing', bad)
print('new declarations:', [q.replace('ComplexityTrails.CFI.Hypercube.', '') for q in Cd if q not in R])
print('sorry in stage copy (code lines):', sum(1 for l in a.split('\n') if l.strip() == 'sorry'))
