#!/usr/bin/env python3
"""The chair's helper for e2/BOARD.md. Standard library only.

  chair_board.py status <ID> <text>      set the status cell of the issue's row
  chair_board.py log <run> <issue> <role> <hand-in> <result>   append a run-log row
  chair_board.py logset <run> <result>   set the result cell of a run-log row
  chair_board.py show <ID>               print the issue's row

No text may contain "|". The run log must be the last table of the file.
Run from the repository root. Only a chair uses it (rule 7 of CLAUDE.md).
"""
import sys
from pathlib import Path

BOARD = Path("e2/BOARD.md")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def main():
    cmd, args = sys.argv[1], sys.argv[2:]
    for a in args:
        assert "|" not in a, "no '|' in a cell"
    lines = BOARD.read_text(encoding="utf-8").split("\n")
    log_at = max(n for n, l in enumerate(lines) if l.startswith("## Run log"))
    if cmd in ("status", "show"):
        hits = [n for n in range(log_at) if lines[n].startswith(f"| {args[0]} |")]
        assert len(hits) == 1, f"{args[0]}: {len(hits)} rows"
        n = hits[0]
        c = cells(lines[n])
        assert len(c) == 5, f"{args[0]}: {len(c)} cells"
        if cmd == "show":
            print(lines[n])
            return
        old, c[4] = c[4], args[1]
        lines[n] = "| " + " | ".join(c) + " |"
        print(f"status of {args[0]} : {old[:80]} -> {args[1][:80]}")
    elif cmd == "log":
        assert len(args) == 5
        assert not any(l.startswith(f"| {args[0]} |") for l in lines[log_at:]), "run exists"
        end = len(lines)
        while lines[end - 1] == "":
            end -= 1
        assert lines[end - 1].startswith("| "), "the run log must end the file"
        lines[end:end] = ["| " + " | ".join(args) + " |"]
        print(f"logged run {args[0]}")
    elif cmd == "logset":
        hits = [n for n in range(log_at, len(lines)) if lines[n].startswith(f"| {args[0]} |")]
        assert len(hits) == 1, f"run {args[0]}: {len(hits)} rows"
        c = cells(lines[hits[0]])
        assert len(c) == 5
        c[4] = args[1]
        lines[hits[0]] = "| " + " | ".join(c) + " |"
        print(f"run {args[0]} result set")
    else:
        raise SystemExit(__doc__)
    BOARD.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
