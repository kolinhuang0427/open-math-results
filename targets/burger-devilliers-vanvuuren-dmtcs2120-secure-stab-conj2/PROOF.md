# Disproof of Conjecture 2 in Burger, de Villiers, and van Vuuren (2015)

## Theorem

Let $G = K_{1,3,3,3,3}$ be the complete $5$-partite graph of order $n = 13$ with one singleton part and four parts of size $3$, so $|E(G)| = 66$ and $\delta(G) = 10$. Then:

1. $\gamma_s(G) = 3$.
2. $C_{11}(G) = 0$, that is, $\gamma_s(G - F) = 3$ for every edge subset $F \subseteq E(G)$ with $|F| = 11$.
3. $C_{12}(G) \ge 1$, so $G$ is $11$-stable, i.e., $G \in \mathcal{S}_{13}^{11}$.
4. Since $13 \equiv 1 \pmod 3$, $\Lambda_{13} = \{K_{1,12}\}$ while $G \not\cong K_{1,12}$, so $G \in \mathcal{S}_{13}^{11} \setminus \Lambda_{13}$.

This disproves **Conjecture 2** of Anton Pierre Burger, Alewyn Petrus de Villiers, and Jan Harm van Vuuren, *"Edge stability in secure graph domination"*, *Discrete Mathematics and Theoretical Computer Science* **17**:1, 2015, pp. 103–122 (Section 4.2, eq. (2), p. 114; restated in Section 6, item 2, p. 116):

> **Conjecture 2.** $\mathcal{S}_n^{n-2} = \Lambda_n$ for all $n \ge 3$,

where
$$\Lambda_n = \begin{cases}
\{K_{1,7}, K_8 - e, K_{4,4}\} & \text{if } n = 8, \\
\{K_{1,8}, K_9 - e, K_{3,3,3}\} & \text{if } n = 9, \\
\{K_{1,n-1}\} & \text{if } n \equiv 1 \pmod 3, \\
\{K_{1,n-1}, K_n - e\} & \text{otherwise.}
\end{cases}$$

---

## Proof Overview and Verification Model

The proof is hybrid and strictly exact (zero floating-point arithmetic, zero heuristic approximations, and zero external solver or proof-log dependencies):

- **Human-proved core:** Parts 1 and 3, Lemmas 1–5 (structural domination criteria, degree-balance reductions, and forbidden local configurations), and the edge-deletion regimes
  $$d_0 \in \{0, 1, 5, 6, 7, 8, 9, 10, 11\} \quad \text{and} \quad d_0 = 2 \text{ with profile } (2, 0, 0, 0)$$
  (plus $d_0 = 4$ with all four parts dirty) are proved completely by hand below.
- **Exhaustive pure-integer enumeration:** The residual canonical degree-sequence cases in $d_0 = 4$, $d_0 = 3$, and $d_0 = 2$ with profile $(1, 1, 0, 0)$ (45 canonical profiles in total, including a redundant cross-check of all four $d_0 = 4$ all-dirty profiles) are enumerated exhaustively by the standalone exact-integer script [verify.py](verify.py) (standard-library imports `ast`, `signal`, and `sys` only). Every surviving graph is certified by finding an explicit $3$-element subset and checking the textbook definition of a secure dominating set directly on all $13$ vertices; every symmetry-breaking rule and pruning step is justified explicitly below.

---

## 1. Setup, Notation, and Claims 1, 3, and 4

Label the vertex set of $G = K_{1,3,3,3,3}$ as $V = \{0\} \sqcup P_1 \sqcup P_2 \sqcup P_3 \sqcup P_4$ with
$$P_1 = \{1, 2, 3\}, \quad P_2 = \{4, 5, 6\}, \quad P_3 = \{7, 8, 9\}, \quad P_4 = \{10, 11, 12\}.$$
Two distinct vertices are adjacent in $G$ if and only if they belong to different parts. For $v \in V \setminus \{0\}$, write $P(v)$ for the unique part $P_i$ containing $v$. Here $\deg_G(0) = 12$ and $\deg_G(v) = 10$ for $v \in V \setminus \{0\}$, giving $|E(G)| = (12 + 12 \cdot 10)/2 = 66$ and $\delta(G) = 10$.

Recall that in a simple graph $H = (V, E_H)$, a dominating set $S \subseteq V$ is a *secure dominating set* (SDS) if for every $u \in V \setminus S$ there exists $v \in N_H(u) \cap S$ (said to *defend* $u$) such that $(S \setminus \{v\}) \cup \{u\}$ is a dominating set of $H$; equivalently, $u$ is adjacent in $H$ to every vertex of
$$\mathrm{epn}_H(v, S) \setminus \{u\}, \qquad \text{where } \mathrm{epn}_H(v, S) := \{w \in V \setminus S : N_H(w) \cap S = \{v\}\}$$
is the set of external private neighbors of $v$ with respect to $S$. (When $S$ is clear from context, we write $\mathrm{epn}_H(v)$.) A graph $G$ has $p$-stability cost $C_p(G) = \max_{|F|=p} \gamma_s(G - F) - \gamma_s(G)$, and is $p$-stable if $C_p(G) = 0$ and $C_{p+1}(G) > 0$. By edge-deletion monotonicity ($\gamma_s(G - e) \in \{\gamma_s(G), \gamma_s(G) + 1\}$, Proposition 1 of the paper), Claim 2 follows once $\gamma_s(G - F) \le 3$ for every $F \subseteq E(G)$ with $|F| = 11$.

**Proof of Claim 1 ($\gamma_s(G) = 3$).**
For $S = \{1, 4, 7\}$, every $u \in V \setminus S$ lies in $\{0\} \cup P_4$ (adjacent to all three vertices of $S$) or in $(P_1 \setminus \{1\}) \cup (P_2 \setminus \{4\}) \cup (P_3 \setminus \{7\})$ (adjacent to two vertices of $S$). Thus $S$ dominates $V$ and $\mathrm{epn}_G(v) = \emptyset$ for all $v \in S$, so $S$ is a $3$-SDS and $\gamma_s(G) \le 3$. Conversely, let $X = \{u, v\} \subseteq V$ be any pair:
- If $X \subseteq P_i$ for some $i$, the third vertex of $P_i$ is undominated.
- If $u \in P_i$ and $v \in P_j$ with $i \neq j$, then $P_i \setminus \{u\}$ is a non-adjacent pair contained in $\mathrm{epn}_G(v)$, so $v$ cannot defend a vertex $w \in P_i \setminus \{u\}$ and $u \notin N_G(w)$.
- If $X = \{0, u\}$ with $u \in P_i$, then $P_i \setminus \{u\} \subseteq \mathrm{epn}_G(0)$ is non-adjacent, so neither $0$ nor $u$ can defend a vertex of $P_i \setminus \{u\}$.

Hence no $2$-subset of $V$ is a secure dominating set, so $\gamma_s(G) = 3$. $\square$

**Proof of Claims 3 and 4.**
Let $F_0 = \{0v : v \in V \setminus \{0\}\}$ ($|F_0| = 12$). Then $G - F_0 \cong K_1 \sqcup K_{3,3,3,3}$, where $0$ is isolated. Every SDS of $G - F_0$ must contain $0$, together with an SDS of $K_{3,3,3,3}$; by the same two-vertex check as above (the first two bullets), $\gamma_s(K_{3,3,3,3}) \ge 3$ (indeed equal to $3$ via $\{1, 4, 7\}$). Thus $\gamma_s(G - F_0) = 4 > 3$, giving $C_{12}(G) \ge 1$. Combined with Claim 2 ($C_{11}(G) = 0$), $G \in \mathcal{S}_{13}^{11}$. Since $13 = 4 \cdot 3 + 1 \equiv 1 \pmod 3$, eq. (2) gives $\Lambda_{13} = \{K_{1,12}\}$, which has $12$ edges (and leaves of degree $1$), whereas $G$ has $66$ edges (and $\delta(G) = 10$). Hence $G \in \mathcal{S}_{13}^{11} \setminus \Lambda_{13}$. $\square$

**Notation for Claim 2.**
Fix $F \subseteq E(G)$ with $|F| = 11$, and set $H := G - F$. Define
$$M_0 := \{v \in V \setminus \{0\} : 0v \in F\}, \quad d_0 := |M_0| \in \{0, 1, \dots, 11\},$$
$$F' := F \setminus \{0v : v \in M_0\}, \quad k' := |F'| = 11 - d_0, \quad Z := V \setminus (\{0\} \cup M_0).$$
Note that $|Z| = 12 - d_0 = k' + 1$, and $F' \subseteq E(G[V \setminus \{0\}]) = E(K_{3,3,3,3})$ (a graph of $54$ edges with parts $P_1, P_2, P_3, P_4$). For $v \in V \setminus \{0\}$, write $d'(v) := \deg_{F'}(v)$, so $\sum_{v \in V \setminus \{0\}} d'(v) = 2k'$, and for $A \subseteq V \setminus \{0\}$, write $d_A(v) := |N_{F'}(v) \cap A|$. Call $v \in V \setminus \{0\}$ **clean** if $d'(v) = 0$, and call a part $P_i$ **dirty** if every vertex of $P_i$ has $d'(v) \ge 1$. Let $\mathrm{dirty} \in \{0, 1, 2, 3, 4\}$ denote the number of dirty parts. The *profile* of $M_0$ is the multiset $(|M_0 \cap P_1|, |M_0 \cap P_2|, |M_0 \cap P_3|, |M_0 \cap P_4|)$ written in non-increasing order.

Note that whenever a $3$-element subset $S \subseteq V$ is shown to be an SDS of $H$, we obtain $\gamma_s(H) \le 3$ and hence $\gamma_s(H) = 3$.

---

## 2. Core Elementary Lemmas

### Lemma 1 (Type I: $S = \{0, u, v\}$)
Let $u, v \in V \setminus \{0\}$ be distinct vertices, and set
$$U_{u,v} := V \setminus \bigl(\{0, u, v\} \cup M_0 \cup N_H(u) \cup N_H(v)\bigr).$$
Suppose that:
1. every $w \in M_0 \setminus \{u, v\}$ is adjacent in $H$ to both $u$ and $v$, and
2. $U_{u,v}$ is a clique in $H$ (in particular, this holds whenever $|U_{u,v}| \le 1$).

Then $S = \{0, u, v\}$ is a $3$-SDS of $H$.

*Proof.* Every vertex of $M_0 \setminus \{u, v\}$ is adjacent in $H$ to both $u$ and $v$ by (1), and every vertex of $Z \setminus \{u, v\}$ is adjacent in $H$ to $0$. Hence $S$ dominates $V$, $\mathrm{epn}_H(u) = \mathrm{epn}_H(v) = \emptyset$, and $\mathrm{epn}_H(0) = U_{u,v}$. Every $w \in U_{u,v}$ is adjacent to $0$ and to all of $U_{u,v} \setminus \{w\}$ by (2), so $0$ defends $w$. Every $w \in V \setminus (S \cup U_{u,v})$ has an $H$-neighbor in $\{u, v\}$, which has empty $\mathrm{epn}_H$ and therefore defends $w$. $\square$

### Corollary 1a (Degree-$1$ vertices in $Q$)
Define $Q := \{w \in Z : w \in N_H(m) \text{ for all } m \in M_0\}$. Every pair of distinct vertices $u, v \in Q$ satisfies condition (1) of Lemma 1. Consequently, if no Type I triple $\{0, u, v\}$ with $u, v \in Q$ is a $3$-SDS of $H$, then:
1. *(No low-degree-sum $F'$-edge in $Q$.)* Every edge $uv \in F'$ with $u, v \in Q$ satisfies $d'(u) + d'(v) \ge 4$.
2. *(Distinct-part $D_1$-pair.)* If $u \in Q \cap P_i$ and $v \in Q \cap P_j$ ($i \neq j$) have $d'(u) = d'(v) = 1$ with unique $F'$-neighbors $x, y$ respectively, then $x \in P_j \setminus \{v\}$, $y \in P_i \setminus \{u\}$, $xy \in F'$, and hence $d'(x), d'(y) \ge 2$.
3. *(Same-part $D_1$-pair.)* If $u, v \in Q \cap P_i$ are distinct with $P_i = \{u, v, z\}$ and $d'(u) = d'(v) = 1$ with unique $F'$-neighbors $x, y$ respectively, then $x = y$, $xz \in F'$, and hence $d'(x) \ge 3$.

*Proof.*
(1) Suppose $uv \in F'$ with $u, v \in Q$, $d'(u) = 1$, and $d'(v) \le 2$. Then $N_{F'}(u) = \{v\}$, so every vertex of $Z \setminus \{u, v\}$ outside $N_H(u)$ lies in $P(u) \setminus \{u\}$. Since $v \notin P(u)$ and $|N_{F'}(v) \setminus \{u\}| \le 1$, at most one vertex of $P(u) \setminus \{u\}$ misses $v$ in $H$, giving $|U_{u,v}| \le 1$, contradicting Lemma 1.

(2) Here $U_{u,v} = \bigl(((P_i \setminus \{u\}) \cup \{x\}) \cap ((P_j \setminus \{v\}) \cup \{y\})\bigr) \setminus (M_0 \cup \{u, v\}) \subseteq \{x, y\}$. Failing Lemma 1 requires $|U_{u,v}| = 2$ and $xy \notin E(H)$. Since $x \notin P_i$ and $y \notin P_j$, membership in the intersection forces $x \in P_j \setminus \{v\}$ and $y \in P_i \setminus \{u\}$. Because $P_i \neq P_j$, $xy \notin E(H)$ forces $xy \in F'$. Since $ux, vy, xy$ are distinct edges of $F'$, $d'(x) \ge 2$ and $d'(y) \ge 2$.

(3) Here $U_{u,v} = (\{z, x\} \cap \{z, y\}) \setminus (M_0 \cup \{u, v\})$. Failing Lemma 1 requires $|U_{u,v}| = 2$, forcing $x = y$, $z, x \in Z$, and $xz \notin E(H)$. Since $x \notin P_i$, $xz \in F'$, so $ux, vx, xz$ are three distinct edges of $F'$ and $d'(x) \ge 3$. $\square$

### Lemma 2 (Type II: three distinct parts)
Let $S = \{x, y, z\}$ with $x \in P_i$, $y \in P_j$, $z \in P_k$ for distinct $i, j, k \in \{1, 2, 3, 4\}$, and let $P_\ell$ be the fourth part. Call a vertex $w \in V \setminus (\{0\} \cup S)$ **dead** (for $S$) if $\deg_{G-F'}(w, S) = 0$, and **bad** if $\deg_{G-F'}(w, S) = 1$. Explicitly:
- for $w \in P_i \setminus \{x\}$: dead iff $wy, wz \in F'$; bad iff $|N_{F'}(w) \cap \{y, z\}| = 1$ (and symmetrically for $P_j \setminus \{y\}$ and $P_k \setminus \{z\}$);
- for $w \in P_\ell$: dead iff $wx, wy, wz \in F'$; bad iff $|N_{F'}(w) \cap S| = 2$.

Then $S$ is a $3$-SDS of $H$ in each of the following cases:
- **(a) (`2-dom`.)** $S \not\subseteq M_0$, and $S$ has $0$ dead vertices and $0$ bad vertices.
- **(b) (`1-epn`.)** $|S \setminus M_0| \ge 2$, and $S$ has $0$ dead vertices and at most $1$ bad vertex.
- **(Clean-pair corollary.)** If $y \in P_j$ and $z \in P_k$ are clean, $x \in P_i \setminus M_0$, and $N_{F'}(x) \subseteq P_\ell$, then $\{x, y, z\}$ satisfies (a) and is a $3$-SDS of $H$.

*Proof.*
(a) Pick $s \in S \setminus M_0$, so $0s \in E(H)$. Every $w \in V \setminus (\{0\} \cup S)$ has at least two $H$-neighbors in $S$, so $S$ dominates $V$, $\mathrm{epn}_H(s) \subseteq \{0\}$, and $\mathrm{epn}_H(t) = \emptyset$ for both $t \in S \setminus \{s\}$. Thus $s$ defends $0$, and every $w \in V \setminus (\{0\} \cup S)$ has a neighbor in $S \setminus \{s\}$, which defends it.

(b) Since $|S \setminus M_0| \ge 2$, vertex $0$ has at least two $H$-neighbors in $S$ (so $0 \notin \mathrm{epn}_H(s)$ for all $s \in S$). Having $0$ dead vertices implies $S$ dominates $V$. Having at most one bad vertex implies that at most one vertex $s^* \in S$ has $\mathrm{epn}_H(s^*) \neq \emptyset$, and if so then $\mathrm{epn}_H(s^*) = \{b\}$ for the unique bad vertex $b$. Pick any $s_0 \in (S \setminus M_0) \setminus \{s^*\}$ (possible since $|S \setminus M_0| \ge 2$): then $0s_0 \in E(H)$ and $\mathrm{epn}_H(s_0) = \emptyset$, so $s_0$ defends $0$. If $b$ exists, $s^*$ defends $b$ (as $\mathrm{epn}_H(s^*) \setminus \{b\} = \emptyset$). Every remaining $w \in V \setminus (\{0\} \cup S \cup \{b\})$ has at least two $H$-neighbors in $S$, hence at least one in $S \setminus \{s^*\}$, which defends it.

The clean-pair corollary is immediate from (a): $x \notin M_0$, $y$ and $z$ are clean (so $P_j \setminus \{y\}$ and $P_k \setminus \{z\}$ hit both remaining members of $S$ since $N_{F'}(x) \subseteq P_\ell$, and $P_i \setminus \{x\}$ hits $y, z$), and every $w \in P_\ell$ hits $y$ and $z$. $\square$

### Lemma 3 (Two clean vertices outside $M_0$)
If two distinct parts $P_i, P_j$ contain clean vertices $c_i \in P_i \setminus M_0$ and $c_j \in P_j \setminus M_0$, then $\gamma_s(H) = 3$.

*Proof.* For each of the $6$ vertices $z \in V \setminus (\{0\} \cup P_i \cup P_j)$, consider $S_z = \{c_i, c_j, z\}$. We have $|S_z \setminus M_0| \ge 2$. Because $c_i$ and $c_j$ are clean, $S_z$ has $0$ dead vertices, and its bad vertices are precisely the vertices of $N_{F'}(z) \cap (P_i \cup P_j)$ (each vertex of $P(z) \setminus \{z\}$ and of the fourth part hits both $c_i$ and $c_j$). If Lemma 2(b) fails for every $z$, then $d_{P_i \cup P_j}(z) \ge 2$ for all $6$ vertices $z \notin \{0\} \cup P_i \cup P_j$. Since these $6$ edge sets $F' \cap (\{z\} \times (P_i \cup P_j))$ are pairwise disjoint, $|F'| \ge 6 \cdot 2 = 12 > 11 \ge k'$, a contradiction. $\square$

### Lemma 4 (Eliminating $\mathrm{dirty} \in \{0, 1, 2\}$ with a clean vertex outside $M_0$ for $d_0 \in \{2, 3, 4\}$)
Suppose $d_0 \in \{2, 3, 4\}$ (so $k' = 11 - d_0 \in \{9, 8, 7\}$) and $\gamma_s(H) > 3$. Then:
1. If $\mathrm{dirty} = 0$ with clean vertices $c_r \in P_r$ ($r = 1, 2, 3, 4$), then $d_0 = 4$ and $M_0 = \{c_1, c_2, c_3, c_4\}$. (In particular, $\mathrm{dirty} = 0$ is impossible for $d_0 \in \{2, 3\}$.)
2. If $\mathrm{dirty} = 1$ with clean vertices $c_r \in P_r$ ($r = 1, 2, 3$) and $P_4$ dirty, then $\{c_1, c_2, c_3\} \subseteq M_0$. (In particular, $\mathrm{dirty} = 1$ is impossible for $d_0 = 2$.)
3. If $\mathrm{dirty} = 2$ with clean vertices $c_1 \in P_1, c_2 \in P_2$ and $P_3, P_4$ dirty, then $\{c_1, c_2\} \subseteq M_0$, and no vertex of $(P_1 \cup P_2) \setminus M_0$ is clean.

*Proof.* Write $e_{rs} := |F' \cap (P_r \times P_s)|$ for $r \neq s$. Note that whenever $c_r \in P_r, c_s \in P_s$ are clean and $z \in P_t$ ($r, s, t$ distinct) with $|\{c_r, c_s, z\} \setminus M_0| \ge 2$, failing Lemma 2(b) on $\{c_r, c_s, z\}$ forces $d_{P_r}(z) + d_{P_s}(z) \ge 2$ (as in Lemma 3).

(1) If not $\{c_1, c_2, c_3, c_4\} \subseteq M_0$, then without loss of generality $c_4 \notin M_0$. By Lemma 3, $c_1, c_2, c_3 \in M_0$ (already impossible for $d_0 = 2$). For $d_0 \in \{3, 4\}$, set $Y := (P_1 \cup P_2 \cup P_3) \setminus (M_0 \cup \{c_1, c_2, c_3\})$. Since $|M_0 \setminus \{c_1, c_2, c_3\}| = d_0 - 3$, we have $|Y| \ge 6 - (d_0 - 3) = 9 - d_0$. Each $z \in Y \cap P_i$ ($\{j, k\} = \{1, 2, 3\} \setminus \{i\}$) fails Lemma 2(b) on both $\{c_4, c_j, z\}$ and $\{c_4, c_k, z\}$, giving $d_{P_4}(z) + d_{P_j}(z) \ge 2$ and $d_{P_4}(z) + d_{P_k}(z) \ge 2$, hence $2 d_{P_4}(z) + d_{P_1 \cup P_2 \cup P_3}(z) \ge 4$. Summing over $z \in Y$ and letting $a = e_{14} + e_{24} + e_{34}$ and $b = e_{12} + e_{13} + e_{23}$ ($a + b = k'$), each edge of $a$ contributes at most $2$ and each edge of $b$ contributes at most $2$, yielding
$$4(9 - d_0) \le 4|Y| \le 2a + 2b = 2(11 - d_0) \implies d_0 \ge 7,$$
a contradiction.

(2) If $\{c_1, c_2, c_3\} \not\subseteq M_0$, Lemma 3 implies that without loss of generality $c_1, c_2 \in M_0$ and $c_3 \notin M_0$. Set $p_1 := |P_1 \setminus (M_0 \cup \{c_1\})|$, $p_2 := |P_2 \setminus (M_0 \cup \{c_2\})|$, and $p_4 := |P_4 \setminus M_0|$. Since $|M_0 \setminus \{c_1, c_2\}| = d_0 - 2$, we have $p_1 + p_2 + p_4 \ge (2 + 2 + 3) - (d_0 - 2) = 9 - d_0$. Each $z \in P_4 \setminus M_0$ fails Lemma 2(b) on $\{c_3, c_1, z\}$, giving $d'(z) \ge d_{P_3}(z) + d_{P_1}(z) \ge 2$; since $P_4$ is dirty and independent, $e_{P_4} := e_{14} + e_{24} + e_{34} \ge 2 p_4 + (3 - p_4) = 3 + p_4$. Each $z \in P_1 \setminus (M_0 \cup \{c_1\})$ (resp. $P_2 \setminus (M_0 \cup \{c_2\})$) fails Lemma 2(b) on $\{c_3, c_2, z\}$ (resp. $\{c_3, c_1, z\}$), giving $d_{P_2}(z) + d_{P_3}(z) \ge 2$ (resp. $d_{P_1}(z) + d_{P_3}(z) \ge 2$). Summing yields
$$2 e_{12} + e_{13} + e_{23} \ge 2(p_1 + p_2) \ge 18 - 2 d_0 - 2 p_4.$$
On the other hand, $e_{12} + e_{13} + e_{23} = k' - e_{P_4} \le (11 - d_0) - (3 + p_4) = 8 - d_0 - p_4$, so doubling gives
$$2 e_{12} + e_{13} + e_{23} \le 2(e_{12} + e_{13} + e_{23}) \le 16 - 2 d_0 - 2 p_4 < 18 - 2 d_0 - 2 p_4,$$
a contradiction.

(3) If $\{c_1, c_2\} \not\subseteq M_0$, Lemma 3 implies that without loss of generality $c_1 \in M_0$ and $c_2 \notin M_0$. Set $p_{34} := |(P_3 \cup P_4) \setminus M_0|$ and $m_{34} := |(P_3 \cup P_4) \cap M_0| = 6 - p_{34}$. Since $c_1 \in M_0 \cap P_1$, we have $m_{34} \le d_0 - 1$, so $p_{34} \ge 7 - d_0$. Every $z \in (P_3 \cup P_4) \setminus M_0$ fails Lemma 2(b) on $\{c_2, c_1, z\}$, giving $d_{P_1}(z) + d_{P_2}(z) \ge 2$. Let $e_A := |F' \cap ((P_1 \cup P_2) \times ((P_3 \cup P_4) \setminus M_0))| \ge 2 p_{34}$. The remaining $k' - e_A \le 11 - d_0 - 2 p_{34}$ edges of $F'$ include all edges incident to $(P_3 \cup P_4) \cap M_0$. Because $P_3$ and $P_4$ are dirty,
$$6 - p_{34} = m_{34} \le \sum_{v \in (P_3 \cup P_4) \cap M_0} d'(v) \le 2(k' - e_A) \le 22 - 2 d_0 - 4 p_{34},$$
whence $3 p_{34} \le 16 - 2 d_0$. Substituting $p_{34} \ge 7 - d_0$ gives $21 - 3 d_0 \le 16 - 2 d_0$, i.e., $d_0 \ge 5$, a contradiction. Finally, if some vertex $c_1' \in P_1 \setminus M_0$ (symmetrically $P_2 \setminus M_0$) were clean, replacing $c_1$ by $c_1'$ would violate $\{c_1', c_2\} \subseteq M_0$. $\square$

### Lemma 5 (Forbidden local configurations for Lemma 2(b))
Suppose $\gamma_s(H) > 3$. Then none of the following can occur in $F'$:
- **(a) Low-degree-sum edge kill:** a clean vertex $c \in P_i$ and an edge $xy \in F'$ with $x \in P_j$, $y \in P_k$ ($i, j, k$ distinct), $d'(x) + d'(y) \le 3$, and $|\{c, x, y\} \setminus M_0| \ge 2$.
- **(b) Leaf-pair kill:** a clean vertex $c \in P_i$, a vertex $v \in P_j$ with $d'(v) = 1$ whose unique $F'$-neighbor $u$ lies in $P_\ell$, and a vertex $y \in P_k$ with $d'(y) = 1$, where $\{i, j, k, \ell\} = \{1, 2, 3, 4\}$ and $|\{c, v, y\} \setminus M_0| \ge 2$.
- **(c) Isolated-$P_2$ kill:** an edge $uv \in F'$ with $u \in P_i, v \in P_j$ ($i \neq j$) and $d'(u) = d'(v) = 1$, together with a vertex $w \in P_k$ ($k \notin \{i, j\}$) satisfying $d'(w) \le 1$ and $|\{u, v, w\} \setminus M_0| \ge 2$.
- **(d) Degree-$1$ triple kill:** vertices $x \in P_i, y \in P_j, z \in P_k$ ($i, j, k$ distinct) with $d'(x) = d'(y) = d'(z) = 1$ and $|\{x, y, z\} \setminus M_0| \ge 2$ such that $S = \{x, y, z\}$ has $0$ dead vertices (across all four parts $P_i \setminus \{x\}, P_j \setminus \{y\}, P_k \setminus \{z\}, P_\ell$) and at most $1$ bad vertex. (Note this depends solely on the three edges of $F'$ incident to $x, y, z$.)

*Proof.* In every case, apply Lemma 2(b):
(a) Without loss of generality $d'(x) = 1$ ($N_{F'}(x) = \{y\}$) and $d'(y) \le 2$ ($|N_{F'}(y) \setminus \{x\}| \le 1$). For $S = \{c, x, y\}$, at most one edge of $F'$ leaves $S$, namely from $y$ to a single vertex $w$. Because $c$ and $x$ send no $F'$-edges outside $S$, every vertex of $P_j \setminus \{x\}, P_k \setminus \{y\}, P_\ell$ hits $c$, and every vertex of $P_i \setminus \{c\}$ hits $x$; thus $0$ dead vertices and at most $1$ bad vertex (namely $w$).

(b) Let $S = \{c, v, y\}$, and let $w$ be the unique $F'$-neighbor of $y$ (note $u \neq c$ since $c$ is clean, and $u \in P_\ell$ is the fourth part). Because $c$ is clean, every vertex of $P_j \setminus \{v\}, P_k \setminus \{y\}, P_\ell$ hits $c$; because $u \notin P_i$, every vertex of $P_i \setminus \{c\}$ hits $v$. Thus $0$ dead vertices. A vertex is bad only if it is $w \in (P_i \setminus \{c\}) \cup (P_j \setminus \{v\})$, or if $w = u \in P_\ell$; these sets are disjoint, so at most $1$ vertex is bad.

(c) Let $S = \{u, v, w\}$. Here $u$ and $v$ send no $F'$-edges outside $S$, so every vertex of $P_k \setminus \{w\}$ and of the fourth part hits both $u$ and $v$; every vertex of $P_i \setminus \{u\}$ hits $v$; every vertex of $P_j \setminus \{v\}$ hits $u$. Since $d'(w) \le 1$, at most one vertex of $(P_i \setminus \{u\}) \cup (P_j \setminus \{v\})$ is adjacent in $F'$ to $w$, giving $0$ dead vertices and at most $1$ bad vertex.

(d) Immediate from Lemma 2(b), since the adjacency of every $w \in V \setminus (\{0\} \cup S)$ to $S$ is completely determined by the edges incident to $x, y, z$. $\square$

---

## 3. Pure-Human Cases: $d_0 \in \{0, 1, 5, 6, 7, 8, 9, 10, 11\}$ and $d_0 = 2$ Profile $(2, 0, 0, 0)$

Assume for contradiction that $\gamma_s(H) > 3$ in each case below.

### Case $d_0 = 0$ ($k' = 11$, $M_0 = \emptyset$)
Since $\sum_{v \in V \setminus \{0\}} d'(v) = 22 < 24$, choose $u \in V \setminus \{0\}$ (say $u \in P_1$) with $d'(u) \le 1$. Condition (1) of Lemma 1 holds vacuously for every $\{0, u, v\}$.
- If $d'(u) = 0$: each of the $9$ vertices $v \in P_2 \cup P_3 \cup P_4$ has $U_{u,v} = (P_1 \setminus \{u\}) \cap N_{F'}(v)$ (size $\le 2$). Failing Lemma 1 forces both $F'$-edges from $v$ to $P_1 \setminus \{u\}$, giving $|F'| \ge 18 > 11$.
- If $d'(u) = 1$, say $uc \in F'$ with $c \in P_2$: each of the $6$ vertices $v \in P_3 \cup P_4$ has $U_{u,v} \subseteq (P_1 \setminus \{u\}) \cup \{c\}$, so failing Lemma 1 requires $|U_{u,v}| \ge 2$ and hence at least two $F'$-edges from $v$ to $(P_1 \setminus \{u\}) \cup \{c\}$. Including $uc$, $|F'| \ge 1 + 12 = 13 > 11$. $\square$

### Case $d_0 = 1$ ($k' = 10$, $M_0 = \{a\}$)
Without loss of generality $a = 1 \in P_1 = \{1, 2, 3\}$. Set $N_1 := N_{F'}(1) \subseteq P_2 \cup P_3 \cup P_4$, $r := |N_1| = d'(1) \in \{0, 1, \dots, 9\}$, $A := \{2, 3\} \cup N_1$ ($|A| = 2 + r$), $F'' := F' \setminus F'(1)$ ($|F''| = 10 - r$), and $d''(v) := \deg_{F''}(v)$ ($\sum_{v \in V \setminus \{0, 1\}} d''(v) = 20 - 2r$). For every $v \in V \setminus \{0, 1\}$, condition (1) of Lemma 1 holds vacuously for $\{0, 1, v\}$, and $U_{1,v} = (A \setminus \{v\}) \cap ((P(v) \setminus \{v\}) \cup N_{F''}(v))$; thus failing Lemma 1 forces $|U_{1,v}| \ge 2$ and $U_{1,v}$ not a clique in $H$.

- **$r = 0$ ($|F''| = 10$):** Each of the $9$ vertices $v \notin P_1$ needs $2$ edges in $F''$ to $\{2, 3\}$, giving $|F''| \ge 18 > 10$.
- **$r = 1$ ($|F''| = 9$, WLOG $N_1 \subseteq P_2$):** Each of the $6$ vertices in $P_3 \cup P_4$ needs at least $2$ edges in $F''$ to $A$, giving $|F''| \ge 12 > 9$.
- **$r = 2$ ($|F''| = 8$):** If $N_1 \subseteq P_2$, $P_3 \cup P_4$ needs $12 > 8$ edges. Otherwise WLOG $N_1 = \{c_2, c_3\}$ with $c_2 \in P_2, c_3 \in P_3$: the $3$ vertices of $P_4$ need $\ge 2$ edges each to $A$ ($6$ edges), and the $4$ vertices of $(P_2 \setminus \{c_2\}) \cup (P_3 \setminus \{c_3\})$ need $\ge 1$ edge each to $A$ ($4$ edges, disjoint from $P_4 \times A$ since $P_4$ is disjoint from $P_2 \cup P_3$), giving $|F''| \ge 10 > 8$.
- **$r = 3$ ($|F''| = 7$):**
  - If $N_1 \subseteq P_2$, $P_3 \cup P_4$ needs $12 > 7$ edges.
  - If WLOG $|N_1 \cap P_2| = 2$ and $|N_1 \cap P_3| = 1$, then $P_4$ needs $\ge 6$ edges to $A$ and the $3$ vertices of $(P_2 \setminus N_1) \cup (P_3 \setminus N_1)$ need $\ge 1$ edge each to $A$ (disjoint from $P_4 \times A$), giving $|F''| \ge 9 > 7$.
  - If $N_1 = \{c_2, c_3, c_4\}$ with $c_j \in P_j$: each of the $6$ vertices in $R := (P_2 \cup P_3 \cup P_4) \setminus N_1$ needs at least $1$ edge in $F''$ to $A$, leaving at most $7 - 6 = 1$ edge $e^*$ of $F''$ inside $A$ (since $R \cap A = \emptyset$). Pick $c_j \in \{c_2, c_3, c_4\}$ not incident to $e^*$ (or any $c_j$ if no $e^*$ exists). Then $c_j$ is adjacent in $H$ to every vertex of $A \setminus \{c_j\}$, so for both $v \in P_j \setminus \{c_j\}$, having only one $F''$-edge $vw$ to $A$ yields $U_{1,v} = \{c_j, w\}$ (a clique in $H$). Hence both vertices of $P_j \setminus \{c_j\}$ need $\ge 2$ edges in $F''$ to $A$, giving $|F''| \ge 4 \cdot 1 + 2 \cdot 2 = 8 > 7$.
- **$r \in \{4, 5, 6\}$:** Observe the following degree bounds forced by Lemma 1 on $\{0, 1, v\}$:
  - $d''(2) \ge 1$ and $d''(3) \ge 1$ (if $d''(2) = 0$, then $U_{1,2} = \{3\}$).
  - If $|N_1 \cap P_j| = 0$: every $z \in P_j$ satisfies $d''(z) \ge 2$ (needing $\ge 2$ edges to $A$).
  - If $N_1 \cap P_j = \{z_0\}$: then $d''(z_0) \ge 2$ (since $P_j \setminus \{z_0\}$ misses $A$), and every $w \in P_j \setminus \{z_0\}$ satisfies $d''(w) \ge 1$; moreover, if $d''(w) = 1$ with neighbor $t$, then $U_{1,w} = \{z_0\} \cup (\{t\} \cap A)$ forces $t \in A$ and $z_0 t \in F''$, hence $d''(t) \ge 2$.
  - If $N_1 \cap P_j = \{v_1, v_2\}$: then $d''(v_1), d''(v_2) \ge 1$ (since $U_{1,v_1} = \{v_2\} \cup (N_{F''}(v_1) \cap A)$); moreover, if $d''(v_1) = 1$ with neighbor $t$, failing Lemma 1 forces $t \in A$ and $v_2 t \in F''$, hence $d''(t) \ge 2$.

  Now inspect all $9$ sorted triples $(|N_1 \cap P_2|, |N_1 \cap P_3|, |N_1 \cap P_4|)$:
  - *$r = 6$ ($2|F''| = 8$):*
    - $(3,3,0)$: $P_4$ requires $3 \cdot 2 = 6 > 4 = |F''|$ distinct edges.
    - $(3,2,1)$: summing $d''$ over $\{2, 3\} \cup (N_1 \cap P_3) \cup P_4$ gives $\ge 1+1+1+1+(2+1+1) = 8 = 2|F''|$, so $z_0 \in P_4$ is the unique vertex with $d'' \ge 2$; then $w \in P_4 \setminus \{z_0\}$ needs a neighbor $t \in A$ with $d''(t) \ge 2$, forcing $t = z_0$, contradicting $wz_0 \notin E(G)$.
    - $(2,2,2)$: summing $d''$ over $\{2, 3\} \cup N_1$ gives $\ge 8 \cdot 1 = 8 = 2|F''|$, so no vertex has $d'' \ge 2$, contradicting the required neighbor $t \in A$ with $d''(t) \ge 2$ of $v_1 \in N_1 \cap P_2$.
  - *$r = 5$ ($2|F''| = 10$):*
    - $(3,2,0)$: $\{2, 3\} \cup (N_1 \cap P_3) \cup P_4$ gives $\sum d'' \ge 2 + 2 + 6 = 10 = 2|F''|$; every vertex with $d'' \ge 2$ lies in $P_4$, contradicting that $v_1 \in N_1 \cap P_3$ needs $t \in A$ with $d''(t) \ge 2$.
    - $(3,1,1)$: $\{2, 3\} \cup P_3 \cup P_4$ gives $\sum d'' \ge 2 + 4 + 4 = 10 = 2|F''|$; only $z_3 \in P_3$ and $z_4 \in P_4$ have $d'' = 2$. Both $w \in P_3 \setminus \{z_3\}$ force $t = z_4$ and $z_3 z_4 \in F''$, giving $d''(z_4) \ge 3 > 2$.
    - $(2,2,1)$: $\{2, 3\} \cup (N_1 \cap (P_2 \cup P_3)) \cup P_4$ gives $\sum d'' \ge 2 + 4 + 4 = 10 = 2|F''|$; only $z_0 \in P_4$ has $d'' = 2$, contradicting $w \in P_4 \setminus \{z_0\}$ needing $t \in A$ with $d''(t) \ge 2$.
  - *$r = 4$ ($2|F''| = 12$):*
    - $(3,1,0)$: $\{2, 3\} \cup P_3 \cup P_4$ gives $\sum d'' \ge 2 + 4 + 6 = 12 = 2|F''|$; $w \in P_3 \setminus \{z_0\}$ cannot reach $t \in A$ with $d''(t) \ge 2$.
    - $(2,2,0)$: $\{2, 3\} \cup N_1 \cup P_4$ gives $\sum d'' \ge 2 + 4 + 6 = 12 = 2|F''|$; $v_1 \in N_1 \cap P_2$ cannot reach $t \in A$ with $d''(t) \ge 2$.
    - $(2,1,1)$: $\{2, 3\} \cup (N_1 \cap P_2) \cup P_3 \cup P_4$ gives $\sum d'' \ge 2 + 2 + 4 + 4 = 12 = 2|F''|$; only $z_3 \in P_3, z_4 \in P_4$ have $d'' = 2$, and both $w \in P_3 \setminus \{z_3\}$ force $t = z_4$ and $z_3 z_4 \in F''$, giving $d''(z_4) \ge 3 > 2$.
- **$r \in \{8, 9\}$ ($|F''| \le 2$):** Since $d''(2), d''(3) \ge 1$ and $23 \notin E(G)$, we must have $r = 8$, $|F''| = 2$, and $d''(2) = d''(3) = 1$. Failing Lemma 1 on $\{0, 1, 2\}$ forces $F'' = \{2x, 3x\}$ for a single $x \in N_1$. Let $z$ be the unique vertex in $(P_2 \cup P_3 \cup P_4) \setminus N_1$ (so $1z \in E(H)$), and take $S = \{0, x, z\}$. Then $1$ hits $z$ (not $x$), and $0$ hits all of $V \setminus \{0, 1\}$, so $\mathrm{epn}_H(z) = \{1\}$, $\mathrm{epn}_H(x) = \emptyset$, and $\mathrm{epn}_H(0) = \emptyset$ if $z \notin P(x)$ or $\mathrm{epn}_H(0) = P(x) \setminus \{x, z\}$ (size $1$) if $z \in P(x)$. Vertex $z$ defends $1$; every vertex outside $P(x) \cup \{0, 1, 2, 3\}$ hits $x$ (defended by $x$); every vertex in $P(x) \setminus \{x, z\}$ and in $\{2, 3\}$ is adjacent to $0$ and to $\mathrm{epn}_H(0)$ (since $P(x) \neq P_1$ and $F'' = \{2x, 3x\}$), so $0$ defends it. Thus $S$ is a $3$-SDS.
- **$r = 7$ ($|F''| = 3$):** Since $d''(2), d''(3) \ge 1$ and $d''(2) + d''(3) \le 3$, without loss of generality $d''(2) = 1$ with neighbor $x$; failing Lemma 1 on $\{0, 1, 2\}$ forces $x \in N_1$ and $3x \in F''$. Write $F'' = \{2x, 3x, e_3\}$ and $Y := (P_2 \cup P_3 \cup P_4) \setminus N_1 = \{y_1, y_2\}$. For $i \in \{1, 2\}$, consider $S_i = \{0, x, y_i\}$, which always dominates $V$ with $\mathrm{epn}_H(y_i) = \{1\}$ (defending $1$) and $\mathrm{epn}_H(x) = \emptyset$ (defending every $w \in N_H(x) \setminus \{1\}$):
  - *If $Y \cap P(x) = \emptyset$:* If $e_3 = xu$, then $S_1$ has $\mathrm{epn}_H(0) \subseteq \{u\}$ (with $u \in \mathrm{epn}_H(0)$ iff $u \in P(y_1)$, in which case $u$ hits $2, 3$ and $P(x) \setminus \{x\}$ since $P(y_1) \neq P_1, P(x)$ and $e_3 = xu$), so $0$ defends $\{2, 3\} \cup (P(x) \setminus \{x\}) \cup \mathrm{epn}_H(0)$ and $S_1$ is a $3$-SDS. If $x \notin e_3$ and $e_3$ misses $y_i$, or if $e_3 = y_1 y_2$, then $\mathrm{epn}_H(0) = \emptyset$ for $S_i$ (resp. $S_1$), and $S_i$ (resp. $S_1$) is a $3$-SDS.
  - *If $|Y \cap P(x)| = 1$*, say $P(x) = \{x, y_1, q\}$ and $y_2 \notin P(x)$: If $e_3$ misses $y_2$, or if $e_3 = xy_2$, then $S_2$ succeeds by the exact same check ($\mathrm{epn}_H(0) = \emptyset$, or $\{u\}$ when $e_3 = xu$ with $u \in P(y_2)$). If $e_3 = y_2 v$ with $v \neq x$, then in $S_1$ we have $\mathrm{epn}_H(0) = \{q\}$ (since $y_2 \in N_H(x)$) and $e_3$ misses $\{2q, 3q\}$, so $0$ defends $\{2, 3, q\}$ and $x$ defends every vertex outside $P(x) \cup \{0, 1, 2, 3\}$.
  - *If $P(x) = \{x, y_1, y_2\}$:* If $e_3$ misses $Y$, then in $S_1$ we have $\mathrm{epn}_H(0) = \{y_2\}$ (even if $e_3 = xu$, since $u \notin P(x)$ hits $y_1$ and $y_2$), and $2, 3$ hit $y_2$, so $S_1$ is a $3$-SDS. If $e_3 = y_j u$ with $u \notin \{2, 3\}$ (note $u \notin P(x)$ since $P(x)$ is independent), let $\{i\} = \{1, 2\} \setminus \{j\}$; then in $S_i$, $\mathrm{epn}_H(0) = \{y_j\}$, $u$ hits $x$, and $2, 3$ hit $y_j$, so $S_i$ is a $3$-SDS. Otherwise $e_3$ joins $\{y_1, y_2\}$ to $\{2, 3\}$, say $e_3 = 2 y_1$; then $d''(y_2) = 0$, so $U_{1, y_2} = \{x\}$ (size $1$) and $\{0, 1, y_2\}$ is a $3$-SDS by Lemma 1.

  *(Suite 1 of [verify.py](verify.py) independently confirms all $72$ instances of $r = 8$ and all $\binom{9}{2} \cdot 7 \cdot 43 = 10{,}836$ instances of $r = 7$.)* $\square$

### Case $d_0 = 2$, profile $(2, 0, 0, 0)$ ($k' = 9$)
Without loss of generality $M_0 = \{a, b\} \subseteq P_1 = \{a, b, c\}$. Since $ab \notin E(G)$, set $r := d'(a) + d'(b) \le 9$, $N := N_{F'}(a) \cup N_{F'}(b) \subseteq P_2 \cup P_3 \cup P_4$, $q := |N_{F'}(a) \cap N_{F'}(b)|$, $t := |N| = r - q$, $Q := (P_2 \cup P_3 \cup P_4) \setminus N$ (which is precisely the set $Q$ of Corollary 1a, since $ca, cb \notin E(G)$), and $F'' := F' \setminus F'(\{a, b\})$ ($|F''| = 9 - r$). Note that $|Q| = 9 - t = 9 - r + q$, and $d_{F''}(u) = d'(u)$ for all $u \in Q$.

1. Applying Lemma 1 to $\{0, a, b\}$ gives $U_{a,b} = \{c\} \cup (N_{F'}(a) \cap N_{F'}(b))$ of size $1 + q$. Failing Lemma 1 forces $q \ge 1$ (hence $t \ge q \ge 1$ and $|Q| \le 8$), and if $q = 1$ with $N_{F'}(a) \cap N_{F'}(b) = \{w\}$, forces $cw \in F''$.
2. No vertex $u \in Q$ has $d'(u) = 0$. Indeed, suppose $u \in Q \cap P_2$ is clean. Every other $v \in Q \cap P_2$ gives $U_{u,v} \subseteq P_2 \setminus \{u, v\}$ (size $1$), winning Lemma 1; hence $Q \cap P_2 = \{u\}$ and $|Q \cap (P_3 \cup P_4)| = 8 - t$. Each $v \in Q \cap (P_3 \cup P_4)$ fails Lemma 1 on $\{0, u, v\}$ only if $U_{u,v} = P_2 \setminus \{u\}$, requiring both $F''$-edges from $v$ to $P_2 \setminus \{u\}$. Including $cw \in F''$ when $q = 1$ (disjoint from $P_2 \cup P_3 \cup P_4$ since $c \in P_1$), we get $2(8 - t) \le 9 - r - \mathbf{1}_{q=1}$. Substituting $t = r - q$ gives $r \ge 7 + 2q + \mathbf{1}_{q=1} \ge 10 > 9$, a contradiction.
3. Set $F_0 := F'' \setminus \{cw\}$ if $q = 1$, and $F_0 := F''$ if $q \ge 2$. If $q = 1$, $|F_0| = 8 - r = (10 - r) - 2 = |Q| - 2$; if $q \ge 2$, $|F_0| = 9 - r = |Q| - q \le |Q| - 2$. Since $c, w \notin Q$, every $u \in Q$ has $d_{F_0}(u) = d'(u) \ge 1$.
4. Partition $Q = D_1 \sqcup Q_2 \sqcup Q_3$ by $d_{F_0}(u) = 1$, $2$, or $\ge 3$, with sizes $c_1, c_2, c_3$ ($c_1 + c_2 + c_3 = |Q|$). Set $s_3 := \sum_{u \in Q_3} (d_{F_0}(u) - 1) \ge 2 c_3$, $\bar{Q} := (V \setminus \{0\}) \setminus Q$, $e_{\mathrm{cross}} := |F_0 \cap (Q \times \bar{Q})|$, and $r_{\mathrm{sum}} := \sum_{u \in Q_3} |N_{F_0}(u) \setminus D_1| \ge 0$. By Corollary 1a(1), no edge of $F_0[Q]$ joins $D_1$ to $D_1 \cup Q_2$, so every vertex of $D_1$ sends its unique $F_0$-edge into $Q_3 \cup \bar{Q}$. Counting edge-endpoint incidences gives
   $$2|Q| - 4 \ge 2|F_0| \ge \sum_{u \in Q} d_{F_0}(u) + e_{\mathrm{cross}} = |Q| + c_2 + s_3 + e_{\mathrm{cross}} \implies c_2 + s_3 + e_{\mathrm{cross}} \le |Q| - 4,$$
   and counting edges leaving $D_1$ gives
   $$c_1 \le (s_3 + c_3 - r_{\mathrm{sum}}) + e_{\mathrm{cross}} \le (|Q| - 4 - c_2) + c_3 - r_{\mathrm{sum}} = c_1 + 2 c_3 - 4 - r_{\mathrm{sum}},$$
   whence $0 \le r_{\mathrm{sum}} \le 2 c_3 - 4$ and therefore $c_3 \ge 2$.
5. Now $4 \le 2 c_3 \le s_3 \le |Q| - 4 \le 8 - 4 = 4$, forcing equality throughout: $|Q| = 8$, $c_3 = 2$, $s_3 = 4$, $c_2 = 0$, $c_1 = 6$, $e_{\mathrm{cross}} = 0$, $r_{\mathrm{sum}} = 0$, $|F_0| = 6$, and no edges of $F_0$ inside $\bar{Q}$. Thus $Q_3 = \{x_1, x_2\}$ with $d_{F_0}(x_1) = d_{F_0}(x_2) = 3$, $x_1 x_2 \notin F'$, and $F_0$ is the vertex-disjoint union of two stars $K_{1,3}(x_1) \sqcup K_{1,3}(x_2)$ on $Q$ with leaf triples $L_1, L_2$. Since $|L_1 \cup L_2| = 6 > 3$, not all six leaves lie in one part, so we can pick $u_1 \in L_1$ and $u_2 \in L_2$ in distinct parts of $\{P_2, P_3, P_4\}$. Because $x_1 x_2 \notin F'$, the pair $u_1, u_2 \in Q$ violates Corollary 1a(2), a contradiction. $\square$

### Case $d_0 = 5$ ($k' = 6$, $|M_0| = 5$, $\sum d' = 12$, $|Z| = 7$)
Pick a vertex in $Z$ minimizing $d'$; since $7 \cdot 2 = 14 > 12$, without loss of generality $1 \in P_1 \setminus M_0$ has $d'(1) \le 1$.

**Subcase 5a: $d'(1) = 0$.**
- If at least two of $P_2, P_3, P_4$ contain clean vertices $y, z$, then $\{1, y, z\}$ satisfies Lemma 2(a).
- If exactly two of $P_2, P_3, P_4$ are dirty (say $P_2, P_3$) and $P_4$ contains a clean vertex $p$: if some $y \in P_2$ (symmetrically $P_3$) has no $F'$-edge to $(P_1 \setminus \{1\}) \cup P_4$, then $N_{F'}(y) \subseteq P_3$, so $\{1, y, p\}$ wins by the clean-pair corollary of Lemma 2. Otherwise every one of the $6$ vertices of $P_2 \cup P_3$ sends at least one $F'$-edge to $(P_1 \setminus \{1\}) \cup P_4$; since $|F'| = 6$, every vertex of $P_2 \cup P_3$ has $d'(v) = 1$. Since $|P_2 \cup P_3| = 6 > 5 = |M_0|$, pick $y \in (P_2 \cup P_3) \setminus M_0$. Then $\{1, y, p\}$ has $1, y \notin M_0$, $1$ and $p$ clean, and $d'(y) = 1$ (hence $0$ dead vertices and at most $1$ bad vertex), so it wins by Lemma 2(b).
- If all three of $P_2, P_3, P_4$ are dirty: let $E_1$ be the set of $F'$-edges incident to $P_1 \setminus \{1\}$ (so $|E_1| \le 12 - 9 = 3$), and set $D := \{v \in P_2 \cup P_3 \cup P_4 : d'(v) \ge 2\}$. Then $\sum_{v \in D}(d'(v) - 1) = (12 - |E_1|) - 9 = 3 - |E_1|$, so $\sum_{v \in D} d'(v) \le 2(3 - |E_1|)$. If $|E_1| \in \{1, 2, 3\}$, then $2(3 - |E_1|) < 6 - |E_1| = |F' \setminus E_1|$, so some edge $yz \in F' \setminus E_1$ inside $P_2 \cup P_3 \cup P_4$ has $d'(y) = d'(z) = 1$, and $\{1, y, z\}$ satisfies Lemma 2(a). If $|E_1| = 0$, equality $2(3) = 6$ forces $|D| = 3$, $D$ independent in $F'$, and $d'(v) = 2$ for all $v \in D$ (while the $6$ remaining vertices of $P_2 \cup P_3 \cup P_4$ have $d' = 1$), so $F' = P_3 \sqcup P_3 \sqcup P_3$ on $P_2 \cup P_3 \cup P_4$. If some center $d \in D$ has leaves $\ell_1, \ell_2$ in distinct parts, then $\{1, d, \ell_1\}$ satisfies Lemma 2(a) (since $N_{F'}(d) = \{\ell_1, \ell_2\}$ and $N_{F'}(\ell_1) = \{d\}$, leaving only $\ell_2$ in the fourth part). Otherwise each center sends both of its leaves into a single other part, forcing $|P_i \setminus D| = 3 - |P_i \cap D|$ to be even for all $i \in \{2, 3, 4\}$. Hence every $|P_i \cap D|$ is odd, ruling out $(3, 0, 0)$ and $(2, 1, 0)$ and leaving only $(1, 1, 1)$: one center $d_i \in P_i$ for each $i \in \{2, 3, 4\}$. Sending each $d_i$'s leaf pair to $P_{\pi(i)} \setminus \{d_{\pi(i)}\}$ defines a fixed-point-free bijection $\pi$ on $\{2, 3, 4\}$, hence a $3$-cycle, without loss of generality $P_2 \to P_3 \to P_4 \to P_2$. Pick a leaf $\ell \in P_4$ of $d_3$; then $\{1, d_2, \ell\}$ satisfies Lemma 2(a) since $N_{F'}(d_2) = P_3 \setminus \{d_3\}$ and $N_{F'}(\ell) = \{d_3\}$ are disjoint subsets of the fourth part $P_3$.

**Subcase 5b: $d'(1) = 1$.**
Without loss of generality $N_{F'}(1) = \{4\}$ with $4 \in P_2$, and set $F'' := F' \setminus \{14\}$ ($|F''| = 5$). If both $P_3$ and $P_4$ contain clean vertices $y, z$, then $\{1, y, z\}$ wins by the clean-pair corollary of Lemma 2. Otherwise without loss of generality $P_3 = \{7, 8, 9\}$ is dirty in $F''$. Because $P_3$ is independent, between $3$ and $5$ edges of $F''$ meet $P_3$. Write $B_4 := \{z \in P_4 : \exists p \in N_{F''}(4) \cap P_3 \text{ with } pz \in F''\}$.
- If all $5$ edges of $F''$ meet $P_3$, then $\sum_{p \in P_3}(d''(p) - 1) = 2$, so $|B_4| \le 2$; if $4$ edges meet $P_3$ and the fifth edge $f^*$ misses $4$, then $|B_4| \le 1$ and $|f^* \cap P_4| \le 1$; if $3$ edges meet $P_3$ and the other two edges $f_1, f_2$ both miss $4$, then $B_4 = \emptyset$ and $|(f_1 \cup f_2) \cap P_4| \le 2$. In each case, pick $z \in P_4$ outside $B_4$ and outside the $F''$-edges missing $P_3$. Then $N_{F'}(1) = \{4\}$, $N_{F'}(4) \subseteq \{1\} \cup P_3$, $N_{F'}(z) \subseteq P_3$, and $N_{F''}(4) \cap N_{F''}(z) \cap P_3 = \emptyset$, so $\{1, 4, z\}$ satisfies Lemma 2(a).
- **Subcase 5b-4hit:** Exactly $4$ edges of $F''$ meet $P_3$ (without loss of generality with $d''$-degrees $(2, 1, 1)$ at $(7, 8, 9)$), and the fifth edge is $f^* = 4u$ with $u \in \{2, 10\}$ (by symmetry on $\{2, 3\}$ and $P_4$).
  - If $u = 10$: set $A' = \{5, 6\}$, $B' = \{11, 12\}$, $C' = \{2, 3\}$. Since $d''(7) = 2$ and $d''(8) = d''(9) = 1$, vertex $7$ meets at most two of $A', B', C'$. If it meets at most one, all $8$ triples in $A' \times B' \times C'$ satisfy `2-dom`; if it meets two (say $a_1 \in A'$ and $b_1 \in B'$, with $A' = \{a_1, a_2\}, B' = \{b_1, b_2\}$), then $(a_1, b_2, c)$ and $(a_2, b_1, c)$ for $c \in C'$ are all `2-dom`. Either way, the union of `2-dom` triples equals $A' \cup B' \cup C'$ (size $6 > 5 = |M_0|$), so one avoids being contained in $M_0$ and wins by Lemma 2(a).
  - If $u = 2$: if $N_{F''}(7) = \{2, 4\}$, then all $6$ triples in $\{5, 6\} \times \{10, 11, 12\} \times \{3\}$ are `2-dom` with union size $6 > 5 = |M_0|$, winning by Lemma 2(a). Otherwise $N_{F''}(7) \neq \{2, 4\}$; pick $z \in P_4 \setminus B_4$ (exists since $|B_4| \le 1$) and set $S = \{1, 4, z\}$. Since $1 \notin M_0$ and $14, 24 \in F'$, we have $\mathrm{epn}_H(1) = \mathrm{epn}_H(4) = \emptyset$ and $\mathrm{epn}_H(z) = \{2\}$ (defending $2$). Every vertex in $\{3\} \cup (P_4 \setminus \{z\}) \cup (P_3 \setminus N_{F''}(4))$ hits $4$ (defended by $4$); vertex $0$ hits $1$ (defended by $1$); and every vertex in $\{5, 6\} \cup (N_{F''}(4) \cap P_3)$ hits $z$ and is adjacent to $2$ (since $d''(8) = d''(9) = 1$ and $N_{F''}(7) \neq \{2, 4\}$), so $z$ defends it. Thus $S$ is a $3$-SDS.
- **Subcase 5b-3hit:** Exactly $3$ edges of $F''$ meet $P_3$, assigning unique neighbors $t = (t_7, t_8, t_9) \in \{2, 3, 4, 5, 6, 10, 11, 12\}^3$ to $(7, 8, 9)$ ($8^3 = 512$ choices), with $f_1 = 4u$ ($u \in \{2, 10\}$) and one edge $f_2 \neq f_1$ inside $\{2, 3\} \cup P_2 \cup P_4$. The remaining $21 - 1 = 20$ choices for $f_2$ fall into exactly $7$ symmetry orbits for $u = 10$ (under $2 \leftrightarrow 3$, $5 \leftrightarrow 6$, $11 \leftrightarrow 12$) and $7$ symmetry orbits for $u = 2$ (under $5 \leftrightarrow 6$ and $S_3$ on $P_4$):
  - *Ten unconditional orbits:* For $(u, f_2)$ equal to $(10, \{5, 11\})$, $(10, \{2, 5\})$, $(10, \{2, 11\})$, $(10, \{2, 4\})$, $(10, \{2, 10\})$, or $(2, \{4, 10\})$, set $S = \{1, 4, 10\}$; for $(u, f_2)$ equal to $(2, \{3, 5\})$, $(2, \{5, 10\})$, $(2, \{2, 10\})$, or $(2, \{3, 10\})$, set $S = \{1, 4, 12\}$. In the first three cases $S$ is `2-dom` with $1 \notin M_0$; in the fourth, fifth (swapping roles of $4$ and $10$), and sixth, $\mathrm{epn}_H(1) = \mathrm{epn}_H(4) = \emptyset$ and $\mathrm{epn}_H(10) = \{2\}$; in the last four, $\mathrm{epn}_H(1) = \mathrm{epn}_H(4) = \emptyset$ and $\mathrm{epn}_H(12) = \{2\}$, and $\{5, 6\}$ plus every $p \in P_3$ with $t_p = 4$ hit both $12$ and $2$. Hence $S$ is a $3$-SDS for every $t$ and every $M_0$ avoiding $1$.
  - *Four forced-$M_0$ orbits* (in each case, $M_0$ is uniquely forced and the stated triple $S$ is checked directly across all $512$ choices of $t$ in Suite 5 of [verify.py](verify.py)):
    - *(IIa) $u = 10, f_2 = \{4, 11\}$:* Every triple in $\{2, 3\} \times \{5, 6\} \times \{12\}$ is `2-dom`, forcing $M_0 = \{2, 3, 5, 6, 12\}$. If $t = (4, 4, 4)$, take $\{1, 4, 10\}$ ($1, 4, 10 \notin M_0$, $\mathrm{epn}_H(1) = \{11\}$, $\mathrm{epn}_H(4) = \mathrm{epn}_H(10) = \emptyset$). Otherwise pick $b \in \{5, 6\}$ occurring $m_b \le 1$ times in $t$, pick $p \in P_3$ with $t_p = b$ if $m_b = 1$ and $t_p \neq 4$ if $m_b = 0$, and take $\{1, b, p\}$.
    - *(IIb) $u = 10, f_2 = \{5, 10\}$:* Every triple in $\{2, 3\} \times \{6\} \times \{11, 12\}$ is `2-dom`, forcing $M_0 = \{2, 3, 6, 11, 12\}$. If $t = (4, 4, 4)$, take $\{1, 4, 10\}$; otherwise choose $b \in \{4, 5\}$ with multiplicity $m_b \le 1$ in $t$, pick $p \in P_3$ with $t_p = b$ if $m_b = 1$ and $t_p \neq 4$ if $m_b = 0$, and take $\{1, b, p\}$.
    - *(IIc) $u = 2, f_2 = \{2, 5\}$:* Every triple in $\{3\} \times \{6\} \times \{10, 11, 12\}$ is `2-dom`, forcing $M_0 = \{3, 6, 10, 11, 12\}$. Let $c_6 := |\{p \in P_3 : t_p = 6\}|$. Take $\{1, 4, 10\}$ if $c_6 \ge 2$ or $t \in \{3, 4\}^3$; take $\{1, 6, p\}$ with $t_p = 6$ if $c_6 = 1$; and take $\{1, 6, p\}$ with $t_p \notin \{3, 4\}$ if $c_6 = 0$.
    - *(IId) $u = 2, f_2 = \{3, 4\}$:* For each $b \in \{10, 11, 12\}$, in $S = \{1, 5, b\}$ we have $\mathrm{epn}_H(5) = \emptyset$, $\mathrm{epn}_H(b) = \{4\}$ (since $14 \in F'$ and $4, 5 \in P_2$), and $\mathrm{epn}_H(1) \subseteq \{0\}$ (empty if $5 \notin M_0$ or $b \notin M_0$). Vertex $6$ hits $1$ and $b$, and is defended by $1$ whenever $5 \notin M_0$, $b \notin M_0$, or $6 \notin M_0$ (since $06 \in E(H)$); every $p \in P_3$ hits $1$ and either $5$ or $b$ (with $t_p = 5 \neq 4$, so $p$ hits $4$); and $2, 3$ and $P_4 \setminus \{b\}$ hit $5$. Thus $\{1, 5, b\}$ fails only if $\{5, 6, b\} \subseteq M_0$, forcing $M_0 = \{5, 6, 10, 11, 12\}$. Take $\{1, 7, 10\}$ if $t \in \{2, 3, 4\}^3$; $\{1, 6, 7\}$ if $t = (5, 5, 5)$; $\{1, 5, 7\}$ if $t = (6, 6, 6)$; otherwise pick $p \in P_3$ with $t_p \notin \{2, 3, 4\}$, set $b = t_p$ if $t_p \in \{5, 6\}$, else $b \in \{5, 6\} \setminus \{t_q : q \neq p\}$ if that set is nonempty, else $b = 5$ and replace $p$ by the vertex with $t_p = 5$, and take $\{1, b, p\}$.

  *(Suite 5 of [verify.py](verify.py) independently verifies all $3{,}584$ instances of 5b-4hit and all $14 \times 512 = 7{,}168$ instances of 5b-3hit, including the $M_0$-forcing claims in IIa–IId, directly via the SDS definition.)* $\square$

### Case $d_0 = 6$ ($k' = 5$, $\sum d' = 10$, $|Z| = 6$)
Pick a vertex in $Z$ minimizing $d'$; since $6 \cdot 2 = 12 > 10$, without loss of generality $1 \in P_1 \setminus M_0$ has $d'(1) \le 1$.

**Subcase 6a: $d'(1) = 0$.**
- If at least two of $P_2, P_3, P_4$ contain clean vertices $y, z$, then $\{1, y, z\}$ satisfies Lemma 2(a).
- If exactly two (say $P_2, P_3$) are dirty and $p \in P_4$ is clean: since $|F'| = 5 < 6 = |P_2 \cup P_3|$, some $y \in P_2$ (symmetrically $P_3$) has $N_{F'}(y) \subseteq P_3$, so $\{1, y, p\}$ wins by the clean-pair corollary of Lemma 2.
- If all three of $P_2, P_3, P_4$ are dirty: since $\sum_{P_2 \cup P_3 \cup P_4} d' \ge 9$ and $\sum d' = 10$, either:
  1. $P_1$ is clean, one vertex $v^*$ (say $4 \in P_2$) has $d'(4) = 2$, and the other $8$ vertices of $P_2 \cup P_3 \cup P_4$ have $d' = 1$. If $N_{F'}(4) \subseteq P_3$ (symmetrically $P_4$), then $P_4$ sends at most $2$ edges to $P_2 \setminus \{4\}$, so some $z \in P_4$ has its unique $F'$-neighbor in $P_3$, making $\{1, 4, z\}$ satisfy Lemma 2(a). If $N_{F'}(4) = \{a, b\}$ with $a \in P_3, b \in P_4$, the remaining $3$ edges form a matching on $(P_2 \setminus \{4\}) \cup (P_3 \setminus \{a\}) \cup (P_4 \setminus \{b\})$ (two vertices each); since $P_3 \setminus \{a\}$ is independent, $P_2 \setminus \{4\}$ cannot match completely to $P_4 \setminus \{b\}$, so some $y \in P_2 \setminus \{4\}$ and some $z \in P_4 \setminus \{b\}$ both match into $P_3 \setminus \{a\}$, making $\{1, y, z\}$ satisfy Lemma 2(a).
  2. One vertex $w \in P_1 \setminus \{1\}$ has $d'(w) = 1$, and all $9$ vertices of $P_2 \cup P_3 \cup P_4$ have $d' = 1$. Say $N_{F'}(w) = \{u\}$ with $u \in P_2$. The remaining $4$ edges form a matching on $(P_2 \setminus \{u\}) \cup P_3 \cup P_4$ (sizes $2, 3, 3$). Since $P_3$ is independent, $P_2 \setminus \{u\}$ cannot match completely to $P_4$ (leaving two vertices of $P_3$ unmatched), so some $y \in P_2 \setminus \{u\}$ matches into $P_3$; and since $|P_2 \setminus \{u\}| = 2 < 3 = |P_4|$, some $z \in P_4$ matches into $P_3$. Thus $\{1, y, z\}$ satisfies Lemma 2(a).

**Subcase 6b: $d'(1) = 1$, say $N_{F'}(1) = \{4\}$ with $4 \in P_2$, $F'' := F' \setminus \{14\}$ ($|F''| = 4$).**
If both $P_3$ and $P_4$ have clean vertices, the clean-pair corollary of Lemma 2 applies. Otherwise without loss of generality $P_3 = \{7, 8, 9\}$ is dirty in $F''$, so at most $1$ edge of $F''$ misses $P_3$.
- If all $4$ edges of $F''$ meet $P_3$, then $P_3$ has $d''$-degrees $(2, 1, 1)$ (say $d''(7) = 2$). Pick $z \in P_4 \setminus N_{F''}(7)$ (since $|P_4| = 3 > 2$); then $\{1, 4, z\}$ satisfies Lemma 2(a).
- If $3$ edges of $F''$ meet $P_3$ (so $d''(7) = d''(8) = d''(9) = 1$) and $1$ edge $f^*$ misses $P_3$:
  - If $4 \notin f^*$, pick $z \in P_4 \setminus f^*$; then $\{1, 4, z\}$ satisfies Lemma 2(a).
  - If $f^* = 4u$ with $u \in (P_1 \setminus \{1\}) \cup P_4$, set $A' := P_2 \setminus \{4\}$, $B' := P_4 \setminus \{u\}$, $C' := P_1 \setminus \{1, u\}$. Every vertex of $A' \cup B' \cup C'$ sends all its $F'$-edges into $P_3$, where every vertex has $d' = 1$, so every triple in $A' \times B' \times C'$ is `2-dom`. Failing Lemma 2(a) forces $A' \cup B' \cup C' \subseteq M_0$. Since $|A'| + |B'| + |C'| = 6 = |M_0|$ in both cases, $M_0 = A' \cup B' \cup C'$ and hence $P_3 \cap M_0 = \emptyset$. Let $t_7, t_8, t_9$ be the unique $F'$-neighbors of $7, 8, 9$.
    - If $u \in P_4$ ($|A'| = |B'| = |C'| = 2$): if some set among $A', B', C'$ (say $A'$) is contained in $\{t_7, t_8, t_9\}$, pick $p \in P_3$ with $t_p \in A'$; at most one edge remains for $B' \cup C'$, so both $B'$ and $C'$ retain clean vertices $v_1, v_2$, and $\{p, v_1, v_2\}$ wins by the clean-pair corollary of Lemma 2. If none of $A', B', C'$ is contained in $\{t_7, t_8, t_9\}$, pick any $p \in P_3$ and clean vertices from the two sets of $\{A', B', C'\}$ in parts other than $P(t_p)$.
    - If $u \in P_1 \setminus \{1\}$ ($|A'| = 2, |B'| = 3, |C'| = 1$): if $B' = \{t_7, t_8, t_9\}$, pick $p = 7$ and the clean vertices in $A'$ and $C'$. Otherwise $B'$ has a clean vertex. If $C' = \{c\}$ is clean, pick $p = 7$ and clean vertices from the two sets of $\{A', B', C'\}$ in parts other than $P(t_7)$ (note if $A' \subseteq \{t_7, t_8, t_9\}$, pick $p$ with $t_p \in A'$ instead). If $C' \subseteq \{t_7, t_8, t_9\}$ and $A'$ has a clean vertex $a'$, pick $p \in P_3$ with $t_p = c$ and take $\{p, a', b'\}$ ($b' \in B'$ clean). In the sole remaining case $\{t_7, t_8, t_9\} = A' \cup C'$, $B' = P_4$ is completely clean; pick $p \in P_3$ with $t_p \in A'$ and any $b \in P_4$, and then $\{1, p, b\}$ satisfies Lemma 2(a) since $1 \notin M_0$, $N_{F'}(1) = \{4\}$, $N_{F'}(p) = \{t_p\} \subseteq P_2 \setminus \{4\}$, $b$ is clean, and $4 \neq t_p$. $\square$

### Cases $d_0 \in \{7, 8, 9, 10, 11\}$ ($k' \in \{0, 1, 2, 3, 4\}$)
Since $|Z| = k' + 1$ and $\sum_{v \in V \setminus \{0\}} d'(v) = 2k' < 2(k' + 1)$, choose $x \in Z$ (say $x \in P_1 \setminus M_0$) with $d'(x) \le 1$.
- **$d_0 = 11$ ($k' = 0$):** Pick any $y \in P_2, z \in P_3$; Lemma 2(a) applies.
- **$d_0 = 10$ ($k' = 1$):** If $d'(x) = 0$, every $P_i$ retains at least $2$ clean vertices; pick clean $y \in P_2, z \in P_3$ and apply Lemma 2(a). If $d'(x) = 1$, say $N_{F'}(x) = \{e\}$ with $e \in P_2$, pick any $y \in P_3, z \in P_4$ (both clean) and apply the clean-pair corollary of Lemma 2.
- **$d_0 = 9$ ($k' = 2$):** If $d'(x) = 0$, each independent set $P_i$ ($|P_i| = 3$) meets at most $2$ edges of $F'$, so all of $P_2, P_3, P_4$ have clean vertices; Lemma 2(a) applies. If $d'(x) = 1$ ($xe \in F', e \in P_2$), $F' \setminus \{xe\}$ has $1$ edge, so both $P_3$ and $P_4$ have clean vertices; the clean-pair corollary applies.
- **$d_0 = 8$ ($k' = 3$):** If $d'(x) = 1$ ($xe \in F', e \in P_2$), $F' \setminus \{xe\}$ has $2$ edges, each meeting at most $1$ vertex of $P_3$ and at most $1$ of $P_4$, so both $P_3$ and $P_4$ have clean vertices; the clean-pair corollary applies. If $d'(x) = 0$ and fewer than two of $P_2, P_3, P_4$ contain a clean vertex, then two parts (say $P_2, P_3$) are dirty; since $|F'| = 3$, the $3$ edges form a matching between $P_2$ and $P_3$, leaving $P_4$ clean. Pick any $y \in P_2$ and $z \in P_4$; since $x, z$ are clean and $N_{F'}(y) \subseteq P_3$, the clean-pair corollary applies.
- **$d_0 = 7$ ($k' = 4$):**
  - If $d'(x) = 0$: if fewer than two of $P_2, P_3, P_4$ contain a clean vertex, then exactly two (say $P_2, P_3$) are dirty and $P_4$ has a clean vertex $z$ (since $3$ dirty parts need $\sum d' \ge 9 > 8$). Since $|F'| = 4 < 6 = |P_2 \cup P_3|$, some $y \in P_2$ (symmetrically $P_3$) has $N_{F'}(y) \subseteq P_3$, and the clean-pair corollary applies to $\{x, y, z\}$.
  - If $d'(x) = 1$ ($xe \in F', e \in P_2$): if both $P_3$ and $P_4$ contain clean vertices, the clean-pair corollary applies. Otherwise without loss of generality $P_3$ is dirty. Because $P_3$ is independent of size $3$ and $|F' \setminus \{xe\}| = 3$, every vertex of $P_3$ has $d'(w) = 1$ and no edge of $F' \setminus \{xe\}$ misses $P_3$. Pick any $z \in P_4$; then $N_{F'}(x) = \{e\}$, $N_{F'}(e) \subseteq \{x\} \cup P_3$, $N_{F'}(z) \subseteq P_3$, and every $w \in P_3$ has $d'(w) = 1$ (hence at most one $F'$-edge to $\{x, e, z\}$), so $\{x, e, z\}$ satisfies Lemma 2(a). $\square$

### Case $d_0 = 4$, $\mathrm{dirty} = 4$ ($k' = 7$, pure-human proof)
Since $\sum_{v \in V \setminus \{0\}} d'(v) = 14$ with $d'(v) \ge 1$ on all $12$ vertices, the degree sequence of $F'$ is either $(3, 1^{11})$, giving $F' \cong K_{1,3} \sqcup 4 P_2$, or $(2, 2, 1^{10})$, giving $F' \cong P_4 \sqcup 4 P_2$ or $F' \cong 2 P_3 \sqcup 3 P_2$ (a $2$-regular cycle component requires at least three vertices of degree $2$). Let $L$ be the set of degree-$1$ vertices in the non-$P_2$ component(s). If some isolated $P_2$-edge $e = ab$ satisfies $e \cap M_0 = \emptyset$, the other two parts contain $6$ vertices, at most $2$ of which have $d' \ge 2$, so pick $c$ there with $d'(c) = 1$; then $\{a, b, c\}$ contradicts Lemma 5(c). Thus every isolated $P_2$-edge meets $M_0$.
- For $K_{1,3} \sqcup 4 P_2$ and $P_4 \sqcup 4 P_2$: there are $4$ isolated edges and $|M_0| = 4$, so each isolated edge meets $M_0$ once and $L \cap M_0 = \emptyset$. Pick $c \in L$; since $|P(c) \setminus \{c\}| = 2 < 4$, some isolated edge $e$ avoids $P(c)$, and $e \cup \{c\}$ contradicts Lemma 5(c).
- For $2 P_3 \sqcup 3 P_2$ (isolated edges $e_1, e_2, e_3$, $|L| = 4$): if each $e_i$ meets $M_0$ once, then $|L \cap M_0| \le 1$, so pick $c \in L \setminus M_0$ and an $e_i$ avoiding $P(c)$ ($|P(c) \setminus \{c\}| = 2 < 3$), contradicting Lemma 5(c). Otherwise without loss of generality $e_1 \subseteq M_0$, while $e_2$ and $e_3$ each meet $M_0$ once and $L \cap M_0 = \emptyset$. Write $P(e_i) := P(a_i) \cup P(b_i)$ for $e_i = a_i b_i$. Then $|(P(e_2) \cap P(e_3)) \setminus (e_2 \cup e_3)| \le 2$ (equal to $6 - 4 = 2$ if $P(e_2) = P(e_3)$, at most $3 - 2 = 1$ if $|P(e_2) \cap P(e_3)| = 3$, and $0$ if disjoint). Since $|L| = 4 > 2$, some $c \in L$ avoids $P(e_2)$ or $P(e_3)$, and pairing $c$ with that edge contradicts Lemma 5(c). $\square$

---

## 4. Residual Exhaustive Enumeration: $d_0 \in \{2, 3, 4\}$

After Section 3, only three regimes remain:
- $d_0 = 4$ ($k' = 7$),
- $d_0 = 3$ ($k' = 8$),
- $d_0 = 2$ ($k' = 9$) with profile $(1, 1, 0, 0)$ (without loss of generality $M_0 = \{1, 4\}$).

### 4.1 Completeness of the Canonical Profiles

Up to automorphisms of $G$ (permuting the four parts $P_1, P_2, P_3, P_4$ via $S_4$ and permuting vertices within each part via $S_3^4$), assume $\gamma_s(H) > 3$. We classify every pair $(M_0, F')$ by $\mathrm{dirty} \in \{0, 1, 2, 3, 4\}$ and apply Lemmas 1, 3, and 4:

**$d_0 = 4$ ($k' = 7$, Suite 2 — 25 canonical profiles):**
- $\mathrm{dirty} \in \{0, 1\}$: by Lemma 4(1)–(2), without loss of generality $1 \in P_1, 4 \in P_2, 7 \in P_3$ are clean, $\{1, 4, 7\} \subseteq M_0$, and no vertex of $Z$ is clean (otherwise replacing a clean vertex of $M_0$ or adding a clean vertex in $P_4 \setminus M_0$ violates Lemma 4(1)–(2)). The fourth vertex of $M_0$ lies either in $P_1 \cup P_2 \cup P_3$ or in $P_4$, giving **2** profiles: $M_0 \in \{\{1, 4, 7, 2\}, \{1, 4, 7, 10\}\}$, with $d'(v) \ge 1$ enforced for all $v \in Z$ (so $d'(10) = 0$ is permitted in $\{1, 4, 7, 10\}$, covering $\mathrm{dirty} = 0$).
- $\mathrm{dirty} = 2$: by Lemma 4(3), without loss of generality $1 \in P_1, 4 \in P_2$ are clean, $\{1, 4\} \subseteq M_0$, $P_3$ and $P_4$ are dirty, and no vertex of $Z$ is clean. Placing the two remaining vertices of $M_0$ in $(P_1 \setminus \{1\}) \cup (P_2 \setminus \{4\}) \cup P_3 \cup P_4$ up to $P_1 \leftrightarrow P_2$ and $P_3 \leftrightarrow P_4$ yields **5** profiles: $\{1, 4, 7, 8\}$, $\{1, 4, 7, 10\}$, $\{1, 2, 4, 7\}$, $\{1, 2, 3, 4\}$, $\{1, 2, 4, 5\}$ (permitting $d'(v) = 0$ on $M_0 \cap (P_1 \cup P_2)$ covers additional clean vertices in $M_0$).
- $\mathrm{dirty} = 3$ with a clean vertex outside $M_0$: without loss of generality $1 \in P_1 \setminus M_0$ is clean and $P_2, P_3, P_4$ are dirty. Placing $M_0$ (size $4$) in $\{2, 3\} \cup P_2 \cup P_3 \cup P_4$ up to $S_3$ on $\{P_2, P_3, P_4\}$ yields **8** profiles:
  - $|M_0 \cap \{2, 3\}| = 2$: $\{2, 3, 4, 5\}$, $\{2, 3, 4, 7\}$;
  - $|M_0 \cap \{2, 3\}| = 1$: $\{2, 4, 5, 6\}$, $\{2, 4, 5, 7\}$, $\{2, 4, 7, 10\}$;
  - $|M_0 \cap \{2, 3\}| = 0$: $\{4, 5, 6, 7\}$, $\{4, 5, 7, 8\}$, $\{4, 5, 7, 10\}$.
- $\mathrm{dirty} = 3$ with no clean vertex outside $M_0$: without loss of generality $1 \in P_1 \cap M_0$ is clean, $P_2, P_3, P_4$ are dirty, and $d'(v) \ge 1$ for all $v \in Z$. Placing the remaining $3$ vertices of $M_0$ in $\{2, 3\} \cup P_2 \cup P_3 \cup P_4$ yields **6** profiles:
  - $|M_0 \cap \{2, 3\}| = 2$: $\{1, 2, 3, 4\}$;
  - $|M_0 \cap \{2, 3\}| = 1$: $\{1, 2, 4, 5\}$, $\{1, 2, 4, 7\}$;
  - $|M_0 \cap \{2, 3\}| = 0$: $\{1, 4, 5, 6\}$, $\{1, 4, 5, 7\}$, $\{1, 4, 7, 10\}$.
  (Because $d'(v) = 0$ is permitted for $v \in M_0 \cap \{2, 3\}$, this automatically covers $1$, $2$, or $3$ clean vertices in $P_1 \cap M_0$.)
- $\mathrm{dirty} = 4$: already proved above, and also cross-checked across all **4** profiles $\{1, 2, 3, 4\}$, $\{1, 2, 4, 5\}$, $\{1, 2, 4, 7\}$, $\{1, 4, 7, 10\}$.

**$d_0 = 3$ ($k' = 8$, Suite 3 — 16 canonical profiles):**
- $\mathrm{dirty} = 0$: empty by Lemma 4(1).
- $\mathrm{dirty} = 1$: by Lemma 4(2), **1** profile: $M_0 = \{1, 4, 7\}$ clean, $P_4$ dirty, $d'(v) \ge 1$ on $Z$.
- $\mathrm{dirty} = 2$: by Lemma 4(3), $1, 4 \in M_0$ clean, $P_3, P_4$ dirty, $d'(v) \ge 1$ on $Z$; the third vertex of $M_0$ gives **2** profiles: $\{1, 2, 4\}$, $\{1, 4, 7\}$.
- $\mathrm{dirty} = 3$ with a clean vertex outside $M_0$ ($1 \in P_1 \setminus M_0$ clean, $P_2, P_3, P_4$ dirty): **6** profiles: $\{2, 3, 4\}$, $\{2, 4, 5\}$, $\{2, 4, 7\}$, $\{4, 5, 6\}$, $\{4, 5, 7\}$, $\{4, 7, 10\}$.
- $\mathrm{dirty} = 3$ with no clean vertex outside $M_0$ ($1 \in P_1 \cap M_0$ clean, $P_2, P_3, P_4$ dirty, $d'(v) \ge 1$ on $Z$): **4** profiles: $\{1, 2, 3\}$, $\{1, 2, 4\}$, $\{1, 4, 5\}$, $\{1, 4, 7\}$.
- $\mathrm{dirty} = 4$: all **3** partitions of $3$ into parts $\le 3$: $\{1, 2, 3\}$, $\{1, 2, 4\}$, $\{1, 4, 7\}$.

**$d_0 = 2$, profile $(1, 1, 0, 0)$ ($k' = 9$, $M_0 = \{1, 4\}$, Suite 4 — 4 canonical profiles):**
Applying Lemma 1 to $\{0, 1, 4\}$ (condition (1) is vacuous), every vertex of $U_{1,4}$ lies in $\{2, 3\} \cap N_{F'}(4)$, $\{5, 6\} \cap N_{F'}(1)$, or $(P_3 \cup P_4) \cap N_{F'}(1) \cap N_{F'}(4)$, so $|U_{1,4}| \le d'(1) + d'(4)$. Failing Lemma 1 forces $d'(1) + d'(4) \ge 2$.
- $\mathrm{dirty} = 0$ and $\mathrm{dirty} = 1$: empty by Lemma 4(1)–(2).
- $\mathrm{dirty} = 2$: Lemma 4(3) forces $1$ and $4$ to be clean, giving $d'(1) + d'(4) = 0 < 2$, impossible.
- $\mathrm{dirty} = 3$: a unique part $P_i$ contains a clean vertex. Under the $M_0$-preserving swaps $(P_1, 1) \leftrightarrow (P_2, 4)$ and $P_3 \leftrightarrow P_4$, either $i = 1$ with a clean vertex in $\{2, 3\}$ (WLOG $2$ clean, $P_2, P_3, P_4$ dirty), or $i = 1$ with $1$ clean and $d'(2), d'(3) \ge 1$ (forcing $d'(4) \ge 2$), or $i = 3$ (WLOG $7$ clean, $P_1, P_2, P_4$ dirty): **3** profiles.
- $\mathrm{dirty} = 4$: **1** profile (all $12$ vertices have $d'(v) \ge 1$).

### 4.2 Soundness of the Enumeration, Symmetry Breaking, and Pruning

For each canonical profile $(M_0, k', C_{\mathrm{fix}}, \mathcal{D}, \mathcal{D}_Z)$, the function `enum_profile` in [verify.py](verify.py) executes three stages:

1. **Degree-sequence generation (`rec_d`).** Partition $(V \setminus \{0\}) \setminus C_{\mathrm{fix}}$ into equivalence classes by $(P(v), \mathbf{1}_{v \in M_0})$. Every vertex in a class gets lower bound $\mathrm{lo} = 1$ if $P(v) \in \mathcal{D}$ or ($P(v) \in \mathcal{D}_Z$ and $v \notin M_0$), and $\mathrm{lo} = 0$ otherwise; upper bound is $k'$; total sum is $2k'$. Within each class, degrees are ordered non-increasingly (valid because permuting vertices within a class is an automorphism of $G$ fixing $M_0$ and $C_{\mathrm{fix}}$). In Suite 4, we additionally enforce $d'(1) + d'(4) \ge 2$ and the $M_0$-preserving part-swap lexicographic inequalities:
   - $(d'(7), d'(8), d'(9)) \ge_{\mathrm{lex}} (d'(10), d'(11), d'(12))$ when $C_{\mathrm{fix}} \in \{\{1\}, \{2\}, \emptyset\}$ (since $P_3 \leftrightarrow P_4$ fixes $M_0$ and $C_{\mathrm{fix}}$ and preserves the within-part non-increasing sort);
   - $(d'(1), d'(2), d'(3)) \ge_{\mathrm{lex}} (d'(4), d'(5), d'(6))$ when $C_{\mathrm{fix}} \in \{\{7\}, \emptyset\}$ (since $(1, 2, 3) \leftrightarrow (4, 5, 6)$ swaps $1 \leftrightarrow 4$, fixes $M_0$ and $C_{\mathrm{fix}}$, and maps $\{2, 3\} \leftrightarrow \{5, 6\}$).

2. **Edge filtering and degree-$1$ assignment (`assign_d1`).** Given a degree sequence $d$, for each vertex $v$ with $d(v) \ge 1$, build its allowed candidate list `nbrs[v]` of vertices $u$ in other parts ($d(u) \ge 1$) by removing any edge $uv$ forbidden by Lemma 5(a), Lemma 5(b), or Lemma 5(c). If any vertex has fewer than $d(v)$ allowed candidates, discard $d$. Otherwise, partition active vertices into $D_1 = \{v : d(v) = 1\}$ (sorted deterministically by $(P(v), \mathbf{1}_{v \in M_0}, v)$) and $K = \{v : d(v) \ge 2\}$ (`core`), and recursively assign the unique edge of every vertex in $D_1$.
   - When matching $v \in D_1$ to $u \in D_1$, we require $u > v$ so each $D_1$–$D_1$ edge is assigned once, at its smaller-index endpoint.
   - When two consecutive vertices $v_{\mathrm{prev}} < v$ of $D_1$ lie in the same $(P(\cdot), \mathbf{1}_{\cdot \in M_0})$ class and $v_{\mathrm{prev}}$ was matched to a vertex $p_n \in K$, we restrict $v$'s candidate matches in $K$ to $u \ge p_n$ (`use_sym_core`). *Soundness:* for any valid graph $F'$ with degree sequence $d$, within each maximal contiguous run of $K$-matched vertices inside one $(P(\cdot), \mathbf{1}_{\cdot \in M_0})$ class of $D_1$, permuting those vertices to sort their $K$-neighbors in non-decreasing order fixes $M_0$, $C_{\mathrm{fix}}$, $d$, all $D_1$–$D_1$ edges, and all other runs pointwise, producing an isomorphic graph satisfying the inequality at every step.

3. **Mid-stage pruning (`d1_stage_wins`) and `core` completion (`assign_core`).** Once all vertices of $D_1$ have been matched, every edge incident to $D_1$ is permanently fixed (subsequent steps only add edges between vertices of $K$):
   - In Suite 4 (`use_q34_t1_prune`), let $Q_3 := \{v \in P_3 \cap D_1 : N_{F'}(v) \cap \{1, 4\} = \emptyset\}$ and $Q_4 := \{v \in P_4 \cap D_1 : N_{F'}(v) \cap \{1, 4\} = \emptyset\}$. Because $P_3, P_4$ are disjoint from $\{1, 4\}$, every vertex of $Q_3 \cup Q_4$ lies in $Q$ (adjacent in $H$ to both $1$ and $4$). We prune if any pair $(u, v) \in Q_3 \times Q_4$ fails the necessary condition $x \in P_4 \setminus \{v\}, y \in P_3 \setminus \{u\}, d(x), d(y) \ge 2$ of Corollary 1a(2), or if any distinct pair in $Q_3$ (or in $Q_4$) fails the necessary condition $x = y, d(x) \ge 3$ of Corollary 1a(3).
   - In Suite 3 ($\mathrm{dirty} = 4$) and Suite 4 (`use_d1_prune`), we prune if any triple $(x, y, z)$ of vertices in $D_1$ from three distinct parts satisfies Lemma 5(d) (explicitly checking dead vertices in all four parts, including `ml & fx & fy & fz` for the fourth part $P_\ell$, and checking at most one bad vertex).
   - Every surviving partial graph is extended over all remaining subsets of $k' - \text{used}$ allowed edges inside $K$ (with standard exact remaining-degree feasibility and suffix-capacity checks) to form all surviving simple graphs $F'$ realizing $d$. For each complete graph $F'$, `find_3sds_certified` builds the full adjacency bitmasks of $H = G - ((\{0\} \times M_0) \cup F')$ and returns a triple $(a, b, c)$ verified directly by `is_3sds_exact_13` against the definition of a secure dominating set (dominating all $13$ vertices, and for every $u \notin \{a, b, c\}$, finding $v \in N_H(u) \cap \{a, b, c\}$ such that $(\{a, b, c\} \setminus \{v\}) \cup \{u\}$ dominates all $13$ vertices).

### 4.3 Verification Results and Negative Controls

Running [verify.py](verify.py) under Python 3 with `-u -B -W error` (warnings treated as errors) and both `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` produced byte-identical output in $3\,\mathrm{s}$ each (within the script's 30-second alarm) with exit code `0`:

| Suite | Scope | Profiles | Degree vectors | Certified graphs | Pruned at $D_1$ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 0 | `AST_SELF_AUDIT` (`['ast', 'signal', 'sys']`, 10,049 AST nodes) | — | — | — | — |
| 1 | Base checks, 4 negative controls, $d_0 = 1$ ($r = 8$: 72; $r = 7$: 10,836) | — | — | 10,908 | — |
| 2 | $d_0 = 4$ ($k' = 7$), incl. $\mathrm{dirty} = 4$ cross-check | 25 | 9,631 | 29 | 0 |
| 3 | $d_0 = 3$ ($k' = 8$) | 16 | 22,338 | 2,220 | 55,531 |
| 4 | $d_0 = 2$, $(1, 1, 0, 0)$ ($k' = 9$) | 4 | 10,078 | 57,951 | 422,998 |
| 5 | $d_0 = 5$ cross-check (5b-4hit: 3,584; 5b-3hit: 7,168) | — | — | 10,752 | — |

Suite 1 and Suite 2 additionally execute non-tautological negative controls and cross-checks:
1. $G$ has $66$ edges, $\delta(G) = 10$, $0$ of $\binom{13}{2} = 78$ pairs are SDSs, and $\{1, 4, 7\}$ is a $3$-SDS.
2. Removing the $12$ edges incident to $0$ leaves $0$ of $\binom{13}{3} = 286$ triples as $3$-SDSs (and `find_3sds_certified` returns `None`), while $\{0, 1, 4, 7\}$ is a $4$-SDS.
3. Removing $12$ edges isolating vertex $1$ together with $\{\{0, 2\}, \{0, 3\}\}$ leaves $0$ of $286$ triples as $3$-SDSs (and `find_3sds_certified` returns `None`), whereas restoring $\{0, 3\}$ ($11$ removed edges) admits a certified $3$-SDS.
4. For $K_{13} - e$ ($e = \{1, 2\}$), $0$ of $13$ singletons are SDSs and $\{0, 1\}$ is a $2$-SDS ($\gamma_s(K_{13} - e) = 2$), while removing the $11$ remaining edges of the four disjoint triangles $K_3(P_1) \sqcup K_3(P_2) \sqcup K_3(P_3) \sqcup K_3(P_4)$ recovers $G = K_{1,3,3,3,3}$ ($0$ of $78$ pairs), confirming $C_{11}(K_{13} - e) \ge 1$ and $K_{13} - e \notin \mathcal{S}_{13}^{11}$.
5. `is_3sds_exact_13` rejects $\{1, 4, 7\}$ when vertex $10 \in P_4$ is a fourth-part dead vertex ($F = \{\{0, 1\}, \{1, 10\}, \{4, 10\}, \{7, 10\}\}$) and when $0$ is undominated ($F = \{\{0, 1\}, \{0, 4\}, \{0, 7\}\}$).
6. Disabling `use_sym_core` on the $d_0 = 4, \mathrm{dirty} = 2$ profile $M_0 = \{1, 2, 4, 5\}$ yields $920$ degree vectors, $10$ certified graphs, and $0$ failures (matching the symmetry-reduced run).

Together, Sections 1–4 establish $\gamma_s(G - F) = 3$ for every $F \subseteq E(G)$ with $|F| = 11$, completing the proof of the Theorem. $\blacksquare$

---

## Scope and Non-Claims

- This result disproves Conjecture 2 at order $n = 13$ by exhibiting $K_{1,3,3,3,3} \in \mathcal{S}_{13}^{11} \setminus \Lambda_{13}$. It does **not** disprove Conjecture 1 ($\omega_n = n - 2$) of the same paper, because Proposition 13 is one-directional (as noted in Section 6, item 3, p. 116).
- We do not classify all graphs in $\mathcal{S}_n^{n-2} \setminus \Lambda_n$ or determine whether higher-order members of the family $K_{1, 3, \dots, 3}$ (for $n = 3t + 1 \ge 16$) are also $(n - 2)$-stable.
- This proof relies on exact finite-case enumeration in [verify.py](verify.py) for the residual cases in Section 4; it has not been externally peer-reviewed or formalized in an interactive proof assistant.

See [TARGET.md](TARGET.md) for the bibliographic record and verbatim source statement, and [verify.py](verify.py) for the standalone verification script.
