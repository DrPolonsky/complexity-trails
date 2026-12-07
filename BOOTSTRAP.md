# Bootstrap, for the owner

Eight steps. Steps 1 to 4 take about ten minutes.

## 1. Create the repository

On GitHub create an empty private repository, for example `bridges`. Add no README,
no licence and no .gitignore. Unzip the kit, then in a terminal:

```
cd bridges-kit
git init -b main
git add -A
git commit -m "Bootstrap kit"
git remote add origin git@github.com:<your-account>/bridges.git
git push -u origin main
```

## 2. Add the reference documents

Sessions in the repository cannot open Claude Docs. For each of the two documents
named in `README.md`: open it, click its name, choose Export, then Markdown. Save the
files as

- `docs/reference/project-plan.md`
- `docs/reference/analysis-record.md`

and commit them. Put PDFs of the key papers into `sources/pdf/` (git ignores that
folder). `sources/README.md` lists which ones matter first.

## 3. Set the load

Edit the first line of `ops/LOAD.md`. It reads `profile: standard`. The choices are
`burst`, `standard` and `capped`. Use `burst` on a day on which a full weekly
allowance may be spent. Changing this one line is the whole dial.

## 4. Start the expedition chair

In the repository folder run `claude`. Pick the strongest model with `/model` and
set extra effort with `/effort` (level `xhigh`). Then paste the whole of
`prompts/chair_opening.md` as the first message.

The role files in `.claude/agents/` put builders, auditors, scouts and formalizers on
the `opus` model family at effort `xhigh`. The names are family aliases, so they
follow the current version. To change model or effort for a role, edit the `model:`
and `effort:` lines of its file.

## 5. Team of teams: three ways to run it

| Way | How | When |
| --- | --- | --- |
| A. One session | The expedition chair runs all six teams by delegating to subagents | The calibration block, and standard or capped load |
| B. One session per team | Start one session per team, each in its own git worktree, and paste `prompts/team_chair.md` with the team letter filled in. `claude agents` opens agent view, which dispatches and monitors background sessions. Cloud sessions at claude.ai/code work the same way once the repository is connected | Burst blocks |
| C. A dynamic workflow inside a session | Ask a chair to "use a workflow" for a homogeneous fan-out, such as reading thirty sources or auditing every hand-in. Watch it with `/workflows` | Large fan-outs in a burst block |

Way A is the default of this kit. In way B, list the teams that have their own chair
in `ops/LOAD.md` under `teams_with_own_chair`, so the expedition chair leaves them
alone.

What the documentation says, as read on 6 Dec 2026:

- Subagents are defined in `.claude/agents/*.md`. About 20 can run at once by default,
  and a subagent may itself spawn subagents.
- Agent view is a research preview. Dynamic workflows run up to 16 agents at once by
  default and are on all paid plans.
- Agent teams, a separate experimental feature with a lead and teammates, are not
  used by this kit.
- Running several sessions or subagents at once multiplies token usage.

## 6. Calibrate

The run budgets in `ops/LOAD.md` start from an earlier plan, not from a measurement
of this project. After the first four runs, run `/usage`, note the share of the
weekly allowance that was spent, and either tell the chair or write the numbers into
the Calibration section of `ops/LOAD.md`. The chair cannot read the meter itself.

## 7. Stop and resume

- To stop: tell the chair `checkpoint and stop`. It writes `ledger/CHECKPOINTS.md`,
  commits, and stops dispatching.
- To resume in a new session: paste `prompts/chair_opening.md` again. The chair reads
  the last checkpoint and the board and continues.
- A message sent while a session is working is queued, not lost. The session reads
  it at its next step and adjusts.

## 8. What needs you

- The decision at each gate. The chair prepares `notes/gates/gate-N.md` and stops.
- Any claim of novelty, before it is repeated outside the repository.
- A change of load profile.
- Sources that no open copy provides.
- Contact with outside experts.

## Documentation used

- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/agents
- https://code.claude.com/docs/en/agent-view
- https://code.claude.com/docs/en/workflows
- https://code.claude.com/docs/en/worktrees
- https://code.claude.com/docs/en/claude-code-on-the-web
- https://code.claude.com/docs/en/interactive-mode
