# Protocol

## Roles

| Role | Does | Does not |
| --- | --- | --- |
| Expedition chair | Keeps the board, dispatches issues, reads hand-ins, orders audits, rules between teams, prepares gates, writes checkpoints, guards the budget | Prove; read sources at length |
| Team chair | The same for one team, when that team has its own session | Touch other teams' folders |
| Builder | One issue per run, ending with a hand-in | Audit its own work |
| Auditor | Checks one hand-in in a fresh context and gives a verdict with reasons | See the builder's transcript; fix silently |
| Scout | Obtains sources, reads lemmas in full text, fills catalogue entries, checks citations, runs novelty searches | Claim novelty; go around a paywall |
| Formalizer | Lean statements first, then proofs, with a build and an axiom audit | Change a statement without a statement review |

A standard team is one chair with builders, auditors, a scout and a formalizer as the
work needs. The expedition is a team of teams: M, K, R, P, L, Z.

## A run

- One issue. At most 45 minutes of work. If the issue is not done, hand in the
  partial result with the exact stopping point.
- The dispatch names the issue, the files to read, the folder to write in, and the
  hand-in file.
- Output goes to the team's folder. Scripts and logs go to `checks/`.
- The run ends with a hand-in in `ledger/`.

## Audit

- Every hand-in that claims a proof, a source statement or a computation is audited
  before its status changes on the board.
- The auditor receives the hand-in and the sources. It tries to refute.
- It checks statements against sources word for word in content, proofs step by step,
  computations by independent code, Lean by a clean build.
- Verdict: pass, fail or unclear, with the list of defects. A fail returns the issue
  to open with the defects attached.
- Two fails on one issue mark it stuck. A third attempt needs a chair's ruling.
- In the capped profile every second routine hand-in is audited, and every claim of
  proof always.

## Evidence for a status

| Status | Evidence |
| --- | --- |
| proved | A written proof in the repository, audited |
| checked | A Lean file that builds, with `#print axioms` on the main theorems |
| computed | A script and its log in `checks/`, rerun by the auditor |
| sourced | The statement read in the full text of the source, with page or lemma number and read depth |
| derived | An argument made here, not yet audited |
| conjectured | A statement with the evidence for it and what would refute it |

## Sources

- Resolve every DOI or arXiv identifier and compare title, first author and year
  before use. A guessed identifier is not an identifier.
- A source with neither, kept in a public GitHub repository, is cited with a `github`
  tag in their place (rule 5 of `CLAUDE.md`; the owner's word of 13 Dec 2026):
  `github:<owner>/<repository>@<full commit hash>`, with the path of the file. Resolve
  it too: open the repository at that commit and check that the path holds the file,
  with its title and date. Search the registries first: the tag is used only when no
  DOI and no arXiv identifier is found.
- Use open copies: arXiv, author pages, open publisher pages. Never use a shadow
  library. What cannot be opened is listed for the owner.
- Record read depth: full text, sections, summary of the full text, abstract, memory.
- No more than a short attributed quotation; state results in your own words.

## Novelty

1. Search under at least three names for the statement.
2. Open the nearest sources and say how each differs.
3. Write "no source found after a search under: ...". Never write "new".
4. The owner decides whether to ask an expert and when a claim leaves the repository.

## Lean

- Statements first. A second reader compares each statement with its source or note
  before any proof work.
- A file marked done has no `sorry` and ends with an axiom audit.
- The hand-in names the Lean and mathlib versions.

## Git

- One branch per team: `team/m`, `team/k`, and so on. Chairs merge to `main` after a
  passed audit.
- Commit messages start with the issue ID.
- Nothing is pushed anywhere but this repository.

## Gates

### Gates of expedition 1 (closed)

A chair prepares `notes/gates/gate-N.md` with the evidence that the plan requires,
then stops. The owner decides.

| Gate | Decision | Evidence |
| --- | --- | --- |
| 1 | Does Proposition U stand; which open question of Pago 2023 does Team H attack | The twist note; the audit of U; the statement sheet of Pago 2023; the ranked list |
| 2 | Go or no-go on the circuit gap; does Line 2 start | 30 catalogue entries; a proof sketch for a restricted class, or a reason there is none |
| 3 | Which single line gets the deep push | Three bridges in Lean; the new lemmas; the themes memo |

### Gates of expedition 2

| Gate | Decision | Evidence |
| --- | --- | --- |
| E2-1 | Which form of the bridge statement is the working target. Whether the first-principles memo starts. Which defined trail, if any, wakes | The threshold ledger (M-10), audited. The note (K-06), audited. The reach table (R-01), audited |
| E2-2 | Go or no-go on a concrete attack; or the ruling that a named technique cannot give the bridge | The first-principles memo (R-05), read by a blind referee. The small cases (K-08). The analysis column (P-03) |
| E2-3 | Which single line gets the deep push | The Lean theorem of L-22. The verdicts on X1 to X4 |
| E2-K1 | Whether K-13 and K-17 run. The chair writes half a page to the owner: is $\varepsilon(n)$ bounded, with the constants; found in print or not, and under which searches; the ceiling of N29, ruled or not; the chair's proposal for the small case of the bridge (section 6 of `WP-K1.md`) | K-11, audited. K-12 and K-14, ruled |
| E2-K2 | After round 3 of the game on trail C1 (`WP-K2.md`, section 4): go on as it is, narrow to one arena, change the briefs, or stop. The game also stops, with a note to the owner, when a claim reaches the wall of `notes/k/game/RULES.md`, section 7, when two rounds in a row leave no item standing, or when K-07 meets the kill criterion of trail C1 | `notes/gates/e2-gate-K2.md`, half a page: the scoreboard at the opening and after round 3; the items promoted, struck and standing, by line; how many "lean" paragraphs led to an item of the same line in a later round; the runs used; the chair's proposal |

At a gate the chair writes `notes/gates/e2-gate-N.md`, checkpoints, pushes, and stops
the gated lines. The other lines keep running (the owner's rule of 7 Dec).

## Checkpoints

At the end of a block, and on "checkpoint and stop", a chair appends to
`ledger/CHECKPOINTS.md`: runs used, what was saved and where, audit verdicts, open
disputes, next issues, budget left. Then it commits and pushes.

## What goes to the owner

Gate decisions. Changes of load. Sources that no open copy provides. Any contact with
people outside. Any statement that something is new.

## Rules added for expedition 2

Text of `EXPEDITION-2.md`, Appendix B. Approved by the owner on 8 Dec 2026.

1. **Source versions.** Before a statement gets the status "sourced", the scout lists
   the versions of the source (preprint, conference, journal, corrections) and reads
   the statement in the latest one. The hand-in names the version read and says where
   an earlier version differs. Reason: the journal version of Royer 1997 withdraws
   both oracle claims of the conference version, and the analysis session carried the
   older claim for a day.
2. **Prior art first.** Every issue that asks for a proof, a construction or a
   statement of our own gets a scout run before its first builder run. The scout
   searches under at least three names, opens the nearest sources and hands in what
   is in print. The builder's brief contains that hand-in. Reason: in expedition 1 the
   splicing lemma, the decision half of Proposition U and the devices of the hypercube
   theorem were found in print after they were built.
3. **No calibration block.** The usage watch gives the reading. The chair opening is
   Appendix A of `EXPEDITION-2.md`; it names no gate of expedition 1.
4. **Threshold statements.** A threshold or a bound is written with its problem,
   model, basis, size measure, depth and uniformity. A row of the ledger that lacks
   one of them is not done.
5. **Seeds.** A statement taken from `EXPEDITION-2.md` or from `docs/reference/` has
   the status written beside it there. An auditor treats it as it treats a builder's
   hand-in.
