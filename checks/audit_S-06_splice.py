"""Audit S-06 (auditor 1): independent checks for the splicing-lemma novelty audit.

Part A. The splicing lemma of STATE.md E8, exhaustively for n = 1, 2, 3 and by
        sampling for n = 4..10: for every extensional A (a function of the truth
        table) and every pair f != g with A(f) != A(g), binary search over the
        splices S_t (S_t(x) = g(x) for x < t, f(x) otherwise) returns a t with
        f(t) != g(t), using exactly n + 2 calls of A.
Part B. Figure 2 of Boyle, Chung, Pass (ePrint 2013/650, full version of
        16 Apr 2014, p. 34), specialized to O = identity and a deterministic
        exact adversary (err = 0, any threshold in (0,1)):
          B-lit : as printed (stop at m = 1, v^M <- ceil((v^R - v^L)/2)),
          B-mid : midpoint repaired (v^M <- v^L + (v^R - v^L)/2), stop at m = 1,
          B-fix : midpoint repaired and stop at m = 0.
        Records wrong outputs, and for B-fix the number of visited nodes and of
        distinct circuits evaluated.
Part C. The additivity eps^L + eps^R = eps' used in Claim 3 of the source,
        when the adversary also reads the two circuits passed with each sample
        (Figure 2, step 2 passes C_{v^L}, C_{v^M}, not C_0, C_1).

Circuits are modelled by truth tables (a tuple of bits indexed by x in [0, 2^n)).
An extensional functional is any function of the truth table.
"""
import itertools
import random
import hashlib

LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


# ---------- Part A: the lemma ----------

def splice_lemma(f, g):
    """S_t computes g(x) for x < t and f(x) otherwise (C = f, C' = g)."""
    N = len(f)
    return lambda t: tuple(g[x] if x < t else f[x] for x in range(N))


def search(A, f, g):
    N = len(f)
    S = splice_lemma(f, g)
    calls = 0

    def call(t):
        nonlocal calls
        calls += 1
        return A(S(t))

    lo, hi = 0, N
    a_lo, a_hi = call(lo), call(hi)
    assert a_lo != a_hi
    while hi - lo > 1:
        m = (lo + hi) // 2
        a_m = call(m)
        if a_m != a_lo:
            hi, a_hi = m, a_m
        else:
            lo, a_lo = m, a_m
    return lo, calls


def functionals(n, seed):
    N = 1 << n
    rnd = random.Random(seed)
    h = tuple(rnd.randint(0, 1) for _ in range(N))

    def rand_oracle(k, salt):
        def A(tt):
            d = hashlib.sha256((salt + "".join(map(str, tt))).encode()).digest()
            return d[0] % k
        return A

    return {
        "truth table": lambda tt: tt,
        "popcount": lambda tt: sum(tt),
        "parity": lambda tt: sum(tt) % 2,
        "value at 0": lambda tt: tt[0],
        "least one": lambda tt: next((x for x in range(N) if tt[x]), N),
        "equals fixed h": lambda tt: int(tt == h),
        "majority": lambda tt: int(2 * sum(tt) > N),
        "random bit 1": rand_oracle(2, "s1"),
        "random bit 2": rand_oracle(2, "s2"),
        "random 4-valued": rand_oracle(4, "s3"),
    }


def part_A():
    log("== Part A: splicing lemma ==")
    total_cases = 0
    bad = 0
    diff_counts = {}
    for n in (1, 2, 3):
        N = 1 << n
        tts = list(itertools.product((0, 1), repeat=N))
        Fs = functionals(n, 1000 + n)
        cases = 0
        for name, A in Fs.items():
            vals = {tt: A(tt) for tt in tts}
            for f in tts:
                for g in tts:
                    if vals[f] == vals[g]:
                        continue
                    t, calls = search(A, f, g)
                    cases += 1
                    d = sum(1 for x in range(N) if f[x] != g[x])
                    diff_counts[d] = diff_counts.get(d, 0) + 1
                    if not (0 <= t < N and f[t] != g[t] and calls == n + 2):
                        bad += 1
        total_cases += cases
        log(f"n={n}: exhaustive over {len(Fs)} functionals, {cases} separated pairs checked")
    rnd = random.Random(7)
    for n in range(4, 11):
        N = 1 << n
        Fs = functionals(n, 2000 + n)
        cases = 0
        for name, A in Fs.items():
            for _ in range(300):
                f = tuple(rnd.randint(0, 1) for _ in range(N))
                # vary the number of differing points from 1 to N
                k = rnd.randint(1, N)
                pos = set(rnd.sample(range(N), k))
                g = tuple(1 - f[x] if x in pos else f[x] for x in range(N))
                if A(f) == A(g):
                    continue
                t, calls = search(A, f, g)
                cases += 1
                if not (0 <= t < N and f[t] != g[t] and calls == n + 2):
                    bad += 1
        total_cases += cases
        log(f"n={n}: sampled, {cases} separated pairs checked")
    log(f"Part A: {total_cases} cases, failures (wrong point or calls != n+2): {bad}")
    log(f"Part A (n<=3): number of differing points covered: {sorted(diff_counts)}")
    return bad == 0


# ---------- Part B: Figure 2 of the source, specialized ----------

def bcp_splice(f0, f1, v):
    """Source's C_v: C_0(x) for x < v, C_1(x) for x >= v."""
    N = len(f0)
    return tuple(f0[x] if x < v else f1[x] for x in range(N))


def iterate_fig2(f0, f1, adv, variant, thresh=0.5):
    """Exact version of Iterate (Figure 2). adv(tt) in {0,1}; signed advantage of
    the ordered pair (a, b) is adv(C_a) - adv(C_b) (positive at the root, since
    C_{v=0} computes C_1). Returns (output or None, nodes visited, distinct v)."""
    n = (len(f0)).bit_length() - 1
    N = len(f0)
    evaluated = set()
    nodes = [0]
    out = []
    malformed = [False]

    def P(v):
        evaluated.add(v)
        if v < 0 or v > N:
            raise ValueError("splice index out of range")
        return adv(bcp_splice(f0, f1, v))

    stop = 1 if variant in ("lit", "mid") else 0

    def mid(vl, vr):
        if variant == "lit":
            return -(-(vr - vl) // 2)  # ceil((vR - vL)/2), as printed
        return vl + (vr - vl) // 2

    def it(m, vl, vr, vm):
        if out:
            return
        nodes[0] += 1
        if m == stop:
            out.append(vl)
            return
        if not (vl <= vm <= vr):
            malformed[0] = True
        eL = P(vl) - P(vm)
        eR = P(vm) - P(vr)
        if eL > thresh:
            it(m - 1, vl, vm, mid(vl, vm))
        if eR > thresh:
            it(m - 1, vm, vr, mid(vm, vr))

    try:
        it(n, 0, N, N // 2)
    except ValueError:
        return "out of range", nodes[0], len(evaluated), True
    return (out[0] if out else None), nodes[0], len(evaluated), malformed[0]


def part_B():
    log("== Part B: Figure 2 of the source, O = identity, exact adversary ==")
    ok_fix = True
    for n in (2, 3, 4):
        N = 1 << n
        tts = list(itertools.product((0, 1), repeat=N)) if n <= 3 else None
        rnd = random.Random(11 + n)
        pairs = []
        if tts is not None:
            pairs = [(a, b) for a in tts for b in tts if a != b]
        else:
            for _ in range(20000):
                a = tuple(rnd.randint(0, 1) for _ in range(N))
                b = tuple(rnd.randint(0, 1) for _ in range(N))
                if a != b:
                    pairs.append((a, b))
        stats = {}
        for variant in ("lit", "mid", "fix"):
            wrong = none = oor = malf = 0
            nodes_set = set()
            evals_set = set()
            for f0, f1 in pairs:
                # deterministic extensional adversary: does the circuit compute C_1?
                adv = lambda tt, f1=f1: int(tt == f1)
                res, nodes, evals, bad_window = iterate_fig2(f0, f1, adv, variant)
                malf += int(bad_window)
                if res == "out of range":
                    oor += 1
                elif res is None:
                    none += 1
                elif not (0 <= res < N and f0[res] != f1[res]):
                    wrong += 1
                if variant == "fix":
                    nodes_set.add(nodes)
                    evals_set.add(evals)
            stats[variant] = (wrong, none, oor)
            line = (f"n={n} variant={variant}: pairs={len(pairs)} wrong point={wrong} "
                    f"no output={none} index outside [0,2^n]={oor} midpoint outside window={malf}")
            if variant == "fix":
                line += f" nodes visited={sorted(nodes_set)} distinct circuits evaluated={sorted(evals_set)}"
                if wrong or none or oor or malf or nodes_set != {n + 1} or evals_set != {n + 2}:
                    ok_fix = False
            log(line)
    # one explicit counterexample to the printed stopping rule (midpoint repaired)
    f0 = (0, 0, 0, 0)
    f1 = (0, 1, 0, 0)
    adv = lambda tt: int(tt == f1)
    res, _, _, _ = iterate_fig2(f0, f1, adv, "mid")
    log(f"Example, n=2, C_0=0000, C_1=0100 (differ only at x=1): stop at m=1 returns v^L={res}; "
        f"C_0({res})={f0[res]}, C_1({res})={f1[res]}")
    log("(Nodes visited for B-fix counts the leaf call at m=0; internal nodes = n.)")
    return ok_fix


# ---------- Part C: additivity of signed advantages ----------

def part_C():
    log("== Part C: additivity eps^L + eps^R = eps' when the adversary reads its extra circuits ==")
    n = 3
    N = 1 << n
    tts = list(itertools.product((0, 1), repeat=N))
    rnd = random.Random(5)
    # adversary 1: compares with the left extra circuit (a natural window-relative test)
    # adversary 2: runs the real test only if the extra circuits are the original pair
    viol1 = nodes1 = 0
    fail_written = fail_fixed = 0
    trials = 0
    for _ in range(3000):
        f0, f1 = rnd.sample(tts, 2)
        # adversary 1, on all internal nodes of the full tree
        def adv1(tt, x0, x1):
            return int(tt == x0)
        def eps(a, b, extra):
            ca, cb = bcp_splice(f0, f1, a), bcp_splice(f0, f1, b)
            x0, x1 = extra
            return adv1(ca, x0, x1) - adv1(cb, x0, x1)
        for size in [N >> j for j in range(n)]:
            for vl in range(0, N, size):
                vr, vm = vl + size, vl + size // 2
                C = lambda v: bcp_splice(f0, f1, v)
                parent = eps(vl, vr, (C(vl), C(vr)))
                left = eps(vl, vm, (C(vl), C(vm)))
                right = eps(vm, vr, (C(vm), C(vr)))
                nodes1 += 1
                if left + right != parent:
                    viol1 += 1
        # adversary 2: extractor as written (extras = window ends) vs repaired (extras = C_0, C_1)
        trials += 1
        ORIG = ("orig", f0, f1)
        def adv2(tt, extras):
            return int(tt == f1) if extras == ORIG else 0
        for mode in ("written", "repaired"):
            out = []
            def it(m, vl, vr):
                if out:
                    return
                if m == 0:
                    out.append(vl)
                    return
                vm = vl + (vr - vl) // 2
                def P(v, a, b):
                    ex = ORIG if mode == "repaired" else ("win", a, b)
                    return adv2(bcp_splice(f0, f1, v), ex)
                eL = P(vl, vl, vm) - P(vm, vl, vm)
                eR = P(vm, vm, vr) - P(vr, vm, vr)
                if eL > 0.5:
                    it(m - 1, vl, vm)
                if eR > 0.5:
                    it(m - 1, vm, vr)
            it(n, 0, N)
            okk = bool(out) and f0[out[0]] != f1[out[0]]
            if mode == "written" and not okk:
                fail_written += 1
            if mode == "repaired" and not okk:
                fail_fixed += 1
    log(f"adversary reading the left extra circuit: additivity fails at {viol1} of {nodes1} nodes")
    log(f"adversary that checks its extra circuits: extractor as written fails on {fail_written} of {trials} pairs; "
        f"with C_0, C_1 passed throughout it fails on {fail_fixed}")
    return fail_fixed == 0


if __name__ == "__main__":
    a = part_A()
    b = part_B()
    c = part_C()
    log("== Summary ==")
    log(f"Part A (lemma, n+2 calls, any number of differing points): {'PASS' if a else 'FAIL'}")
    log(f"Part B (specialized source argument, repaired indices: one path, n+2 circuits): {'PASS' if b else 'FAIL'}")
    log(f"Part C (repaired extra inputs restore extraction): {'PASS' if c else 'FAIL'}")
