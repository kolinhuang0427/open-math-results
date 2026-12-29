# Proof: Optimal 3-Tree Hybridization Network Reconstruction Given a Deletion AAF is NP-hard

This proves the conjecture in Section 6 (`concl.tex`, L55–L57) of van Iersel, Kelk, Lekić, Whidden, and Zeh (`arXiv:1402.2136v3`; *SIAM J. Discrete Math.* **30**(3):1607–1631, 2016, `doi:10.1137/15M1036579`).

## Theorem

Let **3-Tree Recon From Deletion AAF** be the following computational problem: given three rooted binary phylogenetic $Y$-trees $T_1, T_2, T_3$ (with root labelled $\rho$) and an acyclic agreement forest (AAF) $\mathcal{F}$ of $\{T_1, T_2, T_3\}$ that is guaranteed to be the deletion AAF of some optimal hybridization network for $\{T_1, T_2, T_3\}$, find a hybridization network $N$ displaying $\{T_1, T_2, T_3\}$ with minimum hybridization number $h(T_1, T_2, T_3)$.

1. **3-Tree Recon From Deletion AAF** is **NP-hard** (even when $\{T_1, T_2, T_3\}$ contains no non-trivial common pendant subtrees, and even if one only asks to output $h(T_1, T_2, T_3)$ or a network with deletion AAF $\mathcal{F}$ minimizing the hybridization number).
2. In fact, there is a polynomial-time reduction from 2-tree **Minimum Hybridization** (deciding whether $h(S_1, S_2) \le q$ for two rooted binary phylogenetic $X$-trees $S_1, S_2$, proved NP-complete by Bordewich & Semple [BS07]) producing $(T_1, T_2, T_3, \mathcal{F})$ on $|Y| = 2|X|^2 + 9|X| + 9$ leaves (plus root $\rho$) such that:
   - $\{T_1, T_2, T_3\}$ has no non-trivial common pendant subtrees;
   - $\mathcal{F}$ is a valid AAF of $\{T_1, T_2, T_3\}$ of size $|X| + 1$;
   - $h(T_1, T_2, T_3) = |X| + 1 + h(S_1, S_2)$; and
   - $\mathcal{F}$ is the deletion AAF of an optimal hybridization network displaying $\{T_1, T_2, T_3\}$ (and $\min\{h(N) : N \text{ displays } \{T_1,T_2,T_3\},\; \operatorname{delAAF}(N) = \mathcal{F}\} = h(T_1, T_2, T_3)$).

## Definitions and Conventions

We follow `preliminaries.tex` and `aaf_guessing.tex` of `arXiv:1402.2136v3`. Every rooted binary phylogenetic $Y$-tree has a unique root $\rho$ of in-degree $0$ and out-degree $1$, leaves bijectively labelled by $Y$, and all other nodes of in-degree $1$ and out-degree $2$. The root $\rho$ is treated as a taxon belonging to the root component of every agreement forest. We write $(A, B)$ for the rooted binary tree formed by joining the roots of subtrees $A$ and $B$ under a new binary split node, and for a sequence of leaves $b_1, \dots, b_t$ and a subtree $U$ we define the right-caterpillar
$$\operatorname{spine}(b_1, \dots, b_t; U) = (b_1, (b_2, \dots, (b_t, U)\cdots)).$$
We concatenate leaf sequences inside $\operatorname{spine}(\cdot;\cdot)$ in the obvious way. A tree $T$ is displayed by a rooted binary phylogenetic network $N$ if and only if $N$ contains a rooted subtree $S^*$ (a *displaying subtree* of $T$ in $N$) rooted at $\rho$ with leaf set $Y$ such that suppressing all vertices of in-degree $1$ and out-degree $1$ in $S^*$ yields a tree isomorphic (preserving leaf labels and $\rho$) to $T$. (Indeed, any subgraph of $N$ contracting to $T$ can be pruned of dead branches and extra incoming edges at reticulations to yield a rooted tree $S^*$ with leaf set $Y$ rooted at $\rho$, and contracting edges in a rooted tree with no degree-2 vertices except via edge-subdivision is equivalent to suppressing in-degree-1 out-degree-1 vertices.) Note that in any binary network $N$ (where every non-leaf non-root node has total degree $3$, so reticulations have in-degree $2$, out-degree $1$, and split nodes have in-degree $1$, out-degree $2$), $h(N) = |R(N)|$, where $R(N)$ is the set of reticulations of $N$; for a general network $H$, $h(H) = \sum_{v : d^-(v) \ge 2}(d^-(v) - 1)$. We also note the standard fact (cited in `preliminaries.tex` L11) that if a general network $H$ displays a set of trees, it can be converted to a binary network displaying the same trees with the same hybridization number.

For a tree $S^*$ and vertex $v \in V(S^*)$, let $L_{S^*}(v) \subseteq Y$ denote the set of leaves in $Y$ reachable from $v$ in $S^*$ (excluding $\rho$). We say $u$ is an *ancestor* of $v$ in $S^*$ if there is a directed path from $u$ to $v$ in $S^*$ (allowing $u = v$), and a *strict ancestor* if $u \ne v$.

## Step 1: Preprocessing $(S_1, S_2)$

Given an instance $(S_1, S_2, q)$ of 2-tree **Minimum Hybridization** on leaf set $X$, we first repeatedly replace any common pendant subtree $P$ of $\{S_1, S_2\}$ with $|L(P)| \ge 2$ by a single fresh leaf $p$.

**Claim 1 (Common pendant subtree invariance).** Replacing a common pendant subtree $P$ of $\{S_1, S_2\}$ by a single leaf $p$ yields trees $(S'_1, S'_2)$ with $h(S'_1, S'_2) = h(S_1, S_2)$.

*Proof.* By the two-tree theorem of Bordewich & Semple [BS07], $h(S_1, S_2) = \operatorname{maaf}(S_1, S_2) - 1$, where $\operatorname{maaf}$ is the minimum number of components of an AAF (note: if $P$ is a common pendant subtree, any AAF $\mathcal{A}'$ of $\{S'_1, S'_2\}$ expands to an AAF $\mathcal{A}$ of $\{S_1, S_2\}$ of the same size by substituting $P$ back for $p$). Conversely, let $\mathcal{A}$ be a minimum-size AAF of $\{S_1, S_2\}$, and let $\mathcal{A}_P = \{C \in \mathcal{A} : L(C) \cap L(P) \ne \emptyset\}$. Because $P$ is a pendant subtree of both $S_1$ and $S_2$, at most one component $C^* \in \mathcal{A}_P$ can contain a leaf outside $L(P)$ (since any two such components would both contain the root edge of $P$ in $S_1$ and $S_2$, violating node-disjointness). Moreover, no component $C \notin \mathcal{A}_P$ has an edge $(C', C)$ in $\mathit{IG}(\{S_1, S_2\}, \mathcal{A})$ from any $C' \subseteq L(P)$ (since no leaf outside $L(P)$ lies below any node of $P$ in $S_1$ or $S_2$), and any $C \notin \mathcal{A}_P$ with an edge $(C, C')$ into some $C' \subseteq L(P)$ has the root of $S_t(L(C))$ strictly above the root of $P$ and hence strictly above the root of $S_t(L(C^*))$ (if $C^*$ exists), so $(C, C^*)$ already existed. If $|\mathcal{A}_P| \ge 2$, then replacing $\mathcal{A}_P$ by the single component $L(P)$ (if no $C^*$ exists) or by $L(C^*) \cup L(P)$ (if $C^*$ exists) yields a valid AAF of strictly smaller size: agreement holds because $P$ is an identical pendant subtree attached at the exact same edge in $S_1$ and $S_2$; node-disjointness holds because no component outside $\mathcal{A}_P$ touches $P$; and acyclicity holds because no new edge is created. Contradiction! Thus $|\mathcal{A}_P| = 1$, and collapsing $L(P)$ to $p$ yields an AAF of $\{S'_1, S'_2\}$ of size $|\mathcal{A}|$. $\square$

If after exhaustive collapse $S'_1 = S'_2$ (equivalently $|X'| \le 2$), then $h(S_1, S_2) = 0$ and we either answer immediately (for decision) or output a fixed trivial instance with $m = 3$, $S_1 = ((x_1, x_2), x_3)$, $S_2 = (x_1, (x_2, x_3))$ (for optimization, where $h(S_1, S_2) = 1$, so $h(T_1, T_2, T_3) = 5$). Otherwise, relabelling $X'$ as $X = \{x_1, \dots, x_m\}$ with $m \ge 3$, $\{S_1, S_2\}$ has **no non-trivial common pendant subtrees** and $1 \le h(S_1, S_2) \le m - 1$ (the upper bound $m - 1$ holds because $\{\{\rho\}, \{x_1\}, \dots, \{x_m\}\}$ gives a network of hybridization number $m - 1$ for any two trees on $m$ leaves; in fact $m - 2$ suffices for $m \ge 2$ since $\{\{\rho, x_1\}, \{x_2\}, \dots, \{x_m\}\}$ is an AAF of size $m$).

## Step 2: Construction of $(T_1, T_2, T_3, \mathcal{F})$

Set the buffer length $L = 2m + 4$. Introduce pairwise disjoint sets of fresh leaves:
- $m + 2$ buffer blocks $B_j = (b_{j,1}, b_{j,2}, \dots, b_{j,L})$ for $j = 0, 1, \dots, m + 1$, and
- one bottom leaf $z$.

Set $F_0 = \{\rho, z\} \cup \bigcup_{j=0}^{m+1} B_j$ and $Y = X \cup (F_0 \setminus \{\rho\})$, so $|Y| = m + (m+2)(2m+4) + 1 = 2m^2 + 9m + 9$. (Including $\rho$, the taxon set is $Y \cup \{\rho\}$.) Clearly the construction runs in $O(m^2)$ time.

Define the three rooted binary phylogenetic $Y$-trees (each having root $\rho$ of out-degree $1$ connected to the root of the written expression):
$$\begin{aligned}
T_1 &= \bigl(S_1,\, \operatorname{spine}(B_0, B_1, \dots, B_m, B_{m+1};\, z)\bigr), \\
T_2 &= \operatorname{spine}\bigl(B_0, B_1, \dots, B_m, B_{m+1};\, (S_2, z)\bigr), \\
T_3 &= \operatorname{spine}\bigl(B_0, x_1, B_1, x_2, \dots, B_{m-1}, x_m, B_m, B_{m+1};\, z\bigr).
\end{aligned}$$
Define the partition $\mathcal{F} = \{F_0, \{x_1\}, \{x_2\}, \dots, \{x_m\}\}$ of $Y \cup \{\rho\}$ (so $|\mathcal{F}| = m + 1$).

### Verification of basic properties

1. **No non-trivial common pendant subtrees.** Let $Q$ be a proper pendant subtree of $T_1, T_2, T_3$ with $|L(Q)| \ge 2$ and $L(Q) \subsetneq Y$.
   - If $L(Q) \subseteq X$, then $Q$ is a common pendant subtree of $\{S_1, S_2\}$, impossible by Step 1.
   - If $L(Q)$ contains some leaf $b_{j,t} \in B_j$ or $z$, then since $z$ lies below every $b_{j,t}$ along the right-caterpillar spine of $T_1$, the pendant subtree $Q$ of $T_1$ must contain $z$ and all leaves below $b_{j,t}$ in $T_1$; in particular, $Q$ contains both $b_{m+1,L}$ and $z$. In $T_2$, the unique smallest pendant subtree containing both $b_{m+1,L}$ and $z$ also contains $S_2$ (hence all of $X$). In $T_1$, the smallest pendant subtree containing both $X$ and $z$ is the entire tree $Y$. Contradiction!
   - Thus $L(Q)$ cannot contain any element of $F_0 \setminus \{\rho\}$, nor lie in $X$, so no non-trivial common pendant subtree exists.

2. **$\mathcal{F}$ is an AAF of $\{T_1, T_2, T_3\}$.**
   - For each $t \in \{1,2,3\}$, $T_t | F_0$ is $\rho$ joined to $\operatorname{spine}(B_0, \dots, B_{m+1}; z)$, and $T_t | \{x_i\}$ is the single leaf $x_i$.
   - In $T_1$, $T_1(F_0)$ comprises $\rho$, the root split node, and the spine internal nodes plus leaves of $F_0$; none of these lies in $T_1(\{x_i\}) = \{x_i\}$. In $T_2$, $T_2(F_0)$ comprises $\rho$, the spine internal nodes (including the parent of $S_2$ and $z$), and leaves of $F_0$, disjoint from $\{x_i\}$. In $T_3$, $T_3(F_0)$ comprises $\rho$, the spine internal nodes (including the parents of $x_1, \dots, x_m$), and leaves of $F_0$, disjoint from $\{x_i\}$. Thus the subtrees are node-disjoint in all three trees.
   - In $\mathit{IG}(\{T_1, T_2, T_3\}, \mathcal{F})$, the root of $T_t(F_0)$ is $\rho$, which is a strict ancestor of every $x_i$, and no $x_i$ is an ancestor of any other component. Thus all edges go from $F_0$ to $\{x_i\}$, so $\mathit{IG}$ is acyclic.

## Step 3: Upper Bound and Realization of $\mathcal{F}$

**Lemma 1.** There exists a binary hybridization network $N$ displaying $\{T_1, T_2, T_3\}$ such that $h(N) = m + 1 + h(S_1, S_2)$ and the deletion AAF of $N$ equals $\mathcal{F}$.

*Proof.* Let $M$ be an optimal binary hybridization network displaying $\{S_1, S_2\}$ on $X$, with root $\rho_M$ (out-degree $1$, unique child $c_M$) and $h(M) = h(S_1, S_2)$. Start with the tree $T_0$ formed by $\rho$ connected to $\operatorname{spine}(B_0, \dots, B_{m+1}; z)$:
1. Subdivide the edge leaving $\rho$ with a split node $s_{\mathrm{top}}$, and subdivide the edge entering $z$ with a split node $s_{\mathrm{bot}}$.
2. For each $i \in \{1, \dots, m\}$, subdivide the spine edge of $T_0$ between the parent of $b_{i-1, L}$ and the parent of $b_{i, 1}$ with a split node $s_i$.
3. Add a disjoint copy of $M \setminus \{\rho_M\}$ together with a new reticulation node $r_M$ having incoming edges $(s_{\mathrm{top}}, r_M)$ and $(s_{\mathrm{bot}}, r_M)$ and outgoing edge $(r_M, c_M)$.
4. For each $i \in \{1, \dots, m\}$, let $p_M(x_i)$ be the unique parent of leaf $x_i$ in $M$; replace the edge $(p_M(x_i), x_i)$ by a new reticulation node $r_i$ with incoming edges $(p_M(x_i), r_i)$ and $(s_i, r_i)$, and outgoing edge $(r_i, x_i)$.

The resulting graph $N$ is a DAG (all edges run either inside $T_0$, from $T_0$ to $r_M$ or $r_i$, from $r_M$ into $M \setminus \{\rho_M\}$, inside $M \setminus \{\rho_M\}$, from $M \setminus \{\rho_M\}$ to $r_i$, or from $r_i$ to leaf $x_i$). Every non-leaf non-root node has total degree $3$ (split nodes $s_{\mathrm{top}}, s_{\mathrm{bot}}, s_1, \dots, s_m$ and those of $T_0, M$ have in-degree $1$, out-degree $2$; reticulations $r_M$, those of $M$, and $r_1, \dots, r_m$ have in-degree $2$, out-degree $1$), $\rho$ has in-degree $0$, out-degree $1$, and leaves are precisely $Y$. Its hybridization number is
$$h(N) = |R(M)| + 1 + m = m + 1 + h(S_1, S_2).$$

- *Displays $T_1$:* keep $(s_{\mathrm{top}}, r_M)$, delete $(s_{\mathrm{bot}}, r_M)$; inside $M \setminus \{\rho_M\}$, pick a displaying subtree for $S_1$; for every $i$, keep $(p_M(x_i), r_i)$ and delete $(s_i, r_i)$. Suppressing in-degree-1 out-degree-1 nodes (including $s_{\mathrm{bot}}, s_1, \dots, s_m, r_M, r_1, \dots, r_m$) yields $T_1$.
- *Displays $T_2$:* keep $(s_{\mathrm{bot}}, r_M)$, delete $(s_{\mathrm{top}}, r_M)$; inside $M \setminus \{\rho_M\}$, pick a displaying subtree for $S_2$; for every $i$, keep $(p_M(x_i), r_i)$ and delete $(s_i, r_i)$. Suppressing degree-2 nodes yields $T_2$.
- *Displays $T_3$:* delete $(s_{\mathrm{top}}, r_M)$, $(s_{\mathrm{bot}}, r_M)$, and $(p_M(x_i), r_i)$ for all $i$; keep $(s_i, r_i)$ for all $i$; discard $M \setminus \{\rho_M\}$ and $r_M$ (which reach no leaf). Suppressing degree-2 nodes yields $T_3$.
- *Deletion AAF:* deleting both incoming edges of every reticulation ($r_M$, all reticulations of $M$, and $r_1, \dots, r_m$) disconnects every component inside $\{r_M\} \cup (M \setminus \{\rho_M\})$ from all leaves in $Y \cup \{\rho\}$ (since every $x_i$ is separated by deleting $(p_M(x_i), r_i)$), so all such components are removed. Each $r_i$ together with $x_i$ forms a component with taxon set $\{x_i\}$, and the remaining nodes of $T_0$ form a single component with taxon set $F_0$. Hence the deletion AAF of $N$ is exactly $\mathcal{F}$. $\square$

Note that since $h(S_1, S_2) \le m - 1$, Lemma 1 gives
$$h(T_1, T_2, T_3) \le m + 1 + h(S_1, S_2) \le 2m.$$

## Step 4: Two-Tree Hybridization Number of $\{T_1, T_2\}$

**Lemma 2.** $h(T_1, T_2) = 1 + h(S_1, S_2)$.

*Proof.* First observe a basic triple disagreement: for every $x_i \in X$, every $j \in \{0, \dots, m+1\}$, and any two distinct leaves $b, b' \in B_j$ with $b$ appearing before $b'$ in $B_j$,
$$T_1 | \{x_i, b, b'\} = (x_i, (b, b')) \ne (b, (b', x_i)) = T_2 | \{x_i, b, b'\}. \tag{1}$$

By [BS07], $h(T_1, T_2) = \operatorname{maaf}(T_1, T_2) - 1$. For the upper bound, take a minimum-size AAF $\mathcal{A}_X$ of $\{S_1, S_2\}$ (size $h(S_1, S_2) + 1$) and set $\mathcal{A}_{12} = \{F_0\} \cup \mathcal{A}_X$ (note: omit $\rho$ from the root component of $\mathcal{A}_X$, keeping $\rho \in F_0$). Clearly $F_0$ agrees in $T_1, T_2$, all components of $\mathcal{A}_X$ agree in $T_1, T_2$, all subtrees are node-disjoint, and $\mathit{IG}(\{T_1, T_2\}, \mathcal{A}_{12})$ has all edges from $F_0$ into $\mathcal{A}_X$ (and acyclic inside $\mathcal{A}_X$). Thus $\operatorname{maaf}(T_1, T_2) \le h(S_1, S_2) + 2$.

For the lower bound, let $\mathcal{A}$ be any AAF of $\{T_1, T_2\}$ with $|\mathcal{A}| \le 2m + 1$. Suppose for contradiction that some component $C \in \mathcal{A}$ contains both a leaf $x_i \in X$ and a leaf $y \in F_0$.
- If $y \in \{\rho\} \cup B_0$, then in $T_2$ the leaf $y$ lies strictly above $B_1$ and $x_i$ lies strictly below $B_1$, so $T_2(L(C))$ contains the parent of every leaf $b \in B_1$. Set $j = 1$.
- Otherwise $y \in B_1 \cup \dots \cup B_{m+1} \cup \{z\}$; then in $T_1$ the leaf $x_i$ lies strictly above $B_0$ and $y$ lies strictly below $B_0$, so $T_1(L(C))$ contains the parent of every leaf $b \in B_0$. Set $j = 0$.

In either case, node-disjointness of the subtrees in $T_1$ (or $T_2$) implies that no two leaves of $B_j \setminus L(C)$ can share a component of $\mathcal{A} \setminus \{C\}$, so each leaf of $B_j \setminus L(C)$ is a singleton component of $\mathcal{A}$. Moreover, by (1), $|L(C) \cap B_j| \le 1$. Thus $|\mathcal{A}| \ge 1 + (L - 1) = L = 2m + 4 > 2m + 1$, contradiction.

Therefore no component of $\mathcal{A}$ intersects both $X$ and $F_0$. Write $\mathcal{A}_X = \{C \in \mathcal{A} : L(C) \subseteq X\}$ and $\mathcal{A}_F = \{C \in \mathcal{A} : L(C) \subseteq F_0\}$. Since $S_1$ and $S_2$ agree with the restrictions of $T_1$ and $T_2$ to $X$, $\mathcal{A}_X$ is a forest for both $S_1$ and $S_2$ whose components agree on $S_1$ and $S_2$, and $\mathit{IG}(\{S_1, S_2\}, \mathcal{A}_X)$ is a subgraph of $\mathit{IG}(\{T_1, T_2\}, \mathcal{A})$, hence acyclic. Let $C_0 \in \mathcal{A}_X$ be any source component of $\mathit{IG}(\{S_1, S_2\}, \mathcal{A}_X)$ (which exists since $\mathcal{A}_X$ is non-empty and acyclic). Adding $\rho$ to $C_0$ yields an AAF $\mathcal{A}'_X$ of $\{S_1, S_2\}$ of the same size $|\mathcal{A}_X|$: agreement holds since $\rho$ is the out-degree-1 root of both $S_1$ and $S_2$; node-disjointness holds because if the path from $\rho$ to the root of $S_t(L(C_0))$ ($t \in \{1,2\}$) intersected $S_t(L(C'))$ for some $C' \in \mathcal{A}_X \setminus \{C_0\}$, then the root of $S_t(L(C'))$ would be a strict ancestor of the root of $S_t(L(C_0))$ in $S_t$, creating an edge $(C', C_0)$ in $\mathit{IG}(\{S_1, S_2\}, \mathcal{A}_X)$ and contradicting that $C_0$ is a source; and acyclicity holds because $C_0$ remains a source with $\rho$ as its root. Thus $|\mathcal{A}_X| = |\mathcal{A}'_X| \ge \operatorname{maaf}(S_1, S_2) = h(S_1, S_2) + 1$. Since $|\mathcal{A}_F| \ge 1$ (as $\rho \in F_0$), we get $|\mathcal{A}| = |\mathcal{A}_X| + |\mathcal{A}_F| \ge h(S_1, S_2) + 2$. Hence $\operatorname{maaf}(T_1, T_2) = h(S_1, S_2) + 2$, so $h(T_1, T_2) = 1 + h(S_1, S_2)$. $\square$

## Step 5: Uniqueness of $\mathcal{F}$ and Exact Lower Bound

**Lemma 3 (Buffer Lemma).** Let $N$ be any binary hybridization network displaying $\{T_1, T_2, T_3\}$ with $h(N) \le 2m$, and let $\mathcal{F}'$ be its deletion AAF. Then $\mathcal{F}' = \{G_1, \dots, G_p, \{x_1\}, \dots, \{x_m\}\}$, where $\{G_1, \dots, G_p\}$ is a partition of $F_0$ ($p \ge 1$). In particular, if $|\mathcal{F}'| = m + 1$, then $\mathcal{F}' = \mathcal{F}$.

*Proof.* By Lemma `lem:network-to-aaf` of `arXiv:1402.2136v3`, $|\mathcal{F}'| \le h(N) + 1 \le 2m + 1$.
1. Suppose some $C \in \mathcal{F}'$ contains both $x_i \in X$ and $y \in F_0$. By the exact argument of Lemma 2 (using $T_1, T_2$ and (1)), $|\mathcal{F}'| \ge 1 + (L - 1) = L = 2m + 4 > 2m + 1$, contradiction.
2. Suppose some $C \in \mathcal{F}'$ contains two distinct leaves $x_i, x_j \in X$ with $i < j$. In $T_3$, every leaf $b \in B_i$ lies on the spine strictly between $x_i$ and $x_j$, so $T_3(L(C))$ contains the parent of every leaf $b \in B_i$. By node-disjointness in $T_3$, every leaf in $B_i \setminus L(C)$ forms a singleton component of $\mathcal{F}'$. By (1), $|L(C) \cap B_i| \le 1$. Thus $|\mathcal{F}'| \ge 1 + (L - 1) = L = 2m + 4 > 2m + 1$, contradiction.

Therefore no component of $\mathcal{F}'$ mixes $X$ with $F_0$, and no component contains two elements of $X$. The statement follows. $\square$

**Lemma 4 (Tight Lower Bound).** For every binary hybridization network $N$ displaying $\{T_1, T_2, T_3\}$ with $h(N) \le 2m$, we have $h(N) \ge m + 1 + h(S_1, S_2)$.

*Proof.* Let $k = h(N) = |R(N)| \le 2m$, and let $\mathcal{F}' = \{G_1, \dots, G_p, \{x_1\}, \dots, \{x_m\}\}$ be its deletion AAF (by Lemma 3). Fix displaying subtrees $S_1^*, S_2^*, S_3^*$ of $T_1, T_2, T_3$ in $N$ (each rooted at $\rho$ with leaf set $Y$, suppressing degree-2 vertices yields $T_t$).

**1. Partitioning $R(N)$.** In the forest obtained from $N$ by deleting both incoming edges of every reticulation in $R(N)$, each leaf $x_i$ ($1 \le i \le m$) lies in its own taxon component $\{x_i\}$ (whose root is necessarily a unique reticulation $r_i \in R(N)$, since $\rho \in F_0$). Because distinct components are vertex-disjoint, the $m$ reticulations $R_X = \{r_1, \dots, r_m\}$ are pairwise distinct. Moreover, since no reticulation lies on the tree path from $r_i$ to $x_i$, every directed path from $\rho$ to $x_i$ in $N$ passes through $r_i$. Put $R_0 = R(N) \setminus R_X$, so $|R_0| = k - m$. It suffices to prove $|R_0| \ge h(T_1, T_2) = 1 + h(S_1, S_2)$ (by Lemma 2).

**2. Buffer anchors.** For each $j \in \{0, \dots, m+1\}$, since $|B_j| = L = 2m + 4 > 2m + 1 \ge |\mathcal{F}'|$, by the pigeonhole principle there exist two indices $1 \le t_1(j) < t_2(j) \le L$ such that $b_j := b_{j, t_1(j)}$ and $b'_j := b_{j, t_2(j)}$ belong to the same component $G_{q(j)}$ of $\mathcal{F}'$. In the deletion forest of $N$, $b_j$ and $b'_j$ belong to the same rooted tree component $C_{q(j)}$ containing no reticulation edges; let $u_j$ be the lowest common ancestor of $b_j$ and $b'_j$ in $C_{q(j)}$. Because every vertex on the path in $C_{q(j)}$ from $u_j$ to $b_j$ (except possibly $u_j$) and from $u_j$ to $b'_j$ (except possibly $u_j$) has in-degree $1$ in $N$:
- Every displaying subtree $S_t^*$ ($t \in \{1, 2, 3\}$) contains $u_j$ and the entire tree paths from $u_j$ to $b_j$ and $b'_j$, so $u_j$ is the lowest common ancestor of $b_j$ and $b'_j$ in $S_t^*$ (and corresponds under suppression to the parent of $b_j$ in $T_t$).
- In particular, in every $S_t^*$ ($t \in \{1, 2, 3\}$):
  - $L_{S_1^*}(u_j) = \{b_{j, s} : s \ge t_1(j)\} \cup \bigcup_{r=j+1}^{m+1} B_r \cup \{z\}$ (contains **no** leaf of $X$),
  - $L_{S_2^*}(u_j) = L_{S_1^*}(u_j) \cup X$ (contains **all** leaves of $X$),
  - $L_{S_3^*}(u_j) = L_{S_1^*}(u_j) \cup \{x_r : r > j\}$ (contains $x_r$ iff $r > j$).
- Consequently, $u_0, u_1, \dots, u_{m+1}$ form a strict ancestor chain in each $S_t^*$ ($t = 1, 2, 3$), and hence in the DAG $N$ (no $u_{j'}$ with $j' > j$ can reach $u_j$ in $N$).
- Since $b_j$ is reached from $u_j$ by a path of in-degree-1 vertices in $N$, no reticulation of $N$ lies strictly below $u_j$ on the path to $b_j$.

**3. Slices and matching $I$ into $R_0$.** Each $r_i \in R_X$ lies in $S_1^* \cap S_2^* \cap S_3^*$ and has in-degree $2$ in $N$. Let $a_{i, t}$ denote the unique incoming edge of $r_i$ in $S_t^*$ ($t \in \{1, 2, 3\}$). Set
$$I = \{i \in \{1, \dots, m\} : a_{i, 1} \ne a_{i, 2}\}.$$
For each $i \in \{1, \dots, m\}$, define the $i$-th *slice* in $S_3^*$:
$$\mathcal{S}_i = \{v \in V(S_3^*) : u_{i-1} \text{ is a strict ancestor of } v \text{ in } S_3^*,\text{ and } u_i \text{ is not an ancestor of } v \text{ in } S_3^*\}.$$
Note the following:
- The slices $\mathcal{S}_1, \dots, \mathcal{S}_m$ are **pairwise disjoint**: if $i < j$ and $v \in \mathcal{S}_j$, then $u_{j-1}$ is a strict ancestor of $v$ in $S_3^*$, and since $u_i$ is an ancestor of $u_{j-1}$ in $S_3^*$, $u_i$ is an ancestor of $v$ in $S_3^*$, so $v \notin \mathcal{S}_i$.
- For every $i$, $\mathcal{S}_i \cap R_X = \{r_i\}$: since $x_i \in L_{S_3^*}(u_{i-1}) \setminus L_{S_3^*}(u_i)$, $u_{i-1}$ lies in a component of $F_0$, and $r_i$ is the unique root reticulation of $\{x_i\}$, the path $u_{i-1} \to x_i$ in $S_3^*$ enters $\{x_i\}$ at $r_i$, so $u_{i-1}$ is a strict ancestor of $r_i$ in $S_3^*$ (and similarly $u_{m+1}$ is a strict ancestor of $r_i$ in $S_2^*$); moreover $u_i$ is not an ancestor of $r_i$ in $S_3^*$, so $r_i \in \mathcal{S}_i$. For $j \ne i$, if $j < i$ then $r_j$ reaches $x_j$ in $S_3^*$, so $r_j$ cannot be a descendant of $u_j$ (hence not of $u_{i-1}$); if $j > i$ then $r_j \in \mathcal{S}_j$ is disjoint from $\mathcal{S}_i$.

Call a vertex $v \in \mathcal{S}_i$ **good-1** if $v \in V(S_1^*)$ and either (a) $L_{S_1^*}(v) \subseteq X$ or (b) $u_{m+1}$ is a strict ancestor of $v$ in $S_1^*$.
Call a vertex $v \in \mathcal{S}_i$ **good-2** if $v \in V(S_2^*)$ and $u_{m+1}$ is a strict ancestor of $v$ in $S_2^*$.

For every $i \in I$, since $r_i$ has only two incoming edges in $N$, either $a_{i, 3} = a_{i, 1}$ or $a_{i, 3} = a_{i, 2}$. Let $p_i$ be the tail of $a_{i, 3}$ (so $p_i \in V(S_3^*)$ is a strict ancestor of $r_i$ in $S_3^*$).
- If $a_{i, 3} = a_{i, 1}$: then $p_i \in V(S_1^*)$ and $r_i$ is a child of $p_i$ in $S_1^*$, so $x_i \in L_{S_1^*}(p_i)$. Since $x_i \notin L_{S_1^*}(u_{i-1})$, we have $p_i \ne u_{i-1}$, and hence $p_i \in \mathcal{S}_i$. Moreover, $L_{S_1^*}(p_i) \subseteq X$: if $L_{S_1^*}(p_i)$ contained some leaf $y \in F_0 \setminus \{\rho\}$, then since $x_i \in L_{S_1^*}(p_i)$ and $L_{S_1^*}(u_0)$ contains no leaf of $X$ (while every leaf of $F_0 \setminus \{\rho\}$ either lies in $L_{S_1^*}(u_0)$ or is $b_{0,s}$ with $s < t_1(0)$, whose parent in $T_1$ is a strict ancestor of $u_0$), the vertex $p_i$ would be a strict ancestor of $u_0$ in $S_1^*$; since $u_{i-1}$ is a strict ancestor of $p_i$ in $S_3^*$ and $u_0$ is an ancestor of $u_{i-1}$ in $S_3^*$, this yields a directed cycle in $N$, contradiction! Thus $p_i$ is **good-1** (type (a)).
- If $a_{i, 3} = a_{i, 2}$: then $p_i \in V(S_2^*)$ and $x_i \in L_{S_2^*}(p_i)$. Since $u_{m+1}$ is a strict ancestor of $x_i$ in $S_2^*$, $u_{m+1}$ is an ancestor of $p_i$ in $S_2^*$ (indeed $p_i \ne u_{m+1}$ because $p_i$ is not a descendant of $u_i$ in $S_3^*$, whereas $u_{m+1}$ is a descendant of $u_i$ in $S_3^*$). Moreover $p_i \ne u_{i-1}$, because $u_{i-1}$ is a strict ancestor of $u_{m+1}$ in $S_2^*$, so $u_{m+1}$ cannot be an ancestor of $u_{i-1}$ in $N$. Hence $p_i \in \mathcal{S}_i$ and $p_i$ is **good-2**.

Therefore, for every $i \in I$, the set of vertices in $\mathcal{S}_i$ that are good-1 or good-2 is non-empty (it contains $p_i$). Choose $v_i \in \mathcal{S}_i$ to be a **topologically minimal** vertex in $N$ (i.e., with no strict ancestor in $\mathcal{S}_i$ that is good-1 or good-2) among those that are good-1 or good-2. Since $p_i$ is a strict ancestor of $r_i$, we have $v_i \ne r_i$; hence $v_i \in \mathcal{S}_i \setminus R_X$, so **$v_i \in R_0$** once we verify $d^-_N(v_i) = 2$ below. Since the slices $\mathcal{S}_1, \dots, \mathcal{S}_m$ are pairwise disjoint, the vertices $\{v_i : i \in I\}$ are **pairwise distinct**.

Let $e_i = (q_i, v_i)$ be the unique incoming edge of $v_i$ in $S_3^*$. Note $q_i \in \mathcal{S}_i \cup \{u_{i-1}\}$. We claim:
- **(i) If $v_i$ is good-1, then $e_i \notin E(S_1^*)$.**
  Suppose for contradiction $e_i \in E(S_1^*)$, so $q_i \in V(S_1^*)$.
  - *If $v_i$ satisfies good-1(a) ($L_{S_1^*}(v_i) \subseteq X$):* then $L_{S_1^*}(q_i)$ contains some $x_r \in X$. Hence $q_i \ne u_{i-1}$ (as $L_{S_1^*}(u_{i-1}) \cap X = \emptyset$), so $q_i \in \mathcal{S}_i$. By the exact cycle argument used for $p_i$ (if $L_{S_1^*}(q_i)$ met $F_0 \setminus \{\rho\}$, then $q_i$ would be a strict ancestor of $u_0$ in $S_1^*$, contradicting $u_0 \preceq u_{i-1} \prec q_i$ in $S_3^*$), we get $L_{S_1^*}(q_i) \subseteq X$. Thus $q_i \in \mathcal{S}_i$ is good-1, contradicting minimality of $v_i$!
  - *If $v_i$ satisfies good-1(b) ($u_{m+1}$ strict ancestor of $v_i$ in $S_1^*$):* since $e_i = (q_i, v_i) \in E(S_1^*)$, $u_{m+1}$ is an ancestor of $q_i$ in $S_1^*$. We cannot have $q_i = u_{m+1}$ (as $u_{m+1}$ is a descendant of $u_i$ in $S_3^*$, whereas $q_i \in \mathcal{S}_i \cup \{u_{i-1}\}$ is not). We cannot have $q_i = u_{i-1}$ (as $u_{i-1}$ is a strict ancestor of $u_{m+1}$ in $N$, forbidding $u_{m+1} \prec u_{i-1}$). Thus $q_i \in \mathcal{S}_i$ and $u_{m+1}$ is a strict ancestor of $q_i$ in $S_1^*$, so $q_i$ is good-1, contradicting minimality of $v_i$!
- **(ii) If $v_i$ is good-2, then $e_i \notin E(S_2^*)$.**
  Suppose for contradiction $e_i \in E(S_2^*)$, so $u_{m+1}$ is an ancestor of $q_i$ in $S_2^*$. Again $q_i \ne u_{m+1}$ (as $q_i$ is not a descendant of $u_i$ in $S_3^*$) and $q_i \ne u_{i-1}$ (as $u_{i-1} \prec u_{m+1}$ in $N$). Thus $q_i \in \mathcal{S}_i$ is good-2, contradicting minimality of $v_i$!

In particular, since $v_i \in V(S_1^* \cup S_2^*)$ (and $v_i \ne \rho$), $v_i$ has an incoming edge in $E(S_1^*)$ (if good-1) or $E(S_2^*)$ (if good-2) distinct from $e_i$; hence $d^-_N(v_i) = 2$ and **$v_i \in R_0$**!

**4. Extracting a 2-tree network $H'$ for $\{T_1, T_2\}$ with $h(H') \le |R_0|$.**
Form the subgraph $H = S_1^* \cup S_2^*$ of $N$ (with vertex set $V(S_1^*) \cup V(S_2^*)$ and edge set $E(S_1^*) \cup E(S_2^*)$). Then $H$ is a DAG rooted at $\rho$ with leaf set $Y$, maximum in-degree at most $2$, and set of in-degree-2 vertices $R(H) \subseteq R_0 \cup \{r_i : i \in I\}$, so $|R(H)| \le |R_0| + |I|$. Partition $I = A \sqcup B$, where:
- $A = \{i \in I : e_i \notin E(S_1^*) \cup E(S_2^*)\}$. For every $i \in A$, since $d^-_N(v_i) = 2$ and $e_i \notin E(H)$, we already have $d^-_H(v_i) \le 1$, so $v_i \notin R(H)$.
- $B = I \setminus A$. For every $i \in B$, by (i) and (ii), $v_i$ cannot be both good-1 and good-2 (else $e_i \notin E(S_1^*) \cup E(S_2^*)$), and $v_i$ has $d^-_H(v_i) = 2$, with one incoming edge in $E(S_1^*) \setminus E(S_2^*)$ and one in $E(S_2^*) \setminus E(S_1^*)$. Specifically, each $i \in B$ falls into one of three cases:
  - **(B1a):** $v_i$ is good-1(a) (so $L_{S_1^*}(v_i) \subseteq X$) and not good-2 (so $u_{m+1}$ is not an ancestor of $v_i$ in $S_2^*$; note $v_i \ne u_{m+1}$ as $v_i \in \mathcal{S}_i$);
  - **(B1b):** $v_i$ is good-1(b) (so $u_{m+1}$ is a strict ancestor of $v_i$ in $S_1^*$, whence $L_{S_1^*}(v_i) \cap X = \emptyset$) and not good-2 (so $u_{m+1}$ is not an ancestor of $v_i$ in $S_2^*$, and $v_i \ne u_{m+1}$);
  - **(B2):** $v_i$ is good-2 (so $u_{m+1}$ is a strict ancestor of $v_i$ in $S_2^*$) and not good-1 (so $u_{m+1}$ is not an ancestor of $v_i$ in $S_1^*$, $v_i \ne u_{m+1}$, and $L_{S_1^*}(v_i) \cap X = \emptyset$ — indeed, if $L_{S_1^*}(v_i)$ contained some $x_r \in X$, the cycle argument of Step 3 gives $L_{S_1^*}(v_i) \subseteq X$, making $v_i$ good-1(a)!).

Notice that $R(H) \subseteq (R_0 \setminus \{v_i : i \in A\}) \cup \{r_i : i \in I\}$, so $|R(H)| \le |R_0| - |A| + |I| = |R_0| + |B|$.

We now eliminate the vertices $\{v_i : i \in B\}$ from $R(H)$ **one by one**, maintaining the following invariants on $(H, S_1^*, S_2^*, u_{m+1}, B_{\mathrm{rem}})$:
- (I1) $H$ is a DAG with $V(H) = V(S_1^*) \cup V(S_2^*)$ and $E(H) = E(S_1^*) \cup E(S_2^*)$, where $S_1^*$ and $S_2^*$ are rooted trees rooted at $\rho$ with leaf set $Y$ whose suppressions are isomorphic to $T_1$ and $T_2$, respectively.
- (I2) $u_{m+1} \in V(S_1^*) \cap V(S_2^*)$ satisfies $L_{S_1^*}(u_{m+1}) = \{b_{m+1, s} : s \ge t_1(m+1)\} \cup \{z\}$, $L_{S_2^*}(u_{m+1}) = L_{S_1^*}(u_{m+1}) \cup X$, and leaf $b_{m+1} = b_{m+1, t_1(m+1)}$ is reachable from $u_{m+1}$ by a directed path $P_{b} \subseteq S_1^* \cap S_2^*$ all of whose vertices except possibly $u_{m+1}$ have in-degree $1$ in $H$.
- (I3) Every $v \in B_{\mathrm{rem}}$ has $d^-_H(v) = 2$ (one incoming edge in $E(S_1^*) \setminus E(S_2^*)$, one in $E(S_2^*) \setminus E(S_1^*)$) and satisfies (B1a), (B1b), or (B2) with respect to $(S_1^*, S_2^*, u_{m+1})$.

Clearly all three invariants hold initially with $B_{\mathrm{rem}} = \{v_i : i \in B\}$.

*Unlinking step.* Pick any $v \in B_{\mathrm{rem}}$. Define $D(v) \subseteq V(H)$ to be the set of all vertices $w$ reachable from $v$ by a directed path $v = w_0 \to w_1 \to \dots \to w_\ell = w$ ($\ell \ge 0$) whose edges all lie in $E(S_1^*) \cap E(S_2^*)$ and whose internal/terminal vertices $w_1, \dots, w_\ell$ all have $d^-_H(w_r) = 1$.

Check four facts about $D(v)$:
1. **$u_{m+1} \notin D(v)$:** In (B1a), $L_{S_1^*}(v) \subseteq X$ whereas $b_{m+1} \in L_{S_1^*}(u_{m+1}) \cap F_0$, so $u_{m+1}$ is not reachable from $v$ in $S_1^*$. In (B1b), $u_{m+1}$ is a strict ancestor of $v$ in $S_1^*$, so cannot be reached from $v$ in the DAG $H$. In (B2), $u_{m+1}$ is a strict ancestor of $v$ in $S_2^*$, so cannot be reached from $v$ in the DAG $H$.
2. **$D(v) \cap (B_{\mathrm{rem}} \setminus \{v\}) = \emptyset$:** Every $w \in D(v) \setminus \{v\}$ has $d^-_H(w) = 1$, whereas every $v' \in B_{\mathrm{rem}}$ has $d^-_H(v') = 2$.
3. **$D(v) \cap V(P_b) = \emptyset$:** We have $u_{m+1} \notin D(v)$ by (1). If some $w \in V(P_b) \setminus \{u_{m+1}\}$ belonged to $D(v)$, then the unique path from $v$ to $w$ in $D(v)$ uses only in-degree-1 vertices after $v$; tracing backwards from $w$ along the unique in-degree-1 path $P_b$ must reach $u_{m+1}$ before encountering any vertex of in-degree $2$ (namely $v$), forcing $u_{m+1} \in D(v)$, contradicting (1)!
4. **$D(v) \cap Y = \emptyset$:** Suppose for contradiction some leaf $y \in Y$ lies in $D(v)$, via a path $P \subseteq S_1^* \cap S_2^*$ from $v$ to $y$ contained in $D(v)$. In particular, $P$ is a subpath of the unique root-to-$y$ path in both $S_1^*$ and $S_2^*$, and $y \ne b_{m+1}$ by (3).
   - In **(B1a)**: since $P \subseteq S_1^*$, $y \in L_{S_1^*}(v) \subseteq X$. By (I2), $u_{m+1}$ lies on the root-to-$y$ path in $S_2^*$. Since $u_{m+1}$ is not an ancestor of $v$ in $S_2^*$ (by (B1a)), $u_{m+1}$ must lie on $P \subseteq D(v)$, contradicting (1).
   - In **(B1b)**: since $P \subseteq S_1^*$ and $u_{m+1}$ is a strict ancestor of $v$ in $S_1^*$, we have $y \in L_{S_1^*}(u_{m+1}) \setminus \{b_{m+1}\} = \{b_{m+1, s} : s > t_1(m+1)\} \cup \{z\} \subseteq L_{S_2^*}(u_{m+1})$. Thus $u_{m+1}$ lies on the root-to-$y$ path in $S_2^*$. Since $u_{m+1}$ is not an ancestor of $v$ in $S_2^*$ (by (B1b)), $u_{m+1}$ must lie on $P \subseteq D(v)$, contradicting (1).
   - In **(B2)**: since $P \subseteq S_2^*$ and $u_{m+1}$ is a strict ancestor of $v$ in $S_2^*$, we have $y \in L_{S_2^*}(u_{m+1}) \setminus \{b_{m+1}\}$. Also $y \in L_{S_1^*}(v)$, and $L_{S_1^*}(v) \cap X = \emptyset$ (by (B2)), so $y \in L_{S_2^*}(u_{m+1}) \setminus (X \cup \{b_{m+1}\}) = \{b_{m+1, s} : s > t_1(m+1)\} \cup \{z\} \subseteq L_{S_1^*}(u_{m+1})$. Thus $u_{m+1}$ lies on the root-to-$y$ path in $S_1^*$. Since $u_{m+1}$ is not an ancestor of $v$ in $S_1^*$ (by (B2)), $u_{m+1}$ must lie on $P \subseteq D(v)$, contradicting (1).

Now construct $H'$ from $H$ by splitting every vertex $w \in D(v)$ into two copies $(w, 1)$ and $(w, 2)$:
- The two incoming edges of $v$, namely $f_1 = (a_1, v) \in E(S_1^*) \setminus E(S_2^*)$ and $f_2 = (a_2, v) \in E(S_2^*) \setminus E(S_1^*)$ (note $a_1, a_2 \notin D(v)$ by acyclicity), become $(a_1, (v, 1))$ and $(a_2, (v, 2))$.
- Every edge $(w, w')$ with $w, w' \in D(v)$ lies in $E(S_1^*) \cap E(S_2^*)$ (since $d^-_H(w') = 1$ and $w' \in D(v)$ has an incoming edge in $E(S_1^*) \cap E(S_2^*)$), and becomes the two edges $((w, 1), (w', 1))$ and $((w, 2), (w', 2))$.
- Every edge $(w, u)$ with $w \in D(v)$ and $u \notin D(v)$ cannot lie in $E(S_1^*) \cap E(S_2^*)$: if it did, then since $u \notin D(v)$ we would have $d^-_H(u) = 2$, which is impossible because every vertex of in-degree $2$ in $H = S_1^* \cup S_2^*$ has one incoming edge in $E(S_1^*) \setminus E(S_2^*)$ and one in $E(S_2^*) \setminus E(S_1^*)$. Thus $(w, u)$ is replaced by $((w, 1), u)$ if $(w, u) \in E(S_1^*) \setminus E(S_2^*)$, and by $((w, 2), u)$ if $(w, u) \in E(S_2^*) \setminus E(S_1^*)$.
- All other vertices and edges are unchanged. Update $S_t^*$ ($t = 1, 2$) by replacing every $w \in D(v)$ with $(w, t)$.

Verify invariants (I1)–(I3) for $(H', S_1'^*, S_2'^*, u_{m+1}, B_{\mathrm{rem}} \setminus \{v\})$:
- **(I1):** The projection $\pi : V(H') \to V(H)$ sending $(w, 1), (w, 2) \mapsto w$ and fixing $V(H) \setminus D(v)$ is a graph homomorphism, so $H'$ is a DAG (any cycle projects to a cycle in $H$). Clearly $S_t'^*$ is isomorphic to $S_t^*$ via $\pi$ (preserving $\rho \notin D(v)$ and $Y$ since $Y \cap D(v) = \emptyset$), and $H' = S_1'^* \cup S_2'^*$.
- **(I2):** Holds verbatim since $V(P_b) \cap D(v) = \emptyset$, $u_{m+1} \notin D(v)$, and $\pi$ preserves $S_1^*, S_2^*$.
- **(I3):** Every $v' \in B_{\mathrm{rem}} \setminus \{v\}$ satisfies $v' \notin D(v)$, keeps the exact same in-degree $2$ and incoming edge colors, and its leaf sets and ancestor relations with $u_{m+1}$ in $S_1'^*, S_2'^*$ are identical to those in $S_1^*, S_2^*$ via $\pi$.
- **Reticulation count:** $d^-_{H'}((v, 1)) = d^-_{H'}((v, 2)) = 1$, every $(w, 1), (w, 2)$ for $w \in D(v) \setminus \{v\}$ has in-degree $1$, and every $u \notin D(v)$ keeps $d^-_{H'}(u) = d^-_H(u)$. Therefore $|R(H')| = |R(H)| - 1$!

Repeating this unlinking step $|B|$ times produces a DAG $H^*$ rooted at $\rho$ with leaf set $Y$, maximum in-degree at most $2$, displaying both $T_1$ and $T_2$, and satisfying
$$|R(H^*)| = |R(H)| - |B| \le (|R_0| + |B|) - |B| = |R_0|.$$
(If $d^+_{H^*}(\rho) > 1$, attach a new root $\rho'$ with a single edge $(\rho', \rho)$; if $H^*$ has parallel edges, keep one copy of each; suppress all in-degree-1 out-degree-1 vertices. None of these operations increases $h(H^*) = \sum_{v : d^-(v) \ge 2}(d^-(v)-1) \le |R(H^*)|$, and the resulting network displays both $T_1$ and $T_2$.) Converting to a binary network with the same hybridization number (by standard refinement, `preliminaries.tex` L11) gives
$$1 + h(S_1, S_2) = h(T_1, T_2) \le h(H^*) \le |R_0| = h(N) - m,$$
so $h(N) \ge m + 1 + h(S_1, S_2)$. $\square$

## Step 6: Conclusion of NP-Hardness

Combining Lemmas 1 and 4:
- $h(T_1, T_2, T_3) = m + 1 + h(S_1, S_2) \le 2m$.
- By Lemma 1, there exists an optimal binary hybridization network $N$ displaying $\{T_1, T_2, T_3\}$ with $h(N) = h(T_1, T_2, T_3) = m + 1 + h(S_1, S_2)$ whose deletion AAF is exactly $\mathcal{F}$.
- Moreover, $\min\{h(N) : N \text{ displays } \{T_1, T_2, T_3\},\; \operatorname{delAAF}(N) = \mathcal{F}\} = h(T_1, T_2, T_3) = m + 1 + h(S_1, S_2)$.

*(Note: Lemma 3 additionally shows that every optimal hybridization network $N$ for $\{T_1, T_2, T_3\}$ has deletion AAF of the form $\{G_1, \dots, G_p, \{x_1\}, \dots, \{x_m\}\}$ for some partition $\{G_1, \dots, G_p\}$ of $F_0$; this is strictly stronger than needed, since `concl.tex` L55–L57 asks only about being given the deletion AAF of an optimal hybridization network for the three input trees.)*

Finally, given any instance $(S_1, S_2, q)$ of 2-tree **Minimum Hybridization**, Step 1 reduces it in polynomial time to either a trivial $S_1 = S_2$ instance (decided immediately) or a pair with no non-trivial common pendant subtrees on $m \ge 3$ leaves. Step 2 outputs $(T_1, T_2, T_3, \mathcal{F})$ in $O(m^2)$ time such that:
- $\{T_1, T_2, T_3\}$ has no non-trivial common pendant subtrees,
- $\mathcal{F}$ is the deletion AAF of an optimal hybridization network for $\{T_1, T_2, T_3\}$ (by Lemmas 1 and 4), and
- $h(S_1, S_2) \le q \iff h(T_1, T_2, T_3) \le m + 1 + q$.

Since 2-tree **Minimum Hybridization** is NP-hard [BS07], **3-Tree Recon From Deletion AAF** is NP-hard. Moreover, the associated promise decision problem lies in NP (taking the union of three displaying subtrees yields a network with at most $O(|Y|)$ vertices after suppressing redundant nodes, and checking acyclicity, degree constraints, displaying $T_1, T_2, T_3$ via edge-selection certificates, and $\operatorname{delAAF}(N) = \mathcal{F}$ takes polynomial time), so the decision version is NP-complete. $\blacksquare$

## Related Work

Linz & Semple [LS19] proved NP-completeness of `Scoring Optimum Forest` as a special instance of the conjecture in `arXiv:1402.2136v3` (`[vIKLWZ16, p. 1626]`), specifically for the **tree-child** hybridization number $h_{\mathrm{tc}}(\mathcal{P})$ and an **unbounded** number of input trees $|\mathcal{P}| = q + 1 \ge 3$. Our proof settles the conjecture as originally stated: **unrestricted** hybridization number $h(\mathcal{T})$ on **fixed $|\mathcal{T}| = 3$** rooted binary phylogenetic trees.

## References

- **[BS07]** M. Bordewich and C. Semple, *Computing the minimum number of hybridization events for a consistent evolutionary history*, Discrete Applied Mathematics **155**(8) (2007), 914–928. `doi:10.1016/j.dam.2006.08.008`.
- **[LS19]** S. Linz and C. Semple, *Attaching leaves and picking cherries to characterise the hybridisation number for a set of phylogenies*, Advances in Applied Mathematics **105** (2019), 102–129 (`arXiv:1712.04131`). `doi:10.1016/j.aam.2019.01.004`.
- **[vIKLWZ16]** L. van Iersel, S. Kelk, N. Lekić, C. Whidden, and N. Zeh, *Hybridization number on three rooted binary trees is EPT*, SIAM Journal on Discrete Mathematics **30**(3) (2016), 1607–1631 (`arXiv:1402.2136v3`). `doi:10.1137/15M1036579`.
