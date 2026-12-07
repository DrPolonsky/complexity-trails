# H-08. Dixon and Mortimer, Section 5.2: the theorems as the book states them

Scout runs 1 and 2 of 7 Dec 2026. Status claimed: **sourced** for Sections 1 and 2
(statements read in the full text of the owner's scan, read depth below). Items marked
**[derived, H-08]** are short arguments of mine. Run 1 was audited
(`ledger/2026-12-07-H-08-auditor-1.md`, pass, defects D1 to D4); the audit checked the derived
items and computed them for small $n$. Theorem 5.2B remains a statement of the book without a
proof in the book. Section 4 lists the edits for H-02; in run 2 they were applied as the audit
allowed. Section 6 lists the changes made in run 2.

## 0. Source

| Item | Value |
| --- | --- |
| Citation | J. D. Dixon, B. Mortimer, *Permutation Groups*, Graduate Texts in Mathematics 163, Springer, New York, 1996 |
| Identifier | doi 10.1007/978-1-4612-0731-3. Resolved on doi.org (CSL metadata): title "Permutation Groups", first author John D. Dixon, second Brian Mortimer, published 1996, Springer New York, container "Graduate Texts in Mathematics". Matches |
| File | `sources/pdf/Dixon-Mortimer-1996-Permutation-Groups-GTM163-book-scan.pdf`, supplied by the owner. 178 PDF pages, two printed pages per PDF page. SHA-256 `23c9e8bd...f39753` |
| Printing | Not identified. The scan has no copyright page (PDF p. 1 is the series list and title, PDF p. 2 is Preface p. vi and Contents). Corrections in later printings, if any, are not reflected here |
| Text layer | Rough at every formula (for example "TheorelTI", "1 :::; r ::; n/2"). Used only to locate pages. Every statement below was read from pages rendered with Ghostscript at 400 or 500 dpi |

Page map (printed page, PDF page):

| Content | Printed | PDF |
| --- | --- | --- |
| Section 1.5: definition of primitive and imprimitive | p. 12 | 11 (left) |
| Section 1.5: notation $G_{(\Delta)}$, $G_{\{\Delta\}}$ | p. 13 | 11 (right) |
| Chapter 5 introduction | p. 143 | 76 (right) |
| Section 5.2 opens; Thm 5.2A; Remark; Lemma 5.2A | p. 147 | 78 (right) |
| Proof of Lemma 5.2A; proof of Thm 5.2A begins | p. 148 | 79 (left) |
| Proof of Thm 5.2A ends; Corollary 5.2A begins | p. 149 | 79 (right) |
| Corollary 5.2A ends, with proof; Exercises 5.2.1 to 5.2.6; paragraph before Thm 5.2B; Thm 5.2B, cases (i) to (iii) | p. 150 | 80 (left) |
| Thm 5.2B, list (iii)(a), (b); Remark; Exercises 5.2.7 to 5.2.9; Section 5.3 opens | p. 151 | 80 (right) |
| Section 5.9 Notes, item on Theorems 5.2A and 5.2B | p. 176 | 93 (left) |
| References, Liebeck entries | p. 334 | 172 (left) |

**Read depth.** Section 5.2 (pp. 147 to 151): read in full, from images. The proofs of Lemma
5.2A, Theorem 5.2A and Corollary 5.2A were read but not checked line by line. Notation (p. 13)
and the definition of primitivity (p. 12; text layer, the lines are clean) read. Notes p. 176
and References p. 334 read from images. The results that the proof cites (Bochert's Theorem
3.3B, Theorem 3.3E, Theorem 1.6B, Exercise 2.6.2, Table 2.1) were **not read**.

**Notation of the book** (p. 13). For $G$ acting on $\Omega$ and $\Delta\subseteq\Omega$,
$G_{(\Delta)}$ is the pointwise stabiliser of $\Delta$ and $G_{\{\Delta\}}$ the setwise
stabiliser. So $A_{(\Delta)}=\mathrm{Alt}(\Omega\setminus\Delta)$ (the book says so in the
Remark after Thm 5.2A). On p. 12 the book uses "primitive" and "imprimitive" **only for
transitive groups**: a transitive group is imprimitive if it has a nontrivial block.

## 1. The two theorems, in my words

Common setting. $\Omega$ is a finite set, $n:=|\Omega|\ge5$, $S:=\mathrm{Sym}(\Omega)$,
$A:=\mathrm{Alt}(\Omega)$, and $r$ is an integer with
$$1\le r\le n/2 .$$
The bound on $r$ is **closed** ($r=n/2$ is allowed for even $n$) in both theorems. I checked
this at 400 dpi (5.2A) and 500 dpi (5.2B); the text layer agrees.

### Theorem 5.2A (p. 147): subgroups of $A$

Hypothesis: $G\le A$ and $|A:G|<\binom nr$. Conclusion: at least one of the following.

- (i) There is $\Delta\subseteq\Omega$ with $|\Delta|<r$ and $A_{(\Delta)}\le G\le A_{\{\Delta\}}$.
- (ii) $n=2m$ is even, $G$ is imprimitive with two blocks of size $m$ (so, by p. 12, $G$ is
  transitive), and $|A:G|=\frac12\binom nm$.
- (iii) One of six exceptional cases:
  - (a) $G$ imprimitive, $(n,r,|A:G|)=(6,3,15)$;
  - (b) $G$ primitive, $(n,r,|A:G|,G)$ is one of $(5,2,6,5{:}2)$, $(6,2,6,PSL_2(5))$,
    $(7,2,15,PSL_3(2))$, $(8,2,15,AGL_3(2))$, $(9,4,120,P\Gamma L_2(8))$.

So the exceptional list for $A$ reaches $n=9$.

**Remark after 5.2A (p. 147), as printed.** In case (i) $G$ contains
$A_{(\Delta)}=\mathrm{Alt}(\Omega\setminus\Delta)$ "of degree $n-r+1$". In case (ii) $G$ contains
two alternating groups "of degree $n/2=n-r$". In (iii) the groups are listed only with the
**minimum** $r$ for which they satisfy the hypotheses.
My reading of the Remark: "$n-r+1$" is the least possible degree, since $|\Delta|\le r-1$.
"$n/2=n-r$" holds only for $r=n/2$. The theorem itself does not restrict $r$ in case (ii)
(Section 3, item C3).

### Theorem 5.2B (pp. 150 to 151): subgroups of $S$

Hypothesis: $G\le S$ and $|S:G|<\binom nr$. Conclusion: at least one of the following.

- (i) There is $\Delta\subseteq\Omega$ with $|\Delta|<r$ and $A_{(\Delta)}\le G\le S_{\{\Delta\}}$.
- (ii) $n=2m$ is even, $G$ is imprimitive with two blocks of size $m$, and
  $|S:G|=\frac12\binom nm$.
- (iii) One of six exceptional cases:
  - (a) $G$ imprimitive with blocks of size 2, $(n,r,|S:G|)=(6,3,15)$;
  - (b) $G$ primitive, $(n,r,|S:G|,G)$ is one of $(5,2,6,5{:}4)$, $(6,2,6,PGL_2(5))$,
    $(6,2,12,PSL_2(5))$, $(7,3,30,PSL_3(2))$, $(8,3,30,AGL_3(2))$.

So the exceptional list for $S$ has $n\le8$. Case (i) carries the **setwise upper bound**
$G\le S_{\{\Delta\}}$.

**Remark after 5.2B (p. 151).** In (iii) the groups are listed only with the minimum $r$
for which they satisfy the hypotheses.

**Proof of 5.2B: not in the book.** The paragraph before the theorem (p. 150) says: if
$|S_n:G|<\binom nr$ for some $r\le n/2$, then $|A_n:G\cap A_n|<\binom nr$ and Theorem 5.2A
applies to $G\cap A_n$, "however some new exceptional cases arise", and the proof is left as an
exercise. Exercise 5.2.7 (p. 151) asks the reader to complete it from those remarks.

### Other statements of Section 5.2

- **Opening paragraph (p. 147).** Apart from $A_n$, a proper subgroup of $S_n$ has index at
  least $n$. For $n\ne6$ the subgroups of index $n$ are the point stabilisers; $S_6$ has a
  second class of subgroups of index 6. For $1\le k<n/2$, $S_n$ has intransitive maximal
  subgroups $S_k\times S_{n-k}$ of index $\binom nk$, and their intersections with $A_n$ have
  index $\binom nk$ in $A_n$. "With a few well described exceptions", a subgroup of $A_n$ of
  index below $\binom n{\lfloor n/2\rfloor}$ is intransitive and contains a large part of one of
  these subgroups. (Chapter 5's introduction, p. 143, text layer: excluding $A_n$ and $S_n$,
  the larger subgroups of $S_n$ are intransitive or imprimitive, "Theorem 5.2B".)
- **Lemma 5.2A (p. 147).** Let $n>6$ and $m:=\lfloor n/2\rfloor$. (i) For every divisor $t$ of
  $n$ with $3\le t\le n/2$: $\{(n/t)!\}^t\,t!<m!(n-m)!$. (ii) For every $t\ge3$ and integers
  $0<n_1\le\dots\le n_t\le n/2$ with $\sum n_i=n$:
  $\frac{n_1!\cdots n_t!}{m!(n-m)!}\le\frac1{n-m}\le\frac14$.
- **Proof of Thm 5.2A (pp. 148 to 149), structure.** Assume (ii) fails; $h:=|A:G|$.
  (1) $G$ primitive, $G\ne A$: Bochert's theorem (Thm 3.3B, not read) gives
  $h\ge\frac12\lfloor(n+1)/2\rfloor!$, which is $\ge\binom n{\lfloor n/2\rfloor}$ for $n\ge15$ and
  $n=13$ (Exercise 5.2.1). Degrees $\le12$ and 14 are examined (Exercises 5.2.3 to 5.2.6),
  giving list (iii)(b). (2) $G$ transitive, imprimitive with $t$ blocks: a wreath-product
  bound; $t=2$ forces $h=\frac12\binom nm$, which is case (ii); $t\ge3$ forces $n\le6$ by Lemma
  5.2A (i), and Table 2.1 (not read) gives (iii)(a). The book records: a **transitive** $G$
  with $|A:G|<\frac12\binom nm$ is $A$ or one of the groups in (iii). (3) $G$ intransitive:
  "we leave the case $n\le6$ as an exercise (Exercise 5.2.5)". For $n>6$: $G$ has an orbit
  $\Gamma$ of length $s>m$; with $\Delta:=\Omega\setminus\Gamma$ and $H:=G_{(\Delta)}$, an index
  estimate, induction on $H$ acting on $\Gamma$, and normality of $H$ in $G$ give
  $H=A_{(\Delta)}$, so $A_{(\Delta)}\le G\le A_{\{\Delta\}}$.
  Scout's observations [not checked further]: (a) Exercise 5.2.5 as printed (p. 150) is about
  primitive groups of degree 10, not intransitive groups of degree $\le6$; the cross-reference
  does not match. (b) The proof ends with $A_{(\Delta)}\le G\le A_{\{\Delta\}}$ and does not
  write out $|\Delta|<r$. It follows at once **[derived, H-08]**: $|A:A_{\{\Delta\}}|=\binom
  n{|\Delta|}\le h<\binom nr$ with $|\Delta|,r\le n/2$.
- **Corollary 5.2A (pp. 149 to 150).** Let $n>9$ and $s$ an integer with $n/2<s<n$. If
  $G\le A$ and $|A:G|<\min\{\binom ns,\frac12\binom n{\lfloor n/2\rfloor}\}$, then $G$ has a
  unique orbit $\Gamma$ with $|\Gamma|\ge n/2$, and $G_{\{\Gamma\}}$ induces $\mathrm{Alt}(\Gamma)$
  or $\mathrm{Sym}(\Gamma)$ on $\Gamma$. Proof: Thm 5.2A with $r=n-s$; (ii) and (iii) are excluded;
  $\Gamma:=\Omega\setminus\Delta$. The proof prints "$|\Gamma|>s+1$"; from $|\Delta|<n-s$ only
  $|\Gamma|\ge s+1$ follows. Harmless. This corollary is the book's only uniqueness statement in
  Section 5.2, and it is for subgroups of $A$.

## 2. Exercises, remarks and notes that state exceptions or limits

- Remarks after 5.2A and 5.2B: exceptional groups are listed only at their minimum $r$. My
  reading: each also satisfies the hypotheses for every larger $r\le n/2$, since $\binom nr$
  grows with $r$ up to $n/2$; the book does not list those pairs.
- Paragraph before 5.2B (p. 150): passing from $S_n$ to $A_n$, "some new exceptional cases
  arise". Comparing the lists: 5.2B has $(5,2,6,5{:}4)$, $(6,2,6,PGL_2(5))$,
  $(6,2,12,PSL_2(5))$, $(7,3,30,PSL_3(2))$, $(8,3,30,AGL_3(2))$; 5.2A has $(5,2,6,5{:}2)$,
  $(6,2,6,PSL_2(5))$, $(7,2,15,PSL_3(2))$, $(8,2,15,AGL_3(2))$, $(9,4,120,P\Gamma L_2(8))$. The
  degree-9 group is exceptional only in $A_9$: in $S_9$ its index is 240, above
  $\binom94=126$ [derived, H-08: $|P\Gamma L_2(8)|=1512$, $9!/1512=240$].
- Exercise 5.2.1: $\frac12\lfloor(n+1)/2\rfloor!>\binom n{\lfloor n/2\rfloor}$ for all $n\ge15$
  and for $n=13$.
- Exercise 5.2.2: $S_k\times S_{n-k}<S_n$ is maximal for $1\le k<\lfloor n/2\rfloor$ (as printed;
  the opening paragraph says $1\le k<n/2$).
- Exercise 5.2.3: from the degree-7 list in Table 2.1, the only primitive groups of degree 8
  or 9 that are exceptional in 5.2A or 5.2B are the listed ones.
- Exercises 5.2.4, 5.2.5, 5.2.6: there is no exceptional primitive group of degree 14
  (Theorems 3.3B, 3.3E), of degree 10 (hint: no proper primitive group of degree 10 has order
  $\ge\frac12(5!)^2=7200$), of degree 11 or 12.
- Exercise 5.2.7: complete the proof of 5.2B.
- Exercise 5.2.8: every maximal subgroup of a finite $S=\mathrm{Sym}(\Omega)$ is primitive, or
  an intransitive $S_{\{\Delta\}}$ with $1\le|\Delta|<n/2$, or an imprimitive $S[\Pi]$, the
  stabiliser of a partition $\Pi$ into $m$ parts of size $n/m$, $1<m<n$; conversely each of
  these is maximal. The infinite case is deferred to Chapter 8. Exercise 5.2.9: the analogue
  for the alternating group.
- Notes, p. 176: "Theorems 5.2A and 5.2B: See Liebeck (1983b) and Jordan (1870) 68-75."
  Exercise 5.2.8: see also Section 8.5. **Unresolved:** the References (p. 334) list a single
  Liebeck 1983 item, "Extensions of a theorem of Jordan on primitive permutation groups",
  J. Austral. Math. Soc. (A) 34, 155-171; there is no "1983b". HS11 and Babai15 cite instead
  Liebeck 1983, "On graphs whose full automorphism group is an alternating group or a finite
  classical group", Proc. London Math. Soc. (3) 47, 337-362, Lemma 1.1. Neither Liebeck paper
  was opened; no identifier was resolved for either.

## 3. Consequences for H-02

### C1. The three cases and their range

**[derived, H-08]**, from the statements above.

- In case (ii), $G$ is the **full** stabiliser of the partition into the two blocks:
  $\mathrm{Sym}_m\wr\mathrm{Sym}_2$ in 5.2B, $(\mathrm{Sym}_m\wr\mathrm{Sym}_2)\cap A$ in 5.2A.
  Reason: $G$ fixes the block system, so it lies in that stabiliser. The stabiliser has index
  $\frac12\binom nm$ in $S$, and also in $A$, because it contains odd permutations for $m\ge2$.
  The indices are equal, so the groups are equal.
- Case (ii) is within the hypotheses exactly when $\frac12\binom nm<\binom nr$. Since
  $\binom n{m-1}=\frac m{m+1}\binom nm$, this holds for $r=m$ and for $r=m-1$ whenever $m\ge2$.
  So for every even $n\ge6$, case (ii) is in force at $r=n/2-1<n/2$.
- The case (ii) group is not of type (i) for any $r\le m$ (H-02's 3-cycle argument, note 1.1).
  So case (ii) is a real exception. It is not absorbed by (i).
- For $n>8$ and $1\le k\le n/4$, cases (ii) and (iii) cannot occur at $r=k$. For (ii): for
  even $n\ge8$,
  $\binom nk/\binom nm=\prod_{i=k+1}^{m}\frac i{n+1-i}$; every factor is below 1, and the first
  is $\frac{k+1}{n-k}\le\frac{n+4}{3n}\le\frac12$. So $\binom nk\le\frac12\binom nm$. For
  (iii): in 5.2B every case has $n\le8$; in 5.2A the only case with $n\ge9$ needs $n=9$, $r=4$,
  but $k\le9/4$.

### C2. The six quotations against the book

| Quotation | Cited as | Against the book | Verdict |
| --- | --- | --- | --- |
| Q1 DW18 Thm 4.4, p. 16 | "[10], Theorem 5.2B" | $G\le\mathrm{Sym}_Y$, $n>8$, $1\le k\le n/4$: case (i) of 5.2B with $r=k$, by C1 (last item). Drops the upper bound $G\le S_{\{X\}}$ | **accurate** (weaker than the book) |
| Q2 DW21 Thm 4.10, p. 14 | "[13], Theorem 5.2B" | $G\le\mathrm{Alt}_Y$, index in $\mathrm{Alt}_Y$: directly Thm 5.2A at $r=k$, by C1. It also follows from Thm 5.2B at $r=k+1$ (argument of the H-08 audit, D1): $[\mathrm{Sym}_Y:G]<2\binom nk\le\binom n{k+1}$ with $k+1\le n/2$; case (ii) is impossible because the case-(ii) group contains odd permutations; case (iii) needs $n\le8$; so $A_{(X)}\le G\le S_{\{X\}}$ with $|X|\le k$, and $G\le A_{\{X\}}$ gives $\binom n{|X|}<\binom nk$, so $|X|<k$. The citation of 5.2B is not a slip | **accurate** (run 1 said "the number should be 5.2A"; withdrawn after D1) |
| Q3 DDPS26 Thm A.1 and proof, p. 27 | "cf. [DM96, Theorem 5.2B]" | The full form quoted in the proof has the book's three cases. It omits $G\le S_{\{\Delta\}}$ in (i) and "imprimitive with two blocks of size $m$" in (ii), and summarises (iii) as "six exceptional cases with $n\le8$", which is right for 5.2B. Thm A.1 follows: the cap excludes (ii), $n\ge9$ excludes (iii) | **accurate** |
| Q4 HS11 (3.9) to (3.10), p. 15 | "[DM96, Thm. 5.2B]" | 5.2B with $r=n-m$ ($m\ge n/2$; for $m\ge n$ the hypothesis is void). HS11's $\Delta$ is the complement of the book's. The setwise bound $H\le\mathrm{Sym}(n)_{[n]\setminus\Delta}$ is in the book's (i) | **accurate** |
| Q5 Babai15 Thm 8.4.2, p. 64 | "[DiM, Thm. 5.2A,B]"; attribution "[DiM, p. 176]" | The page reference is right: the notes on p. 176 name Liebeck and Jordan (1870) pp. 68 to 75. The statement ($1\le r<n/2$, $n\ge9$, no exception) omits case (ii) of both theorems. For $K=\mathrm{Alt}(\Omega)$ it also omits case (iii)(b) $(9,4,120,P\Gamma L_2(8))$ of 5.2A. Uniqueness of $T$ is Babai's addition (his Obs 8.4.1), not the book's | **inaccurate as printed** |
| Q6 Harman, Kalinov, arXiv 1901.05080, Section 2.1, Prop 2.1.1, p. 9 | "Theorem 5.2 in [DM96]" | $N>10$, $r<N/2$, index $<\binom Nr$ in $S_N$: up to conjugation $G\ge A_{N-j}$ with $j<r$. Omits case (ii) | **inaccurate as printed** |

All six were compared with the text of their sources, extracted with Ghostscript in this run
(DW18 PDF p. 16, DW21 p. 14, DDPS26 the appendix page with Thm A.1, HS11 p. 15, Babai15
pp. 63 to 64, Harman–Kalinov p. 9). For Q5 the second audit also read the rendered page.

The task named three quotations of the full theorem in the literature. On my reading these
are Q3, Q4 and Q5, the three that reach index near $\binom n{\lfloor n/2\rfloor}$. Q3 and Q4
are accurate. Q5 is not.

### C3. The "omitted exception" found by H-02's audit

- **The exception is in the book.** Case (ii) is printed in Theorem 5.2A (p. 147) and in
  Theorem 5.2B (p. 150). The statement puts no restriction on $r$ in case (ii) beyond
  $1\le r\le n/2$. By C1 the case is in force at $r=n/2-1$ for every even $n\ge6$. So the
  omission is in the quotations Q5 and Q6, not in the book. This settles the second audit's
  "Not verified" item: "Whether the book's case (ii) is stated for all $r\le n/2$".
- H-02's counterexample to Q5 ($n=10$, $r=4$, $\mathrm{Sym}_5\wr\mathrm{Sym}_2$, index
  $126<210$) is an instance of the book's case (ii). The second audit computed it (its log,
  Part A); the audit's counterexample to Q6 ($N=12$, $r=5$, index $462<792$) is another
  instance (its log, Part D).
- **A second omission in Q5, from the book's list [derived, H-08].** Take $K=A_9$,
  $H=P\Gamma L_2(8)$, $r=4<9/2$. The book lists $H\le A_9$ with $|A_9:H|=120<126=\binom94$, as
  exception (iii)(b) of 5.2A. Q5 would give $T$ with $|T|<4$ and $\mathrm{Alt}(\Omega)_{(T)}\le H$.
  $T=\emptyset$ would give $H=A_9$, which is false. $1\le|T|\le3$ would put $\mathrm{Alt}_m$,
  $m\ge6$, inside $H$; then 5 divides $|H|=1512=2^3\cdot3^3\cdot7$, which is false. So Q5 as
  printed also fails at $n=9$ for $K=\mathrm{Alt}(\Omega)$. Not checked by machine. For
  $K=\mathrm{Sym}(\Omega)$ the book has no exception with $n\ge9$.

### C4. The range of $r$

Both theorems: $n\ge5$, integer $r$ with $1\le r\le n/2$ (closed), index $<\binom nr$. So
the book's statements cover every index below $\binom n{\lfloor n/2\rfloor}$ (take
$r=\lfloor n/2\rfloor$). Above that, Section 5.2 says nothing. Quotations restrict the range:
Q1, Q2 to $r\le n/4$; Q3, Q4 to index below $\frac12\binom n{\lfloor n/2\rfloor}$; Q5, Q6 to
$r<n/2$.

## 4. Edits proposed for `notes/h/H-02-small-index-subgroups.md`

Run 1 did not edit H-02. Each item gives the place, the text then there, and the proposed
text. In run 2, after the audit, items 1, 2, 5, 6, 8 to 14 and 16 were applied as proposed,
items 3, 4 and 7 with the amendments below (D1 to D3), and item 15 was not applied (D4). A
status change on the board is the chair's decision (CLAUDE.md rule 4).

1. **Section 0, row DM96.** Now: "| DM96 | doi 10.1007/978-1-4612-0731-3 | "Permutation
   Groups", Dixon and Mortimer, 1996, GTM 163 | none | **Not read.** No open copy. Thm 5.2B
   known only as quoted by DW18, DW21, DDPS26, HS11, Babai15 (Q1 to Q5 in 1.1) |".
   Proposed: "| DM96 | doi 10.1007/978-1-4612-0731-3 (resolved on doi.org: title, J. D.
   Dixon, 1996 match) | "Permutation Groups", Dixon and Mortimer, 1996, GTM 163 |
   `Dixon-Mortimer-1996-Permutation-Groups-GTM163-book-scan.pdf` (owner's scan; printing not
   identified) | Section 5.2, pp. 147 to 151, read in full from rendered images (run H-08):
   Thms 5.2A, 5.2B, Lemma 5.2A, Cor 5.2A, Remarks, Exercises 5.2.1 to 5.2.9. Proofs of Lemma
   5.2A and Thm 5.2A read, not checked line by line. Thm 5.2B has no proof in the book
   (Exercise 5.2.7). Notation p. 13; notes p. 176. See `notes/h/H-08-dixon-mortimer-5-2.md` |".
2. **Section 1.1, heading.** Now: "### 1.1 The classical bound: Dixon and Mortimer, Theorem
   5.2B (not read)". Proposed: "### 1.1 The classical bound: Dixon and Mortimer, Theorems
   5.2A and 5.2B".
3. **Section 1.1, first paragraph.** Now: "DM96 itself was not read (no open copy). Five open
   texts quote it. Each quotation is reported as printed, with its range of the index."
   Proposed: "**The book (DM96 pp. 147, 150 to 151; read in run H-08).** Let $n=|\Omega|\ge5$
   and $1\le r\le n/2$. Thm 5.2B: if $G\le\mathrm{Sym}(\Omega)$ has index $<\binom nr$, then
   (i) $\mathrm{Alt}_{(\Delta)}\le G\le\mathrm{Sym}_{\{\Delta\}}$ for some $\Delta$ with
   $|\Delta|<r$; or (ii) $n=2m$, $G$ is transitive with two blocks of size $m$, and the index is
   $\frac12\binom nm$; or (iii) one of six listed cases, all with $n\le8$. Thm 5.2A: the same for
   $G\le\mathrm{Alt}(\Omega)$ and the index in $\mathrm{Alt}(\Omega)$, with
   $G\le\mathrm{Alt}_{\{\Delta\}}$ in (i) and six listed cases with $n\le9$, among them
   $(n,r,|A:G|,G)=(9,4,120,P\Gamma L_2(8))$. The book gives a proof of 5.2A that leaves the
   small degrees to exercises (5.2.3 to 5.2.6, and one mis-cited) and to its Table 2.1; 5.2B
   has no proof (Exercise 5.2.7). Six open texts quote these theorems. Each quotation is reported as printed, with
   its range, and then compared with the book (H-08, Section 3)."
4. **Section 1.1, one line after each of Q1 to Q5.** Add: Q1 "Against the book: accurate;
   case (i) of 5.2B." Q2 "Against the book: accurate; directly Thm 5.2A at $r=k$; also
   follows from Thm 5.2B at $r=k+1$ with the setwise bound (H-08 audit, D1)." Q3 "Against the book:
   accurate." Q4 "Against the book: accurate; the setwise bound is in the book's (i)." Q5
   "Against the book: inaccurate; omits case (ii) of 5.2A and 5.2B, and for
   $K=\mathrm{Alt}(\Omega)$ the case $(9,4,120,P\Gamma L_2(8))$ of 5.2A."
5. **Section 1.1, new Q6 after Q5** (also the second audit's E4). Proposed: "**Q6. Harman and
   Kalinov, arXiv 1901.05080 (resolved: "Classification of simple algebras in Deligne
   category $Rep(S_t)$", Harman, 15 Jan 2019), Section 2.1, p. 9 (extracted text).** Cited as
   "Theorem 5.2 in [DM96]". Prop 2.1.1: $N>10$, $r<N/2$, $G\le S_N$ of index $<\binom Nr$; then
   up to conjugation $G$ contains $A_{N-j}$ with $j<r$. No exception. Fails for
   $\mathrm{Sym}_6\wr\mathrm{Sym}_2$, $N=12$, $r=5$ (second audit, log Part D). Against the
   book: inaccurate; omits case (ii)."
6. **Section 1.1, Scout's remark on Q5.** After its last sentence add: "The omitted case is in
   the book: case (ii) of Thms 5.2A and 5.2B (DM96 pp. 147, 150), with no restriction on $r$
   beyond $1\le r\le n/2$. A second failure of Q5 as printed, for $K=\mathrm{Alt}(\Omega)$:
   $n=9$, $r=4$, $H=P\Gamma L_2(8)$, index $120<126$, listed by the book as exception (iii)(b)
   of 5.2A; $5\nmid|H|=1512$, so $H$ contains no $\mathrm{Alt}_{(T)}$ with $|T|<4$ [derived,
   H-08]."
7. **Section 1.1, "What is known, by range".** Replace the three bullets by:
   "- Index $<\binom nk$, $1\le k\le n/4$, $n>8$: case (i) of DM96 Thm 5.2B (for
   $G\le\mathrm{Alt}_n$: Thm 5.2A); (ii) and (iii) cannot occur [derived, H-08 C1]. All six
   quotations apply here (Q6 for $N>10$).
   - Index $<\min\{\frac12\binom n{\lfloor n/2\rfloor},\binom nr\}$, $r\le n/2$, $n\ge9$:
   $\mathrm{Alt}_{(T)}\le H\le\mathrm{Sym}_{\{T\}}$ with $|T|<r$. Source: DM96 Thm 5.2B (read;
   the cap excludes (ii), $n\ge9$ excludes (iii)); also Q3, Q4. Uniqueness of $T$: Babai15 Obs
   8.4.1, not in DM96. In powers of $N$: every orbit $N^c$ with $c<\frac12$ fixed, for large $n$.
   - Index from $\frac12\binom n{\lfloor n/2\rfloor}$ up to $\binom n{\lfloor n/2\rfloor}$,
   $n\ge9$: DM96 Thm 5.2B gives case (i), or, for even $n$, case (ii), which is the two-halves
   group $\mathrm{Sym}_{n/2}\wr\mathrm{Sym}_2$ [H-08 C1]. For odd $n$, case (i) only.
   - Index from $\binom n{\lfloor n/2\rfloor}\approx N^{1/2}$ to $2^{kn}$: DM96 Section 5.2 says
   nothing. Only Pago23 Lemma 74 and Thm 75 (Section 1.3)."
   This also answers the second audit's E1.
8. **Section 1.1, Scout's remark on Pago23.** Now: "By Q3 and Q4, 5.2B reaches
   $\frac12\binom n{\lfloor n/2\rfloor}\approx2^n/\sqrt n$, not only $n^k$ (Q1 and Q2 state less,
   $\binom n{\lfloor n/4\rfloor}$)." Proposed: "By DM96 Thm 5.2B (read), the index bound is
   $\binom nr$ for every $r\le n/2$. So the theorem reaches $\binom n{\lfloor n/2\rfloor}
   \approx2^n/\sqrt n$, with the two-halves case (ii), not only $n^k$ ($n^k$ is the case of fixed
   $r=k$)." In the last sentence, "So, on Q3 and Q4, Lemma 74 is needed" becomes "So Lemma 74 is
   needed".
9. **Section 1.3, last paragraph but one.** After "DM96 Thm 5.2B and its notation" add "(the
   notation: $G_{(\Delta)}$ pointwise and $G_{\{\Delta\}}$ setwise stabiliser, DM96 p. 13)".
10. **Table 1.4, rows 1 to 3, column "Source"** (and row 1, column "What is known").
    Row 1 now: "$\mathrm{Alt}_{(X)}\le G$, $|X|<k$ | DM96 5.2B as quoted in Q1 (DW18 Thm 4.4),
    Q2 (DW21 Thm 4.10)". Proposed: "$\mathrm{Alt}_{(X)}\le G\le\mathrm{Sym}_{\{X\}}$, $|X|<k$ |
    DM96 Thm 5.2B (for $\mathrm{Alt}_n$: Thm 5.2A), read; exclusion of (ii), (iii) derived in
    H-08; also Q1, Q2".
    Row 2 now: "DM96 5.2B as quoted in Q3 (DDPS26 Thm A.1), Q4 (HS11 (3.10)); Q5 (Babai15 Thm
    8.4.2) within this cap". Proposed: "DM96 Thm 5.2B, read (uniqueness of $T$: Babai15 Obs
    8.4.1); also Q3 (DDPS26 Thm A.1), Q4 (HS11 (3.10)); Q5 within this cap".
    Row 3 now: "| $s<\binom nr$, $r\le n/2$, $n\ge5$ | as above, or $n=2m$ and index
    $\frac12\binom nm$, or six cases with $n\le8$ | DM96 5.2B as quoted in the proof in Q3 only
    |". Proposed: "| $s<\binom nr$, $1\le r\le n/2$, $n\ge5$ | (i)
    $\mathrm{Alt}_{(T)}\le G\le\mathrm{Sym}_{\{T\}}$, $|T|<r$; or (ii) $n=2m$, $G$ transitive with
    two blocks of size $m$, index $\frac12\binom nm$ (so $G=\mathrm{Sym}_m\wr\mathrm{Sym}_2$,
    derived); or (iii) six listed cases with $n\le8$ | DM96 Thm 5.2B, pp. 150 to 151, read;
    statement only (proof is Exercise 5.2.7). Uniqueness of $T$ is not in DM96 |". This answers
    the second point of the second audit's E2 for the setwise bound; uniqueness still comes from
    Babai15 Obs 8.4.1.
11. **Section 3.1 item 2.** Now: "DM96 5.2B in the
    form Q3 (DDPS26 Thm A.1) then gives". Proposed: "DM96 Thm 5.2B (read; the capped form is
    also DDPS26 Thm A.1) then gives".
12. **Section 3.3, heuristic bullet.** Now: "(the exceptional case (ii) of DM96 5.2B as quoted
    in Q3)". Proposed: "(case (ii) of DM96 Thm 5.2B, p. 150)".
13. **Section 3.4.** Now: "DM96
    5.2B in the form Q3 (DDPS26 Thm A.1) forces". Proposed: "DM96 Thm 5.2B (read; capped form
    DDPS26 Thm A.1) forces".
14. **Section 4 table, first row, first cell.** Now: "DM96 5.2B (quoted): Q1, Q2 range
    $<\binom n{\lfloor n/4\rfloor}$; Q3, Q4 range $<\frac12\binom n{\lfloor n/2\rfloor}$; Q5 with
    the caveat of 1.1". Proposed: "DM96 Thms 5.2A, 5.2B (read): range
    $<\binom n{\lfloor n/2\rfloor}$ with cases (ii), (iii); quotations Q1 to Q6 compared in 1.1".
15. **Withdrawn (audit D4).** Run 1 proposed adding the DM96 scan and Harman–Kalinov to H-02
    Section 2.3 (d). That list records files that were full-text searched for named strings.
    No such search of these two files was run, so the edit would record a search that was not
    made. It may be applied only after that search is run and logged.
16. **New Section 6, "Changes after H-08"**, listing items 1 to 14 in one line each.

**Statements of H-02 that may move from "known only through quotation" to "sourced"**
(subject to audit): the DM96 row of Section 0; the book's statement in 1.1; rows 1, 2 and 3
of Table 1.4 (row 1 and 2 with a one-line derived specialisation; uniqueness of $T$ stays
sourced to Babai15 Obs 8.4.1); the DM96 input of 3.1 item 2, 3.3 (case (ii)) and 3.4 (the rest
of those items stays derived); the scout's remark on Pago23's "only $n^k$". The Q5
counterexample stays derived and computed as before; its relation to the book is now sourced.

## 5. Not settled here

- Whether Theorem 5.2B is true as stated. The book gives no proof (Exercise 5.2.7). The
  capped consequence used by H-02 is also DDPS26 Thm A.1, whose margin says it is formalised
  in Lean; that formalisation was not looked at.
- Completeness of the exceptional lists. It rests on Exercises 5.2.3 to 5.2.6 and Table 2.1,
  not read or checked.
- Which Liebeck 1983 paper the notes mean (Section 2, last item).
- Whether a later printing changed Section 5.2.

## 6. Changes in run 2 (after `ledger/2026-12-07-H-08-auditor-1.md`)

In this note:
- Header: runs 1 and 2; audit verdict; 5.2B stays a statement without proof in the book.
- C2, row Q2 (D1): verdict changed to "accurate"; the claim "the number should be 5.2A" is
  withdrawn; the audit's derivation from 5.2B at $r=k+1$ added.
- Section 4, opening paragraph: records which items were applied in run 2.
- Section 4, item 3 (D2): "The book proves 5.2A" replaced by the audit's wording (a proof that
  leaves small degrees to exercises, one of them mis-cited, and to Table 2.1).
- Section 4, item 4, Q2 line (D1): replaced by the audit's wording.
- Section 4, item 7, third bullet (D3): the identification of case (ii) with
  $\mathrm{Sym}_{n/2}\wr\mathrm{Sym}_2$ marked "[H-08 C1]".
- Section 4, item 15 (D4): withdrawn.
- This section added.

In `notes/h/H-02-small-index-subgroups.md` (its new Section 6 lists the places): items 1, 2, 5,
6, 8 to 14 and 16 applied as proposed; 3, 4, 7 applied with D2, D1, D3; 15 not applied. Three
small differences from the text proposed in Section 4:
- Item 6 cites the audit's computation (log Part C), as the audit allowed.
- Item 7, first bullet: the tag reads "[H-08 C1, audited]" instead of "[derived, H-08 C1]".
- A closing bullet in H-02 1.1 states that Thm 5.2B has no proof in the book, and a header
  line points to the new Section 6.

The hand-in of run 1 (`ledger/2026-12-07-H-08-scout-1.md`) is left as filed. Its Summary line
"Q2 should cite 5.2A" is superseded by D1.
