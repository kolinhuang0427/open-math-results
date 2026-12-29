# Proof: Optimal Cograph Decomposition Number of $Q_{2k}$ Equals $k$

This document proves Conjecture `conj:k-part2` from Hellmuth and Wieseke, *On Symbolic Ultrametrics, Cotree Representations, and Cograph Edge Decompositions and Partitions* (`arXiv:1501.03931v2:L723–728`, repeated verbatim in `arXiv:1509.05069v1:L1399–1404`, *COCOON 2015* / *J. Comb. Optim.* 36(2):591–616, 2018), along with its immediate corollary `conj:k-part1` (`L733–735` / `L1409–1416`).

> **Conjecture `conj:k-part2`:** Let $k \in \mathbb{N}$ and $k > 1$. Then the $2k$-cube has no cograph $k-1$-decomposition, i.e., the proposed $k$-partition of the hypercube $Q_{2k}$ in Example `ex:hq` is also optimal.

See [TARGET.md](TARGET.md) for verbatim definitions and [verify.py](verify.py) for exact-arithmetic verification.

---

## Theorem

**Theorem 1.** *Let $d \ge 1$ be an integer, and let $Q_d = (V, E)$ be the $d$-dimensional hypercube (vertex set $\{0,1\}^d$, two vertices adjacent iff they differ in exactly one coordinate). Then every spanning cograph subgraph $H = (V, F)$ of $Q_d$ satisfies $|F| \le |V| = 2^d$, with equality if and only if every connected component of $H$ is isomorphic to $C_4 \cong K_{2,2}$.*

**Corollary 2 (Settles `conj:k-part2`).** *For every integer $d \ge 1$, every cograph $r$-decomposition (not necessarily disjoint) of $Q_d$ satisfies $r \ge \lceil d/2 \rceil$. In particular, for every integer $k \ge 1$ (and hence all $k > 1$):*
1. *$Q_{2k}$ admits no cograph $(k-1)$-decomposition (indeed, no cograph cover of size $\le k-1$).*
2. *The $Q_2$-layer $k$-partition $\Pi = \{E_1, \dots, E_k\}$ of $Q_{2k}$ is an optimal cograph $k$-decomposition (and $k$-partition), so the optimal cograph decomposition number of $Q_{2k}$ is exactly $k$.*
3. *Every optimal cograph $k$-decomposition of $Q_{2k}$ is necessarily a $k$-partition in which each subgraph $(V, E_i)$ is a disjoint union of $2^{2k-2}$ copies of $C_4$.*

**Corollary 3 (`conj:k-part1`).** *For every $k \in \mathbb{N}$, there exists a graph whose optimal cograph decomposition number equals $k$ (namely $Q_{2k}$ for $k \ge 1$, and any edgeless graph $(V, \emptyset)$ for $k = 0$ if $0 \in \mathbb{N}$). (Note: unboundedness of bipartite $P_4$-free partition/cover numbers was also proved independently by Block et al., ITC 2021.)*

---

## Proof of Theorem 1

Recall that a simple graph $H$ is a **cograph** if and only if it contains no induced path on $4$ vertices ($P_4$).

**Claim 1 ($Q_d$ is bipartite).** Partition $V = \{0,1\}^d$ into $A := \{x \in V : \sum_{j=1}^d x_j \equiv 0 \pmod 2\}$ and $B := \{x \in V : \sum_{j=1}^d x_j \equiv 1 \pmod 2\}$. Every edge of $Q_d$ flips exactly one coordinate, changing the parity of the coordinate sum by $1$, so every edge connects a vertex in $A$ to a vertex in $B$.

**Claim 2 ($Q_d$ is $K_{2,3}$-free).** Suppose for contradiction that $Q_d$ contains a subgraph isomorphic to $K_{2,3}$, i.e., two distinct vertices $u, v \in V$ having three distinct common neighbors $w_1, w_2, w_3 \in V$. Let $D := \{j \in \{1, \dots, d\} : u_j \neq v_j\}$ be the set of coordinates on which $u$ and $v$ differ. Since $u \neq v$, $|D| \ge 1$. Since $u$ and $v$ share a neighbor $w_1$, the triangle inequality for Hamming distance gives $|D| = d_H(u, v) \le d_H(u, w_1) + d_H(w_1, v) = 2$; by Claim 1 ($u$ and $v$ lie in the same bipartition class), $|D|$ is even, so $|D| = 2$. Write $D = \{i, j\}$ with $i \neq j$.

Now let $w \in V$ be any common neighbor of $u$ and $v$. If $w_t \neq u_t$ for some $t \notin \{i, j\}$, then since $d_H(u, w) = 1$, $w$ must agree with $u$ on all coordinates other than $t$, and in particular on $i$ and $j$; hence $w$ differs from $v$ on all three coordinates $t, i, j$, giving $d_H(v, w) = 3 \neq 1$, a contradiction. Therefore $w$ agrees with $u$ (and $v$) on every coordinate outside $\{i, j\}$. Since $d_H(u, w) = 1$, $w$ differs from $u$ in exactly one coordinate of $\{i, j\}$, leaving at most $2$ possible choices for $w$. This contradicts the existence of three distinct common neighbors $w_1, w_2, w_3$.

**Claim 3 (Connected bipartite $P_4$-free graphs are complete bipartite).** Let $C$ be any connected component of a spanning cograph subgraph $H = (V, F)$ of $Q_d$. Since $C$ is a subgraph of $Q_d$, it is bipartite by Claim 1; write its bipartition as $(X, Y)$. If $|V(C)| = 1$, then $C \cong K_1$ and $|E(C)| = 0 < 1 = |V(C)|$. Otherwise both $X$ and $Y$ are nonempty.

We show that every $x \in X$ is adjacent in $C$ to every $y \in Y$. Suppose for contradiction that $x \in X$ and $y \in Y$ satisfy $\{x, y\} \notin E(C)$. Since $C$ is connected, choose a shortest path $v_0, v_1, \dots, v_\ell$ in $C$ with $v_0 = x$ and $v_\ell = y$. Because $\{x, y\} \notin E(C)$, we have $\ell \ge 2$; because $C$ is bipartite with $x \in X$ and $y \in Y$, $\ell$ is odd, so $\ell \ge 3$. Consider the four distinct vertices $v_0, v_1, v_2, v_3$. The edges $\{v_0, v_1\}, \{v_1, v_2\}, \{v_2, v_3\}$ belong to $E(C)$. None of $\{v_0, v_2\}, \{v_1, v_3\}, \{v_0, v_3\}$ belongs to $E(C)$, since any such chord would produce a strictly shorter path from $v_0$ to $v_\ell$. Thus $\{v_0, v_1, v_2, v_3\}$ induces a $P_4$ in $C$, and therefore also in $H$ (as $C$ is a connected component of $H$), contradicting that $H$ is a cograph. Hence $C \cong K_{a, b}$ with $a = |X| \ge 1$ and $b = |Y| \ge 1$.

**Conclusion of Theorem 1.** Without loss of generality let $1 \le a \le b$ for a component $C \cong K_{a, b}$ with $|V(C)| \ge 2$. By Claim 2, $C$ cannot contain $K_{2, 3}$, so we cannot have $a \ge 2$ and $b \ge 3$. The only possibilities are:
- $C \cong K_1$: $|E(C)| = 0 < 1 = |V(C)|$;
- $a = 1, b \ge 1$ (a star $K_{1, b}$): $|E(C)| = b < b + 1 = |V(C)|$;
- $a = 2, b = 2$ ($K_{2, 2} \cong C_4$): $|E(C)| = 4 = |V(C)|$.

In every case $|E(C)| \le |V(C)|$, with equality if and only if $C \cong C_4$. Summing over all connected components $C$ of $H$ yields
$$
|F| = \sum_C |E(C)| \le \sum_C |V(C)| = |V| = 2^d,
$$
with equality if and only if every connected component of $H$ is isomorphic to $C_4$. $\square$

---

## Proof of Corollary 2

Let $\Pi = \{E_1, \dots, E_r\}$ be any cograph $r$-decomposition of $Q_d$. Then $E = \bigcup_{i=1}^r E_i$ and each $(V, E_i)$ is a cograph subgraph of $Q_d$. Since $Q_d$ is $d$-regular on $2^d$ vertices, $|E(Q_d)| = \frac{d \cdot 2^d}{2} = d \cdot 2^{d-1}$. By Theorem 1,
$$
d \cdot 2^{d-1} = |E(Q_d)| = \left|\bigcup_{i=1}^r E_i\right| \le \sum_{i=1}^r |E_i| \le r \cdot 2^d.
$$
Dividing by $2^d > 0$ gives $r \ge d/2$, and since $r$ is an integer, $r \ge \lceil d/2 \rceil$.

Setting $d = 2k$ ($k \ge 1$) yields $r \ge k$, proving that $Q_{2k}$ has no cograph $(k-1)$-decomposition.

For the matching upper bound, pair the $2k$ coordinates of $\{0,1\}^{2k}$ into $k$ disjoint pairs $P_i = \{2i-1, 2i\}$ ($1 \le i \le k$). For each $i \in \{1, \dots, k\}$, let $E_i$ be the set of all edges of $Q_{2k}$ that flip a coordinate in $P_i$. Clearly $E_1, \dots, E_k$ are pairwise disjoint and partition $E(Q_{2k})$. For fixed $i$, fixing the $2k - 2$ coordinates outside $P_i$ defines a connected component of $(V, E_i)$ on the $4$ vertices obtained by varying the two coordinates in $P_i$, which is isomorphic to $Q_2 \cong C_4 \cong K_{2,2}$; there are $2^{2k-2}$ such disjoint components. Since $C_4$ is $P_4$-free (every $4$-vertex subgraph of $C_4$ is $C_4$ itself, having $4 \neq 3$ edges), each $(V, E_i)$ is a cograph. Hence $\Pi = \{E_1, \dots, E_k\}$ is a cograph $k$-partition (and thus a cograph $k$-decomposition) of $Q_{2k}$, and is optimal.

Finally, if $\{E_1, \dots, E_k\}$ is any cograph $k$-decomposition of $Q_{2k}$, then all inequalities in
$$
k \cdot 2^{2k} = |E(Q_{2k})| = \left|\bigcup_{i=1}^k E_i\right| \le \sum_{i=1}^k |E_i| \le k \cdot 2^{2k}
$$
must be equalities. The first equality forces $E_1, \dots, E_k$ to be pairwise disjoint (a $k$-partition), and the second forces $|E_i| = 2^{2k}$ for every $i$, so by the equality case of Theorem 1 every connected component of each $(V, E_i)$ is isomorphic to $C_4$ (yielding $2^{2k-2}$ disjoint $4$-cycles per class). $\square$

---

## Proof of Corollary 3

For $k \ge 1$, Corollary 2 shows that $Q_{2k}$ has an optimal cograph $k$-decomposition (and no cograph $r$-decomposition for any $r < k$). For $k = 0$ (if $0 \in \mathbb{N}$), any edgeless graph $(V, \emptyset)$ is decomposed by $\Pi = \emptyset$ of size $0$. $\square$

---

## Verification

See [verify.py](verify.py) (zero-float exact integer arithmetic only):
1. Exhaustively verifies bipartiteness, degree regularity, edge count $d \cdot 2^{d-1}$, and $K_{2,3}$-freeness (every distinct pair has $0$ or $2$ common neighbors) for $Q_d$, $d \in \{2, 3, 4, 5, 6\}$.
2. Constructs the exact $Q_2$-layer $k$-partition of $Q_{2k}$ for $k \in \{1, 2, 3, 4\}$ ($Q_2, Q_4, Q_6, Q_8$), confirming pairwise disjointness, full coverage, $|E_i| = 2^{2k}$, and that every connected component is isomorphic to $C_4$ (and hence $P_4$-free).
3. Exhaustively checks all $2^{12} = 4096$ spanning subgraphs of $Q_3$, verifying every cograph subgraph has $|F| \le 8$ and every component in $\{K_1, K_{1,b}, C_4\}$ (equality iff all $C_4$), plus $200$ deterministic greedy maximal cograph subgraphs of $Q_4$ and $100$ of $Q_6$.
4. Checks negative controls (induced $P_4$, $K_{2,3}$ pair with $3$ common neighbors, non-bipartite $K_3$).
