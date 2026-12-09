# R-01. The reach table

Builder run 1 of 9 Dec 2026 (run 262), on the branch `run/262-R-01`. Issue R-01 of
`e2/BOARD.md`. Evidence for gate E2-1; a test of hypothesis X2 of `e2/CHARTER.md`.

**Status claimed.** Every cell either quotes a statement recorded in an audited file of
the repository, with the file, its place and its status, or is marked **derived** (an
argument of this run, not audited), or is marked **to be sourced**. Nothing is written
from memory as known. The four lemmas of Section 2 are mine: **derived**. The reading of
each row against X2 (Section 4) is mine: **derived**; it gives no overall verdict (that
is R-04). I read no source in this run. I write "the files" for the audited files listed
in Section 0.2.

## 0. Conventions and what is built on

### 0.1 Notation and the three tests

Notation as in the opening paragraph of `e2/STATE.md`: $D(f)$ is the least depth of a
fan-in-2 circuit over $\{\wedge,\vee\}$ with negations at the inputs; $L(f)$ the least
number of leaves of such a formula (De Morgan, $U_2$). $B_2$ is the full binary basis.
$N=2^n$ is the input length of a truth table. Every bound keeps the model of its source;
rule 4 of the added rules of `ops/PROTOCOL.md` is applied in Section 1.2, row by row.

- **Locality test** (charter, test 5). Gates of fan-in at most $n^{\beta}$ that compute
  arbitrary functions are added. Two cost conventions: **(u)** an oracle gate costs one
  unit (one gate, one level); **(a)** it costs what an AND of the same fan-in costs
  ($m-1$ binary gates, or depth $\lceil\log m\rceil$). Where a source fixes another
  convention (wires; $\mathrm{SIZE}_t$; a depth charge $w$), I name it. For formulas
  measured in leaves, an oracle gate adds no leaf under (u) or (a): the leaves are the
  inputs it reads (derived, from the definitions of size in M-06 Section 6).
  "Survives" means: the source states the bound for the model with oracle gates.
- **Naturalness test.** Razborov, Rudich's notion (R-02 Section 1). Where a source uses
  another notion (black-box natural of Fan, Li, Yang; $\oplus$-natural of Bogdanov; the
  notion of Bogdanov, Rosen; compression of Chen, Kabanets, Kolokolova, Shaltiel,
  Zuckerman), I name it, as R-02 Section 6 does.
- **Relativization test.** For a statement about classes of uniform machines: the
  standard sense, oracle machines. For a non-uniform bound on one explicit function there
  is no standard sense in the files. The reading of `catalogue/entries/B-030` (gates for
  a fixed oracle language $A$) makes it a case of the locality test with $\beta=1$, where
  it is uninformative (Lemma R in Section 2). So the column records the standard sense
  only, and for the circuit rows says so.

### 0.2 Files built on, with their status on the board (`e2/BOARD.md`, rows read 9 Dec)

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
| K-03a, K-03b | `notes/k/K-03a-composition-table-part-1.md`, `notes/k/K-03b-composition-table-part-2.md` | audited-pass, sourced |
| K-04 | `notes/k/K-04-composition-form.md` | proved, for the statements of `ledger/2026-12-09-K-04-chair-2.md` |
| K-05 | `notes/k/K-05-oracle-gates-and-the-atom.md` | proved, for the statements of `ledger/2026-12-09-K-05-chair-2.md` (among them Definition R, Lemmas R0, M, D, P, F, O2, Corollary M); Lemma C (lower bound), Corollary C (a), (b), Lemma A: derived |
| K-05-PA | `notes/k/K-05-prior-art.md` | audited-pass on its third audit (run 239); Section 2 sourced; Sections 3, 4, 5.3 the scout's comparison, derived |
| Z-06 | `notes/z/Z-06-unrestricted-bridges.md` with `ledger/2026-12-07-Z-06-auditor-2.md` (Z-06-A2) | audited-pass (run 152); the $d$-form of row 1, the gadget argument and its repair stay derived |
| B-030, B-032, B-037 | `catalogue/entries/` | entries of Z-06, audited with it |

Abbreviations of sources, as the files use them: RR (Razborov, Rudich), FLY (Fan, Li,
Yang), CKKSZ (Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman), CIKK (Carmosino,
Impagliazzo, Kabanets, Kolokolova), BR (Bogdanov, Rosen), GK (Guo, Komargodski), LSTU
(Loff, Sherif, Talebanfard, Ugazio; unrefereed), CHOPRS (Chen, Hirahara, Oliveira, Pich,
Rajgopal, Santhanam 2022), GHKK (Golovnev, Hirsch, Knop, Kulikov), CDJ (Carmosino, Dang,
Jackman), MW17 (Murray, Williams 2017), HR (Hrubeš, Rao), GTT (Gál, Tal, Trejo Nuñez),
FMT (Filmus, Meir, Tal), LLS (Laplante, Lee, Szegedy), GKW (Golovnev, Kulikov,
Williams), Vi09 (Viola 2009), IPS (Impagliazzo, Paturi, Saks), OPS19 (Oliveira, Pich,
Santhanam), AK10 (Allender, Koucký).

## 1. The table

### 1.1 Main table

Each cell names its file and place. "Derived" marks my own step. "Not recorded" means no
file of 0.2 speaks to the cell.

| # | Lemma | Code class, cost | Best bound, as recorded | Cost where it stops | Locality | Naturalness | Relativization |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Counting | any class with few codes of cost $\le b$; formulas (leaves), circuits with oracle gates (weighted depth) | non-explicit: some $h$ on $r$ bits has $L(h)\ge\frac{2^r-1}{4+\log(r+1)}$ (K-05 Lemma F, proved). With oracle gates: more than half the functions on $n$ bits keep a robust depth bound above $(n-2-\log\log(2n+6))/\beta$ (K-05 Lemma R0, proved). Explicit, in the files, only through a hierarchy: $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$ for each fixed $k$ (Kannan, Z-06 row 2: read only in an exposition, **not sourced**) | explicitness. The files reach an explicit function only by a diagonal choice in $\Sigma_3$ with a collapse (Z-06 row 2), or by plugging a hard function on $O(\log n)$ bits into a composition (K-05 5.1; CHOPRS Thm 50 proof, "a simple counting argument", K-05-PA 2.2) | **survives.** Depth: K-05 Lemma R0 (proved): fan-in $\ell(n)\le\log n$, charge $w(n)$, any $q,a$; loss factor $\beta=\max(1,\log\ell/w)$. Size: Lemma L1 below (derived): fan-in $\ell\le n-2$, convention (u) or (a), loss factor $\ell$. CHOPRS Thm 48 (2) proof counts oracle formulas for a fixed $\mathcal O$ (K-05-PA 2.2, p. 25:33) | RR p. 6: counting arguments are "presumably not" natural (R-02 Section 3, last paragraph). Kannan's obstruction (brute force over truth tables on $O(\log n)$ bits): not determined (B-037, natural-proofs test) | Kannan's route relativizes: **derived** (Z-06-A2 table row 2; B-037 oracle test), step not checked: the relativized complete sets. The oracle that stops it above fixed polynomials: **to be sourced** |
| 2a | Simulation and hierarchy: time hierarchy against uniform circuits | LOGTIME-uniform circuits, size | a problem solvable in time $t$ without LOGTIME-uniform circuits of size $O(t/\log^3t)$ (MW17 p. 8:3, M-07 Section 2.2, as the paper reports). $\mathsf P\not\subseteq$ P-uniform $\mathrm{SIZE}[O(n)]$ (Santhanam, Williams, as MW17 pp. 8:2, 8:4 report; M-07) | the simulation: every time-$t$ problem has LOGTIME-uniform circuits of size $O(t\log t)$ (MW17 p. 8:3, M-07). For non-uniform circuits the files reach a bound only with a collapse (row 2b) (my reading, derived) | not recorded | not applicable: the codes are uniform machines and the bound is not a property of one truth table (the reading of B-032, natural-proofs test; applied here by me, derived) | **relativizes**: Santhanam, Williams' result is "non-constructive and relativizing" (MW17 pp. 8:2, 8:20, M-07). Oracle: MW17 Thm 19 (p. 8:19, M-07): for every $k$ an oracle $B$ with every language of $\mathsf{TIME}[n^k]^B$ in $O(n)$-size $B$-oracle circuits constructible in $\mathsf{LOGSPACE}^B$ |
| 2b | Simulation and hierarchy: collapse (Karp, Lipton) with counting (Kannan) | circuits, size | $\Sigma^p_2\not\subseteq\mathrm{SIZE}[n^k]$, each fixed $k$ (Z-06 row 2; Kannan read only in lecture notes, **not sourced**). Lemma: Karp, Lipton 1982, Thm 6.1 (sourced, Z-06) | fixed polynomials (Z-06-A2 table row 2; B-037 reach) | not recorded | lemma: not applicable (a property of classes, B-037); obstruction: not determined (B-037) | relativizes: **derived** (Z-06-A2; B-037). Oracle: **to be sourced** |
| 2c | Simulation and hierarchy: alternation trading | RAMs, time $n^c$ with space $n^{o(1)}$ | SAT not in time $n^c$ and space $n^{o(1)}$ for every $c<2\cos(\pi/7)\approx1.8019$ (Williams 2008, Thms 1.2, 7.3; Z-06 row 4, sourced) | $c=2\cos(\pi/7)$: the rules R0 to R2 refute exactly for $c<2\cos(\pi/7)$ (Buss, Williams 2015, Thm 1.1, Thm 5.5; Z-06 row 4, sourced) | not recorded | not applicable (B-032) | **not determined** (Z-06 row 4; B-032: whether the query tape fits the space bound is the open point) |
| 3 | Gate elimination | $B_2$ circuits, gates | an affine disperser for sublinear dimension needs $3.1n-o(n)$ gates (Li, Yang Thm 1.1; Z-06 row 1, sourced at the depth "sections"). The form for every $d$: fewer than $3.1n-26.1d-25.6$ gates force a constant affine subspace of dimension $d$ (Z-06-A2, **derived**) | linear. GHKK Thms 3, 5, Cor 7 bound the gain per step on gadget compositions; they bound Li, Yang's argument only in its last $O(d)$ substitutions (Z-06-A2 (2), **derived**, not independently audited) | B-030 (oracle test): one oracle gate of fan-in $n$ computing the disperser kills the lemma (**derived**). For $0<\beta<1$: not recorded | none calls it natural (R-02 N20 row, search terms there). FLY p. 8: "not being black-box natural (at least in our eyes)". GHKK (ECCC TR16-119 p. 11; MFCS §4): if subexponentially strong one-way functions exist, gate elimination with measures computable in time $2^{O(n)}$ and substitutions enumerable in time $2^{O(n)}$ proves at most $O(n)$; "the measures considered in this work are not known to be effective" (R-02 N20 row). PRFs needed: subexponentially strong one-way functions (GHKK, as recorded) | not recorded. CDJ arXiv 2602.17942 p. 23:6: the relativization, natural proofs and algebrization barriers "are not known to apply to gate elimination" (R-02 N20 row) |
| 4a | Nechiporuk, formulas | formulas of fan-in $c$, any gates; leaves | Bogdanov Thm 1 item 1: small-bias generators need fan-in-$c$ formulas of size $\Omega(n^2/2^c\log n)$, which "matches" Nečiporuk's bound (R-02 item 6). HR Thm 3 (p. 383): some $f\in\mathsf P$ has $L_k(f)=\Omega(n^2/(k\log n))$ for formulas whose gates are arbitrary of fan-in at most $k$ (K-05-PA 2.4, sourced). Nečiporuk 1966 itself: **to be sourced** | quadratic. Bogdanov p. 22:3: unconditional $\oplus$-natural barrier at super-quadratic size for general formulas (R-02 item 7). OPS19 threshold $B_2$-$\mathsf{Formula}[N^{2+\varepsilon}]$ (M-06 Table 2B) | **survives**: HR Thm 3, arbitrary gates of fan-in $k$, 1 per gate, leaves (K-05-PA 2.4; K-05 4.2; Pich p. 8 calls it a localization, K-05-PA 2.1). With $k=n^{\beta}$: $\Omega(n^{2-\beta}/\log n)$ (arithmetic, derived) | "natural in the sense of [RR97]" (FLY p. 20); not seemingly black-box natural (FLY p. 20). Bogdanov p. 22:3: one natural property, small bias. Ball and others p. 86:4 fn. 3: "the natural property used in Nečiporuk's method". CKKSZ: a natural property for complete-basis formulas of size $n^d$, $d<2$, by compression (R-02 item 6). PRFs: no black-box natural property against $B_2$-formulas of size $n^{1+\varepsilon}$ if $\mathsf{NC}^1$ PRFs exist (FLY p. 20, R-02 item 7) | not recorded: **to be sourced** |
| 4b | Nechiporuk, branching programs | branching programs, nodes (CKKSZ p. 12) or length (AK10) | for width-5 branching programs "nothing better than $\Omega(n^2/\log n)$ is known", credited Nečiporuk 1966, Razborov 1991 (AK10 p. 32; M-01 Section 5 table, basis and uniformity not stated) | quadratic. "Breaking the Nečiporuk $\Omega(n^2)$ barrier for branching programs" named as the next step (Cook, McKenzie, Wehr, Braverman, Santhanam on tree evaluation, conclusion p. A:41, as M-07 records). OPS19 threshold $\mathsf{BP}[N^{2+\varepsilon}]$ (M-06 Table 2B) | not recorded | CKKSZ p. 4, Thm 3.6, p. 46: compression of branching programs of size $n^d$, $d<2$, gives a $\mathcal C$-useful natural property; the source names Nečiporuk 1966 among the proofs it compresses (R-02 item 6, N20 row "Branching programs"). LSTU p. 6: the barrier "does not seem to address" the missing super-quadratic bound; "It is conceivable that there are PRFs precisely at these thresholds" (R-02 item 7) | not recorded: **to be sourced** |
| 5 | Khrapchenko | De Morgan formulas, leaves | $m^2\le L(\oplus_m)\le\frac98m^2$, recalled in Tal's proof of Lemma 7.1 "by Fact 4.1 and Khrapchenko" (K-03a 1.1, row Ta-1, p. 12); used in K-05 Lemma P (proved). $L(\oplus_m)=m^2$ credited to Khrapchenko 1972 (K-03a 1.3, GM rev. 11 p. 8, "as the paper reports; not sourced here"). $L(f)\ge\mathrm{Khr}(f)$ for non-constant $f$ (FMT Thm 7.10; K-03b). Khrapchenko 1972 itself: **to be sourced** | quadratic, by limits of the measure: "Khrapchenko's method cannot give larger than quadratic lower bounds" (GTT p. 35:2); at most $C_0(f)C_1(f)$ (Schürfeld, as LLS p. 11 report); at most $s_0(f)s_1(f)$ (LLS Sect. 6.1) (K-05-PA 5.1 item 6). Convex measures, "including the measure used by Khrapchenko", give no superquadratic bound (GHKK TR16-119 p. 12, R-02 item 6) | **does not survive**: Lemma L2 below (derived): $\oplus_n$ has a formula with $\oplus$-gates of fan-in $\le m$ and $n$ leaves, for every $m\ge2$, under (u) and (a); so already $\beta=0$ | no source names it, after the search of R-02 item 6 (Khrapchenko row). Covered only by blanket statements: RR pp. 2, 6, 7; Bogdanov p. 22:2 (scout's reading of their scope, R-02) | not recorded |
| 6 | Shrinkage (random restrictions; Andreev's function) | De Morgan formulas ($U_2$), leaves | $L(A)=\Omega(n^3/((\log n)^{7/2}(\log\log n)^3))$ (Håstad Thm 8.1, row Hå-1 of K-03a); $\Omega(n^3/(\log^2n\log\log n))$ (Tal Thm 7.2, row Ta-2 of K-03a) | cubic. FMT Remark 8.6: "our methods cannot prove formula lower bounds that are better than cubic" (K-05-PA 5.1 item 7). Tal Lemma 7.1 is two-sided, $\Theta(L(h)m^2)$ (K-03a Ta-1). OPS19 threshold $U_2$-$\mathsf{Formula}[N^{3+\varepsilon}]$ (M-06 Table 2B) | **survives**: CHOPRS Thm 48 (2): $\mathsf{Andreev}_N\notin\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{\beta}}\text{-}\mathsf{Formula}[N^{3-\varepsilon}]$ for $0<\beta<\varepsilon<1$, proof given (M-06 Section 3). Size charge of an oracle gate: not stated in the source (M-06 Section 6). A variant that does not survive: Thm 50 (M-06 Section 4) | natural: RR Section 3.4 ("$AC^0$-natural", pp. 12 to 13); AK10 p. 14:32; FLY p. 20 (sense of RR; not, it seems, black-box); CIKK p. 10:6; CKKSZ (compression, $d<2.5$); BR p. 39: AND/OR formulas of size $k^{3-\varepsilon}$ are not $(2^{O(k)},\frac12)$-pseudorandom, unconditional (all R-02 item 6). PRFs: no black-box natural property against $U_2$-formulas of size $n^{2+\varepsilon}$ if $\mathsf{NC}^1$ PRFs exist (FLY p. 20); GK, ECCC original p. 17, rules out super-strong PRFs in De Morgan formulas of size $O(n^{3-o(1)})$; above cubic size **no source found** (R-02 item 7: "For Razborov-Rudich naturalness ... no source found that states a threshold exponent under a cryptographic assumption"; **a search record, open at the end**) | not recorded: **to be sourced** |
| 7 | Karchmer, Wigderson | fan-in-2 circuits, depth; communication | $d(f)=C(R_f)$ and $d_m(f)=C(R^m_f)$ (KRW Thms 2.2, 2.3, cited from Karchmer, Wigderson; K-02 1.3, 1.4). Karchmer, Wigderson 1990 itself: **to be sourced** (issue K-01 open). Non-monotone depth bounds in the files: $D\ge\log L$ (K-05 Lemma D, proved) with row 6 gives $D\ge(3-o(1))\log n$ for Andreev's function (arithmetic, derived) | about $3\log n$ for explicit functions, as far as the files go (row 6 with K-05 Lemma D; derived). Super-logarithmic depth for a function of $\mathsf P$ is what the KRW conjecture would give (K-02; open) | **K-05 Corollary M (proved)**: a depth bound robust with fan-in $\ell(n)=\lfloor\log n\rfloor$, charge $w(n)=c\log\log n$, $q=a=\infty$ certifies $H(t)$ for no $t$ with $t(m)/\log m\to\infty$. Monotone: the bound for ST-CONN extends to monotone oracles of bounded fan-in (Yao, as CHOPRS p. 25:9 report; M-06 Section 3; Yao not opened) | no statement for a proved bound, after the search of R-02 item 6 (KW row). On the KRW route: "does not seem to fall into the framework" (largeness) (GMWW p. 115; IMS p. 2; MS p. 38:2); EIRS p. 4: "such a property might be implicit in our proofs" (R-02 item 6) | not recorded: **to be sourced** |
| 8a | Valiant's depth reduction | fan-in-2 circuits of size $cn$, depth $c\log n$; reduced to depth 3, unbounded fan-in | a reduction, not a bound: such a circuit is an $\mathrm{OR}_{2^{\delta n/\log\log n}}\circ\mathrm{AND}\circ\mathrm{OR}_{n^{\varepsilon}}$ circuit (GKW Thm 2.1, credited [Val77, Cal08, Vio09]; M-08-PA 2.6). Vi09 Thm 25 (text only): depth 3, size $2^{c'n/\log\log n}$ (M-08-PA 3.1a). Valiant 1977 not opened | the depth-3 bound needed, $2^{\Omega(n)}$ (Vi09 p. 32 reading, M-08-PA 3.1a), against depth-3 bounds of order $2^{\sqrt n}$ (PPSZ 2005 as CLMZ26 report, not opened; CLMZ26 $2^{\Omega(\sqrt{n\log n})}$, unrefereed; M-08-PA 4.1) | not recorded for the reduction. Nearest: HR Prop. 7: a function with fan-in-2 circuits of linear size and logarithmic depth has circuits of $O(n\log(1/\varepsilon)/\log\log n)$ arbitrary gates of fan-in $n^{\varepsilon}$ (K-05-PA 2.4, sourced) | not recorded | not recorded |
| 8b | Depth reduction, log depth to constant depth (folklore) | fan-in-2 circuits of depth $O(\log n)$ to depth-$d$ $\mathsf{AC}^0$, gates | depth-$d$ circuits of size $2^{n^{O(1/(d-1))}}$ (OS18 Lemma 14, "Folklore"; IMP11 p. 15; M-08-PA 2.1, 2.3, sourced) | used with row 11. That a depth-$d$ bound $\exp(n^{\varepsilon_d})$ with $d\varepsilon_d\to\infty$ for a function of $\mathsf P$ would separate it from $\mathsf{NC}^1/\mathrm{poly}$ is seed S-D (b) of `e2/STATE.md` N15, not audited (the builder note of M-08 is in audit); the nearest statements in print are in M-08-PA Section 5 (GW13 Cor. A.2, with a conclusion about $\mathsf{NL}$) | not recorded | LSTU p. 3 (**unrefereed**): conditional on $\mathsf{NC}^1$ PRFs, no natural proof of depth-$d$ bounds above $2^{n^{c/(d-1)}}$ (M-08-PA 3.3) | not recorded |
| 9 | Hopcroft, Paul, Valiant | multitape machines, time against space | only the block-respecting construction is recorded, as Lipton, Williams use it; their footnote 1 says it is not needed (M-03, Lemma proof pp. 7 to 8). The theorem itself: **to be sourced** | **to be sourced** | **to be sourced** | **to be sourced** | **to be sourced** |
| 10 | Impagliazzo, Paturi, Saks | threshold circuits, real weights, depth $d$, edges (wires) | parity needs $(n/11)^{1+1/(\nu_d-1)}$ edges, $\nu_d\in\Theta((1+\sqrt2)^d)$ (IPS Cor. 4, p. 703; M-02 Section 4, sourced; the scout's doubt on the constant 11 for unlayered circuits stands). Gates: $(n/2)^{1/(2(d-1))}$ (Cor. 3) | for parity, the target's own upper bound: the Paturi, Saks construction gives $\theta=(1+\sqrt5)/2$ (IPS p. 694; M-02 Section 4); parity has depth-$d$ $\mathsf{TC}^0$ circuits with $n^{1+O(\phi^{-d})}$ wires (Chen, Tell p. 4, citing Paturi, Saks, not read; M-02 Section 1B). The magnification threshold: $n^{1+c^{-d}}$ for every $c>1$ (AK10, Chen, Tell; M-02 Section 5, M-06 Table 2B) | **does not survive**: "it cannot be extended to circuits containing a certain number of oracles of fan-in $n^{\varepsilon}$, for a large enough depth $d$ that depends on $\varepsilon$", since parity has $\mathsf{TC}^0$ circuits of $O(n)$ wires with $\le n^{1-\varepsilon}$ oracle gates of fan-in $\le n^{\varepsilon}$ at depth $O(1/\varepsilon)$ (CHOPRS p. 25:10; M-06 Section 4). Convention: wires; depth charge not stated on the page | natural: AK10 p. 14:32, "These are natural proofs" (R-02 item 6; M-01 Section 4). FLY p. 20: their restriction lemma is black-box natural against $\mathsf{TC}^0$ with $n^{1+\Omega(c^{-d})}$ wires (they do not name IPS there). PRFs: no black-box natural property against depth-$d$ $\mathsf{TC}^0$ with $n^{1+O(\phi^{-d})}$ wires, $\phi=(1+\sqrt5)/2$, if $\mathsf{TC}^0$ PRFs exist (FLY p. 20 and Thm 1.1; R-02 items 5, 7) | not recorded: **to be sourced** |
| 11 | Switching lemma | $\mathsf{AC}^0$: unbounded fan-in $\wedge,\vee$, negations at the inputs, depth $k$, gates | no depth-$k$ parity circuit of size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$ for $n>n_0^k$ (Håstad 1986 Thm 1, KTH copy; thesis Thm 5.1; M-08-PA 4.1, sourced). Later, for other explicit functions: $2^{\Omega((n\log n)^{1/(d-1)})}$ (CLMZ26, LZ26, **unrefereed**; M-08-PA 4.1) | exponent $1/(k-1)$: tight for parity, upper bound $n2^{n^{1/(k-1)}}$ (Hå86 Remark 6; M-08-PA 4.1) | a random-restriction bound for parity in $\mathsf{AC}^0$ **survives with a bound on total oracle fan-in**: $\mathsf{Parity}\notin(\mathsf{AC}^0)^{\mathcal O}[\mathrm{poly}(n)]$ "if the total number of input wires in the circuit feeding the $\mathcal O$-gates is $n/(\log n)^{\omega(1)}$" (CHOPRS Prop. 51, proved through interactive compression games [10], [44], not through the switching lemma as such; M-06 Section 3). Whether Håstad's switching-lemma proof itself localizes: not recorded. Without a bound on total oracle fan-in the parity bound fails: Lemma L2 (ii), derived | $\mathsf{AC}^0$-natural: RR pp. 7 to 8; LSTU pp. 10 to 11; FLY p. 18 (R-02 N20 row). RR Thm 4.3: no $\mathsf{AC}^0$-natural proof against $\mathsf{AC}^0[2]$, unconditional (R-02 Section 2). PRFs: LSTU (**unrefereed**): no $\mathsf{AC}^0$-natural proof above $2^{n^{7/(d-5)}}$ against depth $d$, unconditional; conditional on $\mathsf{NC}^1$ PRFs, none above $2^{n^{c/(d-1)}}$ (M-08-PA 3.3) | not recorded: **to be sourced** |

### 1.2 Rule 4 for every bound of the table

Problem; model; basis; size measure; depth; uniformity. "n.s." means "not stated in the
source" as the file has it.

| Row | Problem | Model, basis | Size measure | Depth | Uniformity |
| --- | --- | --- | --- | --- | --- |
| 1 (Lemma F) | some $h$ on $r$ bits | De Morgan formulas, $\wedge,\vee$ fan-in 2, literals at leaves (K-05 1.1) | leaves | none | non-uniform |
| 1 (Lemma R0) | most $f$ on $n$ bits | fan-in-2 $\wedge,\vee$ with $h$-gates of fan-in $\le\ell(n)$ (K-05 1.1, Definition R) | none | weighted depth, charge $w$ | non-uniform |
| 2a | a diagonal language in time $t$ (MW17 p. 8:3) | circuits; basis n.s. at this place | n.s. at this place | n.s. | LOGTIME-uniform |
| 2b | a language in $\Sigma^p_2$ (Kannan, as read in lecture notes) | circuits | gates (exposition) | none | non-uniform circuits |
| 2c | SAT | RAMs, space $n^{o(1)}$ | time | n.a. | uniform |
| 3 | affine dispersers for sublinear dimension, explicit (constructions cited by Li, Yang, not read) | circuits over $B_2$ | gates | unrestricted | non-uniform |
| 4a (HR) | some $f\in\mathsf P$ | formulas whose gates are arbitrary functions of fan-in $\le k$ | leaves | none | non-uniform (n.s.) |
| 4a (Bogdanov) | small-bias generators $SB_{n,2^{-15n}}$ | formulas with any gates of fan-in $c$ | leaves (p. 22:4) | none | formulas: n.s. |
| 4b | "any problem in $\mathsf{NP}$" (AK10 p. 32) | width-5 branching programs | length | n.s. | n.s. |
| 5 | $\oplus_m$ | De Morgan formulas | leaves | none | n.a. (one function per $m$) |
| 6 | Andreev's function $A$ on $2n$ inputs | De Morgan formulas (K-03a: binary tree, literals at leaves, AND, OR) | leaves | none | as K-03a records it (for Ta-1: "not applicable") |
| 7 | any $f$ (theorem); $T_N$ and $h^{\diamond k}$ (K-04, K-05) | fan-in-2 $\wedge,\vee$, negations at inputs (K-02: scout's reading of KRW's model) | none | depth | non-uniform |
| 8a | every function with such circuits | input: fan-in-2 circuits, basis n.s. (GKW Section 2 not read); output: depth 3, unbounded fan-in | input: gates (n.s.); output: as in the OR/AND fan-ins | $c\log n$ to 3 | n.s. |
| 8b | every function with such circuits | fan-in-2 circuits, basis n.s.; output $\mathsf{AC}^0$ | gates | $O(\log n)$ to $d$ | n.s. |
| 10 | parity | threshold gates with real weights, unbounded fan-in | edges | $d\ge2$ | non-uniform |
| 11 | parity | unbounded fan-in $\wedge,\vee$, negations at the inputs | $\wedge,\vee$ gates | $k$ | non-uniform (scout's reading, M-08-PA 4.1) |

## 2. Four lemmas of this run (derived)

**Lemma L1 (counting survives oracle gates, in size).** Let $n\ge4$ and $2\le\ell\le n-2$.
Consider circuits on $x_1,\dots,x_n$ whose gates are any of the 16 binary Boolean
functions or oracle gates; an oracle gate of fan-in $m\le\ell$ computes $h_m$, where
$(h_1,\dots,h_\ell)$ is one tuple of functions ($h_m$ on $m$ bits) chosen freely for
each circuit. Size: the number of gates, each counted 1 (convention (u)). Let
$s_0=\lfloor(2^{n-1}-1)/(2\ell(n+1))\rfloor-1$. Then at most half of the functions on
$n$ bits have such a circuit with at most $s_0$ gates. Under convention (a) the same
holds, since a circuit of cost at most $s_0$ has at most $s_0$ gates.

*Proof.* Tuples: $\prod_{m=1}^{\ell}2^{2^m}\le2^{2^{\ell+1}}$. A circuit with $s'$ gates
in topological order, output at gate $s'$: each gate has one of $16+\ell\le17\ell$ types
and an ordered list of $\ell$ inputs among the $n+s'$ earlier nodes (a binary gate uses
the first two; overcounting is harmless). So at most $a^{s'}$ circuits, with
$a=17\ell(n+s)^{\ell}$ for $s'\le s$. With $s'=0$ the output is a literal or constant:
$n+2\le a$ functions. The number of functions computed with at most $s$ gates is at most
$2^{2^{\ell+1}}\big(a+\sum_{s'=1}^{s}a^{s'}\big)\le2^{2^{\ell+1}}a^{s+1}$, as $a\ge3$
(for $s\ge1$: $a+a\frac{a^s-1}{a-1}\le a^{s+1}$ is $2a^{s+1}+a^2-2a\le a^{s+2}$). Its logarithm
is at most $2^{\ell+1}+(s+1)(\log(17\ell)+\ell\log(n+s))$. For $s\le s_0<2^n$:
$\log(n+s)\le n+1$ and $\log(17\ell)\le\ell(n+1)$, so the second term is at most
$(s+1)\cdot2\ell(n+1)\le2^{n-1}-1$. As $\ell\le n-2$, $2^{\ell+1}\le2^{n-1}$. The total is
at most $2^n-1$: at most $2^{2^n}/2$ functions. $\square$

With $\ell=\lfloor n^{\beta}\rfloor$, $\beta<1$: most functions need about
$2^n/(4n^{1+\beta})$ gates. The hypothesis $\ell\le n-2$ is needed: with $\ell=n$, one
oracle gate computes any $f$. Computed check of the inequalities of the proof for
$4\le n\le60$, $2\le\ell\le n-2$ (pairs with $s_0\ge0$), and of the geometric bound for
$3\le a\le50$, $1\le s\le6$: `checks/R-01_lemmas.py`, part A, log
`checks/R-01_lemmas.log`. The proof does not rest on the script.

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
$\sum_v(\deg v-1)=n-1$. With $m=2$ this is the change of basis from $U_2$ to $B_2$.
(ii) Håstad's parity bound (row 11) does not survive oracle gates of fan-in
$m=\lfloor n^{\beta}\rfloor$ at depth $\lceil\log_mn\rceil$ (about $1/\beta$) when the
total oracle fan-in is not bounded: fewer than $n$ gates suffice. In unbounded fan-in
depth an AND of any fan-in is one level, so (u) and (a) agree here. The tree has total
oracle fan-in at least $n$, above the $n/(\log n)^{\omega(1)}$ of CHOPRS Prop. 51. No
conflict with Prop. 51.

**Lemma R (the oracle-language reading is uninformative for one function).** Let $f$ be
on $n$ bits and let a circuit model allow gates for a fixed oracle language $A$. If
$A\cap\{0,1\}^n=f^{-1}(1)$, one gate over the inputs computes $f$. So no lower bound
for $f$ above one gate survives every oracle language; under the reading of B-030 the
relativization test for a non-uniform bound is the locality test at $\beta=1$. *Proof.*
Immediate. $\square$

**Lemma L4 (sketch: two local formulas from OPS19; unverified).** CHOPRS Prop. 64
(M-06 Table 2B, row [43]): for every $\beta>0$ and constructive $s\le2^{\beta n}$,
$\mathsf{Gap\text{-}MKtP}\in[N,\mathrm{poly}(s),1]\text{–}\mathsf{Formula}\text{-}
\mathsf{XOR}[N\cdot\mathrm{poly}(s)]$, stated by inspection, no proof. An XOR leaf reads
at most $N$ distinct inputs. Replacing it by a $B_2$-formula of at most $N$ leaves, or by
a De Morgan formula of at most $\frac98N^2$ leaves (K-03a, Ta-1 proof), gives oracle
formulas of size $N^{2+O(\beta)}$ over $B_2$ and $N^{3+O(\beta)}$ over $U_2$, with oracle
fan-in $N^{O(\beta)}$ and adaptivity 1. These sit just above the OPS19 thresholds
$B_2$-$\mathsf{Formula}[N^{2+\varepsilon}]$ and $U_2$-$\mathsf{Formula}[N^{3+\varepsilon}]$
for $\beta$ small against $\varepsilon$. **Unverified:** that the gap problem of
Prop. 64 is the problem of the A.1 thresholds ($\mathsf{MKtP}[2^{\beta n}]$, "informal"
in A.1); how A.1's "$\varepsilon$" and Prop. 64's "$\mathrm{poly}(s)$" compare; that a
Formula-XOR leaf is an XOR of distinct inputs. If it stands, it places a locality wall
at the quadratic ($B_2$) and cubic ($U_2$) thresholds for this problem.

## 3. The wall that stops each row

"Stops" means: the files name a reason why the method gives nothing above the cost of
column 5. I name the wall only where a file supports it.

| Row | Wall, if the files allow naming one | Evidence |
| --- | --- | --- |
| 1 Counting | **none of the three**: the stop is explicitness. Counting survives oracle gates (R0, L1) and relativizes along Kannan's route (derived); it is "presumably not" natural (RR p. 6) | rows 1, 2b |
| 2a Hierarchy | **relativization**, at the level of a fixed polynomial with linear-size uniform circuits. My reading of Thm 19, derived: a relativizing proof cannot show that $\mathsf{TIME}[n^k]$ has a language without $O(n)$-size logspace-constructible circuits | MW17 Thm 19 (M-07): an oracle under which $\mathsf{TIME}[n^k]$ has $O(n)$-size logspace-constructible oracle circuits; Santhanam, Williams relativizing (M-07) |
| 2b Collapse and counting | relativization: **derived only**; the oracle is to be sourced | Z-06-A2; B-037 |
| 2c Alternation trading | **not determined from the files**: the recorded stop is a limit theorem for the rules R0 to R2 (Buss, Williams), which is none of the three walls as recorded; relativization not determined | Z-06 row 4; B-032 |
| 3 Gate elimination | **not determined from the files**. Candidates recorded: a conditional natural-proofs limit for effective measures, whose source says its measures "are not known to be effective"; GHKK's gadget limit, which does not reach Li, Yang's bridge (derived). CDJ: no barrier is known to apply | R-02 N20 row; Z-06-A2 (2) |
| 4a Nechiporuk, formulas | **naturalness** (Bogdanov's $\oplus$-natural barrier at super-quadratic size, unconditional; not quasipolynomial-size natural). **Locality**: the method survives (HR); a matching local formula near $N^2$ is Lemma L4, a sketch | R-02 item 7; K-05-PA 2.4; Section 2 |
| 4b Nechiporuk, BPs | **not determined from the files**: LSTU p. 6 say the natural-proofs barrier "does not seem to address" this threshold | R-02 item 7 |
| 5 Khrapchenko | **none of the three as recorded**: the stop is a limit of the measure ($s_0s_1$, $C_0C_1$, convexity). The bound does not survive oracle gates (L2), so locality does not stop it | K-05-PA 5.1 item 6; R-02 item 6; Lemma L2 |
| 6 Shrinkage | **locality**, at frontier D: the shrinkage bounds localize (Thm 48), and $\mathsf{MCSP}[2^{\sqrt n}]$ has $\mathsf{GapAND}_{O(N)}$-$\mathcal O_{N^{o(1)}}$-formulas of size $N^2$ below the threshold $N^{2.01}$ (Thm 48 (1); M-06 Table 2A); at cubic size for OPS19's problem only by Lemma L4 (sketch). **Naturalness**: located at $n^{2+\varepsilon}$ for the black-box notion (FLY), not above cubic for RR's notion (no source found; open search record) | M-06 Sections 2, 3; R-02 item 7 |
| 7 Karchmer, Wigderson | **locality**, exact, for certifying $H(t)$ on iterated composition: K-05 Corollary M (proved), $\ell=\lfloor\log n\rfloor$, $w=c\log\log n$. It says nothing on $D(T_N)$ (K-05 4.1, "What Corollary M does not say") | K-05 4.1 |
| 8a, 8b Depth reductions | not a lower-bound lemma; they move a target. 8b carries a naturalness wall at $2^{n^{c/(d-1)}}$ (LSTU, unrefereed) | M-08-PA 3.3 |
| 9 Hopcroft, Paul, Valiant | not determined: nothing recorded | — |
| 10 Impagliazzo, Paturi, Saks | for parity: **the target's own upper bound** (Paturi, Saks, $\theta=\phi$). As a method: **naturalness**, located at $n^{1+O(\phi^{-d})}$ wires for the black-box notion if $\mathsf{TC}^0$ PRFs exist; for large $d$ this is above the IPS reach $n^{1+\Theta((1+\sqrt2)^{-d})}$ (arithmetic from $\nu_d\in\Theta((1+\sqrt2)^d)$; M-02 marks the exponent form a scout's reading), so the gap is not explained by the files. Locality does not stop it (it does not survive) | M-02 Section 4; R-02 items 5, 7; M-06 Section 4 |
| 11 Switching lemma | for parity: **the target's own upper bound** (tight). As a method: **naturalness** (LSTU, unrefereed: $2^{n^{c/(d-1)}}$ from $\mathsf{NC}^1$ PRFs; $2^{n^{7/(d-5)}}$ unconditional for $\mathsf{AC}^0$-natural proofs); **locality** at frontier E, for the random-restriction technique of Prop. 51 (not stated for the switching lemma as such): $(n-k)$-$\mathsf{Clique}\in(\mathsf{AC}^0_d)^{\mathcal O}[m^{1+\varepsilon_d}]$ with one oracle gate of fan-in $O((\log n)^{4C})$ (CHOPRS Prop. 51; M-06 Table 2A) | M-08-PA 3.3, 4.1; M-06 |

## 4. Hypothesis X2, as far as the table goes

X2 (charter): every proved cost-to-structure lemma stops at one of the walls locality,
naturalness, relativization, and the wall can be named. Refuted by: a lemma whose reach
none of the three limits; or a lemma that passes all three tests above linear size for
circuits, or above cubic size for De Morgan formulas. My reading, derived; no overall
verdict.

| Row | Against X2 | Candidate refuter? |
| --- | --- | --- |
| 1 Counting | speaks against, mildly: what stops counting is explicitness, not one of the walls; but counting is not a cost-to-structure lemma for an explicit function | no: counting reaches no explicit function; its explicit form (2b) is fixed-polynomial |
| 2a Hierarchy | fits (relativization, with an oracle in print) | no |
| 2b Collapse | fits if the derived relativization stands | no |
| 2c Alternation trading | open; it speaks against X2 if relativization is shown not to stop it, since the recorded stop (Buss, Williams) is a limit of the rules | **candidate of the first kind**, pending the relativization question of B-032 |
| 3 Gate elimination | open | **candidate of the first kind**: CDJ state that none of the barriers is known to apply. Not of the second kind: the reach is linear, not above |
| 4a Nechiporuk, formulas | fits (naturalness in Bogdanov's sense; locality survives) | no |
| 4b Nechiporuk, BPs | open (LSTU: the barrier "does not seem to address" it) | open |
| 5 Khrapchenko | speaks against: the recorded stop is a limit of the measure; it does not localize (L2); no source calls it natural by name | **candidate of the first kind**. Not of the second: quadratic, below cubic |
| 6 Shrinkage | fits (locality at frontier D; naturalness below cubic) | no. Not above cubic |
| 7 Karchmer, Wigderson | fits for the composition route (K-05 Cor. M) | no |
| 8a, 8b | not lemmas of the kind X2 speaks of (reductions) | no |
| 9 HPV | open (nothing recorded) | open |
| 10 IPS | fits weakly: a naturalness wall is located above the reach; for parity the stop is parity's own upper bound, which is none of the walls | open: whether "the target is easy" counts as a wall is for R-04 |
| 11 Switching lemma | fits (naturalness, unrefereed source; locality at frontier E); for parity the stop is again the target's own upper bound | no |

**Second kind of refuter** ("passes all three tests above linear size for circuits, or
above cubic size for De Morgan formulas"): no row has a recorded reach above linear size
for general circuits or above cubic size for De Morgan formulas (column "best bound").
So no row can be a refuter of the second kind (derived from the table).

**A recurring stop that X2 does not name.** In rows 5, 10 and 11 the bound is proved for
parity and is tight or nearly tight for parity (K-03a; M-02; M-08-PA 4.1). The stop
there is the target's own complexity. LSTU p. 3 (unrefereed; M-08-PA 4.1): "The
challenge is to prove a stronger lower bound for some other explicit function." Whether
this is a fourth wall or a case of the others is for R-04.

## 5. What is missing for a complete table: proposed scout issues

In order of how many cells each would fill (my estimate).

1. **Relativization of circuit lower-bound techniques.** Read Wilson, "Relativized
   circuit complexity" (located, not opened: K-05-PA Section 7), the journal version of
   Aehlig, Cook, Nguyen, and whatever states an oracle form of rows 3 to 6, 10, 11.
   Fills the relativization column of six rows, or shows it has no standard sense there.
2. **Wegener 1987, the formula and depth chapters** (copy in `sources/pdf/`, ECCC):
   Nečiporuk's bound (formulas over $B_2$; branching programs), Khrapchenko's bound,
   Subbotovskaya and Andreev, and any depth reduction. Fills the statement cells of rows
   4a, 4b, 5, 6, and possibly 8a, with the classical sources' own parameters.
3. **Hopcroft, Paul, Valiant 1977** (J. ACM): the theorem with parameters, its pebbling
   lemma, what limits it, whether it relativizes. Fills row 9, now empty.
4. **Locality of gate elimination.** Does a gate-elimination bound survive gates of
   fan-in $n^{\beta}$ (start: HR Thm 1 on circuits with medium fan-in, K-05-PA 2.4;
   GHKK's framework)? Fills the locality cell of row 3 and decides its X2 entry.
5. **Relativization of alternation trading**: does Williams 2008 or Buss, Williams 2015
   say; the query-tape point of B-032. Decides row 2c.
6. **Karchmer, Wigderson 1990** (issue K-01, open): the theorem in the source, the
   monotone ST-CONN bound, and what the source says about limits. Row 7.
7. **Valiant 1977 and Calabro 2008** (Valiant: no open copy, for the owner), GKW
   Section 2: the model of row 8a and any statement on locality or naturalness.
8. **The refereed version of LSTU**, if any: rows 8b and 11 rest on an unrefereed
   preprint for the naturalness wall.
9. **Kannan 1982** (for the owner): row 2b, and the oracle that stops it.
10. **Lemma L4 against the source**: read CHOPRS A.1 and Prop. 64 for the OPS19 rows
    and check the three unverified points. Rows 4a and 6.

## 6. Status of each cell class, and what an audit must check first

| Cell class | Status |
| --- | --- |
| Quotations of audited sheets (most cells) | as the sheet: sourced (with the sheet's read depth), or proved (K-04, K-05 listed statements). Marked where the sheet marks a reading, a doubt, "as the paper reports", "unrefereed" |
| Cells resting on derived statements of other files (Z-06 row 1 $d$-form and gadget repair; B-030, B-037 oracle tests; K-05 Lemma C lower bound) | derived, as there |
| Lemmas L1, L2, R and their consequences | derived (this run) |
| Lemma L4 | derived sketch, three points unverified |
| Arithmetic cells ($n^{2-\beta}/\log n$; $(3-o(1))\log n$) | derived |
| Section 3 (walls) and Section 4 (X2) | derived: my reading of the recorded statements |
| Cells "to be sourced" | open |

**An audit should check first:**
1. That every quoted cell matches its file and place: in particular rows 4a, 6, 10, 11
   against R-02 items 6 and 7 (their words, marks and scope), and rows 6, 10, 11 against
   M-06 Sections 3, 4 and Table 2A.
2. Lemma L1: the count, and the condition $\ell\le n-2$.
3. Lemma L2 and its consequence (i): that Khrapchenko's lemma, as a lemma, fails with
   oracle gates; and consequence (ii) against CHOPRS Prop. 51.
4. Lemma L4: the three unverified points; whether it may stand in Section 3 at all.
5. The wall assignments of Section 3 for rows 4a, 6, 10: whether a wall located above
   the reach may be called the wall that stops the row.
6. That no cell states as known what no file records.

## Not verified

- Every statement taken from the files is taken as the file records it; I opened no
  source. Where a file marks a reading, a doubt or an unrefereed source, the mark is
  carried at the cell.
- Row 2a: MW17 p. 8:3 is "as the paper reports" (time hierarchy and simulation sizes);
  Santhanam, Williams not read by anyone here.
- Row 2b: Kannan read only in an exposition (Z-06).
- Row 3: Li, Yang Section 4.1 not read by anyone here (Z-06-A2).
- Row 4b: the AK10 sentence on width-5 branching programs is AK10's report; Nečiporuk
  1966 and Razborov 1991 not opened.
- Row 7: Karchmer, Wigderson's theorem is KRW's citation (K-02); the $(3-o(1))\log n$
  is my arithmetic from Lemma D and row 6.
- Row 8a: GKW Section 2 (model) and Valiant 1977 not read; Vi09 Theorem 25 read in text
  only (M-08-PA).
- Rows 8b, 11: the naturalness walls rest on LSTU, unrefereed.
- Row 10: the constant 11 for unlayered circuits (M-02's doubt).
- Lemma L4: three points listed in Section 2.
- Lemmas L1 and L2: the script checks finite ranges only; the proofs are the evidence.

Search for prior statements of Lemmas L1, L2, R: not done in this run (no scout run
preceded this builder run on these lemmas). They are routine; I claim nothing about
whether they are in print.
