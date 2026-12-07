"""A-04 audit: correctness on systematic twists. t = delta_w (odd) for every vertex w,
and t = delta_w + delta_w' (even) for w' = w xor (random nonzero mask), n = 4, 5, 6.
Run: python3 -I checks/audit_A-04_impl_twists.py"""
import importlib.util, os, random, time
d = os.path.dirname(os.path.abspath(__file__))
def load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(d, fn)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
P = load("p", "audit_A-04_impl_procedure.py"); T = load("t", "audit_A-04_impl_tests.py")
rng = random.Random(4)
for n in (4, 5, 6):
    V = 1 << n; t0 = time.time(); ok = tot = 0; bad = []
    ws = range(V) if n <= 5 else rng.sample(range(V), 8)
    for w in ws:
        for even in (False, True):
            t = [0] * V; t[w] = 1
            if even:
                t[w ^ rng.randrange(1, V)] ^= 1
            U, R, coord = T.make_input(n, t, rng)
            acc, _, _ = P.procedure(U, R, record=False)
            tot += 1; ok += (acc == even)
            if acc != even: bad.append((w, even))
    print("n=%d twists: %d/%d correct (single twist at each of %d vertices, and a second twist at a random vertex); wrong: %s; %.1fs"
          % (n, ok, tot, len(ws), bad[:5], time.time() - t0), flush=True)
