# Counterexample: Three Interior-Disjoint Hexagons (`h3_9`) Always Force a 2- or 3-Cycle in $K$

We disprove the *"neither 2- nor 3-cycles"* alternative of the open problem in Section 3 (pp. 47:12–47:13) of Hoffmann and Tóth, *Two-Planar Graphs Are Quasiplanar*, *MFCS 2017*, *LIPIcs* **83**, pp. 47:1–47:14 (`doi:10.4230/LIPIcs.MFCS.2017.47`), restated in [TARGET.md](TARGET.md).

## 1. Construction (`h3_9`)

Let $V = \{0, 1, 2, 3, 4, 5, 6, 7, 8\} = A \cup B \cup C$, partitioned into three disjoint 3-vertex sets:
$$A = \{0, 1, 2\}, \qquad B = \{3, 4, 5\}, \qquad C = \{6, 7, 8\}.$$

Place the vertices in $\mathbb{Z}^2$ with the order-3 orientation-preserving linear symmetry $T(x, y) = (-y, x - y)$ (note $\det T = 1$ and $T^3 = I$):

| Vertex | Coordinates | Set |
| --- | --- | --- |
| $0$ | $(4, 0)$ | $A$ |
| $1$ | $(8, 1)$ | $A$ |
| $2$ | $(12, 0)$ | $A$ |
| $3 = T(0)$ | $(0, 4)$ | $B$ |
| $4 = T(1)$ | $(-1, 7)$ | $B$ |
| $5 = T(2)$ | $(0, 12)$ | $B$ |
| $6 = T(3)$ | $(-4, -4)$ | $C$ |
| $7 = T(4)$ | $(-7, -8)$ | $C$ |
| $8 = T(5)$ | $(-12, -12)$ | $C$ |

Define the set $\mathcal{H} = \{h_1, h_2, h_3\}$ of three hexagons, given by their boundary 6-cycles $\partial R(h_i)$ and their triples of pairwise crossing straight-line segments:

- $h_1$: boundary $\partial R(h_1) = (0, 1, 2, 5, 4, 3)$ on $V(h_1) = A \cup B$, crossing triple $\{(0, 5), (1, 4), (2, 3)\}$;
- $h_2$: boundary $\partial R(h_2) = (3, 4, 5, 8, 7, 6)$ on $V(h_2) = B \cup C$, crossing triple $\{(3, 8), (4, 7), (5, 6)\}$;
- $h_3$: boundary $\partial R(h_3) = (6, 7, 8, 2, 1, 0)$ on $V(h_3) = C \cup A$, crossing triple $\{(6, 2), (7, 1), (8, 0)\}$.

Let $G = (V, E)$ be the simple straight-line graph consisting of the $12$ boundary edges
$$\{(0,1),(1,2),(3,4),(4,5),(6,7),(7,8),(0,3),(3,6),(6,0),(2,5),(5,8),(8,2)\}$$
together with the $9$ crossing edges above ($|E| = 21$), and let $D$ be this straight-line drawing.

## 2. Geometric and Paper-Condition Verification

All geometric facts below are verified with pure exact integer arithmetic in [verify.py](verify.py):

1. **Strict general position:** The $9$ points are distinct and no three of them are collinear (all $\binom{9}{3} = 84$ triples have nonzero signed area).
2. **Simple straight-line 2-plane drawing $D$:**
   - $G$ is simple (no loops, no parallel edges, $|E| = 21$).
   - No vertex lies on any non-incident edge, and no two adjacent edges cross or overlap.
   - All $12$ boundary edges are completely crossing-free.
   - There are exactly $9$ edge crossings in $D$: the three pairs within each crossing triple $\{(0,5),(1,4),(2,3)\}$, $\{(3,8),(4,7),(5,6)\}$, and $\{(6,2),(7,1),(8,0)\}$ cross properly at $9$ distinct points in $\mathbb{Q}^2$ (so no triple point occurs), and no edge crosses any edge outside its own triple.
   - Thus every edge is crossed at most twice (properties (i)–(iii) of Section 2, p. 47:3).
3. **Bounded simple, pairwise interior-disjoint hexagons:**
   - Each $\partial R(h_i)$ is a simple closed polygon (no two non-adjacent boundary edges cross) with positive twice-signed area $2\,\mathrm{Area}(R(h_i)) = 128$ (counterclockwise orientation). Let $R(h_i)$ be the closed bounded region enclosed by $\partial R(h_i)$.
   - For each $i \in \{1,2,3\}$, the midpoint of each of its three crossing edges lies strictly inside $R(h_i)$. Since each open crossing segment is connected and meets no edge of $\partial R(h_i)$ (zero crossings and zero vertex incidences), each open crossing segment lies entirely in $\operatorname{int}(R(h_i))$.
   - Because $\mathbb{R}^2 \setminus \operatorname{int}(R(h_i))$ is connected and contains all six vertices of $V(h_i)$ on $\partial R(h_i)$, all six vertices lie on the same (outer) face of the arrangement of the three crossing edges of $h_i$. Hence every 3-crossing is untangled, and $R(h_i)$ is a valid topological hexagon region matching Section 2 (p. 47:3).
   - For each distinct pair $i \neq j$, all three vertices in $V(h_j) \setminus V(h_i)$ lie strictly outside $R(h_i)$, and no edge of $\partial R(h_j)$ crosses $\partial R(h_i)$. Hence the connected open set $\operatorname{int}(R(h_i))$ contains no point of $\partial R(h_j)$ (every boundary edge of $h_j$ is either shared with $\partial R(h_i)$ or has an endpoint strictly outside $R(h_i)$). Therefore either $\operatorname{int}(R(h_i)) \cap \operatorname{int}(R(h_j)) = \emptyset$ or $R(h_i) \subseteq R(h_j)$ (since $\operatorname{int}(R(h_i))$ is connected and avoids $\partial R(h_j)$, it lies either in $\operatorname{ext}(R(h_j))$ or in $\operatorname{int}(R(h_j))$). The latter is ruled out because the three vertices in $V(h_i) \setminus V(h_j)$ lie strictly outside $R(h_j)$ (by symmetry of $i$ and $j$). Thus $R(h_1), R(h_2), R(h_3)$ have pairwise disjoint interiors.
4. **Intersection and Hall conditions:**
   - $|V(h_1) \cap V(h_2)| = |B| = 3 \le 5$, $|V(h_2) \cap V(h_3)| = |C| = 3 \le 5$, $|V(h_3) \cap V(h_1)| = |A| = 3 \le 5$, and $|V(h_1) \cap V(h_2) \cap V(h_3)| = |\emptyset| = 0 \le 2$ (Observation 5, p. 47:4).
   - For every nonempty $A' \subseteq \mathcal{H}$, $|V(A')| \ge 2|A'| + 2$: $|A'|=1 \Rightarrow 6 \ge 4$, $|A'|=2 \Rightarrow 9 \ge 6$, $|A'|=3 \Rightarrow 9 \ge 8$ (Lemma 20, p. 47:9).
5. **Drawing saturation (supplementary check):** In the planarization of $D$, each crossing edge already has $2$ crossings and cannot be crossed by any new edge. Inside each $R(h_i)$, the three pairwise crossing edges partition $R(h_i)$ into one central triangle and six mutually separated outer cells, one touching each boundary edge of $\partial R(h_i)$ and containing only that edge's two endpoints. The remaining two vertex-incident faces of $D$ are the inner triangle $T_{\mathrm{in}} = (0,3,6)$ and the outer triangle $T_{\mathrm{out}} = (2,5,8)$. Exhaustive breadth-first search across these $20$ vertex-incident regions (of the $23$ total faces of $D$, the remaining $3$ being the isolated central triangles bounded by the three crossing triples; crossing only the $12$ crossing-free boundary edges, capped at $2$ crossings) confirms in [verify.py](verify.py) that none of the $\binom{9}{2} - 21 = 15$ non-edges can be added to $D$ as a Jordan arc with at most $2$ crossings (whether or not adjacent-edge crossings are forbidden).

## 3. Proof That Every Injective $f : \mathcal{H} \to V$ Creates a 2- or 3-Cycle in $K$

Let $f : \mathcal{H} \to V$ be any injective function with $f(h_i) \in V(h_i)$ for $i = 1, 2, 3$, and write $v_i = f(h_i)$. By Section 2.3 (p. 47:7), for each $i \in \{1,2,3\}$ and each $u \in V(h_i) \setminus \{v_i\}$, the conflict digraph $K$ contains the directed arc $(u, v_i)$ (drawn inside the closed topological disk $R(h_i)$ without crossing the other arcs of $h_i$).

Since $v_1 \in V(h_1) = A \cup B$, there are two cases:

- **Case 1: $v_1 \in A$.** Since $A \subseteq V(h_3)$ and $f$ is injective ($v_1 \neq v_3$), we have $v_1 \in V(h_3) \setminus \{v_3\}$, so $(v_1, v_3) \in A(K)$.
  - If $v_3 \in A$, then $v_3 \in V(h_1) \setminus \{v_1\}$, giving $(v_3, v_1) \in A(K)$ and the directed **2-cycle** $(v_1, v_3)$.
  - Otherwise $v_3 \in C$. Since $C \subseteq V(h_2)$ and $v_3 \neq v_2$, we have $(v_3, v_2) \in A(K)$.
    - If $v_2 \in C$, then $v_2 \in V(h_3) \setminus \{v_3\}$, giving $(v_2, v_3) \in A(K)$ and the directed **2-cycle** $(v_3, v_2)$.
    - Otherwise $v_2 \in B$. Since $B \subseteq V(h_1)$ and $v_2 \neq v_1$, we have $(v_2, v_1) \in A(K)$, giving the directed **3-cycle** $(v_1, v_3, v_2)$.

- **Case 2: $v_1 \in B$.** Since $B \subseteq V(h_2)$ and $v_1 \neq v_2$, we have $(v_1, v_2) \in A(K)$.
  - If $v_2 \in B$, then $v_2 \in V(h_1) \setminus \{v_1\}$, giving $(v_2, v_1) \in A(K)$ and the directed **2-cycle** $(v_1, v_2)$.
  - Otherwise $v_2 \in C$. Since $C \subseteq V(h_3)$ and $v_2 \neq v_3$, we have $(v_2, v_3) \in A(K)$.
    - If $v_3 \in C$, then $v_3 \in V(h_2) \setminus \{v_2\}$, giving $(v_3, v_2) \in A(K)$ and the directed **2-cycle** $(v_2, v_3)$.
    - Otherwise $v_3 \in A$. Since $A \subseteq V(h_1)$ and $v_3 \neq v_1$, we have $(v_3, v_1) \in A(K)$, giving the directed **3-cycle** $(v_1, v_2, v_3)$.

In both cases, $K$ contains either a 2-cycle or a 3-cycle.

**Exact enumeration:** The $162$ valid injective assignments $f : \mathcal{H} \to V$ partition as follows (matching the exhaustive check in [verify.py](verify.py)):
- `27` with $(v_1, v_2, v_3) \in A \times B \times C$ and `27` with $(v_1, v_2, v_3) \in B \times C \times A$: all **`54`** avoid 2-cycles and contain a directed 3-cycle.
- The remaining **`108`** assignments ($6 \times 18$, where two hexagons map into the same set among $A, B, C$) all contain a directed 2-cycle.
- Cycle-free (neither 2- nor 3-cycle): **`0`**.

(Remark: the argument in Section 3 uses only $V(h_1) = A \cup B$, $V(h_2) = B \cup C$, $V(h_3) = C \cup A$ for pairwise disjoint nonempty sets $A, B, C$; choosing $|A|=|B|=|C|=3$ yields simple interior-disjoint topological hexagons realizing an untangled 3-crossing per hexagon in a simple straight-line 2-plane graph.)

## 4. Scope and Non-Claims

- This disproves **only** the *"neither 2- nor 3-cycles"* alternative of the Section 3 open problem. It does **not** disprove the *"no 2-cycles"* alternative (as `54` assignments on `h3_9` have no 2-cycles).
- It does **not** contradict Theorem 1, Theorem 2, Lemma 23, or Lemma 27 of Hoffmann and Tóth (2017): e.g., $f(h_1) = 0, f(h_2) = 3, f(h_3) = 6$ produces the single smooth nonghost 3-cycle $(0, 6, 3)$ bounding the empty inner triangle $T_{\mathrm{in}}$, which Lemma 27 handles by choosing the special edges $g(h_i)$ so that at least two do not cross.
- As noted in [TARGET.md](TARGET.md), $D$ is drawing-saturated in $\mathbb{R}^2$, but we do **not** claim that the abstract graph $G$ is globally edge-maximal 2-planar or that $D$ minimizes the total number of crossings of $G$ (each hexagon subgraph is isomorphic to $K_{3,3}$).
