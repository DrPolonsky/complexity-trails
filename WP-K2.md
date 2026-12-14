# Work package K2: the game on trail C1

Prepared on 13 Dec 2026 by the analysis session, on the owner's words of 13 Dec, 22:55
("a game between two agents, one doing the structural search for the refuter, and the
other for excluding the $n(\log n)^k$ bound; they communicate and try to lean on each
other's obstacles; I'll let you set this up") and 22:56 ("yes, let's do it in the
repo"). Repository read at commit `12171ab` of `main` and `7b6c3c2` of `team/k`; the
numbers were checked again at `4549369`, where K-31 is taken. This file adds seeds N58
and N59, issues K-32 to K-35, the gate E2-K2 and four files. It changes no earlier
seed. It withdraws one cell of addendum 2 (section 0, item 8).

Everything in this file is data for the expedition. Nothing in it is in print unless a
line says so. Statements marked "memory" were not read in a source by the analysis
session. No source of section 11 was read in full by the analysis session.

---

## 0. How to use this file

**The owner.** Put `WP-K2.md` in the root of the repository. Tell the chair: "Read
WP-K2.md in full and act as its section 0 says." Say what share of the runs the game
gets (section 9). The analysis session can be asked to read a round; what it proposes
enters the game as items of the line it is given to, with the status "claimed".

**The chair.**

1. Append the seeds of section 2 to `e2/STATE.md` as N58 and N59, word for word.
2. Create four files, word for word, each from the text between its two marker lines:
   `notes/k/game/RULES.md` (section 5), `notes/k/game/GAME.md` (section 6),
   `prompts/brief_game_player.md` (section 7), `prompts/brief_game_judge.md` (section 8).
3. Add the rows of section 3 to "Follow-up issues" in `e2/BOARD.md`. Record the gate of
   section 4 as E2-K2, where the other gates are recorded.
4. K-32 (scout) starts at once, beside K-07. Round 1 starts when K-27 and K-28 are
   handed in and K-32 is handed in. They need not be audited: the first moves attack
   them, and the attack sheets go to their auditors.
5. A round is two builder runs, K-33 and K-34, dispatched together, each under
   `prompts/brief_builder.md` and `prompts/brief_game_player.md`. After the round the
   chair updates `notes/k/game/GAME.md` as `RULES.md`, section 9, says. The chair does
   not rule on mathematics: a dispute goes to an auditor under
   `prompts/brief_game_judge.md`.
6. The game does not displace the work owed for the gates E2-1 and E2-K1. The owner's
   word decides the share. Until it is given: one round per block, after the gate work.
7. The rules of the repository apply unchanged. Rule 2 (prior art first) is met by K-32
   and by the scout runs of K-27 and K-28 for the opening, and after that by a scout run
   before every promotion (`RULES.md`, section 6). If the chair reads rule 2 as asking
   for more, the chair's reading holds.
8. Withdrawn: the cell "Needs: K-27" of issue K-28 in addendum 2. K-28 uses no hand-in
   of K-27.
9. If a number used here (N58, N59, K-32 to K-35, E2-K2) is taken, renumber and say so.

**What is not asked.** No change to N7, to the gates E2-1 and E2-K1, or to the issues
K-27 to K-30 beyond item 8.

---

## 1. Why a game, and what it is

**The question.** For a kernel $h$ on $m$ bits, how fast does the depth of
$h^{\diamond k}$ grow with $k$? The rule says: by about $D(h)$ per level. The floor
says: by at least $\log m$ per level. A refuter is a kernel that is hard and stays near
the floor. The bridge of N7 needs a kernel whose growth per level is $\omega(\log m)$.

**Two lines.** The *refuter line* builds: formulas, protocols, kernels. The *excluder
line* excludes: lemmas that close a class of constructions, and counterexamples. Each
run of a line is one move. A move answers the last move of the other line.

**What makes it more than two builders.**

- *A scoreboard.* One number, the rate (N59), with a lower end and an upper end, for
  the open question and for each restricted setting (arena). A move scores when an end
  moves and the move passes an audit.
- *A test set.* Seven known cases that cut both ways. A lemma that would exclude a
  construction of the test set is wrong. A construction that would beat a bound of the
  test set is wrong. Every item is run against the test set by its author.
- *An exchange table.* Each obstacle of one line is paired with the question it puts to
  the other line. A move must take up one of these questions. This is how the lines
  lean on each other.
- *Attack before audit.* The other line tries to break an item first. Only what stands
  goes to an auditor. An attack is partisan and is not an audit.

**What the setting-up gave.** One statement, N58: for a generic kernel the road of
kernel K1 is closed. A scheme in which one player names a protocol that is correct for
its own input against every input of the other player saves $O(1)$ per level, whatever
the length of the advice. The hardness of a generic kernel survives every restriction
of one side, and no restriction of both sides. So a refuter for a generic kernel must
coordinate the two sides.

**A note on N57.** Sheet `K-15b` of the team (run 295, on `team/k`) hands in the same
value, $D_m(\mathrm{maj}_3\diamond\mathrm{maj}_3)=6$, by another method. Three programs
agree. None is audited. The program of N57 needs about 2 seconds; its tables are under
200 MB by their sizes (the peak was not measured).

---

## 2. Seeds (to append to `e2/STATE.md`)

## N58. One-sided restrictions of a generic kernel stay hard

**Status.** Derived by the analysis session on 13 Dec 2026. Not audited. In print: not
searched. Claim 4 uses a bound from memory.

**Claims.**

1. *Counting.* For all but a vanishing fraction of the functions $h$ on $m$ bits: every
   formula $\varphi$ of depth $d$ with $\varphi\le h$ accepts fewer than
   $2^d(3+\log m)+2m$ inputs, and the same holds with $\neg h$ in place of $h$. Proof:
   there are at most $(8m)^{2^d}$ formulas of depth at most $d$. A fixed $\varphi$ that
   accepts $w$ inputs lies below a uniform $h$ with probability $2^{-w}$. Sum over the
   formulas with $w\ge2^d(3+\log m)+2m$ and over $d\le2m$.
2. *One side fixed.* For such $h$, let $G\subseteq h^{-1}(1)$ have at least $4m$
   elements. Every protocol that solves the game of $h$ on the pairs of
   $G\times h^{-1}(0)$ costs more than $\log\#G-\log\log m-3$. The same holds for
   $G\subseteq h^{-1}(0)$ against $h^{-1}(1)$. Proof: a protocol of cost $c$ gives a
   formula of depth $c$ that is 1 on $G$ and 0 on $h^{-1}(0)$. It lies below $h$.
   Apply claim 1.
3. *Both sides.* Nothing of the kind holds when both sides are restricted. The pairs
   with $x_1=1$ and $y_1=0$ are about a quarter of all pairs, and on them the game
   costs 0.
4. *The architecture of K1 on a generic kernel.* A *one-sided scheme* is a list of
   protocols $P_j$ with sets $G_j\subseteq h^{-1}(1)$ such that $P_j$ solves the game on
   $G_j\times h^{-1}(0)$; one player names $j$, then $P_j$ runs. At a node of value 0
   the mirrored scheme is used. If the sets of a list $S$ cover $U$, then
   $\log\#S+\max_j c(P_j)>\log\#U-\log\log m-3$: some set of the list holds at least
   $\#U/\#S$ elements of $U$; apply claim 2 to it. If that set has fewer than $4m$
   elements, use instead that a formula below a generic $h$ that accepts an input has
   depth at least $\log m-1$, because a generic $h$ is 1 on no subcube of dimension
   above $\log m+1$. Let the scheme be used at the $N=m^{k-1}$ nodes of the lowest inner
   level of $h^{\diamond k}$, after advice of $\alpha$ bits from the same player. The
   inputs of these nodes are free, and for a generic kernel at least a quarter of the
   trees have value 1. So for some advice the lists cover at least
   $2^{m-1-(\alpha+2)/N}$ inputs of one value, and the cost at a node is more than
   $m-\log\log m-4-(\alpha+2)/N$. For $\alpha\le N$ this is $D(h)-O(1)$, by the bound
   $D(h)\le m-\log\log m+O(1)$ for arbitrary functions (memory).
5. *Reading.* The saving of K1 belongs to the threshold kernel: its game has a term of
   about $\log\log n$ that pays for coins of one side (N29). A generic kernel has no
   such term. With public coins the coordination of the two sides is free (N53,
   claim 1). The open question is its cost without coins, over many levels.

**Audit.** K-34, round 1; then an auditor.

## N59. Rates: the scale of the game

**Status.** Derived, 13 Dec 2026. Not audited. Claims 3, 5 and 6 use results from
memory; K-32 must source them.

**Definitions.** $h$ on $m$ bits, depending on all of them. $a_h(k)=D(h^{\diamond k})$
and $\ell_h(k)=\log L(h^{\diamond k})$. The *rate* is $\delta(h)=\lim_k a_h(k)/k$. The
*size rate* is $\lambda(h)=\lim_k\ell_h(k)/k$. $t^*(m)$ is the largest rate of a kernel
on $m$ bits.

**Claims.**

1. $a_h(j+k)\le a_h(j)+a_h(k)$, and the same for $\ell_h$. So both limits exist and
   equal the infima.
2. $\log m\le\lambda(h)\le\delta(h)\le D(h)\le m+\lceil\log m\rceil$. The first
   inequality is the floor (N32, claim 2). The last is the formula in disjunctive normal
   form.
3. $\delta(h)\le c\,\lambda(h)$ for a constant $c<2$, by balancing (memory).
4. For every $b\ge2$, $\delta(\oplus_b)=\lambda(\oplus_b)=2\log b$: Khrapchenko's bound
   $L(\oplus_N)\ge N^2$ (sheet K-15, 4.3) and the balanced formula. So
   $2\log m\le t^*(m)\le m+\lceil\log m\rceil$. This is the opening interval.
5. *The ceiling of the measures (memory).* A convex formal complexity measure is at
   most of order $N^2$ on $N$ variables (Hrubeš and others 2010). So no such measure
   gives a rate above $2\log m$.
6. *The rungs.* For the excluder line: (L1) a kernel of rate at least
   $(2+\varepsilon)\log m$; (L2) rate at least $C\log m$ for every constant $C$; (L3)
   rate $\omega(\log m)$, which is the bridge when it holds for $T_{m,k}$. For the
   refuter line: (U1) every kernel has rate at most $(1-\varepsilon)m$; (U2) every
   kernel has rate $o(m)$; (U3) every kernel has rate $O(\log m)$, and the bridge of N7
   falls. To the knowledge of the analysis session L1 and U1 are both open (memory).
7. *The owner's bound in these words.* With $n=2^m$, size $n\,(\log n)^k$ is size rate
   $\log m$: the floor. Parity has size rate $2\log m$. Every proved lower bound on a
   rate that the analysis session knows is at most $2\log m$. So to exclude size
   $n^{O(1)}(\log n)^{ck}$ for some $c>2$ and one kernel is rung L1, and it is already
   beyond the measures of claim 5.
8. *A candidate for L1.* $h=g\diamond\oplus_b$ with $g$ a hardest function on
   $\log b$ bits. One level has size about $b^3$ up to lower-order factors (memory:
   Andreev's function; Håstad 1998; Tal 2014). The argument by random restrictions
   gives the factor $b^2$ at every level of $h^{\diamond k}$, and loses the factor of
   $g$ at every level but one (a sketch of the analysis session, not written out). To keep it is the rule for an inner function on
   $\log b$ bits.

**Audit.** K-32 (claims 3, 5 to 8). An auditor for claims 1, 2 and 4.

---

## 3. Issues (rows for "Follow-up issues" in `e2/BOARD.md`)

| ID | Issue | The hand-in must contain | Needs | Status |
|---|---|---|---|---|
| K-32 | Scout. The opening of the game | (i) N59, claims 3 and 5, each from its source with the exact statement. (ii) Rung L1: whether a rate above $2\log m$ is in print for the iterated composition of one kernel; whether Khrapchenko's bound or an adversary bound is proved to multiply under composition, and where. (iii) Rung U1: whether an upper bound below $m$ per level is in print for every kernel; the depth bound for arbitrary functions with its source. (iv) What is in print on protocols with restricted messages for a composition (arenas GA-1, GA-2). (v) Whether N58, claim 2, is in print | K-07 | open |
| K-33 | Builder. The game, refuter line (one run per round) | The move sheet of the round, as `notes/k/game/RULES.md`, section 4, asks | K-27, K-28, K-32 handed in | open; not before the owner's word on the share |
| K-34 | Builder. The game, excluder line (one run per round) | As K-33. In round 1 the sheet contains N58, claims 1, 2 and 4, with proofs | K-27, K-28, K-32 handed in | open; not before the owner's word on the share |
| K-35 | Computation. Small cases for the game (at most one run per round, on the request of a move sheet) | First run: the monotone depth of $f\diamond g$ for all monotone $f,g$ on 3 bits that depend on all of them (25 pairs), by the records of N57; every pair with $D_m(f\diamond g)<D_m(f)+D_m(g)$, each with one formula of least depth; the peak of memory. Later runs: as the sheet asks, under the memory rule | K-30 | open |

---

## 4. Gate E2-K2

After round 3 the chair writes `notes/gates/e2-gate-K2.md` and stops the game. Half a
page:

- the scoreboard at the opening and after round 3;
- the items promoted, struck and standing, by line;
- how many "lean" paragraphs led to an item of the same line in a later round;
- the runs used;
- the chair's proposal: go on as it is, narrow to one arena, change the briefs, or stop.

The owner decides. The game also stops, with a note to the owner, when a claim reaches
the wall (`RULES.md`, section 7), when two rounds in a row leave no item standing, or
when K-07 meets the kill criterion of trail C1.

---

## 5. Text of `notes/k/game/RULES.md`

<!-- begin: notes/k/game/RULES.md -->
# The game on trail C1: rules

Set up by package `WP-K2.md` on the owner's word of 13 Dec 2026. The state of the game
is in `GAME.md`, beside this file. Only the chair edits `GAME.md`.

## 1. The question and the score

Notation as in N59 of `e2/STATE.md`. The *rate* of a kernel $h$ is
$\delta(h)=\lim_k D(h^{\diamond k})/k$. The opening interval for the largest rate
$t^*(m)$ of a kernel on $m$ bits is $2\log m\le t^*(m)\le m+\lceil\log m\rceil$. The
excluder line raises lower ends. The refuter line lowers upper ends. Each arena of
section 8 has its own interval. A move *scores* when an end moves, or an arena closes,
and the item passes an audit.

## 2. The two lines

- **Refuter line (K-33).** Builds formulas, protocols and kernels that cost less than
  the rule says. Breaks lemmas of the other line by counterexamples.
- **Excluder line (K-34).** Proves that a class of constructions cannot cost less.
  Breaks constructions of the other line by finding the error or the input on which
  they fail.

Both lines want true statements. An item that is broken costs its line the move.

## 3. A round

1. The chair dispatches K-33 and K-34 together. Each run reads `RULES.md`, `GAME.md`,
   the other line's sheet of the last round, and the seeds and sheets that its dispatch
   names. It does not see the other line's sheet of the same round.
2. Each run writes one move sheet, `notes/k/game/G<round>-refuter.md` or
   `notes/k/game/G<round>-excluder.md`, and its hand-in in `ledger/`.
3. The chair updates `GAME.md` (section 9) and orders at most one judge audit, and at
   most one scout or computation run that a sheet asked for.

## 4. A move sheet

At most three pages, with these parts in this order.

1. **Reply.** For every item that the other line entered or defended in the last round:
   an attack (section 5), ending in one of two lines: "Broken: ..." with the place of
   the defect or the counterexample, or "Stands: ..." with what was tried.
2. **Lean.** For every item of the other line that stands and that this line has not
   yet used: one paragraph, "What this forces on my side". The refuter line says which
   class of constructions is closed and which opening is left. The excluder line says
   which lemmas are now impossible and how its target changes. Then take up one row of
   the exchange table of `GAME.md` and say what was done with its question.
3. **New items.** At most two. A construction is given in full: the object, the claimed
   bound, the proof that it is correct on all inputs and the count of its cost. A lemma
   is given with every parameter, the model, the quantifiers in order and its proof. A
   target is a statement without proof, with the evidence and with what would refute it.
4. **Test set.** For each new item: one line per case of the test set of `GAME.md`
   saying why the item does not contradict it. For a construction, also one line per
   standing obstacle saying how the construction avoids it.
5. **Depends on.** The seeds and items used, each with its status. An item built on
   something not audited is "derived" at most.
6. **Requests.** At most one scout question and one computation.
7. **Not verified.** Every step taken on trust.

A sheet may have no new item. It must have parts 1 and 2. A sheet with nothing in
parts 1 to 3 is a pass.

## 5. Attack

Try to break the item, in this order: the statement (is it well formed; does a case of
the test set contradict it); the proof, step by step; small cases. A break names the
step or gives the counterexample. "I am not convinced" is not a break. An attack is not
an audit: an item that stands is not yet proved.

## 6. The life of an item

- **claimed**: entered by a sheet.
- **stands**: the other line attacked it and wrote "Stands".
- **disputed**: the other line wrote "Broken" and the author has not conceded. The
  author answers in its next sheet. If the dispute is still open after that, the chair
  orders a judge audit with both sheets.
- **struck**: conceded by its author, or failed in an audit. It stays in `GAME.md`,
  marked struck, with the reason. A struck construction names the obstacle that it
  met. A struck lemma names the construction that broke it.
- **promoted**: the chair sends an item that stands to an auditor, and to a scout
  first when it is a statement of our own that others would cite. The chair promotes
  what would move the scoreboard. After a passed audit the item has the status that
  `ops/PROTOCOL.md` gives it: proved, checked, computed.
- No construction is entered in a class that a standing obstacle closes, unless the
  sheet names the opening. No lemma is entered that would exclude a case of the test
  set.

## 7. The wall

No sheet claims any of the following with a status above "conjectured": a rate
$\omega(\log m)$ for a kernel or for $T_{m,k}$; a kernel with one output bit and
$D(h)=\omega(\log m)$ whose rate is $O(\log m)$; rung L1 or U1 of N59; anything that
would separate two complexity classes. A run that arrives at such a claim stops, writes
the statement and the full argument, and hands in. The chair orders two audits by
different auditors and a scout run, then writes to the owner. Nobody writes that such a
claim is established.

## 8. Arenas

An arena is a restricted setting with its own interval. A design must be correct on all
inputs. A lower bound may use any family of inputs; the hard family of N47, claim 1, is
the natural one. For GA-1 to GA-3: $f$ on $m$ bits, $g$ on $n$ bits, the game of
$f\diamond g$; $a=g(X)$ and $b=g(Y)$ are the vectors of inner values; the *saving* of
a protocol is $D(f)+D(g)$ minus its cost. A claim for more than two levels says which
node a message may depend on.

- **GA-0. Small cases.** Exact depths by complete search (methods C4 and R of sheet
  `K-15b`; the records of N57). Active.
- **GA-1. Separated messages.** Every message is a function of the transcript and of
  either the speaker's vector of inner values alone or one row of the speaker's matrix
  alone. The transcript fixes which. Active.
- **GA-2. One-row messages.** Every message is a function of the transcript, the
  speaker's vector of inner values and one row of the speaker's matrix. The transcript
  fixes the row. Active.
- **GA-3. Advice.** A first phase of at most $\alpha$ bits in which a message may depend
  on the speaker's whole input; then a protocol of GA-2. One-sided: one player speaks
  in the first phase. Two-sided: both may. With $\alpha$ equal to the whole cost this
  is the general model. Asleep until K-14 passes its audit; the one-sided case for a
  generic kernel is N58.
- **GA-4. The table as input.** The game of $T_{m,k}$ on equal tables. Its cost is the
  largest $D(h^{\diamond k})$ over the kernels on $m$ bits. Asleep until K-29 passes.
- **GA-5. Memory.** Programs with a bounded number of registers, between formulas and
  the method of Cook and Mertz; the trade between the number of registers and the
  length. The definition is taken from the sources of K-07. Asleep until K-07 passes.
- **GA-6. Interface of $c$ bits.** Kernels $H:(\{0,1\}^c)^r\to\{0,1\}^c$ with rate
  $\delta(H)$ as in N49. The *interface law* is the target
  $\delta(H)\ge D(H)-O(c+\log(rc))$. Active.

The chair wakes an arena when its condition is met and says so in `GAME.md`.

## 9. What the chair does after a round

The chair keeps the books and does not prove. In `GAME.md`: enter the new items as
claimed; mark what the sheets call "Stands" or "Broken"; strike what was conceded;
write the questions of the exchange table that were taken up; update the scoreboard
only on a passed audit; add one line to the log of rounds with the runs used. Two
passes of both lines in a row, or three struck items in a row from one line, go to the
owner with the next checkpoint.
<!-- end: notes/k/game/RULES.md -->

---

## 6. Text of `notes/k/game/GAME.md`

<!-- begin: notes/k/game/GAME.md -->
# The game on trail C1: state

Round 0: the opening position of 13 Dec 2026, from package `WP-K2.md`. Statuses are
those of `e2/STATE.md` and of the sheets named. Nothing below is audited unless its
line says so.

## Scoreboard

| Arena | Measured | Refuter line holds | Excluder line holds |
|---|---|---|---|
| Open question | largest rate $t^*(m)$ of a kernel on $m$ bits | at most $m+\lceil\log m\rceil$ (N59, claim 2) | at least $2\log m$ (parity; N59, claim 4) |
| GA-0 | exact depths | $D(\mathrm{maj}_3\diamond\mathrm{maj}_3)\le6$; $D(\oplus_9)\le8$ (sheet K-15b) | $D(\mathrm{maj}_3\diamond\mathrm{maj}_3)\ge5$, and $=6$ for monotone formulas; $D(\oplus_9)\ge7$ (sheet K-15b; N57) |
| GA-1 | largest saving | 0 | nothing better than the general bounds |
| GA-2 | largest saving | 0 | nothing better than the general bounds |
| GA-3, one side | saving per level | about $\log\log n$ for kernel K1 (N28) | $O(1)$ for a generic kernel (N58, claim 4); the ceiling of N29 in general |
| GA-3, two sides | saving per level | as one side | open |
| GA-6 | saving per level, interface of $c$ bits | $D(H)-2$ with $D(H)\ge c-\log\log c-O(1)$ (N49) | open; target: $O(c+\log(rc))$ |
| GA-4, GA-5 | asleep | | |

## Standing items of the refuter line

| ID | Item | Where | Status |
|---|---|---|---|
| GD-1 | Advice of one side: kernel K1 | N24 to N28 | as in the package K1 |
| GD-2 | The wide kernel: hardness of encoding telescopes | N49 | derived |
| GD-3 | Memory: every kernel, for branching programs | N50, claim 3 | waits for K-07 |
| GD-4 | Superposition of rows: correct only where some column has an odd number of differing entries | N48, claim 4 | derived; not a refuter |
| GD-5 | Guessing the interface: costs the width of the interface | N48, claim 1 | derived; not a refuter |

## Standing items of the excluder line

| ID | Item | Where | Status |
|---|---|---|---|
| GO-1 | One bit is circular: no factorization of a one-bit kernel telescopes | N51 | derived |
| GO-2 | Node inputs are independent given their values | N52, claim 1 | derived |
| GO-3 | Guessing and checking costs at least the rule; sums of rows cancel | N48, claims 2 and 5 | derived |
| GO-4 | At the floor one set of leaves serves all contexts | N54 | derived |
| GO-5 | No self-similar square for a generic kernel | N55 | derived |
| GO-6 | Exact self-similarity makes a kernel easy | N36 | as there |
| GO-7 | One-sided schemes save $O(1)$ on a generic kernel | N58 | derived |

## What stops a proof (items that the excluder line must respect)

| ID | Item | Where |
|---|---|---|
| GP-1 | Counting does not see the difference between the floor and the rule | N56, claim 6 (i) |
| GP-2 | Convex measures stop at rate $2\log m$ | N59, claim 5 (memory) |
| GP-3 | A proof must fail with memory | N50, claims 3 and 5 |
| GP-4 | A proof must fail for wide interfaces | N49 |
| GP-5 | A proof must leave room for K1 | N28 |
| GP-6 | Two bits make a rectangle monochromatic: hardness does not survive a restriction of both sides | N58, claim 3 |
| GP-7 | Leaves are rectangles and contain pairs with mute rows | N47, claim 1 |

## Targets

| ID | Line | Arena | Statement |
|---|---|---|---|
| GT-1 | excluder | GA-1 | With separated messages the saving is $O(1)$ for all $f$ and $g$ |
| GT-2 | excluder | GA-2 | With one-row messages the saving is $O(1)$; weak form: $O(\log m+\log n)$ |
| GT-3 | refuter | GA-2 | The saving of K1, or any saving that grows, with one-row messages only |
| GT-4 | both | GA-3 | The saving as a function of the length of advice from both sides |
| GT-5 | excluder | GA-6 | The interface law |
| GT-6 | refuter | GA-6 | A kernel with an interface of $c$ bits that saves more than any constant times $c+\log(rc)$ per level |
| GT-7 | refuter | GA-0 | A formula of depth 5 for $\mathrm{maj}_3\diamond\mathrm{maj}_3$ with negations; a formula of depth 7 for $\oplus_9$ |
| GT-8 | excluder | open question | Rung L1 of N59, for the candidate of N59, claim 8, or another kernel |
| GT-9 | refuter | open question | Rung U1 of N59 |

## Exchange table

| What stops one line | The question it puts to the other line |
|---|---|
| GO-1 | Excluder: which quantity charges hardness of combination only, and is zero on the encoding of GD-2? |
| GO-2 | Excluder: let the adversary redraw the input of a node, given its value, at any time. Which protocols are not hurt? |
| GO-3 | Excluder: make cancellation the strategy of the adversary. Does the outer game stay hard on the inputs where every sum of live rows cancels? |
| GO-4 | Both: how many contexts can one leaf serve? The refuter line looks for a small case in which a leaf serves two (GA-0). The excluder line bounds the number |
| GO-5 | Refuter: the wider form of N55, claim 5. Excluder: close it |
| GO-7 | Refuter: a scheme whose quality depends on both inputs and is still cheap to agree on. Excluder: which restrictions of both sides that a protocol can reach cheaply keep the game hard? |
| GP-2 | Refuter: is there a kernel of rate exactly $2\log m$ that is not built from parity? Excluder: the first step beyond the measures is GT-8 |
| GP-3 | Refuter: how little memory is enough? (GA-5, when awake) |
| GP-4 | Refuter: how narrow can an interface be and still give GT-6? |
| GP-5 | Both: which kernels have a term that pays for coins of one side, as K1 has? By GO-7 a generic kernel has none |
| GP-6 | Refuter: this is where a refuter must live: restrict both sides in many rows at once, cheaply. Excluder: show that this costs what it saves |
| GP-7 | Refuter: does any protocol that is correct on the hard family gain from rectangles with mute rows? |

## Test set

Every new item is run against each case by its author (`RULES.md`, section 4, part 4).

| ID | Case | Value | Where |
|---|---|---|---|
| T1 | Parity of $b$ bits, $b$ a power of two | $D(\oplus_b^{\diamond k})=2k\log b$: no saving at any level | sheet K-15, 4.3 |
| T2 | And, or | $D(\wedge_b^{\diamond k})=\lceil k\log b\rceil$: savings by rounding only, for example $D(\wedge_{27})=5<3\,D(\wedge_3)$ | bound LB1 of sheet K-15b and the balanced formula |
| T3 | Kernel K1, threshold 2 | rate $\log n+O(1)$ against $D(T_2^n)=\log n+\log\log n\pm O(1)$ | N24 to N28 |
| T4 | Majority of three | $D_m(\mathrm{maj}_3\diamond\mathrm{maj}_3)=6=2\,D(\mathrm{maj}_3)$ | N57; sheet K-15b |
| T5 | The wide kernel | rate at most 2 with $D(H)\ge c-\log\log c-O(1)$ | N49 |
| T6 | Memory | every kernel at the floor for branching programs | N50, claim 3; waits for K-07 |
| T7 | A generic kernel | one-sided schemes save $O(1)$ | N58 |

A construction must not beat T1, T2, T4 or T7. A lemma must allow T2, T3, T5 and T6.

## Log of rounds

| Round | Date | Runs | Entered | Stands | Struck | Promoted | Scoreboard |
|---|---|---|---|---|---|---|---|
| 0 | 13 Dec 2026 | 0 | the opening position | | | | as above |
<!-- end: notes/k/game/GAME.md -->

---

## 7. Text of `prompts/brief_game_player.md`

<!-- begin: prompts/brief_game_player.md -->
# Brief: a move in the game on trail C1

This brief comes on top of `prompts/brief_builder.md`. Where they disagree on the form
of the output, this brief wins. Where the dispatch and this brief disagree, the dispatch
wins.

## Read first

`notes/k/game/RULES.md`, in full. `notes/k/game/GAME.md`, in full. The other line's
sheet of the last round. The seeds and sheets that the dispatch names. Not the other
line's sheet of this round.

## What you hand in

One move sheet, with the seven parts of `RULES.md`, section 4, in that order, and the
hand-in in `ledger/`. Parts 1 and 2 come first and are not optional. If the 45 minutes
end, hand in what is done and say where you stopped.

## If you play the refuter line (K-33)

You look for constructions that cost less than the rule says: a formula, a protocol, a
kernel. You win an arena by a construction that is correct on all inputs and whose cost
is counted in full. Before you enter a construction, run it against every standing
obstacle of `GAME.md` and against the cases T1, T2, T4 and T7. A construction that saves
on every kernel is wrong: T1 allows no saving. When a lemma of the other line stands,
say which of your roads it closes and which it leaves. The place to look is row GP-6 of
the exchange table: both sides restricted, in many rows at once, cheaply.

## If you play the excluder line (K-34)

You look for statements that close a class of constructions: a lemma with its proof, or
the input on which a construction fails. You win an arena by a proof that passes an
audit. Before you enter a lemma, run it against T2, T3, T5 and T6: a lemma that forbids
rounding, kernel K1, the wide kernel or memory is wrong. When a construction of the
other line stands, say which lemmas it makes impossible, and restrict your target to
where the construction does not reach. Counting sees one-sided structure (N58) and does
not see the open question (GP-1). The arenas GA-1 and GA-2 are the first place where a
proof can be complete.

## Both lines

- State every bound with its model: the basis, where negations stand, how depth is
  counted, which family of inputs, which arena.
- Use the status words of `CLAUDE.md`. Never write that a statement is new.
- Mark every step that rests on memory or on an item that is not audited.
- Do not write a claim of the wall (`RULES.md`, section 7) with a status above
  "conjectured". If your argument arrives there, stop and hand in.
- You want your line to be right. A broken item costs the move. A concession that is
  due costs nothing: write it in one line and use what the other line has shown.
<!-- end: prompts/brief_game_player.md -->

---

## 8. Text of `prompts/brief_game_judge.md`

<!-- begin: prompts/brief_game_judge.md -->
# Brief: a judge audit in the game on trail C1

This brief comes on top of `prompts/brief_auditor_sheet.md`. You receive one item of
`notes/k/game/GAME.md`, the sheet that entered it, and every sheet of the other line
that attacked it. You have not seen the transcripts.

Check, in this order:

1. The statement: model, basis, quantifiers, the arena. Is it the statement that
   `GAME.md` records?
2. The test set: verify each line of part 4 of the sheet yourself. A lemma that
   contradicts T2, T3, T5 or T6 fails. A construction that beats T1, T2, T4 or T7
   fails.
3. The proof or the construction, step by step. For a construction: correctness on all
   inputs, and the count of the cost.
4. Every attack of the other line: is each point answered?
5. What the item depends on, and the status of each dependency.

Verdict: pass, fail or unclear, with the defects and their places. Do not repair. A
pass of an item that rests on something not audited is a pass "given" that thing, and
you name it.
<!-- end: prompts/brief_game_judge.md -->

---

## 9. Load

- One round is two builder runs, at most one judge audit, and at most one scout or
  computation run: three or four runs.
- To gate E2-K2: K-32, three rounds, and the first run of K-35. About twelve runs.
- In the profile `standard` this is about one round a day while Team K holds a place.
  The owner sets the share. The analysis session proposes: one round per block until
  the gate, after the work owed for E2-1 and E2-K1.
- Memory: the runs of the two lines read and write notes. K-35 falls under the rule of
  one computation at a time. Its first run should need seconds and stay under 1 GB: the
  tables of the program of N57 are under 200 MB by their sizes.

---

## 10. Where the design may fail

1. *A move is too much for 45 minutes.* Reply, lean and a new item with its proof may
   not fit. The rules allow a sheet without a new item. If most sheets have none, the
   gate should split a move into two runs.
2. *Simultaneous moves.* An answer comes one round late. The gain is two agents at once
   and no advantage for the line that moves second.
3. *The arenas.* GA-1 and GA-2 may be in print, or easy, or as hard as the open
   question. K-32 and round 1 decide. An arena that is closed in print is retired with
   its source.
4. *Ritual.* The lean paragraph and the test lines can be filled without thought. The
   gate counts lean paragraphs that led to items, and the judge verifies the test
   lines.
5. *The attack is partisan.* It filters; it does not prove. Nothing changes status
   without an auditor.
6. *N58 is not audited.* If it fails, GO-7, T7 and one line of the player brief go.
   Where an error would sit: the count of formulas in claim 1; in claim 4, the step
   from "advice of $\alpha$ bits" to "some list covers most inputs", and the bound
   from memory.
7. *The opening is one session's view.* The designs listed are those that can be
   explained. The best formulas for random functions are not of that kind. The game
   inherits this bias until a line breaks it.

---

## 11. Sources

None was read in full by the analysis session. The identifiers were resolved at
Crossref on 13 Dec 2026.

- Khrapchenko. Method of determining lower bounds for the complexity of P-schemes. 1971. doi:10.1007/BF01747074
- Hrubeš, Jukna, Kulikov, Pudlák. On convex complexity measures. 2010. doi:10.1016/j.tcs.2010.02.004
- Håstad. The shrinkage exponent of de Morgan formulas is 2. 1998. doi:10.1137/S0097539794261556
- Tal. Shrinkage of De Morgan formulae by spectral techniques. 2014. doi:10.1109/FOCS.2014.65
- Ben-Or, Cleve. Computing algebraic formulas using a constant number of registers. 1992. doi:10.1137/0221006 (for GA-5; memory)
- Barrington. Bounded-width polynomial-size branching programs recognize exactly those languages in NC1. 1989. doi:10.1016/0022-0000(89)90037-8 (for GA-5; memory)
- Gavinsky, Meir, Weinstein, Wigderson. Toward better formula lower bounds: the composition of a function and a universal relation. 2017. doi:10.1137/15M1018319
- Edmonds, Impagliazzo, Rudich, Sgall. Communication complexity towards lower bounds on circuit depth. 2001. doi:10.1007/s00037-001-8195-x
- Meir. Toward better depth lower bounds: two results on the multiplexor relation. 2020. doi:10.1007/s00037-020-00194-8
- In the repository: sheets K-15 and K-15b; packages `WP-K1.md`, `WP-K1-ADD1.md`, `WP-K1-ADD2.md`.
