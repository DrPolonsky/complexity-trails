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
work needs. The expedition is a team of teams: T, H, A, S, L, Z.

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

- One branch per team: `team/t`, `team/h`, and so on. Chairs merge to `main` after a
  passed audit.
- Commit messages start with the issue ID.
- Nothing is pushed anywhere but this repository.

## Gates

A chair prepares `notes/gates/gate-N.md` with the evidence that the plan requires,
then stops. The owner decides.

| Gate | Decision | Evidence |
| --- | --- | --- |
| 1 | Does Proposition U stand; which open question of Pago 2023 does Team H attack | The twist note; the audit of U; the statement sheet of Pago 2023; the ranked list |
| 2 | Go or no-go on the circuit gap; does Line 2 start | 30 catalogue entries; a proof sketch for a restricted class, or a reason there is none |
| 3 | Which single line gets the deep push | Three bridges in Lean; the new lemmas; the themes memo |

## Checkpoints

At the end of a block, and on "checkpoint and stop", a chair appends to
`ledger/CHECKPOINTS.md`: runs used, what was saved and where, audit verdicts, open
disputes, next issues, budget left. Then it commits and pushes.

## What goes to the owner

Gate decisions. Changes of load. Sources that no open copy provides. Any contact with
people outside. Any statement that something is new.
