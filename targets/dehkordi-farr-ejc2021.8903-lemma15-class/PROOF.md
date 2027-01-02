# Complete Classification of Simple Graphs in the Lemma 15 Class

This note proves that the class $\mathcal{L}$ of finite simple graphs satisfying the hypotheses of Lemma 15 in Hooman R. Dehkordi and Graham Farr, *"On the strong Hanani-Tutte Theorem"*, *The Electronic Journal of Combinatorics* **28**(1) (2021), #P1.43 (`doi:10.37236/8903`, CC BY 4.0), consists of **exactly six** graphs up to isomorphism, answering the open question in §6 (p. 15) in the affirmative.

## 1. Precise Definitions and Main Theorem

All graphs below are finite, simple, and undirected, with $n = |V(G)|$. A *two-vertex-avoiding cycle* in $G$ is a (simple, undirected) cycle with $n - 2$ vertices (VoR p. 10 prints `"|V(G)-2|"`). For an edge $e = xy \in E(G)$ and a vertex $v \in V(G) \setminus \{x, y\}$, let:

- $C(e - v)$ be the set of all $(n - 2)$-cycles in $G$ that contain the edge $e$ and do not contain the vertex $v$;
- $E(v - e) = \{vw \in E(G) : w \notin \{x, y\}\}$ be the set of all edges incident with $v$ that are vertex-disjoint from $e$.

Note that $|E(v - e)| = \deg_G(v) - |N_G(v) \cap \{x, y\}|$, and that in a simple graph a cycle of length $n - 2$ is determined by its undirected edge set (equivalently, its cyclic vertex ordering up to rotation and reversal).

**Definition ($\mathcal{L}$).** A finite simple graph $G$ belongs to $\mathcal{L}$ if:
1. *(Girth condition)* $G$ contains a cycle of length $n - 2$, and contains no cycle of length strictly less than $n - 2$ (i.e., $\mathrm{girth}(G) = n - 2$); and
2. *(Parity condition)* For every edge $e \in E(G)$ and every vertex $v \in V(G)$ not an endpoint of $e$,
   $$|E(v - e)| \equiv |C(e - v)| \pmod 2.$$

*(Remark on multigraphs.)* The paper works exclusively with simple graphs (§1–§6 invoke Kuratowski's theorem, $K_5$, $K_{3,3}$, $K_1 \cup K_4$, $K_1 \cup K_{2,3}$, and $K_{1,1,3}$, with no mention of multigraphs, parallel edges, or self-loops). If parallel edges were allowed, any $2$-cycle would force $\mathrm{girth}(G) = 2$ and hence $n = 4$; for completeness, $98$ labeled loopless multigraphs on $4$ vertices with edge multiplicities in $\{0, 1, 2\}$ and maximum multiplicity $2$ satisfy the parity condition (for example, $C_2 \cup K_2$: one pair of parallel edges on $\{0, 1\}$ together with a vertex-disjoint single edge joining $\{2, 3\}$, where every pair $(e, v)$ yields $(|E(v - e)|, |C(e - v)|) \in \{(1, 1), (2, 0)\}$). The theorem below classifies finite simple graphs only.

**Theorem 1.** Up to isomorphism,
$$\mathcal{L} = \{\, K_3 \cup K_2,\; K_1 \cup K_4,\; K_{1,1,3},\; K_5,\; K_1 \cup K_{2,3},\; K_{3,3} \,\}.$$
Moreover, for every drawing $D$ of $G \in \mathcal{L}$ in the plane, the invariant parity of $\phi(D) + \chi(D)$ (Lemma 15) is:
- **odd** ($1 \pmod 2$) for $K_1 \cup K_4$, $K_{1,1,3}$, $K_5$, $K_1 \cup K_{2,3}$, and $K_{3,3}$;
- **even** ($0 \pmod 2$) for $K_3 \cup K_2$.

In particular, in answer to §6 (p. 15), there **are** non-trivial finite simple graphs in $\mathcal{L}$ other than $K_1 \cup K_4$, $K_1 \cup K_{2,3}$, and $K_{1,1,3}$: both Kuratowski graphs $K_5$ and $K_{3,3}$ are connected, non-planar members of $\mathcal{L}$ with odd $\phi + \chi$ parity (while $K_3 \cup K_2$ is disconnected, planar, and has even parity $\phi + \chi = 0$). Note that $K_1 \cup K_4$ is a subgraph of $K_5$ (obtained by deleting the four edges incident with one vertex) and $K_1 \cup K_{2,3}$ is a subgraph of $K_{3,3}$ (obtained by deleting the three edges incident with one vertex), so neither $K_5$ nor $K_{3,3}$ is a new forbidden minor for non-separating planar graphs. Lemma 15 directly yields $\phi(D) + \chi(D) \equiv 1 \pmod 2$ for every drawing $D$ of $K_5$ or $K_{3,3}$; moreover, since $|E(v - e)| = |C(e - v)| = 2$ are individually even for every valid pair $(e, v)$ in $K_5$ and $K_{3,3}$, the Reidemeister-move argument in the proof of Lemma 15 shows that $\chi(D) \equiv 1 \pmod 2$ and $\phi(D) \equiv 0 \pmod 2$ separately for every drawing $D$, recovering Hanani's theorem together with even separating-cycle parity.

## 2. Proof of Theorem 1

Let $G \in \mathcal{L}$ have $n = |V(G)|$ vertices.

### Case $n \le 4$: Empty

Every cycle in a simple graph has at least $3$ vertices. Since $G$ contains a cycle of length $n - 2$, we must have $n - 2 \ge 3$, so $n \ge 5$.

For $n \ge 5$, relabel the vertices of $G$ so that $C = (v_0, v_1, \dots, v_{n-3})$ is a fixed $(n - 2)$-cycle in $G$ (with indices read modulo $n - 2$), and let $\{a, b\} = V(G) \setminus V(C)$ be the two remaining vertices.

### Case $n = 5$: Exactly $\{K_3 \cup K_2,\; K_1 \cup K_4,\; K_{1,1,3},\; K_5\}$

Here $C = (v_0, v_1, v_2)$ is a triangle, so the girth condition $n - 2 = 3$ is automatic for every simple supergraph of $C$ on $5$ vertices. For any edge $e = xy$ and vertex $v \notin \{x, y\}$, the set $C(e - v)$ consists of the triangles through $e$ and a vertex in $V(G) \setminus \{x, y, v\}$, so
$$|C(xy - v)| = |N_G(x) \cap N_G(y) \setminus \{v\}|.$$
Set $d_a = |N_G(a) \cap V(C)|$ and $d_b = |N_G(b) \cap V(C)|$. By swapping $a$ and $b$ if necessary, assume $d_a \ge d_b$.

**Subcase 5a: $ab \notin E(G)$.**
For each $i \in \{0, 1, 2\}$, apply the parity condition to $e = v_i v_{i+1}$ and $v = a$. Since $ab \notin E(G)$, we have $E(a - e) \subseteq \{a v_{i+2}\}$, so $|E(a - e)| = \mathbf{1}[v_{i+2} \in N_G(a)]$. Meanwhile, $V(G) \setminus \{v_i, v_{i+1}, a\} = \{v_{i+2}, b\}$ and $v_{i+2} \in N_G(v_i) \cap N_G(v_{i+1})$, so $|C(e - a)| = 1 + \mathbf{1}[v_i, v_{i+1} \in N_G(b)]$. Thus, for all $i \in \{0, 1, 2\}$,
$$\mathbf{1}[v_{i+2} \in N_G(a)] \equiv 1 + \mathbf{1}[v_i, v_{i+1} \in N_G(b)] \pmod 2,$$
and symmetrically with $a$ and $b$ exchanged. Note that both sides lie in $\{0, 1\}$ (for the right-hand side taken modulo $2$), so $\mathbf{1}[v_{i+2} \in N_G(a)] = 1 - \mathbf{1}[v_i, v_{i+1} \in N_G(b)]$.

- If $d_b = 0$: then $\mathbf{1}[v_i, v_{i+1} \in N_G(b)] = 0$ for all $i$, forcing $d_a = 3$. This gives $K_1 \cup K_4$.
- If $d_b = 1$: say $N_G(b) = \{v_0\}$. Then $\mathbf{1}[v_i, v_{i+1} \in N_G(b)] = 0$ for all $i$, forcing $d_a = 3$. Now take $e = v_1 v_2$ and $v = b$: then $E(b - e) = \{b v_0\}$ has size $1$, while $C(e - b) = \{(v_1, v_2, v_0), (v_1, v_2, a)\}$ has size $2$, contradicting $1 \equiv 2 \pmod 2$.
- If $d_b = 2$: say $N_G(b) = \{v_0, v_1\}$. Then only $i = 0$ has $v_i, v_{i+1} \in N_G(b)$, forcing $N_G(a) = \{v_0, v_1\}$. This gives $K_{1,1,3}$ (with parts $\{v_0\}, \{v_1\}, \{v_2, a, b\}$).
- If $d_b = 3$: then $v_i, v_{i+1} \in N_G(b)$ for all $i$, forcing $d_a = 0$, contradicting $d_a \ge d_b$.

**Subcase 5b: $ab \in E(G)$.**
Again apply the parity condition to $e = v_i v_{i+1}$ and $v = a$. Now $ab \in E(a - e)$, so $|E(a - e)| = 1 + \mathbf{1}[v_{i+2} \in N_G(a)]$, while still $|C(e - a)| = 1 + \mathbf{1}[v_i, v_{i+1} \in N_G(b)]$. Therefore, for all $i \in \{0, 1, 2\}$,
$$\mathbf{1}[v_{i+2} \in N_G(a)] = \mathbf{1}[v_i, v_{i+1} \in N_G(b)],$$
and symmetrically with $a$ and $b$ exchanged. Thus $d_a$ equals the number of $2$-element subsets of $N_G(b) \cap V(C)$, namely $\binom{d_b}{2}$, and $d_b = \binom{d_a}{2}$. Since $d_a, d_b \in \{0, 1, 2, 3\}$ and $d_a \ge d_b$:

- $d_b = 0 \implies d_a = 0$: gives $K_3 \cup K_2$.
- $d_b = 1 \implies d_a = 0$: contradicts $d_a \ge d_b$.
- $d_b = 2 \implies d_a = 1$: contradicts $d_a \ge d_b$.
- $d_b = 3 \implies d_a = 3$: gives $K_5$.

This exhausts all possibilities for $n = 5$ (and matches exhaustive enumeration of all $2^7 = 128$ labeled supergraphs of $C_3$ on $5$ vertices).

### Case $n = 6$: Exactly $\{K_1 \cup K_{2,3},\; K_{3,3}\}$

Here $C = (v_0, v_1, v_2, v_3)$ is a $4$-cycle, so the girth condition $n - 2 = 4$ says precisely that $G$ is **triangle-free**. Consequently:
- $C$ has no chords ($v_0 v_2, v_1 v_3 \notin E(G)$);
- each of $N_G(a) \cap V(C)$ and $N_G(b) \cap V(C)$ is an independent set of $C$, hence either $\emptyset$, a singleton, or one of the opposite pairs $\{v_0, v_2\}$ and $\{v_1, v_3\}$;
- if $ab \in E(G)$, then $N_G(a) \cap N_G(b) \cap V(C) = \emptyset$.

Assume without loss of generality that $|N_G(a) \cap V(C)| \ge |N_G(b) \cap V(C)|$. Up to dihedral symmetry of $C$, there are thirteen candidate cases:

**Subcase 6a: $ab \notin E(G)$.**
1. $|N_G(a) \cap V(C)| \le 1$ and $|N_G(b) \cap V(C)| \le 1$: neither $a$ nor $b$ lies on any cycle, so $C$ is the unique $4$-cycle. Pick $e \in E(C)$ incident to the unique neighbor of $a$ if $|N_G(a) \cap V(C)| = 1$ (or any $e \in E(C)$ if $N_G(a) \cap V(C) = \emptyset$). Then $|E(a - e)| = 0$, whereas $C(e - a) = \{C\}$ has size $1$. Contradiction.
2. $N_G(a) \cap V(C) = \{v_0, v_2\}$ and $N_G(b) \cap V(C) = \emptyset$: this is $K_1 \cup K_{2,3}$ (with parts $\{v_0, v_2\}$ and $\{v_1, v_3, a\}$, plus isolated vertex $b$).
3. $N_G(a) \cap V(C) = \{v_0, v_2\}$ and $N_G(b) \cap V(C) = \{v_0\}$: take $e = v_1 v_2$ and $v = b$. Then $E(b - e) = \{b v_0\}$ has size $1$, while $C(e - b) = \{C, (v_0, v_1, v_2, a)\}$ has size $2$. Contradiction.
4. $N_G(a) \cap V(C) = \{v_0, v_2\}$ and $N_G(b) \cap V(C) = \{v_1\}$: take $e = v_2 v_3$ and $v = b$. Then $E(b - e) = \{b v_1\}$ has size $1$, while $C(e - b) = \{C, (v_0, v_3, v_2, a)\}$ has size $2$. Contradiction.
5. $N_G(a) \cap V(C) = \{v_0, v_2\}$ and $N_G(b) \cap V(C) = \{v_0, v_2\}$: take $e = v_0 v_1$ and $v = b$. Then $E(b - e) = \{b v_2\}$ has size $1$, while $C(e - b) = \{C, (v_0, v_1, v_2, a)\}$ has size $2$. Contradiction.
6. $N_G(a) \cap V(C) = \{v_0, v_2\}$ and $N_G(b) \cap V(C) = \{v_1, v_3\}$: take $e = v_0 v_1$ and $v = b$. Then $E(b - e) = \{b v_3\}$ has size $1$, while $C(e - b) = \{C, (v_0, v_1, v_2, a)\}$ has size $2$. Contradiction.

**Subcase 6b: $ab \in E(G)$.**
Since $N_G(a) \cap N_G(b) \cap V(C) = \emptyset$, the seven possibilities up to symmetry are:
7. $N_G(a) \cap V(C) = N_G(b) \cap V(C) = \emptyset$: take $e = v_0 v_1$ and $v = v_2$. Then $E(v_2 - e) = \{v_2 v_3\}$ has size $1$, while $C(e - v_2) = \emptyset$ has size $0$. Contradiction.
8. $N_G(a) \cap V(C) = \{v_0\}$ and $N_G(b) \cap V(C) = \emptyset$: take $e = v_0 v_1$ and $v = v_2$. Then $E(v_2 - e) = \{v_2 v_3\}$ has size $1$, while $C(e - v_2) = \emptyset$ has size $0$. Contradiction.
9. $N_G(a) \cap V(C) = \{v_0\}$ and $N_G(b) \cap V(C) = \{v_1\}$: take $e = ab$ and $v = v_2$. Then $E(v_2 - e) = \{v_1 v_2, v_2 v_3\}$ has size $2$, while any $4$-cycle containing $ab$ must complete the path $v_0 - a - b - v_1$ with the edge $v_0 v_1$, so $C(e - v_2) = \{(v_0, v_1, b, a)\}$ has size $1$. Contradiction.
10. $N_G(a) \cap V(C) = \{v_0\}$ and $N_G(b) \cap V(C) = \{v_2\}$: take $e = v_1 v_2$ and $v = v_3$. Then $E(v_3 - e) = \{v_0 v_3\}$ has size $1$, while in $G - v_3$ the path from $v_1$ to $v_2$ avoiding $v_1 v_2$ is uniquely $v_1 - v_0 - a - b - v_2$ of length $4$, forming a $5$-cycle rather than a $4$-cycle; thus $C(e - v_3) = \emptyset$ has size $0$. Contradiction.
11. $N_G(a) \cap V(C) = \{v_0, v_2\}$ and $N_G(b) \cap V(C) = \emptyset$: take $e = v_0 v_1$ and $v = b$. Then $E(b - e) = \{ab\}$ has size $1$, while $C(e - b) = \{C, (v_0, v_1, v_2, a)\}$ has size $2$. Contradiction.
12. $N_G(a) \cap V(C) = \{v_0, v_2\}$ and $N_G(b) \cap V(C) = \{v_1\}$: take $e = v_0 v_1$ and $v = v_3$. Then $E(v_3 - e) = \{v_2 v_3\}$ has size $1$, while $C(e - v_3) = \{(v_0, v_1, v_2, a), (v_0, v_1, b, a)\}$ has size $2$. Contradiction.
13. $N_G(a) \cap V(C) = \{v_0, v_2\}$ and $N_G(b) \cap V(C) = \{v_1, v_3\}$: this is $K_{3,3}$ (with bipartition $\{v_0, v_2, b\} \cup \{v_1, v_3, a\}$).

*(Together, Subcase 6a's six cases 1–6 and Subcase 6b's seven cases 7–13 cover every triangle-free supergraph of $C_4$ on $6$ vertices, as also confirmed by exhaustive enumeration of all $2^{11} = 2048$ labeled supergraphs of $C_4$.)*

### Case $n \ge 7$: Empty

We first rule out chords of $C$ and multiple attachments of $a$ or $b$ to $C$.

- **Claim A (No chords of $C$).** Any chord $v_i v_j$ of $C$ splits $C$ into two paths of lengths $p, q \ge 2$ with $p + q = n - 2$, creating a cycle of length $\min(p, q) + 1$. Since $\min(p, q) \le \lfloor (n - 2) / 2 \rfloor$, this cycle has length at most $\lfloor (n - 2) / 2 \rfloor + 1 < n - 2$ (as $n - 2 \ge 5$), contradicting the girth condition.
- **Claim B ($|N_G(a) \cap V(C)| \le 1$ and $|N_G(b) \cap V(C)| \le 1$).** Suppose $a$ has two distinct neighbors $u, w \in V(C)$. Their distance $d_C(u, w)$ along $C$ satisfies $d_C(u, w) \le \lfloor (n - 2) / 2 \rfloor$. Combining a shortest $u$-$w$ path along $C$ with $u - a - w$ yields a cycle of length $d_C(u, w) + 2$. For $n = 7$, $\lfloor 5 / 2 \rfloor + 2 = 4 < 5$; for $n \ge 8$, $(n - 2) / 2 + 2 < n - 2$ since $n > 6$. In every case this contradicts $\mathrm{girth}(G) = n - 2$. By symmetry, $|N_G(b) \cap V(C)| \le 1$.

By Claims A and B, the only possible edges outside $E(C)$ are at most one edge from $a$ to $V(C)$, at most one edge from $b$ to $V(C)$, and possibly $ab$. We split into three exhaustive cases:

- **Case 7.1: $ab \notin E(G)$.** Then $\deg_G(a) \le 1$ and $\deg_G(b) \le 1$, so neither $a$ nor $b$ lies on any cycle, and $C$ is the unique $(n - 2)$-cycle in $G$. Choose $e \in E(C)$ incident to the unique neighbor of $a$ if $\deg_G(a) = 1$, or any $e \in E(C)$ if $\deg_G(a) = 0$. Then $E(a - e) = \emptyset$ has size $0$ (even), while $C(e - a) = \{C\}$ has size $1$ (odd). Contradiction.

- **Case 7.2: $ab \in E(G)$ and at least one of $a, b$ has no neighbor on $C$.** Without loss of generality, $N_G(b) \cap V(C) = \emptyset$. Then $\deg_G(b) = 1$, so $b$ lies on no cycle; deleting $b$ leaves $\deg_{G-b}(a) \le 1$, so $a$ lies on no cycle either. Hence $C$ is the unique $(n - 2)$-cycle in $G$. Since $|V(C)| = n - 2 \ge 5$ and $|N_G(a) \cap V(C)| \le 1$, choose a vertex $v_i \in V(C)$ that is not adjacent to $a$, and set $e = v_{i-2} v_{i-1} \in E(C)$ (indices modulo $n - 2$). Because $n - 2 \ge 5$, the vertices $v_{i-2}, v_{i-1}, v_i, v_{i+1}$ are distinct. By Claim A and the choice of $v_i$, we have $N_G(v_i) = \{v_{i-1}, v_{i+1}\}$, so $E(v_i - e) = \{v_i v_{i+1}\}$ has size $1$ (odd). On the other hand, $v_i \in V(C)$ implies $C \notin C(e - v_i)$, so $|C(e - v_i)| = 0$ (even). Contradiction.

- **Case 7.3: $ab \in E(G)$, $N_G(a) \cap V(C) = \{u\}$, and $N_G(b) \cap V(C) = \{w\}$.** If $u = w$, then $(u, a, b)$ is a $3$-cycle, contradicting $\mathrm{girth}(G) = n - 2 \ge 5$. Hence $u \neq w$. Combining a shortest $u$-$w$ path along $C$ with the path $u - a - b - w$ produces a cycle of length $d_C(u, w) + 3$, so the girth condition forces
  $$n - 2 \le d_C(u, w) + 3 \le \lfloor (n - 2) / 2 \rfloor + 3 \le \frac{n - 2}{2} + 3,$$
  which rearranges to $n \le 8$. The two remaining values fail directly:
  - **$n = 7$:** Here $5 \le d_C(u, w) + 3 \le 2 + 3 = 5$, so $d_C(u, w) = 2$. By dihedral symmetry of $C$, assume $u = v_0$ and $w = v_2$. Take $e = v_2 v_3$ and $v = v_4$. Then $N_G(v_4) = \{v_0, v_3\}$, so $E(v_4 - e) = \{v_0 v_4\}$ has size $1$ (odd). Meanwhile, in $G - v_4$ the vertex $v_3$ has degree $1$ (its only remaining neighbor is $v_2$), so $e = v_2 v_3$ lies in no cycle avoiding $v_4$; hence $|C(e - v_4)| = 0$ (even). Contradiction.
  - **$n = 8$:** Here $6 \le d_C(u, w) + 3 \le 3 + 3 = 6$, so $d_C(u, w) = 3$. By dihedral symmetry of $C$, assume $u = v_0$ and $w = v_3$. Take $e = v_0 v_1$ and $v = v_3$. Then $N_G(v_3) = \{v_2, v_4, b\}$ is disjoint from $\{v_0, v_1\}$, so $E(v_3 - e) = \{v_2 v_3, v_3 v_4, v_3 b\}$ has size $3$ (odd). Meanwhile, in $G - v_3$ the vertex $b$ has degree $1$ (neighbor $a$), so no cycle uses $b$; deleting $b$ then leaves $a$ with degree $1$ (neighbor $v_0$), so no cycle uses $a$; the remaining graph $G - \{v_3, a, b\}$ is a path on $5$ vertices and contains no cycle at all. Hence $|C(e - v_3)| = 0$ (even). Contradiction.

This proves that no graph of order $n \ge 7$ lies in $\mathcal{L}$.

### Membership and $\phi + \chi$ Parity of the Six Graphs

We verify the parity condition directly on each of the six graphs, and evaluate $\phi(D) + \chi(D) \pmod 2$ on a single concrete drawing $D$ (by Lemma 15, this parity is identical for every drawing $D$):

1. **$K_3 \cup K_2$** ($n = 5, m = 4$, girth $3$, $|C_3| = 1$):
   - $e \in E(K_3), v \in V(K_3) \setminus e$: $|E(v - e)| = 0$, $|C(e - v)| = 0$.
   - $e \in E(K_3), v \in V(K_2)$: $|E(v - e)| = 1$, $|C(e - v)| = 1$.
   - $e \in E(K_2), v \in V(K_3)$: $|E(v - e)| = 2$, $|C(e - v)| = 0$.
   - Planar drawing with $K_2$ in the outer face of $K_3$: $\phi(D) = 0, \chi(D) = 0$, so $\phi(D) + \chi(D) = 0 \equiv 0 \pmod 2$.

2. **$K_1 \cup K_4$** ($n = 5, m = 6$, girth $3$, $|C_3| = 4$):
   - $v$ isolated: $|E(v - e)| = 0$, $|C(e - v)| = 2$ (both triangles of $K_4$ containing $e$).
   - $v \in V(K_4) \setminus e$: $|E(v - e)| = 1$, $|C(e - v)| = 1$ (the unique triangle of $K_4$ avoiding $v$).
   - Standard planar drawing (outer triangle with one vertex inside and one isolated vertex outside): $\phi(D) = 1$ (only the outer triangle separates the inner vertex from the isolated vertex), $\chi(D) = 0$, so $\phi(D) + \chi(D) = 1 \equiv 1 \pmod 2$.

3. **$K_{1,1,3}$** ($n = 5, m = 7$, girth $3$, $|C_3| = 3$; universal adjacent pair $\{u_1, u_2\}$ and independent triple $I = \{w_1, w_2, w_3\}$):
   - $e = u_1 u_2, v \in I$: $|E(v - e)| = 0$, $|C(e - v)| = 2$ (triangles on $e$ with $I \setminus \{v\}$).
   - $e = u_1 w_i, v = u_2$: $|E(v - e)| = 2$, $|C(e - v)| = 0$ (no triangle in $G - u_2$).
   - $e = u_1 w_i, v = w_j$ ($j \neq i$): $|E(v - e)| = 1$ (edge $w_j u_2$), $|C(e - v)| = 1$ (triangle $u_1 u_2 w_i$).
   - Planar drawing (edge $u_1 u_2$ with $w_2$ nested inside triangle $u_1 u_2 w_1$ and $w_3$ outside): $\phi(D) = 1$ (only $u_1 u_2 w_1$ separates $w_2$ and $w_3$), $\chi(D) = 0$, so $\phi(D) + \chi(D) = 1 \equiv 1 \pmod 2$.

4. **$K_5$** ($n = 5, m = 10$, girth $3$, $|C_3| = 10$):
   - For every $e = xy$ and $v \notin \{x, y\}$, $V(G) \setminus \{x, y, v\}$ has size $2$; hence $|E(v - e)| = 2$ and $|C(e - v)| = 2$.
   - Convex pentagon straight-line drawing: every triangle has the remaining two vertices on the same (outer) side, so $\phi(D) = 0$; each $4$-tuple of vertices determines exactly one crossing pair of vertex-disjoint edges, so $\chi(D) = \binom{5}{4} = 5$. Thus $\phi(D) + \chi(D) = 5 \equiv 1 \pmod 2$.

5. **$K_1 \cup K_{2,3}$** ($n = 6, m = 6$, girth $4$, $|C_4| = 3$; parts $A = \{a_1, a_2\}$, $B = \{b_1, b_2, b_3\}$, isolated vertex $z$):
   - $v = z$: $|E(v - e)| = 0$, $|C(e - v)| = 2$ (choices of the remaining vertex in $B$).
   - $e = a_1 b_1, v = a_2$: $|E(v - e)| = 2$ (edges to $b_2, b_3$), $|C(e - v)| = 0$ (no $4$-cycle in $G - a_2$).
   - $e = a_1 b_1, v = b_2$: $|E(v - e)| = 1$ (edge $b_2 a_2$), $|C(e - v)| = 1$ (cycle $a_1 b_1 a_2 b_3$).
   - Planar drawing (outer $4$-cycle $a_1 b_1 a_2 b_3$ with $b_2$ inside and $z$ outside): $\phi(D) = 1$, $\chi(D) = 0$, so $\phi(D) + \chi(D) = 1 \equiv 1 \pmod 2$.

6. **$K_{3,3}$** ($n = 6, m = 9$, girth $4$, $|C_4| = 9$; parts $A, B$ of size $3$):
   - For every $e = xy$ ($x \in A, y \in B$) and $v \notin \{x, y\}$ (without loss of generality $v \in A$), $E(v - e)$ consists of edges from $v$ to $B \setminus \{y\}$ (size $2$), and $C(e - v)$ consists of $4$-cycles $(x, y, a', b')$ with $a' \in A \setminus \{x, v\}$ ($1$ choice) and $b' \in B \setminus \{y\}$ ($2$ choices), so $|C(e - v)| = 2$.
   - Convex hexagon straight-line drawing with vertices alternating between $A$ and $B$ along the boundary: among the nine $4$-cycles, the $6$ obtained by deleting an adjacent pair of boundary vertices are convex quadrilaterals and the $3$ obtained by deleting an opposite pair of boundary vertices are self-intersecting bowties (formed by two edges and two crossing main diagonals, whose two bounded triangular lobes lie inside the convex hull of their four vertices); in all $9$ cases both omitted vertices lie in the unbounded outer region, so $\phi(D) = 0$ (all $6$-cycles have no omitted vertices). The only vertex-disjoint pairs of edges that cross are the three pairs of main diagonals, so $\chi(D) = 3$. Thus $\phi(D) + \chi(D) = 3 \equiv 1 \pmod 2$.

All six graphs satisfy Lemma 15, completing the proof of Theorem 1. $\square$

## 3. Verification and Limitations

- **Machine verification (`verify.py`):** Exact pure-integer Python script that independently verifies:
  1. Exhaustive enumeration of all $128$ labeled supergraphs of $C_3$ ($n = 5$) and all $2048$ labeled supergraphs of $C_4$ ($n = 6$), plus all $72$ ($n = 7$), $98$ ($n = 8$), and $128$ ($n = 9$) candidate supergraphs allowed by Claims A and B, confirming exact isomorphism classes match Theorem 1;
  2. Independent permutation-based cycle enumeration verifying every $(e, v)$ pair on all six graphs in $\mathcal{L}$, plus every explicit counterexample witness used in Cases 5a, 6a, 6b, and 7.3;
  3. Exact integer-arithmetic (cross-product and ray-casting) evaluation of $\phi(D)$ and $\chi(D)$ for straight-line general-position drawings of all six graphs;
  4. Non-tautological negative controls ($K_1 \cup K_4$ minus an edge, $K_5$ minus an edge, $C_5 \cup 2K_1$, $C_6 \cup 2K_1$, and the $n = 7, 8$ Case 7.3 graphs).
- **Limitations / Scope:** Theorem 1 classifies finite *simple* graphs only (as used throughout the paper). Note the minor typographical slip on VoR p. 10 printing $|V(G) - 2|$ for $|V(G)| - 2$, and the harmless $\phi$/$\chi$ label swap inside Case 1 of Lemma 15's proof on VoR p. 11; neither affects the statement of Lemma 15. Unchecked literature residuals include the author's doctoral thesis and any subsequent venue-only errata not indexed online.
