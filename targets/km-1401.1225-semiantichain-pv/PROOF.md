# Complexity of Largest Semiantichains and Deciding the Saks–West Conjecture in Poset Products

**Target:** `km-1401.1225-semiantichain-pv`
**Source:** Bartłomiej Bosek, Stefan Felsner, Kolja Knauer, and Grzegorz Matecki, *"On the Duality of Semiantichains and Unichain Coverings"*, `arXiv:1401.1225v1` (Jan. 6, 2014; conference version *"News about Semiantichains and Unichain Coverings"*, *Proc. CSR 2012*, LNCS **7353**, pp. 43–51, `doi:10.1007/978-3-642-30642-6_5`, 2012), §4.2 *Open problems* (`full-semi-uni-arxiv.tex`, lines 789–794).

---

## Verbatim Open Problems Resolved

In §4.2 (*Open problems*, `arXiv:1401.1225v1` lines 789–794), Bosek, Felsner, Knauer, and Matecki ask:

> *"Another set of questions arises when considering complexity issues. How hard are the optimization problems of determining the size of a largest **semiantichain** or a smallest **unichain covering** for a given $P \times Q$? What is the complexity of deciding whether $P \times Q$ satisfies the Saks–West Conjecture? In particular, what can be said about the above questions in the case that $Q$ is the poset $V$ from Figure~\ref{fig:bad-exm}."*

We settle **two** of the three general complexity questions completely, with sharp fixed-factor refinements:

1. **Theorem 1 (Largest Semiantichain):** Determining the size $\alpha(G_P \mathbin{\square} G_Q)$ of a largest semiantichain in $P \times Q$ is **$\mathsf{NP}$-complete** (and $\mathsf{APX}$-hard), even when $P = W_{3, 2, 1}$ is the fixed $6$-element weak order of height $3$ and $Q$ is a height-$2$ poset ($G_Q$ bipartite). This hits the exact height boundary: if both $P$ and $Q$ have height $\le 2$, then $G_P \mathbin{\square} G_Q$ is bipartite and $\alpha = \theta$ is computable in polynomial time (`1401.1225v1` §1.1); if either factor is a chain, Greene–Kleitman puts $\alpha = \theta$ in $\mathsf{P}$.
2. **Theorem 2 (Deciding the Saks–West Conjecture):** Deciding whether $P \times Q$ satisfies the Saks–West Conjecture ($\alpha(G_P \mathbin{\square} G_Q) = \theta(G_P \mathbin{\square} G_Q)$) is **$\mathsf{NP}$-complete**, even when $P = W_{4, 3, 2, 1}$ is the fixed $10$-element weak order of height $4$ and $Q$ is a height-$4$ poset.

Both proofs are completely self-contained, relying only on the $\mathsf{NP}$-completeness of `Maximum Independent Set` (Theorem 1) and `3-SAT` (Theorem 2). All unichain coverings, fractional semiantichains, and soundness arguments are given explicitly in elementary closed form (no König edge-coloring theorem or LP duality theorem is needed as a black box). Section 4 explicitly documents the remaining open parts of the authors' question (smallest unichain covering $\theta(G_P \mathbin{\square} G_Q)$ in general and the restricted fixed-$V$ case $Q = V$).

---

## 1. Preliminaries

For a finite poset $P = (P, \le_P)$, its **comparability graph** $G_P$ has vertex set $P$ and an edge between distinct $u, v \in P$ iff $u <_P v$ or $v <_P u$. Cliques of $G_P$ are chains of $P$, and independent sets of $G_P$ are antichains of $P$. The **height** $h(P)$ is the maximum size of a chain in $P$, and the **width** $w(P)$ is the maximum size of an antichain in $P$.

For finite posets $P$ and $Q$, the **Cartesian product** $G_P \mathbin{\square} G_Q$ has vertex set $P \times Q$ and edges $(p, q) \sim (p', q')$ iff either ($p = p'$ and $q \sim_{G_Q} q'$) or ($q = q'$ and $p \sim_{G_P} p'$). As established in `1401.1225v1` §1.1:
- A **unichain** of $P \times Q$ is either a **vertical unichain** $C \times \{q\}$ ($C$ a chain of $P$, $q \in Q$) or a **horizontal unichain** $\{p\} \times D$ ($p \in P$, $D$ a chain of $Q$). Unichains are precisely the cliques of $G_P \mathbin{\square} G_Q$.
- A **semiantichain** of $P \times Q$ is a subset $S \subseteq P \times Q$ intersecting every unichain in at most one element—equivalently, an independent set of $G_P \mathbin{\square} G_Q$.
- The maximum size of a semiantichain is $\alpha(G_P \mathbin{\square} G_Q)$, the minimum number of unichains covering $P \times Q$ is $\theta(G_P \mathbin{\square} G_Q)$, weak duality $\alpha(G_P \mathbin{\square} G_Q) \le \theta(G_P \mathbin{\square} G_Q)$ always holds, and $P \times Q$ satisfies the **Saks–West Conjecture** iff $\alpha(G_P \mathbin{\square} G_Q) = \theta(G_P \mathbin{\square} G_Q)$.

For integers $\mu = (\mu_1, \dots, \mu_k)$ with $\mu_1 \ge \mu_2 \ge \dots \ge \mu_k \ge 1$, the **weak order** $W_\mu$ has height $k$ and is partitioned into $k$ antichain levels $L_1, \dots, L_k$ with $|L_i| = \mu_i$ and $a <_{W_\mu} b$ iff $a \in L_i$, $b \in L_j$ with $i < j$. We index the elements of $L_i$ as $(i - 1, r)$ for $0 \le r < \mu_i$ (so $W_\mu$ has $\sum_{i=1}^k \mu_i$ elements).

**Proposition 1 (Weak-Order Semiantichain Formula; cf. `1401.1225v1` Prop. 3.1).**
*For every weak order $W_\mu$ ($\mu_1 \ge \dots \ge \mu_k \ge 1$) and every finite poset $Q$,*
$$\alpha\bigl(G_{W_\mu} \mathbin{\square} G_Q\bigr) \;=\; \max\Bigl\{\sum_{i = 1}^{k} \mu_i |B_i| \;:\; B_1, \dots, B_k \subseteq Q \text{ pairwise disjoint antichains}\Bigr\}.$$
*Proof.* Given pairwise disjoint antichains $B_1, \dots, B_k \subseteq Q$, the set $S = \bigsqcup_{i=1}^k (L_i \times B_i)$ is a semiantichain of size $\sum_{i=1}^k \mu_i |B_i|$: every row $p \in L_i$ contains the antichain $B_i$, and every column $q \in Q$ intersects at most one level $L_i$ (an antichain of $W_\mu$). Conversely, let $S \subseteq W_\mu \times Q$ be any semiantichain. For each $p \in W_\mu$, the slice $S(p) := \{q \in Q : (p, q) \in S\}$ is an antichain of $Q$. Because every element of $L_i$ is comparable to every element of $L_j$ for $i \neq j$, the sets $S(L_i) := \bigcup_{p \in L_i} S(p)$ ($1 \le i \le k$) are pairwise disjoint. Picking $p_i^* \in L_i$ maximizing $|S(p)|$ over $p \in L_i$ and setting $B_i := S(p_i^*) \subseteq S(L_i)$ gives pairwise disjoint antichains $B_1, \dots, B_k$ of $Q$ with $|S| = \sum_{i=1}^k \sum_{p \in L_i} |S(p)| \le \sum_{i=1}^k \mu_i |B_i|$. $\square$

Equivalently, pairwise disjoint antichains $(B_1, \dots, B_k)$ of $Q$ correspond bijectively to **partial $k$-colorings** $c : Q \to \{0, 1, \dots, k\}$ ($c(q) = i \iff q \in B_i$; $c(q) = 0 \iff q \notin \bigcup_{i=1}^k B_i$) such that comparable elements never share a nonzero color, with total weight $W(c) := \sum_{q \in Q} w(c(q))$, where $w(i) := \mu_i$ for $1 \le i \le k$ and $w(0) := 0$.

**Proposition 2 (Elementary Fractional Weak Duality).**
*Let $x : P \times Q \to \mathbb{R}_{\ge 0}$ satisfy $\sum_{v \in U} x(v) \le 1$ for every unichain $U$ of $P \times Q$. Then $\sum_{v \in P \times Q} x(v) \le \theta(G_P \mathbin{\square} G_Q)$.*
*Proof.* For any unichain covering $\mathcal{U}$ of $P \times Q$, since $x \ge 0$ and $\bigcup_{U \in \mathcal{U}} U = P \times Q$,
$$\sum_{v \in P \times Q} x(v) \;\le\; \sum_{U \in \mathcal{U}} \sum_{v \in U} x(v) \;\le\; \sum_{U \in \mathcal{U}} 1 \;=\; |\mathcal{U}|. \qquad \square$$

In particular, for $P = W_\mu$, any nonnegative table $f : Q \times \{1, \dots, k\} \to \mathbb{R}_{\ge 0}$ satisfying
$$\sum_{i = 1}^{k} f(q, i) \;\le\; 1 \quad (\forall q \in Q) \qquad \text{and} \qquad \sum_{q \in D} f(q, i) \;\le\; 1 \quad (\forall \text{ chain } D \subseteq Q,\;\; \forall i \in \{1, \dots, k\})$$
defines $x(p, q) := f(q, i)$ for $p \in L_i$. Every vertical unichain $C \times \{q\}$ intersects each level $L_i$ in at most one point, so $\sum_{p \in C} x(p, q) \le \sum_{i=1}^k f(q, i) \le 1$; every horizontal unichain $\{p\} \times D$ ($p \in L_i$) satisfies $\sum_{q \in D} x(p, q) = \sum_{q \in D} f(q, i) \le 1$. Proposition 2 therefore yields
$$\sum_{q \in Q} \sum_{i = 1}^{k} \mu_i\, f(q, i) \;=\; \sum_{(p, q) \in W_\mu \times Q} x(p, q) \;\le\; \theta\bigl(G_{W_\mu} \mathbin{\square} G_Q\bigr).$$

---

## 2. Theorem 1: Computing $\alpha(G_P \mathbin{\square} G_Q)$ is $\mathsf{NP}$-Complete for Fixed $P = W_{3, 2, 1}$ and Height-$2$ $Q$

**Theorem 1.**
*Given a finite height-$2$ poset $Q$ and an integer $K$, deciding whether $\alpha(G_{W_{3, 2, 1}} \mathbin{\square} G_Q) \ge K$ is $\mathsf{NP}$-complete. Consequently, computing the size of a largest semiantichain in $P \times Q$ is $\mathsf{NP}$-hard (and $\mathsf{APX}$-hard), even when $P = W_{3, 2, 1}$ is fixed ($|P| = 6$, $h(P) = 3$) and $h(Q) = 2$.*

### 2.1 Membership in $\mathsf{NP}$ and Construction of $Q(G)$

Membership in $\mathsf{NP}$ is immediate: a semiantichain $S \subseteq W_{3, 2, 1} \times Q$ with $|S| \ge K$ can be checked in polynomial time.

For $\mathsf{NP}$-hardness, we reduce from **Maximum Independent Set (`MIS`)**: given a simple undirected graph $G = (V, E)$ with $|V| = n$, $|E| = m$, and an integer $k$, decide whether $\alpha(G) \ge k$. Fix an arbitrary linear ordering on $V$ so each edge $e \in E$ is written as an ordered pair $(x, y)$ with $x < y$.

By Proposition 1, for $P = W_{3, 2, 1}$ ($\mu = (3, 2, 1)$), $\alpha(G_{W_{3, 2, 1}} \mathbin{\square} G_Q)$ is the maximum weight $W(c) = \sum_{q \in Q} w(c(q))$ of a partial $3$-coloring $c : Q \to \{0, 1, 2, 3\}$ of $G_Q$ with color weights $w(1) = 3$, $w(2) = 2$, $w(3) = 1$, $w(0) = 0$.

Construct a height-$2$ poset $Q(G)$ with minimal antichain $U$ and maximal antichain $W$ (adapting the bipartite sum-coloring gadget of Bar-Noy and Kortsarz [*J. Algorithms* **28**(2):339–365, 1998] directly to partial $3$-colorings with weights $(3, 2, 1)$):
- Place all $n$ vertices of $V$ into $U$.
- For each edge $e = (x, y) \in E$, add $96$ fresh vertices partitioned into $12$ disjoint blocks ($39$ in $U$ and $57$ in $W$):
  - **In $U$ (minimal, $39$ vertices):** $m(A_x)$ (size $3$), $m(A_y)$ (size $3$), $XY$ (size $6$), $I_2(A_x)$ (size $9$), $I_1(m(A_x))$ (size $6$), $I_1(m(XY))$ (size $12$).
  - **In $W$ (maximal, $57$ vertices):** $A_x$ (size $3$), $A_y$ (size $3$), $m(XY)$ (size $6$), $I_1(A_x)$ (size $18$), $I_2(m(A_x))$ (size $3$), $I_1(XY)$ (size $24$).
- **Order relations for edge $e = (x, y)$** (every relation is $u < w$ with $u \in U$ and $w \in W$, so transitivity adds no further relations and $h(Q(G)) = 2$):
  - **Matched pairs** ($1$-to-$1$ matching between equal-size blocks): $m(A_x)[j] < A_x[j]$ ($1 \le j \le 3$), $m(A_y)[j] < A_y[j]$ ($1 \le j \le 3$), and $XY[j] < m(XY)[j]$ ($1 \le j \le 6$).
  - **Complete bipartite relations** ($A < B$ denotes $a < b$ for all $a \in A$, $b \in B$):
    $$\{x\} < A_x, \quad \{y\} < A_y, \quad XY < A_x, \quad XY < A_y,$$
    $$I_2(A_x) < I_1(A_x), \quad I_2(A_x) < A_x, \quad I_1(m(A_x)) < I_2(m(A_x)), \quad m(A_x) < I_2(m(A_x)),$$
    $$XY < I_1(XY), \quad I_1(m(XY)) < m(XY).$$

Clearly $|Q(G)| = n + 96 m$ and $Q(G)$ is constructed in polynomial time.

### 2.2 Exact Reduction Identity

**Claim 1.1.** *For every simple graph $G = (V, E)$ with $|V| = n$ and $|E| = m$,*
$$\alpha\bigl(G_{W_{3, 2, 1}} \mathbin{\square} G_{Q(G)}\bigr) \;=\; 2 n + 249 m + \alpha(G).$$

*Proof of lower bound ($\ge 2 n + 249 m + \alpha(G)$).*
Let $I \subseteq V$ be an independent set of $G$ of size $\alpha(G)$. Define a proper coloring $c : Q(G) \to \{1, 2, 3\}$ as follows:
- Set $c(v) = 1$ (weight $3$) for $v \in I$ and $c(v) = 2$ (weight $2$) for $v \in V \setminus I$. Then $\sum_{v \in V} w(c(v)) = 3 |I| + 2(n - |I|) = 2 n + \alpha(G)$.
- In each edge gadget $e = (x, y) \in E$, color all four $I_1$-blocks ($18 + 6 + 24 + 12 = 60$ vertices) with color $1$ (weight $60 \cdot 3 = 180$), and both $I_2$-blocks ($9 + 3 = 12$ vertices) with color $2$ (weight $12 \cdot 2 = 24$). Since $I$ is independent, $(c(x), c(y)) \neq (1, 1)$:
  - If $(c(x), c(y)) \in \{(1, 2), (2, 2)\}$, set $(A_x, m(A_x), A_y, m(A_y), XY, m(XY)) := (3, 1, 1, 2, 2, 3)$.
  - If $(c(x), c(y)) = (2, 1)$, set $(A_x, m(A_x), A_y, m(A_y), XY, m(XY)) := (1, 3, 2, 1, 3, 2)$.
  Every comparability edge connects vertices of distinct colors, and the six matched blocks contribute $3(1 + 3) + 3(3 + 2) + 6(2 + 1) = 12 + 15 + 18 = 45$. Each edge gadget therefore contributes $180 + 24 + 45 = 249$, yielding $W(c) = 2 n + 249 m + \alpha(G)$.

*Proof of upper bound ($\le 2 n + 249 m + \alpha(G)$).*
Let $c : Q(G) \to \{0, 1, 2, 3\}$ be any valid partial $3$-coloring of $G_{Q(G)}$. We transform $c$ through three non-decreasing stages $W(c) \le W(c_1) \le W(c_2) \le W(c_3)$:

1. **Stage 1 (Block uniformity, $c \to c_1$):** Within each imposing block $B$ (all elements of $B$ have identical neighborhoods), recolor every vertex of $B$ with an element of $\{c(v) : v \in B\}$ maximizing $w(\cdot)$. For each matched pair of blocks $(A, B)$ (every pair $(A[j], B[j])$ has identical external neighborhoods), pick $j^*$ maximizing $w(c(A[j])) + w(c(B[j]))$ and assign $c_1(A[j]) := c(A[j^*])$, $c_1(B[j]) := c(B[j^*])$ for all $j$. This maintains validity, preserves $c|_V$, and satisfies $W(c_1) \ge W(c)$.

2. **Stage 2 (Locking imposing blocks, $c_1 \to c_2$):** In each edge gadget $e = (x, y)$ independently (without altering $c_1|_V$):
   - *Lock $I_1$-blocks to color $1$:*
     - If $c_1(I_1(A_x)) \neq 1$, recolor $I_1(A_x) \to 1$ (gain $\ge 18 \cdot 1 = 18$). If $I_2(A_x)$ was $1$, recolor $I_2(A_x) \to 2$ (loss $9 \cdot 1 = 9$) and, if $A_x$ was $2$, recolor $A_x \to 0$ (loss $3 \cdot 2 = 6$). Net change $\ge 18 - 9 - 6 = +3 > 0$.
     - If $c_1(I_1(m(A_x))) \neq 1$, recolor $I_1(m(A_x)) \to 1$ (gain $\ge 6$). If $I_2(m(A_x))$ was $1$, since $I_2(m(A_x))$ has only two neighboring blocks ($I_1(m(A_x)) = 1$ and $m(A_x)$), at least one color in $\{2, 3\}$ is distinct from $c_1(m(A_x))$; recolor $I_2(m(A_x))$ to that color (loss $\le 3 \cdot (3 - 1) = 6$) without touching $m(A_x)$. Net change $\ge 6 - 6 = 0$.
     - If $c_1(I_1(XY)) \neq 1$, recolor $I_1(XY) \to 1$ (gain $\ge 24$). If $XY$ was $1$, recolor $XY \to 0$ (loss $6 \cdot 3 = 18$). Net change $\ge 24 - 18 = +6 > 0$.
     - If $c_1(I_1(m(XY))) \neq 1$, recolor $I_1(m(XY)) \to 1$ (gain $\ge 12$). If $m(XY)$ was $1$, since $m(XY)$ has only two neighboring blocks ($I_1(m(XY)) = 1$ and $XY$), recolor $m(XY)$ to a color in $\{2, 3\} \setminus \{c_1(XY)\}$ (loss $\le 6 \cdot (3 - 1) = 12$). Net change $\ge 12 - 12 = 0$.
   - *Lock $I_2$-blocks to color $2$:* Now all $I_1$-blocks have color $1$, so neither $I_2(A_x)$ nor $I_2(m(A_x))$ can have color $1$.
     - If $c_1(I_2(A_x)) \neq 2$ (weight $\le 1$), recolor $I_2(A_x) \to 2$ (gain $\ge 9 \cdot 1 = 9$); if $A_x$ was $2$, recolor $A_x \to 0$ (loss $3 \cdot 2 = 6$). Net change $\ge 9 - 6 = +3 > 0$.
     - If $c_1(I_2(m(A_x))) \neq 2$ (weight $\le 1$), recolor $I_2(m(A_x)) \to 2$ (gain $\ge 3$). If $m(A_x)$ was $2$: if $A_x \neq 3$, recolor $m(A_x) \to 3$ (loss $3$, net $\ge 0$); if $A_x = 3$, since $m(A_x)$'s only neighboring blocks are $A_x = 3$ and $I_2(m(A_x)) = 2$, recolor $m(A_x) \to 1$ (gain $+3$, net $\ge +6$).

3. **Stage 3 (Eliminating $(1, 1)$ edges on $V$, $c_2 \to c_3$):**
   Notice that once all imposing blocks are locked ($I_1 = 1$, $I_2 = 2$), in any edge gadget $e = (x, y)$:
   - $A_x, m(A_x) \in \{1, 3, 0\}$ are matched $\implies w(A_x) + w(m(A_x)) \le 3(3 + 1) = 12$;
   - $A_y, m(A_y) \in \{1, 2, 3, 0\}$ are matched $\implies w(A_y) + w(m(A_y)) \le 3(3 + 2) = 15$;
   - $XY, m(XY) \in \{2, 3, 0\}$ are matched $\implies w(XY) + w(m(XY)) \le 6(2 + 1) = 18$;
   so the six matched blocks contribute at most $12 + 15 + 18 = 45$ (and the imposing blocks contribute $204$, giving at most $249$ per edge).

   Now, while there exists an edge $e = (x, y) \in E$ with $c_2(x) = c_2(y) = 1$:
   Since $x = 1$ and $I_2(A_x) = 2$, we have $c_2(A_x) \in \{3, 0\}$; since $y = 1$, $c_2(A_y) \in \{2, 3, 0\}$.
   - *Subcase (i): $c_2(A_x) = 3$ and $c_2(A_y) = 2$.* Since $XY$ sees $I_1(XY) = 1$, $A_y = 2$, and $A_x = 3$, we have $c_2(XY) = 0$, so $w(XY) + w(m(XY)) \le 6(0 + 2) = 12$ and the six matched blocks contribute at most $12 + 15 + 12 = 39$. Recolor $x \to 0$ (loss $3$, creating no conflicts on any other edge) and recolor the six matched blocks of $e$ to $(A_x, m(A_x), A_y, m(A_y), XY, m(XY)) := (1, 3, 2, 1, 3, 2)$ (valid since $x = 0, y = 1$; matched weight $= 45$). Net change $\ge (45 - 39) - 3 = +3 > 0$.
   - *Subcase (ii): $c_2(A_x) = 0$.* Then $w(A_x) + w(m(A_x)) \le 3(0 + 3) = 9$, so the six matched blocks contribute at most $9 + 15 + 18 = 42$. Recolor $x \to 0$ (loss $3$) and recolor the six matched blocks of $e$ to $(1, 3, 2, 1, 3, 2)$ (weight $45$). Net change $\ge (45 - 42) - 3 = 0$.
   - *Subcase (iii): $c_2(A_x) = 3$ and $c_2(A_y) \in \{3, 0\}$.* Then $w(A_y) + w(m(A_y)) \le 3(1 + 3) = 12$, so the six matched blocks contribute at most $12 + 12 + 18 = 42$. Recolor $y \to 0$ (loss $3$, creating no conflicts on any other edge) and recolor the six matched blocks of $e$ to $(3, 1, 1, 2, 2, 3)$ (valid since $x = 1, y = 0$; weight $45$). Net change $\ge (45 - 42) - 3 = 0$.

   Each iteration strictly reduces $|\{v \in V : c_2(v) = 1\}|$, so Stage 3 terminates at a valid coloring $c_3$ with $W(c_3) \ge W(c)$ in which $I := \{v \in V : c_3(v) = 1\}$ is an independent set of $G$ ($|I| \le \alpha(G)$). Every $v \in V \setminus I$ has $w(c_3(v)) \le 2$, so $\sum_{v \in V} w(c_3(v)) \le 3|I| + 2(n - |I|) \le 2 n + \alpha(G)$, and each of the $m$ edge gadgets contributes at most $249$. Hence
   $$W(c) \;\le\; W(c_3) \;\le\; 2 n + 249 m + \alpha(G).$$

Therefore $\alpha(G_{W_{3, 2, 1}} \mathbin{\square} G_{Q(G)}) \ge 2 n + 249 m + k \iff \alpha(G) \ge k$, completing the proof of Theorem 1. (On bounded-degree graphs $\Delta(G) \le 4$, where $m \le 2 n$ and $\alpha(G) \ge n / 5$, the same identity is an $L$-reduction with $\alpha_{\mathrm{L}} = O(1), \beta_{\mathrm{L}} = 1$, establishing $\mathsf{APX}$-hardness as well.) $\square$

---

## 3. Theorem 2: Deciding the Saks–West Conjecture is $\mathsf{NP}$-Complete for Fixed $P = W_{4, 3, 2, 1}$ and Height-$4$ $Q$

**Theorem 2.**
*Given a finite height-$4$ poset $Q$, deciding whether $W_{4, 3, 2, 1} \times Q$ satisfies the Saks–West Conjecture—i.e., whether $\alpha(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_Q) = \theta(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_Q)$—is $\mathsf{NP}$-complete. Consequently, deciding whether a general poset product $P \times Q$ satisfies the Saks–West Conjecture is $\mathsf{NP}$-complete.*

### 3.1 Membership in $\mathsf{NP}$

For any pair of finite posets $(P, Q)$, since weak duality $\alpha(G_P \mathbin{\square} G_Q) \le \theta(G_P \mathbin{\square} G_Q)$ always holds, we have $\alpha(G_P \mathbin{\square} G_Q) = \theta(G_P \mathbin{\square} G_Q)$ iff there exist a semiantichain $S \subseteq P \times Q$ and a unichain covering $\mathcal{U}$ of $P \times Q$ with $|S| = |\mathcal{U}|$. Both conditions (that $S$ is an independent set of $G_P \mathbin{\square} G_Q$, that every $U \in \mathcal{U}$ is a clique of $G_P \mathbin{\square} G_Q$, that $\bigcup_{U \in \mathcal{U}} U = P \times Q$, and that $|S| = |\mathcal{U}|$) are verifiable in time polynomial in $|P| + |Q|$. Hence the Saks–West decision problem belongs to $\mathsf{NP}$.

### 3.2 Construction of the `3-SAT` Reduction $Q(\Phi)$

Fix $P = W_{4, 3, 2, 1}$ ($\mu = (4, 3, 2, 1)$, $10$ elements partitioned into $L_1 = \{(0, r) : 0 \le r \le 3\}$, $L_2 = \{(1, r) : 0 \le r \le 2\}$, $L_3 = \{(2, r) : 0 \le r \le 1\}$, $L_4 = \{(3, 0)\}$). By Proposition 1, decomposable semiantichains of $W_{4, 3, 2, 1} \times Q$ correspond to partial $4$-colorings $c : Q \to \{0, 1, 2, 3, 4\}$ with weights $w(1) = 4$, $w(2) = 3$, $w(3) = 2$, $w(4) = 1$, $w(0) = 0$.

Given a `3-SAT` formula $\Phi$ with $n$ Boolean variables $v_1, \dots, v_n$ and $m$ clauses $C_1, \dots, C_m$ (where $C_j = (\ell_{j, 1} \lor \ell_{j, 2} \lor \ell_{j, 3})$ has three distinct literals from $\{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$—any clause with repeated literals or a complementary pair can be simplified or padded trivially), we construct a height-$4$ poset $Q(\Phi)$ on $58 n + 37 m$ elements by assembling two constant-size gadgets:

#### Variable Gadget $H_2(x, \bar{x})$ ($58$ elements, height $2$)
For each variable $v_i$, create a copy $H_2^{(i)}$ of the height-$2$ poset $H_2(x, \bar{x})$ on $30$ minimal elements $U_2$ and $28$ maximal elements $W_2$ ($|H_2| = 58$):
- **Minimal blocks $U_2$ ($30$ elements):** $x$ ($1$), $\bar{x}$ ($1$), $m(A_1)$ ($2$), $m(A_2)$ ($2$), $XY$ ($2$), $I_2(A_1)$ ($5$), $I_1(m(A_1))$ ($10$), $I_1(m(XY))$ ($7$).
- **Maximal blocks $W_2$ ($28$ elements):** $A_1$ ($2$), $A_2$ ($2$), $m(XY)$ ($2$), $I_1(A_1)$ ($10$), $I_2(m(A_1))$ ($5$), $I_1(XY)$ ($7$).
- **Order relations** (all $u < w$ with $u \in U_2$, $w \in W_2$; height $2$):
  - **Matched pairs** ($1$-to-$1$): $m(A_1)[r] < A_1[r]$, $m(A_2)[r] < A_2[r]$, $XY[r] < m(XY)[r]$ ($r \in \{0, 1\}$).
  - **Complete bipartite relations:** $\{x\} < A_1$, $\{\bar{x}\} < A_2$, $XY < A_1$, $XY < A_2$, $I_2(A_1) < I_1(A_1)$, $I_2(A_1) < A_1$, $I_1(m(A_1)) < I_2(m(A_1))$, $m(A_1) < I_2(m(A_1))$, $XY < I_1(XY)$, $I_1(m(XY)) < m(XY)$.

Note that $x$ and $\bar{x}$ are minimal and incomparable in $H_2(x, \bar{x})$.

#### Clause Gadget $H_3(a, b, c)$ ($37$ internal elements $H_3^{\mathrm{int}}$, height $4$)
For each clause $C_j = (\ell_{j, 1} \lor \ell_{j, 2} \lor \ell_{j, 3})$, let $(a, b, c) := (\bar{\ell}_{j, 1}, \bar{\ell}_{j, 2}, \bar{\ell}_{j, 3})$ be the three negated literal vertices (already present as minimal elements of their respective variable gadgets $H_2^{(i)}$). Under the convention that color $1$ encodes TRUE and color $2$ encodes FALSE, clause $C_j$ is falsified if and only if $(c(a), c(b), c(c)) = (1, 1, 1)$.

Add a disjoint copy $H_3^{\mathrm{int}}(C_j)$ of the following $37$-element height-$4$ poset (indexing elements from $0$):
- **Branch 1 ($14$ elements):** $A_1$ ($1$), $m(A_1)$ ($1$), $I_{3, 1a}$ ($1$), $I_{2, 1a}$ ($2$), $I_{1, 1a}$ ($3$), $I_{3, 1m}$ ($1$), $I_{2, 1m}$ ($2$), $I_{1, 1m}$ ($3$), with complete-block cover relations
  $$I_{3, 1a} < I_{2, 1a} < I_{1, 1a}, \quad I_{2, 1a} < A_1, \quad I_{3, 1m} < I_{2, 1m} < I_{1, 1m}, \quad I_{2, 1m} < m(A_1) < A_1.$$
- **Branch 2 ($12$ elements):** $A_2$ ($1$), $m(A_2)$ ($1$), $I_{2, 2a}$ ($2$), $I_{1, 2a}$ ($3$), $I_{2, 2m}$ ($2$), $I_{1, 2m}$ ($3$), with
  $$I_{2, 2a} < I_{1, 2a}, \quad I_{2, 2a} < A_2, \quad I_{2, 2m} < I_{1, 2m}, \quad I_{2, 2m} < m(A_2) < A_2.$$
- **Branch 3 ($2$ elements):** $m(A_3)$ ($1$) $< A_3$ ($1$).
- **Center detector ($9$ elements):** $XYZ$ ($1$), $m_1$ ($1$), $m_2$ ($1$), $I_{1, XYZ}$ ($2$), $I_{1, m_1}$ ($2$), $I_{1, m_2}$ ($2$), with
  $$XYZ < m_1 < m_2, \quad XYZ < A_1, \quad XYZ < A_2, \quad XYZ < A_3, \quad XYZ < I_{1, XYZ}, \quad m_1 < I_{1, m_1}, \quad m_2 < I_{1, m_2}.$$
- **Attachment to literal vertices $(a, b, c)$:** add the three cover relations
  $$a < A_1, \qquad b < A_2, \qquad c < A_3.$$

Take the transitive closure to obtain $Q(\Phi)$.

**Observation (Zero Cross-Gadget Transitivity and Height $4$).**
Every literal vertex $u \in \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$ is minimal in $Q(\Phi)$, and every vertex $A_1, A_2, A_3$ in every $H_3^{\mathrm{int}}(C_j)$ and $A_1, A_2$ in every $H_2^{(i)}$ is maximal in $Q(\Phi)$. Consequently, taking the transitive closure adds **zero** comparability relations between distinct variable gadgets, **zero** comparability relations between distinct clause gadgets, and **zero** comparability relations between any literal $u$ and any vertex of $H_3^{\mathrm{int}}(C_j)$ other than the single maximal element $A_r^{(j)}$ ($r \in \{1, 2, 3\}$) to which $u$ is directly attached. The longest chains in $Q(\Phi)$ have length $4$ (e.g., $I_{3, 1m} < I_{2, 1m} < m(A_1) < A_1$ and $XYZ < m_1 < m_2 < I_{1, m_2}$), so $h(Q(\Phi)) = 4$. Moreover, $Q(\Phi)$ partitions vertex-disjointly as
$$Q(\Phi) \;=\; \bigsqcup_{i = 1}^{n} V\bigl(H_2^{(i)}\bigr) \;\sqcup\; \bigsqcup_{j = 1}^{m} V\bigl(H_3^{\mathrm{int}}(C_j)\bigr).$$

---

### 3.3 Explicit Unichain Covers ($\theta \le 209 n + 124 m$)

**Lemma 2.1.** *For every `3-SAT` formula $\Phi$ with $n$ variables and $m$ clauses,*
$$\theta\bigl(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)}\bigr) \;\le\; 209 n + 124 m.$$

*Proof.* Because $Q(\Phi)$ is the disjoint union of the $n$ subposets $H_2^{(i)}$ and the $m$ subposets $H_3^{\mathrm{int}}(C_j)$, it suffices to exhibit an explicit $209$-unichain cover $\mathcal{U}_2$ of $W_{4, 3, 2, 1} \times H_2$ and an explicit $124$-unichain cover $\mathcal{U}_3$ of $W_{4, 3, 2, 1} \times H_3^{\mathrm{int}}$.

**(a) Explicit $209$-unichain cover $\mathcal{U}_2$ of $W_{4, 3, 2, 1} \times H_2$ ($580$ points).**
We place $41$ horizontal $2$-unichains $\{p\} \times \{u, w\}$ across six rows $p$ of $W_{4, 3, 2, 1}$ as explicit matchings $F(p)$ of $G_{H_2}$:
- $F(2, 1)$ ($1$ edge): $(XY[1], A_1[0])$.
- $F(1, 1)$ ($2$ edges): $(XY[1], A_2[1]),\; (I_2(A_1)[1], A_1[0])$.
- $F(1, 2)$ ($6$ edges): $(XY[0], m(XY)[0]),\; (XY[1], m(XY)[1]),\; (I_2(A_1)[0], A_1[0]),\; (I_2(A_1)[2], A_1[1]),\; (m(A_1)[0], I_2(m(A_1))[0]),\; (m(A_1)[1], I_2(m(A_1))[1])$.
- $F(0, 1)$ ($18$ edges): $(x, A_1[0]),\; (\bar{x}, A_2[1]),\; (m(A_1)[1], A_1[1]),\; (m(A_2)[0], A_2[0]),\; (I_2(A_1)[r], I_1(A_1)[r])$ for $0 \le r \le 4$, $(I_1(m(A_1))[r], I_2(m(A_1))[r])$ for $0 \le r \le 4$, $(XY[0], I_1(XY)[0]),\; (XY[1], I_1(XY)[1]),\; (I_1(m(XY))[0], m(XY)[0]),\; (I_1(m(XY))[1], m(XY)[1])$.
- $F(0, 2)$ ($12$ edges): $(m(A_1)[0], A_1[0]),\; (m(A_1)[1], A_1[1]),\; (m(A_2)[1], A_2[1]),\; (I_2(A_1)[0], I_1(A_1)[5]),\; (I_2(A_1)[1], I_1(A_1)[6]),\; (I_2(A_1)[2], I_1(A_1)[7]),\; (I_1(m(A_1))[5], I_2(m(A_1))[0]),\; (I_1(m(A_1))[6], I_2(m(A_1))[1]),\; (XY[0], I_1(XY)[2]),\; (XY[1], I_1(XY)[3]),\; (I_1(m(XY))[2], m(XY)[0]),\; (I_1(m(XY))[3], m(XY)[1])$.
- $F(0, 3)$ ($2$ edges): $(m(A_1)[0], A_1[0]),\; (XY[1], I_1(XY)[4])$.
- $F(p) = \emptyset$ for $p \in \{(0, 0), (1, 0), (2, 0), (3, 0)\}$.

(Total horizontal unichains: $1 + 2 + 6 + 18 + 12 + 2 = 41$. Every pair in every $F(p)$ is a comparability relation of $H_2$, and each $F(p)$ is a matching.)

For each vertex $q \in H_2$ and each level $i \in \{1, 2, 3, 4\}$, let $R_i(q) \subseteq L_i$ be the set of rows $p \in L_i$ for which $q$ is not incident to any edge in $F(p)$, and set $c(q) := \max_{1 \le i \le 4} |R_i(q)|$. Writing the elements of $R_i(q)$ in any order as $p_{i, 1}(q), \dots, p_{i, |R_i(q)|}(q)$, the $c(q)$ vertical chains
$$C_t(q) := \bigl\{p_{i, t}(q) : 1 \le i \le 4,\; t \le |R_i(q)|\bigr\} \times \{q\} \qquad (1 \le t \le c(q))$$
are valid unichains of $W_{4, 3, 2, 1} \times H_2$ (taking at most one element per level of $W_{4, 3, 2, 1}$) and cover every remaining point $(p, q)$ of column $q$. Checking the exact value $c(q) = \max_{1 \le i \le 4} |R_i(q)|$ across all $58$ vertices of $H_2$:
- $x, \bar{x}$: $|R_i| = (3, 3, 2, 1) \implies c = 3$ each ($6$);
- $A_1[0]$: $|R_i| = (1, 1, 1, 1) \implies c = 1$; $A_1[1]$: $|R_i| = (2, 2, 2, 1) \implies c = 2$ ($3$);
- $m(A_1)[0, 1]$: $|R_i| = (2, 2, 2, 1) \implies c = 2$ each ($4$);
- $A_2[0]$: $|R_i| = (3, 3, 2, 1) \implies c = 3$; $A_2[1]$: $|R_i| = (2, 2, 2, 1) \implies c = 2$ ($5$);
- $m(A_2)[0, 1]$: $|R_i| = (3, 3, 2, 1) \implies c = 3$ each ($6$);
- $XY[0]$: $|R_i| = (2, 2, 2, 1) \implies c = 2$; $XY[1]$: $|R_i| = (1, 1, 1, 1) \implies c = 1$ ($3$);
- $m(XY)[0, 1]$: $|R_i| = (2, 2, 2, 1) \implies c = 2$ each ($4$);
- $I_2(A_1)[0..2]$: $|R_i| = (2, 2, 2, 1) \implies c = 2$ each; $I_2(A_1)[3..4]$: $|R_i| = (3, 3, 2, 1) \implies c = 3$ each ($12$);
- $I_1(A_1)[0..7]$: $c = 3$ each; $I_1(A_1)[8..9]$: $c = 4$ each ($32$);
- $I_2(m(A_1))[0..1]$: $|R_i| = (2, 2, 2, 1) \implies c = 2$ each; $I_2(m(A_1))[2..4]$: $|R_i| = (3, 3, 2, 1) \implies c = 3$ each ($13$);
- $I_1(m(A_1))[0..6]$: $c = 3$ each; $I_1(m(A_1))[7..9]$: $c = 4$ each ($33$);
- $I_1(XY)[0..4]$: $c = 3$ each; $I_1(XY)[5..6]$: $c = 4$ each ($23$);
- $I_1(m(XY))[0..3]$: $c = 3$ each; $I_1(m(XY))[4..6]$: $c = 4$ each ($24$).

Summing gives $\sum_{q \in H_2} c(q) = 6 + 3 + 4 + 5 + 6 + 3 + 4 + 12 + 32 + 13 + 33 + 23 + 24 = 168$ vertical unichains, hence $|\mathcal{U}_2| = 41 + 168 = 209$.

**(b) Explicit $124$-unichain cover $\mathcal{U}_3$ of $W_{4, 3, 2, 1} \times H_3^{\mathrm{int}}$ ($370$ points).**
First, for any chain $D$ of length $\ell \in \{1, 2, 3, 4\}$, $W_{4, 3, 2, 1} \times D$ is covered by exactly $s(\ell) := \sum_{i=1}^\ell (5 - i)$ unichains ($s(1) = 4$, $s(2) = 7$, $s(3) = 9$, $s(4) = 10$): partition the $10$ rows of $W_{4, 3, 2, 1}$ into four disjoint vertical chains $V_0 = \{(0,0),(1,0),(2,0),(3,0)\}$ ($|V_0| = 4$), $V_1 = \{(0,1),(1,1),(2,1)\}$ ($|V_1| = 3$), $V_2 = \{(0,2),(1,2)\}$ ($|V_2| = 2$), $V_3 = \{(0,3)\}$ ($|V_3| = 1$). Take vertical unichains $V_t \times \{q\}$ for all $q \in D$ and $0 \le t < 5 - \ell$ (count $\ell(5 - \ell)$), plus horizontal unichains $\{p\} \times D$ for all $p \in \bigcup_{t = 5 - \ell}^{3} V_t$ (count $\sum_{t = 5 - \ell}^{3} (4 - t) = \frac{\ell(\ell - 1)}{2}$); the total is $\ell(5 - \ell) + \frac{\ell(\ell - 1)}{2} = \frac{\ell(9 - \ell)}{2} = s(\ell)$.

Now partition all $37$ vertices of $H_3^{\mathrm{int}}$ into $21$ pairwise disjoint chains:
- **Two $4$-chains** ($2 \times 10 = 20$): $(I_{3, 1m}[0] < I_{2, 1m}[0] < m(A_1) < A_1)$, $(XYZ < m_1 < m_2 < I_{1, m_2}[0])$.
- **Two $3$-chains** ($2 \times 9 = 18$): $(I_{3, 1a}[0] < I_{2, 1a}[0] < I_{1, 1a}[0])$, $(I_{2, 2m}[0] < m(A_2) < A_2)$.
- **Six $2$-chains** ($6 \times 7 = 42$): $(I_{2, 1m}[1] < I_{1, 1m}[0])$, $(I_{2, 1a}[1] < I_{1, 1a}[1])$, $(I_{2, 2m}[1] < I_{1, 2m}[0])$, $(I_{2, 2a}[0] < I_{1, 2a}[0])$, $(I_{2, 2a}[1] < I_{1, 2a}[1])$, $(m(A_3) < A_3)$.
- **Eleven $1$-chains** ($11 \times 4 = 44$): $I_{1, 1m}[1], I_{1, 1m}[2], I_{1, 1a}[2], I_{1, 2m}[1], I_{1, 2m}[2], I_{1, 2a}[2], I_{1, m_2}[1], I_{1, m_1}[0], I_{1, m_1}[1], I_{1, XYZ}[0], I_{1, XYZ}[1]$.

Check vertex count: $2(4) + 2(3) + 6(2) + 11(1) = 37$. Total unichains: $|\mathcal{U}_3| = 20 + 18 + 42 + 44 = 124$. Taking the union over all $n$ variable gadgets and $m$ clause gadgets gives $\theta(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)}) \le 209 n + 124 m$. $\square$

---

### 3.4 Exact Unichain Covering Identity ($\theta = 209 n + 124 m$ Always)

**Lemma 2.2.** *For every `3-SAT` formula $\Phi$ with $n$ variables and $m$ clauses (satisfiable or unsatisfiable),*
$$\theta\bigl(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)}\bigr) \;=\; 209 n + 124 m.$$

*Proof.* By Lemma 2.1, $\theta \le 209 n + 124 m$. For the reverse inequality, define $f : Q(\Phi) \times \{1, 2, 3, 4\} \to \{0, \frac{1}{3}, \frac{1}{2}, 1\}$ explicitly by block:
- On every literal vertex $u \in \{x_i, \bar{x}_i\}$: $f(u, \cdot) := (\frac{1}{2}, \frac{1}{2}, 0, 0)$ (weighted contribution $\frac{4 + 3}{2} = \frac{7}{2}$).
- In every variable gadget $H_2^{(i)}$:
  - $I_1(A_1), I_1(m(A_1)), I_1(XY), I_1(m(XY))$ ($34$ vertices): $(1, 0, 0, 0)$ (weight $4$ each $\implies 136$).
  - $I_2(A_1), I_2(m(A_1))$ ($10$ vertices): $(0, 1, 0, 0)$ (weight $3$ each $\implies 30$).
  - $A_1, m(A_1)$ ($4$ vertices): $(\frac{1}{2}, 0, \frac{1}{2}, 0)$ (weight $3$ each $\implies 12$).
  - $A_2, m(A_2)$ ($4$ vertices): $(\frac{1}{2}, \frac{1}{2}, 0, 0)$ (weight $\frac{7}{2}$ each $\implies 14$).
  - $XY, m(XY)$ ($4$ vertices): $(0, \frac{1}{2}, \frac{1}{2}, 0)$ (weight $\frac{5}{2}$ each $\implies 10$).
  (Total on $H_2^{(i)}$ including $x_i, \bar{x}_i$: $7 + 136 + 30 + 12 + 14 + 10 = 209$.)
- In every clause gadget $H_3^{\mathrm{int}}(C_j)$:
  - All $I_1$-blocks ($3 + 3 + 3 + 3 + 2 + 2 + 2 = 18$ vertices): $(1, 0, 0, 0)$ (weight $4$ each $\implies 72$).
  - All $I_2$-blocks ($2 + 2 + 2 + 2 = 8$ vertices): $(0, 1, 0, 0)$ (weight $3$ each $\implies 24$).
  - All $I_3$-blocks ($1 + 1 = 2$ vertices): $(0, 0, 1, 0)$ (weight $2$ each $\implies 4$).
  - $A_1, m(A_1)$ ($2$ vertices): $(\frac{1}{2}, 0, 0, \frac{1}{2})$ (weight $\frac{5}{2}$ each $\implies 5$).
  - $A_2, m(A_2)$ ($2$ vertices): $(\frac{1}{2}, 0, \frac{1}{2}, 0)$ (weight $3$ each $\implies 6$).
  - $A_3, m(A_3)$ ($2$ vertices): $(\frac{1}{2}, \frac{1}{2}, 0, 0)$ (weight $\frac{7}{2}$ each $\implies 7$).
  - $XYZ, m_1, m_2$ ($3$ vertices): $(0, \frac{1}{3}, \frac{1}{3}, \frac{1}{3})$ (weight $2$ each $\implies 6$).
  (Total on $H_3^{\mathrm{int}}(C_j)$: $72 + 24 + 4 + 5 + 6 + 7 + 6 = 124$.)

Every vertex $q \in Q(\Phi)$ satisfies $\sum_{r=1}^4 f(q, r) = 1$. We verify $\sum_{q \in D} f(q, r) \le 1$ on every maximal chain $D$ of $Q(\Phi)$ and every $r \in \{1, 2, 3, 4\}$:
- Inside $H_2^{(i)}$ (all maximal chains are single edges $u < w$): every edge $(u, w)$ has coordinate-wise sum $\le (1, 1, 1, 1)$: e.g., $x + A_1 = (1, \frac{1}{2}, \frac{1}{2}, 0)$, $\bar{x} + A_2 = (1, 1, 0, 0)$, $XY + A_1 = (\frac{1}{2}, \frac{1}{2}, 1, 0)$, $XY + A_2 = (\frac{1}{2}, 1, \frac{1}{2}, 0)$, $XY + m(XY) = (0, 1, 1, 0)$, $I_2(A_1) + A_1 = (\frac{1}{2}, 1, \frac{1}{2}, 0)$, and all edges incident to $I_1$ sum to $\le 1$ in coordinate $1$ (since $f(\cdot, 1) = 0$ on $I_2, XY, m(XY)$).
- Inside $H_3(a, b, c)$ (including the attachment edges $a < A_1$, $b < A_2$, $c < A_3$):
  - $(I_{3, 1m} < I_{2, 1m} < m(A_1) < A_1)$ sums to $(1, 1, 1, 1)$; $(I_{3, 1a} < I_{2, 1a} < A_1)$ sums to $(\frac{1}{2}, 1, 1, \frac{1}{2})$; $(I_{3, 1a} < I_{2, 1a} < I_{1, 1a})$ sums to $(1, 1, 1, 0)$;
  - $(I_{2, 2m} < m(A_2) < A_2)$ sums to $(1, 1, 1, 0)$; $(I_{2, 2a} < A_2)$ sums to $(\frac{1}{2}, 1, \frac{1}{2}, 0)$; $(m(A_3) < A_3)$ sums to $(1, 1, 0, 0)$;
  - $(XYZ < A_1)$ sums to $(\frac{1}{2}, \frac{1}{3}, \frac{1}{3}, \frac{5}{6})$; $(XYZ < A_2)$ sums to $(\frac{1}{2}, \frac{1}{3}, \frac{5}{6}, \frac{1}{3})$; $(XYZ < A_3)$ sums to $(\frac{1}{2}, \frac{5}{6}, \frac{1}{3}, \frac{1}{3})$;
  - $(XYZ < m_1 < m_2 < I_{1, m_2})$ sums to $(1, 1, 1, 1)$; $(XYZ < m_1 < I_{1, m_1})$ sums to $(1, \frac{2}{3}, \frac{2}{3}, \frac{2}{3})$; $(XYZ < I_{1, XYZ})$ sums to $(1, \frac{1}{3}, \frac{1}{3}, \frac{1}{3})$;
  - Attachment chains $(a < A_1)$, $(b < A_2)$, $(c < A_3)$ sum to $(1, \frac{1}{2}, 0, \frac{1}{2})$, $(1, \frac{1}{2}, \frac{1}{2}, 0)$, $(1, 1, 0, 0)$, respectively.

By Proposition 2, $\theta(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)}) \ge \sum_{q, r} \mu_r f(q, r) = 209 n + 124 m$. Combined with Lemma 2.1, $\theta(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)}) = 209 n + 124 m$. $\square$

---

### 3.5 Exact Gadget Soundness and Completeness

**Lemma 2.3 (Variable Gadget $H_2$ Characterization).**
*Let $c : H_2(x, \bar{x}) \to \{0, 1, 2, 3, 4\}$ be a valid partial $4$-coloring of $G_{H_2}$ with color weights $(4, 3, 2, 1, 0)$. Then $W(c) \le 209$, and $W(c) = 209$ implies $(c(x), c(\bar{x})) \in \{(1, 2), (2, 1)\}$. Conversely, both $(1, 2)$ and $(2, 1)$ extend to valid colorings of $H_2$ with $W(c) = 209$.*

*Proof.* The upper bound $W(c) \le 209$ follows immediately from Lemma 2.1(a) ($\alpha(W_{4,3,2,1} \times H_2) \le |\mathcal{U}_2| = 209$). Conversely:
- For $(c(x), c(\bar{x})) = (1, 2)$: set all $I_1 = 1$, all $I_2 = 2$, $(A_1, m(A_1)) = (3, 1)$, $(A_2, m(A_2)) = (1, 2)$, $(XY, m(XY)) = (2, 3)$; total weight $7 + 136 + 30 + 12 + 14 + 10 = 209$.
- For $(c(x), c(\bar{x})) = (2, 1)$: set all $I_1 = 1$, all $I_2 = 2$, $(A_1, m(A_1)) = (1, 3)$, $(A_2, m(A_2)) = (2, 1)$, $(XY, m(XY)) = (3, 2)$; total weight $209$.

Now suppose $c$ is a valid partial $4$-coloring of $H_2$ achieving $W(c) = 209$. By Stage 1 twin/matching averaging (which never decreases $W(c)$ and leaves $(c(x), c(\bar{x}))$ unchanged, so it must preserve $W(c) = 209$), we may assume $c$ is uniform on every imposing block and every matched pair $(A[r], B[r])$ has identical colors across $r \in \{0, 1\}$. We deduce:
1. *Locking all imposing blocks ($I_1 = 1$, $I_2 = 2$):*
   Because $I_2(A_1) < I_1(A_1)$ and $I_1(m(A_1)) < I_2(m(A_1))$ are complete bipartite, adjacent blocks cannot share a nonzero color, so:
   - $w(I_1(A_1)) + w(I_2(A_1)) \le 10 \cdot 4 + 5 \cdot 3 = 55$, with equality iff $(c(I_1(A_1)), c(I_2(A_1))) = (1, 2)$; every other valid pair loses at least $5$ (at most $\max(10 \cdot 4 + 5 \cdot 2,\; 10 \cdot 3 + 5 \cdot 4) = 50$);
   - $w(I_1(m(A_1))) + w(I_2(m(A_1))) \le 55$, with equality iff $(c(I_1(m(A_1))), c(I_2(m(A_1)))) = (1, 2)$, and every other valid pair loses at least $5$;
   - $w(I_1(XY)) \le 7 \cdot 4 = 28$, with equality iff $c(I_1(XY)) = 1$, and any other color loses at least $7$;
   - $w(I_1(m(XY))) \le 28$, with equality iff $c(I_1(m(XY))) = 1$, and any other color loses at least $7$.
   Thus the six imposing blocks have total weight at most $55 + 55 + 28 + 28 = 166$. On the remaining $14$ vertices $\{x, \bar{x}, A_1, m(A_1), A_2, m(A_2), XY, m(XY)\}$, every matched pair uses distinct colors if nonzero, giving absolute upper bounds relative to the canonical totals $(7, 12, 14, 10)$ (which sum to $43 = 209 - 166$):
   - $w(x) + w(\bar{x}) \le 4 + 4 = 8$ (gain $\le +1$ over $7$);
   - $w(A_1) + w(m(A_1)) \le 2(4 + 3) = 14$ (gain $\le +2$ over $12$, and strictly $\le 12$ whenever $c(I_2(A_1)) = c(I_2(m(A_1))) = 2$);
   - $w(A_2) + w(m(A_2)) \le 2(4 + 3) = 14$ (gain $\le 0$ over $14$);
   - $w(XY) + w(m(XY)) \le 2(4 + 3) = 14$ (gain $\le +4$ over $10$, and strictly $\le 10$ whenever $c(I_1(XY)) = c(I_1(m(XY))) = 1$).
   Now:
   - If $c(I_1(XY)) \neq 1$ or $c(I_1(m(XY))) \neq 1$, the imposing blocks lose $\ge 7$ on $\{I_1(XY), I_1(m(XY))\}$. Even with maximum possible gains $+1$ on $(x, \bar{x})$ and $+4$ on $(XY, m(XY))$, achieving $W(c) = 209$ requires an additional gain of at least $+2$ on $(A_1, m(A_1))$, forcing $2 \in \{c(A_1), c(m(A_1))\}$ and hence either $c(I_2(A_1)) \neq 2$ or $c(I_2(m(A_1))) \neq 2$, which loses a further $\ge 5$ (total imposing loss $\ge 12 > 1 + 2 + 4 = 7$, contradiction). Therefore $c(I_1(XY)) = c(I_1(m(XY))) = 1$.
   - Consequently $c(XY), c(m(XY)) \neq 1$, so $w(XY) + w(m(XY)) \le 10$ (gain $\le 0$). The total gain across all $14$ non-imposing vertices above $43$ is now at most $+1 + 2 = +3 < 5$. Since any deviation from $(c(I_1(A_1)), c(I_2(A_1))) = (1, 2)$ or $(c(I_1(m(A_1))), c(I_2(m(A_1)))) = (1, 2)$ loses at least $5$, we must have $c(I_1(A_1)) = c(I_1(m(A_1))) = 1$ and $c(I_2(A_1)) = c(I_2(m(A_1))) = 2$.

2. *Final pinning of $(c(x), c(\bar{x}))$:*
   With all imposing blocks locked ($I_1 = 1$, $I_2 = 2$, total weight $166$), we have $w(A_1) + w(m(A_1)) \le 12$ (neither can be $2$), $w(A_2) + w(m(A_2)) \le 14$, and $w(XY) + w(m(XY)) \le 10$ (neither can be $1$). Thus
   $$209 \;=\; W(c) \;\le\; 166 + 12 + 14 + 10 + w(c(x)) + w(c(\bar{x})) \;=\; 202 + w(c(x)) + w(c(\bar{x})),$$
   forcing $w(c(x)) + w(c(\bar{x})) \ge 7$. Since $w(\cdot) \in \{4, 3, 2, 1, 0\}$, the only pairs with $w(c(x)) + w(c(\bar{x})) \ge 7$ are $(1, 2)$, $(2, 1)$, and $(1, 1)$.
   Suppose for contradiction that $(c(x), c(\bar{x})) = (1, 1)$ ($w(x) + w(\bar{x}) = 8$, leaving only $1$ unit of slack above $209$):
   - Since $x < A_1$ and $I_2(A_1) < A_1$, $c(A_1) \notin \{1, 2\}$. If $c(A_1) \neq 3$ (so $c(A_1) \in \{4, 0\}$), then $w(A_1) + w(m(A_1)) \le 2(1 + 4) = 10$ (losing $\ge 2$ from $12$), giving $W(c) \le 208 < 209$. Hence $c(A_1) = 3$.
   - Since $\bar{x} < A_2$, $c(A_2) \neq 1$. If $c(A_2) \neq 2$ (so $c(A_2) \in \{3, 4, 0\}$), then $w(A_2) + w(m(A_2)) \le 2(2 + 4) = 12$ (losing $\ge 2$ from $14$), giving $W(c) \le 208 < 209$. Hence $c(A_2) = 2$.
   - Now $XY$ is below $I_1(XY) = 1$, $A_2 = 2$, and $A_1 = 3$, forcing $c(XY) \in \{4, 0\}$. Thus $w(XY) + w(m(XY)) \le 2(1 + 3) = 8$ (losing $\ge 2$ from $10$), giving $W(c) \le 208 < 209$, contradiction.

Therefore $(c(x), c(\bar{x})) \in \{(1, 2), (2, 1)\}$. $\square$

**Lemma 2.4 (Clause Gadget $H_3$ Characterization).**
*Let $c : H_3(a, b, c) \to \{0, 1, 2, 3, 4\}$ be a valid partial $4$-coloring of $G_{H_3}$ with $(c(a), c(b), c(c)) \in \{1, 2\}^3$, and let $W_{\mathrm{int}}(c) := \sum_{q \in H_3^{\mathrm{int}}} w(c(q))$. Then $W_{\mathrm{int}}(c) \le 124$, and $W_{\mathrm{int}}(c) = 124$ is achievable if and only if $(c(a), c(b), c(c)) \neq (1, 1, 1)$.*

*Proof.* The upper bound $W_{\mathrm{int}}(c) \le 124$ follows from the $21$-chain partition of $H_3^{\mathrm{int}}$ in Lemma 2.1(b): on any chain of length $\ell \in \{1, 2, 3, 4\}$, distinct vertices cannot share a nonzero color, so the sum of weights is at most $s(\ell) = \sum_{i=1}^\ell (5 - i)$ (with **equality iff** the $\ell$ elements of the chain receive a permutation of $\{1, \dots, \ell\}$!). Summing over all $21$ chains gives $W_{\mathrm{int}}(c) \le 2(10) + 2(9) + 6(7) + 11(4) = 124$.

*Completeness ($\neq (1, 1, 1) \implies 124$ achievable):* Set all $I_1$-blocks to $1$, all $I_2$-blocks to $2$, and all $I_3$-blocks to $3$.
- Set $(A_1, m(A_1)) := (4, 1)$ if $c(a) = 1$ and $(1, 4)$ if $c(a) = 2$;
- Set $(A_2, m(A_2)) := (3, 1)$ if $c(b) = 1$ and $(1, 3)$ if $c(b) = 2$;
- Set $(A_3, m(A_3)) := (2, 1)$ if $c(c) = 1$ and $(1, 2)$ if $c(c) = 2$.
Since $(c(a), c(b), c(c)) \neq (1, 1, 1)$, at least one of $A_1, A_2, A_3$ has color $1$, so $\{c(A_1), c(A_2), c(A_3)\} \cap \{2, 3, 4\}$ has size at most $2$. Pick a free color $r^* \in \{2, 3, 4\} \setminus \{c(A_1), c(A_2), c(A_3)\}$, set $c(XYZ) := r^*$, and assign the two remaining colors of $\{2, 3, 4\} \setminus \{r^*\}$ to $m_1$ and $m_2$. This coloring is proper on $H_3$ and hits the maximum $s(\ell)$ on every chain in the $21$-chain partition, achieving $W_{\mathrm{int}}(c) = 124$.

*Soundness ($W_{\mathrm{int}}(c) = 124 \implies (c(a), c(b), c(c)) \neq (1, 1, 1)$):*
Assume for contradiction that $W_{\mathrm{int}}(c) = 124$ and $c(a) = c(b) = c(c) = 1$. Then **every** chain of length $\ell$ in the $21$-chain partition of $H_3^{\mathrm{int}}$ must receive a permutation of $\{1, \dots, \ell\}$:
1. All eleven $1$-chains receive color $1$. In particular, $I_{1, 1a}[2] = I_{1, 2a}[2] = I_{1, XYZ}[0] = I_{1, m_1}[0] = I_{1, m_2}[1] = 1$.
2. Because $XYZ < I_{1, XYZ}[0]$, $m_1 < I_{1, m_1}[0]$, and $m_2 < I_{1, m_2}[1]$, none of $XYZ, m_1, m_2$ has color $1$. Since $(XYZ < m_1 < m_2 < I_{1, m_2}[0])$ receives a permutation of $\{1, 2, 3, 4\}$, we must have $I_{1, m_2}[0] = 1$ and $\{c(XYZ), c(m_1), c(m_2)\} = \{2, 3, 4\}$; in particular, **$c(XYZ) \in \{2, 3, 4\}$**.
3. Since $I_{2, 1a}[1] < I_{1, 1a}[2] = 1$, $c(I_{2, 1a}[1]) \neq 1$; as $(I_{2, 1a}[1] < I_{1, 1a}[1])$ is a permutation of $\{1, 2\}$, **$c(I_{2, 1a}[1]) = 2$**. Since $I_{3, 1a}[0] < I_{2, 1a}[1] = 2$ and $I_{3, 1a}[0] < I_{1, 1a}[2] = 1$, we have $c(I_{3, 1a}[0]) \notin \{1, 2\}$; as $(I_{3, 1a}[0] < I_{2, 1a}[0] < I_{1, 1a}[0])$ is a permutation of $\{1, 2, 3\}$, **$c(I_{3, 1a}[0]) = 3$**. Now $I_{3, 1a}[0] < I_{2, 1a}[1] < A_1$ and $a < A_1$ (with $c(a) = 1$) force $c(A_1) \notin \{1, 2, 3\}$; as $A_1$ lies in the $4$-chain $(I_{3, 1m}[0] < I_{2, 1m}[0] < m(A_1) < A_1)$ (a permutation of $\{1, 2, 3, 4\}$), **$c(A_1) = 4$**.
4. Since $I_{2, 2a}[0] < I_{1, 2a}[2] = 1$ and $(I_{2, 2a}[0] < I_{1, 2a}[0])$ is a permutation of $\{1, 2\}$, **$c(I_{2, 2a}[0]) = 2$**. Now $I_{2, 2a}[0] < A_2$ and $b < A_2$ (with $c(b) = 1$) force $c(A_2) \notin \{1, 2\}$; as $A_2$ lies in the $3$-chain $(I_{2, 2m}[0] < m(A_2) < A_2)$ (a permutation of $\{1, 2, 3\}$), **$c(A_2) = 3$**.
5. Since $c < A_3$ (with $c(c) = 1$) and $(m(A_3) < A_3)$ is a permutation of $\{1, 2\}$, **$c(A_3) = 2$**.
6. Finally, $XYZ < A_1$, $XYZ < A_2$, and $XYZ < A_3$ force $c(XYZ) \notin \{4, 3, 2\}$, contradicting Step 2 ($c(XYZ) \in \{2, 3, 4\}$). $\square$

---

### 3.6 Proof of Theorem 2

Let $\Phi$ be any `3-SAT` formula with $n$ variables and $m$ clauses, and construct $Q(\Phi)$ ($58 n + 37 m$ elements, height $4$) in polynomial time. By Lemma 2.2,
$$\theta\bigl(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)}\bigr) \;=\; 209 n + 124 m.$$
By Proposition 1 and the disjoint vertex partition $Q(\Phi) = \bigsqcup_{i=1}^n H_2^{(i)} \sqcup \bigsqcup_{j=1}^m H_3^{\mathrm{int}}(C_j)$, any partial $4$-coloring $c$ of $Q(\Phi)$ satisfies
$$W(c) \;=\; \sum_{i = 1}^{n} W\bigl(c|_{H_2^{(i)}}\bigr) \;+\; \sum_{j = 1}^{m} W_{\mathrm{int}}\bigl(c|_{H_3^{\mathrm{int}}(C_j)}\bigr) \;\le\; 209 n + 124 m,$$
with equality iff $W(c|_{H_2^{(i)}}) = 209$ for all $1 \le i \le n$ and $W_{\mathrm{int}}(c|_{H_3^{\mathrm{int}}(C_j)}) = 124$ for all $1 \le j \le m$.

- **If $\Phi$ is satisfiable:** fix a satisfying truth assignment $\tau : \{v_1, \dots, v_n\} \to \{\mathrm{T}, \mathrm{F}\}$. Set $c(x_i) := 1, c(\bar{x}_i) := 2$ if $\tau(v_i) = \mathrm{T}$, and $c(x_i) := 2, c(\bar{x}_i) := 1$ if $\tau(v_i) = \mathrm{F}$. Because every clause $C_j = (\ell_{j, 1} \lor \ell_{j, 2} \lor \ell_{j, 3})$ has at least one TRUE literal, its negated triple $(\bar{\ell}_{j, 1}, \bar{\ell}_{j, 2}, \bar{\ell}_{j, 3})$ does not receive $(1, 1, 1)$. By Lemmas 2.3 and 2.4, $c$ extends independently on every $H_2^{(i)}$ (weight $209$) and every $H_3^{\mathrm{int}}(C_j)$ (weight $124$)—with zero cross-gadget conflicts by the observation in §3.2—giving $\alpha(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)}) = 209 n + 124 m = \theta(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)})$.
- **If $\alpha(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)}) = \theta(G_{W_{4, 3, 2, 1}} \mathbin{\square} G_{Q(\Phi)}) = 209 n + 124 m$:** by Proposition 1 there exists a valid partial $4$-coloring $c$ of $Q(\Phi)$ with $W(c) = 209 n + 124 m$. Hence $W(c|_{H_2^{(i)}}) = 209$ for every $i$, so Lemma 2.3 forces $(c(x_i), c(\bar{x}_i)) \in \{(1, 2), (2, 1)\}$; define $\tau(v_i) := \mathrm{T}$ iff $c(x_i) = 1$ (so every literal $\ell$ satisfies $\tau(\ell) = \mathrm{T} \iff c(\ell) = 1 \iff c(\bar{\ell}) = 2$). Moreover, $W_{\mathrm{int}}(c|_{H_3^{\mathrm{int}}(C_j)}) = 124$ for every $j$, so Lemma 2.4 forces $(c(\bar{\ell}_{j, 1}), c(\bar{\ell}_{j, 2}), c(\bar{\ell}_{j, 3})) \neq (1, 1, 1)$, meaning at least one literal of $C_j$ is TRUE under $\tau$. Thus $\Phi$ is satisfiable.

Hence $W_{4, 3, 2, 1} \times Q(\Phi)$ satisfies the Saks–West Conjecture iff $\Phi$ is satisfiable, completing the proof of Theorem 2. $\square$

---

## 4. Scope Boundaries and Remaining Open Questions

For complete honesty and precision regarding all parts of Bosek–Felsner–Knauer–Matecki §4.2 (`arXiv:1401.1225v1`, lines 783–794):

1. **Settled here:**
   - Complexity of **largest semiantichain** $\alpha(G_P \mathbin{\square} G_Q)$: $\mathsf{NP}$-complete (and $\mathsf{APX}$-hard), even for fixed $6$-element $P = W_{3, 2, 1}$ and height-$2$ $Q$ (Theorem 1).
   - Complexity of **deciding the Saks–West Conjecture** ($\alpha(G_P \mathbin{\square} G_Q) = \theta(G_P \mathbin{\square} G_Q)$): $\mathsf{NP}$-complete, even for fixed $10$-element $P = W_{4, 3, 2, 1}$ and height-$4$ $Q$ (Theorem 2).
2. **Explicitly left open:**
   - **Smallest unichain covering $\theta(G_P \mathbin{\square} G_Q)$ in general:** Note that on our Theorem 2 family $W_{4, 3, 2, 1} \times Q(\Phi)$, $\theta$ equals the constant $209 n + 124 m$ identically, so Theorem 2 does not imply $\mathsf{NP}$-hardness of computing $\theta(G_P \mathbin{\square} G_Q)$. Determining the exact complexity of computing $\theta(G_P \mathbin{\square} G_Q)$ remains open.
   - **The fixed-$V$ specialization ($Q = V = W_{2, 1}$):** When $Q = V$ ($3$ elements, height $2$), $\alpha(G_P \mathbin{\square} G_V) = \max\{2|B_1| + |B_2|\}$ and $\theta(G_P \mathbin{\square} G_V) = \min_{P = S_0 \sqcup S_2 \sqcup S_3} (|S_2| + |S_3| + w(S_0) + w(S_0 \cup S_2) + w(S_0 \cup S_3))$. We note that on Bosek–Felsner–Knauer–Matecki's $9$-element counterexample $P_9$, the natural clique-LP relaxation already has a strict two-sided integrality gap $\alpha(G_{P_9} \mathbin{\square} G_V) = 12 < \alpha_{\mathrm{LP}}(G_{P_9} \mathbin{\square} G_V) = \frac{25}{2} < \theta(G_{P_9} \mathbin{\square} G_V) = 13$ (verified exactly in `verify.py`), showing that LP integrality fails even for $Q = V$. Settling the exact complexity of $\alpha$, $\theta$, and Saks–West decision for the fixed $3$-element factor $Q = V$ remains open.
   - **Induced-exclusion characterization of $d$-decomposability (`L783–787`):** Separate structural question outside the complexity questions targeted here.
