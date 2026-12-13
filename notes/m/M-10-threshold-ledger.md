# M-10. The threshold ledger

Builder run 1 (run 271), 13 Dec 2026, branch `run/271-M-10`. Revised in builder run 2
(run 277), branch `run/277-M-10`, after the first audit `ledger/2026-12-13-M-10-auditor-1.md`
(fail: three major defects, eighteen minor); every defect is answered in
`ledger/2026-12-13-M-10-builder-2.md`. The rows were renamed in run 277: A1 to A7 are now
LT1 to LT7, B1 to B18 are now LO1 to LO18 (with the same suffixes), and LO19 to LO23 are
added. Nothing here is audited in its run-277 form.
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
sheets in Section 6, never used); seeds N24 to N34 and `WP-K1.md`.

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

**Row names** (run 277, first audit, m18). Rows of this ledger are LT1 to LT7 (the
target) and LO1 to LO23 (other separations). Labels of other files keep their own names
and are always written with the file: "M-07 A8" or "M-07 Table A, row A8" (M-07's
tables), "M-05 row M-12", "M-05 row P-4" (rows of M-05), "frontier A1" (Chen and others).
No label of this ledger has the form of an issue number.

**"Not recorded"** means: searched in the files of Section 0 for the row's problem and
model, under the problem's name and the source's name, and not found; the cell names
what would have to be read. "Not stated in the source" (n.s.) is the sheet's own entry.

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

Every form that the sheets record or the proved notes give. Rows LT1 to LT7. A summary of
what is proved, derived and open per form closes the section (2.8).

### 2.0 Claim D1: what is proved for the problem of the composition form (derived here)

This claim fills column 5 of row LT1. Part (a) combines only statements that the rulings
list as proved. Part (b) adds one statement that the ruling of K-05 keeps at "derived, on
the Ta-1 reading". Revised in run 277 after the first audit (defect M1): run 271 gave as
part (a) the weaker bound $k\log m$ and called it the best proved bound; it was not.

**Claim D1.** Let $T_N=T^{\mathrm{P2}}_N$ (K-04, 1.4), with $m=m_2(N)$, $k=k_2(N)$, for
$N\ge128$.

(a) From proved statements only: $D(T_N)\ge D(\oplus_{m^k})\ge2k\log m>2\log N-2\log\log
N-4$. So $D(T_N)\ge(2-o(1))\log N$, and $2\log m$ per level for the choice of parity at
every level.

(b) On the Ta-1 reading, with the constant $c_1>0$ of that reading:
$$D(T_N)\ \ge\ m-1-\log\big(4+\log(m+1)\big)+2(k-1)\log m+\log c_1
\ >\ 3\log N-5\log\log N-7-\log\big(4+\log(\log N+1)\big)+\log c_1 .$$
So $D(T_N)\ge(3-o(1))\log N$ on that reading.

*Proof of (a).* Each step with its place and its status in the rulings
(`ledger/2026-12-09-K-04-chair-2.md`, `ledger/2026-12-09-K-05-chair-2.md`).
1. K-04 Lemma 2 (K-04 l. 283; proved): with every table $\tau_i$ the table of
   $\oplus_m$, $D(T_N)\ge D(\oplus_m^{\diamond k})$.
2. K-05 Corollary C (c) (K-05 l. 638; proved: the ruling lists "Lemma C, the upper
   bounds; Corollary C (c)"), with K-04 Lemma A (K-04 l. 112; proved):
   $\oplus_m^{\diamond k}=\oplus_{m^k}$, for $m\ge2$, $k\ge1$ (here $m\ge4$, K-04 Lemma P2
   (1)).
3. K-05 Lemma P (K-05 l. 576; proved): $D(\oplus_{m^k})\ge2\log(m^k)=2k\log m$. Its
   lower bound is K-05 Lemma D (l. 568; proved) with $L(\oplus_n)\ge n^2$, which K-03a
   records in the row Ta-1 from Tal's proof ("by Fact 4.1 and Khrapchenko"; sourced,
   revision 1). K-05, 5.3 lists Lemmas D and P among the statements that stand without
   the Ta-1 reading.
4. K-04 Lemma P2 (3) (proved): $k\log m>\ell-\lambda-2$. $\square$

*Proof of (b).* Choose $\tau_1$ = the table of $h$, where $h$ on $m$ bits is the function
of K-05 Lemma F (a) (proved), and $\tau_2=\dots=\tau_k$ = the table of $\oplus_m$. K-04
Lemma 2: $D(T_N)\ge D(h\diamond\oplus_m^{\diamond(k-1)})$. K-05 Corollary C (c) with K-04
Lemma A: $\oplus_m^{\diamond(k-1)}=\oplus_{m^{k-1}}$, so the function is
$h\diamond\oplus_{m^{k-1}}$ (for $k=1$ read it as $h$; the bound below still holds, since
then $2(k-1)\log m=0$ and $D(h)\ge\log L(h)$ by K-05 Lemma D; under P2, $k\ge2$, as the
audit computed). **The one step that rests on the reading:** K-05 Lemma C, first display
(K-05 l. 626; the ruling: "Lemma C, the lower bound, and Corollary C (a), (b) ... Status:
derived, on that reading"): $D(h\diamond\oplus_{m'})\ge\log L(h)+2\log m'+\log c_1$ for
non-constant $h$; here $m'=m^{k-1}$. Lemma F (a): $L(h)\ge(2^m-1)/(4+\log(m+1))$, so
$\log L(h)\ge m-1-\log(4+\log(m+1))$, as in the proof of K-05 Corollary C (a); $h$ is not
constant since $L(h)\ge2$ for $m\ge3$ (same proof). This gives the first inequality. For
the second: K-04 Lemma P2 (3), (4): $m\ge\ell-\lambda-2$ and $k\log m>\ell-\lambda-2$; and
$\log m\le\log L\le\lambda$ (K-04 Lemma P2, proof), and $m+1\le\ell+1$. So the middle term
exceeds $(\ell-\lambda-2)-1-\log(4+\log(\ell+1))+2(\ell-\lambda-2)-2\lambda+\log c_1$, which
is the right side. $\square$

*What the reading carries.* The step from (a) to (b): the charge $\log L(h)\approx m$ for
the one hard outer level, on top of the parity levels; that is, from $2\log N$ to
$3\log N$, up to lower-order terms. Nothing in (a) uses it.

*Remark (derived here; not checked by script).* The same $(3-o(1))\log N$ also follows
without the Ta-1 reading, but on a reading of the same kind for another sourced
statement. K-03a, row DM-1 (Dinur, Meir Thm 1.2, p. 4; sourced): for non-constant $f$ on
$m$ bits, $L(f\diamond\oplus_n)\ge L(f)\cdot L(\oplus_n)/2^{\tilde O(\sqrt{m+\log n})}$, de
Morgan formulas, leaves; K-03a records no condition on $f$ beyond non-constancy and no
value of the constant in $\tilde O$. Read with one constant for all $f$ and $n$ (my
reading), it gives with K-05 Lemma D and Lemma F (a) and $L(\oplus_{m'})\ge m'^2$:
$D(T_N)\ge m-O(\log\log m)+2(k-1)\log m-\tilde O(\sqrt{m+(k-1)\log m})$, and
$m+(k-1)\log m\le2\log N$, so $D(T_N)\ge3\log N-\tilde O(\sqrt{\log N})$ for all large $N$.
So the step from 2 to 3 rests on a reading of a printed $\Theta$ or $\tilde O$ either way;
the bound proved without any reading is (a).

*Computed.* `checks/M-10_tn_bounds.py` (version 2, run 277) checks the real inequalities
of (a) and (b), (b) without the term $\log c_1$, for every $N$ in $[128,2^{16}]$ and for
$N=2^j-1,2^j,2^j+1$, $7\le j\le4000$; it prints $2k\log m/\ell$ and the middle term of
(b) over $\ell$. Log: `checks/M-10_tn_bounds.log`. The script checks the arithmetic
only; the lemmas it rests on are those named in the proofs. In the log, the estimate of
(a) is the larger one for small $N$ ($1.74\,\ell$ against $1.32\,\ell$ at $N=2^8$) and that of
(b) from $N=2^{16}$ on. The audit's independent
script `checks/audit_M-10_d1_independent.py` checks the same with other code.

*What D1 is not.* (b) rests on one hard level and $k-1$ parity levels. K-05, Section 5.3,
says (Ta-1 reading) that the cubic bound charges for one level, the outer one, and gets
the inner cost from the parity, "whose iterates are themselves parity", so "it gives no
gain for a second hard level". D1 (b) is that statement applied to $T_N$, nothing more.
Averaged over the $k$ levels (K-04, Section 9), (a) is $2\log m$ per level and (b) about
$3\log m$; the threshold of row LT1 asks for $\omega(\log m)$. By K-04 Prop. 5 (b)
(proved), a per-level gain $t(m)\le C\log m$ for all $m\ge2$ gives at most $C\log N$
through this route.

### Row LT1. The composition form (K-04)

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
5. **Best proved, same problem, model and measure.** Claim D1 (Section 2.0; derived
   here): from proved statements only, $D(T_N)\ge2k\log m>2\log N-2\log\log N-4$ for
   every $N\ge128$ (all tables parity; K-04 Lemmas 2, A, P2, K-05 Corollary C (c),
   Lemma P, all proved); on the Ta-1 reading (K-05 Lemma C, first display, derived)
   $D(T_N)\ge3\log N-O(\log\log N)$. Per level, from the proved notes:
   $D(\oplus_m^{\diamond k})\ge2k\log m$ (the same lemmas); $D(h^{\diamond k})\ge
   k\log m$ for every $h$ depending on all variables (derived here from K-05 Lemma O1
   (b) and Lemma O0 (a), both proved); $D(h\diamond g)\ge\max(D(h),D(g))$ for
   non-constant $h,g$ (K-05 Lemma T, proved), so a gain $\omega(\log m)$ over $D(g)$
   whenever $D(g)\le D(h)-\omega(\log m)$ (Lemma T$'$, proved, with K-05 Section 6); for
   two independent random levels, gain 0 only (K-05, Section 7, derived; the case is
   open in the sheets); the adversary measures sumPI and ADV certify at most $2\log m$
   per level (K-05 Lemma A, derived, one definition without a source); for
   $\mathrm{ADV}^\pm$ the same would need $Q_\epsilon(h)\le m$, which has no source in
   the sheets (K-05, 8.2).
   **For other functions, same model:** $(3-o(1))\log n$, "not improved except for the
   lower-order terms", as de Rezende and others p. 3 and Meir p. 3 report it; Wu p. 3
   gives the same state of the art (K-03b, row "dR p. 3; Me p. 3; Wu p. 3"; as the papers
   report). In print it is a formula-size bound, $L(A)=\Omega(n^3/((\log n)^{7/2}(\log\log
   n)^3))$ for Andreev's function on $2n$ inputs (Håstad Thm 8.1, p. 16) and
   $\Omega(n^3/(\log^2n\log\log n))$ (Tal Thm 7.2, revision 1) (K-03a, 5.1). The depth
   form, which K-03a 5.1 gives as a scout's remark, follows from K-05 Lemma D (proved):
   $D(A)\ge\log L(A)\ge3\log n-O(\log\log n)$ (derived here, one line).
6. **Gap.** From $\Theta(\log N)$ (proved: $(2-o(1))\log N$; on the Ta-1 reading
   $(3-o(1))\log N$) to $\omega(\log N)$; per level, from $2\log m$ (proved, parity at
   every level) to $\omega(\log m)$ for every number $k$ of levels.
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
9. **Natural proofs.** For the target itself: Razborov, Rudich, conclusion (p. 22): the
   paper calls "plausible" the conjecture that some $f\in\mathsf{NC}^1$ (or
   $\mathsf{TC}^0$) makes $G_{n,s}(x)=f(s\#x)$ a pseudo-random function generator, and
   says that a natural proof of $\mathsf P\ne\mathsf{NC}^1$ or $\mathsf P\ne\mathsf{TC}^0$
   would break it; Impagliazzo, Naor argued that one "should exist in
   $TC^0\subseteq NC^1$" (R-02, Section 4; the inclusion as printed, uniformity n.s.).
   Naor, Reingold p. 6: if generalized Diffie-Hellman holds against subexponential
   adversaries, "there are no Natural Proofs for separating $TC^0$ from $P/poly$" (R-02,
   Section 5). For a proved bound through the communication task of a function, R-02's
   row "Bounds through the communication task" records: "none for a proved bound",
   after its searches; statements that cover proved formula bounds without naming the
   method: Razborov, Rudich pp. 2, 6, 7 and Bogdanov p. 22:2 (scout's reading of their
   scope); Edmonds, Impagliazzo, Rudich, Sgall p. 4, on their communication techniques
   for depth: "It would be interesting to see if this is because our techniques are
   'natural' ... such a property might be implicit in our proofs". On the KRW route (a
   conjectured route): Gavinsky, Meir, Weinstein, Wigderson p. 115 and footnote 4, the
   argument "does not seem to fall into the framework of 'natural proofs'", it "seems" to
   violate largeness; Ignatiev, Mihajlin, Smal p. 2; Mihajlin, Smal p. 38:2 (R-02,
   Section 6). R-02's items 6 and 7 are a search record, **open at the end**.
10. **Relativization.** Not recorded: no permitted file states whether K-04 Theorem 4 or
    the route relativizes (searched: "relativ" in the files of Section 0); to be sourced.
11. **Analysis counterpart.** Waits for P-03.

**Kind:** depth, per level of composition. **Amplification:** by composition.

### Row LT2. The composition forms in print (depth, through communication)

The forms that M-07, Table A, records with the class "(c) depth", each a printed
implication from a composition hypothesis to a separation. M-07 takes them "via
K-04-prior-art" (audited) or reads them itself. Status of each: sourced, as M-07
records it; M-07's column "Step to a separation of $\mathsf P$" is the scout's where
not marked "printed".

| Entry (M-07, Table A, row) | Source, place | 2, 3. Problem; model | 4. Hypothesis | 1. Conclusion as recorded | 1. Step to $\mathsf P\not\subseteq\mathsf{NC}^1$ |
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

Columns 5 to 10, per entry (revised in run 277 after the first audit, defect M2: run 271
copied row LT1's cells onto these problems, for which no file records them). "Not
recorded" means: searched in the permitted files (Section 0) for this problem, under its
name and the source's name, and not found. Column 10 for every entry: no permitted file
states whether the implication relativizes (searched: "relativ" in M-01 to M-08, K-02 to
K-05, R-02); not recorded: to be sourced. Column 11 for every entry: waits for P-03.
**Kind:** depth, through composition, for every entry. **Amplification:** by composition
(each hypothesis is a statement about composition; M-07 classes them "(c) depth", the
scout's classing).

| Entry | 5. Best proved, same problem and model | 6. Gap | 7. What sets it | 8. Local witness | 9. Natural proofs |
| --- | --- | --- | --- | --- | --- |
| M-07 A8 | not recorded: to be sourced (Cook, Mertz cm25, Sections 2 to 5 and 7, unread by M-07, Section 9; issue K-07) | no gap stated for this problem | Lemma 6.3: Conj. 6.1 implies $\mathrm{depth}(\mathrm{TreeEval}_{2,d,h})=\Omega(dh)$, input size $n=d^hk^d\log k$ (M-07, 2.4) | not recorded: to be sourced (M-06 Prop. 64 has no row for tree evaluation) | not recorded for this source (R-02's KRW-route sentences, entry M-07 A9, concern the KRW conjecture; that they bear on Conj. 6.1 is my reading, not recorded) |
| M-07 A9 | in the same (non-monotone) model: not recorded. In the monotone model (another model): KRW Thm 8.6, $m\mathsf{NC}^1\ne m\mathsf P$, depth $\Omega(\log n\log\log n)$ for $f^{(k)}$; Thm 7.2, $C(U^m_{k,n})\ge nk-2$ (K-02, Section 4) | no gap stated in the same model | the direct sum: hypotheses C, D (K-02, Section 2); Lemma 6.1, $R_{f_1\diamond\dots\diamond f_k}\le U_{k,n}$ (K-02, Section 4) | not recorded: to be sourced | on the KRW route, as R-02, Section 6 records: Gavinsky, Meir, Weinstein, Wigderson p. 115 and footnote 4, the argument "does not seem to fall into the framework of 'natural proofs'", it "seems" to violate largeness; Ignatiev, Mihajlin, Smal p. 2, "does not seem to break" natural proofs. R-02 items 6, 7: open at the end |
| M-07 A10 | not recorded for $\mathit{IMUX}_{n,d}$. One level of a multiplexer, another problem: K-03b MS-1, $CC(KW_{f\diamond M_n})\ge\log L(f)+n-O(\log^*n)$ for $n\ge6\log m$ (Mihajlin, Smal Thm 9; "the proof rests on a cited bound", K-03b) | no gap stated for this problem | Conj. 2.8, per-step gain $\omega(\log n)$ (M-07 A10; K-04, Section 11) | not recorded: to be sourced | not recorded for this source |
| M-07 A11 | for two levels, same model: $D(h\diamond g)\ge\max(D(h),D(g))$ for non-constant $h,g$ (K-05 Lemma T, proved); for two independent random levels the gain over $D(g)$ derived is 0 (K-05, Section 7, derived). For more levels: not recorded | for two levels: from $\max(D(g),D(f))$ (proved) to $\varepsilon D(g)+D(f)$ (hypothesis); for more levels no gap stated | the hypothesis on $g\diamond f$ (M-07 A11) | not recorded: to be sourced | Gavinsky, Meir, Weinstein, Wigderson p. 115 and footnote 4, as in entry M-07 A9 (R-02, Section 6) |
| M-07 A12 | not recorded as proved; K-03b records Thm 12 as conditional: if Conj. 11 holds, $D(h_{\log n})\ge\epsilon\log^2n-O(\log n)$ | no gap stated | Conj. 11 (XOR-KRW) | not recorded: to be sourced | Mihajlin, Smal, CCC 2021, p. 38:2: the same sentence as Ignatiev, Mihajlin, Smal p. 2 (R-02, Section 6) |
| M-07 A16 | not recorded for the Iterated Multiplexor. K-03a S-EI4: the bound of EI-1 "if proven for the Iterated Multiplexor" would give depth $\Omega((\log n)^{3/2}(\log\log n)^{-1/2})$ (no proof); EI-1 itself bounds the universal composition relation (K-03a 5.2) | no gap stated | depth "roughly additive" under composition (M-07 A16) | not recorded: to be sourced | Edmonds, Impagliazzo, Rudich, Sgall p. 4: "It would be interesting to see if this is because our techniques are 'natural' ... such a property might be implicit in our proofs" (R-02, Section 6) |
| M-07 A17 | for functions in the same model: not recorded; K-03a records bounds for compositions with the universal relation (another problem) | no gap stated | the two relaxed KRW variants (M-07 A17) | not recorded: to be sourced | not recorded for this source |
| M-07 A18 | not recorded in the same model. K-03b Me-1 proves the analogue for the strong composition $KW_f\circledast KW_g$, which "is not a KW relation, and hence our result does not imply depth lower bounds" (Meir p. 5): another problem | no gap stated | the weak KRW conjecture (M-07 A18) | not recorded: to be sourced | not recorded for this source |
| M-07 A19 | for $KW_f\diamond MUX_n$, protocol length: K-03b Me-5 (Meir Prop. 4.10, p. 31), for standard deterministic protocols, every transcript $\pi_1$: complexity $\ge\lvert\pi_1\rvert+\log\log\chi(\mathcal G_{\pi_1})-2$; Me-4, the same kind for partially half-duplex protocols. No closed-form bound recorded | no gap stated | the KRW variant for $KW_f\diamond\mathrm{MUX}$ (M-07 A19) | not recorded: to be sourced | not recorded for this source |
| M-07 A20 | not recorded for $h$ | no gap stated | KRW, or a weak additive form (M-07 A20); one table for all levels, so the form $H(t)$, not $H'(t)$, is the one that applies (K-04, 1.5) | not recorded: to be sourced | Mihajlin, Smal p. 38:2, as in entry M-07 A12 |

The ruled comparison of the composition form LT1 with K-02 is K-04, Section 10; the
search for it in print is K-04, Section 11 (audited scout note `K-04-prior-art.md`). I
add nothing to them.

### Row LT3. The constant-depth form (M-08, S-D)

1. **Separation.** $f\notin\mathsf{NC}^1/\mathrm{poly}$; with $f\in\mathsf P$,
   $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$. Derived (M-08, audited once,
   pass, no ruling).
2. **Problem.** Any family $f=(f_n)$. The separation needs $f\in\mathsf P$; the
   implication does not use it, and without it the hypothesis is met by counting (M-08
   Remark B5, derived).
3. **Model.** Hypothesis: model U of M-08: unbounded fan-in $\wedge,\vee$, negations
   only at the leaves, constants allowed; size $s_d$ = number of gates; depth $d$ = gates
   on the longest path, the output counted; non-uniform. Conclusion: model F (fan-in 2,
   as row LT1) or F$'$ (all of $B_2$, every gate counted), depth $c\log n$, non-uniform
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
   (**unrefereed** preprints of Oct to Dec 2026; CLMZ26 Revision 1 merges LZ26, so they
   are not two independent results; CLMZ26 Theorem 1.1 read on an image, the rest in
   text only): $2^{\Omega((n\log n)^{1/(d-1)})}$ for every fixed $d\ge3$, the constant
   possibly depending on $d$, which is
   $\varepsilon_d=1/(d-1)$ exactly (M-08, Section 4, item 3; derived arithmetic).
6. **Gap.** Needed $\sup_d(d-1)\varepsilon_d=\infty$; proved $(d-1)\varepsilon_d<1$
   (refereed, parity) or $=1$ (unrefereed, $d\ge3$). With $\sup_d(d-1)\varepsilon_d=M<\infty$
   the route gives only $D'(f_n)\ge(M'-o(1))\log n$ for every $M'<M$ (Proposition B3,
   which needs the bound $s_d(f_n)\ge\exp(n^{\varepsilon})$ for all $n\ge n_1$ at the depth
   used);
   with all $(d-1)\varepsilon_d<1$ it gives nothing (Remark B4: parity meets every such
   hypothesis and is in $\mathsf{NC}^1/\mathrm{poly}$); for $1<M<\infty$ not determined
   (M-08, Section 0).
7. **What sets the threshold.** A simulation, not an amplification: the depth reduction
   of Theorem A (blocks of $\lceil D/r\rceil$ layers of a depth-$D$ circuit replaced by
   depth-two circuits) puts $\mathsf{NC}^1/\mathrm{poly}$ into depth $d$ with size
   $((d-1)n^c+1)2^{2n^{c/(d-1)}}$ (Proposition B). No self-reduction, compression or
   composition.
8. **Local witness.** Not recorded: to be sourced. Searched M-06 Tables 2A, 2B and
   Section 3: their oracle circuits are for magnification problems. Related, not a
   witness: M-06, Section 3, row E3$^{\mathcal O}$ (Chen and others, Prop. 51,
   p. 25:34): $\mathsf{Parity}\notin(\mathsf{AC}^0)^{\mathcal O}[\mathrm{poly}(n)]$ "if the
   total number of input wires in the circuit feeding the $\mathcal O$-gates is
   $n/(\log n)^{\omega(1)}$", a lower bound of the kind of column 5 that survives oracle
   gates of that total fan-in.
9. **Natural proofs.** For the threshold: not recorded (searched R-02, Sections 6, 7). For the proved bounds
   of column 5: Carmosino, Impagliazzo, Kabanets, Kolokolova, Section 1.3, p. 10:6, list
   "parity not in $\mathsf{AC}^0$" among results that "belong to the natural proofs
   framework"; Chen, Kabanets, Kolokolova, Shaltiel, Zuckerman list the random-restriction
   bounds for $\mathsf{AC}^0$ (Håstad 1986 among them) among those from which they extract
   compression (R-02, Section 6; as R-02 records). R-02, seed check N20, row "Unbounded
   fan-in, depth $d$": $\mathsf{AC}^0$-natural, Razborov, Rudich pp. 7 to 8 (the bounds of
   Furst, Saxe, Sipser, Yao and Håstad's thesis); Loff and others pp. 10 to 11. The 2026
   preprints: not recorded.
10. **Relativization.** Not recorded: to be sourced (searched as in row LT1, column 10).
11. Waits for P-03.

**Kind:** size at fixed depth, for every depth, with an exponent that must grow with the
depth. **Amplification:** none (a simulation).

### Row LT4. The padding form (M-08, S-pad)

1. **Separation.** $A$ has no De Morgan formulas of polynomial size; with $A\in\mathsf P$
   (Lemma P (d): then $\mathrm{pad}_CA\in\mathsf P$), a language of $\mathsf P$ without
   polynomial-size De Morgan formulas. Derived (M-08, audited once). The step to
   $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$ needs one inclusion,
   $\mathsf{NC}^1/\mathrm{poly}\subseteq$ polynomial-size De Morgan formulas, and that is
   K-05 Lemma D (K-05 l. 568; proved): $L(f)\le2^{D(f)}$ for non-constant $f$; depth
   $\le2c\log N+1$ in the convention of K-04 1.6 gives at most $2N^{2c}$ leaves (derived
   here, one line; run 271 called this step "not recorded", which was false: first
   audit, defect M3). The equality is also recorded: Oliveira, Pich, Santhanam, CCC
   version, "$\mathsf{NC}^1=U_2$-$\mathsf{Formula}[\mathrm{poly}]=B_2$-$\mathsf{Formula}
   [\mathrm{poly}]$" "in the non-uniform case" (p. 27:9, page image; M-04, 9.1, 9.2; not
   in the ToC version); Bogdanov p. 22:2, $\mathsf{NC}^1$ "equivalent in power to
   polynomial-size formula families" (R-02, Section 5); Atserias, Müller p. 1,
   "$\mathsf{NC}^1=\mathsf{FML}[n^{O(1)}]$" (M-07, 2.5).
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
8. **Local witness.** Not recorded: to be sourced (searched M-06; M-08 Section 6).
9. **Natural proofs.** Not recorded for this form: to be sourced (searched R-02,
   Sections 6, 7; M-08 Section 6 records only that OS18 §1.3 says padding "does not
   offer a better approach to lower bounds").
10. **Relativization.** Not recorded: to be sourced (searched as in row LT1).
11. Waits for P-03.

**Kind:** size at unbounded depth (formula size). **Amplification:** none (padding).

### Row LT5. The form found by M-07: Allender, Koucký, Theorem 4.5 (a neighbouring separation)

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
   depth $O(\log n)$ (J p. 14:7); the reading "every constant $c$ in $c\log n$" is the
   scout's (M-07 2.1, rule 4, and Table A, the classing); non-uniform (J pp. 14:5, 14:7;
   M-07 2.1a step 1).
4. **Threshold.** "If for some $\varepsilon>0$ $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$
   requires $\mathsf{NC}^1$ circuits of size $\Omega(n^{1+\varepsilon})$" (Allender,
   Koucký 2010, Theorem 4.5 and the paragraph after it, J p. 14:23; sourced, read in the
   published text J on a page image, M-07 Section 5). Earlier versions E0 Thm 14 and E1
   Thm 15: threshold $\Omega(n^2)$ (M-07 Section 5; M-01, Section 0). In $N$ the threshold
   is $N^{1+\varepsilon-o(1)}$ (M-07, Section 5, the scout's).
5. **Best proved, same model and measure.** Not stated in the source: no lower bound for
   BIMM or IMM against $\mathsf{NC}^1$ circuits (M-07, 5.3; the audit found none either).
   Another problem and uniform: SAT has no logspace-uniform $\mathsf{NC}^1$ circuits of
   size $n^{1+o(1)}$ (Fortnow, as AK10 reports, p. 14:4; M-01, Section 5). Other sources
   on the same gap, for size at logarithmic depth (M-07, Section 5): Murray, Williams
   p. 8:4, "it is open whether every language in $\mathsf{NTIME}[2^n]$ has non-uniform
   $O(n)$-size $O(\log n)$-depth circuits"; McKay, Murray, Williams p. 3, lower bounds
   for $O(N)$-size $O(\log N)$-depth circuits remain "an open challenge" (via M-05, rows
   M-3 and M-14).
6. **Gap.** No gap stated for this problem.
7. **What sets the threshold.** Self-reduction: for $0<\varepsilon<1$,
   $\mathrm{BIMM}_{n,d}$ is reducible to $\mathrm{BIMM}_{n^\varepsilon,d}$ by a reduction
   of depth $O(1/\varepsilon)$ and size $O(nd^2)$ using $O(n)$ oracle gates (AK10
   Prop. 3.10, J p. 14:19, J-a p. 19; the clause has neither "pure" nor
   "Dlogtime-uniform", while the proof of Theorem 4.5 calls it "a pure reduction"; M-07
   2.1; M-01, Section 3). The proof of Theorem 4.5 uses its
   hypothesis $\mathsf{NL}\subseteq\mathsf{NC}^1$ only to get circuits of size $O(n^k)$
   for $\mathrm{BIMM}_{n,n}$ (M-07, 2.1a, the scout's reading of the proof).
8. **Local witness.** As a local circuit in the sense of Definition 11 of Chen and
   others: not recorded (M-06 Table 2B gives local circuits for BFE, $W_{S_5}$,
   W5-STCONN [3] and for CircEval [39], not for BIMM). The oracle circuit itself is
   recorded: the reduction of Prop. 3.10, depth $O(1/\varepsilon)$, size $O(nd^2)$ wires,
   $O(n)$ oracle gates for $\mathrm{BIMM}_{n^\varepsilon,d}$ (M-07 2.1); AK10's cost
   convention: an oracle gate counts depth 1 (footnote 3, p. 10), and the wires into
   oracle gates are counted (M-01, Section 1). Fan-in of each oracle gate, from the
   definition of $\mathrm{BIMM}_{n^\varepsilon,d}$: $n^\varepsilon d^2=n^{\varepsilon+o(1)}$
   bits (derived here, arithmetic). Size $O(nd^2)=N$ at depth $O(1/\varepsilon)$: below the
   threshold $\Omega(n^{1+\varepsilon})$ of column 4 (derived here).
9. **Natural proofs.** Not recorded for this problem: to be sourced (searched R-02,
   Sections 6, 7; M-01, Section 4, which concerns BFE and $\mathsf{TC}^0$).
10. **Relativization.** Not recorded: to be sourced (searched as in row LT1).
11. Waits for P-03.

Caveat printed with the theorem: it "is for $\mathsf{NC}^1$ *circuit* size; it does not
seem to translate into a useful statement about *formula* size" (J p. 14:23; M-07,
Section 5). **Kind:** size at fixed depth (logarithmic depth; size in wires).
**Amplification:** by self-reduction.

### Rows LT6 and LT7. Allender, Koucký, Theorems 4.6 and 4.7, the $\mathsf{NC}^1$ parts

Fixed-polynomial thresholds. Sourced (J pp. 14:23, 14:24, page images; M-07 2.1a; M-01
Section 3). Model as row LT5 ($\mathsf{NC}^1$ circuits, fan-in-2 AND, OR, NOT, wires,
depth $O(\log n)$, non-uniform). $c_{CRR}$ is a universal constant, estimated $<10$
(M-01, Section 3).

| | LT6 | LT7 |
| --- | --- | --- |
| 1 | $\#\mathsf L\not\subseteq\mathsf{NC}^1$ (the reading of "separate" is the scout's); $\mathsf P\not\subseteq\mathsf{NC}^1$ derived (M-07 2.1a) | $\mathsf{GapNC}^1\not\subseteq\mathsf{NC}^1$ (contraposition, the scout's); printed (proof p. 14:24): $\mathrm{IMM}_{n,3,n}$ is complete for $\mathsf{GapNC}^1$ under $\le_m^{\mathsf{AC}^0}$; the closure of $\mathsf{NC}^1$ under these reductions and the conclusion $\mathrm{IMM}_{n,3,n}\notin\mathsf{NC}^1$ are the scout's (M-07 2.1a, Thm 4.7, step 3); $\mathsf P\not\subseteq\mathsf{NC}^1$ derived (M-07 2.1a) |
| 2 | $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$: product of $n$ matrices of dimension $2^{\sqrt{\log n}}$, non-negative $n$-bit integer entries | $\mathrm{IMM}_{n,3,n}$: product of $n$ matrices of dimension 3, non-negative $n$-bit integer entries |
| 3 | as LT5 | as LT5 |
| 4 | a lower bound $\omega(n^{2c_{CRR}+4})$ on the size of $\mathsf{NC}^1$ circuits (Thm 4.6, "Similarly for $\mathsf{NC}^1$", p. 14:24) | no $\mathsf{NC}^1$ circuits of size $O(n^{2c_{CRR}+3})$ (Thm 4.7, an equivalence, p. 14:24) |
| 5 | not stated in the source (M-07, 5.3) | not stated in the source; the source reports the conjecture that $\mathsf{GapNC}^1$ coincides with $\mathsf{NC}^1$ (p. 14:24), under which the threshold is false (M-07, 2.1a, the scout's) |
| 6 | no gap stated | no gap stated |
| 7 | the $\mathsf{TC}^0$ reduction of IMM (Lemma 3.11: not pure; size $O(d(n)^2n^{3+2c_{CRR}})$, $O(n^3)$ oracle gates; M-01 Section 3) | as LT6 |
| 8 | as a local circuit in the $\mathsf{NC}^1$ model: not recorded: to be sourced. Recorded: the reduction of Lemma 3.11 is a $\mathsf{TC}^0$ oracle circuit with $O(n^3)$ oracle gates (M-01, Section 3); for the $\mathsf{NC}^1$ case the proof replaces each $\mathrm{MAJ}_\ell$ gate by $\mathsf{NC}^1$ circuitry of size $O(\ell)$ (M-07 2.1) | as LT6 |
| 9 | not recorded: to be sourced (searched R-02, Sections 6, 7) | the same |
| 10 | not recorded: to be sourced (searched as in row LT1) | the same |
| 11 | waits for P-03 | waits for P-03 |
| Kind | size at fixed depth (logarithmic), a fixed polynomial | the same |
| Amplification | self-reduction | self-reduction |

### 2.8 Summary for the target: what is proved, derived and open

| Form | Separation it is for | Proved | Derived | Open |
| --- | --- | --- | --- | --- |
| LT1 composition (K-04) | $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$ | the implication $H'(t)$, $t/\log m\to\infty$ $\Rightarrow$ $T\notin\mathsf{NC}^1/\mathrm{poly}$, $T\in\mathsf P$; the per-level threshold and the ceiling of the route (Prop. 5); the local witness and the limit for robust methods (K-05 O1, O3, M, Cor. M) | $T$ in logspace-uniform $\mathsf{NC}^2$ (sketch); Claim D1 here: (a) $D(T_N)\ge(2-o(1))\log N$ from proved statements only, (b) $(3-o(1))\log N$ on the Ta-1 reading; the Ta-1-reading statements of K-05 | $H'(t)$ for any $t$ with $t(m)/\log m\to\infty$; a per-level gain $\omega(\log m)$ with $k\ge3$ hard (non-parity) levels; Atom$(t)$ for any $t\ge1$ (K-05, Section 7) |
| LT2 composition in print | $\mathsf P\not\subseteq\mathsf{NC}^1$; $\mathsf L\not\subseteq\mathsf{NC}^1$; $\mathsf{AC}^1$ against $\mathsf{NC}^1$; non-uniform $\mathsf{NC}^1$ against uniform $\mathsf{NC}^2$ | the implications as printed (sourced, via M-07 and K-04-prior-art) | the steps marked "scout's" in M-07 Table A | every hypothesis (KRW and its variants) |
| LT3 constant depth (M-08) | $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$ for $f\in\mathsf P$ | the bounds of column 5 (Håstad, sourced via the scout's note; 2026 preprints unrefereed) | the implication (Cor. B1, B2), the exponent analysis (Section 4), Prop. B3 (audited once, no ruling) | $\sup_d(d-1)\varepsilon_d=\infty$ for any $f\in\mathsf P$; the case $1<M<\infty$ |
| LT4 padding (M-08) | no polynomial-size De Morgan formulas for a language of $\mathsf P$ | the step from formulas to $\mathsf{NC}^1/\mathrm{poly}$: K-05 Lemma D | Lemma P, Prop. P2 (audited once, no ruling) | the separation itself (P2 is an equivalence) |
| LT5 Thm 4.5 (M-07) | printed: $\mathsf{NL}$ against $\mathsf{NC}^1$ | the theorem and its threshold (sourced, J p. 14:23) | the step to $\mathsf P\not\subseteq\mathsf{NC}^1$ (M-07 2.1a, audited) | any lower bound for BIMM against $\mathsf{NC}^1$ circuits; the threshold itself |
| LT6, LT7 Thms 4.6, 4.7 | $\#\mathsf L$, $\mathsf{GapNC}^1$ against $\mathsf{NC}^1$ | the theorems (sourced) | the steps to $\mathsf P$ | the thresholds (fixed polynomials) |

Forms for neighbouring separations with the conclusion about $\mathsf{NP}$, $\oplus\mathsf P$
or $\mathsf{EXP}$ against $\mathsf{NC}^1$ (MMW19 Thm 1.4 bullet 2, Thm 1.7 bullets 3 and
6; CJW20 Thms 1.3, 1.4; OPS21 Thm 1.1; Chen and others, frontiers B to E; Atserias,
Müller Thms 1, 25) are rows LO9, LO12, LO13, LO19 and LO21 below. Lipton, Williams (size at depth $n^{1-\delta}$, conclusion
$\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$, which contains the target) is row LO8.

## 3. The seed rows of `e2/BOARD.md` 6.1, corrected against the sheets

Seed row 2 ($\mathsf{NC}^1$ against $\mathsf P$, $T_{m,k}$) is row LT1; seed row 3
($\mathsf{NC}^1$ against $\mathsf P$, unbounded fan-in) is row LT3. The other five seed
rows follow. Seed row 1 splits into two rows (LO1, LO2), since its two thresholds are in two
models. Seed row 5 splits into one row per model (LO9a to LO9c). The corrections are listed
in Section 6.

### Row LO1. $\mathsf{TC}^0$ (majority gates) against $\mathsf{NC}^1$: Allender, Koucký, Corollary 4.3 (1)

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
10. **Relativization.** Not stated in the permitted files for this row (the search of
    Section 4, head, column 10). Chen and others call the
    locality barrier "a circuit-complexity analog of Relativization" (pp. 25:8, 25:10;
    M-06, 5), a general sentence.
11. Waits for P-03.

**Kind:** size at fixed depth, one exponent for all depths. **Amplification:** by
self-reduction.

### Row LO2. $\mathsf{TC}^0$ (threshold gates) against $\mathsf{NC}^1$: Chen, Tell, Theorem 2 and Corollary 3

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
   parity, in its source: IPS Cor. 4, as row LO1, column 5, with the recorded doubt on the
   constant 11. Upper bound for parity, as the paper reports: $n^{1+O(\phi^{-d})}$,
   $\phi\ge(1+\sqrt5)/2$, uniform [PS94] (M-02, 3). "Best" holds for arbitrary constant
   depth only: for depth-two circuits and for depth-three circuits with a top majority
   gate, Chen, Tell report better bounds, still sub-cubic [KW16] (footnote 3, p. 1, as the
   paper reports, not read); for arbitrary constant depth they call the IPS bound the best
   known, as of November 2018 (M-02, 3 and seed check N20).
6. **Gap.** The constant $c$: needed every $c>1$ (Cor. 3), or $c<e^{1/(kd_0)}$ for one
   target (Thm 2); proved $c=1+\sqrt2\approx2.414$, with an $\Omega$ in the exponent. In
   the paper's words the gap "boils down to the precise constant $c>1$" (M-02, 3).
7. **What sets the threshold.** Self-reduction, along a minimum-depth tree: Thm 19,
   Cor. 20, Thm 26 (depth about $k\ln(1/\varepsilon)$ for cost $O(n^{1+\varepsilon})$,
   pp. 7 to 8; optimal under two simplifying assumptions, Appendix B, Prop. 52) (M-02,
   1A).
8. **Local witness.** As row LO1: Proposition 64 lists Chen, Tell [14] with AK10 [3]
   (M-06, Table 2B).
9. **Natural proofs.** As row LO1. Also, as Chen, Tell report: a candidate pseudo-random
   function with $n^{1+O(1/d)}$ wires [MV15] (M-02, 3); Fan, Li, Yang Theorem 1.1: from a
   depth-$d_0$ $\mathsf{TC}^0$ PRF, for $d\ge d_0+4$ a depth-$d$ $\mathsf{TC}^0$ PRF with
   $n^{1+c\phi^{-d}}$ wires (R-02, Section 5).
10. **Relativization.** Not stated in the permitted files (the search of Section 4,
    head, column 10); to be sourced.
11. Waits for P-03.

**Kind:** size at fixed depth; the exponent decays as $c^{-d}$, the threshold is on the
base $c$. **Amplification:** by self-reduction.

### Row LO8. $\mathsf{NC}$ against $\mathsf P$: Lipton, Williams, Theorem 1.1 and Corollary 3.2

1. **Separation.** Printed: $\mathsf{NC}\ne\mathsf P$ (Cor. 3.2, p. 9; uniformity of
   $\mathsf{NC}$ n.s.); p. 2: P separated "from polynomial-size, $n^{o(1)}$-depth
   circuits". $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$: the scout's derivation
   (M-03, 7 (b)), which M-03 marks "Not audited". It contains the target: $\mathsf{NC}^1\subseteq\mathsf{NC}$ (M-07, row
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
10. **Relativization.** Not stated in the permitted files (the search of Section 4,
    head, column 10); to be sourced.
11. Waits for P-03.

Other forms of the same paper recorded by the sheets: Corollary 1.3 (p. 3): either QBF is
not solvable in time $n^{1+\varepsilon}$ for some $\varepsilon>0$, or
$\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$ (M-03, 5; M-07, A15: the reading as an
implication is the scout's); Theorem 1.2 (QBF time against CircEval size and depth,
p. 3). **Kind:** size at nearly linear depth (a size and depth pair). **Amplification:**
by self-reduction.

### Row LO9. $\mathsf{EXP}$ against polynomial-size formulas: Oliveira, Pich, Santhanam, Theorem 1.1 items 2, 5, 6 (seed row 5)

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

| | LO9a: item 5 | B9b: item 6 | B9c: item 2 |
| --- | --- | --- | --- |
| 3. Model | $B_2$-formulas: all two-bit gates; leaves | De Morgan ($U_2$) formulas: fan-in-2 AND, OR, literals at the leaves; leaves | $U_2$-Formula-$\oplus$: $U_2$ formulas whose leaves are literals, constants or parities of any arity; leaves |
| 4. Threshold | $\notin B_2\text{-}\mathsf{Formula}[N^{2+\varepsilon}]$ (Thm 1.1 item 5, p. 5) | $\notin U_2\text{-}\mathsf{Formula}[N^{3+\varepsilon}]$ (item 6, p. 5) | $\notin U_2\text{-}\mathsf{Formula}\text{-}\oplus[N^{1+\varepsilon}]$ (item 2, p. 5) |
| 5. Best proved, same model and measure | for Gap-MKtP only in another regime: Thm 1.2 item 2 ($s_1=2^{(1-\delta)n}$, $s_2=2^{n-1}$): $\notin B_2\text{-}\mathsf{Formula}[N^{2-\varepsilon}]$. Explicit functions in $\mathsf P$: $N^{2-o(1)}$ [44] (Table 1, as the paper reports) | for Gap-MKtP only in other regimes: Thm 1.2 item 1: $N^{3-\varepsilon}$; Thm 1.3 ($s_1=Cn^2$, $s_2=2^{(\alpha/2)n-2}$): $N^{2-\alpha}$. Explicit in $\mathsf P$: $N^{3-o(1)}$ [20, 58, 17] (Table 1, as the paper reports) | for Gap-MKtP: n.s.; the paper calls $N^{1.01}$ "obvious" in quotation marks (p. 10). Inner product: $\notin U_2\text{-}\mathsf{Formula}\text{-}\oplus[N^{1.99}]$, Tal [59] (p. 10, as the paper reports): another problem |
| 6. Gap | no gap stated for Gap-MKtP in the regime of the threshold; for explicit functions in $\mathsf P$, another problem, the exponents are $2-o(1)$ and $2+\varepsilon$ (column 5) | as CJW20 reports, before CJW20 "the 'gap' between the magnification threshold and known lower bounds was $n^{3+\varepsilon}$ versus $n^{2-\varepsilon}$" (M-05, 13.3) | no gap stated for Gap-MKtP |

### Row LO11. $\mathsf{NP}$ against $\mathsf P/\mathrm{poly}$: Gap-MCSP, Oliveira, Pich, Santhanam, Theorem 1.4 (seed row 6)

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
6. **Gap.** No gap stated for Gap-MCSP against circuits. For other problems (explicit
   functions in $\mathsf P$; MCSP$[n^{o(1)}]$ by CJW20's sentence) the bound is linear,
   against the threshold $N^{1+\varepsilon}$; CJW20 p. 1337: "an $n^{1+\varepsilon}$-size lower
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
9. **Natural proofs.** As row LO9, column 9, for OPS21.
10. **Relativization.** Not mentioned in OPS21 (M-04, 8).
11. Waits for P-03.

**Kind:** size at unbounded depth (circuit size, gates).

### Row LO18. $\mathsf L$ against $\mathsf P$: tree evaluation (seed row 7)

1. **Separation.** Cook, McKenzie, Wehr, Braverman, Santhanam (journal-layout author
   copy; M-07, 2.3): Corollary 3.3 gives $BT_d(h,k)\notin\mathsf L$, hence
   $\mathsf L\ne\mathsf{LogCFL}$ (Fact 1); p. A:41: proving the Thrifty Hypothesis for the
   deterministic case "would separate L from P". M-07 Table A, row A7, records a step to
   the target: chain (1) of the same paper, $\mathsf{NC}^1\subseteq\mathsf L$ (printed,
   p. A:2; uniformity of $\mathsf{NC}^1$ n.s.), gives a problem in $\mathsf P$ outside
   $\mathsf{NC}^1$, in the uniformity of (1) (the scout's step).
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
8. **Local witness.** Not recorded: to be sourced (searched M-06; M-07, 2.3).
9. **Natural proofs.** Not recorded: to be sourced (searched R-02, Sections 6, 7).
10. **Relativization.** Not stated in the permitted files (the search of Section 4,
    head, column 10); to be sourced.
11. Waits for P-03.

**What the seed row says and the sheets do not hold.** The "conjectured bound
$\Omega(\log^2n)$ that failed" and the "upper bound $O(\log n\log\log n)$": the sheets
record only the title of Cook, Mertz as Crossref holds it, "Tree Evaluation Is in Space
$O(\log n\cdot\log\log n)$" (M-07, 0.3), and Theorem 6.4 ($\mathrm{TreeEval}_{k,d,h}\in
\mathsf L$ if $d\ge(\log k)^{\Omega(1)}$, p. 19; M-07, 2.4). The space bound as a
statement, and the conjecture it refutes: not recorded, to be sourced (issue K-07). The
depth form of tree evaluation under KRW (Cook, Mertz, Thm 6.5) is row LT2, entry M-07 A8.

**Kind:** another measure (branching-program states as a function of the height).
**Amplification:** none.

## 4. Further threshold statements that the sheets record

One row per separation and model, as far as the sheets allow; where one source states
several items for one separation and one model, they share a row. Rows are compact
tables. Columns 9, 10 and 11 are given once per table, **for every row of that table**,
by source, since the sheets record them per paper and not per theorem. "Kind" and
"Ampl." are the two further fields of Section 1. Every statement is sourced as its sheet
records it (version read as there), unless marked.

**Columns 9 and 10, by source** (used by the tables below; the cell of a row says which
source applies).

- **AK10** (M-01, Section 4). The argument of Section 8 is made for BFE and
  $\mathsf{TC}^0$: for rows on BFE (LO1, LO3) as row LO1, column 9. For the other
  problems of AK10 (LO4 to LO7) the sheet records no sentence for that problem; the
  model-level sentence recorded is p. 30: the barrier is taken as serious for
  $\mathsf{TC}^0$, because of the Naor, Reingold generator, and as less clear for
  $\mathsf{ACC}^0$. Rel.: not stated in M-01 (searched).
- **CT19** (M-02). The sentences of row LO2, column 9, are model-level (threshold
  circuits of depth $d$ with about $n^{1+c^{-d}}$ wires), recorded in R-02 and M-02 for
  that model, not for a problem; they apply to every CT19 row in that model. Rel.: not
  stated in M-02 (searched).
- **OS18** (M-04, 8). NP: magnification "circumvents" the barrier (abstract); approaches
  via magnification "appear to avoid" it; the magnification step "seems to destroy the
  density" of a natural property; open problem 2: "the magnification approach in its
  general form is not naturalizable"; Appendix B, Prop. 46: for fixed $d\ge2$, if
  $(1,9/10)$-MCSP-$\mathsf{AC}^0_d[2^{n^{1/d}}]\in\mathsf P$ there is a natural property
  against $\mathsf{AC}^0_d[2^{n/2}]$ in quasi-polynomial time. Rel.: listed among barriers
  in general; nothing on magnification and relativization.
- **OPS21**: as row LO9, columns 9 and 10.
- **MMW19** (M-05, 11). NP: the barrier "strongly suggests that MCSP$[n^c]$ is *not* in P
  for sufficiently large $c$"; p. 5: the consequences are "not the sort of barrier that
  arises with relativization [BGS75], natural proofs [RR97], and algebrization". Rel.:
  Theorems 1.1, 1.2 hold for "an arbitrary oracle" $A$ (p. 2); the paper draws no
  conclusion about relativization (scout's reading).
- **CJW19** (M-05, 11). NP: a proof by magnification "would violate the 'largeness
  condition' of natural proofs" (p. 1241). Rel.: not mentioned.
- **CJW20** (M-05, 11). NP and Rel.: "Well-known complexity barriers [1, 14, 56]" listed,
  nothing more in the STOC text; ECCC only: the standard barriers "do not directly stand
  in the way" of its open problems (1) to (3). Locality: "our magnification result for
  probabilistic formulas is also subject to this barrier" (as the paper reports of
  [18]).
- **CHO22** (Chen and others 2022; M-06, 5): lower bounds of frontiers A3 to E3 and A4 to
  D4 "do naturalize" (footnote 7); locality is "a circuit-complexity analog of
  Relativization" (pp. 25:8, 25:10). R-02, Section 6 lists the frontier bounds B3, C3,
  D3.1, D3.2, B4, C4, D4 under that footnote.

**Column 10, "not stated" (run 277).** A search for "relativ" in every file of Section 0
finds only: M-04, 8 (OS18 lists relativization among barriers in general; OPS21 does not
mention it); M-05, 11 (MMW19: Theorems 1.1, 1.2 hold for an arbitrary oracle; CJW19:
not mentioned; CJW20: listed among barriers); M-06, 5 (locality as an analog of
relativization); M-07, 2.2 (Murray, Williams: Theorem 2 is non-relativizing, by an oracle
of Theorem 19; Santhanam, Williams relativizing). A row whose source is not among these
has "not stated" in column 10 after that search.

**Column 11, for every row of Section 4:** waits for P-03.

### 4.1 Rows from Allender, Koucký and Chen, Tell beyond LO1, LO2 (cols. 9, 10: AK10 or CT19)

| Row | 1. Separation | 2. Problem | 3. Model; basis; measure; depth; uniformity | 4. Threshold (source) | 5. Best proved, same model | 6. Gap | 7. What sets it | 8. Local witness | Kind; Ampl. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LO3 | $\mathsf{TC}^0\ne\mathsf{NC}^1$; also $\mathsf{ACC}^0$, $\mathsf{CC}^0$ | any $f$ computed by $\mathsf{NC}^1$ circuits (fan-in-2 AND, OR, unary NOT) of depth $d(n)$; NOT gates on a path counted (scout's reading of p. 5) | $\mathsf{TC}^0$ (MAJ, NOT), resp. $\mathsf{ACC}^0$, $\mathsf{CC}^0$; wires; constant depth; non-uniform | no $\mathsf{TC}^0$ circuits of size $O(3^{d(n)})$ (Cor. 4.4, J-a p. 22) | not stated for general $f$; for BFE as row LO1 | no gap stated | the proof goes through a balanced formula of size $2^{d(n)}$ and BFE (p. 22), then Thm 4.2 with Prop. 3.9 | as row LO1 (through BFE) | size at fixed depth, as a function of the $\mathsf{NC}^1$ depth; self-reduction |
| LO4 | $\mathsf{CC}^0\ne\mathsf{TC}^0$; also $\mathsf{ACC}^0$ | $\mathrm{MAJ}$ | $\mathsf{CC}^0$ (MOD-$q$ gates only), resp. $\mathsf{ACC}^0$; wires; constant depth; non-uniform | for some $\varepsilon>0$: requires $\Omega(n^{1+\varepsilon})$ wires (Cor. 4.3 (2), p. 21); CT19 Thms 6, 25: the $n^{1+c^{-d}}$ form for MAJ in $\mathsf{ACC}^0$ (M-02 1A; statements not recorded in full) | "no superlinear lower bound known" for MAJ in $\mathsf{ACC}^0$ (CT19 p. 6, as the paper reports; measure n.s.) | from no superlinear bound to $n^{1+\varepsilon}$ | Thm 3.8 (p. 15): MAJ self-reduction with $O(n^{1+\varepsilon})$ wires, a linear number of gates | the pure reduction of Thm 3.8 is itself an oracle circuit of $O(n^{1+\varepsilon})$ wires with oracle gates on $\le n^\varepsilon$ inputs (M-01, seed check N14 (a)); not in Prop. 64 with parameters | size at fixed depth, one exponent; self-reduction |
| LO5 | $\mathsf{CC}^0\ne\mathsf{ACC}^0$ | $\mathrm{AND}$ | $\mathsf{CC}^0$; wires; constant depth; non-uniform | for some $\varepsilon>0$: requires $\Omega(n^{1+\varepsilon})$ wires (Cor. 4.3 (3)); CT19 Thm 7, Cor. 23 (M-02 1A; not recorded in full) | $n\cdot f_d(n)$ with $\omega(1)\le f_d(n)\le\log^*n$ for any $d\ge2$ [Cha+06] (CT19 p. 6, as the paper reports; measure n.s.) | from $n\cdot\omega(1)$ to $n^{1+\varepsilon}$ | Prop. 3.3: AND self-reduction, $O(n)$ wires | none in M-06 for AND; the pure reduction of Prop. 3.3 (M-01, 3) | size at fixed depth; self-reduction |
| LO6 | $\mathsf{NL}\not\subseteq\mathcal C$, $\mathcal C\in\{\mathsf{TC}^0,\mathsf{ACC}^0,\mathsf{CC}^0\}$ (contraposition, the scout's, M-07 B1) | $\mathrm{BIMM}_{n,2^{\sqrt{\log n}}}$; CT19: $\mathrm{BIMM}_{n,n^{o(1)}}$ | AK10 classes, wires, constant depth, non-uniform; CT19: $\mathsf{TC}^0$ with threshold gates, wires, depth $d$ | AK10 Thm 4.5 with $\mathcal C$ in place of $\mathsf{NC}^1$: $\Omega(n^{1+\varepsilon})$ (J p. 14:23); CT19 Thm 24 (Thms 50, 51): the $n^{1+c^{-d}}$ form with $c=e^{1/(kd_0)}$ (M-02 1A) | not stated in the source | no gap stated | AK10: Prop. 3.10, BIMM self-reduction (as row LT5, column 7); CT19: Thm 24 through Thms 50, 51 (M-02 1A), the self-reduction not recorded in M-02 | the oracle circuit of Prop. 3.10, depth $O(1/\varepsilon)$, size $O(nd^2)$ wires, $O(n)$ oracle gates (as row LT5, column 8); as a local circuit in the sense of Definition 11: not recorded | size at fixed depth; self-reduction |
| LO7 | $\#\mathsf L\not\subseteq\mathsf{TC}^0$; $\mathsf{GapNC}^1\subseteq\mathsf{TC}^0$ iff a size bound | $\mathrm{IMM}_{n,2^{\sqrt{\log n}},n}$; $\mathrm{IMM}_{n,3,n}$ | $\mathsf{TC}^0$ (MAJ, NOT); wires; constant depth; non-uniform | Thm 4.6: $\omega(n^{2c_{CRR}+4})$; Thm 4.7: beyond $O(n^{2c_{CRR}+3})$ (J pp. 14:23, 14:24) | not stated in the source | no gap stated | Lemma 3.11, the $\mathsf{TC}^0$ reduction of IMM (not pure) | the reduction of Lemma 3.11, a $\mathsf{TC}^0$ oracle circuit with $O(n^3)$ oracle gates (M-01, 3); as a local circuit in the sense of Definition 11: not recorded | size at fixed depth, a fixed polynomial; self-reduction |

Also printed in AK10 and recorded in M-01: Theorem 4.2 itself (an equivalence for any
problem with the self-reducibility property, for $\mathsf{AC}^0$, $\mathsf{ACC}^0$,
$\mathsf{CC}^0$, $\mathsf{TC}^0$, $\mathsf{NC}^1$; for $\mathsf{NC}^1$ the paper states
no depth); Theorem 6.1 (MAX-CLIQUE approximation; statement only); Theorem 5.1 (limits:
a strongly downward self-reducible $f$ is in $\mathsf{NC}$). These are not thresholds of
a separation and have no row.

### 4.2 $\mathsf{EXP}$ against $\mathsf{NC}^1$ in further models (rows LO9d to LO9g)

| Row | 1 | 2 | 3. Model; basis; measure; depth; uniformity | 4. Threshold (source) | 5. Best proved, same model | 6. Gap | 7. What sets it | 8. Local witness | Kind; Ampl.; cols. 9, 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LO9d | $\mathsf{EXP}\not\subset\mathsf{NC}^1$ | MKtP$[n^\alpha]$ (C20-2), MKtP$[(\log n)^d]$ (C20-5), "a subexponentially-sparse problem computable in $2^{n^{o(1)}}$ time" (C20-6, a sentence without number or proof); $n$ the input length | probabilistic De Morgan formulas: AND, OR, NOT; leaves; depth n.s.; uniformity n.s. (scout's reading: non-uniform) | C20-2 (Thm 1.3 (2), p. 1336): $\exists\varepsilon>0$ $\forall$ small $\alpha$: no $n^{2+\varepsilon}$-size probabilistic formulas. C20-5 (Thm 1.4 (2)): for any unbounded $f(n)$, $\exists d$: no $n^2(\log n)^{f(n)}$-size ones | same problem family and model, proved: M-05 row P-1 (Thm 1.5 (1)): MKtP$[t(n)]$, $c\log n<t(n)\le n/20$, no probabilistic formulas of size $n^{2-K/\log\log n}/t(n)$; gap form M-05 row P-3 (Thm 5.2) | CJW20 p. 1337: "an arbitrarily small gap between the magnification threshold and known lower bounds for probabilistic formulas". Derived here, from M-05 row P-1 with $t=n^\alpha$: proved exponent $2-\alpha-o(1)$ against needed $2+\varepsilon$ | compression of a sparse problem: Thm 5.1, adapted from CJW19 (for $f$ of sparsity $S$, $H$ on $\Theta(\log S)$ bits; as the paper reports; M-05, 2) | none with parameters in the sheets: CHO22 says the probabilistic-formula result is subject to the barrier "based on ideas analogous" to frontier D, with no statement (M-06 Table 2C) | size at unbounded depth; compression of a sparse problem; cols. 9, 10: CJW20, and Fan, Li, Yang p. 22: the $n^{2-o(1)}$ bound for MCSP against probabilistic $U_2$-formulas rests on a derandomized shrinkage theorem; Tal's shrinkage "is black-box natural" (R-02, 6) |
| LO9e | $\mathsf{EXP}\not\subset\mathsf{NC}^1$ | MKtP$[p(N)]$ (M-05 row M-12; MMW19 Thm 1.7 bullet 6); MCSP$^{\mathsf{EXP}}[n^{10}]$ (M-05 row M-18, a sentence) | circuits; basis n.s.; size measure n.s.; depth $O(\log N)$; non-uniform (p. 5) | no $N\cdot\mathrm{poly}(p(N))$-size $O(\log N)$-depth circuits (Thm 1.7, p. 4; proof omitted, "each claim follows easily", p. 10); M-05 row M-18: no quasi-linear size circuits of logarithmic depth | not stated in the source; "proving even lower bounds for $O(N)$-size $O(\log N)$-depth circuits remains an open challenge" (p. 3) | no gap stated | the unconditional constructions M-05 row M-U4 (MKtP$^A$ with oracle gates for $B\in\mathsf{TIME}[2^{O(p(N))}]^A$ of input length $\ell(\log N)\cdot\mathrm{poly}(\log\log N)$; M-05, 6) | M-05 row M-U4, as in column 7; for MCSP$^{\mathsf{EXP}}[n^{10}]$: M-05 row M-U1 (any oracle $A$); CHO22 Prop. 64 row [40] is stated for MCSP$[s]$ without oracle: $\mathsf{MCSP}[s]\in[O(N/\mathrm{poly}(s)),\mathrm{poly}(s),O(n/\log s)]\text{–}\mathsf{Circuit}[N/\mathrm{poly}(s)]$ | size at fixed depth (logarithmic); compression; MMW19 |
| LO9f | $\mathsf{EXP}\not\subseteq\mathsf{NC}^1$ | $\mathsf{MKtP}[n^c,2n^c]$; Thm 14: $\mathsf{MKtP}[(\log N)^d,(\log N)^d+c\log N]$ | $\mathsf{AC}^0\text{-}\mathsf{XOR}$; size = gates; depth of the $\mathsf{AC}^0$ part n.s. in the statement; uniformity n.s. (scout's reading: non-uniform) | frontier A1 (p. 25:3): $\notin\mathsf{AC}^0\text{-}\mathsf{XOR}[N^{1.01}]$ for large $c$; Thm 14 (p. 25:14) (M-06, Table 2A) | for this problem: M-06, 3 records that frontier item A4 "is about $\mathsf{MKtP}[n^c,2n^c]$ (p. 25:3; Theorem 15, p. 25:14)", and that the $\mathsf{AC}^0$ lower bounds for MCSP (MKtP) via pseudorandom restrictions "localize in a very strong sense" (Section 5.2.1, p. 25:35); the statement of A4 (model, size) is not recorded in M-06: to be sourced. The localized form A3$^{\mathcal O}$ of item A3 is a bound for Majority against oracle $\mathsf{AC}^0[\oplus]$ circuits (Prop. 40; M-06, 3): another problem and another model | no gap stated for this problem | the proof of Thm 14 cites [43] for $\mathsf{AND}_{O(N)}\text{-}L_{O(\theta(N))}\text{-}\mathsf{XOR}$ with $L\in\mathsf{EXP}$ | A1$^{\mathcal O}$, Prop. 40: $\mathsf{AND}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$, oracle fan-in $\mathrm{poly}(n)$, number of oracle gates n.s. (M-06, Table 2A) | size at small fixed depth; compression of a gap problem; CHO22 |
| LO9g | $\mathsf{EXP}\not\subset\mathsf{Formula}[\mathrm{poly}(n)]$, resp. $\mathsf{BP}$, $\mathsf{AC}_d[m_\star]$, $\mathsf{TC}_d$, $\mathsf{Circuit}$ | search-MKtP (CJW19 Thm I.6 "Moreover", J-18) | as rows J-11 to J-17 of M-05: $U_2$-Formula-$\oplus$, $B_2$, $U_2$ (leaves); BP (size as in [Juk12]); $\mathsf{AC}_{d+2}[m_\star]$ (gates); $\mathsf{TC}_{d+O(\log1/\varepsilon)}$ (wires); $\mathsf{Circuit}$ (unit n.s.); non-uniform (p. 1242) | thresholds $n\cdot\mathrm{poly}(s)$, $n^2\cdot\mathrm{poly}(s)$, $n^3\cdot\mathrm{poly}(s)$, $n^2\cdot\mathrm{poly}(s)$, $n\cdot\mathrm{poly}(s)$, $n^{1+\varepsilon}$, $n\cdot\mathrm{poly}(s)$ for items 2, 3, 4, 5, 6, 7, 1 (M-05, J-11 to J-18) | same problem: n.s.; for Gap-MKtP, as CJW19 reports: no De Morgan formulas of size $n^{2-\varepsilon}$ ([2] adapting [10]; M-05, J-14) | no gap stated for this problem | not recorded in M-05 for the search version | none in M-06 for search-MKtP | size; compression; CJW19 |

### 4.3 $\mathsf{EXP}$ against other classes (rows LO10a to LO10f)

| Row | 1 | 2 | 3. Model; basis; measure; depth; uniformity | 4. Threshold (source) | 5. Best proved, same model | 6. Gap | 7. What sets it | 8. Local witness | Kind; Ampl.; cols. 9, 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LO10a | $\mathsf{EXP}\not\subseteq\mathsf{Circuit}[\mathrm{poly}]$ ($\mathsf{SIZE}(\mathrm{poly})$, $\mathsf P/\mathrm{poly}$) | Gap-MKtP$[2^{\beta n},2^{\beta n}+cn]$ (OPS-1); MKtP$[N^\varepsilon,N^\varepsilon+5\log N]$ (OS-6, OS-7); MKtP$[p(N)]$ (M-05 row M-11); exact MKtP (M-05 row M-15, a sentence) | OPS-1: fan-in two, any fixed basis, gates, unbounded depth; OS-6: SIZE, basis n.s., gates, depth n.s.; M-05 row M-11: basis and measure n.s., depth $\mathrm{poly}(p(N))$; M-05 row M-15: depth $N^\varepsilon$; all non-uniform | OPS-1: $N^{1+\varepsilon}$ (Thm 1.1 item 1); OS-6: a fixed $\delta>0$, every $\varepsilon$: $N^{1+\delta}$ (Thm 3 = Thm 22); OS-7 is the equivalence form; M-05 row M-11: $N\cdot\mathrm{poly}(p(N))$ at depth $\mathrm{poly}(p(N))$; M-05 row M-15: $N^{1+\varepsilon}$ at depth $N^\varepsilon$ | for these problems: none unconditional (OS18: EXP-hard under non-uniform reductions, as reported). Explicit functions in $\mathsf P$, as reported: $\mathsf P\not\subseteq\mathsf{Circuit}[cN]$ (OPS21 Table 1); "the $5n$ circuit size lower bound" [IM02] (OS18) | no gap stated for these problems; for other problems the bounds of column 5 are linear | OPS-1 restates OS18 Thm 3; for Gap-MKtP, CHO22 Prop. 64 row [43] (as row LO9); MMW19: M-05 row M-U4 | Gap-MKtP: $[N,\mathrm{poly}(s),1]\text{–}\mathsf{Formula\text{-}XOR}[N\cdot\mathrm{poly}(s)]$ (M-06, 2B); MKtP: M-05 row M-U4 | size at unbounded depth (OPS-1, OS-6), or at a stated depth (M-05 row M-11, M-05 row M-15); compression; OPS21, OS18, MMW19 |
| LO10b | $\mathsf{EXP}\not\subseteq\mathsf{TC}^0_2[\mathrm{poly}]$ | Gap-MKtP (OPS-3) | AND-THR-THR-XOR: top AND, two threshold layers, parities at the bottom; gates; depth 4 counting the XOR layer (scout's remark); non-uniform | $N^{1+\varepsilon}$ (item 3) | in this model: n.s.; Table 1: $\mathsf P\not\subseteq\mathsf{MAJ}\circ\mathsf{THR}\circ\mathsf{THR}[N^{3/2-o(1)}]$ [30], another model (top MAJ); the table row states no unit, but by the caption and p. 4, $\mathfrak C[s]$ counts gates (M-04, OPS-3) | no gap stated (another model) | as LO10a | as LO9 (Formula-XOR form of [43]) | size at fixed depth; compression; OPS21 |
| LO10c | $\mathsf{EXP}\not\subseteq\mathsf{MAJ}^0_d\{\mathrm{poly}\}$ | Gap-MKtP (OPS-4) | majority gates over literals; **wires**; depth $2d'+d+1$; non-uniform | $\notin\mathsf{MAJ}^0_{2d'+d+1}\{N^{1+(2/d')+\varepsilon}\}$ (item 4; $d'$: "for a choice of $d'\ge1$" in the proof) | Table 1: $\mathsf P\not\subseteq\mathsf{TC}^0_d[N^{1+\exp(-d)}]$ (wires) [25]; threshold gates, a larger gate set | no gap stated for this problem | as LO10a | as LO9 | size at fixed depth; compression; OPS21. Whether item 4 gives the abstract's $\mathsf{TC}^0[N^{1+\varepsilon}]$ item: issue M-14, open |
| LO10d | $\mathsf{EXP}\not\subseteq\mathsf{BP}[\mathrm{poly}]$ | Gap-MKtP (OPS-7); search-MKtP (J-18 item 5) | deterministic branching programs; basis n.s.; size, unit n.s.; length n.s.; non-uniform | $N^{2+\varepsilon}$ (item 7) | for Gap-MKtP in another regime: Thm 1.2 item 3, $N^{2-\varepsilon}$; explicit in $\mathsf P$: $N^{2-o(1)}$ [44] (Table 1) | no gap stated for Gap-MKtP; for explicit functions, another problem, $2-o(1)$ against $2+\varepsilon$ | as LO10a | as LO9 | size; compression; OPS21 |
| LO10e | $\mathsf{EXP}\not\subseteq\mathsf{AC}^0[6]$ | Gap-MKtP (OPS-8) | $\mathsf{AC}^0[6]$; gate set n.s. (the proof speaks of "mod 6 gates"); gates; depth n.s.; non-uniform | $N^{1+\varepsilon}$ (item 8) | n.s.; Table 1: quasi-$\mathsf{NP}\not\subseteq\mathsf{ACC}^0_d[\mathrm{poly}]$ [43]; caption: non-trivial bounds for $\mathsf E$ against $\mathsf{ACC}^0_d$ are open | no gap stated | as LO10a | as LO9 | size at fixed depth; compression; OPS21 |
| LO10f | $\mathsf{EXP}\not\subset\mathsf{TC}^0$; $\mathsf{EXP}\not\subset\mathsf{TC}_d[\mathrm{poly}]$ | MKtP$[N^{\varepsilon/c}]$ (M-05 row M-13); search-MKtP (J-18 item 7) | M-05 row M-13: $\mathsf{TC}^0$, basis and measure n.s., depth $O(1/\varepsilon)$; J-18: threshold gates, wires, depth $d+O(\log1/\varepsilon)$; non-uniform | M-05 row M-13: $\exists\varepsilon\ \forall c\ge1$: no $N^{1+\varepsilon}$-size $O(1/\varepsilon)$-depth circuits (Thm 1.7 bullet 7); J-18: $n^{1+\varepsilon}$ | n.s. for these problems | no gap stated | M-05 row M-U4; CJW19 n.s. | M-05 row M-U4 | size at fixed depth; compression; MMW19, CJW19 |

Also recorded: OS-8 (OS18 Thm 24): MKtP$[(\log N)^d,(\log N)^d+5\log N]$ not in
$\mathsf{BPTIME}(N\,\mathrm{polylog}N)/\mathrm{polylog}N$ gives
$\mathsf{EXP}\not\subseteq\mathsf{SIZE}(\mathrm{poly})$; a machine model, time, uniform with
advice; best bound n.s. (M-04, row OS-8). Kind: time; compression.

### 4.4 $\mathsf{NP}$, $\mathsf{NQP}$, $\oplus\mathsf P$ against $\mathsf{NC}^1$, polynomial-size formulas, $\mathsf{TC}^0$ (rows LO12a to LO12e, LO13, LO14)

| Row | 1 | 2 | 3. Model; basis; measure; depth; uniformity | 4. Threshold (source) | 5. Best proved, same model | 6. Gap | 7. What sets it | 8. Local witness | Kind; Ampl.; cols. 9, 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LO12a | $\mathsf{NP}\not\subseteq\mathsf{Formula}[\mathrm{poly}]$ (OS-1, OS-3, OS-9); $L\notin\mathsf{Formula}[2^{m^\delta}]$ for some $L\in\mathsf{NP}$ (OS-2); $\{f_{m(n)}\}$ without formulas of size $\ell(n)$ (OS-4); $2^{\Omega(n)}$-size circuits for $L\in\mathsf{NP}$ (OS-10); $2^{\Omega((\log m)^{1/\gamma})}$ i.o. (OS-13) | $(1,1-\delta)$-MCSP$[s]$ with $s=n^k,\delta=n^{-k}$ (OS-1, OS-2), $s=2^{o(n)},\delta=2^{-o(n)}$ (OS-3), any (OS-4); MCSP$[2^{\sqrt n}]$ average case (OS-9); MCSP$[s]$ average case (OS-10, OS-13) | formulas; basis n.s. (negations at the leaves, constants allowed); leaves; depth n.s.; non-uniform (M-04, 1, 2) | OS-1: $\notin\mathsf{Formula}[N(\log N)^{O(1)}]$; OS-2, OS-3: $N^{1+\varepsilon}$; OS-4: $N\cdot\ell(n)$; OS-9: no $o(N)$-size formulas on average; OS-10: $\Omega(N^\delta)$; OS-13: $N^{o(1)}$ (OS18 Thms 1, 5, 17, 27, Lemma 16, Cor. 30) | OS18 reports: $(1,1-\delta)$-MCSP$[s]\notin\mathsf{Formula}[N^{2-o(1)}]$ for other parameters (intro; Thm 47 attributed to [HS17]; App. C.1), "not good enough" since $\delta$ is too small; MCSP$[2^{\sqrt n}]$ not in nearly quadratic formulas in the worst case [HS17]. **Recorded doubt** (M-04, 7): OPS21 footnote 14 doubts the proof sketch of [HS17, Lemma 27, Thm 28], says it "can be easily fixed"; carried to OS-1 to OS-4, OS-9, OS-10 | for $(1,1-\delta)$-MCSP: parameters differ between threshold and bound; no gap stated in the same regime | OS18 row of Prop. 64: $\mathsf{MCSP}[(s,0),(s,\delta)]\in[N,\mathrm{poly}(s/\delta),1]\text{–}\mathsf{Formula}[N\cdot\mathrm{poly}(s/\delta)]$ (M-06, 2B) | the same circuit | size at unbounded depth; compression of a gap problem; OS18 |
| LO12b | $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | $(1,1-\delta)$-MCSP$[n^k]$ (OS-5); MCSP$[n^c]$ average (OS-12); $k$-Vertex-Cover, $k=(\log n)^C$ (OS-16); $(n-k)$-Clique, $k=(\log n)^C$ (frontier E) | $\mathsf{AC}^0_d$; basis n.s. ("unbounded fan-in"); gates; depth $d$; non-uniform | OS-5: $\exists k\ \forall d\ \exists\varepsilon_d$: $\notin\mathsf{AC}^0_d[N^{1+\varepsilon_d}]$; OS-12: $\mathsf{AC}^0[N^\gamma]$ on average; OS-16: $\forall d\ \exists\varepsilon$: $\notin\mathsf{AC}^0_d[m^{1+\varepsilon}]$; E1/Prop. 31: $\exists\varepsilon\ \forall d$: $\notin\mathsf{AC}^0_d[m^{1+\varepsilon}]$ | OS-5: for $s=n^{\omega(1)}$ and fixed $\delta<1/2$, $\notin\mathsf{AC}^0_d[N^\ell]$ for all $d,\ell$ (Thm 55); for $s=2^{(1-o(1))n}$ some $\varepsilon$ (Thm 53): other parameters. OS-16: n.s. (only conditional bounds under ETH) | for MCSP: the proved bounds are in other parameter regimes, "not good enough because $s$ is too large" (OS18); no gap stated | Vertex Cover: kernelization; CHO22 row [46]: $[1,(\log n)^{4C},1]\text{–}\mathsf{AC}^0_d[m^{1+\varepsilon}]$; Clique: [46]'s kernelization circuit (M-06, 2A, E) | Vertex Cover as column 7; Clique: E1$^{\mathcal O}$, Prop. 51: $(\mathsf{AC}^0_d)^{\mathcal O}[m^{1+\varepsilon_d}]$, a single oracle gate of fan-in $O((\log n)^{4C})$; MCSP as LO12a | size at fixed depth; compression (kernelization); OS18, CHO22 (E3$^{\mathcal O}$: Parity against $(\mathsf{AC}^0)^{\mathcal O}$ with total oracle fan-in $n/(\log n)^{\omega(1)}$, Prop. 51) |
| LO12c | $\mathsf{NP}\not\subset\mathsf{NC}^1$; "NP does not have polynomial-size formulas" | search-MCSP$^A[s(n)]$, $A\in\mathsf{PH}$ (M-05 row M-3); MKTP$[p(N)]$ (M-05 row M-9); compression to $(\log N)^c$-size $A$-oracle circuits (M-05 row M-16, a sentence) | circuits; basis n.s.; size measure n.s.; depth $O(\log N)$; non-uniform (p. 5) | no circuits of size $N\cdot\mathrm{poly}(s(n))$ (resp. $N\cdot\mathrm{poly}(p(N))$, $N\cdot\mathrm{poly}(\log N)$) and depth $O(\log N)$ (MMW19 Thm 1.4 bullet 2, Thm 1.7 bullet 3) | n.s.; "proving even lower bounds for $O(N)$-size $O(\log N)$-depth circuits remains an open challenge" (p. 3); another problem and model, abstract only: MCSP$[2^{\sqrt n}]$ has no $N^{1.99}$-size formulas [HS17] (as the paper reports) | no gap stated | M-05 row M-U1, M-05 row M-U2: uniform AC circuits with $\Sigma_3\mathrm{SAT}^A$ oracle gates of input $\tilde O(\ell(n))$, size $\tilde O(2^ns(n)^2)$ (M-05 row M-U1), resp. Circuit-Min-Merge$^A$ oracle gates of input $\ell(n)$, size $\tilde O(2^ns(n)/\ell(n))$ (M-05 row M-U2); depth $O(n/\log\ell(n))$ | M-05 row M-U1, M-05 row M-U2 (for MCSP$^A$, any oracle); CHO22 Prop. 64 row [40], stated for MCSP$[s]$ without oracle | size at fixed depth (logarithmic); compression; MMW19 |
| LO12d | $\mathsf{NQP}\not\subseteq\mathsf{NC}^1$ (B1, D1); $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ (C1); Thm 24: $\mathsf{QP}\not\subseteq\mathsf P/\mathrm{poly}$ or $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | $\mathsf{MCSP}[2^{n^{1/3}},2^{n^{2/3}}]$ (B); $\mathsf{MCSP}[2^{n^{1/2}}/10n,2^{n^{1/2}}]$ (C; $/2n$ in Thms 29, 47); $\mathsf{MCSP}[2^{\sqrt n}]$ (D) | B: Formula-XOR, leaves, each leaf an XOR; C: $N^{0.01}$-Almost-Formula (AND, OR, NOT of fan-in $\le2$, at most $N^{0.01}$ gates of fan-out $>1$), gates; D: $\mathsf{GapAND}_{O(N)}$-Formula; uniformity n.s. (scout's reading: non-uniform) (M-06, 2) | B1: $N^{1.01}$; Thm 24: $N^{1+\varepsilon}$; C1: $N^{1.01}$; D1: $N^{2.01}$ (frontiers, pp. 25:3 to 25:4; M-06 Table 2A) | for these problems: B4, C4 "MCSP $\notin\mathsf{Formula}[N^{1.99}]$" (plain formulas, another model than B1, C1), D4 (statement not recorded in R-02), and D3.2 $\mathsf{MCSP}[2^n/n^4]\notin\mathsf{GapAND}_{O(N)}\text{-}\mathsf{Formula}[N^{2.99}]$ ("implicit in Reference [18]") (R-02, 6, row of footnote 7); other problems: B3 InnerProduct $\notin\mathsf{Formula\text{-}XOR}[N^{1.99}]$, C3 PARITY $\notin N^{0.01}\text{-}\mathsf{Almost\text{-}Formula}[N^{1.01}]$, D3.1 Andreev | for the frontier problems in the models of B1 and C1: no gap stated. For other functions the item-3 bounds reach or exceed the item-1 sizes: B3 $N^{1.99}$ against $N^{1.01}$; C3 $N^{1.01}$ against $N^{1.01}$; D3.1 $N^{2.99}$ against $N^{2.01}$ (derived here, arithmetic on the recorded values). D: D3.2 $N^{2.99}$ for $\mathsf{MCSP}[2^n/n^4]$, another parameter than D1 | Thm 25 with Remark 26 (B, D); Thm 29 (C) | B1$^{\mathcal O}$ (Thm 2): $\mathsf{Formula}\text{-}\mathcal O\text{-}\mathsf{XOR}[N^{1.01}]$, oracle fan-in $\le N^\varepsilon$ above the XOR leaves; C1$^{\mathcal O}$ (Thm 47): almost-formulas of size $2^{n+O(n^{1/2})}$ with bottom oracles of fan-in $2^{O(n^{1/2})}$; D1$^{\mathcal O}$ (Thm 48 (1)): $\mathsf{GapAND}_{O(N)}\text{-}\mathcal O_{N^{o(1)}}\text{-}\mathsf{Formula}[N^2]$ (M-06, 2A) | size at unbounded depth; compression of a gap problem; CHO22 |
| LO12e | $\mathcal C\not\subset\mathsf{NC}^1$, $\mathcal C\in\{\mathsf{NP},\mathsf{PP},\oplus\mathsf P,\mathsf{PSPACE}\}$ ($\mathsf{EXP}$ added in the restatement) | search-MCSP$^A[s(n)]$, $A\in\mathcal C$ (M-05 row M-6) | circuits; basis and measure n.s.; depth $O(n)$; non-uniform | $\forall c$: no circuits of depth $O(n)$ and size $2^n\cdot s(n)^c$ (MMW19 Thm 1.6) | n.s. | no gap stated | M-05 row M-U1 to M-05 row M-U3 | M-05 row M-U1, M-05 row M-U2 | size at a stated depth; compression; MMW19 |
| LO13 | $\oplus\mathsf P\not\subset\mathsf{NC}^1$ | MCSP$[n^\alpha]$ (C20-1); MCSP$[(\log n)^d]$ (C20-4); $n$ the truth-table length | probabilistic De Morgan formulas; leaves; depth n.s.; uniformity n.s. (scout's reading: non-uniform) | C20-1: $\exists\varepsilon\ \forall$ small $\alpha$: no $n^{2+\varepsilon}$-size probabilistic formulas; C20-4: $n^2(\log n)^{f(n)}$ (Thms 1.3 (1), 1.4 (1)) | same problem and model, proved: M-05 row P-4 (Thm 1.6): MCSP$[n^\alpha]$ has no probabilistic formulas of size $n^{2+\alpha-\varepsilon}$, every $\alpha\in(0,1)$, $\varepsilon>0$ (STOC defers the proof; ECCC prints one); M-05 row P-2 (Thm 1.5 (2)) for $(\log n)^d<s\le n/(200\log n)$ | proved exponent $2+\alpha-\varepsilon'$ (every $\varepsilon'>0$) against needed $2+\varepsilon$ for all small $\alpha$: for $\alpha<\varepsilon$ the proved bound is below the threshold (derived here, from the two statements; the paper says Thm 1.6 "should be contrasted with" Thm 1.3 (1)) | compression of a sparse problem (Thm 5.1, as in LO9d) | as LO9d | size at unbounded depth; compression; CJW20 |
| LO14 | $\mathsf{NP}\not\subset\mathsf{TC}^0$; NP against uniform $\mathsf{TC}^0$ (M-05 row M-19, a sentence) | search-MCSP$^A[2^{\varepsilon n/c}]$, $A\in\mathsf{PH}$ (M-05 row M-2); MKTP$[N^{\varepsilon/c}]$ (M-05 row M-8); MCSP$^{SAT}[2^{o(n)}]$ (M-05 row M-19) | $\mathsf{TC}^0$; basis n.s.; size measure n.s.; depth $O(1/\varepsilon)$; non-uniform (p. 5); "could be substituted with any other constant-depth circuit family, such as $\mathsf{AC}^0[6]$" | $\exists\varepsilon\ \forall c\ge1$: no $N^{1+\varepsilon}$-size $O(1/\varepsilon)$-depth $\mathsf{TC}^0$ circuits (Thm 1.4 bullet 1; Thm 1.7 bullet 2) | n.s.; another problem, as reported of AK10: SAT lacks $n^{1+1/(3d)}$-size depth-$d$ uniform $\mathsf{TC}^0$ circuits | no gap stated | M-05 row M-U1, M-05 row M-U2 (constant depth for $s\le O(2^{(1-\varepsilon)n/2})$, example p. 7) | M-05 row M-U2 | size at fixed depth; compression; MMW19 |

### 4.5 $\mathsf{NP}$ (and classes above) against polynomial-size circuits, beyond LO11 (rows LO11b, LO11c)

| Row | 1 | 2 | 3. Model; basis; measure; depth; uniformity | 4. Threshold (source) | 5. Best proved, same model | 6. Gap | 7. What sets it | 8. Local witness | Kind; Ampl.; cols. 9, 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LO11b | $\mathsf{NP}\not\subseteq\mathsf{SIZE}[\mathrm{poly}(n)]$ (OS-15 (ii)); $\mathsf{NP}\not\subseteq\mathsf{SIZE}[2^{n^{o(1)}}]$ (OS-15 (iii), OS-11, J-24) | $(\alpha,\beta)$-MCSP$[n^{k^\star}]$, $k^\star$ from part (i), which assumes sub-exponentially secure one-way functions (OS-15); MCSP$[n^c]$ average case (OS-11) | circuits; basis and depth n.s.; gates; non-uniform | OS-15: (ii) $N(\log N)^{O(1)}$, (iii) $N\cdot2^{(\log N)^{o(1)}}$ (Thm 20); OS-11: $N^\gamma$ on average (Cor. 28) | OS-15: same theorem, part (i): circuits of size $\Omega(N)$ are needed (p. 17); whether (ii), (iii) depend on the one-way functions of (i): n.s. | from $\Omega(N)$ to $N(\log N)^{O(1)}$ (OS-15) | as LO12a (OS18) | as LO12a | size at unbounded depth; compression; OS18 |
| LO11c | $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$ | search-MCSP$^A[s(n)]$ (M-05 row M-4); MKTP$[p(N)]$ (M-05 row M-10); exact MCSP$[2^{\varepsilon n}]$ (M-05 row M-14, a sentence); compression, depth "arbitrary polylogs" (M-05 row M-17, a sentence) | circuits; basis and measure n.s.; depth $\mathrm{poly}(s(n))$ (M-05 row M-4), $\mathrm{poly}(p(N))$ (M-05 row M-10), $N^\delta$ (M-05 row M-14), polylog (M-05 row M-17); non-uniform | M-05 row M-4, M-05 row M-10: no circuits of size $N\cdot\mathrm{poly}(s)$ at that depth; M-05 row M-14: $N^{1+\delta}$-size $N^\delta$-depth lower bounds; quantifiers n.s. | n.s. | no gap stated | M-05 row M-U1 to M-05 row M-U4 | CHO22 row [40] | size at a stated depth; compression; MMW19 |

### 4.6 Fixed-polynomial separations, classes above $\mathsf{NP}$, machine models (rows LO15 to LO17)

Far from the target; recorded because the sheets hold them. Cols. 9, 10 by source as
named; local witness for all: none in M-06 with parameters, except as stated.

| Row | 1 | 2 | 3. Model; basis; measure; depth; uniformity | 4. Threshold (source) | 5. Best proved, same model | 6. Gap | 7. What sets it | Kind; Ampl.; cols. 9, 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LO15a | $\mathcal C\not\subset\mathsf{Circuit}[n^k]$ (resp. $\mathsf{Formula}[n^k]$, $\mathsf{BP}[n^k]$, $\mathsf{AC}_d[m][n^k]$, $\mathsf{TC}_d[n^k]$) for all $k$, $\exists\cdot\mathcal C=\mathcal C$ | a family $L_\beta$ of $2^{n^\beta}$-sparse languages in $\mathcal C$ (J-1 to J-7) | $\mathsf{Circuit}$ (fan-in two, unit n.s.); $U_2$-Formula-$\oplus$, $B_2$, $U_2$ (leaves); $\mathsf{BP}$; $\mathsf{AC}_{d+2}[m]$ (gates); $\mathsf{TC}_{d+O(\log1/\varepsilon)}$ (wires); uniformity n.s. (scout's reading: non-uniform) | $\exists\varepsilon\ \forall\beta$: $n^{1+\varepsilon}$, $n^{1+\varepsilon}$, $n^{2+\varepsilon}$, $n^{3+\varepsilon}$, $n^{2+\varepsilon}$, $n^{1+\varepsilon}$, $n^{1+\varepsilon}$ (CJW19 Thm I.1) | same family: n.s. Other functions, as reported: $(3+1/86-o(1))n$ for NP circuits [FGHK16]; inner product $n^{2-\varepsilon}$ for $U_2$-Formula-$\oplus$ [Tal16]; $n^{3-o(1)}$ De Morgan [Hås98, Tal14, DM18, Bog18] | no gap stated for the family | compression of sparse languages (CJW19 Thm III.6, Lemmas V.1, V.2, as CJW20 reports; M-05, 2) | size; compression of a sparse problem; CJW19 |
| LO15b | $\mathsf{NP}$ has no $n^k$-size formulas for all $k$ (C20-3; C20-7, as its corollary; C20-9 and C20-15 are steps toward C20-7); $\mathsf{NE}=\mathsf{NTIME}[2^{O(n)}]\not\subset\mathsf{NC}^1$ (C20-8, with a $2^{n^{o(1)}}$-time QD algorithm) | sparse $\mathsf{NP}$ languages $L_\beta$ (C20-3); QD algorithms (C20-7 to C20-9, C20-15) | probabilistic De Morgan formulas, leaves (C20-3); generalized probabilistic formulas, with a deterministic algorithm assumed (C20-7) | $n^{2+\varepsilon}$ (C20-3); a poly-time QD algorithm for size $n^{2-\alpha+\varepsilon}$, $B(n)=2^{n^\alpha}$ (C20-7) | C20-3: same family n.s. ("near $n^2$ versus near $n^3$" for sparse and non-sparse NP, p. 1346); C20-7: M-05 row P-5 (Thm 1.9): hitting sets for size $n^{2-K/\log\log n}/s(n)^2$, $B=2^{s(n)}$ | C20-7: "the gap in the exponent can be made arbitrarily small" (p. 1338) | compression of a sparse problem | size; compression (C20-3), derandomization (C20-7); CJW20 |
| LO15c | $\mathsf E\not\subset\mathsf{NC}^1$; equivalences with $\mathsf E$ lacking $2^{\varepsilon n}$-size formulas | explicit obstructions (C20-10 to C20-12, C20-14); Prop. 1.13: an obstruction against $\mathcal C$ gives a function in $\mathsf P$ not in $\mathcal C$ (C20-13; M-07 A14) | De Morgan formulas, leaves (C20-10, C20-11); $B_2$-formulas, measure n.s., and branching programs (C20-12); the obstruction a uniform poly-time algorithm | obstruction against size $n^{2+\alpha}$ (De Morgan), $n^{1+\alpha}$ ($B_2$, BPs), $n^2(\log n)^{f(n)}$ (Thms 1.15, 1.16, 1.18) | M-05 row P-7 (Thm 1.14): obstruction against De Morgan formulas of size $n^{2-K/\log\log n}$; M-05 row P-8: $o(n)$ for $B_2$ and BPs | exponent $2-o(1)$ against $2+\alpha$ (De Morgan); $o(n)$ against $n^{1+\alpha}$ | another measure (an algorithmic object, not a lower bound) | another; none (an equivalence); CJW20. M-07 B16: composed with M-07 row A14, a fixed-polynomial separation of $\mathsf P$ from De Morgan formulas of size $n^k$, not $\mathsf P\not\subseteq\mathsf{NC}^1$ (scout's) |
| LO16 | $\mathcal C\not\subset\mathsf{Circuit}[\mathrm{poly}(n)]$, resp. $\mathsf{Formula}$, $\mathsf{BP}$, $\mathsf{AC}_d[m_\star]$, $\mathsf{TC}_d$, for $\mathcal C\in\{\oplus\mathsf P,\mathsf{PP},\mathsf{PSPACE}\}$; $\mathsf{EXP}$ for search-MKtP (J-20) | search-MCSP$[s(m)]$, $n=2^m$, $m\le s(m)\le2^{(1-\Omega(1))m}$ (J-11 to J-17, J-19) | as LO9g; J-19: deterministic RAM algorithms, time $n\cdot\mathrm{poly}(s)$, space and advice $\mathrm{poly}(s)$ | CJW19 Thm I.6 items 1 to 7; Thm I.8 | n.s. | no gap stated | not recorded in M-05 | size; compression; CJW19 |
| LO17 | $\mathsf P\ne\mathsf{NP}$ (OS-17, M-05 row M-1, M-05 row M-7), $\mathsf P\ne\mathcal C$ (M-05 row M-5), $\mathsf{NP}\not\subseteq\mathsf{BPP}$ (OS-14), $\mathsf{NEXP}\not\subseteq\mathsf{BPP}$ (OS-18), $\mathcal C\not\subset\mathsf{Circuit}[n^k]$ (J-8, J-9), $\mathsf{NP}\not\subset\mathsf{SIZE}(n\log^cn)$ (J-10), average case: $\mathsf{NP}\not\subset\mathscr C[n^k]$ for all $k$ (J-21), $\mathsf{NP}\not\subset\mathscr C[\mathrm{poly}(n)]$ (J-22), $\mathsf{EXP}\not\subset\mathscr C[\mathrm{poly}(n)]$ (J-23) | $k$-Vertex-Cover, $k=n^{o(1)}$ (OS-17); $(\alpha,\beta)$-MCSP (OS-14); 3-SAT with refuters (OS-18); search-MCSP$^A$, MKTP (M-05 row M-1, M-05 row M-5, M-05 row M-7); sparse languages (J-8 to J-10, J-21); MCSP, MKtP (J-22, J-23) | machine models: DTISP with random access (OS-17); randomized random-access algorithms (OS-14); probabilistic machines (OS-18); streaming algorithms, space and update time (M-05 row M-1, M-05 row M-5, M-05 row M-7); RAM with advice (J-8 to J-10); zero-error average case for circuit classes (J-21 to J-23) | OS-17: $\notin\mathsf{DTISP}[m^{1+\varepsilon},m^{o(1)}]$; OS-14: time $2^{(\log N)^{1-\varepsilon}}$; M-05 row M-1: $\mathrm{poly}(s)$ space and update time; J-10: $\tilde O(n)$ time, $\tilde O(n^\varepsilon)$ advice; the others as M-04, M-05 record | OS-17: Vertex Cover $\notin\mathsf{DTISP}[m^{1.8},m^{o(1)}]$ for another encoding and $k$ closer to $n$ (as reported); OS-14: randomized BPs, time $\omega(N)$ [BSSV03] (as reported); M-05 row M-1: no bound stated; equality needs $\Omega(N)$ space for deterministic streaming (p. 2); J-8: Thm I.3 for another language | as column 5 | M-05 row M-U3, M-05 row M-U4 (streaming); others n.s. | time, space, or another; compression; OS18, MMW19, CJW19 |

### 4.7 Rows from M-07, Table B, not covered above (rows LO19 to LO23; added in run 277, first audit, defect m16)

Atserias, Müller 2025 (AM25): arXiv v2, read by M-07 in Sections 1 and 5 only (M-07,
2.5); M-08, Section 6 marks AM25 unrefereed. Conventions of AM25 (p. 1): circuits and
formulas over $\neg,\wedge,\vee$ of fan-in at most 2; size = number of gates;
$\mathsf{FML}[s]$, $\mathsf{SIZE}[s]$ for promise problems; $\mathsf{PFML}[s]$:
probabilistic formulas of size $\le s$ with one-sided error (p. 3); $\epsilon$-$Q$: YES
$=Q$, NO = strings at Hamming distance $\ge\epsilon(n)n$ from $Q$ (p. 5); depth: none.
Uniformity: non-uniform unless "P-uniform" is written. Murray, Williams 2017 (MW17):
LIPIcs, read in full by M-07 (2.2); $\mathsf{SIZE}[s]$ counts gates, basis n.s. (p. 8:10).
Column 9 for every row of this table: not recorded for these sources (searched R-02,
Sections 6, 7; M-07, 2.2, 2.5). Column 11: waits for P-03.

| Row | 1 | 2 | 3. Model; basis; measure; depth; uniformity | 4. Threshold (source) | 5. Best proved, same model | 6. Gap | 7. What sets it | 8. Local witness | Kind; Ampl.; col. 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LO19 | $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ | $n^{-o(1)}$-$\mathrm{MCSP}[2^{\sqrt\ell}]$ | $\mathsf{FML}$, as above; gates; no depth; non-uniform | for a real $\delta>0$: $\notin\mathsf{FML}[n^{1+\delta}]$ (AM25 Thm 1, p. 3, credited to Oliveira, Santhanam) | for the exact problem, another problem: $\mathrm{MCSP}[2^{\sqrt\ell}]\notin\mathsf{FML}[n^{2-\delta}]$ for all $\delta>0$ (Thm 2, credited to [15]); for the gap version: not recorded | no gap stated for this problem | not recorded in M-07, 2.5; AM25 §1.4: "the core of magnification is compression" (M-08, Section 6; unrefereed) | not recorded | size at unbounded depth; compression of a gap problem (my classing); not stated |
| LO20 | $\mathsf{NP}\not\subseteq\mathsf{FML}[n^c]$ for all $c$ | a $2^{n^{o(1)}}$-sparse $Q\in\mathsf{NP}$, $n^{-\epsilon}$-$Q$ | $\mathsf{FML}$, resp. $\mathsf{PFML}$; gates; non-uniform | $\exists\epsilon>0$: (a) $\notin\mathsf{FML}[n^{1+2\epsilon+o(1)}]$, or (b) $\notin\mathsf{PFML}[n^{2\epsilon+o(1)}]$ (Thm 9, p. 5) | for this problem: not recorded; p. 4: "no explicit $2^{n^{o(1)}}$-sparse problem is known outside $\mathsf{FML}[n^2]$" | no gap stated | not recorded (Sections 2 to 4 of AM25 not read, M-07 2.5) | not recorded | size at unbounded depth; compression of a sparse problem (my classing); not stated |
| LO21 | $\oplus\mathsf P\not\subseteq\mathsf{NC}^1$ | $n^{-\epsilon}$-$\mathrm{MCSP}[\sigma]$, $\sigma(\ell)\le2^{\gamma\ell}$ (Thm 25), $\sigma(\ell)\le2^{o(\ell)}$ (Cor. 26) | $\mathsf{PFML}$, one-sided error; gates; non-uniform | $\forall\delta,\epsilon>0\ \exists\gamma>0\ \forall\sigma$: $\notin\mathsf{PFML}[n^{2\epsilon+\delta}]$ (Thm 25, p. 16); Cor. 26 with $n^{2\epsilon+o(1)}$ (p. 17) | not recorded | no gap stated | not recorded | not recorded | size at unbounded depth; compression of a gap problem (my classing); not stated |
| LO22 | $\mathsf P\ne\mathsf{NP}^{\oplus\mathsf P}$ | $n^{-\epsilon}$-$\mathrm{MCSP}[\sigma]$ | P-uniform $\mathsf{SIZE}$; gates; no depth; P-uniform | $\forall\delta,\epsilon\ \exists\gamma\ \forall\sigma\le2^{\gamma\ell}$: $\notin$ P-uniform-$\mathsf{SIZE}[n^{1+\epsilon+\delta}]$ (Thm 27, p. 17); Thm 11 (p. 6) with $2^{o(\ell)}$ and $n^{1+\epsilon+o(1)}$ | for this problem: not recorded. p. 6: the threshold of Thm 11 "can be judged 'almost known'", since Santhanam, Williams showed $\mathsf P\not\subseteq$ P-uniform-$\mathsf{SIZE}[n^c]$ for all $c$ (as the paper reports) | no gap stated for this problem | not recorded | not recorded | size at unbounded depth, uniform; compression (my classing); not stated |
| LO23 | none: a transfer of an $n^{1+o(1)}$ lower bound from $\mathsf{TISP}[n^k,s(n)]$ (resp. $\mathsf L$) to Circuit $n^\varepsilon$-Composition (the contrapositive, M-07 Table B, B6, the scout's) | $s(n)$-IO Circuit $n^\varepsilon$-Composition (Lemma 4, Lemma 8); $(\log n)^d$-Depth Circuit $n^\varepsilon$-Composition (Lemma 16) | circuits; basis n.s.; gates; no depth (Lemma 4), depth $O((\log n)^e)$ and $\mathsf{SPACE}[(\log n)^e]$-uniform (Lemma 16); Lemma 4 non-uniform | Lemma 4 bullet 2 (p. 8:5): $n^{1+o(1)}$-size circuits for the composition problem give $n^{1+o(1)}$-size circuits for $\mathsf{TISP}[n^k,s(n)]$, every $k$; Lemma 8 (p. 8:6): the same for $\mathsf L$; Lemma 16 (p. 8:14); Cor. 5, Thm 7 (pp. 8:5, 8:6): SAT and QBF forms | proved, uniform, another class: Thm 2 (General Circuit $n^\varepsilon$-Composition has no $n^{1+o(1)}$-size circuits constructible in logarithmic space); Thm 3 (no $\mathsf{SPACE}[(\log n)^{d'}]$-uniform circuits of size $n(\log n)^c$ and depth $O((\log n)^{d'})$) (M-07, 2.2; Table A, A6) | non-uniform $n^{1+o(1)}$ lower bound for the composition problem against a proved uniform one; "it is open whether every language in $\mathsf{NTIME}[2^n]$ has non-uniform $O(n)$-size $O(\log n)$-depth circuits" (p. 8:4) | "easiness amplification" (Lemma 4); Thm 14: every $L\in\mathsf{TIME}[n^{1+\varepsilon}]$ reduces to General Circuit $n^\varepsilon$-Composition, the proof following the Size Reduction Lemma of Lipton, Williams (M-07, 2.2) | not recorded | size at unbounded depth, or at polylogarithmic depth; self-reduction of a machine computation; Thm 2 is non-relativizing (Thm 19, p. 8:19, an oracle relative to which every language of $\mathsf{TIME}[n^k]^B$ has $O(n)$-size oracle circuits constructible in $\mathsf{LOGSPACE}^B$) |

## 5. The kind of each threshold and how it is amplified (item 2 of the issue)

My classing, derived, from what the sheets record in column 7. "Size at fixed depth"
includes logarithmic depth and depth $O(1/\varepsilon)$; "size at a stated depth" is a
size bound paired with a depth that grows faster than $\log N$.

| Row | Separation | Kind | Amplification |
| --- | --- | --- | --- |
| LT1 | $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$ | depth, per level of composition | composition |
| LT2 | $\mathsf P$, $\mathsf L$, $\mathsf{AC}^1$, $\mathsf{NC}^2$ against $\mathsf{NC}^1$ | depth (composition) | composition |
| LT3 | $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$ | size at fixed depth, every depth | none (a simulation) |
| LT4 | $\mathsf P$ against polynomial-size De Morgan formulas | size at unbounded depth | none (padding) |
| LT5 | $\mathsf{NL}\not\subseteq\mathsf{NC}^1$ (printed form); $\mathsf P$ derived | size at fixed depth (logarithmic), $n^{1+\varepsilon}$ | self-reduction |
| LT6, LT7 | $\#\mathsf L$, $\mathsf{GapNC}^1$ against $\mathsf{NC}^1$ | size at fixed depth, a fixed polynomial | self-reduction |
| LO1 | $\mathsf{TC}^0\ne\mathsf{NC}^1$ (majority gates) | size at fixed depth, one exponent for all depths | self-reduction |
| LO2 | $\mathsf{TC}^0\ne\mathsf{NC}^1$ (threshold gates) | size at fixed depth, exponent $c^{-d}$ | self-reduction |
| LO3 | $\mathsf{TC}^0\ne\mathsf{NC}^1$ | size at fixed depth, $3^{d(n)}$ | self-reduction |
| LO4, LO5 | $\mathsf{CC}^0\ne\mathsf{TC}^0$; $\mathsf{CC}^0\ne\mathsf{ACC}^0$ | size at fixed depth | self-reduction |
| LO6, LO7 | $\mathsf{NL}$, $\#\mathsf L$, $\mathsf{GapNC}^1$ against constant-depth classes | size at fixed depth | self-reduction |
| LO8 | $\mathsf{NC}\ne\mathsf P$ | size at a stated depth ($n^{1-\delta}$) | self-reduction (of a machine computation) |
| LO9a to LO9c, LO9g | $\mathsf{EXP}$ against formulas | size at unbounded depth | compression of a gap problem |
| LO9d | $\mathsf{EXP}\not\subset\mathsf{NC}^1$, probabilistic formulas | size at unbounded depth | compression of a sparse problem |
| LO9e | $\mathsf{EXP}\not\subset\mathsf{NC}^1$, log-depth circuits | size at fixed depth (logarithmic) | compression |
| LO9f | $\mathsf{EXP}\not\subseteq\mathsf{NC}^1$, $\mathsf{AC}^0$-XOR | size at small fixed depth | compression of a gap problem |
| LO10a to LO10f | $\mathsf{EXP}$ against circuits, $\mathsf{TC}^0_2$, $\mathsf{MAJ}^0_d$, BP, $\mathsf{AC}^0[6]$, $\mathsf{TC}^0$ | size (unbounded or fixed depth as stated) | compression |
| LO11, LO11b | $\mathsf{NP}\not\subseteq\mathsf P/\mathrm{poly}$ | size at unbounded depth | compression of a gap problem |
| LO11c | $\mathsf{NP}\not\subset\mathsf P/\mathrm{poly}$ | size at a stated depth | compression |
| LO12a | $\mathsf{NP}$ against formulas | size at unbounded depth | compression of a gap problem |
| LO12b | $\mathsf{NP}\not\subseteq\mathsf{NC}^1$ via $\mathsf{AC}^0_d$ | size at fixed depth | compression (kernelization for Vertex Cover and Clique) |
| LO12c | $\mathsf{NP}\not\subset\mathsf{NC}^1$ via log-depth circuits | size at fixed depth (logarithmic) | compression |
| LO12d | $\mathsf{NQP}$, $\mathsf{NP}$ against $\mathsf{NC}^1$ (frontiers B to D) | size at unbounded depth | compression of a gap problem |
| LO12e | classes above $\mathsf P$ against $\mathsf{NC}^1$ | size at a stated depth ($O(n)$) | compression |
| LO13 | $\oplus\mathsf P\not\subset\mathsf{NC}^1$ | size at unbounded depth | compression of a sparse problem |
| LO14 | $\mathsf{NP}\not\subset\mathsf{TC}^0$ | size at fixed depth | compression |
| LO15a to LO15c | fixed-polynomial separations; explicit obstructions | size; another (obstructions) | compression of a sparse problem; none |
| LO16 | $\oplus\mathsf P$, $\mathsf{PP}$, $\mathsf{PSPACE}$ against $\mathsf{Circuit}[\mathrm{poly}]$ | size | compression |
| LO17 | $\mathsf P\ne\mathsf{NP}$ and others, machine models | time, space, or another | compression (streaming constructions); n.s. elsewhere |
| LO18 | $\mathsf L$ against $\mathsf{LogCFL}$, $\mathsf P$ (tree evaluation) | another (branching-program states) | none |
| LO19, LO21 | $\mathsf{NP}$, $\oplus\mathsf P$ against $\mathsf{NC}^1$ (AM25) | size at unbounded depth | compression of a gap problem |
| LO20 | $\mathsf{NP}$ against $\mathsf{FML}[n^c]$ (AM25) | size at unbounded depth | compression of a sparse problem |
| LO22 | $\mathsf P\ne\mathsf{NP}^{\oplus\mathsf P}$ (AM25) | size at unbounded depth, P-uniform | compression |
| LO23 | none (a transfer of a lower bound; Murray, Williams) | size at unbounded or polylogarithmic depth | self-reduction of a machine computation |

A record, not a verdict: among the rows whose conclusion reaches $\mathsf P$ against
$\mathsf{NC}^1$ (LT1 to LT7, LO8, LO18 through M-07 Table A row A7, LO15c through M-07
Table A row A14), the sheets record no row whose amplification is
compression of a sparse or gap problem; the compression rows conclude about
$\mathsf{NP}$, $\oplus\mathsf P$, $\mathsf{NQP}$, $\mathsf{EXP}$ or classes above. Search
behind this record: only the sheets named in Section 0; it is not a statement about the
literature.

## 6. Corrections of the seeds

Seed, what it said, what the sheet records. The seeds of `e2/STATE.md` are quoted as
there; the seed rows are those of `e2/BOARD.md`, 6.1.

### 6.1 The seed rows of `e2/BOARD.md` 6.1

| Seed row, cell | Seed | What the sheets record |
| --- | --- | --- |
| 1, problem | "formula evaluation" | BFE: balanced, over $\{\wedge,\vee,\oplus\}$, labels in a fixed order; also W5-STCONN, $W_{S_5}$; the paper knows no linear-size strong downward self-reduction for general formula evaluation (M-01, seed check 2) |
| 1, model | "threshold circuits of depth $d$, wires" | two models: AK10's $\mathsf{TC}^0$ has MAJ and NOT gates (row LO1); Chen, Tell's has linear threshold gates with real weights (row LO2); both wires, non-uniform |
| 1, threshold | "$n^{1+c^{-d}}$ for a small fixed $c>1$ (N11)" | Cor. 3 needs every $c>1$ ($\forall c\ \exists^\infty d$); a fixed $c$ gives one target $(d_0,n^k)$ only (Thm 2), with $c<e^{1/(kd_0)}$ sufficing (M-02, seed check N11.2) |
| 1, threshold | "$n^{1+\varepsilon}$ for all $d$ (N10)" | confirmed: $\Omega(n^{1+\varepsilon})$ wires, one $\varepsilon$ for all depths, Cor. 4.3 (1) (M-01, seed check 4) |
| 1, best proved | "$n^{1+c^{-d}}$ with $c\approx2.41$" | $n^{1+\Omega(c^{-d})}$, $c=1+\sqrt2$, as Chen, Tell report; IPS Cor. 4: $(n/11)^{1+1/(\nu_d-1)}$ edges for parity, with a recorded doubt on the constant 11; AK10 reports $\varepsilon_d=\Omega(1/2.5^d)$ (M-02 seed check N11.3; M-01, 5). "Best" only for arbitrary constant depth: for depth 2, and depth 3 with a top majority gate, better bounds are reported [KW16] (M-02, 3 and seed check N20) |
| 1, gap | "the constant $c$" | confirmed for row LO2, as Chen, Tell's own reading; for row LO1 the gap is one exponent for all depths |
| 2, problem and model | "iterated composition $T_{m,k}$; De Morgan formulas, depth" | $T=T^{\mathrm{P2}}$ with explicit padding (K-04, 1.4); measure $D$, the depth of fan-in-2 circuits with negations at the leaves (K-04, 1.1) |
| 2, threshold | "gain $\omega(\log m)$ per level (N7)" | confirmed in the exact form $H'(t)$, $t(m)/\log m\to\infty$ (K-04 Thm 4, proved); the exact per-level threshold and the ceiling of the route: K-04 Prop. 5 |
| 2, best proved | "$(3-o(1))\log n$ in total; one random level charged (N9)" | the $(3-o(1))\log n$ is for other functions and is in print as formula size (Håstad Thm 8.1, Tal Thm 7.2; K-03a 5.1, corrected); its depth form is reported by dR, Me, Wu p. 3 (K-03b). For $T_N$: $D(T_N)>2\log N-2\log\log N-4$ from proved statements only, and $(3-o(1))\log N$ on the Ta-1 reading (Claim D1, derived here; run 271 understated the first as $\log N-\log\log N-2$, first audit, M1). "One random level charged": corrected by K-05: the cubic bound charges $\log L(h)-O(1)$ for the outer level (Ta-1 reading); N9 sentence 5 refuted as written (Lemma T$'$) |
| 2, gap | "from $O(\log m)$ to $\omega(\log m)$ per level" | confirmed, in the averaged sense of K-04 Section 9; the proved per-level value is $2\log m$ (parity at every level, Claim D1 (a)) |
| 3, threshold | "$\exp(n^{\varepsilon_d})$ with $d\varepsilon_d\to\infty$ (N15)" | $\sup_d d\varepsilon_d=\infty$ suffices, with bounds for infinitely many $n$ at each $d$; $f\in\mathsf P$ is not used in the implication (M-08 Cor. B2; derived, audited once) |
| 3, best proved | "$\varepsilon_d=1/(d-1)$" | Håstad's bound gives every $\varepsilon_d<1/(d-1)$ for parity, and $\varepsilon_d=1/(d-1)$ is false for parity; unrefereed preprints of 2026 give exactly $1/(d-1)$ for $d\ge3$ for functions in $\mathsf P$ (M-08, Section 4) |
| 3, gap | "the decay of the exponent" | stands: $(d-1)\varepsilon_d\le1$ against $\sup=\infty$; a bounded $\sup$ gives only $\Theta(\log n)$ (Prop. B3), and below 1 nothing (Remark B4) |
| 4, model | "fan-in 2, size and depth" | basis, fan-in and size measure not stated in the source (M-03, 3) |
| 4, threshold | "size $n^{1+\varepsilon}$ at depth $n^{1-o(1)}$ (N12)" | Thm 1.1 is an equivalence with depth $n^{1-\delta'}$; printed thresholds: Cor. 3.2 ($n^{1.1}$, every $\delta$) and p. 2 ($n^{1.001}$ at depth $n^{1-o(1)}$ for $n^{.001}$-bit descriptions); the form with $\varepsilon$ free (S-L) is not printed (M-03, seed check N12.2) |
| 4, best proved | "$3.1n-o(n)$ at any depth (N20)" | not found: the paper reports no lower bound for CircEval (M-03, 6), and no permitted sheet records $3.1n-o(n)$; reported for other problems: $(3+1/86-o(1))n$ (CJW19), $cN$ (OPS21 Table 1), $5n$ (OS18, CJW20); Murray, Williams p. 8:2: no function in $\mathsf{TIME}[2^{O(n)}]^{\mathrm{SAT}}$ is known to require even $4n$-size non-uniform circuits over all two-input gates (M-07, 2.2) |
| 4, gap | "from linear to $n^{1+\varepsilon}$" | not supported: it rests on the bound of the cell before, which no permitted file records for CircEval; row LO8 has "no gap stated for this problem" (added in run 277, first audit, m13) |
| 4, separation | "$\mathsf{NC}$ against $\mathsf P$" | printed "$\mathsf{NC}\ne\mathsf P$", uniformity n.s.; $\mathsf P\not\subseteq\mathsf{NC}/\mathrm{poly}$ is the scout's derivation (M-03, seed check N12.3) |
| 5, problem | "Gap-MKtP" | Gap-MKtP$[2^{\beta n},2^{\beta n}+cn]$, $\exists\varepsilon\ \forall$ small $\beta$, universal $c$ (M-04, 9.2) |
| 5, threshold | "$N^{2+\varepsilon}$ full basis; $N^{3+\varepsilon}$ De Morgan" | confirmed (items 5, 6); missing: $U_2$-Formula-$\oplus[N^{1+\varepsilon}]$ (item 2) (M-04, 9.2) |
| 5, best proved | "as the paper reports" | explicit functions in $\mathsf P$: $N^{2-o(1)}$ ($B_2$), $N^{3-o(1)}$ ($U_2$) (Table 1); Gap-MKtP only in other regimes (Thms 1.2, 1.3) (M-04, 9.2); CJW20 proves $n^{2-K/\log\log n}/t(n)$ for MKtP against probabilistic formulas (M-05, 13.3) |
| 5, gap | "$\varepsilon$" | corrected: before CJW20, "$n^{3+\varepsilon}$ versus $n^{2-\varepsilon}$"; CJW20 claims an arbitrarily small gap for probabilistic formulas (M-05, 13.3) |
| 6, problem | "Gap-MCSP" | Gap-MCSP$[2^{\beta n}/cn,2^{\beta n}]$ (M-04, 9.2) |
| 6, separation | "$\mathsf P/\mathrm{poly}$ against $\mathsf{NP}$" | printed $\mathsf{NP}\not\subseteq\mathsf{Circuit}[\mathrm{poly}]$; the step to $\mathsf P/\mathrm{poly}$ is the scout's (M-04, 9.2) |
| 6, best proved | "linear" | confirmed for explicit functions in $\mathsf P$ (Table 1); for Gap-MCSP against circuits n.s.; CJW20: $\Omega(n)$ for MCSP$[n^{o(1)}]$ "not hard to establish", no proof (M-05, 13.3) |
| 6, gap | "$\varepsilon$" | M-05, 13.3: not found as a statement of the three papers (the scout's remark: arithmetic on the two cells); M-04, 9.2: "confirmed as the exponent gap between $cN$ and $N^{1+\varepsilon}$", also as the scout's arithmetic. It compares bounds for different problems; row LO11 has "no gap stated for Gap-MCSP against circuits" (added in run 277, m13) |
| 7, all cells | "$\mathsf L$ against $\mathsf P$; tree evaluation; space; the conjectured bound $\Omega(\log^2n)$ failed; upper bound $O(\log n\log\log n)$" | the sheets record a branching-program threshold (Cook and others, Cor. 3.3) and, of Cook, Mertz, only the title with the space bound and Thm 6.4; the failed conjecture is not recorded (row LO18); M-07 Table A, row A7, records the step through $\mathsf{NC}^1\subseteq\mathsf L$ (chain (1), printed p. A:2) to a problem in $\mathsf P$ outside $\mathsf{NC}^1$ (the scout's step) |

### 6.2 Items N7 to N20 of `e2/STATE.md`, as far as the ledger uses them

| Seed | What it said | What the sheets and notes record |
| --- | --- | --- |
| N7 | the composition form, claims 1 to 7 | K-04, Section 0: claims 3, 4, 6 corrected; claim 1 with constants; uniformity a sketch; proved statements per the ruling |
| N8 | the oracle-gate reading | K-05, Section 0: "$h^{\diamond k}$ has depth $kw$" corrected to "at most $kw$"; the consequence for methods made exact (Definition R, Lemma M, Cor. M); the audit line on "the formal definition of the locality barrier" corrected: M-06 records that the paper has no formal definition of the barrier |
| N9 | the cubic bound charges one random level; no bound with $g$ random or a composition; the atom is two random levels | K-05, Section 0: sentence 1 part 2 corrected; sentence 5 refuted as written; sentence 6 corrected ("first" not supported; the existential two-level case is trivial) |
| N10 | AK10: "formula evaluation has the property"; the bounds | M-01, seed check: "formula evaluation" corrected to BFE; the rest confirmed |
| N11 | Chen, Tell | M-02, seed check: sentences 2, 3 corrected (row 1 above) |
| N12 | Lipton, Williams | M-03, seed check: N12.1 confirmed; S-L not found as printed; "$\mathsf P\not\subseteq\mathsf{NC}$" corrected to the printed "$\mathsf{NC}\ne\mathsf P$"; "more than the target" not found |
| N13 | magnification thresholds | M-04, 9.1: the gap versions are fixed with parameters; the $\mathsf{TC}^0$ item is printed only in abstracts of earlier versions (ruling `2026-12-08-M-04-chair-1.md`; issue M-14); the others confirmed with the class named in the source |
| N15 | S-D, S-pad | M-08, Section 0 (row 3 above; Lemma P, Prop. P2) |
| N16 | "No amplification theorem with a threshold $n^{1+\varepsilon}$ in size is known ... for $\mathsf{NC}^1$ against $\mathsf P$"; the reason offered | M-07: a theorem in print has this form at logarithmic depth, AK10 Thm 4.5, with the printed conclusion $\mathsf{NL}$ against $\mathsf{NC}^1$ and the step to $\mathsf P$ the scout's (row LT5). M-03: the self-reduction cuts the run of a machine, not the circuit (N16.2 corrected); N16.4 to N16.6 not found in Lipton, Williams |
| N17 | tree evaluation | row LO18: the branching-program threshold recorded; the space bound only as a title; the failed conjecture not recorded |
| N20 | the reach rows used here | threshold-circuit row corrected (M-02, seed check N20); circuits over the full basis: $3.1n-o(n)$ not recorded in a permitted sheet (M-03, 6); De Morgan $n^{3-o(1)}$: formula size for Andreev's function (K-03a); unbounded fan-in: Håstad as in row LT3 (M-08, 4) |

## 7. What is missing: proposed scout issues, in order of weight for gate E2-1

Each names the cells it would fill. Order by weight for gate E2-1 is mine and is a
proposal for the chair; it ranks issues, not forms.

1. **Proved depth lower bounds for iterated composition with two or more hard levels**
   (row LT1, columns 5 and 6; LT2, column 5). Read in full the depth statement of the
   state of the art that de Rezende and others p. 3, Meir p. 3 and Wu p. 3 report
   ($(3-o(1))\log n$): which paper proves a depth bound, for which function, in which
   convention. Then any proved bound $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$ with
   $t(m)>2\log m$ and $k\ge3$, or Atom$(t)$ for some $t\ge1$ (K-05, Section 7, which
   records "no source found" after its searches S7, S9, T5, T10).
2. **Lower bounds for BIMM and IMM against $\mathsf{NC}^1$ circuits in wires**, and
   whether the oracle circuit of AK10 Prop. 3.10 (recorded: depth $O(1/\varepsilon)$,
   size $O(nd^2)$, $O(n)$ oracle gates) is local in the sense of Definition 11 of Chen
   and others (rows LT5 to LT7, columns 5 and 8). Read AK10 Prop. 3.10 and its proof in the published
   text; search under "Boolean matrix product NC1 circuit lower bound", "iterated matrix
   multiplication formula size lower bound", "BIMM self-reduction oracle fan-in".
3. **Relativization status of each amplification of the ledger** (column 10, every row).
   No permitted sheet states whether a theorem of the ledger relativizes, or gives an
   oracle relative to which a threshold is met. Search under "hardness magnification
   relativize", "amplification lower bounds relativization", "oracle self-reduction
   relativized circuits".
4. Withdrawn in run 277 (first audit, M3, m1): the inclusion
   $\mathsf{NC}^1/\mathrm{poly}\subseteq$ polynomial-size formulas is K-05 Lemma D
   (proved); the equality is recorded (M-04, 9.2; R-02, 5; M-07, 2.5); $TC^0\subseteq
   NC^1$ is printed by Razborov, Rudich p. 22 (R-02, 4), uniformity n.s. Only the
   uniform forms, if a later row needs them, would be for a scout.
5. **The natural-proofs status of depth bounds through composition** (rows LT1, LT2,
   column 9): the follow-up of R-02 items 6 and 7, which are open at the end.
6. **A proved lower bound for CircEval against size and depth** (row LO8, column 5), and
   the source of "$3.1n-o(n)$ (Li, Yang 2022)" of N20 with its model.
7. **Tree evaluation** (row LO18): the space theorem of Cook, Mertz and the conjecture it
   refutes, read in full. This is issue K-07.
8. **The frontier-A bounds for MKtP in $\mathsf{AC}^0$-XOR** (row LO9f, column 5): the
   frontier box of Chen and others p. 25:3, items A3, A4, in the journal text.
9. **Constants of the threshold-circuit bounds** (rows LO1, LO2, column 5): the step from
   layered to unlayered circuits in IPS Cor. 4 (M-02's doubt on the constant 11), and
   whether Chen, Tell's form without $\Omega$ follows for each fixed $d$ (M-02, 4).
10. **Issue M-14** (row LO10c): whether item 4 of OPS21 Thm 1.1 gives the abstract's
    $\mathsf{TC}^0[N^{1+\varepsilon}]$ item.
11. **Issue M-09** (provability amplification, Chen, Li, Oliveira 2024): the relation to
    the rows of the ledger, as the board already asks.

Builder follow-ups (not scout issues):
- **Corollary M of K-05 for $H'(t)$**: whether a depth bound robust against gates for
  one function at a time can certify $H'(t)$ with distinct functions per level, or a
  form of Definition R with gates for $k$ functions (row LT1, column 8).
- **Claim D1 into K-06**: start from the bound $(2-o(1))\log N$ for $T_N$ from proved
  statements, and $(3-o(1))\log N$ on the Ta-1 reading (or on the analogous reading of
  DM-1, Section 2.0, remark); whether either changes a statement of the note K-06 that
  compares the composition form with the record.

## 8. What an audit must check first

1. **Claim D1** (Section 2.0, revised in run 277): each cited lemma is used within its
   hypotheses: for (a), K-04 Lemma 2 with all tables parity, K-05 Corollary C (c) with
   K-04 Lemma A, K-05 Lemma P, K-04 Lemma P2 (3), and that each is in the ruling's table;
   for (b), K-04 Lemma 2 for $T_N$ with the ignored bits; K-05 Lemma C, first display
   (Ta-1 reading) with
   $m'=m^{k-1}$; K-05 Corollary C (c) and K-04 Lemma A for
   $\oplus_m^{\diamond(k-1)}=\oplus_{m^{k-1}}$; K-05 Lemma F (a) and its non-constancy
   for $m\ge3$; K-04 Lemma P2 (3), (4) and $\log m\le\lambda$. The remark on DM-1 (a
   reading of the constant in $\tilde O$). Rerun `checks/M-10_tn_bounds.py` (version 2)
   and compare with the log.
2. **Same model in columns 4 and 5.** Rows LO1 (IPS's threshold gates with real weights
   against AK10's majority and NOT gates, wires), LO9a to LO9c (Gap-MKtP in other regimes),
   LO10b, LO10c (other gate sets), LO8 (other problems, unbounded depth): column 6 must not
   state a gap where the sheets give different models.
3. **The derived gaps**: LO9d (from M-05 row P-1 with $t=n^\alpha$), LO13 (M-05 row P-4 against C20-1), LO12d
   (arithmetic on the frontier values), LT1 (from Claim D1).
4. **Citations**: a sample of cells against the sheet places, at least LT5, LO2, LO8, LO9,
   LO12b, LO12d, LO13; and that every mark of the sheet (unrefereed, as the paper reports,
   scout's reading, recorded doubt, version read) is carried.
5. **Section 6**: each correction against the verdict of the sheet it cites.
6. **Forbidden uses**: no cell rests on R-01, M-11 to M-13, the seeds N24 to N34 or
   `WP-K1.md`; no seed of `e2/STATE.md` is used as a statement; no ranking or
   recommendation of forms.
7. **Coverage**: whether a numbered threshold statement of M-01 to M-08 lacks a row. The
   rows of Section 4 group several items per separation and model; the audit should
   check the grouping against M-04 Sections 2, 5 and M-05 Sections 2, 6, 9; and the rows
   added in run 277 (LO19 to LO23) against M-07, 2.2, 2.5 and Table B.
8. **Run 277 changes** (hand-in `ledger/2026-12-13-M-10-builder-2.md`): row LT2,
   columns 5 to 10 per entry (M2); row LT4, column 1 (M3); every cell that says "not
   recorded" or "not stated", against the search it names.

## 9. Not verified

- I opened no source. Every statement about a paper is taken from an audited sheet, with
  its marks; where the sheet takes it "via" another sheet, so do I.
- Parts of the sheets were read for this run and parts were not. Read in full: M-01;
  M-02 Sections 0, 1A, 2 to 5; M-03 Sections 0 to 7; M-04 Sections 1 to 9; M-05
  Sections 2 to 4, 6, 9, 11, 13.3; M-06 Sections 1, 2, 5, 6 and the table of Section 3;
  M-07 Sections 0.3, 2.1a, 2.3, 2.4, 3 to 6; M-08 Sections 0 to 7 except the proofs of
  Section 2; K-04 Sections 0, 1, 4.2, 5, 6, 9, 10; K-05 Sections 0, 1.1, 2, 4.1, 5, 7 to
  9; R-02 Sections 5 to 7. K-02, K-03a and K-03b were consulted by search for the rows
  cited (K-03a 5.1 and the table rows Hå-1, Ta-1, DM-1, DM-4, GM-3; K-03b the row "dR
  p. 3; Me p. 3; Wu p. 3"). Cells that would need the unread parts may be incomplete:
  this is a coverage risk for item 7 of Section 8.
- Claim D1 (a) rests only on statements that the rulings list as proved. Claim D1 (b)
  rests on the Ta-1 reading of K-05 (a reading of a sourced statement, supported by the
  first audit of K-05, not stated in the source); its constant $c_1$ is not known. The
  remark on DM-1 in Section 2.0 rests on my reading of the constant in DM-1's $\tilde O$
  and is not checked by a script.
- Run 277 read further, for the fixes: M-07, 2.1, 2.2, 2.5; K-02, Section 4; K-03b, the
  rows dR-1 to dR-12, Me-1 to Me-5, MS-1 to MS-13, Wu-1 to Wu-5 and the list of other
  statements; K-05, 5.2; R-02, Sections 4 and the seed check N19, N20; M-08, Section 6.
- The classing of Section 5 and the order of Section 7 are mine.
- The one-line steps marked "derived here" in cells (the majority-gate remark in LO1,
  column 5; the step from formulas to $\mathsf{NC}^1/\mathrm{poly}$ in LT4, column 1; the
  depth form of the Andreev bound in LT1, column 5; the fan-in and size arithmetic in
  LT5, column 8; the arithmetic in LO9d, LO12d, LO13) are not audited, or not yet
  audited in their run-277 form.
