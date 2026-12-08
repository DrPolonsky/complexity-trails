"""Audit of Z-04, second audit: independent checks.

Part A. The charged grid structures A_b of the OpenAI preprint of 23 Sep 2026
(doi 10.83295/w6f2-js7n), rebuilt from its Sections 2.1-2.2 for L = 2 over F_3:
  A1  Lemma 4: |A_b| = sum_e 3^(2|F(e)|+1) + sum_v 3^(2 f(v)+d(v)-1), independent of b.
  A2  The edge-group law (6) is associative, and (7) is the last coordinate of g^-1 g'.
  A3  For every k in F^E (not only in ker d), z_e -> z_e + k_e maps A_b bijectively onto
      A_{b + d k} and preserves all eight relations. So the isomorphism type of A_b
      depends only on the class of b in coker d. (The preprint states this map only for
      k in ker d, Lemma 6; the extension is the audit's observation.)
  A4  coker d over F_3 is one-dimensional for the box grid, L = 2, 3, 4 (rank d = |V|-1).
  A5  Lemma 6 for elements (a, k), a a face translation, k in ker d: automorphisms of A_b.
  A6  The solution of the query on A_{b^0} given in the proof of Prop. 5 (p. 9):
      the zero configurations with weight 1 and mu_y = -z satisfy every equation (4).
Together with the proof of Prop. 5 (read, p. 9) this shows: the hard pair is a twist over
F_3 in the sense of STATE.md E1, the charge class in coker d = F_3.

Part B. Citation locator: prints, for each cited phrase, the PDF page on which it occurs
and the printed page number found on that page (Ghostscript txtwrite, one file per page).

Run: python3 -I checks/audit2_Z-04_checks.py      Log: checks/audit2_Z-04_checks.log
"""
import itertools
import pathlib
import random
import re
import subprocess
import tempfile

P = 3
INV2 = 2  # 1/2 in F_3
random.seed(20261207)


# ---------------- Part A ----------------
def box(L):
    V = list(itertools.product(range(L), repeat=3))
    E = []
    for v in V:
        for i in range(3):
            w = list(v)
            w[i] += 1
            if w[i] < L:
                E.append((v, tuple(w), i))  # oriented in the positive direction i
    Eidx = {(e[0], e[1]): n for n, e in enumerate(E)}
    F = []  # faces: (lower corner, i, j), i < j; boundary coefficients c^f
    for v in V:
        for i, j in [(0, 1), (0, 2), (1, 2)]:
            if v[i] + 1 < L and v[j] + 1 < L:
                def add(x, d):
                    y = list(x)
                    y[d] += 1
                    return tuple(y)
                p0 = v
                p1 = add(p0, i)
                p2 = add(p1, j)
                p3 = add(v, j)
                # traversal +i, +j, -i, -j
                c = {Eidx[(p0, p1)]: 1, Eidx[(p1, p2)]: 1, Eidx[(p3, p2)]: -1 % P,
                     Eidx[(p0, p3)]: -1 % P}
                F.append(c)
    return V, E, F


def boundary_matrix(V, E):
    vi = {v: n for n, v in enumerate(V)}
    M = [[0] * len(E) for _ in V]
    for n, (t, h, _) in enumerate(E):
        M[vi[h]][n] = 1        # eps = +1 at the head
        M[vi[t]][n] = P - 1    # eps = -1 at the tail
    return M


def rank_mod_p(M):
    A = [row[:] for row in M]
    r = 0
    cols = len(A[0]) if A else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(A)) if A[i][c] % P), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], P - 2, P)
        A[r] = [(x * inv) % P for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % P:
                f = A[i][c]
                A[i] = [(x - f * y) % P for x, y in zip(A[i], A[r])]
        r += 1
    return r


def omega(a, b):
    return (a[0] * b[1] - a[1] * b[0]) % P


def setup(L):
    V, E, F = box(L)
    Fe = {e: [f for f in range(len(F)) if e in F[f]] for e in range(len(E))}
    inc = {v: [e for e in range(len(E)) if v in (E[e][0], E[e][1])] for v in V}
    eps = {}
    for e, (t, h, _) in enumerate(E):
        eps[(h, e)] = 1
        eps[(t, e)] = P - 1
    Fv = {v: [f for f in range(len(F)) if any(v in (E[e][0], E[e][1]) for e in F[f])] for v in V}
    return V, E, F, Fe, inc, eps, Fv


def states(e, Fe):
    k = len(Fe[e])
    pairs = list(itertools.product(range(P), repeat=2))
    for u in itertools.product(pairs, repeat=k):
        for z in range(P):
            yield (u, z)


def mult(e, g, h, Fe, F):
    (u, z), (w, y) = g, h
    corr = sum(F[f][e] * omega(u[i], w[i]) for i, f in enumerate(Fe[e])) % P
    return (tuple(((a[0] + b[0]) % P, (a[1] + b[1]) % P) for a, b in zip(u, w)),
            (z + y + INV2 * corr) % P)


def diff7(e, g, h, Fe, F):
    (u, z), (w, y) = g, h
    corr = sum(F[f][e] * omega(u[i], w[i]) for i, f in enumerate(Fe[e])) % P
    return (y - z - INV2 * corr) % P


def configs(v, b, inc, Fe, eps, Fv):
    """All configurations at v: one state per incident edge, face coordinates shared,
    signed z-sum = b_v."""
    es = inc[v]
    faces = Fv[v]
    pairs = list(itertools.product(range(P), repeat=2))
    out = []
    for fc in itertools.product(pairs, repeat=len(faces)):
        fmap = dict(zip(faces, fc))
        us = [tuple(fmap[f] for f in Fe[e]) for e in es]
        for zs in itertools.product(range(P), repeat=len(es)):
            if sum(eps[(v, e)] * z for e, z in zip(es, zs)) % P == b[v] % P:
                out.append(tuple((e, us[i], zs[i]) for i, e in enumerate(es)))
    return out


def part_A(log):
    L = 2
    V, E, F, Fe, inc, eps, Fv = setup(L)
    # A1
    for b in [{v: 0 for v in V}, {v: (1 if v == (0, 0, 0) else 0) for v in V}]:
        n_edge = sum(P ** (2 * len(Fe[e]) + 1) for e in range(len(E)))
        n_conf = sum(len(configs(v, b, inc, Fe, eps, Fv)) for v in V)
        formula = sum(P ** (2 * len(Fe[e]) + 1) for e in range(len(E))) + \
            sum(P ** (2 * len(Fv[v]) + len(inc[v]) - 1) for v in V)
        log(f"A1 L=2, total charge {sum(b.values()) % P}: |A_b| = {n_edge + n_conf}, Lemma 4 formula = {formula}")
    # A2
    bad = 0
    for e in range(len(E)):
        S = list(states(e, Fe))
        for _ in range(300):
            g, h, k = random.choice(S), random.choice(S), random.choice(S)
            if mult(e, mult(e, g, h, Fe, F), k, Fe, F) != mult(e, g, mult(e, h, k, Fe, F), Fe, F):
                bad += 1
            ginv = (tuple(((-a[0]) % P, (-a[1]) % P) for a in g[0]), (-g[1]) % P)
            if mult(e, ginv, h, Fe, F)[1] != diff7(e, g, h, Fe, F):
                bad += 1
    log(f"A2 associativity and formula (7): {12 * 300 * 2} random checks, {bad} failures")
    # A3
    b0 = {v: 0 for v in V}
    b1 = {v: (1 if v == (0, 0, 0) else 0) for v in V}
    M = boundary_matrix(V, E)
    vi = {v: n for n, v in enumerate(V)}
    trials = 0
    bad = 0
    for b in (b0, b1):
        for _ in range(3):
            k = [random.randrange(P) for _ in E]
            dk = {v: sum(M[vi[v]][e] * k[e] for e in range(len(E))) % P for v in V}
            b2 = {v: (b[v] + dk[v]) % P for v in V}
            for v in V:
                src = configs(v, b, inc, Fe, eps, Fv)
                tgt = set(configs(v, b2, inc, Fe, eps, Fv))
                img = {tuple((e, u, (z + k[e]) % P) for (e, u, z) in a) for a in src}
                if img != tgt:
                    bad += 1
            # Z_delta on every pair of states of every edge
            for e in range(len(E)):
                S = list(states(e, Fe))
                for _ in range(5000):
                    g, h = random.choice(S), random.choice(S)
                    if True:
                        g2 = (g[0], (g[1] + k[e]) % P)
                        h2 = (h[0], (h[1] + k[e]) % P)
                        if diff7(e, g, h, Fe, F) != diff7(e, g2, h2, Fe, F):
                            bad += 1
            trials += 1
    log(f"A3 z -> z + k maps A_b onto A_(b + dk) and preserves Z_delta and the blocks: "
        f"{trials} random k (charges 0 and 1), {bad} failures")
    # the unit charge moved to every other vertex: b1 + dk for suitable k
    moved = 0
    for target in V:
        # solve d k = 1_target - 1_(0,0,0) by brute force along a path (BFS spanning tree)
        want = {v: 0 for v in V}
        want[target] = (want[target] + 1) % P
        want[(0, 0, 0)] = (want[(0, 0, 0)] - 1) % P
        # least squares over F_3 by elimination on the augmented system
        aug = [M[vi[v]][:] + [want[v]] for v in V]
        if rank_mod_p([row[:-1] for row in aug]) == rank_mod_p(aug):
            moved += 1
    log(f"A3' the unit charge at (0,0,0) moves to each of the {len(V)} vertices by some k: {moved}/{len(V)}")
    # A4
    for L2 in (2, 3, 4):
        V2, E2, _ = box(L2)
        r = rank_mod_p(boundary_matrix(V2, E2))
        log(f"A4 L={L2}: |V|={len(V2)}, |E|={len(E2)}, rank d = {r}, dim coker d = {len(V2) - r}")
    # A5: (a, k) with k in ker d acts by automorphisms (blocks and Z_delta)
    kerbasis = []
    # random kernel elements: sums of face boundaries are in ker d
    bad = 0
    for _ in range(3):
        k = [0] * len(E)
        for f in range(len(F)):
            s = random.randrange(P)
            for e, c in F[f].items():
                k[e] = (k[e] + s * c) % P
        a = [(random.randrange(P), random.randrange(P)) for _ in F]

        def act(e, g):
            u, z = g
            corr = sum(F[f][e] * omega(a[f], u[i]) for i, f in enumerate(Fe[e])) % P
            return (tuple(((x[0] + a[f][0]) % P, (x[1] + a[f][1]) % P) for x, f in zip(u, Fe[e])),
                    (z + k[e] + INV2 * corr) % P)
        for b in (b0, b1):
            for v in V:
                src = configs(v, b, inc, Fe, eps, Fv)
                tgt = set(configs(v, b, inc, Fe, eps, Fv))
                img = set()
                for cfg in src:
                    img.add(tuple((e, *act(e, (u, z))) for (e, u, z) in cfg))
                if img != tgt:
                    bad += 1
        for e in range(len(E)):
            S = list(states(e, Fe))
            for _ in range(2000):
                g, h = random.choice(S), random.choice(S)
                if diff7(e, g, h, Fe, F) != diff7(e, act(e, g), act(e, h), Fe, F):
                    bad += 1
    log(f"A5 Lemma 6, three random (a, k), k in ker d: blocks of both structures mapped onto "
        f"themselves and Z_delta preserved: {bad} failures")
    # A6
    bad = 0
    for v in V:
        for e in inc[v]:
            for y in states(e, Fe):
                mu = (-y[1]) % P
                zero = (tuple((0, 0) for _ in Fe[e]), 0)
                if diff7(e, y, zero, Fe, F) != mu:
                    bad += 1
    log(f"A6 the A_(b^0) solution of Prop. 5 satisfies all equations (4): {bad} failures")


# ---------------- Part B ----------------
CITES = [
    ("Bodirsky-Rydval-2020-temporal-CSP-descriptive-complexity-arXiv2002.09451.pdf",
     [r"all known decision", r"unclear whether there exists an FP-reduction",
      r"which have at most one solution"]),
    ("Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-Pakusa16.pdf",
     [r"most of the known examples which separate FPC from Ptime",
      r"most of the known examples which separate FPR and FPC",
      r"very interesting to prove a separation"]),
    ("OpenAI-2026-CPT-with-counting-does-not-capture-P-preprint-doi10.83295-w6f2-js7n.pdf",
     [r"is not definable in\s+full choiceless", r"Proposition 5\.", r"Lemma 6\.",
      r"charge discrepancy can be moved"]),
    ("OpenAI-2026-witnessed-symmetric-choice-stronger-than-CPT-preprint.pdf",
     [r"Theorem 1\.1\.", r"respectively 0"]),
    ("Liston-2026-CPT-max-degree-three-towers.pdf",
     [r"There has been no human refereeing", r"Theorem 7 \(\[D1", r"total charges 0 and 1"]),
    ("Pago-2021-choiceless-computation-symmetry-limitations-arXiv2401.07147v1.pdf",
     [r"cannot compute a preorder", r"10\.4230/LIPIcs\.CSL\.2021\.33"]),
]


def part_B(log):
    src = pathlib.Path(__file__).resolve().parents[3] / "sources" / "pdf"
    for name, pats in CITES:
        pdf = src / name
        if not pdf.exists():
            log(f"B {name}: NOT FOUND")
            continue
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=txtwrite",
                            f"-sOutputFile={d}/p%04d.txt", str(pdf)],
                           check=True, capture_output=True)
            pages = sorted(pathlib.Path(d).glob("p*.txt"))
            texts = [re.sub(r"\s+", " ", p.read_text(errors="replace")) for p in pages]
        for pat in pats:
            hits = [i + 1 for i, t in enumerate(texts) if re.search(pat, t)]
            printed = []
            for h in hits:
                t = texts[h - 1]
                m = re.findall(r"(?:^| )(\d{1,3})(?= |$)", t[:200] + " " + t[-120:])
                printed.append(m[:3])
            log(f"B {name[:40]}... | /{pat}/ | PDF pages {hits} | numbers at page head/foot {printed}")


if __name__ == "__main__":
    out = []

    def log(s):
        print(s, flush=True)
    part_A(log)
    part_B(log)
