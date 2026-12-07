"""Audit S-06 (auditor 2): the call count of the splicing lemma.

Part 1. The scout's claim (note section 3.1, step 9): given the hypothesis
        A(C) != A(C'), n + 1 calls of A suffice. Own implementation, in the
        lemma's convention S_t(x) = C'(x) for x < t, C(x) otherwise. Only the
        left end S_0 (computing [C]) and the n midpoints are evaluated.
        Exhaustive for n = 1, 2, 3 over twelve extensional functionals; sampled
        for n = 4..10.
Part 2. The promise matters: if A(C) = A(C') the (n+1)-call search still
        returns a point; count how often that point is not a difference.
Part 3. A lower bound in one model (derived here): the searcher learns about
        C, C' only through the values of a decision functional A on splices, and
        the polarity of A is unknown. Inputs: a single differing point x* and a
        bit a, with A(S_t) = a XOR [t > x*]; A(S_0) = a != A(S_{2^n}). Exhaustive
        search over adaptive query trees: the least depth that always outputs
        x*. Claim: n + 1. With the polarity known (a = 0 fixed): n.
"""
import functools
import hashlib
import itertools
import random

LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


def S(f, g, t):
    """Lemma's splice: C' = g below t, C = f from t on."""
    return tuple(g[x] if x < t else f[x] for x in range(len(f)))


def search_n_plus_1(A, f, g):
    N = len(f)
    calls = 1
    ref = A(S(f, g, 0))  # computes [C]; never evaluate the right end
    lo, hi = 0, N
    while hi - lo > 1:
        m = (lo + hi) // 2
        calls += 1
        if A(S(f, g, m)) == ref:
            lo = m          # invariant: A(S_lo) = ref, A(S_hi) != ref
        else:
            hi = m
    return lo, calls


def funcs(N, seed):
    rnd = random.Random(seed)
    h = tuple(rnd.randint(0, 1) for _ in range(N))

    def ro(k, salt):
        return lambda tt: hashlib.md5((salt + "".join(map(str, tt))).encode()).digest()[0] % k

    return [
        lambda tt: tt,
        lambda tt: sum(tt),
        lambda tt: sum(tt) % 2,
        lambda tt: sum(tt) % 3,
        lambda tt: tt[-1],
        lambda tt: next((x for x in range(N) if tt[x]), N),
        lambda tt: max((x for x in range(N) if tt[x]), default=-1),
        lambda tt: int(tt == h),
        lambda tt: int(2 * sum(tt) >= N),
        ro(2, "p"), ro(3, "q"), ro(7, "r"),
    ]


def part1_2():
    log("== Part 1: n+1 calls under the promise A(C) != A(C') ==")
    bad = total = 0
    viol_wrong = viol_total = 0
    for n in range(1, 11):
        N = 1 << n
        Fs = funcs(N, 31 + n)
        if n <= 3:
            tts = list(itertools.product((0, 1), repeat=N))
            pairs = [(f, g) for f in tts for g in tts if f != g]
        else:
            rnd = random.Random(77 + n)
            pairs = []
            for _ in range(400):
                f = tuple(rnd.randint(0, 1) for _ in range(N))
                k = rnd.randint(1, N)
                pos = set(rnd.sample(range(N), k))
                pairs.append((f, tuple(1 - f[x] if x in pos else f[x] for x in range(N))))
        cases = 0
        for A in Fs:
            for f, g in pairs:
                t, calls = search_n_plus_1(A, f, g)
                if A(f) != A(g):
                    cases += 1
                    if not (0 <= t < N and f[t] != g[t] and calls == n + 1):
                        bad += 1
                else:
                    viol_total += 1
                    if f[t] == g[t]:
                        viol_wrong += 1
        total += cases
        log(f"n={n}: {'all' if n <= 3 else 'sampled'} pairs, {cases} separated cases")
    log(f"Part 1: {total} cases; wrong point or calls != n+1: {bad}")
    log("== Part 2: promise violated, A(C) = A(C'), pairs with C != C' ==")
    log(f"Part 2: {viol_total} cases; returned point is not a difference in {viol_wrong}")
    return bad == 0


def min_depth(n, polarity_known):
    N = 1 << n
    inputs = [(a, xs) for a in ((0,) if polarity_known else (0, 1)) for xs in range(N)]

    def ans(inp, t):
        a, xs = inp
        return a ^ int(t > xs)

    @functools.lru_cache(maxsize=None)
    def solvable(I, q):
        if len({xs for _, xs in I}) <= 1:
            return True
        if q == 0:
            return False
        for t in range(N + 1):
            parts = {}
            for inp in I:
                parts.setdefault(ans(inp, t), []).append(inp)
            if len(parts) == 1:
                continue
            if all(solvable(tuple(sorted(p)), q - 1) for p in parts.values()):
                return True
        return False

    I = tuple(sorted(inputs))
    q = 0
    while not solvable(I, q):
        q += 1
    return q


def part3():
    log("== Part 3: least number of calls, single differing point, decision A ==")
    ok = True
    for n in (1, 2, 3):
        d_unknown = min_depth(n, False)
        d_known = min_depth(n, True)
        log(f"n={n}: polarity unknown -> {d_unknown} calls (n+1={n+1}); polarity known -> {d_known} calls (n={n})")
        ok &= (d_unknown == n + 1 and d_known == n)
    return ok


if __name__ == "__main__":
    r1 = part1_2()
    r3 = part3()
    log("== Summary ==")
    log(f"Part 1 (n+1 calls suffice under the promise): {'PASS' if r1 else 'FAIL'}")
    log(f"Part 3 (n+1 least in the model with unknown polarity; n with known polarity): {'PASS' if r3 else 'FAIL'}")
