# R-01. The reach table

**What this note is (R-01a; r5: ruling 3).** The reach table as a record of what the
audited files give for each lemma. It names no wall as the stop of a row and gives no
verdict on hypothesis X2 of `e2/CHARTER.md`. Its Sections 3 and 4 (the walls, and the rows
against X2) and the reading rules of Section 0.1 that only they used moved, word for
word, to `notes/r/R-04-reading-columns-draft.md`, a draft for issue R-04, by item 1 of
`ledger/2026-12-13-R-01-chair-3.md`. The section numbers 0, 1, 2, 5, 6 are kept, so that
the places named by the audits stay valid. Builder run 5 of 14 Dec 2026 (run 313), on the
branch `run/313-R-01a`, marks its changes "(r5: ...)"; the hand-in
`ledger/2026-12-14-R-01a-builder-1.md` lists every removed sentence and every changed line.

Builder run 1 of 9 Dec 2026 (run 262), on the branch `run/262-R-01`. Builder run 2 of
13 Dec 2026 (run 284), on the branch `run/284-R-01`, after the audit
`ledger/2026-12-09-R-01-auditor-1.md` (fail: major defects M1 to M6, minor m1 to m21).
Issue R-01 of `e2/BOARD.md`; R-01a since ruling 3. Evidence for gate E2-1.

Run 2 marks each place it changed with "(r2: ...)", naming the defect, or "(r2: hunt)"
for a change found by searching the note for a defect of the same kind. The hand-in
`ledger/2026-12-13-R-01-builder-2.md` lists every change. Builder run 3 of 13 Dec 2026
(begun as run 293 and cut by a crash of the machine; continued as run 296), on the branch
`run/293-R-01`, after the second audit
`ledger/2026-12-13-R-01-auditor-2.md` (fail: A1, A2, B1 to B9) and the chair's ruling
`ledger/2026-12-13-R-01-chair-1.md`. Run 3 marks its changes "(r3: ...)"; the hand-in
`ledger/2026-12-13-R-01-builder-3.md` lists every entry changed. Builder run 4 of 13 Dec
2026 (run 306), on the branch `run/306-R-01`, after the third audit
`ledger/2026-12-13-R-01-auditor-3.md` (fail: C1 to C10) and the ruling
`ledger/2026-12-13-R-01-chair-2.md`, marks its changes "(r4: ...)"; the hand-in
`ledger/2026-12-13-R-01-builder-4.md` lists every changed line.

**Status claimed.** The rule for cells (ruling 1, item 2; r5: written as the rule, not as
a claim about every cell, ruling 2 item 6): a cell quotes a statement recorded in an
audited file of the repository, with the file, its place and its status; or it is marked
**derived** (an argument of this note, not audited); or it is marked **to be sourced**
with what would have to be read; or it reads **not recorded** in the sense of 0.1 (r5:
ruling 3, item 3); or it quotes a file's own "not determined" (B-032, B-037). Nothing
is written from memory as known. The four lemmas of Section 2 are mine: **derived**. No
source was opened in any run. No list of the note claims
completeness (r3: ruling item 4). I write "the files" for the
audited files listed in Section 0.2.

## 0. Conventions and what is built on

### 0.1 Notation, the three tests, a reading rule, and "not recorded"

Notation as in the opening paragraph of `e2/STATE.md`: $D(f)$ is the least depth of a
fan-in-2 circuit over $\{\wedge,\vee\}$ with negations at the inputs; $L(f)$ the least
number of leaves of such a formula (De Morgan, $U_2$). $B_2$ is the full binary basis.
$N=2^n$ is the input length of a truth table. Every bound keeps the model of its source;
rule 4 of the added rules of `ops/PROTOCOL.md` is applied in Section 1.2.

- **Locality test** (`e2/CHARTER.md`, test 5). Gates of fan-in at most $n^{\beta}$ that
  compute arbitrary functions are added. Two cost conventions: **(u)** an oracle gate
  costs one unit (one gate, one level); **(a)** it costs what an AND of the same fan-in
  costs ($m-1$ binary gates, or depth $\lceil\log m\rceil$). Under (a) an oracle gate of
  fan-in 1 costs 0 (r2: M2). Where a source fixes another convention (wires;
  $\mathrm{SIZE}_t$; a depth charge $w$), I name it. For formulas measured in leaves, an
  oracle gate adds no leaf under (u) or (a): the leaves are the inputs it reads (derived,
  from the definitions of size in M-06 Section 6). "Survives" means: the source states the
  bound for the model with oracle gates.
- **Naturalness test.** Razborov, Rudich's notion (R-02 Section 1). Where a source uses
  another notion (black-box natural of Fan, Li, Yang; $\oplus$-natural of Bogdanov; the
  notion of Bogdanov, Rosen; compression of Chen, Kabanets, Kolokolova, Shaltiel,
  Zuckerman), I name it, as R-02 Section 6 does.
- **Relativization test.** For a statement about classes of uniform machines: the
  standard sense, oracle machines. For a non-uniform bound on one explicit function a
  standard sense is not recorded, in the sense of the last bullet (r5: D10). The reading of `catalogue/entries/B-030` allows gates
  for a fixed oracle language $A$, of any fan-in. For one function it gives the same
  conclusion as the locality test at $\beta=1$: no bound above one gate survives every
  oracle language (Lemma R in Section 2). As tests the two differ: the locality test
  allows arbitrary functions of fan-in at most $n^{\beta}$ (r2: m17). So the column
  records the standard sense only, and for the circuit rows says so.
- **Reading rule 1: the mark of R-02** (r2: M3). R-02 items 6 and 7 (its Sections 6 and
  7, with the search record at the end of Section 7, and the seed-check rows N20 and X2
  that rest on them) are "a search record, open at the end": three audits each found a
  source the sheet lacked (board, row R-02; `ledger/2026-12-09-R-02-chair-2.md`). Every
  place of this note that uses them carries the words **search record, open at the end**.
  A negative result ("no source names it") from these items is the result of that search
  only.
- **"Not recorded"** (r5: ruling 3, item 3; D10). A cell may read "not recorded". The
  words mean: the builder found no statement for this cell in the files of Section 0.2,
  at the places it read. It is a search record, open at the end, like a row "no source
  found" of a sheet. It is not a claim about all the files.

### 0.2 Files built on, with their status on the board (`e2/BOARD.md`, rows read 9 Dec; the first audit found them matching)

| Short name | File | Status |
| --- | --- | --- |
| R-02 | `notes/r/R-02-natural-proofs-for-formulas.md` | audited-pass (run 261), sourced; **items 6 and 7 are a search record, open at the end**: three audits each found a source the sheet lacked |
| M-01 | `notes/m/M-01-allender-koucky-2010.md` | audited-pass, sourced |
| M-02 | `notes/m/M-02-chen-tell-2019.md` | audited-pass, sourced; Impagliazzo, Paturi, Saks read in its journal text (sections) |
| M-03 | `notes/m/M-03-lipton-williams-2013.md` | audited-pass, sourced |
| M-05 | `notes/m/M-05-magnification-sheet-2.md` | audited-pass, sourced |
| M-06 | `notes/m/M-06-chen-et-al-2022-locality.md` | audited-pass, sourced |
| M-07 | `notes/m/M-07-search-superlinear-threshold.md` | audited-pass, sourced; Murray, Williams 2017 read in full (its Section 2.2) |
| M-08-PA | `notes/m/M-08-prior-art.md` | audited-pass on its third audit (run 257); sourced where read in full text; rows marked "as the paper reports", "abstract only", "slides" or "unrefereed" are not sourced |
| K-02 | `notes/k/K-02-karchmer-raz-wigderson-1995.md` | audited-pass, sourced |
| K-03a, K-03b | `notes/k/K-03a-composition-table-part-1.md`, `notes/k/K-03b-composition-table-part-2.md` | audited-pass, sourced; K-03b Section 1.3 is "as the paper reports; not sourced here" |
| K-04 | `notes/k/K-04-composition-form.md` | proved, for the statements of `ledger/2026-12-09-K-04-chair-2.md` |
| K-05 | `notes/k/K-05-oracle-gates-and-the-atom.md` | proved, for the statements of `ledger/2026-12-09-K-05-chair-2.md` (among them Definition R, Lemmas R0, M, D, P, F, O2, Corollary M); Lemma C (lower bound), Corollary C (a), (b), Lemma A: derived |
| K-05-PA | `notes/k/K-05-prior-art.md` | audited-pass on its third audit (run 239); Section 2 sourced; Sections 3, 4, 5.3 the scout's comparison, derived |
| Z-06 | `notes/z/Z-06-unrestricted-bridges.md` with `ledger/2026-12-07-Z-06-auditor-2.md` (Z-06-A2) | audited-pass (run 152); the $d$-form of row 1, the gadget argument and its repair stay derived |
| B-030, B-032, B-037 | `catalogue/entries/` | entries of Z-06, audited with it (Z-06-A2 audited B-030 to B-037; the entries' own fields still say "not audited since") |

Abbreviations of sources, as the files use them: RR (Razborov, Rudich), FLY (Fan, Li,
Yang), CKKSZ (Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman), CIKK (Carmosino,
Impagliazzo, Kabanets, Kolokolova), BR (Bogdanov, Rosen), GK (Guo, Komargodski), LSTU
(Loff, Sherif, Talebanfard, Ugazio; unrefereed), CHOPRS (Chen, Hirahara, Oliveira, Pich,
Rajgopal, Santhanam 2022), GHKK (Golovnev, Hirsch, Knop, Kulikov), CDJ (Carmosino, Dang,
Jackman), MW17 (Murray, Williams 2017), HR (Hrubeš, Rao), GTT (Gál, Tal, Trejo Nuñez),
FMT (Filmus, Meir, Tal), LLS (Laplante, Lee, Szegedy), GKW (Golovnev, Kulikov,
Williams), Vi09 (Viola 2009), IPS (Impagliazzo, Paturi, Saks), OPS19 (Oliveira, Pich,
Santhanam), AK10 (Allender, Koucký), GW13 (Goldreich, Wigderson).

## 1. The table

### 1.1 Main table

A cell that quotes a file names the file and place (r4: item 6; run 3 had "Each cell
names its file and place", which the cells "to be sourced" do not meet). "Derived" marks
my own step. "Not recorded" is used in the sense of 0.1 (r5: D10); it is followed by what
would have to be read (r2: m15). A cell says what its file records, in the file's terms,
with the loss, the condition and the marks that the file gives; it does not class the
row (r5: ruling 3, item 2).

| # | Lemma | Code class, cost | Bounds, as recorded (r4: item 6; run 3: "Best bound") | Cost where it stops | Locality | Naturalness | Relativization |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Counting | any class with few codes of cost $\le b$; formulas (leaves), circuits with oracle gates (gates; weighted depth) | non-explicit: some $h$ on $r$ bits has $L(h)\ge\frac{2^r-1}{4+\log(r+1)}$ (K-05 Lemma F, proved). With oracle gates: for $n\ge4$, $1\le\ell(n)\le\log n$, $w(n)>0$, more than half the functions on $n$ bits have $\mu^*(f)>(n-2-\log\log(2n+6))/\lambda$. Here $\mu^*(f)$ is the least weighted depth of $f$ over circuits with gates for one function $h$ on $m\le\ell(n)$ bits, at charge $w(n)$; every robust depth bound is at most $\mu^*$, and $\mu^*$ is robust by definition (K-05 Lemma R0, proved; K-05 4.2); $\lambda$ is below (r2: hunt, the hypotheses of R0 restored). Explicit forms named in the cells of this table (a list, not a search of the files; r4: C1): (i) through a hierarchy: $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$ for each fixed $k$ (Kannan, Z-06 row 2: read only in an exposition, **not sourced**; row 2b); (ii) through a composition: "the cubic bound is a formula-size bound that charges $L(h)$ for the outer function, obtained by counting" (K-05 5.1; the bounds of row 6); (iii) CHOPRS Thm 50, a language $L\in\mathsf E$ whose outer function $f_{\mathrm{hard}}$ on $\log N$ bits "exists by a simple counting argument" (K-05-PA 2.2, p. 25:34; row 6, locality cell) | By bound of column 4 (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** K-05 Lemma F, $L(h)\ge\frac{2^r-1}{4+\log(r+1)}$ for some $h$ on $r$ bits: where it ends: not recorded, in the sense of 0.1; to be read: an upper bound on $L$ that holds for every function on $r$ bits. **(ii)** K-05 Lemma R0, more than half of the functions on $n$ bits have $\mu^*(f)>(n-2-\log\log(2n+6))/\lambda$: where it ends: not recorded (0.1); to be read: an upper bound on $\mu^*(f)$ that holds for every $f$ on $n$ bits. **(iii)** $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$ for each fixed $k$ (column 4, explicit form (i); row 2b): "fixed polynomials only" (Z-06-A2, table row "Collapse", Reach); "Fixed-polynomial bounds at level 2 and above. Nothing superpolynomial" (B-037, Reach, l. 26). **(iv)** The cubic bound through a composition (column 4, explicit form (ii), from K-05 5.1; column 4 names it as the bounds of row 6): see row 6, entries (i) and (ii). **(v)** CHOPRS Thm 50 (column 4, explicit form (iii)): where its bound ends: not recorded (0.1) at K-05-PA 2.2 and M-06 Section 4, which record its statement and proof; to be read: CHOPRS p. 25:34 (r7: F1, F2: the sentences of run 6 that spoke for several bounds, and their pointers, dropped) | Stated for circuits with oracle gates (r5: D4, the class word "survives" dropped; r6: E6, "each with a loss" dropped: R0's factor $\lambda$ below is 1 when $w(n)\ge\log\ell(n)$, from its definition, derived). Depth: K-05 Lemma R0 (proved): fan-in $\ell(n)\le\log n$, charge $w(n)$, any $q,a$, gates for one function $h$ per circuit (K-05 4.1, Remark (2)); loss factor $\lambda=\max(1,\log\ell/w)$ (K-05 writes $\beta$; renamed here, since $\beta$ is the locality exponent; r2: m18). Size: Lemma L1 below (derived; r2: M2): $n\ge4$, fan-in $2\le\ell\le n-2$ (r6: item 4, L1's range), one function per fan-in for the whole circuit (r3: B4). Under (u): at most half the functions have circuits of at most $s_0$ gates, $s_0\approx2^n/(4\ell n)$; the loss against $\ell=2$, about $2^n/(8n)$, is a factor of about $\ell/2$ (arithmetic from $s_0$, derived; r5: D4). Under (a): at most half have circuits of cost at most $\lfloor(s_0-n)/2\rfloor$. Run 1 claimed $s_0$ under (a) by a false step (counterexample in Section 2). CHOPRS Thm 48 (2) proof counts oracle formulas for a fixed $\mathcal O$ (K-05-PA 2.2, p. 25:33) | RR p. 6: counting arguments are "presumably not" natural (R-02 Section 3, last paragraph). Kannan's obstruction (brute force over truth tables on $O(\log n)$ bits): not determined (B-037, natural-proofs test). **To be shown** (r3: B9): for the class that the brute force tests on truth tables of $O(\log n)$ bits (circuit complexity above $n^k$, B-037 Obstruction), whether membership is decidable in time polynomial in a truth table and whether most functions are outside (root `CHARTER.md` test 2); or read Kannan 1982 (Section 5 item 9) | Kannan's route relativizes: **derived** (Z-06-A2 table row 2; B-037 oracle test), step not checked: the relativized complete sets. An oracle that would stop it above fixed polynomials: **to be sourced** (Section 5 item 9; r3: ruling item 2) |
| 2a | Simulation and hierarchy: time hierarchy against uniform circuits | LOGTIME-uniform circuits, size | a problem solvable in time $t$ without LOGTIME-uniform circuits of size $O(t/\log^3t)$ (MW17 p. 8:3, M-07 Section 2.2, as the paper reports). $\mathsf P\not\subseteq$ P-uniform $\mathrm{SIZE}[O(n)]$ (Santhanam, Williams, as MW17 pp. 8:2, 8:4 report; M-07) | By bound (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** The hierarchy bound, a problem solvable in time $t$ without LOGTIME-uniform circuits of size $O(t/\log^3t)$: the same bullet of the file goes on: "every time-$t$ problem has LOGTIME-uniform $O(t\log t)$-size circuits [22]" (MW17 p. 8:3; M-07 Section 2.2, ll. 479 to 481). **(ii)** Santhanam, Williams, $\mathsf P\not\subseteq$ P-uniform $\mathrm{SIZE}[O(n)]$: where it ends: not recorded (0.1); to be read: Santhanam, Williams' paper, and MW17 pp. 8:2, 8:4 | not recorded. **To be sourced**: whether MW17's simulation and hierarchy (pp. 8:3, 8:4) or Santhanam, Williams' argument is stated for circuits with oracle gates of fan-in $n^{\beta}$; read MW17 Sections 1 to 3 and Santhanam, Williams (r2: m15) | For Santhanam, Williams' bound: naturalness in Razborov, Rudich's sense (0.1, Naturalness test): not recorded, in the sense of 0.1; to be read: Santhanam, Williams' paper (r7: F3: MW17's "non-constructive and relativizing", which the file does not place under natural proofs, is quoted under relativization only). For the hierarchy bound (MW17 p. 8:3): not recorded, in the sense of 0.1; to be read: MW17 Sections 1 to 3 (r7: the pointer to Section 5 item 12, which asks for locality and relativization, dropped) (r6: E1, the note's own "not applicable", carried over from B-032's bridge, dropped) | For the hierarchy bound (MW17 p. 8:3): **not recorded** (r3: A1). **To be sourced**: whether the time hierarchy against LOGTIME-uniform circuits, as MW17 p. 8:3 states it, relativizes (M-07 records the citation [22] after the simulation clause, not after the hierarchy). For Santhanam, Williams' bound (linear size): **relativizes**, "non-constructive and relativizing" (MW17 pp. 8:2, 8:20, M-07). Oracle recorded in the row's files: MW17 Thm 19 (p. 8:19, M-07): for every $k$ an oracle $B$ with every language of $\mathsf{TIME}[n^k]^B$ in $O(n)$-size $B$-oracle circuits constructible in $\mathsf{LOGSPACE}^B$. M-07 records it as making MW17's Thm 2 (General Circuit $n^{\varepsilon}$-Composition has no $n^{1+o(1)}$-size circuits constructible in logarithmic space) "Non-relativizing". It is stated for $\mathsf{TIME}[n^k]$ with $k$ fixed and for logspace-constructible circuits; the file does not state it for either bound of column 4 (r3: A1) |
| 2b | Simulation and hierarchy: collapse (Karp, Lipton) with counting (Kannan) | circuits, size | $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$, each fixed $k$ (Z-06 row 2; Kannan read only in lecture notes, **not sourced**). Lemma: Karp, Lipton 1982, Thm 6.1 (sourced, Z-06) | **(i)** $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$, each fixed $k$: "fixed polynomials only" (Z-06-A2, table row "Collapse", Reach); "Fixed-polynomial bounds at level 2 and above. Nothing superpolynomial" (B-037, Reach, l. 26) (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4) | not recorded. **To be sourced**: Kannan 1982 (for the owner), or an exposition that states the bound for circuits with oracle gates of fan-in $n^{\beta}$ (r2: m15) | lemma: not applicable (a property of classes, B-037); obstruction: not determined (B-037). **To be shown** (r3: B9): as in row 1, for the class that the brute force tests on truth tables of $O(\log n)$ bits, whether membership is decidable in time polynomial in a truth table and whether most functions are outside (root `CHARTER.md` test 2); or read Kannan 1982 | relativizes: **derived** (Z-06-A2; B-037). Oracle: **to be sourced** (Section 5 item 9) |
| 2c | Simulation and hierarchy: alternation trading | RAMs, time $n^c$ with space $n^{o(1)}$ | SAT not in time $n^c$ and space $n^{o(1)}$ for every $c<2\cos(\pi/7)\approx1.8019$ (Williams, Thms 1.2, 7.3, in the numbering of ECCC TR07-036; the journal numbering is unverified, B-032; Z-06 row 4, sourced) (r2: m13) | **(i)** SAT not in time $n^c$ and space $n^{o(1)}$ for every $c<2\cos(\pi/7)$: the rules R0 to R2 refute exactly for $c<2\cos(\pi/7)$ (Buss, Williams 2015, Thm 1.1, Thm 5.5; Z-06 row 4, sourced: "the rules R0–R2 stop exactly there") (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4) | not recorded. **To be sourced**: the charter states the test for circuits; for RAMs it needs a definition first (a RAM with oracle instructions of $n^{\beta}$ bits), then Williams 2008 and Buss, Williams 2015 read for it (r2: m15) | not applicable (B-032) | **not determined** (Z-06 row 4; B-032: whether the query tape fits the space bound is the open point; to be read: Section 5 item 5; r4: C9) |
| 3 | Gate elimination | $B_2$ circuits, gates | an affine disperser for sublinear dimension needs $3.1n-o(n)$ gates (Li, Yang Thm 1.1; Z-06 row 1, sourced at the depth "sections"). The form for every $d$: fewer than $3.1n-26.1d-25.6$ gates force a constant affine subspace of dimension $d$ (Z-06-A2, **derived**) | By bound (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** Li, Yang Thm 1.1, $3.1n-o(n)$ gates: "linear so far" (Z-06, table row "Gate elimination", Reach, l. 455; r6: item 2). GHKK Thms 3, 5, Cor 7 bound the gain per step on gadget compositions; they bound Li, Yang's argument only in its last $O(d)$ substitutions (Z-06-A2 (2), **derived**, not independently audited). **(ii)** The form for every $d$, $3.1n-26.1d-25.6$ gates (Z-06-A2, derived): the same row of Z-06 states this form as its lemma and gives it the same Reach, "linear so far" (l. 455) | B-030, oracle test, in the project's reading (circuits may also use gates for a fixed oracle language $A$): "Lemma: does not survive when $A$ computes the disperser (one gate suffices; derived)" (B-030, l. 22) (r6: E3, the note's word "kills" replaced by B-030's words). For $0<\beta<1$: not recorded. **To be sourced**: HR Thm 1 on circuits with medium fan-in (K-05-PA 2.4), GHKK's framework (Section 5 item 4) (r2: m15) | From R-02, seed check N20, row "gate elimination"; its search is query 13 of the record of item 7 (**search record, open at the end**; r2: M3). None calls it natural, after a search under "gate elimination" with "natural proofs", "natural property", "naturalize". FLY p. 8: "not being black-box natural (at least in our eyes)". GHKK (ECCC TR16-119 rev. 1, p. 11): if subexponentially strong one-way functions exist, then **for any class of predicates containing at least a $\frac1n$ fraction of $B_n$**, any measure computable in time $2^{O(n)}$ and any family of substitutions enumerable in time $2^{O(n)}$, gate elimination "cannot prove lower bounds better than $O(n)$"; "the measures considered in this work are not known to be effective" (r2: M6, the hypothesis on the class of predicates restored). PRFs needed: subexponentially strong one-way functions (GHKK, as recorded) | not recorded. **To be sourced** (Section 5 item 1) (r2: m15). CDJ arXiv 2602.17942 p. 23:6: the relativization, natural proofs and algebrization barriers "are not known to apply to gate elimination" (R-02 N20 row; **search record, open at the end**) |
| 4a | Nechiporuk, formulas | formulas of fan-in $c$, any gates; leaves | Bogdanov Thm 1 item 1: small-bias generators need fan-in-$c$ formulas of size $\Omega(n^2/2^c\log n)$, which "matches" Nečiporuk's bound (R-02 item 6; **search record, open at the end**; r2: M3). HR Thm 3 (p. 383): some $f\in\mathsf P$ has $L_k(f)=\Omega(n^2/(k\log n))$ for formulas whose gates are arbitrary of fan-in at most $k$ (K-05-PA 2.4, sourced). Nečiporuk 1966 itself: **to be sourced** | By bound (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** Bogdanov Thm 1 item 1, $\Omega(n^2/2^c\log n)$: Bogdanov pp. 22:3, 22:11: in the regime of item 1 a small-biased $F$ has fan-in-two formula size $O((n\log n)^2)$ (leaves); "We view this as a barrier to proving super-quadratic lower bounds for general formulas"; the barrier is $\oplus$-natural, "not quasipolynomial-size-natural"; unconditional (R-02 item 7; **search record, open at the end**). **(ii)** HR Thm 3, $\Omega(n^2/(k\log n))$: where it ends: not recorded (0.1); to be read: Hrubeš, Rao beyond Thm 3 (K-05-PA 2.4 reads Thms 1, 3 and Prop. 7). **(iii)** Nečiporuk's bound itself (column 4: to be sourced): to be sourced: Nečiporuk 1966, or Wegener 1987 (Section 5 item 2) (r7: F1: the sentence joining the bounds, and OPS19's threshold, said of no bound of column 4, dropped; OPS19 stays in the table of 1.2) | HR Thm 3 states the bound $\Omega(n^2/(k\log n))$ for formulas whose gates are arbitrary of fan-in at most $k$, each gate its own function (r3: B4), in leaves; in HR's model "every gate has fan-in $k$ and computes an arbitrary function of its inputs" (K-05-PA 2.4; K-05 4.2; Pich p. 8 calls it a localization, K-05-PA 2.1). With $k=n^{\beta}$: $\Omega(n^{2-\beta}/\log n)$ (arithmetic, derived); against $k=2$ the bound is smaller by a factor of $k/2$ (arithmetic from the bound, derived) (r5: D4, the class word "survives" dropped; r6: E5, the comparison marked derived) | All from R-02 item 6 and its N20 row "Nechiporuk" (**search record, open at the end**; r2: M3). "Natural in the sense of [RR97]", not seemingly black-box natural, said of "Nechiporuk's quadratic bound for $B_2$ (full binary basis) formulas" (FLY p. 20; R-02 item 6, l. 461) (r6: item 2, the bound of which the file says it). Bogdanov p. 22:3: Theorem 1 item 1 "matches" Nečiporuk's bound and rests on "a single natural property, namely small bias". Ball and others p. 86:4 fn. 3: "the natural property used in Nečiporuk's method"; R-02's reading: the footnote, attached to a DRE bound, does not say for which model (formulas, branching programs or DRE) the property is meant (r2: m7). CKKSZ: a natural property for complete-basis formulas of size $n^d$, $d<2$, by compression; for this class the source names no lower-bound proof, Nečiporuk's or other (R-02 item 6 and N20 row; r2: m7). PRFs: no black-box natural property against $B_2$-formulas of size $n^{1+\varepsilon}$ if $\mathsf{NC}^1$ PRFs exist (FLY p. 20, R-02 item 7) | not recorded. **To be sourced** (Section 5 item 1) |
| 4b | Nechiporuk, branching programs | branching programs, nodes (CKKSZ p. 12, as R-02 item 6 records it; **search record, open at the end**) or length (AK10) | for width-5 branching programs "it appears that nothing better than $\Omega(n^2/\log n)$ is known" (r2: m11), credited Nečiporuk 1966, Razborov 1991 (AK10 p. 32; M-01 Section 5 table, basis and uniformity not stated) | **(i)** AK10's report for width-5 branching programs, $\Omega(n^2/\log n)$: "it appears that nothing better than $\Omega(n^2/\log n)$ is known" (AK10 p. 32; M-01 Section 5 table). Said of Nečiporuk's bound for branching programs, width not stated: breaking "the Nečiporuk $\Omega(n^2)$ barrier for branching programs" is named as the next step for $h=4$ (Cook, McKenzie, Wehr, Braverman, Santhanam on tree evaluation, conclusion p. A:41, as M-07 records) (r2: m11) (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4; "quadratic, as AK10 report the state of knowledge" and OPS19's threshold, said of no bound of column 4, dropped; OPS19 stays in the table of 1.2) | not recorded. **To be sourced**: a statement of Nečiporuk's branching-program bound with oracle nodes of fan-in $n^{\beta}$; none is quoted in the row's cells (r2: m15; r4: item 6) | From R-02 item 6 (N20 row "Branching programs") and item 7 (**search record, open at the end**; r2: M3). CKKSZ p. 4, Thm 3.6, p. 46: compression of branching programs of size $n^d$, $d<2$, gives a $\mathcal C$-useful natural property; the source names Nečiporuk 1966 among the proofs it compresses. LSTU p. 6: the barrier "does not seem to address" the missing super-quadratic bound; "It is conceivable that there are PRFs precisely at these thresholds" | not recorded. **To be sourced** (Section 5 item 1) |
| 5 | Khrapchenko | De Morgan formulas, leaves | $m^2\le L(\oplus_m)\le\frac98m^2$, recalled in Tal's proof of Lemma 7.1 "by Fact 4.1 and Khrapchenko" (K-03a 1.1, row Ta-1, p. 12); used in K-05 Lemma P (proved). $L(\oplus_m)=m^2$ credited to Khrapchenko 1972 (K-03a 1.3, GM rev. 11 p. 8, "as the paper reports; not sourced here"). $L(f)\ge\mathrm{Khr}(f)$ for non-constant $f$ (FMT Thm 7.10, p. 32, in K-03b Section 1.3: "as the paper reports; not sourced here"; r2: m2). Khrapchenko 1972 itself: **to be sourced** | By bound (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** $m^2\le L(\oplus_m)\le\frac98m^2$ (K-03a Ta-1, p. 12): the quoted statement itself gives the upper end, $\frac98m^2$. **(ii)** $L(\oplus_m)=m^2$, credited to Khrapchenko 1972 (K-03a 1.3, GM rev. 11 p. 8, "as the paper reports; not sourced here"): the quoted statement is an equality; it gives the upper end, $m^2$. **(iii)** FMT Thm 7.10, $L(f)\ge\mathrm{Khr}(f)$ ("as the paper reports; not sourced here"): of Khrapchenko's method and measure: "Khrapchenko's method cannot give larger than quadratic lower bounds" (GTT p. 35:2); at most $C_0(f)C_1(f)$ (Schürfeld, as LLS p. 11 report); at most $s_0(f)s_1(f)$ (LLS Sect. 6.1) (K-05-PA 5.1 item 6); convex measures, "including the measure used by Khrapchenko", give no superquadratic bound (GHKK TR16-119 p. 12, R-02 item 6; **search record, open at the end**; r2: M3). **(iv)** Khrapchenko 1972 itself (column 4: to be sourced): to be sourced: Khrapchenko 1972, or Wegener 1987 (Section 5 item 2) | Lemma L2 below (derived): $\oplus_n$ has a formula with $\oplus$-gates of fan-in between 2 and $m$ and $n$ leaves, for every $m\ge2$, under (u) and (a); Section 2, consequence (i). With $m=\lfloor n^{\beta}\rfloor$ this holds for every $\beta>0$ once $n\ge2^{1/\beta}$ (then $m\ge2$) (r2: m1; r5: D4, the class word "does not survive" dropped from the cell) | All from R-02 item 6 (**search record, open at the end**; r2: M3). No source names it, after the search of R-02 item 6 (Khrapchenko row). Covered only by blanket statements: RR pp. 2, 6, 7; Bogdanov p. 22:2 (scout's reading of their scope, R-02). Bearing on its measure (r2: m20): RR Thm 5.1, p. 20: any property based on a formal complexity measure satisfies largeness, nothing on constructivity; Blum (arXiv 1708.03486 v3, pp. 4 to 5) disputes that inference; GHKK p. 12: the drag-along principle. Whether Khrapchenko's measure is a formal complexity measure in RR's sense: not recorded; **to be sourced** (Section 5 item 11). PRFs: no black-box natural property against $U_2$-formulas of size $n^{2+\varepsilon}$, every $\varepsilon>0$, if $\mathsf{NC}^1$ PRFs exist (FLY p. 20, R-02 item 7). (r6: item 2: run 2's sentence placing this barrier against the row's reach dropped; that is the work of the reading columns.) Whether Khrapchenko's method is black-box natural in FLY's sense: not recorded; **to be sourced** (Section 5 item 11) (r2: m20) | not recorded. **To be sourced** (Section 5 item 1) |
| 6 | Shrinkage (random restrictions; Andreev's function) | De Morgan formulas ($U_2$), leaves | $L(A)=\Omega(n^3/((\log n)^{7/2}(\log\log n)^3))$ (Håstad Thm 8.1, row Hå-1 of K-03a); $\Omega(n^3/(\log^2n\log\log n))$ (Tal Thm 7.2, row Ta-2 of K-03a) | By bound (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** Håstad Thm 8.1, $L(A)=\Omega(n^3/((\log n)^{7/2}(\log\log n)^3))$: Håstad p. 16: "there are formulas for $A$ of size $O(n^3(\log n)^{-1})$, 'and hence our bounds are close to optimal'" (K-03a, row S-Hå1, l. 201: a claim of the source with no proof; "None is sourced as a theorem here"). **(ii)** Tal Thm 7.2, $\Omega(n^3/(\log^2n\log\log n))$: Tal's abstract and p. 2: the bound of Ta-2 "is tight (for the function $A$) up to the $\log\log n$ factor" (K-03a, row S-Ta1, l. 202, with K-03a's mark: "no upper bound on $L(A)$ in Sects. 1, 7, 8; a text search of Sects. 2 to 6 for 'upper bound' and 'Andreev' found none"). The proof of Ta-2 applies Tal Lemma 7.1 to $A_h=h\circ\oplus_m$ (K-03a Ta-2), and Lemma 7.1 is two-sided, $L(h\circ\oplus_m)=\Theta(L(h)m^2)$ (K-03a Ta-1) (r7: F1: "cubic.", FMT Remark 8.6, which is said of FMT's methods and not of these bounds (K-05-PA 5.1 item 7), and OPS19's threshold dropped; FMT Remark 8.6 stays in "Recorded, no row", OPS19 in the table of 1.2) | CHOPRS Thm 48 (2): $\mathsf{Andreev}_N\notin\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for $0<\beta<\varepsilon<1$, proof given (M-06 Section 3); the bound with oracle gates, $N^{3-\varepsilon}$, is below the bounds of column 4, which are cubic up to polylogarithmic factors (comparison, derived; r6: E5). The meaning of the class is "not stated in the source"; the scout's reading: a top $\mathsf{GapAND}$ of fan-in $O(N)$ over formulas of size $s$ containing oracle gates of fan-in $N^{\beta}$ (M-06 1.3, p. 25:32). The class names one oracle $\mathcal O$, and the proof fixes it: "The oracle $\mathcal O$ is fixed and does not depend on $w$" (K-05-PA 2.2, p. 25:33). M-06 1.2 records the prose of p. 25:8: the arguments of items A3 to E3 handle oracles of small fan-in "regardless of the function computed by these oracles". That sentence does not say whether two gates of one fan-in in one formula may compute different functions, and it is not the statement of Thm 48 (2) (r6: E4, restored word for word from `882d789`; D3$^{\mathcal O}$ is Thm 48 (2), M-06 Section 3; its last clause is not restored, since it rests on a reading that moved to the draft). The bound with a function of its own at each oracle gate: not recorded (0.1); to be read: the proof, p. 25:33 (r3: B4; r4: C4; r5: D4, the class word "survives" and the treatments of the moved rules dropped). Size charge of an oracle gate: not stated in the source (M-06 Section 6). A variant: Thm 50 (M-06 Section 4): there is $L\in\mathsf E$ with $L\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for all constants $\varepsilon>0$, but $L\in\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$; "this lower bound does not localize in the sense of Theorem 48" (p. 25:34). For Thm 50: "No construction is printed, and how oracle gates count in the size is not stated" (K-05-PA 2.2) (r5: D4, D5) | All from R-02 items 6 and 7 and the N20 row "shrinkage" (**search record, open at the end**; r2: M3). Natural, as the files say it of these bounds (r6: item 2): RR Section 3.4 ("$AC^0$-natural", pp. 12 to 13), of "Shrinkage bounds for Andreev's function" (R-02 item 6, l. 450); AK10 p. 14:32, "These are natural proofs", of "Håstad's nearly cubic formula bound" (l. 451), where the notion AK10 define on that page is QuasiP-natural: density at least $|F_n|/2^{\epsilon n}$, decided in time $2^{n^c}$ (R-02 item 7); whether the sentence means that notion or RR's: not recorded (0.1); to be read: AK10 Section 8 in full (r7: F6); FLY p. 20 (sense of RR; not, it seems, black-box), of the "Cubic bounds for $U_2$ (De Morgan) formulas [And87; IN93; PZ93; Hås98; Tal14]" (l. 455); CIKK p. 10:6; CKKSZ (compression, $d<2.5$); BR p. 39, in their own notion (smallness at density one half, constructivity by oracle circuits of size $2^{O(k)}$): AND/OR formulas of size $k^{3-\varepsilon}$, for any $\varepsilon>0$ and sufficiently large $k$, are not $(2^{O(k)},\frac12)$-pseudorandom, unconditional (r2: hunt, M6: the quantifiers and the notion restored). PRFs: no black-box natural property against $U_2$-formulas of size $n^{2+\varepsilon}$ if $\mathsf{NC}^1$ PRFs exist (FLY p. 20); GK, ECCC original p. 17, a natural-proofs limit for PRFs computable by De Morgan formulas of size $O(n^{3-o(1)})$, not found in revision 1 or in the APPROX-RANDOM text (R-02 item 7; r2: hunt, M6: the version mark restored); above cubic size **no source found** (R-02 item 7: "For Razborov-Rudich naturalness ... no source found that states a threshold exponent under a cryptographic assumption") | not recorded. **To be sourced** (Section 5 item 1) |
| 7 | Karchmer, Wigderson | fan-in-2 circuits, depth; communication | $d(f)=C(R_f)$ and $d_m(f)=C(R^m_f)$ (KRW Thms 2.2, 2.3, cited from Karchmer, Wigderson; K-02 1.3, 1.4). Karchmer, Wigderson 1990 itself: **to be sourced** (issue K-01 open). A non-monotone depth bound from the cells: $D\ge\log L$ (K-05 Lemma D, proved) with row 6 gives $D\ge(3-o(1))\log n$ for Andreev's function (arithmetic, derived) (r4: item 6) | By bound (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** $d(f)=C(R_f)$ and $d_m(f)=C(R^m_f)$ (KRW Thms 2.2, 2.3; K-02 1.3, 1.4): where depth bounds proved through $C(R_f)$ end: not recorded (0.1); to be read: Karchmer, Wigderson 1990 (issue K-01). K-02 records the KRW conjecture, open, which would give super-logarithmic depth for a function of $\mathsf P$. **(ii)** $D\ge(3-o(1))\log n$ for Andreev's function (column 4; derived from K-05 Lemma D with row 6): where it ends: not recorded (0.1); to be read: an upper bound on the depth of Andreev's function (r7: F1: the sentences on the row's cells, which spoke for the row, dropped) | Not recorded for the method, in the sense of 0.1 (r2: M5; r5: D4, the note's own "not determined" replaced). K-05 Corollary M (proved) limits a depth bound $\mu$ that is robust with parameters $(\ell,w,q,a)$ (K-05 4.1, Definition R): with $\ell(n)=\lfloor\log n\rfloor$, $w(n)=c\log\log n$, $q=a=\infty$, such a $\mu$ certifies $H(t)$ for no $t$ with $t(m)/\log m\to\infty$. The row's cells quote no statement that a bound proved through the Karchmer-Wigderson relation is robust in that sense (r4: item 6). K-05 4.2: "No source found that states a depth lower bound for the model of 1.1 as valid in the sense of Definition R". **To be shown**: that every bound $C(R_f)\ge t$ proved by the method gives $D^{q,a}_{h,w}(f)\ge t$ for every $h$ on at most $\ell(n)$ bits; or a statement of the Karchmer-Wigderson relation for circuits with oracle gates (to be sourced). Monotone: the bound for ST-CONN extends to monotone oracles of bounded fan-in (Yao, as CHOPRS p. 25:9 report; M-06 Section 3; Yao not opened) | From R-02 item 6, row "Karchmer, Wigderson" (**search record, open at the end**; r2: M3). No statement for a proved bound, after the search recorded there. On the KRW route: "does not seem to fall into the framework" (largeness) (GMWW p. 115; IMS p. 2; MS p. 38:2); EIRS p. 4: "such a property might be implicit in our proofs" | not recorded. **To be sourced** (Section 5 items 1, 6) |
| 8a | Valiant's depth reduction | fan-in-2 circuits of size $cn$, depth $c\log n$; reduced to depth 3, unbounded fan-in | a reduction, not a bound: for every $c\ge1$ and $\varepsilon>0$ there is $\delta>0$ such that every circuit of size $cn$ and depth $c\log n$ is an $\mathrm{OR}_{2^{\delta n/\log\log n}}\circ\mathrm{AND}\circ\mathrm{OR}_{n^{\varepsilon}}$ circuit (GKW Thm 2.1, credited [Val77, Cal08, Vio09]; basis and fan-in of the input circuit: GKW Section 2, not read; M-08-PA 2.6) (r2: hunt, M6: the quantifiers restored). Vi09 Thm 25 (p. 33, text only), credited [Val77, Val83]: depth 3, size $2^{c'n/\log\log n}$, $c'$ depending only on $c$; size is the number of edges (p. 32); Vi09 is "unaware of a source where the proof of the result appears in full" (M-08-PA 3.1a; r2: m12). Valiant 1977 not opened | By bound (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** GKW Thm 2.1, a reduction: where it ends: not recorded (0.1); to be read: GKW Section 2 and Calabro 2008. **(ii)** Vi09 Thm 25, a reduction: where it ends: not recorded (0.1); to be read: Valiant 1977 (no open copy; for the owner) (r7: F1: the depth-3 bounds, said of the use of the reduction and of no bound of column 4, dropped; they stay in "Recorded, no row", row 8a) | not recorded for the reduction. **To be sourced**: Valiant 1977 (no open copy; for the owner), Calabro 2008, GKW Section 2 (r2: m15). Nearest: HR Prop. 7 (p. 388): if $f$ has a fan-in-2 circuit of linear size and logarithmic depth, then for every $\varepsilon>0$, $C_{n^{\varepsilon}}(f)<O(n\log(1/\varepsilon)/\log\log n)$ (K-05-PA 2.4, sourced) | not recorded. **To be sourced**: the same sources (r2: m15) | not recorded. **To be sourced**: the same sources (r2: m15) |
| 8b | Depth reduction, log depth to constant depth (folklore) | fan-in-2 circuits of depth $O(\log n)$ to depth-$d$ $\mathsf{AC}^0$, gates | depth-$d$ circuits of size $2^{n^{O(1/(d-1))}}$ (OS18 Lemma 14, credited "Folklore"; M-08-PA 2.1: "No proof is given" (r2: m12); IMP11 p. 15; M-08-PA 2.1, 2.3, sourced) | **(i)** The folklore simulation, depth-$d$ circuits of size $2^{n^{O(1/(d-1))}}$ (OS18 Lemma 14; IMP11 p. 15): where it ends: not recorded (0.1); to be read: OS18 Lemma 14 and IMP11 p. 15; and whether the simulation of polynomial-size formulas that FPS §3.1 calls "tight" (M-08-PA 2.4c) is this simulation (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4; "used with row 11", the seed S-D (b) and GW13 Cor. A.2, said of no bound of column 4, dropped; GW13 stays in "Recorded, no row") | not recorded. **To be sourced**: whether OS18 or IMP11 state the folklore simulation with oracle gates (r2: m15) | For the reduction, with pseudo-random functions: LSTU p. 3 (**unrefereed**): "a standard simulation of $\mathsf{NC}_1$ by depth-$d$ circuits, which implies that $\mathsf{NC}_1$-PRFs of depth $c\log n$ can also be computed by depth-$d$ circuits of size $2^{n^{c/(d-1)}}$"; "No proof, number or citation is given for the simulation"; model: "$\mathsf{AC}_0$" circuits, unbounded fan-in AND and OR gates with NOT gates; fan-in of the $\mathsf{NC}_1$ circuits and the size measure: not stated on p. 3 (M-08-PA 2.5, ll. 312 to 316) (r7: F4). Any other statement on natural proofs for the reduction: not recorded, in the sense of 0.1; to be read: OS18, IMP11 (r6: E9; r7: the pointer to Section 5 item 12 dropped). LSTU's other statements (p. 3, abstract; M-08-PA 3.3) are quoted at row 11 (r6: item 2; r3: hunt, A2; r7: F4, "whose bounds they concern" dropped) | not recorded. **To be sourced**: OS18, IMP11, Section 5 item 1 (r2: m15) |
| 9 | Hopcroft, Paul, Valiant | multitape machines, time against space | recorded in M-03: the block-respecting construction, as Lipton, Williams use it (r4: item 6, "only" dropped); their footnote 1 says it is not needed (M-03, Lemma proof pp. 7 to 8). The theorem itself: **to be sourced**: Hopcroft, Paul, Valiant 1977 (Section 5 item 3) | **(i)** The theorem of Hopcroft, Paul, Valiant (column 4: to be sourced): **to be sourced**: Hopcroft, Paul, Valiant 1977, what limits the theorem (Section 5 item 3) (r6: E9) (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4) | **to be sourced**: Hopcroft, Paul, Valiant 1977, any statement with oracle gates (Section 5 item 3) (r6: E9) | **to be sourced**: Hopcroft, Paul, Valiant 1977 (Section 5 item 3) (r6: E9) | **to be sourced**: Hopcroft, Paul, Valiant 1977, whether the theorem relativizes (Section 5 item 3) (r6: E9) |
| 10 | Impagliazzo, Paturi, Saks | threshold circuits, real weights, depth $d$, edges (wires) | parity needs $(n/11)^{1+1/(\nu_d-1)}$ edges, $\nu_d\in\Theta((1+\sqrt2)^d)$ (IPS Cor. 4, p. 703; M-02 Section 4, sourced; the scout's doubt on the constant 11 for unlayered circuits stands; that the exponent is $\Theta((1+\sqrt2)^{-d})$ is the scout's reading, M-02 Section 4). Gates: $(n/2)^{1/(2(d-1))}$ (Cor. 3, generalized monotone gates). Chen, Tell fn. 3, p. 1, report better bounds at depth 2 and at depth 3 with a top majority gate [KW16, not read] (M-02 Section 5) | By bound (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** IPS Cor. 4, $(n/11)^{1+1/(\nu_d-1)}$ edges for parity: the method reaches $\theta=1+\sqrt2$ (IPS pp. 694, 703; M-02 Section 4). The upper bound for parity: the Paturi, Saks construction gives $\theta=(1+\sqrt5)/2$ (IPS p. 694); parity has depth-$d$ $\mathsf{TC}^0$ circuits with $n^{1+O(\phi^{-d})}$ wires (Chen, Tell p. 4, citing Paturi, Saks, not read; M-02 Section 1B). IPS Section 7, p. 706, as M-02 Section 4 paraphrases it (no quotation there): a positive answer to their Problem 1 with $r=1$ would give $\Omega(n^2)$ edges at depth 2 and $\theta=(1+\sqrt5)/2$, matching the upper bound (r3: B8). The exponents $1/(\nu_d-1)$ and $\phi^{-d}$ differ by a factor that grows with $d$: 2.3 at $d=4$, 27 at $d=10$ (computed: `checks/R-01_lemmas.py`, part D). **(ii)** IPS Cor. 3, $(n/2)^{1/(2(d-1))}$ gates: where it ends: not recorded (0.1); to be read: IPS p. 698 (M-02 Section 4). **(iii)** The bounds at depth 2 and at depth 3 that Chen, Tell fn. 3 report [KW16, not read]: where they end: not recorded (0.1); to be read: KW16 (M-02 Section 5) (r7: F1: "The row's cells name no reason why it stops there", which spoke for the row, and the magnification threshold, said of no bound of column 4, dropped; the threshold stays in "Recorded, no row") | CHOPRS p. 25:10: "it cannot be extended to circuits containing a certain number of oracles of fan-in $n^{\varepsilon}$, for a large enough depth $d$ that depends on $\varepsilon$", since parity has $\mathsf{TC}^0$ circuits of $O(n)$ wires with $\le n^{1-\varepsilon}$ oracle gates of fan-in $\le n^{\varepsilon}$ at depth $O(1/\varepsilon)$ (CHOPRS p. 25:10; M-06 Section 4). Convention: wires; depth charge not stated on the page. The functions of the oracle gates are not given at this place (r4: item 7); to be read: CHOPRS's [3], [14] (r5: D4, the class word "does not survive" and the treatments of the moved rules dropped) | From R-02 items 5, 6, 7 and the N20 row "Threshold circuits" (**search record, open at the end**; r2: M3). AK10 p. 14:32: "These are natural proofs", said of Håstad's nearly cubic formula bound with the Impagliazzo, Paturi, Saks bound (R-02 item 6, l. 451; N20 row, l. 776) (also M-01 Section 4) (r6: item 2, the bounds of which the file says it). The notion AK10 define on that page is QuasiP-natural: density at least $|F_n|/2^{\epsilon n}$, decided in time $2^{n^c}$ (R-02 item 7). Whether the sentence means that notion or RR's: not recorded (my reading; r2: hunt, M5); to be read: AK10 Section 8 in full (r6: item 3; r7: F2, the pointer to Section 5 item 11, which names other methods, dropped). FLY p. 20: the restriction lemma of their Lemma 8.3 is black-box natural against $\mathsf{TC}^0$ with $n^{1+\Omega(c^{-d})}$ wires; they do not name IPS there (scout's remark, R-02 N20 row; r2: m8). PRFs: no black-box natural property against depth-$d$ $\mathsf{TC}^0$ with $n^{1+O(\phi^{-d})}$ wires, $\phi=(1+\sqrt5)/2$, if $\mathsf{TC}^0$ PRFs exist (FLY p. 20 and Thm 1.1). Whether IPS's method is black-box natural: not recorded; **to be sourced** (Section 5 item 11) (r2: m8) | not recorded. **To be sourced** (Section 5 item 1) |
| 11 | Switching lemma | $\mathsf{AC}^0$: unbounded fan-in $\wedge,\vee$, negations at the inputs, depth $k$, gates | no depth-$k$ parity circuit of size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$ for $n>n_0^k$ (Håstad 1986 Thm 1, KTH copy; thesis Thm 5.1; M-08-PA 4.1, sourced). Later, for other explicit functions: $2^{\Omega((n\log n)^{1/(d-1)})}$ (CLMZ26, LZ26, **unrefereed**; M-08-PA 4.1) | By bound (r7: F1; ruling 1 item 2: a list, one entry for each bound of column 4). **(i)** Håstad 1986 Thm 1, parity: parity has depth-$k$ circuits of size $n2^{n^{1/(k-1)}}$ (Hå86 Remark 6; M-08-PA 4.1); LSTU p. 3: the Switching Lemma gives $2^{\Omega(n^{1/(d-1)})}$ for parity, "tight for Parity" (M-08-PA 4.1, l. 613; **unrefereed**). The exponent $1/(k-1)$ of $n$ is the same in Thm 1 and in Remark 6; the constant in the exponent is $(1/10)^{k/(k-1)}$ below and 1 above (comparison of the two quoted bounds, derived; r2: hunt, M4). **(ii)** CLMZ26, LZ26, $2^{\Omega((n\log n)^{1/(d-1)})}$ (**unrefereed**): M-08-PA 4.1 (l. 621) records LZ26 Thm 1.3, upper bounds for the inverse trace $I_N$: $\mathrm{size}_{4h+1}(I_N)\le2^{O_h(\min\{N,N^{1/h}\log N\})}$ for every fixed $h\ge1$ (unrefereed). Whether that $I_N$ is a function of the lower bound (CLMZ26 Thm 1.2, inverse trace, l. 617; LZ26 Thm 1.1, the padded inverse-trace family, l. 620) at the same input length: not recorded (0.1); for the other functions of the lower bound: not recorded (0.1); to be read: CLMZ26, LZ26 (issue R-06) | Lemma L2 (ii) below (derived), for every $\beta>0$ and $n\ge2^{1/\beta}$, so that $m=\lfloor n^{\beta}\rfloor\ge2$ as L2 requires: parity has a formula of $\oplus$-gates of fan-in between 2 and $m$ with fewer than $n$ gates, at depth $\lceil\log_mn\rceil$, about $1/\beta$; its total oracle fan-in is at least $n$, not bounded. Cost convention: in unbounded fan-in depth an AND of any fan-in is one level and one gate, so (u) and (a) agree here (Section 2, consequence (ii)) (r2: m9; r5: D4, the class word "does not survive" dropped; r6: E7). For a fixed depth $k$ below $\lceil\log_mn\rceil$, L2 (ii) says nothing (r3: B5). With a bound on total oracle fan-in, CHOPRS Prop. 51 (E3$^{\mathcal O}$) states: $\mathsf{Parity}\notin(\mathsf{AC}^0)^{\mathcal O}[\mathrm{poly}(n)]$ "if the total number of input wires in the circuit feeding the $\mathcal O$-gates is $n/(\log n)^{\omega(1)}$" (CHOPRS Prop. 51, M-06 Section 3). No detailed proof: "The second item easily follows by simulating oracle circuits via interactive compression games"; the bound "follows immediately from the main result from Reference [10]" (pp. 25:34 to 25:35) (r2: m3). Whether Håstad's switching-lemma proof itself localizes: not recorded; **to be sourced**: a statement of a switching lemma for circuits with oracle gates (Section 5 item 1) | From R-02 item 6 and the N20 row "Unbounded fan-in" (**search record, open at the end**; r2: M3). $\mathsf{AC}^0$-natural, as the files say it: RR pp. 7 to 8, of the "bounds of Furst, Saxe, Sipser, Yao, Håstad thesis"; LSTU pp. 10 to 11, of "the switching-lemma proof for parity" (R-02 N20 row, l. 777). For the bound of CLMZ26, LZ26: not recorded, in the sense of 0.1; to be read: their method (issue R-06) (r6: item 2, the bounds of which the files say it). FLY p. 18: the switching lemma implies PRF distinguishers "much more efficient than the requirements of natural proofs" (r2: m10). RR Thm 4.3: no $\mathsf{AC}^0$-natural proof against $\mathsf{AC}^0[2]$, unconditional (R-02 Section 2). PRFs: LSTU (**unrefereed**): no $\mathsf{AC}^0$-natural proof can prove a lower bound greater than $2^{n^{7/(d-5)}}$ against depth-$d$ circuits, unconditional, stated for $d\ge7$ in their Corollary 31 (r2: m10); conditional on $\mathsf{NC}^1$-computable PRFs, there is a constant $c$ such that no natural proof can prove depth-$d$ bounds above $2^{n^{c/(d-1)}}$ (p. 3); the abstract: "under a suitable cryptographic assumption, natural proofs cannot prove a significantly better lower bound, such as of $2^{n^{c/d}}$ for some large constant $c$" (M-08-PA 3.3; r3: A2) | not recorded. **To be sourced** (Section 5 item 1) |

### 1.2 Rule 4 for the bounds of the table

Problem; model, basis; size measure; depth; uniformity. "n.s." means "not stated in the
source" as the file has it. "n.g." means "not given in the quoted file at that place";
the source was not checked for it (r2: m14). Run 1's heading claimed "every bound"; it
omitted many (r2: m14). This section claims no completeness (r3: B1; ruling item 4). The
rows below are those that runs 1 and 2 carried. Bounds that the cells of 1.1 cite and
that have no row here, as far as one more reading of the cells of 1.1 found them, are
listed after the table as **recorded, no row**, with file and place; the list may miss
some (r4: item 6).
The permitted files record further bounds that the table does not cite; they are not
listed. The rows for Bogdanov, FLY, GK and BR take their fields from R-02 items 6 and 7
(**search record, open at the end**).

| Row | Bound | Problem | Model, basis | Size measure | Depth | Uniformity |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | K-05 Lemma F | some $h$ on $r$ bits | De Morgan formulas, $\wedge,\vee$ fan-in 2, literals at leaves (K-05 1.1) | leaves | none | non-uniform |
| 1 | K-05 Lemma R0 | most $f$ on $n$ bits | fan-in-2 $\wedge,\vee$ with $h$-gates of fan-in $\le\ell(n)$ (K-05 1.1, Definition R) | none | weighted depth, charge $w$ | non-uniform |
| 1 | Lemma L1 (derived) | at least half of the functions on $n$ bits (r7: F5) | the 16 binary functions and oracle gates of fan-in $\le\ell$ | gates (u); cost (a) | none | non-uniform |
| 2a | MW17 p. 8:3 | a diagonal language in time $t$ | circuits; basis n.s. at this place | n.s. at this place | n.s. | LOGTIME-uniform |
| 2a | Santhanam, Williams (as MW17 report) | a language of $\mathsf P$ | circuits; basis n.g. | size $O(n)$, unit n.g. | n.g. | P-uniform |
| 2a | MW17 Thm 19 (oracle) | every language of $\mathsf{TIME}[n^k]^B$ | $B$-oracle circuits | size $O(n)$, unit n.g. | n.g. | constructible in $\mathsf{LOGSPACE}^B$ |
| 2b | Kannan (lecture notes) | a language in $\Sigma^p_2$ | circuits | gates (exposition) | none | non-uniform circuits |
| 2c | Williams, Thms 1.2, 7.3 (TR07-036 numbering) | SAT | RAMs, space $n^{o(1)}$ | time | n.a. | uniform |
| 3 | Li, Yang Thm 1.1 | affine dispersers for sublinear dimension, explicit (constructions cited by Li, Yang, not read) | circuits over $B_2$ | gates | unrestricted | non-uniform |
| 4a | HR Thm 3 | some $f\in\mathsf P$ | formulas whose gates are arbitrary functions of fan-in $\le k$ | leaves | none | non-uniform (n.s.) |
| 4a | Bogdanov Thm 1 item 1 | small-bias generators $SB_{n,2^{-15n}}$ | formulas with any gates of fan-in $c$ | leaves (p. 22:4) | none | formulas: n.s.; generator "strongly explicit" (p. 22:4) |
| 4a | Bogdanov's $F$ (p. 22:3, Thm 6) | a $(2^k,\varepsilon)$-biased $F$ | fan-in-two formulas; De Morgan formulas | leaves | none | n.s. |
| 4a, 4b, 6 | OPS19 thresholds (A.1 of CHOPRS, "(Informal)") | $\mathsf{MKtP}[2^{\beta n}]$, every small enough $\beta>0$ | $B_2$-formulas; branching programs; $U_2$-formulas | $N^{2+\varepsilon}$, $N^{2+\varepsilon}$, $N^{3+\varepsilon}$; unit n.g. in M-06 Table 2B | none | n.g. |
| 4a | FLY threshold | PRFs | $B_2$-formulas | leaves (FLY p. 25) | none | non-uniform unless said (FLY p. 5) |
| 4b | AK10 p. 32 | "any problem in $\mathsf{NP}$" | width-5 branching programs | length | n.s. | n.s. |
| 5 | Khrapchenko (as recalled) | $\oplus_m$ | De Morgan formulas | leaves | none | n.a. (one function per $m$) |
| 5, 6 | FLY threshold | PRFs | $U_2$-formulas | leaves (FLY p. 25) | none | non-uniform unless said |
| 6 | Håstad, Tal | Andreev's function $A$ on $2n$ inputs | De Morgan formulas (K-03a: binary tree, literals at leaves, AND, OR) | leaves | none | as K-03a records it (for Ta-1: "not applicable") |
| 6 | CHOPRS Thm 48 (2) | $\mathsf{Andreev}_N$ | $\mathsf{GapAND}_{O(N)}$ over formulas with oracle gates of fan-in $N^{\beta}$ | formula size $N^{3-\varepsilon}$; oracle charge not stated in the source (M-06 Section 6) | top GapAND | n.g. |
| 6 | CHOPRS Thm 48 (1) (Section 3) | $\mathsf{MCSP}[2^{\sqrt n}]$ | $\mathsf{GapAND}_{O(N)}$ over formulas with oracle gates of fan-in $N^{o(1)}$ (scout's reading of the subscript) | $N^2$ | top GapAND of fan-in $O(N)$ | n.g. |
| 6 | GK (ECCC original p. 17) | PRFs | De Morgan formulas, fan-in two | leaves (original p. 8) | none | n.s. |
| 6 | BR p. 39 | function families | AND/OR formulas | n.s. in the passage | none | n.s.; constructivity by circuits (scout's reading) |
| 7 | KRW Thms 2.2, 2.3; K-05 Lemma D | any $f$ (theorem); $T_N$ and $h^{\diamond k}$ (K-04, K-05) | fan-in-2 $\wedge,\vee$, negations at inputs (K-02: scout's reading of KRW's model) | none | depth | non-uniform |
| 8a | GKW Thm 2.1 | every function with such circuits | input: circuits of size $cn$, depth $c\log n$, basis and fan-in n.s. (GKW Section 2 not read); output: depth 3, unbounded fan-in | input: n.s.; output: as in the OR/AND fan-ins | $c\log n$ to 3 | n.s. |
| 8a | Vi09 Thm 25 | every function with such circuits | input fan-in 2; output unbounded fan-in $\wedge,\vee$ with inputs $x_i,\bar x_i$ | edges (p. 32) (r2: m12) | $c\log n$ to 3 | n.s. |
| 8b | OS18 Lemma 14 | every function with such circuits | fan-in-2 circuits, basis n.s.; output $\mathsf{AC}^0$ | gates | $O(\log n)$ to $d$ | n.s. |
| 8b, 11 | LSTU p. 3, Cor. 31 | PRFs; natural proofs | depth-$d$ circuits | n.g. | $d$ ($d\ge7$ for Cor. 31) | n.g. |
| 10 | IPS Cor. 4 | parity | threshold gates with real weights, unbounded fan-in | edges | $d\ge2$ | non-uniform |
| 10 | IPS Cor. 3 | parity | generalized monotone (unate) gates | gates | $d$ | non-uniform |
| 10 | CHOPRS p. 25:10 | parity | $\mathsf{TC}^0$ with oracle gates of fan-in $\le n^{\varepsilon}$ | wires; depth charge not stated on the page | $O(1/\varepsilon)$ | n.g. |
| 10 | FLY threshold | PRFs | depth-$d$ $\mathsf{TC}^0$ | wires | $d$ | non-uniform unless said |
| 11 | Håstad 1986 Thm 1 | parity | unbounded fan-in $\wedge,\vee$, negations at the inputs | $\wedge,\vee$ gates | $k$ | non-uniform (scout's reading, M-08-PA 4.1) |
| 11 | CHOPRS Prop. 51 (E3$^{\mathcal O}$) | parity | $\mathsf{AC}^0$ with oracle gates | polynomial size; total oracle fan-in as a separate condition | constant | n.g. |
| 11 | CHOPRS Prop. 51 (E1$^{\mathcal O}$) | $(n-k)$-$\mathsf{Clique}$, $k=(\log n)^C$ | $\mathsf{AC}^0_d$ with a single oracle gate of fan-in $O((\log n)^{4C})$ | $m^{1+\varepsilon_d}$, measure not stated in the source | $d$ | n.g. |

**Recorded, no row** (r3: B1). Bounds that the cells of 1.1 cite, with no row above.
Their fields are at the file and place named, and were not carried here.

- Row 2a: MW17 Thm 2, the bound for General Circuit $n^{\varepsilon}$-Composition (M-07
  Section 2.2); MW17's simulation $O(t\log t)$ (M-07 Section 2.2).
- Row 3: GHKK p. 11, "cannot prove lower bounds better than $O(n)$" (R-02 N20 row,
  **search record, open at the end**); GHKK Thms 3, 5, Cor. 7 and p. 12 (Z-06-A2; R-02
  item 6); the Z-06-A2 $d$-form.
- Row 5: FMT Thm 7.10, $L(f)\ge\mathrm{Khr}(f)$ (K-03b Section 1.3, "as the paper reports;
  not sourced here"); Lemma L2 (Section 2 of this note); the limits of the measure GTT, LLS,
  Schürfeld (K-05-PA 5.1 item 6).
- Row 6: FMT Remark 8.6 (K-05-PA 5.1 item 7); Tal Lemma 7.1 (K-03a, Ta-1); CHOPRS Thm 50
  (M-06 Section 4).
- Row 7: K-05 Corollary M (K-05 4.1); Yao's monotone bound (M-06 Section 3).
- Row 8a: the depth-3 bound $2^{\Omega(n)}$ that Valiant's reduction needs (M-08-PA 3.1a);
  PPSZ, CLMZ26 (M-08-PA 4.1); HR Prop. 7 (K-05-PA 2.4).
- Row 8b: GW13 Cor. A.2 in its `R3` version (M-08-PA 3.0b).
- Row 10: IPS Problem 1, the conditional $\Omega(n^2)$ edges at depth 2 (M-02 Section 4);
  the upper bounds of Paturi, Saks and of Chen, Tell p. 4 (M-02 Sections 1B, 4); KW16 (M-02
  Section 5); the magnification threshold $n^{1+c^{-d}}$ (M-02 Section 5; M-06 Table 2B).
- Row 11: Lemma L2 (ii) (Section 2 of this note); Hå86 Remark 6, CLMZ26, LZ26 (M-08-PA
  4.1); LSTU's abstract, $2^{n^{c/d}}$ (M-08-PA 3.3); RR Thm 4.3 (R-02 Section 2).
- Rows 2c, 4b: Buss, Williams Thms 1.1, 5.5 (Z-06 row 4); CKKSZ Thm 3.6 (R-02 item 6,
  **search record, open at the end**).

## 2. Four lemmas of this note (derived)

**Lemma L1 (counting survives oracle gates, in size; restated in run 2).** Let $n\ge4$
and $2\le\ell\le n-2$. Consider circuits on $x_1,\dots,x_n$ whose gates are any of the 16
binary Boolean functions or oracle gates; an oracle gate of fan-in $m$, $1\le m\le\ell$,
computes $h_m$, where $(h_1,\dots,h_\ell)$ is one tuple of functions ($h_m$ on $m$ bits)
chosen freely for each circuit. Let
$s_0=\lfloor(2^{n-1}-1)/(2\ell(n+1))\rfloor-1$ and $s_0^{(a)}=\lfloor(s_0-n)/2\rfloor$.

(u) If size is the number of gates, each counted 1, then at most half of the functions
on $n$ bits have such a circuit with at most $s_0$ gates.

(a) If an oracle gate of fan-in $m$ costs $m-1$ and a binary gate costs 1, then at most
half of the functions on $n$ bits have such a circuit of cost at most $s_0^{(a)}$
(vacuous when $s_0^{(a)}<0$; at $\ell=2$ the smallest $n$ with $s_0^{(a)}\ge0$ is 10, part
C4 of the script).

*The step of run 1 that fails* (r2: M2). Run 1 derived (a) from (u) by "a circuit of
cost at most $s_0$ has at most $s_0$ gates". Under (a) an oracle gate of fan-in 1 costs
$1-1=0$, so a chain of $k$ such gates has cost 0 and $k$ gates. At $n=6$, $\ell=2$:
$s_0=\lfloor31/28\rfloor-1=0$, and one fan-in-1 gate already has cost $0\le s_0$ and
$1>s_0$ gates. The step is false. Whether run 1's bound $s_0$ itself holds under (a) is
not decided here.

*Proof of (u)* (run 1, unchanged; confirmed by the first audit). Tuples:
$\prod_{m=1}^{\ell}2^{2^m}\le2^{2^{\ell+1}}$. A circuit with $s'$ gates in topological
order, output at gate $s'$: each gate has one of $16+\ell\le17\ell$ types and an ordered
list of $\ell$ inputs among the $n+s'$ earlier nodes (a binary gate uses the first two;
overcounting is harmless). So at most $a^{s'}$ circuits, with $a=17\ell(n+s)^{\ell}$ for
$s'\le s$. With $s'=0$ the output is a literal or constant: $n+2\le a$ functions. The
number of functions computed with at most $s$ gates is at most
$2^{2^{\ell+1}}\big(a+\sum_{s'=1}^{s}a^{s'}\big)\le2^{2^{\ell+1}}a^{s+1}$, as $a\ge3$ (for
$s\ge1$: $a+a\frac{a^s-1}{a-1}\le a^{s+1}$ is $2a^{s+1}+a^2-2a\le a^{s+2}$). Its logarithm
is at most $2^{\ell+1}+(s+1)(\log(17\ell)+\ell\log(n+s))$. For $s\le s_0<2^n$:
$\log(n+s)\le n+1$ and $\log(17\ell)\le\ell(n+1)$, so the second term is at most
$(s+1)\cdot2\ell(n+1)\le2^{n-1}-1$. As $\ell\le n-2$, $2^{\ell+1}\le2^{n-1}$. The total is
at most $2^n-1$: at most $2^{2^n}/2$ functions. $\square$

*Claim N (normalization; run 2).* Let $C$ be a circuit of the lemma with tuple $(h_m)$,
and let $G_2$ be its number of gates of fan-in at least 2 (binary gates, and oracle gates
with $m\ge2$). Then some circuit $C'$ with the same tuple computes the same function and
has $G_2$ gates of fan-in at least 2 and at most $n+G_2$ gates of fan-in 1, so at most
$n+2G_2$ gates.

*Proof.* Call a node *basic* if it is an input or a gate of fan-in at least 2.
(1) For every function $h$ on 1 bit and every $k\ge0$, $h^k$ (the $k$-fold composite,
$h^0=\mathrm{id}$) is $\mathrm{id}$ or $h$. The four cases: $h=\mathrm{id}$ gives
$\mathrm{id}$; $h=\neg$ gives $\mathrm{id}$ or $\neg$, as $\neg\circ\neg=\mathrm{id}$; $h$
the constant $c$ gives $c$ for $k\ge1$. (2) By induction along the topological order,
every node $v$ of $C$ computes $h_1^k(b)$ for some basic node $b$ and some $k\ge0$: a basic
node with $k=0$; a fan-in-1 gate over a node computing $h_1^k(b)$ computes
$h_1^{k+1}(b)$. By (1), $v$ computes $b$ or $h_1(b)$. (3) Build $C'$: keep the basic nodes
in their order; right after each basic node $b$ add one fan-in-1 oracle gate computing
$h_1(b)$; each input wire of a basic gate, and the output, that in $C$ came from a node
computing $b$ (resp. $h_1(b)$) is taken from $b$ (resp. from the new gate over $b$). By
induction along the order, every basic node of $C'$ computes what it computes in $C$.
$C'$ has the $G_2$ basic gates and $n+G_2$ fan-in-1 gates. $\square$

*Proof of (a).* Under (a) every gate of fan-in at least 2 costs at least 1 (a binary gate
1, an oracle gate $m-1\ge1$) and a fan-in-1 gate costs 0. So a circuit of cost at most
$s_0^{(a)}$ has $G_2\le s_0^{(a)}$, and by Claim N the same function has a circuit with
at most $n+2s_0^{(a)}\le s_0$ gates. By (u), at most half of the functions have such a
circuit. $\square$

With $\ell=\lfloor n^{\beta}\rfloor$, $0<\beta<1$: most functions need about
$2^n/(4n^{1+\beta})$ gates under (u), and cost about $2^n/(8n^{1+\beta})$ under (a). The
hypothesis $\ell\le n-2$ is needed: with $\ell=n$, one oracle gate computes any $f$.
Computed checks (`checks/R-01_lemmas.py`, log `checks/R-01_lemmas.log`): part A, the
inequalities of the proof of (u) for $4\le n\le60$ (run 1); part C (run 2): (C1) point (1)
of Claim N for $k\le20$; (C2) Claim N on 900 random circuits with $n\in\{4,5,6\}$,
$\ell\in\{2,3\}$, many fan-in-1 gates, every node's truth table compared; (C3) the
counterexample to run 1's step; (C4) $n+2s_0^{(a)}\le s_0$ for $4\le n\le200$. The proofs
do not rest on the script.

**Lemma L2 (parity with parity gates).** For all $n\ge2$ and $m\ge2$, $\oplus_n$ is
computed by a formula whose gates are $\oplus$-gates of fan-in between 2 and $m$ (one
oracle language: the strings of odd weight), with exactly $n$ leaves, at most $n-1$
gates, total gate fan-in $\sum_v\deg v\le2n-2$, and depth $\lceil\log_mn\rceil$.

*Proof.* Level by level: the current nodes (first the $n$ variables) are cut into
blocks of $m$ consecutive nodes, the last block possibly smaller; a block of size at
least 2 gets one $\oplus$-gate over it, a block of size 1 is passed up unchanged. From
$c$ nodes the next level has $\lceil c/m\rceil$, so one node remains after
$\lceil\log_mn\rceil$ levels. Each gate computes the parity of the leaves below it. The
result is a tree with $n$ leaves whose inner nodes have between 2 and $m$ children, so
$\sum_v(\deg v-1)=n-1$; hence at most $n-1$ gates and $\sum_v\deg v=n-1+\#\{v\}\le
2n-2$. $\square$

Computed check for $2\le n\le300$, $2\le m\le12$ (each variable a leaf once, fan-in in
$[2,m]$, gate count, total fan-in, depth; exhaustive evaluation for $n\le12$):
`checks/R-01_lemmas.py`, part B, log `checks/R-01_lemmas.log`.

Consequences (derived). (i) Khrapchenko's bound $L(\oplus_n)\ge n^2$ (row 5) does not
survive oracle gates of any fan-in $m\ge2$: the oracle formula has $n$ leaves under (u)
and (a), and under a gate count with convention (a) it costs
$\sum_v(\deg v-1)=n-1$. With $m=2$ this is the change of basis from $U_2$ to $B_2$. In
the terms of the locality test: for every $\beta>0$ and $n\ge2^{1/\beta}$, so that
$\lfloor n^{\beta}\rfloor\ge2$ (r2: m1). (ii) Håstad's parity bound (row 11) does not
survive oracle gates of fan-in $m=\lfloor n^{\beta}\rfloor$ at depth
$\lceil\log_mn\rceil$ (about $1/\beta$) when the total oracle fan-in is not bounded:
fewer than $n$ gates suffice. In unbounded fan-in depth an AND of any fan-in is one
level and one gate, so (u) and (a) agree here. The tree has total oracle fan-in at least
$n$, above the $n/(\log n)^{\omega(1)}$ of CHOPRS Prop. 51. No conflict with Prop. 51.

**Lemma R (the oracle-language reading is uninformative for one function).** Let $f$ be
on $n$ bits and let a circuit model allow gates for a fixed oracle language $A$. If
$A\cap\{0,1\}^n=f^{-1}(1)$, one gate over the inputs computes $f$. So no lower bound
for $f$ above one gate survives every oracle language. *Proof.* Immediate. $\square$
For one function this is the conclusion the locality test reaches at $\beta=1$ (one
arbitrary gate of fan-in $n$). It does not make the two tests the same: B-030's reading
allows gates for one language of any fan-in, the locality test arbitrary functions of
fan-in at most $n^{\beta}$ (r2: m17).

**Lemma L4 (sketch: two local formulas from OPS19; unverified).** CHOPRS Prop. 64
(M-06 Table 2B, row [43]): for every $\beta>0$ and constructive $s\le2^{\beta n}$,
$\mathsf{Gap\text{-}MKtP}\in[N,\mathrm{poly}(s),1]\text{–}\mathsf{Formula}\text{-}
\mathsf{XOR}[N\cdot\mathrm{poly}(s)]$, stated by inspection, no proof. An XOR leaf reads
at most $N$ distinct inputs. Replacing it by a $B_2$-formula of at most $N$ leaves, or by
a De Morgan formula of at most $\frac98N^2$ leaves (K-03a, Ta-1 proof), gives oracle
formulas of size $N^{2+O(\beta)}$ over $B_2$ and $N^{3+O(\beta)}$ over $U_2$, with oracle
fan-in $N^{O(\beta)}$ and adaptivity 1. For $\beta$ small against $\varepsilon$ these
sizes are below $N^{2+\varepsilon}$ and $N^{3+\varepsilon}$, the OPS19 thresholds
$B_2$-$\mathsf{Formula}[N^{2+\varepsilon}]$ and $U_2$-$\mathsf{Formula}[N^{3+\varepsilon}]$
for $\mathsf{MKtP}[2^{\beta n}]$ (r2: m16, run 1 had "just above"). **Two points
unverified** (r3: B2; the same count, P1 and P2, at: Section 5 item 10, Section 6 table,
"Not verified"; r4: item 6; r5: the places in Sections 3 and 4 moved to the draft): **(P1)** that the
gap problem of Prop. 64 is the problem of the A.1 thresholds ($\mathsf{MKtP}[2^{\beta n}]$,
"(Informal)" in A.1); **(P2)** how A.1's "$\varepsilon$" and Prop. 64's
"$\mathrm{poly}(s)$" compare. A third point of run 1, that a Formula-XOR leaf is an XOR of
distinct inputs, is settled and not counted: an XOR of a multiset of inputs is the XOR of
those that occur an odd number of times (first audit). Taken from the file as recorded,
not a point of the sketch: Prop. 64 is "stated by inspection, no proof" (M-06 Table 2B).
The sketch itself has not been audited. If it stands, it gives local formulas at the
quadratic ($B_2$) and cubic ($U_2$) thresholds for this problem.

## 5. What would fill open cells: proposed scout issues

The list claims no completeness (r3: ruling item 4).

In order of how many cells each would fill (my estimate).

1. **Relativization of circuit lower-bound techniques.** Read Wilson, "Relativized
   circuit complexity" (located, not opened: K-05-PA Section 7), the journal version of
   Aehlig, Cook, Nguyen, and whatever states an oracle form of rows 3 to 8b, 10, 11.
   Fills the relativization column of up to eight rows, or shows it has no standard sense
   there.
2. **Wegener 1987, the formula and depth chapters** (copy in `sources/pdf/`, ECCC):
   Nečiporuk's bound (formulas over $B_2$; branching programs), Khrapchenko's bound,
   Subbotovskaya and Andreev, and any depth reduction. Fills the statement cells of rows
   4a, 4b, 5, 6, and possibly 8a, with the classical sources' own parameters.
3. **Hopcroft, Paul, Valiant 1977**: the theorem with parameters, its pebbling lemma,
   what limits it, whether it relativizes. Fills row 9, now empty. (The venue: not
   recorded, in the sense of 0.1; to be read: the paper. Run 1's "(J. ACM)" was from memory and is withdrawn; r2: m19; r6: E8.)
4. **Locality of gate elimination.** Does a gate-elimination bound survive gates of
   fan-in $n^{\beta}$ (start: HR Thm 1 on circuits with medium fan-in, K-05-PA 2.4;
   GHKK's framework)? Fills the locality cell of row 3 (r5: "bears on its X2 entry"
   dropped).
5. **Relativization of alternation trading**: does Williams 2008 or Buss, Williams 2015
   say; the query-tape point of B-032. Decides row 2c.
6. **Karchmer, Wigderson 1990** (issue K-01, open) and **the KW relation with oracle
   gates**: the theorem in the source, the monotone ST-CONN bound, what the source says
   about limits; and whether a bound through $C(R_f)$ is robust in the sense of K-05
   Definition R. Decides row 7 (r2: M5).
7. **Valiant 1977 and Calabro 2008** (Valiant: no open copy, for the owner), GKW
   Section 2: the model of row 8a and any statement on locality or naturalness.
8. **LSTU**: the refereed version, if any, and the constant $c$ of p. 3 (Corollary or
   Theorem number, value), for rows 8b and 11 (r3: A2; r5: "to place the conditional
   wall against the reach" dropped).
9. **Kannan 1982** (for the owner): row 2b, its locality, and the oracle that stops it.
10. **Lemma L4 against the source**: read CHOPRS A.1 and Prop. 64 for the OPS19 rows
    and check the two unverified points P1, P2 of Section 2 (r3: B2). Rows 4a and 6.
11. **Black-box naturalness of Khrapchenko's and IPS's methods** (r2: m15, m20, m8): does
    a source say whether either is natural in RR's sense or black-box natural in FLY's;
    whether Khrapchenko's measure is a formal complexity measure in RR's sense; what IPS's
    Problem 1 asks. Rows 5 and 10.
12. **Locality of the hierarchy rows and of 8b** (r2: m15): MW17, Santhanam, Williams,
    Kannan, OS18, IMP11, read for any statement with oracle gates; and whether the time
    hierarchy against LOGTIME-uniform circuits (MW17 p. 8:3) relativizes (r3: A1). Rows
    2a, 2b, 8b.
13. **Prior art for Lemmas L1, L2, R and Claim N** (protocol rule 2; r2: m15): a scout run
    before these lemmas are used beyond this table.

## 6. Status of each cell class, and what an audit must check first

| Cell class | Status |
| --- | --- |
| Quotations of audited sheets (most cells) | as the sheet: sourced (with the sheet's read depth), or proved (K-04, K-05 listed statements). Marked where the sheet marks a reading, a doubt, "as the paper reports", "unrefereed", "(Informal)", and, for R-02 items 6 and 7, "search record, open at the end" |
| Cells resting on derived statements of other files (Z-06 row 1 $d$-form and gadget repair; B-030, B-037 oracle tests; K-05 Lemma C lower bound) | derived, as there |
| Lemmas L1 (with Claim N), L2, R and their consequences | derived |
| Lemma L4 | derived sketch, two points unverified (P1, P2 of Section 2; r3: B2); a third point of run 1 settled by the first audit |
| Arithmetic cells ($n^{2-\beta}/\log n$; $(3-o(1))\log n$; the IPS exponents) | derived; the IPS exponents computed (part D) |
| Cells "to be sourced", "not recorded" (0.1), and a file's own "not determined" (B-032, B-037) (r5: item 3) | open |

**An audit should check first:**
1. Lemma L1 (a): Claim N, its point (1), and that a fan-in-1 gate is the only gate of
   cost 0 under (a). The counterexample to run 1's step.
2. That every use of R-02 items 6 and 7 carries "search record, open at the end".
3. The r3 cells of 1.1 listed in the hand-in `ledger/2026-12-13-R-01-builder-3.md`.
4. That no cell states as known what its file does not record (r5: the items on Sections
   3 and 4 dropped; D10).

## Not verified

- Every statement taken from the files is taken as the file records it; no source was
  opened in any run. Where a file marks a reading, a doubt, an unrefereed source or a
  search record open at the end, the mark is carried at the cell.
- Row 2a: MW17 p. 8:3 is "as the paper reports" (time hierarchy and simulation sizes);
  Santhanam, Williams not read by anyone here.
- Row 2b: Kannan read only in an exposition (Z-06). The relativization of Kannan's route
  is derived (Z-06-A2; B-037).
- Row 2a: whether the time hierarchy against LOGTIME-uniform circuits relativizes is not
  recorded, in the sense of 0.1 (r3: A1; r5: D10).
- Row 3: Li, Yang Section 4.1 not read by anyone here (Z-06-A2).
- Row 4b: the AK10 sentence on width-5 branching programs is AK10's report; Nečiporuk
  1966 and Razborov 1991 not opened.
- Row 5: FMT Thm 7.10 is "as the paper reports; not sourced here" (K-03b 1.3).
- Row 7: Karchmer, Wigderson's theorem is KRW's citation (K-02); the $(3-o(1))\log n$
  is my arithmetic from Lemma D and row 6.
- Row 8a: GKW Section 2 (model) and Valiant 1977 not read; Vi09 Theorem 25 read in text
  only (M-08-PA), and Vi09 knows no full proof.
- Rows 8b, 11: LSTU is unrefereed, and the constant $c$ of its p. 3 is not given in the
  file (r3: A2).
- Row 10: the constant 11 for unlayered circuits (M-02's doubt); the form
  $\Theta((1+\sqrt2)^{-d})$ of the exponent is M-02's scout's reading.
- Lemma L4: two points, P1 and P2, listed in Section 2 (r3: B2).
- Row 1: Lemma L1 is stated for one function per fan-in; with a different function at
  each gate it is not shown (r3: B4).
- Row 6: the class of CHOPRS Thm 48 (2) is read with the scout's reading of M-06 1.3
  (r4: C4).
- Rows 6 and 10: Thm 50's size charge for oracle gates, its construction ("No construction
  is printed", K-05-PA 2.2) and the functions of the oracle gates at p. 25:10 are not
  stated at the places quoted (r4: C5, item 7; r5: D5).
- Lemmas L1 and L2, Claim N: the script checks finite ranges and random circuits only;
  the proofs are the evidence.

Search for prior statements of Lemmas L1, L2, R and Claim N: not done (no scout run
preceded any builder run on these lemmas; proposed as Section 5 item 13). I claim
nothing about whether they are in print.
