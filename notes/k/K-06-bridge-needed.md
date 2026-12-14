# K-06. Bridge needed for $\mathsf{NC}^1$ against $\mathsf P$

Note for gate E2-1, 13 Dec 2026, revised after its first audit. Argued here: **derived**,
not audited. Other statements carry their status: **[proved]** = ruled proved after audit
and blind referee; **[sourced]** = read in the full text by an audited sheet; **[derived,
audited]** = argued in an audited note, not ruled. Places, rulings, versions: Annex A.
"Seed N$i$": a claim of the analysis session, listed in `e2/STATE.md`, given here as the
audited files left it. "Row LT$i$": a row of the audited threshold ledger M-10. Part 6 is
the builder's proposal; the decision is the owner's.

**Conventions** (K-04 §§1.1, 1.2). $\log=\log_2$. $D(f)$: least depth of a circuit of
fan-in 2 over $\{\wedge,\vee\}$, literals and constants at the leaves, depth = gates on
the longest path; non-uniform. $L(f)$: least number of leaves of a De Morgan formula.
$(f\diamond g)(x)=f(g(x_1),\dots,g(x_a))$, outer function first; $h_1\diamond\dots\diamond
h_k$ is the complete $m$-ary tree of height $k$ with $h_i$ at level $i$, root at level 1;
$h^{\diamond k}$ has $h$ at every level. $\oplus_m$: parity of $m$ bits.

## 1. The target and its exact reformulations

Target: $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$; $A\in\mathsf{NC}^1/\mathrm{poly}$
iff for some $c$ every slice $A\cap\{0,1\}^N$ has circuits of size $\le N^c$ and depth
$\le c\log N$ (K-04 §1.6).

- **(R1) Depth alone.** Counting NOT gates changes $D$ by at most 1, allowing all binary
  gates by a factor at most 2 (K-04 Lemma 0) [proved]: the class does not change. Depth
  $\le2c\log N+1$ leaves at most $2N^{2c}$ relevant gates (K-04 §1.6) [derived, audited].
  So: some $A\in\mathsf P$ has $D(A_N)\ne O(\log N)$.
- **(R2) Formula size, one direction.** $L(f)\le2^{D(f)}$ for non-constant $f$ (K-05
  Lemma D) [proved], so a language of $\mathsf P$ without polynomial-size formulas gives
  the target (row LT4) [derived, audited]. The converse (balancing) is recorded only as
  three sources state it: **to be sourced**.
- **(R3) Padding.** For each $\varepsilon>0$: "for every $C$,
  $L(\mathrm{pad}_CA,N)\ge N^{1+\varepsilon}$ infinitely often" iff "$A$ has no
  polynomial-size formulas", where $\mathrm{pad}_CA=\{x0^{|x|^C-|x|}:x\in A\}$ (M-08
  Prop. P2) [derived, audited once]. An equivalence, not an amplification.

Seed N2's form through circuit evaluation needs a completeness that no audited file
records: **to be sourced**.

## 2. The step from code to extension

In $KW_f$ Alice holds $x\in f^{-1}(1)$, Bob $y\in f^{-1}(0)$; they must name $i$ with
$x_i\ne y_i$. $C(\cdot)$: deterministic communication complexity. The audited files hold
$D(f)=C(KW_f)$ only as Theorem 2.2 of Karchmer, Raz, Wigderson 1995, cited there from
Karchmer, Wigderson [sourced as a citation], with no fan-in or negation convention
stated. Seed N3's "a formula is a protocol with the same tree" is not found there. **The
source is owed by issue K-01.** One direction is proved since the ledger (§7). Parts 3
and 4 do not use this step.

## 3. The forms of the missing lemma

### 3.1 Composition (row LT1)

**Problem.** $T$: for $N\ge128$, $L=\lfloor\log N\rfloor$, $m=m_2(N)=L-\lceil\log
L\rceil$, $k=k_2(N)=\max\{j:m^j\le2^{L-1}\}$ (K-04 Lemma P2); the input holds $k$ truth
tables of $h_1,\dots,h_k$ on $m$ bits and $x\in\{0,1\}^{m^k}$, other bits ignored;
$T_N=(h_1\diamond\dots\diamond h_k)(x)$. $T_{m,k}$: the same on $n(m,k)=k2^m+m^k$ bits.
$T\in\mathsf P$ [proved]; in logspace-uniform $\mathsf{NC}^2$ [derived, sketch].
**Model:** $D$; lower bounds non-uniform, any size.

**Hypothesis $H'(t)$:** there is $m_0$ such that for all $m\ge m_0$ and $k\ge1$ some
$h_1,\dots,h_k$ on $m$ bits have $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$.
**$H(t)$:** one $h$ per $m$ at all levels. $H(t)$ implies $H'(t)$ (K-04 §1.5).

**Implication** (K-04 Thm 4, Prop. 5) [proved]. $H'(t)$ with $t(m)/\log m\to\infty$ gives
$D(T_N)/\log N\to\infty$, so $T\notin\mathsf{NC}^1/\mathrm{poly}$. Exactly: $t\ge C\log m$
gives $D(T_N)\ge C(\log N-\log\log N-2)$ for large $N$. **Ceiling:** if $t(m)\le C\log m$
for all $m$, no $T_{m,k}$ fitting in $N$ bits gets more than $C\log N$ this way.

**Oracle form.** Let $D_{h,w}$ allow gates for $h$ and $\neg h$ at depth charge $w$. For
$H$ (K-05 Prop. E) [proved]: $\exists t\,[t/\log m\to\infty\wedge H(t)]$ iff for some
$\rho\to\infty$, for all large $m$, some $h$ on $m$ bits depending on all variables has
$D(h^{\diamond k})\ge\rho(m)\,D_{h,\lceil\log m\rceil}(h^{\diamond k})$ for all $k$: a hard
level cannot be had at the price of an AND of its fan-in. For $H'$, with gates for the $k$
functions (K-05 Remark 1): [derived, audited], not ruled.

**Best proved, same problem and model** (M-10 Claim D1) [derived, audited]. (a) From
ruled statements, all tables parity: $D(T_N)\ge2k\log m>2\log N-2\log\log N-4$ for every
$N\ge128$: $2\log m$ per level. (b) $(3-o(1))\log N$ on the **Ta-1 reading** (that Tal's
$L(h\diamond\oplus_m)=\Theta(L(h)m^2)$ holds with one constant for all $h,m$). For other
functions the record is $(3-o(1))\log n$, printed as formula size for Andreev's function
(Håstad 1998; Tal) [sourced].

**Status: open** for every $t$ with $t(m)/\log m\to\infty$; open also: a per-level gain
$\omega(\log m)$ with $k\ge3$ hard non-parity levels (M-10 §2.8). **Gap:** per level
$2\log m$ against $\omega(\log m)$; in total $(2-o(1))\log N$ against $\omega(\log N)$.

**Per level** (K-05) [proved]: $D(h\diamond g)\ge\max(D(h),D(g))$ for non-constant $h,g$
on $m$ bits; $D(h\diamond g)\ge D(h)$ for every non-constant $g$. The floor
$D(h^{\diamond k})\ge k\log m$ when $h$ depends on all variables [derived, audited].

**Locality, for $H$ only** (K-05 Lemmas O1, O3, M, Cor. M) [proved]. Under P2 a tree of
$h$-gates gives $D_{h,\lceil\log m\rceil}(h^{\diamond k})<(1+\frac1{\log m})\log N$
(O3 (b) with O1): the threshold is met with oracle gates of fan-in $\le\log N$. Call a
bound $\mu\le D$ *robust* if from some $n_1$ on, for every $f$ on $n$ bits and every $h$
on $m\le\lfloor\log n\rfloor$ bits, $\mu(f)$ is at most the depth of $f$ with gates for
$h$ (one function per circuit) charged $c\log\log n$ (Def. R). If a robust $\mu$
certifies $H(t)$ (for every $m\ge m_0$ some $h$ has $\mu(h^{\diamond k})\ge k\,t(m)$ for
all $k$), then $t(m)\le c(1+\log m)$ for every $m\ge\max(m_0,2,\log n_1)$. Silent on
$D(T_N)$. **For $H'$** the tree needs gates for $k$ functions and Def. R allows one: the
witness is derived, audited (Remark 1); whether Cor. M extends is **not recorded**
(K-05 §4.1; M-10 LT1 col. 8). **Robust bounds** (K-05 §4.2): of the bounds the sheets
record, none is a depth bound in this model stated to survive such gates (search: §5);
two robust ones are immediate, $\log r(f)$ ($r$ = number of relevant variables; when
$c\ge1$) and $\mu^*$ of Lemma R0, neither a method from a source.

**In print** (row LT2) [sourced]: other composition hypotheses with a printed step to a
separation (Karchmer, Raz, Wigderson; Meir 2020; Gavinsky and others; Koroth, Meir; Meir
2025; de Rezende and others; Mihajlin, Smal; Cook, Mertz). All open. **Pudlák's
example**, printed without proof (KRW p. 196) [sourced]: for $f=g=T_2^n$ (1 iff at least
two of $n$ bits are 1), $C(KW_{f\diamond g})\le C(KW_f)+C(KW_g)-\log\log n$. Seeds N7, N8:
corrected and made exact by K-04, K-05.

### 3.2 Circuit evaluation (ledger row LO8)

Lipton, Williams 2013, Thm 1.1 [sourced]: CircEval (a gate list and an input, size $n$)
is in $\mathrm{SIZEDEPTH}[n^k,n^{1-\delta}]$ (circuits of size $n^k$, depth
$n^{1-\delta}$) for some $k,\delta>0$ iff for every $\varepsilon>0$ it is in
$\mathrm{SIZEDEPTH}[n^{1+\varepsilon},n^{1-\delta'}]$ for some $\delta'>0$. **Basis,
fan-in and size measure not stated in the source**; non-uniform. Printed threshold (Cor.
3.2, no proof printed): no circuits of size $n^{1.1}$, depth $n^{1-\delta}$ for every
$\delta$ gives $\mathsf{NC}\ne\mathsf P$ (uniformity not stated); the step to $\mathsf
P\not\subseteq\mathsf{NC}/\mathrm{poly}$ is marked not audited in the sheet. **Best
proved:** none reported. **Gap:** none can be stated. **Local witness** (Chen and others,
Prop. 64, "by inspection") [sourced]: for every $\delta>0$, fan-in-2 circuits of size
$n\,\mathrm{poly}(\log n)$ with at most $n\,\mathrm{poly}(\log n)$ oracle gates of
fan-in $n^\delta$ and adaptivity $n^{1-\delta}$; depth not stated; oracle gates not
charged. Seed N12: Thm 1.1 confirmed, its form S-L
not printed; seed N20's "$3.1n-o(n)$" is in no permitted sheet.

### 3.3 Constant depth (row LT3)

M-08 Cor. B2 [derived, audited once]: for any family $f$, if for every $d\ge2$,
$s_d(f_n)\ge\exp(n^{\varepsilon_d})$ for infinitely many $n$, and $\sup_dd\varepsilon_d
=\infty$, then $f\notin\mathsf{NC}^1/\mathrm{poly}$; $s_d$ counts the gates of unbounded
fan-in $\wedge,\vee$ circuits of depth $\le d$, negations at the leaves, non-uniform.
**Best proved:** parity, Håstad 1986 Thm 1 [sourced]; in this form every
$\varepsilon_d<1/(d-1)$, and $1/(d-1)$ fails for parity (M-08 §4) [derived, audited
once]. For functions in $\mathsf P$, **unrefereed** preprints of 2026 (the later merges
the earlier): $2^{\Omega((n\log n)^{1/(d-1)})}$ for every fixed $d\ge3$, the constant
possibly depending on $d$: $\varepsilon_d=1/(d-1)$. **Gap:** $\sup(d-1)\varepsilon_d
=\infty$ against $\le1$. If $\sup(d-1)\varepsilon_d=M<\infty$ and the bound holds for all
$n\ge n_1$ at the depth used: only $(M'-o(1))\log n$, $M'<M$, in depth over all binary
gates (Prop. B3); below 1, nothing (parity). A simulation, not an amplification.
**Natural proofs** (M-10 LT3 col. 9, as R-02 records) [sourced]: sources place parity
$\notin\mathsf{AC}^0$ and the random-restriction bounds in the natural-proofs framework;
for the 2026 preprints and the threshold, not recorded. Seed N15: corrected in its
exponent.

### 3.4 Further forms in the ledger

**Size at logarithmic depth** (rows LT5 to LT7; Allender, Koucký 2010) [sourced]. Model:
fan-in-2 AND, OR, NOT, size = wires, depth $O(\log n)$, non-uniform. **LT5** (Thm 4.5): a
bound $\Omega(n^{1+\varepsilon})$ for the product of $n$ Boolean
$2^{\sqrt{\log n}}$-dimensional matrices gives $\mathsf{NL}\not\subseteq\mathsf{NC}^1$,
hence the target [derived, audited]. No bound for the problem is stated. Its
self-reduction (Prop. 3.10) is an oracle circuit of depth $O(1/\varepsilon)$ and size
$O(N)$, $N=n^{1+o(1)}$ the input length, with oracle fan-in $n^{\varepsilon+o(1)}$; an
oracle gate counts depth 1, wires into it count: below the threshold [derived, audited]. The paper's caveat: it "does not seem to translate into a
useful statement about *formula* size". This corrects seed N16. **LT6, LT7** (Thms 4.6,
4.7), for products of $n$ matrices with $n$-bit entries, $c$ a universal constant
(estimated $<10$): size $\omega(n^{2c+4})$ at dimension $2^{\sqrt{\log n}}$ gives
$\#\mathsf L\not\subseteq\mathsf{NC}^1$; no circuits of size $O(n^{2c+3})$ at dimension
3 is equivalent to $\mathsf{GapNC}^1\not\subseteq\mathsf{NC}^1$; each gives the target
[derived, audited]. No bound stated. For LT7 the source reports the conjecture
$\mathsf{GapNC}^1=\mathsf{NC}^1$, under which the threshold is false (a step of the sheet
M-07, not of the source). **Padding** (row LT4): (R3).

## 4. The atom

K-05 §7 [derived, audited], with $h,g$ independent uniform functions on $m$ bits:
$$\mathrm{Atom}(t):\ \exists m_0\,\forall m\ge m_0:\ \Pr_{h,g}\big[D(h\diamond g)\ge D(g)+t(m)\big]\ge\tfrac12.$$
**Proved:** $\max(D(h),D(g))\le D(h\diamond g)\le D(h)+D(g)$ for non-constant $h,g$; a
uniform $h$ has $D(h)>m-1-\log(1+\log(2m+2))$ with probability $>1-2^{-2^{m-1}}$.
Atom(0) holds [derived, audited]. **Open:** Atom$(t)$ for any $t\ge1$. The existential
two-level form is trivial: $h$ hard and $g$ a hard function of $m/2$ of its variables give
$D(h\diamond g)-D(g)\ge\frac m2-O(\log m)$ [derived, audited]; so both levels are random. The printed one-random-level hypotheses (Koroth, Meir;
Gavinsky and others) each imply the two-random-level case for their measure (a reading in
K-05). Whether Atom$(t)$ implies or is implied by $H(t)$ or $H'(t)$: **not argued**. A
test case, not a reformulation.

**What methods give.** The cubic bound charges one outer level and takes the inner cost
from parity, whose iterates are parity: no gain for a second hard level [derived, on the
Ta-1 reading]. Two adversary measures (sumPI, ADV) give at most $2\log m$ per level
[derived, audited; one definition that no sheet records]. Recorded in the sheets [sourced]:
formula-size composition bounds with a general inner function (Filmus, Meir, Tal; also
outer or inner AND, OR) and with inner majority (Gál, Tal, Trejo Nuñez); communication
bounds for an outer universal relation or XOR over a random inner function (Wu; Chukhin
and others). None has two random functions, and K-05 derives no depth gain from any
(§§6, 7). **The method limit** (Cor. M) works through $k\ge m/\log m$; at $k=2$ a gate of
fan-in $m$ exceeds $\lfloor\log m^2\rfloor$ once $m>4$, so it does not reach the atom
(derived here). Seed N9: corrected; one sentence refuted (K-05 §6).

## 5. What is in print; what is ours

**In print**, read depths and versions as the sheets give them: Karchmer, Raz, Wigderson
(author copy of the journal text), Meir 2020 (ECCC rev. 2), Lipton, Williams (V2),
Razborov, Rudich (author copy of the journal text): full text. Allender, Koucký (J-a; the
journal on page images): statements in full. The other composition papers, Håstad 1986
and 1998, Tal, Chen and others 2022 (journal, version of record): sections.

**Ours.** "No source found after a search under" the terms of the audited prior-art notes
(K-04-prior-art: R1, Q1 to Q15; K-05-prior-art: S1 to S10, T1 to T11; M-08), with some of
the passages they set beside each statement (all: K-04 §11; K-05 §§4.2, 6, 7; M-08 §6):

| Statement | Search terms | Set beside it |
| --- | --- | --- |
| $T_{m,k}$ with $k$ tables (K-04) | R1 2, 3; Q1–3, Q8, Q9 | KRW Thm 5.2; Cook, Mertz L. 6.3; EIRS p. 2; Mihajlin, Smal p. 38:5; Meir 2020 Def. A.1 |
| $H(t)$ as hypothesis | R1 1, 3, 4; Q4–6, Q10 | KRW Thm 5.1; Meir 2020 App. A |
| Thm 4 | no such sentence: same order printed | Meir 2020 Prop. 2.9 |
| Prop. 5, the ceiling | R1 4; Q10–12 | Edmonds and others p. 2 |
| Def. R: robust depth bounds | S1–5; T2–4, T8, T9; Q13–15 | Chen and others Def. 11 |
| Atom$(t)$, $t\ge1$ | S7, S9; T5, T10; K-03 sources | Koroth, Meir p. 48:5 |
| M-08: the seeds' wording only; B2, P2 as stated: no search | the queries of M-08 §6 | Goldreich, Wigderson (unrefereed, versions disagree); Chen, Jin, Williams |

**Natural proofs** (R-02 [sourced]; open at the end): a natural proof of
$\mathsf P\ne\mathsf{NC}^1$ would break a generator from $\mathsf{NC}^1$ that Razborov,
Rudich call plausible; for the composition route three sources say it "does not seem" to
fall into, or to break, that framework. **Not recorded** in the ledger (M-10 cols. 8 to
10): relativization, for every form; a local witness, for constant depth, padding, LT6,
LT7; natural proofs, for circuit evaluation, padding, LT5 to LT7.

## 6. Recommendation (the builder's proposal)

**Proposed working target:** $H'(t)$ for some $t$ with $t(m)/\log m\to\infty$, with
Atom(1) as its test case. Its oracle form is derived, audited; its locality limit is not
recorded. Both are proved for the stronger $H(t)$, which implies it. A version for the
pairs of P2 only: some $h_1,\dots,h_{k_2(N)}$ on $m_2(N)$ bits with
$\limsup_ND(h_1\diamond\dots\diamond h_k)/\log N=\infty$; it gives the target by K-04
Lemma 2 and the last step of the proof of Thm 4 [proved steps; derived here].

Table: my reading of tests 2, 4, 6; tests 1 (oracle) and 3 (unique witness): recorded for
no form.

| Test | Composition | Circ. eval. | Const. depth | Log depth | Padding |
| --- | --- | --- | --- | --- | --- |
| implication | proved | printed, NC | audited once | printed; to $\mathsf P$ audited | audited once |
| best bound | $2\log m$/level | none | parity; $\mathsf P$ unrefereed | none | equivalence |
| 2 natural proofs | "does not seem"; open | not recorded | parity: natural | not recorded | not recorded |
| 4 cost sensitivity | ceiling exact | graded | graded | graded | none |
| 5 locality | $H$: witness, limit proved; $H'$: witness audited, limit not recorded | witness, fan-in $n^\delta$ | not recorded | LT5: oracle circuit | not recorded |
| 6 composition | yes | no | no | no | no |

**Why not the others:** circuit evaluation has no fixed model, no bound, and a local
witness at fan-in $n^\delta$; constant depth needs $\sup(d-1)\varepsilon_d=\infty$ against
$\le1$, and its refereed bound is placed among natural proofs; log depth has no bound to
measure, a self-reduction below the threshold (LT5), and for LT7 a printed conjecture
that makes the threshold false; padding is an equivalence. **For it:** an implication
proved with all parameters and its exact ceiling; a best bound in the same problem and
model and a measured gap; an exact test case; for $H$, the locality test answered by
proved statements.

**Against it, as a critic would say.**
1. *The 1995 program restated.* The step from per-level gain to separation is in print
   (Meir 2020; KRW); every printed hypothesis is open. Formula-size and communication
   theorems hold with general or random inner functions (§4); none has two random
   functions, and no depth gain is derived from any.
2. *Constant factors are worthless.* By the ceiling they give $\Theta(\log N)$; the
   proved $2\log m$ is the floor's order, and a gain $\omega(\log m)$ with $k\ge3$ hard
   non-parity levels is open.
3. *Composition is not additive.* Pudlák's example (§3.1): two levels of $T_2^n$ cost at
   least $\log\log n$ less than the sum. Since the ledger an upper bound pays
   $\lceil\log\log n\rceil+1$ once for $k$ levels (§7); whether one level pays it is not
   determined.
4. *Locality.* For $H$, proved: a method robust at fan-in $\lfloor\log n\rfloor$ and
   charge $c\log\log n$ certifies $H(t)$ only for $t(m)\le c(1+\log m)$; a proof must use
   a method that fails with such gates. None of the bounds the sheets record is a depth
   bound in this model stated to survive them. Natural proofs: open; relativization: not
   recorded.
5. *The less analysed form.* For $H'$ the oracle form is not proved and the locality
   limit not recorded; a critic would take $H(t)$, or extend Cor. M to $H'$ first.
6. *The test case may not count:* Atom and $H$, $H'$ are not related by any argument
   here; and $H'$ asks for all $k$, the route for one $k$ per $N$.

## 7. Since the ledger (13 Dec)

- **K-12** [proved]: for $T_2^n$, $n=2^b$: $D((T_2^n)^{\diamond k})\le kb+6k+\lceil\log
  b\rceil+1$, already for monotone formulas: $\lceil\log b\rceil+1$ once for all levels in
  this upper bound. Whether one level pays it is not determined: no sheet records a value
  of $D(T_2^m)$ (K-18 row 5); lower bounds are owed by K-13. Per level: $b+6$ in the limit, so no $H(t)$ with
  $t>\log n+6$ from this kernel (derived here). Also proved: a $KW_f$ protocol of cost $c$
  gives a formula of depth $\le c$.
- **K-18** [audited]: small kernels under self-composition; for a hardest kernel the
  per-level cost is not determined (row 9; a reading of the sheet).
- **K-11** [audited; open at the end]: for the $k$-level protocol and the $\log\log n$
  term paid once, no source found after a search under its record (Q1–9, R1–7, L1,
  A1–12); set beside it: KRW p. 196; Feder and others §3 (a direct sum).

## Annex A. Statements, files, status (outside the four pages)

| § | Statement | File, place | Status |
| --- | --- | --- | --- |
| 1 | Conventions of $D$; Lemma 0 (b), (c) | K-04 §1.1, l. 46 | proved (`ledger/2026-12-09-K-04-chair-2.md`) |
| 1 | Depth implies size; class definition | K-04 §1.6 | derived, audited with K-04 (not a numbered statement) |
| 1 | $L\le2^D$ (Lemma D) | K-05 l. 568 | proved (`ledger/2026-12-09-K-05-chair-2.md`) |
| 1 | Formulas give the target, one line | M-10 LT4 col. 1 | derived, audited (minor n5 of `ledger/2026-12-13-M-10-auditor-2.md`: carried as derived) |
| 1 | Balancing (equality) as stated by three sources | M-10 LT4; M-04 9.1, 9.2; R-02 §5; M-07 2.5 | recorded as the papers state it; Atserias, Müller unrefereed; proof to be sourced |
| 1 | Padding equivalence P2 | M-08 §5 | derived, audited once, no ruling |
| 1 | Completeness of circuit evaluation for $\mathsf P$ | none | to be sourced |
| 2 | $d(f)=C(R_f)$, KRW Thm 2.2, cited | K-02 §1.3, §6 | sourced as a citation; author copy of the journal |
| 3.1 | $T$, $n(m,k)$, P2, $T\in\mathsf P$, Lemma 2, Thm 4, Prop. 5; $H\Rightarrow H'$ | K-04 §§1.3 to 6, §1.5 | proved; $H\Rightarrow H'$ a line of §1.5 |
| 3.1 | $T$ in logspace-uniform $\mathsf{NC}^2$ (Lemma 1U) | K-04 §2 | derived, sketch |
| 3.1, 4 | Prop. E; Lemmas O1, O3, M, Cor. M, D, P, Cor. C (c), T, T$'$, T2 | K-05 §§1 to 7 | proved |
| 3.1 | Def. R; what Cor. M does not say (2); robust bounds $\log r(f)$, $\mu^*$ | K-05 §4.1 l. 339 to 342, l. 462 to 463; §4.2 l. 504 to 512 | Def. R, Lemmas O2, R0 proved; "does not say" and the comparison of §4.2 derived, audited |
| 3.1 | Remark 1 ($H'$ version of Prop. E, with O1$'$) | K-05 §3, l. 263 to 294 | derived, audited |
| 3.1 | Cor. M for $H'$ | M-10 LT1 col. 8 | not recorded |
| 3.1 | Claim D1 (a); (b) on the Ta-1 reading; the floor $k\log m$ | M-10 §2.0, LT1 col. 5 | derived, audited; arithmetic computed (`checks/M-10_tn_bounds.py`); the comparison of (a) and (b) not carried (minor n2) |
| 3.1 | Open: gain $\omega(\log m)$ with $k\ge3$ hard non-parity levels | M-10 §2.8, LT1 "Open" | open |
| 3.1, 4 | Lemma C lower bound, Cor. C (a), (b) | K-05 §5.3 | derived, on the Ta-1 reading |
| 4 | Lemma A (sumPI, ADV) | K-05 §8 | derived; one definition no sheet records |
| 3.1 | Record $(3-o(1))\log n$; Håstad Thm 8.1, Tal Thm 7.2, Lemma 7.1 | K-03a 5.1, rows Hå-1, Ta-1, Ta-2; K-03b row "dR p. 3; Me p. 3; Wu p. 3" | sourced (sections; K-03a read-depth list); the depth form "as the papers report" |
| 3.1 | Printed composition hypotheses | M-10 LT2; M-07 Table A; K-04-prior-art | sourced; steps marked in M-07 derived, audited; A11's gap (minor n6) not used |
| 3.1 | Pudlák's example, $T_2^n$ | K-02 §2, form B context, l. 182 to 185; K-11 §3; K-18 row 5 | sourced (KRW p. 196; no proof in KRW) |
| 3.2 | Lipton, Williams Thm 1.1, Cor. 3.2 (no proof printed) | M-03 §§1 to 7 (V2); M-10 LO8 cols. 1 to 5 | sourced; S-L and the step to $\mathsf{NC}/\mathrm{poly}$ derived in the sheet, not audited there |
| 3.2 | Local witness, Chen and others Prop. 64 | M-06 Table 2B; M-10 LO8 col. 8 | sourced ("by inspection" in the source) |
| 3.2 | N20's $3.1n-o(n)$ | M-10 §6.1 row 4, §6.2 | not in a permitted sheet |
| 3.3 | Cor. B1, B2, Prop. B3, Remarks B4, B5; §4 items 1 to 3 | M-08 §§3, 4; M-10 LT3 cols. 5, 6 | derived, audited once, no ruling |
| 3.3 | Håstad 1986 Thm 1; CLMZ26 Rev. 1, LZ26 v1 | M-08-prior-art §4.1; M-08 §4; M-10 LT3 col. 5 | sourced ("sections"); preprints unrefereed, merged |
| 3.3 | Natural proofs for the constant-depth bounds | M-10 LT3 col. 9; R-02 §6 | sourced, as R-02 records; preprints not recorded |
| 3.4 | Allender, Koucký Thms 4.5 to 4.7, Prop. 3.10, caveat J p. 14:23 | M-10 LT5 to LT7; M-07 §§2.1, 2.1a, 5; M-01 §3 | sourced; steps to $\mathsf P$ derived, audited; the oracle circuit below the threshold derived in M-10 LT5 col. 8 |
| 3.4 | N16 corrected | M-10 §6.2 | derived, audited |
| 4 | Atom$(t)$; Atom(0); "why both levels random"; the N9 verdicts | K-05 §§6, 7, l. 819 to 892 | derived, audited; the two-level display kept at derived by the K-05 ruling |
| 4 | Sheets' composition theorems (FMT, GTT, Wu, Chukhin and others) | K-05 §6 l. 770 to 776, §7 l. 866 to 871; `ledger/2026-12-09-K-05-auditor-6.md` m6 (FMT p. 3) | sourced as the sheets record them; no depth gain derived |
| 4 | Cor. M does not reach $k=2$ | K-05 §4.1 case (ii), here | derived here |
| 5 | Search terms and nearest sources | K-04 §11 (from K-04-prior-art §4); K-05 §§4.2, 6, 7 (K-05-prior-art §0); M-08 §6 | audited notes; the searches are records, not surveys |
| 5 | Read depths, versions | K-04 §11; K-02; M-03 (V2); M-07 §5; M-10 LT2 (A10); R-02 §0; K-03a; M-06 | as the sheets give them |
| 5 | Natural proofs; relativization; local witnesses not recorded | R-02 §§4 to 7; M-10 cols. 8 to 10 of LT1 to LT7, LO8 | sourced; R-02 items 6, 7 open at the end; "not recorded" = searched, not found |
| 6 | All | here | builder's proposal |
| 7 | Thm 27, Lemma 2.1; "only the upper half proved" | K-12 §§2, 5; `ledger/2026-12-13-K-12-chair-1.md` | proved; KW source owed by K-01 |
| 7 | Small kernels; rows 5, 9 | K-18 rows 1, 5, 6, 8, 9 | audited; row 9's per-level cost a reading of the sheet |
| 7 | Search record for the kernel | K-11 §§3, 4.1, 4.2 | audited; open at the end |

## Annex B. Not verified

- No source was opened. Every statement about a paper is taken from an audited sheet or
  a ruled note, with its marks. Versions in §5 are those the sheets name.
- The one-line steps marked "derived here": Cor. M does not reach $k=2$ ($m>\lfloor
  2\log m\rfloor$ for $m\ge5$); the version of §6 for the pairs of P2 (K-04 Lemma 2, then
  the contradiction step of the proof of Theorem 4); "no $t$ above $\log n+6$" for
  threshold 2 in §7 (divide Theorem 27 by $k$ and let $k\to\infty$). Not audited.
- The criteria table of §6 is my reading of the six tests; tests 1 to 4 are taken from
  the root charter, read for their definitions only. Test 3 (unique witness) seems not to
  apply to these decision problems; that is my reading, and the note says only that no
  file records it.
- Page count: the body (parts 1 to 7) in the layout of `checks/K-06_pagecount.py`
  (article, 11pt, A4, 2.5 cm margins, tables small); log `checks/K-06_pagecount.log`.
  Another layout may differ.
