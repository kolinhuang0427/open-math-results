# Exact Upper Bound $\overline{\mathcal{V}}_p(A_1, \dots, A_n) \le n + 1$ for $(n+2)$-Sparse Systems

**Target:** Pascal Koiran, Natacha Portier, and J. Maurice Rojas, *"Counting Tropically Degenerate Valuations and $p$-adic Approaches to the Hardness of the Permanent"* (`arXiv:1309.0486v1 [math.NT]`, Sep 2013), Theorem 1 (`thm:upper`), Assertion (2) and following conjecture (`20130902arxiv.tex`, ll. 410–421).

## Theorem

Let $p$ be any prime, let $n \ge 1$, and let $A_1, \dots, A_n \subset \mathbb{Z}^n$ be finite subsets such that $A := \bigcup_{i=1}^n A_i$ has cardinality $\#A = n + 2$ and every **acyclic** collection (forest) of $n$ distinct (unordered) pairs of points of $A$ determines an $n$-tuple of linearly independent vectors in $\mathbb{R}^n$. *(Note: KPR's statement omits the word "acyclic," which for $n \ge 3$ makes the literal hypothesis vacuous because any $3$ points form a triangle; KPR's proof ll. 1370–1388 uses the acyclic condition, and proving the bound under this weaker condition establishes both the intended and literal statements.)* Then for every system $F = (f_1, \dots, f_n)$ with $f_i \in \mathbb{C}_p[x_1^{\pm 1}, \dots, x_n^{\pm 1}]$, $\operatorname{supp}(f_i) \subseteq A_i$ for all $i$, and $Z^*_{\mathbb{C}_p}(F) := \{x \in (\mathbb{C}_p^*)^n : F(x) = \mathbf{0}\}$ finite,
$$\#\operatorname{ord}_p\!\bigl(Z^*_{\mathbb{C}_p}(F)\bigr) \le n + 1.$$
Consequently, $\overline{\mathcal{V}}_p(A_1, \dots, A_n) \le n + 1$.

*(Remark: The proof requires neither characteristic $0$ nor completeness; it holds identically over any algebraically closed field $K$ equipped with a nontrivial valuation $v : K^* \to \mathbb{R}$. Together with the lower bound $\mathcal{V}_p = n + 1$ established in `thm:upper` Assertion (2) for $A_i = \{\mathbf{0}, 2e_1, e_i + e_{i+1}\}$ ($i < n$), $A_n = \{\mathbf{0}, 2e_1, e_n\}$, the bound $n + 1$ is sharp for every $n \ge 1$ and every prime $p$.)*

---

## Proof

Write $A = \{a_0, a_1, \dots, a_{n+1}\}$. Multiplying every $f_i(x)$ by the unit monomial $x^{-a_0}$ preserves both $Z^*_{\mathbb{C}_p}(F)$ and $\operatorname{ord}_p(Z^*_{\mathbb{C}_p}(F))$, and translating $A$ by $-a_0$ preserves all difference vectors $a_j - a_k$. Thus we may assume without loss of generality that $a_0 = \mathbf{0}$.

Note that the $n$ vectors $a_1 = a_1 - a_0, \dots, a_n = a_n - a_0$ form a star (an acyclic collection of $n$ distinct pairs) $\{a_1, a_0\}, \dots, \{a_n, a_0\}$, so by hypothesis $a_1, \dots, a_n$ are linearly independent over $\mathbb{Q}$ (hence form a basis of $\mathbb{R}^n$).

If $Z^*_{\mathbb{C}_p}(F) = \emptyset$, then $\#\operatorname{ord}_p(Z^*_{\mathbb{C}_p}(F)) = 0 \le n + 1$ trivially. Assume henceforth that $Z^*_{\mathbb{C}_p}(F)$ is nonempty and finite.

### Step 1: The Unique Affine Dependency and Nonvanishing Subset Sums

Consider the subgroup of affine integer relations
$$\Lambda_A := \left\{ m = (m_0, \dots, m_{n+1}) \in \mathbb{Z}^{n+2} : \sum_{j=0}^{n+1} m_j = 0 \ \text{ and }\ \sum_{j=0}^{n+1} m_j a_j = \mathbf{0} \right\}.$$
Because $a_0 = \mathbf{0}$ and $a_1, \dots, a_n$ are linearly independent over $\mathbb{Q}$, the $(n+1) \times (n+2)$ integer matrix with columns $(1, a_j)^T$ has rank $n + 1$. Thus $\Lambda_A$ is a saturated rank-$1$ subgroup of $\mathbb{Z}^{n+2}$, so $\Lambda_A = \mathbb{Z} \cdot d$ for some primitive nonzero vector $d = (d_0, \dots, d_{n+1}) \in \mathbb{Z}^{n+2}$ (with $\gcd(d_0, \dots, d_{n+1}) = 1$).

**Lemma 1.** For every nonempty proper subset $S \subsetneq \{0, \dots, n+1\}$, we have $d(S) := \sum_{j \in S} d_j \neq 0$. In particular, $d_j \neq 0$ for all $j \in \{0, \dots, n+1\}$.

*Proof.* First suppose $d_m = 0$ for some $m$. Pick any $s \in \{0, \dots, n+1\} \setminus \{m\}$. Since $\sum_{j=0}^{n+1} d_j = 0$ and $\sum_{j=0}^{n+1} d_j a_j = \mathbf{0}$, we have
$$\sum_{j \notin \{m, s\}} d_j (a_j - a_s) = \sum_{j=0}^{n+1} d_j a_j - \left(\sum_{j=0}^{n+1} d_j\right) a_s = \mathbf{0}.$$
The $n$ unordered pairs $\{a_j, a_s\}$ ($j \notin \{m, s\}$) form a star (acyclic collection of $n$ distinct pairs, since $\#A = n + 2$), and the coefficients $d_j$ ($j \notin \{m, s\}$) cannot all vanish (otherwise $d_s = -\sum_{j \notin \{m,s\}} d_j = 0$ as well, contradicting $d \neq \mathbf{0}$). This contradicts the acyclic $n$-pairs hypothesis. Thus $d_j \neq 0$ for every $j$.

Now suppose $d(S) = 0$ for some nonempty proper subset $S \subsetneq \{0, \dots, n+1\}$. Let $S^c := \{0, \dots, n+1\} \setminus S$; then $S^c \neq \emptyset$ and $d(S^c) = -d(S) = 0$. Pick any $s \in S$ and any $t \in S^c$. Then
$$\sum_{j \in S \setminus \{s\}} d_j (a_j - a_s) + \sum_{k \in S^c \setminus \{t\}} d_k (a_k - a_t) = \sum_{j=0}^{n+1} d_j a_j - d(S) a_s - d(S^c) a_t = \mathbf{0}.$$
This is a linear relation among $(|S|-1) + (|S^c|-1) = n$ vectors determined by the unordered pairs $\{a_j, a_s\}$ ($j \in S \setminus \{s\}$) and $\{a_k, a_t\}$ ($k \in S^c \setminus \{t\}$). These $n$ pairs form a vertex-disjoint union of two stars (hence an acyclic collection of $n$ distinct pairs, because $S \cap S^c = \emptyset$ and all $a_j$ are distinct). Since $n \ge 1$ and every $d_j \neq 0$, this is a nontrivial linear dependence among an acyclic $n$-tuple of pairs, contradicting the hypothesis. $\square$

---

### Step 2: Reduction to a Projective Line Intersecting a Binomial Hypersurface

Define the monomial map $\mu : (\mathbb{C}_p^*)^n \to (\mathbb{C}_p^*)^{n+2}$ by $\mu(x) := (x^{a_0}, x^{a_1}, \dots, x^{a_{n+1}})$, and let
$$Y := \left\{ y \in (\mathbb{C}_p^*)^{n+2} : y_0 = 1 \ \text{ and }\ \prod_{j=0}^{n+1} y_j^{d_j} = 1 \right\}.$$

**Lemma 2.** $\mu((\mathbb{C}_p^*)^n) = Y$.

*Proof.* Clearly $\mu(x) \in Y$ for all $x \in (\mathbb{C}_p^*)^n$, since $a_0 = \mathbf{0}$ gives $x^{a_0} = 1$ and $\sum_j d_j a_j = \mathbf{0}$ gives $\prod_j (x^{a_j})^{d_j} = 1$. Conversely, let $y \in Y$, and let $L_A := \operatorname{span}_{\mathbb{Z}}\{a_1, \dots, a_{n+1}\} \subseteq \mathbb{Z}^n$. The surjective homomorphism $\phi : \mathbb{Z}^{n+1} \to L_A$ sending $e_j \mapsto a_j$ ($1 \le j \le n+1$) has kernel
$$\ker(\phi) = \left\{ (m_1, \dots, m_{n+1}) \in \mathbb{Z}^{n+1} : \sum_{j=1}^{n+1} m_j a_j = \mathbf{0} \right\} = \mathbb{Z} \cdot (d_1, \dots, d_{n+1}),$$
because $(m_0, m_1, \dots, m_{n+1}) \in \Lambda_A$ iff $m_0 = -\sum_{j=1}^{n+1} m_j$ and $\sum_{j=1}^{n+1} m_j a_j = \mathbf{0}$. The homomorphism $\psi : \mathbb{Z}^{n+1} \to \mathbb{C}_p^*$ given by $\psi(e_j) := y_j$ satisfies $\psi(d_1, \dots, d_{n+1}) = \prod_{j=1}^{n+1} y_j^{d_j} = y_0^{-d_0} \prod_{j=0}^{n+1} y_j^{d_j} = 1$, so $\psi$ descends to a homomorphism $\bar{\psi} : L_A \to \mathbb{C}_p^*$ with $\bar{\psi}(a_j) = y_j$ for $1 \le j \le n+1$. Since $\mathbb{C}_p$ is algebraically closed, $\mathbb{C}_p^*$ is a divisible (hence injective) abelian group, so $\bar{\psi}$ extends to a homomorphism $\widetilde{\psi} : \mathbb{Z}^n \to \mathbb{C}_p^*$. Setting $x := (\widetilde{\psi}(e_1), \dots, \widetilde{\psi}(e_n)) \in (\mathbb{C}_p^*)^n$ yields $x^{a_j} = \widetilde{\psi}(a_j) = y_j$ for all $j = 0, \dots, n+1$. $\square$

Write $f_i(x) = \sum_{j=0}^{n+1} c_{i,j} x^{a_j}$ ($1 \le i \le n$), where $c_{i,j} = 0$ if $a_j \notin A_i$, and let $C := (c_{i,j}) \in \mathbb{C}_p^{n \times (n+2)}$. By Lemma 2, $x \in Z^*_{\mathbb{C}_p}(F)$ iff $\mu(x) \in Y \cap \ker(C)$, and in particular $\mu(Z^*_{\mathbb{C}_p}(F)) = Y \cap \ker(C)$.

**Claim 1.** $\operatorname{rank}(C) = n$, and no coordinate vanishes identically on $\ker(C)$.

*Proof.* Since $Z^*_{\mathbb{C}_p}(F) \neq \emptyset$, pick $x^* \in Z^*_{\mathbb{C}_p}(F)$ and set $y^* := \mu(x^*) \in Y \cap \ker(C)$. Because all coordinates of $y^*$ are nonzero, no coordinate vanishes identically on $\ker(C)$.

To show $\operatorname{rank}(C) = n$, suppose for contradiction that $\operatorname{rank}(C) \le n - 1$, so $k := \dim \mathbb{P}(\ker C) = (n + 1) - \operatorname{rank}(C) \ge 2$. Write
$$P_+(y) := \prod_{d_j > 0} y_j^{d_j}, \qquad P_-(y) := \prod_{d_j < 0} y_j^{-d_j}.$$
Because $\sum_{j=0}^{n+1} d_j = 0$ and $d \neq \mathbf{0}$, $P_+$ and $P_-$ are homogeneous polynomials of the same degree $\ge 1$. Consider the zero locus $Z := \{[y] \in \mathbb{P}(\ker C) : P_+(y) - P_-(y) = 0\}$ inside $\mathbb{P}(\ker C) \cong \mathbb{P}^k(\mathbb{C}_p)$, and let $U := \{[y] \in \mathbb{P}^{n+1}(\mathbb{C}_p) : \prod_{j=0}^{n+1} y_j \neq 0\}$. Note $[y^*] \in Z \cap U$. If $(P_+ - P_-)|_{\mathbb{P}(\ker C)} \equiv 0$, then $Z = \mathbb{P}(\ker C)$ has dimension $k \ge 2$; otherwise, by Krull's principal ideal theorem, every irreducible component of $Z$ has dimension $k - 1 \ge 1$. In either case, there is an irreducible component $Z_0 \subseteq Z$ containing $[y^*]$ with $\dim Z_0 \ge 1$. Since $Z_0 \cap U$ is a nonempty Zariski-open subset of $Z_0$ and $\mathbb{C}_p$ is algebraically closed, $Z_0 \cap U$ is infinite. Scaling each $[y] \in Z_0 \cap U$ by $y_0^{-1}$ gives infinitely many distinct points in $Y \cap \ker(C) = \mu(Z^*_{\mathbb{C}_p}(F))$, contradicting finiteness of $Z^*_{\mathbb{C}_p}(F)$. $\square$

By Claim 1, $\dim \ker(C) = 2$ and for every $j \in \{0, \dots, n+1\}$ the hyperplane $\{y_j = 0\} \cap \ker(C)$ is a proper (1-dimensional) subspace of $\ker(C)$. Since $\mathbb{C}_p$ is infinite, we may choose a basis $(g, h)$ of $\ker(C)$ such that $g_j \neq 0$ for every $j \in \{0, \dots, n+1\}$. Define
$$r_j := -\frac{h_j}{g_j} \in \mathbb{C}_p \qquad (j = 0, \dots, n+1).$$
Every point $y \in Y \cap \ker(C)$ is a unique nonzero scalar multiple of either $g$ (case $\beta = 0$) or $(g_j(t - r_j))_{j=0}^{n+1}$ for some $t \in \mathbb{C}_p \setminus \{r_0, \dots, r_{n+1}\}$ (case $\beta \neq 0$). Let
$$R := \{r_0, \dots, r_{n+1}\} \subset \mathbb{C}_p, \qquad L := \#R.$$
Since $(g, h)$ are linearly independent, $r_0, \dots, r_{n+1}$ cannot all be equal; hence $2 \le L \le n + 2$. For each $\rho \in R$, set
$$D_\rho := \sum_{j : r_j = \rho} d_j \in \mathbb{Z}, \qquad \text{and for } S \subseteq R, \quad D(S) := \sum_{\rho \in S} D_\rho.$$
Because each proper nonempty subset $S \subsetneq R$ pulls back to a proper nonempty subset $\{j : r_j \in S\} \subsetneq \{0, \dots, n+1\}$, Lemma 1 immediately implies:
$$D(R) = 0, \qquad \text{and} \qquad D(S) \neq 0 \quad \text{for every nonempty proper subset } S \subsetneq R.$$

Put $\gamma := -\sum_{j=0}^{n+1} d_j \operatorname{ord}_p(g_j) \in \mathbb{Q}$. For any $y \in Y \cap \ker(C)$, the condition $\prod_{j=0}^{n+1} y_j^{d_j} = 1$ implies (using $\sum_{j=0}^{n+1} d_j = 0$):
- if $[y] = [g]$, then $\gamma = 0$ and
  $$\operatorname{ord}_p(y_j) - \operatorname{ord}_p(y_0) = \operatorname{ord}_p(g_j) - \operatorname{ord}_p(g_0) \qquad (0 \le j \le n+1);$$
- if $[y] = [(g_j(t - r_j))_j]$ with $t \in \mathbb{C}_p \setminus R$, then
  $$\sum_{\rho \in R} D_\rho \operatorname{ord}_p(t - \rho) = \gamma \qquad \text{and} \qquad \operatorname{ord}_p(y_j) - \operatorname{ord}_p(y_0) = \operatorname{ord}_p(g_j) - \operatorname{ord}_p(g_0) + \operatorname{ord}_p(t - r_j) - \operatorname{ord}_p(t - r_0).$$

Since $y_0 = 1$ on $Y$ and $\operatorname{ord}_p(y_j) = \langle a_j, \operatorname{ord}_p(x) \rangle$ with $a_1, \dots, a_n$ a basis of $\mathbb{R}^n$, the valuation vector $\operatorname{ord}_p(x)$ of $x \in Z^*_{\mathbb{C}_p}(F)$ is uniquely determined by the tuple $(\operatorname{ord}_p(y_j) - \operatorname{ord}_p(y_0))_{j=0}^{n+1}$.

---

### Step 3: Counting Solutions on the Ultrametric Tree

Recall that $\operatorname{ord}_p : \mathbb{C}_p^* \to \mathbb{Q}$ satisfies $\operatorname{ord}_p(u + v) \ge \min(\operatorname{ord}_p(u), \operatorname{ord}_p(v))$, with equality whenever $\operatorname{ord}_p(u) \neq \operatorname{ord}_p(v)$.

Construct the finite rooted metric tree $T$ with leaf set $R$ as follows:
- For each subset $B \subseteq R$ of the form $B = \{\rho' \in R : \operatorname{ord}_p(\rho' - \rho) \ge \tau\}$ (for some $\rho \in R$ and $\tau \in \mathbb{R}$) with $\#B \ge 2$, include an internal vertex $v_B$ of height
  $$h(v_B) := \min_{\rho, \rho' \in B} \operatorname{ord}_p(\rho - \rho') \in \mathbb{Q}.$$
  *(By the ultrametric inequality, two such sets $B, B'$ are either disjoint or nested; hence ordering by reverse inclusion forms a finite rooted tree with root $v_{\mathrm{root}} := v_R$, where every internal vertex has at least $2$ children, and $h(u) < h(w)$ whenever $w$ is a child of $u$.)*
- Include each singleton $\rho \in R$ as a leaf of height $h(\rho) := +\infty$, attached as a child of the smallest internal ball $v_B$ containing $\rho$.
- Identify each edge $e = (u, w)$ ($u$ the parent of $w$) with the closed interval $[h(u), h(w)]$ (or $[h(u), +\infty]$ if $w \in R$), parameterized by height $h$. Let $T^\circ := T \setminus R$ denote the tree with its leaves removed.

Notice that every internal vertex $v \in V(T) \setminus R$ has tree degree $\deg_T(v) \ge 2$ (at least $2$ children for $v_{\mathrm{root}}$; a parent plus at least $2$ children for every non-root internal vertex).

For any point $q \in T^\circ$ and any leaf $\rho \in R$, let $h(q, \rho) := h(\operatorname{LCA}_T(q, \rho)) \in [h(v_{\mathrm{root}}), +\infty)$, where $\operatorname{LCA}_T(q, \rho)$ is the lowest common ancestor (point of maximum height common to the paths $[v_{\mathrm{root}}, q]$ and $[v_{\mathrm{root}}, \rho]$, equivalently the point of minimum height on the unique path between $q$ and $\rho$). Define $\Phi : T^\circ \to \mathbb{R}$ by
$$\Phi(q) := \sum_{\rho \in R} D_\rho \, h(q, \rho).$$

**Properties of $\Phi$:**
1. At the root, $h(v_{\mathrm{root}}, \rho) = h(v_{\mathrm{root}})$ for all $\rho \in R$, so $\Phi(v_{\mathrm{root}}) = h(v_{\mathrm{root}}) D(R) = 0$.
2. On any directed edge $e = (u, w)$ from parent $u$ to child $w$, let $S_e \subsetneq R$ be the nonempty set of leaves in the subtree rooted at $w$. As $q$ moves along $e$ at height $h \in [h(u), h(w)]$ (with $h < +\infty$), we have $h(q, \rho) = h$ for $\rho \in S_e$ and $h(q, \rho) = h(u, \rho)$ for $\rho \notin S_e$. Hence
   $$\Phi(q) = \Phi(u) + D(S_e)\,(h - h(u)).$$
   In particular, $\Phi$ is continuous on $T^\circ$ and **strictly monotone** on every edge $e$, because $D(S_e) \neq 0$ by Lemma 1.
3. On each leaf edge $e = (u, \rho)$ ($\rho \in R$), $S_e = \{\rho\}$ and $D(\{\rho\}) = D_\rho \neq 0$, so as $h \to +\infty$, $\Phi(q) \to +\infty$ if $D_\rho > 0$ and $\Phi(q) \to -\infty$ if $D_\rho < 0$.

Define the solution set
$$W := \{q \in T^\circ : \Phi(q) = \gamma\}.$$
Because $\Phi$ is strictly monotone on every edge and tends to $\pm\infty$ along every leaf edge, $W$ is finite (it contains at most one point on each edge of $T$).

**Lemma 3 (Reduction of valuations to $W$).** Every $x \in Z^*_{\mathbb{C}_p}(F)$ determines a point $q \in W$ such that the vector $\bigl(\operatorname{ord}_p(y_j) - \operatorname{ord}_p(y_0)\bigr)_{j=0}^{n+1}$ (where $y = \mu(x)$) equals
$$\bigl(\operatorname{ord}_p(g_j) - \operatorname{ord}_p(g_0) + h(q, r_j) - h(q, r_0)\bigr)_{j=0}^{n+1}.$$
Consequently, $\#\operatorname{ord}_p(Z^*_{\mathbb{C}_p}(F)) \le \#W$.

*Proof.* If $[y] = [g]$, then $\gamma = 0 = \Phi(v_{\mathrm{root}})$, so $q := v_{\mathrm{root}} \in W$ satisfies $h(v_{\mathrm{root}}, r_j) - h(v_{\mathrm{root}}, r_0) = 0$ and the formula holds.

Otherwise $[y] = [(g_j(t - r_j))_j]$ for some $t \in \mathbb{C}_p \setminus R$ with $\sum_{\rho \in R} D_\rho \operatorname{ord}_p(t - \rho) = \gamma$. Let
$$h_t := \max_{\rho \in R} \operatorname{ord}_p(t - \rho) \in \mathbb{Q}, \qquad B_t := \{\rho \in R : \operatorname{ord}_p(t - \rho) = h_t\} \neq \emptyset.$$
- If $B_t = R$: then $\operatorname{ord}_p(t - \rho) = h_t$ for all $\rho \in R$, so $\gamma = h_t D(R) = 0 = \Phi(v_{\mathrm{root}})$. Set $q := v_{\mathrm{root}} \in W$; then $\operatorname{ord}_p(t - r_j) - \operatorname{ord}_p(t - r_0) = 0 = h(v_{\mathrm{root}}, r_j) - h(v_{\mathrm{root}}, r_0)$ for all $j$.
- If $B_t \subsetneq R$ and $\#B_t \ge 2$: for any $\rho, \rho' \in B_t$, $\operatorname{ord}_p(\rho - \rho') \ge \min(\operatorname{ord}_p(t - \rho), \operatorname{ord}_p(t - \rho')) = h_t$. For any $\rho \in B_t$ and $\rho'' \in R \setminus B_t$, $\operatorname{ord}_p(t - \rho'') < h_t = \operatorname{ord}_p(t - \rho)$, so $\operatorname{ord}_p(\rho - \rho'') = \operatorname{ord}_p(t - \rho'') < h_t$. Hence $B_t$ is a closed ball in $R$, corresponding to a non-root internal vertex $w := v_{B_t}$ with $h(w) \ge h_t$ and parent height $h(\operatorname{parent}(w)) = \max_{\rho'' \notin B_t} \operatorname{ord}_p(\rho - \rho'') = \max_{\rho'' \notin B_t} \operatorname{ord}_p(t - \rho'') < h_t$ (for any fixed $\rho \in B_t$). Let $q$ be the unique point on the half-open edge $(\operatorname{parent}(w), w]$ at height $h_t$. Then for $\rho \in B_t$, $h(q, \rho) = h_t = \operatorname{ord}_p(t - \rho)$; for $\rho'' \notin B_t$, $h(q, \rho'') = h(\operatorname{LCA}_T(w, \rho'')) = \operatorname{ord}_p(\rho - \rho'') = \operatorname{ord}_p(t - \rho'')$. Thus $\Phi(q) = \gamma$, so $q \in W$, and the formula holds.
- If $B_t = \{\rho_*\}$: since $\#R \ge 2$, the leaf $\rho_*$ has a parent $u$ with $h(u) = \max_{\rho'' \neq \rho_*} \operatorname{ord}_p(\rho_* - \rho'') = \max_{\rho'' \neq \rho_*} \operatorname{ord}_p(t - \rho'') < h_t < +\infty$. Let $q$ be the unique point on the open leaf edge $(u, \rho_*)$ at height $h_t$. Again $h(q, \rho) = \operatorname{ord}_p(t - \rho)$ for all $\rho \in R$, so $\Phi(q) = \gamma$, $q \in W$, and the formula holds. $\square$

**Lemma 4 (Tree crossing bound).** $\#W \le L - 1 \le n + 1$.

*Proof.* Let $\mathcal{C}$ be the set of connected components of $T \setminus W$.

First, we claim $\#\mathcal{C} \ge \#W + 1$. Since $W$ is a finite subset of $T^\circ$ and every point $q \in W$ has degree $\deg_T(q) \ge 2$ in $T$ (degree $2$ if $q$ lies in the interior of an edge; degree $\deg_T(q) \ge 2$ if $q$ is an internal vertex), deleting the points of $W$ one by one from the connected tree $T$ splits the component containing $q$ into $\deg_T(q)$ components at each step (since a small open star around $q$ is disjoint from $W \setminus \{q\}$). Hence
$$\#\mathcal{C} = 1 + \sum_{q \in W} (\deg_T(q) - 1) \ge 1 + \#W.$$

Second, we claim every connected component $C \in \mathcal{C}$ contains at least one leaf in $R$. Suppose for contradiction that some $C \in \mathcal{C}$ satisfies $C \cap R = \emptyset$. By continuity of $\Phi$ on $T^\circ$ and connectedness of $C$, $\Phi - \gamma$ has constant strict sign on $C$; replacing $D$ by $-D$ and $\gamma$ by $-\gamma$ if necessary, assume $\Phi(q) > \gamma$ for all $q \in C$.

Since $C \cap R = \emptyset$ and $T$ is a finite tree with finitely many points in $W$, the boundary $\partial C := \overline{C} \setminus C$ is a finite nonempty subset $\{q_1, \dots, q_m\} \subseteq W$ (nonempty because $C \subsetneq T$, as $R \neq \emptyset$). For each $i \in \{1, \dots, m\}$, because $T$ is a tree and $C$ is connected, there is a unique open edge segment $e'_i$ of $T$ incident to $q_i$ that lies in $C$ near $q_i$. Let $T_i$ be the connected component of $T \setminus e'_i$ containing $q_i$, and let $S_i := T_i \cap R$ be its set of leaves.

- **Partition property:** Because $C$ contains no leaves of $T$, every leaf $\rho \in R$ lies outside $C$; the unique path in $T$ from a point of $C$ to $\rho$ exits $C$ at a unique boundary point $q_i \in \partial C$ via $e'_i$, so $\rho \in S_i$. Moreover, the sets $T_i$ are pairwise disjoint: since $e'_j \subseteq C$, the connected component $T_j$ of $T \setminus e'_j$ containing $q_j$ is disjoint from $C$ (and hence from $e'_i$); if $z \in T_i \cap T_j$ for $i \neq j$, the path in $T_i$ from $q_i$ to $z$ concatenated with the path in $T_j$ from $z$ to $q_j$ would avoid $C$, whereas the path in $\overline{C}$ from $q_i$ to $q_j$ has interior in $C$, contradicting acyclicity of $T$. Hence $R = S_1 \sqcup \dots \sqcup S_m$.
- **Sign property:** Pick any point $q \in e'_i \cap C$ lying on the same edge of $T$ as $q_i$. Then $\Phi(q) > \gamma = \Phi(q_i)$.
  - If $h(q_i) < h(q)$ (i.e., $e'_i$ descends from $q_i$ toward $C$), then the leaf set below $e'_i$ is $R \setminus S_i$, and $\Phi(q) - \Phi(q_i) = D(R \setminus S_i)(h(q) - h(q_i)) > 0$, so $D(R \setminus S_i) > 0$, hence $D(S_i) = -D(R \setminus S_i) < 0$.
  - If $h(q) < h(q_i)$ (i.e., $e'_i$ ascends from $C$ toward $q_i$), then the leaf set below $e'_i$ is $S_i$, and $\Phi(q_i) - \Phi(q) = D(S_i)(h(q_i) - h(q)) < 0$, so $D(S_i) < 0$.

Thus $D(S_i) < 0$ for every $i = 1, \dots, m$, whence
$$0 = D(R) = \sum_{i=1}^m D(S_i) < 0,$$
a contradiction.

Therefore every component $C \in \mathcal{C}$ contains at least one leaf of $R$, so $\#\mathcal{C} \le \#R = L$. Combining with $\#W + 1 \le \#\mathcal{C}$ gives $\#W \le L - 1 \le n + 1$. $\square$

Combining Lemmas 3 and 4 gives $\#\operatorname{ord}_p(Z^*_{\mathbb{C}_p}(F)) \le \#W \le n + 1$. Since $F$ was arbitrary with $\operatorname{supp}(f_i) \subseteq A_i$ and finite $Z^*_{\mathbb{C}_p}(F)$, we conclude $\overline{\mathcal{V}}_p(A_1, \dots, A_n) \le n + 1$. $\blacksquare$

---

### Remark on the Sharpness Example in KPR (`thm:upper`, Assertion (2))

The specific support family $A_1 = \{\mathbf{0}, 2e_1, e_1+e_2\}, \dots, A_n = \{\mathbf{0}, 2e_1, e_n\}$ cited in `thm:upper` Assertion (2) exhibits $\mathcal{V}_p = n + 1$, although for $n \ge 2$ it does not satisfy the acyclic $n$-pairs linear-independence hypothesis (for instance, at $n = 2$, $2e_1 - \mathbf{0} = 2((e_1+e_2) - e_2)$ gives $d = (-1, 1, -2, 2)$ with $d_0 + d_1 = 0$). However, the family $A = \{\mathbf{0}, e_1, \dots, e_n, \sum_{k=1}^n (-1)^{k-1} 3^k e_k\}$ satisfies the **acyclic** $n$-pairs hypothesis for every $n \ge 1$ (since the primitive relation $d$ has entries $(-1)^k 3^k$ for $1 \le k \le n$, $+1$ for $k = n+1$, and $d_0 = -\sum_{k=1}^{n+1} d_k$, so every nonempty subset of $\{1, \dots, n+1\}$ has nonzero sum by super-increasing powers of $3$), and its abstract caterpillar tree with geometrically spaced heights achieves $\#W = n + 1$ for every $n \ge 1$ (verified for $n = 1, \dots, 5$ in `verify.py`).

