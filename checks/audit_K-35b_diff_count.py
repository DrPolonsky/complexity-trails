"""Audit of K-35b, diff read (run 386). Counts, from the files, the exact values of the
three tables (one pair per orbit and mode) and the filed trees, and checks that the trees
and the exact values match one to one: each tree is for the representative pair of its
orbit, its mode, at the exact depth of the table; each exact value has one tree.
Orbits: the auditor's own code (checks/audit_K-35b_DL.py).

Usage: python3 checks/audit_K-35b_diff_count.py   (from the root of the worktree)
"""
import glob, runpy

DL = runpy.run_path("checks/audit_K-35b_DL.py", run_name="audit_lib")


def main():
    exact = {}
    for (m, n) in ((2, 2), (3, 2), (2, 3)):
        orbs = DL["orbits"](m, n)
        for ln in open(f"checks/K-35b_table{m}{n}.log"):
            if ln.startswith("| ") and "orbit" not in ln and "---" not in ln:
                c = [x.strip() for x in ln.split("|")[1:-1]]
                oi, f, g = int(c[0]), int(c[2]), int(c[3])
                assert orbs[oi][0] == (f, g)
                for mode, cell in ((0, c[11]), (1, c[12])):
                    if cell.isdigit():
                        exact[(m, n, f, g, mode)] = int(cell)
    for mn in ((2, 2), (3, 2), (2, 3)):
        k = [v for v in exact if v[:2] == mn]
        print(f"exact values {mn}: {len(k)} (mode all {sum(1 for v in k if v[4] == 0)}, mode H {sum(1 for v in k if v[4] == 1)})")
    print(f"exact values in all: {len(exact)}")
    trees = {}
    dup = 0
    for path in sorted(glob.glob("checks/K-35b_trees*.txt")):
        cnt = 0
        for ln in open(path):
            if ln.startswith("PAIR"):
                m, n, f, g, mode, d = map(int, ln.split()[1:])
                key = (m, n, f, g, mode)
                if key in trees:
                    dup += 1
                trees[key] = (d, path)
                cnt += 1
        print(f"{path}: {cnt} trees")
    print(f"trees in all: {sum(1 for _ in trees)} distinct (pair, mode); duplicates: {dup}")
    no_tree = [k for k in exact if k not in trees]
    no_value = [k for k in trees if k not in exact]
    wrong = [k for k in trees if k in exact and trees[k][0] != exact[k]]
    print(f"exact values with no tree: {len(no_tree)} {no_tree}")
    print(f"trees for no exact value: {len(no_value)} {no_value}")
    print(f"trees whose depth differs from the exact value: {len(wrong)} {wrong}")


if __name__ == "__main__":
    main()
