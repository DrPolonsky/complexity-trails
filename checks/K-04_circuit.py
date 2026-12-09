"""K-04: build the dual-rail circuits of Lemma 1 for T_{m,k} and check them.

Note: notes/k/K-04-composition-form.md, Section 2 (Lemma 1, constructions A and B).
Convention: gates AND, OR of fan-in 2; leaves are literals z_i, NOT z_i.
Size = number of AND/OR gates. Depth = largest number of gates on a leaf-to-output path.

Input layout of T_{m,k} (0-based positions):
  table of h_i (level i, root = level 1): positions (i-1)2^m + b, b = sum_j a_j 2^(m-j),
  i.e. entry b of the table is h_i(a_1,...,a_m) with a_1 the most significant bit;
  x_w for w = (w_1..w_k) in [m]^k: position k 2^m + sum_i (w_i - 1) m^(k-i).
The child j of a node (j = 1..m) feeds argument a_j of the node's function.

For each (m,k) the script checks: the circuit computes T_{m,k} (exhaustively when the
input length is at most 16, else on 3000 random inputs); its size and depth equal the
closed forms of Lemma 1; size <= 3 n^2 / (2k) for A and <= 5 n^2 / (4k) for B.

Rerun: python3 checks/K-04_circuit.py > checks/K-04_circuit.log
"""
import itertools
import math
import random


class Circuit:
    def __init__(self, n):
        self.n = n
        self.gates = []          # (op, u, v); node ids: leaves 0..2n-1, gates 2n..
        self.depth = [0] * (2 * n)

    def lit(self, i, positive=True):
        return 2 * i + (0 if positive else 1)

    def gate(self, op, u, v):
        self.gates.append((op, u, v))
        self.depth.append(1 + max(self.depth[u], self.depth[v]))
        return 2 * self.n + len(self.gates) - 1

    def big(self, op, items):
        """balanced tree of fan-in 2 over items; depth ceil(log2 len)."""
        items = list(items)
        while len(items) > 1:
            nxt = [self.gate(op, items[i], items[i + 1]) for i in range(0, len(items) - 1, 2)]
            if len(items) % 2:
                nxt.append(items[-1])
            items = nxt
        return items[0]

    def evaluate(self, z, out):
        val = []
        for i in range(self.n):
            val += [z[i], 1 - z[i]]
        for op, u, v in self.gates:
            val.append(val[u] & val[v] if op == "AND" else val[u] | val[v])
        return val[out]


def build(m, k, construction):
    n = k * 2**m + m**k
    C = Circuit(n)

    def table_lit(i, b, positive):
        return C.lit((i - 1) * 2**m + b, positive)

    def node(i, prefix):
        """returns (pos, neg) node ids for the tree node at level i with address prefix."""
        if i == k + 1:
            idx = sum((w - 1) * m ** (k - 1 - r) for r, w in enumerate(prefix))
            p = k * 2**m + idx
            return C.lit(p, True), C.lit(p, False)
        kids = [node(i + 1, prefix + (j,)) for j in range(1, m + 1)]
        if construction == "A":   # multiplexer tree, one per rail
            res = []
            for positive in (True, False):
                def sel(lo, j):
                    # entries b in [lo, lo + 2^(m-j+1)), selector bits a_j..a_m
                    if j == m + 1:
                        return table_lit(i, lo, positive)
                    half = 2 ** (m - j)
                    hi_part = sel(lo + half, j + 1)
                    lo_part = sel(lo, j + 1)
                    a_pos, a_neg = kids[j - 1]
                    return C.gate("OR", C.gate("AND", a_pos, hi_part), C.gate("AND", a_neg, lo_part))
                res.append(sel(0, 1))
            return tuple(res)
        else:                      # construction B: shared minterms E_b, two ORs
            pos_terms, neg_terms = [], []
            for b in range(2**m):
                bits = [(b >> (m - j)) & 1 for j in range(1, m + 1)]
                E = C.big("AND", [kids[j][0] if bits[j] else kids[j][1] for j in range(m)])
                pos_terms.append(C.gate("AND", table_lit(i, b, True), E))
                neg_terms.append(C.gate("AND", table_lit(i, b, False), E))
            return C.big("OR", pos_terms), C.big("OR", neg_terms)

    out_pos, _ = node(1, ())
    return C, out_pos, n


def direct(m, k, z):
    tables = [z[(i - 1) * 2**m: i * 2**m] for i in range(1, k + 1)]

    def ev(i, prefix):
        if i == k + 1:
            idx = sum((w - 1) * m ** (k - 1 - r) for r, w in enumerate(prefix))
            return z[k * 2**m + idx]
        a = [ev(i + 1, prefix + (j,)) for j in range(1, m + 1)]
        b = sum(a[j - 1] << (m - j) for j in range(1, m + 1))
        return tables[i - 1][b]
    return ev(1, ())


def closed_forms(m, k):
    nodes = (m**k - 1) // (m - 1)
    sizeA = 6 * (2**m - 1) * nodes
    depthA = 2 * k * m
    sizeB = (2**m * (m + 3) - 2) * nodes
    depthB = k * (m + 1 + math.ceil(math.log2(m)))
    return sizeA, depthA, sizeB, depthB


def main():
    rng = random.Random(20261208)
    cases = [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (5, 2), (4, 3)]
    print(" m  k    n | constr  size  (closed form)  depth (closed form) | 3n^2/2k or 5n^2/4k | tests")
    for m, k in cases:
        sA, dA, sB, dB = closed_forms(m, k)
        for cons in ("A", "B"):
            C, out, n = build(m, k, cons)
            size, depth = len(C.gates), C.depth[out]
            want_s, want_d = (sA, dA) if cons == "A" else (sB, dB)
            assert size == want_s, (m, k, cons, size, want_s)
            assert depth == want_d, (m, k, cons, depth, want_d)
            bound = 3 * n * n / (2 * k) if cons == "A" else 5 * n * n / (4 * k)
            assert size <= bound
            if n <= 16:
                tests = list(itertools.product((0, 1), repeat=n))
            else:
                tests = [tuple(rng.randint(0, 1) for _ in range(n)) for _ in range(3000)]
            for z in tests:
                assert C.evaluate(z, out) == direct(m, k, z), (m, k, cons, z)
            print(f"{m:2d} {k:2d} {n:4d} |   {cons}   {size:6d} ({want_s:6d})   {depth:4d} ({want_d:4d})"
                  f"    | {bound:12.1f} | {len(tests)} {'exhaustive' if n <= 16 else 'random'}")
    print("All assertions hold: both constructions compute T_{m,k}; size and depth equal the closed forms.")


if __name__ == "__main__":
    main()
