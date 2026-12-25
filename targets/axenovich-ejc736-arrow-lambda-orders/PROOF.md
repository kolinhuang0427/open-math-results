# Exact Determination of $\{n : |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$

We completely settle the open problem from **Section 6 (p. 22)** of Maria Axenovich and Ryan Martin, *"Avoiding rainbow induced subgraphs in vertex-colorings"*, *The Electronic Journal of Combinatorics* **15** (2008), `#R12`, pp. 1–23 (`doi:10.37236/736`):

> **Main Theorem.** Let $\Lambda = P_3 + K_1$ be the $4$-vertex graph consisting of a $3$-vertex path together with an isolated vertex, and let $\overline{\Lambda}$ be its complement. Then
> $$\bigl\{\, n \in \mathbb{N} : \exists\, G \text{ with } |V(G)| = n \text{ and } G \longrightarrow \Lambda \,\bigr\} \;=\; \bigl\{\, n \in \mathbb{N} : \exists\, G \text{ with } |V(G)| = n \text{ and } G \longrightarrow \overline{\Lambda} \,\bigr\} \;=\; \{4, 5\} \cup \{n \in \mathbb{Z} : n \ge 7\}.$$

Every step of the proof below — including the $n = 6$ non-existence proof omitted by Axenovich and Martin and the proof that Axenovich's graphs $G(m)$ arrow $\Lambda$ — is presented in completely self-contained form.

---

## 1. Definitions, Notation, and Preliminaries

All graphs considered are finite and simple (undirected, without loops or multiple edges). For a graph $G = (V, E)$:

- We write $u \sim v$ if $uv \in E(G)$ and $u \not\sim v$ otherwise.
- For $v \in V(G)$, the open neighborhood is $N_G(v) := \{u \in V(G) : uv \in E(G)\}$, the closed neighborhood is $N_G[v] := N_G(v) \cup \{v\}$, and the non-neighborhood is $M_G(v) := V(G) \setminus N_G[v]$.
- $H_1 + H_2$ denotes the vertex-disjoint union of $H_1$ and $H_2$; $P_k, C_k, K_k, E_k$ denote the path, cycle, complete graph, and empty graph on $k$ vertices; $K_{a,b}$ denotes the complete bipartite graph with part sizes $a$ and $b$.
- $\Lambda := P_3 + K_1$ is the $4$-vertex graph with $2$ adjacent edges (degree sequence $2, 1, 1, 0$). Its complement $\overline{\Lambda}$ is the paw graph ($K_3$ plus a pendant edge, degree sequence $3, 2, 2, 1$).
- A **$k$-coloring** of $G$ is a **surjective** map $c : V(G) \to \{1, \dots, k\}$ (i.e., all $k$ color classes $c^{-1}(1), \dots, c^{-1}(k)$ are nonempty; adjacent vertices may receive the same color).
- A subset $S \subseteq V(G)$ of size $k$ is **rainbow** under $c$ if $c|_S$ is injective (a transversal of the $k$ color classes).
- We write $G \longrightarrow H$ (for $|V(H)| = k$) if $|V(G)| \ge k$ and every surjective $k$-coloring of $G$ admits a rainbow subset $S \subseteq V(G)$ whose induced subgraph $G[S]$ is isomorphic to $H$.
- **Complementation invariance:** Under any surjective $k$-coloring $c$ of $V(G)$, a rainbow $k$-subset $S$ induces $H$ in $G$ if and only if it induces $\overline{H}$ in $\overline{G}$. Hence
  $$G \longrightarrow H \iff \overline{G} \longrightarrow \overline{H}.$$
- **Triangle-freeness (special case of the Deck Lemma):** If $G$ contains a triangle $\{x, y, z\}$ and $|V(G)| \ge 4$, then $G \not\longrightarrow \Lambda$: color $x \mapsto 1$, $y \mapsto 2$, $z \mapsto 3$, and every vertex in $V(G) \setminus \{x, y, z\}$ with color $4$. Every rainbow $4$-subset contains $\{x, y, z\}$, hence induces a triangle, whereas $\Lambda = P_3 + K_1$ is triangle-free.

**Axenovich's family $G(m)$ ($m \ge 1$).** Following Axenovich (2006, *E-JC* 13 `#R36`, Def. 5) and Axenovich–Martin (2008, *E-JC* 15 `#R12`, p. 3), for each integer $m \ge 1$ define $G(m) = (V, E)$ on $7m$ vertices by
$$V := \{v(i, j) : i \in \mathbb{Z}_7,\; j \in \{1, \dots, m\}\},$$
with two vertices $v(i_1, j_1) \neq v(i_2, j_2)$ adjacent if and only if
1. $i_2 - i_1 \in \{1, -1\} \pmod 7$ and $j_1 \neq j_2$, or
2. $i_2 - i_1 \in \{3, -3\} \pmod 7$ and $j_1 = j_2$.

We call $V_i := \{v(i, j) : 1 \le j \le m\}$ ($i \in \mathbb{Z}_7$) the $i$-th **part** and $L_j := \{v(i, j) : i \in \mathbb{Z}_7\}$ ($1 \le j \le m$) the $j$-th **layer**. Each part $V_i$ is an independent set of size $m$, each layer $L_j$ induces a $7$-cycle $v(0, j) - v(3, j) - v(6, j) - v(2, j) - v(5, j) - v(1, j) - v(4, j) - v(0, j)$, and every vertex has degree $2(m - 1) + 2 = 2m$.

---

## 2. Small Orders $n \le 6$

- **$n \le 3$:** No surjective $4$-coloring of a graph on fewer than $4$ vertices exists, so $n \notin \{n : \exists\, G,\; |V(G)| = n,\; G \longrightarrow \Lambda\}$.
- **$n = 4$:** Trivially $\Lambda \longrightarrow \Lambda$, since the sole rainbow $4$-subset of $V(\Lambda)$ is $V(\Lambda)$ itself.
- **$n = 5$:** $C_4 + K_1 \longrightarrow \Lambda$. Let $V(C_4 + K_1) = \{u_0, u_1, u_2, u_3, w\}$ with $4$-cycle $u_0 u_1 u_2 u_3$ and isolated vertex $w$. In any surjective $4$-coloring $c$, exactly one color class has size $2$ and the remaining three have size $1$. The size-$2$ color class contains at least one cycle vertex $u_r$; then $V \setminus \{u_r\}$ is rainbow and induces $(C_4 - u_r) + K_1 \cong P_3 + K_1 = \Lambda$.

We now supply a complete, self-contained proof for $n = 6$.

### Theorem 1 (No graph of order $6$ arrows $\Lambda$)
*For every graph $G$ on $6$ vertices, $G \not\longrightarrow \Lambda$.*

**Proof.** Let $G$ be a graph with $|V(G)| = 6$. We consider three exhaustive cases.

**Case 1: $G$ contains a triangle.** By the triangle-freeness observation in Section 1, $G \not\longrightarrow \Lambda$.

**Case 2: $G$ is triangle-free and non-bipartite.** Since $G$ is non-bipartite and has no $3$-cycle on $6$ vertices, $G$ contains an induced $5$-cycle $C_5 = (v_0, v_1, v_2, v_3, v_4)$ (indices mod $5$) together with a sixth vertex $x$. Because $G$ is triangle-free, $N_G(x) \cap \{v_0, \dots, v_4\}$ contains no adjacent pair on $C_5$, so it is an independent set of $C_5$ of size $0, 1,$ or $2$. Up to a dihedral automorphism of $C_5$, one of three possibilities holds:
- $N_G(x) = \emptyset$,
- $N_G(x) = \{v_1\}$, or
- $N_G(x) = \{v_0, v_2\}$.

Define a single surjective $4$-coloring $c : V(G) \to \{1, 2, 3, 4\}$ by
$$c(v_0) = 1, \qquad c(v_1) = c(x) = 2, \qquad c(v_2) = 3, \qquad c(v_3) = c(v_4) = 4.$$
There are exactly $2 \times 2 = 4$ rainbow $4$-subsets:
1. $\{v_0, v_1, v_2, v_3\}$ induces the path $v_0 - v_1 - v_2 - v_3 \cong P_4$.
2. $\{v_0, v_1, v_2, v_4\}$ induces the path $v_4 - v_0 - v_1 - v_2 \cong P_4$.
3. $\{v_0, x, v_2, v_3\}$: if $N_G(x) \in \{\emptyset, \{v_1\}\}$, the only edge is $v_2 v_3$ (inducing $K_2 + 2K_1$); if $N_G(x) = \{v_0, v_2\}$, the edges are $v_0 x, x v_2, v_2 v_3$ (inducing $P_4$).
4. $\{v_0, x, v_2, v_4\}$: if $N_G(x) \in \{\emptyset, \{v_1\}\}$, the only edge is $v_0 v_4$ (inducing $K_2 + 2K_1$); if $N_G(x) = \{v_0, v_2\}$, the edges are $v_4 v_0, v_0 x, x v_2$ (inducing $P_4$).

In all three subcases, no rainbow $4$-subset induces $\Lambda$, so $G \not\longrightarrow \Lambda$.

**Case 3: $G$ is bipartite.** Fix a bipartition $V(G) = A \cup B$ with $A \cap B = \emptyset$.

- **Subcase 3a:** $G$ is complete bipartite (all edges between $A$ and $B$ are present). Then every induced $P_3$ uses vertices from both $A$ and $B$, so every fourth vertex is adjacent to at least one vertex of that $P_3$. Thus $G$ contains no induced $\Lambda$ at all, and any surjective $4$-coloring avoids rainbow $\Lambda$.

- **Subcase 3b:** There exists a non-edge $xy$ with $x \in A$, $y \in B$ such that both sets
  $$C_1 := N_G(x) \cup \bigl(A \setminus (N_G(y) \cup \{x\})\bigr), \qquad C_2 := N_G(y) \cup \bigl(B \setminus (N_G(x) \cup \{y\})\bigr)$$
  are nonempty. Note that $N_G(x) \subseteq B \setminus \{y\}$ and $N_G(y) \subseteq A \setminus \{x\}$, so $C_1, C_2, C_3 := \{x\}, C_4 := \{y\}$ form a partition of $V(G)$ into four nonempty color classes. Let $c$ assign color $i$ to $C_i$ ($i = 1, 2, 3, 4$). Any rainbow $4$-subset has the form $S = \{x, y, u, v\}$ with $u \in C_1$ and $v \in C_2$. Check the four placements of $(u, v)$:
  1. $u \in N_G(x) \subseteq B$ and $v \in N_G(y) \subseteq A$: we have $x \sim u$, $y \sim v$, and $x \not\sim y, v$, $y \not\sim u$; thus $G[S]$ is $P_4$ (if $u \sim v$) or $2K_2$ (if $u \not\sim v$).
  2. $u \in N_G(x) \subseteq B$ and $v \in B \setminus (N_G(x) \cup \{y\})$: the three vertices $u, v, y \in B$ form an independent set, $x \sim u$, and $x \not\sim v, y$; thus $G[S] \cong K_2 + 2K_1$.
  3. $u \in A \setminus (N_G(y) \cup \{x\})$ and $v \in N_G(y) \subseteq A$: symmetrically $G[S] \cong K_2 + 2K_1$.
  4. $u \in A \setminus (N_G(y) \cup \{x\})$ and $v \in B \setminus (N_G(x) \cup \{y\})$: both $x$ and $y$ are isolated in $G[S]$, so $G[S]$ is $K_2 + 2K_1$ (if $u \sim v$) or $E_4$ (if $u \not\sim v$).

  Hence no rainbow $4$-subset induces $\Lambda$, so $G \not\longrightarrow \Lambda$.

- **Subcase 3c:** $G$ is not complete bipartite, yet for every non-edge $xy$ ($x \in A, y \in B$), either $C_1 = \emptyset$ or $C_2 = \emptyset$. Observe that $C_1 = \emptyset$ holds iff $N_G(x) = \emptyset$ and $A \setminus \{x\} \subseteq N_G(y)$, while $C_2 = \emptyset$ holds iff $N_G(y) = \emptyset$ and $B \setminus \{y\} \subseteq N_G(x)$. In particular, every non-edge between $A$ and $B$ has at least one isolated endpoint. Removing all $t \ge 1$ isolated vertices of $G$ therefore leaves a complete bipartite graph $K_{a, b}$ with $a + b + t = 6$, $0 \le a \le b$, and $t \ge 1$, i.e., $G \cong K_{a, b} + t K_1$. We exhibit a rainbow-$\Lambda$-free surjective $4$-coloring in every case:
  - If $a = 0$ or $b \le 1$, then $G$ has no induced $P_3$ at all, so any surjective $4$-coloring works.
  - If $a \ge 1$ and $b \ge 3$ (covering $(a,b,t) \in \{(1,3,2),(1,4,1),(2,3,1)\}$): color the $b \ge 3$ vertices of the larger part $B'$ of $K_{a,b}$ surjectively with colors $\{2, 3, 4\}$, and color the remaining $a + t$ vertices (the smaller part $A'$ together with all $t$ isolated vertices) with color $1$. Every rainbow $4$-subset selects three vertices of $B'$ plus one vertex of color $1$, inducing either $K_{1,3}$ (if that vertex is in $A'$) or $E_4$ (if it is isolated).
  - If $(a, b, t) = (1, 2, 3)$ ($G \cong P_3 + 3K_1$): color all three vertices of $P_3$ with color $1$, and the three isolated vertices with colors $2, 3, 4$. Every rainbow $4$-subset contains at most one vertex of $P_3$, hence induces $E_4$.
  - If $(a, b, t) = (2, 2, 2)$ ($G \cong C_4 + 2K_1$): color one bipartition side of $C_4$ with color $1$, the other side with color $2$, and the two isolated vertices with colors $3$ and $4$. Every rainbow $4$-subset picks one vertex from each side of $C_4$ plus both isolated vertices, inducing $K_2 + 2K_1$.

This exhausts all graphs of order $6$ and completes the proof of Theorem 1. $\square$

*(Remark on Subcase 3c: The degeneracy condition $C_1 = \emptyset$ or $C_2 = \emptyset$ explains why $C_4 + K_1$ at $n = 5$ arrows $\Lambda$ despite being bipartite — clarifying a subtle omission in the bipartite remark on p. 11 of Axenovich 2006.)*

---

## 3. The Twin-Doubling Theorem

Given a graph $G = (V, E)$ and a weight function $\mathbf{s} : V(G) \to \{1, 2\}$, the **$\{1, 2\}$-blow-up** $G(\mathbf{s})$ is obtained by replacing each vertex $v \in V(G)$ with an independent set $I_v$ of size $s_v \in \{1, 2\}$, and joining every vertex of $I_u$ to every vertex of $I_v$ whenever $uv \in E(G)$ (with no edges between $I_u$ and $I_v$ when $u = v$ or $uv \notin E(G)$). Note that $|V(G(\mathbf{s}))| = \sum_{v \in V(G)} s_v \in [|V(G)|, 2|V(G)|]$.

### Theorem 2 (Twin-Doubling Theorem for $\Lambda$)
*Let $G$ be a graph on $n_0 \ge 4$ vertices satisfying:*
- **(H0)** *$G \longrightarrow \Lambda$;*
- **(H1)** *for every $v \in V(G)$, both $N_G(v)$ and $M_G(v) = V(G) \setminus N_G[v]$ are nonempty, and the bipartite non-adjacency graph $B_G(v)$ with bipartition $(N_G(v), M_G(v))$ and edge set $\{uw : u \in N_G(v),\; w \in M_G(v),\; uw \notin E(G)\}$ is connected;*
- **(H2)** *for every edge $uv \in E(G)$, $N_G[u] \cup N_G[v] \neq V(G)$ (no dominating edge);*
- **(H3)** *for every distinct non-adjacent pair $u, v \in V(G)$, $N_G(u) \not\subseteq N_G(v)$ (no nested neighborhoods among non-adjacent vertices).*

*Then for every $\mathbf{s} : V(G) \to \{1, 2\}$, the $\{1, 2\}$-blow-up satisfies $G(\mathbf{s}) \longrightarrow \Lambda$.*

**Proof.** Fix $\mathbf{s} : V(G) \to \{1, 2\}$ and let $c : V(G(\mathbf{s})) \to \{1, 2, 3, 4\}$ be any surjective $4$-coloring of $G(\mathbf{s})$. Form the auxiliary bipartite graph $\mathcal{B}$ between the color set $L := \{1, 2, 3, 4\}$ and the vertex set $R := V(G)$, where color $a \in L$ is adjacent to $v \in R$ if and only if $a \in c(I_v)$ (i.e., color $a$ appears on some vertex of the fiber $I_v$).

**Case 1: $\mathcal{B}$ admits a matching saturating $L$.** Let colors $1, 2, 3, 4$ be matched to distinct vertices $v_1, v_2, v_3, v_4 \in V(G)$, and for each $a \in \{1, 2, 3, 4\}$ choose a vertex $x_{v_a} \in I_{v_a}$ with $c(x_{v_a}) = a$. For every remaining $v \in V(G) \setminus \{v_1, v_2, v_3, v_4\}$, choose an arbitrary vertex $x_v \in I_v$. Then $T := \{x_v : v \in V(G)\}$ is a transversal of the fibers $\{I_v\}$, so $G(\mathbf{s})[T] \cong G$, and $c|_T$ is a surjective $4$-coloring of $T$. By (H0), $G(\mathbf{s})[T]$ — and hence $G(\mathbf{s})$ — contains a rainbow induced copy of $\Lambda$.

**Case 2: $\mathcal{B}$ has no matching saturating $L$.** By Hall's Marriage Theorem, there exists a nonempty subset $A \subseteq L$ with $|N_{\mathcal{B}}(A)| < |A|$. We examine the four possible values of $|A| \in \{1, 2, 3, 4\}$:

- **$|A| = 1$:** Impossible, since $c$ is surjective and every color appears in at least one fiber, giving $|N_{\mathcal{B}}(A)| \ge 1 = |A|$.
- **$|A| = 4$:** Impossible, since every vertex receives some color in $L = \{1, 2, 3, 4\}$, so $N_{\mathcal{B}}(L) = V(G)$ has size $n_0 \ge 4 = |L|$.
- **$|A| = 2$:** Since $|N_{\mathcal{B}}(A)| < 2$ and $c$ is surjective, $|N_{\mathcal{B}}(A)| = 1$. Relabeling colors if necessary, let $A = \{1, 2\}$ and $N_{\mathcal{B}}(A) = \{v_0\}$. Then $|I_{v_0}| = 2$, say $I_{v_0} = \{x_1, x_2\}$ with $c(x_1) = 1$ and $c(x_2) = 2$, while every vertex outside $I_{v_0}$ receives a color in $\{3, 4\}$. Because $c$ is surjective and $I_{v_0}$ contains only colors $1, 2$, **both** colors $3$ and $4$ occur in $V(G(\mathbf{s})) \setminus I_{v_0}$.

  Now define the lifted bipartite non-adjacency graph $\widehat{B}(v_0)$ on bipartition
  $$\widehat{N} := \bigcup_{u \in N_G(v_0)} I_u, \qquad \widehat{M} := \bigcup_{w \in M_G(v_0)} I_w,$$
  where $\hat{u} \in \widehat{N}$ and $\hat{w} \in \widehat{M}$ are joined in $\widehat{B}(v_0)$ iff $\hat{u} \not\sim_{G(\mathbf{s})} \hat{w}$. By definition of a blow-up, for $u \in N_G(v_0)$ and $w \in M_G(v_0)$, $\hat{u} \in I_u$ and $\hat{w} \in I_w$ are adjacent in $\widehat{B}(v_0)$ iff $uw$ is an edge of $B_G(v_0)$. Hence $\widehat{B}(v_0)$ is obtained from $B_G(v_0)$ by replacing each vertex $z \in N_G(v_0) \cup M_G(v_0)$ with the nonempty set $I_z$ and each edge $uw \in E(B_G(v_0))$ with the complete bipartite graph between $I_u$ and $I_w$. Since $B_G(v_0)$ is connected with both sides nonempty by (H1), $\widehat{B}(v_0)$ is also connected (with vertex set $\widehat{N} \cup \widehat{M} = V(G(\mathbf{s})) \setminus I_{v_0}$).

  Because both colors $3$ and $4$ appear on the connected graph $\widehat{B}(v_0)$, there exists an edge $\hat{u}\hat{w} \in E(\widehat{B}(v_0))$ with $\hat{u} \in \widehat{N}$, $\hat{w} \in \widehat{M}$, and $c(\hat{u}) \neq c(\hat{w})$, i.e., $\{c(\hat{u}), c(\hat{w})\} = \{3, 4\}$. Consider $S := \{x_1, \hat{u}, x_2, \hat{w}\}$. Its four vertices have distinct colors $1, 2, 3, 4$. In $G(\mathbf{s})$:
  - $x_1 \not\sim x_2$ (same fiber $I_{v_0}$),
  - $x_1 \sim \hat{u}$ and $x_2 \sim \hat{u}$ (since $\hat{u} \in I_u$ for $u \in N_G(v_0)$),
  - $\hat{w} \not\sim x_1, x_2$ (since $\hat{w} \in I_w$ for $w \in M_G(v_0)$), and
  - $\hat{w} \not\sim \hat{u}$ (since $\hat{u}\hat{w} \in E(\widehat{B}(v_0))$).

  Thus $G(\mathbf{s})[S]$ is the path $x_1 - \hat{u} - x_2$ together with the isolated vertex $\hat{w}$, i.e., a rainbow induced copy of $\Lambda$.

- **$|A| = 3$:** Since each fiber has size at most $2$, a single fiber cannot hold all three colors of $A$, so $|N_{\mathcal{B}}(A)| = 2$. Relabeling colors, let $A = \{1, 2, 3\}$ and $N_{\mathcal{B}}(A) = \{v_1, v_2\}$ with $v_1 \neq v_2$. Every vertex in $V(G(\mathbf{s})) \setminus (I_{v_1} \cup I_{v_2})$ receives color $4$. Because $I_{v_1} \cup I_{v_2}$ holds the three distinct colors $1, 2, 3$ while $|I_{v_1}|, |I_{v_2}| \le 2$, at least one of the two fibers holds two colors from $A$; without loss of generality $I_{v_1} = \{x_1, x_2\}$ with $c(x_1) = 1$, $c(x_2) = 2$, and there exists $y_3 \in I_{v_2}$ with $c(y_3) = 3$.
  - **Subcase $v_1 \sim v_2$ in $G$:** By (H2), there exists $w \in V(G) \setminus (N_G[v_1] \cup N_G[v_2])$. Pick any $z \in I_w$; since $w \notin \{v_1, v_2\}$, we have $c(z) = 4$. Then $S := \{x_1, y_3, x_2, z\}$ is rainbow (colors $1, 3, 2, 4$), with $x_1 \sim y_3 \sim x_2$, $x_1 \not\sim x_2$, and $z$ non-adjacent to $x_1, x_2, y_3$. Hence $G(\mathbf{s})[S] \cong \Lambda$.
  - **Subcase $v_1 \not\sim v_2$ in $G$:** By (H3), there exists $u \in N_G(v_1) \setminus N_G(v_2)$. Note that $u \neq v_1$ (no loops) and $u \neq v_2$ (since $v_1 \not\sim v_2$ whereas $u \sim v_1$), so $u \notin \{v_1, v_2\}$. Pick any $z \in I_u$; then $c(z) = 4$. Now $S := \{x_1, z, x_2, y_3\}$ is rainbow (colors $1, 4, 2, 3$), with $x_1 \sim z \sim x_2$, $x_1 \not\sim x_2$, and $y_3$ non-adjacent to $x_1, x_2$ (since $v_1 \not\sim v_2$) and non-adjacent to $z$ (since $u \notin N_G(v_2)$). Hence $G(\mathbf{s})[S] \cong \Lambda$.

In every case $G(\mathbf{s})$ contains a rainbow induced copy of $\Lambda$. $\square$

---

## 4. Properties of $G(m)$: Arrowing $\Lambda$ and Verifying (H1)–(H3)

We first provide a completely self-contained proof of Proposition 3 of Axenovich (2006) ($G(m) \longrightarrow \Lambda$ for all $m \ge 1$), filling in all omitted subcases and eliminating the index typo in Case 2.1 of the original proof.

### Proposition 3 ($G(m)$ is triangle-free and $G(m) \longrightarrow \Lambda$ for all $m \ge 1$)
*For every integer $m \ge 1$, the graph $G(m)$ is triangle-free and satisfies $G(m) \longrightarrow \Lambda$.*

**Proof.**

**Triangle-freeness.** Every edge of $G(m)$ joins $v(i_1, j_1)$ to $v(i_2, j_2)$ with part difference $\Delta i = i_2 - i_1 \in \{\pm 1, \pm 3\} \pmod 7$, where $\Delta i \in \{\pm 1\}$ requires $j_1 \neq j_2$ and $\Delta i \in \{\pm 3\}$ requires $j_1 = j_2$. Suppose three vertices $v(i_1, j_1), v(i_2, j_2), v(i_3, j_3)$ form a triangle, and let $d_1, d_2, d_3 \in \{\pm 1, \pm 3\}$ be the three oriented part differences with $d_1 + d_2 + d_3 \equiv 0 \pmod 7$. Up to global sign flip and permutation, the only triple from $\{\pm 1, \pm 3\}$ summing to $0 \pmod 7$ is $(+1, +3, +3)$ (since $1+1+1=3$, $1+1-1=1$, $1+1+3=5$, $1+1-3=-1$, $1-1\pm 3=\pm 3$, $3+3+3=9\equiv 2$, $3+3-3=3$). Thus two edges of the triangle have $\Delta i = +3$ (forcing $j_1 = j_2$ and $j_2 = j_3$, hence $j_1 = j_3$) while the third edge has $\Delta i = +1$ (requiring $j_1 \neq j_3$), a contradiction.

We now prove $G(m) \longrightarrow \Lambda$ for $m = 1, 2, 3$ and then by induction for $m \ge 4$.

---

**Claim 1 ($m = 1$): $G(1) \cong C_7 \longrightarrow \Lambda$.**

Label the $7$-cycle $G(1)$ consecutively as $u_0, u_1, \dots, u_6$ (indices mod $7$), and suppose for contradiction that $c : \{u_0, \dots, u_6\} \to \{1, 2, 3, 4\}$ is a surjective $4$-coloring avoiding rainbow $\Lambda$.

*Step 1a: There exist three consecutive vertices with three distinct colors.* Since $4$ colors appear on $7 < 8$ vertices, some color (say $4$) appears on a unique vertex, say $u_0$. If no three consecutive vertices have three distinct colors, then $(u_6, u_0, u_1)$ forces $c(u_6) = c(u_1)$, say $c(u_6) = c(u_1) = 1$. Then $(u_0, u_1, u_2)$ forces $c(u_2) \in \{1, 4\}$, hence $c(u_2) = 1$ (as $u_0$ is the unique vertex of color $4$), and similarly $(u_5, u_6, u_0)$ forces $c(u_5) = 1$. Only $u_3, u_4$ remain to carry colors $2$ and $3$, so $\{c(u_3), c(u_4)\} = \{2, 3\}$; then $(u_2, u_3, u_4)$ has three distinct colors $\{1, 2, 3\}$, contradiction.

*Step 1b: Exhausting remaining colors.* Relabeling, let $c(u_0) = 1$, $c(u_1) = 2$, $c(u_2) = 3$. Neither $u_4$ nor $u_5$ can have color $4$ (else $\{u_0, u_1, u_2, u_4\}$ or $\{u_0, u_1, u_2, u_5\}$ induces rainbow $\Lambda$). Hence color $4$ appears on $u_3$ or $u_6$; by dihedral symmetry, assume $c(u_3) = 4$. Now $c(u_6) \neq 1$ (else $\{u_1, u_2, u_3, u_6\}$ is rainbow $\Lambda$) and $c(u_6) \neq 3$ (else $\{u_6, u_0, u_1, u_3\}$ is rainbow $\Lambda$), so $c(u_6) \in \{2, 4\}$.
- If $c(u_6) = 4$: then $c(u_5) \neq 4$ (as above), $c(u_5) \neq 1$ (else $\{u_1, u_2, u_3, u_5\}$ is rainbow $\Lambda$), and $c(u_5) \neq 2$ (else $\{u_5, u_6, u_0, u_2\}$ is rainbow $\Lambda$), forcing $c(u_5) = 3$. Now $u_4$ cannot receive color $4$ ($\{u_0, u_1, u_2, u_4\}$), color $1$ ($\{u_4, u_5, u_6, u_1\}$), color $2$ ($\{u_3, u_4, u_5, u_0\}$), or color $3$ ($\{u_6, u_0, u_1, u_4\}$) — every choice creates a rainbow $\Lambda$.
- If $c(u_6) = 2$: then $c(u_5) \neq 4$ (as above), $c(u_5) \neq 1$ ($\{u_1, u_2, u_3, u_5\}$), and $c(u_5) \neq 3$ ($\{u_5, u_6, u_0, u_3\}$), forcing $c(u_5) = 2$. Now $u_4$ cannot receive color $4$ ($\{u_0, u_1, u_2, u_4\}$), color $1$ ($\{u_2, u_3, u_4, u_6\}$), color $2$ ($\{u_2, u_3, u_4, u_0\}$), or color $3$ ($\{u_3, u_4, u_5, u_0\}$) — contradiction.

Thus $G(1) \longrightarrow \Lambda$.

---

**Claim 2 ($m = 2$): $G(2) \longrightarrow \Lambda$.**

For $t \in \mathbb{Z}_{14}$, define $x_t := v(t \bmod 7,\; (t \bmod 2) + 1)$. Since $\gcd(7, 2) = 1$, $t \mapsto x_t$ is a bijection $\mathbb{Z}_{14} \to V(G(2))$. Under this bijection:
- $x_t \sim x_{t \pm 1}$ (as $t \pm 1 \equiv t \pm 1 \pmod 7$ with opposite parity, hence different layers);
- $x_t \sim x_{t \pm 4}$ (as $t \pm 4 \equiv t \mp 3 \pmod 7$ with identical parity, hence the same layer);
- and these are all edges of $G(2)$, because both graphs are $4$-regular on $14$ vertices.

Thus $G(2)$ is the circulant graph on $\mathbb{Z}_{14}$ with edge differences $\{\pm 1, \pm 4\} \pmod{14}$. Two immediate structural facts hold for every $t \in \mathbb{Z}_{14}$:
- The $7$-tuple $C(t) := (x_t, x_{t+4}, x_{t+3}, x_{t+2}, x_{t-2}, x_{t-3}, x_{t-4})$ induces a $7$-cycle $C_7$ (differences among $\{0, 4, 3, 2, 12, 11, 10\} \pmod{14}$ that lie in $\{\pm 1, \pm 4\}$ are precisely the $7$ cycle edges). By Claim 1, no $C(t)$ may receive all $4$ colors.
- The $5$-set $\{x_t, x_{t+1}, x_{t+5}, x_{t+4}, x_{t+7}\}$ induces $C_4 + K_1$ ($x_t - x_{t+1} - x_{t+5} - x_{t+4} - x_t$ with $x_{t+7}$ isolated, as $7 - \{0, 1, 5, 4\} = \{7, 6, 2, 3\} \cap \{1, 4, 10, 13\} = \emptyset$). By Section 2 ($C_4 + K_1 \longrightarrow \Lambda$), no $4$-cycle $\{x_t, x_{t+1}, x_{t+5}, x_{t+4}\}$ may be rainbow.

Now suppose $c : \mathbb{Z}_{14} \to \{1, 2, 3, 4\}$ is a surjective $4$-coloring avoiding rainbow $\Lambda$.

*Case 2A: Three consecutive vertices along the $14$-cycle have distinct colors.* By cyclic symmetry, let $c(x_0) = 1$, $c(x_1) = 2$, $c(x_2) = 3$. Both $C(4) = \{x_0, x_1, x_2, x_4, x_6, x_7, x_8\}$ and $C(12) = \{x_0, x_1, x_2, x_8, x_9, x_{10}, x_{12}\}$ already contain colors $1, 2, 3$, forbidding color $4$ on $\{x_4, x_6, x_7, x_8, x_9, x_{10}, x_{12}\}$. Thus color $4$ must appear on $\{x_3, x_5, x_{11}, x_{13}\}$. The automorphism $t \mapsto 2 - t \pmod{14}$ fixes $x_1$, swaps $x_0 \leftrightarrow x_2$, swaps $x_3 \leftrightarrow x_{13}$, and swaps $x_5 \leftrightarrow x_{11}$; hence up to color relabeling $1 \leftrightarrow 3$, either $c(x_3) = 4$ or $c(x_5) = 4$.
- *Subcase 2A.1 ($c(x_3) = 4$):* Consider $x_7$. We already have $c(x_7) \neq 4$ (as $x_7 \in C(4)$).
  - If $c(x_7) = 1$, then $C(5) = \{x_1, x_2, x_3, x_5, x_7, x_8, x_9\}$ contains $\{x_1, x_2, x_3, x_7\}$ (all $4$ colors), contradiction.
  - If $c(x_7) = 2$, then $\{x_0, x_2, x_3, x_7\}$ induces rainbow $\Lambda$ ($x_2 - x_3 - x_7$ with $x_0$ isolated).
  - If $c(x_7) = 3$, then $C(3) = \{x_{13}, x_0, x_1, x_3, x_5, x_6, x_7\}$ contains $\{x_0, x_1, x_3, x_7\}$ (all $4$ colors), contradiction.
- *Subcase 2A.2 ($c(x_5) = 4$):* Consider $x_6$. We already have $c(x_6) \neq 4$ (as $x_6 \in C(4)$).
  - If $c(x_6) = 1$, then $\{x_1, x_2, x_6, x_5\}$ is a rainbow $C_4$, contradiction (since $\{x_1, x_2, x_6, x_5, x_8\} \cong C_4 + K_1$).
  - If $c(x_6) = 2$, then $\{x_0, x_2, x_6, x_5\}$ induces rainbow $\Lambda$ ($x_2 - x_6 - x_5$ with $x_0$ isolated).
  - If $c(x_6) = 3$, then $C(3) = \{x_{13}, x_0, x_1, x_3, x_5, x_6, x_7\}$ contains $\{x_0, x_1, x_5, x_6\}$ (all $4$ colors), contradiction.

*Case 2B: No three consecutive vertices along the $14$-cycle have three distinct colors.* Decompose the cyclic coloring $(c(x_0), \dots, c(x_{13}))$ into its maximal monochromatic runs $R_1, \dots, R_r$ ($r \ge 4$, $\sum_{i=1}^r |R_i| = 14$). Call a run $R_i$ **transitional** if its two neighboring runs $R_{i-1}$ and $R_{i+1}$ have distinct colors, and **sandwiched** otherwise. Because no three consecutive vertices carry three distinct colors, every transitional run has length $|R_i| \ge 2$.

We claim that **some transitional run has length $2$ or $3$**. Suppose for contradiction that every transitional run has length $\ge 4$, and let $T$ be the set of transitional runs; then $|T| \le \lfloor 14 / 4 \rfloor = 3$. Removing $T$ decomposes the remaining runs into maximal linear chains of sandwiched runs. In any maximal chain $Q_1, \dots, Q_s$ ($s \ge 1$) lying between transitional runs $L$ and $R$, the sandwiched condition forces $\mathrm{col}(Q_2) = \mathrm{col}(L)$, $\mathrm{col}(Q_3) = \mathrm{col}(Q_1)$, and inductively $\mathrm{col}(Q_j) \in \{\mathrm{col}(L), \mathrm{col}(Q_1)\}$ for all $j$, with $\mathrm{col}(R) = \mathrm{col}(Q_{s-1}) \in \{\mathrm{col}(L), \mathrm{col}(Q_1)\}$ (taking $Q_0 := L$). Hence:
- if $\mathrm{col}(L) \neq \mathrm{col}(R)$, then $\mathrm{col}(Q_1) = \mathrm{col}(R)$ and the chain introduces **no** color outside $\mathrm{col}(T)$;
- if $\mathrm{col}(L) = \mathrm{col}(R)$, the chain introduces at most **one** color outside $\mathrm{col}(T)$ (namely $\mathrm{col}(Q_1)$).

If $|T| = 0$, all runs are sandwiched and alternate between only $2$ colors, impossible. Let $d := |\mathrm{col}(T)| \ge 1$ and let $p$ be the number of consecutive pairs $(L, R)$ in the cyclic order of $T$ with $\mathrm{col}(L) = \mathrm{col}(R)$. If $d \ge 2$, then walking cyclically around $T$ produces at least $d$ transitions between distinct colors, so $p \le |T| - d$; hence the total number of colors used on $C_{14}$ is at most $d + p \le |T| \le 3 < 4$, impossible. If $d = 1$ (all transitional runs share one color), then reaching $4$ colors requires at least $3$ nonempty sandwiched chains (contributing $\ge 3$ vertices outside $T$) and therefore $|T| \ge 3$, yielding at least $4|T| + 3 \ge 15 > 14$ vertices, a contradiction.

Thus there exists a transitional run of length $2$ or $3$. By cyclic and color symmetry, either $c(x_0) = 2,\; c(x_1) = c(x_2) = 1,\; c(x_3) = 3$ (length $2$), or $c(x_0) = 2,\; c(x_1) = c(x_2) = c(x_3) = 1,\; c(x_4) = 3$ (length $3$).

- *Subcase 2B.1 (length $2$: $c(x_0) = 2,\; c(x_1) = c(x_2) = 1,\; c(x_3) = 3$):* Every vertex $u \notin \{x_0, x_1, x_2, x_3, x_8, x_9\}$ is forbidden from receiving color $4$:
  - $u \in \{x_4, x_{13}\}$ would form three consecutive vertices of distinct colors ($(x_2, x_3, x_4)$ or $(x_{13}, x_0, x_1)$);
  - $u = x_5$: $\{x_0, x_1, x_5, x_3\}$ induces rainbow $\Lambda$ ($x_0 - x_1 - x_5$, $x_3$ isolated);
  - $u = x_6$: $\{x_3, x_2, x_6, x_0\}$ induces rainbow $\Lambda$ ($x_3 - x_2 - x_6$, $x_0$ isolated);
  - $u = x_7$: $\{x_2, x_3, x_7, x_0\}$ induces rainbow $\Lambda$ ($x_2 - x_3 - x_7$, $x_0$ isolated);
  - $u = x_{10}$: $\{x_1, x_0, x_{10}, x_3\}$ induces rainbow $\Lambda$ ($x_1 - x_0 - x_{10}$, $x_3$ isolated);
  - $u = x_{11}$: $\{x_0, x_1, x_{11}, x_3\}$ induces rainbow $\Lambda$ ($x_0 - x_1 - x_{11}$, $x_3$ isolated);
  - $u = x_{12}$: $\{x_3, x_2, x_{12}, x_0\}$ induces rainbow $\Lambda$ ($x_3 - x_2 - x_{12}$, $x_0$ isolated).

  Hence color $4$ must occur at $x_8$ or $x_9$. By the symmetry $t \mapsto 3 - t \pmod{14}$ (which swaps $x_0 \leftrightarrow x_3$, $x_1 \leftrightarrow x_2$, $x_8 \leftrightarrow x_9$, and colors $2 \leftrightarrow 3$), assume $c(x_9) = 4$. Now consider $x_{13}$: since $(x_{13}, x_0, x_1)$ cannot have three distinct colors, $c(x_{13}) \in \{1, 2\}$. If $c(x_{13}) = 2$, then $\{x_9, x_{13}, x_3, x_1\}$ induces rainbow $\Lambda$ ($x_9 - x_{13} - x_3$, $x_1$ isolated). Thus $c(x_{13}) = 1$. Next consider $x_4$: since $(x_2, x_3, x_4)$ cannot have three distinct colors, $c(x_4) \in \{1, 3\}$. If $c(x_4) = 3$, then $\{x_1, x_0, x_4, x_9\}$ induces rainbow $\Lambda$ ($x_1 - x_0 - x_4$, $x_9$ isolated); if $c(x_4) = 1$, then $\{x_3, x_4, x_0, x_9\}$ induces rainbow $\Lambda$ ($x_3 - x_4 - x_0$, $x_9$ isolated). Contradiction.

- *Subcase 2B.2 (length $3$: $c(x_0) = 2,\; c(x_1) = c(x_2) = c(x_3) = 1,\; c(x_4) = 3$):* Every remaining vertex $u \in \{x_5, \dots, x_{13}\}$ is immediately forbidden from receiving color $4$ by a direct rainbow $\Lambda$:
  - $u \in \{x_6, x_7, x_9, x_{12}\}$: $\{x_1, x_0, x_4, u\}$ induces rainbow $\Lambda$ ($x_1 - x_0 - x_4$, $u$ isolated);
  - $u \in \{x_5, x_8\}$: $\{x_0, x_4, u, x_2\}$ induces rainbow $\Lambda$ ($x_0 - x_4 - u$, $x_2$ isolated);
  - $u \in \{x_{10}, x_{13}\}$: $\{u, x_0, x_4, x_2\}$ induces rainbow $\Lambda$ ($u - x_0 - x_4$, $x_2$ isolated);
  - $u = x_{11}$: $\{x_0, x_4, x_3, x_{11}\}$ induces rainbow $\Lambda$ ($x_0 - x_4 - x_3$, $x_{11}$ isolated).

  Thus color $4$ cannot appear anywhere, a contradiction.

Hence $G(2) \longrightarrow \Lambda$.

---

**Claim 3 ($m = 3$): $G(3) \longrightarrow \Lambda$.**

Let $c : V(G(3)) \to \{1, 2, 3, 4\}$ be a surjective $4$-coloring avoiding rainbow $\Lambda$. For any layer $L_j$ ($j \in \{1, 2, 3\}$), the induced subgraph $G(3) - L_j$ is isomorphic to $G(2)$. By Claim 2, if $G(3) - L_j$ used all $4$ colors, it would contain a rainbow $\Lambda$. Hence each layer $L_j$ must contain the entirety of some color class; relabeling colors, assume color $j$ occurs **only** inside $L_j$ for $j \in \{1, 2, 3\}$. Thus $c(L_j) \subseteq \{j, 4\}$ for each $j \in \{1, 2, 3\}$, and each of colors $1, 2, 3, 4$ occurs at least once.

- *Subcase 3.1: Some part $V_i$ contains no vertex of color $4$.* By cyclic symmetry, $c(v(0, j)) = j$ for $j = 1, 2, 3$. Consider any vertex $v(1, j) \in V_1$ (say $j = 1$, symmetric for $j = 2, 3$): if $c(v(1, 1)) = 4$, then $\{v(0, 2), v(1, 1), v(0, 3), v(0, 1)\}$ is rainbow (colors $2, 4, 3, 1$) and induces $v(0, 2) - v(1, 1) - v(0, 3)$ with $v(0, 1)$ isolated (since $V_0$ is independent and $v(0, 1) \not\sim v(1, 1)$ in the same layer $1$), i.e., rainbow $\Lambda$. Hence no vertex of $V_1$ has color $4$, so $c(v(1, j)) = j$ for all $j$. Inducting around $\mathbb{Z}_7$, no vertex of $G(3)$ has color $4$, contradicting surjectivity.

- *Subcase 3.2: Some part $V_i$ contains exactly one vertex of color $4$.* By cyclic and layer symmetry, assume $c(v(0, 1)) = 4$, $c(v(0, 2)) = 2$, and $c(v(0, 3)) = 3$. Examine every vertex $v(i, 1)$ of layer $L_1$ ($c(v(i, 1)) \in \{1, 4\}$):
  - If $c(v(1, 1)) = 1$, then $\{v(0, 2), v(1, 1), v(0, 3), v(0, 1)\}$ induces rainbow $\Lambda$ ($v(0, 2) - v(1, 1) - v(0, 3)$, $v(0, 1)$ isolated); thus $c(v(1, 1)) = 4$. Symmetrically $c(v(6, 1)) = 4$.
  - If $c(v(2, 1)) = 1$ or $c(v(3, 1)) = 1$, then $\{v(0, 2), v(1, 1), v(0, 3), v(i, 1)\}$ ($i \in \{2, 3\}$) induces rainbow $\Lambda$ (as $v(i, 1)$ is non-adjacent to $v(1, 1)$ since $i - 1 \in \{1, 2\}$ in layer $1$, and non-adjacent to $v(0, 2), v(0, 3)$ since $i \in \{2, 3\}$ in different layers).
  - Symmetrically, if $c(v(5, 1)) = 1$ or $c(v(4, 1)) = 1$, then $\{v(0, 2), v(6, 1), v(0, 3), v(i, 1)\}$ ($i \in \{4, 5\}$) induces rainbow $\Lambda$.

  Hence color $1$ never occurs on $L_1$ (nor anywhere else), contradicting surjectivity.

- *Subcase 3.3: Every part $V_i$ ($i \in \mathbb{Z}_7$) contains at least two vertices of color $4$.* Then each part $V_i$ contains at most one vertex of color $\neq 4$. By surjectivity, there exist three distinct part indices $a, b, c \in \mathbb{Z}_7$ with $c(v(a, 1)) = 1$, $c(v(b, 2)) = 2$, and $c(v(c, 3)) = 3$. Because each of $V_a, V_b, V_c$ has at least two vertices of color $4$, the remaining two vertices in each of these three parts all have color $4$:
  $$c(v(a, 2)) = c(v(a, 3)) = c(v(b, 1)) = c(v(b, 3)) = c(v(c, 1)) = c(v(c, 2)) = 4.$$
  Up to cyclic rotation, reflection of $\mathbb{Z}_7$, and permutation of the three layers $\{1, 2, 3\}$, the unordered $3$-subset $\{a, b, c\} \subset \mathbb{Z}_7$ belongs to one of four orbits, represented by $(a, b, c) \in \{(0, 1, 2),\; (0, 1, 3),\; (0, 1, 4),\; (0, 2, 4)\}$:
  1. **$(a, b, c) = (0, 1, 2)$:** $\{v(0, 1), v(1, 2), v(2, 3), v(0, 2)\}$ is rainbow (colors $1, 2, 3, 4$) and induces $v(0, 1) - v(1, 2) - v(2, 3)$ with $v(0, 2)$ isolated.
  2. **$(a, b, c) = (0, 1, 3)$:** $\{v(1, 2), v(0, 1), v(1, 3), v(3, 3)\}$ is rainbow (colors $2, 1, 4, 3$) and induces $v(1, 2) - v(0, 1) - v(1, 3)$ with $v(3, 3)$ isolated.
  3. **$(a, b, c) = (0, 1, 4)$:** $\{v(1, 2), v(0, 1), v(4, 1), v(4, 3)\}$ is rainbow (colors $2, 1, 4, 3$) and induces $v(1, 2) - v(0, 1) - v(4, 1)$ with $v(4, 3)$ isolated.
  4. **$(a, b, c) = (0, 2, 4)$:** Inspect $v(5, 2) \in L_2$ (whose color lies in $\{2, 4\}$).
     - If $c(v(5, 2)) = 4$, then $\{v(2, 2), v(5, 2), v(4, 3), v(0, 1)\}$ is rainbow (colors $2, 4, 3, 1$) and induces $v(2, 2) - v(5, 2) - v(4, 3)$ with $v(0, 1)$ isolated.
     - If $c(v(5, 2)) = 2$, then $c(v(5, 1)) = 4$ (as $V_5$ has at least two vertices of color $4$), and $\{v(5, 2), v(4, 3), v(5, 1), v(0, 1)\}$ is rainbow (colors $2, 3, 4, 1$) and induces $v(5, 2) - v(4, 3) - v(5, 1)$ with $v(0, 1)$ isolated.

In every subcase we obtain a rainbow induced $\Lambda$. Thus $G(3) \longrightarrow \Lambda$.

---

**Induction Step ($m \ge 4$).** Assume $G(m - 1) \longrightarrow \Lambda$ for some $m \ge 4$, and let $c : V(G(m)) \to \{1, 2, 3, 4\}$ be any surjective $4$-coloring. For each $j \in \{1, \dots, m\}$, the induced subgraph $G(m) - L_j$ is isomorphic to $G(m - 1)$. If some $G(m) - L_j$ uses all $4$ colors, then by the induction hypothesis it contains a rainbow induced $\Lambda$. Otherwise, each of the $m$ layers $L_1, \dots, L_m$ must contain the entirety of at least one color class. Since there are only $4$ colors, this is impossible for $m \ge 5$, and for $m = 4$ it forces each layer $L_j$ to be monochromatic with a distinct color (relabeling, $c(L_j) = \{j\}$ for $j = 1, 2, 3, 4$). In that case, $\{v(0, 1), v(1, 2), v(0, 3), v(3, 4)\}$ is rainbow (colors $1, 2, 3, 4$) and induces $v(0, 1) - v(1, 2) - v(0, 3)$ with $v(3, 4)$ isolated (its part differences from $0, 1, 0$ are $3, 2, 3$ and its layer $4$ differs from $1, 2, 3$). This completes the induction and the proof of Proposition 3. $\square$

---

### Lemma 4 ($G(m)$ satisfies (H1)–(H3) for every $m \ge 1$)
*For every integer $m \ge 1$, the graph $G(m)$ satisfies hypotheses (H1), (H2), and (H3) of Theorem 2.*

**Proof.** Note first that $G(m)$ is vertex-transitive: for any $a \in \mathbb{Z}_7$ and any permutation $\sigma$ of $\{1, \dots, m\}$, the map $v(i, j) \mapsto v(i + a \bmod 7,\; \sigma(j))$ is an automorphism of $G(m)$. By Proposition 3, $G(m)$ is triangle-free and $2m$-regular on $7m$ vertices.

**Verification of (H2).** For any edge $uv \in E(G(m))$, triangle-freeness implies $N(u) \cap N(v) = \emptyset$, so
$$|N[u] \cup N[v]| = |N[u]| + |N[v]| - |\{u, v\}| = (2m + 1) + (2m + 1) - 2 = 4m < 7m = |V(G(m))|.$$
Hence no edge dominates $V(G(m))$.

**Key common-neighbor identity.** Set $v_0 := v(0, 1)$, so $N := N_{G(m)}(v_0) = \{v(1, k) : k \neq 1\} \cup \{v(6, k) : k \neq 1\} \cup \{v(3, 1), v(4, 1)\}$ ($|N| = 2m \ge 2$) and $M := M_{G(m)}(v_0) = V(G(m)) \setminus (\{v_0\} \cup N)$ ($|M| = 5m - 1 \ge 4$). Inspect the neighborhoods of $v(3, 1) \in N$ and $v(4, 1) \in N$:
- $N_{G(m)}(v(3, 1)) = \{v(2, k) : k \neq 1\} \cup \{v(4, k) : k \neq 1\} \cup \{v(0, 1), v(6, 1)\}$ (lying in parts $0, 2, 4, 6$);
- $N_{G(m)}(v(4, 1)) = \{v(3, k) : k \neq 1\} \cup \{v(5, k) : k \neq 1\} \cup \{v(0, 1), v(1, 1)\}$ (lying in parts $0, 1, 3, 5$).

The only part index common to $\{0, 2, 4, 6\}$ and $\{0, 1, 3, 5\}$ is $0$, and inside part $V_0$ both neighborhoods contain only $v(0, 1)$. Therefore,
$$N_{G(m)}(v(3, 1)) \cap N_{G(m)}(v(4, 1)) = \{v(0, 1)\}.$$

**Verification of (H3).** By vertex-transitivity, take $u = v_0 = v(0, 1)$ and any vertex $w \neq v_0$. Since $\{v(3, 1), v(4, 1)\} \subseteq N_{G(m)}(v_0)$ and $v_0$ is their unique common neighbor, $w$ cannot be adjacent to both $v(3, 1)$ and $v(4, 1)$. Thus $N_{G(m)}(v_0) \not\subseteq N_{G(m)}(w)$.

**Verification of (H1).** By vertex-transitivity, it suffices to show that the bipartite non-adjacency graph $B := B_{G(m)}(v_0)$ on $(N, M)$ is connected. From the common-neighbor identity above, **every** vertex $w \in M$ is non-adjacent in $G(m)$ to at least one of $v(3, 1), v(4, 1) \in N$, and hence is adjacent in $B$ to at least one vertex of $N$. It therefore suffices to verify that all vertices of $N$ lie in a single connected component of $B$.
- **Case $m = 1$:** Here $N = \{v(3, 1), v(4, 1)\}$ and $v(2, 1) \in M$ is non-adjacent in $G(1)$ to both $v(3, 1)$ (since $\Delta i = 1$ in the same layer $1$) and $v(4, 1)$ (since $\Delta i = 2$). Thus $v(3, 1) - v(2, 1) - v(4, 1)$ is a path in $B$ connecting both vertices of $N$.
- **Case $m \ge 2$:** Consider the two vertices $v(1, 1), v(6, 1) \in M$.
  - $N_{G(m)}(v(1, 1))$ lies in parts $\{0, 2, 4, 5\}$, intersecting the part indices $\{1, 6, 3, 4\}$ of $N$ only at part $4$, where $N_{G(m)}(v(1, 1)) \cap V_4 = \{v(4, 1)\}$. Hence in $B$, $v(1, 1)$ is adjacent to **every** vertex of $N \setminus \{v(4, 1)\}$.
  - Symmetrically, $N_{G(m)}(v(6, 1)) \cap N = \{v(3, 1)\}$, so in $B$, $v(6, 1)$ is adjacent to **every** vertex of $N \setminus \{v(3, 1)\}$.
  - Since $m \ge 2$, the vertex $v(1, 2)$ belongs to $N \setminus \{v(3, 1), v(4, 1)\}$, so in $B$ it is adjacent to both $v(1, 1)$ and $v(6, 1)$.

  Hence all vertices of $N$ lie in a single connected component of $B$ (via $v(1, 1)$ and $v(6, 1)$ bridged through $v(1, 2)$), and since every $w \in M$ has a neighbor in $N$, $B$ is connected. $\square$

---

## 5. Proof of the Main Theorem

**Proof of the Main Theorem.** Let $\mathcal{N}(\Lambda) := \{n \in \mathbb{N} : \exists\, G \text{ with } |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$.

1. By Section 2 and Theorem 1, $\mathcal{N}(\Lambda) \cap \{1, 2, 3, 4, 5, 6\} = \{4, 5\}$.
2. Let $n \ge 7$ be any integer. By Euclidean division, write $n = 7m + r$ with integer $m \ge 1$ and remainder $r \in \{0, 1, 2, 3, 4, 5, 6\}$. Since $0 \le r \le 6 < 7m = |V(G(m))|$, choose any subset $D \subseteq V(G(m))$ of size $|D| = r$, and define $\mathbf{s} : V(G(m)) \to \{1, 2\}$ by $s_v = 2$ for $v \in D$ and $s_v = 1$ for $v \notin D$. Then the $\{1, 2\}$-blow-up $G(m)(\mathbf{s})$ has order
   $$|V(G(m)(\mathbf{s}))| = 7m + r = n.$$
   By Proposition 3 and Lemma 4, $G(m)$ satisfies hypotheses (H0)–(H3) of Theorem 2. Therefore Theorem 2 yields $G(m)(\mathbf{s}) \longrightarrow \Lambda$, so $n \in \mathcal{N}(\Lambda)$.

Hence $\mathcal{N}(\Lambda) = \{4, 5\} \cup \{n \in \mathbb{Z} : n \ge 7\}$. Finally, because $G \longrightarrow \Lambda \iff \overline{G} \longrightarrow \overline{\Lambda}$ and $|\overline{G}| = |G|$, the identical order spectrum holds for $\overline{\Lambda}$. $\square$

---

## 6. Computational Verification and Scope / Non-Claims

The companion pure-integer script [verify.py](verify.py) (zero floating-point operations, zero external libraries, strict AST self-audit) independently verifies:
1. **Suite 1 (Exhaustive small orders $n = 4, 5, 6$):** All $2^{\binom{4}{2}} = 64$ labeled $4$-vertex graphs (exactly $12$ arrow $\Lambda$, all isomorphic to $\Lambda$), all $2^{\binom{5}{2}} = 1{,}024$ labeled $5$-vertex graphs (exactly $15$ arrow $\Lambda$, all isomorphic to $C_4 + K_1$), and all $2^{\binom{6}{2}} = 32{,}768$ labeled $6$-vertex graphs (zero arrow $\Lambda$, with our exact constructive $4$-colorings from Theorem 1 checked for surjectivity and zero rainbow $\Lambda$ on every single graph).
2. **Suite 2 (All proof witnesses in Proposition 3):** Exhaustive check of all $S(7, 4) = 350$ surjective $4$-colorings (up to color permutation) of $G(1) \cong C_7$; exact verification of the bijection $G(2) \cong C_{14} + \text{chords } x_t x_{t+4}$, all $14$ induced $C_7$'s, all $14$ induced $C_4 + K_1$'s, and every single Case 2A/2B witness; exact verification of every $4$-vertex witness in Claim 3 ($G(3)$, Subcases 3.1–3.3) and in the $G(4)$ monochromatic-layer case.
3. **Suite 3 (Twin-Doubling verification for $G(1), \dots, G(10)$ and direct backtracking for $n = 7, \dots, 15$):** Direct verification of $2m$-regularity, triangle-freeness, $N(v(3, 1)) \cap N(v(4, 1)) = \{v(0, 1)\}$, connectedness of $B_{G(m)}(v)$ for every vertex $v$, no dominating edge, and no nested neighborhoods across all $m = 1, \dots, 10$ ($|V(G(m))| = 7, \dots, 70$); exact canonical-partition backtracking proving $G \longrightarrow \Lambda$ for $G(1)$ with $0 \le r \le 7$ doubled vertices ($n = 7, \dots, 14$) and $G(2)$ with $0 \le r \le 1$ doubled vertices ($n = 14, 15$); direct complementation verification ($G \longrightarrow \Lambda \iff \overline{G} \longrightarrow \overline{\Lambda}$) on $n = 4, 5, 7, 8$; and exact integer decomposition $n = 7m + r$ ($m \ge 1, 0 \le r \le 6$) for all $7 \le n \le 200$.

**Non-Claims.** This proof completely resolves the explicit open problem of determining $\{n : |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$ (and identically for $\overline{\Lambda}$), and proves that all $\{1, 2\}$-blow-ups of $G(m)$ ($m \ge 1$) belong to $\mathcal{A}rrow(\Lambda)$. It does **not** classify all graphs in $\mathcal{A}rrow(\Lambda)$ or $\mathcal{A}rrow(\overline{\Lambda})$ — for instance, $G(2) - v$ ($n = 13$) also arrows $\Lambda$ without being a blow-up of any smaller graph in $\mathcal{A}rrow(\Lambda)$ — and it does not address the generalized family question $\mathcal{A}rrow(\mathcal{H})$.
