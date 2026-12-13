# K-18. Kernels under self-composition: the table of N33, checked

Scout run 1 of 13 Dec 2026. Status claimed: **sourced** for the statements read in this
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
art), M-07, M-08 and the scout sheet K-10 are used as they stand; their versions are in
their own Section 0.

| Source | Identifier, check | Version opened | Read depth in this run |
| --- | --- | --- | --- |
| Wegener, *The Complexity of Boolean Functions*, 1987 | a book; no DOI or arXiv identifier found; the open copy is the ECCC book file held as `sources/pdf/Wegener-1987-complexity-of-Boolean-functions-ECCC-cobf.pdf` (not downloaded by me) | that file | **partial**: Ch. 8, Sect. 8.4, p. 247 (first page of the section) and Sect. 8.8, pp. 259 to 261 up to Theorem 8.3, the statements of Lemma 8.2 and Theorem 8.2 with its proof, on page images (PDF pp. 258 and 272) and in the text layer. Ch. 3, Theorem 4.1 (cited on p. 247) **not read** |
| Ueno, "A Stronger LP Bound for Formula Size Lower Bounds via Clique Constraints" | arXiv 0902.2146; the arXiv API gives v1, 12 Feb 2009, author Kenya Ueno, journal reference "STACS 2009, 433-444". Title, first author, year match the search result | arXiv v1 (12 pp.). The file's own running head says "Symposium on Theoretical Aspects of Computer Science 2009 (Freiburg), pp. 685–696": the page range differs from the arXiv journal reference; not resolved | **partial**: pp. 685 to 686 (abstract, Definition 1.1, introduction) on page images; Theorem 3.1 (p. 689), Theorems 5.1, 6.1 (text layer), Theorem 6.2 (p. 694, page image). The "Ueno 2012" journal version that N31 and N33 name: **not identified, not opened** |
| Cook, Mertz, "Tree Evaluation is in Space $O(\log n\cdot\log\log n)$" | identifiers as resolved in `notes/m/M-07-search-superlinear-threshold.md` Sect. 0.3: STOC 2024, doi 10.1145/3618260.3649664; SIAM J. Comput., doi 10.1137/24M1690126 | author copy of the journal version, held as `sources/pdf/Cook-Mertz-2025-tree-evaluation-SICOMP-authorcopy-cm25-iuuk.pdf` | title and abstract (text layer). Statements beyond the abstract are taken from M-07 Sect. 2.4 |
| Cook, McKenzie, Wehr, Braverman, Santhanam, "Pebbles and Branching Programs for Tree Evaluation" | arXiv 1005.2642; the arXiv API gives v1, 15 May 2010, first author Stephen Cook. Title, first author, year match | the journal-layout author copy held as `sources/pdf/Cook-McKenzie-Wehr-Braverman-Santhanam-2012-pebbles-branching-programs-tree-evaluation-TOCT-layout-authorcopy-Wehr-page.pdf`; its journal DOI was not resolved in this run | **partial**: abstract and introduction pp. A:1 to A:3 (text layer only) |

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
- Source cell "(Wegener 1987)": **corr.** The sheet row is GMWW rev. 11, Thm 3.10; it
  cites Wegener, Ch. 10, which I did not read.

### Row 2. $\oplus_m$, $m$ a power of 2

- One level "$2\log m$": **conf.** in the de Morgan model. Wegener, Theorem 8.2 (p. 261,
  page image): for $f_n=x_1\oplus\dots\oplus x_n$, $L(f_n)=n$ over $B_2$ and
  $L_U(f_n)\ge n^2$; if $n=2^k$, $L_U(f_n)=n^2$. Here $U=B_2-\{\oplus,\equiv\}$, with
  literals at the leaves (pp. 259 to 260). The method is credited to Krapchenko (71,
  72b); Wegener presents "a simpler proof due to Paterson" (p. 260). Depth: $D(\oplus_m)\ge2\log m$ by (E1); $D(\oplus_m)\le2\log m$ from
  formula (8.7) of the proof, which adds depth 2 per halving (scout's reading; Wegener
  states only size). Scout's remark: over the full binary basis $B_2$ the same function
  has size $n$ and depth $\lceil\log n\rceil$; the model matters.
- $k$ levels "$2k\log m$: parity of $m^k$ bits": **conf.** "Parity of parities is
  parity": Gál, Tal, Trejo Nuñez, p. 35:9, as recorded in `notes/k/K-05-prior-art.md`
  Sect. 2.8 (sourced there; not re-read by me), and (E2). $a(k)=2k\log m$ by Theorem 8.2
  with $n=m^k$, (E1) and (8.7) (scout's).
- Per level "$2\log m$, the adversary bound": **conf.** for the value (as above).
  "the adversary bound": K-05 note, Sect. 8, records that adversary bounds give at most
  $2\log m+O(1)$ per level; K-02 records KRW p. 13: Khrapchenko's bound is additive under
  $\otimes$, $\Phi(R_{\oplus_n})\ge2\log n$.
- Source cell "Khrapchenko 1971; memory": **corr.** Now sourced through Wegener,
  Theorem 8.2 (read: statement and proof). Khrapchenko's own papers were not read.

### Row 3. $x_1\oplus x_2\oplus x_3$

- "two levels cost strictly less than twice one level": **conf.** as KRW report it.
  K-02, form B context, author copy p. 6: "Sipser: strict inequality for
  $f=g=x_1\oplus x_2\oplus x_3$"; K-10 places it on p. 196 of the printed journal text,
  "same". The exact wording: left to K-11. KRW give no proof (K-02: not checked).
- One level (empty in N33): scout's computation: $D(\oplus_3)=4$. Lower:
  $\lceil\log9\rceil=4$ by Theorem 8.2 ($L_U\ge n^2$) and (E1). Upper: two nested
  $\oplus_2$, depth 2 each.
- $k$ levels (scout's computation): $\oplus_3^{\diamond k}=\oplus_{3^k}$ by (E2), so
  $\lceil2k\log3\rceil\le a(k)\le2\lceil k\log3\rceil$. Lower by Theorem 8.2 and (E1);
  upper by (8.7) with halves of unequal size, depth $2\lceil\log N\rceil$ for $\oplus_N$
  (scout's). Hence $a(2)\in\{7,8\}$, and KRW's report of Sipser's example gives
  $a(2)=7$ (scout's, resting on an unproved report).
- Per level in the limit (empty in N33): scout's computation: $2\log3\approx3.17$.

### Row 4. Any $g$ whose soft-adversary bound is almost tight

- One level "at most about $2\log m$, if that bound is at most $m$ (to check)": **corr.**
  K-03b records FMT Remark 7.8: $\mathrm{Adv}_s(f)\le n$ for every $f$ on $n$ bits
  (extracted text only), and Prop. 7.5: $L(f)\ge\mathrm{Adv}_s^2(f)$. With the tightness
  condition of FMT-2, $\mathrm{Adv}_s^2(g)\ge L(g)^{1-O(1/\sqrt{\log L(g)})}$, this gives
  $L(g)\le m^{2+o(1)}$ (scout's). In depth, K-03b (Sect. 4, the FMT item) records only
  Meir's report, Me p. 6: such functions are "relatively easy to compute
  ($D(g)\le2\log n$)", as Me reports, with no proof in the sheet. The condition "to
  check" is settled by Remark 7.8: the bound is always at most $m$.
- $k$ levels "in size, for every outer $f$:
  $L(f\diamond g)\ge L(f)^{1-o(1)}L(g)^{1-o(1)}/O(m^4)$": **corr.** K-03b row FMT-2 (FMT
  Cor. 8.2, p. 34, page image): the $o(1)$ terms are $O(1/\sqrt{\log L(f)})$ and
  $O(1/\sqrt{\log L(g)})$, and **$m$ is the arity of the outer $f$**, not of $g$
  (K-03b, row FMT-1: $f\colon\{0,1\}^m\to\{0,1\}$). It is a two-function bound, not an
  iterate bound.
- Per level "about $\log L(g)$": **corr.** (scout's computation, derived). For
  $h\diamond h$ with $h$ in this class, FMT-1 gives
  $L(h\diamond h)^{1+o(1)}\ge L(h)\,\mathrm{Adv}_s^2(h)/O(m^4)$, and here
  $L(h)\,\mathrm{Adv}_s^2(h)\le m^{2+o(1)}\cdot m^2$, so the right side is at most
  $m^{o(1)}$: no more than a trivial bound. For $h^{\diamond k}=h^{\diamond(k-1)}\diamond h$ the outer
  arity is $m^{k-1}$ and the loss factor $O(m^{4(k-1)})$ exceeds the gain $L(h)\le
  m^{2+o(1)}$. For $h\diamond h^{\diamond(k-1)}$ the condition would be needed for the
  composed inner function; K-03b: "the source states nothing for a random $g$ or a
  composed $g$". So FMT gives no per-level value for iterates.
- Source cell: **conf.** for the rows named (FMT-1, FMT-2 in K-03b); "the reading for
  iterates is derived": the reading is corrected as above.

### Row 5. Threshold 2, $T_2^m$

- Two levels: **conf.** K-02, form B context, p. 6: Pudlák, for $f=g=T^n_2$,
  $C(R_{f\diamond g})\le C(R_f)+C(R_g)-\log\log n$; "We know of no example that
  achieves a bigger gap" (p. 6). Credited to a personal communication of Pudlák, 1992
  (K-02 Sect. 0). K-10: printed p. 196, "same". Wording: left to K-11. No proof in KRW.
- One level, $k$ levels, per level: rest on N24 to N28 (other runs). Not checked here.

### Row 6. Majority of three, $\mathrm{Maj}_3$

- One level "3; size 5": size **conf.**: Ueno, Theorem 3.1 (p. 689, text layer):
  $L(\mathrm{MAJ}_3)=L_m(\mathrm{MAJ}_3)=5$, with the formula
  $(x_1\wedge x_2)\vee((x_1\vee x_2)\wedge x_3)$. Depth 3: scout's, from size 5 and (E1),
  and the depth of that formula.
- $k$ levels, size "between $4^k$ and $5^k$": **conf.** `notes/k/K-05-prior-art.md`
  Sect. 2.6 (Laplante, Lee, Szegedy, preprint v2; sourced there): Theorem 36 (p. 12,
  page image), $L^\epsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\epsilon)4^h$; Prop. 38,
  $L(\mathrm{R\text{-}MAJ}_3^h)\le5^h$. Ueno p. 686 (page image) restates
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
  **corr.** LLS is sourced in K-05-PA (preprint; journal not opened). Ueno: the version
  read is arXiv 0902.2146v1 (2009); a 2012 journal version was not identified.

### Row 7. Any symmetric kernel

- One level "$\Theta(\log m)$": **conf.** at the level of one sentence. Wegener p. 247
  (page image): "We know already (see Theorem 4.1, Ch. 3) that the depth of all
  symmetric functions is $\Theta(\log n)$." Theorem 4.1 of Ch. 3 and its basis were
  not read. Lower bound $\lceil\log m\rceil$ for $h$ depending on all variables: p. 247.
  Scout's remark: the basis of Ch. 3 is not checked; a change between $B_2$ and the
  de Morgan basis changes depth by at most a constant factor (scout's, not sourced).
- $k$ levels "at most $k\,D(h)$": **conf.** K-02: $C(R_{f\diamond g})\le C(R_f)+C(R_g)$,
  "clearly" (KRW p. 6), stated without proof.
- Per level "$\Theta(\log m)$": **conf.** as derived: lower $\log m$ by Wegener p. 247
  applied to $h^{\diamond k}$ ($m^k$ essential variables, if $h$ depends on all of
  them; scout's), upper $D(h)=O(\log m)$.
- Source cell "memory": **corr.** Wegener p. 247 (sentence read; theorem not read).

### Row 8. The universal relation $U_m$

Scout's remark from K-02 (1.10): KRW's $U_{k,n}$ composes $k$ universal relations, each
on $n$ bits; EIRS's $UCR_{d,k}$ (K-03a, EI-1) has $d$ levels of $k$ bits. N33's $m$ is
the bits per level.

- One level "$m+O(1)$": **conf.** as reported: K-03a Sect. 1.3, KM p. 48:3,
  $CC(U_n)=n+1$, deterministic, credited to Tardos, Zwick (not sourced). K-02: KRW p. 13,
  $\Phi(U_{1,n})\ge n-1$, "not hard to show".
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
- "proved: at least $(k-1)\log m+\log L(h)$": **n.f.** in the sheets. "Proposition 29.1
  of the analysis record" is not in the repository. Scout's remark: an argument of the
  form of N25 (a) (fix all blocks but one so that the outer function is a literal of
  the remaining block) gives $L(f\diamond g)\ge r\,L(g)$ with $r$ the number of essential
  variables of $f$, hence the bound; derived, unaudited, no source found. GM-4 shows
  equality for $f=\vee_m$.
- "conjectured: about $km$: Karchmer, Raz, Wigderson 1995": **corr.** K-02 Sect. 2: the
  paper states no conjecture in this form. Nearest: hypothesis C of Theorem 5.1 (a factor
  $1+\varepsilon$ for $f\diamond f$, every $f$), whose proof uses the hardest $f$ on
  $\log n$ variables; hypothesis D (random $f$, every $g$); plan E, a hard $f$ with
  $C(R_f^{(k)})=\omega(k\log n)$ for the direct sum. The value "$km$" is not printed.
- Per level "unknown, between $\log m$ and $m$": **conf.** as a reading (scout's): the
  floor $\log m$ (Wegener p. 247 on $h^{\diamond k}$) and $D(h)\le m+O(\log m)$ (not
  recorded in a sheet; scout's remark).

### Row 10. Set covering, monotone depth

- "$\Omega(k\log^2m)$ for $m=\log n$ and $k=\log n/\log\log n$": **conf.** K-02,
  Theorem 8.6 (p. 12): $C(R^m_{f^{(k)}})\ge C(I^{(k)}_{l,\log n})=
  \Omega(k(\log\log n)^2)$, $l=c\log\log n$, $f$ monotone on $\log n$ variables from
  Theorem 8.4 (set covering, p. 12). With $m=\log n$ this is $\Omega(k\log^2m)$.
  Theorem 8.4 is cited by KRW (Razborov 1990; Karchmer's book), not checked.
- Per level "$\Omega(\log^2m)$": **conf.** as derived: K-02 Cor. 8.5 states
  $I^{(k)}_{l,n}\le_k(R^m_f)^{(k)}\le R^m_{f^{(k)}}$ with $k$ free; with the rank bound
  this gives $k\log\binom m l-k$ for every $k$ (scout's reading). Upper bounds on
  $D_m(f^{(k)})$: not recorded.
- One level (empty): scout's: $\log\binom ml-1=\Omega(\log^2m)$ by the same route.

### Row 11. The relation of Feder, Kushilevitz, Naor; direct sum

- "$O(\log n)$" and "two copies: $C(R)+O(1)$": **conf.** K-02 form H context, KRW p. 4,
  as cited by KRW (not checked against FKN): an example with $C(R\otimes R)=C(R)+O(1)$,
  $C(R)=O(\log n)$. This is $\otimes$ (Definition 3.1), not $\diamond$.
- Also on p. 4: for non-deterministic complexity the saving is at most an additive
  $O(\log n)$ (K-02).

### Row 12. Tree evaluation; space

- "space $O(\log n\cdot\log\log n)$ is enough": **conf.** Cook, Mertz, title and
  abstract of the author copy (read): "Our main result is to improve the space complexity
  of TreeEval to $O(\log n\cdot\log\log n)$." Also M-07 Sect. 2.4.
- "an additive cost per level was conjectured": **corr.** Two different conjectures are
  in print, neither in these words. (a) Cook, McKenzie, Wehr, Braverman, Santhanam
  p. A:2 (text layer): "We conjecture that $BT_d(h,k)$ does not lie in NL"; p. A:3: the
  Thrifty Hypothesis, "Thrifty BPs are optimal among $k$-way BPs solving $FT_d^h(k)$";
  p. A:3: pebbles needed grow as $\Theta(h)$. (b) Cook, Mertz Conjecture 6.1 (p. 16, as
  recorded in M-07): $\mathrm{depth}(g_1\circ g_2)\ge\mathrm{depth}(g_1)+\mathrm{depth}
  (g_2)-O(1)$ for every $g_1$ and a $2/3$ fraction of $g_2$: additive, in depth.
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
  outer is any non-constant monotone $f$; $n$ sufficiently large. dR-4 (ii) and dR-5 (ii)
  also have outer $U_m$, semi-monotone.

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
2025). Search (2) returned Ueno (read, row 6) and LLS (in K-05-PA).

| Added row | Bound | Source; status |
| --- | --- | --- |
| A. Every Boolean $h$ | $\mathrm{sumPI}(h^{\diamond k})=\mathrm{sumPI}(h)^k$ and $\mathrm{sumPI}^2\le L$, so $L(h^{\diamond k})\ge\mathrm{sumPI}(h)^{2k}$ and $D(h^{\diamond k})\ge2k\log\mathrm{sumPI}(h)$ (scout's combination); also $\mathrm{ADV}(h^{\diamond k})=\mathrm{ADV}(h)^k$ with $\mathrm{ADV}^2\le L$; upper $L(h^{\diamond k})\le L(h)^k$ | LLS Cor. 17 (p. 6), Thm 24 (p. 8), Prop. 37; HLS 2006 Thm 2 (p. 2, credited to Ambainis, LLS); HLS 2007 p. 10; all as recorded in `notes/k/K-05-prior-art.md` Sects. 2.6, 2.7 and the K-05 note Sect. 8.1 (sourced there). K-05 Sect. 8: at most $2\log m+O(1)$ per level |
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
3. "(... compare row dR-2 of sheet K-03b)." **Corrected** in one point. dR-2 (dR
   Thm 3.2, p. 33) reduces $mKW_f\circledast mKW_g$, in which the output entry must also
   satisfy $a_i>b_i$, to $mKW_f\diamond mKW_g$; it is not the direct sum. The paper says
   KRW "implicitly observed" it, and Remark 3.3 (p. 34): the reduction "works in the
   monotone setting but not in the non-monotone and the semi-monotone settings".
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

- "In rows 1 to 7 one level costs $O(\log m)$": confirmed for rows 1 to 3, 5 to 7 by
  Section 1; row 4 rests on Me's report.
- "Rows 8 and 11 are relations. Row 10 is monotone": confirmed.
- "for no function with $D(h)=\omega(\log m)$ is anything proved for $h\diamond h$ above
  the floor": not found as a statement in any sheet; the sheets give no counterexample
  among non-monotone functions (scout's reading).

## 6. Abstract against full text

- Ueno, abstract: the balanced recursive majority bounds improve the adversary bound;
  p. 694: only in the monotone case; "the non-monotone case, which we do not
  investigate in this paper".
- Cook, Mertz: only the abstract was read here; M-07 covers the full statements.

## 7. Not verified

- Wegener: Ch. 3 Theorem 4.1 (symmetric functions, depth) and its basis: not read; only
  the sentence of p. 247. Ch. 10 (cited by GMWW for row 1): not read.
- Ueno: Theorems 3.1, 5.1, 6.1 from the text layer only; Theorem 6.2 and pp. 685 to 686
  on page images. The 2012 journal version: not identified. The page range of the file
  (685 to 696) against the arXiv journal reference (433 to 444): not resolved.
- CMWBS: text layer only; journal identifier not resolved; pp. A:1 to A:3 only.
- Cook, Mertz: abstract only in this run.
- All statements taken from K-02, K-03a, K-03b, K-05, K-05-PA, K-10, M-07 as those
  sheets record them; I did not re-read their sources. K-10's audit status is not
  known to me.
- Every item marked "scout's": derived, unaudited. In particular (E1) to (E3), the
  depth readings of Wegener's (8.7), the values for $\oplus_3$, the FMT computation of
  row 4, the bound of row 9, the per-level readings of rows 10 and B, and all of
  Section 2.
- Sipser's and Pudlák's examples: reported by KRW without proof; their wording is K-11's.
