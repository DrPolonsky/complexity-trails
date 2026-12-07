# H-09. The unread inputs of Lemma 74 of Pago 2023

Scout run of 7 Dec 2026. Nothing here is audited. Markers: [sourced] (statement read in
the full text, read depth given), [derived here] (argument written here, unaudited),
[computed] (script and log in `checks/`), [not verified].

**Answer in one paragraph.** The proof of Lemma 74 (arXiv 2302.05426 v1, appendix 10.4)
takes three results from outside: Theorem 85 (Babai 2015, Thm 3.2.1, which rests on
Cameron 1981 and Maróti 2002), Lemma 89 (cited as Babai, Cameron, Pálfy 1982, Lemma 2.2)
and the Jordan–Hölder theorem. It also uses one fact it does not state (step L88-1b of
H-05). The Pálfy paper supplied by the owner is not one of these, and it cannot replace
Lemma 89. I could not open Babai, Cameron, Pálfy 1982. The book of Dixon and Mortimer
(held) contains, with proofs, what is needed to replace all three inputs:
Thm 5.2A gives the unstated fact; Thms 5.3A and 5.6A (combined as Thm 5.6B) give a
weaker form of Lemma 89 that is enough for Cor 90; the same two theorems dispose of
Case 3 of Lemma 88 without Theorem 85. With these replacements Lemma 74 rests only on
statements read in a held source. The replacement arguments (Sections 4 to 6) are
[derived here] and need an audit before Lemma 74 can move.

## 0. Sources and read depth

| Key | Identifier (resolved this run) | Read depth |
| --- | --- | --- |
| Pago23 | arXiv 2302.05426 v1; TeX `fullVersion.tex` and `fullVersion.bbl` from `sources/pdf/Pago2023-arXiv2302.05426v1-source.tar.gz`, unpacked in the session scratchpad | Read in full: bibliography (`.bbl`); TeX lines 2316 to 2324 (Lemma 74 and the remark before it); 2928 to 3123 (appendix 10.4: intro, Thm 85, Lemmas 86 to 88 with proofs, Lemma 89, Cor 90 with proof, proof of Lemma 74) |
| BCP82 | doi 10.1016/0021-8693(82)90323-4. Crossref: "On the orders of primitive groups with restricted nonabelian composition factors", L. Babai, P. J. Cameron, P. P. Pálfy, J. Algebra 79(1), 161–168, Nov 1982. Matches Pago23's bib entry and the chair's identifier | **Not read.** No open copy obtained (Section 3). Known only through secondary statements: DM96 p. 176, Pálfy82 p. 127 |
| Pálfy82 | doi 10.1016/0021-8693(82)90281-2. Crossref: "A polynomial bound for the orders of primitive solvable groups", P. P. Pálfy, J. Algebra 77, 127–137, July 1982. Matches the first page of the supplied file | Full text, 11 pp. (OCR text layer; pp. 127, 128, 133 also read in the page image). Statements of Thms 1 to 3, Lemmas 1, 2 read; proofs skimmed |
| DM96 | doi 10.1007/978-1-4612-0731-3. Crossref: J. D. Dixon, B. Mortimer, *Permutation Groups*, GTM 163, Springer 1996. Local file: `sources/pdf/Dixon-Mortimer-1996-Permutation-Groups-GTM163-book-scan.pdf` (two book pages per PDF page) | Read in the page image: Thm 3.3B with proof (p. 79); Sect. 5.2 opening, Thm 5.2A, Lemma 5.2A with proof, proof of Thm 5.2A, Cor 5.2A with proof, Exercises 5.2.1 to 5.2.6, Thm 5.2B statement (pp. 147 to 150); Thm 5.3A statement (p. 154); Lemma 5.6C with proof, Thm 5.6A statement (p. 166); Thm 5.6B statement and the paragraph after it (p. 167); Sect. 5.8, Thm 5.8A with proof, Thm 5.8B statement and solvable-case proof (pp. 173 to 175; p. 175 in the text layer only); Sect. 5.9 Notes (p. 176). Not read: the proofs of Thms 5.3A and 5.6A |
| PS80 | doi 10.1112/blms/12.4.303. Crossref: C. E. Praeger, J. Saxl, "On the orders of primitive permutation groups", Bull. LMS 12, 303–307, 1980 | **Not held, not read.** Statement known from DM96 pp. 167 and 176 |
| Cam81 | doi 10.1112/blms/13.1.1. Crossref: P. J. Cameron, "Finite permutation groups and finite simple groups", Bull. LMS 13, 1–22, 1981 | Not read (behind Thm 85) |
| Mar02 | doi 10.1016/S0021-8693(02)00646-4. Crossref: A. Maróti, "On the orders of primitive groups", J. Algebra 258, 631–640, 2002 | Not read (behind Thm 85) |

## 1. What the proof of Lemma 74 needs (task 1)

Read from Pago23, TeX 2928 to 3123, and the bibliography.

| Input | Where used | Citation in Pago23 | Status before this run |
| --- | --- | --- | --- |
| Thm 85 (TeX 2948 to 2953, p. 72) | Case 3 of Lemma 88 (TeX 3066 to 3075) | "Theorem 3.2.1 in" Babai, arXiv 1512.03547 (bib key `babai`), with the order bound corrected by Pago | Statement sourced in Babai15 (H-05). Rests on Babai's Thm 3.2.3, attributed by Babai to Cameron 1981 and Maróti 2002, not read |
| Lemma 89 (TeX 3077 to 3080, p. 77) | Cor 90 (TeX 3084 to 3101), hence Lemma 74 | "Lemma 2.2 in" Babai, Cameron, Pálfy, J. Algebra 79(1):161–168, 1982 (bib key `babaiCameronPalfy`) | Not read |
| Jordan–Hölder | Lemma 86 (TeX 2955 to 2965) | Rose 2009, doi 10.1007/978-1-84882-889-6_9 | Standard; not opened |
| Unstated fact (L88-1b) | Lemma 88, Case 1, "$G$ acts on $\Omega$ as $\mathrm{Alt}_m$, for $m=\lvert\Omega\rvert$" (TeX 3016, p. 74) | None | Derived in the H-05 audit from Bochert's theorem (secondary source) |

The appendix (TeX 2928 to 3140) cites exactly four works: `babai` (twice),
`babaiCameronPalfy`, `dixonMortimer`, `Rose2009` (TeX search). Dixon and Mortimer is
cited there for definitions only (TeX 2940), and before Lemma 74 as an analogy: "the lemma works
similarly as Theorem 5.2 B in" DM96, with index $n^k$ there and $2^{nk}$ here (TeX 2318).
Nothing else from the literature enters the proof. Simplicity of $\mathrm{Alt}_m$,
$m\ge5$, and the normal subgroups of $\mathrm{Sym}_m$, $\mathrm{Alt}_m$ are used without
citation (Lemma 87, Case 3); they are standard (DM96 p. 79 ends a proof that the
alternating group is simple).

## 2. The supplied Pálfy paper (task 2)

**It is not one of the inputs, and it cannot replace one.** [sourced, full text]

- Pálfy82 is a different paper from BCP82. Its reference [1] is BCP82, listed as "J.
  Algebra, to appear" (p. 137).
- Content. Thm 1 (p. 128): a primitive solvable permutation group $T$ of degree
  $n=p^k>1$ has $\lvert T\rvert\le24^{-1/3}n^{c_p}$, with $c_p$ given explicitly; the
  largest is $c_3=1+\log_9(48\cdot24^{1/3})=3.24399\ldots$, and the bound is attained for
  infinitely many powers of every prime. Thm 2 (p. 134): the largest transitive solvable
  subgroup of $\mathrm{S}_n$ is a specified wreath product, with an explicit order
  $\sigma(n)$. Thm 3 (p. 135): the largest order $\sigma^*(n)$ of a primitive solvable
  group of degree $n=p^k>2$, as a maximum of at most three expressions. Lemmas 1 and 2:
  maximal irreducible solvable linear groups and maximal transitive solvable groups that
  are primitive. On p. 133 Pálfy quotes Dixon 1967, Thm 3: a (transitive) solvable
  $R\le\mathrm{S}_r$ has $\lvert R\rvert\le(24^{1/3})^{r-1}$.
- Comparison with Lemma 89. Lemma 89 bounds every permutation group of degree $n$ with no
  alternating composition factor of degree $>C$; such groups may have any other
  nonabelian composition factors. Pálfy82 treats solvable groups only. The solvable
  special case of Lemma 89 follows from the quoted Dixon bound ($24^{1/3}<6$), but that
  bound is quoted there, not proved; it is proved in DM96 Thm 5.8B (pp. 174 to 175,
  solvable case read), where the notes (p. 176) cite Dixon 1967 and Pálfy 1982 for it.
- What Pálfy82 says about BCP82 (p. 127, secondary): primitive groups of degree $n$ "in
  which all nonabelian simple sections have orders less than a fixed integer $K$" have
  order at most $n^{c(K)}$. That is BCP82's main theorem, not its Lemma 2.2.

## 3. Babai, Cameron, Pálfy 1982 (task 3)

**Identifier.** Resolved above; title, first author, year, volume and pages agree with
Pago23's bibliography and with the chair's memory.

**Attempts to open it (7 Dec 2026).**
- `https://doi.org/10.1016/0021-8693(82)90323-4` redirects to
  `linkinghub.elsevier.com/retrieve/pii/0021869382903234`.
- ScienceDirect article page and its `/pdf` link: HTTP 403 (bot protection), both by
  direct request and by the web fetch tool.
- Crossref lists a publisher licence "open-access/userlicense/1.0" from 17 July 2013
  (Elsevier open archive). Unpaywall: `is_oa` true, `oa_status` bronze, publisher host
  only, no repository copy, no direct PDF URL.
- Elsevier article API: HTTP 429. A CORE download link found by search: HTTP 403
  (challenge page). St Andrews research portal: metadata only, links to the DOI.
- A further attempt through other publisher endpoints was declined by the session's
  permission system; not pursued.
- Web search for the paper's title with "pdf", and for the wording of Lemma 2.2: no
  open copy and no verbatim quotation of Lemma 2.2 found.

So Lemma 2.2 was **not read**. The paper is free to read at the publisher in a browser;
the owner is asked to save it (Section 8).

**Secondary statements, compared with Lemma 89.** Lemma 89 (Pago23, p. 77): *a permutation
group $G$ of degree $n$ with no composition factor isomorphic to an alternating group of
degree $>C$ has $\lvert G\rvert\le C^{n-1}$ ($C\ge6$).* DM96, Notes, p. 176, on Thm 5.8A:
"Using the Wielandt–Praeger–Saxl bound discussed above, Babai et al. (1982) proves that if
$k\ge6$ and $G\le S_n$ has no section isomorphic to $A_k$, then $\lvert G\rvert\le k^n$."
This does not say which result of BCP82 it reports. The two statements differ in three
ways:
1. Hypothesis: DM's account excludes a *section* $\cong A_k$; Lemma 89 excludes only
   *composition factors* $\cong A_m$, $m>C$. The second is strictly weaker. Example:
   $\mathrm{PSL}_d(2)$ on the $2^d-1$ points of projective space is simple; for
   $5\le d\le40$ its order is not $m!/2$ for any $m$ (T6; $d=4$ gives $A_8$), so it has
   no alternating composition factor; it contains the permutation matrices, hence
   $\mathrm{Sym}_d$, so it has a section $\cong A_d$. With $d=C+1\ge7$ it satisfies
   Lemma 89's hypothesis and violates the one DM reports.
2. Bound: $k^n$ against $C^{n-1}$.
3. Threshold: $k\ge6$ for the excluded $A_k$, against "degree $>C$", $C\ge6$.

Whether BCP82 Lemma 2.2 reads as Pago23 quotes it is **not determined**. Section 4 shows
that Pago23's statement is true given Praeger–Saxl, so a misquotation, if any, would not
make Lemma 89 false.

**DM96 as a fallback (task 3, second half).** DM96 has no statement with Lemma 89's
explicit constant. Its Thm 5.8A (p. 173, proof read) is the qualitative form: *if $\mathcal
C$ is a nonempty class of finite groups closed under subgroups and homomorphic images and
not containing every finite group, there is $c>1$ with $\lvert G\rvert\le c^{n-1}$ for all
$G\le S_n$ in $\mathcal C$.* Its $c$ is not explicit, and its class is section-closed. Cor 90
needs a base that grows at most linearly in the excluded degree, so Thm 5.8A as stated
does not suffice. Its proof method does (Section 4).

## 4. Lemma 89 and a weaker form that suffices (replaces BCP82) [derived here]

Write $\mathrm{alt}(X)$ for the largest $m\ge5$ with $\mathrm{Alt}_m$ a composition
factor of $X$, and $0$ if there is none. By Jordan–Hölder, for $N\lhd X$:
$\mathrm{alt}(N)\le\mathrm{alt}(X)$ and $\mathrm{alt}(X/N)\le\mathrm{alt}(X)$.

**Lemma P.** Let $C\ge6$ be real. Suppose every primitive $G\le\mathrm{Sym}_n$ that does
not contain $\mathrm{Alt}_n$ satisfies $\lvert G\rvert\le C^{n-1}$ (all $n$). Then every
$G\le\mathrm{Sym}_n$ with $\mathrm{alt}(G)\le C$ satisfies $\lvert G\rvert\le C^{n-1}$.

*Proof.* Induction on $n$; $n=1$ is trivial.
(a) $G$ intransitive, $\Delta$ an orbit, $\Gamma$ its complement. $g\mapsto(g^\Delta,
g^\Gamma)$ embeds $G$ in $G^\Delta\times G^\Gamma$. Both factors are quotients of $G$, so
their $\mathrm{alt}$ is $\le C$; by induction $\lvert G\rvert\le C^{\lvert\Delta\rvert-1}
C^{\lvert\Gamma\rvert-1}\le C^{n-1}$.
(b) $G$ transitive with $b$ blocks of size $a$, $1<a<n$. Let $N$ be the kernel on blocks.
$G/N\le\mathrm{Sym}_b$ is a quotient of $G$: $\lvert G/N\rvert\le C^{b-1}$. $N$ embeds in
$\prod_iN^{B_i}$; each $N^{B_i}$ is a quotient of $N\lhd G$, so
$\mathrm{alt}(N^{B_i})\le C$ and $\lvert N^{B_i}\rvert\le C^{a-1}$. Hence $\lvert
G\rvert\le C^{b(a-1)}C^{b-1}=C^{n-1}$. (Unlike DM96's proof of Thm 5.8A, no subgroup of
$G$ other than a normal one is used; that is what lets the hypothesis be on composition
factors.)
(c) $G$ primitive. If $G\ge\mathrm{Alt}_n$ and $n\ge5$, then $\mathrm{Alt}_n\lhd G$ is a
composition factor, so $n\le C$ and $\lvert G\rvert\le n!\le n^{n-1}\le C^{n-1}$. If
$G\ge\mathrm{Alt}_n$ and $n\le4$: $\lvert G\rvert\le n!\le6^{n-1}$. Otherwise the
hypothesis applies. $\square$

**Lemma 89 as Pago23 states it** follows from Lemma P and PS80 ($\lvert G\rvert<4^n$ for
primitive $G$ not containing $\mathrm{Alt}_n$): $4^n\le6^{n-1}$ for $n\ge5$, and every
primitive group of degree $\le4$ contains $\mathrm{Alt}_n$. [derived here; PS80 not read;
DM96 p. 176 remarks that PS80's proof "is very computational, and not all the details are
spelled out".]

**Lemma 89′.** There is an absolute constant $C_0$ such that the conclusion of Lemma 89
holds for every $C\ge C_0$. One may take $C_0=81504$. [derived here, on DM96; computed]
*Proof.* A primitive $G$ not containing $\mathrm{Alt}_n$ is either not 2-transitive,
and then $\lvert G\rvert<\exp(4\sqrt n(\ln n)^2)$ (DM96 Thm 5.3A(iii), p. 154), or a
proper 2-transitive group, and then $\lvert G\rvert\le\exp(72(\ln n)^3)$ (DM96 Thm 5.6A,
p. 166). DM96 Thm 5.6B (p. 167) is this combination. Both bounds are $\le6^{n-1}$ for
$n\ge n_1=81504$ (T1 in `checks/H-09_thresholds.log`; checked to $3\cdot10^6$, and both
differences have positive, increasing derivative beyond $n_1$). For $n<n_1$,
$\lvert G\rvert\le n!\le n^{n-1}\le C^{n-1}$. Lemma P applies. $\square$

**Cor 90, uniform form, from Lemma 89′.** For every $k$ and every
$n>C_0\,e\,2^k$, every $G\le\mathrm{Sym}_n$ with $[\mathrm{Sym}_n:G]\le2^{nk}$ has a
composition factor $\mathrm{Alt}_a$ with $a>n/(e2^k)$.
*Proof.* As in the H-05 repair, with $C=\max(C_0,\mathrm{alt}(G))$:
$(n/e)^n\le n!\le2^{nk}C^{n-1}<(2^kC)^n$, so $C>n/(e2^k)>C_0$, hence
$C=\mathrm{alt}(G)$. $\square$ The constant $c=1/(e2^k)$ of H-05 is unchanged; only the
threshold in $n$ grows (T5).

## 5. The unstated fact at L88-1b (task 4) [sourced; application derived here]

**Fact.** For $m\ge9$, if a group $K\cong\mathrm{Alt}_m$ acts faithfully and
transitively on a set $\Omega$ with $\lvert\Omega\rvert<\binom m2$, then
$\lvert\Omega\rvert=m$ and $K=\mathrm{Alt}(\Omega)$ as a subgroup of
$\mathrm{Sym}(\Omega)$.

**Source.** DM96 Thm 5.2A (p. 147; proof pp. 148 to 149, read). Let $A=\mathrm{Alt}(\Omega')$,
$n=\lvert\Omega'\rvert\ge5$, $1\le r\le n/2$, and $G\le A$ with $\lvert A:G\rvert<\binom nr$.
Then (i) $A_{(\Delta)}\le G\le A_{\{\Delta\}}$ for some $\Delta$ with $\lvert\Delta\rvert<r$;
or (ii) $n=2m'$, $G$ is imprimitive with two blocks of size $m'$ and
$\lvert A:G\rvert=\frac12\binom n{m'}$; or (iii) one of six exceptions, all of degree
$\le9$: imprimitive $(n,r,\lvert A:G\rvert)=(6,3,15)$, and primitive
$(5,2,6)$, $(6,2,6)$, $(7,2,15)$, $(8,2,15)$, $(9,4,120)$, each listed with its least $r$.
(The symbol before "5" in the hypothesis is faint in the scan; Thm 5.2B on p. 150 reads
$n\ge5$. The use below has $n\ge9$.)

**Derivation.** Transport the point stabiliser $K_\omega$ to a subgroup $L\le\mathrm{Alt}_m$
of index $\lvert\Omega\rvert$. Apply Thm 5.2A with $r=2$. Case (ii) needs
$\frac12\binom{m}{m/2}<\binom m2$, false for $m\ge8$ (T3). Case (iii): the exceptions with
least $r\le2$ have degree $\le8$; $(9,4,120)$ has index $120\ge\binom92$. So (i) holds:
$\Delta=\emptyset$ gives $L=\mathrm{Alt}_m$, impossible for a faithful action on more than
one point; $\Delta=\{\alpha\}$ gives $L=A_{(\alpha)}$, index $m$. So
$\lvert\Omega\rvert=m$, and $K\le\mathrm{Sym}(\Omega)$ has index 2, hence is normal and
contains all squares, among them all 3-cycles; so $K=\mathrm{Alt}(\Omega)$. $\square$

**Use at L88-1b.** There $K=G^\Omega\cong\mathrm{Alt}_m$, $m\ge cn$, is transitive on the
orbit $\Omega$, $\lvert\Omega\rvert\le n$. For $n\ge9/c$ and $n>(2/c+1)/c$ we have $m\ge9$
and $\binom m2\ge\binom{\lceil cn\rceil}2>n$, so the Fact gives
$G^\Omega=\mathrm{Alt}(\Omega)$, which is what the paper asserts. The threshold depends on
$c$ only.

**Second route.** The H-05 audit derived the same fact for $m\ge9$ from Bochert's
theorem, read then only in a secondary source. Bochert's theorem is DM96 Thm 3.3B
(p. 79), read with its proof: a proper primitive group of degree $n$ has a base of size
$\le n/2$, so $\lvert G\rvert\le n(n-1)\cdots(n-\lfloor n/2\rfloor+1)$. That derivation now
also rests on a read primary-text proof; its own counting is still unaudited.

**Inside DM's proof.** For large $n$ the proof of Thm 5.2A uses Bochert (Thm 3.3B), Lemma
5.2A (proved on p. 148), Exercise 2.6.2 (embedding in a wreath product), Thm 1.6B
(orbits of a normal subgroup of a transitive group have equal length; not reopened) and
Exercise 5.2.1, $\frac12\lfloor(n+1)/2\rfloor!>\binom n{\lfloor n/2\rfloor}$ for $n\ge15$ and
$n=13$, left to the reader. T2 confirms Exercise 5.2.1 for $5\le n\le3000$; it fails
exactly at $n\le12$ and $n=14$, as the exercise says.

## 6. Theorem 85 is not needed (removes Cameron and Maróti) [derived here]

Case 3 of Lemma 88 (TeX 3066 to 3075): $G\le\mathrm{Sym}_d$ primitive, $cn\le d\le n$, with
a composition factor $\mathrm{Alt}_m$, $m\ge cn$.
- If $G\ge\mathrm{Alt}([d])$: take $H=\mathrm{Alt}([d])$ and $A=[d]$. $A$ is an
  $H$-orbit, $\lvert A\rvert=d\ge m\ge cn$, and $\mathrm{Alt}(A)\le H^{(\emptyset)}=H$.
  This is case (i).
- Otherwise $G$ is proper primitive. By DM96 Thms 5.3A(iii) and 5.6A,
  $\ln\lvert G\rvert\le\max(4\sqrt d(\ln d)^2,72(\ln d)^3)\le\max(4\sqrt n(\ln n)^2,
  72(\ln n)^3)$. Also $\lvert G\rvert\ge m!/2\ge\lceil cn\rceil!/2$. For $n\ge n_2(c)$ the
  two bounds contradict each other (T4: $n_2\approx1.1\cdot10^5$, $6.0\cdot10^5$,
  $3.2\cdot10^6$ for $c=1/(e2^k)$, $k=1,2,3$; existence is clear since the left side is
  $\Theta(n\ln n)$ and the right side $o(n)$).

So for $n\ge n_2(c)$, Case 3 always ends in (i), the Johnson-group analysis is not
needed, and Case 3 adds nothing to $\ell$. The threshold depends on $c$ only, so the
uniformity remark of H-05 (last row of its table) is kept.

## 7. Conclusion (task 5)

With Sections 4 to 6 in place of the paper's citations, the proof of Lemma 74 (the H-05
step table with its repairs, which passed audit for the steps marked C and C+r) uses
from outside only:
1. DM96 Thm 5.2A (statement read; proof read) for L88-1b;
2. DM96 Thm 5.3A(iii) and Thm 5.6A (statements read; proofs in the book not read), for
   Lemma 89′ and for Case 3;
3. the Jordan–Hölder theorem, simplicity of $\mathrm{Alt}_m$ ($m\ge5$) and the normal
   subgroups of $\mathrm{Sym}_m$, $\mathrm{Alt}_m$ ($m\ge5$): standard.

BCP82 Lemma 2.2, Babai's Thm 3.2.1, and Cameron's and Maróti's theorems are then no
longer used. Reading them would only check Pago23's citations.

**Recommendation.** Lemma 74 may move from derived to **proved on sourced inputs** after
an audit that (a) checks the three DM96 statements against the scan, (b) checks Lemma P,
Lemma 89′ and the uniform Cor 90 (Section 4), the Fact and its use (Section 5) and the
Case 3 replacement (Section 6), and (c) reruns `checks/H-09_thresholds.py`. Until then
Lemma 74 stays derived. Lemma 89 *as Pago23 states it* stays derived on PS80 (not held);
it is not needed.

## 8. For the owner

- **Babai, Cameron, Pálfy 1982**, doi 10.1016/0021-8693(82)90323-4. Elsevier open
  archive; free to read in a browser at
  `https://www.sciencedirect.com/science/article/pii/0021869382903234`, but automated
  requests get HTTP 403. Suggested file name:
  `sources/pdf/Babai-Cameron-Palfy-1982-orders-primitive-groups-restricted-composition-factors-JAlgebra79.pdf`.
  Needed only to check the citation of Lemma 89, not for the proof of Lemma 74.
- Optional: Praeger and Saxl 1980, doi 10.1112/blms/12.4.303 (gives Lemma 89 with
  $C\ge6$ through Lemma P). Cameron 1981 (doi 10.1112/blms/13.1.1) and Maróti 2002
  (doi 10.1016/S0021-8693(02)00646-4) are no longer needed for Lemma 74.

## 9. Not verified

1. BCP82: not read. What its Lemma 2.2 says is not determined.
2. PS80: not read; used only for Lemma 89 in its sharp form, which the proof no longer
   needs.
3. DM96 Thms 5.3A and 5.6A: statements read; their proofs (Babai's and Pyber's
   arguments as given in the book) not read. DM96 Thm 1.6B and Exercise 2.6.2, used
   inside the proof of Thm 5.2A, not reopened.
4. Sections 4 to 6: my arguments, unaudited.
5. T1 and T4 are floating-point computations (`math.lgamma`, `math.log`); T4 scans a 1%
   grid and refines linearly near the last failure. Only the existence of the thresholds
   is used.
6. Jordan–Hölder (Rose 2009) not opened; standard.
7. The OCR of Pálfy82 is poor in places; its statements were checked in the page images
   of pp. 127, 128 and 133 only.
