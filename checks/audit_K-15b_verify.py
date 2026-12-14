#!/usr/bin/env python3
"""
Audit of K-15b (run 336). Independent of checks/K-15b_verify.py and checks/K-15b_compose.py.

1. Every formula of checks/K-15b_formulas_small.txt and checks/K-15b_formulas_composed.txt is
   parsed by a parser written here and evaluated on all 2^N inputs at once (Python integers as
   bit vectors of length 2^N). Targets are defined here from scratch. Depth and leaves are
   recomputed. The FORMULA line of checks/K-15b_maj3_dm54.log is checked on the 54 points.
2. LB1 inputs: dependence of each 9- and 16-variable target on every variable.
3. Khrapchenko measure |E|^2/(|A||B|) for parity on n = 5, 9, 16 (A, B = all false / true
   inputs) and for T_2^4 o T_2^4 with A = one block of weight 2 and three of weight 1,
   B = two blocks of weight 2 and two of weight 1 (sets chosen here).
Usage: python3 checks/audit_K-15b_verify.py
"""
import re, sys
from fractions import Fraction

def var_vec(j, N):
    # bit x of the vector = value of x_j on input x
    v = 0
    for x in range(1 << N):
        if x >> j & 1: v |= 1 << x
    return v

def tokens(s):
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == ' ': i += 1; continue
        if c in '()&|': out.append(c); i += 1; continue
        m = re.match(r'(~?)x(\d+)', s[i:])
        if not m: raise ValueError('bad token at %d' % i)
        out.append(('lit', m.group(1) == '~', int(m.group(2)))); i += m.end()
    return out

def evaluate(s, N):
    toks = tokens(s); full = (1 << (1 << N)) - 1
    V = [var_vec(j, N) for j in range(N)]
    pos = 0
    def node():
        nonlocal pos
        t = toks[pos]
        if t == '(':
            pos += 1
            a, da, la = node()
            op = toks[pos]; pos += 1
            assert op in '&|'
            b, db, lb = node()
            assert toks[pos] == ')'; pos += 1
            return ((a & b) if op == '&' else (a | b)), 1 + max(da, db), la + lb
        pos += 1
        _, neg, j = t
        assert j < N
        return ((full ^ V[j]) if neg else V[j]), 0, 1
    v, d, l = node(); assert pos == len(toks)
    return v, d, l

def popc(x): return bin(x).count('1')
def maj3(y): return int(popc(y) >= 2)
def ite(y): return (y >> 1 & 1) if (y & 1) else (y >> 2 & 1)
BASE = {  # name: (arity, function of a b-bit integer)
    'and': None, 'or': None, 'xor': None,
}
def base(name):
    for p in ('and', 'or', 'xor'):
        if name.startswith(p) and name[len(p):].isdigit():
            b = int(name[len(p):])
            if p == 'and': return b, lambda y, b=b: int(y == (1 << b) - 1)
            if p == 'or': return b, lambda y: int(y != 0)
            return b, lambda y: popc(y) & 1
    if name == 'ite': return 3, ite
    if name == 'maj3': return 3, maj3
    if name == 't24': return 4, lambda y: int(popc(y) >= 2)
    raise ValueError(name)
def target(name):
    if name.startswith('sq_'):
        b, g = base(name[3:])
        return b * b, lambda x: g(sum(g(x >> (b * i) & ((1 << b) - 1)) << i for i in range(b)))
    b, g = base(name)
    return b, g
def tvec(fn, N):
    v = 0
    for x in range(1 << N):
        if fn(x): v |= 1 << x
    return v

print('# 1. formulas, own parser and evaluator')
bad = 0; cnt = 0
for path in ('checks/K-15b_formulas_small.txt', 'checks/K-15b_formulas_composed.txt'):
    for line in open(path):
        if not line.strip(): continue
        name, tg, s = line.rstrip('\n').split('\t')
        N, fn = target(tg)
        v, d, l = evaluate(s, N)
        ok = v == tvec(fn, N)
        mono = '~' not in s
        cnt += 1; bad += not ok
        print(f'{name:16s} target {tg:8s} N={N:2d} depth={d} leaves={l:3d} monotone={mono} {"agrees on all inputs" if ok else "DISAGREES"}')
print(f'{cnt} formulas, {bad} disagree')

# the 54-point formula of checks/K-15b_maj3_dm54.log
fl = [l for l in open('checks/K-15b_maj3_dm54.log') if l.startswith('FORMULA ')][0][8:].strip()
N, fn = target('sq_maj3')
v, d, l = evaluate(fl, N)
def is_min_true(x): return fn(x) and all(not fn(x & ~(1 << i)) for i in range(9) if x >> i & 1)
def is_max_false(x): return (not fn(x)) and all(fn(x | (1 << i)) for i in range(9) if not x >> i & 1)
MT = [x for x in range(512) if is_min_true(x)]; MF = [x for x in range(512) if is_max_false(x)]
okp = all(v >> x & 1 for x in MT) and not any(v >> x & 1 for x in MF)
allin = all((v >> x & 1) == fn(x) for x in range(512))
print(f'dm54 formula: depth={d}; |min true|={len(MT)}, |max false|={len(MF)}; agrees on the 54 points: {okp}; agrees on all 512: {allin}')

print('# 2. dependence on every variable (LB1)')
for tg in ('sq_and3', 'sq_or3', 'sq_ite', 'sq_and4', 'sq_or4', 'sq_maj3', 'sq_t24', 'sq_xor3', 'sq_xor4'):
    N, fn = target(tg)
    tv = [fn(x) for x in range(1 << N)]
    dep = [any(tv[x] != tv[x ^ (1 << j)] for x in range(1 << N)) for j in range(N)]
    print(f'{tg}: depends on all {N} variables: {all(dep)}')

print('# 3. Khrapchenko measure')
def khr(fn, N, Aset, Bset):
    Bs = set(Bset); E = sum(1 for a in Aset for j in range(N) if (a ^ (1 << j)) in Bs)
    return E, len(Aset), len(Bset), Fraction(E * E, len(Aset) * len(Bset))
for n in (5, 9, 16):
    A = [x for x in range(1 << n) if popc(x) % 2 == 0]; B = [x for x in range(1 << n) if popc(x) % 2 == 1]
    E, a, b, m = khr(None, n, A, B)
    print(f'parity of {n}: |E|={E} |A|={a} |B|={b} measure={m}; 2^D >= measure gives D >= {next(d for d in range(40) if 2**d >= m)}')
N, fn = target('sq_t24')
def bw(x): return [popc(x >> (4 * i) & 15) for i in range(4)]
A = [x for x in range(1 << 16) if sorted(bw(x)) == [1, 1, 1, 2]]
B = [x for x in range(1 << 16) if sorted(bw(x)) == [1, 1, 2, 2]]
assert all(fn(x) == 0 for x in A) and all(fn(x) == 1 for x in B)
E, a, b, m = khr(fn, 16, A, B)
print(f'T_2^4 o T_2^4: |E|={E} |A|={a} |B|={b} measure={m} (> 32: {m > 32})')
