"""K-35, repair run (run 383). The grouping table of the note, section 4.2: the orbits of
a table log of checks/K-35b_table.py grouped by (D(f), L(f)), with the gap
c_H - (log2((L(f)+2)/3) + D(g)) of each group and the number of orbits.
It replaces the short script typed by hand in run 379, which was not filed.

Usage: python3 K-35b_group.py TABLE_LOG
"""
import math, sys
from collections import defaultdict


def main():
    groups = defaultdict(set)
    count = defaultdict(int)
    for ln in open(sys.argv[1]):
        if not ln.startswith("| ") or "orbit" in ln or "---" in ln:
            continue
        c = [x.strip() for x in ln.split("|")[1:-1]]
        Df, Dg, Lf, ch = int(c[5]), int(c[6]), int(c[7]), c[12]
        if not ch.isdigit():
            print("not exact:", c[0])
            continue
        gap = int(ch) - (math.log2((Lf + 2) / 3) + Dg)
        groups[(Df, Lf)].add(round(gap, 3))
        count[(Df, Lf)] += 1
    print("| D(f), L(f) | GA1-B minus D(g) | gap | orbits |")
    for k in sorted(groups):
        print(f"| {k[0]}, {k[1]} | {math.log2((k[1] + 2) / 3):.3f} | {sorted(groups[k])} | {count[k]} |")
    print(f"groups: {len(groups)}; orbits: {sum(count.values())}; groups with more than one gap value: "
          f"{sum(1 for k in groups if len(groups[k]) > 1)}")


if __name__ == "__main__":
    main()
