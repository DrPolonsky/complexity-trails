# T-06. The kernel and cokernel table beyond the two-element field

Builder, first run, 7 Dec 2026; reworked in the second builder run, 7 Dec 2026, after
the first audit (`ledger/2026-12-07-T-06-auditor-1.md`, verdict fail). Answers Q6 of
`STATE.md`. The changes of run 2 are listed in §9. The rework was audited:
`ledger/2026-12-07-T-06-auditor-2.md` (pass, three minor defects n1 to n3). T-08
builder run 2, 7 Dec 2026, corrected n1 to n3; those changes are listed in §10 and are
not audited.

Status claimed for the table as a whole: **conjectured**. Single cells carry their own
mark:
- **[S]** sourced: statement read in the full text, with page; read depth given in §1.
- **[S2]** sourced at second hand: a source read in full reports it; the primary
  source was not opened.
- **[D]** derived here: the argument is in §4, gaps named there. Not audited.
- **[C]** conjectured: evidence and refuter given.
- **[O]** open: what is known is given.
- **S + D**: the source statement is read in full text; a step that places it in the
  cell (row placement, change of encoding) is derived here.

Computation:
- `checks/T-06_table_checks.py`, log `checks/T-06_table_checks.log` (run 1, six checks,
  all pass; unchanged in run 2). They support Lemmas A and B and Propositions R2 and T2
  on small cases. **C6 is not evidence for Proposition T** (audit m1): it computes the
  boundary map, and its last four lines are hard-coded.
- `checks/T-06_rework_checks.py`, log `checks/T-06_rework_checks.log` (run 2, five
  checks R0–R4, all pass). R1 supports §4.9 (D1), R2 supports §4.6 (D2), R3 computes
  Proposition T directly, R4 supports the embedding of §4.6. R1 tests only groups
  already written as products of prime-order factors: each group is given as a list of
  primes, and the arithmetic is componentwise. So for Lemma S it is close to a
  tautology (second audit, n3). Cyclic and other non-split presentations are tested by
  the second audit's check Y1 (`checks/audit2_T-06_independent.py`, log beside it).

The computations prove nothing about logics.

## 0. The answer to Q6 in brief

- **FPC.** Row 3 fails over every non-trivial finite abelian group [S + D: ABD Thm 9;
  the row-3 placement is derived in §4.10; the change of encoding is not written
  out]. Row 2 fails over
  $\mathbb Z_{2^k}$ and over every group of even order [D, conditional on Proposition U].
  Over $\mathbb Z_p$, $p$ odd, row 2 is **conjectured** to fail; no source supplies the
  hard instances. Rows 1 and 4 behave as over $\mathbb F_2$ [D].
- **Rank logic.** Over $\mathbb Z_p$ it decides rows 1 to 3 with $\mathrm{rk}_p$ [S:
  Holm, Thm 4.12(i)]. Over a fixed group of squarefree exponent it decides every system,
  row 3 included, one prime-field coordinate at a time [D, §4.9]. Over
  $\mathbb Z_{p^k}$ it decides **row 2** with $\mathrm{rk}_p$ alone, by lifting digit by
  digit [D]. **Row 3** is where it fails: over the class of all rings $\mathbb Z_{2^i}$
  the CFI query is not definable with rank operators over all primes, even over ordered
  base graphs (Lichter 2023, Thm 68) [S as a statement]. That this is a row-3 failure
  for linear systems rests on Lichter's translation (p. 2), whose systems and their
  row are not checked. For a fixed ring
  $\mathbb Z_{p^k}$, $k\ge2$, and for a fixed group with an element of order $p^2$, row 3
  is open.
- **Rank over other primes.** Over $\mathbb Z_p$ and over $\mathbb Z_{p^k}$, rank
  operators over primes $r\ne p$ alone do not decide row 3 [D, §4.6, built on Pakusa's
  thesis, Thm 4.21(a), (b), Lemmas 4.35, 4.36]. On classes that satisfy conditions (I)
  and (II) (abelian $p$-group automorphisms, orbits ordered in FPC) they add nothing to
  FPC [S: Pakusa Lemmas 4.22 and 4.25 = GP Lemmas 4 and 7]. The CFI classes $K_p$ over
  $\mathbb F_p$ satisfy (I) and (II) [S: Pakusa Lemma 4.34]. Lichter's CFI structures
  over $\mathbb Z_{2^i}$ do too, by the proof of his Lemma 23 (p. 17) [S, proof text].
  For CFI structures over $\mathbb Z_{p^k}$, $p$ odd, $k\ge2$, condition (II) is not
  checked.
- **CPT.** It decides row 3 on CES instances over $\mathbb Z_{p^k}$ (Abu Zaid and
  others, Thm 14) [S]. It defines the CFI query over $\mathbb Z_{2^i}$ for totally
  ordered base graphs (Lichter p. 2; proof via Thm 68) [S as a statement]. In general it
  is open, as over $\mathbb F_2$.
- **The difference between $\mathbb Z_{2^i}$ and $\mathbb Z_2$.** The twist group is
  $\mathbb Z_{2^q}$, not $\mathbb Z_2$. The pair that Lichter shows inseparable differs
  by $2^{q-1}$. That is the element of order 2, and for $q\ge2$ it lies in
  $2\cdot\operatorname{coker}$ [D, one line; computed R3]. Twists outside
  $2\cdot\operatorname{coker}$ are seen by $\mathrm{rk}_2$ after reduction mod 2 [D,
  sketch; stated as a remark without proof by Pakusa p. 109 for $\mathbb Z_4$]. The
  kernel of the linear systems behind Lichter's statement on p. 2 is **not computed**
  here, because the translation is not given there. For the $\mathbb Z_{2^q}$ form of
  Pakusa's system (§4.6) the kernel is $\mathbb Z_{2^q}^{|E|}$, of exponent $2^q$, so not
  an $\mathbb F_2$-space [D, §4.6; computed R2 for $\mathbb Z_4,\mathbb Z_8$].

## 1. Sources

Identifiers resolved this run on Crossref, or on the arXiv abstract page, as stated.
Title, authors and year were compared each time. Pages are those of the copy read.

**L. Lichter, *Separating rank logic from polynomial time*.** J. ACM 70(2) (2023),
doi 10.1145/3572918. Crossref gives this title, author Lichter, J. ACM vol. 70 no. 2,
pp. 1–53, issued 25 Mar 2023. arXiv 2104.12999: the abstract page lists this title,
the author, and doi 10.1145/3572918. Copy read: arXiv **v5** (14 Aug 2023),
`sources/pdf/Lichter-2021-separating-rank-logic-arXiv2104.12999.pdf`. Whether v5
equals the J. ACM text was not checked.
Read in full text: abstract and Section 1 (pp. 1–5); Section 2 (p. 5); Section 3
(pp. 6–7); Section 4 (pp. 8–9); Section 5 up to Def. 7 (pp. 9–11); Section 5.4 with
Def. 22 and Lemma 23 and its proof (pp. 16–17); Lemmas 65 and 66, Theorems 67 and 68
with proofs, and Section 11 (pp. 59–61); the reference list. Not read: Sections 6–9,
the blurrer constructions (only statement lines seen by term search). The proofs of
Lemma 58 and Theorem 67 rest on them, so the main theorem is **sourced as a statement**.
Its proof was not checked.
- p. 1, abstract: the isomorphism problem for CFI graphs over $\mathbb Z_{2^i}$ is not
  definable in rank logic, even when the base graph is totally ordered. CPT defines it.
- p. 2: rank logic with $\mathrm{rk}_p$ defines the CFI query over $\mathbb F_2$ (via
  the linear system). Over $\mathbb F_p$ there are $p$ non-isomorphic CFI graphs per
  base graph. The uniform rank operator defines the CFI query over all prime fields.
  The paper also states: "As for $\mathbb F_2$, the isomorphism problem for CFI graphs
  over $\mathbb Z_{2^i}$ can be translated to a linear equation system over
  $\mathbb Z_{2^i}$". It concludes that solvability over finite rings, with the ring
  part of the input, is not rank-definable. No numbered lemma gives the translation
  (term search for "equation").
- p. 4: solvability over prime-power fields is definable in rank logic, citing Holm's
  thesis (now read: Holm Thm 4.12(ii) [S], statement only). It is "conceivable" that
  rank operators over prime-power fields also fail
  on $\mathbb Z_{2^i}$.
- pp. 6–7, Section 3 (the definitions used here). IFP+R is IFP+C with the uniform rank
  operator $\mathrm{rk}(\bar x,\bar y).(s,t)$. The term $t$ gives $p$, and the value is
  the rank over $\mathbb F_p$ of the $A^k\times A^k$ matrix $s$ taken mod $p$ (0 if
  $p$ is not prime). $\mathrm{IFP{+}R}_\Omega$ has one operator $\mathrm{rk}_p$ for each
  $p\in\Omega$, with the prime fixed in the formula. Theorem 1 (citing Abu Zaid and
  others): CPT captures Ptime on $q$-bounded structures with abelian colours. Theorem 2
  (citing Pakusa's thesis): the same for structures with ordered abelian colours.
- p. 9, Lemma 3 (citing Dawar and Holm 2012). If Duplicator wins the invertible-map game
  $M^{m,k,\Omega}$ for every $k,m,\Omega$ on pairs separated by $P$, then $P$ is not
  IFP+R-definable. The paper notes that it is open whether this game is strictly finer
  than the rank game.
- pp. 9–10, Section 5: gadgets $A_x=\{\bar a\in\mathbb Z_{2^q}^{N(x)}:\sum\bar a=0\}$;
  twists $g\colon E\to\mathbb Z_{2^q}$; $\mathrm{CFI}_{2^q}(G,g)\cong\mathrm{CFI}_{2^q}(G,f)$
  iff $\sum g=\sum f$ ("well-known", stated without proof), so there are $2^q$ classes.
  Lemma 5: $\mathrm{Aut}$ is an abelian 2-group.
- pp. 16–17, Lemma 23. On $\mathrm{CFI}^\omega_2(K)$ every IFP+R formula is equivalent
  to an $\mathrm{IFP{+}R}_{\{2\}}$ formula. The proof uses Grädel and Pakusa: their
  translation needs abelian $p$-group automorphisms and $k$-orbits ordered in IFP+C,
  and "is not specific to $\mathbb F_2$ but generally for $\mathbb F_p$ whenever
  $p\notin\Omega$ and $p$ is the characteristic of the CFI structures". The proof then
  asserts that the arguments work for CFI structures over $\mathbb Z_{2^q}$ too. So the
  collapse of rank over odd primes is in the **proof** of Lemma 23, not in its
  statement (audit m4). Re-read in run 2: the statement and the first two paragraphs of
  the proof (pp. 16–17).
- p. 60, **Theorem 67.** There is a class $K$ of ordered base graphs such that, for all
  $k,m$, some $G\in K$ and some $q$ give
  $\mathrm{CFI}_{2^q}(G,f)\equiv^{2k+m,k,\{2\}}_M\mathrm{CFI}_{2^q}(G,g)$ whenever
  $\sum g=\sum f+2^{q-1}$. **Theorem 68:** there is a class of structures on which
  IFP+R $<$ Ptime and CPT $=$ Ptime. Here $q$ depends on $k$.
- pp. 60–61, Section 11. The blurrers need rings $\mathbb Z_{2^i}$ with $i>2$ for higher
  arity. Experiments "indicate" that CFI graphs over $\mathbb Z_4$ could be
  distinguished in the $k$-ary game for $k>1$. Whether the CFI query over $\mathbb Z_4$
  is rank-definable "remains an open question". The construction applies to all
  linear-algebraic operators over finite fields (citing Dawar, Grädel, Lichter).

**D13. Dawar, Grädel, Holm, Kopczyński, Pakusa, *Definability of linear equation
systems over groups and rings*.** LMCS 9(4:12) 2013, doi 10.2168/LMCS-9(4:12)2013.
Crossref: this title and the five authors, issued 14 Nov 2013. arXiv 1204.3022 (checked
in T-05). Copy: `sources/pdf/Dawar-Graedel-Holm-Kopczynski-Pakusa-2013-linear-equations-groups-rings-arXiv1204.3022.pdf`,
which carries the LMCS page heads. Read in full text: abstract; Introduction (pp. 2–3);
§1.1 to the end of §1.2 (pp. 3–6); §2 up to the proof of Thm 2.1 and the statement of
Thm 2.2 (pp. 6–9); the statements of Thm 3.5, Lemma 3.6 with the paragraph before it,
Cor. 3.7, the opening of §4 (pp. 12–15), Cor. 4.2 (p. 16), Thm 5.6 (p. 22); §6
(p. 25). Proofs not read beyond the parts named.
- pp. 5–6: three encodings of a system as a structure. (i) Over a group: $A\in\{0,1\}^{I\times J}$,
  $b\in G^I$, with the group in the structure (vocabulary $\tau_{\text{les-g}}$).
  (ii) Over a ring in the structure ($\tau_{\text{les-r}}$), optionally with an order on
  the ring. (iii) Over a fixed ring $R$, with relations $A_r,b_r$ for $r\in R$
  ($\tau_{\text{les}}(R)$). Equations and variables are unordered.
- Def. 1.1 (p. 4): $L$-many-to-one reduction (an $L$-interpretation) and $L$-Turing
  reduction (definability in $L$ with the Lindström quantifiers of the target).
- p. 6 and Fig. 1: by Atserias, Bulatov, Dawar, FPC defines solvability over no class of
  finite groups or rings. Over a non-abelian group solvability is NP-complete.
- **Thm 2.1** (p. 7): $\mathrm{Slv}_{\mathrm{CR}_\le}\le_{\mathrm{FP}}\mathrm{Slv}_{\mathrm{CycG}}$:
  ordered commutative rings reduce to cyclic groups. **Thm 2.2** (p. 9):
  $\mathrm{Slv}_{\mathrm{AG}}\le_{\mathrm{DTC}}\mathrm{Slv}_{\mathrm{CR}}$. **Thm 2.4**
  (p. 10): general rings reduce to commutative rings by DTC. **Thm 3.5** (p. 12):
  $\mathrm{Slv}_{\mathrm{CR}}\le_{\mathrm{FO\text{-}T}}\mathrm{Slv}_{\mathrm{LR}}$, by
  splitting into local summands. p. 13: the natural order of $\mathbb Z_{p^n}$ is
  FP-definable. Lemma 3.6 orders $k$-generated local rings in FP. **Cor. 3.7** (p. 14):
  $\mathrm{Slv}_{\mathrm{LR}_k}\le_{\mathrm{FP\text{-}T}}\mathrm{Slv}_{\mathrm{CR}_\le}\le_{\mathrm{FP}}\mathrm{Slv}_{\mathrm{CycG}}$.
- **Cor. 4.2** (p. 16): for a fixed **commutative** ring $R$ of characteristic $m$
  (§4.1, p. 15, fixes $R$ so), the classes reducible to $\mathrm{Slv}(R)$
  (quantifier-free, FO, FO-Turing) equal those reducible to $\mathrm{Slv}(\mathbb Z_m)$.
  Run 2 re-read p. 15 from the opening of §4.1 to the end of the proof of Lemma 4.1 and
  the statement of Cor. 4.2 (p. 16).
- **Thm 5.6** (p. 22): the inverse of an invertible matrix is FPC-definable (1) over
  commutative rings with a linear order, and (2) over rings that split into
  $k$-generated local rings. p. 21: over finite fields this is due to Blass, Gurevich,
  Shelah 2002 [S2]. Run 2 re-read the statement of Thm 5.6 (p. 22) in full text.
- §6 (p. 25): it is open whether solvability reduces to groups of prime order, which
  would make solvability logic a fragment of rank logic. It is also open whether
  solvability operators express rank over fields.

**ABD. Atserias, Bulatov, Dawar, *Affine systems of equations and counting infinitary
logic*.** TCS 410 (2009), doi 10.1016/j.tcs.2008.12.049. Crossref: this title, the
three authors, April 2009. Copy: Newton Institute preprint NI07002,
`sources/pdf/Atserias-Bulatov-Dawar-2007-affine-systems-Newton-preprint-NI07002.pdf`.
Read this run: pp. 4–8 by term search, and the statement and four-line proof of
**Thm 9** (p. 7) in full. Reported in the audited note T-05, §3.3: Thm 9 says that for
every non-trivial finite abelian $G$, $\mathrm{CSP}(E_{G,3})$ is not definable in
$C^\omega_{\infty\omega}$. The witnesses are $E_0H^u$ (solvable) and $E_aH^u$, $a\ne0$
(not solvable, Lemma 5), over a 3-regular $H$ of large treewidth, and they are
$C^k$-equivalent (Lemma 7). T-05 derives that the solvable instance has as many
solutions as the cycle space of $H$ over $G$: its kernel is non-trivial. In the
repository's record, Thm 22 and Cor. 23 of this paper as printed lack a hypothesis
(`ledger/CHECKPOINTS.md`). Thm 9 is not affected as far as this run read.

**GP. Grädel, Pakusa, *Rank logic is dead, long live rank logic!*** J. Symb. Logic 84(1)
(2019) 54–87, doi 10.1017/jsl.2018.33. Crossref: this title, the two authors, March
2019. Copy: arXiv 1503.05423**v1**, `sources/pdf/Gradel-Pakusa-2015-rank-logic-is-dead-arXiv1503.05423v1.pdf`.
Read in full text: abstract, §1 (pp. 1–3); Theorems 1–3 with the proofs of 1 and 2,
conditions (I)–(II) and Lemma 4 (pp. 7–8); Lemma 5 with proof (p. 9); the system
before Lemma 18, and Lemma 18 with proof (pp. 18–19). Other lemmas: statements located
only.
- p. 2: rank operators define solvability over finite fields via
  $\mathrm{rk}(M)=\mathrm{rk}(M\,|\,b)$, citing Dawar, Grohe, Holm, Laubner 2009 [S2;
  the statement is now read in Holm, Thm 4.12(i) and Lemma 4.15, and Pakusa p. 36].
  They define the CFI query and multipede isomorphism, and FPR captures Ptime on
  structures of colour class size two.
- **Thm 3** (p. 7): for each prime $q$ there is a class $K_q$ with (a)
  $\mathrm{FPS}_\Omega=\mathrm{FPC}$ for $q\notin\Omega$; (b) $\mathrm{FPR}_\Omega=\mathrm{FPS}_\Omega$
  for all $\Omega$; (c) FPC $<$ Ptime; (d) $\mathrm{FPS}_q=$ Ptime. Thm 1: different
  sets of primes give different logics. Thm 2: $\mathrm{FPR}<\mathrm{FPR}^*\le$ Ptime.
- Conditions (I)–(II) (p. 8): automorphism groups are abelian $q$-groups, and orbits of
  $\ell$-tuples are ordered by an FPC formula. **Lemma 4:** these imply
  $\mathrm{FPS}_\Omega=\mathrm{FPC}$ for $q\notin\Omega$.
- **Lemma 5** (p. 9): if $Mx=1$ over $\mathbb F_p$ is solvable and $\Gamma$ is a
  $q$-group, $q\ne p$, then some solution is fixed by $\Gamma$. The number of solutions
  is a power of $p$ and orbits have $q$-power size.
- pp. 18–19: for $A=\mathrm{CFI}_q(G,\vec d)$ over an ordered base graph, an
  FO-definable system over $\mathbb F_q$. **Lemma 18:** it is solvable iff
  $\sum\vec d=z$.
- Read in run 2, full text: the statement of **Lemma 7** (p. 9): if $K$ satisfies (I)
  and (II), then $\mathrm{FPR}_\Omega=\mathrm{FPS}_\Omega$ on $K$ for all sets of primes
  $\Omega$. Conditions (III), (IV) and **Lemma 8** with its proof (p. 11): (III) and
  (IV) give $\mathrm{FPC}<\mathrm{FPS}_q=$ Ptime on $K$. The definition of $K_q$ (p. 15):
  $K_q=\{\mathrm{CFI}_q(G,\vec d)\}$ for $G$ in a class of ordered graphs with
  $\mathrm{con}\in\omega(1)$. These agree in content with Pakusa's thesis (below), which
  is the text used for the argument of §4.6.

**AZ. Abu Zaid, Grädel, Grohe, Pakusa, *Choiceless polynomial time on structures with
small abelian colour classes*.** MFCS 2014, LNCS 8634, doi 10.1007/978-3-662-44522-8_5.
Crossref: this title, the four authors, 2014. Copy: author copy,
`sources/pdf/AbuZaid-Graedel-Grohe-Pakusa-2014-CPT-small-abelian-colour-classes-MFCS-authorcopy-RWTH.pdf`;
pages are those of the author copy. Read: abstract, §1 to p. 2; §3 opening, Def. 6
(p. 8), the statement of Thm 14 (p. 10).
- **Def. 6.** A cyclic linear equation system (CES) over $\mathbb Z_d$, $d$ a prime
  power, is a system with a preorder on the variables. Each block carries a consistent
  "cyclic constraint" that fixes $v-w$ for all $v,w$ in the block.
- **Thm 14:** solvability of CESs over $\mathbb Z_d$ is CPT-definable.
- Abstract: CPT captures Ptime on 2-bounded structures; multipede isomorphism is
  CPT-definable.

**DGL. Dawar, Grädel, Lichter, *Limitations of the invertible-map equivalences*.**
arXiv 2109.07218 v2 (authors checked in T-05). Read: **abstract only.** It states that
CFI structures over $\mathbb Z_{2^i}$ are not distinguished by $\equiv^{IM}_{k,P}$ for the
set $P$ of all primes. Hence no extension of fixed-point logic by linear-algebraic
operators over fields captures Ptime.

**Holm. B. Holm, *Descriptive complexity of linear algebra*, PhD thesis, University of
Cambridge, 2010.** Read in run 2. No DOI or arXiv identifier was resolved in this run
(none checked online); the copy is the one from the supervisor's page,
`sources/pdf/Holm-2010-PhD-thesis-descriptive-complexity-linear-algebra-Cambridge-Dawar-page.pdf`.
The extracted text garbles digits; page numbers below are the printed ones, matched to
the PDF pages 66–71 by the running heads. Read in full text: §4.2 from its opening to
the start of §4.2.2 (printed pp. 58–63), that is, the encoding $\tau_{\text{sys}}$, the
statement of **Thm 4.12**, Cor. 4.13 and 4.14, Lemmas 4.15–4.18, Cor. 4.19,
Lemma 4.20 and the proof of Thm 4.12(i).
- Encoding (p. 59): a system is a three-sorted structure with sorts $I$, $J$ and a field
  $F$ with its operations; $A\subseteq I\times J\times F$, $B\subseteq I\times F$.
  $\mathrm{Solvable}_p$ is the class of solvable such structures over a field of
  cardinality $p$.
- **Thm 4.12** (p. 59): for each prime $p$, (i) $\mathrm{Solvable}_p$ is definable in
  $\mathrm{FOR}_p$; (ii) solvability over the non-prime fields of characteristic $p$ is
  definable in $\mathrm{IFPR}_p$.
- **Lemma 4.15** (p. 60, proof p. 61): for number terms $\alpha(\bar x,\bar y)$,
  $\beta(\bar x)$ of $\mathrm{FOR}_p$ there is an $\mathrm{FOR}_p$ sentence that holds in
  $\mathcal A$ iff the system $\mathrm{mat}(\alpha)\cdot x=\mathrm{mat}(\beta)$ over
  $\mathrm{GF}_p$ is solvable. The proof compares $\mathrm{rk}_p$ of the matrix with and
  without copies of the right side. This is the form used in §4.9.
- p. 58: solvability over $\mathrm{GF}_p$ is equivalent to $\mathrm{rk}(A)=\mathrm{rk}(A\,|\,b)$.

**Pakusa. W. Pakusa, *Linear equation systems and the search for a logical
characterisation of polynomial time*, Dissertation, RWTH Aachen, oral examination
7 Dec 2015.** Read in run 2. No DOI was resolved in this run. Copy:
`sources/pdf/Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-Pakusa16.pdf` (title
page checked: title, author, RWTH, date). The other file,
`...RWTH-publications-567588.pdf`, remains a bot-check page. Page numbers are the
printed ones (PDF page = printed page + 8). Read in full text:
- p. 13: CPT strictly extends FPC (stated, citing Blass, Gurevich, Shelah). This is a
  survey sentence, and the cited papers were not opened. Where it is used the mark is
  [S2] (second audit, n1).
- p. 14 (§1.4): solvability over fields of different prime characteristic does not
  reduce in FPC; this separates rank logic from Ptime.
- p. 36: rank decides solvability over every prime field via
  $\mathrm{rk}(M)=\mathrm{rk}(M\,|\,c)$; Holm extends this to all finite fields; how to
  define solvability over $\mathbb Z_4$ in rank logic is not clear.
- **§4.4, pp. 93–108**, all of it except p. 100, which gives no text in the extraction
  (probably the figure of the construction; not read): Thms 4.19–4.21 and the proofs of
  4.19 and 4.20; conditions (I)–(IV); **Lemma 4.22** with proof; Lemmas 4.23, 4.24;
  **Lemma 4.25** with proof; **Lemma 4.26** with proof; the construction of
  $\mathrm{CFI}_q(G,\vec d)$ (p. 99); Lemmas 4.27–4.29 with proofs; the class
  **$K_q$** (p. 103); Def. 4.30, Lemmas 4.31–4.34 with proofs; **Lemma 4.35** with its
  Duplicator strategy (pp. 106–107); the system (E 4.1)–(E 4.4) and **Lemma 4.36** with
  proof (pp. 107–108); Lemma 4.37.
  - **Thm 4.21** (p. 93): for every prime $q$ there is a class $K_q$ with (a)
    $\mathrm{FPS}_\Omega=\mathrm{FPC}$ on $K_q$ for $q\notin\Omega$; (b)
    $\mathrm{FPR}_\Omega=\mathrm{FPS}_\Omega$ on $K_q$ for all $\Omega$; (c)
    $\mathrm{FPC}<$ Ptime on $K_q$; (d) $\mathrm{FPS}_q=$ Ptime on $K_q$.
  - **$K_q$** (p. 103): for a class $\mathcal G$ of undirected, connected, ordered graphs
    with $\mathrm{con}(\mathcal G)\in\omega(1)$,
    $K_q=\{\mathrm{CFI}_q(G,\vec d):G\in\mathcal G,\ \vec d\in[q]^V\}$. (Connected: p. 99.)
  - **Lemma 4.35** (p. 106): if $\mathrm{con}(G)>k$, then
    $\mathrm{CFI}_q(G,\vec d)\equiv_{C^k}\mathrm{CFI}_q(G,\vec d^*)$ for all
    $\vec d,\vec d^*$.
  - **Lemma 4.36** (p. 108) = GP Lemma 18: the system (E 4.1)–(E 4.4), FO-definable in
    $\mathrm{CFI}_q(G,\vec d)$ (stated p. 108, not written out), is solvable iff
    $\sum\vec d=z$.
  - Lemma 4.34 (p. 106): $K_q$ satisfies (I) and (II).
- p. 109 (§4.5): whether $\mathrm{FPR}^*$ distinguishes CFI structures over
  $\mathbb Z_4$ is open. $\mathrm{FPR}^*$ distinguishes pairs that differ by a unit of
  $\mathbb Z_4$ "just consider the associated linear equation system modulo two": a
  remark, no proof.
- p. 135 (opening of Ch. 6): CFI structures over general abelian groups "turn out to be"
  structures with Abelian colours; a remark, no proof. p. 137: those of §4.4 are such
  structures "up to a CPT-definable preprocessing"; Def. 6.1 (p. 137).
- **Thm 6.13** (p. 158): CPT captures Ptime on the class $K_{\text{AC}}$ of structures with
  Abelian colours. Cor. 6.14, 6.15 (p. 158).
- Not read: Def. 5.1 and Thm 5.12, which the audit cites for 3.1 R3 CPT. They are not
  used below.

**Not opened (for the owner).**
- Dawar, Grohe, Holm, Laubner, LICS 2009 (rank logic, solvability over $\mathbb F_p$).
  Not needed now: Holm Thm 4.12(i) is read.
- Dawar and Holm, ICALP 2012 (the games).
- Blass, Gurevich, Shelah 1999 and 2002, for "CPT extends FPC" (read only as stated by
  Pakusa p. 13).

## 2. The setting

### 2.1 Systems as structures
Three encodings, from D13 pp. 5–6 [S], with unordered equations $I$ and variables $J$:
- over a fixed ring $R$ (here $\mathbb Z_p$ or $\mathbb Z_{p^k}$), with relations
  $A_r,b_r$ for $r\in R$;
- over a ring that is part of the structure, so that a single class contains all
  $\mathbb Z_{2^i}$ (Lichter's setting);
- over an abelian group $G$, with $A\in\{0,1\}^{I\times J}$ and $b\in G^I$, the group
  in the structure.

For a fixed $G$ I also use the fixed-group form, with a unary $b_g$ for each $g\in G$.
Over $\mathbb Z_m$ a ring system becomes a group system by writing $ax$ as
$x+\dots+x$ (D13 p. 8, end of the proof of Thm 2.1) [S]. A group system over
$\mathbb Z_m$ is a ring system with 0/1 coefficients. So ABD's group instances count as
ring instances; the change of encoding for a fixed ring is first-order (not written out).

### 2.2 Kernel and cokernel
Let $A$ act as $A\colon G^J\to G^I$, with $G=\mathbb Z_m$ or any finite abelian group.
Put $\ker A\le G^J$ and $\operatorname{coker}A=G^I/\operatorname{im}A$. The solution
set of $Ax=b$ is empty or a coset of $\ker A$. It is non-empty iff $[b]=0$ in
$\operatorname{coker}A$. This is as over $\mathbb F_2$, and the twist analogue is the
class $[b]\in\operatorname{coker}A$.

**Lemma B** [D; computed C2]. $|\ker A|\cdot|G|^{|I|}=|\operatorname{coker}A|\cdot|G|^{|J|}$.
So "trivial" keeps its meaning and the four rows of E2 still partition all systems.
For $|I|=|J|$, the kernel is trivial iff the cokernel is. Row 2 forces $|I|>|J|$, and
row 4 forces $|J|>|I|$.

**What replaces dimension.** Over $\mathbb Z_{p^k}$ (a principal ideal ring), Smith
normal form gives $A\sim\mathrm{diag}(p^{e_1},\dots,p^{e_r},0,\dots)$ with
$0\le e_i<k$ (standard algebra, not taken from the sources; D13 Lemma 4.3 gives a
Hermite form over chain rings, statement not read). Then
$$\ker A\cong T\oplus\mathbb Z_{p^k}^{|J|-r},\qquad
\operatorname{coker}A\cong T\oplus\mathbb Z_{p^k}^{|I|-r},\qquad
T=\textstyle\bigoplus_{e_i\ge1}\mathbb Z_{p^{e_i}}.$$
The torsion part $T$ is shared, and over a field it is $0$. A square matrix that is
singular mod $p$ has kernel and cokernel both non-zero and isomorphic. The class $[b]$
has an order $p^j$. It also has a **depth**: the largest $d$ with
$[b]\in p^d\operatorname{coker}A$. Over $\mathbb F_p$ only depth 0 or $[b]=0$ occur.

**Lemma A** [D; computed C1]. Over $\mathbb Z_{p^k}$, $\ker A=0$ iff
$\bar A=A\bmod p$ has trivial kernel over $\mathbb F_p$. For a fixed finite abelian
$G$ and integer $A$: $\ker(A\text{ on }G^J)=0$ iff $\bar A$ is injective over
$\mathbb F_p$ for every prime $p$ dividing $|G|$. Proof in §4.1.

### 2.3 The twist over $\mathbb Z_{2^q}$
Lichter's CFI structures (§1, L pp. 9–10) carry twists $g\colon E\to\mathbb Z_{2^q}$ on
edges. Gadget automorphisms at $x$ are the vectors $\bar a\in\mathbb Z_{2^q}^{N(x)}$
with $\sum\bar a=0$. They move twist values around the star of $x$.

**Proposition T** [D, §4.2; computed R3 in run 2, and by the audit's X4 and X5; C6 of
run 1 is not evidence for it]. For connected $G$,
$$H^1=\mathbb Z_{2^q}^E\big/\big\langle\text{zero-sum vectors on stars}\big\rangle\;\cong\;\mathbb Z_{2^q},$$
by $g\mapsto\sum_e g(e)$. This is the form of T-04 with $\mathbb Z_{2^q}$ in place of
$\mathbb Z_2$. With Lichter's classification (p. 10, stated without proof), the
isomorphism type of $\mathrm{CFI}_{2^q}(G,g)$ is the class of $g$ in $H^1$. The
automorphisms over $G$ form a cycle space over $\mathbb Z_{2^q}$, a group of exponent
$2^q$ (consistent with L Lemma 5; not derived here).

Lichter's inseparable pair (Thm 67) has classes that differ by $2^{q-1}$. This is the
unique element of order 2 in $H^1$, and for $q\ge2$ it lies in $2H^1$, since
$2^{q-1}=2\cdot2^{q-2}$ (computed R3, not hard-coded; the last lines of C6 were
hard-coded and are withdrawn as evidence).

## 3. The table

Rows as in `STATE.md` E2. Columns: FPC; rank logic with $\mathrm{rk}_p$ for the prime
$p$ of the ring ("own"); rank logic with operators $\mathrm{rk}_q$, $q\ne p$ only
("other"); CPT. "Decides" refers to solvability, "defines" to the solution. Arguments
for [D] cells are in §4. "Does not decide row $n$" means: no sentence of the logic
agrees with solvability on all systems of row $n$. A system's row depends only on its
matrix. Marks changed in run 2 are listed in §9.

### 3.1 $\mathbb Z_p$, $p$ odd (a field)

| Row | FPC | rank, own $p$ | rank, other $q$ | CPT |
| --- | --- | --- | --- | --- |
| 1. ker 0, coker 0 | defines the solution [S: D13 Thm 5.6(2), $\mathbb F_p$ is 1-generated local; D for $I\ne J$, §4.4] | the same | the same | the same [S2: FPC $\subseteq$ CPT, a survey sentence on Pakusa p. 13 citing Blass, Gurevich, Shelah; those papers not opened] |
| 2. ker 0, coker $\ne0$ | **[C]** does not decide (conjecture $U_p$, §5) | decides [S: Holm Thm 4.12(i); Pakusa p. 36]; defines the solution [D, §4.3, $k=1$] | **[O]** | **[O]** |
| 3. ker $\ne0$, coker $\ne0$ | does not decide [S + D: ABD Thm 9; row placement and encoding derived] | decides [S: Holm Thm 4.12(i)] | does not decide, for any set of primes $\Omega\not\ni p$ [D, §4.6, repaired in run 2; computed R2] | CES instances decided [S: AZ Thm 14]; in general **[O]** |
| 4. ker $\ne0$, coker 0 | always solvable; no single solution definable in general [D, §4.5] | the same | the same | the same |

### 3.2 $\mathbb Z_{p^k}$, $k\ge2$ fixed

| Row | FPC | rank, own $p$ | rank, other $q$ | CPT |
| --- | --- | --- | --- | --- |
| 1 | defines the solution [D, §4.4, from D13 Thm 5.6(2)] | the same | the same | the same |
| 2 | $p=2$: does not decide [D, §4.7, conditional on U]. $p$ odd: **[C]** | decides and defines [D, §4.3] | **[O]** | **[O]** |
| 3 | does not decide [S + D: ABD Thm 9] | **[O]**; $\mathbb Z_4$ stated open (L pp. 60–61; Pakusa p. 109). For $p=2$, twists outside $2H^1$ are seen [D, §4.8, sketch; for $\mathbb Z_4$ a remark without proof in Pakusa p. 109] | does not decide, for any $\Omega\not\ni p$ [D, §4.6 with the embedding $T_p$; computed R4]. On CFI structures over ordered bases it collapses to FPC: $p=2$ [S, proof text: L Lemma 23, p. 17, with GP Lemma 7]; $p$ odd [D with gap (II), §4.6] | CES instances decided [S: AZ Thm 14]. CFI over totally ordered bases: $p=2$ defined [S as a statement: L p. 2; Thm 68 states it for the class of Thm 67]; $p$ odd [S for Pakusa Thm 6.13; that these structures have Abelian colours is a remark without proof, p. 135]. In general **[O]** |
| 4 | as for $\mathbb Z_p$ [D, §4.5] | the same | the same | the same |

### 3.3 The class of all $\mathbb Z_{p^i}$, ring in the input

| Row | FPC | rank logic (uniform $\mathrm{rk}$, all primes) | CPT |
| --- | --- | --- | --- |
| 1 | defines the solution [D, §4.4, D13 Thm 5.6(1) with the FP order of $\mathbb Z_{p^n}$] | the same | the same |
| 2 | $p=2$: does not decide [D, conditional on U]. $p$ odd: **[C]** ($U_p$, §5.3) | decides and defines [D, §4.3, uniform form] | **[O]** |
| 3 | does not decide [S + D: ABD Thm 9] | **$p=2$: does not decide, even over ordered base graphs [S as a statement: L Thm 68 for the CFI query; for linear systems the statement on L p. 2. The translation, and the row of the systems it produces, not checked]**. $p$ odd: **[C]** the same (§5.3) | CFI over totally ordered bases, $p=2$: defined [S as a statement: L p. 2]; in general **[O]** |
| 4 | as above | the same | the same |

### 3.4 Finite abelian groups

| Row | FPC | rank logic | CPT |
| --- | --- | --- | --- |
| 1 | defines the solution [D, §4.4] | the same | the same |
| 2 | $|G|$ even: does not decide [D, §4.7, conditional on U]. $|G|$ odd: **[C]** | fixed $G$: $\mathrm{FPR}_\Omega$ with $\Omega$ the primes dividing $|G|$ decides and defines [D, §4.3] | **[O]** |
| 3 | does not decide, for every non-trivial $G$ [S + D: ABD Thm 9; row placement and encoding derived] | Fixed $G$ of prime order: decides [S: Holm Thm 4.12(i) and Lemma 4.15; D for the group-in-structure encoding, §4.9]. **Fixed $G$ of squarefree exponent: decides [D, §4.9; computed R1 on groups written as products, and the second audit's Y1 on non-split presentations]. Fixed $G$ with an element of order $p^2$: [O]; equivalent to the same cell for the cyclic factors $\mathbb Z_{p^e}$, $e\ge2$, of $G$ [D, §4.9].** The class of all cyclic 2-groups, group in the input: does not decide [S + D: L for rings in the input; the group form via D13 Thm 2.1 with the FP order of $\mathbb Z_{2^i}$; row placement not checked] | **[O]**. CPT captures Ptime on structures with Abelian colours [S: Pakusa Thm 6.13]; which systems over $G$ are such structures is not worked out |
| 4 | always solvable; no single solution in general [D, §4.5] | the same | the same |

Reductions between the classes (D13) [S]. Groups reduce to commutative rings
(DTC, Thm 2.2). Commutative rings reduce to local rings (FO-Turing, Thm 3.5).
$k$-generated local rings, which include $\mathbb Z_{p^k}$, reduce to cyclic groups
(FP-Turing, Cor. 3.7). These reductions concern solvability only. **Whether they
preserve trivial kernels, or the row, was not checked**, so they are used only where
said.

Different primes do not reduce to each other [S: Pakusa p. 14, and Thm 4.19 with its
proof, p. 93]. The one-line reason [D]: if $\mathrm{Slv}(\mathbb F_q)$ were FPC-Turing
reducible to $\mathrm{Slv}(\mathbb F_p)$ with $p\ne q$, then
$\mathrm{FPS}_q\le\mathrm{FPS}_p$. On $K_q$ this gives
$\mathrm{Ptime}=\mathrm{FPS}_q\le\mathrm{FPS}_p=\mathrm{FPC}$ by Thm 4.21(a), (d),
against Thm 4.21(c).

## 4. Arguments for the derived cells

### 4.1 Lemma A
($\Rightarrow$) Let $\bar A\bar v=0$ with $\bar v\ne0$, and lift $\bar v$ to
$v\in\{0,\dots,p-1\}^J$. Then $Av\in p\mathbb Z^I$, so
$A(p^{k-1}v)=p^{k-1}Av\equiv0\pmod{p^k}$, and $p^{k-1}v\ne0$ in $\mathbb Z_{p^k}^J$.
($\Leftarrow$) Let $Ax=0$ with $x\ne0$. Write $x=p^e y$ with $e<k$ and $y\not\equiv0
\pmod p$. Then $Ay\equiv0\pmod{p^{k-e}}$ with $k-e\ge1$, so $\bar A\bar y=0$ and
$\bar y\ne0$. For $G\cong\bigoplus\mathbb Z_{p^{e}}$ (fixed decomposition), $A$ acts
componentwise, so the kernel on $G^J$ is the direct sum of the component kernels. $\square$

Lemma B: $|X|=|\ker f|\,|\operatorname{im}f|$ and $|Y|=|\operatorname{im}f|\,|\operatorname{coker}f|$. $\square$

### 4.2 Proposition T
The zero-sum vectors on the star of $x$ are generated by $e_a-e_b$, for $a,b$ edges at
$x$. The line graph of a connected graph is connected. So every $e_a-e_b$, $a,b\in E$,
lies in the span. These differences generate all zero-sum vectors of
$\mathbb Z_{2^q}^E$. The sum map kills the span and is onto $\mathbb Z_{2^q}$. This is
T-04's argument for $\mathbb Z_2$ with no change.

Support in the source: L Lemma 8 (p. 11, statement read; proof "an obvious adaptation"
of Grädel–Pakusa). The path isomorphism $\vec\pi[c,\bar s]$ applies, at each interior
vertex, the gadget automorphism with $+c$ and $-c$ on its two path edges. It maps
$A_f$ to $A_g$ when $g(e_1)=f(e_1)+c$, $g(e_2)=f(e_2)-c$, with $e_1,e_2$ the end edges
and no other edge changed. This is a zero-sum change, as Proposition T predicts.

Gap: the general action of a single gadget automorphism on twists, with the signs at
each edge end, was not checked against the relations $E_{\{x,y\},c}$ in this note. The
audit's X5 reports this gap closed by computation (Lichter's $E_{e,c}$ is symmetric);
that is the audit's finding, not rechecked here. The classification itself is
Lichter's statement, without proof in the paper.

### 4.3 Proposition R2: row 2 in rank logic, digit by digit
**Claim.** Fix $p$ and $k$. On systems over $\mathbb Z_{p^k}$ (fixed-ring encoding)
with trivial kernel, some formula of $\mathrm{FPR}_{\{p\}}$ decides solvability, and
another defines the solution.

**Argument.** By Lemma A, $\bar A$ is injective over $\mathbb F_p$. Write
$x=\sum_{i<k}p^i d_i$ with digit vectors $d_i\in\{0,\dots,p-1\}^J$. Put $r_0=b$. Then
$Ax=b$ iff for each $i$:
- $\bar A d_i\equiv r_i\pmod p$, and
- $r_{i+1}=(r_i-Ad_i)/p$.

Each stage is an $\mathbb F_p$-system with an injective matrix, so it has at most one
solution. It is decided by $\mathrm{rk}_p(\bar A)=\mathrm{rk}_p(\bar A\,|\,\bar r_i)$
[S: Holm Lemma 4.15, for a system given by number terms; run 1 had S2: GP p. 2]. The
digit is defined by self-reduction (as in T-02, 4.4):
$d_i(j)=c$ iff the stage system plus $[x_j=c]$ is solvable. That is a rank term with the
parameters $j,c$. The $r_i$ are computed in FPC as integer sums
$\sum_jA(i,j)d(j)$ over unordered $J$ (counting pairs), reduced mod $p^k$. For fixed
$k$, unroll the $k$ stages. Computed C3: the digit solver agrees with brute force on 480
systems over $\mathbb Z_4,\mathbb Z_8,\mathbb Z_9,\mathbb Z_{25}$.

**Uniform form** (ring in the input). $p$ is the least prime dividing $|R|$, and $k$
is at most $\log_2|R|$; both are FPC-definable. The order on $\mathbb Z_{p^n}$ is
FP-definable (D13 p. 13) [S]. The stages become an inflationary induction over a number
variable, and the rank operator is the uniform one.

**Fixed $G$.** Fix $G\cong\bigoplus_\ell\mathbb Z_{p_\ell^{e_\ell}}$. Projecting $b$
splits the system into independent systems over the $\mathbb Z_{p_\ell^{e_\ell}}$. The
kernel is trivial iff each component kernel is (Lemma S, §4.9). Use
$\mathrm{rk}_{p_\ell}$ on each.

**Gaps.** The rank criterion for solvability is now read in full text (Holm Lemma 4.15;
run 1 had it only at second hand). That the stage systems, with their right sides
$\bar r_i$ computed in FPC, are given by number terms in Holm's sense is assumed. The
rank term over a matrix with one extra row for parameter $j$ is standard but not
written out.
The uniform induction is not written out. **Why trivial kernel matters:** with
$\ker\bar A\ne0$, the stage-0 solutions form an affine space, and whether the next stage
is solvable depends on which one is taken. Row 3 over $\mathbb Z_{2^i}$ is exactly where
Lichter shows that rank logic fails. This is a heuristic link, not a proof.

### 4.4 Row 1 over $\mathbb Z_{p^k}$ and over $G$
Let $A$ be $I\times J$ with $|I|=|J|$ and $\ker A=0$. Then $A^{\mathsf T}A$ is
$J\times J$, and $\det(A^{\mathsf T}A)=\det(A)^2$ under any bijection $I\to J$, which is
a unit. So $x=(A^{\mathsf T}A)^{-1}A^{\mathsf T}b$. The inverse is FPC-definable by D13
Thm 5.6(2), since $\mathbb Z_{p^k}$ is a chain ring, that is 1-generated local [S, p. 13].
For the ring-in-input form use Thm 5.6(1) with the FP order.

For $G$ with exponent $d$: the integer matrix $A$ is bijective on $G^J$ iff $\det A$ is a
unit mod $d$ (Lemma A, componentwise). Then compute $A^{-1}$ over $\mathbb Z_d$ (ordered,
Thm 5.6(1)) and $x_j=\sum_i(A^{-1})_{ji}\cdot b_i$ in $G$.

Gaps: that $n\cdot g$ and sums in $G$ over unordered index sets are FPC-definable is
standard and not written out. Defining $d$ and $\mathbb Z_d$ inside a structure that
holds only $G$ is not written out.

### 4.5 Row 4: no symmetric solution
Let $p$ divide $|G|$ and let $g\notin pG$ (a generator of a $\mathbb Z_{p^e}$
summand). The system $x_1+\dots+x_p=g$ has trivial cokernel (the sum map is onto) and
non-trivial kernel. Its automorphisms permute the $x_i$ arbitrarily. A solution fixed by
them is constant, $p\cdot c=g$, which is impossible. So no isomorphism-invariant
procedure (FPC, rank logic, CPT) outputs a single solution [D; computed C5]. This is
E6's argument, and E6 carries the extensionality hypothesis named in the audit of S-01.

Contrast: over $\mathbb Z_p$, $p$ odd, $x+y=1$ has the symmetric solution
$x=y=2^{-1}$ (C5). Two statements, with their sources kept apart (audit m5):
- Over $\mathbb F_p$: if the automorphisms acting form a $q$-group, $q\ne p$, a
  solvable system has a fixed solution [S: GP Lemma 5; Pakusa Lemma 4.23, p. 95]. The
  proof counts: orbits have $q$-power size and the solution set has $p$-power size.
- Over a finite abelian $G$, in particular $\mathbb Z_{p^k}$ [D, run 2, by averaging,
  not from Lemma 5]. Let $\Gamma$ be a finite group acting on the system: on variables
  by $\Pi_J$ and on equations by $\Pi_I$, with $\Pi_IA=A\Pi_J$ and $\Pi_Ib=b$. Let
  $|\Gamma|$ be prime to $|G|$. If $Ax=b$, put
  $\bar x=|\Gamma|^{-1}\sum_{\gamma\in\Gamma}\Pi_{J,\gamma}x$, where $|\Gamma|^{-1}$ is
  the inverse of $|\Gamma|$ acting on $G$ (it exists since multiplication by
  $|\Gamma|$ is a bijection of $G$). Then
  $A\bar x=|\Gamma|^{-1}\sum_\gamma\Pi_{I,\gamma}Ax=|\Gamma|^{-1}\cdot|\Gamma|\,b=b$,
  and $\Pi_{J,\delta}\bar x=\bar x$ for every $\delta\in\Gamma$. So a fixed solution
  exists. Counting orbits would not give this for a general $\Gamma$ of order prime to
  $p$; averaging does.
  - *Hypothesis: the automorphisms fix $G$ pointwise.* For the automorphism group of
    the structure, $\Pi_Ib=b$ holds when every automorphism fixes each element of $G$.
    This is so in the fixed-ring encoding and in the fixed-group form (§2.1), where each
    ring or group element is named by its own relation ($A_r,b_r$, or $b_g$).
  - *Where it can fail.* In D13's encoding (i) (§2.1, third item; §4.9, form (b)), $G$
    and its addition are part of the structure. An automorphism of the structure can
    then move group elements, and $\Pi_Ib=b$ can fail. The argument above does not
    cover that encoding as stated. Whether it extends to it was not checked.
  [Hypothesis added in T-08 builder run 2; second audit, n2.]

So, when the automorphisms fix $G$ pointwise (fixed-ring and fixed-group encodings),
"no single solution in general" needs automorphisms whose order shares a prime with
$|G|$.

### 4.6 Rank over other primes, row 3 (repaired in run 2, audit D2)

**What was wrong in run 1.** The argument supposed that $\mathrm{FPR}_\Omega$ decides
solvability of *all* systems over $\mathbb F_q$, and inferred
$\mathrm{FPS}_q\le\mathrm{FPR}_\Omega$. That shows only that $\mathrm{FPR}_\Omega$ fails
on the class of all systems. It never placed the hard instances in row 3, and under a
row-3 hypothesis the inference does not follow. Both steps are replaced below. The
repaired route does not use $\mathrm{FPS}_q$ at all.

Write $q$ for the prime of the field (in table 3.1 it is called $p$) and let $\Omega$ be
any set of primes with $q\notin\Omega$.

**Proposition O** [D]. No sentence of $\mathrm{FPR}_\Omega$ agrees with solvability on
all row-3 systems over $\mathbb F_q$ (fixed-ring encoding).

*Instances.* Fix a class $\mathcal G$ of connected, ordered graphs with
$\mathrm{con}(\mathcal G)\in\omega(1)$; for instance the ordered complete graphs, where
$\mathrm{con}(K_n)=n-1$. Let $K_q$ be Pakusa's class over $\mathcal G$ (p. 103) [S].
For $A=\mathrm{CFI}_q(G,\vec d)\in K_q$ and $z\in\mathbb F_q$, let $S(A,z)$ be the system
(E 4.1)–(E 4.4) of p. 108: variables are the edge nodes $e_i$ and the vertices $v$;
equations $e_{i+1}=e_i+1$; $e_i=-f_{-i}$ for related edges; $v=\sum_{e\in E(v)}e_{\rho(e)}$
for each $v$ and each equation node $\rho\in\hat v$; and $\sum_v v=z$.

*Step 1. Solvability* [S: Pakusa Lemma 4.36 = GP Lemma 18, statement and proof read].
$S(A,z)$ is solvable iff $\sum\vec d=z$.

*Step 2. Row 3* [D, run 2; computed R2 for $K_3$, $C_4$, $K_4$ over
$\mathbb F_2,\mathbb F_3,\mathbb F_5$]. Let $M_A$ be the matrix of $S(A,z)$. Only the
right side of (E 4.4) depends on $z$, so $M_A$ does not.
- Kernel. A solution of the homogeneous system takes one value $\delta(e)$ on all copies
  of a directed edge $e$ (from $e_{i+1}-e_i=0$), with $\delta(f)=-\delta(e)$ for the
  reversed edge (from (E 4.2)). Then (E 4.3) fixes $v=\sum_{e\in E(v)}\delta(e)$ for
  every $\rho$ alike. The homogeneous (E 4.4) reads
  $\sum_v\sum_{e\in E(v)}\delta(e)=0$; it holds, since each undirected edge contributes
  $\delta(e)+\delta(f)=0$. Conversely every antisymmetric $\delta$ gives a homogeneous
  solution. So $\ker M_A\cong\mathbb F_q^{|E|}$, with $|E|$ the number of undirected
  edges. It is non-zero once $G$ has an edge.
- Cokernel. Take $z\ne\sum\vec d$ (it exists, since $q\ge2$). By Step 1, $S(A,z)$ is not
  solvable, so its right side is not in the image of $M_A$, and
  $\operatorname{coker}M_A\ne0$.

So every $S(A,z)$, solvable or not, lies in row 3.

*Step 3. Pull back.* Suppose $\varphi\in\mathrm{FPR}_\Omega$ agrees with solvability on
row 3. For each fixed $z$, the map $A\mapsto S(A,z)$ is an FO-interpretation [S: stated
by Pakusa p. 108, "easy to see"; not written out there or here]. Let $\varphi_z$ be the
pull-back of $\varphi$. Then for every $A\in K_q$ whose base graph has an edge, by
Steps 1 and 2,
$$A\models\varphi_z\iff S(A,z)\models\varphi\iff S(A,z)\text{ solvable}\iff\textstyle\sum\vec d=z.$$
Closure of $\mathrm{FPR}_\Omega$ under FO-interpretations is standard and not written
out [gap]. The vertices $v$ of $G$ are not elements of $A$; the interpretation must
make each equation class $\hat v$ one variable, by a congruence or by a definable
representative. Step 2 is about the system as written above, so it applies to any
faithful encoding of it.

*Step 4. Collapse.* On $K_q$, $\mathrm{FPR}_\Omega=\mathrm{FPS}_\Omega=\mathrm{FPC}$
[S: Pakusa Thm 4.21(b) and (a), from Lemmas 4.25, 4.22 and 4.34, proofs read]. So
$\varphi_0$ is equivalent on $K_q$ to an FPC sentence $\psi$. Every FPC sentence is
equivalent to a sentence of $C^k_{\infty\omega}$ for some $k$ [standard; used in the
same way in Pakusa's proof of Lemma 4.26, p. 98].

*Step 5. Contradiction.* Take $G\in\mathcal G$ with $\mathrm{con}(G)>k$ and
$\vec d,\vec d^*$ with $\sum\vec d=0$ and $\sum\vec d^*=1$. By Lemma 4.35 [S, statement
and proof read], $\mathrm{CFI}_q(G,\vec d)\equiv_{C^k}\mathrm{CFI}_q(G,\vec d^*)$. But
$\psi$ holds in the first and fails in the second. $\square$

This route uses Thm 4.21(a), (b) and Lemma 4.35, which is condition (IV). It does not
use (c), (d) or the inference "$\mathrm{FPS}_q\le\mathrm{FPR}_\Omega$". It is the route
the audit sketched. The named gap of run 1, whether $K_q$ is the class of these CFI
structures, is closed by p. 103. Remaining gaps: the FO-interpretation of Step 3 and
closure under it; the embedding of FPC into $C^\omega_{\infty\omega}$ (standard).

**Over $\mathbb Z_{p^k}$, $k\ge2$ (cell 3.2 R3, other primes)** [D, run 2; computed R4].
Map an $\mathbb F_p$-system $S=(A,b)$, entries lifted to $\{0,\dots,p-1\}$, to $T_p(S)$
over $\mathbb Z_{p^k}$: the same variables, an equation $p\,x_j=0$ for each $j$, and
$Ax=p^{k-1}b$. The first equations force $x=p^{k-1}y$ with $y$ unique mod $p$, and then
$Ax=p^{k-1}b$ iff $Ay\equiv b\pmod p$. So $x\mapsto y$ is a bijection of solution sets
and of kernels. Hence $T_p(S)$ is in row 3 when $S$ is: its kernel is $\ker_{\mathbb F_p}A$,
and its cokernel is non-zero because $T_p(S')$ with the same matrix and an unsolvable
right side is unsolvable. Apply $T_p$ to the instances $S(A,z)$ above (with $q=p$). If
$\varphi\in\mathrm{FPR}_\Omega$, $p\notin\Omega$, decided row 3 over $\mathbb Z_{p^k}$,
then its pull-back along $T_p\circ S(\cdot,z)$ would contradict Proposition O. $T_p$ is
quantifier-free for the fixed-ring encoding, but is not written out [gap]. This is the
construction of §4.7 with $p$ for 2.

**CFI structures over $\mathbb Z_{p^k}$ and the collapse to FPC.** For $p=2$, the proof
of Lichter's Lemma 23 (p. 17) asserts that Grädel and Pakusa's translation works for
CFI structures over $\mathbb Z_{2^q}$: rank over odd primes adds nothing to FPC there
[S, proof text]. The rank step is GP Lemma 7 = Pakusa Lemma 4.25, not GP Lemma 4,
which is about solvability quantifiers (audit m4). For $p$ odd the same needs
conditions (I) and (II) of Pakusa p. 94. (I) holds by the analogue of L Lemma 5 with $p$
for 2 (not checked). **(II) was not checked for CFI structures over
$\mathbb Z_{p^k}$.** Hence [D] with that gap.

### 4.7 Proposition T2: Proposition U over $\mathbb Z_{2^k}$ and over groups of even order
**Construction.** Given an $\mathbb F_2$-system $S=(A,b)$, let $T(S)$ over
$\mathbb Z_{2^k}$ have:
- the same variables;
- each equation of $S$ with right side $2^{k-1}b_i$;
- for each variable $j$, an equation $2x_j=0$.

Then $x_j\in2^{k-1}\mathbb Z_{2^k}$. With $x=2^{k-1}y$, $x$ solves $T(S)$ iff $y$
solves $S$. So $T$ is a bijection on solution sets, and $\ker T(S)=0$ iff
$\ker_{\mathbb F_2}A=0$ (C4: 200 random systems, $k=2,3$).

For a fixed $G$ with an element $g$ of order 2, use $2x_j=0$ and right sides $b_ig$. The
$x_j$ then lie in $G[2]\cong\mathbb F_2^r$. Coordinatewise, $T(S)$ is $r$ copies of $A$
with right sides $b$ or $0$. It is solvable iff $S$ is, and its kernel is
$(\ker_{\mathbb F_2}A)^r$. In the 0/1 group form, $2x_j=0$ is written with two helper
variables per $j$ ($x_j+w_j=0$, $x'_j+w_j=0$, $x_j+x'_j=0$). They are determined by
$x_j$, so the kernel stays trivial.

**Transfer.** $T$ is a quantifier-free interpretation of width 2: the new equation
$e_j$ is a pair, and the duplicates are identified by the equivalence. Apply it to the
pair $S_\pm$ of Proposition U (T-02, 5(a)), both with trivial kernel (T-02 4.2), one
solvable and one not. A $C^{k_0}$ sentence on $T(S)$ pulls back to a $C^{ck_0+c'}$
formula on $S$. So for a large enough meagerness, $T(S_+)\equiv_{C^{k_0}}T(S_-)$, and
no FPC sentence decides solvability on $\mathbb Z_{2^k}$-systems (or $G$-systems) with
at most one solution.

**Status:** derived, conditional on Proposition U (audited for
$C^\omega_{\infty\omega}$; the FPC form conditional on T-02 3.4). **Gap:** the
interpretation lemma for width 2 with an equivalence and counting quantifiers is
standard but not proved here. T-02 3.3 counted only its own width-1 interpretation.
For the encoding with $G$ inside the structure, Duplicator would play the identity on
the copy of $G$; this is not written out.

### 4.8 Twists outside $2H^1$ are visible to $\mathrm{rk}_2$ (sketch)
Over an ordered base graph, reduce $\mathrm{CFI}_{2^q}(G,g)$ mod 2. Identify gadget
vertices $\bar a,\bar b$ when $\bar a(y)\equiv\bar b(y)\pmod2$ for all $y$; this is an
even number of $C_{x,y}$ steps on the cycle of classes, definable by a fixed point.
The quotient should be $\mathrm{CFI}_2(G,g\bmod2)$, with class $\sum g\bmod2$. Rank
logic decides the CFI query over $\mathbb Z_2$ [S2: L p. 2]. So pairs with $\sum f-\sum g$
odd are separated in $\mathrm{IFP{+}R}_{\{2\}}$.

**Status:** [D], a sketch. The interpretation is not written out, and the identity of
the quotient with $\mathrm{CFI}_2(G,g\bmod2)$ is not checked against L's relations
$R_I,R_C$. Reducing mod $2^j$ for a fixed $j\ge2$ leads to a fixed ring $\mathbb Z_{2^j}$,
where row 3 is open (L pp. 60–61). So whether rank logic sees the middle layers
$2^jH^1\setminus2^{j+1}H^1$, $1\le j<q-1$, is **[O]**.

### 4.9 Rank logic over a fixed group of squarefree exponent (run 2, audit D1)
Let $G$ be a fixed finite abelian group. Two encodings of a system with unordered $I$,
$J$ and $A\in\{0,1\}^{I\times J}$: (a) the fixed-group form, with a unary relation
$b_g$ for each $g\in G$; (b) D13's form (i), with $G$ and its addition in the structure
and $b\colon I\to G$ as a relation.

**Lemma S** [D, run 2; computed R1 on 420 systems over $\mathbb Z_2^2$, $\mathbb Z_6$,
$\mathbb Z_3^2$, $\mathbb Z_2\times\mathbb Z_5$, $\mathbb Z_2^2\times\mathbb Z_3$,
$\mathbb Z_{15}$; also the audit's X8. R1 gives each of these groups already as a
product of prime-order factors ($\mathbb Z_6$ as $\mathbb Z_2\times\mathbb Z_3$,
$\mathbb Z_{15}$ as $\mathbb Z_3\times\mathbb Z_5$), so it does not test the
isomorphism $\pi$. Cyclic and other non-split presentations ($\mathbb Z_6$,
$\mathbb Z_{10}$, $\mathbb Z_{12}$, $\mathbb Z_{30}$, $\mathbb Z_2\times\mathbb Z_6$,
$\mathbb Z_2\times\mathbb Z_4$, $\mathbb Z_3\times\mathbb Z_9$, with explicit CRT
isomorphisms): the second audit's check Y1, 875/875, and 500/500 for the squarefree
case (`checks/audit2_T-06_independent.log`; second audit, n3)]. Let $\pi=(\pi_\ell)_\ell\colon G\to\bigoplus_\ell
C_\ell$ be a group isomorphism onto a direct sum of cyclic groups $C_\ell$. Then
$Ax=b$ is solvable over $G$ iff $Ay=\pi_\ell(b)$ is solvable over $C_\ell$ for every
$\ell$. Moreover $\ker_GA\cong\bigoplus_\ell\ker_{C_\ell}A$ and
$\operatorname{coker}_GA\cong\bigoplus_\ell\operatorname{coker}_{C_\ell}A$.

*Proof.* $A$ has integer entries, and integer multiples commute with group
homomorphisms. So $\pi_\ell(\sum_jA_{ij}x_j)=\sum_jA_{ij}\pi_\ell(x_j)$. Hence $x$
solves $Ax=b$ iff each $y^\ell=\pi_\ell\circ x$ solves $Ay=\pi_\ell(b)$. Conversely,
from solutions $y^\ell$ put $x_j=\pi^{-1}((y^\ell_j)_\ell)$. With $b=0$ this gives the
kernel. The map $G^I\to\bigoplus_\ell C_\ell^I$ carries $AG^J$ onto
$\bigoplus_\ell AC_\ell^J$, which gives the cokernel. $\square$

**Squarefree exponent.** Let the exponent of $G$ be squarefree. Then
$G=\bigoplus_pG_p$ with $G_p=\{g:pg=0\}$, the Sylow $p$-subgroup; this splitting is
canonical. Each $G_p$ is an $\mathbb F_p$-vector space of dimension $r_p$. Fix a basis
$g_{p,1},\dots,g_{p,r_p}$ of each $G_p$, with coordinate maps
$\pi_{p,t}\colon G\to\mathbb F_p$. By Lemma S, $Ax=b$ is solvable over $G$ iff each of the
$\sum_pr_p$ prime-field systems $\bar A_py=\pi_{p,t}(b)$ is solvable over $\mathbb F_p$.
The coordinate systems need not lie in row 3 themselves. That does not matter, since
the rank test decides every $\mathbb F_p$-system.

*Definability, form (a)* [D, with the source step S]. For each $(p,t)$ let
$\alpha(i,j)=1$ if $A(i,j)$ and $0$ otherwise, and
$\beta_{p,t}(i)=\sum_{g\in G}\pi_{p,t}(g)\cdot[b_g(i)]$, a fixed finite sum. By Holm
Lemma 4.15 [S, statement and proof read; it is the lemma from which Thm 4.12(i), the
definability of $\mathrm{Solvable}_p$ in $\mathrm{FOR}_p$, is proved, p. 63] there is
an $\mathrm{FOR}_p$ sentence
$\varphi_{p,t}$ that holds iff $\mathrm{mat}(\alpha)\,y=\mathrm{mat}(\beta_{p,t})$ is
solvable over $\mathrm{GF}_p$. The sentence $\Phi=\bigwedge_{p,t}\varphi_{p,t}$ uses
$\mathrm{rk}_p$ for the primes $p$ dividing $|G|$, and it holds iff $Ax=b$ is solvable
over $G$. So rank logic decides solvability of **all** systems over $G$, row 3
included. Gap: that $\beta_{p,t}$ is a number term in Holm's sense (§4.1 of the thesis,
not read) is assumed. If constants are not available, the right side can be carried by
counting terms; this is not written out.

*Definability, form (b)* [D]. Here no basis is given. Since $G$ is fixed, a first-order
formula $\mathrm{basis}(\bar g)$ says that a tuple $\bar g$ of length $\sum_pr_p$ is a
basis in the above sense: $p\,g_{p,t}=0$, and every element of the group sort is
$\sum c_{p,t}g_{p,t}$ for exactly one coefficient tuple. The coordinate
$\pi_{p,t}(b(i))$ is then FO-definable from $\bar g$ by a finite case distinction. Put
$\Phi'=\exists\bar g\,(\mathrm{basis}(\bar g)\wedge\bigwedge_{p,t}\varphi_{p,t}(\bar g))$.
By Lemma S the conjunction does not depend on the basis chosen. Gap: Lemma 4.15 is
stated for sentences; the form with element parameters $\bar g$ follows from the same
proof (p. 61), which applies $\mathrm{rk}_p$ to a term with free variables. This was
not checked against Holm's definition of the rank operator.

**Groups with an element of order $p^2$** [D]. Fix
$G\cong\bigoplus_\ell\mathbb Z_{p_\ell^{e_\ell}}$ with a fixed basis. Claim: rank logic
decides row 3 over $G$ iff it decides row 3 over each cyclic group
$\mathbb Z_{p_\ell^{e_\ell}}$ with $e_\ell\ge2$ (0/1 systems, form (a)).
- *If.* Split by Lemma S. A coordinate system over $\mathbb Z_{p^e}$ has trivial kernel
  iff $\mathrm{rk}_p(\bar A)=|J|$ (Lemma A), and trivial cokernel iff
  $\mathrm{rk}_p(\bar A)=|I|$ ($A$ is onto mod $p^e$ iff onto mod $p$, since $p$ is
  nilpotent; one line, not written out). Row 1 and row 2 coordinates are decided by
  §4.3, row 4 coordinates are always solvable, row 3 coordinates by hypothesis, and
  factors with $e=1$ by the case above. Combine by this definable case distinction.
- *Only if.* Write $G=\mathbb Z_{p^e}\oplus H$. Send a system $(A,b)$ over
  $\mathbb Z_{p^e}$ to $(A,\iota(b))$ over $G$, with $\iota(c)=(c,0)$: quantifier-free in
  form (a). By Lemma S it is solvable iff $(A,b)$ is, and its kernel and cokernel
  contain those of $(A,b)$. So row 3 goes to row 3.

So for such $G$ the cell is exactly as open as row 3 over the cyclic groups
$\mathbb Z_{p^e}$, $e\ge2$. How these group cells relate to the ring cells of table 3.2
(coefficients in $\mathbb Z_{p^e}$) is not worked out: the change of encoding of D13
Lemma 4.1 moves the right side into the matrix, and its effect on the row was not
checked.

### 4.10 The FPC row-3 cells: what is sourced and what is derived (audit m2)
ABD Thm 9 [S] says that $\mathrm{CSP}(E_{G,3})$ is not definable in
$C^\omega_{\infty\omega}$, with witnesses $E_0H^u$ (solvable) and $E_aH^u$, $a\ne0$
(not solvable, Lemma 5). Run 2 re-read the construction and Lemma 5 with its proof
(preprint pp. 5–6). Two steps are derived [D]:
- *Row 3.* $E_0H^u$ and $E_aH^u$ have the same left sides; only the right sides of the
  vertex equations (2) at $u$ differ, by $a$. So they share one matrix. Its cokernel is
  non-zero, since $E_aH^u$ is unsolvable. Its kernel is non-zero: take a cycle of $H$
  with an orientation and $0\ne g\in G$; give $x^{v,e}_i$ the value $g$ if $e$ leaves $v$
  on the cycle, $-g$ if $e$ enters $v$, and $0$ otherwise, for every subscript $i$. Each
  edge equation (3) reads $g+(-g)=0$, and each vertex equation reads $g+(-g)+0=0$ at a
  vertex on the cycle and $0$ elsewhere. (T-05, §3.3, derives more: the kernel is the
  cycle space of $H$ over $G$.) So both witnesses lie in row 3.
- *Encoding.* The structures of ABD have the vocabulary of $E_{G,3}$ (equations
  $x+y+z=c$). Their translation into the encodings of §2.1 is a first-order
  interpretation that makes each constraint tuple an equation. It is not written out
  [gap]. The variables in each equation of $E_aH^u$ are distinct, so no coefficient 2
  arises.

Hence the mark **S + D** on every FPC row-3 cell.

## 5. Row 2 beyond $\mathbb F_2$ (item 5 of the issue)

### 5.1 What the proof of U uses (T-02 §§4–6)
1. A class of **rigid** structures, the odd multipedes. On them a system with trivial
   kernel is FO-interpretable: the feet-system, whose kernel is trivial by oddness
   (T-02 4.2).
2. An **indistinguishability lemma**: no $C^k$ formula separates the two feet of a
   segment in a $k$-meager multipede (Gurevich, Shelah, Lemma 4.2, journal form).
3. A **self-reduction**: the system plus $[z_f=1]$ is solvable iff $f$ is in the
   orientation (T-02 4.4). It works over any field.

### 5.2 What the sources supply
- **$\mathbb Z_{2^k}$ and groups of even order:** nothing beyond $\mathbb F_2$ is
  needed. U transfers by §4.7 [D, conditional].
- **$\mathbb Z_p$, $p$ odd, and groups of odd order:** the sources read supply none of
  1 and 2 for $p$ odd. Gurevich–Shelah, Blass–Gurevich–Shelah and Bodirsky–Rydval
  (T-05 §3) work with two feet and $\mathbb Z_2$. Bodirsky–Rydval Def. 4.13 defines
  $E_{G,\ell}$ for every $G$, but Prop. 4.21 is for $\mathbb Z_2$ only (T-05). The
  embedding of §4.7 needs an element of order 2. Over $\mathbb F_p$ there is no FPC
  reduction from $\mathbb F_2$ in general (§3, last paragraph). It might still exist on
  the restricted class; that is not known.

What a proof would need: **$p$-multipedes**. Each segment would have $p$ feet forming a
$\mathbb Z_p$-torsor, and the positive tuples over a hyperedge would form a coset of the
zero-sum subgroup. Rigidity would hold iff the segment–hyperedge incidence matrix over
$\mathbb F_p$ is injective; this is T-02's 4.2 argument with $\mathbb Z_p$ in place of
$\mathbb Z_2$ [D, a one-line adaptation, not written out]. The analogue of Lemma 4.2
would have to hold for $p$ feet, and it has no source.

### 5.3 Conjectures
**Conjecture $U_p$** [C]. For every prime $p$ and $k\ge1$, no FPC sentence decides
solvability on $\mathbb Z_{p^k}$-systems with trivial kernel. The same holds for every
non-trivial finite abelian group.
- Evidence: (i) it holds for every 2-group and every even-order group, given U (§4.7).
  (ii) Row 3 fails in FPC for every non-trivial $G$ by one construction (ABD Thm 9),
  with no dependence on $p$. (iii) The meagerness argument behind Lemma 4.2 is
  combinatorics of the segment hypergraph. The feet enter through the action of
  $\mathbb Z_2$, which suggests $\mathbb Z_p$ would serve. This was not checked.
- Refuted by: an FPC sentence (or a $C^k_{\infty\omega}$ sentence, fixed $k$) that
  decides solvability on all row-2 systems over $\mathbb Z_{p^k}$ for one odd $p$ and one
  $k$, for instance over $\mathbb Z_3$; or one that does so over one non-trivial finite
  abelian group of odd order.
- Not a refuter (audit m8; the second refuter of run 1 is withdrawn): a proof that
  every rigid structure carrying an FO-interpretable $\mathbb Z_p$-system with trivial
  kernel admits an FPC-definable order on its variables. That would give FPC only on
  systems interpretable in rigid structures. It would remove the route of §5.2 to a
  proof of $U_p$, not $U_p$ itself.

**Conjecture L$_p$** [C]. For each odd prime $p$, the CFI query over the class of rings
$\mathbb Z_{p^i}$ is not definable in IFP+R.
- Evidence: L Lemma 23's reduction to one prime is "not specific to $\mathbb F_2$"
  (p. 17), and DGL extends the 2-case to all linear-algebraic operators.
- Against it, or at least showing that the proof does not carry over: the blurrers are
  built over $\mathbb F_2$, with "odd-filled" matrices and $|\Xi|$ odd (L Lemmas 30, 35,
  51; statement lines only). An analogue for $p$ needs $|\Xi|$ prime to $p$.
- Refuted by: a rank-logic formula for the CFI query over $\{\mathbb Z_{3^i}\}$.

## 6. The place of Lichter 2023

- **The cell it settles.** Row 3, rank logic, for the class of all rings
  $\mathbb Z_{2^i}$ with the ring in the structure. The CFI query is not definable with
  the uniform rank operator over all primes, even over totally ordered base graphs
  (Thm 68 via Thm 67 and Lemma 3) [S as a statement]. By the statement on p. 2, the
  same holds for solvability of linear systems over finite rings with the ring in the
  input [S as a statement; the translation and the row of its systems not checked]. CPT
  defines the CFI query over $\mathbb Z_{2^i}$ for totally ordered base graphs (L p. 2;
  Thm 68 states it for the class of Thm 67) [S as a statement]. So on these CFI
  instances row 3 is the first row where rank logic and CPT part. CPT on row 3 in
  general remains **[O]** (audit m10).
- **What it leaves open.** Each fixed ring $\mathbb Z_{2^i}$; $\mathbb Z_4$ is named as
  open (pp. 60–61), and $q$ grows with the arity $k$. Odd $p$ (Conjecture L$_p$). Rows
  1, 2 and 4, which it does not address; by §4.3, row 2 is not where rank logic fails.
  Prime-power field operators (p. 4). CPT on unordered base graphs.
- **What separates $\mathbb Z_{2^i}$ from $\mathbb Z_2$.**
  1. The automorphisms over the base form an abelian 2-group (L Lemma 5) [S]; that they
     form a cycle space over $\mathbb Z_{2^q}$, of exponent $2^q$, is not derived here.
     For the $\mathbb Z_{2^q}$ form of Pakusa's system (E 4.1)–(E 4.4) the kernel is
     $\mathbb Z_{2^q}^{|E|}$, of exponent $2^q$ [D, the kernel computation of §4.6
     verbatim; computed R2 for $\mathbb Z_4,\mathbb Z_8$]. Whether this is the system
     behind L p. 2 is not known (audit m9). Over $\mathbb Z_2$ the kernel is an
     $\mathbb F_2$-space, and $\mathrm{rk}_2$ reads it.
  2. The twist group is $H^1\cong\mathbb Z_{2^q}$. The hidden twist $2^{q-1}$ has order
     2 but depth $q-1$, while twists of depth 0 are seen by $\mathrm{rk}_2$ (§4.8,
     sketch).
  3. Rank over odd primes adds nothing, because the automorphism groups are 2-groups
     (the proof of Lemma 23, p. 17, with GP Lemma 7) [S, proof text].

  In the language of E2: over $\mathbb Z_2$ the class of $b$ in the cokernel is all
  there is. Over $\mathbb Z_{2^q}$ its depth in the filtration
  $p^d\operatorname{coker}$ matters, and rank over a field sees only the top layer, by
  the sketch.

  **Conjecture D** [C] (made precise in run 2, audit m9). Fix $q\ge2$. There is a class
  $\mathcal G$ of totally ordered base graphs with $\mathrm{con}(\mathcal G)\in\omega(1)$
  such that no IFP+R sentence separates $\mathrm{CFI}_{2^q}(G,f)$ from
  $\mathrm{CFI}_{2^q}(G,g)$, $G\in\mathcal G$, whenever $\sum g-\sum f\in2\mathbb Z_{2^q}$.
  Pairs with $\sum g-\sum f$ odd are separated (§4.8, sketch).
  - Evidence: §4.8 (the top layer is read by $\mathrm{rk}_2$ after reduction mod 2);
    Lichter's Thm 67 for the element $2^{q-1}$, with $q$ growing with the arity [S as a
    statement]; Pakusa p. 109 and L p. 61 state the case $q=2$ open.
  - Evidence against: L Section 11 reports experiments that "indicate" that CFI graphs
    over $\mathbb Z_4$ could be distinguished in the $k$-ary invertible-map game for
    $k>1$. If so, $q=2$ fails at least for that game.
  - Refuted by: an IFP+R sentence that separates $\mathrm{CFI}_4(G,f)$ from
    $\mathrm{CFI}_4(G,g)$ with $\sum g-\sum f=2$ on every class of totally ordered base
    graphs of unbounded connectivity. That would also answer the $\mathbb Z_4$ question of
    Pakusa p. 109 positively.

## 7. Novelty

No claim of novelty. Searched (two web searches this run, plus the sources above):
"multipedes over Z_p", "generalization rigid structures counting logic linear equations
unique solution", "rank logic CFI graphs Z_{p^k} odd prime". The results were the papers
already listed: Blass–Gurevich–Shelah, Gurevich–Shelah, Bodirsky–Rydval, Lichter, DGL,
Ó Conghaile, Pago's lectures, and a 2025 paper on modular counting CSPs that uses
"$p$-rigid" in another sense. No source found for Proposition R2, for the transfer
§4.7, or for $p$-multipedes. Three search names do not make a novelty search. The
statements of §4.3 and §4.7 are short consequences of known facts and may well be
folklore. A scout should search before any use.

Run 2 ran no web search. It searched Pakusa's thesis (pp. 93–109, 135–158 read) and
Holm's thesis (§4.2 read). Neither states Lemma S (§4.9) for groups. Lemma S is
elementary algebra, and D13 Thm 3.5 does the analogous splitting for rings into local
summands; the decomposition of §4.9 is likely standard. Proposition O (§4.6) is
assembled from Pakusa's Thm 4.21(a), (b) and Lemmas 4.35, 4.36; the only step added
here is the row-3 placement. No novelty is claimed for either.

## 8. Not verified

- The proofs in Lichter of Lemma 58 and Theorems 67–68 (blurrers, Sections 6–9): not
  read.
- Rank decides solvability over $\mathbb F_p$: now read in full text in Holm (Thm
  4.12(i), Lemma 4.15, with proof). DGHL 2009 not opened. Holm's definition of number
  terms (thesis §4.1) not read; that the number terms used in §§4.3 and 4.9 are of that
  kind is assumed.
- The classification of CFI structures over $\mathbb Z_{2^q}$ by $\sum g$: Lichter
  states it without proof; Proposition T is the cohomological form, derived here.
- The translation of the CFI query over $\mathbb Z_{2^i}$ into linear systems: stated
  on L p. 2, not found as a lemma, not checked. **The row of the systems it produces is
  not checked either**; cells 3.3 R3 rank and 3.4 R3 rank (cyclic 2-groups) depend on it.
- The gaps named in §§4.2–4.10, in particular: the width-2 interpretation lemma (4.7);
  the FO-interpretation $A\mapsto S(A,z)$ and closure of $\mathrm{FPR}_\Omega$ under it,
  and the quantifier-free map $T_p$ (4.6); condition (II) for odd $p$ (4.6); the mod-2
  quotient (4.8); FPC arithmetic in $G$ (4.4); Lemma 4.15 with element parameters, and
  the basis formula, for form (b) (4.9); the change of encoding of the ABD witnesses
  (4.10).
- Whether the reductions of D13 preserve trivial kernels or the row.
- The arXiv v5 text of Lichter against the J. ACM text, and arXiv v1 of Grädel–Pakusa
  against the journal text. The thesis of Pakusa was used where the two agree; the
  agreement was checked for Lemmas 7, 8 and the class $K_q$ only.
- Printed p. 100 of Pakusa's thesis gave no text and was not read.
- No identifier (DOI, handle) for the theses of Holm and Pakusa was resolved.
- Pakusa Def. 5.1 and Thm 5.12, cited by the audit for 3.1 R3 CPT: not read, not used.

## 9. Changes after the first audit

The audit is `ledger/2026-12-07-T-06-auditor-1.md` (verdict fail). Each defect, the
change made in run 2, and where it is.

### 9.1 The two major defects

| Defect | Change | Location |
| --- | --- | --- |
| D1. 3.4 R3 rank, "other fixed $G$: [O]" was wrong | Lemma S (splitting by an isomorphism onto cyclic factors) proved; for squarefree exponent the Sylow components are $\mathbb F_p$-spaces and the coordinates give prime-field systems; Holm Lemma 4.15 and Thm 4.12(i) read in full text. The cell is split: squarefree exponent, decides [D]; an element of order $p^2$, [O], and equivalent to the cells of its cyclic factors $\mathbb Z_{p^e}$, $e\ge2$ [D]. Computed R1. | §4.9; table 3.4 row 3; §1 (Holm) |
| D2. §4.6, the step "$\mathrm{FPS}_q\le\mathrm{FPR}_\Omega$" did not follow, and the instances were not placed in row 3 | Repaired. Step 2 proves that every system $S(A,z)$ of Pakusa Lemma 4.36 (= GP Lemma 18) lies in row 3: kernel $\cong\mathbb F_q^{|E|}$, cokernel non-zero because the matrix does not depend on $z$. The conclusion goes through Thm 4.21(a), (b) and Lemma 4.35 (condition (IV)), not through $\mathrm{FPS}_q$. $K_q$ read on Pakusa p. 103. Computed R2. Extended to $\mathbb Z_{p^k}$ by the embedding $T_p$ (computed R4). | §4.6 (Proposition O); tables 3.1 and 3.2 row 3, "rank, other"; §1 (Pakusa) |

### 9.2 The minor defects

| Defect | Change | Location |
| --- | --- | --- |
| m1. C6 is not evidence for Prop. T; its last lines are hard-coded | C6 withdrawn as evidence. Prop. T computed directly as the quotient (R3), and $2^{q-1}\in2\mathbb Z_{2^q}$ computed. | header; §2.3; `checks/T-06_rework_checks.py` R3 |
| m2. FPC row-3 cells marked [S] only | Marked S + D. Row 3 placement derived (shared matrix; a cycle gives a kernel vector); ABD pp. 5–6 re-read. Encoding change named as a gap. | §4.10; tables 3.1–3.4 row 3, FPC; §0 |
| m3. 3.2 R3 CPT cited Thm 68 for all ordered bases; $p=2$ restriction | Cited L p. 2 for totally ordered bases and Thm 68 for the class of Thm 67. Odd $p$ added from Pakusa Thm 6.13 [S], with the membership of the CFI structures in $K_{\text{AC}}$ marked as a remark without proof (p. 135). | table 3.2 row 3, CPT; table 3.3 row 3, CPT; §0; §6 |
| m4. Rank collapse cited GP Lemma 4 and the statement of L Lemma 23 | Now GP Lemma 7 = Pakusa Lemma 4.25 (read with proof), and the proof of L Lemma 23 (p. 17, re-read). | §0; §1 (Lichter, GP); table 3.2; §4.6 last paragraph; §6 item 3 |
| m5. §4.5 drew a general conclusion from GP Lemma 5 | Split: GP Lemma 5 for $\mathbb F_p$ and $q$-groups [S]; for a general finite abelian $G$ and any acting group of order prime to $|G|$, an averaging argument [D]. | §4.5 |
| m6. 3.4 R3, cyclic 2-groups, group form unmarked | Marked S + D: L for rings in the input; group form via D13 Thm 2.1 and the FP order; row placement named as not checked. | table 3.4 row 3; §8 |
| m7. 3.3 R2 FPC, odd $p$ unmarked | Marked [C] ($U_p$). | table 3.3 row 2 |
| m8. Second refuter of $U_p$ is not a refuter | Withdrawn and explained; the first refuter made precise. | §5.3 |
| m9. §0 "exponent $2^q$" unmarked; §6 closing conjecture without refuter | §0 and §6 item 1 now say what is derived (for the $\mathbb Z_{2^q}$ form of Pakusa's system, computed R2) and what is not (the systems behind L p. 2). The closing conjecture is stated as Conjecture D with evidence, evidence against, and a refuter. | §0; §6 |
| m10. Hand-in summary: "CPT positive" too broad | The run-2 hand-in and §6 say: CPT positive on the CFI instances over totally ordered bases only; row 3 in general [O]. | §6; `ledger/2026-12-07-T-06-builder-2.md` |
| m11. D13 Cor. 4.2 lacked "commutative" | Added, with the location (§4.1, p. 15). | §1 (D13) |

### 9.3 The audit's list of marks

| Cell | Mark in run 1 | Mark now | Note |
| --- | --- | --- | --- |
| 3.1 R1 FPC | S2 + D | S (D13 Thm 5.6(2)) + D | |
| 3.1 R1 CPT | D | S2 (Pakusa p. 13) | a survey statement there, citing Blass, Gurevich, Shelah, who were not opened. Run 2 set S, as the first audit recommended; set to S2 in T-08 builder run 2 (second audit, n1) |
| 3.1 R2 FPC | C | C | m8 fixed |
| 3.1 R2 rank own | S2; D | S (Holm Thm 4.12(i); Pakusa p. 36); D | |
| 3.1 R2 rank other, CPT | O | O | |
| 3.1 R3 FPC | S | S + D | §4.10 |
| 3.1 R3 rank own | S2 | S (Holm Thm 4.12(i)) | |
| 3.1 R3 rank other | D | D, repaired | §4.6 |
| 3.1 R3 CPT | S; O | S; O | Pakusa Def. 5.1, Thm 5.12 not read, not added |
| 3.1 R4 | D | D | m5 fixed |
| 3.2 R1 | D | D | |
| 3.2 R2 (all) | as run 1 | as run 1 | |
| 3.2 R3 FPC | S | S + D | |
| 3.2 R3 rank own | O; D sketch | O; D sketch; remark without proof in Pakusa p. 109 | |
| 3.2 R3 rank other | S ($p=2$); D ($p$ odd) | does not decide [D, added in run 2, §4.6]; collapse on CFI: S (proof text) for $p=2$; D with gap (II) for $p$ odd | **the [D] "does not decide" goes beyond the audit's list** |
| 3.2 R3 CPT | S; O | S as a statement ($p=2$); S for Thm 6.13 with a remark for odd $p$; O | m3 |
| 3.3 R2 FPC | D ($p=2$) | D ($p=2$); C ($p$ odd) | m7 |
| 3.3 R3 rank | S ($p=2$); C | S as a statement; C | row of the translated systems not checked |
| 3.3 R3 CPT | S; O | S as a statement; O | |
| 3.4 R3 FPC | S | S + D | |
| 3.4 R3 rank, prime order | S2 | S (Holm Thm 4.12(i), Lemma 4.15) | form (b) is D, §4.9 |
| 3.4 R3 rank, other fixed $G$ | O | D (squarefree exponent); O (element of order $p^2$), reduced to cyclic factors [D] | D1 |
| 3.4 R3 rank, cyclic 2-groups | S | S + D | m6 |
| 3.4 R3 CPT | O; S2 | O; S (Pakusa Thm 6.13) | |
| §3.4 last paragraph | D | S (Pakusa p. 14, Thm 4.19) with the one line [D] | uses Thm 4.21(c), as the audit said |
| Prop. T | D | D; computed R3 (and audit X4, X5) | C6 withdrawn |
| Lemmas A, B, R2, T2 | D | D | computed by the audit's X1–X3 and by C1–C4 |

### 9.4 Computation in run 2
`python3 -I checks/T-06_rework_checks.py > checks/T-06_rework_checks.log`, about 6 s,
five checks, all pass. R0 checks the elimination routine over $\mathbb Z_{p^k}$
against brute force (360/360) before R1–R3 use it. `checks/T-06_table_checks.py` was not
changed and was not rerun in run 2.

## 10. Changes in T-08 builder run 2 (7 Dec 2026)

The three minor defects of the second audit (`ledger/2026-12-07-T-06-auditor-2.md`).
Marks and hypotheses only. No proof step was changed. No script was changed or rerun.
Not audited.

| # | Location | Change | Basis |
| --- | --- | --- | --- |
| 1 | header | records the second audit and points here | second audit |
| 2 | table 3.1, row 1, CPT | [S] becomes [S2]: Pakusa p. 13 is a survey sentence citing Blass, Gurevich, Shelah, who were not opened | n1 |
| 3 | §1, Pakusa, p. 13 entry | says that the sentence is a survey sentence and is used as [S2] | n1 |
| 4 | §9.3, row 3.1 R1 CPT | "Mark now" set to S2, with the history of the mark | n1 |
| 5 | §4.5, averaging, two new sub-bullets and the closing sentence | the hypothesis that automorphisms fix $G$ pointwise (fixed-ring and fixed-group encodings); where it can fail (D13's encoding (i), group in the structure); the closing sentence restricted to that hypothesis | n2 |
| 6 | header, computation bullet for `checks/T-06_rework_checks.py` | R1 tests only groups already written as products of prime-order factors; non-split presentations are tested by the second audit's Y1 | n3 |
| 7 | §4.9, mark of Lemma S | the same, with the groups and counts of Y1 | n3 |
| 8 | table 3.4, row 3, rank logic, squarefree exponent | "computed R1" qualified as in item 6; Y1 cited | n3 |
| 9 | §10 | this list | |

Not done here, from the second audit's follow-ups: the record that the two gaps on
Holm's number terms are closed (§§4.9, 8), and the rewrite of the dependence of 3.3 R3
rank and 3.4 R3 (cyclic 2-groups) as in its remark R2. Both are outside this run's
issue.
