"""K-35, second run (run 379). Compares the values of the second method
(checks/K-35b_second.py, lines "SECOND ...") with the table of method 1
(checks/K-35b_table.py output).

Usage: python3 K-35b_compare.py TABLE_LOG SECOND_LOG
"""
import re, sys


def main():
    m1 = {}
    for ln in open(sys.argv[1]):
        if ln.startswith("| ") and "orbit" not in ln and "---" not in ln:
            c = [x.strip() for x in ln.split("|")[1:-1]]
            if c[11].isdigit() and c[12].isdigit():
                m1[(int(c[2]), int(c[3]))] = (int(c[11]), int(c[12]))
    agree = dis = missing = 0
    for ln in open(sys.argv[2]):
        mt = re.match(r"SECOND m=\d+ n=\d+ f=(\d+) g=(\d+) all=(\S+) H=(\S+)", ln)
        if not mt:
            continue
        k = (int(mt.group(1)), int(mt.group(2)))
        v = (int(mt.group(3)), int(mt.group(4)))
        if k not in m1:
            missing += 1
            print("NOT EXACT IN METHOD 1", k, v)
        elif m1[k] == v:
            agree += 1
        else:
            dis += 1
            print("DISAGREE", k, "method 1:", m1[k], "method 2:", v)
    print(f"pairs with both methods: {agree + dis}; agree in both modes: {agree}; disagree: {dis}; not exact in method 1: {missing}")


if __name__ == "__main__":
    main()
