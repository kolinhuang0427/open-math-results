# Complete Proof: Every Closed Polyhedral $3$-Manifold in $\mathbb{R}^4$ Built of Rectangular Boxes Is Orthogonal

**Agent:** `attack-3` (`auto` / Gemini Pro Next)  
**Target:** `targets/orourke-cs0212050-3manifolds-boxes/`  
**Primary Source:** J. O'Rourke, *"$3$-Manifolds Built of Boxes"*, in E. D. Demaine & J. O'Rourke, *"Open Problems from CCCG 2002"*, `arXiv:cs/0212050v2` (`open.tex` L207–222); companion paper M. Donoso & J. O'Rourke, *"Nonorthogonal Polyhedra Built from Rectangles"*, `arXiv:cs/0110059` (`Euler.tex`).  
**Status:** **RESOLVED (AFFIRMATIVE — COMPLETE PROOF + ZERO-FLOAT AST-AUDITED VERIFIER)**

---

## 1. Problem Statement and Main Theorem

Verbatim from `arXiv:cs/0212050v2` (`open.tex` L214–222):
> *"For any polyhedral $3$-manifold homeomorphic to a sphere $\mathbb{S}^3 \subset \mathbb{R}^4$, all of whose facets are rectangular boxes, is it true that adjacent facets lie either in orthogonal $3$-flats or within the same $3$-flat? Very roughly, must a $3$-manifold built from boxes be itself orthogonal?"*

Following the standard polyhedral-manifold convention of Donoso–O'Rourke `[DO01, DO02]` (`arXiv:cs/0110059`), a **closed polyhedral $3$-manifold $M \subset \mathbb{R}^4$ built of rectangular boxes** is a finite embedded face-to-face polyhedral cell complex in $\mathbb{R}^4$ whose $3$-cells (facets) are closed rectangular boxes (isometric copies of $[0, a] \times [0, b] \times [0, c]$, $a, b, c > 0$) and whose underlying space $|M| \subset \mathbb{R}^4$ is a compact topological $3$-manifold without boundary (in particular, every rectangular $2$-face is shared by exactly two boxes, and the link $\Sigma_x = M \cap S^3(x, \varepsilon)$ of every vertex $x$ is homeomorphic to $\mathbb{S}^2$).

**Main Theorem.** *Let $M \subset \mathbb{R}^4$ be any closed polyhedral $3$-manifold all of whose facets are rectangular boxes (of arbitrary global $3$-manifold topology, in particular $M \cong \mathbb{S}^3$). Then every pair of adjacent facets of $M$ lies either in orthogonal $3$-flats or within the same $3$-flat. Equivalently, every connected component of $M$ is orthogonal (all box edges lie parallel to a single orthogonal frame of $\mathbb{R}^4$).*

### Proof Architecture

Building on the extreme-vertex red-link reduction and spherical-polygon framework initiated in [attack-5-attack.md](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/attack-5-attack.md), our proof is completely self-contained, elementary, and handles **both** arbitrary multi-octant green faces ("green hats") and arbitrary mixed $3$-cycle / $4$-cycle faces of the extreme red link $G_r(v^*)$:

1. **Extreme Red Link $G_r(v^*) \subset H_- \subset S^3$ (Theorem 2.1):** Assuming for contradiction that the closed red $2$-complex $\mathcal{R} \subset M$ is nonempty, taking an extreme vertex $v^*$ of $\mathcal{R}$ in a generic direction $\lambda \in S^3$ yields a nonempty, $2$-connected, simple planar embedded graph $G_r(v^*) \subset \Sigma_{v^*} \cong \mathbb{S}^2$ of $\frac{\pi}{2}$-arcs lying strictly in the open hemisphere $H_- = \{x \in S^3 : x \cdot \lambda < 0\}$, with $\delta(G_r) \ge 5$ and every face a simple $3$-cycle or $4$-cycle of pairwise orthogonal unit vectors in $H_-$.
2. **No Adjacent $4$-Cycle Faces & Exact $4$-Cycle Edge Classification (Theorems 2.2–2.3):** An open-semicircle overlap argument proves that **no two $4$-cycle faces of $G_r(v^*)$ can share an edge** (giving $k_v = 2 q_v$ and $d_v \ge 2 q_v$ at every vertex $v$). Furthermore, every $4$-cycle face $f = (v_1, v_2, v_3, v_4)$ has two opposite $+90^\circ$ (`R+`) vertices and two opposite $270^\circ$ (`R-`) vertices, and each edge of $f$ has exact global quadrant pair $(Q_2, Q_1)$ or $(Q_4, Q_3)$ at its `R+` and `R-` endpoints respectively.
3. **Universal Triangle-Corner Weight $W$ (Section 4.1):** Assign each triangle corner $c = (h_1, h_2)$ of $G_r(v^*)$ an explicit integer weight $W(c) \in \{-1, 0, +1\}$ that is invariant under global orientation reversal and satisfies $\sum_{c \in t} W(c) \ge 0$ on every triangle face $t \in F_3$ (Proposition 4.1).
4. **Universal Vertex Bound $\sum_{c \in v} W(c) \le 2 d_v - 12 + q_v$ (Propositions 4.2–4.3):**
   - For $d_v + 2 q_v \ge 12$ (including all $q_v \ge 3$), the trivial bound $\sum_{c \in v} W(c) \le d_v - q_v \le 2 d_v - 12 + q_v$ holds with zero geometry and zero simplicity assumptions on $C_v$.
   - The remaining non-simple/pinched configurations ($(6,2)$ gaps $(1,3)$, $(7,2)$ gaps $(2,3)$, and pinched $(9,1)$) are eliminated directly by pure combinatorics and the $5$-gon classification (Lemma 3.8).
   - For every remaining vertex, $C_v = \partial\mathrm{star}_{G_r}(v)$ is proved **simple** in $S_v^2 \cap H_-$. The gnomonic sign-automaton run bound collapses all possible violators to **$d_v + q_v \le 7$** (the 6 pairs $(5,0), (6,0), (7,0), (5,1), (6,1), (5,2)$).
   - Exhaustive classification of all local-rule / Girard / Hopf candidates across these 6 pairs yields exactly **18** canonical dihedral patterns (0 at $(7,0)$ and $(5,2)$): **14** are eliminated by 1-line integer Farkas linear combinations, and the final **4** (`S1`–`S4`) are eliminated by 3–5 line elementary cosine/trigonometric contradictions.
5. **Euler Contradiction:** Summing over all vertices and triangles yields
   $$0 \;\le\; \sum_{t \in F_3} \sum_{c \in t} W(c) \;=\; \sum_{v \in V(G_r)} \sum_{c \in v} W(c) \;\le\; \sum_{v \in V(G_r)} (2 d_v - 12 + q_v) \;=\; -24 \;<\; 0,$$
   a contradiction.

Every algebraic identity, triangle-weight check, exhaustive 14-case enumeration, and pure-integer Farkas certificate is independently audited with zero floats and zero division by [attack-3-verify.py](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/attack-3-verify.py).

---

## 2. Extreme Red Link $G_r(v^*) \subset H_- \subset S^3$ and $4$-Cycle Structure

Color each rectangular $2$-face $F$ of $M$ **red** if the two $3$-flats of its incident boxes meet at a dihedral angle $\theta \notin \frac{\pi}{2}\mathbb{Z}$, and **green** otherwise. Let $\mathcal{R} \subset M$ be the union of all closed red $2$-faces. Suppose for contradiction that $\mathcal{R} \neq \varnothing$.

### Theorem 2.1 (Extreme Red Link $G_r(v^*)$)
*Choose a generic unit vector $\lambda \in S^3$ such that $x \cdot \lambda \neq y \cdot \lambda$ for all distinct vertices $x, y$ of $M$, and let $v^* \in \mathcal{R}$ be the unique point maximizing $x \cdot \lambda$ over the compact set $\mathcal{R}$. For sufficiently small $\varepsilon > 0$, let $\Sigma_{v^*} := (M - v^*) \cap \varepsilon S^3$ scaled to the unit sphere $S^3$ ($\Sigma_{v^*} \cong \mathbb{S}^2$), and let $G_r(v^*) := ((\mathcal{R} - v^*) \cap \varepsilon S^3)/\varepsilon \subset \Sigma_{v^*}$. Then:*
1. *$G_r(v^*)$ is a nonempty finite simple embedded graph on $\Sigma_{v^*} \cong \mathbb{S}^2$ whose edges are great-circle $\frac{\pi}{2}$-arcs, all lying strictly inside the open hemisphere $H_- := \{x \in S^3 : x \cdot \lambda < 0\}$.*
2. *Every vertex $u \in V(G_r(v^*))$ has degree $\deg_{G_r}(u) \ge 5$.*
3. *$G_r(v^*)$ is $2$-connected, every face $f$ (connected component of $\Sigma_{v^*} \setminus G_r(v^*)$) is bounded by a simple $3$-cycle or simple $4$-cycle, and all vertices on $\partial f$ are pairwise orthogonal unit vectors in $H_-$.*

**Proof.**
1. *Open-hemisphere containment & simplicity:* Because $x \mapsto x \cdot \lambda$ takes distinct values on all vertices of $M$, its restriction to any closed rectangle $F \subset \mathcal{R}$ attains its unique maximum at a corner of $F$. Thus $v^*$ is a corner of every red $2$-face $F \subset \mathcal{R}$ containing $v^*$, and both edge directions $u, w \in S^3$ of $F$ at $v^*$ satisfy $u \cdot \lambda < 0$, $w \cdot \lambda < 0$, and $u \perp w$. Every point on the great-circle $\frac{\pi}{2}$-arc $[u, w] = (F - v^*) \cap S^3$ is a positive linear combination of $u$ and $w$, hence lies strictly in $H_-$. Since $u \perp w$, there are no self-loops; since two distinct red $2$-faces spanning the same orthogonal quadrant $\{v^* + \alpha u + \beta w : \alpha, \beta \ge 0\}$ would intersect in a $2$-dimensional set, contradicting embeddedness of $M$, there are no parallel edges. Thus $G_r(v^*)$ is simple.
2. *Minimum degree $\delta(G_r(v^*)) \ge 5$:* Fix $u \in V(G_r(v^*))$, corresponding to a red edge $e = [v^*, v^* + \delta u]$ of $M$. Intersecting $M$ with a small unit $2$-sphere $S_u^2 \subset u^\perp \cong \mathbb{R}^3$ centered at an interior point of $e$ gives a simple closed spherical polygon $P_e \subset S_u^2$ of great-circle $\frac{\pi}{2}$-arcs whose vertices correspond to the $2$-faces incident to $e$, with red vertices $w_1, \dots, w_k \in V(G_r(v^*)) \subset S_u^2 \cap H_-$ ($k = \deg_{G_r}(u) \ge 1$). Adjacent boxes across green $2$-faces lie in the same orthogonal frame of $\mathbb{R}^4$, so every maximal green subpath of $P_e$ lies inside a single rotated octahedron $\mathcal{O} = \{\pm b_1, \pm b_2, \pm b_3\} \subset S_u^2$.
   - If $k = 1$, all of $P_e \setminus \{w_1\}$ lies in a single octahedron $\mathcal{O}$, so both incident boxes at $w_1$ share $\mathcal{O}$, contradicting that $w_1$ is red.
   - For $k \ge 2$, consecutive red vertices $w_i, w_{i+1}$ along $P_e$ are distinct points in the same octahedron $\mathcal{O}_i \subset S_u^2$ and both lie in $H_-$. Because $H_-$ contains no antipodal pair ($w \cdot \lambda < 0$ and $(-w) \cdot \lambda < 0$ cannot both hold), $w_{i+1} \neq -w_i$, forcing $w_i \perp w_{i+1}$ for every $i = 1, \dots, k$ (indices mod $k$).
   - If $k = 2$: $w_1 \perp w_2$ uniquely determines the octahedron $\{\pm w_1, \pm w_2, \pm (w_1 \times w_2)\}$, so $\mathcal{O}_1 = \mathcal{O}_2$, making $w_1, w_2$ green, contradiction.
   - If $k = 3$: $w_1 \perp w_2 \perp w_3 \perp w_1$ forces all three octahedra to equal $\{\pm w_1, \pm w_2, \pm w_3\}$, making $w_1, w_2, w_3$ green, contradiction.
   - If $k = 4$: $w_1 \perp w_2 \perp w_3 \perp w_4 \perp w_1$ in $\mathbb{R}^3$. Since $w_2 \neq \pm w_4$ ($w_2, w_4$ are distinct points of $H_-$), $\{w_2, w_4\}^\perp$ is $1$-dimensional, forcing $w_3 = \pm w_1$, impossible for distinct points in $H_-$.
   Hence $k = \deg_{G_r}(u) \ge 5$.
3. *$2$-connectivity and $3/4$-cycle faces:* Every face $f$ (connected component of $\Sigma_{v^*} \setminus G_r(v^*)$) is a connected union of green spherical right triangles, hence lies in a single rotated $16$-cell $\mathcal{O}_f = \{\pm e_1, \pm e_2, \pm e_3, \pm e_4\} \subset S^3$. Since $H_-$ contains at most one vector from each antipodal pair $\{\pm e_i\}$, every vertex of $\partial f \cap V(G_r)$ belongs to $\mathcal{O}_f \cap H_-$, so **all vertices of $\partial f$ are pairwise orthogonal unit vectors and $|\partial f \cap V(G_r)| \le 4$**.
   - Every finite simple planar graph with minimum degree $\ge 5$ has at least $3$ distinct vertices on the boundary of every face (a face boundary with $\le 2$ vertices in a simple graph contains a vertex of degree $\le 1$).
   - If $G_r(v^*)$ were disconnected, some face $f$ would separate two components $C_1, C_2$, contributing at least $3$ distinct vertices from $C_1$ and $3$ from $C_2$, giving $|\partial f \cap V(G_r)| \ge 6 > 4$, contradiction. Thus $G_r(v^*)$ is connected.
   - If $G_r(v^*)$ had a cut-vertex $x$, let $B_1$ be a leaf block of the block-cut tree (a maximal $2$-connected subgraph attached at $x$) and $G_2 := G_r \setminus (B_1 \setminus \{x\})$. Since every vertex of $B_1 \setminus \{x\}$ has degree $\ge 5$ in $B_1$, $B_1$ is a simple $2$-connected planar graph on $\ge 6$ vertices, so its unique face $U$ containing $G_2 \setminus \{x\}$ is bounded by a simple cycle $\partial U$ with $|\partial U| \ge 3$. Likewise, $G_2$ has minimum degree $\ge 5$ on $G_2 \setminus \{x\}$ (so $G_2$ is not an isolated vertex or bridge), and its unique face $W$ containing $B_1 \setminus \{x\}$ has $|\partial W \cap V(G_2)| \ge 3$. Since $B_1 \cap G_2 = \{x\}$, the intersection $f := U \cap W$ is a single face of $G_r(v^*)$ with $\partial f = \partial U \cup \partial W$, whence $|\partial f \cap V(G_r)| = |\partial U| + |\partial W \cap V(G_2)| - 1 \ge 3 + 3 - 1 = 5 > 4$, contradiction.
   Therefore $G_r(v^*)$ is $2$-connected. In any $2$-connected simple planar graph on $\mathbb{S}^2$, every face boundary is a simple cycle of length $\ge 3$. Since $|\partial f \cap V(G_r)| \le 4$, every face is a simple $3$-cycle or simple $4$-cycle of pairwise orthogonal unit vectors in $H_-$. $\blacksquare$

### Theorem 2.2 (No Two Adjacent $4$-Cycle Faces)
*No two $4$-cycle faces of $G_r(v^*)$ share an edge. Consequently, if $v \in V(G_r(v^*))$ has degree $d_v$ and is incident to $q_v$ four-cycle faces, then the number $k_v$ of edges at $v$ belonging to a $4$-cycle face satisfies $k_v = 2 q_v$, and hence $d_v \ge 2 q_v$.*

**Proof.** Suppose two distinct $4$-cycle faces $f_1 = (v, u, w_1, a_1)$ and $f_2 = (v, u, w_2, a_2)$ share the red edge $(v, u)$. By Theorem 2.1(3), $w_1, a_1$ are orthogonal unit vectors in $\{v, u\}^\perp \cap H_-$ connected by the red $\frac{\pi}{2}$-arc $[w_1, a_1]$ of $G_r(v^*)$; likewise $w_2, a_2 \in \{v, u\}^\perp \cap H_-$ with $w_2 \perp a_2$ are connected by the red $\frac{\pi}{2}$-arc $[w_2, a_2]$.

Since $w_1 \cdot \lambda < 0$, the linear functional $x \mapsto x \cdot \lambda$ is not identically zero on the $2$-plane $\{v, u\}^\perp$, so $I := \{v, u\}^\perp \cap S^3 \cap H_-$ is an open semicircle of length $\pi$, parameterizable as $(0, \pi)$. Inside $(0, \pi)$, the two closed $\frac{\pi}{2}$-arcs $[w_1, a_1] = [\theta_1, \theta_1 + \frac{\pi}{2}]$ and $[w_2, a_2] = [\theta_2, \theta_2 + \frac{\pi}{2}]$ ($\theta_1, \theta_2 \in (0, \frac{\pi}{2})$) must overlap: assuming WLOG $\theta_1 \le \theta_2$, we have $\theta_2 < \frac{\pi}{2} < \theta_1 + \frac{\pi}{2}$, so their intersection $[\theta_2, \theta_1 + \frac{\pi}{2}]$ is an arc of strictly positive length $\frac{\pi}{2} - (\theta_2 - \theta_1) > 0$.
- If $\theta_1 < \theta_2$, two distinct red edges of $G_r(v^*)$ overlap along a nontrivial arc in $S^3$, contradicting embeddedness of $G_r(v^*)$.
- If $\theta_1 = \theta_2$, then $\{w_1, a_1\} = \{w_2, a_2\}$, so both $f_1$ and $f_2$ lie in the same $16$-cell $\{\pm v, \pm u, \pm w_1, \pm a_1\}$, making the shared edge $(v, u)$ green, contradicting $(v, u) \in E(G_r(v^*))$.

Hence no two $4$-cycle faces share an edge. Each $4$-cycle face at $v$ uses $2$ edges at $v$, and these pairs are disjoint, giving $k_v = 2 q_v \le d_v$. $\blacksquare$

### Theorem 2.3 (Global Orientation Consistency & Exact $4$-Cycle Edge Classification)
Fix an orientation of $\Sigma_{v^*} \cong \mathbb{S}^2$ and an orientation of $\mathbb{R}^4$. For each vertex $v \in V(G_r(v^*))$, let its neighbors in counterclockwise cyclic order on $\Sigma_{v^*}$ be $u_0, u_1, \dots, u_{d_v - 1}$. Let $C_v = \partial \mathrm{star}_{G_r}(v) \subset S_v^2 \cap H_-$ be the closed cyclic walk of red $\frac{\pi}{2}$-arcs obtained by connecting $u_k$ to $u_{k+1}$ via the single red arc $[u_k, u_{k+1}]$ if the face $f_k$ between $(v, u_k)$ and $(v, u_{k+1})$ is a $3$-cycle, and via the $2$-arc red path $[u_k, w_k] \cup [w_k, u_{k+1}]$ if $f_k = (v, u_k, w_k, u_{k+1})$ is a $4$-cycle.

At any vertex $y$ of $C_v$ with predecessor $x$ and successor $z$ along $C_v$ ($x \perp y \perp z$ in $S_v^2 \cap H_-$), define its **global dot sign** $\sigma_v(y) := x \cdot z$ and **global turn sign** $\tau_v(y) := \det_4(v, x, y, z)$. Classify each vertex $y$ of $C_v$:
- If $y = u_k$ (a red edge $(v, u_k)$): since $(v, u_k)$ is red, $x$ and $z$ are neither orthogonal nor collinear, so $\sigma_v(u_k) \neq 0$ and $\tau_v(u_k) \neq 0$. Assign its **local quadrant** $q_v(v, u_k) \in \{1, 2, 3, 4\}$ by:
  - `1` (`Q1`): $\tau_v > 0, \sigma_v > 0$ (angle $\in (0, \frac{\pi}{2})$);
  - `2` (`Q2`): $\tau_v > 0, \sigma_v < 0$ (angle $\in (\frac{\pi}{2}, \pi)$);
  - `3` (`Q3`): $\tau_v < 0, \sigma_v < 0$ (angle $\in (\pi, \frac{3\pi}{2})$);
  - `4` (`Q4`): $\tau_v < 0, \sigma_v > 0$ (angle $\in (\frac{3\pi}{2}, 2\pi)$).
- If $y = w_k$ (opposite $v$ on a $4$-cycle face $f_k = (v, u_k, w_k, u_{k+1})$): $u_k \perp u_{k+1}$, so $\sigma_v(w_k) = 0$ and $\tau_v(w_k) = \det_4(v, u_k, w_k, u_{k+1}) = \pm 1$. Label $w_k$ as **`R+`** ($+90^\circ$ convex) if $\tau_v(w_k) = +1$, and **`R-`** ($270^\circ$ reflex) if $\tau_v(w_k) = -1$.

*Call an edge $e \in E(G_r(v^*))$ a **$3$-edge** if both faces incident to $e$ are $3$-cycles, and a **$4$-edge** if one incident face is a $4$-cycle (by Theorem 2.2, the other incident face is necessarily a $3$-cycle). Then:*
1. *(3-edge intrinsic quadrant)* *For every $3$-edge $e = (v, u)$, $q_v(e) = q_u(e) \in \{1, 2, 3, 4\}$.*
2. *(4-cycle parity)* *On every $4$-cycle face $f = (v_1, v_2, v_3, v_4)$ (in counterclockwise order on $\Sigma_{v^*}$), two opposite vertices ($v_1, v_3$) have the same corner label (`R+` or `R-`), and the other two opposite vertices ($v_2, v_4$) have the opposite corner label.*
3. *(4-cycle edge table)* *For every $4$-edge $e = (v, u)$ belonging to a $4$-cycle $f$, let $v$ be its `R+` endpoint and $u$ its `R-` endpoint. Then the ordered pair of quadrants $(q_v(e), q_u(e))$ is ALWAYS either **`(2, 1)`** (half-edge types `A+` at $v$ and `A-` at $u$) or **`(4, 3)`** (half-edge types `B+` at $v$ and `B-` at $u$). In particular, in $C_v$ both neighbors of an `R+` vertex lie in $\{2, 4\}$ (`A+`, `B+`), and both neighbors of an `R-` vertex lie in $\{1, 3\}$ (`A-`, `B-`).*

**Proof.**
1. Let $e = (v, u)$ be shared by $3$-cycles $(v, b, u)$ and $(v, u, a)$ in counterclockwise order around $v$. Then around $u$ in counterclockwise order, $(u, a, v)$ precedes $(u, v, b)$. In $C_v$, the triple at $u$ is $(b, u, a)$, giving dot $b \cdot a$ and turn $\det_4(v, b, u, a)$. In $C_u$, the triple at $v$ is $(a, v, b)$, giving dot $a \cdot b$ and turn $\det_4(u, a, v, b) = +\det_4(v, b, u, a)$ (swapping $(u, a)$ past $(v, b)$ is an even permutation of 4 elements). Thus $q_v(e) = q_u(e)$.
2. Cyclic shifting of 4 vectors $(v_1, v_2, v_3, v_4) \mapsto (v_2, v_3, v_4, v_1)$ is an odd permutation, so $\det_4(v_2, v_3, v_4, v_1) = -\det_4(v_1, v_2, v_3, v_4)$. Repeating gives alternating signs $(+, -, +, -)$ or $(-, +, -, +)$ around $f$.
3. Let $f = (v, u_0, w_0, u_1)$ be a $4$-cycle face with $\tau_v(w_0) = \det_4(v, u_0, w_0, u_1) = +1$ (`R+` at $v$, hence `R-` at $u_0$), and let the triangle face across $(v, u_0)$ be $(v, b, u_0)$. Choose oriented orthonormal coordinates in $\mathbb{R}^4$ with $v = e_1, u_0 = e_2, w_0 = e_3, u_1 = e_4$. Since $b \in \{v, u_0\}^\perp = \mathrm{span}(w_0, u_1)$, write $b = (0, 0, \cos\psi, \sin\psi)$.
   - If $\psi \in (0, \frac{\pi}{2})$, then $b = \cos\psi\, w_0 + \sin\psi\, u_1$ lies in the open red edge $\mathrm{int}([w_0, u_1])$, contradicting embeddedness of $G_r(v^*)$.
   - If $\psi \in (\pi, \frac{3\pi}{2})$, then $b + |\cos\psi| w_0 + |\sin\psi| u_1 = 0$ with all coefficients strictly positive, contradicting $b, w_0, u_1 \in H_-$.
   - Since $(v, u_0)$ is red, $\psi \notin \frac{\pi}{2}\mathbb{Z}$.
   Hence $\psi \in (\frac{\pi}{2}, \pi) \cup (\frac{3\pi}{2}, 2\pi)$. Now evaluate the dot and turn signs directly:
   - At $u_0$ in $C_v$ (triple $b \to u_0 \to w_0$): $\sigma_v = b \cdot w_0 = \cos\psi$ and $\tau_v = \det_4(e_1, b, e_2, e_3) = \sin\psi \det_4(e_1, e_4, e_2, e_3) = +\sin\psi$.
   - At $v$ in $C_{u_0}$ (triple $u_1 \to v \to b$): $\sigma_{u_0} = u_1 \cdot b = \sin\psi$ and $\tau_{u_0} = \det_4(e_2, e_4, e_1, b) = \cos\psi \det_4(e_2, e_4, e_1, e_3) = -\cos\psi$.
   Therefore:
   - For $\psi \in (\frac{\pi}{2}, \pi)$: $(\cos\psi < 0, \sin\psi > 0)$ gives `Q2` (`A+`) at $v$, and $(\sin\psi > 0, -\cos\psi > 0)$ gives `Q1` (`A-`) at $u_0$.
   - For $\psi \in (\frac{3\pi}{2}, 2\pi)$: $(\cos\psi > 0, \sin\psi < 0)$ gives `Q4` (`B+`) at $v$, and $(\sin\psi < 0, -\cos\psi < 0)$ gives `Q3` (`B-`) at $u_0$.
   The exact same calculation on $(v, u_1)$ (with triple $w_0 \to u_1 \to c$ in $C_v$ and $c \to v \to u_0$ in $C_{u_1}$) yields the identical pairs `(2, 1)` and `(4, 3)`. $\blacksquare$

**Orientation-Reversal Symmetry:** Reversing the orientation of $\mathbb{R}^4$ (which negates $\det_4$ everywhere) induces the involution
$$\mathrm{swap}:\quad 1 \leftrightarrow 4, \quad 2 \leftrightarrow 3, \quad \mathrm{R+} \leftrightarrow \mathrm{R-}, \quad \mathrm{A+} \leftrightarrow \mathrm{B-}, \quad \mathrm{A-} \leftrightarrow \mathrm{B+}.$$
At any vertex $v$ where $C_v$ is a simple closed curve in $S_v^2 \cap H_-$, the complement $S_v^2 \setminus C_v$ consists of one small open disk $R_v \subset S_v^2 \cap H_-$ ($\mathrm{Area}(R_v) < 2\pi$) and its complement $S_v^2 \setminus \overline{R_v}$. Choosing $\epsilon_v \in \{+1, -1\}$ so that $\epsilon_v \tau_v$ matches the counterclockwise interior orientation of $R_v$, the vertex $v$'s global label sequence is either the small-side sequence of $R_v$ (if $\epsilon_v = +1$) or its $\mathrm{swap}$-image (if $\epsilon_v = -1$).

---

## 3. Geometry of Right-Edge Spherical Polygons in an Open Hemisphere

Let $P = (p_0, p_1, \dots, p_{L-1}) \subset H_+ \subset S^2$ be a closed spherical polygon of $\frac{\pi}{2}$-arcs ($p_k \cdot p_{k+1} = 0$, indices mod $L$) lying strictly in an open hemisphere $H_+ = \{x \in S^2 : x \cdot \mu > 0\}$, whose interior angles all lie in $\{Q_1, Q_2, Q_3, Q_4, R^+, R^-\}$ with no two right angles adjacent.

### Lemma 3.1 (No Adjacent Sharp Angles — Local Version)
*Let $p_0, p_1, p_2, p_3 \in S^2$ satisfy $p_0 \perp p_1 \perp p_2 \perp p_3$ such that the two open $\frac{\pi}{2}$-arcs $\mathrm{int}([p_0, p_1])$ and $\mathrm{int}([p_2, p_3])$ are disjoint. Then $(p_1, p_2)$ cannot be `(Q1, Q1)` and cannot be `(Q4, Q4)`. In particular, at every triangle corner of $G_r(v^*)$ (even if $C_v$ pinches elsewhere), no two adjacent edges around a vertex can both have local quadrant `1` or both have local quadrant `4`.*

**Proof.** Suppose $(p_1, p_2) = (Q_1, Q_1)$ (the `(Q4, Q4)` case follows by reversing orientation). Rotate $S^2$ so $p_1 = (1, 0, 0)$ and $p_2 = (0, 1, 0)$. Since both angles are convex and sharp, $p_0 = (0, c_1, s_1)$ and $p_3 = (c_2, 0, s_2)$ with $c_1, c_2, s_1, s_2 > 0$. Then
$$z := (c_2 s_1,\; c_1 s_2,\; s_1 s_2) = s_2 p_0 + c_2 s_1 p_1 = c_1 s_2 p_2 + s_1 p_3$$
has strictly positive coefficients in both $(p_0, p_1)$ and $(p_2, p_3)$, so $z/\|z\| \in \mathrm{int}([p_0, p_1]) \cap \mathrm{int}([p_2, p_3])$, a contradiction. At any triangle corner of $G_r(v^*)$, the two flanking arcs $[p_0, p_1]$ and $[p_2, p_3]$ on $C_v$ are distinct red edges of the embedded graph $G_r(v^*) \subset S^3$ (they cannot coincide, as $p_0 = p_3$ would force $p_1 \perp p_2 \perp p_0 \perp p_1$, making $(v, p_1)$ rectilinear, impossible), so their open interiors are disjoint. $\blacksquare$

### Lemma 3.2 (No Adjacent `{Q2, R+}` and `{Q3, R-}` — Local Version)
*Let $p_0, p_1, p_2, p_3 \in H_+ \subset S^2$ satisfy $p_0 \perp p_1 \perp p_2 \perp p_3$. Then $(p_1, p_2)$ cannot lie in $\{Q_2, R^+\} \times \{Q_3, R^-\}$ nor in $\{Q_3, R^-\} \times \{Q_2, R^+\}$. In particular, this holds at every triangle corner of $G_r(v^*)$.*

**Proof.** Suppose $p_1 \in \{Q_2, R^+\}$ and $p_2 \in \{Q_3, R^-\}$ (the swapped case is symmetric). Rotate $S^2$ so $p_1 = (1, 0, 0)$ and $p_2 = (0, 1, 0)$. Since $p_1$ is convex obtuse/right and $p_2$ is reflex obtuse/right, $p_0$ and $p_3$ lie on opposite sides of $\mathrm{span}(p_1, p_2)$ with $p_0 \cdot p_2 \le 0$ and $p_1 \cdot p_3 \le 0$, so WLOG $p_0 = (0, -c_1, s_1)$ and $p_3 = (-c_2, 0, -s_2)$ with $c_1, c_2 \ge 0$ and $s_1, s_2 > 0$. Then
$$s_1 c_2 p_1 + s_2 c_1 p_2 + s_2 p_0 + s_1 p_3 = (0, 0, 0)$$
with $s_1 c_2, s_2 c_1 \ge 0$ and $s_1, s_2 > 0$. Taking the dot product with $\mu$ (where $p_i \cdot \mu > 0$ for all $i$) gives a strictly positive left-hand side equal to $0$, contradiction. $\blacksquare$

### Lemma 3.3 (Gnomonic Projection, Sign Automaton, & Hopf–Umlaufsatz Identity)
*Assume $P = (p_0, \dots, p_{L-1}) \subset H_+ \subset S^2$ is **simple** and oriented counterclockwise around its small interior disk $R \subset H_+$. Choose a generic pole $p_* \in U(P) := \{x \in S^2 : x \cdot p_k > 0\;\forall k\}$ avoiding all finitely many great circles spanned by edges $[p_k, p_{k+1}]$. Gnomonic projection from $p_*$ onto $T_{p_*} S^2 \cong \mathbb{R}^2$ maps $P$ to a simple closed counterclockwise polygon $(w_0, \dots, w_{L-1}) \subset \mathbb{R}^2 \setminus \{0\}$ satisfying $w_k \cdot w_{k+1} = -1$ and $w_k \times w_{k+1} \neq 0$ for all $k$. Set:*
- $s_k := \mathrm{sgn}(w_k \times w_{k+1}) \in \{+1, -1\}$, $p := \#\{k : s_k = +1\}$, $m := \#\{k : s_k = -1\} = L - p$;
- $r_k := \|w_k\| > 0$, central angle $\theta_k := \angle(w_k, w_{k+1}) \in (\frac{\pi}{2}, \pi)$, $\alpha_k := \pi - \theta_k \in (0, \frac{\pi}{2})$, $t_k := \tan\alpha_k > 0$, $\sec\alpha_k = \sqrt{1 + t_k^2}$ (so $r_k r_{k+1} = \sec\alpha_k$);
- $W \in \{0, 1\}$, the winding number of $P$ around $0$ ($W = 1$ if $0 \in \mathrm{int}(P)$, $W = 0$ if $0 \notin \mathrm{int}(P)$).

*Then:*
1. *(Sign Automaton)* *Every `Q2` or `R+` vertex has $(s_{k-1}, s_k) = (+, +)$; every `Q3` or `R-` vertex has $(s_{k-1}, s_k) = (-, -)$; no `Q1` vertex has $(-, -)$; no `Q4` vertex has $(+, +)$.*
2. *(Hopf–Umlaufsatz Identity)* *Let $\#\mathrm{ref}(P) := n_3 + n_4 + n_{R^-}$ be the number of reflex vertices. Then*
   $$\#\mathrm{ref}(P) \;=\; m + W - 1.$$
3. *(Angle Closure)* *We have $p \ge 1$, $m \ge 1$, $2p - m > 4W$, $p - 2m < 4W$, and*
   $$\sum_{k=0}^{L-1} s_k \alpha_k \;=\; (p - m - 2W)\pi \qquad \Bigl(\text{equivalently, } \sum_{k=0}^{L-1} s_k \tilde{\alpha}_k = 2(p - m - 2W) \text{ for } \tilde{\alpha}_k := \tfrac{2}{\pi}\alpha_k \in (0, 1)\Bigr).$$

**Proof.**
Since $w_k \cdot w_{k+1} = -1 < 0$, the directed edge $e_k = w_{k+1} - w_k$ always points into $\{x \cdot w_k < 0\}$, so the signed angle $\beta_k \in (-\pi, \pi)$ from ray $0 \to w_k$ to $e_k$ lies in $(\frac{\pi}{2}, \pi)$ if $s_k = +1$ and in $(-\pi, -\frac{\pi}{2})$ if $s_k = -1$. Likewise, the signed angle $\gamma_k \in (-\frac{\pi}{2}, \frac{\pi}{2})$ from ray $0 \to w_{k+1}$ to $e_k$ lies in $(0, \frac{\pi}{2})$ if $s_k = +1$ and in $(-\frac{\pi}{2}, 0)$ if $s_k = -1$. In triangle $(0, w_k, w_{k+1})$, angle sum gives $s_k \theta_k = \beta_k - \gamma_k$ identically in both sign cases.

At vertex $w_k$, the exterior turning angle $\tau_k \in (-\pi, \pi)$ from $e_{k-1}$ to $e_k$ satisfies $\tau_k \equiv \beta_k - \gamma_{k-1} \pmod{2\pi}$:
- If $(s_{k-1}, s_k) = (+, +)$: $\beta_k \in (\frac{\pi}{2}, \pi)$ and $\gamma_{k-1} \in (0, \frac{\pi}{2})$, so $\beta_k - \gamma_{k-1} \in (0, \pi)$, hence $\tau_k = \beta_k - \gamma_{k-1} > 0$ (**convex**, so $w_k \in \{Q_1, Q_2, R^+\}$).
- If $(s_{k-1}, s_k) = (-, -)$: $\beta_k - \gamma_{k-1} \in (-\pi, 0)$, hence $\tau_k = \beta_k - \gamma_{k-1} < 0$ (**reflex**, so $w_k \in \{Q_3, Q_4, R^-\}$).
- If $(s_{k-1}, s_k) = (+, -)$: $\beta_k - \gamma_{k-1} \in (-\frac{3\pi}{2}, -\frac{\pi}{2})$. Thus $\tau_k = \beta_k - \gamma_{k-1} + 2\pi > 0$ if $w_k$ is convex ($c_{+-}$ times) and $\tau_k = \beta_k - \gamma_{k-1} < 0$ if $w_k$ is reflex ($r_{+-}$ times). Moreover, $w_{k-1}$ and $w_{k+1}$ lie on the same side of $\mathbb{R} w_k$ with $\angle(w_{k-1}, w_{k+1}) = |\theta_{k-1} - \theta_k| < \frac{\pi}{2}$, so $w_{k-1} \cdot w_{k+1} > 0 > -1$, hence $p_{k-1} \cdot p_{k+1} > 0$ ($w_k \in \{Q_1, Q_4\}$).
- If $(s_{k-1}, s_k) = (-, +)$: $\beta_k - \gamma_{k-1} \in (\frac{\pi}{2}, \frac{3\pi}{2})$. Thus $\tau_k = \beta_k - \gamma_{k-1} > 0$ if $w_k$ is convex ($c_{-+}$ times) and $\tau_k = \beta_k - \gamma_{k-1} - 2\pi < 0$ if $w_k$ is reflex ($r_{-+}$ times); again $w_k \in \{Q_1, Q_4\}$.

This proves (1). For (2), summing $\tau_k$ over $k = 0, \dots, L-1$ and applying Hopf's Umlaufsatz ($\sum \tau_k = 2\pi$) together with $\sum (\beta_k - \gamma_k) = \sum s_k \theta_k = 2\pi W$ yields
$$2\pi = \sum_{k=0}^{L-1} \tau_k = \sum_{k=0}^{L-1} (\beta_k - \gamma_k) + 2\pi(c_{+-} - r_{-+}) = 2\pi W + 2\pi(c_{+-} - r_{-+}),$$
so $c_{+-} - r_{-+} = 1 - W$. Letting $t$ be the number of maximal $-$ runs (so $c_{+-} + r_{+-} = t$), the total number of reflex flip vertices is $r_{+-} + r_{-+} = (t - c_{+-}) + r_{-+} = t + W - 1$. Adding the $m - t$ interior `(-, -)` reflex vertices gives $\#\mathrm{ref}(P) = (m - t) + (t + W - 1) = m + W - 1$.

For (3), $2\pi W = \sum s_k (\pi - \alpha_k) = (p - m)\pi - \sum s_k \alpha_k$ gives $\sum s_k \alpha_k = (p - m - 2W)\pi$. Since each $\alpha_k \in (0, \frac{\pi}{2})$, we have $-m \frac{\pi}{2} < \sum s_k \alpha_k < p \frac{\pi}{2}$, yielding $2p - m > 4W$ and $p - 2m < 4W$. In particular $p = 0$ gives $-m > 4W \ge 0$ (impossible), and $m = 0$ gives $L = p < 4W \le 4$ (impossible for $L \ge 5$). $\blacksquare$

### Lemma 3.4 (Sign-Flip Angle Lemma)
*At every sign-flip vertex $w_k$ ($s_{k-1} \neq s_k$), let $\alpha_+$ be the $\alpha$-angle of its incident $+$ edge and $\alpha_-$ the $\alpha$-angle of its incident $-$ edge. Then:*
$$w_k = Q_1 \iff \alpha_+ > \alpha_-, \qquad w_k = Q_4 \iff \alpha_- > \alpha_+.$$

**Proof.** Rotate $\mathbb{R}^2$ so $w_k = (r_k, 0)$ with $r_k > 0$. Since $w_{k-1} \cdot w_k = w_{k+1} \cdot w_k = -1$, we have $w_{k-1} = (-1/r_k, y_{k-1})$ and $w_{k+1} = (-1/r_k, y_{k+1})$. Direct calculation gives
$$(w_k - w_{k-1}) \times (w_{k+1} - w_k) \;=\; \frac{1 + r_k^2}{r_k}(y_{k+1} - y_{k-1}).$$
For a `(-, +)` flip ($s_{k-1} = -1, s_k = +1$): $y_{k-1} = \frac{1}{r_k}\tan\alpha_- > 0$ and $y_{k+1} = \frac{1}{r_k}\tan\alpha_+ > 0$, so $y_{k+1} - y_{k-1} = \frac{1}{r_k}(\tan\alpha_+ - \tan\alpha_-)$. For a `(+, -)` flip ($s_{k-1} = +1, s_k = -1$): $y_{k-1} = -\frac{1}{r_k}\tan\alpha_+ < 0$ and $y_{k+1} = -\frac{1}{r_k}\tan\alpha_- < 0$, so again $y_{k+1} - y_{k-1} = \frac{1}{r_k}(\tan\alpha_+ - \tan\alpha_-)$. Since $\tan$ is strictly increasing on $(0, \frac{\pi}{2})$, $w_k$ is convex (`Q1`, left turn $> 0$) iff $\alpha_+ > \alpha_-$, and reflex (`Q4`, right turn $< 0$) iff $\alpha_- > \alpha_+$. $\blacksquare$

### Lemma 3.5 (Radius and Angle-Sum Bounds at Obtuse and Right Vertices)
1. *At every vertex $w_k \in \{Q_2, Q_3\}$, we have the strict inequality*
   $$r_k^2 \;<\; t_{k-1} t_k - 1 \;=\; \sec\alpha_{k-1}\sec\alpha_k\bigl(-\cos(\alpha_{k-1} + \alpha_k)\bigr).$$
   *At every vertex $w_k \in \{R^+, R^-\}$, exact equality $r_k^2 = t_{k-1} t_k - 1$ holds. In all four cases ($w_k \in \{Q_2, Q_3, R^+, R^-\}$), $r_k^2 > 0$ implies $t_{k-1} t_k > 1$, hence strictly:*
   $$\alpha_{k-1} + \alpha_k \;>\; \tfrac{\pi}{2} \qquad (\tilde{\alpha}_{k-1} + \tilde{\alpha}_k > 1).$$
2. *At every adjacent pair $(w_k, w_{k+1})$ belonging to $\{Q_2, R^+\}^2$ or $\{Q_3, R^-\}^2$ (not both right-angled), we have strictly:*
   $$\alpha_{k-1} + \alpha_k + \alpha_{k+1} \;>\; \pi \qquad (\tilde{\alpha}_{k-1} + \tilde{\alpha}_k + \tilde{\alpha}_{k+1} > 2).$$

**Proof.**
1. By Lemma 3.3(1), $s_{k-1} = s_k$. Rotating so $w_k = (r_k, 0)$ places $w_{k-1} = (-1/r_k, \mp t_{k-1}/r_k)$ and $w_{k+1} = (-1/r_k, \pm t_k/r_k)$, so
   $$w_{k-1} \cdot w_{k+1} + 1 \;=\; \frac{r_k^2 + 1 - t_{k-1} t_k}{r_k^2}.$$
   In gnomonic coordinates, $p_{k-1} \cdot p_{k+1} = (w_{k-1} \cdot w_{k+1} + 1) / \sqrt{(1+r_{k-1}^2)(1+r_{k+1}^2)}$, which is $< 0$ for $w_k \in \{Q_2, Q_3\}$ and $= 0$ for $w_k \in \{R^+, R^-\}$. This yields $r_k^2 < t_{k-1} t_k - 1$ (resp. $=$). The identity $t_{k-1} t_k - 1 = (\sin\alpha_{k-1}\sin\alpha_k - \cos\alpha_{k-1}\cos\alpha_k)/(\cos\alpha_{k-1}\cos\alpha_k) = \sec\alpha_{k-1}\sec\alpha_k(-\cos(\alpha_{k-1}+\alpha_k))$ implies $-\cos(\alpha_{k-1}+\alpha_k) > 0$, hence $\alpha_{k-1}+\alpha_k > \frac{\pi}{2}$.
2. Multiplying $0 < r_k^2 \le t_{k-1} t_k - 1$ and $0 < r_{k+1}^2 \le t_k t_{k+1} - 1$ (with at least one strict) yields
   $$1 + t_k^2 = \sec^2\alpha_k = r_k^2 r_{k+1}^2 < (t_{k-1} t_k - 1)(t_k t_{k+1} - 1).$$
   Subtracting $1 + t_k^2$ gives $0 < t_k(t_{k-1} t_k t_{k+1} - t_{k-1} - t_k - t_{k+1})$, so $t_{k-1} + t_k + t_{k+1} - t_{k-1} t_k t_{k+1} < 0$. Therefore
   $$\sin(\alpha_{k-1} + \alpha_k + \alpha_{k+1}) = \cos\alpha_{k-1}\cos\alpha_k\cos\alpha_{k+1}\bigl(t_{k-1} + t_k + t_{k+1} - t_{k-1} t_k t_{k+1}\bigr) < 0.$$
   Since $\alpha_{k-1} + \alpha_k > \frac{\pi}{2}$ and $\alpha_j \in (0, \frac{\pi}{2})$, we have $\alpha_{k-1} + \alpha_k + \alpha_{k+1} \in (\frac{\pi}{2}, \frac{3\pi}{2})$, where $\sin < 0$ implies $\alpha_{k-1} + \alpha_k + \alpha_{k+1} > \pi$. $\blacksquare$

### Lemma 3.6 (No `(Q2, Q1, Q2)` and No `(Q3, Q4, Q3)` on $S^2$)
*No simple closed spherical polygon of $\frac{\pi}{2}$-arcs on $S^2$ contains three consecutive vertices of quadrants `(2, 1, 2)` or `(3, 4, 3)`.*

**Proof.** Suppose $(p_1, p_2, p_3)$ has quadrants `(2, 1, 2)` (the `(3, 4, 3)` case follows by reversing orientation), with neighbors $p_0 \perp p_1$ and $p_4 \perp p_3$. Rotate $S^2$ so $p_2 = (0, 0, 1)$, $p_1 = (0, 1, 0)$, and $p_3 = (\sin\beta, \cos\beta, 0)$ with $\beta \in (0, \frac{\pi}{2})$ (since $p_2 = Q_1$). Since $p_1 = Q_2$ and $p_3 = Q_2$, we have $p_0 = (s_1, 0, -c_1)$ and $p_4 = (-s_3\cos\beta, s_3\sin\beta, -c_3)$ with $s_1, c_1, s_3, c_3 > 0$ (and $s_i^2 + c_i^2 = 1$). Let $n_0 := p_0 \times p_1 = (c_1, 0, s_1)$ and $n_3 := p_3 \times p_4 = (-c_3\cos\beta, c_3\sin\beta, s_3)$ be the plane normals of the edges $[p_0, p_1]$ and $[p_3, p_4]$, and define
$$v := n_3 \times n_0 = \bigl(s_1 c_3 \sin\beta,\; s_1 c_3 \cos\beta + c_1 s_3,\; -c_1 c_3 \sin\beta\bigr).$$
Then $v \perp n_0$ and $v \perp n_3$, while direct evaluation gives
$$v \cdot p_0 = c_3 \sin\beta > 0, \quad v \cdot p_1 = s_1 c_3 \cos\beta + c_1 s_3 > 0, \quad v \cdot p_3 = s_1 c_3 + c_1 s_3 \cos\beta > 0, \quad v \cdot p_4 = c_1 \sin\beta > 0.$$
Hence $v/\|v\| \in \mathrm{int}([p_0, p_1]) \cap \mathrm{int}([p_3, p_4])$, contradicting simplicity. $\blacksquare$

### Lemma 3.7 (Girard Bounds and Radius/Cosine Identities)
*For any simple $P \subset H_+$ of length $L$ with at least one non-right angle:*
1. *(Girard Bounds)* *Since $0 < \mathrm{Area}(R) < 2\pi$ and $\sum \angle(p_k) = (L - 2)\pi + \mathrm{Area}(R) \in ((L-2)\pi, L\pi)$:*
   $$n_1 + 2 n_2 + 3 n_3 + 4 n_4 + n_{R^+} + 3 n_{R^-} > 2L - 4, \qquad n_2 + 2 n_3 + 3 n_4 + n_{R^+} + 3 n_{R^-} < 2L.$$
2. *(Even-$L$ Cosine Product)* *If $L$ is even, $\prod_{k \text{ even}} r_k r_{k+1} = \prod_{k \text{ odd}} r_k r_{k+1}$ gives:*
   $$\prod_{k \text{ even}} \cos\alpha_k \;=\; \prod_{k \text{ odd}} \cos\alpha_k.$$
3. *(Odd-$L$ Radius Formula)* *If $L$ is odd, for every vertex index $k$:*
   $$r_k^2 \;=\; \frac{\prod_{j=0,\, j \text{ even}}^{L-1} \sec\alpha_{k+j}}{\prod_{j=1,\, j \text{ odd}}^{L-2} \sec\alpha_{k+j}}.$$

**Proof.** Immediate from Girard's theorem ($\mathrm{Area}(R) < \mathrm{Area}(H_+) = 2\pi$) and telescoping $r_k r_{k+1} = \sec\alpha_k = 1/\cos\alpha_k$. $\blacksquare$

### Lemma 3.8 (Unique Simple $5$-gon Pattern in $H_+$)
*Every simple closed spherical $5$-gon $P = (p_0, \dots, p_4) \subset H_+ \subset S^2$ of $\frac{\pi}{2}$-arcs with non-rectilinear angles has cyclic quadrant pattern `(1, 2, 2, 1, 4)` on its small side $R \subset H_+$ (and `(4, 3, 3, 4, 1)` on $S^2 \setminus R$).*

**Proof.** Rotate $S^2$ so $p_0 = (1, 0, 0)$, $p_1 = (0, 1, 0)$, $p_2 = (\cos\alpha, 0, \sin\alpha)$, $p_4 = (0, \cos\beta, \sin\beta)$, and $p_3 = \varepsilon(p_2 \times p_4)/N$ ($\varepsilon = \pm 1$, $N = \|p_2 \times p_4\| > 0$), where $p_2 \times p_4 = (-\sin\alpha\cos\beta, -\cos\alpha\sin\beta, \cos\alpha\cos\beta)$. The five cosines $c_k := p_{k-1} \cdot p_{k+1}$ are
$$c_0 = \cos\beta,\quad c_1 = \cos\alpha,\quad c_2 = -\frac{\varepsilon}{N}\cos\alpha\sin\beta,\quad c_3 = \sin\alpha\sin\beta,\quad c_4 = -\frac{\varepsilon}{N}\sin\alpha\cos\beta,$$
satisfying $c_0 c_1 c_2 c_3 c_4 = +\frac{\varepsilon^2}{N^2}\cos^2\alpha\cos^2\beta\sin^2\alpha\sin^2\beta > 0$, so the number of negative $c_k$'s (`Q2`/`Q3`) is $0$, $2$, or $4$.
- **$0$ negatives:** All $5$ vertices lie in $\{Q_1, Q_4\}$; on an odd $5$-cycle two adjacent vertices match, contradicting Lemma 3.1.
- **$4$ negatives:** By cyclic symmetry set $c_3 = \sin\alpha\sin\beta > 0$ (WLOG $\sin\alpha, \sin\beta > 0$), so $\cos\alpha < 0$, $\cos\beta < 0$, and $c_2 < 0 \implies \varepsilon = -1$, giving $p_3 = (-A, -B, -C)/N$ with $A, B, C > 0$. Then $\bigl(A + C|\cos\alpha|/\sin\alpha\bigr) p_0 + B p_1 + (C/\sin\alpha) p_2 + N p_3 = 0$ with all coefficients $> 0$, contradicting $P \subset H_+$.
- **$2$ non-adjacent negatives:** Set $c_3 < 0$ (WLOG $\sin\alpha > 0, \sin\beta < 0$), $c_0 = \cos\beta > 0$, $c_1 = \cos\alpha < 0$; then $c_2 > 0 \implies \varepsilon = -1$, so $p_3 = (A, B, C)/N$ with $A, B, C > 0$. Then $|\sin\beta| p_3 + (C/N) p_4$ has $z = 0$ and strictly positive $x, y$, giving a strict intersection in $\mathrm{int}([p_0, p_1]) \cap \mathrm{int}([p_3, p_4])$, contradicting simplicity.
- **$2$ adjacent negatives:** Set $c_0 = \cos\beta < 0, c_1 = \cos\alpha < 0$, $\sin\alpha, \sin\beta > 0$; then $c_2 > 0 \implies \varepsilon = +1$, placing $p_3$ in the positive octant. Direct evaluation of the five turn signs $\det_3(p_{k-1}, p_k, p_{k+1})$ yields $(+, +, +, -, +)$: $p_0, p_1 = Q_2$, $p_2, p_4 = Q_1$, $p_3 = Q_4$, i.e. cyclic pattern `(1, 2, 2, 1, 4)` (whose area $< 2\pi$ confirms it is the small side $R$). $\blacksquare$

---

## 4. Universal Triangle-Corner Discharging and Proof of the Main Theorem

Let $G_r(v^*)$ have $V$ vertices, $E$ edges, $F_3$ triangular faces, and $F_4$ four-cycle faces. By Euler's formula on $\Sigma_{v^*} \cong \mathbb{S}^2$ ($V - E + F_3 + F_4 = 2$), handshaking ($2E = 3 F_3 + 4 F_4 \implies F_3 + F_4 = \frac{1}{3}(2E - F_4)$), and $\sum_{v} q_v = 4 F_4$:
$$12 = 6V - 6E + 6(F_3 + F_4) = 6V - 2E - 2 F_4 = \sum_{v \in V(G_r)} (6 - d_v) - \tfrac{1}{2}\sum_{v \in V(G_r)} q_v,$$
which multiplies by $-2$ to give the exact Euler identity:
$$\sum_{v \in V(G_r)} \bigl(2 d_v - 12 + q_v\bigr) \;=\; -24. \tag{4.1}$$

### 4.1 Universal Triangle-Corner Weight $W$

Every triangle face $t \in F_3$ has three corners; each corner $c = (h_1, h_2)$ at a vertex $v$ consists of an unordered pair of adjacent half-edges of $G_r(v^*)$ at $v$, labeled from $\{\text{`1`}, \text{`2`}, \text{`3`}, \text{`4`}, \text{`A+`}, \text{`A-`}, \text{`B+`}, \text{`B-`}\}$ per Theorem 2.3 (where `1`–`4` are $3$-edges and `A+`/`A-`/`B+`/`B-` are $4$-edges). Define the **universal corner weight** $W(c) \in \{-1, 0, +1\}$ by:
$$W(c) \;:=\; \begin{cases}
-1 & \text{if } c = (\text{`1`}, \text{`4`}), \\
+1 & \text{if } c \in \bigl\{(\text{`1`}, \text{`3`}),\; (\text{`2`}, \text{`4`}),\; (\text{`1`}, \text{`B+`}),\; (\text{`4`}, \text{`A-`})\bigr\}, \\
0  & \text{for every other corner } c.
\end{cases} \tag{4.2}$$

Observe that $W$ is **manifestly invariant** under the global orientation-reversal involution $\mathrm{swap}$ (`1 <-> 4`, `2 <-> 3`, `A+ <-> B-`, `A- <-> B+`).

### Proposition 4.1 (Triangle Nonnegativity)
*For every triangular face $t \in F_3$ of $G_r(v^*)$,*
$$\sum_{c \in t} W(c) \;\ge\; 0.$$

**Proof.** A corner of $t$ has $W(c) = -1$ only if it is `('1', '4')`, which requires $t$ to contain a `Q1` $3$-edge $e_1$ and a `Q4` $3$-edge $e_2$. By Lemma 3.1, no triangle has two `Q1` edges or two `Q4` edges, so $t$ has at most one `('1', '4')` corner. If $t$ has no `('1', '4')` corner, every corner of $t$ has $W(c) \ge 0$ and the sum is $\ge 0$. Suppose $t$ has $e_1 = \text{`1`}$, $e_2 = \text{`4`}$, and third edge $e_3$. Check all possible types of $e_3$:
- $e_3 = \text{`1`}$ or $e_3 = \text{`4`}$: forbidden by Lemma 3.1 (creates a `(1, 1)` or `(4, 4)` corner).
- $e_3 = \text{`2`}$: the three corners are `('1','4')` ($-1$), `('1','2')` ($0$), `('2','4')` ($+1$), sum $= 0$.
- $e_3 = \text{`3`}$: the three corners are `('1','4')` ($-1$), `('1','3')` ($+1$), `('3','4')` ($0$), sum $= 0$.
- $e_3 = \text{`A`}$ (`A+` has local quadrant `2`; `A-` has local quadrant `1`): by Lemma 3.1, `A-` cannot meet $e_1 = \text{`1`}$, so `A+` meets $e_1$ and `A-` meets $e_2$. The corners are `('1','4')` ($-1$), `('1','A+')` ($0$), `('4','A-')` ($+1$), sum $= 0$.
- $e_3 = \text{`B`}$ (`B+` has local quadrant `4`; `B-` has local quadrant `3`): by Lemma 3.1, `B+` cannot meet $e_2 = \text{`4`}$, so `B+` meets $e_1$ and `B-` meets $e_2$. The corners are `('1','4')` ($-1$), `('1','B+')` ($+1$), `('4','B-')` ($0$), sum $= 0$.

In every case $\sum_{c \in t} W(c) \ge 0$. $\blacksquare$

### Proposition 4.2 (Reduction to Simple $C_v$ with $d_v + q_v \le 7$)
*For every vertex $v \in V(G_r(v^*))$, define its target inequality*
$$\sum_{c \in v} W(c) \;\le\; 2 d_v - 12 + q_v. \tag{4.3}$$
*Then (4.3) holds unconditionally whenever $C_v$ is non-simple (pinched) OR $d_v + q_v \ge 8$. Hence any vertex violating (4.3) has a **simple** star boundary $C_v \subset S_v^2 \cap H_-$ and satisfies $(d_v, q_v) \in \{(5, 0), (6, 0), (7, 0), (5, 1), (6, 1), (5, 2)\}$.*

**Proof.** We establish four short steps.

**Step 1 (Trivial bound $d_v + 2 q_v \ge 12$, including all $q_v \ge 3$).** Vertex $v$ has exactly $d_v - q_v$ triangle corners, each of weight $W(c) \le +1$, so $\sum_{c \in v} W(c) \le d_v - q_v$. Whenever $d_v + 2 q_v \ge 12$, we have $d_v - q_v \le 2 d_v - 12 + q_v$, proving (4.3) directly with no simplicity assumption on $C_v$. In particular, by Theorem 2.2 ($d_v \ge 2 q_v$), every vertex with $q_v \ge 3$ has $d_v + 2 q_v \ge 4 q_v \ge 12$, clearing all $q_v \ge 3$.

**Step 2 (All $q_v = 2$ cases with $d_v \le 7$).** By Step 1, $q_v = 2$ leaves $d_v \in \{5, 6, 7\}$. Since no two $4$-cycles share an edge, the two $4$-cycles at $v$ separate the $d_v - 2$ triangle faces around $v$ into two positive-length triangle gaps $(g_1, g_2)$ with $g_1 + g_2 = d_v - 2$:
- Observe from (4.2) that: (i) any gap of $1$ triangle gives a `(4-edge, 4-edge)` corner with $W = 0$; (ii) any gap of $2$ triangles has $2$ corners so total $W \le 2$; (iii) any gap of $3$ triangles (`c - y - z - d`, with $c, d$ four-edges and $y, z$ three-edges) has total $W \le 2$, because if $W(y, z) = +1$ then one of $y, z$ lies in $\{\text{`2`}, \text{`3`}\}$, whose corner with its adjacent $4$-edge has $W = 0$ (no `2` or `3` appears in any $+1$ corner with a $4$-edge!), and if $W(y, z) \le 0$ the remaining two corners give $\le 2$.
- For $(d_v, q_v) = (7, 2)$ (budget $2(7) - 12 + 2 = 4$): gaps are $(1, 4)$ (giving $\sum W \le 0 + 4 = 4$) or $(2, 3)$ (giving $\sum W \le 2 + 2 = 4$). Both satisfy (4.3) with no simplicity assumption!
- For $(d_v, q_v) = (6, 2)$ with gaps $(1, 3)$ (budget $2(6) - 12 + 2 = 2$): $\sum W \le 0 + 2 = 2$, satisfying (4.3) with no simplicity assumption!
- For the only remaining $q_v = 2$ cases — $(5, 2)$ with gaps $(1, 2)$ and $(6, 2)$ with gaps $(2, 2)$ — we prove $C_v$ is **simple** (no repeated vertices or edges):
  - First, no edge of $G_r(v^*)$ can appear twice on $C_v$ (at any vertex $v$): an edge $e = (a, b)$ appearing twice on $C_v$ would have both of its incident faces containing $v$ without containing $e \ni v$. Two triangles $(v, a, b)$ would force $\deg(a) = 2 < 5$; a triangle $(v, a, b)$ and a $4$-cycle $(v, a, b, c)$ share $(v, a)$ and $(a, b)$, forcing $\deg(a) = 2 < 5$; two $4$-cycles cannot share edge $(a, b)$ by Theorem 2.2. Thus all edges of $C_v$ are distinct red edges of $G_r(v^*)$, so no two edge interiors intersect.
  - Second, the neighbors $u_0, \dots, u_{d_v - 1}$ are pairwise distinct, so a repeated vertex on $C_v$ must involve an opposite $4$-cycle vertex $w_0$ or $w_1$.
  - On $(5, 2)$ (`f0 = (v, u0, w0, u1)`, `t1 = (v, u1, u2)`, `f1 = (v, u2, w1, u3)`, `t2 = (v, u3, u4)`, `t3 = (v, u4, u0)`): if $w_0 = w_1 = p$, then $u_0, u_1, u_2 \in \{v, p\}^\perp \cap H_-$ (an open semicircle) satisfy $u_0 \perp u_1 \perp u_2$, forcing $u_2 = u_0$, contradiction. If $w_0 = u_2$ or $u_4$, edge $[u_1, u_2]$ or $[u_0, u_4]$ repeats on $C_v$, impossible. If $w_0 = u_3$, then $u_0, u_1, u_2 \in \{v, u_3\}^\perp \cap H_-$ satisfy $u_0 \perp u_1 \perp u_2$, forcing $u_2 = u_0$, contradiction. By symmetry $w_1 \notin \{u_0, u_1, u_4\}$. Thus $C_v$ is simple.
  - On $(6, 2)$ gaps $(2, 2)$ (`f0 = (v, u0, w0, u1)`, `t1 = (v, u1, u2)`, `t2 = (v, u2, u3)`, `f1 = (v, u3, w1, u4)`, `t3 = (v, u4, u5)`, `t4 = (v, u5, u0)`): if $w_0 = w_1 = p$, then $u_1, u_3$ are distinct points in the open semicircle $\{v, p\}^\perp \cap H_-$, so they span $\{v, p\}^\perp$, forcing $u_2 \in \{v, u_1, u_3\}^\perp \cap H_- = \{p\}$ and similarly $u_5 = p$, contradicting $u_2 \neq u_5$. If $w_0 = u_2$ or $u_5$, an edge repeats; if $w_0 = u_3$, then $u_0, u_1, u_2 \in \{v, u_3\}^\perp \cap H_-$ with $u_0 \perp u_1 \perp u_2$ forces $u_2 = u_0$; if $w_0 = u_4$, then $u_5, u_0, u_1 \in \{v, u_4\}^\perp \cap H_-$ with $u_5 \perp u_0 \perp u_1$ forces $u_5 = u_1$. Symmetrically for $w_1$. Thus $C_v$ is simple.

**Step 3 (All pinched $q_v = 1$ cases with $d_v \le 9$).** By Step 1, $q_v = 1$ leaves $d_v \in \{5, 6, 7, 8, 9\}$. Let $f_0 = (v, u_0, w_0, u_1)$ be the unique $4$-cycle face at $v$. As in Step 2, all edges of $C_v$ are distinct, so $C_v$ fails to be simple iff $w_0 = u_j$ for some $j \in \{3, \dots, d_v - 2\}$ ($j \notin \{2, d_v - 1\}$ since no edge repeats). Then $C_v$ splits at $w_0 = u_j$ into two edge-disjoint **simple** closed spherical $\frac{\pi}{2}$-arc polygons in $S_v^2 \cap H_-$:
$$L_1 = (u_j, u_1, u_2, \dots, u_{j-1}) \quad (\text{length } \ell_1 = j), \qquad L_2 = (u_j, u_{j+1}, \dots, u_{d_v - 1}, u_0) \quad (\text{length } \ell_2 = d_v - j + 1),$$
with $\ell_1 + \ell_2 = d_v + 1$. Neither loop can have length $3$ (which would make $u_2$ or $u_{d_v - 1}$ rectilinear, impossible for a red edge) nor length $4$ (impossible in $H_-$ since $4$ consecutive orthogonal vectors in $\mathbb{R}^3$ contain an antipodal pair). Hence $\ell_1 \ge 5$ and $\ell_2 \ge 5$, forcing $d_v = \ell_1 + \ell_2 - 1 \ge 9$.
- Thus for ALL $d_v \in \{5, 6, 7, 8\}$ with $q_v = 1$, $C_v$ is **simple**!
- For $(d_v, q_v) = (9, 1)$ pinched, we must have $\ell_1 = \ell_2 = 5$ ($j = 5$). Every angle of $L_1 = (u_5, u_1, u_2, u_3, u_4)$ is non-rectilinear (at $u_1, u_2, u_3, u_4$ these are red edge dihedral angles at $v$; at $u_5 = w_0$, $u_4 \perp u_1$ would force $u_4 \in \{v, u_1, w_0\}^\perp \cap H_- = \{u_0\}$, contradicting $u_4 \neq u_0$). By Lemma 3.8, $L_1$ has quadrant pattern `(1, 2, 2, 1, 4)` or `(4, 3, 3, 4, 1)`, in which **every** corner has $W \le 0$ (no `(1, 3)` or `(2, 4)` corner exists). Since the interior corners $(u_2, u_3)$ and $(u_3, u_4)$ of $L_1$ are pure $3$-edge corners of $v$ with identical angles in $L_1$ and $C_v$, at least $2$ of the $8$ triangle corners of $v$ have $W \le 0$. Thus $\sum_{c \in v} W(c) \le 8 - 2 = 6 < 7 = 2(9) - 12 + 1$, proving (4.3)!

**Step 4 (Sign-automaton run bound collapses all remaining simple $C_v$ to $d_v + q_v \le 7$).** By Steps 1–3, any vertex violating (4.3) has $q_v \in \{0, 1, 2\}$ and a **simple** star boundary $C_v \subset S_v^2 \cap H_-$. Since $W$ is $\mathrm{swap}$-invariant, assume WLOG $\epsilon_v = +1$ (so $C_v$ is oriented counterclockwise around its small interior $R_v \subset S_v^2 \cap H_-$) and apply Lemma 3.3:
- *Claim A (At most one $+1$ corner per $3$-edge `1` or `4`):* Every vertex of type `3` has edge signs `(-, -)`. Every `B+` vertex (`Q4` adjacent to `R+`) has its edge to `R+` of sign `+` (since `R+` is `(+, +)`), so because `Q4` cannot be `(+, +)` its triangle edge has sign `-`. Therefore no `Q1` $3$-edge $u$ can have both neighbors in $\{\text{`3`}, \text{`B+`}\}$ (which would force `(-, -)` at $u = Q_1$, violating Lemma 3.3(1)). Symmetrically, every `2` is `(+, +)` and every `A-` has its triangle edge of sign `+`, so no `Q4` $3$-edge can have both neighbors in $\{\text{`2`}, \text{`A-`}\}$. Hence every $3$-edge of type `1` or `4` lies in **at most one** $W = +1$ corner.
- *Claim B ($\sum_{c \in v} W(c) \le B$):* Partition the $3$-edges of $v$ of types $\{1, 4\}$ into maximal contiguous runs around $v$. If all $d_v$ edges at $v$ are $\{1, 4\}$ $3$-edges ($q_v = 0, n_2 = n_3 = 0$), then by Lemma 3.1 they alternate `1, 4, 1, 4, ...`, giving $\sum W = -d_v < 2 d_v - 12$. Otherwise there are $B \ge 0$ maximal $\{1, 4\}$ runs. Every $W = +1$ corner in (4.2) contains **exactly one** $3$-edge in $\{1, 4\}$, hence is incident to an endpoint of a unique run. A run of length $k = 1$ has at most $1$ incident $+1$ corner (Claim A) and $0$ internal $-1$ corners (net $\le +1$); a run of length $k \ge 2$ alternates `1, 4, ...` by Lemma 3.1, hence has $k - 1$ internal `('1','4')` corners ($W = -1$) and at most $2$ outer $+1$ corners (net $\le 2 - (k - 1) = 3 - k \le +1$). Summing over all $B$ runs gives $\sum_{c \in v} W(c) \le B$.
- *Claim C ($d_v + q_v \le 7$):* If $B = 0$, violating (4.3) requires $0 > 2 d_v - 12 + q_v$, so $d_v = 5, q_v \le 1$, giving $d_v + q_v \le 6 \le 7$. If $B \ge 1$, the $B$ runs leave $B$ cyclic gaps among the $d_v$ edges around $v$; each of the $q_v$ four-cycle blocks uses $2$ edges and fills at most $1$ gap, while each of the remaining $\max(0, B - q_v)$ gaps contains at least $1$ edge in $\{2, 3\}$.
  - If $B \ge q_v$: $d_v \ge B + (B - q_v) + 2 q_v = 2B + q_v$, so $B \le (d_v - q_v)/2$. Since any violator satisfies $B \ge \sum W \ge 2 d_v - 11 + q_v$, we get $2 d_v - 11 + q_v \le (d_v - q_v)/2$, i.e. $3(d_v + q_v) \le 22$, hence **$d_v + q_v \le 7$**.
  - If $1 \le B < q_v$: then $q_v - 1 \ge B \ge 2 d_v - 11 + q_v$, forcing $2 d_v \le 10$, so $d_v = 5$ and $q_v \le 2$ (Theorem 2.2), again giving **$d_v + q_v \le 7$**.

The only pairs $(d_v, q_v)$ with $d_v \ge 5$, $2 q_v \le d_v$, and $d_v + q_v \le 7$ are $(5, 0), (6, 0), (7, 0), (5, 1), (6, 1), (5, 2)$. $\blacksquare$

### Proposition 4.3 (Elimination of All Six Finite Cases $d_v + q_v \le 7$)
*No simple spherical $\frac{\pi}{2}$-arc polygon $C_v \subset S_v^2 \cap H_-$ with $(d_v, q_v) \in \{(5, 0), (6, 0), (7, 0), (5, 1), (6, 1), (5, 2)\}$ violates $\sum_{c \in v} W(c) \le 2 d_v - 12 + q_v$.*

**Proof.** Assume for contradiction that a simple $C_v$ (oriented on its small side $R_v \subset H_-$) violates (4.3). It must satisfy all necessary constraints from Section 2–3:
1. $4$-Cycle Edge Table (Theorem 2.3(3)): neighbors of `R+` lie in $\{2, 4\}$ (`A+`, `B+`); neighbors of `R-` lie in $\{1, 3\}$ (`A-`, `B-`).
2. Local forbidden subwords: no `(1, 1)` or `(4, 4)` (Lemma 3.1); no adjacent `{2, R+}` and `{3, R-}` (Lemma 3.2); no `(2, 1, 2)` or `(3, 4, 3)` (Lemma 3.6); no `(a, 4, b)` with $a, b \in \{2, R^+\}$ and no `(a, 1, b)` with $a, b \in \{3, R^-\}$ (Lemma 3.3(1)).
3. Girard bounds (Lemma 3.7(1)), Sign Automaton, Hopf–Umlaufsatz $\#\mathrm{ref} = m + W - 1$, and basic angle-closure bounds $p, m \ge 1$, $2p - m > 4W$, $p - 2m < 4W$ (Lemma 3.3).

Note that reflecting $\mathbb{R}^2$ across a line while reversing traversal of $P$ preserves $R_v$ on the left, preserves $W$, preserves $\sum W(c)$, reverses $q_k \mapsto q_{L-1-k}$, and reverses $s_k \mapsto s_{L-2-k}$ (dihedral symmetry). Exhaustive enumeration of all candidates satisfying (1)–(3) and $\sum W(c) > 2 d_v - 12 + q_v$ across all six pairs (and indeed across all 14 pairs with $d_v + 2 q_v \le 11$, independently verified with zero floats by [attack-3-verify.py](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/attack-3-verify.py)) yields:
- **$(7, 0)$:** $0$ candidates.
- **$(5, 2)$:** $0$ candidates.
- **$(5, 0)$:** $4$ dihedral candidates (all immediately ruled out by Lemma 3.8, and also by the linear contradictions below).
- **$(6, 0)$:** $2$ dihedral candidates.
- **$(5, 1)$:** $7$ dihedral candidates.
- **$(6, 1)$:** $5$ dihedral candidates.

Total: **18** canonical dihedral candidates. Write $\tilde{\alpha}_k := \frac{2}{\pi}\alpha_k \in (0, 1)$, so angle closure is $\sum s_k \tilde{\alpha}_k = 2(p - m - 2W)$, sign-flip inequalities (Lemma 3.4) are $\tilde{\alpha}_+ > \tilde{\alpha}_-$ at `Q1` and $\tilde{\alpha}_- > \tilde{\alpha}_+$ at `Q4`, Lemma 3.5(1) gives $\tilde{\alpha}_{k-1} + \tilde{\alpha}_k > 1$ at `2, 3, R+, R-`, and Lemma 3.5(2) gives $\tilde{\alpha}_{k-1} + \tilde{\alpha}_k + \tilde{\alpha}_{k+1} > 2$ at adjacent `{2, R+}` or `{3, R-}` pairs.

#### Part A: 14 Candidates Eliminated by 1-Line Exact Linear Contradictions

| # | Case | $W$ | Pattern $q$ | Signs $s$ | Angle Closure $\sum s_k \tilde{\alpha}_k = c$ | 1-Line Strict Contradiction |
|---|---|---|---|---|---|---|
| 1 | $(5,0)$ | $0$ | `(1, 2, 1, 3, 4)` | `++---` | $\tilde{\alpha}_0+\tilde{\alpha}_1-\tilde{\alpha}_2-\tilde{\alpha}_3-\tilde{\alpha}_4 = -2$ | $(\tilde{\alpha}_0-\tilde{\alpha}_4)+2(\tilde{\alpha}_1-\tilde{\alpha}_2)+(\tilde{\alpha}_2+\tilde{\alpha}_3-1)+(1-\tilde{\alpha}_1)+2(1-\tilde{\alpha}_3) > 0$ gives $\sum s_k \tilde{\alpha}_k > -2$ |
| 2 | $(5,0)$ | $1$ | `(1, 2, 2, 2, 4)` | `++++-` | $\tilde{\alpha}_0+\tilde{\alpha}_1+\tilde{\alpha}_2+\tilde{\alpha}_3-\tilde{\alpha}_4 = 2$ | $(\tilde{\alpha}_0-\tilde{\alpha}_4) + (\tilde{\alpha}_1+\tilde{\alpha}_2+\tilde{\alpha}_3) > 0 + 2 = 2$ |
| 3 | $(5,0)$ | $0$ | `(1, 2, 1, 3, 3)` | `++---` | $\tilde{\alpha}_0+\tilde{\alpha}_1-\tilde{\alpha}_2-\tilde{\alpha}_3-\tilde{\alpha}_4 = -2$ | $2(\tilde{\alpha}_0-\tilde{\alpha}_4)+2(\tilde{\alpha}_1-\tilde{\alpha}_2)+(\tilde{\alpha}_2+\tilde{\alpha}_3+\tilde{\alpha}_4-2)+(1-\tilde{\alpha}_0)+(1-\tilde{\alpha}_1)+2(1-\tilde{\alpha}_3) > 0 \implies \sum s_k \tilde{\alpha}_k > -2$ |
| 4 | $(5,0)$ | $0$ | `(1, 2, 2, 1, 3)` | `+++--` | $\tilde{\alpha}_0+\tilde{\alpha}_1+\tilde{\alpha}_2-\tilde{\alpha}_3-\tilde{\alpha}_4 = 2$ | $\tilde{\alpha}_0,\tilde{\alpha}_1,\tilde{\alpha}_2 < 1$ and $\tilde{\alpha}_3+\tilde{\alpha}_4 > 1 \implies \text{LHS} < 3 - 1 = 2$ |
| 5 | $(6,0)$ | $1$ | `(1, 2, 2, 2, 4, 3)` | `++++--` | $\tilde{\alpha}_0+\tilde{\alpha}_1+\tilde{\alpha}_2+\tilde{\alpha}_3-\tilde{\alpha}_4-\tilde{\alpha}_5 = 0$ | $(\tilde{\alpha}_0-\tilde{\alpha}_5)+(\tilde{\alpha}_4-\tilde{\alpha}_3)+2(\tilde{\alpha}_1+\tilde{\alpha}_2+\tilde{\alpha}_3-2)+(1-\tilde{\alpha}_1)+(1-\tilde{\alpha}_2)+2(1-\tilde{\alpha}_4) > 0 \implies \text{LHS} > 0$ |
| 6 | $(5,1)$ | $0$ | `(1, 2, 1, 4, 1, R-)` | `++-+--` | $(\tilde{\alpha}_0-\tilde{\alpha}_5)+(\tilde{\alpha}_1-\tilde{\alpha}_2)+(\tilde{\alpha}_3-\tilde{\alpha}_4) = 0$ | Each parenthesized term $> 0$ (flips at $w_0, w_2, w_4 = Q_1$) $\implies \text{LHS} > 0$ |
| 7 | $(5,1)$ | $1$ | `(1, 2, R+, 2, 2, 4)` | `+++++-` | $\tilde{\alpha}_0+\tilde{\alpha}_1+\tilde{\alpha}_2+\tilde{\alpha}_3+(\tilde{\alpha}_4-\tilde{\alpha}_5) = 4$ | $\tilde{\alpha}_0,\tilde{\alpha}_1,\tilde{\alpha}_2,\tilde{\alpha}_3 < 1$ and $\tilde{\alpha}_4 < \tilde{\alpha}_5$ ($w_5=Q_4$) $\implies \text{LHS} < 4$ |
| 8 | $(5,1)$ | $1$ | `(1, 2, 2, 2, R+, 4)` | `+++++-` | $\tilde{\alpha}_0+\tilde{\alpha}_1+\tilde{\alpha}_2+\tilde{\alpha}_3+(\tilde{\alpha}_4-\tilde{\alpha}_5) = 4$ | Identical to #7: $\tilde{\alpha}_0,\tilde{\alpha}_1,\tilde{\alpha}_2,\tilde{\alpha}_3 < 1$ and $\tilde{\alpha}_4 < \tilde{\alpha}_5 \implies \text{LHS} < 4$ |
| 9 | $(5,1)$ | $1$ | `(1, 2, 2, R+, 4, 3)` | `++++--` | $\tilde{\alpha}_0+\tilde{\alpha}_1+\tilde{\alpha}_2+\tilde{\alpha}_3-\tilde{\alpha}_4-\tilde{\alpha}_5 = 0$ | Identical to #5 (using `C2` on $(w_2, w_3) = (2, R^+)$) $\implies \text{LHS} > 0$ |
| 10 | $(5,1)$ | $1$ | `(1, 2, R+, 2, 4, 3)` | `++++--` | $\tilde{\alpha}_0+\tilde{\alpha}_1+\tilde{\alpha}_2+\tilde{\alpha}_3-\tilde{\alpha}_4-\tilde{\alpha}_5 = 0$ | Identical to #5 (using `C2` on $(w_2, w_3) = (R^+, 2)$) $\implies \text{LHS} > 0$ |
| 11 | $(5,1)$ | $1$ | `(1, 2, 1, 4, R+, 4)` | `++-++-` | $(\tilde{\alpha}_0-\tilde{\alpha}_5)+(\tilde{\alpha}_1-\tilde{\alpha}_2)+(\tilde{\alpha}_3+\tilde{\alpha}_4) = 0$ | $\tilde{\alpha}_0 > \tilde{\alpha}_5$, $\tilde{\alpha}_1 > \tilde{\alpha}_2$, $\tilde{\alpha}_3 + \tilde{\alpha}_4 > 1$ ($w_4=R^+$) $\implies \text{LHS} > 1 > 0$ |
| 12 | $(6,1)$ | $0$ | `(1, 2, 1, 3, 4, 1, R-)` | `++--+--` | $(\tilde{\alpha}_0-\tilde{\alpha}_6)+(\tilde{\alpha}_1-\tilde{\alpha}_2)+(\tilde{\alpha}_4-\tilde{\alpha}_5)-\tilde{\alpha}_3 = -2$ | First three terms $> 0$ ($w_0,w_2,w_5=Q_1$) and $\tilde{\alpha}_3 < 1 \implies \text{LHS} > -1 > -2$ |
| 13 | $(6,1)$ | $0$ | `(1, 2, R+, 2, 1, 3, 3)` | `++++---` | $\tilde{\alpha}_0+\tilde{\alpha}_1+\tilde{\alpha}_2+\tilde{\alpha}_3-(\tilde{\alpha}_4+\tilde{\alpha}_5+\tilde{\alpha}_6) = 2$ | $\tilde{\alpha}_0,\tilde{\alpha}_1,\tilde{\alpha}_2,\tilde{\alpha}_3 < 1$ and $\tilde{\alpha}_4+\tilde{\alpha}_5+\tilde{\alpha}_6 > 2$ (`C2` on $w_5,w_6$) $\implies \text{LHS} < 4 - 2 = 2$ |
| 14 | $(6,1)$ | $1$ | `(1, 2, 1, 3, 4, R+, 4)` | `++--++-` | $(\tilde{\alpha}_0-\tilde{\alpha}_6)+(\tilde{\alpha}_1-\tilde{\alpha}_2)+(\tilde{\alpha}_4+\tilde{\alpha}_5)-\tilde{\alpha}_3 = -2$ | $\tilde{\alpha}_0>\tilde{\alpha}_6$, $\tilde{\alpha}_1>\tilde{\alpha}_2$, $\tilde{\alpha}_4+\tilde{\alpha}_5 > 1$ ($w_5=R^+$), $\tilde{\alpha}_3 < 1 \implies \text{LHS} > 0 > -2$ |

*(Note: Candidates #1–#4 are also killed directly by Lemma 3.8. Every single Farkas identity in the table is verified over $\mathbb{Z}$ in [attack-3-verify.py](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/attack-3-verify.py).)*

#### Part B: The Final 4 Candidates Eliminated by Short Elementary Trigonometric Proofs

1. **Candidate `S1` (`(6, 0)`, $W = 0$, $q = (1, 2, 2, 1, 3, 3)$, $s = (+++---)$) and Candidate `S2` (`(5, 1)`, $W = 0$, $q = (1, 2, 2, 1, 3, R^-)$, $s = (+++---)$):**
   Both have $L = 6$, $W = 0$, $s = (+, +, +, -, -, -)$, $w_0 = Q_1$, and $w_3 = Q_1$.
   - Angle closure (Lemma 3.3(3)): $\alpha_0 + \alpha_1 + \alpha_2 = \alpha_3 + \alpha_4 + \alpha_5$.
   - Sign-Flip Lemma (Lemma 3.4): $\alpha_0 > \alpha_5$ (at $w_0 = Q_1$) and $\alpha_2 > \alpha_3$ (at $w_3 = Q_1$).
   - Since $\cos$ is strictly decreasing on $(0, \frac{\pi}{2})$, $\cos\alpha_0 < \cos\alpha_5$ and $\cos\alpha_2 < \cos\alpha_3$. By Lemma 3.7(2) (even $L = 6$), $\cos\alpha_0 \cos\alpha_2 \cos\alpha_4 = \cos\alpha_1 \cos\alpha_3 \cos\alpha_5$, whence
     $$\cos\alpha_1 \;=\; \cos\alpha_4 \cdot \frac{\cos\alpha_0}{\cos\alpha_5} \cdot \frac{\cos\alpha_2}{\cos\alpha_3} \;<\; \cos\alpha_4 \implies \alpha_1 > \alpha_4.$$
   - Adding $\alpha_0 > \alpha_5$, $\alpha_1 > \alpha_4$, and $\alpha_2 > \alpha_3$ yields $\alpha_0 + \alpha_1 + \alpha_2 > \alpha_3 + \alpha_4 + \alpha_5$, contradicting angle closure. $\blacksquare$

2. **Candidate `S3` (`(6, 1)`, $W = 1$, $q = (1, 2, 2, 1, 4, R^+, 4)$, $s = (+++-++-)$):**
   - Angle closure ($p = 5, m = 2, W = 1$): $\alpha_0 + \alpha_1 + \alpha_2 - \alpha_3 + \alpha_4 + \alpha_5 - \alpha_6 = \pi$.
   - Sign-Flip Lemma: $\alpha_0 > \alpha_6$ (at $w_0 = Q_1$) and $\alpha_2 > \alpha_3$ (at $w_3 = Q_1$).
   - Set $\eta := (\alpha_0 - \alpha_6) + (\alpha_2 - \alpha_3) > 0$. By angle closure, $\alpha_4 + \alpha_5 = \pi - \alpha_1 - \eta$, so $-\cos(\alpha_4 + \alpha_5) = \cos(\alpha_1 + \eta)$.
   - At $w_5 = R^+$, Lemma 3.5(1) gives $\alpha_4 + \alpha_5 > \frac{\pi}{2}$ and exact equality $r_5^2 = \sec\alpha_4 \sec\alpha_5 (-\cos(\alpha_4 + \alpha_5))$. Since $0 < \alpha_1 < \alpha_1 + \eta = \pi - (\alpha_4 + \alpha_5) < \frac{\pi}{2}$, we have $\cos(\alpha_1 + \eta) < \cos\alpha_1$.
   - On the other hand, Lemma 3.7(3) for odd $L = 7$ gives
     $$r_5^2 \;=\; \frac{\sec\alpha_5 \sec\alpha_0 \sec\alpha_2 \sec\alpha_4}{\sec\alpha_6 \sec\alpha_1 \sec\alpha_3} \;=\; \sec\alpha_4 \sec\alpha_5 \cdot \cos\alpha_1 \cdot \frac{\cos\alpha_6}{\cos\alpha_0} \cdot \frac{\cos\alpha_3}{\cos\alpha_2}.$$
   - Since $\alpha_0 > \alpha_6$ and $\alpha_2 > \alpha_3$, both $\frac{\cos\alpha_6}{\cos\alpha_0} > 1$ and $\frac{\cos\alpha_3}{\cos\alpha_2} > 1$, so
     $$\cos(\alpha_1 + \eta) \;=\; \frac{r_5^2}{\sec\alpha_4 \sec\alpha_5} \;=\; \cos\alpha_1 \cdot \frac{\cos\alpha_6}{\cos\alpha_0} \cdot \frac{\cos\alpha_3}{\cos\alpha_2} \;>\; \cos\alpha_1 \;>\; \cos(\alpha_1 + \eta),$$
     contradiction. $\blacksquare$

3. **Candidate `S4` (`(6, 1)`, $W = 1$, $q = (1, 2, R^+, 2, 2, 4, 3)$, $s = (+++++--)$):**
   - Angle closure ($p = 5, m = 2, W = 1$): $\alpha_0 + \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4 - \alpha_5 - \alpha_6 = \pi$.
   - Sign-Flip Lemma: $\alpha_0 > \alpha_6$ (at $w_0 = Q_1$) and $\alpha_5 > \alpha_4$ (at $w_5 = Q_4$).
   - By Lemma 3.5(2) on $(w_3, w_4) = (Q_2, Q_2)$, we have $\alpha_2 + \alpha_3 + \alpha_4 > \pi$. Set $\delta := \alpha_2 + \alpha_3 + \alpha_4 - \pi > 0$. Since $\alpha_2 + \alpha_3 < \pi$, we have $0 < \delta < \alpha_4 < \alpha_5 < \frac{\pi}{2}$.
   - By angle closure, $\alpha_5 - \alpha_1 = \delta + (\alpha_0 - \alpha_6) > \delta$, so $0 < \alpha_1 < \alpha_5 - \delta < \alpha_5 < \frac{\pi}{2}$.
   - Applying Lemma 3.7(3) for odd $L = 7$ at $w_3 = Q_2$ gives
     $$r_3^2 \;=\; \frac{\sec\alpha_3 \sec\alpha_5 \sec\alpha_0 \sec\alpha_2}{\sec\alpha_4 \sec\alpha_6 \sec\alpha_1} \;=\; \sec\alpha_2 \sec\alpha_3 \cdot \cos\alpha_4 \cdot \frac{\cos\alpha_6}{\cos\alpha_0} \cdot \frac{\cos\alpha_1}{\cos\alpha_5}.$$
   - By Lemma 3.5(1) at $w_3 = Q_2$, $r_3^2 < \sec\alpha_2 \sec\alpha_3 (-\cos(\alpha_2 + \alpha_3)) = \sec\alpha_2 \sec\alpha_3 \cos(\alpha_4 - \delta)$. Dividing by $\sec\alpha_2 \sec\alpha_3$ and rearranging gives
     $$\frac{\cos\alpha_4}{\cos(\alpha_4 - \delta)} \;<\; \frac{\cos\alpha_4}{\cos(\alpha_4 - \delta)} \cdot \frac{\cos\alpha_6}{\cos\alpha_0} \;<\; \frac{\cos\alpha_5}{\cos\alpha_1} \;<\; \frac{\cos\alpha_5}{\cos(\alpha_5 - \delta)},$$
     where the first inequality uses $\alpha_0 > \alpha_6 \implies \frac{\cos\alpha_6}{\cos\alpha_0} > 1$ and the last uses $\alpha_1 < \alpha_5 - \delta \implies \cos\alpha_1 > \cos(\alpha_5 - \delta)$.
   - On the other hand, expanding the angle-difference formulas gives the exact trigonometric identity
     $$\cos\alpha_4 \cos(\alpha_5 - \delta) - \cos\alpha_5 \cos(\alpha_4 - \delta) \;=\; \sin(\alpha_5 - \alpha_4)\sin\delta \;>\; 0,$$
     since $0 < \alpha_5 - \alpha_4 < \frac{\pi}{2}$ and $0 < \delta < \frac{\pi}{2}$. Dividing by $\cos(\alpha_4 - \delta)\cos(\alpha_5 - \delta) > 0$ yields $\frac{\cos\alpha_5}{\cos(\alpha_5 - \delta)} < \frac{\cos\alpha_4}{\cos(\alpha_4 - \delta)}$, contradicting the inequality above. $\blacksquare$

This exhausts all 18 candidates and proves Proposition 4.3. $\blacksquare$

### Completion of the Proof of the Main Theorem

Suppose for contradiction that a closed polyhedral $3$-manifold $M \subset \mathbb{R}^4$ built of rectangular boxes has a nonempty red $2$-complex $\mathcal{R}$. By Theorem 2.1, its extreme vertex link contains the $2$-connected embedded spherical graph $G_r(v^*) \subset H_- \subset S^3$. By Proposition 4.1, $\sum_{c \in t} W(c) \ge 0$ for every triangle $t \in F_3$. By Propositions 4.2 and 4.3, $\sum_{c \in v} W(c) \le 2 d_v - 12 + q_v$ for every vertex $v \in V(G_r(v^*))$. Double-counting all triangle corners of $G_r(v^*)$ and applying Euler's identity (4.1) gives
$$0 \;\le\; \sum_{t \in F_3} \sum_{c \in t} W(c) \;=\; \sum_{v \in V(G_r(v^*))} \sum_{c \in v} W(c) \;\le\; \sum_{v \in V(G_r(v^*))} \bigl(2 d_v - 12 + q_v\bigr) \;=\; -24 \;<\; 0,$$
a contradiction. Therefore $\mathcal{R} = \varnothing$: every $2$-face of $M$ is green, so every pair of adjacent rectangular boxes of $M$ lies either in orthogonal $3$-flats or in the same $3$-flat. $\blacksquare$

---

## 5. Independent Exact Verification

The standalone stdlib-only verifier [attack-3-verify.py](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/attack-3-verify.py) (self-AST-audited: imports restricted to `{ast, sys}`; binary operators restricted strictly to `{Add, Sub, Mult}`; zero floats; zero `assert`) independently verifies:
1. All exact vector, $4 \times 4$ determinant, algebraic, and trigonometric identities in Section 2–4 over $\mathbb{Z}$ (Theorems 2.3, 3.1, 3.2, 3.4, 3.5, 3.6, 3.8, and Candidate `S4`);
2. Exhaustive enumeration of all $8^3 = 512$ directed triangle edge-triples $\to$ $44$ canonical valid triangle types $\to$ $\mathrm{swap}$-invariance of $W$ and $\sum_{c \in t} W(c) \ge 0$ on $44/44$ triangle types;
3. Pure-combinatorial non-simple bounds for $(6, 2)$ gaps $(1, 3)$, $(7, 2)$ gaps $(2, 3)$, and pinched $(9, 1)$;
4. Exhaustive DFS enumeration across all $14$ pairs $(d_v, q_v)$ with $d_v \ge 5, 2 q_v \le d_v, d_v + 2 q_v \le 11$, confirming exactly $18$ canonical pre-LP patterns ($0$ outside $d_v \le 6, q_v \le 1$), $14/14$ pure-integer Farkas certificates, and exact exponent identities for the $4$ trigonometric contradictions `S1`–`S4`.

Command:
```bash
.venv/bin/python -B -W error -u targets/orourke-cs0212050-3manifolds-boxes/notes/attack-3-verify.py
```
Exit code: `0`.
