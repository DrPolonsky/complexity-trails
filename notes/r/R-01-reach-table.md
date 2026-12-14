# R-01. The reach table

Builder run 1 of 9 Dec 2026 (run 262), on the branch `run/262-R-01`. Builder run 2 of
13 Dec 2026 (run 284), on the branch `run/284-R-01`, after the audit
`ledger/2026-12-09-R-01-auditor-1.md` (fail: major defects M1 to M6, minor m1 to m21).
Issue R-01 of `e2/BOARD.md`. Evidence for gate E2-1; a test of hypothesis X2 of
`e2/CHARTER.md`.

Run 2 marks each place it changed with "(r2: ...)", naming the defect, or "(r2: hunt)"
for a change found by searching the note for a defect of the same kind. The hand-in
`ledger/2026-12-13-R-01-builder-2.md` lists every change. Builder run 3 of 13 Dec 2026
(begun as run 293 and cut by a crash of the machine; continued as run 296), on the branch
`run/293-R-01`, after the second audit
`ledger/2026-12-13-R-01-auditor-2.md` (fail: A1, A2, B1 to B9) and the chair's ruling
`ledger/2026-12-13-R-01-chair-1.md`. Run 3 marks its changes "(r3: ...)". Sections 3 and
4 are rewritten under item 2 of the ruling; the hand-in
`ledger/2026-12-13-R-01-builder-3.md` lists every entry changed. Builder run 4 of 13 Dec
2026 (run 306), on the branch `run/306-R-01`, after the third audit
`ledger/2026-12-13-R-01-auditor-3.md` (fail: C1 to C10) and the ruling
`ledger/2026-12-13-R-01-chair-2.md`, marks its changes "(r4: ...)"; the hand-in
`ledger/2026-12-13-R-01-builder-4.md` lists every changed line.

**Status claimed.** Every cell either quotes a statement recorded in an audited file of
the repository, with the file, its place and its status, or is marked **derived** (an
argument of this note, not audited), or is marked **to be sourced** with what would have
to be read, or reads **not determined** with what would have to be shown. Nothing is
written from memory as known. The four lemmas of Section 2 are mine: **derived**. The
reading of each row against X2 (Section 4) is mine: **derived**; it gives no overall
verdict (that is R-04). No source was opened in any run. No list of the note claims
completeness (r3: ruling item 4). I write "the files" for the
audited files listed in Section 0.2.

## 0. Conventions and what is built on

### 0.1 Notation, the three tests, and two reading rules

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
  bound for the model with oracle gates. **Reading S** (mine; r4: C7): a bound also counts
  as surviving when the source states it with oracle gates only with a loss, a smaller
  bound. The losses are written in the cells: Lemma L1, about $2^n/(4\ell n)$ gates at
  fan-in $\ell$, against about $2^n/(8n)$ at $\ell=2$ (from $s_0$, derived); HR Thm 3,
  $\Omega(n^{2-\beta}/\log n)$ at $k=n^{\beta}$; CHOPRS Thm 48 (2), $N^{3-\varepsilon}$ with
  $\beta<\varepsilon$, against the bounds of row 6, cubic up to polylogarithmic factors. An
  entry that rests on such a survival is marked "reading S". Without reading S it reads
  **not determined from the files**; what would have to be shown is the bound at the
  row's own cost with oracle gates.
- **Naturalness test.** Razborov, Rudich's notion (R-02 Section 1). Where a source uses
  another notion (black-box natural of Fan, Li, Yang; $\oplus$-natural of Bogdanov; the
  notion of Bogdanov, Rosen; compression of Chen, Kabanets, Kolokolova, Shaltiel,
  Zuckerman), I name it, as R-02 Section 6 does.
- **Relativization test.** For a statement about classes of uniform machines: the
  standard sense, oracle machines. For a non-uniform bound on one explicit function there
  is no standard sense in the files. The reading of `catalogue/entries/B-030` allows gates
  for a fixed oracle language $A$, of any fan-in. For one function it gives the same
  conclusion as the locality test at $\beta=1$: no bound above one gate survives every
  oracle language (Lemma R in Section 2). As tests the two differ: the locality test
  allows arbitrary functions of fan-in at most $n^{\beta}$ (r2: m17). So the column
  records the standard sense only, and for the circuit rows says so.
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
- **Reading rule 1: the mark of R-02** (r2: M3). R-02 items 6 and 7 (its Sections 6 and
  7, with the search record at the end of Section 7, and the seed-check rows N20 and X2
  that rest on them) are "a search record, open at the end": three audits each found a
  source the sheet lacked (board, row R-02; `ledger/2026-12-09-R-02-chair-2.md`). Every
  place of this note that uses them carries the words **search record, open at the end**.
  A negative result ("no source names it") from these items is the result of that search
  only.
- **Reading rule 2: passing a test** (my reading, derived; r2: M1). Root `CHARTER.md`
  tests 1 and 2 and `e2/CHARTER.md` test 5 say what stops a lemma: it survives an oracle
  that makes the target cheap (it relativizes); its property is constructive and large
  (it is natural); it survives oracle gates of fan-in $n^{\beta}$ (it localizes). I read
  "the lemma passes the test" as: the lemma is not of the kind the test names. So it
  passes the oracle test if it does not relativize, the natural-proofs test if it is not
  natural, the locality test if its bound does not survive the oracle gates. Section 4
  uses this reading for X2's second kind of refuter.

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
my own step. "Not recorded" means no
file of 0.2 speaks to the cell; it is followed by what would have to be read (r2: m15).

| # | Lemma | Code class, cost | Bounds, as recorded (r4: item 6; run 3: "Best bound") | Cost where it stops | Locality | Naturalness | Relativization |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Counting | any class with few codes of cost $\le b$; formulas (leaves), circuits with oracle gates (gates; weighted depth) | non-explicit: some $h$ on $r$ bits has $L(h)\ge\frac{2^r-1}{4+\log(r+1)}$ (K-05 Lemma F, proved). With oracle gates: for $n\ge4$, $1\le\ell(n)\le\log n$, $w(n)>0$, more than half the functions on $n$ bits have $\mu^*(f)>(n-2-\log\log(2n+6))/\lambda$. Here $\mu^*(f)$ is the least weighted depth of $f$ over circuits with gates for one function $h$ on $m\le\ell(n)$ bits, at charge $w(n)$; every robust depth bound is at most $\mu^*$, and $\mu^*$ is robust by definition (K-05 Lemma R0, proved; K-05 4.2); $\lambda$ is below (r2: hunt, the hypotheses of R0 restored). Explicit forms named in the cells of this table (a list, not a search of the files; r4: C1): (i) through a hierarchy: $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$ for each fixed $k$ (Kannan, Z-06 row 2: read only in an exposition, **not sourced**; row 2b); (ii) through a composition: "the cubic bound is a formula-size bound that charges $L(h)$ for the outer function, obtained by counting" (K-05 5.1; the bounds of row 6); (iii) CHOPRS Thm 50, a language $L\in\mathsf E$ whose outer function $f_{\mathrm{hard}}$ on $\log N$ bits "exists by a simple counting argument" (K-05-PA 2.2, p. 25:34; row 6, locality cell) | explicitness. The cells of this table reach an explicit function by a diagonal choice in $\Sigma_3$ with a collapse (Z-06 row 2), or by plugging a hard function on $O(\log n)$ bits into a composition (K-05 5.1; CHOPRS Thm 50 proof, "a simple counting argument", K-05-PA 2.2) (r3: ruling item 4; r4: item 6, the sentence "no other route was found in the cells" dropped) | **survives.** Depth: K-05 Lemma R0 (proved): fan-in $\ell(n)\le\log n$, charge $w(n)$, any $q,a$; loss factor $\lambda=\max(1,\log\ell/w)$ (K-05 writes $\beta$; renamed here, since $\beta$ is the locality exponent; r2: m18). Size: Lemma L1 below (derived; r2: M2): fan-in $\ell\le n-2$, one function per fan-in for the whole circuit (r3: B4). Under (u): at most half the functions have circuits of at most $s_0$ gates, $s_0\approx2^n/(4\ell n)$. Under (a): at most half have circuits of cost at most $\lfloor(s_0-n)/2\rfloor$. Run 1 claimed $s_0$ under (a) by a false step (counterexample in Section 2). CHOPRS Thm 48 (2) proof counts oracle formulas for a fixed $\mathcal O$ (K-05-PA 2.2, p. 25:33) | RR p. 6: counting arguments are "presumably not" natural (R-02 Section 3, last paragraph). Kannan's obstruction (brute force over truth tables on $O(\log n)$ bits): not determined (B-037, natural-proofs test). **To be shown** (r3: B9): for the class that the brute force tests on truth tables of $O(\log n)$ bits (circuit complexity above $n^k$, B-037 Obstruction), whether membership is decidable in time polynomial in a truth table and whether most functions are outside (root `CHARTER.md` test 2); or read Kannan 1982 (Section 5 item 9) | Kannan's route relativizes: **derived** (Z-06-A2 table row 2; B-037 oracle test), step not checked: the relativized complete sets. An oracle that would stop it above fixed polynomials: **to be sourced** (Section 5 item 9; r3: ruling item 2) |
| 2a | Simulation and hierarchy: time hierarchy against uniform circuits | LOGTIME-uniform circuits, size | a problem solvable in time $t$ without LOGTIME-uniform circuits of size $O(t/\log^3t)$ (MW17 p. 8:3, M-07 Section 2.2, as the paper reports). $\mathsf P\not\subseteq$ P-uniform $\mathrm{SIZE}[O(n)]$ (Santhanam, Williams, as MW17 pp. 8:2, 8:4 report; M-07) | the simulation: every time-$t$ problem has LOGTIME-uniform circuits of size $O(t\log t)$ (MW17 p. 8:3, M-07). For non-uniform circuits the table reaches a bound through a collapse (row 2b) (r3: ruling item 4; r4: item 6, the sentence "no other route is in its cells" dropped) | not recorded. **To be sourced**: whether MW17's simulation and hierarchy (pp. 8:3, 8:4) or Santhanam, Williams' argument is stated for circuits with oracle gates of fan-in $n^{\beta}$; read MW17 Sections 1 to 3 and Santhanam, Williams (r2: m15) | not applicable: the codes are uniform machines and the bound is not a property of one truth table (the reading of B-032, natural-proofs test; applied here by me, derived) | For the hierarchy bound (MW17 p. 8:3): **not recorded** (r3: A1). **To be sourced**: whether the time hierarchy against LOGTIME-uniform circuits, as MW17 p. 8:3 states it, relativizes (M-07 records the citation [22] after the simulation clause, not after the hierarchy). For Santhanam, Williams' bound (linear size): **relativizes**, "non-constructive and relativizing" (MW17 pp. 8:2, 8:20, M-07). Oracle recorded in the row's files: MW17 Thm 19 (p. 8:19, M-07): for every $k$ an oracle $B$ with every language of $\mathsf{TIME}[n^k]^B$ in $O(n)$-size $B$-oracle circuits constructible in $\mathsf{LOGSPACE}^B$. M-07 records it as making MW17's Thm 2 (General Circuit $n^{\varepsilon}$-Composition has no $n^{1+o(1)}$-size circuits constructible in logarithmic space) "Non-relativizing". It is stated for $\mathsf{TIME}[n^k]$ with $k$ fixed and for logspace-constructible circuits; the file does not state it for either bound of column 4 (r3: A1) |
| 2b | Simulation and hierarchy: collapse (Karp, Lipton) with counting (Kannan) | circuits, size | $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$, each fixed $k$ (Z-06 row 2; Kannan read only in lecture notes, **not sourced**). Lemma: Karp, Lipton 1982, Thm 6.1 (sourced, Z-06) | fixed polynomials (Z-06-A2 table row 2; B-037 reach) | not recorded. **To be sourced**: Kannan 1982 (for the owner), or an exposition that states the bound for circuits with oracle gates of fan-in $n^{\beta}$ (r2: m15) | lemma: not applicable (a property of classes, B-037); obstruction: not determined (B-037). **To be shown** (r3: B9): as in row 1, for the class that the brute force tests on truth tables of $O(\log n)$ bits, whether membership is decidable in time polynomial in a truth table and whether most functions are outside (root `CHARTER.md` test 2); or read Kannan 1982 | relativizes: **derived** (Z-06-A2; B-037). Oracle: **to be sourced** (Section 5 item 9) |
| 2c | Simulation and hierarchy: alternation trading | RAMs, time $n^c$ with space $n^{o(1)}$ | SAT not in time $n^c$ and space $n^{o(1)}$ for every $c<2\cos(\pi/7)\approx1.8019$ (Williams, Thms 1.2, 7.3, in the numbering of ECCC TR07-036; the journal numbering is unverified, B-032; Z-06 row 4, sourced) (r2: m13) | $c=2\cos(\pi/7)$: the rules R0 to R2 refute exactly for $c<2\cos(\pi/7)$ (Buss, Williams 2015, Thm 1.1, Thm 5.5; Z-06 row 4, sourced) | not recorded. **To be sourced**: the charter states the test for circuits; for RAMs it needs a definition first (a RAM with oracle instructions of $n^{\beta}$ bits), then Williams 2008 and Buss, Williams 2015 read for it (r2: m15) | not applicable (B-032) | **not determined** (Z-06 row 4; B-032: whether the query tape fits the space bound is the open point; to be read: Section 5 item 5; r4: C9) |
| 3 | Gate elimination | $B_2$ circuits, gates | an affine disperser for sublinear dimension needs $3.1n-o(n)$ gates (Li, Yang Thm 1.1; Z-06 row 1, sourced at the depth "sections"). The form for every $d$: fewer than $3.1n-26.1d-25.6$ gates force a constant affine subspace of dimension $d$ (Z-06-A2, **derived**) | linear. GHKK Thms 3, 5, Cor 7 bound the gain per step on gadget compositions; they bound Li, Yang's argument only in its last $O(d)$ substitutions (Z-06-A2 (2), **derived**, not independently audited) | B-030 (oracle test): one oracle gate of fan-in $n$ computing the disperser kills the lemma (**derived**). For $0<\beta<1$: not recorded. **To be sourced**: HR Thm 1 on circuits with medium fan-in (K-05-PA 2.4), GHKK's framework (Section 5 item 4) (r2: m15) | From R-02, seed check N20, row "gate elimination"; its search is query 13 of the record of item 7 (**search record, open at the end**; r2: M3). None calls it natural, after a search under "gate elimination" with "natural proofs", "natural property", "naturalize". FLY p. 8: "not being black-box natural (at least in our eyes)". GHKK (ECCC TR16-119 rev. 1, p. 11): if subexponentially strong one-way functions exist, then **for any class of predicates containing at least a $\frac1n$ fraction of $B_n$**, any measure computable in time $2^{O(n)}$ and any family of substitutions enumerable in time $2^{O(n)}$, gate elimination "cannot prove lower bounds better than $O(n)$"; "the measures considered in this work are not known to be effective" (r2: M6, the hypothesis on the class of predicates restored). PRFs needed: subexponentially strong one-way functions (GHKK, as recorded) | not recorded. **To be sourced** (Section 5 item 1) (r2: m15). CDJ arXiv 2602.17942 p. 23:6: the relativization, natural proofs and algebrization barriers "are not known to apply to gate elimination" (R-02 N20 row; **search record, open at the end**) |
| 4a | Nechiporuk, formulas | formulas of fan-in $c$, any gates; leaves | Bogdanov Thm 1 item 1: small-bias generators need fan-in-$c$ formulas of size $\Omega(n^2/2^c\log n)$, which "matches" Nečiporuk's bound (R-02 item 6; **search record, open at the end**; r2: M3). HR Thm 3 (p. 383): some $f\in\mathsf P$ has $L_k(f)=\Omega(n^2/(k\log n))$ for formulas whose gates are arbitrary of fan-in at most $k$ (K-05-PA 2.4, sourced). Nečiporuk 1966 itself: **to be sourced** | the bounds of column 4 are quadratic up to the factors $1/(k\log n)$ (HR) and $1/(2^c\log n)$ (Bogdanov); the row's cells quote no limit theorem for the method itself (r2: hunt, M4; r4: item 6). Above it: Bogdanov pp. 22:3, 22:11: in the regime of item 1 a small-biased $F$ has fan-in-two formula size $O((n\log n)^2)$ (leaves); "We view this as a barrier to proving super-quadratic lower bounds for general formulas"; the barrier is $\oplus$-natural, "not quasipolynomial-size-natural"; unconditional (R-02 item 7; **search record, open at the end**). OPS19, "(Informal)" in A.1: if there is $\varepsilon>0$ such that for every small enough $\beta>0$, $\mathsf{MKtP}[2^{\beta n}]\notin B_2$-$\mathsf{Formula}[N^{2+\varepsilon}]$, then $\mathsf{EXP}$ is not in the corresponding polynomial-size class (M-06 Table 2B, row [43]; r2: m21) | **survives**: HR Thm 3, arbitrary gates of fan-in $k$, each gate its own function (r3: B4), leaves (K-05-PA 2.4; K-05 4.2; Pich p. 8 calls it a localization, K-05-PA 2.1). With $k=n^{\beta}$: $\Omega(n^{2-\beta}/\log n)$ (arithmetic, derived) | All from R-02 item 6 and its N20 row "Nechiporuk" (**search record, open at the end**; r2: M3). "Natural in the sense of [RR97]" (FLY p. 20); not seemingly black-box natural (FLY p. 20). Bogdanov p. 22:3: Theorem 1 item 1 "matches" Nečiporuk's bound and rests on "a single natural property, namely small bias". Ball and others p. 86:4 fn. 3: "the natural property used in Nečiporuk's method"; R-02's reading: the footnote, attached to a DRE bound, does not say for which model (formulas, branching programs or DRE) the property is meant (r2: m7). CKKSZ: a natural property for complete-basis formulas of size $n^d$, $d<2$, by compression; for this class the source names no lower-bound proof, Nečiporuk's or other (R-02 item 6 and N20 row; r2: m7). PRFs: no black-box natural property against $B_2$-formulas of size $n^{1+\varepsilon}$ if $\mathsf{NC}^1$ PRFs exist (FLY p. 20, R-02 item 7) | not recorded. **To be sourced** (Section 5 item 1) |
| 4b | Nechiporuk, branching programs | branching programs, nodes (CKKSZ p. 12, as R-02 item 6 records it; **search record, open at the end**) or length (AK10) | for width-5 branching programs "it appears that nothing better than $\Omega(n^2/\log n)$ is known" (r2: m11), credited Nečiporuk 1966, Razborov 1991 (AK10 p. 32; M-01 Section 5 table, basis and uniformity not stated) | quadratic, as AK10 report the state of knowledge. Breaking "the Nečiporuk $\Omega(n^2)$ barrier for branching programs" is named as the next step for $h=4$ (r2: m11) (Cook, McKenzie, Wehr, Braverman, Santhanam on tree evaluation, conclusion p. A:41, as M-07 records). OPS19, "(Informal)": $\mathsf{MKtP}[2^{\beta n}]\notin\mathsf{BP}[N^{2+\varepsilon}]$ for every small enough $\beta>0$ gives $\mathsf{EXP}$ outside the corresponding polynomial-size class (M-06 Table 2B, row [43]; r2: m21) | not recorded. **To be sourced**: a statement of Nečiporuk's branching-program bound with oracle nodes of fan-in $n^{\beta}$; none is quoted in the row's cells (r2: m15; r4: item 6) | From R-02 item 6 (N20 row "Branching programs") and item 7 (**search record, open at the end**; r2: M3). CKKSZ p. 4, Thm 3.6, p. 46: compression of branching programs of size $n^d$, $d<2$, gives a $\mathcal C$-useful natural property; the source names Nečiporuk 1966 among the proofs it compresses. LSTU p. 6: the barrier "does not seem to address" the missing super-quadratic bound; "It is conceivable that there are PRFs precisely at these thresholds" | not recorded. **To be sourced** (Section 5 item 1) |
| 5 | Khrapchenko | De Morgan formulas, leaves | $m^2\le L(\oplus_m)\le\frac98m^2$, recalled in Tal's proof of Lemma 7.1 "by Fact 4.1 and Khrapchenko" (K-03a 1.1, row Ta-1, p. 12); used in K-05 Lemma P (proved). $L(\oplus_m)=m^2$ credited to Khrapchenko 1972 (K-03a 1.3, GM rev. 11 p. 8, "as the paper reports; not sourced here"). $L(f)\ge\mathrm{Khr}(f)$ for non-constant $f$ (FMT Thm 7.10, p. 32, in K-03b Section 1.3: "as the paper reports; not sourced here"; r2: m2). Khrapchenko 1972 itself: **to be sourced** | quadratic, by limits of the measure: "Khrapchenko's method cannot give larger than quadratic lower bounds" (GTT p. 35:2); at most $C_0(f)C_1(f)$ (Schürfeld, as LLS p. 11 report); at most $s_0(f)s_1(f)$ (LLS Sect. 6.1) (K-05-PA 5.1 item 6). Convex measures, "including the measure used by Khrapchenko", give no superquadratic bound (GHKK TR16-119 p. 12, R-02 item 6; **search record, open at the end**; r2: M3) | **does not survive**: Lemma L2 below (derived): $\oplus_n$ has a formula with $\oplus$-gates of fan-in between 2 and $m$ and $n$ leaves, for every $m\ge2$, under (u) and (a). So for every $\beta>0$, once $n\ge2^{1/\beta}$ (then $\lfloor n^{\beta}\rfloor\ge2$) (r2: m1) | All from R-02 item 6 (**search record, open at the end**; r2: M3). No source names it, after the search of R-02 item 6 (Khrapchenko row). Covered only by blanket statements: RR pp. 2, 6, 7; Bogdanov p. 22:2 (scout's reading of their scope, R-02). Bearing on its measure (r2: m20): RR Thm 5.1, p. 20: any property based on a formal complexity measure satisfies largeness, nothing on constructivity; Blum (arXiv 1708.03486 v3, pp. 4 to 5) disputes that inference; GHKK p. 12: the drag-along principle. Whether Khrapchenko's measure is a formal complexity measure in RR's sense: not recorded; **to be sourced** (Section 5 item 11). PRFs: no black-box natural property against $U_2$-formulas of size $n^{2+\varepsilon}$, every $\varepsilon>0$, if $\mathsf{NC}^1$ PRFs exist (FLY p. 20, R-02 item 7). This sits at Khrapchenko's quadratic reach. Whether Khrapchenko's method is black-box natural in FLY's sense: not recorded; **to be sourced** (Section 5 item 11) (r2: m20) | not recorded. **To be sourced** (Section 5 item 1) |
| 6 | Shrinkage (random restrictions; Andreev's function) | De Morgan formulas ($U_2$), leaves | $L(A)=\Omega(n^3/((\log n)^{7/2}(\log\log n)^3))$ (Håstad Thm 8.1, row Hå-1 of K-03a); $\Omega(n^3/(\log^2n\log\log n))$ (Tal Thm 7.2, row Ta-2 of K-03a) | cubic. FMT Remark 8.6: "our methods cannot prove formula lower bounds that are better than cubic" (K-05-PA 5.1 item 7). Tal Lemma 7.1 is two-sided, $\Theta(L(h)m^2)$ (K-03a Ta-1). OPS19, "(Informal)": $\mathsf{MKtP}[2^{\beta n}]\notin U_2$-$\mathsf{Formula}[N^{3+\varepsilon}]$ for every small enough $\beta>0$ gives $\mathsf{EXP}$ outside the corresponding polynomial-size class (M-06 Table 2B, row [43]; r2: m21) | **survives**: CHOPRS Thm 48 (2): $\mathsf{Andreev}_N\notin\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for $0<\beta<\varepsilon<1$, proof given (M-06 Section 3); the class names one oracle $\mathcal O$, its meaning "not stated in the source", with the scout's reading of 0.1 (M-06 1.3, p. 25:32); the proof fixes $\mathcal O$ (K-05-PA 2.2, p. 25:33): treatment T1 of 0.1 on that reading; under T2, not determined from the files (r3: B4; r4: C4; to be shown: the count of the proof with a function of its own at each gate). Size charge of an oracle gate: not stated in the source (M-06 Section 6). A variant that does not survive: Thm 50 (M-06 Section 4) | All from R-02 items 6 and 7 and the N20 row "shrinkage" (**search record, open at the end**; r2: M3). Natural: RR Section 3.4 ("$AC^0$-natural", pp. 12 to 13); AK10 p. 14:32; FLY p. 20 (sense of RR; not, it seems, black-box); CIKK p. 10:6; CKKSZ (compression, $d<2.5$); BR p. 39, in their own notion (smallness at density one half, constructivity by oracle circuits of size $2^{O(k)}$): AND/OR formulas of size $k^{3-\varepsilon}$, for any $\varepsilon>0$ and sufficiently large $k$, are not $(2^{O(k)},\frac12)$-pseudorandom, unconditional (r2: hunt, M6: the quantifiers and the notion restored). PRFs: no black-box natural property against $U_2$-formulas of size $n^{2+\varepsilon}$ if $\mathsf{NC}^1$ PRFs exist (FLY p. 20); GK, ECCC original p. 17, a natural-proofs limit for PRFs computable by De Morgan formulas of size $O(n^{3-o(1)})$, not found in revision 1 or in the APPROX-RANDOM text (R-02 item 7; r2: hunt, M6: the version mark restored); above cubic size **no source found** (R-02 item 7: "For Razborov-Rudich naturalness ... no source found that states a threshold exponent under a cryptographic assumption") | not recorded. **To be sourced** (Section 5 item 1) |
| 7 | Karchmer, Wigderson | fan-in-2 circuits, depth; communication | $d(f)=C(R_f)$ and $d_m(f)=C(R^m_f)$ (KRW Thms 2.2, 2.3, cited from Karchmer, Wigderson; K-02 1.3, 1.4). Karchmer, Wigderson 1990 itself: **to be sourced** (issue K-01 open). A non-monotone depth bound from the cells: $D\ge\log L$ (K-05 Lemma D, proved) with row 6 gives $D\ge(3-o(1))\log n$ for Andreev's function (arithmetic, derived) (r4: item 6) | about $3\log n$ for Andreev's function (row 6 with K-05 Lemma D; derived); the row's cells quote no larger non-monotone depth bound for an explicit function (r4: item 6, run 3 had "the best depth bound the files record"). It is a recorded bound, not a recorded stop: the row's cells name no reason why bounds through $C(R_f)$ stop there (r2: hunt, M4; r4: item 6). Super-logarithmic depth for a function of $\mathsf P$ is what the KRW conjecture would give (K-02; open) | **not determined** (r2: M5). K-05 Corollary M (proved) limits a depth bound $\mu$ that is robust with parameters $(\ell,w,q,a)$ (K-05 4.1, Definition R): with $\ell(n)=\lfloor\log n\rfloor$, $w(n)=c\log\log n$, $q=a=\infty$, such a $\mu$ certifies $H(t)$ for no $t$ with $t(m)/\log m\to\infty$. The row's cells quote no statement that a bound proved through the Karchmer-Wigderson relation is robust in that sense (r4: item 6). K-05 4.2: "No source found that states a depth lower bound for the model of 1.1 as valid in the sense of Definition R". **To be shown**: that every bound $C(R_f)\ge t$ proved by the method gives $D^{q,a}_{h,w}(f)\ge t$ for every $h$ on at most $\ell(n)$ bits; or a statement of the Karchmer-Wigderson relation for circuits with oracle gates (to be sourced). Monotone: the bound for ST-CONN extends to monotone oracles of bounded fan-in (Yao, as CHOPRS p. 25:9 report; M-06 Section 3; Yao not opened) | From R-02 item 6, row "Karchmer, Wigderson" (**search record, open at the end**; r2: M3). No statement for a proved bound, after the search recorded there. On the KRW route: "does not seem to fall into the framework" (largeness) (GMWW p. 115; IMS p. 2; MS p. 38:2); EIRS p. 4: "such a property might be implicit in our proofs" | not recorded. **To be sourced** (Section 5 items 1, 6) |
| 8a | Valiant's depth reduction | fan-in-2 circuits of size $cn$, depth $c\log n$; reduced to depth 3, unbounded fan-in | a reduction, not a bound: for every $c\ge1$ and $\varepsilon>0$ there is $\delta>0$ such that every circuit of size $cn$ and depth $c\log n$ is an $\mathrm{OR}_{2^{\delta n/\log\log n}}\circ\mathrm{AND}\circ\mathrm{OR}_{n^{\varepsilon}}$ circuit (GKW Thm 2.1, credited [Val77, Cal08, Vio09]; basis and fan-in of the input circuit: GKW Section 2, not read; M-08-PA 2.6) (r2: hunt, M6: the quantifiers restored). Vi09 Thm 25 (p. 33, text only), credited [Val77, Val83]: depth 3, size $2^{c'n/\log\log n}$, $c'$ depending only on $c$; size is the number of edges (p. 32); Vi09 is "unaware of a source where the proof of the result appears in full" (M-08-PA 3.1a; r2: m12). Valiant 1977 not opened | the depth-3 bound needed, $2^{\Omega(n)}$ (Vi09 p. 32 reading, M-08-PA 3.1a), against depth-3 bounds of order $2^{\sqrt n}$ (PPSZ 2005 as CLMZ26 report, not opened; CLMZ26 $2^{\Omega(\sqrt{n\log n})}$, unrefereed; M-08-PA 4.1) | not recorded for the reduction. **To be sourced**: Valiant 1977 (no open copy; for the owner), Calabro 2008, GKW Section 2 (r2: m15). Nearest: HR Prop. 7 (p. 388): if $f$ has a fan-in-2 circuit of linear size and logarithmic depth, then for every $\varepsilon>0$, $C_{n^{\varepsilon}}(f)<O(n\log(1/\varepsilon)/\log\log n)$ (K-05-PA 2.4, sourced) | not recorded. **To be sourced**: the same sources (r2: m15) | not recorded. **To be sourced**: the same sources (r2: m15) |
| 8b | Depth reduction, log depth to constant depth (folklore) | fan-in-2 circuits of depth $O(\log n)$ to depth-$d$ $\mathsf{AC}^0$, gates | depth-$d$ circuits of size $2^{n^{O(1/(d-1))}}$ (OS18 Lemma 14, credited "Folklore"; M-08-PA 2.1: "No proof is given" (r2: m12); IMP11 p. 15; M-08-PA 2.1, 2.3, sourced) | used with row 11. That a depth-$d$ bound $\exp(n^{\varepsilon_d})$ with $d\varepsilon_d\to\infty$ for a function of $\mathsf P$ would separate it from $\mathsf{NC}^1/\mathrm{poly}$ is seed S-D (b) of `e2/STATE.md` N15, not used here. The nearest statement in print is GW13 Cor. A.2 in its `R3` version (Nov 2015; unrefereed): a function of $\mathcal C$ without constant-depth circuits of subexponential size gives $\mathcal C\not\subseteq\mathsf{NL}$; earlier versions print the converse inclusion (M-08-PA 3.0b). M-08-PA Section 5 is the scouts' comparison (r2: m12) | not recorded. **To be sourced**: whether OS18 or IMP11 state the folklore simulation with oracle gates (r2: m15) | not recorded for the reduction. For depth-$d$ bounds, LSTU p. 3 (**unrefereed**): conditional on $\mathsf{NC}^1$-computable PRFs, "there is a constant $c$ such that no natural proof can prove depth-$d$ lower bounds above $2^{n^{c/(d-1)}}$"; LSTU abstract (p. 1, text): "under a suitable cryptographic assumption, natural proofs cannot prove a significantly better lower bound, such as of $2^{n^{c/d}}$ for some large constant $c$" (M-08-PA 3.3; r3: hunt, A2) | not recorded. **To be sourced**: OS18, IMP11, Section 5 item 1 (r2: m15) |
| 9 | Hopcroft, Paul, Valiant | multitape machines, time against space | recorded in M-03: the block-respecting construction, as Lipton, Williams use it (r4: item 6, "only" dropped); their footnote 1 says it is not needed (M-03, Lemma proof pp. 7 to 8). The theorem itself: **to be sourced** | **to be sourced** | **to be sourced** | **to be sourced** | **to be sourced** |
| 10 | Impagliazzo, Paturi, Saks | threshold circuits, real weights, depth $d$, edges (wires) | parity needs $(n/11)^{1+1/(\nu_d-1)}$ edges, $\nu_d\in\Theta((1+\sqrt2)^d)$ (IPS Cor. 4, p. 703; M-02 Section 4, sourced; the scout's doubt on the constant 11 for unlayered circuits stands; that the exponent is $\Theta((1+\sqrt2)^{-d})$ is the scout's reading, M-02 Section 4). Gates: $(n/2)^{1/(2(d-1))}$ (Cor. 3, generalized monotone gates). Chen, Tell fn. 3, p. 1, report better bounds at depth 2 and at depth 3 with a top majority gate [KW16, not read] (M-02 Section 5) | the method reaches $\theta=1+\sqrt2$ (IPS pp. 694, 703; M-02 Section 4). The row's cells name no reason why it stops there (r2: M4; r4: item 6). The upper bound for parity is not reached: the Paturi, Saks construction gives $\theta=(1+\sqrt5)/2$ (IPS p. 694); parity has depth-$d$ $\mathsf{TC}^0$ circuits with $n^{1+O(\phi^{-d})}$ wires (Chen, Tell p. 4, citing Paturi, Saks, not read; M-02 Section 1B). IPS Section 7, p. 706, as M-02 Section 4 paraphrases it (no quotation there): a positive answer to their Problem 1 with $r=1$ would give $\Omega(n^2)$ edges at depth 2 and $\theta=(1+\sqrt5)/2$, matching the upper bound (r3: B8). The exponents $1/(\nu_d-1)$ and $\phi^{-d}$ differ by a factor that grows with $d$: 2.3 at $d=4$, 27 at $d=10$ (computed: `checks/R-01_lemmas.py`, part D). The magnification threshold: $n^{1+c^{-d}}$ for every $c>1$ (AK10, Chen, Tell; M-02 Section 5, M-06 Table 2B) | **does not survive**: "it cannot be extended to circuits containing a certain number of oracles of fan-in $n^{\varepsilon}$, for a large enough depth $d$ that depends on $\varepsilon$", since parity has $\mathsf{TC}^0$ circuits of $O(n)$ wires with $\le n^{1-\varepsilon}$ oracle gates of fan-in $\le n^{\varepsilon}$ at depth $O(1/\varepsilon)$ (CHOPRS p. 25:10; M-06 Section 4). Convention: wires; depth charge not stated on the page. The functions of the oracle gates are not given at this place: a construction under T2 of 0.1; under T1, not determined (to be read: CHOPRS's [3], [14]; r4: item 7) | From R-02 items 5, 6, 7 and the N20 row "Threshold circuits" (**search record, open at the end**; r2: M3). AK10 p. 14:32: "These are natural proofs" (also M-01 Section 4). The notion AK10 define on that page is QuasiP-natural: density at least $|F_n|/2^{\epsilon n}$, decided in time $2^{n^c}$ (R-02 item 7). Whether the sentence means that notion or RR's: not recorded (my reading; r2: hunt, M5). FLY p. 20: the restriction lemma of their Lemma 8.3 is black-box natural against $\mathsf{TC}^0$ with $n^{1+\Omega(c^{-d})}$ wires; they do not name IPS there (scout's remark, R-02 N20 row; r2: m8). PRFs: no black-box natural property against depth-$d$ $\mathsf{TC}^0$ with $n^{1+O(\phi^{-d})}$ wires, $\phi=(1+\sqrt5)/2$, if $\mathsf{TC}^0$ PRFs exist (FLY p. 20 and Thm 1.1). Whether IPS's method is black-box natural: not recorded; **to be sourced** (Section 5 item 11) (r2: m8) | not recorded. **To be sourced** (Section 5 item 1) |
| 11 | Switching lemma | $\mathsf{AC}^0$: unbounded fan-in $\wedge,\vee$, negations at the inputs, depth $k$, gates | no depth-$k$ parity circuit of size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$ for $n>n_0^k$ (Håstad 1986 Thm 1, KTH copy; thesis Thm 5.1; M-08-PA 4.1, sourced). Later, for other explicit functions: $2^{\Omega((n\log n)^{1/(d-1)})}$ (CLMZ26, LZ26, **unrefereed**; M-08-PA 4.1) | for parity: the exponent $1/(k-1)$ of $n$ is tight; parity has depth-$k$ circuits of size $n2^{n^{1/(k-1)}}$ (Hå86 Remark 6; M-08-PA 4.1). The constant in the exponent differs: $(1/10)^{k/(k-1)}$ below, 1 above (r2: hunt, M4) | the parity bound **does not survive** oracle gates of fan-in $m=\lfloor n^{\beta}\rfloor$ at depth $\lceil\log_mn\rceil$, about $1/\beta$, when the total oracle fan-in is not bounded: Lemma L2 (ii), derived, for every $\beta>0$ (r2: m9). For a fixed depth $k$ below $\lceil\log_mn\rceil$, L2 (ii) says nothing (r3: B5). With a bound on total oracle fan-in a random-restriction bound survives: $\mathsf{Parity}\notin(\mathsf{AC}^0)^{\mathcal O}[\mathrm{poly}(n)]$ "if the total number of input wires in the circuit feeding the $\mathcal O$-gates is $n/(\log n)^{\omega(1)}$" (CHOPRS Prop. 51, M-06 Section 3). No detailed proof: "The second item easily follows by simulating oracle circuits via interactive compression games"; the bound "follows immediately from the main result from Reference [10]" (pp. 25:34 to 25:35) (r2: m3). Whether Håstad's switching-lemma proof itself localizes: not recorded; **to be sourced**: a statement of a switching lemma for circuits with oracle gates (Section 5 item 1) | From R-02 item 6 and the N20 row "Unbounded fan-in" (**search record, open at the end**; r2: M3). $\mathsf{AC}^0$-natural: RR pp. 7 to 8; LSTU pp. 10 to 11. FLY p. 18: the switching lemma implies PRF distinguishers "much more efficient than the requirements of natural proofs" (r2: m10). RR Thm 4.3: no $\mathsf{AC}^0$-natural proof against $\mathsf{AC}^0[2]$, unconditional (R-02 Section 2). PRFs: LSTU (**unrefereed**): no $\mathsf{AC}^0$-natural proof can prove a lower bound greater than $2^{n^{7/(d-5)}}$ against depth-$d$ circuits, unconditional, stated for $d\ge7$ in their Corollary 31 (r2: m10); conditional on $\mathsf{NC}^1$-computable PRFs, there is a constant $c$ such that no natural proof can prove depth-$d$ bounds above $2^{n^{c/(d-1)}}$ (p. 3); the abstract: "under a suitable cryptographic assumption, natural proofs cannot prove a significantly better lower bound, such as of $2^{n^{c/d}}$ for some large constant $c$" (M-08-PA 3.3; r3: A2) | not recorded. **To be sourced** (Section 5 item 1) |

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
| 1 | Lemma L1 (derived) | most $f$ on $n$ bits | the 16 binary functions and oracle gates of fan-in $\le\ell$ | gates (u); cost (a) | none | non-uniform |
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
unverified** (r3: B2; the same count, P1 and P2, at: Section 3 rows 4a and 6, Section 4
row 6, Section 5 item 10, Section 6 table, "Not verified"; r4: item 6): **(P1)** that the
gap problem of Prop. 64 is the problem of the A.1 thresholds ($\mathsf{MKtP}[2^{\beta n}]$,
"(Informal)" in A.1); **(P2)** how A.1's "$\varepsilon$" and Prop. 64's
"$\mathrm{poly}(s)$" compare. A third point of run 1, that a Formula-XOR leaf is an XOR of
distinct inputs, is settled and not counted: an XOR of a multiset of inputs is the XOR of
those that occur an odd number of times (first audit). Taken from the file as recorded,
not a point of the sketch: Prop. 64 is "stated by inspection, no proof" (M-06 Table 2B).
The sketch itself has not been audited. If it stands, it gives local formulas at the
quadratic ($B_2$) and cubic ($U_2$) thresholds for this problem.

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
   what limits it, whether it relativizes. Fills row 9, now empty. (The venue is not
   recorded in any file; run 1's "(J. ACM)" was from memory and is withdrawn; r2: m19.)
4. **Locality of gate elimination.** Does a gate-elimination bound survive gates of
   fan-in $n^{\beta}$ (start: HR Thm 1 on circuits with medium fan-in, K-05-PA 2.4;
   GHKK's framework)? Fills the locality cell of row 3; bears on its X2 entry.
5. **Relativization of alternation trading**: does Williams 2008 or Buss, Williams 2015
   say; the query-tape point of B-032. Decides row 2c.
6. **Karchmer, Wigderson 1990** (issue K-01, open) and **the KW relation with oracle
   gates**: the theorem in the source, the monotone ST-CONN bound, what the source says
   about limits; and whether a bound through $C(R_f)$ is robust in the sense of K-05
   Definition R. Decides row 7 (r2: M5).
7. **Valiant 1977 and Calabro 2008** (Valiant: no open copy, for the owner), GKW
   Section 2: the model of row 8a and any statement on locality or naturalness.
8. **LSTU**: the refereed version, if any, and the constant $c$ of p. 3 (Corollary or
   Theorem number, value), to place the conditional wall against the reach of rows 8b
   and 11 (r3: A2).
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
| Lemma L4 | derived sketch, two points unverified (P1, P2 of Section 2; r3: B2); a third point of run 1 settled by the first audit; no entry of Sections 3 and 4 rests on it |
| Arithmetic cells ($n^{2-\beta}/\log n$; $(3-o(1))\log n$; the IPS exponents) | derived; the IPS exponents computed (part D) |
| Section 3 (walls) and Section 4 (X2) | derived: my reading of the recorded statements, under the rule of ruling item 2; the readings G and R of "circuits" and (E) and (A) of "cost-to-structure lemma" are mine and marked (r3) |
| Cells "to be sourced", "not determined" | open |

**An audit should check first:**
1. Lemma L1 (a): Claim N, its point (1), and that a fan-in-1 gate is the only gate of
   cost 0 under (a). The counterexample to run 1's step.
2. Sections 3 and 4, every entry, against ruling item 2: each "excluded", "fits" or
   named wall names a statement of the row's own cells, in the row's model and at its
   cost; each row is placed under readings G and R by its cells (r3).
3. That every use of R-02 items 6 and 7 carries "search record, open at the end".
4. Rows 7 and 10: the new "not determined" walls, against K-05 4.1, 4.2 and M-02 Section 4.
5. Rows 2a and 11 in Sections 3 and 4 (A1, A2), and the r3 cells of 1.1 listed in the
   hand-in `ledger/2026-12-13-R-01-builder-3.md`.
6. That no cell states as known what no file records.

## Not verified

- Every statement taken from the files is taken as the file records it; no source was
  opened in any run. Where a file marks a reading, a doubt, an unrefereed source or a
  search record open at the end, the mark is carried at the cell.
- Row 2a: MW17 p. 8:3 is "as the paper reports" (time hierarchy and simulation sizes);
  Santhanam, Williams not read by anyone here.
- Row 2b: Kannan read only in an exposition (Z-06). The relativization of Kannan's route
  is derived (Z-06-A2; B-037); Section 4's exclusion of row 2b from the second kind rests
  on it.
- Row 2a: no file records whether the time hierarchy against LOGTIME-uniform circuits
  relativizes; Section 4 leaves the hierarchy bound not determined (r3: A1).
- Row 3: Li, Yang Section 4.1 not read by anyone here (Z-06-A2).
- Row 4a: no entry rests on the reading that Bogdanov's $\oplus$-natural barrier bounds
  Nečiporuk's method; Section 3 lists it as recorded, not the stop (r3).
- Row 4b: the AK10 sentence on width-5 branching programs is AK10's report; Nečiporuk
  1966 and Razborov 1991 not opened.
- Row 5: FMT Thm 7.10 is "as the paper reports; not sourced here" (K-03b 1.3).
- Row 6: no entry rests on Lemma L4, a sketch; Section 3 says what it would give (r3).
- Row 7: Karchmer, Wigderson's theorem is KRW's citation (K-02); the $(3-o(1))\log n$
  is my arithmetic from Lemma D and row 6.
- Row 8a: GKW Section 2 (model) and Valiant 1977 not read; Vi09 Theorem 25 read in text
  only (M-08-PA), and Vi09 knows no full proof.
- Rows 8b, 11: LSTU is unrefereed, and the constant $c$ of its p. 3 is not given in the
  file; no wall is named from it (r3: A2).
- Row 10: the constant 11 for unlayered circuits (M-02's doubt); the form
  $\Theta((1+\sqrt2)^{-d})$ of the exponent is M-02's scout's reading.
- Lemma L4: two points, P1 and P2, listed in Section 2 (r3: B2).
- The readings G and R of "circuits", the mark "if branching programs count", the
  "cubic clause" question, and the readings (E) and (A) of row 1 are mine (r3: ruling
  item 3, B6, B7).
- Row 1, reading G and R: survival of Lemma L1 with a different function at each gate is
  not shown (r3: B4).
- The treatments T1 and T2 of 0.1 (which oracle gates) and reading S (survival with a
  loss) are mine; the note chooses none, and every entry that rests on one is marked
  there (r4: C3, C7; ruling 2, item 7). The class of CHOPRS Thm 48 (2) is read with the
  scout's reading of M-06 1.3 (r4: C4).
- Rows 6 and 10: Thm 50's size charge for oracle gates and the functions of the oracle
  gates at p. 25:10 are not stated at the places quoted (r4: C5, item 7).
- Lemmas L1 and L2, Claim N: the script checks finite ranges and random circuits only;
  the proofs are the evidence.

Search for prior statements of Lemmas L1, L2, R and Claim N: not done (no scout run
preceded any builder run on these lemmas; proposed as Section 5 item 13). I claim
nothing about whether they are in print.
