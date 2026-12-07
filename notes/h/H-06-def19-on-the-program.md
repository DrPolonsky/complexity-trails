# H-06. Definition 19 of Pago 2023 on the sets that the program of A-07 activates

Builder note, 7 Dec 2026, one run. Issue: Case A of the ranking (`notes/h/H-04-ranking.md`,
row H-06 of §4.1, and §5.1a).

**Status claimed.** Section 1: **sourced**, read depth per item. Sections 3 and 4: **derived**
(proofs written here, unaudited). Section 5: **computed**, exact for every active object,
$n=3,\dots,7$, one even and one odd input each, script
`checks/H-06_def17_on_program.py`, logs `checks/H-06_def17_on_program.log` and
`checks/H-06_def17_on_program_n7.log`. Nothing here is audited.

**What this note rests on.** The program $\Pi_{\mathrm{lit}}$ of A-10 §3.5 (A-07's program in
Pago's convention); its active objects are those of A-07 §5.2 plus EA0 (equal to EA) and one
mode constant (A-10 §3.5, Cost). A-07 was ruled proved today (dispatch); A-10 Theorem A is
derived and rests on it. The objects of A-04 §3.2 (Lemma A, Lemma B; two audits, pass). The
statement sheet H-01 (audited) for notation; its §11 A1 (CFI-symmetric $\Rightarrow$ flip orbit
exactly 2) and A6 (atom convention).

## 0. Answer in brief

- **Def 17 on the activated sets** (proved here for all $n\ge3$, given A-04 Lemma A and the list of
  active objects of A-07 §5.2; computed exactly for $n=3..7$). The CFI-symmetric sets that
  $\Pi_{\mathrm{lit}}$ activates are exactly: $\emptyset$; the edge atoms; the gadget sets
  $\tau_v$; the entries $\nu_C$ with $\dim C=1$; the points of blocks of dimension $\le1$; the
  split elements of blocks of dimension 1 and 2. Their CFI-supports have at most $2(n-1)$
  edges. Every other activated set fails condition (1) or (2) of Def 17, with the failing
  condition named in the table of §3.
- **Def 19.** The "necessary" clause, as the arXiv text has it: "(and this set $\mu$ is necessary
  for deciding the CFI-query)" (p. 15). In the reading that the proof of Thm 31 uses, and that
  the MFCS text states ($\mu$ must have the support size of Thm 29 / MFCS Thm 16), the
  program is **not** CFI-symmetric: every CFI-symmetric set it activates has an
  $\mathrm{Aut}$-support of at most $3n-2$ atoms (Lemma 65), against the $\Omega(2^n/n^{1.5})$
  that Thm 67 needs. In a literal counterfactual reading of the arXiv gloss ("could not succeed
  without the activation of $\mu$"), the gadget sets $\tau_v$ might count as necessary; then
  Def 19 would hold, but the proof of Thm 31 does not go through for this program, because its
  first step needs the CFI-symmetric set to have large support (§4).
- **Which hypothesis fails.** The hypothesis "there is a CFI-symmetric CPT program" of Thm 31,
  and "super-symmetric and CFI-symmetric" of Thms 1 and 67, fails for $\Pi_{\mathrm{lit}}$ in the
  reading of Thm 31's proof, at every $n\ge3$ for the Def 17 part and asymptotically for the
  support part. The activated sets of large support (entries of dimension $\ge2$, points and
  split elements of large blocks, tuples, GV) all fail Def 17. So the paper's lower bound does not
  apply to this program. There is no contradiction: Thm 31 is an implication whose premise
  fails. No activated CFI-symmetric set has large support, so the branch of §5.1a in which
  Thm 21 would produce circuits that Thm 2 must face does not arise.
- **A correction to the record.** A-04 §4 (and H-04 §2.9) say condition (2) fails for entries of
  dimension $\ge3$. It fails already at dimension 2, and holds at dimension $\le1$ (§3, row E).
  A-04 §3.2 says every activated object has flip orbit at most $2^n$; the stored set GV (all
  gadget vertices) has flip orbit $2^{2^n-1}$ (row G).

## 1. Sources, read in full text in this run

Pago 2023, arXiv 2302.05426v1 (identifier as resolved in H-01 §0; not re-resolved here). Local
PDF and TeX source in `sources/pdf/`. Pages are the PDF page headers (XX:$p$), located in the
text extracted with Ghostscript; TeX read for the same passages.

| Item | Page | Read |
| --- | --- | --- |
| tc: least transitive set with $x\in\mathrm{tc}(x)$; activated sets: union of $\mathrm{tc}$ of the stages | p. 6 | full text |
| §3.1 flips, $\mathrm{Aut}(\mathfrak G)$; §3.2 orbits, stabilisers, Lemmas 7, 8, Def 9, Lemma 10, Def 11, Lemma 12, Def 13, Lemma 14, Cor 15; atoms $v^X$ replaced by their neighbourhoods (p. 10) | pp. 9–13 | full text (TeX) |
| §4: $\sim_E$, $\mathcal C(x)$, Example 16, **Def 17**, Lemma 18 | pp. 13–15 | full text |
| **Def 19** and the paragraph after it | p. 15 | full text |
| Thm 21, Lemmas 22–28 with proofs; Thm 29; Def 30; **Thm 31** with proof | pp. 17–21 | full text (TeX), page of Thm 29 checked (p. 20) |
| Thm 32, Thm 33 (statements only) | pp. 22–23 | statements |
| Lemma 65 with proof, Cor 66 with proof, Thm 67 | p. 46 | full text |
| Thm 1, Thm 2 and the text between them | pp. 3–4 | full text |

Pago 2023, MFCS (doi 10.4230/LIPIcs.MFCS.2023.73; local PDF): Def 10 and the paragraph after it
(p. 73:8), Thm 16 and the paragraph after it (p. 73:12). Full text of those passages.

Pago, dissertation (doi 10.18154/RWTH-2023-08153; local PDF; printed page = PDF page): Example
8.2.1, **Def 8.2.2**, Lemma 8.2.3, **Def 8.2.4** and the two paragraphs after it, pp. 146–149.
Full text.

**The texts, in my words, with the exact clause quoted.**
- Def 17 (p. 14–15). For $\mu\in\mathrm{HF}(\widehat E)$, $x\in\mathrm{tc}(\mu)$ and a component
  $\gamma\in\mathcal C(x)$: $\gamma$ is CFI-symmetric if (i) $|\mathrm{Orb}_E(\gamma)|=2$ and
  (ii) for every flip $\rho_F$: $\rho_F(\gamma)=\gamma$ iff, for each/any $y\in\gamma$, the number
  of components $\gamma'\in\mathcal C(y)$ with $\rho_F(\gamma')\neq\gamma'$ is even. $\mu$ is
  CFI-symmetric if (1) $\rho_F(\mu)=\mu$ iff the number of $\gamma\in\mathcal C(\mu)$ moved by
  $\rho_F$ is even, for every flip; and (2) every component of every $x\in\mathrm{tc}(\mu)$ is
  CFI-symmetric. Flips range over all of $\mathrm{Aut}_{\mathrm{CFI}}(\mathfrak G)\cong\mathbb F_2^E$.
  MFCS Def 10 (p. 73:8) and thesis Def 8.2.2 (p. 147) have the same content ("one/every" for
  "each/any"). The thesis adds that (i) "could actually be dropped" since it follows inductively.
- Def 19 (p. 15). A CPT program deciding the CFI query on a class $\mathcal K$ is CFI-symmetric
  "if it activates a CFI-symmetric h.f. set $\mu\in\mathrm{HF}(\widehat E)$ on every input
  $\mathfrak G^S$ over a base graph $G\in\mathcal K$ (and this set $\mu$ is necessary for deciding
  the CFI-query)". The gloss: necessary "is supposed to mean that $\Pi$ could not succeed
  without the activation of $\mu$", which "makes sense in light of Theorem 29" (activation of a
  set with large support is necessary).
- MFCS, after Def 10 (p. 73:8): $\mu$ "must also have sufficient support size in order to enable
  the program to decide the CFI-query", with the bound of MFCS Thm 16.
- Thesis Def 8.2.4 (p. 148): the same definition; then the clause "is not very precise", and
  "we mean that if $\Pi$ did not activate $\mu$, then it would not be able to define the
  CFI-query, for example because $\mu$ is the only set with sufficient support activated by $\Pi$".
- Thm 31, proof (p. 21): "Let $\mu_n$ denote the CFI-symmetric h.f. set with large support that
  $\Pi$ activates"; then Thm 29 is cited for $s(\mu_n)\in\Omega(f(n))$. So the proof uses Def 19
  as: some activated CFI-symmetric set has smallest $\mathrm{Aut}(\mathfrak G^S_n)$-support
  $\Omega(f(n))$.
- Lemma 65 (p. 46): a smallest CFI-support $S$ of $\mu$ gives an $\mathrm{Aut}(\mathfrak H^i_n)$-support
  of size $\le|S|+n$. Thm 67 (p. 46) is Thm 31 with $f(n)=\Theta(2^n/n^{1.5})$, $g=O(1)$.

## 2. Setting

- **Input and program.** Pago's CFI graph $\mathfrak G^S$ over $Q_n$, $n\ge3$ (the $e_0e_1$
  edge present). The program is $\Pi_{\mathrm{lit}}$. By A-10 Lemma L4 its run is the run of
  A-07's program on the translated E1 graph, after one step; by A-10 L3 the atoms, the objects
  and the automorphism group are the same in both conventions.
- **Into $\mathrm{HF}(\widehat E)$** (Pago p. 10). A gadget atom $v^X$ is replaced by its
  neighbourhood $N(v^X)=\{e_{[e\in X]}:e\in E(v)\}$, the same set in both conventions. Write
  $\Phi$ for this replacement, applied hereditarily. It commutes with flips:
  $\Phi(\rho_Fv^X)=\rho_F\Phi(v^X)$. Two activated objects can have the same image (a gadget
  atom and its leaf tuple); that changes no verdict.
- **Atom convention** (H-01 A6). An atom $e_i$ has one component, moved by $\rho_F$ iff $e\in F$;
  atoms count as CFI-symmetric.
- **Notation from A-04.** Block $\beta=E_j(S)$ of dimension $d=|D(S)|$; its two points
  $\mathrm{pt}(\ell)$; for $d\ge1$ a point is $\{x_m(\ell):m\in D(S)\}$, with split elements
  $x_m=\{\{a,b\},\{\bar a,\bar b\}\}$, $a,b$ points of the two $m$-halves of $\beta$. Entry
  $\nu_C$ of a subcube $C$ of dimension $d$, $k=n-d$ outside directions; a tuple
  $\{q_j:j\notin D(C)\}$, $q_j$ a point of $E_j(C)$.

## 3. Def 17, object by object (derived for all $n\ge3$)

**Lemma 1 (flip-invariant sets).** If $x\neq\emptyset$ and $\rho_F(x)=x$ for all $F$, then $x$
satisfies (1) and fails (2).
*Proof.* A component $\gamma=[z]\cap x$ is mapped by $\rho_F$ to $[z]\cap\rho_F(x)=\gamma$, so
no component is ever moved and (1) holds. Each component has flip orbit 1, so (i) fails for every
$\gamma\in\mathcal C(x)$, and $x\in\mathrm{tc}(x)$ (p. 6). $\square$

**Lemma 2 (stabilisers).** From A-04 Lemma A ($\rho_F\mathrm{pt}(\ell)=\mathrm{pt}(\ell+F)$, and
the point depends only on the parity of $\ell$):
- a point or a split element of $\beta$ is moved by $\rho_F$ iff $|F\cap\beta|$ is odd;
- a pair $\{a,b\}$ in a split element along $m$ is fixed iff $|F\cap\beta^0|$ and $|F\cap\beta^1|$
  are both even ($\beta^0,\beta^1$ the $m$-halves); its flip orbit is 4 ($d\ge1$);
- a tuple of $\nu_C$ is fixed iff $|F\cap E_j(C)|$ is even for every $j\notin D(C)$; orbit $2^k$;
- $\nu_C$, $k\ge1$, is moved iff $|F\cap\delta(C)|$ is odd (by Lemma B: $\rho_F$ adds
  $|F\cap E_j(C)|$ to $\mathrm{val}(q_j)$, so it maps the tuples of total value $\sum_Ct$ onto
  those of value $\sum_Ct+|F\cap\delta(C)|$);
- a leaf tuple $N(v^X)$ is fixed iff $F\cap E(v)=\emptyset$ (orbit $2^n$); $\tau_v$ is moved iff
  $|F\cap E(v)|$ is odd;
- GV (all gadget vertices of the input, i.e. $\bigcup_v\tau_v$ after $\Phi$) is fixed iff
  $|F\cap E(v)|$ is even for every $v$; orbit $2^{|V|-1}$, since the functionals
  $F\mapsto|F\cap E(v)|$ span a space of dimension $|V|-1$ (their sum is 0).
So $\sup_{\mathrm{CFI}}$ is: $\beta$ for points and split elements and pairs; $\delta(C)$ for
$\nu_C$ and its tuples; $E(v)$ for $\tau_v$ and leaf tuples; $E$ for GV. $\square$

**Lemma 3 (components).** Flips preserve the edge support of an object and of each of its
elements (A-07 Fact S). Hence:
- $\mathcal C(\mathrm{pt})=\{\{x_m\}:m\in D(S)\}$ ($d$ components; elements along different $m$
  have elements with different supports, Fact S(c));
- $\mathcal C(x_m)=\{x_m\}$ (flipping one edge in each half maps $\{a,b\}$ to
  $\{\bar a,\bar b\}$);
- $\mathcal C(\{a,b\})=\{\{a\},\{b\}\}$; $\mathcal C(\text{tuple})=\{\{q_j\}\}$; $\mathcal C$ of a
  leaf tuple: its $n$ atoms as singletons;
- $\mathcal C(\nu_C)=\{\nu_C\}$ for $k\ge1$ (two tuples of $\nu_C$ differ in an even number of
  coordinates; one edge in each such block maps one to the other); $\mathcal C(\tau_v)=\{\tau_v\}$;
  $\mathcal C(\mathrm{GV})=\{\tau_v:v\in V\}$. $\square$

**Lemma 4 (the parity count).** Let $p$ be a point of a block $\beta$ of dimension $d\ge1$. The
number of moved components of $p$ is $d\cdot[|F\cap\beta|\text{ odd}]$. So the component $\{p\}$
(it occurs in tuples and in pairs) satisfies (ii) iff $d$ is odd; for $d=0$ ($p$ an atom) it
satisfies (ii) by the convention. The components $\{x_m\}$, $x_m$, $\nu_C$, $\tau_v$ and the
atom singletons always satisfy (i) and (ii).
*Proof.* By Lemmas 2 and 3, all $d$ components $\{x_m\}$ of $p$ move together, iff $|F\cap\beta|$
is odd; and $\{p\}$ moves iff $p$ moves, iff $|F\cap\beta|$ is odd. For $d$ even and $|F\cap\beta|$
odd the count is even and $\{p\}$ moves: (ii) fails. For the others: $\{x_m\}$ moves iff $x_m$
moves, and $x_m$ has one component; $x_m$ moves iff $|F\cap\beta|$ odd, and its element
$\{a,b\}$ has $[|F\cap\beta^0|\text{ odd}]+[|F\cap\beta^1|\text{ odd}]\equiv|F\cap\beta|$ moved
components; $\nu_C$ moves iff $|F\cap\delta(C)|$ odd, and a tuple has
$\sum_j[|F\cap E_j(C)|\text{ odd}]\equiv|F\cap\delta(C)|$ moved components; $\tau_v$ moves iff
$|F\cap E(v)|$ odd, and a leaf tuple has $|F\cap E(v)|$ moved components; $\{e_i\}$ moves iff
$e\in F$. All these have flip orbit 2. $\square$

**Consequence.** Condition (2) holds for $\mu$ iff every point $p$ that occurs as a singleton
component $\{p\}$ somewhere in $\mathrm{tc}(\mu)$ has dimension 0 or odd, and $\mathrm{tc}(\mu)$
contains no nonempty flip-invariant set. A point of dimension $d$ contains, through its split
elements and pairs, singleton components of points of every dimension $0,\dots,d-1$.

**Theorem H6 (derived; all $n\ge3$).** For the activated objects of $\Pi_{\mathrm{lit}}$, mapped
by $\Phi$:

| Row | Objects (A-07 §5.2) | (1) | (2) | CFI-symmetric | $\lvert\sup_{\mathrm{CFI}}\rvert$ | flip orbit |
| --- | --- | --- | --- | --- | --- | --- |
| A | edge atoms | holds | holds | yes | 1 | 2 |
| B | gadget atoms ($\Phi$: leaf tuples); leaf tuples $N(g)$ | fails: two moved atoms move the tuple | holds | no | $n$ | $2^n$ |
| C | gadget sets $\tau_v$ ($=\nu_{\{v\}}$) | holds | holds | **yes** | $n$ | 2 |
| D | points of a block of dimension $d$ | holds iff $d=0$ or $d$ odd (Lemma 4) | holds iff $d\le2$ | iff $d\le1$ | $2^d$ | 2 |
| E | entries $\nu_C$, $\dim C=d<n$ | holds | holds iff $d\le1$; for $d$ even fails at $\{q_j\}$ in a tuple, for $d\ge3$ odd at $\{a\}$ with $\dim a=d-1$ | iff $d\le1$ | $2^d(n-d)$ | 2 |
| E' | $\nu_V$ | $\{\emptyset\}$ (even input): (1) holds, (2) fails; $\emptyset$ (odd input): CFI-symmetric | | | 0 | 1 |
| F | split elements, block dimension $d\ge1$ | holds | holds iff $d\le2$ | iff $d\le2$ | $2^d$ | 2 |
| F' | pairs in split elements, $d\ge1$ | fails | holds iff $d\le2$ | no | $2^d$ | 4 |
| T | non-leaf tuples, $\dim C=d\ge1$, $k=n-d$ | holds iff $k\le1$ | holds iff $d\le1$ | no ($k=0$: the empty tuple $\emptyset$, yes) | $2^dk$ | $2^k$ |
| G | stored set GV | fails: $\sum_v[\lvert F\cap E(v)\rvert\text{ odd}]$ is always even | holds | no | $\lvert E\rvert$ | $2^{2^n-1}$ |
| I | everything else: EA, EA0, P, Vb, Dirs, SC, BL, pairs $e^*$, stars, values of cl, PD, R4, subsets of directions, directions, subcubes, blocks, hv, se$(\beta)$, pts$(\beta)$, constants and modes | holds | fails (Lemma 1), except for $\emptyset$ | no, except $\emptyset$ | 0 | 1 |

*Proof.* Rows A, C: Lemma 4 and the atom convention. Row B: Lemma 3, and Lemma 2 for the
stabiliser; $F$ = two edges at $v$ moves the tuple and moves two components. Row D: (1) by
Lemma 4 applied to $p$ itself (its own components are the $\{x_m\}$); (2) by the Consequence,
with singleton points of dimensions $0..d-1$. Row E: (1) by Lemma 4 ($\nu_C$ has one component,
moved iff $\nu_C$ moves); (2): singleton points occur of dimensions $d$ (in tuples) and
$0..d-1$. Row F: one component; singleton points of dimensions $0..d-1$. Row F': two components
$\{a\},\{b\}$ both moved by a flip with odd intersection with each half, which moves the pair.
Row T: for $k\ge2$, a flip with odd intersection with exactly two blocks moves two components and
the tuple; singleton points of dimensions $0..d$. Row G: Lemma 2, Lemma 3, and Lemma 4 for $\tau_v$
and leaf tuples. Row I: these are flip-invariant (they are built from pairs $e^*$, stars, blocks
and ordinals, or are 2-sets of the two points or of both split elements of one parity class,
which flips permute); Lemma 1. The rows cover every active object: A-07 §5.2 lists them, A-10 §3.5
adds EA0 and one mode constant; the script finds no active object outside these rows. $\square$

**Corollary.** The CFI-symmetric activated sets are $\emptyset$, edge atoms, $\tau_v$, $\nu_C$
($\dim C=1$), points of dimension $\le1$, split elements of dimension 1 and 2. The largest CFI-support
among them is $\max(n,\,2(n-1),\,4)=2(n-1)$ for $n\ge3$, attained by $\nu_C$ with $\dim C=1$ (and,
at $n=3$, also by split elements of dimension 2). By Lemma 65, each has
$s(\mu)\le|\sup_{\mathrm{CFI}}(\mu)|+n\le3n-2$.

## 4. Def 19, tested

**The clause** (arXiv p. 15, quoted in §1): "(and this set $\mu$ is necessary for deciding the
CFI-query)". Three readings in the sources:
- **(R1) support reading.** MFCS p. 73:8; the thesis's example on p. 148; and the use in the proof
  of Thm 31 (p. 21): the CFI-symmetric $\mu_n$ has smallest $\mathrm{Aut}(\mathfrak G^S_n)$-support
  $\Omega(f(n))$, the bound of Thm 29.
- **(R2) counterfactual reading.** arXiv gloss, p. 15: $\Pi$ could not succeed without activating
  $\mu$. The thesis calls the clause "not very precise" (p. 148).
- In every reading, Def 19 asks for the set to exist "on every input".

**Test under (R1).** Over hypercubes $f(n)=\Theta(\mathrm{tw}_n/n)=\Theta(2^n/n^{1.5})$ (Thm 67,
Lemma 64 as read in H-01). By the Corollary, every CFI-symmetric set that $\Pi_{\mathrm{lit}}$
activates on any input over $Q_n$ has $s(\mu)\le3n-2$. Since $3n-2=o(2^n/n^{1.5})$, no sequence
$(\mu_n)$ of activated CFI-symmetric sets has $s(\mu_n)\in\Omega(f(n))$. **So $\Pi_{\mathrm{lit}}$
is not CFI-symmetric under (R1).** Proved for all $n$ given §3 (derived), with the bound on $s$
from Lemma 65 (sourced, read in full, not re-proved here).

**Test under (R2).** Not a mathematical condition as written, so I do not decide it. Observations:
$\tau_v$ and $\emptyset$ are activated on every input and are CFI-symmetric; after step M5 the
input enters the run only through the $\tau_v$ (my reading of the program text of A-07 §4: modes
M6 to M14 do not use $N$; not re-checked line by line). If "necessary" may be read
as "the run builds its result from it", $\tau_v$ would qualify and Def 19 would hold literally.
Under that reading the proof of Thm 31 fails at its first sentence for this program: the set it
calls "the CFI-symmetric h.f. set with large support" does not exist. So (R2), read this way,
does not make Thm 31's conclusion follow; it makes Thm 31 unproved for such programs, not false.

**Super-symmetry** (Def 9; Def 19 second sentence; Thms 1, 67): every activated set except GV has
flip orbit at most $2^n$; GV has $2^{2^n-1}$. Not needed for the verdict.

**Which hypotheses fail, where.**
- Thm 31 (p. 21): its premise "there exists a CFI-symmetric CPT-program $\Pi$ that decides the
  CFI-query on all $\mathfrak G^S_n$". $\Pi_{\mathrm{lit}}$ does not meet it under (R1). The
  other hypotheses (homogeneity $f(n)$, support gap $g(n)$) concern the structures, not the
  program; they are not what fails here and were not checked.
- Thm 1 (p. 3) and Thm 67 (p. 46): "super-symmetric and CFI-symmetric"; the CFI-symmetric part
  fails in the same way.
- On which objects: every activated set whose support could be large. A candidate $\mu_n$ needs
  $|\sup_{\mathrm{CFI}}(\mu_n)|\ge s(\mu_n)-n$ (Lemma 65), so large CFI-support. The activated sets
  with $|\sup_{\mathrm{CFI}}|>2(n-1)$ are: $\nu_C$ with $\dim C\ge2$ (rows E: (2) fails), points of
  blocks of dimension $\ge2$ (row D: (1) fails for even $d$, (2) for $d\ge3$), split elements of
  dimension $\ge3$ (row F: (2) fails), pairs and tuples (rows F', T: (1) fails, and (2) for large
  $d$), and GV (row G: (1) fails). At every $n\ge3$.
- Not checked: whether Thm 29's large-support set is one of these in the sense of
  $s(\mu)$ (only $|\sup_{\mathrm{CFI}}|$ was computed). The verdict does not need it.

**Why this is consistent.** Thm 31 and Thm 67 are implications; their premise fails for
$\Pi_{\mathrm{lit}}$, so they say nothing about it. Thm 2 and Thm 68 are statements about XOR
circuits and are untouched. Thm 29, if true, says some activated set has large support; the
program does activate sets of CFI-support up to $2^{n-1}$ ($\nu_C$ with $\dim C=n-1$, points of the
$(n-1)$-dimensional blocks) and $|E|$ (GV), but none of them is CFI-symmetric. The mechanism is the
one A-04 §4 names: a point of a $d$-dimensional block is the union of its $d$ split elements,
which flip together; for even $d$ their number is even, so the parity rule of Def 17 fails at the
point, and every larger object contains such points.

**§5.1a of the ranking.** The branch "some activated set is CFI-symmetric with large support"
does not occur. So Thm 21 gives no circuit from this program with the parameters of Thm 67, and
there is nothing to square with Thm 2. The other branch applies: the program activates no set of
the kind Def 19 asks for in the MFCS reading, and the thesis's conjecture (no CFI-symmetric
algorithm decides the query over hypercubes, p. 25, as relayed in H-04) is neither supported nor
refuted by this program. For the small CFI-symmetric sets, Thm 21 gives circuits $C(\mu)$ with
sensitivity $|\sup_{\mathrm{CFI}}(\mu)|\le2(n-1)$ (item 3); this is far below Thm 67's item 3.

## 5. Computation

`checks/H-06_def17_on_program.py`, run with `python3 -I`; log `checks/H-06_def17_on_program.log`
($n=3,4,5,6$, one even and one odd input each; 38 s), and `checks/H-06_def17_on_program_n7.log`
($n=7$, one even and one odd input; 10.5 min). It imports, unchanged, the A-10 generator and
the state machine RunLit (md5 of the three reference files printed in the log), records every
fired update, applies $\Phi$, and computes for every object in the transitive closure, exactly:
the flip stabiliser (as a subspace of $\mathbb F_2^E$), a canonical form of the flip orbit (so the
components $\mathcal C(x)$ are exact), $\sup_{\mathrm{CFI}}$, (i), (ii), (1), (2). Where a
"moved components" count is not linear, it enumerates the finite quotient (never needed more than
$2^{20}$ points; 0 cases undecided).

Results, every input: the output is right; every active object lies in a row of §3; every row
agrees with Theorem H6 in every object (0 mismatches); $\sup(\tau_v)=E(v)$ and
$\sup(\nu_C)=\delta(C)$; the largest CFI-support among CFI-symmetric active objects is $2(n-1)$
($4,6,8,10,12$ for $n=3..7$), attained by $\nu_C$, $\dim C=1$; the largest among all active
objects is $|E|$ (GV); active objects $481/487$, $2249/2257$, $10091/10101$, $44399/44411$ (A-10's
counts plus the one mode constant), $190837/190851$ at $n=7$. Self-tests on random objects and flips: the image $\rho_F(x)$, rebuilt
and run through the same code, has the predicted orbit data (all pass), and condition (1)
re-evaluated by applying $\rho_F$ to $\mu$ and its components agrees (all pass).

Small cases prove nothing for all $n$; Theorem H6 carries the claim.

## 6. Not verified

- The list of active objects for all $n$ is A-07 §5.2 (ruled proved, as the dispatch says) and
  A-10 §3.5 (derived); I did not re-derive it. The script checks it for $n\le7$.
- Lemmas 2 and 3 rest on A-04 Lemma A and Lemma B and on A-07 Fact S, not re-proved.
- The atom convention A6 is the H-01 reading; without it, atoms inside one-atom components make
  every set containing atoms fail Def 17, and the verdict "not CFI-symmetric" only gets stronger.
- Lemma 65 (p. 46) was read with its proof, not checked step by step. Thm 29 and the hypercube
  value of $f(n)$ (Lemmas 62 to 64) are taken from the paper as relayed in H-01; not re-read.
- Whether Pago's "CPT" (one polynomial, BGS-logic, with counting) covers $\Pi_{\mathrm{lit}}$ as a
  BGS PTime program: A-10 Theorem A marks this transfer as not verified. The verdict here is about
  the program's objects and does not depend on it.
- (R2) is not decided.
- Symmetric bases (Def 56), Thms 32, 33: not touched (that is H-07).
