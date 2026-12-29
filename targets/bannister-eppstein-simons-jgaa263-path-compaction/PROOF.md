# NP-Completeness of Vertex-by-Vertex Vertical Compaction for a Path (Bannister, Eppstein & Simons 2012, *JGAA* 16(3), p. 670)

> **Disclaimer:** All proofs and computational checks in this document are **not externally peer-reviewed and not formalized in Lean 4**.

- **Target:** Michael J. Bannister, David Eppstein, and Joseph A. Simons, *"Inapproximability of Orthogonal Compaction"*, *Journal of Graph Algorithms and Applications* (JGAA) **16**(3):651–673, 2012 (`doi:10.7155/jgaa.00263`, `Zbl 1254.05121`, §2.1 pp. 655–656 & §9 p. 670 / PDF p. 20).
- **Non-claims:** Inapproximability beyond NP-hardness (the gap here is $n+1$ vs $n+2$), longest-edge length, total edge length, and planar-only initial drawings are **not** claimed here.

---

## 1. Problem Statement and Model

Following Bannister, Eppstein & Simons (§2.1, pp. 655–656), a **rectilinear drawing** $D$ of a simple undirected graph $G = (V, E)$ assigns each vertex $v \in V$ to an integer point $(x_0(v), y_0(v)) \in \mathbb{Z}^2$ and draws each edge $uv \in E$ as an axis-aligned straight line segment (horizontal if $y_0(u) = y_0(v)$, vertical if $x_0(u) = x_0(v)$) such that:
1. *(No coincidence)* Distinct vertices occupy distinct points.
2. *(No vertex on non-incident edge)* No vertex lies on the closed segment of any edge not incident to it.
3. *(No positive-length overlap)* Any two distinct edges intersect in at most one point (so collinear edges cannot overlap on a positive-length interval, and edges may cross only at right angles at points that are neither vertices of either edge nor bends).

*(Planarity is not required by §2.1: orthogonal drawings may contain right-angle crossings between interiors of perpendicular edges, and the reduced initial drawing $D$ below is non-planar.)*

A **vertex-by-vertex vertical compaction** of $D$ into $k$ **rows** is a valid rectilinear drawing $D'$ of $G$ with $x'(v) = x_0(v)$ for all $v \in V$, $y'(v) \in \mathbb{Z}$ taking at most $k$ distinct values (equivalently, after order-preserving compression, $y'(v) \in \{1, \dots, k\}$), such that every edge that is horizontal (resp. vertical) in $D$ remains horizontal (resp. vertical) in $D'$. Edge-direction reversals ($y'(u) < y'(v)$ becoming $y'(u) > y'(v)$) and new right-angle crossings between interiors of perpendicular edges are allowed.

Let **VVVC-Path** be the decision problem: *given a valid rectilinear drawing $D$ of a simple path $P_N$ and a positive integer $k$, does $D$ admit a vertex-by-vertex vertical compaction into at most $k$ rows?*

**Theorem.** *VVVC-Path is NP-complete. Consequently, computing the minimum number of rows $\lambda(D)$, minimum height $\lambda(D) - 1$, or minimum area $\mathrm{width}(D) \cdot (\lambda(D) - 1)$ achievable by vertex-by-vertex vertical compaction of a rectilinear path drawing is NP-hard.*

*(Note: For any compaction into $k$ rows, $\mathrm{height}(D') = \max_v y'(v) - \min_v y'(v) \ge k - 1$ with equality when the $k$ distinct rows are $\{1, \dots, k\}$; in our reduction the minimum height is achieved at $k = \lambda(D) \in \{n+1, n+2\}$ with consecutive integer rows, and $\mathrm{width}(D') = \mathrm{width}(D)$ is fixed.)*

---

## 2. Membership in NP

Given a valid rectilinear drawing $D$ of $P_N$ and $k \ge 1$, suppose $D'$ is any valid vertex-by-vertex vertical compaction using at most $k$ distinct integer $y$-coordinates. Sort the distinct values in $\{y'(v) : v \in V(P_N)\}$ as $r_1 < r_2 < \cdots < r_{k'}$ ($k' \le k$), and replace each $r_t$ by $t$. Because this map is strictly increasing, it preserves all equalities $y'(u) = y'(v)$, all inequalities $y'(u) \neq y'(v)$, and all strict orderings $y'(u) < y'(w) < y'(v)$. Hence conditions (1)–(3) and edge orientations are preserved, giving a witness $y' : V(P_N) \to \{1, \dots, k\}$ of polynomial bit length. Checking (1)–(3) and orientation preservation takes polynomial time in $N$. Therefore VVVC-Path $\in$ NP. $\square$

---

## 3. Equivalence of Betweenness and Non-Betweenness

Recall **Betweenness** (Opatrný, *SIAM J. Comput.* **8**(1):111–114, 1979; Garey & Johnson `[MS1]`): given a finite set $\{1, \dots, n\}$ and a list $C_0$ of ordered triples $(u, v, w)$ of pairwise distinct elements, decide whether there exists a bijection $\pi : \{1, \dots, n\} \to \{1, \dots, n\}$ such that for every $(u, v, w) \in C_0$, either $\pi(u) < \pi(v) < \pi(w)$ or $\pi(w) < \pi(v) < \pi(u)$. (We may assume $n \ge 3$ and $|C_0| \ge 1$, since otherwise the problem is trivially solvable.)

Define a **Non-Betweenness** triple $(a, b; c)$ (with $a, b, c \in \{1, \dots, n\}$ pairwise distinct) to be satisfied by a bijection $\pi : \{1, \dots, n\} \to \{1, \dots, n\}$ iff $\pi(c)$ does **not** lie strictly between $\pi(a)$ and $\pi(b)$, i.e., either $\pi(c) < \min(\pi(a), \pi(b))$ or $\pi(c) > \max(\pi(a), \pi(b))$.

**Lemma 1.** *For any three distinct values $x, y, z$, we have $\min(x, z) < y < \max(x, z)$ if and only if both $(y, z; x)$ and $(x, y; z)$ hold.*

*Proof.* Inspect all six linear orders of $\{x, y, z\}$:
- $x < y < z$ and $z < y < x$: $x$ is not between $y, z$ and $z$ is not between $x, y$ (both hold).
- $x < z < y$ and $y < z < x$: $z$ lies strictly between $x$ and $y$ ($(x, y; z)$ fails).
- $y < x < z$ and $z < x < y$: $x$ lies strictly between $y$ and $z$ ($(y, z; x)$ fails). $\square$

Thus replacing each $(u, v, w) \in C_0$ by the two triples $(v, w; u)$ and $(u, v; w)$ yields in polynomial time a Non-Betweenness instance $(\{1, \dots, n\}, C)$ with $n \ge 3$ and $m := |C| = 2|C_0| \ge 2$ that is satisfiable iff $(\{1, \dots, n\}, C_0)$ is satisfiable.

---

## 4. Construction of the Rectilinear Path Drawing $D$

Write $C = ((a_1, b_1; c_1), \dots, (a_m, b_m; c_m))$, where $a_i, b_i, c_i \in \{1, \dots, n\}$ are pairwise distinct for each $i = 1, \dots, m$. Set $W := 20m + 10$ and $k := n + 1$.

We place $n$ horizontal **tracks** $H_1, \dots, H_n$ at initial rows $y_0 = 1, 2, \dots, n$ across the $x$-interval $[0, W]$, modified locally inside $2m$ pairwise disjoint gadget windows:
- For each $i \in \{1, \dots, m\}$, place a **constraint gadget** $B_i$ centered at $x_i := 20i - 10$, using columns inside $[x_i - 5, x_i + 5] \subseteq [5, 20m - 5]$.
- For each $i \in \{1, \dots, m\}$, place a **mirror gadget** $B'_i$ centered at $x'_i := 20i$, using columns inside $[x'_i - 1, x'_i + 1] \subseteq [19, 20m + 1]$.

Note that consecutive windows are separated by horizontal gap at least $4$: $(x_i + 5) = 20i - 5 < 20i - 1 = (x'_i - 1)$, $(x'_i + 1) = 20i + 1 < 20i + 5 = (x_{i+1} - 5)$, $x_1 - 5 = 5 > 0$, and $x'_m + 1 = 20m + 1 < 20m + 10 = W$.

### 4.1 Constraint Gadget $B_i$ (for $(a, b; c) = (a_i, b_i; c_i)$, centered at $x_i$)

- **Unbroken tracks:** Every track $j \in \{1, \dots, n\} \setminus \{a, b, c\}$ passes straight across $[x_i - 6, x_i + 6]$ at initial row $y_0 = j$ with no vertices inside $[x_i - 5, x_i + 5]$.
- **Track $a$:** Incoming segment $H_{i,a}^L$ ends at $(x_i, a)$; outgoing segment $H_{i,a}^R$ starts at $(x_i + 1, a)$.
- **Track $b$:** Incoming segment $H_{i,b}^L$ ends at $(x_i - 1, b)$; outgoing segment $H_{i,b}^R$ starts at $(x_i, b)$.
- **Track $c$:** Incoming segment $H_{i,c}^L$ ends at $(x_i - 5, c)$; outgoing segment $H_{i,c}^R$ starts at $(x_i + 5, c)$.
- **Four horizontal gadget pieces:**
  - Bridge $Q_{i,1}$: horizontal edge from $(x_i - 5, n+1)$ to $(x_i - 2, n+1)$.
  - **Plateau $P_i$:** two collinear horizontal edges $(x_i - 2, n+2)$ — $(x_i, n+2)$ and $(x_i, n+2)$ — $(x_i + 2, n+2)$, with a degree-2 vertex $p_i := (x_i, n+2)$ in the middle.
  - Bridge $Q_{i,2}$: horizontal edge from $(x_i + 2, n+1)$ to $(x_i + 5, n+1)$.
  - Bridge $D_i$: horizontal edge from $(x_i - 1, n+1)$ to $(x_i + 1, n+1)$.
- **Seven vertical edges:**
  1. At $x_i - 5$: $(x_i - 5, c)$ — $(x_i - 5, n+1)$ (joins $H_{i,c}^L$ to $Q_{i,1}$).
  2. At $x_i - 2$: $(x_i - 2, n+1)$ — $(x_i - 2, n+2)$ (joins $Q_{i,1}$ to $P_i$).
  3. At $x_i - 1$: $(x_i - 1, b)$ — $(x_i - 1, n+1)$ (joins $H_{i,b}^L$ to $D_i$).
  4. At $x_i$: $(x_i, a)$ — $(x_i, b)$ (joins $H_{i,a}^L$ to $H_{i,b}^R$).
  5. At $x_i + 1$: $(x_i + 1, n+1)$ — $(x_i + 1, a)$ (joins $D_i$ to $H_{i,a}^R$).
  6. At $x_i + 2$: $(x_i + 2, n+2)$ — $(x_i + 2, n+1)$ (joins $P_i$ to $Q_{i,2}$).
  7. At $x_i + 5$: $(x_i + 5, n+1)$ — $(x_i + 5, c)$ (joins $Q_{i,2}$ to $H_{i,c}^R$).

**Strand permutation across $B_i$:** $H_{i,a}^L \to H_{i,b}^R$, $H_{i,b}^L \to D_i \to H_{i,a}^R$, $H_{i,c}^L \to Q_{i,1} \to P_i \to Q_{i,2} \to H_{i,c}^R$, and every $j \notin \{a, b, c\}$ passes straight through. Thus $B_i$ induces the transposition $(a\; b)$ on the $n$ strands.

### 4.2 Mirror Gadget $B'_i$ (for $(a, b) = (a_i, b_i)$, centered at $x'_i$)

- **Unbroken tracks:** Every track $j \in \{1, \dots, n\} \setminus \{a, b\}$ passes straight across $[x'_i - 2, x'_i + 2]$ at initial row $y_0 = j$ with no vertices inside $[x'_i - 1, x'_i + 1]$.
- **Track $a$:** Incoming segment $H'_{i,a}{}^L$ ends at $(x'_i, a)$; outgoing segment $H'_{i,a}{}^R$ starts at $(x'_i + 1, a)$.
- **Track $b$:** Incoming segment $H'_{i,b}{}^L$ ends at $(x'_i - 1, b)$; outgoing segment $H'_{i,b}{}^R$ starts at $(x'_i, b)$.
- **Bridge $D'_i$:** horizontal edge from $(x'_i - 1, n+1)$ to $(x'_i + 1, n+1)$.
- **Three vertical edges:** $(x'_i - 1, b)$ — $(x'_i - 1, n+1)$, $(x'_i, a)$ — $(x'_i, b)$, and $(x'_i + 1, n+1)$ — $(x'_i + 1, a)$.

**Strand permutation across $B'_i$:** Again the transposition $(a\; b)$. Hence the pair $B_i \cup B'_i$ induces $(a\; b)^2 = \mathrm{id}$: every strand $j \in \{1, \dots, n\}$ entering at $x_i - 6$ exits at $x'_i + 2$ on track $j$.

### 4.3 Stitching into a Single Simple Path

On the horizontal segments between consecutive gadgets, each track $j$ is drawn as a single straight horizontal edge at $y_0 = j$ connecting the endpoint of its previous gadget piece to the start point of its next gadget piece (with left end on $[0, \cdot]$ and right end on $[\cdot, W]$). Now add end caps:
- **Left caps** (for $t = 1, \dots, \lfloor (n - 1)/2 \rfloor$): extend track $2t$ left from $(0, 2t)$ to $(-t, 2t)$ and track $2t + 1$ left from $(0, 2t + 1)$ to $(-t, 2t + 1)$, and join them by the vertical edge $(-t, 2t)$ — $(-t, 2t + 1)$. (Track $1$ starts at $(0, 1)$; if $n$ is even, track $n$ starts at $(0, n)$.)
- **Right caps** (for $t = 1, \dots, \lfloor n/2 \rfloor$): extend track $2t - 1$ right from $(W, 2t - 1)$ to $(W + t, 2t - 1)$ and track $2t$ right from $(W, 2t)$ to $(W + t, 2t)$, and join them by the vertical edge $(W + t, 2t - 1)$ — $(W + t, 2t)$. (If $n$ is odd, track $n$ ends at $(W, n)$.)

*(Since the composite strand permutation across $[0, W]$ is the identity, walking from $(0, 1)$ traverses track $1 \to$ right cap $1 \to$ track $2$ backwards $\to$ left cap $1 \to$ track $3 \to \cdots \to$ track $n$, ending at $(W, n)$ if $n$ is odd or $(0, n)$ if $n$ is even. Every vertex is visited once and has degree $2$ except the two degree-$1$ endpoints. Hence the underlying graph is a single simple path $P_N$ with $N = O(n + m)$ vertices, constructed in polynomial time on the integer grid $[-\lfloor (n-1)/2\rfloor, 20m + 10 + \lfloor n/2\rfloor] \times [1, n + 2]$.)*

### 4.4 Validity of the Initial Drawing $D$

Every edge is strictly horizontal or vertical, and the pieces sit on distinct integer rows:
- Tracks $H_1, \dots, H_n$ occupy rows $1, \dots, n$; within each track $j$, successive horizontal segments have pairwise disjoint closed $x$-intervals (in $B_i$, $H_{i,a}^L$ ends at $x_i$ while $H_{i,a}^R$ starts at $x_i + 1$; $H_{i,b}^L$ ends at $x_i - 1$ while $H_{i,b}^R$ starts at $x_i$; $H_{i,c}^L$ ends at $x_i - 5$ while $H_{i,c}^R$ starts at $x_i + 5$; similarly in $B'_i$).
- Bridges $Q_{i,1}, D_i, Q_{i,2}, D'_i$ all occupy row $n + 1$ with pairwise disjoint closed $x$-intervals ($[x_i - 5, x_i - 2]$, $[x_i - 1, x_i + 1]$, $[x_i + 2, x_i + 5]$, $[x'_i - 1, x'_i + 1]$).
- Plateaus $P_i$ all occupy row $n + 2$ with pairwise disjoint closed $x$-intervals $[x_i - 2, x_i + 2]$.
- Every column containing a vertical edge has vertices strictly at its two endpoints (plus $p_i = (x_i, n+2)$ at $x_i$, strictly above the edge $(x_i, a)$ — $(x_i, b)$ in rows $[1, n]$); every other track or bridge crossing that column passes through strictly as an interior point of a horizontal edge on a distinct row.
- In left cap column $-t$ ($1 \le t \le \lfloor (n-1)/2 \rfloor$), only tracks $2t$ and $2t+1$ have vertices; tracks $2t+2, \dots, n-1$ (if $n$ is even) or $2t+2, \dots, n$ (if $n$ is odd) cross as horizontal edge interiors on distinct rows, while tracks $1, \dots, 2t-1$ have already ended at $x \ge -(t-1)$ and track $n$ (when $n$ is even) starts at $(0, n)$ and never reaches $x = -t$. Symmetrically, in right cap column $W + t$ ($1 \le t \le \lfloor n/2 \rfloor$), only tracks $2t-1$ and $2t$ have vertices; tracks $2t+1, \dots, n$ (if $n$ is even) or $2t+1, \dots, n-1$ (if $n$ is odd) cross as horizontal edge interiors, while tracks $1, \dots, 2t-2$ have ended at $x \le W + t - 1$ and track $n$ (when $n$ is odd) ends at $(W, n)$ and never reaches $x = W + t$.

Thus $D$ is always a valid (non-planar) rectilinear drawing of $P_N$ using $n + 2$ rows (even if $C$ is unsatisfiable).

---

## 5. Correctness of the Reduction ($k = n + 1$)

**Claim.** *$D$ admits a valid vertex-by-vertex vertical compaction into at most $n + 1$ rows if and only if $(\{1, \dots, n\}, C)$ is satisfiable.*

*(Note: Since $m \ge 1$, the first gadget $B_1$ forces at least $n + 1$ rows — see Step 1 below — so in fact $\lambda(D) \in \{n+1, n+2\}$ always, and $\lambda(D) = n + 1$ iff $(\{1, \dots, n\}, C)$ is satisfiable.)*

### 5.1 ($\Leftarrow$) Satisfiable Non-Betweenness $\implies$ Valid $(n+1)$-Row Compaction

Suppose $\pi : \{1, \dots, n\} \to \{1, \dots, n\}$ is a bijection satisfying every triple $(a_i, b_i; c_i) \in C$. Define $y'$ by:
- $y'(v) = \pi(j)$ for every vertex $v$ belonging to any segment of track $j$ ($j = 1, \dots, n$) AND for all three vertices of every plateau $P_i$ (where $j = c_i$);
- $y'(v) = n + 1$ for both endpoints of every bridge $Q_{i,1}, D_i, Q_{i,2}, D'_i$.

Check validity:
- Every horizontal edge stays horizontal (all vertices in the same track segment, plateau, or bridge receive the same $y'$), and every vertical edge joins two distinct rows ($\pi(a_i) \neq \pi(b_i)$, $\pi(j) \neq n+1$, $\pi(2t) \neq \pi(2t+1)$, $\pi(2t-1) \neq \pi(2t)$).
- Row $n + 1$ contains only the pairwise $x$-disjoint bridges $Q_{i,1}, D_i, Q_{i,2}, D'_i$.
- Row $\pi(j)$ contains only the segments of track $j$ together with the plateaus $P_i$ for which $c_i = j$. For each such $i$, $H_{i,c_i}^L$ ends at $x_i - 5$, $P_i$ occupies $[x_i - 2, x_i + 2]$, and $H_{i,c_i}^R$ starts at $x_i + 5$; all three closed intervals are pairwise disjoint.
- At every vertical edge column except $x_i$, the only vertices in that column are the two endpoints of that vertical edge, and every other horizontal segment crossing that column is on a distinct row (crossing orthogonally in its interior).
- At column $x_i$ of gadget $B_i$, the vertices are $(x_i, \pi(a_i))$, $(x_i, \pi(b_i))$ (endpoints of the vertical edge), and $p_i = (x_i, \pi(c_i))$; all other tracks $j \notin \{a_i, b_i, c_i\}$ and bridge $D_i$ cross $x_i$ strictly as horizontal edge interiors on distinct rows. Because $\pi$ satisfies $(a_i, b_i; c_i)$, $\pi(c_i)$ does not lie strictly between $\pi(a_i)$ and $\pi(b_i)$, so $p_i$ does not touch the vertical edge.

Thus $D'$ is a valid vertex-by-vertex vertical compaction of $D$ using the $n + 1$ rows $\{1, \dots, n+1\}$.

### 5.2 ($\Rightarrow$) Valid $(n+1)$-Row Compaction $\implies$ Satisfiable Non-Betweenness

Let $D'$ be any valid vertex-by-vertex vertical compaction of $D$ using at most $n + 1$ rows; by order-compression, assume $y'(v) \in \{1, \dots, n + 1\}$ for every vertex $v$. Because every maximal horizontal chain of $D$ keeps a single constant $y'$-coordinate, we write $y'(S)$ for the common $y'$-value of a horizontal piece $S$. Note that:
- If two horizontal pieces $S_1, S_2$ have intersecting closed $x$-intervals, then $y'(S_1) \neq y'(S_2)$ (otherwise either two vertices coincide, a vertex hits a non-incident edge, or two edges overlap on a positive-length interval).
- If a vertical edge joins a vertex of $S_1$ to a vertex of $S_2$, then $y'(S_1) \neq y'(S_2)$ (no vertex coincidence).

At $x = 0$, all $n$ initial track segments $H_1^{(0)}, \dots, H_n^{(0)}$ overlap horizontally (since $x_1 - 5 = 5 > 0$). Thus their row values $\pi(j) := y'(H_j^{(0)}) \in \{1, \dots, n+1\}$ ($j = 1, \dots, n$) are pairwise distinct. Let $d^*$ be the unique element of $\{1, \dots, n+1\} \setminus \{\pi(1), \dots, \pi(n)\}$.

We prove by induction on $i = 1, \dots, m$ that:
- every segment of track $j$ entering $B_i$, between $B_i$ and $B'_i$, and exiting $B'_i$ has $y'$-coordinate equal to $\pi(j)$ (for all $j = 1, \dots, n$);
- $y'(Q_{i,1}) = y'(D_i) = y'(Q_{i,2}) = y'(D'_i) = d^*$;
- $y'(P_i) = \pi(c_i)$; and
- $\pi(c_i)$ does not lie strictly between $\pi(a_i)$ and $\pi(b_i)$.

Assume that entering $B_i$ (across $x_i - 6$), each incoming track segment has $y'(H_{i,j}^L) = \pi(j)$ for all $j \in \{1, \dots, n\}$ (for $i = 1$, this holds by definition of $\pi$). Write $(a, b, c) = (a_i, b_i, c_i)$.

1. **$y'(Q_{i,1}) = d^*$:** $Q_{i,1}$ has $x$-interval $[x_i - 5, x_i - 2]$. It overlaps $H_{i,j}^L$ for every $j \neq c$ (all extend at least to $x_i - 1 > x_i - 5$), and shares the vertical edge at $x_i - 5$ with $H_{i,c}^L$. Hence $y'(Q_{i,1}) \notin \{\pi(1), \dots, \pi(n)\}$, forcing $y'(Q_{i,1}) = d^*$. *(In particular, for $i = 1$ this also confirms $\lambda(D) \ge n + 1$.)*
2. **$y'(P_i) = \pi(c)$:** $P_i$ has $x$-interval $[x_i - 2, x_i + 2]$. It overlaps $H_{i,j}^L$ for every $j \notin \{a, b, c\}$ (unbroken across $B_i$), overlaps $H_{i,a}^L$ on $[x_i - 2, x_i]$, overlaps $H_{i,b}^L$ on $[x_i - 2, x_i - 1]$, and shares the vertical edge at $x_i - 2$ with $Q_{i,1}$ (row $d^*$). Hence $y'(P_i) \notin \{\pi(j) : j \neq c\} \cup \{d^*\}$, forcing $y'(P_i) = \pi(c)$.
3. **$y'(D_i) = d^*$:** $D_i$ has $x$-interval $[x_i - 1, x_i + 1]$. It overlaps $H_{i,j}^L$ for every $j \notin \{a, b, c\}$, overlaps $H_{i,a}^L$ on $[x_i - 1, x_i]$, overlaps $P_i$ on $[x_i - 1, x_i + 1]$ (row $\pi(c)$), and shares the vertical edge at $x_i - 1$ with $H_{i,b}^L$. Hence $y'(D_i) \notin \{\pi(1), \dots, \pi(n)\}$, forcing $y'(D_i) = d^*$.
4. **$y'(H_{i,b}^R) = \pi(b)$ and $y'(H_{i,a}^R) = \pi(a)$:** $H_{i,b}^R$ starts at $x_i$ and $H_{i,a}^R$ starts at $x_i + 1$; both continue at least to $x_i + 6$. Both overlap all $H_{i,j}^L$ ($j \notin \{a, b, c\}$) and $P_i$ (row $\pi(c)$); $H_{i,b}^R$ overlaps $D_i$ on $[x_i, x_i + 1]$ (row $d^*$), and $H_{i,a}^R$ shares the vertical edge at $x_i + 1$ with $D_i$ (row $d^*$); and $H_{i,a}^R$ overlaps $H_{i,b}^R$ on $[x_i + 1, x_i + 6]$. Therefore $\{y'(H_{i,a}^R), y'(H_{i,b}^R)\} = \{\pi(a), \pi(b)\}$. Since the vertical edge at $x_i$ joins $H_{i,a}^L$ (row $\pi(a)$) to $H_{i,b}^R$, we have $y'(H_{i,b}^R) \neq \pi(a)$, forcing $y'(H_{i,b}^R) = \pi(b)$ and $y'(H_{i,a}^R) = \pi(a)$.
5. **$y'(Q_{i,2}) = d^*$:** $Q_{i,2}$ has $x$-interval $[x_i + 2, x_i + 5]$. It overlaps all $H_{i,j}^L$ ($j \notin \{a, b, c\}$), overlaps $H_{i,a}^R$ and $H_{i,b}^R$ (rows $\pi(a), \pi(b)$), and shares the vertical edge at $x_i + 2$ with $P_i$ (row $\pi(c)$). Hence $y'(Q_{i,2}) = d^*$.
6. **$y'(H_{i,c}^R) = \pi(c)$:** $H_{i,c}^R$ starts at $x_i + 5$ and continues at least to $x_i + 6$, overlapping every track $j \neq c$ (already established at row $\pi(j)$), and shares the vertical edge at $x_i + 5$ with $Q_{i,2}$ (row $d^*$). Hence $y'(H_{i,c}^R) = \pi(c)$.
7. **Non-betweenness at $x_i$:** The vertical edge at $x_i$ connects $(x_i, \pi(a))$ and $(x_i, \pi(b))$, and vertex $p_i$ lies at $(x_i, y'(P_i)) = (x_i, \pi(c))$ and is not incident to that vertical edge. By validity condition (2), $\pi(c)$ cannot lie strictly between $\pi(a)$ and $\pi(b)$.
8. **Mirror gadget $B'_i$:** Entering $B'_i$, all $n$ tracks sit at rows $\pi(1), \dots, \pi(n)$. Bridge $D'_i$ ($[x'_i - 1, x'_i + 1]$) overlaps all $j \notin \{a, b\}$ and $H'_{i,a}{}^L$ on $[x'_i - 1, x'_i]$, and shares the vertical edge at $x'_i - 1$ with $H'_{i,b}{}^L$, forcing $y'(D'_i) = d^*$. Outgoing segments $H'_{i,b}{}^R$ (starting at $x'_i$) and $H'_{i,a}{}^R$ (starting at $x'_i + 1$) both overlap all $j \notin \{a, b\}$, avoid $d^*$ via $D'_i$ (overlap on $[x'_i, x'_i + 1]$ and vertical edge at $x'_i + 1$, respectively), and overlap each other on $[x'_i + 1, x'_i + 2]$, forcing $\{y'(H'_{i,a}{}^R), y'(H'_{i,b}{}^R)\} = \{\pi(a), \pi(b)\}$. The vertical edge at $x'_i$ joins $H'_{i,a}{}^L$ (row $\pi(a)$) to $H'_{i,b}{}^R$, forcing $y'(H'_{i,b}{}^R) = \pi(b)$ and $y'(H'_{i,a}{}^R) = \pi(a)$.

By induction, $\pi$ satisfies every triple $(a_i, b_i; c_i) \in C$. Order-compressing $\{\pi(1), \dots, \pi(n)\}$ to $\{1, \dots, n\}$ preserves all strict inequalities and yields a valid solution to $(\{1, \dots, n\}, C)$, and hence by Lemma 1 to the original Betweenness instance $(\{1, \dots, n\}, C_0)$. $\square$

---

## 6. Automated Verification (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/bannister-eppstein-simons-jgaa263-path-compaction/verify.py` (exit `0`, `real 0.04` / `user 0.03` / `sys 0.00`, pure arbitrary-precision integers, SHA-256 `e7df702d2fc54b93beaecedf0a884d5249a52524daa7193d20fb76bef207458d`).

Verbatim stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
BES12_VERIFY_OK lemma1_6/6 yes=3 no=2 odd_n5=PASS even_n6=PASS gadget_n4_k5=24/24(ok=16,fail=8) ALL_CHECKS_PASSED
```

Scope of `verify.py` (finite sanity and exact-solver checks only; does not replace the general proof above):
- `AST_SELF_AUDIT=PASS`: pure integer arithmetic (`imports=['ast', 'sys']`, no `Div`/`FloorDiv`/`Mod`/`Pow`, `fconsts=0`, `cconsts=0`, `open_calls=1`).
- `lemma1_6/6`: verifies Lemma 1 across all $6$ permutations of $\{x, y, z\}$.
- `yes=3 no=2`: builds $D$ for three YES instances (`n=3, 4`) and two NO instances (`n=3, 4`), verifies simple-path topology, valid initial $(n+2)$-row drawing, impossibility of $n$ rows, exact backtracking solvability at $k = n + 1$ iff satisfiable, and constructive $(n+1)$-row witness validity on all YES instances.
- `odd_n5=PASS even_n6=PASS`: verifies simple-path topology, valid initial $(n+2)$-row drawing, and valid constructive $(n+1)$-row compaction for odd $n = 5$ and even $n = 6$.
- `gadget_n4_k5=24/24(ok=16,fail=8)`: exhaustively checks all $24$ entering permutations of tracks $\{1, 2, 3, 4\}$ at constraint gadget $B_1$ with $k = 5$, confirming exactly one valid extension (with $Q_{1,1} = D_1 = Q_{1,2} = 5$, $P_1 = \pi(c)$, and all tracks preserved) for the $16$ permutations satisfying Non-Betweenness and zero valid extensions for the $8$ violating permutations.
