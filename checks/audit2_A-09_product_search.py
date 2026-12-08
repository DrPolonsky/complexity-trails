# Second audit of A-09: try to break the restated product lemma (note §2.1) and stress the
# abstract scheme (Theorem A-09, objects and Lemmas A, B) on random split systems.
#
# Engine: checks/audit_A-09_independent.py (the first audit's own engine, written from the
# note's §2; loaded by file path). New here: condition (R), random split systems with
# random proper edge labellings (so that blocks have several edges and the factor's own
# (A4) is not vacuous), and products of two or three such factors.
#
# Part P (product lemma). Draw random factor systems on small connected graphs. Keep those
#   with (A0), (A1), (A2), (A4) and (R). Form products of 2 or 3 kept factors. The lemma
#   predicts (A0)-(A4) and (R) for the product; every violation is printed. As a control,
#   also form products in which one factor has (A4) but fails (R).
# Part S (scheme). On every product that satisfies (A0)-(A4), and on random single systems
#   with (A0)-(A4), run the scheme on random charges of both parities and compare the
#   read-out with the parity; check two point classes per block and Lemma B.
# Part C (open question of note §6.6). Random connected graphs on 6 and 7 vertices with all
#   connected sets as regions and 2-partitions into connected parts as splits: does (R) hold?
#
# Run: python3 -I -u checks/audit2_A-09_product_search.py > checks/audit2_A-09_product_search.log
import importlib.util, itertools, os, random, sys, time
from collections import defaultdict

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("eng", os.path.join(here, "audit_A-09_independent.py"))
eng = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(eng)
fs = frozenset
rng = random.Random(20261207)


def region_commute(Sig, s, r):
    for (a, b) in ((s, r), (r, s)):
        for h in a:
            if any(h <= x for x in b):
                continue
            parts = fs(h & x for x in b)
            if not all(parts) or parts not in Sig.get(h, ()):
                return False
    return True


def condition_R(F, Sig):
    for A in F:
        sps = list(Sig.get(A, ()))
        if len(sps) < 2:
            continue
        adj = defaultdict(set)
        for s, r in itertools.combinations(sps, 2):
            if region_commute(Sig, s, r):
                adj[s].add(r); adj[r].add(s)
        seen = {sps[0]}; st = [sps[0]]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y); st.append(y)
        if len(seen) != len(sps):
            return False
    return True


SMALL = {
    'K2': [(0, 1)], 'P3': [(0, 1), (1, 2)], 'K3': [(0, 1), (1, 2), (0, 2)],
    'P4': [(0, 1), (1, 2), (2, 3)], 'C4': [(0, 1), (1, 2), (2, 3), (0, 3)],
    'K13': [(0, 1), (0, 2), (0, 3)], 'paw': [(0, 1), (1, 2), (0, 2), (2, 3)],
    'diamond': [(0, 1), (1, 2), (0, 2), (1, 3), (2, 3)], 'K4': list(itertools.combinations(range(4), 2)),
    'C5': [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], 'P5': [(0, 1), (1, 2), (2, 3), (3, 4)],
    'house': [(0, 1), (1, 2), (2, 3), (0, 3), (2, 4), (3, 4)], 'K23': [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)],
}


def random_labels(H):
    maxdeg = max(H.deg(v) for v in H.V)
    for _ in range(50):
        L = rng.randint(maxdeg, len(H.E))
        lab = {}
        ok = True
        for e in rng.sample(H.E, len(H.E)):
            u, v = tuple(e)
            used = {lab[f] for f in H.inc[u] + H.inc[v] if f in lab}
            free = [x for x in range(L) if x not in used]
            if not free:
                ok = False; break
            lab[e] = rng.choice(free)
        if ok:
            return lab
    return {e: i for i, e in enumerate(H.E)}


def random_system(name, max_splits=3):
    H = eng.Graph(range(1 + max(max(e) for e in SMALL[name])), SMALL[name])
    lab = random_labels(H)
    Sig = {}
    ok = [True]

    def gen(C):
        if C in Sig:
            return
        Sig[C] = set()
        if len(C) == 1:
            return
        dl = {lab[e] for e in H.delta(C)}
        L = sorted(C); first = L[0]
        cands = []
        for r in range(1, len(L)):
            for X in itertools.combinations(L, r):
                if first not in X:
                    continue
                X = fs(X); Y = C - X
                cut = H.cut(X, Y)
                if cut and not ({lab[e] for e in cut} & dl):
                    cands.append(fs([X, Y]))
        if not cands:
            ok[0] = False
            return
        k = rng.randint(1, min(max_splits, len(cands)))
        for sp in rng.sample(cands, k):
            Sig[C].add(sp)
            for h in sp:
                gen(h)
    gen(H.Vset)
    if not ok[0]:
        return None
    F = list(Sig)
    for v in H.V:
        if fs([v]) not in Sig:
            return None
    return (H, lab, F, Sig)


def factor_status(fac):
    S = eng.System(*fac)
    ax = eng.check_axioms(S)
    base = ax['A0'] and ax['A1'] and ax['A2']
    nontriv = any(len(b) >= 2 for b in S.blocks)
    return base, ax['A4'], condition_R(fac[2], fac[3]), nontriv


def run_scheme_checks(S, ncharges=2):
    pts, pb, sd, st = eng.build_points(S)
    if not (st['gluing_two_classes'] and st['one_per_split']):
        return 'gluing failed', st
    V = S.G.V
    for i in range(ncharges):
        t = {v: rng.randint(0, 1) for v in V}
        if sum(t.values()) % 2 != i % 2:
            t[V[0]] ^= 1
        acc, nu, sst = eng.run_scheme(S, pts, pb, t, check_lemmaB=True)
        even = sum(t.values()) % 2 == 0
        if acc != even or not sst['TheUnique_ok'] or not sst['lemmaB_ok']:
            return 'WRONG', (t, acc, sst)
    return 'ok', None


def partP_S(time_budget=420.0):
    t0 = time.time()
    print("== Part P: random factor systems and their products")
    names2 = ['K2', 'P3', 'K3', 'P4', 'C4', 'K13', 'paw', 'diamond', 'K4', 'C5', 'P5', 'house', 'K23']
    names3 = ['K2', 'P3', 'K3']
    good, bad_R = [], []
    stats = defaultdict(int)
    for it in range(6000):
        nm = rng.choice(names2)
        fac = random_system(nm)
        if fac is None:
            stats['factor: no legal split somewhere'] += 1
            continue
        base, a4, R, nontriv = factor_status(fac)
        if not base:
            stats['factor: (A0)-(A2) fail'] += 1
            continue
        stats['factor: (A0)-(A2) hold'] += 1
        if a4 and R:
            good.append((nm, fac, nontriv)); stats['factor: + (A4) and (R)'] += 1
            stats['factor: + (A4), (R), a block with >=2 edges'] += nontriv
        elif a4 and not R:
            bad_R.append((nm, fac)); stats['factor: (A4) but not (R)'] += 1
        else:
            stats['factor: (A4) fails'] += 1
    for k, v in sorted(stats.items()):
        print(f"   {k}: {v}")
    viol = 0; tested = 0; ran = 0; wrong = 0; glue_fail = 0
    tested3 = 0; c3_total = 0; ran_nontriv = 0
    small3 = [g for g in good if g[0] in names3]
    while time.time() - t0 < time_budget * 0.6:
        if rng.random() < 0.75 or len(small3) < 3:
            pair = rng.sample(good, 2)
        else:
            pair = rng.sample(small3, 3); tested3 += 1
        facs = [p[1] for p in pair]
        S = eng.product(facs)
        ax = eng.check_axioms(S)
        Rp = condition_R(S.F, S.Sig)
        tested += 1
        if not all(ax[k] for k in ('A0', 'A1', 'A2', 'A2 consequences', 'A3', 'halves are blocks', 'A4')) or not Rp:
            viol += 1
            print(f"   VIOLATION: factors {[p[0] for p in pair]} axioms {ax} (R)={Rp}")
            for p in pair:
                print(f"      factor {p[0]}: labels {sorted((tuple(sorted(e)), l) for e, l in p[1][1].items())}")
                print(f"      splits: {[(sorted(C), [sorted(map(sorted, sp)) for sp in s]) for C, s in p[1][3].items() if s]}")
            continue
        degmax = max(S.G.deg(v) for v in S.G.V)
        maxPi = max(len(S.Pi(C)) for C in S.F)
        if degmax <= 9 and maxPi <= 12 and len(S.G.V) <= 27:
            res, info = run_scheme_checks(S)
            ran += 1
            ran_nontriv += any(p[2] for p in pair)
            for b, sps in S.SigB.items():
                for x, y in itertools.combinations(list(sps), 2):
                    if eng.commute(S, x, y) and len({h & r for h in x for r in y if h & r}) == 3:
                        c3_total += 1
            if res == 'WRONG':
                wrong += 1; print(f"   WRONG ANSWER on product {[p[0] for p in pair]}: {info}")
            elif res != 'ok':
                glue_fail += 1; print(f"   GLUING FAILED on product {[p[0] for p in pair]}: {info}")
    print(f"   products tested (factors with (A0),(A1),(A2),(A4),(R)): {tested}, of which 3-factor: {tested3}")
    print(f"   products violating (A0)-(A4) or (R): {viol}")
    print(f"   scheme run on {ran} of them (2 charges each, both parities): wrong answers {wrong}, gluing failures {glue_fail}")
    print(f"   of these, with a factor that has a block of >=2 edges: {ran_nontriv}; commuting block-split pairs "
          f"with a 3-piece refinement, summed over these products: {c3_total}")
    # control: one factor with (A4) but not (R)
    ctrl = 0; ctrl_fail = 0
    for _ in range(min(300, len(bad_R) * 3)):
        b = rng.choice(bad_R); g = rng.choice(good)
        S = eng.product([b[1], g[1]])
        ax = eng.check_axioms(S)
        ctrl += 1
        ctrl_fail += (not ax['A4'])
    print(f"   control: products with one factor failing (R): {ctrl}, of which (A4) fails: {ctrl_fail}")
    # Part S: random single systems with (A0)-(A4), nontrivial blocks
    print("== Part S: the scheme on random single split systems with (A0)-(A4)")
    singles = 0; s_wrong = 0; s_glue = 0; s_nontriv = 0; s_3piece = 0
    for nm, fac, nontriv in good + [(n, f, None) for n, f in bad_R]:
        if time.time() - t0 > time_budget:
            break
        S = eng.System(*fac)
        ax = eng.check_axioms(S)
        if not ax['A4']:
            continue
        singles += 1
        s_nontriv += any(len(b) >= 2 for b in S.blocks)
        # count commuting pairs whose common refinement has 3 pieces
        for b, sps in S.SigB.items():
            for x, y in itertools.combinations(list(sps), 2):
                if eng.commute(S, x, y) and len({h & r for h in x for r in y if h & r}) == 3:
                    s_3piece += 1
        res, info = run_scheme_checks(S, ncharges=4)
        if res == 'WRONG':
            s_wrong += 1; print(f"   WRONG ANSWER on {nm}: {info}")
        elif res != 'ok':
            s_glue += 1; print(f"   GLUING FAILED on {nm}: {info}")
    print(f"   single systems run: {singles} (with a block of >=2 edges: {s_nontriv}; commuting block-split pairs with a "
          f"3-piece refinement, summed: {s_3piece}); wrong answers {s_wrong}; gluing failures {s_glue}")
    print(f"   [{time.time() - t0:.0f}s]")


def partC(per_n=150, time_budget=240.0):
    print("== Part C: all connected sets as regions, labels the edges: does (R) hold? (random connected graphs)")
    t0 = time.time()
    for n in (6, 7):
        tried = 0; fails = 0
        pairs = list(itertools.combinations(range(n), 2))
        while tried < per_n and time.time() - t0 < time_budget:
            p = rng.uniform(0.3, 0.7)
            E = [e for e in pairs if rng.random() < p]
            H = eng.Graph(range(n), E)
            if len(H.adj) < n:
                continue
            G, lab, F, Sig = eng.connected_sets_factor(H)
            if fs(range(n)) not in set(F):
                continue
            tried += 1
            if not condition_R(F, Sig):
                fails += 1
                if fails <= 3:
                    print(f"   n={n}: (R) FAILS for edges {E}")
        print(f"   n={n}: graphs tried {tried}, (R) fails on {fails}")
    print(f"   [{time.time() - t0:.0f}s]")


if __name__ == '__main__':
    partP_S()
    partC()
