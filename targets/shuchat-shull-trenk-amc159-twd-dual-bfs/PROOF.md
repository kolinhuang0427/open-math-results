# Proof: Basic Feasible Solutions of the Total Weak Discrepancy Dual LP

- **Problem:** Alan Shuchat, Randy Shull, and Ann N. Trenk, *"The total weak discrepancy of a partially ordered set"*, *Ars Mathematica Contemporanea* **4**(1) (2011), 95–109 (`doi:10.26493/1855-3974.159.1f8`, `amc:159`, `Zbl 1260.06001`), §4, p. 107 (PDF p. 13), Question 1.
- **Outcome:** **`proved` (answer: YES)**
- **Scope:** Answers only Question 1 of §4. Questions 2 and 3 (characterizing all optimal labelings for total weak discrepancy, and determining its range on classes of posets such as semiorders, interval orders, and split semiorders) are not addressed here.

> **Disclaimer:** This proof and its accompanying verification script are **not externally peer-reviewed and not formalized in Lean 4**.

---

## Theorem

Let $P = (V, \prec)$ be a finite irreflexive poset with $V = \{a_1, \dots, a_n\}$ ($n \ge 1$). Let $U = \{(a_i, a_j) : a_i \prec a_j\}$, let $U_1 = \{(a_i, a_j) : a_i \prec\cdot a_j\}$ be its covering-arc subset, and let $U_0 \subseteq U$ be any subset of up arcs (in particular, either $U_0 = U$ or $U_0 = U_1$), with $m = |U_0|$. Let $S_{\mathrm{unord}} = \{\{a_i, a_j\} : a_i \parallel a_j,\; i < j\}$ have size $p = |S_{\mathrm{unord}}|$, and let $S = \{(a_i, a_j) : a_i \parallel a_j\}$ be the corresponding $2p$ ordered side arcs. Consider the feasible polyhedron of the dual linear program $D_T$ (eq. (2.5) of Shuchat–Shull–Trenk 2011):
$$D = \bigl\{(u, s) \in \mathbb{R}^m \times \mathbb{R}^{2p} : A^T u + B^T s = 0_n,\;\; H^T s = e_p,\;\; u \ge 0_m,\;\; s \ge 0_{2p}\bigr\},$$
where:
- each column of $A^T$ corresponds to an up arc $(a_i, a_j) \in U_0$ and equals $e_i - e_j$ ($e_1, \dots, e_n$ being the standard basis of $\mathbb{R}^n$),
- each unordered incomparable pair $\{a_i, a_j\} \in S_{\mathrm{unord}}$ ($i < j$) contributes two columns $e_i - e_j$ and $e_j - e_i$ to $B^T$ (indexed by $s_{ij}$ and $s_{ji}$), and
- $H^T s = e_p$ imposes $s_{ij} + s_{ji} = 1$ for every $\{a_i, a_j\} \in S_{\mathrm{unord}}$.

Then every basic feasible solution (equivalently, every extreme point) $(u, s)$ of $D$ is a nonnegative circulation in $\vec{G}_P = (V, U_0 \cup S)$ satisfying:
1. $u_{ij} \in \mathbb{Z}_{\ge 0}$ for every $(a_i, a_j) \in U_0$, and
2. $(s_{ij}, s_{ji}) \in \{(1, 0),\, (0, 1),\, (1/2, 1/2)\}$ for every $\{a_i, a_j\} \in S_{\mathrm{unord}}$ (in particular, $s_{ij} \in \{0, 1/2, 1\}$ for every $(a_i, a_j) \in S$).

---

## Proof

Every feasible point $(u, s) \in D$ satisfies $A^T u + B^T s = 0_n$ with $u \ge 0_m$ and $s \ge 0_{2p}$, so it is a nonnegative circulation in $\vec{G}_P$ by definition. (When $n = 1$, $m = p = 0$ and $D = \{0\}$; when $p = 0$ and $n \ge 2$, $P$ is a chain, $U_0$ is acyclic, and $D = \{u \ge 0_m : A^T u = 0_n\} = \{0_m\}$, whose unique BFS is $0_m \in \mathbb{Z}_{\ge 0}^m$. The general argument below also covers $p = 0$.)

**Step 1 (Affine bijection eliminating side-pair equalities).**
Let $C^T$ be the $n \times p$ matrix with one column $e_i - e_j$ for each unordered incomparable pair $\{a_i, a_j\} \in S_{\mathrm{unord}}$ with $i < j$, and define the polyhedron
$$Q = \bigl\{(u, y) \in \mathbb{R}^m \times \mathbb{R}^p : A^T u + C^T y = 0_n,\;\; u \ge 0_m,\;\; -e_p \le y \le e_p\bigr\}.$$
Define affine maps $\Psi : D \to Q$ and $\Phi : Q \to D$ by
$$\Psi(u, s) = (u, y) \quad\text{with}\quad y_{ij} = s_{ij} - s_{ji},$$
$$\Phi(u, y) = (u, s) \quad\text{with}\quad s_{ij} = \frac{1 + y_{ij}}{2},\quad s_{ji} = \frac{1 - y_{ij}}{2}$$
for each $\{a_i, a_j\} \in S_{\mathrm{unord}}$ ($i < j$).

These maps are well-defined mutual inverses between $D$ and $Q$:
- If $(u, s) \in D$, then for each $\{a_i, a_j\} \in S_{\mathrm{unord}}$ ($i < j$), $s_{ij} + s_{ji} = 1$ and $s_{ij}, s_{ji} \ge 0$ imply $y_{ij} = s_{ij} - s_{ji} = 2s_{ij} - 1 \in [-1, 1]$, with $(1 + y_{ij})/2 = s_{ij}$ and $(1 - y_{ij})/2 = s_{ji}$.
- Conversely, if $(u, y) \in Q$, then $-1 \le y_{ij} \le 1$ implies $s_{ij}, s_{ji} \ge 0$, $s_{ij} + s_{ji} = 1$ (so $H^T s = e_p$), and $s_{ij} - s_{ji} = y_{ij}$.
- For every $\{a_i, a_j\} \in S_{\mathrm{unord}}$ ($i < j$),
  $$s_{ij}(e_i - e_j) + s_{ji}(e_j - e_i) = (s_{ij} - s_{ji})(e_i - e_j) = y_{ij}(e_i - e_j),$$
  so $B^T s = C^T y$, and hence $A^T u + B^T s = 0_n \iff A^T u + C^T y = 0_n$.

**Step 2 (Cycle perturbation in $Q$).**
Write $z = (u, y) \in Q$, indexed by the edge set $E_0 = U_0 \cup S_{\mathrm{unord}}$, where each $e = (a_i, a_j) \in U_0$ has canonical orientation $a_i \to a_j$ and coordinate $z_e = u_{ij}$, and each $e = \{a_i, a_j\} \in S_{\mathrm{unord}}$ ($i < j$) has canonical orientation $a_i \to a_j$ and coordinate $z_e = y_{ij}$.

Suppose for a contradiction that $(u, s) \in D$ fails (1) or (2). Let
$$F = \{e \in E_0 : z_e \notin \mathbb{Z}\}.$$
Then $F \neq \emptyset$:
- if $u_{ij} \notin \mathbb{Z}_{\ge 0}$, then $u_{ij} \ge 0$ forces $u_{ij} \notin \mathbb{Z}$ (and $u_{ij} > 0$);
- if $(s_{ij}, s_{ji}) \notin \{(1, 0), (0, 1), (1/2, 1/2)\}$, then $s_{ij} + s_{ji} = 1$ and $s_{ij}, s_{ji} \ge 0$ force $s_{ij} \notin \{0, 1/2, 1\}$, hence $y_{ij} = 2s_{ij} - 1 \in [-1, 1] \setminus \{-1, 0, 1\}$, so $y_{ij} \notin \mathbb{Z}$ (and both $s_{ij}, s_{ji} \in (0, 1)$).

Form the finite undirected graph $G_F = (V, F)$ whose edges are the underlying unordered pairs $\{a_i, a_j\}$ of elements of $F$. Because $P$ is irreflexive and asymmetric, $U_0$ and $S_{\mathrm{unord}}$ are disjoint (comparable vs. incomparable pairs), and each pair in $S_{\mathrm{unord}}$ appears once with $i < j$, $G_F$ is a **simple** graph (no loops and no parallel edges).

No vertex $v \in V$ has degree $1$ in $G_F$. Indeed, if $e_0 \in F$ were the unique edge of $F$ incident to $v$, then since $e_0$ is not a loop it would appear in row $v$ of $A^T u + C^T y = 0_n$ with coefficient $\sigma_{v, e_0} \in \{+1, -1\}$, while every other edge $e \in E_0 \setminus F$ incident to $v$ has $z_e \in \mathbb{Z}$ and coefficient $\sigma_{v, e} \in \{+1, -1\}$. Thus
$$\sigma_{v, e_0} z_{e_0} = -\sum_{e \in E_0 \setminus F} \sigma_{v, e} z_e \in \mathbb{Z},$$
giving $z_{e_0} \in \mathbb{Z}$, contradicting $e_0 \in F$.

Restricting $G_F$ to its non-isolated vertices therefore yields a nonempty finite simple graph (possibly disconnected) of minimum degree at least $2$. Let $v_0, v_1, \dots, v_t$ ($t \ge 1$) be a longest simple path in $G_F$. Since $\deg_{G_F}(v_t) \ge 2$, the endpoint $v_t$ has a neighbor $v_r \neq v_{t-1}$ in $G_F$ ($0 \le r \le t - 2$), yielding a simple cycle $C = (v_r, v_{r+1}, \dots, v_t, v_r)$ of length $L \ge 3$ contained in $F$.

Relabel the vertices of $C$ cyclically as $w_0, w_1, \dots, w_{L-1}$ (indices modulo $L$), and define $\delta = (\delta_u, \delta_y) \in \mathbb{R}^m \times \mathbb{R}^p$ by:
- $\delta_e = 0$ for all $e \in E_0 \setminus C$;
- for each $q \in \{0, \dots, L-1\}$ and cycle edge $e = \{w_q, w_{q+1}\} \in C$, set $\delta_e = +1$ if $e$ has canonical orientation $w_q \to w_{q+1}$, and $\delta_e = -1$ if $e$ has canonical orientation $w_{q+1} \to w_q$.

Then $\delta \neq 0$, and the column contribution of $e$ weighted by $\delta_e$ is $e_{w_q} - e_{w_{q+1}}$ in both cases, so the sum telescopes:
$$A^T \delta_u + C^T \delta_y = \sum_{q=0}^{L-1} (e_{w_q} - e_{w_{q+1}}) = 0_n.$$

Set
$$\varepsilon = \min_{e \in C} \min\bigl(z_e - \lfloor z_e \rfloor,\; \lceil z_e \rceil - z_e\bigr).$$
Because $C$ is finite and nonempty and $z_e \notin \mathbb{Z}$ for all $e \in C$, we have $0 < \varepsilon \le 1/2$. Let $z^\pm = z \pm \varepsilon \delta$. Both satisfy $A^T u^\pm + C^T y^\pm = 0_n$, and for every $e \in E_0$:
- if $e \notin C$, then $z_e^\pm = z_e$ remains within its bound;
- if $e \in C$, since $\delta_e \in \{-1, +1\}$ and $\varepsilon \le \min(z_e - \lfloor z_e \rfloor, \lceil z_e \rceil - z_e)$, we have $\lfloor z_e \rfloor \le z_e^\pm \le \lceil z_e \rceil$. For $e \in U_0 \cap C$, $z_e \ge 0$ gives $\lfloor z_e \rfloor \ge 0$, so $z_e^\pm \ge 0$. For $e \in S_{\mathrm{unord}} \cap C$, $-1 \le z_e \le 1$ gives $-1 \le \lfloor z_e \rfloor$ and $\lceil z_e \rceil \le 1$, so $-1 \le z_e^\pm \le 1$.

Hence $z^+, z^- \in Q$ are distinct (as $\varepsilon > 0$ and $\delta \neq 0$) and satisfy $z = \frac{1}{2}(z^+ + z^-)$.

**Step 3 (Pullback to $D$, rank, and BFS equivalence).**
Set $(u^\pm, s^\pm) = \Phi(z^\pm)$. Since $\Phi : Q \to D$ is an affine bijection, $(u^+, s^+)$ and $(u^-, s^-)$ are distinct points of $D$ satisfying
$$(u, s) = \frac{1}{2}\bigl((u^+, s^+) + (u^-, s^-)\bigr),$$
so $(u, s)$ is not an extreme point of $D$.

Moreover, setting $\delta_{s, ij} = \frac{1}{2}\delta_e$ and $\delta_{s, ji} = -\frac{1}{2}\delta_e$ for each $e = \{a_i, a_j\} \in C \cap S_{\mathrm{unord}}$ (and $0$ elsewhere) produces a nonzero vector $(\delta_u, \delta_s)$ in the nullspace of the full equality matrix $K = \begin{pmatrix} A^T & B^T \\ 0 & H^T \end{pmatrix}$ supported strictly inside $\mathrm{supp}(u, s)$ (since $e \in C \cap U_0 \implies u_e > 0$, and $e = \{a_i, a_j\} \in C \cap S_{\mathrm{unord}} \implies s_{ij}, s_{ji} \in (0, 1)$). Therefore the columns of $K$ indexed by $\mathrm{supp}(u, s)$ are linearly dependent, so $(u, s)$ is not a basic feasible solution with respect to any full-row-rank subsystem of the equalities.

*(Exact row rank of $K$.)* Suppose $\alpha^T [A^T, B^T] + \beta^T [0, H^T] = 0$ for $\alpha \in \mathbb{R}^n$, $\beta \in \mathbb{R}^p$. Each pair $\{a_i, a_j\} \in S_{\mathrm{unord}}$ yields $\alpha_i - \alpha_j + \beta_{ij} = 0$ and $\alpha_j - \alpha_i + \beta_{ij} = 0$; adding and subtracting gives $\beta_{ij} = 0$ and $\alpha_i = \alpha_j$, and each up arc $(a_i, a_j) \in U_0$ yields $\alpha_i = \alpha_j$. Thus $\alpha$ is constant on each connected component of the undirected graph $(V, U_0 \cup S_{\mathrm{unord}})$ and $\beta = 0$. Whenever $U_1 \subseteq U_0$ (in particular for both $U_0 = U_1$ and $U_0 = U$), $(V, U_0 \cup S_{\mathrm{unord}})$ is connected (any two incomparable vertices share a side edge, and any two comparable vertices are linked by a covering path in $U_1$), so $e_n^T [A^T, B^T] = 0$ is the sole linear dependency among rows and $\mathrm{rank}(K) = n - 1 + p$ (including $n = 1$ with $\mathrm{rank}(K) = 0$, and chains with $p = 0$ and $\mathrm{rank}(K) = n - 1$). More generally, for an arbitrary subset $U_0 \subseteq U$ with $c$ connected components in $(V, U_0 \cup S_{\mathrm{unord}})$, $\mathrm{rank}(K) = n - c + p$, and deleting one node row per component gives a full-row-rank subsystem with the same feasible set $D$ and the same nullspace argument above.

By contraposition, every basic feasible solution (extreme point) $(u, s)$ of $D$ satisfies (1) and (2). $\square$

---

## Remarks

1. **Equivalence to Hoffman–Kruskal total unimodularity:** Once the side-pair equalities $s_{ij} + s_{ji} = 1$ are eliminated via $y_{ij} = s_{ij} - s_{ji} \in [-1, 1]$, the polyhedron $Q$ is a standard bounded-edge network-circulation polytope whose equality matrix $[A^T, C^T]$ is a directed node-arc incidence matrix and hence totally unimodular (TU). By Hoffman–Kruskal, every extreme point of $Q$ is integral, which immediately gives $u_e \in \mathbb{Z}_{\ge 0}$ and $s_{ij} \in \{0, 1/2, 1\}$. The cycle-perturbation proof above is a self-contained elementary proof of the same conclusion, directly addressing §4 Q1 without citing TU.
2. **Why non-unimodular minors appear in $D_T$:** The paper notes (p. 103) that the primal constraint matrix $\begin{pmatrix} A & 0 \\ B & -H \end{pmatrix}$ is not TU. Likewise, in the dual matrix $K = \begin{pmatrix} A^T & B^T \\ 0 & H^T \end{pmatrix}$, whenever a basis contains both opposite side variables $s_{ij}$ and $s_{ji}$ of an incomparable pair $\{a_i, a_j\}$, those two columns and their corresponding node-difference and $H^T$-row entries form a $2 \times 2$ block $\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$ of determinant $2$ (multiplying the basis determinant by a power of $2$, e.g. `det13 = 2` for one doubled pair and `det12 = -4` for two doubled pairs in poset $Y$ below). Because the right-hand side is $(0_n, e_p)$ and the pair variables enter symmetrically, dividing by that factor of $2$ produces only half-integers $1/2$ on those paired side arcs (and integers on all up arcs).
3. **Half-integrality arises genuinely in BFS, and the converse is false:** Because $s_{ij} + s_{ji} = 1$, a side arc carries flow $1/2$ if and only if its reverse arc also carries flow $1/2$. The optimal dual solution on poset $Y$ in Figure 5 of the paper ($n=6, m=4, p=8$) has $12$ positive variables including $s_{14} = s_{41} = s_{56} = s_{65} = 1/2$, and those $12$ columns are linearly independent (an exact $12 \times 12$ minor has determinant $-4$), so it is a degenerate BFS of $D_T$ exhibiting flow $1/2$. (Exhaustive basis checks also show half-integral BFS on `1+1`, `2+1`, and `N`.) Conversely, not every circulation with integer up flows and side flows in $\{0, 1/2, 1\}$ is a BFS: on the $3$-antichain $1+1+1$ ($n=3, m=0, p=3$), the all-$1/2$ solution ($y = (0, 0, 0)$) is the midpoint of the two BFS $y = (+1, -1, +1)$ and $y = (-1, +1, -1)$, hence non-basic.

---

## Computational Verification

Running `.venv/bin/python -B -W error -u targets/shuchat-shull-trenk-amc159-twd-dual-bfs/verify.py` (strict pure-integer arithmetic, zero floats/division/modulo/power operators; exit `0`, `0.087s` total) yields:

```text
AST_OK imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1
TRIVIAL_OK singleton_rank=0 chain2_rank=1 unique_zero=True
BFS_EXHAUSTIVE 1+1 n=2 m=0 p=1 rank=2 bases=1 nonsing=1 distinct_bfs=1 half_bases=1
BFS_EXHAUSTIVE 1+1+1 n=3 m=0 p=3 rank=5 bases=6 nonsing=6 distinct_bfs=2 half_bases=0
BFS_EXHAUSTIVE 2+1 n=3 m=1 p=2 rank=4 bases=5 nonsing=5 distinct_bfs=2 half_bases=1
BFS_EXHAUSTIVE 2+2 n=4 m=2 p=4 rank=7 bases=120 nonsing=72 distinct_bfs=4 half_bases=0
BFS_EXHAUSTIVE N n=4 m=3 p=3 rank=6 bases=84 nonsing=51 distinct_bfs=4 half_bases=7
POSET_Y_OK fig4_match=20x14 det13_cov=2 det13_full=2 fig5_tw=3 fig5_supp=12 det12=-4 bijection_3pow8=6561
POSET_Z_OK n=7 m_cov=6 p=14 tw=9 dual_sum=9
CYCLE_PERTURB_OK 1+1+1_all_half scale=1 eps_num=1 cycle_len=3
CYCLE_PERTURB_OK 2+1_frac_up_side scale=3 eps_num=1 cycle_len=3
CYCLE_PERTURB_OK Y_frac_side_triangle scale=3 eps_num=1 cycle_len=3
ALL_CHECKS_PASSED
```
