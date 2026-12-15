# Gate E2-K2: the game on trail C1 after round 3

Written by the chair on 14 Dec 2026, 19:54 EST, as section 4 of `WP-K2.md` and the row
E2-K2 of `ops/PROTOCOL.md` ask. The game rests from now on: no round 4, and no run
that a sheet of round 3 asked, before the owner decides. The books are
`notes/k/game/GAME.md`; what follows only points into them. Nothing here is the
chair's judgement of the mathematics.

**The owner decides:** go on as it is, narrow to one arena, change the briefs, or stop.

## 1. The scoreboard, at the opening and after round 3

Only audited entries count as moved. "Held" means: passed a judge audit, or held
correct as stated by one; derived, audited once; no ruling.

| Arena | Opening, 13 Dec | After round 3, audited | Claimed, not audited |
| --- | --- | --- | --- |
| Open question, the largest rate $t^*(m)$ | $2\log m\le t^*(m)\le m+\lceil\log m\rceil$ | unchanged | |
| GA-0, small cases | the square of $\mathrm{maj}_3$: monotone depth 6; with negations 5 or 6 | the 25 compositions of monotone functions on 3 bits: monotone depth is the sum in every pair (K-35, computed); the counts of N57 confirmed (K-30, computed); with negations still 5 or 6 (K-30a, open) | |
| GA-1, separated messages | saving 0; no bound beyond the general ones | held: the largest saving is 0 for an outer AND or OR (GA1-A); cost at least $\log_2\frac{L(f)+2}3+D(g)$ for all $f,g$ (GA1-B). Computed: saving 0 in every small case decided (K-35b: $(2,2)$, $(3,2)$, 44 of 59 classes of $(2,3)$) | GA1-C: saving $O(\log m)$ for all $f,g$ |
| GA-2, one-row messages | saving 0; no bound | unchanged | R3-1: a saving of 1 by rounding at $(3,5)$; GA2-A: about half of the outer part is paid |
| GA-3, advice of one side | excluder: "$O(1)$ for a generic kernel" (N58, claim 4) | that entry is **struck**. Held: N58, claims 1 and 2 (the second with one hypothesis added), and the lemma behind claim 4 as stated (GO-7d). The ceiling of N29 is proved (K-14) | |
| GA-5, memory | asleep | awake. Held: with $m+3$ registers the rate of the length is at most $\log(4m^2+2m)$ for every kernel, under a set of instructions that is the sheet's reading (R2-1a) | R2-2, disputed at one edge |
| GA-6, wide interface | N49, a seed | N49 now rests on the audited note K-27 | |
| GA-4 | asleep | asleep: K-29 has not run | |

The open question did not move. What moved lies in three restricted arenas, and one
entry of the opening was lost.

## 2. Items, by line

| | Refuter line | Excluder line |
| --- | --- | --- |
| Entered in rounds 1 to 3 | R2-1, R2-2, R3-1 | GO-7a, GO-7b, GO-7c; GO-4a, GA1-A, GA1-B; GA1-C, GA2-A |
| Sent to a judge | R2-1: fails on one sentence, the rest held correct | GO-7a, GO-7b: pass; GO-7c: fail; GA1-A, GA1-B: pass |
| Struck | R2-1 as entered | GO-7 in the form "save $O(1)$"; GO-7c; GO-4 in its opening wording (conceded) |
| Entered again by the chair (`RULES.md`, section 10) | R2-1a | GO-7d |
| Standing | the opening items GD-1 to GD-5; R2-1a | the opening items GO-1, GO-2, GO-3, GO-5, GO-6; GO-4a, GO-7a, GO-7b, GO-7d, GA1-A, GA1-B |
| Disputed, or not yet attacked | R2-2 (disputed); R3-1 | GA1-C, GA2-A |

The notes behind the opening items passed their audits in this time: K-27 on its
first, K-28 on its third.

## 3. Lean paragraphs

One paragraph of an earlier round led to an item of the same line in a later round, by
the sheets' own words: the excluder's paragraph of round 2 on row GO-2, to GA2-A. Two
more items come from their own line's earlier material, not from such a paragraph:
GA1-C (a remark of the excluder's annex of round 2, and the gap that the computation
measured); R3-1 (a lean paragraph of the same round).

## 4. Runs used

Nineteen runs of the game itself: six move sheets (352, 353, 375, 376, 384, 385);
three judge audits (362, 387, 388); the scout K-32 with its audits (334, 355, 363,
367); the computation K-35 with its audits and one repair (366, 371, 379, 382, 383,
386). The package reckoned about twelve. Beside them, under their own issues: the
audits and repairs of the notes K-27 and K-28, made with the attack sheets (six runs).

## 5. What the three rounds showed about the design

These are the chair's observations on the record, for the owner's decision.

- **An attack is not an audit, and misses more than it finds.** In round 1 the
  refuter's attack on the note K-28 passed two major defects that the audit then found
  (a corollary false at $k=1$; a false constant in a proof). In round 3 the excluder's
  attack on R2-1 passed the sentence on which the judge failed it. The refuter's attack
  on GA1-A and GA1-B found no defect; the judge found seven minor ones and none major.
  Two attacks did find something first: the counterexample to the wording of row GO-4,
  which an audit confirmed, and an edge case of R2-2, which no judge has seen yet.
- **An aim from the owner gave items at once.** Round 1, without an aim, gave attacks
  and one seed written out. Round 2, with one aim for each line, gave four items in
  the two arenas named: two passed a judge audit, a third is held without one of its
  sentences, the fourth is disputed.
- **The computation was the most useful run after a round.** It tested two lemmas on
  small cases before their audit and gave the scoreboard its only computed entries.
- **What failed was what was said about a result, not the result.** The three fails
  in the game's own audits were each on a sentence that said more than was proved or
  done: the reading that a sheet proposed for N58, claim 4; the sentence on memory in
  R2-1; a check claimed in the note K-35b. In each the statements behind the sentence
  were held correct as stated. (For N58, claim 4, one point of the other line's attack
  also stays open.)
- **A round with what follows it cost five to seven runs,** not three or four.
- **Open when the game rests:** R2-2 awaits its author's answer; GA1-C, GA2-A and R3-1
  have not been attacked; three classes of K-35b are not decided; both lines ask the
  least costs in arena GA-2 on small cases; two scout questions are on record.

## 6. The chair's proposal

Go on, narrowed, after the weekly reset, for three more rounds, with these changes:

1. **One arena for each line, named by the owner for each round.** Proposed for round
   4: the excluder line on GA-1 and GA-2 (the gap $D(f)-\log L(f)$ that GA1-B leaves;
   the answer to R3-1); the refuter line on GA-5 (the range between about $m/\log m$
   and $m\log m$ register bits, which its own sheet calls open).
2. **After a round: one judge audit for each line, and one computation by default,**
   the small cases of the arena in play; a scout run only before an item is ruled.
3. **The lean paragraph stays, short, and is no longer counted.**
4. **Budget:** about six runs a round, so about eighteen runs to the next gate.

The other choices: stop here, since the open question did not move and no claim came
near the wall; or go on with one line only, the excluder line, whose items passed.
