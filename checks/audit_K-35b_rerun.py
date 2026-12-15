"""Audit of K-35b (run 382): reruns the builder's programs (method 1, checks/K-35b_arena.c
through checks/K-35b_driver.py; method 2, checks/K-35b_second.py; the table builder) on the
parts named below and compares each output line with the filed logs.

Usage (from the root of the worktree, under the memory watch):
  python3 checks/audit_K-35b_rerun.py BUILD_DIR
BUILD_DIR must hold arena_w1, arena_w1_24, arena_w1_25 built from checks/K-35b_arena.c
with  cc -O2 -Wall -DW=1 -DLOGT=22|24|25 .
Parts rerun:
  run22 (all 196 pairs), run32 (all 89 orbits), run23 (all 59 orbits), run23c (all 4),
  run23b on 17 of its 28 orbits (2,5,6,7,8,10,15,16,22,25,26,27,28,30,32,38,45),
  run23d on 1 of its 7 orbits (48); method 2 on (2,2) (13 orbits) and on orbits 0 to 11
  of (3,2); the three tables from the filed logs.
"""
import os, subprocess, sys

B = sys.argv[1]


def run(cmd, env=None):
    e = dict(os.environ)
    e.pop("K35B_TOPFIRST", None); e.pop("K35B_BUDGET", None); e.pop("K35B_ONLY_H", None)
    e.update(env or {})
    return subprocess.run(cmd, capture_output=True, text=True, env=e).stdout.splitlines()


def lines(path, prefix):
    return [l.rstrip("\n") for l in open(path) if l.startswith(prefix)]


def cmp(name, new, filed_path, prefix, subset=False):
    filed = lines(filed_path, prefix)
    new = [l for l in new if l.startswith(prefix)]
    if subset:
        ok = all(l in filed for l in new)
    else:
        ok = new == filed
    print(f"{name}: {len(new)} lines '{prefix}' rerun; {'identical to' if ok else 'DIFFERENT FROM'} {filed_path}"
          f"{' (each rerun line found in the filed log)' if subset else ''}", flush=True)


D = "checks/K-35b_driver.py"
cmp("run22", run(["python3", D, "2", "2", f"{B}/arena_w1", "all"]), "checks/K-35b_run22.log", "RES")
cmp("run32", run(["python3", D, "3", "2", f"{B}/arena_w1_24", "reps"], {"K35B_TOPFIRST": "1", "K35B_BUDGET": "10000000"}),
    "checks/K-35b_run32.log", "RES")
cmp("run23", run(["python3", D, "2", "3", f"{B}/arena_w1_24", "reps"], {"K35B_BUDGET": "10000000"}),
    "checks/K-35b_run23.log", "RES")
cmp("run23c", run(["python3", D, "2", "3", f"{B}/arena_w1_25", "reps", "/dev/null", "46,49,55,57"],
                  {"K35B_ONLY_H": "1", "K35B_TOPFIRST": "1", "K35B_BUDGET": "60000000"}), "checks/K-35b_run23c.log", "RES")
cmp("run23b, 17 orbits", run(["python3", D, "2", "3", f"{B}/arena_w1_25", "reps", "/dev/null",
                             "2,5,6,7,8,10,15,16,22,25,26,27,28,30,32,38,45"],
                            {"K35B_TOPFIRST": "1", "K35B_BUDGET": "15000000"}), "checks/K-35b_run23b.log", "RES", subset=True)
cmp("run23d, orbit 48", run(["python3", D, "2", "3", f"{B}/arena_w1_25", "reps", "/dev/null", "48"],
                           {"K35B_ONLY_H": "1", "K35B_TOPFIRST": "1", "K35B_BUDGET": "100000000"}),
    "checks/K-35b_run23d.log", "RES", subset=True)
cmp("second22", run(["python3", "checks/K-35b_second.py", "2", "2"] + "1 1 1 3 1 6 1 7 2 1 2 3 2 6 3 1 3 3 3 6 6 1 6 3 6 6".split()),
    "checks/K-35b_second22.log", "SECOND")
first12 = []
for l in lines("checks/K-35b_second32.log", "SECOND")[:12]:
    d = dict(kv.split("=") for kv in l.split()[1:])
    first12 += [d["f"], d["g"]]
cmp("second32, orbits 0 to 11", run(["python3", "checks/K-35b_second.py", "3", "2"] + first12),
    "checks/K-35b_second32.log", "SECOND", subset=True)
for k, logs in (("22", ["checks/K-35b_run22.log"]), ("32", ["checks/K-35b_run32.log"]),
                ("23", ["checks/K-35b_run23.log", "checks/K-35b_run23b.log", "checks/K-35b_run23c.log", "checks/K-35b_run23d.log"])):
    new = run(["python3", "checks/K-35b_table.py", k[0], k[1]] + logs)
    filed = [l.rstrip("\n") for l in open(f"checks/K-35b_table{k}.log")]
    print(f"table{k}: rebuilt from the filed logs; {'identical' if new == filed else 'DIFFERENT'}", flush=True)
