"""Auditor of A-08 (second audit): independent recomputation of the numbers that the
Liston deposit (doi 10.5281/zenodo.24048226, zip file checks/referees_0711_out.txt)
records for its 'small endpoint-matching CFI presentations' over Q_m, m = 0..3.
Written from the description in the deposit's docstring, not from its code.
Graph: for each vertex v of Q_m and direction i, two 'feet' (v,i,0), (v,i,1), no edge
between them; for each v the 'configurations' s in {0,1}^m with sum(s) = t(v) mod 2,
joined to the feet (v,i,s_i); for each cube edge {v, v+e_i} the feet (v,i,b), (v+e_i,i,b)
are joined. Even: t = 0. Odd: t(0) = 1, else 0."""
from itertools import product
from collections import defaultdict

def build(m, odd):
    adj = defaultdict(set)
    def edge(a, b):
        adj[a].add(b); adj[b].add(a)
    for v in range(2 ** m):
        for i in range(m):
            for b in (0, 1):
                adj[('F', v, i, b)]
        t = 1 if (odd and v == 0) else 0
        for s in product((0, 1), repeat=m):
            if sum(s) % 2 == t:
                adj[('C', v, s)]
                for i in range(m):
                    edge(('C', v, s), ('F', v, i, s[i]))
        for i in range(m):
            w = v ^ (1 << i)
            for b in (0, 1):
                edge(('F', v, i, b), ('F', w, i, b))
    return adj

def components(adj):
    seen, sizes = set(), []
    for x in adj:
        if x in seen:
            continue
        stack, k = [x], 0
        seen.add(x)
        while stack:
            y = stack.pop(); k += 1
            for z in adj[y]:
                if z not in seen:
                    seen.add(z); stack.append(z)
        sizes.append(k)
    return sorted(sizes)

def six_cycles_through(adj, v):
    # number of 6-cycles through v = (closed simple walks of length 6 from v) / 2
    count = 0
    def walk(path):
        nonlocal count
        x = path[-1]
        if len(path) == 6:
            if v in adj[x]:
                count += 1
            return
        for y in adj[x]:
            if y not in path:
                walk(path + [y])
    walk([v])
    return count // 2

for m in range(4):
    g0, g1 = build(m, False), build(m, True)
    print(m, 'sizes', [len(g0), len(g1)], 'components', [components(g0), components(g1)])
    if m == 3:
        for name, g in (('even', g0), ('odd', g1)):
            per = {x: six_cycles_through(g, x) for x in g}
            total = sum(per.values()) // 6
            conf = sorted({per[x] for x in g if x[0] == 'C'})
            feet = sorted({per[x] for x in g if x[0] == 'F'})
            print('  ', name, 'six_cycles', total, 'config_counts', conf, 'foot_counts', feet)
