# Proof: Two Internally Vertex-Disjoint Monochromatic $s$-$t$ Paths of Different Colors in Planar Graphs Are in $\mathrm{P}$

We resolve **Problem 4** of Gourvès, Lyra, Martinhon, and Monnot (*Discrete Math. Theor. Comput. Sci.* **14:2**, 2012, p. 72): given a simple planar $c$-edge-colored graph $G^c = (V, E)$ ($n = |V|$, $m = |E| \le 3n - 6$, $c \ge 2$) and distinct vertices $s, t \in V$, deciding whether there exist two internally vertex-disjoint monochromatic $s$-$t$ paths of distinct colors — and outputting them if so — can be done in deterministic polynomial time ($O(n^9)$ on a word RAM after compressing the at most $m \le 3n - 6$ active colors).

*(Remark on alternative readings: If internal vertex-disjointness were not required, or if only edge-disjointness were required, the problem would be trivially solvable in linear time because distinct colors are automatically edge-disjoint, so one merely checks via BFS whether at least two colors contain an $s$-$t$ path.)*

---

## 1. Reduction to Two Colors and a Connected Interior Component

First compress the colors actually occurring on edges of $G^c$ to $\{1, \dots, c'\}$ with $c' \le m \le 3n - 6$ (in $O(m \log m)$ color comparisons, hence polynomial in input bit-length even if $c$ is exponentially large).

1. **Direct edge $st$.** If $st \in E(G^c)$ has color $i_0$, then the length-$1$ path $(s, t)$ has no internal vertices and is therefore internally vertex-disjoint from every simple $s$-$t$ path of any color $j \neq i_0$. Thus a solution exists iff some color $j \neq i_0$ connects $s$ to $t$ in $(V, E_j(G^c))$, which we test by BFS over each color incident to $s$ in $O(n + m)$ time.
2. **Color-pair enumeration.** Assume now $st \notin E(G^c)$. Let $C_{st}$ be the set of colors having at least one edge incident to $s$ and at least one edge incident to $t$. For each unordered pair $\{i, j\} \subseteq C_{st}$ with $i < j$, set $G_1 = (V, E_i(G^c))$, $G_2 = (V, E_j(G^c))$, and $G_{12} = (V, E_i(G^c) \cup E_j(G^c))$. Clearly a solution exists in $G^c$ iff for some $\{i, j\} \subseteq C_{st}$ there exist internally vertex-disjoint simple $s$-$t$ paths $P_1 \subseteq G_1$ and $P_2 \subseteq G_2$. Note that $G_{12}$ is a simple planar graph with $E(G_1) \cap E(G_2) = \emptyset$ and $st \notin E(G_{12})$.
3. **Component decomposition of $G_{12} - \{s, t\}$.** Compute the connected components $K_1, \dots, K_r$ of $G_{12} - \{s, t\}$ in $O(n)$ time. For each component $K_a$ and each color $\alpha \in \{1, 2\}$, test via BFS whether $s$ and $t$ are connected in $G_\alpha[V(K_a) \cup \{s, t\}]$.
   - If there exist distinct indices $a \neq b$ such that $K_a$ supports a color-$1$ $s$-$t$ path and $K_b$ supports a color-$2$ $s$-$t$ path, output those two paths immediately (they are internally vertex-disjoint).
   - Otherwise, every solution $(P_1, P_2)$ has both $P_1 \setminus \{s, t\}$ and $P_2 \setminus \{s, t\}$ contained in the **same** component $K_a$. We test each component $K = K_a$ supporting both colors separately on the induced planar subgraph $H_K = G_{12}[V(K) \cup \{s, t\}]$, and fix a combinatorial planar embedding (rotation system) of $H_K$ on the sphere $S^2$ in $O(|V(H_K)|)$ time (Hopcroft–Tarjan 1974). Note that since $H_K$ is connected and embedded on $S^2$, every face boundary of $H_K$ is a single closed facial walk, and $K = H_K - \{s, t\}$ is connected (so every face of $K$ is homeomorphic to an open disk). If $\deg_{H_K}(s) < 2$ or $\deg_{H_K}(t) < 2$, no solution exists in $H_K$.

*(Embedding independence: Existence of internally vertex-disjoint paths $P_1 \subseteq G_1$ and $P_2 \subseteq G_2$ is a purely graph-theoretic property, independent of which planar embedding of $H_K$ is chosen.)*

---

## 2. Topological Lemmas

### Lemma 1 (Leftmost Path Lemma)

Let $\mathbb{D}$ be a closed topological disk whose boundary circle $\partial \mathbb{D} = \lambda \cup \rho$ is partitioned into two internally disjoint simple arcs $\lambda$ (left) and $\rho$ (right) connecting distinct boundary points $p, q \in \partial \mathbb{D}$, oriented from $p$ to $q$ so that $\mathbb{D}$ lies to the right of $\lambda$ and to the left of $\rho$. Let $H$ be a finite plane graph embedded in $\mathbb{D}$ such that $H \cap \partial \mathbb{D} = \{p, q\}$ (or, more generally, $p$ and $q$ lie on the outer face of $H$ with the arc $\lambda$ joining designated corners of $p$ and $q$ on that face, and $H \subset \mathbb{D}$ with $\lambda \setminus \{p, q\}$ and $\rho \setminus \{p, q\}$ disjoint from $H$).

For any simple $p$-$q$ path $P$ in $H$, the simple closed curve $P \cup \lambda$ divides $\mathbb{D}$ (by the Jordan–Schoenflies theorem) into a closed left disk $\overline{L}(P)$ (bounded by $\lambda \cup P$) and a closed right disk $\overline{R}(P)$ (bounded by $P \cup \rho$), intersecting precisely along $P$. Set $L(P) = \overline{L}(P) \setminus P$ and $R(P) = \overline{R}(P) \setminus P$.

Suppose $H$ contains at least one simple $p$-$q$ path. Let $H'$ be the connected component of $H$ containing $p$ and $q$, let $F_L$ be the face of $H' \cup \{\lambda\}$ incident to the right side of $\lambda$ (inside $\mathbb{D}$), let $W$ be the walk in $H'$ from $p$ to $q$ obtained by removing the edge $\lambda$ from the closed facial walk of $F_L$, and let $Q$ be the simple $p$-$q$ path obtained by repeatedly deleting closed subwalks between the first and last occurrence of any repeated vertex in $W$. Then:

1. $Q$ can be computed in $O(|V(H)| + |E(H)|)$ time from the rotation system of $H$.
2. For **every** simple $p$-$q$ path $P$ in $H$, we have $Q \subseteq \overline{L}(P)$, $\overline{L}(Q) \subseteq \overline{L}(P)$, and $R(P) \subseteq R(Q)$.
3. If $M \supseteq H$ is a finite plane graph embedded in $\mathbb{D}$ with $M \cap (\lambda \cup \rho) = \{p, q\}$, and $Q_1, Q_2$ are two distinct simple $p$-$q$ paths in $M$ with $\overline{L}(Q_1) \subseteq \overline{L}(Q_2)$, then the set of open faces of $M$ contained in $L(Q_1)$ is a **strict subset** of the set of open faces of $M$ contained in $L(Q_2)$.

**Proof.**
1. Restrict to the component $H'$ of $p$ by BFS. Since $H'$ contains a $p$-$q$ path, $\lambda$ lies in a cycle of $H' \cup \{\lambda\}$ and is therefore not a bridge, so the facial walk of $F_L$ traverses $\lambda$ once (from $q$ to $p$). Removing $\lambda$ yields a walk $W$ from $p$ to $q$ in $H'$ of length at most $2|E(H')|$ (found by starting at $p$, taking the first edge clockwise from $\lambda$, and at every vertex entered along $e_{\mathrm{in}}$ taking the next edge clockwise from $e_{\mathrm{in}}$). Recording the last index of each vertex in $W$ and jumping from the first occurrence of $v$ to $\mathrm{last}[v] + 1$ produces a simple $p$-$q$ path $Q$ with $V(Q) \subseteq V(W)$ and $E(Q) \subseteq E(W)$ in linear time.
2. Since $P \subseteq H$ is connected and contains $p$, we have $P \subseteq H'$. Hence the open face $F_L$ is a connected subset of $\mathbb{D} \setminus (H' \cup \lambda) \subseteq \mathbb{D} \setminus (P \cup \lambda) = (L(P) \setminus \lambda) \sqcup R(P)$, a disjoint union of two open sets in $\mathbb{D}$. Because $\lambda \setminus \{p, q\} \subset \partial F_L$ and a small neighborhood of $\lambda \setminus \{p, q\}$ inside $\mathbb{D} \setminus \lambda$ lies entirely in $L(P) \setminus \lambda$, the connected set $F_L$ intersects $L(P) \setminus \lambda$ and therefore satisfies $F_L \subseteq L(P)$. Taking closures yields $Q \subseteq W \subseteq \partial F_L \subseteq \overline{F_L} \subseteq \overline{L}(P)$. Next, since $Q \subseteq \overline{L}(P)$, the connected set $R(P) = \mathbb{D} \setminus \overline{L}(P)$ is disjoint from $Q$, so $R(P) \subseteq L(Q) \sqcup R(Q)$. Since $\rho \setminus \{p, q\} \subseteq R(P) \cap R(Q)$, connectedness gives $R(P) \subseteq R(Q)$, and taking complements in $\mathbb{D}$ yields $\overline{L}(Q) = \mathbb{D} \setminus R(Q) \subseteq \mathbb{D} \setminus R(P) = \overline{L}(P)$.
3. Since $\overline{L}(Q_1) \subseteq \overline{L}(Q_2)$, any open face $f$ of $M$ contained in $L(Q_1)$ is disjoint from $Q_2 \subseteq M$ and satisfies $f \subseteq L(Q_1) \subseteq \overline{L}(Q_2)$, hence $f \subseteq \overline{L}(Q_2) \setminus Q_2 = L(Q_2)$. For strictness, since $Q_1 \neq Q_2$ are distinct simple $p$-$q$ paths, there exists an edge $e \in E(Q_2) \setminus E(Q_1)$ (if $E(Q_2) \subseteq E(Q_1)$, equality of simple $p$-$q$ paths forces $Q_1 = Q_2$). Its open interior $e^\circ$ is disjoint from $Q_1$ and lies in $\partial R(Q_2) \subseteq \overline{R(Q_2)} \subseteq \overline{R(Q_1)} = R(Q_1) \cup Q_1$, so $e^\circ \subseteq R(Q_1)$. Let $f_L$ be the open face of $M$ lying on the left side of $e$ (as $Q_2$ is directed $p \to q$), so $f_L \subseteq L(Q_2)$ and $e^\circ \subseteq \partial f_L$. Because $R(Q_1)$ is open in $\mathbb{D}$ and contains $e^\circ$, we have $f_L \cap R(Q_1) \neq \emptyset$. Since $f_L$ is connected and disjoint from $Q_1 \subseteq M$, this forces $f_L \subseteq R(Q_1)$, so $f_L \not\subseteq L(Q_1)$ while $f_L \subseteq L(Q_2)$. $\square$

*(Remark: In `Case B` below, a simple path $P$ in the universal cover may touch vertices on the left/right edges of the closed rectangle $[-n, n+2] \times [0, 1]$; we simply enlarge $\mathbb{D}$ by a tiny open collar around $[-n, n+2] \times [0, 1]$ touching the graph only at the single start vertex $p$ on the bottom boundary and end vertex $q$ on the top boundary, so $M \cap (\lambda \cup \rho) = \{p, q\}$ holds literally.)*

### Lemma 2 (Same-Face Equivalence)

Let $H_K$ be a connected simple plane graph on $S^2$ with distinct non-adjacent vertices $s, t$ such that $K = H_K - \{s, t\}$ is connected. Let $F_s$ and $F_t$ be the unique open faces of $K$ containing $s$ and $t$, respectively. If $F_s = F_t$, then $s$ and $t$ lie on the boundary of a common face of $H_K$.

**Proof.**
Set $F = F_s = F_t$. Since $K$ is connected on $S^2$, $F$ is homeomorphic to an open disk; compactifying $F$ by its cyclic facial walk produces a closed disk $\overline{D}$ whose boundary $\partial \overline{D}$ receives the attachment points of all edges (spokes) joining $s$ or $t$ to $K$ (with distinct occurrences of a cut vertex along the facial walk mapped to distinct points of $\partial \overline{D}$). Because $st \notin E(H_K)$, the closed star of $s$ inside $\overline{D}$ consists of $s$ and non-crossing arcs to $\partial \overline{D}$, dividing the open disk $D$ into connected open sectors $S_1, \dots, S_d$ (for $d = \deg_{H_K}(s) = 1$, the single slit disk $D \setminus \overline{e_s}$). Every sector $S_i$ is homeomorphic to an open disk and has $s$ on the open boundary arc $\partial S_i \setminus \partial \overline{D}$.

The vertex $t$ lies in a unique sector $S_i$. By planarity, no spoke of $t$ meets the closed star of $s$ inside $D$, so all spokes of $t$ lie inside $S_i$ (meeting $\partial S_i$ only at points of $\partial S_i \cap \partial \overline{D}$). Therefore the spokes of $t$ partition $S_i$ into open sub-sectors $T_1, \dots, T_{d'}$, which are faces of $H_K$. Every sub-sector $T_j$ contains $t$ on its boundary, and the unique sub-sector $T_j$ whose boundary contains the open arc $\partial S_i \setminus \partial \overline{D}$ (which contains $s$ and is untouched by all spokes of $t$) is a face of $H_K$ incident to both $s$ and $t$. $\square$

### Lemma 3 (Universal-Cover Strip Separation)

Let $\mathcal{S} = \mathbb{R} \times [0, 1]$ with deck translation $T(x, y) = (x + 1, y)$. For any simple arc $\alpha \subset \mathcal{S}$ meeting $\mathbb{R} \times \{0\}$ only at its start point $(a_0, 0)$ and $\mathbb{R} \times \{1\}$ only at its end point $(a_1, 1)$, $\alpha$ separates $\mathcal{S}$ into two closed half-strips $\overline{L}(\alpha)$ (containing $(-\infty, a_0) \times \{0\}$) and $\overline{R}(\alpha)$ (containing $(a_0, +\infty) \times \{0\}$) intersecting only along $\alpha$; write $L(\alpha) = \overline{L}(\alpha) \setminus \alpha$ and $R(\alpha) = \overline{R}(\alpha) \setminus \alpha$.

Let $P_1, P_2$ be two such simple arcs with start points $(u_0, 0), (v_0, 0)$ satisfying $u_0 < v_0 < u_0 + 1$ and end points $(u'_1, 1), (v'_1, 1)$ satisfying $u'_1 < v'_1 < u'_1 + 1$. Then:

$$P_1 \cap P_2 = \emptyset \text{ and } P_1 \cap T^{-1}(P_2) = \emptyset \iff \forall j \in \mathbb{Z}:\; \overline{L}(T^j(P_1)) \subset L(T^j(P_2)) \text{ and } \overline{L}(T^j(P_2)) \subset L(T^{j+1}(P_1)).$$

In particular, whenever $P_1 \cap P_2 = \emptyset$ and $P_1 \cap T^{-1}(P_2) = \emptyset$, the doubly infinite family $\{T^j(P_1), T^j(P_2) : j \in \mathbb{Z}\}$ is pairwise disjoint in $\mathcal{S}$.

**Proof.**
($\Leftarrow$) Immediate, since $T^j(P_1) \subset \overline{L}(T^j(P_1)) \subset L(T^j(P_2))$ and $T^{j-1}(P_2) \subset \overline{L}(T^{j-1}(P_2)) \subset L(T^j(P_1))$.

($\Rightarrow$) Assume $P_1 \cap P_2 = \emptyset$ and $P_1 \cap T^{-1}(P_2) = \emptyset$. Since $P_1$ is connected, disjoint from $P_2$, and starts at $(u_0, 0) \in L(P_2)$ (as $u_0 < v_0$), we have $P_1 \subset L(P_2)$. Thus $R(P_2) = \mathcal{S} \setminus \overline{L}(P_2)$ is a connected subset of $\mathcal{S} \setminus P_1$ containing $(v_0, +\infty) \times \{0\} \subset R(P_1)$, so $R(P_2) \subseteq R(P_1)$, hence $\overline{L}(P_1) \subseteq \overline{L}(P_2)$. Moreover, $P_2$ is connected, disjoint from $P_1$, and starts at $(v_0, 0) \in R(P_1)$, so $P_2 \subset R(P_1) = \mathcal{S} \setminus \overline{L}(P_1)$, giving the strict inclusion $\overline{L}(P_1) \subset L(P_2)$.

Similarly, since $P_1$ is connected, disjoint from $T^{-1}(P_2)$, and starts at $(u_0, 0) \in R(T^{-1}(P_2))$ (as $v_0 - 1 < u_0$), we have $P_1 \subset R(T^{-1}(P_2))$. Thus $L(T^{-1}(P_2))$ is a connected subset of $\mathcal{S} \setminus P_1$ containing $(-\infty, v_0 - 1) \times \{0\} \subset L(P_1)$, so $L(T^{-1}(P_2)) \subseteq L(P_1)$. Moreover, $T^{-1}(P_2)$ is connected, disjoint from $P_1$, and starts at $(v_0 - 1, 0) \in L(P_1)$, so $T^{-1}(P_2) \subset L(P_1)$, giving the strict inclusion $\overline{L}(T^{-1}(P_2)) \subset L(P_1)$. Applying the orientation-preserving homeomorphism $T^j$ (which maps $L(\alpha)$ to $L(T^j(\alpha))$) gives both inclusions for all $j \in \mathbb{Z}$. The resulting strictly nested chain $\cdots \subset L(T^{-1}(P_2)) \subset \overline{L}(T^{-1}(P_2)) \subset L(P_1) \subset \overline{L}(P_1) \subset L(P_2) \subset \cdots$ ensures all curves $\{T^j(P_1), T^j(P_2)\}_{j \in \mathbb{Z}}$ are pairwise disjoint. $\square$

---

## 3. Case A: $s$ and $t$ Share a Face of $H_K$

Suppose $s$ and $t$ lie on the boundary of a common face $F$ of $H_K$. Fix one corner of $s$ and one corner of $t$ on $\partial F$, and insert a simple curve $\gamma$ strictly inside $F$ connecting those two corners. View $S^2$ cut along a tiny open slit around $\gamma$ as a closed disk $\mathbb{D}$ with boundary arcs $\lambda$ (left of $\gamma$, directed $s \to t$) and $\rho$ (right of $\gamma$, directed $s \to t$), so $H_K \subset \mathbb{D}$ with $H_K \cap (\lambda \setminus \{s, t\}) = H_K \cap (\rho \setminus \{s, t\}) = \emptyset$.

**Algorithm for Case A.** For both choices $(c_L, c_R) \in \{(1, 2), (2, 1)\}$:
1. Restrict to the color-$c_L$ subgraph $H_{c_L} = (V(H_K), E(H_K) \cap E(G_{c_L}))$. If $s$ and $t$ are disconnected in $H_{c_L}$, continue.
2. Apply Lemma 1 to $H_{c_L}$ with arc $\lambda$ inserted at the designated corners of $s$ and $t$ to obtain the leftmost simple $s$-$t$ path $Q_1 \subseteq H_{c_L}$ in $O(|V(H_K)|)$ time.
3. Test via BFS whether $s$ and $t$ are connected in $H_{c_R} - (V(Q_1) \setminus \{s, t\})$. If so, let $Q_2$ be the resulting simple color-$c_R$ $s$-$t$ path and return $(Q_1, Q_2)$ (reordering so color $1$ comes first).

If neither choice succeeds, report NO for $H_K$.

**Correctness of Case A.** Soundness is immediate from Step 3. For completeness, suppose $(P_1^*, P_2^*)$ is a pair of internally vertex-disjoint simple $s$-$t$ paths in $H_K$ with $P_1^* \subseteq G_1$ and $P_2^* \subseteq G_2$. In $\mathbb{D}$, $P_1^*$ splits $\mathbb{D}$ into $\overline{L}(P_1^*)$ and $\overline{R}(P_1^*)$. Since $P_2^* \setminus \{s, t\}$ is connected and disjoint from $P_1^*$, either $P_2^* \setminus \{s, t\} \subseteq R(P_1^*)$ or $P_2^* \setminus \{s, t\} \subseteq L(P_1^*)$.
- If $P_2^* \setminus \{s, t\} \subseteq R(P_1^*)$, then for $(c_L, c_R) = (1, 2)$, Lemma 1(2) guarantees $Q_1 \subseteq \overline{L}(P_1^*)$. Since $R(P_1^*) = \mathbb{D} \setminus \overline{L}(P_1^*)$, we have $V(Q_1) \cap (V(P_2^*) \setminus \{s, t\}) = \emptyset$, so $P_2^*$ survives deletion of $V(Q_1) \setminus \{s, t\}$ and Step 3 succeeds.
- If $P_2^* \setminus \{s, t\} \subseteq L(P_1^*)$, then $P_1^* \setminus \{s, t\} \subseteq R(P_2^*)$ (since $\rho \setminus \{s, t\} \subset R(P_1^*)$ is disjoint from $P_2^*$, so $R(P_1^*) \subseteq R(P_2^*)$), and symmetrically $(c_L, c_R) = (2, 1)$ succeeds.

Runtime per component $H_K$ in Case A: $O(|V(H_K)|)$.

---

## 4. Case B: $s$ and $t$ Do Not Share a Face of $H_K$

By Lemma 2, $s$ and $t$ lie in **distinct** open faces $F_s \neq F_t$ of the connected plane graph $K = H_K - \{s, t\}$, and $\deg_{H_K}(s) \ge 2$, $\deg_{H_K}(t) \ge 2$. Write $n_K = |V(H_K)| \le n$.

### 4.1 Annular Construction and Universal Cover

Subdivide each edge $s w_i$ ($0 \le i < d_s$, in counterclockwise order around $s$ in $H_K$) with a new vertex $p_i$ inside $F_s$, and link $p_0, p_1, \dots, p_{d_s-1}, p_0$ into a cycle $C_s$ (a $2$-cycle of two parallel edges if $d_s = 2$) bounding a disk face $D_s$ where $s$ sat. Similarly subdivide each edge $t w'_j$ ($0 \le j < d_t$, in counterclockwise order around $t$) with a new vertex $q_j$ inside $F_t$, linked into a cycle $C_t$ bounding a disk face $D_t \neq D_s$. Delete $s$ and $t$. Give each spoke $p_i w_i$ the color of $s w_i$, each spoke $q_j w'_j$ the color of $t w'_j$, and edges of $C_s, C_t$ the boundary color $0$.

This produces a connected plane graph $M$ embedded in the closed annulus $\mathcal{A} = S^2 \setminus (\mathrm{int}(D_s) \cup \mathrm{int}(D_t))$ with boundary circles $C_s, C_t$ and $|V(M)| = |V(K)| + d_s + d_t \le 3n_K - 6$. Note that $D_s$ and $D_t$ are vertex-disjoint (hence edge-disjoint) faces of $M$. Removing $\overline{D_s} \cup \overline{D_t}$ and the finite vertex set $V(M)$ from $S^2$ leaves a path-connected open manifold, so the dual graph $M^* - \{D_s, D_t\}$ contains a shortest (hence simple) path
$$f_0 \xrightarrow{\;e_1^*\;} f_1 \xrightarrow{\;e_2^*\;} \cdots \xrightarrow{\;e_r^*\;} f_r$$
from a face $f_0$ sharing an edge $e_s \in E(C_s)$ with $D_s$ to a face $f_r$ sharing an edge $e_t \in E(C_t)$ with $D_t$. Let $\gamma$ be the corresponding simple arc in $\mathcal{A}$ from an interior point of $e_s$ to an interior point of $e_t$, crossing each edge of $\Gamma = \{e_1, \dots, e_r\}$ exactly once (and containing no edge of $C_s$ or $C_t$).

Orient $e_s = (a_s, b_s)$ with $D_s$ on its left, $e_t = (a_t, b_t)$ with $D_t$ on its left, and each $e_\ell = (x_\ell, y_\ell)$ with $f_{\ell-1}$ on its left. Cutting $\mathcal{A}$ along $\gamma$ yields the fundamental sheet $S_0 = [0, 1] \times [0, 1]$ with $\gamma$ running up the vertical boundaries $\{0\} \times [0, 1]$ and $\{1\} \times [0, 1]$:
- The bottom edge $[0, 1) \times \{0\}$ lists $C_s$ starting at $a_s$ and stepping clockwise around $D_s$ (keeping $D_s$ on the right), defining an ordering $\mathrm{pos}_s : V(C_s) \to \{0, \dots, d_s - 1\}$.
- The top edge $[0, 1) \times \{1\}$ lists $C_t$ starting at $b_t$ and stepping counterclockwise around $D_t$ (keeping $D_t$ on the left), defining an ordering $\mathrm{pos}_t : V(C_t) \to \{0, \dots, d_t - 1\}$.
- Gluing copies $T^j(S_0)$ for $j \in \mathbb{Z}$ yields the infinite strip universal cover $\widetilde{M} \subset \mathcal{S} = \mathbb{R} \times [0, 1]$ with vertex set $V(M) \times \mathbb{Z}$: every edge $e \notin \Gamma$ lifts to $((u, j), (v, j))$, and every edge $e_\ell = (x_\ell, y_\ell) \in \Gamma$ lifts to $((y_\ell, j), (x_\ell, j + 1))$ (crossing $\gamma$ from left to right increments the sheet index by $+1$). Each lifted vertex $(v, j)$ inherits the exact cyclic rotation system of $v$ in $M$.

Let $\widetilde{G}_1, \widetilde{G}_2$ be the subgraphs of $\widetilde{M}$ consisting of all lifted edges of color $1$ and color $2$, respectively (dropping all boundary edges of $C_s, C_t$).

### 4.2 Finite Window and Alternating Leftmost-Path Algorithm

Fix any 4-tuple of boundary spokes $(p_u, p_v, q_{u'}, q_{v'})$ with $p_u w_u, q_{u'} w'_{u'}$ colored $1$, $p_v w_v, q_{v'} w'_{v'}$ colored $2$, and $w_u \neq w_v$, $w'_{u'} \neq w'_{v'}$, $w_u \neq w'_{v'}$, $w_v \neq w'_{u'}$ (allowing $w_u = w'_{u'}$ or $w_v = w'_{v'}$, which correspond to length-$2$ paths through $K$). Set:
- $u_0 = (p_u, 0)$, and $v_0 = (p_v, \delta_p)$ where $\delta_p = 0$ if $\mathrm{pos}_s(p_v) > \mathrm{pos}_s(p_u)$ and $\delta_p = 1$ otherwise (so $x(u_0) < x(v_0) < x(u_0) + 1$).
- For each integer winding shift $k \in \{-(n_K - 1), \dots, n_K - 1\}$, set $u'_k = (q_{u'}, k)$ and $v'_k = (q_{v'}, k + \delta_q)$ where $\delta_q = 0$ if $\mathrm{pos}_t(q_{v'}) > \mathrm{pos}_t(q_{u'})$ and $\delta_q = 1$ otherwise (so $x(u'_k) < x(v'_k) < x(u'_k) + 1$).

Let $W = \{-n_K, \dots, n_K + 1\}$, and let $\widetilde{M}_W$ (with color subgraphs $\widetilde{G}_{1, W}, \widetilde{G}_{2, W}$) be the induced subgraph of $\widetilde{M}$ on vertices $V(M) \times W$, embedded in the closed rectangle $S_W = [-n_K, n_K + 2] \times [0, 1]$ (enlarged by a tiny collar to a disk $\mathbb{D}_W$ as in Lemma 1). Note that every $p_i$ and $q_j$ has degree $1$ in $\widetilde{G}_{1,W} \cup \widetilde{G}_{2,W}$, so the leftmost path between any bottom vertex and any top vertex in any subgraph is canonically defined via Lemma 1.

**Fixed-point loop for $(p_u, p_v, q_{u'}, q_{v'}, k)$:**
1. Compute $P_1^{(0)} := \mathrm{Leftmost}(\widetilde{G}_{1, W}, u_0, u'_k)$. If none exists, continue to next tuple.
2. Compute $P_2^{(0)} := \mathrm{Leftmost}(\widetilde{G}_{2, W} - V(P_1^{(0)}), v_0, v'_k)$. If none exists, continue.
3. For $t = 0, 1, 2, \dots$:
   - Let $B_1 = \{w \in V(\widetilde{M}_W) : T(w) \in V(P_2^{(t)})\}$. Compute $P_1^{(t+1)} := \mathrm{Leftmost}(\widetilde{G}_{1, W} - B_1, u_0, u'_k)$. If none exists, break (continue to next tuple).
   - Compute $P_2^{(t+1)} := \mathrm{Leftmost}(\widetilde{G}_{2, W} - V(P_1^{(t+1)}), v_0, v'_k)$. If none exists, break.
   - If $P_1^{(t+1)} = P_1^{(t)}$ and $P_2^{(t+1)} = P_2^{(t)}$, **return YES** together with the projections of $P_1^{(t)}$ and $P_2^{(t)}$ (replacing $p_u, q_{u'}$ and $p_v, q_{v'}$ by $s, t$).

If no tuple and shift $k$ returns YES, report NO for $H_K$.

---

## 5. Correctness and Polynomial-Time Analysis of Case B

### Theorem 1

The algorithm of Sections 1, 3, and 4 is correct (sound and complete) and runs in deterministic polynomial time $O(n^9)$ on a word RAM after indexing the active colors (hence polynomial in the input bit-length).

**Proof.**

**1. Soundness.** Suppose the fixed-point loop terminates at iteration $t$ with $P_1 = P_1^{(t)} = P_1^{(t+1)}$ and $P_2 = P_2^{(t)} = P_2^{(t+1)}$. Then $P_1 \subseteq \widetilde{G}_{1, W}$ is a simple path from $u_0$ to $u'_k$ with $V(P_1) \cap V(T^{-1}(P_2)) = \emptyset$, and $P_2 \subseteq \widetilde{G}_{2, W}$ is a simple path from $v_0$ to $v'_k$ with $V(P_2) \cap V(P_1) = \emptyset$. Both meet $\mathbb{R} \times \{0\}$ and $\mathbb{R} \times \{1\}$ only at their endpoints (all intermediate vertices lie in $V(K) \times \mathbb{Z}$). Because $\widetilde{M}$ is embedded without edge crossings in $\mathcal{S}$, vertex-disjointness implies curve disjointness $P_1 \cap P_2 = \emptyset$ and $P_1 \cap T^{-1}(P_2) = \emptyset$ in $\mathcal{S}$. By Lemma 3, all translates $\{T^j(P_1), T^j(P_2) : j \in \mathbb{Z}\}$ are pairwise disjoint in $\mathcal{S}$. Hence the projections of $P_1$ and $P_2$ to $M$ visit no repeated vertex (they are simple) and share no vertex (they are vertex-disjoint). Replacing $p_u, q_{u'}$ and $p_v, q_{v'}$ with $s, t$ yields two internally vertex-disjoint simple monochromatic $s$-$t$ paths in $H_K$ of colors $1$ and $2$.

**2. Completeness.** Suppose $H_K$ admits two internally vertex-disjoint simple paths $R_1^* \subseteq G_1$ and $R_2^* \subseteq G_2$ from $s$ to $t$. Replacing $s, t$ by the unique boundary vertices $p_u, q_{u'}$ and $p_v, q_{v'}$ corresponding to the first and last edges of $R_1^*$ and $R_2^*$ produces two vertex-disjoint simple paths $Q_1^*, Q_2^*$ in $M$ (avoiding $C_s, C_t$).

Since $Q_1^*$ has at most $|V(K)| - 1$ edges inside $K$ plus two spokes, $|E(Q_1^*)| \le |V(K)| + 1 = n_K - 1$. Because $\gamma$ crosses each edge of $M$ at most once, lifting $Q_1^*$ starting at $u_0 = (p_u, 0)$ yields a simple arc $P_1^* \subseteq \widetilde{G}_1$ whose vertices all lie in sheets $[-(n_K - 1), n_K - 1] \subset W$, ending at $(q_{u'}, k)$ for some $k \in \{-(n_K - 1), \dots, n_K - 1\}$.

Similarly, lifting $Q_2^*$ starting at $v_0 = (p_v, \delta_p)$ (with $\delta_p \in \{0, 1\}$) yields a simple arc $P_2^* \subseteq \widetilde{G}_2$ with $|E(Q_2^*)| \le n_K - 1$, so all its vertices lie in sheets $[-(n_K - 1), n_K] \subset W$. Because $Q_1^*$ and $Q_2^*$ are vertex-disjoint in $\mathcal{A}$, the lift $P_2^*$ is disjoint from $P_1^*$ and from $T(P_1^*)$ in $\mathcal{S}$. Since $x(u_0) < x(v_0) < x(u_0) + 1$, connectedness forces $P_2^*$ to lie strictly between $P_1^*$ and $T(P_1^*)$, so its endpoint on $\mathbb{R} \times \{1\}$ lies strictly between $x(q_{u'}, k)$ and $x(q_{u'}, k + 1)$. The unique lift of $q_{v'}$ in that open interval is precisely $v'_k = (q_{v'}, k + \delta_q)$. By disjointness of $Q_1^*$ and $Q_2^*$, we also have $P_1^* \cap T^{-1}(P_2^*) = \emptyset$, so Lemma 3 gives:
$$\overline{L}_{\mathcal{S}}(T^{-1}(P_2^*)) \subset L_{\mathcal{S}}(P_1^*) \quad \text{and} \quad \overline{L}_{\mathcal{S}}(P_1^*) \subset L_{\mathcal{S}}(P_2^*).$$

Now consider the iteration for this tuple $(p_u, p_v, q_{u'}, q_{v'}, k)$. We observe that for any two simple arcs $A, B \subset \mathbb{D}_W$ connecting the same bottom and top endpoints, $\overline{L}_{\mathbb{D}_W}(A) \subseteq \overline{L}_{\mathbb{D}_W}(B)$ is equivalent to $\overline{L}_{\mathcal{S}}(A) \subseteq \overline{L}_{\mathcal{S}}(B)$ (since both lie in $S_W$, the complementary right regions agree in $S_W$ and the outer unbounded right half-strip of $\mathcal{S}$ lies in both $R_{\mathcal{S}}(A)$ and $R_{\mathcal{S}}(B)$).

We prove by induction on $t \ge 0$ that $P_1^{(t)}$ and $P_2^{(t)}$ exist and satisfy:
$$\overline{L}_{\mathcal{S}}(P_1^{(t)}) \subseteq \overline{L}_{\mathcal{S}}(P_1^*) \qquad \text{and} \qquad \overline{L}_{\mathcal{S}}(P_2^{(t)}) \subseteq \overline{L}_{\mathcal{S}}(P_2^*).$$
- *Base case $t = 0$:* Since $P_1^* \subseteq \widetilde{G}_{1, W}$, Lemma 1(2) guarantees $P_1^{(0)}$ exists and $\overline{L}_{\mathcal{S}}(P_1^{(0)}) \subseteq \overline{L}_{\mathcal{S}}(P_1^*)$. Consequently $P_2^* \subset R_{\mathcal{S}}(P_1^*) \subseteq R_{\mathcal{S}}(P_1^{(0)})$, so $P_2^*$ avoids $V(P_1^{(0)})$ and survives in $\widetilde{G}_{2, W} - V(P_1^{(0)})$. By Lemma 1(2), $P_2^{(0)}$ exists and $\overline{L}_{\mathcal{S}}(P_2^{(0)}) \subseteq \overline{L}_{\mathcal{S}}(P_2^*)$.
- *Inductive step $t \to t + 1$:* From $\overline{L}_{\mathcal{S}}(P_2^{(t)}) \subseteq \overline{L}_{\mathcal{S}}(P_2^*)$, shifting by $T^{-1}$ gives $\overline{L}_{\mathcal{S}}(T^{-1}(P_2^{(t)})) \subseteq \overline{L}_{\mathcal{S}}(T^{-1}(P_2^*))$. Thus $P_1^* \subset R_{\mathcal{S}}(T^{-1}(P_2^*)) \subseteq R_{\mathcal{S}}(T^{-1}(P_2^{(t)}))$, so $P_1^*$ avoids $B_1 = V(T^{-1}(P_2^{(t)})) \cap V(\widetilde{M}_W)$ and survives in $\widetilde{G}_{1, W} - B_1$. By Lemma 1(2), $P_1^{(t+1)}$ exists and $\overline{L}_{\mathcal{S}}(P_1^{(t+1)}) \subseteq \overline{L}_{\mathcal{S}}(P_1^*)$. Repeating the base-case argument shows $P_2^*$ avoids $V(P_1^{(t+1)})$, so $P_2^{(t+1)}$ exists and $\overline{L}_{\mathcal{S}}(P_2^{(t+1)}) \subseteq \overline{L}_{\mathcal{S}}(P_2^*)$.

Hence the loop can never fail on the true tuple and shift $k$.

**3. Monotonicity and Termination (for *every* tuple and shift, YES or NO).**
Whenever the loop reaches iteration $t + 1$ without breaking, we prove by induction on $t \ge 0$:
$$\overline{L}_{\mathbb{D}_W}(P_1^{(t)}) \subseteq \overline{L}_{\mathbb{D}_W}(P_1^{(t+1)}) \qquad \text{and} \qquad \overline{L}_{\mathbb{D}_W}(P_2^{(t)}) \subseteq \overline{L}_{\mathbb{D}_W}(P_2^{(t+1)}).$$
- *Base $t = 0$:* Since $P_1^{(1)}$ is a simple $u_0$-$u'_k$ path in $\widetilde{G}_{1, W}$, Lemma 1(2) applied to $P_1^{(0)}$ gives $\overline{L}_{\mathbb{D}_W}(P_1^{(0)}) \subseteq \overline{L}_{\mathbb{D}_W}(P_1^{(1)})$, hence $R_{\mathcal{S}}(P_1^{(1)}) \subseteq R_{\mathcal{S}}(P_1^{(0)})$. Because $P_2^{(1)}$ avoids $V(P_1^{(1)})$ and starts at $v_0 \in R_{\mathcal{S}}(P_1^{(1)})$, it lies in $R_{\mathcal{S}}(P_1^{(1)}) \subseteq R_{\mathcal{S}}(P_1^{(0)})$ and therefore avoids $V(P_1^{(0)})$. Lemma 1(2) applied to $P_2^{(0)}$ yields $\overline{L}_{\mathbb{D}_W}(P_2^{(0)}) \subseteq \overline{L}_{\mathbb{D}_W}(P_2^{(1)})$.
- *Step $t - 1 \to t$:* From $\overline{L}_{\mathcal{S}}(P_2^{(t-1)}) \subseteq \overline{L}_{\mathcal{S}}(P_2^{(t)})$, shifting by $T^{-1}$ gives $R_{\mathcal{S}}(T^{-1}(P_2^{(t)})) \subseteq R_{\mathcal{S}}(T^{-1}(P_2^{(t-1)}))$. Since $P_1^{(t+1)}$ starts at $u_0 \in R_{\mathcal{S}}(T^{-1}(P_2^{(t)}))$ and avoids $V(T^{-1}(P_2^{(t)}))$, it lies in $R_{\mathcal{S}}(T^{-1}(P_2^{(t)})) \subseteq R_{\mathcal{S}}(T^{-1}(P_2^{(t-1)}))$ and thus survives in $\widetilde{G}_{1, W} - B_1^{(t-1)}$. Lemma 1(2) gives $\overline{L}_{\mathbb{D}_W}(P_1^{(t)}) \subseteq \overline{L}_{\mathbb{D}_W}(P_1^{(t+1)})$. Then identically as in the base case, $P_2^{(t+1)}$ avoids $V(P_1^{(t)})$, so Lemma 1(2) gives $\overline{L}_{\mathbb{D}_W}(P_2^{(t)}) \subseteq \overline{L}_{\mathbb{D}_W}(P_2^{(t+1)})$.

By Lemma 1(3), letting $\phi(P)$ denote the number of open faces of $\widetilde{M}_W$ inside $L_{\mathbb{D}_W}(P)$, each non-terminating iteration strictly increases $\phi(P_1^{(t)}) + \phi(P_2^{(t)})$. Since $0 \le \phi(P_i^{(t)}) \le |F(\widetilde{M}_W)|$, the loop terminates after at most $2|F(\widetilde{M}_W)| + 1$ iterations (either returning YES at a fixed point or breaking with NO). Together with completeness, the algorithm returns YES on the true tuple and shift $k$.

**4. Running Time.**
- Active color compression takes $O(m \log m)$ comparisons ($m \le 3n - 6$).
- The direct-edge check takes $O(n)$ time.
- There are at most $\binom{|C_{st}|}{2} = O(n^2)$ unordered color pairs $\{i, j\}$; for each, embedding $G_{12}$, decomposing $G_{12} - \{s, t\}$, and running Case A takes $O(n)$ time (total $O(n^3)$).
- For Case B, each vertex of $N(s)$ and $N(t)$ lies in at most one component $K$, and choosing an unordered pair $\{u, v\} \subseteq N(s)$ determines the unordered color pair $\{c(su), c(sv)\}$. Hence the total number of 4-tuples $(p_u, p_v, q_{u'}, q_{v'})$ summed over **all** color pairs $\{i, j\}$ and **all** shared components $K$ is at most $\binom{\deg(s)}{2} \deg(t)^2 = O(n^4)$.
- There are $2n_K - 1 = O(n)$ shifts $k$.
- For each component $K$, $|V(M)| \le 3n_K - 6 = O(n)$ and $|E(M)| = O(n)$ (at most $3|V(M)| - 6$ plus at most $2$ parallel edges if $d_s = 2$ or $d_t = 2$). The window $W$ contains $2n_K + 2$ sheets, so $|V(\widetilde{M}_W)|, |E(\widetilde{M}_W)|, |F(\widetilde{M}_W)| = O(n^2)$ (by Euler's formula).
- Each iteration of the fixed-point loop performs two BFS/leftmost-path computations and a path-equality check in $O(n^2)$ time, over at most $O(n^2)$ iterations, taking $O(n^4)$ time per tuple-shift pair.
- Multiplying yields total worst-case time $O(n^4 \cdot n \cdot n^4) = O(n^9)$ (and constructing each $\widetilde{M}_W$ once per component $H_K$ takes $O(n^2)$ time per pair/component). $\square$

---

## 6. Note on Extensions

1. If planar multigraphs are permitted, parallel edges between $s$ and $t$ of two distinct colors immediately give a YES answer, and parallel edges inside $G_1$ or $G_2$ preserve every step of Lemmas 1–3 and Theorem 1 unchanged (after deleting same-color parallel duplicates).
2. In the problem statement, $c$ may be part of the input; because a planar simple graph has $m \le 3n - 6$, at most $m$ colors ever appear, so the algorithm is strongly polynomial in $n$ regardless of $c$.
