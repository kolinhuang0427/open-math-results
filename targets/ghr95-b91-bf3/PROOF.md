# Deterministic $\mathsf{NC}$ Algorithm for Blocking Flow in a Three-Layered Network (`GHR95 B.9.1` / `BF3`)

## Problem Statement (Verbatim from `GHR95 B.9.1`)

> **Primary source:** Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, *Limits to Parallel Computation: P-Completeness Theory* (Oxford University Press, 1995), Appendix B, Problem `B.9.1`: **Blocking Flow in a Three Layered Network (`BF3`)**; originally J. Cheriyan and S. N. Maheshwari, *"The parallel complexity of finding a blocking flow in a 3-layer network"*, *Information Processing Letters* 31(3):157–161 (1989).
>
> **Input:** A three layered network $G = (V, E)$ with each edge labeled with a capacity $c_i \ge 0$, and two distinguished vertices, source $s$ and sink $t$.
>
> **Problem:** Find a blocking flow.
>
> **Definitions:** A *three layered network* is one in which all source to sink paths have length three. A *blocking flow* is a flow in which every path from $s$ to $t$ has a *saturated edge* — an edge whose flow is equal to its capacity.

---

## Main Theorem

**Theorem 1 (`BF3` $\in \mathsf{NC}$).**
*Given any three-layered directed network $G = (V, E)$ on $n = |V|$ vertices and $m = |E|$ edges (allowing parallel edges) with nonnegative binary integer capacities $c(e) \in [0, 2^B)$ of bit-length at most $B$, an exact integral blocking flow $f : E \to \mathbb{Z}_{\ge 0}$ can be computed deterministically in $\mathsf{NC}$. Specifically, the algorithm runs in $O(\log^5 n)$ deterministic phases (independent of the capacity bit-length $B$), and is implementable by a logspace-uniform Boolean circuit family of depth $O(\log^8 n + \log^5 n \log B) \subseteq O(\log^8 N)$ and size $\mathrm{poly}(n, B) = \mathrm{poly}(N)$, where $N = \Theta((n + m)B)$ is the input bit-length (and on a deterministic CREW/EREW PRAM in $O(\log^7 n)$ word-operation time using $O(m \log n)$ processors, or $O(\log^8 n)$ Boolean depth). The same $\mathsf{NC}$ membership holds for nonnegative rational capacities given as $B$-bit integer fractions.*

---

## 1. Reduction to Canonical Three-Layered Bipartite Form

**Lemma 1 (Canonical 3-Layered Form).**
*In $O(\log m + \log B)$ parallel depth and $\mathrm{poly}(n, m, B)$ work, any three-layered network $G = (V, E, s, t, c)$ reduces to a simple 4-partite layered directed network*
$$V' = \{s\} \sqcup L_1 \sqcup L_2 \sqcup \{t\}, \qquad E' = (\{s\} \times L_1) \cup E_{12} \cup (L_2 \times \{t\})$$
*with $E_{12} \subseteq L_1 \times L_2$ and strictly positive integer capacities $a_u = c'(s, u) > 0$ ($u \in L_1$), $b_{u,v} = c'(u, v) > 0$ ($(u,v) \in E_{12}$), and $d_v = c'(v, t) > 0$ ($v \in L_2$), such that any integral blocking flow on $G'$ lifts in $O(\log m + \log B)$ depth to an integral blocking flow on $G$.*

*Proof.*
1. **Multigraph merging:** If $G$ contains parallel directed arcs between the same ordered pair $(x, y)$, sum their capacities in parallel ($O(\log m + \log B)$ depth) into a single arc $(x, y)$ of capacity $C(x, y) = \sum_{e \in E(x, y)} c(e)$ (whose bit-length is at most $B + \lceil \log_2 m \rceil$). Given any integral blocking flow $f'$ on the merged graph, split $f'(x, y)$ greedily along the original parallel arcs $e_1, \dots, e_q$ via prefix sums of their capacities: $f(e_r) = \max(0, \min(c(e_r), f'(x, y) - \sum_{i < r} c(e_i)))$. Then $0 \le f(e_r) \le c(e_r)$ and $\sum_r f(e_r) = f'(x, y)$. If $f'(x, y) = C(x, y)$, then every parallel arc $e_r$ is saturated ($f(e_r) = c(e_r)$); if $f'(x, y) < C(x, y)$, then every $s$-$t$ path in the merged graph using $(x, y)$ has another saturated edge, so every corresponding $s$-$t$ path using $e_r$ also has that saturated edge.
2. **Layer extraction:** Let $L_1 := \{u \in V \setminus \{s, t\} : (s, u) \in E,\; C(s, u) > 0\}$ and $L_2 := \{v \in V \setminus \{s, t\} : (v, t) \in E,\; C(v, t) > 0\}$. Because every $s$-$t$ path in $G$ has length $3$, $(s, t) \notin E$ (length $1$) and $L_1 \cap L_2 = \emptyset$ (any $w \in L_1 \cap L_2$ would yield a length-$2$ path $s \to w \to t$). Every simple $s$-$t$ path $s \to x_1 \to x_2 \to t$ in $G$ either contains a zero-capacity edge (already saturated by the zero flow) or satisfies $x_1 \in L_1$, $x_2 \in L_2$, and $(x_1, x_2) \in E_{12} := \{(u, v) \in E \cap (L_1 \times L_2) : C(u, v) > 0\}$. Setting $f'(e) = 0$ on all edges outside $(\{s\} \times L_1) \cup E_{12} \cup (L_2 \times \{t\})$ preserves flow conservation and blocks all $s$-$t$ paths. $\square$

If $E_{12} = \emptyset$, the zero flow is immediately blocking and we terminate. Otherwise, $s, t$, at least one $u \in L_1$, and at least one $v \in L_2$ are all distinct, so $n \ge 4$, $1 \le |L_1|, |L_2| \le n - 2$, and $1 \le |E_{12}| \le n^2$. Set
$$L := \lceil \log_2 n \rceil \ge 2, \qquad K := \lfloor \log_2 n \rfloor + 1 \ge 3.$$

Throughout the algorithm we maintain the accumulated flow $x_{u,v} \in \mathbb{Z}_{\ge 0}$, the residual capacities
$$a_u := c'(s, u) - \sum_v x_{u,v}, \qquad d_v := c'(v, t) - \sum_u x_{u,v}, \qquad b_{u,v} := c'(u, v) - x_{u,v},$$
and the set of **active edges**
$$E := \{(u, v) \in E_{12} : a_u > 0,\; d_v > 0,\; b_{u,v} > 0\}.$$
Every update pushes nonnegative integers $\Delta_{u,v} \ge 0$ satisfying $\Delta_{u,v} \le b_{u,v}$, $\sum_v \Delta_{u,v} \le a_u$, and $\sum_u \Delta_{u,v} \le d_v$, updates $x_{u,v} \leftarrow x_{u,v} + \Delta_{u,v}$ and subtracts from $a_u, d_v, b_{u,v}$, and removes all edges with $\min(a_u, d_v, b_{u,v}) = 0$. When $E = \emptyset$, every path $s \to u \to v \to t$ has at least one saturated edge, so $f(s, u) = \sum_v x_{u,v}$, $f(u, v) = x_{u,v}$, $f(v, t) = \sum_u x_{u,v}$ is an exact integral blocking flow.

**Key Structural Invariant (`Zero Partial Survivors`):**
Every single flow-push step of our algorithm (both initialization and every phase) satisfies:
$$\text{Every edge } (u, v) \in E \text{ with } \Delta_{u,v} > 0 \text{ is deleted immediately (i.e., } \min(a_u', d_v', b_{u,v}') = 0\text{).}$$
Consequently, for **every surviving edge** $(u, v) \in E'$:
$$b_{u,v}' = b_{u,v} \quad (\text{constant forever}), \qquad a_u' \le a_u, \qquad d_v' \le d_v.$$

---

## 2. Deterministic $\mathsf{NC}$ Subroutines

### 2.1 Deterministic Bipartite Eulerian Degree Halving

**Lemma 2 (Exact Bipartite Eulerian 2-Coloring & $t$-Step Halving).**
*Let $H = (U, W, E_H)$ be a bipartite graph with $m_H = |E_H| \le n^2$ edges.*
1. *In deterministic $\mathsf{NC}$ (logspace-uniform circuit depth $O(\log^2 n)$, size $O(m_H^3 \log n) = O(n^6 \log n)$; or $O(\log n)$ CREW-PRAM time with $O(m_H)$ processors via Shiloach–Vishkin + bidirected Wyllie list ranking), one can partition $E_H = F_{\mathrm{red}} \sqcup F_{\mathrm{blue}}$ such that for every vertex $x \in U \cup W$,*
   $$\left\lfloor \frac{\deg_H(x)}{2} \right\rfloor \le \deg_{F_{\mathrm{red}}}(x),\; \deg_{F_{\mathrm{blue}}}(x) \le \left\lceil \frac{\deg_H(x)}{2} \right\rceil.$$
2. *Iterating this step $t \ge 0$ times (keeping $F_{\mathrm{red}}$ at each step) takes $O(t \log^2 n)$ circuit depth and yields a subgraph $F \subseteq H$ satisfying, for every $x \in U \cup W$,*
   $$\left\lfloor \frac{\deg_H(x)}{2^t} \right\rfloor \le \deg_F(x) \le \left\lceil \frac{\deg_H(x)}{2^t} \right\rceil.$$

*Proof.*
For Part 1, list the edges incident to each $u \in U$ in deterministic order of vertex IDs ($e_0, \dots, e_{\deg(u)-1}$) via parallel prefix sums ($O(\log n)$ depth) and pair $(e_{2q}, e_{2q+1})$ for $0 \le q < \lfloor \deg(u)/2 \rfloor$ with a **$U$-link**. Do the same at each $v \in W$ to create **$W$-links**. Let $\mathcal{A} = (E_H, L_U \cup L_W)$ be the auxiliary graph whose vertices are the edges of $H$ and whose edges are all $U$-links and $W$-links.
- Every vertex $e \in E_H$ has at most one incident $U$-link and at most one incident $W$-link, so $\Delta(\mathcal{A}) \le 2$.
- Since $L_U$ and $L_W$ are matchings on $E_H$, every cycle in $\mathcal{A}$ alternates between $U$-links and $W$-links and therefore has **even length**. Hence $\mathcal{A}$ is bipartite.
- **Logspace-uniform $\mathsf{NC}^2$ 2-coloring:** Form the bipartite double cover $\widetilde{\mathcal{A}}$ on vertex set $E_H \times \{0, 1\}$ with edges $\{(e, 0), (e', 1)\}$ and $\{(e, 1), (e', 0)\}$ for every link $\{e, e'\}$ of $\mathcal{A}$. Compute the $2 m_H \times 2 m_H$ Boolean reachability matrix $R$ of $\widetilde{\mathcal{A}}$ via $\lceil \log_2(2 m_H) \rceil$ Boolean matrix squarings ($O(\log^2 n)$ circuit depth, $O(m_H^3 \log n)$ gates). For each $e \in E_H$, its connected component in $\mathcal{A}$ is $C(e) = \{e' \in E_H : R[(e, 0), (e', 0)] \lor R[(e, 0), (e', 1)] = 1\}$, with canonical root $r(e) = \min C(e)$ (computed in $O(\log n)$ depth). Because $\mathcal{A}$ is bipartite, for every $e \in E_H$ exactly one of $R[(r(e), 0), (e, 0)]$ and $R[(r(e), 0), (e, 1)]$ is $1$. Setting $\mathrm{color}(e) := R[(r(e), 0), (e, 1)] \in \{0, 1\}$ assigns opposite colors to the endpoints of every link in $\mathcal{A}$.
- *(Work-efficient PRAM alternative:)* Compute connected components and minimum-ID roots $r(C)$ of $\mathcal{A}$ in $O(\log n)$ time on $O(m_H)$ processors, delete the $W$-link incident to each $r(C)$ so every component becomes a simple path, orient each path via bidirected Wyllie pointer jumping in $O(\log n)$ time to color vertices by distance parity from the smaller-ID path endpoint, and flip the second half of any split path component if its cut endpoints received the same color (even cycles automatically receive opposite colors at the cut endpoints since the resulting path has odd length).
- Let $F_{\mathrm{red}} = \{e \in E_H : \mathrm{color}(e) = 0\}$ and $F_{\mathrm{blue}} = E_H \setminus F_{\mathrm{red}}$. At every vertex $x \in U \cup W$, each of the $\lfloor \deg_H(x)/2 \rfloor$ paired links contributes exactly one edge to $F_{\mathrm{red}}$ and one to $F_{\mathrm{blue}}$, while at most one unpaired edge goes to one side. Hence $\lfloor \deg_H(x)/2 \rfloor \le \deg_{F_{\mathrm{red}}}(x), \deg_{F_{\mathrm{blue}}}(x) \le \lceil \deg_H(x)/2 \rceil$.

For Part 2, we prove $\lfloor d_0 / 2^t \rfloor \le d_t \le \lceil d_0 / 2^t \rceil$ by induction on $t \ge 0$, where $d_0 = \deg_H(x)$ and $d_{r+1} \in \{\lfloor d_r / 2 \rfloor, \lceil d_r / 2 \rceil\}$. The base case $t = 0$ is trivial. For the inductive step:
$$d_{r+1} \ge \left\lfloor \frac{d_r}{2} \right\rfloor \ge \left\lfloor \frac{\lfloor d_0 / 2^r \rfloor}{2} \right\rfloor = \left\lfloor \frac{d_0}{2^{r+1}} \right\rfloor,$$
and writing $\lceil d_0 / 2^r \rceil = \lfloor (d_0 + 2^r - 1) / 2^r \rfloor$:
$$d_{r+1} \le \left\lceil \frac{d_r}{2} \right\rceil = \left\lfloor \frac{d_r + 1}{2} \right\rfloor \le \left\lfloor \frac{\lfloor (d_0 + 2^r - 1) / 2^r \rfloor + 1}{2} \right\rfloor = \left\lfloor \frac{d_0 + 2^{r+1} - 1}{2^{r+1}} \right\rfloor = \left\lceil \frac{d_0}{2^{r+1}} \right\rceil. \quad \square$$

---

### 2.2 Two-Step Degree Bucketing

**Lemma 3 (Two-Step Degree Bucketing).**
*Given any nonempty bipartite edge set $H \subseteq L_1 \times L_2$ (with $n \ge 4$ vertices), in $O(\log n)$ parallel depth and $\mathrm{poly}(n)$ work one can compute powers of two $D_1 = 2^{r_1}, D_2 = 2^{r_2} \ge 1$ and subsets $U \subseteq L_1$, $W \subseteq L_2$ with $H_1 := \{(u, v) \in H : u \in U\}$ and $H_2 := \{(u, v) \in H_1 : v \in W\}$ such that:*
1. *$|H_2| \ge |H| / K^2$, where $K = \lfloor \log_2 n \rfloor + 1$;*
2. *Every $u \in U$ satisfies $\deg_{H_1}(u) \in [D_1, 2D_1)$ and $\deg_{H_2}(u) \le 2D_1 - 1$;*
3. *Every $v \in W$ satisfies $\deg_{H_2}(v) = \deg_{H_1}(v) \in [D_2, 2D_2)$, and consequently $|W| D_2 > |H_2| / 2$.*

*Proof.*
Every vertex $u$ incident to $H$ satisfies $1 \le \deg_H(u) \le |L_2| < n$, so $\lfloor \log_2 \deg_H(u) \rfloor \in \{0, 1, \dots, \lfloor \log_2 n \rfloor\}$ (at most $K$ buckets). Choose $r_1$ maximizing $\sum_{u : \lfloor \log_2 \deg_H(u) \rfloor = r_1} \deg_H(u)$ and set $D_1 = 2^{r_1}$, $U = \{u : \deg_H(u) \in [D_1, 2D_1)\}$, $H_1 = H \cap (U \times L_2)$. By the pigeonhole principle, $|H_1| \ge |H|/K$, and every $u \in U$ has $\deg_{H_1}(u) = \deg_H(u) \in [D_1, 2D_1)$. Next, every vertex $v$ incident to $H_1$ has $1 \le \deg_{H_1}(v) \le |U| < n$, so $\lfloor \log_2 \deg_{H_1}(v) \rfloor \in \{0, \dots, \lfloor \log_2 n \rfloor\}$. Choose $r_2$ maximizing $\sum_{v : \lfloor \log_2 \deg_{H_1}(v) \rfloor = r_2} \deg_{H_1}(v)$ and set $D_2 = 2^{r_2}$, $W = \{v : \deg_{H_1}(v) \in [D_2, 2D_2)\}$, $H_2 = H_1 \cap (U \times W)$. Then $|H_2| \ge |H_1|/K \ge |H|/K^2$, every $u \in U$ has $\deg_{H_2}(u) \le \deg_{H_1}(u) \le 2D_1 - 1$, and every $v \in W$ has $\deg_{H_2}(v) = \deg_{H_1}(v) \in [D_2, 2D_2)$. Summing $\deg_{H_2}(v) < 2 D_2$ over $v \in W$ gives $|H_2| < 2 |W| D_2$, so $|W| D_2 > |H_2|/2$. $\square$

---

## 3. Initialization: One-Round Exponential-Capacity Elimination

Before entering the main loop, run **Step 0b** once on the initial active graph $E_0 = E_{12}$:
1. For each edge $(u, v) \in E_0$, define the effective capacity $\tilde{b}_{u,v} := \min(a_u, b_{u,v}, d_v) > 0$, and let
   $$E_{\mathrm{small}} := \{(u, v) \in E_0 : \tilde{b}_{u,v} \cdot \deg_{E_0}(v) \le d_v\}.$$
2. Each $v \in L_2$ proposes $p_{u,v} := \tilde{b}_{u,v}$ on all incident edges in $E_{\mathrm{small}}$.
3. Each $u \in L_1$ orders its incoming proposals by the ID of $v$ ($v_1 < \dots < v_q$) and greedily accepts along the prefix up to $a_u$: letting $S_r := \sum_{i=1}^r p_{u, v_i}$ ($S_0 = 0$), set
   $$\Delta_{u, v_r} := \max\bigl(0,\; \min(p_{u, v_r},\; a_u - S_{r-1})\bigr).$$

**Lemma 4 (Step 0b Guarantee).**
*Step 0b executes in $O(\log n + \log B)$ depth, pushes a feasible integral flow, satisfies the Zero Partial Survivors invariant, and deletes every edge in $E_{\mathrm{small}}$. Consequently, every edge $(u, v)$ surviving Step 0b satisfies*
$$\frac{d_v}{b_{u,v}} < n \le 2^L$$
*and this inequality remains true at the start of every subsequent phase (as long as the Zero Partial Survivors invariant is preserved).*

*Proof.*
For each $v \in L_2$, $\sum_{u : (u,v) \in E_{\mathrm{small}}} p_{u,v} \le \deg_{E_0}(v) \cdot (d_v / \deg_{E_0}(v)) = d_v$, so $\sum_u \Delta_{u,v} \le d_v$. For each $u \in L_1$, $\sum_r \Delta_{u, v_r} = \min(a_u, S_q) \le a_u$, and $\Delta_{u,v} \le \tilde{b}_{u,v} \le b_{u,v}$. Thus the push is feasible.

For any $(u, v_r) \in E_{\mathrm{small}}$:
- If $S_q \ge a_u$, then $a_u' = a_u - \sum_{i=1}^q \Delta_{u, v_i} = 0$, so $u$ and **all** its incident edges (including every $(u, v_r) \in E_{\mathrm{small}}$ and any partially accepted edge) are deleted.
- If $S_q < a_u$, then $\Delta_{u, v_r} = \tilde{b}_{u, v_r} = \min(a_u, b_{u, v_r}, d_{v_r})$ for all $r$. Since $\tilde{b}_{u, v_r} \le S_q < a_u$, either $\tilde{b}_{u, v_r} = b_{u, v_r}$ (giving $b_{u, v_r}' = 0$) or $\tilde{b}_{u, v_r} = d_{v_r}$ (giving $d_{v_r}' = 0$); in both cases $(u, v_r)$ is deleted.

Edges outside $E_{\mathrm{small}}$ receive $\Delta_{u,v} = 0$, so the Zero Partial Survivors invariant holds and every edge $(u, v)$ surviving Step 0b satisfies $(u, v) \notin E_{\mathrm{small}}$, i.e., $d_v^{(0)} < \deg_{E_0}(v) \cdot \tilde{b}_{u,v}^{(0)} < n \cdot b_{u,v}^{(0)}$ (since $\deg_{E_0}(v) \le |L_1| < n$ and $\tilde{b}_{u,v}^{(0)} \le b_{u,v}^{(0)}$). Under the Zero Partial Survivors invariant, $b_{u,v} = b_{u,v}^{(0)}$ never changes and $d_v \le d_v^{(0)}$ only decreases on surviving edges, so $d_v / b_{u,v} \le d_v^{(0)} / b_{u,v}^{(0)} < n \le 2^L$ holds permanently. $\square$

---

## 4. The One-Sided Potential Function and Phase Algorithm

After Step 0b, define for every active edge $(u, v) \in E$:
$$\beta(u, v) := \max\!\left(0,\; \left\lceil \log_2 \frac{d_v}{b_{u,v}} \right\rceil\right), \qquad \Psi(G) := \sum_{(u, v) \in E} \bigl(1 + \beta(u, v)\bigr).$$
By Lemma 4, $0 \le \beta(u, v) \le L$ for every active edge $(u, v) \in E$, so
$$|E| \le \Psi(G) \le (1 + L) |E| \le (1 + L) n^2.$$
Furthermore, in any step satisfying the Zero Partial Survivors invariant, every surviving edge $(u, v)$ has $b_{u,v}' = b_{u,v}$ and $d_v' \le d_v$, so $\beta'(u, v) \le \beta(u, v)$, while every deleted edge drops its contribution from $1 + \beta(u, v) \ge 1$ to $0$. Therefore **$\Psi(G)$ is monotonically non-increasing** across every step of the algorithm.

### Structure of One Phase (while $E \neq \emptyset$)

Partition $E$ into three disjoint sets:
- **Type R (right-bottlenecked):** $E_R := \{(u, v) \in E : d_v \le \min(a_u, b_{u,v})\}$,
- **Type L (left-bottlenecked):** $E_L := \{(u, v) \in E \setminus E_R : a_u \le \min(d_v, b_{u,v})\}$,
- **Type M (middle-bottlenecked):** $E_M := E \setminus (E_R \cup E_L) = \{(u, v) \in E : b_{u,v} < \min(a_u, d_v)\}$.

Select the largest of $E_R, E_L, E_M$ (breaking ties deterministically), which contains at least $|E| / 3$ edges, and execute the corresponding branch below.

---

### Branch 1: Type-R Phase ($|E_R| \ge |E|/3$) and Symmetric Type-L Phase ($|E_L| \ge |E|/3$)

**Algorithm (Type R):**
1. Apply Lemma 3 to $H = E_R$ to obtain $(D_1, D_2, U, W, H_1, H_2)$.
2. Apply Lemma 2 to $H_2$ for $t = \log_2 D_2$ halving steps (exact integer since $D_2$ is a power of $2$) to obtain $F \subseteq H_2$.
3. Every $v \in W$ has $\deg_F(v) \ge \lfloor D_2 / D_2 \rfloor = 1$; each $v \in W$ selects its minimum-ID neighbor $u(v) \in N_F(v)$, forming a star forest $F_1 = \{(u(v), v) : v \in W\}$ with $\deg_{F_1}(v) = 1$ for all $v \in W$.
4. For each $u \in U$ in parallel, order $N_{F_1}(u)$ by vertex ID of $v$ ($v_1 < \dots < v_q$) and greedily push flow asking for $d_{v_r}$ on each leaf up to $a_u$: letting $S_r = \sum_{i=1}^r d_{v_i}$ ($S_0 = 0$), set $\Delta_{u, v_r} := \max(0, \min(d_{v_r}, a_u - S_{r-1}))$.

*(Type L executes the exact symmetric procedure on $E_L$ with $L_1 \leftrightarrow L_2$ and $a \leftrightarrow d$.)*

**Lemma 5 (Type-R / Type-L Potential Drop).**
*A Type-R (resp. Type-L) phase runs in $O(\log^3 n + \log B)$ circuit depth, pushes a feasible integral flow, preserves the Zero Partial Survivors invariant, and reduces $\Psi(G)$ by at least*
$$\Delta \Psi > \frac{|E|}{24 K^2} \ge \frac{\Psi(G)}{24 (1 + L) K^2}.$$

*Proof (Type R; Type L is identical by symmetry).*
- **Feasibility & Zero Partial Survivors:** Because $\deg_{F_1}(v) = 1$, each $v \in W$ receives flow from at most one vertex $u(v)$, with $\Delta_{u(v), v} \le d_v \le b_{u(v), v}$ (by definition of $E_R$), and each $u \in U$ pushes $\sum_{v \in N_{F_1}(u)} \Delta_{u,v} = \min(a_u, S_q) \le a_u$. If $S_q \ge a_u$, then $a_u' = 0$, so $u$ and all its incident edges (including any partially pushed leaf edge) are deleted. If $S_q < a_u$, then every $v \in N_{F_1}(u)$ receives $\Delta_{u,v} = d_v$, so $d_v' = 0$ and $(u, v)$ is deleted. Hence every edge with $\Delta_{u,v} > 0$ is deleted.
- **Counting deleted edges:** Let $U_{\mathrm{dead}} := \{u \in U : a_u' = 0\}$ and $W_{\mathrm{dead}} := \{v \in W : d_v' = 0\}$. For every $v \in W \setminus W_{\mathrm{dead}}$, its unique $F_1$-neighbor $u(v)$ must lie in $U_{\mathrm{dead}}$ (otherwise $u(v)$ would have pushed full $d_v$ to $v$). By Lemmas 2 and 3, every $u \in U$ satisfies
  $$\deg_{F_1}(u) \le \deg_F(u) \le \left\lceil \frac{2 D_1 - 1}{D_2} \right\rceil.$$
  - *Subcase $D_1 < D_2$:* Since $D_1, D_2$ are powers of $2$, $2 D_1 \le D_2$, so $2 D_1 - 1 < D_2$ and hence $\deg_{F_1}(u) \le 1$ for every $u \in U$. Thus for every $v \in W$, its neighbor $u = u(v)$ has $N_{F_1}(u) = \{v\}$ and $d_v \le a_u$, so $u$ pushes $\Delta_{u,v} = d_v$ and kills $v$. Hence $W_{\mathrm{dead}} = W$, deleting all $|H_2|$ edges of $H_2$.
  - *Subcase $D_1 \ge D_2$:* Since $D_1, D_2$ are powers of $2$, $2 D_1 / D_2$ is a positive integer, so $\deg_{F_1}(u) \le 2 D_1 / D_2$ for all $u \in U$. Counting $W \setminus W_{\mathrm{dead}}$ gives
    $$|W \setminus W_{\mathrm{dead}}| \le \sum_{u \in U_{\mathrm{dead}}} \deg_{F_1}(u) \le \frac{2 D_1}{D_2} |U_{\mathrm{dead}}| \implies |U_{\mathrm{dead}}| D_1 \ge \frac{1}{2} |W \setminus W_{\mathrm{dead}}| D_2.$$
    Each $u \in U_{\mathrm{dead}}$ deletes all $\deg_{H_1}(u) \ge D_1$ incident edges of $H_1$, and each $v \in W_{\mathrm{dead}}$ deletes all $\deg_{H_2}(v) \ge D_2$ incident edges of $H_2$. Because each deleted edge has at most two endpoints,
    $$|E_{\mathrm{del}}| \ge \frac{1}{2}\Bigl(|U_{\mathrm{dead}}| D_1 + |W_{\mathrm{dead}}| D_2\Bigr) \ge \frac{1}{4}\Bigl(|W \setminus W_{\mathrm{dead}}| D_2 + |W_{\mathrm{dead}}| D_2\Bigr) = \frac{1}{4} |W| D_2 > \frac{1}{8} |H_2|.$$
In both subcases, every deleted edge drops $\Psi$ by at least $1$, so by Lemma 3 ($|H_2| \ge |E_R|/K^2 \ge |E|/(3K^2)$),
$$\Delta \Psi \ge |E_{\mathrm{del}}| > \frac{1}{8} |H_2| \ge \frac{|E|}{24 K^2} \ge \frac{\Psi(G)}{24 (1 + L) K^2}. \quad \square$$

---

### Branch 2: Type-M Phase ($|E_M| \ge |E|/3$)

Every edge $(u, v) \in E_M$ satisfies $b_{u,v} < a_u$ and $b_{u,v} < d_v$. By Lemma 4, $1 < d_v / b_{u,v} < n \le 2^L$, so $\beta(u, v) = \lceil \log_2(d_v / b_{u,v}) \rceil \in \{1, 2, \dots, L\}$ (computed exactly without division by testing $d_v \le (b_{u,v} \ll j)$ in parallel for $j = 1, \dots, L$ and taking the minimum $j$).

**Algorithm (Type M):**
1. Partition $E_M$ into $L$ buckets by $j = \beta(u, v) \in \{1, \dots, L\}$. Pick the bucket $j^*$ with the maximum number of edges and let $H := \{(u, v) \in E_M : \beta(u, v) = j^*\}$. Set $k_2 := 2^{j^* - 1} \ge 1$. Then $|H| \ge |E_M|/L \ge |E|/(3L)$, and every $(u, v) \in H$ satisfies:
   $$\frac{d_v}{2 k_2} \le b_{u,v} < \frac{d_v}{k_2} \qquad \text{and} \qquad b_{u,v} < a_u.$$
2. Apply Lemma 3 to $H$ to obtain $(D_1, D_2, U, W, H_1, H_2)$ with $|H_2| \ge |H|/K^2 \ge |E|/(3 L K^2)$.
3. **Subcase M1 ($D_2 < 2 k_2$, i.e., $D_2 \le k_2$):**
   - Apply one step of Lemma 2 to $H_2$ to partition $H_2 = F_{\mathrm{red}} \sqcup F_{\mathrm{blue}}$; let $F^*$ be the larger class ($|F^*| \ge |H_2|/2$).
   - Each $v \in W$ proposes $p_{u,v} = b_{u,v}$ on **all** edges $(u, v) \in F^*$, and each $u \in U$ accepts incoming proposals greedily along vertex-ID order of $v$ up to $a_u$.
4. **Subcase M2 ($D_2 \ge 2 k_2$):**
   - Set $t := \log_2(D_2 / (2 k_2)) \ge 0$ (exact integer since $D_2, k_2$ are powers of $2$) and apply Lemma 2 to $H_2$ for $t$ halving steps to obtain $F \subseteq H_2$.
   - **No-partial-proposal push from $W$ to $U$:** Each $v \in W$ orders $N_F(v)$ by vertex ID of $u$ ($u_1 < \dots < u_q$), computes prefix sums $S_r = \sum_{i=1}^r b_{u_i, v}$, lets $P_v := \{u_i : S_i \le d_v\}$ be the longest prefix whose total capacity does not exceed $d_v$, and proposes $p_{u,v} = b_{u,v}$ on every $u \in P_v$ (making **no partial proposals**).
   - Each $u \in U$ orders its incoming proposals by vertex ID of $v$ and greedily accepts along the prefix up to $a_u$.

**Lemma 6 (Type-M Potential Drop).**
*A Type-M phase runs in $O(\log^3 n + \log B)$ circuit depth, pushes a feasible integral flow, preserves the Zero Partial Survivors invariant, and reduces $\Psi(G)$ by at least*
$$\Delta \Psi > \frac{|E|}{96 L K^2} \ge \frac{\Psi(G)}{96 (1 + L) L K^2}.$$

*Proof.*
- **Subcase M1 ($D_2 \le k_2$):** For every $v \in W$, $\deg_{H_2}(v) \le 2 D_2 - 1 \le 2 k_2 - 1$, so by Lemma 2, $\deg_{F^*}(v) \le \lceil (2 k_2 - 1)/2 \rceil = k_2$. Therefore $\sum_{u \in N_{F^*}(v)} b_{u,v} < k_2 \cdot (d_v / k_2) = d_v$, so the push is feasible. For each $u \in U$: if $u$ saturates ($a_u' = 0$), all incident edges (including all incoming edges in $F^*$ and any partially accepted edge) are deleted; if $u$ does not saturate ($a_u' > 0$), every incoming edge $(u, v) \in F^*$ receives $\Delta_{u,v} = b_{u,v}$, giving $b_{u,v}' = 0$ and deleting $(u, v)$. Thus Zero Partial Survivors holds, 100% of $F^*$ is deleted, and
  $$\Delta \Psi \ge |F^*| \ge \frac{1}{2} |H_2| \ge \frac{|E|}{6 L K^2} > \frac{|E|}{96 L K^2}.$$

- **Subcase M2 ($D_2 \ge 2 k_2$):**
  1. *Feasibility & Zero Partial Survivors:* By construction of $P_v$, $\sum_{u \in P_v} \Delta_{u,v} \le \sum_{u \in P_v} b_{u,v} \le d_v$; by greedy acceptance at $u$, $\sum_v \Delta_{u,v} \le a_u$ and $\Delta_{u,v} \le p_{u,v} = b_{u,v}$. Every edge $(u, v)$ with $\Delta_{u,v} > 0$ has $u \in P_v$: if $a_u' = 0$, $u$ and all incident edges are deleted; if $a_u' > 0$, then $u$ accepted all incoming proposals in full, so $\Delta_{u,v} = b_{u,v}$ and $b_{u,v}' = 0$, deleting $(u, v)$. Thus Zero Partial Survivors holds and $\Psi$ is non-increasing on all edges.
  2. *Degree bounds in $F$:* Since $2^t = D_2 / (2 k_2)$, Lemma 2 gives:
     - For every $v \in W$: $\deg_F(v) \ge \lfloor D_2 / 2^t \rfloor = 2 k_2$.
     - For every $u \in U$: $\deg_F(u) \le \lceil (2 D_1 - 1) / 2^t \rceil = \lceil (2 D_1 - 1) \cdot 2 k_2 / D_2 \rceil$.
  3. *Classification of $W$:* Let $U_{\mathrm{dead}} := \{u \in U : a_u' = 0\}$, and partition $W = W_{\mathrm{block}} \sqcup W_{\mathrm{half}}$ by
     $$W_{\mathrm{block}} := \left\{v \in W : |P_v \cap U_{\mathrm{dead}}| \ge \frac{k_2}{4}\right\}, \qquad W_{\mathrm{half}} := W \setminus W_{\mathrm{block}}.$$
  4. *Halving of $d_v$ on $W_{\mathrm{half}}$:* Fix any $v \in W_{\mathrm{half}}$. Since $\deg_F(v) \ge 2 k_2$ and every edge in $F \subseteq H$ has $b_{u,v} \ge d_v / (2 k_2)$, we have $\sum_{u \in N_F(v)} b_{u,v} \ge d_v$. If $P_v = N_F(v)$, then $\sum_{u \in P_v} b_{u,v} = d_v$; otherwise, adding the next edge (of capacity $< d_v / k_2$) exceeds $d_v$, so $\sum_{u \in P_v} b_{u,v} > (1 - 1/k_2) d_v$. Notice also that every proposal $(u, v)$ with $u \in P_v \setminus U_{\mathrm{dead}}$ is accepted in full ($\Delta_{u,v} = b_{u,v}$), since any vertex $u \in U$ that rejects or partially accepts an incoming proposal must satisfy $a_u' = 0$ and hence $u \in U_{\mathrm{dead}}$.
     - If $k_2 = 1$: since $b_{u,v} < d_v$, the first edge of $N_F(v)$ lies in $P_v$, so $\sum_{u \in P_v} b_{u,v} \ge d_v / 2$. Since $|P_v \cap U_{\mathrm{dead}}| < 1/4$ is an integer, $P_v \cap U_{\mathrm{dead}} = \emptyset$, so all of $P_v$ is accepted and $d_v' \le d_v / 2$.
     - If $k_2 = 2$: $\sum_{u \in P_v} b_{u,v} > d_v / 2$, and $|P_v \cap U_{\mathrm{dead}}| < 1/2$ implies $P_v \cap U_{\mathrm{dead}} = \emptyset$, so all of $P_v$ is accepted and $d_v' < d_v / 2$.
     - If $k_2 \ge 4$: $\sum_{u \in P_v} b_{u,v} > (1 - 1/k_2) d_v \ge \frac{3}{4} d_v$, and $|P_v \cap U_{\mathrm{dead}}| < k_2 / 4$ implies $\sum_{u \in P_v \cap U_{\mathrm{dead}}} b_{u,v} < (k_2 / 4) \cdot (d_v / k_2) = \frac{1}{4} d_v$. Hence the accepted flow from $v$ is $\sum_{u \in P_v \setminus U_{\mathrm{dead}}} b_{u,v} > \frac{3}{4} d_v - \frac{1}{4} d_v = \frac{1}{2} d_v$, so $d_v' < d_v / 2$.

     In all cases ($k_2 \ge 1$), every $v \in W_{\mathrm{half}}$ satisfies $d_v' \le d_v / 2$. Therefore, for every edge $(u, v) \in S_1 := \{(u, v) \in H_2 : v \in W_{\mathrm{half}}\}$: either $(u, v)$ is deleted (dropping its $\Psi$-term from $1 + j^* \ge 2$ to $0$), or $(u, v)$ survives with $b_{u,v}' = b_{u,v}$ and
     $$\frac{d_v'}{b_{u,v}'} \le \frac{1}{2} \frac{d_v}{b_{u,v}} \le 2^{j^* - 1} \implies \beta'(u, v) = \max\!\left(0,\; \left\lceil \log_2 \frac{d_v'}{b_{u,v}'} \right\rceil\right) \le j^* - 1 = \beta(u, v) - 1,$$
     dropping its $\Psi$-term by at least $1$. Note $|S_1| \ge |W_{\mathrm{half}}| D_2$.
  5. *Charging $W_{\mathrm{block}}$ to $U_{\mathrm{dead}}$:*
     - If $4 k_2 D_1 \le D_2$: then $(2 D_1 - 1) \cdot 2 k_2 / D_2 < 1$, so $\deg_F(u) \le 1$ for every $u \in U$. Since every edge $(u, v) \in F \subseteq E_M$ satisfies $b_{u,v} < a_u$, no vertex $u \in U$ can receive total proposals $\ge a_u$. Thus $U_{\mathrm{dead}} = \emptyset$ and $W_{\mathrm{block}} = \emptyset$, so trivially $|U_{\mathrm{dead}}| D_1 \ge \frac{1}{16} |W_{\mathrm{block}}| D_2$.
     - If $4 k_2 D_1 > D_2$: since $D_1, D_2, k_2$ are powers of $2$, $4 k_2 D_1 / D_2$ is an integer $\ge 2$, and $(2 D_1 - 1) \cdot 2 k_2 / D_2 < 4 k_2 D_1 / D_2$, so $\deg_F(u) \le 4 k_2 D_1 / D_2$ for every $u \in U$. Double-counting edges in $E_F(U_{\mathrm{dead}}, W_{\mathrm{block}})$ gives
       $$|W_{\mathrm{block}}| \cdot \frac{k_2}{4} \le \sum_{v \in W_{\mathrm{block}}} |P_v \cap U_{\mathrm{dead}}| \le \sum_{u \in U_{\mathrm{dead}}} \deg_F(u) \le |U_{\mathrm{dead}}| \cdot \frac{4 k_2 D_1}{D_2}.$$
       Canceling $k_2 > 0$ from both sides yields
       $$|U_{\mathrm{dead}}| D_1 \ge \frac{1}{16} |W_{\mathrm{block}}| D_2.$$
     Every edge $(u, v) \in S_2 := \{(u, v) \in H_1 : u \in U_{\mathrm{dead}}\}$ (note $|S_2| \ge |U_{\mathrm{dead}}| D_1$) is **deleted** because $a_u' = 0$, dropping its $\Psi$-term from $1 + j^* \ge 2$ to $0$.
  6. *Combining $S_1$ and $S_2$:* Each edge in $S_1 \setminus S_2$ drops its $\Psi$-term by $\ge 1$; each edge in $S_2 \setminus S_1$ drops by $\ge 2 \ge 1$; each edge in $S_1 \cap S_2 \subseteq S_2$ is deleted and drops by $\ge 2 = 1 + 1$; and every other edge drops by $\ge 0$. Hence
     $$\Delta \Psi \ge |S_1| + |S_2| \ge |W_{\mathrm{half}}| D_2 + |U_{\mathrm{dead}}| D_1 \ge |W_{\mathrm{half}}| D_2 + \frac{1}{16} |W_{\mathrm{block}}| D_2 \ge \frac{1}{16} |W| D_2 > \frac{1}{32} |H_2| \ge \frac{|E|}{96 L K^2} \ge \frac{\Psi(G)}{96 (1 + L) L K^2}. \quad \square$$

---

## 5. Termination and $\mathsf{NC}$ Complexity (Proof of Theorem 1)

*Proof of Theorem 1.*
After Lemma 1 (preprocessing) and Lemma 4 (Step 0b), the potential satisfies $\Psi_0 \le (1 + L) |E| \le (1 + L) n^2$. Since $n \ge 4$ implies $1 + L = 1 + \lceil \log_2 n \rceil \le n$, we have $\Psi_0 \le n^3 \le 2^{3L}$.

Set $M := 96 (1 + L) L K^2$. By Lemmas 5 and 6, every phase (while $E \neq \emptyset$) satisfies
$$\Psi_{r+1} \le \left(1 - \frac{1}{M}\right) \Psi_r.$$
After $T_{\max}(n) := 3 L M = 288 (1 + L) L^2 K^2 = O(\log^5 n)$ phases, using $1 - x \le e^{-x}$:
$$\Psi_{T_{\max}(n)} \le e^{-3 L} \cdot \Psi_0 \le \left(\frac{2}{e}\right)^{3 L} < 1.$$
Because $\Psi_{T_{\max}(n)}$ is a nonnegative integer, $\Psi_{T_{\max}(n)} = 0$, which implies $E = \emptyset$. Thus the algorithm terminates in at most $T_{\max}(n) = O(\log^5 n)$ phases with an exact integral blocking flow.

**Uniform Circuit Depth & Size:**
Unroll the circuit for exactly $T_{\max}(n)$ identical phase layers (if $E = \emptyset$, subsequent layers leave the state unchanged). Every intermediate residual capacity and flow value stays an integer in $[0, 2^B)$ (for simple graphs; $[0, 2^{B + \lceil \log_2 m \rceil})$ after multigraph merging). Within each phase:
- $B$-bit integer comparisons and carry-save iterated prefix sums of at most $n$ numbers take depth $O(\log n + \log B)$ and $\mathrm{poly}(n, B)$ gates;
- Computing $\beta(u, v) \in \{1, \dots, L\}$ via $L$ parallel shifted comparisons takes depth $O(\log(B + L))$ and $O(m L (B + L))$ gates;
- Two-step degree bucketing takes depth $O(\log n)$ and $\mathrm{poly}(n)$ gates;
- At most $t \le \log_2 n$ steps of Lemma 2 take depth $O(\log^3 n)$ and $O(n^6 \log^2 n)$ gates via Boolean matrix squaring on $\widetilde{\mathcal{A}}$.

Summing over $T_{\max}(n) = O(\log^5 n)$ phases gives total circuit depth
$$O\!\left(\log^5 n \cdot (\log^3 n + \log B)\right) = O(\log^8 n + \log^5 n \log B) \subseteq O(\log^8 N)$$
and size $\mathrm{poly}(n, m, B) = \mathrm{poly}(N)$, with wiring computable in $O(\log N)$ space. Thus $\mathsf{BF3} \in \mathsf{NC}^8 \subseteq \mathsf{NC}$.

**Extension to Rational Capacities:** If edge capacities are given as nonnegative rational numbers $c_i = p_i / q_i$ with $B$-bit integers $p_i \ge 0, q_i \ge 1$, compute $Q = \prod_{e \in E} q_e$ and $c'_i = p_i \cdot (Q / q_i)$ in $\mathsf{NC}^2$ via a binary multiplication tree (total bit-length $B' \le (m + 1) B = \mathrm{poly}(N)$, so $\log B' = O(\log N)$), run the integer algorithm on $c'_i$ to obtain an integral blocking flow $f'$, and output $f(e) = f'(e) / Q$. $\square$

---

## 6. Verification Summary

The exact deterministic algorithm — including general 3-layered graph preprocessing (multigraph merging, dead-vertex pruning), both the Boolean-matrix-squaring $\widetilde{\mathcal{A}}$ circuit 2-coloring and the bidirected Wyllie pointer-jumping PRAM 2-coloring, exact integer shift-only $\beta(u,v)$, exact Step 0b, exact Type-R / Type-L / Type-M branches, per-phase Zero Partial Survivors and $\Delta \Psi \cdot 96(1+L)LK^2 \ge \Psi$ integer assertions, and full blocking-flow validation — is implemented with zero floating-point arithmetic in [`verify.py`](./verify.py).
