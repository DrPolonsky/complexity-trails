# K-35b: arena GA-1 (separated messages), small cases

Issue K-35, second run (run 379, 14 Dec 2026), on the request of
`notes/k/game/G2-excluder.md`, part 6. Status of every number below: computed (programs
and logs in `checks/`, named at each place), unless marked "derived" (an argument made
here, not audited) or "bound". Nothing here is audited. The lemmas GA1-A and GA1-B are
tested here, not used.

**Scope** (added in run 383). One pair per orbit of the group of section 3 is run; the
values of the other pairs of an orbit rest on the claim of section 3 (derived). Exact in
both modes: all 13 orbits of $(2,2)$ (all 196 pairs run), all 89 orbits of $(3,2)$, 44 of
the 59 orbits of $(2,3)$. Not decided in at least one mode: 15 orbits of $(2,3)$, with
computed bounds (section 4.3); among them 7 in which a saving of 1 is open. Not run:
$(3,3)$. Every verdict below holds only on the orbits it names. The repair of run 383
(audit `ledger/2026-12-14-K-35-auditor-2.md`, defects D1 to D9) changed no value and no
class. It added seven checked trees (D1), removed one wrong argument (D2), reworded one
step of the normalisation (D8), and narrowed or corrected the claims named there; the
places it changed say so.

## 0. Conventions

- $\log=\log_2$. Formulas: De Morgan formulas, gates $\wedge,\vee$ of fan-in 2,
  literals at the leaves, no constants, non-uniform. $D(h)$ is the least depth in gates,
  $L(h)$ the least number of leaves (as in `notes/k/game/G2-excluder-annex.md`,
  section 0).
- Truth tables as integers: bit number $v$ of the integer $f$ is $f(a)$ with
  $v=\sum_i a_i2^i$; the same for $g$ on a row $x$, $v=\sum_j x_j2^j$. Rows and columns
  are numbered from 0. Example: $\wedge_2=8$, $\vee_2=14$, $\oplus_2=6$; on 3 bits
  $\wedge_3=128$, $\oplus_3=150$, $\mathrm{maj}_3=232$.
- A matrix $X\in\{0,1\}^{m\times n}$; $a=g(X)=(g(X_0),\dots,g(X_{m-1}))$,
  $F=f\diamond g$, $F(X)=f(a)$.

## 1. The arena, compared in its two texts

`notes/k/game/RULES.md`, section 8, GA-1: "Every message is a function of the
transcript and of either the speaker's vector of inner values alone or one row of the
speaker's matrix alone. The transcript fixes which." `G2-excluder.md`, part 0: a binary
tree; every inner node has a speaker and a type $\tau\in\{V,R_1,\dots,R_m\}$; the bit is
$\beta_u(a)$ or $\beta_u(X_k)$; a message of several bits is a chain of such nodes; the
cost is the depth.

Comparison (derived). The two texts state the same arena. (i) A message of several bits
that is a function of $a$ alone (or of $X_k$ alone) is a chain of one-bit nodes of the
same type, each bit a function of $a$ (of $X_k$) and of the transcript; the depth counts
the bits, as the cost of a message counts its bits. (ii) The rules say "the transcript
fixes which"; part 0 says "$\tau$ is a function of the node"; a node is a transcript.
(iii) Part 0 fixes the speaker by the node as well; in the rules the speaker of a
message is fixed by the transcript, as in every deterministic protocol. (iv) The
correctness asked: the rules (section 8) ask a design to be correct on all inputs and
let a lower bound use any family; part 0 takes the hard family $\mathcal H$ for its lower
bounds. Neither text narrows or widens the other. The only reading choice: a message of
$k$ bits counts $k$ in the depth in both texts; nothing in either text lets one node send
a symbol of more than two values.

The two numbers computed for each pair $(f,g)$:

- $c_{\rm all}(f,g)$: the least depth of a protocol of the arena that is legal on every
  pair $(X,Y)$ with $F(X)=1$, $F(Y)=0$;
- $c_{\mathcal H}(f,g)$: the least depth of a protocol of the arena that is legal on
  every pair of $\mathcal H=\{(X,Y): F(X)=1,\ F(Y)=0,\ \forall i\ (a_i=b_i\Rightarrow
  X_i=Y_i)\}$ (N47; `notes/k/K-27-anatomy-of-a-refuter.md`, 4.1, derived and audited).

Always $c_{\mathcal H}\le c_{\rm all}$. GA1-A and GA1-B are lower bounds on
$c_{\mathcal H}$.

## 2. The search space

**States.** Fix a protocol and a node $u$. The pairs that reach $u$ form a rectangle
$\mathcal A_u\times\mathcal B_u$ with $\mathcal A_u\subseteq F^{-1}(1)$,
$\mathcal B_u\subseteq F^{-1}(0)$ (each bit is a function of one player's input). At a
node of Alice of type $V$ with bit $\beta(a)$ the two children receive
$\mathcal A_u\cap\{\beta(g(X))=0\}$ and $\mathcal A_u\cap\{\beta(g(X))=1\}$: a partition of
$\mathcal A_u$ into two unions of classes of the relation "same $a$". Conversely every
such partition comes from some $\beta$. The same for type $R_k$ with the relation "same
row $k$", and for Bob. So the reachable sets of Alice are exactly the sets
$$\mathcal A(S,T_0,\dots,T_{m-1})=\{X:\ g(X)\in S,\ X_k\in T_k\ \forall k\},\qquad
S\subseteq f^{-1}(1),\ T_k\subseteq\{0,1\}^n,$$
that arise by repeated splitting (an intersection of two sets of this form has this
form). The same for Bob with $f^{-1}(0)$. (Derived.)

**Least cost.** Let $c(\mathcal A,\mathcal B)$ be the least depth of a tree of the arena
that is legal on the pairs of $\mathcal A\times\mathcal B$ (in mode $\mathcal H$: on the
pairs of $(\mathcal A\times\mathcal B)\cap\mathcal H$). Then $c=0$ iff some cell $(i,j)$
has $X_{ij}\ne Y_{ij}$ on all those pairs (or there are none); otherwise
$c=1+\min\max(c(\text{child}_0),c(\text{child}_1))$ over all partitions of the last
paragraph into two nonempty parts, of either player. Proof (derived): a tree of depth
$d$ legal on the rectangle has at its root a partition of that kind (a part may be empty
only if the root is useless, and then the nonempty child's subtree is a tree of depth
$<d$ for the same rectangle); its two subtrees are legal on the children. Conversely
two trees for the children and the root bit give a tree. By induction on $d$. The
least cost of the arena is $c$ at the root rectangle $F^{-1}(1)\times F^{-1}(0)$.

**Normalisation in mode $\mathcal H$** (derived). Delete from $\mathcal A$ every $X$
that has no $Y\in\mathcal B$ with $(X,Y)\in\mathcal H$, then from $\mathcal B$ every $Y$
with no partner left in $\mathcal A$, and repeat until nothing changes. The pairs of
$(\mathcal A\times\mathcal B)\cap\mathcal H$ are unchanged, and so are those below any
node (the rectangles there are subsets). Every partition of the large set restricts to a
partition of the small one, and every partition of the small one extends: a partition of
the small set by a bit $\beta(a)$ (or $\beta(X_k)$) is extended by the same $\beta$, so a
deleted input goes with the kept inputs of the same value of $a$ (or of $X_k$), and a
deleted input whose value no kept input has may go to either part (wording corrected in
run 383, defect D8 of `ledger/2026-12-14-K-35-auditor-2.md`). So $c$ is unchanged. A
shorter reason: the least depth depends only on the set of pairs that must be legal, and
normalisation does not change that set. The search normalises every state.

**Programs.**

- `checks/K-35b_arena.c` (method 1). States are $(\mathcal A,\mathcal B)$ as bit sets
  over the lists of Alice's and Bob's inputs. `solve(A,B,d)` decides $c\le d$ by the
  recursion above, with a table that keeps for every state met a lower and an upper
  bound on $c$ (both valid for every $d$, as $c$ depends on the state only). Iterative
  deepening from $d=0$ up to $D(f)+D(g)+1$. Every split is tried once: the part that holds
  the first value present goes to bit 0. Two stops end a pair as "not decided": the
  table at 3/4 of its entries, or a budget of calls of `solve` (environment variable
  `K35B_BUDGET`); the depths excluded before the stop are printed ("lb"). With
  `K35B_TOPFIRST` the depth $D(f)+D(g)$ is tried first, with its own budget; a tree
  found there is printed as an upper bound ("ub"). The table keeps only facts about a
  state that hold for every depth, so it stays valid across these phases.
- `checks/K-35b_second.py` (method 2). States are the tuples $(S,T_0,\dots,T_{m-1})$
  themselves; a bit of type $V$ splits $S$, of type $R_k$ splits $T_k$; no
  normalisation; the leaf test lists the pairs. A split of $S$ or $T_k$ may separate
  values that no input of the state has; then one child is empty (a leaf) and the other
  equals the parent: such a split never lowers the cost. So method 2 computes the same
  $c$ (derived). It shares no code with method 1.
- `checks/K-35b_eval.py`: an evaluator of written trees, sharing no code with either
  search. It runs a tree on every pair of the domain (all pairs, or $\mathcal H$), checks
  the answer at the leaf and checks the depth.
- `checks/K-35b_driver.py`: $D$ and $L$ of every function on 2 and 3 bits, by closure
  (depth) and by sizes (leaves); the orbits of section 3; it feeds method 1.

**Counts and sizes, stated before the runs.**

A side's state is fixed by $(S,T_0,\dots,T_{m-1})$ with $S\subseteq f^{-1}(c)$,
$|f^{-1}(c)|\le2^m-1$, and $T_k\subseteq\{0,1\}^n$. So a side has at most
$2^{2^m-1}\cdot2^{m2^n}$ states and a search at most the square of that many pairs of
states (the normalised states of mode $\mathcal H$ are subsets of these sets; their
number is bounded by $2^{2^{mn}}$ per side, a bound of no use; the table bound below is
what limits the run).

| $(m,n)$ | pairs $(f,g)$ | orbits run | states per side at most | pairs of states at most | table of method 1 | stop |
| --- | --- | --- | --- | --- | --- | --- |
| $(2,2)$ | 196 | all 196 pairs | $2^3\cdot2^8=2048$ | $4.2\cdot10^6$ | $2^{22}$ entries of 24 bytes, 101 MB | at 3/4 of the entries |
| $(2,3)$ | 3556 | 59 | $2^3\cdot2^{16}\approx5.2\cdot10^5$ | $2.7\cdot10^{11}$ | $2^{24}$ entries, 403 MB | at 3/4 of the entries, or $10^7$ calls of `solve` per pair and mode |
| $(3,2)$ | 3556 | 89 | $2^7\cdot2^{12}\approx5.2\cdot10^5$ | $2.7\cdot10^{11}$ | $2^{24}$ entries, 403 MB | as $(2,3)$ |
| $(3,3)$ | 64516 | 423 | $2^7\cdot2^{24}\approx2.1\cdot10^9$ | $4.6\cdot10^{18}$ | not run (section 4.4) | |

For $(2,2)$ no argument here shows that a stop cannot occur. (Run 379 gave one; it was
wrong, defect D2 of the audit: the stop comes at 3/4 of $2^{22}$, that is 3,145,728
entries, below the count $4.2\cdot10^6$; and the normalised states of mode $\mathcal H$
are not of the form counted.) What the log shows: no search of $(2,2)$ reached a stop;
the largest number of entries used by one search is 1412 (`checks/K-35b_run22.log`,
field "entries"; corrected in run 383). For the
larger cases a pair whose search reaches a stop is reported as "not decided", with the
depths excluded before the stop (a lower bound) and $D(f)+D(g)$ as the upper bound
(section 4.3). The stop is a property of the run, not of the pair.

## 3. Symmetries

The group $G$ acts on pairs $(f,g)$ of non-constant functions, generated by:
(s1) $f\mapsto\neg f$; (s2) $f\mapsto f\circ\pi$, $\pi$ a permutation of the $m$ inputs;
(s3) $g\mapsto g\circ\sigma$, $\sigma$ a permutation of the $n$ inputs; (s4)
$g\mapsto g(\cdot\oplus c)$, $c\in\{0,1\}^n$; (s5) $(f,g)\mapsto(f(\neg\cdot),\neg g)$,
all inputs of $f$ negated.

**Claim** (derived). Each generator keeps $c_{\rm all}$, $c_{\mathcal H}$, $D(f)$,
$D(g)$ and $L(f)$. Proof. (s1) $F'=\neg F$: exchange the two players; a tree for $F$
with the speakers exchanged is a tree for $F'$ of the same depth; the answer $(i,j)$ is
legal for $(X,Y)$ iff for $(Y,X)$; $\mathcal H$ is symmetric in the two players. (s2)
$F'(X)=F(X^\pi)$ with the rows permuted; relabel the types $R_k$, the bit functions of
type $V$ ($\beta'(a)=\beta(a^\pi)$) and the answers; $\mathcal H$ is defined row by row.
(s3) The same with the columns, one permutation for all rows; $a$ does not change. (s4)
$F'(X)=F(X\oplus C)$, $C$ the matrix with every row $c$; a bit $\beta(X_k)$ becomes
$\beta(X_k\oplus c)$; $X_{ij}\ne Y_{ij}$ iff $(X\oplus C)_{ij}\ne(Y\oplus C)_{ij}$;
$X_i=Y_i$ iff $X_i\oplus c=Y_i\oplus c$, and $a$ is carried to $a$, so $\mathcal H$ is
carried to $\mathcal H$. (s5) $F'=F$ as a function of $X$; $a'=\neg a$, so a bit
$\beta(a)$ is the bit $\beta(\neg a')$, and $a_i=b_i$ iff $a'_i=b'_i$. $D$ and $L$: a
formula is carried to one of the same depth and leaves by renaming or negating literals,
and by De Morgan's laws for (s1) and for $\neg g$. Negating one input of $f$ only is not
in $G$: it would give different inner functions on different rows.

Checked by the programs: $D(f),D(g),L(f)$ are constant on every orbit (an assertion in
`checks/K-35b_driver.py`, for every $(m,n)$ run); for $(m,n)=(2,2)$ all 196 pairs were
run and $c_{\rm all}$, $c_{\mathcal H}$ are constant on each of the 13 orbits
(`checks/K-35b_run22.log`, line "orbits with non-constant costs: 0"). For larger
$(m,n)$ one pair per orbit is run (the first in the order of the integers $(f,g)$).

GA1-A names $f\in\{\wedge_m,\vee_m\}$. Its bound $\lceil\log m\rceil+D(g)$ is constant on
an orbit; so where an orbit holds a pair with $f\in\{\wedge_m,\vee_m\}$, the computed
value of the orbit tests GA1-A (through the claim above, derived). The column "A" of the
table says whether it does.

Orbit counts (computed, `checks/K-35b_driver.py`): $(2,2)$: 13 orbits of 196 pairs;
$(2,3)$: 59 of 3556; $(3,2)$: 89 of 3556; $(3,3)$: 423 of 64516.

## 4. The table

Columns: the orbit (its number in the order of the driver), its size, the pair run
$(f,g)$ as truth tables, A (does the orbit hold a pair with $f\in\{\wedge_m,\vee_m\}$),
$D(f)$, $D(g)$, $L(f)$ (computed by `checks/K-35b_driver.py`), $D(f)+D(g)$, the bound of
GA1-A where A, the bound of GA1-B as a real number and rounded up
($\lceil\log_2\frac{L(f)+2}3\rceil+D(g)$, computed in integers: the least $k$ with
$3\cdot2^k\ge L(f)+2$, plus $D(g)$), then $c_{\rm all}$ and $c_{\mathcal H}$. "Gap" is
$c_{\mathcal H}-\log_2\frac{L(f)+2}3-D(g)$.

**$D$ and $L$ against the audited sheets.** The values of $D$ computed here agree with
`notes/k/K-15b-tiny-bases.md`, section 3 (read in full there): $D(\wedge_2)=D(\vee_2)=1$,
$D(\wedge_3)=2$, $D(\oplus_2)=2$, $D(\oplus_3)=4$, $D(\text{ite})=2$,
$D(\mathrm{maj}_3)=3$. $L(\mathrm{maj}_3)=5$ agrees with the value quoted from
`notes/k/K-18-self-composition-table.md` in `G2-excluder.md`, part 4 (K-18 itself not
reread in this run). Here also $L(\oplus_3)=10$, $L(\wedge_3)=3$, and on 3 bits the
largest $D$ is 4 and the largest $L$ is 10.

Added in run 383 (defect D5): `notes/k/K-30-tiny-squares.md`, section 2 (audited, pass;
its table of the 10 NPN classes read in full), gives $D$ and $L$ for the 39
representatives of its classes of the functions on 3 bits that depend on all 3 variables.
`checks/K-35b_k30.py` (the 39 rows transcribed by hand from that table) compares them with
the values of `checks/K-35b_driver.py`: 39 of 39 agree in $D$ and in $L$
(`checks/K-35b_k30.log`). The functions on 3 bits that depend on fewer variables, and the
functions on 2 bits, are compared with no audited sheet for $L$.

**$D(f\diamond g)$ from an audited sheet**, `K-15b`, section 3: $D(\wedge_2\diamond\wedge_2)
=D(\vee_2\diamond\vee_2)=2$ (orbit 3 of $(2,2)$) and $D(\oplus_2\diamond\oplus_2)=4$ (orbit
12 of $(2,2)$). In both, $c_{\rm all}=D(f\diamond g)$. No other pair of this run has
$D(f\diamond g)$ in a sheet that I read.

### 4.1 $(m,n)=(2,2)$: exact, all 196 pairs

`checks/K-35b_run22.log` (method 1, all 196 pairs, both modes),
`checks/K-35b_table22.log`. Truth tables on 2 bits: $1=\neg a_0\wedge\neg a_1$,
$2=a_0\wedge\neg a_1$, $3=\neg a_1$, $6=a_0\oplus a_1$, $7=\neg(a_0\wedge a_1)$.

| orbit | size | $f$ | $g$ | A | $D(f)$ | $D(g)$ | $L(f)$ | $D(f)+D(g)$ | GA1-A | GA1-B | $c_{\rm all}$ | $c_{\mathcal H}$ | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 16 | 1 | 1 | yes | 1 | 1 | 2 | 2 | 2 | 1.415; 2 | 2 | 2 | equal to the rounded GA1-B; gap 0.585 |
| 1 | 16 | 1 | 3 | yes | 1 | 0 | 2 | 1 | 1 | 0.415; 1 | 1 | 1 | equal to the rounded GA1-B; gap 0.585 |
| 2 | 8 | 1 | 6 | yes | 1 | 2 | 2 | 3 | 3 | 2.415; 3 | 3 | 3 | equal to the rounded GA1-B; gap 0.585 |
| 3 | 16 | 1 | 7 | yes | 1 | 1 | 2 | 2 | 2 | 1.415; 2 | 2 | 2 | equal to the rounded GA1-B; gap 0.585 |
| 4 | 32 | 2 | 1 | no | 1 | 1 | 2 | 2 | - | 1.415; 2 | 2 | 2 | equal to the rounded GA1-B; gap 0.585 |
| 5 | 16 | 2 | 3 | no | 1 | 0 | 2 | 1 | - | 0.415; 1 | 1 | 1 | equal to the rounded GA1-B; gap 0.585 |
| 6 | 8 | 2 | 6 | no | 1 | 2 | 2 | 3 | - | 2.415; 3 | 3 | 3 | equal to the rounded GA1-B; gap 0.585 |
| 7 | 32 | 3 | 1 | no | 0 | 1 | 1 | 1 | - | 1.000; 1 | 1 | 1 | equal to GA1-B |
| 8 | 16 | 3 | 3 | no | 0 | 0 | 1 | 0 | - | 0.000; 0 | 0 | 0 | equal to GA1-B |
| 9 | 8 | 3 | 6 | no | 0 | 2 | 1 | 2 | - | 2.000; 2 | 2 | 2 | equal to GA1-B |
| 10 | 16 | 6 | 1 | no | 2 | 1 | 4 | 3 | - | 2.000; 2 | 3 | 3 | above the rounded GA1-B by 1; gap 1.000 |
| 11 | 8 | 6 | 3 | no | 2 | 0 | 4 | 2 | - | 1.000; 1 | 2 | 2 | above the rounded GA1-B by 1; gap 1.000 |
| 12 | 4 | 6 | 6 | no | 2 | 2 | 4 | 4 | - | 3.000; 3 | 4 | 4 | above the rounded GA1-B by 1; gap 1.000 |

In every orbit $c_{\rm all}=c_{\mathcal H}=D(f)+D(g)$.

### 4.2 $(m,n)=(3,2)$: exact, all 89 orbits (one pair run per orbit; the 3556 pairs through section 3)

`checks/K-35b_run32.log` (method 1, one pair per orbit, both modes; no stop was reached),
full table in `checks/K-35b_table32.log`. In every one of the 89 orbits
$c_{\rm all}=c_{\mathcal H}=D(f)+D(g)$. Grouped by $L(f)$ (from the full table):

| $D(f)$, $L(f)$ | GA1-B minus $D(g)$ | gap $c_{\mathcal H}-$GA1-B | orbits |
| --- | --- | --- | --- |
| 0, 1 | 0 | 0 | 3 |
| 1, 2 | 0.415 | 0.585 | 7 |
| 2, 3 | 0.737 | 1.263 | 20 |
| 2, 4 | 1 | 1 | 9 |
| 3, 5 | 1.222 | 1.778 | 26 |
| 3, 6 | 1.415 | 1.585 | 13 |
| 4, 8 | 1.737 | 2.263 | 8 |
| 4, 10 | 2 | 2 | 3 |

(The rows are computed from `checks/K-35b_table32.log` by `checks/K-35b_group.py`, log
`checks/K-35b_group32.log`, filed in run 383, defect D4; in run 379 a script typed by
hand and not filed was used. Each pair $(D(f),L(f))$ has one gap value, and the 8 rows
hold the 89 orbits. The largest gap, 2.263, is at $D(f)=4$, $L(f)=8$, for
example $f=22$, the function that is 1 exactly on the vectors of weight 1.) The orbits with
$f\in\{\wedge_3,\vee_3\}$ (column A) are 4: there GA1-A gives $2+D(g)$, and
$c_{\mathcal H}=2+D(g)$.

### 4.3 $(m,n)=(2,3)$: 44 of 59 orbits exact

`checks/K-35b_run23.log` (one pair per orbit, both modes, stop at $10^7$ calls of `solve`
per pair and mode, table $2^{24}$) and `checks/K-35b_run23b.log` (the 28 orbits not
decided in the first run, again, with $1.5\cdot10^7$ calls, table $2^{25}$ entries of 24
bytes, 805 MB, and the depth $D(f)+D(g)$ tried first with its own budget). Merged in
`checks/K-35b_table23.log`, with two further runs in mode $\mathcal H$ only for the orbits
with $f=\oplus_2$: `checks/K-35b_run23c.log` (orbits 46, 49, 55, 57; $6\cdot10^7$ calls;
table $2^{25}$) and `checks/K-35b_run23d.log` (orbits 48, 51 to 54, 56, 58; $10^8$
calls; table $2^{25}$). An orbit is exact in a mode when one run decided it; else the
largest lower bound and the least computed upper bound are kept, and $c_{\rm all}\ge
c_{\mathcal H}$ is used (a protocol legal on all pairs is legal on $\mathcal H$).

Exact in both modes: 44 orbits, each with $c_{\rm all}=c_{\mathcal H}=D(f)+D(g)$: all 13
orbits with $f$ a literal ($L(f)=1$; $c=D(g)$, equal to GA1-B), 25 orbits with $L(f)=2$
(gap 0.585), and orbits 46, 47, 49, 50, 55, 57 with $f=\oplus_2$ (gap 1).

Not decided in at least one mode (15 orbits). "(derived)" marks the upper bound
$D(f)+D(g)$ of the composed protocol (`G2-excluder.md`, part 0; not computed here);
an upper bound without the mark was found by the search. Of the latter, the bounds of
$c_{\rm all}$ for orbits 46, 49, 55, 57 (now exact) have checked trees
(`K-35b_trees23c.txt`); the bounds of $c_{\mathcal H}$ for orbits 48, 51 to 54, 56, 58
have no written tree (added in run 383, defect D7).

| orbit | size | $f$ | $g$ | A | $D(f)$ | $D(g)$ | $L(f)$ | $D(f)+D(g)$ | GA1-A | GA1-B | $c_{\rm all}$ | $c_{\mathcal H}$ | what is decided |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 48 | 1 | 6 | yes | 1 | 3 | 2 | 4 | 4 | 3.415; 4 | $\ge4$, $\le4$ (derived) | 4 | GA1-A, GA1-B hold; no saving on $\mathcal H$ |
| 5 | 32 | 1 | 22 | yes | 1 | 4 | 2 | 5 | 5 | 4.415; 5 | $\ge5$, $\le5$ (derived) | $\ge5$, $\le5$ (derived) | GA1-A, GA1-B hold |
| 7 | 16 | 1 | 24 | yes | 1 | 3 | 2 | 4 | 4 | 3.415; 4 | $\ge4$, $\le4$ (derived) | 4 | GA1-A, GA1-B hold; no saving on $\mathcal H$ |
| 8 | 96 | 1 | 25 | yes | 1 | 3 | 2 | 4 | 4 | 3.415; 4 | $\ge4$, $\le4$ (derived) | 4 | GA1-A, GA1-B hold; no saving on $\mathcal H$ |
| 15 | 8 | 1 | 105 | yes | 1 | 4 | 2 | 5 | 5 | 4.415; 5 | $\ge5$, $\le5$ (derived) | 5 | GA1-A, GA1-B hold; no saving on $\mathcal H$ |
| 25 | 64 | 2 | 22 | no | 1 | 4 | 2 | 5 | - | 4.415; 5 | $\ge5$, $\le5$ (derived) | 5 | GA1-B holds; no saving on $\mathcal H$ |
| 27 | 32 | 2 | 24 | no | 1 | 3 | 2 | 4 | - | 3.415; 4 | $\ge4$, $\le4$ (derived) | 4 | GA1-B holds; no saving on $\mathcal H$ |
| 32 | 8 | 2 | 105 | no | 1 | 4 | 2 | 5 | - | 4.415; 5 | $\ge5$, $\le5$ (derived) | 5 | GA1-B holds; no saving on $\mathcal H$ |
| 48 | 48 | 6 | 6 | no | 2 | 3 | 4 | 5 | - | 4.000; 4 | $\ge4$, $\le5$ (derived) | $\ge4$, $\le5$ | GA1-B holds; saving not decided |
| 51 | 32 | 6 | 22 | no | 2 | 4 | 4 | 6 | - | 5.000; 5 | $\ge4$, $\le6$ (derived) | $\ge4$, $\le6$ | not decided |
| 52 | 16 | 6 | 23 | no | 2 | 3 | 4 | 5 | - | 4.000; 4 | $\ge4$, $\le5$ (derived) | $\ge4$, $\le5$ | GA1-B holds; saving not decided |
| 53 | 16 | 6 | 24 | no | 2 | 3 | 4 | 5 | - | 4.000; 4 | $\ge4$, $\le5$ (derived) | $\ge4$, $\le5$ | GA1-B holds; saving not decided |
| 54 | 96 | 6 | 25 | no | 2 | 3 | 4 | 5 | - | 4.000; 4 | $\ge4$, $\le5$ (derived) | $\ge4$, $\le5$ | GA1-B holds; saving not decided |
| 56 | 48 | 6 | 30 | no | 2 | 3 | 4 | 5 | - | 4.000; 4 | $\ge4$, $\le5$ (derived) | $\ge4$, $\le5$ | GA1-B holds; saving not decided |
| 58 | 4 | 6 | 105 | no | 2 | 4 | 4 | 6 | - | 5.000; 5 | $\ge4$, $\le6$ (derived) | $\ge4$, $\le6$ | not decided |

Truth tables on 3 bits used here: $105=\neg(x_0\oplus x_1\oplus x_2)$, $150=\oplus_3$,
$22$: weight exactly 1; $6=(x_0\oplus x_1)\wedge\neg x_2$.

The orbits with $f=\oplus_2$ are the hard part; there GA1-B allows a saving of 1, as its
rounded bound is $D(f)+D(g)-1$. The four with $D(g)=2$ (46, 49, 55, 57) are exact after
`run23c`: $c_{\mathcal H}=4$ (depth 3 excluded in mode $\mathcal H$), $c_{\rm all}=4$
(trees found in both modes and verified, section 6): no saving; gap 1. They are counted
in the 44 exact orbits. The seven with $D(g)\ge3$ (48, 51 to 54, 56, 58) stopped in
`run23d` after excluding depth 3 in mode $\mathcal H$: $c_{\mathcal H}\ge4$. For the five
with $D(f)+D(g)=5$ this meets the rounded GA1-B (4), so GA1-B holds there, but a saving of
1 is not decided. For 51 and 58 ($D(g)=4$, rounded GA1-B 5) GA1-B is not yet tested. In
the 8 orbits 2 to 32 of the table, $c_{\mathcal H}$ is exact or squeezed, and equal to
$D(f)+D(g)$; $c_{\rm all}$ is squeezed between $c_{\mathcal H}$ and the derived upper
bound.

### 4.4 $(m,n)=(3,3)$: not run

Not decided for any of the 423 orbits. The states have up to $2^7\cdot2^{24}$ forms per
side and up to 511 inputs per side; with the stops that leave 7 orbits of $(2,3)$ open at
$f=\oplus_2$, no exact value beyond the easy orbits is to be expected from method 1 as
it is. Bounds that hold without a run: $c_{\mathcal H}\le c_{\rm all}\le D(f)+D(g)$
(composed protocol; derived in `G2-excluder.md`, part 0, not audited) and the lower
bounds of GA1-A and GA1-B themselves (derived, not audited; not used here).

## 5. Verdicts

Only what the table gives.

1. **No pair contradicts GA1-A or GA1-B among the pairs computed.** GA1-B is tested
   (a computed $c_{\mathcal H}$ or lower bound at least its rounded bound) on all 13
   orbits of $(2,2)$ (196 pairs), all 89 orbits of $(3,2)$ (3556 pairs), and 57 of the 59
   orbits of $(2,3)$; it is not yet tested on orbits 51 and 58 of $(2,3)$. GA1-A is tested on every orbit of column A: 4 of $(2,2)$, 4 of $(3,2)$, 20 of
   $(2,3)$ (orbits 0 to 19); in each, $c_{\mathcal H}=\lceil\log m\rceil+D(g)$, by a
   computed lower bound and, except for orbit 5 of $(2,3)$ (whose upper bound is the
   derived one), a tree checked by the evaluator (section 6; for orbits 2, 7, 8, 15 of
   $(2,3)$ the tree was written in run 383). This is not a proof
   of either lemma; the transfer from a member of an orbit to the pair run rests on the
   claim of section 3 (derived).
2. **No saving in the arena among the pairs computed.** In every orbit decided,
   $c_{\rm all}=c_{\mathcal H}=D(f)+D(g)$. In the 8 orbits 2, 5, 7, 8, 15, 25, 27, 32 of
   $(2,3)$, $c_{\mathcal H}\ge D(f)+D(g)$ is computed, so there is no saving there either.
   Not decided: the 7 orbits of $(2,3)$ with $f=\oplus_2$ and $D(g)\ge3$ (48, 51 to 54,
   56, 58), where the lemmas allow a saving of 1; and all of $(3,3)$. So no protocol tree of a
   counterexample or of a saving is to be written out.
3. **Gap.** Among exact values, $c_{\mathcal H}-\big(\log_2\frac{L(f)+2}3+D(g)\big)$
   is at most 1 on $(2,2)$ and on $(2,3)$, and at most $2.263$ on $(3,2)$ (8 orbits with
   $D(f)=4$, $L(f)=8$). Above the rounded bound: by 1 for $f=\oplus_2$ on $(2,2)$
   (orbits 10 to 12) and on $(2,3)$ (orbits 46, 47, 49, 50, 55, 57); on $(3,2)$ by 1 for $L(f)\in\{3,4,5,6\}$
   and by 2 for $L(f)\in\{8,10\}$ (`checks/K-35b_table32.log`). The gap is exactly the
   gap between $D(f)$ and $\log_2\frac{L(f)+2}3$, since $c_{\mathcal H}=D(f)+D(g)$ in
   every decided orbit.
4. **Against $D(f\diamond g)$.** Where an audited sheet gives it ($\wedge_2\diamond\wedge_2$,
   $\vee_2\diamond\vee_2$, $\oplus_2\diamond\oplus_2$), the arena costs as much as the
   unrestricted game: no loss from the restriction there.

The trees: for every orbit of $(2,2)$ and both modes one tree of least depth was written
(`checks/K-35b_trees22.txt`, 26 trees) and run by the evaluator on every pair of its
domain (`checks/K-35b_eval22.log`: 26 verified, 0 failed). Further trees: section 6.

## 6. Second method, and the trees

**Lower and upper bounds by method 2** (`checks/K-35b_second.py`, other states, no
normalisation, explicit leaf test; compared by `checks/K-35b_compare.py`):

- $(2,2)$: all 13 orbits, both modes: `checks/K-35b_second22.log`,
  `checks/K-35b_compare22.log`: 13 of 13 agree with method 1 in both modes.
- $(3,2)$: the first 40 of the 89 orbits in the order of the driver (orbits 0 to 39),
  both modes: `checks/K-35b_second32.log`, `checks/K-35b_compare32.log`: 40 of 40 agree.
  The job was stopped by the watch at its limit of 5 minutes (peak 1.92 GB) during the
  41st orbit; it was not started again. Orbits 40 to 88 of $(3,2)$ have one method for
  the lower bound.
- $(2,3)$: none. Every value of $(2,3)$ has one method for the lower bound.

**Upper bounds by trees.** The exact values (one pair per orbit and mode) are 26 on
$(2,2)$, 178 on $(3,2)$ and 95 on $(2,3)$ ($c_{\rm all}$ in 44 orbits, $c_{\mathcal H}$ in
51). For each of these 299 values a tree of that depth was written
(`checks/K-35b_dump.py`) and run on every pair of its domain by the evaluator
(`checks/K-35b_eval.py`, no code shared with either search). In run 379 the seven values
$c_{\mathcal H}$ of orbits 2, 7, 8, 15, 25, 27, 32 of $(2,3)$ had no tree, though this
section said that every exact value had one (defect D1 of the audit,
`ledger/2026-12-14-K-35-auditor-2.md`); their trees were written and checked in run 383
(last row of the table).

| $(m,n)$ | trees | evaluator | depth equal to the table |
| --- | --- | --- | --- |
| $(2,2)$ | 26 (13 orbits, 2 modes) | `K-35b_eval22.log`: 26 verified, 0 failed | `K-35b_dumpcheck22.log`: 26 |
| $(3,2)$ | 178 (89 orbits, 2 modes) | `K-35b_eval32.log`: 178 verified, 0 failed | `K-35b_dumpcheck32.log`: 178 |
| $(2,3)$ | 80 (the 40 orbits exact before `run23c`, 2 modes) | `K-35b_eval23.log`: 80 verified, 0 failed | `K-35b_dumpcheck23.log`: 80 |
| $(2,3)$ | 8 (orbits 46, 49, 55, 57, 2 modes; `K-35b_trees23c.txt`, `K-35b_dump23c.log`) | `K-35b_eval23c.log`: 8 verified, 0 failed | `K-35b_dumpcheck23c.log`: 8 |
| $(2,3)$ | 7 (orbits 2, 7, 8, 15, 25, 27, 32, mode $\mathcal H$; `K-35b_trees23e.txt`, `K-35b_dump23e.log`; run 383) | `K-35b_eval23e.log`: 7 verified, 0 failed | `K-35b_dumpcheck23e.log`: 7 |

Total: 299 trees, 299 verified, for the 299 exact values. So each exact value has its
upper bound checked by the evaluator. Its lower bound has two methods on $(2,2)$ (26
values) and on orbits 0 to 39 of $(3,2)$ (80 values), one method for the other 193.
Upper bounds with no tree: the bounds "$\le5$" and "$\le6$" of $c_{\mathcal H}$ found by
the search for orbits 48, 51 to 54, 56, 58 of $(2,3)$, and the upper bounds marked
"(derived)" in 4.3.
There is no counterexample and no saving to put through both methods.

## 7. Memory and time

| job | peak | time |
| --- | --- | --- |
| method 1, $(2,2)$, 196 pairs (`run22`) | 0.01 GB | 1 s |
| method 1, $(3,2)$, 89 orbits (`run32`) | 0.39 GB | 6 s |
| method 1, $(2,3)$, 59 orbits (`run23`) | 0.39 GB | 52 s |
| method 1, $(2,3)$, 28 orbits again (`run23b`) | 0.76 GB | 91 s |
| method 1, $(2,3)$, 4 orbits, mode $\mathcal H$ (`run23c`) | 0.76 GB | 23 s |
| method 1, $(2,3)$, 7 orbits, mode $\mathcal H$ (`run23d`) | 0.76 GB | 162 s |
| trees of orbits 46, 49, 55, 57 (`dump23c`) | 0.76 GB | 26 s |
| method 2, $(2,2)$ | 0.01 GB | 1 s |
| method 2, $(3,2)$, stopped by the watch at 5 min | 1.92 GB | 5.1 min |
| trees and evaluator for $(2,2)$, $(3,2)$ and the 40 orbits of `K-35b_trees23.txt` | at most 0.38 GB | at most 17 s each |
| trees of the seven values of D1 (`dump23e`, run 383) | 0.76 GB | 19 s |
| evaluator on those seven trees (`eval23e`, run 383) | 0.00 GB | 1 s |
| first attempt at $(2,3)$ without a budget per pair, stopped by me after about 6 min of processor time; its output was lost and is not used | 0.39 GB | about 6 min |

The largest peak: 1.92 GB (method 2 on $(3,2)$). No job is left running.

The logs `run22` and `run23` were first made by the program before the fields "ub" and
the option `K35B_TOPFIRST` were added (the search itself was not changed). Both were made
again with the final program; for `run23` the costs and bounds of every orbit equal those
of the first log (compared by `diff`, by hand; the first log is not filed), and the table
built from it is the same. `checks/K-35b_eval22.log` was made in run 379 without the
watch; in run 383 it was made again through the watch (same lines, and the line of the
watch) and filed again (defect D3 (c)); it was not edited by hand.

`checks/K-35b_rerun.sh` lists the commands. Corrected in run 383 (defect D3): it now
writes `K-35b_trees23.txt` for the fixed list of the 40 orbits filed (in run 379 it built
the list from the final table, which would give 44 orbits and 88 trees), and it runs
method 2 on $(3,2)$ as it was run (all 89 orbits under a limit of 5 minutes, stopped by
the watch). That one file it cannot reproduce line for line: how many orbits finish
before the stop depends on the machine and its load; the filed `K-35b_second32.log`
holds 40. The other time limits of run 379 (3 to 9 minutes) differ from the 10 minutes of
the script; a limit shows in a log only when it is reached. The script was not run as a
whole; the audit of run 382 reran parts of it (`checks/audit_K-35b_rerun.log`).

## 8. Not verified

- Section 1 (the comparison of the two texts), section 2 (the state space, the
  recursion, the normalisation, the equivalence of method 2) and section 3 (the
  symmetries) are derived, not audited. The search is correct only if they are.
- The values for one pair per orbit stand for the whole orbit through the claim of
  section 3. It is checked by computation of mine on $(2,2)$ only (all 196 pairs); the
  audit of run 382 compared two members of each of three further orbits.
- The upper bound $D(f)+D(g)$ marked "(derived)" in 4.3 is the composed protocol of
  `G2-excluder.md`, part 0: not computed here, not audited.
- The upper bounds "$\le5$", "$\le6$" of $c_{\mathcal H}$ for orbits 48, 51 to 54, 56, 58
  of $(2,3)$ were found by the search; no tree was written or evaluated for them (added
  in run 383, defect D7).
- The seven values $c_{\mathcal H}$ of orbits 2, 7, 8, 15, 25, 27, 32 of $(2,3)$ had no
  checked tree in run 379, though section 6 said so (defect D1). Since run 383 they have
  one (`K-35b_eval23e.log`); their lower bounds rest on method 1 alone.
- $L(f)$: on 3 bits, for the 39 class representatives of the functions that depend on
  all 3 variables, it agrees with the audited sheet `K-30`, section 2
  (`checks/K-35b_k30.log`, run 383); for the other functions (fewer variables, and all
  of 2 bits) it rests on my own search only. $D$ agrees with `K-15b`, section 3, on the
  seven functions listed in section 4 ($\wedge_2$, $\vee_2$, $\wedge_3$, $\oplus_2$,
  $\oplus_3$, ite, $\mathrm{maj}_3$; corrected from "six" in run 383, defect D9) and with
  `K-30` as just said.
- Lower bounds on $(2,3)$ and on orbits 40 to 88 of $(3,2)$ rest on one program.
- The lemmas GA1-A and GA1-B were not read in their proofs; only their statements
  (`G2-excluder.md`, part 3, read in full) are tested.
