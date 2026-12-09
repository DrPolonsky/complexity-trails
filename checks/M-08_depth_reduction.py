"""M-08: test of the depth reduction of notes/m/M-08-constant-depth-and-padding.md, Theorem A.

A circuit C of fan-in at most 2 (any binary gate of B_2, and NOT gates; leaves are the
literals x_i, not x_i) of depth D (every gate counted) and size s (number of gates) is
turned into an unbounded fan-in {AND, OR} circuit with literal leaves, by the
construction of Section 2 of the note: blocks of t = ceil(D/r) levels, each block a
DNF or a CNF over at most 2^t distinct block inputs, alternating, adjacent layers of
the same type merged.

For every test case and every r = 1..D the script checks:
  (1) the new circuit computes the same function (all 2^n inputs);
  (2) its depth is at most r+1 (depth = largest number of gates on a path from a leaf
      to the output; literals have depth 0);
  (3) its number of gates is at most (r-1)*s*2^(2^t) + 2^(2^t) + 1 (the bound of
      Theorem A), and it also checks the sharper count with the actual numbers k' of
      distinct block inputs;
  (4) its number of wires is at most gates * 2^t * 2^(2^t).
Deterministic: fixed seed. Run: python3 checks/M-08_depth_reduction.py
"""
import itertools
import re
import math
import random
import sys

BINOPS = list(range(16))  # op code o: output bit = (o >> (2*a+b)) & 1


def apply_binop(o, a, b, mask):
    # bit-parallel: a, b are truth tables (ints); returns the truth table of o(a, b)
    res = 0
    for va in (0, 1):
        for vb in (0, 1):
            if (o >> (2 * va + vb)) & 1:
                ta = a if va else (~a & mask)
                tb = b if vb else (~b & mask)
                res |= ta & tb
    return res


class FanIn2Circuit:
    """nodes: list of tuples. ('lit', i, pol) leaf; ('not', u); ('bin', o, u, w)."""

    def __init__(self, n):
        self.n = n
        self.nodes = []
        for i in range(n):
            self.nodes.append(('lit', i, 1))
            self.nodes.append(('lit', i, 0))
        self.out = None

    def add(self, node):
        self.nodes.append(node)
        return len(self.nodes) - 1

    def children(self, v):
        nd = self.nodes[v]
        if nd[0] == 'lit':
            return []
        if nd[0] == 'not':
            return [nd[1]]
        return [nd[2], nd[3]]

    def depth(self):
        d = {}
        for v, nd in enumerate(self.nodes):
            ch = self.children(v)
            d[v] = 0 if not ch else 1 + max(d[c] for c in ch)
        return d

    def reachable_gates(self):
        seen = set()
        stack = [self.out]
        while stack:
            v = stack.pop()
            if v in seen:
                continue
            seen.add(v)
            stack.extend(self.children(v))
        return [v for v in seen if self.nodes[v][0] != 'lit']

    def truth_tables(self):
        n = self.n
        N = 1 << n
        mask = (1 << N) - 1
        var = []
        for i in range(n):
            t = 0
            for a in range(N):
                if (a >> i) & 1:
                    t |= 1 << a
            var.append(t)
        tt = {}
        for v, nd in enumerate(self.nodes):
            if nd[0] == 'lit':
                tt[v] = var[nd[1]] if nd[2] else (~var[nd[1]] & mask)
            elif nd[0] == 'not':
                tt[v] = ~tt[nd[1]] & mask
            else:
                tt[v] = apply_binop(nd[1], tt[nd[2]], tt[nd[3]], mask)
        return tt, var, mask


def bottom(C, v, t, memo):
    """Multiset (as list) of the nodes at the bottom of the depth-t unfolding of v.
    The unfolding stops at leaves."""
    key = (v, t)
    if key in memo:
        return memo[key]
    nd = C.nodes[v]
    if nd[0] == 'lit' or t == 0:
        res = [v]
    else:
        res = []
        for c in C.children(v):
            res.extend(bottom(C, c, t - 1, memo))
    memo[key] = res
    return res


def eval_unfolding(C, v, t, val):
    """Value of v when the bottom elements of its depth-t unfolding get values from val.
    val maps ('var', i) -> bit for leaves and ('node', u) -> bit for internal nodes."""
    nd = C.nodes[v]
    if nd[0] == 'lit':
        b = val[('var', nd[1])]
        return b if nd[2] else 1 - b
    if t == 0:
        return val[('node', v)]
    if nd[0] == 'not':
        return 1 - eval_unfolding(C, nd[1], t - 1, val)
    o = nd[1]
    a = eval_unfolding(C, nd[2], t - 1, val)
    b = eval_unfolding(C, nd[3], t - 1, val)
    return (o >> (2 * a + b)) & 1


def element(C, u):
    nd = C.nodes[u]
    if nd[0] == 'lit':
        return ('var', nd[1])
    return ('node', u)


class ACBuilder:
    def __init__(self):
        self.gates = []  # (type, children); child: ('g', id) or ('lit', i, pol)

    def gate(self, typ, children):
        self.gates.append((typ, list(children)))
        return ('g', len(self.gates) - 1)


def reduce_depth(C, r, final_type='OR', kmax=12):
    """Construction of Theorem A. Returns (builder, output child, stats) or None if a block
    has more than kmax distinct inputs (skipped for running time only)."""
    dep = C.depth()
    D = dep[C.out]
    t = -(-D // r)  # ceil
    other = {'OR': 'AND', 'AND': 'OR'}
    # T_j: type of the top of E_j; T_r = final_type; alternate.
    T = {}
    for j in range(1, r + 1):
        T[j] = final_type if (r - j) % 2 == 0 else other[final_type]
    B = ACBuilder()
    memo_b = {}
    E = {}  # (j, u) -> {b: (type, children)}
    kprime = {}  # (j, u) -> number of distinct block inputs
    too_big = [False]

    def build(j, u):
        key = (j, u)
        if key in E:
            return E[key]
        assert dep[u] <= j * t
        bot = bottom(C, u, t, memo_b)
        elems = []
        for w in bot:
            e = element(C, w)
            if e not in elems:
                elems.append(e)
        k = len(elems)
        if k > kmax:
            too_big[0] = True
            raise RuntimeError('block too large')
        kprime[key] = k
        if j == 1:
            assert all(e[0] == 'var' for e in elems)
        sub = {}
        if j >= 2:
            for e in elems:
                if e[0] == 'node':
                    sub[e[1]] = build(j - 1, e[1])
        res = {0: None, 1: None}
        groups = {0: [], 1: []}
        for alpha in itertools.product((0, 1), repeat=k):
            val = {e: a for e, a in zip(elems, alpha)}
            hv = eval_unfolding(C, u, t, val)
            groups[hv].append(alpha)
        for b in (0, 1):
            if T[j] == 'OR':
                # DNF: OR over alpha with h(alpha)=b of AND over elements of [e = alpha_e]
                terms = []
                for alpha in groups[b]:
                    ch = []
                    for e, a in zip(elems, alpha):
                        if e[0] == 'var':
                            ch.append(('lit', e[1], a))
                        else:
                            typ, cc = sub[e[1]][a]
                            assert typ == 'AND'
                            ch.extend(cc)
                    terms.append(B.gate('AND', ch))
                res[b] = ('OR', terms)
            else:
                # CNF: AND over alpha with h(alpha)!=b of OR over elements of [e != alpha_e]
                clauses = []
                for alpha in groups[1 - b]:
                    ch = []
                    for e, a in zip(elems, alpha):
                        if e[0] == 'var':
                            ch.append(('lit', e[1], 1 - a))
                        else:
                            typ, cc = sub[e[1]][1 - a]
                            assert typ == 'OR'
                            ch.extend(cc)
                    clauses.append(B.gate('OR', ch))
                res[b] = ('AND', clauses)
        E[key] = res
        return res

    try:
        top = build(r, C.out)
    except RuntimeError:
        return None
    typ, ch = top[1]
    outg = B.gate(typ, ch)
    return B, outg, {'D': D, 't': t, 'kprime': kprime, 'E': E}


def eval_ac(B, outg, var, mask):
    tt = {}
    for gid, (typ, ch) in enumerate(B.gates):
        vals = []
        for c in ch:
            if c[0] == 'g':
                vals.append(tt[c[1]])
            else:
                vals.append(var[c[1]] if c[2] else (~var[c[1]] & mask))
        if typ == 'AND':
            x = mask
            for y in vals:
                x &= y
        else:
            x = 0
            for y in vals:
                x |= y
        tt[gid] = x
    return tt[outg[1]]


def ac_depth(B, outg):
    d = {}
    for gid, (typ, ch) in enumerate(B.gates):
        d[gid] = 1 + max([d[c[1]] if c[0] == 'g' else 0 for c in ch], default=0)
    return d[outg[1]]


def used_gates(B, outg):
    seen = set()
    stack = [outg[1]]
    while stack:
        g = stack.pop()
        if g in seen:
            continue
        seen.add(g)
        for c in B.gates[g][1]:
            if c[0] == 'g':
                stack.append(c[1])
    return seen


def random_circuit(n, g, rng, p_not=0.15, p_recent=0.7, window=6):
    C = FanIn2Circuit(n)
    for _ in range(g):
        m = len(C.nodes)
        if rng.random() < p_not:
            u = rng.randrange(max(0, m - window), m) if rng.random() < p_recent else rng.randrange(m)
            C.add(('not', u))
        else:
            # bias toward recent nodes to get depth
            u = rng.randrange(max(0, m - window), m) if rng.random() < p_recent else rng.randrange(m)
            w = rng.randrange(m)
            C.add(('bin', rng.choice(BINOPS), u, w))
    C.out = len(C.nodes) - 1
    return C


def xor_tree(n):
    C = FanIn2Circuit(n)
    layer = [2 * i for i in range(n)]  # positive literals
    while len(layer) > 1:
        nxt = []
        for i in range(0, len(layer) - 1, 2):
            nxt.append(C.add(('bin', 0b0110, layer[i], layer[i + 1])))
        if len(layer) % 2:
            nxt.append(layer[-1])
        layer = nxt
    C.out = layer[0]
    return C


def check(C, label, log, final_types=('OR', 'AND')):
    tt, var, mask = C.truth_tables()
    target = tt[C.out]
    dep = C.depth()
    D = dep[C.out]
    s = len(C.reachable_gates())
    ok_all = True
    lines = []
    for r in range(1, D + 1):
        for ft in final_types:
            res = reduce_depth(C, r, final_type=ft)
            if res is None:
                lines.append(f'  r={r} top={ft}: skipped (a block has > 12 distinct inputs)')
                continue
            B, outg, st = res
            t = st['t']
            f = eval_ac(B, outg, var, mask)
            depth = ac_depth(B, outg)
            ngates = len(B.gates)
            nused = len(used_gates(B, outg))
            nwires = sum(len(B.gates[g][1]) for g in range(ngates))
            K = 2 ** (2 ** t)
            bound = (r - 1) * s * K + K + 1
            # sharper count with the actual k'
            sharp = 1 + sum(2 ** k for (j, u), k in st['kprime'].items())
            wire_bound = ngates * (2 ** t) * K
            ok = (f == target) and depth <= r + 1 and ngates <= bound and ngates <= sharp \
                and nwires <= wire_bound
            ok_all &= ok
            lines.append(f'  r={r} top={ft}: t={t} same_function={f == target} depth={depth}'
                         f' (<= r+1={r + 1}) gates={ngates} (used {nused}) sharp_bound={sharp}'
                         f' bound={bound} wires={nwires} wire_bound={wire_bound} OK={ok}')
    log.append(f'{label}: n={C.n} D={D} s={s}')
    log.extend(lines)
    return ok_all


def main():
    rng = random.Random(20261209)
    log = []
    allok = True
    count = 0
    # random circuits
    for trial in range(60):
        n = rng.randint(2, 6)
        g = rng.randint(3, 14)
        C = random_circuit(n, g, rng)
        allok &= check(C, f'random #{trial}', log)
        count += 1
    # deeper random circuits: one input of each gate is among the last two nodes
    for trial in range(60):
        n = rng.randint(3, 7)
        g = rng.randint(6, 16)
        C = random_circuit(n, g, rng, p_not=0.1, p_recent=0.95, window=2)
        allok &= check(C, f'deep random #{trial}', log)
        count += 1
    # parity by XOR trees: Theorem A gives depth r+1, size <= (r-1)(n-1)2^(2^t)+2^(2^t)+1
    for n in (2, 3, 4, 5, 8):
        C = xor_tree(n)
        allok &= check(C, f'xor tree, parity of {n} bits', log)
        count += 1
    hist = {}
    for line in log:
        m = re.match(r'^(?:deep )?random #\d+: n=\d+ D=(\d+)', line)
        if m:
            hist[int(m.group(1))] = hist.get(int(m.group(1)), 0) + 1
    log.append(f'depths D of the random circuits (D: count): {dict(sorted(hist.items()))}')
    log.append(f'skipped (r, top) pairs: {sum(1 for l in log if "skipped" in l)}')
    log.append(f'cases: {count}; all checks passed: {allok}')
    out = '\n'.join(log)
    print(out)
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main())
