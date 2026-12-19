# Proof: Strict Separation $\mathrm{CD}_{fb} > \mathrm{CD}_f$ and $\mathrm{CD}_{fbr} > \mathrm{CD}_{fr}$ in the Circuit Diameter Hierarchy

## 1. Problem Statement and Main Theorem

In *Edges vs Circuits: a Hierarchy of Diameters in Polyhedra* (`arXiv:1409.7638v2`; *Advances in Geometry* 16(4):511–530, 2016), Borgwardt, De Loera, and Finhold establish a hierarchy of circuit distances between pairs of vertices of a polyhedron $P = \{z \in \mathbb{R}^n : A z = b,\; B z \le d\}$. Recall their verbatim definitions (`CircuitDiameterHierarchy.tex`, §1–2, L131–158 and Theorem 1, L249–251):

- The **circuits** $\mathcal{C}(A, B)$ of $P$ are the vectors $g \in \ker(A) \setminus \{0\}$ with coprime integer components such that $B g$ is support-minimal in $\{B z : z \in \ker(A) \setminus \{0\}\}$ (equivalently, the normalized potential edge directions obtained as 1-dimensional intersections of defining hyperplanes for varying right-hand sides $b, d$).
- A **circuit walk of length $k$** from vertex $v^{(1)}$ to vertex $v^{(2)}$ is a sequence $v^{(1)} = y^{(0)}, y^{(1)}, \dots, y^{(k)} = v^{(2)}$ with $y^{(i+1)} - y^{(i)} = \alpha_i g^{(i)}$ for some $g^{(i)} \in \mathcal{C}(A, B)$ and $\alpha_i > 0$ ($i = 0, \dots, k-1$).
- A circuit walk is:
  - **feasible (f)** if $y^{(i)} \in P$ for all $i = 0, \dots, k$;
  - **non-backwards (b)** if no opposite pair $g^{(i)} = -g^{(j)}$ occurs in the walk;
  - **non-repetitive (r)** if no circuit is repeated ($g^{(i)} \neq g^{(j)}$ for all $i \neq j$);
  - **sign-compatible (s)** if $(B g^{(i)})_\ell (B g^{(j)})_\ell \ge 0$ and $(B g^{(i)})_\ell (B(v^{(2)} - v^{(1)}))_\ell \ge 0$ for all $i, j, \ell$.
- The minimum length of a circuit walk satisfying a subset of these properties is denoted $\mathrm{CD}_*(v^{(1)}, v^{(2)})$ (with $\mathrm{CD}$ for unrestricted walks). A strict inequality $\mathrm{CD}_X > \mathrm{CD}_Y$ in the hierarchy means $\mathrm{CD}_X \ge \mathrm{CD}_Y$ for all polyhedra and vertex pairs, and there exists a polyhedron with a pair of vertices for which the two distances strictly differ (Theorem 1, L249–251).

Every inequality in the hierarchy of Borgwardt–De Loera–Finhold was proved strict except two, stated as their sole remaining conjecture (`CircuitDiameterHierarchy.tex`, L545):

> *In contrast we only know $\mathcal{CD}_{fb} \geq \mathcal{CD}_{f}$ and $\mathcal{CD}_{fbr} \geq \mathcal{CD}_{fr}$ when the non-backwards restriction is dropped. These are the only weak inequalities in the hierarchy, and we conjecture that these are strict as well. In Lemma~\ref{ex: 5dim}, we explain why a polytope proving this conjecture has to be of dimension five or higher.*

We prove this conjecture unconditionally by constructing an explicit 6-dimensional bounded rational polytope with 18 irredundant facets.

### Main Theorem

Let $P = \{x \in \mathbb{R}^6 : B x \le d\} \subset \mathbb{R}^6$ be the polytope defined by the 18 linear inequalities:
$$
\begin{aligned}
0 \le x_1 &\le 31, &
0 \le x_j &\le 30 && (j = 2, 3, 4, 5, 6), \\
x_1 + x_j &\le 60 && (j = 2, 3, 4), \\
-x_1 + x_5 &\le 10, &
-x_1 + x_6 &\le 10, \\
f(x) := -2 x_1 - 9 x_2 + 5 x_5 + 5 x_6 &\le 0.
\end{aligned}
$$
Then:
1. $P$ is a full-dimensional bounded 6-dimensional polytope whose 18 defining inequalities are all strictly irredundant (every inequality defines a distinct 5-dimensional facet of $P$, so $B x \le d$ is the minimal H-representation of $P$).
2. $v^{(1)} = (0, 0, 0, 0, 0, 0)$ and $v^{(2)} = (20, 30, 30, 30, 30, 30)$ are vertices of $P$.
3. The circuit distances from $v^{(1)}$ to $v^{(2)}$ satisfy the strict chain:
   $$
   \mathrm{CD}(v^{(1)}, v^{(2)}) = 3 \;<\; \mathrm{CD}_f(v^{(1)}, v^{(2)}) = \mathrm{CD}_{fr}(v^{(1)}, v^{(2)}) = 4 \;<\; \mathrm{CD}_{fb}(v^{(1)}, v^{(2)}) = \mathrm{CD}_{fbr}(v^{(1)}, v^{(2)}) = 5 \;<\; \mathrm{CD}_{fs}(v^{(1)}, v^{(2)}) = 6.
   $$
In particular, every optimal feasible circuit walk (and every optimal feasible non-repetitive circuit walk) from $v^{(1)}$ to $v^{(2)}$ is backwards. Hence $\mathrm{CD}_{fb} > \mathrm{CD}_f$ and $\mathrm{CD}_{fbr} > \mathrm{CD}_{fr}$ hold strictly, completing the strictness of the entire circuit diameter hierarchy of Borgwardt–De Loera–Finhold.

---

## 2. Geometry, Minimal H-Representation, and Vertices

Index the 18 rows $B_0, \dots, B_{17}$ of $B x \le d$ as:
- $0, 1$: $-x_1 \le 0$ and $x_1 \le 31$;
- $2j-2, 2j-1$: $-x_j \le 0$ and $x_j \le 30$ for $j = 2, 3, 4, 5, 6$;
- $12, 13, 14$: $x_1 + x_2 \le 60$, $x_1 + x_3 \le 60$, $x_1 + x_4 \le 60$;
- $15, 16$: $-x_1 + x_5 \le 10$, $-x_1 + x_6 \le 10$;
- $17$: $f(x) = -2 x_1 - 9 x_2 + 5 x_5 + 5 x_6 \le 0$.

### Proposition 1
$P$ is a bounded 6-dimensional polytope, all 18 inequalities are strictly irredundant, and $v^{(1)} = (0,0,0,0,0,0)$ and $v^{(2)} = (20,30,30,30,30,30)$ are vertices of $P$.

**Proof.**
*Boundedness:* $P \subseteq [0, 31] \times [0, 30]^5$ is compact.

*Full-dimensionality:* At $x^{\circ} = (15, 20, 15, 15, 10, 10)$, we have $x_1 = 15 \in (0, 31)$, $x_j \in (0, 30)$ for $j \ge 2$, $x_1 + x_2 = 35 < 60$, $x_1 + x_3 = x_1 + x_4 = 30 < 60$, $-x_1 + x_5 = -x_1 + x_6 = -5 < 10$, and $f(x^{\circ}) = -30 - 180 + 50 + 50 = -110 < 0$. Thus $x^{\circ}$ satisfies all 18 inequalities strictly, so $\dim(P) = 6$.

*Strict irredundancy of all 18 facets:* For each $i \in \{0, \dots, 17\}$, the explicit rational point $w^{(i)}$ in the table below satisfies $B_i w^{(i)} > d_i$ and $B_j w^{(i)} < d_j$ for all $j \neq i$ (verified by direct substitution and checked in `verify.py`):

| Facet $i$ | Inequality $B_i x \le d_i$ | Strict witness $w^{(i)}$ | Value $B_i w^{(i)}$ vs $d_i$ |
|---:|---|---|---|
| 0 | $-x_1 \le 0$ | $(-1, 20, 15, 15, 5, 5)$ | $1 > 0$ |
| 1 | $x_1 \le 31$ | $(32, 10, 10, 10, 10, 10)$ | $32 > 31$ |
| 2 | $-x_2 \le 0$ | $(15, -1, 15, 15, 1, 1)$ | $1 > 0$ |
| 3 | $x_2 \le 30$ | $(15, 31, 15, 15, 10, 10)$ | $31 > 30$ |
| 4 | $-x_3 \le 0$ | $(15, 20, -1, 15, 10, 10)$ | $1 > 0$ |
| 5 | $x_3 \le 30$ | $(15, 20, 31, 15, 10, 10)$ | $31 > 30$ |
| 6 | $-x_4 \le 0$ | $(15, 20, 15, -1, 10, 10)$ | $1 > 0$ |
| 7 | $x_4 \le 30$ | $(15, 20, 15, 31, 10, 10)$ | $31 > 30$ |
| 8 | $-x_5 \le 0$ | $(15, 20, 15, 15, -1, 10)$ | $1 > 0$ |
| 9 | $x_5 \le 30$ | $(25, 29, 15, 15, 31, 10)$ | $31 > 30$ |
| 10 | $-x_6 \le 0$ | $(15, 20, 15, 15, 10, -1)$ | $1 > 0$ |
| 11 | $x_6 \le 30$ | $(25, 29, 15, 15, 10, 31)$ | $31 > 30$ |
| 12 | $x_1 + x_2 \le 60$ | $(\frac{61}{2}, \frac{119}{4}, 15, 15, 10, 10)$ | $\frac{241}{4} > 60$ |
| 13 | $x_1 + x_3 \le 60$ | $(\frac{61}{2}, 15, \frac{119}{4}, 15, 10, 10)$ | $\frac{241}{4} > 60$ |
| 14 | $x_1 + x_4 \le 60$ | $(\frac{61}{2}, 15, 15, \frac{119}{4}, 10, 10)$ | $\frac{241}{4} > 60$ |
| 15 | $-x_1 + x_5 \le 10$ | $(5, 20, 15, 15, 16, 10)$ | $11 > 10$ |
| 16 | $-x_1 + x_6 \le 10$ | $(5, 20, 15, 15, 10, 16)$ | $11 > 10$ |
| 17 | $-2x_1 - 9x_2 + 5x_5 + 5x_6 \le 0$ | $(15, 1, 15, 15, 10, 10)$ | $61 > 0$ |

Hence no inequality is implied by the remaining 17, so every inequality defines a facet of $P$.

*Vertices:* Direct substitution shows $v^{(1)}, v^{(2)} \in P$ (at $v^{(2)}$, $x_1 + x_j = 50 < 60$, $-x_1 + x_5 = -x_1 + x_6 = 10$, and $f(v^{(2)}) = -40 - 270 + 150 + 150 = -10 < 0$).
- At $v^{(1)}$, the tight facets are $\{0, 2, 4, 6, 8, 10, 17\}$; rows $\{0, 2, 4, 6, 8, 10\}$ equal $-I_6$ of rank $6$.
- At $v^{(2)}$, the tight facets are $\{3, 5, 7, 9, 11, 15, 16\}$; rows $\{3, 5, 7, 9, 11, 15\}$ give $x_2 = x_3 = x_4 = x_5 = x_6 = 30$ and $-x_1 + x_5 = 10$, a triangular system of rank $6$.

Thus both $v^{(1)}$ and $v^{(2)}$ are vertices of $P$. $\square$

---

## 3. Exact Classification of All 88 Undirected Circuits and Monotonicity Invariants

Up to sign, the 18 rows of $B$ span exactly **12** distinct normal directions:
$$
\mathcal{N} \;=\; \bigl\{\, e_1, e_2, e_3, e_4, e_5, e_6,\; e_1 + e_2,\; e_1 + e_3,\; e_1 + e_4,\; e_1 - e_5,\; e_1 - e_6,\; (-2, -9, 0, 0, 5, 5) \,\bigr\}.
$$
Because $P$ has no equality constraints ($\ker(A) = \mathbb{R}^6$), a primitive integer vector $g \in \mathbb{Z}^6 \setminus \{0\}$ is a circuit of $P$ if and only if the rows of $\mathcal{N}$ orthogonal to $g$ have rank $5$.

### Proposition 2 (Exact Circuit Classification and Monotonicity)
1. **Factorization in $(x_3, x_4)$:** Every circuit $g = (g_1, g_2, g_3, g_4, g_5, g_6) \in \mathcal{C}(B)$ satisfies:
   - If $g_1 = 0$: either $g = \pm e_3$, $g = \pm e_4$, or $g_3 = g_4 = 0$ and $(g_2, g_5, g_6)$ is a circuit of $\{e_2, e_5, e_6, (-9, 5, 5)\}$ in $\mathbb{R}^3$. There are exactly **8** such undirected circuits:
     $$
     e_3,\; e_4,\; e_2,\; e_5,\; e_6,\; (0,0,0,0,1,-1),\; (0,5,0,0,9,0),\; (0,5,0,0,0,9).
     $$
   - If $g_1 \neq 0$: necessarily **$g_3 \in \{0, -g_1\}$** and **$g_4 \in \{0, -g_1\}$**, and $(g_1, g_2, g_5, g_6)$ is a $g_1 \neq 0$ circuit of the 4-dimensional reduced normal set
     $$
     \mathcal{N}_{\mathrm{red}} \;=\; \bigl\{\, e_1, e_2, e_5, e_6,\; e_1 + e_2,\; e_1 - e_5,\; e_1 - e_6,\; (-2, -9, 5, 5) \,\bigr\} \subset \mathbb{Z}^4.
     $$
     There are exactly **20** undirected $g_1 > 0$ circuits in $\mathcal{N}_{\mathrm{red}}$ (listed below), each yielding $4$ choices for $(g_3, g_4) \in \{0, -g_1\}^2$, hence $20 \times 4 = \mathbf{80}$ undirected circuits with $g_1 \neq 0$.
   - In total, $P$ has exactly $8 + 80 = \mathbf{88}$ undirected circuits ($176$ directed circuits $\mathcal{C}^{\pm}(B)$).
2. **Exact Monotonicity Invariants:** For every directed circuit $g \in \mathcal{C}^{\pm}(B)$ with $g_1 > 0$:
   $$
   g_5 \le g_1, \qquad g_6 \le g_1, \qquad g_1 + g_2 \ge 0.
   $$
   Equivalently, for every circuit with $g_1 < 0$: $g_5 \ge g_1$, $g_6 \ge g_1$, and $g_1 + g_2 \le 0$. Thus along any circuit step, $(x_5 - x_1)$ and $(x_6 - x_1)$ can never increase when $\Delta x_1 > 0$, and $(x_1 + x_2)$ can never decrease when $\Delta x_1 > 0$.

**Proof.**
Observe that coordinate $x_3$ has nonzero coefficient only in the two normals $\{e_3, e_1 + e_3\} \subset \mathcal{N}$, and coordinate $x_4$ has nonzero coefficient only in $\{e_4, e_1 + e_4\} \subset \mathcal{N}$.

Let $g \in \mathcal{C}(B)$ and let $Z(g) = \{u \in \mathcal{N} : u \cdot g = 0\}$, so $\operatorname{rank}(Z(g)) = 5$. Suppose $g$ is orthogonal to neither $e_3$ nor $e_1 + e_3$. Then every vector in $Z(g)$ has $0$ in coordinate $3$, so $Z(g)$ is contained in the 5-dimensional hyperplane $\{u_3 = 0\}$ and has rank $5$; hence $Z(g)^\perp = \mathbb{R} e_3$, forcing $g = \pm e_3$ (with $g_1 = 0$). By symmetry, if $g$ is orthogonal to neither $e_4$ nor $e_1 + e_4$, then $g = \pm e_4$.

For every circuit $g \neq \pm e_3, \pm e_4$, we have both $g_3 \in \{0, -g_1\}$ and $g_4 \in \{0, -g_1\}$.
- If $g_1 = 0$, this forces $g_3 = g_4 = 0$, and $e_1, e_3, e_4 \in Z(g)$ contribute rank $3$; the remaining normals orthogonal to $g$ must have rank $2$ in the 3-dimensional subspace $(x_2, x_5, x_6)$ with normals $\{e_2, e_5, e_6, (-9, 5, 5)\}$. The $\binom{4}{2} = 6$ pairs of these 4 normals are all linearly independent, yielding the 6 primitive vectors $(0,1,0,0,0,0)$, $(0,0,0,0,1,0)$, $(0,0,0,0,0,1)$, $(0,0,0,0,1,-1)$, $(0,5,0,0,9,0)$, $(0,5,0,0,0,9)$.
- If $g_1 \neq 0$ (normalize $g_1 > 0$), then $g_3 \in \{0, -g_1\}$ (so exactly one of $e_3, e_1+e_3$ lies in $Z(g)$) and $g_4 \in \{0, -g_1\}$ (so exactly one of $e_4, e_1+e_4$ lies in $Z(g)$). Since these two normals are the unique vectors in $Z(g)$ supported on coordinates $3$ and $4$, removing them leaves a rank-$3$ subset of $\mathcal{N}_{\mathrm{red}}$ orthogonal to $(g_1, g_2, g_5, g_6)$. Conversely, any primitive vector $g' = (g_1, g_2, g_5, g_6)$ with $g_1 > 0$ orthogonal to a rank-$3$ subset of $\mathcal{N}_{\mathrm{red}}$ lifts uniquely for each of the $4$ choices $(g_3, g_4) \in \{0, -g_1\}^2$ to a primitive vector in $\mathbb{Z}^6$ with rank-$5$ zero-set in $\mathcal{N}$.

We enumerate all $g_1 > 0$ circuits of $\mathcal{N}_{\mathrm{red}}$ by whether $f_{\mathrm{red}} := (-2, -9, 5, 5)$ is in the rank-$3$ orthogonal subset:
- **Not using $f_{\mathrm{red}}$ (8 circuits):** From the 6 remaining normals with $g_1 \neq 0$, namely $\{e_2, e_1+e_2\}$ (at most one orthogonal to $g'$), $\{e_5, e_1-e_5\}$ (at most one), and $\{e_6, e_1-e_6\}$ (at most one), choosing one from each pair gives $2^3 = 8$ circuits:
  $$
  (1, -s_2, s_5, s_6) \qquad \text{for } (s_2, s_5, s_6) \in \{0, 1\}^3.
  $$
- **Using $f_{\mathrm{red}}$ (12 circuits):** We pick 2 additional normals from the 3 pairs $\{e_2, e_1+e_2\}$, $\{e_5, e_1-e_5\}$, $\{e_6, e_1-e_6\}$ from 2 distinct pairs (3 choices of which pair is left free $\times 4$ choices of one normal from each of the other two pairs $= 12$):
  - Pair $\{e_5, e_1-e_5\}$ free (4 circuits): with $g_2 = 0$, $(5, 0, 2, 0)$ (if $g_6=0$) and $(5, 0, -3, 5)$ (if $g_6=g_1$); with $g_2 = -g_1$, $(5, -5, -7, 0)$ (if $g_6=0$) and $(5, -5, -12, 5)$ (if $g_6=g_1$).
  - Pair $\{e_6, e_1-e_6\}$ free (4 circuits, swapping $x_5 \leftrightarrow x_6$): $(5, 0, 0, 2)$, $(5, 0, 5, -3)$, $(5, -5, 0, -7)$, $(5, -5, 5, -12)$.
  - Pair $\{e_2, e_1+e_2\}$ free (4 circuits): $(9, -2, 0, 0)$ (if $g_5=g_6=0$), $(3, 1, 3, 0)$ (if $g_5=g_1, g_6=0$), $(3, 1, 0, 3)$ (if $g_5=0, g_6=g_1$), $(9, 8, 9, 9)$ (if $g_5=g_6=g_1$).

All 20 vectors are distinct, primitive ($\gcd = 1$), and satisfy $f_{\mathrm{red}} \cdot g' = 0$ in the second group. Direct inspection of all 20 vectors confirms $g_5 \le g_1$, $g_6 \le g_1$, and $g_1 + g_2 \ge 0$ in every case. $\square$

### Corollary 2.1 (Applicable First and Last Directions)
A directed circuit $g \in \mathcal{C}^{\pm}(B)$ can be applied with positive step length from $v^{(1)}$ iff $B_r g \le 0$ for all $r \in \{0, 2, 4, 6, 8, 10, 17\}$, i.e., $g \ge 0$ componentwise and $f(g) \le 0$. From Proposition 2, there are **exactly 11** such directions:
$$
e_3,\; e_4,\; e_2,\; (0,5,0,0,9,0),\; (0,5,0,0,0,9),\; e_1,\; (3,1,0,0,3,0),\; (3,1,0,0,0,3),\; (5,0,0,0,2,0),\; (5,0,0,0,0,2),\; (9,8,0,0,9,9).
$$
Symmetrically, $g \in \mathcal{C}^{\pm}(B)$ can be applied as a final step arriving at $v^{(2)}$ iff $B_r g \ge 0$ for all $r \in \{3, 5, 7, 9, 11, 15, 16\}$, i.e., $g_2, g_3, g_4, g_5, g_6 \ge 0$, $g_5 \ge g_1$, and $g_6 \ge g_1$. There are **exactly 29** such directions (9 with $g_1 \ge 0$ and 20 with $g_1 < 0$, the latter being the $4$ nonnegative $(g_3, g_4) \in \{0, |g_1|\}^2$ lifts of each of $(-1, 1, 0, 0)$, $(-1, 0, 0, 0)$, $(-5, 5, 7, 0)$, $(-5, 5, 0, 7)$, $(-9, 2, 0, 0)$).

---

## 4. Upper Bounds and Exact Values of $\mathrm{CD}$ and $\mathrm{CD}_{fs}$

### Proposition 3
For $v^{(1)} = (0,0,0,0,0,0)$ and $v^{(2)} = (20,30,30,30,30,30)$ in $P$:
1. $\mathrm{CD}_f(v^{(1)}, v^{(2)}) \le \mathrm{CD}_{fr}(v^{(1)}, v^{(2)}) \le 4$.
2. $\mathrm{CD}_{fb}(v^{(1)}, v^{(2)}) \le \mathrm{CD}_{fbr}(v^{(1)}, v^{(2)}) \le 5$.
3. $\mathrm{CD}_{fs}(v^{(1)}, v^{(2)}) = 6$.
4. $\mathrm{CD}(v^{(1)}, v^{(2)}) = 3$.

**Proof.**
1. **4-step feasible non-repetitive backwards circuit walk:** Consider the sequence of 4 steps using circuits $g^{(0)} = (1,0,0,0,0,0)$, $g^{(1)} = (-1,1,1,1,0,0)$, $g^{(2)} = (1,0,0,0,1,1)$, $g^{(3)} = (-1,0,0,0,0,0) = -g^{(0)}$ (all in $\mathcal{C}^{\pm}(B)$ by Proposition 2, pairwise distinct, hence non-repetitive):
   $$
   \begin{aligned}
   y^{(0)} &= (0, 0, 0, 0, 0, 0) = v^{(1)}, \\
   y^{(1)} &= y^{(0)} + 30(1, 0, 0, 0, 0, 0) = (30, 0, 0, 0, 0, 0), \\
   y^{(2)} &= y^{(1)} + 30(-1, 1, 1, 1, 0, 0) = (0, 30, 30, 30, 0, 0), \\
   y^{(3)} &= y^{(2)} + 30(1, 0, 0, 0, 1, 1) = (30, 30, 30, 30, 30, 30), \\
   y^{(4)} &= y^{(3)} + 10(-1, 0, 0, 0, 0, 0) = (20, 30, 30, 30, 30, 30) = v^{(2)}.
   \end{aligned}
   $$
   Every point $y^{(0)}, \dots, y^{(4)}$ satisfies all 18 facets: $x_1 \in \{0, 20, 30\} \subset [0, 31]$, $x_j \in \{0, 30\} \subset [0, 30]$, $x_1 + x_j \in \{0, 30, 50, 60\} \le 60$, $-x_1 + x_5 = -x_1 + x_6 \in \{-30, 0, 10\} \le 10$, and $f(y^{(0)}, \dots, y^{(4)}) = (0, -60, -270, -30, -10) \le 0$. Thus $\mathrm{CD}_f \le \mathrm{CD}_{fr} \le 4$.

2. **5-step feasible non-backwards non-repetitive circuit walk:** Consider the 5 steps using pairwise distinct, non-opposite circuits $(0,1,0,0,0,0)$, $(1,0,0,0,1,1)$, $(-1,0,1,1,0,0)$, $(0,0,1,0,0,0)$, $(0,0,0,1,0,0)$:
   $$
   \begin{aligned}
   (0,0,0,0,0,0) &\xrightarrow{+30 e_2} (0,30,0,0,0,0) \xrightarrow{+30(1,0,0,0,1,1)} (30,30,0,0,30,30) \\
   &\xrightarrow{+10(-1,0,1,1,0,0)} (20,30,10,10,30,30) \xrightarrow{+20 e_3} (20,30,30,10,30,30) \xrightarrow{+20 e_4} (20,30,30,30,30,30).
   \end{aligned}
   $$
   The values of $f$ along these 6 points are $(0, -270, -30, -10, -10, -10) \le 0$, $x_1 + x_j \le 60$, $-x_1 + x_5 = -x_1 + x_6 \in \{0, 10\} \le 10$, and all box bounds hold. Hence $\mathrm{CD}_{fb} \le \mathrm{CD}_{fbr} \le 5$.

3. **Exact sign-compatible distance $\mathrm{CD}_{fs}(v^{(1)}, v^{(2)}) = 6$:** Let $\Delta v = v^{(2)} - v^{(1)} = (20, 30, 30, 30, 30, 30)$. Then $B_r \Delta v \neq 0$ for every row $r = 0, \dots, 17$: specifically $\Delta v_j > 0$ for all $j = 1, \dots, 6$, $(\Delta v)_1 + (\Delta v)_j = 50 > 0$ ($j = 2, 3, 4$), $-(\Delta v)_1 + (\Delta v)_5 = -(\Delta v)_1 + (\Delta v)_6 = 10 > 0$, and $f(\Delta v) = -10 < 0$. A circuit $g \in \mathcal{C}^{\pm}(B)$ is sign-compatible with $\Delta v$ iff $g \ge 0$, $g_5 \ge g_1$, $g_6 \ge g_1$, and $f(g) \le 0$. Checking the 11 directions in Corollary 2.1 with $g \ge 0$ and $f(g) \le 0$, the extra condition $g_5, g_6 \ge g_1$ eliminates $e_1$, $(3,1,0,0,3,0)$, $(3,1,0,0,0,3)$, $(5,0,0,0,2,0)$, and $(5,0,0,0,0,2)$, leaving **exactly 6** sign-compatible circuits:
   $$
   e_4,\quad e_3,\quad e_2,\quad (0,5,0,0,0,9),\quad (0,5,0,0,9,0),\quad (9,8,0,0,9,9).
   $$
   These 6 vectors are linearly independent in $\mathbb{R}^6$, and the unique representation of $\Delta v$ as a linear combination of them is
   $$
   \Delta v \;=\; 30\, e_4 + 30\, e_3 + \frac{10}{9}\, e_2 + \frac{10}{9}(0,5,0,0,0,9) + \frac{10}{9}(0,5,0,0,9,0) + \frac{20}{9}(9,8,0,0,9,9),
   $$
   with all 6 coefficients strictly positive. Since every sign-compatible walk uses only these 6 circuits and all 6 coefficients are strictly positive, $\mathrm{CD}_{fs}(v^{(1)}, v^{(2)}) = 6$ (any ordering is feasible by Lemma `lem:smeansbr` of `1409.7638v2`).

4. **Exact soft circuit distance $\mathrm{CD}(v^{(1)}, v^{(2)}) = 3$:** Clearly $\Delta v = 20 e_1 + 30(-1,1,1,1,0,0) + 30(1,0,0,0,1,1)$ gives $\mathrm{CD}(v^{(1)}, v^{(2)}) \le 3$. Conversely, $\Delta v \notin \mathcal{C}^{\pm}(B)$ (it is not primitive and has all 6 coordinates positive with $x_1 < x_5 = x_6$, matching no vector in Proposition 2), and no nonnegative combination of 2 circuits equals $\Delta v$ (checked exhaustively over all $\binom{176}{2}$ pairs in `verify.py`). Thus $\mathrm{CD}(v^{(1)}, v^{(2)}) = 3$. $\square$

---

## 5. Lower Bounds $\mathrm{CD}_{fb}(v^{(1)}, v^{(2)}) \ge 5$ and $\mathrm{CD}_f(v^{(1)}, v^{(2)}) \ge 4$

### Proposition 4
There is no feasible non-backwards circuit walk of length at most $4$ from $v^{(1)}$ to $v^{(2)}$ in $P$. Consequently:
$$
\mathrm{CD}_{f}(v^{(1)}, v^{(2)}) = \mathrm{CD}_{fr}(v^{(1)}, v^{(2)}) = 4 \qquad \text{and} \qquad \mathrm{CD}_{fb}(v^{(1)}, v^{(2)}) = \mathrm{CD}_{fbr}(v^{(1)}, v^{(2)}) = 5.
$$

**Proof of the consequence from the non-existence claim.**
First, $\mathrm{CD}_{fbr} \ge \mathrm{CD}_{fb} \ge 5$, combined with Proposition 3(2), gives $\mathrm{CD}_{fb} = \mathrm{CD}_{fbr} = 5$. Second, by Lemma `ex: 5dim` of Borgwardt–De Loera–Finhold (`arXiv:1409.7638v2`, L2033–2063), any feasible circuit walk of length at most $3$ between two vertices implies the existence of a feasible non-backwards circuit walk of length at most $3$ (a 3-step backwards walk $(+\alpha_1 g, +\alpha_2 h, -\alpha_3 g)$ shortcuts by convexity of $P$ to a 2-step walk $(+(\alpha_1-\alpha_3)g, +\alpha_2 h)$ if $\alpha_1 \ge \alpha_3$, or $(+\alpha_2 h, -(\alpha_3-\alpha_1)g)$ if $\alpha_3 > \alpha_1$, since the single intermediate point lies on the segment between endpoints of the original walk). Hence the non-existence of any feasible non-backwards walk of length $\le 3$ immediately implies that no feasible walk of length $\le 3$ (backwards or non-backwards) exists, so $\mathrm{CD}_f = \mathrm{CD}_{fr} = 4$ (also checked directly over all length-$\le 3$ walks in `verify.py`).

We establish the non-existence of any feasible non-backwards circuit walk of length $\le 4$ by two complementary means: first, a complete structural reduction via the 4-dimensional projection $P_{\mathrm{red}}$ onto $(x_1, x_2, x_5, x_6)$ proving by hand why all walks using $\pm e_3$ or $\pm e_4$ fail and exhibiting the exact $(x_3, x_4)$ subset-sum obstruction for $c_{34} = 0$; second, a complete, zero-floating-point exact rational certification directly in $\mathbb{R}^6$ (`verify.py`) covering every possible non-backwards walk of length $\le 4$ with zero omissions.

---

### 5.1 Structural Reduction via the 4D Reduced Polytope $P_{\mathrm{red}}$

Define the projection $\pi: \mathbb{R}^6 \to \mathbb{R}^4$, $\pi(x_1, x_2, x_3, x_4, x_5, x_6) = (x_1, x_2, x_5, x_6)$, and the 4-dimensional reduced polytope
$$
P_{\mathrm{red}} \;=\; \left\{\, (x_1, x_2, x_5, x_6) \in \mathbb{R}^4 \;\middle|\;
\begin{array}{l}
0 \le x_1 \le 31,\quad 0 \le x_2, x_5, x_6 \le 30,\quad x_1 + x_2 \le 60,\\
-x_1 + x_5 \le 10,\quad -x_1 + x_6 \le 10,\quad -2 x_1 - 9 x_2 + 5 x_5 + 5 x_6 \le 0
\end{array}
\,\right\}.
$$
Clearly $\pi(P) \subseteq P_{\mathrm{red}}$, $\pi(v^{(1)}) = (0,0,0,0)$, and $\pi(v^{(2)}) = (20,30,30,30) =: \Delta v_{\mathrm{red}}$. By Proposition 2, for every circuit $g \in \mathcal{C}^{\pm}(B)$:
- if $g \in \{\pm e_3, \pm e_4\}$, then $\pi(g) = 0$;
- otherwise $\pi(g)$ is one of the $52$ directed circuits $\mathcal{C}^{\pm}(\mathcal{N}_{\mathrm{red}})$ of $P_{\mathrm{red}}$ (the $26$ undirected circuits listed in Proposition 2).

Let $v^{(1)} = z^{(0)} \to z^{(1)} \to \dots \to z^{(k)} = v^{(2)}$ ($k \le 4$) be any feasible non-backwards circuit walk in $P$ with step vectors $s_t = \alpha_t g^{(t)}$ ($\alpha_t > 0$) and coordinate increments $\Delta_t x_j = (s_t)_j$. Let $c_{34} := |\{t : g^{(t)} \in \{\pm e_3, \pm e_4\}\}|$ be the number of pure-$x_3$ or pure-$x_4$ steps, and define the negative $x_1$-budget
$$
N_- \;:=\; \sum_{t \,:\, \Delta_t x_1 < 0} |\Delta_t x_1|, \qquad N_+ \;:=\; \sum_{t \,:\, \Delta_t x_1 > 0} \Delta_t x_1 \;=\; N_- + 20.
$$

**Observation (The $(x_3, x_4)$ Budget Constraint).** By Proposition 2, every circuit $g \neq \pm e_3$ satisfies $g_3 \in \{0, -g_1\}$ (so $\Delta_t x_3 \le \max(0, -\Delta_t x_1)$), and every circuit $g \neq \pm e_4$ satisfies $g_4 \in \{0, -g_1\}$ (so $\Delta_t x_4 \le \max(0, -\Delta_t x_1)$). Since $x_3$ and $x_4$ each increase by $30$ from $v^{(1)}$ to $v^{(2)}$:
- If $+e_3$ is not used in the walk, then $N_- \ge 30$; similarly, if $+e_4$ is not used, then $N_- \ge 30$.

#### Sublemma 4.1 ($c_{34} \ge 2$ is impossible — no feasible 2-step walk in $P_{\mathrm{red}}$)
If $c_{34} \ge 2$, deleting the $c_{34}$ steps in $\{\pm e_3, \pm e_4\}$ leaves a feasible walk of length $\le 2$ in $P_{\mathrm{red}}$ from $(0,0,0,0)$ to $(20,30,30,30)$. No such walk exists.

**Proof.** By Corollary 2.1, the only 9 applicable first steps in $P_{\mathrm{red}}$ at $(0,0,0,0)$ are:
1. $(0,1,0,0)$: leaves remaining vector $(20, 30-\alpha, 30, 30)$ with $x_1 = 20$ and $x_5 = x_6 = 30 > 20$; by Proposition 2(2), every circuit of $P_{\mathrm{red}}$ with $g_1 > 0$ has $g_5, g_6 \le g_1$, impossible.
2. $(0,5,9,0)$ or $(0,5,0,9)$: by $x_5 \leftrightarrow x_6$ symmetry assume $(0,5,9,0)$ with $9\alpha \le 30$; leaves remaining vector $(20, 30-5\alpha, 30-9\alpha, 30)$ with $g_1 = 20 > 0$ and $g_6 = 30 > g_1$, contradicting $g_6 \le g_1$.
3. $(1,0,0,0)$: with $0 < \alpha \le 31$, leaves $(20-\alpha, 30, 30, 30)$ with $x_5 = x_6 = 30 > |20 - \alpha|$ (since $20 - \alpha \in [-11, 20)$); no circuit in Proposition 2 has $g_5 = g_6 > 0$ with $g_5 > |g_1|$ (when $g_1 = 0$, no circuit has both $g_5 > 0$ and $g_6 > 0$; when $g_1 > 0$, $g_5 \le g_1$; when $g_1 < 0$, no circuit has both $g_5 > 0$ and $g_6 > 0$).
4. $(3,1,3,0)$ or $(3,1,0,3)$: assume $(3,1,3,0)$ with $0 < 3\alpha \le 30$; leaves $(20-3\alpha, 30-\alpha, 30-3\alpha, 30)$ where $x_2 \ge 20 > 0$, $x_6 = 30 > 0$, $x_5 = 30 - 3\alpha \ge 0$, and $x_6 - x_1 = 10 + 3\alpha > 0$. If $g_1 > 0$, this contradicts $g_6 \le g_1$ (Proposition 2(2)). If $g_1 = 0$ ($\alpha = \frac{20}{3}$), the remaining vector $(0, \frac{70}{3}, 10, 30)$ has $g_5, g_6 > 0$, impossible since no $g_1 = 0$ circuit has both $g_5 > 0$ and $g_6 > 0$. If $g_1 < 0$ ($\alpha > \frac{20}{3}$): when $\alpha < 10$, both $x_5 = 30 - 3\alpha > 0$ and $x_6 = 30 > 0$, impossible since no $g_1 < 0$ circuit has both $g_5 > 0$ and $g_6 > 0$; when $\alpha = 10$, the remaining vector $(-10, 20, 0, 30) \propto (-1, 2, 0, 3)$ is not in $\mathcal{C}^{\pm}(\mathcal{N}_{\mathrm{red}})$.
5. $(5,0,2,0)$ or $(5,0,0,2)$: assume $(5,0,2,0)$ with $0 < 5\alpha \le 31$; leaves $(20-5\alpha, 30, 30-2\alpha, 30)$ with $0 < \frac{88}{5} \le x_5 < x_6 = 30$; every circuit in Proposition 2 with both $g_5 > 0$ and $g_6 > 0$ satisfies $g_5 = g_6$, impossible.
6. $(9,8,9,9)$: with $0 < 9\alpha \le 30$, leaves $(20 - 9\alpha, 30 - 8\alpha, 30 - 9\alpha, 30 - 9\alpha)$. If $\alpha < \frac{10}{3}$, then $x_5 = x_6 = 30 - 9\alpha > 0$ while $x_1 = 20 - 9\alpha < x_5$, impossible since no circuit with $g_5 = g_6 > 0$ has $g_1 < g_5$. If $\alpha = \frac{10}{3}$, the remaining vector is $(-10, \frac{10}{3}, 0, 0) \propto (-3, 1, 0, 0)$, which is not in $\mathcal{C}^{\pm}(\mathcal{N}_{\mathrm{red}})$ (the only $(-, +, 0, 0)$ circuits are $(-1, 1, 0, 0)$ and $(-9, 2, 0, 0)$). $\square$

#### Sublemma 4.2 ($c_{34} = 1$ is impossible — every feasible 3-step walk in $P_{\mathrm{red}}$ has $N_- < 30$)
If $c_{34} = 1$, at most one of $+e_3, +e_4$ is used, so the remaining $3$ steps project to a feasible 3-step walk $(s'_1, s'_2, s'_3)$ in $P_{\mathrm{red}}$ from $(0,0,0,0)$ to $(20,30,30,30)$ with $N_- \ge 30$. No such 3-step walk exists.

**Proof.** Suppose for contradiction that a feasible 3-step walk $w^{(0)} = (0,0,0,0) \to w^{(1)} \to w^{(2)} \to w^{(3)} = (20,30,30,30)$ in $P_{\mathrm{red}}$ has $N_- \ge 30$. Then $N_+ = N_- + 20 \ge 50 > 31$. Since $x_1 \in [0, 31]$, every single step satisfies $|\Delta_t x_1| \le 31$, so at least two steps have $\Delta x_1 > 0$ and one step has $\Delta x_1 < 0$.
- Step 1 cannot have $\Delta_1 x_1 < 0$ (since $x_1^{(0)} = 0$).
- If the $x_1$-sign pattern were $(+, +, -)$, then $x_1^{(2)} \le 31$ and $\Delta_3 x_1 \le -30$ would give $x_1^{(3)} \le 1 < 20$, contradiction.

Therefore the $x_1$-sign pattern is **$(+, -, +)$**, with $\Delta_2 x_1 \le -30$. Since $0 \le x_1^{(1)} \le 31$ and $0 \le x_1^{(2)} = x_1^{(1)} + \Delta_2 x_1$, we obtain:
$$
x_1^{(1)} \in [30, 31], \qquad \Delta_2 x_1 \in [-31, -30], \qquad x_1^{(2)} \in [0, 1], \qquad \Delta_3 x_1 = 20 - x_1^{(2)} \in [19, 20].
$$
Now apply Proposition 2(2) to Step 3 (which has $\Delta_3 x_1 > 0$): neither $(x_5 - x_1)$ nor $(x_6 - x_1)$ can increase during Step 3. Since $x_5^{(3)} - x_1^{(3)} = x_6^{(3)} - x_1^{(3)} = 10$ and $x_5^{(2)} - x_1^{(2)}, x_6^{(2)} - x_1^{(2)} \le 10$ by feasibility of $w^{(2)}$, equality must already hold at $w^{(2)}$:
$$
x_5^{(2)} = x_6^{(2)} = 10 + x_1^{(2)} \in [10, 11],
$$
and Step 3 must have $g_5 = g_6 = g_1 > 0$ and $g_2 \ge 0$ (so Step 3 is along $(1,0,1,1)$ or $(9,8,9,9)$).

We now check all 6 applicable first steps of $P_{\mathrm{red}}$ with $g_1 > 0$ reaching $x_1^{(1)} \in [30, 31]$:
1. $g^{(1)} = (1,0,0,0)$: then $x_5^{(1)} = x_6^{(1)} = 0$. Step 2 ($g_1 < 0$) would need $g_5 > 0$ and $g_6 > 0$ to reach $x_5^{(2)}, x_6^{(2)} \ge 10$, impossible since no $g_1 < 0$ circuit in Proposition 2 has both $g_5 > 0$ and $g_6 > 0$.
2. $g^{(1)} = (5,0,2,0)$ (or symmetrically $(5,0,0,2)$): then $x_5^{(1)} = \frac{2}{5} x_1^{(1)} \in [12, \frac{62}{5}]$ and $x_6^{(1)} = 0$. Step 2 ($g_1 < 0$, $|\Delta_2 x_1| \ge 30$) must raise $x_6$ from $0$ to $x_6^{(2)} \in [10, 11]$ while keeping $x_5^{(2)} \ge 10$. From Proposition 2, every $g_1 < 0$ circuit with $g_6 > 0$ is one of $(-5, 5, 0, 7)$, $(-5, 5, -5, 12)$, or $(-5, 0, -5, 3)$. The first two have $g_6 / |g_1| \ge \frac{7}{5}$, giving $x_6^{(2)} \ge \frac{7}{5} \cdot 30 = 42 > 30$ (infeasible); the third has $\Delta_2 x_5 = \Delta_2 x_1 \le -30$, giving $x_5^{(2)} \le \frac{62}{5} - 30 < 0$ (infeasible).
3. $g^{(1)} = (3,1,3,0)$ (or symmetrically $(3,1,0,3)$): since $x_5^{(1)} = x_1^{(1)} \le 30$ and $x_1^{(1)} \ge 30$, we have $w^{(1)} = (30, 10, 30, 0)$, which with $\Delta_2 x_1 \le -30$ and $x_1^{(2)} \ge 0$ forces $\Delta_2 x_1 = -30$ and $x_1^{(2)} = 0$. Again Step 2 must have $g_1 < 0, g_6 > 0$: $(-5, 5, 0, 7)$ and $(-5, 5, -5, 12)$ give $x_6^{(2)} \ge 42 > 30$, while $(-5, 0, -5, 3)$ drops $x_5$ by $30$, giving $x_5^{(2)} = 0 < 10$, contradiction.
4. $g^{(1)} = (9,8,9,9)$: since $x_5^{(1)} = x_1^{(1)} \le 30$ and $x_1^{(1)} \ge 30$, we have $w^{(1)} = (30, \frac{80}{3}, 30, 30)$, forcing $\Delta_2 x_1 = -30$ and $x_1^{(2)} = 0$, so Step 2 must decrease both $x_5$ and $x_6$ from $30$ to $10$ (drops of $20 < 30$). From Proposition 2, the only $g_1 < 0$ circuits with $g_5 < 0$ and $g_6 < 0$ are $(-1,0,-1,-1)$, $(-1,1,-1,-1)$, and $(-9,-8,-9,-9)$, all of which satisfy $g_5 = g_6 = g_1$, sending $x_5^{(2)} = x_6^{(2)} = 0 < 10$, contradiction.

Thus no 3-step walk in $P_{\mathrm{red}}$ achieves $N_- \ge 30$ (in fact `verify.py` confirms all 11 feasible 3-step walks in $P_{\mathrm{red}}$ satisfy $N_- = 10$). $\square$

#### Sublemma 4.3 (The Remaining Case $c_{34} = 0$ and Geometric Obstruction)
When $c_{34} = 0$, every step has $g^{(t)} \notin \{\pm e_3, \pm e_4\}$, so $N_- \ge 30$ and the projected 4-step walk in $P_{\mathrm{red}}$ from $(0,0,0,0)$ to $(20,30,30,30)$ must satisfy the following **exact subset-sum lift condition** in coordinates $x_3, x_4$:
- At every step $t$ with $\Delta_t x_1 < 0$, $\Delta_t x_3 \in \{0, |\Delta_t x_1|\}$ (and at step 1, $x_3^{(0)} = 0$ prevents $\Delta_1 x_3 < 0$; at any step with $\Delta_t x_1 > 0$, $\Delta_t x_3 \in \{0, -\Delta_t x_1\}$).

Exhaustive exact rational enumeration in $P_{\mathrm{red}}$ reveals that **only 6** feasible 4-step walks (including backwards walks!) in $P_{\mathrm{red}}$ from $(0,0,0,0)$ to $(20,30,30,30)$ even achieve $N_- \ge 30$, and every one of them has $x_1$-sign pattern $(+, -, +, -)$ with Step 3 equal to $30(1, 0, 1, 1)$:
1. $[(1,0,0,0), (-1,1,0,0), (1,0,1,1), (-1,0,0,0)]$ with unique feasible $\alpha = (30, 30, 30, 10)$: at $v^{(1)}$ the only applicable lift of $(1,0,0,0)$ is $+e_1 = (1,0,0,0,0,0)$, and after Step 2 raises $x_3 = x_4 = 30$, the only feasible lift of $(-1,0,0,0)$ at Step 4 is $-e_1 = (-1,0,0,0,0,0)$ (**backwards**!).
2. $[(1,0,0,0), (-1,1,0,0), (1,0,1,1), (-9,2,0,0)]$ with 1-parameter family $\alpha(t) = (20+7t,\; 30-2t,\; 30,\; t)$, $t \in [\frac{10}{9}, \frac{11}{9}]$: the two negative-$\Delta x_1$ step magnitudes are $|\Delta_2 x_1| = 30 - 2t \in [\frac{248}{9}, \frac{250}{9}]$ and $|\Delta_4 x_1| = 9t \in [10, 11]$; Step 3 has $\Delta_3 x_1 = +30 > 30 - 2t$, so Step 3 cannot decrease $x_3$ without violating $x_3 \ge 0$, and the subset sums $\{0,\; 9t,\; 30-2t,\; 30+7t\}$ never equal $30$ for any $t \in [\frac{10}{9}, \frac{11}{9}]$ (since $9t \le 11 < 30 - 2t \le \frac{250}{9} < 30 < \frac{340}{9} \le 30 + 7t$).
3. $[(3,1,0,3), (-1,1,0,-1), (1,0,1,1), (-1,0,0,0)]$ (and its $x_5 \leftrightarrow x_6$ twin) with unique $\alpha = (\frac{15}{2}, \frac{45}{2}, 30, 10)$: $|\Delta_2 x_1| = \frac{45}{2} < 30 = \Delta_3 x_1$, $|\Delta_4 x_1| = 10$; Step 3 cannot subtract $30$, and $\{0, 10, \frac{45}{2}, \frac{65}{2}\}$ omits $30$.
4. $[(3,1,0,3), (-1,1,0,-1), (1,0,1,1), (-9,2,0,0)]$ (and its $x_5 \leftrightarrow x_6$ twin) with unique $\alpha = (\frac{125}{18}, \frac{125}{6}, 30, \frac{10}{9})$: $|\Delta_2 x_1| = \frac{125}{6} < 30 = \Delta_3 x_1$, $|\Delta_4 x_1| = 10$; Step 3 cannot subtract $30$, and $\{0, 10, \frac{125}{6}, \frac{185}{6}\}$ omits $30$.

---

### 5.2 Complete Direct 6D Zero-Float Exact Rational Certification

To provide a self-contained, 100% airtight proof of Proposition 4 requiring no unproved case omission in $c_{34} = 0$ (and independently re-verifying $c_{34} \ge 1$ and $k \le 3$ without invoking any projection assumption), the accompanying pure-stdlib exact verifier `verify.py` (using exclusively Python `int` and `fractions.Fraction`, with zero floating-point operations) directly certifies the infeasibility of **every** non-backwards circuit walk of length $k \in \{1, 2, 3, 4\}$ in $\mathbb{R}^6$ as follows.

**Theorem (Completeness of the Exact Rational Elimination in `verify.py`).**
Let $v^{(1)} = z^{(0)} \to \dots \to z^{(k)} = v^{(2)}$ ($k \in \{1, 2, 3, 4\}$) be a minimal-length feasible non-backwards circuit walk in $P$ with steps $\alpha_j c_j$ ($\alpha_j > 0$, $c_j \in \mathcal{C}^{\pm}(B)$). Then:
1. $c_0$ lies in the set $F_1$ of 11 directions applicable at $v^{(1)}$ (Corollary 2.1), and $c_{k-1}$ lies in the set $F_2$ of 29 directions applicable into $v^{(2)}$.
2. Adjacent steps satisfy $c_j \neq \pm c_{j+1}$ (otherwise merging or cancelling reduces $k$), and no pair satisfies $c_i = -c_j$ (non-backwards).
3. For $k \in \{1, 2, 3\}$: `verify.py` directly solves the exact rational linear system $\sum_{j=0}^{k-1} \alpha_j c_j = \Delta v$ over $\mathbb{Q}$ (for $k = 3$, checking every triple $(c_0, c_1, c_2) \in F_1 \times \mathcal{C}^{\pm} \times F_2$ with $c_1 \perp \ker([c_0, c_2, \Delta v]^T)$ — which is a necessary condition for $\alpha_1 > 0$ — and including both backwards and non-backwards triples). Every consistent unique solution either has some $\alpha_j < 0$ or violates at least one of the 18 facets at an intermediate point; zero rank-deficient consistent triples exist.
4. For $k = 4$ (assuming $k \le 3$ has already been ruled out, so all four $\alpha_0, \alpha_1, \alpha_2, \alpha_3 > 0$ strictly): fix any non-opposite pair $(c_0, c_3) \in F_1 \times F_2$ ($c_0 \neq -c_3$), and compute an exact integer basis $W = \{w_1, \dots, w_d\} \subset \mathbb{Z}^6$ of $\operatorname{span}\{c_0, c_3, \Delta v\}^\perp$ via exact `Fraction` RREF. Applying $\pi_W(x) := (w_1 \cdot x, \dots, w_d \cdot x) \in \mathbb{Z}^d$ to $\alpha_0 c_0 + \alpha_1 c_1 + \alpha_2 c_2 + \alpha_3 c_3 = \Delta v$ yields the exact necessary identity
   $$
   \alpha_1 \pi_W(c_1) + \alpha_2 \pi_W(c_2) \;=\; 0 \qquad (\alpha_1, \alpha_2 > 0).
   $$
   Hence every feasible 4-tuple $(c_0, c_1, c_2, c_3)$ falls into exactly one of two disjoint, completely exhaustive cases:
   - **Case I (Anti-parallel projections):** $\pi_W(c_1) = s_1 u$ and $\pi_W(c_2) = -s_2 u$ for a primitive vector $u \in \mathbb{Z}^d \setminus \{0\}$ and positive integers $s_1, s_2 \in \mathbb{Z}_{>0}$. Then $\alpha_1 s_1 = \alpha_2 s_2$, so writing $\alpha_1 = s_2 t$ and $\alpha_2 = s_1 t$ ($t > 0$) collapses the middle two steps into $c_{12} := s_2 c_1 + s_1 c_2 \in \operatorname{span}\{c_0, c_3, \Delta v\}$. When $\operatorname{rank}(c_0, c_3, \Delta v) = 3$, expressing $c_{12} = p c_0 + q c_3 + r \Delta v$ via the exact $3 \times 3$ integer adjugate of an invertible $3 \times 3$ minor of $[c_0, c_3, \Delta v]$ yields the unique solution $t = 1/r$, $\alpha_0 = -p/r$, $\alpha_3 = -q/r$ (inconsistent if $r = 0$, negative if $r < 0$ or $p > 0$ or $q > 0$). For every nonnegative solution (checked against all 6 coordinates in exact integer arithmetic), `verify.py` verifies in exact integer arithmetic that at least one of the 18 facets is strictly violated at $z^{(1)}$, $z^{(2)}$, or $z^{(3)}$. When $\operatorname{rank}(c_0, c_3, \Delta v) < 3$ (which occurs when $c_0 = c_3$), `verify.py` invokes exact `Fraction` RREF directly.
   - **Case II (Zero projections):** $\pi_W(c_1) = \pi_W(c_2) = 0$, so $c_1, c_2 \in \operatorname{span}\{c_0, c_3, \Delta v\}$ and $\operatorname{rank}(c_0, c_1, c_2, c_3) \le 3$. For every consistent tuple, exact `Fraction` RREF produces a 1-dimensional affine solution set $\alpha(t) = p^{(0)} + t u$ ($t \in \mathbb{Q}$; `verify.py` verifies $\dim = 1$ in every consistent case, never $\ge 2$). Exact 1-dimensional Fourier–Motzkin elimination over `Fraction` on $\{\alpha(t) \ge 0,\; B(v^{(1)} + \sum_{j \le s} \alpha_j(t) c_j) \le d\;\;(s = 1, 2, 3)\}$ derives explicit exact lower and upper bounds $\ell > h$ on $t$ (equivalently, a 2-inequality exact rational Farkas certificate of infeasibility) in every single case.

Executing `verify.py` under Python `-B -W error -u` completes all 5 exact verification stages (all 18 facet irredundancy witnesses, exact enumeration and support-minimality of all 88 circuits, all upper bounds plus $\mathrm{CD} = 3$ and $\mathrm{CD}_{fs} = 6$, exhaustive direct 6D elimination across all $116{,}448$ anti-parallel pairs, $2{,}344$ zero-projection pairs, $4{,}556$ nonnegative full-rank 4-tuples, and $32$ 1-parameter rank-3 affine families, plus independent verification of Sublemmas 4.1–4.2 on $P_{\mathrm{red}}$) with exit code `0` and `ALL CHECKS PASSED`.

Combining Propositions 1–4 completes the proof of the Main Theorem. $\blacksquare$

---

## 6. Scope and Remarks

- **Exact conjecture settled:** The Main Theorem proves both conjectured strict inequalities $\mathrm{CD}_{fb} > \mathrm{CD}_f$ and $\mathrm{CD}_{fbr} > \mathrm{CD}_{fr}$ of Borgwardt–De Loera–Finhold (`arXiv:1409.7638v2`, L545) under the paper's exact definition of strict hierarchy separation (Theorem 1, L249–251: existence of a polytope and pair of vertices whose two circuit distances strictly differ). Moreover, the same single 18-facet 6-dimensional polytope $P$ realizes the four-step strict chain $\mathrm{CD} = 3 < \mathrm{CD}_f = \mathrm{CD}_{fr} = 4 < \mathrm{CD}_{fb} = \mathrm{CD}_{fbr} = 5 < \mathrm{CD}_{fs} = 6$.
- **What is not established:**
  1. *Minimal dimension:* Lemma `ex: 5dim` of `1409.7638v2` proves that any polytope separating $\mathrm{CD}_{fb} > \mathrm{CD}_f$ must have dimension $n \ge 5$. Our construction has dimension $n = 6$; whether a $5$-dimensional polytope also separates $\mathrm{CD}_{fb} > \mathrm{CD}_f$ or $\mathrm{CD}_{fbr} > \mathrm{CD}_{fr}$ remains open.
  2. *Global polytope diameter:* Following Theorem 1 and all separation lemmas of `1409.7638v2` (e.g., Lemma `ex: with repeated is stronger`, L1868), we prove strict separation for a vertex pair $(v^{(1)}, v^{(2)})$ of $P$; we do not evaluate $\max_{u, v \in V(P)} \mathrm{CD}_*(u, v)$ over all vertex pairs of $P$.
