profile: standard

# Load

The first line is the dial. Its values are `burst`, `standard` and `capped`. Only the
owner changes it, in this file or by saying so to a chair.

| Profile | Teams active | Builder, scout, formalizer and auditor runs | Agents at once | Stops when |
| --- | --- | --- | --- | --- |
| burst | T, H, A, S, L, Z | up to 60 per block | up to 16 | the block's runs are spent, a gate is reached, or the owner says stop |
| standard | T and two others in rotation | about 9 per day | up to 4 | the day's runs are spent |
| capped | T and one other | up to 30 per week | up to 2 | the cap is reached |

- A block is one continuous stretch of work that ends with a checkpoint. In `burst`
  a block is planned as one weekly allowance. `capped` is planned as half an
  allowance per week.
- Team T is never paused while any work runs.
- A run is at most 45 minutes of one agent.
- An unused block costs nothing. A block that is cut short loses nothing, because
  every run ends with a hand-in.

## Calibration

The figures above are a starting point, not a measurement of this project. They come
from an earlier plan of the same owner: 13 runs of 45 minutes and 80 minutes of chair
time took about a fifth of a weekly allowance on one account. That gives about 1.5
percent of an allowance per run, chair time included.

The chair cannot read the usage meter. After the first four runs the owner reads it
(`/usage`) and fills in:

```
runs_done:
allowance_used_percent:
percent_per_run:
```

The chair then recomputes the run budget of the profile as
(share of the allowance for this block) / percent_per_run, and writes the new
number here.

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
