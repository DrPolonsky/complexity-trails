#!/usr/bin/env python3
"""usage_watch.py -- a cheap watch on plan usage for long Claude Code sessions.

Two small jobs, both local (no API tokens are spent by running them):

  statusline   Claude Code calls this as the status line command. It receives the
               session JSON on stdin, saves the usage figures to
               .claude/usage.json, and prints one line for the status bar.

  hook         Claude Code calls this as a PostToolUse (or PostToolBatch) hook.
               It reads .claude/usage.json and stays silent unless a threshold
               was crossed. Then it adds one short line to the model's context
               telling it to checkpoint, or to checkpoint and stop.

  prompt       Optional UserPromptSubmit hook: prints a one-line usage summary
               that is added to the context each time the operator sends a prompt.

  selftest     Runs the three modes on mock input in a temporary folder.

Data source: the status line JSON fields rate_limits.five_hour, rate_limits.seven_day
and cost.total_cost_usd. The rate_limits object is present only for claude.ai Pro
and Max subscribers (or behind a gateway that sets a spend limit), and only after
the first API response of a session. When it is absent this watch has no data. The
hook then says so once and stays quiet; /usage remains the authority.

Thresholds are percentages of the window that are USED. Edit them here, or set the
environment variables named beside them.
"""
import json
import os
import sys
import tempfile
import time

# ---------------------------------------------------------------- configuration
FIVE_HOUR_CHECKPOINT = float(os.environ.get("PIH_5H_CHECKPOINT", 90))   # commit, continue
FIVE_HOUR_STOP = float(os.environ.get("PIH_5H_STOP", 95))               # commit, report, stop
SEVEN_DAY_CHECKPOINT = float(os.environ.get("PIH_7D_CHECKPOINT", 80))
SEVEN_DAY_STOP = float(os.environ.get("PIH_7D_STOP", 85))               # owner, 14 Dec 2026: 85 for the week to 20 Dec (was 95); ops/LOAD.md
SESSION_USD_STOP = os.environ.get("PIH_SESSION_USD_STOP")               # e.g. "40"; unset = off
STALE_SECONDS = 20 * 60        # usage.json older than this is treated as "no data"
REPEAT_STOP_SECONDS = 5 * 60   # at the stop tier, repeat the line at most this often

USAGE_FILE = "usage.json"
STATE_FILE = "usage_watch_state.json"


# ---------------------------------------------------------------- helpers
def read_stdin_json():
    try:
        raw = sys.stdin.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}


def project_dir(data):
    for cand in (
        os.environ.get("CLAUDE_PROJECT_DIR"),
        (data.get("workspace") or {}).get("project_dir"),
        data.get("cwd"),
        os.getcwd(),
    ):
        if cand and os.path.isdir(cand):
            return cand
    return os.getcwd()


def claude_dir(data):
    d = os.path.join(project_dir(data), ".claude")
    os.makedirs(d, exist_ok=True)
    return d


def write_json(path, obj):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".tmp_usage_")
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


def num(x):
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def clock(epoch):
    if not epoch:
        return "?"
    lt = time.localtime(epoch)
    fmt = "%H:%M" if time.localtime().tm_yday == lt.tm_yday else "%a %H:%M"
    return time.strftime(fmt, lt)


def window(rate, key):
    w = (rate or {}).get(key) or {}
    return {"used": num(w.get("used_percentage")), "resets_at": num(w.get("resets_at"))}


def summary(rec):
    parts = []
    if rec.get("model"):
        parts.append(str(rec["model"]))
    for key, label in (("five_hour", "5h"), ("seven_day", "7d")):
        w = rec.get(key) or {}
        if w.get("used") is not None:
            parts.append("%s %.0f%% (resets %s)" % (label, w["used"], clock(w.get("resets_at"))))
    if rec.get("context_used") is not None:
        parts.append("ctx %.0f%%" % rec["context_used"])
    if rec.get("session_usd") is not None:
        parts.append("$%.2f" % rec["session_usd"])
    if not any(((rec.get(k) or {}).get("used") is not None) for k in ("five_hour", "seven_day")):
        parts.append("plan usage: no data")
    return " | ".join(parts)


# ---------------------------------------------------------------- modes
def mode_statusline():
    data = read_stdin_json()
    rate = data.get("rate_limits") or {}
    rec = {
        "written_at": time.time(),
        "model": (data.get("model") or {}).get("display_name"),
        "five_hour": window(rate, "five_hour"),
        "seven_day": window(rate, "seven_day"),
        "session_usd": num((data.get("cost") or {}).get("total_cost_usd")),
        "context_used": num((data.get("context_window") or {}).get("used_percentage")),
    }
    try:
        write_json(os.path.join(claude_dir(data), USAGE_FILE), rec)
    except Exception:
        pass
    print(summary(rec))
    return 0


def tier_of(used, checkpoint, stop):
    if used is None:
        return 0
    if used >= stop:
        return 2
    if used >= checkpoint:
        return 1
    return 0


def emit(event, text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}))


def mode_hook():
    data = read_stdin_json()
    event = data.get("hook_event_name") or "PostToolUse"
    cdir = claude_dir(data)
    rec = read_json(os.path.join(cdir, USAGE_FILE))
    state_path = os.path.join(cdir, STATE_FILE)
    state = read_json(state_path) or {}
    now = time.time()

    fresh = bool(rec) and (now - (rec.get("written_at") or 0) <= STALE_SECONDS)
    has_data = fresh and any(((rec.get(k) or {}).get("used") is not None) for k in ("five_hour", "seven_day"))
    if not has_data:
        # Say so once per day, then stay quiet. A silent watch with no data would be worse.
        if now - (state.get("nodata_said_at") or 0) > 24 * 3600:
            state["nodata_said_at"] = now
            write_json(state_path, state)
            emit(event, "USAGE WATCH: no plan-usage data is available (status line not running, "
                        "no API response yet, or this plan does not report rate limits). "
                        "Do not rely on this watch. Ask the operator to check /usage at each checkpoint.")
        return 0

    lines = []
    worst = 0
    for key, label, cp, stop in (
        ("five_hour", "5-hour window", FIVE_HOUR_CHECKPOINT, FIVE_HOUR_STOP),
        ("seven_day", "7-day window", SEVEN_DAY_CHECKPOINT, SEVEN_DAY_STOP),
    ):
        w = rec.get(key) or {}
        used, resets = w.get("used"), w.get("resets_at")
        tier = tier_of(used, cp, stop)
        prev = state.get(key) or {}
        # A new window (different reset time) re-arms the tiers.
        if prev.get("resets_at") != resets:
            prev = {"resets_at": resets, "tier": 0, "said_at": 0}
        say = tier > (prev.get("tier") or 0)
        if tier == 2 and not say and now - (prev.get("said_at") or 0) >= REPEAT_STOP_SECONDS:
            say = True
        if say:
            lines.append((tier, "%s %.0f%% used, resets %s" % (label, used, clock(resets))))
            prev["said_at"] = now
        prev["tier"] = max(tier, prev.get("tier") or 0) if prev.get("resets_at") == resets else tier
        state[key] = prev
        worst = max(worst, tier if say else 0)

    if SESSION_USD_STOP and rec.get("session_usd") is not None:
        try:
            limit = float(SESSION_USD_STOP)
            if rec["session_usd"] >= limit and now - (state.get("usd_said_at") or 0) >= REPEAT_STOP_SECONDS:
                lines.append((2, "session cost $%.2f reached the limit $%.2f" % (rec["session_usd"], limit)))
                state["usd_said_at"] = now
                worst = 2
        except ValueError:
            pass

    write_json(state_path, state)
    if not lines:
        return 0
    what = "; ".join(t for _, t in lines)
    if worst >= 2:
        todo = ("STOP threshold. Finish the step you are in, commit, write the progress report in "
                "CHECKPOINTS.md, then stop and tell the operator when the window resets. "
                "If you are a subagent: wrap up now and return what you have.")
    else:
        todo = ("Checkpoint threshold. Commit a checkpoint now (git commit and one line in "
                "CHECKPOINTS.md), then continue. Start nothing large that cannot be finished soon.")
    emit(event, "USAGE WATCH: %s. %s" % (what, todo))
    return 0


def mode_prompt():
    data = read_stdin_json()
    rec = read_json(os.path.join(claude_dir(data), USAGE_FILE))
    if rec and time.time() - (rec.get("written_at") or 0) <= STALE_SECONDS:
        print("Usage at this prompt: " + summary(rec))
    return 0


def mode_selftest():
    import io
    import subprocess
    me = os.path.abspath(__file__)
    ok = True

    def run(mode, payload, cwd, env_extra=None):
        env = dict(os.environ)
        env.pop("CLAUDE_PROJECT_DIR", None)
        env.update(env_extra or {})
        p = subprocess.run([sys.executable, me, mode], input=json.dumps(payload), text=True,
                           capture_output=True, cwd=cwd, env=env)
        return p.returncode, p.stdout.strip(), p.stderr.strip()

    def check(name, cond, detail=""):
        nonlocal ok
        print(("PASS  " if cond else "FAIL  ") + name + ((" :: " + detail) if detail and not cond else ""))
        ok = ok and cond

    with tempfile.TemporaryDirectory() as d:
        base = {"model": {"display_name": "Fable"}, "workspace": {"project_dir": d}, "cwd": d,
                "cost": {"total_cost_usd": 3.2}, "context_window": {"used_percentage": 18}}
        soon = time.time() + 3600

        def sl(five, seven):
            x = dict(base)
            x["rate_limits"] = {"five_hour": {"used_percentage": five, "resets_at": soon},
                                "seven_day": {"used_percentage": seven, "resets_at": soon + 86400}}
            return x

        hook_in = {"hook_event_name": "PostToolUse", "cwd": d, "tool_name": "Bash"}

        rc, out, err = run("hook", hook_in, d)
        check("hook with no data speaks once", rc == 0 and "no plan-usage data" in out, out + err)
        rc, out, err = run("hook", hook_in, d)
        check("hook with no data is then silent", rc == 0 and out == "", out + err)

        rc, out, err = run("statusline", sl(23.5, 41.2), d)
        check("statusline prints a line", rc == 0 and "5h 24%" in out and "7d 41%" in out and "$3.20" in out, out + err)
        check("statusline wrote usage.json", os.path.exists(os.path.join(d, ".claude", USAGE_FILE)))
        rc, out, err = run("hook", hook_in, d)
        check("hook is silent below the thresholds", rc == 0 and out == "", out + err)

        run("statusline", sl(FIVE_HOUR_CHECKPOINT + 1, 41.2), d)
        rc, out, err = run("hook", hook_in, d)
        good = False
        try:
            j = json.loads(out)
            good = (j["hookSpecificOutput"]["hookEventName"] == "PostToolUse"
                    and "Checkpoint threshold" in j["hookSpecificOutput"]["additionalContext"])
        except Exception:
            pass
        check("hook announces the checkpoint tier as JSON", rc == 0 and good, out + err)
        rc, out, err = run("hook", hook_in, d)
        check("checkpoint tier is announced once", rc == 0 and out == "", out + err)

        run("statusline", sl(FIVE_HOUR_STOP + 1, 41.2), d)
        rc, out, err = run("hook", hook_in, d)
        check("hook announces the stop tier", rc == 0 and "STOP threshold" in out, out + err)
        rc, out, err = run("hook", hook_in, d)
        check("stop tier is not repeated at once", rc == 0 and out == "", out + err)

        x = sl(5, 41.2)
        x["rate_limits"]["five_hour"]["resets_at"] = soon + 5 * 3600      # a new window
        run("statusline", x, d)
        rc, out, err = run("hook", hook_in, d)
        check("a new window is silent again", rc == 0 and out == "", out + err)
        x["rate_limits"]["five_hour"]["used_percentage"] = FIVE_HOUR_CHECKPOINT + 2
        run("statusline", x, d)
        rc, out, err = run("hook", hook_in, d)
        check("a new window re-arms the checkpoint tier", rc == 0 and "Checkpoint threshold" in out, out + err)

        run("statusline", sl(10, 96), d)
        rc, out, err = run("hook", dict(hook_in, hook_event_name="PostToolBatch"), d)
        check("weekly stop tier, PostToolBatch event name echoed",
              rc == 0 and "7-day window 96% used" in out and '"PostToolBatch"' in out, out + err)

        rc, out, err = run("prompt", {"hook_event_name": "UserPromptSubmit", "cwd": d}, d)
        check("prompt mode prints a summary", rc == 0 and out.startswith("Usage at this prompt:"), out + err)

        rc, out, err = run("statusline", {"model": {"display_name": "Fable"}, "cwd": d}, d)
        check("statusline without rate_limits says no data", rc == 0 and "no data" in out, out + err)
        rc, out, err = run("statusline", {}, d)
        check("statusline survives empty input", rc == 0 and out != "", out + err)

        run("statusline", sl(50, 50), d)
        rc, out, err = run("hook", hook_in, d, {"PIH_SESSION_USD_STOP": "3"})
        check("optional session cost limit", rc == 0 and "session cost $3.20" in out, out + err)

    print("selftest:", "all passed" if ok else "FAILURES")
    return 0 if ok else 1


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    try:
        if mode == "statusline":
            return mode_statusline()
        if mode == "hook":
            return mode_hook()
        if mode == "prompt":
            return mode_prompt()
        if mode == "selftest":
            return mode_selftest()
    except Exception as exc:                      # never break the session over the watch
        if mode == "statusline":
            print("usage watch error: %s" % exc)
        return 0
    print("usage: usage_watch.py statusline | hook | prompt | selftest", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
