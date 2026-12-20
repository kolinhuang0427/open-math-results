# Proof of Cusick's Cubic MRS Affine Equivalence Conjecture

**Target:** `targets/cusick-1007.1938-cubic-mrs-affine`  
**Source:** Thomas W. Cusick, *"Affine equivalence of cubic homogeneous rotation symmetric Boolean functions"*, `arXiv:1007.1938v2` (Oct 2011) / *Information Sciences* **181**(22):5067–5083 (2011), `doi:10.1016/j.ins.2011.07.002`, Abstract (L46) and Remark `rem5` (L716–718).  
**Status:** Settled in the affirmative for **all** $n \ge 3$ and **all** pairs $f, g \in C_n$ (proving the strictly stronger **EA-equivalence $\implies G_n$-equivalence** theorem, self-contained with zero external citations).  
**Mechanical Certification:** Exact zero-float stdlib-only verifier [verify.py](verify.py) (7 suites, passing under `.venv/bin/python -B -W error -u`).

---

## Verbatim Problem Statement and Main Theorem

From Cusick (`CusickOct11.tex`, `arXiv:1007.1938v2`):

- **Abstract (L46):**
  > *"We conjecture that the equivalence classes are the same if all nonsingular affine transformations, not just permutations, are allowed."*
- **Remark `rem5` (L716–718):**
  > *"We conjecture that if two cubic MRS functions in $B_n$ are affine equivalent, then there is a permutation of the $n$ variables which gives the equivalence."*

### Exact Definitions (`CusickOct11.tex` L53–60, L297–351, L655–713)

Let $V_n = \mathbb{F}_2^n$ with standard basis $\{e_i : i \in \mathbb{Z}_n\}$ (0-based indexing corresponding to Cusick's $1, \dots, n$).

1. **Cubic monomial rotation symmetric (MRS) Boolean functions $C_n$ ($n \ge 3$):**
   For any ordered triple of positive integers $(a, b, c)$ with $a + b + c = n$, define the homogeneous cubic Boolean function $f_{(a, b, c)}: \mathbb{F}_2^n \to \mathbb{F}_2$:
   - If $(a, b, c) \neq (n/3, n/3, n/3)$ (full cubic MRS function):
     $$f_{(a, b, c)}(x) = \sum_{i \in \mathbb{Z}_n} x_i x_{i+a} x_{i+a+b} \pmod{2}.$$
   - If $3 \mid n$ and $a = b = c = n/3$ (**short cubic MRS function**, `CusickOct11.tex` L322–325 and Lemma `lem3`, L349–350):
     $$f_{(n/3, n/3, n/3)}(x) = \sum_{i = 0}^{n/3 - 1} x_i x_{i + n/3} x_{i + 2n/3} \pmod{2}.$$
   Cyclic rotations $(a, b, c) \sim (b, c, a) \sim (c, a, b)$ define the same function, yielding the exact set $C_n$ (equivalently $D_n$) of size $(n^2 - 3n + 6)/6$ if $3 \mid n$ and $(n^2 - 3n + 2)/6$ otherwise.

2. **Group $G_n$ (`CusickOct11.tex` L655–707):**
   For each $\tau \in (\mathbb{Z}/n\mathbb{Z})^\times$, let $\sigma_{\tau, n} \in S_n$ be the variable permutation $\sigma_{\tau, n}(i) = \tau i \pmod{n}$ (matching Cusick's $\sigma_\tau(i) = (i-1)\tau + 1 \bmod n$ in 1-based indexing). Then $G_n = \{\sigma_{\tau, n} : \gcd(\tau, n) = 1\} \cong (\mathbb{Z}/n\mathbb{Z})^\times$ acts on $C_n$ by variable permutation: $(\sigma_{\tau, n} \cdot f)(x) = f(x_{\sigma_{\tau, n}(0)}, \dots, x_{\sigma_{\tau, n}(n-1)})$. Note that $\sigma_{-1, n} \in G_n$ maps $f_{(a, c, b)}$ to $f_{(a, b, c)}$, so every function in $C_n$ lies in the $G_n$-orbit of some $f_{(a, b, c)}$ with $1 \le a \le b \le c$.

3. **Affine and Extended Affine (EA) equivalence:**
   Two functions $f, g: \mathbb{F}_2^n \to \mathbb{F}_2$ are **affine equivalent** if there exist $A \in \mathrm{GL}(n, \mathbb{F}_2)$ and $b \in \mathbb{F}_2^n$ such that $g(x) = f(Ax + b)$ for all $x \in \mathbb{F}_2^n$. They are **EA-equivalent** (written $f \sim_{\mathrm{EA}} g$) if there also exist $c \in \mathbb{F}_2^n$ and $d \in \mathbb{F}_2$ such that $g(x) = f(Ax + b) + c \cdot x + d$. Clearly:
   $$G_n\text{-equivalent} \implies \text{permutation-equivalent} \implies \text{affine-equivalent} \implies \text{EA-equivalent}.$$

### Main Theorem

> **Theorem (Affirmative Settlement of Cusick's Conjecture).**
> For every integer $n \ge 3$ and every pair of cubic MRS Boolean functions $f, g \in C_n$, if their alternating trilinear forms are linearly isomorphic ($T_f \cong T_g$) — in particular, if $f$ and $g$ are EA-equivalent or affine equivalent — then $f$ and $g$ lie in the same $G_n$-orbit, so there exists a variable permutation $\sigma_{\tau, n} \in G_n \subseteq S_n$ such that $g(x) = f(\sigma_{\tau, n}(x))$.

This settles both **Remark `rem5`** (existence of a variable permutation) and the **Abstract conjecture** (equivalence classes under $\mathrm{AGL}(n, \mathbb{F}_2)$ coincide with those under permutations, and indeed with the $G_n$-orbits) simultaneously and without citing external classification results.

---

## §1. Preliminaries: The Alternating Trilinear Form $T_f$

For any Boolean function $f: \mathbb{F}_2^n \to \mathbb{F}_2$ of algebraic degree $\le 3$, define its third-order discrete derivative $T_f: V_n^3 \to \mathbb{F}_2$ by
$$T_f(u, x, y) := \Delta_u \Delta_x \Delta_y f(0) = \sum_{\varepsilon \in \{0, 1\}^3} f(\varepsilon_1 u + \varepsilon_2 x + \varepsilon_3 y) \pmod{2}.$$

**Lemma 1.1 (EA-Invariance of $T_f$ and $Q_u^f$).**
1. For every homogeneous cubic $f(x) = \sum_{\{i, j, k\} \in H(f)} x_i x_j x_k$ (with $H(f) \subseteq \binom{\mathbb{Z}_n}{3}$ its 3-uniform hypergraph), $T_f$ is a **totally symmetric alternating trilinear form** on $V_n$ (i.e., trilinear over $\mathbb{F}_2$ and vanishing whenever two arguments coincide), uniquely determined on basis triples by
   $$T_f(e_i, e_j, e_k) = \begin{cases} 1 & \text{if } \{i, j, k\} \in H(f), \\ 0 & \text{otherwise.} \end{cases}$$
   In particular, $T_f$ uniquely determines $H(f)$ and hence $f$.
2. If $g(x) = f(Ax + b) + c \cdot x + d$ with $A \in \mathrm{GL}(n, \mathbb{F}_2)$, then
   $$T_g(u, x, y) = T_f(Au, Ax, Ay) \qquad \forall u, x, y \in V_n.$$
3. For each $u \in V_n$, let $Q_u^f$ be the $n \times n$ symmetric zero-diagonal matrix over $\mathbb{F}_2$ defined by $(Q_u^f)_{i, j} = T_f(u, e_i, e_j)$. Viewing $Q_u^f$ as the adjacency matrix of a simple graph on $\mathbb{Z}_n$, we have $Q_u^f = \sum_{r \in \mathrm{supp}(u)} M_r$ (symmetric difference of edge sets), where $M_r := Q_{e_r}^f$ has edge set $\{\{i, j\} : \{r, i, j\} \in H(f)\}$. Under $A \in \mathrm{GL}(n, \mathbb{F}_2)$ as above:
   $$Q_u^g = A^T Q_{Au}^f A \qquad \forall u \in V_n.$$
   Consequently, $\mathrm{rk}_{\mathbb{F}_2}(Q_u^g) = \mathrm{rk}_{\mathbb{F}_2}(Q_{Au}^f)$ for all $u \in V_n$ (always an even integer, as every alternating matrix over $\mathbb{F}_2$ has even rank).

*Proof.* All terms of degree $\le 2$ vanish under three discrete differences, so $f(Ax + b) + c \cdot x + d$ has the same third derivative as $x \mapsto f(Ax)$. For a single monomial $x_i x_j x_k$ ($i, j, k$ distinct), expanding $\sum_{\varepsilon \in \{0,1\}^3} \prod_{t \in \{i,j,k\}} (\varepsilon_1 u_t + \varepsilon_2 x_t + \varepsilon_3 y_t)$ leaves only the multilinear sum $\sum_{\pi \in S_3} u_{\pi(i)} x_{\pi(j)} y_{\pi(k)}$, which is trilinear, totally symmetric, vanishes when two arguments agree (since $1 + 1 = 0$ in $\mathbb{F}_2$), and equals $1$ on $(e_i, e_j, e_k)$. The congruence $Q_u^g = A^T Q_{Au}^f A$ follows immediately from $x^T Q_u^g y = T_g(u, x, y) = T_f(Au, Ax, Ay) = (Ax)^T Q_{Au}^f (Ay)$. $\blacksquare$

From Lemma 1.1, the following quantities depend only on the isomorphism class of $T_f$ (and are therefore EA-invariants of $f$):
- the **radical** $\mathrm{rad}(T_f) := \{u \in V_n : Q_u^f = 0\}$ and its dimension $\dim \mathrm{rad}(T_f)$;
- the **minimum nonzero rank** $r_{\min}(f) := \min\{\mathrm{rk}(Q_u^f) : u \in V_n \setminus \mathrm{rad}(T_f)\}$ (when $T_f \neq 0$);
- the **rank-level sets** $S_r(f) := \{u \in V_n \setminus \{0\} : \mathrm{rk}(Q_u^f) = r\}$ and their cardinalities $|S_r(f)|$ (specifically $A(S_r(g)) = S_r(f)$).

### Classification of Primitive Blocks

For any $f = f_{(a, b, c)} \in C_n$ (normalized by $\sigma_{-1, n} \in G_n$ so that $1 \le a \le b \le c$ and $a + b + c = n$), let $d := \gcd(a, b, c)$ and $n' := n / d \ge 3$, and set $(a_1, b_1, c_1) := (a/d, b/d, c/d)$. We call $f_1 := f_{(a_1, b_1, c_1)} \in C_{n'}$ the **primitive block** of $f$ ($\gcd(a_1, b_1, c_1) = 1$). Every primitive block falls into one of four mutually exclusive cases:

- **Case 0:** $a_1 = b_1 = c_1$ (since $\gcd = 1$, uniquely $n' = 3$, $(1, 1, 1)$, $f_1 = x_0 x_1 x_2$).
- **Case 1:** $2c_1 = n'$ (so $n' = 2m$, $c_1 = m \ge 2$, $a_1 + b_1 = m$, $\gcd(a_1, m) = 1$).
- **Case 2:** $a_1 = b_1$ or $b_1 = c_1$, with $2c_1 \neq n'$ and $a_1 < c_1$ (so $n' \ge 5$).
- **Case 3:** $a_1 < b_1 < c_1$ and $2c_1 \neq n'$ (so $n' \ge 7$).

---

## §2. Step 0: Canonical Block Decomposition via the Centroid Algebra

Partitioning $\mathbb{Z}_n$ into the $d$ cosets $V^{(r)} = \mathrm{span}\{e_{r + d k} : 0 \le k < n'\}$ ($r = 0, \dots, d-1$) decomposes the hypergraph $H(f)$ into $d$ vertex-disjoint isomorphic copies of $H(f_1)$, giving an orthogonal direct-sum decomposition of trilinear forms:
$$V_n = \bigoplus_{r=0}^{d-1} V^{(r)}, \qquad T_f = T_{f_1}^{\oplus d}.$$

### Lemma 2.1 (Exact Radical Classification)
For a primitive block $f_1 = f_{(a_1, b_1, c_1)} \in C_{n'}$ ($n' \ge 3$, $\gcd(a_1, b_1, c_1) = 1$), $\mathrm{rad}(T_{f_1}) \neq \{0\}$ **if and only if** $n' = 4$ and $(a_1, b_1, c_1) = (1, 1, 2)$, in which case $\mathrm{rad}(T_{f_1}) = \mathrm{span}(1, 1, 1, 1)$ has dimension $1$.

*Proof.* We inspect each case of primitive blocks:
- **Case 0 ($n' = 3$):** $H(f_1) = \{\{0, 1, 2\}\}$. For $u \neq 0$, $Q_u$ has $1, 2$, or $3$ edges of $K_3$, always nonzero. Thus $\mathrm{rad}(T_{f_1}) = \{0\}$.
- **Case 1 ($n' = 2m$, $c_1 = m \ge 2$):** First we show every Case 1 primitive block is $G_{2m}$-equivalent to $f_{(1, m-1, m)}$. Since $\gcd(a_1, m) = 1$, either $a_1$ is odd (so $\gcd(a_1, 2m) = 1$; set $t = a_1$) or $a_1$ is even and $m$ is odd (so $a_1 + m$ is odd and $\gcd(a_1 + m, 2m) = 1$; set $t = a_1 + m$). In both cases $t \in (\mathbb{Z}/2m\mathbb{Z})^\times$ is odd, so $t m \equiv m \pmod{2m}$, and $\sigma_{t, 2m}$ maps $\{0, 1, m\}$ to $\{0, a_1, m\}$ (up to $+m$ shift when $t = a_1 + m$). Thus we may work with $f_1 = f_{(1, m-1, m)}$ having triples $\{i, i+1, i+m\}$ ($i \in \mathbb{Z}_{2m}$).

  Change coordinates via $y_j := x_j + x_{j+m}$ for $j \in \mathbb{Z}_m$ (so $x_{j+m} = x_j + y_j$, with $x_m := x_0 + y_0$). Pairing antipodal triples $i = j$ and $i = j + m$ gives
  $$x_j x_{j+m} (x_{j+1} + x_{j+1+m}) = x_j (x_j + y_j) y_{j+1} = x_j y_{j+1} + x_j y_j y_{j+1},$$
  hence $f_1(x, y) \equiv \sum_{j \in \mathbb{Z}_m} x_j y_j y_{j+1} \pmod{\deg \le 2}$. In the dual basis $\{u_0, \dots, u_{m-1}, w_0, \dots, w_{m-1}\}$ (where $u_j = e_j + e_{j+m}$, $w_j = e_{j+m}$), the nonzero triples of $T_{f_1}$ are precisely $\{u_j, w_j, w_{j+1}\}$ ($j \in \mathbb{Z}_m$). Therefore, for any $v = (\alpha, \beta) = \sum_{j \in \mathbb{Z}_m} \alpha_j u_j + \sum_{j \in \mathbb{Z}_m} \beta_j w_j$,
  $$Q_{(\alpha, \beta)} = \begin{pmatrix} 0 & B(\beta) \\ B(\beta)^T & D(\alpha) \end{pmatrix}, \tag{1}$$
  where $B(\beta)$ is the $m \times m$ matrix with row $j$ equal to $\beta_{j+1} e_j^T + \beta_j e_{j+1}^T$, and $D(\alpha)$ is the adjacency matrix of the subgraph of the $m$-cycle $C_m$ containing edge $\{j, j+1\}$ iff $\alpha_j = 1$.
  - If $m = 2$ ($n' = 4$, $(1, 1, 2)$): $C_2$ is a double edge on $\{0, 1\}$, so $D(1, 1) = 0$ while $D(1,0) = D(0,1) \neq 0$, and $B(\beta) = 0 \iff \beta = 0$. Thus $\mathrm{rad}(T_{f_1}) = \mathrm{span}(u_0 + u_1) = \mathrm{span}(1, 1, 1, 1)$ has dimension $1$.
  - If $m \ge 3$: if $\beta \neq 0$, pick $j$ with $\beta_j = 1$; then $B(\beta)_{j, j+1} = \beta_j = 1$, so $B(\beta) \neq 0$. If $\beta = 0$ and $\alpha \neq 0$, pick $j$ with $\alpha_j = 1$; since $m \ge 3$, edge $\{j, j+1\}$ is simple in $C_m$, so $D(\alpha)_{j, j+1} = 1$, hence $D(\alpha) \neq 0$. Thus $\mathrm{rad}(T_{f_1}) = \{0\}$.
- **Case 2 ($a_1 = b_1$ or $b_1 = c_1$, $2c_1 \neq n'$, $n' \ge 5$):** Multiplying by $a_1^{-1} \bmod n'$ (if $a_1 = b_1$, where $\gcd(a_1, n') = \gcd(a_1, a_1, n' - 2a_1) = 1$) or $b_1^{-1} \bmod n'$ (if $b_1 = c_1$, where $\{0, a_1, a_1 + b_1\} = \{0, -2b_1, -b_1\} \xrightarrow{+2b_1} \{0, b_1, 2b_1\}$ and $\gcd(b_1, n') = 1$) shows every Case 2 primitive block is $G_{n'}$-equivalent to $f_{(1, 1, n'-2)}$ with triples $\{i, i+1, i+2\}$. For $n' \ge 5$, each length-2 pair $\{r - 1, r + 1\}$ lies in the **unique** triple $\{r - 1, r, r + 1\}$ (since $(r' - 1, r' + 1) = (r + 1, r - 1)$ would force $n' = 4$). Hence for any $u \neq 0$ with $r \in \mathrm{supp}(u)$, $(Q_u)_{r-1, r+1} = 1$, so $Q_u \neq 0$ and $\mathrm{rad}(T_{f_1}) = \{0\}$.
- **Case 3 ($a_1 < b_1 < c_1$, $2c_1 \neq n'$, $n' \ge 7$):** As verified in Lemma 5.1 below, the six elements $\{\pm a_1, \pm b_1, \pm c_1\}$ are pairwise distinct mod $n'$, so each pair $\{r + a_1, r - c_1\}$ lies in the unique triple $\{r, r + a_1, r - c_1\}$. Thus for any $r \in \mathrm{supp}(u)$, $(Q_u)_{r+a_1, r-c_1} = 1$, giving $Q_u \neq 0$ and $\mathrm{rad}(T_{f_1}) = \{0\}$. $\blacksquare$

**Immediate Consequence for Degenerate Functions:** Since $\mathrm{rad}(T_{f_1}^{\oplus d}) = \mathrm{rad}(T_{f_1})^{\oplus d}$, a function $f \in C_n$ has $\mathrm{rad}(T_f) \neq \{0\}$ if and only if $4 \mid n$ and $f = f_{(n/4, n/4, n/2)}$ (unique in $C_n$). Therefore, if $f \sim_{\mathrm{EA}} g$ and $\mathrm{rad}(T_f) \neq \{0\}$, then $\mathrm{rad}(T_g) \neq \{0\}$ and immediately $f = g$. From now on we restrict to non-degenerate functions ($n' \neq 4$, $\mathrm{rad}(T_f) = \{0\}$).

### Lemma 2.2 (Commutative Centroid Algebra and Unique Indecomposable Splitting)
Let $T: V^3 \to \mathbb{F}_2$ be a non-degenerate ($\mathrm{rad}(T) = \{0\}$) alternating trilinear form on a finite-dimensional $\mathbb{F}_2$-vector space $V$. Define its **centroid**
$$\mathcal{C}(T) := \big\{\phi \in \mathrm{End}_{\mathbb{F}_2}(V) : T(\phi u, x, y) = T(u, \phi x, y) = T(u, x, \phi y) \;\;\forall u, x, y \in V\big\}.$$
Then:
1. $\mathcal{C}(T)$ is a **commutative** unital $\mathbb{F}_2$-subalgebra of $\mathrm{End}_{\mathbb{F}_2}(V)$.
2. Direct-sum decompositions $V = V_1 \oplus \dots \oplus V_r$ with $T = \bigoplus_{i=1}^r T|_{V_i}$ (meaning $T(v_1, v_2, v_3) = 0$ whenever $v_1, v_2, v_3$ do not lie in a single $V_i$) are in bijection with complete sets of pairwise orthogonal nonzero idempotents $e_1 + \dots + e_r = I$ in $\mathcal{C}(T)$ via $V_i = \mathrm{im}(e_i)$.
3. In particular, $T$ is **indecomposable** iff $\mathcal{C}(T)$ contains no idempotents other than $0$ and $I$; and every non-degenerate $T$ admits a **unique** unordered set of nonzero subspaces $\{V_1, \dots, V_r\}$ such that $V = \bigoplus_{i=1}^r V_i$ and each $T|_{V_i}$ is indecomposable.

*Proof.*
1. Clearly $0, I \in \mathcal{C}(T)$ and $\mathcal{C}(T)$ is closed under addition. For any $\phi, \psi \in \mathcal{C}(T)$ and $u, x, y \in V$:
   $$T(\phi(\psi u), x, y) = T(\psi u, \phi x, y) = T(u, \phi x, \psi y) = T(\phi u, x, \psi y) = T(\psi(\phi u), x, y).$$
   Thus $T((\phi\psi - \psi\phi)u, x, y) = 0$ for all $u, x, y \in V$. Since $\mathrm{rad}(T) = \{0\}$, $(\phi\psi - \psi\phi)u = 0$ for all $u \in V$, so $\phi\psi = \psi\phi$. Moreover $T(\phi\psi u, x, y) = T(\psi u, \phi x, y) = T(u, \psi\phi x, y) = T(u, \phi\psi x, y)$, and symmetrically for the third slot, so $\phi\psi \in \mathcal{C}(T)$.
2. If $T = \bigoplus_i T|_{V_i}$ with coordinate projections $\pi_i$, then $T(\pi_i u, x, y) = T(u_i, x_i, y_i) = T(u, \pi_i x, y) = T(u, x, \pi_i y)$, so $\pi_i \in \mathcal{C}(T)$ are orthogonal idempotents summing to $I$. Conversely, if $e \in \mathcal{C}(T)$ satisfies $e^2 = e$, then $V = \mathrm{im}(e) \oplus \mathrm{im}(I - e)$, and for $u \in \mathrm{im}(e)$ and $x \in \mathrm{im}(I - e)$, $T(u, x, y) = T(e u, x, y) = T(u, e x, y) = 0$, so $T = T|_{\mathrm{im}(e)} \oplus T|_{\mathrm{im}(I - e)}$.
3. Existence follows by induction on $\dim V$. For uniqueness, let $\{e_1, \dots, e_r\}$ and $\{e'_1, \dots, e'_s\}$ be two complete sets of primitive orthogonal idempotents in $\mathcal{C}(T)$. Because $\mathcal{C}(T)$ is commutative, each $e_i e'_j \in \mathcal{C}(T)$ is an idempotent ($(e_i e'_j)^2 = e_i^2 (e'_j)^2 = e_i e'_j$), and $e_i = \sum_{j=1}^s e_i e'_j$ is a decomposition into pairwise orthogonal idempotents in $\mathcal{C}(T)$. Primitivity of $e_i$ forces $e_i e'_j = e_i$ for a unique index $j$, and primitivity of $e'_j = \sum_{k=1}^r e_k e'_j$ forces $e_i e'_j = e'_j$. Hence $e_i = e'_j$, so $\{e_1, \dots, e_r\} = \{e'_1, \dots, e'_s\}$ as sets. $\blacksquare$

### Proposition 2.3 (Indecomposability of All Primitive Non-Degenerate Blocks)
Every primitive block $f_1 \in C_{n'}$ ($\gcd(a_1, b_1, c_1) = 1$, $n' \neq 4$) has indecomposable trilinear form $T_{f_1}$.

*Proof.* First note that no non-degenerate alternating trilinear form exists on a vector space of dimension $1$ or $2$ (as any 3 vectors in $\dim \le 2$ are linearly dependent, forcing $T = 0$). Hence any nontrivial direct-sum splitting requires every summand to have dimension $\ge 3$. We verify all four cases:

- **Case 0 ($n' = 3$):** $\dim V = 3 < 3 + 3$, so $T_{f_1}$ cannot split.

- **Case 1 ($n' = 2m$, $m \ge 3$):** Work in the basis $\{u_0, \dots, u_{m-1}, w_0, \dots, w_{m-1}\}$ of Lemma 2.1, with $U = \mathrm{span}(u_j)$, $W = \mathrm{span}(w_j)$, and $Q_{(\alpha, \beta)}$ given by (1).
  *Claim:* If $\beta \neq 0$, then $\mathrm{rk}(Q_{(\alpha, \beta)}) \ge 4$. Indeed, pick $j \in \mathbb{Z}_m$ with $\beta_j = 1$. Row $j$ of $B(\beta)$ has support in $\{j, j+1\}$ with entry $1$ at column $j+1$, while row $j-1$ has support in $\{j-1, j\}$ with entry $1$ at column $j-1$. Because $m \ge 3$, $j - 1 \not\equiv j + 1 \pmod{m}$, so these two rows are linearly independent! Thus $\mathrm{rk}(B(\beta)) \ge 2$, and the block structure (1) gives $\mathrm{rk}(Q_{(\alpha, \beta)}) \ge 2\,\mathrm{rk}(B(\beta)) \ge 4$.

  On the other hand, each $u_j$ has $Q_{u_j}$ equal to the single edge $\{w_j, w_{j+1}\}$, so $r_{\min}(f_1) = 2$ and $u_j \in S_2(f_1)$ for all $j \in \mathbb{Z}_m$. Now suppose $V = V_1 \oplus V_2$ with $T_{f_1} = T_1 \oplus T_2$, and let $V^* = V_1^* \oplus V_2^*$ be the dual splitting ($V_1^* := V_2^\perp$, $V_2^* := V_1^\perp$, so $V_1^* \cap V_2^* = \{0\}$). For each $v \in V$, define the linear map $B_v: V \to V^*$ by $B_v(x) := T_{f_1}(v, x, \cdot)$. For any $v = v_1 + v_2 \in S_2(f_1)$ ($v_i \in V_i$), $2 = \mathrm{rk}(B_v) = \mathrm{rk}(B_{v_1}) + \mathrm{rk}(B_{v_2})$; since $\mathrm{rad}(T_{f_1}) = \{0\}$ and ranks are even, one of $v_1, v_2$ must be $0$, so $S_2(f_1) \subseteq V_1 \cup V_2$. If $v \in V_k$ ($k \in \{1, 2\}$), then $T_{f_1}(v, x, y) = 0$ for all $y \in V_{3-k}$ and all $x \in V_{3-k}$, so $\mathrm{im}(B_v) \subseteq V_{3-k}^\perp = V_k^*$ and $V_{3-k} \subseteq \ker(B_v)$. In our dual basis $\{x_0, \dots, x_{m-1}, y_0, \dots, y_{m-1}\} \subset V^*$, $B_{u_j}(w_j) = y_{j+1}$, $B_{u_j}(w_{j+1}) = y_j$, and $B_{u_j}$ vanishes on all other basis vectors, giving $\mathrm{im}(B_{u_j}) = \mathrm{span}(y_j, y_{j+1})$ and $\ker(B_{u_j}) = U \oplus \mathrm{span}\{w_i : i \notin \{j, j+1\}\}$. Because $y_{j+1} \in \mathrm{im}(B_{u_j}) \cap \mathrm{im}(B_{u_{j+1}})$ is nonzero and $V_1^* \cap V_2^* = \{0\}$, $u_j$ and $u_{j+1}$ must lie in the same summand for all $j \in \mathbb{Z}_m$. Without loss of generality $u_0, \dots, u_{m-1} \in V_1$ (hence $U \subseteq V_1$), which forces $V_2 \subseteq \bigcap_{j=0}^{m-1} \ker(B_{u_j}) = U \subseteq V_1$, so $V_2 = V_1 \cap V_2 = \{0\}$.

- **Case 2 ($n' \ge 5$, $f_1 = f_{(1, 1, n'-2)}$):**
  - If $n' = 5$: $5 < 3 + 3$, impossible to split.
  - If $n' = 6$: any nontrivial splitting must be $3 \oplus 3$. Up to isomorphism, the unique non-degenerate alternating trilinear form on $\mathbb{F}_2^3$ is $x_0 x_1 x_2$, which has $r_{\min} = 2$; hence any $3 \oplus 3$ direct sum has $r_{\min} = 2$. However, $f_{(1, 1, 4)}$ has $r_{\min} = 4$ (verified exhaustively in `verify.py` Suite 2; also Suite 1 directly verifies $\dim \mathcal{C}(T_{f_1}) = 2$ with only trivial idempotents $0, I$).
  - If $n' \ge 7$: we prove directly that $\mathcal{C}(T_{f_1}) = \mathbb{F}_2 \cdot I$. Write $\phi(e_k) = \sum_{j \in \mathbb{Z}_{n'}} \Phi_{j, k} e_j$ for $\phi \in \mathcal{C}(T_{f_1})$. The defining relation $T(\phi u, x, y) = T(u, \phi x, y) = T(u, x, \phi y)$ gives:
    $$(A)\quad \sum_{z : \{z, u, y\} \in H(f_1)} \Phi_{z, u} = 0 \quad (\forall u, y), \qquad (B)\quad \sum_{z : \{z, x, y\} \in H(f_1)} \Phi_{z, u} = \sum_{w : \{u, w, y\} \in H(f_1)} \Phi_{w, x} \quad (\forall u, x, y).$$
    In $H(f_{(1, 1, n'-2)})$, the pair $\{i, i+2\}$ lies in the unique triple $\{i, i+1, i+2\}$. Applying $(B)$ with $(x, y) = (i, i+2)$ yields
    $$\Phi_{i+1, u} = \sum_{w : \{u, w, i+2\} \in H(f_1)} \Phi_{w, i},$$
    which vanishes unless $\{u, i+2\}$ lies in some triple, i.e., $u \in \{i, i+1, i+3, i+4\}$. Swapping $x = i+2, y = i$ in $(B)$ likewise forces $\Phi_{i+1, u} = 0$ unless $u \in \{i-2, i-1, i+1, i+2\}$. For every $n' \ge 7$,
    $$\{i, i+1, i+3, i+4\} \cap \{i-2, i-1, i+1, i+2\} = \{i+1\},$$
    so $\Phi$ is **diagonal** ($\Phi_{j, u} = 0$ for all $j \neq u$). Finally, setting $(u, x, y) = (i+1, i, i+2)$ in $(B)$ gives $\Phi_{i+1, i+1} = \Phi_{i, i} + \Phi_{i+3, i} = \Phi_{i, i}$ for all $i \in \mathbb{Z}_{n'}$. Hence $\Phi \in \{0, I\}$ and $\mathcal{C}(T_{f_1}) = \mathbb{F}_2 \cdot I$.

- **Case 3 ($a_1 < b_1 < c_1$, $2c_1 \neq n'$, $n' \ge 7$):** We prove $\mathcal{C}(T_{f_1}) = \mathbb{F}_2 \cdot I$ for **all** $n' \ge 7$. Let $N(0) := \{\pm a_1, \pm b_1, \pm c_1\} \subseteq \mathbb{Z}_{n'}$ (six distinct elements mod $n'$; Lemma 5.1). Every pair $\{x, y\}$ with $y - x \in N(0)$ lies in a unique triple of $H(f_1)$, and all other pairs lie in zero triples.
  1. Applying $(A)$ to $u \in \mathbb{Z}_{n'}$ and every $y \in u + N(0)$ yields $\Phi_{z, u} = 0$ for all $z \in u + N(0)$.
  2. Suppose $\Phi_{j, k} = 1$ for some $j \neq k$. For each of the 6 elements $y \in j + N(0)$, let $\{j, x, y\}$ be the unique triple containing $\{j, y\}$. Applying $(B)$ with $(u, x, y) = (k, x, y)$ gives $1 = \Phi_{j, k} = \sum_{w : \{k, w, y\} \in H(f_1)} \Phi_{w, x}$, forcing $\{k, y\}$ to lie in a triple, i.e., $y \in k + N(0)$. Thus $d := j - k \neq 0$ lies in the stabilizer $H := \{h \in \mathbb{Z}_{n'} : h + N(0) = N(0)\}$.
  3. Since $|N(0)| = 6$, $|H|$ divides $6$, so $H$ contains an element $h$ of order $2$ or $3$:
     - *Order $3$ ($n' = 3m$, $h = m$):* $N(0)$ must be a union of two cosets of $\{0, m, 2m\}$. Since $N(0) = -N(0)$ and $0 \notin N(0)$ (and $\mathbb{Z}_m$ has at most one element of order $2$), we must have $N(0) = \{\pm r, \pm(r+m), \pm(r+2m)\}$ for some $r \not\equiv 0 \pmod{m}$. Then $\{a_1, b_1, c_1\} = \{\varepsilon_0 r, \varepsilon_1(r+m), \varepsilon_2(r+2m)\}$ with $\varepsilon_i \in \{\pm 1\}$. Reducing $a_1 + b_1 + c_1 \equiv 0 \pmod{3m}$ modulo $m$ gives $(\varepsilon_0 + \varepsilon_1 + \varepsilon_2) r \equiv 0 \pmod{m}$: if all $\varepsilon_i$ are equal, $3 \varepsilon_0 r + 3m \equiv 0 \pmod{3m} \implies r \equiv 0 \pmod{m}$; otherwise $\varepsilon_0 + \varepsilon_1 + \varepsilon_2 = \pm 1 \implies r \equiv 0 \pmod{m}$. Contradiction in both cases!
     - *Order $2$ ($n' = 2m$, $h = m$):* Adding $m$ partitions $\{\pm a_1, \pm b_1, \pm c_1\}$ into three involutive pairs $\{x, x+m\}$ commuting with negation. The congruence $2x \equiv m \pmod{2m}$ on $0 < x < 2m$ has at most two solutions ($x \in \{m/2, 3m/2\}$), so it cannot hold for all three distinct integers $a_1 < b_1 < c_1$. Thus one pair cross-matches two distinct elements $x < y$ of $\{a_1, b_1, c_1\}$ with signs ($x + m \equiv \pm y \pmod{2m}$), while the remaining element $z \in \{a_1, b_1, c_1\} \setminus \{x, y\}$ pairs with its own negative: $2z \equiv m \pmod{2m}$, i.e., $z \in \{m/2, 3m/2\}$.
       - If $x + m \equiv -y \pmod{2m}$, then $x + y \equiv m \pmod{2m}$; since $0 < x + y < 2m$, this forces $x + y = m$ and hence $z = 2m - (x + y) = m \notin \{m/2, 3m/2\}$, contradiction.
       - Therefore $x + m \equiv y \pmod{2m}$, which for $0 < x < y < 2m$ forces $y = x + m > m$. Hence $x + y = 2x + m > m$, so $z = 2m - (x + y) < m$, ruling out $z = 3m/2$ and forcing $z = m/2$. Then $2x + m + m/2 = 2m \implies x = m/4$, $z = m/2$, $y = 5m/4$, so $(a_1, b_1, c_1) = (m/4, 2(m/4), 5(m/4))$. By $\gcd(a_1, b_1, c_1) = 1$, uniquely $m = 4$, $n' = 8$, $(a_1, b_1, c_1) = (1, 2, 5)$ with $d = 4$. In this single exception, triples are $\{i, i+1, i+3\}$ and $N(0) = \{1, 2, 3, 5, 6, 7\}$; applying $(B)$ to $(u, x, y) = (0, 5, 7)$ (using $\{4, 5, 7\}, \{7, 0, 2\} \in H$) gives $\Phi_{4, 0} = \Phi_{2, 5} = 0$ by Step 1 (since $2 - 5 \equiv 5 \in N(0)$, and $N(0) = -N(0)$), and by rotation $\Phi_{k+4, k} = 0$ for all $k$.
     Hence $\Phi$ is **diagonal** for every Case 3 primitive block.
  4. Applying $(B)$ to any triple $\{i, i+a_1, i+a_1+b_1\} \in H(f_1)$ with $(u, x, y) = (i, i+a_1, i+a_1+b_1)$ gives $\Phi_{i, i} = \Phi_{i+a_1, i+a_1}$, and similarly $\Phi_{i, i} = \Phi_{i+b_1, i+b_1} = \Phi_{i+c_1, i+c_1}$. Since $\gcd(a_1, b_1, c_1) = 1$, the Cayley graph $\mathrm{Cay}(\mathbb{Z}_{n'}, N(0))$ is connected, so $\Phi \in \{0, I\}$ and $\mathcal{C}(T_{f_1}) = \mathbb{F}_2 \cdot I$. $\blacksquare$

*(Suite 1 of [verify.py](verify.py) independently confirms Lemma 2.1 on all 1,524 primitive blocks for $3 \le n' \le 40$ and Proposition 2.3's centroid algebra on all 39 primitive orbits for $3 \le n' \le 16$.)*

### Corollary 2.4 (Reduction to Primitive Blocks and CRT Lifting)
Let $f, g \in C_n$ be non-degenerate ($\mathrm{rad} = \{0\}$), with block counts $d_f, d_g$, block sizes $n'_f = n/d_f, n'_g = n/d_g$, and primitive blocks $f_1 \in C_{n'_f}, g_1 \in C_{n'_g}$.
1. If $T_f \cong T_g$ (in particular, if $f \sim_{\mathrm{EA}} g$), then $d_f = d_g$, $n'_f = n'_g =: n'$, and $T_{f_1} \cong T_{g_1}$.
2. Conversely, if $d_f = d_g = d$ ($n = d n'$) and $f_1, g_1 \in C_{n'}$ lie in the same $G_{n'}$-orbit, then $f, g \in C_n$ lie in the same $G_n$-orbit.

*Proof.*
1. Any linear isomorphism $A: T_g \xrightarrow{\sim} T_f$ carries the unique set of $d_g$ indecomposable summand subspaces of $T_g$ (Lemma 2.2 + Proposition 2.3) bijectively onto the unique set of $d_f$ indecomposable summand subspaces of $T_f$. Thus $d_g = d_f$, each summand has the same dimension $n' = n/d$, and restricting $A$ to one summand yields a linear isomorphism $T_{g_1} \xrightarrow{\sim} T_{f_1}$.
2. Let $\sigma_{t', n'} \in G_{n'}$ ($t' \in (\mathbb{Z}/n'\mathbb{Z})^\times$) map $g_1$ to $f_1$. Write $n = \prod_p p^{e_p}$ and $n' = \prod_p p^{e'_p}$ ($0 \le e'_p \le e_p$). By the Chinese Remainder Theorem, there exists $t \in \mathbb{Z}_n$ satisfying $t \equiv t' \pmod{p^{e_p}}$ for all primes $p \mid n'$ (automatic unit mod $p^{e_p}$ since $p \nmid t'$) and $t \equiv 1 \pmod{p^{e_p}}$ for all primes $p \mid n$ with $p \nmid n'$. Then $\gcd(t, n) = 1$ and $t \equiv t' \pmod{n'}$. For every triple $\{i, i + d a_1, i + d(a_1 + b_1)\}$ of $g$, multiplying by $t$ mod $n = d n'$ multiplies the step offsets $d a_1, d(a_1 + b_1)$ by $t \equiv t' \pmod{n'}$, mapping $g$ directly to $f$ via $\sigma_{t, n} \in G_n$. $\blacksquare$

By Corollary 2.4, it suffices to prove that for any two **primitive blocks** $f, g \in C_{n'}$ ($\gcd(a, b, c) = 1$, $n' \neq 4$), $T_f \cong T_g \implies f, g$ lie in the same $G_{n'}$-orbit. Hereafter we write $n$ in place of $n'$ for the primitive block size.

---

## §3. Exhaustive Certification of Small Primitive Blocks ($3 \le n \le 13$)

For every $n \in \{3, 4, \dots, 13\}$, Suite 2 of [verify.py](verify.py) enumerates all $G_n$-orbits of primitive blocks in $C_n$ (25 orbits in total) and evaluates $\mathrm{rk}_{\mathbb{F}_2}(Q_u^f)$ over all $2^n - 1$ nonzero vectors $u \in \mathbb{F}_2^n$. The $T_f$-isomorphism invariant tuple $(|\mathrm{rad}\setminus\{0\}|,\; r_{\min},\; |S_{r_{\min}}|,\; |S_{r_{\min}+2}|)$ takes **pairwise distinct values** on all $G_n$-orbits for every $n \in \{3, \dots, 13\}$:

| $n$ | $G_n$-orbit rep $(a,b,c)$ | Case | $|\text{rad}\setminus\{0\}|$ | $r_{\min}$ | $|S_{r_{\min}}|$ | $|S_{r_{\min}+2}|$ |
|---:|:---|:---:|---:|---:|---:|---:|
| 3 | $(1,1,1)$ | C0 | 0 | 2 | 7 | 0 |
| 4 | $(1,1,2)$ | C1 | 1 | 2 | 14 | 0 |
| 5 | $(1,1,3)$ | C2 | 0 | 2 | 15 | 16 |
| 6 | $(1,1,4)$ | C2 | 0 | 4 | 63 | 0 |
| 6 | $(1,2,3)$ | C1 | 0 | 2 | 7 | 56 |
| 7 | $(1,1,5)$ | C2 | 0 | 4 | 63 | 64 |
| 7 | $(1,2,4)$ | C3 | 0 | 2 | 7 | 56 |
| 8 | $(1,1,6)$ | C2 | 0 | 4 | 49 | 206 |
| 8 | $(1,2,5)$ | C3 | 0 | 4 | 21 | 234 |
| 8 | $(1,3,4)$ | C1 | 0 | 2 | 9 | 102 |
| 9 | $(1,1,7)$ | C2 | 0 | 4 | 36 | 303 |
| 9 | $(1,2,6)$ | C3 | 0 | 4 | 12 | 283 |
| 10 | $(1,1,8)$ | C2 | 0 | 4 | 35 | 330 |
| 10 | $(1,2,7)$ | C3 | 0 | 6 | 155 | 868 |
| 10 | $(1,4,5)$ | C1 | 0 | 2 | 10 | 101 |
| 11 | $(1,1,9)$ | C2 | 0 | 4 | 33 | 308 |
| 11 | $(1,2,8)$ | C3 | 0 | 6 | 33 | 1166 |
| 12 | $(1,1,10)$ | C2 | 0 | 4 | 36 | 292 |
| 12 | $(1,2,9)$ | C3 | 0 | 6 | 28 | 805 |
| 12 | $(1,3,8)$ | C3 | 0 | 6 | 32 | 925 |
| 12 | $(1,4,7)$ | C3 | 0 | 6 | 28 | 1715 |
| 12 | $(1,5,6)$ | C1 | 0 | 2 | 12 | 133 |
| 13 | $(1,1,11)$ | C2 | 0 | 4 | 39 | 273 |
| 13 | $(1,2,10)$ | C3 | 0 | 6 | 26 | 312 |
| 13 | $(1,3,9)$ | C3 | 0 | 6 | 13 | 403 |

Hence for every primitive block size $3 \le n \le 13$, $T_f \cong T_g \implies f, g$ lie in the same $G_n$-orbit. Hereafter we assume **$n \ge 14$** (so Case 0 cannot occur).

---

## §4. Primitive Cases 1 and 2 for $n \ge 14$

### Proposition 4.1 (Case 1 and Case 2 Classification)
For every primitive block $f \in C_n$ with $n \ge 14$:
1. **Case 1 ($n = 2m$, $c = m$):** All Case 1 functions lie in the **single** $G_{2m}$-orbit of $f_{(1, m-1, m)}$, and satisfy $r_{\min}(f) = 2$.
2. **Case 2 ($a = b$ or $b = c$, $2c \neq n$):** All Case 2 functions lie in the **single** $G_n$-orbit of $f_{(1, 1, n-2)}$, and satisfy $r_{\min}(f) = 4$.

*Proof.* The single-orbit statements for Case 1 and Case 2 were proved in Lemma 2.1, and $r_{\min}(f_{(1, m-1, m)}) = 2$ was proved in Proposition 2.3. It remains to prove $r_{\min}(f_{(1, 1, n-2)}) = 4$ for all $n \ge 9$ (hence all $n \ge 14$).

For $f = f_{(1, 1, n-2)}$ with triples $\{i, i+1, i+2\}$, each singleton $M_r$ is the 4-vertex path $(r-2) - (r-1) - (r+1) - (r+2)$, which has rank $4$, so $r_{\min}(f) \le 4$. Suppose for contradiction that some nonempty $S \subseteq \mathbb{Z}_n$ satisfies $\mathrm{rk}(Q_S) = 2$. Every rank-2 alternating matrix over $\mathbb{F}_2$ has the form $u v^T + v u^T$ for linearly independent $u, v \in \mathbb{F}_2^n$; partitioning vertices by $(u_x, v_x) \in \mathbb{F}_2^2$, its non-isolated vertices $V(Q_S)$ form a complete bipartite graph $K_{p,q}$ or complete tripartite graph $K_{p,q,r}$ on parts $A, B, C$ (with $A, B \neq \emptyset$).

Pick any $r_0 \in S$ and shift so $0 \in S$. As observed in Lemma 2.1, every length-2 edge $\{s-1, s+1\}$ belongs uniquely to $M_s$ and never cancels. Thus $\{-1, +1\} \in E(Q_S)$, so without loss of generality $-1 \in A$ and $+1 \in B$. Every $v \in V(Q_S)$ is adjacent in $Q_S$ to either $-1$ or $+1$; since every edge of $Q_S$ has cyclic distance $1$ or $2$ on $\mathbb{Z}_n$, we get $V(Q_S) \subseteq \{-3, -2, -1, 0, 1, 2, 3\}$. Since every $s \in S$ contributes the uncancelled edge $\{s-1, s+1\}$ to $Q_S$, we must have $s-1, s+1 \in \{-3, \dots, 3\}$; as $n \ge 9$, this forces $S \subseteq \{-2, -1, 0, 1, 2\}$.

Re-shift $S$ within this length-5 interval so that $\max(S) = 0$ and $\min(S) = -k$ with $0 \le k \le 4$. Since $n \ge 9 > k + 4$, the four vertices $-k-2, -k-1, +1, +2 \in \mathbb{Z}_n$ are pairwise distinct. Moreover:
- Vertex $+2$ lies in $M_s$ ($s \in [-k, 0]$) **only** for $s = 0$ (since $s + 2 \le 2$ with equality iff $s = 0$, and $s - 2 \in [-6, -2]$ is disjoint from $+2 \bmod n$ as $n \ge 9$). Hence $+2$'s unique neighbor in $Q_S$ is $+1$.
- Symmetrically, vertex $-k-2$ lies in $M_s$ **only** for $s = -k$, so its unique neighbor in $Q_S$ is $-k-1$.

Therefore, the $4 \times 4$ principal submatrix of $Q_S$ on $(-k-2, -k-1, +1, +2)$ equals
$$\begin{pmatrix} 0 & 1 & 0 & 0 \\ 1 & 0 & \varepsilon & 0 \\ 0 & \varepsilon & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}, \qquad \varepsilon \in \{0, 1\},$$
whose determinant over $\mathbb{F}_2$ is $1$ regardless of $\varepsilon$. Thus $\mathrm{rk}(Q_S) \ge 4$, contradicting $\mathrm{rk}(Q_S) = 2$. $\blacksquare$

---

## §5. Case 3 ($n \ge 14$): Zero-Cancellation and the Exact Lifting Threshold `13`

Fix a primitive Case 3 function $f = f_{(a, b, c)} \in C_n$ with $n \ge 14$, $0 < a < b < c$, $a + b + c = n$, $2c \neq n$, and $\gcd(a, b, c) = 1$. Let $N(0) := \{\pm a, \pm b, \pm c\} \subseteq \mathbb{Z}_n$ and let $G_f := \mathrm{Cay}(\mathbb{Z}_n, N(0))$ be its Cayley graph (the 2-section of $H(f)$).

### Lemma 5.1 (Zero Edge Cancellation and $S_3$ Symmetry)
1. The six generators $\pm a, \pm b, \pm c$ are **pairwise distinct** in $\mathbb{Z}_n$.
2. For each $r \in \mathbb{Z}_n$, $M_r = Q_{e_r}^f$ is the $3K_2$ matching
   $$M_r = \big\{\{r+a, r-c\},\; \{r-a, r+b\},\; \{r+c, r-b\}\big\}$$
   on $T_r := r + N(0)$ (six distinct vertices, so $\mathrm{rk}(M_r) = 6$).
3. The edge sets $E(M_r)$ ($r \in \mathbb{Z}_n$) **partition** $E(G_f)$ with **zero overlap**. Consequently, for every $S \subseteq \mathbb{Z}_n$:
   $$E(Q_S) = \bigsqcup_{r \in S} E(M_r) \qquad \text{and} \qquad V(Q_S) = \bigcup_{r \in S} T_r$$
   (no edge ever cancels between distinct $M_r, M_{r'}$, and no vertex in $\bigcup_{r \in S} T_r$ ever becomes isolated).
4. On the universal cover $\mathbb{Z}^2$ with generators $e_a = (1, 0), e_b = (0, 1), e_c = (-1, -1)$ ($e_a + e_b + e_c = 0$), for every permutation $\pi \in S_3$ of $\{a, b, c\}$, the linear lattice automorphism $\tau_\pi \in \mathrm{GL}(2, \mathbb{Z})$ defined by $\tau_\pi(e_x) := \mathrm{sgn}(\pi)\, e_{\pi(x)}$ ($x \in \{a, b, c\}$) maps the matching $M_r$ directly onto $M_{\tau_\pi(r)}$ for all $r \in \mathbb{Z}^2$ (in particular preserving $M_0$ setwise).

*Proof.*
1. Since $0 < a < b < c < a + b + c = n$, we have $a, b, c$ distinct and $0 < a+b, a+c, b+c < n$ (ruling out $x \equiv -y$ for distinct $x, y \in \{a, b, c\}$). Moreover $2a < 2b < b+c < n$, and $2c \neq n$ by Case 3, ruling out $x \equiv -x$.
2–3. The three triples containing $r$ are $\{r, r+a, r-c\}$, $\{r-a, r, r+b\}$, $\{r+c, r-b, r\}$, yielding $M_r$ on $T_r = r + N(0)$. The three edges of $M_r$ are directed steps $(r+c) \xrightarrow{+a} (r-b)$, $(r+a) \xrightarrow{+b} (r-c)$, $(r+b) \xrightarrow{+c} (r-a)$. Because all six elements $\pm a, \pm b, \pm c$ are distinct, any unordered edge $\{u, v\} \in E(G_f)$ uniquely determines the directed pair $(x, x+g)$ with $g \in \{a, b, c\}$, which uniquely determines $r$ ($x-c$, $x-a$, or $x-b$ respectively).
4. Cyclic permutations of $(e_a, e_b, e_c)$ visibly permute the three edges of $M_r$ to those of $M_{\tau_\pi(r)}$. For the transposition $\pi = (a\; b)$ ($\mathrm{sgn}(\pi) = -1$), $\tau_\pi$ maps $(e_a, e_b, e_c) \mapsto (-e_b, -e_a, -e_c)$, sending $\{r+e_a, r-e_c\} \mapsto \{\tau_\pi(r)-e_b, \tau_\pi(r)+e_c\}$, $\{r-e_a, r+e_b\} \mapsto \{\tau_\pi(r)+e_b, \tau_\pi(r)-e_a\}$, and $\{r+e_c, r-e_b\} \mapsto \{\tau_\pi(r)-e_c, \tau_\pi(r)+e_a\}$, which are precisely the three edges of $M_{\tau_\pi(r)}$ (verified in `verify.py` Suite 3). $\blacksquare$

### Subcase Partition of Case 3 ($n \ge 14$)

Partition Case 3 primitive blocks into three subcases:
- **Subcase 3B:** There exist distinct $x, y \in \{a, b, c\}$ such that $2x \equiv y \pmod{n}$. Letting $z$ be the third generator, $y \equiv 2x$ and $z \equiv -3x \pmod{n}$, so $\gcd(x, n) = \gcd(a, b, c) = 1$, and $\sigma_{x^{-1}, n} \in G_n$ maps $f$ to $f_{(1, 2, n-3)}$. Thus Subcase 3B is a **single $G_n$-orbit**. Since $n \ge 14 > 8$, the eight vertices $r + k x$ ($-3 \le k \le 4$) are pairwise distinct, and $M_r + M_{r+x}$ is the disjoint union of the path $P_3$ on $(r, r+3x, r+x)$ (rank $2$) and the path $P_5$ on $(r-3x, r-2x, r-x, r+2x, r+4x)$ (rank $4$), giving exact rank $\mathrm{rk}(Q_{\{r, r+x\}}) = 2 + 4 = 6$. Define $\mathcal{E}(f) := \{\{r\} : r \in \mathbb{Z}_n\} \cup \{\{r, r+x\} : r \in \mathbb{Z}_n\}$ (size $2n$).
- **Subcase 3C:** $n = 3m$ ($m \ge 5$) and $m$ divides one of $\{a, b, c\}$ (equivalently $3x \equiv 0 \pmod{n}$ for some $x \in \{a, b, c\}$). For each coset $W_j := \mathrm{span}\{e_j, e_{j+m}, e_{j+2m}\}$ ($j \in \mathbb{Z}_m$), write the unique triple $\{0, m, s\} \in H(f)$ as $s = qm + r$ ($0 < r < m, \gcd(r, m) = 1$). Because $m \ge 5$, the three cosets $W_{j-r}, W_j, W_{j+r}$ are pairwise disjoint; for every $u \in W_j \setminus \{0\}$, $Q_u$ splits into a nonzero alternating $3 \times 3$ block on $W_{j-r}$ (exact rank $2$) and an off-diagonal bipartite block $\begin{pmatrix} 0 & B(u) \\ B(u)^T & 0 \end{pmatrix}$ between $W_j$ and $W_{j+r}$ with $\mathrm{rk}(B(u)) = 2$ (exact rank $4$, as $D(u, \cdot, \cdot)$ has kernel $\mathrm{span}(u)$ on $W_j$), giving exact rank $\mathrm{rk}(Q_u) = 2 + 4 = 6$. Define $\mathcal{E}(f) := \bigsqcup_{j=0}^{m-1} (\mathcal{P}(W_j) \setminus \{\emptyset\})$ (size $7m = 7n/3$).
- **Subcase 3A (Generic):** Neither 3B nor 3C. Define $\mathcal{E}(f) := \{\{r\} : r \in \mathbb{Z}_n\}$ (size $n$).

**Disjointness of 3B and 3C for $n \ge 10$:** If $f$ lies in both 3B and 3C, then $f$ is $G_n$-equivalent to $f_{(1, 2, n-3)}$ and $m = n/3$ must divide one of $\{1, 2, n-3\}$; hence $m \mid 1$, $m \mid 2$, or $m \mid 3$, forcing $n = 3m \le 9$. Thus 3A, 3B, 3C are **mutually exclusive** for all $n \ge 14$.

### The Covering Lattice and Exact Lifting Threshold `13`

Consider the surjective homomorphism $\pi: \mathbb{Z}^2 \to \mathbb{Z}_n$, $\pi(x, y) := (x a + y b) \bmod n$ (surjective since $\gcd(a, b, n) = \gcd(a, b, c) = 1$), with kernel lattice $\Lambda := \ker(\pi)$ of index $[\mathbb{Z}^2 : \Lambda] = n$. Equip $\mathbb{Z}^2$ with the triangular-lattice graph norm for generators $\{\pm(1,0), \pm(0,1), \pm(1,1)\}$:
$$\|(x, y)\|_{\mathrm{hex}} := \begin{cases} \max(|x|, |y|) & \text{if } xy \ge 0, \\ |x| + |y| & \text{if } xy < 0. \end{cases}$$
Let $\lambda_1(\Lambda) \le \lambda_2(\Lambda)$ be its first two successive minima:
$$\lambda_1(\Lambda) := \min\{\|v\|_{\mathrm{hex}} : v \in \Lambda \setminus \{0\}\}, \qquad \lambda_2(\Lambda) := \min\{\|v\|_{\mathrm{hex}} : v \in \Lambda \setminus \mathbb{R} v_1\},$$
where $v_1 \in \Lambda$ attains $\lambda_1(\Lambda)$ (note $v_1$ is automatically primitive in $\Lambda$, so $\Lambda \cap \mathbb{R} v_1 = \mathbb{Z} v_1$; moreover $\lambda_1(\Lambda) \ge 3$ because any $v \in \Lambda \setminus \{0\}$ with $\|v\|_{\mathrm{hex}} \le 2$ would imply $x \equiv 0$, $2x \equiv 0$, or $x \equiv \pm y \pmod{n}$ for $x, y \in \{a, b, c\}$, impossible in Case 3, so the six unit generators remain pairwise distinct in $\mathbb{Z}^2 / \mathbb{Z} v_1$ and $|T_0| = 6$).

### Theorem 5.2 (Exact Lifting Threshold `13` and Small-Torus Bound)
Let $f \in C_n$ ($n \ge 14$) be a primitive Case 3 function, and suppose there exists a nonempty subset $S \subseteq \mathbb{Z}_n$ with $\mathrm{rk}(Q_S) \le 6$ and $S \notin \mathcal{E}(f)$. Choose such an $S$ of **minimum cardinality $|S|$** (note $|S| \ge 2$). Let $H_S \subseteq G_f$ be the subgraph on $V(Q_S) \cup S$ consisting of all edges of $Q_S$ together with all spoke edges $\{r, r + g\}$ ($r \in S$, $g \in N(0)$). Then:
1. $H_S$ is connected, and its integral cycle space $H_1(H_S; \mathbb{Z})$ is generated by closed walks of length **at most $12$**.
2. **Case 3-I ($\lambda_1(\Lambda) \ge 13$):** $H_S$ lifts injectively to $\mathbb{Z}^2$, producing a finite subset $\widetilde{S} \subseteq \mathbb{Z}^2$ with $|\widetilde{S}| = |S| \ge 2$ and $\mathrm{rk}(Q_{\widetilde{S}}) = \mathrm{rk}(Q_S) \le 6$.
3. **Case 3-II ($\lambda_1(\Lambda) \le 12$ and $\lambda_2(\Lambda) \ge 13$):** $H_S$ lifts injectively to the cylinder $\mathbb{Z}^2 / \mathbb{Z} v_1$, producing a finite subset $\widetilde{S} \subseteq \mathbb{Z}^2 / \mathbb{Z} v_1$ with $|\widetilde{S}| = |S| \ge 2$, $\pi(\widetilde{S}) = S \notin \mathcal{E}(f)$, and $\mathrm{rk}(Q_{\widetilde{S}}) = \mathrm{rk}(Q_S) \le 6$.
4. **Case 3-III ($\lambda_1(\Lambda) \le 12$ and $\lambda_2(\Lambda) \le 12$):** Necessarily $14 \le n \le 144$.

*Proof.*
1. **Connectedness of the component incidence graph $B(S)$:** Let $C_1, \dots, C_t$ be the connected components of $Q_S$ (ignoring isolated vertices). Each $C_i$ has positive even rank $r_i \ge 2$ with $\sum_{i=1}^t r_i = \mathrm{rk}(Q_S) \le 6$, so $t \in \{1, 2, 3\}$. Form the bipartite incidence graph $B(S)$ on $S \sqcup \{C_1, \dots, C_t\}$ joining $r \in S$ to $C_i$ whenever $T_r \cap V(C_i) \neq \emptyset$. If $B(S)$ were disconnected, we could partition $S = S_1 \sqcup S_2$ ($S_1, S_2 \neq \emptyset$) with $V(Q_{S_1}) \cap V(Q_{S_2}) = \emptyset$. By minimality of $|S|$, neither $S_1$ nor $S_2$ is a counterexample: each is either in $\mathcal{E}(f)$ (rank $6$) or has rank $\ge 8$. Hence $\mathrm{rk}(Q_S) = \mathrm{rk}(Q_{S_1}) + \mathrm{rk}(Q_{S_2}) \ge 6 + 6 = 12 > 6$, contradiction! Thus $B(S)$ (and hence $H_S$) is connected.

2. **Component diameter and chordless cycle bounds:** For every $k \ge 1$, the path $P_{2k}$ on $2k$ vertices has alternating adjacency determinant $\det_{\mathbb{F}_2}(P_{2k}) = 1$ (by induction: expanding along row 1 leaves $P_{2k-2}$), hence $\mathrm{rk}(P_{2k}) = 2k$. Therefore a connected component $C_i$ of rank $r_i \in \{2, 4, 6\}$ contains **no induced path $P_{r_i + 2}$**.
   - Every shortest path in $C_i$ is induced, so $\mathrm{diam}(C_i) \le r_i$.
   - Every induced (chordless) cycle $C_L$ ($L \ge 4$) in $C_i$ contains an induced path $P_{L-1}$, so $L - 1 \le r_i + 1$, i.e., $L \le r_i + 2$.
   - By strong induction on cycle length (splitting any chorded cycle $C = C' + C''$ in $H_1(C_i; \mathbb{Z})$ by orienting the chord oppositely in $C'$ and $C''$), $H_1(C_i; \mathbb{Z})$ is generated over $\mathbb{Z}$ by chordless cycles of length $\le r_i + 2 \le 8$.

3. **Cycle-space length bound on $H_S$:** Choose a spanning tree $T_i$ of each $C_i$, and extend $\bigcup_{i=1}^t T_i$ to a spanning tree $T$ of $H_S$ by connecting $C_1, \dots, C_t$ using a minimum number of bridge spoke edges from $S$ (and attaching any remaining $r \in S \setminus V(Q_S)$ by one spoke edge). Every non-tree edge $e \in E(C_i) \setminus E(T_i)$ closes a cycle inside $C_i$, which lies in the $\mathbb{Z}$-span of chordless cycles of length $\le r_i + 2 \le 8$. Every non-tree spoke edge $e = \{r, y\}$ ($r \in S$, $y \in V(C_j)$) closes a fundamental cycle whose path inside each visited component $C_i$ can be replaced (modulo $H_1(C_i; \mathbb{Z})$) by a shortest path in $C_i$ of length $\le \mathrm{diam}(C_i) \le r_i$. Inspecting $t \in \{1, 2, 3\}$:
   - **$t = 1$ ($r_1 \le 6$):** Cycle $r - y \stackrel{C_1}{\text{---}} x - r$ (or $r \stackrel{C_1}{\text{---}} y - r$ if $r \in V(C_1)$) has length $\le 2 + \mathrm{diam}(C_1) \le 2 + 6 = 8$.
   - **$t = 2$ ($r_1 + r_2 \le 6$):** One bridge $r_0 \in S$ joins $C_1$ and $C_2$ via two spoke edges. Any non-tree spoke edge closes a cycle within one $C_i$ (length $\le 2 + 4 = 6$) or a bridge cycle $r - C_1 - r_0 - C_2 - r$ of length $\le 4 + \mathrm{diam}(C_1) + \mathrm{diam}(C_2) \le 4 + r_1 + r_2 \le 10$.
   - **$t = 3$ ($r_1 = r_2 = r_3 = 2$, so $\mathrm{diam}(C_i) \le 2$ for all $i$):** Either a single $r_0 \in S$ touches all three components (any cycle has length $\le 4 + 2 + 2 = 8$), or two bridges $r_{12}, r_{23} \in S$ form $C_1 - r_{12} - C_2 - r_{23} - C_3$. The longest possible cycle traverses all three components: $r - C_1 - r_{12} - C_2 - r_{23} - C_3 - r$, of length
     $$\le 6 + \mathrm{diam}(C_1) + \mathrm{diam}(C_2) + \mathrm{diam}(C_3) \le 6 + 2 + 2 + 2 = 12.$$
   Thus $H_1(H_S; \mathbb{Z})$ is generated over $\mathbb{Z}$ by closed walks of length $\le 12$.

4. **Injective lifting (Parts 2 & 3):** Let $K := \{0\}$ in Case 3-I ($\lambda_1 \ge 13$) and $K := \mathbb{Z} v_1$ in Case 3-II ($\lambda_1 \le 12, \lambda_2 \ge 13$). Every generating closed walk $W$ of $H_S$ has length $L \le 12$, so its $\mathbb{Z}^2$-monodromy $w \in \Lambda$ satisfies $\|w\|_{\mathrm{hex}} \le L \le 12$. In Case 3-I this forces $w = 0 \in K$; in Case 3-II, $\|w\|_{\mathrm{hex}} < \lambda_2(\Lambda)$ forces $w \in \Lambda \cap \mathbb{R} v_1 = \mathbb{Z} v_1 = K$. Hence **every** closed walk in $H_S$ has monodromy in $K$. Fixing a basepoint $v_0 \in V(H_S)$ and lifting walks from $v_0$ to $\mathbb{Z}^2 / K$ gives a well-defined map $v \mapsto \tilde{v}$ that is a section of $\pi$ ($\pi(\tilde{v}) = v$), hence automatically **injective**! Because every triangle $\{r, u, v\}$ ($r \in S$, $\{u, v\} \in E(M_r)$) lies in $H_S$, the lifted graph $Q_{\widetilde{S}}$ on $\mathbb{Z}^2 / K$ is isomorphic to $Q_S$, preserving rank $\mathrm{rk}(Q_{\widetilde{S}}) = \mathrm{rk}(Q_S) \le 6$.

5. **Small-torus bound (Part 4):** In Case 3-III, pick linearly independent $v_1, v_2 \in \Lambda$ with $\|v_1\|_{\mathrm{hex}} = \lambda_1 \le 12$ and $\|v_2\|_{\mathrm{hex}} = \lambda_2 \le 12$. Since $\mathbb{Z} v_1 + \mathbb{Z} v_2 \subseteq \Lambda$, we have $n = [\mathbb{Z}^2 : \Lambda] \le |\det(v_1, v_2)|$. The extreme points of the unit $\|\cdot\|_{\mathrm{hex}}$-ball are $\pm(1,0), \pm(0,1), \pm(1,1)$, every pair of which has $|\det| \le 1$. By bilinearity and convexity,
   $$n \le |\det(v_1, v_2)| \le \|v_1\|_{\mathrm{hex}} \cdot \|v_2\|_{\mathrm{hex}} \le 12 \cdot 12 = 144. \qquad \blacksquare$$

---

## §6. The $3K_2$-Determinant and Schur-Complement Classification of $S_{\le 6}$

All three regimes of Theorem 5.2 (Cases 3-I, 3-II, and 3-III) are resolved by a single algebraic engine.

### Lemma 6.1 (Schur-Complement Localization)
Let $\Gamma$ be $\mathbb{Z}^2$, a Case-3 cylinder $\mathbb{Z}^2 / \mathbb{Z} v_1$ (with $|T_0| = 6$), or a Case-3 torus $\mathbb{Z}_n$, and let $S \subseteq \Gamma$ be a finite subset containing $0$. Partition the vertices of $\Gamma$ into $T_0 = \{\pm a, \pm b, \pm c\}$ (size $6$) and $U := \Gamma \setminus T_0$, writing
$$Q_S = \begin{pmatrix} A & B \\ B^T & C \end{pmatrix}, \qquad A := Q_S[T_0, T_0].$$
Suppose $\det_{\mathbb{F}_2}(A) = 1$ (equivalently $\mathrm{rk}(A) = 6$). Then:
1. $\mathrm{rk}(Q_S) = 6 + \mathrm{rk}(C + B^T A^{-1} B)$, so $\mathrm{rk}(Q_S) \le 6$ **if and only if** $C = B^T A^{-1} B$ (and in particular $\mathrm{rk}(Q_S) = 6$).
2. $B^T A^{-1} B$ is automatically symmetric with zero diagonal over $\mathbb{F}_2$ (since $y^T A^{-1} y = (A^{-1} y)^T A (A^{-1} y) = 0$).
3. Every non-isolated vertex of $Q_S$ lies in $T_0 \cup N_G(T_0)$. By Zero-Cancellation (Lemma 5.1, which holds whenever the 6 generators in $T_0$ are pairwise distinct in $\Gamma$), **every $r \in S$ must satisfy $T_r \subseteq T_0 \cup N_G(T_0)$**.

*Proof.* Applying the invertible block congruence $\begin{pmatrix} I & 0 \\ B^T A^{-1} & I \end{pmatrix} Q_S \begin{pmatrix} I & A^{-1} B \\ 0 & I \end{pmatrix} = \begin{pmatrix} A & 0 \\ 0 & C + B^T A^{-1} B \end{pmatrix}$ gives (1). If $v \notin T_0 \cup N_G(T_0)$, then $v$ has no edge of $G$ into $T_0$, so column $v$ of $B$ is $0$; hence row and column $v$ of $C = B^T A^{-1} B$ vanish, meaning $v$ is isolated in $Q_S$. Thus $V(Q_S) \subseteq T_0 \cup N_G(T_0)$, and Zero-Cancellation yields $\bigcup_{r \in S} T_r = V(Q_S) \subseteq T_0 \cup N_G(T_0)$. $\blacksquare$

### Resolution of Case 3-I ($\mathbb{Z}^2$, $\lambda_1 \ge 13$)
Let $\widetilde{S} \subseteq \mathbb{Z}^2$ be finite with $|\widetilde{S}| \ge 2$. Translate $\widetilde{S}$ so its lexicographic maximum (under $(x_1, y_1) < (x_2, y_2) \iff x_1 < x_2$ or $[x_1 = x_2 \text{ and } y_1 < y_2]$) is $(0, 0)$. Among all $r < (0, 0)$ in $\mathbb{Z}^2$, **only one** element adds an edge with both endpoints in $T_0$: namely $r = (-2, -1)$, which adds the single edge $\{(-1, 0), (-1, -1)\}$, turning $M_0 = 3K_2$ into $P_4 \oplus K_2$ — which still has $\det_{\mathbb{F}_2}(A) = 1$! Hence $\det(Q_{\widetilde{S}}[T_0, T_0]) = 1$ **always**. By Lemma 6.1, $\widetilde{S} \setminus \{(0, 0)\}$ must be a nonempty subset of $\{r < (0, 0) : T_r \subseteq T_0 \cup N_G(T_0)\} = \{(-1, -1), (-1, 0), (0, -1)\}$. All $2^3 - 1 = 7$ nonempty subsets have exact rank $8$ or $10$ (verified in `verify.py` Suite 3). Thus **no** counterexample exists in Case 3-I!

### Resolution of Case 3-II (All 45 Cylinders, $\lambda_1 \le 12$ and $\lambda_2 \ge 13$)
Let $v_1 \in \Lambda$ attain $\lambda_1 \le 12$. Writing $v_1 = x e_a + y e_b = (x - k) e_a + (y - k) e_b + (-k) e_c$ with $k = \mathrm{median}(x, y, 0)$, one coordinate vanishes and the other two have opposite signs (or a second vanishes), with $|u_1| + |u_2| + |u_3| = \|v_1\|_{\mathrm{hex}} \le 12$. Replacing $v_1$ by $-v_1$ if needed (which leaves the subgroup $\mathbb{Z} v_1$ and the cylinder $\mathbb{Z}^2 / \mathbb{Z} v_1$ unchanged) and applying the order-$6$ $S_3$ lattice symmetry $\tau_\pi$ of Lemma 5.1(4) reduces $\mathbb{Z}^2 / \mathbb{Z} v_1$ to one of **45** canonical cylinders:
- **35 Type A cylinders:** $v_1 = (p, -q)$ with $1 \le p \le q$, $p + q \le 12$, $(p, q) \neq (1, 1)$ (as $p = q = 1 \implies a = b$, Case 2), covering **both** coprime and non-coprime pairs! Setting $g = \gcd(p, q)$, $p = g p_0$, $q = g q_0$, and choosing $u_0, v_0 \in \mathbb{Z}$ with $q_0 u_0 + p_0 v_0 = 1$, the unimodular matrix $\begin{pmatrix} q_0 & p_0 \\ -v_0 & u_0 \end{pmatrix} \in \mathrm{SL}(2, \mathbb{Z})$ sends $(p, -q) \mapsto (0, -g)$ and induces an exact group isomorphism $\mathbb{Z}^2 / \mathbb{Z}(p, -q) \xrightarrow{\sim} \mathbb{Z} \times \mathbb{Z}_g$, $(x, y) \mapsto (q_0 x + p_0 y,\; (-v_0 x + u_0 y) \bmod g)$.
- **10 Type B cylinders:** $v_1 = (k, 0)$ with $3 \le k \le 12$ (since $k = 1 \implies a \equiv 0$, $k = 2 \implies 2a \equiv 0$, impossible in Case 3), isomorphic to $\mathbb{Z} \times \mathbb{Z}_k$ via $(x, y) \mapsto (y,\; x \bmod k)$.

On each of the 45 cylinders $\mathbb{Z} \times \mathbb{Z}_g$, translate any finite $\widetilde{S}$ ($|\widetilde{S}| \ge 2$) so that $(0, 0) \in \widetilde{S}$ attains the **maximum $\mathbb{Z}$-coordinate $z = 0$**. Suite 4 of [verify.py](verify.py) exhaustively certifies all 45 cylinders:
1. In **every** cylinder, $|T_0| = 6$ (Zero-Cancellation holds), and **every** subset of $z \le 0$ elements adding edges inside $T_0$ leaves $\det_{\mathbb{F}_2}(Q_{\widetilde{S}}[T_0, T_0]) = 1$!
2. Applying Lemma 6.1 restricts $\widetilde{S} \setminus \{(0, 0)\}$ to the finite candidate set $\{r = (z, h) \neq (0, 0) : z \le 0,\; T_r \subseteq T_0 \cup N_G(T_0)\}$, over which exhaustive enumeration finds:
   - `TypeA(1, 2, g=1)` (Subcase **3B**): **only** $\widetilde{S} = \{(0, 0), (-1, 0)\}$ (rank $6$), projecting into $\mathcal{E}(f)$;
   - `TypeB(k=3)` (Subcase **3C**): **only** the three subsets $\{(0,0),(0,1)\}, \{(0,0),(0,2)\}, \{(0,0),(0,1),(0,2)\}$ (rank $6$), projecting into $\mathcal{E}(f)$;
   - **All 43 remaining cylinders:** **zero** subsets of size $\ge 2$ with rank $\le 6$.

Thus **no** counterexample exists in Case 3-II!

### Resolution of Case 3-III (All 942 Small-Torus Orbits, $14 \le n \le 144$)
There are exactly **942** $G_n$-orbits of primitive Case 3 functions with $14 \le n \le 144$, $\lambda_1(\Lambda) \le 12$, and $\lambda_2(\Lambda) \le 12$. For each orbit representative $f$ and any subset $S \subseteq \mathbb{Z}_n$ with $|S| \ge 2$ and $\mathrm{rk}(Q_S) \le 6$, we split exhaustively into two branches:

- **Branch 1 ($\exists r_0 \in S$ with $\det_{\mathbb{F}_2}(Q_S[T_{r_0}, T_{r_0}]) = 1$):**
  Shift $S$ so $r_0 = 0 \in S$. By Lemma 6.1, $S \setminus \{0\} \subseteq \mathrm{cand}_S := \{r \in \mathbb{Z}_n \setminus \{0\} : T_r \subseteq T_0 \cup N_G(T_0)\}$. Partition $\mathrm{cand}_S = K_0 \sqcup B_0 \sqcup C_0$ according to whether $M_r$ has an edge inside $T_0$ ($K_0$), else an edge between $T_0$ and $U$ ($B_0$), else all 3 edges inside $U$ ($C_0$). Fixing $K \subseteq K_0$ (with $A = Q_{\{0\} \cup K}[T_0, T_0]$ invertible) and $B_{\text{ch}} \subseteq B_0$ completely determines $A$, $B$, and the target Schur complement $C_{\text{target}} = B^T A^{-1} B$. By Zero-Cancellation (Lemma 5.1), each edge $e \in E(G_f)$ has a unique owner $r(e) \in \mathbb{Z}_n$, so the subset $C_{\text{ch}} \subseteq C_0$ is **uniquely forced** (zero branching over $C_0$!) by $C_{\text{ch}} = \{r(e) : e \in C_{\text{target}} \setminus E_U(\{0\} \cup K \cup B_{\text{ch}})\}$ and checked for exact equality.

- **Branch 2 ($\forall r \in S$, $\det_{\mathbb{F}_2}(Q_S[T_r, T_r]) = 0$):**
  Here **no locality assumption is made on $S$**! Let $K_0^{\text{all}} := \{d \in \mathbb{Z}_n \setminus \{0\} : E(M_d) \text{ has an edge inside } T_0\}$, and let $\mathcal{D}_0^{\min}$ be the set of inclusion-minimal subsets $D \subseteq K_0^{\text{all}}$ such that $\mathrm{rk}(Q_{\{0\} \cup D}[T_0, T_0]) < 6$. By translation invariance, $\det(Q_S[T_r, T_r]) = 0$ holds for every $r \in S$ iff for every $r \in S$ there exists $D \in \mathcal{D}_0^{\min}$ with $r + D \subseteq S$. Letting
  $$D_\cap := \bigcap_{D \in \mathcal{D}_0^{\min}} D,$$
  every $r \in S$ and $d \in D_\cap$ satisfy $r + d \in S$. By induction, $S$ is a **union of cosets** of the subgroup $\langle D_\cap \rangle \le \mathbb{Z}_n$, whose index is $g := \gcd(\{n\} \cup D_\cap)$. Shifting so $0 \in S$, there are at most $2^{g-1}$ such coset unions.

Suite 5 of [verify.py](verify.py) executes Branch 1 and Branch 2 on **all 942 orbits**: on every orbit $D_\cap \neq \emptyset$ with coset index $g \le 6$ (at most $32$ coset unions), and `Branch 1 ∪ Branch 2` equals `{S ∈ E(f) : 0 ∈ S, |S| ≥ 2}` **identically** across all 942 orbits (0 unexpected hits, 0 missed hits).

### Corollary 6.2 (Complete Classification of $S_{\le 6}$ in Case 3)
For every primitive Case 3 function $f \in C_n$ ($n \ge 14$), $r_{\min}(f) = 6$ and $S_6(f) = \mathcal{E}(f)$. In particular:
1. $r_{\min}(f)$ strictly separates **Case 1** ($r_{\min} = 2$), **Case 2** ($r_{\min} = 4$), and **Case 3** ($r_{\min} = 6$).
2. Within Case 3, $|S_6(f)| \in \{n,\; 2n,\; 7n/3\}$ strictly separates **Subcases 3A, 3B, and 3C**.

---

## §7. Exact Recovery of $G_n$-Equivalence Inside Case 3 ($n \ge 14$)

Suppose $f, g \in C_n$ ($n \ge 14$) are primitive Case 3 functions with $T_f \cong T_g$ via $A \in \mathrm{GL}(n, \mathbb{F}_2)$ ($T_g(u, x, y) = T_f(Au, Ax, Ay)$). By Corollary 6.2 (whose invariants $r_{\min}$ and $|S_6|$ depend only on $T$), $f$ and $g$ belong to the same subcase (3A, 3B, or 3C).

### Subcase 3B
Subcase 3B is a single $G_n$-orbit ($f_{(1, 2, n-3)}$), so $f$ and $g$ are immediately $G_n$-equivalent.

### Subcase 3A (Permutation Recovery and $C_6$-Neighborhood Rigidity)
Here $S_6(f) = S_6(g) = \{e_0, \dots, e_{n-1}\}$. Since $A(S_6(g)) = S_6(f)$, $A$ permutes the standard basis vectors: $A e_i = e_{P(i)}$ for a permutation $P \in S_n$ (equivalently $(Ax)_{P(i)} = x_i$ for all $x \in \mathbb{F}_2^n$). By Lemma 1.1(1), $T_g(e_i, e_j, e_k) = T_f(e_{P(i)}, e_{P(j)}, e_{P(k)})$ means $P$ is a hypergraph isomorphism $H(g) \xrightarrow{\sim} H(f)$, so $g(x) = f(Ax)$ (already proving Remark `rem5`!).

We now prove directly (without external citations) that $P$ induces a $G_n$-equivalence (settling Abstract L46 as well). Write $f = f_{(a, b, c)}$ and $g = f_{(a', b', c')}$, and shift $P$ by $-P(0)$ so $P(0) = 0$.

**Claim ($C_6$-Neighborhood Rigidity):** For every Case 3A function $f$ and every vertex $v \in \mathbb{Z}_n$, the induced subgraph $G_f[N_{G_f}(v)]$ is a **chordless 6-cycle**
$$(v+a) \stackrel{H}{\text{---}} (v-c) \text{---} (v+b) \stackrel{H}{\text{---}} (v-a) \text{---} (v+c) \stackrel{H}{\text{---}} (v-b) \text{---} (v+a),$$
whose three edges marked $H$ are precisely those forming a hyperedge of $H(f)$ with $v$.

*Proof of Claim.* Set $v = 0$. The six cycle edges are present since $a + b + c \equiv 0 \pmod{n}$. Any chord between opposite vertices $\{x, -x\}$ ($x \in \{a, b, c\}$) requires $2x \in \{\pm a, \pm b, \pm c\}$: $2x \equiv x \implies x \equiv 0$; $2x \equiv -x \implies 3x \equiv 0$ (forbidden: 3C); $2x \equiv y$ (forbidden: 3B); $2x \equiv -y \implies x \equiv -x-y \equiv z$ (impossible as $a, b, c$ are distinct). Any chord between distance-2 vertices $\{x, y\}$ or $\{-x, -y\}$ ($x \neq y \in \{a, b, c\}$) requires $x - y \in \{\pm a, \pm b, \pm c\}$: $x - y \equiv \pm x, \pm y$ forces $2x \equiv y$ or $2y \equiv x$ (forbidden: 3B); $x - y \equiv \pm z = \mp(x + y)$ forces $2x \equiv 0$ or $2y \equiv 0$ (impossible in Case 3). Finally, the three non-$H$ triangles $\{0, -b, a\}, \{0, -c, b\}, \{0, -a, c\}$ have reversed cyclic gap order $(b, a, c) \neq (a, b, c)$ (since $a < b < c$), so they do not belong to $H(f)$. $\square$

Now set $\alpha := P(a')$ and $\beta := P(b')$. Since $P$ maps the chordless 6-cycle $N_{G_g}(0)$ onto $N_{G_f}(0)$ preserving the three $H$-edges, $\{P(a'), P(-c')\}$ is one of the three $H$-edges $\{a, -c\}, \{b, -a\}, \{c, -b\}$ in either orientation. Checking both orientations (e.g., $(\alpha, P(-c')) = (a, -c) \implies \beta = b$, and $(\alpha, P(-c')) = (-c, a) \implies \beta = -b$), in all 6 cases we have $P(-c') = \alpha + \beta$, and the lifted map $\widetilde{P}(x, y) := P((x a' + y b') \bmod n)$ agrees with the group homomorphism $\phi(x, y) := (x \alpha + y \beta) \bmod n$ at $(0, 0)$ and all 6 of its neighbors in $\mathbb{Z}^2$.

Suppose $\widetilde{P}$ and $\phi$ agree on a triangle $\{u, v, w\}$ of the triangular lattice $\mathbb{Z}^2$. Because $N_{\mathbb{Z}^2}(v)$ projects bijectively onto the chordless 6-cycle $N_{G_g}(\bar{v})$, both $\widetilde{P}$ and $\phi$ map the 6-cycle $N_{\mathbb{Z}^2}(v)$ isomorphically onto the 6-cycle $N_{G_f}(\phi(v))$, and agree on the two adjacent vertices $u, w$; since the only automorphism of $C_6$ fixing two adjacent vertices is the identity, $\widetilde{P} = \phi$ on all of $N_{\mathbb{Z}^2}(v)$. Since every triangle of $\mathbb{Z}^2$ is reachable from $\{(0,0), (1,0), (1,1)\}$ by flipping across edges, induction yields $\widetilde{P}(x, y) = \phi(x, y)$ for **all** $(x, y) \in \mathbb{Z}^2$.

Finally, since $\gcd(a', b', n) = \gcd(a', b', c') = 1$, choose $u, v \in \mathbb{Z}$ with $u a' + v b' \equiv 1 \pmod{n}$ and set $t := (u \alpha + v \beta) \bmod n$. Then for every $k \in \mathbb{Z}_n$:
$$P(k) = P((k u a' + k v b') \bmod n) = \widetilde{P}(k u, k v) = \phi(k u, k v) \equiv t k \pmod{n}.$$
Because $P$ is a bijection on $\mathbb{Z}_n$, $\gcd(t, n) = 1$, so $P = \sigma_{t, n} \in G_n$ (up to the initial shift, which preserves rotation-symmetric functions). Thus $f$ and $g$ lie in the same $G_n$-orbit!

### Subcase 3C ($n = 3m$, $m \ge 5$): Orbit Classification and Determinant-Monodromy Theorem

In Subcase 3C, $n = 3m$ ($m \ge 5$) and $m$ divides one of $\{a, b, c\}$, so $H(f)$ contains a unique triple of the form $\{0, m, s\}$ with $s \in \mathbb{Z}_{3m}$ and $\gcd(s, m) = 1$ (since $\gcd(a, b, c) = 1$). Define the **monodromy invariant**:
$$\mu(f) := (s + m) \bmod 3 \in \mathbb{Z}_3.$$

**Lemma 7.1 ($G_{3m}$-Orbits in Subcase 3C).**
1. If $3 \mid m$, Subcase 3C consists of a **single** $G_{3m}$-orbit (that of $\{0, m, 1\} = f_{(1, m-1, 2m)}$).
2. If $3 \nmid m$, Subcase 3C consists of **exactly two** $G_{3m}$-orbits:
   - **`3C-0`**, characterized by $\mu(f) \equiv 0 \pmod{3}$;
   - **`3C-1`**, characterized by $\mu(f) \in \{1, 2\} \pmod{3}$.

*Proof.*
1. If $3 \mid m$, then $\gcd(s, m) = 1 \implies \gcd(s, 3m) = 1$. Multiplying $\{0, m, s\}$ by $s^{-1} \in (\mathbb{Z}/3m\mathbb{Z})^\times$ gives $\{0, m, 1\}$ (if $s \equiv 1 \pmod{3}$) or $\{0, 2m, 1\} \xrightarrow{+m} \{0, m, m+1\}$ (if $s \equiv 2 \pmod{3}$). Since $3 \mid m$, $m + 1 \in (\mathbb{Z}/3m\mathbb{Z})^\times$ with $m + 1 \equiv 1 \pmod{3}$, so $\sigma_{m+1, 3m}$ maps $\{0, m, 1\}$ to $\{0, m, m+1\}$. Thus all 3C functions lie in one $G_{3m}$-orbit.
2. Suppose $3 \nmid m$. Under $\sigma_{t, 3m} \in G_{3m}$:
   - If $t \equiv 1 \pmod{3}$, $\{0, m, s\} \mapsto \{0, m, t s\}$, preserving $s + m \pmod{3}$.
   - If $t \equiv 2 \pmod{3}$, $\{0, m, s\} \mapsto \{0, 2m, t s\} \xrightarrow{+m} \{0, m, t s + m\}$, sending $(s + m) \mapsto (2s + m) + m \equiv -(s + m) \pmod{3}$.
   Thus $\mu(f) = 0$ vs $\mu(f) \neq 0$ is a $G_{3m}$-invariant. By CRT ($\gcd(3, m) = 1$), for any $s$ with $\gcd(s, m) = 1$ and either choice of $\varepsilon \in \{1, 2\}$, there exists $t \in (\mathbb{Z}/3m\mathbb{Z})^\times$ with $t \equiv s^{-1} \pmod{m}$ and $t \equiv \varepsilon \pmod{3}$, mapping $\{0, m, s\}$ to $\{0, m, s'\}$ with $s' \equiv 1 \pmod{m}$ and $\mu' \equiv \varepsilon \mu \pmod{3}$. Among the three residues $\{1, 1+m, 1+2m\} \subset \mathbb{Z}_{3m}$ congruent to $1 \pmod{m}$, since $3 \nmid m$, their sums with $m$ hit all three residues $0, 1, 2 \pmod{3}$ once each. Taking $\varepsilon = 1$ for $\mu = 0$ or $1$, and $\varepsilon = 2$ for $\mu = 2$, reduces every 3C function to the unique representative with $s' \equiv 1 \pmod{m}$ and $\mu' = 0$ (`3C-0`) or $\mu' = 1$ (`3C-1`). $\blacksquare$

**Theorem 7.2 (Determinant-Monodromy Separation of `3C-0` and `3C-1`).**
If $f, g \in C_{3m}$ ($m \ge 5$) lie in Subcase 3C and $T_f \cong T_g$ (in particular, if $f \sim_{\mathrm{EA}} g$), then $\mu(f) \equiv 0 \pmod{3} \iff \mu(g) \equiv 0 \pmod{3}$. Consequently, $f$ and $g$ lie in the same $G_{3m}$-orbit.

*Proof.* Let $A \in \mathrm{GL}(3m, \mathbb{F}_2)$ satisfy $T_g(u, x, y) = T_f(Au, Ax, Ay)$.
1. **Invariant coset decomposition:** By Corollary 6.2, $S_6(f) = \bigsqcup_{j \in \mathbb{Z}_m} (W_j \setminus \{0\})$ where $W_j = \mathrm{span}\{e_j, e_{j+m}, e_{j+2m}\}$. Two distinct vectors $u, v \in S_6(f)$ satisfy $u + v \in S_6(f)$ if and only if they belong to the same $W_j$. Since $A$ is linear and maps $S_6(g)$ onto $S_6(f)$, $A$ permutes the $m$ subspaces $\{W_j\}$: $A(W_j) = W_{\pi(j)}$ for a bijection $\pi \in S_m$.
2. **Intrinsic directed $m$-cycle:** Write $s = q m + r$ with $0 < r < m$ ($\gcd(r, m) = 1$). Every triple of $H(f)$ has two vertices in some $W_j$ and one vertex in $W_{\mathrm{nxt}_f(j)}$ where $\mathrm{nxt}_f(j) := (j + r) \bmod m$. Hence for $w \in W_k \setminus \{0\}$, the restriction $Q_w^f|_{W_j \times W_j}$ is nonzero **if and only if** $k = \mathrm{nxt}_f(j)$. Therefore $\pi$ preserves the directed $m$-cycle: $\pi(\mathrm{nxt}_g(j)) = \mathrm{nxt}_f(\pi(j))$ for all $j \in \mathbb{Z}_m$.
3. **Determinant propagation:** Identify each $W_j$ with $\mathbb{F}_2^3$ via the ordered basis $(e_j, e_{j+m}, e_{j+2m})$, and let $M_j \in \mathrm{GL}(3, \mathbb{F}_2)$ be the matrix of $A|_{W_j}: W_j \to W_{\pi(j)}$. Let $D(u, v, w) := \det_{\mathbb{F}_2}(u, v, w)$ be the standard alternating determinant form on $\mathbb{F}_2^3$ (so $D(e_k, e_{k+1}, e_{k+2}) = 1$ for $k \in \mathbb{Z}_3$), and let $\sigma \in \mathrm{GL}(3, \mathbb{F}_2)$ be the cyclic shift $\sigma(e_k) = e_{k+1 \bmod 3}$ ($\sigma^3 = I$).

   For $f$, the triple containing $\{j + k m,\; j + (k+1) m\} \subset W_j$ has third vertex $j + k m + s = \mathrm{nxt}_f(j) + (k + q + c_j \bmod 3) m \in W_{\mathrm{nxt}_f(j)}$, where $c_j := 1$ if $j + r \ge m$ and $0$ otherwise. Setting $\delta_j^{(f)} := (q + c_j - 2) \equiv (q + c_j + 1) \pmod{3}$, we have $k + q + c_j \equiv (k + 2) + \delta_j^{(f)} \pmod{3}$, so
   $$T_f(u, v, w) = D\big(u, v, \sigma^{-\delta_j^{(f)}} w\big) \qquad \forall u, v \in W_j,\; w \in W_{\mathrm{nxt}_f(j)},$$
   and analogously for $g$ with $\delta_j^{(g)}$. Since $\mathbb{F}_2^\times = \{1\}$, **every** $M \in \mathrm{GL}(3, \mathbb{F}_2)$ has $\det(M) = 1$, hence $D(Mu, Mv, Mw) = D(u, v, w)$ identically! Equating $T_g(u, v, w) = T_f(M_j u, M_j v, M_{\mathrm{nxt}_g(j)} w)$ gives
   $$D\big(u, v, \sigma^{-\delta_j^{(g)}} w\big) = D\big(M_j u, M_j v, \sigma^{-\delta_{\pi(j)}^{(f)}} M_{\mathrm{nxt}_g(j)} w\big) = D\big(u, v, M_j^{-1} \sigma^{-\delta_{\pi(j)}^{(f)}} M_{\mathrm{nxt}_g(j)} w\big).$$
   By non-degeneracy of $D$ in its third argument, this forces the exact propagation law:
   $$M_{\mathrm{nxt}_g(j)} = \sigma^{\delta_{\pi(j)}^{(f)}} M_j \sigma^{-\delta_j^{(g)}} \qquad \forall j \in \mathbb{Z}_m.$$
4. **Telescoping around the $m$-cycle:** Starting at $j = 0$ and iterating $m$ steps around the full directed $m$-cycle returns to $j = 0$ (visiting every $i \in \mathbb{Z}_m$ once in both $f$ and $g$), yielding
   $$M_0 = \sigma^{\sum_{i=0}^{m-1} \delta_i^{(f)}} M_0 \sigma^{-\sum_{i=0}^{m-1} \delta_i^{(g)}}.$$
   Now $\sum_{i=0}^{m-1} c_i = |\{i \in \{0, \dots, m-1\} : i + r \ge m\}| = r$, so
   $$\sum_{i=0}^{m-1} \delta_i^{(f)} \equiv m q + r + m = s + m \equiv \mu(f) \pmod{3},$$
   and likewise for $g$. Therefore
   $$M_0^{-1} \sigma^{\mu(f)} M_0 = \sigma^{\mu(g)}.$$
   Since $\sigma$ has order $3$ ($\sigma \neq I, \sigma^2 \neq I$), we obtain $\mu(f) \equiv 0 \pmod{3} \iff \sigma^{\mu(f)} = I \iff \sigma^{\mu(g)} = I \iff \mu(g) \equiv 0 \pmod{3}$. By Lemma 7.1, $f$ and $g$ lie in the same $G_{3m}$-orbit! $\blacksquare$

*(Remark: This identity also explains the exact $\mathrm{GL}(3, \mathbb{F}_2)$ automorphism counts confirmed in `verify.py` Suite 6: `3C-0` admits all $|\mathrm{GL}(3, \mathbb{F}_2)| = 168$ choices of $M_0$ as EA-automorphisms, `3C-1` admits only $|C_{\mathrm{GL}(3, \mathbb{F}_2)}(\sigma)| = 3$, and cross-orbit EA-maps between `3C-0` and `3C-1` number $0$.)*

### Completion of the Main Theorem

Let $f, g \in C_n$ ($n \ge 3$) satisfy $T_f \cong T_g$ (in particular, $f \sim_{\mathrm{EA}} g$ by Lemma 1.1(2)).
- If $\mathrm{rad}(T_f) \neq \{0\}$, Lemma 2.1 forces $4 \mid n$ and $f = g = f_{(n/4, n/4, n/2)}$.
- Otherwise $\mathrm{rad}(T_f) = \mathrm{rad}(T_g) = \{0\}$. By Corollary 2.4(1), $d_f = d_g = d$, $n'_f = n'_g = n' = n/d \neq 4$, and the primitive blocks satisfy $T_{f_1} \cong T_{g_1}$ on $V_{n'}$.
- If $3 \le n' \le 13$, §3 (`verify.py` Suite 2) proves $f_1, g_1$ lie in the same $G_{n'}$-orbit.
- If $n' \ge 14$, Proposition 4.1 and Corollary 6.2 separate Cases 1, 2, 3 via the $T$-invariant $r_{\min} \in \{2, 4, 6\}$; Cases 1 and 2 each form a single $G_{n'}$-orbit, and within Case 3, Corollary 6.2 + §7 prove $f_1, g_1$ lie in the same $G_{n'}$-orbit.
- Finally, Corollary 2.4(2) (CRT unit lifting) lifts the $G_{n'}$-equivalence between $f_1$ and $g_1$ to a $G_n$-equivalence $\sigma_{t, n}(g) = f$. $\blacksquare$

---

## §8. Summary of Mechanical Verification (`verify.py`)

All finite computations used in the proof (as well as independent cross-checks of analytic lemmas) are certified by the self-contained, pure-stdlib, zero-float script [verify.py](verify.py), executed with:

```bash
.venv/bin/python -B -W error -u targets/cusick-1007.1938-cubic-mrs-affine/verify.py
```

| Suite | Scope Verified | Result |
|---:|:---|:---|
| **Suite 1** | Radical across all 1,524 primitive blocks ($3 \le n' \le 40$); exact centroid $\mathcal{C}(T_f)$ across all 39 primitive orbits ($3 \le n' \le 16$, incl. idempotent test at $n'=6$) | **PASS** (unique radical at $n'=4$; zero nontrivial idempotents) |
| **Suite 2** | Exhaustive rank spectrum over all $2^{n'}-1$ nonzero vectors for all 25 primitive $G_{n'}$-orbits ($3 \le n' \le 13$) | **PASS** (all 25 orbits pairwise separated) |
| **Suite 3** | Case 1 & 2 single orbits ($n' \le 50, 25$); $S_3$ symmetry $\tau_\pi$ of $M_r$; Case 3-I ($\mathbb{Z}^2$, unique lex-smaller killer $(-2,-1)$, all 7 subsets $\mathrm{rk} \ge 8$) | **PASS** |
| **Suite 4** | **Case 3-II:** All 45 cylinders (35 Type A incl. non-coprime + 10 Type B) via $\det(Q[T_0,T_0]) = 1$ + Schur complement | **PASS** (only `TypeA(1,2)` [3B] and `TypeB(3)` [3C]) |
| **Suite 5** | **Case 3-III:** All **942** small-torus orbits ($14 \le n' \le 144$, $\lambda_1, \lambda_2 \le 12$) via Branch 1 (Schur complement) + Branch 2 (unconditional coset closure $D_\cap$, $\max g = 6$) | **PASS** (0 unexpected hits, 0 missed hits) |
| **Suite 6** | Case 3A $C_6$-neighborhood (336 orbits, $14 \le n' \le 60$); Case 3C orbit counts, $\mu = (s+m)\bmod 3$, and exhaustive 168-matrix $\mathrm{GL}(3, \mathbb{F}_2)$ propagation ($m = 5..10$); CRT unit lifting (350 lifts) | **PASS** |
| **Suite 7** | Self-AST audit of `verify.py` (stdlib-only imports `ast, math, pathlib, sys`, zero `float`, zero `ast.Div`, zero negative exponents) | **PASS** |
