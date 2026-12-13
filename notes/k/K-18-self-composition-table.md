# K-18. Kernels under self-composition: the table of N33, checked

Scout run 1 of 13 Dec 2026; revised in scout run 2 of the same day, after the audit
`ledger/2026-12-13-K-18-auditor-1.md` (fail); the changes are listed in
`ledger/2026-12-13-K-18-scout-2.md`. Marks: "(K-10, not audited)" where the scout sheet
K-10 is used; "(derived, by the ruling ...)" where a statement that a chair's ruling
keeps at derived is used. Status claimed: **sourced** for the statements read in this
run (read depth per source in Section 0); every verdict that rests on an audited sheet
names the sheet and its row. Every computation, reading or remark of mine is marked
"scout's" at the place where it is used; those have the status **derived** (unaudited).
No proofs. No ranking. The paper of Chukhin, Kulikov, Mihajlin, Smal 2026 (arXiv
2611.36230) was not read: its entries say "waits for K-11".

**Notation.** As in `e2/STATE.md`: $D$ is formula depth (fan-in 2, $\wedge,\vee$,
literals at the leaves), $L$ formula size (leaves), $D_m$, $L_m$ monotone. $f\diamond g$
has the outer function first (N4). $a(k)=D(h^{\diamond k})$ and
$g_j=a(2^{j+1})/a(2^j)$ (N32). $m$ is the arity of the kernel. Logarithms base 2.

**Scout's elementary facts used below** (derived, not sourced as theorems): (E1) a
formula of depth $d$ has at most $2^d$ leaves, so $D(f)\ge\lceil\log L(f)\rceil$;
(E2) $\vee_m^{\diamond k}=\vee_{m^k}$, $\wedge_m^{\diamond k}=\wedge_{m^k}$ and
$\oplus_m^{\diamond k}=\oplus_{m^k}$ as functions; (E3) a balanced tree of $\vee$ gates
computes $\vee_N$ in depth $\lceil\log N\rceil$.

## 0. Identification and versions

Sources opened in this run. The audited sheets K-02, K-03a, K-03b, K-05 (note and prior
art), M-07, M-08 and the scout sheet K-10 (not audited) are used as they stand; their
versions are in their own Section 0.

| Source | Identifier, check | Version opened | Read depth in this run |
| --- | --- | --- | --- |
| Wegener, *The Complexity of Boolean Functions*, 1987 | a book; no DOI or arXiv identifier found; the open copy is the ECCC book file held as `sources/pdf/Wegener-1987-complexity-of-Boolean-functions-ECCC-cobf.pdf` (not downloaded by me) | that file | **partial**: Ch. 3, Theorem 4.1 and the two paragraphs around it (book p. 76, PDF p. 87, page image; run 2); Ch. 8, Sect. 8.4, p. 247 (first page of the section, PDF p. 258, page image) and Sect. 8.8, p. 259 (PDF p. 270, page image; run 2) to p. 261 (PDF p. 272, page image): the basis $U$, Lemmas 8.1, 8.2, Theorem 8.2 with its proof. The proof of Ch. 3 Theorem 4.1 and the basis of Ch. 3: **not read** |
| Ueno, "A Stronger LP Bound for Formula Size Lower Bounds via Clique Constraints" | arXiv 0902.2146; the arXiv API gives v1, 12 Feb 2009, author Kenya Ueno, journal reference "STACS 2009, 433-444". Title, first author, year match the search result | arXiv v1 (12 pp.). The file's own running head says "Symposium on Theoretical Aspects of Computer Science 2009 (Freiburg), pp. 685–696": the page range differs from the arXiv journal reference; not resolved | **partial**: pp. 685 (abstract, text layer), 686, 687 (introduction; page images, p. 687 in run 2); Theorem 3.1 (p. 689), Theorem 5.1 (p. 690), Theorem 6.1 (p. 692), text layer; Theorem 6.2 (p. 694, page image) |
| Ueno, "Formula Complexity of Ternary Majorities" (run 2) | doi 10.1007/978-3-642-32241-9_37, resolved at Crossref: same title, author Kenya Ueno, *Computing and Combinatorics* (COCOON 2012), Lecture Notes in Computer Science, 2012, pp. 433 to 444 | **no open copy found** (search: `Kenya Ueno "Formula Complexity of Ternary Majorities" pdf`; the publisher page offers a preview only). A related write-up in Japanese, RIMS Kôkyûroku 1799 (2012), "Formula Decomposition into Ternary Majorities", was found by the search and not opened | **not read**; listed for the owner. Scout's remark: the page range 433 to 444 of this paper is the range that the arXiv journal reference of 0902.2146 gives for STACS 2009; which record is right was not determined |
| Cook, Mertz, "Tree Evaluation is in Space $O(\log n\cdot\log\log n)$" | identifiers as resolved in `notes/m/M-07-search-superlinear-threshold.md` Sect. 0.3: STOC 2024, doi 10.1145/3618260.3649664; SIAM J. Comput., doi 10.1137/24M1690126 | author copy of the journal version (cm25), held as `sources/pdf/Cook-Mertz-2025-tree-evaluation-SICOMP-authorcopy-cm25-iuuk.pdf` | **partial**, text layer only: abstract and pp. 1 to 3 to Theorem 1.1 (p. 3); Proposition 2.5 (p. 6); Conjecture 6.1 (p. 16) and Lemma 6.3 (p. 17) (run 2). The same statements of pp. 16 to 17 are in M-07 Sect. 2.4 |
| Cook, McKenzie, Wehr, Braverman, Santhanam, "Pebbles and Branching Programs for Tree Evaluation" | arXiv 1005.2642: the arXiv API gives v1 only, 15 May 2010, first author Stephen Cook. Journal: doi 10.1145/2077336.2077337, resolved at Crossref (run 2): same title and five authors, ACM Transactions on Computation Theory 3(2), pp. 1 to 43, January 2012. Reprint: doi 10.1145/3588287.3588303, resolved at Crossref (run 2): same title and authors, *Logic, Automata, and Computational Complexity*, pp. 261 to 318, 23 May 2023. M-07 Sect. 0.2 (audited) records the same three and finds no open copy of the two ACM texts | the journal-layout author copy held as `sources/pdf/Cook-McKenzie-Wehr-Braverman-Santhanam-2012-pebbles-branching-programs-tree-evaluation-TOCT-layout-authorcopy-Wehr-page.pdf` (M-07: the latest open version found); arXiv v1 not opened by me | **partial**: abstract and introduction pp. A:1 to A:4, text layer only |

Downloaded in this run: Ueno, arXiv 0902.2146v1, to
`sources/pdf/Ueno-2009-stronger-LP-bound-formula-size-clique-constraints-STACS-arXiv0902.2146v1.pdf`.

## 1. The table of N33, row by row

One verdict per cell that states a fact. "Conf." = confirmed, "Corr." = corrected,
"n.f." = not found.

### Row 1. $\wedge_m$, $\vee_m$

- One level "$\log m$": **corr.** $D(\vee_m)=\lceil\log m\rceil$. Lower bound: Wegener
  p. 247, "For functions depending essentially on $n$ variables a $\lceil\log n\rceil$
  lower bound is obvious" (page image). Upper bound: (E3), scout's. Equals $\log m$
  only for $m$ a power of 2.
- $k$ levels "$k\log m$": **corr.** $a(k)=\lceil k\log m\rceil$, by (E2), Wegener
  p. 247 and (E3); scout's derivation. Not stated in any sheet.
- "sizes multiply: $L(\vee_m\diamond f)=m\,L(f)$": **conf.** K-03a row GM-4 (GMWW rev. 11,
  Thm 3.10, p. 22, proof given; "well known (see, e.g., [Weg87, Chapter 10])"); K-03a
  status sourced. The row is for $\vee_m$ outer and any $f$ inner. For $\wedge_m$: not
  stated in the sheet (scout's remark: by duality).
- Per level in the limit "$\log m$, the floor": **conf.** as derived: $a(k)/k\to\log m$
  from the formula above (scout's).
- Source cell "sheet K-03a, row GM-4 (Wegener 1987)": **conf.** as a citation. K-03a
  row GM-4 is GMWW rev. 11, Thm 3.10 (p. 22), which calls the statement "well known
  (see, e.g., [Weg87, Chapter 10])". Wegener Ch. 10 itself was not read.

### Row 2. $\oplus_m$, $m$ a power of 2

- One level "$2\log m$": **conf.** in the de Morgan model. Wegener, Theorem 8.2 (p. 261,
  page image): for $f_n=x_1\oplus\dots\oplus x_n$, $L(f_n)=n$ over $B_2$ and
  $L_U(f_n)\ge n^2$; if $n=2^k$, $L_U(f_n)=n^2$. Here $U=B_2-\{\oplus,\equiv\}$, with
  literals at the leaves (both p. 259, page image). The method is credited to
  Krapchenko (71, 72b); Wegener presents "a simpler proof due to Paterson" (p. 259,
  page image). Depth: $D(\oplus_m)\ge2\log m$ by (E1); $D(\oplus_m)\le2\log m$ from
  formula (8.7) of the proof, which adds depth 2 per halving (scout's reading; Wegener
  states only size). Scout's remark: over the full binary basis $B_2$ the same function
  has size $n$ and depth $\lceil\log n\rceil$; the model matters.
- $k$ levels "$2k\log m$: parity of $m^k$ bits": **conf.** "Parity of parities is
  parity": Gál, Tal, Trejo Nuñez, p. 35:9, as recorded in `notes/k/K-05-prior-art.md`
  Sect. 2.8 (sourced there; not re-read by me), and (E2). $a(k)=2k\log m$ by Theorem 8.2
  with $n=m^k$, (E1) and (8.7) (scout's).
- Per level "$2\log m$": **conf.** for the value, from the $k$-level cell above (scout's).
- "the adversary bound": **conf.** as a reading, in two parts. (a) The bound of
  Theorem 8.2 is Khrapchenko's (Wegener Sect. 8.8). (b) K-05 note, Sect. 8.2, Lemma A:
  adversary bounds (sumPI, ADV) give at most $2\log m$ per level; **derived, by the
  ruling `ledger/2026-12-09-K-05-chair-2.md`** ("Not ruled proved"); its form with
  $\mathrm{ADV}^\pm$ and $c_\epsilon m$ rests on an ingredient that K-05 marks as without
  source. Not used here: KRW p. 13 (K-02), "Khrapchenko's bound is additive under
  $\otimes$, $\Phi(R_{\oplus_n})\ge2\log n$": that is a **direct-sum** (amortized)
  statement, stated without proof, not a statement about composition.
- Source cell "Khrapchenko 1971; memory": **corr.** Now sourced through Wegener,
  Theorem 8.2 (read: statement and proof). Khrapchenko's own papers were not read.

### Row 3. $x_1\oplus x_2\oplus x_3$

- "two levels cost strictly less than twice one level": **conf.** as KRW report it.
  K-02, form B context, author copy p. 6: "Sipser: strict inequality for
  $f=g=x_1\oplus x_2\oplus x_3$"; K-10 (not audited) places it on p. 196 of the printed
  journal text, "same". The exact wording: left to K-11. KRW give no proof (K-02: not checked).
- One level (empty in N33): scout's computation: $D(\oplus_3)=4$. Lower:
  $\lceil\log9\rceil=4$ by Theorem 8.2 ($L_U\ge n^2$) and (E1). Upper: two nested
  $\oplus_2$, depth 2 each.
- $k$ levels (scout's computation): $\oplus_3^{\diamond k}=\oplus_{3^k}$ by (E2), so
  $\lceil2k\log3\rceil\le a(k)\le2\lceil k\log3\rceil$. Lower by Theorem 8.2 and (E1);
  upper by (8.7) with halves of unequal size, depth $2\lceil\log N\rceil$ for $\oplus_N$
  (scout's). Hence $a(2)\in\{7,8\}$, and KRW's report of Sipser's example gives
  $a(2)=7$ (scout's, resting on an unproved report).
- Per level in the limit (empty in N33): scout's computation: $2\log3\approx3.17$.
- Source cell "Karchmer, Raz, Wigderson 1995, p. 6, credited to Sipser; sheet K-02; not
  recomputed": **conf.** (K-02, author copy p. 6). Not recomputed here either: my
  bounds leave $a(2)\in\{7,8\}$ and do not test the report.

### Row 4. Any $g$ whose soft-adversary bound is almost tight

- One level "at most about $2\log m$, if that bound is at most $m$ (to check)": **conf.**
  as reported (run 2; run 1 had "corr." although the content matches). K-03b records FMT Remark 7.8: $\mathrm{Adv}_s(f)\le n$ for every $f$ on $n$ bits
  (extracted text only), and Prop. 7.5: $L(f)\ge\mathrm{Adv}_s^2(f)$. With the tightness
  condition of FMT-2, $\mathrm{Adv}_s^2(g)\ge L(g)^{1-O(1/\sqrt{\log L(g)})}$, this gives
  $L(g)\le m^{2+o(1)}$ (scout's). In depth, K-03b (Sect. 4, the FMT item, a remark of
  the K-03b scout) records only Meir's report, Me p. 6: such functions are "relatively easy to compute
  ($D(g)\le2\log n$)", as Me reports, with no proof in the sheet. The condition "to
  check" is settled by Remark 7.8: the bound is always at most $m$.
- $k$ levels "in size, for every outer $f$:
  $L(f\diamond g)\ge L(f)^{1-o(1)}L(g)^{1-o(1)}/O(m^4)$": **corr.** K-03b row FMT-2 (FMT
  Cor. 8.2, p. 34, page image): the $o(1)$ terms are $O(1/\sqrt{\log L(f)})$ and
  $O(1/\sqrt{\log L(g)})$, and **$m$ is the arity of the outer $f$**, not of $g$
  (K-03b, row FMT-1: $f\colon\{0,1\}^m\to\{0,1\}$). It is a two-function bound, not an
  iterate bound.
- Per level "about $\log L(g)$": **not determined.** FMT-1 (K-03b; FMT Thm 8.1, p. 33)
  holds for every non-constant $f$ and $g$; the tightness condition is the hypothesis of
  FMT-2 only. Taking $f=h$ and $g=h^{\diamond(k-1)}$, FMT-1 gives, with no condition,
  $L(h^{\diamond k})^{1+o(1)}\ge L(h)\,\mathrm{Adv}_s^2(h^{\diamond(k-1)})/O(m^4)$
  (scout's application). Its value per level depends on $\mathrm{Adv}_s$ of the
  iterates, which no sheet records (K-03b Sect. 4: "the source states nothing for ... a
  composed $g$", a remark of the K-03b scout). Settled by: a source or a proof that
  $\mathrm{Adv}_s$ is super-multiplicative under $\diamond$ on iterates (then the seed's
  reading follows, up to the $O(m^4)$ loss per level), or a bound on
  $\mathrm{Adv}_s(h^{\diamond j})$. What the other two orders give (scout's computation,
  derived): for $h\diamond h$ with $h$ in this class, FMT-1 gives
  $L(h\diamond h)^{1+o(1)}\ge L(h)\,\mathrm{Adv}_s^2(h)/O(m^4)$, and here
  $L(h)\,\mathrm{Adv}_s^2(h)\le m^{2+o(1)}\cdot m^2$, so the right side is at most
  $m^{o(1)}$: no more than a trivial bound. For $h^{\diamond k}=h^{\diamond(k-1)}\diamond h$ the outer
  arity is $m^{k-1}$ and the loss factor $O(m^{4(k-1)})$ exceeds the gain $L(h)\le
  m^{2+o(1)}$. Neither of these two orders gives a per-level value.
- Source cell: **conf.** for the rows named (FMT-1, FMT-2 in K-03b); "the reading for
  iterates is derived": **conf.** (it is a reading; not determined, as above).

### Row 5. Threshold 2, $T_2^m$

- Two levels: **conf.** K-02, form B context, p. 6: Pudlák, for $f=g=T^n_2$,
  $C(R_{f\diamond g})\le C(R_f)+C(R_g)-\log\log n$; "We know of no example that
  achieves a bigger gap" (p. 6). Credited to a personal communication of Pudlák, 1992
  (K-02 Sect. 0). K-10 (not audited): printed p. 196, "same". Wording: left to K-11. No
  proof in KRW.
- One level "$\log m+\lceil\log\log m\rceil$": **not determined.** No sheet records a
  value of $D(T_2^m)$. What the sheets and sources do give: $D(T_2^m)=O(\log m)$, since
  $T_2^m$ is symmetric (row 7: Wegener Ch. 3, Theorem 4.1), and $D(T_2^m)\ge
  \lceil\log m\rceil$ (Wegener p. 247). Settled by: the source of claim 2 of N24
  (Krichevskii 1964; issue K-11) together with the upper bound of claim 1 (N24; issues
  K-12, K-13).
- $k$ levels "$k\log m+\log\log m+\Theta(k)$": **not determined** from the sheets; the
  statement is N27, N28, derived, not audited. Settled by the audits of K-12 (N27) and
  K-13 (N25).
- Per level "$\log m+c$, $1\le c\le6$": **not determined**, for the same reason (N28).
- Source cell: two levels **conf.** as above; "$k$ levels: N27, N28, derived, not
  audited": **conf.** (the status line of N27, N28 in `e2/STATE.md`).

### Row 6. Majority of three, $\mathrm{Maj}_3$

- One level "3; size 5": size **conf.**: Ueno, Theorem 3.1 (p. 689, text layer):
  $L(\mathrm{MAJ}_3)=L_m(\mathrm{MAJ}_3)=5$, with the formula
  $(x_1\wedge x_2)\vee((x_1\vee x_2)\wedge x_3)$. Depth 3: scout's, from size 5 and (E1),
  and the depth of that formula.
- $k$ levels, size "between $4^k$ and $5^k$": **conf.** `notes/k/K-05-prior-art.md`
  Sect. 2.6 (Laplante, Lee, Szegedy, preprint v2; sourced there): Theorem 36 (p. 12,
  page image), $L^\epsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\epsilon)4^h$; Prop. 38,
  $L(\mathrm{R\text{-}MAJ}_3^h)\le5^h$. Ueno p. 687 (page image) restates
  $4^h\le L(\mathrm{BRecMAJ}_3^h)$ from the adversary bound and notes
  $L_m(\mathrm{BRecMAJ}_3^h)\le5^h$ "as noted in [15]". Monotone, Ueno Theorem 6.1:
  $L_m(\mathrm{BRecMAJ}_3^2)\ge20$; Theorem 6.2 (p. 694, page image):
  $L_m(\mathrm{BRecMAJ}_3^h)\ge4^h+\frac{13}{36}\left(\frac83\right)^h$ for $h\ge2$.
  Ueno p. 694: the non-monotone case is not investigated. (Theorem 6.1 is on p. 692,
  text layer only.)
- Depth "between $2k$ and $3k$": **conf.** as derived (scout's): from $4^k$ and (E1);
  from the depth-3 formula iterated.
- Per level "between 2 and 3": **conf.** as derived from the line above.
- Source cell "Laplante, Lee, Szegedy 2006; Ueno 2012; abstract and search extract":
  **corr.** LLS is sourced in K-05-PA (preprint; journal not opened), not only an
  abstract. Ueno: the bounds of this row are in arXiv 0902.2146v1 (2009), read. A 2012
  paper of Ueno exists: "Formula Complexity of Ternary Majorities", COCOON 2012, doi
  10.1007/978-3-642-32241-9_37 (resolved; Sect. 0); no open copy found, not read.
  Whether it is the "Ueno 2012" of N31 and N33, and whether it bounds
  $\mathrm{Maj}_3^{\diamond k}$: **not determined**; settled by reading it (owner: no
  open copy).

### Row 7. Any symmetric kernel

- One level "$\Theta(\log m)$": **conf.** Upper bound: Wegener Ch. 3, Theorem 4.1
  (p. 76, page image; run 2): "Each symmetric function $f\in S_n$ with one output as well
  as the sorting function may be computed by a circuit of size $O(n)$ and depth
  $O(\log n)$"; the proof is credited to Muller and Preparata (75). Wegener p. 247 (page
  image) repeats it as "the depth of all symmetric functions is $\Theta(\log n)$". Lower
  bound $\lceil\log m\rceil$ for $h$ depending on all variables: p. 247. Scout's remarks,
  not sourced: the basis of Ch. 3 was not checked (the proof was not read); a circuit
  unfolds into a formula of the same depth; a change between $B_2$ and the de Morgan
  basis changes depth by at most a constant factor.
- $k$ levels "at most $k\,D(h)$": **conf.** K-02: $C(R_{f\diamond g})\le C(R_f)+C(R_g)$,
  "clearly" (KRW p. 6), stated without proof.
- Per level "$\Theta(\log m)$": **conf.** as derived: lower $\log m$ by Wegener p. 247
  applied to $h^{\diamond k}$ ($m^k$ essential variables, if $h$ depends on all of
  them; scout's), upper $D(h)=O(\log m)$.
- Source cell "memory": **corr.** Wegener Ch. 3 Theorem 4.1 (statement read, proof not
  read) and p. 247.

### Row 8. The universal relation $U_m$

Scout's remark from K-02 (1.10): KRW's $U_{k,n}$ composes $k$ universal relations, each
on $n$ bits; EIRS's $UCR_{d,k}$ (K-03a, EI-1) has $d$ levels of $k$ bits. N33's $m$ is
the bits per level.

- Kernel cell "a relation, not a function": **conf.** (K-02 (1.10); K-03a Sect. 2.3).
- One level "$m+O(1)$": **conf.** as reported: K-03a Sect. 1.3, KM p. 48:3,
  $CC(U_n)=n+1$, deterministic, credited to Tardos, Zwick (not sourced). Also K-02:
  KRW p. 13, $\Phi(U_{1,n})\ge n-1$, "not hard to show", stated without proof; this is an
  **amortized (direct-sum)** bound. It bounds one level only through $C\ge\Phi$, which
  holds because $\Phi$ is an infimum over $k$ that includes $k=1$ (scout's step; KRW do
  not state it).
- Two levels "at least $2m-1$ for large $m$": **conf.** as reported only: K-03a
  Sect. 1.3, GMWW rev. 11 Thm 2.22 (p. 14) and KM p. 48:3, both crediting Håstad,
  Wigderson 1993; not proved in any version read. Proved in a version read: K-03a EI-2,
  $CC(UCR_{2,k})\ge2k-3\sqrt k-\log(6k^3)$; and KM-2,
  $CC(U_m\diamond U_n)\ge m+n-O(\log m)$ for any $m,n$ (proof with deferrals).
- $k$ levels "at least $km-O(k^3\log k)$": **conf.** as cited: K-02, Theorem 6.3 (KRW
  p. 9, cited from Håstad, Wigderson "to appear"; not checked). K-03a records a different
  report of the same authors: EI p. 4, "$dk-2^{O(d)}$". Proved in a version read: K-03a
  EI-1, $CC(UCR_{d,k})\ge dk-O\bigl(d^2(k\log k)^{1/2}\bigr)$.
- "open for $k\ge\sqrt m$": **conf.** K-02, remark p. 9: both bounds leave open
  whether $C(U_{k,n})=\Omega(kn)$ when $k\ge\sqrt n$.
- Per level "about $m$ in that range": **conf.** as derived from the bounds above and the
  upper bound $C(U_{k,n})\le kn(1+o(1))$ (K-02, KRW p. 9, stated without proof; the
  limit variable not stated).
- Source cell: **conf.**, with Theorem 6.3 cited, not proved, in KRW.

### Row 9. Hardest function, $D(h)\ge m-O(\log m)$

- "$D(h)\ge m-O(\log m)$": **conf.** as derived from a report: K-03a Sect. 1.3 records
  DM p. 18 and Ta p. 13: functions on $m$ bits with formula complexity at least
  $2^m/\log m$, cited from Jukna, Theorem 1.23 (not sourced); with (E1),
  $D\ge m-\log m$ (scout's).
- One level "about $m$": the lower half **conf.** as in the bullet above; an upper bound
  $D(h)\le m+O(\log m)$ is **not determined** from the sheets (none records one);
  settled by a sourced upper bound on the depth of every function on $m$ bits.
- "proved: at least $(k-1)\log m+\log L(h)$": **n.f.** in the sheets. "Proposition 29.1
  of the analysis record" is not in the repository. Scout's remark: an argument of the
  form of N25 (a) (fix all blocks but one so that the outer function is a literal of
  the remaining block) gives $L(f\diamond g)\ge r\,L(g)$ with $r$ the number of essential
  variables of $f$, hence the bound; derived, unaudited. No source found after a search
  under: the sheets K-02, K-03a, K-03b, K-04, K-05-PA for "essential", "relevant
  variable", "depends on all"; the web query `formula size composition lower bound
  "L(f \circ g)" "number of relevant variables" OR "essential variables" times "L(g)"
  restriction lemma` (run 2). GM-4 shows equality for $f=\vee_m$.
- "conjectured: about $km$: Karchmer, Raz, Wigderson 1995": **not found** in this form.
  K-02 Sect. 2: no statement of the paper is labelled a conjecture except form F (the
  universal relation), and the value "$km$" is not printed. Nearest (K-02): form B, the
  belief that $C(R_{f\diamond g})$ "may be related to", or is "close to",
  $C(R_f)+C(R_g)$ (pp. 6, 11), with no quantifier and no error term; iterated on a
  hardest $h$ it reads as about $km$ (scout's reading). Also hypothesis C of
  Theorem 5.1 (a factor $1+\varepsilon$ for $f\diamond f$, every $f$; the proof uses the
  hardest $f$ on $\log n$ variables), hypothesis D (random $f$, every $g$), and plan E (a
  hard $f$ with $C(R_f^{(k)})=\omega(k\log n)$, a **direct-sum** statement, not one about
  composition).
- Per level "unknown, between $\log m$ and $m$": **conf.** as a reading (scout's): the
  floor $\log m$ (Wegener p. 247 on $h^{\diamond k}$) and $D(h)\le m+O(\log m)$ (not
  recorded in a sheet; scout's remark).
- Source cell "analysis record, Proposition 29.1, derived; the conjecture: Karchmer,
  Raz, Wigderson 1995": the first part **not found** (the record is not in the
  repository); the second as in the bullet on "conjectured" above.

### Row 10. Set covering, monotone depth

- "$\Omega(k\log^2m)$ for $m=\log n$ and $k=\log n/\log\log n$": **conf.** K-02,
  Theorem 8.6 (p. 12): $C(R^m_{f^{(k)}})\ge C(I^{(k)}_{l,\log n})=
  \Omega(k(\log\log n)^2)$, $l=c\log\log n$, $f$ monotone on $\log n$ variables from
  Theorem 8.4 (set covering, p. 12). With $m=\log n$ this is $\Omega(k\log^2m)$.
  Theorem 8.4 is cited by KRW (Razborov 1990; Karchmer's book), not checked. Rule 4
  fields as K-02 records them for Theorem 8.6: model monotone circuits, through
  $d_m(f)=C(R^m_f)$ (Theorem 2.3); basis, size measure and uniformity of the lower
  bound: not stated in the source.
- Per level "$\Omega(\log^2m)$": **conf.** as derived: K-02 Cor. 8.5 states
  $I^{(k)}_{l,n}\le_k(R^m_f)^{(k)}\le R^m_{f^{(k)}}$ with $k$ free; with the rank bound
  this gives $k\log\binom m l-k$ for every $k$ (scout's reading). Upper bounds on
  $D_m(f^{(k)})$: not recorded.
- One level (empty): scout's: $\log\binom ml-1=\Omega(\log^2m)$ by the same route.
- Kernel cell "set covering, monotone depth": **conf.** K-02: the function of
  Theorem 8.4 is set covering (p. 12); the bound is for monotone depth.
- Source cell "sheet K-02, Theorem 8.6": **conf.**

### Row 11. The relation of Feder, Kushilevitz, Naor; direct sum

- "$O(\log n)$" and "two copies: $C(R)+O(1)$": **conf.** K-02 form H context, KRW p. 4,
  as cited by KRW (not checked against FKN): an example with $C(R\otimes R)=C(R)+O(1)$,
  $C(R)=O(\log n)$. This is $\otimes$ (Definition 3.1), not $\diamond$.
- Per level "the second copy is almost free": **conf.** as a reading of the same report,
  for the **direct sum** of two copies only: $C(R\otimes R)-C(R)=O(1)$. No sheet records
  more than two copies, and none records a statement about composition for this $R$.
- "direct sum, not composition": **conf.** (K-02, Definition 3.1, p. 4).
- Also on p. 4: for non-deterministic complexity the saving is at most an additive
  $O(\log n)$ (K-02).
- Source cell "sheet K-02, p. 4 of the paper": **conf.** (author copy p. 4; cited by KRW
  from Feder, Kushilevitz, Naor, not checked).

### Row 12. Tree evaluation; space

- Kernel cell "tree evaluation; space, not depth": **conf.** for the upper bound, which
  is a space bound (Theorem 1.1 below). The conjecture of Cook, Mertz below is about
  formula depth.
- "space $O(\log n\cdot\log\log n)$ is enough": **conf.** Cook, Mertz, cm25,
  **Theorem 1.1, p. 3** (text layer, run 2): "TreeEval can be computed in space
  $O(\log n\cdot\log\log n)$." Rule 4 (scout's reading of the text): problem TreeEval;
  model space-bounded computation; the algorithm is given as a uniform register program
  and turned into a space bound by Proposition 2.5 (p. 6: a "space $c$ uniform register
  program" with $s$ registers over $R$ and $t$ instructions gives space
  $O(c+s\log|R|+\log t)$); uniform; basis, size and depth: not applicable. The input
  length $n$ and the parameters of TreeEval in Theorem 1.1: not read here.
- "an additive cost per level was conjectured": **conf.** Cook, Mertz Conjecture 6.1
  (p. 16, text layer, run 2; also M-07 Sect. 2.4), stated as the KRW conjecture:
  for large enough $n_1,n_2$, every $g_1$ and at least a $2/3$ fraction of $g_2$,
  $\mathrm{depth}(g_1\circ g_2)\ge\mathrm{depth}(g_1)+\mathrm{depth}(g_2)-O(1)$; and
  Lemma 6.3 (p. 17): Conjecture 6.1 implies $\mathrm{depth}(\mathrm{TreeEval}_{2,d,h})
  =\Omega(dh)$, an additive cost per level, in formula depth. Also in print, for
  branching programs: Cook, McKenzie, Wehr, Braverman, Santhanam p. A:2 (text layer):
  "We conjecture that $BT_d(h,k)$ does not lie in NL"; p. A:4 (text layer): the number of
  pebbles needed "grows as $\Theta(h)$", and the Thrifty Hypothesis, "Thrifty BPs are
  optimal among $k$-way BPs solving $FT_d^h(k)$", which the authors pose as "another
  interesting open question", not as a conjecture.
- Source cell "Cook, Mertz 2024; N17; memory": **corr.** Cook, Mertz is now read at
  Theorem 1.1, Conjecture 6.1, Lemma 6.3 (cm25). N17 is a seed, not a source; not
  checked here.
- Scout's remark: TreeEval puts a function on each node as part of the input; it is not
  $h^{\diamond k}$ of a fixed kernel.

### Mixed compositions nearest to row 9

- "Any outer $f$ with inner parity: additive up to lower-order terms (rows Hå-1, DM-1)":
  **corr.** In formula size, not depth. DM-1: $L(f\diamond\oplus_n)\ge L(f)L(\oplus_n)/
  2^{\tilde O(\sqrt{m+\log n})}$, $f$ non-constant. Hå-1 is not stated as a composition
  (Andreev's function; for fixed $H$ by the K-03a scout's reading). Ta-1 (not named in
  N33) gives $L(h\circ\oplus_m)=\Theta(L(h)\,m^2)$. In depth: K-02, Theorem 4.3 (cited
  from Håstad), $C(R_{f\diamond\oplus_n})\ge C(R_f)+C(R_{\oplus_n})-O(\log\log n)$, not
  checked.
- "Any outer $f$ with inner $U_n$ or the multiplexer: $\log L(f)+n$ minus small terms
  (rows GM-1, KM-1, MS-1)": **conf.** with the terms: GM-1, $-O(1+\frac mn)\log m$;
  KM-1, $-2\log m-10$, proof incomplete in the version read; MS-1, the multiplexer
  function, $n\ge6\log m$, $-O(\log^*n)$, resting on a deferred bound (K-03b scout:
  the printed steps give $-O(\log n)$). $U_n$ is a relation; MS-1 is a function.
- "Outer $U_m$ with a random inner $f$: $m+n-O(\sqrt m)$ (row Wu-4)": **conf.**, with
  $m=\omega(\log^2n)$, $n=\omega(\sqrt m)$ (K-03b Wu-4).
- "$m+n-O(\log n)$ by the abstract of Chukhin and others 2026": waits for K-11.
- "Monotone outer and inner: $\log L$ of the outer function plus a weakened inner term
  (rows dR-4 to dR-6)": **conf.** The inner functions are fixed: $\mathrm{stConn}_n$
  ($+\Omega(\log L(mKW_{\mathrm{stConn}_n}))$), $\mathrm{Clique}_{n,k}$ ($+\Omega(k)$,
  $k\le2^{\varepsilon\sqrt{\log n}}$), $\mathrm{Gen}_n$ ($+\Omega(n^\varepsilon)$); the
  outer is any non-constant monotone $f$ on $m$ bits; $n$ sufficiently large. The
  threshold of "sufficiently large": dR-4, not stated in the source (K-03b); dR-6, K-03b
  records "every sufficiently large $n$" and no threshold; dR-5, K-03b records that the
  extension to general $n$ needs $n$ large enough that $m\le2^{\varepsilon\sqrt{\log n}}$,
  with $m$ the outer arity (p. 86). Scout's remark: this condition ties the outer arity
  to $n$, so dR-5 does not give a bound with the outer function equal to the inner
  $\mathrm{Clique}_{n,k}$, whose arity is that of an adjacency matrix of $n$ vertices.
  dR-4 (ii) and dR-5 (ii) also have outer $U_m$, semi-monotone.

## 2. The doubling factors of N32, per row (scout's computation, derived)

$g_j=a(2^{j+1})/a(2^j)$, from the bounds of Section 1. "n.d." = not determined by the
recorded bounds.

| Row | $a(k)$ from the recorded bounds | $g_j$ | Range |
| --- | --- | --- | --- |
| 1 | $\lceil k\log m\rceil$ | $\lceil2^{j+1}\log m\rceil/\lceil2^j\log m\rceil$; $=2$ for $m$ a power of 2; otherwise in $[2-1/a(2^j),\,2]$; e.g. $m=3$: $g_0=2$, $g_1=7/4$ | all $j\ge0$, $m\ge2$ |
| 2 | $2k\log m$ | $2$ exactly | $m$ a power of 2, all $j$ |
| 3 | $\lceil2k\log3\rceil\le a(k)\le2\lceil k\log3\rceil$ | $g_0=7/4$ if Sipser's report holds ($a(1)=4$, $a(2)=7$); $g_j\to2$; $g_j\ge\frac{2\cdot2^j\log3}{2^j\log3+1}$ | $m=3$, all $j$ |
| 4 | n.d. | n.d. | |
| 5 | two levels only: $a(2)\le2a(1)-\log\log m$ (KRW, Pudlák) | $g_0\le2-\log\log m/a(1)$; $j\ge1$: n.d. from the sheets (N27, N28 not audited) | $j=0$ |
| 6 | $2k\le a(k)\le3k$ | $g_j\in[4/3,\,2]$; n.d. beyond | $m=3$ |
| 7 | $\lceil k\log m\rceil\le a(k)\le k\,D(h)$, $D(h)=\Theta(\log m)$ | n.d.; only $g_j\ge 2\log m/D(h)$ when this is below 2 | |
| 8 | $km-O(k^2\sqrt{m\log m})\le a(k)\le km(1+o(1))$ (EI-1 proved; upper bound stated without proof) | $g_j\to2$ while $2^j=o(\sqrt{m/\log m})$; n.d. for $2^j\ge\sqrt m$ | relation, not function |
| 9 | $(k-1)\log m+\log L(h)\le a(k)\le k\,D(h)$ (lower: scout's, no source) | n.d. | |
| 10 | $\Omega(k\log^2m)$, monotone; no upper bound recorded | n.d. | monotone |
| 11 | not a composition | not defined | direct sum |
| 12 | not $h^{\diamond k}$ | not defined | space |
| A (added) | $a(k)\ge2k\log\mathrm{sumPI}(h)$, $L(h^{\diamond k})\le L(h)^k$ | n.d. | every $h$ |
| A2 (added) | $a(k)\ge2k\log\mathrm{Adv}^\pm(h)$ | n.d. | every Boolean $h$ |

**Claim 5 of N32, sentence by sentence.**

- "$g_j=2$ for $\wedge$, $\vee$, $\oplus$": **corrected.** $g_j=2$ for every $j$ when $m$
  is a power of 2 (rows 1, 2). For other $m$, $g_j\le2$ and $g_j\to2$; it can be below 2,
  e.g. $\vee_3$: $g_1=7/4$; $\oplus_3$: $g_0=7/4$ if Sipser's report holds (scout's).
- "$g_j\to2$ for threshold 2 (N28)": **not found** in the sheets beyond $j=0$; it rests
  on N28, not audited. The sheets give $g_0\le2-\log\log m/a(1)$.
- "and for the universal relation while $2^j$ is well below $\sqrt{m/\log m}$":
  **confirmed** as derived from EI-1 (proved in the version read, K-03a) and the upper
  bound of KRW p. 9 (stated without proof). EIRS call EI-1 "almost tight for
  $d=o((k/\log k)^{1/2})$" (K-03a). It is a relation.
- "No kernel is known whose factors stay away from 2 as $m\to\infty$": **not found**: no
  sheet states it, and no source read states the contrary. The cases with $g_j<2$
  above (rows 1, 3, 6) have fixed $m$ or tend to 2.

## 3. Rows to add

Search: the sheets K-02, K-03a, K-03b, K-05 (note and prior art), M-07, M-08 searched
for "iterat", "self-compos", "adversary", "recursive maj", "$f^{(k)}$", "$U_{k,n}$";
the text layers of Wegener, LLS, HLS 2006, Gál-Tal-Trejo Nuñez, Cook-Mertz, CMWBS,
Ueno searched for "parity", "Krapchenko", "symmetric", "recursive", "Theorem",
"conjecture", "thrifty"; two web searches: (1) `iterated composition f∘f formula depth
lower bound self-composition "KRW" iterated function`; (2) `formula complexity of
iterated majority composition lower bound "recursive majority" formula size depth`.
Search (1) returned only sources already in the sheets (GMWW, Meir, Chukhin and others
2025). Search (2) returned Ueno (read, row 6) and LLS (in K-05-PA). Run 2: row A2
was found by the grep for "adversary" in run 1 and omitted there; it is added from
K-05-PA Sects. 2.13, 2.14. Run 2 query (3): `Kenya Ueno "Formula Complexity of Ternary
Majorities" pdf`: the COCOON 2012 paper, no open copy (Sect. 0).

| Added row | Bound | Source; status |
| --- | --- | --- |
| A. Every Boolean $h$ | $\mathrm{sumPI}(h^{\diamond k})=\mathrm{sumPI}(h)^k$ and $\mathrm{sumPI}^2\le L$, so $L(h^{\diamond k})\ge\mathrm{sumPI}(h)^{2k}$ and $D(h^{\diamond k})\ge2k\log\mathrm{sumPI}(h)$ (scout's combination); also $\mathrm{ADV}(h^{\diamond k})=\mathrm{ADV}(h)^k$ with $\mathrm{ADV}^2\le L$; upper $L(h^{\diamond k})\le L(h)^k$ | LLS Cor. 17 (p. 6), Thm 24 (p. 8), Prop. 37; HLS 2006 Thm 2 (p. 2, credited to Ambainis, LLS); HLS 2007 p. 10; all as recorded in `notes/k/K-05-prior-art.md` Sects. 2.6, 2.7 and the K-05 note Sect. 8.1 (sourced there). The limit of these two measures, at most $2\log m$ per level, is K-05 Lemma A (Sect. 8.2): **derived, by the ruling `ledger/2026-12-09-K-05-chair-2.md`** |
| A2. Every Boolean $h$, general adversary bound | $\mathrm{Adv}^\pm(f\circ g^n)\ge\mathrm{Adv}^\pm(f)\,\mathrm{Adv}^\pm(g)$ for $g\colon\mathcal C\to\{0,1\}$, $f\colon\{0,1\}^n\to E$ (the same $g$ on $n$ disjoint blocks); with $f=h^{\diamond(k-1)}$, $g=h$ and induction, $\mathrm{Adv}^\pm(h^{\diamond k})\ge\mathrm{Adv}^\pm(h)^k$; with $L(f)\ge(\mathrm{ADV}^\pm(f))^2$: $L(h^{\diamond k})\ge\mathrm{Adv}^\pm(h)^{2k}$ and $D(h^{\diamond k})\ge2k\log\mathrm{Adv}^\pm(h)$ (scout's combination, derived). A 6-bit monotone $g$ with $C_0=C_1=3$ whose iterates have $\mathrm{ADV}^\pm(g^d)\ge\mathrm{ADV}(g^d)^{1.098}$, as printed | LMRSS Lemma 5.2 (p. 11, page image), `notes/k/K-05-prior-art.md` Sect. 2.14; HLS 2007 Theorem 7 (p. 10, page image) and Sect. 7.2 (p. 25), Sect. 2.13 there; sourced there (arXiv v2 of each). K-05-PA's scout notes a doubt on the printed exponent of Sect. 7.2 ($C_0(g)C_1(g)$ printed where $C_0(g^d)C_1(g^d)$ is needed). Scout's remark: I take HLS's $\mathrm{ADV}^\pm$ and LMRSS's $\mathrm{Adv}^\pm$ as one measure, as K-05 Sect. 8.1 does; not checked. Per-level limit for $\mathrm{ADV}^\pm$: K-05 Lemma A in its $\mathrm{ADV}^\pm$ form rests on an ingredient without source (K-05 Sect. 8.2); derived |
| B. $\mathrm{Maj}_m$ | for non-constant $h\in\mathcal B_b$: $L(h\circ\mathrm{Maj}_m)\ge L(h)\,m^2/\mathrm{polylog}(bm)$; with $h=\mathrm{Maj}_m^{\diamond(k-1)}$, $b=m^{k-1}$: $\log L(\mathrm{Maj}_m^{\diamond k})\ge\log L(\mathrm{Maj}_m^{\diamond(k-1)})+2\log m-O(\log(k\log m))$ (scout's application); the loss grows with $k$ | Gál, Tal, Trejo Nuñez, Thm 3.1 (p. 35:6, page image), as recorded in K-05-PA Sect. 2.8; not re-read by me |
| C. Monotone universal relation for composition $U^m_{k,n}$ (a relation) | $C(U^m_{k,n})\ge nk-2$ for all $k,n$ | K-02, KRW Theorem 7.2 (p. 10), proved there |
| D. Monotone $f$, any $k$ (a reduction, not a bound) | $(R^m_f)^{(k)}\le R^m_{f^{(k)}}$: the $k$-fold direct sum reduces to the $k$-fold composition | K-02, KRW Cor. 8.3 (p. 11) |
| E. Unbalanced recursive majority $\mathrm{URecMAJ}_3^h$ (not $h^{\diamond k}$: one block per level) | $L=L_m=4h+1$ | Ueno Thm 5.1 (p. 690, text layer only) |
| F. Iterated XOR-composition (conditional) | Thm 12 of MS: if Conjecture 11 holds then $\mathsf P\ne\mathsf{NC}^1$ | K-03b Sect. 1.5; conditional, no bound |
| Chukhin, Kulikov, Mihajlin, Smal 2026 | waits for K-11 | arXiv 2611.36230, not read |

No other kernel with a proved bound on $h\diamond h$ or $h^{\diamond k}$ was found after
the search above.

## 4. Claim 6 of N34, sentence by sentence

1. "In the game of $h\diamond h$ the players may answer inside a block in which their two
   inner values agree: the outer kernel sees no difference there, but the strings
   differ." **Confirmed** as a reading of the definitions: K-02 (1.3) $R_f$ accepts any
   $i$ with $x_i\ne y_i$, and (1.9) defines $f\diamond g$ on $nm$ bits. KRW p. 6 (K-02,
   "How the paper relates its forms") give the near-additivity argument only for inputs
   where $x_i=y_i$ forces $\vec X_i=\vec Y_i$. The sheets K-03b record compositions that
   instead allow rejection when the inner values agree (MS, Wu; K-03b Sect. 2.9).
2. "In the monotone game this freedom does not bring the composition below the direct
   sum of the two games (Lemma 8.1 of KRW, sheet K-02 ...)." **Confirmed.** K-02:
   Lemma 8.1 (p. 11), for monotone $f,g$, $R^m_f\otimes R^m_g\le R^m_{f\diamond g}$;
   Cor. 8.2, $C(R^m_f\otimes R^m_g)\le C(R^m_{f\diamond g})$; Cor. 8.3 for $k$ levels.
3. "(... compare row dR-2 of sheet K-03b)." **Confirmed** as a pointer: dR-2 (dR
   Thm 3.2, p. 33, K-03b) reduces $mKW_f\circledast mKW_g$, in which the output entry
   must also satisfy $a_i>b_i$, to $mKW_f\diamond mKW_g$; the paper says KRW
   "implicitly observed" it, and Remark 3.3 (p. 34): the reduction "works in the
   monotone setting but not in the non-monotone and the semi-monotone settings". N34
   does not call dR-2 the direct sum. To keep them apart in words: Lemma 8.1 reduces the
   **direct sum** $R^m_f\otimes R^m_g$ to the composition; dR-2 reduces the
   **composition with the extra condition** $\circledast$ to the composition.
4. "For the universal relation, where every pair of distinct strings is allowed, two
   levels still cost at least $2n-1$ (sheet K-03a)." **Corrected.** K-03a records
   $C(R_{U_n\diamond U_n})\ge2n-1$ **for large $n$**, as a report (GMWW rev. 11
   Thm 2.22; KM p. 48:3; credited to Håstad, Wigderson 1993); no version read proves
   it. Proved in a version read: EI-2, $2k-3\sqrt k-\log(6k^3)$; KM-2,
   $m+n-O(\log m)$ (with deferrals).
5. "A refuter among functions would have to use this freedom." **Not found** in the
   sheets: a reading of the analysis session. The nearest printed statement is dR
   Remark 3.3 above.

## 5. Seed check: the "Reading" paragraph of N33 (recorded, not asked)

- "In rows 1 to 7 one level costs $O(\log m)$": confirmed for rows 1 to 3, 6, 7 by
  Section 1, and for row 5 through row 7, since $T_2^m$ is symmetric (Wegener Ch. 3,
  Theorem 4.1); row 4 rests on Me's report (K-03b Sect. 4).
- "Rows 8 and 11 are relations. Row 10 is monotone": confirmed.
- "for no function with $D(h)=\omega(\log m)$ is anything proved for $h\diamond h$ above
  the floor": not found as a statement in any sheet; the sheets give no counterexample
  among non-monotone functions (scout's reading).

## 6. Abstract against full text

- Ueno: no difference found. The abstract (p. 685, text layer) already says "monotone
  formula size lower bounds of balanced recursive ternary majority functions"; p. 694
  repeats that the non-monotone case is not investigated.
- Cook, Mertz: the abstract's main result is Theorem 1.1 (p. 3) as stated; no
  difference found in the pages read.

## 7. Not verified

- Wegener: the proof and the basis of Ch. 3 Theorem 4.1: not read (statement read on a
  page image). Ch. 10 (cited by GMWW for row 1): not read.
- Ueno 2009: Theorems 3.1, 5.1, 6.1 and the abstract from the text layer only; Theorem
  6.2 and pp. 686, 687 on page images. The page range of the file (685 to 696) against
  the arXiv journal reference (433 to 444, the range of the COCOON 2012 paper): not
  resolved. Ueno 2012 (COCOON): no open copy; not read; listed for the owner.
- CMWBS: text layer only, pp. A:1 to A:4. The two ACM texts: no open copy (M-07).
- Cook, Mertz: text layer only; Theorem 1.1, Proposition 2.5, Conjecture 6.1, Lemma 6.3
  and pp. 1 to 3. The definition of TreeEval and its parameters in Theorem 1.1: not read.
- All statements taken from K-02, K-03a, K-03b, K-05, K-05-PA, K-10, M-07 as those
  sheets record them; I did not re-read their sources. K-10 is not audited (board, run
  267). K-05 Lemma A is derived by the ruling `ledger/2026-12-09-K-05-chair-2.md`.
- Every item marked "scout's": derived, unaudited. In particular (E1) to (E3), the
  depth readings of Wegener's (8.7), the values for $\oplus_3$, the FMT computation of
  row 4, the bound of row 9, the per-level readings of rows 10 and B, and all of
  Section 2.
- Sipser's and Pudlák's examples: reported by KRW without proof; their wording is K-11's.
