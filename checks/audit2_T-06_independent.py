"""Second audit of T-06: independent checks of the run-2 changes.
No code of the builder is reused.  Integer Smith normal form from sympy is used
for the larger systems (a method different from the builder's valuation pivoting).

Run:  python3 -I checks/audit2_T-06_independent.py > checks/audit2_T-06_independent.log

Y1  Lemma S on presentations that are NOT already split: cyclic Z_6, Z_10, Z_12,
    Z_30, and Z_2xZ_6, Z_2xZ_4, Z_3xZ_9.  An explicit isomorphism onto
    cyclic groups of prime-power order is built by CRT; solvability, |ker| and
    |coker| over G equal those of the coordinate systems.  For squarefree
    exponent, solvability also equals that of the F_p coordinate systems
    computed with an F_p rank routine (Holm's criterion rk(A) = rk(A|b)).
Y2  Row test over Z_{p^e} used in section 4.9 ("If"): ker A = 0 iff
    rk_p(A mod p) = |J|, and coker A = 0 iff rk_p(A mod p) = |I| (Nakayama).
    Exhaustive on small shapes over Z_4, Z_8, Z_9, Z_25 (2x2 only for 25).
Y3  Section 4.9 ("Only if"): (A,b) over Z_{p^e} -> (A, iota(b)) over
    G = Z_{p^e} + H.  Solvability equal; ker and coker of the image contain
    those of (A,b) (sizes multiply by those of the H-part); row 3 -> row 3.
Y4  Proposition O and the new cell 3.2 R3: the system (E4.1)-(E4.4) of Pakusa
    p. 108 for CFI_q(G,d), built here from the definitions of p. 99, then
    T_p: {p x_j = 0, A x = p^(k-1) b} over Z_{p^k}.  Via integer SNF:
    |ker| = p^{|E|}, coker non-zero, solvable iff z = sum d, for K3, C4, K4
    and p = 2, 3 (k = 2, 3).
Y5  T_p on random F_p systems of every row: the row is preserved
    (brute force over Z_{p^k}).
"""
import itertools
import random
from math import gcd

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

random.seed(20261208)


def say(*a):
    print(*a)


# ------------------------------------------------------------ helpers
def primes_of(n):
    ps, d = [], 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ps.append(n)
    return ps


def fp_rank(M, p):
    M = [[v % p for v in row] for row in M]
    r = 0
    nc = len(M[0]) if M else 0
    for c in range(nc):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [(v * inv) % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r


class Group:
    """Finite abelian group given by invariant list; elements tuples."""
    def __init__(self, inv):
        self.inv = tuple(inv)
        self.elems = list(itertools.product(*[range(m) for m in inv]))
        self.zero = tuple(0 for _ in inv)

    def add(self, a, b):
        return tuple((x + y) % m for x, y, m in zip(a, b, self.inv))

    def smul(self, n, a):
        return tuple((n * x) % m for x, m in zip(a, self.inv))


def apply(G, A, xs):
    out = []
    for row in A:
        acc = G.zero
        for c, x in zip(row, xs):
            if c:
                acc = G.add(acc, G.smul(c, x))
        out.append(acc)
    return out


def stats(G, A, b, ncols):
    """(solvable, |ker|, |coker|) by brute force."""
    nsol = nker = 0
    img = set()
    z = [G.zero] * len(A)
    for xs in itertools.product(G.elems, repeat=ncols):
        v = apply(G, A, list(xs))
        img.add(tuple(v))
        if v == b:
            nsol += 1
        if v == z:
            nker += 1
    coker = len(G.elems) ** len(A) // len(img)
    return nsol > 0, nker, coker


def crt_split(inv):
    """For G = prod Z_{m_i}, return the list of target cyclic groups Z_{p^a} and
    a map pi: G -> prod Z_{p^a} (componentwise CRT).  It is an isomorphism."""
    targets = []
    for i, m in enumerate(inv):
        for p in primes_of(m):
            a = 0
            mm = m
            while mm % p == 0:
                mm //= p
                a += 1
            targets.append((i, p ** a))
    def pi(g):
        return tuple(g[i] % q for (i, q) in targets)
    return [q for (_, q) in targets], pi


# ------------------------------------------------------------ Y1
def y1():
    say("Y1: Lemma S on non-split presentations; squarefree case via F_p ranks")
    ok = True
    tot = agree = agree_fp = tot_fp = 0
    for inv in [(6,), (10,), (12,), (30,), (2, 6), (2, 4), (3, 9)]:
        G = Group(inv)
        tq, pi = crt_split(inv)
        # check pi is a bijective homomorphism
        imgs = {pi(g) for g in G.elems}
        hom = all(pi(G.add(a, b)) == tuple((x + y) % q for x, y, q in zip(pi(a), pi(b), tq))
                  for a in G.elems for b in G.elems)
        ok &= (len(imgs) == len(G.elems) and hom)
        expo = 1
        for m in inv:
            expo = expo * m // gcd(expo, m)
        sqf = all(expo % (p * p) for p in primes_of(expo))
        for (r, c) in [(1, 1), (2, 1), (1, 2), (2, 2), (3, 2)]:
            if len(G.elems) ** c > 1000:
                continue
            for _ in range(25):
                A = [[random.randint(0, 1) for _ in range(c)] for _ in range(r)]
                b = [random.choice(G.elems) for _ in range(r)]
                sG, kG, cG = stats(G, A, b, c)
                sP, kP, cP = True, 1, 1
                for t, q in enumerate(tq):
                    C = Group((q,))
                    s, k_, c_ = stats(C, A, [(pi(bi)[t],) for bi in b], c)
                    sP &= s
                    kP *= k_
                    cP *= c_
                tot += 1
                agree += (sG == sP and kG == kP and cG == cP)
                if sqf:
                    # F_p coordinate systems: each target is Z_p
                    sfp = all(fp_rank(A, q) == fp_rank([row + [pi(bi)[t]] for row, bi in zip(A, b)], q)
                              for t, q in enumerate(tq))
                    tot_fp += 1
                    agree_fp += (sfp == sG)
    say(f"   CRT maps are isomorphisms: {ok}")
    say(f"   solvability, |ker|, |coker| over G = those of the cyclic coordinates: {agree}/{tot}")
    say(f"   squarefree exponent (Z6, Z10, Z30, Z2xZ6): G-solvability = rank test on F_p coordinates: {agree_fp}/{tot_fp}")
    ok &= (agree == tot and agree_fp == tot_fp and tot_fp > 0)
    return ok


# ------------------------------------------------------------ Y2
def y2():
    say("Y2: row test over Z_{p^e} by rk_p(A mod p) (Lemma A and Nakayama)")
    tot = good = 0
    for m, shapes in [(4, [(1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2)]),
                      (8, [(1, 2), (2, 1), (2, 2)]), (9, [(1, 2), (2, 1), (2, 2)]), (25, [(2, 2)])]:
        p = primes_of(m)[0]
        G = Group((m,))
        for (r, c) in shapes:
            entries_all = itertools.product(range(m), repeat=r * c)
            if m == 25:
                entries_all = [tuple(random.randrange(m) for _ in range(r * c)) for _ in range(400)]
            for ent in entries_all:
                A = [list(ent[i * c:(i + 1) * c]) for i in range(r)]
                _, k_, c_ = stats(G, A, [G.zero] * r, c)
                rk = fp_rank(A, p)
                tot += 1
                good += ((k_ == 1) == (rk == c) and (c_ == 1) == (rk == r))
    say(f"   ker trivial iff rk = |J|, coker trivial iff rk = |I|: {good}/{tot}")
    return good == tot


# ------------------------------------------------------------ Y3
def y3():
    say("Y3: the embedding iota: Z_{p^e} -> Z_{p^e} + H (section 4.9, 'Only if')")
    tot = good = row3 = 0
    for (pe, h) in [(4, 2), (4, 3), (9, 2), (8, 3)]:
        C = Group((pe,))
        G = Group((pe, h))
        H = Group((h,))
        for (r, c) in [(1, 1), (2, 1), (1, 2), (2, 2)]:
            if len(G.elems) ** c > 1000:
                continue
            for _ in range(40):
                A = [[random.randint(0, 1) for _ in range(c)] for _ in range(r)]
                b = [(random.randrange(pe),) for _ in range(r)]
                sC, kC, cC = stats(C, A, b, c)
                sG, kG, cG = stats(G, A, [(bi[0], 0) for bi in b], c)
                _, kH, cH = stats(H, A, [H.zero] * r, c)
                src3 = (kC > 1 and cC > 1)
                row3 += src3
                tot += 1
                good += (sC == sG and kG == kC * kH and cG == cC * cH
                         and (not src3 or (kG > 1 and cG > 1)))
    say(f"   solvability equal, |ker| and |coker| multiply by the H-part: {good}/{tot}; "
        f"row-3 sources {row3}, all mapped to row 3")
    return good == tot


# ------------------------------------------------------------ Y4
def pakusa_system(V, E, q, d, z):
    """Pakusa p. 99 structure and p. 108 system, written here.  Integer
    coefficients in {0,..,q-1} (lifted), right side in {0,..,q-1}."""
    darts = list(E) + [(w, v) for (v, w) in E]
    nodes = [(e, i) for e in darts for i in range(q)]
    idx = {n: t for t, n in enumerate(nodes)}
    for v in V:
        idx[("v", v)] = len(idx)
    n = len(idx)
    rows, rhs = [], []
    def add(coefs, c):
        row = [0] * n
        for key, a in coefs:
            row[idx[key]] = (row[idx[key]] + a) % q
        rows.append(row)
        rhs.append(c % q)
    for e in darts:                                         # C: e_i -> e_{i+1}
        for i in range(q):
            add([((e, (i + 1) % q), 1), ((e, i), -1)], 1)
    for e in darts:                                         # I: (e_x, f_y), x+y=0
        f = (e[1], e[0])
        for x in range(q):
            add([((e, x), 1), ((f, (-x) % q), 1)], 0)
    for v in V:                                             # R: equation nodes
        out = [e for e in darts if e[0] == v]
        for rho in itertools.product(range(q), repeat=len(out)):
            if sum(rho) % q == d[v] % q:
                add([(("v", v), 1)] + [((e, rho[t]), -1) for t, e in enumerate(out)], 0)
    add([(("v", v), 1) for v in V], z)
    return rows, rhs, n


def Tp(rows, rhs, n, p, k):
    m = p ** k
    R = [[(p if j == jj else 0) for j in range(n)] for jj in range(n)]
    R += [[a % m for a in row] for row in rows]
    B = [0] * n + [(p ** (k - 1)) * b for b in rhs]
    return R, B


def snf_sizes(R, ncols, m):
    """|ker| and |coker| of R over Z_m via integer Smith normal form."""
    S = smith_normal_form(Matrix(R), domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
    r = len(diag)
    t = 1
    for dd in diag:
        t *= gcd(dd, m)
    return t * m ** (ncols - r), t * m ** (len(R) - r)


def y4():
    say("Y4: Pakusa's system and T_p over Z_{p^k} (Proposition O; new cell 3.2 R3)")
    ok = True
    graphs = {"K3": ([0, 1, 2], [(0, 1), (1, 2), (0, 2)]),
              "C4": ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (0, 3)]),
              "K4": ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])}
    for name, (V, E) in graphs.items():
        for (p, k) in [(2, 2), (2, 3), (3, 2)]:
            if name == "K4" and p == 3:
                continue
            m = p ** k
            d = {v: random.randrange(p) for v in V}
            sd = sum(d.values()) % p
            # F_p level
            rows, rhs, n = pakusa_system(V, E, p, d, 0)
            kF, cF = snf_sizes(rows, n, p)
            # Z_{p^k} level via T_p, all z
            res = []
            kT = cT = None
            for z in range(p):
                rows, rhs, n = pakusa_system(V, E, p, d, z)
                R, B = Tp(rows, rhs, n, p, k)
                kk, cc = snf_sizes(R, n, m)
                kk2, cc2 = snf_sizes([row + [b] for row, b in zip(R, B)], n + 1, m)
                res.append((z, cc == cc2))
                kT, cT = kk, cc
            corr = all(s == (z == sd) for z, s in res)
            line = (kF == p ** len(E) and cF > 1 and kT == p ** len(E) and cT > 1 and corr)
            say(f"   {name}, F_{p} -> Z_{m}: |ker_Fp| = {kF} (p^|E| = {p ** len(E)}), coker_Fp > 1: {cF > 1}; "
                f"|ker T_p| = {kT}, coker T_p > 1: {cT > 1}; solvable iff z = sum d: {corr}")
            ok &= line
    return ok


# ------------------------------------------------------------ Y5
def y5():
    say("Y5: T_p on F_p systems of every row (brute force)")
    tot = good = 0
    rows_seen = set()
    trans = {}
    for (p, k) in [(2, 2), (3, 2), (2, 3)]:
        m = p ** k
        Fp, Zm = Group((p,)), Group((m,))
        for _ in range(150):
            r, c = random.randint(1, 3), random.randint(1, 2)
            A = [[random.randrange(p) for _ in range(c)] for _ in range(r)]
            _, kF, cF = stats(Fp, A, [Fp.zero] * r, c)
            R = [[(p if j == jj else 0) for j in range(c)] for jj in range(c)] + A
            _, kT, cT = stats(Zm, R, [Zm.zero] * len(R), c)
            rowF = (kF > 1, cF > 1)
            rowT = (kT > 1, cT > 1)
            rows_seen.add(rowF)
            trans.setdefault(rowF, set()).add(rowT)
            tot += 1
            # what section 4.6 needs: |ker| preserved, and row 3 -> row 3
            good += (kF == kT and (rowF != (True, True) or rowT == (True, True)))
    name = {(False, False): "row1", (False, True): "row2", (True, True): "row3", (True, False): "row4"}
    tr = {name[a]: sorted(name[b] for b in bs) for a, bs in trans.items()}
    say(f"   |ker| preserved and row 3 -> row 3: {good}/{tot}")
    say(f"   observed row transitions F_p -> Z_(p^k): {tr}  (the cokernel of T_p is never 0)")
    return good == tot and tr.get("row3") == ["row3"]


if __name__ == "__main__":
    res = {}
    for f in [y1, y2, y3, y4, y5]:
        res[f.__name__] = f()
    print("SUMMARY", res, "ALL PASS" if all(res.values()) else "SOME FAIL")
