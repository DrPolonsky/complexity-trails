# Lessons for the next chair

Written by the chair on 8 Dec 2026, at the owner's request, after blocks 1 to 3
(170 runs). Each lesson names what went wrong or right, and what to do. They are the
chair's reading of the record; the record itself is `BOARD.md` and `ledger/`.

## 1. Usage

- The chair cannot read the meter by itself. The usage watch does:
  `tools/usage_watch.py`, wired in `.claude/settings.json`. Every prompt and tool call
  carries a line "Usage at this prompt: … 5h NN% … 7d NN%". Read it before each wave of
  dispatches.
- Marks of the watch (set in `tools/usage_watch.py`): checkpoint at 70 percent of the five-hour
  window, stop at 85; 80 and 95 for the week. At the checkpoint mark: dispatch nothing
  further, let the runs in flight end, commit, merge, write the checkpoint. At the stop
  mark: nothing is dispatched.
- Before the watch existed, the window ran out twice in mid-wave (7 Dec, 16:35 and about
  18:45). No work was lost, because every run ends with a hand-in and agents can be
  resumed by their ID. But the checkpoint was late both times.
- Measured shares on 7 Dec, from the owner's reading: auditors took about 36 percent of
  the usage. That was well spent (lesson 3). Do not save on audits.
- A wave of 8 to 12 agents at high effort uses roughly 25 to 40 percent of a five-hour
  window. Plan at most two such waves per window, then checkpoint.
- If the window does run out: agents stop where they are. After the reset, resume each
  by its ID with one line ("continue; write the hand-in"). Do not start a fresh agent
  for the same issue.
- A message that resumes an agent repeats the bullet of the common brief on the usage
  notice ("it is for the chair; do the whole task of your dispatch"). The stop notice
  of the watch tells a subagent to wrap up. On 14 Dec a diff read was resumed at 93
  percent of the window by a message without the bullet; the notice came at 95, the
  auditor obeyed it, and the run came back "unclear" with the annexes of the page
  unread (run 350). Past 90 percent dispatch only a run that can end before the stop
  mark, or say in the message that the notice is for the chair.
- The chair's first turn after a pause longer than one hour reads its whole context
  again at full price. Measured on 14 Dec: about 2 percent of the week for one such
  turn at half to three quarters of a context (and 10 percent of a window, at 16:57).
  So a wake-up must be worth its price. Before a long pause: finish and commit
  everything, and stop the background tasks whose end would wake the chair (the memory
  guard ends by itself after twelve hours and wakes it). Do not set a timer to wake a
  chair with a large context for one small job: leave the job to the next session,
  which starts with a small context from the read-first files.

## 2. Pace

- The owner prefers slow, steady and correct to fast and messy. Said twice.
- Three chair errors came from hurry. Each is in the record:
  - A-07 was ruled "proved" while a cited lemma (the gluing) had no written proof. A
    blind referee found it. The ruling was suspended, then restored after the lemma was
    written and audited.
  - A scout's corrections to `STATE.md` E9 were relayed to the owner before their
    audit. The audit showed some were wrong.
  - The count of audits and defects in a ruling was wrong twice.
- Rules that follow:
  - **A ruling lists every lemma it cites and the file and section where its proof is
    written, with the audit that read it.** If one cell of that table is empty, there is
    no ruling.
  - **Nothing from an unaudited hand-in goes to the owner as a finding.** Say "handed
    in, not audited" or wait.
  - **Give no counts from memory.** Point to the list in the note, or count with a
    command.
  - **Read the clock** (`date`) before writing a time. Read the commit log before
    writing what happened when.
  - **Do not guess what a source says.** A guessed "shift by one" in Hella 1996 was
    wrong. Send a scout.

## 3. Audits

- The audit discipline paid. Most first hand-ins of substance failed their first audit
  on something real: overclaims on products and tori (A-09), a missing lemma (A-07), a
  wrong table (Z-06), a sentence beyond the allowed wording (A-11).
- What worked best:
  - **A blind referee**: a third auditor with no sight of earlier audits, asked to
    implement the claim independently (A-12). It found what three audits in sequence
    had carried forward. Use one before any ruling of "proved" on a main result.
  - **A fresh agent for each audit of substance.** Resume the same auditor only for a
    diff read of its own listed defects.
  - **Allowed wording.** For any sensitive sentence (on other people's claims, on
    significance), have the auditor write the exact sentences that are allowed. Later
    documents copy them verbatim, and a script checks the copy.
  - **Scripts in `checks/`** for anything mechanical: verbatim copies, word scans for
    rule 6 and rule 10, small-instance checks.
- An agent given the chair's hypothesis tends to confirm it. Hand an auditor the note
  and the sources, not the expected verdict.
- Earlier hand-ins contain facts the chair missed. The September 2026 preprints were
  recorded in A-08 §2.8 and only surfaced through a later audit. When a scout hands in,
  read its "Follow-up" and "Not verified" sections first.

## 4. Mechanics

- **Worktrees.** One per team, `.wt/<team>` on branch `team/<team>`. Agents write there
  and never run git. The chair commits with `git -C .wt/<team>`, merges into `main`
  with `--no-ff`, and pushes. Two agents may share a worktree if they write different
  files; say so in both briefs.
- **Shell.** Begin every command with `cd <repository root> &&`. Quote every pathspec
  that has a glob (zsh). Keep `git push` as its own command.
- **Chair's files.** Edit `BOARD.md` by exact string replacement, one row at a time.
- **PDFs.** `pdftotext` and `gh` are absent. Use Ghostscript: `txtwrite` for text,
  `png16m` for a scanned page.
- **Briefs.** A brief names: the issue, the worktree, the files to read, the one file to
  write, the hand-in's name, what is already ruled out, and the house rules that agents
  most often break (rule 6, rule 10, no git).
- **Commit messages** start with the issue ID or "CHAIR:".

## 5. Where the main results are

- Proposition U: `notes/t/T-02-proposition-U.md`; ruling
  `ledger/2026-12-07-T-02-chair-2.md`.
- The hypercube theorem: `notes/a/A-11-hypercube-theorem.md` is the document for a
  reader outside. Ruling `ledger/2026-12-07-A-07-chair-3.md`. Lean:
  `lean/ComplexityTrails/CFI/Hypercube/`.
- Findings about published texts: held in the repository. The owner decides what
  leaves it. No expert is contacted without the owner's word.
- Open todo kept by the owner: the "open half" wording of `CHARTER.md`. The proposed
  text is in `notes/a/A-13-separation-preprint-against-the-scheme.md`, §7.

Rules that follow from these lessons and from the owner's review of 8 Dec are in
`ops/PROTOCOL.md`, "Rules added for expedition 2".

Changed on 8 Dec 2026, in expedition 2, by the owner's word: the marks of the usage
watch are 90 and 95 for the five-hour window; builders commit on run branches of
their own. See `ops/LOAD.md` and "Chair's notes" of `e2/BOARD.md`.

## 6. After a crash of the machine

Added by the chair on 13 Dec 2026. On that day the owner's machine went down with four
runs in flight, and a new chair session took over.

- Nothing committed was lost. Lost were: the chair's session, its agents, and the
  scratch folder, which the restart cleared. Keep nothing of record in the scratch
  folder: binaries and downloads only.
- A new session cannot resume the agents of a lost session by their IDs. Each cut run
  needs a fresh agent with a full brief. The briefs of the lost session are in its
  transcript, `~/.claude/projects/<project>/<session>.jsonl`, in the tool calls named
  `Agent` and `SendMessage`. Take them from there; do not rewrite them from memory.
- First secure, then repair. The order that worked: `git status` in every worktree;
  `git fsck`; a look for locks and half-done merges; a commit of what each cut run left
  on disk, on its own branch, with a message that says "cut, not handed in"; only then
  the merges of finished run branches and the new dispatches.
- A fresh agent that continues a cut run is told: the files on disk are a colleague's
  unreviewed draft; check each before you keep it; a result counts only if your own
  rerun reproduces it; say in the hand-in what you took over.
- A builder that commits as it goes loses minutes. An auditor that only saves a stub
  loses every finding that was in its context: the stub of the cut audit held no
  defect. Ask a long audit to write each defect into its file when it is found.
- The session's permission mode may refuse `git push`. Then say so in the checkpoint
  and leave the push to the owner. Do not look for a way around it.

## 7. Memory

Added by the chair on 13 Dec 2026, after the second crash of that day.

- Both crashes of 13 Dec came from memory, not from the usage window. The machine has
  16 GB of RAM. The team's jobs held more than 50 GB, by the owner's reading.
- A time limit does not bound memory. The closure search of K-15 ran under `timeout`
  and grew by gigabytes. Several cases ran side by side.
- The resident size hides the problem on a machine that swaps: one job showed 5.1 GB
  resident and 8.6 GB of footprint. Read the footprint.
- What to do is in `ops/LOAD.md`, "Memory": every job through
  `tools/mem_watch.py run`, a cap per job, one computation run at a time, the guard on.
- After a restart, start the guard first. The line "Memory at this prompt" says whether
  it is on.
- A brief for a computation names the cap, says "one job at a time", and asks for the
  largest size of each table before the search starts. A brief for an audit of a
  computation says the same: the auditor reruns the same heavy programs.
- A hand-in that was committed but not yet on the board is found by comparing
  `git log` of each team branch with the run log. The second crash left two of them.
- An audit that wrote each defect into its file when it found it lost only its last
  minutes (run 300). The rule of section 6 worked.

## 8. What audits fail on, and how to rule

Added by the chair on 13 Dec 2026, after eleven runs in which six audits failed
(Checkpoint 17).

- The proofs held, and so did the cells that quote files. What failed was text that
  sums up, relates or recommends: the reading columns of a table; "the same device"
  and "implies" between a printed passage and a lemma; a recommendation with its
  table; sentences with "none", "only" or "every" about the sheets.
- A repair of such text by more argument brings new defects of the same kind. Rule on
  the form instead: a list of rows with the cell behind each; a quotation in full; a
  yes or no on one exact question; a status word that says no more than its file. A
  sentence that cannot take one of these forms is dropped.
- Say in the ruling how the issue ends if it fails once more. Separate the part that
  holds, so that it does not wait: the mathematics goes to a referee, the record to
  an audit of its own.
- A page limit makes a builder shorten cells until they say more than their file.
  Rule that prose gives way, never a statement or a status.
- For a repair, resume the builder that wrote the text. For the diff read, resume the
  auditor that found the defects. Both then ran in six to twelve minutes. Take a fresh
  agent for a first audit and for a referee.
- A finding about a printed text that one auditor makes is held in the repository,
  marked as one check, and gets an issue of its own.
- Write "running" on the board only after the dispatch has gone out. One status of
  13 Dec had to be corrected a minute later.
- Each pass of that night came on the run after the rule on form was applied: K-14
  (run 316), K-06 (run 325), R-01a (run 330). Where the same part failed again after
  the rule, the part was cut and given an issue of its own (the reading columns of
  R-01; the column of Lean counterparts of K-22), and the rest passed.
- A part that is cut is moved word for word by its author, and the chair checks the
  move by a script (`checks/chair_K-22_cut_check.py` is the pattern).
- In zsh write `"${VAR}:path"`, not `$VAR:path`: a colon and a letter after a variable
  can be read as a modifier.
