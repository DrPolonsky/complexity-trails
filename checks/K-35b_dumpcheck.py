"""K-35, second run (run 379). Checks that the depth of every tree written by
checks/K-35b_dump.py (its RES lines) equals the value of the table of method 1.

Usage: python3 K-35b_dumpcheck.py TABLE_LOG DUMP_LOG
"""
import sys


def main():
    t = {}
    for ln in open(sys.argv[1]):
        if ln.startswith("| ") and "orbit" not in ln and "---" not in ln:
            c = [x.strip() for x in ln.split("|")[1:-1]]
            t[(c[2], c[3])] = (c[11], c[12])
    ok = bad = 0
    for ln in open(sys.argv[2]):
        if ln.startswith("RES"):
            p = ln.split()
            v = t[(p[3], p[4])][int(p[5])]
            if v == p[6]:
                ok += 1
            else:
                bad += 1
                print("MISMATCH", ln.strip(), "table:", v)
    print(f"trees whose depth equals the table: {ok}; mismatches: {bad}")


if __name__ == "__main__":
    main()
