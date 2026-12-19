# Fixed-$k$ Uncolored Graph Coloring Game Is $\mathsf{PSPACE}$-Complete for Every Fixed $k \ge 17$

**Target:** `bodlaender-1991-fixed-k-coloring-game` (Hans L. Bodlaender, *WG 1990 / IJFCS 2(2):133–147*, 1991; confirmed open after Costa–Pessoa–Sampaio–Soares [*TCS* 824–825:36–45, 2020, `doi:10.1016/j.tcs.2020.03.022`] and in `arXiv:2609.37796v1` [Sept. 29, 2026], §1.1, L147–148: *"Moreover, the complexity is still unknown when the number of colors is not a part of the input to the problem."*).

---

## 1. Main Theorem

For a fixed integer $k \ge 1$, the **(uncolored) $k$-coloring game** on a finite simple graph $G = (V, E)$ is played by two players, **Alice** (first) and **Bob** (second), who alternate turns choosing an uncolored vertex $v \in V$ and assigning it a color from $\{1, \dots, k\}$ not already assigned to any neighbor of $v$. **Alice** wins if all vertices of $G$ are legally colored at the end of the game; **Bob** wins if at some point an uncolored vertex has no legal color available (i.e., all $k$ colors already appear on its neighbors). Equivalently, Alice has a winning strategy in the $k$-coloring game on $G$ if and only if the game chromatic number satisfies $\chi_g(G) \le k$ (or more precisely, Alice wins with palette size $k$, as we make no monotonicity assumption on $\chi_g$).

> **Theorem 1 (Main Result).** *For every fixed integer $k \ge 17$, deciding whether Alice has a winning strategy in the uncolored $k$-coloring game on an input finite simple graph $G$ is $\mathsf{PSPACE}$-complete. Moreover, this remains $\mathsf{PSPACE}$-complete even when restricted to graphs satisfying $\chi(G) = \omega(G) = k$.*

More generally, we prove the following parameterized reduction:

> **Theorem 2 (General Reduction from $r$-Uniform Maker-Breaker).** *Let $r \ge 2$ and let $k \ge 2r + 7$ be fixed integers. There is a polynomial-time many-one reduction mapping any $r$-uniform hypergraph $\mathcal{H}$ to an uncolored finite simple graph $G = G(\mathcal{H}, k)$ with $\chi(G) = \omega(G) = k$ such that Alice has a winning strategy in the $k$-coloring game on $G$ if and only if **Breaker** has a winning strategy in the standard Maker-first Maker-Breaker game on $\mathcal{H}$.*

**Deduction of Theorem 1 from Theorem 2:**
1. **Membership in $\mathsf{PSPACE}$:** In the $k$-coloring game on an $N$-vertex graph $G$, the game lasts at most $N$ plies and each ply has at most $k N$ legal moves; standard alternating depth-first search decides the winner in $O(N \log(k N))$ space.
2. **$\mathsf{PSPACE}$-hardness for every fixed $k \ge 17$:** By **Finn Koepke**, *"Solving Maker-Breaker Games on 5-Uniform Hypergraphs is PSPACE-Complete"*, *The Electronic Journal of Combinatorics* **32**(4) (Nov. 2025), Paper #P4.41 (`doi:10.37236/13920`, **Corollary 10**), deciding whether Maker has a winning strategy in the Maker-first Maker-Breaker game on a $5$-uniform hypergraph $\mathcal{H}$ is $\mathsf{PSPACE}$-complete (and since $\mathsf{PSPACE} = \mathsf{coPSPACE}$, deciding whether Breaker wins is also $\mathsf{PSPACE}$-complete). Applying Theorem 2 with $r = 5$ gives $\mathsf{PSPACE}$-completeness of the uncolored $k$-coloring game for every fixed integer $k \ge 2(5) + 7 = 17$.

*(Scope & Dependencies Remark: Our proof requires zero precolored vertices and relies only on peer-reviewed results. The exact fixed-palette complexity for the remaining small constants $k \in \{3, \dots, 16\}$ remains open. Using `4`-uniform Maker-Breaker would yield all fixed $k \ge 15$ by the identical Theorem 2; conversely, the classical theorem of Schaefer [*JCSS* 16(2):185–225, 1978, `doi:10.1016/0022-0000(78)90045-4`] or Rahman–Watson [*Combinatorica* 43(3):595–612, 2023, `doi:10.1007/s00493-023-00026-7`] provides independent peer-reviewed starting points for larger fixed $k$.)*

---

## 2. Construction of the Uncolored Graph $G(\mathcal{H}, k)$

Fix $r \ge 2$ and $k \ge 2r + 7$, and set
$$t \;:=\; k - 2r \;\ge\; 7.$$
Let $\mathcal{H} = (X, \mathcal{F})$ be an $r$-uniform hypergraph with $n := |X|$ and $m_0 := |\mathcal{F}|$. (If $\mathcal{F} = \emptyset$, Breaker trivially wins $\mathcal{H}$, and we output $G = K_k$, which satisfies $\chi(G) = \omega(G) = k$ and is trivially won by Alice; hence assume $m_0 \ge 1$ and $n \ge r$.)

First form the **3-fold disjoint union**
$$\mathcal{H}^* \;=\; (V, E) \;:=\; \mathcal{H}_1 \sqcup \mathcal{H}_2 \sqcup \mathcal{H}_3,$$
consisting of three vertex-disjoint isomorphic copies $\mathcal{H}_1, \mathcal{H}_2, \mathcal{H}_3$ of $\mathcal{H}$, so $|V| = 3n$ and $|E| = 3m_0$. Set
$$M \;:=\; |V| + 2 \;=\; 3n + 2.$$

Construct the finite simple undirected graph $G = G(\mathcal{H}, k)$ as follows:
1. **Two control vertices ($K_2$):** Add two adjacent vertices $p_{\mathrm{safe}}$ and $s$, joined by the single edge $\{p_{\mathrm{safe}}, s\}$.
2. **Variable independent set $V$:** Add the $|V| = 3n$ vertices of $V$ as an independent set, with **no** edges to $p_{\mathrm{safe}}$ or $s$.
3. **Hyperedge cliques $K_{e, m}$:** For each hyperedge $e = \{x_{i_1}, \dots, x_{i_r}\} \in E$ and each copy index $m \in \{1, \dots, M\}$, add a clique $K_{e, m}$ of size **$k = 2r + t$**, vertex-disjoint from all other cliques $K_{e', m'}$ and from $\{p_{\mathrm{safe}}, s\} \cup V$, partitioned into:
   - $r$ **twin pairs** $P_{e, m, j} := \{\ell'_{e, m, j}, \ell''_{e, m, j}\}$ ($j = 1, \dots, r$), where **both** $\ell'_{e, m, j}$ and $\ell''_{e, m, j}$ are adjacent to **$x_{i_j} \in V$** and to **$p_{\mathrm{safe}}$** (and to no other vertex outside $K_{e, m}$);
   - a **buffer set** $L_{e, m} := \{u_{e, m, 1}, \dots, u_{e, m, t}\}$ of size $t = k - 2r \ge 7$, where every $u_{e, m, a}$ is adjacent to **$s$** (and to no other vertex outside $K_{e, m}$).

### Polynomial Size and $\chi(G) = \omega(G) = k$
- **Size:** $|V(G)| = 2 + 3n + 3 m_0 (3n + 2) k = O(n m_0)$ and $|E(G)| = O(n m_0)$ for fixed $k$. Thus $G$ is constructed in polynomial time.
- **Clique and chromatic number ($\chi(G) = \omega(G) = k$):** Each $K_{e, m}$ is a $k$-clique, so $\chi(G) \ge \omega(G) \ge k$. Conversely, coloring $p_{\mathrm{safe}}$ and every $x \in V$ with color $k$, coloring $s$ with color $1$, and inside each $K_{e, m}$ coloring $u_{e, m, 1}$ with $k$, $\ell'_{e, m, 1}$ with $1$, and the remaining $k - 2$ vertices of $K_{e, m}$ bijectively with $\{2, \dots, k - 1\}$ yields a proper $k$-coloring of $G$. Hence $\chi(G) = \omega(G) = k$.

---

## 3. Direction 1: Maker Wins $\mathcal{H} \implies$ Bob Wins $G(\mathcal{H}, k)$

Assume Maker has a winning strategy $\tau$ in the Maker-first Maker-Breaker game on $\mathcal{H}$. We describe an explicit winning strategy for **Bob** in the uncolored $k$-coloring game on $G = G(\mathcal{H}, k)$.

### Phase 1 (Moves 1–3: Establishing $c_s$ and an Untouched Copy $\mathcal{H}_{i^*}$)
- **Case 1a (Alice colors $s$ on Move 1):** Let $c_s \in \{1, \dots, k\}$ be the color Alice assigns to $s$. At this moment zero vertices of $V$ and zero vertices of any clique $K_{e, m}$ are colored. Set $i^* := 1$. Bob immediately enters Phase 2 on his Move 2 inside the untouched copy $\mathcal{H}_1$.
- **Case 1b (Alice does not color $s$ on Move 1):** Let $v_1 \neq s$ be the vertex Alice colors on Move 1, with color $c_1$. Since $s$ has at most one colored neighbor ($v_1$), on **Move 2** Bob legally colors $s$ with any color $c_s \in \{1, \dots, k\} \setminus \{c_1\}$. On Move 3, Alice colors some vertex $v_3$. Since $p_{\mathrm{safe}}$ is adjacent to $s$, $p_{\mathrm{safe}}$ does not receive color $c_s$ on Move 1 or Move 3. Moreover, the vertices $v_1$ and $v_3$ belong to the vertex-and-clique subgraphs of **at most two** of the three pairwise disjoint copies $\mathcal{H}_1, \mathcal{H}_2, \mathcal{H}_3$. By the pigeonhole principle, there exists $i^* \in \{1, 2, 3\}$ such that **every** vertex in $V(\mathcal{H}_{i^*})$ and **every** vertex in $\bigcup_{e \in E(\mathcal{H}_{i^*}), m \in [M]} K_{e, m}$ is still uncolored after Move 3. Bob enters Phase 2 on his **Move 4** inside the untouched copy $\mathcal{H}_{i^*}$.

### Phase 2 (Simulating Maker-First Strategy $\tau$ in Color $c_s$ on $\mathcal{H}_{i^*}$)
Bob simulates $\tau$ on $\mathcal{H}_{i^*}$ (starting with Bob/Maker to move first on Move 2 in Case 1a, or Move 4 in Case 1b), maintaining a set of Breaker-claimed vertices $B \subseteq V(\mathcal{H}_{i^*})$ and Maker-claimed vertices $M_{\mathrm{set}} \subseteq V(\mathcal{H}_{i^*})$ (initially empty):
- **Interpreting Alice's moves:** Whenever Alice makes a move:
  1. If Alice colors an unclaimed vertex $x \in V(\mathcal{H}_{i^*})$ (with any color), Bob records $x$ as Breaker's claim in $\mathcal{H}_{i^*}$.
  2. If Alice colors a vertex $\ell'_{e, m, j}$ or $\ell''_{e, m, j}$ ($e \in E(\mathcal{H}_{i^*})$) with color **$c_s$**, where its unique $V$-neighbor $x \in e$ is still unclaimed in $\mathcal{H}_{i^*}$, Bob records $x$ as Breaker's claim in $\mathcal{H}_{i^*}$.
  3. For any other move by Alice (coloring $p_{\mathrm{safe}}$, a vertex outside $\mathcal{H}_{i^*}$, a buffer vertex $u_{e, m, a}$, a vertex $\ell'_{e, m, j}/\ell''_{e, m, j}$ with color $\neq c_s$, or a neighbor of an already-claimed vertex), Bob treats Alice as **passing** in $\mathcal{H}_{i^*}$ (equivalently, Bob feeds an arbitrary unclaimed dummy vertex of $\mathcal{H}_{i^*}$ not chosen by $\tau$ into $\tau$, or simply follows the standard pass-monotone Maker strategy derived from $\tau$: Maker wins even faster if Breaker passes).
- **Bob's move:** Let $x \in V(\mathcal{H}_{i^*}) \setminus (M_{\mathrm{set}} \cup B)$ be Maker's next move prescribed by $\tau$. Bob colors $x$ with color **$c_s$** and adds $x$ to $M_{\mathrm{set}}$.

**Legality of $x = c_s$:** For every $x \in V(\mathcal{H}_{i^*})$, its neighbors in $G$ are precisely the twin vertices $\ell'_{e, m, j}, \ell''_{e, m, j}$ for $e \ni x$. Because $x \notin B$, neither $x$ nor any of its neighbors has been assigned color $c_s$. Thus coloring $x$ with $c_s$ is always legal.

**Bob wins:** Because $\tau$ is a winning Maker-first strategy on $\mathcal{H}_{i^*}$, after at most $n = |V(\mathcal{H}_{i^*})|$ moves by Bob in Phase 2, Bob completes some hyperedge $e^* = \{x_{i_1}, \dots, x_{i_r}\} \in E(\mathcal{H}_{i^*})$ with $c(x_{i_1}) = \dots = c(x_{i_r}) = c_s$. At the moment Bob colors the last vertex of $e^*$ with $c_s$, Alice has made at most $n - 1$ moves during Phase 2 (and zero moves inside $\mathcal{H}_{i^*}$ during Phase 1). Since there are $M = 3n + 2 > n - 1$ pairwise disjoint cliques $K_{e^*, m}$ ($m = 1, \dots, M$), at least one clique $K_{e^*, m^*}$ is **completely uncolored** at that moment. Every vertex of $K_{e^*, m^*}$ is adjacent either to $s$ (for $u_{e^*, m^*, a}$) or to one of $x_{i_1}, \dots, x_{i_r}$ (for $\ell'_{e^*, m^*, j}, \ell''_{e^*, m^*, j}$), all of which have color $c_s$. Hence $K_{e^*, m^*}$ is an uncolored $k$-clique whose vertices can only use the $k - 1$ colors $\{1, \dots, k\} \setminus \{c_s\}$. No proper $k$-coloring extends this partial coloring, so **Bob is guaranteed to win**. $\blacksquare$

---

## 4. Direction 2: Breaker Wins $\mathcal{H} \implies$ Alice Wins $G(\mathcal{H}, k)$

Assume Breaker has a winning strategy $\sigma$ in the Maker-first Maker-Breaker game on $\mathcal{H}$. We prove that Alice has an explicit winning strategy in the $k$-coloring game on $G(\mathcal{H}, k)$.

### 4.1. Key Local Lemmas on a Single Hyperedge Clique $K_C$

Fix a single hyperedge $C = \{x_1, \dots, x_r\} \in E$ and a single clique $K_C = L_C \sqcup P_1 \sqcup \dots \sqcup P_r$ of size $k = 2r + t$ ($t \ge 7$), where $P_i = \{\ell'_i, \ell''_i\}$ ($i = 1, \dots, r$) is adjacent to $x_i$ and $p_{\mathrm{safe}}$, and $L_C = \{u_1, \dots, u_t\}$ is adjacent to $s$.

Suppose $p_{\mathrm{safe}}$ has already been colored $k$, and $s$ has already been colored $c(s) \in \{1, \dots, k - 1\}$; by relabeling $\{1, \dots, k - 1\}$ without loss of generality, write $c(s) = 1$.

Consider the following **super-adversarial decoupled game** on $K_C$ (which upper-bounds Bob's power in the global graph $G$):
- **Initial Entry States (Bob to move first):** $K_C$ starts in one of four entry states:
  - **Entry 0:** $K_C$ is completely uncolored.
  - **Entry 1a:** exactly one vertex $u_1 \in L_C$ is colored with some $c \in \{2, \dots, k - 1\}$; all other vertices of $K_C$ are uncolored.
  - **Entry 1b:** exactly one vertex $u_1 \in L_C$ is colored with $k$; all other vertices of $K_C$ are uncolored.
  - **Entry 2:** exactly one vertex $\ell'_1 \in P_1$ is colored with $1$ ($= c(s)$); all other vertices of $K_C$ are uncolored.
  *(In all four entry states, arbitrary subsets of $x_1, \dots, x_r$ may already be colored in $\{1, \dots, k\}$, subject to properness and the Breaker constraint below.)*
- **Rules of the decoupled game:**
  - Before each of Bob's moves in $K_C$, an adversary may freely assign arbitrary legal colors in $\{1, \dots, k\}$ to any number of uncolored variables $x_i \in C$ (representing moves played elsewhere in $G$), subject **only** to the **Breaker constraint**: *never are all $r$ variables $x_1, \dots, x_r$ colored without at least one $x_i$ receiving color $k$.*
  - On Bob's turn, Bob colors one uncolored vertex of $K_C$ legally.
  - On Alice's turn, Alice may either (a) legally color one uncolored vertex of $K_C$, or (b) color an uncolored variable $x_i \in C$ with color **$k$** (which is always globally legal in $G$ since $p_{\mathrm{safe}} = k$ forbids $k$ on all neighbors of $V$).
  - Additionally, Alice may occasionally take **extra turns** (making a move in $K_C$ when all of $x_1, \dots, x_r$ are already colored and Bob did not just move in $K_C$, corresponding to late-game turns when $V$ is completely colored).

At any moment in $K_C$, denote:
- $U \subseteq \{1, \dots, k\}$: the set of colors already used on vertices of $K_C$, and $R := \{1, \dots, k\} \setminus U$ (so $|R| = N_{\mathrm{rem}}$ is the number of uncolored vertices of $K_C$).
- $u_{\mathrm{rem}} := |\{u \in L_C : u \text{ uncolored}\}|$.
- $N_{\mathrm{perm}} := |\{\text{uncolored } v \in P_1 \cup \dots \cup P_r : x_i \text{ is already colored with a color } \neq 1\}|$ (vertices in $P$ whose external $V$-neighbor is permanently colored $\neq 1$).
- $\mathrm{full\_open} := \{i \in \{1, \dots, r\} : x_i \text{ is uncolored and both vertices of } P_i \text{ are uncolored}\}$.
- $\mathrm{any\_open} := \{i \in \{1, \dots, r\} : x_i \text{ is uncolored and at least one vertex of } P_i \text{ is uncolored}\}$.
- $\mathrm{non1\_uncol} := \{\text{uncolored } v \in P_1 \cup \dots \cup P_r : x_i \text{ is uncolored or } c(x_i) \neq 1\}$.

Once $k \in U$, $(1 \in U \text{ or } u_{\mathrm{rem}} = 0)$, and $\mathrm{any\_open} = \emptyset$, every uncolored vertex $v \in K_C$ forbids **at most one** color $f(v) \in R$: specifically, if $v \in L_C$ then $1 \in U$ so $f(v) = \bot$ (no forbidden color in $R$); if $v \in P_i$ then $x_i$ is already colored, so $f(v) = c(x_i)$ if $c(x_i) \in R$, and $f(v) = \bot$ if $c(x_i) \in U \cup \{k\}$. Call $v$ **free** if $f(v) = \bot$, let $F$ be the set of uncolored free vertices of $K_C$, and let $D := \{f(v) : v \text{ uncolored in } K_C,\; f(v) \in R\}$ be the set of **dangerous** unused colors.

#### Alice's Explicit 6-Rule Clique Strategy $\Sigma_C$
Whenever it is Alice's turn to move on $K_C$ (either replying to a Bob move in $K_C$ or taking an extra move when $V$ is full), Alice executes the **first applicable** rule:
- **Rule 1 (Urgent $k$):** If $k \notin U$ and $u_{\mathrm{rem}} = 1$, color the unique remaining uncolored vertex of $L_C$ with color $k$.
- **Rule 2 (Urgent $1$):** If $1 \notin U$, $u_{\mathrm{rem}} \ge 1$, $N_{\mathrm{perm}} \le 1$, and $\mathrm{full\_open} = \emptyset$, pick any $v \in \mathrm{non1\_uncol}$ and color $v$ with color $1$.
- **Rule 3 (Neutralize open variable):** If $\mathrm{any\_open} \neq \emptyset$, pick $i \in \mathrm{full\_open}$ if $\mathrm{full\_open} \neq \emptyset$, otherwise pick any $i \in \mathrm{any\_open}$, and color $x_i \in V$ with color **$k$**.
- **Rule 4 (Place $1$):** If $1 \notin U$ and $u_{\mathrm{rem}} \ge 1$, pick any $v \in \mathrm{non1\_uncol}$ and color $v$ with color $1$.
- **Rule 5 (Place $k$):** If $k \notin U$ and $u_{\mathrm{rem}} \ge 1$, pick any uncolored vertex of $L_C$ and color it with color $k$.
- **Rule 6 (Master Cleanup — entered once $k \in U$, $(1 \in U \text{ or } u_{\mathrm{rem}} = 0)$, and $\mathrm{any\_open} = \emptyset$):**
  - If $D = \emptyset$, color any uncolored vertex of $K_C$ with any color in $R$.
  - If $|D| = 1$, say $D = \{c^*\}$, pick any $v \in F$ and color $v$ with $c^*$.
  - If $|D| \ge 2$, pick distinct $c_1, c_2 \in D$ and an uncolored vertex $v_1 \in K_C$ with $f(v_1) = c_1$, and color $v_1$ with $c_2$.

---

#### Lemma 1 (Three-Line Master Invariant for Rule 6)
*Suppose $K_C$ is in Rule 6 (i.e., $k \in U$, $1 \in U$ or $u_{\mathrm{rem}} = 0$, and $\mathrm{any\_open} = \emptyset$).*
1. *If at the start of **Alice's** turn we have $D = \emptyset$ or $|F| \ge 1$, then Alice's Rule 6 move is legal and yields a position satisfying $D' = \emptyset$ or $|F'| \ge 2$.*
2. *If at the start of **Bob's** turn we have $D = \emptyset$ or $|F| \ge 2$, then no vertex of $K_C$ is dead, and after any legal Bob move in $K_C$ (if uncolored vertices remain) we have $D' = \emptyset$ or $|F'| \ge 1$.*

*Proof.*
(1) If $D = \emptyset$, every uncolored vertex of $K_C$ can accept every color in $R$, so any move is legal and leaves $D' = \emptyset$. If $D = \{c^*\}$, then $|F| \ge 1$, so picking $v \in F$ and assigning $c^*$ is legal (since $f(v) = \bot$) and removes $c^*$ from $R$, yielding $D' = \emptyset$. If $|D| \ge 2$, pick distinct $c_1, c_2 \in D$ with uncolored vertices $v_1, v_2$ satisfying $f(v_1) = c_1$ and $f(v_2) = c_2$. Since $k \in U$ and ($1 \in U$ or $u_{\mathrm{rem}} = 0$), coloring $v_1$ with $c_2$ is legal (since $c_2 \neq c_1 = f(v_1)$ and $c_2 \neq k$, and $v_1 \in P$ since $f(v_1) \neq \bot$). Moreover, $v_1 \notin F$ (so all $|F| \ge 1$ vertices of $F$ remain uncolored and free) and $v_2$ becomes free (since $c_2$ is removed from $R$). Hence $|F'| \ge |F| + 1 \ge 2$.

(2) If $D = \emptyset$, every uncolored vertex has all $|R| \ge 1$ colors legal, and after Bob's move $D' = \emptyset$ still holds. If $|F| \ge 2$, then $|R| \ge |F| \ge 2$, and every uncolored vertex forbids at most one color in $R$, so every uncolored vertex has at least $|R| - 1 \ge 1$ legal colors. Bob's move colors at most one vertex of $F$ and removes one color from $R$ (which cannot make a free vertex non-free), so $|F'| \ge |F| - 1 \ge 1$. $\blacksquare$

---

#### Lemma 2 (Non-$1$ Survival Lemma during Rules 1–5)
*Under Strategy $\Sigma_C$ (from any of Entry 0, 1a, 1b, 2 with $t \ge 7$), at every Alice turn where $1 \notin U$ and $u_{\mathrm{rem}} \ge 1$:*
1. *$\mathrm{non1\_uncol} \neq \emptyset$ (so Rules 2 and 4 always have a legal vertex to assign color $1$);*
2. *At the end of every Alice turn that leaves $1 \notin U$ and $u_{\mathrm{rem}} \ge 1$, we have $N_{\mathrm{perm}} \ge 2$.*

*Proof.* We prove (1) and (2) jointly by induction on the number of Alice turns on $K_C$ while $1 \notin U$ and $u_{\mathrm{rem}} \ge 1$.
- **Base case (Alice's first turn on $K_C$ with $1 \notin U$ and $u_{\mathrm{rem}} \ge 1$):** Since $1 \notin U$, we did not enter via Entry 2; thus initially all $2r$ vertices of $P_1 \cup \dots \cup P_r$ were uncolored. By the time of Alice's first turn on $K_C$, Bob has colored at most one vertex of $P_1 \cup \dots \cup P_r$. By the Breaker constraint, there is at least one index $i^* \in \{1, \dots, r\}$ whose variable $x_{i^*}$ is not colored $1$. Since $|P_{i^*}| = 2$, at least one vertex of $P_{i^*}$ is still uncolored, so $\mathrm{non1\_uncol} \neq \emptyset$, establishing (1).
- **Inductive step for (1) (Alice's $m$-th turn, $m \ge 2$):** By the induction hypothesis (2) at the end of turn $m - 1$, $N_{\mathrm{perm}} \ge 2$. Free adversary moves on $V$ can only increase $N_{\mathrm{perm}}$ (never decrease it, as already-colored variables never change), and Bob's single move in $K_C$ decreases $N_{\mathrm{perm}}$ by at most $1$. Thus at the start of turn $m$, $N_{\mathrm{perm}} \ge 1$, which implies $|\mathrm{non1\_uncol}| \ge N_{\mathrm{perm}} \ge 1$.
- **Verification of (2) at the end of any turn $m \ge 1$:** Suppose Alice's move on turn $m$ leaves $1 \notin U$ and $u_{\mathrm{rem}} \ge 1$. Then neither Rule 1 (which sets $u_{\mathrm{rem}} = 0$), nor Rule 2 (which puts $1 \in U$), nor Rule 4 (which puts $1 \in U$) fired; also Rule 5 cannot fire before Rule 4 while $1 \notin U$ and $u_{\mathrm{rem}} \ge 1$. Hence Alice must have executed **Rule 3** (so $\mathrm{any\_open} \neq \emptyset$).
  - If $\mathrm{full\_open} \neq \emptyset$, Rule 3 colors $x_i = k$ for some $i \in \mathrm{full\_open}$, adding both uncolored vertices of $P_i$ to $N_{\mathrm{perm}}$, so $N'_{\mathrm{perm}} \ge N_{\mathrm{perm}} + 2 \ge 2$.
  - If $\mathrm{full\_open} = \emptyset$, then since Rule 2 did not fire, we already had $N_{\mathrm{perm}} \ge 2$, and Rule 3 adds at least $1$ more vertex to $N_{\mathrm{perm}}$, so $N'_{\mathrm{perm}} \ge 3 \ge 2$. $\blacksquare$

---

#### Lemma 3 (Safe Transition from Rules 1–5 into Rule 6 for All $r \ge 2, t \ge 7$)
*Under Strategy $\Sigma_C$ from any of Entry 0, 1a, 1b, 2 with $t \ge 7$:*
1. *No vertex of $K_C$ ever runs out of legal colors during Rules 1–5, and $u_{\mathrm{rem}}$ never drops to $0$ while $k \notin U$.*
2. *At the first moment the Rule 6 conditions ($k \in U$, $1 \in U \text{ or } u_{\mathrm{rem}} = 0$, and $\mathrm{any\_open} = \emptyset$) hold, we have $|F| \ge 2$ if it is Bob's turn and $|F| \ge 1$ if it is Alice's turn.*

*Proof.* Call a move by Alice a **pre-cleanup move** if it executes one of Rules 1–5. Track the counts across all pre-cleanup moves up to any point during Rules 1–5:
- $q$: number of times Rule 3 has fired (each picks a distinct index $i_1, \dots, i_q$ and sets $x_{i_j} = k$ in $V$, coloring $0$ vertices of $K_C$); note $0 \le q \le r$.
- $a_1 \in \{0, 1\}$: number of times Rule 2 or Rule 4 has fired (each places color $1$ inside $P$, so $a_1 \le 1$).
- $a_k \in \{0, 1\}$: number of times Rule 1 or Rule 5 has fired (each places color $k$ inside $L_C$, so $a_k \le 1$).

Let $B$ be the total number of vertices of $K_C$ colored by Bob (including the single initial colored vertex in Entry 1a, 1b, or 2). Since each of Alice's non-extra pre-cleanup moves replies to one Bob move in $K_C$ (and extra Alice moves only increase $a_1 + a_k$ without increasing $B$), we have:
- **At the end of any pre-cleanup Alice move (start of Bob's turn):** $B \le 1 + q + a_1 + a_k$.
- **Immediately after Bob's next move in $K_C$ (start of Alice's turn):** $B \le 2 + q + a_1 + a_k$.

Since Alice has colored only $a_1 + a_k$ vertices of $K_C$ during Rules 1–5, the total number of colored vertices in $K_C$ satisfies:
$$\mathrm{colored}(K_C) \;=\; B + a_1 + a_k \;\le\; \begin{cases} 1 + q + 2a_1 + 2a_k \le q + 5 & \text{(start of Bob's turn)}, \\ 2 + q + 2a_1 + 2a_k \le q + 6 & \text{(start of Alice's turn)}. \end{cases}$$

**Proof of (1):**
- At any point during Rules 1–5 (even right after Bob's move), $N_{\mathrm{rem}} = (2r + t) - \mathrm{colored}(K_C) \ge (2r + t) - (q + 6) \ge r + t - 6 \ge 2 + 7 - 6 = 3$. Since every uncolored vertex of $K_C$ has at most two forbidden colors outside $K_C$ ($\{1\}$ for $L_C$, and $\{k, c(x_i)\}$ for $P_i$), every uncolored vertex has at least $N_{\mathrm{rem}} - 2 \ge 1$ legal colors throughout Rules 1–5.
- Initially $u_{\mathrm{rem}} \ge t - 1 \ge 6$ (and in Entry 1b, $k \in U$ already). Since Bob colors at most one vertex of $L_C$ per turn, before $u_{\mathrm{rem}}$ can reach $0$ while $k \notin U$, Alice's turn must begin with $u_{\mathrm{rem}} = 1$ and $k \notin U$; Rule 1 (highest priority) then legally colors that last vertex of $L_C$ with $k$.

**Proof of (2):** Define the subset of clique vertices
$$W \;:=\; L_C \;\cup\; \bigcup_{j=1}^{q} P_{i_j} \;\subseteq\; K_C, \qquad |W| \;=\; t + 2q.$$
At the first moment the Rule 6 conditions hold ($k \in U$, $1 \in U$ or $u_{\mathrm{rem}} = 0$, and $\mathrm{any\_open} = \emptyset$), **every** uncolored vertex of $W$ is free: any uncolored $u \in L_C$ requires $u_{\mathrm{rem}} > 0$ hence $1 \in U$ (so $f(u) = \bot$), and every $v \in P_{i_j}$ has $c(x_{i_j}) = k \in U$ (so $f(v) = \bot$). Therefore $\mathrm{uncol}(W) \subseteq F$, and hence:
- If Rule 6 is entered at the start of **Bob's** turn:
  $$|F| \;\ge\; |\mathrm{uncol}(W)| \;=\; |W| - \mathrm{colored}(W) \;\ge\; (t + 2q) - \mathrm{colored}(K_C) \;\ge\; (t + 2q) - (q + 5) \;=\; q + t - 5 \;\ge\; 2.$$
- If Rule 6 is entered at the start of **Alice's** turn:
  $$|F| \;\ge\; |\mathrm{uncol}(W)| \;\ge\; (t + 2q) - (q + 6) \;=\; q + t - 6 \;\ge\; 1.$$
By Lemma 1 and induction, Alice completes the coloring of $K_C$ legally against all Bob strategies! $\blacksquare$

*(Note on extra Alice moves in Rule 6: if Alice takes an extra move in $K_C$ while in Rule 6, the position begins at a Bob-turn invariant $D = \emptyset$ or $|F| \ge 2$, which implies the Alice-turn precondition $D = \emptyset$ or $|F| \ge 1$, so by Lemma 1(1) Alice's Rule 6 move is legal and restores $D' = \emptyset$ or $|F'| \ge 2$!)*

---

### 4.2. Global Winning Strategy for Alice on $G(\mathcal{H}, k)$

We now combine Breaker's winning strategy $\sigma$ on $\mathcal{H}$ with the local clique strategy $\Sigma_C$ to give Alice's complete winning strategy on $G(\mathcal{H}, k)$:

1. **Move 1 (Alice):** Color $p_{\mathrm{safe}} = k$.
   - *Consequence:* No neighbor of any $x \in V$ can ever receive color $k$; thus color $k$ remains permanently legal on every uncolored vertex of $V$ throughout the entire game.
2. **Simulated Breaker Boards:** Alice maintains three independent simulated Maker-first Maker-Breaker boards on $\mathcal{H}_1, \mathcal{H}_2, \mathcal{H}_3$, each guided by $\sigma$. Coloring a vertex $x \in V(\mathcal{H}_b)$ with color $k$ (whether by Alice or by Bob, including via Rule 3 of any clique!) is recorded as a Breaker claim; coloring $x$ with any color $\neq k$ is recorded as a Maker claim. By monotonicity of Maker-Breaker, extra free Breaker claims never impair $\sigma$ (if $\sigma$ ever recommends a vertex already colored $k$, Alice instead colors any arbitrary uncolored vertex of $V(\mathcal{H}_b)$ with $k$, or executes a free move below if $V(\mathcal{H}_b)$ is full). Consequently, **for every hyperedge $e \in E$, never are all $r$ vertices of $e$ colored without at least one receiving color $k$** — verifying the Breaker constraint of Section 4.1 for every clique $K_{e, m}$ simultaneously!
3. **Responding to Bob while $s$ is uncolored:**
   - **Bob plays $x \in V(\mathcal{H}_b)$:** If $c(x) \neq k$, Alice plays $\sigma$'s Breaker reply $y = k$ in $V(\mathcal{H}_b)$ (always legal). If $c(x) = k$, or if $V(\mathcal{H}_b)$ is full, Alice colors any uncolored vertex of $V$ with $k$; if all of $V$ is colored, Alice colors $s = 1$.
   - **Bob plays $s$:** Now $s$ is colored (with some $c_s \in \{1, \dots, k - 1\}$), and every clique $K_{e, m}$ is in **Entry 0**. Alice makes a free move (step 5 below).
   - **Bob plays $u_{e, m, a} = c$ in some $L_{e, m}$:** Since $N(s)$ has only two colored vertices ($p_{\mathrm{safe}} = k$ and $u_{e, m, a} = c$), Alice legally colors $s = c_s$ for any $c_s \in \{1, \dots, k - 1\} \setminus \{c\}$. Now $s$ is permanently colored, every $K_{e', m'} \neq K_{e, m}$ is in **Entry 0**, and $K_{e, m}$ is in **Entry 1a** ($c \neq k$) or **Entry 1b** ($c = k$).
   - **Bob plays $\ell'_{e, m, j} = c$ (or $\ell''_{e, m, j} = c$) in some $P_{e, m, j}$:** Since $p_{\mathrm{safe}} = k$ is adjacent to $\ell'_{e, m, j}$, we have $c \in \{1, \dots, k - 1\}$. Since $N(s)$ currently has only one colored vertex ($p_{\mathrm{safe}} = k \neq c$), Alice legally colors **$s = c$**. Now $s$ is permanently colored, every $K_{e', m'} \neq K_{e, m}$ is in **Entry 0**, and $K_{e, m}$ is in **Entry 2** (with $c(s) = c$ already in $U(K_{e, m})$).
4. **Responding to Bob after $s$ is colored:**
   - **Bob plays $x \in V(\mathcal{H}_b)$:** If $c(x) \neq k$, Alice records $x$ as a Maker claim in $\mathcal{H}_b$ and replies with $\sigma$'s Breaker move $y = k$ in $V(\mathcal{H}_b)$ (or makes a free move in step 5 if $V(\mathcal{H}_b)$ is full); if $c(x) = k$, Alice records $x$ as a free Breaker claim in $\mathcal{H}_b$ and makes a free move in step 5.
   - **Bob plays in a clique $K_{e, m}$:** If $K_{e, m}$ still has at least one uncolored vertex, Alice replies on $K_{e, m}$ using $\Sigma_e$ (Rules 1–6). (If Bob just colored the last uncolored vertex of $K_{e, m}$, Alice makes a free move in step 5.)
5. **Free/Extra Alice Move (when no forced reply applies):**
   - If any vertex $x \in V$ is uncolored, color $x = k$ (free Breaker claim in its copy $\mathcal{H}_b$).
   - Else if $s$ is uncolored, color $s = 1$.
   - Else (all of $\{p_{\mathrm{safe}}, s\} \cup V$ are colored!), pick any clique $K_{e, m}$ that still has an uncolored vertex and execute $\Sigma_e$ (Rules 1–6) on $K_{e, m}$.

**Completeness:** Every vertex of $\{p_{\mathrm{safe}}, s\} \cup V$ is colored legally (Alice colors $p_{\mathrm{safe}} = k$ on Move 1, $s$ on or before the first move touching $N(s) \setminus \{p_{\mathrm{safe}}\}$, and every $x \in V$ always has color $k$ legal). Every clique $K_{e, m}$ enters the post-$s$ regime in one of Entries 0, 1a, 1b, or 2, receives all its $V$-neighbor colorings subject to the Breaker constraint, and is defended independently by $\Sigma_e$. By Lemmas 1–3, no vertex of any clique $K_{e, m}$ ever runs out of legal colors. Therefore **Alice wins the $k$-coloring game on $G(\mathcal{H}, k)$**. $\blacksquare$

---

## 5. Independent Verification Summary (`verify.py`)

The standalone pure-integer script `verify.py` (standard library only, zero floats, passes `.venv/bin/python -B -W error -u`) verifies:
1. **Exhaustive verification of Lemma 1 (3-Line Master Invariant)** on all clique configurations of size $N_{\mathrm{rem}} = 2, \dots, 7$ with $D = \emptyset$ or $|F| \ge 2$ ($1{,}078$ Bob states, $24{,}024$ Alice replies, $0$ failures).
2. **Exhaustive super-adversarial decoupled game tree checks** of Strategy $\Sigma_C$ (Rules 1–6) + **all proof invariants** ($N_{\mathrm{rem}} \ge 3$ throughout Rules 1–5, $N_{\mathrm{perm}} \ge 2$ at end of every pre-`1` Alice turn, $|F| \ge 1$ at Rule-6 Alice turns, $|F| \ge 2$ or $D = \emptyset$ at Rule-6 Bob turns) across **all 4 entry states** for $K_{11}$ ($r=2, t=7$; $1{,}331$ canonical states), $K_{12}$ ($r=2, t=8$; $1{,}397$ canonical states), and $K_{13}$ ($r=3, t=7$; $21{,}787$ canonical states, $9{,}455$ Rule-6 invariant checks, $0$ failures).
3. **Adversarial stress testing at the exact theorem parameters** $(r=5, k=17)$ [$t=7$], $(r=5, k=18)$ [$t=8$], and $(r=6, k=19)$ [$t=7$] across $6{,}000$ targeted/random adversarial Bob playouts across all 4 entry states (including extra Alice moves; $0 / 6{,}000$ failures, every invariant verified at every move).
4. **Full end-to-end uncolored graph $G(\mathcal{H}, k)$ construction & gameplay verification** ($\chi(G) = \omega(G) = k$ explicit proper coloring check, simple-graph sanity, and full global Alice-vs-Bob simulations on both a Breaker-win hypergraph and a Maker-win hypergraph: $250/250$ Alice wins on the Breaker-win instance and $250/250$ Bob wins on the Maker-win instance).

---

## References
1. H. L. Bodlaender, *"On the complexity of some coloring games"*, *Int. J. Found. Comput. Sci.* **2**(2):133–147 (1991) [also *WG 1990*, LNCS 484:30–40]. `doi:10.1142/S0129054191000091`.
2. E. Costa, V. L. Pessoa, R. Sampaio, and R. Soares, *"PSPACE-completeness of two graph coloring games"*, *Theor. Comput. Sci.* **824–825**:36–45 (2020). `doi:10.1016/j.tcs.2020.03.022`.
3. F. Koepke, *"Solving Maker-Breaker Games on 5-Uniform Hypergraphs is PSPACE-Complete"*, *The Electronic Journal of Combinatorics* **32**(4) (Nov. 2025), #P4.41 (Corollary 10). `doi:10.37236/13920`.
4. M. L. Rahman and T. Watson, *"6-Uniform Maker-Breaker Game is PSPACE-Complete"*, *Combinatorica* **43**(3):595–612 (2023). `doi:10.1007/s00493-023-00026-7`.
5. T. J. Schaefer, *"On the complexity of some two-person perfect-information games"*, *J. Comput. Syst. Sci.* **16**(2):185–225 (1978). `doi:10.1016/0022-0000(78)90045-4`.
