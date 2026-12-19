# Strong $\mathsf{NP}$-Completeness of Minimum-Length Path Decomposition of Width $k = 4$ for Connected Graphs

## 1. Problem Statement and Main Theorem

Following Dereniowski, Kubiak, and Zwols (*Minimum length path decompositions*, `arXiv:1302.2788v1` / *J. Comput. Syst. Sci.* **81**(8):1715–1747, 2015, `doi:10.1016/j.jcss.2015.06.011`, `preliminaries.tex` & `PATH.tex` L267):

A **path decomposition** of a simple undirected graph $G = (V, E)$ is a sequence $\mathcal{P} = (X_1, \dots, X_\ell)$ of subsets (bags) of $V$ such that:
1. *(Vertex coverage)* $\bigcup_{t=1}^{\ell} X_t = V$;
2. *(Edge coverage)* for every $\{u, v\} \in E$, there exists $t \in \{1, \dots, \ell\}$ with $\{u, v\} \subseteq X_t$;
3. *(Running intersection)* for every $v \in V$, the index set $\{t \in \{1, \dots, \ell\} : v \in X_t\}$ is a contiguous interval $[\alpha(v), \beta(v)]$.

The **width** of $\mathcal{P}$ is $\mathrm{width}(\mathcal{P}) := \max_{1 \le t \le \ell} |X_t| - 1$, and its **length** is $\mathrm{len}(\mathcal{P}) := \ell$. For fixed $k \ge 1$, the decision problem $\mathrm{LCPD}_k$ (equivalently $\mathrm{MLPD}_k$) asks, given a graph $G$ and integer $\ell \ge 1$, whether $G$ admits a path decomposition of width at most $k$ and length at most $\ell$.

Dereniowski, Kubiak, and Zwols proved that $\mathrm{LCPD}_k$ is in $\mathsf{P}$ for all $k \le 3$ (even on disconnected graphs), strongly $\mathsf{NP}$-complete for all $k \ge 4$ on disconnected graphs, and strongly $\mathsf{NP}$-complete for all $k \ge 5$ on connected graphs, leaving $k = 4$ for connected graphs as their primary open question (`PATH.tex` L267: *"The most immediate open question is the complexity status of the minimum-length path decomposition of width $k=4$ for connected graphs"*).

**Theorem 1 (Strong $\mathsf{NP}$-Completeness of Connected $\mathrm{LCPD}_4$).** *Deciding whether a **connected** simple undirected graph $G$ admits a path decomposition of width at most $4$ and length at most $\ell$ is **strongly $\mathsf{NP}$-complete**.*

Combined with the polynomial-time algorithm for $k \le 3$ and the $\mathsf{NP}$-completeness for $k \ge 5$ (`1302.2788`), Theorem 1 completes the full complexity dichotomy for connected graphs: $\mathrm{LCPD}_k$ on connected graphs is in $\mathsf{P}$ for $k \le 3$ and strongly $\mathsf{NP}$-complete for every fixed $k \ge 4$.

*Scope remark.* Theorem 1 settles the exact connected $k = 4$ complexity question of `PATH.tex` L267. Other open questions in `PATH.tex` L267–269 (low-degree polynomial algorithms for $k \le 3$, approximation algorithms / width–length trade-offs, and restricted subclasses such as $2$-connected graphs) are not addressed here and remain open.

---

## 2. Preliminaries: Standard Properties of Path Decompositions

We recall two standard elementary facts for any path decomposition $\mathcal{P} = (X_1, \dots, X_\ell)$ of a graph $G$:

- **Fact 1 (Connectivity Separation).** *If $H$ is a connected subgraph of $G$ intersecting $X_p$ and $X_q$ ($p \le q$), then $X_t \cap V(H) \neq \emptyset$ for every $t \in \{p, \dots, q\}$.*
  *(Proof: Otherwise $(A, B)$ with $A = V(H) \cap \bigcup_{i < t} X_i$ and $B = V(H) \cap \bigcup_{i > t} X_i$ would partition $V(H)$ into two nonempty sets with no edge between them by edge coverage and running intersection, contradicting connectedness of $H$.)*
- **Fact 2 (Clique Containment / Helly Property).** *For every clique $K \subseteq V(G)$, there exists $t \in \{1, \dots, \ell\}$ such that $K \subseteq X_t$.*
  *(Proof: For each $v \in K$, let $I_v = [\alpha(v), \beta(v)]$. Every pair $u, v \in K$ shares an edge, so $I_u \cap I_v \neq \emptyset$. Set $t := \max_{v \in K} \alpha(v)$; then $\alpha(u) \le t \le \beta(u)$ for every $u \in K$, hence $K \subseteq X_t$.)*

**Proposition 1 ($\mathsf{NP}$-Membership).** *Deciding whether a graph $G = (V, E)$ admits a path decomposition of width at most $4$ and length at most $\ell$ is in $\mathsf{NP}$.*

*Proof.* Every path decomposition $\mathcal{P} = (X_1, \dots, X_r)$ of $G$ can be shortened without increasing width or length by repeatedly deleting any bag $X_t$ that is a subset of an adjacent bag ($X_t \subseteq X_{t-1}$ or $X_t \subseteq X_{t+1}$). In the resulting non-redundant path decomposition $\mathcal{P}' = (X'_1, \dots, X'_{r'})$, each consecutive transition $X'_t \to X'_{t+1}$ must either introduce at least one new vertex never seen in $X'_1, \dots, X'_t$ or forget at least one vertex never seen again in $X'_{t+1}, \dots, X'_{r'}$ (otherwise $X'_{t+1} \subseteq X'_t$ or $X'_t \subseteq X'_{t+1}$). Since each of the $|V|$ vertices is introduced once and forgotten at most once, $r' \le 2|V| + 1$. Thus any $\mathrm{YES}$-instance admits a witness decomposition of length $\le \min(\ell, 2|V| + 1)$ whose width, vertex/edge coverage, and running-intersection axioms are verifiable in polynomial time. $\square$

---

## 3. Bookend-Trapped Hub Reduction from `3-Partition`

We reduce from **`3-Partition`** (Garey & Johnson 1979, strongly $\mathsf{NP}$-complete): given $3m$ positive integers $S = (w_1, \dots, w_{3m})$ and an integer $b \ge 3$ satisfying $\sum_{i=1}^{3m} w_i = m b$ and $b/4 < w_i < b/2$ for all $i \in \{1, \dots, 3m\}$, decide whether $\{1, \dots, 3m\}$ can be partitioned into $m$ sets $S_1, \dots, S_m$ such that $\sum_{i \in S_j} w_i = b$ for all $j = 1, \dots, m$. (Because `3-Partition` is strongly $\mathsf{NP}$-complete, $b$ may be assumed polynomial in $m$.)

Given $(S, b)$, construct a simple undirected graph $G^*(S, b)$ as follows:

1. **Hub vertex:** Create a single hub vertex $s$.
2. **Backbone $B_{m, b}$ (disjoint from $\{s\}$):**
   - Create $m + 1$ pairwise disjoint copies of $K_4$, denoted $K_4^1, \dots, K_4^{m+1}$, with four distinct vertices $\{a_j, b_j, c_j, d_j\} = V(K_4^j)$ for each $j \in \{1, \dots, m + 1\}$.
   - Create two **$s$-free bookend $K_5$ cliques**:
     - $K_5^0$: a $K_5$ consisting of $a_1 \in V(K_4^1)$ plus $4$ fresh vertices (disjoint from $\{s\}$ and all other cliques);
     - $K_5^{m+2}$: a $K_5$ consisting of $b_{m+1} \in V(K_4^{m+1})$ plus $4$ fresh vertices (disjoint from $\{s\}$ and all other cliques).
   - For each $j \in \{1, \dots, m\}$, connect $b_j \in V(K_4^j)$ to $a_{j+1} \in V(K_4^{j+1})$ by an internally vertex-disjoint path $P_b^j$ of length $b$ ($b$ edges and $b + 1$ vertices $p_{j, 0} = b_j, p_{j, 1}, \dots, p_{j, b} = a_{j+1}$). No internal vertex of $P_b^j$ is adjacent to $s$.
   - Join $s$ by edges to **every** vertex of $K_4^1, \dots, K_4^{m+1}$, forming $m + 1$ cliques of size $5$:
     $$K_5^j \;:=\; V(K_4^j) \cup \{s\} \qquad (j = 1, \dots, m + 1).$$
   Notice that $B_{m, b} := G^*[V(K_5^0) \cup V(K_5^{m+2}) \cup \bigcup_{j=1}^{m+1} V(K_4^j) \cup \bigcup_{j=1}^m V(P_b^j)]$ is a connected subgraph completely disjoint from $\{s\}$.
3. **$3m$ Item Chains $H_1, \dots, H_{3m}$:**
   - For each $i \in \{1, \dots, 3m\}$, form a chain $H_i^{\circ}$ on $3 w_i - 1$ fresh vertices consisting of $w_i$ pairwise vertex-disjoint edges $K_2^{i, q} = \{u_{i, q}, v_{i, q}\}$ ($q = 1, \dots, w_i$) and $w_i - 1$ fresh vertices $z_{i, 1}, \dots, z_{i, w_i - 1}$, together with the $w_i - 1$ triangles $K_3^{i, q} = \{v_{i, q}, z_{i, q}, u_{i, q+1}\}$ ($q = 1, \dots, w_i - 1$).
   - Join $s$ by edges to **every** vertex of $H_i^{\circ}$, forming $w_i$ cliques of size $3$ and $w_i - 1$ cliques of size $4$:
     $$C_3^{i, q} \;:=\; K_2^{i, q} \cup \{s\} \quad (1 \le q \le w_i), \qquad C_4^{i, q} \;:=\; K_3^{i, q} \cup \{s\} \quad (1 \le q \le w_i - 1).$$
4. **Target length:** Set
   $$\ell \;:=\; (m + 3) + \sum_{i=1}^{3m} (2 w_i - 1) \;=\; 3 - 2m + 2 m b.$$

Let $\mathcal{K} := \{K_5^0, K_5^1, \dots, K_5^{m+1}, K_5^{m+2}\} \cup \{C_3^{i, q} : 1 \le i \le 3m,\, 1 \le q \le w_i\} \cup \{C_4^{i, q} : 1 \le i \le 3m,\, 1 \le q \le w_i - 1\}$ be the family of **designated cliques** of $G^*(S, b)$.

**Observation 1 (Connectedness, Size, and Clique Count).**
- $G^*(S, b)$ is **connected**: $B_{m, b}$ is connected, $s$ is adjacent to $V(K_4^1) \subseteq V(B_{m, b})$, and every $H_i^{\circ}$ is adjacent to $s$.
- $|V(G^*(S, b))| = 1 + 4(m + 1) + 8 + m(b - 1) + \sum_{i=1}^{3m}(3 w_i - 1) = 4 m b + 13$, which is polynomial in $m + b$ (hence polynomial in the unary input size of `3-Partition`).
- $|\mathcal{K}| = (m + 3) + \sum_{i=1}^{3m} w_i + \sum_{i=1}^{3m} (w_i - 1) = (m + 3) + m b + (m b - 3m) = 3 - 2m + 2 m b = \ell$.

---

## 4. Completeness and Soundness

**Lemma 1 (Completeness).** *If $(S, b)$ is a $\mathrm{YES}$-instance of `3-Partition`, then $G^*(S, b)$ admits a path decomposition of width $4$ and length $\ell$.*

*Proof.* Let $S_1, \dots, S_m$ be a partition of $\{1, \dots, 3m\}$ with $\sum_{i \in S_j} w_i = b$ for every $j = 1, \dots, m$. Construct a sequence $\mathcal{P}$ of bags as follows:
1. Begin with bag $V(K_5^0)$.
2. For each $j = 1, \dots, m$:
   - Append bag $V(K_5^j) = V(K_4^j) \cup \{s\}$, and initialize $r := 0$.
   - For each $i \in S_j$ (in any fixed order):
     - For each $q = 1, \dots, w_i$:
       - Append bag $C_3^{i, q} \cup \{p_{j, r + q - 1}, p_{j, r + q}\}$;
       - If $q < w_i$, append bag $C_4^{i, q} \cup \{p_{j, r + q}\}$.
     - Update $r := r + w_i$.
3. Append bag $V(K_5^{m+1})$, and finally append bag $V(K_5^{m+2})$.

Clearly $\mathrm{len}(\mathcal{P}) = 1 + \sum_{j=1}^m (1 + \sum_{i \in S_j}(2w_i - 1)) + 2 = (m + 3) + \sum_{i=1}^{3m}(2w_i - 1) = \ell$, and every bag has cardinality exactly $5$ ($\mathrm{width}(\mathcal{P}) = 4$).

- *Edge & vertex coverage:* Every clique $K \in \mathcal{K}$ appears in a bag of $\mathcal{P}$, covering every edge inside $K_5^0, \dots, K_5^{m+2}$, every edge inside $H_i^{\circ}$, and every edge incident to $s$. For each $j \in \{1, \dots, m\}$, since $\sum_{i \in S_j} w_i = b$, the $b$ edges $\{p_{j, t-1}, p_{j, t}\}$ ($1 \le t \le b$) of $P_b^j$ appear bijectively in the $b$ bags containing $\{C_3^{i, q} : i \in S_j, 1 \le q \le w_i\}$. Since $G^*(S, b)$ has no isolated vertices, vertex coverage follows.
- *Running intersection:*
  - The hub $s$ appears in every bag from $V(K_5^1)$ (bag $2$) through $V(K_5^{m+1})$ (bag $\ell - 1$).
  - $a_1 \in K_5^0 \cap K_5^1$ appears in bags $1$ and $2$; $b_{m+1} \in K_5^{m+1} \cap K_5^{m+2}$ appears in bags $\ell - 1$ and $\ell$.
  - For each $j \in \{1, \dots, m\}$, $b_j = p_{j, 0}$ appears in $V(K_5^j)$ and the immediately following bag; $a_{j+1} = p_{j, b}$ appears in the last bag before $V(K_5^{j+1})$ and in $V(K_5^{j+1})$.
  - Each internal path vertex $p_{j, t}$ ($1 \le t \le b - 1$) appears either in two consecutive bags (between two distinct items $i, i' \in S_j$) or in three consecutive bags ($C_3^{i, q}, C_4^{i, q}, C_3^{i, q+1}$ within one item $i \in S_j$).
  - Every vertex of $H_i^{\circ}$ appears either in one bag ($u_{i, 1}, v_{i, w_i}, z_{i, q}$) or in two consecutive bags ($v_{i, q}$ in $C_3^{i, q}, C_4^{i, q}$; $u_{i, q+1}$ in $C_4^{i, q}, C_3^{i, q+1}$).
  - Every remaining vertex of $K_5^0, K_4^j, K_5^{m+2}$ appears in exactly one bag.

Thus $\mathcal{P}$ is a valid path decomposition of $G^*(S, b)$ of width $4$ and length $\ell$. $\square$

---

Now let $\mathcal{P} = (X_1, \dots, X_{\ell'})$ be **any** path decomposition of $G^*(S, b)$ of width at most $4$ and length $\ell' \le \ell$. By Fact 2, for each $j \in \{0, 1, \dots, m + 2\}$ there exists an index $c_j \in \{1, \dots, \ell'\}$ such that $V(K_5^j) \subseteq X_{c_j}$. Because $|V(K_5^j)| = 5 \ge |X_{c_j}|$, we have $X_{c_j} = V(K_5^j)$, and since the sets $V(K_5^j)$ are pairwise distinct, the indices $c_0, c_1, \dots, c_{m+2}$ are pairwise distinct.

**Lemma 2 (Monotonic Backbone Order and Hub Trapping).**
1. *Either $c_0 < c_1 < \dots < c_{m+2}$ or $c_0 > c_1 > \dots > c_{m+2}$.*
2. *Assuming without loss of generality (by reversing $\mathcal{P}$ if needed) that $c_0 < c_1 < \dots < c_{m+2}$, the hub vertex $s$ satisfies $s \notin X_t$ for all $t \le c_0$ and all $t \ge c_{m+2}$.*

*Proof.*
(1) Suppose for contradiction that $c_0, \dots, c_{m+2}$ is not monotonic. Then there exist indices $0 \le \alpha < \beta < \gamma \le m + 2$ such that either $c_\gamma$ lies strictly between $c_\alpha$ and $c_\beta$, or $c_\alpha$ lies strictly between $c_\beta$ and $c_\gamma$.
- If $c_\gamma$ lies strictly between $c_\alpha$ and $c_\beta$: consider the connected path $Q_{\alpha, \beta}$ in $B_{m, b}$ starting at $a_1$ (if $\alpha = 0$) or $b_\alpha$ (if $\alpha \ge 1$), traversing $K_4^{\max(\alpha, 1)}, P_b^{\max(\alpha, 1)}, \dots, P_b^{\beta - 1}$, and ending at $a_\beta \in V(K_4^\beta)$ (for $\alpha = 0, \beta = 1$, $Q_{0, 1}$ is the single vertex $a_1 \in V(K_5^0) \cap V(K_5^1)$). Notice $Q_{\alpha, \beta}$ uses only vertices in $V(B_{m, b})$ of cliques with index $\le \beta$ and **never** uses $b_\beta$ (as $a_\beta \neq b_\beta$). Since $\gamma > \beta$, $V(K_5^\gamma)$ meets $B_{m, b}$ only at $V(K_4^\gamma)$ (if $\gamma \le m + 1$) or $\{b_{m+1}\} \cup (V(K_5^{m+2}) \setminus \{b_{m+1}\})$ (if $\gamma = m + 2$). In every case $V(Q_{\alpha, \beta}) \cap V(K_5^\gamma) = \emptyset$. By Fact 1, since $Q_{\alpha, \beta}$ intersects $X_{c_\alpha}$ and $X_{c_\beta}$, it must intersect $X_{c_\gamma} = V(K_5^\gamma)$, a contradiction.
- If $c_\alpha$ lies strictly between $c_\beta$ and $c_\gamma$: symmetrically, the connected path $Q_{\beta, \gamma}$ in $B_{m, b}$ from $b_\beta \in V(K_4^\beta)$ to $a_\gamma$ (if $\gamma \le m + 1$) or $b_{m+1}$ (if $\gamma = m + 2$) never uses $a_\beta$ (nor $s$), so $V(Q_{\beta, \gamma}) \cap V(K_5^\alpha) = \emptyset$, contradicting Fact 1 at $X_{c_\alpha} = V(K_5^\alpha)$.

(2) Since $s \in X_{c_1}$, $s \notin X_{c_0} = V(K_5^0)$, and $s \notin X_{c_{m+2}} = V(K_5^{m+2})$, running intersection of $s$ immediately forbids $s \in X_t$ for any $t \le c_0$ or $t \ge c_{m+2}$. $\square$

**Lemma 3 (Exact One-Clique-Per-Bag Bijection).** *No bag $X_t$ ($1 \le t \le \ell'$) of $\mathcal{P}$ contains two distinct cliques from $\mathcal{K}$. Consequently, $\ell' = \ell$, and every bag $X_t$ ($1 \le t \le \ell$) contains **exactly one** clique from $\mathcal{K}$.*

*Proof.* Suppose for contradiction that $V(K) \cup V(K') \subseteq X_t$ for two distinct cliques $K, K' \in \mathcal{K}$. Neither $K$ nor $K'$ can have size $5$ (otherwise $|V(K) \cup V(K')| \ge 6 > 5$, impossible). Hence both $K, K'$ belong to $\{C_3^{i, q}, C_4^{i, q}\}$, which implies $s \in V(K) \cap V(K') \subseteq X_t$.

By Lemma 2(2), $s \in X_t$ implies $c_0 < t < c_{m+2}$. Since the backbone $B_{m, b}$ is connected, intersects $X_{c_0}$ (at $K_5^0$) and $X_{c_{m+2}}$ (at $K_5^{m+2}$), and is completely disjoint from $\{s\} \cup \bigcup_{i=1}^{3m} V(H_i^{\circ})$, Fact 1 implies there exists at least one backbone vertex $v_{\mathrm{back}} \in X_t \cap V(B_{m, b})$.

Now write $K^\circ := V(K) \setminus \{s\}$ and $(K')^\circ := V(K') \setminus \{s\}$, both subsets of $\bigcup_{i=1}^{3m} V(H_i^{\circ})$ and hence disjoint from $\{s, v_{\mathrm{back}}\}$. By construction of the chains $H_i^{\circ}$:
- two distinct $K_2^{i, q}$ cliques are vertex-disjoint, so $|K^\circ \cup (K')^\circ| = 2 + 2 = 4$;
- a $K_2^{i, q}$ clique and a $K_3^{i', q'}$ clique share at most one vertex, so $|K^\circ \cup (K')^\circ| \ge 2 + 3 - 1 = 4$;
- two distinct $K_3^{i, q}$ cliques are vertex-disjoint, so $|K^\circ \cup (K')^\circ| = 3 + 3 = 6$.

In every case $|K^\circ \cup (K')^\circ| \ge 4$, yielding
$$|X_t| \;\ge\; |\{s, v_{\mathrm{back}}\}| + |K^\circ \cup (K')^\circ| \;\ge\; 2 + 4 \;=\; 6 \;>\; 5,$$
contradicting $\mathrm{width}(\mathcal{P}) \le 4$.

By Fact 2, each of the $|\mathcal{K}| = \ell$ cliques in $\mathcal{K}$ is contained in at least one bag of $\mathcal{P}$; since no bag contains two distinct cliques from $\mathcal{K}$, we must have $\ell' \ge \ell$ (hence $\ell' = \ell$) and every bag $X_t$ contains a unique clique $K \in \mathcal{K}$. $\square$

**Lemma 4 (Soundness).** *If $G^*(S, b)$ admits a path decomposition $\mathcal{P}$ of width at most $4$ and length at most $\ell$, then $(S, b)$ is a $\mathrm{YES}$-instance of `3-Partition`.*

*Proof.* By Lemmas 2 and 3, $\mathrm{len}(\mathcal{P}) = \ell$, $1 \le c_0 < c_1 < \dots < c_{m+1} < c_{m+2} \le \ell$, and every bag $X_t$ contains a unique clique from $\mathcal{K}$.

1. *Every item chain $H_i^{\circ}$ lies inside a single open interval $(c_j, c_{j+1})$:* For each $i \in \{1, \dots, 3m\}$, $H_i^{\circ}$ is connected and disjoint from every $X_{c_j} = V(K_5^j)$ ($0 \le j \le m + 2$). By Fact 1, the interval $[\alpha(H_i^{\circ}), \beta(H_i^{\circ})]$ cannot contain any $c_j$. Furthermore, every clique $C_3^{i, q}, C_4^{i, q}$ of $H_i$ contains $s$, so by Lemma 2(2) all cliques of $H_i$ lie strictly inside $(c_0, c_{m+2})$. Hence there is a unique index $j(i) \in \{0, 1, \dots, m + 1\}$ such that all cliques of $H_i$ appear in bags $X_t$ with $c_{j(i)} < t < c_{j(i)+1}$.
2. *Every path edge $e = \{u, v\} \in E(P_b^j)$ ($1 \le j \le m$) is covered strictly inside $(c_j, c_{j+1})$ by a unique clique $C_3^{i, q}$:* Let $X_t$ be a bag containing $\{u, v\}$, and let $K \in \mathcal{K}$ be the unique clique contained in $X_t$ (Lemma 3).
   - No single clique $K_5^r$ ($0 \le r \le m + 2$) contains both endpoints of $e$, so $K$ cannot be a $K_5^r$ (else $|X_t| \ge 5 + 1 = 6$).
   - Every $C_4^{i, q}$ has size $4$ and is disjoint from $V(P_b^j)$, so $K$ cannot be a $C_4^{i, q}$ (else $|X_t| \ge 4 + 2 = 6$).
   - Therefore $K = C_3^{i, q}$ for some $i, q$, and since $C_3^{i, q}$ has size $3$ and is disjoint from $V(P_b^j)$, we have $X_t = C_3^{i, q} \cup \{u, v\}$.
   In particular, each bag $X_t$ contains at most two vertices of $\bigcup_{r=1}^m V(P_b^r)$ and thus covers **at most one** edge of $\bigcup_{r=1}^m E(P_b^r)$. Because $\sum_{r=1}^m |E(P_b^r)| = m b$ equals the total number of size-$3$ cliques $\{C_3^{i, q}\}$, **each clique $C_3^{i, q}$ shares its bag with a unique edge of $\bigcup_{r=1}^m E(P_b^r)$**.
   Moreover, for $e = \{u, v\} \in E(P_b^j)$, the connected subgraph $P_b^j - \{b_j\}$ contains $a_{j+1} \in X_{c_{j+1}}$, is disjoint from $X_{c_j} = V(K_5^j)$, and contains at least one endpoint of $e$; by Fact 1, $t < c_j$ is impossible. Symmetrically, $P_b^j - \{a_{j+1}\}$ contains $b_j \in X_{c_j}$, is disjoint from $X_{c_{j+1}} = V(K_5^{j+1})$, and contains at least one endpoint of $e$; by Fact 1, $t > c_{j+1}$ is impossible. Thus $c_j < t < c_{j+1}$.
3. *Extracting the `3-Partition`:* By Step 2, no clique $C_3^{i, q}$ can appear in $(c_0, c_1)$ or $(c_{m+1}, c_{m+2})$, so $j(i) \in \{1, \dots, m\}$ for every $i \in \{1, \dots, 3m\}$. Defining $S_j := \{i \in \{1, \dots, 3m\} : j(i) = j\}$ partitions $\{1, \dots, 3m\}$ into $m$ parts, and the bijection of Step 2 inside each open interval $(c_j, c_{j+1})$ gives
   $$\sum_{i \in S_j} w_i \;=\; \bigl|\{C_3^{i, q} : i \in S_j,\, 1 \le q \le w_i\}\bigr| \;=\; |E(P_b^j)| \;=\; b \qquad (j = 1, \dots, m).$$

Hence $(S, b)$ is a $\mathrm{YES}$-instance of `3-Partition`. $\square$

---

*Proof of Theorem 1.* Combine $\mathsf{NP}$-membership (§2), Observation 1 (connectedness and polynomial size in unary $b$), Lemma 1 (Completeness), and Lemma 4 (Soundness). $\blacksquare$
