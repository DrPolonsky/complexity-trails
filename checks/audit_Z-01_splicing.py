"""Audit of Z-01, entry B-004: independent test of the splicing lemma.

Run: python3 -I checks/audit_Z-01_splicing.py > checks/audit_Z-01_splicing.log

Circuits are gate lists over inputs x_0..x_{n-1}; the input x is read as the number
sum_i x_i 2^(n-1-i). Each circuit is evaluated gate by gate on all 2^n inputs at
once (one bit of a Python int per input). The splice S_t is an actual circuit:
the gates of C, the gates of C', a comparator for x < t with t hard-wired, and a
multiplexer. The search W calls the functional A on circuits only.

Checked, for n = 3 and all ordered pairs of distinct Boolean functions (256 * 255):
 1. [S_0] = [C] and [S_{2^n}] = [C'].
 2. For every extensional A with A(C) != A(C'): W makes exactly n + 2 calls of A,
    all on splices, and returns t with C(t) != C'(t).
 3. |S_t| - |C| - |C'| is bounded by a linear function of n (printed).
 4. For non-extensional A: the search returns either a point of difference or two
    neighbouring splices with the same function and different values of A.
 5. For a functional defined only under a promise: count the pairs on which the
    search calls A outside the promise.
"""
import itertools

N = 3
SIZE = 1 << N
FULL = (1 << SIZE) - 1


def bit_of_input(i):
    """Truth table (bitmask over inputs x = 0..2^N-1) of the variable x_i."""
    m = 0
    for x in range(SIZE):
        if (x >> (N - 1 - i)) & 1:
            m |= 1 << x
    return m


IN_MASK = [bit_of_input(i) for i in range(N)]


class Circuit:
    """gates: list of tuples; output = last gate. Ops: IN i, CONST b, NOT a, AND a b, OR a b."""

    def __init__(self, gates):
        self.gates = list(gates)

    def size(self):
        return sum(1 for g in self.gates if g[0] in ("NOT", "AND", "OR"))

    def table(self):
        v = []
        for g in self.gates:
            op = g[0]
            if op == "IN":
                v.append(IN_MASK[g[1]])
            elif op == "CONST":
                v.append(FULL if g[1] else 0)
            elif op == "NOT":
                v.append(FULL ^ v[g[1]])
            elif op == "AND":
                v.append(v[g[1]] & v[g[2]])
            elif op == "OR":
                v.append(v[g[1]] | v[g[2]])
            else:
                raise ValueError(op)
        return v[-1]


def append(gates, sub):
    """Append the gates of sub to gates with re-indexing; return index of sub's output."""
    off = len(gates)
    for g in sub:
        if g[0] in ("IN", "CONST"):
            gates.append(g)
        elif g[0] == "NOT":
            gates.append(("NOT", g[1] + off))
        else:
            gates.append((g[0], g[1] + off, g[2] + off))
    return len(gates) - 1


def circuit_of_table(tt, variant=0):
    """A Shannon-expansion circuit for the function with truth table tt.
    variant != 0 adds a redundant double negation, to get a second code of the same function."""
    gates = [("IN", i) for i in range(N)] + [("CONST", 0), ("CONST", 1)]
    neg = [len(gates) + i for i in range(N)]
    for i in range(N):
        gates.append(("NOT", i))

    def build(prefix_val, depth):
        # returns gate index computing the subfunction with the first `depth` bits fixed
        if depth == N:
            return N + 1 if (tt >> prefix_val) & 1 else N
        lo = build(prefix_val << 1 | 0, depth + 1) if depth + 1 <= N else None
        hi = build(prefix_val << 1 | 1, depth + 1)
        # x is read with x_0 most significant: prefix_val accumulates bits x_0..x_{depth}
        gates.append(("AND", neg[depth], lo))
        a = len(gates) - 1
        gates.append(("AND", depth, hi))
        b = len(gates) - 1
        gates.append(("OR", a, b))
        return len(gates) - 1

    # build over full input values: at depth N the "prefix" is the whole x
    out = build(0, 0)
    if variant:
        gates.append(("NOT", out))
        gates.append(("NOT", len(gates) - 1))
    else:
        gates.append(("OR", out, out))
    return Circuit(gates)


def comparator(t):
    """Gate list computing [x < t] for constant t, 0 <= t <= 2^N, inputs at indices 0..N-1."""
    gates = [("IN", i) for i in range(N)] + [("CONST", 0), ("CONST", 1)]
    if t >= SIZE:
        gates.append(("OR", N + 1, N + 1))
        return gates
    tb = [(t >> (N - 1 - i)) & 1 for i in range(N)]
    eq = N + 1  # running "x and t agree on bits so far"
    lt = N      # running "x < t decided on bits so far"
    for i in range(N):
        if tb[i] == 1:
            gates.append(("NOT", i))
            nx = len(gates) - 1
            gates.append(("AND", eq, nx))
            gates.append(("OR", lt, len(gates) - 1))
            lt = len(gates) - 1
            gates.append(("AND", eq, i))
            eq = len(gates) - 1
        else:
            gates.append(("NOT", i))
            gates.append(("AND", eq, len(gates) - 1))
            eq = len(gates) - 1
    gates.append(("OR", lt, lt))
    return gates


def splice(C, Cp, t):
    """S_t: computes C'(x) if x < t and C(x) otherwise."""
    gates = []
    c = append(gates, C.gates)
    cp = append(gates, Cp.gates)
    lt = append(gates, comparator(t))
    gates.append(("AND", lt, cp))
    a = len(gates) - 1
    gates.append(("NOT", lt))
    gates.append(("AND", len(gates) - 1, c))
    b = len(gates) - 1
    gates.append(("OR", a, b))
    return Circuit(gates)


class Counted:
    def __init__(self, A):
        self.A = A
        self.calls = []

    def __call__(self, circ):
        self.calls.append(circ)
        return self.A(circ)


def W(A, C, Cp):
    """The difference finder of the record: binary search over splices.
    Returns (lo, hi, number of calls)."""
    cA = Counted(A)
    lo, hi = 0, SIZE
    a_lo = cA(splice(C, Cp, lo))
    a_hi = cA(splice(C, Cp, hi))
    if a_lo == a_hi:
        return None, None, cA
    while hi - lo > 1:
        mid = (lo + hi) // 2
        a_mid = cA(splice(C, Cp, mid))
        if a_mid != a_lo:
            hi, a_hi = mid, a_mid
        else:
            lo, a_lo = mid, a_mid
    return lo, hi, cA


def popcount(m):
    return bin(m).count("1")


# Extensional functionals: each reads the circuit only through its truth table.
def tt_of(c):
    return c.table()


EXT = {
    "SAT": lambda c: tt_of(c) != 0,
    "parity of ones": lambda c: popcount(tt_of(c)) % 2,
    "number of ones": lambda c: str(popcount(tt_of(c))),
    "majority": lambda c: popcount(tt_of(c)) > SIZE // 2,
    "value at 0": lambda c: tt_of(c) & 1,
    "truth table": lambda c: format(tt_of(c), "08b"),
    "ones mod 3": lambda c: popcount(tt_of(c)) % 3,
    "least satisfying input": lambda c: next((str(x) for x in range(SIZE) if (tt_of(c) >> x) & 1), "none"),
    "monotone": lambda c: all(
        not ((tt_of(c) >> x) & 1) or ((tt_of(c) >> y) & 1)
        for x in range(SIZE) for y in range(SIZE) if x & y == x
    ),
    "essential variables": lambda c: str(sum(
        1 for i in range(N)
        if any(((tt_of(c) >> x) & 1) != ((tt_of(c) >> (x ^ (1 << (N - 1 - i)))) & 1) for x in range(SIZE))
    )),
}

# Non-extensional functionals: read the code.
NONEXT = {
    "gate count mod 2": lambda c: c.size() % 2,
    "SAT, or gate count mod 3 == 0": lambda c: (tt_of(c) != 0) or (c.size() % 3 == 0),
}


def main():
    funcs = range(1 << SIZE)
    codes = {f: circuit_of_table(f) for f in funcs}
    for f in funcs:
        assert codes[f].table() == f, f
    print("n =", N, "; functions:", 1 << SIZE, "; ordered pairs of distinct functions:", (1 << SIZE) * ((1 << SIZE) - 1))

    # 3. splice overhead
    over = set()
    for t in range(SIZE + 1):
        S = splice(codes[0], codes[1], t)
        over.add(S.size() - codes[0].size() - codes[1].size())
    print("splice overhead |S_t| - |C| - |C'| over t = 0..2^n:", sorted(over), "(n =", N, ")")

    # 1. end splices
    bad_ends = 0
    for f, g in itertools.permutations(funcs, 2):
        if splice(codes[f], codes[g], 0).table() != f or splice(codes[f], codes[g], SIZE).table() != g:
            bad_ends += 1
    print("pairs with [S_0] != [C] or [S_2^n] != [C']:", bad_ends)

    # 2. extensional functionals
    for name, A in EXT.items():
        separated = ok = wrong = 0
        calls_seen = set()
        for f, g in itertools.permutations(funcs, 2):
            C, Cp = codes[f], codes[g]
            if A(C) == A(Cp):
                continue
            separated += 1
            lo, hi, cA = W(A, C, Cp)
            calls_seen.add(len(cA.calls))
            if lo is not None and hi == lo + 1 and ((f >> lo) & 1) != ((g >> lo) & 1):
                ok += 1
            else:
                wrong += 1
        print(f"extensional {name!r}: separated pairs {separated}, point of difference found {ok}, failures {wrong}, calls {sorted(calls_seen)}")

    # 4. non-extensional functionals, with two codes per function
    codes2 = {f: circuit_of_table(f, variant=1) for f in funcs}
    for name, A in NONEXT.items():
        cnt = {"difference point": 0, "neighbours same function": 0, "other": 0, "ends equal": 0}
        for f, g in itertools.permutations(funcs, 2):
            for C, Cp in ((codes[f], codes[g]), (codes[f], codes2[g]), (codes2[f], codes[g])):
                lo, hi, cA = W(A, C, Cp)
                if lo is None:
                    cnt["ends equal"] += 1
                    continue
                if ((f >> lo) & 1) != ((g >> lo) & 1):
                    cnt["difference point"] += 1
                else:
                    s1, s2 = splice(C, Cp, lo), splice(C, Cp, hi)
                    if s1.table() == s2.table() and A(s1) != A(s2):
                        cnt["neighbours same function"] += 1
                    else:
                        cnt["other"] += 1
        print(f"non-extensional {name!r}: {cnt}")

    # 5. a promise functional: defined only on functions with at most one satisfying input
    def promise_A(c):
        tt = tt_of(c)
        if popcount(tt) > 1:
            raise LookupError("outside the promise")
        return next((str(x) for x in range(SIZE) if (tt >> x) & 1), "none")

    in_promise = [f for f in funcs if popcount(f) <= 1]
    left = sep = 0
    for f, g in itertools.permutations(in_promise, 2):
        sep += 1
        try:
            W(promise_A, codes[f], codes[g])
        except LookupError:
            left += 1
    print(f"promise functional (unique satisfying input): pairs inside the promise {sep}, searches that call A outside the promise {left}")


if __name__ == "__main__":
    main()
