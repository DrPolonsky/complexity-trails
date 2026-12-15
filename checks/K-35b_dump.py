"""K-35, second run (run 379). Writes the protocol trees found by checks/K-35b_arena.c
in the format read by checks/K-35b_eval.py.

Usage: python3 K-35b_dump.py BINARY OUT m n dmax f g [f g ...]
For every pair and both modes (mode H only if the environment variable K35B_ONLY_H is
set) it runs the search up to dmax and writes the tree of
least depth as a block "PAIR m n f g mode depth" ... "END".
"""
import os, subprocess, sys


def main():
    binary, outp = sys.argv[1], sys.argv[2]
    m, n, dmax = map(int, sys.argv[3:6])
    args = list(map(int, sys.argv[6:]))
    modes = (1,) if os.environ.get("K35B_ONLY_H") else (0, 1)  # K35B_ONLY_H: mode H only (run 383)
    inp = "".join(f"{m} {n} {f} {g} {mode} {dmax} 1\n" for f, g in zip(args[0::2], args[1::2]) for mode in modes)
    r = subprocess.run([binary], input=inp, capture_output=True, text=True)
    blocks, cur, hdr = [], None, None
    for ln in r.stdout.splitlines():
        if ln.startswith("RES"):
            p = ln.split()
            hdr = f"PAIR {p[1]} {p[2]} {p[3]} {p[4]} {p[5]} {p[6]}"
            print(ln)
        elif ln == "TREE":
            cur = [hdr]
        elif ln == "END":
            cur.append("END")
            blocks.append("\n".join(cur))
            cur = None
        elif cur is not None:
            cur.append(ln)
    with open(outp, "w") as fh:
        fh.write("\n".join(blocks) + "\n")
    print(f"{len(blocks)} trees written to {outp}")


if __name__ == "__main__":
    main()
