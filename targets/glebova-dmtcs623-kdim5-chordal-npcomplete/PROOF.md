# Proof: `KDIM(5)` Restricted to Chordal Graphs Is `NP`-Complete

**Theorem.** *The decision problem `KDIM(5)` — given a finite simple undirected chordal graph $G$, decide whether $\operatorname{kdim}(G) \le 5$ — is $\mathbf{NP}$-complete.*

This settles the $k = 5$ case of Problem **P1** from P. Hliněný and J. Kratochvíl (*WG '97*, LNCS 1335, 1997, pp. 214–228), restated in O. Glebova, Y. Metelsky, and P. Skums (*DMTCS* **15**(1), 2013, pp. 107–120, Section 1, p. 109).

---

## 1. Preliminaries and Membership in $\mathbf{NP}$

All graphs are finite, simple, and undirected. A *Krausz $k$-partition* of $G = (V, E)$ is a set $\mathcal{Q}$ of cliques of $G$ (*clusters*) such that every edge $e \in E$ lies in exactly one cluster of $\mathcal{Q}$ and every vertex $v \in V$ lies in at most $k$ clusters of $\mathcal{Q}$. Deleting any cluster of size $1$ preserves edge coverage and cannot increase vertex multiplicities, so we may assume every cluster has size at least $2$. Write $\ell_{\mathcal{F}}(v) = |\{Q \in \mathcal{F} : v \in Q\}|$ for any family $\mathcal{F}$ of clusters.

A graph $G$ is *chordal* if it contains no induced cycle of length at least $4$. Equivalently (Rose 1970 / Dirac 1961), $G$ admits a *perfect elimination ordering* (PEO): an ordering $(v_1, \dots, v_N)$ of $V(G)$ such that for every $i$, the set $N_{\mathrm{later}}(v_i) = \{v_j \in N_G(v_i) : j > i\}$ is a clique in $G$.

**Membership in $\mathbf{NP}$.** Given a chordal graph $G = (V, E)$ and a candidate family $\mathcal{Q}$ of subsets of $V$, since each cluster has size at least $2$ and covers distinct edges of $E$, we have $|\mathcal{Q}| \le |E|$. Checking that each $Q \in \mathcal{Q}$ is a clique with $|Q| \ge 2$, that every edge of $E$ lies in exactly one $Q \in \mathcal{Q}$, and that $\ell_{\mathcal{Q}}(v) \le 5$ for all $v \in V$ takes polynomial time. Thus `KDIM(5)` on chordal graphs belongs to $\mathbf{NP}$.

---

## 2. Forced $5$-Large Clique and Gadget Isolation

### Lemma 1 (Forced $5$-Large Clique; cf. Glebova–Metelsky–Skums 2013, Lemma 2)

*Let $G$ be a simple graph and let $C_0 \subseteq V(G)$ be a maximal clique with $|C_0| \ge 22$ ($= 5^2 - 5 + 2$). Then $C_0 \in \mathcal{Q}$ for every Krausz $5$-partition $\mathcal{Q}$ of $G$.*

*Proof.* Let $\mathcal{Q}' = \{Q \in \mathcal{Q} : |Q \cap C_0| \ge 2\}$, and write $A_Q = Q \cap C_0$ for each $Q \in \mathcal{Q}'$. Since $\mathcal{Q}$ partitions $E(G)$, the sets $\{A_Q : Q \in \mathcal{Q}'\}$ partition $E(C_0)$ into cliques, and each vertex of $C_0$ lies in at most $5$ of these sets.

Suppose for contradiction that $A_Q \subsetneq C_0$ for all $Q \in \mathcal{Q}'$. Choose $Q^* \in \mathcal{Q}'$ maximizing $|A_{Q^*}|$, and pick $x \in C_0 \setminus A_{Q^*}$. Consider the $|A_{Q^*}|$ edges $\{xy : y \in A_{Q^*}\} \subseteq E(C_0)$. No two distinct edges $xy_1, xy_2$ ($y_1, y_2 \in A_{Q^*}$) can lie in the same cluster $Q \in \mathcal{Q}'$, because otherwise $Q$ would contain both $y_1$ and $y_2$, so the edge $y_1 y_2$ would belong to both $Q$ and $Q^*$ (note $Q \ne Q^*$ since $x \in Q \setminus Q^*$), contradicting edge-disjointness. Since $x$ belongs to at most $5$ clusters of $\mathcal{Q}'$, we obtain $|A_{Q^*}| \le 5$.

By maximality of $|A_{Q^*}|$, every $Q \in \mathcal{Q}'$ satisfies $|A_Q| \le 5$. Therefore any vertex $v \in C_0$ has at most $5 \cdot (5 - 1) = 20$ neighbors in $C_0$, contradicting $|C_0| - 1 \ge 21$. Hence $C_0 \subseteq Q$ for some $Q \in \mathcal{Q}$. Because $C_0$ is a maximal clique of $G$, we conclude $Q = C_0$. $\square$

### Lemma 2 (Gadget Isolation and Chordality)

*Let $G$ be a simple graph whose vertex set is a disjoint union $V(G) = C_0 \sqcup U_1 \sqcup \dots \sqcup U_q$ such that:*
1. *$C_0$ is a clique with $|C_0| \ge 22$;*
2. *there are no edges between $U_i$ and $U_j$ for all $i \ne j$;*
3. *for each $i \in \{1, \dots, q\}$, letting $T_i = N_G(U_i) \cap C_0$, we have $|T_i| \le 3$.*

*For each $i$, define the gadget graph $H_i := G[T_i \cup U_i] - E(C_0[T_i])$ (the edges of $G[T_i \cup U_i]$ with at least one endpoint in $U_i$). Then:*

- **(a) Exact decomposition.** *A family $\mathcal{Q}$ of cliques of size $\ge 2$ is a Krausz $5$-partition of $G$ if and only if $\mathcal{Q} = \{C_0\} \sqcup \bigsqcup_{i=1}^q \mathcal{R}_i$, where each $\mathcal{R}_i$ is a partition of $E(H_i)$ into cliques of size $\ge 2$ (each containing at most one vertex of $T_i$) such that:*
  1. *$\ell_{\mathcal{R}_i}(u) \le 5$ for every $u \in U_i$, and*
  2. *$\sum_{i : v \in T_i} \ell_{\mathcal{R}_i}(v) \le 4$ for every $v \in C_0$.*
- **(b) Chordality.** *If for each $i$ there is an ordering $\pi_i$ of $U_i$ such that $(\pi_i, T_i)$ (with $T_i$ in any order) is a PEO of $G[T_i \cup U_i]$, then $G$ is chordal.*

*Proof.*
**(a)** For any $u \in U_i$, $|N_G(u) \cap C_0| \le |T_i| \le 3 < 22 \le |C_0|$, so no vertex outside $C_0$ is adjacent to all of $C_0$. Thus $C_0$ is a maximal clique of size $\ge 22$, and Lemma 1 forces $C_0 \in \mathcal{Q}$ for every Krausz $5$-partition $\mathcal{Q}$ of $G$.

By conditions (1)–(2), $E(G)$ is the disjoint union $E(C_0) \sqcup \bigsqcup_{i=1}^q E(H_i)$. For any cluster $Q \in \mathcal{Q} \setminus \{C_0\}$ (with $|Q| \ge 2$), $Q$ cannot contain two distinct vertices of $C_0$ (otherwise their edge would lie in both $Q$ and $C_0$). Hence $|Q \cap C_0| \le 1$, so $Q$ contains at least one vertex of some $U_i$. Since no edges join distinct sets $U_i, U_j$, we must have $Q \subseteq U_i \cup T_i$, and with $|Q \cap C_0| \le 1$ all edges of $Q$ lie in $E(H_i)$. Setting $\mathcal{R}_i = \{Q \in \mathcal{Q} \setminus \{C_0\} : E(Q) \subseteq E(H_i)\}$ yields the required partition of $\mathcal{Q} \setminus \{C_0\}$; the multiplicity bounds follow immediately because $C_0$ covers each $v \in C_0$ exactly once and covers no $u \in U_i$.

Conversely, given such families $\mathcal{R}_1, \dots, \mathcal{R}_q$, every edge of $E(G) = E(C_0) \sqcup \bigsqcup_i E(H_i)$ is covered by a unique clique in $\mathcal{Q} = \{C_0\} \sqcup \bigsqcup_i \mathcal{R}_i$ (note the families are pairwise disjoint since each clique has size $\ge 2$ and the edge sets $E(C_0), E(H_1), \dots, E(H_q)$ are pairwise disjoint), every $u \in U_i$ has load $\ell_{\mathcal{Q}}(u) = \ell_{\mathcal{R}_i}(u) \le 5$, and every $v \in C_0$ has load $\ell_{\mathcal{Q}}(v) = 1 + \sum_{i : v \in T_i} \ell_{\mathcal{R}_i}(v) \le 5$.

**(b)** Concatenate $(\pi_1, \pi_2, \dots, \pi_q, C_0)$, ordering $C_0$ arbitrarily. For any $u \in U_i$, every neighbor of $u$ in $G$ lies in $U_i \cup T_i$, so its later neighbors in the full ordering coincide with its later neighbors in $(\pi_i, T_i)$, which form a clique. For any $v \in C_0$, all later neighbors of $v$ lie in $C_0$, which is a clique. Thus the concatenated ordering is a PEO of $G$, so $G$ is chordal. $\square$

---

## 3. The Four Gadgets and Their Exact Demand Sets

For a gadget graph $H$ on terminal set $T$ and internal vertex set $U$ (with $E(H)$ consisting of all edges of $G[T \cup U]$ having at least one endpoint in $U$), call a partition $\mathcal{R}$ of $E(H)$ into cliques of size $\ge 2$ (each with at most $1$ vertex of $T$) a *valid $H$-partition* if $\ell_{\mathcal{R}}(u) \le 5$ for all $u \in U$. Write its *demand vector* as $(\ell_{\mathcal{R}}(t))_{t \in T}$.

### Lemma 3 (Gadget Demand Characterizations)

The following four gadgets admit valid PEO prefixes $(\pi, T)$ of $G[T \cup U]$ (where $T$ is a clique) and satisfy the stated necessary and sufficient demand conditions.

#### (a) `OR2` gadget $K_2(a, b)$
- **Definition:** $T = \{a, b\}$, $U = \{u_0, u_1\}$, internal edge $u_0 u_1$, and both $u_0, u_1$ adjacent to both $a, b$ ($|E(H)| = 5$).
- **PEO prefix:** $\pi = (u_0, u_1)$. Indeed, $N_{\mathrm{later}}(u_0) = \{u_1, a, b\}$ ($K_3$) and $N_{\mathrm{later}}(u_1) = \{a, b\}$ ($K_2$).
- **Necessary condition:** In every valid partition $\mathcal{R}$, $\ell_{\mathcal{R}}(a) \ge 1$, $\ell_{\mathcal{R}}(b) \ge 1$, and $\ell_{\mathcal{R}}(a) + \ell_{\mathcal{R}}(b) \ge 3$.
  *Proof.* Both $a$ and $b$ have incident edges in $H$, so $\ell(a), \ell(b) \ge 1$. The edge $u_0 u_1$ lies in a unique cluster $K \in \mathcal{R}$. Since $|K \cap \{a, b\}| \le 1$, at least one terminal $t \in \{a, b\}$ satisfies $t \notin K$. For such $t$, the edges $t u_0$ and $t u_1$ cannot share a cluster (otherwise that cluster would contain $u_0 u_1$, contradicting uniqueness of $K$), so $\ell(t) \ge 2$. Hence $\ell(a) + \ell(b) \ge 1 + 2 = 3$. $\square$
- **Realizable demands:**
  - $(1, 2)$: $\{\{a, u_0, u_1\}, \{b, u_0\}, \{b, u_1\}\}$ (edges: $3 + 1 + 1 = 5$; loads: $u_0: 2, u_1: 2 \le 5$).
  - $(2, 1)$: swap $a$ and $b$.

#### (b) `OR3` gadget $P_3(a, b, c)$
- **Definition:** $T = \{a, b, c\}$, $U = \{u_0, u_1, u_2\}$, internal edges $u_0 u_1, u_1 u_2$ (non-edge $u_0 u_2$), and all three of $u_0, u_1, u_2$ adjacent to all three of $a, b, c$ ($|E(H)| = 11$).
- **PEO prefix:** $\pi = (u_0, u_2, u_1)$. Indeed, $N_{\mathrm{later}}(u_0) = N_{\mathrm{later}}(u_2) = \{u_1, a, b, c\}$ ($K_4$) and $N_{\mathrm{later}}(u_1) = \{a, b, c\}$ ($K_3$).
- **Necessary condition:** In every valid partition $\mathcal{R}$, $\ell_{\mathcal{R}}(a), \ell_{\mathcal{R}}(b), \ell_{\mathcal{R}}(c) \ge 2$ and $\ell_{\mathcal{R}}(a) + \ell_{\mathcal{R}}(b) + \ell_{\mathcal{R}}(c) \ge 7$.
  *Proof.* Each $t \in \{a, b, c\}$ is adjacent to the non-adjacent pair $u_0, u_2$, so $t u_0$ and $t u_2$ must lie in distinct clusters; thus $\ell(t) \ge 2$. Because $u_0 u_2 \notin E(H)$, the edges $u_0 u_1$ and $u_1 u_2$ belong to distinct clusters $K_1, K_2 \in \mathcal{R}$. Each $K_r$ contains at most one terminal from $\{a, b, c\}$, so $|(K_1 \cup K_2) \cap \{a, b, c\}| \le 2$. Pick $t \in \{a, b, c\} \setminus (K_1 \cup K_2)$. No two of the three edges $t u_0, t u_1, t u_2$ can share a cluster: $\{t, u_0, u_2\}$ is not a clique; a cluster containing $t u_0, t u_1$ contains $u_0 u_1$ and hence equals $K_1 \not\ni t$; and a cluster containing $t u_1, t u_2$ contains $u_1 u_2$ and hence equals $K_2 \not\ni t$. Therefore $\ell(t) \ge 3$, so $\ell(a) + \ell(b) + \ell(c) \ge 3 + 2 + 2 = 7$. $\square$
- **Realizable demands:**
  - $(2, 2, 3)$: $\{\{a, u_0, u_1\}, \{b, u_1, u_2\}, \{a, u_2\}, \{b, u_0\}, \{c, u_0\}, \{c, u_1\}, \{c, u_2\}\}$ (edges: $3 + 3 + 1 + 1 + 1 + 1 + 1 = 11$, each of $u_0 u_1, u_1 u_2$ and the $9$ $T$–$U$ edges covered exactly once; loads: $u_0: 3, u_1: 3, u_2: 3 \le 5$).
  - $(2, 3, 2)$ and $(3, 2, 2)$: by permuting $\{a, b, c\}$.

#### (c) `NEQ` gadget $P_3^-(a, b; c^*)$
- **Definition:** $T = \{a, b, c^*\}$, $U = \{u_0, u_1, u_2, p_1, p_2\}$: an `OR3` gadget $P_3(a, b, c^*)$ on $\{u_0, u_1, u_2\}$ together with two degree-$1$ pendant vertices $p_1, p_2$ adjacent only to $c^*$ ($|E(H)| = 13$). In our reduction, $c^*$ belongs to **no other gadget** of $G$.
- **PEO prefix:** $\pi = (p_1, p_2, u_0, u_2, u_1)$. Indeed, $N_{\mathrm{later}}(p_1) = N_{\mathrm{later}}(p_2) = \{c^*\}$ ($K_1$), and the rest follows (b).
- **Necessary condition:** In every valid partition $\mathcal{R}$ with $\ell_{\mathcal{R}}(c^*) \le 4$, we have $\ell_{\mathcal{R}}(a) \ge 2$, $\ell_{\mathcal{R}}(b) \ge 2$, and $\ell_{\mathcal{R}}(a) + \ell_{\mathcal{R}}(b) \ge 5$.
  *Proof.* Since $p_1$ and $p_2$ have degree $1$, the unique clusters covering $c^* p_1$ and $c^* p_2$ are $\{c^*, p_1\}$ and $\{c^*, p_2\}$. Deleting these two clusters yields a valid partition $\mathcal{R}'$ of $P_3(a, b, c^*)$ with $\ell_{\mathcal{R}'}(a) = \ell_{\mathcal{R}}(a)$, $\ell_{\mathcal{R}'}(b) = \ell_{\mathcal{R}}(b)$, and $\ell_{\mathcal{R}'}(c^*) = \ell_{\mathcal{R}}(c^*) - 2 \le 2$. By (b), $\ell_{\mathcal{R}}(a), \ell_{\mathcal{R}}(b) \ge 2$ and $\ell_{\mathcal{R}}(a) + \ell_{\mathcal{R}}(b) \ge 7 - \ell_{\mathcal{R}'}(c^*) \ge 5$. $\square$
- **Realizable demands (with $\ell_{\mathcal{R}}(c^*) = 4$):**
  - $(2, 3, 4)$: take the $(2, 2, 3)$ partition of $P_3(a, c^*, b)$ from (b) together with $\{c^*, p_1\}$ and $\{c^*, p_2\}$ (loads: $u_0, u_1, u_2: 3 \le 5$; $p_1, p_2: 1 \le 5$; $c^*: 2 + 2 = 4$).
  - $(3, 2, 4)$: swap $a$ and $b$.

#### (d) `SPLIT` gadget $D(x, y, z)$
- **Definition:** $T = \{x, y, z\}$, $U = \{u_0, u_1, u_2, u_3\}$, internal edges $u_0 u_1, u_0 u_2, u_1 u_2, u_1 u_3, u_2 u_3$ (non-edge $u_0 u_3$), with $u_0, u_1, u_2$ adjacent to $\{x, y, z\}$ and $u_3$ adjacent to $\{y, z\}$ (non-edge $x u_3$; $|E(H)| = 16$).
- **PEO prefix:** $\pi = (u_3, u_0, u_1, u_2)$. Indeed:
  - $N_{\mathrm{later}}(u_3) = \{u_1, u_2, y, z\}$ ($K_4$, since $u_1 u_2 \in E$, $y z \in E(C_0)$, and $u_1, u_2$ see $y, z$);
  - $N_{\mathrm{later}}(u_0) = \{u_1, u_2, x, y, z\}$ ($K_5$);
  - $N_{\mathrm{later}}(u_1) = \{u_2, x, y, z\}$ ($K_4$);
  - $N_{\mathrm{later}}(u_2) = \{x, y, z\}$ ($K_3$).
- **Necessary condition:** In every valid partition $\mathcal{R}$:
  1. $\ell_{\mathcal{R}}(x) \ge 1$, $\ell_{\mathcal{R}}(y) \ge 2$, and $\ell_{\mathcal{R}}(z) \ge 2$;
  2. if $\ell_{\mathcal{R}}(x) = 1$, then $\ell_{\mathcal{R}}(y) \ge 3$ and $\ell_{\mathcal{R}}(z) \ge 3$.
  *Proof.* (1) $x$ has incident edges, so $\ell(x) \ge 1$; each of $y, z$ sees the non-adjacent pair $u_0, u_3$, so $\ell(y), \ell(z) \ge 2$.
  (2) Suppose $\ell(x) = 1$. Then a single cluster $K_x \in \mathcal{R}$ covers all three edges $x u_0, x u_1, x u_2$, so $K_x = \{x, u_0, u_1, u_2\}$. Thus all three triangle edges $u_0 u_1, u_0 u_2, u_1 u_2$ are already covered by $K_x$, so no cluster in $\mathcal{R} \setminus \{K_x\}$ can contain two vertices of $\{u_0, u_1, u_2\}$. Consider the four edges $y u_0, y u_1, y u_2, y u_3$. Any cluster containing $y$ and at least two vertices of $U$ must contain $u_3$ (to avoid pairing inside $\{u_0, u_1, u_2\}$) and cannot contain $u_0$ (since $u_0 u_3 \notin E(H)$), so it must be $\{y, u_1, u_3\}$ or $\{y, u_2, u_3\}$. Because these two sets share the edge $y u_3$, at most one such cluster belongs to $\mathcal{R}$, and it covers only $2$ of the $4$ edges incident to $y$. The remaining at least $2$ edges must lie in distinct singleton-in-$U$ clusters, giving $\ell(y) \ge 1 + 2 = 3$. By symmetry, $\ell(z) \ge 3$. $\square$
- **Realizable demands:**
  - $(1, 3, 3)$: $\{\{x, u_0, u_1, u_2\}, \{y, u_1, u_3\}, \{y, u_0\}, \{y, u_2\}, \{z, u_2, u_3\}, \{z, u_0\}, \{z, u_1\}\}$ (edges: $6 + 3 + 1 + 1 + 3 + 1 + 1 = 16$, covering $u_0 u_1, u_0 u_2, u_1 u_2, u_1 u_3, u_2 u_3$ and all $11$ $T$–$U$ edges exactly once; loads: $u_0: 3, u_1: 3, u_2: 3, u_3: 2 \le 5$).
  - $(2, 2, 2)$: $\{\{x, u_1, u_2\}, \{x, u_0\}, \{y, u_0, u_2\}, \{y, u_1, u_3\}, \{z, u_0, u_1\}, \{z, u_2, u_3\}\}$ (edges: $3 + 1 + 3 + 3 + 3 + 3 = 16$, covering $u_1 u_2, u_0 u_2, u_1 u_3, u_0 u_1, u_2 u_3$ and all $11$ $T$–$U$ edges exactly once; loads: $u_0: 3, u_1: 3, u_2: 3, u_3: 2 \le 5$).

---

## 4. Polynomial-Time Reduction from `3-SAT`

Let $\phi$ be a `3-SAT` instance with variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$, where each clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ is a disjunction of $3$ literal occurrences (each $\ell_{j,s} \in \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$; repeated literals within a clause are allowed and treated as distinct occurrences). If $m = 0$, output $G_\phi = K_1$ (chordal with $\operatorname{kdim}(K_1) = 0 \le 5$). Otherwise assume $m \ge 1$ and construct $G_\phi$ as follows, starting with an empty clique set $C_0$ and attaching gadgets with pairwise disjoint fresh internal vertex sets $U_i$ (all disjoint from $C_0$):

1. **Variable gadgets.** For each $i \in \{1, \dots, n\}$, create two distinct root vertices $r_i^+, r_i^- \in C_0$ (denoting $r(x_i) = r_i^+$ and $r(\bar{x}_i) = r_i^-$) and one fresh vertex $c_i^* \in C_0$, and attach a `NEQ` gadget $P_3^-(r_i^+, r_i^-; c_i^*)$.

2. **Literal fanout trees.** For each literal $\ell \in \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$, let $q_\ell \ge 0$ be the number of occurrences of $\ell$ in $\phi$ (so $\sum_\ell q_\ell = 3m$). We produce $q_\ell$ distinct *leaf vertices* in $C_0$, one assigned to each occurrence of $\ell$:
   - If $q_\ell = 0$: attach nothing to $r(\ell)$.
   - If $q_\ell = 1$: create one fresh leaf vertex $w \in C_0$ and attach an `OR2` gadget $K_2(r(\ell), w)$.
   - If $q_\ell \ge 2$: take any rooted full binary tree $\mathcal{T}_\ell$ with $q_\ell$ leaves (hence $q_\ell - 1$ internal nodes, e.g., a balanced tree built in $O(q_\ell)$ time). Associate each internal node $v$ with an input vertex $a_v \in C_0$ (setting $a_{\mathrm{root}} = r(\ell)$, and creating a fresh $a_v \in C_0$ for every non-root internal node $v$), two fresh intermediate vertices $y_{v,1}, y_{v,2} \in C_0$, and two fresh child-output vertices $w_{v,1}, w_{v,2} \in C_0$.
     - Attach a `SPLIT` gadget $D(a_v, y_{v,1}, y_{v,2})$, and two `OR2` gadgets $K_2(y_{v,1}, w_{v,1})$ and $K_2(y_{v,2}, w_{v,2})$.
     - For each $t \in \{1, 2\}$: if the $t$-th child of $v$ is an internal node $v'$, create a fresh vertex $c_{v'}^* \in C_0$ and attach a `NEQ` gadget $P_3^-(w_{v,t}, a_{v'}; c_{v'}^*)$; if the $t$-th child is a leaf, then $w_{v,t}$ is the leaf vertex assigned to the corresponding literal occurrence.

3. **Clause gadgets.** For each clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$, let $w_{j,1}, w_{j,2}, w_{j,3} \in C_0$ be the three distinct leaf vertices assigned to these three literal occurrences, and attach an `OR3` gadget $P_3(w_{j,1}, w_{j,2}, w_{j,3})$.

4. **Clique padding.** While $|C_0| < 22$, add fresh dummy vertices to $C_0$. Finally, add all edges between distinct vertices of $C_0$ so that $C_0$ is a clique.

*(Note: No two gadgets share a pair of terminals — indeed, the only vertices of $C_0$ belonging to two gadgets are the shared endpoints between consecutive steps in a chain, each pair of which overlaps in a single vertex. Hence $G_\phi$ is a simple graph.)*

### Size, Polynomial Time, and Chordality

- Every variable contributes $3$ vertices to $C_0$ and $5$ internal vertices.
- Every literal with $q_\ell = 1$ contributes $1$ vertex to $C_0$ and $2$ internal vertices.
- Every literal with $q_\ell \ge 2$ contributes $(q_\ell - 2) + 2(q_\ell - 1) + 2(q_\ell - 1) + (q_\ell - 2) = 6q_\ell - 8 \le 6q_\ell$ vertices to $C_0$ and $4(q_\ell - 1) + 4(q_\ell - 1) + 5(q_\ell - 2) = 13q_\ell - 18 \le 13q_\ell$ internal vertices.
- Every clause contributes $0$ vertices to $C_0$ and $3$ internal vertices.

Since $\sum_\ell q_\ell = 3m$, we have
$$|C_0| \le \max\{22,\, 3n + 18m\}, \qquad |V(G_\phi) \setminus C_0| \le 5n + 42m,$$
so $|V(G_\phi)| = O(n + m)$ and $|E(G_\phi)| = O((n + m)^2)$, and $G_\phi$ is constructed in polynomial time. Moreover, every gadget satisfies $|T_i| \le 3$ and has a valid PEO prefix by Lemma 3, and distinct gadgets have pairwise disjoint internal vertex sets with no edges between them; hence Lemma 2(b) guarantees that $G_\phi$ is **chordal**.

---

## 5. Correctness: $\operatorname{kdim}(G_\phi) \le 5 \iff \phi$ Is Satisfiable

### ($\Rightarrow$) Soundness

Suppose $\mathcal{Q}$ is a Krausz $5$-partition of $G_\phi$. By Lemma 2(a), $\mathcal{Q}$ decomposes into $\{C_0\}$ and valid gadget partitions $\mathcal{R}_i$ such that $\sum_{i : v \in T_i} \ell_{\mathcal{R}_i}(v) \le 4$ for every $v \in C_0$. Note that every pendant-capped vertex $c^*$ belongs only to its own `NEQ` gadget, so $\ell(c^*) \le 4$ and Lemma 3(c) applies to every `NEQ` gadget.

For each variable $x_i$, the variable gadget $P_3^-(r_i^+, r_i^-; c_i^*)$ satisfies $\ell_{\mathrm{NEQ}}(r_i^+) + \ell_{\mathrm{NEQ}}(r_i^-) \ge 5$ by Lemma 3(c). Hence at least one of $r_i^+, r_i^-$ receives demand $\ge 3$ from this `NEQ` gadget, leaving remaining capacity at most $4 - 3 = 1$ for its fanout gadget (if any). Define a truth assignment $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{False}, \mathrm{True}\}$ by setting
$$\alpha(x_i) = \begin{cases} \mathrm{False} & \text{if } \ell_{\mathrm{NEQ}}(r_i^+) \ge 3, \\ \mathrm{True} & \text{otherwise (in which case } \ell_{\mathrm{NEQ}}(r_i^-) \ge 3\text{)}. \end{cases}$$

**Claim.** *For every literal $\ell$ that evaluates to $\mathrm{False}$ under $\alpha$, every leaf vertex $w$ assigned to an occurrence of $\ell$ receives demand at least $2$ from its incident `OR2` gadget.*

*Proof of Claim.* Let $\ell$ be false under $\alpha$. By definition of $\alpha$, the root $r(\ell)$ receives demand $\ge 3$ from its variable `NEQ` gadget.
- If $q_\ell = 0$, the claim holds vacuously.
- If $q_\ell = 1$, $r(\ell)$ has capacity at most $4 - 3 = 1$ left for its `OR2` gadget $K_2(r(\ell), w)$, so $\ell_{\mathrm{OR2}}(r(\ell)) \le 1$. By Lemma 3(a), $\ell_{\mathrm{OR2}}(w) \ge 3 - 1 = 2$.
- If $q_\ell \ge 2$, we prove by top-down induction on the internal nodes $v$ of $\mathcal{T}_\ell$ that $a_v$ receives demand $\ge 3$ from its preceding `NEQ` gadget (for the root, the variable `NEQ` gadget; for a non-root node, its parent-link `NEQ` gadget), and consequently each child-output vertex $w_{v,t}$ ($t \in \{1, 2\}$) receives demand $\ge 2$ from its `OR2` gadget $K_2(y_{v,t}, w_{v,t})$.
  - At $v$, $a_v$ has at most $4 - 3 = 1$ slot left for $D(a_v, y_{v,1}, y_{v,2})$, so by Lemma 3(d)(1) we have $\ell_D(a_v) = 1$, and by Lemma 3(d)(2) we get $\ell_D(y_{v,1}) \ge 3$ and $\ell_D(y_{v,2}) \ge 3$.
  - For each $t \in \{1, 2\}$, $y_{v,t}$ has at most $4 - 3 = 1$ slot left for $K_2(y_{v,t}, w_{v,t})$, so $\ell_{\mathrm{OR2}}(y_{v,t}) \le 1$. By Lemma 3(a), $\ell_{\mathrm{OR2}}(w_{v,t}) \ge 3 - 1 = 2$.
  - If the $t$-th child of $v$ is an internal node $v'$, then $w_{v,t}$ has at most $4 - 2 = 2$ slots left for the link `NEQ` gadget $P_3^-(w_{v,t}, a_{v'}; c_{v'}^*)$, so $\ell_{\mathrm{NEQ}}(w_{v,t}) \le 2$. By Lemma 3(c), $\ell_{\mathrm{NEQ}}(a_{v'}) \ge 5 - 2 = 3$, establishing the inductive hypothesis for $v'$.

Since every leaf vertex $w$ of $\mathcal{T}_\ell$ equals $w_{v,t}$ for some internal node $v$ and $t \in \{1, 2\}$, the claim follows. $\square$

Now consider any clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ with gadget $P_3(w_{j,1}, w_{j,2}, w_{j,3})$. By Lemma 3(b), $\ell_{\mathrm{OR3}}(w_{j,1}) + \ell_{\mathrm{OR3}}(w_{j,2}) + \ell_{\mathrm{OR3}}(w_{j,3}) \ge 7$, so some $s \in \{1, 2, 3\}$ satisfies $\ell_{\mathrm{OR3}}(w_{j,s}) \ge 3$. Since $w_{j,s}$ has total non-$C_0$ capacity at most $4$, its incident `OR2` gadget gives $w_{j,s}$ demand at most $4 - 3 = 1$. By the contrapositive of the Claim, $\ell_{j,s}$ evaluates to $\mathrm{True}$ under $\alpha$. Thus $\alpha$ satisfies every clause of $\phi$.

### ($\Leftarrow$) Completeness

Conversely, suppose $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{False}, \mathrm{True}\}$ satisfies $\phi$. Assign a valid partition to every gadget using Lemma 3 as follows:

1. **Variable `NEQ` gadgets.** For each $i \in \{1, \dots, n\}$:
   - if $\alpha(x_i) = \mathrm{True}$, realize $(2, 3, 4)$ on $P_3^-(r_i^+, r_i^-; c_i^*)$ (giving $r_i^+$ load $2$ and $r_i^-$ load $3$);
   - if $\alpha(x_i) = \mathrm{False}$, realize $(3, 2, 4)$ on $P_3^-(r_i^+, r_i^-; c_i^*)$ (giving $r_i^+$ load $3$ and $r_i^-$ load $2$).

2. **Literal fanout trees.** For each literal $\ell$:
   - If $\ell$ evaluates to $\mathrm{True}$ under $\alpha$ (so its variable `NEQ` gives $r(\ell)$ load $2$):
     - if $q_\ell = 1$, realize $(2, 1)$ on $K_2(r(\ell), w)$ (load at $r(\ell)$: $2 + 2 = 4$; load at leaf $w$: $1$, leaving $3$);
     - if $q_\ell \ge 2$, at every internal node $v$ of $\mathcal{T}_\ell$, realize $(2, 2, 2)$ on $D(a_v, y_{v,1}, y_{v,2})$, $(2, 1)$ on both $K_2(y_{v,1}, w_{v,1})$ and $K_2(y_{v,2}, w_{v,2})$, and $(3, 2, 4)$ on each child-link $P_3^-(w_{v,t}, a_{v'}; c_{v'}^*)$ for internal children $v'$.
       Check total non-$C_0$ loads: $a_v$: $2 + 2 = 4$; $y_{v,t}$: $2 + 2 = 4$; internal $w_{v,t}$: $1 + 3 = 4$; $c_{v'}^*$: $4$; leaf $w_{v,t}$: $1$ (leaving $3$ for its clause gadget).
   - If $\ell$ evaluates to $\mathrm{False}$ under $\alpha$ (so its variable `NEQ` gives $r(\ell)$ load $3$):
     - if $q_\ell = 1$, realize $(1, 2)$ on $K_2(r(\ell), w)$ (load at $r(\ell)$: $3 + 1 = 4$; load at leaf $w$: $2$, leaving $2$);
     - if $q_\ell \ge 2$, at every internal node $v$ of $\mathcal{T}_\ell$, realize $(1, 3, 3)$ on $D(a_v, y_{v,1}, y_{v,2})$, $(1, 2)$ on both $K_2(y_{v,1}, w_{v,1})$ and $K_2(y_{v,2}, w_{v,2})$, and $(2, 3, 4)$ on each child-link $P_3^-(w_{v,t}, a_{v'}; c_{v'}^*)$ for internal children $v'$.
       Check total non-$C_0$ loads: $a_v$: $3 + 1 = 4$; $y_{v,t}$: $3 + 1 = 4$; internal $w_{v,t}$: $2 + 2 = 4$; $c_{v'}^*$: $4$; leaf $w_{v,t}$: $2$ (leaving $2$ for its clause gadget).
   - If $q_\ell = 0$, $r(\ell)$ has load $2$ or $3 \le 4$.

3. **Clause `OR3` gadgets.** For each clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$, since $\alpha$ satisfies $C_j$, pick $s \in \{1, 2, 3\}$ with $\ell_{j,s}$ true. Realize the permutation of $(2, 2, 3)$ on $P_3(w_{j,1}, w_{j,2}, w_{j,3})$ that places demand $3$ on $w_{j,s}$ and demand $2$ on the other two leaves. Then $w_{j,s}$ has total non-$C_0$ load $1 + 3 = 4$, and each other leaf has total non-$C_0$ load in $\{1 + 2, 2 + 2\} = \{3, 4\} \le 4$.

4. **Dummy vertices in $C_0$** have non-$C_0$ load $0 \le 4$.

Every gadget uses a valid partition from Lemma 3 (with internal loads $\le 3 \le 5$), and every vertex of $C_0$ has total non-$C_0$ load $\le 4$. By Lemma 2(a), taking $\{C_0\}$ together with all gadget partitions produces a valid Krausz $5$-partition of $G_\phi$. Hence $\operatorname{kdim}(G_\phi) \le 5$. $\square$

---

## 6. Remarks

- **Scope:** This proof establishes `KDIM(5)` is $\mathbf{NP}$-complete on chordal graphs, resolving the $k = 5$ case of Problem **P1**.
- **Remark on $k = 4$:** In our four gadgets, every internal vertex has load at most $3 \le 4$, so Lemma 3 actually yields the exact same minimal demand sets for $k = 4$ as well. However, for $k = 4$, a $4$-large clique $C_0$ (size $\ge 4^2 - 4 + 2 = 14$) leaves capacity $3$ rather than $4$ on each vertex of $C_0$, so the slack-$1$ composition $2 + 2 = 4$ / $3 + 1 = 4$ used above does not directly carry over.
- **Note on smaller clauses:** Although standard `3-SAT` suffices for $\mathbf{NP}$-hardness, clauses of length $2$ or $1$ can also be encoded directly without preprocessing by replacing one or two clause terminals with pendant-capped vertices $c^* \in C_0$ (forcing demand $2$ each in `OR3`).
