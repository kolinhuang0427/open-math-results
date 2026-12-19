# Exact Min-Max Characterization and Linear-Time Algorithm for Subdegeneracy

**Problem.** Given a finite simple undirected graph $G = (V, E)$ and a subset $F \subseteq V$, set $\overline{F} := V \setminus F$ and let $S'$ be the set of all linear orderings $\sigma$ of $V$ satisfying
$$\forall\, u, v \in \overline{F},\; \forall\, w \in F:\quad uv \in E \;\land\; vw \in E \;\land\; u <_\sigma v \implies w <_\sigma v. \tag{1}$$
For $v \in V$ and $\sigma \in S'$, write $\operatorname{pred}(v, \sigma) := |\{u \in N_G(v) : u <_\sigma v\}|$, where $N_G(v) := \{u \in V : uv \in E\}$. The *subdegeneracy* of $G$ relative to $F$ (Mühlenthaler–Wanka, PATAT 2014 / `arXiv:1507.02805v1`, Definition 3) is
$$\operatorname{subdeg}(F, G) := \min_{\sigma \in S'} \max_{v \in \overline{F}} \operatorname{pred}(v, \sigma),$$
with the convention $\max \emptyset = 0$. (Note that $S' \neq \emptyset$ since placing all of $F$ before all of $\overline{F}$ satisfies (1).)

---

## Main Theorem

For every finite simple undirected graph $G = (V, E)$ and every subset $F \subseteq V$, define
$$\mu(F, G) := \begin{cases}
0 & \text{if } E(G[\overline{F}]) = \emptyset, \\[4pt]
\displaystyle\max_{\substack{R \subseteq \overline{F} \\ E(G[R]) \neq \emptyset}}\; \min_{v \in R} d_{G[F \cup R]}(v) & \text{otherwise,}
\end{cases}$$
where $d_H(v)$ denotes the degree of $v$ in the subgraph $H$.

**Theorem.** For every finite simple undirected graph $G = (V, E)$ and every $F \subseteq V$:
1. *(Exact min-max equality)* $\operatorname{subdeg}(F, G) = \mu(F, G)$.
2. *(Equivalence with the 2-step `VertexElimination` heuristic)* Let $\ell = |\overline{F}|$, and let $v_1, \dots, v_\ell$ be any output of `VertexElimination` (`1507.02805v1`, Algorithm 2): setting $G_\ell := G$ and $R_\ell := \overline{F}$, for $i = \ell, \ell - 1, \dots, 1$ choose any $v_i \in \arg\min_{v \in R_i} d_{G_i}(v)$ and set $R_{i-1} := R_i \setminus \{v_i\}$ and $G_{i-1} := G_i - v_i = G[F \cup R_{i-1}]$. Let $p \in \{0, \dots, \ell\}$ be the largest index such that $R_p := \{v_1, \dots, v_p\}$ is an independent set in $G$ (with $R_0 = \emptyset$). Then the ordering
   $$\sigma^* := (v_1, \dots, v_p,\; F,\; v_{p+1}, \dots, v_\ell)$$
   (with vertices of $F$ ordered arbitrarily) belongs to $S'$ and achieves
   $$\max_{v \in \overline{F}} \operatorname{pred}(v, \sigma^*) = \operatorname{subdeg}(F, G) = \mu(F, G),$$
   regardless of tie-breaking in `VertexElimination`.
3. *(Linear-time complexity)* Both $\operatorname{subdeg}(F, G)$ and an optimal witness ordering $\sigma^* \in S'$ can be computed in $O(|V| + |E|)$ time.

*(Remark on equivalent non-induced formulation.)* For any subgraph $H$ satisfying $G[F] \subseteq H \subseteq G$ and $E(H - F) \neq \emptyset$, setting $R := V(H) \setminus F$ gives $E(G[R]) \neq \emptyset$ and $d_{G[F \cup R]}(v) \ge d_H(v)$ for all $v \in R$, so $\mu(F, G)$ also equals $\max\{\min_{v \in V(H)\setminus F} d_H(v) : G[F] \subseteq H \subseteq G,\, E(H - F) \neq \emptyset\}$ (or $0$ if $E(G[\overline{F}]) = \emptyset$). Moreover, for every $k \in \mathbb{Z}_{\ge 0}$, $\operatorname{subdeg}(F, G) \le k$ holds if and only if the unique inclusion-maximal subset $H_k \subseteq \overline{F}$ with $\min_{v \in H_k} d_{G[F \cup H_k]}(v) > k$ is an independent set in $G$ (which automatically implies $H_k \subseteq \{v \in \overline{F} : N_G(v) \cap F \neq \emptyset\}$ since $d_{G[F \cup H_k]}(v) > k \ge 0$ and $d_{G[H_k]}(v) = 0$).

---

## Proof

### Part 1: Lower bound $\operatorname{subdeg}(F, G) \ge \mu(F, G)$

If $E(G[\overline{F}]) = \emptyset$ (including $\overline{F} = \emptyset$), then $\mu(F, G) = 0 \le \operatorname{pred}(v, \sigma)$ for all $v \in \overline{F}$ and $\sigma \in S'$, so $\operatorname{subdeg}(F, G) \ge 0 = \mu(F, G)$.

Now assume $E(G[\overline{F}]) \neq \emptyset$. Fix any ordering $\sigma \in S'$ and any subset $R \subseteq \overline{F}$ with $E(G[R]) \neq \emptyset$. Let
$$R_{\mathrm{ne}} := \{v \in R : d_{G[R]}(v) \ge 1\}$$
be the set of non-isolated vertices of $G[R]$. Since $E(G[R]) \neq \emptyset$, the set $R_{\mathrm{ne}}$ is nonempty. Let $v^* := \max_\sigma R_{\mathrm{ne}}$ be the last vertex of $R_{\mathrm{ne}}$ in $\sigma$.

We claim that every neighbor $x \in N_G(v^*) \cap (F \cup R)$ satisfies $x <_\sigma v^*$:
- If $x \in R$: since $x$ is adjacent to $v^*$ in $G[R]$, we have $d_{G[R]}(x) \ge 1$, so $x \in R_{\mathrm{ne}}$. Since $G$ is simple, $x \neq v^*$; by choice of $v^* = \max_\sigma R_{\mathrm{ne}}$, we get $x <_\sigma v^*$.
- If $x \in F$: because $v^* \in R_{\mathrm{ne}}$, there exists at least one neighbor $u \in N_G(v^*) \cap R \subseteq \overline{F}$. By the first bullet, $u <_\sigma v^*$. Applying constraint (1) to $u, v^* \in \overline{F}$ and $x \in F$ (with $uv^* \in E$ and $v^*x \in E$) yields $x <_\sigma v^*$.

Since $F$ and $R$ are disjoint (as $R \subseteq \overline{F}$), it follows that
$$\max_{v \in \overline{F}} \operatorname{pred}(v, \sigma) \ge \operatorname{pred}(v^*, \sigma) \ge |N_G(v^*) \cap (F \cup R)| = d_{G[F \cup R]}(v^*) \ge \min_{v \in R} d_{G[F \cup R]}(v).$$
Taking the maximum over all $R \subseteq \overline{F}$ with $E(G[R]) \neq \emptyset$ and the minimum over all $\sigma \in S'$ yields $\operatorname{subdeg}(F, G) \ge \mu(F, G)$.

---

### Part 2: Upper bound $\operatorname{subdeg}(F, G) \le \mu(F, G)$ and optimality of $\sigma^*$

Let $\ell = |\overline{F}|$, let $v_1, \dots, v_\ell$ be any output of `VertexElimination`, let $R_i = \{v_1, \dots, v_i\}$ and $G_i = G[F \cup R_i]$ for $0 \le i \le \ell$ (with $R_0 = \emptyset$), and let $p \in \{0, \dots, \ell\}$ be the largest index such that $R_p$ is an independent set in $G$. (Since $R_0 = \emptyset$ is independent, $p$ is well-defined.) Form
$$\sigma^* := (v_1, \dots, v_p,\; F,\; v_{p+1}, \dots, v_\ell).$$

**Feasibility ($\sigma^* \in S'$).** Let $u, v \in \overline{F}$ and $w \in F$ satisfy $uv \in E$, $vw \in E$, and $u <_{\sigma^*} v$. We cannot have $v \in R_p$: otherwise $u <_{\sigma^*} v$ would force $u \in R_p$ (as $R_p$ is a prefix of $\sigma^*$), contradicting that $R_p$ is an independent set since $uv \in E$. Hence $v \in \{v_{p+1}, \dots, v_\ell\}$, which follows all of $F$ in $\sigma^*$, so $w <_{\sigma^*} v$. Therefore $\sigma^* \in S'$.

**Optimality bound.** First observe that if $v_i \in R_p$ (i.e., $1 \le i \le p$), then every vertex preceding $v_i$ in $\sigma^*$ lies in $R_p$, which contains no edges of $G$; thus $\operatorname{pred}(v_i, \sigma^*) = 0$.

- If $p = \ell$, then $R_\ell = \overline{F}$ is an independent set, so $E(G[\overline{F}]) = \emptyset$, $\mu(F, G) = 0$, and $\max_{v \in \overline{F}} \operatorname{pred}(v, \sigma^*) = 0 = \mu(F, G)$ (including the case $\ell = 0$, where the maximum is $0$ by convention).
- If $p < \ell$, then for every $i \in \{p + 1, \dots, \ell\}$, the set of vertices preceding $v_i$ in $\sigma^*$ is precisely $F \cup \{v_1, \dots, v_{i-1}\} = V(G_i) \setminus \{v_i\}$. By the greedy choice of $v_i$ in `VertexElimination`,
  $$\operatorname{pred}(v_i, \sigma^*) = |N_G(v_i) \cap (V(G_i) \setminus \{v_i\})| = d_{G_i}(v_i) = \min_{v \in R_i} d_{G[F \cup R_i]}(v).$$
  Moreover, since $i \ge p + 1$, we have $R_{p+1} \subseteq R_i \subseteq \overline{F}$. By maximality of $p$, $R_{p+1}$ is not an independent set in $G$, so $E(G[R_i]) \neq \emptyset$. Therefore $R_i$ is eligible in the definition of $\mu(F, G)$, giving
  $$\operatorname{pred}(v_i, \sigma^*) = \min_{v \in R_i} d_{G[F \cup R_i]}(v) \le \mu(F, G).$$
  Combined with $\operatorname{pred}(v_i, \sigma^*) = 0 \le \mu(F, G)$ for $1 \le i \le p$, we obtain $\max_{v \in \overline{F}} \operatorname{pred}(v, \sigma^*) \le \mu(F, G)$.

Combining Parts 1 and 2 gives
$$\mu(F, G) \le \operatorname{subdeg}(F, G) \le \max_{v \in \overline{F}} \operatorname{pred}(v, \sigma^*) \le \mu(F, G),$$
so equality holds throughout for every execution (and every tie-breaking choice) of `VertexElimination`.

---

### Part 3: $O(|V| + |E|)$ algorithm

Let $n = |V|$ and $m = |E|$.

1. **Initialization ($O(n + m)$).** Mark membership in $F$ via a boolean array. For each $v \in \overline{F}$, compute its current degree $\mathrm{deg}[v] := d_G(v)$ (counting neighbors in both $F$ and $\overline{F}$) and its internal degree $\mathrm{indeg}[v] := d_{G[\overline{F}]}(v)$. Set `rem_edges` $:= \frac{1}{2} \sum_{v \in \overline{F}} \mathrm{indeg}[v] = |E(G[\overline{F}])|$. Insert all $v \in \overline{F}$ into a bucket queue (an array of doubly linked lists `B[0..n-1]`, plus a pointer `pos[v]` for $O(1)$ removal/reinsertion, as in Matula–Beck 1983), and set `min_deg := 0`.
2. **Elimination loop ($O(n + m)$ total).** Initialize `ans := 0` and an empty list `order`. Repeat for $i = \ell, \ell - 1, \dots, 1$:
   - Advance `min_deg` upward until `B[min_deg]` is nonempty. Pop any vertex $v$ from `B[min_deg]`.
   - If `rem_edges > 0`, update `ans := max(ans, min_deg)`.
   - Record whether `rem_edges == 0` at the moment $v$ is popped (equivalently, record $p := \max(\{0\} \cup \{i : \text{rem\_edges} = 0 \text{ before step } i\})$ — note that since `rem_edges` is monotonically non-increasing as vertices are deleted, `rem_edges == 0` holds before step $i$ if and only if $R_i$ is an independent set, i.e., if and only if $i \le p$).
   - Append $v$ to `order` (so after the loop, reversing `order` gives $v_1, \dots, v_\ell$).
   - Remove $v$ from $R$: set `rem_edges -= indeg[v]`. For every currently remaining neighbor $u \in N_G(v) \cap R$, decrement `indeg[u]` by $1$ and decrement `deg[u]` by $1$, moving $u$ from `B[deg[u]+1]` to `B[deg[u]]` in $O(1)$ time, and update `min_deg = min(min_deg, deg[u])`.
3. **Output ($O(n)$).** Reverse `order` to obtain $v_1, \dots, v_\ell$, output $\sigma^* = (v_1, \dots, v_p, F, v_{p+1}, \dots, v_\ell)$ and value `ans`.

**Running time.** Each vertex $v \in \overline{F}$ is inserted once and popped once; each edge is scanned at most twice during initialization and at most once during deletion (when its first endpoint in $\overline{F}$ is popped). Each bucket-decrement lowers `min_deg` by at most $1$ and happens at most $m$ times, so the total number of increments of `min_deg` is at most $n + m$. Hence total time and space are $O(n + m)$.

---

## Relation to Special Cases and $\lambda(F, G)$

- When $F = \emptyset$, $\operatorname{subdeg}(\emptyset, G) = \mu(\emptyset, G) = \operatorname{deg}(G)$ (the ordinary graph degeneracy, since a graph has a nonempty subgraph of minimum degree $\ge k$ for $k \ge 1$ iff it has a subgraph with at least one edge and minimum degree $\ge k$).
- The paper's restricted parameter $\lambda(F, G) = \min_{\sigma \in \tilde{S}} \max_{v \in \overline{F}} \operatorname{pred}(v, \sigma)$ (`1507.02805v1`, Theorem 5, where all of $F$ precedes $\overline{F}$) satisfies $\operatorname{subdeg}(F, G) \le \lambda(F, G)$, and the inequality can be strict even when $E(G[\overline{F}]) \neq \emptyset$. For example, let $F = \{w_1, w_2, w_3, w_4\}$ and $\overline{F} = \{a, x, y\}$ with edges $\{aw_1, aw_2, aw_3, aw_4, xy, xw_1, yw_1\}$: then $\lambda(F, G) = 4$ (forced by $d_G(a) = 4$), whereas $\sigma^* = (a, w_1, w_2, w_3, w_4, x, y) \in S'$ yields $\operatorname{subdeg}(F, G) = \mu(F, G) = 2$ (witnessed by $R = \{x, y\}$).
- In `1507.02805v1` (`03_connectedness.tex` L495-512), the authors explicitly described the two-step procedure of running `VertexElimination` and moving the longest independent prefix $v_1, \dots, v_p$ before $F$ as a heuristic. Our Theorem shows that this exact procedure is always optimal.

---

## Note on Edge Cases and Conventions

- **Simple graphs:** Definition 1 (`02_background.tex` L19) defines conflict graphs as simple undirected graphs ($L \subseteq \{\{u, v\} \mid u, v \in E\}$). The proof assumes $G$ is simple and finite (if self-loops existed, $u = v$ would require care).
- **Empty $\overline{F}$ ($F = V$):** Both $\operatorname{subdeg}(V, G)$ and $\mu(V, G)$ are $0$ under the standard convention $\max \emptyset = 0$, and the algorithm returns `ans = 0` and any ordering of $F$.
- **Independent $\overline{F}$ ($E(G[\overline{F}]) = \emptyset$):** Every ordering with $\overline{F}$ before $F$ belongs to $S'$ and yields $\operatorname{pred}(v, \sigma) = 0$ for all $v \in \overline{F}$, matching $\mu(F, G) = 0$ and `ans = 0`.
- **Disconnected graphs / vertices with $N_G(v) \cap F = \emptyset$:** Handled directly without modification; if $R$ contains a vertex $v$ with $N_G(v) \cap F = \emptyset$ and $d_{G[R]}(v) = 0$, $v$ is excluded from $R_{\mathrm{ne}}$ in Part 1, and in Part 2 any such vertex remaining in $R_p$ is independent from all of $R_p$ so has $\operatorname{pred}(v, \sigma^*) = 0$.
