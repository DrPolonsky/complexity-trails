"""K-35, repair run (run 383). Compares D and L of checks/K-35b_driver.py with the audited
sheet notes/k/K-30-tiny-squares.md, section 2 (the table of the 10 NPN classes, lines
210 to 221 as filed on 14 Dec 2026, read in full).

The rows below are transcribed by hand from that table: for each NPN row, the
representatives of its G-classes (truth tables, bit x of the integer is h(x)), and D(h),
L(h). 39 representatives. Same truth-table convention as K-35b_driver.py.
"""
import importlib.util, os

K30 = [  # (representatives, D, L)
    ([1, 2, 8, 128], 2, 3),
    ([7, 11, 14, 42, 138, 168], 2, 3),
    ([27, 46, 172], 2, 4),
    ([6, 9, 40, 130], 3, 5),
    ([23, 43, 142, 232], 3, 5),
    ([25, 26, 44, 62, 110, 152], 3, 5),
    ([24, 126], 3, 6),
    ([30, 45, 106, 154], 3, 6),
    ([22, 41, 104, 134], 4, 8),
    ([105, 150], 4, 10),
]

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("drv", os.path.join(here, "K-35b_driver.py"))
drv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(drv)


def main():
    D3, L3 = drv.depth_table(3), drv.size_table(3)
    n = agree = 0
    for reps, d, l in K30:
        for t in reps:
            n += 1
            ok = D3[t] == d and L3[t] == l
            agree += ok
            print(f"h={t:3d}: K-30 D={d} L={l}; K-35b D={D3[t]} L={L3[t]} {'agree' if ok else 'DISAGREE'}")
    print(f"representatives: {n}; agree in D and L: {agree}; disagree: {n - agree}")


if __name__ == "__main__":
    main()
