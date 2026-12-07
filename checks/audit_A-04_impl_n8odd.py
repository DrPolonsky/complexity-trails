"""A-04 audit: n = 8, odd charge, correctness only. Run: python3 -I checks/audit_A-04_impl_n8odd.py"""
import importlib.util, os, random, time
d = os.path.dirname(os.path.abspath(__file__))
def load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(d, fn)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
P = load("p", "audit_A-04_impl_procedure.py"); T = load("t", "audit_A-04_impl_tests.py")
rng = random.Random(89)
n = 8; V = 1 << n
t = [rng.randrange(2) for _ in range(V)]
if sum(t) % 2 != 1: t[rng.randrange(V)] ^= 1
t0 = time.time()
U, R, coord = T.make_input(n, t, rng)
acc, _, _ = P.procedure(U, R, record=False)
print("n=8 par=1 accept=%s correct=%s %.1fs" % (acc, acc is False, time.time() - t0), flush=True)
