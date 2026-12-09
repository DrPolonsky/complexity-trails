"""Audit of M-08 (notes/m/M-08-constant-depth-and-padding.md): Lemma P on small cases, and
the numeric steps of Remark B4, Remark B5, Section 4 item 2 and Corollary A1 (ii).

Independent code by the auditor.

Part 1. Exact De Morgan formula leaf size L (leaves: literals and constants, L(const)=1)
for functions of up to 4 variables, by the recursion E_1 = leaves,
E_k = {f AND g, f OR g : f in E_i, g in E_{k-i}} minus smaller sizes. Then:
  (a) L(pad) <= L(A_n) + N - n;  (b) L(pad) >= L(A_n);  (c) A_n != 0 => L(pad) >= N - n,
for the slice A_n(y_1..y_n) AND NOT y_{n+1} ... AND NOT y_N (zero form) and
A_n AND y_{n+1} AND NOT y_{n+2} ... (marker form), at
  n=2, N=4 (C=2, the note's case), all 16 A_2;
  n=3, N=4 (generic padding by one variable; not of the form n^C), every A_3 with L <= 6;
  n=1, N=4 (generic, three padding variables), all 4 A_1.
L of A_n is computed on n variables by a separate run of the recursion.
Part 2. Numbers (exact integers or log-domain floats).
Run: python3 checks/audit_M-08_padding_and_numbers.py
"""
import math
import sys
from fractions import Fraction


def var_tables(m):
    M = 1 << m
    return [sum(1 << a for a in range(M) if (a >> i) & 1) for i in range(m)], (1 << M) - 1


def exact_L(m, targets, kmax):
    xs, full = var_tables(m)
    L = {}
    E = {1: set()}
    for i in range(m):
        E[1].add(xs[i]); E[1].add(full ^ xs[i])
    E[1].add(0); E[1].add(full)
    for f in E[1]:
        L[f] = 1
    k = 1
    while k < kmax and not all(t in L for t in targets):
        k += 1
        new = set()
        for i in range(1, k // 2 + 1):
            A = list(E[i]); B = list(E[k - i])
            for f in A:
                for g in B:
                    a = f & g; o = f | g
                    if a not in L:
                        new.add(a)
                    if o not in L:
                        new.add(o)
        E[k] = new
        for f in new:
            L[f] = k
    return L, xs, full


def lift(A_tt, n, m):
    """Truth table on m variables of the function A on the first n variables."""
    res = 0
    for a in range(1 << m):
        if (A_tt >> (a & ((1 << n) - 1))) & 1:
            res |= 1 << a
    return res


def part1(log):
    ok = True
    m = 4
    cases = [(2, 4), (3, 4), (1, 4)]
    targets = set()
    xs, full = var_tables(m)
    plan = []
    small = {}
    for n in (1, 2, 3):
        allf = set(range(1 << (1 << n)))
        Ln, _, _ = exact_L(n, allf, 12)
        small[n] = Ln
    for n, N in cases:
        for A in range(1 << (1 << n)):
            if n == 3 and small[3][A] > 6:
                continue  # running time: the 4-variable recursion is run up to size 9 only
            base = lift(A, n, m)
            zero = base
            for i in range(n, N):
                zero &= full ^ xs[i]
            marker = base & xs[n]
            for i in range(n + 1, N):
                marker &= full ^ xs[i]
            targets.add(zero); targets.add(marker)
            plan.append((n, N, A, zero, marker))
    L4, _, _ = exact_L(4, targets, 9)
    attained = {}
    for n, N, A, zero, marker in plan:
        LA = small[n][A]
        for form, f in (('zero', zero), ('marker', marker)):
            if f not in L4:
                ok = False
                log.append(f'n={n} N={N} A={A} {form}: L not found up to 12')
                continue
            Lp = L4[f]
            a = Lp <= LA + N - n
            b = Lp >= LA
            c = (A == 0) or (Lp >= N - n)
            if not (a and b and c):
                ok = False
                log.append(f'FAIL n={n} N={N} A={A} {form}: L(A)={LA} L(pad)={Lp}')
            key = (n, N, form)
            attained.setdefault(key, [0, 0])
            if A not in (0, (1 << (1 << n)) - 1):
                attained[key][1] += 1
                if Lp == LA + N - n:
                    attained[key][0] += 1
    for key, (k1, k2) in sorted(attained.items()):
        log.append(f'n={key[0]} N={key[1]} {key[2]} form: upper bound L(A)+N-n attained for {k1} of {k2} non-constant A')
    log.append(f'L(constant 0) = {L4[0]}, L(constant 1) = {L4[full]}; '
               f'L(parity of 3) = {small[3][0b10010110]}; '
               f'max L over 3-variable functions = {max(small[3].values())}')
    log.append(f'Part 1 (Lemma P (a)-(c) on {len(plan)} functions x 2 forms): {"pass" if ok else "FAIL"}')
    return ok


def part2(log):
    ok = True
    # Remark B5: S = floor(2^(n/3)); 2 log2 S + S(S + 2n + 3) < 2^n for n >= 9;
    # and S + 1 >= exp(sqrt n) from some n on.
    first_fail = None
    first_eps = None
    for n in range(1, 400):
        lo, hi = 0, 2 ** (n // 3 + 1)   # S = floor(2^(n/3)), integer cube root by bisection
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid ** 3 <= 2 ** n:
                lo = mid
            else:
                hi = mid - 1
        S = lo
        lhs = (2 * math.log2(S) if S > 0 else 0) + S * (S + 2 * n + 3)
        good = lhs < 2 ** n
        if n >= 9 and not good:
            ok = False
            first_fail = first_fail or n
        if n >= 9 and first_eps is None and S + 1 >= math.exp(math.sqrt(n)):
            first_eps = n
    later_eps = all((int(2 ** (n / 3)) + 1) >= math.exp(math.sqrt(n)) * (1 - 1e-12) for n in range(max(first_eps, 9), 400))
    log.append(f'Remark B5: count < 2^(2^n) for all 9 <= n < 400: {first_fail is None}; '
               f'S+1 >= exp(sqrt n) from n = {first_eps} on (checked to 399): {later_eps}')
    # Remark B4: a_j / a_k = (n/10)^(1/(j-1) - 1/(k-1)) >= 1 for n >= 10, 2 <= j <= k
    worst = 1e9
    for k in range(2, 40):
        for j in range(2, k + 1):
            for n in (10, 11, 50, 1000, 10 ** 6):
                aj = (0.1) ** (j / (j - 1)) * n ** (1 / (j - 1))
                ak = (0.1) ** (k / (k - 1)) * n ** (1 / (k - 1))
                ratio_formula = (n / 10) ** (1 / (j - 1) - 1 / (k - 1))
                if abs(aj / ak - ratio_formula) > 1e-9 * ratio_formula:
                    ok = False
                worst = min(worst, aj / ak)
    log.append(f'Remark B4: min a_j/a_k over the grid (n >= 10) = {worst:.6f} (>= 1: {worst >= 1 - 1e-12})')
    if worst < 1 - 1e-12:
        ok = False
    # Section 4 item 2: at n = 2^((d-1)m), bound B = ((d-2)(n-1)+1) 2^(n^(1/(d-1))) + 1 vs exp(n^(1/(d-1)))
    for d in range(2, 9):
        first = None
        stays = True
        for mm in range(1, 80):
            x = 2.0 ** mm  # n^(1/(d-1))
            lnn = (d - 1) * mm * math.log(2)
            lnB = math.log((d - 2) * (math.exp(lnn) - 1) + 1) + x * math.log(2) if d > 2 else x * math.log(2)
            lnB = lnB + math.log1p(math.exp(-lnB))
            below = lnB < x
            if below and first is None:
                first = mm
            if first is not None and not below:
                stays = False
        log.append(f'Section 4 item 2, d={d}: Theorem A bound < exp(n^(1/(d-1))) at n=2^((d-1)m) from m={first} on (checked to m=79): {stays}')
        ok &= stays and first is not None
    # Corollary A1 (ii): ((r-1)(N-1)+1)K + 1 <= ((r-1)N + 2)K <= (rN + 1)K, N = n^c >= 1, K >= 1
    good = True
    for r in range(1, 30):
        for N in [Fraction(1), Fraction(3, 2), Fraction(2), Fraction(10), Fraction(1000)]:
            for K in (1, 2, 4, 16, 256, 65536):
                e = ((r - 1) * (N - 1) + 1) * K + 1
                if not (e <= ((r - 1) * N + 2) * K <= (r * N + 1) * K):
                    good = False
    log.append(f'Corollary A1 (ii) chain of inequalities on a grid: {good}')
    ok &= good
    log.append(f'Part 2: {"pass" if ok else "FAIL"}')
    return ok


def main():
    log = []
    ok1 = part1(log)
    ok2 = part2(log)
    log.append(f'ALL OK: {ok1 and ok2}')
    print('\n'.join(log))
    return 0 if (ok1 and ok2) else 1


if __name__ == '__main__':
    sys.exit(main())
