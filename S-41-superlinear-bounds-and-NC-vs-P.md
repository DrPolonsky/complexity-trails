# S-41. Scout note: superlinear circuit bounds and NC against P

Analysis session, 18 Dec 2026 (Round 41 of the analysis record). Written for the owner.
Nothing here is an order to the chair.

**Marks.** **[read]**: I read the statement in the source named, in this session.
**[reported]**: a source says so and I did not check it. **[derived]**: my own step, not
audited. I built no Lean file and checked no proof. "The release" is the repository
`openai/math` at commit `d8a83e95f` (14 Dec 2026). "The note" is Weis 2026 (Section 8).

## 0. Proposals for the owner

1. **One scout issue for team R** (the chair gives the number): "The list-distinctness
   lemma under tests 1, 2, 5 and 6". To hand in: one row for the reach table, with where
   the bound stops; test 5 under conventions (u) and (a) of `notes/r/R-01-reach-table.md`,
   Section 0.1; an audit of the count of Section 6.2 below; the reading of
   `Diagonal.Resists` and `Diagonal.Descent` (Section 3). Sources: Section 4 of the
   preprint (four pages), the note (all of it), three Lean files.
2. **After that issue is audited:** a small builder edit of column 5 of the ledger
   (`notes/m/M-10-threshold-ledger.md`) in the rows whose model is circuits with gates
   counted and no depth bound (LO8, LO11 and the compact rows with the same model). The
   entry "linear, for another problem" gains a second line: "$N(\log N)^{\sigma}$ for
   element distinctness, claimed 24 and 25 Nov 2026, unrefereed, formal proof reported".
3. **A ruling on the wording of X2** (Section 6.3). The second refuter clause has its
   first candidate. I think the wording fails and the hypothesis does not.
4. **K-26, with a new reason.** The offer to reproduce the Lean check of the release now
   has a small, sharp target: build `BatchDescent.Hard` and the file
   `CircuitLowerBound.lean` of the note. The note reports 34 minutes on a laptop.

Nothing changes for team K, for the game or for gate E2-K2.

## 1. The short answer

- **NC against P is open. So is NC¹ against P.** I found no claim of either separation:
  not among the titles of the release (752 manuscripts by its own count); not in
  Anthropic's `formal-math` repository (folders `3sum-apsp`, `eth`,
  `isp-hilbert-spaces`, `lattices`, `vp-vnp`, `zeta23` at its commit of 2 Dec) **[read:
  listings]**; not in the searches of Section 9. A paper of late November still treats
  $\mathsf P\not\subseteq\mathsf{NC}^1$ as unproved: it is what the composition conjecture would give ([Chukhin and others 2026](https://doi.org/10.48550/arXiv.2611.36230) (not read in full)).
- **What is new** is a bound on size, not on depth: about $N(\log N)^{\sigma}$ gates for
  element distinctness against general circuits. The function lies in
  $\mathsf{AC}^0$. So the bound separates no two classes that contain $\mathsf{AC}^0$.
- **How it bears** on our work: Section 6. In one line: it is the first claimed bound
  above linear in the model where the amplification thresholds of the ledger live; its
  method is a routing bound with a ceiling of $O(N\log N)$; and it is the first live test
  of X2's second refuter clause.

## 2. What is claimed

### 2.1 The lemma (Theorem 2.2 of the preprint)

**[read]** OpenAI, "The matrix multiplication exponent is nine fourths", 24 Nov 2026,
Section 2.1. A *bit tensor* of arity $u$ is a function $\{0,1\}^u\to k$. A *tensor
network* puts such a table on each vertex; a wire pairs two argument positions; the
unpaired positions are exterior bits. Its value at a setting of the exterior bits is the
sum, over all settings of the internal wires, of the product of the tables. *Trivalent*:
every vertex has arity at most three. *Volume*: vertices plus wires.

$D_w$ is the zero-one tensor of a list of $2^w$ words of $2w$ bits: one exactly when the
words are pairwise distinct. It has $n_w=2w\cdot2^w$ exterior bits. $D_w^{\otimes t}$
tests $t$ independent lists; the network may join vertices of different lists.

> **Theorem 2.2.** For a finite field $k$ there is $\sigma>0$, depending only on $k$,
> such that for all large $w$ and every $1\le t\le 2^w$:
> $\mathrm{vol}_k(D_w^{\otimes t})>t\,n_w\,w^{\sigma}$.

**[read]** The formal statement, `lean/OAI/LinearAlgebra/MatrixExponent/ListBounds.lean`
and `BatchDescent/Hard.lean`: `ManyList (Realizes F)` for every finite field `F`. In
words: there is $\sigma>0$ such that for all large $w$ and all $t,m$ with
$1\le t\le 2w\cdot2^w$, if some network with $v$ vertices realizes the $t$-fold product
and $m=v+t\cdot2w\cdot2^w$, then $t\cdot2w\cdot2^w\cdot w^{\sigma}<3m$. A second theorem,
`manyList_full`, allows $t$ up to $2^{w^{1+\eta}}$. Networks are an inductive family
(`Network.lean`): tables on at most three bit positions, juxtaposition, composition with
a sum over the middle, trace, rewiring.

### 2.2 The Boolean consequence

**[read]** The note, Lemma 3.1 and Theorem 1.2. A circuit with $N$ inputs and $s$ gates of
fan-in two over the full binary basis becomes a trivalent network of volume at most
$10s+3N+5$ over every field: one table per gate, equality tables for fan-out, the output
pinned to one. For each input exactly one setting of the internal wires is consistent.
Hence, if Theorem 2.2 holds for one finite field: for all large $w$ every such circuit
for $D_w$ has more than $N w^{\sigma}/5$ gates, $N=n_w$. That is
$\Omega(N(\log N)^{\sigma})$. The constant $\sigma$ and the threshold on $w$ are not
explicit.

**[read]** Upper bounds in the note: $D_w$ has uniform depth-three $\mathsf{AC}^0$
circuits with $O(N^2/\log N)$ gates (Lemma 2.4), and circuits of size $O(N\log N)$ from
the sorting network of [Ajtai, Komlós and Szemerédi 1983](https://doi.org/10.1145/800061.808726) (not read in full). The gap is between
$(\log N)^{\sigma}$ and $\log N$.

**[reported]** [Zhou 2026](https://doi.org/10.48550/arXiv.2611.38525) (not read in full; an automatic account of two parts of its text),
Theorem 7.17: the bound holds at every input length, by padding, for a language in
logspace-uniform $\mathsf{AC}^0$; hence $\mathsf P\not\subseteq\mathrm{SIZE}(O(N))$.
Theorem 7.22: the same kind of bound for satisfiability of unit clauses and for
promise-USAT in a fixed encoding. Remark 7.18: depth at least
$\log N+\eta\log\log N-O(1)$. The paper says that neither consequence gives a
superpolynomial bound. Earlier records it cites for explicit functions in the same model:
$3.1N-o(N)$ ([Li and Yang 2022](https://doi.org/10.1145/3519935.3519976) (not read in full)) and a claimed $4N-O(\log N)$ (Mishra and Santhanam 2026,
ECCC TR26-260, not opened).

**[reported]** Press: New Scientist, about 5 Dec 2026 (the site is closed to me; read
through an aggregator): Or Zamir and Ryan Williams noticed the consequence and call it
the first superlinear bound for Boolean circuits on a non-trivial problem; Zamir calls
the preprint hard to read.

### 2.3 Further consequences in the note

All **[read]** in the note, none checked by me, none formalized except Theorem 1.2.

- **Direct sum.** The AND of $t\le2^w$ independent instances needs more than
  $tNw^{\sigma}/5$ gates (Corollary 4.1).
- **Problems that contain $D_w$:** sorting $2^w$ words of $2w$ bits; counting distinct
  words; acyclicity of a graph given by its edge list (Corollary 4.2).
- **Counting circuits.** A circuit with $s$ gates and $m$ witness bits that computes
  $D_w$ by counting witnesses modulo $p$ has $s+m>Nw^{\sigma}/5$; so have unambiguous
  circuits (Corollary 4.4). The network model sums over internal bits, so it covers
  them.
- **A separation at linear size** (Remark 4.5). The complement, "some word repeats",
  has nondeterministic circuits of size $O(N)$ with $2w$ witness bits: guess two indices,
  select the two words by multiplexers, compare. Deterministic circuits, unambiguous
  circuits and circuits counting modulo $p$ need $\Omega(N(\log N)^{\sigma})$.
- **Worst case only** (Section 6.4). A network over $\mathbb F_2$ of size $O(N)$ agrees
  with $D_w$ on all but an $\varepsilon$ fraction of inputs: count colliding pairs modulo
  two after isolating one pair by affine hashes. The lemma has no average-case form.
- **A test that would refute the lemma:** circuits for $D_w$ of size $N\,w^{o(1)}$.

### 2.4 Relatives in the same releases

- **[read]** OpenAI, "The Exponential Time Hypothesis is False", 25 Oct 2026, abstract
  and Corollary 1.4: a deterministic algorithm counts the satisfying assignments of a
  $k$-CNF in time $(n+m)^{O_k(1)}\,2^{n/(\log n)^{1/2+o(1)}}$; some $L\in\mathsf
  E^{\mathsf{NP}}$ needs more than $c\,n\sqrt{\log n}$ gates of fan-in two for infinitely
  many $n$. The proof of the corollary is Williams's passage from algorithms to bounds
  (its Appendix C.1). Anthropic's repository has a second refutation, credited to Claude
  **[reported: its README]**.
- **[read: README only]** "The logarithmic exponent of finite Fourier transforms", 24
  Nov: the least number of binary *linear* gates for the Fourier transform of an abelian
  group of order $N$ is $N(\log N)^{1/2+o(1)}$, upper and lower bound, and $J$ inputs
  cost $J$ times as much.
- **[read: README only]** "The logarithmic exponent of integer multiplication on tapes",
  24 Nov: a multitape machine multiplies in time $n(1+\log n)^{1/2+o(1)}$; the matching
  lower bound is conditional (a weak form of ETH).
- **[read]** "Beyond the Square-Root Exponent for Depth-Three Boolean Circuits", 23
  Sept, Theorem 1.1: a language in $\mathsf P$ whose OR-AND-OR circuits need
  $2^{\omega(\sqrt n)}$ gates.
- **Arithmetic circuits** (Round 35): $\mathsf{VP}\ne\mathsf{VNP}$ from both
  laboratories, 23 and 24 Nov. [Raz 2026](https://doi.org/10.48550/arXiv.2612.06725) (not read in full) builds on them for non-commutative circuits.
- Not from a laboratory: [Korten 2026](https://doi.org/10.48550/arXiv.2609.38677) (not read in full), top-down bounds for $\mathsf{AC}^0$ at every depth, its first
  part found by a model; [Chukhin and others 2026](https://doi.org/10.48550/arXiv.2611.36230) (not read in full), already in the repository (`WP-K1.md`).

## 3. The proof, as far as read

**The written proof** (preprint, Section 4; **[read]**, four pages; the note, Section 6.1,
gives the same account).

1. *Reduction to tagged permutations.* Two tests of $D_w$ check that tags $j_i$ form a
   permutation $\pi$ and that $x_i=y_{\pi(i)}$ for all $i$. The second uses a signed
   sum. A network for $D_w^{\otimes t}$ of volume $V$ gives one for $t$ tagged
   permutations of volume $2V+O(tNh)$.
2. *Fields "without ports".* Lemma 4.1: a fixed trivalent topology that, for every
   permutation in the support of a distribution, realizes $r$ wires **for some choice of
   the tables**, with each input uniform on $q$ destinations, has size
   $\Omega(r\sqrt{\log q})$. Proof: place the vertices in a metric space of the
   companion paper; "prices" bound the sum of the distances to the destinations by the
   sum of the edge lengths; an entropy bound for graphs of bounded degree makes most
   destinations far. This gives every $\sigma<1/2$.
3. *Fields "with ports".* A batch bound for a tensor that counts signed computation
   paths of a clocked universal machine ($t$ copies need volume above $t\ell^{1+\delta}$,
   companion paper, Theorem 12.1), and a "descent": if tagged permutations were cheap,
   every network of size $s$ could be made in batches at $s\,h^{-a}$ per copy. Iterate
   and contradict the batch bound. This gives a small $\sigma$.

Which finite fields have ports is not settled in the papers **[reported: the note]**.

**The formal proof** does not split on ports **[reported: the note, Section 5; I read the
statements]**. Its chain is `ManyList` from `Tagged.Hard` from two properties
(`Diagonal/Bounds.lean`):

- `Resists`: for every constant $C$ there is a tensor $U$ on at most $N=2^w$ bits with
  a network of at most $Nw^k$ vertices such that $d$ copies need more than $C\,N\,d$,
  for all $d\le N^{\delta}$, even in a wider model with certain tables of high arity. It
  is proved from a "quasi-linear universal processor" (`Processor/Resistance.lean`).
- `Descent`: if tagged permutations are not hard, every network of size $M\le N^{21/20}$
  can be made in batches at $M\,w^{-\alpha}$ per copy plus a charge per exterior bit.

So the logical form is: **routing is hard, because if it were cheap every quasi-linear
network could be mass-produced at linear cost per copy, and a universal processor
cannot be.** A hierarchy by self-simulation, carried to an explicit function by a
compression. **[derived]** reading of two definitions and one docstring; I read no
proof.

## 4. Status

- Unrefereed. The author line is "OpenAI"; the release says its results come from an
  unreleased model and that about 42 percent of the top-line results are formalized
  **[read: README]**.
- **[reported: the note, Section 5]** The note's author built the modules at commit
  `3344da5` with Lean 4.34.1 in 34 minutes; 592 modules, none with `sorry` or an
  `axiom` declaration; `manyList` and the exponent theorem depend on the three standard
  axioms only. His file `CircuitLowerBound.lean` states the circuit bound in the
  vocabulary of two independent libraries (CSLib circuits, Complexitylib's
  `elementDistinctness`): for every $c$ and all large $w$, complexity above $cN$, over
  the full binary basis and over the De Morgan basis; and the quantitative form
  $Nw^{\sigma}<18s+6N+12$. Replayed with `leanchecker --fresh`. Not run: OpenAI's
  comparator tool, a second kernel.
- **[read]** I read those statements in his file and in the release. I did not build.
- By the owner's convention a Lean formalization counts as proof. Then the superlinear
  bound counts as proved **on the note's report of the build**. The expedition has not
  reproduced it (K-26).
- The note declares the help of an AI model, and that its author has not checked every
  informal argument. Its consequences other than Theorem 1.2 are informal.

## 5. No separation of NC from P

1. **The hard function is in $\mathsf{AC}^0$.** Both $\mathsf{NC}$ and $\mathsf P$
   contain it.
2. **Size, not depth.** The depth that follows is $\log N+\sigma\log\log N-O(1)$: a
   circuit with one output and depth $D$ has fewer than $2^D$ gates under the output.
   Nechiporuk's bound for element distinctness, about $N^2/\log N$ for formulas over the
   full basis (as `notes/r/R-02-natural-proofs-for-formulas.md` records it), already
   gives depth about $2\log N$.
3. **A factor of a power of the logarithm**, with a ceiling of $\log N$ for this
   function. The amplification theorem that reaches $\mathsf{NC}\ne\mathsf P$ is that of
   [Lipton and Williams 2013](https://doi.org/10.1007/s00037-013-0069-5) (not read in full by me; the team's sheet M-03 is audited): no circuits of size $n^{1.1}$ and depth $n^{1-\delta}$
   for circuit evaluation, for every $\delta$ (ledger, row LO8). A gain of a power of
   $n$, with a depth bound.
4. **[derived] The method cannot give circuit evaluation a superlinear bound.** It
   charges for routing: $r$ bit-wires with $q$ possible destinations cost
   $r(\log q)^{\sigma}$, and never more than $r\log q$ (sorting networks). An instance of
   circuit evaluation of length $n$ lists about $n/(3\log n)$ gates; each wire carries
   one bit and its address takes $\log n$ bits of the input. So its routing content is
   $r\log q=O(n)$. The lemma is superlinear only where a record's payload is as long as
   its address: the regime of $D_w$.
5. **The thresholds of magnification** for $\mathsf{NP}\not\subseteq\mathsf P/\mathrm{poly}$
   are in the same model but for other problems and at $N^{1+\varepsilon}$ (ledger, row
   LO11: [Oliveira, Pich and Santhanam 2021](https://doi.org/10.4086/toc.2021.v017a011) (not read in full by me; sheet M-04)). Versions of MCSP show no routing content.

## 6. Bearing on the expedition

### 6.1 The ledger

Column 5 ("best proved, same model and measure") of rows LO8 and LO11 reads "linear" for
explicit functions, as the papers of 2019 to 2022 report. If the claim stands it reads
$N(\log N)^{\sigma}$, for another problem. The gap to $N^{1+\varepsilon}$ stays a power
of $N$ against a power of $\log N$. The witnesses of column 8 are untouched.

### 6.2 The three tests, a first reading

- **Test 1 (oracle).** For a non-uniform bound on one explicit function the reach table
  records no standard sense (R-01, Section 0.1). Same entry as the other circuit rows.
- **Test 2 (natural proofs).** Not determined. Three data. The hardness is worst-case
  only (Section 2.3). The formal proof takes its hardness from a diagonal family and
  moves it by a compression: on its face a property of one function, with no largeness.
  The size is where the question is live: the ledger records the remark of
  [Fan, Li and Yang 2022](https://doi.org/10.1145/3519935.3520010) (not read in full by me; R-02, Section 7) that with exponentially secure candidates natural proofs may not reach
  $n\log^{10}n$.
- **Test 5 (locality), convention (u), one unit per gate. [derived]** The bound does
  not survive, for any $\beta>0$, because the statement is false there: with gates of
  fan-in $N^{\beta}$ computing arbitrary functions, $D_w$ has circuits of
  $O_{\beta}(N)$ gates. Proof sketch: a sorter of $k=N^{\beta}/2w$ words is $2wk$ gates,
  one per output bit. Columnsort ([Leighton 1985](https://doi.org/10.1109/TC.1985.5009385) (not read in full; recalled)) sorts $n$ items in an $r\times s$ array, $r\ge2(s-1)^2$, by
  four rounds of sorting the columns and four fixed permutations. Recursion on the
  columns reaches size $k=n^{\gamma}$ after $\log_{3/2}(1/\gamma)$ levels, so there are
  $(1/\gamma)^{\log_{3/2}4}$ rounds; each round has $N$ gates. Then $O(N)$ gates compare
  neighbours. The row would look like Khrapchenko's for parity: the bound dies because
  the target is easy with large gates.
- **Test 5, convention (a), the cost of an AND.** Not recorded. The preprint states the
  lemma for trivalent networks only. Lemma 4.1 holds for every choice of tables on a
  fixed topology, and `Resists` is stated "even with quasilinear macro gates": two hints
  that a form with wires counted may survive. To be read, not guessed.
- **Test 6 (composition).** Nothing. The papers give a direct sum over independent
  copies, and nothing on $f\diamond g$. For formulas a direct sum over independent
  copies is free: leaves add over disjoint variables under AND **[derived, standard]**.

### 6.3 Hypothesis X2

X2's second refuter clause: "a lemma that passes all three tests above linear size for
general circuits". On the reading of 6.2, with "passes" meaning "is not stopped by", the
lemma is stopped by none of the three: test 1 has no sense here, test 2 finds no
largeness, test 5 under (u) finds no survival. **So the clause is met as worded**, if the
proof is right and R-04 reads the tests as I do.

I do not think the hypothesis fails. The lemma stops at $O(N\log N)$ because its target
is easy. That is a fourth way to stop, and X2 names three. Two repairs:

- (i) X2 speaks of lemmas "whose reach is not bounded by the cost of their own target":
  a lemma stops at one of the three walls, or at the complexity of its target.
- (ii) X2 stands as worded and is recorded as refuted by its second clause, with the
  remark that the refuter reaches no threshold of the ledger (Section 5, items 4 and 5).

Against my own reading: under convention (a) the lemma may survive, and then locality
names the wall and X2 holds as worded. The charter leaves the convention to each entry.
That is why this is a ruling and not a finding.

### 6.4 Hypothesis X4

Two data in its favour, one **[derived]**.

- The bound for $\mathsf E^{\mathsf{NP}}$, $c\,n\sqrt{\log n}$, comes from the algorithm
  (Section 2.4). **[derived]** The same algorithm decides satisfiability of a circuit
  of size $s$ on $n$ inputs in time $2^{(n+s)/(\log(n+s))^{1/2+o(1)}}$, through the
  usual 3-CNF with one variable per gate. That beats $2^n$ up to
  $s=n(\log n)^{1/2-o(1)}$. The algorithm that reads the code works up to the size where
  the bound is proved.
- **[reported: the note, Section 6.2]** The written papers imply a dichotomy. If some
  finite field has no ports: cyclic shift and integer multiplication of $r$ bits need
  $\Omega(r\sqrt{\log r})$ gates. If every characteristic has ports: the number of
  satisfying assignments of a circuit of size $s$ modulo $p$ is computable in time
  $2^{O((s+N)^{1-\eta})}$, and, over characteristic two, a language in
  $\oplus\mathsf P$ has no circuits of size $n^{1+\delta}$. In that branch the bound is
  proved from the algorithm. Neither branch is formalized.

The exponent $1/2$ recurs in five statements of Section 2.4 and Section 3. They share
one model and one family of proofs, so they are not five independent data.

### 6.5 Round 35

Round 35 asked what of the formal separations replays over the Boolean ring, and found:
their witnesses collapse there; "a price cannot charge a re-read" (Remark 35.8). Both
stand. But the round looked only at the separation arguments. The same release held a
lemma in the model of bits with a Boolean consequence, public since 25 Nov, and Round 35
did not report it. The correction: **a replay exists, through routing, with a gain of a
power of the logarithm.** Lemma 4.1 does not charge re-reads either. It charges
distance: copying a bit does not carry it across the network.

### 6.6 The owner's inquiry

For the catalogue of arguments that P against NP is decided by ZFC, one new specimen: a
wall that stood for fifty years, "nothing above linear for general circuits", fell to a
proof in ZFC, machine-checked on report, whose hardness source is a diagonal one. This
weakens "decades without progress" as evidence of unprovability at that wall. It says
nothing about the distance from $N(\log N)^{\sigma}$ to a superpolynomial bound.

## 7. What I did not do

- No proof read in full; no Lean build; the companion papers opened only at their
  READMEs (one of them read in Round 35).
- The note's Lemma 3.1 (the count $10s+3N+5$) not checked line by line.
- Which finite fields have ports: open in the sources.
- The reading of `Resists` and `Descent` is from their statements.
- Zamir's and Williams's own words: not reached.

## 8. Sources

- OpenAI, "The matrix multiplication exponent is nine fourths", 24 Nov 2026,
  `https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026`
  (not read in full: pages 2, 3, 7, 8, 12 to 15; Lean statements). Its references 42 and
  43 are the two companions: "Euclidean geometry in the asymptotic spectrum of tensors"
  and "Circuit lower bounds for Hamiltonian cycle and the permanent", same release.
- Weis, "The list-distinctness theorem behind ω = 9/4 implies superlinear Boolean
  circuit lower bounds", 25 Nov 2026,
  `https://github.com/danielweis/list-distinctness-circuits`, commit `eea4c99` (read
  from its source, except the proof of Lemma 3.1).
- [Zhou 2026](https://doi.org/10.48550/arXiv.2611.38525) (not read in full).
- OpenAI, "The Exponential Time Hypothesis is False", 25 Oct 2026, same release
  (abstract, Corollary 1.4, Appendix C.1).
- Anthropic, `https://github.com/anthropics/formal-math`, commit `6bb031d` of 2 Dec 2026
  (folder list; README in a stored copy of 10 Nov).
- [Raz 2026](https://doi.org/10.48550/arXiv.2612.06725) (not read in full); [Chukhin and others 2026](https://doi.org/10.48550/arXiv.2611.36230) (not read in full); [Korten 2026](https://doi.org/10.48550/arXiv.2609.38677) (not read in full).
- [Lipton and Williams 2013](https://doi.org/10.1007/s00037-013-0069-5), [Oliveira, Pich and Santhanam 2021](https://doi.org/10.4086/toc.2021.v017a011), [Chen and others 2022](https://doi.org/10.1145/3538391): through the audited
  sheets M-03, M-04, M-06 and the ledger M-10 (not read in full by me).
- [Fan, Li and Yang 2022](https://doi.org/10.1145/3519935.3520010), [Li and Yang 2022](https://doi.org/10.1145/3519935.3519976), [Leighton 1985](https://doi.org/10.1109/TC.1985.5009385), [Ajtai, Komlós and Szemerédi 1983](https://doi.org/10.1145/800061.808726) (none read in full).
- A further unrefereed write-up exists: Bhattacharjee, Preprints.org 202611.0576, version
  4 of 4 Dec 2026. Not used.

Identifiers resolved on 18 Dec 2026 (`results/round41_doi_check.json`).

## 9. Coverage

Searched: the web, six queries, 18 Dec 2026 (element distinctness and superlinear
bounds; OpenAI and circuit bounds; Zamir and Williams; a claimed proof of NC against P;
magnification and locality with the new bound; NC¹, formulas and the composition
conjecture in December 2026); arXiv, one query by date; the titles of the release;
Anthropic's repository by listing. New Scientist's article was closed to me. Zhou's
paper reached me as an automatic account of two parts of its text: check an exact
statement there before reuse. A claim of NC against P that is neither in these two
repositories nor indexed under these words would have escaped me.
