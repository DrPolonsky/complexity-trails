#!/usr/bin/env python3
"""Referee's own upper bounds and exact evaluation of the stated bounds of K-13.

Part U. My own monotone formula for T_2^n, every n >= 2: b' = ceil(log n) binary digits of
  the index i in {0..n-1}; OR over digits r of (OR_{digit r of i = 0} x_i) AND
  (OR_{digit r of i = 1} x_i), every OR a balanced tree. Composed k times by substitution.
  Built as a tree, its leaves and depth counted on the tree, and verified on every input
  (truth tables as integers) for the cases listed. For n = 2^b it is the formula of
  Proposition 2.5; its depth is checked against b + ceil(log b).
Part G. On a grid n = 2..256, k = 1..40, in exact integers: every lower bound of the note
  (Theorem 3.4; Corollary 2.4 under Fact 2.3; Propositions 4.1 and 5.1) is at most the
  matching upper bound of Part U (leaves: L1^k; depth: k * D1).
Part I. The identities and thresholds of Theorem 3.4 and section 5, in exact integers.
"""
from fractions import Fraction
from decimal import Decimal, getcontext
import math

getcontext().prec = 80


def clog2(m):  # least d >= 0 with 2^d >= m, m >= 1 integer
    assert m >= 1
    return (m - 1).bit_length()


# ---------- formulas as trees: ('v', i) | ('and', a, b) | ('or', a, b)

def balanced(op, items):
    if len(items) == 1:
        return items[0]
    h = (len(items) + 1) // 2
    return (op, balanced(op, items[:h]), balanced(op, items[h:]))


def T_formula(n):
    bp = clog2(n)
    terms = []
    for r in range(bp):
        z = [('v', i) for i in range(n) if not (i >> r) & 1]
        o = [('v', i) for i in range(n) if (i >> r) & 1]
        assert z and o
        terms.append(('and', balanced('or', z), balanced('or', o)))
    return balanced('or', terms)


def substitute(F, G, w):
    """replace leaf x_v of F by G on variables v*w .. v*w+w-1."""
    if F[0] == 'v':
        return shift(G, F[1] * w)
    return (F[0], substitute(F[1], G, w), substitute(F[2], G, w))


def shift(G, s):
    if G[0] == 'v':
        return ('v', G[1] + s)
    return (G[0], shift(G[1], s), shift(G[2], s))


def leaves(F):
    return 1 if F[0] == 'v' else leaves(F[1]) + leaves(F[2])


def depth(F):
    return 0 if F[0] == 'v' else 1 + max(depth(F[1]), depth(F[2]))


def composed(n, k):
    T1 = T_formula(n)
    # build T^{<>k} = T1 with each leaf replaced by T^{<>(k-1)}
    F = ('v', 0)
    for j in range(k):
        F = substitute(T1, F, n ** j)
    return F


def var_masks(N):
    M = 1 << N
    out = []
    for v in range(N):
        h = 1 << v
        r = ((1 << h) - 1) << h
        length = 2 * h
        while length < M:
            r |= r << length
            length *= 2
        out.append(r)
    return out


def evaluate(F, masks):
    if F[0] == 'v':
        return masks[F[1]]
    a, b = evaluate(F[1], masks), evaluate(F[2], masks)
    return a & b if F[0] == 'and' else a | b


def T_table(n, k, masks, lo=0):
    if k == 0:
        return masks[lo]
    w = n ** (k - 1)
    vals = [T_table(n, k - 1, masks, lo + j * w) for j in range(n)]
    out = 0
    for a in range(n):
        for b in range(a + 1, n):
            out |= vals[a] & vals[b]
    return out


def partU():
    print("Part U. own formulas: n k N leaves depth verified")
    ok = True
    for n, k in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (5, 1), (5, 2),
                 (6, 1), (7, 1), (8, 1), (9, 1), (12, 1), (16, 1)]:
        F = composed(n, k)
        N = n ** k
        masks = var_masks(N)
        good = evaluate(F, masks) == T_table(n, k, masks)
        Lf, Df = leaves(F), depth(F)
        L1, D1 = leaves(T_formula(n)), depth(T_formula(n))
        good = good and Lf == L1 ** k and Df == k * D1
        ok = ok and good
        print(" ", n, k, N, Lf, Df, good, flush=True)
    for b in range(1, 9):
        n = 2 ** b
        D1 = depth(T_formula(n))
        ok = ok and D1 == b + clog2(b)
        print(f"  Prop 2.5 depth, b={b}: own formula depth {D1}, b+ceil(log b) = {b + clog2(b)}")
    print("Part U ok:", ok)
    return ok


def lower_bounds(n, k):
    lb_b = (2 * (n - 1)) ** k                        # Theorem 3.4
    Ln = clog2(n ** n)                               # ceil(n log n), Fact 2.3
    lb_a = n ** (k - 1) * Ln                          # Corollary 2.4
    d_b = clog2(lb_b)
    d_a = clog2(lb_a)
    return lb_a, lb_b, d_a, d_b


def partG():
    print("Part G. lower bounds of the note <= own upper bounds, n=2..256, k=1..40")
    ok = True
    for n in range(2, 257):
        F = T_formula(n)
        L1, D1 = leaves(F), depth(F)
        for k in range(1, 41):
            lb_a, lb_b, d_a, d_b = lower_bounds(n, k)
            good = max(lb_a, lb_b) <= L1 ** k and max(d_a, d_b) <= k * D1
            if (n & (n - 1)) == 0:
                b = n.bit_length() - 1
                # Prop 4.1 for n = 2^b, computed in its own form
                t = 0
                while (2 ** t) * n ** k < (2 * (n - 1)) ** k:
                    t += 1
                p41 = k * b + max(clog2(b), t)
                good = good and p41 == max(d_a, d_b)
                good = good and Ln_is(n, b)
                good = good and p41 <= k * b + 6 * k + clog2(b) + 1   # K-12 Thm 27 as cited
            ok = ok and good
            if not good:
                print("  FAIL", n, k)
    print("Part G ok:", ok)
    return ok


def Ln_is(n, b):
    return clog2(n ** n) == n * b


def partI():
    print("Part I. identities of Theorem 3.4 and section 5, exact")
    ok = True
    thr = {}
    for b in range(1, 13):
        n = 2 ** b
        first_drop = None
        kmax = min(3 * n + 5, 3000)
        for k in range(1, kmax):
            P, Q, R = (2 * (n - 1)) ** k, n ** k, (n - 1) ** k
            lhs = clog2(P)
            # ceil(k log(2(n-1)/n)): least t with 2^t n^k >= (2(n-1))^k
            t = clog2(-(-P // Q))
            assert (2 ** t) * Q >= P and (t == 0 or (2 ** (t - 1)) * Q < P)
            # floor(k log(n/(n-1))): largest m with 2^m (n-1)^k <= n^k
            m = (Q // R).bit_length() - 1
            assert (2 ** m) * R <= Q < (2 ** (m + 1)) * R
            ok = ok and lhs == k * b + t == k * b + k - m
            eq = lhs == k * b + k
            crit = 2 * (n - 1) ** k > n ** k          # (1-1/n)^k > 1/2
            crit2 = n ** k < 2 * (n - 1) ** k         # k < 1/log(n/(n-1))
            ok = ok and eq == crit == crit2
            if 2 * k <= n - 1:
                ok = ok and eq
            if not eq and first_drop is None:
                first_drop = k
        thr[b] = first_drop
        approx = (n - 0.5) * math.log(2) if n > 2 else None
        print(f"  b={b}: least k below kb+k: {first_drop}; (n-1/2)ln2 = {approx}")
    ok = ok and [thr[b] for b in range(2, 9)] == [3, 6, 11, 22, 45, 89, 178]
    # which term wins, b = 8 and b = 16
    for b, expect in [(8, (2, 3)), (16, (3, 4))]:
        n = 2 ** b
        a_wins, tie = [], []
        for k in range(1, 400):
            t = 0
            while (2 ** t) * n ** k < (2 * (n - 1)) ** k:
                t += 1
            if clog2(b) > t:
                a_wins.append(k)
            elif clog2(b) == t:
                tie.append(k)
        print(f"  b={b}: (a) wins at k={a_wins}, tie at k={tie}, (b) wins otherwise (k<400)")
        ok = ok and a_wins == list(range(1, expect[0] + 1)) and tie == [expect[1]]
    # Corollary 2.4: ceil(log(n^{k-1} ceil(n log n))) >= ceil(k log n + log log n), high precision
    for n in range(2, 200):
        Ln = clog2(n ** n)
        ln2 = Decimal(2).ln()
        lg = Decimal(n).ln() / ln2
        for k in range(1, 30):
            left = clog2(n ** (k - 1) * Ln)
            x = k * lg + ((lg.ln() / ln2) if n > 2 else Decimal(0))
            right = int(x.to_integral_value(rounding="ROUND_CEILING"))
            ok = ok and left >= right and n ** (k - 1) * Ln * 1 >= 0
    # asymptotics of 1 - log(n/(n-1)) and k* ~ (n - 1/2) ln 2
    worst = 0.0
    for n in range(3, 5000):
        exact = 1 - math.log2(n / (n - 1))
        approx = 1 - 1 / ((n - 1) * math.log(2))
        worst = max(worst, abs(exact - approx) * n * n)
    print(f"  max over n=3..4999 of n^2 |(1-log(n/(n-1))) - (1-1/((n-1)ln2))| = {worst:.4f}")
    print(f"  2(n-1) < n log n for n=3..10000: {all(2*(n-1) < n*math.log2(n) for n in range(3, 10001))}")
    print("Part I ok:", ok)
    return ok


if __name__ == "__main__":
    r = partU() & partG() & partI()
    print("ALL OK" if r else "SOME CHECK FAILED")
