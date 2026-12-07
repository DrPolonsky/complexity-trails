"""Second audit of H-03: line-by-line comparison of logs.

1. checks/H-03_circuits.log before the rework (commit 0061997) against the current one.
   Every differing line is classified; a P2 line passes when the old count equals the
   new pair count and the rest of the line is unchanged up to the added label
   "(kinds counted over pairs);"; a summary row passes when its first 13 columns equal
   the old 13 columns (the old last column was the pair count under Sym_n).
2. checks/H-03_submodules.log and checks/H-03_orbits.log, before and now: plain diff.
3. checks/audit2_H-03_p2count.log (this audit's independent recount) against the
   summary table of the current checks/H-03_circuits.log.
Run from the repository root: python3 -I checks/audit2_H-03_compare.py
"""
import re
import subprocess
import difflib

OLD = '0061997'


def git_show(path):
    return subprocess.run(['git', 'show', f'{OLD}:{path}'], capture_output=True, text=True,
                          check=True).stdout.split('\n')


def cur(path):
    return open(path).read().split('\n')


def circuits():
    old, new = git_show('checks/H-03_circuits.log'), cur('checks/H-03_circuits.log')
    i = j = 0
    p2_ok = p2_bad = sum_ok = sum_bad = 0
    other = []
    while i < len(old) and j < len(new):
        a, b = old[i], new[j]
        if a == b:
            i += 1; j += 1; continue
        if b.startswith('(P2 pairs:'):
            other.append(f'added line {j + 1}: {b}'); j += 1; continue
        if 'P2 test' in a and 'P2 test' in b:
            mo = re.search(r'larger than their fan-in dim: (\d+)', a)
            mn = re.search(r"larger than the gate's fan-in dim: (\d+); gates with at least one such child orbit: (\d+)", b)
            ra = re.sub(r'^.*?larger than their fan-in dim: \d+', '', a)
            rb = re.sub(r'^.*?gates with at least one such child orbit: \d+', '', b).replace(' (kinds counted over pairs);', '')
            if mo and mn and mo.group(1) == mn.group(1) and ra == rb:
                p2_ok += 1
            else:
                p2_bad += 1; other.append(f'P2 line MISMATCH old {i + 1} / new {j + 1}')
            i += 1; j += 1; continue
        if a.startswith('n | family') and b.startswith('n | family'):
            other.append(f'header line {j + 1} changed: old "...{a[-40:]}" new "...{b[-70:]}"')
            i += 1; j += 1; continue
        ca = [x.strip() for x in a.split('|')]
        cb = [x.strip() for x in b.split('|')]
        if len(ca) == 13 and len(cb) == 16:
            if ca == cb[:13]:
                sum_ok += 1
            else:
                sum_bad += 1; other.append(f'summary row MISMATCH old {i + 1}: {a} / new {b}')
            i += 1; j += 1; continue
        other.append(f'UNCLASSIFIED old {i + 1}: {a!r} / new {j + 1}: {b!r}')
        i += 1; j += 1
    print(f'[C] old {len(old)} lines, new {len(new)} lines; unmatched tail old {len(old) - i}, new {len(new) - j}')
    print(f'[C] P2 lines differing only in label, pair count unchanged: {p2_ok}; mismatched: {p2_bad}')
    print(f'[C] summary rows with old 13 columns unchanged and 3 columns added: {sum_ok}; mismatched: {sum_bad}')
    for o in other:
        print('[C]', o)


def plain(path, tag):
    old, new = git_show(path), cur(path)
    d = [l for l in difflib.unified_diff(old, new, lineterm='', n=0) if not l.startswith(('---', '+++', '@@'))]
    print(f'{tag} {len(d)} differing lines (- old, + new):')
    for l in d:
        print(f'{tag}   {l}')


def recount():
    mine = {}
    for l in cur('checks/audit2_H-03_p2count.log'):
        c = [x.strip() for x in l.split('|')]
        if len(c) == 15 and c[0].isdigit():
            n, f, g, s, fd, oS, cS, pS, prS, pgS, oA, cA, pA, prA, pgA = c
            mine[(n, f)] = (g, s, fd, oS, cS, pS, prS, pgS, oA, cA, pA, prA, pgA)
    cnt = bad = 0
    for l in cur('checks/H-03_circuits.log'):
        c = [x.strip() for x in l.split('|')]
        if len(c) == 16 and c[0].isdigit() and (c[0], c[1]) in mine:
            n, f, g, oS, oA, s, fd, rfd, cS, pS, cA, pA, prS, pgS, prA, pgA = c
            theirs = (g, s, fd, oS, cS, pS, prS, pgS, oA, cA, pA, prA, pgA)
            cnt += 1
            if theirs != mine[(n, f)]:
                bad += 1; print(f'[R] MISMATCH n={n} {f}: builder {theirs} audit2 {mine[(n, f)]}')
    print(f'[R] rows of the builder summary compared with the independent recount: {cnt} (13 fields each); mismatches: {bad}')


if __name__ == '__main__':
    circuits()
    plain('checks/H-03_submodules.log', '[S]')
    plain('checks/H-03_orbits.log', '[O]')
    recount()
