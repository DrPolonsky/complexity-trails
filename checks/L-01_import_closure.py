"""Import closure of given modules inside one source tree (data only, nothing executed).
Usage: python3 -I closure.py <repo_root> <prefix> <Module> [<Module> ...]"""
import os, re, sys
root, prefix, mods = sys.argv[1], sys.argv[2], sys.argv[3:]
imp = re.compile(r'^\s*(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?([A-Za-z0-9_.«»]+)', re.M)
seen, ext, todo, lines = set(), {}, list(mods), 0
while todo:
    m = todo.pop()
    if m in seen: continue
    seen.add(m)
    p = os.path.join(root, *m.split('.')) + '.lean'
    if not os.path.exists(p): continue
    src = open(p, encoding='utf-8', errors='replace').read()
    lines += src.count('\n')
    for d in imp.findall(src):
        if d.startswith(prefix + '.') or d == prefix: todo.append(d)
        else:
            ext[d.split('.')[0]] = ext.get(d.split('.')[0], 0) + 1
            if d.startswith('Cslib'): print('  cslib import:', d)
print('modules in closure:', len(seen), 'lines:', lines)
print('external import roots:', dict(sorted(ext.items())))
