# Exact $O(2^n (n + m))$-Time Algorithm for Special Treewidth

**Target:** `targets/bodlaender-2013-special-spaghetti-tw/`  
**Open Problem:** Hans L. Bodlaender, *Dagstuhl Seminar 13331 Report* (`DagRep.3.8.40`, §6.7, p. 63, August 2013; `doi:10.4230/DagRep.3.8.40`), verbatim:
> *"A special tree decomposition is a rooted tree decomposition, such that for each vertex, the bags containing the vertex form a rooted path in the tree from the tree decomposition. The special treewidth is the minimum width of a special tree decomposition. ... Computing the special treewidth and spaghetti treewidth are NP-hard. **Question:** Find efficient exact algorithms to compute the special treewidth or spaghetti treewidth of a given graph. **Remark:** The existence of $O^*(2^n)$ algorithms for these problems is not known."*

*(Note: By Bodlaender–Kratsch–Kreuzen–Kwon–Ok, `arXiv:1404.3155v2` / *Discrete Appl. Math.* **216**:29–46 (2017), §2.1 & §2.3, a rooted tree has every arc directed to a unique root, and a rooted/directed path in a rooted tree is a vertical ancestor–descendant path. Hence `spctw(G)` equals the minimum $\omega(H) - 1$ over all RDV supergraphs $H \supseteq G$. In contrast, exact $O^*(2^n)$ computation of spaghetti treewidth [UV supergraphs] and beating $O^*(2^n)$ for special treewidth remain outside the scope of this proof.)*

---

## 1. Main Theorem

**Theorem 1.** *There is a deterministic, self-contained algorithm that, given any finite simple undirected graph $G = (V, E)$ with $n = |V|$ vertices and $m = |E|$ edges, computes the exact special treewidth $\operatorname{spctw}(G)$ and constructs an optimal special tree decomposition $(T, \{B_x\}_{x \in V(T)})$ of width $\operatorname{spctw}(G)$ (with all bags nonempty) in time $O(2^n (n + m)) = O^*(2^n)$ and space $O(2^n \log n)$ bits (plus $O(n^2)$ for the reconstructed decomposition).*

*(Remark: Computing the exact value needs only one integer in $\{0, \dots, n\}$ per subset $U \subseteq V$; storing the chosen split/add decision needs $O(n)$ bits per subset, or $O(1)$ words per subset for an `add` vertex plus $O(1)$ tag for `split` since the conflict-groups of $U$ are recomputed deterministically during top-down reconstruction in $O(n(n+m))$ total time — giving $O(2^n \log n)$ total space even with witness reconstruction!)*

---

## 2. Definitions and Conflict-Group Decomposition

Let $G = (V, E)$ be a finite simple undirected graph with $n = |V|$ and $m = |E|$. (For an empty graph $n = 0$, no bags are needed; we assume $n \ge 1$.)

- A **tree decomposition** of $G$ is a pair $(T, \mathcal{B})$ where $T$ is a finite tree and $\mathcal{B} = \{B_x\}_{x \in V(T)}$ is a family of subsets (bags) $B_x \subseteq V$ such that:
  - **(T1)** $\bigcup_{x \in V(T)} B_x = V$;
  - **(T2)** for every edge $uv \in E$, there exists $x \in V(T)$ with $\{u, v\} \subseteq B_x$;
  - **(T3)** for every $v \in V$, the induced subgraph $T[P(T, v)]$ is connected (a subtree), where $P(T, v) := \{x \in V(T) : v \in B_x\}$.
- A tree decomposition $(T, \mathcal{B})$ is **special** if $T$ is rooted at some node $r \in V(T)$ (edges oriented from child to parent, toward $r$) and:
  - **(S)** for every $v \in V$, $P(T, v)$ induces a **directed path** in $T$ (equivalently, every node $x \in P(T, v)$ has **at most one child** $y$ of $x$ in $T$ belonging to $P(T, v)$).
- The **width** of $(T, \mathcal{B})$ is $\max_{x \in V(T)} (|B_x| - 1)$, and $\operatorname{spctw}(G)$ is the minimum width over all special tree decompositions of $G$.

**Observation 1 (Connected components).** If $G$ has connected components $H_1, \dots, H_c$, then $\operatorname{spctw}(G) = \max_{1 \le i \le c} \operatorname{spctw}(H_i)$.
*Proof.* Restricting every bag of a special tree decomposition of $G$ of width $w$ to $V(H_i)$ preserves (T1)–(T3) and (S) (since $P(T, v)$ is unchanged for every $v \in V(H_i)$) and satisfies $|B_x \cap V(H_i)| - 1 \le |B_x| - 1 \le w$ for all $x \in V(T)$ (if any bag becomes empty, $|B_x \cap V(H_i)| - 1 = -1 \le 0 \le w$, and contracting an empty node into any neighbor preserves (T1)–(T3) and (S) without creating any branching since no vertex belongs to the empty node!). Conversely, given optimal special tree decompositions $(T_i, \mathcal{B}_i)$ of each $H_i$ with roots $r_i$ and nonempty bags, joining $r_2, \dots, r_c$ as children of $r_1$ yields a valid special tree decomposition of $G$ of width $\max_i \operatorname{spctw}(H_i)$ because the vertex sets $V(H_i)$ are pairwise disjoint (so every $P(T, v)$ is unchanged). $\square$

Thus, assume $G$ is **connected** with $n = |V| \ge 1$.

For any subset $U \subseteq V$, define its **open neighborhood**
$$N_G(U) := \{w \in V \setminus U : \exists u \in U,\ uw \in E\}.$$

**Definition (Conflict-groups of $U$).** For a nonempty subset $U \subseteq V$, let $C_1, \dots, C_p$ be the connected components of the induced subgraph $G[U]$. Define the **conflict graph** $\Gamma(U)$ on vertex set $\{C_1, \dots, C_p\}$ by placing an edge between $C_i$ and $C_j$ ($i \ne j$) iff
$$N_G(C_i) \cap N_G(C_j) \ne \emptyset.$$
For each connected component $\mathcal{K}$ of $\Gamma(U)$, call the union $U_{\mathcal{K}} := \bigcup_{C \in \mathcal{K}} C \subseteq U$ a **conflict-group** of $U$. Let $\operatorname{Grp}(U) = \{U_1, \dots, U_d\}$ be the collection of all conflict-groups of $U$.

**Properties of $\operatorname{Grp}(U)$:**
1. $\{U_1, \dots, U_d\}$ is a partition of $U$ into $d \ge 1$ nonempty subsets.
2. There are **no edges** in $G$ between $U_i$ and $U_j$ for $i \ne j$ (since each $U_i$ is a union of connected components of $G[U]$).
3. The neighborhoods $N_G(U_1), \dots, N_G(U_d)$ are **pairwise disjoint** and partition $N_G(U)$ (since $N_G(U_i) = \bigcup_{C \in \mathcal{K}_i} N_G(C)$, any $w \in N_G(U_i) \cap N_G(U_j)$ would connect some $C \in \mathcal{K}_i$ to some $C' \in \mathcal{K}_j$ in $\Gamma(U)$).
4. **Linear-time computation:** $\operatorname{Grp}(U)$ is computable in $O(n + m)$ time by constructing the auxiliary graph $H_U$ on vertex set $U \sqcup N_G(U)$ keeping all edges of $G[U]$ and all edges between $U$ and $N_G(U)$ (discarding edges with both endpoints in $N_G(U)$): two vertices of $U$ belong to the same conflict-group iff they lie in the same connected component of $H_U$!
   *Proof.* Within $U$, connectivity in $H_U$ yields the components $C_1, \dots, C_p$ of $G[U]$. Vertices of $N_G(U)$ have no edges between themselves in $H_U$, so a path in $H_U$ exits a component $C_i$ to a vertex $w \in N_G(U)$ and immediately enters a component $C_j$ iff $w \in N_G(C_i) \cap N_G(C_j)$, i.e., iff $C_i C_j \in E(\Gamma(U))$. Thus the intersections of the connected components of $H_U$ with $U$ are precisely $U_1, \dots, U_d$. $\square$

---

## 3. Rooted Subproblem and Exact $O^*(2^n)$ Recurrence

For any subset $U \subseteq V$, define an **admissible decomposition** of $U$ of **bag-cap** $q \in \mathbb{N}$ to be a special tree decomposition $(T, \mathcal{B})$ of the induced subgraph $G[U \cup N_G(U)]$ with root $r \in V(T)$ such that:
- **(A1)** $N_G(U) \subseteq B_r$;
- **(A2)** $|B_x| \le q$ for every $x \in V(T)$.

*(When $U = \emptyset$, $N_G(\emptyset) = \emptyset$, and we allow the empty decomposition of bag-cap $0$.)*

Let $f^*(U)$ be the minimum $q \ge 0$ for which $U$ admits an admissible decomposition of bag-cap $q$. In particular, for $U = V$, we have $N_G(V) = \emptyset$, so (A1) is vacuous and
$$\operatorname{spctw}(G) = f^*(V) - 1.$$

Define the dynamic programming function $f : 2^V \to \{0, 1, \dots, n\}$ bottom-up by cardinality $|U|$:
- **Base case ($U = \emptyset$):** $f(\emptyset) := 0$.
- **Split case ($U \ne \emptyset$ and $|\operatorname{Grp}(U)| \ge 2$):** Letting $\operatorname{Grp}(U) = \{U_1, \dots, U_d\}$ ($d \ge 2$),
  $$f(U) := \max\!\Big(\,|N_G(U)|,\ \max_{1 \le i \le d} f(U_i)\,\Big).$$
- **Add case ($U \ne \emptyset$ and $|\operatorname{Grp}(U)| = 1$):**
  $$f(U) := \max\!\Big(\,|N_G(U)| + 1,\ \min_{v \in U} f(U \setminus \{v\})\,\Big).$$

*(Note: For every nonempty $U$ with $G$ connected, if $U = V$ then $|\operatorname{Grp}(V)| = 1$ and $N_G(V) = \emptyset$, so $f(V) \ge 1$; if $U \subsetneq V$ then $N_G(U) \ne \emptyset$, so $f(U) \ge |N_G(U)| \ge 1$.)*

---

## 4. Exact Correctness Proof

### Lemma 1 (Soundness: $f^*(U) \le f(U)$ and Nonempty Witness Construction)
*For every nonempty subset $U \subseteq V$ (with $G$ connected), the recursive construction below produces an admissible decomposition $(T_U, \mathcal{B}_U)$ of $U$ of bag-cap $f(U)$ whose bags are all nonempty.*

*Proof.* By strong induction on $|U|$.

**Case 1: Split case** ($|\operatorname{Grp}(U)| = d \ge 2$, $\operatorname{Grp}(U) = \{U_1, \dots, U_d\}$).  
Note that $1 \le |U_i| < |U|$ for every $i$. By the induction hypothesis, each $U_i$ has an admissible decomposition $(T_i, \mathcal{B}_i)$ with root $r_i$, bag-cap $f(U_i)$, $N_G(U_i) \subseteq B_{r_i}$, and all bags nonempty.  
Form $(T_U, \mathcal{B}_U)$ by creating a new root $r$ with bag $B_r := N_G(U)$ and attaching $r_1, \dots, r_d$ as the children of $r$.
- *Nonempty bags:* Since $d \ge 2$ and $G$ is connected, we must have $U \subsetneq V$, so $N_G(U) \ne \emptyset$, hence $|B_r| \ge 1$. All other bags are nonempty by IH.
- *Bag-cap:* $|B_r| = |N_G(U)| \le f(U)$, and every bag in $T_i$ has size $\le f(U_i) \le f(U)$.
- *(A1):* $B_r = N_G(U)$ by definition.
- *(T1):* $\bigcup_i (U_i \cup N_G(U_i)) \cup N_G(U) = U \cup N_G(U)$.
- *(T2):* Consider any edge $xy$ of $G[U \cup N_G(U)]$.
  - If $x, y \in N_G(U)$, then $\{x, y\} \subseteq B_r$.
  - If $x, y \in U$, Property 2 of $\operatorname{Grp}(U)$ ensures $x, y$ belong to the same $U_i$, so $xy$ is covered in $T_i$ by IH.
  - If $x \in U$ and $y \in N_G(U)$, let $U_i$ be the group containing $x$; then $y \in N_G(U_i)$, so $xy$ is an edge of $G[U_i \cup N_G(U_i)]$ and is covered in $T_i$ by IH.
- *(T3) and (S):* Take any vertex $z \in U \cup N_G(U)$.
  - If $z \in U$, let $U_i$ be the unique group containing $z$. Since $U_1, \dots, U_d$ are pairwise disjoint and $N_G(U_j) \subseteq V \setminus U$, we have $z \notin B_r$ and $z \notin V(T_j)$-bags for all $j \ne i$. Hence $P(T_U, z) = P(T_i, z)$, which induces a directed path in $T_i$ (and therefore in $T_U$) by IH.
  - If $z \in N_G(U)$, then by Property 3 of $\operatorname{Grp}(U)$, $z$ belongs to $N_G(U_i)$ for a **unique** index $i \in \{1, \dots, d\}$, and $z \notin U_j \cup N_G(U_j)$ for all $j \ne i$. Thus $P(T_U, z) = \{r\} \cup P(T_i, z)$. By IH, $P(T_i, z)$ induces a directed path in $T_i$ containing $r_i$ (since $z \in N_G(U_i) \subseteq B_{r_i}$). Because $r$ is the parent of $r_i$, $r_i$ is the unique top node of $P(T_i, z)$ and $r$ has exactly one child ($r_i$) in $P(T_U, z)$, so $P(T_U, z)$ induces a directed path in $T_U$.

**Case 2: Add case** ($|\operatorname{Grp}(U)| = 1$).  
Let $v \in U$ minimize $f(U \setminus \{v\})$, and set $U' := U \setminus \{v\}$. Define root $r$ with bag $B_r := N_G(U) \cup \{v\}$.
- If $U' = \emptyset$ (so $U = \{v\}$), let $T_U$ be the single node $r$ with $B_r = N_G(U) \cup \{v\}$. Clearly $|B_r| = |N_G(U)| + 1 = f(U) \ge 1$, (A1) holds, and every vertex/edge of $G[U \cup N_G(U)]$ lies inside $B_r$, with every $P(T_U, z) = \{r\}$ a directed path.
- If $U' \ne \emptyset$, note that $N_G(U') \subseteq N_G(U) \cup \{v\} = B_r$. By IH, $U'$ has an admissible decomposition $(T', \mathcal{B}')$ with root $r'$, bag-cap $f(U')$, $N_G(U') \subseteq B_{r'}$, and all bags nonempty. Form $(T_U, \mathcal{B}_U)$ by attaching $r'$ as the **sole** child of $r$.
  - *Nonempty bags:* $v \in B_r$, so $|B_r| \ge 1$; all bags in $T'$ are nonempty by IH.
  - *Bag-cap:* $|B_r| = |N_G(U)| + 1 \le f(U)$, and all bags in $T'$ have size $\le f(U') \le f(U)$.
  - *(A1):* $N_G(U) \subseteq B_r$.
  - *(T1):* $B_r \cup (U' \cup N_G(U')) = U \cup N_G(U)$ (since $U = U' \cup \{v\}$ and $N_G(U') \subseteq N_G(U) \cup \{v\}$).
  - *(T2):* Any edge inside $B_r$ (including all edges between $N_G(U)$ and $N_G(U) \cup \{v\}$) is covered by $B_r$. Any edge with at least one endpoint $u \in U'$ has its other endpoint $w$ in $U' \cup N_G(U')$, so $uw$ is covered in $T'$ by IH.
  - *(T3) and (S):* Take any $z \in U \cup N_G(U)$.
    - If $z \in U'$, then $z \notin B_r$, so $P(T_U, z) = P(T', z)$, a directed path by IH.
    - If $z \in B_r = N_G(U) \cup \{v\}$ and $z \notin N_G(U')$, then $z \notin U' \cup N_G(U')$, so $P(T_U, z) = \{r\}$, a single-node directed path.
    - If $z \in B_r$ and $z \in N_G(U')$, then $P(T_U, z) = \{r\} \cup P(T', z)$, where $P(T', z)$ is a directed path in $T'$ containing $r'$ (by (A1) for $T'$). Since $r$ is the parent of $r'$, $P(T_U, z)$ induces a directed path in $T_U$. $\square$

---

### Lemma 2 (Completeness: $f(U) \le f^*(U)$)
*For every subset $U \subseteq V$, we have $f(U) \le f^*(U)$.*

*Proof.* Let $U \subseteq V$ and let $(T, \mathcal{B})$ be an admissible decomposition of $U$ with root $r$, bag-cap $q = f^*(U)$, and $N_G(U) \subseteq B_r$. We prove $f(U) \le q$ by strong induction on the pair $(|U|,\ |V(T)|)$ ordered lexicographically.

- **Base case ($U = \emptyset$):** $f(\emptyset) = 0 \le q$.

Now assume $U \ne \emptyset$. Note first that $|N_G(U)| \le |B_r| \le q$ by (A1) and (A2).

**Case A: $B_r \cap U \ne \emptyset$.**  
- **Subcase A1 ($|\operatorname{Grp}(U)| = 1$):** Pick any $v \in B_r \cap U$, and let $U' := U \setminus \{v\}$. Since $v \notin N_G(U)$ and $v \in B_r$, we have $|N_G(U)| + 1 = |N_G(U) \cup \{v\}| \le |B_r| \le q$. Moreover, $N_G(U') \subseteq N_G(U) \cup \{v\} \subseteq B_r$. Let $(T', \mathcal{B}')$ be obtained from $(T, \mathcal{B})$ by intersecting every bag with $U' \cup N_G(U')$ (i.e., deleting all vertices of $N_G(U) \setminus N_G(U')$ from every bag). For every vertex $z \in U' \cup N_G(U')$, its bag-set $P(T', z) = P(T, z)$ is unchanged, so (T1), (T3), and (S) hold; every edge of $G[U' \cup N_G(U')]$ remains covered (T2); $N_G(U') \subseteq B_r'$ (A1); and $|B_x'| \le |B_x| \le q$ (A2). Hence $(T', \mathcal{B}')$ is an admissible decomposition of $U'$ of bag-cap $q$. Since $|U'| = |U| - 1 < |U|$, the induction hypothesis gives $f(U') \le q$. Therefore
  $$f(U) = \max\!\Big(|N_G(U)| + 1,\ \min_{u \in U} f(U \setminus \{u\})\Big) \le \max(|N_G(U)| + 1,\ f(U')) \le q.$$
- **Subcase A2 ($|\operatorname{Grp}(U)| = d \ge 2$, $\operatorname{Grp}(U) = \{U_1, \dots, U_d\}$):** For each $i \in \{1, \dots, d\}$, we have $1 \le |U_i| < |U|$ and $N_G(U_i) \subseteq N_G(U) \subseteq B_r$. Intersecting every bag of $(T, \mathcal{B})$ with $U_i \cup N_G(U_i)$ leaves $P(T, z)$ unchanged for every $z \in U_i \cup N_G(U_i)$, preserves (T1)–(T3), (S), (A1) ($N_G(U_i) \subseteq B_r \cap (U_i \cup N_G(U_i))$), and (A2) (bag sizes only shrink). By IH on $|U_i| < |U|$, we get $f(U_i) \le q$ for every $i$. Since $|N_G(U)| \le q$,
  $$f(U) = \max\!\Big(|N_G(U)|,\ \max_{1 \le i \le d} f(U_i)\Big) \le q.$$

**Case B: $B_r \cap U = \emptyset$.**  
Let $c_1, \dots, c_s$ be the children of $r$ in $T$, and let $T_j$ be the rooted subtree of $T$ rooted at $c_j$. Since $U \ne \emptyset$, (T1) forces $s \ge 1$. For each $j \in \{1, \dots, s\}$, define
$$W_j := \Big(\bigcup_{x \in V(T_j)} B_x\Big) \cap U.$$
Because $B_r \cap U = \emptyset$, for every $u \in U$ the connected nonempty set $P(T, u)$ avoids $r$ and therefore lies entirely inside a **unique** subtree $T_j$. Thus $\{W_1, \dots, W_s\}$ partitions $U$ into pairwise disjoint sets (some possibly empty).

- **Subcase B1 (at most one $W_j$ is nonempty):** Say $W_1 = U$ (and $W_j = \emptyset$ for $j \ge 2$). Consider the subtree $T_1$ rooted at $c_1$ with the restricted bags $\{B_x\}_{x \in V(T_1)}$. Every $u \in U$ has $P(T, u) \subseteq V(T_1)$. For every $w \in N_G(U)$, there is an edge $uw \in E$ with $u \in U$; by (T2), some bag $B_x$ contains $\{u, w\}$, and since $u \in B_x$, necessarily $x \in V(T_1)$. Because $w \in N_G(U) \subseteq B_r$ (by (A1)) and $P(T, w)$ is connected (T3), the path in $T$ from $r$ to $x \in V(T_1)$ passes through $c_1$, forcing $w \in B_{c_1}$. Thus $N_G(U) \subseteq B_{c_1}$, so $(T_1, \{B_x\}_{x \in V(T_1)})$ is an admissible decomposition of $U$ of bag-cap $q$ with $|V(T_1)| < |V(T)|$! By IH on $(|U|, |V(T_1)|) < (|U|, |V(T)|)$, $f(U) \le q$.

- **Subcase B2 (at least two $W_j$ are nonempty):**  
  *Claim:* Every conflict-group $U_i \in \operatorname{Grp}(U)$ is contained in a single $W_j$.  
  *Proof of Claim.* First, for any edge $uu' \in E$ with $u, u' \in U$, (T2) places $\{u, u'\}$ in some bag $B_x$; since $B_r \cap U = \emptyset$, $x$ lies in some $T_j$, so $u, u' \in W_j$. Because the $W_j$ are disjoint, every connected component $C$ of $G[U]$ lies wholly inside a unique $W_{j(C)}$. Second, suppose two components $C, C'$ of $G[U]$ are adjacent in $\Gamma(U)$, so there exists $w \in N_G(C) \cap N_G(C')$. Then $w \in N_G(U) \subseteq B_r$ by (A1). By the same argument as in Subcase B1, the edge from $w$ to $C$ is covered inside $T_{j(C)}$, forcing $w \in B_{c_{j(C)}}$, and the edge from $w$ to $C'$ is covered inside $T_{j(C')}$, forcing $w \in B_{c_{j(C')}}$. If $j(C) \ne j(C')$, then $r \in P(T, w)$ has **two distinct children** $c_{j(C)}, c_{j(C')} \in P(T, w)$, **contradicting the special property (S)**! Hence $j(C) = j(C')$. By connectivity in $\Gamma(U)$, all components in a conflict-group $U_i$ share the same $j$, so $U_i \subseteq W_j$. $\square$

  Since at least two $W_j$ are nonempty and $\operatorname{Grp}(U)$ partitions $U$, necessarily **$d = |\operatorname{Grp}(U)| \ge 2$** and $1 \le |U_i| < |U|$ for every $i \in \{1, \dots, d\}$.  
  For each $i$, let $j_i$ be the unique index with $U_i \subseteq W_{j_i}$. For every $w \in N_G(U_i)$, we have $w \in N_G(U) \subseteq B_r$ and $w$ has a neighbor in $U_i \subseteq W_{j_i}$, so by (T2) and (T3) exactly as above, $w \in B_{c_{j_i}}$. Thus $N_G(U_i) \subseteq B_{c_{j_i}}$. Intersecting every bag of $T_{j_i}$ with $U_i \cup N_G(U_i)$ yields an admissible decomposition of $U_i$ of bag-cap $q$ (every $u \in U_i$ has $P(T, u) \subseteq V(T_{j_i})$, every edge of $G[U_i \cup N_G(U_i)]$ is covered in $T_{j_i}$, (T3) and (S) are preserved since $P(T, z) \cap V(T_{j_i})$ induces a directed path in $T_{j_i}$ whenever $z \in U_i \cup N_G(U_i)$, and bag sizes only shrink). By IH on $|U_i| < |U|$, $f(U_i) \le q$ for all $i$. Combined with $|N_G(U)| \le q$, we conclude
  $$f(U) = \max\!\Big(|N_G(U)|,\ \max_{1 \le i \le d} f(U_i)\Big) \le q. \qquad \square$$

---

## 5. Proof of Theorem 1 (Runtime, Space, and Witness Extraction)

Given a simple graph $G = (V, E)$ with $n = |V|$ and $m = |E|$:
1. Find the connected components $H_1, \dots, H_c$ of $G$ in $O(n + m)$ time. By Observation 1, it suffices to solve each connected component $H_t$ (with $n_t = |V(H_t)|$, $m_t = |E(H_t)|$, $\sum_t n_t = n$, $\sum_t m_t = m$).
2. On a connected component $H = (V_H, E_H)$ of order $n_H \le n$:
   - Iterate over all $2^{n_H}$ subsets $U \subseteq V_H$ in non-decreasing order of $|U|$ (e.g., indexed by an $n_H$-bit integer $0, \dots, 2^{n_H} - 1$, where $U \setminus \{v\} < U$ always).
   - For each nonempty $U$:
     - Compute $N_H(U)$ and the conflict-groups $\operatorname{Grp}(U)$ in $O(n_H + m_H)$ time via BFS/DFS on $H_U = (U \sqcup N_H(U),\ E(H[U]) \cup E_H(U, N_H(U)))$ (Section 2, Property 4).
     - If $|\operatorname{Grp}(U)| \ge 2$, compute $f(U) = \max(|N_H(U)|, \max_{U_i \in \operatorname{Grp}(U)} f(U_i))$ in $O(n_H)$ time (since $|\operatorname{Grp}(U)| \le |U| \le n_H$).
     - If $|\operatorname{Grp}(U)| = 1$, scan all $v \in U$ to compute $\min_{v \in U} f(U \setminus \{v\})$ and set $f(U) = \max(|N_H(U)| + 1, \min_{v \in U} f(U \setminus \{v\}))$ in $O(n_H)$ time. Store the optimal `add` vertex $v^*(U)$ (or a sentinel indicating `split`).
   - Return $\operatorname{spctw}(H) = f(V_H) - 1$.
   - Reconstruct $(T_H, \mathcal{B}_H)$ top-down from $U = V_H$ following Lemma 1: each node corresponds either to a `split` (strictly partitioning $U$ into $\operatorname{Grp}(U)$ in $O(n_H + m_H)$ time) or to an `add` (removing $v^*(U)$ from $U$ in $O(n_H + m_H)$ time). Since the total number of tree nodes created is at most $2n_H - 1$ (every `add` consumes 1 vertex of $V_H$, and every `split` has arity $\ge 2$ on disjoint nonempty parts, so at most $n_H - 1$ split nodes exist!), reconstruction takes $O(n_H (n_H + m_H))$ time and produces an explicit optimal special tree decomposition with at most $2n_H - 1$ nonempty bags!
3. Join the roots of $(T_{H_2}, \mathcal{B}_{H_2}), \dots, (T_{H_c}, \mathcal{B}_{H_c})$ as children of the root of $(T_{H_1}, \mathcal{B}_{H_1})$, and output $\max_t \operatorname{spctw}(H_t)$.

**Correctness:** Immediate from Observation 1, Lemma 1, and Lemma 2: for every connected component $H$, $f^*(V_H) \le f(V_H) \le f^*(V_H)$, so $f(V_H) - 1 = f^*(V_H) - 1 = \operatorname{spctw}(H)$, and Lemma 1 constructs a valid special tree decomposition achieving this exact width with all bags nonempty.

**Time complexity:** $\sum_{t=1}^c O\big(2^{n_t}(n_t + m_t)\big) \le O\big(2^n (n + m)\big) = O^*(2^n)$.

**Space complexity:** Storing `f[U]` ($\in \{0, \dots, n_H\}$) and `choice[U]` ($\in \{0, \dots, n_H - 1\} \cup \{\mathrm{SPLIT}\}$) for each subset $U \subseteq V_H$ uses $O(\log n)$ bits per subset, hence $O(2^n \log n)$ bits in total (plus $O(n^2)$ for the reconstructed decomposition, which has at most $2n - 1$ bags each of size $\le n$). $\square$

---

## 6. Relationship to RDV Supergraphs (Immediate Corollary)

**Corollary 1.** *The exact algorithm of Theorem 1 computes $\min\{\omega(H) - 1 : H \supseteq G,\ H \text{ is an RDV graph}\}$ in $O(2^n(n + m))$ time.*  
*Proof.* By Bodlaender–Kratsch–Kreuzen–Kwon–Ok (`arXiv:1404.3155v2`, §2.3), $\operatorname{spctw}(G) \le k$ iff $G$ is a subgraph of an RDV graph with clique number at most $k + 1$; filling every bag of the output decomposition $(T, \mathcal{B})$ into a clique explicitly outputs the witnessing RDV supergraph. $\square$

---

## 7. Honest Scope Exclusions

- This result resolves the **special treewidth** half of Bodlaender's *Dagstuhl 13331* §6.7 open problem (*"Find efficient exact algorithms to compute the special treewidth or spaghetti treewidth of a given graph. Remark: The existence of $O^*(2^n)$ algorithms for these problems is not known."*).
- It does **not** give an $O^*(2^n)$ algorithm for **spaghetti treewidth** (UV supergraphs) or **directed spaghetti treewidth** (DV supergraphs), nor does it beat $O^*(2^n)$ (i.e., $O((2 - \varepsilon)^n)$) for special treewidth.
