# Proof: Every Finite Simple Graph Admits a Cograph $\Delta$-Partition

This document proves Conjecture `conj:k-partDelta` from Hellmuth and Wieseke, *On Symbolic Ultrametrics, Cotree Representations, and Cograph Edge Decompositions and Partitions* (`arXiv:1501.03931v2:L624–628`, repeated verbatim in `arXiv:1509.05069v1:L1313–1317`, *COCOON 2015* / *J. Comb. Optim.* 36(2):591–616, 2018).

> **Conjecture (`arXiv:1501.03931v2`, line 624–628):** For every graph $G$ with maximum degree $\Delta$ there is a cograph $\Delta$-decomposition.

See [TARGET.md](TARGET.md) for verbatim definitions and [verify.py](verify.py) for constructive zero-float verification.

---

## Theorem

**Theorem 1.** *Let $G = (V, E)$ be a finite simple undirected graph with maximum degree $\Delta \ge 1$. Then $E$ admits a partition $\Pi = \{E'_1, \dots, E'_\Delta\}$ into $\Delta$ nonempty pairwise-disjoint edge sets such that, for every $c \in \{1, \dots, \Delta\}$, every connected component of the spanning subgraph $G_c = (V, E'_c)$ is isomorphic to $K_1$, $K_2$, or $P_3$. In particular, each $G_c$ is $P_4$-free (a cograph), so $\Pi$ is a cograph $\Delta$-partition and hence a cograph $\Delta$-decomposition of $G$.*

*Moreover, given a proper $(\Delta+1)$-edge-coloring of $G$ (computable in $O(|V||E|)$ time via the Misra–Gries algorithm), such a partition $\Pi$ can be computed in $O(|V| + |E|)$ time.*

*(Degenerate case $\Delta = 0$: if $E = \emptyset$, the empty collection $\Pi = \emptyset$ is a cograph $0$-partition/decomposition.)*

*(Note on stronger consequence: every component of $G_c$ is a path of length at most $2$, which is simultaneously a cograph, a star, and a linear forest component.)*

---

## Proof

Let $G = (V, E)$ be a finite simple undirected graph with maximum degree $\Delta \ge 1$. Recall that a graph is a **cograph** if and only if it contains no induced path on $4$ vertices ($P_4$); in particular, any graph whose connected components each have at most $3$ vertices is a cograph.

### Step 1: Reduction to a full Vizing $(\Delta+1)$-edge-coloring

By Vizing's Theorem (cited as `[V:64]` in `arXiv:1501.03931v2:L591`), $G$ admits a proper edge-coloring $\varphi \colon E \to \{1, \dots, \Delta, \Delta + 1\}$, so each color class $\varphi^{-1}(c)$ ($1 \le c \le \Delta + 1$) is a matching in $G$. Let $M := \varphi^{-1}(\Delta + 1)$.

- **Case 1: Some color $c_0 \in \{1, \dots, \Delta\}$ is unused, or $M = \emptyset$.**
  If $M \neq \emptyset$ and $\varphi^{-1}(c_0) = \emptyset$ for some $c_0 \in \{1, \dots, \Delta\}$, recolor all edges of $M$ to $c_0$; the resulting coloring is still proper and uses only colors in $\{1, \dots, \Delta\}$, so we reduce to $M = \emptyset$.

  When $M = \emptyset$, the nonempty color classes among $\varphi^{-1}(1), \dots, \varphi^{-1}(\Delta)$ form a proper edge-coloring using $k \le \Delta$ colors (each a matching). Since $\Delta \ge 1$, some vertex has degree $\Delta$, so $|E| \ge \Delta$. While $k < \Delta$, pick any color class of size at least $2$ and move a single edge from it into a new class (each class remains a matching). When this terminates, we obtain a partition $\Pi = \{E'_1, \dots, E'_\Delta\}$ of $E$ into $\Delta$ nonempty matchings. Every connected component of $(V, E'_c)$ is isomorphic to $K_1$ or $K_2$, and we are done.

  *(Note: in fact, when $M = \emptyset$, a vertex of degree $\Delta$ is already incident to all $\Delta$ colors $\{1, \dots, \Delta\}$, so $k = \Delta$ automatically without splitting!)*

- **Case 2: $M \neq \emptyset$ and $\varphi^{-1}(c) \neq \emptyset$ for every $c \in \{1, \dots, \Delta\}$.**
  Note that this forces $\Delta \ge 2$ (if $\Delta = 1$, $G$ is a matching, so we could recolor all edges to color $1$ and land in Case 1 — though the argument below works even for $\Delta = 1$, where $M' = \emptyset$).

### Step 2: Choosing missing colors and splitting $M$

Let $V(M) \subseteq V$ denote the set of vertices incident to an edge of $M$. For every $v \in V(M)$, since $\deg_G(v) \le \Delta$, $\varphi$ is proper, and one edge incident to $v$ has color $\Delta + 1$, at most $\Delta - 1$ colors from $\{1, \dots, \Delta\}$ appear on edges incident to $v$. Thus at least one color in $\{1, \dots, \Delta\}$ is **missing** at $v$ (i.e., no edge in that color class is incident to $v$).

For each $v \in V(M)$, fix one missing color $\alpha(v) \in \{1, \dots, \Delta\}$.

Partition $M = M_0 \sqcup M'$ by setting:
$$
M_0 := \{e = \{u, v\} \in M : \alpha(u) = \alpha(v)\}, \qquad
M' := \{e = \{u, v\} \in M : \alpha(u) \neq \alpha(v)\}.
$$
Define a partial assignment $f$ on $M_0$ by setting $f(e) := \alpha(u) = \alpha(v)$ for each $e = \{u, v\} \in M_0$.
For each $e = \{u, v\} \in M'$, define its two-element color list
$$
L(e) := \{\alpha(u), \alpha(v)\} \subseteq \{1, \dots, \Delta\}, \qquad |L(e)| = 2.
$$

### Step 3: The conflict multigraph $(H, \gamma)$

Define a finite multigraph $H = (M', F)$ on vertex set $M'$ together with an edge-coloring $\gamma \colon F \to \{1, \dots, \Delta\}$ as follows. For each color $c \in \{1, \dots, \Delta\}$ and each edge $g = \{y, z\} \in \varphi^{-1}(c)$, if there exist edges $e_1 = \{x_1, y\} \in M'$ and $e_2 = \{z, x_2\} \in M'$ satisfying $\alpha(x_1) = c$ and $\alpha(x_2) = c$, add an edge $h_g$ connecting $e_1$ and $e_2$ to $F$ and set $\gamma(h_g) := c$.

We verify three structural properties of $(H, \gamma)$:

1. **$H$ has no self-loops (and $x_1, y, z, x_2$ are pairwise distinct).**
   Suppose $e_1 = e_2$ for some $h_g$ with $g = \{y, z\} \in \varphi^{-1}(c)$. Since $G$ is simple, $y \neq z$, so $\{x_1, y\} = \{z, x_2\}$ forces $x_1 = z$. Then $\alpha(z) = \alpha(x_1) = c$, contradicting the fact that $g \in \varphi^{-1}(c)$ is incident to $z$ (so $c$ is not missing at $z$). Hence $e_1 \neq e_2$. Because $M'$ is a matching, the two edges $e_1 = \{x_1, y\}$ and $e_2 = \{z, x_2\}$ are vertex-disjoint, so $x_1, y, z, x_2$ are four distinct vertices.

2. **Every vertex $e \in M'$ is incident to at most one edge of $\gamma$-color $c$ for each $c \in L(e)$, and to no edge of any color $c \notin L(e)$.**
   Fix $e = \{u, v\} \in M'$ and $c \in \{1, \dots, \Delta\}$. Any edge $h_g \in F$ incident to $e$ with $\gamma(h_g) = c$ requires one endpoint of $e$ to have $\alpha$-value $c$, so $c \in L(e)$. Conversely, if $c \in L(e)$, since $\alpha(u) \neq \alpha(v)$, exactly one endpoint of $e$ satisfies $\alpha = c$; without loss of generality, $\alpha(u) = c$ and $\alpha(v) \neq c$. Then in the definition of $h_g$, the endpoint of $e$ shared with $g$ cannot be $u$ (as $c = \alpha(u)$ is missing at $u$, so no edge of $\varphi^{-1}(c)$ is incident to $u$), hence must be $v$. Because $\varphi^{-1}(c)$ is a matching, there is at most one edge $g = \{v, z\} \in \varphi^{-1}(c)$ incident to $v$, and because $h_g$ is created at most once per $g \in \varphi^{-1}(c)$, there is at most one edge $h_g \in F$ of $\gamma$-color $c$ incident to $e$.

3. **Maximum degree $\le 2$ and distinct incident colors.**
   By property (2) and $|L(e)| = 2$, every vertex $e \in M'$ has $\deg_H(e) \le 2$ (counting parallel edges with multiplicity). Moreover, if $\deg_H(e) = 2$ with distinct incident edges $h, h' \in F$, then $\{\gamma(h), \gamma(h')\} = L(e)$; in particular, $\gamma(h) \neq \gamma(h')$.

*(Note: parallel edges between two vertices $e_1, e_2 \in M'$ are allowed; by property (3), they must have distinct $\gamma$-colors equal to $L(e_1) = L(e_2)$, forming an isolated $2$-cycle component of $H$.)*

### Step 4: Assigning colors to $M'$

We extend $f$ to all of $M'$ so that:
- **(i)** $f(e) \in L(e)$ for every $e \in M'$, and
- **(ii)** for every edge $h \in F$ with endpoints $e_1, e_2$, it is not the case that $f(e_1) = f(e_2) = \gamma(h)$.

Because $H$ is a finite loopless multigraph with maximum degree at most $2$, every connected component $K$ of $H$ is one of the following three types, which we color independently:

- **Isolated vertex** ($V(K) = \{e\}$, $E(K) = \emptyset$): choose either color in $L(e)$ as $f(e)$. Property (i) holds and (ii) is vacuous.
- **Path** $e_1, h_1, e_2, h_2, \dots, h_{r-1}, e_r$ ($r \ge 2$, with $\deg_H(e_1) = \deg_H(e_r) = 1$ and $\deg_H(e_i) = 2$ for $1 < i < r$): set
  $$
  f(e_i) := \gamma(h_i) \quad (1 \le i \le r - 1),
  $$
  and choose $f(e_r)$ to be the unique color in $L(e_r) \setminus \{\gamma(h_{r-1})\}$.
  - For (i): each $h_i$ ($1 \le i \le r-1$) is incident to $e_i$, so $\gamma(h_i) \in L(e_i)$ by property (2); and $f(e_r) \in L(e_r)$ by choice.
  - For (ii): for $1 \le i \le r - 2$, $h_i$ and $h_{i+1}$ are the two distinct edges incident to $e_{i+1}$, so $f(e_{i+1}) = \gamma(h_{i+1}) \neq \gamma(h_i)$ by property (3). For $i = r - 1$, $f(e_r) \neq \gamma(h_{r-1})$ by choice.
- **Cycle** $e_1, h_1, e_2, h_2, \dots, e_r, h_r, e_1$ ($r \ge 2$, including a $2$-cycle of two parallel edges $h_1, h_2$ between $e_1$ and $e_2$, with every vertex having degree $2$): reading indices modulo $r$, set
  $$
  f(e_i) := \gamma(h_i) \quad (1 \le i \le r).
  $$
  - For (i): $h_i$ is incident to $e_i$, so $\gamma(h_i) \in L(e_i)$ by property (2).
  - For (ii): for each $i \in \{1, \dots, r\}$, $h_i$ and $h_{i+1}$ are the two distinct edges incident to $e_{i+1}$ (this holds for $r = 2$ as well, since $h_1$ and $h_2$ are two distinct parallel edges), so $f(e_{i+1}) = \gamma(h_{i+1}) \neq \gamma(h_i)$ by property (3).

Thus $f \colon M \to \{1, \dots, \Delta\}$ satisfies (i) and (ii), and $f(e) \in \{\alpha(u), \alpha(v)\}$ for every $e = \{u, v\} \in M$ (including $M_0$).

### Step 5: Every color class has components in $\{K_1, K_2, P_3\}$

For each $c \in \{1, \dots, \Delta\}$, define
$$
E'_c := \varphi^{-1}(c) \cup f^{-1}(c), \qquad G_c := (V, E'_c).
$$
Since $\varphi^{-1}(1), \dots, \varphi^{-1}(\Delta), M$ partition $E$ and $f^{-1}(1), \dots, f^{-1}(\Delta)$ partition $M$, the sets $\Pi = \{E'_1, \dots, E'_\Delta\}$ are pairwise disjoint and have union $E$. Moreover, every $E'_c$ is nonempty because $\varphi^{-1}(c) \neq \emptyset$ (Case 2), so $|\Pi| = \Delta$.

Fix $c \in \{1, \dots, \Delta\}$. Both $\varphi^{-1}(c)$ and $f^{-1}(c)$ (being a subset of $M$) are matchings in $G$, and they are disjoint. Therefore every vertex $v \in V$ has $\deg_{G_c}(v) \le 2$; if $\deg_{G_c}(v) = 2$, then $v$ is incident to exactly one edge $e \in f^{-1}(c)$ and exactly one edge $g \in \varphi^{-1}(c)$.

Let $C$ be any connected component of $G_c$.
- If every vertex of $C$ has degree at most $1$ in $G_c$, then $C$ is isomorphic to $K_1$ or $K_2$.
- Otherwise, pick $v \in V(C)$ with $\deg_{G_c}(v) = 2$, and let $e = \{u, v\} \in f^{-1}(c)$ and $g = \{v, w\} \in \varphi^{-1}(c)$ be its two incident edges in $G_c$.
  - Because $g \in \varphi^{-1}(c)$ is incident to $v$, color $c$ is not missing at $v$, so $\alpha(v) \neq c$. Since $c = f(e) \in \{\alpha(u), \alpha(v)\}$, we must have $\alpha(u) = c$ (so $c$ is missing at $u$, and in particular $e \in M'$).
  - Because $g \in \varphi^{-1}(c)$ is incident to $w$, color $c$ is not missing at $w$. In particular, $u \neq w$ (so $u, v, w$ are three distinct vertices), and $\alpha(w) \neq c$.
  - We claim $\deg_{G_c}(u) = 1$: $u$ is incident to $e \in f^{-1}(c)$, so no other edge of the matching $f^{-1}(c)$ touches $u$; and $c = \alpha(u)$ is missing at $u$, so no edge of $\varphi^{-1}(c)$ touches $u$.
  - We claim $\deg_{G_c}(w) = 1$: $w$ is incident to $g \in \varphi^{-1}(c)$, so no other edge of the matching $\varphi^{-1}(c)$ touches $w$. Suppose for contradiction that $w$ is incident to some edge $e' = \{w, z\} \in f^{-1}(c)$. Since $c = f(e') \in \{\alpha(w), \alpha(z)\}$ and $\alpha(w) \neq c$, we must have $\alpha(z) = c$, and hence $e' \in M'$ as well. Now $g = \{v, w\} \in \varphi^{-1}(c)$ joins $e = \{u, v\} \in M'$ and $e' = \{w, z\} \in M'$ with $\alpha(u) = \alpha(z) = c$, so by Step 3 there is an edge $h_g \in F$ connecting $e$ and $e'$ with $\gamma(h_g) = c$. Because $f(e) = f(e') = c$, this contradicts property (ii).

  Therefore $V(C) = \{u, v, w\}$ and $E(C) = \{\{u, v\}, \{v, w\}\}$, so $C \cong P_3$.

Hence every connected component of $G_c$ is isomorphic to $K_1$, $K_2$, or $P_3$. In particular, $G_c$ contains no induced $P_4$ and is therefore a cograph. This proves that $\Pi = \{E'_1, \dots, E'_\Delta\}$ is a cograph $\Delta$-partition (and thus a cograph $\Delta$-decomposition) of $G$.

### Step 6: Running time

Given a proper $(\Delta+1)$-edge-coloring $\varphi$ of $G$, store the color incident to each vertex in an array of lists/hash-or-bucketed table (specifically, finding one missing color $\alpha(v) \in \{1, \dots, \Delta\}$ for each $v \in V(M)$ takes $O(\deg_G(v))$ time using a single shared boolean array of length $\Delta$ cleared after scanning $v$'s incident edges, totaling $O(|V| + |E|)$ time). Constructing $M_0, M'$ and assigning $f$ on $M_0$ takes $O(|E|)$ time. Building $(H, \gamma)$ iterates once over each $g = \{y, z\} \in E \setminus M$ and looks up the unique incident edge of $M'$ (if any) at $y$ and $z$ in $O(1)$ time, taking $O(|E|)$ time. Traversing the components of $H$ (isolated vertices, paths, and cycles) and outputting $E'_1, \dots, E'_\Delta$ takes $O(|V| + |E|)$ time. Combined with the Misra–Gries $O(|V||E|)$ $(\Delta+1)$-edge-coloring algorithm, the entire construction runs in $O(|V||E|)$ time. $\square$

---

## Verification

See [verify.py](verify.py) (zero-float exact integer arithmetic only), which implements Misra–Gries $(\Delta+1)$-edge-coloring and Steps 1–5 from scratch and independently verifies:
1. All $71$ nonempty labeled simple graphs on $n \in \{2, 3, 4\}$ vertices (plus the degenerate $\Delta = 0$ case), and $20$ named/Class-2/structured graphs ($C_5, C_7, C_9, C_{11}, K_3, K_5, K_7, K_9$, Petersen, Tietze, wheels $W_4$–$W_8$, $K_7-e$, $K_9-2K_2$, $Q_4$, $K_2$, $3K_2$).
2. Adversarial synthetic $(\Delta+1)$-colorings explicitly forcing isolated vertices, paths, $2$-cycles (parallel edges), odd cycles ($r = 3, 5, 7$), even cycles ($r = 4, 6$), $M_0$ edges, unused-color Case 1, and $\Delta = 1$.
3. $500$ deterministic random graphs colored by Misra–Gries and $500$ deterministic random synthetic $(\Delta+1)$-colorings.
4. Negative/corrupted-partition rejections (induced $P_4$, overlap, missing edge, wrong cardinality, empty class).
