# Checkpoints

Chairs append entries here. Newest last.

## Checkpoint 0: the kit, 6 Dec 2026

- **Saved.** The bootstrap kit: charter, state of knowledge, board with 29 seed
  issues, protocol, load dial, prompts, four role files, catalogue template with one
  entry, two check scripts with logs, two citation records.
- **Runs used.** None.
- **Verdicts.** None. Everything in `STATE.md` marked derived is unaudited.
- **Next.** The calibration block: T-01, H-01, A-01, Z-01. Then the owner's meter
  reading goes into `ops/LOAD.md`.
- **Budget.** Profile `standard` until the owner changes the first line of
  `ops/LOAD.md`.

## Checkpoint 1 (interim): the usage window ran out, 7 Dec 2026, about 02:15 EST

The block is not finished and gate 1 is not reached. The five-hour usage window that
began at 01:40 ran out at about 02:14, earlier than the chair's count predicted.

- **Runs.** 51 dispatched. In flight when the window ran out, to be resumed from
  their saved state: T-02; the reworks of T-04, T-05 and S-05; L-02; the third
  attempt on Z-01; the audits of H-02, H-05 and A-06; the two audits of A-04.
- **Saved.** Every hand-in is committed on its team branch (`team/t`, `team/h`,
  `team/a`, `team/s`, `team/l`, `team/z`; worktrees under `.wt/`). `main` holds the
  board, the load file, three chair's rulings in `ledger/`, and Team H's audited
  statement sheet. Sources are in `sources/pdf/`, outside git.
- **Verdicts.**
  - Pass: H-01 (sheet corrected); A-01 twice (part 3 proved); T-01 on its second
    audit (step 4 of Proposition U stands after five changes, conditional on two
    results still without a source).
  - Fail, reworked, second audit owed: A-02, S-01, S-02. Fail, rework in flight:
    S-05, T-04, T-05. Fail, rework not yet dispatched: H-03 (one mislabelled count).
  - Stuck, with a chair's ruling: L-01 (third attempt folded into L-02), Z-01
    (template accepted; narrow third attempt in flight).
  - Handed in, audits in flight: H-02, H-05, A-06, A-04.
- **Findings, with their standing.**
  - Proposition U: its decision half is in print (Bodirsky, Pakusa, Rydval 2020,
    arXiv 2002.09451v1, Prop. 4.10), by the audit of T-05. The other half follows
    from it by the auditor's argument, not yet audited. T-02 is to state the exact
    relation.
  - A-04 claims a choiceless polynomial-time procedure for the CFI query over
    hypercubes. **Not audited. No status.** Two independent audits are in flight.
    Nothing about it leaves the repository; the owner decides.
  - A gap in the proof of Thm 40 of Dawar, Richerby, Rossman 2008 (audit of A-01;
    A-06 handed in, its audit in flight).
  - The printed Main Theorem of Smale 1987 fails at degrees 1 and 2 (audited).
  - Theorem 22 and Corollary 23 of Atserias, Bulatov, Dawar 2009, as printed, lack a
    core hypothesis (audited).
  - `STATE.md` E6 needs a hypothesis of extensionality (audit of S-01; the reworked
    proof awaits its second audit).
- **Not yet done by the chair.** The corrections to `STATE.md` (E1, E2, E4, E5, E6,
  E8) and to `sources/README.md`. No team but H is merged to `main`.
- **For the owner.** The wording of charter tests 1, 3 and 4; B-003 as a candidate
  refuter of T3; the copyright line of the licence; the sources no script could open
  (listed in the hand-ins of A-02, S-02, S-05, H-02).
- **Next, at the reset (about 06:40).** Resume the interrupted runs. Then: the
  rework of H-03; the second audits of A-02, S-01, S-02, S-05, T-04, T-05; the audit
  of T-02 (T-03); H-04; the gate file. H-04 waits for the audits of A-04.
- **Budget.** Last reading of the weekly figure: 29 percent at 01:02. The rate of
  2 percent of a window per run was too low for this wave: about 35 runs, many of
  them reworks, and the chair used a whole window. Plan on 30 runs per window.

