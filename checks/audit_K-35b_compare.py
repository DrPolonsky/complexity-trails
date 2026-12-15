"""Audit of K-35b (run 382): compares the auditor's own values (checks/audit_K-35b_search*.log)
with the tables of the note (checks/K-35b_table22.log, _table32.log, _table23.log), orbit by
orbit, using the auditor's own orbits (checks/audit_K-35b_DL.py). Also checks that the
auditor's values on all 196 pairs of (2,2) are constant on each orbit, and that the depth
stated in each filed tree (checks/K-35b_trees*.txt) is an exact value of the table for the
orbit of its pair and its mode.

Usage: python3 checks/audit_K-35b_compare.py   (from the root of the worktree)
"""
import glob, re, runpy

DL = runpy.run_path("checks/audit_K-35b_DL.py", run_name="audit_lib")


def table(m, n):
    rows = {}
    for ln in open(f"checks/K-35b_table{m}{n}.log"):
        if ln.startswith("| ") and "orbit" not in ln and "---" not in ln:
            c = [x.strip() for x in ln.split("|")[1:-1]]
            rows[int(c[0])] = (c[11], c[12])
    return rows


def bounds(cell):
    """table cell -> (lo, hi, hi_kind)"""
    if cell.isdigit():
        return int(cell), int(cell), "exact"
    lo = int(re.search(r"\\ge(\d+)", cell).group(1))
    hi = int(re.search(r"\\le(\d+)", cell).group(1))
    return lo, hi, "derived" if "derived" in cell else "search"


def main():
    mine = {}
    for path in sorted(glob.glob("checks/audit_K-35b_search*.log")):
        for ln in open(path):
            r = re.match(r"AUD m=(\d) n=(\d) f=(\d+) g=(\d+) mode=(\w+) (cost (\d+)|undecided: depths < (\d+) excluded)", ln)
            if r:
                key = (int(r[1]), int(r[2]), int(r[3]), int(r[4]), 0 if r[5] == "all" else 1)
                mine[key] = ("exact", int(r[7])) if r[7] else ("lb", int(r[8]))
    orb = {}
    for mn in ((2, 2), (2, 3), (3, 2)):
        for oi, o in enumerate(DL["orbits"](*mn)):
            for p in o:
                orb[(mn, p)] = oi
    tabs = {mn: table(*mn) for mn in ((2, 2), (2, 3), (3, 2))}
    agree = dis = 0
    for (m, n, f, g, mode), (kind, v) in sorted(mine.items()):
        oi = orb[((m, n), (f, g))]
        lo, hi, hk = bounds(tabs[(m, n)][oi][mode])
        if kind == "exact":
            ok = lo <= v <= hi
            what = f"mine {v}; table [{lo},{hi}] ({hk})"
        else:
            ok = v <= hi
            what = f"mine >= {v}; table [{lo},{hi}] ({hk})"
        agree += ok
        dis += not ok
        if (m, n) != (2, 2) or not ok:
            print(f"{'ok ' if ok else 'BAD'} ({m},{n}) f={f} g={g} orbit {oi} mode {'H' if mode else 'all'}: {what}")
    print(f"values compared: {agree + dis}; consistent with the table: {agree}; contradicting: {dis}")
    # orbit invariance of the auditor's own values on (2,2)
    by = {}
    for (m, n, f, g, mode), (kind, v) in mine.items():
        if (m, n) == (2, 2):
            by.setdefault((orb[((2, 2), (f, g))], mode), set()).add(v)
    # depth stated in each filed tree against the table value of its orbit
    tb = tm = 0
    for path in sorted(glob.glob("checks/K-35b_trees*.txt")):
        for ln in open(path):
            if ln.startswith("PAIR"):
                m, n, f, g, mode, d = map(int, ln.split()[1:])
                lo, hi, hk = bounds(tabs[(m, n)][orb[((m, n), (f, g))]][mode])
                tb += 1
                if not (hk == "exact" and lo == d):
                    tm += 1
                    print(f"TREE DEPTH NOT THE TABLE VALUE: {path} {ln.strip()} table [{lo},{hi}] ({hk})")
    print(f"filed trees: {tb}; depth equal to an exact value of the table: {tb - tm}; other: {tm}")
    print(f"(2,2): own values on {sum(1 for k in mine if k[:2] == (2, 2))} (pair, mode); "
          f"orbits x modes with non-constant own values: {sum(1 for s in by.values() if len(s) > 1)} of {len(by)}")


if __name__ == "__main__":
    main()
