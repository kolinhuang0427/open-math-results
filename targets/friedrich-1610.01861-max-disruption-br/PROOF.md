# Exact Polynomial-Time Best Response Against Maximum Disruption Attacks on General Networks

## 1. Problem Statement, Citations, and Attribution

- **Source open problem:** Tobias Friedrich, Sven Ihde, Christoph Keßler, Pascal Lenzner, Stefan Neubert, and David Schumann, *"Efficient Best-Response Computation for Strategic Network Formation under Attack"*, `arXiv:1610.01861v2` [cs.GT] (22 May 2017; *SAGT 2017*, *LNCS* 10504, pp. 199–211, `doi:10.1007/978-3-319-66700-3_16`; *SPAA 2017* brief announcement, `doi:10.1145/3087556.3087594`), Section "Conclusion / Future Work" (`Conclusion.tex`, L12):
  > "Settling the complexity of computing a best response strategy with respect to the maximum disruption adversary is left as an open problem."
- **Underlying model:** Sanjeev Goyal, Shahin Jabbari, Michael Kearns, Sanjeev Khanna, and Jamie Morgenstern, *"Strategic Network Formation with Attack and Immunization"*, *WINE 2016*, *LNCS* 10123, pp. 429–443 (`doi:10.1007/978-3-662-54110-4_30`; `arXiv:1511.05196`).
- **Partial prior art (explicitly credited):** Carme Àlvarez and Arnau Messegué, *"Computing a Best Response against a Maximum Disruption Attack"*, `arXiv:2302.05348v1` (10 February 2023, 35 pp.), gave a polynomial-time dynamic program for the **connected** initial-network case (when the graph formed by all players other than the active player $u$ is connected) and explicitly left the **general (disconnected)** initial-network case open in its concluding paragraph. Related literature checks confirm no settlement of the general case in Niebo Zhang's 2021 UPC BSc thesis (handle `2117/350198`, maximum carnage and random attack only, explicitly leaving maximum disruption open) or in Doubez, Lenzner, and Wunderlich (*AAAI 2026*, 40(20):16855–16862, `doi:10.1609/aaai.v40i20.38730`, `arXiv:2511.10845v1`, which proves post-attack equilibrium social-welfare bounds and cites `arXiv:2302.05348` for best-response complexity).

**Result of this document.** We give a complete, self-contained exact polynomial-time algorithm computing a best response against the maximum disruption adversary for **every** initial strategy profile (connected or disconnected, with arbitrary pre-existing incoming edges $N_{\mathrm{in}}(u)$ bought by other players to $u$, and arbitrary rational link cost $\alpha \ge 0$ and immunization cost $\beta \ge 0$), under **both** tie-breaking conventions:
1. **Node-uniform targeting** (the initial definition in `arXiv:2302.05348v1`, `main.tex` L224, L237, before its shift to unweighted meta-nodes/region-uniform targeting at L290–291): the adversary chooses uniformly at random a vulnerable vertex from the union of vulnerable regions minimizing post-attack social welfare.
2. **Region-uniform targeting** (the exact definition in Goyal et al. [WINE 2016], `arXiv:1511.05196`, `adversary-examples.tex` Definition `def:max-disruption` L54–63, and Doubez–Lenzner–Wunderlich [AAAI 2026], `arXiv:2511.10845v1`, `aaai26_arxiv_version.tex` L168): the adversary chooses uniformly at random a vulnerable region minimizing post-attack social welfare.

Unlike maximum carnage (where all tied regions have identical cardinality), maximum disruption allows tied optimal regions of *different* sizes (see Section 5), so the two conventions genuinely differ. Both are solved by the exact same dynamic program by changing a single vertex-region weight function $\omega(W)$.

---

## 2. Formal Model and Notation

Let $V$ be a finite set of $n \ge 1$ players, let $u \in V$ be the active player, and fix the strategies $s_{-u} = \{(S_v, i_v)\}_{v \in V \setminus \{u\}}$ of all other players, where $S_v \subseteq V \setminus \{v\}$ and $i_v \in \{0, 1\}$. Let $\alpha, \beta \in \mathbb{Q}_{\ge 0}$ be the link and immunization costs.

Define the set of pre-existing incoming neighbors $N_{\mathrm{in}}(u) := \{v \in V \setminus \{u\} : u \in S_v\}$. For any strategy $(S, i)$ of player $u$ (with $S \subseteq V \setminus \{u\}$ and $i \in \{0, 1\}$), let $G(S, i)$ be the simple undirected graph on $V$ with edge set

$$E(S, i) := \bigl\{\{v, w\} : w \in S_v,\ v \neq u\bigr\} \cup \bigl\{\{u, w\} : w \in S\bigr\}.$$

(Multi-edges do not alter connectivity; buying an edge to $w \in N_{\mathrm{in}}(u)$ leaves $G(S, i)$ unchanged at cost $\alpha \ge 0$, so without loss of generality $S \subseteq V \setminus (\{u\} \cup N_{\mathrm{in}}(u))$.)

Set $i_u := i$, and partition $V$ into the immunized set $\mathcal{I} := \{v \in V : i_v = 1\}$ and the vulnerable set $\mathcal{U} := V \setminus \mathcal{I}$. The *vulnerable regions* $\mathcal{R}_{\mathcal{U}}(S, i)$ are the connected components of the induced subgraph $G(S, i)[\mathcal{U}]$. For each $W \in \mathcal{R}_{\mathcal{U}}(S, i)$, attacking any vertex in $W$ destroys all of $W$, leaving the graph $G(S, i) \setminus W$. Define

$$\Delta(W, S, i) := \sum_{K \in \mathrm{comp}(G(S, i) \setminus W)} |K|^2.$$

Since the post-attack social welfare after removing $W$ equals $\sum_{v \in V \setminus W} |CC_v(W, S, i)| - \sum_{v \in V}(\alpha|S_v| + i_v\beta) = \Delta(W, S, i) - \sum_{v \in V}(\alpha|S_v| + i_v\beta)$, and the cost sum does not depend on $W$, the vulnerable regions minimizing post-attack social welfare are precisely

$$\mathcal{A}(S, i) := \arg\min_{W \in \mathcal{R}_{\mathcal{U}}(S, i)} \Delta(W, S, i).$$

For each $W \in \mathcal{R}_{\mathcal{U}}(S, i)$, let $|CC_u(W, S, i)|$ be the size of the connected component containing $u$ in $G(S, i) \setminus W$ (defined as $0$ if $u \in W$). Define the region weight

$$\omega(W) := \begin{cases} |W| & \text{(node-uniform targeting)}, \\ 1 & \text{(region-uniform targeting)}. \end{cases}$$

When $\mathcal{R}_{\mathcal{U}}(S, i) \neq \emptyset$, let $A_{\mathrm{tot}}(S, i) := \sum_{W \in \mathcal{A}(S, i)} \omega(W) \in \{1, \dots, n\}$. Player $u$'s utility is

$$U(u, S, i) := -\alpha |S| - i\beta + \frac{1}{A_{\mathrm{tot}}(S, i)} \sum_{W \in \mathcal{A}(S, i)} \omega(W)\, |CC_u(W, S, i)|.$$

When $\mathcal{R}_{\mathcal{U}}(S, i) = \emptyset$ (every vertex is immunized), no attack occurs and $U(u, S, i) := -\alpha |S| - i\beta + |CC_u(\emptyset, S, i)|$.

**Component partition.** Consider $G(\emptyset, i) \setminus \{u\}$ (with $i_u = i$ fixed). Partition its connected components into:
- Pre-attached components $\mathcal{P} := \{C : C \cap N_{\mathrm{in}}(u) \neq \emptyset\}$, merged with $u$ into $C_0 := \{u\} \cup \bigcup_{C \in \mathcal{P}} C$ (so $C_0$ is connected in $G(\emptyset, i)$ and $|C_0| \ge 1$).
- Free components $\mathcal{F} = \mathcal{F}_I \sqcup \mathcal{F}_U \sqcup \mathcal{F}_{\mathrm{mix}}$, where $\mathcal{F}_I$ consists of purely immunized components ($C \subseteq \mathcal{I}$), $\mathcal{F}_U$ consists of purely vulnerable components ($C \subseteq \mathcal{U}$), and $\mathcal{F}_{\mathrm{mix}}$ consists of components containing both immunized and vulnerable vertices.

**Meta-graphs.** For any connected vertex subset $C \subseteq V$ (with fixed immunization vector $i_v$), the *meta-graph* $G'(C)$ is the simple bipartite graph whose vertices (*meta-nodes*) are the maximal connected components of $C[\mathcal{I} \cap C]$ (*immunized meta-nodes*) and of $C[\mathcal{U} \cap C]$ (*vulnerable meta-nodes*), with an edge between two meta-nodes iff $G(\emptyset, i)$ has an edge joining a vertex of one to a vertex of the other. For each meta-node $m$, write $|m|$ for its number of original vertices. Every vertex in a vulnerable meta-node of $C$ belongs to the same vulnerable region (equal to $m$ whenever $u \notin m$).

**Trivial cases.**
- If $n = 1$, then $S = \emptyset$ and the optimum is $\max\{0, 1 - \beta\}$ ($i = 0$ gives $0$; $i = 1$ gives $1 - \beta$).
- If every $v \in V \setminus \{u\}$ is immunized, then for $i = 1$ we have $\mathcal{R}_{\mathcal{U}} = \emptyset$ and $U(u, S, 1) = |C_0| - \beta + \sum_{C \in \mathcal{F}_I : S \cap C \neq \emptyset} |C| - \alpha |S|$, so an optimal $i = 1$ choice buys one vertex from each $C \in \mathcal{F}_I$ satisfying $|C| - \alpha > 0$ (and none from $C_0$). For $i = 0$, $\mathcal{U} = \{u\}$ is uniquely attacked with $|CC_u| = 0$, so $S = \emptyset$ yields $0$ (handled identically by the general $i = 0$ DP below).

---

## 3. Main Theorem

> **Theorem 1.** Given $n$, $u$, $s_{-u}$, and $\alpha, \beta \in \mathbb{Q}_{\ge 0}$, an exact best-response strategy $(S^*, i^*)$ maximizing $U(u, S, i)$ under either node-uniform or region-uniform maximum disruption targeting can be computed in $O(n^{10})$ exact rational arithmetic operations and $O(n^5)$ space (with all intermediate rationals having bit-length $O(\log n + \mathrm{bitlen}(\alpha) + \mathrm{bitlen}(\beta))$).

---

## 4. Structural Lemmas and Complete Proofs

Throughout, fix $i \in \{0, 1\}$ and write $S_C := S \cap C$ for $C \in \mathcal{F}$ and $S_0 := S \cap (C_0 \setminus \{u\})$. For $i = 0$, let $W_{u0}$ be the vulnerable region of $u$ in $G(\emptyset, 0)$ (so $u \in W_{u0} \subseteq C_0$), and let $\mathcal{K}_0 := \mathrm{comp}(C_0 \setminus W_{u0})$. Note that every vertex of each $K \in \mathcal{K}_0$ that is adjacent to $W_{u0}$ in $G(\emptyset, 0)$ is necessarily immunized (otherwise it would belong to $W_{u0}$). For any strategy $(S, 0)$, let $W_u(S)$ denote the vulnerable region of $u$ in $G(S, 0)$.

### Lemma 1 (At most one link per meta-node)

Let $C$ be a component in $\{C_0\} \cup \mathcal{F}$ (for $i = 1$) or in $\mathcal{K}_0 \cup \mathcal{F}$ (for $i = 0$). Let $F_C \subseteq C$ be the set of vertices already connected to $u$ (for $C \in \mathcal{F}$, $F_C = \emptyset$; for $C = C_0$ at $i = 1$, $F_{C_0} = \{u\} \cup N_{\mathrm{in}}(u)$; for $C = K \in \mathcal{K}_0$ at $i = 0$, $F_K = \{x \in K : N_{G(\emptyset, 0)}(x) \cap W_{u0} \neq \emptyset\} \subseteq \mathcal{I}$). For any strategy $(S, i)$:
1. If $S$ contains two distinct vertices $x, y$ in the same meta-node $m$ of $G'(C)$, then removing $y$ preserves $U(u, \cdot, i)$ or increases it by $\alpha \ge 0$.
2. If $m$ intersects $F_C$ and $S$ contains any vertex $x \in m$, then removing $x$ preserves $U(u, \cdot, i)$ or increases it by $\alpha \ge 0$.
3. For $i = 0$, if $S$ contains any vertex $x \in W_{u0} \setminus \{u\}$, then removing $x$ preserves $U(u, \cdot, 0)$ or increases it by $\alpha \ge 0$ (since $W_{u0}$ is already a connected vulnerable region containing $u$, deleting $\{u, x\}$ preserves $\mathcal{R}_{\mathcal{U}}(S, 0)$, $\Delta(R, S, 0)$, and $|CC_u(R, S, 0)|$ for every vulnerable region $R$).

*Proof.* Consider deleting $y$ (respectively $x$) to form $S'$, and let $R \in \mathcal{R}_{\mathcal{U}}(S, i)$ be any vulnerable region. Because $m$ is a connected subset of either $\mathcal{I}$ or $\mathcal{U}$, either $m \subseteq R$ or $m \cap R = \emptyset$.
- First observe that $\mathcal{R}_{\mathcal{U}}(S', i) = \mathcal{R}_{\mathcal{U}}(S, i)$: if $m$ is immunized, deleting an edge incident to $m$ does not affect $G[\mathcal{U}]$; if $m$ is vulnerable, in case (1) $x \in m$ remains linked to $u$ so $m$ stays in the same component of $G[\mathcal{U}]$ as before (namely $W_u(S)$ if $i = 0$ and $m$ was linked to $u$, or $m$ itself otherwise), and in case (2) $m \cap F_C \neq \emptyset$ implies $m$ already meets $u$ via $F_C$ (in fact in case (2) only $C = C_0$ at $i = 1$ can have a vulnerable $m$ hitting $N_{\mathrm{in}}(u)$; since $u \in \mathcal{I} \notin \mathcal{U}$, deleting an edge incident to $u$ never alters $G[\mathcal{U}]$ and trivially preserves $\mathcal{R}_{\mathcal{U}}$, while the pre-existing edge $\{u, z\}$ with $z \in m \cap N_{\mathrm{in}}(u)$ survives in $G(S', 1) \setminus R$ for every $R \neq m$).
- If $m \subseteq R$, then all edges between $u$ and $m$ disappear in both $G(S, i) \setminus R$ and $G(S', i) \setminus R$, so the two graphs are identical.
- If $m \cap R = \emptyset$, then $m$ induces a connected subgraph of $G(S', i) \setminus R$ containing both $x$ (or $z \in m \cap F_C$, which is connected to $u$ in $G(S', i) \setminus R$ because either $i = 1$ and $z \in \{u\} \cup N_{\mathrm{in}}(u)$, or $i = 0$ and $z$ has a neighbor in $W_{u0}$, which is disjoint from $R$ since $R \neq W_u(S)$) and the deleted vertex. Hence $u$ lies in the same connected component of $G(S', i) \setminus R$ as $m$, so the connected-component partition of $V \setminus R$ is identical in $G(S, i) \setminus R$ and $G(S', i) \setminus R$.

Thus $\Delta(R, S', i) = \Delta(R, S, i)$ and $|CC_u(R, S', i)| = |CC_u(R, S, i)|$ for every vulnerable region $R$, so $\mathcal{A}(S', i) = \mathcal{A}(S, i)$, while $|S'| = |S| - 1$ changes cost by $-\alpha \le 0$. $\square$

By Lemma 1, we may identify each meta-node $m$ not meeting $F_C$ with one arbitrary representative vertex $\mathrm{rep}(m) \in m$, and treat any meta-node meeting $F_C$ as *forced-linked* at cost $0$ (with no paid link ever bought in it). Note that in $C_0$ at $i = 1$, $u$ belongs to an immunized meta-node, so any meta-node of $C_0$ meeting $F_{C_0}$ that is vulnerable must be adjacent to $u$'s immunized meta-node; in each $K \in \mathcal{K}_0$ at $i = 0$, every meta-node meeting $F_K$ is immunized.

---

### Lemma 2 (Bipartite meta-tree via contracted block-cut tree)

Let $G' = G'(C)$ be a connected meta-graph on $|V(G')| \ge 2$ meta-nodes, and let $U_{\mathrm{art}} \subseteq V(G')$ be the set of vulnerable meta-nodes that are cut-vertices (articulation points) of $G'$. Let $\mathcal{BC}(G')$ be the block-cut tree of $G'$, whose vertices are the blocks (maximal $2$-connected subgraphs and bridges) and all cut-vertices of $G'$.

Define $T(G')$ by contracting each connected component of the forest $\mathcal{BC}(G') \setminus U_{\mathrm{art}}$ into a single **block-group** node $B_p$ (whose meta-node set is the union of all blocks in that component), leaving each $w \in U_{\mathrm{art}}$ as a **cut** node, with an edge $\{B_p, w\}$ iff $w \in B_p$. Then:
1. $T(G')$ is a bipartite tree with parts $\mathcal{B} = \{B_1, \dots, B_r\}$ and $U_{\mathrm{art}}$.
2. Every $w \in U_{\mathrm{art}}$ is assigned ownership of $\{w\}$, and every meta-node in $V(G') \setminus U_{\mathrm{art}}$ belongs to a unique $B_p \in \mathcal{B}$ and is assigned ownership of $B_p$. Thus the owned sets partition $V(G')$, and their vertex-size sums partition $|C|$.
3. Every $B_p \in \mathcal{B}$ owns at least one immunized meta-node, so $|V(T(G'))| \le |V(G')| \le |C|$ and $|E(T(G'))| < |C|$.
4. For every $B_p \in \mathcal{B}$ and every single vulnerable meta-node $v \in V(G')$, the induced subgraph $G'[B_p \setminus \{v\}]$ is connected.
5. For every $w \in U_{\mathrm{art}}$, removing $w$ from $G'$ yields connected components whose vertex sets are in bijection with the connected components of $T(G') \setminus \{w\}$ (each component's meta-node set is the union of the owned sets of the corresponding tree component).
6. For any non-articulation vulnerable meta-node $v \in V(G') \setminus U_{\mathrm{art}}$, $G' \setminus \{v\}$ is connected.

*(If $|V(G')| = 1$, take $T(G')$ to be a single node $B_1$ owning the unique meta-node.)*

*Proof.*
1. $\mathcal{BC}(G')$ is a tree, and contracting pairwise vertex-disjoint connected subtrees of a tree always yields a tree. Because cut-vertices form an independent set in $\mathcal{BC}(G')$, $U_{\mathrm{art}}$ is an independent set in $T(G')$, and two distinct components of $\mathcal{BC}(G') \setminus U_{\mathrm{art}}$ share no edge, so $\mathcal{B}$ is also an independent set. Thus $T(G')$ is a bipartite tree.
2. Each non-cut vertex of $G'$ lies in a unique block of $G'$, and each immunized cut-vertex $z \notin U_{\mathrm{art}}$ lies in $\mathcal{BC}(G') \setminus U_{\mathrm{art}}$ together with all blocks containing $z$, so all those blocks lie in the same connected component of $\mathcal{BC}(G') \setminus U_{\mathrm{art}}$. Hence every $m \in V(G') \setminus U_{\mathrm{art}}$ belongs to a unique $B_p$. (A vertex $w \in U_{\mathrm{art}}$ lies in one block per incident $B_p$, and is owned solely by its node $w$ in $T(G')$.)
3. Since $|V(G')| \ge 2$ and $G'$ is connected and bipartite, every block of $G'$ contains at least one edge and hence at least one immunized meta-node. By (2), distinct $B_p \in \mathcal{B}$ own disjoint nonempty sets of immunized meta-nodes, so $|\mathcal{B}| \le |\mathcal{I}(G')|$ and $|V(T(G'))| = |\mathcal{B}| + |U_{\mathrm{art}}| \le |V(G')| \le |C|$.
4. Every block $H$ in $B_p$ is either a $2$-connected subgraph or a bridge, so $H \setminus \{v\}$ is connected for every vertex $v$ (and nonempty since $|H| \ge 2$). Any two adjacent blocks in the subtree of $\mathcal{BC}(G') \setminus U_{\mathrm{art}}$ defining $B_p$ share an *immunized* cut-vertex $z \neq v$, which survives in both blocks after removing $v$. Therefore $G'[B_p \setminus \{v\}]$ is connected.
5. In the block-cut tree $\mathcal{BC}(G')$, components of $G' \setminus \{w\}$ correspond bijectively to components of $\mathcal{BC}(G') \setminus \{w\}$. Contracting components of $\mathcal{BC}(G') \setminus U_{\mathrm{art}}$ preserves this bijection for every $w \in U_{\mathrm{art}}$ because none of the contracted subtrees contains $w$.
6. Immediate from the definition of $U_{\mathrm{art}}$. $\square$

*Remark.* Simply deleting $U_{\mathrm{art}}$ from $G'$ and taking components plus adjacent $U_{\mathrm{art}}$ nodes is **incorrect** in general: on the $6$-meta-node graph $I_1 - U_1 - I_2 - U_2 - I_1$ with pendant immunized leaves $I_3 - U_1$ and $I_4 - U_2$, both $U_1, U_2 \in U_{\mathrm{art}}$, so $G' \setminus U_{\mathrm{art}}$ splits $I_1$ and $I_2$ apart and produces a $4$-cycle $\{I_1, U_1, U_2\} - U_1 - \{I_2, U_1, U_2\} - U_2$. The contracted block-cut construction of Lemma 2 correctly merges $\{I_1, I_2, U_1, U_2\}$ into a single node $B_1$, yielding the path $B_2 - U_1 - B_1 - U_2 - B_3$.

---

### Lemma 3 (No non-articulation vulnerable links when $|S_C| \ge 2$, or in $C_0$ at $i = 1$)

Let $i = 1$, and let $C \in \{C_0\} \cup \mathcal{F}_{\mathrm{mix}}$ with $|V(G'(C))| \ge 2$. Suppose $(S, 1)$ satisfies Lemma 1 and buys a link to a non-articulation vulnerable meta-node $v \in U_1(C) := \{m \in \mathcal{U}(G'(C)) : m \notin U_{\mathrm{art}}\}$, and suppose either $C = C_0$ or $|S_C| \ge 2$. Then there exists an immunized meta-node $z \in \mathcal{I}(G'(C))$ adjacent to $v$ (in the same block-group $B_p$ owning $v$) such that setting $S' := (S \setminus \{\mathrm{rep}(v)\}) \cup \{\mathrm{rep}(z)\}$ (or $S' := S \setminus \{\mathrm{rep}(v)\}$ if $z$ is already linked or forced-linked to $u$) satisfies $U(u, S', 1) \ge U(u, S, 1)$.

*Proof.* Since $G'(C)$ is connected, bipartite, and has $|V(G'(C))| \ge 2$, $v$ has at least one neighbor $z$ in $G'(C)$, which must be immunized and therefore lies in the unique block-group $B_p$ owning $v$. Compare $G(S, 1)$ and $G(S', 1)$ for every vulnerable region $R$ (since $i = 1$, $\mathcal{R}_{\mathcal{U}}(S', 1) = \mathcal{R}_{\mathcal{U}}(S, 1)$):
- If $R \neq v$: both $v$ and $z$ and the edges joining $v$ to $z$ survive in $G \setminus R$. Hence $u$ is connected to $v$ in $G(S, 1) \setminus R$ iff $u$ is connected to $z$ in $G(S', 1) \setminus R$, so the connected-component partitions of $V \setminus R$ coincide.
- If $R = v$: since $v \notin U_{\mathrm{art}}$, $C \setminus v$ is connected in $G(\emptyset, 1) \setminus v$ (Lemma 2(6)). In $G(S, 1) \setminus v$, the hypothesis ($C = C_0$, where $u \in C_0 \setminus v$, or $|S_C| \ge 2$, so $S_C \setminus \{\mathrm{rep}(v)\} \neq \emptyset$) guarantees that $u$ is already connected to some vertex of $C \setminus v$, and hence to all of $C \setminus v$. In $G(S', 1) \setminus v$, the link to $\mathrm{rep}(z) \in C \setminus v$ also connects $u$ to the exact same component $C \setminus v$. All other components of $V \setminus v$ are unchanged.

Thus $\Delta(R, S', 1) = \Delta(R, S, 1)$ and $|CC_u(R, S', 1)| = |CC_u(R, S, 1)|$ for every $R$, while $|S'| \le |S|$ gives cost change $\le 0$. $\square$

*Note:* When $C \in \mathcal{F}_{\mathrm{mix}}$ and $|S_C| = 1$, replacing $v \in U_1(C)$ by $z$ is **invalid** because deleting $R = v$ disconnects $C \setminus v$ from $u$ under $S_C = \{\mathrm{rep}(v)\}$ (lowering $\Delta(v)$), whereas $C \setminus v$ stays connected to $u$ under $\{\mathrm{rep}(z)\}$. Section 5 shows this can make $S_C = \{\mathrm{rep}(v)\}$ uniquely optimal. Our algorithm therefore explicitly enumerates all single-meta-node choices $|S_C| = 1$ for every free mixed component $C \in \mathcal{F}_{\mathrm{mix}}$.

Also, by Lemma 2(4), for any $B_p \in \mathcal{B}$ in a component with $|S_C| \ge 2$ (or $C_0$, or $K \in \mathcal{K}_0$), every two immunized meta-nodes $z_1, z_2$ owned by $B_p$ lie in the same connected component of $G'(C) \setminus \{v\}$ for **every** vulnerable meta-node $v$, so at most one link into the immunized meta-nodes owned by $B_p$ is ever needed, and all owned immunized meta-nodes of $B_p$ are completely interchangeable (with cost $0$ if any immunized meta-node owned by $B_p$ is forced-linked, else cost $\alpha$ to buy one representative).

---

### Lemma 4 (No vulnerable links in mixed components when $i = 0$)

Let $i = 0$, and suppose $(S, 0)$ satisfies Lemma 1 and contains a link to a vertex $v$ belonging to a vulnerable meta-node $W \subseteq C$, where either $C \in \mathcal{F}_{\mathrm{mix}}$ or $C = K \in \mathcal{K}_0$. Then there exists an immunized vertex $z \in \mathcal{I} \cap C$ adjacent to $W$ such that setting $S' := (S \setminus \{v\}) \cup \{z\}$ (or $S' := S \setminus \{v\}$ if $z$ is already linked or forced-linked to $u$) satisfies $U(u, S', 0) \ge U(u, S, 0)$ under **both** node-uniform and region-uniform targeting.

*Proof.* Since $C$ is connected and contains at least one immunized vertex (for $C \in \mathcal{F}_{\mathrm{mix}}$ by definition; for $K \in \mathcal{K}_0$, every vertex of $K$ adjacent to $W_{u0}$ is immunized), some edge $\{x, z\}$ of $G(\emptyset, 0)$ joins a vertex $x \in W$ to an immunized vertex $z \in \mathcal{I} \cap C$. By Lemma 1, $S \cap W = \{v\}$ and $W \cap F_C = \emptyset$.

Let $W_u := W_u(S)$ be $u$'s vulnerable region in $G(S, 0)$, and put $W_u' := W_u \setminus W$. Because $W$ is a connected component of $G(\emptyset, 0)[\mathcal{U}]$ disjoint from $C_0$ and all other free components, $u \in W_u'$ (so $|W_u'| \ge 1$) and $|W| \ge 1$, and deleting $\{u, v\}$ splits $W_u$ into the two distinct vulnerable regions $W_u'$ and $W$ in $G(S', 0)$, leaving all other vulnerable regions unchanged:

$$\mathcal{R}_{\mathcal{U}}(S', 0) = \bigl(\mathcal{R}_{\mathcal{U}}(S, 0) \setminus \{W_u\}\bigr) \sqcup \{W_u', W\}.$$

Compare $\Delta$ and $|CC_u|$:
1. **Every $R \in \mathcal{R}_{\mathcal{U}}(S, 0) \setminus \{W_u\}$:** Vertices $u, x, z$, the subgraph $W$, and edge $\{x, z\}$ all survive in both $G(S, 0) \setminus R$ and $G(S', 0) \setminus R$. In $G(S, 0) \setminus R$, edge $\{u, v\}$ joins $u$ to $W$ and hence via $\{x, z\}$ to $z$; in $G(S', 0) \setminus R$, edge $\{u, z\}$ (or pre-existing attachment of $z$ to $u$) joins $u$ to $z$ and hence via $\{x, z\}$ to $W$. Thus both graphs have identical connected-component partitions, so $\Delta(R, S', 0) = \Delta(R, S, 0)$ and $|CC_u(R, S', 0)| = |CC_u(R, S, 0)|$.
2. **$R = W_u'$ in $G(S', 0)$:** Compare $H_0 := G(S, 0) \setminus W_u$ with $H_1 := G(S', 0) \setminus W_u'$. We have $V(H_1) = V(H_0) \sqcup W$ and $E(H_0) \subseteq E(H_1)$ (the only edge removed from $G(S, 0)$ is $\{u, v\}$, which is absent from $H_0$ because $u, v \in W_u$). Adding vertices and edges cannot decrease the sum of squared component sizes, and because $W$ is connected in $G(\emptyset, 0)[\mathcal{U}]$ and survives intact in $H_1$, all of $W$ lies inside a single component of $H_1$, contributing at least $|W|^2 \ge 1$ to the sum of squared component sizes (and strictly more if that component also meets $V(H_0)$). Therefore

   $$\Delta(W_u', S', 0) \ge \Delta(W_u, S, 0) + |W|^2 > \Delta(W_u, S, 0).$$

3. **$R = W$ in $G(S', 0)$:** Similarly, $H_2 := G(S', 0) \setminus W$ has $V(H_2) = V(H_0) \sqcup W_u'$ and $E(H_0) \subseteq E(H_2)$, and the connected set $W_u'$ survives intact inside a single component of $H_2$. Therefore

   $$\Delta(W, S', 0) \ge \Delta(W_u, S, 0) + |W_u'|^2 > \Delta(W_u, S, 0).$$

Now let $\Delta_0 := \min_{R \in \mathcal{R}_{\mathcal{U}}(S, 0)} \Delta(R, S, 0)$:
- If $W_u \notin \mathcal{A}(S, 0)$, then $\Delta(W_u, S, 0) > \Delta_0$, so $\Delta(W_u', S', 0) > \Delta_0$ and $\Delta(W, S', 0) > \Delta_0$. Hence $\mathcal{A}(S', 0) = \mathcal{A}(S, 0)$ and expected reachability is unchanged.
- If $W_u \in \mathcal{A}(S, 0)$ and $\mathcal{A}(S, 0) \setminus \{W_u\} \neq \emptyset$, then the strict inequalities imply $\mathcal{A}(S', 0) = \mathcal{A}(S, 0) \setminus \{W_u\}$. Writing $T := \sum_{R \in \mathcal{A}(S, 0) \setminus \{W_u\}} \omega(R)|CC_u(R, S, 0)| \ge 0$ and $m := \sum_{R \in \mathcal{A}(S, 0) \setminus \{W_u\}} \omega(R) \ge 1$, since $|CC_u(W_u, S, 0)| = 0$ and $\omega(W_u) \ge 1$, the expected reachability changes from $T / (m + \omega(W_u))$ to $T / m \ge T / (m + \omega(W_u))$ (for both $\omega(W) = |W|$ and $\omega(W) = 1$).
- If $\mathcal{A}(S, 0) = \{W_u\}$, then the old expected reachability is $|CC_u(W_u, S, 0)| = 0$, whereas the new expected reachability is always $\ge 0$.

Finally, $|S'| \le |S|$ ensures $-\alpha |S'| \ge -\alpha |S|$ for all $\alpha \ge 0$. Hence $U(u, S', 0) \ge U(u, S, 0)$. $\square$

Repeating Lemma 4 finitely many times eliminates all links from $u$ to vulnerable vertices of $\mathcal{F}_{\mathrm{mix}}$ and of every $K \in \mathcal{K}_0$ when $i = 0$.

---

### Lemma 5 ($R$-cancelling outer decomposition)

Fix $i \in \{0, 1\}$, and consider any strategy $(S, i)$ satisfying Lemmas 1, 3, and 4 (with $\mathcal{R}_{\mathcal{U}}(S, i) \neq \emptyset$). Call a free component $C \in \mathcal{F}$ *attached* if $S_C \neq \emptyset$ and *unattached* otherwise; write $\mathcal{F}_{\mathrm{att}}$ and $\mathcal{F}_{\mathrm{un}} = \mathcal{F} \setminus \mathcal{F}_{\mathrm{att}}$. Define

$$M := |C_0| + \sum_{C \in \mathcal{F}_{\mathrm{att}}} |C| \in \{|C_0|, \dots, n\}, \qquad R := \sum_{C \in \mathcal{F}_{\mathrm{un}}} |C|^2, \qquad B := M^2 + R.$$

Note that $M$ is the pre-attack size of $u$'s component and $B$ is the pre-attack sum of squared component sizes (so $B \le n^2$). Set $D_0 := B - \min_{W \in \mathcal{R}_{\mathcal{U}}(S, i)} \Delta(W, S, i) \in \{0, 1, \dots, n^2\}$ (note $D_0$ can strictly exceed $M^2$ when the minimizer lies in an unattached component!) and $A_{\mathrm{tot}} := \sum_{W \in \mathcal{A}(S, i)} \omega(W) \in \{1, \dots, n\}$. Then $R$ cancels from every drop $B - \Delta(W, S, i)$:

1. **Unattached $C \in \mathcal{F}_{\mathrm{un}}$, $W \subseteq C$:**
   $$B - \Delta(W, S, i) = |C|^2 - \sum_{K \in \mathrm{comp}(C \setminus W)} |K|^2 =: \mathrm{drop}_0(W), \qquad |CC_u(W, S, i)| = M.$$
2. **Attached component $C$ ($C \in \mathcal{F}_{\mathrm{att}}$ or $C = C_0$ for $i = 1$, or $C = K \in \mathcal{K}_0$ for $i = 0$), vulnerable region $W \subseteq C$ with $W \neq W_u(S)$:** Let $s_u(W, S_C)$ be the total size of connected components of $C \setminus W$ containing a vertex of $S_C \cup F_C$, let $d_W := |C| - s_u(W, S_C)$, and let $Q_{\mathrm{out}}(W, S_C)$ be the sum of squared sizes of all remaining connected components of $C \setminus W$. Then
   $$B - \Delta(W, S, i) = 2 M d_W - d_W^2 - Q_{\mathrm{out}}(W, S_C), \qquad |CC_u(W, S, i)| = M - d_W.$$
3. **For $i = 0$ and $W = W_u(S)$:** By Lemma 4, $W_u(S) = W_{u0} \sqcup \bigsqcup_{C \in \mathcal{F}_U \cap \mathcal{F}_{\mathrm{att}}} C$. Setting $q_0 := \sum_{K \in \mathcal{K}_0} |K|^2$ and $K_2 := \sum_{C \in (\mathcal{F}_I \cup \mathcal{F}_{\mathrm{mix}}) \cap \mathcal{F}_{\mathrm{att}}} |C|^2$, we have
   $$B - \Delta(W_u(S), S, 0) = M^2 - (q_0 + K_2), \qquad |CC_u(W_u(S), S, 0)| = 0,$$
   and $\omega(W_u(S)) = \omega_0 + \sum_{C \in \mathcal{F}_U \cap \mathcal{F}_{\mathrm{att}}} \omega_U(C)$, where $(\omega_0, \omega_U(C)) = (|W_{u0}|, |C|)$ under node-uniform targeting and $(1, 0)$ under region-uniform targeting.

Consequently, setting $d_W := 0$ in Case (1) and $d_W := M$ in Case (3), the utility equals

$$U(u, S, i) = M - i\beta - \alpha |S| - \frac{1}{A_{\mathrm{tot}}} \sum_{W \in \mathcal{A}(S, i)} \omega(W)\, d_W.$$

*Proof.*
1. Removing $W \subseteq C$ leaves all other components unchanged (contributing $(M^2 + R) - |C|^2$) and splits $C \setminus W$ into pieces of squared-size sum $\sum_{K \in \mathrm{comp}(C \setminus W)} |K|^2$. Subtracting from $M^2 + R$ cancels $R$ and leaves $|C|^2 - \sum |K|^2$, while $u$'s component retains size $M$.
2. Removing $W \subseteq C$ ($W \neq W_u(S)$) leaves all unattached components unchanged (squared-size sum $R$). Every other attached vertex outside $C$ (a total of $M - |C|$ vertices, including $W_{u0}$ when $i = 0$ and $C = K \in \mathcal{K}_0$, as well as any attached pure-$U$ components merged into $W_{u0}$ when $i = 0$) survives intact and remains connected to $u$. Together with the components of $C \setminus W$ meeting $S_C \cup F_C$ (total size $s_u(W, S_C)$), they form $u$'s surviving component of size $(M - |C|) + s_u(W, S_C) = M - d_W$. The remaining components of $C \setminus W$ contribute $Q_{\mathrm{out}}(W, S_C)$ and do not touch $u$ or any other component. Thus $\Delta(W, S, i) = R + Q_{\mathrm{out}}(W, S_C) + (M - d_W)^2$, and $B - \Delta(W, S, i) = M^2 - Q_{\mathrm{out}}(W, S_C) - (M - d_W)^2 = 2 M d_W - d_W^2 - Q_{\mathrm{out}}(W, S_C)$.
3. Deleting $W_u(S)$ leaves all unattached components intact (contributing $R$), each $K \in \mathcal{K}_0$ intact (since all edges between $K$ and $W_u(S)$ hit $W_{u0}$ and are removed; contributing $q_0$), and each attached $C \in \mathcal{F}_I \cup \mathcal{F}_{\mathrm{mix}}$ intact and pairwise disconnected (since by Lemma 4, $S_C \subseteq \mathcal{I} \cap C$ has no edge to $W_u(S)$ except edges to $u$, which disappear; contributing $K_2$). Thus $\Delta(W_u(S), S, 0) = R + q_0 + K_2$, giving $B - \Delta(W_u(S), S, 0) = M^2 - (q_0 + K_2)$ and $|CC_u(W_u(S), S, 0)| = 0$. The weight formula follows because $W_u(S)$ is a single region of cardinality $|W_{u0}| + \sum_{C \in \mathcal{F}_U \cap \mathcal{F}_{\mathrm{att}}} |C|$.

Substituting $|CC_u(W, S, i)| = M - d_W$ into the definition of $U(u, S, i)$ yields the utility formula. $\square$

---

### Lemma 6 (Exact inner meta-tree DP, outer knapsack DP, and complexity)

Fix $i \in \{0, 1\}$ and a candidate triple $(M, D_0, A_{\mathrm{tot}}) \in \{|C_0|, \dots, n\} \times \{0, \dots, n^2\} \times \{1, \dots, n\}$. Call a component choice $S_C$ *$(M, D_0)$-feasible* if every vulnerable region $W \subseteq C$ (with $W \neq W_u$) has drop $B - \Delta(W, S, i) \le D_0$, and define its *tight weight* $a_C := \sum_{W \subseteq C : \mathrm{drop}(W) = D_0} \omega(W)$ and *component score*

$$\mathrm{val}(S_C) := -\alpha |S_C| - \frac{1}{A_{\mathrm{tot}}} \sum_{W \subseteq C : \mathrm{drop}(W) = D_0} \omega(W)\, d_W.$$

#### A. Inner component subproblem

For any connected component $C$ (with $|C| = n_C$, forced set $F_C$, and boolean flags `allow_vuln_link`, `require_nonempty`, `pre_mode`), we compute for every $a_C \in \{0, \dots, A_{\mathrm{tot}}\}$ the maximum value of $\mathrm{val}(S_C)$ over all $(M, D_0)$-feasible choices $S_C$ (satisfying Lemmas 1 and 3, and Lemma 4 when `allow_vuln_link = False`).

1. **Single-link choices ($|S_C| = 1$, when `pre_mode = False`):** Enumerate every meta-node $m \in V(G'(C))$ (skipping vulnerable $m$ if `allow_vuln_link = False` and $|V(G'(C))| > 1$). For each vulnerable meta-node $v$, compute the components of $G'(C) \setminus \{v\}$ and their squared-size sum once (recording each meta-node's component ID), so each candidate link $m$ looks up $s_u(v, \{\mathrm{rep}(m)\})$ and $Q_{\mathrm{out}}(v, \{\mathrm{rep}(m)\})$ in $O(1)$ time, evaluates $\mathrm{drop}(v) = 2 M d_v - d_v^2 - Q_{\mathrm{out}}$, checks $\mathrm{drop}(v) \le D_0$, accumulates $a_C$ and $\sum \omega(v) d_v$, and updates table entry $a_C$ with $-\alpha - \frac{1}{A_{\mathrm{tot}}} \sum \omega(v) d_v$. This takes $O(n_C^3)$ time. (Running the component computation inside the $m$ loop, as in the reference verifier, takes $O(n_C^4) \ll O(n^6)$ time and leaves Theorem 1's $O(n^{10})$ bound unchanged.)

2. **Meta-tree DP (for $|S_C| \ge 2$ or `pre_mode = True`):** Build the bipartite meta-tree $T = T(G'(C))$ from Lemma 2 and root it at an arbitrary node $r$. For each $x \in V(T)$, let $T(x)$ be the subtree rooted at $x$, let $\mathrm{sub\_sz}[x]$ be the sum of vertex sizes of all meta-nodes owned by nodes in $T(x)$, and let $p_{\mathrm{sz}}[x] := n_C - \mathrm{sub\_sz}[x]$.

   Define $\mathrm{dp}[x][b_P][b_{\mathrm{in}}][m_x]$ as the maximum partial score (sum of link costs $-\alpha$ and tight-region penalties $-\omega(W) d_W / A_{\mathrm{tot}}$ over all meta-nodes owned by $T(x)$) subject to:
   - every vulnerable meta-node owned by $T(x)$ has $\mathrm{drop} \le D_0$;
   - $b_P \in \{0, 1\}$ indicates whether $S_C \cup F_C$ hits at least one vertex owned by $V(T) \setminus V(T(x))$;
   - $b_{\mathrm{in}} \in \{0, 1\}$ indicates whether $S_C \cup F_C$ hits at least one vertex owned by $V(T(x))$;
   - $m_x \in \{0, \dots, A_{\mathrm{tot}}\}$ is the total weight $\omega(W)$ of tight vulnerable meta-nodes owned by $T(x)$.

   Process $x \in V(T)$ in bottom-up (post-order) order, letting $c_1, \dots, c_d$ be its children:

   - **Block-group node $x = B_p$:** By Lemma 3, no non-articulation vulnerable meta-node owned by $B_p$ is bought. For each owned non-articulation vulnerable meta-node $v$, by Lemma 2(6), $d_v = |v|$, $Q_{\mathrm{out}} = 0$, and $\mathrm{drop}(v) = 2M|v| - |v|^2$ (valid for all attached states $(b_P, b_{\mathrm{in}}) \neq (0, 0)$). If any such $v$ has $\mathrm{drop}(v) > D_0$, all states of $B_p$ are infeasible; otherwise let $m_{U_1}$ and $s_{U_1}$ be the sums of $\omega(v)$ and $\omega(v)|v|$ over owned $v$ with $\mathrm{drop}(v) = D_0$.
     By Lemma 2(4), $B_p$'s owned immunized meta-nodes have options $(f_B, \mathrm{cost}_B) = (1, 0)$ if some owned immunized meta-node meets $F_C$; otherwise $(0, 0)$ (buy none) and, if $B_p$ owns an immunized meta-node, $(1, -\alpha)$ (buy one representative).
     - *Case $b_P = 1$ or $f_B = 1$:* Every child $c_j$ sees an active vertex outside $T(c_j)$, so each child receives $b_P(c_j) = 1$, chooses $b_{\mathrm{in}}(c_j) \in \{0, 1\}$, and $b_{\mathrm{in}}(x) = f_B \lor \bigvee_j b_{\mathrm{in}}(c_j)$.
     - *Case $b_P = 0$ and $f_B = 0$:* Split by $\mathrm{cnt} := \sum_{j=1}^d b_{\mathrm{in}}(c_j)$ capped at $2$:
       - $\mathrm{cnt} = 0$: every child receives $(b_P, b_{\mathrm{in}}) = (0, 0)$, yielding $b_{\mathrm{in}}(x) = 0$.
       - $\mathrm{cnt} = 1$: a unique child $c_j$ has $b_{\mathrm{in}}(c_j) = 1$ and receives $(0, 1)$, while all $c_\ell$ ($\ell \neq j$) receive $(1, 0)$; yields $b_{\mathrm{in}}(x) = 1$.
       - $\mathrm{cnt} \ge 2$: every child sees an active vertex in another child's subtree, so each child receives $b_P(c_j) = 1$ with $\sum_j b_{\mathrm{in}}(c_j) \ge 2$; yields $b_{\mathrm{in}}(x) = 1$.
     The $\mathrm{cnt} = 1$ case is combined across $c_1, \dots, c_d$ via prefix and suffix convolutions of $\mathrm{dp}[c_j][1][0][\cdot]$ in $O(d A_{\mathrm{tot}}^2)$ time; the other cases also take $O(d A_{\mathrm{tot}}^2)$ time.

   - **Cut node $x = w \in U_{\mathrm{art}}$:** By Lemma 2(5), removing $w$ partitions $G'(C) \setminus \{w\}$ into the parent side (size $p_{\mathrm{sz}}[x]$) and the child subtrees $T(c_1), \dots, T(c_d)$ (sizes $\mathrm{sub\_sz}[c_j]$). The parent side contributes $p_{\mathrm{sz}}[x]$ to $s_u$ if $b_P = 1$, and $p_{\mathrm{sz}}[x]^2$ to $Q_{\mathrm{out}}$ if $b_P = 0$. Each child $c_j$ contributes $\mathrm{sub\_sz}[c_j]$ to $s_u$ if $b_{\mathrm{in}}(c_j) = 1$, and $\mathrm{sub\_sz}[c_j]^2$ to $Q_{\mathrm{out}}$ if $b_{\mathrm{in}}(c_j) = 0$.
     The link options for $w$ are $(f_w, \mathrm{cost}_w) = (1, 0)$ if $w$ meets $F_C$; otherwise $(0, 0)$ and, if `allow_vuln_link = True`, $(1, -\alpha)$ (buying $\mathrm{rep}(w)$). Note that buying $w$ does *not* connect the components of $G'(C) \setminus \{w\}$ when $w$ itself is attacked, because $\{u, \mathrm{rep}(w)\}$ is deleted along with $w$; it only sets $b_P(c_j) = 1$ for every child $c_j$ (for attacks inside $T(c_j)$) and sets $b_{\mathrm{in}}(x) = 1$.
     - *Case $b_P = 1$ or $f_w = 1$:* Every child receives $b_P(c_j) = 1$. Combine children tracking $(s_{\mathrm{dn}}, q_{\mathrm{dn}}, m_c, h_c) \in \{0, \dots, n_C\} \times \{0, \dots, n_C^2\} \times \{0, \dots, A_{\mathrm{tot}}\} \times \{0, 1\}$, where $h_c = f_w \lor \bigvee_j b_{\mathrm{in}}(c_j)$. At the end of the child fold, set $s_u = b_P \cdot p_{\mathrm{sz}}[x] + s_{\mathrm{dn}}$, $Q_{\mathrm{out}} = (1 - b_P) p_{\mathrm{sz}}[x]^2 + q_{\mathrm{dn}}$, $d_w = n_C - s_u$, $\mathrm{drop}(w) = 2M d_w - d_w^2 - Q_{\mathrm{out}}$; if $\mathrm{drop}(w) \le D_0$, add $\omega(w)$ to $m_c$ and $-\omega(w) d_w / A_{\mathrm{tot}}$ to value when $\mathrm{drop}(w) = D_0$, updating $\mathrm{dp}[x][b_P][h_c]$.
     - *Case $b_P = 0$ and $f_w = 0$:* Split by $\mathrm{cnt} = \sum_j b_{\mathrm{in}}(c_j)$ capped at $2$:
       - $\mathrm{cnt} = 0$: all children receive $(0, 0)$; $s_u = 0$, $Q_{\mathrm{out}} = p_{\mathrm{sz}}[x]^2 + \sum_j \mathrm{sub\_sz}[c_j]^2$.
       - $\mathrm{cnt} = 1$: unique active child $c_j$ receives $(0, 1)$ and all others receive $(1, 0)$; $s_u = \mathrm{sub\_sz}[c_j]$, $Q_{\mathrm{out}} = p_{\mathrm{sz}}[x]^2 + \sum_{\ell \neq j} \mathrm{sub\_sz}[c_\ell]^2$. (Combined in $O(d A_{\mathrm{tot}}^2)$ via prefix/suffix convolutions.)
       - $\mathrm{cnt} \ge 2$: all children receive $b_P = 1$, folded with $(s_{\mathrm{dn}}, q_{\mathrm{dn}}, m_c, \mathrm{cnt} \in \{0, 1, 2\})$; accept only states with $\mathrm{cnt} = 2$, setting $s_u = s_{\mathrm{dn}}$ and $Q_{\mathrm{out}} = p_{\mathrm{sz}}[x]^2 + q_{\mathrm{dn}}$.

   At the root $r$ (where $b_P = 0$), read $\mathrm{dp}[r][0][1][\cdot]$ (and also $\mathrm{dp}[r][0][0][\cdot]$ if `require_nonempty = False`) and merge by maximum into the component result map. (The $(b_P, b_{\mathrm{in}}) = (0, 0)$ state never enters $\mathrm{dp}[r][0][1]$, and whenever $F_C \neq \emptyset$ in a call with `require_nonempty = False`, $F_C$ meets at least one immunized meta-node so $\mathrm{dp}[r][0][0] = \emptyset$.) (By Lemma 3, any strategy with $|S_C| \ge 2$ or `pre_mode = True` that buys a link to a meta-node $v \in U_1(C)$ can be transformed without losing utility into one that buys an immunized neighbor instead, so the tree DP never buys $v \in U_1(C)$; meanwhile, all single-link strategies $|S_C| = 1$ with `pre_mode = False` are covered explicitly by Step 1.)

   *Correctness of the inner DP:* By induction on post-order, for every $x \in V(T)$, each state $\mathrm{dp}[x][b_P][b_{\mathrm{in}}][m_x]$ with $b_P \lor b_{\mathrm{in}} = 1$ tracks the exact connectivity of every vulnerable meta-node owned by $T(x)$: when $w \in U_{\mathrm{art}}$ is deleted, whether a component of $G'(C) \setminus \{w\}$ meets $S_C \cup F_C$ equals $b_P$ for the parent side and $b_{\mathrm{in}}(c_j)$ for each child subtree $T(c_j)$; and when $v$ lies inside some child subtree $T(c_j)$, whether $G'(C) \setminus V(T(c_j))$ meets $S_C \cup F_C$ is precisely $b_P(c_j)$ (which equals $1$ iff $b_P = 1$, or $f_x = 1$, or some other child $c_\ell \neq c_j$ has $b_{\mathrm{in}}(c_\ell) = 1$). Since $b_P = 0$ is enforced at the root $r$, all connectivity flags are mutually consistent.

#### B. Outer knapsack DP

- **Mode $i = 1$:** Compute the inner map for $C_0$ (`forced = [u]`, `allow_vuln_link = True`, `require_nonempty = False`, `pre_mode = True`; trivial $\{0: 0\}$ if $|C_0| = 1$). Note that passing `forced = [u]` yields the exact same optimal value as passing $F_{C_0} = \{u\} \cup N_{\mathrm{in}}(u)$: every immunized vertex in $N_{\mathrm{in}}(u)$ already shares $u$'s meta-node $m_u$ (marked forced), and every vulnerable vertex $w \in N_{\mathrm{in}}(u)$ is already adjacent to $m_u$ (so buying a link to $w$ adds zero connectivity benefit for any attack and $f_w = 0$ dominates $f_w = 1$ for all $\alpha \ge 0$, with ties broken toward $f_w = 0$ even at $\alpha = 0$). Initialize $\mathrm{DP}[(|C_0|, a_0)]$. Then fold each free component $C \in \mathcal{F}$ with options:
  - *Unattached* ($S_C = \emptyset$): if every vulnerable region $W \subseteq C$ has $\mathrm{drop}_0(W) \le D_0$, emit $(\Delta m, \Delta a) = (0, \sum_{W: \mathrm{drop}_0(W) = D_0} \omega(W))$ with value $0$.
  - *Attached, $C \in \mathcal{F}_I$:* emit $(|C|, 0)$ with value $-\alpha$.
  - *Attached, $C \in \mathcal{F}_U$:* $\mathrm{drop} = 2M|C| - |C|^2$; if $\le D_0$, emit $(|C|, \omega(C)\mathbf{1}[\mathrm{drop}=D_0])$ with value $-\alpha - \frac{\omega(C)|C|}{A_{\mathrm{tot}}}\mathbf{1}[\mathrm{drop}=D_0]$.
  - *Attached, $C \in \mathcal{F}_{\mathrm{mix}}$:* run the inner DP (`forced = []`, `allow_vuln_link = True`, `require_nonempty = True`, `pre_mode = False`) and emit $(|C|, a_C)$ with its optimal value.
  After folding all $C \in \mathcal{F}$, if $(M, A_{\mathrm{tot}})$ is reachable with value $V$, consider candidate utility $M - \beta + V$.

- **Mode $i = 0$:** Compute $W_{u0}$, $\mathcal{K}_0$, $q_0 = \sum_{K \in \mathcal{K}_0} |K|^2$, and $\omega_0$. For each $K \in \mathcal{K}_0$ containing at least one vulnerable vertex, run the inner DP (`forced = F_K`, `allow_vuln_link = False`, `require_nonempty = False`, `pre_mode = True`) and convolve the resulting maps over $a_K \in \{0, \dots, A_{\mathrm{tot}}\}$ into `c0_dp` (using Lemma 4). Set $T_{K_2} := M^2 - D_0$ and $\mathrm{need}_{>} := \max(0, T_{K_2} + 1)$, and run two passes for $\mathrm{eq} \in \{0, 1\}$:
  - *$\mathrm{eq} = 1$* (meaning $W_u(S) \in \mathcal{A}(S, 0)$, i.e., $q_0 + K_2 = T_{K_2}$; skip if $T_{K_2} < q_0$): initialize $\mathrm{DP}[(|C_0|, a_0 + \omega_0, q_0)] = \mathrm{c0\_dp}[a_0] - \omega_0 M / A_{\mathrm{tot}}$ (for $a_0 + \omega_0 \le A_{\mathrm{tot}}$). Discard transitions whose running $k_2$ exceeds $T_{K_2}$, and read $\mathrm{DP}[(M, A_{\mathrm{tot}}, T_{K_2})]$.
  - *$\mathrm{eq} = 0$* (meaning $W_u(S) \notin \mathcal{A}(S, 0)$, i.e., $q_0 + K_2 \ge \mathrm{need}_{>}$): initialize $\mathrm{DP}[(|C_0|, a_0, \min(q_0, \mathrm{need}_{>}))] = \mathrm{c0\_dp}[a_0]$. Clamp every running $k_2$ via $k_2 \mapsto \min(k_2, \mathrm{need}_{>})$, and read $\mathrm{DP}[(M, A_{\mathrm{tot}}, \mathrm{need}_{>})]$.
  In both passes, fold each free component $C \in \mathcal{F}$ with $(\Delta m, \Delta a, \Delta k_2)$:
  - *Unattached:* $(0, \sum_{W: \mathrm{drop}_0(W)=D_0} \omega(W), 0)$ with value $0$ if all $\mathrm{drop}_0(W) \le D_0$.
  - *Attached, $C \in \mathcal{F}_I$:* $(|C|, 0, |C|^2)$ with value $-\alpha$.
  - *Attached, $C \in \mathcal{F}_U$:* if $\mathrm{eq} = 1$, $(|C|, \omega_U(C), 0)$ with value $-\alpha - \omega_U(C) M / A_{\mathrm{tot}}$; if $\mathrm{eq} = 0$, $(|C|, 0, 0)$ with value $-\alpha$.
  - *Attached, $C \in \mathcal{F}_{\mathrm{mix}}$:* run the inner DP (`forced = []`, `allow_vuln_link = False`, `require_nonempty = True`, `pre_mode = False`) and emit $(|C|, a_C, |C|^2)$ with its optimal value.
  If the target state is reachable with value $V$, consider candidate utility $M + V$.

Take the maximum candidate utility over $i \in \{0, 1\}$ and all triples $(M, D_0, A_{\mathrm{tot}})$, reconstructing $(S^*, i^*)$ via backpointers.

#### C. Soundness and Optimality

- **Optimality:** Let $(S^*, i^*)$ be an optimal best response satisfying Lemmas 1, 3, and 4 (with $\mathcal{R}_{\mathcal{U}} \neq \emptyset$). At its true triple $(M^*, D_0^*, A_{\mathrm{tot}}^*)$ (and true indicator $\mathrm{eq}^* = \mathbf{1}[W_u(S^*) \in \mathcal{A}(S^*, 0)]$ when $i^* = 0$), every vulnerable region has drop $\le D_0^*$, the tight regions sum in weight to $A_{\mathrm{tot}}^*$, and by Lemmas 5 and 6(A), the DP includes $(S^*, i^*)$ and considers a candidate utility $\ge U(u, S^*, i^*)$.
- **Soundness:** Conversely, any strategy $(S, i)$ reconstructed from a reachable target state at any triple $(M, D_0, A_{\mathrm{tot}})$ has true component size $M' = M$ (enforced by $m_c = M$), has true drop $\le D_0$ on **every** vulnerable region (including $W_u(S)$ when $i = 0$, enforced by $\mathrm{eq} \in \{0, 1\}$ and the $k_2$ condition), and has tight regions (attaining drop exactly $D_0$) of total weight exactly $A_{\mathrm{tot}} \ge 1$. Because $A_{\mathrm{tot}} \ge 1$, at least one vulnerable region attains drop $D_0$, so the true maximum drop is $D_0' = D_0$, the true minimum-$\Delta$ set is precisely the set of regions with drop $= D_0$, and the true total weight is $A_{\mathrm{tot}}' = A_{\mathrm{tot}}$. By Lemma 5, the candidate utility considered equals the exact true utility $U(u, S, i)$.

#### D. Exact Running Time, Space, and Bit-Length

- **Outer triples:** $M \in \{|C_0|, \dots, n\}$, $D_0 \in \{0, \dots, n^2\}$, $A_{\mathrm{tot}} \in \{1, \dots, n\}$ give $O(n^4)$ triples.
- **Inner DP per triple:** Across all components $C$ ($\sum_C n_C \le n$), by Lemma 2(3), $\sum_C |E(T(G'(C)))| < n$. At each edge entering a `'B'` node, transitions take $O(A_{\mathrm{tot}}^2) = O(n^2)$ time (using prefix/suffix convolutions for $\mathrm{cnt} = 1$). At each edge entering a `'U'` node $w$ of component $C$, the fold tracks $(s_{\mathrm{dn}}, q_{\mathrm{dn}}, m_c, h_c)$ of size $O(n_C \cdot n_C^2 \cdot A_{\mathrm{tot}}) = O(n^4)$, and each child transition iterates over $b_{\mathrm{in}}(c_j) \in \{0, 1\}$ and $c_m \in \{0, \dots, A_{\mathrm{tot}}\}$ ($O(n)$), costing $O(n^5)$ per edge and thus $O(n \cdot n^5) = O(n^6)$ total across all components (the single-link loops cost $\sum_C O(n_C^3) = O(n^3)$).
- **Outer DP per triple:** For $i = 1$, there are $O(n^2)$ states $(m_c, a_c)$ and $O(n)$ options per component across $\le n$ components, giving $O(n^4)$ time. For $i = 0$, there are $O(n \cdot n \cdot n^2) = O(n^4)$ states $(m_c, a_c, k_2)$ (note the nominal clamp target $\mathrm{need}_> = \max(0, M^2 - D_0 + 1)$ lies in $\{0, \dots, n^2 + 1\}$, hitting $n^2 + 1$ only when $M = n, D_0 = 0$, while $u \in W_{u0}$ ensures every reachable $q_0 + K_2 \le (n - 1)^2 < n^2$, so $k_2$ takes at most $O(n^2)$ values) and at most $O(n)$ options per component (each component fixes $\Delta m \in \{0, |C|\}$ and $\Delta k_2 \in \{0, |C|^2\}$ and varies $\Delta a \in \{0, \dots, A_{\mathrm{tot}}\}$), across $\le n$ components, giving $O(n^6)$ time.
- **Total time:** $O(n^4) \cdot O(n^6) = O(n^{10})$ exact rational arithmetic operations.
- **Space:** Processing one triple $(M, D_0, A_{\mathrm{tot}})$ at a time, the largest table is the outer $i = 0$ DP ($O(n^4)$ entries per component across $\le n$ components with $O(1)$ backpointers per entry) and the inner `'U'`-node fold ($O(d_w \cdot n^4)$ backpointers across the $d_w$ child-fold layers of each `'U'` node $w$, summing to $(\sum_w d_w) \cdot O(n^4) \le O(n^5)$ space for reconstructing $S_C$ at the winning triple $(M^*, D_0^*, A_{\mathrm{tot}}^*)$), totaling $O(n^5)$ space.
- **Bit-length:** Every intermediate value has the exact form $d - a \alpha - b \beta - c / A_{\mathrm{tot}}$ with integers $d \in [0, n]$, $a \in [0, n]$, $b \in \{0, 1\}$, $c \in [0, n^2]$, and $A_{\mathrm{tot}} \in [1, n]$. Hence numerators and denominators have bit-length $O(\log n + \mathrm{bitlen}(\alpha) + \mathrm{bitlen}(\beta))$.

*Proof-to-implementation note:* The standalone exact verifier [`verify.py`](verify.py) implements Lemma 6 verbatim with exact `fractions.Fraction` arithmetic, Tarjan block-cut tree contraction (Lemma 2), and full strategy reconstruction. For simplicity and auditability at small $n$, `verify.py` (i) computes a fast superset `poss_drops` of reachable $D_0$ values instead of looping over all of $\{0, \dots, n^2\}$ (which leaves the worst-case theoretical bound at $O(n^{10})$ without enumerating subset sums), (ii) writes the $\mathrm{cnt} = 1$ branch as an explicit double loop rather than prefix/suffix convolutions, and (iii) stores explicit `frozenset` witnesses rather than $O(1)$ backpointers.

---

## 5. Exact 13-Vertex Disconnected Counterexample to $S_C \subseteq \mathcal{I} \cap C$

A natural question is whether `arXiv:2302.05348v1`'s immunized-links-only simplification ($S \subseteq \mathcal{I}$) extends to disconnected initial networks. The following exact $13$-vertex instance shows it does **not** — even under both node-uniform and region-uniform targeting — justifying the explicit $|S_C| = 1$ vulnerable-link enumeration in Lemma 6(A.1).

- **Vertices & costs:** $n = 13$, active player $u = 0$, link cost $\alpha = 2$, immunization cost $\beta = 1/100$.
- **Pre-existing incoming edge:** $N_{\mathrm{in}}(0) = \{1\}$.
- **Component $C_1$ (size $7$, pre-attached):** immunized vertex $z_a = \{1\}$, vulnerable clique $a = \{2, 3\} \cong K_2$, immunized clique $B_1 = \{4, 5, 6, 7\} \cong K_4$, with edges $\{1, 2\}, \{1, 3\}, \{2, 4\}, \{3, 4\}$.
- **Component $C_2$ (size $5$, free mixed):** vulnerable clique $W = \{8, 9, 10, 11\} \cong K_4$, immunized vertex $z_w = \{12\}$, with edge $\{8, 12\}$.

Deleting $u$'s edges disconnects the graph into $\{0, \dots, 7\}$ and $\{8, \dots, 12\}$. By Lemma 1, the meta-node strategy space over $S \subseteq \{2, 4, 8, 12\}$ and $i \in \{0, 1\}$ has $32$ strategies (representing all $2^{11} \cdot 2 = 4{,}096$ full strategies).

- **Strategy $i = 1$, $S = \{v\}$ for any $v \in W$ ($4$ symmetric optima):**
  - Deleting $a = \{2, 3\}$ leaves $\{0, 1, 8, 9, 10, 11, 12\}$ (size $7$) and $\{4, 5, 6, 7\}$ (size $4$): $\Delta(a) = 7^2 + 4^2 = 65$, $|CC_u(a)| = 7$, $|a| = 2$.
  - Deleting $W = \{8, 9, 10, 11\}$ leaves $\{0, 1, 2, 3, 4, 5, 6, 7\}$ (size $8$) and $\{12\}$ (size $1$): $\Delta(W) = 8^2 + 1^2 = 65$, $|CC_u(W)| = 8$, $|W| = 4$.
  - Thus $\mathcal{A} = \{a, W\}$ (tied regions of distinct sizes $2$ and $4$!):
    - **Node-uniform:** $U = (2 \cdot 7 + 4 \cdot 8)/(2 + 4) - 2 - 1/100 = 23/3 - 201/100 = \mathbf{1697/300}$.
    - **Region-uniform:** $U = (7 + 8)/2 - 2 - 1/100 = 15/2 - 201/100 = \mathbf{549/100}$.
- **Strategy $i = 1$, $S = \{12\}$ (immunized link):** $\Delta(a) = 65$ ($|CC_u(a)| = 7$), while $\Delta(W) = 9^2 = 81 > 65$, so $\mathcal{A} = \{a\}$ and $U = 7 - 2 - 1/100 = \mathbf{499/100}$ (both modes).
- **Best immunized-only strategy ($i = 0$, $S = \{12\}$):** $\Delta(\{0\}) = 7^2 + 5^2 = 74 > 65$, $\Delta(a) = 65$ ($|CC_u(a)| = 7$), $\Delta(W) = 81 > 65$, so $\mathcal{A} = \{a\}$ and $U = 7 - 2 = \mathbf{5}$ (both modes).
- **Strict gaps over $S \subseteq \mathcal{I}$:** $+197/300$ (node-uniform) and $+49/100$ (region-uniform).
- **Without $N_{\mathrm{in}}(0)$ (removing $\{0, 1\}$):** $U(u, \{1, 8\}, 1) = 1097/300 > 299/100 = U(u, \{1, 12\}, 1)$ under node-uniform targeting (the global optimum without $N_{\mathrm{in}}(0)$ is $i = 1, S = \{4, 12\}$ with $U = 499/100$ in both modes, because linking $u$ to both $4 \in B_1$ and $12 = z_w$ yields $\Delta(a) = 10^2 + 1^2 = 101$ and $\Delta(W) = 9^2 = 81$, giving $\mathcal{A} = \{W\}$ with $|CC_u(W)| = 9$ and $U = 9 - 4 - 1/100 = 499/100$).

*(In addition, pure-$U$ components can be strictly optimal to attach at $i = 0$ when $\beta$ is large or $\alpha$ is small.)*

---

## 6. Exact Computational Verification Receipt

The standalone verifier [`verify.py`](verify.py) contains an AST audit rejecting all floating-point and complex literals/names, verifies exact strategy reconstruction `eval_exact(S*, i*) == dp_val` on every test, and compares against full $2^{n-1} \times 2$ exact `Fraction` brute force on $860$ instances across both node-uniform and region-uniform targeting (including the $13$-vertex counterexample with and without $N_{\mathrm{in}}$, edge cases $n = 1$, all-$\mathcal{I}$, all-$\mathcal{U}$, $\alpha = 0, \beta = 0$, $20$ targeted $7\mathrm{v}$–$15\mathrm{v}$ instances including cyclic $U_{\mathrm{art}}$ block-cut trees with $I_{\mathrm{cut}}$ and $U_3$, and $630$ node-uniform plus $200$ region-uniform random/torture instances), plus scaling/reconstruction checks on disconnected $n = 16$ and $n = 18$ graphs.

Command: `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u targets/friedrich-1610.01861-max-disruption-br/verify.py` (exit code `0`):

```text
ast_audit=PASS nodes=11867
ce_13v=PASS node_Nin=1697/300 (vs_i0_S12=5,vs_i1_S12=499/100) region_Nin=549/100 (vs_i0_S12=5,vs_i1_S12=499/100) noNin_U18=1097/300 vs_U112=299/100 node_noNin=499/100 region_noNin=499/100
edge_cases=PASS count=6
targeted_14v_15v_cyclic_Uart=PASS count=20
node_uniform_suites=PASS count=630
region_uniform_suites=PASS count=200
scale_n16=PASS val=15/2 i=1 |S|=4
scale_n18=PASS val=19/2 i=1 |S|=4
TOTAL_EXACT_MATCHES=860 elapsed_ms=18135
ALL_CHECKS_PASSED
```

---

## 7. Scope, Limitations, and What Is Not Established

- **Review and formalization status:** The proof above is self-contained and backed by $860/860$ exact `Fraction` brute-force checks, but has not yet undergone external peer review or formal verification in a proof assistant (e.g., Lean 4).
- **Exponent optimization:** No attempt has been made to optimize the $O(n^{10})$ time or $O(n^5)$ space exponents (for example, by exploiting additional structure of $s_{\mathrm{dn}}, q_{\mathrm{dn}}$ or eliminating $D_0$ values via sparse DP).
- **Model variants not claimed:** Directed edges, weighted edges, degree-dependent immunization costs, multi-player pure Nash equilibrium computation, and $k$-hop bounded viral spread are outside the scope of Theorem 1.
