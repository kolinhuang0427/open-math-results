# Proof — Rationality, Cyclotomic Denominators, and Non-D-Finiteness of the Anisotropic Generating Function of PSP-Polyominoes (`brlek-ejc1041-psp-non-dfinite`)

**Target:** Srečko Brlek, Andrea Frosini, Simone Rinaldi, and Laurent Vuillon, *Tilings by translation: enumeration by a rational language approach*, *The Electronic Journal of Combinatorics* **13**(1) (2006), #R15 (`doi:10.37236/1041`, `ejc:v13i1r15`), Section 3.3, p. 15.

**Exact Conjectures (Section 3.3, p. 15):**
Let $q_{m, k}$ be the number of pseudo-square parallelogram polyominoes (psp-polyominoes) with $m$ rows and $k$ columns, let $H_k(x) := \sum_{m \ge 1} q_{m, k} x^m$, let
$$q(x, y) := \sum_{m, k \ge 1} q_{m, k} x^m y^k = \sum_{k \ge 1} H_k(x) y^k,$$
and let $\Psi_k(x)$ denote the $k$-th cyclotomic polynomial.

> **Conjecture 1.** *The anisotropic generating function of psp polyominoes is not D-finite.*
>
> **Conjecture 2.** *$H_k(x)$ is a rational generating function, and its denominator contains a factor $\Psi_k(x)$ which does not cancel with the numerator.*

**Answer:** **YES to both Conjecture 2 and Conjecture 1** — unconditionally, for **every** integer $k \ge 1$! (In fact, we compute the exact Galois-trace residue at every primitive $k$-th root of unity $\zeta_k := e^{2\pi i / k}$:
$$\lim_{x \to \zeta_k} (1 - x^k)\, H_k(x) = (-1)^{k-1}\, \mathrm{Tr}_{\mathbb{Q}(\zeta_k)/\mathbb{Q}}\!\left(\frac{1}{(1 - \zeta_k)^{k-1}}\right) \in \mathbb{Q} \setminus \{0\} \qquad \forall k \ge 2,$$
and prove directly — without relying on Rechnitzer (2003) — that $q(x, y)$ satisfies no nontrivial linear ODE in $y$ over $\mathbb{C}[x, y]$, hence is not D-finite under either the univariate-in-$y$ or full bivariate Lipshitz definition; by symmetry $q(x, y) = q(y, x)$, it is not D-finite in $x$ either.)

---

## Main Theorem

**Theorem 1.**
1. **(Conjecture 2):** For every integer $k \ge 1$, the generating function $H_k(x) = \sum_{m \ge 1} q_{m, k} x^m$ belongs to $\mathbb{Q}(x)$, and the $k$-th cyclotomic polynomial $\Psi_k(x)$ divides the denominator of $H_k(x)$ in lowest terms. More precisely, $H_1(x) = \frac{x}{1 - x}$, and for every $k \ge 2$, $H_k(x)$ has a **simple pole** at $\zeta_k = e^{2\pi i / k}$ with
   $$\lim_{x \to \zeta_k} (1 - x^k)\, H_k(x) = (-1)^{k-1} \sum_{\substack{1 \le g \le k - 1 \\ \gcd(g, k) = 1}} \frac{1}{(1 - \zeta_k^g)^{k-1}} = (-1)^{k-1}\, \mathrm{Tr}_{\mathbb{Q}(\zeta_k)/\mathbb{Q}}\!\left(\frac{1}{(1 - \zeta_k)^{k-1}}\right) \ne 0.$$
2. **(Conjecture 1):** The anisotropic generating function $q(x, y) = \sum_{k \ge 1} H_k(x) y^k$ satisfies no nontrivial linear differential equation $\sum_{j=0}^d p_j(x, y) \frac{\partial^j}{\partial y^j} q(x, y) = 0$ with $p_j \in \mathbb{C}[x, y]$ and $p_d \ne 0$. In particular, $q(x, y)$ is **not D-finite** (in either the univariate-in-$y$ or full bivariate sense, and by $q(x, y) = q(y, x)$ not in $x$ either).

*(Remark: For $k = 1, \dots, 6$, the exact values of $\lim_{x \to \zeta_k}(1 - x^k) H_k(x)$ are $1, -\frac{1}{2}, \frac{1}{3}, \frac{1}{2}, -\frac{4}{5}, -1$.)*

---

## Proof

Throughout, write $\mathbf{1} := (1, 1, \dots, 1) \in \mathbb{Z}^k$, and for $x \in \mathbb{C}$ and $c \in \mathbb{Z}^k$ write $\mathbf{1} \cdot c = \sum_{i=0}^{k-1} c_i$.

### Lemma 1 (Exact Bijection with Rotation-Dominated Integer Vectors)

Fix an integer $k \ge 2$. For each $g \in \{1, \dots, k - 1\}$, define the $(k - 1) \times k$ matrix $M^{(g)}$ (rows indexed by $t \in \{1, \dots, k - 1\}$, columns by $i \in \{0, \dots, k - 1\}$) via
$$\bigl(M^{(g)} c\bigr)_t := \sum_{j=0}^{t-1} \bigl(c_j - c_{(j + g) \bmod k}\bigr).$$
Define the rational polyhedral cone and its strictly dominated lattice points:
$$K_g := \bigl\{c \in \mathbb{R}^k : c \ge 0,\; M^{(g)} c \ge 0\bigr\}, \qquad K_g^\circ := \bigl\{c \in \mathbb{Z}_{\ge 0}^k : M^{(g)} c \ge \mathbf{1}\bigr\},$$
and let $f_g(x) := \sum_{c \in K_g^\circ} x^{\mathbf{1} \cdot c}$. Then $H_k(x) = \sum_{g=1}^{k-1} f_g(x)$ (and for $k = 1$, $H_1(x) = \frac{x}{1 - x}$).

**Proof.**
By definition, a psp-polyomino with $m$ rows and $k$ columns is uniquely determined by its upper path $U$ and lower path $L$ over $\{0, 1\}$ (east $= 0$, north $= 1$) from $(0, 0)$ to $(k, m)$ that meet only at their endpoints and admit a factorization $U = XY$, $L = YX$ with $X \in 1\{0, 1\}^*1 \cup \{1\}$ and $Y \in 0\{0, 1\}^*0 \cup \{0\}$.

*Uniqueness of $(X, Y)$:* Suppose $U = XY = X'Y'$ and $L = YX = Y'X'$ with $X, X' \in 1\{0, 1\}^*1 \cup \{1\}$ and $Y, Y' \in 0\{0, 1\}^*0 \cup \{0\}$. If $|X| = |X'|$, then $X = X'$ and $Y = Y'$. Otherwise assume without loss of generality that $|X| < |X'|$, and write $X' = X Z$ and $Y = Z Y'$ for a nonempty word $Z$. Then
$$Z (Y' X) = Z Y' X = Y X = Y' X' = Y' X Z = (Y' X) Z.$$
Since the two nonempty words $Z$ and $Y'X$ commute, they are positive integer powers of a common primitive word $W$: write $Z = W^a$ and $Y'X = W^b$ with $a, b \ge 1$. Then $L = (Y'X)Z = W^{a+b}$. Since $Y'$ is a prefix of $Y'X = W^b$, write $Y' = W^c W_1$ ($0 \le c \le b - 1$) and $W = W_1 W_2$ (with $W_1$ possibly empty and $W_2$ nonempty), so $X = W_2 W^{b - c - 1}$. Hence
$$U = X Z Y' = W_2 W^{b - c - 1} W^a W^c W_1 = W_2 (W_1 W_2)^{a + b - 1} W_1 = (W_2 W_1)^{a + b}.$$
Because $W_1 W_2$ and $W_2 W_1$ contain the same numbers $|W|_0$ of `0`s and $|W|_1$ of `1`s, both $U$ and $L$ pass through the lattice point $(a|W|_0, a|W|_1)$. Moreover, $Z = W^a$ starts with `0` (as a prefix of $Y$) and ends with `1` (as a suffix of $X'$), so $|W|_0 \ge 1$ and $|W|_1 \ge 1$. Since $a, b \ge 1$, we have $0 < a|W|_0 < (a + b)|W|_0 = k$, contradicting that $U$ and $L$ meet only at $(0, 0)$ and $(k, m)$.

*Encoding as $(g, c)$:* For $k = 1$, we must have $X = 1^m$ ($m \ge 1$) and $Y = 0$, giving $H_1(x) = \sum_{m \ge 1} x^m = \frac{x}{1 - x}$. For $k \ge 2$, let $r := |X|_0 \ge 0$ and $s := |Y|_0 \ge 1$, so $r + s = k$, and set $g := r + 1 \in \{1, \dots, k\}$. Write uniquely
$$X = 1^{c_0} 0 1^{c_1} 0 \cdots 0 1^{c_r}, \qquad Y = 0 1^{c_{r+1}} 0 1^{c_{r+2}} 0 \cdots 0 1^{c_{k-1}} 0,$$
with $c_0, c_r \ge 1$ and all other $c_i \ge 0$. Then $m = |X|_1 + |Y|_1 = \mathbf{1} \cdot c$, and
$$U = XY = 1^{c_0} 0 1^{c_1} 0 \cdots 0 1^{c_{k-1}} 0, \qquad L = YX = 0 1^{c_g} 0 1^{c_{g+1}} 0 \cdots 0 1^{c_{k-1}} 0 1^{c_0} 0 \cdots 0 1^{c_{g-1}}$$
(with indices modulo $k$ when $g = k$, i.e., $Y = 0$). For each vertical line $x = t$ ($1 \le t \le k - 1$), the monotone path $U$ enters $x = t$ at height $y_U^{\mathrm{lo}}(t) = \sum_{j=0}^{t-1} c_j$ (after its $t$-th `0`), while $L$ leaves $x = t$ at height $y_L^{\mathrm{hi}}(t) = \sum_{j=0}^{t-1} c_{(j+g)\bmod k}$ (before its $(t+1)$-th `0`). Since $U$ starts with $1^{c_0}$ ($c_0 \ge 1$) while $L$ starts with $0$, and $U$ ends with $0$ while $L$ ends with $1^{c_r}$ ($c_r \ge 1$), the two paths meet only at $(0, 0)$ and $(k, m)$ if and only if $y_U^{\mathrm{lo}}(t) > y_L^{\mathrm{hi}}(t)$ for every $t = 1, \dots, k - 1$, i.e., $M^{(g)} c \ge \mathbf{1}$. (Indeed, if $M^{(g)} c \ge \mathbf{1}$, then on each open horizontal strip $x \in (t, t+1)$, $U$ stays at height $y_U^{\mathrm{hi}}(t) \ge y_U^{\mathrm{lo}}(t) > y_L^{\mathrm{hi}}(t)$ for $t \ge 1$ and $c_0 \ge 1 > 0$ for $t = 0$, strictly above $L$'s height $y_L^{\mathrm{hi}}(t)$; conversely, if $y_U^{\mathrm{lo}}(t) \le y_L^{\mathrm{hi}}(t)$ for some $t$, taking the least such $t$ gives $y_L^{\mathrm{lo}}(t) < y_U^{\mathrm{lo}}(t) \le y_L^{\mathrm{hi}}(t)$ — using $y_L^{\mathrm{lo}}(1) = 0 < c_0 = y_U^{\mathrm{lo}}(1)$ for $t = 1$, and $y_L^{\mathrm{lo}}(t) = y_L^{\mathrm{hi}}(t-1) < y_U^{\mathrm{lo}}(t-1) \le y_U^{\mathrm{lo}}(t)$ for $t \ge 2$ — so both paths contain the interior lattice point $(t, y_U^{\mathrm{lo}}(t))$.)

Finally, for any $c \in \mathbb{Z}_{\ge 0}^k$ satisfying $M^{(g)} c \ge \mathbf{1}$:
- $t = 1$ gives $c_0 - c_{g \bmod k} \ge 1$, which rules out $g = k$ (since $c_0 - c_0 = 0$) and automatically forces $c_0 \ge 1$ for $1 \le g \le k - 1$;
- $t = k - 1$ gives $0 = \sum_{j=0}^{k-1} (c_j - c_{(j+g)\bmod k}) = (M^{(g)} c)_{k-1} + c_{k-1} - c_{g-1}$, so $c_r = c_{g-1} = c_{k-1} + (M^{(g)} c)_{k-1} \ge 1$ automatically.

Thus $(X, Y) \mapsto (g, c)$ is a bijection onto $\bigsqcup_{g=1}^{k-1} K_g^\circ$ preserving $m = \mathbf{1} \cdot c$, so $H_k(x) = \sum_{g=1}^{k-1} f_g(x)$. $\blacksquare$

---

### Lemma 2 (Total Unimodularity and $\{0, 1\}$-Extreme Rays of $K_g$)

For every $k \ge 2$ and every $g \in \{1, \dots, k - 1\}$:
1. The $(2k - 1) \times k$ matrix $A^{(g)} := \binom{M^{(g)}}{I_k}$ is **totally unimodular** (every square submatrix has determinant in $\{-1, 0, +1\}$).
2. Every primitive integer extreme ray generator $w \in \mathbb{Z}_{\ge 0}^k \setminus \{0\}$ of $K_g$ satisfies $w \in \{0, 1\}^k \setminus \{0\}$.
3. If $\gcd(g, k) > 1$, then $\mathbf{1}$ is **not** an extreme ray of $K_g$, so every extreme ray $w$ of $K_g$ satisfies $1 \le \mathbf{1} \cdot w \le k - 1$.
4. If $\gcd(g, k) = 1$, then $\ker M^{(g)} = \mathbb{R}\mathbf{1}$, so $\mathbf{1}$ is an extreme ray of $K_g$, and every other extreme ray $w$ of $K_g$ satisfies $1 \le \mathbf{1} \cdot w \le k - 1$ and $M^{(g)} w \ne 0$ (hence $\sum_{t=1}^{k-1} (M^{(g)} w)_t \ge 1$).

**Proof.**
(1) First show that $M^{(g)}$ is totally unimodular. Let $B$ be any $r \times r$ submatrix of $M^{(g)}$ ($1 \le r \le k - 1$) using rows $1 \le t_1 < t_2 < \dots < t_r \le k - 1$ and columns $C \subseteq \{0, \dots, k - 1\}$, $|C| = r$. Set $t_0 := 0$ and replace row $m$ of $B$ by (row $m$) $-$ (row $m - 1$) for $m = r, r - 1, \dots, 2$, producing a matrix $\widetilde{B}$ with $\det \widetilde{B} = \det B$. Partition $\{0, \dots, k - 1\}$ into the $r + 1$ disjoint sets $J_m := \{t_{m-1}, \dots, t_m - 1\}$ ($1 \le m \le r$) and $J_{r+1} := \{t_r, \dots, k - 1\}$. For every $m \in \{1, \dots, r\}$ and $i \in C$:
$$\widetilde{B}_{m, i} = \sum_{j = t_{m-1}}^{t_m - 1} \bigl(\mathbf{1}[j = i] - \mathbf{1}[(j + g) \bmod k = i]\bigr) = \mathbf{1}[i \in J_m] - \mathbf{1}[(i - g) \bmod k \in J_m].$$
Hence each column of $\widetilde{B}$ either is identically zero (if $i$ and $(i - g)\bmod k$ lie in the same $J_a$, or both lie in $J_{r+1}$), has a single nonzero entry in $\{-1, +1\}$ (if one lies in $J_{r+1}$ and the other in $J_m$ with $m \le r$), or has exactly two nonzero entries, one $+1$ and one $-1$ (if they lie in distinct $J_a, J_b$ with $a, b \le r$). Any $r \times r$ matrix with this column property has determinant in $\{-1, 0, +1\}$ by induction on $r$: for $r = 1$ this is immediate; for $r \ge 2$, if a column is zero then $\det = 0$, if every column has both $+1$ and $-1$ then the sum of all rows is $0$ so $\det = 0$, and otherwise cofactor-expanding along a column with a single $\pm 1$ reduces to an $(r - 1) \times (r - 1)$ matrix retaining the same column property.

To extend to $A^{(g)} = \binom{M^{(g)}}{I_k}$, cofactor-expand any square submatrix of $A^{(g)}$ along every row taken from $I_k$ (each has at most one nonzero entry, equal to $1$); this leaves $\pm$ the determinant of a smaller square submatrix of $M^{(g)}$ (or $0$ or $\pm 1$), hence in $\{-1, 0, +1\}$.

(2) Let $w \in \mathbb{Z}_{\ge 0}^k \setminus \{0\}$ be a primitive integer generator ($\gcd(w_0, \dots, w_{k-1}) = 1$) of an extreme ray of $K_g = \{c \in \mathbb{R}^k : A^{(g)} c \ge 0\}$. Since the ray is $1$-dimensional, there is a $(k - 1) \times k$ submatrix $B$ of $A^{(g)}$ of rank $k - 1$ such that $B w = 0$. Pick any index $j \in \{0, \dots, k - 1\}$ with $w_j > 0$, and form the $k \times k$ matrix $\widehat{B} := \binom{B}{e_j^T}$ (a $k \times k$ submatrix of $A^{(g)}$; note if $e_j^T$ were already a row of $B$, we would have $w_j = 0$, contradiction). If $\widehat{B} v = 0$, then $v \in \ker B = \mathbb{R} w$, so $v = \lambda w$, and $0 = e_j^T v = \lambda w_j$ forces $\lambda = 0$ and $v = 0$. Thus $\widehat{B}$ is invertible, so by (1), $\det \widehat{B} \in \{-1, +1\}$. Therefore $w^* := \widehat{B}^{-1} e_k \in \mathbb{Z}^k$ satisfies $B w^* = 0$ and $w^*_j = 1$. Since $\ker B = \mathbb{R} w$, we have $w^* = \frac{1}{w_j} w \in \mathbb{Z}^k$, so $w_j$ divides every coordinate of $w$. Since $\gcd(w_0, \dots, w_{k-1}) = 1$ and $w_j > 0$, this forces $w_j = 1$. As $j$ was arbitrary with $w_j > 0$, $w \in \{0, 1\}^k \setminus \{0\}$.

(3) If $d := \gcd(g, k) > 1$, define for each $a \in \{0, \dots, d - 1\}$ the vector $\mathbf{e}^{(a)} \in \{0, 1\}^k \setminus \{0\}$ by $\mathbf{e}^{(a)}_i := \mathbf{1}[i \equiv a \pmod d]$. Since $d \mid g$ and $d \mid k$, we have $(j + g) \bmod k \equiv j \pmod d$ for all $j$, so $M^{(g)} \mathbf{e}^{(a)} = 0$ and hence $\mathbf{e}^{(a)} \in K_g$. Since $\mathbf{1} = \sum_{a=0}^{d-1} \mathbf{e}^{(a)}$ with $d \ge 2$ and pairwise distinct nonzero summands, $\mathbf{1}$ is not an extreme ray of $K_g$. By (2), every extreme ray $w$ of $K_g$ lies in $\{0, 1\}^k \setminus \{0, \mathbf{1}\}$, so $1 \le \mathbf{1} \cdot w \le k - 1$.

(4) Notice $M^{(g)} c = 0 \iff c_j - c_{(j+g)\bmod k} = 0$ for all $j \in \{0, \dots, k - 1\}$ (taking consecutive differences of $(M^{(g)} c)_t = 0$ for $t = 1, \dots, k - 1$, and noting $\sum_{j=0}^{k-1}(c_j - c_{(j+g)\bmod k}) = 0$ gives the $k$-th relation). When $\gcd(g, k) = 1$, the map $j \mapsto (j + g) \bmod k$ is a single $k$-cycle, so $M^{(g)} c = 0 \iff c_0 = c_1 = \dots = c_{k-1}$, i.e., $\ker M^{(g)} = \mathbb{R}\mathbf{1}$. Hence $\mathbf{1}$ is an extreme ray of $K_g$, and any other primitive extreme ray $w$ lies in $\{0, 1\}^k \setminus \{0, \mathbf{1}\}$ (giving $1 \le \mathbf{1} \cdot w \le k - 1$) and satisfies $M^{(g)} w \ne 0$; since $M^{(g)} w \ge 0$, we have $\sum_{t=1}^{k-1} (M^{(g)} w)_t \ge 1$. $\blacksquare$

---

### Lemma 3 (Simplicial Cone Rationality and Multivariate Boundary Series)

Fix $k \ge 2$ and $g \in \{1, \dots, k - 1\}$. Write $u_t(c) := (M^{(g)} c)_t$ and consider the multivariate power series (with $y = (y_1, \dots, y_{k-1})$):
$$F_g(x; y) := \sum_{c \in K_g^\circ} x^{\mathbf{1}\cdot c} \prod_{t=1}^{k-1} y_t^{u_t(c) - 1}, \qquad S_g(x; y) := (1 - x^k) F_g(x; y) = \sum_{\substack{c \in K_g^\circ \\ \min_i c_i = 0}} x^{\mathbf{1}\cdot c} \prod_{t=1}^{k-1} y_t^{u_t(c) - 1}.$$
1. For any face $F$ of $K_g$, the series $\Phi_F(x; y) := \sum_{c \in F \cap K_g^\circ} x^{\mathbf{1}\cdot c} \prod_{t=1}^{k-1} y_t^{u_t(c) - 1}$ represents a rational function in $\mathbb{Q}(x, y)$ whose denominator divides a finite product of factors
   $$1 - x^{\mathbf{1}\cdot w} \prod_{t=1}^{k-1} y_t^{u_t(w)},$$
   where $w$ ranges over the primitive integer extreme rays of $F$, with each term of the finite sum containing any given ray factor at most once (multiplicity $\le 1$ per summand). Moreover, the series converges absolutely to this rational function whenever $\bigl|x^{\mathbf{1}\cdot w} \prod_{t=1}^{k-1} y_t^{u_t(w)}\bigr| < 1$ for every extreme ray $w$ of $F$.
2. In particular, $f_g(x) = F_g(x; 1, \dots, 1) \in \mathbb{Q}(x)$ is rational.
   - If $\gcd(g, k) > 1$, then $f_g(x)$ is **holomorphic at $\zeta_k$** (so $\lim_{x \to \zeta_k}(1 - x^k) f_g(x) = 0$).
   - If $\gcd(g, k) = 1$, then $f_g(x)$ has **at most a simple pole at $\zeta_k$**, and $S_g(x; y) \in \mathbb{Q}(x, y)$ is holomorphic at $(\zeta_k; 1, \dots, 1)$ and satisfies
     $$\lim_{x \to \zeta_k} (1 - x^k) f_g(x) = S_g(\zeta_k; 1, \dots, 1) = \lim_{\rho \to 1^-} S_g(\zeta_k; \rho, \dots, \rho).$$

**Proof.**
(1) If $F = \{0\}$, then $F \cap K_g^\circ = \emptyset$ and $\Phi_F = 0$. Otherwise, since $F \subseteq K_g \subseteq \mathbb{R}_{\ge 0}^k$, its cross-section $P_F := F \cap \{c \in \mathbb{R}^k : \mathbf{1}\cdot c = 1\}$ is a bounded convex polytope whose vertices are precisely $w / (\mathbf{1}\cdot w)$ as $w$ ranges over the primitive extreme rays of $F$. Triangulate $P_F$ into finitely many closed simplices $\Delta_1, \dots, \Delta_L$ using only vertices of $P_F$ (standard pulling triangulation: induct on $\dim P_F$, fix a vertex $v$, triangulate all facets not containing $v$ consistently along a global vertex ordering, and form pyramids from $v$). Any nonempty intersection $\Delta_T := \bigcap_{\ell \in T} \Delta_\ell$ ($T \subseteq [L]$) is a closed simplex whose vertices are vertices of $P_F$, so $\sigma_T := \mathrm{cone}(\Delta_T)$ is a closed simplicial cone generated by linearly independent primitive extreme rays $w^{(1)}, \dots, w^{(p)}$ of $F$ ($p \le k$). By inclusion-exclusion, $\Phi_F = \sum_{\emptyset \ne T \subseteq [L],\, \Delta_T \ne \emptyset} (-1)^{|T|-1} \Phi_{\sigma_T}$.

Fix one such simplicial cone $\sigma = \mathrm{cone}(w^{(1)}, \dots, w^{(p)})$. Every lattice point $c \in \sigma \cap \mathbb{Z}^k$ decomposes **uniquely** as $c = \gamma + \sum_{a=1}^p n_a w^{(a)}$ with $n \in \mathbb{Z}_{\ge 0}^p$ and $\gamma$ in the finite fundamental parallelepiped
$$\Pi(\sigma) := \Bigl\{\sum_{a=1}^p \mu_a w^{(a)} \in \mathbb{Z}^k : 0 \le \mu_a < 1 \text{ for all } 1 \le a \le p\Bigr\}.$$
For each $\gamma \in \Pi(\sigma)$, since $u_t(w^{(a)}) \ge 0$ for all $t, a$, the set
$$U_\gamma := \Bigl\{n \in \mathbb{Z}_{\ge 0}^p : u_t(\gamma) + \sum_{a=1}^p n_a u_t(w^{(a)}) \ge 1 \text{ for all } 1 \le t \le k - 1\Bigr\}$$
is upward-closed in $\mathbb{Z}_{\ge 0}^p$ (note $c \ge 0$ automatically since $\sigma \subseteq K_g \subseteq \mathbb{R}_{\ge 0}^k$). By Dickson's Lemma, $U_\gamma$ has finitely many minimal elements $m^{(1)}, \dots, m^{(s_\gamma)}$, so $U_\gamma = \bigcup_{q=1}^{s_\gamma} (m^{(q)} + \mathbb{Z}_{\ge 0}^p)$. Setting $z_a := x^{\mathbf{1}\cdot w^{(a)}} \prod_{t=1}^{k-1} y_t^{u_t(w^{(a)})}$ and $(m_R)_a := \max_{q \in R} m^{(q)}_a$ for $\emptyset \ne R \subseteq [s_\gamma]$ (note $m_R \in U_\gamma$, so $\gamma + \sum_a (m_R)_a w^{(a)} \in K_g^\circ$ and hence all exponents of $x, y_t$ in the numerator are nonnegative integers!), inclusion-exclusion gives
$$\sum_{\substack{c \in \sigma \cap K_g^\circ \\ c \equiv \gamma \bmod \sum \mathbb{Z} w^{(a)}}} x^{\mathbf{1}\cdot c} \prod_{t=1}^{k-1} y_t^{u_t(c) - 1} = \sum_{\emptyset \ne R \subseteq [s_\gamma]} (-1)^{|R|-1} \frac{x^{\mathbf{1}\cdot \gamma + \sum_a (m_R)_a (\mathbf{1}\cdot w^{(a)})} \prod_{t=1}^{k-1} y_t^{u_t(\gamma) + \sum_a (m_R)_a u_t(w^{(a)}) - 1}}{\prod_{a=1}^p (1 - z_a)},$$
valid both as an identity of formal power series and as an absolutely convergent sum whenever $|z_a| < 1$ for all $1 \le a \le p$. Summing over the finite sets $\Pi(\sigma)$ and $T$ establishes (1) (and since $F = \bigcup_{\ell=1}^L \mathrm{cone}(\Delta_\ell)$ is a finite union of cones whose series each converge absolutely when $|x^{\mathbf{1}\cdot w} \prod_t y_t^{u_t(w)}| < 1$ for all extreme rays $w$ of $F$, the series $\Phi_F$ itself converges absolutely there).

(2) First note that $c \mapsto c + \mathbf{1}$ shifts $\mathbf{1}\cdot c$ by $+k$ and preserves every $u_t(c)$, giving the exact identity of formal power series
$$(1 - x^k) F_g(x; y) = \sum_{\substack{c \in K_g^\circ \\ \min_i c_i = 0}} x^{\mathbf{1}\cdot c} \prod_{t=1}^{k-1} y_t^{u_t(c) - 1} = S_g(x; y).$$
The boundary $\{c \in K_g : \min_i c_i = 0\}$ is the union $\bigcup_{j=0}^{k-1} F_j$ of the proper faces $F_j := K_g \cap \{c_j = 0\}$. For every nonempty $J \subseteq \{0, \dots, k - 1\}$, $F_J := \bigcap_{j \in J} F_j = K_g \cap \{c_j = 0 \;\forall j \in J\}$ is a face of $K_g$ whose extreme rays are those extreme rays of $K_g$ vanishing on $J$ — hence **none** equals $\mathbf{1}$. By inclusion-exclusion,
$$S_g(x; y) = \sum_{\emptyset \ne J \subseteq \{0, \dots, k-1\}} (-1)^{|J|-1} \Phi_{F_J}(x; y).$$
Now set $y = (1, \dots, 1)$: by (1) applied to $F = K_g$, $f_g(x) = \Phi_{K_g}(x; 1, \dots, 1) \in \mathbb{Q}(x)$ (converging for $|x| < 1$ since $\mathbf{1}\cdot w \ge 1$ for all extreme rays $w$).
- If $\gcd(g, k) > 1$, by Lemma 2(3) every extreme ray $w$ of $K_g$ satisfies $1 \le \mathbf{1}\cdot w \le k - 1$, so $1 - \zeta_k^{\mathbf{1}\cdot w} \ne 0$ for every denominator factor of $f_g(x)$. Thus $f_g(x)$ is holomorphic at $\zeta_k$, and $\lim_{x \to \zeta_k}(1 - x^k) f_g(x) = 0$.
- If $\gcd(g, k) = 1$, by Lemma 2(4) every extreme ray $w$ of every $F_J$ satisfies $1 \le \mathbf{1}\cdot w \le k - 1$ **and** $\sum_{t=1}^{k-1} u_t(w) \ge 1$. Therefore:
  - In every denominator factor $1 - x^{\mathbf{1}\cdot w} \prod_{t=1}^{k-1} y_t^{u_t(w)}$ of every $\Phi_{F_J}(x; y)$, evaluating at $(x; y) = (\zeta_k; 1, \dots, 1)$ yields $1 - \zeta_k^{\mathbf{1}\cdot w} \ne 0$. Hence $S_g(x; y)$ is holomorphic (and in particular continuous) in an open neighborhood of $(\zeta_k; 1, \dots, 1) \in \mathbb{C}^k$!
  - Since $(1 - x^k) f_g(x)$ and $S_g(x; 1, \dots, 1)$ are rational functions agreeing on $\{|x| < 1\}$, they are identical in $\mathbb{Q}(x)$, so $\lim_{x \to \zeta_k} (1 - x^k) f_g(x) = S_g(\zeta_k; 1, \dots, 1)$ (showing in particular that $f_g$ has at most a simple pole at $\zeta_k$).
  - For every $\rho \in (0, 1)$, setting $(x; y) = (\zeta_k; \rho, \dots, \rho)$ gives $\bigl|\zeta_k^{\mathbf{1}\cdot w} \prod_{t=1}^{k-1} \rho^{u_t(w)}\bigr| = \rho^{\sum_t u_t(w)} \le \rho < 1$ for every extreme ray $w$ of every $F_J$, so by (1) the series defining $S_g(\zeta_k; \rho, \dots, \rho)$ converges **absolutely** to the rational function value $S_g(\zeta_k; \rho, \dots, \rho)$. By continuity of $S_g$ at $(\zeta_k; 1, \dots, 1)$, $S_g(\zeta_k; 1, \dots, 1) = \lim_{\rho \to 1^-} S_g(\zeta_k; \rho, \dots, \rho)$. $\blacksquare$

---

### Lemma 4 (Exact Galois-Trace Residue at $\zeta_k$)

For every $k \ge 2$ and every $g \in \{1, \dots, k - 1\}$ with $\gcd(g, k) = 1$, let $g^{-1} \in \{1, \dots, k - 1\}$ be the unique inverse of $g$ modulo $k$. Then
$$\lim_{x \to \zeta_k} (1 - x^k)\, f_g(x) = \frac{(-1)^{k-1}}{\bigl(1 - \zeta_k^{g^{-1}}\bigr)^{k-1}}.$$
Consequently,
$$\lim_{x \to \zeta_k} (1 - x^k)\, H_k(x) = (-1)^{k-1} \sum_{\substack{1 \le g \le k - 1 \\ \gcd(g, k) = 1}} \frac{1}{(1 - \zeta_k^g)^{k-1}} = (-1)^{k-1}\, \mathrm{Tr}_{\mathbb{Q}(\zeta_k)/\mathbb{Q}}\!\left(\frac{1}{(1 - \zeta_k)^{k-1}}\right).$$

**Proof.**
Define the map $\Theta : \{c \in K_g^\circ : \min_i c_i = 0\} \to \mathbb{Z}_{\ge 0}^{k-1}$ by $\Theta(c) := (u_1(c) - 1, \dots, u_{k-1}(c) - 1)$. We show $\Theta$ is a bijection and compute $\mathbf{1}\cdot c \bmod k$.

For any $v = (v_1, \dots, v_{k-1}) \in \mathbb{Z}_{\ge 0}^{k-1}$, augment $v$ by setting $v_0 := -1$ and $v_k := -1$. For any $c \in \mathbb{Z}^k$ with $u_t(c) - 1 = v_t$ ($1 \le t \le k - 1$), taking consecutive differences yields
$$c_{t-1} - c_{(t - 1 + g) \bmod k} = v_t - v_{t-1} \qquad (1 \le t \le k),$$
where for $t = k$ we used $v_k - v_{k-1} = -u_{k-1}(c) = c_{k-1} - c_{g-1}$ (from $\sum_{j=0}^{k-1}(c_j - c_{(j+g)\bmod k}) = 0$). Since $\gcd(g, k) = 1$, set $i_j := j g \bmod k$ for $0 \le j \le k - 1$ (a bijection on $\{0, \dots, k - 1\}$ with $i_0 = 0$) and write $z_j := c_{i_j}$ (with $z_k := z_0$). Then
$$z_j - z_{j+1} = v_{i_j + 1} - v_{i_j} \qquad (0 \le j \le k - 1).$$
Defining $d_j(v) := \sum_{\ell=0}^{j-1} (v_{i_\ell + 1} - v_{i_\ell})$ (with $d_0(v) := 0$), this system is equivalent to $z_j = z_0 - d_j(v)$ for all $0 \le j \le k - 1$ (the final relation $j = k - 1$ holds automatically because $\sum_{\ell=0}^{k-1}(v_{i_\ell + 1} - v_{i_\ell}) = \sum_{t=1}^k (v_t - v_{t-1}) = v_k - v_0 = 0$). Requiring $\min_j z_j = 0$ uniquely fixes $z_0 := \max_{0 \le j \le k - 1} d_j(v)$, and the resulting $c$ (via $c_{i_j} = z_j$) lies in $K_g^\circ$ with $\min_i c_i = 0$ and $\Theta(c) = v$. Thus $\Theta$ is a bijection.

Now compute $\mathbf{1}\cdot c \bmod k$. Letting $D(v) := \sum_{j=0}^{k-1} d_j(v) = \sum_{\ell=0}^{k-1} (k - 1 - \ell)(v_{i_\ell + 1} - v_{i_\ell})$, we have $\mathbf{1}\cdot c = \sum_{j=0}^{k-1} z_j = k z_0 - D(v) \equiv -D(v) \pmod k$. Denote by $\pi(s) := g^{-1} s \bmod k \in \{0, \dots, k - 1\}$ the unique index with $i_{\pi(s)} = s$. Collecting coefficients of $v_0, v_1, \dots, v_k$ in $D(v)$:
- $v_0 = -1$ occurs once (as $-v_{i_0}$ at $\ell = 0$), contributing $-(k - 1)(-1) = k - 1$;
- $v_k = -1$ occurs once (as $+v_{i_\ell + 1}$ at $i_\ell = k - 1$, i.e., $\ell = \pi(k - 1) = k - g^{-1}$), contributing $(k - 1 - (k - g^{-1}))(-1) = 1 - g^{-1}$;
- for each $1 \le t \le k - 1$, $v_t$ occurs as $+v_{i_\ell + 1}$ at $\ell = \pi(t - 1)$ and as $-v_{i_\ell}$ at $\ell = \pi(t)$, with total coefficient
  $$(k - 1 - \pi(t - 1)) - (k - 1 - \pi(t)) = \pi(t) - \pi(t - 1) \equiv g^{-1} t - g^{-1}(t - 1) = g^{-1} \pmod k.$$
Therefore $D(v) \equiv (k - 1) + (1 - g^{-1}) + g^{-1}\sum_{t=1}^{k-1} v_t \equiv g^{-1}\bigl(\sum_{t=1}^{k-1} v_t - 1\bigr) \pmod k$, so
$$\mathbf{1}\cdot c \equiv -D(v) \equiv g^{-1}\Bigl(1 - \sum_{t=1}^{k-1} v_t\Bigr) \pmod k.$$

For every $\rho \in (0, 1)$, substituting this bijection into the absolutely convergent series from Lemma 3(2) gives
$$S_g(\zeta_k; \rho, \dots, \rho) = \sum_{v \in \mathbb{Z}_{\ge 0}^{k-1}} \zeta_k^{g^{-1}\bigl(1 - \sum_{t=1}^{k-1} v_t\bigr)} \rho^{\sum_{t=1}^{k-1} v_t} = \zeta_k^{g^{-1}} \prod_{t=1}^{k-1} \sum_{v_t = 0}^{\infty} \bigl(\rho \zeta_k^{-g^{-1}}\bigr)^{v_t} = \frac{\zeta_k^{g^{-1}}}{\bigl(1 - \rho \zeta_k^{-g^{-1}}\bigr)^{k-1}}.$$
By Lemma 3(2), letting $\rho \to 1^-$ yields
$$\lim_{x \to \zeta_k} (1 - x^k)\, f_g(x) = \frac{\zeta_k^{g^{-1}}}{\bigl(1 - \zeta_k^{-g^{-1}}\bigr)^{k-1}}.$$
Since $1 - \zeta_k^{-a} = -\zeta_k^{-a}(1 - \zeta_k^a)$ and $\zeta_k^{ka} = 1$, we have $(1 - \zeta_k^{-a})^{k-1} = (-1)^{k-1} \zeta_k^{-(k-1)a} (1 - \zeta_k^a)^{k-1} = (-1)^{k-1} \zeta_k^a (1 - \zeta_k^a)^{k-1}$. Taking $a = g^{-1}$ cancels $\zeta_k^{g^{-1}}$ and gives $\frac{(-1)^{k-1}}{(1 - \zeta_k^{g^{-1}})^{k-1}}$.

Finally, summing over all $g \in \{1, \dots, k - 1\}$ using Lemma 1 and Lemma 3(2) (all terms with $\gcd(g, k) > 1$ vanish!), and noting that $g \mapsto g^{-1} \bmod k$ permutes $(\mathbb{Z}/k\mathbb{Z})^\times \cong \mathrm{Gal}(\mathbb{Q}(\zeta_k)/\mathbb{Q})$, yields the Galois-trace formula. $\blacksquare$

---

### Lemma 5 (Nonvanishing of the Trace for Every $k \ge 2$)

For every integer $k \ge 2$,
$$T_k := \sum_{\substack{1 \le g \le k - 1 \\ \gcd(g, k) = 1}} \frac{1}{(1 - \zeta_k^g)^{k-1}} \ne 0.$$

**Proof.**
*Small cases $2 \le k \le 6$ (exact via Newton's identities):* For each $k$, the numbers $1 - \zeta_k^g$ ($\gcd(g, k) = 1$) are the roots of $\Psi_k(1 - t)$, so their reciprocals $u_g = 1/(1 - \zeta_k^g)$ are the roots of the reciprocal polynomial $R_k(u) := u^{\varphi(k)} \Psi_k(1 - 1/u)$. Letting $e_j$ denote the elementary symmetric polynomials of the roots of the monic normalization of $R_k(u)$, Newton's identities $p_r = \sum_{j=1}^{\min(r, \varphi(k))} (-1)^{j-1} e_j p_{r-j}$ (with $p_r = \sum_{j=1}^{r-1} (-1)^{j-1} e_j p_{r-j} + (-1)^{r-1} r e_r$ for $r \le \varphi(k)$) give $T_k = p_{k-1}$:
- $k = 2$: $\Psi_2(1 - t) = 2 - t \implies R_2(u) = 2u - 1 \implies e_1 = \frac{1}{2} \implies T_2 = p_1 = \frac{1}{2}$.
- $k = 3$: $\Psi_3(1 - t) = t^2 - 3t + 3 \implies 3u^2 - 3u + 1 = 0$ ($e_1 = 1, e_2 = \frac{1}{3}$) $\implies p_1 = 1,\; T_3 = p_2 = 1 - \frac{2}{3} = \frac{1}{3}$.
- $k = 4$: $\Psi_4(1 - t) = t^2 - 2t + 2 \implies 2u^2 - 2u + 1 = 0$ ($e_1 = 1, e_2 = \frac{1}{2}$) $\implies p_1 = 1,\; p_2 = 0,\; T_4 = p_3 = 0 - \frac{1}{2} = -\frac{1}{2}$.
- $k = 5$: $\Psi_5(1 - t) = t^4 - 5t^3 + 10t^2 - 10t + 5 \implies 5u^4 - 10u^3 + 10u^2 - 5u + 1 = 0$ ($e_1 = 2, e_2 = 2, e_3 = 1, e_4 = \frac{1}{5}$) $\implies p_1 = 2,\; p_2 = 0,\; p_3 = -1,\; T_5 = p_4 = 2(-1) - 2(0) + 1(2) - \frac{4}{5} = -\frac{4}{5}$.
- $k = 6$: $\Psi_6(1 - t) = t^2 - t + 1 \implies u^2 - u + 1 = 0$ ($e_1 = 1, e_2 = 1$) $\implies p_1 = 1,\; p_2 = -1,\; p_3 = -2,\; p_4 = -1,\; T_6 = p_5 = 1$.

Thus $(-1)^{k-1} T_k$ equals $-\frac{1}{2}, \frac{1}{3}, \frac{1}{2}, -\frac{4}{5}, -1$ for $k = 2, 3, 4, 5, 6$, all nonzero.

*General case $k \ge 7$ (strict dominance of $g = 1, k - 1$):* Write $\theta := \frac{\pi}{k} \in (0, \frac{\pi}{7}]$. For every $1 \le g \le k - 1$,
$$1 - \zeta_k^g = 1 - e^{2ig\theta} = -2i\sin(g\theta)\, e^{ig\theta} = 2\sin(g\theta)\, e^{i(g\theta - \pi/2)},$$
so
$$\frac{1}{(1 - \zeta_k^g)^{k-1}} = \frac{e^{i(k-1)(\pi/2 - g\theta)}}{(2\sin(g\theta))^{k-1}}.$$
Split $T_k = A_k + B_k$, where $A_k$ sums the complex-conjugate pair $g \in \{1, k - 1\}$ (both coprime to $k$) and $B_k$ sums all remaining $g \in \{2, \dots, k - 2\}$ with $\gcd(g, k) = 1$. Observe $(k - 1)(\frac{\pi}{2} - \theta) = \frac{k - 3}{2}\pi + \theta$, so:
$$|A_k| = \frac{2\bigl|\cos\bigl(\frac{k-3}{2}\pi + \theta\bigr)\bigr|}{(2\sin\theta)^{k-1}} = \begin{cases} \dfrac{2\sin\theta}{(2\sin\theta)^{k-1}} = \dfrac{1}{(2\sin\theta)^{k-2}} & \text{if } k \text{ is even,} \\[10pt] \dfrac{2\cos\theta}{(2\sin\theta)^{k-1}} & \text{if } k \text{ is odd.} \end{cases}$$
For every $2 \le g \le k - 2$, we have $2\theta \le g\theta \le \pi - 2\theta$, so $\sin(g\theta) \ge \sin(2\theta) = 2\cos\theta\,\sin\theta$. Since $B_k$ has at most $k - 3$ terms,
$$|B_k| \le \frac{k - 3}{(2\sin\theta)^{k-1}\,(2\cos\theta)^{k-1}}.$$
Since $0 < \theta \le \frac{\pi}{7} < \frac{\pi}{6}$, we have $2\cos\theta > 2\cos(\frac{\pi}{6}) = \sqrt{3}$.
- **If $k \ge 7$ is odd:**
  $$\frac{|B_k|}{|A_k|} \le \frac{k - 3}{(2\cos\theta)^k} < \frac{k - 3}{(\sqrt{3})^k}.$$
  At $k = 7$, $\frac{4}{(\sqrt{3})^7} = \frac{4}{27\sqrt{3}} < 1$ (since $4^2 = 16 < 2187 = 3^7$). Increasing $k$ by $1$ multiplies $k - 3$ by $\frac{k - 2}{k - 3} \le \frac{5}{4}$ while multiplying $(\sqrt{3})^k$ by $\sqrt{3} > \frac{5}{4}$ (as $25 < 48$), so $\frac{k - 3}{(\sqrt{3})^k} < 1$ for all $k \ge 7$.
- **If $k \ge 8$ is even:** By Jordan's inequality $\sin\theta \ge \frac{2}{\pi}\theta = \frac{2}{k}$ (valid for $\theta \in [0, \frac{\pi}{2}]$), we have $2\sin\theta \ge \frac{4}{k}$, so
  $$\frac{|B_k|}{|A_k|} \le \frac{k - 3}{2\sin\theta\,(2\cos\theta)^{k-1}} < \frac{k(k - 3)}{4\,(\sqrt{3})^{k-1}}.$$
  At $k = 8$, $\frac{8 \cdot 5}{4\,(\sqrt{3})^7} = \frac{10}{27\sqrt{3}} < 1$ (since $10^2 = 100 < 2187 = 3^7$). For all $k \ge 8$, increasing $k$ by $1$ multiplies $k(k - 3)$ by $\frac{(k+1)(k-2)}{k(k-3)} = 1 + \frac{2k - 2}{k^2 - 3k} < \frac{3}{2}$ (since $4k - 4 < k^2 - 3k \iff k^2 - 7k + 4 > 0$, which holds at $k = 8$ as $12 > 0$ and increases for $k \ge 4$), while multiplying $(\sqrt{3})^{k-1}$ by $\sqrt{3} > \frac{3}{2}$ (as $9 < 12$). Hence $\frac{k(k-3)}{4(\sqrt{3})^{k-1}} < 1$ for all $k \ge 8$.

In both parities $|B_k| < |A_k|$, so $|T_k| \ge |A_k| - |B_k| > 0$ for all $k \ge 7$. $\blacksquare$

---

### Proof of Theorem 1

**Proof of (1) (Conjecture 2):** For $k = 1$, $H_1(x) = \frac{x}{1 - x} \in \mathbb{Q}(x)$ and $\Psi_1(x) = x - 1$ divides its reduced denominator. For every $k \ge 2$, Lemma 1 and Lemma 3(2) give $H_k(x) = \sum_{g=1}^{k-1} f_g(x) \in \mathbb{Q}(x)$, and Lemmas 4–5 give
$$\lim_{x \to \zeta_k} (1 - x^k)\, H_k(x) = (-1)^{k-1} T_k \ne 0.$$
Write $H_k(x) = P_k(x) / Q_k(x)$ in lowest terms with $P_k, Q_k \in \mathbb{Q}[x]$ and $\gcd(P_k, Q_k) = 1$. Since $1 - \zeta_k^k = 0$ while $\lim_{x \to \zeta_k} (1 - x^k) H_k(x) \ne 0$, $H_k(x)$ has a simple pole at $\zeta_k$, so $Q_k(\zeta_k) = 0$. Because $\Psi_k(x) \in \mathbb{Q}[x]$ is the minimal polynomial of $\zeta_k$ over $\mathbb{Q}$, $\Psi_k(x)$ divides $Q_k(x)$.

**Proof of (2) (Conjecture 1):** Suppose for contradiction that $q(x, y) = \sum_{k \ge 1} H_k(x) y^k$ satisfies a nontrivial linear differential equation
$$\sum_{j=0}^d p_j(x, y) \frac{\partial^j q}{\partial y^j}(x, y) = 0$$
with $p_j(x, y) = \sum_{i=0}^M p_{j, i}(x) y^i \in \mathbb{C}[x, y]$ not all zero (and $\deg_x p_{j, i} \le D$). Because $q(x, y) \in \mathbb{Q}[[x, y]]$, expanding all coefficients of the $p_j$ in a $\mathbb{Q}$-basis of their $\mathbb{Q}$-span and taking a coordinate on which some $p_{j, i}$ is nonzero yields a nontrivial relation of the same form with **$p_{j, i}(x) \in \mathbb{Q}[x]$**.

Set $r := \min\{i - j : 0 \le j \le d,\; 0 \le i \le M,\; p_{j, i}(x) \ne 0\}$ and $s := \max\{j \in \{0, \dots, d\} : p_{j, j+r}(x) \ne 0\}$. For every integer $k \ge M + d + 1$, extracting the coefficient of $y^{k + r}$ from $\sum_{j=0}^d p_j(x, y) \partial_y^j q(x, y) = 0$ yields a relation in $\mathbb{Q}(x)$:
$$A_k(x)\, H_k(x) + \sum_{k' = 1}^{k - 1} B_{k, k'}(x)\, H_{k'}(x) = 0,$$
where every $B_{k, k'}(x) \in \mathbb{Q}[x]$ (since every term with $p_{j, i} \ne 0$ satisfies $i - j \ge r$, so $k' = k + r - (i - j) \le k$, with equality iff $i = j + r$), and
$$A_k(x) := \sum_{\substack{0 \le j \le s \\ 0 \le j + r \le M}} k(k - 1)\cdots(k - j + 1)\, p_{j, j + r}(x) \in \mathbb{Q}[x].$$
(Here the empty product for $j = 0$ is $1$.) Note $\deg_x A_k(x) \le D$. Moreover, writing $A_k(x) = \sum_{\ell=0}^D a_\ell(k)\, x^\ell$ with $a_\ell \in \mathbb{Q}[k]$, since $p_{s, s+r}(x) \ne 0$, pick $\ell_0$ such that the coefficient of $x^{\ell_0}$ in $p_{s, s+r}(x)$ is nonzero; then the coefficient of $k^s$ in $a_{\ell_0}(k)$ is nonzero, so $a_{\ell_0} \in \mathbb{Q}[k]$ is a **nonzero polynomial**.

Now let $p$ be any prime with $p > \max(M + d + 1,\, D + 1)$.
- For every $1 \le k' \le p - 1$, by Lemma 1, Lemma 2(2), and Lemma 3(1), the reduced denominator of $H_{k'}(x)$ divides a product of factors $(1 - x^c)$ with $1 \le c \le k' < p$. Since $\zeta_p = e^{2\pi i / p}$ is a primitive $p$-th root of unity, $1 - \zeta_p^c \ne 0$ for all $1 \le c < p$, so every $H_{k'}(x)$ ($1 \le k' \le p - 1$) is **holomorphic at $\zeta_p$**.
- By Part (1), $H_p(x)$ has a simple pole at $\zeta_p$, i.e., $\lim_{x \to \zeta_p} (x - \zeta_p) H_p(x) \ne 0$.

Multiplying the $[y^{p+r}]$ identity by $(x - \zeta_p)$ and letting $x \to \zeta_p$ annihilates every term $k' < p$ and leaves $A_p(\zeta_p) \cdot \lim_{x \to \zeta_p} (x - \zeta_p) H_p(x) = 0$, forcing $A_p(\zeta_p) = 0$. Since $A_p(x) \in \mathbb{Q}[x]$ and $\Psi_p(x)$ is the minimal polynomial of $\zeta_p$ over $\mathbb{Q}$, $\Psi_p(x)$ divides $A_p(x)$. As $\deg \Psi_p = p - 1 > D \ge \deg_x A_p$, this forces $A_p(x) \equiv 0$, so $a_{\ell_0}(p) = 0$. Since this holds for infinitely many primes $p$, the nonzero polynomial $a_{\ell_0} \in \mathbb{Q}[k]$ has infinitely many roots, a contradiction.

Finally, any bivariate D-finite series in the sense of Lipshitz satisfies in particular a nontrivial linear ODE in $y$ over $\mathbb{C}[x, y]$ (since $\{q, \partial_y q, \partial_y^2 q, \dots\}$ is linearly dependent over $\mathbb{C}(x, y)$), so $q(x, y)$ is not D-finite under either definition. Moreover, swapping rows and columns (applying $(x, y) \mapsto (m - y, k - x)$ and reversing the paths, which swaps $0 \leftrightarrow 1$, exchanges $m \leftrightarrow k$, preserves strict separation of upper and lower paths, and maps $(U, L) = (XY, YX)$ to $(\overline{U}, \overline{L}) = (\overline{Y}\overline{X}, \overline{X}\overline{Y})$, where $\overline{w}$ reverses $w$ and flips $0 \leftrightarrow 1$) shows $q(x, y) = q(y, x)$, so $q$ is not D-finite in $x$ either. $\blacksquare$

---

## Scope, Exact Assumptions, and Verification

- **Assumptions:** Unconditional (pure elementary combinatorics, linear algebra, multivariate rational functions, and complex analysis; zero external conjectures or unproved theorems).
- **Note on exact statement:** Conjecture 2 is proved in full for every $k \ge 1$ (including exact simple-pole residue at $\zeta_k$). Conjecture 1 is proved in full for both univariate-in-$y$ (and by symmetry univariate-in-$x$) and full bivariate D-finiteness.
- **Verification:** [verify.py](verify.py) (strict pure-integer, zero-float, zero-div/mod/pow/shift AST-audited) verifies: (1) uniqueness and bijection of Lemma 1 against Table 2 ($q_n = 1, 2, 3, 6, 11, 22, 45, 90, 184, 370$); (2) exact total unimodularity of $M^{(g)}$ for all square submatrices on $k = 2..5$, the directed-incidence row-difference property on $k = 6$ (size $3$), and the $\gcd(g, k)$ dichotomy on $k = 2..5$; (3) the exact mod-$k$ identity $\mathbf{1}\cdot c \equiv g^{-1}(1 - \sum v_t) \pmod k$ for $k = 2..8$, $\gcd(g, k) = 1$ ($126$ sample vectors); (4) exact integer-scaled Newton-identity computation of $(-1)^{k-1} T_k = -\frac{1}{2}, \frac{1}{3}, \frac{1}{2}, -\frac{4}{5}, -1$ for $k = 2..6$; (5) exact cleared-denominator rational functions $H_1, H_2, H_3, H_4, H_5$ matching direct enumeration (through semi-perimeter $11$, i.e., $m \le 6$ for $H_5$) and non-divisibility of each numerator by $\Psi_k$; and (6) the exact elementary integer inequalities driving Lemma 5's dominance bound for $k \ge 7$ (including $16 < 2187$, $100 < 2187$, $k^2 - 7k + 4 > 0$, $(5/4)^2 < 3$, $(3/2)^2 < 3$, and direct checks for $k = 7..25$).
- **References:**
  - S. Brlek, A. Frosini, S. Rinaldi, and L. Vuillon, *Tilings by translation: enumeration by a rational language approach*, *Electron. J. Combin.* **13**(1) (2006), #R15 (`doi:10.37236/1041`).
  - L. Lipshitz, *D-finite power series*, *J. Algebra* **122**(2) (1989), 353–373.
  - A. Rechnitzer, *Haruspicy and anisotropic generating functions*, *Adv. Appl. Math.* **30**(1–2) (2003), 228–257.
