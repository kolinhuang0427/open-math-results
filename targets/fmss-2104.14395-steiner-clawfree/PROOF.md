# `k-Steiner Tree` on `Line`, `Claw-Free`, and $K_{1,d}$-Free Graphs is Fixed-Parameter Tractable

## 1. Problem Definition and Source Statement

From de Figueiredo, de Melo, Sasaki, and Silva, *"Revising Johnson's table for the 21st century"*, `arXiv:2104.14395v1` (2021) / *Discrete Applied Mathematics* 323 (2022) 184–200, §5 (`05-Conclusion.tex`, L11) and Table 2 (`parameterized_table.tex`, L93, L95):

> "In particular, we highlight that, even though the closely related problem `Connected Dominating Set` is known to be $\mathsf{FPT}$ for `Claw-Free` graphs [Hermelin2019], it is open whether `$\kappa$-Steiner Tree` is also $\mathsf{FPT}$ for `Line` and `Claw-Free` graphs."

**Formal Problem (`k-Steiner Tree`, `02-Parameterized.tex` L180–188 & `04-Steiner.tex` L47–51):**
- **Input:** A finite simple undirected graph $G = (V, E)$ with $n = |V|$ and $m = |E|$, a terminal subset $X \subseteq V$, and a non-negative integer parameter $k \ge 0$ (denoted $\kappa$ in `arXiv:2104.14395v1` / *DAM* 2022).
- **Question:** Does there exist a subset of Steiner vertices $S \subseteq V \setminus X$ with $|S| \le k$ such that the induced subgraph $G[X \cup S]$ is connected?

*(Equivalently, for nonempty $X$, $G$ contains a tree subgraph $\mathcal{T}$ with $X \subseteq V(\mathcal{T})$ and $|V(\mathcal{T}) \setminus X| \le k$, since any connected graph $G[X \cup S]$ has a spanning tree and any tree $\mathcal{T}$ with $X \subseteq V(\mathcal{T})$ makes $G[V(\mathcal{T})]$ connected. By convention the empty graph is trivially connected when $X = \emptyset$.)*

For an integer $d \ge 3$, a graph $G$ is **$K_{1,d}$-free** if it contains no induced subgraph isomorphic to the star $K_{1,d}$ (one center adjacent to $d$ pairwise non-adjacent leaves). A graph is **claw-free** if it is $K_{1,3}$-free. Every line graph $L(H)$ (even of a loopless multigraph $H$) is claw-free: any edge $e_0 = \{u, v\}$ of $H$ has only two endpoints, so among any three edges $e_1, e_2, e_3$ adjacent to $e_0$ in $L(H)$, at least two share an endpoint in $\{u, v\}$ by the pigeonhole principle and are therefore adjacent in $L(H)$.

---

## 2. Main Theorems

**Theorem 1 (`k-Steiner Tree` on `Claw-Free` and `Line` Graphs).**
*`k-Steiner Tree` restricted to `Claw-Free` ($K_{1,3}$-free) graphs — and in particular restricted to `Line` graphs (including line graphs of loopless multigraphs) — is fixed-parameter tractable ($\mathsf{FPT}$), solvable deterministically in time*
$$O\!\left(n(n + m) + 3^{k+1} n + 2^{k+1} n^2\right) \subseteq O^*\!\left(3^k\right),$$
*and constructively outputs a valid Steiner set $S \subseteq V \setminus X$ of size at most $k$ whenever one exists.*

**Theorem 2 (Generalization to $K_{1,d}$-Free Graphs).**
*For every fixed integer $d \ge 3$, `k-Steiner Tree` restricted to $K_{1,d}$-free graphs is fixed-parameter tractable, solvable deterministically in time*
$$O\!\left(n(n + m) + 3^{(d-2)k+1} n + 2^{(d-2)k+1} n^2\right) \subseteq O^*\!\left(3^{(d-2)k}\right),$$
*and constructively outputs a valid Steiner set $S \subseteq V \setminus X$ of size at most $k$ whenever one exists.*

Theorem 1 is the special case $d = 3$ of Theorem 2.

*(Contrast with `Connected Dominating Set` and `Dominating Set`: by Hermelin, Mnich, van Leeuwen, and Woeginger, *ACM Transactions on Algorithms* 15(2), Article 25, pp. 1–90 (2019), and Cygan, Philip, Pilipczuk, Pilipczuk, and Wojtaszczyk, *Theoretical Computer Science* 412(35):4662–4670 (2011), both problems are $\mathsf{FPT}$ on $K_{1,d}$-free graphs for $d \le 3$ and $\mathsf{W}[2]$-hard for all $d \ge 4$. By contrast, Theorem 2 shows `k-Steiner Tree` remains $\mathsf{FPT}$ for every fixed $d \ge 3$. Note also that the high-level component-contraction + Dreyfus–Wagner template mirrors that used by Bhore, Carmi, Kolay, and Zehavi [*SWAT* 2020 / *Algorithmica* 2023, `arXiv:2004.09220`] for unit disk / clique-grid graphs; Lemma 1 supplies the structural bound $c \le (d - 2)k + 1$ for arbitrary $K_{1,d}$-free graphs.)*

*(Remark on exact exponent for `Line` graphs: if $G = L(H)$ is a line graph of a simple graph or loopless multigraph $H$ with $X \neq \emptyset$, then there exists $S \subseteq E(H) \setminus X$ of size at most $k$ with $G[X \cup S]$ connected if and only if the simple graph $H'$ obtained by contracting each connected component of $(V(X), X)$ to a terminal vertex (deduplicating parallel edges and deleting self-loops) has an edge Steiner tree connecting those $c$ terminals using at most $k$ edges. Since $c \le k + 1$, combining linear-time root-graph reconstruction with the fast subset-convolution Steiner tree algorithm of Björklund, Husfeldt, Kaski, and Koivisto [STOC 2007] yields $O^*(2^k)$ time on `Line` graphs. We do not rely on this remark for Theorems 1 and 2, whose proofs below are 100% self-contained.)*

---

## 3. Complete Self-Contained Proof

### Lemma 1 (Terminal-Component Bound in $K_{1,d}$-Free Graphs)

*Let $d \ge 3$, let $G = (V, E)$ be a finite simple $K_{1,d}$-free graph, let $X \subseteq V$ be nonempty, and let $c$ be the number of connected components of $G[X]$. If there exists $S \subseteq V \setminus X$ such that $G[X \cup S]$ is connected, then*
$$c \le (d - 2)|S| + 1.$$
*In particular, if $G$ is claw-free ($d = 3$) and $|S| \le k$, then $c \le k + 1$. Moreover, the bound $c \le (d - 2)k + 1$ is tight for every $d \ge 3$ and every $k \ge 0$.*

**Proof.**
For any subset $S' \subseteq S$, let $f(S')$ denote the number of connected components of the induced subgraph $G[X \cup S']$ that contain at least one vertex of $X$. Since $X \neq \emptyset$ and $G[X \cup S]$ is connected, $f(S) = 1$. Since $G[X \cup \emptyset] = G[X]$, $f(\emptyset) = c$.

We claim that for every nonempty $S' \subseteq S$ and every $s \in S'$,
$$f(S' \setminus \{s\}) \le f(S') + (d - 2).$$
Let $C_0$ be the connected component of $G[X \cup S']$ containing $s$. Every connected component of $G[X \cup S']$ other than $C_0$ is unchanged in $G[X \cup (S' \setminus \{s\})]$, while $C_0$ is replaced by the connected components $D_1, \dots, D_r$ of $C_0 - s$ (where $r \ge 0$).

- If $r = 0$, then $C_0 = \{s\}$. Since $s \in S \subseteq V \setminus X$, $C_0$ does not intersect $X$, so $f(S' \setminus \{s\}) = f(S') \le f(S') + (d - 2)$ (as $d \ge 3$).
- If $r \ge 1$, then because $C_0$ is connected, $s$ has at least one neighbor $u_i \in V(D_i)$ for each $i \in \{1, \dots, r\}$. Since $D_1, \dots, D_r$ are pairwise distinct connected components of $C_0 - s$, no edge in $G[X \cup S']$ — and hence no edge in $G$, as $G[X \cup S']$ is an induced subgraph — connects $u_i$ and $u_j$ for any $i \neq j$. Thus $G[\{s, u_1, \dots, u_r\}] \cong K_{1,r}$ is an induced subgraph of $G$. Because $G$ is $K_{1,d}$-free, we must have $r \le d - 1$. Among $D_1, \dots, D_r$, at most $r$ components intersect $X$. If none intersect $X$, then $f(S' \setminus \{s\}) = f(S') \le f(S') + (d - 2)$; otherwise $C_0$ itself intersects $X$, so removing $s$ replaces $1$ counted component by at most $r$ counted components, giving
  $$f(S' \setminus \{s\}) \le f(S') + (r - 1) \le f(S') + (d - 2).$$

Ordering $S = \{s_1, \dots, s_{|S|}\}$ and summing the inequality along $S' = S, S \setminus \{s_1\}, \dots, \{s_{|S|}\}$ yields
$$c = f(\emptyset) \le f(S) + (d - 2)|S| = 1 + (d - 2)|S|.$$

**Tightness:** For $k = 0$, take a single terminal vertex ($c = 1$). For $k \ge 1$ and $d \ge 3$, start with $k$ disjoint copies of $K_{1,d-1}$ with centers $s_1, \dots, s_k$, and for each $i = 1, \dots, k - 1$ identify one previously unidentified leaf of copy $i$ with a leaf of copy $i + 1$ (valid since each copy has $d - 1 \ge 2$ leaves; keeping all leaf/shared vertices in the terminal set $X$, and letting $S = \{s_1, \dots, s_k\}$). The resulting graph is a tree on $(d - 2)k + 1$ vertices in $X$ and $k$ centers in $S$. Since every vertex has degree at most $d - 1$, the graph is $K_{1,d}$-free; $G[X]$ is an independent set of size $c = (d - 2)k + 1$; and $G[X \cup S]$ is connected with $|S| = k$. $\square$

---

### Lemma 2 (Component-Contraction Reduction)

*Let $G = (V, E)$ be a finite simple graph, let $X \subseteq V$ be nonempty, and let $K_0, \dots, K_{c-1}$ be the connected components of $G[X]$. Define the simple graph $G' = (V', E')$ with $V' = T \sqcup R$, where $T = \{t_0, \dots, t_{c-1}\}$ is a set of $c$ fresh terminal vertices and $R = V \setminus X$, and edge set*
$$E' = E(G[R]) \;\cup\; \bigl\{\{t_i, v\} : i \in \{0, \dots, c - 1\},\; v \in R,\; N_G(v) \cap K_i \neq \emptyset\bigr\}.$$
*Then $G'$ has $n' = c + |R| \le n$ vertices and $m' \le m$ edges, is constructible in $O(n + m)$ time, and for every $S \subseteq R$,*
$$G[X \cup S] \text{ is connected} \iff G'[T \cup S] \text{ is connected}.$$

**Proof.**
Notice $T$ is an independent set in $G'$ because no edge of $G$ joins distinct connected components $K_i, K_j$ of $G[X]$. Each edge $\{t_i, v\}$ corresponds to at least one edge of $G$ between $K_i$ and $v$ (distinct pairs $(i, v)$ correspond to disjoint edge sets in $G$), so $m' \le m$; also $c \le |X|$ implies $n' \le n$. Computing $K_0, \dots, K_{c-1}$ via BFS on $G[X]$, relabeling each vertex $x \in K_i$ as $t_i$, and deduplicating adjacency lists (ignoring self-loops inside $K_i$) constructs $G'$ in $O(n + m)$ time.

Let $S \subseteq R$ and let $\pi : X \cup S \to T \cup S$ be the surjection sending each $x \in K_i$ to $t_i$ and fixing each $v \in S$.
- ($\Rightarrow$) If $G[X \cup S]$ is connected, then for any $a, b \in T \cup S$, pick preimages $x \in \pi^{-1}(a)$ and $y \in \pi^{-1}(b)$ and a path $x = v_0, v_1, \dots, v_q = y$ in $G[X \cup S]$. For each step $\{v_j, v_{j+1}\} \in E(G)$, either $\pi(v_j) = \pi(v_{j+1})$ or $\{\pi(v_j), \pi(v_{j+1})\} \in E'$. Removing consecutive duplicates yields a walk from $a$ to $b$ in $G'[T \cup S]$.
- ($\Leftarrow$) If $G'[T \cup S]$ is connected, then for any $x, y \in X \cup S$, take a path $\pi(x) = w_0, w_1, \dots, w_q = \pi(y)$ in $G'[T \cup S]$. Every vertex $w_j \in S$ lifts to itself; every edge $\{w_j, w_{j+1}\}$ with $w_j = t_i \in T$ and $w_{j+1} = v \in S$ lifts to some edge $\{u, v\} \in E(G)$ with $u \in K_i$ (by definition of $E'$); and no edge joins two vertices of $T$. Connecting the entry and exit vertices inside each visited $K_i$ using a path in the connected subgraph $G[K_i]$ (and connecting $x$ at the start / $y$ at the end within their components if they lie in $X$) yields a walk from $x$ to $y$ in $G[X \cup S]$. $\square$

---

### Lemma 3 (Exact Vertex-Weighted Dreyfus–Wagner Dynamic Program)

*Let $G' = (V', E')$ be a finite simple graph with $n' = |V'|$, $m' = |E'|$, and vertex set partitioned as $V' = T \sqcup R$ with $T = \{t_0, \dots, t_{c-1}\}$ and $c \ge 2$. Assign vertex weights $w(t_i) = 0$ for $t_i \in T$ and $w(v) = 1$ for $v \in R$, and for any $U \subseteq V'$ write $w(U) = \sum_{u \in U} w(u)$.*

*For every $u, v \in V'$, let $\mathrm{dist}_V(u, v) \in \mathbb{Z}_{\ge 0} \cup \{+\infty\}$ be the minimum of $w(V(P))$ over all $u$-$v$ paths $P$ in $G'$ (with $\mathrm{dist}_V(v, v) = w(v)$, and $+\infty$ if $u$ and $v$ lie in different components of $G'$). For every nonempty subset $M \subseteq \{0, \dots, c - 1\}$ and every $v \in V'$, define*
$$\mathrm{OPT}(M, v) := \min\bigl\{ w(V(H)) : H \text{ is a connected subgraph of } G' \text{ with } \{t_i : i \in M\} \cup \{v\} \subseteq V(H) \bigr\}$$
*(taking $\min \emptyset = +\infty$).*

*Define tables $B[M, v]$ and $D[M, v]$ in increasing order of $|M| = 1, 2, \dots, c$ by:*
1. *If $|M| = 1$, say $M = \{i\}$:*
   $$D[\{i\}, v] := \mathrm{dist}_V(t_i, v).$$
2. *If $|M| \ge 2$:*
   $$B[M, v] := \min_{\substack{\emptyset \neq M' \subsetneq M \\ \min(M) \in M'}} \bigl( D[M', v] + D[M \setminus M', v] - w(v) \bigr),$$
   $$D[M, v] := \min_{u \in V'} \bigl( B[M, u] + \mathrm{dist}_V(u, v) - w(u) \bigr),$$
   *using the convention $+\infty + a - b = +\infty$ whenever a term is $+\infty$.*

*Then $D[M, v] = \mathrm{OPT}(M, v)$ for all nonempty $M \subseteq \{0, \dots, c - 1\}$ and all $v \in V'$. In particular, there exists $S \subseteq R$ with $|S| \le k$ and $G'[T \cup S]$ connected if and only if $D[\{0, \dots, c - 1\}, t_0] \le k$. Moreover, all tables are computed in $O(n'(n' + m') + 3^c n' + 2^c (n')^2)$ deterministic time (in the standard word-RAM model; under $O(\log n)$-bit words the extra $\mathrm{poly}(c)$ bitmask overhead stays within $O^*(3^c)$).*

**Proof.**
Notice first that for any connected subgraph $H$ of $G'$ containing $T$, the set $S = V(H) \cap R$ has size $|S| = w(V(H))$ and satisfies $T \cup S = V(H)$, so $G'[T \cup S]$ contains $H$ as a spanning subgraph and is therefore connected. Conversely, for any $S \subseteq R$ with $G'[T \cup S]$ connected, $H = G'[T \cup S]$ is a connected subgraph containing $T = \{t_0, \dots, t_{c-1}\} \cup \{t_0\}$ with $w(V(H)) = |S|$. Hence the minimum $|S|$ equals $\mathrm{OPT}(\{0, \dots, c - 1\}, t_0)$.

We prove $D[M, v] = \mathrm{OPT}(M, v)$ by induction on $|M| \ge 1$.

**Base case ($|M| = 1$, $M = \{i\}$):**
A $t_i$-$v$ path is a connected subgraph containing $\{t_i, v\}$, and conversely every connected subgraph containing $\{t_i, v\}$ contains a simple $t_i$-$v$ path; since $w \ge 0$, taking a subgraph cannot increase weight. Thus $\mathrm{OPT}(\{i\}, v) = \mathrm{dist}_V(t_i, v) = D[\{i\}, v]$.

**Inductive step ($|M| \ge 2$):** Assume $D[M', v] = \mathrm{OPT}(M', v)$ for all nonempty $M' \subsetneq M$ and all $v \in V'$. (Note that the restriction $\min(M) \in M'$ in $B[M, v]$ does not change the minimum because the expression $D[M', v] + D[M \setminus M', v] - w(v)$ is symmetric under swapping $M'$ and $M \setminus M'$.)

- **Soundness ($\mathrm{OPT}(M, v) \le D[M, v]$):**
  First, for any $u \in V'$ and any proper nonempty $M' \subsetneq M$ with $D[M', u], D[M \setminus M', u] < +\infty$, let $H_1$ and $H_2$ be connected subgraphs achieving $\mathrm{OPT}(M', u)$ and $\mathrm{OPT}(M \setminus M', u)$ respectively. Since $u \in V(H_1) \cap V(H_2)$, the union $H_1 \cup H_2$ is connected and contains $\{t_i : i \in M\} \cup \{u\}$, and since $w \ge 0$,
  $$w(V(H_1 \cup H_2)) = w(V(H_1)) + w(V(H_2)) - w(V(H_1) \cap V(H_2)) \le D[M', u] + D[M \setminus M', u] - w(u).$$
  Thus $\mathrm{OPT}(M, u) \le B[M, u]$. Second, for any $u \in V'$ with $B[M, u], \mathrm{dist}_V(u, v) < +\infty$, let $H_u$ be a connected subgraph achieving $\mathrm{OPT}(M, u)$ and $P$ be a $u$-$v$ path achieving $\mathrm{dist}_V(u, v)$. Since $u \in V(H_u) \cap V(P)$, $H_u \cup P$ is connected and contains $\{t_i : i \in M\} \cup \{v\}$, with
  $$w(V(H_u \cup P)) = w(V(H_u)) + w(V(P)) - w(V(H_u) \cap V(P)) \le B[M, u] + \mathrm{dist}_V(u, v) - w(u).$$
  Minimizing over $u \in V'$ gives $\mathrm{OPT}(M, v) \le D[M, v]$.

- **Completeness ($D[M, v] \le \mathrm{OPT}(M, v)$):**
  If $\mathrm{OPT}(M, v) = +\infty$ this holds trivially. Otherwise, let $T^*$ be a tree subgraph of $G'$ containing $M_T \cup \{v\}$ (where $M_T := \{t_i : i \in M\}$) that minimizes $w(V(T^*))$ (obtained by taking a spanning tree of an optimal connected subgraph and repeatedly deleting any leaf outside $M_T \cup \{v\}$, which preserves connectivity, containment of $M_T \cup \{v\}$, and cannot increase weight since $w \ge 0$). Thus $w(V(T^*)) = \mathrm{OPT}(M, v)$, and every leaf of $T^*$ lies in $M_T \cup \{v\}$.

  We first establish the following splitting claim: *for any tree subgraph $T_0 \subseteq G'$ containing $M_T \cup \{u\}$ (with $|M| \ge 2$) such that every leaf of $T_0$ other than possibly $u$ lies in $M_T$, and either $u \in M_T$ or $\deg_{T_0}(u) \ge 2$, we have $B[M, u] \le w(V(T_0))$.*
  - If $u = t_j \in M_T$: set $M' := \{j\}$. Since $|M| \ge 2$, both $M'$ and $M \setminus M'$ are nonempty proper subsets of $M$. The singleton $(\{u\}, \emptyset)$ witnesses $\mathrm{OPT}(\{j\}, u) = w(u) = 0$, and $T_0$ witnesses $\mathrm{OPT}(M \setminus \{j\}, u) \le w(V(T_0))$. By IH and symmetry,
    $$B[M, u] \le D[\{j\}, u] + D[M \setminus \{j\}, u] - w(u) \le 0 + w(V(T_0)) - 0 = w(V(T_0)).$$
  - If $u \notin M_T$ and $\deg_{T_0}(u) \ge 2$: then $T_0 - u$ has at least two connected components. Let $C_1$ be one connected component of $T_0 - u$, and let $C_2$ be the union of all remaining components of $T_0 - u$. Every connected component of $T_0 - u$ is a nonempty tree with a unique neighbor of $u$, so it contains at least one vertex of degree $1$ in $T_0$ distinct from $u$, which by hypothesis lies in $M_T$. Therefore $M' := \{i \in M : t_i \in V(C_1)\}$ and $M \setminus M' = \{i \in M : t_i \in V(C_2)\}$ are both nonempty proper subsets of $M$. The subtrees $T_1 := T_0[V(C_1) \cup \{u\}]$ and $T_2 := T_0[V(C_2) \cup \{u\}]$ are connected, contain $\{t_i : i \in M'\} \cup \{u\}$ and $\{t_i : i \in M \setminus M'\} \cup \{u\}$ respectively, and satisfy $V(T_1) \cup V(T_2) = V(T_0)$ and $V(T_1) \cap V(T_2) = \{u\}$. Therefore $w(V(T_1)) + w(V(T_2)) - w(u) = w(V(T_0))$, and by IH and symmetry,
    $$B[M, u] \le D[M', u] + D[M \setminus M', u] - w(u) \le w(V(T_1)) + w(V(T_2)) - w(u) = w(V(T_0)).$$

  Now consider the position of $v$ in $T^*$ (note $|V(T^*)| \ge |M_T| \ge 2$ and $T^*$ is connected, so $\deg_{T^*}(v) \ge 1$):
  - **Case 1 ($v \in M_T$ or $\deg_{T^*}(v) \ge 2$):** Apply the splitting claim to $(T_0, u) = (T^*, v)$ (every leaf of $T^*$ other than possibly $v$ lies in $M_T$). This gives $B[M, v] \le w(V(T^*))$. Taking $u = v$ in the definition of $D[M, v]$ yields
    $$D[M, v] \le B[M, v] + \mathrm{dist}_V(v, v) - w(v) = B[M, v] \le w(V(T^*)) = \mathrm{OPT}(M, v).$$
  - **Case 2 ($v \notin M_T$ and $\deg_{T^*}(v) = 1$):** Follow the unique maximal path $P = (v = p_0, p_1, \dots, p_q = u)$ in $T^*$ ($q \ge 1$) such that for all $1 \le j < q$, $p_j \notin M_T$ and $\deg_{T^*}(p_j) = 2$, and such that either $u \in M_T$ or $\deg_{T^*}(u) \ge 3$. (Such a vertex $u$ must exist before reaching any leaf other than $v$: if a leaf $p_q$ is reached first, then $p_q \in M_T$ because every leaf of $T^*$ lies in $M_T \cup \{v\}$ and $p_q \neq v$.)
    Let $T_0 := T^* - \{p_0, \dots, p_{q-1}\}$. Because $\{p_0, \dots, p_{q-1}\}$ is disjoint from $M_T$ and forms a pendant path attached to $T_0$ solely at $u$, $T_0$ is a connected tree containing $M_T \cup \{u\}$, every leaf of $T_0$ lies in $M_T$, and either $u \in M_T$ or $\deg_{T_0}(u) = \deg_{T^*}(u) - 1 \ge 2$.
    Applying the claim to $(T_0, u)$ yields $B[M, u] \le w(V(T_0))$. Also $P$ is a $u$-$v$ path in $G'$, so $\mathrm{dist}_V(u, v) \le w(V(P))$. Since $V(T_0) \cup V(P) = V(T^*)$ and $V(T_0) \cap V(P) = \{u\}$,
    $$D[M, v] \le B[M, u] + \mathrm{dist}_V(u, v) - w(u) \le w(V(T_0)) + w(V(P)) - w(u) = w(V(T^*)) = \mathrm{OPT}(M, v).$$

**Backtracking and running time:**
Storing the minimizing argument ($M'$ for $B[M, v]$, predecessor $u$ for $D[M, v]$, and BFS parent pointers for $\mathrm{dist}_V(u, v)$) reconstructs a connected subgraph $H$ achieving $w(V(H)) = D[\{0, \dots, c - 1\}, t_0]$ — and hence $S = V(H) \cap R$ of size $w(V(H))$ — in polynomial time (note: in the backtracking tree, the union of all chosen subgraphs and paths is connected and covers $T$ with total weight at most $D[\{0, \dots, c - 1\}, t_0]$ by the exact same subadditivity inequality as in the soundness proof!).
- Since all vertex weights lie in $\{0, 1\}$, `0-1` BFS from each $u \in V'$ computes the entire $\mathrm{dist}_V$ matrix in $O(n'(n' + m'))$ time.
- Initializing $D[\{i\}, v]$ takes $O(c n')$ time.
- Across all subsets $M \subseteq \{0, \dots, c - 1\}$ with $|M| \ge 2$, the number of pairs $(M, M')$ with $\emptyset \neq M' \subsetneq M$ is $\sum_{s=2}^{c} \binom{c}{s}(2^s - 2) < 3^c$, so computing all $B[M, v]$ takes $O(3^c n')$ time. (Restricting to $\min(M) \in M'$ halves the constant factor.)
- Computing all $D[M, v]$ takes $O(2^c (n')^2)$ time.
Total time: $O(n'(n' + m') + 3^c n' + 2^c (n')^2)$. $\square$

---

### Proof of Theorems 1 and 2

Given an instance $(G, X, k)$ of `k-Steiner Tree` where $G$ is $K_{1,d}$-free ($d \ge 3$ fixed; $d = 3$ for `Claw-Free` and `Line` graphs):
1. If $|X| \le 1$, return `YES` (with $S = \emptyset$).
2. Compute the connected components $K_0, \dots, K_{c-1}$ of $G[X]$ in $O(n + m)$ time.
3. If $c = 1$, return `YES` (with $S = \emptyset$).
4. If $c > (d - 2)k + 1$, return `NO` (correct by Lemma 1).
5. Otherwise $2 \le c \le (d - 2)k + 1$. Construct the contracted graph $G' = (T \sqcup R, E')$ in $O(n + m)$ time (Lemma 2), run the vertex-weighted Dreyfus–Wagner DP (Lemma 3), and return `YES` (with the reconstructed Steiner set $S \subseteq R$) if and only if $D[\{0, \dots, c - 1\}, t_0] \le k$.

Correctness follows immediately from Lemmas 1, 2, and 3. Since $n' \le n$, $m' \le m$, and $c \le (d - 2)k + 1$, the total deterministic running time is
$$O\!\left(n(n + m) + 3^{(d-2)k + 1} n + 2^{(d-2)k + 1} n^2\right) \subseteq O^*\!\left(3^{(d-2)k}\right),$$
which for $d = 3$ (`Claw-Free` and `Line` graphs) is $O(n(n + m) + 3^{k+1} n + 2^{k+1} n^2) \subseteq O^*(3^k)$. $\square$

---

## 4. Verification and Scope Notes

- **Verification:** `verify.py` (pure Python stdlib, `0 float`, `0 ast.Div`, run with `.venv/bin/python -B -W error -u`) verifies:
  1. Lemma 1 tightness gadgets for all $d \in \{3, 4, 5, 6\}$ and $k \in \{0, 1, 2, 3\}$ (exact $K_{1,d}$-freeness, exact $c = (d-2)k+1$, exact minimum Steiner set size $k$ by brute force).
  2. Exact equality of the Lemma 1–3 algorithm (including reconstructed Steiner set $S$ verified connected in $G[X \cup S]$ with $|S| \le k$!) against exhaustive $2^{|R|}$ brute-force search across:
     - handcrafted edge cases ($|X|=0,1$, $c=1$, disconnected graphs, $k=0$, optimal tree routing through a weight-$0$ terminal $t_j \notin M$ of degree $2$ in $T^*$ — directly stress-testing Case 2 of Lemma 3!, Case 1 degree-$\ge 2$ branching, $v \in M_T$),
     - random line graphs of simple graphs and loopless multigraphs,
     - random claw-free graphs (including non-line claw-free graphs such as complements of triangle-free graphs / inflation graphs),
     - random $K_{1,4}$-free graphs (testing $d = 4$, including instances with $c = 2k + 1$).
  3. Direct root-graph equivalence on line graphs (contracting components of $H[X]$ to terminal vertices in $H'$ matches exact edge-Steiner tree).
- **Explicit exclusions / open follow-ups:** Does not claim a polynomial kernel for `k-Steiner Tree` on `Line` or `Claw-Free` graphs, nor resolve the remaining Table 2 `XP` entries (`K_{3,3}-Free*`, `Thickness-k`, `Undirected Path`), `Circle` graphs `[pc{OG}]`, or `Chromatic Index`.
