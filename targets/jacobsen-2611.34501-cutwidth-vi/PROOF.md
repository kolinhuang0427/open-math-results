# Proof: $\mathrm{Cutwidth}$ is Fixed-Parameter Tractable Parameterized by Vertex Integrity

## Main Theorem

**Theorem.** Let $G = (V, E)$ be an undirected graph on $n$ vertices with vertex integrity $k = \mathrm{vi}(G)$. Then the cutwidth $\mathbf{cw}(G)$ (and an optimal vertex ordering $\pi \in \Pi_G$) can be computed in time $2^{2^{O(k^2)}} n^{O(1)}$, i.e., $\mathrm{Cutwidth}$ parameterized by vertex integrity is in $\mathrm{FPT}$.

---

## Proof Overview

The barrier to turning the $\mathrm{XP}$ dynamic program of Jacobsen et al. (`arXiv:2611.34501v1`, Section 4) into an $\mathrm{FPT}$ algorithm is that components of $G - S$ can both split their $\le k$ vertices across the $s+1$ intervals ("epochs") induced by a separator ordering $\pi_S$, and *interleave* their vertices inside a single epoch to lower peak cuts.

We resolve both issues via an exact structural reduction to an Integer Linear Program (ILP) with $2^{O(k^2)}$ variables:
1. After finding a separator $S$ ($|S| = s \le k$, every component of $G - S$ of size $\le k - s$) and guessing $\pi_S$ ($s! \le k!$ choices), we classify components into $O_k(1)$ isomorphism types $T \in \mathcal{T}$ and enumerate all $O_k(1)$ possible *schedules* $\sigma$ specifying the relative order of $V(T)$ and the epoch of each vertex.
2. Fixing the component counts $x_{T, \sigma}$ fixes the cut sequence of every component inside every epoch $i \in \{0, \dots, s\}$ as a weighted chain, and the optimal layout problem within epoch $i$ becomes **Chain-Precedence Minimax Interleaving**.
3. We prove a **Johnson Block Decomposition & Interleaving Minimax Theorem** (in the spirit of Monma–Sidney 1979): each weighted chain decomposes canonically by repeatedly merging $\kappa$-inversions into irreducible blocks that are executed atomically in a single fixed global Johnson preorder $\kappa$.
4. Because all copies of the same canonical block type sit contiguously in this fixed global order, the peak cut inside every epoch $i$ is given by $2^{O(k^2)}$ linear constraints in $(x_{T,\sigma}, y_{T,\sigma}, c)$, where $y_{T,\sigma} \in \{0,1\}$ indicates $x_{T,\sigma} \ge 1$. Solving the ILP via Lenstra–Kannan yields $\mathrm{FPT}$ time.

---

## 1. The Chain Interleaving Minimax Theorem

### 1.1 Blocks, Composition, and Interleaving

A **block** is a pair $B = (u, d) \in \mathbb{Z}_{\ge 0}^2$ with rise $u \ge 0$, drop $d \ge 0$, and net change $\Delta(B) := u - d$.
Given a sequence of blocks $\mathcal{S} = (B_1, \dots, B_m)$ starting from initial height $H_0 \in \mathbb{Z}$, the intermediate baselines are $H_j = H_{j-1} + \Delta(B_j)$ ($1 \le j \le m$), and the **peak** of $\mathcal{S}$ from $H_0$ is
$$\mathrm{Peak}_{H_0}(\mathcal{S}) := \max\big(\{H_0\} \cup \{H_{j-1} + u_j : 1 \le j \le m\} \cup \{H_j : 1 \le j \le m\}\big) = H_0 + u(\mathcal{S}),$$
where for $m \ge 1$, since $u_1 \ge 0$ and $d_j \ge 0 \implies H_j \le H_{j-1} + u_j$, we have $u(\mathcal{S}) = \max_{1 \le j \le m} \big(\sum_{r=1}^{j-1} \Delta(B_r) + u_j\big) \ge 0$. For $m = 0$, $u(\emptyset) = 0$.

For two blocks $A = (u_A, d_A)$ and $B = (u_B, d_B)$, define their **composite block**
$$A \circ B := \big(\max(u_A,\; u_A - d_A + u_B),\; \max(d_B,\; d_A - u_B + d_B)\big).$$

**Lemma 1 (Composition Law).**
1. $A \circ B \in \mathbb{Z}_{\ge 0}^2$ with $\Delta(A \circ B) = \Delta(A) + \Delta(B)$, and $\circ$ is associative.
2. In any block sequence, replacing an adjacent pair $(A, B)$ by $A \circ B$ preserves $\mathrm{Peak}_{H_0}(\cdot)$ and the final height $H_m$ for every $H_0$.

*Proof.* $u_{AB} \ge u_A \ge 0$ and $d_{AB} \ge d_B \ge 0$. Also $u_{AB} - d_{AB} = u_{AB} - \max(d_B, d_A - u_B + d_B) = (u_A - d_A + u_B - d_B) + \max(u_A - (u_A - d_A + u_B), 0) - \max(0, d_A - u_B) = \Delta(A) + \Delta(B)$.
Associativity holds because for any sequence $\mathcal{S} = (B_1, \dots, B_m)$, $\mathcal{S}$ reduces to the single block $(u(\mathcal{S}), u(\mathcal{S}) - \sum_j \Delta(B_j))$, and starting at baseline $H_{j-1}$ before $(A, B)$, the heights $H_{j-1} + u_A$ and $H_{j-1} + \Delta(A) + u_B$ have maximum $H_{j-1} + u_{AB}$ (while the intermediate baseline $H_{j-1} + u_A - d_A \le H_{j-1} + u_A$). $\square$

### 1.2 The Johnson Preorder $\kappa$

For any block $B = (u, d)$, define its **Johnson key**
$$\kappa(u, d) := \begin{cases} (0,\; u) & \text{if } u < d \quad (\Delta < 0), \\ (1,\; 0) & \text{if } u = d \quad (\Delta = 0), \\ (2,\; -d) & \text{if } u > d \quad (\Delta > 0), \end{cases}$$
ordered lexicographically ($\preceq$ / $\prec$).

**Lemma 2 (Pairwise Exchange).** For any two blocks $A = (u_A, d_A)$ and $B = (u_B, d_B)$:
1. $u(A \circ B) = u_A + u_B - \min(u_B, d_A)$.
2. If $\kappa(A) \le \kappa(B)$, then $\mathrm{Peak}_{H_0}(A \circ B) \le \mathrm{Peak}_{H_0}(B \circ A)$ for all $H_0$ (with equality if $\kappa(A) = \kappa(B)$).

*Proof.* (1) $u_A + u_B - \min(u_B, d_A) = u_A + \max(0, u_B - d_A) = \max(u_A, u_A - d_A + u_B) = u(A \circ B)$.
(2) By (1), $u(A \circ B) \le u(B \circ A) \iff \min(u_A, d_B) \le \min(u_B, d_A)$. Checking all cases of $\kappa(A) \le \kappa(B)$:
- Group 0 vs Group 0 ($u_A < d_A$, $u_B < d_B$, $u_A \le u_B$): $\min(u_A, d_B) \le u_A \le \min(u_B, d_A)$.
- Group 0 vs Group 1 or 2 ($u_A < d_A$, $d_B \le u_B$): $\min(u_A, d_B) \le u_A < d_A$ and $\min(u_A, d_B) \le d_B \le u_B$, so $\min(u_A, d_B) \le \min(u_B, d_A)$.
- Group 1 vs Group 1 ($u_A = d_A$, $u_B = d_B$): $\min(u_A, d_B) = \min(u_A, u_B) = \min(u_B, d_A)$ (equality).
- Group 1 vs Group 2 ($u_A = d_A$, $d_B < u_B$): $\min(u_A, d_B) \le d_B < u_B$ and $\min(u_A, d_B) \le u_A = d_A$, so $\min(u_A, d_B) \le \min(u_B, d_A)$.
- Group 2 vs Group 2 ($d_A < u_A$, $d_B < u_B$, $d_A \ge d_B$): $\min(u_A, d_B) \le d_B \le \min(u_B, d_A)$. $\square$

**Lemma 3 (Intermediate Value Property).** Whenever $\kappa(A) > \kappa(B)$, we have
$$\kappa(B) \le \kappa(A \circ B) \le \kappa(A).$$

*Proof.* Let $A = (u_A, d_A)$, $B = (u_B, d_B)$, and $A \circ B = (u_{AB}, d_{AB})$. Since $\kappa(A) > \kappa(B)$, there are four cases:
- **Case 1 ($B$ in Group 0, $A$ in Group 0, $u_B < u_A < d_A$):** Since $u_B < d_A$, $u_{AB} = \max(u_A, u_A - d_A + u_B) = u_A$. Also $\Delta(A \circ B) = \Delta(A) + \Delta(B) < 0$, so $A \circ B$ is in Group 0 with $\kappa(A \circ B) = (0, u_A) = \kappa(A) > \kappa(B)$.
- **Case 2 ($B$ in Group 0, $A$ in Group 1 or 2, $u_B < d_B$ and $u_A \ge d_A$):**
  - If $u_{AB} < d_{AB}$ (Group 0), then $u_{AB} \ge u_A - d_A + u_B \ge u_B$, so $\kappa(B) = (0, u_B) \le (0, u_{AB}) = \kappa(A \circ B) < (1,0) \le \kappa(A)$.
  - If $u_{AB} = d_{AB}$ (Group 1), then $\kappa(B) < (1,0) = \kappa(A \circ B) \le \kappa(A)$.
  - If $u_{AB} > d_{AB}$ (Group 2), then $\Delta(A) = \Delta(A\circ B) - \Delta(B) > 0$, so $A$ is in Group 2, and $d_{AB} = \max(d_B, d_A + (d_B - u_B)) > d_A$ (since $d_B > u_B$), giving $\kappa(B) < (2, -d_{AB}) = \kappa(A \circ B) < (2, -d_A) = \kappa(A)$.
- **Case 3 ($B$ in Group 1, $A$ in Group 2, $u_B = d_B$ and $u_A > d_A$):** Here $\Delta(A \circ B) = \Delta(A) > 0$ (Group 2) and $d_{AB} = \max(d_B, d_A) \ge d_A$, so $\kappa(B) = (1, 0) < (2, -d_{AB}) = \kappa(A \circ B) \le (2, -d_A) = \kappa(A)$.
- **Case 4 ($B$ in Group 2, $A$ in Group 2, $d_B > d_A$):** Since $u_B > d_B > d_A$, we have $d_A - u_B < 0$, so $d_{AB} = \max(d_B, d_A - u_B + d_B) = d_B$. Since $\Delta(A \circ B) > 0$, $\kappa(A \circ B) = (2, -d_B) = \kappa(B) < \kappa(A)$. $\square$

### 1.3 Optimal Interleaving of Chain Collections

Let $\mathcal{C} = (P_1, \dots, P_m)$ be a collection of chains, where each chain $P_a = (B_{a, 1}, \dots, B_{a, r_a})$ is a sequence of blocks with precedence constraints $B_{a,1} \prec \dots \prec B_{a, r_a}$. An **interleaving** of $\mathcal{C}$ is a permutation $\Pi$ of all blocks in $\bigsqcup_{a=1}^m P_a$ respecting each chain's internal order. Let $\mathrm{OPT}_{H_0}(\mathcal{C}) := \min_{\Pi} \mathrm{Peak}_{H_0}(\Pi)$.

Given a chain $P_a$, a pair of consecutive blocks $(A, B) = (B_{a, j}, B_{a, j+1})$ is a **$\kappa$-inversion** if $\kappa(A) > \kappa(B)$. Replacing $(A, B)$ by $A \circ B$ yields a reduced collection $\mathcal{C}_{A \circ B}$ with one fewer block.

**Theorem 4 (Chain Interleaving Minimax Theorem).** Let $\mathcal{C}$ be any finite collection of block chains with total number of blocks $N = \sum_{a=1}^m |P_a|$ and initial height $H_0$.
1. For *every* $\kappa$-inversion $(A, B)$ in any chain of $\mathcal{C}$, $\mathrm{OPT}_{H_0}(\mathcal{C}_{A \circ B}) = \mathrm{OPT}_{H_0}(\mathcal{C})$.
2. Consequently, exhaustively merging $\kappa$-inversions in each chain (in any order) yields $\kappa$-nondecreasing chains $\mathcal{C}^*$, and placing all blocks of $\mathcal{C}^*$ in *any* total order consistent with $\kappa$ (breaking ties while preserving within-chain order) yields a valid interleaving of $\mathcal{C}$ achieving $\mathrm{OPT}_{H_0}(\mathcal{C})$.

*Proof.* Observe first that for *any* adjacent pair $(A, B)$ in a chain, every interleaving of $\mathcal{C}_{A \circ B}$ expands (by replacing $A \circ B$ with $A, B$) to a valid interleaving of $\mathcal{C}$ with the exact same peak by Lemma 1(2); thus $\mathrm{OPT}_{H_0}(\mathcal{C}) \le \mathrm{OPT}_{H_0}(\mathcal{C}_{A \circ B})$ always holds.

We prove (1) and (2) together by induction on $N$. For $N \le 1$ there are no inversions. Assume $N \ge 2$ and the claim holds for all collections with $< N$ blocks.

- **If $\mathcal{C}$ has no $\kappa$-inversions:** Take an optimal interleaving $\Pi^*$ of $\mathcal{C}$. While $\Pi^*$ is not $\kappa$-nondecreasing, it contains an adjacent pair $(X, Y)$ with $\kappa(X) > \kappa(Y)$. Since every chain in $\mathcal{C}$ is $\kappa$-nondecreasing, $X$ and $Y$ must belong to distinct chains, so swapping $X$ and $Y$ preserves validity and does not increase the peak by Lemma 2(2). Repeating finitely many swaps strictly decreases the number of out-of-order pairs and produces a valid $\kappa$-nondecreasing interleaving $\Pi'$ with $\mathrm{Peak}_{H_0}(\Pi') = \mathrm{OPT}_{H_0}(\mathcal{C})$. Moreover, by Lemma 2(2), any two total orders consistent with $\kappa$ can be transformed into one another by adjacent swaps of $\kappa$-equal blocks, preserving the peak. This proves (2) in the inversion-free case (and (1) is vacuous).

- **If $\mathcal{C}$ has at least one $\kappa$-inversion:** Let $\Pi^*$ be an optimal interleaving of $\mathcal{C}$. Repeatedly swap any adjacent pair $(X, Y)$ belonging to *distinct* chains with $\kappa(X) > \kappa(Y)$; by Lemma 2(2), this preserves optimality and terminates at an optimal interleaving $\tilde{\Pi}$ having no adjacent inversion from distinct chains. Because $\mathcal{C}$ contains a $\kappa$-inversion $(A_0, B_0)$ and $A_0$ precedes $B_0$ in $\tilde{\Pi}$, $\tilde{\Pi}$ cannot be $\kappa$-nondecreasing. Hence $\tilde{\Pi}$ must contain an adjacent pair $(P_i, P_{i+1})$ with $\kappa(P_i) > \kappa(P_{i+1})$ belonging to the *same* chain. Replacing $(P_i, P_{i+1})$ in $\tilde{\Pi}$ by $P_i \circ P_{i+1}$ gives a valid interleaving of $\mathcal{C}_{P_i \circ P_{i+1}}$ with the same peak by Lemma 1(2), so $\mathrm{OPT}_{H_0}(\mathcal{C}_{P_i \circ P_{i+1}}) = \mathrm{OPT}_{H_0}(\mathcal{C})$.

  Now let $(A, B)$ be *any* $\kappa$-inversion in $\mathcal{C}$. Compare $\{A, B\}$ with $\{P_i, P_{i+1}\}$:
  - *Case (a): $\{A, B\} = \{P_i, P_{i+1}\}$.* Already $\mathrm{OPT}_{H_0}(\mathcal{C}_{A \circ B}) = \mathrm{OPT}_{H_0}(\mathcal{C})$.
  - *Case (b): $\{A, B\} \cap \{P_i, P_{i+1}\} = \emptyset$.* Then $(P_i, P_{i+1})$ remains a $\kappa$-inversion in $\mathcal{C}_{A \circ B}$ and $(A, B)$ remains a $\kappa$-inversion in $\mathcal{C}_{P_i \circ P_{i+1}}$; both reduced collections have $N - 1$ blocks, so by the induction hypothesis,
    $$\mathrm{OPT}_{H_0}(\mathcal{C}_{A \circ B}) = \mathrm{OPT}_{H_0}\big((\mathcal{C}_{A \circ B})_{P_i \circ P_{i+1}}\big) = \mathrm{OPT}_{H_0}\big((\mathcal{C}_{P_i \circ P_{i+1}})_{A \circ B}\big) = \mathrm{OPT}_{H_0}(\mathcal{C}_{P_i \circ P_{i+1}}) = \mathrm{OPT}_{H_0}(\mathcal{C}).$$
  - *Case (c): $P_i = B$ and $P_{i+1} = C$* (so $A \prec B \prec C$ in the same chain with $\kappa(A) > \kappa(B) > \kappa(C)$). By Lemma 3, $\kappa(A \circ B) \ge \kappa(B) > \kappa(C)$ and $\kappa(A) > \kappa(B) \ge \kappa(B \circ C)$. Thus $(A \circ B, C)$ is a $\kappa$-inversion in $\mathcal{C}_{A \circ B}$ and $(A, B \circ C)$ is a $\kappa$-inversion in $\mathcal{C}_{B \circ C}$. By the induction hypothesis on these $(N-1)$-block collections and associativity (Lemma 1(1)),
    $$\mathrm{OPT}_{H_0}(\mathcal{C}_{A \circ B}) = \mathrm{OPT}_{H_0}(\mathcal{C}_{(A \circ B) \circ C}) = \mathrm{OPT}_{H_0}(\mathcal{C}_{A \circ (B \circ C)}) = \mathrm{OPT}_{H_0}(\mathcal{C}_{B \circ C}) = \mathrm{OPT}_{H_0}(\mathcal{C}).$$
  - *Case (d): $P_i = Z$ and $P_{i+1} = A$* (so $Z \prec A \prec B$ in the same chain with $\kappa(Z) > \kappa(A) > \kappa(B)$). Symmetric to Case (c): Lemma 3 gives $\kappa(Z) > \kappa(A) \ge \kappa(A \circ B)$ and $\kappa(Z \circ A) \ge \kappa(A) > \kappa(B)$, so the induction hypothesis gives
    $$\mathrm{OPT}_{H_0}(\mathcal{C}_{A \circ B}) = \mathrm{OPT}_{H_0}(\mathcal{C}_{Z \circ (A \circ B)}) = \mathrm{OPT}_{H_0}(\mathcal{C}_{(Z \circ A) \circ B}) = \mathrm{OPT}_{H_0}(\mathcal{C}_{Z \circ A}) = \mathrm{OPT}_{H_0}(\mathcal{C}).$$
  This proves (1) for all $N$-block collections, and (2) follows by merging inversions repeatedly until the inversion-free base case is reached. $\square$

---

## 2. Reduction of $\mathrm{Cutwidth}$ (Vertex Integrity $k$) to Bounded-Size ILP

Let $G = (V, E)$ have $|V| = n$ and $\mathrm{vi}(G) \le k$. If $n \le 1$, return $0$.

### Step 1: Separator and Component Isomorphism Types
Compute a separator $S \subseteq V$ with $s := |S| \le k$ and $\max_{C \in \mathrm{cc}(G-S)} |V(C)| \le k - s$ in $O(k^k n)$ FPT time (Fellows–Stueckle 1989; cited in `2611.34501` Section 4). (If $V = S$, brute-force all $s! \le k!$ orderings in $O(k! k^2)$ time.)

Two components $C_1, C_2 \in \mathrm{cc}(G - S)$ have the same **type** $T$ if there is a graph isomorphism $\varphi: G[V(C_1) \cup S] \to G[V(C_2) \cup S]$ fixing $S$ pointwise. For each type $T \in \mathcal{T}$, choose a representative $V(T)$ (disjoint from $S$, $|V(T)| = r_T \le k - s$) and let $W_T = |\mathcal{C}_T|$ be the number of components of type $T$. Since $r_T + s \le k$, the number of edges inside $V(T)$ or between $V(T)$ and $S$ is at most $\binom{r_T}{2} + r_T s \le \binom{k}{2}$, so $|\mathcal{T}| \le k \cdot 2^{\binom{k}{2}}$. Computing types and $W_T$ takes $O(k! k^2 n)$ time.

### Step 2: Separator Ordering, Epochs, and Component Schedules
Iterate over all $s! \le k!$ linear orderings $\pi_S = (v_1, \dots, v_s)$ of $S$. Fixing $\pi_S$ partitions any ordering $\pi$ extending $\pi_S$ into $s + 1$ **epochs** $i \in \{0, 1, \dots, s\}$: epoch $0$ precedes $v_1$, epoch $i \in [s-1]$ lies strictly between $v_i$ and $v_{i+1}$, and epoch $s$ follows $v_s$. Let $S_i := \{v_1, \dots, v_i\}$ ($S_0 = \emptyset, S_s = S$).

For each $T \in \mathcal{T}$, a **schedule** $\sigma = (\tau, e)$ consists of a permutation $\tau = (u_1, \dots, u_{r_T})$ of $V(T)$ and a nondecreasing epoch assignment $0 \le e(1) \le \dots \le e(r_T) \le s$. Let $\Sigma_T$ be the set of all schedules for $T$; then $|\Sigma_T| = r_T! \binom{r_T + s}{s} \le k! \cdot 2^k$, and the total number of $(T, \sigma)$ pairs is
$$M := \sum_{T \in \mathcal{T}} |\Sigma_T| \le k \cdot 2^{\binom{k}{2}} \cdot k! \cdot 2^k = 2^{O(k^2)}.$$

For any ordering $\pi$ extending $\pi_S$, each component $C \in \mathcal{C}_T$ induces a unique schedule $\sigma_C \in \Sigma_T$ via $\varphi_C^{-1}$. For $(T, \sigma)$ and epoch $i \in \{0, \dots, s\}$, let
$$U_{i, 0}(\sigma) := \{\tau(j) : e(j) < i\}, \qquad \{u_{i,1}, \dots, u_{i, r_{i,\sigma}}\} := \{\tau(j) : e(j) = i\} \text{ (in $\tau$-order)},$$
and $U_{i, t}(\sigma) := U_{i, 0}(\sigma) \cup \{u_{i,1}, \dots, u_{i,t}\}$ for $0 \le t \le r_{i,\sigma}$. Notice $U_{i, r_{i,\sigma}}(\sigma) = U_{i+1, 0}(\sigma)$.

Define the component cut weight for $U \subseteq V(T)$ in epoch $i$:
$$w(i, T, U) := \big|\delta_{G[V(T) \cup S]}(U \cup S_i) \setminus \delta_{G[S]}(S_i)\big|.$$
Because there are no edges between distinct components of $G - S$, for any prefix $V^\pi_p$ of $\pi$ lying in epoch $i$ (meaning $V^\pi_p \cap S = S_i$, covering both interior cuts of epoch $i$, the cut immediately after $v_i$ for $i \ge 1$, and the cut immediately before $v_{i+1}$ for $i < s$),
$$|\delta_G(V^\pi_p)| = |\delta_{G[S]}(S_i)| + \sum_{C \in \mathrm{cc}(G-S)} w\big(i, T_C, \varphi_C^{-1}(V^\pi_p \cap V(C))\big).$$
(The empty/full boundary cuts at $p=0$ and $p=n$ are $0 = |\delta_{G[S]}(S_0)| + \sum w(0, T_C, \emptyset) = |\delta_{G[S]}(S_s)| + \sum w(s, T_C, V(T_C))$.)

Thus, if $x_{T, \sigma} \in \mathbb{Z}_{\ge 0}$ counts the components of type $T$ using schedule $\sigma$ (with $\sum_{\sigma \in \Sigma_T} x_{T,\sigma} = W_T$), then $\pi$ restricted to epoch $i$ is **bijectively** an interleaving of the weighted chains
$$w^{(i)}_{T,\sigma} := \big(w(i, T, U_{i,0}(\sigma)),\; w(i, T, U_{i,1}(\sigma)),\; \dots,\; w(i, T, U_{i, r_{i,\sigma}}(\sigma))\big)$$
(with $x_{T,\sigma}$ copies of each $(T,\sigma)$), starting from initial height $H_i(0; x) := |\delta_{G[S]}(S_i)| + \sum_{T, \sigma} x_{T,\sigma} \, w(i, T, U_{i,0}(\sigma))$. Chains with $r_{i,\sigma} = 0$ contribute only to $H_i(0; x)$ and produce $0$ steps.

### Step 3: Canonical Block Decomposition and Linear ILP Constraints

For each $(T, \sigma)$ and epoch $i \in \{0, \dots, s\}$, convert $w^{(i)}_{T,\sigma}$ to $r_{i,\sigma}$ elementary blocks and exhaustively merge $\kappa$-inversions to obtain the canonical $\kappa$-nondecreasing block list $\big(B^{(i)}_{T,\sigma,1}, \dots, B^{(i)}_{T,\sigma, q_{i, T, \sigma}}\big)$ (where $q_{i, T, \sigma} \le r_{i,\sigma} \le k$).
Sort all block types $\mathcal{B}_i := \{(T, \sigma, \ell)\}$ in epoch $i$ into a fixed total order $J_{i,1}, \dots, J_{i, L_i}$ ($L_i \le k M$) respecting $\kappa$ and breaking ties by $(T, \sigma, \ell)$ so that $B^{(i)}_{T,\sigma, 1}, \dots, B^{(i)}_{T,\sigma, q}$ stay in order. Write $J_{i, m} = (T_m, \sigma_m, \ell_m)$ with rise $u_m \ge 0$, drop $d_m \ge 0$, and net change $\Delta_m = u_m - d_m$.

Formulate the ILP over variables $c \in \mathbb{Z}_{\ge 0}$, $x_{T,\sigma} \in \mathbb{Z}_{\ge 0}$, and $y_{T,\sigma} \in \{0, 1\}$ (total variables $p = 1 + 2M = 2^{O(k^2)}$):

1. **Supply and Indicator Constraints** (for all $T \in \mathcal{T}$, $\sigma \in \Sigma_T$):
   $$\sum_{\sigma \in \Sigma_T} x_{T,\sigma} = W_T, \qquad x_{T,\sigma} \ge 0, \qquad 0 \le y_{T,\sigma} \le 1, \qquad y_{T,\sigma} \le x_{T,\sigma} \le n \cdot y_{T,\sigma}.$$
2. **Epoch Cutwidth Constraints** (for all $i \in \{0, \dots, s\}$):
   $$c \ge H_i(0; x),$$
   and for every $m \in \{1, \dots, L_i\}$, setting the affine baseline $P_{i, m}(x) := H_i(0; x) + \sum_{r=1}^{m-1} x_{T_r, \sigma_r} \Delta_r$:
   $$\begin{cases}
   c \ge P_{i, m}(x) + y_{T_m, \sigma_m} \cdot u_m & \text{if } \Delta_m \le 0,\\
   c \ge P_{i, m}(x) + (x_{T_m, \sigma_m} - y_{T_m, \sigma_m})\Delta_m + y_{T_m, \sigma_m} \cdot u_m & \text{if } \Delta_m > 0,
   \end{cases}$$
   and $c \ge P_{i, L_i+1}(x)$.

**Lemma 5 (ILP Correctness).** For a fixed $\pi_S$, the minimum feasible ILP value $c^*(\pi_S)$ equals the minimum $\maxcut_G(\pi)$ over all vertex orderings $\pi$ extending $\pi_S$.

*Proof.*
- ($\le$): Let $\pi$ be an optimal ordering extending $\pi_S$ with cutwidth $W = \maxcut_G(\pi)$. Set $x_{T,\sigma}$ to the count of components $C \in \mathcal{C}_T$ inducing $\sigma$, and $y_{T,\sigma} = \mathbf{1}[x_{T,\sigma} \ge 1]$. Supply and indicator constraints hold. In each epoch $i$, $\pi$ induces a valid interleaving of the chains $\{w^{(i)}_{T,\sigma}\}$ from $H_i(0; x)$ with peak $\le W$. By Theorem 4, executing all canonical blocks in the fixed order $J_{i,1}, \dots, J_{i, L_i}$ (running the $x_{T_m,\sigma_m}$ copies of $J_{i,m}$ consecutively) achieves peak $\mathrm{OPT}_{H_i(0;x)} \le W$. At block $J_{i, m}$:
  - If $x_{T_m, \sigma_m} = 0$, then $y_{T_m, \sigma_m} = 0$ and the RHS is $P_{i, m}(x)$, which is the baseline immediately before $J_{i, m}$ in the canonical schedule and therefore $\le W$.
  - If $x_{T_m, \sigma_m} \ge 1$, then $y_{T_m, \sigma_m} = 1$. The $x_{T_m, \sigma_m}$ copies run from baseline $P_{i, m}(x)$, achieving peaks $P_{i, m}(x) + j \Delta_m + u_m$ for $0 \le j \le x_{T_m, \sigma_m} - 1$. Since $j \Delta_m$ is maximized at $j = 0$ when $\Delta_m \le 0$ and at $j = x_{T_m, \sigma_m} - 1$ when $\Delta_m > 0$, the RHS equals the exact peak over all copies of $J_{i,m}$, hence $\le W$. Also $H_i(0; x) \le W$ and $P_{i, L_i+1}(x) \le W$. Thus $(x, y, W)$ is feasible and $c^*(\pi_S) \le W$.
- ($\ge$): Conversely, let $(x^*, y^*, c^*)$ be an optimal ILP solution. By the indicator constraints and $y^*_{T,\sigma} \in \{0, 1\}$, $y^*_{T,\sigma} = 1 \iff x^*_{T,\sigma} \ge 1$. Assign $x^*_{T,\sigma}$ components of type $T$ to schedule $\sigma$. Inside each epoch $i$, construct the canonical interleaving of blocks in order $J_{i,1}, \dots, J_{i, L_i}$ (executing the $x^*_{T_m, \sigma_m}$ copies of $J_{i,m}$ one by one, expanding each composite block into its sequence of vertex placements from $U_{i,t}(\sigma)$). Because ties in $\kappa$ preserve $\ell_m$ order within $(T,\sigma)$, every component executes its schedule $\sigma$ in exact order. By the same calculation as above, every cut in epoch $i$ (including $H_i(0; x^*)$ and $P_{i, L_i+1}(x^*)$) is at most $c^*$. Hence the reconstructed vertex ordering $\pi$ satisfies $\mathbf{cw}(G) \le \maxcut_G(\pi) \le c^*(\pi_S)$. $\square$

### Step 4: FPT Running Time
For each of the $s! \le k!$ orderings $\pi_S$, the ILP has $p = 1 + 2M = 2^{O(k^2)}$ variables, $2^{O(k^2)}$ constraints, coefficients bounded in absolute value by $\max(n, k^2) \le n^2$ (for $n \ge k$), and encoding length $|I| = 2^{O(k^2)} \log n$. By Kannan's improvement of Lenstra's algorithm (Kannan 1987; Cygan et al. 2015, Theorem 6.6), each ILP is solved in time $p^{O(p)} |I|^{O(1)} = 2^{2^{O(k^2)}} \mathrm{poly}(n)$. Taking the minimum over all $s! \le k!$ choices of $\pi_S$ yields $\mathbf{cw}(G)$ and an optimal ordering in total time $2^{2^{O(k^2)}} n^{O(1)}$, proving that $\mathrm{Cutwidth}$ parameterized by vertex integrity is in $\mathrm{FPT}$. $\square$
