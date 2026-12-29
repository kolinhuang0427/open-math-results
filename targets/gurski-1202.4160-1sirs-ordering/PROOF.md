# Proof (YES) — Strict Circular-Arc Graph Admitting a 1-SIRS but No 1-SIRS from Listing 1

**Answer:** **YES.** There exists an $8$-vertex, $13$-edge strict circular-arc graph $G$ (with no dominating vertices, no true twins, and no counter vertices in any arc model) such that:
1. $G$ admits a shortest-path strict $1$-interval routing scheme ($1$-SIRS) under the cyclic vertex order $\overrightarrow{L}^\star = (0, 3, 6, 5, 4, 1, 2, 7)$.
2. For **every** circular-arc model of $G$, **every** clique-cycle $(\mathcal{X}, \overrightarrow{C})$ deduced from that arc model via Definition 2.4 (`lcrc`), and **every** choice of $\mathcal{z}, \mathcal{f}$ (and tie-breaking) in Listing 1 (`pseudoLabeling`), the resulting cyclic vertex order $\overrightarrow{L}$ does **not** allow a $1$-SIRS.

---

## 1. The Graph $G$ and Its Strict Circular-Arc Model

Let $G = (V, E)$ on $V = \{0, 1, 2, 3, 4, 5, 6, 7\}$ have the $13$ undirected edges (listed as adjacency lists):

- $N(0) = \{4, 6, 7\}$
- $N(1) = \{2, 4\}$
- $N(2) = \{1, 7\}$
- $N(3) = \{6, 7\}$
- $N(4) = \{0, 1, 5, 6, 7\}$
- $N(5) = \{4, 6\}$
- $N(6) = \{0, 3, 4, 5, 7\}$
- $N(7) = \{0, 2, 3, 4, 6\}$

Note that $\sigma = (1\,2)(3\,5)(4\,7)$ (fixing $0$ and $6$) is an automorphism of $G$. All $8$ closed neighborhoods $N[v]$ are pairwise distinct (so $G$ has no true twins), and $\max_v \deg(v) = 5 < 7$ (so $\operatorname{dom}(G) = \emptyset$).

**Strict circular-arc property.**
- **Circular-arc model** on $\mathbb{R}/6\mathbb{Z}$ (closed arcs $[a, b]$ going clockwise, with gap $\ge \frac{1}{2}$ between every non-adjacent pair):
  $$\begin{aligned}
  \operatorname{arc}(0) &= \bigl[\tfrac{11}{4}, \tfrac{13}{4}\bigr], &
  \operatorname{arc}(1) &= \bigl[\tfrac{19}{4}, \tfrac{1}{4}\bigr], &
  \operatorname{arc}(2) &= \bigl[\tfrac{23}{4}, \tfrac{5}{4}\bigr], &
  \operatorname{arc}(3) &= \bigl[\tfrac{7}{4}, \tfrac{9}{4}\bigr], \\
  \operatorname{arc}(4) &= \bigl[\tfrac{11}{4}, \tfrac{21}{4}\bigr], &
  \operatorname{arc}(5) &= \bigl[\tfrac{15}{4}, \tfrac{17}{4}\bigr], &
  \operatorname{arc}(6) &= \bigl[\tfrac{7}{4}, \tfrac{17}{4}\bigr], &
  \operatorname{arc}(7) &= \bigl[\tfrac{3}{4}, \tfrac{13}{4}\bigr].
  \end{aligned}$$
  Two closed arcs intersect iff their vertices are adjacent in $G$ (all $28$ pairs verified in [verify.py](verify.py), Suite 1).
- **Not an interval graph:** The four vertices $(1, 2, 7, 4)$ induce a $4$-cycle $C_4$ ($12, 27, 74, 41 \in E$, while $17, 24 \notin E$). Since interval graphs are chordal, $G$ is not an interval graph; hence $G$ is a **strict circular-arc graph**.

---

## 2. Explicit $1$-SIRS for $G$

Fix the cyclic vertex order $\overrightarrow{L}^\star = (0, 3, 6, 5, 4, 1, 2, 7)$. The all-pairs shortest-path distance matrix of $G$ is:

| $v \backslash u$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **0** | 0 | 2 | 2 | 2 | 1 | 2 | 1 | 1 |
| **1** | 2 | 0 | 1 | 3 | 1 | 2 | 2 | 2 |
| **2** | 2 | 1 | 0 | 2 | 2 | 3 | 2 | 1 |
| **3** | 2 | 3 | 2 | 0 | 2 | 2 | 1 | 1 |
| **4** | 1 | 1 | 2 | 2 | 0 | 1 | 1 | 1 |
| **5** | 2 | 2 | 3 | 2 | 1 | 0 | 1 | 2 |
| **6** | 1 | 2 | 2 | 1 | 1 | 1 | 0 | 1 |
| **7** | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 0 |

Assign the following single ring-interval $[a, b]_{\overrightarrow{L}^\star}$ to each of the $26$ directed edges $(v, w)$:

- $v = 0$: $(0, 6) \mapsto [3, 5] = \{3, 6, 5\}$, $(0, 4) \mapsto [4, 1] = \{4, 1\}$, $(0, 7) \mapsto [2, 7] = \{2, 7\}$.
- $v = 1$: $(1, 2) \mapsto [2, 7] = \{2, 7\}$, $(1, 4) \mapsto [0, 4] = \{0, 3, 6, 5, 4\}$.
- $v = 2$: $(2, 7) \mapsto [7, 4] = \{7, 0, 3, 6, 5, 4\}$, $(2, 1) \mapsto [1, 1] = \{1\}$.
- $v = 3$: $(3, 6) \mapsto [6, 1] = \{6, 5, 4, 1\}$, $(3, 7) \mapsto [2, 0] = \{2, 7, 0\}$.
- $v = 4$: $(4, 1) \mapsto [1, 2] = \{1, 2\}$, $(4, 7) \mapsto [7, 7] = \{7\}$, $(4, 0) \mapsto [0, 0] = \{0\}$, $(4, 6) \mapsto [3, 6] = \{3, 6\}$, $(4, 5) \mapsto [5, 5] = \{5\}$.
- $v = 5$: $(5, 4) \mapsto [4, 0] = \{4, 1, 2, 7, 0\}$, $(5, 6) \mapsto [3, 6] = \{3, 6\}$.
- $v = 6$: $(6, 5) \mapsto [5, 5] = \{5\}$, $(6, 4) \mapsto [4, 1] = \{4, 1\}$, $(6, 7) \mapsto [2, 7] = \{2, 7\}$, $(6, 0) \mapsto [0, 0] = \{0\}$, $(6, 3) \mapsto [3, 3] = \{3\}$.
- $v = 7$: $(7, 0) \mapsto [0, 0] = \{0\}$, $(7, 3) \mapsto [3, 3] = \{3\}$, $(7, 6) \mapsto [6, 5] = \{6, 5\}$, $(7, 4) \mapsto [4, 1] = \{4, 1\}$, $(7, 2) \mapsto [2, 2] = \{2\}$.

At every vertex $v \in V$, the outgoing intervals are pairwise disjoint, omit $v$, partition $V \setminus \{v\}$, and every vertex $u$ in the interval of $(v, w)$ satisfies $1 + \operatorname{dist}(w, u) = \operatorname{dist}(v, u)$ (i.e., $w \in \operatorname{fe}(v, u)$). Hence $(\overrightarrow{L}^\star, \mathcal{I})$ is a valid $1$-SIRS by Definition 2.10 (`defiIRS`) — and all $56$ ordered pairs route along exact shortest paths ([verify.py](verify.py), Suite 2).

---

## 3. Uniqueness of the Clique-Cycle Across All Arc Models

**Lemma.** *In every circular-arc model $M_G$ of $G$, the clique-cycle $(\mathcal{X}, \overrightarrow{C})$ produced by Definition 2.4 (`lcrc`) consists of the six maximal cliques*
$$M_0 = \{1,2\},\quad M_1 = \{2,7\},\quad M_2 = \{3,6,7\},\quad M_3 = \{0,4,6,7\},\quad M_4 = \{4,5,6\},\quad M_5 = \{1,4\},$$
*in either the cyclic order $\overrightarrow{C}_1 = (M_0, M_1, M_2, M_3, M_4, M_5)$ or its reversal $\overrightarrow{C}_2 = (M_0, M_5, M_4, M_3, M_2, M_1)$. Neither clique-cycle contains any counter vertices.*

*Proof.* First, the $6$ sets $M_0, \dots, M_5$ are all the maximal cliques of $G$ (exhaustively checked over all $2^8 - 1$ nonempty subsets in [verify.py](verify.py), Suite 3). Let $M_G$ be any circular-arc model of $G$ on a circle $S^1$.

1. **All six $M_i$ lie in $\mathcal{Y}$ (and hence in $\mathcal{X}$).** Since $12 \in E$, there exists a point $p_{12} \in \operatorname{arc}(1) \cap \operatorname{arc}(2)$. Because $N(1) \cap N(2) = \emptyset$, no vertex outside $\{1, 2\}$ contains $p_{12}$, so the clique at $p_{12}$ is $M_0 = \{1, 2\}$. Likewise, $N(2) \cap N(7) = \emptyset$ and $N(1) \cap N(4) = \emptyset$ force $M_1 = \{2, 7\}$ and $M_5 = \{1, 4\}$ to appear as point-cliques in $\mathcal{Y}$. Cutting $S^1$ at $p_{12}$ turns the remaining six arcs $\{0, 3, 4, 5, 6, 7\}$ into ordinary intervals on $\mathbb{R}$ forming an interval model of $G - \{1, 2\}$. By Helly's theorem on $\mathbb{R}$, every maximal clique of $G - \{1, 2\}$ — namely $M_2 = \{3, 6, 7\}$, $M_3 = \{0, 4, 6, 7\}$, and $M_4 = \{4, 5, 6\}$ — has a common point in $S^1 \setminus \{p_{12}\}$ and therefore belongs to $\mathcal{Y}$. Since $M_0, \dots, M_5$ are all inclusion-maximal cliques of $G$, none of them is deleted by Definition 2.4, and every other clique in $\mathcal{Y}$ is a proper subset of one of $M_0, \dots, M_5$ and is deleted; duplicates are removed, leaving exactly the set $\{M_0, \dots, M_5\}$. Note also that $\{4, 7\}$ is the only edge of $G$ with $N[4] \cup N[7] = V$, yet neither $\operatorname{arc}(4)$ nor $\operatorname{arc}(7)$ contains $p_{12}$, so no two adjacent arcs can jointly cover $S^1$ in any arc model of $G$ (hence no clique $M_i$ can appear in two disconnected regions of $S^1$, and every vertex's cliques form a single contiguous ring-interval in $(\mathcal{X}, \overrightarrow{C})$).

2. **Unique cyclic order up to reversal.** In any valid clique-cycle, the cliques containing each vertex $v \in V$ form a contiguous ring-interval:
   - Vertex $1$ appears only in $\{M_0, M_5\}$ and vertex $2$ only in $\{M_0, M_1\}$, so the $6$-cycle contains the path $M_5 - M_0 - M_1$, and the remaining three cliques $\{M_2, M_3, M_4\}$ occupy the three slots $x - y - z$ between $M_1$ and $M_5$ ($M_0 - M_1 - x - y - z - M_5 - M_0$).
   - Vertex $7$ appears only in $\{M_1, M_2, M_3\}$. Since $M_0$ is already one neighbor of $M_1$ and $M_0 \notin \{M_1, M_2, M_3\}$, contiguity of $\{M_1, M_2, M_3\}$ forces $\{x, y\} = \{M_2, M_3\}$, hence $z = M_4$.
   - Symmetrically, vertex $4$ appears only in $\{M_3, M_4, M_5\}$. Since $M_0$ is already one neighbor of $M_5$ and $M_0 \notin \{M_3, M_4, M_5\}$, contiguity of $\{M_3, M_4, M_5\}$ forces $\{y, z\} = \{M_3, M_4\}$. Combined with $z = M_4$, this forces $y = M_3$ and $x = M_2$, yielding the unique linear order $M_1 - M_2 - M_3 - M_4 - M_5$ (in which the remaining vertex clique sets — $6 \in \{M_2, M_3, M_4\}$ and the singletons $0 \in \{M_3\}, 3 \in \{M_2\}, 5 \in \{M_4\}$ — are also contiguous; confirmed exhaustively over all $5! = 120$ cyclic orders in [verify.py](verify.py), Suite 3).

   Thus $(\mathcal{X}, \overrightarrow{C})$ is either $\overrightarrow{C}_1 = (M_0, M_1, M_2, M_3, M_4, M_5)$ or its reversal $\overrightarrow{C}_2 = (M_0, M_5, M_4, M_3, M_2, M_1)$. Neither contains any pair of counter vertices (no two non-dominating intervals jointly cover all $6$ cliques). $\square$

---

## 4. Failure of Listing 1 (`pseudoLabeling`) on Every Output Order

Since $\operatorname{dom}(G) = \emptyset$, line 1 of Listing 1 is vacuous. Line 2 ($\mathcal{f}$) chooses only the starting clique of the traversal, which leaves the returned cyclic permutation $\overrightarrow{L}$ unchanged.

**Case 1: $\overrightarrow{C}_1 = (M_0, M_1, M_2, M_3, M_4, M_5)$.**
The left and right cliques $(\operatorname{lc}(v), \operatorname{rc}(v))$ are:
- $0$: $(M_3, M_3)$ (length $0$);
- $1$: $(M_5, M_0)$ (length $1$);
- $2$: $(M_0, M_1)$ (length $1$);
- $3$: $(M_2, M_2)$ (length $0$);
- $4$: $(M_3, M_5)$ (length $2$);
- $5$: $(M_4, M_4)$ (length $0$);
- $6$: $(M_2, M_4)$ (length $2$);
- $7$: $(M_1, M_3)$ (length $2$).

Within each left-clique bucket, the right-clique spans are strictly distinct (no ties occur):
$$M_0: [2],\quad M_1: [7],\quad M_2: [3, 6],\quad M_3: [0, 4],\quad M_4: [5],\quad M_5: [1].$$
Hence Listing 1 deterministically outputs the unique cyclic vertex order
$$\overrightarrow{L}_1 = (2, 7, 3, 6, 0, 4, 5, 1).$$

**Failure at vertex $v = 6$ in $\overrightarrow{L}_1$.** Starting right after $6$, the remaining vertices in cyclic order are
$$(0, 4, 5, 1, 2, 7, 3).$$
By the distance matrix above, $N(6) = \{0, 3, 4, 5, 7\}$, while the two non-neighbors $1$ and $2$ satisfy $\operatorname{dist}(6, 1) = \operatorname{dist}(6, 2) = 2$ with **unique** first vertices:
$$\operatorname{fe}(6, 1) = N(6) \cap N(1) = \{4\}, \qquad \operatorname{fe}(6, 2) = N(6) \cap N(2) = \{7\}.$$
Any valid $1$-SIRS labeling at $v = 6$ under $\overrightarrow{L}_1$ must assign:
- a single ring-interval $I_{(6, 4)}$ omitting $6$ and containing both $4$ and $1$; since $4, 5, 1$ appear in that order in $(0, 4, 5, 1, 2, 7, 3)$, $I_{(6, 4)}$ must contain $5$;
- yet $5 \in N(6)$ has unique first vertex $\operatorname{fe}(6, 5) = \{5\}$, so $5$ must lie in $I_{(6, 5)}$, contradicting disjointness of $I_{(6, 4)}$ and $I_{(6, 5)}$.

(Vertex $v = 5$ also fails independently: after $5$ the order is $(1, 2, 7, 3, 6, 0, 4)$, and $\operatorname{fe}(5, 1) = \{4\}$ forces $I_{(5, 4)}$ to contain either $6$ or $5$ — both impossible, since $6 \in N(5)$ and $5$ is forbidden!)

**Case 2: $\overrightarrow{C}_2 = (M_0, M_5, M_4, M_3, M_2, M_1)$.**
Listing 1 deterministically outputs
$$\overrightarrow{L}_2 = (1, 4, 5, 6, 0, 7, 3, 2).$$
This is precisely $\sigma(\overrightarrow{L}_1)$ under the graph automorphism $\sigma = (1\,2)(3\,5)(4\,7)$ (which fixes $0$ and $6$ and maps $\overrightarrow{C}_1$ to $\overrightarrow{C}_2$). Hence $\overrightarrow{L}_2$ fails at $v = 6$ (after $6$: $(0, 7, 3, 2, 1, 4, 5)$, with $2$ separated from $7 = \operatorname{fe}(6, 2)$ by the neighbor $3$ on one side and by $6$ on the other) and at $v = 3 = \sigma(5)$.

(Equivalently, every clique-cycle of every arc model of $G$ produces either $\overrightarrow{L}_1$ or $\overrightarrow{L}_2$, and neither admits a $1$-SIRS.) All claims are verified independently in zero-float exact arithmetic by [verify.py](verify.py) (`ALL SUITES PASS`). $\blacksquare$
