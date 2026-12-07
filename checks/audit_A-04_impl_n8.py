import importlib.util, os, random, sys, time
d = "/Users/andrewpolonsky/ai/CT/complexity-trails/.wt/a/checks"
def load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(d, fn)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
P = load("p", "audit_A-04_impl_procedure.py"); T = load("t", "audit_A-04_impl_tests.py")
rng = random.Random(88)
n = 8; V = 1 << n; N = V * (n + V // 2)
for par in (0, 1):
    t0 = time.time()
    t = [rng.randrange(2) for _ in range(V)]
    if sum(t) % 2 != par: t[rng.randrange(V)] ^= 1
    U, R, coord = T.make_input(n, t, rng)
    acc, built, info = P.procedure(U, R, record=(par == 0))
    print("n=8 par=%d accept=%s correct=%s %.1fs" % (par, acc, acc == (par == 0), time.time() - t0), flush=True)
    if par == 0:
        seen = set()
        for x in built: T.tc_size(x, seen)
        print("GROWTH n=8 N=%d |built|=%d |tc|=%d sum|x|=%d max|x|=%d |tc|/N=%.2f" % (N, len(built), len(seen), sum(len(x) for x in built), max(len(x) for x in built), len(seen)/N), flush=True)
        phi = T.random_aut(n, t, coord, rng)
        fam = frozenset(built)
        print("n=8 automorphism test: phi preserves R: %s; family closed: %s" % (frozenset(frozenset(phi[a] for a in r) for r in R) == R, frozenset(T.img(x, phi, {}) for x in fam) == fam), flush=True)
