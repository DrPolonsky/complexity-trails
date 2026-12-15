profile: standard

# Load

The first line is the dial. Its values are `burst`, `standard` and `capped`. Only the
owner changes it, in this file or by saying so to a chair.

| Profile | Teams active | Builder, scout, formalizer and auditor runs | Agents at once | Stops when |
| --- | --- | --- | --- | --- |
| burst | M, K, R, P, L, Z | up to 60 per block | up to 16 | the block's runs are spent, a gate is reached, or the owner says stop |
| standard | M and two others in rotation | about 9 per day | up to 4 | the day's runs are spent |
| capped | M and one other | up to 30 per week | up to 2 | the cap is reached |

- A block is one continuous stretch of work that ends with a checkpoint. In `burst`
  a block is planned as one weekly allowance. `capped` is planned as half an
  allowance per week.
- Team M is never paused while any work runs.
- A run is at most 45 minutes of one agent.
- An unused block costs nothing. A block that is cut short loses nothing, because
  every run ends with a hand-in.

## Memory

The machine has 16 GB of RAM. The team keeps within 40 GB of memory, swap included
(the owner's word of 13 Dec 2026, 22:25 EST, below). The watch is `tools/mem_watch.py`
at the repository root. It measures the memory footprint of the session's Claude Code
process and of everything it started: the figure of Activity Monitor, which counts
swap.

- **Every job goes through the watch.** A job is anything that may run longer than a
  few seconds or hold more than 1 GB: a script, a compiled program, a solver, a build.

  `python3 <repository root>/tools/mem_watch.py run --gb 8 --minutes 15 -- <command>`

  It stops the job at its cap or its time limit, keeps the machine awake, and prints
  the peak. It replaces `caffeinate -i` and `timeout`.
- **Caps.** 8 GB per job, unless the brief names another figure. Only the chair raises
  a cap. An agent runs one heavy job at a time, never several side by side.
- **Bound the memory in the program.** A search that grows a table says how large the
  table can get before it runs, and stops by itself before it passes that size. What
  does not fit goes to disk: chunks, files, `numpy.memmap`. A time limit does not bound
  memory.
- **A stopped job** is not started again as it was. The agent changes the method, or
  hands in partial work with the stopping point.
- **The hand-in** gives the peak of every job above 1 GB, under "Evidence".
- **No job is left behind.** An agent ends its background jobs before it hands in.
- **The chair** reads the line "Memory at this prompt" before each wave, keeps the
  guard running (`python3 tools/mem_watch.py guard`, in the background; the line says
  "guard on"), and dispatches at most one run of the kind "computation" at a time.
- **Marks.** A notice at 30 GB: nothing heavy is started. At 40 GB the guard stops the
  largest job. It never stops Claude Code itself. The marks are set at the top of the
  script or by environment variables.

## Calibration

The figures above are a starting point, not a measurement of this project. They come
from an earlier plan of the same owner: 13 runs of 45 minutes and 80 minutes of chair
time took about a fifth of a weekly allowance on one account. That gives about 1.5
percent of an allowance per run, chair time included.

The chair cannot read the usage meter. After the first four runs the owner reads it
(`/usage`) and fills in:

```
runs_done: 4 (T-01, H-01, A-01, Z-01), each 10 to 12 minutes of clock time
allowance_used_percent: not separable from one reading; see below
percent_per_run: not measured; about 0.4 by the planning figure scaled to 11-minute runs, unverified
```

The chair then recomputes the run budget of the profile as
(share of the allowance for this block) / percent_per_run, and writes the new
number here.

### Reading of 7 Dec 2026, about 01:03 EST (the owner's `/usage`)

- Week, all models: 29 percent used. Week, the chair's model: 37 percent. Both reset
  on 13 Dec at 09:00. Five-hour window: 78 percent used, reset at 01:40. No usage
  credits beyond the window.
- These figures include other sessions of the week. No reading was taken before the
  block, so the share of this block cannot be separated from one reading.
- This session at the reading: estimated cost 29.96 USD, of which the chair 9.25,
  the role agents 20.55, searches 0.16. That covers the chair's setup, the four
  calibration runs, and the first five minutes of the eleven agents of wave 2.
- A second reading gives the figure per run: the difference of the weekly figures,
  divided by the runs finished in between.
- **Run budget of the block: unchanged at 60**, until a second reading. The limit
  that binds on this night is the five-hour window, not the weekly allowance.

### Owner's override of 7 Dec 2026, about 01:05 EST (said to the chair)

- Full throttle for the next 72 hours, that is until about 10 Dec, 01:00 EST. The
  owner holds three resets of the usage window that expire within days.
- The figure of 60 runs is not a hard limit. The chair may go over it if needed.
- The chair's model and effort stay as set in the session.
- Corrected by the owner at about 01:12: the resets apply to the weekly limit. The
  five-hour window still binds. The chair is to use each window as fully as it can
  and to throttle near its end: no new dispatches until the reset. If a window runs
  out, finished hand-ins are on disk, and interrupted runs are resumed or rerun
  after the reset.
- **Gates (owner, about 01:12):** at a gate the chair writes the gate file,
  checkpoints and pushes, and stops only the gated lines. The other lines keep
  running while the owner decides.

### Owner's change of 7 Dec 2026, about 11:40 EST

- The first line now reads `standard`: Team T and two others in rotation, about 9
  runs a day, up to 4 agents at once.
- The chair applies it from the window reset at 11:40. The four runs that the window
  cut off at about 07:55 are resumed first (the rework of H-04, the rework of A-07,
  the second audit of A-08, the statement review of L-06). The teams in rotation are
  H and A until gate 1 is prepared, with Team T's open issue T-06 next.
- **Measured over two windows:** a five-hour window carried about 35 runs the first
  time and about 30 run-equivalents the second (reworks and resumed runs counted as
  parts), the chair included. Plan on 3 to 3.5 percent of a window per run.

### Second reading, about 01:12 EST

- Five-hour window: 98 percent, up from 78 at about 01:02. In those ten minutes
  eleven agents of wave 2 were running, with the chair.
- **Measured rate: about 2 percent of a five-hour window per run**, chair included.
  A fresh window carries about 45 runs. The chair cannot read the meter; it counts
  runs since the reset and holds new dispatches from about 40 runs on, unless the
  owner gives a reading.
- The weekly figure at this reading was not given.


### Reading of 7 Dec 2026, about 17:14 EST (the owner's `/usage`)

- Five-hour window (began 16:40, resets 21:39): 58 percent used. Week, all models: 81
  percent. Week, the chair's model: 58 percent. The owner will reset the weekly figures
  when the limit is reached.
- In this window, in its first 35 minutes: 23 runs started or resumed, the chair included. **Measured: about 2.5
  percent of a window per run.** The chair holds new dispatches at about 38 runs in a
  window (97 percent by this rate) and checkpoints there.
- Share by role over the last day, as the meter gives it: auditors 36 percent, builders
  21, scouts 18, formalizers 4.


### Owner's change of 7 Dec 2026, about 23:30 EST (said to the chair)

- The first line now reads `standard`. The chair made the edit on the owner's word.
- Applied from now: up to 4 agents at once. Runs in flight finish. The runs owed to close
  the open items of this block (the diff read of A-11, one Lean docstring) go out; then
  the chair checkpoints.
- Pacing: slower, steady and correct is preferred to fast. A run that needs more time
  hands in partial work with its stopping point, as the protocol says.
- The owner installed a usage watch: `tools/usage_watch.py`, wired in
  `.claude/settings.json` (status line and hooks). It writes `.claude/usage.json`. It
  asks for a checkpoint at 70 percent of a five-hour window and for a stop at 85; the
  thresholds are set at the top of the script or by environment variables. The chair
  reads that file before each dispatch when it exists.

### Expedition 2, setup (8 Dec 2026)

- The readings above belong to expedition 1 (6 to 8 Dec 2026).
- There is no calibration block. The usage watch gives the reading: the line "Usage at
  this prompt" on every prompt, and `.claude/usage.json`. Its marks, read in
  `tools/usage_watch.py` on 8 Dec: checkpoint at 70 percent of the five-hour window,
  stop at 85; 80 and 95 for the week.
- The watch at setup, 8 Dec, 17:52 EST: five-hour window 1 percent (resets 22:40),
  week 39 percent (resets Sun 13 Dec, 09:00).
- The teams of the profile table are now M, K, R, P, L, Z. Team M leads.

### Owner's word of 8 Dec 2026, about 17:57 EST (said to the chair)

- The chair had asked whether the five runs of the morning (171 to 175, expedition 1)
  count against "about 9 per day". The owner's answer, in full: "count fresh. just
  watch hourly usage to checkpoint in good order. i will push another reset tomorrow,
  so want to optimize what we can accomplish before then."
- The chair's reading, applied until the owner says otherwise or the reset comes:
  - The count of the day starts fresh with expedition 2.
  - The limit that binds is the usage watch, not the figure "about 9 per day". The
    chair dispatches in rolling waves up to the checkpoint mark of the five-hour
    window, checkpoints there in good order, and dispatches nothing at the stop mark.
  - "Up to 4 agents at once" stays, as the first line says. The owner did not change
    the dial.
  - Audits are not saved on (`ops/LESSONS.md`, section 3).

### Owner's word of 8 Dec 2026, about 19:14 EST (said to the chair)

- The chair had asked two things: whether the machine stays awake while the owner
  changes place, and whether the chair may go on across the resets of the five-hour
  window on its own (checkpoint at each mark, wait for the reset, go on).
- The owner's answer, in full: "You can resume now. For your questions: 1. I don't
  know. I think we'll need to test this. 2. Yes, you may continue after usage is
  restored. When I need to reserve some credit, I will let you know. I plan to do a
  reset tomorrow, and I have one more available that expires the day after. So let's
  try to get as much done as possible."
- The chair's reading, applied until the owner says otherwise:
  - The chair goes on across window resets without waiting for the owner. At the
    checkpoint mark of a window it dispatches nothing further, lets the runs in flight
    end, commits, merges what has passed its audit, writes a checkpoint and pushes.
    After the reset it reads the watch and goes on.
  - The resets the owner speaks of are of the weekly figure: one planned for 9 Dec,
    one more that expires on 10 Dec.
  - If the machine sleeps, runs in flight are cut. On wake the chair looks for their
    hand-ins on disk and resumes each cut agent by its ID.
  - "Up to 4 agents at once" stays. At about a quarter of an hour per run it is not
    what limits a window; the marks of the watch are.
  - The session outlived the owner's change of place: nothing was in flight between
    18:26 and 19:14, and the chair went on at 19:14. Whether runs in flight outlive a
    sleep of the machine is not tested yet.

### Owner's word of 8 Dec 2026, about 20:09 EST (said to the chair)

- On usage, in full: "You can proceed to 99% of the window credit, start throttling at
  90% and watch usage carefully past 95%. I do need to reserve 50% of the window
  tomorrow between 10AM and noon, and later that afternoon. So do stop the morning
  session around 50% mark."
- On keeping the machine awake, in full: "Regarding the wake, I'll keep the lid open and
  power connected through the night. Wrap any job expected to run longer than a few
  minutes in caffeinate -i, and never leave a bare caffeinate without a time limit."
- The owner also asked: "I assume builders commit regularly so that nothing is lost in
  case battery or usage runs out?"
- The chair's reading, applied until the owner says otherwise:
  - **Marks of the five-hour window, for the chair's dispatching.** Up to 90 percent:
    as before, up to 4 agents at once. From 90 percent: throttled, at most two runs at
    once, short ones first. Past 95 percent: one run at a time, and only a run that is
    expected to end well inside the margin. Nothing is started that could carry the
    window past 99 percent. These replace the marks 70 and 85 of Checkpoint 9. The
    watch script still prints its notices at 70 and 85; it is not changed, and its
    notices no longer stop the chair.
  - **9 Dec.** In a window that overlaps 10:00 to noon the chair stops at about 50
    percent. The same holds for the windows of that afternoon, until the owner says
    otherwise.
  - **Awake.** Every job that may run longer than a few minutes is wrapped in
    `caffeinate -i`. No `caffeinate` runs without a command or a time limit. The
    chair's timers are of the form `caffeinate -i sleep N`.
  - **Against loss.** Agents do not run git (`ops/LESSONS.md`, section 4). The chair
    commits each hand-in when it lands and pushes. What a cut can lose is the part of a
    run that is not yet on disk. So the briefs now tell every agent to save its file
    early and after each section, and the chair commits files in progress of a long run
    when it passes by.

### Owner's word of 8 Dec 2026, about 20:32 EST (said to the chair)

- The chair had reported that the watch still told subagents to wrap up at 85 percent,
  and that two audits cut themselves short on that notice. The owner: "yes, do raise
  the usage constants."
- Done by the chair: in `tools/usage_watch.py` the marks of the five-hour window are
  now 90 (checkpoint) and 95 (stop), up from 70 and 85. The weekly marks are unchanged
  (80 and 95). The lines of `ops/LESSONS.md`, section 1, that name 70 and 85 are
  history.
- The owner also said: "you could also let the agents git branch, commit more often,
  and then merge when they're done. i'll leave the call to you, but it might be a
  better discipline." The chair's call is under "Chair's notes" of `e2/BOARD.md`.

### Owner's word of 9 Dec 2026, about 15:19 EST (said to the chair)

- In full: "Proceed to week's usage limit. I will reset once you get there."
- The chair's reading: the stop at about 50 percent of a window no longer holds. The
  chair works at the marks of 8 Dec, 20:09 (full rate to 90 percent of the five-hour
  window, throttled to 95, never past 99) until the weekly figure reaches the watch's
  weekly stop mark of 95. There it checkpoints, tells the owner, and waits for the
  reset. Up to 4 agents at once stays.

### Owner's word of 13 Dec 2026, 14:35 EST (said to the chair)

- In full: "Hello again. It is Sunday afternoon. Unfortunately the resets have expired
  before I couldn't use them. Nevertheless, we proceed with the project. There have
  been a few updates on the strategic level. Read WP-K1.md in full and act as its
  section 0 says."
- The chair's reading: no reset is in hand. The weekly window began again on its own
  on Sunday at 09:00, so the count of the week is fresh. The marks stay: full rate to
  90 percent of the five-hour window, at most two agents to 95, never past 99; the
  week's marks 80 and 95. Up to 4 agents at once stays.
- On 13 Dec the usage watch reports no data. Until it does, the chair counts runs,
  keeps to at most 4 agents at once, checkpoints after each wave, and asks the owner
  to read `/usage` at each checkpoint.

### Owner's word of 13 Dec 2026, 14:43 EST (said to the chair)

- In full: "Yes, proceed them side by side. Yes, the week is fresh. You'll probably see
  usage move soon."
- The chair's reading: the package K1 and the work owed before it run side by side, as
  the chair's note of 13 Dec on the board says. The count of the week is fresh. The
  watch reports again: 14 percent of the five-hour window (resets 19:30), 2 percent of
  the week. The marks are those of 8 Dec, 20:09, and the week's marks 80 and 95.

### Owner's word of 13 Dec 2026, 22:25 EST (said to the chair): memory

- In full: "by the way, what crashed it was memory usage. the team was using >50GB of RAM
  and it didn't have enough for other applications. let's add a cheap metering system to
  keep the memory usage within 40GB when possible (disk writes to swap for more space are
  ok)."
- What the chair found. The machine has 16 GB of RAM, so most of 50 GB sat in swap. The
  system log shows memory pressure at 20:41. In both crashes of 13 Dec a second run of
  K-15 was in flight (runs 292 and 295). Its closure program grows its tables without a
  bound of its own. One case at depth 3 peaked at 8.6 GB of footprint, with 5.1 GB
  resident. Several cases ran side by side, and deeper cases were stopped only by a time
  limit. Which process held how much at 20:48 is not recorded: this is the chair's
  reading of the transcripts, not a measurement.
- Done by the chair on 13 Dec: `tools/mem_watch.py`, beside the usage watch, wired in
  `.claude/settings.json`. Its self-test passes. The rule is the section "Memory" above.
- The chair's reading, applied until the owner says otherwise:
  - The cap of 40 GB is on the footprint of the team, swap included. A job that needs
    more room uses the disk in its own program.
  - The cap of one job is 8 GB by default, so that four agents stay below the cap of
    the team. The chair names a larger cap in a brief when one job needs it and nothing
    else heavy runs.
  - At 40 GB the guard stops the largest job. The owner said "when possible"; the chair
    reads this as: a stopped job is better than a third crash. The owner may set
    another mark.
  - One computation run at a time. Runs that read and write notes are not limited by
    this rule.

### Owner's word of 14 Dec 2026, about 03:28 EST (said to the chair): the pace

- In full, on the pace: "Overnight MO confirmed." and, written after the night run:
  "don't start anything new in this window, after the next rest read WP-k2 and do what
  it says, also proceeding with the queue." The whole word, with the owner's answers
  at the gates, is `notes/gates/e2-owner-word-2026-12-14.md`.
- The chair's reading, applied until the owner says otherwise:
  - The chair goes on across resets of the five-hour window, by night too, without
    waiting for the owner. The marks stay: full rate to 90 percent of the window, at
    most two agents to 95, nothing past 99; 80 and 95 for the week.
  - At a mark the chair checkpoints, sets a timer of the form `caffeinate -i sleep N`
    to the reset, and goes on when it ends.
  - The game of work package K2 gets the share that the file itself names where the
    owner names none: one round per block, after the gate work.
- Measured on 13 and 14 Dec: a full five-hour window costs about 12 percent of the
  week. To resume an agent whose context is cold costs about as much as a fresh run.

### Owner's word of 14 Dec 2026, about 16:57 EST (said to the chair): the budget of the week

- In full, on the budget: "1. Budget for rest of week. Stop the team at 85%; fix the
  order of work for what is left after that." The whole word, a decision table of
  eleven items, is `notes/gates/e2-owner-word-2026-12-14-b.md`.
- The chair's reading, applied until the weekly reset of Sunday 20 Dec, 09:00:
  - The stop mark of the week is 85 percent (it was 95). The checkpoint mark of the
    week stays at 80. At 85 the chair dispatches nothing, lets the runs in flight end,
    checkpoints, and writes the work that is left as one ordered list for the time
    after the reset. Done in `tools/usage_watch.py`: the weekly stop is 85.
  - The marks of the five-hour window stay as they are.
  - After the weekly reset the chair asks the owner once whether 85 or 95 holds for
    the new week.
  - What the budget up to 85 is spent on, in this order: round 2 of the game with its
    audits; issue K-37 (Corollary M extended to $H'$), which the owner ordered at gate
    E2-1; round 3 of the game and the gate file E2-K2, as far as the budget reaches.
    The audits that are owed otherwise wait for the reset.
- Measured on 14 Dec: the window of 12:50 to 17:50 took the week from 55 to 67 percent
  with the team at work (24 runs). Between 14:11 and 17:00, with no run of the team in
  flight, the window went from 89 to 100 percent and the week from 67 to 69. The
  chair first read this as other sessions on the same account. That reading was
  wrong, as the same thing showed at the chair's next waking turn (01:11 on 15 Dec)
  with nothing else in play: the cause is the
  chair's own first turn after a pause longer than the life of its cache (one hour).
  That turn reads the whole context again at full price: about 8 dollars at half a
  context, about 12 at three quarters, which was 2 percent of the week each time. The
  rule that follows is in `ops/LESSONS.md`, section 1.

## Teams with their own chair

Teams listed here are run from their own sessions. The expedition chair does not
dispatch for them and coordinates through the board and the ledger only.

```
teams_with_own_chair:
```

## If a usage limit is reached mid-block

Nothing is lost: finished runs have their hand-ins on disk. When work can continue,
start a session, paste `prompts/chair_opening.md`, and the chair resumes from the
last checkpoint and the board.
