# G3, excluder line (K-34, round 3)

Builder run 385, 14 Dec 2026. Model: De Morgan formulas ($\wedge,\vee$ of fan-in 2,
literals at the leaves, no constants, depth in gates, non-uniform), as in `e2/STATE.md`.
Arenas GA-1 and GA-2 as in `G2-excluder.md`, part 0, and `RULES.md`, section 8. $\log=\log_2$.
Everything here is derived (not audited) or computed (script `checks/G3-excluder_checks.py`,
log beside it; 13 s, peak 0.01 GB). Proofs: annex `notes/k/game/G3-excluder-annex.md`.

## 1. Reply

**The arena of `G2-refuter.md` against GA-5 of the rules.** The rules: "programs with a
bounded number of registers ... the trade between the number of registers and the
length. The definition is taken from the sources of K-07." The sheet takes Definitions
2.1 to 2.4 and Proposition 2.5 from cm25, a source of K-07. K-07 (audited) transcribes
Proposition 2.5 and names Definition 2.2 (K-07, section 2); the sheet's quotations of
Definitions 2.1 to 2.4 come from its own reading of the text layer (not audited; I did
not open cm25). Its own reading, as it says: the vocabulary V of six instructions, an
instruction costing space $c=O(r)$, memory $B=sr$ register bits, length $t$, and the rate
$\rho_{s,r}$. So: GA-5 with a vocabulary that is no source's. What leans on V:
- R2-2 (b) and the floor need "an instruction reads at most one input bit". Under
  Definition 2.2 as the sheet quotes it (any update computable in space $c(n)$), one
  instruction $R_o\leftarrow R_o+f(x)$ has $t=1$, $s=1$, and (b) would give $D(f)\le0$.
  So (b), the floor and "constant memory is the formula question" hold in V only.
- R2-1 as an existence statement holds in the source's model too (V's instructions are
  updates of Definition 2.2, if $c=O(r)$ is granted); its length means something in V
  only. "Bounded number of registers": $s=m+3$ is fixed as $k$ grows. "Memory": by
  Proposition 2.5 the space also holds $\lceil\log t\rceil$, so the rate $\rho$ is the
  growth per level of the program counter.

**R2-1.** Statement read with every parameter. Correctness: Lemma 2.1 (the product
block: $c\mathrel{+}=E\beta$, $a\mathrel{+}=E'(\gamma+E\beta)$, $c$ back, $a\mathrel{+}=E'\gamma$;
characteristic 2), Fact 1.1 ($M\cdot1=1=-1$ as $M$ is odd), Lemma 1.2 (degree of $q_h$ at
most $m<M=2^r-1$, as $2^r\ge m+2$), Claim 3.1 (each child restores every register for
every content; the sum over $j'$ is $-q_h(y)=h(y)$). Count: $M\le2m+1$, so
$A=2mM\le4m^2+2m$; $|P_{q_h}|\le2^m\cdot4m^2$ (a leaf at depth $\delta$ of a balanced
product counts at most $2\cdot2^\delta$, $2^{\lceil\log m\rceil}<2m$);
$(A^k-1)/(A-1)\le2A^{k-1}$ for $A\ge2$; $A+2B=1360\le4096=2^{9}\cdot8$ at $m=2$; for
every $m\ge2$ the main term $2(2m+1)2^{m+3}m^2$ is the fraction $(2m+1)/(8m)\le5/16$ of
$2^{m+7}m^3$, and the rest is smaller. My own simulator (part A): $m=2$, $\mathbb F_4$, all 16 kernels,
$k=1,2,3$, every input, random initial contents of all 5 registers: 10752 runs, all
clean and right; longest programs 174, 2250, 27162 against the bounds 4096, 81920,
1638400. **Stands.**

**R2-2.** (a): the encoding $F\vee G\mapsto1+(1+E_F)(1+E_G)$, the lengths
$\ell(\vee)=2\ell_F+2\ell_G+5$, the induction $\ell\le\frac{11}3 4^D-\frac53$ and
$t=2\ell+2<8\cdot4^D$: checked. (a) does not need its source: section 2 of the annex
proves it. (b): the split of an interval and the formula
$\bigvee_{u'}(\bigwedge_{p'}[\dots]\wedge\dots)$ of depth $B+\lceil\log(B+1)\rceil$ above
the halves: checked. One step fails: "a single instruction ... its bits are constants or
literals: $d=0$". Without constants a constant has depth 1. The proof needs constants
inside and their removal at the end (Lemma 0a of `notes/k/K-27-anatomy-of-a-refuter.md`,
audited), and that removal fails for a constant $f$. Input: $f\equiv0$, the program
$R_1\leftarrow1\cdot R_1$ ($t=1$, $s=1$, $r=1$; clean; computed, part B); the bound gives
$D(f)\le\lceil\log1\rceil\cdot2=0$, while $D(0)=1$. **Broken:** (b) as stated, at $f$
constant and $t=1$. Repaired: "for non-constant $f$" (for $t\ge2$ the bound is at least
$B+1\ge1$ anyway). The rate inequalities and the floor are untouched ($h^{\diamond k}$ is
not constant when $h$ is not; for constant $h$ both rates are 0).
*The claim "at constant memory the question is the formula question".*
$\delta/5\le\rho_{3,1}\le2\delta$ holds (with the repair). It is an equivalence up to a
factor between $1/5$ and $2$. Rungs L1 and U1 of N59 are finer than that factor: a bound
$\rho_{3,1}\ge(2+\varepsilon)\log m$ gives only $\delta\ge(2+\varepsilon)\log m/5$. So
the claim holds for constant factors and does not carry L1 or U1. Stands, in that sense.

## 2. Lean

**R2-1 stands: what this forces.** Every kernel has rate in V at most
$\log(4m^2+2m)=2\log m+1+\log(2+1/m)$ with $(m+3)\lceil\log(m+2)\rceil$ register bits. So a
proof of a rate above $2\log m+O(1)$ (rung L1, target GT-8) whose method also bounds such
V-programs is wrong. It must use that a formula keeps nothing: every bit of the game is
counted once (N50, claim 5). My items of rounds 2 and 3 bound protocols of GA-1 and GA-2,
one composition, no rate. Their method shrinks a rectangle with every bit sent; a
register program has no rectangles, so the method does not apply to it, and nothing of
mine is made impossible. K-37 test: none of my items aims at a rate; Lemma C.1 below is
an upper bound on depth. My targets GT-1, GT-2 are unchanged; GT-8 must fail at
$m\log m$ register bits.

**R2-2 stands (repaired): what this forces.** At constant memory a lower bound on
$\rho_{3,1}$ is a lower bound on $\delta$ up to the factor 5, and back up to 2. For my
side: no lemma on V-programs with 3 registers can be easier than the formula question at
that factor. I do not enter one.

**Exchange table, row GP-6** (excluder: show that restricting both sides in many rows
at once, cheaply, costs what it saves). Done in GA-1 and GA-2: restricting both sides of
one row to one value ($a_k=b_k=c$, the adversary's kill) costs at most 1 in the depth
with selector gates (Lemma C.0) and at most 2 in $D$; and $D-D_{\mathrm{sel}}\le
\lceil\log(D+1)\rceil$ (Lemma C.1). So in GA-1 such restrictions cost what they save, up
to $\lceil\log(D(f)+1)\rceil$ in total (GA1-C). For unrestricted protocols: open.

## 3. New items

*Definition.* A *selector formula* has the gates $\wedge$, $\vee$ and
$\mathrm{sel}_k(A,B)$ ($=A$ if $z_k=0$, $=B$ if $z_k=1$), each of depth 1, literals at the
leaves, no constants. $D_{\mathrm{sel}}(f)$ is its least depth for $f$. Then
$\log_2\frac{L(f)+2}3\le D_{\mathrm{sel}}(f)\le D(f)\le D_{\mathrm{sel}}(f)+
\lceil\log(D_{\mathrm{sel}}(f)+1)\rceil$ (annex, Lemmas C.1, C.2; computed for all 256
functions on 3 bits, part C).

**GA1-C (lemma).** Arena GA-1 (`G2-excluder.md`, part 0). For every $m,n\ge1$ and all
non-constant $f$ on $m$ bits and $g$ on $n$ bits: every protocol of the arena that is
legal on the hard family $\mathcal H$ costs at least
$$D_{\mathrm{sel}}(f)+D(g)\ \ge\ D(f)+D(g)-\lceil\log_2(D(f)+1)\rceil .$$
So the saving in GA-1 is at most $\lceil\log(D(f)+1)\rceil\le\lceil\log(m+\lceil\log m\rceil)\rceil$
for all $f,g$ (using $D(f)\le m-1+\lceil\log m\rceil$): the weak form $O(\log m)$ of
GT-1. GA1-C implies GA1-B (Lemma C.2). Proof: annex, section 2.

**GA2-A (lemma).** Arena GA-2 (`RULES.md`, section 8: each bit is a function of the
transcript, the speaker's vector of inner values and one row fixed by the transcript).
For the same $m,n,f,g$: every protocol of GA-2 legal on $\mathcal H$ costs at least
$\lceil D_{\mathrm{sel}}(f)/2\rceil+D(g)$. Proof: annex, section 3. It is weak: it
leaves half of the outer part.

*Where they come from.* GA2-A from my lean paragraph of round 2 on row GO-2 (the sketch
for GA-2). GA1-C from remark (3) of the annex of round 2 (a kill costs 2 in $D$) and
from the gap of K-35b. Neither is a claim of the wall: one composition, restricted
protocols, no rate.

## 4. Test set

- T2 (and, or). GA1-C at $\wedge_m$ is weaker than GA1-A, which stands. The rounding
  protocol for $\wedge_{15}$ is no GA-1 protocol (round 2). GA2-A at
  $\wedge_3\diamond\wedge_5$: $D_{\mathrm{sel}}(\wedge_3)=2$ (part C, printed), bound
  $1+3=4=D(\wedge_{15})$: it allows rounding even if that protocol were of GA-2. Small:
  $m=1$: $D_{\mathrm{sel}}=0$, bound $D(g)$, attained.
- T3 (K1). Its protocol begins with advice on the whole input: no protocol of GA-1 or
  GA-2. Not touched.
- T5 (wide kernel). Inner values of $c$ bits are outside both arenas. Not touched.
- T6 (memory). Branching programs and register programs are no protocols. R2-1 and R2-2
  are not touched.
- K-35b (in repair, values confirmed by its audit). Every bound here is at most
  $D(f)+D(g)$, the least cost it finds where decided. At $(3,2)$, $D(f)=4$: all 18
  functions on 3 bits with $D=4$ have $D_{\mathrm{sel}}=2$ (part C), so GA1-C gives
  $2+D(g)$; the gap shrinks from 2.263 to 2. Open classes $f=\oplus_2$, $D(g)\ge3$:
  $D_{\mathrm{sel}}(\oplus_2)=1$ ($\mathrm{sel}_1(z_2,\neg z_2)$), so GA1-C allows a
  saving of 1 there: no contradiction with an open cell. K-35: nothing on monotone
  formulas.
- GO-7a, GO-7b, GO-7d: one level, one function. Not touched.

## 5. Depends on

- `G2-excluder-annex.md` (not audited): the adversary of Proposition B, written out
  again in this annex. Lemma A.3 of round 1 (audited once) for (S1), (S2).
- `notes/k/K-27-anatomy-of-a-refuter.md`, Lemma 0a (audited): the repair of R2-2 (b).
- `notes/k/K-35b-separated-messages-small-cases.md` (in repair; values confirmed by its
  audit): test lines only. `notes/k/K-07-tree-evaluation.md` (audited): the arena GA-5.
- `G2-refuter.md` and its annex (not audited): the object of part 1.
- No seed used; no printed source read in this run. On print for GA-1: as in round 2
  (K-32, section 5: no source found; the record is open). For selector formulas no
  search was made in this run.
- Status of GA1-C and GA2-A: derived.

## 6. Requests

- Scout: formulas with multiplexer gates on a variable ("selector", "MUX gate",
  "if-then-else" formulas, "branching formulas"), and $D\le D_{\mathrm{sel}}+O(\log
  D_{\mathrm{sel}})$: in print, full text, page.
- Computation (GA-2): the least cost in GA-2 for the pairs of K-35b at $(2,2)$ and
  $(3,2)$, against $\lceil D_{\mathrm{sel}}(f)/2\rceil+D(g)$ and $D(f)+D(g)$.

## 7. Not verified

- Both proofs: derived, not audited. GT-1 itself (saving $O(1)$) is not proved; GA1-C
  leaves $\lceil\log(D(f)+1)\rceil$, and part C shows the method loses 2 already at
  $m=3$, where K-35b finds no saving.
- My simulator covers R2-1 at $m=2$, $k\le3$ only, with random initial contents.
- cm25 not opened by me; the arena's quotations are the other line's.
