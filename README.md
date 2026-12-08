# Bridges from code to extension

A research repository run by Claude Code teams.

It collects theorems of one shape: a bound on the cost of a code forces structure on
what the code computes, and the target is shown not to have that structure. Such a
theorem is called a bridge. Expedition 1 (6 to 8 Dec 2026; root `CHARTER.md`,
`STATE.md`, `BOARD.md`, frozen) studied linear equations over finite fields under
symmetric computation. Expedition 2 (`e2/`) studies what a bridge for unrestricted
code would have to be: amplification theorems, the locality barrier, and the
composition form of $\mathsf{NC}^1$ against $\mathsf{P}$.

Start with `BOOTSTRAP.md`.

| File or folder | What it holds |
| --- | --- |
| `BOOTSTRAP.md` | Steps for the owner: repository, reference documents, load, first session |
| `CLAUDE.md` | Operating rules that every session loads |
| `CHARTER.md` | Purpose, the main expedition, the lines, targets, hypotheses, tests |
| `STATE.md` | What is known at kickoff, each item with its status and its audit points |
| `BOARD.md` | The work items, by team |
| `EXPEDITION-2.md` | The kit of expedition 2 (8 Dec 2026): setup, charter, trails, seed statements, board, gates, the chair opening, sources |
| `e2/` | The control files of expedition 2: `CHARTER.md`, `TRAILS.md`, `STATE.md`, `BOARD.md` |
| `ops/PROTOCOL.md` | How teams work: roles, runs, hand-ins, audits, gates |
| `ops/LOAD.md` | The load dial: burst, standard or capped, and the calibration |
| `prompts/` | The opening prompt for the expedition chair and for a team chair |
| `.claude/agents/` | Role files: builder, auditor, scout, formalizer |
| `catalogue/` | The bridge template and the entries |
| `ledger/` | Hand-ins and checkpoints. Work that is not here does not count |
| `checks/` | Scripts and logs of the computations done so far |
| `notes/` | One folder per team |
| `lean/` | The Lean library, created by issue L-01 |
| `sources/` | The source list with read depth; PDFs go in `sources/pdf/`, which git ignores |
| `docs/reference/` | Markdown exports of the two Claude Docs |

## Reference documents

- Project plan: https://claude.ai/artifact/PEBMf1jen8hJ9mA4DzxyR6
- Analysis record (Rounds 1 to 26): https://claude.ai/artifact/B9Pf6Dzu2h1yuqSuqN6C9S.
  The export held in `docs/reference/` is of 7 Dec 2026 and ends with Round 22.

Sessions in this repository cannot open those links. Export both to
`docs/reference/` as described in `BOOTSTRAP.md`.
