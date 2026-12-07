"""Audit H-01: independent checks of two remarks in notes/h/H-01-statement-sheet.md.

Check A (Section 10, point 9). Pago 2023, arXiv 2302.05426v1, Def 17: if every
component of mu is CFI-symmetric (in particular has flip orbit 2) and condition 1
holds (rho_F fixes mu iff an even number of components of mu is flipped), then the
flip orbit of mu has size at most 2. We test this exhaustively on all mu that are
sets of at most 3 sets of atoms over E = {a, b, c}, and also test the sharper claim
that the orbit is exactly 2 when mu is nonempty. Only condition 1 and the orbit-2
part of condition 2 at x = mu are used, so this tests a weaker hypothesis than full
CFI-symmetry; the implication for full CFI-symmetry follows.

Check B. Example 16 of the paper (mu_{e,f,g}): its flip orbit.

Check C (Section 10, point 2). The inequality |Orb_G(mu)| <= |Orb_{Aut(G^S)}(mu)|
used in the proof of Thm 21, item 2. A small instance: G the path a-b-c with edges
e = ab, f = bc, S = {a}, mu = {e_0, f_1}.

Usage: python3 -I audit_H-01_cfi_symmetry.py
"""
from itertools import combinations, chain

E = ["a", "b", "c"]
ATOMS = [(e, i) for e in E for i in (0, 1)]


def flip(x, F):
    if isinstance(x, tuple):
        e, i = x
        return (e, i ^ 1) if e in F else x
    return frozenset(flip(y, F) for y in x)


def all_flips(edges):
    return [frozenset(c) for r in range(len(edges) + 1) for c in combinations(edges, r)]


FLIPS = all_flips(E)


def orbit(x):
    return {flip(x, F) for F in FLIPS}


def tc(x, acc=None):
    if acc is None:
        acc = set()
    acc.add(x)
    if not isinstance(x, tuple):
        for y in x:
            tc(y, acc)
    return acc


def components(x, closure):
    """C(x) = {[z] cap x : z in x}, with [z] the flip class of z inside closure."""
    comps = set()
    for z in x:
        cls = {w for w in orbit(z) if w in closure}
        comps.add(frozenset(cls & set(x)))
    return comps


def check_A():
    sets_of_atoms = [frozenset(c) for r in range(len(ATOMS) + 1)
                     for c in combinations(ATOMS, r)]
    tested = hypo = viol_le2 = viol_eq2 = viol_struct = 0
    for size in (1, 2, 3):
        for mu_t in combinations(sets_of_atoms, size):
            mu = frozenset(mu_t)
            tested += 1
            closure = tc(mu)
            comps = components(mu, closure)
            if any(len(orbit(g)) != 2 for g in comps):
                continue
            ok = True
            for F in FLIPS:
                nflip = sum(1 for g in comps if flip(g, F) != g)
                if (flip(mu, F) == mu) != (nflip % 2 == 0):
                    ok = False
                    break
            if not ok:
                continue
            hypo += 1
            o = len(orbit(mu))
            if o > 2:
                viol_le2 += 1
            if o != 2:
                viol_eq2 += 1
            stabs = {frozenset(F for F in FLIPS if flip(g, F) == g) for g in comps}
            if len(stabs) != 1 or len(comps) % 2 == 0:
                viol_struct += 1
    print(f"A: mu tested {tested}; satisfying cond. 1 and orbit-2 components {hypo}; "
          f"orbit > 2: {viol_le2}; orbit != 2: {viol_eq2}; "
          f"components not (odd in number with one common stabiliser): {viol_struct}")


def check_B():
    E2 = ["e", "f", "g"]
    flips = all_flips(E2)
    a = lambda e, i: (e, i)
    mu_fg = frozenset({frozenset({a("f", 0), a("g", 0)}), frozenset({a("f", 1), a("g", 1)})})
    mut_fg = frozenset({frozenset({a("f", 0), a("g", 1)}), frozenset({a("f", 1), a("g", 0)})})
    mu = frozenset({frozenset({mu_fg, a("e", 0)}), frozenset({mut_fg, a("e", 1)})})
    orb = {flip(mu, F) for F in flips}
    fixers = sorted("".join(sorted(F)) for F in flips if flip(mu, F) == mu)
    print(f"B: Example 16 mu_efg: flip orbit size {len(orb)}; fixed by flips {fixers}")


def check_C():
    # path a-b-c; edges e={a,b}, f={b,c}; Aut(G) = {id, s} with s swapping a and c.
    s_edge = {"e": "f", "f": "e"}
    S = {"a"}
    deg = lambda F, v: sum(1 for ed, ends in (("e", "ab"), ("f", "bc")) if ed in F and v in ends)

    def act(x, F, pi_swap):
        if isinstance(x, tuple):
            ed, i = x
            ed2 = s_edge[ed] if pi_swap else ed
            return (ed2, i ^ (1 if ed in F else 0))
        return frozenset(act(y, F, pi_swap) for y in x)

    def image_of_S(F, pi_swap):
        S1 = {"c" if v == "a" else "a" if v == "c" else v for v in S} if pi_swap else set(S)
        T = {v for v in "abc" if deg(F, v) % 2 == 1}
        return S1 ^ T

    autGS = [(F, p) for F in all_flips(["e", "f"]) for p in (False, True)
             if image_of_S(F, p) == S]
    mu = frozenset({("e", 0), ("f", 1)})
    orb_GS = {act(mu, F, p) for F, p in autGS}
    orb_G = {act(mu, frozenset(), p) for p in (False, True)}
    orb_E = {act(mu, F, False) for F in all_flips(["e", "f"])}
    print(f"C: |Aut(G^S)| = {len(autGS)}; |Orb_Aut(G^S)(mu)| = {len(orb_GS)}; "
          f"|Orb_G(mu)| = {len(orb_G)}; |Orb_E(mu)| = {len(orb_E)}")


def check_D():
    """Proof of Thm 75 (appendix, p. 78): the displayed estimate
    n!/((dn)!((1-c)n)!) ~ (1/d)^{dn} (1/(1-c))^{(1-c)n} / sqrt(2 pi d(1-c) n).
    Compare both sides in log2 for c = 0.1, d = 0.9."""
    from math import lgamma, log, pi, sqrt
    l2 = lambda x: x / log(2)
    c, d = 0.1, 0.9
    for n in (100, 1000):
        lhs = l2(lgamma(n + 1) - lgamma(d * n + 1) - lgamma((1 - c) * n + 1))
        rhs = (d * n) * l2(log(1 / d)) + ((1 - c) * n) * l2(log(1 / (1 - c))) \
            - l2(log(sqrt(2 * pi * d * (1 - c) * n)))
        print(f"D: n={n}: log2 of n!/((dn)!((1-c)n)!) = {lhs:.1f}; "
              f"log2 of the displayed approximation = {rhs:.1f}")


if __name__ == "__main__":
    check_A()
    check_B()
    check_C()
    check_D()
