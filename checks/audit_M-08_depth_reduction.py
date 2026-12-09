"""Audit of M-08 (notes/m/M-08-constant-depth-and-padding.md), Theorem A and Corollary A1.

Independent implementation by the auditor (written without reusing the builder's code).

Model F' circuit: leaves are literals x_i, not x_i, constants 0, 1; a gate has 1 or 2
inputs (repeats allowed) and any truth table. dp(leaf) = 0, dp(gate) = 1 + max dp(input).

Construction (Theorem A as the note states it): t = ceil(D/r); T_r = tau, T_j alternate.
For a used triple (j, v, b), G(j, v, b) is a list of model-U gates with
[v = b] = T_j(G(j, v, b)). Triples are built lazily, only when used (per b).

Checks per (circuit, r, tau), r = 1 .. D + 2 (r > D included):
  same function on all 2^n inputs; depth <= r + 1 (empty gates get depth 1);
  gates <= (r-1) s K + K + 1; every gate fan-in <= 2^t K; output fan-in <= K;
  wires <= gates * 2^t * K.
Corollary A1 with c = D / log2 n (so n^c = 2^D exactly), n >= 2:
  (i) s <= 2^D - 1;
  (ii) gates <= ((r-1)(2^D-1)+1) K + 1 <= (r 2^D + 1) 2^(2 * 2^(D/r)),
       and gates <= (r 2^D + 1) 2^(2^(D/r)) when r * ceil(D/r) <= D;
  (iii) wires <= (r 2^D + 1) * 2 * 2^(D/r) * 2^(4 * 2^(D/r)).
Run: python3 checks/audit_M-08_depth_reduction.py
"""
import math
import random
import sys


class Circ:
    def __init__(self, n):
        self.n = n
        self.kind = []   # 'lit', 'const', 'gate'
        self.data = []   # lit: (i, pol); const: b; gate: (table, inputs)
        self.out = None

    def lit(self, i, pol):
        self.kind.append('lit'); self.data.append((i, pol)); return len(self.kind) - 1

    def const(self, b):
        self.kind.append('const'); self.data.append(b); return len(self.kind) - 1

    def gate(self, table, inputs):
        self.kind.append('gate'); self.data.append((table, tuple(inputs))); return len(self.kind) - 1


def gate_value(table, bits):
    idx = 0
    for b in bits:
        idx = 2 * idx + b
    return (table >> idx) & 1


def dp_all(C):
    dp = []
    for v in range(len(C.kind)):
        if C.kind[v] == 'gate':
            dp.append(1 + max(dp[u] for u in C.data[v][1]))
        else:
            dp.append(0)
    return dp


def truth_table(C):
    n = C.n
    M = 1 << n
    full = (1 << M) - 1
    xs = [sum(1 << a for a in range(M) if (a >> i) & 1) for i in range(n)]
    tt = []
    for v in range(len(C.kind)):
        k = C.kind[v]
        if k == 'lit':
            i, pol = C.data[v]
            tt.append(xs[i] if pol else full ^ xs[i])
        elif k == 'const':
            tt.append(full if C.data[v] else 0)
        else:
            table, ins = C.data[v]
            vals = [tt[u] for u in ins]
            res = 0
            for idx in range(1 << len(ins)):
                if (table >> idx) & 1:
                    term = full
                    for pos, u in enumerate(vals):
                        bit = (idx >> (len(ins) - 1 - pos)) & 1
                        term &= u if bit else (full ^ u)
                    res |= term
            tt.append(res)
    return tt, xs, full


def frontier(C, v, t):
    """The support of the multiset partial_t(v): replace gates by their inputs t times;
    leaves stay. Kept as a set (the arguments depend only on the support)."""
    cur = {v}
    for _ in range(t):
        nxt = set()
        for w in cur:
            if C.kind[w] == 'gate':
                nxt.update(C.data[w][1])
            else:
                nxt.add(w)
        cur = nxt
    return sorted(cur)


def arguments(C, v, t):
    """Ordered list of arguments: ('x', i) for variables, ('g', u) for gates."""
    out = []
    seen = set()
    for w in frontier(C, v, t):
        if C.kind[w] == 'lit':
            key = ('x', C.data[w][0])
        elif C.kind[w] == 'gate':
            key = ('g', w)
        else:
            continue
        if key not in seen:
            seen.add(key)
            out.append(key)
    return out


def h_value(C, v, t, assign, memo=None):
    """Value of v when the unfolding of depth t is evaluated with the arguments fixed."""
    if memo is None:
        memo = {}
    if (v, t) in memo:
        return memo[(v, t)]
    k = C.kind[v]
    if k == 'lit':
        i, pol = C.data[v]
        res = assign[('x', i)] if pol else 1 - assign[('x', i)]
    elif k == 'const':
        res = C.data[v]
    elif t == 0:
        res = assign[('g', v)]
    else:
        table, ins = C.data[v]
        res = gate_value(table, [h_value(C, u, t - 1, assign, memo) for u in ins])
    memo[(v, t)] = res
    return res


class UCirc:
    def __init__(self):
        self.typ = []
        self.ins = []   # entries: ('L', i, pol) literal or ('G', id)

    def add(self, typ, ins):
        self.typ.append(typ); self.ins.append(list(ins)); return len(self.typ) - 1


def reduce(C, r, tau, cap=10):
    dp = dp_all(C)
    D = dp[C.out]
    t = -(-D // r)
    other = {'and': 'or', 'or': 'and'}
    T = {j: (tau if (r - j) % 2 == 0 else other[tau]) for j in range(1, r + 1)}
    U = UCirc()
    memoG = {}
    pairs = {}

    def args_of(j, v):
        if (j, v) not in pairs:
            X = arguments(C, v, t)
            if len(X) > cap:
                raise OverflowError
            table = {}
            for a in range(1 << len(X)):
                alpha = {X[p]: (a >> p) & 1 for p in range(len(X))}
                table[a] = h_value(C, v, t, alpha)
            pairs[(j, v)] = (X, table)
        return pairs[(j, v)]

    def G(j, v, b):
        key = (j, v, b)
        if key in memoG:
            return memoG[key]
        assert C.kind[v] == 'gate' and dp[v] <= j * t
        X, table = args_of(j, v)
        res = []
        for a in range(1 << len(X)):
            hv = table[a]
            want = (hv == b) if T[j] == 'or' else (hv != b)
            if not want:
                continue
            ins = []
            for p, e in enumerate(X):
                ap = (a >> p) & 1
                if e[0] == 'x':
                    pol = ap if T[j] == 'or' else 1 - ap
                    ins.append(('L', e[1], pol))
                else:
                    assert j >= 2, 'gate argument at level 1'
                    target = ap if T[j] == 'or' else 1 - ap
                    for gid in G(j - 1, e[1], target):
                        ins.append(('G', gid))
            res.append(U.add('and' if T[j] == 'or' else 'or', ins))
            if len(U.typ) > 20000:
                raise OverflowError
        memoG[key] = res
        return res

    top = G(r, C.out, 1)
    out = U.add(tau, [('G', g) for g in top])
    return U, out, D, t, pairs


def eval_U(U, xs, full):
    val = []
    for g in range(len(U.typ)):
        acc = full if U.typ[g] == 'and' else 0
        for e in U.ins[g]:
            if e[0] == 'L':
                x = xs[e[1]] if e[2] else full ^ xs[e[1]]
            else:
                x = val[e[1]]
            if U.typ[g] == 'and':
                acc &= x
            else:
                acc |= x
        val.append(acc)
    return val


def depth_U(U):
    d = []
    for g in range(len(U.typ)):
        d.append(1 + max([d[e[1]] for e in U.ins[g] if e[0] == 'G'], default=0))
    return d


def reach_count(C):
    seen = set()
    st = [C.out]
    while st:
        v = st.pop()
        if v in seen:
            continue
        seen.add(v)
        if C.kind[v] == 'gate':
            st.extend(C.data[v][1])
    return sum(1 for v in seen if C.kind[v] == 'gate')


def check(C, label, log, rmax_extra=2, cap=10):
    tt, xs, full = truth_table(C)
    dp = dp_all(C)
    D = dp[C.out]
    s = reach_count(C)
    ok = True
    ran = skipped = 0
    if not (s <= 2 ** D - 1):
        ok = False
        log.append(f'{label}: FAIL Cor A1 (i): s={s} > 2^D-1')
    for r in range(1, D + rmax_extra + 1):
        for tau in ('or', 'and'):
            try:
                U, out, D2, t, pairs = reduce(C, r, tau, cap)
            except OverflowError:
                skipped += 1
                continue
            ran += 1
            K = 2 ** (2 ** t)
            val = eval_U(U, xs, full)
            dep = depth_U(U)
            ng = len(U.typ)
            fanins = [len(U.ins[g]) for g in range(ng)]
            wires = sum(fanins)
            conds = {
                'function': val[out] == tt[C.out],
                'depth': dep[out] <= r + 1,
                'gatesA': ng <= (r - 1) * s * K + K + 1,
                'fanin': max(fanins[:out] + [0]) <= 2 ** t * K and fanins[out] <= K,
                'wiresA': wires <= ng * 2 ** t * K,
                'pairs': ng <= 1 + sum(2 ** len(X) for (X, _) in pairs.values()),
            }
            if C.n >= 2:
                # c = D / log2 n, so n^c = 2^D and n^(c/r) = 2^(D/r)
                nc = 2 ** D
                ncr = 2.0 ** (D / r)
                exact = ((r - 1) * (nc - 1) + 1) * K + 1
                lg = math.log2
                conds['A1ii_exact'] = ng <= exact
                conds['A1ii_bound'] = lg(exact) <= lg(r * nc + 1) + 2 * ncr + 1e-9
                if r * t <= D:
                    conds['A1ii_improved'] = lg(ng) <= lg(r * nc + 1) + ncr + 1e-9
                conds['A1iii'] = lg(wires) <= lg(r * nc + 1) + 1 + lg(ncr) + 4 * ncr + 1e-9 if wires else True
            bad = [k for k, v in conds.items() if not v]
            if bad:
                ok = False
                log.append(f'{label}: r={r} tau={tau} FAIL {bad} (D={D} s={s} t={t} gates={ng} wires={wires})')
    log.append(f'{label}: n={C.n} D={D} s={s} runs={ran} skipped={skipped} ok={ok}')
    print(log[-1], file=sys.stderr, flush=True)
    return ok, ran, skipped


def random_circ(rng, n, g, p_const=0.1, p_not=0.15, window=3, p_recent=0.8):
    C = Circ(n)
    leaves = []
    for i in range(n):
        leaves.append(C.lit(i, 1)); leaves.append(C.lit(i, 0))
    if rng.random() < 0.5:
        leaves.append(C.const(0)); leaves.append(C.const(1))
    nodes = list(leaves)
    for _ in range(g):
        def pick():
            if rng.random() < p_recent and len(nodes) > len(leaves):
                return rng.choice(nodes[max(len(leaves), len(nodes) - window):])
            if rng.random() < p_const and C.kind[-1] != 'lit' and any(C.kind[x] == 'const' for x in leaves):
                return rng.choice([x for x in leaves if C.kind[x] == 'const'])
            return rng.choice(nodes)
        if rng.random() < p_not:
            v = C.gate(0b01, [pick()])          # NOT: input 0 -> 1
        else:
            a = pick(); b = pick() if rng.random() > 0.05 else a
            v = C.gate(rng.randrange(16), [a, b])
        nodes.append(v)
    C.out = nodes[-1]
    return C


def tree(n, table):
    C = Circ(n)
    layer = [C.lit(i, 1) for i in range(n)]
    while len(layer) > 1:
        nxt = [C.gate(table, [layer[i], layer[i + 1]]) for i in range(0, len(layer) - 1, 2)]
        if len(layer) % 2:
            nxt.append(layer[-1])
        layer = nxt
    if C.kind[layer[0]] != 'gate':
        layer[0] = C.gate(0b10, [layer[0]])     # identity gate of fan-in 1
    C.out = layer[0]
    return C


def main():
    rng = random.Random(9122026)
    log = []
    allok = True
    tot_ran = tot_skip = cases = 0
    maxD = maxs = maxn = 0

    def run(C, label, **kw):
        nonlocal allok, tot_ran, tot_skip, cases, maxD, maxs, maxn
        ok, ran, sk = check(C, label, log, **kw)
        allok &= ok
        tot_ran += ran; tot_skip += sk; cases += 1
        if ran:
            maxD = max(maxD, dp_all(C)[C.out]); maxs = max(maxs, reach_count(C)); maxn = max(maxn, C.n)

    # smallest cases: one variable, one gate; constants; a gate with a repeated input
    C = Circ(1); x = C.lit(0, 1); C.out = C.gate(0b10, [x]); run(C, 'n=1 identity')
    C = Circ(1); x = C.lit(0, 1); C.out = C.gate(0b01, [x]); run(C, 'n=1 NOT gate')
    C = Circ(1); x = C.lit(0, 1); nx = C.lit(0, 0); C.out = C.gate(0b1000, [x, nx]); run(C, 'n=1 x AND not x (constant 0)')
    C = Circ(2); x = C.lit(0, 1); y = C.lit(1, 1); one = C.const(1); g = C.gate(0b0110, [x, y]); C.out = C.gate(0b1110, [g, one]); run(C, 'n=2 (x xor y) or 1 (constant 1)')
    C = Circ(2); x = C.lit(0, 1); g = C.gate(0b0110, [x, x]); C.out = C.gate(0b1001, [g, C.lit(1, 0)]); run(C, 'n=2 repeated input')
    # random circuits, shallow and deep
    for k in range(150):
        n = rng.randint(1, 8)
        g = rng.randint(1, 30)
        run(random_circ(rng, n, g), f'random #{k}')
    for k in range(120):
        n = rng.randint(2, 10)
        g = rng.randint(10, 40)
        run(random_circ(rng, n, g, window=2, p_recent=0.97), f'deep random #{k}')
    # trees: XOR (parity), AND, mixed
    for n in (2, 3, 4, 5, 7, 8, 9, 12, 16):
        run(tree(n, 0b0110), f'xor tree n={n}')
    for n in (4, 8, 13, 16):
        run(tree(n, 0b1000), f'and tree n={n}')
        run(tree(n, 0b0001), f'nor tree n={n}')
    log.append(f'cases={cases} (r,tau) runs={tot_ran} skipped (a block with > 10 arguments, or > 20000 gates)={tot_skip}')
    log.append(f'largest among cases that ran: n={maxn} D={maxD} s={maxs}')
    log.append(f'ALL OK: {allok}')
    print('\n'.join(log))
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main())
