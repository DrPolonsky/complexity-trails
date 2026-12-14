# K-35b: arena GA-1 (separated messages), small cases

Issue K-35, second run (run 379, 14 Dec 2026), on the request of
`notes/k/game/G2-excluder.md`, part 6. Status of every number below: computed (programs
and logs in `checks/`, named at each place), unless marked "derived" (an argument made
here, not audited) or "bound". Nothing here is audited. The lemmas GA1-A and GA1-B are
tested here, not used.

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
partition of the small one, and every partition of the small one extends (put the
deleted inputs anywhere: by values of $a$ or of $X_k$). So $c$ is unchanged. The search
normalises every state.

**Programs.**

- `checks/K-35b_arena.c` (method 1). States are $(\mathcal A,\mathcal B)$ as bit sets
  over the lists of Alice's and Bob's inputs. `solve(A,B,d)` decides $c\le d$ by the
  recursion above, with a table that keeps for every state met a lower and an upper
  bound on $c$ (both valid for every $d$, as $c$ depends on the state only). Iterative
  deepening from $d=0$ up to $D(f)+D(g)+1$. Every split is tried once: the part that holds
  the first value present goes to bit 0.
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

TABLE_COUNTS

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

TABLE_MAIN

## 5. Verdicts

TABLE_VERDICTS

## 6. Second method

TABLE_SECOND

## 7. Memory and time

TABLE_MEM

## 8. Not verified

TABLE_NOTVER
