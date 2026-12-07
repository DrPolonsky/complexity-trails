"""Third audit of S-02 (diff check): one computation.

Claim under test (note S-02, Section 0, status paragraph, third run): "a bijunctive or
affine language that also lies in an earlier class has a first-order selector".

Counterexample family. Gamma = {Z, O, L} with Z = {0}, O = {1}, L = {(a,b): a <= b}.
Gamma is Horn, dual Horn and bijunctive (AND, OR, majority preserve every relation),
not 0-valid (O) and not 1-valid (Z). Instance A_n: two directed L-paths
u_0 -> ... -> u_n with O(u_0), and v_0 -> ... -> v_n with Z(v_n).
The check: (1) the polymorphism facts; (2) A_n has exactly one solution, u = 1, v = 0;
(3) for r < n/2 the radius-r Gaifman balls around u_{n//2} and v_{n//2} are isomorphic
with the centres matched. By Gaifman's theorem a first-order formula of quantifier rank
q cannot separate the two centres once n is large against 7^q, so no first-order
formula defines the unique solution: Gamma has an LFP selector (least solution) and no
first-order one. Gaifman's theorem is used, not checked.
Run: python3 -I checks/audit3_S-02_check.py
"""
import itertools

Z = {(0,)}
O = {(1,)}
L = {(0, 0), (0, 1), (1, 1)}
LANG = [Z, O, L]


def preserves(f, n, R):
    r = len(next(iter(R)))
    for rows in itertools.product(sorted(R), repeat=n):
        out = tuple(f(*[row[i] for row in rows]) for i in range(r))
        if out not in R:
            return False
    return True


def pol(f, n):
    return all(preserves(f, n, R) for R in LANG)


facts = {
    "AND": pol(lambda x, y: x & y, 2),
    "OR": pol(lambda x, y: x | y, 2),
    "majority": pol(lambda x, y, z: (x & y) | (x & z) | (y & z), 3),
    "const0": pol(lambda x: 0, 1),
    "const1": pol(lambda x: 1, 1),
}
print("polymorphisms of {Z, O, <=}:", facts)


def instance(n):
    U = [("u", i) for i in range(n + 1)] + [("v", i) for i in range(n + 1)]
    Lt = [(("u", i), ("u", i + 1)) for i in range(n)] + [(("v", i), ("v", i + 1)) for i in range(n)]
    Ot = [("u", 0)]
    Zt = [("v", n)]
    return U, Lt, Ot, Zt


def solutions(n):
    U, Lt, Ot, Zt = instance(n)
    sols = []
    for vals in itertools.product((0, 1), repeat=len(U)):
        s = dict(zip(U, vals))
        if all(s[a] <= s[b] for a, b in Lt) and all(s[a] == 1 for a in Ot) and all(s[a] == 0 for a in Zt):
            sols.append(s)
    return sols


def ball(n, centre, r):
    U, Lt, Ot, Zt = instance(n)
    adj = {x: set() for x in U}
    for a, b in Lt:
        adj[a].add(b)
        adj[b].add(a)
    dist = {centre: 0}
    frontier = [centre]
    for d in range(1, r + 1):
        nxt = []
        for x in frontier:
            for y in adj[x]:
                if y not in dist:
                    dist[y] = d
                    nxt.append(y)
        frontier = nxt
    B = set(dist)
    return B, [e for e in Lt if e[0] in B and e[1] in B], [x for x in Ot if x in B], [x for x in Zt if x in B]


def iso_balls(n, r):
    c1, c2 = ("u", n // 2), ("v", n // 2)
    B1, L1, O1, Z1 = ball(n, c1, r)
    B2, L2, O2, Z2 = ball(n, c2, r)
    # the map u_i -> v_i on the ball
    f = {x: ("v", x[1]) for x in B1}
    return (set(f.values()) == B2 and {(f[a], f[b]) for a, b in L1} == set(L2)
            and {f[x] for x in O1} == set(O2) and {f[x] for x in Z1} == set(Z2) and f[c1] == c2)


ok = facts["AND"] and facts["OR"] and facts["majority"] and not facts["const0"] and not facts["const1"]
for n in range(2, 9):
    sols = solutions(n)
    unique = len(sols) == 1 and all(sols[0][("u", i)] == 1 and sols[0][("v", i)] == 0 for i in range(n + 1))
    rs = [r for r in range(0, n) if 2 * r < n]
    isos = all(iso_balls(n, r) for r in rs if r < n // 2)
    print(f"n={n}: solutions={len(sols)} unique u=1,v=0: {unique}; "
          f"balls of radius r < n/2 around u_mid and v_mid isomorphic: {isos}")
    ok = ok and unique and isos
print("RESULT:", "counterexample confirmed" if ok else "SEE ABOVE")
