# Is AND<>XOR computed by the one-function tree of K-05's shape when constant leaves
# are also allowed (K-05, 1.1 allows constant leaves)? 16 g x 8 types x 4^4 leaf labels.
import itertools
F2 = list(itertools.product((0, 1), repeat=4))
ev = lambda h, a, b: h[2 * a + b]
tt = lambda f: tuple(f(*x) for x in itertools.product((0, 1), repeat=4))
Lf = lambda v, s: v if s == 0 else (1 - v if s == 1 else s - 2)
trees = set()
for g in F2:
    for t in itertools.product((0, 1), repeat=3):
        for p in itertools.product(range(4), repeat=4):
            trees.add(tt(lambda a, b, c, d: ev(g, ev(g, Lf(a, p[0]), Lf(b, p[1])) ^ t[1],
                                              ev(g, Lf(c, p[2]), Lf(d, p[3])) ^ t[2]) ^ t[0]))
AND, XOR = (0, 0, 0, 1), (0, 1, 1, 0)
ax = tt(lambda a, b, c, d: ev(AND, ev(XOR, a, b), ev(XOR, c, d)))
print("with constant leaves allowed:", len(trees), "functions; AND<>XOR computed:", ax in trees)
