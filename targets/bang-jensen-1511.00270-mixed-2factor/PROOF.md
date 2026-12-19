# $\mathsf{NP}$-Completeness of 2-Factors in $UG(D)$ Containing One Directed Cycle (`arXiv:1511.00270v1`, §2.3, L140–L144)

## Problem Statement

Primary source: Klas Markström (ed.), *Problem collection from the IML programme: Graphs, Hypergraphs, and Computing*, `arXiv:1511.00270v1` (`math.CO`, Nov 2015; IML Preprint Series, 2014), `problemcollection.tex`, Section 2 (*Seminar January 16, 2014, Jørgen Bang-Jensen*), Subsection 2.3, lines 140–144:

> Is there a polynomial algorithm for deciding whether the underlying graph $UG(D)$ of a digraph $D$ contains a 2-factor $C_1,C_2,\ldots{},C_k$ such that $C_1$ is a directed cycle in $D$, while $C_i$, $i>1$ does not have to respect the orientations of arcs in $D$?

Call this decision problem **$\mathrm{D1\text{-}2F}$**. Given a finite digraph $D = (V, A)$, the underlying undirected graph $UG(D)$ has vertex set $V$ and an undirected edge $\{u, v\}$ whenever $(u, v) \in A$ or $(v, u) \in A$. A **2-factor** of $UG(D)$ is a collection of vertex-disjoint simple cycles $C_1, \dots, C_k$ (each of length $\ge 3$ in a simple graph) whose vertex sets partition $V$. The instance is a YES-instance iff $UG(D)$ contains a 2-factor $C_1, \dots, C_k$ ($k \ge 1$) such that $C_1$ is a directed cycle in $D$.

---

## Theorem 1

$\mathrm{D1\text{-}2F}$ is **$\mathsf{NP}$-complete** under logspace (hence polynomial-time) many-one reductions. In particular, unless $\mathsf{P} = \mathsf{NP}$, no polynomial-time algorithm exists. Hardness holds even when $D$ is a **simple oriented graph** (no self-loops, no parallel arcs, no directed $2$-cycles) with dicycle transversal number $t(D) = 1$ (a single vertex meets every directed cycle).

---

## Proof

### Membership in $\mathsf{NP}$
Given a digraph $D = (V, A)$ and a candidate partition of $V$ into cycles $C_1, \dots, C_k$ (each presented as a cyclic sequence of vertices), a deterministic verifier checks in polynomial (in fact linear) time that the cycles are pairwise vertex-disjoint and cover $V$, that every $C_i$ has length $\ge 3$ (or $\ge 2$ if parallel edges/2-cycles are allowed in general input) with distinct vertices and consecutive edges present in $UG(D)$, and that every consecutive pair in $C_1$ is a directed arc in $A$.

### $\mathsf{NP}$-Hardness (Reduction from $3$-$\mathrm{SAT}$)
Let $\Phi = \bigwedge_{j=1}^m C_j$ be a $3$-$\mathrm{SAT}$ formula over variables $x_1, \dots, x_n$, where each clause $C_j = \ell_{j, 1} \lor \ell_{j, 2} \lor \ell_{j, 3}$ has $3$ literals (with $m \ge 1$; discard any variable occurring in zero clauses so every remaining variable has $a_x + b_x \ge 1$, where $a_x$ and $b_x$ are the counts of positive and negative occurrences of $x$, respectively). Relabel the surviving variables as $x_1, \dots, x_{n'}$ ($n' \ge 1$).

We construct a simple oriented graph $D_\Phi = (V, A)$ as follows.

1. **Variable chain.**
   For each $i \in \{1, \dots, n'\}$, create two distinct terminal vertices $s_i$ and $t_i$. Add linking arcs
   $$t_i \to s_{i+1} \quad (1 \le i \le n' - 1),$$
   and create one extra vertex $w_0$ with arcs $t_{n'} \to w_0$ and $w_0 \to s_1$.

2. **Literal ports and variable paths.**
   For every literal occurrence $\ell_{j, r}$ ($1 \le j \le m$, $r \in \{1, 2, 3\}$), create a distinct $5$-vertex **port gadget** $H_{j, r}$ with new vertices $\{p_{j, r}, q_{j, r}, d_{j, r, 1}, d_{j, r, 2}, d_{j, r, 3}\}$ and six internal arcs:
   $$p_{j, r} \to q_{j, r}, \qquad p_{j, r} \to d_{j, r, 1}, \qquad q_{j, r} \to d_{j, r, 2}, \qquad d_{j, r, 1} \to d_{j, r, 2}, \qquad d_{j, r, 1} \to d_{j, r, 3}, \qquad d_{j, r, 2} \to d_{j, r, 3}.$$
   For each variable $x_i$ ($1 \le i \le n'$):
   - Let $H^+_1, \dots, H^+_{b}$ ($b := b_{x_i}$) be the ports of all **negative** occurrences $\neg x_i$ in $\Phi$. Build the directed path $P^+_i$ from $s_i$ to $t_i$ passing through the $(p, q)$-edges of $H^+_1, \dots, H^+_b$ in series:
     $$s_i \to p^+_1 \to q^+_1 \to p^+_2 \to q^+_2 \to \cdots \to p^+_b \to q^+_b \to t_i$$
     (if $b = 0$, $P^+_i$ is the single arc $s_i \to t_i$).
   - Let $H^-_1, \dots, H^-_{a}$ ($a := a_{x_i}$) be the ports of all **positive** occurrences $x_i$ in $\Phi$. Build the directed path $P^-_i$ from $s_i$ to $t_i$ passing through the $(p, q)$-edges of $H^-_1, \dots, H^-_a$ in series:
     $$s_i \to p^-_1 \to q^-_1 \to p^-_2 \to q^-_2 \to \cdots \to p^-_a \to q^-_a \to t_i$$
     (if $a = 0$, $P^-_i$ is the single arc $s_i \to t_i$).

   *(Note the deliberate polarity: a positive occurrence $x_i$ sits on $P^-_i$ so that when $x_i = \mathrm{TRUE}$ and $C_1$ traverses $P^+_i$, the port $H_{j, r}$ is left **outside** $V(C_1)$; symmetrically, a negative occurrence $\neg x_i$ sits on $P^+_i$.)*

3. **Clause sinks.**
   For each clause $C_j = \ell_{j, 1} \lor \ell_{j, 2} \lor \ell_{j, 3}$ ($1 \le j \le m$), create a new sink vertex $c_j$ and add six incoming arcs:
   $$p_{j, r} \to c_j \quad \text{and} \quad q_{j, r} \to c_j \qquad \text{for each } r \in \{1, 2, 3\}.$$

### Structural and Complexity Properties
- **Simple oriented graph:** Since $a_{x_i} + b_{x_i} \ge 1$, at least one of $P^+_i, P^-_i$ contains at least two internal vertices, so $s_i \to t_i$ never appears twice. All linking arcs, port arcs, and clause arcs join distinct pairs of vertices in a single direction (no self-loops, no parallel arcs, no directed $2$-cycles; $w_0$ also prevents any $2$-cycle when $n' = 1$).
- **Dicycle transversal number $t(D_\Phi) = 1$:** Every $c_j$ and $d_{j, r, 3}$ has out-degree $0$; every $d_{j, r, 2}$ only has out-neighbor $d_{j, r, 3}$; every $d_{j, r, 1}$ only has out-neighbors $d_{j, r, 2}, d_{j, r, 3}$. In the remaining induced subdigraph $D_0 := D_\Phi[\{w_0\} \cup \bigcup_{i=1}^{n'} (V(P^+_i) \cup V(P^-_i))]$, deleting $w_0$ yields an acyclic digraph ordered strictly as $s_1 < P^\pm_1 < t_1 < s_2 < \dots < s_{n'} < P^\pm_{n'} < t_{n'}$. Thus $w_0$ lies on **every** directed cycle of $D_\Phi$ (so $t(D_\Phi) = 1$, since $D_\Phi$ contains a directed cycle), and every directed cycle in $D_\Phi$ consists precisely of $w_0$, all $s_i, t_i$, the linking arcs, and **for each $i \in [n']$, strictly one** of the two directed paths $P^+_i$ or $P^-_i$.
- **Size & computability:** $|V(D_\Phi)| = 2n' + 1 + 15m + m = 2n' + 16m + 1$ and $|A(D_\Phi)| = O(n' + m)$, clearly constructible from $\Phi$ in logarithmic space.

### Correctness

**($\Rightarrow$) Suppose $\Phi$ has a satisfying assignment $\phi : \{x_1, \dots, x_{n'}\} \to \{\mathrm{TRUE}, \mathrm{FALSE}\}$.**
Let $C_1$ be the directed cycle in $D_\Phi$ passing through $s_1 \to P^{\phi(x_1)}_1 \to t_1 \to s_2 \to \dots \to s_{n'} \to P^{\phi(x_{n'})}_{n'} \to t_{n'} \to w_0 \to s_1$ (writing $P^{\mathrm{TRUE}}_i := P^+_i$ and $P^{\mathrm{FALSE}}_i := P^-_i$). Clearly $C_1$ is a simple directed cycle in $D_\Phi$ covering $w_0$, all $s_i, t_i$, and every vertex $p_{j, r}, q_{j, r}$ on the chosen paths $P^{\phi(x_i)}_i$.

For each clause $C_j$ ($1 \le j \le m$), select one index $r_j \in \{1, 2, 3\}$ such that $\ell_{j, r_j}$ evaluates to $\mathrm{TRUE}$ under $\phi$. By polarity:
- if $\ell_{j, r_j} = x_i$ is positive, then $\phi(x_i) = \mathrm{TRUE}$, so $C_1$ traverses $P^+_i$ and $H_{j, r_j}$ sits on the **untaken** path $P^-_i$;
- if $\ell_{j, r_j} = \neg x_i$ is negative, then $\phi(x_i) = \mathrm{FALSE}$, so $C_1$ traverses $P^-_i$ and $H_{j, r_j}$ sits on the **untaken** path $P^+_i$.

In both cases, all five vertices of $H_{j, r_j}$ lie outside $V(C_1)$. Moreover, the ports $H_{j, r_j}$ are pairwise disjoint across $j = 1, \dots, m$. Now cover all vertices of $V(D_\Phi) \setminus V(C_1)$ by vertex-disjoint simple cycles in $UG(D_\Phi)$:
1. For each port $H_{j, r}$ lying on a **taken** path $P^{\phi(x_i)}_i$ (so $p_{j, r}, q_{j, r} \in V(C_1)$): add the $3$-cycle
   $$d_{j, r, 1} - d_{j, r, 2} - d_{j, r, 3} - d_{j, r, 1}.$$
   All three edges exist in $UG(D_\Phi)$ (from $d_1 \to d_2, d_2 \to d_3, d_1 \to d_3$).
2. For each clause $C_j$ and its **selected** port $H_{j, r_j}$ (lying on an untaken path): add the two $3$-cycles
   $$c_j - p_{j, r_j} - q_{j, r_j} - c_j \qquad \text{and} \qquad d_{j, r_j, 1} - d_{j, r_j, 2} - d_{j, r_j, 3} - d_{j, r_j, 1}.$$
   All six edges exist in $UG(D_\Phi)$ (from $p \to c_j, q \to c_j, p \to q$, and the $d$-triangle).
3. For every **unselected** port $H_{j, r}$ lying on an untaken path: add the $5$-cycle
   $$p_{j, r} - q_{j, r} - d_{j, r, 2} - d_{j, r, 3} - d_{j, r, 1} - p_{j, r}.$$
   All five edges exist in $UG(D_\Phi)$ (from $p \to q, q \to d_2, d_2 \to d_3, d_1 \to d_3, p \to d_1$).

These cycles are pairwise vertex-disjoint, have length $3$ or $5$, and cover every vertex of $V(D_\Phi) \setminus V(C_1)$ exactly once. Thus $C_1, C_2, \dots, C_k$ is a valid 2-factor of $UG(D_\Phi)$ with $C_1$ directed in $D_\Phi$.

**($\Leftarrow$) Suppose $UG(D_\Phi)$ contains a 2-factor $C_1, \dots, C_k$ such that $C_1$ is a directed cycle in $D_\Phi$.**
By the structural property established above, $C_1$ contains $w_0$, all $s_i, t_i$, and for each $i \in \{1, \dots, n'\}$ traverses **strictly one** of $P^+_i$ or $P^-_i$ (visiting every vertex on the chosen path and none of the internal vertices on the other path). Define $\phi : \{x_1, \dots, x_{n'}\} \to \{\mathrm{TRUE}, \mathrm{FALSE}\}$ by
$$\phi(x_i) \;:=\; \begin{cases} \mathrm{TRUE} & \text{if } C_1 \text{ traverses } P^+_i, \\ \mathrm{FALSE} & \text{if } C_1 \text{ traverses } P^-_i. \end{cases}$$

Fix any clause $C_j$ ($1 \le j \le m$). Because $c_j$ is a sink, $c_j \notin V(C_1)$, so $c_j$ belongs to some undirected cycle $C_t$ ($t > 1$) in $UG(D_\Phi) - V(C_1)$. Therefore $c_j$ has at least two (in particular, at least one) neighbors in $V(D_\Phi) \setminus V(C_1)$. Every neighbor of $c_j$ in $UG(D_\Phi)$ is $p_{j, r}$ or $q_{j, r}$ for some $r \in \{1, 2, 3\}$. Fix such an $r$ with $\{p_{j, r}, q_{j, r}\} \not\subseteq V(C_1)$, and let $x_i$ be the variable underlying $\ell_{j, r}$:
- if $\ell_{j, r} = x_i$ is positive, then $p_{j, r}, q_{j, r} \in V(P^-_i)$, so $C_1$ does not traverse $P^-_i$; hence $C_1$ traverses $P^+_i$, so $\phi(x_i) = \mathrm{TRUE}$ and $\ell_{j, r}$ is satisfied;
- if $\ell_{j, r} = \neg x_i$ is negative, then $p_{j, r}, q_{j, r} \in V(P^+_i)$, so $C_1$ does not traverse $P^+_i$; hence $C_1$ traverses $P^-_i$, so $\phi(x_i) = \mathrm{FALSE}$ and $\ell_{j, r}$ is satisfied.

Hence $\phi$ satisfies every clause $C_j$, so $\Phi$ is satisfiable. $\square$

---

## Exact Verification

`verify.py` (pure Python stdlib, integer arithmetic only — zero floats) implements the exact reduction $\Phi \mapsto D_\Phi$ and verifies across 7 diverse $3$-SAT instances (1-var SAT, 1-var UNSAT, duplicate-variable SAT, 2-var XOR SAT, 2-var all-4-clauses UNSAT, 3-var 7-clause SAT, and 3-var 8-clause UNSAT):
1. $D_\Phi$ is a simple oriented graph (no self-loops, no parallel arcs, no directed $2$-cycles) with $|V| = 2n' + 16m + 1$ and $D_\Phi - w_0$ acyclic (topological order verified, confirming $t(D_\Phi) = 1$);
2. Every satisfying assignment $\phi$ explicitly yields a valid 2-factor $(C_1, C_2, \dots, C_k)$ of $UG(D_\Phi)$ with $C_1$ directed in $D_\Phi$ and all $C_i$ ($i > 1$) simple cycles of length $3$ or $5$;
3. Independent exact solver (enumerating **all** directed cycles $C_1$ in $D_\Phi$ — verifying there are literally $2^{n'}$ — and checking whether $UG(D_\Phi) - V(C_1)$ admits an undirected 2-factor via exact backtracking) matches exact satisfiability of $\Phi$ on every instance (confirming zero solutions exist on every UNSAT instance!);

printing `PASS`.
