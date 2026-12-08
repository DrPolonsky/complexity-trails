# The CFI query over unordered hypercubes, decided without choice and without counting

A-11. Builder note, 7 Dec 2026. Corrected after its audits: the changes after
`ledger/2026-12-07-A-11-auditor-1.md` are listed in §14; those after
`ledger/2026-12-07-A-11-auditor-2.md` in `ledger/2026-12-08-A-11-builder-4.md`. It condenses, for a
reader who knows descriptive complexity, `notes/a/A-04-hypercube-dp.md` (the scheme),
`notes/a/A-07-choiceless-program.md` (the program and its bounds) and
`notes/a/A-10-literature-convention.md` (the conventions). This note changes no
mathematics. Every statement points to the place where its full version is. **The program
text is reproduced in Appendix A.**

**What is claimed.** Let $n\ge3$ and $N=2^n(n+2^{n-1})$. The program $\Pi$ of A-07 is a
program of the model of Blass, Gurevich, Shelah 1999, without counting. On every finite
structure isomorphic to the CFI graph over the hypercube $Q_n$ in the convention without an
edge inside each pair (`STATE.md` E1), given as a bare graph (one symmetric relation, no
order, no colours, no gadget partition), it halts after $5n+\lceil\log_2(n-1)\rceil+15$
steps, with output true iff the total charge is even, and with at most $20N^2$ active
objects. Its variant $\Pi_{\mathrm{lit}}$, with one added first mode, does the same on
Pago's convention, which has an edge inside each pair, in $5n+\lceil\log_2(n-1)\rceil+16$
steps. The convention E1 is the unordered CFI graph of Pakusa, Schalthöfer, Selman 2018,
and, in a reading (they define only the preordered graph), that of Dawar, Richerby, Rossman
2008. **It is a promise result:** it separates the even from the odd CFI graphs; nothing is
claimed for other structures, and a corrupted input may be accepted. **Not claimed:**
$n\le2$; coloured or preordered inputs; the 1992 presentation with four vertices per edge;
the vector presentation of the 2024 survey; any base graph other than $Q_n$; the transfer to
the form of choiceless polynomial time used in Pago's works (with counting, one polynomial
for steps and for the size of transitive closures), which is plausible and not verified.
**Status:** proved (`ledger/2026-12-07-A-07-chair-3.md`, with its corrections of 23:20 and
23:35). All checking was done by automated agents. No person has read the proof. The audit
record is in §10.1.

**Status tags.** Each statement carries the status of its source in the repository.

| Tag | Meaning |
| --- | --- |
| **[proved]** | written proof in the repository, audited, ruled proved (`ledger/2026-12-07-A-07-chair-3.md`, unless another ruling is named) |
| **[Lean]** | stated and proved in Lean, as the Lean audits record it (`ledger/2026-12-07-L-07-auditor-1.md`, `ledger/2026-12-07-L-08-auditor-1.md`) |
| **[audited]** | written argument in the repository, audited with verdict pass, not ruled |
| **[computed, $n\le k$]** | script and log in `checks/`; small cases decide nothing asymptotic |
| **[derived]** | argued in the repository, not audited, or audited and not ruled; named each time |
| **[sourced]** | a statement of a source, read in full text at the place cited, as recorded in the note named |

**Paths.** All paths are relative to the root of the repository. `notes/` holds the notes
(`notes/a/` is kept on the branch of team A), `ledger/` the hand-ins, audits and rulings,
`checks/` the scripts and their logs, `lean/` the Lean library, `sources/pdf/` the local
copies of sources. Its audits: `ledger/2026-12-07-A-11-auditor-1.md` (fail),
`ledger/2026-12-07-A-11-auditor-2.md` (pass, three minor defects), and the diff read of
their correction, `ledger/2026-12-08-A-11-auditor-3.md`.

---

## 1. Statement

**Input.** $Q_n$ has vertices $\{0,1\}^n$ and edges $\{x,x+e_j\}$ of direction $j$. For
$S\subseteq\{0,1\}^n$, Pago's CFI graph $\mathfrak G^S$ has:
- two atoms $e_0,e_1$ for each edge $e$;
- for each vertex $v$ and each set $X$ of edges at $v$ with $|X|\equiv[v\in S]\pmod2$, one
  gadget vertex $v^X$;
- the edge $v^Xe_i$ iff $e\ni v$ and $i=[e\in X]$;
- the edge $e_0e_1$ for every $e$ (the **edge inside each pair**).

The structure is $(U,R')$, a set of atoms with one symmetric relation;
$N=|U|=n2^n+2^n\cdot2^{n-1}$. The convention E1 is the same graph without the edges
$e_0e_1$, with the charge $t=1_S$. [sourced: Pago 2023 §3, p. 8; dissertation §5.1, p. 90;
comparison in A-10 §2.]

**The model** [sourced: Blass, Gurevich, Shelah 1999, arXiv math/9705225, local copy
`sources/pdf/Blass-Gurevich-Shelah-1999-choiceless-polynomial-time-arXiv-math9705225.pdf`;
§2.4 (p. 7) and §5.1 (pp. 16–17) read in full text in this run, in a Ghostscript extraction;
§4.1–§4.8 as summarised in A-07 §1 and read in full by three auditors]. The function Card
of §4.8 is not used.
- *States.* Objects are hereditarily finite sets over the atoms. A dynamic function has
  value $\emptyset$ except at finitely many locations. Every dynamic function is empty in
  the initial state (A-07 §1).
- *Transitive closure* (§2.4): $\mathrm{TC}(X)$ is the least transitive set $Y$ with
  $X\in Y$. So $X\in\mathrm{TC}(X)$.
- *Critical* at a state $A$ (§5.1): an object that is an atom, or is $0$ or $1$, or is a
  value of a dynamic function, or is a component of a location **where some dynamic
  function takes a value different from $\emptyset$**.
- *Active* at $A$: an element of $\mathrm{TC}(y)$ for some critical $y$. *Active in a run*:
  active at some state of the run. So the count of active objects is over the whole run.
- *PTime program* (p. 17): a triple $(\Pi,p,q)$ of a program and two integer polynomials.
  Its run on an input of size $N$ is the longest initial segment of the run of $\Pi$ whose
  length is at most $p(N)$ and in which the number of active objects is at most $q(N)$. It
  accepts (rejects) the input if this run halts with Output true (false).
- *Separability* (p. 17): $(K_0,K_1)$ is separable if some PTime program accepts all
  structures in $K_0$ and rejects all structures in $K_1$. "The program may accept some
  structures not in [$K_0$] or reject some structures not in [$K_1$]" (BGS name the
  classes $K_1,K_2$; substituted in brackets).

**Theorem 1 (Pago's convention; a promise result).** Let $n\ge3$. The program
$\Pi_{\mathrm{lit}}$ of A-10 §3.5 is a program of BGS without counting such that, on every
structure isomorphic to $\mathfrak G^S$ over $Q_n$ (edge inside each pair present):
1. it halts after exactly $5n+\lceil\log_2(n-1)\rceil+16$ steps, every action consistent;
2. its output is true iff $|S|$ is even;
3. at most $20N^2$ objects are active.

With $p(N)=N$, $q(N)=20N^2$, the triple separates the even structures from the odd ones.
Nothing is claimed on other structures. **[proved]** (A-10 Theorem A, §4.)

**Theorem 2 (convention E1; a promise result).** Let $n\ge3$. The program $\Pi$ of A-07
§4, on every structure isomorphic to $\mathfrak G^t$ of E1 over $Q_n$, halts after exactly
$5n+\lceil\log_2(n-1)\rceil+15$ steps, with every action consistent, with output true iff
$\sum_vt(v)=0$, without counting, and with at most $20n^25^n\le20N^2$ active objects. So
$(\Pi,N,20N^2)$ separates $K_0$ (even) from $K_1$ (odd). Nothing is claimed on structures
outside $K_0\cup K_1$. **[proved]** (A-07 §4, Theorem; §8.)
- This graph is the unordered CFI graph of PSS 2018 [sourced: TOCL §3, pp. 7:6–7:7; A-10
  §7.2], and that of DRR 2008 without its preorder; the latter is a reading of DRR pp. 3
  and 31, since DRR define only the preordered graph (A-10 §7.1). $\Pi_{\mathrm{lit}}$ also
  decides E1 inputs, in one step more (A-10 §7.4).
- *The promise is real.* On a corrupted input (one adjacency moved from $e^b$ to
  $e^{1-b}$), the program halted with Output true in 6 of 6 runs at $n=4$ and 6 of 6 at
  $n=5$, whatever the parity of the uncorrupted graph (`checks/audit_A-12_corrupt.log`).
  BGS allow this. The theorem must not be quoted as "decides whether a graph is an even
  CFI graph".

**Not claimed** (besides the list at the top).
- A-10 Theorem B is another program (route (b): A-07's program with its first two modes
  replaced), for Pago's convention only, with $5n+\lceil\log_2(n-1)\rceil+15$ steps and
  $p(N)=N+25$, for $n\ge2$. It is **[derived]**: at $n=2$ it rests on a reading of the
  proofs, and its active-object bound at $n=2$ is computed only (A-10 §3.7, §4). In E1 at
  $n=2$ the graph is 2-regular and a rotation swaps atoms with gadget vertices (A-07 §2).
- Pago's form of choiceless polynomial time: not checked (A-10 §4; §3 below).

**Why the sizes are affordable.** $N\ge2^{2n-1}$, so $c^n\le(2N)^{\log_4c}$ is polynomial
in $N$ for every constant $c$.
- The table has one entry per subcube: $3^n\le(2N)^{0.80}$ entries.
- There are $n3^{n-1}$ blocks of parallel edges, each with two point objects.
- The entries hold $\tfrac12(5^n-4^n-1)$ non-leaf tuples (plus the empty tuple for even
  input). Entries and points with their closures are $O(5^n)$ objects, and
  $5^n\le(2N)^{\log_45}$, $\log_45<1.17$.

A family indexed by subsets of $V$ ($2^{2^n}$ members) is not affordable, nor is a
labelling of the cut between two halves of a large subcube (§5.7). The tuple and block
counts are **[Lean]** (`sum_card_entry`, `card_blocks`); the $O(5^n)$ closure bound is
**[derived]**, computed for $n\le7$; the count of all active objects is part of the
proved theorems (A-07 §5.2; list in §7).

---

## 2. Where an expert will push, and the answers

The blind referee named three places (`ledger/2026-12-07-A-12-auditor-1.md`, last section).

**Push 1. The block points and the gluing: a hidden choice, or a parity leak?** The
referee states the claim as: the parity torsor of the $2^d$ parallel edges of a block has a
canonical representation of size $O(d3^d)$, built without choice.
- *No hidden choice.* The two points of every block are built from the atoms alone
  (Proposition C, §5.5). The leaves are the pairs $\{e^0,e^1\}$. A step forms the two
  perfect matchings between the point 2-sets of two halves, which is symmetric in the
  halves; takes the union over all split directions; and groups the split elements by an
  equality of quarter sets (Lemma G, §5.4), with no anchor direction. Every "the other
  point", "the other half" and "the split element along $m'$" is TheUnique of a set
  proved to be a singleton, inside a union over all candidates; the referee checked each
  construct (first A-12 audit, Evidence 2). **[proved]**
- *No parity leak.* The point 2-sets do not depend on the charge: Proposition C uses only
  the atoms and their pairing (read off its definition). The charge enters through the
  leaves $\tau^t_v$, and is read through the equality join. With the equality test
  removed, both parities are accepted (first audit of A-04, ablation, $n\le4$,
  **[computed]**). The reference labelling and the values $\mathrm{val}$ occur in proofs
  only.
- *Invariance.* For $n\ge3$ the whole table is mapped onto itself by every automorphism of
  the bare input graph. **[Lean]** (§10.3.)
- *The written proof.* The gluing lemma had no written proof when the referee first read
  the notes (A-12, D1). It is now Lemma G of A-04 §3.2, with Lemma A as one recursion with
  the definition, Lemma F and Proposition C. The referee's second audit read them case by
  case: pass, accept.

**Push 2. The formulation: is this the question as Pago poses it?** Pago's structures
carry the edge $e_0e_1$. Theorem 1 is stated for exactly those structures, for $n\ge3$,
bare and unordered. The reduction is written out (A-10 §3): the formula P1 of A-07 still
defines the edge atoms when the extra edges are present (Lemma L1);
$\varphi(x,y):=R'(x,y)\wedge\neg(x\in\mathrm{EA}'\wedge y\in\mathrm{EA}')$ deletes exactly
the edges $e_0e_1$ (Lemma L2); $\Pi_{\mathrm{lit}}$ is A-07's program with one added first
mode and this formula substituted, and its run is A-07's run one step later (Lemma L4).
**[proved]** The restriction ($n\ge3$, promise, the presentations covered) is stated in the
first paragraph. Three works pose the question without fixing a presentation (§3).

**Push 3. Consistency with Pago's lower-bound programme.**
- *Why the program is not covered.* Pago's Theorems 1, 31 and 67 assume a CFI-symmetric
  program (Def. 17, Def. 19). The texts fix the "necessary" clause of Def. 19 as a
  support condition. Every CFI-symmetric set the program activates has
  $\mathrm{Aut}$-support at most $3n-2$, far below the $\Omega(2^n/n^{1.5})$ needed; every
  activated set of large support fails Def. 17. The mechanism is the consensus node: a
  point of a block of dimension $d$ is the set of its $d$ split elements, which all move
  together, so for even $d$ a flip moves an even number of components and still moves the
  point. **[audited]** (H-06, one audit, pass; §9.)
- *Why PSS-style unions are said to be covered: open in the record.* Pago states that his
  class "contains all the currently known ones" (2302.05426, p. 3) [sourced, A-08 §2.3].
  Whether the union of PSS Definition 4 over one-vertex decompositions is CFI-symmetric in
  the sense of Def. 17, and why, has not been checked by any note of the repository. The
  question is listed for the reader (§11, question 4).
- *No theorem is contradicted.* No theorem of Pago 2023 or of the dissertation has
  hypotheses that the program meets and a conclusion that it contradicts. **[audited]**
  (H-06 §6; its audit, E4.) The theorem bears on the conjecture of p. 97 of the
  dissertation and does not touch the conjecture of p. 25 (§9).
- *Is the scheme a "DRR-algorithm"* in the sense of the dissertation's Chapter 8? Not
  decided. If it is one, and a lifted Chapter 9 bound covered all DRR-algorithms, that
  bound and the theorem could not both hold (A-04 §4, weakened after the referee's D8).
- *Does Pago's withdrawn preprint arXiv 2107.03778 contain the idea?* It was read beyond
  the abstract (v1, pp. 1–3, 11, 12, 15–17, 22, 24, 32; A-08 §2.2) [sourced]. Its Theorem
  5.4 decides the parity given a tree XOR circuit over the vertices, with fan-in dimension
  and path rank $O(\log|G^S|)$, as part of the input or CPT-definable. A subcube recursion
  with one fixed split per node is such a tree; the scheme uses no single split, and a
  choice of one split per subcube has orbit $n!$ (§8). The preprint is withdrawn; its upper
  bound is not restated in the later works opened. [comparison derived]

---

## 3. Background

**CFI graphs and the query.** Cai, Fürer, Immerman built, for a connected base graph, two
graphs that agree locally and differ by a global parity (Combinatorica 12(4) (1992)
389–410, doi 10.1007/BF01305232) [sourced: §6, pp. 16–18 of the author copy; A-10 §1.3].
In the form E1, flipping the two atoms of the edges in $F$ maps $\mathfrak G^t$ to
$\mathfrak G^{t+\partial F}$, so the isomorphism type is the total charge, and the **CFI
query** asks for it (`STATE.md` E1, proved in `notes/t/T-04-twist-note.md`).

**What is known in choiceless polynomial time** [sourced; read depths in A-08 §2, §10].
- Ordered base graphs: Dawar, Richerby, Rossman 2008 (doi 10.1016/j.apal.2007.11.011);
  restated as Theorem 6.3 of the 2024 survey (printed p. 52).
- Preordered base graphs with classes of size at most $\log|V|$: Pakusa, Schalthöfer,
  Selman, CSL 2016 Theorem 1 (doi 10.4230/LIPIcs.CSL.2016.19, p. 19:7); TOCL 2018 Theorem
  5.1 (doi 10.1145/3154456, p. 7:8). Schalthöfer's dissertation, Theorem 5.1 (doi
  10.18154/rwth-2020-00549, p. 90), allows classes of size $c\log_2|\mathbf G|$, with
  $\mathbf G$ the CFI graph.
- A vertex of degree at least $|V|/k$, $k$ fixed: PSS TOCL Theorem 6.1 (p. 7:11);
  Schalthöfer Theorem 5.15 (p. 98).
- These are stated for CPT with counting (PSS p. 7:5).

**Why hypercubes fall outside** [derived, A-08 §10.5, audited with A-08].
- $Q_n$ has degree $n=\log_2|V|$, so a vertex of degree $\ge|V|/k$ exists for finitely
  many $n$ only. The large-degree method also activates all $2^{|V|}=2^{2^n}$ subsets of
  $V$, which is not polynomial in $N$.
- A preorder with small classes would have to be in the input. $Q_n$ is vertex-transitive,
  so the only invariant preorder of $V$ is the trivial one, with one class of $2^n$
  vertices. That class is larger than $\log|V|=n$, and larger than $c\log_2|\mathbf G|$
  for each fixed $c$ from some $n$ on (A-08 §10.5 item 2; computed in
  `checks/audit3_A-08_calc.log`).
- For the hypercube itself as input, no CPT program computes a total preorder with classes
  of size $O(n)$ (Pago, arXiv 2401.07147, Corollary 3, p. 33:4); for the CFI graphs this is
  a remark without proof (p. 33:5) [sourced, A-08 §11.1].

**Where the question is posed, and for which presentation** [sourced, A-08 §2, §12].
- Pago, dissertation, doi 10.18154/RWTH-2023-08153: open (p. 113). Two conjectures:
  hardness for CPT (p. 97, quoted in §9) and non-definability by CFI-symmetric algorithms
  (p. 25: "we conjecture that this is the case"). The structures have the edge $e_0e_1$
  (p. 90). Hypercube CFI graphs are suggested "as a candidate for separating CPT from
  Ptime" (p. 28; also p. 22).
- Pago, arXiv 2302.05426 (MFCS 2023, doi 10.4230/LIPIcs.MFCS.2023.73): "we come close to
  showing" non-definability by the class considered (p. 2); Theorem 67 (p. 46). Same
  presentation (p. 8). There "CPT" means choiceless polynomial time with counting (p. 6).
- Pago, arXiv 2401.07147 (CSL 2021): "hard (and maybe even unsolvable) for CPT" (p. 6).
  No CFI graph is defined; the text refers to the construction of Cai, Fürer, Immerman
  (p. 33:5).
- Dawar, Pago, SIGLOG News 11(2) 2024, doi 10.1145/3665453.3665459: "Whether it beats CPT
  as a whole is unknown so far" (printed p. 54). No coding is given for unordered base
  graphs (printed p. 43); the 1992 construction "also works with preorders or no order at
  all" (printed p. 52). The survey's "classical ones" (p. 52) does not choose between E1
  and the 1992 presentation (A-10 §7.3, audited).
- Pago, ESSLLI 2025, lecture 5, slide 25 (no identifier): "It seems plausible that CPT
  cannot distinguish unordered CFI graphs, e.g. over n-dimensional hypercubes"; no
  presentation is fixed for this sentence.
- So three works pose the question without fixing a presentation. That the 1992
  construction is a fourth presentation is the reading of A-08's sixth run, **not
  audited**.
- The idea of hypercubes as a hard example is credited to Wied Pakusa (dissertation,
  p. 29).

**Two preprints of September 2026.** The following sentences are those allowed by the
audit of A-13 (`ledger/2026-12-07-A-13-auditor-1.md`, item 5). A-13 passed that audit with
two major defects. They were corrected in a second run (`ledger/2026-12-07-A-13-scout-2.md`),
which was not audited again: corrections after a pass (state of the record on 8 Dec 2026,
`BOARD.md`).

> Two preprints of 23 and 24 September 2026, with OpenAI as organisational author (doi
> 10.83295/w6f2-js7n and 10.83295/pybe-sguw), claim, respectively, that CPT with counting
> does not capture polynomial time, and that CPT with witnessed symmetric choice is strictly
> more expressive than CPT with counting. They are not refereed and not checked here. The
> repository that holds them states that they were produced by an AI model. Their witness
> structures are three-dimensional grids whose edge states form Heisenberg groups over
> $\mathbb F_3$. They do not treat the CFI query over hypercubes. If the first is correct,
> the hypercube query is not needed to separate CPT with counting from polynomial time.

The repository that holds the two preprints also announces a Lean formalization of the first, which is not checked here.

**What the theorem does and does not mean for the separation question.** Each sentence
carries its status.
- The hypercube query was suggested as a candidate for separating CPT from polynomial time
  (dissertation pp. 22, 28), where, in 2302.05426 (p. 6), CPT means choiceless polynomial
  time with counting. [sourced, A-08 §2.4, A-10 §1.1]
- Without counting, choiceless polynomial time is known not to capture polynomial time:
  the parity of the size of a set is not definable there (dissertation, Theorem 3.2.2,
  p. 49). [recorded in H-06 §6 and in its audit, E4; not read for this note]
- The program uses no counting. A program of BGS's model without Card is also a program of
  the model with Card, so in BGS's form the query is decided, as a promise problem, in the
  presentations covered, also with counting. [proved for the program (Theorems 1, 2); the
  inclusion is elementary (A-07 §1, A-10 §4) and was not checked separately]
- So, in BGS's form of the model, and as a promise problem in the presentations covered,
  the hypercube query is not a witness for separating choiceless polynomial time with
  counting from polynomial time. [derived from the preceding sentence]
- Whether the same holds for the form used in Pago's works (one polynomial bounding steps
  and the total size of the transitive closures of the stages) is not verified. [not
  verified, A-10 §4]
- A deposit of November 2026 names an unreleased result on the same query (§8). Its
  direction and logic are not stated. [sourced, A-08 §2.8(a)]
- Whether the result is known is not settled by the searches of §8. [search, A-08]

---

## 4. The construction

Fix $n\ge3$ and a charge $t$. Here the objects are described as if the edges, vertices and
directions of $Q_n$ were given; §6 shows how the program reads them off the bare graph.

### 4.1 Subcubes and blocks

A **subcube** $C$ is given by its free set $D(C)\subseteq[n]$ and fixed values outside it;
there are $3^n$. Write $d=|D(C)|$, $O(C)=[n]\setminus D(C)$, $k=|O(C)|$. For $i\in D(C)$
the **split** along $i$ is the unordered pair of halves $\{C^0_i,C^1_i\}$.

For $j\in O(C)$ the **block** $E_j(C)=\{\{x,x+e_j\}:x\in C\}$ has $2^d$ parallel edges.
The boundary splits by direction, into at most $n$ blocks:
$$\delta(C)=\bigsqcup_{j\in O(C)}E_j(C).$$
This is the property of $Q_n$ that the scheme uses.
- $E_j(C)=E_j(C+e_j)$: the two halves of a split along $i$ share the block
  $E_i(C^0_i)=E_i(C^1_i)$, which is the cut between them.
- For $j\in O(C)$ and $i\in D(C)$, $E_j(C)=E_j(C^0_i)\sqcup E_j(C^1_i)$: a split of $C$
  splits each of its blocks into two **half blocks**.

There are $n3^{n-1}$ blocks. **[Lean]** (`card_blocks`; A-04 §2.)

**Diagram 1.** $Q_3$, coordinates $x_1x_2x_3$; edges labelled by direction.

```
   face x3 = 1 :    001 ---1--- 101
                     |           |
                     2           2
                     |           |
                    011 ---1--- 111

        direction 3:  f00 = {000,001}   f10 = {100,101}
                      f01 = {010,011}   f11 = {110,111}

   face x3 = 0 :    000 ---1--- 100
                     |           |
                     2           2
                     |           |
                    010 ---1--- 110
```

- $C=\{000,100\}$: $D(C)=\{1\}$, $O(C)=\{2,3\}$, two blocks of dimension 1,
  $E_2(C)=\{\{000,010\},\{100,110\}\}$ and $E_3(C)=\{f_{00},f_{10}\}$.
- The face $B=\{x_3=0\}$: one block $L=E_3(B)=\{f_{00},f_{10},f_{01},f_{11}\}$ of dimension
  2. It is also the block of the top face, and the cut of the split of $Q_3$ along 3.

### 4.2 Two point objects per block

For a block $\beta=E_j(S)$ and a labelling $\ell$ of $\beta$ (one atom $\ell(e)$ per edge):
- $d=0$, $\beta=\{e\}$: $\mathrm{pt}(\ell)=\ell(e)$;
- $d\ge1$: $\mathrm{pt}(\ell)=\{x_i(\ell):i\in D(S)\}$ with
  $x_i(\ell)=\{\{a,b\},\{\bar a,\bar b\}\}$, where $a,b$ are the points of the restrictions
  of $\ell$ to the two half blocks along $i$, and $\bar a,\bar b$ the other points of those
  half blocks.

$x_i(\ell)$ is the **split element** along $i$. The pairs are unordered and the point is
the set of its split elements over all split directions. The definition at dimension $d$
uses that each half block has exactly two points, which is Lemma A at $d-1$: definition
and lemma are one recursion (§5.1). The program never forms a labelling (Proposition C,
§5.5). **[proved]**

**Diagram 2.** The block $L$ of Diagram 1 and its two splits.

```
   split along 1:   half {f00, f01}  |  half {f10, f11}        (cut by x1)
   split along 2:   half {f00, f10}  |  half {f01, f11}        (cut by x2)
   quarters:        {f00}, {f10}, {f01}, {f11}                 (single edges)

   point of {f00, f01} of value c :  { { {f00^a, f01^b}, {f00^(1-a), f01^(1-b)} } },  a+b = c
   point of L of value p          :  { x_1 , x_2 }
        x_1 = { {A, B}, {A', B'} }   A, A' the two points of {f00,f01};
                                     B, B' the two points of {f10,f11}; val(A)+val(B) = p
        x_2 = { {C, D}, {C', D'} }   the same along 2
```

### 4.3 From halves to points: split step and gluing

Given the point 2-sets of all half blocks of $\beta$:
- **Split step.** For each $i\in D(S)$ the two split elements along $i$ are the two perfect
  matchings between the 2-sets $\{a,\bar a\}$ and $\{b,\bar b\}$ of the halves:
  $\{\{a,b\},\{\bar a,\bar b\}\}$ and $\{\{a,\bar b\},\{\bar a,b\}\}$.
- **Gluing.** A point is the set of split elements of one value, one per direction. To
  group them without a labelling, compare $X$ (along $m$) and $Y$ (along $m'\ne m$)
  through the four quarter blocks, by the **quarter set**
  $$\mathrm Q(X,m')=\bigl\{u\cup w:\ \{h,h'\}\in X,\ u\in\mathrm{sp}(h,m'),\ w\in\mathrm{sp}(h',m')\bigr\},$$
  with $\mathrm{sp}(h,m')$ the split element of $h$ along $m'$. $X$ and $Y$ belong to the
  same point iff $\mathrm Q(X,m')=\mathrm Q(Y,m)$ (Lemma G, §5.4).

### 4.4 Entries and the join

A **tuple** of $C$ is a set $\{q_j:j\in O(C)\}$, $q_j$ a point of $E_j(C)$; each $q_j$
names its block through its atoms. The entry $\nu_C$ is a set of tuples.
- **Leaves.** $\nu_{\{v\}}=\tau^t_v$, the neighbourhoods of the gadget vertices at $v$.
- **Join along $i\in D(C)$.** Both halves share the block $L=E_i(C^0_i)$ with the same two
  points (Lemma F). Set
  $$\nu^{(i)}_C=\Bigl\{\{a_j\cdot_ib_j\}_{j\in O(C)}:\ \exists p\ \ \{p\}\cup\{a_j\}_j\in\nu_{C^0_i},\ \{p\}\cup\{b_j\}_j\in\nu_{C^1_i}\Bigr\},$$
  where $a_j\cdot_ib_j$ is the point of $E_j(C)$ whose split element along $i$ contains
  $\{a_j,b_j\}$. The same $p$ on both sides is an **equality test**; then $L$ is dropped.
- $\nu_C=\mathrm{TheUnique}\{\nu^{(i)}_C:i\in D(C)\}$ (all equal, Lemma B).
- **Read-out.** Accept iff $\nu_V\neq\emptyset$. **[proved]** (A-04 §3.2, "Entries".)

### 4.5 Worked example, $n=3$

$N=56$: 24 edge atoms, 32 gadget vertices (four per vertex), 27 subcubes, 27 blocks.

**The two points of a block.** $E_3(C)$, $C=\{000,100\}$, has one split, along 1, into
$\{f_{00}\}$ and $\{f_{10}\}$. Its points are
$$P^{+}=\Bigl\{\bigl\{\{f_{00}^0,f_{10}^0\},\{f_{00}^1,f_{10}^1\}\bigr\}\Bigr\},\qquad P^{-}=\Bigl\{\bigl\{\{f_{00}^0,f_{10}^1\},\{f_{00}^1,f_{10}^0\}\bigr\}\Bigr\}.$$
A flip of $f_{00}$ alone swaps them; a flip of both fixes each. The input does not say
which is "even": the superscripts are for the reader.

**A split and a join.** Split $C$ along 1 into $\{000\}$, $\{100\}$; the shared block is
the edge $h=\{000,100\}$. At a vertex $v$ of $C$, with $g_v$, $f_v$ its edges of directions
2 and 3, the leaf is the set of the four 3-sets $\{h^{b_1},g_v^{b_2},f_v^{b_3}\}$ with
$b_1+b_2+b_3=t(v)$. The join keeps the pairs of neighbourhoods that agree on $h$, drops
$h$, and multiplies the rest: $f_{00}^c\cdot_1f_{10}^{c'}$ is $P^+$ if $c=c'$, else $P^-$.
The result is $\nu_C=\{\{q_2,q_3\}:\mathrm{val}(q_2)+\mathrm{val}(q_3)=t(000)+t(100)\}$,
two tuples.

**The gluing on $L$.** The quarter set of a split element along 1 of value $p$, taken along
2, is the set of the 8 transversals $\{f_{00}^a,f_{10}^b,f_{01}^c,f_{11}^d\}$ with
$a+b+c+d=p$. A split element along 2, taken along 1, gives the same kind of set. So $x_1$
and $x_2$ are glued iff they have the same value.

**Diagram 3.** The last join.

```
   top face    x3 = 1 :  nu = { {p'} },  p' the point of L with val(p') = t(001)+t(101)+t(011)+t(111)
                              |
                 shared block L = E_3(bottom) = E_3(top) = {f00, f10, f01, f11}
                              |
   bottom face x3 = 0 :  nu = { {p} },   p  the point of L with val(p)  = t(000)+t(100)+t(010)+t(110)

   nu_V = { {} }  if p = p'    (total charge even: accept)
   nu_V = {}      if p != p'   (total charge odd: reject)
```

The run takes 31 steps (32 in Pago's convention) and activates 480 or 486 objects (even or
odd), against $20N^2=62720$. **[computed, $n=3..7$]** (A-07 §6; reproduced by the referee's
independent implementation, all 256 charges at $n=3$. The example and the diagrams were
checked by the audit of this note, `checks/audit_A-11_worked_example.log`.)

---

## 5. Proofs

These condense A-04 §3.2 as revised after the referee's first audit. The order of proof has
no cycle: the definition with Lemma A; Lemma F; the quarter facts; Lemma G; Proposition C;
Lemma B; the theorem of the scheme; then A-07. A-04 §3.2 cites A-07 only in remarks.
**[proved]** for every item of this section except §5.7.

For proofs only: $\mathrm{par}(\ell)$ is the number of edges with $\ell(e)=e^1$, mod 2;
$\mathrm{val}(\mathrm{pt}(\ell))=\mathrm{val}(x_i(\ell))=\mathrm{par}(\ell)$, well defined by
(A1), (A3). The **support** of an object is the set of edges with an atom in its
transitive closure. For subcubes $T\subseteq S$ and $j\notin D(S)$, $T\mapsto E_j(T)$ is
injective: each edge of $E_j(S)$ has exactly one end in $S$.

### 5.1 Lemma A, with the definition as one recursion

For $d=0,1,2,\dots$: define $\mathrm{pt}$ for the blocks of dimension $d$ (using A($d-1$),
(A1)), then prove A($d$) (using the definition at dimensions $\le d$ and A($d-1$)).

**Lemma A.** Let $\beta=E_j(S)$ have dimension $d$.
- (A1) $\mathrm{pt}(\ell)=\mathrm{pt}(\ell')$ iff $\mathrm{par}(\ell)=\mathrm{par}(\ell')$.
  So $\beta$ has exactly two points; for $d\ge1$ they have no common element.
- (A2) Every point has support $\beta$; for $d\ge1$ it is a nonempty set.
- (A3) For $d\ge1$: $x_i(\ell)=x_i(\ell')$ iff the parities agree; each pair of $x_i(\ell)$
  has one point of each half block along $i$; and $x_i(\ell)\ne x_{i'}(\ell')$ for $i\ne i'$.
- (A4) $\rho_F\,\mathrm{pt}(\ell)=\mathrm{pt}(\ell+F)$ and $\rho_Fx_i(\ell)=x_i(\ell+F)$; a
  lifted cube automorphism maps the points of $(S,j)$ to those of $(\pi S,\pi j)$.

**[proved]** for all clauses. **[Lean]** only for: (A1) "equal iff parity" and "exactly two
points" (`pt_eq_pt_iff`, `card_points`); the support of a point (`pointSupport_ptAux`);
(A4) (`map_flipAtom_ptAux`, `map_cubeAut_ptAux`). Not stated in Lean: "no common element"
in (A1), and (A3). These were added to Lemma A in the revision after the referee's first
audit, after the Lean statement review.

*Proof, step $d\ge1$.* Fix $i$; let $\{a_0,a_1\}$ and $\{b_0,b_1\}$ be the points of the
two half blocks, indexed by value.
1. The four are pairwise distinct: $a_0\ne a_1$, $b_0\ne b_1$ by (A1) at $d-1$; $a_r\ne b_s$
   since their supports are the disjoint nonempty half blocks (A2).
2. $x_i(\ell)=M^i_{\mathrm{par}(\ell)}$ with $M^i_\sigma=\{\{a_r,b_{r+\sigma}\}:r\in\mathbb Z_2\}$:
   changing both half parities exchanges the two pairs.
3. $M^i_0\ne M^i_1$, by item 1. This gives the first two clauses of (A3).
4. *Different directions.* If $x_i(\ell)=x_{i'}(\ell')$, $i\ne i'$, a pair with
   $a\in\mathrm{Pt}(S^0_i)$ would give $\mathrm{supp}(a)=E_j(S^0_i)$ equal to a half block
   along $i'$, so $S^0_i\in\{S^0_{i'},S^1_{i'}\}$ by injectivity. False, since
   $i'\in D(S^0_i)$.
5. (A1): equal parities give equal $x_i$ for all $i$ (item 2). Unequal parities give sets
   of split elements with no common element (items 3, 4). Both points are nonempty, since
   $D(S)\ne\emptyset$, so they differ; labellings of both parities exist, so there are
   exactly two points. (A2): the support of $x_i$ is $\beta^0_i\cup\beta^1_i=\beta$.
6. (A4): $\rho_F$ commutes with set formation and maps each half-block 2-set to itself, so
   "the other point" is preserved; $x_i$ is symmetric in the halves, so the cube
   automorphisms act the same way. $\square$

### 5.2 Lemma F (the face does not matter)

For $S'=S+e_j$: $E_j(S')=E_j(S)$, and $\mathrm{pt}_{S',j}(\ell)=\mathrm{pt}_{S,j}(\ell)$,
with the same split elements. *Proof.* $D(S')=D(S)$ and $S'^c_i=S^c_i+e_j$, so the half
blocks coincide; induction on $d$. $\square$ So points depend on the block (a set of edges)
alone; write $\mathrm{Pt}(\beta)$, $\mathrm{Sp}(\beta,i)$,
$\mathrm{Sp}(\beta)=\bigcup_i\mathrm{Sp}(\beta,i)$. Lemma F lets the two halves of a split
use the same $p$ in the join. **[proved]**

### 5.3 Quarter facts

Let $d\ge2$, $m\ne m'$ in $D(S)$, and $S^{cc'}=\{x\in S:x_m=c,x_{m'}=c'\}$, with quarter
blocks $\beta^{cc'}=E_j(S^{cc'})$ of dimension $d-2$.
- (Q) $(S^c_m)^{c'}_{m'}=S^{cc'}=(S^{c'}_{m'})^c_m$: both orders of splitting reach the same
  four blocks with the same points.
- (Q') The four quarter blocks are disjoint and nonempty. The two points of one quarter
  block are distinct by (A1), points of different quarter blocks by (A2); so the eight
  points are distinct, and each determines its quarter block.
- (sp) A point $h$ of a half block $\beta^c_m$ has exactly one element in
  $\mathrm{Sp}(\beta^c_m,m')$ (A3); call it $\mathrm{sp}(h,m')$.

### 5.4 Lemma G (quarter-set gluing)

Let $T_\sigma$ be the set of 4-sets $\{q_{00},q_{01},q_{10},q_{11}\}$ with
$q_{cc'}\in\mathrm{Pt}(\beta^{cc'})$ and $\sum\mathrm{val}(q_{cc'})=\sigma$. For
$X\in\mathrm{Sp}(\beta)$ let $\mathrm{dir}(X)$ be the $i$ with $X\in\mathrm{Sp}(\beta,i)$;
it is unique by (A3).

**Lemma G.** Let $\beta$ have dimension $d$.
- (G1) $d\ge2$, $X\in\mathrm{Sp}(\beta,m)$, $m'\ne m$: $\mathrm Q(X,m')=T_{\mathrm{val}(X)}$;
  its elements are 4-sets, and $|T_0|=|T_1|=8$.
- (G2) $d\ge2$, $X\in\mathrm{Sp}(\beta,m)$, $Y\in\mathrm{Sp}(\beta,m')$, $m\ne m'$:
  $\mathrm Q(X,m')=\mathrm Q(Y,m)$ iff $\mathrm{val}(X)=\mathrm{val}(Y)$.
- (G3) $d\ge1$: let $X\approx Y$ iff $X=Y$, or $\mathrm{dir}(X)\ne\mathrm{dir}(Y)$ and
  $\mathrm Q(X,\mathrm{dir}(Y))=\mathrm Q(Y,\mathrm{dir}(X))$. Then $X\approx Y$ iff they
  have the same value. So $\mathrm{Cls}(\beta,X)=\{Y\in\mathrm{Sp}(\beta):Y\approx X\}$ is
  the point of value $\mathrm{val}(X)$, and $\mathrm{Pt}(\beta)=\{\mathrm{Cls}(\beta,X)\}$.

Nothing else is assumed: any $n\ge d+1$, any block, any charge. For $d=2$ the quarter
points are atoms; for $d\ge3$ they are sets; one proof covers both. **[proved]** Not in Lean.

*Proof.*
- *Two descriptions.* (i) For $h\in\mathrm{Pt}(\beta^c_m)$, $\mathrm{sp}(h,m')=M^{m'}_{\mathrm{val}(h)}$:
  the two pairs $\{q_0,q_1\}$, $q_{c'}\in\mathrm{Pt}(\beta^{cc'})$, with values adding to
  $\mathrm{val}(h)$ (items 2, 3 of Lemma A at $d-1$, and (Q)). (ii) Likewise $X=M^m_\sigma$:
  the two pairs $\{h,h'\}$ with $h\in\mathrm{Pt}(\beta^0_m)$, $h'\in\mathrm{Pt}(\beta^1_m)$
  and values adding to $\sigma=\mathrm{val}(X)$.
- *(G1) $\subseteq$.* For $\{h,h'\}\in X$, with $h\in\mathrm{Pt}(\beta^0_m)$ and
  $h'\in\mathrm{Pt}(\beta^1_m)$ ((A3), second clause), $u\in\mathrm{sp}(h,m')$ and
  $w\in\mathrm{sp}(h',m')$: $u\cup w=\{q_{00},q_{01},q_{10},q_{11}\}$ has value
  $\mathrm{val}(h)+\mathrm{val}(h')=\sigma$, and is a 4-set by (Q').
- *(G1) $\supseteq$.* Given a 4-set in $T_\sigma$, let $r=\mathrm{val}(q_{00})+\mathrm{val}(q_{01})$.
  Take $h\in\mathrm{Pt}(\beta^0_m)$ of value $r$ and $h'\in\mathrm{Pt}(\beta^1_m)$ of value
  $\sigma+r$. Then $\{h,h'\}\in X$ by (ii), and $\{q_{00},q_{01}\}\in\mathrm{sp}(h,m')$,
  $\{q_{10},q_{11}\}\in\mathrm{sp}(h',m')$ by (i).
- *(G1) count.* By (Q') a 4-set fixes each $q_{cc'}$; three are free and the fourth is
  determined: $|T_\sigma|=8$. $T_0\cap T_1=\emptyset$, since the value is a function of the
  4-set.
- *(G2).* By (G1) for $X$, and for $Y$ with $m,m'$ exchanged, both quarter sets are sets
  $T_\sigma$ over the same four blocks with the same points (Q). They are equal iff the
  values are, since $T_0,T_1$ are nonempty and disjoint.
- *(G3).* Same object: both sides hold. Same direction, different objects: the two elements
  of $\mathrm{Sp}(\beta,\mathrm{dir}(X))$ have different values (A3). Different directions:
  (G2). The point of value $\sigma$ is the set of the split elements of value $\sigma$, one
  per direction (A3). $\square$

### 5.5 Proposition C (the choiceless construction)

A-04 now presents Proposition C as one recursion with its definition, with three clauses
(C1)–(C3) (the referee's N5, resolved in A-04). For $d=0,1,2,\dots$ define a 2-set
$\mathrm P(\beta)$ for the blocks of dimension $d$, from the atoms alone, using the
proposition at $d-1$:
- $\mathrm P(\{e\})=\{e^0,e^1\}$;
- $d\ge1$: $\mathrm{SE}(\beta,i)$ is the set of the two perfect matchings between
  $\mathrm P(\beta^0_i)$ and $\mathrm P(\beta^1_i)$ (the bar needs these to be 2-sets: C at
  $d-1$), labelled with direction $i$; $\mathrm{sp}$, $\mathrm Q$, $\mathrm{Cls}$ are formed
  as above over $\mathrm{SE}(\beta)=\bigcup_i\mathrm{SE}(\beta,i)$ ($\mathrm{sp}$ needs unique
  labels at $d-1$); and $\mathrm P(\beta)=\{\mathrm{Cls}(\beta,X):X\in\mathrm{SE}(\beta)\}$.

**Proposition C.** For every block of dimension $d\ge1$: (C1)
$\mathrm{SE}(\beta,i)=\mathrm{Sp}(\beta,i)$; (C2) the labels are well defined: an element
lies in $\mathrm{Sp}(\beta,i)$ for one pair $(\beta,i)$ only. For every block: (C3)
$\mathrm P(\beta)=\mathrm{Pt}(\beta)$. The construction uses no labelling, no order of the
halves, no order of the directions and no anchor direction. It is what the program
computes at modes M13a and M13b. **[proved]** Not in Lean.

*Proof.* Induction on $d$; $d=0$: $\mathrm P(\beta)=\{e^0,e^1\}=\mathrm{Pt}(\beta)$. Step: by
(C3) at $d-1$, $\mathrm P(\beta^c_i)=\mathrm{Pt}(\beta^c_i)$, so
$\mathrm{SE}(\beta,i)=\{M^i_0,M^i_1\}=\mathrm{Sp}(\beta,i)$ by items 2, 3 of Lemma A: (C1).
An element's support is $\beta$ (item 6 of A-04's proof, (A2) here) and the supports of the
elements of its pairs are $\beta^0_i,\beta^1_i$, which determine $i$ (item 4): (C2). For
$d=1$, $\mathrm{Cls}(\beta,X)=\{X\}$, the point. For $d\ge2$, by (C1), (C2) at $d-1$ the
labels inside a half-block point are those of $\mathrm{Sp}$, so $\mathrm{sp}$ is that of
(sp), and (G3) gives (C3). $\square$

### 5.6 Lemma B and the theorem of the scheme

**Lemma B.** For every subcube $C$ and every $i\in D(C)$:
$$\nu^{(i)}_C=\nu_C=\Bigl\{\{q_j\}_{j\in O(C)}:\ \sum_j\mathrm{val}(q_j)=\sum_{v\in C}t(v)\Bigr\}.$$
So $|\nu_C|=2^{k-1}$ for $k\ge1$; $\nu_V=\{\emptyset\}$ if $\sum_Vt=0$, else $\nu_V=\emptyset$.
**[proved] [Lean]** (`entryAux_eq_tuplesOfValue`, `splitEntry_eq_tuplesOfValue`,
`card_entry`, `entry_top`.)

*Proof.* Induction on $d$; $d=0$ is the definition of the gadget.
- *Inclusion.* With $p\in\mathrm{Pt}(L)$ the same on both sides (Lemma F),
  $\mathrm{val}(p)+\sum_j\mathrm{val}(a_j)=\sum_{C^0}t$ and
  $\mathrm{val}(p)+\sum_j\mathrm{val}(b_j)=\sum_{C^1}t$. Since
  $\mathrm{val}(a_j\cdot_ib_j)=\mathrm{val}(a_j)+\mathrm{val}(b_j)$, adding cancels $p$.
- *Converse, $k\ge1$.* Pick any $a_j$, let $b_j$ satisfy $a_j\cdot_ib_j=q_j$, and choose $p$
  with $\mathrm{val}(p)=\sum_{C^0}t+\sum_j\mathrm{val}(a_j)$; both tuples lie in their entries.
- *$C=V$.* $\nu_{C^0}=\{\{p_0\}\}$, $\nu_{C^1}=\{\{p_1\}\}$, and the join is $\{\emptyset\}$ iff
  $p_0=p_1$ iff $\sum_Vt=0$.
- The right-hand side does not depend on $i$, so TheUnique applies to a singleton; nor on
  the reference labelling, which the construction never uses. $\square$

**Theorem of the scheme (a promise statement).** For $n\ge3$, on CFI graphs
$\mathfrak G^t$ over $Q_n$ in the convention E1, $\nu_V\neq\emptyset$ iff $\sum_vt(v)=0$.
**[proved] [Lean]** (`accepts_iff`, for every $n$ and every charge, with the objects built
from coordinates and labellings.)

### 5.7 Why a labelling of the cut would not do

**Proposition 3.1.** For a $d$-subcube, $d\ge2$, every labelling of the cut of a split has
orbit at least $2^{2^{d-1}-1}$ under $\mathrm{Aut}(\mathfrak G^t)$. **[derived]**; confirmed
by the first audit of A-04 and checked by reading by the referee; not ruled (A-04 §3.1).
*Proof.* The 4-cycles $x,x+e_i,x+e_i+e_m,x+e_m$ lie in $\ker\partial$ and generate the even
subsets of the cut. $\square$ So labelling the cut, as PSS do through a gadget vertex for
one-vertex splits, is polynomial only for $d\le\log_2n+O(1)$. Hence the unlabelled
boundary and the equality join.

**Diagram 4.** Order of proof (from the referee's second audit, item 2).

```
  A-04:  block facts --> definition + Lemma A (one recursion) --> Lemma F
                                     |
                                     v
                     (Q), (Q'), (sp) --> Lemma G --> Proposition C
                                     |
                                     v
                   entries --> Lemma B --> theorem of the scheme
  A-07:  Lemmas 1-5 --> Lemma 6 --> Fact S --> Lemma 8 inside the induction of Lemma 7
                                                   |
                         bounds (A-07 5.1, 5.2) --> Theorem 2 (E1)
  A-10:  Lemmas L1, L2, L4 (translation) ---------> Theorem 1 (Pago)
```

---

## 6. Choicelessness: reading the structure off the bare graph

Input $(U,R)$ of E1, $n\ge3$; $N(x)$ is the neighbourhood. No choice and no counting
below. P1–P3 and P7 are first-order; P4–P6 are iterations. **[proved]** (A-07 §3,
Lemmas 1–6.) The formulas are in Appendix A.
- **(P1) Edge atoms.** $\mathrm{EA}=\{x:\mathrm{Four}(x)\wedge\exists y\ne z\in N(x)\ N(y)\cap N(z)=\{x\}\}$,
  where Four says "four distinct neighbours" (existential, not a count). *Lemma 1.* An edge
  atom has degree $2^{n-1}\ge4$, and a neighbour at each end meet only in it. A gadget
  vertex has degree $n$: Four fails at $n=3$; for $n\ge4$ any two of its neighbours have
  $2^{n-3}\ge2$ common neighbours.
- **(P2) Pairs.** $M(x)=\bigcup\{N(g):g\in N(x)\}\setminus\{x\}$; pairs are the $\{x,y\}$ of
  edge atoms with $M(x)=M(y)$. *Lemma 2.* $M(e^b)$ is the set of both atoms of every edge
  adjacent to $e$ (a third edge adjusts the parity, $n\ge3$). If $M(e^b)=M(f^c)$, $e\ne f$,
  the adjacent edges coincide; if $f$ meets $e$ this puts $f$ among its own adjacent edges;
  otherwise the $n-1\ge2$ other edges at an end $u$ of $e$ all meet $f$, a triangle.
- **(P3) Gadgets, base vertices.** The star of a gadget vertex is the set of pairs of its
  neighbours; stars represent the vertices of $Q_n$ (*Lemma 3*); $\tau(w)$ collects the
  neighbourhoods with star $w$, the leaf $\tau^t_v$.
- **(P4) Directions.** Two pairs are opposite in a 4-cycle iff their ends are disjoint and
  adjacent; close by squaring. *Lemma 4*: the classes are the $n$ directions, reached after
  exactly $\lceil\log_2(n-1)\rceil$ squarings.
- **(P5)–(P6)** Subsets of directions ($n$ steps); reachability from a vertex inside a set
  of directions ($\le n$ steps): all $3^n$ subcubes and their free sets (*Lemma 5*).
- **(P7)** Blocks $\mathrm{blk}(C,D)$ and halves (*Lemma 6*, eight items).

**Why every object is invariant.** Each stored family is defined by a formula or an
iteration without parameters, and each stored function commutes with the automorphisms of
the input. In BGS this is a property of the model: an automorphism of the input maps the
run to itself, so the set of active objects is closed under automorphisms (the referee:
"needs no extra proof", first A-12 audit, Evidence 2). Single objects are not fixed: a flip
with odd intersection with a block swaps its two points; a tuple of $\nu_C$ has flip orbit
$2^k$. Their orbits stay inside families of polynomial size: the orbit of $\nu_C$ is that
of $C$, $\binom nd2^{n-d}$ subcubes; there are $2n3^{n-1}$ points. For $n\ge3$, that every
automorphism of the bare input maps atoms to atoms, that its restriction to the atoms is
$\rho_F\hat\pi$ with $\partial F=t+\pi t$, and that the whole table is invariant under all
of them, is **[Lean]** (§10.3). At $n=3$ a brute-force count gives $|\mathrm{Aut}|=1536$ for
both parities (referee, computed).

**Pago's convention.** The edges $e_0e_1$ are the edges between two edge atoms, and P1
still defines the edge atoms (A-10 L1), so $\varphi$ of §2 recovers E1 on the same universe
(L2); conversely E1 plus the pairs of P2 is Pago's graph (L3). The two structures define
each other by first-order formulas without parameters, with the same automorphism group.
**[proved]** (A-10 §3.)

---

## 7. The program in outline

The text is in Appendix A, copied from A-07 §4. One rule: a conditional on the nullary
function `mode`, whose values are the von Neumann ordinals $0,\dots,14$, M1 $=0=\emptyset$,
so the run starts in M1 from the empty state. Every conditional is closed by `endif` and
every do-forall by `enddo`; every `mode :=` has an explicit scope (added after the
referee's D6; no update rule, guard or range changed, checked mechanically by the referee's
second audit).

| Modes | What is stored | Steps |
| --- | --- | --- |
| M1–M6 | edge atoms (P1); pairs, gadget vertices (P2); stars, $\tau$ (P3); $\mathrm{cl}_0$ (P4) | 6 |
| M7 | squaring of cl until stable; the $n$ directions | $\lceil\log_2(n-1)\rceil+1$ |
| M8 | subsets of directions (P5) | $n+1$ |
| M9 | reachability; the $3^n$ subcubes (P6) | $n+1$ |
| M10–M12 | free sets; blocks; direction, extent, half blocks of each block (P7) | 3 |
| M13a/M13b | round $r$: blocks of dimension $r-1$ get their split elements (M13a), then their two points by $\mathrm{Cls}$ (M13b); final test | $2n+1$ |
| M14 | round $k$: subcubes of dimension $k-1$ get their entry by the join, TheUnique over splits; then Output, Halt | $n+2$ |

Total $T=5n+\lceil\log_2(n-1)\rceil+15\le N$ for $n\ge3$.

**Proof structure** (A-07 §4). Lemmas 7 and 8 are one induction on the step number: if
steps $1,\dots,i-1$ were consistent and wrote the values of a schedule, step $i$ is the
scheduled action and is consistent. At M13b Lemma 8 cites Lemma G and Proposition C. Fact S
(a point or split element determines its block and direction) gives consistency. Every
TheUnique whose value is used is on a proved singleton; one discarded subterm of Cls
evaluates TheUnique of $\emptyset$. **[proved]**

**Active objects** (A-07 §5.2). The critical objects are all values and location arguments
ever stored where the value is not $\emptyset$; over the whole run the active objects are
of 17 kinds:
1. atoms: $N$;
2. constants and modes, the ordinals $0,\dots,14$ ($0,1$ are also false, true): 15;
3. the stored sets EA, GV, P, Vb, Dirs, SC, BL: $O(1)$;
4. pairs: $n2^{n-1}$;
5. stars: $2^n$;
6. neighbourhoods $N(g)$, the leaf tuples: $2^{2n-1}$;
7. gadget sets $\tau$: $2^n$;
8. values of cl over the run: at most $n2^{n-1}(\lceil\log_2(n-1)\rceil+1)$;
9. values of PD over the run: $n+1$;
10. subsets of directions: $2^n$;
11. values of R4 (balls of radius $\le n$ in subcubes): at most $(n+1)4^n$;
12. subcubes: $3^n$;
13. blocks: $n3^{n-1}$;
14. half-block 2-sets hv: at most $n\cdot n3^{n-1}$;
15. per block of dimension $d\ge1$: se, $2d$ split elements, $4d$ pairs of points, 2 points,
    pts: $6d+4$;
16. entries: $3^n$;
17. non-leaf tuples: $\tfrac12(5^n-4^n-1)$ (the empty tuple of the even top entry is $0$,
    already counted).

Each row is at most $n^25^n$ for $n\ge3$, the per-block row at most $4n^23^n$; the total is
at most $20n^25^n\le20N^2$ ($22500\le62720$ at $n=3$; for $n\ge4$ by $4n^2\le3.2^n$ and
$N^2\ge16^n/4$). **[proved]** Work inside a step is not part of either theorem; naively it
is $\Theta(N^3\log N)$ microsteps (**[derived]**, A-07 §5.3), and BGS §5.2 Theorem 1(2)
gives polynomiality in general.

**$\Pi_{\mathrm{lit}}$** (A-10 §3.5): one added first mode storing the edge atoms, the mode
constants shifted by one, and $N(x)$ replaced by
$\{y:R'(x,y)\wedge\neg(x\in\mathrm{EA0}\wedge y\in\mathrm{EA0})\}$. One more step, at most one
more active object. **[proved]**

---

## 8. Relation to known work

Sources were read by the repository's scouts and auditors at the places named (A-08 §5,
§10, §11.2). The comparisons are **[derived]**. The version of A-08 that passed its fourth
audit named AGGP 2014 as the nearest source and listed the five differences below. Its
sixth run, **not audited**, added the reading of PSS as a union over caterpillar
bracketings, the near devices in items 4 and 5, and the paragraph on reading the scheme off
a published theorem.

**Block points and the split step: the hyperterms of Abu Zaid, Grädel, Grohe, Pakusa
2014** (MFCS 2014, doi 10.1007/978-3-662-44522-8_5; pp. 1–12 of an authors' copy, full
text). Definition 8: $Q\oplus R=\{\langle Q^{+z_1},R^{+z_2}\rangle:z_1+z_2=0\}$ with shifted
forms; Lemma 10: behaviour under shifts.
- Over $\mathbb Z_2$, $Q\oplus R$ and $(Q\oplus R)^{+1}$ are the two perfect matchings
  between $\{Q,Q^{+1}\}$ and $\{R,R^{+1}\}$: the split step, with ordered pairs. Values
  add. Neither construction is told by the input which object is which.
- With one split direction fixed per subcube, a block point is a hyperterm for
  $\sum_{e\in\beta}x_e$ bracketed by the halving tree, with unordered pairs (confirmed by
  the fourth audit of A-08).
- AGGP 2014 is the **nearest published source found** for the block points and the split
  step. Pakusa's dissertation (RWTH 2015, no DOI found), §5.2, is its thesis version.

**The union over decompositions: Pakusa, Schalthöfer, Selman.** CSL 2016 Definition 4
(p. 19:8): $\mu_M=\{\mu_{N,w}:N\uplus\{w\}=M\}$, over all one-vertex decompositions; p.
19:11: $\mu_M$ "can be computed by simultaneously using all these decompositions". The same
in TOCL 2018 (Def. 5.4, 6.4, p. 7:12) and Schalthöfer (Def. 5.11, 5.18, p. 99). Over
$\mathbb Z_2$ it is a union over one-vertex (caterpillar) bracketings, with the two objects
named by the input ($\tau_w$ against $\tilde\tau_w$). PSS §6 has the entry as the set of
all combinations of the right parity.

**Exactly what differs.**
1. *Unordered pairs.* AGGP pair in order, fixed by a preorder; here the halves lie over
   disjoint atoms and the pairs are unordered.
2. *All halving bracketings at once.* AGGP fix one bracketing; PSS unite one-vertex splits
   with input-named objects; here the union is over all halving splits of a subcube by
   direction, with objects not named by the input. One split per subcube, chosen, has orbit
   $n!$ under $\mathrm{Sym}_n$ (fourth audit of A-08, `checks/audit4_A-08_orbit_check.py`).
3. *The gluing* (Lemma G). AGGP compare nothing across bracketings; PSS need none.
4. *The table over subcubes*, closed under $\mathrm{Aut}(Q_n)$. Nearest device seen: AGGP's
   ordered family of sets of colour classes (Def. 4, p. 6), processed in order, not closed
   under automorphisms, no entry from two smaller ones.
5. *The equality join*, projecting the shared point out. Nearest device seen: AGGP's union
   of equation systems (Def. 5(ii), p. 11), with no projection.

**Searches.** For the union over all halving splits by direction, the gluing, the table
over subcubes and the equality join: **no source found after a search under:**
subcube(s), sub-cube, "dynamic programming" with choiceless, torsor, decompositions with
choiceless or Cai-Fürer-Immerman, "union over all" splits, halving. Places: arXiv
metadata, web search, the full text of 41 local PDFs (among them 2107.03778v1), Zenodo,
OpenAlex (metadata and full text), DataCite; the full text of PSS TOCL 2018 and of the
dissertations of Schalthöfer and Pakusa under subcube, cube, dynamic programming, all
decompositions, "for some (all)", union over, torsor, halv, parallel edges, decomposition;
and the full text of AGGP 2014 (A-08 §4 (s3), §11.2). For a CPT algorithm for this query
over unordered hypercubes, in any presentation: no source found after a search under
"choiceless polynomial time" with hypercube(s), Cai-Fürer-Immerman with hypercube, CFI with
hypercube(s), "CFI query" with choiceless, in the same places (A-08 §4 (s1)). A search is
not a proof of absence.

**Reading the scheme off a published theorem.** No route was found: the AGGP and PSS
theorems need a preorder in the input, and the natural candidates (an order of the edges, a
preorder of directions or subcubes, one bracketing per subcube) have orbits not polynomial
in $N$. This covers the natural routes only. [derived in the fourth audit of A-08; restated
in its sixth run, not audited]

**Further items** [sourced, A-08 §2.9, §5]. Lichter, Schweitzer (arXiv 2205.14003v3,
Corollary 64): CPT with witnessed symmetric choice defines the CFI query over base graphs
with CPT-distinguishable orbits. That $\{Q_n\}$ has them is **[derived]** (A-08 §2.9). Not
checked there: the hypotheses of their Lemma 63 for uncoloured hypercube CFI graphs, and the
change of presentation. This concerns a stronger logic. Pago's withdrawn 2107.03778v1: §2,
Push 3.

**The September 2026 preprints and the scheme.** The sentence allowed by the audit of A-13
(item 5; A-13 was corrected after that audit and not audited again; state on 8 Dec 2026):

> With box regions, the scheme does not run on the witness structures of these preprints.
> There a face translation shifts the value of a boundary block by a term that depends on
> the face coordinates at the block's rim. So any object that determines a block's value
> has an orbit of at least $3^{r+1}$, with $r$ the number of rim faces, and for boxes $r$
> reaches the side $L$ of the grid (A-13, Lemma R). The bound is asymptotic. Whether
> another family of regions keeps every rim at $O(\log N)$ is not decided here; if the first
> preprint is correct, none does. The two texts do not conflict: they concern different
> queries on different structures, and the preprints state nothing about the CFI query over
> hypercubes.

**An unreleased result named in a 2026 deposit.** M. Liston, "Choiceless polynomial time
on graphs of maximum degree three: finite-field linear algebra versus canonical towers",
Zenodo, November 2026, doi 10.5281/zenodo.24048226 (pp. 1, 12, 30, 31, 33 full text, and
the text files of its archive; A-08 §2.8(a)) [sourced]. Page 33 and its README refer to "a
different result of the program (the CFI query over hypercubes)"; a check script cites a
"Hypercube referee, Section 8.2" report and checks small graphs over $Q_m$, $m\le3$. The
result, its direction, logic and status are not released; a later search found nothing
more (A-13 §6, a search). The deposit states that its proofs were produced by automated
systems and not refereed by a person (p. 1).

---

## 9. Why the lower bounds of Pago 2023 do not apply

**Status.** `notes/h/H-06-def19-on-the-program.md`, audited once with verdict pass
(`ledger/2026-12-07-H-06-auditor-1.md`; minor defects m1–m5 corrected in a second run).
**[audited]**: Lemmas 1–4, Theorem H6, the Corollary and the verdict on Def. 19; the audit
says they may be ruled proved; no ruling seen. Lemma 5 and the table of H-06 §6, written in
the second run, are **[derived]**, not audited. Sources [sourced, checked against the TeX by
the H-06 auditor]: Pago 2023 (arXiv 2302.05426v1) §3.2; §4 with Def. 17 and Def. 19; Thm 21
and Lemmas 22–28 with proofs; Thm 29 (statement only; its proof and Lemmas 62–64 were not
read); Def. 30; Thm 31 with proof (p. 22); Lemma 65 (stated p. 45, proved p. 46); Thm 67;
MFCS p. 73:8; dissertation Def. 8.2.2, 8.2.4, pp. 146–149.

**The hypothesis and its reading.** Theorems 1, 31 and 67 assume a CFI-symmetric program:
by Def. 19 it activates a CFI-symmetric set $\mu$ "(and this set $\mu$ is necessary for
deciding the CFI-query)". The texts decide the reading: $\mu$ must have the large support
of Thm 29 (MFCS p. 73:8; arXiv p. 15; thesis p. 148; the proofs of Thm 31, p. 22, and thesis
Thm 8.5.2, p. 158). Over hypercubes that is $\Omega(2^n/n^{1.5})$.

**What holds for the program.** **[audited]** unless marked.
- The CFI-symmetric activated sets are exactly $\emptyset$, the edge atoms, the gadget sets
  $\tau_v$, the entries of 1-subcubes, the points of blocks of dimension at most 1, and the
  split elements of blocks of dimension 1 and 2. Their supports are at most $3n-2$.
- So the program is not CFI-symmetric in the sense of Def. 19, and the premises of Theorems
  1, 31 and 67 fail. Those theorems say nothing about it.
- The mechanism: for even $d\ge2$ a point is the set of $d$ split elements that move
  together, so condition (1) of Def. 17 fails at the point, and every larger object
  contains such points (A-04 §4, check 7; H-06 §3).
- Thm 29's conclusion holds: for $n\ge4$ the points of $(n-2)$-dimensional blocks have
  $\mathrm{Aut}$-support between $2^{n-2}$ and $2^{n-2}+n$. **[derived]** (H-06 Lemma 5),
  computed $n=4..6$.
- No theorem of Pago 2023 or of the dissertation has hypotheses that the program meets and
  a conclusion that it contradicts (audit E4; H-06 §6). Theorem 2 and Theorem 68 of the
  paper concern circuits of orbit exactly 1; the paper knows no implication to them from
  the conclusions of Theorems 1, 31, 67.
- Computed exactly for every active object, $n=3..7$ (H-06 script); reproduced by the
  auditor's own code for $n=3..6$, and by brute force at $n=3$ (all objects) and at $n=4$
  (2044 of 2249 and 2052 of 2257 objects).

**The two conjectures of the dissertation.**
- **The conjecture of p. 97** [sourced, A-08 §2.4]: "We will get back to hypercube
  CFI-structures in Chapter 7 and in more detail in Chapter 9; based on our results, we
  conjecture that the CFI-query on the structures $(H^S_n)_{n\in\mathbb N}$ is a
  particularly hard problem for CPT." It is a conjecture of hardness, not of
  non-definability (A-08 §2.4, confirmed by the second A-08 audit). The theorem **bears
  on** it: in BGS's form of the model, as a promise result, the query is decided without
  counting, with polynomial bounds on steps and active objects. The transfer to the
  dissertation's form of CPT is not verified. The theorem says nothing about measures of
  hardness other than these bounds, and nothing about structures outside the promise.
- **The conjecture of p. 25**, that no CFI-symmetric algorithm decides the query over
  hypercubes: not touched. The program is not CFI-symmetric in the reading the texts fix,
  so it neither supports nor refutes it. Under the causal reading that the texts reject,
  the program would refute it through $\tau_v$; no proved statement turns on that reading.
  **[audited]** (H-06 §4; its audit, E2.)

**Scope.** The verdict is for $\Pi_{\mathrm{lit}}$ as a BGS PTime program with BGS's active
objects; a translation to Pago's form is not shown to add no CFI-symmetric set of large
support (H-06 §4, audit m4).

**Two remarks on A-04, from H-06 §7.** Condition (2) of Def. 17 fails for entries already
at dimension 2 (a sharpening; A-04 §4 now says $2\le\dim C\le n-1$). The stored set GV,
read as a set of neighbourhoods, has flip orbit $2^{2^n-1}>N$; A-04 §3.2 now restricts its
super-symmetry sentence to the objects of the scheme.

---

## 10. Evidence and its limits

### 10.1 The audit record

The record is the list in the headers and change logs of `notes/a/A-04-hypercube-dp.md` and
`notes/a/A-07-choiceless-program.md`, which names each defect with the audit that found it.
It is reproduced here. What the ruling asserts is only this: **every defect found is
closed, and the last audit found nothing used without a written proof**
(`ledger/2026-12-07-A-07-chair-3.md`, second correction, 23:35). The ruling gives no count,
and neither does this note.

*Verdicts.*
- A-04 audits 1 and 2: pass, with defects.
- A-07 audit 1: fail, on the work bound; A-07 audits 2 and 3: pass, with defects.
- The blind referee A-12 (`ledger/2026-12-07-A-12-auditor-1.md`): pass, minor revision.
- Its second audit, of the revision (`-auditor-2.md`): pass, accept.
- Its third audit, of the editorial run for N1–N6 (`-auditor-3.md`): fail, on the statement
  of the audit record only (E1), now corrected in the headers of A-04 and A-07 and by the
  chair; N1–N6 are closed.
- Rulings: proved (`-chair-1.md`); suspended for the missing written proof of the gluing
  lemma (`-chair-2.md`); proved (`-chair-3.md`), with corrections of its record at 23:20 and
  23:35.

*Defects found and closed, with the audit that found each* (from the headers of A-04 and
A-07).
- Inside the proof of the theorem, or in the program:
  - the first preprocessing defined pairs through gadgets and gadgets through pairs
    (circular), and compared degrees, which is not first-order without counting (A-04
    audit 1, D3; A-04 audit 2, D2, D3);
  - the range $n=2$ had to be excluded (A-04 audit 2, D1);
  - the consistency of the actions (no clashing updates) was not proved (A-07 audit 1, D2);
  - Lemma 6 had no written proof (A-07 audit 1, D3);
  - the definition of a PTime program was misstated (A-07 audit 1, D5);
  - Lemmas 7 and 8 cited each other (A-07 audit 2, A1);
  - TheUnique was said to be applied only to singletons, but one discarded subterm of Cls
    is TheUnique of $\emptyset$ (A-07 audit 2, A2);
  - the initial value of the mode was not stated (A-07 audit 2, A3);
  - one direction of the stability equivalence in M9 was missing, and the mode constants
    were not fixed (A-07 audit 3, B3, B5);
  - the gluing lemma had no written proof (A-12, D1);
  - face independence was used and never stated, and one clause of Lemma A was missing
    (A-12, D2, D3);
  - the program text had no closing marks; under its other reading M13a clashes (A-12, D6).
- Outside the theorem: a false bound on the work (A-07 audit 1, D1); false orbit statements
  (A-04 audit 1, D1, D4; the super-symmetry sentence of "Orbits", corrected after A-12 from
  H-06); size counts that covered only part of the active objects (A-04 audit 2, D5).
- Records, wording and citations: the remaining items of the logs of A-04 and A-07.

*The gluing lemma before the referee.* The first A-04 audit confirmed the gluing by
reading and by computation; the second A-04 audit by its implementation; the A-07 audits
took it from A-04; the referee found that it had no written proof (as the audit of this
note records it, `ledger/2026-12-07-A-11-auditor-1.md`, M1).

*Other notes used here.* A-10: two audits, pass, with defects, corrected. H-06: one audit,
pass, with minor defects corrected in a second run. A-08: four audits (fail, pass, fail,
pass); its sixth run is not audited. A-13: one audit, pass, with two major defects,
corrected in a second run and not audited again (its result: §8). A-09: three
audits (fail, pass, pass); by the chair's ruling of 7 Dec on the third audit (`BOARD.md`),
its generalized lemmas and its product lemma are proved and its abstract theorem stays derived and conditional.
(State of the record on 8 Dec 2026.)

**All checking was done by automated agents of one kind. No person has read the proof.**

### 10.2 Implementations

The program has been run as a state machine on the bare input with BGS semantics (one
action per step, an inconsistent action refused): `checks/A-07_bgs_program.py`, $n=3..7$;
the second A-07 auditor's interpreter, $n=3..7$; and the referee's implementation, written
from the notes without opening any repository script, $n=3..7$, all 256 charges at $n=3$
(`checks/audit_A-12_independent.py`). Step counts equal the formula, active objects equal
those of A-07 §6, no clash, no TheUnique failure outside the discarded subterm. The
referee's second audit checked Lemma F, (G1)–(G3) and Proposition C for every block of
$Q_n$, $n=2..7$ (`checks/audit2_A-12_revision.py`). In Pago's convention:
`checks/A-10_literature_convention.py` and two auditors' generators, $n\le8$ for the
translation, $n\le7$ for runs. **[computed]** Small cases decide nothing for all $n$.

### 10.3 Lean

Lean 4.36.0, mathlib `v4.36.0`; axioms `propext`, `Classical.choice`, `Quot.sound` only;
all 50 reviewed statements and the 8 statements of the bridge free of `sorry`
(`ledger/2026-12-07-L-07-auditor-1.md`, `ledger/2026-12-07-L-08-auditor-1.md`, both pass).
**What a reader may claim** (from the two audits):
- For the CFI structure over $Q_n$ in the convention E1, the table of §4 gives
  $\nu_V\neq\emptyset$ iff the total charge is even, for every $n$ and every charge.
  Lemma B holds in full. Of Lemma A, the clauses listed in §5.1 hold (the earlier form of
  the lemma, as reviewed in L-06). The exact counts of the sizes hold, except transitive
  closures.
- Every automorphism of $Q_n$ is $x\mapsto a+x\circ\sigma^{-1}$, for every $n$.
- For $n\ge3$, every automorphism of the bare input graph (E1, atoms and gadget vertices,
  no colours; the Lean graph equals the repository's generator for all charges at
  $n=2,3$) maps atoms to atoms, and the induced map sends each entry $\nu_C$ onto the entry
  of a subcube of the same dimension, along a bijection of the subcubes. **So the whole
  table is invariant under every automorphism of the bare input graph.**
- The clause of the Lean theorem on the top entry is **trivial**: it holds for every map of
  the atoms (L-08 audit, S1). It must not be cited as a separate result.

**Still outside Lean.** The choiceless program in the model: the preprocessing on the bare
graph, the program text, BGS semantics, the labelling-free construction of the 2-sets
(Lemma G, Proposition C), and that the program activates these objects. Steps, active
objects, closures, rank, work. Definability itself: invariance is necessary for activated
objects, not sufficient. Also: the clauses of Lemma A not listed in §5.1; Pago's
convention; $n\le2$; Proposition 3.1; the identification of the subcube bijection with the
cube part of the automorphism; the converse of the bridge; a family statement for the point
2-sets.

### 10.4 Limits

- The program is in a readable notation with explicit closing marks, not the literal
  syntax of BGS §4.4–4.5. Its text is Appendix A.
- The transfer to Pago's form of choiceless polynomial time is not verified (§1, §3).
- This note is a condensation. Its audits are listed at the head.

---

## 11. Questions for the reader

From A-08 §6 (sixth run, not audited), with question 4 from the audit of this note and
question 9 in the wording allowed by the audit of A-13.
1. **Two published devices.** Do you read the block points as hyperterms over $\mathbb Z_2$
   (AGGP 2014) formed over all halving bracketings at once? Is that a known variant? Is the
   quarter-set gluing (Lemma G) known, or implied by a known lemma? Does the scheme follow
   from AGGP Theorem 14, 18 or Corollary 19, or from the theorems of PSS?
2. **Correctness and resources.** Is the program of Appendix A correct for $n\ge3$, within
   the step and object bounds of CPT without counting, including the preprocessing?
3. **Presentation.** Which presentation do you mean when you state the question open? Are
   the presentations (with and without the edge inside each pair; the 1992 one) equivalent
   for CPT over unordered hypercubes, and by what reduction?
4. **The PSS union and CFI-symmetry.** Is the union of PSS Definition 4 over one-vertex
   decompositions CFI-symmetric in the sense of Pago 2023, Def. 17, and why, given that the
   scheme's set over halving splits is not? (Open in the record; §2, Push 3.)
5. **Lower bounds.** Would the scheme contradict a known lower bound: Pago 2023 Theorems 67,
   68; the support lower bound of DRR 2008 as used in the dissertation's Theorem 6.2.7;
   2401.07147 Corollary 3 and its remark for CFI graphs?
6. **Known or not.** Is this program, or another CPT algorithm for this query over
   unordered hypercubes, known to you, in print or not (see the deposit of §8)?
7. **Class membership.** Is the program a "DRR-algorithm" in the dissertation's Chapter 8?
   Does it have the symmetric basis property of 2302.05426, Theorems 32 and 33?
8. **Witnessed symmetric choice and the withdrawn preprint.** Do hypercubes satisfy the
   hypothesis of Lichter, Schweitzer, Corollary 64, in the presentation used? Is the
   tree-circuit upper bound of 2107.03778v1, Theorem 5.4, still held to be correct?
9. **The September 2026 preprints.** "Do you know of any assessment of the preprints doi
   10.83295/w6f2-js7n and 10.83295/pybe-sguw, or of the Lean formalization announced for
   the first?"

---

## 12. Outlook

`notes/a/A-09-which-base-graphs.md` asks which other base graphs carry the structure the
scheme uses (a halving family, blocks by labels, gluing, definability from the bare graph).
By the chair's ruling of 7 Dec on its third audit, its generalized lemmas and its product lemma are proved; its
abstract theorem stays derived and conditional, and no family other than hypercubes is
claimed to be decided choicelessly (`BOARD.md`; state on 8 Dec 2026). Nothing is claimed
here beyond hypercubes.

---

## 13. Points for the referee

The writer of this note followed every proof step of §5 and §6 at the level of A-04 §3.2,
A-07 and A-10, and found none that could not be followed. These places rest on reading
rather than on a written check, or are open.
1. **Concrete syntax.** The program is in a readable notation. That the input relation
   occurs only inside $N(x)$, which the translation to Pago's convention needs, was read in
   A-07, not re-derived from concrete syntax (A-10 §8).
2. **Pago's form of choiceless polynomial time.** Plausible, not verified (§1, §3; H-06
   scope).
3. **The PSS union and Def. 17**, and whether the program is a DRR-algorithm: open (§2,
   Push 3).
4. **Theorem B** at $n=2$ rests on a reading; not ruled.
5. **Not audited:** H-06 Lemma 5 and §6; the sixth run of A-08; the corrections of A-13
   after its audit (state on 8 Dec 2026).
6. **Sources.** Every source statement here is relayed from A-08, A-10, A-13, H-06 and the
   audits, with their read depths, except BGS §2.4 and §5.1, which were read for this note.

---

## 14. Changes after the audit

Audit: `ledger/2026-12-07-A-11-auditor-1.md` (fail). Third run. No mathematical statement
was changed.
- **M1.** Every summary count of defects is removed, in the first paragraph and in §10.1.
  §10.1 now reproduces the record of the A-04 and A-07 headers (verdicts, each defect with
  its audit) and the chair's second correction (no count). The note on N1–N6 is updated:
  closed (A-12 audit 3). §13 item 6 of the second run is removed.
- **D2.** §1 "The model": TC includes the object; critical objects at locations where the
  value is not $\emptyset$; counts over the whole run; read in BGS §2.4, §5.1 for this run.
  §7 lists the 17 kinds of active objects of A-07 §5.2.
- **D3.** Lemma A tagged clause by clause (§5.1); §10.3 corrected; Lemma G and Proposition
  C marked "not in Lean".
- **D4.** §3, the paragraph on significance, rewritten with a status on every sentence:
  CPT means with counting in the works that proposed the candidate; without counting the
  logic is known not to capture polynomial time; the program is also a program with
  counting in BGS's form; promise; transfer to Pago's form not verified; the deposit. The
  preprint sentences are those of the A-13 audit, item 5, with "With box regions" in §8.
- **D5.** p. 97: "bears on", with the exact quotation and what the theorem does and does
  not say (§9); "answers" removed from §2.
- **D6.** §2, Push 3: the PSS-union question stated as open; §11, question 4 added.
- **D7.** Appendix A: the program text of A-07 §4, verbatim with its closing marks, the
  abbreviations of A-07 §3, the terms SE, sp, Q, Cls, comp, prod, J, and the schedule.
- **m1** top paragraph names $\Pi$ and its variant $\Pi_{\mathrm{lit}}$ with their step
  counts. **m2** DRR as a reading, at the top. **m3** Theorem B described as another
  program, $+15$ steps, Pago's convention, bound at $n=2$ computed only. **m4** quotation
  substituted. **m5** the 1992 framing marked as A-08's unaudited sixth run; the survey's
  "classical ones" (A-10 §7.3) and ESSLLI added. **m6** Lean formalization announced and
  not checked, the README sentence; "no refereed assessment was found" removed. **m7**
  §5.1 item 5, (G1) $\supseteq$, dir, Proposition C completed. **m8** "any two". **m9**
  Lemma 63 caveat. **m10** H-06 sources: Thm 29 proof and Lemmas 62–64 not read. **m11**
  Proposition C as one recursion with (C1)–(C3). **m12** L-08 path on `ledger/`; a key for
  paths. **m13** "the referee states the claim with that size". **m14** "set of", not
  "union of". **m15** brute force at $n=4$ partial. **m16** tags on "no theorem is
  contradicted" and on the significance sentences. **m17** Schalthöfer's class bound and
  the $2^{2^n}$ subsets.
- The corrupted-input count is stated as 6 of 6 at $n=4$ and 6 of 6 at $n=5$, as the
  audit of this note recounted it.

---

## References

Read depths as recorded in the notes named; only BGS §2.4 and §5.1 were re-read for this
note.

- Abu Zaid, Grädel, Grohe, Pakusa, MFCS 2014, doi 10.1007/978-3-662-44522-8_5: pp. 1–12 of
  an authors' copy (A-08 §11.2).
- Blass, Gurevich, Shelah 1999, arXiv math/9705225: §2.4, §4.1–4.8, §5.1, §5.2 Thm 1 (A-07
  §1; A-12 audit 1); §2.4 and §5.1 read again for this note.
- Cai, Fürer, Immerman 1992, doi 10.1007/BF01305232: §6, author copy pp. 16–18 (A-10 §1.3).
- Dawar, Pago 2024, doi 10.1145/3665453.3665459: printed pp. 35, 39–44, 51–56 (A-10 §7.3;
  A-08 §2.5).
- Dawar, Richerby, Rossman 2008, doi 10.1016/j.apal.2007.11.011: author copy pp. 3, 6–7,
  12, 31–32 (A-10 §7.1).
- Lichter, Schweitzer, arXiv 2205.14003v3: pp. 1, 6, 16–17, 72–74, 78 (A-08 §2.9).
- Liston 2026, Zenodo doi 10.5281/zenodo.24048226: pp. 1, 12, 30, 31, 33, archive text files
  (A-08 §2.8(a)).
- Preprints of September 2026, doi 10.83295/w6f2-js7n and 10.83295/pybe-sguw (organisational
  author OpenAI): P1 pp. 1–19, 24–26, 29, 32–34 and P2 pp. 1–11 in full text (A-13 audit).
- Pago, arXiv 2107.03778v1 (withdrawn): pp. 1–3, 11, 12, 15–17, 22, 24, 32 (A-08 §2.2).
- Pago, arXiv 2401.07147 (CSL 2021, doi 10.4230/LIPIcs.CSL.2021.33): pp. 1–6, 33:4–33:6
  (A-08 §2.1, §11.1).
- Pago, arXiv 2302.05426v1 (MFCS 2023, doi 10.4230/LIPIcs.MFCS.2023.73): §3, §3.1, §3.2,
  §4, the theorems and pages listed in §9 (A-10 §1.1; A-08 §2.3; H-06 §1 and its audit).
- Pago, dissertation, doi 10.18154/RWTH-2023-08153: pp. 3, 8, 21–25, 28–29, 89–92, 96–97,
  113–114, 136–137, 143, 146–149, 187–188, 210–212 (A-10 §1.2; A-08 §2.4; H-06); further
  theorem pages as located by the H-06 auditor.
- Pago, ESSLLI 2025 slides (no identifier): lectures 1–5 (A-08 §2.6).
- Pakusa, dissertation, RWTH 2015 (no DOI found): pages in A-08 §10.2.
- Pakusa, Schalthöfer, Selman, CSL 2016, doi 10.4230/LIPIcs.CSL.2016.19: pp. 19:1–19:11;
  TOCL 2018, doi 10.1145/3154456: pp. 7:1–7:14, 7:24–7:26 (A-08 §2.7, §10.2).
- Schalthöfer, dissertation, doi 10.18154/rwth-2020-00549: pages in A-08 §10.2.

---

## Appendix A. The program text (copied from A-07 §4)

This appendix copies `notes/a/A-07-choiceless-program.md` §4 verbatim, from "One rule"
to the definition of the join, then its "Notation" and its "Schedule of the run". It was
copied at 23:29 EST on 7 Dec 2026 (md5 of A-07 at that time: `3ef58a26…`). Another builder
was making editorial corrections to A-07 then; the update rules, guards and ranges are those
the referee compared mechanically (46 update rules, 10 guards, 19 do-forall ranges;
`ledger/2026-12-07-A-12-auditor-2.md`, item 3, and `-auditor-3.md`). References inside the
copied text ("§1", "§3", "Lemma 6", "A-12, D6", the script names) are to A-07 and to the
repository. The proofs that the program does what the schedule says are A-07 §4, Lemmas 7
and 8 with Fact S, and they are not reproduced here.

**The abbreviations of A-07 §3**, used in the code (the formulas of A-07 §3, P1 to P7):
- $N(x)=\{y:y\in\mathrm{Atoms}:R(x,y)\}$.
- $\mathrm{Four}(x)$: $x$ has four pairwise distinct neighbours (an existential formula,
  not a count).
- $M(x)=\bigcup\{N(g):g\in N(x)\}\setminus\{x\}$.
- $\mathrm{ends}(p)=\{w\in\mathrm{Vb}:p\in w\}$ for a pair $p$ (two elements). Base
  adjacency: $w\sim w'$ iff $w\ne w'$ and $w\cap w'\ne\emptyset$.
- $\mathrm{Opp}(p,q)$ iff $\mathrm{ends}(p)\cap\mathrm{ends}(q)=\emptyset$ and every
  $a\in\mathrm{ends}(p)$ is adjacent to some $c\in\mathrm{ends}(q)$.
- $\mathrm{blk}(C,D)=\{p\in D:\mathrm{ends}(p)\cap C\ne\emptyset\}$, for
  $D\in\mathrm{Dirs}\setminus\mathrm{fr}(C)$.
- $K(\beta)=\bigcup\{\mathrm{ends}(p):p\in\beta\}$.
- $\mathrm{halves}(C,m)=\{H\in\mathrm{SC}:H\subseteq C,\ \mathrm{fr}(H)=\mathrm{fr}(C)\setminus\{m\}\}$.
- $\mathrm{HV}(\beta,m)=\{\{p\in\beta:\mathrm{ends}(p)\subseteq H\}:H\in\mathrm{halves}(K(\beta),m)\}$.
- In $\Pi_{\mathrm{lit}}$ (Pago's convention), a first mode M0 stores
  $\mathrm{EA0}=\{x\in\mathrm{Atoms}:\mathrm{Four}'(x)\wedge\exists y,z\in N'(x)\,(y\ne z\wedge N'(y)\cap N'(z)=\{x\})\}$,
  the mode constants are shifted by one, and $N(x)$ is replaced by
  $\{y:y\in\mathrm{Atoms}:R'(x,y)\wedge\neg(x\in\mathrm{EA0}\wedge y\in\mathrm{EA0})\}$
  (A-10 §3.5).

**The text of A-07 §4.**


One rule. The dynamic functions are:
- nullary: `mode`, Halt, Output, EA, P, GV, Vb, Dirs, PD, SC, BL;
- unary: pr, st, tau, cl, fr, dr, ex, se, sd, pb, pts, nu, done;
- binary: R4, hv.

The rule is `if mode = M1 then … elseif mode = M2 then … endif`. "Ready" conditions are
terms. Every do-forall ranges over a term, as BGS §4.5 (p. 14) allows. Most range over a
stored set. The ranges $\bigcup P$ (M3), $\mathrm{fr}(K(\beta))\setminus\{\dots\}$ (M12),
$\mathrm{TheUnique}(\beta)$ and $\mathrm{SE}(\beta,m)$ (M13a) are terms built from stored
values. (Wording corrected after the second audit, A6.)

**Initial condition** (added after the second audit, A3). In the initial state `mode`
$=\emptyset=$ M1 (§1). So step 1 fires the branch M1.

The terms N, Four, M, Opp, ends, blk, K, halves and HV are those of §3 (P1 to P7); HV is
the right-hand side of the definition of hv in P7. The rule uses them as abbreviations.
SE, sp, Q, Cls, comp, prod and J are defined after the code.

**Bracketing convention** (added after the referee audit A-12, D6). The program text has
exactly one reading:
- every `if … then … else … endif` and every `if … then … endif` is closed by `endif`;
- every `do forall v ∈ r … enddo` is closed by `enddo`; a do-forall over two variables
  is two nested do-foralls, and is closed by one `enddo` for each;
- the rules listed one per line between an opening word (`then`, `else`, `elseif …
  then`, `do forall … `) and its closing word are composed in parallel (BGS §4.5, $R_0;R_1$),
  and form the body of that construct, nothing more;
- the outer rule is one conditional on `mode`, with one `elseif` branch per mode and one
  final `endif`.

The update rules are those of the earlier text; only the closing marks were added and
the line breaks moved. In particular the scope of every `mode :=` is now explicit:
- in M7, M8 and M9, `mode :=` lies in the then-branch;
- in M13a, `mode := M14` lies in the then-branch, and `mode := M13b` lies in the
  else-branch, after the `enddo` of the do-forall over $\beta$;
- in M3 to M6, M10, M12 and M13b, `mode :=` lies after the `enddo`, at the level of the
  mode's branch, and so is written once;
- M14 does not write `mode`.

This is the reading that the three interpreters implement: `checks/A-07_bgs_program.py`
(the step function, from line 199), `checks/audit2_A-07_interpreter.py` (from line 141)
and `checks/audit_A-12_independent.py` (from line 304). I compared the placement of every
`mode` update in the three scripts with the text below, mode by mode; they agree. One
harmless difference: in M9 `checks/A-07_bgs_program.py` writes R4 only where the value
changes, which gives the same next state.

The abbreviation $\mathrm{Step}(w,A)=\mathrm{R4}(w,A)\cup\bigcup\{\mathrm{ends}(p):p\in\bigcup A:\mathrm{ends}(p)\cap\mathrm{R4}(w,A)\ne\emptyset\}$
is used in M9 (it was a "where" line inside the code before).

```
if mode = M1 then
    EA := {x ∈ Atoms : Four(x) ∧ ∃y,z ∈ N(x) (y ≠ z ∧ N(y) ∩ N(z) = {x})}
    mode := M2
elseif mode = M2 then
    P  := ⋃{ {Pair(x,y) : y ∈ EA : y ≠ x ∧ M(x) = M(y)} : x ∈ EA }
    GV := Atoms \ EA
    mode := M3
elseif mode = M3 then
    do forall a ∈ ⋃P
        pr(a) := TheUnique{p ∈ P : a ∈ p}
    enddo
    mode := M4
elseif mode = M4 then
    do forall g ∈ GV
        st(g) := {pr(a) : a ∈ N(g)}
    enddo
    mode := M5
elseif mode = M5 then
    Vb := {st(g) : g ∈ GV}
    do forall g ∈ GV
        tau(st(g)) := {N(g') : g' ∈ GV : st(g') = st(g)}
    enddo
    mode := M6
elseif mode = M6 then
    do forall p ∈ P
        cl(p) := {p} ∪ {q ∈ P : Opp(p,q)}
    enddo
    mode := M7
elseif mode = M7 then
    if ∀p ∈ P  ⋃{cl(q) : q ∈ cl(p)} = cl(p) then
        Dirs := {cl(p) : p ∈ P}
        PD := {∅}
        mode := M8
    else
        do forall p ∈ P
            cl(p) := ⋃{cl(q) : q ∈ cl(p)}
        enddo
    endif
elseif mode = M8 then
    if PD ∪ {A ∪ {D} : A ∈ PD, D ∈ Dirs} = PD then
        do forall w ∈ Vb
            do forall A ∈ PD
                R4(w,A) := {w}
            enddo
        enddo
        mode := M9
    else
        PD := PD ∪ {A ∪ {D} : A ∈ PD, D ∈ Dirs}
    endif
elseif mode = M9 then
    if ∀w ∈ Vb ∀A ∈ PD  Step(w,A) = R4(w,A) then
        SC := {R4(w,A) : w ∈ Vb, A ∈ PD}
        mode := M10
    else
        do forall w ∈ Vb
            do forall A ∈ PD
                R4(w,A) := Step(w,A)
            enddo
        enddo
    endif
elseif mode = M10 then
    do forall C ∈ SC
        fr(C) := {D ∈ Dirs : ∃p ∈ D  ends(p) ⊆ C}
    enddo
    mode := M11
elseif mode = M11 then
    BL := ⋃{ {blk(C,D) : D ∈ Dirs \ fr(C)} : C ∈ SC }
    mode := M12
elseif mode = M12 then
    do forall β ∈ BL
        dr(β) := TheUnique{D ∈ Dirs : β ⊆ D}
        ex(β) := fr(K(β)) \ {TheUnique{D ∈ Dirs : β ⊆ D}}
        do forall m ∈ fr(K(β)) \ {TheUnique{D ∈ Dirs : β ⊆ D}}
            hv(β,m) := HV(β,m)
        enddo
    enddo
    mode := M13a
elseif mode = M13a then
    if ∀β ∈ BL  pts(β) ≠ ∅ then
        mode := M14
    else
        do forall β ∈ BL
            if pts(β) = ∅ ∧ se(β) = ∅ ∧ ∀m ∈ ex(β) ∀β' ∈ hv(β,m)  pts(β') ≠ ∅ then
                if ex(β) = ∅ then
                    pts(β) := TheUnique(β)
                    do forall a ∈ TheUnique(β)
                        pb(a) := β
                    enddo
                else
                    se(β) := ⋃{SE(β,m) : m ∈ ex(β)}
                    do forall m ∈ ex(β)
                        do forall X ∈ SE(β,m)
                            sd(X) := m
                        enddo
                    enddo
                endif
            endif
        enddo
        mode := M13b
    endif
elseif mode = M13b then
    do forall β ∈ BL
        if pts(β) = ∅ ∧ se(β) ≠ ∅ then
            pts(β) := {Cls(β,X) : X ∈ se(β)}
            do forall X ∈ se(β)
                pb(Cls(β,X)) := β
            enddo
        endif
    enddo
    mode := M13a
elseif mode = M14 then
    if ∀C ∈ SC  done(C) ≠ ∅ then
        Output := (nu(TheUnique{C ∈ SC : fr(C) = Dirs}) ≠ ∅)
        Halt := true
    else
        do forall C ∈ SC
            if done(C) = ∅ ∧ ∀m ∈ fr(C) ∀H ∈ halves(C,m)  done(H) ≠ ∅ then
                done(C) := true
                if fr(C) = ∅ then
                    nu(C) := tau(TheUnique(C))
                else
                    nu(C) := TheUnique{J(C,m) : m ∈ fr(C)}
                endif
            endif
        enddo
    endif
endif
```

**Terms of the main part.**
- $\mathrm{SE}(\beta,m)$, the split elements along $m$:
  $$\mathrm{SE}(\beta,m)=\bigcup_{H\in\mathrm{hv}(\beta,m)}\ \bigcup_{a\in\mathrm{pts}(H)}\Bigl\{\bigl\{\{a,b\},\{\bar a,\bar b\}\bigr\}:b\in\mathrm{pts}(H')\Bigr\},$$
  with $H'=\mathrm{TheUnique}(\mathrm{hv}(\beta,m)\setminus\{H\})$,
  $\bar a=\mathrm{TheUnique}(\mathrm{pts}(H)\setminus\{a\})$, and likewise $\bar b$.
  - It is symmetric in the two halves, so no half is chosen.
  - It has exactly two elements, the two perfect matchings.
- $\mathrm{sp}(h,m)=\mathrm{TheUnique}\{Y\in h:\mathrm{sd}(Y)=m\}$, the split-$m$ element
  of a point $h$.
- $\mathrm{Q}(X,m')=\{u\cup w:\{h,h'\}\in X,\ u\in\mathrm{sp}(h,m'),\ w\in\mathrm{sp}(h',m')\}$,
  the quarter set. (Formally a $\bigcup$ over the pairs of $X$, then over $h$ and its
  partner, as in SE.)
- $\mathrm{Cls}(\beta,X)$, the gluing class of $X$:
  $$\mathrm{Cls}(\beta,X)=\{Y\in\mathrm{se}(\beta):\ Y=X\ \vee\ (\mathrm{sd}(Y)\ne\mathrm{sd}(X)\wedge \mathrm{Q}(X,\mathrm{sd}(Y))=\mathrm{Q}(Y,\mathrm{sd}(X)))\}.$$
  No split direction serves as an anchor. Q is the quarter set and Cls the class of A-04
  §3.2; by A-04 Lemma G, (G3), Cls$(\beta,X)$ is the point of $\beta$ that contains $X$
  (cited after A-12, D1).
- $\mathrm{comp}(T,D)=\mathrm{TheUnique}\{q\in T:\mathrm{dr}(\mathrm{pb}(q))=D\}$, the
  component of a tuple in direction $D$.
- $\mathrm{prod}(\beta,a,b)=\mathrm{TheUnique}\{q\in\mathrm{pts}(\beta):\exists X\in q\ \ \mathrm{Pair}(a,b)\in X\}$.
- The join:
  $$J(C,m)=\bigcup_{H\in\mathrm{halves}(C,m)}\ \bigcup_{A\in\mathrm{nu}(H)}\Bigl\{\{\mathrm{prod}(\mathrm{blk}(C,D),\mathrm{comp}(A,D),\mathrm{comp}(B,D)):D\in\mathrm{Dirs}\setminus\mathrm{fr}(C)\}\ :\ B\in\mathrm{nu}(H'):\ \mathrm{comp}(A,m)=\mathrm{comp}(B,m)\Bigr\}.$$
  - It is symmetric in the halves.
  - The test $\mathrm{comp}(A,m)=\mathrm{comp}(B,m)$ is the equality test on the shared
    cut block.


**Notation.**
- $L=\lceil\log_2(n-1)\rceil$, $t_0=12+L+2n$ and $T=t_0+3n+3=5n+L+15$.
- $S_0$ is the initial state. $S_i$ is the state after step $i$: the sequel of $S_{i-1}$
  under the action of the rule at $S_{i-1}$ (BGS §4.6, §4.7).
- For a block $\beta=E_j(S)$ of dimension $d=|D(S)|$, $\mathrm{Pt}(\beta)$ is its 2-set
  of points $\{\mathrm{pt}_{S,j}(\ell)\}$ (A-04 Lemma A). It does not depend on which of
  the two faces $S$, $S+e_j$ is used (A-04 Lemma F; cited after A-12, D2). For $d=0$, $\beta=\{e^*\}$ and
  $\mathrm{Pt}(\beta)=e^*$.
- For $d\ge1$ and $m\in D(S)$, $\mathrm{Sp}(\beta,m)$ is the 2-set of split elements
  $x_m(\ell)$ of $\beta$ along $m$ (A-04 §3.2; one for each parity of $\ell$), and
  $\mathrm{Sp}(\beta)=\bigcup_{m\in D(S)}\mathrm{Sp}(\beta,m)$.
- The dimension of a subcube $C$ is $|\mathrm{fr}(C)|$.

**Schedule of the run.** The column "writes" is the action of step $i$. The values are
those of the lemmas named.

| Step $i$ | Mode in $S_{i-1}$ | Writes of step $i$ |
| --- | --- | --- |
| $1$ | M1 $=\emptyset$ | EA := the edge atoms (Lemma 1); mode := M2 |
| $2$ | M2 | P := $\{e^*:e\in E\}$ (Lemma 2); GV := the gadget vertices; mode := M3 |
| $3$ | M3 | pr$(a)$ := the pair of $a$, for every edge atom $a$ (Lemma 2); mode := M4 |
| $4$ | M4 | st$(v^X)$ := star$(v)$, for every gadget vertex $v^X\in$ GV (Lemma 3); mode := M5 |
| $5$ | M5 | Vb := the stars; tau(star$(v)$) := $\tau^t_v$, for every vertex $v$ of $Q_n$ (Lemma 3); mode := M6 |
| $6$ | M6 | cl$(p)$ := cl$_0(p)$, for $p\in P$ (Lemma 4, Opp); mode := M7 |
| $6+s$, $1\le s\le L$ | M7 | cl$(p)$ := cl$_s(p)$, for $p\in P$ |
| $7+L$ | M7 | Dirs := the $n$ directions (Lemma 4); PD := $\{\emptyset\}$; mode := M8 |
| $7+L+s$, $1\le s\le n$ | M8 | PD := PD$_s$ (P5) |
| $8+L+n$ | M8 | R4$(w,A)$ := $\{w\}$ for $w\in$ Vb, $A\in$ PD$_n$; mode := M9 |
| $8+L+n+s$, $1\le s\le n$ | M9 | R4$(w,A)$ := $R_s(w,A)$, for $w\in$ Vb, $A\in$ PD$_n$ (P6) |
| $9+L+2n$ | M9 | SC := the $3^n$ subcubes (Lemma 5); mode := M10 |
| $10+L+2n$ | M10 | fr$(C)$ := the free set of $C$, for $C\in$ SC (Lemma 5); mode := M11 |
| $11+L+2n$ | M11 | BL := the blocks $E_j(S)$ (Lemma 6, items 1, 2); mode := M12 |
| $t_0$ | M12 | for $\beta=E_j(S)\in$ BL: dr$(\beta)$ := $j$, ex$(\beta)$ := $D(S)$, and hv$(\beta,m)$ := the two half blocks along $m$, for $m\in\mathrm{ex}(\beta)$ (Lemma 6, items 3 to 7); mode := M13a |
| $t_0+1$ | M13a | for each block $\beta$ of dimension $0$: pts$(\beta)$ := $\mathrm{Pt}(\beta)$, pb$(a)$ := $\beta$ for $a\in\mathrm{Pt}(\beta)$; mode := M13b |
| $t_0+2$ | M13b | mode := M13a |
| $t_0+2r-1$, $2\le r\le n$ | M13a | for each block $\beta$ of dimension $r-1$: se$(\beta)$ := $\mathrm{Sp}(\beta)$, sd$(X)$ := $m$ for $X\in\mathrm{Sp}(\beta,m)$; mode := M13b |
| $t_0+2r$, $2\le r\le n$ | M13b | for each block $\beta$ of dimension $r-1$: pts$(\beta)$ := $\mathrm{Pt}(\beta)$, pb$(q)$ := $\beta$ for $q\in\mathrm{Pt}(\beta)$; mode := M13a |
| $t_0+2n+1$ | M13a | mode := M14 |
| $t_0+2n+1+k$, $1\le k\le n+1$ | M14 | for each subcube $C$ of dimension $k-1$: done$(C)$ := $1$, nu$(C)$ := $\nu_C$ |
| $T$ | M14 | Output := $[\nu_V\ne\emptyset]$; Halt := $1$ |

