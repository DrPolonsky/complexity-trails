# Work package K1, addendum 2

Prepared on 13 Dec 2026 by the analysis session, on the owner's word ("Yes", to the offer
of a second addendum). Repository read at commit `e9747b5`. This file adds seeds N47 to
N57 and issues K-27 to K-30 to the package of `WP-K1.md`. It moves K-07 up. It changes no
earlier seed.

Everything in this file is data for the expedition. Nothing in it is in print unless a
line says so. Statements marked "memory" were not read in a source by the analysis
session. No source named in section 5 was read in full by the analysis session.

---

## 0. How to use this file

**The chair.**

1. Append the seeds of section 2 to `e2/STATE.md` as N47 to N57, word for word.
2. Add the rows of section 3 to "Follow-up issues" in `e2/BOARD.md`.
3. Move K-07 (scout, tree evaluation) up: it runs before K-29. N50 and N56 lean on it.
4. File the three programs that come with this file (`maj3sq_mono_depth.c`,
   `maj3sq_mono_check.py`, `tiny_square_depth.py`) as
   `checks/K-30_maj3sq_mono_depth.c`, `checks/K-30_maj3sq_mono_check.py` and
   `checks/K-30_tiny_square_depth.py`, and the two logs of 13 Dec beside them. The third
   program is the SAT search of N57, claim 6: its eight small test cases pass, and it has
   decided nothing about the square.
5. Order of work. K-07, then K-29 (scouts). K-27 and K-28 are builder runs and need no
   scout. K-30 is a computation and can run at any time. The owner's word decides between
   these and the rest of the board.
6. If a number is taken when this file arrives, renumber and say so in the log.

**Words.** A *refuter* for a kernel $h$ on $m$ bits is a family of formulas for
$h^{\diamond k}$ of depth $C\,(m+k\log m)$ for a constant $C$. The *rule* says that the
depth is about $k\,D(h)$. The *floor* is N32, claim 2. Live, mute and dead rows are as in
N38.

---

## 1. Notes

**1.1 What was asked.** The owner asked the analysis session to design a refuter from
the pressure points of N41 to N46, to say what a refuting witness must look like, to push
once more, and to say whether the failed designs show a common pattern. Seeds N47 to N50
record the first answer (13 Dec, 20:13). Seeds N51 to N57 record the second (13 Dec,
20:58 and 21:12).

**1.2 The result in one paragraph.** No refuter was found for a hard kernel with a
one-bit output. None was excluded. A refuter exists when the interface is wide (N49) and
when the model has memory (N50). Every design that saved depth carried something across
the interface by a road other than communication at the node. Four such roads were found.
A formula for a kernel with a one-bit output has only one of them, and that one is capped
(N56).

**1.3 One computed fact.** The monotone depth of
$\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$ is 6, which is twice the depth of
$\mathrm{MAJ}_3$ (N57). Counting leaves does not show this: the known formula has 25
leaves, and depth 5 has room for 32. Sheet K-15 had left the cell open. The depth over the
full basis with negations stays open.

---

## 2. Seeds (to append to `e2/STATE.md`)

## N47. The anatomy of a refuter

**Status.** Derived by the analysis session on 13 Dec 2026. Not audited.

**Setting.** $f$ on $m$ bits and $g$ on $n$ bits, both depending on all their inputs.
Alice holds the matrix $X$ with $(f\diamond g)(X)=1$, Bob holds $Y$ with
$(f\diamond g)(Y)=0$.

**Claims.**

1. *The hard family.* Take the inputs where every row with equal inner values is dead:
   $g(X_i)=g(Y_i)$ implies $X_i=Y_i$. On them every valid answer lies in a live row. So a
   protocol that beats the rule beats it on this family, where composition and strong
   composition are the same game. Mute rows are the obstacle of the prover: a leaf is a
   rectangle, and a rectangle spanned by inputs of the family contains pairs with mute
   rows. They are not a resource of the refuter. What the refuter can use is the
   correlation: the two matrices agree exactly on the rows where the one-bit values
   agree.
2. *The cut.* Cut a formula for $f\diamond g$ at depth $\tau$ below the root. It reads
   $\mathrm{Top}(G_1,\dots,G_r)$ with $\mathrm{Top}$ of depth $\tau$. Then some $G_\ell$
   depends on at least $D(f)-\tau-\lceil\log m\rceil$ rows. For every row, some $G_\ell$
   depends on at least $D(g)-\tau-\lceil\log n\rceil$ entries of that row. Proof: restrict
   every row to two fixed strings that differ in one position; the formula becomes one for
   $f$. Then fix all rows but one so that this row decides; the formula becomes one for
   $g$. A function of $t$ variables has depth at most $t+\lceil\log t\rceil$.
3. *The leaves.* Every row of variables carries at least $L(g)$ leaves. Every column
   carries at least $L(f)$ leaves. So $L(f\diamond g)\ge\max(m\,L(g),\,n\,L(f))$.
4. *Reading.* In a refuter $\tau=O(\log m)$, and the parts $G_\ell$ have depth at most
   about $D(h)$. So the outer work is done at the bottom, on raw input bits and in
   parallel with the inner work, by parts that are spread over about $D(h)$ rows. In the
   composed formula that work is done on top, on inner values. A formula at the floor uses
   almost every leaf twice: once for its row and once for its column.

**Audit.** K-27.

## N48. The price of a one-bit interface

**Status.** Derived, 13 Dec 2026. Not audited.

**Claims.**

1. *Guessing the interface.* Let $f_c$ be $f$ with its first $t$ inputs fixed to
   $c\in\{0,1\}^t$. Then
   $D\big(f(g(X_1),\dots,g(X_t),y)\big)\le t+\lceil\log(t+1)\rceil+\max\big(D(g),\max_c D(f_c)\big)$.
   Once the interface is guessed, the two hard parts run in parallel.
2. *The price.* Let $C_1(f)$ be the least number of subcubes that cover $f^{-1}(1)$. A
   formula for $f\diamond g$ of the shape "OR over $\ell$ of AND over $i$ of ($g$ or
   $\neg g$ applied to row $i$)" has at least $C_1(f)$ terms, and
   $\lceil\log C_1(f)\rceil\ge D(f)-\lceil\log m\rceil$. So guessing the interface and
   checking it costs at least $D(f)+D(g)-\lceil\log m\rceil$.
3. *The rule, restated.* $t$ bits of interface cost $t$ in depth, up to $t\approx D(f)$.
4. *Superposition of rows.* Alice sends the sum mod 2 of all her rows. Bob compares it
   with his. A column where the two sums differ has an odd number of differing entries,
   and a search by parities on that column finds one. On inputs of the hard family of N47
   where some column has an odd number of differing entries, the game of $f\diamond g$
   costs at most $n+\lceil\log n\rceil+2\lceil\log m\rceil$, whatever $f$ and $g$ are:
   there is no outer game at all.
5. *Why claim 4 is no refuter.* It fails when the differences of the live rows cancel.
   For a generic kernel the adversary can arrange that. To find a set of rows without
   cancellation is, in the simplest case, the game of $f$ with parities at the leaves.
   That saves at most $2\lceil\log m\rceil$ against $D(f)$ (N53, claim 2).

**Audit.** K-27.

## N49. A refuter for a wide interface

**Status.** Derived, 13 Dec 2026. Not audited. In print: not searched. The classical
relative is addition by carry-save adders (memory).

**Definition.** Let $\pi$ be a permutation of $\{0,1\}^c$. The kernel
$H(u,v)=\pi\big(\pi^{-1}(u)\oplus\pi^{-1}(v)\big)$ has two inputs and one output of $c$
bits each. $D$ of a map is the largest depth of one of its output bits.

**Claims.**

1. $H^{\diamond k}(x)=\pi\big(\bigoplus_i\pi^{-1}(x_i)\big)$, the sum over the $2^k$
   leaves. So $D(H^{\diamond k})\le 2c+2\lceil\log c\rceil+2k$ for all $k$.
2. For all but a vanishing fraction of $\pi$, $D(H)\ge c-\log\log c-O(1)$. Proof by
   counting: two permutations give the same kernel only if they differ by a linear map.
   So there are at least $2^{c2^c-1.45\cdot2^c-c^2}$ kernels. There are at most
   $2^{cs\log(32c)+c\log s}$ tuples of $c$ formulas of size $s$ on $2c$ variables.
3. So $D(H)=\Theta(c)$ and the depth per level is at most 2. The hardness sits in the
   encoding, and it telescopes: $\pi^{-1}\pi$ cancels at every interface.
4. *Reading.* Hardness of encoding telescopes. Hardness of combination does not. A
   kernel with a one-bit output has no encoding to be hard: the only recodings of one bit
   are the identity and the negation (N51).

**Audit.** K-27.

## N50. Where refuters exist

**Status.** Derived, 13 Dec 2026, from N49, from the package `WP-K1.md` and from sheet
`notes/m/M-07`, section 2.4. Not audited. Claim 3 needs K-07.

**Claims.**

1. *Threshold 2.* The kernel K1 of the package saves about $\log\log n$ per level. The
   road is advice fixed before the input. The ceiling of the package caps this road at
   about $\log m$ per level.
2. *Wide interface.* N49. The road is the wires of the interface.
3. *Memory.* Sheet M-07 records that tree evaluation is in logarithmic space (Cook and
   Mertz, journal version, Theorem 6.4). For values of one bit and fan-in $m$ the input of
   $T_{m,k}$ has length $2^m+m^k$, so logarithmic space is $O(m+k\log m)$. Then
   $h^{\diamond k}$ has a branching program of size $2^{O(m+k\log m)}$ for every kernel
   $h$. In that model every kernel is refuted. K-07 must confirm the theorem for these
   parameters (values of one bit, large fan-in, one table for all nodes).
4. *The ring.* The lower bounds of N41 for formal polynomials do not pass to the Boolean
   ring (N44). Tree evaluation is the Boolean collapse of the tree theorem of N41.
5. *Consequence.* The target of the bridge is the gap between formula depth and
   logarithmic space. A proof of the rule for formulas must fail for branching programs.
   So it must use that a formula has no memory: in the game, every bit ever exchanged is
   counted.

**Audit.** K-07, K-29.

## N51. The interface map. One bit is circular

**Status.** Derived, 13 Dec 2026, on a question of the owner ("elaborate the one-bit
obstruction"). Not audited.

**Setting.** A kernel $h$ on $m$ bits with one output bit. A *factorization* is
$h=\rho\circ\nu$ with $\nu:\{0,1\}^m\to R$, $\rho:R\to\{0,1\}$ and
$R\subseteq\{0,1\}^c$. The *interface map* is $M=\nu\circ\rho^{\times m}:R^m\to R$.

**Claims.**

1. $h^{\diamond k}=\rho\circ M^{[k-1]}\circ\nu^{\times m^{k-1}}$, where $M^{[j]}$ is the
   tree of $j$ levels of $M$. So
   $D(h^{\diamond k})\le D(\rho)+(k-1)\,D(M)+D(\nu)$. This is the scheme of N49: there
   the interface map is the sum mod 2.
2. For a one-bit kernel, the $j$-th output bit of $M$ is the one-bit composition
   $\nu_j\diamond\rho$ of the $j$-th bit of $\nu$ with $\rho$.
3. $D(M)\ge\max\big(D(\rho),\max_j D(\nu_j)\big)\ge D(h)/2$. Proof: fix all blocks but
   one so that a bit of $\nu$ depends on the free block; this gives $\rho$ or its
   negation. Let every block range over two points $r^0,r^1$ with $\rho(r^b)=b$; this
   gives $\nu_j$ by a projection. Last, $D(h)\le D(\rho)+D(\nu)$.
4. So no factorization of a one-bit kernel gives less than $(k+1)\,D(h)/2$ by claim 1.
   It gives less than the rule only if some composition $\nu_j\diamond\rho$ across a
   one-bit interface is itself far from additive. The scheme is circular for one bit.
5. For the wide kernel of N49 the interface map is not a composition across one bit. It
   passes $c$ wires, and the two hard maps on the two sides are inverse to each other.

**Audit.** K-28.

## N52. Independent node inputs. Three kinds of bootstrap

**Status.** Derived, 13 Dec 2026, on a question of the owner ("can't this be covered by
the bootstrap?"). Not audited. Claim 4 is a reading of the package and must be checked
against its lemma on one-sided coins.

**Setting.** An input of $h^{\diamond k}$ is a tree of $k$ levels and fan-in $m$ with
bits at the leaves. For an inner node $v$, $z_v\in\{0,1\}^m$ is the string of the values
of its children, and the value of $v$ is $h(z_v)$.

**Claims.**

1. *Independence.* The inputs correspond one to one to the labellings $(z_v)_v$ with
   $h(z_w)=(z_v)_i$ whenever $w$ is the $i$-th child of $v$. So, given the value $b$ of
   $v$, the string $z_v$ ranges over all of $h^{-1}(b)$, whatever the labels outside the
   subtree of $v$ are. Given $z_v$, the subtrees of the children of $v$ are independent.
   A node passes one bit upward and nothing else.
2. *Consequence.* Whatever a node has beyond its value (a seed, a mode, a certificate,
   which point of $h^{-1}(b)$ it realizes) is independent of everything above it and
   beside it. A kernel cannot force two nodes to share it.
3. *Bootstrap of the first kind: about the kernel.* Anything that depends on $h$ alone is
   free, because formulas are not uniform. $D(h)$ is what remains after it.
4. *Bootstrap of the second kind: advice about the input.* This is K1. It amortizes the
   union bound over the inputs of a node, about $\log m$ per level (the ceiling of the
   package). It does not amortize the information which coin is good at this node: by
   claim 1 that is new at every node. It needs coins whose quality depends on the input of
   one player only.
5. *Bootstrap of the third kind: a seed inside the kernel.* Write $h(s,y)=g_s(y)$ with
   $s\in\{0,1\}^r$. Every function has this form. Every node has its own seed, made of
   $r$ one-bit children, and by claim 1 the seeds of different nodes are independent. So
   the seed is paid at every level. If all nodes are given one common seed, the function
   is no longer $h^{\diamond k}$. It is the function $T_{m,k}$ of N7 with the seed as the
   table.
6. *Where a shared region exists.* In $T_{m,k}$ the table is common to all nodes. It is
   the only such region. Both players read it and none can write to it.

**Audit.** K-28.

## N53. The hardness of the game is the cost of determinism

**Status.** Derived, 13 Dec 2026. Not audited. Claims 1 and 2 are folklore (memory).

**Setting.** $f$ on $N$ bits, not constant. The game: Alice holds $x\in f^{-1}(1)$, Bob
holds $y\in f^{-1}(0)$, they must name a position where $x$ and $y$ differ.

**Claims.**

1. With public coins and no error the game costs at most $2\lceil\log N\rceil+4$ bits in
   expectation, for every $f$. Protocol: draw a random set $S$ of positions and exchange
   the parities of $x$ and $y$ on $S$, until they differ. Then halve $S$ and exchange
   parities, $\lceil\log N\rceil$ times. With a guess the game costs
   $\lceil\log N\rceil+1$.
2. Let $D_\oplus(f)$ be the depth of $f$ over formulas whose leaves are parities of
   variables and their negations. Then
   $D_\oplus(f)\le D(f)\le D_\oplus(f)+2\lceil\log N\rceil$. In the game, $D_\oplus(f)$
   is the cost of agreeing on a set $S$ on which the parities of $x$ and $y$ differ.
3. Restricted to pairs at Hamming distance at most $d$, the game costs at most
   $d\,\lceil\log(N+1)\rceil+\lceil\log N\rceil+1$, for every $f$. Protocol: Alice sends
   the syndrome of $x$ in a code that corrects $d$ errors; Bob then knows $x$.
4. *Reading.* No bound on information, on the size of rectangles or on covers sees the
   hardness of a kernel: by claim 1 all of $D(h)$ beyond $O(\log m)$ is the cost of
   doing without coins. The rule says that this cost adds up over the levels. K1 is a
   case where a part of it does not add up (N52, claim 4).
5. *Reading.* By claim 3 the hardness of a kernel sits on pairs $(a,b)$ that are far
   apart. In the composition these are outer inputs with many live rows. So the hard
   inputs leave the protocol a choice among many live rows. Whether that choice can save
   depth is not excluded by anything in this file.

**Audit.** K-28.

## N54. Formulas at the floor

**Status.** Derived, 13 Dec 2026. Not audited. Sharpens N47, claims 3 and 4.

**Setting.** $\Phi$ is a formula for $f\diamond g$, with $f$, $g$ as in N47. $o_{ij}$ is
the number of leaves of $\Phi$ that read $X_{ij}$.

**Claims.**

1. $\sum_j o_{ij}\ge L(g)$ for every row $i$, and $\sum_i o_{ij}\ge L(f)$ for every
   column $j$.
2. In the composed formula $o_{ij}=o^f_i\,o^g_j$, where $o^f_i$ and $o^g_j$ count the
   leaves of the formulas for $f$ and $g$. A formula for $h\diamond h$ with at most
   $C\,m\,L(h)$ leaves has $\sum_j o_{ij}\le 2C\,L(h)$ for at least half of the rows.
3. *Contexts.* Fix a row $i$ and values $Z$ for the other rows such that $f$ depends on
   its $i$-th input there. The restricted formula computes $g(X_i)$ or its negation and
   keeps leaves of row $i$ only, at least $L(g)$ of them. In the composed formula a
   context can keep as little as one copy of the formula for $g$, a fraction $1/o^f_i$ of
   the leaves of the row. In a formula with $\sum_j o_{ij}\le 2C\,L(g)$ every context keeps at least the
   fraction $1/(2C)$. The same holds for columns and $f$.
4. *Reading.* At the floor one set of leaves serves all contexts of a row, and one set
   serves all contexts of a column. Each leaf belongs at once to a nearly optimal formula
   for the inner function and to a nearly optimal formula for the outer function. The
   composed formula is the opposite extreme: one copy per context.

**Audit.** K-28.

## N55. No self-similar square for a random kernel

**Status.** Derived, 13 Dec 2026. Not audited. Complements N36.

**Claims.**

1. Let $h$ be uniform among the functions on $m\ge6$ bits and let
   $\sigma:\{0,1\}^{m\times m}\to\{0,1\}^m$ be fixed. Then
   $\Pr[\,h\diamond h=h\circ\sigma\,]\le 2\,(3/4)^{2^{m-3}}$.
2. Proof. For points $r\ne r'$ and $c\in\{0,1\}^m$ let $X(r,r';c)$ have row $i$ equal to
   $r$ if $c_i=0$ and to $r'$ if $c_i=1$, and let $\tau(c)=\sigma(X(r,r';c))$. If
   $h(r)=0$ and $h(r')=1$, the identity forces $h(\tau(c))=h(c)$ for all $c$. If
   $h(r)=1$ and $h(r')=0$, it forces $h(\tau(c))=h(\bar c)$ for all $c$. One of the two
   cases has at least $2^{m-1}$ strings $c$ for which the two arguments differ. Take
   $2^{m-3}$ disjoint pairs and reveal $h$ on them. With probability at least
   $1-(3/4)^{2^{m-3}}$ some pair is in its bad case. Then at least $2^{m-2}$ equations
   $h(u)=h(\varphi(u))$ with $\varphi(u)\ne u$ have $u$ outside the revealed points. Each
   $u$ has one equation, and a cycle loses one, so their rank in the values not revealed
   is at least $2^{m-3}$.
3. There are at most $2^{m2^d(3+2\log m)}$ maps $\sigma$ whose $m$ output bits have
   depth at most $d$. So for all but a vanishing fraction of $h$ there is no $\sigma$
   with $h\diamond h=h\circ\sigma$ and all output bits of depth at most
   $m-\log m-\log\log m-7$.
4. *Reading.* The map $\sigma=h^{\times m}$ has depth $D(h)\approx m-\log\log m$. So a
   generic kernel has no self-similar square except through maps that are within about
   $\log m$ of computing the kernel on every row.
5. *Open.* The wider form $h\diamond h=\Phi\circ\Sigma$, with $\Sigma$ of $O(m)$ output
   bits of small depth and $\Phi$ free. Counting allows it when $\Sigma$ has at least $m$
   output bits. A sketch of an argument gives probability $2^{-2^{\Omega(m)}}$ for a fixed
   $\Sigma$: a fibre of $\Sigma$ on which $h\diamond h$ must be constant contains, in
   projection, a box with two values in each of about $m/2$ rows. This is not written
   out.

**Audit.** K-28.

## N56. Three targets, the pattern, and what a proof must use

**Status.** Derived, 13 Dec 2026, on a question of the owner: whether the failed designs
show a pattern that would preclude a refuter of size $n(\log n)^k$, with $n=2^m$. Not
audited. Claims 5 and 6 quote results from memory; K-29 must source them.

**Claims.**

1. *Size and depth.* A formula of size $s$ has depth at most a constant times $\log s$
   (the constant is about 1.8; memory), and a formula of depth $d$ has size at most $2^d$. So "size $n^{O(1)}(\log n)^{O(k)}$" and
   "depth $O(m+k\log m)$" are the same statement. The rule predicts size $n^{\Omega(k)}$.
2. *Three targets.* (T1) Every kernel has depth per level at least $D(h)-O(\log m)$.
   (T2) Almost every kernel has. (T3) The bridge of N7: for the $m$ and $k$ it needs,
   $D(T_{m,k})\ge k\,t(m)$ with $t=\omega(\log m)$; it follows if some kernel has
   $D(h^{\diamond k})\ge k\,t(m)$. One hard kernel at the floor refutes T1. It does not
   refute T2 or T3. T3 falls only if every kernel is at the floor for those $m$ and $k$.
3. *The pattern.* Every design that saved depth carried something across the interface
   by a road other than communication at the node. Four roads were found. (a) Advice
   fixed before the input: it carries the union bound, and it is capped at about
   $\log m$ per level (N50, claim 1). (b) Wires: a wide interface carries an encoding
   (N49). (c) Memory: it carries everything (N50, claim 3). (d) Coincidence in the input:
   a superposition of rows works when the rows do not interfere (N48, claim 4), and for a
   kernel without regularity the adversary makes them interfere.
4. *What never crossed.* Which point of $h^{-1}(b)$ a node realizes. By N52, claim 1,
   this is independent from node to node, and by N53 it is what the hardness of a kernel
   consists of. Every kernel with a regularity that made road (d) work was easy: exact
   self-similarity (N36), a homomorphism to two elements, a threshold, a medial law.
   No hard kernel with such a regularity was found.
5. *What the pattern does not give.* It does not preclude a refuter. To preclude one is
   to show that (a) to (d) are the only roads: that no message can serve the outer game
   and, at once, the inner game of a row that is not yet chosen. In print this is known
   when the inner part is the universal relation, when it is parity, and for strong
   composition (memory: Gavinsky and others 2017; Håstad 1998 and Dinur, Meir 2018; Meir
   2023). There the inner hardness survives the loss of a few bits of information. The
   hardness of a generic kernel does not: two bits make a rectangle monochromatic.
6. *What a proof must do.* (i) It cannot count: there are $2^{2^m}$ functions
   $h^{\diamond k}$ and far more formulas of size $2^m$. (ii) It cannot use a measure
   that is convex, submodular or given by a linear program: these stop at about $N^2$ for
   $N$ variables, that is $2\log m$ per level (memory: Hrubeš and others 2010; Razborov
   1992; Karchmer and others 1995). (iii) It must fail for branching programs (N50). (iv)
   It must fail for wide interfaces (N49). (v) It must leave room for K1: its conclusion
   can be $D(h)-O(\log m)$ per level and no more. (vi) It must handle the hard family of
   N47 and the choice among live rows of N53, claim 5.
7. *One more fact from print (memory).* The multiplexer relation is complete for this
   approach: the rule for the composition of every $f$ with the multiplexer relation
   implies that polynomial time is not contained in logarithmic depth (Meir 2020). The
   game of $T_{m,k}$ on equal tables is of this kind. For a fixed table the two players
   know it, so the cost is the largest $D(h^{\diamond k})$ over all kernels.
8. *A shape test for any candidate refuter.* It is a superposition scheme that survives
   interference, for a kernel without the regularities of claim 4. By N54 it is a
   formula in which one set of leaves per row serves all contexts.

**Audit.** K-29 (claims 5 to 7). K-28 (the rest).

## N57. Computed: the monotone depth of $\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$

**Status.** Computed by the analysis session on 13 Dec 2026, by two programs that agree
(C, 2 s; Python with numpy, 26 s). Not audited. Closes one half of an open cell of sheet
K-15.

**Setting.** $F=\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$ on 9 variables. Monotone formulas:
AND and OR of fan-in 2, variables at the leaves. $F$ has 27 minimal ones and 27 maximal
zeros. A monotone function equals $F$ if and only if it is 1 on the former and 0 on the
latter. So a monotone function is recorded by 54 bits, and AND and OR act bit by bit.

**Claims.**

1. There are 81, 3165 and 2283029 such records for depth at most 1, 2 and 3.
2. A monotone function of depth at most 3 that lies below $F$ accepts at most 4 of the 27
   minimal ones (613 records lie below $F$).
3. A monotone function of depth at most 4 below $F$ accepts at most 8 of the 27 if its
   top gate is OR, and at most 12 if its top gate is AND. The value 12 is attained (369
   pairs); no pair reaches 13.
4. $F$ is self-dual, so a formula of depth 5 can be taken with top gate OR. Its two
   parts lie below $F$ and accept at most $12+12=24<27$ minimal ones. So $F$ has no
   monotone formula of depth 5. With the formula of depth 6 of sheet K-15:
   $D_{\mathrm{mon}}(F)=6=2\,D(\mathrm{MAJ}_3)$.
5. Counting leaves does not give this: the formula of sheet K-15 has 25 leaves, and
   depth 5 has room for 32.
6. *Open.* The depth of $F$ over the basis with negated variables. A search by a SAT
   solver ran into its time limit of 210 seconds at depth 5, and also at depth 6, where a
   formula exists. So that search decides nothing. Also open: the exact number of leaves
   of $F$, between 16 and 25.

**Audit.** K-30.

---

## 3. Issues (rows for "Follow-up issues" in `e2/BOARD.md`)

| ID | Issue | The hand-in must contain | Needs | Status |
|---|---|---|---|---|
| K-27 | Builder. The anatomy of a refuter: N47 to N49 | N47, claims 1 to 3, with proofs; N48, claims 1, 2 and 4, with proofs and the exact constants; N49, claims 1 and 2, with the count of kernels and of formulas written out | K-18 | open |
| K-28 | Builder. The one-bit obstruction: N51 to N55 | N51, claims 1 to 4; N52, claim 1 as a lemma, and claim 4 checked against the lemma on one-sided coins of the package; N53, claims 1 to 3 with the constants; N54, claims 1 to 3; N55, claims 1 to 3 with the rank argument written out, and claim 5 either written out or marked as not obtained | K-27 | open |
| K-29 | Scout. What is in print for N50, N53 and N56 | The multiplexer relation in Meir 2020 and in Edmonds and others 2001: the definition (are the two functions promised equal), the completeness statement, what is proved; the ceilings of N56, claim 6 (ii), each from its source with the exact statement; the three known cases of N56, claim 5, each with the hypothesis on the inner part; whether the remark of N53, claim 5, on the choice among live rows is in print | K-07, K-21 | open |
| K-30 | Computation. Tiny squares | (i) The two programs for N57 re-run, logs filed. (ii) The depth of $\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$ over the basis with negations: depth 5 decided, by the SAT program with longer limits or by records on all 512 inputs with refinement. (iii) The exact number of leaves of the same function. (iv) The same two numbers for every kernel on 3 bits, up to symmetry | K-15 | open |

---

## 4. Where an error would most likely sit

1. N49, claim 2. The count of kernels: that two permutations give the same kernel only if
   they differ by a linear map. The lower bound needs it; the upper bound of claim 1 does
   not.
2. N50, claim 3. The parameters. The theorem on sheet M-07 has a condition on the fan-in
   and the size of the values. It was not checked for values of one bit and one table for
   all nodes.
3. N52, claim 4. It reads the ceiling of the package as "the union bound is amortized,
   the choice of the coin is not". The package proves a ceiling for its own protocol. The
   reading is wider than the proof.
4. N53, claim 5, and N56, claim 5. "Not excluded" and "not known" rest on memory of the
   literature. K-29 decides.
5. N55, claim 2. The independence of the events for different pairs, and the rank of the
   equations after the points of the pairs are revealed.
6. N56, claim 6 (ii). The ceilings are quoted from memory. Their exact form (which
   measures, which exponent) must come from the sources.
7. N57. The reduction to 54 points holds for monotone formulas only. The program does
   not build the formula of depth 6; it checks that the composed formula has the right
   record.

---

## 5. Sources added by this file

None was read in full by the analysis session. The identifiers were resolved at Crossref
on 13 Dec 2026, except where a line says otherwise.

- Hrubeš, Jukna, Kulikov, Pudlák. On convex complexity measures. 2010.
  doi:10.1016/j.tcs.2010.02.004
- Karchmer, Kushilevitz, Nisan. Fractional covers and communication complexity. 1995.
  doi:10.1137/S0895480192238482
- Razborov. On submodular complexity measures. 1992. No identifier resolved (memory).
- Meir. Toward better depth lower bounds: two results on the multiplexor relation. 2020.
  doi:10.1007/s00037-020-00194-8
- Edmonds, Impagliazzo, Rudich, Sgall. Communication complexity towards lower bounds on
  circuit depth. 2001. doi:10.1007/s00037-001-8195-x
- Tardos, Zwick. The communication complexity of the universal relation. 1997.
  doi:10.1109/CCC.1997.612320
- Dinur, Meir. Toward the KRW composition conjecture: cubic formula lower bounds via
  communication complexity. 2018. doi:10.1007/s00037-017-0159-x
- Håstad. The shrinkage exponent of de Morgan formulas is 2. 1998.
  doi:10.1137/S0097539794261556
- Meir. Toward better depth lower bounds: a KRW-like theorem for strong composition.
  2023. doi:10.1109/FOCS57990.2023.00064
- de Rezende, Meir, Nordström, Pitassi, Robere. KRW composition theorems via lifting.
  2020. doi:10.1109/FOCS46700.2020.00013
- Laplante, Lee, Szegedy. The quantum adversary method and classical formula size lower
  bounds. 2006. doi:10.1007/s00037-006-0212-7 (for N57, claim 6: bounds on the leaves of
  iterated majority; memory)
- Karchmer, Raz, Wigderson. Super-logarithmic depth lower bounds via the direct sum in
  communication complexity. 1995. doi:10.1007/BF01206317
- Already in the repository: Gavinsky, Meir, Weinstein, Wigderson 2017; Chukhin,
  Kulikov, Mihajlin 2025; Cook, Mertz (sheet M-07).
