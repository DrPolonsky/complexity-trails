#!/usr/bin/env python3
"""
Exact De Morgan depth of small compositions, by SAT (Round 37, 13 Dec 2026).

Question.  For a kernel h on 3 bits, is D(h<>h) < 2 D(h)?  (h<>h is the block composition on 9 bits.)
The open cell of sheet K-15: does MAJ3<>MAJ3 (threshold 2 of 3, composed with itself) have a
formula of depth 5?  The clean formula has depth 6 and 25 leaves.

Model.  Fan-in 2 gates AND, OR; negations only at the leaves (literals x_p, not x_p); depth = longest
root-to-leaf path.  A formula of depth <= d is padded to the complete binary tree of depth d (a literal
l is replaced by l AND l), so "depth <= d" is: there are gate types for the 2^d - 1 inner nodes and one
literal for each of the 2^d leaves such that the root computes the target on all 2^n inputs.

Encoding.  Variables: gate type per inner node; one-hot literal per leaf; the value of every node on
every input.  Options, each of which keeps at least one solution whenever a solution exists:
  lex      : at every gate the truth table of the left child is lexicographically <= that of the right
             child (gates are commutative);
  root_or  : the root is an OR (only for self-dual targets: dualize a formula with an AND root);
  counts   : for a target invariant under a group of variable permutations given as "ordered blocks",
             the numbers of leaves per variable are sorted inside each block, and the block totals are
             sorted (apply a symmetry of the target, then re-sort children);
  minima   : every variable occurs at least once; given lower bounds on the number of leaves carried by
             sets of variables (rows and columns: Proposition 36.4).
The script first checks the encoder on targets with known depth, with the same options switched on.

Solver: CaDiCaL through python-sat.  Each instance runs in its own process with a wall-clock limit;
a result is "sat" (formula printed and re-verified on all inputs by a separate evaluator), "unsat",
or "timeout".
"""
import itertools
import json
import multiprocessing as mp
import sys
import time

LOGF = "tiny_square_depth.log"
RES = {"runs": []}
T00 = time.time()


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    with open(LOGF, "a") as fh:
        fh.write(s + "\n")


def lit_val(lit, x):
    return ((x >> (lit >> 1)) & 1) ^ (lit & 1)


def lit_name(lit, names):
    return ("~" if lit & 1 else "") + names[lit >> 1]


class Enc:
    def __init__(self):
        self.n = 0
        self.clauses = []

    def new(self):
        self.n += 1
        return self.n

    def add(self, *c):
        self.clauses.append(list(c))


def totalizer(E, xs):
    """Unary counter with both directions: out[k-1] <-> (at least k of xs are true)."""
    if len(xs) == 1:
        return [xs[0]]
    h = len(xs) // 2
    return merge(E, totalizer(E, xs[:h]), totalizer(E, xs[h:]))


def merge(E, a, b, cap=None):
    p, q = len(a), len(b)
    tot = p + q if cap is None else min(cap, p + q)
    o = [E.new() for _ in range(tot)]
    for i in range(p + 1):
        for j in range(q + 1):
            k = i + j
            # (a>=i and b>=j) -> o>=k
            if 1 <= k <= tot:
                cl = [o[k - 1]]
                if i >= 1:
                    cl.append(-a[i - 1])
                if j >= 1:
                    cl.append(-b[j - 1])
                E.add(*cl)
            # (a<=i and b<=j) -> o<=k   i.e.  not a>=i+1 and not b>=j+1 -> not o>=k+1
            if k + 1 <= tot:
                cl = [-o[k]]
                if i + 1 <= p:
                    cl.append(a[i])
                if j + 1 <= q:
                    cl.append(b[j])
                E.add(*cl)
    return o


def encode(table, nvars, d, lits, root_or=False, lex=True, blocks=None, minima=None, each_var=True, inputs=None):
    E = Enc()
    XS = list(range(1 << nvars)) if inputs is None else list(inputs)
    leaves = list(range(1 << d, 1 << (d + 1)))
    inner = list(range(1, 1 << d))
    t = {v: E.new() for v in inner}
    sel = {(l, a): E.new() for l in leaves for a in lits}
    val = {(v, x): E.new() for v in inner + leaves for x in XS}
    for l in leaves:
        E.add(*[sel[(l, a)] for a in lits])
        for i in range(len(lits)):
            for j in range(i + 1, len(lits)):
                E.add(-sel[(l, lits[i])], -sel[(l, lits[j])])
        for a in lits:
            s = sel[(l, a)]
            for x in XS:
                E.add(-s, val[(l, x)] if lit_val(a, x) else -val[(l, x)])
    for v in inner:
        a, b = 2 * v, 2 * v + 1
        T = t[v]
        for x in XS:
            V, A, B = val[(v, x)], val[(a, x)], val[(b, x)]
            E.add(-T, -V, A); E.add(-T, -V, B); E.add(-T, V, -A, -B)
            E.add(T, V, -A); E.add(T, V, -B); E.add(T, -V, A, B)
            E.add(V, -A, -B); E.add(-V, A, B)
    for x in XS:
        E.add(val[(1, x)] if table[x] else -val[(1, x)])
    if root_or:
        E.add(-t[1])
    if lex:
        for v in inner:
            a, b = 2 * v, 2 * v + 1
            prev = None
            for x in XS:
                A, B = val[(a, x)], val[(b, x)]
                e = E.new()
                if prev is None:
                    E.add(-A, B)
                    E.add(A, B, e); E.add(-A, -B, e)
                else:
                    E.add(-prev, -A, B)
                    E.add(-prev, A, B, e); E.add(-prev, -A, -B, e)
                prev = e
    if blocks is not None or minima is not None or each_var:
        # occurrence indicator of variable p at leaf l
        occ = {}
        for p in range(nvars):
            ps = [a for a in lits if a >> 1 == p]
            for l in leaves:
                if len(ps) == 1:
                    occ[(l, p)] = sel[(l, ps[0])]
                else:
                    y = E.new()
                    for a in ps:
                        E.add(-sel[(l, a)], y)
                    E.add(-y, *[sel[(l, a)] for a in ps])
                    occ[(l, p)] = y
        cnt = {p: totalizer(E, [occ[(l, p)] for l in leaves]) for p in range(nvars)}
        if each_var:
            for p in range(nvars):
                E.add(cnt[p][0])

        def group_counter(ps):
            c = cnt[ps[0]]
            for p in ps[1:]:
                c = merge(E, c, cnt[p], cap=len(leaves))
            return c

        def geq(a, b):       # count a >= count b
            for k in range(len(b)):
                if k < len(a):
                    E.add(-b[k], a[k])
                else:
                    E.add(-b[k])

        if blocks is not None:
            tots = []
            for blk in blocks:
                for i in range(len(blk) - 1):
                    geq(cnt[blk[i]], cnt[blk[i + 1]])
                tots.append(group_counter(blk))
            for i in range(len(tots) - 1):
                geq(tots[i], tots[i + 1])
        if minima is not None:
            for ps, m in minima:
                c = group_counter(list(ps))
                if m > len(c):
                    z = E.new(); E.add(z); E.add(-z)
                elif m >= 1:
                    E.add(c[m - 1])
    return E, t, sel, val, inner, leaves


def worker(q, table, nvars, d, lits, opts):
    try:
        from pysat.solvers import Solver
        opts = dict(opts)
        start = opts.pop("start_inputs", None)
        inputs = None if start is None else list(start)
        rounds = 0
        t0 = time.time()
        while True:
            rounds += 1
            E, t, sel, val, inner, leaves = encode(table, nvars, d, lits, inputs=inputs, **opts)
            name = None
            for cand in ("cadical195", "cadical153", "glucose4"):
                try:
                    s = Solver(name=cand, bootstrap_with=E.clauses)
                    name = cand
                    break
                except Exception:
                    continue
            ok = s.solve()
            out = {"status": "sat" if ok else "unsat", "solver": name, "vars": E.n, "clauses": len(E.clauses),
                   "rounds": rounds, "inputs_used": (1 << nvars) if inputs is None else len(inputs),
                   "total_s": round(time.time() - t0, 1)}
            if not ok:
                q.put(out)
                return
            m = set(x for x in s.get_model() if x > 0)
            gate = {v: ("and" if t[v] in m else "or") for v in inner}
            leaf = {l: [a for a in lits if sel[(l, a)] in m][0] for l in leaves}
            s.delete()
            bad = [x for x in range(1 << nvars) if evaluate(gate, leaf, d, x) != table[x]]
            if not bad:
                out["gate"] = gate
                out["leaf"] = leaf
                q.put(out)
                return
            have = set(inputs)
            step = max(1, len(bad) // 24)
            inputs = inputs + [x for x in bad[::step] if x not in have][:24]
    except Exception as ex:   # report, do not hang
        q.put({"status": "error", "error": repr(ex)[:300]})


def evaluate(gate, leaf, d, x):
    vals = {}
    for l in range(1 << d, 1 << (d + 1)):
        vals[l] = lit_val(leaf[l], x)
    for v in range((1 << d) - 1, 0, -1):
        a, b = vals[2 * v], vals[2 * v + 1]
        vals[v] = (a & b) if gate[v] == "and" else (a | b)
    return vals[1]


def show(gate, leaf, d, names, v=1):
    """Formula as a string, with the padding l AND l / l OR l removed."""
    if v >= (1 << d):
        return lit_name(leaf[v], names)
    a, b = show(gate, leaf, d, names, 2 * v), show(gate, leaf, d, names, 2 * v + 1)
    if a == b:
        return a
    op = " & " if gate[v] == "and" else " | "
    return "(" + a + op + b + ")"


def count_leaves(s):
    import re
    return len(re.findall(r"[A-Za-z_]\w*", s))


def run_batch(jobs, limit_s, par=2):
    """jobs: list of (label, table, nvars, d, lits, opts, names).  Runs up to `par` at a time."""
    results = {}
    pending = list(jobs)
    running = []
    while pending or running:
        while pending and len(running) < par:
            job = pending.pop(0)
            q = mp.Queue()
            p = mp.Process(target=worker, args=(q, job[1], job[2], job[3], job[4], job[5]))
            p.start()
            running.append((job, p, q, time.time()))
        time.sleep(0.5)
        still = []
        for job, p, q, t0 in running:
            label = job[0]
            out = None
            try:
                out = q.get_nowait()
            except Exception:
                pass
            if out is not None:
                p.join(5)
                if out["status"] == "sat":
                    gate = {int(k): v for k, v in out["gate"].items()}
                    leaf = {int(k): v for k, v in out["leaf"].items()}
                    bad = sum(1 for x in range(1 << job[2]) if evaluate(gate, leaf, job[3], x) != job[1][x])
                    out["verified_on_all_inputs"] = (bad == 0)
                    f = show(gate, leaf, job[3], job[6])
                    out["formula"] = f
                    out["leaves_after_unpadding"] = count_leaves(f)
                    out.pop("gate"); out.pop("leaf")
                out["label"] = label
                out["wall_s"] = round(time.time() - t0, 1)
                results[label] = out
                RES["runs"].append(out)
                say("  %-44s %-7s %6.1fs  %s" % (label, out["status"], out["wall_s"],
                    ("verified=%s leaves=%d  %s" % (out["verified_on_all_inputs"], out["leaves_after_unpadding"],
                                                    out["formula"])) if out["status"] == "sat" else out.get("error", "")))
            elif time.time() - t0 > limit_s:
                p.terminate(); p.join(5)
                out = {"label": label, "status": "timeout", "wall_s": round(time.time() - t0, 1)}
                results[label] = out
                RES["runs"].append(out)
                say("  %-44s timeout %6.1fs" % (label, out["wall_s"]))
            else:
                still.append((job, p, q, t0))
        running = still
        with open("tiny_square_depth.json", "w") as fh:
            json.dump(RES, fh, indent=1)
    return results


def table_of(fn, nvars):
    return [1 if fn(tuple((x >> p) & 1 for p in range(nvars))) else 0 for x in range(1 << nvars)]


def compose_table(h, m):
    """h: truth table on m bits (list of 2^m).  Returns the table of h<>h on m*m bits, variable (i,j) = bit i*m+j."""
    out = []
    for x in range(1 << (m * m)):
        a = 0
        for i in range(m):
            row = (x >> (i * m)) & ((1 << m) - 1)
            a |= h[row] << i
        out.append(h[a])
    return out


def all_lits(n):
    return list(range(2 * n))


def pos_lits(n):
    return list(range(0, 2 * n, 2))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    open(LOGF, "a").close()
    say("=== run started", time.strftime("%Y-%m-%d %H:%M:%S"), "stage:", which)
    maj3 = table_of(lambda b: sum(b) >= 2, 3)
    xor3 = table_of(lambda b: sum(b) % 2 == 1, 3)
    and3 = table_of(lambda b: sum(b) == 3, 3)
    t24 = table_of(lambda b: sum(b) >= 2, 4)
    n3 = ["a", "b", "c"]
    n4 = ["a", "b", "c", "d"]
    n9 = ["x%d%d" % (i, j) for i in range(3) for j in range(3)]
    F = compose_table(maj3, 3)
    rows = [[3 * i + j for j in range(3)] for i in range(3)]
    cols = [[3 * i + j for i in range(3)] for j in range(3)]
    full = dict(root_or=True, lex=True, blocks=rows, minima=[(r, 5) for r in rows] + [(c, 5) for c in cols])
    lexonly = dict(root_or=False, lex=True, blocks=None, minima=None)

    if which in ("all", "sanity"):
        say("== stage 0: encoder against known depths (options as stated)")
        jobs = [
            ("AND3 depth 1 (expect unsat)", and3, 3, 1, all_lits(3), lexonly, n3),
            ("AND3 depth 2 (expect sat)", and3, 3, 2, all_lits(3), lexonly, n3),
            ("MAJ3 depth 2 (expect unsat)", maj3, 3, 2, all_lits(3), dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 5)]), n3),
            ("MAJ3 depth 3 (expect sat)", maj3, 3, 3, all_lits(3), dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 5)]), n3),
            ("XOR3 depth 3 (expect unsat)", xor3, 3, 3, all_lits(3), dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 9)]), n3),
            ("XOR3 depth 4 (expect sat)", xor3, 3, 4, all_lits(3), dict(root_or=True, lex=True, blocks=[[0, 1, 2]], minima=[((0, 1, 2), 9)]), n3),
            ("T2of4 depth 2 (expect unsat)", t24, 4, 2, all_lits(4), dict(root_or=False, lex=True, blocks=[[0, 1, 2, 3]], minima=[((0, 1, 2, 3), 8)]), n4),
            ("T2of4 depth 3 (expect sat)", t24, 4, 3, all_lits(4), dict(root_or=False, lex=True, blocks=[[0, 1, 2, 3]], minima=[((0, 1, 2, 3), 8)]), n4),
            ("MAJ3<>MAJ3 depth 6, all options (expect sat)", F, 9, 6, all_lits(9), full, n9),
            ("MAJ3<>MAJ3 depth 6, monotone, all options", F, 9, 6, pos_lits(9), full, n9),
        ]
        r = run_batch(jobs, limit_s=(float(sys.argv[2]) if len(sys.argv) > 2 else 240.0))
        expect = {"AND3 depth 1 (expect unsat)": "unsat", "AND3 depth 2 (expect sat)": "sat",
                  "MAJ3 depth 2 (expect unsat)": "unsat", "MAJ3 depth 3 (expect sat)": "sat",
                  "XOR3 depth 3 (expect unsat)": "unsat", "XOR3 depth 4 (expect sat)": "sat",
                  "T2of4 depth 2 (expect unsat)": "unsat", "T2of4 depth 3 (expect sat)": "sat",
                  "MAJ3<>MAJ3 depth 6, all options (expect sat)": "sat",
                  "MAJ3<>MAJ3 depth 6, monotone, all options": "sat"}
        okall = all(r[k]["status"] == v for k, v in expect.items())
        RES["sanity_ok"] = okall
        say("   sanity:", "all as expected" if okall else "MISMATCH: " + str({k: r[k]["status"] for k in expect if r[k]["status"] != expect[k]}))

    if which in ("all", "main"):
        limit = float(sys.argv[2]) if len(sys.argv) > 2 else 600.0
        say("== stage 1: MAJ3<>MAJ3 at depth 5, limit %.0f s per instance" % limit)
        jobs = [
            ("MAJ3<>MAJ3 depth 5, monotone, all options", F, 9, 5, pos_lits(9), full, n9),
            ("MAJ3<>MAJ3 depth 5, general, all options", F, 9, 5, all_lits(9), full, n9),
        ]
        run_batch(jobs, limit_s=limit)

    if which in ("m5",):
        limit = float(sys.argv[2]) if len(sys.argv) > 2 else 240.0
        mins = [x for x in range(512) if F[x] and all(not F[x & ~(1 << p)] for p in range(9) if (x >> p) & 1)]
        maxs = [x for x in range(512) if not F[x] and all(F[x | (1 << p)] for p in range(9) if not (x >> p) & 1)]
        say("== stage m5: MAJ3<>MAJ3; %d minimal ones, %d maximal zeros; limit %.0f s per instance" % (len(mins), len(maxs), limit))
        pts = mins + maxs
        mono = dict(full); mono["start_inputs"] = pts
        gen = dict(full); gen["start_inputs"] = pts
        jobs = [
            ("d6 monotone, 54 points (expect sat)", F, 9, 6, pos_lits(9), mono, n9),
            ("d5 monotone, 54 points", F, 9, 5, pos_lits(9), mono, n9),
            ("d5 general, refinement from 54 points", F, 9, 5, all_lits(9), gen, n9),
            ("d6 general, refinement (expect sat)", F, 9, 6, all_lits(9), gen, n9),
        ]
        run_batch(jobs, limit_s=limit)

    RES["seconds"] = round(time.time() - T00, 1)
    with open("tiny_square_depth.json", "w") as fh:
        json.dump(RES, fh, indent=1)
    say("=== run finished after %.0f s" % (time.time() - T00))
