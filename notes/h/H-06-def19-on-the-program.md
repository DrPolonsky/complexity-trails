# H-06. Definition 19 of Pago 2023 on the sets that the program of A-07 activates

Builder note, 7 Dec 2026. First run; corrected in a second run after the audit
`ledger/2026-12-07-H-06-auditor-1.md` (verdict pass; minor defects m1 to m5, trivial t1 to t5).
The corrections are listed in §8. Issue: Case A of the ranking (`notes/h/H-04-ranking.md`, row
H-06 of §4.1, and §5.1a).

**Status.**
- §1: **sourced**, read depth per item.
- §3 (Lemmas 1 to 4, Theorem H6, Corollary) and the Def 19 verdict of §4: **derived**. The audit
  checked them step by step and found no gap; its table says the chair may rule them proved,
  given the inputs named below. No ruling seen.
- §4, Lemma 5 (the $\mathrm{Aut}$-support of points of $(n-2)$-dimensional blocks): **derived**
  in the second run, after the auditor's argument (audit E4), which is unaudited; not audited in
  this form.
- §5: **computed**, `checks/H-06_def17_on_program.py` ($n=3..7$; rerun by the auditor for
  $n=3..6$ and reproduced by independent code) and `checks/H-06_aut_support_points.py`
  ($n=4..6$, second run, not audited).

**What this note rests on.**
- The program $\Pi_{\mathrm{lit}}$ of A-10 §3.5 (A-07's program in Pago's convention). Its active
  objects are those of A-07 §5.2, plus EA0 (equal to EA) and one mode constant (A-10 §3.5, Cost).
- **Status of the hypercube theorem.** The Theorem of A-07, and Theorem A of A-10 with it, read on
  the board: derived, audited four times with no error found; the status "proved" is
  **suspended** by the chair's second ruling (`ledger/2026-12-07-A-07-chair-2.md`) until the
  quarter-set gluing lemma (A-04 §3.2) is written out and audited. The list of A-07 §5.2 rests on
  A-07 Lemma 7, which cites that lemma at mode M13b. So everything below that uses "the sets that
  $\Pi_{\mathrm{lit}}$ activates" for all $n$ carries the same condition. The computations of §5
  do not: they run the program.
- The objects of A-04 §3.2 (Lemma A, Lemma B; two audits, pass) and A-07 Fact S.
- The statement sheet H-01 (audited) for notation; its §11 A1 (CFI-symmetric $\Rightarrow$ flip
  orbit exactly 2) and A6 (atom convention).

## 0. Answer in brief

- **Def 17 on the activated sets** (derived for all $n\ge3$, given the inputs above; computed
  exactly for $n=3..7$). The CFI-symmetric sets that $\Pi_{\mathrm{lit}}$ activates are exactly:
  $\emptyset$; the edge atoms; the gadget sets $\tau_v$; the entries $\nu_C$ with $\dim C=1$; the
  points of blocks of dimension $\le1$; the split elements of blocks of dimension 1 and 2. Their
  CFI-supports have at most $2(n-1)$ edges, their $\mathrm{Aut}(\mathfrak G^S)$-supports at most
  $3n-2$ atoms. Every other activated set fails condition (1) or (2) of Def 17 (table of §3).
- **Def 19.** The clause, as the arXiv text has it (p. 15): "(and this set $\mu$ is necessary for
  deciding the CFI-query)". The texts decide its operative content: the set must have the
  support size of Thm 29 (MFCS p. 73:8; arXiv p. 15; thesis p. 148; the proofs of arXiv Thm 31,
  p. 22, and thesis Thm 8.5.2, p. 158; §4). In that reading $\Pi_{\mathrm{lit}}$ is **not**
  CFI-symmetric: $3n-2$ is far below the $\Omega(2^n/n^{1.5})$ that Thm 67 needs.
- **Which hypothesis fails.** The premise "there exists a CFI-symmetric CPT program" of Thm 31,
  and the CFI-symmetric half of "super-symmetric and CFI-symmetric" in Thms 1 and 67. The
  activated sets of large $\mathrm{Aut}$-support (for instance the points of blocks of dimension
  $n-2$, Lemma 5) all fail Def 17. So these theorems say nothing about this program.
- **Consistency.** No lower-bound statement of the paper or the dissertation has hypotheses that
  the program meets and a conclusion that the program contradicts (§6). Thm 29's conclusion
  holds for the program (Lemma 5). No activated CFI-symmetric set has large support, so the branch
  of H-04 §5.1a in which Thm 21 would produce circuits facing Thm 2 does not arise.
- **Two remarks on earlier notes** (§7): A-04 §4 and H-04 §2.9 say condition (2) fails for entries
  of dimension $\ge3$; that is true, and it fails already at dimension 2 (a sharpening). A-04 §3.2
  says every flip orbit is at most $2^n$; read as covering the preprocessing objects of A-07, it
  fails for the stored set GV.

## 1. Sources, read in full text

Pago 2023, arXiv 2302.05426v1 (identifier as resolved in H-01 §0; the auditor matched the title
page; not re-resolved here). Local PDF and TeX source in `sources/pdf/`. Pages are the PDF page
headers (XX:$p$), located in the text extracted with Ghostscript; TeX read for the same passages.

| Item | Page | Read |
| --- | --- | --- |
| tc: least transitive set with $x\in\mathrm{tc}(x)$; activated sets: union of $\mathrm{tc}$ of the stages; Prop 3 | pp. 6–7 | full text |
| §3.1 flips, $\mathrm{Aut}(\mathfrak G)$; §3.2 orbits, stabilisers, Lemmas 7, 8, Def 9, Lemma 10, Def 11, Lemma 12, Def 13, Lemma 14, Cor 15; atoms $v^X$ replaced by their neighbourhoods (p. 10) | pp. 9–13 | full text (TeX) |
| §4: $\sim_E$, $\mathcal C(x)$, Example 16, **Def 17**, Lemma 18 | pp. 13–15 | full text |
| **Def 19** and the paragraph after it | p. 15 | full text |
| Thm 21, Lemmas 22–28 with proofs; Thm 29 (p. 20); Def 30; **Thm 31** (statement p. 21, **proof p. 22**) | pp. 17–22 | full text (TeX) |
| Thm 32, Thm 33 | pp. 22–23 | statements only |
| **Lemma 65** (statement **p. 45**, proof p. 46), Cor 66 with proof, Thm 67 | pp. 45–46 | full text |
| Thm 1, Thm 2 and the text between them | pp. 3–4 | full text |

Pago 2023, MFCS (doi 10.4230/LIPIcs.MFCS.2023.73; local PDF): Def 10 and the paragraph after it
(p. 73:8), Thm 16 and the paragraph after it (p. 73:12). Full text of those passages.

Pago, dissertation (doi 10.18154/RWTH-2023-08153; local PDF; printed page = PDF page). Full text:
pp. 146–149 (Example 8.2.1, Def 8.2.2, Lemma 8.2.3, **Def 8.2.4** and the two paragraphs after
it); p. 25 (the conjecture); p. 158 (the sentence of the proof of Thm 8.5.2 that names "the
CFI-symmetric h.f. set with large support"); statements of Thm 3.2.2 (p. 49), Thm 6.2.7 (p. 110),
Thm 6.2.8 (p. 111), Thm 7.0.2 and Cor 7.0.3 (p. 114), Thm 10.0.1 (p. 216). Located but not read
by me, content as the audit reports it (audit E1, E4): Thm 7.0.4 (p. 114 f.), Thm 8.0.1 (p. 140),
Thm 8.5.2 (p. 157), Thm 8.6.2 (p. 160), Thm 9.1.5 (p. 197), Thm 9.2.1 (p. 199).

**The texts, in my words, with the exact clause quoted.**
- Def 17 (pp. 14–15). For $\mu\in\mathrm{HF}(\widehat E)$, $x\in\mathrm{tc}(\mu)$ and a component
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
- MFCS, after Def 10 (p. 73:8): "To be precise, $\mu$ must also have sufficient support size in
  order to enable the program to decide the CFI-query", with the bound of MFCS Thm 16.
- Thesis Def 8.2.4 (p. 148): the same definition; the clause "is not very precise", and "we mean
  that if $\Pi$ did not activate $\mu$, then it would not be able to define the CFI-query, for
  example because $\mu$ is the only set with sufficient support activated by $\Pi$".
- Thm 31, proof (p. 22): "Let $\mu_n$ denote the CFI-symmetric h.f. set with large support that
  $\Pi$ activates"; Thm 29 is then cited for $s(\mu_n)\in\Omega(f(n))$. The thesis proof of
  Thm 8.5.2 (p. 158) has the same sentence, citing Thm 6.2.7.
- Lemma 65 (p. 45; proof p. 46): a smallest CFI-support $S$ of $\mu$ gives an
  $\mathrm{Aut}(\mathfrak H^i_n)$-support of size $\le|S|+n$.
- Thm 67 (p. 46): **if** a super-symmetric **and** CFI-symmetric CPT program decides the CFI query
  on all hypercube CFI structures, **then** there are XOR circuits with polynomially many gates,
  polynomial orbit, sensitivity $\Omega(2^n/n^{1.5})$, and **unrestricted** fan-in dimension
  $O(n)$. It is Thm 31 with $f(n)=\Theta(\mathrm{tw}_n/n)$, $g=O(1)$, and item 5 through
  super-symmetry.
- Thesis p. 25: the author conjectures that the CFI query over hypercubes is not definable by a
  CFI-symmetric algorithm.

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
  atoms count as CFI-symmetric. Without it, the only CFI-symmetric active set is $\emptyset$
  (audit E5, computed), so every verdict below of the form "not CFI-symmetric" stands.
- **Supports.** $\sup_{\mathrm{CFI}}(\mu)$: the least set of edges whose complement's flips fix
  $\mu$ (Def 11, 13). $s(\mu)$: the size of a smallest set $T$ of atoms of $\mathfrak G^S$ such
  that every automorphism of $\mathfrak G^S$ that fixes $T$ pointwise fixes $\mu$ (Def 30, as
  used in the proof of Lemma 65).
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
  $F\mapsto|F\cap E(v)|$ span a space of dimension $|V|-1$ ($Q_n$ is connected).
So $\sup_{\mathrm{CFI}}$ is: $\beta$ for points, split elements and pairs; $\delta(C)$ for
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

**Theorem H6 (derived; all $n\ge3$; given the inputs named at the top).** For the activated
objects of $\Pi_{\mathrm{lit}}$, mapped by $\Phi$:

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
and leaf tuples. Row I: these are flip-invariant. They are built from pairs $e^*$, stars, blocks
and ordinals; or they are pts$(\beta)$, the 2-set of both points of $\beta$, or se$(\beta)$, the set
of all $2d$ split elements of $\beta$, both of which every flip maps onto themselves. Lemma 1
applies. The rows cover every active object: A-07 §5.2 lists them, A-10 §3.5 adds EA0 and one mode
constant; the script finds no active object outside these rows. $\square$

**Corollary.** The CFI-symmetric activated sets are $\emptyset$, edge atoms, $\tau_v$, $\nu_C$
($\dim C=1$), points of dimension $\le1$, split elements of dimension 1 and 2. The largest CFI-support
among them is $\max(n,\,2(n-1),\,4)=2(n-1)$ for $n\ge3$, attained by $\nu_C$ with $\dim C=1$ (and,
at $n=3$, also by split elements of dimension 2). By Lemma 65 (p. 45), each has
$s(\mu)\le|\sup_{\mathrm{CFI}}(\mu)|+n\le3n-2$.

## 4. Def 19, tested

**The clause** (arXiv p. 15, quoted in §1): "(and this set $\mu$ is necessary for deciding the
CFI-query)". Two readings can be put on it:
- **(R1) support reading:** the CFI-symmetric $\mu_n$ has smallest
  $\mathrm{Aut}(\mathfrak G^S_n)$-support $\Omega(f(n))$, the bound of Thm 29.
- **(R2) causal reading:** $\Pi$ could not succeed without activating $\mu$, with no support
  condition.

**The texts decide for (R1).** (Recorded as undecided in the first run; audit m2, E2.)
- MFCS p. 73:8 gives the precise form: "To be precise, $\mu$ must also have sufficient support
  size", with MFCS Thm 16.
- arXiv p. 15 and thesis p. 148 justify the clause by the support bound (Thm 29; thesis
  Thm 6.2.7). The thesis calls the clause "not very precise" and gives the support case as its
  example.
- The proofs use exactly (R1): arXiv Thm 31, p. 22, and thesis Thm 8.5.2, p. 158, both start from
  "the CFI-symmetric h.f. set with large support".
- The thesis conjecture of p. 25 (no CFI-symmetric algorithm over hypercubes) only makes sense
  under (R1): under (R2), $\Pi_{\mathrm{lit}}$ would refute it through $\tau_v$ (next item).

What would turn on (R2), if someone insisted on it (audit E2, checked by me against the texts):
(a) the label "CFI-symmetric" would apply to $\Pi_{\mathrm{lit}}$ through $\tau_v$ (and
"super-symmetric", since $\tau_v$ has flip orbit 2); (b) the proofs of Thms 31 and 67 would fail
at their first sentence for this program; (c) their conclusions would then be unproved existence
claims about XOR circuits, which no theorem of either text refutes (§6); (d) the thesis p. 25
conjecture would be false, given the hypercube theorem of A-07 / A-10, whose status is "derived;
proved suspended". No proved statement turns on (R2).

**Test under (R1).** Over hypercubes $f(n)=\Theta(\mathrm{tw}_n/n)=\Theta(2^n/n^{1.5})$ (Thm 67,
Lemmas 62, 64 as relayed in H-01). By the Corollary of §3, every CFI-symmetric set that
$\Pi_{\mathrm{lit}}$ activates on an input over $Q_n$ has $s(\mu)\le3n-2=o(2^n/n^{1.5})$. So no
sequence $(\mu_n)$ of activated CFI-symmetric sets has $s(\mu_n)\in\Omega(f(n))$, and
**$\Pi_{\mathrm{lit}}$ is not CFI-symmetric in the sense of Def 19.** Derived for all $n$, given
§3 and Lemma 65 (read with its proof; the auditor checked the proof step by step).

**Scope of the verdict** (audit m4). It is proved for $\Pi_{\mathrm{lit}}$ as a PTime program of
BGS 1999 §5.1, with BGS's active objects. Pago's notion of CPT is a BGS-logic program with one
polynomial and his own count of activated sets (p. 6); A-10 marks the transfer of
$\Pi_{\mathrm{lit}}$ to that form as not verified. Whether such a translation activates a further
CFI-symmetric set of large support is **not shown**. (A plausible reason it would not, from the
audit: stage encodings carry nonempty flip-invariant labels, which fail (2) by Lemma 1. Not
checked.)

**Super-symmetry** (Def 9; Def 19 second sentence; Thms 1, 67): every activated set except GV has
flip orbit at most $2^n$; GV has $2^{2^n-1}$. Not needed for the verdict.

**Which hypotheses fail, where.**
- Thm 31 (p. 21): the premise "there exists a CFI-symmetric CPT-program $\Pi$ that decides the
  CFI-query on all $\mathfrak G^S_n$". The other hypotheses (homogeneity, support gap) concern
  the structures, not the program; they are not what fails here and were not checked.
- Thm 1 (p. 3) and Thm 67 (p. 46): "super-symmetric and CFI-symmetric"; the CFI-symmetric part
  fails in the same way.
- On which objects: every activated set whose $\mathrm{Aut}$-support could be large. A candidate
  needs $|\sup_{\mathrm{CFI}}|\ge s-n$ (Lemma 65). The activated sets with
  $|\sup_{\mathrm{CFI}}|>2(n-1)$ are among: $\nu_C$ with $\dim C\ge2$ (row E: (2) fails); points
  of blocks of dimension $\ge2$ (row D: (1) fails for even $d$, (2) for $d\ge3$); split elements
  of dimension $\ge3$ (row F: (2) fails); pairs and tuples (rows F', T: (1) fails, and (2) for
  larger $d$); GV (row G: (1) fails). None is CFI-symmetric, at any $n\ge3$.

**Lemma 5 (large $\mathrm{Aut}$-support; derived in the second run, after the auditor's argument
in audit E4, which is unaudited).** Let $n\ge4$ and let $p$ be a point of a block
$\beta=E_j(S_0)$ with $\dim S_0=n-2$; let $i$ be the other direction outside $D(S_0)$, and take
$S_0$ to be the face with $x_j=0$. Then $2^{n-2}\le s(p)\le2^{n-2}+n$, and $p$ is not
CFI-symmetric. These points are activated on every input.
*Proof.*
1. For $x\in S_0$ let $Z_x$ be the 4-cycle $x,\ x+e_j,\ x+e_j+e_i,\ x+e_i$. Its vertex set is
   $\{x,x+e_i,x+e_j,x+e_i+e_j\}$. As $x$ runs over $S_0$ these sets are disjoint and cover $V$:
   $S_0$ fixes the coordinates $i,j$ (to $a_i$ and 0), and the four sets
   $S_0,S_0+e_i,S_0+e_j,S_0+e_i+e_j$ are the four ways to fix them. So the $2^{n-2}$ cycles are
   pairwise vertex-disjoint, hence edge-disjoint.
2. $Z_x\cap\beta=\{\{x,x+e_j\}\}$: its other $j$-edge $\{x+e_i,x+e_i+e_j\}$ has no end in $S_0$ or
   $S_0+e_j$, so it is not in $\beta=E_j(S_0)$; its other two edges have direction $i\ne j$.
3. $Z_x$ is a cycle, so $\rho_{Z_x}\in\mathrm{Aut}_{\mathrm{CFI}}(\mathfrak G^S)$ (p. 9), and it moves
   $p$ because $|Z_x\cap\beta|=1$ is odd (Lemma 2).
4. The automorphism $\rho_{Z_x}$ fixes an edge atom $e_b$ iff $e\notin Z_x$, and a gadget atom
   $v^X$ iff $Z_x\cap E(v)=\emptyset$ (p. 9: $\rho_F(v^X)=v^{X\triangle(F\cap E(v))}$), that is,
   iff $v$ is not a vertex of $Z_x$. By item 1, each atom of a set $T$ rules out at most one of
   the $2^{n-2}$ cycles. If $|T|<2^{n-2}$, some $\rho_{Z_x}$ fixes $T$ pointwise and moves $p$, so
   $T$ is not a support. Hence $s(p)\ge2^{n-2}$.
5. Upper bound: $\sup_{\mathrm{CFI}}(p)=\beta$ (Lemma 2), so $s(p)\le2^{n-2}+n$ by Lemma 65.
6. Not CFI-symmetric: row D with $d=n-2\ge2$.
7. Activated: the points of every block are stored at mode M13b (A-07 schedule). $\square$
The auditor's version counts pinned edges and gets $s(p)\ge2^{n-2}/n$; item 1 (vertex-disjointness)
gives the factor $n$ back. Either bound is $\Omega(2^n/n^{1.5})$. Computed for $n=4,5,6$ (§5).

**Why the first run's examples were wrong** (audit m1). The first run named $\nu_C$ with
$\dim C=n-1$, the points of the $(n-1)$-dimensional blocks, and GV as Thm 29's large-support sets.
They have large CFI-support but small $\mathrm{Aut}$-support. $\delta(C)$ for $\dim C=n-1$ is a
whole direction class, which is a cut; every cycle flip meets it evenly and fixes these sets; an
automorphism that fixes a star pointwise has trivial base part (proof of Lemma 65), so $s\le n$.
GV is the set of all gadget vertices, invariant under $\mathrm{Aut}(\mathfrak G^S)$, so $s=0$.

**Why this is consistent.** Thm 31 and Thm 67 are implications whose premise fails for
$\Pi_{\mathrm{lit}}$, so they say nothing about it. Thm 29, if true, says that some activated set
has large support; the points of Lemma 5 are such sets, and they are not CFI-symmetric. The
mechanism is the one A-04 §4 names: a point of a $d$-dimensional block is the union of its $d$
split elements, which flip together; for even $d$ their number is even, so the parity rule of
Def 17 fails at the point, and every larger object contains such points.

**H-04 §5.1a.** The branch "some activated set is CFI-symmetric with large support" does not
occur. So Thm 21 gives no circuit from this program with the parameters of Thm 67, and there is
nothing to square with Thm 2. The other branch applies: the program activates no set of the kind
Def 19 asks for. For the small CFI-symmetric sets, Thm 21 gives circuits $C(\mu)$ with sensitivity
$|\sup_{\mathrm{CFI}}(\mu)|\le2(n-1)$ (item 3), far below Thm 67's item 3. The thesis p. 25
conjecture is about CFI-symmetric algorithms in the (R1) sense; this program is not one, so the
program neither supports nor refutes it.

## 5. Computation

**Def 17 on every active object.** `checks/H-06_def17_on_program.py`, run with `python3 -I`; log
`checks/H-06_def17_on_program.log` ($n=3..6$, one even and one odd input each; 38 s) and
`checks/H-06_def17_on_program_n7.log` ($n=7$; 10.5 min). It imports, unchanged, the A-10 generator
and the state machine RunLit (md5 of the three reference files in the log), records every fired
update, applies $\Phi$, and computes for every object in the transitive closure, exactly: the flip
stabiliser (as a subspace of $\mathbb F_2^E$), a canonical form of the flip orbit (so the
components $\mathcal C(x)$ are exact), $\sup_{\mathrm{CFI}}$, (i), (ii), (1), (2). Where a "moved
components" count is not linear, it enumerates the finite quotient (0 cases undecided).
Results, every input: the output is right; every active object lies in a row of §3; every row
agrees with Theorem H6 in every object (0 mismatches); $\sup(\tau_v)=E(v)$ and
$\sup(\nu_C)=\delta(C)$; the largest CFI-support among CFI-symmetric active objects is $2(n-1)$
($4,6,8,10,12$ for $n=3..7$), attained by $\nu_C$, $\dim C=1$; the largest among all active
objects is $|E|$ (GV); active objects $481/487$, $2249/2257$, $10091/10101$, $44399/44411$,
$190837/190851$ (A-10's counts plus the one mode constant). Self-tests on random flips all pass.
The header count "objects ... examined (with tc and test images)" depends on the hash order of the
random test objects and does not reproduce across reruns (audit t2); every verdict reproduces. The
auditor's independent code (`checks/audit_H-06_def17_independent.py`) agrees row by row for
$n=3..6$, and brute force agrees object by object at $n=3,4$.

**Lemma 5.** `checks/H-06_aut_support_points.py`, log `checks/H-06_aut_support_points.log`
($n=4,5,6$, one even and one odd input each; 32 s; second run, not audited). It runs RunLit
unchanged and takes every activated point of every block of dimension $n-2$ (48, 80, 120 points).
For each: (A) $\sup_{\mathrm{CFI}}(p)=\beta$; (B) the $2^{n-2}$ cycles $Z_x$ partition $V$, are
edge-disjoint, have even degrees and meet $\beta$ in one edge each; (C) every $\rho_{Z_x}$, applied
to the object, moves $p$; (D) for three atom sets $T$ of size $2^{n-2}-1$ (random; random gadget
atoms; one gadget atom in each of $2^{n-2}-1$ cycles) some $\rho_{Z_x}$, applied to the atoms of
the input, is an automorphism that fixes every atom of $T$ and moves $p$; (E) $p$ is not
CFI-symmetric, with (1), (2) as row D. All checks pass for every point. The exact value of $s(p)$
was not computed; only $2^{n-2}\le s(p)\le2^{n-2}+n$ is claimed.

Small cases prove nothing for all $n$; Theorem H6 and Lemma 5 carry the claims.

## 6. What the program does and does not contradict

Each lower-bound statement of the paper and of the dissertation, with what holds for
$\Pi_{\mathrm{lit}}$. The finding in each row is the audit's (E4), checked by me where stated.
"The program decides the query" means the Theorem of A-07 / Theorem A of A-10: derived, "proved"
suspended (chair's second ruling).

| Statement | What it says | For $\Pi_{\mathrm{lit}}$ |
| --- | --- | --- |
| arXiv Thm 1 (p. 3), Thm 31 (p. 21), Thm 67 (p. 46); thesis Thms 8.0.1, 8.5.2, 9.1.5 | a CFI-symmetric (and for Thms 1, 67 super-symmetric) program yields XOR circuits with polynomial orbit, fan-in dimension $O(\log N)$, sensitivity $\Omega(f/g)$ | premise not met in the reading the texts fix (§4); the theorems make no claim about this program |
| arXiv Thm 2 (p. 4), Thm 68 (p. 48), Cor 69; thesis Thm 9.2.1 | no symmetric XOR circuits over $Q_n$ with orbit exactly 1, orbit-wise child and parent bounds $O(\log N)$, and the stated sensitivity | statements about circuits only; the program yields no such circuit, and the texts know no implication from the conclusions of Thms 1, 31, 67 to these hypotheses (p. 4); no conflict |
| arXiv Thms 32, 33 (pp. 22–23); thesis Thm 8.6.2 | the analogue under symmetric bases (Def 56), sensitivity $\Omega(f/(g\log N))$ | not examined here (H-07); its conclusion is again an existence claim that Thm 2 does not touch |
| arXiv Thm 29 (p. 20); thesis Thm 6.2.7 (p. 110) | a program that distinguishes the structures activates a set with $s=\Omega(f(n))$ | hypotheses met (given the hypercube theorem and the homogeneity of Lemma 64, not checked here); conclusion holds: the points of Lemma 5 |
| thesis Thm 7.0.2, Cor 7.0.3 (p. 114), Thm 7.0.4 | on input $H_n$, no CPT program activates an ordered partition of $\{0,1\}^n$ into parts of size $O(n)$; the preorder algorithm of Pakusa, Schalthöfer, Selman fails over hypercubes even with preprocessing | the program activates no such object; it could not, since $\mathrm{Aut}(\mathfrak G^S)$ maps onto $\mathrm{Aut}(Q_n)\supseteq\mathrm{Sym}_n$ and active objects are closed under it (Prop 3, p. 7), which with Thm 7.0.4 would exceed the bound $20N^2$ (audit E4; not re-checked by me); Cor 7.0.3 concerns another algorithm |
| thesis Thm 6.2.8 (p. 111) | no CPT program whose activated sets have rank $o(\log n/\log\log n)$ defines the parity query on preordered CFI graphs | not about hypercubes; the program's rank is $\Theta(\log N)$ (A-04), above that bound anyway |
| thesis Thm 3.2.2 (p. 49) | parity of the size of a set, and perfect matching, are not in CPT without counting | not about CFI graphs |
| thesis Thm 10.0.1 (p. 216) | if CPT distinguishes a class, degree-3 extended polynomial calculus has polynomial refutations | hypotheses met if the transfer of A-10 to Pago's CPT holds (not verified); its conclusion is not contradicted by anything in either text |

So no statement in either text has hypotheses that the program meets and a conclusion that the
program contradicts.

## 7. Two remarks on earlier notes (audit m5)

- A-04 §4 (and H-04 §2.9, which relays it) says condition (2) of Def 17 fails for every entry
  $\nu_C$ with $\dim C\ge3$. That is true. It also fails at $\dim C=2$, at the tuple component
  $\{q_j\}$ with $q_j$ a point of dimension 2 (row E), and it holds at $\dim C\le1$. This is a
  sharpening, not a correction.
- A-04 §3.2, orbit paragraph, says: "Every flip orbit is at most $2^n\le N$, so all objects are
  still super-symmetric in the sense of Pago Def 9". For the objects of the scheme (entries,
  points, split elements, pairs, tuples, leaf tuples) this holds. Read as covering also the
  preprocessing objects that A-07 activates, as the [A-07] edits of A-04 suggest, it fails: the
  stored set GV has flip orbit $2^{2^n-1}$ (Lemma 2, row G), and the family GV is not
  super-symmetric in the sense of Def 9.
Neither file was edited here; they belong to other notes.

## 8. Not verified

- The list of active objects for all $n$: A-07 §5.2 and A-10 §3.5, taken as stated; it rests on
  A-07 Lemma 7 and through it on the quarter-set gluing lemma, which the chair's second ruling
  says is not yet written out. Checked by the script for $n\le7$.
- Lemmas 2 and 3 rest on A-04 Lemmas A and B and on A-07 Fact S, not re-proved.
- Lemma 5 was written in the second run and is not audited; the auditor's weaker version (E4) is also
  unaudited.
- Thm 29 and the hypercube value $f(n)=\Theta(2^n/n^{1.5})$ (Lemmas 62 to 64): as relayed by H-01,
  not re-read.
- The transfer of $\Pi_{\mathrm{lit}}$ to Pago's form of CPT: not shown (§4, scope).
- Thesis Thms 7.0.4, 8.0.1, 8.5.2 (statement), 8.6.2, 9.1.5, 9.2.1: located, content as the audit
  reports; not read by me. The row on Thm 7.0.2 relays the audit's argument.
- Symmetric bases (Def 56), Thms 32, 33: not touched (H-07).

## 9. Changes after the audit

- m1: §4 "Why this is consistent" no longer names $\nu_C$ ($\dim C=n-1$), the $(n-1)$-dimensional
  points and GV as large-support sets; it explains why their $\mathrm{Aut}$-support is small and
  gives Lemma 5 (points of $(n-2)$-dimensional blocks, $2^{n-2}\le s(p)\le2^{n-2}+n$; derived, the
  auditor's argument sharpened by vertex-disjointness), computed for $n=4,5,6$.
- m2: §0 and §4: the texts decide the reading (R1), with pages; what would turn on (R2) is listed,
  including the thesis p. 25 conjecture.
- m3: pages: proof of Thm 31 p. 22; Lemma 65 stated p. 45, proved p. 46.
- m4: §4 "Scope of the verdict": proved for $\Pi_{\mathrm{lit}}$ as a BGS PTime program; the
  transfer to Pago's CPT is marked not shown.
- m5: §7 words remark (a) as a sharpening and remark (b) as scoped to the reading that covers the
  preprocessing objects, quoting A-04 §3.2.
- t1: the list in §4 says "are among". t2: §5 notes the non-reproducible header count. t3: the
  identifiers are taken from H-01 and A-04 and matched by the auditor to the title pages; not
  re-resolved here. t4: row I's proof now describes se$(\beta)$ and pts$(\beta)$ correctly. t5: the
  Thm 67 bullet of §1 states super-symmetry and the unrestricted fan-in item.
- Added: §6, "What the program does and does not contradict".
- Added: the status of the hypercube theorem after the chair's second ruling (top of the note,
  §4, §6, §8).
