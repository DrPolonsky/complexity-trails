"""S-06 (scout, run 2): check of the specialization written out in
notes/s/S-06-splicing-novelty.md, section 3.1.

The argument of Boyle, Chung, Pass (ePrint 2013/650, section 6.1) is run with
  * O = identity,
  * a deterministic extensional functional A with string values,
  * the bit b(X) = [A(X) = A(C1)], with the reference value A(C1) fixed once,
  * exact advantages eps(u, w) = b(C_u) - b(C_w) in {-1, 0, 1},
  * any threshold in (0, 1),
  * indices repaired: midpoint v^L + (v^R - v^L)/2, stop when v^R - v^L = 1,
  * values of A cached, so each circuit C_v is evaluated at most once.

Here C_v(x) = C0(x) for x < v and C1(x) for x >= v (the source's convention).

Checked, for every pair of distinct truth tables at n = 1, 2, 3 and sampled
pairs at n = 4..8, over several extensional functionals:
  (1) at every visited node eps^L + eps^R = eps' and exactly one child has
      advantage 1 (so one path; the count bound d and the ratio argument are
      never used);
  (2) the output v satisfies C0(v) != C1(v);
  (3) the number of distinct calls of A is n + 2 (A(C1) as reference, which
      equals A(C_0) by extensionality, A(C_{2^n}) = A(C0), and n midpoints);
  (4) a variant that never evaluates the right end returns a correct point
      with n + 1 calls, given the hypothesis A(C0) != A(C1).

Circuits are modelled by truth tables; an extensional functional is any
function of the truth table.
"""
import hashlib
import itertools
import random


def splice(f0, f1, v):
    return tuple(f0[x] if x < v else f1[x] for x in range(len(f0)))


def functionals(N):
    def h(salt, k):
        return lambda tt: hashlib.sha256((salt + "".join(map(str, tt))).encode()).hexdigest()[:k]
    return {
        "truth table": lambda tt: tt,
        "weight": lambda tt: sum(tt),
        "parity": lambda tt: sum(tt) % 2,
        "least one": lambda tt: next((x for x in range(N) if tt[x]), N),
        "hash 1 hex digit": h("a", 1),
        "hash 3 hex digits": h("b", 3),
        "majority": lambda tt: int(2 * sum(tt) > N),
    }


def specialized_bcp(A, f0, f1):
    """Returns (output v, distinct calls, nodes visited, per-node checks ok)."""
    N = len(f0)
    cache = {}

    def Aval(v):
        if v not in cache:
            cache[v] = A(splice(f0, f1, v))
        return cache[v]

    ref = A(f1)                  # reference value in the auxiliary input
    cache[0] = ref               # C_0 computes [C1]; by extensionality A(C_0) = A(C1)

    def b(v):
        return int(Aval(v) == ref)

    vl, vr = 0, N
    nodes = 0
    ok = True
    if b(vl) - b(vr) != 1:
        return None, len(cache), nodes, ok  # A does not separate C0, C1
    while vr - vl > 1:
        nodes += 1
        vm = vl + (vr - vl) // 2
        eps = b(vl) - b(vr)
        epsL = b(vl) - b(vm)
        epsR = b(vm) - b(vr)
        if epsL + epsR != eps or sorted((epsL, epsR)) != [0, 1]:
            ok = False
        if epsL > 0.5:
            vr = vm
        elif epsR > 0.5:
            vl = vm
        else:
            ok = False
            break
    return vl, len(cache), nodes, ok


def left_only(A, f0, f1):
    """Binary search that never evaluates the right end (hypothesis given)."""
    N = len(f0)
    calls = 0
    lo, hi = 0, N
    calls += 1
    a_lo = A(splice(f0, f1, lo))
    while hi - lo > 1:
        m = lo + (hi - lo) // 2
        calls += 1
        a_m = A(splice(f0, f1, m))
        if a_m != a_lo:
            hi = m
        else:
            lo, a_lo = m, a_m
    return lo, calls


def main():
    out = []
    total = bad = 0
    for n in range(1, 9):
        N = 1 << n
        if n <= 3:
            tts = list(itertools.product((0, 1), repeat=N))
            pairs = [(a, c) for a in tts for c in tts if a != c]
        else:
            rnd = random.Random(100 + n)
            pairs = []
            for _ in range(3000):
                a = tuple(rnd.randint(0, 1) for _ in range(N))
                k = rnd.randint(1, N)
                pos = set(rnd.sample(range(N), k))
                pairs.append((a, tuple(1 - a[x] if x in pos else a[x] for x in range(N))))
        cases = 0
        for name, A in functionals(N).items():
            for f0, f1 in pairs:
                if A(f0) == A(f1):
                    continue
                cases += 1
                v, calls, nodes, ok = specialized_bcp(A, f0, f1)
                w, calls2 = left_only(A, f0, f1)
                good = (ok and v is not None and f0[v] != f1[v] and calls == n + 2
                        and nodes == n and f0[w] != f1[w] and calls2 == n + 1)
                if not good:
                    bad += 1
        total += cases
        out.append(f"n={n}: {'all' if n <= 3 else 'sampled'} pairs, {cases} separated cases")
    out.append(f"total {total} cases; failures of (1)-(4): {bad}")
    out.append("PASS" if bad == 0 else "FAIL")
    print("\n".join(out))


if __name__ == "__main__":
    main()
