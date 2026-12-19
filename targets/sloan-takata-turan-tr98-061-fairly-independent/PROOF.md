# Deterministic Polynomial-Delay Enumeration of Maximal Fairly Independent Sets

## 1. Exact Primary-Source Statement and Main Results

**Primary source:** R. H. Sloan, K. Takata, and G. Turán, *"On Frequent Sets of Boolean Matrices"*, `ECCC TR98-061` (1998; *Ann. Math. Artif. Intell.* **24**, 1998; cached locally at `tools/.eccc_cache/TR98-061.pdf`), Section 7 (*Further remarks and open problems*), p. 18 (verbatim):

> "In the special case when $\mathcal{S}$ is a set and every subset in $\mathcal{S}$ has size $2$, the problem specializes to listing all minimal vertex sets of a graph that cover at least $k$ edges, or, turning to the complements of the vertex sets, to listing all maximal vertex sets that contain at most $m - k$ edges. This problem, which may be called the 'maximal fairly independent set problem,' generalizes the problem of listing all maximal independent sets in a graph, which can be solved with polynomial delay [14, 24]. Can maximal fairly independent sets also be listed with polynomial delay?"

### Formal Definitions

Let $G = (V, E)$ be a simple undirected graph with $V = \{1, \dots, n\}$ ($n \ge 0$) and $|E| = m$. For any $S \subseteq V$, let $G[S] = (S, E(G[S]))$ denote the subgraph induced by $S$, let $N_G(v) := \{u \in V : \{u, v\} \in E\}$, and for $S \subseteq V$ and $v \in V$, let $N_S(v) := N_G(v) \cap S$ and $\deg_S(v) := |N_S(v)|$.

Given an integer edge budget $t \ge 0$ (part of the input, not fixed), a subset $I \subseteq V$ is **$t$-fairly independent** (or **feasible**) if $|E(G[I])| \le t$. The family of **maximal fairly independent sets** is
$$\mathcal{S}(G, t) := \bigl\{I \subseteq V : |E(G[I])| \le t \text{ and } \forall v \in V \setminus I,\; |E(G[I \cup \{v\}])| > t\bigr\}.$$

An enumeration algorithm for $\mathcal{S}(G, t)$ has **worst-case delay $T(n, m)$** (Johnson–Yannakakis–Papadimitriou 1988) if it outputs every element of $\mathcal{S}(G, t)$ exactly once, and the time before the first output, between any two consecutive outputs, and after the last output until termination is each bounded by $T(n, m)$.

### Main Results

**Theorem 1 (Affirmative Resolution of Sloan–Takata–Turán, `ECCC TR98-061` §7 p. 18).**
There is a deterministic algorithm `EnumFairlyIndependent(G, t)` that, given any simple undirected graph $G = (V, E)$ with $|V| = n$, $|E| = m$, and any integer $t \ge 0$, enumerates $\mathcal{S}(G, t)$ without duplication with worst-case delay $O\bigl(n^6 (n + m)\bigr)$ (at most $O(n^8)$).

**Corollary 2 (Minimal $k$-Edge-Covers).**
Given any simple graph $G = (V, E)$ ($|V| = n, |E| = m$) and any integer $k \in \{0, \dots, m\}$, all inclusion-minimal vertex subsets $C \subseteq V$ covering at least $k$ edges of $G$ can be enumerated deterministically without duplication with worst-case delay $O\bigl(n^6 (n + m)\bigr)$.

**Corollary 3 (Unbounded-$t$ Maximal $t$-Defective Cliques).**
Given any simple graph $H = (V, E_H)$ ($|V| = n$) and any integer $t \ge 0$ (part of the input), all inclusion-maximal $t$-defective cliques of $H$ (subsets $I \subseteq V$ missing at most $t$ edges in $H[I]$) can be enumerated deterministically without duplication with worst-case delay $O(n^8)$, removing the exponential dependence on $t$ in prior constant-$t$ algorithms (e.g., Dai–Li–Liao–Wang, *SIGMOD 2023*, Theorem 3.5, delay $O(n^2 \Delta^{2t+1}/4^t)$).

*(Space note: Like the classical polynomial-delay MIS algorithm of Johnson–Yannakakis–Papadimitriou [14] and the Proximity Search framework of Conte–Uno (STOC 2019 / SICOMP 2022), `EnumFairlyIndependent` maintains a trie of visited solutions and therefore uses $O(n \cdot |\mathcal{S}(G, t)|)$ space, which may be exponential in $n$. Whether polynomial delay can be achieved simultaneously with polynomial space remains open.)*

---

## 2. Linear-Time Primitives and Canonical Ordering

We work in the standard word-RAM model with $G$ given by adjacency lists on $V = \{1, \dots, n\}$.

### Lemma 2.1 (Greedy Completion `COMP`)
Given any feasible subset $X \subseteq V$ (with $|E(G[X])| \le t$), define $\mathrm{COMP}(X)$ by initializing $S := X$ and scanning $w = 1, 2, \dots, n$ in order: if $w \notin S$ and $|E(G[S])| + \deg_S(w) \le t$, update $S := S \cup \{w\}$. Then:
1. $X \subseteq \mathrm{COMP}(X)$ and $\mathrm{COMP}(X) \in \mathcal{S}(G, t)$;
2. $\mathrm{COMP}(X)$ can be computed in deterministic $O(n + m)$ time.

*Proof.*
(1) By construction $X \subseteq \mathrm{COMP}(X)$ and $|E(G[\mathrm{COMP}(X)])| \le t$. For any $w \in V \setminus \mathrm{COMP}(X)$, when $w$ was tested against the intermediate set $S_w \subseteq \mathrm{COMP}(X)$, we had $|E(G[S_w])| + \deg_{S_w}(w) > t$. Because $S$ only grows thereafter, $|E(G[\mathrm{COMP}(X) \cup \{w\}])| = |E(G[\mathrm{COMP}(X)])| + \deg_{\mathrm{COMP}(X)}(w) \ge |E(G[S_w])| + \deg_{S_w}(w) > t$. Thus $\mathrm{COMP}(X)$ is inclusion-maximal.
(2) Maintain a Boolean array `in_S[1..n]`, an integer array `deg_S[1..n]` storing $\deg_S(u)$, and an integer `cur_e` storing $|E(G[S])|$. Initializing these for $S = X$ scans each vertex of $X$ and its incident edges once ($O(n + m)$). When $w$ is added to $S$, updating `cur_e += deg_S[w]` and incrementing `deg_S[z]` for all $z \in N_G(w)$ takes $O(1 + \deg_G(w))$ time. Each vertex is added at most once, so the total time is $O(n + m)$. $\blacksquare$

### Lemma 2.2 (Linear-Time $d$-Core Peeling)
For any subset $S \subseteq V$ and integer $d \ge 0$, let $\mathrm{core}_d(G[S]) \subseteq S$ denote the result of starting with $K := S$ and repeatedly deleting any vertex $u \in K$ with $\deg_K(u) < d$ until every vertex in $K$ satisfies $\deg_K(u) \ge d$. Then:
1. $\mathrm{core}_d(G[S])$ is uniquely determined (independent of deletion order) and equals the unique maximum induced subgraph of $G[S]$ of minimum degree at least $d$; in particular, every subset $H \subseteq S$ whose induced subgraph $G[H]$ has minimum degree at least $d$ satisfies $H \subseteq \mathrm{core}_d(G[S])$.
2. $\mathrm{core}_d(G[S])$ can be computed in deterministic $O(n + m)$ time.

*Proof.*
(1) Let $H \subseteq S$ have minimum degree $\ge d$ in $G[H]$. By induction on the peeling steps, if $H \subseteq K$ before a step, then every $u \in H$ satisfies $\deg_K(u) \ge \deg_H(u) \ge d$, so no vertex of $H$ is deleted at that step. Hence $H \subseteq \mathrm{core}_d(G[S])$. Since $\mathrm{core}_d(G[S])$ itself has minimum degree $\ge d$, it is the unique maximum such subset.
(2) Compute `deg[u] = deg_S(u)` for all $u \in S$ in $O(n + m)$ time, enqueue all $u \in S$ with `deg[u] < d`, and mark them deleted. While the queue is nonempty, pop $u$ and for each undeleted neighbor $w \in N_S(u)$, decrement `deg[w]` and enqueue/mark $w$ if `deg[w]` drops below $d$. Each edge of $G$ is inspected at most twice, giving $O(n + m)$ time. $\blacksquare$

### Definition 2.3 (Reverse Degeneracy Canonical Ordering and Prefix Overlap)
For any target solution $I^* \in \mathcal{S}(G, t)$ of size $q := |I^*|$, define its **reverse degeneracy canonical ordering** $\mathrm{Can}(I^*) = (v_1, v_2, \dots, v_q)$ from back to front as follows:
- Set $H_q := I^*$.
- For $j = q, q - 1, \dots, 1$: choose $v_j \in H_j$ minimizing $\deg_{H_j}(v_j)$ (breaking ties by largest vertex label), and set $H_{j - 1} := H_j \setminus \{v_j\}$.

For any solution $I \in \mathcal{S}(G, t)$, define the **canonical prefix overlap** $I \tilde{\cap} I^*$ to be the longest prefix $\{v_1, \dots, v_\ell\}$ ($\ell \in \{0, \dots, q\}$) of $\mathrm{Can}(I^*)$ contained in $I$.

**Immediate Properties of $\mathrm{Can}(I^*)$:**
1. $I \tilde{\cap} I^* = I^*$ if and only if $I = I^*$ (since both $I$ and $I^*$ are inclusion-maximal in $\mathcal{S}(G, t)$, $I^* \subseteq I$ implies $I = I^*$).
2. Whenever $I \neq I^*$, letting $P := I \tilde{\cap} I^* = \{v_1, \dots, v_{j - 1}\}$ ($1 \le j \le q$) and $v^* := v_j \in I^* \setminus I$, we have $P \cup \{v^*\} = H_j \subseteq I^*$, so:
   - $|E(G[P \cup \{v^*\}])| \le |E(G[I^*])| \le t$;
   - letting $d^* := \deg_P(v^*) = \deg_{H_j}(v^*)$, **every** vertex $u \in P \cup \{v^*\}$ satisfies $\deg_{P \cup \{v^*\}}(u) \ge d^*$.

---

## 3. Edge-Removal Inequalities

For any subset $K \subseteq V$ and any deletion set $D \subseteq K$, let
$$\mathrm{rem}_K(D) := |E(G[K])| - |E(G[K \setminus D])|$$
denote the number of edges of $G[K]$ having at least one endpoint in $D$.

### Lemma 3.1 (Edge-Removal Lower Bounds in a $d^*$-Core)
Let $K \subseteq V$ be a vertex set such that $G[K]$ has minimum degree at least $d^* \ge 1$, and let $v^* \in K$.
1. *(General deletion set)* For any $D \subseteq K$:
   $$\mathrm{rem}_K(D) \ge |D| \cdot d^* - \binom{|D|}{2}.$$
   In particular, if $|D| = 1$, then $\mathrm{rem}_K(D) \ge d^*$; and if $|D| = 4$, then $\mathrm{rem}_K(D) \ge 4 d^* - 6$.
2. *(Neighbor deletion set)* For any $D \subseteq N_K(v^*)$ (note $v^* \notin D$):
   $$\mathrm{rem}_K(D) \ge \frac{|D| (d^* + 1)}{2}.$$

*Proof.*
Let $e_1$ be the number of edges of $G[K]$ with exactly one endpoint in $D$ and one in $K \setminus D$, and let $e_2 := |E(G[D])|$ be the number of edges with both endpoints in $D$. Then $\mathrm{rem}_K(D) = e_1 + e_2$ and $\sum_{u \in D} \deg_K(u) = e_1 + 2 e_2 \ge |D| d^*$.
1. Since $G[D]$ is simple, $e_2 \le \binom{|D|}{2}$, so $\mathrm{rem}_K(D) = (e_1 + 2 e_2) - e_2 \ge |D| d^* - \binom{|D|}{2}$.
2. Because $D \subseteq N_K(v^*)$ and $v^* \in K \setminus D$, every vertex $u \in D$ is incident to the edge $\{u, v^*\}$ between $D$ and $K \setminus D$, so $e_1 \ge |D|$. Therefore
   $$2\,\mathrm{rem}_K(D) = e_1 + (e_1 + 2 e_2) \ge |D| + |D| d^* = |D|(d^* + 1),$$
   giving $\mathrm{rem}_K(D) \ge |D|(d^* + 1)/2$. $\blacksquare$

---

## 4. The Deterministic Neighbor Generator and Proximity Lemma

### Definition 4.1 (Neighbor Generator $\mathcal{N}(I)$)
Given $I \in \mathcal{S}(G, t)$, construct the candidate neighbor set $\mathcal{N}(I) \subseteq \mathcal{S}(G, t)$ by iterating over every vertex $v^* \in V \setminus I$ and every integer $d^* \in \{0, 1, \dots, n - 1\}$ as follows (whenever a candidate subset $X \subseteq V$ satisfies $|E(G[X])| \le t$, add $\mathrm{COMP}(X)$ to $\mathcal{N}(I)$):

- **Rule 0 ($d^* = 0$):** Try $X := (I \setminus N_G(v^*)) \cup \{v^*\}$.
- **Rule 1 ($1 \le d^* \le 4$):** Compute $K := \mathrm{core}_{d^*}(G[I \cup \{v^*\}])$. If $v^* \notin K$ or $|N_K(v^*)| < d^*$, skip this $d^*$. Otherwise:
  - Try $X := K$.
  - For every subset $P_0 \subseteq N_K(v^*)$ of size $|P_0| = d^*$:
    compute $K_1 := \mathrm{core}_{d^*}\bigl(G[K \setminus (N_K(v^*) \setminus P_0)]\bigr)$. If $v^* \notin K_1$, skip this $P_0$. Otherwise:
    - Try $X := K_1$.
    - For every single vertex $u \in K_1 \setminus \{v^*\}$: try $X := K_1 \setminus \{u\}$.
- **Rule 2 ($5 \le d^* \le n - 1$):** Compute $K := \mathrm{core}_{d^*}(G[I \cup \{v^*\}])$. If $v^* \notin K$ or $|N_K(v^*)| < d^*$, skip this $d^*$. Otherwise:
  - Try $X := K$.
  - *(Rule 2A — small deletion)* For every subset $D \subseteq K \setminus \{v^*\}$ of size $1 \le |D| \le 4$: try $X := K \setminus D$.
  - *(Rule 2B — balanced block deletion)* Let $r := d^* + 4$. List the vertices of $N_0 := N_K(v^*)$ in increasing order of vertex label as $w_0, w_1, \dots, w_{|N_0| - 1}$, and partition $N_0$ into $r$ pairwise disjoint blocks $B_0, B_1, \dots, B_{r - 1}$ by placing $w_i$ in $B_{i \bmod r}$ (so block sizes differ by at most $1$). For every $4$-element subset $\{i_1, i_2, i_3, i_4\} \subseteq \{0, 1, \dots, r - 1\}$, set $D := B_{i_1} \cup B_{i_2} \cup B_{i_3} \cup B_{i_4}$ and try $X := K \setminus D$.

### Lemma 4.2 (Main Proximity Lemma)
For every $I, I^* \in \mathcal{S}(G, t)$ with $I \neq I^*$, there exists $I' \in \mathcal{N}(I)$ such that
$$|I' \tilde{\cap} I^*| > |I \tilde{\cap} I^*|$$
with respect to the canonical ordering $\mathrm{Can}(I^*)$.

*Proof.*
Let $P := I \tilde{\cap} I^* = \{v_1, \dots, v_{j - 1}\}$ and $v^* := v_j \in I^* \setminus I$ be the first vertex of $\mathrm{Can}(I^*)$ not in $I$. Let $d^* := \deg_P(v^*) \in \{0, 1, \dots, n - 1\}$. By Definition 2.3:
- $|E(G[P \cup \{v^*\}])| \le t$;
- $G[P \cup \{v^*\}]$ has minimum degree at least $d^*$.

It suffices to show that at least one candidate subset $X$ tested by Definition 4.1 for this pair $(v^*, d^*)$ satisfies **both** $P \cup \{v^*\} \subseteq X$ and $|E(G[X])| \le t$: then $I' := \mathrm{COMP}(X) \in \mathcal{N}(I)$ satisfies $P \cup \{v^*\} \subseteq I'$ by Lemma 2.1(1), whence $|I' \tilde{\cap} I^*| \ge |P| + 1 > |P| = |I \tilde{\cap} I^*|$.

- **Case 0 ($d^* = 0$):** Then $P \cap N_G(v^*) = \emptyset$, so $P \cup \{v^*\} \subseteq X := (I \setminus N_G(v^*)) \cup \{v^*\}$. Since $v^*$ has no neighbors in $I \setminus N_G(v^*)$, $|E(G[X])| = |E(G[I \setminus N_G(v^*)])| \le |E(G[I])| \le t$. Rule 0 succeeds.

Now assume $d^* \ge 1$, and consider $K := \mathrm{core}_{d^*}(G[I \cup \{v^*\}])$. Since $P \cup \{v^*\} \subseteq I \cup \{v^*\}$ and $G[P \cup \{v^*\}]$ has minimum degree $\ge d^*$, Lemma 2.2(1) implies $P \cup \{v^*\} \subseteq K$. In particular $v^* \in K$, $P \cap N_G(v^*) \subseteq N_K(v^*)$, and $|N_K(v^*)| \ge d^*$, so Definition 4.1 does not skip $(v^*, d^*)$.

If $|E(G[K])| \le t$, then $X := K$ already satisfies both requirements. Assume henceforth that $|E(G[K])| > t$. Let $Q' := K \setminus (P \cup \{v^*\})$ and $a := |Q' \cap N_K(v^*)| \ge 0$. Since $K \setminus \{v^*\} = P \sqcup Q' \subseteq I$, we have $|N_K(v^*)| = d^* + a$ and $|E(G[K \setminus \{v^*\}])| \le |E(G[I])| \le t$, so the excess edge count satisfies
$$\Delta_K := |E(G[K])| - t = |E(G[K \setminus \{v^*\}])| + \deg_K(v^*) - t \le d^* + a.$$

- **Case 1 ($1 \le d^* \le 4$):** Rule 1 tests the exact subset $P_0 := P \cap N_K(v^*)$ of size $d^*$. Let $A := N_K(v^*) \setminus P_0 = Q' \cap N_K(v^*)$, and $K_1 := \mathrm{core}_{d^*}(G[K \setminus A])$. Because $A \cap (P \cup \{v^*\}) = \emptyset$, we have $P \cup \{v^*\} \subseteq K \setminus A$, and by Lemma 2.2(1) we retain $P \cup \{v^*\} \subseteq K_1$ (hence $v^* \in K_1$). Furthermore, $K_1 \setminus \{v^*\} \subseteq I$ and $N_{K_1}(v^*) = P_0$ has size $d^*$, so
  $$|E(G[K_1])| = |E(G[K_1 \setminus \{v^*\}])| + d^* \le t + d^*,$$
  meaning $\Delta_{K_1} := |E(G[K_1])| - t \le d^*$.
  - If $|E(G[K_1])| \le t$, Rule 1 succeeds with $X := K_1$.
  - If $|E(G[K_1])| > t$, then since $|E(G[P \cup \{v^*\}])| \le t$, the set $Q'' := K_1 \setminus (P \cup \{v^*\})$ is nonempty. Pick any single vertex $u \in Q''$. Because $G[K_1]$ has minimum degree $\ge d^*$, Lemma 3.1(1) gives $\mathrm{rem}_{K_1}(\{u\}) = \deg_{K_1}(u) \ge d^* \ge \Delta_{K_1}$. Thus $X := K_1 \setminus \{u\}$ satisfies $|E(G[X])| \le t$ and $P \cup \{v^*\} \subseteq X$, and Rule 1 tests $X$.

- **Case 2 ($d^* \ge 5$):** Write $N := |N_K(v^*)| = d^* + a$, so $\Delta_K \le N$.
  - **Subcase 2A ($N \le 4 d^* - 6$, i.e., $a \le 3 d^* - 6$):**
    - If $|Q'| \le 4$: since $|E(G[K])| > t \ge |E(G[P \cup \{v^*\}])|$, we have $1 \le |Q'| \le 4$. Taking $D := Q'$ yields $X := K \setminus D = P \cup \{v^*\}$ with $|E(G[X])| \le t$, tested by Rule 2A.
    - If $|Q'| > 4$: pick any subset $D \subseteq Q'$ of size $|D| = 4$. By Lemma 3.1(1),
      $$\mathrm{rem}_K(D) \ge 4 d^* - 6 \ge N \ge \Delta_K.$$
      Hence $X := K \setminus D$ satisfies $|E(G[X])| \le t$ and $P \cup \{v^*\} \subseteq X$, tested by Rule 2A.
  - **Subcase 2B ($N \ge 4 d^* - 5$, i.e., $a \ge 3 d^* - 5$):**
    Consider the partition of $N_0 = N_K(v^*)$ into $r := d^* + 4$ blocks $B_0, \dots, B_{r - 1}$ in Rule 2B. Write $N = q r + \rho$ with $q := \lfloor N / r \rfloor$ and $0 \le \rho \le r - 1 = d^* + 3$. Then exactly $\rho$ blocks have size $q + 1$, and $r - \rho$ blocks have size $q$.

    Call a block $B_i$ *clean* if $B_i \cap P = \emptyset$, and *dirty* otherwise. Because $|P \cap N_0| = d^*$, at most $d^*$ blocks are dirty, so at least $r - d^* = 4$ blocks are clean. Moreover, at most $d^*$ blocks of size $q + 1$ can be dirty, so at least $\max(0, \rho - d^*)$ clean blocks have size $q + 1$. Since $\rho - d^* \le 3 < 4$, we can select $4$ clean blocks $B_{i_1}, B_{i_2}, B_{i_3}, B_{i_4}$ including at least $\max(0, \rho - d^*)$ blocks of size $q + 1$. Set $D := B_{i_1} \cup B_{i_2} \cup B_{i_3} \cup B_{i_4}$. Then $D \subseteq Q' \cap N_0$ (so $P \cup \{v^*\} \subseteq K \setminus D$) and
    $$|D| \ge 4 q + \max(0, \rho - d^*).$$
    By Lemma 3.1(2), $\mathrm{rem}_K(D) \ge |D|(d^* + 1)/2$. To prove $\mathrm{rem}_K(D) \ge N \ge \Delta_K$, it suffices to show
    $$L - R := \bigl(4 q + \max(0, \rho - d^*)\bigr)(d^* + 1) - 2\bigl(q(d^* + 4) + \rho\bigr) \ge 0.$$
    First observe $N \ge 4 d^* - 5 \ge d^* + 4 = r$ (since $3 d^* \ge 9$), so $q \ge 1$.
    - **If $q \ge 2$:**
      - When $\rho \le d^*$: $L - R = 2 q (d^* - 2) - 2 \rho \ge 2 q (d^* - 2) - 2 d^* = 2(q - 1) d^* - 4 q \ge 10(q - 1) - 4 q = 6 q - 10 \ge 2 > 0$ (using $d^* \ge 5, q \ge 2$).
      - When $\rho > d^*$: write $\rho = d^* + c$ with $c \in \{1, 2, 3\}$. Then $\max(0, \rho - d^*) = c$ and $L - R = (4 q + c)(d^* + 1) - 2 q (d^* + 4) - 2(d^* + c) = (2 q + c - 2) d^* - 4 q - c$. Since $2 q + c - 2 \ge 3 > 0$ and $d^* \ge 5$, $L - R \ge 5(2 q + c - 2) - 4 q - c = 6 q + 4 c - 10 \ge 6 > 0$.
    - **If $q = 1$:** Then $4 d^* - 5 \le N \le 2 r - 1 = 2 d^* + 7$, forcing $2 d^* \le 12$, i.e., $d^* \in \{5, 6\}$, leaving exactly four pairs $(d^*, N)$:
      - $(d^*, N) = (5, 15)$ ($r = 9, \rho = 6$): $|D| \ge 4 + (6 - 5) = 5$, and $5 \cdot 6 = 30 = 2 \cdot 15$.
      - $(d^*, N) = (5, 16)$ ($r = 9, \rho = 7$): $|D| \ge 4 + (7 - 5) = 6$, and $6 \cdot 6 = 36 > 2 \cdot 16$.
      - $(d^*, N) = (5, 17)$ ($r = 9, \rho = 8$): $|D| \ge 4 + (8 - 5) = 7$, and $7 \cdot 6 = 42 > 2 \cdot 17$.
      - $(d^*, N) = (6, 19)$ ($r = 10, \rho = 9$): $|D| \ge 4 + (9 - 6) = 7$, and $7 \cdot 7 = 49 > 2 \cdot 19$.

    In every case $\mathrm{rem}_K(D) \ge N \ge \Delta_K$, so $X := K \setminus D$ satisfies $|E(G[X])| \le t$ and $P \cup \{v^*\} \subseteq X$, and Rule 2B tests $X$. $\blacksquare$

---

## 5. The Algorithm and Proofs of Theorem 1, Corollary 2, and Corollary 3

### Algorithm `EnumFairlyIndependent(G, t)`

Represent each subset $I \subseteq \{1, \dots, n\}$ by its characteristic bitvector $\mathbf{1}_I \in \{0, 1\}^n$. Maintain:
- a binary trie `Visited` of depth $n$ supporting deterministic $O(n)$ worst-case membership query and insertion;
- a FIFO queue `Queue`.

1. If $n = 0$: output $\emptyset$ and terminate.
2. Compute $I_0 := \mathrm{COMP}(\emptyset)$, insert $I_0$ into `Visited`, and push $I_0$ onto `Queue`.
3. While `Queue` is nonempty:
   - Pop $I$ from `Queue` and **output $I$**.
   - Generate each candidate $X$ prescribed by Definition 4.1 for $I$. For each $X$, if $|E(G[X])| \le t$:
     - Compute $I' := \mathrm{COMP}(X)$.
     - If $I' \notin \mathrm{Visited}$, insert $I'$ into `Visited` and push $I'$ onto `Queue`.

### Proof of Theorem 1

- **Soundness:** By Lemma 2.1(1), $I_0 \in \mathcal{S}(G, t)$ and every $I'$ inserted into `Queue` belongs to $\mathcal{S}(G, t)$.
- **No duplicates:** A solution $I$ is pushed onto `Queue` only when it is newly inserted into `Visited`, and output only when popped from `Queue`. Hence every $I \in \mathcal{S}(G, t)$ is output at most once.
- **Completeness:** Fix any target $I^* \in \mathcal{S}(G, t)$. We show by induction on $h := |I^*| - |I \tilde{\cap} I^*| \in \{0, 1, \dots, |I^*|\}$ that whenever a solution $I \in \mathcal{S}(G, t)$ is visited, $I^*$ is reachable from $I$ in the directed solution graph $(\mathcal{S}(G, t), \mathcal{N})$. For $h = 0$, $I \tilde{\cap} I^* = I^*$ implies $I = I^*$. For $h \ge 1$, Lemma 4.2 supplies $I' \in \mathcal{N}(I)$ with $|I' \tilde{\cap} I^*| > |I \tilde{\cap} I^*|$, strictly reducing $h$. Since $I_0$ is visited, every $I^* \in \mathcal{S}(G, t)$ is reachable from $I_0$ in at most $|I^*| \le n$ steps, hence is inserted into `Queue`, popped, and output.
- **Worst-case delay $O\bigl(n^6 (n + m)\bigr)$:**
  - *Before the first output:* Step 2 runs $\mathrm{COMP}(\emptyset)$ in $O(n + m)$ time and inserts $I_0$ into `Visited` in $O(n)$ time, then Step 3 immediately pops and outputs $I_0$: total $O(n + m)$ time.
  - *Between any two consecutive outputs, and after the last output until termination:* Every pop of `Queue` outputs one new solution immediately, followed by one execution of the neighbor-generation loop for $I$, followed immediately by either the next pop (and output) or termination (if `Queue` is empty). We bound the work of one execution of the neighbor-generation loop for $I$:
    - For each candidate $X$, testing $|E(G[X])| \le t$, computing $I' := \mathrm{COMP}(X)$ (Lemma 2.1(2)), and querying/inserting $I'$ in `Visited` ($O(n)$) take $O(n + m)$ total time.
    - **Rule 0 ($d^* = 0$):** At most $n$ values of $v^*$, each taking $O(n + m)$ time: total $O(n(n + m))$.
    - **Rule 1 ($1 \le d^* \le 4$):** For each $v^* \in V \setminus I$ ($\le n$) and each $d^* \in \{1, 2, 3, 4\}$, computing $K$ takes $O(n + m)$ (Lemma 2.2(2)). There are at most $\binom{n}{d^*} \le n^4$ subsets $P_0$; for each $P_0$, computing $K_1$ takes $O(n + m)$ and testing $K_1$ plus at most $n$ single-vertex deletions $K_1 \setminus \{u\}$ takes $O(n(n + m))$. Total across all $v^*$ and $d^* \in \{1, 2, 3, 4\}$: $O\bigl(n \cdot n^4 \cdot n(n + m)\bigr) = O\bigl(n^6(n + m)\bigr)$.
    - **Rule 2 ($5 \le d^* \le n - 1$):** For each $v^* \in V \setminus I$ ($\le n$) and each $d^* \in \{5, \dots, n - 1\}$ ($\le n$), computing $K$ takes $O(n + m)$ (Lemma 2.2(2)). Rule 2A tests at most $\sum_{k=1}^4 \binom{n}{k} = O(n^4)$ subsets $D$, and Rule 2B tests $\binom{d^* + 4}{4} \le \binom{n + 3}{4} = O(n^4)$ $4$-tuples of blocks. Total across all $(v^*, d^*)$: $O\bigl(n \cdot n \cdot n^4 \cdot (n + m)\bigr) = O\bigl(n^6(n + m)\bigr)$.
  Summing all three rules, every iteration of Step 3 runs in $O\bigl(n^6 (n + m)\bigr)$ worst-case time. $\blacksquare$

### Proof of Corollaries 2 and 3

- **Corollary 2 (Minimal $k$-edge-covers):** For any $C \subseteq V$, the number of edges of $G$ covered by $C$ is $m - |E(G[V \setminus C])|$. Thus $C$ covers at least $k$ edges iff $|E(G[V \setminus C])| \le m - k$, and $C$ is inclusion-minimal with this property iff $I := V \setminus C \in \mathcal{S}(G, m - k)$. Running `EnumFairlyIndependent(G, m - k)` and printing $V \setminus I$ at each output step enumerates all minimal $k$-edge-covers without duplication in worst-case delay $O\bigl(n^6 (n + m)\bigr)$.
- **Corollary 3 (Maximal $t$-defective cliques):** Given $H = (V, E_H)$ and $t \ge 0$, construct the complement graph $\overline{H} = (V, \overline{E}_H)$ in $O(n^2)$ time (pre-first delay remains $O(n^2)$). A subset $I \subseteq V$ is a maximal $t$-defective clique of $H$ iff $I \in \mathcal{S}(\overline{H}, t)$. Running `EnumFairlyIndependent(\overline{H}, t)` enumerates all maximal $t$-defective cliques of $H$ without duplication with worst-case delay $O\bigl(n^6(n + |\overline{E}_H|)\bigr) = O(n^8)$. $\blacksquare$
