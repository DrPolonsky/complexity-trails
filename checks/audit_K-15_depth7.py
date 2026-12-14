#!/usr/bin/env python3
"""Audit of K-15 part (ii): D(T_2^n) >= 5 for n = 7 (default) or n given as argument, written
independently.  Restriction to P = inputs of weight 1 and 2 (28 points for n = 7, 36 for n = 8).  Every formula for T_2^7 agrees with
T on P, and (g o h)|P = g|P o h|P, so T|P not in S_4|P proves D >= 5.
Usage: python3 audit_K-15_depth7.py [n]
S_0..S_3 on P are built in full.  T|P in S_4 iff T = g|h or g&h with g, h in S_3:
  OR:  g, h <= T; on the 21 true points, need h >= T - g.  Decided with the up-closure
       (superset closure) of {g|true points : g in S_3, g <= T}, computed as a 2^21-bit integer.
  AND: g, h >= T; their zero sets on the 7 false points must cover all 7.
No reduction to maximal elements is used.
"""
import itertools, sys, time
T0 = time.time()
n = int(sys.argv[1]) if len(sys.argv) > 1 else 7
P = [x for x in range(1 << n) if bin(x).count("1") in (1, 2)]
tp = [i for i, x in enumerate(P) if bin(x).count("1") == 2]
fp = [i for i, x in enumerate(P) if bin(x).count("1") == 1]
full = (1 << len(P)) - 1
T = sum(1 << i for i in tp)
lits = []
for j in range(n):
    v = sum(1 << i for i, x in enumerate(P) if x >> j & 1); lits += [v, full ^ v]
S = set(lits)
for d in (1, 2, 3):
    prev = list(S); cur = set(prev)
    for a in range(len(prev)):
        g = prev[a]
        for b in range(a, len(prev)):
            h = prev[b]; cur.add(g | h); cur.add(g & h)
    S = cur
    print(f"|S_{d}| = {len(S)}  ({round(time.time() - T0)} s)", flush=True)
    assert T not in S
def compress(v, idx): return sum(1 << k for k, i in enumerate(idx) if v >> i & 1)
nt = len(tp); G = {compress(g, tp) for g in S if g & ~T == 0}
size = 1 << nt
ba = bytearray(size >> 3 if size >= 8 else 1)
for g in G: ba[g >> 3] |= 1 << (g & 7)
bitmap = int.from_bytes(ba, "little")
for i in range(nt):                      # up-closure: m in closure iff some g in G has g >= m
    step = 1 << i
    sel = 0                              # indices with bit i = 0
    blk = ((1 << step) - 1)
    period = step << 1; pat = blk; cur = period
    while cur < size: pat |= pat << cur; cur <<= 1
    sel = pat & ((1 << size) - 1)
    bitmap |= (bitmap >> step) & sel
allT = (1 << nt) - 1
cb = bitmap.to_bytes(len(ba), "little")
orcover = any(cb[(allT & ~g) >> 3] >> ((allT & ~g) & 7) & 1 for g in G)
H = {compress(full & ~g, fp) for g in S if T & ~g == 0}
allF = (1 << len(fp)) - 1
andcover = any(a | b == allF for a in H for b in H)
print(f"OR-side vectors {len(G)}, AND-side vectors {len(H)}; OR cover exists: {orcover}; AND cover exists: {andcover}")
print(f"D|P(T_2^{n}) >= 5" if not (orcover or andcover) else "T|P in S_4", f"({round(time.time() - T0)} s)")
