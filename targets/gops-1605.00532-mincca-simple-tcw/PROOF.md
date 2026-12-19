# Proof: $\mathrm{MinCCA}$ Is $\mathsf{W}[1]$-Hard on Simple Graphs Parameterized by Tree-Cutwidth

**Problem resolved:** Didem Gözüpek, Sibel Özkan, Christophe Paul, Ignasi Sau, and Mordechai Shalom, *"Parameterized Complexity of the $\mathrm{MinCCA}$ Problem on Graphs of Bounded Decomposability"*, `arXiv:1605.00532v1` (*WG 2016*, LNCS 9941:195–206), §Conclusion (`conclusion.tex` L3):

> *"While we were not able to prove this $\mathsf{W}[1]$-hardness result on graphs without multiple edges, we believe that it is indeed the case."*

We adopt the exact definitions of $\mathrm{MinCCA}$ and tree-cutwidth from `preliminaries.tex` L23–30 and L65–79 of `arXiv:1605.00532v1`. In particular, a $\mathrm{MinCCA}$ instance is a tuple $(H, X, \chi, r, \mathrm{cc})$ where $H$ is an undirected graph (here **simple**: no self-loops and no parallel edges), $r \in V(H)$ is a root vertex, $\chi : E(H) \to X$ is an edge coloring, and $\mathrm{cc} : X^2 \to \mathbb{N}_0$ satisfies $\mathrm{cc}(x_1, x_2) = \mathrm{cc}(x_2, x_1)$ and $\mathrm{cc}(x, x) = 0$ for all $x, x_1, x_2 \in X$. For a spanning tree $T$ of $H$, set $\mathrm{prev}_T(e) := e$ for every edge $e \in E(T)$ incident to $r$, and otherwise let $\mathrm{prev}_T(e)$ be the edge immediately preceding $e$ on the unique path in $T$ from $r$ to $e$. The changeover cost is
$$\mathrm{cc}(T, r) := \sum_{e \in E(T)} \mathrm{cc}(\chi(\mathrm{prev}_T(e)), \chi(e)).$$

For a tree-cut decomposition $(\mathcal{T}, \mathcal{X})$ of $H$ with rooted tree $\mathcal{T}$ and near-partition $\mathcal{X} = \{X_t : t \in V(\mathcal{T})\}$ of $V(H)$, let $Y_t$ be the union of $X_{t'}$ over $t'$ in the subtree of $\mathcal{T}$ rooted at $t$, let $\mathrm{cut}(t) = \delta_H(Y_t)$, and let $\mathrm{adh}(t) = |\mathrm{cut}(t)|$. The torso $H_t$ of $t$ is obtained by contracting each child subtree $Y_{t_i}$ (and $Y_0 = V(H) \setminus (X_t \cup \bigcup_i Y_{t_i})$) to a single vertex $y_i$ (retaining parallel edges), deleting every $y_i$ of degree $1$ with its incident edge, and suppressing every $y_i$ of degree $2$ that has $2$ distinct neighbors by deleting $y_i$ and adding an edge between its two neighbors. The torso size is $\mathrm{tor}(t) = |V(H_t)|$, and $\mathrm{tcw}(H) = \min_{(\mathcal{T}, \mathcal{X})} \max_{t \in V(\mathcal{T})} \{\mathrm{adh}(t), \mathrm{tor}(t)\}$.

*(Note: Under the alternative convention that defines $\mathrm{tor}(t)$ as $|V(\bar{H}_t)|$ where the 3-center $\bar{H}_t$ additionally suppresses vertices $y_i$ of degree $2$ with $2$ parallel edges to a single neighbor, $\mathrm{tor}(t)$ can only decrease, so our bound $\mathrm{tcw}(H) \le k + 1$ holds under both conventions.)*

---

## Main Theorem

**Theorem.** *$\mathrm{MinCCA}$ restricted to **simple** bipartite graphs of average degree less than $4$ and symmetric $\{0, 1\}$-valued changeover costs (satisfying $\mathrm{cc}(x, x) = 0$) is $\mathsf{W}[1]$-hard when parameterized by the tree-cutwidth $\mathrm{tcw}(H)$. In fact, there is a polynomial-time parameterized reduction from $\textsc{Multicolored $k$-Clique}$ producing an equivalent simple instance $(H, X, \chi, r, \mathrm{cc})$ with $\mathrm{tcw}(H) \le k + 1$. Consequently, assuming $\mathsf{ETH}$, $\mathrm{MinCCA}$ on simple graphs cannot be solved in $f(\mathrm{tcw}) \cdot |V(H)|^{o(\mathrm{tcw})}$ time for any computable function $f$.*

*(Remark: The same reduction works verbatim if directed $\mathrm{cc}(e_1, e_2)$ or directed arborescences are used, and improves the tree-cutwidth bound from $\binom{k}{2} + 1$ in Theorem 2 of `arXiv:1605.00532v1` to $k + 1$.)*

---

## Proof

Let $(G, c, k)$ be an instance of $\textsc{Multicolored $k$-Clique}$ with color classes $V(G) = V_1 \sqcup V_2 \sqcup \dots \sqcup V_k$, where $c(v) = i$ for all $v \in V_i$. If $k = 0$, return a trivial yes-instance; if some $V_i = \emptyset$, return a trivial no-instance (e.g., a 3-vertex path $r - u - v$ with distinct edge colors and $\mathrm{cc}(c_1, c_2) = 1$, target cost $0$). Assume henceforth that $k \ge 1$ and $|V_i| \ge 1$ for every $i \in \{1, \dots, k\}$. (We may assume without loss of generality that $G$ is simple; parallel edges or self-loops do not affect multicolored $k$-cliques, and we only inspect whether $\{a, b\} \in E(G)$ for $a \in V_i, b \in V_j$ with $i < j$.)

### 1. Construction of $(H, X, \chi, r, \mathrm{cc})$

Define the undirected graph $H = (V(H), E(H))$ as follows:
1. **Core vertices:** $S := \{s_0, s_1, \dots, s_k\}$ ($k + 1$ distinct vertices), with root $r := s_0$.
2. **Choice vertices ($W$):** For each $i \in \{1, \dots, k\}$ and each $v \in V_i$, add a fresh vertex $w_{i, v}$ and two edges
   $$\ell_{i, v} := \{s_{i-1}, w_{i, v}\}, \qquad r_{i, v} := \{w_{i, v}, s_i\}.$$
3. **Non-edge checker vertices ($Z$):** For each pair $1 \le i < j \le k$ and each ordered pair $(a, b) \in V_i \times V_j$ such that $\{a, b\} \notin E(G)$, add a fresh vertex $z_{i, j, a, b}$ and two edges
   $$f^{(1)}_{i, j, a, b} := \{s_i, z_{i, j, a, b}\}, \qquad f^{(2)}_{i, j, a, b} := \{s_j, z_{i, j, a, b}\}.$$

Set $V(H) := S \sqcup W \sqcup Z$ and $E(H) := \{\ell_{i,v}, r_{i,v}\} \cup \{f^{(1)}_{i,j,a,b}, f^{(2)}_{i,j,a,b}\}$.

**Coloring and changeover costs:** Assign a distinct color to every edge: $X := E(H)$ with $\chi(e) := e$. Define $\mathrm{cc} : X^2 \to \{0, 1\}$ symmetrically as follows:
- Set $\mathrm{cc}(e, e) := 0$ for all $e \in E(H)$.
- For distinct $e, e' \in E(H)$, set $\mathrm{cc}(e, e') = \mathrm{cc}(e', e) := 0$ if and only if the unordered pair $\{e, e'\}$ belongs to one of the following four families:
  1. **(Choice traversal)** $\{\ell_{i, v}, r_{i, v}\}$ for some $i \in [k]$ and $v \in V_i$;
  2. **(Spine handoff)** $\{r_{i, u}, \ell_{i+1, v}\}$ for some $i \in [k - 1]$, $u \in V_i$, and $v \in V_{i+1}$;
  3. **(Non-edge left check)** $\{r_{i, v}, f^{(1)}_{i, j, a, b}\}$ for some $1 \le i < j \le k$, non-edge $(a, b) \in (V_i \times V_j) \setminus E(G)$, and $v \in V_i \setminus \{a\}$;
  4. **(Non-edge right check)** $\{r_{j, v'}, f^{(2)}_{i, j, a, b}\}$ for some $1 \le i < j \le k$, non-edge $(a, b) \in (V_i \times V_j) \setminus E(G)$, and $v' \in V_j \setminus \{b\}$.
- For all other pairs of distinct edges, set $\mathrm{cc}(e, e') := 1$.

Finally, set the target changeover cost budget to $B := 0$.

Clearly $\mathrm{cc}$ is symmetric, $\{0, 1\}$-valued, and satisfies $\mathrm{cc}(e, e) = 0$ for all $e \in X$. Moreover, $|V(H)| = (k + 1) + |V(G)| + |Z| \le k + 1 + n + \binom{n}{2}$ and $|E(H)| = 2(|V(G)| + |Z|)$, where $n = |V(G)|$, so the construction runs in polynomial time in $|V(G)|$.

*(Note: The instance is connected because each $V_i \neq \emptyset$ implies $s_{i-1} - w_{i,v} - s_i$ connects $S$, and every vertex in $W \cup Z$ has two neighbors in $S$.)*

---

### 2. Structural Properties: Simplicity, Average Degree, and Tree-Cutwidth

**Claim 1 (Simple, bipartite, average degree $< 4$).**
$H$ is a simple bipartite graph with average degree strictly less than $4$.

*Proof.* Every edge joins a vertex of $S$ to a vertex of $W \cup Z$, so $H$ is bipartite and has no self-loops. Each vertex $u \in W \cup Z$ has degree $2$, and its two neighbors in $S$ are distinct (for $w_{i, v}$ they are $s_{i-1} \neq s_i$; for $z_{i, j, a, b}$ they are $s_i \neq s_j$). Because no two distinct vertices in $W \cup Z$ share the same incident edge, $H$ has no parallel edges; hence $H$ is simple. Finally, $|E(H)| = 2(|W| + |Z|) < 2|V(H)|$, so the average degree is $2|E(H)|/|V(H)| < 4$. $\square$

**Claim 2 (Tree-cutwidth bound).**
$\mathrm{tcw}(H) \le k + 1$.

*Proof.* Let $\mathcal{T}$ be the star rooted at center node $t_0$ with one leaf node $t_u$ for each $u \in W \cup Z$. Define $\mathcal{X}$ by setting $X_{t_0} := S$ and $X_{t_u} := \{u\}$ for each $u \in W \cup Z$. This is a valid partition of $V(H)$.
- **At center $t_0$:** $Y_{t_0} = V(H)$, so $\mathrm{cut}(t_0) = \emptyset$ and $\mathrm{adh}(t_0) = 0 \le k + 1$. For each leaf child $t_u$, $Y_{t_u} = \{u\}$ has degree $2$ in $H$ with **two distinct** neighbors in $X_{t_0} = S$ (Claim 1). Hence when forming the torso $H_{t_0}$, contracting $Y_{t_u}$ to $y_u$ leaves $y_u$ with degree $2$ and $2$ distinct neighbors, so every $y_u$ is suppressed. Thus $V(H_{t_0}) = X_{t_0} = S$, giving $\mathrm{tor}(t_0) = |S| = k + 1$.
- **At each leaf $t_u$ ($u \in W \cup Z$):** $Y_{t_u} = \{u\}$, so $\mathrm{cut}(t_u) = \delta_H(u)$ and $\mathrm{adh}(t_u) = \deg_H(u) = 2 \le k + 1$ (since $k \ge 1$). Contracting $Y_0 = V(H) \setminus \{u\}$ yields a single vertex $y_0$, so $|V(H_{t_u})| \le |\{u, y_0\}| = 2 \le k + 1$.

Therefore, $\mathrm{tcw}(H) \le \max_{t \in V(\mathcal{T})} \{\mathrm{adh}(t), \mathrm{tor}(t)\} = k + 1$. $\square$

*(Remark: Even for $k \ge 2$, $\mathrm{tcw}(H) = k + 1$ is bounded by a linear function of $k$; the $\mathsf{ETH}$ lower bound follows directly because $\textsc{Multicolored $k$-Clique}$ admits no $f(k) \cdot n^{o(k)}$-time algorithm unless $\mathsf{ETH}$ fails, and $|V(H)| = O(n^2)$ implies any $f(\mathrm{tcw}) \cdot |V(H)|^{o(\mathrm{tcw})}$-time algorithm would solve $\textsc{Multicolored $k$-Clique}$ in $f(k+1) \cdot n^{o(k)}$ time.)*

---

### 3. Correctness

**Claim 3.** *$H$ has a spanning tree $T$ with $\mathrm{cc}(T, r) = 0$ if and only if $G$ has a multicolored $k$-clique.*

*Proof.*

**($\Leftarrow$) Completeness.** Suppose $\{v_1, \dots, v_k\}$ is a multicolored $k$-clique in $G$ with $v_i \in V_i$ for each $i \in [k]$. Construct an edge set $E(T) \subseteq E(H)$ by including:
- (a) Both edges $\ell_{i, v_i}$ and $r_{i, v_i}$ for every $i \in [k]$;
- (b) The edge $\ell_{i, v}$ for every $i \in [k]$ and every $v \in V_i \setminus \{v_i\}$;
- (c) For each $1 \le i < j \le k$ and each $(a, b) \in (V_i \times V_j) \setminus E(G)$: since $\{v_i, v_j\} \in E(G)$, we have $(v_i, v_j) \neq (a, b)$, so either $v_i \neq a$ or $v_j \neq b$. If $v_i \neq a$, include $f^{(1)}_{i, j, a, b}$; otherwise ($v_i = a$ and $v_j \neq b$), include $f^{(2)}_{i, j, a, b}$.

First, $T = (V(H), E(T))$ is a spanning tree of $H$: the edges in (a) form the simple path
$$Q = \bigl(s_0, w_{1, v_1}, s_1, w_{2, v_2}, s_2, \dots, w_{k, v_k}, s_k\bigr)$$
spanning $S \cup \{w_{i, v_i} : i \in [k]\}$; each edge in (b) attaches a remaining vertex $w_{i, v}$ ($v \neq v_i$) as a leaf to $s_{i-1} \in V(Q)$; and each edge in (c) attaches a vertex $z_{i, j, a, b}$ as a leaf to either $s_i \in V(Q)$ or $s_j \in V(Q)$. Hence $T$ is connected and acyclic, spanning all of $V(H)$.

Second, check $\mathrm{cc}(\mathrm{prev}_T(e), e) = 0$ for every $e \in E(T)$ (recalling that the root is $r = s_0$):
- For $e = \ell_{1, v}$ ($v \in V_1$): $e$ is incident to $r = s_0$, so $\mathrm{prev}_T(e) = e$ and $\mathrm{cc}(e, e) = 0$.
- For $e = \ell_{i, v}$ ($2 \le i \le k$, $v \in V_i$): its endpoint closer to $r$ is $s_{i-1}$, whose unique path from $r$ in $T$ ends with $r_{i-1, v_{i-1}}$. Thus $\mathrm{prev}_T(e) = r_{i-1, v_{i-1}}$, and $\mathrm{cc}(r_{i-1, v_{i-1}}, \ell_{i, v}) = 0$ by family (2).
- For $e = r_{i, v_i}$ ($i \in [k]$): its endpoint closer to $r$ is $w_{i, v_i}$, whose parent edge is $\ell_{i, v_i}$. Thus $\mathrm{prev}_T(e) = \ell_{i, v_i}$, and $\mathrm{cc}(\ell_{i, v_i}, r_{i, v_i}) = 0$ by family (1).
- For $e = f^{(1)}_{i, j, a, b} \in E(T)$: by construction $v_i \neq a$, and since $i \ge 1$ we have $s_i \neq r$ with $\mathrm{prev}_T(e) = r_{i, v_i}$. Thus $\mathrm{cc}(r_{i, v_i}, f^{(1)}_{i, j, a, b}) = 0$ by family (3).
- For $e = f^{(2)}_{i, j, a, b} \in E(T)$: by construction $v_j \neq b$, and since $j > i \ge 1$ we have $s_j \neq r$ with $\mathrm{prev}_T(e) = r_{j, v_j}$. Thus $\mathrm{cc}(r_{j, v_j}, f^{(2)}_{i, j, a, b}) = 0$ by family (4).

Therefore $\mathrm{cc}(T, r) = 0$.

**($\Rightarrow$) Soundness.** Conversely, let $T$ be any spanning tree of $H$ with $\mathrm{cc}(T, r) = 0$. Because $\mathrm{cc}$ is nonnegative, $\mathrm{cc}(\mathrm{prev}_T(e), e) = 0$ for every $e \in E(T)$.

*Step 1: Every $z \in Z$ is a leaf of $T$.*
Let $z = z_{i, j, a, b} \in Z$. Since $\deg_H(z) = 2$ and $z \neq r$, if $\deg_T(z) = 2$ then $T$ contains both incident edges $f^{(1)} = f^{(1)}_{i, j, a, b}$ and $f^{(2)} = f^{(2)}_{i, j, a, b}$, one of which is the parent edge of the other at $z$. That transition incurs cost $\mathrm{cc}(f^{(1)}, f^{(2)}) = \mathrm{cc}(f^{(2)}, f^{(1)}) = 1 > 0$ (since $\{f^{(1)}, f^{(2)}\}$ belongs to none of families (1)–(4)), contradicting $\mathrm{cc}(T, r) = 0$. Since $T$ is connected and $|V(H)| \ge 3$, every vertex has degree at least $1$ in $T$, so $\deg_T(z) = 1$.

*Step 2: Unique parent edges at $s_1, \dots, s_k$.*
Let $H^* := H - Z$ and $T^* := T - Z$. By Step 1, every vertex of $Z$ is a leaf of $T$, so $T^*$ is a spanning tree of $H^*$. Consider the unique path $Q$ in $T^*$ from $r = s_0$ to $s_k$.

For each $i \in \{1, \dots, k - 1\}$, in the graph $H^* - s_i$ there is no edge between
$$L_i := \{s_0, \dots, s_{i-1}\} \cup \{w_{m, v} : 1 \le m \le i,\, v \in V_m\}$$
and
$$R_i := \{s_{i+1}, \dots, s_k\} \cup \{w_{m, v} : i + 1 \le m \le k,\, v \in V_m\},$$
since $V(H^* - s_i) = L_i \sqcup R_i$ and the edges of $H^*$ only connect $w_{m, v}$ to $s_{m-1}$ and $s_m$. Because $s_0 \in L_i$ and $s_k \in R_i$, the path $Q$ must contain $s_i$, and the prefix of $Q$ from $s_0$ up to $s_i$ lies entirely in $L_i \cup \{s_i\}$. The only edges of $H^*$ between $L_i$ and $s_i$ are $\{r_{i, v} : v \in V_i\}$. For $i = k$, all edges of $H^*$ incident to $s_k$ are already $\{r_{k, v} : v \in V_k\}$.

In both cases ($1 \le i \le k$), since the unique path in $T$ from $r$ to $s_i$ coincides with the prefix of $Q$ from $r$ to $s_i$ (as $T^* \subseteq T$ is a tree containing both $r$ and $s_i$), the unique edge of $T$ on the path from $r$ to $s_i$ incident to $s_i$ is
$$e_i^* := r_{i, v_i} = \{w_{i, v_i}, s_i\}$$
for a unique vertex $v_i \in V_i$. Note that for every edge $e \in E(T) \setminus \{e_i^*\}$ incident to $s_i$, we have $\mathrm{prev}_T(e) = e_i^* = r_{i, v_i}$.

*Step 3: $\{v_1, \dots, v_k\}$ is a multicolored $k$-clique in $G$.*
Clearly $v_i \in V_i$ for each $i \in [k]$. Consider any $1 \le i < j \le k$, and suppose for contradiction that $\{v_i, v_j\} \notin E(G)$. Then the vertex $z := z_{i, j, v_i, v_j}$ belongs to $Z$. By Step 1, $\deg_T(z) = 1$, so $E(T)$ contains exactly one of $f^{(1)} := f^{(1)}_{i, j, v_i, v_j} = \{s_i, z\}$ or $f^{(2)} := f^{(2)}_{i, j, v_i, v_j} = \{s_j, z\}$.
- If $f^{(1)} \in E(T)$, then $f^{(1)} \neq r_{i, v_i}$ is incident to $s_i$, so $\mathrm{prev}_T(f^{(1)}) = r_{i, v_i}$ by Step 2. Hence $\mathrm{cc}(r_{i, v_i}, f^{(1)}) = 0$. However, $\{r_{i, v_i}, f^{(1)}_{i, j, v_i, v_j}\}$ does not belong to family (3) (since $v_i \notin V_i \setminus \{v_i\}$) nor to families (1), (2), or (4), so $\mathrm{cc}(r_{i, v_i}, f^{(1)}) = 1$, a contradiction.
- If $f^{(2)} \in E(T)$, then $f^{(2)} \neq r_{j, v_j}$ is incident to $s_j$, so $\mathrm{prev}_T(f^{(2)}) = r_{j, v_j}$ by Step 2. Hence $\mathrm{cc}(r_{j, v_j}, f^{(2)}) = 0$. However, $\{r_{j, v_j}, f^{(2)}_{i, j, v_i, v_j}\}$ does not belong to family (4) (since $v_j \notin V_j \setminus \{v_j\}$) nor to families (1), (2), or (3), so $\mathrm{cc}(r_{j, v_j}, f^{(2)}) = 1$, a contradiction.

Thus $\{v_i, v_j\} \in E(G)$ for all $1 \le i < j \le k$, so $\{v_1, \dots, v_k\}$ is a multicolored $k$-clique in $G$. $\square$

---

### 4. Conclusion

Since $\textsc{Multicolored $k$-Clique}$ is $\mathsf{W}[1]$-hard parameterized by $k$ (and admits no $f(k) \cdot n^{o(k)}$-time algorithm under $\mathsf{ETH}$), and the reduction runs in polynomial time producing a simple bipartite graph $H$ with average degree $< 4$, symmetric $\{0, 1\}$-valued changeover costs ($\mathrm{cc}(x, x) = 0$), and $\mathrm{tcw}(H) \le k + 1$, $\mathrm{MinCCA}$ is $\mathsf{W}[1]$-hard on simple graphs parameterized by tree-cutwidth (and admits no $f(\mathrm{tcw}) \cdot |V(H)|^{o(\mathrm{tcw})}$-time algorithm under $\mathsf{ETH}$). $\blacksquare$
