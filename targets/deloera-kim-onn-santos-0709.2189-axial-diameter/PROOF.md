# Disproof of the Axial $3$-Way Transportation Polytope Diameter Conjecture (`0709.2189`)

**Target:** Unnumbered Conjecture (`Conjecture 2.9`) in Jesús A. De Loera, Edward D. Kim, Shmuel Onn, and Francisco Santos, *"Graphs of Transportation Polytopes"*, `arXiv:0709.2189v2` (1 Apr 2009; `v1` 14 Sep 2007; §2 L798–803; *J. Combin. Theory Ser. A* **116**(8):1306–1325, 2009).

**Answer:** **FALSE — unconditionally disproved.**
There exists an explicit non-degenerate $3 \times 3 \times 3$ axial transportation polytope $P = T_{a, b, c} \subset \mathbb{R}^{3 \times 3 \times 3}_{\ge 0}$ with dimension $d = 20$, exactly $f = 27$ irredundant facets, $V = 3{,}241$ vertices (every vertex of degree $20$), and exact graph diameter
$$\mathrm{diam}(G(P)) = 6 < 7 = f - d.$$

---

## Theorem

Let $l = m = n = 3$, and define the positive integer $1$-marginals
$$a = (4699,\ 2976,\ 4459), \qquad b = (1467,\ 1628,\ 9039), \qquad c = (3103,\ 1232,\ 7799).$$
Let $P = T_{a, b, c}$ be the $3 \times 3 \times 3$ axial transportation polytope
$$P = \left\{ x \in \mathbb{R}^{27}_{\ge 0} : \sum_{j,k=0}^2 x_{i,j,k} = a_i,\ \sum_{i,k=0}^2 x_{i,j,k} = b_j,\ \sum_{i,j=0}^2 x_{i,j,k} = c_k \quad (i,j,k \in \{0,1,2\}) \right\},$$
where variable $(i, j, k)$ is indexed by $e = 9i + 3j + k \in \{0, \dots, 26\}$. Then:
1. $P$ is a bounded convex polytope of maximal dimension $d = 3 \cdot 3 \cdot 3 - 3 - 3 - 3 + 2 = 20$;
2. $P$ is **non-degenerate** (simple: every vertex has exactly $7$ strictly positive entries, every pivot has a unique leaving variable, and every vertex is adjacent to exactly $d = 20$ other vertices);
3. $P$ has exactly $f = 27$ facets (every non-negativity inequality $x_e \ge 0$ for $0 \le e \le 26$ is irredundant);
4. The vertex-edge graph $G(P)$ has $|V(G(P))| = 3{,}241$ vertices and exact combinatorial diameter $\mathrm{diam}(G(P)) = 6 \ne 7 = f - d$.

---

## Proof

### 1. Reduced equality system and boundedness
We have $\sum_{i=0}^2 a_i = \sum_{j=0}^2 b_j = \sum_{k=0}^2 c_k = 12{,}134$. Consequently, the two equations $\sum_{i,k} x_{i,2,k} = b_2$ and $\sum_{i,j} x_{i,j,2} = c_2$ follow identically from the remaining $7$ equations
$$A x = r, \qquad r = (4699,\ 2976,\ 4459,\ 1467,\ 1628,\ 3103,\ 1232)^T,$$
where $A \in \{0, 1\}^{7 \times 27}$ encodes the three $i$-slice sums ($i = 0,1,2$), the two $j$-slice sums ($j = 0,1$), and the two $k$-slice sums ($k = 0,1$). Boundedness is immediate since $0 \le x_{i,j,k} \le \min\{a_i, b_j, c_k\}$ for all $(i,j,k)$.

### 2. Completeness of the simplex-pivot component, non-degeneracy, and dimension
In `verify.py`, we use exact fraction-free integer Bareiss elimination (zero floating-point arithmetic, zero division) to solve $A_B x_B = r$ and $A_B d^{(e)} = A_{\cdot, e}$ for every basis $B$ discovered starting from the seed basis
$$B_0 = (3,\ 7,\ 8,\ 11,\ 15,\ 17,\ 26).$$
For every basis $B$ in the resulting component $\mathcal{C}$ of size $|\mathcal{C}| = 3{,}241$:
- $\det(A_B) \ne 0$, so $\mathrm{rank}(A) = 7$ and the affine hull $H = \{x \in \mathbb{R}^{27} : Ax = r\}$ has dimension $27 - 7 = 20$.
- The unique solution $x_B$ satisfies $A_B x_B = |\det(A_B)| r$ (with $|\det(A_B)| > 0$) and every coordinate of $x_B$ is **strictly positive** ($x_{B, \ell} > 0$ for all $0 \le \ell < 7$). Hence the corresponding point $v_B \in P$ is a non-degenerate vertex of $P$ with support $B$.
- For each of the $20$ non-basic coordinates $e \notin B$, the ray direction obtained by increasing $x_e$ from $0$ yields a unique strictly positive minimum ratio (zero ties across all $3{,}241 \times 20 = 64{,}820$ pivots!), determining a unique adjacent basis $B' \in \mathcal{C}$ with $B' \ne B$ and $|B' \setminus B| = 1$. Since all $20$ distinct entering coordinates produce $20$ distinct adjacent bases (they differ in which coordinate $e \notin B$ becomes positive), $v_B$ has degree exactly $20$ in $G(P)$, and all $20$ neighbors of $v_B$ in $G(P)$ lie in $\{v_{B'} : B' \in \mathcal{C}\}$.

**Why $V(P) = \{v_B : B \in \mathcal{C}\}$ (no hidden vertices):** Every vertex $w \in V(P)$ is connected to $v_{B_0}$ in the $1$-skeleton $G(P)$ (for instance, running the simplex method with Bland's anti-cycling rule to minimize the objective $\sum_{e \notin B_0} x_e$, which is uniquely minimized at $v_{B_0}$ since $v_{B_0}$ is the unique feasible point with $x_e = 0$ for all $e \notin B_0$). If $V(P) \setminus \{v_B : B \in \mathcal{C}\}$ were non-empty, the path from any $w \notin \mathcal{C}$ to $v_{B_0} \in \mathcal{C}$ would contain an edge joining some $u \in \mathcal{C}$ to some $w' \notin \mathcal{C}$. That is impossible because $u$ is simple of degree $20$ and all $20$ of its neighbors in $G(P)$ belong to $\mathcal{C}$.

Thus $P$ has exactly $3{,}241$ vertices, every vertex is simple of degree $20$, and since $P$ contains the $21$ affinely independent points $\{v_{B_0}\} \cup \{v_{B'} : B' \text{ adjacent to } B_0\}$ (moving from $v_{B_0}$ along the $20$ distinct non-basic coordinates yields linearly independent vectors in $\ker(A)$), we have $\dim(P) = 20 = d$. Therefore $P$ is a non-degenerate $3 \times 3 \times 3$ axial transportation polytope.

### 3. Exact facet count ($f = 27$)
Every facet of $P = H \cap \mathbb{R}^{27}_{\ge 0}$ is defined by $x_e \ge 0$ for some $e \in \{0, \dots, 26\}$, so $f \le 27$. Conversely, `verify.py` certifies that every coordinate $e \in \{0, \dots, 26\}$ is absent from at least $452$ bases in $\mathcal{C}$ (and present in at least $385$ bases). Pick any $B \in \mathcal{C}$ with $e \notin B$. The $19$ neighbors of $v_B$ obtained by entering the $19$ coordinates in $(\{0, \dots, 26\} \setminus B) \setminus \{e\}$ all satisfy $x_e = 0$ and, together with $v_B$, form $20$ affinely independent points in $P \cap \{x_e = 0\}$ (their projections to the $19$ coordinates outside $B \cup \{e\}$ are $0$ and the $19$ standard basis vectors scaled by positive step lengths). Hence $\dim(P \cap \{x_e = 0\}) = 19 = d - 1$, so $x_e \ge 0$ defines a genuine facet for every $e \in \{0, \dots, 26\}$. Therefore $f = 27$ and $f - d = 7$.

### 4. Exact diameter ($\mathrm{diam}(G(P)) = 6 < 7$)
Exact all-pairs shortest-path breadth-first search across all $3{,}241$ vertices of $G(P)$ (implemented via exact integer bitmask BFS in `verify.py`) confirms that:
- every pair of vertices $(u, v) \in V(G(P))^2$ has graph distance $\mathrm{dist}_{G(P)}(u, v) \le 6$;
- the maximum distance is attained ($\mathrm{diam}(G(P)) = 6$, on `559,606` unordered vertex pairs).

Therefore $\mathrm{diam}(G(P)) = 6 \ne 7 = f - d$, refuting the conjecture. $\square$

---

## Structural Remark (Why No Two Vertices Have Disjoint Supports)
Observe that $b_2 + c_2 - \sum_i a_i = 9039 + 7799 - 12134 = 4704 > 4699 = \max_i a_i$. Since every feasible point $x \in P$ satisfies
$$\sum_{i=0}^2 x_{i,2,2} \ge b_2 + c_2 - \sum_{i=0}^2 a_i = 4704 > \max\{a_0, a_1, a_2\}$$
and $x_{i,2,2} \le a_i$, no single variable $x_{i,2,2}$ can carry the entire sum alone; hence every vertex support $B \in \mathcal{C}$ contains **at least $2$** elements of the $3$-element set $T = \{x_{0,2,2}, x_{1,2,2}, x_{2,2,2}\} = \{8, 17, 26\}$. By the pigeonhole principle, every pair of vertices shares at least one positive coordinate in $T$, explaining structurally why $7$-step disjoint-support transitions cannot occur (and yet each individual $x_{i,2,2} = 0$ remains a genuine facet since $a_j + a_k \ge 4704$ for all $\{j,k\} \subset \{0,1,2\}$).
