# Complexity of the `$d$-Distance $k$-Coloring` Game for $d > 2$ (`arXiv:1202.5762v1` §5, §7)

## Main Theorem

**Theorem ($\mathbf{PSPACE}$-Completeness of `$d$-Distance $k$-Coloring`).**
For every fixed integer $d \ge 1$ and every fixed integer $k \ge 1$ (and indeed whenever $d$ and $k$ are given in unary), deciding whether a given valid game position $(G', c_0)$ of the `$d$-Distance $k$-Coloring` game is an $\mathcal{N}$-position (first-player win under normal play) is **$\mathbf{PSPACE}$-complete**.

Moreover, the hardness reduction from `Node-Kayles` is **Sprague–Grundy nimber-preserving** (the game graphs of $(G', c_0)$ and the `Node-Kayles` instance $G$ are isomorphic), so computing the Grundy value $\mathcal{G}(G', c_0)$ is **$\mathbf{FPSPACE}$-complete** (and hence $\mathbf{PSPACE}$-complete under Cook–Turing reductions; equivalently, deciding $\mathcal{G}(G', c_0) = g$ or computing $\mathcal{G}(G', c_0)$ bit-by-bit is $\mathbf{PSPACE}$-complete).

*Relation to prior work.* Beaulieu–Burke–Duchêne (`arXiv:1202.5762v1` §5, Prop. 12 & Cor. 13) proved $\mathbf{PSPACE}$-completeness for $d = 2$ (and Prop. 1 for $d = 1$), leaving $d > 2$ open. Later, Burke–Heubach–Huggan–Huntemann (`arXiv:1605.06801v2`, 2019; *Games of No Chance 6*, Cambridge Univ. Press, 2025, Prop. 5.1 / Prop. 4) established $\mathbf{PSPACE}$-hardness only for the 1-color impartial case ($k = 1$, `GraphDistance(\{1,\dots,d\}, \{1,\dots,d\})`, via a play-for-play reduction without explicitly addressing nimber computation or $k \ge 2$) and for the partizan 2-player game `GraphDistance` (Prop. 3), leaving the general impartial multi-color problem ($d > 2, k \ge 2$) open. The present proof settles **all** $d \ge 1$ and $k \ge 1$ uniformly (including $k \ge 2$, unary $(d, k)$, and exact Sprague–Grundy nimber computation). Hardness when restricted to completely uncolored starting graphs $(G', \emptyset)$ for $d \ge 2, k \ge 2$ remains outside this reduction and open.

---

## 1. Formal Problem Definition (`arXiv:1202.5762v1`, Definitions 1 & 5)

Let $d \ge 1$ and $k \ge 1$ be positive integers. A position of the `$d$-Distance $k$-Coloring` game is a triple $(H, k, c_0)$ where $H = (V_H, E_H)$ is a finite simple undirected graph and $c_0 : V_H \to \{1, \dots, k\} \cup \{\bot\}$ (where $\bot$ denotes `uncolored`) is a valid partial $(d, k)$-coloring: for all distinct $u, v \in V_H$,
$$
c_0(u) = c_0(v) \in \{1, \dots, k\} \implies \operatorname{dist}_H(u, v) > d
$$
(where $\operatorname{dist}_H(u, v) = \infty$ if $u, v$ lie in different connected components of $H$). Two players alternate choosing an uncolored vertex $v \in V_H$ ($c(v) = \bot$) and assigning it a color $i \in \{1, \dots, k\}$ such that no vertex $w \in V_H$ with $\operatorname{dist}_H(v, w) \le d$ currently has $c(w) = i$. Under normal play, the first player unable to make a legal move loses ($\mathcal{N}$-position if Player 1 has a winning strategy; $\mathcal{P}$-position otherwise).

---

## 2. Membership in $\mathbf{PSPACE}$ and $\mathbf{FPSPACE}$

Because each move colors one previously uncolored vertex and colors are never removed, every play has length at most $|V_H|$ moves. Each position $(H, k, c)$ is stored in $O(|V_H| \log(k+1))$ bits, and checking whether assigning color $i$ to $v$ is legal takes polynomial time via breadth-first search of depth $d$ from $v$ (even if $d$ is given in binary). Thus standard alternating polynomial-time simulation (`APTIME = PSPACE`) decides $\mathcal{N}$ vs. $\mathcal{P}$ in polynomial space.

Moreover, for fixed or unary $k$, the exact Sprague–Grundy nimber $\mathcal{G}(H, k, c_0)$ is computable in $\mathbf{FPSPACE}$: from any position, there are at most $B := k|V_H|$ legal moves, so by induction $\mathcal{G}(H, k, c) \le B$ at every position. A recursive depth-first evaluation of $\mathcal{G}(H, k, c) = \operatorname{mex}\{\mathcal{G}(H, k, c') : c' \in O(c)\}$ uses recursion depth at most $|V_H|$ and maintains at each stack frame the current position ($O(|V_H|\log(k+1))$ bits), an iterator over at most $B$ moves, and a $(B+1)$-bit seen-nimber vector, totaling $O(k|V_H|^2 + |V_H|^2 \log(k+1))$ bits—polynomial space whenever $k$ is fixed or given in unary. $\square$

*(Note: For $d = 1$, `$1$-Distance $k$-Coloring` coincides with `Proper $k$-Coloring`, proved $\mathbf{PSPACE}$-complete for all $k \ge 1$ in `arXiv:1202.5762v1` Proposition 1 via a $k|V|$-vertex reduction that is likewise polynomial-time in unary $k$ and game-graph isomorphic, hence nimber-preserving. We henceforth assume $d \ge 2$.)*

---

## 3. $\mathbf{PSPACE}$-Hardness Reduction from `Node-Kayles`

Recall that `Node-Kayles` on an undirected graph $G = (V, E)$ (where players alternately select an unmarked vertex $v \in V$ that is neither marked nor adjacent to any marked vertex; first player unable to move loses) is $\mathbf{PSPACE}$-complete (Schaefer 1978).

Given any `Node-Kayles` instance $G = (V, E)$, and integers $d \ge 2$, $k \ge 1$, construct a graph $G' = (V', E')$ and partial coloring $c_0 : V' \to \{1, \dots, k\} \cup \{\bot\}$ as follows:

1. **Original vertices and color-$2,\dots,k$ blockers:** Start with $V \subseteq V'$, all initially uncolored ($c_0(u) = \bot$ for $u \in V$). If $k \ge 2$, then for every $u \in V$ and every color $c \in \{2, \dots, k\}$, add a new vertex $z_{u, c}$ with edge $\{u, z_{u, c}\} \in E'$ and pre-color $c_0(z_{u, c}) := c$.

2. **Edge subdivision and internal blocking trees:** For every edge $e = \{u, w\} \in E$:
   - Subdivide $e$ into a path of length $d$ by adding $d - 1$ new uncolored vertices $p_{e, 1}, p_{e, 2}, \dots, p_{e, d-1}$ with edges
     $$
     u = p_{e, 0} - p_{e, 1} - p_{e, 2} - \cdots - p_{e, d-1} - p_{e, d} = w.
     $$
   - For each internal vertex $p_{e, j}$ ($1 \le j \le d-1$), attach a hanging gadget tree $T_{e, j}$:
     - **Case $k = 1$:** Attach a path of length $d$ of $d - 1$ uncolored vertices $x_{e,j,1}, \dots, x_{e,j,d-1}$ ending at a single pre-colored vertex $q_{e,j,1}$:
       $$
       p_{e, j} - x_{e, j, 1} - \cdots - x_{e, j, d-1} - q_{e, j, 1}, \qquad c_0(q_{e, j, 1}) := 1.
       $$
     - **Case $k \ge 2$:** Attach a path of length $d$ from $p_{e, j}$ consisting of $d - 2$ uncolored vertices $x_{e,j,1}, \dots, x_{e,j,d-2}$ (if $d = 2$, there are $0$ such vertices and $p_{e,1}$ connects directly to $b_{e,1,2}$), followed by a vertex $b_{e,j,2}$ pre-colored $2$, followed by a leaf $q_{e,j,1}$ pre-colored $1$:
       $$
       p_{e, j} - x_{e, j, 1} - \cdots - x_{e, j, d-2} - b_{e, j, 2} - q_{e, j, 1}, \qquad c_0(b_{e, j, 2}) := 2,\;\; c_0(q_{e, j, 1}) := 1.
       $$
       Additionally, for every color $c \in \{3, \dots, k\}$, attach a new leaf $b_{e, j, c}$ adjacent to $b_{e, j, 2}$ with pre-color $c_0(b_{e, j, c}) := c$.

### Polynomial Size and Time

The total number of vertices in $G'$ is:
- For $k = 1$: $|V'| = |V| + |E|(d - 1)(d + 1)$.
- For $k \ge 2$: $|V'| = k|V| + |E|(d - 1)(d + k - 1)$.

In both cases $|V'|, |E'| = O(k|V| + d(d+k)|E|)$, which is polynomial in $|V| + |E|$ for any fixed $d, k$ (and polynomial even when $d, k$ are given in unary), and $(G', c_0)$ is constructed in deterministic polynomial time.

---

## 4. Verification of Structural Invariants and Correctness

**Lemma 1 (Exact Distance Metric on $V$).**
For all distinct $u, w \in V$, $\operatorname{dist}_{G'}(u, w) = d \cdot \operatorname{dist}_G(u, w)$. In particular, $\operatorname{dist}_{G'}(u, w) \le d$ if and only if $\{u, w\} \in E$ (in which case $\operatorname{dist}_{G'}(u, w) = d$).

*Proof.* Every tree $T_{e, j}$ is attached to $G'$ solely via $p_{e, j}$, and every blocker $z_{u, c}$ is a leaf attached solely to $u$. Thus no shortest path between vertices in $V$ can enter any $T_{e, j}$ or $\{z_{u, c}\}$, so shortest paths between $V$-vertices traverse only the subdivided $d$-edge paths replacing edges of $G$. Hence $\operatorname{dist}_{G'}(u, w) = d \cdot \operatorname{dist}_G(u, w)$, and for $u \neq w$ this is $\le d$ iff $\operatorname{dist}_G(u, w) = 1$, i.e., $\{u, w\} \in E$. $\square$

**Lemma 2 (Validity of Initial Partial Coloring $c_0$).**
For every $d \ge 2$ and $k \ge 1$, $(G', c_0)$ is a valid partial $(d, k)$-coloring.

*Proof.* Check each color $c \in \{1, \dots, k\}$:
- **Color $1$:** The only pre-colored color-$1$ vertices are $\{q_{e,j,1}\}_{e \in E, 1 \le j \le d-1}$. Each $q_{e,j,1}$ is at distance $d$ from $p_{e, j}$ inside the tree $T_{e, j}$. Any distinct $q_{e,j,1}$ and $q_{e',j',1}$ belong to distinct trees $T_{e,j}$ and $T_{e',j'}$ attached at distinct vertices $p_{e,j} \neq p_{e',j'}$, so
  $$
  \operatorname{dist}_{G'}(q_{e,j,1}, q_{e',j',1}) = d + \operatorname{dist}_{G'}(p_{e,j}, p_{e',j'}) + d \ge 2d + 1 > d.
  $$
- **Color $2$ (when $k \ge 2$):** The pre-colored color-$2$ vertices are $\{z_{u,2}\}_{u \in V}$ and $\{b_{e,j,2}\}_{e \in E, 1 \le j \le d-1}$.
  - For distinct $u, w \in V$: by Lemma 1, $\operatorname{dist}_{G'}(u, w) \ge d$, so $\operatorname{dist}_{G'}(z_{u,2}, z_{w,2}) = 1 + \operatorname{dist}_{G'}(u, w) + 1 \ge d + 2 > d$.
  - For any $u \in V$ and $b_{e,j,2}$: since $u \neq p_{e,j}$, $\operatorname{dist}_{G'}(u, p_{e,j}) \ge 1$, so $\operatorname{dist}_{G'}(z_{u,2}, b_{e,j,2}) = 1 + \operatorname{dist}_{G'}(u, p_{e,j}) + (d - 1) \ge d + 1 > d$.
  - For distinct $b_{e,j,2}$ and $b_{e',j',2}$: $\operatorname{dist}_{G'}(b_{e,j,2}, b_{e',j',2}) = (d-1) + \operatorname{dist}_{G'}(p_{e,j}, p_{e',j'}) + (d-1) \ge 2d - 1 > d$ (since $d \ge 2$).
- **Color $c \in \{3, \dots, k\}$ (when $k \ge 3$):** Pre-colored vertices are $\{z_{u,c}\}$ and $\{b_{e,j,c}\}$.
  - $\operatorname{dist}_{G'}(z_{u,c}, z_{w,c}) \ge d + 2 > d$ for $u \neq w$.
  - $\operatorname{dist}_{G'}(z_{u,c}, b_{e,j,c}) = 1 + \operatorname{dist}_{G'}(u, p_{e,j}) + d \ge d + 2 > d$.
  - $\operatorname{dist}_{G'}(b_{e,j,c}, b_{e',j',c}) \ge d + 1 + d = 2d + 1 > d$. $\square$

**Lemma 3 (Playable Moves Equivalence).**
In $(G', c_0)$:
1. Every uncolored gadget vertex $v \in V' \setminus V$ has **zero** legal colors in $c_0$ (and hence can never be colored at any point in the game).
2. Every original vertex $u \in V$ has **only color $1$** available in $c_0$.

*Proof.*
1. Take any uncolored $v \in V' \setminus V$. Then $v$ is either $p_{e,j}$ ($1 \le j \le d-1$) or $x_{e,j,i}$ ($1 \le i \le d-1$ for $k=1$, or $1 \le i \le d-2$ for $k \ge 2$):
   - In $T_{e,j}$, $q_{e,j,1}$ (color $1$) has distance $d$ to $p_{e,j}$ and distance $d - i < d$ to $x_{e,j,i}$. So color $1$ is forbidden at $v$.
   - If $k \ge 2$, $b_{e,j,2}$ (color $2$) has distance $d - 1 < d$ to $p_{e,j}$ and distance $(d - 1) - i < d$ to $x_{e,j,i}$, forbidding color $2$ at $v$; for each $c \in \{3, \dots, k\}$, $b_{e,j,c}$ (color $c$) is adjacent to $b_{e,j,2}$, hence at distance $d$ to $p_{e,j}$ and distance $d - i < d$ to $x_{e,j,i}$, forbidding color $c$ at $v$.
2. For every $u \in V$:
   - If $k \ge 2$, for every $c \in \{2, \dots, k\}$, $\operatorname{dist}_{G'}(u, z_{u,c}) = 1 \le d$, so color $c$ is forbidden at $u$.
   - For color $1$, every pre-colored color-$1$ vertex $q_{e,j,1}$ satisfies $\operatorname{dist}_{G'}(u, q_{e,j,1}) = \operatorname{dist}_{G'}(u, p_{e,j}) + d \ge 1 + d = d + 1 > d$ (since $u \in V$ and $p_{e,j} \notin V$ are distinct). Thus color $1$ is legal at $u$ initially. $\square$

**Theorem (Game-Graph Isomorphism).**
By Lemmas 1–3, at every reachable game state, legal moves consist exclusively of coloring an uncolored vertex $u \in V$ with color $1$ such that no $w \in V$ with $\operatorname{dist}_{G'}(u, w) \le d$ (equivalently, by Lemma 1, $\{u, w\} \in E$) has already been colored $1$. This is identical to selecting an unmarked vertex $u \in V$ with no marked neighbor in `Node-Kayles` on $G$. Hence the game graphs of `Node-Kayles` on $G$ and `$d$-Distance $k$-Coloring` on $(G', c_0)$ are isomorphic, preserving both $\mathcal{N}/\mathcal{P}$ outcome class and Sprague–Grundy nimber. Therefore `$d$-Distance $k$-Coloring` is $\mathbf{PSPACE}$-complete for all $d \ge 1$ and $k \ge 1$. $\blacksquare$
