# $\mathsf{NP}$-Completeness of Colour-Restricted Disjoint Perfect Matchings in 2-Edge-Coloured Bipartite Graphs (`arXiv:1511.00270v1`, §2.3, L146–L148)

## Problem Statement

Primary source: Klas Markström (ed.), *Problem collection from the IML programme: Graphs, Hypergraphs, and Computing*, `arXiv:1511.00270v1` (`math.CO`, Nov 2015; IML Preprint Series, 2014), `problemcollection.tex`, Section 2 (*Seminar January 16, 2014, Jørgen Bang-Jensen*), Subsection 2.3, lines 146–148:

> What is the complexity of the following problem: given a 2-edge-coloured bipartite graph $B=(U,V,E)$; decide whether $B$ has two edge-disjoint perfect matchings $M_1,M_2$ so that every edge of $M_1$ has colour 1, while $M_2$ may use edges of both colours?

Let us call this decision problem **$\mathrm{CR\text{-}2PM}$** (*Colour-Restricted Two Disjoint Perfect Matchings*). An instance is a finite 2-edge-coloured bipartite graph $B = (U, V, E_1 \sqcup E_2)$ (where $E_1$ is the set of colour-$1$ edges and $E_2$ is the set of colour-$2$ edges, with $E = E_1 \sqcup E_2$). The instance is a YES-instance iff there exist two perfect matchings $M_1, M_2 \subseteq E$ of $B$ such that $M_1 \subseteq E_1$ and $M_1 \cap M_2 = \emptyset$.

---

## Theorem 1

$\mathrm{CR\text{-}2PM}$ is **$\mathsf{NP}$-complete** under logspace (hence polynomial-time) many-one reductions. Moreover, it remains $\mathsf{NP}$-complete when restricted to **simple**, balanced bipartite graphs $B = (U, V, E_1 \sqcup E_2)$ of maximum degree $4$, such that $B[E_1]$ is a disjoint union of even cycles and $K_2$ components ($\Delta(B[E_1]) \le 2$) and $\Delta(B[E_2]) \le 3$.

---

## Proof

### Membership in $\mathsf{NP}$
Given an instance $B = (U, V, E_1 \sqcup E_2)$ and a candidate pair $(M_1, M_2)$ of edge subsets $M_1, M_2 \subseteq E$, a deterministic verifier checks in polynomial (in fact linear) time that $|U| = |V|$, $M_1 \subseteq E_1$, $M_1 \cap M_2 = \emptyset$, and every vertex in $U \cup V$ is incident to exactly one edge of $M_1$ and exactly one edge of $M_2$.

### $\mathsf{NP}$-Hardness (Reduction from $3$-$\mathrm{SAT}$)
We reduce from $3$-$\mathrm{SAT}$: given a Boolean formula $\Phi = \bigwedge_{j=1}^m C_j$ over variables $x_1, \dots, x_n$, where each clause $C_j = \ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3}$ is a disjunction of $3$ literals. (Any variable occurring in zero clauses can be discarded in preprocessing; duplicate literals or variables within a clause are handled seamlessly because every literal occurrence receives its own distinct port.)

For each variable $x \in \{x_1, \dots, x_n\}$, let $a_x \ge 0$ be the number of positive occurrences of $x$ in $\Phi$ (indexed $p = 0, \dots, a_x - 1$) and let $b_x \ge 0$ be the number of negative occurrences of $\neg x$ in $\Phi$ (indexed $q = 0, \dots, b_x - 1$). Put $k_x := \max(a_x, b_x, 2)$.

We construct a 2-edge-coloured bipartite graph $B_\Phi = (U, V, E_1 \sqcup E_2)$ as follows.

1. **Variable gadgets (all edges in $E_1$).**
   For each variable $x$, start from an even cycle of length $2k_x$ with distinct vertices
   $$u_{x, 0}, v_{x, 0}, u_{x, 1}, v_{x, 1}, \dots, u_{x, k_x - 1}, v_{x, k_x - 1},$$
   placing $u_{x, i} \in U$ and $v_{x, i} \in V$ for every $0 \le i < k_x$. The cycle edges alternate between
   - even edges $e^+_{x, i} := u_{x, i} v_{x, i}$ ($0 \le i < k_x$), and
   - odd edges $e^-_{x, i} := v_{x, i} u_{x, (i+1) \bmod k_x}$ ($0 \le i < k_x$).

   Now subdivide one distinct even edge per positive occurrence and one distinct odd edge per negative occurrence:
   - For the $p$-th positive occurrence of $x$ ($0 \le p < a_x$), replace $e^+_{x, p} = u_{x, p} v_{x, p}$ by a $3$-edge path
     $$u_{x, p} - y^+_{x, p} - z^+_{x, p} - v_{x, p},$$
     adding new vertices $y^+_{x, p} \in V$ and $z^+_{x, p} \in U$. We call $(y^+_{x, p}, z^+_{x, p})$ the **port** of this occurrence, $u_{x, p} y^+_{x, p}$ and $z^+_{x, p} v_{x, p}$ its **outer edges**, and $y^+_{x, p} z^+_{x, p}$ its **middle edge**.
   - For the $q$-th negative occurrence of $x$ ($0 \le q < b_x$), replace $e^-_{x, q} = v_{x, q} u_{x, (q+1) \bmod k_x}$ by a $3$-edge path
     $$v_{x, q} - z^-_{x, q} - y^-_{x, q} - u_{x, (q+1) \bmod k_x},$$
     adding new vertices $z^-_{x, q} \in U$ and $y^-_{x, q} \in V$. We call $(y^-_{x, q}, z^-_{x, q})$ the **port** of this occurrence, $v_{x, q} z^-_{x, q}$ and $y^-_{x, q} u_{x, (q+1) \bmod k_x}$ its **outer edges**, and $z^-_{x, q} y^-_{x, q}$ its **middle edge**.

   Call the resulting even cycle $C(x)$ (of length $2k_x + 2(a_x + b_x) \ge 4$). Place **all** edges of $C(x)$ into $E_1$ (colour $1$). Note that $C(x)$ admits exactly two perfect matchings:
   - **$M^+_x$**, consisting of every unsubdivided $e^+_{x, i}$, both outer edges of every positive port on $C(x)$, and the middle edge of every negative port on $C(x)$;
   - **$M^-_x$**, consisting of every unsubdivided $e^-_{x, i}$, both outer edges of every negative port on $C(x)$, and the middle edge of every positive port on $C(x)$.

   Clearly $M^+_x \sqcup M^-_x = E(C(x))$ (they are complementary, edge-disjoint perfect matchings of $C(x)$).

2. **Clause gadgets.**
   For each clause $C_j = \ell_{j, 1} \lor \ell_{j, 2} \lor \ell_{j, 3}$ ($1 \le j \le m$), add two new vertices $c_{j, U} \in U$ and $c_{j, V} \in V$ and put the edge $c_{j, U} c_{j, V}$ into $E_1$ (colour $1$). For each $r \in \{1, 2, 3\}$, let $(y_{j, r}, z_{j, r})$ (with $y_{j, r} \in V$, $z_{j, r} \in U$) be the unique port assigned to the literal occurrence $\ell_{j, r}$, and put the two edges
   $$c_{j, U} y_{j, r} \qquad \text{and} \qquad c_{j, V} z_{j, r}$$
   into $E_2$ (colour $2$).

### Structural and Complexity Properties
- **Bipartite & balanced:** Every edge of $C(x)$ joins a vertex of $U$ to a vertex of $V$ (each $e^+_{x, p}$ connects $U \to V \to U \to V$, and each $e^-_{x, q}$ connects $V \to U \to V \to U$), every $c_{j, U} c_{j, V}$ joins $U$ to $V$, every $c_{j, U} y_{j, r}$ joins $U$ to $V$, and every $c_{j, V} z_{j, r}$ joins $V$ to $U$. Moreover,
  $$|U| = |V| = \sum_{x} (k_x + a_x + b_x) + m.$$
- **Simple:** Each cycle $C(x)$ has length at least $4$, each literal occurrence has a distinct port $(y_{j, r}, z_{j, r})$, and $E_1 \cap E_2 = \emptyset$ (every edge of $E_2$ has one endpoint in $\{c_{j, U}, c_{j, V}\}$ and the other in a port, whereas no edge of $E_1$ does).
- **Degree bounds:** Every $u_{x, i}, v_{x, i}$ has degree $2$ (both edges in $E_1$); every port vertex $y, z$ has degree $3$ (two edges in $E_1$, one edge in $E_2$); every clause vertex $c_{j, U}, c_{j, V}$ has degree $4$ (one edge in $E_1$, three edges in $E_2$). Thus $\Delta(B_\Phi) \le 4$, $\Delta(B_\Phi[E_1]) \le 2$ (disjoint union of even cycles $C(x)$ and $K_2$ edges $c_{j, U} c_{j, V}$), and $\Delta(B_\Phi[E_2]) \le 3$.
- **Size & computability:** $B_\Phi$ has $2 \sum_x (k_x + a_x + b_x) + 2m = O(n + m)$ vertices and $O(n + m)$ edges (using $\sum_x (a_x + b_x) = 3m$), and is clearly computable from $\Phi$ in logarithmic space (hence polynomial time).

### Correctness

**($\Rightarrow$) Suppose $\Phi$ has a satisfying assignment $\phi : \{x_1, \dots, x_n\} \to \{\mathrm{TRUE}, \mathrm{FALSE}\}$.**
For each variable $x$, write $M^{\phi(x)}_x := M^+_x$ if $\phi(x) = \mathrm{TRUE}$ and $M^{\phi(x)}_x := M^-_x$ if $\phi(x) = \mathrm{FALSE}$, and let $M^{\neg \phi(x)}_x$ be the complementary matching on $C(x)$. Define
$$M_1 \;:=\; \bigcup_{x} M^{\phi(x)}_x \;\cup\; \{c_{j, U} c_{j, V} : 1 \le j \le m\}.$$
Since the cycles $C(x)$ and the edges $c_{j, U} c_{j, V}$ partition $V(B_\Phi)$, $M_1$ is a perfect matching of $B_\Phi$, and clearly $M_1 \subseteq E_1$.

Next, for each clause $C_j$ ($1 \le j \le m$), choose one index $r_j \in \{1, 2, 3\}$ such that $\ell_{j, r_j}$ evaluates to $\mathrm{TRUE}$ under $\phi$, and let $(y^*_j, z^*_j) := (y_{j, r_j}, z_{j, r_j})$ be its port, with middle edge $e^*_j := y^*_j z^*_j$. Notice that because $\ell_{j, r_j}$ evaluates to $\mathrm{TRUE}$ under $\phi$:
- if $\ell_{j, r_j} = x$ is positive, then $\phi(x) = \mathrm{TRUE}$, so $M^{\phi(x)}_x = M^+_x$ uses the two outer edges of this port and $M^{\neg\phi(x)}_x = M^-_x$ contains $e^*_j$;
- if $\ell_{j, r_j} = \neg x$ is negative, then $\phi(x) = \mathrm{FALSE}$, so $M^{\phi(x)}_x = M^-_x$ uses the two outer edges of this port and $M^{\neg\phi(x)}_x = M^+_x$ contains $e^*_j$.

In both cases, $e^*_j \in \bigcup_x M^{\neg\phi(x)}_x$. Moreover, the ports $(y^*_j, z^*_j)$ are pairwise disjoint across $j = 1, \dots, m$ (each clause picks a port belonging to one of its own occurrences). Define
$$M_2 \;:=\; \Bigl(\bigcup_{x} M^{\neg\phi(x)}_x \setminus \{e^*_1, \dots, e^*_m\}\Bigr) \;\cup\; \{c_{j, U} y^*_j,\; c_{j, V} z^*_j : 1 \le j \le m\}.$$
We check that $M_2$ is a perfect matching of $B_\Phi$:
- Every clause vertex $c_{j, U}$ and $c_{j, V}$ is matched exactly once, by $c_{j, U} y^*_j$ and $c_{j, V} z^*_j$ respectively.
- Deleting the pairwise vertex-disjoint edges $e^*_j = y^*_j z^*_j$ from the perfect matching $\bigcup_x M^{\neg\phi(x)}_x$ of $\bigcup_x V(C(x))$ leaves precisely the vertices $\{y^*_j, z^*_j : 1 \le j \le m\}$ uncovered; each is matched exactly once by $c_{j, U} y^*_j$ or $c_{j, V} z^*_j$.

Finally, $M_1 \cap M_2 = \emptyset$ because $M^{\phi(x)}_x \cap M^{\neg\phi(x)}_x = \emptyset$ for every $x$, and the added edges $c_{j, U} y^*_j, c_{j, V} z^*_j$ lie in $E_2$ whereas $M_1 \subseteq E_1$.

**($\Leftarrow$) Suppose $B_\Phi$ has edge-disjoint perfect matchings $M_1, M_2$ with $M_1 \subseteq E_1$.**
Since $B_\Phi[E_1]$ is the disjoint union of the even cycles $C(x)$ and the single edges $c_{j, U} c_{j, V}$, the perfect matching $M_1 \subseteq E_1$ must contain $c_{j, U} c_{j, V}$ for every $j \in \{1, \dots, m\}$, and for every variable $x$ the intersection $M_1 \cap E(C(x))$ must equal either $M^+_x$ or $M^-_x$. Define a truth assignment $\phi : \{x_1, \dots, x_n\} \to \{\mathrm{TRUE}, \mathrm{FALSE}\}$ by
$$\phi(x) \;:=\; \begin{cases} \mathrm{TRUE} & \text{if } M_1 \cap E(C(x)) = M^+_x, \\ \mathrm{FALSE} & \text{if } M_1 \cap E(C(x)) = M^-_x. \end{cases}$$

Fix any clause $C_j$ ($1 \le j \le m$). Since $c_{j, U} c_{j, V} \in M_1$ and $M_1 \cap M_2 = \emptyset$, the matching $M_2$ cannot use $c_{j, U} c_{j, V}$, so $M_2$ must match $c_{j, U}$ via some colour-$2$ edge $c_{j, U} y_{j, r}$ ($r \in \{1, 2, 3\}$). Let $x$ be the underlying variable of the literal $\ell_{j, r}$, and let $w \in \{u_{x, i}, v_{x, i}\}$ be the unique neighbor of $y_{j, r}$ along an outer edge $w y_{j, r}$ of the port $(y_{j, r}, z_{j, r})$:
- if $\ell_{j, r} = x$ is positive, $w = u_{x, p}$ for its occurrence index $p$;
- if $\ell_{j, r} = \neg x$ is negative, $w = u_{x, (q+1) \bmod k_x}$ for its occurrence index $q$.

Observe that $\deg_{B_\Phi}(w) = 2$: its only two incident edges are $w y_{j, r}$ and one adjacent cycle edge $e' \in E(C(x))$. Now trace the forced choices at $y_{j, r}$ and $w$:
1. Since $c_{j, U} y_{j, r} \in M_2$ and $M_2$ is a matching, $w y_{j, r} \notin M_2$.
2. Since $M_2$ covers $w$ and $\deg_{B_\Phi}(w) = 2$, we must have $e' \in M_2$.
3. Since $M_1 \cap M_2 = \emptyset$, we must have $e' \notin M_1$.
4. Since $M_1$ covers $w$ and $\deg_{B_\Phi}(w) = 2$, we must have $w y_{j, r} \in M_1$.

If $\ell_{j, r} = x$ is positive, then $w y_{j, r} = u_{x, p} y^+_{x, p} \in M^+_x \setminus M^-_x$, so $w y_{j, r} \in M_1$ forces $M_1 \cap E(C(x)) = M^+_x$, hence $\phi(x) = \mathrm{TRUE}$ and $\ell_{j, r}$ is satisfied. If $\ell_{j, r} = \neg x$ is negative, then $w y_{j, r} = y^-_{x, q} u_{x, (q+1) \bmod k_x} \in M^-_x \setminus M^+_x$, so $w y_{j, r} \in M_1$ forces $M_1 \cap E(C(x)) = M^-_x$, hence $\phi(x) = \mathrm{FALSE}$ and $\ell_{j, r}$ is satisfied.

Thus every clause $C_j$ is satisfied by $\phi$, so $\Phi$ is satisfiable. $\square$

*(Remark: The same reduction works for arbitrary $k$-SAT with $k \ge 1$, giving $\Delta(B_\Phi[E_2]) \le k$ and $\Delta(B_\Phi) \le k + 1$. In particular, even for `3-SAT` instances with bounded variable occurrences — e.g., at most $3$ occurrences per variable, so $k_x = 2$ — the proof holds verbatim.)*

---

## Exact Verification

`verify.py` (pure Python stdlib, integer arithmetic only — zero floats) implements the exact reduction $\Phi \mapsto B_\Phi$ and verifies:
1. On 7 diverse $3$-SAT instances (1-var SAT, 1-var UNSAT, duplicate-variable SAT, 2-var XOR SAT, 2-var all-4-clauses UNSAT, 3-var 7-clause SAT, and 3-var 8-clause UNSAT):
   - $B_\Phi$ is simple, bipartite, balanced ($|U| = |V| = \sum_x (k_x + a_x + b_x) + m$), $E_1 \cap E_2 = \emptyset$, $\Delta(B_\Phi) \le 4$, $\Delta(B_\Phi[E_1]) \le 2$, $\Delta(B_\Phi[E_2]) \le 3$;
   - $B_\Phi[E_1]$ decomposes strictly into even cycles $C(x)$ of length $2k_x + 2(a_x + b_x)$ and $m$ isolated $K_2$ edges;
   - Every satisfying assignment $\phi$ explicitly constructs a valid witness $(M_1, M_2)$ (passing independent validation);
   - Exact enumeration of all perfect matchings $M_1$ of $B_\Phi[E_1]$ coupled with exact augmenting-path matching for $M_2$ on $B_\Phi \setminus M_1$ matches exact satisfiability of $\Phi$ on every instance (confirming zero valid $(M_1, M_2)$ pairs on every UNSAT instance!),

printing `PASS`.
