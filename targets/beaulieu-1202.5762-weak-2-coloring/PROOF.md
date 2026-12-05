# Complexity of `Weak 2-Coloring` and `Weak k-Coloring` (`arXiv:1202.5762v1` §4 & §7)

## Main Results

We completely settle the computational complexity of the impartial **`Weak 2-coloring`** and **`Weak k-coloring`** games introduced by Gabriel Beaulieu, Kyle Burke, and Eric Duchêne (*"Impartial coloring games"*, `arXiv:1202.5762v1`, Feb 2012; *Theoretical Computer Science* 485 (2013), pp. 49–60, §4 Open Problems lines 487–492 & §7 Conclusions line 688), establishing a sharp dichotomy between general game positions (`Definition 1`) and completely uncolored starting graphs, and between $k = 2$ and $k \ge 3$:

1. **Theorem 1 ($\mathbf{PSPACE}$-Completeness of General `Weak k-Coloring` for All $k \ge 2$).**
   For every fixed integer $k \ge 2$ (and likewise for the variable-$k$ decision problem when $k \ge 2$ is given in unary or in binary as part of the input, with our reduction constructing an instance of any target $k \ge 2$ in time polynomial in $|V| + |E| + k$), deciding whether a valid game position $(G, k, c_0)$ of **`Weak k-coloring`** (`Definition 1` & `Definition 4`) is an $\mathcal{N}$-position (first-player win under normal play) is **$\mathbf{PSPACE}$-complete**, even when $G$ is restricted to **bipartite graphs** whose pre-colored vertices form an independent set.
   *(For $k = 1$, `Weak 1-coloring` coincides move-for-move with `Node-Kayles`, which is already $\mathbf{PSPACE}$-complete by Schaefer 1978; thus `Weak k-coloring` is $\mathbf{PSPACE}$-complete for every $k \ge 1$.)*
   Moreover, computing the Sprague–Grundy nimber $\mathcal{G}_k(G, c_0)$ is in $\mathbf{FPSPACE}$ (even for binary $k$) and is $\mathbf{PSPACE}$-hard.

2. **Theorem 2 (Exact Collapse of Uncolored `Weak k-Coloring` for All $k \ge 3$).**
   For **every** integer $k \ge 3$ and **every** finite simple undirected graph $G = (V, E)$, the completely uncolored starting position $(G, k, \emptyset)$ of **`Weak k-coloring`** has exact Sprague–Grundy nimber
   $$
   \mathcal{G}_k(G, \emptyset) = |V| \bmod 2.
   $$
   In particular, $(G, k, \emptyset)$ is an $\mathcal{N}$-position if and only if $|V|$ is odd, decidable in $O(1)$ time given $|V|$, with an explicit $O(|V| + |E|)$-time winning strategy. This resolves Beaulieu–Burke–Duchêne's second open question (§4 line 490, *"Does the problem become straightforward if there is more than two available colors?"*) with an exact separation: **yes** on completely uncolored starting graphs (every $k \ge 3$ collapses to vertex parity), **no** on general game positions (`Definition 1`, which remain $\mathbf{PSPACE}$-complete for every $k \ge 2$).

3. **Theorem 3 (Structure and Parity Refutation for Uncolored `Weak 2-Coloring`).**
   For **every** finite simple undirected graph $G = (V, E)$, the completely uncolored starting position $(G, 2, \emptyset)$ of **`Weak 2-coloring`** satisfies:
   - **(a) Zero-Unsatisfied Connected Lemma:** For any connected graph $G$ with $|V| \ge 2$ and any valid partial `Weak 2-coloring` $c$ with $\operatorname{dom}(c) \neq \emptyset$ and zero unsatisfied vertices, $\mathcal{G}_2(G, c) = |V \setminus \operatorname{dom}(c)| \bmod 2$.
   - **(b) Connected-Even Theorem:** If $G$ is connected and $|V|$ is even, then $\mathcal{G}_2(G, \emptyset) = 0$ ($\mathcal{P}$-position, with an explicit $O(|V| + |E|)$-time winning strategy).
   - **(c) Universal Binary Nimber Theorem:** For every finite graph $G$ (connected or disconnected), $\mathcal{G}_2(G, \emptyset) \in \{0, 1\}$, in contrast with partially colored positions (which reach $\mathcal{G}_2 = 3$ already on $4$ vertices).
   - **(d) Infinite Non-Parity Tree Family:** Unlike $k \ge 3$, uncolored `Weak 2-coloring` does **not** collapse to vertex parity even on trees: for all integers $a, b \ge 3$ with $a + b$ odd, the double star $S_{a, b}$ (a tree of odd order $n = a + b + 2 \ge 9$) satisfies $\mathcal{G}_2(S_{a, b}, \emptyset) = 0$, and $S_{a, b} \sqcup K_1$ (even order $n + 1 \ge 10$) satisfies $\mathcal{G}_2(S_{a, b} \sqcup K_1, \emptyset) = 1$. Moreover, $n = 9$ ($S_{3, 4}$) is the exact minimum order of any connected non-parity graph (verified exhaustively over all connected graphs with $|V| \le 7$).

*What remains open.* The computational complexity of deciding $\mathcal{G}_2(G, \emptyset) \in \{0, 1\}$ when restricted exclusively to completely uncolored connected graphs of odd order $|V| \ge 9$ remains open (analogous to the uncolored-start restriction for `Proper k-coloring`, `Oriented k-coloring`, and `$d$-Distance k-coloring` in `arXiv:1202.5762v1`).

---

## 1. Exact Primary-Source Definitions (`arXiv:1202.5762v1` §1 & §4)

From Beaulieu–Burke–Duchêne (`arXiv:1202.5762v1`, `ArticleFinal.tex`):

- **Definition 1 (§1 lines 67–69):** An *impartial coloring ruleset* has game states consisting of a graph $G = (V, E)$, a positive integer $k$ (number of colors), and a partial coloring $c : V \to \{1, \dots, k\} \cup \{\bot\}$ (where $\bot$ denotes `uncolored`) adhering to the ruleset's restriction. From state $(G, k, c)$, the legal options are those valid states $(G, k, c')$ obtained by assigning a color $c'(v_0) \in \{1, \dots, k\}$ to a single previously uncolored vertex $v_0 \in V$ ($c(v_0) = \bot$), keeping $c'(v) = c(v)$ for all $v \neq v_0$. Play follows the normal play convention: the first player with no legal move loses ($\mathcal{N}$-position if Player 1 has a winning strategy; $\mathcal{P}$-position otherwise).
- **Definition 4 (§1 line 72, §4 lines 444–450):** Based on weak graph colorings (every non-isolated vertex is adjacent to at least one vertex of another color), **`Weak 2-coloring`** (and **`Weak k-coloring`** for general $k \ge 1$) is the impartial coloring ruleset where two adjacent vertices may be colored with the same color if and only if each vertex is also adjacent to a colored vertex of another color.

Formally, for a partial coloring $c : V \to \{1, \dots, k\} \cup \{\bot\}$, let $\operatorname{dom}(c) := \{v \in V : c(v) \neq \bot\}$. Call a colored vertex $x \in \operatorname{dom}(c)$ **satisfied** (in $c$) if there exists $y \in N_G(x) \cap \operatorname{dom}(c)$ with $c(y) \neq c(x)$, and **unsatisfied** otherwise. A partial coloring $c$ is a **valid position** of `Weak k-coloring` iff:
$$
\forall \{u, v\} \in E(G), \quad \bigl(u, v \in \operatorname{dom}(c) \;\land\; c(u) = c(v)\bigr) \implies \bigl(u \text{ is satisfied in } c \;\land\; v \text{ is satisfied in } c\bigr).
$$

We record two immediate structural facts used throughout:

**Fact 1 (Characterization of Unsatisfied Vertices).**
In any valid position $(G, k, c)$ of `Weak k-coloring`, a colored vertex $x \in \operatorname{dom}(c)$ is **unsatisfied** if and only if $N_G(x) \cap \operatorname{dom}(c) = \emptyset$ (every neighbor of $x$ is uncolored).

*Proof.* If $x$ has a colored neighbor $y \in N_G(x) \cap \operatorname{dom}(c)$: if $c(y) \neq c(x)$, then $x$ is satisfied by definition; if $c(y) = c(x)$, then validity of $c$ on edge $\{x, y\}$ forces $x$ to be satisfied. Conversely, if $N_G(x) \cap \operatorname{dom}(c) = \emptyset$, $x$ has no colored neighbor of another color, hence is unsatisfied. $\square$

**Fact 2 (Exact Legal-Move Criterion).**
Let $(G, k, c)$ be a valid position, let $v \in V \setminus \operatorname{dom}(c)$, and let $a \in \{1, \dots, k\}$. Setting $c'(v) := a$ produces a valid position $c'$ if and only if:
- either $v$ has **no** neighbor $w \in N_G(v) \cap \operatorname{dom}(c)$ with $c(w) = a$,
- or (when at least one such $w$ exists): **(i)** every $w \in N_G(v) \cap \operatorname{dom}(c)$ with $c(w) = a$ is already **satisfied** in $c$, **and (ii)** $v$ has at least one neighbor $z \in N_G(v) \cap \operatorname{dom}(c)$ with $c(z) \neq a$.

In particular, coloring $v$ never causes any previously satisfied vertex to become unsatisfied, and if $v$ has at least one colored neighbor in $c$, then after any legal move $v \leftarrow a$, the vertex $v$ is immediately satisfied in $c'$.

*Proof.* Because adding a color to $v$ can only add opposite-color neighbors to existing vertices, all previously valid monochromatic edges remain valid. The only new monochromatic edges in $c'$ are $\{v, w\}$ with $w \in N_G(v)$ and $c(w) = a$. Since $c'(v) = c(w) = a$, coloring $v$ does not supply an opposite-color neighbor to $w$, so $w$ is satisfied in $c'$ iff $w$ was already satisfied in $c$, and $v$ is satisfied in $c'$ iff $v$ has a neighbor $z \in N_G(v) \cap \operatorname{dom}(c)$ with $c(z) \neq a$. Finally, if $v$ had a colored neighbor $z$ in $c$: either $c(z) \neq a$ (directly satisfying $v$), or $c(z) = a$ (in which case (ii) guarantees another neighbor of color $\neq a$, again satisfying $v$). $\square$

---

## 2. Membership in $\mathbf{PSPACE}$ and $\mathbf{FPSPACE}$ (Including Binary $k$)

**Proposition 1 ($\mathbf{PSPACE}$ and $\mathbf{FPSPACE}$ Upper Bounds).**
Deciding whether a valid position $(G, k, c_0)$ of `Weak k-coloring` is an $\mathcal{N}$-position belongs to $\mathbf{PSPACE}$ for every fixed $k \ge 1$, for unary $k$, and even when $k$ is given in binary. Moreover, computing the exact Sprague–Grundy nimber $\mathcal{G}_k(G, c_0)$ belongs to $\mathbf{FPSPACE}$ (even for binary $k$).

*Proof.* Let $N = |V(G)|$. Each move colors one previously uncolored vertex and colors are never erased, so every play terminates in at most $N$ moves. At any reachable state $(G, k, c)$, let $C_{\text{used}}(c) := \{c(u) : u \in \operatorname{dom}(c)\} \subseteq \{1, \dots, k\}$; note $|C_{\text{used}}(c)| \le N$. All colors in $\{1, \dots, k\} \setminus C_{\text{used}}(c)$ are completely symmetric: any permutation of $\{1, \dots, k\} \setminus C_{\text{used}}(c)$ induces an isomorphism of the remaining game tree from $(G, k, c)$. Thus, for every uncolored vertex $v \in V \setminus \operatorname{dom}(c)$, every unused color $a \in \{1, \dots, k\} \setminus C_{\text{used}}(c)$ yields isomorphic successor states with identical outcome class and identical Sprague–Grundy nimber.

Consequently, when searching the game tree from $(G, k, c)$, it suffices at each uncolored vertex $v$ to branch only over colors in
$$
A(c) := C_{\text{used}}(c) \cup \bigl\{\min\bigl(\{1, \dots, k\} \setminus C_{\text{used}}(c)\bigr)\bigr\}
$$
(omitting the fresh color if $C_{\text{used}}(c) = \{1, \dots, k\}$). At every state, $|A(c)| \le \min(k, N + 1) \le N + 1$, so the reduced branching factor is at most $B := N(N + 1)$. Testing legality of $(v \leftarrow a)$ via Fact 2 takes $O(N + |E(G)|)$ time, and storing a state takes $O(N \log(k + 1))$ bits (or $O(N \log(N + 2))$ bits after normalizing the $\le N$ active colors to $\{1, \dots, N\}$).

1. **Decision ($\mathcal{N}$ vs. $\mathcal{P}$):** Standard alternating depth-first evaluation over depth $\le N$ and branching $\le B$ runs in space $O(N \cdot (N \log(k + 1) + \log B))$, which is polynomial in the input size $|V| + |E| + \log(k + 1)$.
2. **Nimber ($\mathbf{FPSPACE}$):** Since every state has at most $B = N(N + 1)$ non-isomorphic options, induction on remaining uncolored vertices gives $\mathcal{G}_k(G, c) \le B$ at every state. Recursive depth-first evaluation of $\mathcal{G}_k(G, c) = \operatorname{mex}\{\mathcal{G}_k(G, c') : c' \text{ reduced option}\}$ has depth $\le N$ and stores per frame the current state, a move index, and a $(B + 1)$-bit seen-nimber bitvector, totaling $O(N \cdot (B + N \log(k + 1))) = O(N^3 + N^2 \log(k + 1))$ bits—polynomial space even when $k$ is encoded in binary. $\square$

---

## 3. Proof of Theorem 1: $\mathbf{PSPACE}$-Completeness of `Weak k-Coloring` ($k \ge 2$)

We reduce from Thomas J. Schaefer's classic $\mathbf{PSPACE}$-complete positive CNF formula game **$G_{\mathrm{pos}}(\mathrm{POS\text{-}CNF})$** (Schaefer, *"On the Complexity of Some Two-Person Perfect-Information Games"*, *J. Comput. Syst. Sci.* 16(2):185–225, 1978; equivalent to the Maker–Breaker game where Player I moves first as Breaker/Satisfier).

Recall the definition of **$G_{\mathrm{pos}}(\mathrm{POS\text{-}CNF})$**:
- **Instance:** A positive CNF formula $\Phi = C_1 \land C_2 \land \dots \land C_m$ over a finite set of Boolean variables $X = \{x_1, \dots, x_n\}$, where each clause $C_j \subseteq X$ is a disjunction of positive variables (no negations).
- **Play:** Player I and Player II alternate choosing a previously unchosen variable from $X$. Player I sets the variable to `TRUE` (adding it to $T$); Player II sets the variable to `FALSE` (adding it to $F$). Play continues until all $n$ variables are assigned ($T \sqcup F = X$).
- **Outcome:** Player I wins iff $\Phi(T) = \mathrm{TRUE}$, i.e., $C_j \cap T \neq \emptyset$ for every $j \in \{1, \dots, m\}$; otherwise Player II wins.

### Step 3.1: Normalization and Even-Variable Padding

Given an instance $(\Phi, X)$ of $G_{\mathrm{pos}}(\mathrm{POS\text{-}CNF})$:
- If $m = 0$ (empty conjunction, vacuously `TRUE`), Player I wins trivially; output the 1-vertex uncolored graph $(K_1, k, \emptyset)$ (an $\mathcal{N}$-position for all $k \ge 2$).
- If some clause $C_j = \emptyset$ (identically `FALSE`), Player II wins trivially; output the 2-vertex uncolored edge $(K_2, k, \emptyset)$ (a $\mathcal{P}$-position for all $k \ge 2$, as Player 2 colors the second vertex with color $3 - c_1$).
- Otherwise, $m \ge 1$ and every clause $C_j \subseteq X$ is nonempty (after deduplicating repeated literals within each clause), so $n = |X| \ge 1$.
- If $n$ is **odd**, add one dummy variable $x_{n+1}$ appearing in **no** clause of $\Phi$, setting $X' := X \cup \{x_{n+1}\}$ so that $n' := |X'| = n + 1 \ge 2$ is **even**. (If $n$ is already even, set $X' := X$ and $n' := n$.)

**Lemma 1 (Dummy-Variable Parity Padding).**
When $n \ge 1$ is odd and $x_{n+1}$ appears in no clause of $\Phi$, Player I has a winning strategy in $G_{\mathrm{pos}}(\Phi, X)$ if and only if Player I has a winning strategy in $G_{\mathrm{pos}}(\Phi, X')$.

*Proof.*
- **($\Rightarrow$)** Suppose Player I has a winning strategy $\sigma_1$ on $X$. Player I plays on $X'$ while maintaining a simulated play $(T_{\mathrm{sim}}, F_{\mathrm{sim}})$ of $\sigma_1$ on $X$ alongside the real play $(T_{\mathrm{real}}, F_{\mathrm{real}})$ on $X'$. On Move 1, Player I plays $u_1 := \sigma_1(\emptyset) \in X$, giving $T_{\mathrm{sim}} = T_{\mathrm{real}} = \{u_1\}$ and $F_{\mathrm{sim}} = F_{\mathrm{real}} = \emptyset$. Player I preserves at the start of every turn of Player II the invariants:
  1. $T_{\mathrm{sim}} = T_{\mathrm{real}}$ (in particular $x_{n+1} \notin T_{\mathrm{real}}$), and
  2. either ($x_{n+1} \notin T_{\mathrm{real}} \cup F_{\mathrm{real}}$ and $F_{\mathrm{sim}} = F_{\mathrm{real}}$), or ($x_{n+1} \in F_{\mathrm{real}}$ and $F_{\mathrm{sim}} = (F_{\mathrm{real}} \setminus \{x_{n+1}\}) \cup \{z^*\}$ for a unique element $z^* \in X \setminus (T_{\mathrm{real}} \cup F_{\mathrm{real}})$).

  Note that $(T_{\mathrm{real}} \cup F_{\mathrm{real}}) \cap X \subseteq T_{\mathrm{sim}} \cup F_{\mathrm{sim}}$ and $|T_{\mathrm{sim}}| + |F_{\mathrm{sim}}| = |T_{\mathrm{real}}| + |F_{\mathrm{real}}|$ is odd.
  - If $|T_{\mathrm{sim}}| + |F_{\mathrm{sim}}| = n$, the simulated play of $\sigma_1$ on $X$ has already terminated with $\Phi(T_{\mathrm{sim}}) = \mathrm{TRUE}$. Since $T_{\mathrm{real}} = T_{\mathrm{sim}}$, $\Phi(T_{\mathrm{real}}) = \mathrm{TRUE}$ already holds; Player II takes the unique remaining variable in $X'$ ($x_{n+1}$ or $z^*$) on move $n + 1$, and Player I wins.
  - Otherwise $|T_{\mathrm{sim}}| + |F_{\mathrm{sim}}| \le n - 2$, so $|X \setminus (T_{\mathrm{sim}} \cup F_{\mathrm{sim}})| \ge 2$. Let $y \in X' \setminus (T_{\mathrm{real}} \cup F_{\mathrm{real}})$ be Player II's move:
    - If $y \in X$ and $y \neq z^*$, then $y \notin T_{\mathrm{sim}} \cup F_{\mathrm{sim}}$. Feed $y$ to $\sigma_1$ (adding $y$ to $F_{\mathrm{sim}}$ and $F_{\mathrm{real}}$) and let Player I play $u := \sigma_1$'s response $\in X \setminus (T_{\mathrm{sim}} \cup F_{\mathrm{sim}} \cup \{y\})$. Since $z^* \in F_{\mathrm{sim}}$ (when present), $u$ is unplayed in reality. Both invariants hold.
    - If $y = x_{n+1}$ or $y = z^*$, pick any $z_{\mathrm{new}} \in X \setminus (T_{\mathrm{sim}} \cup F_{\mathrm{sim}})$, feed $z_{\mathrm{new}}$ to $\sigma_1$ (adding $z_{\mathrm{new}}$ to $F_{\mathrm{sim}}$), and let Player I play $u := \sigma_1$'s response $\in X \setminus (T_{\mathrm{sim}} \cup F_{\mathrm{sim}} \cup \{z_{\mathrm{new}}\})$ (unplayed in reality). Now $x_{n+1} \in F_{\mathrm{real}}$ and $F_{\mathrm{sim}} = (F_{\mathrm{real}} \setminus \{x_{n+1}\}) \cup \{z_{\mathrm{new}}\}$ with $z_{\mathrm{new}} \in X \setminus (T_{\mathrm{real}} \cup F_{\mathrm{real}})$. Both invariants hold.

- **($\Leftarrow$)** Suppose Player II has a winning strategy $\sigma_2$ on $X$. Player II plays on $X'$ while maintaining a simulated play $(T_{\mathrm{sim}}, F_{\mathrm{sim}})$ of $\sigma_2$ on $X$, preserving at the start of every turn of Player I (while $|T_{\mathrm{sim}}| + |F_{\mathrm{sim}}| \le n - 1$) the invariants:
  1. $F_{\mathrm{sim}} = F_{\mathrm{real}}$, and
  2. either ($x_{n+1} \notin T_{\mathrm{real}} \cup F_{\mathrm{real}}$ and $T_{\mathrm{sim}} = T_{\mathrm{real}}$), or ($x_{n+1} \in T_{\mathrm{real}}$ and $T_{\mathrm{sim}} = (T_{\mathrm{real}} \setminus \{x_{n+1}\}) \cup \{z^*\}$ for a unique element $z^* \in X \setminus (T_{\mathrm{real}} \cup F_{\mathrm{real}})$).

  While $|T_{\mathrm{sim}}| + |F_{\mathrm{sim}}| \le n - 3$ (even, leaving $\ge 3$ variables in $X \setminus (T_{\mathrm{sim}} \cup F_{\mathrm{sim}})$), the exact dual update to above preserves (1)–(2): if Player I plays $y \in X \setminus \{z^*\}$, feed $y$ to $\sigma_2$ and reply with $\sigma_2$'s move in $X$; if Player I plays $x_{n+1}$ or $z^*$, pick any $z_{\mathrm{new}} \in X \setminus (T_{\mathrm{sim}} \cup F_{\mathrm{sim}})$, feed $z_{\mathrm{new}}$ to $\sigma_2$, and reply with $\sigma_2$'s move in $X$.
  Finally, when $|T_{\mathrm{sim}}| + |F_{\mathrm{sim}}| = n - 1$, there is a unique variable $w \in X \setminus (T_{\mathrm{sim}} \cup F_{\mathrm{sim}})$, and the two remaining unplayed variables in $X'$ are $\{w, x_{n+1}\}$ (if $x_{n+1}$ is unplayed) or $\{w, z^*\}$ (if $x_{n+1} \in T_{\mathrm{real}}$). Whichever of the two Player I takes on move $n$, Player II takes the other on move $n + 1$. In all cases, the final real `TRUE` set satisfies $T_{\mathrm{real}} \cap X \subseteq T_{\mathrm{sim}} \cup \{w\}$. Since $T_{\mathrm{sim}} \cup \{w\}$ is a terminal state of $\sigma_2$ on $X$, $\Phi(T_{\mathrm{sim}} \cup \{w\}) = \mathrm{FALSE}$; by monotonicity of the positive formula $\Phi$, $\Phi(T_{\mathrm{real}}) = \mathrm{FALSE}$, so Player II wins. $\square$

### Step 3.2: Construction of $(G(\Phi), k, c_0)$

Henceforth assume $n \ge 2$ is **even**, $m \ge 1$, and every clause $C_j \subseteq X = \{x_1, \dots, x_n\}$ is nonempty. Given any integer $k \ge 2$, construct a finite undirected graph $G(\Phi) = (V, E)$ and partial $k$-coloring $c_0 : V \to \{1, \dots, k\} \cup \{\bot\}$ as follows:

1. **Variable gadgets ($i = 1, \dots, n$):** Create three uncolored vertices $a_i, b_i, d_i$ (the gadget $G_i := \{a_i, b_i, d_i\}$) with edges $\{a_i, b_i\}$ and $\{a_i, d_i\}$. For each color $c \in \{1, 3, 4, \dots, k\}$ (i.e., all $k - 1$ colors other than color $2$), create two private leaf vertices $p_{i, c}$ (adjacent only to $b_i$) and $q_{i, c}$ (adjacent only to $d_i$), pre-colored $c_0(p_{i, c}) := c$ and $c_0(q_{i, c}) := c$.
2. **Clause vertices ($j = 1, \dots, m$):** For each clause $C_j$, create a vertex $c_j$ pre-colored $c_0(c_j) := 1$, adjacent to $b_i$ for every $x_i \in C_j$.
3. **Output gate:** Create one uncolored vertex $w$, adjacent to all clause vertices $c_1, \dots, c_m$. For each color $c \in \{2, 3, \dots, k\}$, create a private leaf vertex $r_{w, c}$ (adjacent only to $w$) pre-colored $c_0(r_{w, c}) := c$.

**Size, Time, Bipartiteness, and Validity:**
- The total number of vertices is $|V| = 3n + 1 + 2(k - 1)n + m + (k - 1) = (2k + 1)n + m + k$, and the number of edges is $|E| = 2kn + \sum_{j=1}^m |C_j| + m + k - 1$, constructed in deterministic polynomial time (for any fixed $k \ge 2$, or $k$ in unary).
- $G(\Phi)$ is **bipartite** with bipartition
  $$
  U_L := \{a_i\}_{i=1}^n \cup \{c_j\}_{j=1}^m \cup \{p_{i, c}, q_{i, c}\}_{i, c} \cup \{r_{w, c}\}_c, \qquad
  U_R := \{b_i, d_i\}_{i=1}^n \cup \{w\},
  $$
  since every edge connects a vertex in $U_L$ to a vertex in $U_R$.
- Every pre-colored vertex belongs to the independent set $U_L$, so no two pre-colored vertices are adjacent. Hence $c_0$ has zero monochromatic edges and is a **valid** partial `Weak k-coloring` position.

### Step 3.3: Exact Gadget Mechanics and Terminal Parity

**Lemma 2 (Local Gadget Dynamics).**
In every position $(G(\Phi), k, c)$ reachable from $(G(\Phi), k, c_0)$:
1. **Forced colors:** While uncolored, $b_i$ and $d_i$ ($1 \le i \le n$) can only ever be colored $2$, and $w$ can only ever be colored $1$.
2. **Variable-gadget classification:** For each $i \in \{1, \dots, n\}$, classify $G_i = \{a_i, b_i, d_i\}$ by its play history:
   - **Untouched:** $a_i, b_i, d_i$ are all uncolored. All moves $a_i \leftarrow c$ ($c \in \{1, \dots, k\}$), $b_i \leftarrow 2$, and $d_i \leftarrow 2$ are legal.
   - **False-dead:** The first move in $G_i$ was $a_i \leftarrow 2$. Then $a_i(2)$ is unsatisfied, permanently blocking both $b_i$ and $d_i$ from taking color $2$; by (1), neither $b_i$ nor $d_i$ can take any other color. Because $N(a_i) = \{b_i, d_i\}$, $a_i(2)$ can never become satisfied, so $G_i$ has **0** further legal moves forever (exactly **$1$** move played in $G_i$ total, and $b_i$ is never colored).
   - **True-open / True-half / True-closed** ($1$, $2$, or $3$ vertices of $G_i$ colored, respectively): The first move in $G_i$ was $b_i \leftarrow 2$, $d_i \leftarrow 2$, or $a_i \leftarrow c$ ($c \neq 2$). Then **every** remaining uncolored vertex of $G_i$ has a legal move unconditionally (independent of all moves outside $G_i$):
     - If $a_i$ was colored $c \neq 2$ first, then $b_i$ and $d_i$ have no color-$2$ neighbor at all (all neighbors of $b_i, d_i$ outside $a_i$ are pre-colored with colors in $\{1, 3, \dots, k\}$), so $b_i \leftarrow 2$ and $d_i \leftarrow 2$ are unconditionally legal in either order.
     - If $b_i \leftarrow 2$ (or symmetrically $d_i \leftarrow 2$) was played first, then $b_i(2)$ is satisfied by $p_{i, 1}(1)$. Now $a_i$ has colored neighbor $b_i(2)$ and no neighbor of color $\neq 2$ (as $d_i$ is uncolored or colored $2$), so by Fact 2, $a_i \leftarrow 2$ is illegal while $a_i \leftarrow c$ is legal for every $c \in \{1, 3, \dots, k\}$ (making $a_i$ satisfied via $b_i(2)$). Meanwhile $d_i$ has no neighbor of color $2$, so $d_i \leftarrow 2$ is unconditionally legal (whether before or after $a_i$ is colored $c \neq 2$).
     Thus, once $G_i$ becomes True-open, all three vertices of $G_i$ are necessarily colored before termination (exactly **$3$** moves played in $G_i$ total, with $b_i$ colored $2$).
3. **Output gate:** While $w$ is uncolored, $w \leftarrow 1$ is legal if and only if for every clause $j \in \{1, \dots, m\}$, at least one $b_i$ with $x_i \in C_j$ has been colored $2$. Moreover, coloring $w \leftarrow 1$ does not affect the legality of any move in any gadget $G_i$.

*Proof.*
(1) For each $c \in \{1, 3, \dots, k\}$, the leaf $p_{i, c}$ has $N(p_{i, c}) = \{b_i\}$, so by Fact 1, $p_{i, c}$ stays unsatisfied while $b_i$ is uncolored, forbidding color $c$ at $b_i$ by Fact 2. The exact same argument applies to $q_{i, c}$ on $d_i$ and to $r_{w, c}$ ($c \in \{2, \dots, k\}$) on $w$.
(2) Verified directly from Fact 2 in each case above; note that $b_i$ is connected to $c_j(1)$, which has color $1 \neq 2$, so whether $c_j(1)$ is satisfied or unsatisfied never affects the legality of $b_i \leftarrow 2$.
(3) While $w$ is uncolored, $w$ has neighbor $r_{w, 2}(2)$ of color $2 \neq 1$, and its color-$1$ neighbors are precisely $c_1(1), \dots, c_m(1)$. By Fact 2, $w \leftarrow 1$ is legal iff every $c_j(1)$ is satisfied. Since $N(c_j) = \{w\} \cup \{b_i : x_i \in C_j\}$ and each $b_i$ can only be colored $2$ (which differs from $1$), $c_j(1)$ is satisfied (while $w$ is uncolored) iff at least one $b_i$ ($x_i \in C_j$) is colored $2$. Finally, $w$ is not adjacent to any vertex of $G_i$, and coloring $w \leftarrow 1$ does not change the satisfaction of any $c_j(1)$ or any color-$2$ neighbor of $b_i$. $\square$

**Lemma 3 (Exact Terminal Move-Count Formula).**
At every terminal position reachable from $(G(\Phi), k, c_0)$, every gadget $G_i$ ($1 \le i \le n$) is either False-dead ($1$ move) or True-closed ($3$ moves). Letting $T := \{x_i \in X : G_i \text{ is True-closed}\}$, the output vertex $w$ is colored ($+1$ move) if and only if $\Phi(T) = \mathrm{TRUE}$. Consequently, the total number of moves played in any completed game is
$$
M = n + 2|T| + \mathbf{1}[\Phi(T) = \mathrm{TRUE}] \equiv \mathbf{1}[\Phi(T) = \mathrm{TRUE}] \pmod{2} \qquad (\text{since } n \text{ is even}).
$$
Therefore, under normal play, Player 1 wins a completed play iff $\Phi(T) = \mathrm{TRUE}$, and Player 2 wins iff $\Phi(T) = \mathrm{FALSE}$.

*Proof.* By Lemma 2(2), no gadget can remain Untouched, True-open, or True-half at a terminal position, so every $G_i$ is False-dead ($1$ move, $b_i$ uncolored) or True-closed ($3$ moves, $b_i$ colored $2$). By Lemma 2(3), $w$ is colored iff every clause $C_j$ contains some $x_i$ with $b_i$ colored $2$, i.e., $C_j \cap T \neq \emptyset$ for all $j$, i.e., $\Phi(T) = \mathrm{TRUE}$. Summing moves gives $M = (n - |T|)\cdot 1 + |T|\cdot 3 + \mathbf{1}[\Phi(T) = \mathrm{TRUE}] = n + 2|T| + \mathbf{1}[\Phi(T) = \mathrm{TRUE}]$, which has the same parity as $\mathbf{1}[\Phi(T) = \mathrm{TRUE}]$ because $n$ is even. Under normal play, Player 1 makes the last move iff $M$ is odd. $\square$

### Step 3.4: Outcome Equivalence

**Theorem 1 Equivalence.**
For even $n \ge 2$, $m \ge 1$ nonempty clauses, and any integer $k \ge 2$:
$$
\text{Player I wins } G_{\mathrm{pos}}(\Phi, X) \iff (G(\Phi), k, c_0) \text{ is an } \mathcal{N}\text{-position in } \mathrm{Weak } k\text{-coloring}.
$$

*Proof.* At any reachable state of $(G(\Phi), k, c_0)$, write
$$
T_{\mathrm{real}} := \{x_i \in X : G_i \text{ is True-open, True-half, or True-closed}\}, \qquad
F_{\mathrm{real}} := \{x_i \in X : G_i \text{ is False-dead}\}.
$$
Note that once a variable enters $T_{\mathrm{real}}$ (resp. $F_{\mathrm{real}}$), it remains in $T_{\mathrm{real}}$ (resp. $F_{\mathrm{real}}$) through termination, and at termination $T = T_{\mathrm{real}}$.

- **($\Rightarrow$) Player I has a winning strategy $\sigma_1$ in $G_{\mathrm{pos}}(\Phi, X)$.**
  Player 1 simulates $\sigma_1$ in $(G(\Phi), k, c_0)$ with simulated assignment $(T_{\mathrm{sim}}, F_{\mathrm{sim}})$. On Move 1, let $x_{i_1} := \sigma_1(\emptyset)$; Player 1 plays $b_{i_1} \leftarrow 2$, turning $G_{i_1}$ True-open and setting $T_{\mathrm{sim}} = T_{\mathrm{real}} = \{x_{i_1}\}$, $F_{\mathrm{sim}} = F_{\mathrm{real}} = \emptyset$. Thereafter, until $\Phi(T_{\mathrm{real}}) = \mathrm{TRUE}$, Player 1 maintains at the start of every turn of Player 2 the invariants:
  1. No gadget $G_i$ is True-half (every gadget is Untouched, False-dead, True-open, or True-closed);
  2. $T_{\mathrm{sim}} \cup F_{\mathrm{sim}} = T_{\mathrm{real}} \cup F_{\mathrm{real}}$ and $T_{\mathrm{sim}} \subseteq T_{\mathrm{real}}$;
  3. $(T_{\mathrm{sim}}, F_{\mathrm{sim}})$ is a valid prefix of $\sigma_1$ with $|T_{\mathrm{sim}}| = |F_{\mathrm{sim}}| + 1$.

  Observe that once $\Phi(T_{\mathrm{real}}) = \mathrm{TRUE}$ holds at any point in the game, monotonicity of $\Phi$ ensures $\Phi(T) = \mathrm{TRUE}$ at termination regardless of all subsequent moves, so by Lemma 3 **any** legal play by Player 1 wins. Otherwise, $\Phi(T_{\mathrm{real}}) = \mathrm{FALSE}$, so on Player 2's turn:
  - *Could Player 2 play $w \leftarrow 1$?* Only if every clause $C_j$ already intersects $T_{\mathrm{real}}$, i.e., $\Phi(T_{\mathrm{real}}) = \mathrm{TRUE}$, already a guaranteed win for Player 1.
  - *Player 2 plays in a True-open gadget $G_r$ (making it True-half):* By Lemma 2(2), the unique remaining uncolored vertex of $G_r$ has an unconditional legal move; Player 1 immediately plays it, turning $G_r$ True-closed. Invariants (1)–(3) are preserved with unchanged sets.
  - *Player 2 plays in an Untouched gadget $G_j$ (making it either False-dead or True-open):* By (2), $x_j \notin T_{\mathrm{sim}} \cup F_{\mathrm{sim}}$. Feed $x_j := \mathrm{FALSE}$ to $\sigma_1$ (adding $x_j$ to $F_{\mathrm{sim}}$). Whether $x_j$ entered $F_{\mathrm{real}}$ or $T_{\mathrm{real}}$, we still have $T_{\mathrm{sim}} \subseteq T_{\mathrm{real}}$ and $T_{\mathrm{sim}} \cup F_{\mathrm{sim}} = T_{\mathrm{real}} \cup F_{\mathrm{real}}$.
    - If $|T_{\mathrm{sim}}| + |F_{\mathrm{sim}}| = n$, the simulated play of $\sigma_1$ is complete, so $\Phi(T_{\mathrm{sim}}) = \mathrm{TRUE}$, and by monotonicity $\Phi(T_{\mathrm{real}}) = \mathrm{TRUE}$ already holds; by Lemma 3, Player 1 now wins with any legal move (and since $M$ is odd while an even number of moves have been played, a legal move exists).
    - Otherwise $|T_{\mathrm{sim}}| + |F_{\mathrm{sim}}| \le n - 2$ (even), so $\sigma_1$ returns an unchosen variable $x_i \in X \setminus (T_{\mathrm{sim}} \cup F_{\mathrm{sim}})$. By (2), $G_i$ is Untouched; Player 1 plays $b_i \leftarrow 2$, turning $G_i$ True-open and adding $x_i$ to both $T_{\mathrm{sim}}$ and $T_{\mathrm{real}}$, preserving (1)–(3).

  Since the game is finite, Player 1 always reaches $\Phi(T_{\mathrm{real}}) = \mathrm{TRUE}$ and wins by Lemma 3.

- **($\Leftarrow$) Player II has a winning strategy $\sigma_2$ in $G_{\mathrm{pos}}(\Phi, X)$.**
  Player 2 simulates $\sigma_2$ with simulated assignment $(T_{\mathrm{sim}}, F_{\mathrm{sim}})$ (initially empty), maintaining at the start of every turn of Player 1 the invariants:
  1. No gadget $G_i$ is True-half;
  2. $T_{\mathrm{sim}} \cup F_{\mathrm{sim}} = T_{\mathrm{real}} \cup F_{\mathrm{real}}$ and $T_{\mathrm{real}} \subseteq T_{\mathrm{sim}}$;
  3. $(T_{\mathrm{sim}}, F_{\mathrm{sim}})$ is a valid prefix of $\sigma_2$ with $|T_{\mathrm{sim}}| = |F_{\mathrm{sim}}|$.

  Initially (Move 0), all invariants hold trivially. On Player 1's turn:
  - *Could Player 1 play $w \leftarrow 1$?* Because $(T_{\mathrm{sim}}, F_{\mathrm{sim}})$ is a valid prefix of Player II's winning strategy $\sigma_2$, we must have $\Phi(T_{\mathrm{sim}}) = \mathrm{FALSE}$ (otherwise even setting all remaining variables `FALSE` would satisfy $\Phi$, contradicting that $\sigma_2$ wins). Since $T_{\mathrm{real}} \subseteq T_{\mathrm{sim}}$ and $\Phi$ is monotone, $\Phi(T_{\mathrm{real}}) = \mathrm{FALSE}$. Thus some clause $C_{j^*}$ has $C_{j^*} \cap T_{\mathrm{real}} = \emptyset$, so no $b_i$ with $x_i \in C_{j^*}$ is colored, hence $w \leftarrow 1$ is illegal by Lemma 2(3).
  - *Player 1 plays in a True-open gadget $G_r$ (making it True-half):* Player 2 immediately plays the unique remaining vertex of $G_r$ (legal by Lemma 2(2)), turning $G_r$ True-closed and preserving (1)–(3).
  - *Player 1 plays in an Untouched gadget $G_i$ (making it either True-open or False-dead):* By (2), $x_i \notin T_{\mathrm{sim}} \cup F_{\mathrm{sim}}$. Feed $x_i := \mathrm{TRUE}$ to $\sigma_2$ (adding $x_i$ to $T_{\mathrm{sim}}$); in either case $T_{\mathrm{real}} \subseteq T_{\mathrm{sim}}$ still holds. Since $|T_{\mathrm{sim}}| + |F_{\mathrm{sim}}|$ was even before Player 1's move and $n$ is even, $\sigma_2$ responds with an unchosen variable $x_j \in X \setminus (T_{\mathrm{sim}} \cup F_{\mathrm{sim}} \cup \{x_i\})$. By (2), $G_j$ is Untouched; Player 2 plays $a_j \leftarrow 2$, turning $G_j$ False-dead and adding $x_j$ to both $F_{\mathrm{sim}}$ and $F_{\mathrm{real}}$, preserving (1)–(3).

  At termination, $T = T_{\mathrm{real}} \subseteq T_{\mathrm{sim}}$ and $\Phi(T_{\mathrm{sim}}) = \mathrm{FALSE}$, so $\Phi(T) = \mathrm{FALSE}$. By Lemma 3, the total number of moves is even and Player 2 wins.

Combining Proposition 1, Lemma 1, and the equivalence above proves Theorem 1 for every fixed $k \ge 2$, unary $k \ge 2$, and binary $k \ge 2$ (since fixed $k = 2$ embeds directly into binary-$k$ inputs). $\blacksquare$

---

## 4. Proof of Theorem 2: Exact Collapse of Uncolored `Weak k-Coloring` ($k \ge 3$)

Let $k \ge 3$ and let $G = (V, E)$ be any finite simple undirected graph (possibly disconnected or having isolated vertices). For any valid partial `Weak k-coloring` $c$ and any uncolored vertex $v \in V \setminus \operatorname{dom}(c)$, define the set of colors of unsatisfied neighbors of $v$:
$$
U_c(v) := \bigl\{ c(u) : u \in N_G(v) \cap \operatorname{dom}(c),\; u \text{ is unsatisfied in } c \bigr\} \subseteq \{1, \dots, k\}.
$$
Consider the **Invariant $\mathcal{J}(c)$**:
$$
\forall v \in V \setminus \operatorname{dom}(c), \qquad |U_c(v)| \le 1.
$$

**Lemma 4 (Invariant-$\mathcal{J}$ Maintenance Strategy for $k \ge 3$).**
Let $k \ge 3$ and let $(G, k, c)$ be any valid position satisfying $\mathcal{J}(c)$ with $|V \setminus \operatorname{dom}(c)| \ge 2$ and even (so after one move by Player A, at least one uncolored vertex remains for Player B). Then for **every** legal move $x \leftarrow c_x$ by Player A leading to $c_1$, Player B has a legal reply $w \leftarrow c_w$ leading to $c_2$ such that $\mathcal{J}(c_2)$ holds.

*Proof.* Let $c_1$ be obtained from $c$ by a legal move $x \leftarrow c_x$ ($x \in V \setminus \operatorname{dom}(c)$, $c_x \in \{1, \dots, k\}$). Since $|V \setminus \operatorname{dom}(c)| \ge 2$, we have $|V \setminus \operatorname{dom}(c_1)| \ge 1$. Coloring $x$ never creates any unsatisfied vertex other than possibly $x$ itself (Fact 2), so for every $v \in V \setminus \operatorname{dom}(c_1)$:
$$
U_{c_1}(v) \subseteq \begin{cases}
U_c(v) \cup \{c_x\} & \text{if } v \in N_G(x) \text{ and } x \text{ is unsatisfied in } c_1,\\
U_c(v) & \text{otherwise.}
\end{cases}
$$
We consider two cases:

- **Case 1 (Repair):** There exists $v^* \in V \setminus \operatorname{dom}(c_1)$ with $|U_{c_1}(v^*)| \ge 2$.
  Since $|U_c(v^*)| \le 1$ by $\mathcal{J}(c)$, this forces $x$ to be unsatisfied in $c_1$, $v^* \in N_G(x)$, and $|U_{c_1}(v^*)| = 2$, say $U_{c_1}(v^*) = \{c_1', c_x\}$ with $c_1' \neq c_x$. Because $k \ge 3$, pick any color $c^* \in \{1, \dots, k\} \setminus \{c_1', c_x\}$.
  - *Legality of $v^* \leftarrow c^*$:* Every neighbor of $v^*$ colored $c^*$ (if any) is already satisfied in $c_1$ (since $c^* \notin U_{c_1}(v^*)$), and $v^*$ has neighbor $x$ of color $c_x \neq c^*$. By Fact 2, $v^* \leftarrow c^*$ is legal.
  - *Restoration of $\mathcal{J}(c_2)$:* In the resulting coloring $c_2$, $v^*$ is satisfied by $x(c_x)$, and $x(c_x)$ becomes satisfied by $v^*(c^*)$. Because no previously satisfied vertex becomes unsatisfied, the set of unsatisfied vertices in $c_2$ is a subset of the set of unsatisfied vertices in $c$. Hence $U_{c_2}(v) \subseteq U_c(v)$ for every $v \in V \setminus \operatorname{dom}(c_2)$, giving $|U_{c_2}(v)| \le |U_c(v)| \le 1$.

- **Case 2 (Safe Advance):** $\mathcal{J}(c_1)$ already holds ($|U_{c_1}(v)| \le 1$ for every $v \in V \setminus \operatorname{dom}(c_1)$).
  - *Subcase 2a:* Some uncolored vertex $w \in V \setminus \operatorname{dom}(c_1)$ has at least one colored neighbor in $c_1$. Let $C_{\mathrm{nb}}(w) := \{c_1(z) : z \in N_G(w) \cap \operatorname{dom}(c_1)\} \neq \emptyset$.
    - If $|C_{\mathrm{nb}}(w)| = 1$, say $C_{\mathrm{nb}}(w) = \{a\}$, pick any $c_w \in \{1, \dots, k\} \setminus \{a\}$ (exists since $k \ge 3$). Then $w$ has no neighbor of color $c_w$, so $w \leftarrow c_w$ is legal by Fact 2, and $w$ is satisfied by its color-$a$ neighbor.
    - If $|C_{\mathrm{nb}}(w)| \ge 2$, pick any $c_w \in \{1, \dots, k\} \setminus U_{c_1}(w)$ (exists since $|U_{c_1}(w)| \le 1 < k$). Then every color-$c_w$ neighbor of $w$ is satisfied in $c_1$, and since $|C_{\mathrm{nb}}(w)| \ge 2$, $w$ has a neighbor of color $\neq c_w$. By Fact 2, $w \leftarrow c_w$ is legal and $w$ is immediately satisfied.
    In both subcases, $w$ is satisfied in $c_2$, so $U_{c_2}(v) \subseteq U_{c_1}(v)$ for every $v \in V \setminus \operatorname{dom}(c_2)$, hence $\mathcal{J}(c_2)$ holds.
  - *Subcase 2b:* No uncolored vertex in $V \setminus \operatorname{dom}(c_1)$ has any colored neighbor in $c_1$. Then $U_{c_1}(v) = \emptyset$ for all $v \in V \setminus \operatorname{dom}(c_1)$. Pick any $w \in V \setminus \operatorname{dom}(c_1)$ and play $w \leftarrow 1$ (legal since $w$ has no colored neighbors). Afterward, $U_{c_2}(v) \subseteq \{1\}$ for every $v \in V \setminus \operatorname{dom}(c_2)$, so $|U_{c_2}(v)| \le 1$ and $\mathcal{J}(c_2)$ holds. $\square$

*Proof of Theorem 2.*
1. **Even $|V|$ ($\mathcal{P}$-position):** At the empty coloring $c_0 = \emptyset$, $U_{c_0}(v) = \emptyset$ for all $v \in V$, so $\mathcal{J}(c_0)$ holds and $|V \setminus \operatorname{dom}(c_0)| = |V|$ is even. Repeatedly applying Lemma 4 gives Player 2 a legal reply after every move of Player 1 (each pair of moves reduces $|V \setminus \operatorname{dom}(c)|$ by $2$, keeping it even until $0$). Hence Player 2 never runs out of moves and wins, so $\mathcal{G}_k(G, \emptyset) = 0 = |V| \bmod 2$.
2. **Odd $|V|$ ($\mathcal{N}$-position and $\mathcal{G}_k = 1$):** Since $|V| \ge 1$ is odd, Player 1 colors any vertex $w_1 \leftarrow 1$ on Move 1, producing $c_1$ with $U_{c_1}(v) \subseteq \{1\}$ (so $\mathcal{J}(c_1)$ holds) and $|V \setminus \operatorname{dom}(c_1)| = |V| - 1$ even. By Lemma 4, Player 1 has a winning strategy (making the last move), so $(G, k, \emptyset)$ is an $\mathcal{N}$-position. Moreover, the disjoint union $G \sqcup K_1$ is a finite graph on $|V| + 1$ (even) vertices, so by part (1), $\mathcal{G}_k(G \sqcup K_1, \emptyset) = 0$. Since moves in $G$ and $K_1$ do not interact and $\mathcal{G}_k(K_1, \emptyset) = \operatorname{mex}\{0\} = 1$, Sprague–Grundy additivity yields
   $$
   0 = \mathcal{G}_k(G \sqcup K_1, \emptyset) = \mathcal{G}_k(G, \emptyset) \oplus \mathcal{G}_k(K_1, \emptyset) = \mathcal{G}_k(G, \emptyset) \oplus 1 \implies \mathcal{G}_k(G, \emptyset) = 1 = |V| \bmod 2.
   $$
   Each step of Lemma 4 inspects $N_G(x)$ and $V$ in linear time $O(|V| + |E|)$. $\blacksquare$

---

## 5. Proof of Theorem 3: Uncolored `Weak 2-Coloring` ($k = 2$)

### Part 3(a): Zero-Unsatisfied Connected Lemma

**Lemma 5 (Zero-Unsatisfied Connected Lemma).**
Let $G = (V, E)$ be a finite connected graph with $|V| \ge 2$, and let $c$ be a valid partial `Weak 2-coloring` of $G$ with $\operatorname{dom}(c) \neq \emptyset$ and **zero** unsatisfied vertices. Let $r := |V \setminus \operatorname{dom}(c)|$. Then $\mathcal{G}_2(G, c) = r \bmod 2$.

*Proof.*
1. **Even $r$ ($\mathcal{G}_2(G, c) = 0$):** Induct on even $r \ge 0$. For $r = 0$, the position is terminal so $\mathcal{G}_2 = 0$. For even $r \ge 2$, suppose Player 1 plays a legal move $x \leftarrow c_x$, leaving $r - 1 \ge 1$ uncolored vertices.
   - *Subcase 1:* $x$ is unsatisfied after $x \leftarrow c_x$ (so $x$ had no colored neighbor in $c$ by Fact 1). Because $G$ is connected and $\operatorname{dom}(c) \neq \emptyset$, any path in $G$ from $x$ to a vertex in $\operatorname{dom}(c)$ starts with an edge $\{x, y\}$ where $y$ must be uncolored. Now $x(c_x)$ is the **unique** unsatisfied vertex in $G$, so $y$ has no unsatisfied neighbor of color $3 - c_x$ and has neighbor $x(c_x)$ of opposite color $c_x$. By Fact 2, Player 2 legally replies $y \leftarrow 3 - c_x$, satisfying both $x$ and $y$, and leaving $r - 2$ (even) uncolored vertices with zero unsatisfied vertices.
   - *Subcase 2:* $x$ is already satisfied after $x \leftarrow c_x$. Then zero unsatisfied vertices exist and $r - 1 \ge 1$ uncolored vertices remain. Because $G$ is connected and $\operatorname{dom}(c) \neq \emptyset$, there exists an edge $\{y, z\} \in E(G)$ with $y$ uncolored and $z$ colored. Since zero unsatisfied vertices exist, $y$ has no unsatisfied neighbor of color $3 - c(z)$ and has neighbor $z$ of opposite color $c(z)$, so Player 2 legally replies $y \leftarrow 3 - c(z)$, keeping zero unsatisfied vertices and leaving $r - 2$ (even) uncolored vertices.
   By the induction hypothesis, Player 2 wins in both subcases, so $\mathcal{G}_2(G, c) = 0$.

2. **Odd $r$ ($\mathcal{G}_2(G, c) = 1$):** We prove by induction on odd $r \ge 1$ that the disjunctive sum $(G, c) + (K_1, \emptyset)$ is a $\mathcal{P}$-position (where $K_1$ has a single isolated uncolored vertex $z_0$).
   - *Base case $r = 1$:* The unique uncolored vertex $y \in V \setminus \operatorname{dom}(c)$ has a colored neighbor $z$ (since $G$ is connected and $\operatorname{dom}(c) \neq \emptyset$), and zero unsatisfied vertices exist, so $y \leftarrow 3 - c(z)$ is legal. Thus $(G, c)$ and $(K_1, \emptyset)$ each have exactly one uncolored vertex and every move is legal on it; total moves $= 2$ (even), so Player 2 wins.
   - *Inductive step ($r \ge 3$ odd):* From $(G, c) + (K_1, \emptyset)$, Player 1 moves:
     - If Player 1 colors $z_0 \in K_1$, we are left with $(G, c)$ ($r$ odd, zero unsatisfied). Since $G$ is connected and $\operatorname{dom}(c) \neq \emptyset$, pick an edge $\{y, z\}$ with $y$ uncolored and $z$ colored; Player 2 legally colors $y \leftarrow 3 - c(z)$, leaving $r - 1$ (even) uncolored vertices and zero unsatisfied vertices, which is a $\mathcal{P}$-position by part (1).
     - If Player 1 colors $x \in V(G)$ and $x$ is already satisfied, then $G$ now has $r - 1$ (even) uncolored vertices and zero unsatisfied vertices; Player 2 colors $z_0 \in K_1$, leaving that $\mathcal{P}$-position by part (1).
     - If Player 1 colors $x \in V(G)$ and $x$ becomes unsatisfied, then as in Subcase 1 above, $x$ has an uncolored neighbor $y \in N_G(x)$; Player 2 legally colors $y \leftarrow 3 - c(x)$, restoring zero unsatisfied vertices in $G$ with $r - 2$ (odd) uncolored vertices, while $K_1$ remains uncolored—a $\mathcal{P}$-position by the induction hypothesis.
   Hence $\mathcal{G}_2((G, c) + (K_1, \emptyset)) = 0$, so $\mathcal{G}_2(G, c) = \mathcal{G}_2(K_1, \emptyset) = 1$. $\square$

### Part 3(b) & 3(c): Connected-Even and Universal Binary Nimber Theorems

*Proof of Theorem 3(b) and 3(c).*
- **3(b) (Connected-Even):** Let $G = (V, E)$ be connected with $|V| \ge 2$ even. On Move 1, Player 1 colors some $x \leftarrow c_1$. Because $G$ is connected and $|V| \ge 2$, $x$ has a neighbor $y \in N_G(x)$. Player 2 replies $y \leftarrow 3 - c_1$, reaching a state with $\operatorname{dom}(c) = \{x, y\} \neq \emptyset$, zero unsatisfied vertices, and $r = |V| - 2$ even. By Lemma 5, Player 2 wins, so $\mathcal{G}_2(G, \emptyset) = 0$.
- **3(c) (Universal Binary Nimber):** By Sprague–Grundy additivity over connected components $G = C_1 \sqcup \dots \sqcup C_t$, since $\{0, 1\}$ is closed under bitwise XOR ($\oplus$), it suffices to show $\mathcal{G}_2(C, \emptyset) \in \{0, 1\}$ for every connected graph $C$:
  - If $|V(C)| = 1$: $\mathcal{G}_2(K_1, \emptyset) = 1 \in \{0, 1\}$.
  - If $|V(C)| \ge 2$ is even: $\mathcal{G}_2(C, \emptyset) = 0 \in \{0, 1\}$ by 3(b).
  - If $|V(C)| \ge 3$ is odd: consider **any** Move 1 option $P = (C, x \leftarrow c_1)$ of $(C, \emptyset)$. Since $C$ is connected and $|V(C)| \ge 3$, $x$ has a neighbor $y \in N_C(x)$, so $Q := (C, \{x \leftarrow c_1, y \leftarrow 3 - c_1\})$ is a legal option of $P$. In $Q$, $\operatorname{dom} = \{x, y\} \neq \emptyset$, zero unsatisfied vertices exist, and $|V(C)| - 2$ is **odd**, so by Lemma 5, $\mathcal{G}_2(Q) = 1$. Hence $1 \in \{\mathcal{G}_2(Q') : Q' \in O(P)\}$, which forces $\mathcal{G}_2(P) = \operatorname{mex}\{\mathcal{G}_2(Q') : Q' \in O(P)\} \neq 1$. Since this holds for **every** option $P \in O(C, \emptyset)$, we have $1 \notin \{\mathcal{G}_2(P) : P \in O(C, \emptyset)\}$, and therefore
    $$
    \mathcal{G}_2(C, \emptyset) = \operatorname{mex}\{\mathcal{G}_2(P) : P \in O(C, \emptyset)\} \in \{0, 1\}. \qquad \square
    $$

### Part 3(d): Infinite Non-Parity Double-Star Family $S_{a, b}$

For integers $a, b \ge 3$ with $a + b$ odd, let $S_{a, b}$ be the double star on $n = a + b + 2$ (odd) vertices consisting of two adjacent hubs $h_0, h_1$, a set $L_0$ of $a$ private leaves adjacent only to $h_0$, and a set $L_1$ of $b$ private leaves adjacent only to $h_1$.

*Proof of Theorem 3(d).* We give an explicit Player 2 winning strategy on $(S_{a, b}, 2, \emptyset)$:
- **Case 1:** Player 1's Move 1 colors a hub; by symmetry of $(h_0, h_1)$ and colors $\{1, 2\}$, assume $h_0 \leftarrow 1$.
  - *Move 2 (Player 2):* Color one leaf $\ell_1 \in L_1$ with color $2$ (legal since $h_1$ is uncolored). Now $h_0(1)$ and $\ell_1(2)$ are both unsatisfied (Fact 1), so $h_1$ has no legal move on Move 3 (Fact 2), while $L_1$ still has $b - 1 \ge 2$ uncolored leaves.
  - *Move 3 (Player 1):* Player 1 cannot color $h_1$, so Player 1 colors either a leaf in $L_0$ or an uncolored leaf $\ell_2 \in L_1$.
    - If Player 1 colors $\ell_2 \in L_1$ with color $1$, then $h_1$ is already permanently trapped between private leaves $\ell_1(2)$ and $\ell_2(1)$ (which can never be satisfied since $N(\ell_1) = N(\ell_2) = \{h_1\}$).
    - Otherwise, at least $b - 2 \ge 1$ uncolored leaves remain in $L_1$. On *Move 4 (Player 2)*, Player 2 colors an uncolored leaf $\ell^* \in L_1$ with color $1$ (legal since its unique neighbor $h_1$ is uncolored), permanently trapping $h_1$ between $\ell_1(2)$ and $\ell^*(1)$.
  - Once $h_1$ is permanently trapped (by Move 3 or Move 4), every remaining uncolored vertex is either a leaf in $L_0$ (whose only neighbor is $h_0(1)$, so color $2$ is always legal) or a leaf in $L_1$ (whose only neighbor is uncolored $h_1$, so both colors $1, 2$ are always legal). Thus no vertex other than $h_1$ can ever be trapped, and every play terminates after exactly $n - 1 = a + b + 1$ moves. Since $a + b$ is odd, $a + b + 1 \ge 8$ is **even** (so in the first subcase, Player 2 also has $\ge 5$ legal moves available on Move 4), and Player 2 makes the last move and wins.
- **Case 2:** Player 1's Move 1 colors a leaf; by symmetry, assume $\ell_1 \in L_1$ is colored $1$ (using $a \ge 3$ symmetrically if $\ell_1 \in L_0$).
  - *Move 2 (Player 2):* Color the opposite hub $h_0 \leftarrow 2$ (legal since $h_0$ has no colored neighbors). The resulting position is identical to the position after Move 2 of Case 1 up to swapping colors $1 \leftrightarrow 2$, with $b - 1 \ge 2$ uncolored leaves remaining in $L_1$. By the exact same Move 3–4 argument (with colors swapped), Player 2 permanently traps $h_1$ and wins after $a + b + 1$ (even) moves.

Therefore $\mathcal{G}_2(S_{a, b}, \emptyset) = 0$. By Sprague–Grundy additivity, the even-order disconnected graph $S_{a, b} \sqcup K_1$ satisfies $\mathcal{G}_2(S_{a, b} \sqcup K_1, \emptyset) = 0 \oplus 1 = 1$. Finally, exhaustive exact computation over all connected graphs with $|V| \le 7$ (verified in `verify.py`) confirms $\mathcal{G}_2(G, \emptyset) = |V| \bmod 2$ for every connected graph on at most $7$ vertices, while Theorem 3(b) gives $\mathcal{G}_2(G, \emptyset) = 0$ for every connected graph on $8$ vertices; hence $n = 9$ ($S_{3, 4}$) is the exact minimum order of a connected non-parity graph in uncolored `Weak 2-coloring`. $\blacksquare$
