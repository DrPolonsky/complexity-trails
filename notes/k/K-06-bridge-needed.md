# K-06. Bridge needed for $\mathsf{NC}^1$ against $\mathsf P$

Note for gate E2-1, 13 Dec 2026. Argued here: **derived**, not
audited. **[proved]**: ruled proved after audit and blind referee; **[sourced]**: read
in full text by an audited sheet; **[derived, audited]**: argued in an audited note, not
ruled. Places: Annex A. Seed N$i$: a claim of the analysis session
(`e2/STATE.md`), as the audited files left it; row LT$i$: a row of the audited ledger
M-10. Part 6 is the builder's proposal; the decision is the owner's.

**Conventions** (K-04 §§1.1, 1.2). $\log=\log_2$. $D(f)$: least depth of a circuit of
fan-in 2 over $\{\wedge,\vee\}$, literals and constants at the leaves, depth = gates on
the longest path; non-uniform. $L(f)$: least number of leaves of a De Morgan formula.
$(f\diamond g)(x)=f(g(x_1),\dots,g(x_a))$; $h_1\diamond\dots\diamond h_k$: the complete
$m$-ary tree of height $k$, $h_i$ at level $i$, $h_1$ at the root; $h^{\diamond k}$: $h$ at
every level. $\oplus_m$: parity. $C(\cdot)$: deterministic communication complexity.

## 1. The target and its exact reformulations

Target: $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$; $A\in\mathsf{NC}^1/\mathrm{poly}$
iff for some $c$ every slice $A_N$ has circuits of size $\le N^c$ and depth $\le c\log N$
(K-04 §1.6).

**(R1) Depth alone.** Counting NOT gates changes $D$ by at most 1, all binary gates by
a factor at most 2 (K-04 Lemma 0) [proved]; depth $\le2c\log N+1$ leaves at most
$2N^{2c}$ relevant gates (K-04 §1.6) [derived, audited]. So: some $A\in\mathsf P$ has
$D(A_N)\ne O(\log N)$. **(R2) Formula size, one direction.** $L(f)\le2^{D(f)}$ for non-constant $f$ (K-05
Lemma D) [proved]: a language of $\mathsf P$ without polynomial-size formulas gives the
target (row LT4) [derived, audited]. The converse (balancing) is stated by three
sources; its proof is **to be sourced**.

**(R3) Padding.** For each $\varepsilon>0$: "for every $C$,
$L(\mathrm{pad}_CA,N)\ge N^{1+\varepsilon}$ infinitely often" iff "$A$ has no
polynomial-size formulas", $\mathrm{pad}_CA=\{x0^{|x|^C-|x|}:x\in A\}$ (M-08 Prop. P2)
[derived, audited once]. An equivalence, not an amplification. Seed N2's form through
circuit evaluation needs its completeness for $\mathsf P$; I found it in no file of Annex A:
**to be sourced**.

## 2. The step from code to extension

In $KW_f$ Alice holds $x\in f^{-1}(1)$, Bob $y\in f^{-1}(0)$; they name $i$ with
$x_i\ne y_i$. K-02 (§1.3; its N3 verdicts) records $D(f)=C(KW_f)$ as Thm 2.2 of
Karchmer, Raz, Wigderson 1995 (KRW), "cited from Karchmer and Wigderson" [sourced as a
citation]; "the circuit convention [is] not stated in the source"; N3's "a formula is a
protocol with the same tree": "not found in this paper". **The source is owed by issue K-01.** One direction is proved since
the ledger (K-12 Lemma 2.1, Annex D).

## 3. The forms of the missing lemma

**3.1 Composition (row LT1).** *Problem.* For $N\ge128$, $L=\lfloor\log N\rfloor$,
$m=m_2(N)=L-\lceil\log L\rceil$, $k=k_2(N)=\max\{j:m^j\le2^{L-1}\}$ (K-04 Lemma P2), $T_N$
reads tables of $h_1,\dots,h_k$ on $m$ bits and $x\in\{0,1\}^{m^k}$, ignores its other
bits, and outputs $(h_1\diamond\dots\diamond h_k)(x)$; $T_{m,k}$: the same on
$n(m,k)=k2^m+m^k$ bits. $T\in\mathsf P$ [proved]. **Model:** $D$, non-uniform, any size. *Hypothesis* $H'(t)$: there is $m_0$ such that for all $m\ge m_0$ and $k\ge1$ some
$h_1,\dots,h_k$ on $m$ bits have $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$. *Hypothesis*
$H(t)$: the same with one $h$ per $m$ at all levels. $H(t)$ implies $H'(t)$ (K-04 §1.5). **Implication** (K-04 Thm 4, Prop. 5) [proved]. $H'(t)$ with $t(m)/\log m\to\infty$ gives
$D(T_N)/\log N\to\infty$, so $T\notin\mathsf{NC}^1/\mathrm{poly}$. Exactly: $t\ge C\log m$
gives $D(T_N)\ge C(\log N-\log\log N-2)$ for large $N$. **Ceiling:** if $t(m)\le C\log m$
for all $m$, no $T_{m,k}$ fitting in $N$ bits gets more than $C\log N$ this way.

**Per-level sufficient condition** (K-04 Lemma 7 and its variant; M-10 LT1 col. 4)
[proved]. If for every $m\ge m_0$ some $h$ on $m$ bits has $D(h)\ge t(m)$ and
$D(h\diamond h^{\diamond j})\ge D(h^{\diamond j})+t(m)$ for all $j\ge1$, then $H(t)$. With
distinct functions: $D(h_k)\ge t(m)$ and $D(h_i\diamond g_{i+1})\ge D(g_{i+1})+t(m)$,
$g_i=h_i\diamond\dots\diamond h_k$, give $H'(t)$ (its shape in print: Annex A). **Oracle form.** $D_{h,w}$ allows gates for $h$ and $\neg h$ at depth charge $w$. For $H$
(K-05 Prop. E) [proved]: $\exists t\,[t/\log m\to\infty\wedge H(t)]$ iff for some
$\rho\to\infty$, for all large $m$, some $h$ on $m$ bits depending on all variables has
$D(h^{\diamond k})\ge\rho(m)\,D_{h,\lceil\log m\rceil}(h^{\diamond k})$ for all $k$. For
$H'$, with gates for the $k$ functions (K-05 Remark 1): [derived, audited], not ruled.

**Best proved, same problem and model** (M-10 Claim D1) [derived, audited]. (a) From
ruled statements, all tables parity: $D(T_N)\ge2k\log m>2\log N-2\log\log N-4$ for every
$N\ge128$: $2\log m$ per level. (b) $(3-o(1))\log N$ on the **Ta-1 reading** (Tal's
$L(h\diamond\oplus_m)=\Theta(L(h)m^2)$ with one constant for all $h,m$); other functions:
Annex A. **Floor:** $D(h^{\diamond k})\ge k\log m$ if $h$ depends on all variables
[derived, audited].
**Status: open** for every $t$ with $t(m)/\log m\to\infty$; open too: a per-level gain
$\omega(\log m)$ with $k\ge3$ hard non-parity levels (M-10 §2.8). **Gap:** per level
$2\log m$ against $\omega(\log m)$; in total $(2-o(1))\log N$ against $\omega(\log N)$. **Locality**, for $H$ only (K-05 Lemmas O1, O3, M, Cor. M) [proved]. Under P2 a tree of
$h$-gates gives $D_{h,\lceil\log m\rceil}(h^{\diamond k})<(1+\frac1{\log m})\log N$: oracle
gates of fan-in $\le\log N$ meet the threshold. Let $\mu\le D$ be *robust*: from some
$n_1$ on, for $f$ on $n$ bits and each $h$ on $m\le\lfloor\log n\rfloor$ bits, $\mu(f)$ is
at most the depth of $f$ with gates for $h$ (one function per circuit) charged
$c\log\log n$ (Def. R). If $\mu$ certifies $H(t)$ (some $h$ per $m\ge m_0$ has
$\mu(h^{\diamond k})\ge k\,t(m)$ for all $k$), then $t(m)\le c(1+\log m)$ for all
$m\ge\max(m_0,2,\log n_1)$. Silent on $D(T_N)$. For $H'$ the tree needs gates for $k$
functions, Def. R allows one; the witness is derived, audited (Remark 1); whether Cor. M
extends: **not recorded**. **Robust bounds** (K-05 §4.2): "None of the bounds recorded in
the sheets is a depth lower bound in the fan-in-2 model ... stated to survive" gates
charged $O(\log\log n)$; robust are $\log r(f)$ ($r$: relevant variables; $c\ge1$) and
the least oracle depth over all allowed gates (Lemma R0), neither a method from a source. **In print** (row LT2) [sourced]: nine sources state composition hypotheses with a
printed step to a separation (KRW; Meir 2020; others: Annex A); M-10 §2.8 lists "every
hypothesis" as open. **Pudlák's example**, printed without proof (KRW p. 196) [sourced]: for
$f=g=T_2^n$ (1 iff at least two of $n$ bits are 1),
$C(KW_{f\diamond g})\le C(KW_f)+C(KW_g)-\log\log n$. Seeds N7, N8: corrected and made exact by K-04, K-05.

**3.2 Circuit evaluation (ledger row LO8).** Lipton, Williams 2013, Thm 1.1 [sourced]:
CircEval (a gate list and an input, size $n$) has circuits of size $n^k$, depth
$n^{1-\delta}$ for some $k,\delta>0$ iff for every $\varepsilon>0$ it has size
$n^{1+\varepsilon}$, depth $n^{1-\delta'}$ for some $\delta'>0$;
**basis, fan-in, size measure not stated**; non-uniform. Cor. 3.2 (no proof printed): no circuits of size
$n^{1.1}$, depth $n^{1-\delta}$, for every $\delta$, gives $\mathsf{NC}\ne\mathsf P$
(uniformity not stated); the step to $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$ is
not audited in the sheet. **Best proved:** "The paper reports no lower bound" (LO8
col. 5); no gap. **Local witness** (Chen
and others, Prop. 64, "by inspection") [sourced]: for every $\delta>0$, fan-in 2, size
$n\,\mathrm{poly}(\log n)$, at most as many oracle gates, of fan-in $n^\delta$, adaptivity
$n^{1-\delta}$; depth not stated; no charge. Seed N12: Thm 1.1 confirmed; its form with
$\varepsilon$ free (S-L) "is not printed" (LO8 col. 4).

**3.3 Constant depth (row LT3).** M-08 Cor. B2 [derived, audited once]: if for every
$d\ge2$, $s_d(f_n)\ge\exp(n^{\varepsilon_d})$ for infinitely many $n$, and
$\sup_dd\varepsilon_d=\infty$, then $f\notin\mathsf{NC}^1/\mathrm{poly}$; $s_d$: gates of
unbounded fan-in $\wedge,\vee$ circuits of depth $\le d$, negations at the leaves.
**Best proved:** parity (Håstad 1986 Thm 1) [sourced]: here every $\varepsilon_d<1/(d-1)$, and
$1/(d-1)$ fails for parity [derived, audited once]. In $\mathsf P$, **unrefereed** 2026
preprints (one merged into the other): $2^{\Omega((n\log n)^{1/(d-1)})}$ for every fixed
$d\ge3$, the constant possibly depending on $d$: $\varepsilon_d=1/(d-1)$ [derived
arithmetic, audited once]. **Gap:** $\sup(d-1)\varepsilon_d=\infty$ against $\le1$. If it
is $M<\infty$ and the bound holds for all $n\ge n_1$ at the depth used: only
$(M'-o(1))\log n$, $M'<M$, in depth over all binary gates (Prop. B3); below 1, nothing
(parity). A simulation, not an amplification. **Natural proofs** (M-10 LT3 col. 9, as
R-02 records) [sourced]: parity $\notin\mathsf{AC}^0$ and the random-restriction bounds are
placed in the framework; the preprints and the threshold: not recorded.
**Local witness:** not recorded (a related bound: Annex C). Seed N15: corrected in its exponent.

**3.4 Further forms in the ledger. Size at log depth** (rows LT5 to LT7; Allender,
Koucký 2010) [sourced]: fan-in-2 AND, OR, NOT, size = wires, depth $O(\log n)$,
non-uniform. **LT5** (Thm 4.5): size $\Omega(n^{1+\varepsilon})$ for the product of $n$
Boolean $2^{\sqrt{\log n}}$-dimensional matrices: the printed conclusion is
$\mathsf{NC}^1\ne\mathsf{NL}$, which, the sheet notes, holds outright for non-uniform $\mathsf{NC}^1$; the
contraposition gives $\mathsf{NL}\not\subseteq\mathsf{NC}^1$, and the target [derived,
audited]. Its self-reduction (Prop. 3.10) is an oracle circuit of depth
$O(1/\varepsilon)$, size $O(N)$ ($N=n^{1+o(1)}$ the input length), oracle fan-in
$n^{\varepsilon+o(1)}$, an oracle gate counting depth 1 and its wires: below the
threshold [derived, audited]; a printed caveat: Annex A. **LT6, LT7** (Thms 4.6, 4.7; $n$ matrices, $n$-bit
entries; $c$ a universal constant, estimated $<10$): size $\omega(n^{2c+4})$ at
dimension $2^{\sqrt{\log n}}$ gives $\#\mathsf L\not\subseteq\mathsf{NC}^1$ (the sheet's
reading of "separate"); size not $O(n^{2c+3})$ at dimension 3 (an equivalence) gives
$\mathsf{GapNC}^1\not\subseteq\mathsf{NC}^1$ (the sheet's contraposition); each, the
target [derived, audited]. For LT7 the source reports the conjecture
$\mathsf{GapNC}^1=\mathsf{NC}^1$, which makes the threshold false (a step of the sheet
M-07). Col. 5 of LT5 to LT7: "not stated in the source". **Padding** (row LT4): (R3).

## 4. The atom

K-05 §7 [derived, audited], $h,g$ independent uniform functions on $m$ bits:
$$\mathrm{Atom}(t):\ \exists m_0\,\forall m\ge m_0:\ \Pr_{h,g}\big[D(h\diamond g)\ge D(g)+t(m)\big]\ge\tfrac12.$$
**Proved:** $\max(D(h),D(g))\le D(h\diamond g)\le D(h)+D(g)$ for non-constant $h,g$ on $m$
bits; a uniform $h$ has $D(h)>m-1-\log(1+\log(2m+2))$ with probability $>1-2^{-2^{m-1}}$.
Atom(0) holds [derived, audited]. **Open:** Atom$(t)$, $t\ge1$. Both levels are random
since the existential form is trivial: $h$ hard, $g$ a hard function of $m/2$ of its
variables give $D(h\diamond g)-D(g)\ge\frac m2-O(\log m)$; it is "the case $k=2$ of the
step of K-04 Lemma 7 (variant with distinct functions)" and "shows nothing for large $k$" [derived, audited]. The printed
one-random-level hypotheses (Koroth, Meir; Gavinsky and others) each imply the
two-random-level case for their measure (a reading in K-05). Whether Atom$(t)$ implies or
is implied by $H(t)$ or $H'(t)$: **not argued**. My comparison: the step of Lemma 7 needs
the gain over the inner iterate $h^{\diamond j}$ (or $g_{i+1}$), for every $j$; Atom asks
it over an independent uniform $g$, at two levels. **What methods give.** Two adversary measures (sumPI, ADV): at most $2\log m$ per level
[derived, audited; one definition no sheet records].
**The composition theorems of the sheets** [sourced]: K-05's sentences on them, in its words, each with the list it names
and its line (K-05 l. 675 to 677, 749 to 794, 860 to 871), are in Annex E, with the
sheets' row names. They include a gain that K-05 derives from Tal's Lemma 7.1 for inner
parity, on the Ta-1 reading (Lemma C) [derived, on that reading], of whose bound it says
"it gives no gain for a second hard level" (l. 677). The method limit (Cor. M) needs $k\ge m/\log m$; at $k=2$ a gate of fan-in $m$ exceeds
$\lfloor\log m^2\rfloor$ once $m>4$: it misses the atom (derived here). Seed N9:
corrected; one sentence refuted.

## 5. What is in print; what is ours

**In print**, read depths as the sheets give them (versions: Annex A). Full text: KRW,
Razborov, Rudich, Meir 2020, Lipton, Williams. Statements in full: Allender, Koucký.
Sections: the rest. **Ours.** No source found after a search under the terms of K-04-prior-art and
K-05-prior-art (per statement: Annex A) for: $T_{m,k}$ with $k$
tables; $H(t)$ as a hypothesis; Lemma 7's hypothesis, one level at the top; Prop. 5; a
depth lower bound valid in the sense of Def. R (K-05's formalization); Atom$(t)$,
$t\ge1$. Thm 4: the same order is printed (Meir 2020 Prop. 2.9). M-08's searches: Annex A.

**Natural proofs** (R-02 [sourced]; open at the end): a natural proof of
$\mathsf P\ne\mathsf{NC}^1$ would break a generator from $\mathsf{NC}^1$ that Razborov,
Rudich call plausible; for the composition route three sources say it "does not seem" to
fall into, or break, that framework. **Relativization** (M-10 col. 10): "not recorded" in
rows LT1 to LT7, "not stated" in LO8; other cells not recorded: Annex C.

## 6. Recommendation (the builder's proposal)

**Proposed working target:** $H'(t)$ for some $t$ with $t(m)/\log m\to\infty$, with
Atom(1) as its test case. Its oracle form is derived, audited, its locality limit not
recorded; both are proved for the stronger $H(t)$. A version for the pairs of P2: some
$h_1,\dots,h_{k_2(N)}$ on $m_2(N)$ bits with $\limsup_N D(h_1\diamond\dots\diamond h_k)/\log N=\infty$
gives the target by K-04 Lemma 2 and the last step of the proof of Thm 4 (derived here). **Why not the others** (tests, status of each step: Annex C):
circuit evaluation has no stated basis or size measure and no reported bound; constant
depth needs $\sup(d-1)\varepsilon_d=\infty$ against $\le1$; LT5 to LT7 have no bound stated
in the source; padding is an equivalence. Test 1 (oracle): relativization as in §5; test
3 (unique witness): in no file of Annex A (my search). **For it:** a proved implication with all parameters and an exact ceiling; a
best bound and gap in the same problem and model; a proved per-level condition (Lemma 7);
for $H$, proved locality.

**Against it, as a critic would say.**

(1) *The 1995 program restated.* The step from per-level gain to separation is in print
(Meir 2020; KRW); M-10 §2.8 lists "every hypothesis" as open. On the composition
theorems of the sheets (row names: Annex E), K-05 writes, of Filmus, Meir, Tal's Thm 8.1
for two random levels: "My reading: it gives nothing for two random levels" (l. 864); of
FMT-1, FMT-3, FMT-2, Gál, Tal, Trejo Nuñez Thms 3.1, 4.2 and MS-1: "I derive no depth
gain from any of them" (l. 777); of Wu-4, Chukhin and others, Me-1, KM-2: "None has two
random functions" (l. 871). From Tal's Lemma 7.1 it derives a gain over inner parity,
on the Ta-1 reading (Lemma C, l. 749 to 757) [derived, on that reading], with "no gain
for a second hard level" (l. 677).

(2) *Constant factors are worthless.* By the ceiling they give $\Theta(\log N)$. The
$2\log m$ per level of Claim D1 [derived, audited] is the floor's order. Of the methods of
§4: two adversary measures give at most $2\log m$ [derived, audited]; Lemma C's bound, "no
gain for a second hard level" (K-05 l. 677) [Ta-1 reading]; two random levels, gain 0 [derived, audited]. A gain $\omega(\log m)$ with $k\ge3$ hard non-parity levels is open.

(3) *Composition is not additive.* Two levels of $T_2^n$ cost at least $\log\log n$ less
than the sum (Pudlák, §3.1). For $n=2^b$, $D((T_2^n)^{\diamond k})\le kb+6k+\lceil\log b\rceil+1$,
the last term once for all levels (K-12 Thm 27) [proved]; whether one level pays it is
not determined (K-18 row 5: "No sheet records a value of $D(T_2^m)$").

(4) *Locality.* For $H$, proved (Cor. M): robust at fan-in $\lfloor\log n\rfloor$, charge
$c\log\log n$, a method certifies $H(t)$ only for $t(m)\le c(1+\log m)$; a proof needs a
method that fails with such gates; of the bounds in the sheets, none "is a depth lower
bound in the fan-in-2 model ... stated to survive" them (K-05 §4.2). A natural proof of $\mathsf P\ne\mathsf{NC}^1$ would break a generator
Razborov, Rudich call plausible; R-02's search is open (§5). Relativization: not recorded.

(5) *The less analysed form.* For $H'$ the oracle form is not proved and the locality limit
is not recorded; a critic would take $H(t)$, or first extend Cor. M to $H'$. (6) *The test case may not count:* Atom and $H(t)$, $H'(t)$: implication "not argued"
(K-05 §7); Atom differs from Lemma 7's step (§4, mine); $H'$ asks for all $k$, the route
for one $k$ per $N$.

## Annex A. Statements, files, status (outside the four pages)

| § | Statement | File, place | Status |
| --- | --- | --- | --- |
| 1 | Conventions of $D$; Lemma 0 (b), (c) | K-04 §1.1, l. 46 | proved (`ledger/2026-12-09-K-04-chair-2.md`) |
| 1 | Depth implies size; class definition | K-04 §1.6 | derived, audited with K-04 (not a numbered statement) |
| 1 | $L\le2^D$ (Lemma D) | K-05 l. 568 | proved (`ledger/2026-12-09-K-05-chair-2.md`) |
| 1 | Formulas give the target, one line | M-10 LT4 col. 1 | derived, audited (minor n5 of `ledger/2026-12-13-M-10-auditor-2.md`: carried as derived) |
| 1 | Balancing (equality) as stated by three sources | M-10 LT4; M-04 9.1, 9.2; R-02 §5; M-07 2.5 | recorded as the papers state it; Atserias, Müller unrefereed; proof to be sourced |
| 1 | Padding equivalence P2 | M-08 §5 | derived, audited once, no ruling |
| 1 | Completeness of circuit evaluation for $\mathsf P$ | not found in the files of this annex (my search) | to be sourced |
| 2 | $d(f)=C(R_f)$, KRW Thm 2.2, cited | K-02 §1.3, §6 | sourced as a citation; author copy of the journal |
| 3.1 | $T$, $n(m,k)$, P2, $T\in\mathsf P$, Lemma 2, Thm 4, Prop. 5; $H\Rightarrow H'$ | K-04 §§1.3 to 6, §1.5 | proved; $H\Rightarrow H'$ a line of §1.5 |
| (annex only) | $T$ in logspace-uniform $\mathsf{NC}^2$ (Lemma 1U; moved from the body) | K-04 §2 | derived, sketch |
| 3.1, 4, 6 | Lemma 7 and its variant with distinct functions (the per-level sufficient condition) | K-04 §8, l. 529 to 549; M-10 LT1 col. 4, l. 212 to 214 | proved (`ledger/2026-12-09-K-04-chair-2.md`, row "Lemma 7 and its variant") |
| 3.1 | Lemma 7's shape in print (moved from the body): "KRW 5.2, BKRVV, GMWW (i) and Mihajlin, Smal use the same induction, adding the hard function at the top, with a gain $\varepsilon D(f)$ asked for every inner $g$" | K-04 §11 row 7, l. 687 | sourced as K-04-prior-art records it |
| 3.1 | $D(h\diamond g)\ge D(h)$ for every $h$ and non-constant $g$, any arities (Lemma T$'$; moved from the body) | K-05 §7, l. 835 | proved |
| 3.4 | Printed caveat to Thm 4.5 (moved from the body): it "does not seem to translate into a useful statement about *formula* size" | M-10 LT5, l. 497 to 499; J p. 14:23 | sourced |
| 4 | Existential two-level form "the case $k=2$ of the step of K-04 Lemma 7 ... shows nothing for large $k$" | K-05 §7, l. 884 to 892 | derived, audited |
| 4 | Comparison of Atom with the step of Lemma 7 | here | derived here (my comparison) |
| 3.1, 4 | Prop. E; Lemmas O1, O3, M, Cor. M, D, P, Cor. C (c), T, T$'$, T2 | K-05 §§1 to 7 | proved |
| 3.1 | Def. R; what Cor. M does not say (2); robust bounds $\log r(f)$, $\mu^*$ | K-05 §4.1 l. 339 to 342, l. 462 to 463; §4.2 l. 504 to 512 | Def. R, Lemmas O2, R0 proved; "does not say" and the comparison of §4.2 derived, audited |
| 3.1 | Remark 1 ($H'$ version of Prop. E, with O1$'$) | K-05 §3, l. 263 to 294 | derived, audited |
| 3.1 | Cor. M for $H'$ | M-10 LT1 col. 8 | not recorded |
| 3.1 | Claim D1 (a); (b) on the Ta-1 reading; the floor $k\log m$ | M-10 §2.0, LT1 col. 5 | derived, audited; arithmetic computed (`checks/M-10_tn_bounds.py`); the comparison of (a) and (b) not carried (minor n2) |
| 3.1 | Open: gain $\omega(\log m)$ with $k\ge3$ hard non-parity levels | M-10 §2.8, LT1 "Open" | open |
| 3.1, 4 | Lemma C lower bound, Cor. C (a), (b) | K-05 §5.3 | derived, on the Ta-1 reading |
| 4 | Lemma A (sumPI, ADV) | K-05 §8 | derived; "one definition that no sheet records" (`ledger/2026-12-09-K-05-chair-2.md`) |
| 3.1 | Record for other functions (moved from the body): $(3-o(1))\log n$, printed as formula size for Andreev's function; Håstad Thm 8.1, Tal Thm 7.2, Lemma 7.1 | K-03a 5.1, rows Hå-1, Ta-1, Ta-2; K-03b row "dR p. 3; Me p. 3; Wu p. 3" | sourced (sections; K-03a read-depth list); the depth form "as the papers report" |
| 3.1 | Printed composition hypotheses: Cook, Mertz (A8); KRW (A9); Meir 2020 (A10); Gavinsky, Meir, Weinstein, Wigderson (A11); Mihajlin, Smal (A12, A20); Edmonds, Impagliazzo, Rudich, Sgall (A16); Koroth, Meir (A17); Meir 2025 (A18); de Rezende, Meir, Nordström, Pitassi, Robere (A19) | M-10 LT2 (entries of M-07 Table A); K-04-prior-art | sourced; steps marked in M-07 derived, audited; A11's gap (minor n6) not used; all open (M-10 §2.8) |
| 3.1 | Pudlák's example, $T_2^n$ | K-02 §2, form B context, l. 182 to 185; K-11 §3; K-18 row 5 | sourced (KRW p. 196; no proof in KRW) |
| 3.2 | Lipton, Williams Thm 1.1, Cor. 3.2 (no proof printed) | M-03 §§1 to 7 (V2); M-10 LO8 cols. 1 to 5 | sourced; S-L and the step to $\mathsf{NC}/\mathrm{poly}$ derived in the sheet, not audited there |
| 3.2 | Local witness, Chen and others Prop. 64 | M-06 Table 2B; M-10 LO8 col. 8 | sourced ("by inspection" in the source) |
| (annex only) | Seed N20's $3.1n-o(n)$ | M-10 §6.1 row 4, §6.2 | M-10: "no permitted sheet records $3.1n-o(n)$" |
| 3.3 | Cor. B1, B2, Prop. B3, Remarks B4, B5; §4 items 1 to 3 | M-08 §§3, 4; M-10 LT3 cols. 5, 6 | derived, audited once, no ruling |
| 3.3 | Håstad 1986 Thm 1; CLMZ26 Rev. 1, LZ26 v1 | M-08-prior-art §4.1; M-08 §4; M-10 LT3 col. 5 | sourced ("sections"); preprints unrefereed, merged |
| 3.3 | Natural proofs for the constant-depth bounds | M-10 LT3 col. 9; R-02 §6 | sourced, as R-02 records; preprints not recorded |
| 3.3 | Related to locality: Chen and others Prop. 51 (parity and oracle gates with $n/(\log n)^{\omega(1)}$ input wires in all) | M-10 LT3 col. 8, l. 376 to 382; M-06 §3 row E3$^{\mathcal O}$ | sourced |
| 3.3 | $\varepsilon_d=1/(d-1)$ for the preprints | M-10 LT3 col. 5, l. 360 to 362; M-08 §4 item 3 | derived arithmetic, audited once |
| 3.4 | LT5: printed conclusion $\mathsf{NC}^1\ne\mathsf{NL}$ "holds outright"; contraposition; step to $\mathsf P$. LT6: the reading of "separate"; LT7: the contraposition | M-10 LT5 col. 1, l. 443 to 449; LT6, LT7 row 1, l. 511 | the remark and the steps are the sheet M-07's; steps derived, audited |
| 3.4 | Allender, Koucký Thms 4.5 to 4.7, Prop. 3.10, caveat J p. 14:23 | M-10 LT5 to LT7; M-07 §§2.1, 2.1a, 5; M-01 §3 | sourced; steps to $\mathsf P$ derived, audited; the oracle circuit below the threshold derived in M-10 LT5 col. 8 |
| (annex only) | Seed N16 corrected: a superlinear-size threshold at log depth is printed (Thm 4.5) | M-10 §6.2, LT5 | derived, audited |
| 4 | Atom$(t)$; Atom(0); "why both levels random"; the N9 verdicts | K-05 §§6, 7, l. 819 to 892 | derived, audited; the two-level display kept at derived by the K-05 ruling |
| 4, 6 | Sheets' composition theorems: K-05's sentences, quoted with their lines | Annex E | sourced as the sheets record them; K-05's readings and Lemma C derived (Lemma C on the Ta-1 reading) |
| 4 | Cor. M does not reach $k=2$ | K-05 §4.1 case (ii), here | derived here |
| 5 | Search terms and nearest sources: the table below | K-04 §11 (from K-04-prior-art §4); K-05 §§4.2, 6, 7 (K-05-prior-art §0); M-08 §6 | audited notes; the searches are records, not surveys |
| 5 | Read depths, versions: KRW, author copy of the journal (K-02); Razborov, Rudich, author copy of the journal, read in full (R-02 §0); Meir 2020, ECCC rev. 2; Gavinsky and others, ECCC rev. 11; Meir 2025, arXiv v5; de Rezende and others, arXiv v3; Cook, Mertz, cm25 (M-10 LT2; K-04 §11); Lipton, Williams, V2 (M-03); Allender, Koucký, J-a and the journal J on page images (M-01, M-07 §5); Håstad 1986, the 1989 text, sections (M-08-prior-art §4.1); Håstad 1998, Tal, sections (K-03a list); Chen and others, J. ACM 69(4) 2022, version of record (M-06) | K-02; R-02 §0; M-10 LT2, LT5; K-04 §11; M-03; M-01; M-07 §5; M-08-prior-art; K-03a; M-06 | as the sheets give them |
| 5 | Natural proofs; relativization; local witnesses not recorded | R-02 §§4 to 7; M-10 cols. 8 to 10 of LT1 to LT7, LO8 | sourced; R-02 items 6, 7 open at the end; "not recorded" = searched, not found |
| 6 | All | here | builder's proposal |
| D (was 7) | Thm 27, Lemma 2.1; "only the upper half proved" | K-12 §§2, 5; `ledger/2026-12-13-K-12-chair-1.md` | proved; KW source owed by K-01 |
| D (was 7) | K-18 (moved from the body): small kernels under self-composition; for a hardest kernel the per-level cost is not determined; K-18 row 5: "No sheet records a value of $D(T_2^m)$", and records $D(T_2^m)=O(\log m)$, $D(T_2^m)\ge\lceil\log m\rceil$ | K-18 rows 1, 5, 6, 8, 9; row 5 l. 152 to 156 | audited; row 9's per-level cost a reading of the sheet |
| D (was 7) | K-11 (moved from the body): for the $k$-level protocol and the term paid once, no source found after a search under its record (Q1–9, R1–7, L1, A1–12); beside it: KRW p. 196; Feder and others §3 (a direct sum) | K-11 §§3, 4.1, 4.2 | audited; open at the end |

**Search terms per statement of §5, and the passages that the prior-art notes set beside
each** (a selection; all of them: K-04 §11, K-05 §§4.2, 6, 7, M-08 §6):

| Statement | Search terms | Set beside it |
| --- | --- | --- |
| $T_{m,k}$ with $k$ tables (K-04) | R1 names 2, 3; Q1–3, Q8, Q9 | KRW Thm 5.2; Cook, Mertz L. 6.3; Edmonds and others p. 2; Mihajlin, Smal p. 38:5; Meir 2020 Def. A.1 |
| $H(t)$ as hypothesis | R1 names 1, 3, 4; Q4–6, Q10 | KRW Thm 5.1; Meir 2020 App. A |
| Lemma 7's hypothesis ($g=h^{\diamond j}$, one level at the top, additive gain $t(m)$) | R1 names 1, 3; Q4–6 | KRW Thm 5.2 proof; BKRVV p. 64; GMWW fn. 3; Mihajlin, Smal p. 38:2; Cook, Mertz L. 6.3 (at the bottom) |
| Thm 4 | K-04 §11 row 4: "The note gives no 'no source found' sentence for this row"; "Threshold of the same order ... in Meir 2020" | Meir 2020 Prop. 2.9 |
| Prop. 5, the ceiling | R1 name 4; Q10–12 | Edmonds and others p. 2 |
| A depth lower bound valid in the sense of Def. R (Def. R itself is K-05's formalization, l. 529) | S1–5; T2–4, T8, T9; Q13–15 | Chen and others Def. 11 |
| Atom$(t)$, $t\ge1$ | S7, S9; T5, T10; K-03 sources | Koroth, Meir p. 48:5 |
| M-08 B2, P2 (moved from the body) | not searched as stated: M-08 §6 records searches for "the seed's statement in its words" (S-D (b)) and "the seed's inequality" (S-pad), under the queries quoted there | Goldreich, Wigderson (unrefereed, versions disagree); Chen, Jin, Williams |

## Annex C. The tests for each form (moved from part 6; outside the four pages)

Test 4 (cost sensitivity, root charter): a result that excludes the target at every cost
"bounds nothing". My reading per form: **ceiling exact** (composition): Prop. 5 ties a
per-level gain $C\log m$ to at most $C\log N$, so the bound grades with the gain;
**graded** (circuit evaluation, constant depth, log depth): the threshold is a bound at one
cost (size $n^{1+\varepsilon}$, exponents $\varepsilon_d$, size $n^{1+\varepsilon}$ or a fixed
polynomial), below which the step says nothing; **none** (padding): P2 quantifies over all
$C$ and is equivalent to the separation (M-10 LT4 col. 6). Test 6 (composition, e2
charter): **yes** for composition (the form is a statement about $\diamond$); **no** for the
others: what sets their thresholds is a self-reduction (circuit evaluation, LT5 to LT7), a
simulation (constant depth) or padding (M-10 col. 7 of LO8, LT3 to LT7).

| Form | Step to the target | Natural proofs, as recorded | Locality (test 5) |
| --- | --- | --- | --- |
| composition | proved | "does not seem" (3 sources); search open | $H$: witness, limit proved; $H'$: witness derived, audited; limit n.r. |
| circuit evaluation | printed $\mathsf{NC}\ne\mathsf P$; to target derived, not audited | n.r. | witness, fan-in $n^\delta$, no charge |
| constant depth | derived, audited once | parity bounds: in the framework; threshold n.r. | n.r. (Prop. 51 related) |
| log depth | printed $\mathsf{NC}^1\ne\mathsf{NL}$ (LT5); to target derived, audited | n.r. | LT5: oracle circuit below threshold, derived, audited; LT6, LT7 n.r. |
| padding | derived, audited once | n.r. | n.r. |

| Test (my reading) | Composition | Circ. eval. | Const. depth | Log depth | Padding |
| --- | --- | --- | --- | --- | --- |
| 4 cost | ceiling exact | graded | graded | graded | none |
| 6 composition | yes | no | no | no | no |

Files of the first table: step to the target, K-04 Thm 4 item 3 (proved); M-10 LO8 col. 1
(printed $\mathsf{NC}\ne\mathsf P$; $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$ the
sheet's derivation, "Not audited"); M-10 LT3, LT4 col. 1 (derived, audited once); M-10
LT5 col. 1 (printed $\mathsf{NC}^1\ne\mathsf{NL}$, "which holds outright for non-uniform
$\mathsf{NC}^1$"; the step to $\mathsf P$ derived, "the second audit found the steps
correct"), LT6, LT7 row 1 (steps to $\mathsf P$ derived, M-07 2.1a). Natural proofs:
M-10 col. 9 of LT1, LT3 to LT7, LO8 ("Not stated in M-03"). Locality: M-10 col. 8; K-05
§4.1 for $H'$. n.r.: not recorded (M-10 cols. 8 to 10). Locality, constant depth, related (M-10 LT3 col. 8):
Chen and others Prop. 51, parity is not in $(\mathsf{AC}^0)^{\mathcal O}[\mathrm{poly}(n)]$
when the oracle gates have $n/(\log n)^{\omega(1)}$ input wires in all [sourced].

## Annex D. Since the ledger (13 Dec; moved from the body)

**K-12** [proved]: for $T_2^n$, $n=2^b$, even monotone,
$D((T_2^n)^{\diamond k})\le kb+6k+\lceil\log b\rceil+1$: the last term comes once for all
levels; whether one level pays it is not determined (K-18 row 5: "No sheet records a
value of $D(T_2^m)$"; lower bounds owed by K-13). Per level $b+6$ in the limit: no $H(t)$
with $t>\log n+6$ from this kernel (derived here). Also proved: a $KW_f$ protocol of cost
$c$ gives a formula of depth $\le c$. K-18 and K-11: Annex A, last rows.

## Annex E. The composition theorems of the sheets, in K-05's words (outside the four pages)

Each item quotes `notes/k/K-05-oracle-gates-and-the-atom.md` at the lines named, word for
word, and says of which list K-05 says it. Row names: FMT-1, FMT-2, FMT-3 are Filmus,
Meir, Tal, Thm 8.1, Cor. 8.2, Cor. 8.3 (K-03b, from l. 411); Gál, Tal, Trejo Nuñez Thms 3.1,
4.2 (K-05-prior-art 2.8, row B5 b); MS-1 is Mihajlin, Smal, Thm 9, with the multiplexer
function $M_n$ as inner function (K-03b l. 402); KM-3 and KM-2 are Koroth, Meir, Thm 6 and
Cor. 9 (K-03a l. 166, 160); Wu-4 is Wu, Thm 4.2 (K-03b l. 419); Me-1 is Meir, Thm 3.1
(K-03b l. 397); Ta-1 is Tal, Lemma 7.1 (K-03a l. 146).

1. **Class (iii)** (inner $g$ not a parity, with $D(g)\ge D(h)-C\log m$; K-05 l. 758),
   l. 770 to 777: "What the sheets record for class (iii). Formula-size bounds with a
   general inner function: FMT-1, FMT-3 (every non-constant $g$, measured by
   $\mathrm{Adv}_s(g)$ or $\mathrm{Khr}(g)$; K-03b), FMT-2 ($g$ with
   $\mathrm{Adv}_s^2(g)\ge L(g)^{1-O(1/\sqrt{\log L(g)})}$); with inner majority or
   majority-like functions: Gál, Tal, Trejo Nuñez Thms 3.1, 4.2 (K-05-PA 2.8, row B5 b);
   a communication bound with the multiplexer function as inner function: MS-1 (K-03b),
   whose proof rests on the bound KM-3, with its proof deferred to a version not found
   (K-03b, scout's remarks). I derive no depth gain from any of them." Said of: FMT-1,
   FMT-3, FMT-2, Gál, Tal, Trejo Nuñez Thms 3.1, 4.2, MS-1.
2. l. 777 to 781: "MS-1, with the equality of depth and the communication complexity of
   the Karchmer–Wigderson relation and an upper bound $D(M_n)\le n+O(\log n)$, might give
   one for $g=M_n$; neither step is taken from a sheet or written out here, so I make no
   claim either way for $g=M_n$." Said of: MS-1 and $g=M_n$.
3. l. 781: "For $g$ uniformly random on $m'\ge m$ bits, FMT-1 cannot give one (my
   comparison)". Said of: FMT-1, inner $g$ random on $m'\ge m$ bits; K-05's comparison.
4. l. 791 to 794: "**No source found** that states a gain $D(h\diamond g)\ge
   D(g)+\omega(\log m)$ for $g$ uniformly random on $m'\ge m$ bits, or for
   $g=h_2^{\diamond j}$ with $h_2$ as above, after a search under: S6 to S9; T5, T10
   (K-05-PA Section 0); and the sources of K-03a and K-03b. For the other functions of
   class (iii) I make no claim either way."
5. **Inner parity, from Ta-1 (Tal's Lemma 7.1)**, l. 749 to 753: "(ii) *Inner parity of
   every size* (**Ta-1 reading**, Section 5.3). For every non-constant $h$ on $m$ bits and
   every $m'\ge1$: $D(h\diamond\oplus_{m'})-D(\oplus_{m'})>\log L(h)+\log c_1-2$ (Lemma C).
   For the $h$ of Lemma F (a), $m\ge3$: $>m-3-\log(4+\log(m+1))+\log c_1$ (Corollary C a),
   which is $\omega(\log m)$, for every $m'$, also when $D(\oplus_{m'})\ge D(h)$". The
   reading is K-05's ("Ta-1 reading": that Tal's $\Theta$ holds with one constant for all
   outer functions); Lemma C's lower bound and Corollary C (a) are derived on it, not ruled
   (`ledger/2026-12-09-K-05-chair-2.md`). K-05's verdict on N9 (l. 45): "inner parity of
   every size gets $\log L(h)-O(1)$ (Lemma C, Ta-1 reading)".
6. **The bound of Lemma C read as a depth bound**, l. 675 to 677: "It charges for one
   level, the outer one; it gets the inner level's cost from the easy parity, whose
   iterates are themselves parity (c), so it gives no gain for a second hard level."
7. **Two random levels, formula size**, l. 860 to 865: "Formula size. Filmus, Meir, Tal,
   Thm 8.1, p. 33, with Remark 7.8, p. 31 (K-05-PA 2.15): ... so it gives at most
   $L(h)/O(m^2)$ on the right, less than $L(h)\le L(h\diamond g)$, which restriction
   already gives (Lemma T's argument for formulas). My reading: it gives nothing for two
   random levels. Tal's Lemma 7.1 and GTT need inner parity or majority." Said of: FMT
   Thm 8.1 (the reading); Tal's Lemma 7.1 and Gál, Tal, Trejo Nuñez (the last sentence).
8. **Communication, with relations**, l. 866 to 871: "Wu-4 ...: outer the universal
   relation $U_m$, inner a random $f$ on $n$ bits ... Chukhin and others, Cor. 2, p. 26:3:
   outer $\mathrm{XOR}_m$, inner random, strong composition. Me-1 (K-03b): outer every
   $f$, inner some $g$, strong composition. KM-2 (K-03a): $U_m\diamond U_n$. None has two
   random functions." Said of: Wu-4, Chukhin and others Cor. 2, Me-1, KM-2.
9. **FMT p. 3, AND and OR.** Not in K-05's lists. K-03b l. 463 records that the
   conjecture "holds when either $f$ or $g$ is the AND or the OR function" (no citation
   given); K-05-prior-art l. 617: "stated on p. 3 without a theorem number or a citation in
   that sentence". The referee of K-05 (`ledger/2026-12-09-K-05-auditor-6.md`, m6): "The
   note makes no claim about it".

## Annex B. Not verified

- No source was opened. Every statement about a paper is taken from an audited sheet or
  a ruled note, with its marks. Versions in §5 and Annex A are those the sheets name.
- The one-line steps marked "derived here": Cor. M does not reach $k=2$ ($m>\lfloor
  2\log m\rfloor$ for $m\ge5$); the version of §6 for the pairs of P2 (K-04 Lemma 2, then
  the contradiction step of the proof of Theorem 4, with $\limsup$ in place of $\lim$);
  "no $t$ above $\log n+6$" for threshold 2 in Annex D (divide Theorem 27 by $k$ and let
  $k\to\infty$). Not audited.
- My comparison in §4 of Atom with the step of Lemma 7 is a description of the two
  statements, not an argument about whether one implies the other.
- Annex C: the rows for tests 4 and 6 are my reading of the tests (tests 1 to 4 are taken
  from the root charter, read for their definitions only). The other cells restate the
  files named under the first table. "In no file of Annex A" for test 3 (unique witness)
  and for the completeness of circuit evaluation rests on my search of the permitted
  sheets for those words; it is not a survey.
- "Nine sources" in §3.1 is my count of the distinct sources of the ten entries of M-10
  row LT2.
- What "For it" and the proposal say about $H'$ rests on K-05 Remark 1 (derived,
  audited, not ruled) and on M-10 LT1 col. 8 ("not recorded"); nothing here extends
  Cor. M to $H'$.
- Page count: the body (parts 1 to 6) in the layout of `checks/K-06_pagecount.py`
  (article, 11pt, A4, 2.5 cm margins, tables small); log `checks/K-06_pagecount.log`;
  spare room on page 4 by `checks/K-06_pagespare.py`, about 10 pt. Another layout may
  differ.
