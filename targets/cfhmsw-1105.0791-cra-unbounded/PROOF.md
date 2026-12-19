# Unbounded-Radii Connected Range Assignment (`CRA`) Is $\mathsf{NP}$-Complete on Collinear Points and Weighted Paths

## 1. Problem Statement and Main Results

Let $(V, d)$ be a finite metric space with $|V| \ge 2$. In the **Connected Range Assignment** problem (`CRA`) with **unbounded radii**—introduced by Chambers, Fekete, Hoffmann, Marinakis, Mitchell, Srinivasan, Stege, and Whitesides (*Connecting a Set of Circles with Minimum Sum of Radii*, `arXiv:1105.0791v2`, *WADS 2011*, LNCS 6844, `doi:10.1007/978-3-642-22300-6_16`; journal version *Computational Geometry: Theory and Applications* **68** (2018), `doi:10.1016/j.comgeo.2017.06.002`)—we seek a radius assignment $r : V \to \mathbb{R}_{\ge 0}$ (with no upper bounds on $r(v)$) minimizing
$$R(r) \;=\; \sum_{v \in V} r(v)$$
such that the undirected disk-intersection graph
$$H(r) \;=\; \Big(V,\; \big\{\{u, v\} \subseteq V : u \neq v \text{ and } r(u) + r(v) \ge d(u, v)\big\}\Big)$$
is **connected**. We denote the minimum attainable cost by $\mathrm{OPT}_{\mathrm{CRA}}(V, d)$.

In the decision version (`CRA-Decision`), we are additionally given a rational budget $K \in \mathbb{Q}_{\ge 0}$ and ask whether $\mathrm{OPT}_{\mathrm{CRA}}(V, d) \le K$. For graph-induced metrics, the input is a connected undirected graph $G = (V, E, w)$ with positive integer edge weights $w : E \to \mathbb{Z}_{>0}$ encoded in binary, inducing the shortest-path metric $d_G$. For geometric instances in $\mathbb{R}^d$, the input is a finite point set $P \subset \mathbb{Z}^d$ encoded in binary.

Chambers et al. (`cgta.tex`, Abstract L136–139 and §Conclusion L1732–1749) proved that `CRA` is $\mathsf{NP}$-hard when an upper bound $\beta$ is imposed on all radii, gave a PTAS in $\mathbb{R}^2$ without upper bounds, and posed as their central open problem:

> *"One of the most puzzling is the issue of complexity in the absence of upper bounds on the radii. ... On the other hand, we have been unable to prove NP-hardness without upper bounds on the radii, even in the more controlled context of graph-induced distances."*

We unconditionally resolve this open problem in the negative (ruling out any polynomial-time exact algorithm unless $\mathsf{P} = \mathsf{NP}$), already in the most restricted one-dimensional and path-metric settings, and establish a matching pseudopolynomial-time upper bound showing that 1D and weighted-path `CRA` are precisely **weakly $\mathsf{NP}$-complete**.

### Theorem 1 ($\mathsf{NP}$-Completeness of Unbounded-Radii `CRA`)
Unbounded-radii `CRA-Decision` is:
1. **$\mathsf{NP}$-complete** on finite sets of distinct collinear integer points in $\mathbb{Z} \subset \mathbb{R}^1$ (and equivalently in $\mathbb{Z} \times \{0\}^{d-1} \subset \mathbb{R}^d$ for every fixed $d \ge 1$ under every $\ell_p$ metric, $1 \le p \le \infty$).
2. **$\mathsf{NP}$-complete** on graph-induced shortest-path metrics even when the underlying weighted graph is a **path $P_{2n+2}$** with positive integer edge weights (hence also on weighted trees, outerplanar graphs, planar weighted graphs of maximum degree $2$, and general weighted graphs).
3. **$\mathsf{NP}$-hard** for general point sets in $\mathbb{R}^d$ ($d \ge 2$) under the Euclidean metric $\ell_2$ (and $\mathsf{NP}$-complete for integer point sets under $\ell_1$ and $\ell_\infty$).

### Theorem 2 (Sharpness on $\mathbb{R}^1$ and Weighted Paths)
Given $m \ge 2$ distinct sorted integers $0 = p_0 < p_1 < \dots < p_{m-1} = D$ on $\mathbb{R}^1$ (equivalently, a weighted path graph $P_m$ with positive integer edge weights summing to $D$), unbounded-radii `CRA` is solvable **exactly** in $O(m D)$ time and $O(D)$ space (returning an optimal integer radius assignment $r^* : P \to \mathbb{Z}_{\ge 0}$). In particular, unbounded-radii `CRA` on $\mathbb{R}^1$ and on weighted paths is **weakly $\mathsf{NP}$-complete**.

### Scope Notes
- Theorem 1 uses binary-encoded integer coordinates and edge weights of bit length $O(n + \log A)$ (weak $\mathsf{NP}$-hardness). By Theorem 2, binary weights are provably necessary on $\mathbb{R}^1$ and weighted paths unless $\mathsf{P} = \mathsf{NP}$.
- Whether unbounded-radii `CRA` is **strongly $\mathsf{NP}$-hard** on general weighted graphs with polynomially bounded weights (or unweighted graphs, or polynomial-grid point sets in $\mathbb{R}^2$), whether general Euclidean $\mathbb{R}^2$ `CRA-Decision` lies in $\mathsf{NP}$ (which touches the sum-of-square-roots problem), and the secondary $k$-disk approximation conjectures ($f(2) \stackrel{?}{=} 5/4$ and $\lim_{k\to\infty} f(k) \stackrel{?}{=} 1$) are not claimed here and remain open.

---

## 2. Exact Integrality and $\mathsf{NP}$-Membership (Lemma 1)

### Lemma 1 (Integer Optimal Radii for Integer Metrics)
Let $(V, d)$ be a finite metric space with $|V| \ge 2$ and integer distances $d(u, v) \in \mathbb{Z}_{\ge 0}$ for all $u, v \in V$, and let $\Delta := \max_{u, v \in V} d(u, v)$. For any connected radius assignment $r : V \to \mathbb{R}_{\ge 0}$, there exists an **integer** connected radius assignment $r' : V \to \{0, 1, \dots, \Delta\}$ such that
$$\sum_{v \in V} r'(v) \;\le\; \sum_{v \in V} r(v).$$

**Proof.** Since $H(r)$ is connected, choose any spanning tree $T = (V, E_T)$ of $H(r)$ and root $T$ at an arbitrary vertex $v_0 \in V$. For every edge $\{u, v\} \in E_T$, we have $r(u) + r(v) \ge d(u, v)$. For each vertex $u \in V$, define its height $h(u)$ in $T$ as the maximum number of edges on a downward path from $u$ to a leaf (so every leaf $u \neq v_0$ has $h(u) = 0$).

We modify $r$ in rounds $h = 0, 1, \dots, h(v_0)$ while preserving three invariants after every step: (i) $r(v) \ge 0$ for all $v \in V$, (ii) $r(u) + r(v) \ge d(u, v)$ for all $\{u, v\} \in E_T$, and (iii) $\sum_{v \in V} r(v)$ does not increase.

- **Round $h = 0$:** For each leaf $u \neq v_0$ of $T$, let $p(u)$ be its parent in $T$. Set $\delta := r(u) \ge 0$, replace $r(u) \leftarrow 0$ and $r(p(u)) \leftarrow r(p(u)) + \delta$. The sum $r(u) + r(p(u))$ is unchanged, so $\{u, p(u)\}$ remains satisfied, no other incident edge of $p(u)$ has its endpoint sum decreased, and $\sum_{v \in V} r(v)$ is unchanged. Every vertex $u \neq v_0$ of height $0$ now satisfies $r(u) = 0 \in \{0, 1, \dots, \Delta\}$.
- **Round $h \in \{1, \dots, h(v_0) - 1\}$:** By induction on height, every vertex $c$ of height $< h$ already satisfies $r(c) \in \{0, 1, \dots, \Delta\}$. For each non-root vertex $u \neq v_0$ of height $h$, let $C(u)$ be its set of children in $T$ and define
  $$m_u \;:=\; \max\Big(\{0\} \cup \big\{d(u, c) - r(c) : c \in C(u)\big\}\Big).$$
  Because $r(u) \ge 0$ and $r(u) + r(c) \ge d(u, c)$ for every $c \in C(u)$, we have $r(u) \ge m_u$. Since every $r(c) \in \mathbb{Z}_{\ge 0}$ and $d(u, c) \in \{0, \dots, \Delta\}$, we have $m_u \in \{0, 1, \dots, \Delta\}$. Let $\delta := r(u) - m_u \ge 0$ and let $p(u)$ be the parent of $u$ in $T$. Replace $r(u) \leftarrow m_u$ and $r(p(u)) \leftarrow r(p(u)) + \delta$. Then every child edge $\{u, c\}$ satisfies $m_u + r(c) \ge d(u, c)$, the parent edge $\{u, p(u)\}$ has unchanged sum $r(u) + r(p(u))$, no other edge sum decreases, and $\sum_{v \in V} r(v)$ is unchanged.
- **Final round $h = h(v_0)$ (root $v_0$):** Every child $c \in C(v_0)$ already has $r(c) \in \{0, 1, \dots, \Delta\}$. Define $m_{v_0} := \max(\{0\} \cup \{d(v_0, c) - r(c) : c \in C(v_0)\}) \in \{0, 1, \dots, \Delta\}$. Since $r(v_0) \ge m_{v_0}$, replacing $r(v_0) \leftarrow m_{v_0}$ keeps all incident edges $\{v_0, c\}$ satisfied and can only decrease $\sum_{v \in V} r(v)$.

Let $r'$ be the resulting assignment. Every vertex has $r'(v) \in \{0, 1, \dots, \Delta\}$, every edge of the spanning tree $T$ lies in $H(r')$ so $H(r')$ is connected, and $\sum_{v \in V} r'(v) \le \sum_{v \in V} r(v)$. $\square$

### Corollary 1 ($\mathsf{NP}$-Membership)
`CRA-Decision` is in $\mathsf{NP}$ for finite integer metrics (in particular, integer-weighted graphs, collinear integer points in $\mathbb{Z} \times \{0\}^{d-1}$, and $\ell_1$/$\ell_\infty$ integer point sets in $\mathbb{Z}^d$).

**Proof.** By Lemma 1, a YES-instance admits an integer certificate $r' : V \to \{0, 1, \dots, \Delta\}$ whose binary encoding has size $O(|V| \log(\Delta + 2))$, polynomial in the input bit length. Given $r'$, one computes all pairwise distances $d(u, v)$ in polynomial time (via Dijkstra/Floyd–Warshall on a weighted graph, or directly in $O(d|V|^2)$ for $\ell_1$/$\ell_\infty$/collinear coordinates), verifies $\sum_{v \in V} r'(v) \le K$ in exact integer/rational arithmetic, constructs $H(r')$, and checks connectivity via breadth-first search in $O(|V|^2)$ time. $\square$

---

## 3. Proof of Theorem 1 (Reduction from `Subset Sum`)

We reduce from the classical $\mathsf{NP}$-complete problem **`Subset Sum`**:
- **Input:** Positive integers $a_1, a_2, \dots, a_n \in \mathbb{Z}_{>0}$ ($n \ge 1$) and an integer target $S$ satisfying $0 \le S \le A$, where $A := \sum_{i=1}^n a_i$, all encoded in binary.
- **Question:** Does there exist a vector $x = (x_1, \dots, x_n) \in \{0, 1\}^n$ such that $\sum_{i=1}^n a_i x_i = S$?

### 3.1 Construction of the 1D Point Set $P(\mathcal{I})$ and Weighted Path $G(\mathcal{I})$

Given an instance $\mathcal{I} = (a_1, \dots, a_n; S)$ of `Subset Sum` with $A = \sum_{i=1}^n a_i \ge 1$ and $0 \le S \le A$, set the scaling block parameter
$$B \;:=\; 16 A.$$
Define reference breakpoints $b_0^{\mathrm{ref}}, b_1^{\mathrm{ref}}, \dots, b_n^{\mathrm{ref}}$ and reference centers $c_1^{\mathrm{ref}}, \dots, c_n^{\mathrm{ref}}$ by:
$$b_0^{\mathrm{ref}} \;:=\; 0, \qquad b_i^{\mathrm{ref}} \;:=\; 2^i B \quad (1 \le i \le n),$$
$$c_1^{\mathrm{ref}} \;:=\; B, \qquad c_i^{\mathrm{ref}} \;:=\; 3 \cdot 2^{i - 2} B \quad (2 \le i \le n).$$
Observe the exact doubling identity for **every** $i \in \{1, \dots, n\}$:
$$2 c_i^{\mathrm{ref}} - b_i^{\mathrm{ref}} \;=\; b_{i - 1}^{\mathrm{ref}}. \tag{1}$$
Indeed, for $i = 1$, $2 B - 2 B = 0 = b_0^{\mathrm{ref}}$; for $i \ge 2$, $2(3 \cdot 2^{i-2} B) - 2^i B = (3 - 2) 2^{i-1} B = 2^{i-1} B = b_{i-1}^{\mathrm{ref}}$. Note also that the reference radius at level $i$ is $R_i^{\mathrm{ref}} := c_i^{\mathrm{ref}} - b_{i-1}^{\mathrm{ref}} = b_i^{\mathrm{ref}} - c_i^{\mathrm{ref}}$, which equals $B$ for $i = 1$ and $2^{i-2} B \ge B$ for $i \ge 2$.

Now define the right endpoint
$$D \;:=\; b_n^{\mathrm{ref}} + 2 S \;=\; 2^n B + 2 S,$$
the target `CRA` budget
$$K \;:=\; \frac{D}{2} \;=\; 2^{n - 1} B + S \;\in\; \mathbb{Z}_{> 0},$$
and, for each level $i \in \{1, \dots, n\}$, the **level-$i$ twin pair** $L_i := \{p_i^{(0)}, p_i^{(1)}\}$ given by
$$p_i^{(0)} \;:=\; c_i^{\mathrm{ref}}, \qquad p_i^{(1)} \;:=\; c_i^{\mathrm{ref}} + (-1)^{n - i} a_i.$$
Finally, define the $(2n + 2)$-point set on $\mathbb{R}^1$:
$$P(\mathcal{I}) \;:=\; \{0,\; D\} \;\cup\; \bigcup_{i = 1}^n \big\{p_i^{(0)},\; p_i^{(1)}\big\} \;\subset\; \mathbb{Z}.$$

For the Euclidean / $\ell_p$ version in $\mathbb{R}^d$ ($d \ge 1$), place the points at $(p, 0, \dots, 0) \in \mathbb{Z}^d$ for $p \in P(\mathcal{I})$; for every $1 \le p \le \infty$, the $\ell_p$ distance between $(u, 0, \dots, 0)$ and $(v, 0, \dots, 0)$ equals $|u - v|$ exactly. For the graph-induced metric version, sort $P(\mathcal{I})$ as $0 = q_0 < q_1 < \dots < q_{2n+1} = D$ and form the weighted path graph $G(\mathcal{I}) = P_{2n+2}$ on vertex set $P(\mathcal{I})$ with edges $\{q_j, q_{j+1}\}$ of positive integer weight $w(q_j, q_{j+1}) := q_{j+1} - q_j$ for $0 \le j \le 2n$; its shortest-path metric is identically $d_{G(\mathcal{I})}(u, v) = |u - v|$.

### Lemma 2 (Distinctness, Level Separation, and Polynomial Size)
For every $n \ge 1$, every $a_1, \dots, a_n \in \mathbb{Z}_{>0}$, and every $0 \le S \le A$:
1. All $2n + 2$ points in $P(\mathcal{I})$ are distinct integers, strictly ordered by level:
   $$0 \;<\; \min(L_1) \;<\; \max(L_1) \;<\; \min(L_2) \;<\; \dots \;<\; \min(L_n) \;<\; \max(L_n) \;<\; D.$$
2. Every coordinate in $P(\mathcal{I})$, every edge weight in $G(\mathcal{I})$, and the budget $K$ are nonnegative integers bounded by $D \le (2^n \cdot 16 + 2) A$, hence have binary encoding length $O(n + \log A)$. The reduction runs in polynomial time.

**Proof.** Since $a_i \in \{1, \dots, A\}$, for each $i$ we have $|p_i^{(1)} - p_i^{(0)}| = a_i \ge 1$, so $\min(L_i) < \max(L_i)$, and every $p \in L_i$ lies in $[c_i^{\mathrm{ref}} - A,\; c_i^{\mathrm{ref}} + A]$.
- $\min(L_1) \ge B - A = 15 A > 0$.
- For $i = 1$ (when $n \ge 2$): $\max(L_1) \le B + A = 17 A < 47 A = 3 B - A \le \min(L_2)$.
- For $2 \le i \le n - 1$: $\min(L_{i+1}) - \max(L_i) \ge (3 \cdot 2^{i-1} B - A) - (3 \cdot 2^{i-2} B + A) = 3 \cdot 2^{i-2} B - 2 A \ge 3 B - 2 A = 46 A > 0$.
- At the right end: if $n = 1$, then $D - \max(L_1) \ge 2 B - (B + A) = 15 A > 0$; if $n \ge 2$, then $D - \max(L_n) \ge 2^n B - (3 \cdot 2^{n-2} B + A) = 2^{n-2} B - A \ge 15 A > 0$.

Thus all $2n + 2$ points are strictly distinct and strictly separated by level. Since $D = 2^n \cdot 16 A + 2 S \le (16 \cdot 2^n + 2) A$, each integer takes $O(n + \log A)$ bits and computing $P(\mathcal{I})$, $G(\mathcal{I})$, and $K$ requires $O(n)$ integer additions and shifts, i.e., polynomial time in the input bit length. $\square$

### Lemma 3 (Completeness)
If there exists $x = (x_1, \dots, x_n) \in \{0, 1\}^n$ with $\sum_{i=1}^n a_i x_i = S$, then there exists a connected integer radius assignment $r : P(\mathcal{I}) \to \mathbb{Z}_{\ge 0}$ with $\sum_{p \in P(\mathcal{I})} r(p) = K = D / 2$.

**Proof.** For each $i \in \{1, \dots, n\}$, select $u_i := p_i^{(x_i)} = c_i^{\mathrm{ref}} + (-1)^{n - i} a_i x_i \in L_i$. Define integers $b_0, b_1, \dots, b_n$ recursively by
$$b_0 \;:=\; 0, \qquad b_i \;:=\; 2 u_i - b_{i - 1} \quad (1 \le i \le n).$$
We prove by induction on $i \in \{0, 1, \dots, n\}$ that
$$b_i \;=\; b_i^{\mathrm{ref}} \;+\; 2 (-1)^{n - i} \sum_{j = 1}^i a_j x_j. \tag{2}$$
For $i = 0$, both sides equal $0$. Assuming $(2)$ for $i - 1$, identity $(1)$ gives $2 c_i^{\mathrm{ref}} - b_{i-1}^{\mathrm{ref}} = b_i^{\mathrm{ref}}$, and $-(-1)^{n - (i - 1)} = (-1)^{n - i}$, so
$$b_i \;=\; 2\big(c_i^{\mathrm{ref}} + (-1)^{n - i} a_i x_i\big) - \Big(b_{i-1}^{\mathrm{ref}} + 2(-1)^{n - i + 1} \sum_{j=1}^{i-1} a_j x_j\Big) \;=\; b_i^{\mathrm{ref}} + 2(-1)^{n - i} \sum_{j = 1}^i a_j x_j.$$
Evaluating $(2)$ at $i = n$ yields $b_n = b_n^{\mathrm{ref}} + 2 \sum_{j=1}^n a_j x_j = 2^n B + 2 S = D$.

Now define $r : P(\mathcal{I}) \to \mathbb{Z}$ by
$$r(u_i) \;:=\; u_i - b_{i - 1} \quad (1 \le i \le n), \qquad r(p) \;:=\; 0 \quad \text{for all } p \in P(\mathcal{I}) \setminus \{u_1, \dots, u_n\}.$$
Observe first that for every $i \in \{1, \dots, n\}$, since $b_i = 2 u_i - b_{i-1}$, we have $u_i - b_{i-1} = b_i - u_i = \frac{b_i - b_{i-1}}{2}$. Moreover, by $(2)$ and $c_i^{\mathrm{ref}} - b_{i-1}^{\mathrm{ref}} = R_i^{\mathrm{ref}} \ge B = 16 A$,
$$r(u_i) \;=\; u_i - b_{i - 1} \;=\; R_i^{\mathrm{ref}} + (-1)^{n - i} a_i x_i - 2 (-1)^{n - i + 1} \sum_{j = 1}^{i - 1} a_j x_j \;=\; R_i^{\mathrm{ref}} + (-1)^{n - i}\Big(a_i x_i + 2 \sum_{j = 1}^{i - 1} a_j x_j\Big).$$
Because $0 \le a_i x_i + 2 \sum_{j=1}^{i-1} a_j x_j \le 2 A$, it follows that
$$r(u_i) \;\ge\; B - 2 A \;=\; 14 A \;>\; A \;\ge\; a_i \;>\; 0 \qquad (1 \le i \le n).$$
Hence $r(p) \in \mathbb{Z}_{\ge 0}$ for all $p \in P(\mathcal{I})$, and its total cost telescopes exactly to
$$\sum_{p \in P(\mathcal{I})} r(p) \;=\; \sum_{i = 1}^n r(u_i) \;=\; \sum_{i = 1}^n \frac{b_i - b_{i - 1}}{2} \;=\; \frac{b_n - b_0}{2} \;=\; \frac{D}{2} \;=\; K.$$
Finally, we verify that $H(r)$ is connected by exhibiting a spanning tree:
- $\{0, u_1\} \in E(H(r))$ since $r(0) + r(u_1) = 0 + (u_1 - 0) = |u_1 - 0|$;
- for each $1 \le i \le n - 1$, $\{u_i, u_{i+1}\} \in E(H(r))$ since $r(u_i) + r(u_{i+1}) = (b_i - u_i) + (u_{i+1} - b_i) = u_{i+1} - u_i = |u_{i+1} - u_i|$ (using $u_i < u_{i+1}$ from Lemma 2);
- $\{u_n, D\} \in E(H(r))$ since $r(u_n) + r(D) = (b_n - u_n) + 0 = D - u_n = |D - u_n|$;
- for each $1 \le i \le n$, the unchosen twin $p_i^{(1 - x_i)}$ satisfies $r(u_i) + r(p_i^{(1 - x_i)}) = r(u_i) \ge 14 A > a_i = |u_i - p_i^{(1 - x_i)}|$, so $\{u_i, p_i^{(1 - x_i)}\} \in E(H(r))$.

Thus $0 - u_1 - \dots - u_n - D$ together with the leaf edges $\{u_i, p_i^{(1-x_i)}\}$ spans $P(\mathcal{I})$ inside $H(r)$, so $H(r)$ is connected. $\square$

### Lemma 4 (Soundness)
If there exists a connected **real** radius assignment $r : P(\mathcal{I}) \to \mathbb{R}_{\ge 0}$ with $\sum_{p \in P(\mathcal{I})} r(p) \le K = D / 2$, then there exists $x = (x_1, \dots, x_n) \in \{0, 1\}^n$ such that $\sum_{i=1}^n a_i x_i = S$.

**Proof.** Let $r : P(\mathcal{I}) \to \mathbb{R}_{\ge 0}$ be any connected radius assignment with $\sum_{p \in P(\mathcal{I})} r(p) \le D / 2$. Since $H(r)$ is connected and $0, D \in P(\mathcal{I})$, there is a simple path $0 = w_0, w_1, \dots, w_m, w_{m+1} = D$ in $H(r)$ consisting of distinct vertices of $P(\mathcal{I})$. Note that $m \ge 1$: if $m = 0$, the edge $\{0, D\} \in E(H(r))$ would force $r(0) + r(D) \ge D$, contradicting $\sum_{p} r(p) \le D / 2 < D$ (as $D \ge 32 A > 0$).

Applying the triangle inequality along the path yields
$$D \;=\; |D - 0| \;\le\; \sum_{j = 0}^m |w_{j + 1} - w_j| \;\le\; \sum_{j = 0}^m \big(r(w_j) + r(w_{j + 1})\big) \;=\; r(0) + 2 \sum_{j = 1}^m r(w_j) + r(D) \;\le\; 2 \sum_{p \in P(\mathcal{I})} r(p) \;\le\; D. \tag{3}$$
Because both ends of $(3)$ equal $D$, **every inequality in $(3)$ is an equality**:
1. $r(0) = r(D) = 0$, and $r(p) = 0$ for all $p \in P(\mathcal{I}) \setminus \{w_1, \dots, w_m\}$;
2. $\sum_{j=0}^m |w_{j+1} - w_j| = D = \sum_{j=0}^m (w_{j+1} - w_j)$, so $w_{j+1} > w_j$ for all $0 \le j \le m$, i.e., $0 = w_0 < w_1 < \dots < w_m < w_{m+1} = D$;
3. $r(w_j) + r(w_{j+1}) = w_{j+1} - w_j$ for every $0 \le j \le m$.

Now delete from the internal sequence $(w_1, \dots, w_m)$ every vertex $w_j$ with $r(w_j) = 0$. Whenever an internal vertex $w_j$ with $r(w_j) = 0$ is deleted between its neighbors $w_{j-1}$ and $w_{j+1}$, the two equalities $r(w_{j-1}) + 0 = w_j - w_{j-1}$ and $0 + r(w_{j+1}) = w_{j+1} - w_j$ sum to $r(w_{j-1}) + r(w_{j+1}) = w_{j+1} - w_{j-1}$. Iterating until no zero-radius internal vertex remains produces a strictly increasing sequence $0 = u_0 < u_1 < u_2 < \dots < u_k < u_{k+1} = D$ in $P(\mathcal{I})$ with $k \ge 1$ (since $\sum_{j=1}^k r(u_j) = D / 2 > 0$), $r(u_0) = r(u_{k+1}) = 0$, $r(u_j) > 0$ for all $1 \le j \le k$, and
$$r(u_j) + r(u_{j+1}) \;=\; u_{j+1} - u_j \qquad (0 \le j \le k). \tag{4}$$

Define $\beta_0 := 0$ and $\beta_j := u_j + r(u_j)$ for $1 \le j \le k$. From $(4)$ at $j = 0$, $r(u_1) = u_1 - 0 = u_1 - \beta_0$, so $\beta_1 = 2 u_1 - \beta_0$. For each $2 \le j \le k$, equation $(4)$ at $j - 1$ gives $r(u_j) = u_j - (u_{j-1} + r(u_{j-1})) = u_j - \beta_{j-1}$, so $\beta_j = u_j + r(u_j) = 2 u_j - \beta_{j-1}$. At $j = k$, equation $(4)$ gives $r(u_k) = D - u_k$, hence $\beta_k = u_k + (D - u_k) = D$. Since $r(u_j) = u_j - \beta_{j-1} = \beta_j - u_j > 0$ for every $1 \le j \le k$, we obtain
$$0 = \beta_0 < u_1 < \beta_1 < u_2 < \dots < u_k < \beta_k = D, \qquad \beta_{j - 1} = 2 u_j - \beta_j \quad (1 \le j \le k). \tag{5}$$
In particular, since $\beta_{j-1} \ge 0$, every $j \in \{1, \dots, k\}$ satisfies
$$\frac{\beta_j}{2} \;\le\; u_j \;<\; \beta_j. \tag{6}$$

We now prove the following **Claim** by induction on $t = 0, 1, \dots, n$:
> For every $t \in \{0, 1, \dots, n\}$, we have $k \ge t$; there exist bits $x_{n-t+1}, \dots, x_n \in \{0, 1\}$ such that $u_{k-r} = p_{n-r}^{(x_{n-r})}$ for every $0 \le r \le t - 1$; and
> $$\beta_{k - t} \;=\; b_{n - t}^{\mathrm{ref}} \;+\; (-1)^t \Big(2 S - 2 \sum_{r = n - t + 1}^n a_r x_r\Big). \tag{7}$$

- **Base case $t = 0$:** Trivially $k \ge 0$, the list of bits is empty, and $\beta_k = D = b_n^{\mathrm{ref}} + 2 S$.
- **Inductive step ($t \to t + 1$ for $0 \le t \le n - 1$):** Set $i := n - t \in \{1, \dots, n\}$. Since $0 \le S \le A$ and $0 \le \sum_{r = i+1}^n a_r x_r \le A$, the induction hypothesis $(7)$ implies
  $$\big|\beta_{k - t} - b_i^{\mathrm{ref}}\big| \;=\; \Big|2 S - 2 \sum_{r = i + 1}^n a_r x_r\Big| \;\le\; 2 A. \tag{8}$$
  Since $b_i^{\mathrm{ref}} = 2^i B \ge 2 B = 32 A$, we have $\beta_{k-t} \ge 30 A > 0 = \beta_0$, which forces $k - t \ge 1$, i.e., $k \ge t + 1$.

  Consider the point $u := u_{k - t} \in P(\mathcal{I}) \setminus \{0, D\} = \bigcup_{j=1}^n L_j$. By $(6)$, $\frac{1}{2}\beta_{k-t} \le u < \beta_{k-t}$. We rule out every level other than $L_i$:
  - *No level $j \ge i + 1$:* If $i < n$, then by Lemma 2 every $p \in \bigcup_{j = i+1}^n L_j$ satisfies
    $$p \;\ge\; \min(L_{i + 1}) \;\ge\; 3 \cdot 2^{i - 1} B - A \;=\; \frac{3}{2} b_i^{\mathrm{ref}} - A.$$
    Since $\frac{1}{2} b_i^{\mathrm{ref}} \ge B = 16 A > 3 A$, we obtain $p > b_i^{\mathrm{ref}} + 2 A \ge \beta_{k-t}$ (by $(8)$), contradicting $u < \beta_{k-t}$.
  - *No level $j \le i - 1$:* If $i \ge 2$, then by $(8)$, $\frac{1}{2}\beta_{k-t} \ge \frac{1}{2} b_i^{\mathrm{ref}} - A$. On the other hand, every $p \in \bigcup_{j = 1}^{i-1} L_j$ satisfies $p \le \max(L_{i-1})$:
    - If $i = 2$, then $p \le B + A = 17 A$, whereas $\frac{1}{2}\beta_{k-t} \ge 2 B - A = 31 A > 17 A$.
    - If $i \ge 3$, then $p \le 3 \cdot 2^{i - 3} B + A = \frac{3}{8} b_i^{\mathrm{ref}} + A$, whereas $\frac{1}{2} b_i^{\mathrm{ref}} - \frac{3}{8} b_i^{\mathrm{ref}} = \frac{1}{8} b_i^{\mathrm{ref}} = 2^{i-3} B \ge B = 16 A > 2 A$, so $p < \frac{1}{2} b_i^{\mathrm{ref}} - A \le \frac{1}{2}\beta_{k-t}$.
    In both cases $p < \frac{1}{2}\beta_{k-t}$, contradicting $u \ge \frac{1}{2}\beta_{k-t}$.

  Consequently, $u_{k - t} \in L_i = \{p_i^{(0)}, p_i^{(1)}\}$, so $u_{k-t} = p_i^{(x_i)} = c_i^{\mathrm{ref}} + (-1)^t a_i x_i$ for a unique bit $x_i \in \{0, 1\}$. Substituting into $(5)$ and using $(1)$ ($2 c_i^{\mathrm{ref}} - b_i^{\mathrm{ref}} = b_{i-1}^{\mathrm{ref}}$) and $(7)$ gives
  $$\beta_{k - (t + 1)} \;=\; 2 u_{k - t} - \beta_{k - t} \;=\; 2\big(c_i^{\mathrm{ref}} + (-1)^t a_i x_i\big) - b_i^{\mathrm{ref}} - (-1)^t\Big(2 S - 2\sum_{r = i + 1}^n a_r x_r\Big) \;=\; b_{i - 1}^{\mathrm{ref}} + (-1)^{t + 1}\Big(2 S - 2 \sum_{r = i}^n a_r x_r\Big),$$
  completing the induction.

Finally, apply the Claim at $t = n$: we have $k \ge n$, $b_0^{\mathrm{ref}} = 0$, and
$$\beta_{k - n} \;=\; (-1)^n \Big(2 S - 2 \sum_{r = 1}^n a_r x_r\Big) \;\in\; [-2 A,\; 2 A].$$
If $k > n$, then $k - n \ge 1$, so $(5)$ gives $u_1 < \beta_{k - n} \le 2 A$; however, by Lemma 2, every point $u \in P(\mathcal{I}) \setminus \{0, D\}$ satisfies $u \ge \min(L_1) \ge B - A = 15 A > 2 A$, a contradiction. Therefore $k = n$, whence $\beta_{k - n} = \beta_0 = 0$, and thus
$$2 S - 2 \sum_{r = 1}^n a_r x_r \;=\; 0 \quad\Longrightarrow\quad \sum_{r = 1}^n a_r x_r \;=\; S. \qquad\square$$

**Proof of Theorem 1.** Combining Corollary 1, Lemma 2, Lemma 3, and Lemma 4 establishes that `Subset Sum` $\le_p$ `CRA-Decision` on collinear integer points in $\mathbb{Z} \subset \mathbb{R}^1$ (and in $\mathbb{Z} \times \{0\}^{d-1} \subset \mathbb{R}^d$ under every $\ell_p$ metric, $1 \le p \le \infty$) and on integer-weighted path graphs $P_{2n+2}$, with $\mathsf{NP}$-membership holding for all finite integer metrics. $\square$

---

## 4. Proof of Theorem 2 (Exact $O(m D)$ Pseudopolynomial-Time Algorithm on $\mathbb{R}^1$ and Weighted Paths)

Let $P = \{p_0, p_1, \dots, p_{m-1}\} \subset \mathbb{Z}$ with $0 = p_0 < p_1 < \dots < p_{m-1} = D$ ($m \ge 2$). (For a weighted path $P_m$ with positive integer edge weights $w_1, \dots, w_{m-1}$, taking prefix sums $p_0 = 0$ and $p_i = \sum_{j=1}^i w_j$ gives an isometric 1D point set with $D = \sum_{j=1}^{m-1} w_j$.)

### Lemma 5 (Non-Overlapping Integer Optimal Assignment on $\mathbb{R}^1$)
For $P = \{0 = p_0 < p_1 < \dots < p_{m-1} = D\} \subset \mathbb{Z}$, there exists an optimal integer connected range assignment $r^* : P \to \mathbb{Z}_{\ge 0}$ whose positive-radius centers $u_1 < u_2 < \dots < u_k$ ($k \ge 1$) have pairwise interior-disjoint tangent intervals $I_j = [u_j - r^*(u_j),\; u_j + r^*(u_j)]$:
1. $u_1 - r^*(u_1) \le 0$;
2. $u_{j+1} - r^*(u_{j+1}) = u_j + r^*(u_j)$ for all $1 \le j \le k - 1$;
3. setting $R_j := u_j + r^*(u_j)$, we have $0 \le R_1 < R_2 < \dots < R_{k-1} < D \le R_k \le 2 D$.

**Proof.** First, observe that for any $r : P \to \mathbb{Z}_{\ge 0}$ with support $S := \{p \in P : r(p) > 0\}$ and intervals $I(p) := [p - r(p), p + r(p)]$, two points $p, q \in S$ are adjacent in $H(r)$ iff $I(p) \cap I(q) \neq \emptyset$, and a zero-radius point $q \in P \setminus S$ is adjacent to $p \in S$ iff $q \in I(p)$. Consequently, $H(r)$ is connected **if and only if** $\bigcup_{p \in S} I(p)$ is a single closed interval containing $[0, D]$:
- ($\Rightarrow$) If $H(r)$ is connected, then $S \neq \emptyset$ (as $D > 0$), every $q \in P \setminus S$ must lie in $I(p)$ for some $p \in S$ (else $q$ is isolated), so $0, D \in \bigcup_{p \in S} I(p)$; and if the interval intersection graph on $S$ were disconnected, $H(r)$ would be disconnected (no $q \in P \setminus S$ can lie in two disjoint components). Hence $\bigcup_{p \in S} I(p)$ is a connected union of compact intervals containing $0$ and $D$, i.e., a closed interval $[L, R] \supseteq [0, D]$.
- ($\Leftarrow$) If $\bigcup_{p \in S} I(p) = [L, R] \supseteq [0, D]$, then every $q \in P \setminus S \subseteq [0, D]$ belongs to some $I(p)$ ($p \in S$), and the interval intersection graph on $S$ is connected (a disconnected partition $S = S_1 \sqcup S_2$ would split the connected interval $[L, R]$ into two disjoint nonempty closed sets). Thus $H(r)$ is connected.

By Lemma 1, start with any optimal integer assignment $r : P \to \{0, \dots, D\}$. Since $r$ is optimal, no interval $I(p)$ ($p \in S$) is contained in another $I(q)$ ($q \in S \setminus \{p\}$), otherwise setting $r(p) \leftarrow 0$ preserves $\bigcup_{x \in S} I(x)$ while strictly reducing $\sum r$. Ordering $S = \{u_1 < u_2 < \dots < u_k\}$ by center, non-nesting forces both $L_j := u_j - r(u_j)$ and $R_j := u_j + r(u_j)$ to be strictly increasing: $L_1 < \dots < L_k$ and $R_1 < \dots < R_k$. Connectivity gives $L_1 \le 0$, $R_k \ge D$, and $L_{j+1} \le R_j$ for all $1 \le j \le k - 1$.

While there exists an overlap, let $j \in \{1, \dots, k - 1\}$ be the **smallest** index with $L_{j+1} < R_j$, and set $\ell := R_j - L_{j+1} \in \mathbb{Z}_{> 0}$.
- **Case A ($\ell \ge r(u_{j+1})$, i.e., $R_j \ge u_{j+1}$):** Update $r(u_j) \leftarrow r(u_j) + r(u_{j+1})$ and $r(u_{j+1}) \leftarrow 0$. Total cost and integrality are preserved; the new interval $[L_j - r(u_{j+1}),\; R_j + r(u_{j+1})]$ contains $I(u_j) \cup I(u_{j+1})$ since $R_j + r(u_{j+1}) \ge u_{j+1} + r(u_{j+1}) = R_{j+1}$, so $\bigcup_{p \in S} I(p)$ still covers $[0, D]$; and $k = |S|$ strictly decreases by $1$ (if any nesting is newly created, deleting nested disks would strictly decrease $\sum r$, contradicting optimality).
- **Case B ($0 < \ell < r(u_{j+1})$, i.e., $R_j < u_{j+1}$):** Shrink $r(u_{j+1}) \leftarrow r(u_{j+1}) - \ell \in \mathbb{Z}_{> 0}$. The new interval $I'(u_{j+1}) = [R_j,\; R_{j+1} - \ell]$ is exactly tangent to $I(u_j)$ at $R_j$.
  - *Subcase B1 ($j + 1 < k$):* Increase $r(u_{j+2}) \leftarrow r(u_{j+2}) + \ell \in \mathbb{Z}_{>0}$. Total cost and integrality are unchanged; $L'_{j+2} = L_{j+2} - \ell \le R_{j+1} - \ell = R'_{j+1}$ and $R'_{j+2} = R_{j+2} + \ell > R_{j+2}$, so $\bigcup I$ still covers $[0, D]$; no nesting can arise (by optimality); $k$ is unchanged; and the smallest overlap index strictly increases to at least $j + 1$.
  - *Subcase B2 ($j + 1 = k$):* Look at $R'_k = R_k - \ell$. If $R'_k \ge D$, the shrunk solution already covers $[0, D]$ with cost $\mathrm{OPT} - \ell < \mathrm{OPT}$, impossible. Hence $u_k < R'_k < D \le R_k$, which implies $D \notin S$ (previously $r(D) = 0$). Set $r(D) \leftarrow D - R'_k = \ell - (R_k - D) \in \mathbb{Z}_{> 0}$. Its total cost is $\mathrm{OPT} - (R_k - D) \le \mathrm{OPT}$, so optimality forces $R_k = D$ and $r(D) = \ell$. The new interval $[R'_k, D + \ell]$ is exactly tangent to $I'(u_k)$ at $R'_k$, covers $[R'_k, D]$, and leaves **zero** overlaps.

Each step either strictly decreases $k$ (Case A), preserves $k$ and strictly increases the smallest overlap index $j$ (Subcase B1), or eliminates all overlaps immediately (Subcase B2). Therefore the loop terminates in at most $k^2$ steps with a non-overlapping integer optimal assignment $r^*$.

Finally, check property (3): if $R_j \ge D$ for some $j < k$, dropping $u_{j+1}, \dots, u_k$ would remain connected with strictly smaller cost, contradicting optimality; thus $R_1 < \dots < R_{k-1} < D \le R_k$. Moreover, $r^*(u_k) \le \mathrm{OPT}_{\mathrm{CRA}}(P) \le D$ (since assigning $r(0) = D$ alone connects $P$ at cost $D$), so $R_k = u_k + r^*(u_k) \le D + D = 2 D$. $\square$

### Exact $O(m D)$ Dynamic Program (Proof of Theorem 2)
For each integer $b \in \{0, 1, \dots, 2 D\}$, define $\mathrm{dp}[b]$ as the minimum total radius of a sequence of pairwise interior-disjoint tangent integer disks centered in $P$ whose union is a single interval $[L, b]$ with $L \le 0$.

1. **Initialization ($k = 1$, $O(m + D)$ time):** A single disk centered at $p \in P$ with integer radius $r \ge 0$ covers $[0, b]$ with right endpoint $b = p + r$ iff $p - r \le 0 \iff 2p \le b$, at cost $r = b - p$. Minimizing $b - p$ over $p \in P$ with $2p \le b$ is achieved by $p_{\max}(b) := \max\{p \in P : 2p \le b\}$ (which exists since $0 \in P$). A single two-pointer sweep over $b = 0, 1, \dots, 2 D$ sets $\mathrm{dp}[b] \leftarrow b - p_{\max}(b)$ in $O(m + D)$ time.
2. **Transitions ($O(m D)$ time):** For $b = 0, 1, \dots, D - 1$ in strictly increasing order, and for every $p \in P$ with $p > b$: adding a disk centered at $p$ tangent to $b$ has integer radius $r = p - b > 0$ and right endpoint $b' = 2p - b \in \{b + 1, \dots, 2 D\}$ (since $b < p \le D$ and $b \ge 0$ imply $b < 2p - b \le 2 D$). Update
   $$\mathrm{dp}[2p - b] \;\leftarrow\; \min\big(\mathrm{dp}[2p - b],\; \mathrm{dp}[b] + (p - b)\big).$$
3. **Output:** Return $\min_{D \le b \le 2 D} \mathrm{dp}[b]$, and recover $r^*$ via standard predecessor pointers in $O(D)$ time.

**Correctness and Runtime.** Every state transition strictly increases $b$ ($2p - b > b$), so all predecessors of $b'$ are finalized before $b'$ is expanded. By induction on $k$, every valid non-overlapping integer sequence satisfying Lemma 5 corresponds to a path from initialization to $b = R_k \in [D, 2 D]$ of identical total cost, so $\min_{D \le b \le 2D} \mathrm{dp}[b] \le \mathrm{OPT}_{\mathrm{CRA}}(P)$. Conversely, any path ending at $b \in [D, 2 D]$ reconstructs a valid integer radius assignment whose intervals form a contiguous chain $[L, b] \supseteq [0, D]$ (note that all centers along a path are strictly increasing, since $u_{j+1} > R_j = u_j + r_j > u_j$, so no center is assigned two radii), hence induces a connected graph $H(r)$ of cost $\mathrm{dp}[b] \ge \mathrm{OPT}_{\mathrm{CRA}}(P)$. The algorithm performs at most $m$ updates for each $b \in \{0, \dots, D - 1\}$, running in $O(m D)$ time and $O(D)$ space. $\square$
