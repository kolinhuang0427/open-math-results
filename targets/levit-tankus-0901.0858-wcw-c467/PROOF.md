# Proof: Computing $\mathrm{WCW}(G)$ in Polynomial Time for $\{C_4, C_6, C_7\}$-Free Graphs

## Resolution Statement

**Conjecture 1 of Levit and Tankus (2011) is TRUE.** There is a deterministic polynomial-time algorithm (running in $O(|V|^4)$ time, and in particular $O(|V|^3(|V|+|E|))$ time without invoking any sparsity bound, outputting an exact rational basis in polynomial bit-size) that computes the vector space $\mathrm{WCW}(G)$ of all weight functions $w : V(G) \to \mathbb{R}$ for which a given $\{C_4, C_6, C_7\}$-free simple graph $G$ is $w$-well-covered.

- **Source paper:** Vadim E. Levit and David Tankus, *Weighted well-covered graphs without $C_4, C_5, C_6, C_7$*, `arXiv:0901.0858v4` (revised August 19, 2010), published in *Discrete Applied Mathematics* **159**(5) (2011) 354–359, [DOI: 10.1016/j.dam.2010.11.009](https://doi.org/10.1016/j.dam.2010.11.009).
- **Exact open statement** (`paper.tex:691–699`, `\label{conj1}`):
  > **Conjecture 1.** The following problem can be solved in polynomial time:
  >
  > Input: A graph $G$ which contains neither $C_4$ nor $C_6$ nor $C_7$.
  >
  > Question: Find the vector space of weight functions $w$ under which the graph $G$ is $w$-well-covered.
- **Note on forbidden cycles** (`paper.tex:67–74`): Throughout, a graph $G = (V, E)$ is simple (finite, undirected, loopless, no multiple edges), and "does not contain $C_k$" means $G$ contains no (not necessarily induced) subgraph isomorphic to $C_k$.
- **Related later paper:** David Tankus, *Recognizing generating subgraphs in graphs without cycles of lengths 6 and 7*, *Discrete Applied Mathematics* **283** (2020) 189–198, [DOI: 10.1016/j.dam.2020.01.012](https://doi.org/10.1016/j.dam.2020.01.012), solves recognition of a *given* generating subgraph in $\{C_6, C_7\}$-free graphs rather than computing $\mathrm{WCW}(G)$ in $\{C_4, C_6, C_7\}$-free graphs.
- **Computational verifier:** [verify.py](verify.py) (strictly integer and `fractions.Fraction` arithmetic; zero floats).

---

## 1. Preliminaries and Notation

For a vertex subset $S \subseteq V$ and integer $i \ge 1$, write
$$N_i(S) := \{u \in V : \min_{s \in S} d(u, s) = i\}, \qquad N[S] := S \cup N_1(S),$$
and abbreviate $N_i(\{v\}), N[\{v\}]$ to $N_i(v), N[v]$. For $w : V \to \mathbb{R}$, set $w(S) := \sum_{s \in S} w(s)$. A graph $G$ is *$w$-well-covered* if all maximal independent sets (MISs) of $G$ have equal $w$-weight. Denote by $\mathrm{WCW}(G) \subseteq \mathbb{R}^V$ the vector space of all such weight functions.

An induced complete bipartite subgraph $B$ of $G$ with bipartition $(B_X, B_Y)$ ($B_X, B_Y \neq \emptyset$) is *generating* if there exists an independent set $S \subseteq V$ such that $S \cup B_X$ and $S \cup B_Y$ are both MISs of $G$; it produces the linear constraint $w(B_X) = w(B_Y)$. Note that because $G$ is $C_4$-free, every complete bipartite induced subgraph has $\min(|B_X|, |B_Y|) = 1$.

We recall two foundational results from `arXiv:0901.0858v4`:

- **Proposition 1 (`\label{prop1}`).** An induced complete bipartite subgraph $B = (B_X, B_Y)$ is generating if and only if there exists an independent set $S \subseteq N_2(V(B))$ dominating $M_1(B_X) \cup M_1(B_Y)$, where for $\{P, Q\} = \{B_X, B_Y\}$,
  $$M_1(P) := N_1(P) \cap N_2(Q), \qquad M_2(P) := N_1(M_1(P)) \cap N_2(V(B)).$$
  (Equivalently, any independent set $S \subseteq V \setminus N[V(B)]$ dominating $M_1(B_X) \cup M_1(B_Y)$ is a *witness* of $B$, since extending $S$ to an MIS $S^*$ of $G \setminus N[V(B)]$ makes $S^* \cup B_X$ and $S^* \cup B_Y$ MISs of $G$.)
- **Theorem 3.2 (`\label{space}`).** A weight function $w : V \to \mathbb{R}$ lies in $\mathrm{WCW}(G)$ if and only if it satisfies $w(B_X) = w(B_Y)$ for every generating subgraph $B$ of $G$. Hence $\mathrm{WCW}(G) = \bigcap_{v \in V} L_v$, where $L_v$ is the subspace satisfying $w(v) = w(B_Y)$ for all generating stars $B = (\{v\}, B_Y)$ ($B_Y \subseteq N_1(v)$ non-empty and independent).

For a fixed vertex $v \in V$, we introduce:
- $K_1(v)$: the isolated vertices of $G[N_1(v)]$, and $K_2(v) := N_1(v) \setminus K_1(v)$.
- For each $y \in N_1(v)$:
  $$M_1(y) := N_1(y) \cap N_2(v), \qquad M_2^{\mathrm{cand}}(y) := N_1(M_1(y)) \cap N_2(\{v, y\}) = N_1(M_1(y)) \setminus (\{v\} \cup N_1(v) \cup M_1(y)).$$
  (The second equality holds because every neighbor of $z \in M_1(y)$ has distance at most $2$ from $\{v, y\}$, and $N_1(y) \subseteq \{v\} \cup N_1(v) \cup M_1(y)$.)
- The *candidate set*
  $$D_{\mathrm{cand}}(v) := \{y \in N_1(v) : \exists \text{ independent set } S_y \subseteq M_2^{\mathrm{cand}}(y) \text{ dominating } M_1(y)\}.$$
  By Proposition 1, $y \in D_{\mathrm{cand}}(v)$ if and only if $(\{v\}, \{y\})$ is generating in the induced subgraph $H_y := G[\{v, y\} \cup M_1(y) \cup M_2^{\mathrm{cand}}(y)]$ (in particular, if $M_1(y) = \emptyset$, then $y \in D_{\mathrm{cand}}(v)$ with witness $S_y = \emptyset$). Any generating star $B = (\{v\}, B_Y)$ satisfies $B_Y \subseteq D_{\mathrm{cand}}(v)$, because for each $y \in B_Y$, if $S \subseteq N_2(\{v\} \cup B_Y)$ witnesses $B$, then $S \cap M_2^{\mathrm{cand}}(y)$ is an independent set in $M_2^{\mathrm{cand}}(y)$ dominating $M_1(y)$.
- The *$C_5$-graph* $H(v)$ with vertex set $K_1(v) \cap D_{\mathrm{cand}}(v)$, where two distinct vertices $y_1, y_2$ are adjacent in $H(v)$ if and only if there is an edge $z_1 z_2 \in E(G)$ with $z_1 \in M_1(y_1)$ and $z_2 \in M_1(y_2)$ (equivalently, $v - y_1 - z_1 - z_2 - y_2 - v$ is a $C_5$ in $G$).
- Note that we work throughout with $M_2^{\mathrm{cand}}(y)$ (which may intersect $N_2(v)$ via $C_5$-edges), *not* only $M_2(y) \cap N_3(v)$ as in Theorem `generatingfamily` of `arXiv:0901.0858v4`.

**Remark on Theorem `generating1` (polynomial-time recognition of generating stars).** For any non-empty independent set $B_Y \subseteq N_1(v)$ in a $\{C_4, C_6, C_7\}$-free graph $G$, Theorem `generating1` (`paper.tex:251–397`) decides whether $B = (\{v\}, B_Y)$ is generating (and outputs an explicit witness $S_{B_X} \cup S_{B_Y}$) in $O(|V|(|V|+|E|))$ time. Indeed:
1. For $P \in \{\{v\}, B_Y\}$ with $\{P, Q\} = \{\{v\}, B_Y\}$, every vertex of $M_2(P)$ has exactly one neighbor in $M_1(P)$: if $w \in M_2(P)$ had two neighbors $z_1, z_2 \in M_1(P)$, then for $P = \{v\}$ we get the $C_4$ $v - z_1 - w - z_2 - v$; for $P = B_Y$, if $z_1, z_2 \in M_1(y_i)$ we get $y_i - z_1 - w - z_2 - y_i$ ($C_4$), while if $z_1 \in M_1(y_i), z_2 \in M_1(y_j)$ ($i \neq j$) we get $v - y_i - z_1 - w - z_2 - y_j - v$ ($C_6$).
2. Every connected component of $G[M_2(P)]$ has size at most $2$: suppose $w_1 - w_2 - w_3$ is a path in $M_2(P)$, with $w_1$ adjacent to $z_1 \in M_1(P)$ and $w_3$ adjacent to $z_3 \in M_1(P)$.
   - For $P = \{v\}$, we have $z_1, z_3 \in N_1(v)$; if $z_1 = z_3$ then $z_1 - w_1 - w_2 - w_3 - z_1$ is a $C_4$, else $v - z_1 - w_1 - w_2 - w_3 - z_3 - v$ is a $C_6$.
   - For $P = B_Y$, let $z_1 \in M_1(y_1)$ and $z_3 \in M_1(y_3)$. Note $w_i \in N_3(v) \cup \bigcup_{t \in K_1(v) \setminus B_Y} M_1(t)$ (verified in Lemma 2.1 below). If $w_1, w_2, w_3 \in N_3(v)$, then $w_2 \in M_2(B_Y)$ also has a neighbor $z_2 \in M_1(y_2)$ ($y_2 \in B_Y$): if $y_1 \neq y_2$ then $v - y_1 - z_1 - w_1 - w_2 - z_2 - y_2 - v$ is a $C_7$ (all $7$ vertices distinct, using Lemma 2.1(2) for $z_1 \neq z_2$), so $w_1 w_2 \in E$ forces $y_1 = y_2$, and symmetrically $w_2 w_3 \in E$ forces $y_2 = y_3$; hence $y_1 = y_3$, giving $C_4$ ($z_1 - w_1 - w_2 - w_3 - z_1$ if $z_1 = z_3$) or $C_6$ ($y_1 - z_1 - w_1 - w_2 - w_3 - z_3 - y_1$ if $z_1 \neq z_3$). If any $w_i \in M_1(t)$ for $t \in K_1(v) \setminus B_Y$, we likewise obtain a forbidden cycle: if $w_2 \in M_1(t)$ then $v - y_1 - z_1 - w_1 - w_2 - t - v$ is a $C_6$ (note $w_1 \neq t$ as $w_1 \notin N_1(v)$); if $w_1 \in M_1(t)$ and $w_2 \in N_3(v)$ then $v - t - w_1 - w_2 - w_3 - z_3 - y_3 - v$ is a $C_7$ (unless $w_3 \in M_1(t')$: if $t' = t$ then $t - w_1 - w_2 - w_3 - t$ is a $C_4$, else $v - t - w_1 - w_2 - w_3 - t' - v$ is a $C_6$); if $w_1 \in M_1(t_1)$ and $w_2 \in M_1(t_2)$ with $t_1 = t_2$ then $v - y_3 - z_3 - w_3 - w_2 - t_1 - v$ is a $C_6$ (unless $w_3 \in M_1(t_1)$, giving $C_4$ $t_1 - w_1 - w_2 - w_3 - t_1$), while if $t_1 \neq t_2$ then $v - y_1 - z_1 - w_1 - w_2 - t_2 - v$ is a $C_6$. All cases are contradictory.
3. No edge joins $M_2(\{v\}) \setminus M_2(B_Y)$ to $M_2(B_Y) \setminus M_2(\{v\})$ and $M_2(\{v\}) \cap M_2(B_Y)$ is independent with no edges to the rest of $M_2(\{v\}) \cup M_2(B_Y)$: for $w_1 \in M_2(\{v\})$ (so $w_1 \in M_1(t)$, $t \in M_1(\{v\})$) and $w_2 \in M_2(B_Y)$ (adjacent to $z \in M_1(y)$, $y \in B_Y$) with $w_1 w_2 \in E$, we get $v - t - w_1 - w_2 - z - y - v$, a $C_6$ (noting $w_2 \neq t$ as $w_2 \notin N_1(v)$).
4. Consequently, a witness for $B$ exists iff for each $P \in \{\{v\}, B_Y\}$ there is an independent set $S_P \subseteq M_2(P)$ dominating $M_1(P)$. Unit-capacity Ford–Fulkerson on the network $F_P$ (source $s \to M_1(P) \to M_2(P) \to \{a_i\} \to t$, one node $a_i$ per component $A_i$ of $G[M_2(P)]$, all capacities $1$) finds an independent set $S_P \subseteq M_2(P)$ maximizing $|M_1(P) \cap N_1(S_P)|$ in at most $|M_1(P)| \le |V|$ augmenting paths, each taking $O(|V| + |E|)$ time via BFS. Hence $S_P$ dominates $M_1(P)$ iff the maximum flow equals $|M_1(P)|$.

In particular, applying this to $B = (\{v\}, \{y\})$ in $H_y$ decides $y \in D_{\mathrm{cand}}(v)$ and produces a witness $S_y \subseteq M_2^{\mathrm{cand}}(y)$ in $O(|V|(|V|+|E|))$ time.

---

## 2. Structural Decomposition of $N_1(v) \cup N_2(v) \cup N_3(v)$

Throughout Sections 2–5, $G = (V, E)$ is a simple $\{C_4, C_6, C_7\}$-free graph and $v \in V$ is fixed.

### Lemma 2.1 (Local Structure and $K_2$-Decoupling)
The following hold for every vertex $v \in V$:
1. Every connected component of $G[N_1(v)]$ is isomorphic to $K_1$ or $K_2$.
2. The sets $M_1(y)$ ($y \in N_1(v)$) are pairwise disjoint.
3. For every $t \in K_2(v)$ and every $y \in N_1(v) \setminus \{t\}$, there is no edge between $M_1(t)$ and $M_1(y)$.
4. For every $y \in K_2(v)$, $M_2^{\mathrm{cand}}(y) \subseteq N_3(v)$; for every $y \in K_1(v)$, $M_2^{\mathrm{cand}}(y) \subseteq N_3(v) \cup \bigcup_{t \in K_1(v) \setminus \{y\}} M_1(t)$.
5. For every $t \in K_2(v)$ and every $y \in N_1(v) \setminus \{t\}$, there is no edge between $M_1(t)$ and $M_2^{\mathrm{cand}}(y)$, and no edge between $M_2^{\mathrm{cand}}(t)$ and $M_2^{\mathrm{cand}}(y)$.
6. For any two distinct vertices $y_1, y_2 \in K_1(v)$, there is at most one edge between $M_1(y_1)$ and $M_1(y_2)$.
7. (*Sparsity*) $|E| \le \frac{|V|}{4}\bigl(1 + \sqrt{4|V|-3}\bigr) = O(|V|^{3/2})$.

**Proof.**
1. A path $a - b - c$ in $G[N_1(v)]$ yields the $C_4$ $v - a - b - c - v$.
2. A vertex $z \in M_1(y_1) \cap M_1(y_2)$ ($y_1 \neq y_2$) yields the $C_4$ $v - y_1 - z - y_2 - v$.
3. Let $t'$ be the unique neighbor of $t$ in $N_1(v)$, and suppose $u \in M_1(t)$ and $z \in M_1(y)$ are adjacent ($u \neq z$ by (2)). If $y = t'$ then $t - u - z - t' - t$ is a $C_4$; if $y \neq t'$ then $v - t' - t - u - z - y - v$ is a $C_6$.
4. Every $w \in M_2^{\mathrm{cand}}(y)$ lies in $N_2(v) \cup N_3(v)$ since $w \notin \{v\} \cup N_1(v)$ and $w$ has a neighbor in $M_1(y) \subseteq N_2(v)$. If $w \in N_2(v)$, then $w \in M_1(t)$ for some $t \in N_1(v) \setminus \{y\}$ (since $w \notin M_1(y)$); by (3), neither $y$ nor $t$ can belong to $K_2(v)$.
5. Let $t'$ be the neighbor of $t$ in $N_1(v)$. If $u \in M_1(t)$ is adjacent to $s \in M_2^{\mathrm{cand}}(y)$: if $s \in N_3(v)$ (adjacent to $z \in M_1(y)$, noting $u \neq z$ by (2)), then $v - t - u - s - z - t' - v$ is a $C_6$ when $y = t'$ and $v - t' - t - u - s - z - y - v$ is a $C_7$ when $y \neq t'$; if $s \in M_1(t'')$ ($t'' \in K_1(v) \setminus \{y\}$) then $v - t' - t - u - s - t'' - v$ is a $C_6$. Next, if $a \in M_2^{\mathrm{cand}}(t)$ (adjacent to $u \in M_1(t)$) is equal to or adjacent to $s \in M_2^{\mathrm{cand}}(y)$ (adjacent to $z \in M_1(y)$): note $a \in N_3(v)$ by (4). If $a = s$, then $v - t - u - a - z - y - v$ is a $C_6$. If $a s \in E$: if $s \in N_3(v)$ then $v - t - u - a - s - z - y - v$ is a $C_7$; if $s \in M_1(t'')$ ($t'' \in K_1(v)$) then $v - t - u - a - s - t'' - v$ is a $C_6$. (Note: if $a \in M_2^{\mathrm{cand}}(t)$ and $s \in M_2^{\mathrm{cand}}(y)$, we also get $M_2^{\mathrm{cand}}(t) \cap M_2^{\mathrm{cand}}(y) = \emptyset$.)
6. Suppose $z_1 z_2$ and $z_1' z_2'$ are two distinct edges with $z_1, z_1' \in M_1(y_1)$ and $z_2, z_2' \in M_1(y_2)$. If $z_1 = z_1'$ then $z_2 \neq z_2'$ and $y_2 - z_2 - z_1 - z_2' - y_2$ is a $C_4$; symmetrically if $z_2 = z_2'$. Otherwise all four vertices are distinct and $y_1 - z_1 - z_2 - y_2 - z_2' - z_1' - y_1$ is a $C_6$.
7. Since $G$ is $C_4$-free, each unordered pair of vertices has at most one common neighbor, so $\sum_{u \in V} \deg(u)(\deg(u)-1) \le |V|(|V|-1)$. By Cauchy–Schwarz, $\frac{4|E|^2}{|V|} - 2|E| \le |V|^2 - |V|$, giving $4|E|^2 - 2|V||E| - |V|^2(|V|-1) \le 0$ and $|E| \le \frac{|V|}{4}(1 + \sqrt{4|V|-3})$. $\square$

### Lemma 2.2 (Non-Candidate Isolation)
For every $t \in K_1(v) \setminus D_{\mathrm{cand}}(v)$, the set $M_1(t)$ is non-empty and contains a vertex $m^*(t) \in M_1(t)$ that has no neighbor in
$$\bigcup_{u \in N_1(v) \setminus \{t\}} M_1(u) \;\cup\; \bigcup_{y \in N_1(v) \setminus \{t\}} M_2^{\mathrm{cand}}(y)$$
and does not belong to $M_2^{\mathrm{cand}}(y)$ for any $y \in N_1(v) \setminus \{t\}$.

**Proof.**
If $M_1(t) = \emptyset$, then $\emptyset \subseteq M_2^{\mathrm{cand}}(t)$ dominates $M_1(t)$, so $t \in D_{\mathrm{cand}}(v)$, contradiction. Thus $M_1(t) \neq \emptyset$.

Let $S_t \subseteq M_2^{\mathrm{cand}}(t)$ be an independent set maximizing $|M_1(t) \cap N_1(S_t)|$ (as produced by Remark in Section 1; every vertex of $M_2^{\mathrm{cand}}(t)$ has a unique neighbor in $M_1(t)$, and every component of $G[M_2^{\mathrm{cand}}(t)]$ has size at most $2$). Since $t \notin D_{\mathrm{cand}}(v)$, there exists a vertex $z_t^* \in M_1(t)$ not dominated by $S_t$.

We first claim that every neighbor $b \in N_1(z_t^*) \cap M_2^{\mathrm{cand}}(t)$ belongs to $N_3(v)$ and lies in a $K_2$-component $\{a, b\}$ of $G[M_2^{\mathrm{cand}}(t)]$ with $a \in S_t$ adjacent to some $z' \in M_1(t) \setminus \{z_t^*\}$. Indeed, if $\{b\}$ were an isolated component of $G[M_2^{\mathrm{cand}}(t)]$, or if $\{a, b\}$ were a $K_2$-component with $a \notin S_t$, then since $b \notin S_t$, adding $b$ to $S_t$ would preserve independence and cover $z_t^*$, contradicting maximality of $S_t$. Thus $b$ lies in a $K_2$-component $\{a, b\}$ with $a \in S_t$, and $a$ cannot be adjacent to $z_t^*$ (else $S_t$ covers $z_t^*$), so $a$'s unique neighbor $z' \in M_1(t)$ satisfies $z' \neq z_t^*$. Now suppose for contradiction that $b \notin N_3(v)$. By Lemma 2.1(4), $b \in M_1(y)$ for some $y \in K_1(v) \setminus \{t\}$.
- If $a \in N_3(v)$, then $v - y - b - a - z' - t - v$ is a $C_6$ (distinct since $v \in N_0$, $y, t \in N_1$, $b, z' \in N_2$ with $b \neq z'$ by Lemma 2.1(2), $a \in N_3$).
- If $a \in M_1(y)$, then $v - y - b - a - z' - t - v$ is a $C_6$ (since $a \neq b$ as $ab \in E$).
- If $a \in M_1(u)$ for some $u \in K_1(v) \setminus \{t, y\}$, then $v - u - a - b - z_t^* - t - v$ is a $C_6$.
In all cases we obtain a contradiction. Hence $b \in N_3(v)$ for every $b \in N_1(z_t^*) \cap M_2^{\mathrm{cand}}(t)$.

Set $m^*(t) := z_t^*$. We verify all three exclusions for any $y \in N_1(v) \setminus \{t\}$:
1. $m^*(t)$ has no neighbor in $M_1(y)$: any such neighbor belongs to $N_1(z_t^*) \cap M_2^{\mathrm{cand}}(t)$ (since $M_1(y)$ is disjoint from $\{v\} \cup N_1(v) \cup M_1(t)$), contradicting $N_1(z_t^*) \cap M_2^{\mathrm{cand}}(t) \subseteq N_3(v)$.
2. $m^*(t) \notin M_2^{\mathrm{cand}}(y)$: otherwise $m^*(t)$ would have a neighbor in $M_1(y)$, contradicting (1).
3. $m^*(t)$ has no neighbor $s \in M_2^{\mathrm{cand}}(y)$: let $z_y \in M_1(y)$ be adjacent to $s$. Note $s \neq m^*(t)$ by (2). If $s \in M_1(t)$, then $v - y - z_y - s - z_t^* - t - v$ is a $C_6$. Otherwise $s \notin \{v\} \cup N_1(v) \cup M_1(t)$, so $s \in N_1(z_t^*) \cap M_2^{\mathrm{cand}}(t) \subseteq N_3(v)$, and again $v - y - z_y - s - z_t^* - t - v$ is a $C_6$. $\square$

---

## 3. The $C_5$-Component Constancy Lemma

### Theorem 3.1 ($C_5$-Component Constancy Lemma)
Let $v \in V$, and let $y_1, y_2 \in K_1(v) \cap D_{\mathrm{cand}}(v)$ be adjacent in $H(v)$, with unique connecting edge $z_1 z_2 \in E(G)$ ($z_1 \in M_1(y_1)$, $z_2 \in M_1(y_2)$). Then there exists an independent set $T_0 \subseteq N_1(v) \setminus \{y_1, y_2\}$ such that for every $w \in \mathrm{WCW}(G)$,
$$w(y_1) = w(y_2) = w(v) - w(T_0).$$
In particular, $w$ is constant on every connected component of $H(v)$.

**Proof.**
Since $y_1, y_2 \in D_{\mathrm{cand}}(v)$, pick independent sets $S_i \subseteq M_2^{\mathrm{cand}}(y_i)$ dominating $M_1(y_i)$ for $i = 1, 2$. Define
$$S_1' := S_1 \setminus N_1(z_1), \qquad S_2' := S_2 \setminus N_1(z_2), \qquad S_{12} := S_1' \cup S_2'.$$
We verify four structural properties of $S_{12}$:
1. *$S_1'$ dominates $M_1(y_1) \setminus \{z_1\}$, and $S_2'$ dominates $M_1(y_2) \setminus \{z_2\}$.* If $s \in S_1$ were adjacent to both $z_1$ and some $z' \in M_1(y_1) \setminus \{z_1\}$, then $y_1 - z_1 - s - z' - y_1$ would be a $C_4$. By symmetry, $S_2'$ dominates $M_1(y_2) \setminus \{z_2\}$.
2. *$S_1', S_2' \subseteq N_3(v) \cup \bigcup_{t \in K_1(v) \setminus \{y_1, y_2\}} M_1(t)$.* By Lemma 2.1(4), it suffices to show $S_1' \cap M_1(y_2) = \emptyset$ (and symmetrically $S_2' \cap M_1(y_1) = \emptyset$). Suppose $s \in S_1' \cap M_1(y_2)$ is adjacent to $z_1' \in M_1(y_1)$. Since $s \notin N_1(z_1)$, we have $s \neq z_2$; by Lemma 2.1(6), $z_1' \neq z_1$. Then $y_1 - z_1' - s - y_2 - z_2 - z_1 - y_1$ is a $C_6$, contradiction.
3. *$S_{12}$ is independent.* Since $S_1'$ and $S_2'$ are each independent, suppose $s_1 \in S_1'$ (adjacent to $z_1' \in M_1(y_1)$) and $s_2 \in S_2'$ (adjacent to $z_2' \in M_1(y_2)$) are equal or adjacent. By (2), $s_1, s_2 \notin \{v, y_1, y_2\} \cup M_1(y_1) \cup M_1(y_2)$, and $z_1' \neq z_2'$ by Lemma 2.1(2). If $s_1 = s_2$, then $v - y_1 - z_1' - s_1 - z_2' - y_2 - v$ is a $C_6$; if $s_1 s_2 \in E$, then $v - y_1 - z_1' - s_1 - s_2 - z_2' - y_2 - v$ is a $C_7$.
4. *$S_{12}$ has no edges to $\{v, y_1, y_2, z_1, z_2\}$.* No vertex of $S_{12}$ is adjacent to $v$ (since $S_{12} \subseteq N_2(v) \cup N_3(v)$) or to $y_1, y_2$ (by (2) and $S_i \subseteq N_2(\{v, y_i\})$). For $z_1$: $S_1' \cap N_1(z_1) = \emptyset$ by definition. If $s_2 \in S_2'$ (adjacent to $z_2' \in M_1(y_2) \setminus \{z_2\}$ by definition of $S_2'$, since $s_2 \notin N_1(z_2)$) were adjacent to $z_1$: if $s_2 \in N_3(v)$ then $v - y_1 - z_1 - s_2 - z_2' - y_2 - v$ is a $C_6$; if $s_2 \in M_1(t)$ with $t \in K_1(v) \setminus \{y_1, y_2\}$ then $v - t - s_2 - z_1 - z_2 - y_2 - v$ is a $C_6$. By symmetry, $S_{12}$ has no edge to $z_2$.

Now define:
- $M_{\mathrm{bad}}$: any MIS of $G\bigl[\bigcup_{t \in K_2(v)} M_1(t)\bigr]$. For any $u \in M_{\mathrm{bad}}$ (say $u \in M_1(t)$ with $K_2$-partner $t'$): $u$ has no edge to $v$ ($u \in N_2(v)$), no edge to $y_1, y_2$ (Lemma 2.1(2), since $u \in M_1(t)$ cannot also lie in $M_1(y_i)$), no edge to $z_1, z_2$ (Lemma 2.1(3)), and no edge to $S_{12}$ (Lemma 2.1(5)). Also $M_{\mathrm{bad}} \cap S_{12} = \emptyset$ by (2).
- $M_{\mathrm{other}}$: any MIS of $G\bigl[\bigl(\bigcup_{t \in K_1(v) \setminus \{y_1, y_2\}} M_1(t)\bigr) \setminus N[S_{12} \cup M_{\mathrm{bad}}]\bigr]$. It is disjoint from and has no edges to $S_{12} \cup M_{\mathrm{bad}}$ by definition; for any $u \in M_{\mathrm{other}}$ ($u \in M_1(t)$, $t \in K_1(v) \setminus \{y_1, y_2\}$), $u$ has no edge to $v$ ($u \in N_2(v)$), no edge to $y_1, y_2$ (by Lemma 2.1(2) and $C_4$: $v - t - u - y_i - v$), no edge to $z_1$ ($v - t - u - z_1 - z_2 - y_2 - v$ is a $C_6$), and no edge to $z_2$ ($v - t - u - z_2 - z_1 - y_1 - v$ is a $C_6$).
- $W_0 := S_{12} \cup M_{\mathrm{bad}} \cup M_{\mathrm{other}}$. Then $W_0$ is independent, disjoint from $\{v, y_1, y_2, z_1, z_2\}$, and has no edges to $\{v, y_1, y_2, z_1, z_2\}$.
- $T_0$: any MIS of $G\bigl[\{t \in N_1(v) \setminus \{y_1, y_2\} : N_1(t) \cap W_0 = \emptyset\}\bigr]$. Then $T_0$ is independent, disjoint from and non-adjacent to $W_0$ (by definition), and non-adjacent to $\{y_1, y_2, z_1, z_2\}$ (since $y_1, y_2 \in K_1(v)$ are isolated in $G[N_1(v)]$, and $z_1, z_2$ lie in $M_1(y_1), M_1(y_2)$, so any edge to $T_0$ gives a $C_4$ with $v$). Moreover, for every $t \in T_0$, every vertex of $M_1(t)$ lies in $N[W_0]$: if $t \in K_2(v)$ by maximality of $M_{\mathrm{bad}}$; if $t \in K_1(v)$ by maximality of $M_{\mathrm{other}}$ (since $t$ has no neighbor in $S_{12} \cup M_{\mathrm{bad}}$, no vertex of $M_1(t)$ lies in $W_0$).

Finally, choose two independent sets:
- $U_{12}$: an MIS of $G \setminus N[W_0 \cup T_0 \cup \{v, y_1, y_2, z_2\}]$,
- $U_{34}$: an MIS of $G \setminus N[W_0 \cup T_0 \cup \{v, y_1, y_2, z_1\}]$,

and set
$$I_1 := U_{12} \cup W_0 \cup \{v, z_2\}, \qquad I_2 := U_{12} \cup W_0 \cup T_0 \cup \{y_1, z_2\},$$
$$I_3 := U_{34} \cup W_0 \cup \{v, z_1\}, \qquad I_4 := U_{34} \cup W_0 \cup T_0 \cup \{y_2, z_1\}.$$

We check that $I_1$ and $I_2$ are MISs of $G$ (note the sets $U_{12}, W_0, T_0, \{v\}, \{y_1\}, \{z_2\}$ are pairwise disjoint, and $v z_2 \notin E$, $y_1 z_2 \notin E$ since $z_2 \in M_1(y_2)$):
- *Independence:* follows immediately from the disjointness and non-adjacency properties proved above, plus $U_{12} \cap N[W_0 \cup T_0 \cup \{v, y_1, y_2, z_2\}] = \emptyset$.
- *Domination for $I_1$:* every vertex outside $N[W_0 \cup T_0 \cup \{v, y_1, y_2, z_2\}]$ is in $N[U_{12}]$. Of the remaining set: $N[W_0]$ is dominated by $W_0$; $N[v] \supseteq T_0 \cup \{y_1, y_2\}$ is dominated by $v$; for $T_0$, $N[T_0] \cap (\{v\} \cup N_1(v))$ is dominated by $v$ and $N[T_0] \cap N_2(v) = \bigcup_{t \in T_0} M_1(t) \subseteq N[W_0]$; for $z_2$, $N[z_2]$ is dominated by $z_2$; for $y_1$, $N[y_1] = \{v, y_1, z_1\} \cup (M_1(y_1) \setminus \{z_1\})$, dominated by $v, z_2, S_1'$; for $y_2$, $N[y_2] = \{v, y_2, z_2\} \cup (M_1(y_2) \setminus \{z_2\})$, dominated by $v, z_2, S_2'$.
- *Domination for $I_2$:* every vertex outside $N[W_0 \cup T_0 \cup \{v, y_1, y_2, z_2\}]$ is in $N[U_{12}]$. Of the remaining set: $N[W_0], N[T_0], N[y_1], N[z_2]$ are dominated by $W_0, T_0, y_1, z_2$ respectively; $N[y_2] = \{v, y_2, z_2\} \cup (M_1(y_2) \setminus \{z_2\})$ is dominated by $y_1, z_2, S_2'$; and $N[v] = \{v, y_1, y_2\} \cup (N_1(v) \setminus \{y_1, y_2\})$ is dominated by $y_1, z_2$, and $W_0 \cup T_0$ (by maximality of $T_0$).

By symmetry, $I_3$ and $I_4$ are also MISs of $G$. For every $w \in \mathrm{WCW}(G)$, $w(I_1) = w(I_2)$ yields $w(v) = w(T_0) + w(y_1)$, and $w(I_3) = w(I_4)$ yields $w(v) = w(T_0) + w(y_2)$. Hence $w(y_1) = w(y_2) = w(v) - w(T_0)$. $\square$

---

## 4. Vanishing on Large $C_5$-Components

### Theorem 4.1 (Large $C_5$-Component Vanishing)
Let $v \in V$, and let $Q$ be a connected component of $H(v)$ with $|V(Q)| \ge 3$. Then for every $w \in \mathrm{WCW}(G)$ and every $y \in V(Q)$, we have $w(y) = 0$.

**Proof.**
Since $Q$ is connected and $|V(Q)| \ge 3$, $Q$ contains a vertex $y_2$ with two distinct neighbors $y_1, y_3 \in V(Q)$. By Theorem 3.1, all vertices in $V(Q)$ share a single weight $\alpha := w(y_1) = w(y_2) = w(y_3)$. Let $z_1 z_2$ ($z_1 \in M_1(y_1), z_2 \in M_1(y_2)$) and $z_3 z_4$ ($z_3 \in M_1(y_2), z_4 \in M_1(y_3)$) be the unique connecting edges from Lemma 2.1(6).

Observe first that $z_1, z_2, z_3, z_4$ are four distinct vertices with no edges among them other than $z_1 z_2$ and $z_3 z_4$:
- $z_1 \neq z_4$ by Lemma 2.1(2); $z_2 \neq z_3$ else $v - y_1 - z_1 - z_2 - z_4 - y_3 - v$ is a $C_6$.
- $z_2 z_3 \notin E$ else $v - y_1 - z_1 - z_2 - z_3 - z_4 - y_3 - v$ is a $C_7$.
- $z_1 z_4 \notin E$ else $v - y_2 - z_2 - z_1 - z_4 - y_3 - v$ is a $C_6$.
- $z_1 z_3 \notin E$ and $z_2 z_4 \notin E$ by Lemma 2.1(6).

Pick independent sets $S_i \subseteq M_2^{\mathrm{cand}}(y_i)$ dominating $M_1(y_i)$ for $i = 1, 2, 3$. We distinguish two cases according to whether $y_1 y_3 \in E(H(v))$.

#### Case 1: $y_1 y_3 \notin E(H(v))$ (induced $P_3$ in $H(v)$)
Set $S_1' := S_1 \setminus N_1(z_1)$, $S_2'' := S_2 \setminus (N_1(z_2) \cup N_1(z_3))$, $S_3' := S_3 \setminus N_1(z_4)$, and $S_{123} := S_1' \cup S_2'' \cup S_3'$.
- By $C_4$ (as in Theorem 3.1(1)), $S_1'$ dominates $M_1(y_1) \setminus \{z_1\}$, $S_2''$ dominates $M_1(y_2) \setminus \{z_2, z_3\}$, and $S_3'$ dominates $M_1(y_3) \setminus \{z_4\}$.
- Since $y_1 y_3 \notin E(H(v))$, no edge joins $M_1(y_1)$ to $M_1(y_3)$, so $S_1' \cap M_1(y_3) = S_3' \cap M_1(y_1) = \emptyset$. Combined with Theorem 3.1(2) on $(y_1, y_2)$ and $(y_2, y_3)$, we have $S_{123} \subseteq N_3(v) \cup \bigcup_{t \in K_1(v) \setminus \{y_1, y_2, y_3\}} M_1(t)$.
- *Independence of $S_{123}$:* pairs $(S_1', S_2'')$ and $(S_2'', S_3')$ are independent by Theorem 3.1(3); for $s_1 \in S_1'$ (adjacent to $z_1' \in M_1(y_1)$) and $s_3 \in S_3'$ (adjacent to $z_4' \in M_1(y_3)$), $s_1 = s_3$ gives $C_6$ ($v - y_1 - z_1' - s_1 - z_4' - y_3 - v$) and $s_1 s_3 \in E$ gives $C_7$ ($v - y_1 - z_1' - s_1 - s_3 - z_4' - y_3 - v$).
- *No edges from $S_{123}$ to $\{v, y_1, y_2, y_3, z_1, z_2, z_3, z_4\}$:* none to $v, y_1, y_2, y_3$ (as above). For $S_1'$: none to $z_1, z_2$ by Theorem 3.1(4); if $s_1 \in S_1'$ (hitting $z_1' \neq z_1$) hits $z_3$, then $s_1 \in N_3(v)$ gives $C_6$ ($v - y_1 - z_1' - s_1 - z_3 - y_2 - v$) while $s_1 \in M_1(t)$ ($t \notin \{y_1, y_2, y_3\}$) gives $C_6$ ($v - t - s_1 - z_3 - z_4 - y_3 - v$); if $s_1$ hits $z_4$, then $s_1 \in N_3(v)$ gives $C_6$ ($v - y_1 - z_1' - s_1 - z_4 - y_3 - v$) while $s_1 \in M_1(t)$ gives $C_6$ ($v - t - s_1 - z_4 - z_3 - y_2 - v$). Symmetrically $S_3'$ has no edge to $z_1, z_2, z_3, z_4$, and $S_2''$ has no edge to $z_1, z_2, z_3, z_4$ by Theorem 3.1(4) on $(y_1, y_2)$ and $(y_2, y_3)$.

Define $M_{\mathrm{bad}}$ (MIS of $G[\bigcup_{t \in K_2(v)} M_1(t)]$), $M_{\mathrm{other}}$ (MIS of $G[(\bigcup_{t \in K_1(v) \setminus \{y_1, y_2, y_3\}} M_1(t)) \setminus N[S_{123} \cup M_{\mathrm{bad}}]]$), $W_0 := S_{123} \cup M_{\mathrm{bad}} \cup M_{\mathrm{other}}$, and $T_0$ (MIS of $G[\{t \in N_1(v) \setminus \{y_1, y_2, y_3\} : N_1(t) \cap W_0 = \emptyset\}]$). By the exact same $C_4, C_6, C_7$ arguments as in Theorem 3.1, $W_0$ and $T_0$ are disjoint independent sets with no edges between them, no edges to $\{y_1, y_2, y_3, z_1, z_2, z_3, z_4\}$, $W_0$ has no edges to $v$, and $\bigcup_{t \in T_0} M_1(t) \subseteq N[W_0]$.

Choose maximal independent sets:
- $U_A$ in $G \setminus N[W_0 \cup T_0 \cup \{v, y_1, y_2, y_3, z_1, z_4\}]$,
- $U_B$ in $G \setminus N[W_0 \cup T_0 \cup \{v, y_1, y_2, y_3, z_2, z_3\}]$.

Then all four sets
$$I_{A1} := U_A \cup W_0 \cup \{v, z_1, z_4\}, \qquad I_{A2} := U_A \cup W_0 \cup T_0 \cup \{y_2, z_1, z_4\},$$
$$I_{B1} := U_B \cup W_0 \cup \{v, z_2, z_3\}, \qquad I_{B2} := U_B \cup W_0 \cup T_0 \cup \{y_1, y_3, z_2, z_3\}$$
are MISs of $G$ (independence follows from $z_1 z_4 \notin E$, $z_2 z_3 \notin E$, $y_2 \notin N(\{z_1, z_4\})$, $y_1, y_3 \notin N(\{z_2, z_3\})$, and $y_1, y_2, y_3 \in K_1(v)$; domination of $M_1(y_1), M_1(y_2), M_1(y_3)$ follows because $\{z_1, z_4\}$ dominates $\{z_2, z_3\}$ and $\{z_2, z_3\}$ dominates $\{z_1, z_4\}$, while $S_{123}$ dominates the rest; domination of $N[v]$ in $I_{A2}, I_{B2}$ follows because $z_1$ hits $y_1$, $z_4$ hits $y_3$, $z_2, z_3$ hit $y_2$, and $W_0 \cup T_0$ hits $N_1(v) \setminus \{y_1, y_2, y_3\}$).

From $w(I_{A1}) = w(I_{A2})$ we get $w(v) = w(T_0) + w(y_2) = w(T_0) + \alpha$. From $w(I_{B1}) = w(I_{B2})$ we get $w(v) = w(T_0) + w(y_1) + w(y_3) = w(T_0) + 2\alpha$. Subtracting yields $\alpha = 0$.

#### Case 2: $y_1 y_3 \in E(H(v))$ (triangle $C_3$ in $H(v)$)
Let $z_5 z_6 \in E(G)$ be the unique edge with $z_5 \in M_1(y_3)$ and $z_6 \in M_1(y_1)$. Applying the distinctness and non-adjacency check above to all three pairs of edges shows that $z_1, z_2, z_3, z_4, z_5, z_6$ are six distinct vertices and $G[\{z_1, z_2, z_3, z_4, z_5, z_6\}]$ is an induced $3 K_2$ with edges $z_1 z_2, z_3 z_4, z_5 z_6$ (indeed, $z_1 = z_6$ gives $C_6$ $v - y_2 - z_2 - z_1 - z_5 - y_3 - v$; $z_1 z_6 \in E$ gives $C_7$ $v - y_2 - z_2 - z_1 - z_6 - z_5 - y_3 - v$; all cross-edges are forbidden by Lemma 2.1(6) or $C_6$).

Set
$$S_1'' := S_1 \setminus (N_1(z_1) \cup N_1(z_6)), \quad S_2'' := S_2 \setminus (N_1(z_2) \cup N_1(z_3)), \quad S_3'' := S_3 \setminus (N_1(z_4) \cup N_1(z_5)),$$
and $S_{123} := S_1'' \cup S_2'' \cup S_3''$. By the exact same $C_4, C_6, C_7$ arguments as in Case 1 (applied to all three pairs of vertices in $\{y_1, y_2, y_3\}$), $S_1'', S_2'', S_3''$ dominate $M_1(y_1) \setminus \{z_1, z_6\}$, $M_1(y_2) \setminus \{z_2, z_3\}$, $M_1(y_3) \setminus \{z_4, z_5\}$ respectively; $S_{123}$ is independent, lies in $N_3(v) \cup \bigcup_{t \in K_1(v) \setminus \{y_1, y_2, y_3\}} M_1(t)$, and has no edges to $\{v, y_1, y_2, y_3, z_1, \dots, z_6\}$. Define $M_{\mathrm{bad}}, M_{\mathrm{other}}, W_0 := S_{123} \cup M_{\mathrm{bad}} \cup M_{\mathrm{other}}$, and $T_0$ (MIS of $G[\{t \in N_1(v) \setminus \{y_1, y_2, y_3\} : N_1(t) \cap W_0 = \emptyset\}]$) as in Case 1; again $W_0$ and $T_0$ have no edges to each other or to $\{y_1, y_2, y_3, z_1, \dots, z_6\}$, $W_0$ has no edge to $v$, and $\bigcup_{t \in T_0} M_1(t) \subseteq N[W_0]$.

**Subcase 2.1: $T_0 \neq \emptyset$.** Choose maximal independent sets:
- $U_A$ in $G \setminus N[W_0 \cup T_0 \cup \{v, y_1, y_2, y_3, z_1, z_3, z_5\}]$,
- $U_B$ in $G \setminus N[W_0 \cup T_0 \cup \{v, y_1, y_2, y_3, z_1, z_4, z_5\}]$.

Then $I_{A1} := U_A \cup W_0 \cup \{v, z_1, z_3, z_5\}$ and $I_{A2} := U_A \cup W_0 \cup T_0 \cup \{z_1, z_3, z_5\}$ are MISs (since $T_0 \neq \emptyset$ dominates $v$ in $I_{A2}$, while $\{z_1, z_3, z_5\}$ dominates $\{y_1, y_2, y_3, z_2, z_4, z_6\}$ and $S_{123}$ dominates the rest of $M_1(\{y_1, y_2, y_3\})$), giving $w(v) = w(T_0)$. Similarly $I_{B1} := U_B \cup W_0 \cup \{v, z_1, z_4, z_5\}$ and $I_{B2} := U_B \cup W_0 \cup T_0 \cup \{y_2, z_1, z_4, z_5\}$ are MISs (since $\{z_1, z_4, z_5\}$ dominates $\{y_1, y_3, z_2, z_3, z_6\}$), giving $w(v) = w(T_0) + w(y_2)$. Subtracting yields $\alpha = w(y_2) = 0$.

**Subcase 2.2: $T_0 = \emptyset$.** Then $N_1(v) \setminus \{y_1, y_2, y_3\} \subseteq N[W_0]$ (every other neighbor of $v$ is already dominated by $W_0$). Note also that $W_0$ gives the relation $w(v) = \alpha$ directly by setting $T_0 = \emptyset$ in $I_{B1}, I_{B2}$ above ($U_B \cup W_0 \cup \{v, z_1, z_4, z_5\}$ vs. $U_B \cup W_0 \cup \{y_2, z_1, z_4, z_5\}$).

For each $z \in \{z_1, \dots, z_6\}$ belonging to $M_1(y_i)$, define its *free $N_3$-neighborhood*
$$G(z) := (N_1(z) \cap N_3(v)) \setminus N[S_i''].$$
Observe that for any $a \in G(z)$ (with $z \in M_1(y_i)$):
- $a$ has no edge to $W_0$: none to $S_i''$ by definition; none to $S_j''$ ($j \neq i$) because a hit to $s \in S_j''$ (adjacent to $z' \in M_1(y_j)$) gives $C_7$ if $s \in N_3(v)$ ($v - y_i - z - a - s - z' - y_j - v$) or $C_6$ if $s \in M_1(t)$ ($v - t - s - a - z - y_i - v$); none to $M_{\mathrm{bad}}$ by Lemma 2.1(5); none to $M_{\mathrm{other}}$ ($u \in M_1(t)$ gives $C_6$ $v - t - u - a - z - y_i - v$).
- $a$ has no edge to $M_1(y_i) \setminus \{z\}$ (else $C_4$ with $y_i$) and no edge to any $z' \in \{z_1, \dots, z_6\} \setminus \{z, \bar{z}\}$ where $\bar{z}$ is the $3K_2$-partner of $z$ (else $C_6$: $v - y_i - z - a - z' - y_j - v$).
- If $a \in G(z)$ and $a' \in G(\bar{z})$ (for a $3K_2$-edge $z \bar{z}$), then either $a = a'$ or $a a' \notin E$ (else $z - \bar{z} - a' - a - z$ is a $C_4$); in either case $\{a, a'\}$ is independent!

Call $z$ *good* if $G(z) \neq \emptyset$ and *bad* if $G(z) = \emptyset$. Note that for a *bad* vertex $z \in M_1(y_i)$ with $3K_2$-partner $\bar{z}$, every neighbor of $z$ outside $\{y_i, \bar{z}\}$ lies in $N[W_0]$:
- $z$ has no neighbor in $N_1(v) \setminus \{y_i\}$ ($C_4$), none in $M_1(t)$ for $t \in K_2(v)$ (Lemma 2.1(3)), none in $M_1(t)$ for $t \in K_1(v) \setminus \{y_1, y_2, y_3\}$ ($v - t - u - z - \bar{z} - y_j - v$ is a $C_6$), none in $M_1(\{y_1, y_2, y_3\}) \setminus (M_1(y_i) \cup \{\bar{z}\})$ (induced $3K_2$ and Lemma 2.1(6));
- every neighbor of $z$ in $M_1(y_i) \setminus \{z_1, \dots, z_6\}$ lies in $N[S_i''] \subseteq N[W_0]$;
- every neighbor of $z$ in $N_3(v)$ lies in $N[S_i''] \subseteq N[W_0]$ (since $G(z) = \emptyset$).

There are three exhaustive subcases for the three $3K_2$-edges $(z_1, z_2), (z_3, z_4), (z_5, z_6)$:

- **Subcase 2.2(a): Some $3K_2$-edge has both endpoints good.** By cyclic symmetry of $(y_1, y_2, y_3)$, assume $a_1 \in G(z_1)$ and $a_2 \in G(z_2)$, and set $A_{12} := \{a_1, a_2\}$. By the observations above, $A_{12}$ is independent and has no edges to $W_0 \cup \{v, y_1, y_2, y_3, z_4, z_5\}$. Let $U$ be an MIS of $G \setminus N[W_0 \cup A_{12} \cup \{v, y_1, y_2, y_3, z_4, z_5\}]$. Then
  $$I_1 := U \cup W_0 \cup A_{12} \cup \{v, z_4, z_5\}, \qquad I_2 := U \cup W_0 \cup A_{12} \cup \{y_1, y_2, z_4, z_5\}$$
  are both MISs of $G$ ($A_{12}$ dominates $z_1, z_2$; $z_4$ dominates $y_3, z_3$; $z_5$ dominates $y_3, z_6$; $S_{123}$ dominates the rest of $M_1(\{y_1, y_2, y_3\})$; in $I_2$, $y_1, y_2$ dominate $v$, and $W_0$ dominates $N_1(v) \setminus \{y_1, y_2, y_3\}$ since $T_0 = \emptyset$). Thus $w(v) = w(y_1) + w(y_2) = 2\alpha$. Combined with $w(v) = \alpha$, we get $\alpha = 0$.

- **Subcase 2.2(b): No edge is (good, good), and some edge has one good and one bad endpoint.** By symmetry (cyclic and reflection), assume $z_1$ is good (pick $a_1 \in G(z_1)$) and $z_2$ is bad. Note $a_1 z_2 \notin E$, since $G(z_2) = \emptyset$ and $a_1 \notin N[S_2'']$ (checked above). Let:
  - $U_1$ be an MIS of $G \setminus N[W_0 \cup \{a_1, y_1, y_2, z_4, z_5\}]$;
  - $U_2$ be an MIS of $G \setminus N[W_0 \cup \{a_1, v, y_2, z_4, z_6, z_2\}]$.

  Consider the two pairs:
  1. $I_{1a} := U_1 \cup W_0 \cup \{a_1, y_1, y_2, z_4, z_5\}$ and $I_{1b} := U_1 \cup W_0 \cup \{a_1, y_1, z_2, z_4, z_5\}$: both are MISs ($a_1$ dominates $z_1$; $y_1$ dominates $v, z_1, z_6$; $z_4$ dominates $y_3, z_3$; $z_5$ dominates $y_3, z_6$; $S_{123}$ dominates the rest of $M_1(\{y_1, y_2, y_3\})$; $W_0$ dominates $N_1(v) \setminus \{y_1, y_2, y_3\}$; and since $z_2$ is bad, $N[z_2] \setminus \{y_2, z_1\} \subseteq N[W_0]$ so $z_2$ adds no uncovered neighbors in $I_{1b}$ beyond $N[W_0 \cup \{a_1, y_1\}]$). Hence $w(y_2) = w(z_2)$.
  2. $I_{2a} := U_2 \cup W_0 \cup \{a_1, y_2, z_4, z_6\}$ and $I_{2b} := U_2 \cup W_0 \cup \{a_1, v, z_2, z_4, z_6\}$: both are MISs ($a_1$ dominates $z_1$; $z_4$ dominates $y_3, z_3$; $z_6$ dominates $y_1, z_5$; $y_2$ dominates $v, z_2, z_3$ in $I_{2a}$, while $v, z_2$ dominate $v, y_1, y_2, y_3, z_1$ in $I_{2b}$; $W_0$ dominates $N_1(v) \setminus \{y_1, y_2, y_3\}$ and the rest of $M_1(\{y_1, y_2, y_3\})$; and since $z_2$ is bad, $N[z_2] \subseteq N[W_0 \cup \{a_1, y_2\}]$). Hence $w(y_2) = w(v) + w(z_2)$.

  Subtracting (1) from (2) gives $w(v) = 0$. Since $w(v) = \alpha$, we get $\alpha = 0$.

- **Subcase 2.2(c): All six vertices $z_1, \dots, z_6$ are bad.** Let:
  - $U_1$ be an MIS of $G \setminus N[W_0 \cup \{v, y_1, y_2, y_3, z_1, z_6\}]$,
  - $U_2$ be an MIS of $G \setminus N[W_0 \cup \{v, y_1, y_2, z_1, z_4, z_5\}]$,
  - $U_3$ be an MIS of $G \setminus N[W_0 \cup \{v, y_1, y_3, z_6, z_2, z_3\}]$.

  Since every $z_j$ is bad ($N[z_j] \setminus \{y_{i(j)}, \bar{z}_j\} \subseteq N[W_0]$) and $T_0 = \emptyset$ ($N_1(v) \setminus \{y_1, y_2, y_3\} \subseteq N[W_0]$), all three pairs are MISs:
  1. $U_1 \cup W_0 \cup \{y_1, y_2, y_3\}$ and $U_1 \cup W_0 \cup \{z_1, z_6, y_2, y_3\}$ $\implies w(y_1) = w(z_1) + w(z_6)$ (since $y_2$ dominates $v, z_2, z_3$ and $y_3$ dominates $v, z_4, z_5$).
  2. $U_2 \cup W_0 \cup \{y_1, y_2, z_4, z_5\}$ and $U_2 \cup W_0 \cup \{z_1, y_2, z_4, z_5\}$ $\implies w(y_1) = w(z_1)$ (since $y_2$ dominates $v, z_2, z_3$ and $z_5$ dominates $y_3, z_6$).
  3. $U_3 \cup W_0 \cup \{y_1, y_3, z_2, z_3\}$ and $U_3 \cup W_0 \cup \{z_6, y_3, z_2, z_3\}$ $\implies w(y_1) = w(z_6)$ (since $y_3$ dominates $v, z_4, z_5$ and $z_2$ dominates $y_2, z_1$).

  Combining (1)–(3) yields $\alpha = w(y_1) = w(z_1) = w(z_6) = 0$.

In every case $\alpha = 0$, so $w(y) = 0$ for all $y \in V(Q)$. $\square$

---

## 5. Exact Component Decoupling and Polynomial-Time Algorithm

For each vertex $v \in V$ with $D_{\mathrm{cand}}(v) \neq \emptyset$, partition $D_{\mathrm{cand}}(v)$ into the following family $\mathcal{P}_v$ of disjoint vertex subsets (called *parts*):
- **$\mathcal{K}_v$ ($K_2$-parts):** sets $K \cap D_{\mathrm{cand}}(v)$ for each $K_2$-component $K$ of $G[N_1(v)]$ that intersects $D_{\mathrm{cand}}(v)$ (each has size $1$ or $2$).
- **$\mathcal{H}_1(v)$ (singleton $H(v)$-parts):** connected components of $H(v)$ of size $1$.
- **$\mathcal{H}_2(v)$ (edge $H(v)$-parts):** connected components of $H(v)$ of size $2$.
- **$\mathcal{H}_3(v)$ (large $H(v)$-parts):** connected components of $H(v)$ of size at least $3$.

Set $\mathcal{P}_v^{\mathrm{small}} := \mathcal{K}_v \cup \mathcal{H}_1(v) \cup \mathcal{H}_2(v)$ and $\mathcal{P}_v := \mathcal{P}_v^{\mathrm{small}} \cup \mathcal{H}_3(v)$. For any part $P \in \mathcal{P}_v$, define its *local domain*
$$\Omega(P) := \begin{cases} M_1(K) \cup M_2^{\mathrm{cand}}(K \cap D_{\mathrm{cand}}(v)) & \text{if } P = K \cap D_{\mathrm{cand}}(v) \in \mathcal{K}_v, \\ M_1(P) \cup M_2^{\mathrm{cand}}(P) & \text{if } P \in \mathcal{H}_1(v) \cup \mathcal{H}_2(v) \cup \mathcal{H}_3(v), \end{cases}$$
where $M_1(A) := \bigcup_{u \in A} M_1(u)$ and $M_2^{\mathrm{cand}}(A) := \bigcup_{u \in A} M_2^{\mathrm{cand}}(u)$. For a subset $X \subseteq P$ that is independent in $G$, call $X$ *locally valid* for $P$ (writing $X \in \mathcal{V}(P)$) if there exists an independent set $S_P \subseteq \Omega(P) \setminus N_1[X]$ that dominates $(P_{\mathrm{all}} \setminus N_1[X]) \cup M_1(X)$, where $P_{\mathrm{all}} := K$ if $P = K \cap D_{\mathrm{cand}}(v) \in \mathcal{K}_v$, and $P_{\mathrm{all}} := P$ otherwise.

### Lemma 5.1 (Exact Product Factorization)
Let $v \in V$ and let $B_Y \subseteq D_{\mathrm{cand}}(v)$ be a non-empty set. Then $B = (\{v\}, B_Y)$ is generating in $G$ if and only if $B_Y \cap P \in \mathcal{V}(P)$ for every $P \in \mathcal{P}_v$.

**Proof.**
First observe that for any two distinct parts $P, P' \in \mathcal{P}_v$, the sets $\Omega(P)$ and $\Omega(P')$ are disjoint and have no edges between them:
- If at least one of $P, P'$ lies in $\mathcal{K}_v$, this holds by Lemma 2.1(2, 3, 5).
- If both $P, P' \in \mathcal{H}_1(v) \cup \mathcal{H}_2(v) \cup \mathcal{H}_3(v)$, let $u \in \Omega(P)$ and $u' \in \Omega(P')$ be equal or adjacent:
  - $u \in M_1(P), u' \in M_1(P')$: $u \neq u'$ by Lemma 2.1(2), and $u u' \notin E$ else $P$ and $P'$ are joined by an edge in $H(v)$.
  - $u \in M_1(P), u' \in M_2^{\mathrm{cand}}(P')$ (adjacent to $z' \in M_1(P')$): $u = u'$ gives an edge between $P$ and $P'$ in $H(v)$; $u u' \in E$ gives a $C_6$ ($v - y - u - u' - z' - y' - v$, noting $u' \notin \{v\} \cup N_1(v) \cup M_1(P')$ and $u' \neq y$ since $u' \in N_2(v) \cup N_3(v)$).
  - $u \in M_2^{\mathrm{cand}}(P)$ (adjacent to $z \in M_1(P)$) and $u' \in M_2^{\mathrm{cand}}(P')$ (adjacent to $z' \in M_1(P')$): $u = u'$ gives a $C_6$ ($v - y - z - u - z' - y' - v$); $u u' \in E$ gives a $C_7$ ($v - y - z - u - u' - z' - y' - v$, noting all $7$ vertices are distinct since $u, u' \notin \{v\} \cup N_1(v) \cup M_1(P) \cup M_1(P')$ — indeed $u \notin M_1(P')$ by the previous bullet!).

Also, for any $P \in \mathcal{P}_v$ and $X \subseteq P$ independent in $G$, $\Omega(P) \setminus N_1[X]$ is disjoint from $\{v\} \cup N_1(v)$ (every vertex of $M_1(P)$ lies in $N_2(v)$ and every vertex of $M_2^{\mathrm{cand}}(P)$ lies in $N_2(v) \cup N_3(v)$). Moreover, no vertex of $\Omega(P)$ is adjacent to any $y \in P'_{\mathrm{all}}$ for $P' \neq P$ (any edge from $M_1(P)$ to $y$ violates Lemma 2.1(2), and any edge from $M_2^{\mathrm{cand}}(P)$ to $y$ puts it in $M_1(y) \subseteq \Omega(P')$, violating disjointness of $\Omega(P)$ and $\Omega(P')$).

- **($\Rightarrow$)** Suppose $B = (\{v\}, B_Y)$ is generating with witness $S \subseteq V \setminus N[\{v\} \cup B_Y]$. For each $P \in \mathcal{P}_v$, set $X_P := B_Y \cap P$ and $S_P := S \cap \Omega(P)$. Clearly $X_P$ is independent and $S_P \subseteq \Omega(P) \setminus N_1[X_P]$ is independent. To see $S_P$ dominates $(P_{\mathrm{all}} \setminus N_1[X_P]) \cup M_1(X_P)$:
  - Any $u \in P_{\mathrm{all}} \setminus N_1[X_P]$ lies in $M_1(\{v\})$ (since $u$ has no neighbor in $B_Y$), so $S$ contains a neighbor $s \in N_1(u) \cap N_2(v) = M_1(u) \subseteq \Omega(P)$, hence $s \in S_P$.
  - Any $z \in M_1(X_P)$ lies in $M_1(B_Y)$, so $S$ contains a neighbor $s \in N_1(z) \cap N_2(\{v\} \cup B_Y) \subseteq M_2^{\mathrm{cand}}(X_P) \subseteq \Omega(P)$, hence $s \in S_P$.
  Thus $X_P \in \mathcal{V}(P)$.

- **($\Leftarrow$)** Suppose $X_P := B_Y \cap P \in \mathcal{V}(P)$ with witness $S_P \subseteq \Omega(P) \setminus N_1[X_P]$ for every $P \in \mathcal{P}_v$. Observe that $B_Y = \bigcup_{P \in \mathcal{P}_v} X_P$ is independent (distinct parts have no edges in $G[N_1(v)]$). Consider the remaining vertices of $N_1(v)$ outside $\bigcup_{P \in \mathcal{P}_v} P_{\mathrm{all}}$:
  - For each $t \in K_1(v) \setminus D_{\mathrm{cand}}(v)$, let $m^*(t) \in M_1(t)$ be given by Lemma 2.2. Set $S_{\mathrm{iso}} := \{m^*(t) : t \in K_1(v) \setminus D_{\mathrm{cand}}(v)\}$. By Lemma 2.2, $S_{\mathrm{iso}}$ is independent (for distinct $t, t'$, $m^*(t)$ has no edge to $M_1(t')$), disjoint from and non-adjacent to $\bigcup_{P \in \mathcal{P}_v} \Omega(P)$ (since each $\Omega(P) \subseteq \bigcup_{y \in P_{\mathrm{all}}} (M_1(y) \cup M_2^{\mathrm{cand}}(y))$), and non-adjacent to $\{v\} \cup B_Y$ (since $B_Y \subseteq D_{\mathrm{cand}}(v)$ and $m^*(t) \in M_1(t)$).
  - For each $K_2$-component $K = \{t, t'\}$ of $G[N_1(v)]$ disjoint from $D_{\mathrm{cand}}(v)$, both $M_1(t)$ and $M_1(t')$ are non-empty (else the empty set dominates it and that vertex would be in $D_{\mathrm{cand}}(v)$). Pick one vertex $m(t) \in M_1(t)$ and one $m(t') \in M_1(t')$, and collect all such pairs into $S_{K_2}$. By Lemma 2.1(3, 5), $S_{K_2}$ is independent, disjoint from and non-adjacent to $S_{\mathrm{iso}} \cup \bigcup_{P \in \mathcal{P}_v} \Omega(P)$, and non-adjacent to $\{v\} \cup B_Y$.
  Set $S := S_{\mathrm{iso}} \cup S_{K_2} \cup \bigcup_{P \in \mathcal{P}_v} S_P$. Then $S$ is an independent set in $N_2(\{v\} \cup B_Y)$ that dominates both $M_1(\{v\}) = N_1(v) \setminus N_1[B_Y]$ and $M_1(B_Y)$. By Proposition 1, $B = (\{v\}, B_Y)$ is generating. $\square$

### Lemma 5.2 (Canonical Valid Selections)
For every $v \in V$ and every $P \in \mathcal{P}_v$:
1. If $P \in \mathcal{K}_v$, then $\{t\} \in \mathcal{V}(P)$ for every $t \in P$.
2. If $P = \{y\} \in \mathcal{H}_1(v)$, then $\{y\} \in \mathcal{V}(P)$.
3. If $P = \{y_1, y_2\} \in \mathcal{H}_2(v)$, then $\{y_1\}, \{y_2\} \in \mathcal{V}(P)$.
4. If $P = Q \in \mathcal{H}_3(v)$:
   - Let $T$ be any MIS of $G[M_1(Q)]$ and set $V_Q := \{u \in Q : N_1(u) \cap T = \emptyset\}$. Then $V_Q \in \mathcal{V}(Q)$.
   - For any $y \in Q$ with witness $S_y \subseteq M_2^{\mathrm{cand}}(y)$, let $T_y$ be any MIS of $G[M_1(Q) \setminus N[S_y \cup \{y\}]]$ and set $V_Q^{(y)} := \{u \in Q : N_1(u) \cap ((S_y \cap M_1(Q)) \cup T_y) = \emptyset\}$. Then $y \in V_Q^{(y)}$ and $V_Q^{(y)} \in \mathcal{V}(Q)$.

**Proof.**
1. For $t \in P \subseteq K \cap D_{\mathrm{cand}}(v)$, the witness $S_t \subseteq M_2^{\mathrm{cand}}(t) \subseteq \Omega(P)$ dominates $M_1(t)$, and $t$ dominates its partner in $K$, so $K \setminus N_1[t] = \emptyset$.
2. For $P = \{y\}$, the witness $S_y \subseteq M_2^{\mathrm{cand}}(y) \subseteq \Omega(P)$ dominates $M_1(y)$, and $P \setminus N_1[y] = \emptyset$.
3. For $P = \{y_1, y_2\}$ with connecting edge $z_1 z_2$, take $S_1' = S_1 \setminus N_1(z_1)$ and $S_2' = S_2 \setminus N_1(z_2)$ from Theorem 3.1. Since $S_1' \subseteq M_2^{\mathrm{cand}}(y_1) \subseteq \Omega(P)$ and $z_2 \in M_1(y_2) \subseteq \Omega(P)$, we have $S_1' \cup \{z_2\} \subseteq \Omega(P) \setminus N_1[y_1]$ by Theorem 3.1(4). By Theorem 3.1(1, 4), $S_1' \cup \{z_2\}$ is independent, avoids $N_1[y_1]$, dominates $y_2$ (via $z_2$), dominates $z_1$ (via $z_2$), and dominates $M_1(y_1) \setminus \{z_1\}$ (via $S_1'$). Hence $\{y_1\} \in \mathcal{V}(P)$, and symmetrically $\{y_2\} \in \mathcal{V}(P)$.
4. For $Q \in \mathcal{H}_3(v)$:
   - In the first construction, $T \subseteq M_1(Q) \subseteq \Omega(Q)$ is independent, avoids $N_1[V_Q]$ (by definition of $V_Q$), dominates $Q \setminus V_Q$ (by definition of $V_Q$), and dominates every $z \in M_1(V_Q)$ (since $z \in M_1(Q) \setminus T$, so maximality of $T$ implies $z \in N_1(T)$). Thus $V_Q \in \mathcal{V}(Q)$.
   - In the second construction, set $S := S_y \cup T_y$. Clearly $S \subseteq \Omega(Q)$ (as $S_y \subseteq M_2^{\mathrm{cand}}(y) \subseteq \Omega(Q)$ and $T_y \subseteq M_1(Q) \subseteq \Omega(Q)$), and $S$ is independent (as $T_y$ avoids $N[S_y]$). Note $y$ has no neighbor in $S_y$ (since $S_y \subseteq N_2(\{v, y\})$) and no neighbor in $T_y$ (since $T_y$ avoids $N[y]$), so $y \in V_Q^{(y)}$. For any $u \in V_Q^{(y)} \setminus \{y\}$, $u$ has no neighbor in $S_y \cap M_1(Q)$ or $T_y$ (by definition of $V_Q^{(y)}$), and no neighbor in $S_y \setminus M_1(Q)$ (since $S_y \setminus M_1(Q) \subseteq N_3(v) \cup \bigcup_{t \notin Q} M_1(t)$ has no edge to $Q$ by Lemma 2.1(2, 3) and the definition of $H(v)$). Thus $S \subseteq \Omega(Q) \setminus N_1[V_Q^{(y)}]$. For domination: every $u \in Q \setminus V_Q^{(y)}$ has a neighbor in $(S_y \cap M_1(Q)) \cup T_y \subseteq S$; every $z \in M_1(y)$ is dominated by $S_y \subseteq S$; and every $z \in M_1(u)$ for $u \in V_Q^{(y)} \setminus \{y\}$ lies in $M_1(Q)$, is not in $N[y]$ (by Lemma 2.1(2) and $C_4$ $v - u - z - y - v$), and is not in $T_y$ (since $u \in V_Q^{(y)}$), so either $z \in N[S_y]$ or $z \in N[T_y]$ by maximality of $T_y$. Hence $V_Q^{(y)} \in \mathcal{V}(Q)$. $\square$

### The Polynomial-Time Algorithm

Given a $\{C_4, C_6, C_7\}$-free simple graph $G = (V, E)$, construct a homogeneous linear system $A w = 0$ (with all entries of $A$ in $\{-1, 0, 1\}$) as follows. For each $v \in V$:

1. Compute $K_1(v), K_2(v)$, the sets $M_1(y)$ ($y \in N_1(v)$), and $D_{\mathrm{cand}}(v)$ together with a witness $S_y \subseteq M_2^{\mathrm{cand}}(y)$ for each $y \in D_{\mathrm{cand}}(v)$ (via Section 1's Ford–Fulkerson routine). If $D_{\mathrm{cand}}(v) = \emptyset$, proceed to the next vertex.
2. Construct the $C_5$-graph $H(v)$ on $K_1(v) \cap D_{\mathrm{cand}}(v)$ and form the partition $\mathcal{P}_v = \mathcal{K}_v \cup \mathcal{H}_1(v) \cup \mathcal{H}_2(v) \cup \mathcal{H}_3(v)$.
3. Add the $C_5$-component equations:
   - For each $\{y_1, y_2\} \in \mathcal{H}_2(v)$, add $w(y_1) - w(y_2) = 0$.
   - For each $Q \in \mathcal{H}_3(v)$ and each $y \in Q$, add $w(y) = 0$.
4. Choose a canonical valid set $V(P) \in \mathcal{V}(P)$ for each $P \in \mathcal{P}_v$ using Lemma 5.2: pick one vertex $t_P \in P$ and set $V(P) := \{t_P\}$ for every $P \in \mathcal{P}_v^{\mathrm{small}}$, and set $V(Q) := V_Q$ for every $Q \in \mathcal{H}_3(v)$. Define
   $$B_{\mathrm{canon}}(v) := \bigcup_{P \in \mathcal{P}_v} V(P).$$
5. For any non-empty $B_Y \subseteq N_1(v)$, write `AddStar(v, B_Y)` for: run Section 1's Ford–Fulkerson test for $B = (\{v\}, B_Y)$, and if generating, append the equation $w(v) - \sum_{y \in B_Y} w(y) = 0$.
   - If $B_{\mathrm{canon}}(v) \neq \emptyset$:
     - Call `AddStar(v, B_canon(v))`.
     - For each $P \in \mathcal{P}_v^{\mathrm{small}}$:
       - If $P = \{t_P, t_P'\} \in \mathcal{K}_v \cup \mathcal{H}_2(v)$ has size $2$, call `AddStar(v, (B_canon(v) \ {t_P}) ∪ {t_P'})`.
       - If $P = \{t_P, t_P'\} \in \mathcal{H}_2(v)$, also call `AddStar(v, B_canon(v) ∪ {t_P'})`.
       - If $B_{\mathrm{canon}}(v) \setminus \{t_P\} \neq \emptyset$, call `AddStar(v, B_canon(v) \ {t_P})`.
       - Otherwise (which occurs only when $\mathcal{P}_v^{\mathrm{small}} = \{P\}$ and $V_Q = \emptyset$ for all $Q \in \mathcal{H}_3(v)$), for every $Q \in \mathcal{H}_3(v)$ and every $y \in Q$, compute $V_Q^{(y)}$ (Lemma 5.2(4)) and call `AddStar(v, V_Q^{(y)})`.
   - If $B_{\mathrm{canon}}(v) = \emptyset$ (which occurs only when $\mathcal{P}_v^{\mathrm{small}} = \emptyset$ and $V_Q = \emptyset$ for all $Q \in \mathcal{H}_3(v)$):
     - For every $Q \in \mathcal{H}_3(v)$ and every $y \in Q$, compute $V_Q^{(y)}$ and call `AddStar(v, V_Q^{(y)})`.
6. Compute an exact rational nullspace basis of $A w = 0$ via fraction-free (Bareiss/Edmonds) Gaussian elimination over $\mathbb{Q}$ and return this basis.

### Theorem 5.3 (Correctness)
The solution space of $A w = 0$ over $\mathbb{R}$ equals $\mathrm{WCW}(G)$.

**Proof.**
Let $\mathcal{E}$ be the solution space of $A w = 0$.

- **Soundness ($\mathrm{WCW}(G) \subseteq \mathcal{E}$):** Every equation added in step 3 holds for all $w \in \mathrm{WCW}(G)$ by Theorem 3.1 (for $\mathcal{H}_2(v)$) and Theorem 4.1 (for $\mathcal{H}_3(v)$). Every equation added in step 5 comes from a verified generating star $B = (\{v\}, B_Y)$ and therefore holds for all $w \in \mathrm{WCW}(G)$ by definition.

- **Completeness ($\mathcal{E} \subseteq \mathrm{WCW}(G)$):** By Theorem 3.2 (`\label{space}`), it suffices to take an arbitrary $w \in \mathcal{E}$, an arbitrary $v \in V$, and an arbitrary generating star $B = (\{v\}, B_Y)$ ($B_Y \neq \emptyset$), and prove $w(v) = w(B_Y)$. Since $B$ is generating, $B_Y \subseteq D_{\mathrm{cand}}(v)$, so $D_{\mathrm{cand}}(v) \neq \emptyset$ and by Lemma 5.1 we have $B_Y \cap P \in \mathcal{V}(P)$ for all $P \in \mathcal{P}_v$.

  By the equations from step 3:
  - For every $Q \in \mathcal{H}_3(v)$, $w(B_Y \cap Q) = 0$.
  - For every $P \in \mathcal{P}_v^{\mathrm{small}}$, write $\alpha_P := w(t_P)$. If $P = \{t_P, t_P'\} \in \mathcal{H}_2(v)$, step 3 gives $w(t_P') = \alpha_P$. If $P = \{t_P, t_P'\} \in \mathcal{K}_v$, then by Lemmas 5.1 and 5.2, both $B_{\mathrm{canon}}(v)$ and $(B_{\mathrm{canon}}(v) \setminus \{t_P\}) \cup \{t_P'\}$ are generating (so both equations were added in step 5), and subtracting them gives $w(t_P') = w(t_P) = \alpha_P$.

  Hence $w$ assigns the constant value $\alpha_P$ to every vertex of $P \in \mathcal{P}_v^{\mathrm{small}}$, so
  $$w(B_Y) = \sum_{P \in \mathcal{P}_v^{\mathrm{small}}} |B_Y \cap P| \cdot \alpha_P.$$

  *Case A: $B_{\mathrm{canon}}(v) = \emptyset$.* Then $\mathcal{P}_v^{\mathrm{small}} = \emptyset$, so $w(B_Y) = 0$. Since $B_Y \neq \emptyset$, pick $Q \in \mathcal{H}_3(v)$ and $y \in B_Y \cap Q$. Since $V_{Q'} = \emptyset \in \mathcal{V}(Q')$ for all $Q' \in \mathcal{H}_3(v) \setminus \{Q\}$ and $V_Q^{(y)} \in \mathcal{V}(Q)$ is non-empty (Lemma 5.2(4)), Lemma 5.1 implies $(\{v\}, V_Q^{(y)})$ is generating. Step 5 therefore added $w(v) = w(V_Q^{(y)}) = 0 = w(B_Y)$.

  *Case B: $B_{\mathrm{canon}}(v) \neq \emptyset$.* By Lemmas 5.1 and 5.2, $B_{\mathrm{canon}}(v)$ is generating, so step 5 added
  $$w(v) = w(B_{\mathrm{canon}}(v)) = \sum_{P \in \mathcal{P}_v^{\mathrm{small}}} \alpha_P.$$
  We claim that for every $P \in \mathcal{P}_v^{\mathrm{small}}$ with $|B_Y \cap P| \neq 1$, we have $\alpha_P = 0$:
  - If $|B_Y \cap P| \ge 2$, then necessarily $P = \{t_P, t_P'\} \in \mathcal{H}_2(v)$ (as $B_Y$ is independent, every $P \in \mathcal{K}_v$ satisfies $|B_Y \cap P| \le 1$, and every $P \in \mathcal{H}_1(v)$ has size $1$), and $B_Y \cap P = P \in \mathcal{V}(P)$. By Lemmas 5.1 and 5.2, $B_{\mathrm{canon}}(v) \cup \{t_P'\}$ is generating, so step 5 added $w(v) = w(B_{\mathrm{canon}}(v)) + w(t_P')$. Subtracting $w(v) = w(B_{\mathrm{canon}}(v))$ gives $\alpha_P = w(t_P') = 0$.
  - If $|B_Y \cap P| = 0$, then $\emptyset = B_Y \cap P \in \mathcal{V}(P)$.
    - If $B_{\mathrm{canon}}(v) \setminus \{t_P\} \neq \emptyset$, then by Lemmas 5.1 and 5.2, $B_{\mathrm{canon}}(v) \setminus \{t_P\}$ is generating, so step 5 added $w(v) = w(B_{\mathrm{canon}}(v)) - w(t_P)$. Subtracting $w(v) = w(B_{\mathrm{canon}}(v))$ gives $\alpha_P = w(t_P) = 0$.
    - If $B_{\mathrm{canon}}(v) \setminus \{t_P\} = \emptyset$, then $\mathcal{P}_v^{\mathrm{small}} = \{P\}$ and $V_Q = \emptyset \in \mathcal{V}(Q)$ for all $Q \in \mathcal{H}_3(v)$. Since $B_Y \neq \emptyset$ and $B_Y \cap P = \emptyset$, there exist $Q \in \mathcal{H}_3(v)$ and $y \in B_Y \cap Q$. By Lemmas 5.1 and 5.2(4), $V_Q^{(y)} \in \mathcal{V}(Q)$ is non-empty, $\emptyset \in \mathcal{V}(P)$, and $V_{Q'} = \emptyset \in \mathcal{V}(Q')$ for all $Q' \in \mathcal{H}_3(v) \setminus \{Q\}$, so $(\{v\}, V_Q^{(y)})$ is generating. Step 5 added $w(v) = w(V_Q^{(y)}) = 0$, whence $\alpha_P = w(B_{\mathrm{canon}}(v)) = w(v) = 0$.

  Therefore, for every $P \in \mathcal{P}_v^{\mathrm{small}}$, either $|B_Y \cap P| = 1$ or $\alpha_P = 0$, so
  $$w(B_Y) = \sum_{P \in \mathcal{P}_v^{\mathrm{small}}} |B_Y \cap P| \cdot \alpha_P = \sum_{P \in \mathcal{P}_v^{\mathrm{small}}} \alpha_P = w(v).$$

This holds for every generating star at every $v \in V$, so $w \in \mathrm{WCW}(G)$. $\square$

### Theorem 5.4 (Polynomial Running Time and Bit-Complexity)
The algorithm runs in polynomial time: constructing $A$ takes $O(|V|^{5/2}(|V|+|E|)) = O(|V|^4)$ time (and $O(|V|^3(|V|+|E|))$ without using Lemma 2.1(7)), $A$ has $r \le |V| + 10|E| = O(|V|^{3/2})$ rows and $|V|$ columns with entries in $\{-1, 0, 1\}$, and exact rational nullspace computation runs in strongly polynomial arithmetic time $O(r |V|^2) = O(|V|^{7/2})$ and polynomial bit-time (all intermediate integers bounded by $|V|^{|V|/2}$ via Hadamard's inequality in Bareiss/Edmonds elimination).

**Proof.**
Fix $v \in V$ with $d_v := |N_1(v)|$.
- Step 1 builds $K_1(v), K_2(v), M_1(y)$ in $O(|V| + |E|)$ time and makes $d_v$ calls to the Ford–Fulkerson witness routine (each $O(|V|(|V|+|E|))$ time).
- Step 2 scans edges between vertices of $N_2(v)$ to build $H(v)$ and computes connected components via BFS in $O(|V| + |E|)$ time.
- Step 3 adds at most $d_v$ equations (since $\sum_{P \in \mathcal{H}_2(v)} 1 + \sum_{Q \in \mathcal{H}_3(v)} |Q| \le d_v$).
- Step 4 runs greedy MIS on subsets of $N_2(v)$ (total $O(|V| + |E|)$ time).
- Step 5 makes at most $1 + 3 d_v$ calls to `AddStar` across the regular loop (at most $3$ per $P \in \mathcal{P}_v^{\mathrm{small}}$, noting $|\mathcal{P}_v^{\mathrm{small}}| \le d_v$, or at most $1$ extra when `rem == ∅` with $\sum_{Q \in \mathcal{H}_3(v)} |Q| \le d_v$ calls to `V_Q^{(y)}` and `AddStar`). Each `V_Q^{(y)}` uses the already computed witness $S_y$ and a greedy MIS in $O(|V|+|E|)$ time, and each `AddStar` takes $O(|V|(|V|+|E|))$ time and adds at most $1$ equation. Thus step 5 makes at most $1 + 4 d_v$ calls (and adds at most $1 + 4 d_v$ rows).

Summing over all $v \in V$, the total number of Ford–Fulkerson calls is at most $|V| + 5 \sum_{v \in V} d_v = |V| + 10|E| = O(|V|^{3/2})$ (by Lemma 2.1(7)), taking $O((|V|+|E|) \cdot |V|(|V|+|E|)) = O(|V|^4)$ time. The matrix $A \in \{-1, 0, 1\}^{r \times |V|}$ has $r \le |V| + 10|E| = O(|V|^{3/2})$ rows.

Finally, because $A$ has integer entries in $\{-1, 0, 1\}$, the solution space over $\mathbb{R}$ is spanned by the exact same basis as the solution space over $\mathbb{Q}$. Fraction-free Gaussian elimination (Bareiss/Edmonds) performs $O(r |V|^2) = O(|V|^{7/2})$ integer operations, and every intermediate entry is a minor of $A$ (up to sign), whose absolute value is bounded by $|V|^{|V|/2}$ by Hadamard's inequality ($O(|V| \log |V|)$ bits). Computing the free-variable basis from the reduced matrix preserves polynomial bit-size (denominators divide the pivot product $\le |V|^{|V|/2}$). Note that isolated vertices ($d_v = 0$) and disconnected graphs require no special handling. $\square$

*(Remark: The algorithm also checks whether the input graph is well-covered in polynomial time by testing whether $\mathbf{1} \in \mathrm{WCW}(G)$, i.e., $A \mathbf{1} = 0$, settling Conjecture `\label{wcc46}` in the $\{C_4, C_6, C_7\}$-free case as an immediate corollary.)*

---

## 6. Independent Verification Summary

The self-contained zero-float script [verify.py](verify.py) implements the actual polynomial-time Ford–Fulkerson algorithm from Section 5 (not brute force on $M_2$) and cross-checks it against exact brute-force $\mathrm{WCW}(G)$ (all maximal independent sets via complement Bron–Kerbosch + exact `fractions.Fraction` RREF), while also programmatically constructing and asserting every explicit MIS witness used in the proofs of Lemma 2.2, Theorem 3.1, and Theorem 4.1.

Executed via `python3 -u targets/levit-tankus-0901.0858-wcw-c467/verify.py` (exit code `0`; external AST inspection confirms `0` float literals, `0` `/` divisions, and `0` `float` references; `verify.py` itself has no inline AST self-audit):
- **Check 1 (`53/53`):** Exact subspace match on all canonical edge cases (`empty_0`, `K1`, `2K1`, `K2`, `K3`, `P3`, `C5`, `C5+leaf(*)`, `2xC5*`, `disconnected_C5_K2_K1`, `C8`, `C9`, `G(P3)*`, `G(P4)`, `G(K13)`, `G(C3)*`, `G(C4)*`, `G(C5)`, `G(C4)+C5_rem_empty`, `G(C4)+K2_rem_empty`, monster non-`Cand` bridges `M1`, `M12`, `M23`, all `16` non-isomorphic leaf patterns on `G(C3)`, and `G(C3)+noncand_K2_in_M2`).
- **Check 2:** Explicit Non-Candidate Isolation $M_2$-$K_2$ obstruction cases (with and without $C_5$-edges to $K_1(v) \setminus D_{\mathrm{cand}}(v)$) exact match.
- **Check 3 (`7564/7564`):** Exhaustive exact match on all `7564` labeled $\{C_4, C_6, C_7\}$-free graphs on $n = 6$.
- **Check 4 (`2000/2000`):** Exact match on $2{,}000$ random $\{C_4, C_6, C_7\}$-free graphs ($n \le 13$, $6$ generation modes including disconnected graphs), plus explicit MIS verification of every proof construction across Checks 1–4 (`c5_edges = 11378`, `mstar = 8175`, `case1 = 1481`, `case2_t0 = 33`, `case2_gg = 42`, `case2_gb = 144`, `case2_bb = 723`).
- **Check 5:** Explicit basis assertions verified on `C5+leaf(0)` ($w(1)=w(4)=w(0)-w(5)$), `C5+leaf(1)` ($1 \notin D_{\mathrm{cand}}(0)$ and $w(1) \neq w(4)$), and `G(C3)+leaf(0)` ($w(1)=w(2)=w(3)=0, w(0)=w(10) \neq 0$).
- **Check 6:** Scalability and 200-random-MIS orthogonality check on larger graphs: `G(C10)+leaf(0)` (`n=32, m=41, eqs=122, dim=1`), `7xC5+leaf+K2` (`n=32, m=39, eqs=74, dim=9`), `rand_n35_c5rich` (`n=35, m=38, eqs=55, dim=14`), and `rand_n40_chords` (`n=40, m=42, eqs=49, dim=17`).
