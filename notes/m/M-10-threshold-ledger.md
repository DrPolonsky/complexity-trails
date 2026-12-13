# M-10. The threshold ledger

Builder run 1 (run 271), 13 Dec 2026, branch `run/271-M-10`. Nothing here is audited.
Every statement argued here has the status **derived**. The ledger itself is a
transcription: each cell restates what an audited sheet or a ruled note records, with
the file, the place there, its status and its marks. A cell that no permitted file
fills says "not recorded: to be sourced" and names what would have to be read.

The ledger is evidence for gate E2-1 (`ops/PROTOCOL.md`, "Gates of expedition 2"). It
ranks no form and recommends none: that is the note K-06 and the owner's gate.

## 0. What this note builds on, with status

| File | Status used here |
| --- | --- |
| `notes/m/M-01-allender-koucky-2010.md` (M-01) | sourced, audited (second audit pass); version read: the author copy J-a of the journal version |
| `notes/m/M-02-chen-tell-2019.md` (M-02) | sourced, audited; Chen, Tell read in the ECCC report (the STOC text not opened); Impagliazzo, Paturi, Saks in the journal version |
| `notes/m/M-03-lipton-williams-2013.md` (M-03) | sourced, audited; version read: V2, the authors' copy of the journal version |
| `notes/m/M-04-magnification-sheet-1.md` (M-04) | sourced at the depth "sections", audited; OPS21 in the ToC journal version, OS18 in the ECCC report and the accepted manuscript |
| `notes/m/M-05-magnification-sheet-2.md` (M-05) | sourced, audited; CJW19, CJW20 in their published texts; MMW19 in the authors' copy |
| `notes/m/M-06-chen-et-al-2022-locality.md` (M-06) | sourced, audited; journal version of record |
| `notes/m/M-07-search-superlinear-threshold.md` (M-07) | sourced for transcribed statements, audited (second audit pass); its Tables A, B and the steps marked "mine" are the scout's, derived, and the audit found them correct |
| `notes/m/M-08-constant-depth-and-padding.md` (M-08) | **derived**, audited once (pass), no ruling |
| `notes/m/M-08-prior-art.md` | audited; used only through M-08, with M-08's marks |
| `notes/k/K-02-karchmer-raz-wigderson-1995.md`, `notes/k/K-03a-composition-table-part-1.md`, `notes/k/K-03b-composition-table-part-2.md` | sourced, audited |
| `notes/k/K-04-composition-form.md` (K-04) | **proved** for the statements listed in `ledger/2026-12-09-K-04-chair-2.md`; Lemma 1U and the membership in logspace-uniform $\mathsf{NC}^2$ derived, sketch |
| `notes/k/K-05-oracle-gates-and-the-atom.md` (K-05) | **proved** for the statements listed in `ledger/2026-12-09-K-05-chair-2.md`; Lemma C (lower bound) and Corollary C (a), (b) derived on the Ta-1 reading; Lemma A derived; the display of Section 7 derived |
| `notes/r/R-02-natural-proofs-for-formulas.md` (R-02) | sourced, audited; its items 6 and 7 are a search record, **open at the end** |

Not used: `notes/r/R-01-reach-table.md` (failed its audit); `notes/m/M-11-*`, `M-12-*`,
`M-13-*` (not audited); the seeds of `e2/STATE.md` (N7 to N20 are checked against the
sheets in Section 5, never used); seeds N24 to N34 and `WP-K1.md`.

I opened no source. Every statement about a paper is taken from a sheet, with the sheet's
marks. Where a sheet takes a statement "via" another sheet, I cite both.

## 1. Conventions

**Columns.** The eleven columns of `e2/BOARD.md`, Section 6.1:
1. Separation. 2. Problem. 3. Model, basis, size measure, depth, uniformity.
4. The threshold that would separate, with source and theorem number.
5. The best proved bound in the same model and measure, with source.
6. The gap, in one phrase. 7. The self-reduction or compression that sets the threshold.
8. Local witness: fan-in, size, cost convention; or "none found".
9. Natural-proofs status. 10. Relativization status. 11. Analysis counterpart.

Two further fields per row, asked by the issue: **Kind** of the threshold (size at fixed
depth, depth, size at unbounded depth, or another), and **Amplification** (by
self-reduction, by compression of a sparse or gap problem, by composition, or none).
They are my classing, derived, from what the sheets record.

**Form.** The rows of the target (Section 2) and the seed rows (Section 3) are written as
cards: one numbered field per column. The further rows (Section 4) are compact tables;
there the rule-4 entries of column 3 are given in the cell, and "as in row X" refers to a
row of this note.

**Rule 4** (`ops/PROTOCOL.md`, added rule 4). Column 3 and every bound name the problem,
the model, the basis, the size measure, the depth and the uniformity, or "not stated in
the source" (n.s.) as the sheet has it.

**Same model.** Column 5 holds a bound only when the sheet records it for the same model
and the same measure as column 4. Where the sheet records a bound only for another
problem in that model, column 5 says so, and column 6 says "no gap stated for this
problem". Where the sheet records a bound only in another model, column 6 says so and
states no gap.

**Marks carried from the sheets.** "As the paper reports" (a statement of a paper about
other papers, not sourced); "scout's reading" or "scout's remark" (a scout's
interpretation, audited with its sheet but not a statement of the source); "unrefereed";
"slides"; "version read: ..."; a recorded doubt. A mark "derived here" is mine.

**Notation.** As in the opening paragraph of `e2/STATE.md` and K-04, Section 1.1:
$D(f)$ is the least depth of a circuit of fan-in 2 over $\{\wedge,\vee\}$ with literals
and constants at the leaves, depth the largest number of gates on a path; $L(f)$ the
least number of leaves of a De Morgan formula. $\log=\log_2$. $\ell=\log N$,
$\lambda=\log\log N$. $f\diamond g$ is composition with the outer function first (K-04,
1.2).

**Column 11** is the analysis counterpart. It waits for issue P-03 in every row.

## 2. The target: $\mathsf{NC}^1$ against $\mathsf P$

Every form that the sheets record or the proved notes give. Rows A1 to A7. A summary of
what is proved, derived and open per form closes the section (2.8).

### 2.0 Claim D1: what is proved for the problem of the composition form (derived here)

This claim fills column 5 of row A1. It combines statements of K-04 and K-05 that the
rulings list as proved, and, for part (b), one statement that is derived on the Ta-1
reading (K-05, Section 5.3).

**Claim D1.** Let $T_N=T^{\mathrm{P2}}_N$ (K-04, 1.4), with $m=m_2(N)$, $k=k_2(N)$, for
$N\ge128$.

(a) $D(T_N)\ge k\log m>\log N-\log\log N-2$.

(b) On the Ta-1 reading, with the constant $c_1>0$ of that reading:
$$D(T_N)\ \ge\ m-1-\log\big(4+\log(m+1)\big)+2(k-1)\log m+\log c_1
\ >\ 3\log N-5\log\log N-7-\log\big(4+\log(\log N+1)\big)+\log c_1 .$$
So $D(T_N)\ge(3-o(1))\log N$ on that reading.

*Proof.* (a) Let $h=\oplus_m$; it depends on all $m$ variables. K-04 Lemma 2 (proved):
$D(T_N)\ge D(h^{\diamond k})$. K-05 Lemma O0 (a) (proved): $D(f)\ge D_{h,w}(f)$ for every
$w\ge0$. K-05 Lemma O1 (b) (proved) with $w=\lceil\log m\rceil\ge\log m$:
$D_{h,w}(h^{\diamond k})\ge k\log m$. K-04 Lemma P2 (3) (proved):
$k\log m>\ell-\lambda-2$.
(b) Choose the tables $\tau_1$ = the table of $h$, where $h$ on $m$ bits is the function
of K-05 Lemma F (a) (proved), and $\tau_2=\dots=\tau_k$ = the table of $\oplus_m$. K-04
Lemma 2: $D(T_N)\ge D(h\diamond\oplus_m^{\diamond(k-1)})$. K-05 Corollary C (c) (proved)
with K-04 Lemma A (proved): $\oplus_m^{\diamond(k-1)}=\oplus_{m^{k-1}}$, so the function is
$h\diamond\oplus_{m^{k-1}}$ (for $k=1$ read it as $h$; the bound below still holds, since
then $2(k-1)\log m=0$ and $D(h)\ge\log L(h)$ by K-05 Lemma D). K-05 Lemma C, first
display (derived, **Ta-1 reading**): $D(h\diamond\oplus_{m'})\ge\log L(h)+2\log
m'+\log c_1$ for non-constant $h$; here $m'=m^{k-1}$. Lemma F (a):
$L(h)\ge(2^m-1)/(4+\log(m+1))$, so $\log L(h)\ge m-1-\log(4+\log(m+1))$, as in the proof
of K-05 Corollary C (a); $h$ is not constant since $L(h)\ge2$ for $m\ge3$ (same proof).
This gives the first inequality. For the second: K-04 Lemma P2 (3), (4): $m\ge\ell-\lambda-2$
and $k\log m>\ell-\lambda-2$; and $\log m\le\log L\le\lambda$ (K-04 Lemma P2, proof), and
$m+1\le\ell+1$. So the middle term exceeds
$(\ell-\lambda-2)-1-\log(4+\log(\ell+1))+2(\ell-\lambda-2)-2\lambda+\log c_1$, which is the
right side. $\square$

*Computed.* `checks/M-10_tn_bounds.py` checks the two real inequalities (a) and (b),
without the term $\log c_1$, for every $N$ in $[128,2^{16}]$ and for $N=2^j-1,2^j,2^j+1$,
$7\le j\le4000$: 77390 cases, all hold; smallest margins $0.0086$ for (a) and $0.139$ for
(b). It prints $k\log m/\ell$ and the middle term of (b) over $\ell$: at $N=2^{4000}$ they
are $0.9988$ and $2.9873$. Log: `checks/M-10_tn_bounds.log`. The script checks the
arithmetic only; the lemmas it rests on are those named in the proof.

*What D1 is not.* (b) rests on one hard level and $k-1$ parity levels. K-05, Section 5.3,
says (Ta-1 reading) that the cubic bound charges for one level, the outer one, and gets
the inner cost from the parity, "whose iterates are themselves parity", so "it gives no
gain for a second hard level". D1 (b) is that statement applied to $T_N$, nothing more.
Averaged over the $k$ levels (K-04, Section 9), (b) is about $3\log m$ per level and (a)
is $\log m$ per level; the threshold of row A1 asks for $\omega(\log m)$.

### Row A1. The composition form (K-04)

1. **Separation.** $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$. K-04 Theorem 4,
   item 3: **proved** (ruling `2026-12-09-K-04-chair-2.md`), as a conditional statement
   on $H'(t)$; whether $H'(t)$ holds for any $t$ with $t(m)/\log m\to\infty$ is open
   (same ruling, "Not proved").
2. **Problem.** $T=T^{\mathrm{P2}}$: on input length $N\ge128$,
   $T_N(z)=(h_{\tau_1}\diamond\dots\diamond h_{\tau_k})(x)$, with the $k$ tables
   $\tau_i\in\{0,1\}^{2^m}$ and $x\in\{0,1\}^{m^k}$ read from $z$, the last
   $N-n(m,k)$ bits ignored; $m=m_2(N)=L-\lceil\log L\rceil$, $L=\lfloor\log N\rfloor$,
   $k=k_2(N)=\max\{j:m^j\le2^{L-1}\}$ (K-04, 1.3, 1.4). $T\in\mathsf P$ (Theorem 4 item
   2, direct algorithm): proved. $T$ in logspace-uniform $\mathsf{NC}^2$, size
   $\le\frac32N^2$, depth $\le\log^2N$: derived, sketch (Lemma 1U; K-04, Section 9).
3. **Model.** Circuits of fan-in 2 over $\{\wedge,\vee\}$; literals and constants at the
   leaves; fan-out unbounded. Measure: depth $D$ (gates on the longest path); size
   unbounded (the lower bound holds for every size). $D$ is within $+1$ of the depth
   with NOT gates counted and within a factor 2 of the depth over all binary gates
   (K-04 Lemma 0 (b), (c), proved). Lower bounds non-uniform.
4. **Threshold.** $H'(t)$: there is $m_0$ such that for every $m\ge m_0$ and every
   $k\ge1$ there are $h_1,\dots,h_k$ on $m$ bits with
   $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$ (K-04, 1.5). If $H'(t)$ holds and
   $t(m)/\log m\to\infty$, then $D(T_N)/\log N\to\infty$ and $T\notin\mathsf{NC}^1/\mathrm{poly}$
   (K-04 Theorem 4; proved). The exact per-level threshold (K-04 Prop. 5, proved): if
   $t(m)\ge C\log m$ for $m\ge m_C$, then $D(T_N)\ge C(\log N-\log\log N-2)$ for every
   $N\ge128$ with $m_2(N)\ge\max(m_0,m_C)$ (5a); if $t(m)\le C\log m$ for all $m\ge2$,
   no $T_{m,k}$ that fits into $N$ bits gets more than $C\log N$ from $H'(t)$ (5b, the
   ceiling of the route). A sufficient condition per level: K-04 Lemma 7 (proved), for
   $H(t)$ with one $h$ (the induction $D(h\diamond g)\ge D(g)+t(m)$ for $g=h^{\diamond j}$,
   with $D(h)\ge t(m)$).
5. **Best proved, same problem, model and measure.** Claim D1 (derived here, from proved
   statements): $D(T_N)>\log N-\log\log N-2$ for every $N\ge128$; on the Ta-1 reading
   $D(T_N)\ge3\log N-O(\log\log N)$. Per level, from the proved notes: $D(h^{\diamond k})\ge
   k\log m$ for $h$ depending on all variables (K-05 Lemma O1 (b) with O0 (a), proved);
   $D(h\diamond g)\ge\max(D(h),D(g))$ for non-constant $h,g$ (K-05 Lemma T, proved), so
   a gain $\omega(\log m)$ over $D(g)$ whenever $D(g)\le D(h)-\omega(\log m)$ (Lemma
   T$'$, proved, with K-05 Section 6); for two independent random levels, gain 0 only
   (K-05, Section 7, derived; the case is open in the sheets); adversary bounds certify
   at most $2\log m$ per level (K-05 Lemma A, derived, one definition without a source).
   **For other functions, same model:** $(3-o(1))\log n$, the state of the art for depth
   "not improved except for the lower-order terms", as de Rezende and others p. 3, Meir
   p. 3 and Wu p. 3 report it (K-03b, row "dR p. 3; Me p. 3; Wu p. 3"; as the papers
   report). In print it is a formula-size bound, $L(A)=\Omega(n^3/((\log n)^{7/2}(\log\log
   n)^3))$ for Andreev's function (Håstad Thm 8.1, p. 16) and
   $\Omega(n^3/(\log^2n\log\log n))$ (Tal Thm 7.2, revision 1); the depth form is a
   scout's remark (K-03a, 5.1).
6. **Gap.** From $\Theta(\log N)$ (proved: $(1-o(1))\log N$; on the Ta-1 reading
   $(3-o(1))\log N$) to $\omega(\log N)$; per level, from $O(\log m)$ to $\omega(\log m)$
   for every number $k$ of levels.
7. **What sets the threshold.** Composition. Fixing the tables of $T_{m,k}$ is a
   restriction to any iterated composition (K-04 Lemma 2, proved), and with
   $m\approx\log N$, $k\approx\log N/\log\log N$ (Lemma P2) a per-level gain $t(m)$
   becomes $k\,t(m)$ in total. No self-reduction of $T$ is used.
8. **Local witness.** K-05 Lemma O1 (proved): with gates for $h$ of fan-in $m$, each
   charged an additive depth $w$ (K-05, 1.1), $D_{h,w}(h^{\diamond k})\le kw$; with
   $w=\lceil\log m\rceil$, $k\log m\le D_{h,w}(h^{\diamond k})\le k\lceil\log m\rceil$, and
   under P2 $k\lceil\log m\rceil<(1+\frac1{\log m})\log N$ (Lemma O3, proved). Fan-in
   $m\le\log N$; one gate per inner node of the tree, $\frac{m^k-1}{m-1}$ gates; $k$
   on every path. Consequence (K-05 Lemma M, Corollary M, proved): a depth bound robust
   against gates of fan-in $\lfloor\log n\rfloor$ charged $c\log\log n$ (N8's case of
   Definition R) certifies $H(t)$ only if $t(m)\le c(1+\log m)$ for large $m$. Cost
   convention: an additive depth charge per oracle gate; Definition 11 of Chen and
   others has no charge (M-06, 1.1, 6; K-05, 4.3). Limits of the record: Corollary M is
   stated for $H(t)$, one function at all levels, and for methods robust against gates
   for one function at a time; for $H'(t)$ with $k$ distinct functions the witness
   needs gates for $k$ functions ($D_{\{h_i\},w}$, K-05 1.1); whether Corollary M
   extends to $H'$ is not recorded.
9. **Natural proofs.** For a proved bound through the communication task of a function:
   "none for a proved bound" (R-02, Section 6, row "Bounds through the communication
   task"). On the KRW route (a conjectured route): Gavinsky, Meir, Weinstein, Wigderson
   p. 115 and footnote 4, the argument "does not seem to fall into the framework of
   'natural proofs'", it "seems" to violate largeness; Ignatiev, Mihajlin, Smal p. 2;
   Mihajlin, Smal p. 38:2 (R-02, Section 6; as R-02 records them). R-02's items 6 and 7
   are a search record, **open at the end**. Against $\mathsf{NC}^1$ in general:
   Naor, Reingold p. 6, if generalized Diffie-Hellman holds against subexponential
   adversaries, "there are no Natural Proofs for separating $TC^0$ from $P/poly$"
   (R-02, Section 5). Derived here, one step: a property useful against
   $\mathsf{NC}^1/\mathrm{poly}$ is useful against $\mathsf{TC}^0$ if
   $\mathsf{TC}^0\subseteq\mathsf{NC}^1/\mathrm{poly}$; that inclusion is not recorded in
   the permitted files (to be sourced).
10. **Relativization.** Not stated in the sheets for this form.
11. **Analysis counterpart.** Waits for P-03.

**Kind:** depth, per level of composition. **Amplification:** by composition.

### Row A2. The composition forms in print (depth, through communication)

The forms that M-07, Table A, records with the class "(c) depth", each a printed
implication from a composition hypothesis to a separation. M-07 takes them "via
K-04-prior-art" (audited) or reads them itself. Status of each: sourced, as M-07
records it; M-07's column "Step to a separation of $\mathsf P$" is the scout's where
not marked "printed".

| # (M-07) | Source, place | Problem; model | Hypothesis | Conclusion as recorded | Step to $\mathsf P\not\subseteq\mathsf{NC}^1$ |
| --- | --- | --- | --- | --- | --- |
| A8 | Cook, Mertz, cm25, Thm 1.4 p. 3, Lemma 6.3 p. 17, Thm 6.5 p. 20 (version read: cm25, author copy of the journal version) | $\mathrm{TreeEval}_{2,d,h}$, in $\mathsf L$ (Thm 6.4); fan-in-2 formulas over AND, OR, NOT; depth; non-uniform formulas | Conj. 6.1: for large $n_1,n_2$, every $g_1$ and at least $2/3$ of $g_2$: $\mathrm{depth}(g_1\circ g_2)\ge\mathrm{depth}(g_1)+\mathrm{depth}(g_2)-O(1)$; "any weakening which implies that $\mathrm{TreeEval}_{2,d,h}$ requires superlogarithmic formula depth is sufficient" (p. 20) | $\mathsf L\not\subseteq\mathsf{NC}^1$; a function in $\mathsf L$ needing depth $\Omega(\log^2n/\log\log n)$ | $\mathsf L\subseteq\mathsf P$ (M-07: scout's; the source itself relates KRW to $\mathsf P\not\subseteq\mathsf{NC}^1$, pp. 2, 4) |
| A9 | Karchmer, Raz, Wigderson 1995, journal p. 197 (via K-02, K-04-prior-art 2.0) | the composition functions of K-02; depth through KW games | hypotheses C and D of KRW (K-02, Section 2) | "a separation between non-uniform $\mathsf{NC}^1$ and uniform $\mathsf{NC}^2$" | $\mathsf{NC}^2\subseteq\mathsf P$ (scout's) |
| A10 | Meir 2020, Prop. 2.9, Thm 2.6, ECCC rev. 2 (via K-04-prior-art 2.1) | $\mathit{IMUX}_{n,d}$, "a function in $\mathbf P$"; depth via $C(KW)$ | Conj. 2.8: $C(KW_{f\circ(g_1,\dots,g_m)})\ge C(KW_f)+\omega(\log n)$; or Conj. 2.5 | $\mathsf P\not\subseteq\mathsf{NC}^1$ | printed |
| A11 | Gavinsky, Meir, Weinstein, Wigderson, ECCC rev. 11, p. 2 fn. 3, p. 3 (via K-04-prior-art 2.3) | iterated composition of a random $f$ on $\log n$ bits; fan-in-2 circuits; non-uniform $\mathsf{NC}^1$ | $D(g\diamond f)\ge\varepsilon D(g)+D(f)$ or $D(g\diamond f)\ge D(g)+\varepsilon D(f)$ | $\mathsf P\not\subseteq\mathsf{NC}^1$ | printed |
| A12 | Mihajlin, Smal 2021, Thm 12, p. 38:5 (via K-04-prior-art 3) | $h_{\log n}$, in $\mathbf P$; De Morgan formulas | Conj. 11 (XOR-KRW) | depth $\Omega(\log^2N)$ for a function in $\mathbf P$ | depth $\omega(\log N)$ excludes $\mathsf{NC}^1$ (scout's) |
| A16 | Edmonds, Impagliazzo, Rudich, Sgall, author copy 8 Aug 2000, abstract and p. 2 (via K-04-prior-art 2.2) | Iterated Multiplexor, $k=\log n$, $d=\log n/\log\log n$, "can easily be seen to be in $\mathsf{AC}^1$"; bounded fan-in $\wedge,\vee,\neg$; uniformity n.s. | depth roughly additive under composition | would separate $\mathsf{AC}^1$ from $\mathsf{NC}^1$ | $\mathsf{AC}^1\subseteq\mathsf P$ (scout's) |
| A17 | Koroth, Meir 2018, p. 48:5 (via K-04-prior-art 2.5) | KRW variants; depth of fan-in-2 circuits of AND, OR, NOT | inner random and outer arbitrary; or outer random and inner arbitrary | the former suffices for $\mathsf P\not\subseteq\mathsf{NC}^1$; the latter also implies $\mathsf P\ne\mathsf{NC}^1$ | printed |
| A18 | Meir 2025, arXiv v5, Conj. 1.2, Prop. 1.3, p. 3 (via K-04-prior-art 2.6) | weak KRW; depth of fan-in-2 circuits | for every non-constant $f$ on $m$ bits and every $n$ some $g$ on $n$ bits with $D(f\diamond g)\ge D(f)+n-O(\log(m\cdot n))$ | $\mathsf P\not\subseteq\mathsf{NC}^1$ ("folklore"; no proof in the passage) | printed |
| A19 | de Rezende, Meir, Nordström, Pitassi, Robere, arXiv v3, p. 5 (via K-04-prior-art 2.7) | $KW_f\diamond\mathrm{MUX}$; depth of fan-in-2 circuits | a KRW variant for $KW_f\diamond\mathrm{MUX}$, every non-constant $f$ | $\mathsf P\not\subseteq\mathsf{NC}^1$ | printed |
| A20 | Mihajlin, Smal 2021, p. 38:2 (via K-04-prior-art 2.4) | $h(f,x)=(f\diamond\dots\diamond f)(x)$, $\log n/\log\log n$ copies, one table, $h\in\mathsf P$ ("not hard to see"); De Morgan formulas, depth | Conj. 2 (KRW), or $D(f\diamond g)\ge D(f)+\epsilon D(g)$ or $\ge\epsilon D(f)+D(g)$ | $h\notin\mathsf{NC}^1$ | printed |

Columns 5 to 10 for these rows: as row A1, columns 5 to 10, with two differences. Column
5: for none of these problems does a permitted file record a proved depth bound of its
own; the record for other functions is as in A1, column 5. Column 9: the KRW-route
sentences of A1, column 9, are about these routes. **Kind:** depth (composition).
**Amplification:** by composition. Column 11: waits for P-03.

The ruled comparison of the composition form A1 with K-02 is K-04, Section 10; the
search for it in print is K-04, Section 11 (audited scout note `K-04-prior-art.md`). I
add nothing to them.

### Row A3. The constant-depth form (M-08, S-D)

1. **Separation.** $f\notin\mathsf{NC}^1/\mathrm{poly}$; with $f\in\mathsf P$,
   $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$. Derived (M-08, audited once,
   pass, no ruling).
2. **Problem.** Any family $f=(f_n)$. The separation needs $f\in\mathsf P$; the
   implication does not use it, and without it the hypothesis is met by counting (M-08
   Remark B5, derived).
3. **Model.** Hypothesis: model U of M-08: unbounded fan-in $\wedge,\vee$, negations
   only at the leaves, constants allowed; size $s_d$ = number of gates; depth $d$ = gates
   on the longest path, the output counted; non-uniform. Conclusion: model F (fan-in 2,
   as row A1) or F$'$ (all of $B_2$, every gate counted), depth $c\log n$, non-uniform
   (M-08, Section 1).
4. **Threshold.** M-08 Corollary B2: for $(\varepsilon_d)_{d\ge2}$ positive, if for
   every $d\ge2$, $s_d(f_n)\ge\exp(n^{\varepsilon_d})$ for infinitely many $n$, and
   $\sup_d d\,\varepsilon_d=\infty$, then $f\notin\mathsf{NC}^1/\mathrm{poly}$. Exact form,
   Corollary B1: if for every $c>0$ there are $d\ge2$ and infinitely many $n$ with
   $s_d(f_n)>((d-1)n^c+1)\,2^{2n^{c/(d-1)}}$, then $f\notin\mathsf{NC}^1/\mathrm{poly}$.
   Both derived (M-08), from Theorem A and Corollary A1 (depth reduction with constants;
   derived, tested by `checks/M-08_depth_reduction.py`).
5. **Best proved, same model and measure.** Parity: Håstad 1986 Thm 1 (KTH author copy
   p. 10; the 1989 text; read depth "sections"; sourced via `M-08-prior-art.md` §4.1):
   no depth-$k$ parity circuits of size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$ for $n>n_0^k$;
   in the form of column 4 this is every $\varepsilon_d<1/(d-1)$, and
   $\varepsilon_d=1/(d-1)$ is false for parity (M-08, Section 4, items 1, 2; derived).
   Functions in $\mathsf P$: CLMZ26 Revision 1 Theorems 1.1, 1.2 and LZ26 v1 Theorem 1.1
   (**unrefereed** preprints of Oct to Dec 2026; CLMZ26 Revision 1 merges LZ26):
   $2^{\Omega((n\log n)^{1/(d-1)})}$ for every fixed $d\ge3$, which is
   $\varepsilon_d=1/(d-1)$ exactly (M-08, Section 4, item 3; derived arithmetic).
6. **Gap.** Needed $\sup_d(d-1)\varepsilon_d=\infty$; proved $(d-1)\varepsilon_d<1$
   (refereed, parity) or $=1$ (unrefereed, $d\ge3$). With $\sup_d(d-1)\varepsilon_d=M<\infty$
   the route gives only $D'(f_n)\ge(M'-o(1))\log n$ for every $M'<M$ (Proposition B3);
   with all $(d-1)\varepsilon_d<1$ it gives nothing (Remark B4: parity meets every such
   hypothesis and is in $\mathsf{NC}^1/\mathrm{poly}$); for $1<M<\infty$ not determined
   (M-08, Section 0).
7. **What sets the threshold.** A simulation, not an amplification: the depth reduction
   of Theorem A (blocks of $\lceil D/r\rceil$ layers of a depth-$D$ circuit replaced by
   depth-two circuits) puts $\mathsf{NC}^1/\mathrm{poly}$ into depth $d$ with size
   $((d-1)n^c+1)2^{2n^{c/(d-1)}}$ (Proposition B). No self-reduction, compression or
   composition.
8. **Local witness.** None found in the sheets.
9. **Natural proofs.** For the threshold: not stated in the sheets. For the proved bounds
   of column 5: Carmosino, Impagliazzo, Kabanets, Kolokolova, Section 1.3, p. 10:6, list
   "parity not in $\mathsf{AC}^0$" among results that "belong to the natural proofs
   framework"; Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman list the random-restriction
   bounds for $\mathsf{AC}^0$ (Håstad 1986 among them) among those from which they extract
   compression (R-02, Section 6; as R-02 records). The 2026 preprints: not recorded.
10. **Relativization.** Not stated in the sheets.
11. Waits for P-03.

**Kind:** size at fixed depth, for every depth, with an exponent that must grow with the
depth. **Amplification:** none (a simulation).

### Row A4. The padding form (M-08, S-pad)

1. **Separation.** $A$ has no De Morgan formulas of polynomial size; with $A\in\mathsf P$
   (Lemma P (d): then $\mathrm{pad}_CA\in\mathsf P$), a language of $\mathsf P$ without
   polynomial-size De Morgan formulas. Derived (M-08, audited once). The step to
   $\mathsf P\not\subseteq\mathsf{NC}^1$ needs that $\mathsf{NC}^1/\mathrm{poly}$ equals
   polynomial-size formulas: not recorded in the permitted files; to be sourced (K-04
   Prop. 5 remark; M-08, Section 2.4, row FPS).
2. **Problem.** $\mathrm{pad}_C(A)=\{x\,0^{|x|^C-|x|}:x\in A\}$, $C\ge1$ an integer;
   slices constant 0 at lengths not of the form $n^C$ (M-08, Section 5).
3. **Model.** De Morgan formulas: fan-in-2 $\wedge,\vee$, literals and constants at the
   leaves; size $L$ = number of leaves; depth unbounded; non-uniform.
4. **Threshold.** M-08 Proposition P2: for every $\varepsilon>0$, "for every $C$,
   $L(\mathrm{pad}_CA,N)\ge N^{1+\varepsilon}$ for infinitely many $N$" is equivalent to
   "$A$ has no De Morgan formulas of polynomial size" (also with "all large"). Derived.
5. **Best proved, same problem and model.** $\max(L(A,n),N-n)\le L(\mathrm{pad}_CA,N)\le
   L(A,n)+N-n$ for $N=n^C$, $A_n\not\equiv0$ (Lemma P; derived; computed for $n=2$,
   $C=2$ by `checks/M-08_padding.py`). For explicit functions in $\mathsf P$, same model
   and measure: $N^{3-o(1)}$, OPS21 Table 1, citing [20, 58, 17] (M-04, row OPS-6; as the
   paper reports): another problem.
6. **Gap.** None in the usual sense: the threshold quantifies over all $C$ and is
   equivalent to the separation itself. For one fixed $C$, a bound $N^{1+\varepsilon}$ is
   a polynomial bound of degree about $C(1+\varepsilon)$ on $A$ (M-08, Section 5).
7. **What sets the threshold.** Padding; no computation by the weak model beyond a
   conjunction with literals (M-08, Section 5). M-08 calls the further words of the seed
   "a reading", not a theorem.
8. **Local witness.** None found in the sheets.
9. **Natural proofs.** Not stated in the sheets for this form.
10. **Relativization.** Not stated in the sheets.
11. Waits for P-03.

**Kind:** size at unbounded depth (formula size). **Amplification:** none (padding).

### Row A5. The form found by M-07: Allender, Koucký, Theorem 4.5 (a neighbouring separation)

1. **Separation.** Printed: the contrapositive paragraph of Theorem 4.5 concludes
   $\mathsf{NC}^1\ne\mathsf{NL}$, which holds outright for non-uniform $\mathsf{NC}^1$
   and so does not carry the result (M-07, 2.1a step 3, the scout's). The contraposition
   of Theorem 4.5 itself gives $\mathsf{NL}\not\subseteq\mathsf{NC}^1$ (non-uniform):
   **the neighbouring separation**. The step to $\mathsf P\not\subseteq\mathsf{NC}^1$,
   non-uniform and uniform, is the scout's (M-07, 2.1a steps 4 to 7, derived; the
   second audit found the steps correct).
2. **Problem.** $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$: the product of $n$ Boolean
   $d\times d$ matrices, $d=2^{\sqrt{\log n}}$, $d^2$ output bits; $n$ counts matrices;
   input length $N=n\cdot2^{2\sqrt{\log n}}=n^{1+o(1)}$ (M-07, Section 5). Membership in
   $\mathsf P$: the scout's.
3. **Model.** $\mathsf{NC}^1$ circuits: fan-in-2 AND, OR, unary NOT; size = wires;
   depth $O(\log n)$, every constant $c$ in $c\log n$; non-uniform (J pp. 14:5, 14:7; M-07
   2.1a step 1).
4. **Threshold.** "If for some $\varepsilon>0$ $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$
   requires $\mathsf{NC}^1$ circuits of size $\Omega(n^{1+\varepsilon})$" (Allender,
   Koucký 2010, Theorem 4.5 and the paragraph after it, J p. 14:23; sourced, read in the
   published text J on a page image, M-07 Section 5). Earlier versions E0 Thm 14 and E1
   Thm 15: threshold $\Omega(n^2)$ (M-07 Section 5; M-01, Section 0). In $N$ the threshold
   is $N^{1+\varepsilon-o(1)}$ (M-07, Section 5, the scout's).
5. **Best proved, same model and measure.** Not stated in the source: no lower bound for
   BIMM or IMM against $\mathsf{NC}^1$ circuits (M-07, 5.3; the audit found none either).
   Another problem and uniform: SAT has no logspace-uniform $\mathsf{NC}^1$ circuits of
   size $n^{1+o(1)}$ (Fortnow, as AK10 reports, p. 14:4; M-01, Section 5).
6. **Gap.** No gap stated for this problem.
7. **What sets the threshold.** Self-reduction: $\mathrm{BIMM}_{n,d}$ is downward
   self-reducible by a reduction of size $O(nd^2)$ with $O(n)$ oracle gates (AK10 Prop.
   3.10, p. 19; the clause says "Similarly ... by a reduction", without "pure" and
   without "Dlogtime-uniform"; M-01, Section 3). The proof of Theorem 4.5 uses its
   hypothesis $\mathsf{NL}\subseteq\mathsf{NC}^1$ only to get circuits of size $O(n^k)$
   for $\mathrm{BIMM}_{n,n}$ (M-07, 2.1a, the scout's reading of the proof).
8. **Local witness.** None found in the sheets for BIMM: M-06 Table 2B gives local
   circuits for BFE, $W_{S_5}$, W5-STCONN [3] and for CircEval [39], not for BIMM. The
   oracle circuit of Prop. 3.10 has $O(n)$ oracle gates for
   $\mathrm{BIMM}_{\ell,d}$, $\ell\le n^{\varepsilon}$ (M-01, Section 3); its depth and its
   cost convention are not recorded: to be sourced.
9. **Natural proofs.** Not stated in the sheets for this problem.
10. **Relativization.** Not stated in the sheets.
11. Waits for P-03.

Caveat printed with the theorem: it "is for $\mathsf{NC}^1$ *circuit* size; it does not
seem to translate into a useful statement about *formula* size" (J p. 14:23; M-07,
Section 5). **Kind:** size at fixed depth (logarithmic depth; size in wires).
**Amplification:** by self-reduction.

### Rows A6 and A7. Allender, Koucký, Theorems 4.6 and 4.7, the $\mathsf{NC}^1$ parts

Fixed-polynomial thresholds. Sourced (J pp. 14:23, 14:24, page images; M-07 2.1a; M-01
Section 3). Model as row A5 ($\mathsf{NC}^1$ circuits, fan-in-2 AND, OR, NOT, wires,
depth $O(\log n)$, non-uniform). $c_{CRR}$ is a universal constant, estimated $<10$
(M-01, Section 3).

| | A6 | A7 |
| --- | --- | --- |
| 1 | $\#\mathsf L\not\subseteq\mathsf{NC}^1$ (the reading of "separate" is the scout's); $\mathsf P\not\subseteq\mathsf{NC}^1$ derived (M-07 2.1a) | $\mathsf{GapNC}^1\not\subseteq\mathsf{NC}^1$ (contraposition, the scout's); $\mathrm{IMM}_{n,3,n}\notin\mathsf{NC}^1$ by completeness under $\le_m^{\mathsf{AC}^0}$ (printed, proof p. 14:24); $\mathsf P\not\subseteq\mathsf{NC}^1$ derived (M-07 2.1a) |
| 2 | $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$: product of $n$ matrices of dimension $2^{\sqrt{\log n}}$, non-negative $n$-bit integer entries | $\mathrm{IMM}_{n,3,n}$: product of $n$ matrices of dimension 3, non-negative $n$-bit integer entries |
| 3 | as A5 | as A5 |
| 4 | a lower bound $\omega(n^{2c_{CRR}+4})$ on the size of $\mathsf{NC}^1$ circuits (Thm 4.6, "Similarly for $\mathsf{NC}^1$", p. 14:24) | no $\mathsf{NC}^1$ circuits of size $O(n^{2c_{CRR}+3})$ (Thm 4.7, an equivalence, p. 14:24) |
| 5 | not stated in the source (M-07, 5.3) | not stated in the source; the source reports the conjecture that $\mathsf{GapNC}^1$ coincides with $\mathsf{NC}^1$ (p. 14:24), under which the threshold is false (M-07, 2.1a, the scout's) |
| 6 | no gap stated | no gap stated |
| 7 | the $\mathsf{TC}^0$ reduction of IMM (Lemma 3.11: not pure; size $O(d(n)^2n^{3+2c_{CRR}})$, $O(n^3)$ oracle gates; M-01 Section 3) | as A6 |
| 8 | none found in the sheets | none found in the sheets |
| 9 | not stated in the sheets | not stated in the sheets |
| 10 | not stated in the sheets | not stated in the sheets |
| 11 | waits for P-03 | waits for P-03 |
| Kind | size at fixed depth (logarithmic), a fixed polynomial | the same |
| Amplification | self-reduction | self-reduction |

### 2.8 Summary for the target: what is proved, derived and open

| Form | Separation it is for | Proved | Derived | Open |
| --- | --- | --- | --- | --- |
| A1 composition (K-04) | $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$ | the implication $H'(t)$, $t/\log m\to\infty$ $\Rightarrow$ $T\notin\mathsf{NC}^1/\mathrm{poly}$, $T\in\mathsf P$; the per-level threshold and the ceiling of the route (Prop. 5); the local witness and the limit for robust methods (K-05 O1, O3, M, Cor. M) | $T$ in logspace-uniform $\mathsf{NC}^2$ (sketch); Claim D1 here; Ta-1-reading statements of K-05 | $H'(t)$ for any $t$ with $t(m)/\log m\to\infty$; any per-level gain above $O(\log m)$ for $k\ge3$ hard levels; Atom$(t)$ for any $t\ge1$ (K-05, Section 7) |
| A2 composition in print | $\mathsf P\not\subseteq\mathsf{NC}^1$; $\mathsf L\not\subseteq\mathsf{NC}^1$; $\mathsf{AC}^1$ against $\mathsf{NC}^1$; non-uniform $\mathsf{NC}^1$ against uniform $\mathsf{NC}^2$ | the implications as printed (sourced, via M-07 and K-04-prior-art) | the steps marked "scout's" in M-07 Table A | every hypothesis (KRW and its variants) |
| A3 constant depth (M-08) | $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$ for $f\in\mathsf P$ | the bounds of column 5 (Håstad, sourced via the scout's note; 2026 preprints unrefereed) | the implication (Cor. B1, B2), the exponent analysis (Section 4), Prop. B3 (audited once, no ruling) | $\sup_d(d-1)\varepsilon_d=\infty$ for any $f\in\mathsf P$; the case $1<M<\infty$ |
| A4 padding (M-08) | no polynomial-size De Morgan formulas for a language of $\mathsf P$ | nothing beyond the sheets | Lemma P, Prop. P2 (audited once, no ruling) | the separation itself (P2 is an equivalence); the step to $\mathsf{NC}^1$ (to be sourced) |
| A5 Thm 4.5 (M-07) | printed: $\mathsf{NL}$ against $\mathsf{NC}^1$ | the theorem and its threshold (sourced, J p. 14:23) | the step to $\mathsf P\not\subseteq\mathsf{NC}^1$ (M-07 2.1a, audited) | any lower bound for BIMM against $\mathsf{NC}^1$ circuits; the threshold itself |
| A6, A7 Thms 4.6, 4.7 | $\#\mathsf L$, $\mathsf{GapNC}^1$ against $\mathsf{NC}^1$ | the theorems (sourced) | the steps to $\mathsf P$ | the thresholds (fixed polynomials) |

Forms for neighbouring separations with the conclusion about $\mathsf{NP}$, $\oplus\mathsf P$
or $\mathsf{EXP}$ against $\mathsf{NC}^1$ (MMW19 Thm 1.4 bullet 2, Thm 1.7 bullets 3 and
6; CJW20 Thms 1.3, 1.4; OPS21 Thm 1.1; Chen and others, frontiers B to E) are rows B9,
B12 and B13 below. Lipton, Williams (size at depth $n^{1-\delta}$, conclusion
$\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$, which contains the target) is row B8.

## 3. The seed rows of `e2/BOARD.md` 6.1, corrected against the sheets

Seed row 2 ($\mathsf{NC}^1$ against $\mathsf P$, $T_{m,k}$) is row A1; seed row 3
($\mathsf{NC}^1$ against $\mathsf P$, unbounded fan-in) is row A3. The other five seed
rows follow. Seed row 1 splits into two rows (B1, B2), since its two thresholds are in two
models. Seed row 5 splits into one row per model (B9a to B9c). The corrections are listed
in Section 5.

### Row B1. $\mathsf{TC}^0$ (majority gates) against $\mathsf{NC}^1$: Allender, Koucký, Corollary 4.3 (1)

1. **Separation.** $\mathsf{TC}^0\ne\mathsf{NC}^1$; the same with $\mathsf{ACC}^0$ or
   $\mathsf{CC}^0$ in place of $\mathsf{TC}^0$. The paper says these are equivalences, by
   completeness (J-a p. 21). Sourced (M-01, Section 2; version read J-a; the published
   text compared in M-12, not audited, not used).
2. **Problem.** W5-STCONN (the product of $5\times5$ Boolean matrices), BFE, or
   $W_{S_5}$. BFE is the balanced formula value problem over $\{\wedge,\vee,\oplus\}$ with
   constant leaves and labels in a fixed recursive order (J-a pp. 8 to 9); the paper does
   not know linear-size strong downward self-reductions for general formula evaluation
   (p. 9) (M-01, Section 3).
3. **Model.** $\mathsf{TC}^0$ as defined on J-a p. 6: unbounded fan-in MAJ gates and
   unary NOT gates, constant depth, polynomial size; size = wires (p. 5); depth: every
   constant (the scout's reading of "requires": every circuit family of the class, of
   any constant depth, one $\varepsilon$; supported by p. 3 and the abstract); non-uniform
   (p. 6).
4. **Threshold.** For some $\varepsilon>0$, the problem requires $\mathsf{TC}^0$ circuits
   with $\Omega(n^{1+\varepsilon})$ wires, one $\varepsilon$ for all depths (Cor. 4.3 (1),
   J-a p. 21; p. 3: "$\varepsilon$ does not depend on $d$").
5. **Best proved, same model and measure.** As the paper reports (J-a p. 3; M-01,
   Section 5): for PARITY, hence BFE by a linear-size reduction, depth-$d$
   $\mathsf{TC}^0$ circuits need $n^{1+\varepsilon_d}$ wires, $\varepsilon_d=\Omega(1/(2.5)^d)$
   (Impagliazzo, Paturi, Saks); the basis of that bound is n.s. at p. 3, uniformity n.s.
   In its own text (M-02, Section 4; journal version): Corollary 4, p. 703: parity needs
   $(n/11)^{1+1/(\nu_d-1)}$ edges in any threshold circuit (real weights, unbounded
   fan-in) of depth $d\ge2$, $\nu_1=1$, $\nu_2=3$, $\nu_{i+2}=2\nu_{i+1}+\nu_i$,
   $\nu_i\in\Theta((1+\sqrt2)^i)$; non-uniform. **Recorded doubt** (M-02): the constant
   11 for unlayered circuits. Model note, derived here: majority gates are threshold
   gates; that the edge bound carries to AK10's circuits with unary NOT gates counted as
   wires is not recorded.
6. **Gap.** An exponent $\varepsilon_d$ that tends to 0 with $d$ (as reported,
   $\Omega(1/2.5^d)$) against one $\varepsilon$ for all depths.
7. **What sets the threshold.** Self-reduction. Prop. 3.9 (J-a p. 17): for every
   $0<\varepsilon<1$, $\mathrm{BFE}_n$ is downward self-reducible to
   $\mathrm{BFE}_{n^\varepsilon}$ by a Dlogtime-uniform pure reduction of depth
   $O(1/\varepsilon)$ and $O(n)$ wires (credited to Szegedy); W5-STCONN and $W_M$ likewise
   (Props. 3.6, 3.4). Theorem 4.2 with $s(n)=n$ turns polynomial size into
   $O(n^{1+\varepsilon'})$ wires at depth $O(1/\varepsilon')$ (M-01, Sections 2, 3).
8. **Local witness.** Chen and others, Proposition 64 (by inspection, no proof; M-06
   Table 2B): for each $\Pi$ and every $\beta>0$,
   $\Pi_n\in[O(n^{1-\beta}),\,n^{\beta},\,O(1/\beta)]\text{–}\mathsf{TC}^0[O(n)]$: at most
   $O(n^{1-\beta})$ oracle gates, fan-in at most $n^{\beta}$, at most $O(1/\beta)$ on a
   path; size measure n.s. in Prop. 64 (p. 25:10 says wires for the parity form);
   charge: Definition 11 states none (M-06, 6). AK10 itself counts the wires into oracle
   gates and charges an oracle gate depth 1 (footnote 3, p. 10; M-01, Section 1); M-01
   seed check N14 (a) confirms the oracle circuit for BFE and MAJ.
9. **Natural proofs.** AK10, Section 8 (M-01, Section 4): a plausibility argument; "it is
   at least plausible that a natural proof could form the basis for a proof that
   $\mathsf{NC}^1\ne\mathsf{TC}^0$"; the Razborov, Rudich argument needs one property
   useful against size $n^k$ for every $k$; the IPS bound and Håstad's cubic bound are
   called natural ("These are natural proofs", p. 14:32; R-02, Section 6). Miles, Viola
   p. 3: the setting of AK10 is one "where the Natural Proofs barrier does not apply";
   their Candidate 3 ($\mathsf{TC}^0$, size $n^{1+\epsilon}$, depth $d(\epsilon)$,
   conjectured exponential security) narrows the gap (R-02, Sections 5, 7). Fan, Li,
   Yang p. 20: no black-box natural property against depth-$d$ $\mathsf{TC}^0$ with
   $n^{1+O(\phi^{-d})}$ wires if $\mathsf{TC}^0$ PRFs exist; p. 18: with the assumptions
   of Miles, Viola, natural proofs are ruled out for $\mathsf{TC}^0_d$ with $n^{1+O(1/d)}$
   wires (R-02, Section 7).
10. **Relativization.** Not stated in the sheets for this row. Chen and others call the
    locality barrier "a circuit-complexity analog of Relativization" (pp. 25:8, 25:10;
    M-06, 5), a general sentence.
11. Waits for P-03.

**Kind:** size at fixed depth, one exponent for all depths. **Amplification:** by
self-reduction.

### Row B2. $\mathsf{TC}^0$ (threshold gates) against $\mathsf{NC}^1$: Chen, Tell, Theorem 2 and Corollary 3

1. **Separation.** $\mathsf{TC}^0\ne\mathsf{NC}^1$ (Cor. 3, p. 3), through uniform
   $\mathsf{NC}^1\not\subseteq\mathsf{TC}^0$ (footnote 6) and Prop. 15 (P-uniform). Sourced
   (M-02, 1A; version read: the ECCC report, read in full; the STOC text not opened).
2. **Problem.** One fixed $\Pi\in\{\mathrm{BFE},W_{S_5},\text{W5-STCONN}\}$, each in
   uniform $\mathsf{NC}^1$. **Recorded doubt** (M-02, 2): the encoding of BFE is not
   stated consistently in the paper; a user of Corollary 27 must fix one.
3. **Model.** $\mathsf{TC}^0$ of Definition 12: linear threshold gates
   $\mathrm{sgn}(\langle x,w\rangle-\theta)$, real weights, unbounded fan-in; size =
   wires; depth $d$ a constant; non-uniform.
4. **Threshold.** Cor. 3: if for every $c>1$ there are infinitely many $d$ such that
   depth-$d$ circuits for $\Pi$ need more than $n^{1+c^{-d}}$ wires, then
   $\mathsf{TC}^0\ne\mathsf{NC}^1$ (quantifiers $\forall c>1\ \exists^\infty d$). Thm 2
   (p. 3), for one target: $\forall d_0,k\ \exists c>1$: a bound $n^{1+c^{-d}}$ for
   infinitely many $d$ gives no depth-$d_0$ circuits with $n^k$ wires; Corollaries 21, 27
   show that $c<e^{1/(kd_0)}$ suffices (the scout's inference by contraposition, M-02
   1A). Example in the paper: $c\approx1.18$ for cubic bounds at depth 2.
5. **Best proved, same model and measure.** As the paper reports (p. 3):
   $n^{1+\Omega(c^{-d})}$, $c=1+\sqrt2$, for the three functions, from parity by a
   reduction with linear overhead (footnote 5, citing AK10 Sec. 1.2, not read). For
   parity, in its source: IPS Cor. 4, as row B1, column 5, with the recorded doubt on the
   constant 11. Upper bound for parity, as the paper reports: $n^{1+O(\phi^{-d})}$,
   $\phi\ge(1+\sqrt5)/2$, uniform [PS94] (M-02, 3).
6. **Gap.** The constant $c$: needed every $c>1$ (Cor. 3), or $c<e^{1/(kd_0)}$ for one
   target (Thm 2); proved $c=1+\sqrt2\approx2.414$, with an $\Omega$ in the exponent. In
   the paper's words the gap "boils down to the precise constant $c>1$" (M-02, 3).
7. **What sets the threshold.** Self-reduction, along a minimum-depth tree: Thm 19,
   Cor. 20, Thm 26 (depth about $k\ln(1/\varepsilon)$ for cost $O(n^{1+\varepsilon})$,
   pp. 7 to 8; optimal under two simplifying assumptions, Appendix B, Prop. 52) (M-02,
   1A).
8. **Local witness.** As row B1: Proposition 64 lists Chen, Tell [14] with AK10 [3]
   (M-06, Table 2B).
9. **Natural proofs.** As row B1. Also, as Chen, Tell report: a candidate pseudo-random
   function with $n^{1+O(1/d)}$ wires [MV15] (M-02, 3); Fan, Li, Yang Theorem 1.1: from a
   depth-$d_0$ $\mathsf{TC}^0$ PRF, for $d\ge d_0+4$ a depth-$d$ $\mathsf{TC}^0$ PRF with
   $n^{1+c\phi^{-d}}$ wires (R-02, Section 5).
10. **Relativization.** Not stated in the sheets.
11. Waits for P-03.

**Kind:** size at fixed depth; the exponent decays as $c^{-d}$, the threshold is on the
base $c$. **Amplification:** by self-reduction.

### Row B8. $\mathsf{NC}$ against $\mathsf P$: Lipton, Williams, Theorem 1.1 and Corollary 3.2

1. **Separation.** Printed: $\mathsf{NC}\ne\mathsf P$ (Cor. 3.2, p. 9; uniformity of
   $\mathsf{NC}$ n.s.); p. 2: P separated "from polynomial-size, $n^{o(1)}$-depth
   circuits". $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$: the scout's derivation
   (M-03, 7 (b)). It contains the target: $\mathsf{NC}^1\subseteq\mathsf{NC}$ (M-07, row
   A4, the scout's). Sourced (M-03; version read: V2).
2. **Problem.** CircEval: a circuit given as a list of tuples $(i,j_1,j_2,g)$ and an
   input $x$; $n$ = instance size; the basis of the instances is not named (M-03, 1).
3. **Model.** "Boolean circuits": basis and fan-in n.s.; size measure n.s.; depth
   $n^{1-\delta'}$; non-uniform, with $\tilde O(n^\varepsilon)$ bits of non-uniformity in
   the amplified circuits (M-03, 3).
4. **Threshold.** Theorem 1.1 (p. 2; p. 9): equivalence of (1) $\exists k\ge1\ \exists
   \delta>0$: CircEval $\in\mathrm{SIZEDEPTH}[n^k,n^{1-\delta}]$ and (2) $\forall
   \varepsilon>0\ \exists\delta'>0$: CircEval $\in\mathrm{SIZEDEPTH}[n^{1+\varepsilon},
   n^{1-\delta'}]$. Printed thresholds: Cor. 3.2 (p. 9; no proof printed): if for every
   $\delta>0$ CircEval has no circuits of size $n^{1.1}$ and depth $n^{1-\delta}$, then
   $\mathsf{NC}\ne\mathsf P$; p. 2: CircEval $\notin\mathrm{SIZEDEPTH}[n^{1.001},
   n^{1-o(1)}]$ for circuits with $n^{.001}$-bit descriptions. The form with
   $\varepsilon$ free (seed S-L) is not printed; it is the scout's derivation (M-03, 7
   (a)).
5. **Best proved, same problem and model.** The paper reports no lower bound for
   CircEval against non-uniform SIZEDEPTH (M-03, 6). For other problems, circuits
   without a depth bound (a larger class), as papers report: $\mathsf
   P\not\subseteq\mathsf{Circuit}[cN]$ [26, 18] (OPS21 Table 1; M-04, OPS-1);
   $(3+1/86-o(1))n$ for NP (even $\mathsf E^{\mathsf{NP}}$) functions [FGHK16] (CJW19;
   M-05, J-1); $5n$ for De Morgan circuits and $(3+1/86)n$ for $B_2$-circuits (CJW20
   footnote 4; M-05, 13.3).
6. **Gap.** No gap stated for this problem.
7. **What sets the threshold.** Self-reduction of a machine computation: the Size
   Reduction Lemma 3.1 (p. 7) cuts the run of an oblivious two-tape machine deciding
   CircEval into $t'/b$ time blocks, each computed by $O(b)$ copies of one circuit for
   CircEval on instances of size $b\cdot\mathrm{poly}(\log b)$; size $O(t\log t\cdot
   s(\tilde b))$, depth $O(\frac{t\log t}{b}d(\tilde b))$; with $b=n^{\varepsilon/k}$
   (M-03, 2 to 4).
8. **Local witness.** Proposition 64 (by inspection; M-06 Table 2B): for every
   $\delta>0$, $\mathsf{CircEval}_n\in[n\cdot\mathrm{poly}(\log n),\,n^{\delta},\,
   n^{1-\delta}]\text{–}\mathsf{Circuit}[n\cdot\mathrm{poly}(\log n)]$; depth of the
   oracle circuit n.s.; $\mathsf{Circuit}[s]$ counts gates of fan-in 2 over AND, OR, NOT
   (M-06, 2); charge: none in Definition 11.
9. **Natural proofs.** Not stated in M-03. For circuits without a depth bound (R-02,
   Section 7): Fan, Li, Yang p. 20: no black-box natural property against
   $\mathrm{SIZE}[2n+o(n)]$ if PRFs exist; p. 3: with exponentially secure candidates
   "natural proofs may not be able to prove even weaker lower bounds, say
   $NP\not\subseteq SIZE[n\log^{10}n]$".
10. **Relativization.** Not stated in the sheets.
11. Waits for P-03.

Other forms of the same paper recorded by the sheets: Corollary 1.3 (p. 3): either QBF is
not solvable in time $n^{1+\varepsilon}$ for some $\varepsilon>0$, or
$\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$ (M-03, 5; M-07, A15: the reading as an
implication is the scout's); Theorem 1.2 (QBF time against CircEval size and depth,
p. 3). **Kind:** size at nearly linear depth (a size and depth pair). **Amplification:**
by self-reduction.

### Row B9. $\mathsf{EXP}$ against polynomial-size formulas: Oliveira, Pich, Santhanam, Theorem 1.1 items 2, 5, 6 (seed row 5)

Common cells (M-04, rows OPS-2, OPS-5, OPS-6; Sections 4 to 8; version read: ToC 2021).

- 1. **Separation.** $\mathsf{EXP}\not\subseteq\mathsf{Formula}[\mathrm{poly}]$, "Formula"
  meaning De Morgan ($U_2$) formulas (p. 4); p. 10 writes the consequence of item 2 as
  $\mathsf{EXP}\not\subseteq\mathsf{NC}^1$; for items 5, 6 the step to $\mathsf{NC}^1$ is
  the scout's (M-04, 9.2).
- 2. **Problem.** Gap-MKtP$[2^{\beta n},2^{\beta n}+cn]$, $N$ the input length (an
  arbitrary string), $n=\log N$; one universal $c\ge1$; hypothesis $\exists\varepsilon>0\
  \forall$ small enough $\beta>0$ (M-04, 6).
- 3. Uniformity: non-uniform (the scout's reading, M-04, 4). Depth: n.s. Size: leaves.
- 7. **What sets the threshold.** Item 1 "is a restatement of [46, Theorem 3]" (OS18);
  the other items follow because the argument "scales to weaker circuit classes" (p. 5;
  M-04, 7). As Chen and others state it (Proposition 64, by inspection; M-06 Table 2B,
  row [43]): for every $\beta>0$ and constructive $s\le2^{\beta n}$,
  $\mathsf{Gap\text{-}MKtP}\in[N,\,\mathrm{poly}(s),\,1]\text{–}\mathsf{Formula\text{-}XOR}
  [N\cdot\mathrm{poly}(s)]$: a reduction to short instances of another problem.
  **Amplification:** by compression of a gap problem.
- 8. **Local witness.** That circuit: $N$ oracle gates of fan-in $\mathrm{poly}(s)$,
  adaptivity 1, in Formula-XOR of size $N\cdot\mathrm{poly}(s)$ (leaves, each leaf an XOR
  of inputs; M-06, 2); charge: none in Definition 11.
- 9. **Natural proofs.** OPS21 p. 3: magnification may bypass the barrier, since it uses
  properties of MCSP and MKtP that random functions lack; p. 8: the avoidance "has been,
  in fact, formalized" in [15] (= Chen and others), which shows some magnification
  theorems non-naturalizable (as the paper reports; M-04, 8). Fan, Li, Yang (R-02,
  Sections 6, 7): no black-box natural property against $n^{1+\varepsilon}$-size
  $B_2$-formulas or $n^{2+\varepsilon}$-size $U_2$-formulas if $\mathsf{NC}^1$ PRFs exist
  (p. 20); the Gap-MKtP magnification "cannot be perfectly captured by our black-box
  natural proof barrier" (p. 23); the $n^{2-o(1)}$ probabilistic $U_2$ bound on which the
  proved bounds rest is black-box natural, "so at least we can say that this part cannot
  be improved" (p. 24). Chen and others, footnote 7: the lower bounds of frontiers
  A3 to E3 and A4 to D4 "do naturalize" (M-06, 5).
- 10. **Relativization.** OPS21: not mentioned (M-04, 8).
- 11. Waits for P-03. **Kind:** size at unbounded depth (formula size).

| | B9a: item 5 | B9b: item 6 | B9c: item 2 |
| --- | --- | --- | --- |
| 3. Model | $B_2$-formulas: all two-bit gates; leaves | De Morgan ($U_2$) formulas: fan-in-2 AND, OR, literals at the leaves; leaves | $U_2$-Formula-$\oplus$: $U_2$ formulas whose leaves are literals, constants or parities of any arity; leaves |
| 4. Threshold | $\notin B_2\text{-}\mathsf{Formula}[N^{2+\varepsilon}]$ (Thm 1.1 item 5, p. 5) | $\notin U_2\text{-}\mathsf{Formula}[N^{3+\varepsilon}]$ (item 6, p. 5) | $\notin U_2\text{-}\mathsf{Formula}\text{-}\oplus[N^{1+\varepsilon}]$ (item 2, p. 5) |
| 5. Best proved, same model and measure | for Gap-MKtP only in another regime: Thm 1.2 item 2 ($s_1=2^{(1-\delta)n}$, $s_2=2^{n-1}$): $\notin B_2\text{-}\mathsf{Formula}[N^{2-\varepsilon}]$. Explicit functions in $\mathsf P$: $N^{2-o(1)}$ [44] (Table 1, as the paper reports) | for Gap-MKtP only in other regimes: Thm 1.2 item 1: $N^{3-\varepsilon}$; Thm 1.3 ($s_1=Cn^2$, $s_2=2^{(\alpha/2)n-2}$): $N^{2-\alpha}$. Explicit in $\mathsf P$: $N^{3-o(1)}$ [20, 58, 17] (Table 1, as the paper reports) | for Gap-MKtP: n.s.; the paper calls $N^{1.01}$ "obvious" in quotation marks (p. 10). Inner product: $\notin U_2\text{-}\mathsf{Formula}\text{-}\oplus[N^{1.99}]$, Tal [59] (p. 10, as the paper reports): another problem |
| 6. Gap | for explicit functions in $\mathsf P$: exponent $2-o(1)$ against $2+\varepsilon$; for Gap-MKtP in the regime of the threshold: not stated | as CJW20 reports, before CJW20 "the 'gap' between the magnification threshold and known lower bounds was $n^{3+\varepsilon}$ versus $n^{2-\varepsilon}$" (M-05, 13.3) | no gap stated for Gap-MKtP |

### Row B11. $\mathsf{NP}$ against $\mathsf P/\mathrm{poly}$: Gap-MCSP, Oliveira, Pich, Santhanam, Theorem 1.4 (seed row 6)

1. **Separation.** $\mathsf{NP}\not\subseteq\mathsf{Circuit}[\mathrm{poly}]$ (Thm 1.4,
   p. 6); "$\mathsf P/\mathrm{poly}=\mathsf{Circuit}[\mathrm{poly}]$" is stated in the CCC
   version, not the ToC; the step is the scout's (M-04, 9.2).
2. **Problem.** Gap-MCSP$[2^{\beta n}/cn,2^{\beta n}]$, input a truth table of length
   $N=2^n$; universal $c\ge1$ ($c=10$ in the proof); $\exists\varepsilon>0\ \forall$ small
   enough $\beta$ (M-04, 4, 6).
3. **Model.** $\mathsf{Circuit}$: fan-in two, any fixed basis ("our results hold for
   every fixed choice of basis"); size = gates; unbounded depth; non-uniform (the scout's
   reading, M-04, 4).
4. **Threshold.** $\notin\mathsf{Circuit}[N^{1+\varepsilon}]$ (Thm 1.4, p. 6).
5. **Best proved, same model and measure.** For Gap-MCSP against circuits: n.s. (M-04,
   9.2). For explicit functions in $\mathsf P$: $\mathsf P\not\subseteq\mathsf{Circuit}[cN]$
   [26, 18] (Table 1, as the paper reports). CJW20, in its own voice, without proof: "it
   is not hard to establish an $\Omega(n)$-size lower bound for MCSP$[n^{o(1)}]$" (p. 1337;
   M-05, 13.3). For Gap-MCSP against $U_2$-formulas (another model): $N^{2-\alpha}$ for
   $s_1=n^d$, $s_2=2^{(\alpha/2-o(1))n}$ (Thm 1.5, p. 7).
6. **Gap.** From linear (explicit functions in $\mathsf P$; MCSP$[n^{o(1)}]$ by CJW20's
   sentence) to $N^{1+\varepsilon}$; CJW20 p. 1337: "an $n^{1+\varepsilon}$-size lower
   bound on MCSP seems *far*, relatively speaking" (M-05, 13.3).
7. **What sets the threshold.** As Chen and others state it (Prop. 64, by inspection;
   M-06 Table 2B, row [43]): for every constructive $s\le2^n/\mathrm{poly}(n)$,
   $\mathsf{Gap\text{-}MCSP}\in[N\cdot\mathrm{poly}(s),\,\mathrm{poly}(s),\,
   \mathrm{poly}(s)]\text{–}\mathsf{Circuit}[N\cdot\mathrm{poly}(s)]$. The proof of Thm 1.4
   goes through circuits for Succinct-MCSP and Lemma 4.1 (M-04, 6). **Amplification:** by
   compression of a gap problem.
8. **Local witness.** That circuit: $N\cdot\mathrm{poly}(s)$ oracle gates of fan-in
   $\mathrm{poly}(s)$, adaptivity $\mathrm{poly}(s)$, gates counted; charge: none in
   Definition 11 (M-06).
9. **Natural proofs.** As row B9, column 9, for OPS21.
10. **Relativization.** Not mentioned in OPS21 (M-04, 8).
11. Waits for P-03.

**Kind:** size at unbounded depth (circuit size, gates).

### Row B18. $\mathsf L$ against $\mathsf P$: tree evaluation (seed row 7)

1. **Separation.** Cook, McKenzie, Wehr, Braverman, Santhanam (journal-layout author
   copy; M-07, 2.3): Corollary 3.3 gives $BT_d(h,k)\notin\mathsf L$, hence
   $\mathsf L\ne\mathsf{LogCFL}$ (Fact 1); p. A:41: proving the Thrifty Hypothesis for the
   deterministic case "would separate L from P".
2. **Problem.** $FT_d(h,k)$, $BT_d(h,k)$: a balanced $d$-ary tree of height $h$, each
   inner node a function $[k]^d\to[k]$ as a table, leaves in $[k]$; input length
   $\Theta(d^hk^d\log k)$; $BT_d(h,k)\in\mathsf{LogDCFL}$ (Thm 3.1).
3. **Model.** Deterministic (nondeterministic) $k$-way branching programs; basis not
   applicable; size measure: states; length n.s.; non-uniform for the programs ("all of
   our lower bounds are nonuniform", p. A:3); the conclusion concerns uniform
   $\mathsf L$.
4. **Threshold.** Fix $d\ge2$ and any unbounded $r(h)$: if
   $\#\mathrm{detFstates}^h_d(k)\in\Omega(k^{r(h)})$, then $BT_d(h,k)\notin\mathsf L$
   (Cor. 3.3, p. A:12).
5. **Best proved, same model and measure** (p. A:5, citing its Corollary 5.2; text
   layer): for $h=3$, $\Theta(k^{2d-1}/\log k)$ states for deterministic BPs for
   $BT^3_d(k)$, $\Theta(k^{2d-1})$ for $FT^3_d(k)$, $\Theta(k^{(3/2)d-1/2})$ for
   nondeterministic BPs; upper bounds $O(k^p)$ from black pebbling with $p=\Theta(h)$
   pebbles.
6. **Gap.** From exponents fixed in $h$ (proved for $h=3$) to an exponent of $k$ that
   grows without bound in $h$.
7. **What sets the threshold.** Not an amplification: Theorem 3.2 turns membership in
   $\mathsf L$ into a state bound $f_d(h)k^{c_d}$; the threshold is its negation
   (M-07, 2.3).
8. **Local witness.** None found in the sheets.
9. **Natural proofs.** Not stated in the sheets.
10. **Relativization.** Not stated in the sheets.
11. Waits for P-03.

**What the seed row says and the sheets do not hold.** The "conjectured bound
$\Omega(\log^2n)$ that failed" and the "upper bound $O(\log n\log\log n)$": the sheets
record only the title of Cook, Mertz as Crossref holds it, "Tree Evaluation Is in Space
$O(\log n\cdot\log\log n)$" (M-07, 0.3), and Theorem 6.4 ($\mathrm{TreeEval}_{k,d,h}\in
\mathsf L$ if $d\ge(\log k)^{\Omega(1)}$, p. 19; M-07, 2.4). The space bound as a
statement, and the conjecture it refutes: not recorded, to be sourced (issue K-07). The
depth form of tree evaluation under KRW (Cook, Mertz, Thm 6.5) is row A2, A8.

**Kind:** another measure (branching-program states as a function of the height).
**Amplification:** none.
