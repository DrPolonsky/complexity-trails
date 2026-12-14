#!/usr/bin/env python3
"""
Checks for the note on idempotence and the graph state sums (Round 35, 13 Dec 2026).

Standard library and numpy only. Runs in a few seconds.

The note is notes/k/K-22-DRAFT-state-sums-and-idempotence.md, section 9; the issue is
K-25 of e2/BOARD.md.  Written by the analysis session.  Changed by the chair at intake
(13 Dec 2026) in one point only: the two output files are written beside the script,
under its name, and no longer into the working directory.  If numpy is not installed:
  uv run --python 3.13 --with numpy python checks/K-25_idempotence_check.py

Objects.  G a finite graph with d vertices, q states per edge.  The table at vertex v
has one variable x[v,a] for each tuple a of labels on the edges at v.  The variables at v
form a "slot".

  Z   = sum over edge labelings c of prod_v x[v, c restricted to the edges at v]
        (the state sum of the source; set-multilinear, one variable per slot).
  g   = prod over edges e=(u,v) of  sum_c R[u,e,c] * R[v,e,c],
        R[v,e,c] = sum of the x[v,a] with a(e)=c          (a "marginal" linear form).
  g2  = prod over edges e=(u,v) and bits t of ( B*B' + Bbar*Bbar' ),
        B = sum of the x[u,a] whose label on e has bit t equal to 1, Bbar the same for 0.
  W   = the 0/1 inputs with at most one 1 in each slot.

Claims checked (each is an assertion; the script stops on the first failure).

 A. As formal polynomials: every monomial of g whose support takes exactly one variable
    from each slot has exponent deg(v) at slot v; so the set-multilinear part of g is 0
    as soon as some vertex has degree at least 2.  The coefficients of the monomials
    prod_v x[v,a_v]^deg(v) are 1 on consistent tuples and 0 elsewhere (the graph tensor).
 B. After the reduction x^2 = x: g = Z + (monomials with two different variables from one
    slot).  Hence g = Z on W, and the top mixed difference of g at the origin
    (the "slot tensor" of the Boolean ring) is the graph tensor.
 C. On the whole cube g and Z differ (counted over the integers and modulo 2).
 D. The same for g2 (W only), with e*log2(q) additions.
 E. Re-reading one slot of a path: the product of two formal segment sums glued at a
    junction slot agrees with Z on W; its set-multilinear part is 0; the junction has
    exponent 2.
 F. The product rule of the Boolean ring on W ("union product"):
    (PQ)_alpha = sum over beta union gamma = alpha of P_beta * Q_gamma, entrywise on the
    overlap; checked on random integer functions.
 G. A term P_beta * Q_gamma with overlap O has rank at most prod_{v in O} N_v across the
    cut (beta | rest); attained by random data.
 H. Flattening rank of the graph tensor of a path across the odd/even cut is q^e
    (so a formula over single-slot leaves needs at least e*log2(q) additions).
"""
import itertools
import json
import os
import random
import sys
import time
from collections import defaultdict

import numpy as np

T0 = time.time()
LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


# ----------------------------------------------------------------------------- graphs
def path(d):
    return d, [(i, i + 1) for i in range(d - 1)]


def cycle(d):
    return d, [(i, (i + 1) % d) for i in range(d)]


def star(k):
    return k + 1, [(0, i) for i in range(1, k + 1)]


def grid(r, c):
    idx = lambda i, j: i * c + j
    ed = []
    for i in range(r):
        for j in range(c):
            if j + 1 < c:
                ed.append((idx(i, j), idx(i, j + 1)))
            if i + 1 < r:
                ed.append((idx(i, j), idx(i + 1, j)))
    return r * c, ed


class Sys:
    """Slots, variables, marginals and evaluators for (G, q)."""

    def __init__(self, G, q):
        self.d, self.edges = G
        self.q = q
        d, edges = self.d, self.edges
        self.inc = [[] for _ in range(d)]
        for ei, (u, v) in enumerate(edges):
            self.inc[u].append(ei)
            self.inc[v].append(ei)
        self.var = {}
        self.slot_of = []
        self.entry_of = []
        self.slots = []
        for v in range(d):
            ids = []
            for a in itertools.product(range(q), repeat=len(self.inc[v])):
                self.var[(v, a)] = len(self.slot_of)
                ids.append(len(self.slot_of))
                self.slot_of.append(v)
                self.entry_of.append(a)
            self.slots.append(ids)
        self.n = len(self.slot_of)
        # consistent index tuples = monomials of Z
        self.Zmons = []
        for c in itertools.product(range(q), repeat=len(edges)):
            self.Zmons.append(tuple(self.var[(v, tuple(c[e] for e in self.inc[v]))] for v in range(d)))
        self.Zset = set(self.Zmons)
        # marginals
        self.marg = {}
        for v in range(d):
            for pos, ei in enumerate(self.inc[v]):
                for c in range(q):
                    self.marg[(v, ei, c)] = [x for x in self.slots[v] if self.entry_of[x][pos] == c]
        self.w = (q - 1).bit_length()
        self.bit = {}
        for v in range(d):
            for pos, ei in enumerate(self.inc[v]):
                for t in range(self.w):
                    for b in (0, 1):
                        self.bit[(v, ei, t, b)] = [x for x in self.slots[v]
                                                   if (self.entry_of[x][pos] >> t) & 1 == b]

    # --- direct evaluation on a set of variables that are 1
    def eval_Z(self, on):
        return sum(1 for mon in self.Zmons if all(x in on for x in mon))

    def eval_g(self, on):
        prod = 1
        for ei, (u, v) in enumerate(self.edges):
            s = 0
            for c in range(self.q):
                ru = sum(1 for x in self.marg[(u, ei, c)] if x in on)
                if ru:
                    s += ru * sum(1 for x in self.marg[(v, ei, c)] if x in on)
            prod *= s
            if prod == 0:
                return 0
        return prod

    def eval_g2(self, on):
        prod = 1
        for ei, (u, v) in enumerate(self.edges):
            for t in range(self.w):
                b1 = sum(1 for x in self.bit[(u, ei, t, 1)] if x in on)
                b0 = sum(1 for x in self.bit[(u, ei, t, 0)] if x in on)
                c1 = sum(1 for x in self.bit[(v, ei, t, 1)] if x in on)
                c0 = sum(1 for x in self.bit[(v, ei, t, 0)] if x in on)
                prod *= b1 * c1 + b0 * c0
                if prod == 0:
                    return 0
        return prod

    def W_points(self):
        """All choices of 'nothing or one variable' per slot."""
        return itertools.product(*[[None] + ids for ids in self.slots])


# -------------------------------------------------------------- formal polynomials
def pmul(p, r):
    out = defaultdict(int)
    for m1, c1 in p.items():
        d1 = dict(m1)
        for m2, c2 in r.items():
            dd = dict(d1)
            for x, e in m2:
                dd[x] = dd.get(x, 0) + e
            out[tuple(sorted(dd.items()))] += c1 * c2
    return {m: c for m, c in out.items() if c}


def padd(p, r):
    out = defaultdict(int)
    for m, c in p.items():
        out[m] += c
    for m, c in r.items():
        out[m] += c
    return {m: c for m, c in out.items() if c}


def lin(vs):
    return {((x, 1),): 1 for x in vs}


def formal_g(S):
    g = {(): 1}
    for ei, (u, v) in enumerate(S.edges):
        f = {}
        for c in range(S.q):
            f = padd(f, pmul(lin(S.marg[(u, ei, c)]), lin(S.marg[(v, ei, c)])))
        g = pmul(g, f)
    return g


def transversal_part(S, poly):
    """Monomials whose support has exactly one variable in each slot: {(index tuple, exponents): coeff}."""
    out = {}
    for m, c in poly.items():
        by = defaultdict(list)
        for x, e in m:
            by[S.slot_of[x]].append((x, e))
        if len(by) == S.d and all(len(l) == 1 for l in by.values()):
            out[(tuple(by[v][0][0] for v in range(S.d)), tuple(by[v][0][1] for v in range(S.d)))] = c
    return out


def reduce_idempotent(poly):
    red = defaultdict(int)
    for m, c in poly.items():
        red[frozenset(x for x, _ in m)] += c
    return {s: c for s, c in red.items() if c}


def cube_values(red, n):
    arr = np.zeros(1 << n, dtype=np.int64)
    for s, c in red.items():
        mask = 0
        for x in s:
            mask |= 1 << x
        arr[mask] += c
    for i in range(n):
        a = arr.reshape(-1, 2, 1 << i)
        a[:, 1, :] += a[:, 0, :]
    return arr


def slot_tensor_by_differences(S, f_on_W):
    """Top mixed difference at the origin, for every index tuple; f_on_W maps W points to values."""
    d = S.d
    bad = 0
    total = 0
    subsets = list(itertools.product((0, 1), repeat=d))
    for idx in itertools.product(*S.slots):
        val = 0
        for keep in subsets:
            pt = tuple(idx[v] if keep[v] else None for v in range(d))
            val += (-1) ** (d - sum(keep)) * f_on_W[pt]
        total += 1
        if val != (1 if idx in S.Zset else 0):
            bad += 1
    return total, bad


RESULTS = {"cases": []}


def run_case(name, G, q, formal=True, cube=True, bits=False):
    S = Sys(G, q)
    d, e = S.d, len(S.edges)
    degs = [len(S.inc[v]) for v in range(d)]
    rec = {"graph": name, "q": q, "d": d, "edges": e, "variables": S.n, "degrees": degs}
    # values on W by direct evaluation
    gW, zW = {}, {}
    nW = 0
    for pt in S.W_points():
        on = frozenset(x for x in pt if x is not None)
        gW[pt] = S.eval_g(on)
        zW[pt] = S.eval_Z(on)
        nW += 1
    assert gW == zW, "g and Z differ on W"
    tot, bad = slot_tensor_by_differences(S, gW)
    assert bad == 0, "mixed difference of g is not the graph tensor"
    rec.update({"points_of_W": nW, "g_equals_Z_on_W": True, "index_tuples": tot,
                "mixed_difference_of_g_is_graph_tensor": True,
                "consistent_tuples": len(S.Zset)})
    if formal:
        g = formal_g(S)
        tp = transversal_part(S, g)
        exps = {ex for (_, ex) in tp}
        assert exps == {tuple(degs)}, "unexpected exponent vectors %r" % (exps,)
        assert {idx for (idx, _) in tp} == S.Zset and all(c == 1 for c in tp.values())
        multilinear_part = {k: c for k, c in tp.items() if set(k[1]) == {1}}
        if max(degs) >= 2:
            assert not multilinear_part
        red = reduce_idempotent(g)
        zred = {frozenset(m): 1 for m in S.Zmons}
        diff = padd({tuple(sorted(s)): c for s, c in red.items()},
                    {tuple(sorted(s)): -c for s, c in zred.items()})
        in_J = 0
        for s in diff:
            cnt = defaultdict(int)
            for x in s:
                cnt[S.slot_of[x]] += 1
            assert max(cnt.values()) >= 2, "g - Z has a monomial outside the ideal J"
            in_J += 1
        rec.update({"formal_monomials_of_g": len(g), "formal_degree_of_g": 2 * e,
                    "set_multilinear_part_of_g_is_zero": max(degs) >= 2,
                    "transversal_monomials_have_exponents_deg": True,
                    "monomials_of_g_minus_Z_after_reduction": in_J,
                    "all_of_them_in_J": True})
        if cube and S.n <= 16:
            gv = cube_values(red, S.n)
            zv = cube_values(zred, S.n)
            rec.update({"cube_inputs": int(gv.size),
                        "cube_inputs_where_g_differs_from_Z": int((gv != zv).sum()),
                        "cube_inputs_where_parities_differ": int(((gv - zv) % 2 != 0).sum()),
                        "g_at_least_Z_everywhere": bool((gv >= zv).all())})
            assert rec["cube_inputs_where_g_differs_from_Z"] > 0 or max(degs) < 2
    if bits:
        assert q == 1 << S.w
        g2W = {}
        for pt in S.W_points():
            on = frozenset(x for x in pt if x is not None)
            g2W[pt] = S.eval_g2(on)
        assert g2W == zW, "g2 and Z differ on W"
        tot2, bad2 = slot_tensor_by_differences(S, g2W)
        assert bad2 == 0
        rec.update({"g2_equals_Z_on_W": True, "additions_in_g2": e * S.w,
                    "multiplications_in_g2": 3 * e * S.w - 1})
    # sizes of the formula g
    rec.update({"g_additions": e * (q - 1), "g_multiplications": e * q + e - 1,
                "g_marginal_leaves": 2 * e * q,
                "marginals_per_slot_vs_table_entries": [[degs[v] * q, q ** degs[v]] for v in range(d)]})
    RESULTS["cases"].append(rec)
    say("%-12s q=%d  n=%-3d |W|=%-6d  g=Z on W: yes   slot tensor of g = graph tensor: yes   %s%s%s" % (
        name, q, S.n, nW,
        ("set-multilinear part of g zero: %s   " % ("yes" if rec.get("set_multilinear_part_of_g_is_zero") else "no (single edge)")) if formal else "",
        ("cube: g!=Z on %d of %d inputs (parity differs on %d)   " % (
            rec["cube_inputs_where_g_differs_from_Z"], rec["cube_inputs"],
            rec["cube_inputs_where_parities_differ"])) if "cube_inputs" in rec else "",
        ("g2=Z on W: yes, %d additions" % rec["additions_in_g2"]) if bits else ""))
    return rec


say("== A to D: the product of edge checks g against the state sum Z")
run_case("path(2)", path(2), 3, bits=False)
run_case("path(3)", path(3), 2, bits=True)
run_case("path(3)", path(3), 4, bits=True)
run_case("path(4)", path(4), 2, bits=True)
run_case("path(4)", path(4), 3)
run_case("path(4)", path(4), 4, formal=False, bits=True)
run_case("path(5)", path(5), 2, bits=True)
run_case("cycle(3)", cycle(3), 2, bits=True)
run_case("cycle(4)", cycle(4), 2, bits=True)
run_case("star(3)", star(3), 2, bits=True)
run_case("grid(2,3)", grid(2, 3), 2, formal=False, bits=True)

# ------------------------------------------------------------- E: one re-read on a path
say("== E: a path of 5 vertices, q=2, glued at the middle slot (one slot read twice)")
S = Sys(path(5), 2)
q = 2
C2 = {c: [x for x in S.slots[2] if S.entry_of[x][0] == c] for c in range(q)}   # left label of slot 2
R2 = {c: [x for x in S.slots[2] if S.entry_of[x][1] == c] for c in range(q)}   # right label of slot 2
left, right = {}, {}
for c0 in range(q):
    for c1 in range(q):
        t = pmul(pmul(lin([S.var[(0, (c0,))]]), lin([S.var[(1, (c0, c1))]])), lin(C2[c1]))
        left = padd(left, t)
for c2 in range(q):
    for c3 in range(q):
        t = pmul(pmul(lin(R2[c2]), lin([S.var[(3, (c2, c3))]])), lin([S.var[(4, (c3,))]]))
        right = padd(right, t)
h = pmul(left, right)
tp = transversal_part(S, h)
assert {ex for (_, ex) in tp} == {(1, 1, 2, 1, 1)}
assert {idx for (idx, _) in tp} == S.Zset and all(c == 1 for c in tp.values())
redh = reduce_idempotent(h)
zred = {frozenset(m): 1 for m in S.Zmons}
hv, zv = cube_values(redh, S.n), cube_values(zred, S.n)
Wmasks = []
for pt in S.W_points():
    m = 0
    for x in pt:
        if x is not None:
            m |= 1 << x
    Wmasks.append(m)
Wmasks = np.array(Wmasks)
assert (hv[Wmasks] == zv[Wmasks]).all()
RESULTS["one_reread"] = {"graph": "path(5)", "q": 2, "junction_slot": 2,
                         "exponents_of_transversal_monomials": [1, 1, 2, 1, 1],
                         "set_multilinear_part_zero": True, "h_equals_Z_on_W": True,
                         "cube_inputs_where_h_differs_from_Z": int((hv != zv).sum()),
                         "formal_monomials": len(h)}
say("   set-multilinear part of the glued product: zero; exponent 2 at the junction only;",
    "agrees with Z on W; differs from Z on %d of %d cube inputs" % (int((hv != zv).sum()), hv.size))

# ---------------------------------------------- F: product rule on W (union product)
say("== F: the product rule of the Boolean ring on W, random integer functions")
rng = random.Random(20261213)
sizes = (2, 3, 2)
d = len(sizes)
slots = [list(range(n)) for n in sizes]
pts = list(itertools.product(*[[None] + s for s in slots]))


def moebius(f):
    comp = {}
    for pt in pts:
        on = [v for v in range(d) if pt[v] is not None]
        val = 0
        for keep in itertools.product((0, 1), repeat=len(on)):
            sub = list(pt)
            for k, v in zip(keep, on):
                if not k:
                    sub[v] = None
            val += (-1) ** (len(on) - sum(keep)) * f[tuple(sub)]
        comp[pt] = val          # component with support = on, at the indices of pt
    return comp


trials = 0
for _ in range(20):
    P = {pt: rng.randint(-5, 5) for pt in pts}
    Q = {pt: rng.randint(-5, 5) for pt in pts}
    PQ = {pt: P[pt] * Q[pt] for pt in pts}
    cP, cQ, cPQ = moebius(P), moebius(Q), moebius(PQ)
    for pt in pts:
        on = [v for v in range(d) if pt[v] is not None]
        val = 0
        for assign in itertools.product((0, 1, 2), repeat=len(on)):   # 0: P only, 1: Q only, 2: both
            pb = [None] * d
            pg = [None] * d
            for a, v in zip(assign, on):
                if a in (0, 2):
                    pb[v] = pt[v]
                if a in (1, 2):
                    pg[v] = pt[v]
            val += cP[tuple(pb)] * cQ[tuple(pg)]
        assert val == cPQ[pt]
        trials += 1
RESULTS["union_product_rule"] = {"slot_sizes": list(sizes), "identities_checked": trials}
say("   (PQ)_alpha = sum over covers of alpha: %d identities checked, all hold" % trials)

# ------------------------------------------------------- G: rank of an overlap term
say("== G: rank of a term with overlap, across the cut")
npr = np.random.default_rng(20261213)
rows = []
for (N1, N2, N3) in [(6, 2, 6), (6, 3, 6), (8, 4, 8), (9, 5, 9)]:
    Pm = npr.standard_normal((N1, N2))
    Qm = npr.standard_normal((N2, N3))
    Tn = np.einsum("ij,jk->ijk", Pm, Qm)              # slot 2 read by both factors
    r_a = int(np.linalg.matrix_rank(Tn.reshape(N1 * N2, N3)))
    r_b = int(np.linalg.matrix_rank(Tn.reshape(N1, N2 * N3)))
    gen = npr.standard_normal((N1, N2, N3))
    r_gen = int(np.linalg.matrix_rank(gen.reshape(N1 * N2, N3)))
    assert r_a == N2 and r_b == N2
    rows.append({"slot_sizes": [N1, N2, N3], "rank_across_12_3": r_a, "rank_across_1_23": r_b,
                 "rank_of_a_generic_tensor_across_12_3": r_gen})
    say("   sizes %s: rank %d across (1,2 | 3), %d across (1 | 2,3); overlap slot has %d entries; generic %d"
        % ((N1, N2, N3), r_a, r_b, N2, r_gen))
RESULTS["overlap_rank"] = rows

# ------------------------------------------------- H: flattening rank, odd/even cut
say("== H: flattening rank of the graph tensor of a path across the odd/even cut")
rows = []
for (dd, qq) in [(3, 2), (4, 2), (5, 2), (4, 3), (3, 4)]:
    S = Sys(path(dd), qq)
    shape = [len(s) for s in S.slots]
    Tn = np.zeros(shape)
    for mon in S.Zmons:
        Tn[tuple(S.slots[v].index(mon[v]) for v in range(dd))] = 1
    even = [v for v in range(dd) if v % 2 == 0]
    odd = [v for v in range(dd) if v % 2 == 1]
    M = np.transpose(Tn, even + odd).reshape(int(np.prod([shape[v] for v in even])), -1)
    r = int(np.linalg.matrix_rank(M))
    assert r == qq ** (dd - 1)
    rows.append({"d": dd, "q": qq, "rank": r, "q_to_the_edges": qq ** (dd - 1)})
    say("   path(%d), q=%d: rank %d = q^e" % (dd, qq, r))
RESULTS["odd_even_rank"] = rows

RESULTS["seconds"] = round(time.time() - T0, 2)
say("all assertions passed in %.1f s" % (time.time() - T0))
OUT = os.path.splitext(os.path.abspath(__file__))[0]      # checks/K-25_idempotence_check
with open(OUT + ".json", "w") as fh:
    json.dump(RESULTS, fh, indent=1)
with open(OUT + ".log", "w") as fh:
    fh.write("\n".join(LOG) + "\n")
