# Disproof of Continuity (Converse of Prop. 2) for Coinductive Global Bisimulation Distances

**Target:** David Romero-Hernández, David de Frutos-Escrig, and Dario Della Monica, *"Proving Continuity of Coinductive Global Bisimulation Distances: A Never Ending Story"*, `arXiv:1512.06944v1` (*PROLE 2015*; *EPTCS* 200:48–63, `doi:10.4204/EPTCS.200.4`), Section 3 (`main.tex`, L242–255, L286):

> **Proposition 2 (`ccd_projection`):** *"For any $\alpha$-ccd $\mathcal{D}$, the projected family $\pi(\mathcal{D}) = \{(\pi_n(t), \pi_n(t'), d) \mid (t, t', d) \in \mathcal{D},\; n \in \mathbb{N}\}$ is an $\alpha$-ccd. Hence, it holds $t \equiv_d^\alpha t' \Rightarrow \pi_n(t) \equiv_d^\alpha \pi_n(t')$ for each $n \in \mathbb{N}$."*
>
> **Conjecture (L254, L286):** *"We conjecture that the converse of Prop.~\ref{ccd_projection}, asserting the continuity of our coinductive distance, is also valid."* — i.e., for all $(\mathbb{A}, \mathbf{d})$, $\alpha \in (0, 1]$, $d \in \mathbb{R}^+$, and $t, t' \in \mathrm{FyTrees}(\mathbb{A})$,
> $$\big(\forall n \in \mathbb{N},\; \pi_n(t) \equiv_d^\alpha \pi_n(t')\big) \implies t \equiv_d^\alpha t'.$$

**Verdict:** **FALSE.** We construct an explicit bounded metric space $(\mathbb{A}, \mathbf{d})$ (diameter $100$, no $\infty$ distances), discount factor $\alpha = \frac{1}{2}$, bound $d = 13$, and two regular finitary trees $t, t' \in \mathrm{FyTrees}(\mathbb{A})$ (first-level width $4$, width $1$ at all deeper levels; unfolded from 5-state finitely branching LTSs) such that:
1. $\pi_n(t) \equiv_{13}^{1/2} \pi_n(t')$ for **every** $n \in \mathbb{N}$ (in fact, $\pi_n(t) \rightsquigarrow_{1/2,\, 13 - \frac{13}{4} \cdot 2^{-n}} \pi_n(t')$ for all $n \ge 2$), yet
2. $t \not\equiv_{13}^{1/2} t'$ (no $\frac{1}{2}$-ccd $\mathcal{D}$ can contain $(t, t', 13)$).

*(The exact same construction works for every $\alpha \in (0, 1)$ by setting $\mathbf{d}(u_0, v_0) := 5/\alpha$, $\mathbf{d}(u, v) := 2(1-\alpha)/\alpha$, cross-component distance $M_\alpha := \max(100, \lceil 14/\alpha \rceil)$, and choosing $k(n) \ge 2$ with $6 \cdot 2^{-k(n)} < 2\alpha^{n-1}$ for each $n \ge 2$; then $\alpha M_\alpha \ge 14 > 11$ preserves level-2 isolation, $M_\alpha > \max(2, 5/\alpha, 2(1-\alpha)/\alpha)$ preserves the triangle inequality, $\sum_{j=2}^n \alpha^{j-1}\mathbf{d}(u,v) = 2 - 2\alpha^{n-1} \to 2$, and the total cost on $\pi_n$ is $13 + 6\cdot 2^{-k(n)} - 2\alpha^{n-1} < 13$.)*

---

## 1. Construction

Define the action set $\mathbb{A}$ as the disjoint union of four components:
$$\mathbb{A} := \underbrace{\big(\{a, b, c\} \cup \{c_k : k \ge 2\}\big)}_{\mathbb{A}_1} \;\sqcup\; \underbrace{\{u_0, v_0\}}_{\mathbb{A}_2} \;\sqcup\; \underbrace{\{e\}}_{\mathbb{A}_3} \;\sqcup\; \underbrace{\{u, v\}}_{\mathbb{A}_4}.$$
Assign positive weights $r_a := r_b := r_c := 1$ and $r_{c_k} := 2^{-k}$ ($k \ge 2$) on $\mathbb{A}_1$. Define the metric $\mathbf{d} : \mathbb{A} \times \mathbb{A} \to \mathbb{R}^+$ by $\mathbf{d}(x, x) := 0$ and, for distinct $x \neq y$:
$$\mathbf{d}(x, y) := \begin{cases}
r_x + r_y & \text{if } x, y \in \mathbb{A}_1, \\
10 & \text{if } \{x, y\} = \{u_0, v_0\}, \\
2 & \text{if } \{x, y\} = \{u, v\}, \\
100 & \text{if } x, y \text{ lie in distinct components } \mathbb{A}_i \neq \mathbb{A}_j.
\end{cases}$$

**Metric verification:** Clearly $\mathbf{d}$ is symmetric, $\mathbf{d}(x, y) = 0 \iff x = y$, and $0 \le \mathbf{d}(x, y) \le 100$ for all $x, y \in \mathbb{A}$. For the triangle inequality $\mathbf{d}(x, z) \le \mathbf{d}(x, y) + \mathbf{d}(y, z)$ (assuming $x, y, z$ distinct):
- If $x, y, z \in \mathbb{A}_1$: $\mathbf{d}(x, y) + \mathbf{d}(y, z) = r_x + 2 r_y + r_z > r_x + r_z = \mathbf{d}(x, z)$.
- If $x, z$ lie in the same component $\mathbb{A}_i$ and $y \notin \mathbb{A}_i$: $\mathbf{d}(x, y) + \mathbf{d}(y, z) = 200 > 10 \ge \mathbf{d}(x, z)$.
- If $x, z$ lie in distinct components: at least one of $(x, y), (y, z)$ crosses components, so $\mathbf{d}(x, y) + \mathbf{d}(y, z) \ge 100 = \mathbf{d}(x, z)$.
*(No remaining case exists since $|\mathbb{A}_2| = |\mathbb{A}_4| = 2$ and $|\mathbb{A}_3| = 1$.)*

Note that $\mathbb{A}$ is countable and infinite (explicitly permitted in `1512.06944`: e.g., Example 1 uses $(\mathbb{N}, \mathbf{d})$, and L120 imposes no finiteness restriction on $\mathbb{A}$).

Now set $\alpha := \frac{1}{2}$, $d := 13$, and define the two finitary trees:
$$t := a u_0 + b u_0 + c u_0 + e u^\infty, \qquad t' := a v_0 + b v_0 + c v_0 + e v^\infty,$$
where $u_0$ denotes $u_0 \mathbf{0}$, $v_0$ denotes $v_0 \mathbf{0}$, and $u^\infty$ (resp. $v^\infty$) is the unique infinite unary tree with action $u$ (resp. $v$) at every level. Both $t$ and $t'$ belong to $\mathrm{FyTrees}(\mathbb{A})$ (in fact $\|t\|_k = \|t'\|_k = 4$ for all $k \ge 1$, and both are unfoldings of 5-state finitely branching LTSs).

---

## 2. Proof that $\pi_n(t) \equiv_{13}^{1/2} \pi_n(t')$ for Every $n \in \mathbb{N}$

- For $n = 0$: $\pi_0(t) = \mathbf{0} = \pi_0(t')$, so $\pi_0(t) \rightsquigarrow_{1/2, 0} \pi_0(t')$, hence $\pi_0(t) \equiv_{13}^{1/2} \pi_0(t')$.
- For $n = 1$: $\pi_1(t) = a + b + c + e = \pi_1(t')$, so $\pi_1(t) \rightsquigarrow_{1/2, 0} \pi_1(t')$, hence $\pi_1(t) \equiv_{13}^{1/2} \pi_1(t')$.
- For $n \ge 2$: $\pi_n(t) = a u_0 + b u_0 + c u_0 + e u^{n-1}$ and $\pi_n(t') = a v_0 + b v_0 + c v_0 + e v^{n-1}$. Set $k := n + 3 \ge 5$, so $c_k \in \mathbb{A}_1$ with $r_{c_k} = 2^{-(n+3)}$. Execute the following finite operational sequence (Def. 2 of `1512.06944`):
  1. Relabel $a, b, c$ to $c_k$ (three level-1 Rule 2 steps):
     $$a u_0 + b u_0 + c u_0 \rightsquigarrow c_k u_0 + c_k u_0 + c_k u_0, \qquad \text{cost} = \sum_{x \in \{a,b,c\}} (1 + r_{c_k}) = 3 + 3 \cdot 2^{-k}.$$
  2. Merge duplicates via two level-1 Rule 1 steps ($c_k u_0 + c_k u_0 + c_k u_0 \rightsquigarrow c_k u_0 + c_k u_0 \rightsquigarrow c_k u_0$): cost $= 0$.
  3. Relabel child $u_0$ to $v_0$ via one level-2 Rule 4+2 step ($c_k u_0 \rightsquigarrow c_k v_0$): cost $= \frac{1}{2} \mathbf{d}(u_0, v_0) = 5$.
  4. Duplicate via two level-1 Rule 1 steps ($c_k v_0 \rightsquigarrow c_k v_0 + c_k v_0 + c_k v_0$): cost $= 0$.
  5. Relabel the three copies of $c_k$ to $a, b, c$ (three level-1 Rule 2 steps):
     $$c_k v_0 + c_k v_0 + c_k v_0 \rightsquigarrow a v_0 + b v_0 + c v_0, \qquad \text{cost} = 3 + 3 \cdot 2^{-k}.$$
  6. Relabel $e u^{n-1} \rightsquigarrow e v^{n-1}$ via $n - 1$ steps at levels $2, 3, \dots, n$ (replacing $e v^{j-2} u^{n-j+1}$ by $e v^{j-1} u^{n-j}$ at level $j$):
     $$\text{cost} = \sum_{j=2}^{n} \Big(\frac{1}{2}\Big)^{j-1} \mathbf{d}(u, v) = \sum_{j=2}^{n} 2^{2-j} = 2 - 2^{2-n} = 2 - 4 \cdot 2^{-n}.$$

  *(Rule 3 context applies at every step while keeping the other component untouched.)* The total cost is
  $$(3 + 3 \cdot 2^{-k}) + 5 + (3 + 3 \cdot 2^{-k}) + (2 - 4 \cdot 2^{-n}) = 13 + 6 \cdot 2^{-(n+3)} - 4 \cdot 2^{-n} = 13 - \frac{13}{4} \cdot 2^{-n} < 13.$$
  Hence $\pi_n(t) \rightsquigarrow_{1/2, 13} \pi_n(t')$, and by Proposition 1 (`coincidence_finite_coinductive`), $\pi_n(t) \equiv_{13}^{1/2} \pi_n(t')$ for every $n \in \mathbb{N}$.

---

## 3. Proof that $t \not\equiv_{13}^{1/2} t'$

Suppose for contradiction that there exists a $\frac{1}{2}$-ccd $\mathcal{D}$ with $(t, t', 13) \in \mathcal{D}$. By Definition 4 (`finitary_case`), there is a **finite** coinductive transformation sequence
$$\mathcal{C} := t = t^0 \equiv_{d_1}^{\mathcal{D}, 1/2} t^1 \equiv_{d_2}^{\mathcal{D}, 1/2} \cdots \equiv_{d_m}^{\mathcal{D}, 1/2} t^m = t' \qquad \text{with } \sum_{i=1}^{m} d_i \le 13.$$

### Step 1: Component Splitting ($D_1 + D_3 \le 13$)

Because every distance between distinct components $\mathbb{A}_i \neq \mathbb{A}_j$ equals $100 > 13 \ge d_i$, every step $t^{i-1} \equiv_{d_i} t^i$ in $\mathcal{C}$ acts exclusively on summands whose root action lies in $\mathbb{A}_1$ or exclusively on summands whose root action lies in $\mathbb{A}_3$:
- Rule 1 (idempotency) duplicates or merges two *identical* summands (same root component).
- Rule 2 (relabeling) requires $\mathbf{d}(x, y) \le d_i \le 13 < 100$, so $x, y$ lie in the same component.
- Rule 3 (coinductive step) preserves the root action.

Writing each $t^i = t_1^i + t_3^i$ (where $t_1^i$ collects all $\mathbb{A}_1$-rooted summands and $t_3^i$ collects all $\mathbb{A}_3$-rooted summands — both nonempty for all $i$ since no rule deletes the last summand in a component), omitting no-op steps splits $\mathcal{C}$ into two finite coinductive sequences over $\mathcal{D}$:
- $\mathcal{C}_1$ witnessing $t_1 := a u_0 + b u_0 + c u_0$ to $t'_1 := a v_0 + b v_0 + c v_0$ with cost sum $D_1$,
- $\mathcal{C}_3$ witnessing $t_3 := e u^\infty$ to $t'_3 := e v^\infty$ with cost sum $D_3$,

with $D_1 + D_3 \le \sum_{i=1}^m d_i \le 13$. Set $\mathcal{D}' := \mathcal{D} \cup \{(t_1, t'_1, D_1), (t_3, t'_3, D_3)\}$. Every coinductive step in $\mathcal{C}_1$ and $\mathcal{C}_3$ uses a triple in $\mathcal{D} \subseteq \mathcal{D}'$, so $\mathcal{D}'$ is a $\frac{1}{2}$-ccd containing both $(t_1, t'_1, D_1)$ and $(t_3, t'_3, D_3)$.

### Step 2: Lower Bound $D_3 \ge 2$

Fix any $n \ge 2$. By Proposition 2 (`ccd_projection`) applied to $\mathcal{D}'$, $\pi_n(t_3) = e u^{n-1} \equiv_{D_3}^{1/2} e v^{n-1} = \pi_n(t'_3)$. By Proposition 1 (`coincidence_finite_coinductive`), there exists a finite operational sequence $s^0 \rightsquigarrow^1_{1/2, \delta_1} s^1 \rightsquigarrow^1_{1/2, \delta_2} \cdots \rightsquigarrow^1_{1/2, \delta_L} s^L$ from $e u^{n-1}$ to $e v^{n-1}$ with $\sum_{\ell=1}^L \delta_\ell \le D_3$.

For each level $j \in \{2, \dots, n\}$, let $\mathrm{Lbl}_j(s)$ be the set of action labels occurring on level-$j$ edges of $s$, and let $G_j$ be the undirected graph on $\mathbb{A}$ whose edges are the pairs $\{x, y\}$ relabeled by level-$j$ Rule 2 steps in the sequence. Let $C_j \subseteq \mathbb{A}$ be the connected component of $v$ in $G_j$. We claim $\mathrm{Lbl}_j(s^\ell) \cap C_j \neq \emptyset$ for all $\ell = L, L-1, \dots, 0$:
- At $\ell = L$: $\mathrm{Lbl}_j(s^L) = \{v\} \subseteq C_j$.
- Going from $\ell + 1$ to $\ell$: idempotency steps (at any level) preserve the *set* $\mathrm{Lbl}_j$ unchanged; relabeling steps at levels $\neq j$ leave $\mathrm{Lbl}_j$ unchanged; a level-$j$ relabeling step $x \to y$ satisfies $\{x, y\} \in E(G_j)$, so if $y \in C_j$ then $x \in C_j$ as well.

At $\ell = 0$, $\mathrm{Lbl}_j(s^0) = \{u\}$, so $u \in C_j$. Taking a simple path from $u$ to $v$ in $G_j$ (distinct edges, each realized by at least one level-$j$ step of cost $\ge 2^{1-j} \mathbf{d}(x, y)$), the triangle inequality gives
$$\sum_{\text{level}(\ell) = j} \delta_\ell \ge 2^{1-j} \mathbf{d}(u, v) = 2^{2-j}.$$
Because the sets of steps at distinct levels $j \in \{2, \dots, n\}$ are disjoint,
$$D_3 \ge \sum_{\ell=1}^L \delta_\ell \ge \sum_{j=2}^{n} 2^{2-j} = 2 - 2^{2-n}.$$
Since this holds for every $n \ge 2$, we obtain **$D_3 \ge 2$**, and hence **$D_1 \le 13 - D_3 \le 11$**.

### Step 3: Strict Lower Bound $D_1 > 11$ (Contradiction)

Because $t_1$ and $t'_1$ are finite trees of depth $2$, $\pi_2(t_1) = t_1$ and $\pi_2(t'_1) = t'_1$. Applying Proposition 2 (`ccd_projection`) to $\mathcal{D}'$ and then Proposition 1 (`coincidence_finite_coinductive`) yields a finite operational sequence
$$\mathcal{S} := t_1 = s^0 \rightsquigarrow^1_{1/2, \delta_1} s^1 \rightsquigarrow^1_{1/2, \delta_2} \cdots \rightsquigarrow^1_{1/2, \delta_L} s^L = t'_1 \qquad \text{with } \sum_{\ell=1}^L \delta_\ell \le D_1 \le 11.$$

Because $\sum \delta_\ell \le 11 < 50 = \frac{1}{2} \cdot 100$ (and $11 < 100$), every level-1 action in every $s^\ell$ lies in $\mathbb{A}_1$, and every level-2 action in every $s^\ell$ lies in $\mathbb{A}_2 = \{u_0, v_0\}$. (We omit trivial no-op steps $x \to x$ and level-$\ge 3$ steps $\mathbf{0} \leftrightarrow \mathbf{0}+\mathbf{0}$, and note that any multi-branch Rule 1 idempotency step $w \leftrightarrow w + w$ decomposes into single-branch Rule 1 steps, leaving every branch $x r$ with a nonempty continuation $r$ and no step of level $\ge 3$.)

Let $\mathcal{G} = (S_0 \sqcup \cdots \sqcup S_L, E)$ be the multi-stage graph representing $\mathcal{S}$ at level 1: each node $p \in S_\ell$ corresponds to a summand $x_p r_p$ of $s^\ell$, carrying root label $\mathrm{lab}(p) := x_p \in \mathbb{A}_1$ and nonempty level-2 label set $\mathrm{Act}(p) := \mathrm{Lbl}_1(r_p) \subseteq \{u_0, v_0\}$ (so $\mathrm{Act}(p) \in \{\{u_0\}, \{v_0\}, \{u_0, v_0\}\}$). Every edge $(p, q) \in E$ between $S_{\ell-1}$ and $S_\ell$ arises from:
- an identity/spectator summand (cost $0$, $\mathrm{lab}(p) = \mathrm{lab}(q)$, $\mathrm{Act}(p) = \mathrm{Act}(q)$),
- a level-1 idempotency split or merge (cost $0$, $\mathrm{lab}(p) = \mathrm{lab}(q)$, $\mathrm{Act}(p) = \mathrm{Act}(q)$),
- a level-1 relabeling (step cost $\delta_\ell \ge \mathbf{d}(\mathrm{lab}(p), \mathrm{lab}(q))$, $\mathrm{Act}(p) = \mathrm{Act}(q)$),
- a level-2 idempotency step inside $r_p$ (cost $0$, $\mathrm{lab}(p) = \mathrm{lab}(q)$, $\mathrm{Act}(p) = \mathrm{Act}(q)$), or
- a level-2 relabeling step $u_0 \leftrightarrow v_0$ inside $r_p$ (step cost $\delta_\ell \ge \frac{1}{2} \mathbf{d}(u_0, v_0) = 5$, $\mathrm{lab}(p) = \mathrm{lab}(q)$).

In particular, $\mathcal{G}$ is **tsc**: every node $s_a, s_b, s_c \in S_0$ reaches some node in $S_L$, and every node $t_a, t_b, t_c \in S_L$ is reachable from some node in $S_0$ (since every node in every stage has in-degree $\ge 1$ for $\ell \ge 1$ and out-degree $\ge 1$ for $\ell < L$). Moreover, letting $K$ be the number of level-2 relabeling steps in $\mathcal{S}$ and $E_{\mathrm{lvl1}}$ the set of all edges of $\mathcal{G}$ other than the $K$ level-2 relabeling edges, we have
$$D_1 \ge \sum_{\ell=1}^L \delta_\ell \ge 5K + \sum_{(p, q) \in E_{\mathrm{lvl1}}} \mathbf{d}(\mathrm{lab}(p), \mathrm{lab}(q)).$$
*(Every non-identity level-1 step contributes exactly one edge with nonzero $\mathbf{d}(\mathrm{lab}(p), \mathrm{lab}(q))$ to $E_{\mathrm{lvl1}}$; all idempotency and identity edges have $\mathbf{d}(\mathrm{lab}(p), \mathrm{lab}(q)) = 0$.)*

We analyze the four exhaustive cases for $K$:

- **$K = 0$:** Every edge of $\mathcal{G}$ preserves $\mathrm{Act}(\cdot)$. Since every $p \in S_0$ has $\mathrm{Act}(p) = \{u_0\}$ while every $q \in S_L$ has $\mathrm{Act}(q) = \{v_0\}$, no node in $S_0$ can reach $S_L$, contradicting tsc.
- **$K \ge 3$:** Then $D_1 \ge 5K \ge 15 > 11$, contradiction.
- **$K = 2$:** Let $e_1 = (v_1^-, v_1^+)$ and $e_2 = (v_2^-, v_2^+)$ be the two level-2 relabeling edges. For each $w \in \{a, b, c\}$, follow a directed path in $\mathcal{G}$ from $s_w \in S_0$ to $S_L$ and stop at the first node $p$ whose successor edge changes $\mathrm{Act}$ (which must be $e_1$ or $e_2$, so $p \in \{v_1^-, v_2^-\}$). By the Pigeonhole Principle, two distinct nodes $s_p, s_q \in S_0$ (with distinct labels $p, q \in \{a, b, c\}$) reach the same vertex $v_j^-$ using only edges of $E_{\mathrm{lvl1}}$. Hence $s_p$ and $s_q$ lie in the same connected component of the undirected graph $(V(\mathcal{G}), E_{\mathrm{lvl1}})$. Taking a simple path between $s_p$ and $s_q$ in $E_{\mathrm{lvl1}}$ and applying the triangle inequality gives $\sum_{e \in E_{\mathrm{lvl1}}} \mathbf{d}(e) \ge \mathbf{d}(p, q) = 2$, so $D_1 \ge 5(2) + 2 = 12 > 11$, contradiction.
- **$K = 1$:** Let $e^* = (v^-, v^+)$ be the unique level-2 relabeling edge in $\mathcal{G}$, connecting $v^- \in S_{\ell^*-1}$ to $v^+ \in S_{\ell^*}$ (for some $1 \le \ell^* \le L$). Let $E_U$ be the edges of $\mathcal{G}$ between stages $0, \dots, \ell^* - 1$, and $E_V$ the edges of $\mathcal{G}$ between stages $\ell^*, \dots, L$. Clearly $E_U, E_V \subseteq E_{\mathrm{lvl1}}$ are **disjoint**.
  - For each $w \in \{a, b, c\}$, any directed path in $\mathcal{G}$ from $s_w \in S_0$ (with $\mathrm{Act} = \{u_0\}$) to $S_L$ (with $\mathrm{Act} = \{v_0\}$) must traverse the unique $\mathrm{Act}$-changing edge $e^* = (v^-, v^+)$, so its prefix in $E_U$ connects $s_w$ to $v^-$.
  - Let $R_U$ be the set of nodes in $S_0 \sqcup \cdots \sqcup S_{\ell^*-1}$ that can reach $v^-$ via $E_U$. Selecting one outgoing edge $(p, \mathrm{par}(p)) \in E_U$ decreasing shortest-path distance to $v^-$ by $1$ for each $p \in R_U \setminus \{v^-\}$ yields a directed tree (in-arborescence) $T_U \subseteq E_U$ rooted at $v^-$ and containing the three distinct nodes $s_a, s_b, s_c$.
  - Contract every zero-cost edge $e = (p, q) \in T_U$ with $\mathrm{lab}(p) = \mathrm{lab}(q)$ to obtain a finite tree $\bar{T}_U$ whose vertices carry labels $\mathrm{lab}(\cdot) \in \mathbb{A}_1$ with $\mathrm{lab}(p) \neq \mathrm{lab}(q)$ on every edge $\{p, q\} \in E(\bar{T}_U)$. Because $s_a, s_b, s_c$ have pairwise distinct labels $a, b, c$, their images $\bar{s}_a, \bar{s}_b, \bar{s}_c$ are three distinct vertices of $\bar{T}_U$; hence $|V(\bar{T}_U)| \ge 3$.
  - By the Handshaking Lemma on the tree $\bar{T}_U$, $\sum_{v \in V(\bar{T}_U)} \deg_{\bar{T}_U}(v) = 2|V(\bar{T}_U)| - 2 \ge |V(\bar{T}_U)| + 1$, while every vertex has $\deg_{\bar{T}_U}(v) \ge 1$. Hence some vertex $v^* \in V(\bar{T}_U)$ satisfies $\deg_{\bar{T}_U}(v^*) \ge 2$. Because $r_x > 0$ for **every** $x \in \mathbb{A}_1$,
    $$\sum_{e \in E_U} \mathbf{d}(e) \ge \sum_{\{p, q\} \in E(\bar{T}_U)} \big(r_{\mathrm{lab}(p)} + r_{\mathrm{lab}(q)}\big) = \sum_{v \in V(\bar{T}_U)} \deg_{\bar{T}_U}(v) \, r_{\mathrm{lab}(v)} \ge r_a + r_b + r_c + r_{\mathrm{lab}(v^*)} = 3 + r_{\mathrm{lab}(v^*)} > 3.$$
  - By the exact symmetric argument backwards from $t_a, t_b, t_c \in S_L$ to $v^+$ inside $E_V$ (selecting one incoming edge per node decreasing shortest-path distance from $v^+$), we obtain $\sum_{e \in E_V} \mathbf{d}(e) > 3$.
  - Since $E_U$ and $E_V$ are disjoint subsets of $E_{\mathrm{lvl1}}$,
    $$D_1 \ge 5 + \sum_{e \in E_U} \mathbf{d}(e) + \sum_{e \in E_V} \mathbf{d}(e) > 5 + 3 + 3 = 11,$$
    contradicting $D_1 \le 11$.

In all cases we reach a contradiction. Therefore **$t \not\equiv_{13}^{1/2} t'$**, refuting the conjecture (converse of Prop. 2). $\square$

---

## 4. Non-Claims & Scope Notes

- This refutes the **literal fixed-$d$ converse of Proposition 2 (`ccd_projection`)** conjectured at `1512.06944` L254 & L286 ($\forall n \in \mathbb{N},\, \pi_n(t) \equiv_d^\alpha \pi_n(t') \implies t \equiv_d^\alpha t'$), using an infinite bounded metric space $(\mathbb{A}, \mathbf{d})$ (permitted by `1512.06944` L120 and Example 1).
- It does **not** refute the weaker infimum-limit equality $\inf\{d : t \equiv_d^\alpha t'\} = \sup_{n \in \mathbb{N}} \inf\{d : \pi_n(t) \equiv_d^\alpha \pi_n(t')\}$ (here both sides equal $13$), nor does it settle the fixed-$d$ converse when $\mathbb{A}$ is restricted to be finite (or compact).
