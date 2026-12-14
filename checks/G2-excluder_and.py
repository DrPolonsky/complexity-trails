"""K-34, round 2 (sheet notes/k/game/G2-excluder.md, item GA1-A).

Small case of Proposition A of the annex: f = AND_m, g = AND_n, arena GA-1.
Restrict to Alice's input X = all ones (so (f<>g)(X) = 1) and Bob's inputs Y with exactly
one zero, at cell (i, j). On these pairs the only legal answer is (i, j). Alice's input is
fixed, so her bits are constant. Bob's bits, in GA-1:
  - V-type: any function of b = g(Y), i.e. any function of the row index i;
  - R_k-type: any function of row k of Y; row k is all ones if i != k (one constant
    value s for all those cells) and is 1^n - e_j if i = k (any function of j).
A GA-1 protocol restricted to these pairs is a decision tree over the m*n cells with these
queries; a leaf may hold at most one cell. md(S) below is the least depth for a set S of
cells. The least depth over all GA-1 protocols for AND_m <> AND_n is at least md(all).
Sizes, stated before the run: (m, n) in {(2,2),(2,3),(3,3),(3,5),(5,3),(3,6),(4,4)}; at most
2^16 subsets of cells, each with at most 2^m + 2 m 2^n queries.
"""
import math
from functools import lru_cache


def run(m, n):
    cells = [(i, j) for i in range(m) for j in range(n)]
    N = len(cells)
    idx = {c: t for t, c in enumerate(cells)}
    splits = set()
    for T in range(1 << m):  # V-type: subset of rows
        s1 = sum(1 << idx[(i, j)] for (i, j) in cells if (T >> i) & 1)
        splits.add(s1)
    for k in range(m):  # R_k-type
        for U in range(1 << n):
            for s in (0, 1):
                s1 = 0
                for (i, j) in cells:
                    bit = ((U >> j) & 1) if i == k else s
                    if bit:
                        s1 |= 1 << idx[(i, j)]
                splits.add(s1)
    splits = list(splits)

    @lru_cache(maxsize=None)
    def md(S):
        if S & (S - 1) == 0:  # at most one cell
            return 0
        best = 10 ** 9
        for s1 in splits:
            A = S & s1
            B = S & ~s1
            if A == 0 or B == 0:
                continue
            v = 1 + max(md(A), md(B))
            if v < best:
                best = v
        return best

    full = (1 << N) - 1
    return md(full)


print("m n | least GA-1 depth on the restricted pairs | ceil(log m)+ceil(log n) | ceil(log mn) = D(AND_mn)")
for (m, n) in [(2, 2), (2, 3), (3, 3), (3, 5), (5, 3), (3, 6), (4, 4)]:
    v = run(m, n)
    a = math.ceil(math.log2(m)) + math.ceil(math.log2(n))
    b = math.ceil(math.log2(m * n))
    print(f"{m} {n} | {v} | {a} | {b}")
    assert v >= a, (m, n, v, a)
print("done: in every case the least depth equals ceil(log m)+ceil(log n), as Proposition A says it is at least")
