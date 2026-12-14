#!/usr/bin/env python3
"""Audit of K-28, second audit (run 368): independent tests of the repaired text.

Written by the auditor; it does not use the builder's scripts or tables.
  1. Corollary 3.4 at the ends of its range, on every factorization h = rho o nu with
     m = 2, c = 2, R subset of {0,1}^2, |R| >= 2 (14 non-constant kernels):
       item 3 (k = 1): B(rho,nu,1) = D(rho) + D(nu) >= D(h);
       item 2 (k = 2, 3): with delta = (k D(h) - B)/(k-1), the largest delta allowed by
       the hypothesis, D(nu_j o rho) <= D(nu_j) + D(rho) - delta for every j* with
       D(nu_j*) = D(nu); and the displayed inequalities for k = 1, 2, 3.
     Depths of total and partial functions on 4 variables from an own depth closure in C
     (written below, compiled into the scratch folder given as argv[1]).
  2. Proposition 4.7', first sentence: exact fraction of kernels h on m bits for which
     h<>h is constant on every fibre of a fixed Sigma with m-1 output bits, m = 3 (all 256
     kernels) and m = 4 (all 65536 kernels, early exit), against 2^-2^(m-3) + 2^-2^(m-2).
"""
import itertools, os, random, subprocess, sys
from fractions import Fraction as Fr

def log(*a):
    print(*a, flush=True)

scratch = sys.argv[1]
CSRC = r"""
#include <stdio.h>
#include <string.h>
/* depth of every function of 4 variables: S_0 = literals and constants; S_{d+1} = S_d u {a&b, a|b} */
int main(void){
  static signed char D[65536]; static int L[65536];
  memset(D, -1, sizeof D);
  int x[4] = {0xAAAA, 0xCCCC, 0xF0F0, 0xFF00};
  D[0] = 0; D[0xFFFF] = 0;
  for (int v = 0; v < 4; v++) { D[x[v]] = 0; D[0xFFFF ^ x[v]] = 0; }
  for (int d = 0; d < 8; d++) {
    int n = 0; for (int t = 0; t < 65536; t++) if (D[t] >= 0 && D[t] <= d) L[n++] = t;
    int add = 0;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
      int a = L[i] & L[j], o = L[i] | L[j];
      if (D[a] < 0) { D[a] = d + 1; add++; }
      if (D[o] < 0) { D[o] = d + 1; add++; }
    }
    if (!add) break;
  }
  for (int t = 0; t < 65536; t++) printf("%d\n", D[t]);
  return 0;
}
"""
src = os.path.join(scratch, "audit_k28_d4.c"); exe = os.path.join(scratch, "audit_k28_d4")
with open(src, "w") as fh:
    fh.write(CSRC)
subprocess.run(["cc", "-O2", "-o", exe, src], check=True)
D4 = [int(s) for s in subprocess.run([exe], check=True, capture_output=True, text=True).stdout.split()]
assert len(D4) == 65536 and min(D4) >= 0
cnt = [sum(1 for t in D4 if t <= d) for d in range(6)]
log(f"own closure on 4 variables: functions of depth <= 0..5: {cnt}")

# variable v of 4 is bit v of the point index p (p = 0..15); block 1 = vars 0,1, block 2 = vars 2,3
def tt(fun):          # fun: point index -> bit
    return sum(1 << p for p in range(16) if fun(p))
_pmemo = {}
def Dpart(t, care):   # least depth of a total function agreeing with t on the care set
    key = (t & care, care)
    if key in _pmemo:
        return _pmemo[key]
    free = [p for p in range(16) if not (care >> p) & 1]
    best = 99
    for bits in range(1 << len(free)):
        u = t & care
        for q, p in enumerate(free):
            if (bits >> q) & 1:
                u |= 1 << p
        best = min(best, D4[u])
    _pmemo[key] = best
    return best

log("\n1. Corollary 3.4 on all factorizations, m = 2, c = 2")
pts = [0, 1, 2, 3]
Rs = [R for r in (2, 3, 4) for R in itertools.combinations(pts, r)]
nfac = 0; viol = {"item3_k1": 0, "disp": 0, "item2_k2": 0, "item2_k3": 0}
for hid in range(1, 15):
    h = [(hid >> p) & 1 for p in range(4)]                     # h(a), a = a0 + 2 a1
    Dh = D4[tt(lambda p: h[p & 3])]
    for R in Rs:
        careR = tt(lambda p: (p & 3) in R)                       # rho on block 1, care R
        careRR = tt(lambda p: (p & 3) in R and (p >> 2) in R)    # M_j on R x R
        for nu in itertools.product(R, repeat=4):
            for rv in itertools.product((0, 1), repeat=len(R)):
                rho = dict(zip(R, rv))
                if any(rho[nu[a]] != h[a] for a in range(4)):
                    continue
                nfac += 1
                Drho = Dpart(tt(lambda p: rho.get(p & 3, 0)), careR)
                Dnu = [D4[tt(lambda p: (nu[p & 3] >> j) & 1)] for j in (0, 1)]
                DnuM = max(Dnu)
                DMj = []
                for j in (0, 1):
                    def Mj(p, j=j):
                        r1, r2 = p & 3, p >> 2
                        if r1 not in R or r2 not in R:
                            return 0
                        return (nu[rho[r1] + 2 * rho[r2]] >> j) & 1
                    DMj.append(Dpart(tt(Mj), careRR))
                DM = max(DMj)
                # item 3: k = 1
                if Drho + DnuM < Dh:
                    viol["item3_k1"] += 1
                for k in (1, 2, 3):
                    B = Drho + (k - 1) * DM + DnuM
                    for js in (0, 1):
                        if Dnu[js] != DnuM:
                            continue
                        # displayed inequalities
                        if not (k * Dh - B <= (k - 1) * (Dh - DM) <= (k - 1) * (Dnu[js] + Drho - DMj[js])):
                            viol["disp"] += 1
                        if k >= 2:
                            delta = Fr(k * Dh - B, k - 1)              # the largest delta with B <= kD(h) - (k-1) delta
                            if not (DMj[js] <= Dnu[js] + Drho - delta):
                                viol[f"item2_k{k}"] += 1
log(f"  14 kernels, {nfac} factorizations; violations: {viol}")
assert all(v == 0 for v in viol.values())
# the example of item 3
Dand2 = D4[tt(lambda p: (p & 1) & ((p >> 1) & 1))]
log(f"  example of item 3: h = and2, D(h) = {Dand2}, R = {{0,1}}, nu = h, rho = id: B(k=1) = {0 + Dand2}; "
    f"D(nu1 o rho) = D(h) = {Dand2} > D(nu1) + D(rho) - 1 = {Dand2 - 1}")

log("\n2. Proposition 4.7', first sentence: exact counts")
def run47p(m, Sigma, name):
    n = 1 << m
    rows = list(itertools.product(range(n), repeat=m))
    keyS = [Sigma(X) for X in rows]
    good = 0
    for hid in range(1 << n):
        hv = [(hid >> p) & 1 for p in range(n)]
        seen = {}
        ok = True
        for X, s in zip(rows, keyS):
            inner = 0
            for i in range(m):
                inner |= hv[X[i]] << i
            val = hv[inner]
            pv = seen.get(s)
            if pv is None:
                seen[s] = val
            elif pv != val:
                ok = False; break
        good += ok
    bound = Fr(1, 2 ** (2 ** (m - 3))) + Fr(1, 2 ** (2 ** (m - 2)))
    frac = Fr(good, 1 << n)
    log(f"  m={m}, {name}: {good} of {1 << n} kernels; fraction {float(frac):.6f} <= bound {float(bound):.4f}: {frac <= bound}")
    assert frac <= bound
    return good
for m in (3, 4):
    mask = (1 << (m - 1)) - 1
    rng = random.Random(368 + m)
    tables = [dict() for _ in range(3)]
    def mkrand(tb):
        def S(X):
            if X not in tb:
                tb[X] = rng.randrange(1 << (m - 1))
            return tb[X]
        return S
    sigmas = [("random%d" % i, mkrand(tables[i])) for i in range(3)]
    # structured: first m-1 rows' first entries; xor of rows truncated; diagonal truncated
    sigmas.append(("first column, rows 1..m-1", lambda X: sum(((X[i] >> 0) & 1) << i for i in range(m - 1))))
    sigmas.append(("xor of rows, low m-1 bits", lambda X: (lambda r: r & mask)(eval_xor(X))))
    sigmas.append(("row 1, low m-1 bits", lambda X: X[0] & mask))
    def eval_xor(X):
        r = 0
        for x in X:
            r ^= x
        return r
    for name, S in sigmas:
        run47p(m, S, name)
log("\nall audit checks done")
