# Round 2, refuter line (K-33, run 375)

Builder's move sheet, 14 Dec 2026. The aim of the round is arena GA-5 (memory) and row
GP-3. Everything argued here is **derived** (not audited). Proofs:
`notes/k/game/G2-refuter-annex.md`. Script and log: `checks/G2-refuter_registers.py`,
`.log` (computed; peak 0.01 GB). $D$, $\delta$, $h^{\diamond k}$ as in `e2/STATE.md`
(opening) and N59: De Morgan formulas, fan-in 2, negations at the leaves, non-uniform.

## The arena GA-5, as stated here

*From the sources.* cm25 is the author copy of Cook and Mertz, journal version
(doi 10.1137/24m1690126; K-07, section 0.2: whether it equals the SICOMP text is not
determined). I read pp. 6 to 9 in full, on the text layer of the held copy:
`sources/pdf/Cook-Mertz-2025-...-cm25-iuuk.pdf`. K-07 (sourced, audited) records
Section 2 at read depth "sections" and transcribes Definition 2.2 and Proposition 2.5
(K-07, section 2).

- Definition 2.1 (p. 6). A register program over an alphabet $\Sigma$ has registers
  $R_1,\dots,R_s$, each holding one element of $\Sigma$. It is an ordered list of
  instructions, each an update of one register $R_i$ "based on the current values of the
  registers and an input $x\in\{0,1\}^n$".
- Definition 2.2 (p. 6): space-$c(n)$ uniform families. cm25 allows any instruction
  $R_i\leftarrow g(x_1,\dots,x_n,R_1,\dots,R_s)$ with $g$ computable in space $c(n)$:
  "Although it is common to restrict register programs to a small vocabulary of
  instructions, in this work we make no restriction beyond Definition 2.2" (p. 6).
- Definition 2.3 (p. 6), *clean computation* of $f$ into $R_o$, over a ring $R$: for
  all $x$ and all initial contents $\tau$, the run ends with $R_o=\tau_o+f(x)$ and
  $R_i=\tau_i$ for $i\ne o$. Definition 2.4 (p. 6): an inverse computes $-f$ cleanly.
- Proposition 2.5 (pp. 6 to 7): a space-$c$ uniform program with $s$ registers over $R$
  and $t$ instructions that cleanly computes $f$ gives space $O(c+s\log|R|+\log t)$.
  Its proof counts $s\log|R|$ for the registers and $\lceil\log t\rceil$ for the program
  counter.

*My reading (derived; not in the sources).* With the unrestricted instructions of
Definition 2.2, a single instruction can compute the whole function, and the length
measures nothing. So GA-5 fixes a vocabulary. A *V-program* is a register program over
$K=\mathbb F_{2^r}$ whose instructions are $R_a\mathrel{+}=R_b$,
$R_a\mathrel{+}=\gamma$, $R_a\mathrel{+}=R_uR_b$, $R_a\mathrel{+}=x_e$,
$R_a\mathrel{+}=x_eR_b$ and $R_a\leftarrow\gamma R_a$. Here $\gamma\in K$ is a constant
($\gamma\ne0$ in the last), the written register $a$ is not read in its own
instruction except in the scaling, and $x_e\in\{0,1\}\subseteq K$. So every instruction reads at most one input
bit and at most two other registers, and every instruction is invertible.
- *What a register holds:* one element of $K$, $r$ bits.
- *Memory:* the register bits $B=sr$. The program counter $\lceil\log t\rceil$ and the
  space $c=O(r)$ of one instruction are counted as in Proposition 2.5; $c=O(r)$ is my
  reading.
- *Length:* $t$, the number of instructions.
- Let $t_{s,r}(f)$ be the least length of a V-program over $\mathbb F_{2^r}$ with $s$
  registers that cleanly computes $f$. The *rate in GA-5* of a kernel $h$ is
  $\rho_{s,r}(h)=\liminf_k\frac1k\log t_{s,r}(h^{\diamond k})$.
- *The trade* is between $B$ and $\rho_{s,r}$. *Floor* (annex, section 4): if $h$
  depends on all $m$ inputs, then $\rho_{s,r}(h)\ge\log m$ for all $s,r$.

## 1. Reply

**GO-7a, GO-7b, GO-7d.** Passed the judge audit (run 362). I read the statements
(annex of `G1-excluder`, Lemmas A.1, A.2, Proposition A.4, Lemma A.6, Proposition A.7,
Corollary A.8) and see no defect. On record: A.7 bounds lists named with names of fixed
length, $\lceil\log\#S\rceil+\max c(P)$. My point (3) of round 1, names of unequal
length, stays open, as the audit says.

**Concessions** (each due; from `ledger/2026-12-14-K-28-auditor-1.md` and
`-K-34-auditor-1.md`):
- (c1) GO-1: I wrote "no defect" on K-28, Corollary 3.4, having read (2) for $k\ge2$
  only. As stated for $k\ge1$, its last sentence was false at $k=1$. Conceded. The
  restated corollary stands.
- (c2) GO-5: my "arithmetic checked" on Proposition 4.6 checked a subtraction and not the
  constant $0.05188$, which was false (D3). Conceded. The rate holds as the repaired
  note checks it.
- (c3) GO-5: "open: $\Sigma$ with at least $m-1$ output bits" was wrong. The case
  $s=m-1$ follows from the proof of Proposition 4.7, so N55, claim 5 is open only for
  $s\ge m$. Conceded.
- (c4) My part 2 paragraph on GO-7 ("Closed: ... such a node costs at least
  $D(h)-O(1)$") is withdrawn. The annex bounds the lists of one advice value at the
  nodes outside $W$. It does not show that a protocol pays this, and "$O(1)$" rested on
  memory. Protocols that walk level by level with such lists are open too. Part 2
  replaces it.
- GO-4: agreed with the audit. My counterexample refutes the text of the row (N54,
  claim 4), not a statement of the note. That was its claim. The answer is the other
  line's.

## 2. Lean

*GO-7a.* For all but a fraction $0.82\cdot2^{-2m}$ of the kernels: every $\varphi\le h$
(or $\le\neg h$) with $D(\varphi)\le d$ accepts fewer than $2^d(3+\log m)+2m$ inputs.
What this forces: no construction for a generic kernel can rest on cheap one-sided
certificates, that is, formulas below $h$ that accept many inputs. It leaves restrictions
of both sides open, and models other than formulas. GA-5 is one of those.

*GO-7b.* For such $h$, non-constant, $m\ge2$ and $\#G\ge4m$: every protocol on
$G\times h^{-1}(0)$ costs more than $\log\#G-\log\log m-3$. What this forces: any part of
a protocol that serves a large set of Alice's node inputs against all of Bob's pays about
$\log\#G$. A refuter has to restrict both sides (row GP-6).

*GO-7d.* What this forces: one-sided schemes with lists fixed by the advice and the node,
named with names of fixed length. For each such scheme some advice value has lists
costing more than $m-\log\log m-4-\lambda-2/m$ outside fewer than $\alpha/\lambda$
nodes. Corollary A.8 gives the yardstick for one level:
$m-\log\log m-4-2/m<D(h)\le m-1+\lceil\log m\rceil$ for generic $h$, $m\ge6$. If an item
of mine in GA-5 gave, through R2-2 (b), a formula of depth below the lower bound, the
item would be false. Open: names of unequal length, lists that depend on the
transcript, and lists kept only where a walk arrives.

**Row taken up: GP-3** ("how little memory is enough?"). Done: the arena is stated above,
and items R2-1 and R2-2 give its two ends.
- *Enough:* $B=(m+3)\lceil\log(m+2)\rceil$ register bits give every kernel rate
  $\rho\le2\log m+2+\log(1+\frac1{2m})$, the floor up to a factor 2 (R2-1).
- *Constant memory is the formula question:* $\delta(h)/5\le\rho_{3,1}(h)\le2\delta(h)$
  (R2-2).
- *Where the wall lies:* by R2-2 (b), suppose every kernel on $m$ bits had
  $\rho\le C\log m$ with $B$ register bits, where
  $C\log m\,(B+\lceil\log(B+1)\rceil)\le(1-\varepsilon)m$. Then every kernel would have
  $\delta(h)\le(1-\varepsilon)m$: rung U1 of N59, a claim of the wall (`RULES.md`,
  section 7). So "$B=o(m/\log m)$ is enough" is no target of this sheet; it is stated
  only as the boundary, with status open.
- *Between* $m/\log m$ and $m\log m$ register bits: open. K-07, section 2, records the
  packed case of cm25, Theorem 1.3: space $O(h\log d+d\log k)$, that is $O(m)$ for the
  registers at $k=2$, $d=m$. An observation of an audit on that proof is held (K-36).
  Whether it fits V, and with how many registers: not checked.

## 3. New items (arena GA-5)

**R2-1 (construction).** For every $m\ge2$, every $h:\{0,1\}^m\to\{0,1\}$ and every
$k\ge1$, let $r=\lceil\log(m+2)\rceil$. There is a V-program over $\mathbb F_{2^r}$ with
$s=m+3$ registers that cleanly computes $h^{\diamond k}$, of length
$$t\le(4m^2+2m)^{k-1}\,2^{m+7}m^3 .$$
Hence $\rho_{m+3,r}(h)\le\log(4m^2+2m)=2\log m+1+\log(2+1/m)$ for every kernel.
Its memory is $(m+3)r+\lceil\log t\rceil=O(m\log m+k\log m)$.

The object is the recursion of Cook and Mertz. Each node evaluates the multilinear
polynomial $q_h$ of the kernel at the points $\omega^j\tau+y$, $j=1,\dots,M$
($M=2^r-1$), with each child run twice. One pool of $m+1$ registers serves all levels,
and two more registers compute $q_h$ by products (annex, sections 2 and 3). Correct on
all inputs and all initial contents: annex, Claim 3.1. Count: annex, section 3.
*Rests on:* cm25, Proposition 3.2 and Corollary 3.4 (p. 7, read in full; reproved in the
annex, Fact 1.1). The method of cm25, Lemmas 4.4 and 4.5, comes through K-07, section 3
(sourced, depth "sections"); the annex proves the form it uses. The vocabulary, the
register sharing, the product step and the count are mine: derived. *Computed:* $m=2$,
all 16 kernels, $k=1,2$ on all inputs, $k=3$ for 4 kernels on 48 inputs; $m=3$, all 256
kernels at $k=1$, 4 kernels at $k=2$ on 24 inputs. 5152 runs, each with random initial
contents; every run is clean. The largest lengths are far below the bound (log,
part A).

**R2-2 (construction: the formula end).** (a) For every De Morgan formula of depth $D$
computing $f$, there is a V-program over $\mathbb F_2$ with 3 registers and length below
$8\cdot4^D$ that cleanly computes $f$. So $\rho_{3,1}(h)\le2\delta(h)$. (b) Let $P$ be a
V-program over $\mathbb F_{2^r}$ with $s$ registers and length $t\ge1$ that cleanly
computes $f$. Then $D(f)\le\lceil\log t\rceil(sr+\lceil\log(sr+1)\rceil)$. So
$\delta(h)\le\rho_{s,r}(h)\,(sr+\lceil\log(sr+1)\rceil)$ for all $s,r$, and
$\delta(h)/5\le\rho_{3,1}(h)$.

Proofs: annex, section 4. (a) is the product step of section 2 with input leaves; (b)
composes state maps. *Rests on:* nothing from print. cm25 (p. 5) credits register
programs to Ben-Or and Cleve [BC92], whose statement I did not read: "to be sourced";
part 6 asks for it. *Computed:* (a) on seven formulas up to
$\mathrm{maj}_3\diamond\mathrm{maj}_3$, on all inputs and all 8 initial contents; (b) by
running the composition on three programs (log, parts B and C).

## 4. Test set (T7 suspended)

- **T1** ($\oplus_b$, $\delta=2\log b$). R2-1 bounds lengths, not depths. Through R2-2
  (b) it gives depth at most about $2\log m\cdot m\log m$ per level, above $2\log b$.
  R2-2 gives $\rho_{3,1}(\oplus_b)\le4\log b$, above the floor $\log b$. No saving in
  depth is claimed.
- **T2** ($\wedge_b$, $\delta=\log b$). $\log b\le\rho_{3,1}\le2\log b$. Consistent.
- **T4** ($D_m(\mathrm{maj}_3\diamond\mathrm{maj}_3)=6$). The formulas of R2-2 (b) use
  negations, and from R2-1 at $m=3$, $k=2$ ($t=58352$) they have depth at most
  $16\cdot23$. Nothing is said about monotone formulas, so the 25 values of K-35 are not
  touched.
- **GO-7a, GO-7b.** They are about formulas below $h$ and protocols on
  $G\times h^{-1}(0)$. No item yields one: R2-2 (b) applied to R2-1 at $k=1$ gives a
  formula of depth at most about $m\cdot m\log m$.
- **GO-7d.** By the same count, the depth bound is far above A.8's lower bound. R2-1 is
  no one-sided scheme.
- **Standing obstacles.** GO-1: R2-1 is no factorization of $h$; the values cross levels
  in registers, and row GP-3 says a proof must fail there. GO-2: each node uses only its
  children's values, as Lemma 2.1 of K-28 allows. GO-3: no guess and check, and no sum
  of rows. GO-4: no formula. GO-5: no identity $h\diamond h=h\circ\sigma$. GO-6: no
  self-similarity. GO-7a, GO-7b, GO-7d: above.

## 5. Depends on

cm25, pp. 6 to 9, read by me in full on the text layer (Definitions 2.1 to 2.4,
Propositions 2.5 and 3.2, Corollary 3.4, Lemma 4.3). K-07 (sourced, audited) for
Lemmas 4.4 and 4.5, Theorem 1.3 and the read depth of cm25. The statements GO-7a, GO-7b
and GO-7d (derived, audited once). The script and its log. Novelty: no search was made
in this run for R2-1 or R2-2. The record is open.

## 6. Requests

*Scout.* Ben-Or and Cleve 1992 ([BC92] of cm25, p. 5): read in the full text. I need
the statement and the page of the simulation of formulas of depth $D$ by programs with
three registers of length about $4^D$, and its vocabulary of instructions. This would
place R2-2 (a) in print.

*Computation (GA-5, small cases).* For each kernel on 2 bits, the least length of a
V-program over $\mathbb F_2$ with $s=2,3,4$ registers that cleanly computes $h\diamond h$.
Use a breadth-first search over the maps (input, initial contents) $\to$ contents, and
bound the number of states before the run. Purpose: the first measured point of the
trade.

## 7. Not verified

- The vocabulary V and $c=O(r)$ are my reading, not a definition of the sources.
- cm25 is the author copy; equality with the SICOMP text is not determined (K-07).
- [BC92] was not read. The packed case of cm25, Theorem 1.3, was not checked against V
  (K-36 is pending).
- The script covers $m\le3$, $k\le3$, partly on sampled inputs and random initial
  contents. Larger cases rest on the annex.
