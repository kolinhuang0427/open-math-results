# Proof: Strong `GAchieve-Ramsey` is $\mathsf{PSPACE}$-complete for a Fixed, Bipartite, Degree-4 Graph $A$

This settles **Open Problem 3** of Wolfgang Slany, *Graph Ramsey games* (`arXiv:cs/9911004v1`, `dbai-tr-99-34.tex:L2421–2425`; published as *The Complexity of Graph Ramsey Games*, *Computers and Games 2000*, LNCS 2063, `doi:10.1007/3-540-45579-5_12`).

**Status:** Written proof with exact integer/combinatorial verification (`verify.py`, pure Python stdlib, zero floating point). Not externally peer reviewed.

---

## 1. Exact Statement, Primary-Source Fidelity, and Non-Claims

**Primary-source Open Problem 3 (`dbai-tr-99-34.tex:L2421–2425`):**
> *Show that `\gachieveramsey` remains `\pspacec` even if the achievement graph $A$ is restricted to a meaningful subclass of graphs such as fixed, bipartite or degree-restricted graphs.*

In `\gachieveramsey`$(G, A, E^r, E^g)$ (`dbai-tr-99-34.tex:L679–689, L731–735`), we are given a finite simple graph $G = (V, E)$, an achievement graph $A$, and disjoint edge precolorings $E^r, E^g \subseteq E$ (red and green edges, respectively). Players Red and Green alternate coloring one uncolored edge from $U := E \setminus (E^r \cup E^g)$ in their own color, with Red moving first. The first player to form a monochromatic subgraph isomorphic to $A$ wins; if all edges of $U$ are colored without either player forming a monochromatic copy of $A$, the game ends in a tie.

Crucially, as Slany emphasizes in the proof of `Theorem~\ref{theo:gachieveramsey}` (`dbai-tr-99-34.tex:L1572–1758`), proving $\mathsf{PSPACE}$-completeness of `\gachieveramsey` requires distinguishing **Red having a winning strategy** from **Green having a winning strategy** (so that on NO-instances Green genuinely builds a green copy of $A$ before Red builds a red copy of $A$, rather than merely forcing a tie).

### Main Theorem
There exists a single fixed, connected, simple, bipartite graph $A$ with $|V(A)| = 40$, $|E(A)| = 60$, and maximum degree $\Delta(A) = 4$ such that `\gachieveramsey`$(G, A, E^r, E^g)$ is $\mathsf{PSPACE}$-complete, even when restricted to instances $(G, A, E^r, E^g)$ satisfying all of the following simultaneously:
1. **$A$ is fixed, connected, bipartite, and has $\Delta(A) = 4$** (simultaneously satisfying all three restrictions named in Open Problem 3: *fixed*, *bipartite*, and *degree-restricted*);
2. **$G$ is simple, bipartite, and has $\Delta(G) \le 11$**;
3. **Zero ties under optimal play:** every YES-instance has a winning strategy for **Red** (Red completes a red copy of $A$ before Green completes a green copy of $A$), and every NO-instance has a winning strategy for **Green** (Green completes a green copy of $A$ before Red completes a red copy of $A$), matching Slany's `Theorem~\ref{theo:gachieveramsey}` (`L1572–1758`) exactly.

Consequently, `\gachieveramseynt`$(G, A, E^r, E^g)$ is also $\mathsf{PSPACE}$-complete on the exact same instances.

### Non-Claims
- **Uncolored variant (`Conjecture 1`, `L2365–2367`):** Our construction uses non-empty precolorings $E^r, E^g \neq \emptyset$ (permitted by the definition of `\gachieveramsey` and Open Problem 3); it does **not** settle uncolored `\gachieveramsey`$(G, A, \emptyset, \emptyset)$.
- **Avoidance games (`Open Problem 4`, `L2427–2431`):** We do not claim results for `\gramsey`, `\gmisereramsey`, or `\gramseyplus`.
- **External peer review:** This proof and `verify.py` have not been externally peer reviewed.

### Membership in $\mathsf{PSPACE}$
By Slany's `Lemma~\ref{lemma:membership}` (`dbai-tr-99-34.tex:L860–881`), `\gachieveramsey` lies in $\mathsf{PSPACE}$: game depth is at most $|U| \le |E(G)|$, each move takes $O(\log |E(G)|)$ bits, and because $A$ is fixed ($|V(A)| = 40$), testing whether the red or green edge set contains a subgraph isomorphic to $A$ runs in polynomial time ($O(|V(G)|^{40})$ time and $O(\log |V(G)|)$ space). It remains to prove $\mathsf{PSPACE}$-hardness via a polynomial-time reduction.

### Overview of the Reduction
Our proof overcomes Slany's exact obstruction (how to give Green a fixed-size winning gadget without letting Green win in $O(1)$ moves during an $\Omega(n)$-move racing phase) in three self-contained stages:
1. **Stage 1 (Section 2–3):** Reduce bipartite max-degree-$3$ `Generalized Geography` (Lichtenstein–Sipser 1980) to a rank-$4$ Maker–Breaker hypergraph $H_{\text{main}} = (V_{\text{main}}, \mathcal{E}_R)$ of maximum vertex degree $\le 5$ (building on Galliot, `arXiv:2509.13819v3`, Section 3 & Remark 3.7, with complete self-contained proofs and a corrected global pairing proof for `B_{1,2}` Case 3) with the key **$\le 2$-move threat property**: whenever Alice wins Geography, Red has a regular-play winning strategy on $H_{\text{main}}$ such that **any single deviation by Green from regular play allows Red to complete an edge of $\mathcal{E}_R$ in at most $2$ more Red moves**.
2. **Stage 2 (Section 4):** Take the disjoint union of $H_{\text{main}}$ with a fixed $14$-vertex, $8$-edge, **$3$-uniform** Green-only gadget $D_G = T^{(1)} \sqcup T^{(2)}$ ($\mathcal{E}_G = E(D_G)$), yielding an **asymmetric rank-$4$ Maker–Maker game** $(V_{\text{main}} \sqcup V(D_G), \mathcal{E}_R, \mathcal{E}_G)$:
   - If Alice wins Geography, Green can acquire at most $2$ vertices of $D_G$ before Red completes an edge of $\mathcal{E}_R$ (since any deviation into $D_G$ gives Red a $\le 2$-move win), and every edge of $\mathcal{E}_G$ has size $3 > 2$; hence **Red wins**.
   - If Bob wins Geography, Breaker has a winning strategy $\tau_B$ on $H_{\text{main}}$; Green replies inside $H_{\text{main}}$ via $\tau_B$ whenever Red plays in $V_{\text{main}}$ (stopping Red from ever completing an edge of $\mathcal{E}_R$) and plays an explicit $3$-phase winning strategy in $D_G$ whenever Red plays in $D_G$ or once $V_{\text{main}}$ is exhausted; hence **Green completes an edge of $\mathcal{E}_G$ and wins**.
3. **Stage 3 (Section 5):** Realize $(V_{\text{main}} \sqcup V(D_G), \mathcal{E}_R, \mathcal{E}_G)$ **move-for-move isomorphically** as `\gachieveramsey`$(G, A, E^r, E^g)$ for the fixed $40$-vertex, $60$-edge, bipartite, $\Delta(A) = 4$ graph $A$ (and bipartite, $\Delta(G) \le 11$ game graph $G$), where every element $u \in V_{\text{main}} \sqcup V(D_G)$ is a single uncolored edge $e_u = p_u q_u$, every $W \in \mathcal{E}_R$ is realized by a precolored red $A$-frame whose $|W|$ variable legs end in red $K_{3,3} - e_u$ blocks sharing only $\{p_u, q_u\}$, and every $W' \in \mathcal{E}_G$ is realized identically in green.

---

## 2. Stage 1A: Preprocessing `Generalized Geography`

Recall the classical theorem of Lichtenstein and Sipser (*Go is polynomial-space hard*, *J. ACM* 27(2):393–401, 1980, Theorem 1 & Corollary p. 396; cf. Schaefer, *J. Comput. Syst. Sci.* 16(2):185–225, 1978, Theorem 3.3):

> **Theorem 2.1 (Lichtenstein–Sipser 1980).** Standard `Generalized Geography` (Player 1 starts at $s_0$ and moves first along an outgoing arc to an unvisited vertex; players alternate moving along outgoing arcs to unvisited vertices; the first player with no unvisited out-neighbor loses) is $\mathsf{PSPACE}$-complete even on simple bipartite digraphs $(N_0, A_0, s_0)$ of maximum total degree $\deg^-(v) + \deg^+(v) \le 3$.

Following Galliot (`arXiv:2509.13819v3`, Theorem 2.5), define the **normalized Geography game** on a simple digraph $(N, A_D, s)$ where every vertex has $\deg^+(v) \ge 1$: Alice initially places the token on $s$; Bob makes the first move (moving the token away from $s$ to an out-neighbor), then Alice moves, then Bob moves, and so on; the first player who moves the token to a vertex that has already been visited loses.

**Lemma 2.2 (Polynomial-Time Normalization).** Given any simple bipartite digraph $(N_0, A_0, s_0)$ of maximum total degree $\le 3$, one can construct in polynomial time a simple digraph $(N, A_D, s)$ satisfying:
- **(a)** $(N, A_D)$ is bipartite;
- **(b)** $(N, A_D)$ contains no cycle (oriented or unoriented) of length less than $6$;
- **(c)** $\deg^-(s) = 0$ and $\deg^+(s) = 1$;
- **(d)** every $v \in N \setminus \{s\}$ satisfies $(\deg^-(v), \deg^+(v)) \in \{(1, 1),\, (1, 2),\, (2, 1)\}$,

such that Player 1 wins standard Geography on $(N_0, A_0, s_0)$ iff Alice wins normalized Geography on $(N, A_D, s)$ (and Player 2 wins on $(N_0, A_0, s_0)$ iff Bob wins on $(N, A_D, s)$).

*Proof.* Perform five game-preserving polynomial-time transformations on $(N_0, A_0, s_0)$:
1. **Delete incoming arcs to $s_0$:** Since $s_0$ is already visited at time $0$, no legal move in standard Geography enters $s_0$. Deleting incoming arcs to $s_0$ preserves the game and gives $\deg^-(s_0) = 0$.
2. **Prepend $s \to s_0$ and reduce $\deg^+(s_0) = 3$ if needed:** Add a fresh start node $s$ in the opposite bipartition class from $s_0$ and arc $s \to s_0$, so $\deg^-(s) = 0, \deg^+(s) = 1$, and $\deg^-(s_0) = 1$. Under normalized turn order, Bob is forced to move $s \to s_0$, after which Alice moves away from $s_0$ (mirroring Player 1 on $(N_0, A_0, s_0)$). If $\deg^+(s_0) = 3$ with out-neighbors $w_1, w_2, w_3$, replace those three arcs by fresh vertices $u_1, u_2$ (opposite color to $s_0$) and $v_1, v_2$ (same color as $s_0$) with arcs $s_0 \to u_1 \to v_1 \to w_1$ and $s_0 \to u_2 \to v_2 \to w_2, w_3$. Since $u_1, u_2, v_1$ have $(\deg^-, \deg^+) = (1, 1)$ and $s_0, v_2$ have $(1, 2)$, Alice chooses $w_1$ via $s_0 \to u_1$ (forcing Bob $u_1 \to v_1$, then Alice $v_1 \to w_1$) or chooses $w_2, w_3$ via $s_0 \to u_2$ (forcing Bob $u_2 \to v_2$, then Alice $v_2 \to w_2$ or $w_3$), preserving both bipartiteness and the game winner.
3. **Prune unreachable vertices and split multi-input sinks:** Delete all vertices not reachable from $s$ by directed paths; every remaining $v \neq s$ satisfies $\deg^-(v) \ge 1$ and $\deg^-(v) + \deg^+(v) \le 3$ (since step 2 kept $s_0$ at $(1, \le 2)$). If any vertex $v$ has $\deg^+(v) = 0$ and $\deg^-(v) = d \in \{2, 3\}$, replace $v$ with $d$ distinct copies $v^{(1)}, \dots, v^{(d)}$ of degree $(1, 0)$, one per incoming arc (entering a sink immediately ends standard Geography, so sharing a sink never affects play).
4. **Replace every $(1, 0)$ sink with a directed $4$-cycle trap:** For each vertex $v$ with $(\deg^-, \deg^+) = (1, 0)$, attach four fresh vertices $c_1, c_2, c_3, c_4$ (alternating bipartition classes) with arcs $v \to c_1 \to c_2 \to c_3 \to c_4 \to c_1$. Then $v$ has degree $(1, 1)$, $c_1$ has $(2, 1)$, and $c_2, c_3, c_4$ have $(1, 1)$. Whenever player $P$ enters $v$, opponent $\bar P$ must move $v \to c_1$, then $P$ moves $c_1 \to c_2$, $\bar P$ moves $c_2 \to c_3$, $P$ moves $c_3 \to c_4$, and $\bar P$ is forced onto the already-visited vertex $c_1$ and loses—matching the outcome of the original sink.
5. **Subdivide every arc twice:** Replace each arc $u \to w$ by a length-$3$ directed path $u \to e_1 \to e_2 \to w$ using two fresh $(1, 1)$ vertices. This preserves bipartiteness (length $3$ is odd), turn parity (3 forced half-moves have the same parity as 1 move), and all existing degrees, while tripling the length of every cycle (oriented or unoriented). Since the pre-subdivision digraph is simple and bipartite, every cycle has length at least $2$ (a directed $2$-cycle) and hence after subdivision at least $6$.

Since every vertex now has $\deg^+(v) \ge 1$, moving to an already-visited node is an instant loss, so optimal play in normalized Geography never revisits a vertex while an unvisited out-neighbor exists, and loses immediately when all out-neighbors are visited. Thus normalized Geography on $(N, A_D, s)$ has the exact same winner as standard Geography on $(N_0, A_0, s_0)$. $\square$

---

## 3. Stage 1B: Rank-$4$ Maker–Breaker Hypergraph $H_{\text{main}}$ with the $\le 2$-Move Threat Property

Let $(N, A_D, s)$ be a normalized Geography instance satisfying (a)–(d) of Lemma 2.2. Since $(N, A_D)$ is bipartite, partition $N = N_B \sqcup N_M$ where $N_B$ consists of nodes in the same bipartition class as $s$ (from which Bob moves) and $N_M$ consists of nodes in the opposite class (from which Alice moves). By (c)–(d), $N$ partitions into six node types:
- $B_{0,1} = \{s\}$ (in-degree $0$, out-degree $1$);
- $N_{1,1} = B_{1,1} \cup M_{1,1}$ (in-degree $1$, out-degree $1$);
- $B_{1,2} \subseteq N_B$ and $M_{1,2} \subseteq N_M$ (in-degree $1$, out-degree $2$);
- $B_{2,1} \subseteq N_B$ and $M_{2,1} \subseteq N_M$ (in-degree $2$, out-degree $1$).

Following Galliot (`arXiv:2509.13819v3`, Section 3 & Remark 3.7), we construct a hypergraph $H_{\text{main}} = (V_{\text{main}}, \mathcal{E}_R)$ whose edges have size $2$ or $4$:
- For every arc $e = \overrightarrow{u w} \in A_D$, introduce a **junction pair** $\{p_e, q_e\}$ of vertices shared exclusively by $H_u$ (as an *output pair*) and $H_w$ (as an *input pair*); $p_e$ and $q_e$ are called *twins*.
- For every node $v \in N$, introduce private **interior vertices** and define the gadget hypergraph $H_v$ as follows:
  1. **$v = s \in B_{0,1}$** (out-arc $a$): interior $\{y_1, y_2\}$; edges (size $2$):
     $$\{p_a, y_1\},\quad \{q_a, y_2\}.$$
  2. **$v \in N_{1,1}$** (in-arc $a$, out-arc $b$): interior $\{x_1, y_1, y_2, y_3\}$; edges (size $4$):
     $$\{p_a, q_a, x_1, y_1\},\quad \{p_a, q_a, p_b, y_2\},\quad \{p_b, q_b, x_1, y_3\}.$$
  3. **$v \in B_{1,2}$** (in-arc $a$, out-arcs $b, c$): interior $\{x_1, x_2, x_3, y_1, y_2, y_3, y_4, y_5\}$; edges (size $4$):
     $$\{p_a, q_a, x_1, y_1\},\; \{p_a, q_a, x_2, y_2\},\; \{x_1, x_2, y_3, y_4\},\; \{p_b, x_1, x_3, y_3\},\; \{p_c, x_2, x_3, y_4\},\; \{p_b, q_b, x_3, y_5\},\; \{p_c, q_c, x_3, y_5\}.$$
  4. **$v \in M_{1,2}$** (in-arc $a$, out-arcs $b, c$): interior $\{x_1, x_2, z_1, z_2, y_1, y_2, y_3, y_4, y_b, y_c\}$; edges (size $4$):
     $$\{p_a, q_a, x_1, y_1\},\; \{p_a, q_a, x_2, y_2\},\; \{x_1, x_2, z_1, z_2\},\; \{p_b, x_1, y_3, z_1\},\; \{p_c, x_2, y_4, z_2\},\; \{p_b, q_b, y_b, z_1\},\; \{p_c, q_c, y_c, z_2\}.$$
  5. **$v \in B_{2,1}$** (in-arcs $a, b$, out-arc $c$): interior $\{x_1, x_2, y_1, y_2, y_3, z_1, z_2, z_3\}$; edges (size $4$):
     $$\{p_a, q_a, x_1, y_1\},\; \{p_b, q_b, x_1, y_1\},\; \{p_a, q_a, p_c, y_2\},\; \{p_b, q_b, p_c, y_2\},\; \{x_1, x_2, z_1, z_2\},\; \{x_1, x_2, z_1, z_3\},\; \{x_1, x_2, z_2, z_3\},\; \{p_c, q_c, x_2, y_3\}.$$
  6. **$v \in M_{2,1}$** (in-arcs $a, b$, out-arc $c$): interior $\{x_1, x_2, z_a, z_b, y_1, y_2, z_1, z_2, z_3\}$; edges (size $4$):
     $$\{p_a, q_a, x_1, z_a\},\; \{p_b, q_b, x_1, z_b\},\; \{p_a, q_a, p_c, y_1\},\; \{p_b, q_b, p_c, y_1\},\; \{x_1, x_2, z_1, z_2\},\; \{x_1, x_2, z_1, z_3\},\; \{x_1, x_2, z_2, z_3\},\; \{p_c, q_c, x_2, y_2\}.$$

Set $V_{\text{main}} = \bigcup_{v \in N} V(H_v)$ and $\mathcal{E}_R = \bigcup_{v \in N} E(H_v)$. Every interior vertex has degree at most $5$ in $H_{\text{main}}$ (attained at $x_1$ in $B_{2,1}, M_{2,1}$), and every junction vertex has output-gadget degree $\le 3$ and input-gadget degree $\le 2$, so **every vertex of $H_{\text{main}}$ has degree at most $5$**.

### 3.1. Updating, Pairings, and the Greedy-Move Lemma

In the Maker–Breaker game on a hypergraph $H$ (Maker = Red moves first, Breaker = Green moves second), after a partial play with Maker vertices $R$ and Breaker vertices $B$, the **updated hypergraph** $H'$ is obtained by deleting all edges intersecting $B$ and replacing each remaining edge $e$ by $e \setminus R$. Maker wins iff $\emptyset \in E(H')$.

A **pairing** of a hypergraph $H$ is a set $\Pi$ of pairwise disjoint $2$-element subsets of $V(H)$ such that every $e \in E(H)$ contains some $\pi \in \Pi$. By the standard folklore pairing strategy, if $H'$ admits a pairing $\Pi$ (with Breaker to move or Maker to move), Breaker wins Maker–Breaker on $H'$ by claiming the partner of any paired vertex Maker claims (and playing arbitrarily otherwise). For a gadget $H_v$, a pairing $\Pi$ is **clean** if every pair in $\Pi$ is either a pair of interior vertices of $H_v$ or a junction pair $\{p_e, q_e\}$; a pair consisting of one junction vertex and one interior vertex is called **mixed**.

**Lemma 3.1 (Greedy-Move Lemma; Galliot–Sénizergues 2025 / Galliot `arXiv:2509.13819v3`, Lemma 2.4).** Let $H$ be a hypergraph, $x \in V(H)$, and $k \ge 1$. Call $x$ a **$k$-greedy move** if for every $y \in V(H) \setminus \{x\}$, either:
- *(i)* after Maker claims $x$ and Breaker claims $y$, Maker can force a win in at most $k$ additional Maker moves; or
- *(ii)* every edge $e \in E(H)$ containing $y$ also contains $x$.

Then every greedy move $x$ is optimal for Maker in Maker–Breaker on $H$: if Maker has a winning strategy on $H$, then for every Breaker reply $y \in V(H) \setminus \{x\}$, Maker still has a winning strategy on the updated hypergraph $H'$ after $(x, y)$.

*Proof.* Contrapositively, suppose Breaker has a winning strategy $\mathcal{S}$ on $H'$ after $(x, y)$. Then *(i)* fails, so *(ii)* holds ($y \in e \implies x \in e$). Playing on $H$, Breaker follows $\mathcal{S}$ on $V(H) \setminus \{x, y\}$ whenever Maker plays in $V(H) \setminus \{x, y\}$ (except that if Maker claims the final remaining vertex of $V(H) \setminus \{x, y\}$ leaving only $\{x, y\}$ uncolored, Breaker claims $x$ arbitrarily), and whenever Maker claims $x$ or $y$, Breaker immediately claims the other. Because every $(x, y)$-exchange leaves $V(H) \setminus \{x, y\}$ untouched, the projection onto $V(H) \setminus \{x, y\}$ is a valid play against $\mathcal{S}$ on $H'$, and Breaker claims at least one vertex of $\{x, y\}$. Thus every $e \in E(H)$ is killed: if $\{x, y\} \subseteq e$, Breaker claims $x$ or $y$; if $y \notin e$, then $e \setminus \{x\} \in E(H')$ is killed by $\mathcal{S}$; and $y \in e, x \notin e$ is impossible by *(ii)*. Hence Breaker wins on $H$. $\square$

### 3.2. Intact Gadget Pairings

**Claim 3.2 (Intact Pairings).** Every intact gadget $H_v$ ($v \in N \setminus \{s\}$) admits: (1) a clean pairing $\Pi(v)$; (2) for every non-input vertex $z \in V(H_v)$, a clean pairing $\Pi(v, z)$ not using $z$ (in particular, if $z$ is an output vertex, $\Pi(v, z)$ uses neither $z$ nor its twin); and (3) for every input vertex $z \in V(H_v)$, a pairing $\Pi(v, z)$ not using $z$ whose only mixed pair pairs the twin of $z$ with an interior vertex of $H_v$ (keeping all other junction pairs clean).

*Proof.* Explicitly (omitting symmetric swaps of $p_e \leftrightarrow q_e$, $b \leftrightarrow c$, or $(x_1, y_3, z_1, y_b) \leftrightarrow (x_2, y_4, z_2, y_c)$):
1. **$v \in N_{1,1}$:** $\Pi(v) = \{\{p_a, q_a\}, \{p_b, q_b\}\}$; $\Pi(v, z) = \Pi(v)$ for $z \in \{x_1, y_1, y_2, y_3\}$; $\Pi(v, p_a) = \{\{q_a, y_2\}, \{p_b, q_b\}, \{x_1, y_1\}\}$; $\Pi(v, p_b) = \{\{p_a, q_a\}, \{x_1, y_3\}\}$.
2. **$v \in B_{1,2}$:** $\Pi(v) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, y_3\}, \{x_2, y_4\}\}$; $\Pi(v, z) = \Pi(v)$ for $z \in \{x_3, y_1, y_2, y_5\}$; $\Pi(v, x_1) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_3, y_3\}, \{x_2, y_4\}\}$; $\Pi(v, y_3) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, x_3\}, \{x_2, y_4\}\}$; $\Pi(v, p_a) = \{\{q_a, y_1\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, y_3\}, \{x_2, y_2\}, \{x_3, y_4\}\}$; $\Pi(v, p_b) = \{\{p_a, q_a\}, \{p_c, q_c\}, \{x_1, y_3\}, \{x_2, y_4\}, \{x_3, y_5\}\}$.
3. **$v \in M_{1,2}$:** $\Pi(v) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, z_1\}, \{x_2, z_2\}\}$; $\Pi(v, z) = \Pi(v)$ for $z \in \{y_1, y_2, y_3, y_4, y_b, y_c\}$; $\Pi(v, x_1) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{y_3, z_1\}, \{x_2, z_2\}\}$; $\Pi(v, z_1) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, y_3\}, \{x_2, z_2\}\}$; $\Pi(v, p_a) = \{\{q_a, y_1\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, z_1\}, \{x_2, y_2\}, \{y_4, z_2\}\}$; $\Pi(v, p_b) = \{\{p_a, q_a\}, \{p_c, q_c\}, \{x_1, y_3\}, \{x_2, z_2\}, \{z_1, y_b\}\}$.
4. **$v \in B_{2,1}$:** $\Pi(v) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, x_2\}\}$; $\Pi(v, z) = \Pi(v)$ for $z \in \{y_1, y_2, y_3, z_1, z_2, z_3\}$; $\Pi(v, x_1) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_2, z_1\}, \{z_2, z_3\}\}$; $\Pi(v, x_2) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, z_1\}, \{z_2, z_3\}\}$; $\Pi(v, p_a) = \{\{q_a, y_2\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, y_1\}, \{x_2, z_1\}, \{z_2, z_3\}\}$; $\Pi(v, p_c) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{x_1, z_1\}, \{z_2, z_3\}, \{x_2, y_3\}\}$.
5. **$v \in M_{2,1}$:** $\Pi(v) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, x_2\}\}$; $\Pi(v, z) = \Pi(v)$ for $z \in \{y_1, y_2, z_1, z_2, z_3, z_a, z_b\}$; $\Pi(v, x_1) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_2, z_1\}, \{z_2, z_3\}\}$; $\Pi(v, x_2) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, z_1\}, \{z_2, z_3\}\}$; $\Pi(v, p_a) = \{\{q_a, y_1\}, \{p_b, q_b\}, \{p_c, q_c\}, \{x_1, z_a\}, \{x_2, z_1\}, \{z_2, z_3\}\}$; $\Pi(v, p_c) = \{\{p_a, q_a\}, \{p_b, q_b\}, \{x_1, z_1\}, \{z_2, z_3\}, \{x_2, y_2\}\}$.

Each pairing is verified exhaustively in `verify.py` (Suite 2). $\square$

### 3.3. Regular Play, $\le 2$-Move Breaker Deviations, and Corrected Maker-Deviation Pairings

**Regular play** tracks a single *active node* $v \in N$ (initially $v = s$). When $v$ is active for the first time, players execute a sequence of `(Maker, Breaker)` move pairs inside $H_v$ ending with Maker claiming an output pair $\{p_e, q_e\}$ of some out-arc $e = \overrightarrow{v w}$, which makes $w$ the new active node:
- **$s \in B_{0,1}$:** $(p_a, y_1), (q_a, y_2)$ — activates $w$ via $a$.
- **$v \in N_{1,1}$** (entered via $a$): $(x_1, y_1), (p_b, y_2), (q_b, y_3)$ — activates $w$ via $b$.
- **$v \in B_{1,2}$** (entered via $a$): $(x_1, y_1), (x_2, y_2)$, then Maker plays $x_3$ and **Breaker chooses** $y_4$ or $y_3$:
  - if Breaker plays $y_4$: $(p_b, y_3), (q_b, y_5)$ — activates $w_b$ via $b$;
  - if Breaker plays $y_3$: $(p_c, y_4), (q_c, y_5)$ — activates $w_c$ via $c$.
- **$v \in M_{1,2}$** (entered via $a$): $(x_1, y_1), (x_2, y_2)$, then **Maker chooses** $z_1$ or $z_2$:
  - if Maker plays $z_1$: Breaker plays $z_2$, then $(p_b, y_3), (q_b, y_b)$ — activates $w_b$ via $b$;
  - if Maker plays $z_2$: Breaker plays $z_1$, then $(p_c, y_4), (q_c, y_c)$ — activates $w_c$ via $c$.
- **$v \in B_{2,1}$** (entered via $a$ or $b$): $(x_1, y_1), (p_c, y_2)$, then Maker plays $x_2$, Breaker picks any $z_i \in \{z_1, z_2, z_3\}$, then $(z_{i+1}, z_{i+2})$ (indices mod $3$), then $(q_c, y_3)$ — activates $w$ via $c$.
- **$v \in M_{2,1}$** (entered via $a$; symmetrically via $b$): $(x_1, z_a), (p_c, y_1)$, then Maker plays $x_2$, Breaker picks any $z_i \in \{z_1, z_2, z_3\}$, then $(z_{i+1}, z_{i+2})$, then $(q_c, y_2)$ — activates $w$ via $c$.

Regular play terminates the first time a previously active node $w$ becomes active a second time (necessarily $w \in B_{2,1} \cup M_{2,1}$).

**Claim 3.3 (Regular-Play State & Updated Pairings).** At the end of any sequence of regular play, Maker has not filled any edge, and for each $t \in N$ with updated gadget $H'_t$:
1. If $t$ has never been active, $H'_t = H_t$.
2. If $t$ was active previously and $t \notin M_{2,1}$, then $E(H'_t) = \emptyset$.
3. If $t$ was active previously, is not currently active, and $t \in M_{2,1}$, then $E(H'_t) = \{\{p_g, q_g, z_g\}\}$ where $g$ is the unused incoming arc of $t$.
4. If $t$ is active for the first time (entered via arc $e$), Maker owns $\{p_e, q_e\}$ and all other vertices of $H_t$ are unpicked.
5. If $t$ is active for the second time, then $E(H'_t) = \emptyset$ if $t \in B_{2,1}$, and $E(H'_t) = \{\{z_g\}\}$ (an immediate $1$-move Maker win) if $t \in M_{2,1}$.

Furthermore, every non-active node $t \in N$ admits pairings $\Pi'(t)$ and $\Pi'(t, z)$ with the exact same clean/mixed properties as Claim 3.2 (taking $\Pi'(t) = \Pi(t), \Pi'(t, z) = \Pi(t, z)$ if intact; $\emptyset$ if $E(H'_t) = \emptyset$; and $\Pi'(t) = \Pi'(t, z_g) = \{\{p_g, q_g\}\}$, $\Pi'(t, p_g) = \{\{q_g, z_g\}\}$, $\Pi'(t, q_g) = \{\{p_g, z_g\}\}$ if $t \in M_{2,1}$ was previously active).

*Proof.* Direct induction on the number of sequences (each sequence touches only interior vertices of the active gadget $H_v$ and its chosen output pair $\{p_e, q_e\}$, killing all edges of $H_v$ except $\{p_g, q_g, x_1, z_g\} \to \{p_g, q_g, z_g\}$ when $v \in M_{2,1}$). $\square$

**Claim 3.4 ($\le 2$-Move Win on Any Breaker Deviation).** Suppose both players have followed regular play up to some Maker move $m$ of regular play (so regular play is not yet over). If Breaker replies with any move $b$ not prescribed by regular play (including playing outside $V_{\text{main}}$), then Maker can force completion of an edge of $\mathcal{E}_R$ in **at most $2$ additional Maker moves** (in fact $1$ move for all moves except $x_2$ in $B_{2,1}/M_{2,1}$ and $x_3$ in $B_{1,2}$, where Maker wins in at most $2$ moves). Moreover, every Maker move of regular play *other than* $z_1/z_2$ in $M_{1,2}$ and $x_3, q_b/q_c$ in $B_{1,2}$ is a $1$-greedy or $2$-greedy move in $H_{\text{main}}$.

*Proof.* By direct inspection of every step of regular play:
- **$s \in B_{0,1}$:** When Maker plays $p_a$ (resp. $q_a$), edge $\{p_a, y_1\}$ (resp. $\{q_a, y_2\}$) reduces to $\{y_1\}$ (resp. $\{y_2\}$). If Breaker plays $b \neq y_1$ (resp. $b \neq y_2$), Maker plays $y_1$ (resp. $y_2$) and wins in **$1$ move**. Since $y_1$ (resp. $y_2$) is an interior vertex of $H_s$ appearing solely in $\{p_a, y_1\}$ (resp. $\{q_a, y_2\}$), both $p_a$ and $q_a$ are $1$-greedy moves.
- **Forced responses:** After $x_1, p_b, q_b$ in $N_{1,1}$; $x_1, x_2, p_b, q_b$ in $B_{1,2}$; $x_1, x_2, z_1, p_b, q_b$ in $M_{1,2}$; and $x_1, p_c, z_{i+1}, q_c$ in $B_{2,1}/M_{2,1}$, Maker owns $3$ vertices of a size-$4$ edge whose sole remaining vertex is the prescribed interior Breaker response $y$. If Breaker plays $b \neq y$, Maker claims $y$ and wins in **$1$ move**. Except for $z_1/z_2$ in $M_{1,2}$ and $q_b/q_c$ in $B_{1,2}$, every surviving edge of $H_{\text{main}}$ containing $y$ also contains the Maker move $m$ (for $x_1 \to y_1$ and $p_c \to y_2$ in $B_{2,1}$, and $p_c \to y_1$ in $M_{2,1}$, $y$ lies in two surviving edges, both containing $m$; for $p_b \to y_3$ in $B_{1,2}$ and $z_{i+1} \to z_{i+2}$ in $B_{2,1}/M_{2,1}$, Breaker's preceding pick killed all other edges containing $y$; in all remaining cases $y$ lies in a unique edge), so $m$ is $1$-greedy.
- **Move $x_2$ in $B_{2,1} \cup M_{2,1}$:** Maker owns $\{x_1, x_2\}$, reducing the three untouched edges $\{x_1, x_2, z_1, z_2\}$, $\{x_1, x_2, z_1, z_3\}$, $\{x_1, x_2, z_2, z_3\}$ to $\{z_1, z_2\}, \{z_1, z_3\}, \{z_2, z_3\}$. If Breaker plays $b \notin \{z_1, z_2, z_3\}$, Maker claims $z_1$ (Move 1), threatening both $z_2$ and $z_3$; after any Breaker reply, Maker claims the untouched vertex of $\{z_2, z_3\}$ (Move 2) and wins in **$2$ moves**. Every surviving edge containing $z_1, z_2,$ or $z_3$ contains $x_2$, so $x_2$ is $2$-greedy.
- **Move $x_3$ in $B_{1,2}$:** Maker owns $\{x_1, x_2, x_3\}$, reducing $\{x_1, x_2, y_3, y_4\}$, $\{p_b, x_1, x_3, y_3\}$, $\{p_c, x_2, x_3, y_4\}$ to $\{y_3, y_4\}$, $\{p_b, y_3\}$, $\{p_c, y_4\}$. If Breaker plays $b \notin \{y_3, y_4\}$, then: if $b \neq p_b$, Maker claims $y_3$ (Move 1), threatening both $y_4$ and $p_b$, and wins on Move 2; if $b = p_b$, then $b \neq p_c$, so Maker claims $y_4$ (Move 1), threatening both $y_3$ and $p_c$, and wins on Move 2. Hence Maker wins in **$2$ moves**. $\square$

**Claim 3.5 (Maker Non-Greedy Deviations Yield a Global Pairing — Corrected Case 3).** Suppose both players have followed regular play up to one of the three non-greedy Maker moves of regular play (Case 1: choosing $z_1/z_2$ in $M_{1,2}$; Case 2: playing $x_3$ in $B_{1,2}$; Case 3: playing $q_b$ in $B_{1,2}$ after Breaker chose $y_4$, Maker played $p_b$, and Breaker played $y_3$, or symmetrically $q_c$). If Maker instead plays any other unpicked vertex $x \in V_{\text{main}}$, then Breaker has a legal reply after which the entire updated hypergraph $H'_{\text{main}}$ admits a global pairing $\mathbf{\Pi}$ (hence Breaker wins Maker–Breaker on $H_{\text{main}}$).

*Proof.* Let $v$ be the active node, with out-arcs $b = \overrightarrow{v w_b}, c = \overrightarrow{v w_c}$ ($w_b \neq w_c$ since $(N, A_D)$ is simple; note $s$ was already cleared in Sequence 1 so $\Pi'(s) = \Pi'(s, \cdot) = \emptyset$). In every case below, whenever two gadgets share an untouched junction pair $\{p_e, q_e\}$ cleanly, the set union includes $\{p_e, q_e\}$ once; we verify that no mixed pair conflicts with any other pair and no pair uses a picked vertex.

- **Case 1 ($v \in M_{1,2}$, Maker plays $x \notin \{z_1, z_2\}$):**
  - *1(a) $x \in \{y_3, y_4, y_b, y_c\}$:* Breaker plays $z_1$. Surviving edges of $H'_v$ are $\{p_c, y_4, z_2\}$ and $\{p_c, q_c, y_c, z_2\}$, covered by $\{\{p_c, z_2\}\}$. Set $\mathbf{\Pi} = \{\{p_c, z_2\}\} \cup \Pi'(w_c, p_c) \cup \bigcup_{t \notin \{v, w_c\}} \Pi'(t)$ (since $H_v$ uses $p_c$ and not $q_c$, $\Pi'(w_c, p_c)$'s possible mixed pair on $q_c$ has no conflict).
  - *1(b) $x \in \{p_b, q_b\}$ (symmetrically $\{p_c, q_c\}$):* Breaker plays $z_1$, leaving only the $c$-edges in $H'_v$ covered by $\{\{p_c, z_2\}\}$. Since $w_b \neq w_c$ and $H_v$ uses neither $p_b$ nor $q_b$ nor $q_c$, set $\mathbf{\Pi} = \{\{p_c, z_2\}\} \cup \Pi'(w_b, x) \cup \Pi'(w_c, p_c) \cup \bigcup_{t \notin \{v, w_b, w_c\}} \Pi'(t)$.
  - *1(c) $x \notin V(H_v)$:* Breaker plays $z_1$. Now $H'_v$ has the **clean** pairing $\Pi_v = \{\{p_c, q_c\}, \{y_4, z_2\}\}$ (covering $\{p_c, y_4, z_2\}$ and $\{p_c, q_c, y_c, z_2\}$). If $x$ is interior to $u \neq v$, set $\mathbf{\Pi} = \Pi_v \cup \Pi'(u, x) \cup \bigcup_{t \notin \{v, u\}} \Pi'(t)$ (all clean). If $x \in \{p_e, q_e\}$ for an arc $e = \overrightarrow{u_1 u_2}$ ($e \notin \{a, b, c\}$ since $x \notin V(H_v)$, so $v \notin \{u_1, u_2\}$), $\Pi'(u_1, x)$ is clean and uses neither $x$ nor its twin $x'$, while $\Pi'(u_2, x)$ puts a mixed pair only on $x'$ and keeps $\{p_c, q_c\}$ clean (even if $u_2 = w_c$). Set $\mathbf{\Pi} = \Pi_v \cup \Pi'(u_1, x) \cup \Pi'(u_2, x) \cup \bigcup_{t \notin \{v, u_1, u_2\}} \Pi'(t)$.

- **Case 2 ($v \in B_{1,2}$, Maker plays $x \neq x_3$):**
  - *2(a) $x = y_3$ (symmetrically $y_4$):* Breaker plays $y_4$, leaving $\{p_b, x_3\}, \{p_b, q_b, x_3, y_5\}, \{p_c, q_c, x_3, y_5\}$ in $H'_v$, covered by $\{\{p_b, x_3\}, \{p_c, q_c\}\}$. Set $\mathbf{\Pi} = \{\{p_b, x_3\}, \{p_c, q_c\}\} \cup \Pi'(w_b, p_b) \cup \bigcup_{t \notin \{v, w_b\}} \Pi'(t)$.
  - *2(b) $x \in \{p_b, q_b, p_c, q_c, y_5\}$:* Breaker plays $x_3$, leaving only $\{y_3, y_4\}$ in $H'_v$ (interior-only pair). If $x = y_5$, set $\mathbf{\Pi} = \{\{y_3, y_4\}\} \cup \bigcup_{t \neq v} \Pi'(t)$. If $x \in \{p_b, q_b\}$ (symmetrically $\{p_c, q_c\}$), set $\mathbf{\Pi} = \{\{y_3, y_4\}\} \cup \Pi'(w_b, x) \cup \bigcup_{t \notin \{v, w_b\}} \Pi'(t)$.
  - *2(c) $x \notin V(H_v)$:* Breaker plays $x_3$, leaving only $\{y_3, y_4\}$ in $H'_v$. If $x$ is interior to $u \neq v$, set $\mathbf{\Pi} = \{\{y_3, y_4\}\} \cup \Pi'(u, x) \cup \bigcup_{t \notin \{v, u\}} \Pi'(t)$; if $x \in \{p_e, q_e\}$ for $e = \overrightarrow{u_1 u_2}$, set $\mathbf{\Pi} = \{\{y_3, y_4\}\} \cup \Pi'(u_1, x) \cup \Pi'(u_2, x) \cup \bigcup_{t \notin \{v, u_1, u_2\}} \Pi'(t)$.

- **Case 3 ($v \in B_{1,2}$ after Maker picked $p_b$ and Breaker picked $y_4, y_3$; Maker plays $x \neq q_b$; note $p_b$ is already picked by Maker!):**
  - *3(a) $x \in \{p_c, q_c\}$:* Breaker plays $y_5$, killing all edges of $H'_v$ ($E(H'_v) = \emptyset$). Since $w_b \neq w_c$ and $H_v$ uses no pairs at all, both $\Pi'(w_b, p_b)$ (avoiding the already-picked $p_b$) and $\Pi'(w_c, x)$ (avoiding $x$) have their possible mixed pairs strictly on $q_b$ and the twin of $x$ respectively, with zero conflict. Set
    $$\mathbf{\Pi} = \Pi'(w_b, p_b) \cup \Pi'(w_c, x) \cup \bigcup_{t \notin \{v, w_b, w_c\}} \Pi'(t).$$
  - *3(b) $x \notin \{q_b, p_c, q_c\}$ (so $x = y_5$ or $x \notin V(H_v)$):* Breaker plays **$q_b$**. In $H'_v$, $q_b$ kills $\{p_b, q_b, x_3, y_5\}$, leaving only $\{p_c, q_c, y_5\}$, covered by the clean pair $\{p_c, q_c\}$. Crucially, in $H'_{w_b}$ (whether $w_b$ is intact or a previously visited $M_{2,1}$ with sole surviving edge $\{p_b, q_b, z_b\}$), **every surviving edge containing $p_b$ also contains $q_b$**; hence Breaker's pick $q_b$ kills every edge of $H'_{w_b}$ containing $p_b$ or $q_b$. Moreover, since $x \notin \{p_b, q_b\}$, neither $\Pi'(w_b)$ nor $\Pi'(w_b, x)$ puts any mixed pair on $p_b$ or $q_b$—the only pair that can touch $\{p_b, q_b\}$ is the clean pair $\pi_b := \{p_b, q_b\}$ itself! Deleting $\pi_b$ therefore leaves a valid pairing covering all surviving edges of $H'_{w_b}$ without using $p_b$ or $q_b$. Explicitly:
    - if $x = y_5$: $\mathbf{\Pi} = \{\{p_c, q_c\}\} \cup \big(\bigcup_{t \neq v} \Pi'(t)\big) \setminus \{\pi_b\}$;
    - if $x$ is interior to $u \neq v$: $\mathbf{\Pi} = \{\{p_c, q_c\}\} \cup \big(\Pi'(u, x) \cup \bigcup_{t \notin \{v, u\}} \Pi'(t)\big) \setminus \{\pi_b\}$;
    - if $x \in \{p_e, q_e\}$ for $e = \overrightarrow{u_1 u_2}$ ($e \neq b$ and $v \notin \{u_1, u_2\}$): $\mathbf{\Pi} = \{\{p_c, q_c\}\} \cup \big(\Pi'(u_1, x) \cup \Pi'(u_2, x) \cup \bigcup_{t \notin \{v, u_1, u_2\}} \Pi'(t)\big) \setminus \{\pi_b\}$.

All cases are exhaustively verified across full digraphs (including visited $M_{2,1}$ targets) in `verify.py` (Suite 3). $\square$

**Proposition 3.6 (Outcome of Maker–Breaker on $H_{\text{main}}$).**
1. If Alice wins normalized Geography on $(N, A_D, s)$, then Maker has a winning strategy $\sigma_A$ on $H_{\text{main}}$ following regular play such that if Breaker ever deviates from regular play, $\sigma_A$ completes an edge of $\mathcal{E}_R$ in at most $2$ additional Maker moves.
2. If Bob wins normalized Geography on $(N, A_D, s)$, then Breaker has a winning strategy $\tau_B$ in the Maker–Breaker game on $H_{\text{main}}$.

*Proof.* (1) Maker simulates Alice's Geography winning strategy inside regular play (making Alice's choices at $M_{1,2}$ gadgets and reading Bob's choices from $B_{1,2}$ gadgets). If Breaker never deviates, Bob eventually revisits some $w \in M_{2,1}$, and by Claim 3.3(5) Maker fills $\{z_g\}$ on the next move and wins. If Breaker ever deviates, Claim 3.4 gives Maker a forced win in at most $2$ additional moves.
(2) Suppose for contradiction that Maker had a winning strategy on $H_{\text{main}}$ when Bob has a Geography winning strategy $\sigma_B$. Starting from the initial position, whenever regular play prescribes a greedy Maker move (Claim 3.4), Lemma 3.1 guarantees Maker still has a winning strategy after making that move and receiving any Breaker response; whenever regular play prescribes a non-greedy Maker move, Claim 3.5 guarantees any deviation loses immediately, so Maker's winning strategy must follow regular play. Meanwhile Breaker follows regular play using $\sigma_B$ at $B_{1,2}$ gadgets. Since $\sigma_B$ wins Geography, Alice must eventually revisit some $w \in B_{2,1}$, ending regular play with $E(H'_w) = \emptyset$ (Claim 3.3(5)); then $\mathbf{\Pi} = \bigcup_{t \neq w} \Pi'(t)$ is a clean global pairing of $H'_{\text{main}}$, so Breaker wins—contradiction. Because Maker–Breaker on the finite hypergraph $H_{\text{main}}$ is a finite two-player zero-sum perfect-information game with no ties (Zermelo's theorem), Breaker has a winning strategy $\tau_B$ on $H_{\text{main}}$. $\square$

---

## 4. Stage 2: Disjoint $3$-Uniform Green-Win Gadget $D_G$ and Zero-Tie Asymmetric Maker–Maker

Define the fixed $3$-uniform hypergraph $D_G = (V(D_G), \mathcal{E}_G)$ disjoint from $V_{\text{main}}$ as the disjoint union $D_G = T^{(1)} \sqcup T^{(2)}$ of two isomorphic complete height-$2$ binary-tree hypergraphs:
- For $c \in \{1, 2\}$, $V(T^{(c)}) = \{r_c,\, a_{c,0},\, a_{c,1},\, b_{c,00},\, b_{c,01},\, b_{c,10},\, b_{c,11}\}$ ($7$ vertices) and
  $$E(T^{(c)}) = \big\{\{r_c, a_{c,0}, b_{c,00}\},\; \{r_c, a_{c,0}, b_{c,01}\},\; \{r_c, a_{c,1}, b_{c,10}\},\; \{r_c, a_{c,1}, b_{c,11}\}\big\}$$
  ($4$ hyperedges of size $3$).
- Thus $|V(D_G)| = 14$, $|\mathcal{E}_G| = 8$, every hyperedge in $\mathcal{E}_G$ has size **$3$**, and every vertex of $D_G$ has degree at most $4$ (attained at $r_1, r_2$).

Consider the **asymmetric Maker–Maker game** on $(U_{\text{hyp}}, \mathcal{E}_R, \mathcal{E}_G)$ where $U_{\text{hyp}} = V_{\text{main}} \sqcup V(D_G)$: Red and Green alternate claiming unclaimed elements of $U_{\text{hyp}}$ (Red moves first); Red wins immediately upon owning all elements of some $W \in \mathcal{E}_R$, and Green wins immediately upon owning all elements of some $W' \in \mathcal{E}_G$.

**Theorem 4.1 (Zero-Tie Asymmetric Rank-$4$ Maker–Maker Reduction).**
1. If Alice wins normalized Geography on $(N, A_D, s)$, then **Red has a winning strategy** in $(U_{\text{hyp}}, \mathcal{E}_R, \mathcal{E}_G)$.
2. If Bob wins normalized Geography on $(N, A_D, s)$, then **Green has a winning strategy** in $(U_{\text{hyp}}, \mathcal{E}_R, \mathcal{E}_G)$.

*Proof.*
1. **($\Rightarrow$) Alice wins Geography:** Red plays the winning strategy $\sigma_A$ of Proposition 3.6(1) entirely inside $V_{\text{main}}$ (ignoring $D_G$).
   - If Green never deviates from regular play on $H_{\text{main}}$, Green claims $0$ vertices of $D_G$ throughout, and Red completes an edge of $\mathcal{E}_R$ on the move immediately after regular play ends; Red wins.
   - Otherwise, consider the **first** turn $t$ on which Green deviates from regular play (either by claiming a non-regular vertex of $V_{\text{main}}$ or by claiming a vertex of $V(D_G)$). Immediately after turn $t$, Green owns **at most $1$** vertex of $V(D_G)$. By Proposition 3.6(1) and Claim 3.4, Red immediately switches to Red's forced win inside $V_{\text{main}}$ and completes an edge of $\mathcal{E}_R$ in **at most $2$ additional Red moves**: Red's first move (turn $t+1$), Green's sole intervening move (turn $t+2$, after which Green still owns **at most $2$** vertices of $V(D_G)$), and Red's second move (turn $t+3$, completing an edge of $\mathcal{E}_R$). Because every edge of $\mathcal{E}_G$ has size **$3 > 2$**, Green cannot complete any edge of $\mathcal{E}_G$ on or before turn $t+2$. Hence Red wins first.

2. **($\Leftarrow$) Bob wins Geography:** Let $\tau_B$ be Breaker's winning strategy on $H_{\text{main}}$ from Proposition 3.6(2). Green plays on $U_{\text{hyp}} = V_{\text{main}} \sqcup V(D_G)$ while maintaining a phase counter $p \in \{0, 1, 2\}$ (and chosen indices $c \in \{1, 2\}, j \in \{0, 1\}$) for $D_G$, responding to each Red move $x \in U_{\text{hyp}}$ as follows:
   - **If $x \in V_{\text{main}}$:** Feed $x$ to the simulated Maker–Breaker game on $H_{\text{main}}$. If at least one unclaimed vertex remains in $V_{\text{main}}$, Green claims $\tau_B$'s reply in $V_{\text{main}}$. Otherwise ($V_{\text{main}}$ is now completely claimed), Green executes the next **Green Phase move** in $D_G$ below.
   - **If $x \in V(D_G)$:** Green immediately executes the next **Green Phase move** in $D_G$ below.

   **Green Phase moves in $D_G$:**
   - *Phase $0$:* Pick a copy $T^{(c)}$ ($c \in \{1, 2\}$) containing no Red vertex, claim $r_c$, and set $p \leftarrow 1$.
   - *Phase $1$:* Pick a branch $j \in \{0, 1\}$ of $T^{(c)}$ such that $\{a_{c,j}, b_{c,j0}, b_{c,j1}\}$ contains no Red vertex, claim $a_{c,j}$, and set $p \leftarrow 2$.
   - *Phase $2$:* Pick an unclaimed leaf $b_{c,jk} \in \{b_{c,j0}, b_{c,j1}\}$ and claim it, completing $\{r_c, a_{c,j}, b_{c,jk}\} \in \mathcal{E}_G$.

   **Correctness:**
   - *Red never wins:* Every edge of $\mathcal{E}_R$ is contained in $V_{\text{main}}$. The restriction of play to $V_{\text{main}}$ is a legal play of Maker–Breaker on $H_{\text{main}}$ in which Breaker always follows $\tau_B$ (if $|V_{\text{main}}|$ is odd, Red claims the final vertex of $V_{\text{main}}$ with no move left in $V_{\text{main}}$, which is the final move of Maker–Breaker on $H_{\text{main}}$). Since $\tau_B$ is a winning strategy for Breaker on $H_{\text{main}}$, Red never completes any edge of $\mathcal{E}_R$.
   - *Green's Phase invariants hold and Green wins:* Every Red move inside $V(D_G)$ triggers an immediate Green Phase move in $D_G$. Therefore:
     - immediately before Phase $0$, Red has claimed at most $1$ vertex of $D_G$, leaving at least one of $T^{(1)}, T^{(2)}$ completely untouched;
     - immediately after Phase $0$, Green owns $r_c$ and all $6$ remaining vertices of $T^{(c)}$ are unclaimed;
     - between Phase $0$ and Phase $1$, Red claims at most $1$ vertex of $D_G$, leaving at least one of the two $3$-vertex branches $\{a_{c,0}, b_{c,00}, b_{c,01}\}$ or $\{a_{c,1}, b_{c,10}, b_{c,11}\}$ completely untouched;
     - between Phase $1$ and Phase $2$, Red claims at most $1$ vertex of $D_G$, leaving at least one of $\{b_{c,j0}, b_{c,j1}\}$ unclaimed.
     Finally, because $V_{\text{main}}$ is finite, Red can play inside $V_{\text{main}}$ at most $\lceil |V_{\text{main}}|/2 \rceil$ times; thus Green is guaranteed to execute Phases $0, 1, 2$ in finite time (never exhausting $V(D_G)$ before completing $\{r_c, a_{c,j}, b_{c,jk}\} \in \mathcal{E}_G$). Hence Green wins first. $\square$

---

## 5. Stage 3: Fixed $40$-Vertex Bipartite $\Delta(A) = 4$ Graph $A$ and Exact Game Isomorphism to `GAchieve-Ramsey`

### 5.1. Definition of the Fixed Graph $A$
Construct $A$ as follows:
1. Take one copy of the $3$-cube $Q_3$ ($8$ vertices, $12$ edges, $3$-regular, bipartite, $3$-vertex-connected) with distinguished vertex $s_0$.
2. Attach a spine path $s_0 - s_1 - s_2 - s_3 - s_4$ ($4$ new vertices, $4$ new edges).
3. For each $t \in \{1, 2, 3, 4\}$, attach a length-$2$ leg path $s_t - \ell_t - a_t$ ($2$ new vertices, $2$ new edges) and identify $a_t$ with one vertex of a fresh copy $B_t$ of $K_{3,3}$ ($5$ additional vertices, $9$ new edges; $3$-regular, bipartite, $3$-vertex-connected).

**Properties of $A$:**
- $|V(A)| = 8 + 4 + 4(2 + 5) = 40$, $|E(A)| = 12 + 4 + 4(2 + 9) = 60$.
- Simple, connected, and **bipartite** (bipartite blocks $Q_3$ and $B_1, \dots, B_4$ joined by a tree).
- Exact degree distribution: $5$ vertices of degree $2$ ($s_4$ and $\ell_1, \dots, \ell_4$), $30$ vertices of degree $3$ ($7$ in $Q_3$, $s_1, s_2, s_3$, and $5$ in each $B_t$), and $5$ vertices of degree $4$ ($s_0$ and $a_1, \dots, a_4$). Thus **$\Delta(A) = 4$**.

### 5.2. Construction of $(G, A, E^r, E^g)$ from $(U_{\text{hyp}}, \mathcal{E}_R, \mathcal{E}_G)$
Given $(U_{\text{hyp}}, \mathcal{E}_R, \mathcal{E}_G)$ from Section 4 (every $W \in \mathcal{E}_R \cup \mathcal{E}_G$ satisfies $1 \le |W| \le 4$, and every $u \in U_{\text{hyp}}$ belongs to at most $5$ sets in $\mathcal{E}_R \cup \mathcal{E}_G$, since $V_{\text{main}}$ and $V(D_G)$ are disjoint with max degrees $5$ and $4$ respectively), construct $G = (V, E^r \cup E^g \cup U)$ as follows (all newly introduced vertices are pairwise distinct):
1. **Uncolored element edges ($U$):** For each $u \in U_{\text{hyp}}$, create two vertices $p_u, q_u$ and one **uncolored** edge $e_u = p_u q_u \in U$.
2. **Red winning-set frames (edges in $E^r$):** For each $W = \{u_1, \dots, u_r\} \in \mathcal{E}_R$ ($1 \le r \le 4$, distinct elements $u_1, \dots, u_r$):
   - Create a fresh precolored red copy $Q_W$ of $Q_3$ with distinguished vertex $s_{W,0}$, and a fresh precolored red spine $s_{W,0} - s_{W,1} - s_{W,2} - s_{W,3} - s_{W,4}$.
   - For each $t \in \{1, \dots, r\}$ (let $u = u_t$): create five fresh vertices $\ell_{W,t}$ and $I_{W,t} = \{a_{W,t,1}, a_{W,t,2}, b_{W,t,1}, b_{W,t,2}\}$. Add to $E^r$ the $8$ edges of $K_{3,3} - p_u q_u$ on parts $\{p_u, a_{W,t,1}, a_{W,t,2}\}$ and $\{q_u, b_{W,t,1}, b_{W,t,2}\}$, together with the length-$2$ leg path $s_{W,t} - \ell_{W,t} - a_{W,t,1}$ if $t$ is even, or $s_{W,t} - \ell_{W,t} - b_{W,t,1}$ if $t$ is odd.
   - For each $t \in \{r+1, \dots, 4\}$ (padding legs): create a fresh vertex $\ell_{W,t}$ and a fresh $6$-vertex copy $B_{W,t}^{\text{pad}}$ of $K_{3,3}$ with distinguished vertex $a_{W,t}^{\text{pad}}$, and add the leg $s_{W,t} - \ell_{W,t} - a_{W,t}^{\text{pad}}$ and all $9$ edges of $B_{W,t}^{\text{pad}}$ to $E^r$.
3. **Green winning-set frames (edges in $E^g$):** Repeat Step 2 verbatim for every $W' = \{v_1, \dots, v_s\} \in \mathcal{E}_G$ ($s = 3$), placing all newly created edges in $E^g$ instead of $E^r$.

**Elementary properties of $G$:**
- **Simple and disjoint color sets:** Every edge added in Steps 2–3 is incident to at least one newly created private vertex, never between $p_u$ and $q_u$; hence $G$ is simple and $E^r, E^g, U$ are pairwise disjoint.
- **Bipartite:** Define $c : V(G) \to \{0, 1\}$ by $c(p_u) = 0, c(q_u) = 1$ for all $u \in U_{\text{hyp}}$; inside every $I_{W,t}$, $c(a_{W,t,1}) = c(a_{W,t,2}) = 0$ and $c(b_{W,t,1}) = c(b_{W,t,2}) = 1$; on every spine, $c(s_{W,0}) = 0, c(s_{W,1}) = 1, c(s_{W,2}) = 0, c(s_{W,3}) = 1, c(s_{W,4}) = 0$ (extending $c$ to the bipartite $Q_W$ and padding copies $B_{W,t}^{\text{pad}}$). For odd $t$, $c(s_{W,t}) = 1, c(\ell_{W,t}) = 0, c(b_{W,t,1}) = 1$; for even $t$, $c(s_{W,t}) = 0, c(\ell_{W,t}) = 1, c(a_{W,t,1}) = 0$. Every edge of $G$ connects color $0$ to color $1$.
- **Maximum degree $\Delta(G) \le 11$:** Every $p_u$ or $q_u$ has $1$ uncolored edge $e_u$ plus $2$ edges per winning set containing $u$ ($\le 1 + 2 \cdot 5 = 11$); every other vertex of $G$ has degree at most $4$.
- **Polynomial-time size:** $|V(G)|, |E(G)| = O(|N|)$.

### 5.3. Subgraph Rigidity and Exact Game Isomorphism

For any subset $R \subseteq U_{\text{hyp}}$, let $G_R := (V(G), E^r \cup \{e_u : u \in R\})$ be the red subgraph when Red has claimed the edges $\{e_u : u \in R\}$ (all green edges $E^g$ are absent from $G_R$). Symmetrically, for any $B \subseteq U_{\text{hyp}}$, let $G_B := (V(G), E^g \cup \{e_u : u \in B\})$.

**Claim 5.1 (Unique $Q_3$ and $K_{3,3}$ Subgraphs).** In $G_R$:
1. Every subgraph isomorphic to $Q_3$ is one of the red anchors $Q_W$ ($W \in \mathcal{E}_R$).
2. Every subgraph isomorphic to $K_{3,3}$ is either a red padding anchor $B_{W,t}^{\text{pad}}$ ($W \in \mathcal{E}_R, |W| < t \le 4$) or a completed variable block $B_{W,t} := G_R[I_{W,t} \cup \{p_{u_t}, q_{u_t}\}]$ for some $W \in \mathcal{E}_R, 1 \le t \le |W|$ with **$u_t \in R$**.

The identical statement holds for $G_B$ with $\mathcal{E}_G$ and $B$ in place of $\mathcal{E}_R$ and $R$.

*Proof.* Let $H \subseteq G_R$ be any $3$-regular, $3$-vertex-connected subgraph (such as $Q_3$ or $K_{3,3}$). Since $\delta(H) = 3$, $H$ cannot contain any vertex of degree $\le 2$ in $G_R$ (and iteratively cannot contain any vertex of degree $\le 2$ after pruning vertices excluded from $H$).
- Every internal leg vertex $\ell_{W,t}$ ($W \in \mathcal{E}_R, 1 \le t \le 4$) has degree exactly $2$ in $G_R$, so $\ell_{W,t} \notin V(H)$.
- Removing all $\ell_{W,t}$ from $G_R$ turns each spine $s_{W,0} - s_{W,1} - s_{W,2} - s_{W,3} - s_{W,4}$ into a pending path attached to $Q_W$ at $s_{W,0}$; iteratively pruning degree-$1$ vertices excludes $s_{W,4}, s_{W,3}, s_{W,2}, s_{W,1}$ from $V(H)$.
- The remaining graph is the vertex-disjoint union of:
  - each isolated $Q_W \cong Q_3$ ($8$ vertices; $K_{3,3}$-free because every pair of vertices in $Q_3$ has $\le 2$ common neighbors whereas two vertices in the same part of $K_{3,3}$ have $3$ common neighbors);
  - each isolated $B_{W,t}^{\text{pad}} \cong K_{3,3}$ ($6 < 8$ vertices, so $Q_3$-free);
  - for each $u \in U_{\text{hyp}}$, the component $C_u$ with vertex set $\{p_u, q_u\} \sqcup \bigsqcup_{(W, t): u_t = u} I_{W,t}$, where distinct sets $I_{W,t}$ have no edges between them and connect to the rest of $C_u$ only through $\{p_u, q_u\}$.
- Since $H$ is connected, $H$ lies inside one component. If $H \subseteq C_u$, then $V(H)$ cannot intersect two distinct sets $I_{W_1, t_1}$ and $I_{W_2, t_2}$, because deleting $\{p_u, q_u\}$ (at most $2$ vertices) would disconnect $H$, contradicting $3$-vertex-connectivity of $H$. Nor can $V(H) \subseteq \{p_u, q_u\}$ since $|V(H)| \ge 6 > 2$. Hence $V(H) \subseteq I_{W,t} \cup \{p_u, q_u\}$ for a unique pair $(W, t)$ with $u_t = u$. Since $|I_{W,t} \cup \{p_u, q_u\}| = 6$, $H$ cannot be $Q_3$ ($8$ vertices), and $H \cong K_{3,3}$ holds iff $V(H) = I_{W,t} \cup \{p_u, q_u\}$ and all $9$ edges of $K_{3,3}$ are present in $G_R$—which happens iff the missing edge $e_u = p_u q_u$ belongs to $E(G_R)$, i.e., $u \in R$.

By complete Red/Green symmetry (deleting $E^r$ instead of $E^g$), the identical proof holds for $G_B$. $\square$

**Claim 5.2 (Exact Forced Embedding).**
1. $G_R$ contains a subgraph isomorphic to $A$ if and only if there exists $W \in \mathcal{E}_R$ such that $W \subseteq R$.
2. $G_B$ contains a subgraph isomorphic to $A$ if and only if there exists $W' \in \mathcal{E}_G$ such that $W' \subseteq B$.

In particular, for $R = B = \emptyset$ (initial position), neither $G[E^r]$ nor $G[E^g]$ contains a copy of $A$ (since every $W \in \mathcal{E}_R \cup \mathcal{E}_G$ has $|W| \ge 2$).

*Proof.* We prove (1); (2) is identical by symmetry.
- **($\Leftarrow$)** Suppose $W = \{u_1, \dots, u_r\} \in \mathcal{E}_R$ satisfies $W \subseteq R$. Because $u_1, \dots, u_r$ are pairwise distinct, the pairs $\{p_{u_1}, q_{u_1}\}, \dots, \{p_{u_r}, q_{u_r}\}$ are pairwise disjoint, and every $e_{u_t} \in E(G_R)$ completes $B_{W,t} \cong K_{3,3}$. Thus $Q_W$, the spine $s_{W,0}\text{--}s_{W,4}$, the $4$ legs, the $r$ completed blocks $B_{W,t}$, and the $4 - r$ padding blocks $B_{W,t}^{\text{pad}}$ are pairwise vertex-disjoint (except at their designated attachment vertices) and form an exact copy of $A$ in $G_R$.
- **($\Rightarrow$)** Let $\phi : A \hookrightarrow G_R$ be any injective graph homomorphism. By Claim 5.1(1), $\phi(Q_3) = Q_W$ for a unique $W \in \mathcal{E}_R$. Since $s_{W,0}$ is the unique vertex of $Q_W$ with a neighbor outside $Q_W$ (namely $s_{W,1}$), we must have $\phi(s_0) = s_{W,0}$ and $\phi(s_1) = s_{W,1}$.

  We prove by induction on $t = 1, 2, 3, 4$ that $\phi(s_t) = s_{W,t}$, $\phi(\ell_t) = \ell_{W,t}$, $\phi(a_t)$ is the leg-attachment vertex of $B_{W,t}$ (or $B_{W,t}^{\text{pad}}$), and $u_t \in R$ whenever $t \le |W|$:
  - Assume $\phi(s_{t'}) = s_{W,t'}$ for all $0 \le t' \le t$. In $A$, $\ell_t$ is a neighbor of $s_t$ distinct from $s_{t-1}$, and $a_t$ is a neighbor of $\ell_t$ distinct from $s_t$ belonging to a $K_{3,3}$ subgraph of $A$.
  - In $G_R$, the neighbors of $s_{W,t}$ other than $s_{W,t-1}$ are $\ell_{W,t}$ and (if $t < 4$) $s_{W,t+1}$. Every neighbor of $s_{W,t+1}$ other than $s_{W,t}$ is either $\ell_{W,t+1}$ or $s_{W,t+2}$, neither of which belongs to any $K_{3,3}$ subgraph of $G_R$ by Claim 5.1(2). Therefore $\phi(\ell_t) \neq s_{W,t+1}$, forcing $\phi(\ell_t) = \ell_{W,t}$.
  - The unique neighbor of $\ell_{W,t}$ distinct from $s_{W,t}$ is $v^* \in I_{W,t}$ (namely $b_{W,t,1}$ for odd $t$ or $a_{W,t,1}$ for even $t$) when $t \le |W|$, or $a_{W,t}^{\text{pad}}$ when $t > |W|$. Hence $\phi(a_t) = v^*$.
  - When $t \le |W|$, since $v^* \in I_{W,t}$ belongs to $\phi(B_t) \cong K_{3,3}$, Claim 5.1(2) forces $\phi(B_t) = B_{W,t}$ and hence **$u_t \in R$**.
  - Finally, if $t < 4$, $\phi(s_{t+1})$ must be a neighbor of $s_{W,t}$ distinct from $s_{W,t-1}$ and $\ell_{W,t}$; since $\deg_{G_R}(s_{W,t}) = 3$, this uniquely forces $\phi(s_{t+1}) = s_{W,t+1}$, completing the induction.

  Therefore $u_t \in R$ for every $t \in \{1, \dots, |W|\}$, i.e. $W \subseteq R$. $\square$

### 5.4. Proof of Main Theorem
By Claim 5.2, identifying each uncolored edge $e_u \in U$ with the element $u \in U_{\text{hyp}}$ gives a **move-for-move, state-for-state isomorphism** between `\gachieveramsey`$(G, A, E^r, E^g)$ and the asymmetric Maker–Maker game $(U_{\text{hyp}}, \mathcal{E}_R, \mathcal{E}_G)$: Red completes a red copy of $A$ on move $k$ iff Red completes some $W \in \mathcal{E}_R$ on move $k$, and Green completes a green copy of $A$ on move $k$ iff Green completes some $W' \in \mathcal{E}_G$ on move $k$. Combining Lemma 2.2, Theorem 4.1, and Claim 5.2:
- Player 1 wins standard bipartite max-degree-$3$ `Generalized Geography` on $(N_0, A_0, s_0)$ $\implies$ **Red has a winning strategy** in `\gachieveramsey`$(G, A, E^r, E^g)$;
- Player 2 wins on $(N_0, A_0, s_0)$ $\implies$ **Green has a winning strategy** in `\gachieveramsey`$(G, A, E^r, E^g)$.

Since the reduction runs in polynomial time, produces the single fixed $40$-vertex, $60$-edge, connected, bipartite, $\Delta(A) = 4$ graph $A$ (and a simple bipartite game graph $G$ with $\Delta(G) \le 11$), and lies in $\mathsf{PSPACE}$, this establishes the Main Theorem and settles Slany's Open Problem 3. $\square$

---

## 6. Mechanical Verification (`verify.py`)

Run:
```bash
.venv/bin/python -B -W error -u targets/slany-cs9911004-gachieve-fixed-a/verify.py
```

`verify.py` (pure Python stdlib, zero floating point, internal AST self-audit rejecting `float`, `complex`, `ast.Div`, and negative `ast.Pow`) verifies:
1. **Suite 1 (`A_40`):** $|V(A)| = 40$, $|E(A)| = 60$, simple, connected, explicit $2$-coloring, exact degree multiset `{2: 5, 3: 30, 4: 5}`, $\Delta(A) = 4$, $Q_3$ $3$-vertex-connected and $K_{3,3}$-free, $K_{3,3}$ $3$-vertex-connected.
2. **Suite 2 (All 6 $H_{\text{main}}$ gadgets + $D_G$):** max hypergraph degrees ($\le 5$ in $H_{\text{main}}$, $4$ in $D_G$), exhaustive check of all intact pairings $\Pi(v)$ and $\Pi(v, z)$ for all $5$ non-start gadgets and every vertex $z$, exhaustive minimax proof that every Breaker deviation from regular play (including playing outside $H_{\text{main}}$ in $D_G$) loses in $\le 2$ Maker moves, greedy property (ii) and interiority checks, exact leftover hyperedges, and exhaustive verification of Green's Phase $0/1/2$ strategy on $D_G$ ($2{,}807$ states, 1st & 2nd player + arbitrary Red passes) with zero Green wins of size $\le 2$.
3. **Suite 3 (Global Maker-deviation pairings, Claim 3.5 incl. fixed Case 3):** $1{,}132$ exhaustive global pairing checks across `GalliotFig1` ($486$ checks) and `VisitedM21Target` ($646$ checks, exercising Case 3 on an already-visited $M_{2,1}$ target).
4. **Suite 4 (End-to-end Geography $\to (H_{\text{main}} \sqcup D_G) \to G$ & Subgraph Rigidity):** Preprocessing Lemma 2.2 (including sink $4$-cycles, $\deg^+(s_0)=3$ splitting, double subdivision to girth $\ge 6$) + exact Geography minimax on both an Alice-winning and a Bob-winning instance, full bipartite $\Delta(G) \le 11$ graph construction, Claim 5.1 structural pruning check on $G_R^{\text{full}}$ and $G_G^{\text{full}}$, initial $A$-freeness, explicit injective embeddings $\phi_R : A \hookrightarrow G_R$ (size-$2$ and size-$4$ sets) and $\phi_G : A \hookrightarrow G_G$ (size-$3$ sets), and exact backtracking negative controls proving deleting any single element edge destroys all embeddings of $A$ rooted at $Q_W$.
5. **Suite 5 (End-to-end game-tree minimax on embedded `GAchieve-Ramsey` instances):** Exact minimax solving the actual graph game `GAchieve-Ramsey`$(G, A, E^r, E^g)$ on miniature asymmetric instances (both a Red-win instance and a **Green-win** instance where Green genuinely builds a green copy of $A$ with zero draws), plus exhaustive verification of Theorem 4.1(2)'s disjoint-sum Green strategy on a miniature Breaker-winning $H_{\text{mini}} \sqcup D_G$.
6. **Suite 6 (Self-AST audit):** confirms 0 `float`, 0 `complex`, 0 `ast.Div`, 0 negative `ast.Pow` in `verify.py`.
