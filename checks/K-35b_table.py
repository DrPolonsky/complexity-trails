"""K-35, second run (run 379). Builds the tables of the note from the logs of
checks/K-35b_driver.py.

Usage: python3 K-35b_table.py m n LOG
Prints one markdown row per orbit: the orbit, its size, the pair run (f, g), whether
the orbit holds a pair with f in {AND_m, OR_m} (column A), D(f), D(g), L(f), D(f)+D(g),
the bound of GA1-A (where A), the bound of GA1-B (real; rounded up), c_all, c_H, and
the verdicts.
"""
import importlib.util, math, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("drv", os.path.join(here, "K-35b_driver.py"))
drv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(drv)


def main():
    m, n, logs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]
    orbs = drv.orbits(m, n)
    andor = {1 << ((1 << m) - 1), (1 << (1 << m)) - 2}
    pat = re.compile(r"orbit\s+(\d+) \(size\s+(\d+)\) f=\s*(\d+) g=\s*(\d+) D\(f\)=(\d+) D\(g\)=(\d+) L\(f\)=(\d+) sum=(\d+) all=(-?\d+) H=(-?\d+)")
    und = re.compile(r"UNDECIDED lb_all=(\d+) lb_H=(\d+)(?: ub_all=(-?\d+) ub_H=(-?\d+))?")
    info = {}  # orbit -> dict; a later log refines an earlier one
    for log in logs:
        for ln in open(log):
            mt = pat.search(ln)
            if not mt:
                continue
            oi = int(mt.group(1))
            size, f, g, Df, Dg, Lf, s_, ca, ch = map(int, mt.groups()[1:10])
            u = und.search(ln)
            la, lh = (int(u.group(1)), int(u.group(2))) if u else (ca, ch)
            ua = int(u.group(3)) if u and u.group(3) else -1
            uh = int(u.group(4)) if u and u.group(4) else -1
            cur = info.setdefault(oi, dict(size=size, f=f, g=g, Df=Df, Dg=Dg, Lf=Lf, s=s_, val={}))
            for key, c, lo, up in (("all", ca, la, ua), ("H", ch, lh, uh)):
                if c == -9:
                    continue  # mode not run in this log
                old = cur["val"].get(key)
                new = (c, c) if c >= 0 else (lo, up if up >= 0 else None)
                if old is None:
                    cur["val"][key] = new
                else:
                    lo2 = max(old[0], new[0])
                    ups = [x for x in (old[1], new[1]) if x is not None]
                    cur["val"][key] = (lo2, min(ups) if ups else None)
    print("| orbit | size | $f$ | $g$ | A | $D(f)$ | $D(g)$ | $L(f)$ | $D(f)+D(g)$ | GA1-A | GA1-B | $c_{\\rm all}$ | $c_{\\mathcal H}$ | verdict |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    stats = dict(exact=0, undecided=0, below=0, saving=0, gap=[])
    seen = set()
    for oi in sorted(info):
        seen.add(oi)
        it = info[oi]
        size, f, g, Df, Dg, Lf, s = it["size"], it["f"], it["g"], it["Df"], it["Dg"], it["Lf"], it["s"]
        va, vh = it["val"]["all"], it["val"]["H"]
        va = (max(va[0], vh[0]), va[1])  # c_all >= c_H: a protocol legal on all pairs is legal on H
        ca = va[0] if va[1] == va[0] else -1
        ch = vh[0] if vh[1] == vh[0] else -1
        A = any(p[0] in andor for p in orbs[oi])
        ga1a = Df + Dg if A else None
        b_real = math.log2((Lf + 2) / 3) + Dg
        b_int = drv.ceil_ga1b(Lf) + Dg
        verdict = []
        if ca < 0 or ch < 0:
            fmt = lambda v: str(v[0]) if v[0] == v[1] else (f"$\\ge{v[0]}$, $\\le{v[1]}$" if v[1] is not None else f"$\\ge{v[0]}$, $\\le{s}$ (derived)")
            sa, sh = fmt(va), fmt(vh)
            verdict.append("not decided (bounds)")
            if vh[0] >= b_int:
                verdict.append("GA1-B holds here")
            if vh[0] >= s:
                verdict.append("no saving")
            stats["undecided"] += 1
        else:
            sa, sh = str(ca), str(ch)
            stats["exact"] += 1
            if (ga1a is not None and ch < ga1a) or ch < b_int:
                verdict.append("BELOW A LEMMA")
                stats["below"] += 1
            if ca < s or ch < s:
                verdict.append("saving")
                stats["saving"] += 1
            stats["gap"].append(ch - b_real)
            if ch > b_int:
                verdict.append(f"above the rounded GA1-B by {ch - b_int}; gap {ch - b_real:.3f}")
            elif ch > b_real + 1e-9:
                verdict.append(f"equal to the rounded GA1-B; gap {ch - b_real:.3f}")
            elif ch >= b_int:
                verdict.append("equal to GA1-B")
        print(f"| {oi} | {size} | {f} | {g} | {'yes' if A else 'no'} | {Df} | {Dg} | {Lf} | {s} | {ga1a if ga1a is not None else '-'} | {b_real:.3f}; {b_int} | {sa} | {sh} | {'; '.join(verdict)} |")
    print()
    print(f"orbits in the log: {len(seen)} of {len(orbs)}; exact: {stats['exact']}; not decided: {stats['undecided']}; "
          f"below a lemma: {stats['below']}; with a saving: {stats['saving']}; largest gap: {max(stats['gap']) if stats['gap'] else 0:.3f}")


if __name__ == "__main__":
    main()
