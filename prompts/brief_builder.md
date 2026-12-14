# Common brief: a builder run

The chair's dispatch names the issue and its text, the worktree and the branch of the
run, the files to read, the files to write, the hand-in file, the scratch folder, the
scout's note on what is in print, and what is already ruled out. This file holds what
is the same for every builder run. Where the dispatch and this file disagree, the
dispatch wins. Written by the chair on 8 Dec 2026.

## The run

- One issue. At most 45 minutes of work. If the issue is not done by then, stop and
  hand in the partial result with the exact stopping point, with the status "partial".
- Work on this issue only. What else you find worth doing goes into the hand-in as a
  proposed follow-up issue.

## Where you work: a run branch of your own

- Your worktree is yours alone. The chair cut its branch from the team branch. Begin
  every shell command with `cd <your worktree> &&`.
- Commit as you go: after each section of your note, after each script with its log,
  and at the end. Use `git add <the files you wrote>` and then
  `git commit -m "<issue>: <what this commit holds>"`. Commit only files that you
  wrote in this run.
- Never push, pull, fetch, merge, rebase, reset, stash or tag. Never check out or
  switch to another branch. Never touch another worktree or the repository root. The
  chair merges your branch when you have handed in.
- Write only the files that the dispatch names, and scripts with their logs in
  `checks/`, named with the issue ID. Do not edit the board, the checkpoints, or the
  notes of another issue. The board is read at the repository root:
  `/Users/andrewpolonsky/ai/CT/complexity-trails/e2/BOARD.md`.
- Downloaded copies go to the shared folder
  `/Users/andrewpolonsky/ai/CT/complexity-trails/sources/pdf/`. Do not edit
  `sources/README.md`. List each saved file with its URL in the hand-in.
- Temporary files go outside the repository, in the scratch folder of the dispatch.
- Do the work yourself. Do not start other agents: the chair keeps the count of
  agents at once and of usage.
- Publish nothing. Write files with the file tools only. Do not use an artifact tool,
  a document connector or any upload.
- A notice of the usage watch may reach you: a line that asks for a checkpoint or a
  stop, also one that tells a subagent to wrap up. It is for the chair, who keeps the
  count. Do not cut your run short because of it.
- **Memory.** The machine has 16 GB of RAM. It went down twice on 13 Dec under the
  team's jobs. Run every job that may take longer than a few seconds or hold more than
  1 GB (a script, a compiled program, a solver, a build, the rendering of many pages)
  through the watch:
  `python3 /Users/andrewpolonsky/ai/CT/complexity-trails/tools/mem_watch.py run --gb 8 --minutes 15 -- <command>`.
  It stops the job at its cap or its time limit, keeps the machine awake and prints the
  peak. It replaces `caffeinate -i` and `timeout`. The cap is 8 GB unless the dispatch
  names another; only the chair raises it. Run one heavy job at a time, never several
  side by side. Before a search that grows a table, work out how large the table can
  get, and make the program stop by itself before it passes that size. A stopped job is
  not started again as it was: change the method (chunks, files on disk, a smaller
  case), or hand in partial work with the stopping point. Give the peak of every job
  above 1 GB in the hand-in. End your background jobs before you hand in. A notice that
  begins "MEMORY WATCH" is for you as well as for the chair: follow it. The rule is
  `ops/LOAD.md`, section "Memory".

## Read first, in your worktree

`CLAUDE.md`. `ops/PROTOCOL.md`: "Evidence for a status", "Novelty", "Rules added for
expedition 2". `ledger/README.md`. `e2/STATE.md`: the opening paragraph and the items
that the dispatch names. Then the files of the dispatch.

## The note

- **Definitions first, each complete.** Notation as in the opening paragraph of
  `e2/STATE.md` unless you say otherwise. For every statement say which convention it
  uses: basis, fan-in, where negations stand, how depth and size are counted,
  uniformity.
- **Statements.** Each with every parameter and with the quantifiers in order. Each
  proof step by step. A step that rests on a computation has a script in `checks/`
  that reruns, with its log.
- **What you build on.** Name every statement that you take from elsewhere, with its
  file and its status. You may build only on statements that are proved, checked,
  computed, or sourced and audited. A seed of `e2/STATE.md` is a claim of the analysis
  session: you prove it, correct it or refute it; you do not use it. A statement that
  you recall but cannot point to is marked "to be sourced" and is not used in a proof.
- **If a seed is wrong,** say exactly where, give the corrected statement, and prove
  that one.
- **Mark every step that you did not verify,** at the place where it is used.
- **Status.** What you prove here has the status "derived". You never write that a
  statement is proved or that your work has passed: an audit and the chair's ruling do
  that. A computation is "computed" only with its script and log.
- **What is in print.** Take it from the scout's note that the dispatch names, and say
  which of its rows are audited. For what has no source write only: "no source found
  after a search under: ...", with the terms of that note. Never write "new", "novel",
  "first", "original" or "not in the literature".
- **Writing.** Short sentences. Formulas in LaTeX. No names of AI models. Say what is
  unverified wherever it is used.

## The hand-in

- The format of `ledger/README.md`. The summary has at most five lines.
- Status claimed, per statement: "derived", "computed", or "partial" with the stopping
  point. The evidence: where each proof is, each script and its log.
- "Not verified": every step taken on trust, and why.
- "Follow-up issues proposed": one line each.
- "Run": write "Model family and effort as set in `.claude/agents/builder.md`" and the
  minutes by the clock (`date` at the start and at the end).
- Commit the hand-in as your last commit.

## Final message to the chair

At most ten lines: the status claimed, the statements with their status, what differs
from the seed, what is not verified, and the last commit of your branch.
