#!/usr/bin/env python3
"""mem_watch.py -- a cheap watch on the memory of the team, for long Claude Code sessions.

Why. On 13 Dec 2026 the owner's machine (16 GB of RAM) went down twice with runs in
flight. The second time the team's processes held more than 50 GB, most of it in swap.
The owner's word: keep the memory of the team within 40 GB when possible; swap is fine.

What is measured. The "team" is the Claude Code process of the session and everything
it started. Agents live inside that process; their shells and jobs are its children.
The figure of a process is its memory footprint, the number that Activity Monitor
shows. It counts compressed and swapped pages. The resident size does not, and on a
machine that swaps it hides the problem.

Modes. All are local; no API tokens are spent by running them.

  line       One line: the team's figure, the largest job, the machine.
  top        The team's processes, largest first.
  prompt     UserPromptSubmit hook: the line, at each prompt of the owner.
  hook       PostToolUse hook: silent below the marks. At a mark it adds one short
             notice to the context of whoever made the tool call, chair or agent.
  run        Runs one job under a cap of its own:
                 python3 tools/mem_watch.py run --gb 8 --minutes 15 -- <command ...>
             The job is stopped when it passes its cap or its time limit. The machine
             is kept awake while it runs. One line at the end gives the peak.
             Exit status: the job's own; 137 if stopped for memory; 124 for time.
  guard      A loop that the chair starts in the background. When the team is over
             the cap it stops the largest job. It never stops Claude Code itself. If
             the session dies, it stops the jobs the session left behind, and ends.
  selftest   Checks the modes on small jobs, in a temporary folder.

The marks are set below, or by the environment variables named beside them.
macOS only: the footprint comes from proc_pid_rusage. Standard library only.
"""
import ctypes
import ctypes.util
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import time

# ---------------------------------------------------------------- configuration
GB = float(1 << 30)
TEAM_CAP_GB = float(os.environ.get("MEMWATCH_TEAM_CAP_GB", 40))        # the owner's figure
TEAM_NOTICE_GB = float(os.environ.get("MEMWATCH_TEAM_NOTICE_GB", 30))  # start nothing heavy
JOB_CAP_GB = float(os.environ.get("MEMWATCH_JOB_CAP_GB", 8))           # default cap of `run`
KILL_MIN_GB = float(os.environ.get("MEMWATCH_KILL_MIN_GB", 1))         # the guard spares smaller ones
GUARD_INTERVAL = float(os.environ.get("MEMWATCH_GUARD_INTERVAL", 2))   # seconds between readings
GUARD_STRIKES = int(os.environ.get("MEMWATCH_GUARD_STRIKES", 2))       # readings over the cap before it acts
GUARD_HOURS = float(os.environ.get("MEMWATCH_GUARD_HOURS", 12))        # the guard ends by itself
FRESH_SECONDS = 3.0            # a hook reuses a reading younger than this
GUARD_ALIVE_SECONDS = 15.0     # a guard reading older than this means: no guard
REPEAT_OVER_SECONDS = 60.0     # over the cap, repeat the notice at most this often
KILL_NEWS_SECONDS = 30.0       # a stopped job is announced for this long
DISK_LOW_GB = 20.0             # swap needs disk; say so below this

REC_FILE = "mem.json"
STATE_FILE = "mem_watch_state.json"
KILL_FILE = "mem_kills.log"


# ---------------------------------------------------------------- small helpers
def read_stdin_json():
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def claude_dir(data=None):
    forced = os.environ.get("MEMWATCH_DIR")
    if forced:
        os.makedirs(forced, exist_ok=True)
        return forced
    data = data or {}
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    mark = os.sep + ".wt" + os.sep                         # a copy in a team worktree: use the root
    if mark in here + os.sep:
        here = (here + os.sep).split(mark)[0]
    for cand in (os.environ.get("CLAUDE_PROJECT_DIR"), (data.get("workspace") or {}).get("project_dir"), here):
        if cand and os.path.isdir(cand):
            d = os.path.join(cand, ".claude")
            os.makedirs(d, exist_ok=True)
            return d
    d = os.path.join(os.getcwd(), ".claude")
    os.makedirs(d, exist_ok=True)
    return d


def write_json(path, obj):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".tmp_mem_")
    try:
        with os.fdopen(fd, "w") as f:
            json.dump(obj, f, indent=1)
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass


def read_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return None


def gb(nbytes):
    return (nbytes or 0) / GB


def clock(epoch):
    return time.strftime("%H:%M:%S", time.localtime(epoch))


# ---------------------------------------------------------------- reading the machine
class _RUsageInfoV0(ctypes.Structure):
    _fields_ = [("ri_uuid", ctypes.c_uint8 * 16),
                ("ri_user_time", ctypes.c_uint64), ("ri_system_time", ctypes.c_uint64),
                ("ri_pkg_idle_wkups", ctypes.c_uint64), ("ri_interrupt_wkups", ctypes.c_uint64),
                ("ri_pageins", ctypes.c_uint64), ("ri_wired_size", ctypes.c_uint64),
                ("ri_resident_size", ctypes.c_uint64), ("ri_phys_footprint", ctypes.c_uint64),
                ("ri_proc_start_abstime", ctypes.c_uint64), ("ri_proc_exit_abstime", ctypes.c_uint64)]


_LIBC = None


def footprint(pid):
    """Memory footprint of one process in bytes, or None when it cannot be read."""
    global _LIBC
    try:
        if _LIBC is None:
            _LIBC = ctypes.CDLL(ctypes.util.find_library("c") or "/usr/lib/libSystem.B.dylib", use_errno=True)
        info = _RUsageInfoV0()
        if _LIBC.proc_pid_rusage(ctypes.c_int(pid), ctypes.c_int(0), ctypes.byref(info)) != 0:
            return None
        return int(info.ri_phys_footprint)
    except Exception:
        return None


def ps_table():
    """pid -> {pid, ppid, rss (bytes), comm} for every process."""
    out = subprocess.run(["/bin/ps", "-axo", "pid=,ppid=,rss=,comm="], capture_output=True, text=True,
                         timeout=8).stdout
    procs = {}
    for line in out.splitlines():
        parts = line.split(None, 3)
        if len(parts) < 4:
            continue
        try:
            pid, ppid, rss = int(parts[0]), int(parts[1]), int(parts[2])
        except ValueError:
            continue
        procs[pid] = {"pid": pid, "ppid": ppid, "rss": rss * 1024, "comm": parts[3].strip()}
    return procs


def command_of(pid, width=110):
    try:
        out = subprocess.run(["/bin/ps", "-o", "command=", "-p", str(pid)], capture_output=True, text=True,
                             timeout=5).stdout.strip()
        out = " ".join(out.split())
        return out[:width] + ("..." if len(out) > width else "")
    except Exception:
        return "?"


def is_claude(proc):
    return os.path.basename((proc or {}).get("comm", "")) == "claude"


def ancestors(procs, pid):
    """pid and the chain of its parents, nearest first."""
    out, seen = [], set()
    while pid in procs and pid not in seen and pid > 1:
        seen.add(pid)
        out.append(pid)
        pid = procs[pid]["ppid"]
    return out


def find_roots(procs):
    """The Claude Code process of this session; failing that, every session on the machine."""
    forced = os.environ.get("MEMWATCH_ROOT_PID")
    if forced:
        return [int(forced)]
    top = None
    for pid in ancestors(procs, os.getpid()):
        if is_claude(procs[pid]):
            top = pid
    if top:
        return [top]
    return [p for p, r in procs.items() if is_claude(r) and not is_claude(procs.get(r["ppid"]))]


def descendants(procs, roots):
    """roots and everything below them."""
    kids = {}
    for p in procs.values():
        kids.setdefault(p["ppid"], []).append(p["pid"])
    out, seen, stack = [], set(), [r for r in roots if r in procs]
    while stack:
        pid = stack.pop()
        if pid in seen:
            continue
        seen.add(pid)
        out.append(pid)
        stack.extend(kids.get(pid, []))
    return out


def machine():
    rec = {"machine_gb": None, "swap_gb": None, "pressure": None, "disk_free_gb": None}
    try:
        out = subprocess.run(["/usr/sbin/sysctl", "-n", "hw.memsize", "vm.swapusage",
                              "kern.memorystatus_vm_pressure_level"], capture_output=True, text=True,
                             timeout=5).stdout.splitlines()
        rec["machine_gb"] = round(int(out[0]) / GB, 1)
        m = re.search(r"used = ([0-9.]+)([KMG])", out[1])
        if m:
            rec["swap_gb"] = round(float(m.group(1)) * {"K": 1 / 1048576.0, "M": 1 / 1024.0, "G": 1.0}[m.group(2)], 2)
        rec["pressure"] = {"1": "normal", "2": "warning", "4": "critical"}.get(out[2].strip(), out[2].strip())
    except Exception:
        pass
    try:
        st = os.statvfs(os.path.dirname(os.path.abspath(__file__)))
        rec["disk_free_gb"] = round(st.f_bavail * st.f_frsize / GB, 1)
    except Exception:
        pass
    return rec


def measure(procs=None, roots=None, with_machine=True):
    """One reading of the team."""
    procs = procs or ps_table()
    roots = roots if roots is not None else find_roots(procs)
    rows = []
    for pid in descendants(procs, roots):
        fp = footprint(pid)
        rows.append({"pid": pid, "bytes": fp if fp is not None else procs[pid]["rss"],
                     "comm": os.path.basename(procs[pid]["comm"]), "claude": is_claude(procs[pid]),
                     "root": pid in roots})
    rows.sort(key=lambda r: -r["bytes"])
    claude_b = sum(r["bytes"] for r in rows if r["claude"] or r["root"])
    jobs = [r for r in rows if not (r["claude"] or r["root"])]
    jobs_b = sum(r["bytes"] for r in jobs)
    team_b = claude_b + jobs_b
    fake = os.environ.get("MEMWATCH_FAKE_TEAM_GB")          # for the selftest only
    if fake:
        team_b = float(fake) * GB
    rec = {"written_at": time.time(), "roots": roots, "team_gb": round(gb(team_b), 2),
           "claude_gb": round(gb(claude_b), 2), "jobs_gb": round(gb(jobs_b), 2), "processes": len(rows),
           "cap_gb": TEAM_CAP_GB, "notice_gb": TEAM_NOTICE_GB, "top": []}
    for r in jobs[:3]:
        if r["bytes"] >= 0.1 * GB:
            rec["top"].append({"pid": r["pid"], "gb": round(gb(r["bytes"]), 2), "cmd": command_of(r["pid"])})
    if with_machine:
        rec.update(machine())
    rec["_rows"] = rows                                     # not written to disk
    return rec


def save(rec, by, cdir):
    path = os.path.join(cdir, REC_FILE)
    old = read_json(path) or {}
    out = {k: v for k, v in rec.items() if not k.startswith("_")}
    out["by"] = by
    out["guard_at"] = out["written_at"] if by == "guard" else old.get("guard_at")
    for k in ("machine_gb", "swap_gb", "pressure", "disk_free_gb"):   # a guard reads the machine less often
        if out.get(k) is None and old.get(k) is not None:
            out[k] = old[k]
    write_json(path, out)
    return out


def reading(cdir, max_age=FRESH_SECONDS):
    """A fresh reading: the saved one if it is young enough, else a new one."""
    rec = read_json(os.path.join(cdir, REC_FILE))
    if rec and time.time() - (rec.get("written_at") or 0) <= max_age and not os.environ.get("MEMWATCH_FAKE_TEAM_GB"):
        return rec
    return save(measure(), "hook", cdir)


def guard_on(rec):
    return bool(rec.get("guard_at")) and time.time() - rec["guard_at"] <= GUARD_ALIVE_SECONDS


def summary(rec):
    top = rec.get("top") or []
    job = ("largest job: pid %d, %.1f GB, %s" % (top[0]["pid"], top[0]["gb"], top[0]["cmd"])) if top else "no job above 0.1 GB"
    parts = ["team %.1f GB of %.0f (Claude Code %.1f, jobs %.1f; %s)"
             % (rec.get("team_gb") or 0, rec.get("cap_gb") or TEAM_CAP_GB, rec.get("claude_gb") or 0,
                rec.get("jobs_gb") or 0, job)]
    mach = []
    if rec.get("machine_gb") is not None:
        mach.append("machine %.0f GB RAM" % rec["machine_gb"])
    if rec.get("swap_gb") is not None:
        mach.append("swap %.1f GB" % rec["swap_gb"])
    if rec.get("pressure"):
        mach.append("pressure %s" % rec["pressure"])
    if rec.get("disk_free_gb") is not None and rec["disk_free_gb"] < DISK_LOW_GB:
        mach.append("DISK LOW: %.0f GB free" % rec["disk_free_gb"])
    if mach:
        parts.append(", ".join(mach))
    parts.append("guard on" if guard_on(rec) else "guard OFF (chair: start `python3 tools/mem_watch.py guard` in the background)")
    return " | ".join(parts)


# ---------------------------------------------------------------- stopping a job
def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def stop_pids(pids, grace=2.0):
    """SIGTERM, a short wait, then SIGKILL for whatever is left."""
    for pid in pids:
        try:
            os.kill(pid, signal.SIGTERM)
        except OSError:
            pass
    end = time.time() + grace
    while time.time() < end and any(alive(p) for p in pids):
        time.sleep(0.1)
    for pid in pids:
        if alive(pid):
            try:
                os.kill(pid, signal.SIGKILL)
            except OSError:
                pass


def stop_tree(root_pid):
    try:
        pids = descendants(ps_table(), [root_pid])
    except Exception:
        pids = [root_pid]
    stop_pids(list(reversed(pids)) or [root_pid])
    try:                                                   # anything started in the meantime
        late = [p for p in descendants(ps_table(), [root_pid]) if p != root_pid]
        if late:
            stop_pids(late, grace=0.5)
    except Exception:
        pass


def log_kill(cdir, entry):
    try:
        with open(os.path.join(cdir, KILL_FILE), "a") as f:
            f.write(json.dumps(entry) + "\n")
    except Exception:
        pass


def recent_kills(cdir, seconds):
    out = []
    try:
        with open(os.path.join(cdir, KILL_FILE)) as f:
            lines = f.readlines()[-20:]
        for line in lines:
            try:
                e = json.loads(line)
            except Exception:
                continue
            if time.time() - (e.get("at") or 0) <= seconds:
                out.append(e)
    except Exception:
        pass
    return out


def kill_text(e):
    why = {"team": "the team was at %.1f GB, over its cap of %.0f GB" % (e.get("team_gb") or 0, e.get("cap_gb") or TEAM_CAP_GB),
           "cap": "it passed its own cap of %.1f GB" % (e.get("cap_gb") or 0),
           "time": "it passed its time limit",
           "orphan": "the session that started it was gone"}.get(e.get("why"), e.get("why") or "?")
    return ("a job was stopped at %s: pid %s, %.1f GB, `%s`: %s. If it was yours: do not start it again as it "
            "was. Bound its memory (chunks, files on disk, numpy.memmap, a smaller case) or hand in partial "
            "with the stopping point." % (clock(e.get("at") or 0), e.get("pid"), e.get("gb") or 0, e.get("cmd"), why))


# ---------------------------------------------------------------- modes
def emit(event, text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}))


def mode_line():
    cdir = claude_dir()
    print("Memory: " + summary(save(measure(), "line", cdir)))
    return 0


def mode_top():
    rec = measure()
    print("Memory: " + summary(save(rec, "top", claude_dir())))
    for r in rec["_rows"][:25]:
        if r["bytes"] < 0.02 * GB:
            break
        tag = "claude" if (r["claude"] or r["root"]) else "job"
        print("  %7d  %6.2f GB  %-6s  %s" % (r["pid"], gb(r["bytes"]), tag, command_of(r["pid"], 100)))
    return 0


def mode_prompt():
    data = read_stdin_json()
    print("Memory at this prompt: " + summary(reading(claude_dir(data))))
    return 0


def mode_hook():
    data = read_stdin_json()
    event = data.get("hook_event_name") or "PostToolUse"
    cdir = claude_dir(data)
    rec = reading(cdir)
    state_path = os.path.join(cdir, STATE_FILE)
    state = read_json(state_path) or {}
    now = time.time()
    team = rec.get("team_gb") or 0.0
    notes = [kill_text(e) for e in recent_kills(cdir, KILL_NEWS_SECONDS)]

    tier = 2 if team >= TEAM_CAP_GB else 1 if team >= TEAM_NOTICE_GB else 0
    prev = int(state.get("tier") or 0)
    if tier < prev and team < 0.9 * (TEAM_CAP_GB if prev == 2 else TEAM_NOTICE_GB):
        prev = tier                                        # it fell well below the mark: arm again
    say = tier > prev or (tier == 2 and now - (state.get("said_at") or 0) >= REPEAT_OVER_SECONDS)
    if say:
        top = rec.get("top") or []
        job = ("Largest job: pid %d, %.1f GB, `%s`." % (top[0]["pid"], top[0]["gb"], top[0]["cmd"])) if top \
            else "No single job is large: Claude Code itself holds %.1f GB." % (rec.get("claude_gb") or 0)
        if tier == 2:
            notes.insert(0, "OVER THE CAP: the team holds %.1f GB, the cap is %.0f GB. %s Start nothing. "
                            "If the largest job is yours, stop it now and change the method; %s"
                         % (team, TEAM_CAP_GB, job,
                            "the guard stops it otherwise." if guard_on(rec) else "no guard is running."))
        else:
            notes.insert(0, "the team holds %.1f GB of its cap of %.0f GB. %s Start no heavy job now. If the "
                            "largest job is yours, bound it or stop it. Run jobs as "
                            "`python3 tools/mem_watch.py run --gb N -- <command>`."
                         % (team, TEAM_CAP_GB, job))
        state["said_at"] = now
    state["tier"] = max(tier, prev) if say or tier >= prev else prev
    write_json(state_path, state)
    if notes:
        emit(event, "MEMORY WATCH: " + " ALSO: ".join(notes))
    return 0


def parse_run(argv):
    cap, minutes, cmd = JOB_CAP_GB, None, None
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--":
            cmd = argv[i + 1:]
            break
        if a == "--gb" and i + 1 < len(argv):
            cap = float(argv[i + 1]); i += 2; continue
        if a == "--minutes" and i + 1 < len(argv):
            minutes = float(argv[i + 1]); i += 2; continue
        cmd = argv[i:]
        break
    return cap, minutes, cmd


def mode_run(argv):
    cap, minutes, cmd = parse_run(argv)
    if not cmd:
        print("usage: mem_watch.py run [--gb N] [--minutes M] -- <command ...>", file=sys.stderr)
        return 2
    if cap > TEAM_CAP_GB:
        print("mem_watch: a cap of %.1f GB is above the team's cap of %.0f GB. Ask the chair." % (cap, TEAM_CAP_GB),
              file=sys.stderr)
        return 2
    cdir = claude_dir()
    try:
        child = subprocess.Popen(cmd)
    except OSError as exc:
        print("mem_watch: cannot start the job: %s" % exc, file=sys.stderr)
        return 127
    awake = None
    if os.path.exists("/usr/bin/caffeinate"):
        try:
            awake = subprocess.Popen(["/usr/bin/caffeinate", "-i", "-w", str(child.pid)],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except OSError:
            awake = None

    def on_signal(signum, frame):
        stop_tree(child.pid)
        sys.exit(128 + signum)

    for s in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(s, on_signal)

    t0, peak, why, over_team = time.time(), 0, None, 0
    my_cmd = " ".join(cmd)[:110]
    while child.poll() is None:
        try:
            procs = ps_table()
            mine = descendants(procs, [child.pid])
            total = sum((footprint(p) or procs[p]["rss"]) for p in mine)
            peak = max(peak, total)
            if total > cap * GB:
                why = "cap"
            elif minutes and time.time() - t0 > minutes * 60:
                why = "time"
            else:
                rec = measure(procs, with_machine=False)
                others = max([r["bytes"] for r in rec["_rows"]
                              if not (r["claude"] or r["root"]) and r["pid"] not in mine] or [0])
                over_team = over_team + 1 if (rec["team_gb"] >= TEAM_CAP_GB and total >= others
                                              and total >= KILL_MIN_GB * GB) else 0
                if over_team >= GUARD_STRIKES:
                    why = "team"
            if why:
                entry = {"at": time.time(), "pid": child.pid, "gb": round(gb(total), 2), "cmd": my_cmd,
                         "why": why, "by": "run",
                         "cap_gb": TEAM_CAP_GB if why == "team" else cap}
                if why == "team":
                    entry["team_gb"] = rec["team_gb"]
                stop_tree(child.pid)
                log_kill(cdir, entry)
                break
        except Exception:
            pass
        time.sleep(0.5 if time.time() - t0 < 20 else 1.0)
    rc = child.wait()
    if awake is not None and awake.poll() is None:
        awake.terminate()
    secs = time.time() - t0
    if why == "cap":
        print("mem_watch: STOPPED at %.2f GB: over the cap of %.1f GB after %.0f s. Do not rerun it as it is. "
              "Bound the memory (chunks, files on disk, numpy.memmap, a smaller case), or hand in partial "
              "with the stopping point and ask the chair for a larger cap." % (gb(peak), cap, secs), file=sys.stderr)
        return 137
    if why == "team":
        print("mem_watch: STOPPED at %.2f GB after %.0f s: the team was over its cap of %.0f GB and this was "
              "its largest job. Wait until `python3 tools/mem_watch.py line` shows room, or bound the memory."
              % (gb(peak), secs, TEAM_CAP_GB), file=sys.stderr)
        return 137
    if why == "time":
        print("mem_watch: STOPPED after %.1f minutes, the time limit; peak %.2f GB." % (secs / 60.0, gb(peak)),
              file=sys.stderr)
        return 124
    print("mem_watch: peak %.2f GB of a cap of %.1f GB (read about once a second); %.0f s; exit %d"
          % (gb(peak), cap, secs, rc), file=sys.stderr)
    return rc if rc >= 0 else 128 - rc


def mode_guard(argv):
    hours = GUARD_HOURS
    if len(argv) >= 2 and argv[0] == "--hours":
        hours = float(argv[1])
    cdir = claude_dir()
    procs = ps_table()
    roots = find_roots(procs)
    if not roots:
        print("mem_watch guard: no Claude Code process found; nothing to guard.", file=sys.stderr)
        return 1
    me = set(ancestors(procs, os.getpid()))
    print("mem_watch guard: watching pid %s; cap %.0f GB; a reading every %.0f s; ends by itself after %.0f h"
          % (roots, TEAM_CAP_GB, GUARD_INTERVAL, hours), flush=True)
    end = time.time() + hours * 3600
    strikes, known, n = 0, {}, 0
    while time.time() < end:
        try:
            procs = ps_table()
            if not any(r in procs for r in roots):
                left = [p for p, comm in known.items() if p in procs and procs[p]["comm"] == comm and p not in me]
                for p in left:
                    log_kill(cdir, {"at": time.time(), "pid": p, "gb": round(gb(footprint(p) or procs[p]["rss"]), 2),
                                    "cmd": command_of(p), "why": "orphan", "by": "guard"})
                if left:
                    stop_pids(left)
                print("mem_watch guard: the session is gone; stopped %d jobs it left; ending." % len(left), flush=True)
                return 0
            rec = measure(procs, roots, with_machine=(n % 15 == 0))
            save(rec, "guard", cdir)
            known = {r["pid"]: procs[r["pid"]]["comm"] for r in rec["_rows"] if not (r["claude"] or r["root"])}
            strikes = strikes + 1 if rec["team_gb"] >= TEAM_CAP_GB else 0
            if strikes >= GUARD_STRIKES:
                victims = [r for r in rec["_rows"]
                           if not (r["claude"] or r["root"]) and r["pid"] not in me and r["bytes"] >= KILL_MIN_GB * GB]
                if victims:
                    v = victims[0]
                    entry = {"at": time.time(), "pid": v["pid"], "gb": round(gb(v["bytes"]), 2),
                             "cmd": command_of(v["pid"]), "why": "team", "by": "guard",
                             "team_gb": rec["team_gb"], "cap_gb": TEAM_CAP_GB}
                    stop_pids([v["pid"]])
                    log_kill(cdir, entry)
                    print("mem_watch guard: " + kill_text(entry), flush=True)
                strikes = 0
            n += 1
        except Exception as exc:                            # never die over one bad reading
            print("mem_watch guard: reading failed: %s" % exc, flush=True)
        time.sleep(GUARD_INTERVAL)
    print("mem_watch guard: time is up; ending. Chair: start it again.", flush=True)
    return 0


# ---------------------------------------------------------------- selftest
HOG = ("import os,sys,time\n"
       "mb=int(sys.argv[1]); hold=float(sys.argv[2]); step=float(sys.argv[3])\n"
       "blocks=[]\n"
       "for i in range(mb//50):\n"
       "    blocks.append(bytearray(os.urandom(1<<20))*50)\n"
       "    time.sleep(step)\n"
       "time.sleep(hold)\n")


def mode_selftest():
    me = os.path.abspath(__file__)
    ok = True

    def check(name, cond, detail=""):
        nonlocal ok
        print(("PASS  " if cond else "FAIL  ") + name + ((" :: " + str(detail)) if detail and not cond else ""))
        ok = ok and bool(cond)

    with tempfile.TemporaryDirectory() as d:
        env = dict(os.environ)
        env.update({"MEMWATCH_DIR": d, "MEMWATCH_ROOT_PID": str(os.getpid())})
        env.pop("MEMWATCH_FAKE_TEAM_GB", None)

        def run(args, extra=None, stdin="", timeout=60):
            e = dict(env)
            e.update(extra or {})
            p = subprocess.run([sys.executable, me] + args, input=stdin, text=True, capture_output=True,
                               env=e, timeout=timeout)
            return p.returncode, p.stdout.strip(), p.stderr.strip()

        fp = footprint(os.getpid())
        check("footprint of this process is read", fp is not None and fp > 1 << 20, fp)

        rc, out, err = run(["line"])
        check("line prints the team's figure", rc == 0 and out.startswith("Memory: team "), out + err)
        check("line wrote mem.json", os.path.exists(os.path.join(d, REC_FILE)))

        rc, out, err = run(["run", "--gb", "2", "--", sys.executable, "-c", HOG, "200", "1.5", "0"])
        m = re.search(r"peak ([0-9.]+) GB", err)
        check("run: a small job ends by itself, peak reported", rc == 0 and m and 0.12 <= float(m.group(1)) <= 0.8, err)

        rc, out, err = run(["run", "--gb", "0.3", "--", sys.executable, "-c", HOG, "1500", "20", "0.05"])
        check("run: a job over its cap is stopped, exit 137", rc == 137 and "STOPPED" in err and "over the cap" in err, err)

        rc, out, err = run(["run", "--minutes", "0.03", "--", "/bin/sleep", "30"])
        check("run: a job over its time limit is stopped, exit 124", rc == 124 and "time limit" in err, err)

        rc, out, err = run(["run", "--", "/bin/sh", "-c", "exit 3"])
        check("run: the job's exit status is passed on", rc == 3, (rc, err))

        rc, out, err = run(["run", "--gb", "999", "--", "/bin/sleep", "1"])
        check("run: a cap above the team's cap is refused", rc == 2 and "Ask the chair" in err, err)

        kills = recent_kills(d, 120)
        check("stopped jobs are in the kill log", len(kills) == 2 and {k["why"] for k in kills} == {"cap", "time"}, kills)

        hook_in = json.dumps({"hook_event_name": "PostToolUse", "tool_name": "Bash"})
        os.remove(os.path.join(d, KILL_FILE))
        rc, out, err = run(["hook"], stdin=hook_in)
        check("hook is silent below the marks", rc == 0 and out == "", out + err)
        rc, out, err = run(["hook"], {"MEMWATCH_FAKE_TEAM_GB": str(TEAM_NOTICE_GB + 1)}, stdin=hook_in)
        good = False
        try:
            j = json.loads(out)["hookSpecificOutput"]
            good = j["hookEventName"] == "PostToolUse" and "Start no heavy job" in j["additionalContext"]
        except Exception:
            pass
        check("hook gives the notice as JSON", rc == 0 and good, out + err)
        rc, out, err = run(["hook"], {"MEMWATCH_FAKE_TEAM_GB": str(TEAM_NOTICE_GB + 1)}, stdin=hook_in)
        check("the notice is given once", rc == 0 and out == "", out + err)
        rc, out, err = run(["hook"], {"MEMWATCH_FAKE_TEAM_GB": str(TEAM_CAP_GB + 1)}, stdin=hook_in)
        check("hook says when the team is over the cap", rc == 0 and "OVER THE CAP" in out, out + err)
        rc, out, err = run(["hook"], {"MEMWATCH_FAKE_TEAM_GB": str(TEAM_CAP_GB + 1)}, stdin=hook_in)
        check("over the cap is not repeated at once", rc == 0 and out == "", out + err)
        rc, out, err = run(["hook"], {"MEMWATCH_FAKE_TEAM_GB": "1"}, stdin=hook_in)
        rc, out, err = run(["hook"], {"MEMWATCH_FAKE_TEAM_GB": str(TEAM_NOTICE_GB + 1)}, stdin=hook_in)
        check("after a fall the notice is armed again", rc == 0 and "Start no heavy job" in out, out + err)

        rc, out, err = run(["prompt"], stdin=json.dumps({"hook_event_name": "UserPromptSubmit"}))
        check("prompt prints the line", rc == 0 and out.startswith("Memory at this prompt: team "), out + err)

        # the guard: a job of 0.6 GB under a team cap of 0.3 GB must be stopped; this process must live
        hog = subprocess.Popen([sys.executable, "-c", HOG, "600", "40", "0"])
        genv = dict(env)
        genv.update({"MEMWATCH_TEAM_CAP_GB": "0.3", "MEMWATCH_KILL_MIN_GB": "0.2", "MEMWATCH_GUARD_INTERVAL": "0.5"})
        guard = subprocess.Popen([sys.executable, me, "guard", "--hours", "0.006"], env=genv,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        t0 = time.time()
        while hog.poll() is None and time.time() - t0 < 20:
            time.sleep(0.2)
        stopped = hog.poll() is not None
        if not stopped:
            hog.kill()
        gout = guard.communicate(timeout=40)[0]
        check("guard stops the largest job over the team's cap", stopped and "a job was stopped" in gout, gout)
        check("guard spares its root and ends by itself", guard.returncode == 0 and "time is up" in gout, gout)
        rec = read_json(os.path.join(d, REC_FILE)) or {}
        check("guard leaves its reading in mem.json", rec.get("by") == "guard" and rec.get("guard_at"), rec)
        rc, out, err = run(["hook"], stdin=hook_in)
        check("hook announces the stopped job", rc == 0 and "a job was stopped" in out, out + err)

        # a dead session: the guard stops what it left behind
        shell = subprocess.Popen(["/bin/sh", "-c", "/bin/sleep 300 & echo $!; exec /bin/sleep 300"],
                                 stdout=subprocess.PIPE, text=True)
        orphan = int(shell.stdout.readline().strip())
        oenv = dict(env)
        oenv.update({"MEMWATCH_ROOT_PID": str(shell.pid), "MEMWATCH_GUARD_INTERVAL": "0.5"})
        guard = subprocess.Popen([sys.executable, me, "guard", "--hours", "0.01"], env=oenv,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        time.sleep(2.0)
        shell.kill()
        shell.wait()
        gout = guard.communicate(timeout=40)[0]
        time.sleep(0.3)
        check("guard stops the jobs of a dead session and ends", "the session is gone" in gout and not alive(orphan), gout)
        if alive(orphan):
            os.kill(orphan, signal.SIGKILL)

    print("selftest:", "all passed" if ok else "FAILURES")
    return 0 if ok else 1


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    try:
        if mode == "line":
            return mode_line()
        if mode == "top":
            return mode_top()
        if mode == "prompt":
            return mode_prompt()
        if mode == "hook":
            return mode_hook()
        if mode == "run":
            return mode_run(argv[2:])
        if mode == "guard":
            return mode_guard(argv[2:])
        if mode == "selftest":
            return mode_selftest()
    except Exception as exc:                                # a hook never breaks the session
        if mode in ("hook", "prompt"):
            return 0
        print("mem_watch error: %s" % exc, file=sys.stderr)
        return 1
    print(__doc__.split("Modes.")[0].strip(), file=sys.stderr)
    print("\nusage: mem_watch.py line | top | prompt | hook | run [--gb N] [--minutes M] -- <command> | guard | selftest",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
