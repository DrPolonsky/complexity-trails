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

## Checkpoint 2: gate 1, 7 Dec 2026, about 11:57 EST

Gate 1 is reached. The gate file is `notes/gates/gate-1.md`. The owner decides.

- **Runs.** 76 dispatched since kickoff: about 35 in the first usage window, about 30
  run-equivalents in the second, the rest since 11:40 at the profile `standard`. In
  flight: the rework of A-07 (run 72) and T-06 (run 74).
- **Saved.** `main` holds the gate file, the board, the load file, four chair's
  rulings, the updates to `STATE.md`, and the merged work of Teams T, H and A. Team A's
  branch also carries A-02 and A-07, whose second audits are pending. Teams L, S and Z
  are on their branches, not merged. Sources are in `sources/pdf/`, outside git.
- **Verdicts on the gate issues.** T-01 pass (second audit). T-02 pass, by T-03.
  T-04 pass (second audit). T-05 pass (third audit, after a ruling). H-01 pass.
  H-04 pass (second audit).
- **Other verdicts.** Pass: H-02 (second), H-03 (second), H-05, A-01 (twice), A-04
  (two audits, one of proofs and one of an implementation), A-06, A-08 (second),
  the statement review of L-06. Fail, reworked, second audit owed: A-02, S-01, S-02,
  S-05. Fail, rework in flight: A-07. Stuck, with rulings: L-01 (third attempt done
  inside L-02, to be checked by the review of L-02), Z-01 (third attempt handed in,
  third audit owed).
- **Rulings.** `ledger/2026-12-07-Z-01-chair-1.md` and `-chair-2.md`,
  `ledger/2026-12-07-L-01-chair-1.md`, `ledger/2026-12-07-T-05-chair-1.md`; and on
  the board: partial credit, the `Run` line, pacing.
- **Open disputes.** None between teams. For the owner: the wording of charter tests
  1, 3 and 4; hypothesis T3 against the entry on Smale 1987; the findings about
  published texts; whether to ask an expert about the scheme of A-04.
- **Stopped at the gate.** New dispatches for Teams T and H. The profile says Team T
  is never paused; the owner's instruction on gates takes precedence, and Team T's
  remaining issue builds on Proposition U, which the gate decides.
- **Next, on the lines that continue.** The second audit of A-07. A-10, the scheme in
  the convention of the literature. The proofs of L-06. Then the held audits: A-02,
  S-01, S-02, S-05, the review of L-02, the third audit of Z-01. Then Z-02 to Z-09 and
  S-06.
- **Next, after the owner's decision.** The audit of T-06. H-06 and H-07, or the Case
  B issues of `notes/h/H-04-ranking.md`.
- **Budget.** Profile `standard` since 11:40: about 9 runs a day, 4 agents at once.
  About 4 run-equivalents are used since then. Last reading of the weekly figure: 29
  percent at 01:02 on 7 Dec; two full five-hour windows were used after that. A
  window carries 30 to 35 runs with the chair.

## Checkpoint 3: the day's runs are spent, 7 Dec 2026, about 12:30 EST

Profile `standard` since 11:40. About nine runs were used since then. No agent is
running. Gate 1 awaits the owner (`notes/gates/gate-1.md`, with an addendum).

- **Runs.** 80 dispatched since kickoff.
- **Since checkpoint 2.**
  - A-07, second audit: pass, one moderate and seven minor defects. No error found.
    Not yet ruled proved: two lemmas cite each other (defect A1) and one initial
    condition is unstated (A3).
  - A-10 handed in and audited: pass. The scheme carries over to the structures of
    Pago 2023 and of the dissertation, for dimension at least 3; conditional on A-07.
  - L-06, proof stage, first run: 30 of 50 statements proved, among them the main
    theorem. The build is not audited.
  - T-06 handed in: a conjectured table beyond the two-element field. Its audit waits
    for the owner's decision at the gate.
- **Saved.** `main`: the gate file with its addendum, the board, the merged work of
  Teams T, H and A. Branches `team/l`, `team/s`, `team/z`: not merged. All pushed.
- **Open disputes.** None between teams. The owner's decisions at gate 1 are open.
- **Stopped at the gate.** New dispatches for Teams T and H.
- **Next, in this order.** (1) A-07: the correction of A1 and A3 by the builder, and a
  check of the diff; then the chair rules on "proved". (2) The audit of the Lean build
  of L-06; then the remaining 20 proofs. (3) The corrections of A-10. (4) The held
  audits: A-02, S-01, S-02, S-05, the review of L-02, the third audit of Z-01.
  (5) Z-02 to Z-09, S-06, A-09, L-05.
- **Budget.** `standard`: about 9 runs a day, 4 agents at once. Today's are spent.
  The weekly figure was last read at 29 percent on 7 Dec at 01:02; two five-hour
  windows and part of a third were used after that.


## Checkpoint 4: the usage limit is reached, 7 Dec 2026, 17:40 EST

Profile `burst` since 16:15. The limit was reached without a throttle: the chair
cannot read the meter, and 34 runs were started or resumed in this window, which began
at 16:40.

- **Runs.** 124 dispatched since kickoff; 44 in this session (81 to 124).
- **Rulings of this session.**
  - Gate 1 decided by the owner: the chair's plan.
  - **Proposition U: proved**, conditional on one sourced theorem (Gurevich and Shelah,
    Thm 3.1): `ledger/2026-12-07-T-02-chair-1.md`.
  - **The Theorem of A-07: proved**; Theorem A of A-10 with it:
    `ledger/2026-12-07-A-07-chair-1.md`. This answers Q4 for hypercubes of dimension at
    least 3. Nothing has left the repository.
  - **Lemma 74 of Pago 2023: proved** (H-10). Two rulings on background.
- **Verdicts.** Pass: L-06 build (twice; 48 of 50 checked), S-01, S-02, S-05, A-02,
  Z-01 (third), A-10 (second), A-07 (third), H-08, H-09, H-10, T-07, T-08, T-06
  (second), Z-07 (second), A-08 (fourth). Fail, then reworked and passed: T-06, Z-07,
  A-08 (section 10).
- **In flight when the limit was reached; resume first.** H-06 (run 123) and A-09
  (run 124). Their state is saved; a message to each agent continues it.
- **Handed in, audit owed.** Z-02, Z-04, Z-06, S-06.
- **Owed, small.** The wording defects of the audits of T-08, S-02, H-10, L-06; the
  corrections of Z-06 and S-02 into `STATE.md` E9 and E5; a note in H-05 that H-10
  supersedes one row; the listing of the scouts' downloads in `sources/README.md`.
- **Saved.** `main` holds the board, the rulings, `STATE.md` with the updates after
  block 2, and the load file. **The team branches hold all hand-ins of this session and
  are not merged to `main` and not pushed.** The chair's push is blocked in this
  session; the owner pushes.
- **For the owner.** Whether to ask an expert about the hypercube result (both
  conditions are met; the questions are in `notes/a/A-08-novelty-search.md`, §6). The
  wording of the refuter column of T3. The findings about published texts, now also:
  Hella 1996 (Def. 3.1 against Prop. 5.11), Pago 2023 (one bound in the proof of Lemma
  74), Babai 2015 and Harman and Kalinov (a quotation that omits a case), Atserias,
  Bulatov, Dawar (a missing hypothesis, with a counterexample). Sources not held:
  Babai, Cameron, Pálfy 1982; Karp and Lipton 1980; Kannan 1982; the Dahan dissertation.
- **Next.** Resume H-06 and A-09. Merge the team branches after their audits. The four
  owed audits. H-07. Z-03, Z-05, L-05, A-03, S-03, S-04.
- **Budget.** About 2.5 percent of a five-hour window per run, the chair included. The
  window resets at 21:39. Week, all models: 81 percent at 17:14.

**Addendum, 17:45.** H-06 and A-09 finished before the cut-off and are committed on
their team branches. Nothing is in flight. Audits owed: H-06, A-09, Z-02, Z-04, Z-06,
S-06. All six team worktrees are clean.

## Checkpoint 5: 7 Dec 2026, 23:40 EST (the usage watch's checkpoint mark)

Profile `standard` since 23:30 (the owner). The usage watch reads 78 percent of the
five-hour window (resets 03:40) and 24 percent of the week.

- **Runs.** 170 dispatched since kickoff; 46 since checkpoint 4 (125 to 170).
- **Rulings since checkpoint 4.**
  - **Proposition U: proved, with no condition** (`ledger/2026-12-07-T-02-chair-2.md`).
  - **The hypercube theorem: proved** (`ledger/2026-12-07-A-07-chair-3.md`), after a
    suspension (`-chair-2.md`) when a blind referee found the gluing lemma without a
    written proof; the lemma is written and audited. The ruling was corrected twice for
    a miscounted audit record; it now points to the notes' lists.
  - The splicing lemma: search and count proved; in print in substance.
  - A-09: its lemmas proved; its abstract theorem derived and conditional.
  - Rulings on background, on unrefereed claims, on citations; Z-04 (third attempt).
- **Lean.** All 50 statements of L-06 and the 8 of L-08 checked and audited: for
  dimension at least 3 the table is invariant under every automorphism of the bare graph.
- **`STATE.md`.** E5, E6, E8, E9 entered as audited. `CHARTER.md`: T3 and T8 reworded by
  the owner's word.
- **Verdicts.** Pass: H-06, Z-02, T-09, A-12 (three runs), L-07, L-08, A-13, S-06
  (second), Z-06 (second), Z-04 (third), A-09 (third). Fail then reworked: S-06, Z-06,
  Z-04, A-09, A-11.
- **In flight.** The second audit of A-11 (run 170); the docstrings of L-08 (run 169).
- **Owed.** Minor wording: A-09 (three), Z-04 (three), L-07 hand-in. The scouts'
  downloads listed in `sources/README.md`. Two derivations on row 1 of E9 await a
  second reader. H-07. Z-03, Z-05, Z-08, Z-09, L-02 review, L-03, L-04, L-05, A-03,
  A-05, S-03, S-04.
- **Saved.** `main` and all six team branches are pushed (23:35). Team A holds A-11 and
  the A-13 corrections, not yet merged.
- **For the owner.** What "published" covers. The charter's "open half" is a todo. No
  expert for now. Findings about published texts stay in the repository. Sources not
  held: Babai, Cameron, Pálfy 1982; Kannan 1982; Karp and Lipton 1980; the Dahan
  dissertation; Royer 1997; Hemaspaandra and Thakur 2004.
- **Budget.** The watch asks for a stop at 85 percent. The chair dispatches nothing new
  after run 170.

**Addendum, 23:55.** The usage watch reads 84 percent of the five-hour window; the stop
mark is 85. Nothing is in flight. Since the checkpoint: the Lean docstrings are
corrected (run 169); the second audit of A-11 passed with three minor defects (run
170). `main` and the team branches are merged and pushed.

- **Next, first.** A-11: the fixes P1 to P3 of `2026-12-07-A-11-auditor-2.md`, then a
  diff read; then publication in the form the owner names.
- **Then.** The minor wording owed (A-09, Z-04), `sources/README.md`, H-07, and the open
  issues, at the profile `standard`.

## Checkpoint 6, 8 Dec 2026, 11:50 EST (block 4; consolidation; the chair's session ends)

- **Profile.** `standard`. Runs 171 to 175 (five). Usage watch at the end: 40 percent of
  the five-hour window, 34 percent of the week.
- **The owner's word, 8 Dec.** Consolidate the record. "Publish" means push. Small items
  fixed, lessons saved. The owner moves to the next probe. No expert for now. The
  charter's "open half" stays a todo.
- **Done.**
  - A-11 is in the form its audits allow to be published: P1 to P3 and Q1 to Q3 applied;
    diff read passed (`2026-12-08-A-11-auditor-3.md`); the chair checked the last three
    strings. It is the document for a reader outside.
  - A-09: G1 to G3 and a status sync to the ruling of 7 Dec. Not audited (wording).
  - Z-04: three wording fixes. `sources/README.md` lists every file of `sources/pdf/`.
  - `ops/LESSONS.md`: lessons for the next chair; `prompts/chair_opening.md` lists it.
- **Standing results.** Proposition U: proved, no condition
  (`2026-12-07-T-02-chair-2.md`). The hypercube theorem: proved, a promise result for
  $n\ge3$ (`2026-12-07-A-07-chair-3.md`). Lean: 58 statements, checked and audited.
  Lemma 74 of Pago 2023: proved (H-10). T8: working, confirmed so far for decision
  problems.
- **Nothing in flight.** `main` and the team branches are merged and pushed.
- **Owed, small.** Z-04 l. 567 page range (33:1 to 33:26 in the held copy). Duplicates
  and one bot-check page in `sources/pdf/` (not in git; the owner's or next chair's
  call). A-09: a ruling, or none, on primality and the factor statements of §2.1; the
  head line "Everything is derived" reads loosely now. The worktrees were
  brought level with `main` at this checkpoint; between merges their copies of
  `BOARD.md` go stale, and agents must read the root copy. Two derivations on row 1 of E9
  await a second reader.
- **Open issues.** H-07, Z-03, Z-05, Z-08, Z-09, L-02 review, L-03, L-04, L-05, A-03,
  A-05, S-03, S-04. The follow-ups of A-09: the generalized program text; (D) for tori
  and Hamming graphs.
- **Sources not held.** Babai, Cameron, Pálfy 1982; Kannan 1982; Karp and Lipton 1980;
  the Dahan dissertation; Hemaspaandra and Thakur 2004. Royer 1997 is now in
  `sources/pdf/` (who saved it is not recorded).
- **For the owner.** Findings about published texts stay in the repository until the
  owner decides. The charter's "open half": proposed text in
  `notes/a/A-13-separation-preprint-against-the-scheme.md`, §7.

## Checkpoint 7, 8 Dec 2026, 18:00 EST: expedition 2 set up

- **Profile.** `standard`. Runs: none; setup uses none. Usage watch at the end: 5 percent
  of the five-hour window (resets 22:40), 40 percent of the week.
- **The kit.** `EXPEDITION-2.md`, placed by the owner in commit `604e456`. Steps S0 to
  S8 of its section 2 are done, one commit for each step that changes files.
- **S1.** Tag `expedition-1-final` on the head of `main`, pushed. The head was `604e456`,
  the commit that adds the kit. The last commit of expedition 1 is `94cbe9e`.
- **S2.** Root `CHARTER.md`, `STATE.md`, `BOARD.md`: not touched. Check 6 of the script
  named below compares them with the tag, byte for byte.
- **S3 (`a5d6c74`). Written.** `e2/CHARTER.md` (kit section 3), `e2/TRAILS.md`
  (section 4), `e2/STATE.md` (section 5), `e2/BOARD.md` (section 6). Copied by line
  range. The one change in a copied line is the heading level.
  `checks/CHAIR_e2_setup_verbatim.py`, with its log, compares each copy with the kit
  and prints every line that is the chair's. All its checks pass (see the log).
- **S4 (`32f9836`). Changed.** `CLAUDE.md` (rules 1 and 7). `.claude/agents/builder.md`
  (two paths; the other three role files name neither file). `ops/PROTOCOL.md` (team
  list; the gates of both expeditions; "Rules added for expedition 2").
  `ops/LESSONS.md` (one sentence). `ops/LOAD.md` (teams; "Expedition 2, setup"; the
  owner's word of 17:57; the first line not touched). `prompts/chair_opening.md`
  (Appendix A). `prompts/team_chair.md`. `catalogue/TEMPLATE.md` (three rows).
  `README.md` (second paragraph; two rows; Rounds 1 to 26).
- **S5 (`8ff1c2c`).** `notes/m/`, `notes/k/`, `notes/r/`, `notes/p/`, each with a README
  of three lines. Branches `team/m`, `team/k`, `team/r`, `team/p` with worktrees under
  `.wt/`. `team/l` and `team/z` are level with `main`. The worktrees of Teams A, H, S
  and T are left as they were.
- **S6 (`ebe5a98`), S7 (`f5887b3`).** Recorded under "Chair's notes" on `e2/BOARD.md`.
- **The owner's word, 8 Dec, about 17:57 EST.** Count the day's runs fresh. Watch the
  usage of the window and checkpoint in good order. Another reset comes on 9 Dec.
  Quoted in full in `ops/LOAD.md`, with the chair's reading: the usage watch is the
  limit that binds; "up to 4 agents at once" stays.
- **Unclear in the kit, or against the files, and what the chair did.**
  1. The tag sits on the commit that adds the kit, as "the head of `main`" says. That
     commit had not been pushed. It went up with the tag.
  2. The old rule 1 of `CLAUDE.md` asked for the root `STATE.md` and `BOARD.md`; S0
     says not at length. The kit won. The chair read the head of the root board only:
     heading, first paragraph, columns, the format of the run log.
  3. Section 3 of the kit ends with "Paragraph for `README.md`". That part is in
     `README.md` and not in `e2/CHARTER.md`.
  4. The new rule 1 does not list `e2/TRAILS.md`; the chair opening does. Briefs name
     it where a trail matters.
  5. `.claude/agents/scout.md` still says "the four tests" of a catalogue entry. The
     template now has six tests and one more field. The kit says to change nothing
     else in the role files. Briefs for catalogue entries name the three added rows.
  6. `ops/PROTOCOL.md`: the old sentence on `gate-N.md` ("then stops") stands, word
     for word, under "Gates of expedition 1 (closed)"; the rule of expedition 2 stops
     the gated lines only. The branch examples now read `team/m`, `team/k`.
  7. Catalogue: the last entry is B-037 and the kit continues at B-040. B-038 and
     B-039 stay unused.
  8. `README.md` says Rounds 1 to 26, as the kit says. The export in `docs/reference/`
     ends with Round 22 (step 0.2 of the kit is optional and was not done). The README
     says so.
  9. The kit does not say how runs are counted. The count goes on: run 176, block 5.
  10. `README.md` still says "Start with `BOOTSTRAP.md`", which describes the start of
      expedition 1. The kit asks for no change there. Left.
  11. `ops/LOAD.md`, "Calibration": the procedure above the readings is that of
      expedition 1. The new section says so. The text is left.
  12. Appendix D of the kit says that the analysis session resolved its identifiers on
      8 Dec. By rule 5 of the added rules that is a seed. Each scout resolves again
      before use.
  13. `sources/pdf/` exists in the root checkout only (git ignores it). Scouts save
      PDFs there and list them in the hand-in. They do not edit `sources/README.md`:
      parallel runs would collide. A later run brings that file up to date.
- **Next.** Wave 1, scouts only, four at once, in this order: M-01, M-02, M-03, K-02;
  then M-04, M-05, M-06, K-01, R-02, P-01, P-02, Z-20. Each sheet gets an auditor in
  a fresh context before its status changes.
- **For the owner.** Nothing is asked now. Gate E2-1 will ask which form of the bridge
  statement is the working target. Its evidence is M-10, K-06 and R-01, audited.

## Checkpoint 8 (interim), 8 Dec 2026, 18:24 EST: the owner changes place; wave 1 under way

- **Why.** The owner leaves in a few minutes and resumes from home. The machine may
  sleep, and the session may not survive. This entry lets a chair pick up either way.
- **Profile.** `standard`, with the owner's word of 17:57 (`ops/LOAD.md`). Usage watch:
  26 percent of the five-hour window (resets 22:40), 43 percent of the week.
- **Runs 176 to 179 (scouts), finished.** M-01, M-02, M-03, K-02: each handed in a
  statement sheet, status claimed "sourced". Committed on `team/m` and `team/k`. Not
  merged to `main`: a merge follows a passed audit. **None is audited. Nothing in them
  is a finding yet.**
- **Runs 180 to 183 (auditors), in flight since about 18:13.** One per sheet: M-03,
  K-02, M-01, M-02. Their hand-ins will be `ledger/2026-12-08-<issue>-auditor-1.md` in
  `.wt/m` and `.wt/k`. No audit hand-in is on disk at 18:23.
- **To pick up.** Look for those four files. For each one present: read it, commit it
  on the team branch, set the board row. For each one missing: resume the auditor by
  its ID if the session still holds it; otherwise dispatch a fresh auditor with the
  same brief (the sheet, the scout's hand-in, the copies in `sources/pdf/`; not the
  scout's reasoning and no expected verdict). A failed audit reopens the issue with
  the defects attached.
- **Next scouts, as slots free.** M-06, M-04, M-05, K-01, R-02; then K-03, P-01, P-02,
  Z-20. Up to 4 agents at once.
- **For the owner, from the scouts' hand-ins (not audited).** No open copy was found
  of: the published text and the CCC 2008 version of Allender, Koucký
  (10.1145/1706591.1706594; 10.1109/CCC.2008.11); the STOC 2019 version of Chen, Tell
  (10.1145/3313276.3316333); the published text and the CCC 2012 version of Lipton,
  Williams (10.1007/s00037-013-0069-5; 10.1109/CCC.2012.44); the printed text and the
  1991 conference version of Karchmer, Raz, Wigderson (10.1007/BF01206317;
  10.1109/SCT.1991.160273). Each scout read an author copy or a report version and
  says which.

## Checkpoint 9, 8 Dec 2026, 19:53 EST: the checkpoint mark of the usage window (block 5, wave 1 under way)

- **Profile.** `standard`, with the owner's words of 17:57 and 19:14 (`ops/LOAD.md`): the
  count is fresh, the usage watch is the limit that binds, and the chair goes on across
  the resets of the window. Usage watch now: 78 percent of the five-hour window (resets
  22:40), 50 percent of the week. The watch passed its checkpoint mark at about 19:42;
  nothing was dispatched after that.
- **Runs.** 176 to 197, as the run log of `e2/BOARD.md` lists them (22 rows). Nothing is
  in flight.
- **Audited-pass, merged to `main`.** Four statement sheets, each with the status
  "sourced (version read: ...)":
  - M-01, Allender, Koucký 2010: `notes/m/M-01-allender-koucky-2010.md`. Two audits.
  - M-02, Chen, Tell 2019 with Impagliazzo, Paturi, Saks 1997:
    `notes/m/M-02-chen-tell-2019.md`. Two audits.
  - M-03, Lipton, Williams 2013: `notes/m/M-03-lipton-williams-2013.md`. Two audits.
  - K-02, Karchmer, Raz, Wigderson 1995:
    `notes/k/K-02-karchmer-raz-wigderson-1995.md`. Three audits and a ruling.
  Every first audit was a fail. The minor defects still open are listed in the last
  audit of each issue.
- **Handed in, not audited.** On `team/m` and `team/k`, not merged: M-06 (Chen and others
  2022), M-04 (magnification sheet I), K-03a (the composition table, part 1), and the
  scout run for K-04 (what is in print on seed N7). Nothing in them is a finding yet.
- **Rulings.**
  - `ledger/2026-12-08-K-02-chair-1.md`: K-02 was stuck after two fails; a third
    attempt limited to four places; it passed.
  - `ledger/2026-12-08-M-03-chair-1.md`: a sheet read in an author copy or a report
    version, where the latest version has no open copy, is "sourced (version read:
    ...)"; the latest version stays owed; nothing leaves the repository on such a sheet
    before a comparison. The owner may overrule it.
- **What the audited sheets say against the seeds.** In the section "Seed check" of each
  sheet. In short: N5 corrected (the paper of 1995 states no conjecture of the form
  $D(f\diamond g)\approx D(f)+D(g)$; it has two conditional theorems, 5.1 and 5.2); N7
  has close counterparts in that paper (the scout's comparison, Section 5 of the K-02
  sheet); N10 corrected (the problem is BFE, balanced formulas in a fixed encoding);
  N11 corrected in two sentences (the constant depends on the target; the proved bound
  comes from parity with $c=1+\sqrt2$); N12 confirmed, with seed S-L derived and not
  printed; N16 corrected in one sentence (the paper cuts the run of a machine).
- **Split.** K-03 into K-03a and K-03b: it names eleven sources.
- **New files of the chair.** `prompts/brief_scout_sheet.md` and
  `prompts/brief_auditor_sheet.md`: the common part of a dispatch, with the rules that
  answer the defects of the first four audits. `sources/README.md` has a section for
  the 40 files that the scouts of this block saved.
- **Slips, and what was done.**
  - An auditor (run 192) edited its own hand-in through an artifact tool. That also
    posted the hand-in as a private page: https://claude.ai/artifact/LUDCFph3pz3xBe9PNYYCxd.
    The file on disk is correct. The chair did not delete the page: that is the owner's
    call. The briefs now say: publish nothing.
  - The chair wrote clock times before reading the clock, several times. Each was
    corrected in the files. The rule of `ops/LESSONS.md` stands: read `date` first.
  - A notice of the usage watch reached a scout. It did not act on it. The briefs now
    say that the notice is for the chair.
- **Open disputes.** None between agents. One point about a published text is held in
  the repository: the M-02 sheet records the scout's doubt that Theorem 4 of Chen, Tell
  (report version) follows from Theorem 44 as stated, and the first audit of M-02 finds
  the mismatch in the text. Not compared with the conference version. Not for
  release.
- **Next, after the reset of 22:40.** Audits, each in a fresh context: M-06, M-04,
  K-03a, the K-04 scout note. The K-04 builder run. Scouts: M-05, K-03b, R-02, K-01,
  and the scout runs that precede M-07 and M-08. Then as the board says. The follow-up
  issues that the hand-ins propose are added to the board as their hand-ins pass.
- **For the owner.**
  - The private page above: delete it or keep it.
  - Copies that no open source provides. First: Chen, Tell, STOC 2019
    (10.1145/3313276.3316333), because the sheet rests on the earlier report version.
    Then the published texts of Allender, Koucký (10.1145/1706591.1706594), Lipton,
    Williams (10.1007/s00037-013-0069-5), Karchmer, Raz, Wigderson
    (10.1007/BF01206317), and of Chen and others (10.1145/3538391).
  - Whether runs in flight outlive a sleep of the machine is still not tested.

## Checkpoint 10, 9 Dec 2026, 00:03 EST: the usage window of 22:40 is spent (block 5)

- **Profile.** `standard`, with the owner's marks of 8 Dec, 20:09 (`ops/LOAD.md`): full
  rate to 90 percent, throttled to 95, never past 99. Usage watch now: 98 percent
  of the five-hour window (resets 03:40), 65 percent of the week. Nothing is in
  flight.
- **Runs.** 198 to 222, as the run log of `e2/BOARD.md` lists them.
- **Audited-pass since checkpoint 9, merged to `main`.** M-04 (third audit, after a
  ruling). M-06 (second audit; the sheet follows the journal version of record). K-03a
  (second audit). The K-04 scout note on what is in print (third audit, after a
  ruling). The K-04 builder's note, seed N7 in full (first audit: no major defect, ten
  minor): derived, not yet ruled proved.
- **Handed in, not audited, on `team/k`.** The second builder run of K-04 (the minor
  defects; Section 11 from the audited scout note): a diff read is owed, then a blind
  referee, then the chair's ruling. The scout note of K-05 on seeds N8 and N9. The
  second scout run of K-03b.
- **Failed a first audit, reopened.** M-05: two major defects; a second scout run is
  owed.
- **Rulings.** `2026-12-08-M-04-chair-1.md`: a statement printed only in an abstract or
  only in an earlier version gets "not found" for the version read. 
  `2026-12-08-K-04-chair-1.md`: a third attempt for the scout note. The owner confirmed
  the ruling `2026-12-08-M-03-chair-1.md` on 8 Dec.
- **Practice changed.** Builders work on run branches of their own and commit as they
  go (runs 206 and 221; both merged cleanly). The marks of the usage watch are 90 and
  95. The briefs say: publish nothing, start no helper agents, save early, wrap long
  jobs in `caffeinate -i`, do not stop on a notice of the watch.
- **Slips.** After the pause of two hours the chair's first turn re-read its whole
  context cold; that took about a tenth of the window. At the end of this window there
  was no room left to keep it warm. One auditor (run 219) started two helper agents;
  the chair stopped what was left of them. The chair again wrote clock times before
  reading the clock; each was corrected.
- **Not pushed.** The commits made after the last push (8 Dec, 23:48) are local. The
  push follows the reset: every turn now costs usage that is not there.
- **Held in the repository, not for release.** Doubts about published texts that audits
  found to stand: the loss term of Theorem 9 of Mihajlin, Smal against its proof
  (K-03b); Theorem 4 of Chen, Tell against Theorem 44 (M-02).
- **Next, after the reset of 03:40.** Push. The diff read of the K-04 builder's second
  run, then the blind referee for K-04. The audits of K-03b (second) and of the K-05
  scout note. The second scout run of M-05. The comparisons with the owner's published
  copies: M-11 first, then M-12, M-13, K-10. Scouts R-02, K-01 and the scout runs that
  precede M-07 and M-08. The K-05 builder after its scout note has passed. On 9 Dec
  the window that overlaps 10:00 to noon stops at about 50 percent.
- **For the owner.** No open copy was found of: Yao 1989 (10.1145/73007.73025); Cook
  1985 (10.1016/S0019-9958(85)80041-3); the journal text of Meir 2025
  (10.1137/23M158615X); the full version of Koroth, Meir 2018. The hand-ins list more.

## Checkpoint 11, 9 Dec 2026, 04:59 EST: the usage window of 03:40 is spent (block 5)

- **Profile.** `standard`, with the owner's marks of 8 Dec, 20:09 (`ops/LOAD.md`). Usage
  watch now: 95 percent of the five-hour window (resets 08:40), 78 percent
  of the week. One run is in flight: the audit of R-02 (run 240).
- **Runs.** 223 to 241, as the run log of `e2/BOARD.md` lists them.
- **Proved.** K-04, seed N7 in full: the chair's ruling `2026-12-09-K-04-chair-2.md`,
  on a first audit, two diff reads and a blind referee. The ruling lists each numbered
  statement of `notes/k/K-04-composition-form.md` with the place of its proof and the
  audits that read it. The uniformity lemma stays a sketch.
- **Audited-pass since checkpoint 10, merged to `main`.** K-03b (third audit, after a
  ruling): the composition table is complete, K-03 is done. M-05 (second audit). The
  scout note of K-05 (third audit, after a ruling).
- **Handed in, not audited.** The builder's note of K-05 on seeds N8 and N9, merged
  into `team/k` from its run branch. The scout notes of M-07 and M-08. The sheet of
  R-02, whose audit is in flight. Nothing in them is a finding yet.
- **Rulings.** `2026-12-09-K-03b-chair-1.md`, `2026-12-09-K-05-chair-1.md` (third
  attempts). `2026-12-09-K-04-chair-2.md` (proved).
- **Where gate E2-1 stands.** Its evidence is M-10, K-06 and R-01, audited. M-10 needs
  M-07 and M-08: both have their scout notes; audits, builder runs and their audits
  are owed. K-06 needs K-05, whose builder's note awaits its audit, and M-10. R-01
  needs R-02, in audit, and M-06, which has passed. None of the three is started.
- **Not done.** The comparisons with the owner's four published copies (M-11, M-12,
  M-13, K-10). The scouts K-01, K-07, R-03, P-01, P-02, Z-20 of wave 1.
- **Slips.** Again no room at the end of the window to keep the chair's context warm:
  the next window opens with a cold read, about a tenth of it.
- **Next, in the window of 08:40.** By the owner's word the chair stops at about 50
  percent in a window that overlaps 10:00 to noon. In this order: the audits of the
  K-05 builder's note and of the scout notes of M-07 and M-08; what the audit of R-02
  asks; the builder runs of M-07 and M-08; then M-10 and R-01.
- **For the owner.** The week stands at 78 percent; the watch's weekly marks are
  80 and 95. Sources with no open copy are listed in the hand-ins of runs 229, 233,
  235 and 238.

## Checkpoint 12, 9 Dec 2026, 09:22 EST: the morning window, stopped at about half (block 5)

- **Profile.** `standard`, with the owner's word of 8 Dec, 20:09 (`ops/LOAD.md`): in a
  window that overlaps 10:00 to noon the chair stops at about 50 percent. Usage watch
  now: 47 percent of the five-hour window (resets 13:40), 84 percent of the
  week. Nothing is in flight.
- **Runs.** 242 to 249, as the run log of `e2/BOARD.md` lists them.
- **No hand-in passed in this window.** Each of the four lines moved one step:
  - K-05, the builder's note on seeds N8 and N9: failed its first audit on two major
    defects, both mathematical. A second builder run is handed in and merged into
    `team/k` from its run branch. Its audit is owed.
  - M-07, the scout note on a superlinear size threshold: failed its first audit. A
    second scout run is handed in. Its audit is owed.
  - M-08, the scout note on the two seeds of N15: failed its first audit. A second
    scout run is handed in. Its audit is owed.
  - R-02, natural proofs for formulas: failed its second audit on a missed source.
    Stuck; the ruling `2026-12-09-R-02-chair-1.md` allows a third attempt. Owed.
- **One audited fact.** The first audit of M-07 read the theorem that the note names
  as its answer on the page image and confirms that it is of the asked form: Allender,
  Koucký 2010, Theorem 4.5, a wire bound of $n^{1+\varepsilon}$ against non-uniform
  $\mathsf{NC}^1$ circuits for a matrix problem in $\mathsf{NL}$. The hypothesis bounds
  size at logarithmic depth. The note itself has not passed.
- **Chair's notes added to the board.** Slides and talks as sources.
- **Where gate E2-1 stands.** As at checkpoint 11: none of M-10, K-06, R-01 is
  started. M-10 waits for M-07 and M-08; K-06 for K-05 and M-10; R-01 for R-02.
- **Slips.** The four runs of this window that revised or audited search notes cost
  more than the chair planned, so the audits of the three revisions did not fit.
- **Next, in the window of 13:40.** The chair stops at about 50 percent there too,
  until the owner says otherwise. In this order: the second audits of K-05, M-07 and
  M-08; the third scout run of R-02 and its audit; the builder run of M-08; then M-10,
  R-01 and K-06.
- **For the owner.** The week stands at 84 percent. A half window of the chair
  adds about 6 percent. The watch's weekly stop mark is 95. Without a reset of the
  weekly figure the chair has room for one half window and part of another.

## Checkpoint 13, 9 Dec 2026, 16:44 EST: the weekly figure is at its mark (block 5)

- **Profile.** `standard`, with the owner's word of 9 Dec, 15:19 (`ops/LOAD.md`): proceed
  to the week's limit, then wait for the reset. Usage watch now: 71 percent of the
  five-hour window (resets 20:10), 94 percent of the week; the watch's weekly stop
  mark is 95. Nothing is in flight.
- **Runs.** 250 to 263, as the run log of `e2/BOARD.md` lists them.
- **Proved.** K-05, seeds N8 and N9: the chair's ruling `2026-12-09-K-05-chair-2.md`, on
  a second audit and a blind referee. Three groups of its statements stay derived; the
  ruling names them.
- **Audited-pass since checkpoint 12, merged to `main`.** M-07 (second audit): a theorem
  of the asked form is in print, with a size threshold at logarithmic depth. The scout
  note of M-08 (third audit, after a ruling) and the builder's note of M-08 (first
  audit): the two seeds of N15 with exact parameters; derived, audited once. R-02
  (fourth audit, after two rulings): its survey items are a search record, open at the
  end.
- **Failed a first audit, reopened.** R-01, the reach table: six major defects. A
  second builder run is owed.
- **Rulings.** `2026-12-09-M-08-chair-1.md`; `2026-12-09-R-02-chair-2.md` (how a search
  issue ends: after a documented search and a diff read, a source found later is a
  follow-up issue and not a fail); `2026-12-09-K-05-chair-2.md` (proved).
- **Where gate E2-1 stands.** Of its three pieces of evidence: M-10, the threshold
  ledger, can start: M-01 to M-08, K-02 and K-03 are audited. R-01, the reach table,
  is in rework. K-06, the note for the gate, waits for M-10; K-04 and K-05 are proved.
- **Not done.** The comparisons with the owner's four published copies (M-11, M-12,
  M-13, K-10). The scouts K-01, K-07, R-03, P-01, P-02, Z-20 of wave 1. The follow-up
  issues that hand-ins propose are not yet on the board. `sources/README.md` lists the
  files saved up to checkpoint 9 only.
- **Next, after the reset.** The builder run of M-10. The second builder run of R-01
  and its audit. The audit of M-10. Then K-06 and its audit, then the gate file.
- **For the owner.** The weekly figure needs the reset before the chair goes on.

## Checkpoint 14, 9 Dec 2026, 19:02 EST: four short runs on the owner's word; the week is past its mark

- **Usage watch.** 93 percent of the five-hour window (resets 20:10),
  97 percent of the week. The watch's weekly stop mark of 95 is passed, on
  the owner's word of about 18:50 ("schedule a few small tasks, I will reset once it's
  done"). Nothing is in flight.
- **Runs 264 to 267.** The comparisons of the sheets of M-02, M-01, M-03 and K-02 with
  the owner's published copies: M-11, M-12, M-13, K-10. All four are handed in, on
  `team/m` and `team/k`. None is audited; nothing in them is a finding yet.
- **Next, after the reset of the weekly figure.** As checkpoint 13 says: the builder run
  of M-10; the second builder run of R-01 and its audit; then K-06 and the gate file.
  Beside them the audits of these four comparisons, and then the wording pass on the
  four sheets that the comparisons call for.

## Checkpoint 15, 13 Dec 2026, 15:41 EST: package K1 taken in; first results (block 5)

- **Profile.** `standard`. The owner's words of 13 Dec (`ops/LOAD.md`): the week is
  fresh; package K1 and the work owed before it run side by side. Usage watch now:
  95 percent of the five-hour window (resets 19:30), 13 percent of the week.
  The window is past its 90 mark: one or two agents at once, none past 99.
- **Taken in.** `WP-K1.md` (seeds N24 to N34, issues K-11 to K-18, gate E2-K1) and
  `WP-K1-ADD1.md` (seeds N35 to N40, issues K-19 to K-21). The given script is
  `checks/K-15_k1_protocol_check.py`; it ran clean. The chair's board helper is now
  `tools/chair_board.py`.
- **Runs.** 268 to 288, as the run log of `e2/BOARD.md` lists them; run 289 is queued.
- **Proved.** K-12, by the ruling `2026-12-13-K-12-chair-1.md`, after an audit and a
  blind referee: for $n=2^b$ and every $k\ge1$,
  $D_m(T^{\diamond k})\le kb+6k+\lceil\log b\rceil+1$ for $T=T_2^n$; a version for
  general $n$; a size bound. The definition of a witness tree in seed N26 needed one
  more condition. Nothing is ruled on what is in print.
- **Audited-pass.** M-10, the threshold ledger (second audit), merged to `main`: the
  first of the three pieces of evidence for gate E2-1. K-18, the table of kernels
  under self-composition (second audit). K-15, the computations for kernel K1 (first
  audit): the given script samples outside one case and builds no real inputs; the
  builder's extension does; exact values of $L$, $L_m$, $D$ of $T_2^n$ for small $n$.
- **Stuck, ruled.** K-11, prior art for kernel K1: two fails. Ruling
  `2026-12-13-K-11-chair-1.md`: a third attempt; a sheet does not rank printed
  passages; an archived copy of an open-licence file is an open copy. The third scout
  run is handed in; its diff read is running (run 288). Two passages of Chukhin,
  Kulikov, Mihajlin, Smal 2026 and a 2010 source they credit are set beside the lemma
  of N29; whether they are the same device is left to K-14. For the protocol of N27:
  no source found after the searches of three scout runs and one audit.
- **In rework.** R-01, the reach table: second builder run merged to `team/r`; its
  audit is queued (run 289).
- **Where the gates stand.** E2-1: M-10 audited; R-01 in its second round; K-06 not
  started, its inputs are ready. E2-K1: K-12 ruled; K-11 in its third audit; K-14 not
  started.
- **Next, in this order.** The verdict of run 288. After 19:30: the audit of R-01;
  K-14 (builder, one-sided coins, with section 1 of the addendum); K-06 (builder, the
  note for gate E2-1); the second run of K-15 (claim 4 of N39); short scout runs for
  K-19, K-20 and K-21; the audits of M-11, M-12, M-13 and K-10. K-13 and K-17 wait for
  gate E2-K1.
- **For the owner.** (1) Sources to fetch by browser into `sources/pdf/`, reported
  open by licence but closed to a script: Bollobás, Scott 2007; Ueno 2012 (COCOON,
  doi 10.1007/978-3-642-32241-9_37). No open copy found: Krichevskii 1964, Hansel 1964,
  Khrapchenko 1971, Newman 1991, Karchmer, Kushilevitz, Nisan 1995, the publisher
  versions of Beimel and others 2010. (2) For the analysis session: the status line of
  N27 says "exhaustively" where the given script samples; the definition of a witness
  tree in N26 lacks a condition. (3) A question from the R-01 builder: does "above
  linear size for circuits" in hypothesis X2 include restricted classes such as
  depth-$d$ threshold circuits and $\mathsf{AC}^0$?

## Checkpoint 16, 13 Dec 2026, 22:51 EST: two crashes of the machine; the memory watch; addendum 2 (block 5)

- **Profile.** `standard`. Usage watch now: 40 percent of the five-hour window (resets
  02:30), 19 percent of the week. Memory watch now: the team at 0.4 GB of 40; guard on.
- **The crashes.** The owner's machine went down at about 19:58 and the chair's session
  ended again at about 20:48. The owner's word of 22:25: memory was the cause; the team
  held more than 50 GB on a machine of 16 GB. Nothing committed was lost either time.
  Cut and made anew by fresh agents: runs 292, 293 and 294 (as runs 295, 296 and 298),
  and run 300 (as run 301). The record is in "Chair's notes" of `e2/BOARD.md` and in
  sections 6 and 7 of `ops/LESSONS.md`.
- **The memory watch.** `tools/mem_watch.py`, on the owner's word, wired in
  `.claude/settings.json`: a line at each prompt, a notice at 30 GB, a cap for each job
  (8 GB unless a brief names another), a guard that stops the largest job at 40 GB. The
  rule is `ops/LOAD.md`, "Memory"; the common briefs and the role files carry it. At
  most one computation run at a time.
- **Taken in since Checkpoint 15.** The draft note K-22 with its script (seeds N41 to
  N46, issues K-22 to K-26 and Z-27), by the chair session of 20:10. Addendum 2 to
  package K1, `WP-K1-ADD2.md` (seeds N47 to N57, issues K-27 to K-30, K-07 moved up),
  with three programs and two logs, filed in `checks/` as `K-30_*`, unchanged and not
  run by the chair.
- **Runs.** 288 to 304, as the run log of `e2/BOARD.md` lists them. Running: 301 to 304.
- **Audited-pass.** K-11, prior art for kernel K1 (third audit, run 288), merged to
  `main`.
- **Audited-fail, in rework.**
  - K-06, the note for gate E2-1 (run 298): six major defects, all in part 6 or by
    omission, nineteen minor; parts 1 to 5 and 7 match their files, by the auditor. The
    second builder run is running (run 302).
  - K-14, one-sided coins (run 297): three major defects, eighteen minor; the
    mathematics of sections 1 to 4 and 6 to 8 confirmed, by the auditor. The second
    builder run is running (run 303).
- **Stuck, ruled.** R-01, the reach table: two fails (runs 263, 289); ruling
  `2026-12-13-R-01-chair-1.md`; the third builder run is handed in (run 296). Its
  audit, a diff read, was cut once (run 300) and is running anew (run 301).
- **Handed in, not audited.** The second run of K-15, `notes/k/K-15b-tiny-bases.md`
  (run 295): its audit is owed and takes the computation place next. The sheet of K-22
  (run 299): its audit is running (run 304). M-11, M-12, M-13 and K-10 as before.
- **Where the gates stand.** E2-1: M-10 audited; K-06 in its second builder run; R-01
  in its third audit. E2-K1: K-11 audited; K-12 ruled; K-14 in its second builder run.
- **Next, in this order.** The verdicts of runs 301 and 304. The diff reads of K-06 and
  K-14 when their builders hand in. The audit of the second run of K-15. K-07 (scout,
  tree evaluation). Short scout runs for K-27, K-28, K-19, K-20 and the scout part of
  K-21. The audits of M-11, M-12, M-13 and K-10. Then K-30 (computation), K-25, Z-27,
  K-29. K-13 and K-17 wait for gate E2-K1.
- **For the owner.**
  1. The push is the owner's: the session's permission mode refuses `git push`. Pushed
     by the owner at about 22:50: `main` at `bb70e69`, `team/k` at `7b6c3c2`, `team/m`
     at `10c27fa`, `team/r` at `8aed276`. What is committed after that waits for the
     next push.
  2. The source of K-22 has no DOI and no arXiv number, by the scout's hand-in, which
     is not audited yet. The sheet cites it by repository, full commit hash, path and
     date. Rule 5 of `CLAUDE.md` asks for a DOI or an arXiv identifier: the owner
     decides whether that form of citation stands.
  3. For the analysis session: N57 says that sheet K-15 left the cell of the monotone
     depth of the square of the majority of three open. The second run of K-15 was
     merged after the commit that the addendum read. It hands in the same value, by
     another program. Neither is audited.
  4. The guard stops the largest job at 40 GB. The owner said "when possible"; the
     chair set the mark and reported it. The owner may set another.
  5. Carried from Checkpoint 15: the sources to fetch by browser, listed there; the
     question of the R-01 builder on the words "above linear size for circuits" in
     hypothesis X2.

## Checkpoint 17, 13 Dec 2026, 23:40 EST: the mark of the usage window; six audits, six fails, five rulings (block 5)

- **Profile.** `standard`. Usage watch now: 96 percent of the five-hour window (resets
  02:30), 27 percent of the week. Nothing is in flight. Nothing is dispatched before
  the reset. Memory watch: the team at 0.4 GB of 40; guard on; no job was stopped.
- **Runs.** 301 to 311, as the run log of `e2/BOARD.md` lists them. All handed in.
- **Audits of this stretch: all six failed, each on a narrow part.**
  - R-01, third audit (run 301): three major, seven minor; fourth audit (run 310),
    after a fourth builder run (306): three major, seven minor. The cells and the
    lemmas hold in both; the reading columns fail in both.
  - K-14, second audit (run 305), after a second builder run (303): three major, all
    in the section on what is in print, six minor; third audit (run 311), after a
    third builder run (309): one major, a quotation that is missing, seven minor. The
    mathematics outside that section is confirmed by both, and by the first audit.
  - K-06, second audit (run 308), after a second builder run (302): three major,
    eleven minor; five of the six major defects of the first audit fixed; four pages.
  - K-22, first audit (run 304): one major, sixteen minor; the thirteen statements of
    the source, the price theorem, the saved copy and the registry search confirmed.
- **Rulings** (in `ledger/`, none rules anything proved or audited):
  - `2026-12-13-R-01-chair-2.md`: a fourth attempt; sentences about the whole table
    only as lists of rows.
  - `2026-12-13-R-01-chair-3.md`: the issue is split. R-01a is the record (the
    conventions, the table of cells, the four lemmas): one builder run and an audit
    are owed. The reading columns go to R-04 as a draft.
  - `2026-12-13-K-14-chair-1.md`: a third attempt, limited to the section on what is
    in print, with a rule for it: quotations, a yes or no on "does it state the
    lemma", a table of shared elements, no relation words.
  - `2026-12-13-K-14-chair-2.md`: the mathematics is separated and goes to a blind
    referee; one last run for that section, to quote and not to argue. This ruling
    changes item 6 of ruling 1 and says so.
  - `2026-12-13-K-06-chair-1.md`: a third attempt, limited to three major defects and
    the minor ones; rules for sentences about the sheets, for status words and for
    room on the page.
- **Handed in, not audited.** The short scout run for K-27 (run 307):
  `notes/k/K-27-prior-art.md`. The second run of K-15, M-11, M-12, M-13 and K-10, as
  before.
- **New on the board.** R-01a; R-06 and R-07 (from the audits of R-01); K-31 (from
  the audit of K-14). Rule 5 of `CLAUDE.md` now names the `github` tag, on the owner's
  word.
- **Where the gates stand.** E2-1: M-10 audited; K-06 stuck, its third builder run
  owed; R-01 split, R-01a one run and one audit from done. E2-K1: K-11 audited; K-12
  ruled; K-14: the mathematics confirmed by three audits and owed to a blind referee,
  the section on what is in print one run and one diff read from done.
- **What the six fails have in common** (the chair's reading): the proofs and the
  cells that quote files held every time. What failed was text that sums up, relates
  or recommends: reading columns, decisions on how a printed passage relates to a
  lemma, a recommendation with its table. The rulings answer in one way: such text is
  written as a list of rows or as a quotation, or it is dropped.
- **Next, after the reset at 02:30, in this order.** The run for R-01a and its audit.
  The third builder run of K-06 and its diff read. The last run for section 5 of K-14
  and its diff read; the blind referee for K-14. The second scout run of K-22 and its
  diff read. The audit of the second run of K-15 (the one computation place). K-07.
  The short scout runs for K-28, K-19 and K-20; the audit of the scout note of K-27.
  The audits of M-11, M-12, M-13 and K-10. Then K-30, K-25, Z-27, K-29.
- **For the owner.**
  1. The push is the owner's. Pushed last at about 23:00. What is committed since
     then, on `main`, `team/k` and `team/r`, waits for the next push.
  2. The week stands at 27 percent after its first day. A full five-hour window costs
     about 12 percent of the week. By the owner's standing word the chair goes on
     across the reset at the usual marks. The owner may set a daily figure.
  3. Held in the repository: the audit of run 305 reports that Lemma 1 of Feder,
     Kushilevitz, Naor and Nisan 1995 is false as printed, by a small counterexample.
     The builder of run 309 reports the same from its own check. Nobody else has
     checked it. Issue K-31 is a scout run on it. Nothing of it leaves the repository
     without the owner's word.
  4. Three questions on the charter have come out of R-01 and will be put at gate
     E2-1: whether "circuits" in hypothesis X2 means general circuits only; whether
     test 5 lets each oracle gate compute a function of its own; whether a bound that
     survives oracle gates with a loss counts as surviving.
  5. The form of the `github` tag, `github:<owner>/<repository>@<full commit hash>`
     with the path, is the chair's choice. The owner may set another.
  6. Carried from Checkpoints 15 and 16: the sources to fetch by browser; the note for
     the analysis session on N57 and the second run of K-15.

## Checkpoint 18, 14 Dec 2026, 03:27 EST: both gates open; K-14 proved; the window at its mark (block 5)

- **Profile.** `standard`. Usage watch now: 96 percent of the five-hour window (resets
  07:30), 41 percent of the week. Nothing is in flight. Memory watch: the team at 0.4 GB
  of 40 all night; guard on; no job was stopped.
- **Runs.** 312 to 332, as the run log of `e2/BOARD.md` lists them. All handed in.
- **Gate E2-K1 is open** (`notes/gates/e2-gate-K1.md`). K-14 is ruled: its numbered
  statements are **proved** (`ledger/2026-12-14-K-14-chair-3.md`), after a pass on the
  fourth audit (run 316) and a blind referee (runs 315 and 321: accept). The ceiling of
  N29 is among them. The owner decides whether K-13 and K-17 run.
- **Gate E2-1 is open** (`notes/gates/e2-gate-1.md`). Its three pieces of evidence are
  audited: M-10; the note K-06, pass on its fourth audit (run 325); the reach table as
  a record, R-01a, pass on its third audit (run 330), after R-01 was split. The owner
  decides the working target, whether R-05 starts, which trail wakes, and three
  questions on the charter.
- **K-22 is audited** by the ruling `ledger/2026-12-14-K-22-chair-2.md`, after three
  audits and a checked cut (run 332): the statement sheet of the two preprints stands;
  its column of Lean counterparts, which failed twice, is a draft for the new issue
  K-22a.
- **Rulings since Checkpoint 17:** `2026-12-14-K-14-chair-3.md` (proved),
  `2026-12-14-K-06-chair-2.md`, `2026-12-14-R-01a-chair-1.md`,
  `2026-12-14-K-22-chair-1.md`, `2026-12-14-K-22-chair-2.md`.
- **Handed in, not audited.** The sheet of K-07 on tree evaluation (run 327). The
  scout note of K-27. The second run of K-15. M-11, M-12, M-13 and K-10, as before.
- **Merged to `main`:** `team/k` (K-14, K-06, K-22) and `team/r` (R-01a).
- **Work package K2.** `WP-K2.md` stood in the root at the reset, dated 00:00, with no
  word of the owner to the chair. It is committed unchanged and not acted on. Its
  section 0 asks for the owner's word and for the share of the runs.
- **What is stopped.** The gated lines: R-05 and Z-22 to Z-25 (gate E2-1); K-13 and
  K-17 (gate E2-K1). The chair also holds the other lines until the owner is back.
  That departs from the rule that the other lines keep running at a gate. The reasons:
  the week stands at 41 percent after its first day, and two gates and a work package
  wait for decisions that set the order of the work.
- **Owed, in this order, when work goes on.** The audits of K-07, of the second run of
  K-15 (the one computation place) and of the scout note of K-27. The short scout run
  of K-28. The audits of M-11, M-12, M-13 and K-10. A diff read of the lines of K-14
  that changed after its last audit. K-16. The scout runs of K-19, K-20 and K-21. Then
  K-30, K-25, Z-27, K-29, K-22a, K-31, R-06, R-07.
- **For the owner.**
  1. The two gates, as above.
  2. `WP-K2.md`: the word to act on its section 0, and the share of the runs.
  3. The push is the owner's. `main`, `team/k` and `team/r` are ahead of the remote.
  4. The week: 41 percent after one day. The owner may set a daily figure.
  5. Sources: the J. ACM text of Williams 2025 is open by licence and refuses scripts
     (reported by the scout of K-07, not audited); the lists of Checkpoints 15 and 16
     stand.
  6. Held in the repository: the check on Lemma 1 of Feder, Kushilevitz, Naor and
     Nisan 1995 (issue K-31).

## Checkpoint 19, 14 Dec 2026, 09:24 EST: the owner's word applied; work package K2 taken in; the window near its mark (block 5)

- **Profile.** `standard`. Usage watch now: 88 percent of the five-hour window (resets
  12:30), 54 percent of the week. One run in flight (349). Memory watch: no job near
  the cap; the watch stopped one rerun of an audit at its cap of 8 GB, as meant.
- **The owner's word of 14 Dec** (`notes/gates/e2-owner-word-2026-12-14.md`), applied
  after the reset of 07:30: the chair goes on across resets, by night too
  (`ops/LOAD.md`); gate E2-K1 decided (the first half of K-13 runs; the rest of K-13
  and K-17 stay); the three questions on the charter answered, with the owner's
  wording now in `e2/CHARTER.md` (test 5; the "Refuted by" cell of X2); work package
  K2 taken in as its section 0 says. **Not decided at gate E2-1:** the working target,
  whether R-05 starts, which trail wakes; R-05 and Z-22 to Z-25 stay stopped.
- **Work package K2.** Seeds N58 and N59; `notes/k/game/RULES.md` and `GAME.md`;
  `prompts/brief_game_player.md` and `brief_game_judge.md`; issues K-32 to K-35; gate
  E2-K2 in `ops/PROTOCOL.md`. The share of the runs is the file's default: one round
  per block, after the gate work. In `GAME.md` the chair woke arenas GA-3 (K-14 is
  ruled) and GA-5 (K-07 passed).
- **Runs.** 333 to 349, as the run log of `e2/BOARD.md` lists them.
- **Audited-pass in this stretch.** The first half of K-13, the lower bounds of N25
  (run 337): derived, audited once; no ruling yet. The second run of K-15 (run 336):
  computed; two cells open. K-07, the sheet on tree evaluation, on its third audit
  (run 347), after the ruling `2026-12-14-K-07-chair-1.md`. All merged to `main`.
- **Audited-fail, in rework.** K-16, the page on what kernel K1 says (run 348): two
  major defects in the paragraph for the catalogue, fifteen minor; the second builder
  run is running (run 349); then a diff read by the same auditor.
- **Handed in, not audited.** K-27 and K-28: the builder notes and the scout notes.
  K-32, the scout note for the opening of the game. K-30, the tiny squares, partial.
  M-11, M-12, M-13 and K-10, as before.
- **Held in the repository.** Two findings on printed texts, each by one auditor: the
  lemma of the 1995 paper (issue K-31) and the parameters in a printed proof of the
  tree-evaluation result (issue K-36).
- **Next, after the reset of 12:30, in this order.** Round 1 of the game: K-33 and
  K-34 together, each under `prompts/brief_builder.md` and
  `prompts/brief_game_player.md`; the sheets are `notes/k/game/G1-refuter.md` and
  `G1-excluder.md`; after the round the chair updates `GAME.md` as section 9 of
  `RULES.md` says. The diff read of K-16. The audit of K-30 (the one computation
  place). The audits of K-27 and K-28 with the attack sheets of round 1; the audit of
  K-32. A repair of the minor defects of K-13 and a blind referee, then a ruling. The
  audits of M-11, M-12, M-13 and K-10. A diff read of the lines of K-14 changed after
  its last audit. Then K-29, K-19, K-20, K-21, K-25, Z-27, K-22a, K-31, K-36, R-04,
  R-06, R-07.
- **For the owner.**
  1. Gate E2-1: the working target, R-05, the trails.
  2. The week: 54 percent on its second day; a full window costs about 12 percent. At
     this pace the mark of 80 percent comes tonight. The owner may set a figure.
  3. The journal text of the paper of Williams (open by licence, refuses scripts): by
     browser into `sources/pdf/`. Open copies asked for by scouts: Khrapchenko 1978,
     Gaskov 1978, Raz and Wigderson 1989.
  4. The push is the owner's.
- **Added at 10:54, at the stop mark (97 percent of the window).** Since the lines
  above: the second builder run of K-16 is handed in and merged into `team/k` (run
  349). Its diff read (run 350) came back unclear: the stop notice of the usage watch
  cut it short after the body of the page; no major defect found in the body; the
  annexes not read. The rest of that read goes first after the reset of 12:30, by the
  same auditor; then round 1 of the game and the audit of K-30. No run is in flight.
  The memory guard ended after its twelve hours and was started again. The timer to
  the reset ends at 12:31.

## Checkpoint 20, 14 Dec 2026, 14:04 EST: round 1 of the game played and audited; K-13 (first half) ruled proved; the window near its mark (block 5)

- **Profile.** `standard`. Usage watch now: 87 percent of the five-hour window (resets
  17:50), 67 percent of the week. One run in flight (371). Memory watch: no job above
  1 GB in this stretch; the guard was started again at 10:54.
- **Runs.** 351 to 374, as the run log of `e2/BOARD.md` lists them.
- **Ruled.** K-13, first half: **proved**, for the statements that
  `ledger/2026-12-14-K-13-chair-1.md` lists: outright, among others, N25 (b) for every
  $n\ge2$ and the lower end of the constant per level; as implications from one
  printed bound, the statements with the factor $\log n$. Three audits and a blind
  referee. K-28: ruling 1 allowed a third, limited run after two fails; it passed.
- **Audited-pass in this stretch, all on `main`.** K-16, the page for the owner on
  what kernel K1 says (run 351). K-27, the anatomy of a refuter, N47 to N49 (run 361).
  K-28, the one-bit obstruction, N51 to N55 (run 374, third audit). K-30, tiny
  squares, as partial (run 358): its parts (ii) and (iii) go on as the new issue
  K-30a. K-32, the sheet for the opening of the game, twice (runs 355, 367).
- **The game (work package K2).** Round 1 is played (runs 352, 353) and entered in
  `notes/k/game/GAME.md`. Audits after the round: the notes K-27 and K-28 with the
  attack sheets; one judge audit (run 362); one scout run with its audit (runs 363,
  367). Result: no end of the scoreboard moved. N58, claims 1 and 2, passed the judge
  audit (claim 2 with one hypothesis added): derived, audited once. N58, claim 4, in
  the form "one-sided schemes save $O(1)$ on a generic kernel", is not established:
  given up by its own line, and the form put in its place failed the judge audit. It
  is struck, its scoreboard entry with it, and test case T7 is suspended, as
  `WP-K2.md`, section 10, item 6, foresaw. Row GO-4 is disputed: the refuter's
  counterexample, confirmed by an audit's rerun, refutes the row's wording, not the
  note behind it. The depth bound that N58 took from memory is in print (Lozhkin
  1983), sourced and audited. The first run of K-35 (the 25 compositions of monotone
  functions on 3 bits) is handed in; its audit is in flight (run 371).
- **Audited-fail, open.** The scout note `notes/k/K-27-prior-art.md` (run 372): one
  major defect, a relation word reversed; ten minor. A second scout run is owed.
- **Handed in, not audited.** The scout note `notes/k/K-28-prior-art.md`. K-35 (audit
  in flight). M-11, M-12, M-13 and K-10, as before.
- **Held in the repository.** As before: issues K-31 and K-36.
- **The chair's readings in this stretch, for the owner to confirm or overrule.**
  (a) An annex was allowed for the proofs of N58, beside the three pages of a move
  sheet. (b) No item of the game is struck on the fail of the note behind it while the
  note is in repair. (c) T7 is suspended until a statement on one-sided schemes passes
  an audit. (d) One round per block is read as: the next round after the next
  checkpoint, when the audits of the last round are in.
- **Next, after the reset of 17:50, in this order.** Round 2 of the game: K-33 and
  K-34 together; the dispatch names the audits of round 1 and says that T7 is
  suspended. The audit of K-35, if not in. The second scout run on the K-27 scout note
  and its diff read. The audit of the K-28 scout note. Then the audits of M-11, M-12,
  M-13 and K-10; a diff read of the lines of K-14 changed after its last audit; the
  computation that the refuter's sheet asked (a later run of K-35). Then K-19, K-20,
  K-21, K-29, K-25, Z-27, K-22a, K-30a, K-31, K-36, R-04, R-06, R-07.
- **For the owner.**
  1. Gate E2-1 is open as before: the working target, R-05, the trails.
  2. The week: 67 percent. At this pace the mark of 80 percent comes tonight and the
     stop at 95 percent tomorrow morning; then nothing runs until Sunday 09:00. The
     chair goes on at the marks, as the owner said, unless told otherwise.
  3. Sources with no open copy found: Gaskov 1978 (Problemy Kibernetiki 34, pp. 265
     to 268), on which one step of the depth bound rests; Khrapchenko 1978; Raz and
     Wigderson 1989. The journal text of the paper of Williams, by browser.
  4. The heads of the notes K-12 and K-15 still carry earlier status words; the board
     and the rulings are right. To be mended when each note is next touched.
  5. The push is the owner's.
- **Added at 14:11.** The audit of K-35 is in (run 371): pass, nine minor defects; all
  25 values recomputed by a method of the auditor's own. The monotone depth is the sum
  of the two depths in every one of the 25 pairs. No run is in flight. The timer to
  the reset ends at 17:51.

## Checkpoint 21, 14 Dec 2026, 20:22 EST: the owner's decision table applied; rounds 2 and 3 of the game; gate E2-K2 open; K-37 ruled proved; the week at its checkpoint mark (block 5)

- **Profile.** `standard`. Usage watch now: 85 percent of the five-hour window (resets
  23:10), 80 percent of the week. The stop mark of the week is 85 percent, by the
  owner's word of 14 Dec (`ops/LOAD.md`). No run in flight. Memory watch: largest peak
  of a job in this stretch 2.01 GB; the guard is on.
- **The owner's word of 14 Dec, 16:57** (`notes/gates/e2-owner-word-2026-12-14-b.md`):
  a decision table of eleven items, recorded word for word with the chair's reading,
  two readings confirmed by the owner, and applied: the weekly stop; four rules of the
  game (`notes/k/game/RULES.md`, section 10); gate E2-1 decided; R-05 after the weekly
  reset; no trail wakes; the findings of K-31 and K-36 stay held, one independent
  check each before anything leaves; missing sources do not block.
- **Runs.** 375 to 394, as the run log of `e2/BOARD.md` lists them.
- **Ruled.** K-37, Corollary M extended to $H'$: **proved**, for the statements that
  `ledger/2026-12-14-K-37-chair-1.md` lists. Three audits and a blind referee. For
  $H'$ the limit on methods is the one that K-05 proves for $H$, on the same range but
  for $m=3$. The owner's order at gate E2-1 is carried out.
- **Gate E2-1: decided** by the owner (`notes/gates/e2-gate-1.md`, last sections): aim
  at $H'(t)$; tools for $H(t)$; rung L1 of N59 as the test case, in place of Atom(1).
- **Gate E2-K2: open** (`notes/gates/e2-gate-K2.md`). The game rests. Rounds 2 and 3
  are played (runs 375, 376, 384, 385). Judge audits after round 3: GA1-A and GA1-B,
  the excluder's two lemmas on separated messages, passed (run 387); R2-1, the
  refuter's register construction, is struck on one sentence about memory and entered
  again without it as R2-1a (run 388). The open question did not move. 19 runs.
- **Audited-pass in this stretch, on `main`.** K-37 (three audits). The second run of
  K-35, the least costs in arena GA-1 on small cases, as partial (run 386). The scout
  note of K-27 (run 392).
- **Audited-fail, open.** The scout note `notes/k/K-28-prior-art.md` (run 391): four
  major defects; a preprint that it missed states N53, claim 3, for the game (arXiv
  2609.01759v1, by the audit's reading). Until its repair, section 8 of the builder
  note K-28 is not to be quoted for what is in print.
- **The order of the work that is left** (the owner's word, item 1). It holds for what
  the budget still allows before the stop, and after the weekly reset of Sunday 20
  Dec, 09:00.
  1. The scout note of K-28: a second scout run, with the missed source read in the
     full text and every query word for word; then a diff read.
  2. Section 8 of the builder note K-28 brought in line with the repaired scout note:
     a short builder run and a diff read.
  3. R-05, the first-principles memo, after the weekly reset: a scout run first; the
     test case is rung L1 of N59.
  4. The game, if the owner says go on at gate E2-K2: the answer on R2-2; round 4; the
     computation that both lines asked (the least costs in arena GA-2 on small cases);
     the four scout questions on record.
  5. The audits owed since 9 Dec: M-11, M-12, M-13, K-10.
  6. A diff read of the lines of K-14 changed after its last audit.
  7. The heads of the ruled notes brought up to date with their rulings (K-12, K-13,
     K-15, K-37): one mechanical run, the changes checked by a script.
  8. K-37a, K-37b; K-30a (depth 5 with negations for the square of the majority of
     three); K-21, then K-29, which wakes arena GA-4; K-19, K-20; K-25; Z-27; K-22a;
     R-04; R-06; R-07.
  9. K-31 and K-36: one independent check of each held finding.
  10. A pass over the minor defects on record: K-13, K-16, K-27, K-28, K-30, K-32,
      K-35, K-37.
- **For the owner.**
  1. Gate E2-K2: go on as it is, narrow, change the briefs, or stop. The chair
     proposes: go on after the weekly reset, one arena for each line named by the
     owner for each round, one judge audit for each line and one computation after a
     round.
  2. After the weekly reset: whether the stop mark of the week is 85 or 95.
  3. Sources with no open copy found, as before: Gaskov 1978, Khrapchenko 1978, Raz
     and Wigderson 1989; the journal text of the paper of Williams. They block nothing.
  4. The push is the owner's.
- **Added at 20:39.** Item 1 of the order is done: the scout note of K-28 was repaired
  (run 395) and passed its diff read (run 396); it is on `main`. For N53, claim 3, at
  distance exactly $d$ a source is now on record (arXiv 2609.01759v1, Theorem 4.2);
  the part for distance at most $d$ stays "no source found". Item 2 is next: section 8
  of the builder note K-28. Usage: 94 percent of the window (resets 23:10), 81 percent
  of the week. No run is in flight.
- **Added at 01:11, 14 Dec (by the clock already 15 Dec is near): the team is stopped
  for the week.** After the reset of the window the weekly figure read 83 percent, of
  which 2 came from the chair's own waking turn (`ops/LESSONS.md`, section 1; the
  reading in `ops/LOAD.md` is corrected). Item 2 of the order needs more than the 2
  percent that are left before the stop mark of 85, so it is not started. No run is
  in flight; nothing is uncommitted; the memory guard is stopped by the chair. The
  order of the work that is left stands from item 2. The next chair session starts
  after the weekly reset of Sunday 20 Dec, 09:00, from the read-first files, and asks
  the owner once whether the stop mark of the week is 85 or 95.
