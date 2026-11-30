# Polynomial-Time Algorithm for Unrestricted Vertex Cover Reconfiguration on Cactus Graphs

## 1. Problem Statement & Main Result

### Exact Primary-Source Statement
From Amer E. Mouawad, Naomi Nishimura, Venkatesh Raman, and Sebastian Siebertz, *"Vertex Cover Reconfiguration and Beyond"*, `arXiv:1402.4926` (`vcrecon_full3.tex`) / *ISAAC 2014* LNCS 8892:452–463 (`DOI:10.1007/978-3-319-13075-0_36`) / *Algorithms* 11(2):20 (2018, `DOI:10.3390/a11020020`), **Section 7 (Conclusions, `L1700`, `L1709–1710`)**:

> It remains open whether we can solve VCR in polynomial time on cactus graphs without any restrictions on the size of $S$ and $T$.

And **Section 5, Subsection 5.2 (`\subsection{Cactus Graphs}`, `L814`, `L1086–1089`)**, immediately following `Theorem theorem-cactus` (which solves the restricted case $|S|, |T| \le k - 2$):

> It remains open whether we can solve the VCR problem in polynomial time on cactus graphs without any restrictions on the size of $S$ and $T$. For instance, it is unclear if we can always determine (in polynomial time) whether a vertex cover of size $k - 1$ can be transformed into a vertex cover of size $k - 2$ and, if so, whether we can find the shortest reconfiguration sequence.

### Formal Definition (`vcrecon_full3.tex`, `L233–240`, `L815`)
A **cactus graph** $G = (V, E)$ is a simple connected undirected graph on $n = |V|$ vertices in which every edge belongs to at most one simple cycle. An instance of **Vertex Cover Reconfiguration (`VCR`)** is a tuple $(G, S, T, k, \ell)$ where $k, \ell \ge 0$ are integers and $S, T \subseteq V$ are vertex covers of $G$ of size at most $k$. The reconfiguration graph $\mathcal{R}_{\mathsf{VC}}(G, 0, k)$ has as its nodes all vertex covers $C \subseteq V$ with $|C| \le k$, with an edge between $C$ and $C'$ iff $|C \triangle C'| = 1$ (addition or removal of a single vertex). The task is to decide whether there exists a reconfiguration sequence $S = C_0, C_1, \dots, C_{\ell'} = T$ in $\mathcal{R}_{\mathsf{VC}}(G, 0, k)$ of length $\ell' \le \ell$ (and to construct a shortest such sequence when reachable).

### Main Result
We resolve the open problem in the **affirmative** in full generality:

**Theorem 1 (Unrestricted `VCR` on Cactus Graphs is in $\mathsf{P}$).**
*Given an $n$-vertex cactus graph $G$, integers $k, \ell \ge 0$, and arbitrary vertex covers $S, T \subseteq V(G)$ of size at most $k$, one can compute the exact shortest reconfiguration distance $\operatorname{dist}_{\mathcal{R}_{\mathsf{VC}}(G, 0, k)}(S, T) \in \mathbb{Z}_{\ge 0} \cup \{\infty\}$ (hence decide $(G, S, T, k, \ell)$) and construct a shortest reconfiguration sequence from $S$ to $T$ (whenever reachable) in **$O(n^3)$ time**. Specifically, exact shortest-distance computation runs in:*
- *$O(n)$ time when $|S|, |T| \le k - 1$ (resolving the Section 5.2 size-$(k-1)$-to-$(k-2)$ question in $O(n)$ time for distance/reachability and $O(n^2)$ time for sequence construction),*
- *$O(n^2)$ time when $\max(|S|, |T|) = k$ and $\min(|S|, |T|) \le k - 1$, and*
- *$O(n^3)$ time when $|S| = |T| = k$.*

*(Remark: The entire proof and algorithm depend only on the property that every edge of $G$ lies in at most one simple cycle, and therefore extend directly to disconnected cactus graphs in the same $O(n^3)$ time by merging connected-component roots.)*

---

## 2. Complement Independent-Set Formulation & Known Highway Theorem

Let $G = (V, E)$ be a cactus graph on $n$ vertices and let $k \ge 0$. For any subset $C \subseteq V$, $C$ is a vertex cover of $G$ iff its complement $I(C) := V \setminus C$ is an **independent set** of $G$, with $|C| \le k \iff |I(C)| \ge n - k$ and $|C \triangle C'| = |I(C) \triangle I(C')|$.

Define the threshold parameter
$$s := n - k + 1.$$
In terms of independent sets, the nodes of $\mathcal{R}_k(G) := \mathcal{R}_{\mathsf{VC}}(G, 0, k)$ are all independent sets $I \subseteq V$ of size $|I| \ge s - 1$, stratified into three regimes:
- **Level $k$:** $|I| = s - 1$ (corresponding to $|C| = k$);
- **Level $k - 1$:** $|I| = s$ (corresponding to $|C| = k - 1$);
- **The Highway $\mathrm{HW}$ (Level $\le k - 2$):** $\mathrm{HW} := \{I \text{ independent in } G : |I| \ge s + 1\}$ (corresponding to $|C| \le k - 2$).

We recall the restricted cactus theorem of Mouawad–Nishimura–Raman–Siebertz (`vcrecon_full3.tex`, `Lemmas lemma-preserv-seq, lemma-cactus-seq, lemma-cactus-preserv-seq, must-fix-labels` & `Theorem theorem-cactus`, `L641–694`, `L866–1083`), restated in independent-set notation:

**Proposition 1 (Highway Theorem; Mouawad et al. 2018, Theorem `theorem-cactus`).**
*Let $G$ be a cactus graph and let $I^*, J^* \in \mathrm{HW}$ (i.e., $|I^*|, |J^*| \ge s + 1$). Then $I^*$ and $J^*$ are connected in $\mathcal{R}_k(G)$ with exact shortest distance*
$$\operatorname{dist}_{\mathcal{R}_k(G)}(I^*, J^*) = |I^* \triangle J^*|,$$
*and a shortest reconfiguration sequence from $I^*$ to $J^*$ can be computed in $O(n^2)$ time.*

*(Self-contained proof summary: For any two independent sets $I, J \in \mathrm{HW}$ with $I \neq J$, let $H = G[I \triangle J]$ with bipartition $(A, B) = (I \setminus J, J \setminus I)$. Assuming w.l.o.g. $|B| \ge |A|$ (else swap $I, J$), the bipartite cactus $H$ has $|E(H)| = |A| + |B| - c(H) + |\mathcal{C}(H)|$, where a maximal matching $\mathcal{M}(H)$ can contain an edge from every cycle so $|\mathcal{C}(H)| \le |\mathcal{M}(H)| \le \min(|A|, |B|)$ (`Proposition obs-cycle-matching`), and each vertex of degree $d$ lies in at most $\lfloor d/2 \rfloor$ cycles; counting edges incident to $B$ forces either (i) a vertex $b \in B$ with $\deg_H(b) \le 1$ (giving a $0$- or $1$-bounded prefix: $+b$, or $-a$ then $+b$), or (ii) an even cycle $Y$ in $H$ whose vertices in $B$ all have $\deg_H(b) = 2$ (giving a $2$-bounded prefix removing two neighbors of $b_0 \in Y \cap B$ and alternating $+b_j, -a_{j+1}$ around $Y$). Since $|I| \ge s + 1$, dropping size by at most $2$ stays $\ge s - 1$. Iterating reduces $|I \triangle J|$ strictly without touching any vertex twice, yielding exact length $|I^* \triangle J^*|$ in $O(n^2)$ time.)*

---

## 3. Combinatorial Characterization of Zero-Detour Exits & Direct Slides

In any walk in $\mathcal{R}_k(G)$ that stays in sizes $\{s, s - 1\}$, vertices must alternate strictly between size $s$ and size $s - 1$: every two consecutive steps from a size-$s$ independent set $I$ take the form $I \xrightarrow{-u} I \setminus \{u\} \xrightarrow{+v} (I \setminus \{u\}) \cup \{v\}$. When $uv \in E(G)$, this $2$-step move is an independent-set **token slide** $u \to v$. When $uv \notin E(G)$, $v$ has no neighbor in $I$, so $I \cup \{v\} \in \mathrm{HW}$ is immediately reachable in $1$ step.

**Definition 1 (Zero-Detour Token-Sliding Exit $\mathrm{ZeroExit}(I)$ and Dependency Digraph $D(M)$).**
Let $G = (V, E)$ be any graph and let $I \subseteq V$ be an independent set of size $s$. A size-$(s+1)$ independent set $w \subseteq V$ belongs to $\mathrm{ZeroExit}(I)$ if, writing $A_X := I \setminus w \subseteq I$ and $B_X := w \setminus I \subseteq V \setminus I$, there exist a vertex $z^* \in B_X$ and a matching $M \subseteq E(G[A_X \cup B_X])$ saturating $A_X$ and $B_X \setminus \{z^*\}$ (so $|B_X| = |A_X| + 1$) such that:
1. $B_X$ is an independent set in $G$;
2. $N_G(B_X) \cap I \subseteq A_X$; and
3. $G[A_X \cup B_X]$ contains **no $M$-alternating cycle**.

We call $(A_X, B_X, M, z^*)$ a **peeling witness** for $w \in \mathrm{ZeroExit}(I)$. Given any matching $M = \{a_1 b_1, \dots, a_m b_m\}$ between disjoint sets $A_X \subseteq I$ and $B_X \subseteq V \setminus I$, define its **dependency digraph** $D(M)$ on vertex set $M$ by adding a directed edge $(a_j, b_j) \to (a_i, b_i)$ whenever $j \neq i$ and $a_j b_i \in E(G)$.

**Lemma 1 (Exact Realizability of $\mathrm{ZeroExit}(I)$).**
*Let $I$ be an independent set of size $s$ in any graph $G$, and let $w \subseteq V$ have size $s + 1$. Then $w \in \mathrm{ZeroExit}(I)$ if and only if there exists a reconfiguration walk in $\mathcal{R}_k(G)$ of exact length $|I \triangle w| = 2m + 1$ of the form*
$$I = I_0 \xrightarrow{-a_1} J_1 \xrightarrow{+b_1} I_1 \xrightarrow{-a_2} \cdots \xrightarrow{+b_m} I_m \xrightarrow{+z^*} w$$
*in which every $2$-step move satisfies $a_i b_i \in E(G)$ (a token slide) and $|I_i| = s$, $|J_i| = s - 1$. Moreover, given a peeling witness $(A_X, B_X, M, z^*)$, such a walk is constructible in $O(|V| + |E|)$ time.*

*Proof.*
($\Rightarrow$) Suppose $(A_X, B_X, M, z^*)$ satisfies Conditions (1)–(3) with $|M| = m$. We claim $D(M)$ is acyclic. Indeed, any directed cycle in $D(M)$ contains a simple directed cycle $(a_{i_0}, b_{i_0}) \to (a_{i_1}, b_{i_1}) \to \cdots \to (a_{i_{r-1}}, b_{i_{r-1}}) \to (a_{i_0}, b_{i_0})$ of length $r \ge 2$. Since the edges of $M$ are vertex-disjoint and $A_X \cap B_X = \emptyset$, the $2r$ vertices $b_{i_0}, a_{i_0}, b_{i_1}, a_{i_1}, \dots, b_{i_{r-1}}, a_{i_{r-1}}$ are pairwise distinct and form a simple $M$-alternating cycle of length $2r$ in $G[A_X \cup B_X]$, contradicting Condition (3).

Hence $D(M)$ is a DAG. Compute a topological ordering $(a_1, b_1), \dots, (a_m, b_m)$ of $D(M)$ via Kahn's algorithm in $O(|V| + |E|)$ time, so every edge $a_j b_i \in E(G)$ with $j \neq i$ satisfies $j < i$. Define $I_j := (I \setminus \{a_1, \dots, a_j\}) \cup \{b_1, \dots, b_j\}$ and $J_j := I_{j-1} \setminus \{a_j\}$ for $1 \le j \le m$. Clearly $|I_j| = s$, $|J_j| = s - 1$, and $a_j b_j \in M \subseteq E(G)$. For independence of $I_j$, check $N_G(b_j) \cap J_j = \emptyset$:
- $N_G(b_j) \cap \{b_1, \dots, b_{j-1}\} = \emptyset$ by Condition (1);
- $N_G(b_j) \cap (I \setminus A_X) = \emptyset$ by Condition (2);
- $N_G(b_j) \cap \{a_{j+1}, \dots, a_m\} = \emptyset$ since $a_q b_j \in E(G)$ ($q \neq j$) implies $(a_q, b_q) \to (a_j, b_j)$ in $D(M)$, so $q < j$.

Finally, $w = I_m \cup \{z^*\} = (I \setminus A_X) \cup B_X$ has size $s + 1$ and is independent by Conditions (1) and (2). Since all vertices of $A_X \cup B_X$ are distinct and flipped once, the walk has length $2m + 1 = |I \triangle w|$.

($\Leftarrow$) Conversely, given such a zero-detour walk of length $|I \triangle w| = 2m + 1$, no vertex is touched twice, so $A_X = \{a_1, \dots, a_m\} \subseteq I$, $B_X = \{b_1, \dots, b_m, z^*\} \subseteq V \setminus I$, and $M = \{a_1 b_1, \dots, a_m b_m\} \subseteq E(G[A_X \cup B_X])$ is a matching saturating $A_X$ and $B_X \setminus \{z^*\}$. Since $w = (I \setminus A_X) \cup B_X$ is independent, $B_X$ is independent and $N_G(B_X) \cap (I \setminus A_X) = \emptyset$, establishing (1) and (2). For any $i \neq j$ with $a_j b_i \in E(G)$, $a_j$ must already have been removed before $b_i$ is added, so $j < i$; thus $1, \dots, m$ is a topological ordering of $D(M)$, which rules out any directed cycle in $D(M)$ and hence any $M$-alternating cycle in $G[A_X \cup B_X]$. $\square$

**Lemma 2 (Confluent Linear-Time Decision for Direct Token-Sliding Walks at Level $k - 1$).**
*Let $I_S, I_T$ be independent sets of size $s$ in any graph $G$, and let $H := G[A \cup B]$ where $A := I_S \setminus I_T$ and $B := I_T \setminus I_S$ ($|A| = |B| = m$). Define $\mathrm{DirectSlide}(I_S, I_T)$ to hold iff $H$ admits a perfect matching $M$ with no $M$-alternating cycle (equivalently, by the exact argument of Lemma 1 without $z^*$, iff there is a zero-detour token-sliding walk $I_S \to \cdots \to I_T$ of length $2m = |I_S \triangle I_T|$ staying in sizes $\{s, s - 1\}$). Then the following greedy algorithm decides $\mathrm{DirectSlide}(I_S, I_T)$ (and constructs the walk when true) in $O(|V| + |E|)$ time:*
> Repeatedly pick any $b \in B$ with $\deg_H(b) = 1$, record the slide $(a \to b)$ where $N_H(b) = \{a\}$, and delete $\{a, b\}$ from $H$. Return YES iff $H$ becomes empty.

*Proof.*
If the greedy algorithm empties $H$, the recorded pairs $(a_1, b_1), \dots, (a_m, b_m)$ form a valid zero-detour token-sliding walk from $I_S$ to $I_T$ of length $2m$. Conversely, suppose $H$ admits an acyclic perfect matching $M$ (so $D(M)$ is a DAG). If $m = 0$, $H$ is already empty. If $m \ge 1$, every source $(a_0, b_0)$ of $D(M)$ satisfies $\deg_H(b_0) = 1$, so the set $\{b \in B : \deg_H(b) = 1\}$ is non-empty. Now let $b \in B$ be **any** vertex with $\deg_H(b) = 1$ chosen by the greedy algorithm, with unique neighbor $a \in A$. Because $M$ saturates $b$, the edge $ab$ **must** belong to $M$. Because $N_H(b) = \{a\}$, the node $(a, b)$ has in-degree $0$ (is a source) in $D(M)$. Deleting $\{a, b\}$ from $H$ removes a source from the DAG $D(M)$, so $M' := M \setminus \{ab\}$ is an acyclic perfect matching of $H \setminus \{a, b\}$. By induction on $m$, the greedy algorithm always empties $H$. Maintaining degrees in $B$ with a queue of degree-$1$ vertices runs in $O(|V| + |E|)$ time. $\square$

---

## 4. The Zero-Detour Highway Decomposition Theorem on Cactus Graphs

We now prove the central structural theorem of this paper: on any cactus graph $G$, every detour inside levels $\{k - 1, k\}$ can be eliminated completely into $\mathrm{ZeroExit}$ prefixes/suffixes coupled via Proposition 1, or into a direct zero-detour token-sliding walk.

**Lemma 3 (Detour Elimination for Exits to $\mathrm{HW}$).**
*Let $G$ be a cactus graph, let $I_0$ be an independent set of size $s$, and let*
$$P = \bigl(I_0, J_1, I_1, J_2, I_2, \dots, J_r, I_r, w\bigr)$$
*be any walk in $\mathcal{R}_k(G)$ of length $2r + 1$ ($r \ge 0$) with $|I_j| = s$, $|J_j| = s - 1$, and $|w| = s + 1$. Then there exists $w' \in \mathrm{ZeroExit}(I_0)$ such that*
$$|I_0 \triangle w'| + |w' \triangle w| \le 2r + 1.$$

*Proof.*
We proceed by induction on $r \ge 0$.

- **Base case ($r = 0$):** Here $w = I_0 \cup \{z^*\}$ for a single vertex $z^* \notin N_G[I_0]$. Then $(\emptyset, \{z^*\}, \emptyset, z^*)$ witnesses $w \in \mathrm{ZeroExit}(I_0)$, and $|I_0 \triangle w| + |w \triangle w| = 1 + 0 = 2(0) + 1$.

- **Inductive step ($r \ge 1$):** Write the first two steps of $P$ as $I_0 \xrightarrow{-u_1} J_1 \xrightarrow{+v_1} I_1$ (where $u_1 \in I_0$, $v_1 \notin I_0 \setminus \{u_1\}$; if $v_1 = u_1$, then $I_1 = I_0$ and the induction hypothesis on the length-$(2r - 1)$ tail $I_1 \rightsquigarrow w$ already gives $|I_0 \triangle w'| + |w' \triangle w| \le 2r - 1 < 2r + 1$). Thus assume $v_1 \neq u_1$, so $v_1 \notin I_0$ and $I_1 = (I_0 \setminus \{u_1\}) \cup \{v_1\}$.

  - **Case 0 ($u_1 v_1 \notin E(G)$):** Since $v_1$ is non-adjacent to $I_0 \setminus \{u_1\}$ (as $I_1$ is independent) and $u_1 v_1 \notin E(G)$, the set $w_0 := I_0 \cup \{v_1\}$ is an independent set of size $s + 1$, hence $w_0 \in \mathrm{ZeroExit}(I_0)$ with $|I_0 \triangle w_0| = 1$. Moreover, $w_0 \xrightarrow{-u_1} I_1 \rightsquigarrow w$ is a walk of length $1 + (2r - 1) = 2r$, so $|w_0 \triangle w| \le 2r$. Thus $|I_0 \triangle w_0| + |w_0 \triangle w| \le 1 + 2r = 2r + 1$.

  - **Assume $u_1 v_1 \in E(G)$.** Apply the induction hypothesis to the tail $(I_1, J_2, \dots, I_r, w)$ of length $2r - 1$: there exists $w_1 \in \mathrm{ZeroExit}(I_1)$, with peeling witness $(A_1, B_1, M, z^*)$, such that
    $$|I_1 \triangle w_1| + |w_1 \triangle w| \le 2r - 1.$$
    By the triangle inequality for symmetric difference, it suffices to exhibit $w' \in \mathrm{ZeroExit}(I_0)$ satisfying
    $$|I_0 \triangle w'| + |w' \triangle w_1| \le 2 + |I_1 \triangle w_1|. \tag{$\dagger$}$$
    Note $v_1 \in I_1$ and $u_1 \notin I_1$. We examine all four possibilities for membership of $v_1 \in A_1$ and $u_1 \in B_1$:

    1. **Case 1 ($v_1 \notin A_1$ and $u_1 \notin B_1$):**
       Then $v_1 \in I_1 \setminus A_1 \subseteq w_1$ and $u_1 \notin w_1$. Define $A_0 := A_1 \cup \{u_1\} \subseteq I_0$, $B_0 := B_1 \cup \{v_1\} \subseteq V \setminus I_0$, and $M_0 := M \cup \{u_1 v_1\}$.
       - $B_0 = B_1 \cup \{v_1\} \subseteq w_1$ is independent.
       - Every neighbor of $B_1$ in $I_0 \setminus \{u_1\} = I_1 \setminus \{v_1\}$ lies in $A_1 \subseteq A_0$, and $v_1 \in I_1$ has no neighbor in $I_1 \setminus \{v_1\}$ (since $I_1$ is independent), so $N_G(B_0) \cap I_0 \subseteq A_0$.
       - Furthermore, $v_1$ has **no** neighbor in $A_1 \subseteq I_1$, so $\deg_{G[A_0 \cup B_0]}(v_1) = 1$ (unique neighbor $u_1$). Hence the edge $u_1 v_1$ cannot lie in any cycle of $G[A_0 \cup B_0]$, and since $G[A_1 \cup B_1]$ has no $M$-alternating cycle, $G[A_0 \cup B_0]$ has no $M_0$-alternating cycle.
       Thus $(A_0, B_0, M_0, z^*)$ witnesses $w_1 \in \mathrm{ZeroExit}(I_0)$ with $|I_0 \triangle w_1| = |A_0| + |B_0| = 2 + |I_1 \triangle w_1|$, satisfying ($\dagger$) with $w' = w_1$.

    2. **Case 2 ($v_1 \notin A_1$ and $u_1 \in B_1$):**
       Impossible: both $v_1 \in I_1 \setminus A_1 \subseteq w_1$ and $u_1 \in B_1 \subseteq w_1$ belong to the independent set $w_1$, contradicting $u_1 v_1 \in E(G)$.

    3. **Case 3 ($v_1 \in A_1$ and $u_1 \in B_1$):**
       Let $v_1 b_p \in M$ be the unique edge of $M$ covering $v_1$, and let $P_\le \subseteq M \setminus \{v_1 b_p\}$ be the set of all strict ancestors of $(v_1, b_p)$ in the DAG $D(M)$. Write $A_\le := \{a : (a, b) \in P_\le\}$ and $B_\le := \{b : (a, b) \in P_\le\}$. We split on whether $u_1 = b_p$:
       - *Subcase 3a ($u_1 = b_p$):* Then $I_0 \triangle w_1 = (A_1 \setminus \{v_1\}) \cup (B_1 \setminus \{u_1\})$. Set $A' := A_1 \setminus \{v_1\} \subseteq I_0$, $B' := B_1 \setminus \{u_1\} \subseteq V \setminus I_0$, and $M' := M \setminus \{v_1 u_1\}$.
         - $B' \subseteq B_1$ is independent;
         - since $u_1 \in B_1$ and $B_1$ is independent, $u_1$ has no neighbor in $B'$, so $N_G(B') \cap I_0 = N_G(B') \cap (I_1 \setminus \{v_1\}) \subseteq A_1 \setminus \{v_1\} = A'$ (note $v_1 \notin I_0$);
         - $M'$ saturates $A'$ and $B' \setminus \{z^*\}$ (as $z^* \neq b_p = u_1$), and $G[A' \cup B'] \subseteq G[A_1 \cup B_1]$ has no $M'$-alternating cycle.
         Thus $(A', B', M', z^*)$ witnesses $w_1 \in \mathrm{ZeroExit}(I_0)$ with $|I_0 \triangle w_1| = |I_1 \triangle w_1| - 2 < 2 + |I_1 \triangle w_1|$, satisfying ($\dagger$) with $w' = w_1$.
       - *Subcase 3b ($u_1 \neq b_p$):* We first note $u_1 \notin B_\le \cup \{b_p\}$: if $u_1 = b_q$ for some $(a_q, b_q) \in P_\le$, then $v_1 u_1 \in E(G)$ yields a directed edge $(v_1, b_p) \to (a_q, b_q)$ in $D(M)$, contradicting acyclicity of $D(M)$ since $(a_q, b_q)$ is a strict ancestor of $(v_1, b_p)$. Moreover, since $u_1 \in B_1$ and $B_1$ is independent, $u_1$ has no neighbor in $B_\le \cup \{b_p\}$.
         Define $w' := (I_0 \setminus A_\le) \cup (B_\le \cup \{b_p\})$ with witness $(A_\le, B_\le \cup \{b_p\}, P_\le, b_p)$:
         - $B_\le \cup \{b_p\} \subseteq B_1$ is independent and disjoint from $I_0$ (as $u_1 \notin B_\le \cup \{b_p\}$).
         - For every $b \in B_\le \cup \{b_p\}$, $u_1 \notin N_G(b)$, and any neighbor $a \in N_G(b) \cap (I_0 \setminus \{u_1\}) = N_G(b) \cap (I_1 \setminus \{v_1\})$ lies in $A_1 \setminus \{v_1\}$; either $ab \in P_\le$ (so $a \in A_\le$), or $a$'s $M$-partner $b_a \neq b$ yields a directed edge $(a, b_a) \to (a_b, b)$ in $D(M)$ into $P_\le \cup \{(v_1, b_p)\}$, so $(a, b_a)$ is a strict ancestor of $(v_1, b_p)$ and again $(a, b_a) \in P_\le$, i.e., $a \in A_\le$. Hence $N_G(B_\le \cup \{b_p\}) \cap I_0 \subseteq A_\le$.
         - $P_\le \subseteq M$ saturates $A_\le$ and $B_\le$, and $G[A_\le \cup B_\le \cup \{b_p\}] \subseteq G[A_1 \cup B_1]$ has no $P_\le$-alternating cycle.
         Thus $w' \in \mathrm{ZeroExit}(I_0)$ with $|I_0 \triangle w'| = 2|P_\le| + 1$. Since $w_1 = I_0 \triangle ((A_1 \setminus \{v_1\}) \cup (B_1 \setminus \{u_1\}))$ and $A_\le \cup B_\le \cup \{b_p\} \subseteq (A_1 \setminus \{v_1\}) \cup (B_1 \setminus \{u_1\})$, we have
         $$|I_0 \triangle w'| + |w' \triangle w_1| = |I_0 \triangle w_1| = |I_1 \triangle w_1| - 2 < 2 + |I_1 \triangle w_1|,$$
         satisfying ($\dagger$).

    4. **Case 4 ($v_1 \in A_1$ and $u_1 \notin B_1$):**
       Let $v_1 b_p \in M$, and let $P_\le \subseteq M \setminus \{v_1 b_p\}$, $A_\le$, $B_\le$ be defined as in Case 3. Since $u_1 \notin B_1$, we automatically have $u_1 \notin B_\le \cup \{b_p\}$.
       - *Subcase 4a ($u_1$ has no neighbor in $B_\le \cup \{b_p\}$):*
         By the identical verification as Subcase 3b, $(A_\le, B_\le \cup \{b_p\}, P_\le, b_p)$ witnesses $w' := (I_0 \setminus A_\le) \cup (B_\le \cup \{b_p\}) \in \mathrm{ZeroExit}(I_0)$. Here $w_1 = I_0 \triangle ((A_1 \setminus \{v_1\}) \cup \{u_1\} \cup B_1)$ and $A_\le \cup B_\le \cup \{b_p\} \subseteq (A_1 \setminus \{v_1\}) \cup B_1$ (with $u_1 \notin A_\le \cup B_\le \cup \{b_p\}$), so
         $$|I_0 \triangle w'| + |w' \triangle w_1| = |I_0 \triangle w_1| = |I_1 \triangle w_1| < 2 + |I_1 \triangle w_1|,$$
         satisfying ($\dagger$).
       - *Subcase 4b ($u_1$ has at least one neighbor in $B_\le \cup \{b_p\}$ — the Cactus Odd-Cycle Swap):*
         Choose a **shortest** directed path in $D(M)$,
         $$(a_{i_0}, b_{i_0}) \to (a_{i_1}, b_{i_1}) \to \cdots \to (a_{i_t}, b_{i_t}) = (v_1, b_p) \quad (t \ge 0),$$
         starting from a node $(a_{i_0}, b_{i_0}) \in P_\le \cup \{(v_1, b_p)\}$ satisfying $u_1 b_{i_0} \in E(G)$.
         Consider the closed walk in $G$:
         $$C := \bigl(u_1,\, b_{i_0},\, a_{i_0},\, b_{i_1},\, a_{i_1},\, \dots,\, b_{i_{t-1}},\, a_{i_{t-1}},\, b_p,\, v_1,\, u_1\bigr)$$
         (for $t = 0$, $C = (u_1, b_p, v_1, u_1)$ is a triangle). Every consecutive pair is an edge of $G$: $u_1 b_{i_0} \in E(G)$, $b_{i_q} a_{i_q} \in M$, $a_{i_q} b_{i_{q+1}} \in E(G)$ by definition of $D(M)$, $b_p v_1 \in M$, and $v_1 u_1 \in E(G)$. All $2t + 3$ vertices are pairwise distinct because $D(M)$ is a DAG (so $i_0, \dots, i_t$ are distinct matched pairs), $A_1 \cap B_1 = \emptyset$, and $u_1 \notin I_1 \cup B_1 \supseteq A_1 \cup B_1$. Therefore **$C$ is a simple odd cycle of length $2t + 3$ in $G$**.

         Now set $A'_1 := (A_1 \setminus \{v_1\}) \cup \{u_1\} \subseteq I_0$, $B'_1 := B_1 \subseteq V \setminus I_0$, and swap the matching along $C$:
         $$M' := \bigl(M \setminus \{a_{i_0} b_{i_0}, \dots, a_{i_{t-1}} b_{i_{t-1}}, v_1 b_p\}\bigr) \cup \{u_1 b_{i_0}, a_{i_0} b_{i_1}, \dots, a_{i_{t-1}} b_p\}.$$
         We verify that $(A'_1, B'_1, M', z^*)$ is a valid peeling witness for $w_1 \in \mathrm{ZeroExit}(I_0)$:
         1. $B'_1 = B_1$ is independent and disjoint from $I_0$ (as $u_1 \notin B_1$).
         2. $N_G(B'_1) \cap I_0 \subseteq (N_G(B_1) \cap (I_1 \setminus \{v_1\})) \cup \{u_1\} \subseteq (A_1 \setminus \{v_1\}) \cup \{u_1\} = A'_1$.
         3. $M' \subseteq E(G[A'_1 \cup B'_1])$ is a matching saturating $A'_1$ and $B'_1 \setminus \{z^*\}$ (as $M \triangle M' = E(C) \setminus \{u_1 v_1\}$ replaces $v_1$ by $u_1$ and preserves the matched status of every vertex in $\{a_{i_0}, \dots, a_{i_{t-1}}, b_{i_0}, \dots, b_p\}$; note $z^* \notin \{b_{i_0}, \dots, b_p\}$ since all $b_{i_q}$ are $M$-matched).
         4. **No $M'$-alternating cycle (where the cactus property is used):** Suppose for contradiction that $Y$ is a simple $M'$-alternating cycle in $G[A'_1 \cup B'_1]$. Because $G[A'_1 \cup B'_1]$ is bipartite, $Y$ is an **even** simple cycle in $G$. Because $C$ is an **odd** simple cycle in $G$, $Y \neq C$. Since $G$ is a **cactus graph**, distinct simple cycles are edge-disjoint: $E(Y) \cap E(C) = \emptyset$. As $M'$ and $M$ differ only on edges of $C$, we have $M' \cap E(Y) = M \cap E(Y)$. Can $u_1 \in V(Y)$? Every vertex of an $M'$-alternating cycle $Y$ must be incident to an edge in $M' \cap E(Y)$, yet the unique edge of $M'$ incident to $u_1$ is $u_1 b_{i_0} \in E(C)$, which is not in $E(Y)$; hence $u_1 \notin V(Y)$. Consequently $V(Y) \subseteq (A'_1 \setminus \{u_1\}) \cup B'_1 \subseteq A_1 \cup B_1$ and $M \cap E(Y) = M' \cap E(Y)$, so $Y$ is an $M$-alternating cycle in $G[A_1 \cup B_1]$, contradicting Condition (3) for $(A_1, B_1, M, z^*)$.

         Hence $w_1 \in \mathrm{ZeroExit}(I_0)$ with $|I_0 \triangle w_1| = |A'_1| + |B'_1| = |I_1 \triangle w_1| < 2 + |I_1 \triangle w_1|$, satisfying ($\dagger$) with $w' = w_1$.

This exhausts all cases and completes the induction. $\square$

*(Remark: Subcase 3a is a vital edge case — when $u_1 = b_p$, $v_1$ slides directly back to $u_1$, and removing $v_1 u_1$ from $M$ leaves $w_1 \in \mathrm{ZeroExit}(I_0)$ directly because $u_1 \in B_1$ has no neighbors in $B_1 \setminus \{u_1\}$.)*

**Lemma 4 (Detour Elimination for Walks Staying in Levels $\{k - 1, k\}$).**
*Let $G$ be a cactus graph and let $I_0, I_{\mathrm{end}}$ be independent sets of size $s$ connected by a walk $P = (I_0, J_1, I_1, \dots, J_r, I_r = I_{\mathrm{end}})$ of length $2r$ ($r \ge 0$) staying in sizes $\{s, s - 1\}$. Then at least one of the following holds:*
1. *$\mathrm{DirectSlide}(I_0, I_{\mathrm{end}})$ holds (so $\operatorname{dist}_{\mathcal{R}_k(G)}(I_0, I_{\mathrm{end}}) = |I_0 \triangle I_{\mathrm{end}}| \le 2r$); or*
2. *there exist $w_1 \in \mathrm{ZeroExit}(I_0)$ and $w_2 \in \mathrm{ZeroExit}(I_{\mathrm{end}})$ such that*
   $$|I_0 \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_{\mathrm{end}}| \le 2r.$$

*Proof.*
We proceed by induction on $r \ge 0$.
- **Base case ($r = 0$):** $I_0 = I_{\mathrm{end}}$, so $H = \emptyset$ and (1) holds with length $0$.
- **Inductive step ($r \ge 1$):** Write the first two steps as $I_0 \xrightarrow{-u_1} J_1 \xrightarrow{+v_1} I_1$ (if $u_1 = v_1$, $I_1 = I_0$ and the induction hypothesis on the length-$(2r - 2)$ tail suffices immediately). Apply the induction hypothesis to the tail $I_1 \rightsquigarrow I_{\mathrm{end}}$ of length $2r - 2$:

  - **Branch A (Tail satisfies (2)):** There exist $w'_1 \in \mathrm{ZeroExit}(I_1)$ and $w_2 \in \mathrm{ZeroExit}(I_{\mathrm{end}})$ with $|I_1 \triangle w'_1| + |w'_1 \triangle w_2| + |w_2 \triangle I_{\mathrm{end}}| \le 2r - 2$. By Lemma 1, $I_0 \xrightarrow{-u_1, +v_1} I_1 \rightsquigarrow w'_1$ is a walk of length $2 + |I_1 \triangle w'_1|$ staying in $\{s, s - 1\}$ until $w'_1 \in \mathrm{HW}$. Applying Lemma 3 yields $w_1 \in \mathrm{ZeroExit}(I_0)$ with $|I_0 \triangle w_1| + |w_1 \triangle w'_1| \le 2 + |I_1 \triangle w'_1|$. By the triangle inequality $|w_1 \triangle w_2| \le |w_1 \triangle w'_1| + |w'_1 \triangle w_2|$, we get
    $$|I_0 \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_{\mathrm{end}}| \le 2 + |I_1 \triangle w'_1| + |w'_1 \triangle w_2| + |w_2 \triangle I_{\mathrm{end}}| \le 2r,$$
    establishing (2).

  - **Branch B (Tail satisfies (1)):** There is a zero-detour token-sliding walk $Q$ from $I_1$ to $I_{\mathrm{end}}$ of length $2m = |I_1 \triangle I_{\mathrm{end}}| \le 2r - 2$, witnessed by an acyclic perfect matching $M$ on $G[A_1 \cup B_1]$ where $A_1 := I_1 \setminus I_{\mathrm{end}}$ and $B_1 := I_{\mathrm{end}} \setminus I_1$.
    - *If $u_1 v_1 \notin E(G)$:* Then $w_1 := I_0 \cup \{v_1\} = I_1 \cup \{u_1\}$ is an independent set of size $s + 1$, so $w_1 \in \mathrm{ZeroExit}(I_0)$ with $|I_0 \triangle w_1| = 1$. Reversing $Q$ and appending $+u_1$ gives a walk $I_{\mathrm{end}} \rightsquigarrow I_1 \xrightarrow{+u_1} w_1$ of length $2m + 1$ staying in $\{s, s - 1\}$ until $w_1$. By Lemma 3, there exists $w_2 \in \mathrm{ZeroExit}(I_{\mathrm{end}})$ with $|I_{\mathrm{end}} \triangle w_2| + |w_2 \triangle w_1| \le 2m + 1$. Adding $|I_0 \triangle w_1| = 1$ yields $|I_0 \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_{\mathrm{end}}| \le 2m + 2 \le 2r$, establishing (2).
    - *Assume $u_1 v_1 \in E(G)$.* We check all four cases for $(v_1 \in A_1?,\; u_1 \in B_1?)$:
      1. **$v_1 \notin A_1$ and $u_1 \notin B_1$:** Then $I_0 \setminus I_{\mathrm{end}} = A_1 \cup \{u_1\}$ and $I_{\mathrm{end}} \setminus I_0 = B_1 \cup \{v_1\}$. As in Lemma 3 Case 1, $v_1 \in I_1$ has no neighbor in $A_1 \subseteq I_1$, so $M_0 := M \cup \{u_1 v_1\}$ is an acyclic perfect matching of $G[I_0 \triangle I_{\mathrm{end}}]$. Thus (1) holds with length $2m + 2 \le 2r$.
      2. **$v_1 \notin A_1$ and $u_1 \in B_1$:** Impossible, since both $v_1, u_1 \in I_{\mathrm{end}}$ while $u_1 v_1 \in E(G)$.
      3. **$v_1 \in A_1$ and $u_1 \in B_1$:** Let $v_1 b_p \in M$ and let $P_\le, A_\le, B_\le$ be the strict ancestors of $(v_1, b_p)$ in $D(M)$.
         - *Subcase 3a ($u_1 = b_p$):* Then $I_0 \setminus I_{\mathrm{end}} = A_1 \setminus \{v_1\}$ and $I_{\mathrm{end}} \setminus I_0 = B_1 \setminus \{u_1\}$, and $M' := M \setminus \{v_1 u_1\}$ is an acyclic perfect matching of $G[I_0 \triangle I_{\mathrm{end}}]$, so (1) holds with length $2m - 2 < 2r$!
         - *Subcase 3b ($u_1 \neq b_p$):* Exactly as in Lemma 3 Subcase 3b, $u_1 \notin B_\le \cup \{b_p\}$ has no neighbor in $B_\le \cup \{b_p\}$, so $w_1 := (I_0 \setminus A_\le) \cup (B_\le \cup \{b_p\}) \in \mathrm{ZeroExit}(I_0)$ with $|I_0 \triangle w_1| = 2|P_\le| + 1$. Note $w_1 \setminus \{u_1\} = (I_1 \setminus (A_\le \cup \{v_1\})) \cup (B_\le \cup \{b_p\})$ is the exact state reached from $I_1$ by executing the downward-closed order ideal $P_\le \cup \{(v_1, b_p)\}$ of $D(M)$. Executing the remaining $m - |P_\le| - 1$ pairs of $D(M) \setminus (P_\le \cup \{(v_1, b_p)\})$ in topological order transforms $w_1 \setminus \{u_1\}$ into $I_{\mathrm{end}}$ in $2(m - |P_\le| - 1)$ steps (staying in $\{s, s - 1\}$). Reversing this gives a walk $I_{\mathrm{end}} \rightsquigarrow w_1 \setminus \{u_1\} \xrightarrow{+u_1} w_1$ of length $2(m - |P_\le| - 1) + 1$. Applying Lemma 3 yields $w_2 \in \mathrm{ZeroExit}(I_{\mathrm{end}})$ with $|I_{\mathrm{end}} \triangle w_2| + |w_2 \triangle w_1| \le 2m - 2|P_\le| - 1$. Summing gives
           $$|I_0 \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_{\mathrm{end}}| \le (2|P_\le| + 1) + (2m - 2|P_\le| - 1) = 2m < 2r,$$
           establishing (2).
      4. **$v_1 \in A_1$ and $u_1 \notin B_1$:** Let $v_1 b_p \in M$ and let $P_\le, A_\le, B_\le$ be the strict ancestors of $(v_1, b_p)$ in $D(M)$.
         - *Subcase 4a ($u_1$ has no neighbor in $B_\le \cup \{b_p\}$):* Exactly as in Subcase 3b above, $w_1 := (I_0 \setminus A_\le) \cup (B_\le \cup \{b_p\}) \in \mathrm{ZeroExit}(I_0)$ has $|I_0 \triangle w_1| = 2|P_\le| + 1$, and $w_1 \setminus \{u_1\}$ reaches $I_{\mathrm{end}}$ in $2(m - |P_\le| - 1)$ steps; applying Lemma 3 to the reversed walk $I_{\mathrm{end}} \rightsquigarrow w_1$ gives $w_2 \in \mathrm{ZeroExit}(I_{\mathrm{end}})$ with $|I_0 \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_{\mathrm{end}}| \le 2m < 2r$, establishing (2).
         - *Subcase 4b ($u_1$ has at least one neighbor in $B_\le \cup \{b_p\}$):* Notice $I_0 \setminus I_{\mathrm{end}} = (A_1 \setminus \{v_1\}) \cup \{u_1\}$ and $I_{\mathrm{end}} \setminus I_0 = B_1$. Performing the exact same **Cactus Odd-Cycle Swap** $M \to M'$ as in Lemma 3 Subcase 4b yields a perfect matching $M'$ of $G[I_0 \triangle I_{\mathrm{end}}]$ with no $M'$-alternating cycle (every even cycle $Y$ is edge-disjoint from the odd cycle $C$ and misses $u_1 b_{i_0} \in M'$). Thus (1) holds with length $2m < 2r$.

This completes the induction. $\square$

**Theorem 2 (Exact Shortest-Distance Formula for Unrestricted Cactus `VCR`).**
*Let $G$ be a cactus graph on $n$ vertices, $k \ge 0$, $s = n - k + 1$, and $S, T \subseteq V(G)$ vertex covers of size at most $k$ with complements $I_S = V \setminus S$, $I_T = V \setminus T$.*
1. *If $I_S = I_T$, then $\operatorname{dist}_{\mathcal{R}_k(G)}(I_S, I_T) = 0$.*
2. *If $|I_S| \ge s + 1$ and $|I_T| \ge s + 1$, then $\operatorname{dist}_{\mathcal{R}_k(G)}(I_S, I_T) = |I_S \triangle I_T|$.*
3. *If $|I_S| = s$ and $|I_T| \ge s + 1$, then*
   $$\operatorname{dist}_{\mathcal{R}_k(G)}(I_S, I_T) = \min_{w \in \mathrm{ZeroExit}(I_S)} \bigl(|I_S \triangle w| + |w \triangle I_T|\bigr)$$
   *(understood as $\infty$ when $\mathrm{ZeroExit}(I_S) = \emptyset$; symmetrically when $|I_S| \ge s + 1$ and $|I_T| = s$).*
4. *If $|I_S| = |I_T| = s$, then*
   $$\operatorname{dist}_{\mathcal{R}_k(G)}(I_S, I_T) = \min\Bigl(d_{\mathrm{slide}}(I_S, I_T),\;\; \min_{\substack{w_1 \in \mathrm{ZeroExit}(I_S) \\ w_2 \in \mathrm{ZeroExit}(I_T)}} \bigl(|I_S \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_T|\bigr)\Bigr),$$
   *where $d_{\mathrm{slide}}(I_S, I_T) := |I_S \triangle I_T|$ if $\mathrm{DirectSlide}(I_S, I_T)$ holds and $\infty$ otherwise.*
5. *If $|I_S| = s - 1$ or $|I_T| = s - 1$ (with $I_S \neq I_T$), let $\mathcal{E}(I) := \{I \cup \{x\} : x \in V \setminus N_G[I]\}$ if $|I| = s - 1$ and $\{I\}$ otherwise, with cost $c(I) := \mathbf{1}_{|I| = s - 1}$. Then*
   $$\operatorname{dist}_{\mathcal{R}_k(G)}(I_S, I_T) = \min_{\substack{u \in \mathcal{E}(I_S) \\ v \in \mathcal{E}(I_T)}} \bigl(c(I_S) + \operatorname{dist}_{\mathcal{R}_k(G)}(u, v) + c(I_T)\bigr).$$

*Proof.*
- **Upper bounds ($\le$):** Every candidate in (2)–(5) corresponds to a valid reconfiguration sequence in $\mathcal{R}_k(G)$ of the stated length via Proposition 1, Lemma 1, and Lemma 2.
- **Lower bounds ($\ge$):**
  - (1) and (2) are immediate from $|I_S \triangle I_T|$ lower bound and Proposition 1.
  - (3) Any path from $I_S$ to $I_T \in \mathrm{HW}$ has a **first** node $w \in \mathrm{HW}$ (`|w| = s + 1`). The prefix $I_S \rightsquigarrow w$ stays in $\{s, s - 1\}$ until $w$, of length $2r + 1$, and the suffix $w \rightsquigarrow I_T$ has length $\ge |w \triangle I_T|$. By Lemma 3, there exists $w' \in \mathrm{ZeroExit}(I_S)$ with $|I_S \triangle w'| + |w' \triangle w| \le 2r + 1$; by the triangle inequality, $|I_S \triangle w'| + |w' \triangle I_T| \le (2r + 1) + |w \triangle I_T|$.
  - (4) Let $P$ be a shortest path from $I_S$ to $I_T$. If $P$ never enters $\mathrm{HW}$, then $P$ stays in $\{s, s - 1\}$ and Lemma 4 yields the bound immediately. If $P$ enters $\mathrm{HW}$, let $w_1 \in \mathrm{HW}$ be its first visit to $\mathrm{HW}$ and $w_2 \in \mathrm{HW}$ its last visit to $\mathrm{HW}$ (possibly $w_1 = w_2$). Then $\mathrm{len}(P) \ge \mathrm{len}(I_S \rightsquigarrow w_1) + |w_1 \triangle w_2| + \mathrm{len}(w_2 \rightsquigarrow I_T)$. Applying Lemma 3 to $I_S \rightsquigarrow w_1$ and to the reverse of $w_2 \rightsquigarrow I_T$ gives $w'_1 \in \mathrm{ZeroExit}(I_S)$ and $w'_2 \in \mathrm{ZeroExit}(I_T)$ with $|I_S \triangle w'_1| + |w'_1 \triangle w'_2| + |w'_2 \triangle I_T| \le \mathrm{len}(P)$ by the triangle inequality.
  - (5) Since $|I| = s - 1$ is the minimum allowed independent-set size in $\mathcal{R}_k(G)$, the only valid moves from a size-$(s-1)$ independent set $I$ are additions $I \to I \cup \{x\}$ with $x \in V \setminus N_G[I]$ (size $s$). Every path from $I_S$ to $I_T$ ($I_S \neq I_T$) must start with such an addition if $|I_S| = s - 1$ and end with the reverse of such an addition if $|I_T| = s - 1$. $\square$

**Corollary 1 (Trapped-Component Rigidity).**
*If $|I_S| = |I_T| = s$ (`|S| = |T| = k - 1`) are connected in $\mathcal{R}_k(G)$ and cannot reach $\mathrm{HW}$ (in particular, whenever $k = \tau(G) + 1$ so $\mathrm{HW} = \emptyset$), then $\mathrm{ZeroExit}(I_S) = \mathrm{ZeroExit}(I_T) = \emptyset$, so by Theorem 2(4), $\operatorname{dist}_{\mathcal{R}_k(G)}(S, T) = |S \triangle T|$.*

---

## 5. Linear-Time Block-Cut Tree Dynamic Programming & Full $O(n^3)$ Algorithm

To evaluate Theorem 2 in polynomial time, it remains to compute in $O(n)$ time:
- **Query B:** $\min_{w \in \mathrm{ZeroExit}(I)} \bigl(|I \triangle w| + |w \triangle I_{\mathrm{tgt}}|\bigr)$ for $|I| = s$ and $|I_{\mathrm{tgt}}| \ge s + 1$;
- **Query C:** $\min_{w_1 \in \mathrm{ZeroExit}(I_S),\, w_2 \in \mathrm{ZeroExit}(I_T)} \bigl(|I_S \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_T|\bigr)$ for $|I_S| = |I_T| = s$.

### 5.1 Vertex-Additive Cost Decomposition & Block-Cut Tree Localization
For any $w \in \mathrm{ZeroExit}(I)$ witnessed by $(A_X, B_X, M, z^*)$, let $x_v := \mathbf{1}_{v \in A_X \cup B_X} \in \{0, 1\}$, so $w(v) = I(v) \oplus x_v$ (XOR). Then both objectives decompose strictly as **sums of local vertex costs**:
$$|I \triangle w| + |w \triangle I_{\mathrm{tgt}}| = \sum_{v \in V} \Bigl(x_v + \bigl((I(v) \oplus x_v) \oplus I_{\mathrm{tgt}}(v)\bigr)\Bigr),$$
$$|I_S \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_T| = \sum_{v \in V} \Bigl(x_{1,v} + \bigl((I_S(v) \oplus x_{1,v}) \oplus (I_T(v) \oplus x_{2,v})\bigr) + x_{2,v}\Bigr).$$

Now decompose the connected cactus graph $G$ via Tarjan's $O(n)$-time biconnected-component algorithm into its **block-cut tree**, rooted at an arbitrary vertex $r \in V$ (note $|E(G)| \le \lfloor \frac{3}{2}(n - 1) \rfloor = O(n)$). Every block $B$ is either a **bridge** $\{v, u\}$ or a **simple cycle** $C = (v_0, v_1, \dots, v_{L-1})$ ($L \ge 3$), each attached at its unique vertex $v = v_0$ closest to $r$.

**Lemma 5 (Block-Local Characterization of Condition (3)).**
*Let $G$ be a cactus graph and let $(A_X, B_X, M, z^*)$ satisfy Conditions (1) and (2) of Definition 1 with $M \subseteq E(G[A_X \cup B_X])$ saturating $A_X$ and $B_X \setminus \{z^*\}$. Then $G[A_X \cup B_X]$ contains no $M$-alternating cycle if and only if, for every even-length cycle block $C = (v_0, v_1, \dots, v_{L-1})$ of $G$ with edges $e_i = v_i v_{(i+1) \bmod L}$, neither all even-indexed edges $\{e_0, e_2, \dots, e_{L-2}\}$ nor all odd-indexed edges $\{e_1, e_3, \dots, e_{L-1}\}$ belong to $M$.*

*Proof.*
Every simple cycle of a cactus graph $G$ is a cycle block of $G$. Every $M$-alternating cycle in the bipartite subgraph $G[A_X \cup B_X]$ is an even simple cycle whose edges alternate in and out of $M$, which holds iff either all even-indexed edges or all odd-indexed edges of $C$ lie in $M$. Conversely, if all even-indexed (or all odd-indexed) edges of an even cycle block $C$ lie in $M$, then every vertex of $C$ is incident to $M \subseteq E(G[A_X \cup B_X])$ and hence lies in $A_X \cup B_X$, so $C$ is an $M$-alternating cycle in $G[A_X \cup B_X]$. $\square$

### 5.2 Exact DP Specification for Query B ($O(n)$ Time)
At each vertex $v \in V$, let $T_v$ denote the union of $\{v\}$ and all child blocks of $v$ (and their descendants) in the rooted block-cut tree. A valid partial peeling witness restricted to $T_v$ is summarized by **6 states** $(\mathrm{hz}_v, \mathrm{st}_v) \in \{0, 1\} \times \{0, 1, 2\}$:
- $\mathrm{hz}_v \in \{0, 1\}$: whether the unique unmatched vertex $z^* \in B_X$ has been placed in $V(T_v)$.
- $\mathrm{st}_v \in \{0, 1, 2\}$:
  - $0$ ($\mathrm{OUT}$): $v \notin A_X \cup B_X$ ($x_v = 0$);
  - $1$ ($\mathrm{IN\_SAT}$): $v \in A_X \cup B_X$ ($x_v = 1$) and $v$ is **already satisfied** (either matched by an edge of $M$ inside $T_v$, or $v \notin I$ and $v = z^*$);
  - $2$ ($\mathrm{IN\_NEED}$): $v \in A_X \cup B_X$ ($x_v = 1$) and $v$ is **not yet satisfied** (still needs a matching edge in a remaining sibling block or in $v$'s parent block).

We denote by $\mathrm{EdgeOK}(u, v, x_u, x_v, m_{uv})$ the Boolean predicate checking Conditions (1)–(2) and matching validity on edge $uv \in E(G)$:
- $(I(u) = 0 \land I(v) = 0) \implies \neg(x_u = 1 \land x_v = 1)$ (Condition 1: $B_X$ independent);
- $(I(u) = 1 \land I(v) = 0) \implies \neg(x_u = 0 \land x_v = 1)$ and symmetrically for $u \leftrightarrow v$ (Condition 2: $N_G(B_X) \cap I \subseteq A_X$);
- $m_{uv} = 1 \implies (x_u = 1 \land x_v = 1 \land I(u) \neq I(v))$ (matching edge connects $A_X$ to $B_X$).

Process vertices $v$ in bottom-up (reverse-BFS) order:
1. **Initialization at $v$** (before merging child blocks; local vertex cost $c_v(x) := x + ((I(v) \oplus x) \oplus I_{\mathrm{tgt}}(v))$):
   - $\mathrm{dp}[v](0, 0) = c_v(0)$;
   - $\mathrm{dp}[v](0, 2) = c_v(1)$;
   - if $I(v) = 0$: $\mathrm{dp}[v](1, 1) = c_v(1)$ (declaring $v = z^*$);
   - all other entries $+\infty$.
2. **Merging a bridge child block $\{v, u\}$:** Combine each reachable $(\mathrm{hz}_v, \mathrm{st}_v)$ at $v$ and $(\mathrm{hz}_u, \mathrm{st}_u)$ at $u$ with $\mathrm{hz}_v + \mathrm{hz}_u \le 1$:
   - *Edge $vu \notin M$ ($m = 0$):* requires $\mathrm{st}_u \neq 2$ (as $u$ has no further incident edges) and $\mathrm{EdgeOK}(v, u, \mathbf{1}_{\mathrm{st}_v > 0}, \mathbf{1}_{\mathrm{st}_u > 0}, 0)$; transitions to $(\mathrm{hz}_v + \mathrm{hz}_u, \mathrm{st}_v)$.
   - *Edge $vu \in M$ ($m = 1$):* requires $\mathrm{st}_v = \mathrm{st}_u = 2$ and $\mathrm{EdgeOK}(v, u, 1, 1, 1)$; transitions to $(\mathrm{hz}_v + \mathrm{hz}_u, 1)$.
3. **Merging a cycle child block $C = (v = v_0, v_1, \dots, v_{L-1})$:** Walk linearly across edges $e_0 = v_0 v_1, e_1 = v_1 v_2, \dots, e_{L-1} = v_{L-1} v_0$, maintaining a linear DP table over states $(\mathrm{hz}, \mathrm{st}_0, \mathrm{st}_{\mathrm{prev}}, \mathrm{cm}) \in \{0, 1\} \times \{0, 1, 2\}^2 \times \{0, 1, 2, 3\}$ (at most $72$ states, and at most $54$ after $e_0$):
   - Here $\mathrm{cm} \in \{0, 1, 2, 3\}$ is a $2$-bit mask initialized to $\mathrm{cm}_{\mathrm{init}} := 3$ if $L$ is even and membership in $I$ strictly alternates around $C$ (and $0$ otherwise, since any $M$-edge connects $I$ to $V \setminus I$, so an $M$-alternating cycle must strictly alternate membership in $I$): bit $0$ (`& 1`) tracks whether Pattern E ($e_i \in M \iff i \text{ even}$) holds on all edges processed so far, and bit $1$ (`& 2`) tracks whether Pattern O ($e_i \in M \iff i \text{ odd}$) holds on all edges processed so far.
   - At edge $e_i = v_i v_{i+1}$ ($0 \le i \le L - 2$), combine the current state with $(\mathrm{hz}_{i+1}, \mathrm{st}_{i+1})$ from $\mathrm{dp}[v_{i+1}]$ subject to $\mathrm{hz} + \mathrm{hz}_{i+1} \le 1$:
     - *If $e_i \notin M$:* check $\mathrm{EdgeOK}(v_i, v_{i+1}, x_i, x_{i+1}, 0)$; for $i \ge 1$ require $\mathrm{st}_{\mathrm{prev}} \neq 2$ (as $v_i$ is finalized); update $\mathrm{cm}' = \mathrm{cm} \mathbin{\&} 2$ if $i$ even else $\mathrm{cm} \mathbin{\&} 1$ (and if $i = 0$ and $\mathrm{st}_0 = 0$, $\mathrm{cm}' = 0$ immediately since $v_0 \notin A_X \cup B_X$ precludes both patterns), and set $\mathrm{st}_{\mathrm{prev}}' = \mathrm{st}_{i+1}$.
     - *If $e_i \in M$:* check $\mathrm{EdgeOK}(v_i, v_{i+1}, 1, 1, 1)$ and require both endpoints in state $2$ (for $i = 0$, $\mathrm{st}_0 = \mathrm{st}_1 = 2$, updating both to $1$; for $i \ge 1$, $\mathrm{st}_{\mathrm{prev}} = \mathrm{st}_{i+1} = 2$, updating $\mathrm{st}_{\mathrm{prev}}' = 1$); update $\mathrm{cm}' = \mathrm{cm} \mathbin{\&} 1$ if $i$ even else $\mathrm{cm} \mathbin{\&} 2$.
   - At the closing edge $e_{L-1} = v_{L-1} v_0$: finalize $v_{L-1}$ (either $e_{L-1} \notin M$ with $\mathrm{st}_{\mathrm{prev}} \neq 2$ and $\mathrm{EdgeOK}(v_{L-1}, v_0, x_{L-1}, x_0, 0)$, or $e_{L-1} \in M$ with $\mathrm{st}_{\mathrm{prev}} = \mathrm{st}_0 = 2$, $\mathrm{EdgeOK}(v_{L-1}, v_0, 1, 1, 1)$, updating $\mathrm{st}_0 \leftarrow 1$), compute the final mask $\mathrm{cm}'$ by the same parity rule, and **accept only transitions with $\mathrm{cm}' = 0$** (which by Lemma 5 forbids both Pattern E and Pattern O on even cycles).
4. **Root extraction:** Output $\min\bigl(\mathrm{dp}[r](1, 0),\; \mathrm{dp}[r](1, 1)\bigr)$.

**Correctness of Query B:** By induction on the rooted block-cut tree, $\mathrm{dp}[v](\mathrm{hz}_v, \mathrm{st}_v)$ equals the exact minimum sum of local vertex costs over all partial choices $(A_X, B_X, M, z^*)$ on $T_v$ satisfying Conditions (1)–(2) on every edge of $T_v$, Condition (3) on every cycle block of $T_v$ (Lemma 5), matching-degree $\le 1$ at $v$ (and exact satisfaction $\mathrm{st} \in \{0, 1\}$ at every non-root vertex $u \in V(T_v) \setminus \{v\}$ once its parent block closes), and $|\{z^*\} \cap V(T_v)| = \mathrm{hz}_v$. Requiring $\mathrm{hz}_r = 1$ and $\mathrm{st}_r \in \{0, 1\}$ at the root $r$ yields a bijection with valid peeling witnesses $(A_X, B_X, M, z^*)$ on $G$. Each bridge takes $O(1)$ time and each cycle block of length $L$ takes $O(L)$ time; since $\sum_{\text{blocks}} |E(B)| = |E(G)| = O(n)$, Query B runs in **$O(n)$ time**.

### 5.3 Exact Joint DP Specification for Query C ($O(n)$ Time)
Because the joint cost $|I_S \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_T|$ is strictly vertex-additive in $(x_{1,v}, x_{2,v})$ and the constraints for $w_1 \in \mathrm{ZeroExit}(I_S)$ and $w_2 \in \mathrm{ZeroExit}(I_T)$ act independently on each edge and cycle block, we run the **product** of the Query B state machine on the same rooted block-cut tree:
- **Cut-vertex states:** pairs $(s_1, s_2) \in \{0, \dots, 5\}^2$ (**$36$ states** per vertex $v$).
- **Initialization at $v$:** for each allowed initial pair $(s_1, s_2)$ with flip indicators $(x_1, x_2)$, set cost $x_1 + ((I_S(v) \oplus x_1) \oplus (I_T(v) \oplus x_2)) + x_2$.
- **Bridge and cycle transitions:** product of the Query B transitions on side 1 (for $I_S$) and side 2 (for $I_T$), forbidding $\mathrm{cm}_1' \neq 0$ or $\mathrm{cm}_2' \neq 0$ on closing every cycle block. (Each bridge takes $O(1)$ time and each cycle edge takes $O(1)$ time over the bounded constant state space $\le 54^2$.)
- **Root extraction:** $\min_{s_1, s_2 \in \{3, 4\}} \mathrm{dp}[r](s_1, s_2)$ (i.e. $\mathrm{hz}_1 = \mathrm{hz}_2 = 1$ and $\mathrm{st}_1, \mathrm{st}_2 \in \{0, 1\}$).

By the exact same bottom-up induction, Query C computes $\min_{w_1 \in \mathrm{ZeroExit}(I_S),\, w_2 \in \mathrm{ZeroExit}(I_T)} (|I_S \triangle w_1| + |w_1 \triangle w_2| + |w_2 \triangle I_T|)$ in **$O(n)$ time**.

### 5.4 Complete Algorithm, Total Runtime, and Constructive Sequence Recovery
Given $(G, S, T, k, \ell)$:
1. Build the rooted block-cut tree of $G$ in $O(n)$ time. Compute $I_S = V \setminus S$, $I_T = V \setminus T$, $s = n - k + 1$.
2. If $I_S = I_T$, return distance $0$ (sequence $[S]$).
3. Form $\mathcal{E}(I_S)$ ($|\mathcal{E}(I_S)| \le n$ if $|I_S| = s - 1$, else $1$) and $\mathcal{E}(I_T)$ ($|\mathcal{E}(I_T)| \le n$ if $|I_T| = s - 1$, else $1$).
4. For each $(u, v) \in \mathcal{E}(I_S) \times \mathcal{E}(I_T)$, evaluate Theorem 2(1)–(4) in $O(n)$ time (using $|u \triangle v|$ for $\mathrm{HW} \times \mathrm{HW}$, Query B for $\{s\} \times \mathrm{HW}$ or $\mathrm{HW} \times \{s\}$, and $\min(\text{Lemma 2}, \text{Query C})$ for $\{s\} \times \{s\}$). Take the minimum over all pairs $(u, v)$ (adding $c(I_S) + c(I_T)$).
   - **Decision / Exact Distance Runtime:** $O(n)$ if $|S|, |T| \le k - 1$; $O(n^2)$ if one has size $k$; **$O(n^3)$** if $|S| = |T| = k$.
5. **Constructive Sequence Recovery (when reachable):** Backtracking DP parent pointers for the single winning pair $(u^*, v^*)$ recovers optimal peeling witness(es) in $O(n)$ time; Lemma 1 (Kahn topological sort) converts each witness into an exact shortest prefix/suffix in $O(n)$ time; Lemma 2 constructs a direct slide sequence in $O(n)$ time if that won; Proposition 1 constructs the highway middle segment $w_1 \rightsquigarrow w_2$ in $O(n^2)$ time; prepending/appending the at-most-$1$ level-$k$ step yields an explicit shortest reconfiguration sequence in $\mathcal{R}_{\mathsf{VC}}(G, 0, k)$ of length $\operatorname{dist}_{\mathcal{R}_k(G)}(S, T)$. Total worst-case time: **$O(n^3)$**. This proves Theorem 1. $\square$

---

## 6. Independent Computational Verification (`verify.py`)

The standalone, stdlib-only, strictly zero-float script [`verify.py`](verify.py) implements the full $O(n^3)$ algorithm (both distance computation and complete step-by-step shortest sequence construction, including the constructive Proposition 1 highway algorithm) and verifies it across five independent suites against exact ground-truth BFS on $\mathcal{R}_{\mathsf{VC}}(G, 0, k)$:
- **Suite 1 (Benchmarks, Boundary Cases & Exhaustive BFS):** Exact distance + full step-by-step sequence verification on 14 named benchmark/boundary instances (including `K_1..K_3`, `C_4`, the minimal non-frozen `(|S|=k-1 -> |T|<=k-2)` trap `C4_flower(2)`, extreme detour witnesses `C_4 + P_3` (`dist=12, extra=10`), `C_4 + P_5` (`dist=16, extra=14`), `two_C4_bridge_leaf` (`dist=12`), `C_5 + C_4 + leaf` (`dist=10`), and `C4_flower(2) + leaf` (`dist=9`)), plus exhaustive BFS differential testing over `40` `(cactus, k)` instances (`14,698` pairs exact BFS match, `3,956` full sequences step-verified, `1,798` strict detour pairs matched).
- **Suite 2 (Random Cactus Differential Suite):** `240` random `(cactus, k)` instances (`80` deterministic cacti `n = 5..10`, mixing bridges and $C_3 \dots C_8$) across all 9 slack regimes `(min(2, k-|S|), min(2, k-|T|)) in {0,1,2}^2`, matching exact BFS across all `13,879` pairs (`2,164` unreachable, `1,695` strict detours, `3,128` full sequences step-verified) with `0` discrepancies.
- **Suite 3 (Odd-Cycle Swap Lemma Direct Witness):** Directly verifies Lemma 3 Subcase 4b on `C_5 + leaf` (`n = 6, k = 5`) and `C_5 + C_4` (`n = 8, k = 6`, where all 4 vertices of the attached even cycle $C_4$ lie in $A'_1 \cup B'_1$ yet $C_4$ remains non-$M'$-alternating).
- **Suite 4 (Large-Scale Polynomial-Time Scalability):** Constructs and step-verifies exact shortest sequences on large cacti beyond BFS reach, including `C_4 + P_{25}` (`n = 29, k = 16`, `|S \triangle T| = 2`, exact `dist = 56`, `extra = 54`) and random multi-cycle cacti (`n = 35, k = 19, dist = 16` and `n = 50, k = 33, dist = 33`).
- **Suite 5 (AST Exactness Audit):** Confirms `floats=[]`, `truedivs=[]`, `float_calls=[]`, zero external dependencies.

All 5 suites exit `0` with `PASS` (`28,577` total `(S, T)` pairs exact BFS match, `7,084` full reconstructed sequences independently step-verified).
