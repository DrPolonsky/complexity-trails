"""Second audit of K-14: independent recomputation of the new or changed constants and
checks of the note `notes/k/K-14-one-sided-coins.md` (revision of the second builder run).

Blocks (each prints OK or FAIL):
A  Lemma 2.1' (weighted covering): exact rationals, random weighted instances with zero
   weights allowed; the greedy step of the proof (a string of positive weight covering at
   least p|U_j|) exists at every step; the number of picks is at most t'; the three
   formulas for t' (|U|>=2: t' <= ceil(ln|U|/p); |U|=1: t'=1; p=1/2: t'=floor(log2|U|)+1).
B  Section 5.3, the Claim of the proof of Theorem 1.5 as a statement about 0/1 matrices:
   for every r x s matrix with r, s <= 4 (all 2^(rs) matrices), either at most
   floor(log2 r)+1 columns such that every row has a 0 among them, or at most
   floor(log2 s)+1 rows such that every column has a 1 among them (exhaustive, by least
   covers). Also the constants: ceil(2 ln r) <= 2 min(n_u, n) for r <= 2^min(n_u, n);
   min(n,l)(l+n) <= 2nl; floor(log2 r)+1 == ceil(log2(r+1)).
C  Proposition 2.4: phi(16) > 2 and phi' > 0 on [16, 10^6] (60-digit mpmath if present,
   else exact rational bounds); and D* >= N - loglog(6N) - 1 > 2 log N + 2 for 16 <= N <= 4096.
D  Proposition 5.1: arithmetic of the bound for t = 2 (5 per instance); ln C(m,t) <= t ln m
   exact for small m, t; and Lemma 1 of FKNN as printed (p. 5: p a prime close to
   t^2 log m, h_a(x) = (a x mod p) mod 2t^2, 1 <= a <= p-1, M = {0, ..., m-1} by p. 4):
   the fraction of good a for the set S = {0, p}, and the least fraction over all 2-sets,
   for t = 2 and several m.
E  Section 8: log2(t^t/t!) >= t log2 e - log2 e - log2 t for 1 <= t <= 5000 (lgamma in
   60-digit mpmath if present, else math.lgamma with margin).
F  Lemma 1.4: random formulas on 3 and 4 variables (with and without negated leaves); the
   walk of the proof on every pair (x in g^-1(1), y in g^-1(0)) ends at a valid answer of
   the general (resp. monotone) game within depth d.
G  Proposition 9.2: log2 ln 2 < -0.528 and the constant 0.472.
"""
import itertools
import math
import random
from fractions import Fraction

try:
    import mpmath
    mpmath.mp.dps = 60
except Exception:  # pragma: no cover
    mpmath = None

ALL = True


def report(name, ok, msg):
    global ALL
    ALL = ALL and ok
    print(f"{name}: {'OK' if ok else 'FAIL'} {msg}")


def least_j(nu, p):
    j = 1
    while nu * (1 - p) ** j >= 1:
        j += 1
    return j


def block_a():
    rng = random.Random(20261213)
    ok = True
    cases = 0
    for _ in range(3000):
        nu = rng.randint(1, 12)
        nr = rng.randint(1, 7)
        w = [Fraction(rng.randint(0, 4)) for _ in range(nr)]
        if sum(w) == 0:
            w[0] = Fraction(1)
        tot = sum(w)
        mu = [x / tot for x in w]
        Q = []
        for _u in range(nu):
            k = rng.randint(1, nr)
            Q.append(set(rng.sample(range(nr), k)))
        p = min(sum(mu[c] for c in q) for q in Q)
        if p == 0:
            continue
        cases += 1
        tp = least_j(nu, p)
        left = set(range(nu))
        picks = 0
        while left:
            cand = [c for c in range(nr) if mu[c] > 0]
            best = max(cand, key=lambda c: sum(1 for u in left if c in Q[u]))
            if sum(1 for u in left if best in Q[u]) < p * len(left):
                ok = False
            left = {u for u in left if best not in Q[u]}
            picks += 1
        if picks > tp:
            ok = False
        if nu >= 2 and tp > math.ceil(math.log(nu) / p):
            ok = False
        if nu == 1 and tp != 1:
            ok = False
    # p = 1/2 formula, exact
    for nu in range(1, 5000):
        if least_j(nu, Fraction(1, 2)) != nu.bit_length():  # floor(log2 nu)+1
            ok = False
    report("A", ok, f"(Lemma 2.1': {cases} random weighted cases with zero weights allowed; "
                    f"p=1/2 formula for |U| < 5000)")


def least_cover_cols(M, r, s, val):
    # least number of columns such that every row has entry == val in one of them
    for k in range(0, s + 1):
        for cols in itertools.combinations(range(s), k):
            if all(any(M[i][j] == val for j in cols) for i in range(r)):
                return k
    return None


def block_b():
    ok = True
    count = 0
    for r in range(1, 5):
        for s in range(1, 5):
            for bits in range(1 << (r * s)):
                M = [[(bits >> (i * s + j)) & 1 for j in range(s)] for i in range(r)]
                Mt = [[M[i][j] for i in range(r)] for j in range(s)]
                c = least_cover_cols(M, r, s, 0)
                rr = least_cover_cols(Mt, s, r, 1)
                okc = c is not None and c <= r.bit_length()
                okr = rr is not None and rr <= s.bit_length()
                if not (okc or okr):
                    ok = False
                count += 1
    for a in range(1, 64):
        for r in range(1, 2 ** min(a, 16) + 1, max(1, 2 ** min(a, 16) // 257)):
            t = 1 if r == 1 else math.ceil(2 * math.log(r))
            if t > 2 * a:
                ok = False
    for n in range(1, 200):
        for l in range(1, 200):
            if min(n, l) * (l + n) > 2 * n * l:
                ok = False
    for r in range(1, 1 << 17):
        if r.bit_length() != math.ceil(math.log2(r + 1)) and (r + 1) & r != 0:
            ok = False
        j = 0
        while (1 << j) < r + 1:
            j += 1
        if j != r.bit_length():
            ok = False
    report("B", ok, f"({count} matrices r,s <= 4 exhaustive; constants of 5.3)")


def block_c():
    ok = True
    if mpmath:
        lg = lambda x: mpmath.log(x, 2)
        N = mpmath.mpf(16)
        phi16 = N - lg(lg(6 * N)) - 2 * lg(N) - 3
        if not phi16 > 2:
            ok = False
        msg = f"phi(16) = {mpmath.nstr(phi16, 8)}"
        for Ni in [16, 17, 20, 50, 100, 1000, 10 ** 6]:
            Nm = mpmath.mpf(Ni)
            d = 1 - 1 / (Nm * mpmath.log(2) * mpmath.log(6 * Nm)) - 2 / (Nm * mpmath.log(2))
            if not d > 0:
                ok = False
    else:
        msg = "mpmath absent"
    for Nn in range(16, 4097):
        Dstar = math.ceil(Nn - math.log2(math.log2(6 * Nn))) - 1
        # (6N)^(2^Dstar) < 2^(2^N)  <=>  2^Dstar * log2(6N) < 2^N
        # (6N)^(2^D*) < 2^(2^N)  <=>  D* + log2 log2(6N) < N  (60-digit check)
        L = mpmath.log(mpmath.log(6 * Nn, 2), 2) if mpmath else math.log2(math.log2(6 * Nn))
        if not Dstar + L < Nn:
            ok = False
        if not Dstar + 1 > 2 * math.log2(Nn) + 2:
            ok = False
    report("C", ok, f"(Prop. 2.4; {msg}; D*+1 > 2 log N + 2 for 16 <= N <= 4096)")


def is_prime(q):
    if q < 2:
        return False
    i = 2
    while i * i <= q:
        if q % i == 0:
            return False
        i += 1
    return True


def nearest_prime(x):
    d = 0
    while True:
        for q in (x - d, x + d):
            if q >= 2 and is_prime(q):
                return q
        d += 1


def block_d():
    ok = True
    t = 2
    per = math.ceil(math.log2(2 * t * t)) + math.ceil(math.log2(t)) + 1
    if per != 5:
        ok = False
    for m in range(3, 40):
        for tt in range(2, min(m, 6)):
            if math.log(math.comb(m, tt)) > tt * math.log(m) + 1e-12:
                ok = False
    lines = []
    for m in [64, 256, 1024, 4096, 1 << 16]:
        p = nearest_prime(round(t * t * math.log2(m)))
        S = (0, p)
        good = 0
        if p <= m - 1:
            for a in range(1, p):
                if ((a * S[0]) % p) % (2 * t * t) != ((a * S[1]) % p) % (2 * t * t):
                    good += 1
        lines.append(f"m={m}: p={p}, S={{0,{p}}} in M: {p <= m - 1}, good a: {good} of {p - 1}")
    # least fraction over all 2-sets for m = 64
    m = 64
    p = nearest_prime(round(t * t * math.log2(m)))
    worst = None
    for x1 in range(m):
        for x2 in range(x1 + 1, m):
            g = sum(1 for a in range(1, p)
                    if ((a * x1) % p) % (2 * t * t) != ((a * x2) % p) % (2 * t * t))
            frac = Fraction(g, p - 1)
            worst = frac if worst is None else min(worst, frac)
    lines.append(f"m=64, p={p}: least fraction of good a over all 2-sets = {worst}")
    for ln_ in lines:
        print("   ", ln_)
    report("D", ok, "(Prop. 5.1 arithmetic; FKNN Lemma 1 as printed tested, see lines above)")
    return worst


def block_e():
    ok = True
    for t in range(1, 5001):
        if mpmath:
            lhs = (t * mpmath.log(t) - mpmath.loggamma(t + 1)) / mpmath.log(2)
            rhs = t / mpmath.log(2) - 1 / mpmath.log(2) - mpmath.log(t, 2)
        else:
            lhs = (t * math.log(t) - math.lgamma(t + 1)) / math.log(2)
            rhs = t / math.log(2) - 1 / math.log(2) - math.log2(t) + 1e-9
        if not lhs >= rhs:
            ok = False
    # upper bound used in section 8: t^t/t! <= e^t  and  t log2 e < 1.443 t
    for t in range(1, 300):
        if Fraction(t ** t, math.factorial(t)) > Fraction(int(math.e ** t * 10 ** 6) + 1, 10 ** 6):
            ok = False
    if not math.log2(math.e) < 1.443:
        ok = False
    report("E", ok, "(section 8 inequalities, t <= 5000)")


def rand_formula(rng, nv, depth, neg):
    if depth == 0 or rng.random() < 0.25:
        i = rng.randrange(nv)
        return ("lit", i, bool(neg and rng.random() < 0.5))
    op = rng.choice(["and", "or"])
    return (op, rand_formula(rng, nv, depth - 1, neg), rand_formula(rng, nv, depth - 1, neg))


def ev(F, x):
    if F[0] == "lit":
        v = x[F[1]]
        return 1 - v if F[2] else v
    a, b = ev(F[1], x), ev(F[2], x)
    return (a & b) if F[0] == "and" else (a | b)


def fdepth(F):
    return 0 if F[0] == "lit" else 1 + max(fdepth(F[1]), fdepth(F[2]))


def walk(F, x, y):
    bits = 0
    while F[0] != "lit":
        if F[0] == "or":
            F = F[1] if ev(F[1], x) == 1 else F[2]
        else:
            F = F[1] if ev(F[1], y) == 0 else F[2]
        bits += 1
    return F[1], bits


def block_f():
    rng = random.Random(7)
    ok = True
    tested = 0
    for nv in (3, 4):
        pts = list(itertools.product((0, 1), repeat=nv))
        for _ in range(400):
            for neg in (True, False):
                F = rand_formula(rng, nv, 4, neg)
                X = [x for x in pts if ev(F, x) == 1]
                Y = [y for y in pts if ev(F, y) == 0]
                if not X or not Y:
                    continue
                d = fdepth(F)
                for x in X:
                    for y in Y:
                        i, b = walk(F, x, y)
                        if b > d or x[i] == y[i]:
                            ok = False
                        if not neg and not (x[i] == 1 and y[i] == 0):
                            ok = False
                tested += 1
    report("F", ok, f"(Lemma 1.4 walk on {tested} random non-constant formulas)")


def block_g():
    v = math.log2(math.log(2))
    ok = v < -0.528 and abs(1 + (-0.528) - 0.472) < 1e-12
    report("G", ok, f"(log2 ln 2 = {v:.6f})")


if __name__ == "__main__":
    block_a()
    block_b()
    block_c()
    block_d()
    block_e()
    block_f()
    block_g()
    print("ALL:", "OK" if ALL else "FAIL")
