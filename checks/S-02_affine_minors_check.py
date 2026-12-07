"""S-02 check: Boolean functions whose identification minors are all affine.

Claim (Lemma M in notes/s/S-02-schaefer-symmetric.md): for n >= 4, an n-ary
Boolean function f such that every minor obtained by identifying two of its
variables is affine (degree <= 1 over GF(2)) is itself affine.
For n = 3 the claim fails (majority is a witness).

Method 1 (all n from 3 to 8): linear algebra over GF(2) on algebraic normal forms.
The map f -> (degree >= 2 part of each identification minor) is linear. The claim
says its kernel is exactly the affine functions, of dimension n + 1.

Method 2 (n = 3 and n = 4): brute force over all truth tables, with an independent
affinity test: f is affine iff f(x)+f(y)+f(z)+f(x^y^z) = 0 for all x, y, z.
"""
import itertools
import sys


def anf_constraints(n):
    """Rows over GF(2), as int bitmasks over the 2^n ANF coefficients c_M."""
    rows = []
    for i, j in itertools.combinations(range(n), 2):
        # minor: x_j := x_i. Monomial M maps to (M - {j}) | {i} if j in M, else M.
        image = {}
        for M in range(1 << n):
            S = ((M & ~(1 << j)) | (1 << i)) if (M >> j) & 1 else M
            image.setdefault(S, 0)
            image[S] |= 1 << M
        for S, row in image.items():
            if bin(S).count("1") >= 2:
                rows.append(row)
    return rows


def gf2_rank(rows):
    basis = {}
    rank = 0
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in basis:
                r ^= basis[h]
            else:
                basis[h] = r
                rank += 1
                break
    return rank


def method1():
    out = []
    for n in range(3, 9):
        rank = gf2_rank(anf_constraints(n))
        kernel = (1 << n) - rank
        out.append((n, kernel, n + 1))
        print(f"method1 n={n}: dim kernel = {kernel}, dim affine = {n + 1}, "
              f"equal = {kernel == n + 1}")
    return out


def is_affine(tt, m):
    N = 1 << m
    for x in range(N):
        for y in range(N):
            for z in range(N):
                if tt[x] ^ tt[y] ^ tt[z] ^ tt[x ^ y ^ z]:
                    return False
    return True


def minor(tt, n, i, j):
    """Truth table of f with x_j := x_i, on the variables other than j."""
    others = [k for k in range(n) if k != j]
    res = []
    for y in range(1 << (n - 1)):
        x = 0
        for pos, k in enumerate(others):
            if (y >> pos) & 1:
                x |= 1 << k
        if (x >> i) & 1:
            x |= 1 << j
        res.append(tt[x])
    return res


def method2(n):
    pairs = list(itertools.combinations(range(n), 2))
    # Precompute affinity of all (n-1)-ary truth tables.
    m = n - 1
    aff_small = {}
    for bits in range(1 << (1 << m)):
        tt = tuple((bits >> x) & 1 for x in range(1 << m))
        aff_small[tt] = is_affine(tt, m)
    count_all_minors_affine = 0
    count_nonaffine_with_affine_minors = 0
    examples = []
    for bits in range(1 << (1 << n)):
        tt = [(bits >> x) & 1 for x in range(1 << n)]
        if all(aff_small[tuple(minor(tt, n, i, j))] for i, j in pairs):
            count_all_minors_affine += 1
            if not is_affine(tt, n):
                count_nonaffine_with_affine_minors += 1
                if len(examples) < 3:
                    examples.append(bits)
    print(f"method2 n={n}: functions with all minors affine = "
          f"{count_all_minors_affine}; of these non-affine = "
          f"{count_nonaffine_with_affine_minors}; examples (truth-table ints) = {examples}")
    return count_nonaffine_with_affine_minors


if __name__ == "__main__":
    print("python", sys.version.split()[0])
    r1 = method1()
    n3 = method2(3)
    n4 = method2(4)
    ok = all(k == a for (n, k, a) in r1 if n >= 4) and n4 == 0 and n3 > 0
    print("RESULT:", "claim holds for n = 4..8 (method 1) and n = 4 (method 2); "
          "fails for n = 3 as expected" if ok else "MISMATCH")
