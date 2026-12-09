"""M-08: test of the padding inequality of notes/m/M-08-constant-depth-and-padding.md, Lemma P.

L(g) = least number of leaves of a De Morgan formula for g (fan-in 2, gates AND, OR,
leaves the literals x_i, not x_i and the constants 0, 1). Computed exactly for all
functions of 4 variables with L <= LMAX by dynamic programming over truth tables
(a formula with k leaves is a literal or constant, or the AND or OR of two formulas
with i and k-i leaves).

Test case n = 2, C = 2, N = n^C = 4. For each of the 16 functions A_2 of two
variables, the padded slice is f(y1..y4) = A_2(y1, y2) AND not y3 AND not y4
(padding x 0^{N-n}); also the marker variant f'(y) = A_2(y1, y2) AND y3 AND not y4
(padding x 1 0^{N-n-1}). The script checks
    max(L(A_2), N - n)  <=  L(f)  <=  L(A_2) + N - n        (if A_2 is not constant 0)
and L(f) = 1 if A_2 is constant 0, and prints whether the upper bound is attained.
Run: python3 checks/M-08_padding.py
"""
import sys

NV = 4
NT = 1 << NV
MASK = (1 << NT) - 1
LMAX = 7


def var_table(i):
    t = 0
    for a in range(NT):
        if (a >> i) & 1:
            t |= 1 << a
    return t


def leaf_dp():
    best = {}
    levels = {1: []}
    for i in range(NV):
        for t in (var_table(i), ~var_table(i) & MASK):
            if t not in best:
                best[t] = 1
                levels[1].append(t)
    for t in (0, MASK):
        if t not in best:
            best[t] = 1
            levels[1].append(t)
    for k in range(2, LMAX + 1):
        levels[k] = []
        for i in range(1, k // 2 + 1):
            for f in levels[i]:
                for g in levels[k - i]:
                    for h in (f & g, f | g):
                        if h not in best:
                            best[h] = k
                            levels[k].append(h)
    return best


def main():
    best = leaf_dp()
    x = [var_table(i) for i in range(NV)]
    n, N = 2, 4
    lines = []
    ok_all = True
    for code in range(16):
        # A_2 as a truth table over (y1, y2) = (x[0], x[1]); bit index a = y1 + 2*y2
        a_tab = 0
        for a in range(NT):
            y1, y2 = a & 1, (a >> 1) & 1
            if (code >> (y1 + 2 * y2)) & 1:
                a_tab |= 1 << a
        LA = best.get(a_tab)
        f = a_tab & (~x[2] & MASK) & (~x[3] & MASK)
        fm = a_tab & x[2] & (~x[3] & MASK)
        Lf = best.get(f)
        Lfm = best.get(fm)
        if a_tab == 0:
            ok = (Lf == 1) and (Lfm == 1)
        else:
            ok = (Lf is not None and Lfm is not None
                  and max(LA, N - n) <= Lf <= LA + N - n
                  and max(LA, N - n) <= Lfm <= LA + N - n)
        ok_all &= ok
        lines.append(f'A_2 code {code:2d}: L(A_2)={LA}  L(pad x0^2)={Lf}  L(pad x10)={Lfm}  '
                     f'L(A_2)+N-n={LA + N - n}  upper bound attained: '
                     f'{Lf == LA + N - n and Lfm == LA + N - n}  OK={ok}')
    lines.append(f'functions of 4 variables with L <= {LMAX} found: {len(best)} of {1 << NT}')
    lines.append(f'all checks passed: {ok_all}')
    print('\n'.join(lines))
    return 0 if ok_all else 1


if __name__ == '__main__':
    sys.exit(main())
