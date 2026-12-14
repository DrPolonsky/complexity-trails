# R-04. The reading columns of the reach table (draft)

**A draft for issue R-04. Not audited.** Moved from `notes/r/R-01-reach-table.md` on 14 Dec
2026 (run 313, branch `run/313-R-01a`), by item 1 of the ruling
`ledger/2026-12-13-R-01-chair-3.md`. After the section "Reading rules" come Sections 3
and 4 of that note, word for word, as they stood at commit `882d789`; then a last section
with the lines that R-01a removed because they served only this text.
The section "Reading rules" holds, word for word, the rules of its Section 0.1 that only
these two sections use. Nothing here is repaired. The record that stays is R-01a, the note
`notes/r/R-01-reach-table.md`, which names no wall and gives no verdict on X2.

**It failed four audits as part of R-01:** `ledger/2026-12-09-R-01-auditor-1.md`,
`ledger/2026-12-13-R-01-auditor-2.md`, `ledger/2026-12-13-R-01-auditor-3.md`,
`ledger/2026-12-13-R-01-auditor-4.md`.

**Open defects of the fourth audit that fall in this draft,** with their places here (the
audit's line numbers are those of the note at `08ae651`, equal to `882d789`):

- **D1** (major): Section 4, row 6, reading R, bound (i), and the line "Row 6, Håstad Thm
  8.1 and Tal Thm 7.2" of "Second kind of refuter, by row and bound"; Section 4, row 4a,
  reading R, bound (i), and the line "Row 4a, HR Thm 3" of the same list. They read "not
  determined" where the row's naturalness cells of R-01a (rows 4a and 6, FLY p. 20, RR
  Section 3.4, via R-02 item 6) give the exclusion.
- **D2** (major): "Reading rules", the bullet "Which oracle gates", the sentence "The
  survival statements of the table, by row:", which omits rows 7 and 11. The bullet moved
  here word for word; R-01a drops it.
- **D3** (major): Section 3, row 1 ("Locality does not stop the non-explicit bound ..."),
  which carries T1 and reading S but not T2, and not the loss $\lambda$ of R0; Section 4,
  row 1, the X2 entry under (A), which omits locality from what would have to be shown;
  Section 4, the sentence "The two treatments T1 and T2 of 0.1 ... are carried where an
  entry depends on them"; "Reading rules", Reading S, whose list of losses omits $\lambda$.
- **D5** (minor): "Reading rules", "Which oracle gates", "row 6, CHOPRS Thm 50: one oracle
  $\mathcal O$ (M-06 Section 4), T1 and hence T2"; Section 4, row 6, reading R, bound (ii),
  "one oracle, so under T1 and T2". K-05-PA 2.2 records that no construction is printed.
- **D6** (minor): Section 4, row 10, reading R, bound (iii): the words "better than the
  above, still sub-cubic" are at M-02 l. 327 (its table of bounds reported as proved), not
  at M-02 Section 5.
- **D7** (minor): the mark "search record, open at the end" is missing at: Section 3,
  opening (row 4a, "Bogdanov's barrier 'recorded, not the stop'"); Section 4, row 4b, the X2
  entry ("whether CKKSZ's compression reaches size $n^2/\log n$"); Section 4, the line "Row
  4a, Bogdanov Thm 1 item 1" of the list by row and bound.
- **D8** (minor): row 5: Section 3 and Section 4 reading R (ii) say that locality for FMT
  Thm 7.10 with a general $f$ is not determined; the X2 entry of Section 4 row 5 says
  "locality does not (L2)" for the row.
- **D9** (minor): Section 4, the sentence "What would settle each 'not determined' is in
  its cell", a sentence about all entries.
- **D4** (minor) touched this draft only through Reading S ("An entry that rests on such a
  survival is marked 'reading S'"); the three cells it names are in R-01a, which no longer
  uses "survives" as its own word there.

**References inside the moved text.** "0.1", "rule 2 of 0.1", "T1", "T2" and "reading S"
point to the section "Reading rules" below; the other conventions ((u), (a), "survives",
reading rule 1, the files of 0.2) stay in Section 0.1 and 0.2 of R-01a. "Row $k$" and
"column $k$" point to the table of R-01a, Section 1.1. The check that Sections 3 and 4 and
the reading rules are word for word: `python3 -I checks/R-01a_move_check.py` (log
`checks/R-01a_move_check.log`).

## Reading rules (moved from Section 0.1 of R-01, word for word)

- **Reading S** (mine; r4: C7): a bound also counts
  as surviving when the source states it with oracle gates only with a loss, a smaller
  bound. The losses are written in the cells: Lemma L1, about $2^n/(4\ell n)$ gates at
  fan-in $\ell$, against about $2^n/(8n)$ at $\ell=2$ (from $s_0$, derived); HR Thm 3,
  $\Omega(n^{2-\beta}/\log n)$ at $k=n^{\beta}$; CHOPRS Thm 48 (2), $N^{3-\varepsilon}$ with
  $\beta<\varepsilon$, against the bounds of row 6, cubic up to polylogarithmic factors. An
  entry that rests on such a survival is marked "reading S". Without reading S it reads
  **not determined from the files**; what would have to be shown is the bound at the
  row's own cost with oracle gates.
- **Which oracle gates** (r3: B4; r4: C3, C4). The charter's test does not say whether two
  oracle gates of the same fan-in in one circuit may compute different functions. Two
  treatments, each a reading; the note does not choose (ruling 2, item 7). **(T1)** One
  function per fan-in: in one circuit all oracle gates of fan-in $m$ compute one function
  $h_m$; gates of different fan-in compute different functions. One oracle language gives
  this. **(T2)** A function of its own at each gate. A T1 circuit is a T2 circuit. So a
  bound that survives under T2 survives under T1, and a construction under T1 is one under
  T2 (derived). The survival statements of the table, by row:
  row 1, Lemma L1: T1 (one tuple per circuit);
  row 1, K-05 Lemma R0: gates for one function $h$ on $m\le\ell(n)$ bits per circuit (K-05
  4.1, Remark (2)), a case of T1;
  row 4a, HR Thm 3: T2, "every gate has fan-in $k$ and computes an arbitrary function of its
  inputs" (K-05-PA 2.4);
  row 6, CHOPRS Thm 48 (2): the class
  $\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[s]$ names one
  oracle $\mathcal O$; its meaning is "not stated in the source", and the scout's reading is
  a top $\mathsf{GapAND}$ over formulas containing oracle gates of fan-in $N^{\beta}$ (M-06
  1.3, p. 25:32); the proof fixes it: "The oracle $\mathcal O$ is fixed and does not depend
  on $w$" (K-05-PA 2.2, p. 25:33). So T1, on the scout's reading. M-06 1.2 records the prose
  of p. 25:8: the arguments of items A3 to E3 handle oracles of small fan-in "regardless of
  the function computed by these oracles". That sentence does not say whether two gates of
  one fan-in in one formula may compute different functions, and it is not the statement
  of Thm 48 (2); under T2 the row's survival is not determined from the files.
  The non-survival constructions, by row: rows 5 and 11, Lemma L2: one oracle language,
  parity, so T1 and hence T2; row 6, CHOPRS Thm 50: one oracle $\mathcal O$ (M-06 Section 4),
  T1 and hence T2; row 10, CHOPRS p. 25:10: the functions of the oracle gates are not given
  at the places quoted (M-06 Sections 2 and 4, prose of p. 25:10), so the construction is one under T2; under T1,
  not determined from the files (to be read: the constructions of CHOPRS's references [3]
  and [14] cited there).
- **Reading rule 2: passing a test** (my reading, derived; r2: M1). Root `CHARTER.md`
  tests 1 and 2 and `e2/CHARTER.md` test 5 say what stops a lemma: it survives an oracle
  that makes the target cheap (it relativizes); its property is constructive and large
  (it is natural); it survives oracle gates of fan-in $n^{\beta}$ (it localizes). I read
  "the lemma passes the test" as: the lemma is not of the kind the test names. So it
  passes the oracle test if it does not relativize, the natural-proofs test if it is not
  natural, the locality test if its bound does not survive the oracle gates. Section 4
  uses this reading for X2's second kind of refuter.

## 3. The wall that stops each row

"Stops" means: the files name a reason why the method gives nothing above the cost of
column 5. **The rule of this section** (r3: ruling item 2). An entry names a wall only if
a statement quoted in the row's own cells of 1.1 gives it, in the row's model and at the
cost of column 5, and the entry names that statement. Otherwise it reads **not
determined from the files**, followed by what would have to be shown or read. A wall
that a file records only above the row's reach, only for another model or problem, or
only conditionally, does not name the stop; it is listed as "recorded, not the stop".
That a test does *not* stop a row is entered only on a statement of the row's cells,
named. Run 2 named walls for rows 2a, 2b, 4a, 6 and 11 (r3: A1, A2, ruling item 2).
Under this rule each now reads "not determined from the files", and the row's entry
below says what became of the former wall (r4: item 6): row 2a, MW17 Thm 19 "recorded,
not the stop"; row 2b, the derived relativization "recorded", the oracle "not recorded";
row 4a, Bogdanov's barrier "recorded, not the stop"; row 6, Lemma L4 a sketch for another
problem; row 11, LSTU's walls "recorded, not the stop", and the $\mathsf{AC}^0$-naturalness
of the parity proof "says which test the proof fails, not where it stops".

| Row | Wall | What is recorded, and what would have to be shown or read |
| --- | --- | --- |
| 1 Counting | **not determined from the files** (r3: ruling item 2; run 2: "none of the three") | Recorded stop (column 5): explicitness (Z-06 row 2; K-05 5.1), which the row's cells do not name as one of the three walls (r4: item 6). Locality does not stop the non-explicit bound: it survives oracle gates in size (Lemma L1, derived, fan-in $\ell\le n-2$; T1 and reading S of 0.1) and in depth (K-05 Lemma R0, proved, fan-in at most $\log n$), so circuits with such gates do not meet it: in size for at least half of the functions (L1), in depth for more than half (R0) (derived; r4: C8). Naturalness: RR p. 6, "presumably not" natural, a hedged statement. Relativization: derived for one explicit form (row 2b), oracle to be sourced; for the explicit forms through a composition, as at row 6 (r4: C1, item 6). To be shown: whether explicitness is a stop of X2's kind at all; that turns on what X2's "cost-to-structure lemma" covers (Section 4, row 1, readings (E) and (A)) |
| 2a Hierarchy | **not determined from the files** (r3: A1, ruling item 2) | Hierarchy bound (MW17 p. 8:3): the row's cells record no locality or relativization statement for it (r4: item 6); naturalness is not applicable (derived). Santhanam, Williams' bound: the argument is "non-constructive and relativizing" (MW17 pp. 8:2, 8:20, M-07); an oracle at that bound's model and cost (P-uniform circuits of linear size, all of $\mathsf P$) is not recorded. Recorded, not the stop: MW17 Thm 19, an oracle $B$ under which $\mathsf{TIME}[n^k]^B$ has $O(n)$-size circuits constructible in $\mathsf{LOGSPACE}^B$, for each fixed $k$ (M-07). It is for another class ($\mathsf{TIME}[n^k]^B$ with $k$ fixed, not all of $\mathsf P^B$), and M-07 records it for MW17 Thm 2. Run 3 also said "another model (logspace-constructible circuits)"; that is withdrawn, and this entry does not rest on the model (r4: C6). Run 2's entry "relativization, my reading of Thm 19" is withdrawn. To be read: MW17 pp. 8:17 to 8:20, for what Thm 19 says on Santhanam, Williams' bound; whether the time hierarchy against LOGTIME-uniform circuits relativizes (Section 5 item 12) |
| 2b Collapse and counting | **not determined from the files** (r3: ruling item 2; run 2: "relativization, derived only") | Recorded: Kannan's route relativizes (derived: Z-06-A2 table row 2; B-037 Oracle test, "survives (derived)", step not checked: the relativized complete sets). Not recorded: an oracle under which the next bound fails, which the relativization test needs at the row's cost (fixed polynomials). To be read: that oracle, and Kannan 1982 (Section 5 item 9) |
| 2c Alternation trading | **not determined from the files** | Recorded stop: Buss, Williams Thms 1.1, 5.5: the rules R0 to R2 refute exactly for $c<2\cos(\pi/7)$ (Z-06 row 4), a limit of the rules that the row's cells do not name as one of the three walls (r4: item 6). Relativization: not determined (B-032: the query tape). Locality: not recorded (it needs a definition for RAMs). Naturalness: not applicable (B-032). To be shown: Section 5 item 5 |
| 3 Gate elimination | **not determined from the files** | Recorded, not the stop: GHKK p. 11, a natural-proofs limit conditional on subexponentially strong one-way functions, for measures computable in time $2^{O(n)}$, families of substitutions enumerable in time $2^{O(n)}$ and classes of predicates containing at least a $\frac1n$ fraction of $B_n$, whose source says its measures "are not known to be effective" (not stated for Li, Yang's measure); GHKK's gadget limit, which does not reach Li, Yang's bridge (Z-06-A2 (2), derived); B-030: one oracle gate of fan-in $n$ kills the lemma (fan-in $n$, not $n^{\beta}$; derived). CDJ p. 23:6: the barriers "are not known to apply". From R-02's N20 row (**search record, open at the end**; r2: M3, M6). To be shown: Section 5 items 1, 4; whether Li, Yang's measure is effective in GHKK's sense |
| 4a Nechiporuk, formulas | **not determined from the files** (r3: ruling item 2; run 2: "naturalness, on my reading") | Recorded, not the stop: Bogdanov pp. 22:3, 22:11, an unconditional barrier to super-quadratic bounds for general formulas, for the $\oplus$-natural notion, "not quasipolynomial-size-natural"; the row's cells quote no statement that Nečiporuk's method is $\oplus$-natural (r4: item 6) (Bogdanov: his item 1 "matches" Nečiporuk's bound; FLY p. 20: the method is natural in RR's sense, not seemingly black-box natural) (R-02 items 6, 7; **search record, open at the end**). FLY's black-box wall at $B_2$-size $n^{1+\varepsilon}$, conditional, is for a notion FLY say the method does not seem to meet. Locality: HR's bound survives (HR Thm 3; T2, hence T1; reading S of 0.1), so the method cannot prove a bound at a threshold that formulas with such gates meet (`e2/CHARTER.md` test 5); Bogdanov's bound is stated for gates of fan-in $c$ only (r4: C7, item 6); a local formula at the row's cost is not in the row's cells. Lemma L4 (Section 2) gives one near $N^2$ for another problem, $\mathsf{MKtP}$, as a sketch with two points unverified. To be shown: that the method is $\oplus$-natural, or a PRF statement for RR's notion at super-quadratic $B_2$-formula size; or Lemma L4 checked and applied to Nečiporuk's method (Section 5 item 10) |
| 4b Nechiporuk, BPs | **not determined from the files** | LSTU p. 6: the natural-proofs barrier "does not seem to address" this threshold (R-02 item 7; **search record, open at the end**; r2: M3). Locality and relativization: not recorded. To be read: Section 5 items 1, 2 |
| 5 Khrapchenko | **not determined from the files** (r3: ruling item 2; run 2: "none of the three as recorded") | Recorded stop: limits of the measure: GTT p. 35:2, Schürfeld and LLS (K-05-PA 5.1 item 6); convex measures, GHKK p. 12 (R-02 item 6; **search record, open at the end**). The row's cells do not name these as one of the three walls (r4: item 6). Locality does not stop the parity bound: it does not survive oracle gates (Lemma L2, derived; T1 and T2), for every $\beta>0$ once $n\ge2^{1/\beta}$; for FMT Thm 7.10 with a general $f$, not determined (to be shown: the inequality for formulas with oracle gates of fan-in $n^{\beta}$; r4: item 6). Naturalness: no source names the method natural after R-02's search (**search record, open at the end**). Recorded, not the stop: FLY's black-box wall at $U_2$-size $n^{2+\varepsilon}$ if $\mathsf{NC}^1$ PRFs exist, at the reach but conditional and for a notion that the row's cells do not apply to the method (r2: m20; r4: item 6). Relativization: not recorded. To be shown: Section 5 items 1, 11 |
| 6 Shrinkage | **not determined from the files** (r3: ruling item 2; run 2: "locality only through Lemma L4") | Locality: under T1 (on the scout's reading of the class) and reading S of 0.1, the bounds survive (CHOPRS Thm 48 (2), at $N^{3-\varepsilon}$), so the method cannot prove a bound at a threshold that formulas with such gates meet (`e2/CHARTER.md` test 5); under T2, or without reading S, not determined (to be shown: as in Section 4, row 6; r4: C3, C7). CHOPRS Thm 50, a variant whose outer function exists "by a simple counting argument" (K-05-PA 2.2), does not survive (M-06 Section 4; r4: C5). A local formula at the cubic reach is not in the row's cells: Lemma L4 gives one for $\mathsf{MKtP}$, another problem, as a sketch with two points unverified (Section 2). Recorded limit of the method: FMT Remark 8.6, "our methods cannot prove formula lower bounds that are better than cubic" (K-05-PA 5.1 item 7); it names no wall. Recorded, not the stop: Thm 48 (1), $\mathsf{MCSP}[2^{\sqrt n}]$ in $\mathsf{GapAND}_{O(N)}$-$\mathcal O_{N^{o(1)}}$-formulas of size $N^2$ (oracle fan-in: scout's reading of the subscript; r2: m4), another problem at a quadratic threshold (M-06 Table 2A); FLY's black-box wall at $n^{2+\varepsilon}$, below the reach and conditional, for a notion FLY say the cubic bounds do not seem to meet; for RR's notion above cubic size, no source found (R-02 item 7; **search record, open at the end**). To be shown: Lemma L4 checked (P1, P2) and applied to the shrinkage method (Section 5 item 10) |
| 7 Karchmer, Wigderson | **not determined from the files** (r2: M5) | K-05 Corollary M limits depth bounds robust in the sense of Definition R; the row's cells record no statement that a bound through the Karchmer-Wigderson relation is robust in that sense (r4: item 6) (K-05 4.2: no source found that states a depth lower bound for the model of 1.1 as valid in that sense). What would have to be shown: see row 7, locality. Naturalness: no statement for a proved bound after R-02's search (**search record, open at the end**) |
| 8a, 8b Depth reductions | **not determined from the files**; not lower-bound lemmas on my reading: the recorded statements are simulations (GKW Thm 2.1; Vi09 Thm 25; OS18 Lemma 14) | Recorded, not a stop of these rows: LSTU p. 3 (**unrefereed**), conditional on $\mathsf{NC}^1$-computable PRFs, no natural proof of depth-$d$ bounds above $2^{n^{c/(d-1)}}$; the abstract: "a significantly better lower bound, such as of $2^{n^{c/d}}$ for some large constant $c$" (M-08-PA 3.3; r3: A2). To be settled: whether a simulation is a lemma of X2's kind (a question on the charter's wording); to be read: Section 5 items 7 (8a) and 12 (8b), for any lower bound stated through these reductions (r4: C9) |
| 9 Hopcroft, Paul, Valiant | **not determined from the files**: the row's cells hold M-03's block-respecting construction and otherwise "to be sourced" (r4: item 6) | To be read: Section 5 item 3 |
| 10 Impagliazzo, Paturi, Saks | **not determined from the files** (r2: M4, m8) | The method reaches $\theta=1+\sqrt2$ (IPS pp. 694, 703; M-02 Section 4); the row's cells name no reason why it stops there (r4: item 6). IPS Section 7 (p. 706), as M-02 Section 4 paraphrases it (no quotation there): a positive answer to their Problem 1 with $r=1$ would give $\theta=(1+\sqrt5)/2$, matching the upper bound (r3: B8). So the stop is not the target's upper bound. Locality does not stop it at large depth, under T2 of 0.1: the bound does not survive "for a large enough depth $d$ that depends on $\varepsilon$" (CHOPRS p. 25:10); under T1, not determined (to be read: the constructions of CHOPRS's [3], [14]; r4: item 7); at a fixed depth, not determined (to be shown: IPS's bound at depth $d$ with oracle gates of fan-in $n^{\beta}$, or an oracle circuit below it; r4: C9). Recorded, not the stop: AK10 p. 14:32 call the proofs natural, in a notion defined on that page as QuasiP-natural (R-02 item 7; r2: hunt, M5); FLY's black-box wall at $n^{1+O(\phi^{-d})}$ wires if $\mathsf{TC}^0$ PRFs exist, conditional, above the IPS reach $n^{1+\Theta((1+\sqrt2)^{-d})}$ for large $d$ (part D of the script; the exponent form is M-02's scout's reading), and FLY do not name IPS there (R-02 items 6, 7, N20 row; **search record, open at the end**). To be shown: what stops IPS (their Problem 1); Section 5 items 1, 11 |
| 11 Switching lemma | **not determined from the files** as one of the three (r3: A2, ruling item 2; run 2: "as a method: naturalness") | Recorded stop for parity: the target's own upper bound, tight in the exponent $1/(k-1)$ (Hå86 Remark 6; M-08-PA 4.1). Recorded, not the stop: LSTU (**unrefereed**; M-08-PA 3.3), conditional on $\mathsf{NC}^1$-computable PRFs, a constant $c$ with no natural proof of depth-$d$ bounds above $2^{n^{c/(d-1)}}$ (p. 3); the abstract: natural proofs "cannot prove a significantly better lower bound, such as of $2^{n^{c/d}}$ for some large constant $c$". So the file places this conditional wall "significantly" above the known bound, with $c$ "large"; run 2's "the reach's form up to the constant $c$" dropped those words and is withdrawn. The unconditional wall for $\mathsf{AC}^0$-natural proofs, $2^{n^{7/(d-5)}}$ for $d\ge7$ (Cor. 31), is above the reach. The switching-lemma proof is $\mathsf{AC}^0$-natural (RR pp. 7 to 8; LSTU pp. 10 to 11; R-02 N20 row; **search record, open at the end**): that says which test the proof fails, not where it stops. Locality: the parity bound does not survive oracle gates of fan-in $m=\lfloor n^{\beta}\rfloor$ at depth $\lceil\log_mn\rceil$, about $1/\beta$ (L2 (ii), derived); at a fixed depth $k$ below that, not determined (r3: B5). What survives is Prop. 51, under a bound on total oracle fan-in (M-06 Section 3); its frontier-E construction is for another problem (M-06 Table 2A). At a fixed depth $k$ below $\lceil\log_mn\rceil$, to be shown: Håstad's bound at depth $k$ with oracle gates of fan-in $n^{\beta}$, or an oracle circuit below it (r4: C9). For the bound of CLMZ26, LZ26 (**unrefereed**; M-08-PA 4.1): **not determined from the files**; to be read: their method and any statement on its naturalness, locality or relativization (issue R-06; r4: C2). To be read for parity: the constant $c$ of LSTU p. 3 (Section 5 item 8) |

## 4. Hypothesis X2, as far as the table goes

X2 (`e2/CHARTER.md`, "Hypotheses"): "Every proved cost-to-structure lemma stops at one
of three walls, and the wall can be named: locality, naturalness, relativization."
Refuted by: "A lemma whose reach none of the three limits; or a lemma that passes all
three tests above linear size for circuits, or above cubic size for De Morgan formulas".
"Passes" is read by rule 2 of 0.1. My reading, derived; no overall verdict (that is
R-04). The rule of Section 3 applies (r3: ruling item 2): an entry reads "fits", "speaks
against" or "excluded" only on a statement of the row's own cells, in the row's model and
at its cost, named in the entry; otherwise **not determined from the files**, with what
would have to be shown (r4: item 6, a rule, not a claim about the entries).

**Two readings of "circuits"** (r3: ruling item 3, B6). The charter does not say which
classes "circuits" covers in the second kind of refuter. The two readings are the two
right columns of the table below (r4: item 6); I choose neither, and each is marked as a
reading. The two treatments T1 and T2 of 0.1 (which oracle gates) and reading S (survival
with a loss) are carried where an entry depends on them (r4: item 7, C3, C7).

- **Reading G** (general circuits only): non-uniform circuits over a complete basis of
  fan-in two, of unbounded depth.
- **Reading R** (restricted classes too): also uniform circuits, constant-depth circuits,
  threshold circuits, and formulas ($B_2$ or De Morgan) as circuits of fan-out one.
  Branching programs are not circuits; under R they are entered with the mark "if
  branching programs count".
- Under both readings the second clause, "above cubic size for De Morgan formulas",
  applies to De Morgan formulas. Under R a De Morgan bound above linear size also meets
  the first clause. Whether the cubic clause then governs De Morgan formulas instead is a
  further question on the charter; it is marked "R, cubic clause" where it changes an
  entry.

**Two readings of "cost-to-structure lemma"** for row 1 (r3: B7). **(E)** a lemma that
gives a bound for an explicit function; **(A)** any lemma that gives a bound, explicit or
not. Both are mine; the charter does not say.

The first column gives the X2 entry: "fits" (a wall named in Section 3), "speaks against"
(a statement that none of the three limits the row's reach), or "not determined". The
first kind of refuter goes with it: a row is a candidate of the first kind only if it
"speaks against". The second kind is in the two right columns.

| Row | X2 entry; first kind of refuter | Second kind, reading G | Second kind, reading R |
| --- | --- | --- | --- |
| 1 Counting | **not determined from the files** (r3: B7). Under (E): not a lemma of X2's kind in its non-explicit form; its explicit forms named in the cells are row 2b's bound, the cubic bounds of row 6 through a composition (K-05 5.1), and CHOPRS Thm 50 (row 6) (row 1, column 4; r4: C1); their entries are at rows 2b and 6. Under (A): the recorded stop is explicitness, none of the three walls by name (Section 3); to speak against X2, naturalness and relativization would have to be shown not to limit the non-explicit reach, which the row's cells do not record (RR p. 6 "presumably not" is hedged) (r4: item 6) | By bound of column 4 (r4: item 6). Under (E) the non-explicit bounds (i) to (iii) are not of X2's kind at all; the entries are for (A). (i) Lemma L1, about $2^n/(4\ell n)$ gates. Under treatment T1 of 0.1 (one function per fan-in) and reading S of 0.1: **excluded**, it survives oracle gates of fan-in $\ell\le n-2$ (L1 (u), (a), derived), so it fails the locality test (rule 2), at $\ell=\lfloor n^{\beta}\rfloor$ for $0<\beta<1$ and $n$ large enough that $2\le\ell\le n-2$. Under T2 (a function per gate): **not determined from the files** (to be shown: L1's count with a function per gate). Without reading S: **not determined from the files** (to be shown: the bound at $\ell=2$, about $2^n/(8n)$ gates, with oracle gates of fan-in $n^{\beta}$) (r4: C3, C7). (ii) K-05 Lemma R0: **excluded**, a depth bound, not a size bound (column 4). (iii) K-05 Lemma F, $L(h)\ge\frac{2^r-1}{4+\log(r+1)}$ leaves for some $h$ on $r$ bits, De Morgan formulas (r4: C10). First clause: **excluded**, formulas are not general circuits under G. Second clause, above cubic size for De Morgan formulas: **not determined from the files**. The row's cells give no survival statement for formula leaves (L1 counts circuit gates; R0 is depth; the CHOPRS Thm 48 (2) proof counts oracle formulas for a fixed $\mathcal O$ and states no bound of this kind); RR p. 6, "presumably not" natural, is hedged; relativization is not recorded. To be shown: Lemma F's count with oracle gates of fan-in $r^{\beta}$ (issue R-07); whether membership in the property is decidable in time polynomial in a truth table (root `CHARTER.md` test 2); to be read: Section 5 item 1. (iv) Explicit forms: as rows 2b and 6 (r3: B7; r4: C1) | (i), (ii), (iv): as reading G. (iii) Lemma F (r4: C10): first clause (formulas count as circuits; above linear) and cubic clause: **not determined from the files**, for the reasons and with what would have to be shown as under reading G |
| 2a Hierarchy | **not determined from the files** (r3: A1; run 2: "fits (relativization, with an oracle in print)"). To be shown: Section 3, row 2a | **excluded**: no bound of column 4 is for non-uniform circuits (LOGTIME-uniform; P-uniform), so neither is in scope under G | Santhanam, Williams, $\mathsf P\not\subseteq$ P-uniform $\mathrm{SIZE}[O(n)]$: **excluded**, the argument is "non-constructive and relativizing" (MW17 pp. 8:2, 8:20, M-07), so it fails the oracle test (rule 2), in its model and at its cost; that "not of linear size" counts as "above linear size" is my reading. Hierarchy bound, LOGTIME-uniform size $O(t/\log^3t)$ (above linear for $t(n)\ge n^{1+\delta}$, derived): **not determined from the files** (r3: A1): naturalness not applicable (derived), so it passes that test on rule 2; locality and relativization not recorded. To be read: whether the hierarchy relativizes and whether it holds with oracle gates of fan-in $n^{\beta}$ (Section 5 item 12) |
| 2b Collapse | **not determined from the files** (r3: ruling item 2; run 2: "fits if the derived relativization stands"). Fits by relativization if an oracle at fixed polynomials is sourced and the derived step stands (Section 5 item 9) | $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$, each fixed $k$, above linear: **excluded, if the derived relativization stands**: Kannan's route relativizes (Z-06-A2 table row 2; B-037 Oracle test, derived, step not checked: the relativized complete sets), so it fails the oracle test (rule 2). If that step failed: not determined (locality not recorded; naturalness not determined, B-037); to be read then: Section 5 items 9, 12 (r4: C9). One of row 1's explicit forms is the same bound (r4: C1) | as reading G |
| 2c Alternation trading | **not determined from the files** (run 2: "candidate of the first kind, pending"). It would speak against X2 if relativization and locality were shown not to limit it, since the recorded stop is a limit of the rules (Buss, Williams; Z-06 row 4). To be shown: Section 5 item 5 | **excluded**: not a circuit bound (RAMs, time with space $n^{o(1)}$; column 3) | **excluded**: as reading G; RAMs are not a circuit class under R either |
| 3 Gate elimination | **not determined from the files** (run 2: "candidate of the first kind"). CDJ p. 23:6: the barriers "are not known to apply" (R-02 N20 row; **search record, open at the end**; r2: M3); that does not show that none of the three limits the method. To be shown: Section 5 items 1, 4 | **excluded**: the reach is linear, $3.1n-o(n)$ gates (Li, Yang Thm 1.1; Z-06 row 1), not above linear; the $d$-form, $3.1n-26.1d-25.6$ gates (Z-06-A2, derived), likewise (r4: item 6) | as reading G ($B_2$ circuits are general circuits) |
| 4a Nechiporuk, formulas | **not determined from the files** (r3: ruling item 2; run 2: "fits on my reading"). To be shown: Section 3, row 4a | First clause: **excluded**, formulas are not general circuits under G. Second clause: **excluded**, the recorded bounds are quadratic ($\Omega(n^2/(k\log n))$, HR Thm 3; $\Omega(n^2/2^c\log n)$, Bogdanov Thm 1 item 1, R-02 item 6, **search record, open at the end**), not above cubic | By bound (r4: item 6). (i) HR Thm 3, $\Omega(n^2/(k\log n))$, formulas with arbitrary gates of fan-in $k$, above linear: under reading S of 0.1, **excluded**, under T2 and hence T1: the bound survives arbitrary gates of fan-in $k$, each gate its own function (HR Thm 3, K-05-PA 2.4, sourced; $\Omega(n^{2-\beta}/\log n)$ at $k=n^{\beta}$, derived), so it fails the locality test (rule 2). Without reading S: **not determined from the files** (to be shown: a bound $\Omega(n^2/\log n)$ with gates of fan-in $n^{\beta}$; r4: C7). Also FLY p. 20 call the method "natural in the sense of [RR97]" (R-02 item 6; **search record, open at the end**); the cell does not give the model and size of that sentence, so the exclusion rests on HR Thm 3. (ii) Bogdanov Thm 1 item 1, $\Omega(n^2/2^c\log n)$ for formulas with any gates of fan-in $c$ (R-02 item 6; **search record, open at the end**), above linear: **not determined from the files**. The cell states it for fan-in $c$; at $2^c=n^{\beta}$ that is fan-in $\beta\log n$, not $n^{\beta}$ (derived). The cell's "a single natural property, namely small bias" (Bogdanov p. 22:3) is not placed in RR's notion there. Relativization is not recorded. To be read: Bogdanov's notion of p. 22:3 against RR's; a statement of Theorem 1 item 1 with gates of fan-in $n^{\beta}$; Section 5 item 1. R, cubic clause: both bounds quadratic, not above cubic, excluded |
| 4b Nechiporuk, BPs | **not determined from the files** (run 2: "open"). To be read: Section 5 items 1, 2; whether CKKSZ's compression reaches size $n^2/\log n$ (r4: C9) | **excluded**: branching programs are not general circuits and not De Morgan formulas | If branching programs count: bound about $n^2/\log n$ (AK10 p. 32), above linear. **Excluded at every size $n^d$, $1<d<2$**: CKKSZ (p. 4, Thm 3.6, p. 46) give a natural property against branching programs of size $n^d$, $d<2$, and name Nečiporuk 1966 among the proofs they compress (R-02 item 6, N20 row; **search record, open at the end**), so the method fails the natural-proofs test there (rule 2). At $n^2/\log n$ itself, which is above every $n^d$, $d<2$: **not determined from the files** (to be read: whether CKKSZ's compression reaches size $n^2/\log n$) |
| 5 Khrapchenko | **not determined from the files** (r2: M3, m20; run 2: "candidate of the first kind"). It would speak against X2 if naturalness and relativization were shown not to limit it; locality does not (L2). To be shown: Section 5 items 1, 11 | First clause: **excluded**, formulas are not general circuits under G. Second clause: **excluded**, De Morgan formulas, reach quadratic ($m^2\le L(\oplus_m)\le\frac98m^2$, K-03a Ta-1), not above cubic; for FMT Thm 7.10 likewise: "Khrapchenko's method cannot give larger than quadratic lower bounds" (GTT p. 35:2, column 5) (r4: item 6) | By bound (r4: item 6). (i) Khrapchenko's parity bound, De Morgan formulas, $n^2$, above linear: **not determined from the files** (r3: B6): it passes the locality test (does not survive, L2, derived; T1 and T2 of 0.1; rule 2); naturalness not determined (no source names it, R-02 item 6, **search record, open at the end**); relativization not recorded. To be read: Section 5 items 1, 11 (r4: C9). (ii) FMT Thm 7.10, $L(f)\ge\mathrm{Khr}(f)$ ("as the paper reports; not sourced here"): **not determined from the files**: the row's cells give no locality, naturalness or relativization statement for it with a general $f$ (L2 is for parity). To be shown or read: the inequality with oracle gates of fan-in $n^{\beta}$; Section 5 items 1, 11. R, cubic clause: **excluded** for both, quadratic (K-03a Ta-1; GTT p. 35:2) |
| 6 Shrinkage | **not determined from the files** (r3: ruling item 2; run 2: "fits if Lemma L4 stands"). It would fit by locality if Lemma L4 were checked (P1, P2) and stated for the method at the cubic reach | First clause: **excluded**, formulas. Second clause: **excluded**, the bounds of Håstad and Tal are cubic up to polylogarithmic factors (Hå-1, Ta-2 of K-03a), not above cubic; CHOPRS Thm 50, $N^{3-\varepsilon}$, not above cubic (M-06 Section 4; r4: C5) | By bound (r4: item 6). (i) Håstad Thm 8.1 and Tal Thm 7.2 (Hå-1, Ta-2), De Morgan formulas, above linear. Under T1 of 0.1, on the scout's reading of the class of Thm 48 (2), and under reading S: **excluded**, the bounds survive oracle gates of fan-in $N^{\beta}$ at $N^{3-\varepsilon}$ (CHOPRS Thm 48 (2), stated for $\mathsf{Andreev}_N$, M-06 Section 3), so they fail the locality test (rule 2). Under T2, or without reading S: **not determined from the files**; to be shown: the bound of Thm 48 (2) with a function of its own at each oracle gate (its proof counts formulas for a fixed $\mathcal O$, K-05-PA 2.2), or at the row's own cost (r4: C3, C7). R, cubic clause: excluded, not above cubic. (ii) CHOPRS Thm 50, $L\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for all $\varepsilon>0$, $L\in\mathsf E$, above linear (r4: C5): **not determined from the files**. It passes the locality test (rule 2): it does not survive, $L\in\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$, "provably non-localizable" (M-06 Section 4); one oracle, so under T1 and T2; fan-in $N^{o(1)}$ is below $N^{\beta}$ for every $\beta>0$ and large $N$ (derived); how an oracle gate counts in the size is not stated (K-05-PA 2.2). Its naturalness and relativization are not in the row's cells. To be read: CHOPRS p. 25:34, the proof of Thm 50, for whether its property is constructive and large and whether the argument relativizes; Section 5 item 1. R, cubic clause: excluded, not above cubic |
| 7 Karchmer, Wigderson | **not determined from the files** (r2: M5): Corollary M limits robust depth bounds, and the row's cells say nowhere that the method is robust (r4: item 6). To be shown: row 7, locality | **excluded**: a depth bound, about $3\log n$ (column 4), not a size bound | as reading G |
| 8a, 8b | **not determined from the files**; on my reading not lemmas of X2's kind: the recorded statements are simulations (GKW Thm 2.1; Vi09 Thm 25; OS18 Lemma 14), not bounds. To be settled: whether a simulation is a lemma of X2's kind (a question on the charter's wording); to be read: Section 5 items 7 (8a) and 12 (8b) (r4: C9) | **excluded**: no bound (column 4: a reduction) | as reading G |
| 9 HPV | **not determined from the files**: the row's cells hold M-03's block-respecting construction and otherwise "to be sourced" (r4: item 6). To be read: Section 5 item 3 (r4: C9) | **excluded**: not a circuit bound (multitape machines; column 3) | as reading G |
| 10 IPS | **not determined from the files** (r2: M4, m8; run 2: "candidate of the first kind on the files"). To be shown: Section 3, row 10 | **excluded**, the bounds of column 4 (IPS Cor. 4, Cor. 3; the bounds Chen, Tell report from KW16): depth-$d$ threshold circuits, a restricted class (r4: item 6) | By bound (r4: item 6). (i) IPS Cor. 4, $n^{1+1/(\nu_d-1)}$ wires, above linear: **not determined from the files**. Locality: passes at large depth under T2 of 0.1 (does not survive, CHOPRS p. 25:10); under T1, not determined (to be read: the constructions of CHOPRS's [3], [14]; r4: item 7); at a fixed depth, not determined (to be shown: IPS's bound at depth $d$ with oracle gates of fan-in $n^{\beta}$, or an oracle circuit below it; r4: C9). Naturalness: AK10 p. 14:32, "These are natural proofs", in a notion defined there as QuasiP-natural (decision in time $2^{n^c}$; R-02 items 6, 7, **search record, open at the end**); root `CHARTER.md` test 2 asks for time polynomial in a truth table; so it fails that test only if AK10's sentence is read in RR's or the charter's sense (r2: hunt, M5). Relativization: not recorded. To settle: a source that states IPS's property in RR's sense, or a relativization statement. (ii) IPS Cor. 3, $(n/2)^{1/(2(d-1))}$ gates: **excluded**, not above linear (column 4). (iii) The bounds at depth 2 and at depth 3 with a top majority gate that Chen, Tell fn. 3 report [KW16, not read]: **not determined from the files**; the row's cells do not give their form (M-02 Section 5 records them as "better than the above, still sub-cubic", measure n.s.); to be read: KW16 (M-02 Section 5) |
| 11 Switching lemma | **not determined from the files** (r3: A2; run 2: "fits by naturalness"). For parity the recorded stop is the target's own upper bound (below); to be read: the constant $c$ of LSTU p. 3 (Section 5 item 8). For the bound of CLMZ26, LZ26 (**unrefereed**): **not determined from the files**; to be read: their method (a switching lemma or another) and any statement on its naturalness, locality or relativization (issue R-06) (r4: C2) | **excluded**, both bounds of column 4 (Håstad's parity bound; CLMZ26, LZ26): depth-$k$ $\mathsf{AC}^0$, a restricted class | Håstad's parity bound, exponential size, above linear: **excluded**, the switching-lemma proof for parity is $\mathsf{AC}^0$-natural (RR pp. 7 to 8, for the "bounds of Furst, Saxe, Sipser, Yao, Håstad thesis"; LSTU pp. 10 to 11: "the switching-lemma proof for parity" gives a property testable by a depth-2 $\mathsf{AC}^0$ circuit of size $O(N^2)$; R-02 N20 row, **search record, open at the end**; r3: B3), so it fails the natural-proofs test (rule 2), in the row's model and at its cost. The bound $2^{\Omega((n\log n)^{1/(d-1)})}$ of CLMZ26, LZ26 (**unrefereed**; M-08-PA 4.1), above linear: **not determined from the files** (r4: C2): the naturalness statements quoted are for the parity proof, and M-08-PA 4.1 records no method, naturalness, locality or relativization for these preprints. To be read: their method and any such statement (issue R-06) |

**Second kind of refuter, by row and bound** (r3: A1, B3, B6, B7; r4: item 6, C2, C3, C5,
C7, C10). A list, not a verdict. Each line names one bound, its entry under reading G and
under reading R, and the cell of the table above that gives it. T1, T2 and S are the
readings of 0.1; (E) and (A) are those above. Run 3's summary sentences ("No row is shown
by its cells to be a refuter of the second kind"; "Above cubic size for De Morgan
formulas: no row") are dropped (r4: item 6; the second was false under (A), C10).

- Row 1, Lemma L1 (of X2's kind under (A) only). G and R: excluded under T1 with S; not
  determined under T2 or without S. Cell: row 1, (i).
- Row 1, K-05 Lemma R0. G and R: excluded, a depth bound. Cell: row 1, (ii).
- Row 1, K-05 Lemma F, above cubic size for De Morgan formulas (under (A) only). G: first
  clause excluded, second clause not determined. R: not determined. Cell: row 1, (iii).
- Row 1, explicit forms: entered at rows 2b and 6. Cell: row 1, (iv).
- Row 2a, hierarchy bound (MW17 p. 8:3). G: excluded, uniform. R: not determined. Cell:
  row 2a.
- Row 2a, Santhanam, Williams. G: excluded, uniform. R: excluded (MW17 pp. 8:2, 8:20, as
  M-07 records; "not of linear size" read as "above linear"). Cell: row 2a.
- Row 2b, $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$. G and R: excluded if the derived
  relativization stands (Z-06-A2; B-037); otherwise not determined. Cell: row 2b.
- Row 2c, Williams' bound for SAT. G and R: excluded, not a circuit bound. Cell: row 2c.
- Row 3, Li, Yang Thm 1.1 and the $d$-form. G and R: excluded, linear. Cell: row 3.
- Row 4a, HR Thm 3. G: excluded (formulas; quadratic). R: excluded with S (T2, hence T1);
  not determined without S. Cell: row 4a, (i).
- Row 4a, Bogdanov Thm 1 item 1. G: excluded (formulas; quadratic). R: not determined;
  cubic clause excluded. Cell: row 4a, (ii).
- Row 4b, AK10's report, about $n^2/\log n$. G: excluded. R, if branching programs count:
  excluded at sizes $n^d$, $1<d<2$ (CKKSZ, R-02 item 6, **search record, open at the
  end**); not determined at $n^2/\log n$. Cell: row 4b.
- Row 5, Khrapchenko's parity bound. G: excluded. R: not determined; cubic clause
  excluded. Cell: row 5, (i).
- Row 5, FMT Thm 7.10. G: excluded. R: not determined; cubic clause excluded. Cell: row 5,
  (ii).
- Row 6, Håstad Thm 8.1 and Tal Thm 7.2. G: excluded, not above cubic. R: excluded under
  T1 (scout's reading of the class) with S; not determined under T2 or without S; cubic
  clause excluded. Cell: row 6, (i).
- Row 6, CHOPRS Thm 50. G: excluded, not above cubic. R: not determined; cubic clause
  excluded. Cell: row 6, (ii).
- Row 7, $(3-o(1))\log n$ in depth. G and R: excluded, a depth bound. Cell: row 7.
- Rows 8a, 8b: simulations, no bound. G and R: excluded. Cell: rows 8a, 8b.
- Row 9: no bound in the cells. G and R: excluded, not a circuit model. Cell: row 9.
- Row 10, IPS Cor. 4. G: excluded, restricted class. R: not determined. Cell: row 10, (i).
- Row 10, IPS Cor. 3. G: excluded. R: excluded, not above linear. Cell: row 10, (ii).
- Row 10, the bounds reported from KW16. G: excluded. R: not determined. Cell: row 10,
  (iii).
- Row 11, Håstad's parity bound. G: excluded, restricted class. R: excluded (RR pp. 7 to
  8; LSTU pp. 10 to 11; R-02 N20 row, **search record, open at the end**). Cell: row 11.
- Row 11, CLMZ26, LZ26 (**unrefereed**). G: excluded, restricted class. R: not
  determined (to be read: issue R-06). Cell: row 11.

What would settle each "not determined" is in its cell.

**A recurring stop that X2 does not name.** Two bounds are proved for parity and are
tight or nearly tight for parity (r4: item 6, by bound): Khrapchenko's parity bound of
row 5, up to the factor $\frac98$ (K-03a Ta-1); Håstad's parity bound of row 11, in the
exponent $1/(k-1)$ of $n$, with constants $(1/10)^{k/(k-1)}$ and 1 in the exponent
(M-08-PA 4.1). The stop for these two bounds is the target's own complexity. LSTU
p. 3 (unrefereed; M-08-PA 4.1): "The challenge is to prove a stronger lower bound for
some other explicit function." Row 10 is not such a case: IPS's bound does not match
parity's upper bound, as IPS themselves say (M-02 Section 4; r2: M4). Whether "the
target is easy" is a fourth wall or a case of the others is for R-04.

## Lines removed from R-01a that served this text (word for word, from `882d789`)

Each block below is a line or passage of the note before the move that referred to
Sections 3 and 4 or served only them. R-01a drops or rewords it; the hand-in
`ledger/2026-12-14-R-01a-builder-1.md` lists each with its reason.

**Section 6, table row.**

```
| Section 3 (walls) and Section 4 (X2) | derived: my reading of the recorded statements, under the rule of ruling item 2; the readings G and R of "circuits" and (E) and (A) of "cost-to-structure lemma" are mine and marked (r3) |
```

**Section 6, "An audit should check first", items 2, 4, 5.**

```
2. Sections 3 and 4, every entry, against ruling item 2: each "excluded", "fits" or
   named wall names a statement of the row's own cells, in the row's model and at its
   cost; each row is placed under readings G and R by its cells (r3).
3. That every use of R-02 items 6 and 7 carries "search record, open at the end".
4. Rows 7 and 10: the new "not determined" walls, against K-05 4.1, 4.2 and M-02 Section 4.
5. Rows 2a and 11 in Sections 3 and 4 (A1, A2), and the r3 cells of 1.1 listed in the
   hand-in `ledger/2026-12-13-R-01-builder-3.md`.
```

**"Not verified", row 2b.**

```
- Row 2b: Kannan read only in an exposition (Z-06). The relativization of Kannan's route
  is derived (Z-06-A2; B-037); Section 4's exclusion of row 2b from the second kind rests
  on it.
```

**"Not verified", row 2a.**

```
- Row 2a: no file records whether the time hierarchy against LOGTIME-uniform circuits
  relativizes; Section 4 leaves the hierarchy bound not determined (r3: A1).
```

**"Not verified", row 4a.**

```
- Row 4a: no entry rests on the reading that Bogdanov's $\oplus$-natural barrier bounds
  Nečiporuk's method; Section 3 lists it as recorded, not the stop (r3).
```

**"Not verified", row 6.**

```
- Row 6: no entry rests on Lemma L4, a sketch; Section 3 says what it would give (r3).
```

**"Not verified", rows 8b, 11.**

```
- Rows 8b, 11: LSTU is unrefereed, and the constant $c$ of its p. 3 is not given in the
  file; no wall is named from it (r3: A2).
```

**"Not verified", readings.**

```
- The readings G and R of "circuits", the mark "if branching programs count", the
  "cubic clause" question, and the readings (E) and (A) of row 1 are mine (r3: ruling
  item 3, B6, B7).
```

**"Not verified", row 1.**

```
- Row 1, reading G and R: survival of Lemma L1 with a different function at each gate is
  not shown (r3: B4).
```

**"Not verified", treatments.**

```
- The treatments T1 and T2 of 0.1 (which oracle gates) and reading S (survival with a
  loss) are mine; the note chooses none, and every entry that rests on one is marked
  there (r4: C3, C7; ruling 2, item 7). The class of CHOPRS Thm 48 (2) is read with the
  scout's reading of M-06 1.3 (r4: C4).
```

**Section 5, item 4 (its last clause was dropped in R-01a).**

```
4. **Locality of gate elimination.** Does a gate-elimination bound survive gates of
   fan-in $n^{\beta}$ (start: HR Thm 1 on circuits with medium fan-in, K-05-PA 2.4;
   GHKK's framework)? Fills the locality cell of row 3; bears on its X2 entry.
```

**Section 5, item 8 (its last clause was dropped in R-01a).**

```
8. **LSTU**: the refereed version, if any, and the constant $c$ of p. 3 (Corollary or
   Theorem number, value), to place the conditional wall against the reach of rows 8b
   and 11 (r3: A2).
```

**Section 2, Lemma L4, the list of places of the count (changed in R-01a).**

```
**Two points
unverified** (r3: B2; the same count, P1 and P2, at: Section 3 rows 4a and 6, Section 4
row 6, Section 5 item 10, Section 6 table, "Not verified"; r4: item 6):
```
