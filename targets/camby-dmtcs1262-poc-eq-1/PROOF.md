# Exact $\Theta_2^p$-Completeness of Deciding Whether $\tau_c(G)/\tau(G) = 1$

## 1. Problem Statement and Main Theorem

Source: Eglantine Camby, Jean Cardinal, Samuel Fiorini, and Oliver Schaudt, *The Price of Connectivity for Vertex Cover*, *Discrete Mathematics & Theoretical Computer Science* **16:2** (2014), 207–224 (`doi:10.46298/dmtcs.1262`, `hal:hal-01179215`; canonical VoR PDF `365,427` bytes, `18` pp., SHA-256 `c0eb21e5b9987883858babf86e1c64e41796101532c79bfbe67ff2564d509057`), §2.1 (p. 209):

> Unfortunately, it seems that our machinery does not apply to the case of $r = 1$. We leave it as an open problem to determine the computational complexity of the decision whether $\tau_c(G)/\tau(G) = 1$ for a given graph $G$.

For a simple undirected graph $G = (V, E)$, a *vertex cover* is a subset $S \subseteq V$ containing at least one endpoint of every edge in $E$, and a *connected vertex cover* is a vertex cover $S$ such that the induced subgraph $G[S]$ is connected, or, following the exact convention of Camby et al. (p. 208) when $G$ is not connected, such that $G[S]$ has the same number of connected components as $G$ (so e.g. $\tau(K_2 \sqcup K_2) = \tau_c(K_2 \sqcup K_2) = 2$ and $\tau_c/\tau = 1$). Let $\tau(G)$ denote the minimum size of a vertex cover and $\tau_c(G)$ the minimum size of a connected vertex cover (with $S = V$ always valid under the p. 208 convention, so $1 \le \tau(G) \le \tau_c(G) \le |V|$ whenever $|E(G)| \ge 1$). For any graph with $\tau(G) \ge 1$ (equivalently $|E(G)| \ge 1$), the price of connectivity is $\tau_c(G)/\tau(G) \ge 1$, and $\tau_c(G)/\tau(G) = 1 \iff \tau_c(G) = \tau(G)$. (For edgeless graphs $|E(G)| = 0$, $\tau(G) = 0$ and the ratio $0/0$ is undefined; as noted below, the component-wise and single-component readings of disconnected graphs also yield the same $\Theta_2^p$-completeness, and all three coincide identically on connected graphs with $|E(G)| \ge 1$.)

Let $\Theta_2^p = \mathrm{P}^{\mathrm{NP}[\log]}$ denote the class of decision problems solvable by a deterministic polynomial-time Turing machine making $O(\log n)$ adaptive queries to an $\mathrm{NP}$ oracle (equivalently, $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ by Buss–Hay / Wagner).

**Theorem 1.** *Given a simple connected graph $G$ with $|E(G)| \ge 1$, the problem of deciding whether $\tau_c(G)/\tau(G) = 1$ (equivalently, whether $G$ admits a connected minimum vertex cover) is $\Theta_2^p$-complete under polynomial-time many-one (Karp) reductions. The same holds for arbitrary (not necessarily connected) simple input graphs with $|E(G)| \ge 1$.*

---

## 2. Proof

### Lemma 1 (The Join + $P_3$ Gadget)

*Let $G_1$ and $G_2$ be simple undirected graphs with $|V(G_1)| = |V(G_2)| = N \ge 1$ and $\tau(G_1), \tau(G_2) \ge 1$. Construct a simple graph $G$ on $2N + 3$ vertices as follows:*
- *Take the graph join $G_1 \vee G_2$ (the disjoint union of $G_1$ and $G_2$ together with all $N^2$ edges $uv$ for $u \in V(G_1)$, $v \in V(G_2)$).*
- *Add three fresh vertices $x, y, z$, the path edges $xy$ and $yz$, and all $N$ edges $xu$ for $u \in V(G_1)$ (and no edge between $\{x, y, z\}$ and $V(G_2)$).*

*Then $G$ is simple and connected, satisfies $\tau(G) \ge 1$, and obeys the exact identities*
$$\tau(G) = N + 1 + \min\bigl(\tau(G_1) + 1,\; \tau(G_2)\bigr), \qquad \tau_c(G) = N + 2 + \min\bigl(\tau(G_1),\; \tau(G_2)\bigr).$$
*In particular,*
$$\tau_c(G) = \tau(G) \iff \tau(G_1) < \tau(G_2),$$
*and whenever $\tau(G_1) \ge \tau(G_2)$ we have $\tau_c(G) = \tau(G) + 1$.*

*Proof.* Simplicity is immediate because the vertex sets $V(G_1), V(G_2), \{x, y, z\}$ are pairwise disjoint and each pair of vertices is joined at most once. Connectivity holds because $V(G_1)$ and $V(G_2)$ are nonempty and completely joined to each other (so $G_1 \vee G_2$ is connected), $x$ is adjacent to every vertex in $V(G_1)$, $y$ is adjacent to $x$, and $z$ is adjacent to $y$. Clearly $\tau(G) \ge 1$ since $yz \in E(G)$.

Let $S \subseteq V(G)$ be any vertex cover of $G$. Because every vertex of $V(G_1)$ is adjacent to every vertex of $V(G_2)$, it is impossible for both $V(G_1) \setminus S$ and $V(G_2) \setminus S$ to be nonempty. Hence $S$ falls into at least one of the following two cases:

- **Case 1: $V(G_1) \subseteq S$.**
  Then $S_2 := S \cap V(G_2)$ is a vertex cover of $G_2$, so $|S_2| \ge \tau(G_2)$. Moreover, $S \cap \{x, y, z\}$ must cover the edge $yz$, so $|S \cap \{x, y, z\}| \ge 1$. Therefore
  $$|S| = |V(G_1)| + |S_2| + |S \cap \{x, y, z\}| \ge N + \tau(G_2) + 1.$$
  - *Equality forces disconnection:* If $|S| = N + \tau(G_2) + 1$, then $|S \cap \{x, y, z\}| = 1$ and $S \cap \{x, y, z\}$ covers $yz$, so $S \cap \{x, y, z\}$ is either $\{y\}$ or $\{z\}$. In either case, $x \notin S$. Since $N_G(y) = \{x, z\}$ and $N_G(z) = \{y\}$, the unique vertex in $S \cap \{x, y, z\}$ has no neighbor in $S \cap (V(G_1) \cup V(G_2))$. Because $V(G_1) \subseteq S$ is nonempty, $G[S]$ is disconnected.
  - *Connected vertex covers in Case 1:* If $G[S]$ is connected, note that $S$ contains both $V(G_1) \neq \emptyset$ and at least one vertex of $\{y, z\}$ (to cover $yz$). Since $N_G(\{y, z\}) \setminus \{y, z\} = \{x\}$, every path in $G$ between $\{y, z\}$ and $V(G_1)$ visits $x$, forcing $x \in S$. Combining $x \in S$ with $|S \cap \{y, z\}| \ge 1$ yields $|S \cap \{x, y, z\}| \ge 2$, and therefore
    $$|S| \ge N + \tau(G_2) + 2.$$
  - *Upper bounds in Case 1:* Pick any minimum vertex cover $S_2^*$ of $G_2$ ($|S_2^*| = \tau(G_2) \ge 1$). Then $S^{(1)} := V(G_1) \cup S_2^* \cup \{y\}$ is a vertex cover of $G$ of size $N + \tau(G_2) + 1$ (since $V(G_1)$ covers $E(G_1)$, all join edges, and all edges incident to $x$, while $S_2^*$ covers $E(G_2)$ and $y$ covers $yz$). Moreover, $S_c^{(1)} := V(G_1) \cup S_2^* \cup \{x, y\}$ is a *connected* vertex cover of $G$ of size $N + \tau(G_2) + 2$: both $V(G_1)$ and $S_2^*$ are nonempty and completely joined to each other, $x$ is adjacent to every vertex of $V(G_1)$, and $y$ is adjacent to $x$.

- **Case 2: $V(G_1) \not\subseteq S$ (and hence $V(G_2) \subseteq S$).**
  Choose any vertex $u \in V(G_1) \setminus S$. To cover the edge $ux$, we must have $x \in S$. To cover the edge $yz$, we must have $|S \cap \{y, z\}| \ge 1$. Thus $|S \cap \{x, y, z\}| \ge 2$. Furthermore, $S_1 := S \cap V(G_1)$ is a vertex cover of $G_1$, so $|S_1| \ge \tau(G_1)$. Therefore
  $$|S| = |V(G_2)| + |S_1| + |S \cap \{x, y, z\}| \ge N + \tau(G_1) + 2.$$
  - *Upper bound in Case 2:* Pick any minimum vertex cover $S_1^*$ of $G_1$ ($|S_1^*| = \tau(G_1) \ge 1$). Then $S_c^{(2)} := V(G_2) \cup S_1^* \cup \{x, y\}$ is a *connected* vertex cover of $G$ of size $N + \tau(G_1) + 2$: coverage holds because $V(G_2)$ covers $E(G_2)$ and all join edges, $S_1^*$ covers $E(G_1)$, $x$ covers all edges between $x$ and $V(G_1)$, and $y$ covers $xy$ and $yz$; connectivity holds because $V(G_2)$ and $S_1^*$ are nonempty and completely joined to each other, $x$ is adjacent to every vertex of $S_1^*$, and $y$ is adjacent to $x$.

Combining the lower and upper bounds across Cases 1 and 2 gives:
- Every vertex cover $S$ has $|S| \ge \min(N + \tau(G_2) + 1,\, N + \tau(G_1) + 2)$, and both values are achieved by $S^{(1)}$ and $S_c^{(2)}$, so $\tau(G) = N + 1 + \min(\tau(G_1) + 1,\, \tau(G_2))$.
- Every connected vertex cover $S$ has $|S| \ge \min(N + \tau(G_2) + 2,\, N + \tau(G_1) + 2)$, and both values are achieved by $S_c^{(1)}$ and $S_c^{(2)}$, so $\tau_c(G) = N + 2 + \min(\tau(G_1),\, \tau(G_2))$.

Finally, compare the two quantities (as $\tau(G_1), \tau(G_2) \in \mathbb{Z}$):
- If $\tau(G_1) < \tau(G_2)$, then $\tau(G_1) + 1 \le \tau(G_2)$, so $\tau(G) = N + \tau(G_1) + 2 = \tau_c(G)$.
- If $\tau(G_1) \ge \tau(G_2)$, then $\tau(G) = N + \tau(G_2) + 1$ and $\tau_c(G) = N + \tau(G_2) + 2 = \tau(G) + 1 > \tau(G)$. $\square$

*(Remark: Given any pair of arbitrary simple graphs $(H_1, H_2)$, setting $m := \max(|V(H_1)|, |V(H_2)|)$, $N := m + 4$, $G_1 := H_1 \sqcup K_2 \sqcup \overline{K_{m - |V(H_1)| + 2}}$, and $G_2 := H_2 \sqcup 2K_2 \sqcup \overline{K_{m - |V(H_2)|}}$ gives $|V(G_1)| = |V(G_2)| = N$, $\tau(G_1) = \tau(H_1) + 1 \ge 1$, $\tau(G_2) = \tau(H_2) + 2 \ge 2$, and $\tau(G_1) < \tau(G_2) \iff \tau(H_1) \le \tau(H_2) \iff \tau(H_2) \ge \tau(H_1)$. Thus Lemma 1 gives a direct Karp reduction from Spakowski–Vogel's $\Theta_2^p$-complete problem $\{(H_1, H_2) : \tau(H_2) \ge \tau(H_1)\}$ [FSTTCS 2000, pp. 348–360]. Below we also give a completely self-contained $\Theta_2^p$-hardness proof from the definition of $\mathrm{P}^{\mathrm{NP}[\log]}$ via Cook–Levin.)*

---

### Lemma 2 (Self-Contained $\Theta_2^p$-Hardness of Equal-Order $\tau(H_1) < \tau(H_2)$)

*For every language $L \in \Theta_2^p = \mathrm{P}^{\mathrm{NP}[\log]}$, there is a deterministic polynomial-time algorithm mapping each input $x$ to a pair of simple undirected graphs $(H_1, H_2)$ with $|V(H_1)| = |V(H_2)| = N \ge 1$ and $\tau(H_1), \tau(H_2) \ge 1$ such that*
$$x \in L \iff \tau(H_1) < \tau(H_2).$$

*Proof.* Let $M$ be a deterministic polynomial-time oracle Turing machine deciding $L$ using at most $c \log_2 n$ adaptive queries to the $\mathrm{NP}$-complete oracle $3\mathrm{SAT}$ on inputs $x$ of length $n$ (for a fixed constant $c > 0$; assume $n \ge 2$).

1. **Polynomial query pool and monotonic $\mathrm{NP}$-chain.**
   Enumerate all binary oracle-answer strings $y \in \{0, 1\}^{\le \lfloor c \log_2 n \rfloor}$ (at most $2 n^c$ strings, polynomial in $n$). For each $y$, simulate $M$ on $x$ answering the $j$-th query with $y_j$, recording every query generated before $M$ halts (or runs out of bits of $y$). Let $Q(x)$ be the deduplicated set of all distinct $3$-CNF queries recorded across all such simulations, and write $m := |Q(x)| \le \mathrm{poly}(n)$. Let $s^*(x) := |Q(x) \cap 3\mathrm{SAT}| \in \{0, \dots, m\}$.

   For each $k \in \{0, \dots, m\}$, define two $\mathrm{NP}$ decision statements (with indices $1, \dots, 2m + 2$; write $\varphi_0 := \mathrm{TRUE}$ for convenience):
   - $\varphi_{2k+1}(x)$: *"there exists a subset $S \subseteq Q(x)$ of satisfiable formulas such that $|S| \ge k$ and either $|S| \ge k + 1$ or simulating $M(x)$ with oracle answers $\mathbf{1}_S$ (answering YES on $q \in S$ and NO on $q \in Q(x) \setminus S$) accepts;"*
   - $\varphi_{2k+2}(x)$: *"there exists a subset $S \subseteq Q(x)$ of satisfiable formulas with $|S| \ge k + 1$."*

   *(Note that for $k = m$, $\varphi_{2m+2}(x)$ is identically FALSE.)* Each $\varphi_i(x)$ clearly belongs to $\mathrm{NP}$ uniformly in $(x, i)$: a nondeterministic verifier guesses $S \subseteq Q(x)$ together with satisfying assignments for every formula in $S$, checks $|S|$, and if $|S| = k$ in $\varphi_{2k+1}(x)$ simulates $M(x)$ in polynomial time using $\mathbf{1}_S$ (note every query issued along this simulation lies in $Q(x)$ because all paths of length $\le \lfloor c \log_2 n \rfloor$ were enumerated).

   Check **monotonicity** ($\varphi_{i+1}(x) \implies \varphi_i(x)$ for all $1 \le i \le 2m + 1$):
   - $\varphi_{2k+2}(x) \implies \varphi_{2k+1}(x)$ immediately from the first disjunct $|S| \ge k + 1$.
   - For $k \ge 1$, $\varphi_{2k+1}(x) \implies \varphi_{2k}(x)$ immediately from $|S| \ge k$.

   Check the **largest true index** $t(x) := \max(\{0\} \cup \{i \in \{1, \dots, 2m + 2\} : \varphi_i(x) \text{ is true}\})$ when $s^*(x) = k$:
   - If $k \ge 1$, then $S^* := Q(x) \cap 3\mathrm{SAT}$ witnesses $\varphi_{2k}(x)$ (so $t(x) \ge 2k$).
   - No subset $S \subseteq Q(x)$ of satisfiable formulas has size $\ge k + 1$, so $\varphi_{2k+2}(x)$ is false (hence $t(x) \le 2k + 1$).
   - For $\varphi_{2k+1}(x)$: no satisfiable $S$ has $|S| \ge k + 1$, and the *unique* satisfiable subset $S \subseteq Q(x)$ of size $k$ is $S^* = Q(x) \cap 3\mathrm{SAT}$. Thus $\varphi_{2k+1}(x)$ holds if and only if $M(x)$ accepts when given the exact true oracle answers $\mathbf{1}_{S^*}$, i.e., if and only if $x \in L$.
   - Therefore, $t(x) = 2k + 1$ (odd) if $x \in L$, and $t(x) = 2k$ (even) if $x \notin L$. (This holds for $k = 0$ as well: $S^* = \emptyset$, $\varphi_2$ is false, and $\varphi_1$ is true iff $M(x)$ accepts under the all-NO oracle.)

2. **Equal-size $3$-CNF and independent-set threshold gadgets.**
   By the Cook–Levin reduction (applied uniformly in polynomial time to the fixed verifier for $\varphi_i(x)$), compute for each $i \in \{1, \dots, 2m + 2\}$ a $3$-CNF formula $\Phi_i$ such that $\Phi_i \in 3\mathrm{SAT} \iff \varphi_i(x)$ is true. Let $s := \max(2, \max_i |\Phi_i|)$ (where $|\Phi_i|$ is the number of clauses of $\Phi_i$), and pad each $\Phi_i$ with $s - |\Phi_i|$ copies of $(z_j \lor z_j \lor z_j)$ on fresh variables $z_j$ so that every $\Phi_i$ has exactly $s \ge 2$ clauses of length $3$, preserving satisfiability.

   For each $i$, let $H(\Phi_i)$ be the standard $3$-SAT-to-Independent-Set simple graph on $3s$ distinct vertices: one triangle $K_3$ per clause (whose $3$ distinct vertices represent the $3$ literal occurrences of that clause), and an edge between any two distinct vertices (in the same or different triangles) representing complementary literals ($v$ and $\neg v$), taking a single simple edge if those two vertices already lie in the same triangle (no parallel edges or self-loops). Then $H(\Phi_i)$ is simple, has $3s$ vertices, contains at least $s \ge 2$ triangles (hence $|E(H(\Phi_i))| \ge 1$), and satisfies $\alpha(H(\Phi_i)) \le s$ (at most one vertex per triangle) with $\alpha(H(\Phi_i)) = s \iff \Phi_i \in 3\mathrm{SAT}$. (Indeed, selecting one vertex per triangle with no complementary pair yields a consistent satisfying assignment, and conversely any satisfying assignment selects one true literal per triangle.)

   Form the graph join $F_i := H(\Phi_i) \vee \overline{K_{s-1}}$ (joining $H(\Phi_i)$ completely to an independent set of $s - 1$ fresh vertices). Since an independent set in a join lies entirely in one side,
   $$\alpha(F_i) = \max\bigl(\alpha(H(\Phi_i)),\; s - 1\bigr) = \begin{cases} s & \text{if } \varphi_i(x) \text{ is true},\\ s - 1 & \text{if } \varphi_i(x) \text{ is false}. \end{cases}$$
   Moreover, $|V(F_i)| = 3s + (s - 1) = 4s - 1$ and $|E(F_i)| \ge 1$ (so $\tau(F_i) \ge 1$).

3. **Odd/even disjoint unions.**
   Set
   $$H_1 := \bigsqcup_{j=1}^{m+1} F_{2j-1}, \qquad H_2 := \bigsqcup_{j=1}^{m+1} F_{2j}.$$
   Then both $H_1$ and $H_2$ are simple graphs of identical order $N := (m + 1)(4s - 1) \ge 7$ with $\tau(H_1), \tau(H_2) \ge 1$, constructed in polynomial time. Since $\alpha$ is additive over disjoint unions:
   - If $x \in L$, then $t(x) = 2k + 1$ for some $k \in \{0, \dots, m\}$, so the true formulas among $\varphi_1, \dots, \varphi_{2m+2}$ consist of $k + 1$ odd-indexed formulas ($\varphi_1, \varphi_3, \dots, \varphi_{2k+1}$) and $k$ even-indexed formulas ($\varphi_2, \varphi_4, \dots, \varphi_{2k}$). Thus $\alpha(H_1) = (m + 1)(s - 1) + k + 1$ and $\alpha(H_2) = (m + 1)(s - 1) + k$, so $\alpha(H_1) = \alpha(H_2) + 1$.
   - If $x \notin L$, then $t(x) = 2k$ for some $k \in \{0, \dots, m\}$, so there are $k$ odd-indexed and $k$ even-indexed true formulas. Thus $\alpha(H_1) = (m + 1)(s - 1) + k = \alpha(H_2)$.

   Since $\tau(H) = |V(H)| - \alpha(H)$ for every graph $H$ (the complement of a minimum vertex cover is a maximum independent set), and $|V(H_1)| = |V(H_2)| = N$, we obtain
   $$\tau(H_1) < \tau(H_2) \iff \alpha(H_1) > \alpha(H_2) \iff x \in L. \quad \square$$

---

### Proof of Theorem 1

- **Membership in $\Theta_2^p$:** Given a simple graph $G = (V, E)$ with $|V| = n$ and $|E| \ge 1$, compute $c := \#\mathrm{cc}(G)$ (the number of connected components of $G$) in $O(|V| + |E|)$ time via BFS. Under the literal p. 208 definition ($S$ is a connected vertex cover iff $S$ covers $E$ and $\#\mathrm{cc}(G[S]) = c$), $S = V$ is always valid, so both $\tau(G)$ and $\tau_c(G)$ are integers in $\{1, \dots, n\}$. (Note: do not discard isolated vertices here, since under literal $\#\mathrm{cc}(G[S]) = c$, a disconnected graph such as $G = K_1 \sqcup P_5$ has $c = 2$ and minimum vertex cover $S = \{2, 4\}$ of $P_5$ with $\#\mathrm{cc}(G[S]) = 2 = c$.) Deciding "$\tau(G) \le t$" and deciding "$\tau_c(G) \le t$" both lie in $\mathrm{NP}$: a nondeterministic verifier guesses $S \subseteq V$ with $|S| \le t$, verifies in $O(|V| + |E|)$ time that every edge has an endpoint in $S$, and (for $\tau_c$) computes $\#\mathrm{cc}(G[S])$ via BFS and checks $\#\mathrm{cc}(G[S]) = c$. Binary search therefore computes the exact values of $\tau(G)$ and $\tau_c(G)$ using at most $2 \lceil \log_2(n + 1) \rceil = O(\log n)$ adaptive queries to an $\mathrm{NP}$ oracle; accept if and only if $\tau_c(G) = \tau(G)$.
  *(The same $O(\log n)$ binary search establishes $\Theta_2^p$-membership for the two alternative disconnected-graph conventions: (a) the component-wise convention requiring $G[S \cap V(K)]$ to be connected for every component $K$ of $G$, where checking each component via BFS is in $\mathrm{P}$ and $S = V$ is valid — note that under this convention, any isolated vertex must lie in $S$ so one rejects immediately if $G$ has an isolated vertex, or accepts iff every non-trivial component satisfies $\tau_c(K) = \tau(K)$ if isolated vertices are ignored; and (b) the single-component convention requiring $G[S]$ to be connected, where one discards isolated vertices, rejects if the remaining graph is disconnected, and otherwise binary searches $\tau$ and $\tau_c$.)*
- **$\Theta_2^p$-hardness:** For any $L \in \Theta_2^p$, compose the polynomial-time reduction of Lemma 2 (producing equal-order $(H_1, H_2)$ with $\tau(H_1), \tau(H_2) \ge 1$) with the polynomial-time construction of Lemma 1 (producing a simple connected graph $G$ on $2N + 3$ vertices with $\tau(G) \ge 1$). Then $x \in L \iff \tau(H_1) < \tau(H_2) \iff \tau_c(G)/\tau(G) = 1$. Since $G$ is always simple and connected, this establishes $\Theta_2^p$-completeness for both connected and general simple input graphs. $\square$

---

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- **What is proved:** Deciding whether $\tau_c(G)/\tau(G) = 1$ (equivalently $\tau_c(G) = \tau(G)$) is unconditionally $\Theta_2^p$-complete for simple connected graphs (and for general simple graphs with at least one edge), resolving the §2.1 open problem of Camby–Cardinal–Fiorini–Schaudt (*DMTCS* **16:2**, 2014, p. 209).
- **What is NOT claimed:**
  1. It does **not** classify the complexity of deciding $\tau_c(G)/\tau(G) = 1$ on restricted graph classes (e.g., planar, bipartite, bounded-degree, or weakly chordal graphs; note our join construction is dense and not planar/bipartite).
  2. It does **not** consider the degenerate case $|E(G)| = 0$ where $\tau(G) = 0$ and the ratio $0/0$ is undefined.
  3. The finite checks in `verify.py` verify the core join+$P_3$ identities on small graphs, the padded reduction, the monotonic $\mathrm{NP}$-chain identity for $m \le 3$, and a 2-clause $F_i$ gadget only; they do not replace the general proof above.
