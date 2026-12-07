# T-06. The kernel and cokernel table beyond the two-element field

Builder, first run, 7 Dec 2026. Answers Q6 of `STATE.md`. Nothing here is audited.

Status claimed for the table as a whole: **conjectured**. Single cells carry their own
mark:
- **[S]** sourced: statement read in the full text, with page; read depth given in §1.
- **[S2]** sourced at second hand: a source read in full reports it; the primary
  source was not opened.
- **[D]** derived here: the argument is in §4, gaps named there. Not audited.
- **[C]** conjectured: evidence and refuter given.
- **[O]** open: what is known is given.

Computation: `checks/T-06_table_checks.py`, log `checks/T-06_table_checks.log`
(six checks, all pass). They support Lemmas A and B and Propositions R2 and T2 on
small cases. They prove nothing about logics.

## 0. The answer to Q6 in brief

- **FPC.** Row 3 fails over every non-trivial finite abelian group [S]. Row 2 fails over
  $\mathbb Z_{2^k}$ and over every group of even order [D, conditional on Proposition U].
  Over $\mathbb Z_p$, $p$ odd, row 2 is **conjectured** to fail; no source supplies the
  hard instances. Rows 1 and 4 behave as over $\mathbb F_2$ [D].
- **Rank logic.** Over $\mathbb Z_p$ it decides rows 1 to 3 with $\mathrm{rk}_p$ [S2].
  Over $\mathbb Z_{p^k}$ it decides **row 2** with $\mathrm{rk}_p$ alone, by lifting
  digit by digit [D]. **Row 3** is where it fails: over the class of all rings
  $\mathbb Z_{2^i}$ the CFI query is not definable with rank operators over all primes,
  even over ordered base graphs (Lichter 2023, Thm 68) [S]. For a fixed ring
  $\mathbb Z_{2^i}$, $i\ge2$, and for odd $p$, row 3 is open.
- **Rank over other primes.** On instances whose automorphism groups are abelian
  $p$-groups with orbits ordered in FPC, rank over primes $q\ne p$ adds nothing to FPC
  (Grädel and Pakusa; Lichter, Lemma 23) [S].
- **CPT.** It decides row 3 on ordered or block-preordered instances over
  $\mathbb Z_{p^k}$: Abu Zaid and others, Thm 14 [S], and Lichter, Thm 68 [S]. In
  general it is open, as over $\mathbb F_2$.
- **The difference between $\mathbb Z_{2^i}$ and $\mathbb Z_2$.** The twist group is
  $\mathbb Z_{2^q}$, not $\mathbb Z_2$. The pair that Lichter shows inseparable differs
  by $2^{q-1}$. That is the element of order 2, and it lies in $2\cdot\operatorname{coker}$.
  Twists outside $2\cdot\operatorname{coker}$ are seen by $\mathrm{rk}_2$ after reduction
  mod 2 [D, sketch]. The kernel of these instances has exponent $2^q$, so it is not an
  $\mathbb F_2$-space.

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
  thesis [S2]. It is "conceivable" that rank operators over prime-power fields also fail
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
  $p\notin\Omega$ and $p$ is the characteristic of the CFI structures".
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
- **Cor. 4.2** (p. 16): for a fixed ring $R$ of characteristic $m$, the classes reducible
  to $\mathrm{Slv}(R)$ (quantifier-free, FO, FO-Turing) equal those reducible to
  $\mathrm{Slv}(\mathbb Z_m)$.
- **Thm 5.6** (p. 22): the inverse of an invertible matrix is FPC-definable (1) over
  commutative rings with a linear order, and (2) over rings that split into
  $k$-generated local rings. p. 21: over finite fields this is due to Blass, Gurevich,
  Shelah 2002 [S2].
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
  $\mathrm{rk}(M)=\mathrm{rk}(M\,|\,b)$, citing Dawar, Grohe, Holm, Laubner 2009 [S2].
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

**Not opened (for the owner).**
- Pakusa, PhD thesis, RWTH 2016. The file
  `sources/pdf/Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-publications-567588.pdf`
  is a 248-byte bot-check page, not the thesis. Lichter's Thm 2 and the remark on
  numeric variables come from it.
- Dawar, Grohe, Holm, Laubner, LICS 2009 (rank logic, solvability over $\mathbb F_p$).
- Dawar and Holm, ICALP 2012 (the games).
- Holm's thesis, for the prime-power fields statement. The copy in `sources/pdf/` was
  not searched for it.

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

**Proposition T** [D, §4.2; computed C6 for the boundary map]. For connected $G$,
$$H^1=\mathbb Z_{2^q}^E\big/\big\langle\text{zero-sum vectors on stars}\big\rangle\;\cong\;\mathbb Z_{2^q},$$
by $g\mapsto\sum_e g(e)$. This is the form of T-04 with $\mathbb Z_{2^q}$ in place of
$\mathbb Z_2$. With Lichter's classification (p. 10, stated without proof), the
isomorphism type of $\mathrm{CFI}_{2^q}(G,g)$ is the class of $g$ in $H^1$. The
automorphisms over $G$ form a cycle space over $\mathbb Z_{2^q}$, a group of exponent
$2^q$ (consistent with L Lemma 5; not derived here).

Lichter's inseparable pair (Thm 67) has classes that differ by $2^{q-1}$. This is the
unique element of order 2 in $H^1$, and for $q\ge2$ it lies in $2H^1$ (C6, last lines).

## 3. The table

Rows as in `STATE.md` E2. Columns: FPC; rank logic with $\mathrm{rk}_p$ for the prime
$p$ of the ring ("own"); rank logic with operators $\mathrm{rk}_q$, $q\ne p$ only
("other"); CPT. "Decides" refers to solvability, "defines" to the solution. Arguments
for [D] cells are in §4.

### 3.1 $\mathbb Z_p$, $p$ odd (a field)

| Row | FPC | rank, own $p$ | rank, other $q$ | CPT |
| --- | --- | --- | --- | --- |
| 1. ker 0, coker 0 | defines the solution [S2 inverse; D for $I\ne J$] | the same | the same | the same [D: FPC $\subseteq$ CPT] |
| 2. ker 0, coker $\ne0$ | **[C]** does not decide (conjecture $U_p$, §5) | decides [S2: GP p. 2]; defines the solution [D, §4.3, $k=1$] | **[O]** | **[O]** |
| 3. ker $\ne0$, coker $\ne0$ | does not decide [S: ABD Thm 9] | decides [S2: GP p. 2] | does not decide [D, §4.6] | CES instances decided [S: AZ Thm 14]; in general **[O]** |
| 4. ker $\ne0$, coker 0 | always solvable; no single solution definable in general [D, §4.5] | the same | the same | the same |

### 3.2 $\mathbb Z_{p^k}$, $k\ge2$ fixed

| Row | FPC | rank, own $p$ | rank, other $q$ | CPT |
| --- | --- | --- | --- | --- |
| 1 | defines the solution [D, §4.4, from D13 Thm 5.6] | the same | the same | the same |
| 2 | $p=2$: does not decide [D, §4.7, conditional on U]. $p$ odd: **[C]** | decides and defines [D, §4.3] | **[O]** | **[O]** |
| 3 | does not decide [S: ABD Thm 9] | **[O]**; $\mathbb Z_4$ stated open (L pp. 60–61). For $p=2$, twists outside $2H^1$ are seen [D, §4.8, sketch] | collapses to FPC on CFI instances over ordered bases [S for $p=2$: L Lemma 23; D for $p$ odd, §4.6] | CES instances decided [S: AZ Thm 14]; CFI over ordered bases decided for $p=2$ [S: L Thm 68]; in general **[O]** |
| 4 | as for $\mathbb Z_p$ [D, §4.5] | the same | the same | the same |

### 3.3 The class of all $\mathbb Z_{p^i}$, ring in the input

| Row | FPC | rank logic (uniform $\mathrm{rk}$, all primes) | CPT |
| --- | --- | --- | --- |
| 1 | defines the solution [D, §4.4, D13 Thm 5.6(1) with the FP order of $\mathbb Z_{p^n}$] | the same | the same |
| 2 | does not decide [D for $p=2$, conditional on U] | decides and defines [D, §4.3, uniform form] | **[O]** |
| 3 | does not decide [S] | **$p=2$: does not decide, even over ordered base graphs [S: L Thm 68 for the CFI query; for linear systems the statement on L p. 2, translation not checked]**. $p$ odd: **[C]** the same (§5.3) | CFI over ordered bases, $p=2$: decides [S: L Thm 68]; in general **[O]** |
| 4 | as above | the same | the same |

### 3.4 Finite abelian groups

| Row | FPC | rank logic | CPT |
| --- | --- | --- | --- |
| 1 | defines the solution [D, §4.4] | the same | the same |
| 2 | $|G|$ even: does not decide [D, §4.7, conditional on U]. $|G|$ odd: **[C]** | fixed $G$: $\mathrm{FPR}_\Omega$ with $\Omega$ the primes dividing $|G|$ decides and defines [D, §4.3] | **[O]** |
| 3 | does not decide, for every non-trivial $G$ [S: ABD Thm 9] | fixed $G$ of prime order: decides [S2]. Other fixed $G$: **[O]**. The class of all cyclic 2-groups: does not decide [S: L, as in 3.3] | **[O]**; positive for ordered abelian colours [S2: L Thm 2, from Pakusa's thesis, not opened] |
| 4 | always solvable; no single solution in general [D] | the same | the same |

Reductions between the classes (D13) [S]. Groups reduce to commutative rings
(DTC, Thm 2.2). Commutative rings reduce to local rings (FO-Turing, Thm 3.5).
$k$-generated local rings, which include $\mathbb Z_{p^k}$, reduce to cyclic groups
(FP-Turing, Cor. 3.7). These reductions concern solvability only. **Whether they
preserve trivial kernels was not checked**, so they are not used for row 2.
Different primes do not reduce to each other: if $\mathrm{Slv}(\mathbb F_q)$ were
FPC-Turing reducible to $\mathrm{Slv}(\mathbb F_p)$ with $p\ne q$, then
$\mathrm{FPS}_q\le\mathrm{FPS}_p$, against GP Thm 3(a), (d) on $K_q$ [D, one line].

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
each edge end, was not checked against the relations $E_{\{x,y\},c}$. The
classification itself is Lichter's statement, without proof in the paper.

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
[S2: GP p. 2]. The digit is defined by self-reduction (as in T-02, 4.4):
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
kernel is trivial iff each component kernel is. Use $\mathrm{rk}_{p_\ell}$ on each.

**Gaps.** The rank criterion for solvability was read only at second hand. The rank
term over a matrix with one extra row for parameter $j$ is standard but not written out.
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
$x=y=2^{-1}$ (C5). By GP Lemma 5 [S], if the automorphisms acting form a $q$-group,
$q\ne p$, a fixed solution always exists. So "no single solution in general" needs
automorphisms with a $p$-part.

### 4.6 Rank over other primes, row 3
Over $\mathbb F_q$: suppose $\mathrm{FPR}_\Omega$, $q\notin\Omega$, defines
$\mathrm{Slv}(\mathbb F_q)$. The system of GP pp. 18–19 is FO-definable in
$\mathrm{CFI}_q(G,\vec d)$, and solvable iff $\sum\vec d=z$ (Lemma 18) [S]. So
$\mathrm{FPR}_\Omega$ would decide the CFI query on $K_q$. That would give
$\mathrm{FPS}_q\le\mathrm{FPR}_\Omega=\mathrm{FPC}$ on $K_q$ (Thm 3(a), (b)), against
Thm 3(c), (d). Gap: the substitution of a definable system into a formula, and closure
of $\mathrm{FPR}_\Omega$ under FO-interpretations, are standard and not written out.
Whether $K_q$ is exactly the class of those CFI structures was not checked (pp. 14–18
not read).

Over $\mathbb Z_{p^k}$, $p$ odd: L p. 17 says the translation is not specific to 2. It
needs conditions (I) and (II) of GP p. 8: abelian $p$-group automorphisms, as in L
Lemma 5 with $p$ for 2, and FPC-orderable orbits. **(II) was not checked for CFI over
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
- Refuted by: an FPC (or $C^k$) procedure that decides solvability of row-2 systems over
  $\mathbb Z_3$. Or a proof that every rigid structure carrying an FO-interpretable
  $\mathbb Z_p$-system with trivial kernel admits an FPC-definable order on its
  variables.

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
  input. The same instances are in CPT (Thm 68) [S]. So row 3 is the first row where
  rank logic and CPT part.
- **What it leaves open.** Each fixed ring $\mathbb Z_{2^i}$; $\mathbb Z_4$ is named as
  open (pp. 60–61), and $q$ grows with the arity $k$. Odd $p$ (Conjecture L$_p$). Rows
  1, 2 and 4, which it does not address; by §4.3, row 2 is not where rank logic fails.
  Prime-power field operators (p. 4). CPT on unordered base graphs.
- **What separates $\mathbb Z_{2^i}$ from $\mathbb Z_2$.**
  1. The kernel, the automorphisms over the base, has exponent $2^q$. Over $\mathbb Z_2$
     it is an $\mathbb F_2$-space, and $\mathrm{rk}_2$ reads it.
  2. The twist group is $H^1\cong\mathbb Z_{2^q}$. The hidden twist $2^{q-1}$ has order
     2 but depth $q-1$, while twists of depth 0 are seen by $\mathrm{rk}_2$ (§4.8,
     sketch).
  3. Rank over odd primes adds nothing, because the automorphism groups are 2-groups
     (Lemma 23).

  In the language of E2: over $\mathbb Z_2$ the class of $b$ in the cokernel is all
  there is. Over $\mathbb Z_{2^q}$ its depth in the filtration
  $p^d\operatorname{coker}$ matters, and rank over a field sees only the top layer, by
  the sketch. **Conjectured**, not derived, beyond §4.8.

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

## 8. Not verified

- The proofs in Lichter of Lemma 58 and Theorems 67–68 (blurrers, Sections 6–9): not
  read.
- Rank decides solvability over $\mathbb F_p$: read only at second hand (GP p. 2, L
  p. 2); DGHL 2009 not opened.
- The classification of CFI structures over $\mathbb Z_{2^q}$ by $\sum g$: Lichter
  states it without proof; Proposition T is the cohomological form, derived here.
- The translation of the CFI query over $\mathbb Z_{2^i}$ into linear systems: stated
  on L p. 2, not found as a lemma, not checked.
- The gaps named in §§4.2–4.8, in particular: the width-2 interpretation lemma (4.7),
  condition (II) for odd $p$ (4.6), the mod-2 quotient (4.8), and FPC arithmetic in $G$
  (4.4).
- Whether the reductions of D13 preserve trivial kernels.
- The arXiv v5 text of Lichter against the J. ACM text, and arXiv v1 of Grädel–Pakusa
  against the journal text.
