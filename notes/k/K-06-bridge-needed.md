# K-06. Bridge needed for $\mathsf{NC}^1$ against $\mathsf P$

Note for gate E2-1, 13 Dec 2026. Argued here: **derived**, not audited. Other
statements carry their status: **[proved]** = ruled proved after audit and
blind referee; **[sourced]** = read in the full text by an audited sheet; **[derived,
audited]** = argued in an audited note, not ruled. Places and rulings: Annex A. Part 6 is
the builder's proposal; the decision is the owner's.

**Conventions** (K-04 §§1.1, 1.2). $\log=\log_2$. $D(f)$: least depth of a circuit of
fan-in 2 over $\{\wedge,\vee\}$, literals and constants at the leaves, depth = gates on
the longest path; non-uniform. $L(f)$: least number of leaves of a De Morgan formula.
$(f\diamond g)(x)=f(g(x_1),\dots,g(x_a))$, outer function first; $h_1\diamond\dots\diamond
h_k$ is the complete $m$-ary tree of height $k$ with $h_i$ at level $i$, root at level 1.

## 1. The target and its exact reformulations

Target: $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$; $A\in\mathsf{NC}^1/\mathrm{poly}$
iff for some $c$ every slice $A\cap\{0,1\}^N$ has circuits of size $\le N^c$ and depth
$\le c\log N$ (K-04 §1.6).

- **(R1) Depth alone.** Counting NOT gates or allowing all binary gates changes nothing
  (K-04 Lemma 0) [proved], and depth $\le2c\log N+1$ leaves at most $2N^{2c}$ relevant
  gates (K-04 §1.6) [derived, audited]. So: some $A\in\mathsf P$ has $D(A_N)\ne O(\log N)$.
- **(R2) Formula size, one direction.** $L(f)\le2^{D(f)}$ for non-constant $f$ (K-05
  Lemma D) [proved], so a language of $\mathsf P$ without polynomial-size formulas gives
  the target (M-10 row LT4) [derived, audited]. The converse (balancing) is recorded only as three sources state
  it: **to be sourced**.
- **(R3) Padding.** For each $\varepsilon>0$: "for every $C$,
  $L(\mathrm{pad}_CA,N)\ge N^{1+\varepsilon}$ infinitely often" iff "$A$ has no
  polynomial-size formulas", where $\mathrm{pad}_CA=\{x0^{|x|^C-|x|}:x\in A\}$ (M-08
  Prop. P2) [derived, audited once]. An equivalence, not an amplification.

Seed N2's form through circuit evaluation needs a completeness that no audited file
records: **to be sourced**.

## 2. The step from code to extension

In $KW_f$ Alice holds $x\in f^{-1}(1)$, Bob $y\in f^{-1}(0)$, and they must name $i$ with
$x_i\ne y_i$. The audited files hold $D(f)=C(KW_f)$ only as Theorem 2.2 of Karchmer, Raz,
Wigderson 1995, cited there from Karchmer, Wigderson [sourced as a citation], with no
fan-in or negation convention stated. Seed N3's "a formula is a protocol with the same
tree" is not found there. **The source is owed by issue K-01**, the Lean statement by
L-21, L-22. One direction is proved since the ledger (§7). Parts 3 and 4 do not use this
step.

## 3. The forms of the missing lemma

### 3.1 Composition (ledger row LT1)

**Problem.** $T$: for $N\ge128$, $L=\lfloor\log N\rfloor$, $m=L-\lceil\log L\rceil$,
$k=\max\{j:m^j\le2^{L-1}\}$; the input holds $k$ truth tables of functions
$h_1,\dots,h_k$ on $m$ bits and $x\in\{0,1\}^{m^k}$, other bits ignored;
$T_N=(h_1\diamond\dots\diamond h_k)(x)$. $T\in\mathsf P$ [proved]; in logspace-uniform
$\mathsf{NC}^2$ [derived, sketch]. **Model:** $D$; lower bounds non-uniform, any size.

**Hypothesis $H'(t)$:** there is $m_0$ such that for all $m\ge m_0$ and $k\ge1$ some
$h_1,\dots,h_k$ on $m$ bits have $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$. ($H(t)$: one
$h$ at all levels.)

**Implication** (K-04 Thm 4, Prop. 5) [proved]. $H'(t)$ with $t(m)/\log m\to\infty$ gives
$D(T_N)/\log N\to\infty$, so $T\notin\mathsf{NC}^1/\mathrm{poly}$. Exactly: $t\ge C\log m$
gives $D(T_N)\ge C(\log N-\log\log N-2)$ for large $N$. **Ceiling:** if $t(m)\le C\log m$
for all $m$, no $T_{m,k}$ fitting in $N$ bits gets more than $C\log N$ this way.

**Oracle form** (K-05 Prop. E) [proved]. Let $D_{h,w}$ allow gates for $h$ and $\neg h$
at depth charge $w$. Then $\exists t\,[t/\log m\to\infty\wedge H(t)]$ iff for some
$\rho\to\infty$, for all large $m$, some $h$ on $m$ bits depending on all variables has
$D(h^{\diamond k})\ge\rho(m)\,D_{h,\lceil\log m\rceil}(h^{\diamond k})$ for all $k$: a hard
level cannot be had at the price of an AND of its fan-in. For $H'$: [derived, audited].

**Best proved, same problem and model** (M-10 Claim D1) [derived, audited]. (a) From
ruled statements, all tables parity: $D(T_N)\ge2k\log m>2\log N-2\log\log N-4$ for every
$N\ge128$: $2\log m$ per level. (b) $(3-o(1))\log N$ on the **Ta-1 reading** (that Tal's
$L(h\diamond\oplus_m)=\Theta(L(h)m^2)$ holds with one constant for all $h,m$). For other
functions the record is $(3-o(1))\log n$, printed as formula size for Andreev's function
(Håstad 1998; Tal) [sourced].

**Status: open** for every $t$ with $t(m)/\log m\to\infty$. **Gap:** per level $2\log m$
against $\omega(\log m)$; in total $(2-o(1))\log N$ against $\omega(\log N)$.

**Per level** (K-05) [proved]: $D(h\diamond g)\ge\max(D(h),D(g))$ for non-constant $h,g$
on $m$ bits, and $D(h\diamond g)\ge D(h)$ for every non-constant $g$. The floor
$D(h^{\diamond k})\ge k\log m$ when $h$ depends on all variables [derived, audited].

**Locality** (K-05 Lemmas O1, M, Cor. M) [proved]. A tree of $h$-gates has
$D_{h,\lceil\log m\rceil}(h^{\diamond k})<(1+\frac1{\log m})\log N$: the threshold is met
with oracle gates of fan-in $\le\log N$. So a depth bound valid with gates for one
function of fan-in $\le\lfloor\log n\rfloor$ charged $c\log\log n$ certifies $H(t)$ only if
$t(m)\le c(1+\log m)$. Stated for $H$, not $H'$; silent on $D(T_N)$.

**In print** (row LT2) [sourced]: other composition hypotheses with a printed step to a
separation (Karchmer, Raz, Wigderson; Meir 2020; Gavinsky and others; Koroth, Meir; Meir
2025; de Rezende and others; Mihajlin, Smal; Cook, Mertz). All open. Seeds N7, N8:
corrected and made exact by K-04, K-05.

### 3.2 Circuit evaluation (row LO8)

Lipton, Williams 2013, Thm 1.1 [sourced]: CircEval (a gate list and an input, size $n$)
is in $\mathrm{SIZEDEPTH}[n^k,n^{1-\delta}]$ for some $k,\delta>0$ iff for every
$\varepsilon>0$ it is in $\mathrm{SIZEDEPTH}[n^{1+\varepsilon},n^{1-\delta'}]$ for some
$\delta'>0$. **Basis, fan-in and size measure not stated in the source**; non-uniform.
Printed threshold (Cor. 3.2): no circuits of size $n^{1.1}$, depth $n^{1-\delta}$ for
every $\delta$ gives $\mathsf{NC}\ne\mathsf P$ (uniformity not stated); the step to
$\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$ is marked not audited in the sheet.
**Best proved:** none reported. **Gap:** none can be stated. Seed N12: its form S-L is not
printed; seed N20's "$3.1n-o(n)$" is in no permitted sheet.

### 3.3 Constant depth (row LT3)

M-08 Cor. B2 [derived, audited once]: for any family $f$, if for every $d\ge2$,
$s_d(f_n)\ge\exp(n^{\varepsilon_d})$ for infinitely many $n$, and $\sup_dd\varepsilon_d
=\infty$, then $f\notin\mathsf{NC}^1/\mathrm{poly}$; $s_d$ counts the gates of unbounded
fan-in $\wedge,\vee$ circuits of depth $\le d$, negations at the leaves, non-uniform.
**Best proved:** parity, Håstad 1986 [sourced]: every $\varepsilon_d<1/(d-1)$, and
$1/(d-1)$ fails; in $\mathsf P$, **unrefereed** preprints of 2026: $\varepsilon_d=1/(d-1)$.
**Gap:** $\sup(d-1)\varepsilon_d=\infty$ against $\le1$. Bounded supremum $M$: only
$D\ge(M'-o(1))\log n$, $M'<M$; below 1, nothing (parity). A simulation, not an
amplification. Seed N15: corrected in its exponent.

### 3.4 Further forms in the ledger

**Size at logarithmic depth** (row LT5; Allender, Koucký 2010, Thm 4.5) [sourced]: a bound
$\Omega(n^{1+\varepsilon})$ (wires) for $\mathsf{NC}^1$ circuits on the product of $n$
Boolean $2^{\sqrt{\log n}}$-dimensional matrices gives $\mathsf{NL}\not\subseteq
\mathsf{NC}^1$, hence the target [derived, audited]. No bound for the problem is stated;
its self-reduction is an oracle circuit below the threshold. This corrects seed N16.
**Padding** (row LT4): (R3).

## 4. The atom

K-05 §7 [derived, audited], with $h,g$ independent uniform functions on $m$ bits:
$$\mathrm{Atom}(t):\ \exists m_0\,\forall m\ge m_0:\ \Pr_{h,g}\big[D(h\diamond g)\ge D(g)+t(m)\big]\ge\tfrac12.$$
**Proved:** $\max(D(h),D(g))\le D(h\diamond g)\le D(h)+D(g)$ for non-constant $h,g$; a
uniform $h$ has $D(h)>m-1-\log(1+\log(2m+2))$ with probability $>1-2^{-2^{m-1}}$
[proved]. Atom(0) holds [derived, audited]. **Open:** Atom$(t)$ for any $t\ge1$. The
printed one-random-level hypotheses (Koroth, Meir; Gavinsky and others) each imply the
two-random-level case for their measure (a reading in K-05). Whether it implies $H'(t)$: **not argued**. A test case, not a
reformulation.

**What proved methods give.** The cubic bound charges one outer level and takes the inner
cost from parity, whose iterates are parity: no gain for a second hard level [derived, on
the Ta-1 reading]. The adversary measures sumPI and ADV give at most $2\log m$ per level
[derived, audited]. **The method limit** (Cor. M) works through $k\ge m/\log m$; at $k=2$
a gate of fan-in $m$ exceeds $\lfloor\log m^2\rfloor$ once $m>4$, so it does not reach
the atom itself (derived here). Seed N9: corrected; one sentence refuted (K-05 §6).

## 5. What is in print; what is ours

**In print**, read depths as the sheets give them: Karchmer, Raz, Wigderson; Meir 2020;
Lipton, Williams; Razborov, Rudich: full text. Allender, Koucký: statements in full. The
other composition papers, Håstad 1986 and 1998, Tal, Chen and others 2022: sections.

**Ours.** "No source found after a search under" the terms of the audited prior-art
notes (K-04-prior-art: R1, Q1 to Q15; K-05-prior-art: S1 to S10, T1 to T11; M-08), with
the sources they set beside each statement:

| Statement | Search terms | Set beside it |
| --- | --- | --- |
| $T_{m,k}$ with $k$ tables (K-04) | R1 2, 3; Q1–3, Q8, Q9 | KRW Thm 5.2; Cook, Mertz L. 6.3 |
| $H(t)$ as hypothesis | R1 1, 3, 4; Q4–6, Q10 | KRW Thm 5.1; Meir 2020 App. A |
| Thm 4 | no such sentence: same order printed | Meir 2020 Prop. 2.9 |
| Prop. 5, the ceiling | R1 4; Q10–12 | Edmonds and others p. 2 |
| Def. R: robust depth bounds | S1–5; T2–4, T8, T9; Q13–15 | Chen and others Def. 11 |
| Atom$(t)$, $t\ge1$ | S7, S9; T5, T10; K-03 sources | Koroth, Meir p. 48:5 |
| M-08 Cor. B2, P2 | M-08 §§3, 6 | Goldreich, Wigderson (unrefereed); Chen, Jin, Williams |

**Natural proofs** (R-02 [sourced]; open at the end): a natural proof of
$\mathsf P\ne\mathsf{NC}^1$ would break a generator from $\mathsf{NC}^1$ that Razborov,
Rudich call plausible; for the composition route three sources say it "does not seem"
natural. **Relativization:** recorded for no form.

## 6. Recommendation (the builder's proposal)

**Proposed working target:** $H'(t)$ for some $t$ with $t(m)/\log m\to\infty$, with the
oracle form as its equivalent and Atom(1) as its test case. Weakest exact version: for
$m=m(N)$, $k=k(N)$ of §3.1, some $h_1,\dots,h_k$ with $D(h_1\diamond\dots\diamond
h_k)/\log N\to\infty$; it gives the target by K-04 Lemma 2 [proved] (derived here).

| Test | Composition | Circ. eval. | Const. depth | Log depth | Padding |
| --- | --- | --- | --- | --- | --- |
| implication | proved | printed, NC | audited once | printed, NL | audited once |
| best bound | $2\log m$/level | none | parity only | none | equivalence |
| 2 natural proofs | "does not seem" | – | natural | – | – |
| 4 cost sensitivity | ceiling exact | graded | graded | graded | none |
| 5 locality | witness, limit proved | by inspection | – | oracle circuit | – |
| 6 composition | yes | no | no | no | no |

Tests 1 (oracle) and 3 (unique witness): recorded for no form. **Why not the others:**
circuit evaluation has no fixed model and no bound; constant depth needs exponents beyond
Håstad's and its proved bounds are natural; log depth has no bound to measure; padding
is an equivalence. **For it:** the only form with a proved implication, all parameters, a measured gap and a proved locality answer.

**Against it, as a critic would say.**
1. *The 1995 program restated.* The step from per-level gain to separation is in print
   (Meir 2020; KRW). Proved composition theorems in the sheets put an arbitrary outer
   function over special inner ones (parity, the multiplexer); none has two hard levels.
2. *Constant factors are worthless.* By the ceiling they give $\Theta(\log N)$; the proved
   $2\log m$ is the floor's order, and nothing recorded beats it with three hard levels.
3. *Composition is not additive.* In print without proof (Pudlák, in KRW p. 196): for
   $f=g=T_2^n$, $C(KW_{f\diamond g})\le C(KW_f)+C(KW_g)-\log\log n$. Since the ledger a
   $\log\log n$ term is proved to be paid once for $k$ levels (§7).
4. *Locality.* No depth bound in this model that survives log-fan-in gates is recorded;
   natural proofs and relativization are open for this form.
5. *The test case may not count;* and $H'$ asks for all $k$, the route for one.

## 7. Since the ledger (13 Dec)

- **K-12** [proved]: for $T_2^n$ (1 iff at least two of $n$ bits are 1), $n=2^b$:
  $D((T_2^n)^{\diamond k})\le kb+6k+\lceil\log b\rceil+1$, already for monotone formulas.
  The $\lceil\log b\rceil+1$ is paid once for all levels: a worked case of a cost paid
  once. Per level: the floor plus 6, so no $H(t)$ with $t>\log n+6$ from this kernel
  (derived here; lower bounds: K-13). Also proved: a $KW_f$ protocol of cost $c$ gives a
  formula of depth $\le c$.
- **K-18** [sourced]: small kernels under self-composition; for a hardest kernel the
  per-level cost is not determined.
- **K-11** [audited; open at the end]: for the $k$-level protocol and the $\log\log n$
  term paid once, no source found after a search under its record (Q1–9, R1–7, L1,
  A1–12); set beside it: KRW p. 196; Feder and others §3 (a direct sum).

## Annex A. Statements, files, status (outside the four pages)

| § | Statement | File, place | Status |
| --- | --- | --- | --- |
| 1 | Conventions of $D$; Lemma 0 | K-04 §1.1, l. 46 | proved (`ledger/2026-12-09-K-04-chair-2.md`) |
| 1 | Depth implies size; class definition | K-04 §1.6 | derived, audited with K-04 (not a numbered statement) |
| 1 | $L\le2^D$ (Lemma D) | K-05 l. 568 | proved (`ledger/2026-12-09-K-05-chair-2.md`) |
| 1 | Formulas give the target, one line | M-10 LT4 col. 1 | derived, audited (minor n5 of `2026-12-13-M-10-auditor-2.md`: the ledger's summary lists it as proved; carried here as derived) |
| 1 | Balancing (equality) as stated by three sources | M-10 LT4; M-04 9.1, 9.2; R-02 §5; M-07 2.5 | recorded as the papers state it; Atserias, Müller unrefereed; proof to be sourced |
| 1 | Padding equivalence P2 | M-08 §5 | derived, audited once, no ruling |
| 1 | Completeness of circuit evaluation for $\mathsf P$ | none | to be sourced |
| 2 | $d(f)=C(R_f)$, KRW Thm 2.2, cited | K-02 §1.3, §6 | sourced as a citation; author copy of the journal |
| 3.1 | $T$, P2, $T\in\mathsf P$, Lemma 2, Thm 4, Prop. 5, Lemma 6a, Lemma 7 | K-04 §§1.3 to 9 | proved |
| 3.1 | $T$ in logspace-uniform $\mathsf{NC}^2$ (Lemma 1U) | K-04 §2 | derived, sketch |
| 3.1 | Prop. E; Lemmas O0 to O4, M, Cor. M; Lemmas T, T$'$, T2, P, C (upper), Cor. C (c) | K-05 §§1 to 7 | proved |
| 3.1 | Remark 1 ($H'$ version of Prop. E) | K-05 §3 | derived, audited |
| 3.1 | Claim D1 (a); (b) on the Ta-1 reading | M-10 §2.0 | derived, audited; computed (`checks/M-10_tn_bounds.py`); its "Computed" comparison of (a) and (b) is not carried (minor n2) |
| 3.1 | Lemma C lower bound, Cor. C (a), (b); Lemma A | K-05 §§5.3, 8 | derived (on the Ta-1 reading; one definition unsourced) |
| 3.1 | Record $(3-o(1))\log n$; Håstad Thm 8.1, Tal Thm 7.2, Lemma 7.1 | K-03a 5.1, rows Hå-1, Ta-1, Ta-2; K-03b row "dR p. 3; Me p. 3; Wu p. 3" | sourced (sections; K-03a read-depth list); the depth form "as the papers report" |
| 3.1 | Printed composition hypotheses | M-10 LT2; M-07 Table A; K-04-prior-art | sourced; steps marked in M-07 derived, audited. Minor n6 (A11, "on $m$ bits"): the two-level gap of A11 is not used here |
| 3.2 | Lipton, Williams Thm 1.1, Cor. 3.2 | M-03 §§1 to 7 (V2); M-10 LO8 | sourced; S-L and the step to $\mathsf{NC}/\mathrm{poly}$ derived in the sheet, not audited there |
| 3.3 | Cor. B1, B2, Prop. B3, Remarks B4, B5 | M-08 §3 | derived, audited once, no ruling |
| 3.3 | Håstad 1986 Thm 1; 2026 preprints | M-08-prior-art §4.1; M-08 §4 | sourced ("sections"); preprints unrefereed |
| 3.4 | Allender, Koucký Thms 4.5 to 4.7, Prop. 3.10 | M-07 §§2.1, 2.1a, 5; M-01 §3 | sourced; step to $\mathsf P$ derived, audited |
| 4 | Atom$(t)$; Atom(0); two-level display; "why both levels random"; the N9 verdicts | K-05 §§6, 7 | derived, audited; the display kept at derived by the K-05 ruling |
| 4 | Cor. M does not reach $k=2$ | K-05 §4.1 case (ii), here | derived here |
| 5 | Search terms and nearest sources | K-04 §11 (from K-04-prior-art §4); K-05 §§4.2, 6, 7 (K-05-prior-art §0); M-08 §§2, 3, 6 | audited notes; the searches are records, not surveys |
| 5 | Natural proofs | R-02 §§4 to 7; M-10 LT1 col. 9 | sourced; items 6, 7 open at the end |
| 6 | All | here | builder's proposal |
| 7 | Thm 27, Thm 6.1, Lemma 2.1 | K-12 §§2, 5, 6 | proved (`ledger/2026-12-13-K-12-chair-1.md`); KW source owed by K-01 |
| 7 | Small kernels; Pudlák's example | K-18 rows 1, 5, 6, 8, 9; K-02 §6; K-11 §3 | sourced (KRW p. 196 on a page image; no proof in KRW); the derivations are marked in K-18 |
| 7 | Search record for the kernel | K-11 §§4.1, 4.2 | audited; open at the end |

## Annex B. Not verified

- No source was opened. Every statement about a paper is taken from an audited sheet or
  a ruled note, with its marks.
- The one-line steps marked "derived here": Cor. M does not reach $k=2$ ($m>\lfloor
  2\log m\rfloor$ for $m\ge5$); the restriction form of §6 (K-04 Lemma 2, then the
  contradiction step of the proof of Theorem 4); "no $t$ above $\log n+6$" for threshold 2
  in §7 (divide Theorem 27 by $k$ and let $k\to\infty$). Not audited.
- The criteria table of §6 is my reading of the six tests; tests 1 to 4 are taken from
  the root charter, read for their definitions only. "Not applicable" for test 3 is my
  reading: the target problems have no witness structure.
- The read depths of §5 are summarized from the sheets' own tables.
- Page count: the body (parts 1 to 7) typesets to four pages in the layout of
  `checks/K-06_pagecount.py` (article, 11pt, A4, 2.5 cm margins, tables small); log
  `checks/K-06_pagecount.log`. Another layout may differ.
