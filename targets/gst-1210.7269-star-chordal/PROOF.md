# Complete Complexity Classification of Star $k$-Coloring and Star $k$-Choosability on Chordal and Chordal $K_{k+2}$-Free Graphs

*Resolves Problem 1 (Section 8) of Marina Groshaus, Francisco J. Soulignac, and Pablo Terlisky, "The star and biclique coloring and choosability problems", `arXiv:1210.7269v2` (Nov 17, 2012).*

---

## Definitions and Main Result

Let $G = (V, E)$ be a simple undirected finite graph with $n = |V|$ and $m = |E|$. Write $N_G(v)$ and $N_G[v] = N_G(v) \cup \{v\}$ for the open and closed neighborhoods of $v \in V$. A subset $S \subseteq V$ is a *star* if $|S| \ge 2$ and $G[S] \cong K_{1, r}$ for some $r \ge 1$. A *maximal star* is an inclusion-maximal star; denote by $\mathcal{MS}(G)$ the family of maximal stars of $G$. Two adjacent vertices $u, v \in V$ are *(true) twins* if $N_G[u] = N_G[v]$.

A coloring $\rho : V \to \mathbb{N}$ is a *star coloring* of $G$ if $|\rho(S)| \ge 2$ for every $S \in \mathcal{MS}(G)$. For a positive integer $k$:
- **Star $k$-coloring** asks whether $G$ admits a star coloring $\rho : V \to \{1, \dots, k\}$.
- **Star $k$-choosability** asks whether for every $k$-list assignment $L : V \to \binom{\mathbb{N}}{k}$, $G$ admits a star coloring $\rho$ with $\rho(v) \in L(v)$ for all $v \in V$.

(Following `arXiv:1210.7269v2`, these are parameterized by fixed $k \in \mathbb{N}$; our upper bounds for chordal graphs also hold when $k$ is part of the input, and our algorithms for chordal $K_{k+2}$-free graphs work for both connected and disconnected graphs by processing components independently.)

Recall that a graph is *chordal* if every cycle of length at least $4$ has a chord; equivalently, $G$ admits a perfect elimination ordering (PEO) and a clique tree $T$ whose bags are the maximal cliques of $G$.

> **Main Theorem.** For every fixed integer $k \ge 2$:
> 1. **Star $k$-coloring** on chordal graphs is **$\mathsf{NP}$-complete**.
> 2. **Star $k$-choosability** on chordal graphs is **$\Pi_2^p$-complete**.
> 3. **Star $k$-coloring** on chordal $K_{k+2}$-free graphs is in **$\mathsf{P}$** (linear time $O_k(n)$).
> 4. **Star $k$-choosability** on chordal $K_{k+2}$-free graphs is in **$\mathsf{P}$** (linear time $O_k(n)$).
>
> Moreover, for $k = 1$, both problems are equivalent to $E(G) = \emptyset$ and are decidable in $O(n + m)$ time. (For $k = 0$, only the empty graph is a yes-instance.)

*Scope note:* Part 1–2 hold even with $k$ given as part of the input for membership ($\mathsf{NP}$ and $\Pi_2^p$), and hardness holds for every fixed $k \ge 2$ on connected split graphs (`arXiv:1210.7269v2`, Theorems `thm:splitnpc` and `thm:split stchose`). Parts 3–4 hold for every fixed $k \ge 2$ (linear time $f(k) \cdot n$, with $f(k)$ elementary in $k$ — triple-exponential for Part 4 and double-exponential for Part 3); the complexity of chordal $K_{k+2}$-free graphs when $k$ is part of the input is not addressed here.

---

## Part 1 & Part 2: Chordal Graphs ($\mathsf{NP}$-Complete and $\Pi_2^p$-Complete)

### Lemma 1 (Exact Characterization of Monochromatic Maximal Stars)

Let $G = (V, E)$ be any simple graph and $\rho : V \to \mathbb{N}$ be any coloring of $G$. For each $v \in V$, define
$$A_v(\rho) := \bigl\{\, u \in N_G(v) \;\big|\; \rho(u) = \rho(v) \;\text{ and }\; N_G[v] \not\subseteq N_G[u] \,\bigr\}.$$
Then $\rho$ is **not** a star coloring of $G$ if and only if at least one of the following holds:
1. *(True-twin edge)* There exists an edge $uv \in E$ with $N_G[u] = N_G[v]$ and $\rho(u) = \rho(v)$.
2. *(Star of size $\ge 3$)* There exists a vertex $v \in V$ with $N_G(v) \ne \emptyset$ such that the induced subgraph $H_v := G[N_G(v)]$ contains an independent dominating set (equivalently, maximal independent set) $I$ with $I \subseteq A_v(\rho)$.

**Proof.**
*($\Rightarrow$)* Suppose $S \in \mathcal{MS}(G)$ is monochromatic under $\rho$.
- If $|S| = 2$, say $S = \{u, v\}$ with $uv \in E$, then $\rho(u) = \rho(v)$. If there were $w \in N_G[u] \setminus N_G[v]$, then $w \notin \{u, v\}$ is adjacent to $u$ and not $v$, so $S \cup \{w\} \cong K_{1,2}$ is a strictly larger star, contradicting maximality of $S$. By symmetry $N_G[u] = N_G[v]$, giving condition (1).
- If $|S| \ge 3$, then $S$ has a unique center $v \in S$ and a leaf set $I := S \setminus \{v\} \subseteq N_G(v)$ with $|I| \ge 2$ that is independent in $G$ (hence in $H_v$). Since $S$ is monochromatic, $\rho(u) = \rho(v)$ for all $u \in I$. For each $u \in I$, pick a distinct $u' \in I \setminus \{u\}$; since $I$ is independent, $u' \in N_G(v) \setminus N_G[u]$, so $N_G[v] \not\subseteq N_G[u]$. Thus $I \subseteq A_v(\rho)$. Finally, if some $w \in N_G(v) \setminus I$ had no neighbor in $I$, then $S \cup \{w\} \cong K_{1, |I|+1}$ would be a strictly larger star, contradicting maximality of $S$. Hence $I$ dominates $N_G(v) \setminus I$, so $I$ is an independent dominating set of $H_v$ contained in $A_v(\rho)$, giving condition (2).

*($\Leftarrow$)*
- If (1) holds for an edge $uv$ with $N_G[u] = N_G[v]$ and $\rho(u) = \rho(v)$, any vertex $w \in V \setminus \{u, v\}$ is either adjacent to both $u, v$ (forming a triangle, not a star) or adjacent to neither (disconnected, not a star). Thus $\{u, v\} \in \mathcal{MS}(G)$ is monochromatic.
- If (2) holds for $v \in V$ and an independent dominating set $I \subseteq A_v(\rho)$ of $H_v$, note first that $I \ne \emptyset$: Wait — if $N_G(v) = \emptyset$, then $v$ is isolated and $H_v$ is the empty graph, for which $\emptyset$ is vacuously an independent dominating set! Therefore we **explicitly require $N_G(v) \ne \emptyset$** (equivalently, $I \ne \emptyset$, which holds automatically whenever $N_G(v) \ne \emptyset$). With this convention, let $I \subseteq A_v(\rho)$ be a nonempty independent dominating set of $H_v$. Then $|I| \ge 2$: if $I = \{u\}$ were a singleton, then $I$ dominating $H_v$ would give $N_G(v) \setminus \{u\} \subseteq N_G(u)$ and hence $N_G[v] \subseteq N_G[u]$, contradicting $u \in A_v(\rho)$. Therefore $S := \{v\} \cup I$ satisfies $G[S] \cong K_{1, |I|}$ with $|I| \ge 2$ and is monochromatic since $I \subseteq A_v(\rho)$. To check maximality of $S$: any $w \in N_G(v) \setminus I$ has a neighbor in $I$ (as $I$ dominates $H_v$), so $G[S \cup \{w\}]$ contains a triangle and is not a star; any $w \in V \setminus N_G[v]$ is non-adjacent to $v$ and could only extend $S$ if $w$ were the center of a star containing $S$, impossible because $|I| \ge 2$ and $v$ is adjacent to all of $I$ (so if $w$ is adjacent to any $u \in I$, then $w$ has degree $\ge 1$ while $v$ has degree $\ge 2$ in $G[S \cup \{w\}]$, violating that every vertex in $K_{1, r}$ with $r \ge 2$ except the center has degree $1$). Hence $S \in \mathcal{MS}(G)$ is monochromatic. $\square$

*(Correction noted cleanly during proof: condition (2) requires $N_G(v) \ne \emptyset$, equivalently $I \ne \emptyset$, to exclude isolated vertices whose empty neighborhood is vacuously dominated by $\emptyset$.)*

### Theorem 1 (Star Coloring Verification on Chordal Graphs is in $\mathsf{P}$)

Given a chordal graph $G = (V, E)$ and a coloring $\rho : V \to \mathbb{N}$, deciding whether $\rho$ is a star coloring of $G$ is solvable in polynomial time (in fact $O(n(n + m))$ time).

**Proof.**
Condition (1) of Lemma 1 is checked directly in $O(n^2)$ time (or $O(n + m)$ time via bucket-sorting closed neighborhoods) by comparing $N_G[u]$ and $N_G[v]$ for every edge $uv \in E$ with $\rho(u) = \rho(v)$.

For condition (2), iterate over every vertex $v \in V$ with $N_G(v) \ne \emptyset$ and compute $A_v(\rho)$ in $O(n + m)$ time. Since $G$ is chordal and chordality is hereditary on induced subgraphs, $H_v = G[N_G(v)]$ is chordal. Assign binary vertex weights $w : N_G(v) \to \{0, 1\}$ by
$$w(u) := \begin{cases} 0 & \text{if } u \in A_v(\rho), \\ 1 & \text{if } u \in N_G(v) \setminus A_v(\rho). \end{cases}$$
Every independent dominating set $I$ of $H_v$ has weight $w(I) = |I \setminus A_v(\rho)| \ge 0$, with $w(I) = 0$ if and only if $I \subseteq A_v(\rho)$. Since $H_v$ is chordal and $N_G(v) \ne \emptyset$, by Farber's linear-time algorithm for minimum-weight independent dominating set on chordal graphs with $\{0, 1\}$ vertex weights (M. Farber, *Oper. Res. Lett.* 1(4):134–138, 1982; also cited and applied to `Ext IS`/`Ext VC` in Casel–Fernau–Khosravian Ghadikolaei–Monnot–Sikora, *CIAC 2019*, Remark 12 & Corollary 13), the minimum weight $w^*(H_v) = \min\{w(I) \mid I \text{ is an IDS of } H_v\}$ is computable in $O(|V(H_v)| + |E(H_v)|) = O(n + m)$ time. (Note: any chordal graph $H_v$ with $N_G(v) \ne \emptyset$ admits at least one independent dominating set — e.g., any maximal independent set — and every independent dominating set of a nonempty graph is nonempty.) Thus $H_v$ contains a nonempty independent dominating set $I \subseteq A_v(\rho)$ iff $w^*(H_v) = 0$. Checking all $v \in V$ takes total time $O(n(n + m))$. $\square$

### Corollary 1 (Parts 1 & 2 of Main Theorem)

For every fixed integer $k \ge 2$:
1. **Star $k$-coloring** on chordal graphs is $\mathsf{NP}$-complete.
   - *Membership in $\mathsf{NP}$:* Guess a coloring $\rho : V \to \{1, \dots, k\}$ and verify in polynomial time via Theorem 1 that $\rho$ is a star coloring. (This holds even if $k$ is part of the input, replacing $k$ by $\min(k, n)$.)
   - *$\mathsf{NP}$-hardness:* Every split graph is chordal, and by Theorem `thm:splitnpc` of `arXiv:1210.7269v2`, star $k$-coloring restricted to (connected) split graphs is $\mathsf{NP}$-complete for every fixed $k \ge 2$.
2. **Star $k$-choosability** on chordal graphs is $\Pi_2^p$-complete.
   - *Membership in $\Pi_2^p$:* A graph $G$ is star $k$-choosable if and only if for every $k$-list assignment $L : V \to \binom{\{1, \dots, kn\}}{k}$, there exists an $L$-coloring $\rho$ of $G$ such that $\rho$ is a star coloring of $G$. (By relabeling the at most $kn$ colors appearing across $\bigcup_{v \in V} L(v)$, restricting the color universe to $\{1, \dots, kn\}$ is without loss of generality, so $L$ and $\rho$ have polynomial encoding size $O(kn \log(kn))$.) By Theorem 1, the inner predicate "$\rho(v) \in L(v)\;\forall v \in V$ and $\rho$ is a star coloring of $G$" is decidable in polynomial time. Hence the problem lies in $\Pi_2^p$. (Again, this holds even if $k$ is part of the input, replacing $k$ by $\min(k, n)$.)
   - *$\Pi_2^p$-hardness:* Every split graph is chordal, and by Theorem `thm:split stchose` of `arXiv:1210.7269v2`, star $k$-choosability restricted to (connected) split graphs is $\Pi_2^p$-complete for every fixed $k \ge 2$. $\square$

*(Observation: checking $k = 1$, a graph $G$ admits a star $1$-coloring iff it has no maximal star, iff it has no edge, since every edge extends to at least one maximal star. The same holds for star $1$-choosability by taking constant lists $L(v) = \{1\}$. Thus $k = 1$ is in $O(n + m)$ time.)*

---

## Part 3 & Part 4: Chordal $K_{k+2}$-Free Graphs (Linear Time $O_k(n)$)

Fix an integer $k \ge 2$, and let $G = (V, E)$ be a chordal $K_{k+2}$-free graph on $n$ vertices.

### Lemma 2 (Nice Clique Tree Decomposition of Width $\le k$)

Every chordal $K_{k+2}$-free graph $G$ has $\omega(G) \le k + 1$ and admits a rooted *nice clique-tree decomposition* $(T, \{B_t\}_{t \in V(T)})$ with $|V(T)| = O(n)$ computable in linear time $O(n + m) = O_k(n)$ such that:
1. Every bag $B_t \subseteq V$ is a **clique** of $G$ with $|B_t| \le k + 1$.
2. Every edge $uv \in E$ is contained in at least one bag $B_t$, and for every $v \in V$ the set $\{t \in V(T) \mid v \in B_t\}$ induces a connected nonempty subtree of $T$.
3. The root $r$ satisfies $B_r = \emptyset$, and every node $t \in V(T)$ is of one of four types:
   - **Leaf:** no children, $B_t = \emptyset$.
   - **Introduce($x$):** one child $c$, $B_t = B_c \cup \{x\}$ with $x \notin B_c$.
   - **Forget($x$):** one child $c$, $B_t = B_c \setminus \{x\}$ with $x \in B_c$.
   - **Join:** two children $c_1, c_2$, $B_t = B_{c_1} = B_{c_2}$.

**Proof.**
Compute a perfect elimination ordering and a clique tree $T_0$ of $G$ in $O(n + m)$ time (Rose–Tarjan–Lueker 1976; Blair–Peyton 1993). Every bag of $T_0$ is a maximal clique of $G$, hence has size $\le \omega(G) \le k + 1$. In particular $m \le \binom{k+1}{2} n = O_k(n)$ and $|V(T_0)| \le n$. Transform $T_0$ into a rooted binary tree $T$ with empty root bag by standard steps: between every child bag $K_c$ and parent bag $K_p$ insert a chain of forget nodes down to $S = K_c \cap K_p$ followed by introduce nodes up to $K_p$; replace a node of degree $d > 2$ with a binary chain of join nodes on identical copies of $K_p$; and add a chain of forget nodes above the root bag down to $\emptyset$. Every bag produced is a subset of some maximal clique of $G$, hence is a clique of size $\le k + 1$. Property (2) is preserved by every step. Each edge of $T_0$ adds at most $2(k + 1)$ nodes and binarizing adds at most $|V(T_0)|$ join nodes, giving $|V(T)| = O(kn) = O_k(n)$ in $O_k(n)$ time. $\square$

For each node $t \in V(T)$, let $V_t := \bigcup_{s \in T_t} B_s$ be the vertices appearing in the subtree $T_t$ rooted at $t$. For every $v \in B_t$, define its *internal open neighborhood*
$$L_{\mathrm{in}}^t(v) := (N_G(v) \cap V_t) \setminus B_t.$$
Recall the separation property of tree decompositions: there are **no edges** between $V_t \setminus B_t$ and $V \setminus V_t$; at an Introduce($x$) node, $x$ has no neighbors in $V_c \setminus B_c$; at a Forget($x$) node, $N_G(x) \subseteq V_c$; and at a Join node with children $c_1, c_2$, $V_{c_1} \cap V_{c_2} = B_t$ with no edges between $V_{c_1} \setminus B_t$ and $V_{c_2} \setminus B_t$.

### Static True-Twin Preprocessing

In $O_k(n)$ time, compute the set $E_{\mathrm{tw}} := \{uv \in E \mid N_G[u] = N_G[v]\}$ of all true-twin edges of $G$ (since $\Delta$? Wait: two true twins have identical closed neighborhoods, so they lie in the exact same maximal cliques — check pairs $u, v$ sharing a bag $B_t$ and compare their adjacency lists, total time $O(\sum_{t} |B_t|^2 \cdot \text{deg})$ — wait, a vertex can have high degree, so instead hash/radix-sort the sorted closed-neighborhood adjacency lists $N_G[u]$ across all $u \in V$ in time $O(\sum_{u \in V} |N_G[u]|) = O(n + m) = O_k(n)$!). Any star coloring must satisfy $\rho(u) \ne \rho(v)$ for every $uv \in E_{\mathrm{tw}}$. Call a coloring $\rho : V_t \to \mathbb{N}$ *$t$-valid* if:
- $\rho(u) \ne \rho(v)$ for every $uv \in E_{\mathrm{tw}}$ with $u, v \in V_t$, and
- no vertex $u \in V_t \setminus B_t$ is the center of a monochromatic maximal star $S \in \mathcal{MS}(G)$ of size $|S| \ge 3$.

Since $B_r = \emptyset$, a coloring $\rho : V \to \mathbb{N}$ is $r$-valid if and only if it is a star coloring of $G$.

### Exact Boundary Signature

Fix a node $t \in V(T)$ and a $t$-valid coloring $\rho : V_t \to \mathbb{N}$. Define its *signature* $\sigma_t(\rho) = (\rho|_{B_t},\, (\delta_1^t(v),\, \delta_2^t(v),\, h^t(v))_{v \in B_t})$ where for each $v \in B_t$:
- $\delta_1^t(v) \subseteq 2^{B_t \setminus \{v\}}$ is the family of all subsets $D \subseteq B_t \setminus \{v\}$ for which there exists a **size-$1$** independent dominating set $I \subseteq L_{\mathrm{in}}^t(v)$ of $G[L_{\mathrm{in}}^t(v)]$ with $\rho(I) = \{\rho(v)\}$ and $N_G(I) \cap (B_t \setminus \{v\}) = D$.
- $\delta_2^t(v) \subseteq 2^{B_t \setminus \{v\}}$ is the family of all subsets $D \subseteq B_t \setminus \{v\}$ for which there exists an independent dominating set $I \subseteq L_{\mathrm{in}}^t(v)$ of $G[L_{\mathrm{in}}^t(v)]$ with **$|I| \ge 2$**, $\rho(I) = \{\rho(v)\}$, and $N_G(I) \cap (B_t \setminus \{v\}) = D$.
- $h^t(v) : B_t \setminus \{v\} \to \{0, 1\}$ is defined by $h^t(v)(w) = 1$ iff there exists an independent dominating set $I$ of $G[L_{\mathrm{in}}^t(v) \setminus N_G(w)]$ with $I \subseteq \{u \in L_{\mathrm{in}}^t(v) \setminus N_G(w) \mid \rho(u) = \rho(v)\}$ (with $h^t(v)(w) = 1$ vacuously when $L_{\mathrm{in}}^t(v) \setminus N_G(w) = \emptyset$, witnessed by $I = \emptyset$).

*(Static empty bits:* note that $e^t(v) := \mathbf{1}[L_{\mathrm{in}}^t(v) = \emptyset]$ and $r^t(v, w) := \mathbf{1}[L_{\mathrm{in}}^t(v) \setminus N_G(w) = \emptyset]$ depend only on $G$ and $T$, NOT on $\rho$, and are precomputed for all nodes $t \in V(T)$ in $O_k(n)$ time!)*
*(Correction/precision check on $r^t(v, w)$ and $e^t(v)$: a vertex $v$ can have high degree, so computing $L_{\mathrm{in}}^t(v)$ naively over all $t$ where $v \in B_t$ could take $O(n^2)$ if done from scratch — instead, compute $e^t(v)$ and $r^t(v, w)$ **bottom-up** in $O_k(1)$ time per node $t$:*
- *Leaf:* $e^t(v)$ absent.
- *Introduce($x$):* $e^t(x) = 1$, $r^t(x, w) = 1$; for $v \in B_c$, $e^t(v) = e^c(v)$, $r^t(v, x) = e^c(v)$, $r^t(v, w) = r^c(v, w)$.
- *Forget($x$):* for $v \in B_t$, $e^t(v) = 0$ (since $x \in L_{\mathrm{in}}^t(v)$ as $B_c$ is a clique!), and $r^t(v, w) = r^c(v, w)$ (since $x \in N_G(w)$ as $B_c$ is a clique!).
- *Join:* $e^t(v) = e^{c_1}(v) \land e^{c_2}(v)$, and $r^t(v, w) = r^{c_1}(v, w) \land r^{c_2}(v, w)$.
*Total time for ALL static bits across ALL $O_k(n)$ nodes: **$O(k^2 n) = O_k(n)$**!)*

For any list assignment $L : V_t \to \binom{\mathbb{N}}{k}$, define the *signature set*
$$\mathcal{F}_t(L) := \bigl\{\, \sigma_t(\rho) \;\big|\; \rho \text{ is a } t\text{-valid } L\text{-coloring of } V_t \,\bigr\}.$$

### Lemma 3 (Exact Recurrence for $\mathcal{F}_t(L)$)

Let $L : V \to \binom{\mathbb{N}}{k}$ be any $k$-list assignment. Then $\mathcal{F}_t(L|_{V_t})$ is determined exactly from the child signature sets by the following local operators (denoted $\mathrm{Intro}_x(\mathcal{F}_c, L(x))$, $\mathrm{Forget}_x(\mathcal{F}_c)$, and $\mathrm{Join}(\mathcal{F}_{c_1}, \mathcal{F}_{c_2})$):

1. **Leaf ($B_t = \emptyset$):** $\mathcal{F}_t(\emptyset) = \{(\emptyset, \emptyset)\}$.

2. **Introduce($x$) ($B_t = B_c \cup \{x\}$, child $c$):**
   For each $\sigma = (\rho_c, (\delta_1^c, \delta_2^c, h^c)) \in \mathcal{F}_c(L|_{V_c})$ and each color $\gamma \in L(x)$ such that $\gamma \ne \rho_c(u)$ for every $u \in B_c$ with $xu \in E_{\mathrm{tw}}$, emit $\sigma'$ with $\rho_t = \rho_c \cup \{x \mapsto \gamma\}$ and:
   - For $v = x$: since $L_{\mathrm{in}}^t(x) = \emptyset$, $\delta_1^t(x) = \delta_2^t(x) = \emptyset$ and $h^t(x)(w) = 1$ for all $w \in B_c$.
   - For $v \in B_c$: since $x$ has no neighbors in $V_c \setminus B_c$, $L_{\mathrm{in}}^t(v) = L_{\mathrm{in}}^c(v)$ and $N_G(L_{\mathrm{in}}^t(v)) \cap \{x\} = \emptyset$. Hence $\delta_1^t(v) = \delta_1^c(v)$, $\delta_2^t(v) = \delta_2^c(v)$, $h^t(v)(w) = h^c(v)(w)$ for $w \in B_c \setminus \{v\}$, and
     $$h^t(v)(x) = \mathbf{1}\bigl[\, e^c(v) = 1 \;\lor\; \delta_1^c(v) \ne \emptyset \;\lor\; \delta_2^c(v) \ne \emptyset \,\bigr].$$

   *Exactness:* Every $t$-valid coloring $\rho$ of $V_t$ restricts to a $c$-valid coloring $\rho|_{V_c}$ (since $V_c \setminus B_c = V_t \setminus B_t$ and $x$ has no neighbors there) and avoids true-twin clashes between $x$ and $B_c$; conversely, any such extension is $t$-valid. For $v \in B_c$, $L_{\mathrm{in}}^t(v) \setminus N_G(x) = L_{\mathrm{in}}^c(v)$, which admits a $\rho(v)$-colored IDS iff $L_{\mathrm{in}}^c(v) = \emptyset$ or it admits an IDS of size $1$ or $\ge 2$. $\square$

3. **Forget($x$) ($B_t = B_c \setminus \{x\}$, child $c$):**
   Keep only those $\sigma = (\rho_c, (\delta_1^c, \delta_2^c, h^c)) \in \mathcal{F}_c(L|_{V_c})$ that satisfy **both** validity checks at $x$:
   - **(F1)** For every $w \in B_t$ with $\rho_c(w) = \rho_c(x)$, we do **not** have $\bigl(r^c(x, w) = 0 \;\land\; h^c(x)(w) = 1\bigr)$.
   - **(F2)** $B_t \notin \delta_2^c(x)$.

   For each surviving $\sigma$, emit $\sigma'$ with $\rho_t = \rho_c|_{B_t}$ and, for each $v \in B_t$:
   - $h^t(v)(w) = h^c(v)(w)$ for all $w \in B_t \setminus \{v\}$.
   - Start with
     $$\delta_s^t(v) := \bigl\{\, D \setminus \{x\} \;\big|\; D \in \delta_s^c(v),\; x \in D \,\bigr\} \qquad (s \in \{1, 2\}).$$
   - If $\rho_c(v) = \rho_c(x)$ and $h^c(v)(x) = 1$: add $B_t \setminus \{v\}$ to $\delta_1^t(v)$ if $r^c(v, x) = 1$, or add $B_t \setminus \{v\}$ to $\delta_2^t(v)$ if $r^c(v, x) = 0$.

   *Exactness:*
   - *Validity at $x$:* Since $N_G(x) \subseteq V_c$ and $B_c$ is a clique, any independent set $I \subseteq N_G(x)$ with $|I| \ge 2$ satisfies $|I \cap B_t| \le 1$.
     - If $I \cap B_t = \{w\}$ (forcing $\rho_c(w) = \rho_c(x)$), then $I = \{w\} \cup I'$ with $I' \subseteq L_{\mathrm{in}}^c(x) \setminus N_G(w)$ (since $B_t$ is a clique, $w$ dominates all of $B_t \setminus \{w\}$). Moreover $|I| \ge 2 \iff I' \ne \emptyset \iff L_{\mathrm{in}}^c(x) \setminus N_G(w) \ne \emptyset \iff r^c(x, w) = 0$ (as any IDS of a nonempty graph is nonempty). And $I$ is a $\rho_c(x)$-colored IDS of $G[N_G(x)]$ iff $I'$ is a $\rho_c(x)$-colored IDS of $G[L_{\mathrm{in}}^c(x) \setminus N_G(w)]$. Thus such an $I$ exists iff (F1) fails.
     - If $I \cap B_t = \emptyset$, then $I \subseteq L_{\mathrm{in}}^c(x)$ with $|I| \ge 2$ is a $\rho_c(x)$-colored IDS of $G[N_G(x)]$ iff $I$ is a $\rho_c(x)$-colored IDS of $G[L_{\mathrm{in}}^c(x)]$ and $N_G(I) \cap B_t = B_t$, iff $B_t \in \delta_2^c(x)$, i.e., iff (F2) fails.
     *(Note: a singleton $I = \{y\}$ with $y \in L_{\mathrm{in}}^c(x)$ dominating $N_G(x)$ gives $N_G[x] \subseteq N_G[y]$; if equality holds then $xy \in E_{\mathrm{tw}}$ is already forbidden, and if strict inclusion holds then $\{x, y\}$ is not a maximal star. So ignoring $\delta_1^c(x)$ in (F2) is exact!)*
   - *Updates for $v \in B_t$:* Since $B_c$ is a clique, $x \in N_G(v)$ and $L_{\mathrm{in}}^t(v) = L_{\mathrm{in}}^c(v) \cup \{x\}$.
     - For any $w \in B_t \setminus \{v\}$, since $B_c$ is a clique we have $xw \in E$, so $x \in N_G(w)$ and $L_{\mathrm{in}}^t(v) \setminus N_G(w) = L_{\mathrm{in}}^c(v) \setminus N_G(w)$; hence $h^t(v)(w) = h^c(v)(w)$.
     - For an IDS $I \subseteq L_{\mathrm{in}}^t(v)$ of $G[L_{\mathrm{in}}^t(v)]$ with $\rho_c(I) = \{\rho_c(v)\}$:
       - If $x \notin I$, then $I$ is a $\rho_c(v)$-colored IDS of $G[L_{\mathrm{in}}^c(v)]$ that dominates $x$ (i.e., $x \in N_G(I) \cap (B_c \setminus \{v\})$), with the same size class $s \in \{1, 2\}$ and boundary domination set $D \setminus \{x\}$.
       - If $x \in I$ (possible iff $\rho_c(x) = \rho_c(v)$), then since $B_c$ is a clique, $x$ dominates all of $B_t \setminus \{v\}$, so $N_G(I) \cap (B_t \setminus \{v\}) = B_t \setminus \{v\}$; and $I' := I \setminus \{x\}$ must be a $\rho_c(v)$-colored IDS of $G[L_{\mathrm{in}}^c(v) \setminus N_G(x)]$, which exists iff $h^c(v)(x) = 1$, giving $|I| = 1$ if $r^c(v, x) = 1$ ($I' = \emptyset$) and $|I| \ge 2$ if $r^c(v, x) = 0$ ($I' \ne \emptyset$). $\square$

4. **Join ($B_t = B_{c_1} = B_{c_2}$, children $c_1, c_2$):**
   For every pair $\sigma_1 \in \mathcal{F}_{c_1}(L|_{V_{c_1}})$ and $\sigma_2 \in \mathcal{F}_{c_2}(L|_{V_{c_2}})$ with $\rho_1|_{B_t} = \rho_2|_{B_t}$, emit $\sigma'$ with $\rho_t = \rho_1|_{B_t}$ and, for each $v \in B_t$:
   - $h^t(v)(w) = h^{c_1}(v)(w) \land h^{c_2}(v)(w)$ for all $w \in B_t \setminus \{v\}$.
   - $\delta_1^t(v) = \bigl(\delta_1^{c_1}(v) \text{ if } e^{c_2}(v) = 1,\text{ else } \emptyset\bigr) \cup \bigl(\delta_1^{c_2}(v) \text{ if } e^{c_1}(v) = 1,\text{ else } \emptyset\bigr)$.
   - $\delta_2^t(v) = \bigl(\delta_2^{c_1}(v) \text{ if } e^{c_2}(v) = 1,\text{ else } \emptyset\bigr) \cup \bigl(\delta_2^{c_2}(v) \text{ if } e^{c_1}(v) = 1,\text{ else } \emptyset\bigr) \cup \bigl\{\, D_1 \cup D_2 \;\big|\; D_1 \in \delta_1^{c_1}(v) \cup \delta_2^{c_1}(v),\; D_2 \in \delta_1^{c_2}(v) \cup \delta_2^{c_2}(v) \,\bigr\}$.

   *Exactness:* Since $V_{c_1} \setminus B_t$ and $V_{c_2} \setminus B_t$ are disjoint and anticomplete, a coloring $\rho$ of $V_t = V_{c_1} \cup V_{c_2}$ is $t$-valid iff $\rho|_{V_{c_1}}$ is $c_1$-valid and $\rho|_{V_{c_2}}$ is $c_2$-valid (no true-twin edge crosses between $V_{c_1} \setminus B_t$ and $V_{c_2} \setminus B_t$, and every $u \in V_{c_i} \setminus B_t$ has $N_G[u] \subseteq V_{c_i}$). For each $v \in B_t$, $L_{\mathrm{in}}^t(v) = L_{\mathrm{in}}^{c_1}(v) \sqcup L_{\mathrm{in}}^{c_2}(v)$ is an anticomplete disjoint union, so a subset $I$ is a $\rho(v)$-colored IDS of $G[L_{\mathrm{in}}^t(v)]$ iff $I_i := I \cap L_{\mathrm{in}}^{c_i}(v)$ is a $\rho(v)$-colored IDS of $G[L_{\mathrm{in}}^{c_i}(v)]$ for both $i \in \{1, 2\}$, with $N_G(I) \cap (B_t \setminus \{v\}) = (N_G(I_1) \cup N_G(I_2)) \cap (B_t \setminus \{v\})$. Splitting on whether $|I_1|, |I_2|$ belong to $\{0\}, \{1\}, \{\ge 2\}$ (where $|I_i| = 0$ is possible iff $e^{c_i}(v) = 1$) gives the exact formulas for $\delta_1^t(v), \delta_2^t(v)$, and similarly for $h^t(v)(w)$ on $(L_{\mathrm{in}}^{c_1}(v) \setminus N_G(w)) \sqcup (L_{\mathrm{in}}^{c_2}(v) \setminus N_G(w))$. $\square$

### Proof of Part 3 (Star $k$-Coloring on Chordal $K_{k+2}$-Free Graphs in $O_k(n)$ Time)

Set $L(v) := \{1, \dots, k\}$ for all $v \in V$. Since $|B_t| \le k + 1$, the number of possible signatures $\sigma$ at any node $t$ is at most
$$S(k) := k^{k+1} \cdot \bigl(2^{2^k} \cdot 2^{2^k} \cdot 2^k\bigr)^{k+1} = k^{k+1} \cdot 2^{(k+1)(2^{k+1} + k)} = O_k(1).$$
Evaluating $\mathcal{F}_t$ bottom-up via Lemma 3 takes $O_k(1)$ time per node (independent of $n$!), and $G$ admits a star $k$-coloring if and only if $\mathcal{F}_r \ne \emptyset$. Since $|V(T)| = O_k(n)$ and preprocessing takes $O_k(n)$ time, the total running time is **$O_k(n)$**. $\square$

*(Remark: Part 3 also follows in 5 lines from Courcelle's theorem, since $\mathrm{tw}(G) = \omega(G) - 1 \le k$ and star $k$-colorability is directly $\mathsf{MSO}_1$-expressible; the explicit DP above is self-contained and immediately lifts to Part 4.)*

### Proof of Part 4 (Star $k$-Choosability on Chordal $K_{k+2}$-Free Graphs in $O_k(n)$ Time)

For any tuple $L_B : B \to \binom{\mathbb{N}}{k}$ on an ordered bag $B = (v_1, \dots, v_b)$ ($b \le k + 1$), define its *canonicalization* $\mathrm{canon}(L_B) = (\pi \circ L_B, \pi)$ where $\pi : \bigcup_{u \in B} L_B(u) \to \{0, \dots, m - 1\}$ is the unique bijection assigning consecutive integers $0, 1, \dots$ in order of first appearance as we scan $L_B(v_1), \dots, L_B(v_b)$ in sorted order. Let $\mathcal{L}_b$ denote the set of all canonical $k$-list assignments on a bag of size $b$. Clearly $m \le bk \le k(k+1)$, so $|\mathcal{L}_b| \le \binom{k(k+1)}{k}^{k+1} = O_k(1)$.

For any color bijection $\pi$, write $\pi(\mathcal{F})$ for the result of relabeling $\rho|_{B_t}$ by $\pi$ in every signature of $\mathcal{F}$ (note that $\delta_1, \delta_2, h$ depend only on color *equalities*, hence are invariant under any color bijection!). For each node $t \in V(T)$ and each $L_B \in \mathcal{L}_{|B_t|}$, define the *achievable signature-set family*
$$\mathcal{T}_t(L_B) := \bigl\{\, \mathcal{F}_t(L) \;\big|\; L : V_t \to \binom{\mathbb{N}}{k} \text{ satisfies } L|_{B_t} = L_B \,\bigr\}.$$
Notice that for fixed $L_B$, each coloring $\rho|_{B_t}$ has at most $k^{|B_t|} \le k^{k+1}$ choices, so each $\mathcal{F}_t(L)$ has size at most $S(k) = O_k(1)$ and $|\mathcal{T}_t(L_B)| \le 2^{S(k)} = O_k(1)$.

**Claim (Exact Bottom-Up Recurrence for $\mathcal{T}_t$):**
1. **Leaf ($B_t = \emptyset$):** $\mathcal{T}_t(\emptyset) = \bigl\{\{(\emptyset, \emptyset)\}\bigr\}$.
2. **Introduce($x$) ($B_t = B_c \cup \{x\}$, child $c$):**
   For each $L_B \in \mathcal{L}_{|B_t|}$, let $(L_c^{\mathrm{can}}, \pi) = \mathrm{canon}(L_B|_{B_c})$. Then
   $$\mathcal{T}_t(L_B) = \bigl\{\, \mathrm{Intro}_x\bigl(\pi^{-1}(\mathcal{F}_c),\, L_B(x)\bigr) \;\big|\; \mathcal{F}_c \in \mathcal{T}_c(L_c^{\mathrm{can}}) \,\bigr\}.$$
   *Proof:* Since $V_t = V_c \cup \{x\}$ with $x \notin V_c$, extending $L_B$ to $V_t$ is the exact same as extending $L_B|_{B_c}$ to $V_c$. Applying $\pi$ bijectively maps all extensions of $L_B|_{B_c}$ onto all extensions of $L_c^{\mathrm{can}}$, and by color-relabeling invariance $\mathcal{F}_c(L|_{V_c}) = \pi^{-1}(\mathcal{F}_c(\pi \circ L|_{V_c}))$. (In particular, any color $\gamma \in L_B(x) \setminus L_B(B_c)$ may freely appear in $L(y)$ for some $y \in V_c \setminus B_c$, and the range of $\pi \circ L|_{V_c}$ over all $L : V_c \to \binom{\mathbb{N}}{k}$ already includes all such overlaps because $\mathbb{N}$ contains infinitely many colors outside the image of $\pi$!) Lemma 3(2) finishes the equality. $\square$
3. **Forget($x$) ($B_t = B_c \setminus \{x\}$, child $c$):**
   For each $L_B \in \mathcal{L}_{|B_t|}$, let $u := \bigl|\bigcup_{v \in B_t} L_B(v)\bigr| \le |B_t| k \le k^2$, and let $\mathcal{E}(L_B)$ be the finite family of all $k$-element subsets $L_x \subseteq \{0, \dots, u + k - 1\}$ such that $L_x \setminus \{0, \dots, u - 1\} = \{u, \dots, u + a - 1\}$ for some $0 \le a \le k$. (Note $|\mathcal{E}(L_B)| = \sum_{a=0}^k \binom{u}{k - a} = O_k(1)$.) Then
   $$\mathcal{T}_t(L_B) = \bigcup_{L_x \in \mathcal{E}(L_B)} \bigl\{\, \mathrm{Forget}_x\bigl(\pi^{-1}(\mathcal{F}_c)\bigr) \;\big|\; \mathcal{F}_c \in \mathcal{T}_c(L_c^{\mathrm{can}}) \,\bigr\},$$
   where $(L_c^{\mathrm{can}}, \pi) = \mathrm{canon}(L_B \cup \{x \mapsto L_x\})$.
   *Proof:* Given any extension $L : V_c \to \binom{\mathbb{N}}{k}$ of $L_B$, let $a := |L(x) \setminus \{0, \dots, u - 1\}| \in \{0, \dots, k\}$. Choose a permutation $\tau$ of $\mathbb{N}$ that fixes $\{0, \dots, u - 1\}$ pointwise and maps $L(x) \setminus \{0, \dots, u - 1\}$ onto $\{u, \dots, u + a - 1\}$. Then $\tau \circ L$ agrees with $L_B$ on $B_t$, satisfies $(\tau \circ L)(x) \in \mathcal{E}(L_B)$, and satisfies $\mathrm{Forget}_x(\mathcal{F}_c(\tau \circ L)) = \mathrm{Forget}_x(\mathcal{F}_c(L))$ (because $\tau$ fixes every color in $L_B$, so $\mathrm{Forget}_x$ preserves $\rho_t = \rho_c|_{B_t}$ identically and $\delta_1, \delta_2, h$ and validity checks (F1)–(F2) depend only on color equalities!). Applying $\pi$ and Lemma 3(3) yields both inclusions identically. $\square$
4. **Join ($B_t = B_{c_1} = B_{c_2}$, children $c_1, c_2$):**
   For each $L_B \in \mathcal{L}_{|B_t|}$,
   $$\mathcal{T}_t(L_B) = \bigl\{\, \mathrm{Join}(\mathcal{F}_1, \mathcal{F}_2) \;\big|\; \mathcal{F}_1 \in \mathcal{T}_{c_1}(L_B),\; \mathcal{F}_2 \in \mathcal{T}_{c_2}(L_B) \,\bigr\}.$$
   *Proof:* Since $V_{c_1} \cap V_{c_2} = B_t$, a list assignment $L : V_t \to \binom{\mathbb{N}}{k}$ extending $L_B$ corresponds bijectively to an independent pair $(L_1, L_2)$ of extensions $L_1 : V_{c_1} \to \binom{\mathbb{N}}{k}$ and $L_2 : V_{c_2} \to \binom{\mathbb{N}}{k}$ of $L_B$. (In particular, overlaps among colors outside $\bigcup_{v \in B_t} L_B(v)$ between $V_{c_1} \setminus B_t$ and $V_{c_2} \setminus B_t$ never affect validity or boundary signatures, because Lemma 3(4) expresses $\mathcal{F}_t(L)$ purely as a function of $\mathcal{F}_{c_1}(L_1)$ and $\mathcal{F}_{c_2}(L_2)$!) $\square$

*(Subtlety double-check on Join + colors outside $L_B$: every color $c \notin L_B(B_t)$ can never be used on $B_t$, and $V_{c_1} \setminus B_t$ and $V_{c_2} \setminus B_t$ are anticomplete, so no maximal star of $G$ contains both a $c$-colored vertex in $V_{c_1} \setminus B_t$ and a $c$-colored vertex in $V_{c_2} \setminus B_t$. Lemma 3(4) confirms this directly.)*

**Root decision & complexity:** At the root $r$ ($B_r = \emptyset$), $G$ is star $k$-choosable if and only if for every $k$-list assignment $L : V \to \binom{\mathbb{N}}{k}$ we have $\mathcal{F}_r(L) \ne \emptyset$, which by the Claim holds if and only if $\emptyset \notin \mathcal{T}_r(\emptyset)$. Computing $\mathcal{T}_t$ at each of the $O_k(n)$ nodes of $T$ performs $O_k(1)$ operations on families of size $O_k(1)$ (independent of $n$). Hence total time is **$O_k(n)$**, placing star $k$-choosability on chordal $K_{k+2}$-free graphs in $\mathsf{P}$ (linear time) for every fixed $k \ge 2$. $\square$

---

## Verification

See [`verify.py`](./verify.py) (zero floats, zero `ast.Div`, pure stdlib Python):
1. Exhaustively validates Lemma 1 (including isolated vertices, true-twin edges, strictly dominated vertices $N_G[v] \subsetneq N_G[u]$, split graphs, and non-split chordal graphs whose $G[N_G(v)]$ is non-split chordal) against direct Bron–Kerbosch maximal-star enumeration across 300 random chordal graphs.
2. Validates the nice-clique-tree DP and Lemma 3 operators (`Intro`, `Forget`, `Join`, static bits `e^t`, `r^t`) for star $k$-list-coloring on 150 random chordal $K_4$-free graphs ($k = 2$, lists from $\{0, \dots, 5\}$), 60 random chordal $K_5$-free graphs ($k = 3$, lists from $\{0, \dots, 5\}$), and an explicit 3-child join-node stress test.
3. Validates the full lifted $\forall L$ canonical-list DP (Part 4) on 10 named chordal $K_4$-free graphs (including $K_3$, diamond, $K_3$+leaves, butterfly, 3-triangle fan, diamond+2 leaves) and 30 random chordal $K_4$-free graphs ($n = 4, 5$) against exact exhaustive enumeration over **all** canonical 2-list assignments in $\mathbb{N}$ (up to $\lfloor 2n/2 \rfloor = n$ colors, since any color appearing in a single list can never cause a conflict).
4. Validates `k = 1` equivalence to $E(G) = \emptyset$.
