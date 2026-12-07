"""T-05, scout run 2 (7 Dec 2026).

Checks one step of the proof of Proposition 4.10 in Bodirsky, Pakusa, Rydval,
arXiv 2002.09451v1, p. 31, against Definition 4.8 (p. 30) of the same version.

Def. 4.8: M2 is obtained from M1 by transposing the feet of segment g if domains and
relations coincide except: a positive triple t of M1 is positive in M2 iff g is not a
segment of t. Def. 4.3 (p. 29): over each hyperedge exactly four of the eight foot
triples are positive, and any two of them differ in an even number of places, so the
positive triples form one of the two parity classes. M2 is a 3-multipede, so over a
hyperedge containing g its positive triples are the other class, i.e. M1's negative
ones. (Docstring note added in run 3; the code is unchanged.)

The proof says: "every isomorphism M1 -> M2 yields a non-trivial automorphism of M1
... Hence M1 and M2 are non-isomorphic. But then A'x = b' cannot have a solution."

Test: with M1 in standard form (feet (t,a); a triple over a hyperedge is positive iff
its bits sum to 0), the map sigma_g that swaps the two feet of g and fixes everything
else is checked to be an isomorphism M1 -> M2 (it fixes every segment, so it
preserves the order and constants for segments). Then b' is computed for f = id as in
the paragraph above Observation 4.11, and A'x = b' is checked for the solution
x = indicator of {g}.

Hypergraph: Example 4.7 of v1 (= Example 4.20 of v8), segments Z_9, hyperedges
{s, s+2, s+5} mod 9. Also 50 random 3-uniform hypergraphs.
"""
import itertools
import random


def positive_M1(h):
    return {tuple((t, a) for t, a in zip(h, bits))
            for bits in itertools.product((0, 1), repeat=3) if sum(bits) % 2 == 0}


def run(n, hyper, g):
    pos1 = {frozenset(tr) for h in hyper for tr in positive_M1(h)}
    # M2 per Def. 4.8
    pos2 = set()
    for h in hyper:
        if g in h:
            for bits in itertools.product((0, 1), repeat=3):
                if sum(bits) % 2 == 1:
                    pos2.add(frozenset(zip(h, bits)))
        else:
            pos2 |= {frozenset(tr) for tr in positive_M1(h)}
    sigma = lambda foot: (foot[0], 1 - foot[1]) if foot[0] == g else foot
    iso = {frozenset(sigma(f) for f in tr) for tr in pos1} == pos2
    # b' for f = id: b'[i] = 0 iff id preserves positive triples at hyperedge i
    bprime = []
    for h in hyper:
        p1 = {frozenset(tr) for tr in positive_M1(h)}
        p2 = {tr for tr in pos2 if {t for t, _ in tr} == set(h)}
        bprime.append(0 if p1 == p2 else 1)
    x = [1 if t == g else 0 for t in range(n)]
    solves = all((sum(x[t] for t in h) % 2) == b for h, b in zip(hyper, bprime))
    return iso, solves


hyper = sorted({tuple(sorted({s, (s + 2) % 9, (s + 5) % 9})) for s in range(9)})
for g in range(9):
    iso, solves = run(9, hyper, g)
    print(f"Example 4.7, g={g}: sigma_g is an isomorphism M1->M2: {iso}; "
          f"x = indicator of {{g}} solves A'x=b': {solves}")

random.seed(7)
bad = 0
for trial in range(50):
    n = random.randint(4, 12)
    m = random.randint(n, 3 * n)
    hy = set()
    while len(hy) < min(m, n * (n - 1) * (n - 2) // 6):
        hy.add(tuple(sorted(random.sample(range(n), 3))))
    hy = sorted(hy)
    g = random.randrange(n)
    iso, solves = run(n, hy, g)
    if not (iso and solves):
        bad += 1
print(f"random hypergraphs: 50; cases where sigma_g is not an isomorphism or "
      f"indicator of {{g}} does not solve A'x=b': {bad}")
