#!/usr/bin/env python3
"""Audit of A-06, extra: C^4-types (folklore 3-WL) of the pairs (e^0,f^0), (e^1,f^0)
in the pre-ordered CFI graph over (K33-e)+(K33-e). Not claimed by the note; run
to see how far the counterexample reaches. Imports the structure builder of
checks/audit_A-06_independent.py (the auditor's own code)."""
import sys, os, time, importlib.util
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit_A-06_independent.py")
_s = importlib.util.spec_from_file_location("audit_A06_independent", _p)
A = importlib.util.module_from_spec(_s); _s.loader.exec_module(A)

def wl3(structs):
    pal = {}
    cols = []
    for (adj, le, p) in structs:
        n = len(adj)
        c = [0] * (n * n * n)
        for x in range(n):
            for y in range(n):
                axy = A.atp(adj, le, p, x, y)
                for z in range(n):
                    key = (axy, A.atp(adj, le, p, x, z), A.atp(adj, le, p, y, z))
                    c[(x * n + y) * n + z] = pal.setdefault(key, len(pal))
        cols.append(c)
    rounds = 0
    while True:
        rounds += 1
        new = []
        for (adj, le, p), c in zip(structs, cols):
            n = len(adj); nn = n * n
            nc = [0] * (n * n * n)
            for x in range(n):
                for y in range(n):
                    for z in range(n):
                        i = (x * n + y) * n + z
                        ms = sorted((c[(w * n + y) * n + z], c[(x * n + w) * n + z], c[(x * n + y) * n + w]) for w in range(n))
                        nc[i] = pal.setdefault((c[i], tuple(ms)), len(pal))
            new.append(nc)
        old_n = len(set(cols[0]) | set(cols[1])); new_n = len(set(new[0]) | set(new[1]))
        cols = new
        print(f"  round {rounds}: colours {new_n}", flush=True)
        if new_n == old_n: break
    return [sorted(c) for c in cols], rounds

if __name__ == '__main__':
    for name, base in (("K33-e + K33-e", (A.K33(), A.K33())),):
        V, E, e, f = A.join_two(*base)
        atoms, ix, adj, le, Ev, Es = A.drr_cfi(V, E, set())
        pA = {ix[('e', e, 0)]: 1, ix[('e', f, 0)]: 2}
        pB = {ix[('e', e, 1)]: 1, ix[('e', f, 0)]: 2}
        t0 = time.time()
        h, r = wl3([(adj, le, pA), (adj, le, pB)])
        print(f"{name} T={{}}: atoms={len(atoms)} C4_same={h[0] == h[1]} (3-WL rounds {r}, {time.time()-t0:.0f}s)", flush=True)
