# K-06. Bridge needed for $\mathsf{NC}^1$ against $\mathsf P$

Note for gate E2-1, 13 Dec 2026. What is argued here is **derived** (not audited).
Statements from other files carry their status in brackets: **[proved]** = ruled proved
after audit and blind referee; **[sourced]** = read in the full text by an audited sheet;
**[derived, audited]** = argued in an audited note, no ruling. Places and rulings:
Annex A. Part 6 is the builder's proposal; the decision is the owner's.

**Conventions** (K-04 §§1.1, 1.2). $\log=\log_2$. $D(f)$: least depth of a circuit of
fan-in 2 over $\{\wedge,\vee\}$, literals and constants at the leaves, fan-out unbounded,
depth = gates on the longest path; non-uniform. $L(f)$: least number of leaves of a De
Morgan formula. $(f\diamond g)(x)=f(g(x_1),\dots,g(x_a))$ on consecutive blocks;
$h_1\diamond\dots\diamond h_k$ is the complete $m$-ary tree of height $k$ with $h_i$ at
level $i$ (root: level 1); $h^{\diamond k}$ if all $h_i=h$. $\oplus_m$: parity.

## 1. The target and its exact reformulations

Target: $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$, where $A\in\mathsf{NC}^1/
\mathrm{poly}$ iff for some $c$ the slices $A\cap\{0,1\}^N$ have circuits of size $\le N^c$
and depth $\le c\log N$ (K-04 §1.6).

- **(R1) Depth alone.** The class does not change if NOT gates are counted or all binary
  gates allowed (K-04 Lemma 0) [proved], and depth $\le2c\log N+1$ forces at most
  $2N^{2c}$ relevant gates (K-04 §1.6) [derived, audited]. So the target says: some
  $A\in\mathsf P$ has $D(A_N)\ne O(\log N)$, the form of K-04 Theorem 4 [proved].
- **(R2) Formula size, one direction.** $L(f)\le2^{D(f)}$ for non-constant $f$ (K-05
  Lemma D) [proved]; so a language of $\mathsf P$ without polynomial-size De Morgan
  formulas gives the target (M-10, row LT4) [derived, audited]. The converse (balancing)
  is recorded only as three sources state it; its proof is **to be sourced**.
- **(R3) Padding.** With $\mathrm{pad}_CA=\{x0^{|x|^C-|x|}:x\in A\}$: for each
  $\varepsilon>0$, "for every $C$, $L(\mathrm{pad}_CA,N)\ge N^{1+\varepsilon}$ for
  infinitely many $N$" iff "$A$ has no polynomial-size De Morgan formulas" (M-08 Prop. P2)
  [derived, audited once]. An equivalence, not an amplification.

Seed N2 adds "iff circuit evaluation has no polynomial-size formulas". No audited file
records the completeness of circuit evaluation for $\mathsf P$ under reductions that
preserve $\mathsf{NC}^1/\mathrm{poly}$: **to be sourced**.

## 2. The step from code to extension

$KW_f$: Alice holds $x\in f^{-1}(1)$, Bob $y\in f^{-1}(0)$; they must name $i$ with
$x_i\ne y_i$. The audited files hold $D(f)=C(KW_f)$ only as Theorem 2.2 of Karchmer,
Raz, Wigderson 1995 (p. 3), cited there from Karchmer, Wigderson [sourced as a
citation]. Karchmer, Raz, Wigderson fix no fan-in, basis or negation convention; reading their $d(f)$
as $D$ is a reading recorded in K-02. "A formula is a protocol with the same tree" (seed
N3) is not found there. **The cited source is owed by issue K-01**, the Lean statement by
L-21, L-22. One direction is proved here since the ledger (§7). Parts 3 and 4 do not use
this step: the composition form is proved for $D$ directly, by restriction.

## 3. The forms of the missing lemma

### 3.1 Composition (ledger row LT1)

**Problem** (K-04 §§1.3, 1.4). $T=T^{\mathrm{P2}}$: for $N\ge128$, $L=\lfloor\log N\rfloor$,
$m=L-\lceil\log L\rceil$, $k=\max\{j:m^j\le2^{L-1}\}$; the input holds tables
$\tau_1,\dots,\tau_k\in\{0,1\}^{2^m}$ and $x\in\{0,1\}^{m^k}$, other bits ignored;
$T_N=(h_{\tau_1}\diamond\dots\diamond h_{\tau_k})(x)$. $T\in\mathsf P$ [proved]; in
logspace-uniform $\mathsf{NC}^2$, size $\le\frac32N^2$, depth $\le\log^2N$ [derived,
sketch]. **Model:** $D$; lower bounds non-uniform, any size.

**Hypothesis** $H'(t)$: there is $m_0$ such that for all $m\ge m_0$ and $k\ge1$ some
$h_1,\dots,h_k$ on $m$ bits have $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$. ($H(t)$: one
$h$ at all levels.)

**Implication** (K-04 Thm 4, Prop. 5, Lemma 6a) [proved]. $H'(t)$ with
$t(m)/\log m\to\infty$ gives $D(T_N)/\log N\to\infty$, so $T\in\mathsf P\setminus
\mathsf{NC}^1/\mathrm{poly}$. Exactly: $t(m)\ge C\log m$ ($m\ge m_C$) gives
$D(T_N)\ge C(\log N-\log\log N-2)$ once $m\ge\max(m_0,m_C)$. **Ceiling:** if
$t(m)\le C\log m$ for all $m\ge2$, no $T_{m,k}$ fitting in $N$ bits gets more than
$C\log N$ from $H'(t)$. Always $t(m)\le m+\lceil\log m\rceil$.

**Oracle form** (K-05 Prop. E) [proved]. $D_{h,w}$: depth when gates for $h,\neg h$ of
fan-in $m$ are allowed at depth charge $w$. Then $\exists t\,[t/\log m\to\infty\wedge
H(t)]$ iff for some $\rho\to\infty$ and all large $m$, some $h$ on $m$ bits depending on
all variables has $D(h^{\diamond k})\ge\rho(m)D_{h,\lceil\log m\rceil}(h^{\diamond k})$
for every $k$: a hard level cannot be had at the price of an AND of its fan-in. The
$H'$ version [derived, audited].

**Status: open** for every $t$ with $t(m)/\log m\to\infty$.

**Best proved, same problem and model** (M-10 Claim D1) [derived, audited; arithmetic
computed]. (a) From ruled statements only, all tables parity:
$D(T_N)\ge D(\oplus_{m^k})\ge2k\log m>2\log N-2\log\log N-4$ for every $N\ge128$, i.e.
$2\log m$ per level. (b) $(3-o(1))\log N$ on the **Ta-1 reading**: that Tal's
$L(h\diamond\oplus_m)=\Theta(L(h)m^2)$ holds with one constant for all $h,m$ (K-05 §5.3).
For other functions the record is $(3-o(1))\log n$, printed as formula size for Andreev's
function (Håstad 1998 Thm 8.1; Tal Thm 7.2) [sourced].

**Gap.** Per level $2\log m$ against $\omega(\log m)$, for every $k$; in total
$(2-o(1))\log N$ against $\omega(\log N)$.

**Per level, proved** (K-05 Lemmas T, T$'$) [proved]: $D(h\diamond g)\ge\max(D(h),D(g))$
for non-constant $h,g$ on $m$ bits, and $D(h\diamond g)\ge D(h)$ for any non-constant $g$:
a gain $\omega(\log m)$ when $D(g)\le D(h)-\omega(\log m)$. The floor
$D(h^{\diamond k})\ge k\log m$ for $h$ depending on all variables (M-10 LT1) [derived,
audited]. sumPI and ADV certify at most $2\log m$ per level (K-05 Lemma A) [derived,
audited].

**Locality** (K-05 Lemmas O1, O3, M, Cor. M) [proved]. A tree of $h$-gates gives
$D_{h,\lceil\log m\rceil}(h^{\diamond k})\le k\lceil\log m\rceil<(1+\frac1{\log m})\log N$
under P2. Hence a depth bound valid with gates for one function, of fan-in
$\le\lfloor\log n\rfloor$, charged $c\log\log n$ ($n$ the input length), certifies $H(t)$
only if $t(m)\le c(1+\log m)$ for large $m$. It is for $H$, not $H'$; it uses only
$k\ge m/\log m$; it says nothing on $D(T_N)$.

**In print** (ledger row LT2) [sourced]: composition hypotheses with a printed step to a
separation: KRW hypotheses C, D (non-uniform $\mathsf{NC}^1$ against uniform
$\mathsf{NC}^2$); Meir 2020 Conj. 2.8, Prop. 2.9 ($\mathsf P\not\subseteq\mathsf{NC}^1$);
Gavinsky and others; Koroth, Meir; Meir 2025; de Rezende and others; Mihajlin, Smal; Cook,
Mertz Conj. 6.1 (for $\mathsf L$). All open. Seeds N7, N8: corrected and made exact (K-04
§0, K-05 §0).

### 3.2 Circuit evaluation (row LO8)

Lipton, Williams 2013, Thm 1.1 [sourced]. CircEval (a gate list and an input, $n$ the
instance size): "$\exists k\,\exists\delta>0$: CircEval $\in\mathrm{SIZEDEPTH}[n^k,
n^{1-\delta}]$" iff "$\forall\varepsilon>0\,\exists\delta'>0$: CircEval $\in
\mathrm{SIZEDEPTH}[n^{1+\varepsilon},n^{1-\delta'}]$". **Basis, fan-in and size measure
not stated in the source**; non-uniform, $\tilde O(n^\varepsilon)$ bits of advice. Printed
threshold (Cor. 3.2, no proof printed): no circuits of size $n^{1.1}$ and depth
$n^{1-\delta}$ for every $\delta$ gives $\mathsf{NC}\ne\mathsf P$ (uniformity not stated).
Seed N12: its form S-L ($\varepsilon$ free) is not printed; the step to $\mathsf P\not\subseteq
\mathsf{NC}/\mathrm{poly}$, which would give the target, is marked not audited in the
sheet. **Best proved, same model:** none reported; seed N20's "$3.1n-o(n)$" is in no
permitted sheet. **Gap:** none can be stated. The self-reduction cuts a machine's run,
not the circuit.

### 3.3 Constant depth (row LT3)

M-08 Cor. B2 [derived, audited once]. For any family $f$ and positive $(\varepsilon_d)$:
if for every $d\ge2$, $s_d(f_n)\ge\exp(n^{\varepsilon_d})$ for infinitely many $n$, and
$\sup_dd\varepsilon_d=\infty$, then $f\notin\mathsf{NC}^1/\mathrm{poly}$. Here $s_d$ is
the least number of gates of an unbounded fan-in $\wedge,\vee$ circuit of depth $\le d$,
negations at the leaves, output counted; non-uniform. Exact form (Cor. B1): for every $c$
some $d$ with $s_d(f_n)>((d-1)n^c+1)2^{2n^{c/(d-1)}}$ infinitely often. $f\in\mathsf P$ is
needed only for the target; without it counting meets the hypothesis (Remark B5).
**Best proved:** parity, Håstad 1986 Thm 1 [sourced, "sections"]: every
$\varepsilon_d<1/(d-1)$, and $1/(d-1)$ fails for parity; in $\mathsf P$, preprints of 2026
(**unrefereed**): $\varepsilon_d=1/(d-1)$ for $d\ge3$. **Gap:** $\sup_d(d-1)\varepsilon_d=
\infty$ needed, $\le1$ proved. A bounded supremum $M$ gives only $D\ge(M'-o(1))\log n$,
$M'<M$ (Prop. B3); below 1, nothing (Remark B4: parity); $1<M<\infty$ undetermined. A
simulation, not an amplification. Seed N15: corrected in its exponent, otherwise right.

### 3.4 Further forms in the ledger

**Size at logarithmic depth** (row LT5; Allender, Koucký 2010, Thm 4.5) [sourced]. If for
some $\varepsilon>0$ the product of $n$ Boolean $d\times d$ matrices, $d=2^{\sqrt{\log n}}$,
needs $\mathsf{NC}^1$ circuits (fan-in 2, size in wires, depth $O(\log n)$, non-uniform)
of size $\Omega(n^{1+\varepsilon})$, then $\mathsf{NL}\not\subseteq\mathsf{NC}^1$; the step
to $\mathsf P$ is the sheet's [derived, audited]. No bound for the problem is stated: no
gap. Its self-reduction is an oracle circuit below the threshold. Rows LT6, LT7: fixed
polynomials. This corrects seed N16. **Padding** (row LT4): (R3).

## 4. The atom

K-05 §7 [derived, audited]. For $t\colon\mathbb N\to\mathbb N$,
$$\mathrm{Atom}(t):\ \exists m_0\,\forall m\ge m_0:\ \Pr_{h,g}\big[D(h\diamond g)\ge D(g)+t(m)\big]\ge\tfrac12,$$
$h,g$ independent and uniform on $\{0,1\}^m\to\{0,1\}$.

**Proved:** $\max(D(h),D(g))\le D(h\diamond g)\le D(h)+D(g)$ for non-constant $h,g$
(Lemma T), and a uniform $h$ has $D(h)>m-1-\log(1+\log(2m+2))$ with probability
$>1-2^{-2^{m-1}}$ (Lemma T2) [proved]. Atom(0) holds (K-05 §7) [derived, audited]. **Open:** Atom$(t)$ for any $t\ge1$. With an existential pair the
two-level case is trivial [derived, audited]. The printed sufficient hypotheses with one
random level (Koroth, Meir p. 48:5; Gavinsky and others fn. 3) each imply the
two-random-level case (a reading in K-05 §6). Whether Atom$(t)$ implies or follows from
$H'(t)$ is **not argued**: a test case, not a reformulation.

**Proved methods.** The cubic bound charges $\log L(h)-O(1)$ for one outer level and
takes the inner cost from parity, whose iterates are parity: no gain for a second hard
level (K-05 Lemma C) [derived, on the Ta-1 reading]. Filmus, Meir, Tal's bound with a
general inner function gives nothing here; sumPI, ADV give $\le2\log m$ per level
[derived, audited]. **The method limit** (Cor. M) uses $k\ge m/\log m$; at $k=2$ a gate
of fan-in $m$ exceeds $\lfloor\log m^2\rfloor$ once $m>4$, so it does not reach the atom
itself (derived here), only a route that iterates a robust two-level bound up to $H(t)$.
Seed N9: corrected in sentences 1 and 6, refuted as written in sentence 5 (K-05 §6).

## 5. What is in print; what is ours

**In print**, read depths as the audited sheets give them: Karchmer, Raz, Wigderson and
Meir 2020 in full; Lipton, Williams in full (some proofs not checked); Razborov, Rudich in
full; Allender, Koucký, the statements in full; Gavinsky and others, Koroth, Meir, Meir
2025, de Rezende and others, Dinur, Meir, Mihajlin, Smal, Cook, Mertz, Håstad 1986 and
1998, Tal, Chen and others 2022: sections.

**Ours**: for each, only "no source found after a search under" the terms of the audited
prior-art notes, and the sources they set beside it.

| Statement | No source found after a search under | Set beside it |
| --- | --- | --- |
| $T_{m,k}$ with $k$ tables, length $k2^m+m^k$ (K-04) | K-04-prior-art R1 names 2, 3; Q1 to Q3, Q8, Q9 | KRW Thm 5.2; Edmonds and others p. 2; Cook, Mertz L. 6.3; Mihajlin, Smal Thm 12 |
| $H(t)$ as hypothesis | R1 names 1, 3, 4; Q4 to Q6, Q10 | KRW Thm 5.1; Meir 2020 App. A |
| K-04 Thm 4 | no such sentence: the same order of threshold is printed | Meir 2020 Conj. 2.8, Prop. 2.9; KRW p. 197 |
| Prop. 5, the ceiling | R1 name 4; Q10 to Q12 | Edmonds and others p. 2 (parity) |
| Lemma 7, iterates, one level on top | R1 names 1, 3; Q4 to Q6 | KRW Thm 5.2 proof |
| depth bounds valid with charged oracle gates (K-05 Def. R) | K-05-prior-art S1 to S5; T2 to T4, T8, T9; K-04 Q13 to Q15 | Chen and others Def. 11 (no depth charge) |
| gain $\omega(\log m)$ for $g$ random on $m'\ge m$ bits or an iterate | S6 to S9; T5, T10; K-03a, K-03b sources | Filmus, Meir, Tal Thm 8.1 |
| Atom$(t)$, $t\ge1$ | S7, S9; T5, T10; K-03a, K-03b sources | Koroth, Meir p. 48:5; Wu Thm 4.2 |
| M-08 Cor. B2, in the seed's words | M-08 §3 terms | Goldreich, Wigderson (unrefereed); Viola |
| M-08 P2 | M-08 §6 terms | Chen, Jin, Williams 2019 p. 1248 |

**Natural proofs** (R-02 [sourced]; items 6, 7 open at the end). Razborov, Rudich p. 22:
a natural proof of $\mathsf P\ne\mathsf{NC}^1$ would break a generator from $\mathsf{NC}^1$
they call plausible. For the composition route three sources say it "does not seem" to be
natural (Gavinsky and others p. 115; Ignatiev, Mihajlin, Smal p. 2; Mihajlin, Smal
p. 38:2). **Relativization:** recorded for no form; to be sourced.

## 6. Recommendation (the builder's proposal)

**Proposed working target:** $H'(t)$ for some $t$ with $t(m)/\log m\to\infty$ (§3.1), with
the oracle form as its equivalent and Atom(1) as its test case. Its weakest exact version:
for each large $N$, some $h_1,\dots,h_k$ on $m=m_2(N)$ bits, $k=k_2(N)$, with
$D(h_1\diamond\dots\diamond h_k)/\log N\to\infty$; this gives the target by K-04 Lemma 2
and the last step of Theorem 4 [proved] (one line, derived here; K-04 §9 states it as an
average over levels).

| Test | Composition | Circuit eval. | Constant depth | Log depth (AK10) | Padding |
| --- | --- | --- | --- | --- | --- |
| implication | proved | printed, $\mathsf{NC}\ne\mathsf P$ | audited once | printed, $\mathsf{NL}$ | audited once |
| parameters (rule 4) | complete | basis, fan-in, measure n.s. | complete | complete | complete |
| bound, same model | $2\log m$/level | none | $(d-1)\varepsilon_d<1$ | none | equivalence |
| 1 oracle | not recorded | not recorded | not recorded | not recorded | not recorded |
| 2 natural proofs | "does not seem" | not recorded | bounds natural | not recorded | not recorded |
| 3 unique witness | n/a | n/a | n/a | n/a | n/a |
| 4 cost sensitivity | graded; ceiling exact | graded | graded | graded | none |
| 5 locality | witness, method limit proved | witness by inspection | not recorded | oracle circuit | not recorded |
| 6 composition | yes | no | no | no | no |

**Others, why not.** *Circuit evaluation:* model not fixed in print, no bound for the
problem, currency is size at depth $n^{1-\delta}$. *Constant depth:* needs exponents
beyond Håstad's, refereed record for parity only, natural bounds, a simulation that gives
$\Theta(\log n)$ for bounded exponents. *Log depth:* printed for $\mathsf{NL}$, no bound to
measure a gap. *Padding:* an equivalence. *The atom alone:* not known to imply $H'$.

**For it.** The only form whose implication is proved here, with all parameters, an
explicit problem in $\mathsf P$ and an exact ceiling; its gap is measured in its own
model; it answers the composition test and has a proved answer to the locality test.

**Against it, as a critic would say.**
1. *It is the 1995 program restated.* The step from per-level gain to separation is in
   print (Meir 2020; KRW). The proved composition theorems in the sheets put an arbitrary
   outer function over special inner ones (parity, the multiplexer) or compose
   relations; none has two hard functions.
2. *Constant factors are worthless.* By the ceiling a constant factor per level gives
   $\Theta(\log N)$; the proved $2\log m$ is at the floor's order, and nothing recorded
   beats it with three hard levels.
3. *Composition is not additive.* In print without proof (Pudlák, KRW p. 196): for
   $f=g=T_2^n$, $C(KW_{f\diamond g})\le C(KW_f)+C(KW_g)-\log\log n$. And a $\log\log n$
   term of the one-level upper bound for $T_2^n$ is proved to be paid once for $k$ levels
   (§7); whether one level needs it is open (K-13).
4. *Locality.* Methods valid with gates of fan-in $\lfloor\log n\rfloor$ at charge
   $c\log\log n$ cannot certify $H$; no depth bound in this model that survives such gates
   is recorded.
5. *Natural proofs and relativization* are open for this form.
6. *The test case may not count:* Atom is not known to imply $H'$.
7. *$H'$ asks too much:* it quantifies over all $k$; the route needs one $k$ per $m$.

## 7. Since the ledger (13 Dec)

- **K-12** [proved]: for $T_2^n$ (1 iff at least two of $n$ bits are 1), $n=2^b$, $k\ge1$:
  $D((T_2^n)^{\diamond k})\le D_m((T_2^n)^{\diamond k})\le kb+6k+\lceil\log b\rceil+1$
  (monotone formulas); for general $n$ with $b=\lceil\log n\rceil$. The term
  $\lceil\log b\rceil+1$ is paid once for all levels: a worked case of a cost paid once.
  Per level $\log n+6$, the floor up to 6, so this kernel witnesses $H(t)$ for no $t$
  above $\log n+6$ (derived here). Lower bounds: K-13. Also proved (Lemma 2.1): a protocol
  of cost $c$ for (monotone) $KW_f$ gives a (monotone) formula of depth $\le c$.
- **K-18** [sourced; derivations marked there]: $\vee_m^{\diamond k}$ has depth
  $\lceil k\log m\rceil$; $\mathrm{Maj}_3^{\diamond k}$ size between $4^k$ and $5^k$; $d$
  universal levels of $k$ bits cost at least $dk-O(d^2(k\log k)^{1/2})$; for a hardest
  kernel the per-level cost is not determined.
- **K-11** [audited; search record open at the end]: for the $k$-level protocol of $T_2^n$
  and the $\log\log n$ term paid once, no source found after a search under its record
  (Q1 to Q9, R1 to R7, L1, A1 to A12); set beside it: KRW p. 196 (two levels, no proof);
  Feder, Kushilevitz, Naor, Nisan §3 (a direct sum with a shared naming cost, not a
  composition).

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
- Page count: the body (parts 1 to 7) is meant to fit four pages; not typeset.
