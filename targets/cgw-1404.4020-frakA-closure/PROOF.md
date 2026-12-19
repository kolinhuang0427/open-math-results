# Proof: Closure of $\mathcal{F}_{\mathfrak{A}}$ under All $(\mathcal{F}_{\mathfrak{A}} \cup \mathcal{T}_2 \cup \mathcal{T}_1)$-Gates and the Left Eigenvector $(1, -3, 2)$

Resolves the open remark in Jin-Yi Cai, Heng Guo, and Tyson Williams, *"The Complexity of Counting Edge Colorings and a Dichotomy for Some Higher Domain Holant Problems"*, `arXiv:1404.4020v1`, Appendix C (`Appendix.C.Invariant.tex` L382–389):

> "For example, consider the set $\mathcal{F}_{\mathfrak{A}} = \{\langle a,b,c \rangle \mid a,b,c \in \mathbb{C} \text{ and } \mathfrak{A} = 0\}$, where $\mathfrak{A} = a - 3b + 2c$. It seems that $\mathcal{F}_{\mathfrak{A}}$ is closed under symmetric ternary constructions, such as those in Section~\ref{subsec:ternary:construct}. In particular, $(1,-3,2)$ is a row eigenvector of the recurrence matrix for every recursive ternary construction with symmetric signatures that we tried. However, we do not know how to prove this closure property."

---

## Theorem & Corollaries

Fix any integer domain size $\kappa \ge 3$. Let $\mathcal{T}_1$, $\mathcal{T}_2$, and $\mathcal{T}_3$ denote the sets of complex-valued succinct domain-invariant signatures of types $\tau_1$ (unary), $\tau_2$ (binary), and $\tau_3$ (ternary), respectively, and let
$$\mathcal{F}_{\mathfrak{A}} := \{\langle a, b, c \rangle \in \mathcal{T}_3 : a - 3b + 2c = 0\}.$$

For any integer $r \ge 0$, call a tensor $F : [\kappa]^r \to \mathbb{C}$ a **matching-partition tensor** if it is a $\mathbb{C}$-linear combination of functions of the form
$$P_{\mathcal{M}}(x_1, \dots, x_r) := \prod_{\{i, j\} \in \mathcal{M}} \delta_{x_i, x_j},$$
where $\mathcal{M}$ ranges over all matchings (sets of pairwise disjoint $2$-element subsets) on $\{1, \dots, r\}$ and $\delta_{u, v} \in \{0, 1\}$ is the Kronecker delta. (The empty matching $\mathcal{M} = \emptyset$ gives the constant function $1$.)

**Theorem (Closure of Matching-Partition Tensors).**
1. Every signature in $\mathcal{T}_1 \cup \mathcal{T}_2 \cup \mathcal{F}_{\mathfrak{A}}$ is a matching-partition tensor.
2. For every (not necessarily planar) Holant gadget $\Gamma$ whose vertices are assigned signatures from $\mathcal{T}_1 \cup \mathcal{T}_2 \cup \mathcal{F}_{\mathfrak{A}}$ (allowing parallel edges and self-loops) and which has $r \ge 0$ dangling (external) edges, the realized $r$-ary signature $F_\Gamma : [\kappa]^r \to \mathbb{C}$ is a matching-partition tensor.
3. For $r = 3$, a succinct signature $f = \langle a, b, c \rangle \in \mathcal{T}_3$ is a matching-partition tensor **if and only if** $f \in \mathcal{F}_{\mathfrak{A}}$. Consequently, every ternary signature in $\mathcal{T}_3$ realized by any $(\mathcal{F}_{\mathfrak{A}} \cup \mathcal{T}_2 \cup \mathcal{T}_1)$-gate lies in $\mathcal{F}_{\mathfrak{A}}$. (In fact, even without assuming symmetry of $F_\Gamma$, any $r = 3$ matching-partition tensor satisfies $F_\Gamma(1, 1, 1) - F_\Gamma(1, 1, 2) - F_\Gamma(1, 2, 1) - F_\Gamma(2, 1, 1) + 2 F_\Gamma(1, 2, 3) = 0$.)

**Corollary (Row Eigenvector $(1, -3, 2)$).**
Let $M \in \mathbb{C}^{3 \times 3}$ be the recurrence matrix of any recursive ternary construction $f_{s+1} = M f_s$ (expressing a type-$\tau_3$ signature $f_{s+1} = (a_{s+1}, b_{s+1}, c_{s+1})^{\mathsf{T}}$ in terms of a single occurrence of $f_s = (a_s, b_s, c_s)^{\mathsf{T}}$ inside a gadget whose remaining vertices carry fixed signatures from $\mathcal{T}_1 \cup \mathcal{T}_2 \cup \mathcal{F}_{\mathfrak{A}}$). Then $v^{\mathsf{T}} := (1, -3, 2)$ is a left (row) eigenvector of $M$, i.e., $v^{\mathsf{T}} M = \lambda v^{\mathsf{T}}$ for some $\lambda \in \mathbb{C}$.

*(Note on `M` with $\lambda = 0$: if $v^{\mathsf{T}} M = 0$, the gadget sends all of $\mathbb{C}^3$ into $\mathcal{F}_{\mathfrak{A}}$, so $v^{\mathsf{T}}$ is a row eigenvector with eigenvalue $0$. Note also on the hypothesis: fixed ternary signatures outside $\mathcal{F}_{\mathfrak{A}}$, such as $\mathrm{EQ}_3 = \langle 1, 0, 0 \rangle$, cannot be included — see the negative control below.)*

---

## Proof

### Step 1: Generators are matching-partition tensors (Parts 1 and 3)

- **Arity $1$ ($\mathcal{T}_1$):** Every $\langle z \rangle \in \mathcal{T}_1$ equals $z \cdot P_{\emptyset}(x_1)$.
- **Arity $2$ ($\mathcal{T}_2$):** Every $\langle x, y \rangle \in \mathcal{T}_2$ equals $y \cdot P_{\emptyset}(x_1, x_2) + (x - y) \cdot P_{\{\{1, 2\}\}}(x_1, x_2)$: when $x_1 = x_2$ this gives $y + (x - y) = x$, and when $x_1 \neq x_2$ it gives $y$.
- **Arity $3$ ($\mathcal{F}_{\mathfrak{A}}$):** The matchings on $\{1, 2, 3\}$ are $\emptyset$, $\{\{1, 2\}\}$, $\{\{2, 3\}\}$, and $\{\{1, 3\}\}$. Define
  $$T_0(x_1, x_2, x_3) := P_{\emptyset} = 1, \qquad T_1(x_1, x_2, x_3) := \delta_{x_1, x_2} + \delta_{x_2, x_3} + \delta_{x_1, x_3}.$$
  Evaluating on tuples with $1, 2, 3$ distinct values gives $T_0 = \langle 1, 1, 1 \rangle$ and $T_1 = \langle 3, 1, 0 \rangle$. Notice that any symmetric ($S_3$-invariant) linear combination of matching-partition functions on $\{1, 2, 3\}$ must assign equal coefficients to $\delta_{x_1, x_2}$, $\delta_{x_2, x_3}$, and $\delta_{x_1, x_3}$, so it is of the form $\alpha T_0 + \beta T_1 = \langle \alpha + 3\beta,\, \alpha + \beta,\, \alpha \rangle$ for some $\alpha, \beta \in \mathbb{C}$.
  - Clearly $a - 3b + 2c = (\alpha + 3\beta) - 3(\alpha + \beta) + 2\alpha = 0$.
  - Conversely, if $\langle a, b, c \rangle \in \mathcal{F}_{\mathfrak{A}}$, then $a = 3b - 2c$, so setting $\alpha := c$ and $\beta := b - c$ gives
    $$\alpha T_0 + \beta T_1 = \langle c + 3(b - c),\, c + (b - c),\, c \rangle = \langle 3b - 2c,\, b,\, c \rangle = \langle a, b, c \rangle.$$
  This proves Part 1 and the equivalence in Part 3. Finally, for each individual matching-partition function $P_{\mathcal{M}}$ on $\{1, 2, 3\}$, the alternating sum $\Lambda(F) := F(1,1,1) - F(1,1,2) - F(1,2,1) - F(2,1,1) + 2F(1,2,3)$ vanishes: $\Lambda(1) = 1 - 1 - 1 - 1 + 2 = 0$, $\Lambda(\delta_{x_1, x_2}) = 1 - 1 - 0 - 0 + 0 = 0$, and symmetrically $\Lambda(\delta_{x_2, x_3}) = \Lambda(\delta_{x_1, x_3}) = 0$. By linearity, $\Lambda(F) = 0$ for every matching-partition tensor of arity $3$.

### Step 2: Closure under arbitrary Holant gadget contraction (Part 2)

Let $\Gamma$ be any finite multigraph (possibly with parallel edges and self-loops) with vertex set $V$, internal edge set $E_{\mathrm{int}}$ (each edge joins two distinct half-edges at vertices of $V$, possibly at the same vertex for a self-loop), and $r$ external (dangling) edges $e_1, \dots, e_r$ (each attached to one half-edge at a vertex of $V$). Let $H$ be the set of all half-edges of $\Gamma$; thus $H$ is partitioned into the $r$ external half-edges $H_{\mathrm{ext}} = \{h_1, \dots, h_r\}$ and the $2|E_{\mathrm{int}}|$ internal half-edges paired by $E_{\mathrm{int}}$.

Each vertex $u \in V$ carries a signature $f_u \in \mathcal{T}_1 \cup \mathcal{T}_2 \cup \mathcal{F}_{\mathfrak{A}}$ on its incident half-edges $H_u$. By Step 1, each $f_u$ is a finite $\mathbb{C}$-linear combination $\sum_{\mathcal{M}_u} c_{u, \mathcal{M}_u} P_{\mathcal{M}_u}$, where each $\mathcal{M}_u$ is a matching on $H_u$.

By multilinearity of the Holant signature sum,
$$F_\Gamma(x_1, \dots, x_r) = \sum_{\sigma : E_{\mathrm{int}} \to [\kappa]} \prod_{u \in V} f_u(\sigma, x) = \sum_{(\mathcal{M}_u)_{u \in V}} \left(\prod_{u \in V} c_{u, \mathcal{M}_u}\right) \sum_{\sigma : E_{\mathrm{int}} \to [\kappa]} \prod_{u \in V} P_{\mathcal{M}_u}(\sigma, x),$$
where each half-edge $h \in H$ receives value $x_j$ if $h = h_j \in H_{\mathrm{ext}}$, or $\sigma(e)$ if $h$ is an endpoint of $e \in E_{\mathrm{int}}$.

It therefore suffices to show that for **every** fixed choice of matchings $(\mathcal{M}_u)_{u \in V}$, the inner sum
$$S(x_1, \dots, x_r) := \sum_{\sigma : E_{\mathrm{int}} \to [\kappa]} \prod_{u \in V} P_{\mathcal{M}_u}(\sigma, x)$$
is a matching-partition tensor in $(x_1, \dots, x_r)$!

Form the undirected graph $G_{\mathcal{M}}$ whose vertex set is the set of all half-edges $H$, and whose edge set is
$$E(G_{\mathcal{M}}) := \underbrace{\bigcup_{u \in V} \mathcal{M}_u}_{\text{matching edges}} \;\cup\; \underbrace{\{\{h, h'\} : \{h, h'\} \text{ are the two half-edges of some } e \in E_{\mathrm{int}}\}}_{\text{internal-edge pairs}}.$$
Examine the degree of every vertex $h \in H$ in $G_{\mathcal{M}}$:
- Since the sets $H_u$ partition $H$ and each $\mathcal{M}_u$ is a matching on $H_u$, every $h \in H$ is incident to **at most $1$** matching edge.
- Every internal half-edge $h \in H \setminus H_{\mathrm{ext}}$ is incident to **exactly $1$** internal-edge pair, so $\deg_{G_{\mathcal{M}}}(h) \le 2$.
- Every external half-edge $h_j \in H_{\mathrm{ext}}$ is incident to **$0$** internal-edge pairs, so $\deg_{G_{\mathcal{M}}}(h_j) \le 1$.

Now, a pair $(\sigma, x)$ contributes $1$ to $S(x_1, \dots, x_r)$ if and only if the induced coloring $\mathrm{val} : H \to [\kappa]$ (setting $\mathrm{val}(h_j) = x_j$ on $H_{\mathrm{ext}}$ and $\mathrm{val}(h) = \mathrm{val}(h') = \sigma(e)$ on each $e \in E_{\mathrm{int}}$) is **constant on every connected component** of $G_{\mathcal{M}}$; otherwise it contributes $0$.

Let $\mathcal{C}$ be the set of connected components of $G_{\mathcal{M}}$. For each component $K \in \mathcal{C}$, consider $K \cap H_{\mathrm{ext}}$:
- If $|K| = 1$, then $K$ consists of a single external half-edge $h_j$ (no internal edges, so it imposes no constraint on $x_j$ and contributes factor $1$).
- If $|K| \ge 2$, then $K$ is a connected graph of maximum degree at most $2$ (hence a path or a cycle). A cycle has no vertices of degree $\le 1$, so it contains $0$ external half-edges. A path has exactly $2$ endpoints of degree $1$, and every vertex in $K \cap H_{\mathrm{ext}}$ has degree $\le 1$, so $K \cap H_{\mathrm{ext}}$ has size **at most $2$**!

Therefore, every component $K \in \mathcal{C}$ falls into one of three disjoint cases:
1. $|K \cap H_{\mathrm{ext}}| = 0$: all internal edges in $K$ must share a single color in $[\kappa]$, yielding exactly $\kappa$ valid colorings (factor $\kappa$).
2. $|K \cap H_{\mathrm{ext}}| = 1$, say $K \cap H_{\mathrm{ext}} = \{h_j\}$: for every choice of $x_j \in [\kappa]$, all internal edges in $K$ are uniquely forced to color $x_j$ (factor $1$).
3. $|K \cap H_{\mathrm{ext}}| = 2$, say $K \cap H_{\mathrm{ext}} = \{h_i, h_j\}$ ($i \neq j$): valid colorings exist iff $x_i = x_j$, in which case all internal edges in $K$ are uniquely forced to color $x_i$ (factor $\delta_{x_i, x_j}$).

Since distinct components share no internal edges, the choices of color on distinct components are completely independent. Letting $c_0$ be the number of components of type (1) and letting $\mathcal{M}_{\mathrm{ext}} := \{\{i, j\} : \exists K \in \mathcal{C},\; K \cap H_{\mathrm{ext}} = \{h_i, h_j\}\}$ (which is a **matching** on $\{1, \dots, r\}$ because the components in $\mathcal{C}$ are pairwise disjoint!), we obtain
$$S(x_1, \dots, x_r) = \kappa^{c_0} \prod_{\{i, j\} \in \mathcal{M}_{\mathrm{ext}}} \delta_{x_i, x_j} = \kappa^{c_0} P_{\mathcal{M}_{\mathrm{ext}}}(x_1, \dots, x_r).$$
Thus $S$, and by linearity $F_\Gamma$, is a matching-partition tensor.

### Step 3: Left eigenvector $(1, -3, 2)$ (Corollary)

Let $M \in \mathbb{C}^{3 \times 3}$ be the linear transition matrix mapping a type-$\tau_3$ input vector $f = (a, b, c)^{\mathsf{T}}$ to the type-$\tau_3$ output vector $M f$ (or the $S_3$-symmetrized triple $(F(1,1,1), \frac{1}{3}(F(1,1,2)+F(1,2,1)+F(2,1,1)), F(1,2,3))^{\mathsf{T}}$) realized by a ternary gadget containing one occurrence of $f$ and fixed signatures from $\mathcal{T}_1 \cup \mathcal{T}_2 \cup \mathcal{F}_{\mathfrak{A}}$. By Parts 2 and 3, whenever $v^{\mathsf{T}} f = 0$ (where $v^{\mathsf{T}} = (1, -3, 2)$), we have $v^{\mathsf{T}} M f = \Lambda(F) = 0$. Hence $\ker(v^{\mathsf{T}}) \subseteq \ker(v^{\mathsf{T}} M)$. Since $v^{\mathsf{T}}$ is a nonzero linear functional on $\mathbb{C}^3$, basic linear algebra implies $v^{\mathsf{T}} M = \lambda v^{\mathsf{T}}$ for some scalar $\lambda \in \mathbb{C}$. (Indeed, explicitly writing $v^{\mathsf{T}}$ in the dual basis with $\mathbb{C}^3 = \ker(v^{\mathsf{T}}) \oplus \mathbb{C} e_1$ gives $\lambda = (v^{\mathsf{T}} M e_1) / (v^{\mathsf{T}} e_1)$.) Thus $(1, -3, 2)$ is a row eigenvector of $M$. $\square$

---

## Remark: Why $\mathcal{F}_{\mathfrak{A}}$ Appears in Section 7.1

This explains every algebraic identity in `7.1.Ternary.tex`:
- In Lemma `lem:ternary:construct_abb`, putting $\langle x, y \rangle \in \mathcal{T}_2$ on the three legs of $\langle a, b, c \rangle \in \mathcal{F}_{\mathfrak{A}}$ acts by $v^{\mathsf{T}} M = (x - y)^3 v^{\mathsf{T}}$ (since the only term of $M$ connecting all three external legs uses the $\delta$-part $(x - y)\delta$ on all three binary legs).
- In Lemma `lem:ternary:fixed_point`, the triangle gadget puts three copies of $\langle 3s - 2t, s, t \rangle \in \mathcal{F}_{\mathfrak{A}}$ on a triangle and outputs $\langle 3s' - 2t', s', t' \rangle \in \mathcal{F}_{\mathfrak{A}}$ because the triangle is an $\mathcal{F}_{\mathfrak{A}}$-gate.

---

## Mechanical Verification

Executed via pure stdlib, zero-float script `verify.py` (`.venv/bin/python -B -W error -u targets/cgw-1404.4020-frakA-closure/verify.py`), using exact `fractions.Fraction` arithmetic:
- Confirms $\langle 3b - 2c, b, c \rangle = c T_0 + (b - c) T_1$ for $\kappa \in \{3, 4, 5, 6\}$.
- Confirms exact closure, exact agreement with the published formulas of `lem:ternary:construct_abb` (L78–83) and `lem:ternary:fixed_point` (L201–209), and exact left eigenvector $(1, -3, 2)$ of the $3 \times 3$ transition matrix for both the local holographic transformation gadget ($\kappa = 3..6$, $\lambda = (x - y)^3$) and an inhomogeneous triangle gadget ($\kappa = 3..5$).
- Confirms $\mathfrak{A}(F) = 0$ on an asymmetric mixed $\mathcal{F}_{\mathfrak{A}} \cup \mathcal{T}_2 \cup \mathcal{T}_1$ gadget ($\kappa = 3, 4$), a $5$-vertex mixed $\mathcal{F}_{\mathfrak{A}} \cup \mathcal{T}_2$ gadget ($\kappa = 3$), and the exact $4$-ary matching decomposition of two glued $T_1$'s ($\kappa = 3, 4$).
- Confirms negative control: introducing $\mathrm{EQ}_3 = \langle 1, 0, 0 \rangle \notin \mathcal{F}_{\mathfrak{A}}$ yields $\mathfrak{A} = 2 \neq 0$.

## Scope & Caveats

- Proves closure of $\mathcal{F}_{\mathfrak{A}}$ under all (planar or non-planar) Holant gates built from $\mathcal{F}_{\mathfrak{A}} \cup \mathcal{T}_2 \cup \mathcal{T}_1$ (all domain sizes $\kappa \ge 3$), and that $(1, -3, 2)$ is a left eigenvector of every corresponding $3 \times 3$ linear recurrence matrix $M$.
- Does not apply if fixed ternary signatures outside $\mathcal{F}_{\mathfrak{A}}$ (such as $\mathrm{EQ}_3 = \langle 1, 0, 0 \rangle$) or higher-arity non-matching-partition signatures are included in the gadget.
- Internal verification and auditing are not external peer review.
