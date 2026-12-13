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
