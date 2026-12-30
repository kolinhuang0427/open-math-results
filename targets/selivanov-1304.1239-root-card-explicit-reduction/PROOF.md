# Proof: Explicit (and Effective Polynomial) Reduction from Distinct Root Cardinality $r$ to Tuple Cardinality $c$

## 1. Problem Statement

In *Total Representations* (*Logical Methods in Computer Science* **9(2:05)2013**, pp. 1–30, `doi:10.2168/LMCS-9(2:5)2013`, `arXiv:1304.1239v1`), Section 10, p. 26 (`1304.1239v1.tex` lines 2460–2486), Victor Selivanov defines:
- Two $k$-partitions $A : X \to k$ and $B : Y \to k$ satisfy **$A$ is explicitly reducible to $B$** if $A = B \circ f$ for a continuous function $f : X \to Y$.
- For each integer $n \ge 1$, $\mathbb{P}_n$ is the space of monic degree-$n$ complex polynomials
  $$p(z) = a_0 + a_1 z + \cdots + a_{n-1} z^{n-1} + z^n \qquad (a_0, \dots, a_{n-1} \in \mathbb{C}),$$
  identified homeomorphically with $\mathbb{C}^n$ via $(a_0, \dots, a_{n-1})$.
- $c : \mathbb{C}^n \to \{1, \dots, n\}$ is given by $c(z_0, \dots, z_{n-1}) := |\{z_0, \dots, z_{n-1}\}|$.
- $r : \mathbb{P}_n \to \{1, \dots, n\}$ is given by $r(p) := |\{w \in \mathbb{C} : p(w) = 0\}|$.

Selivanov asks:

> "Then $c$ is explicitly reducible to $r$ (a reduction is given by the Vieta map $(z_0,\ldots,z_{n-1})\mapsto(z-z_0)\cdots(z-z_{n-1})$). We do not know whether $r$ is explicitly reducible to $c$..."

*(Note: this is strictly independent of Section 8 of the same paper, which is addressed in `targets/selivanov-1304.1239-qpolish-kernel-wadge/`.)*

---

## 2. Main Theorem

**Theorem 1.** *For every integer $n \ge 1$, there exists a map $f = (f_0, \dots, f_{n-1}) : \mathbb{P}_n \to \mathbb{R}^n \subseteq \mathbb{C}^n$ such that:*
1. *Each component $f_j(p)$ is a polynomial with integer coefficients in the $2n$ real variables $x_0, y_0, \dots, x_{n-1}, y_{n-1}$, where $a_m = x_m + i y_m$ ($x_m, y_m \in \mathbb{R}$). In particular, $f$ is continuous (indeed $C^\infty$-smooth, real-algebraic, and computable with respect to the standard Cauchy representations $\alpha_{\mathbb{P}_n}$ and $\alpha_{\mathbb{C}^n}$).*
2. *$c(f(p)) = r(p)$ for every $p \in \mathbb{P}_n$.*

*Thus $r$ is explicitly (and even smoothly and effectively) reducible to $c$ for every $n \ge 1$.*

---

## 3. Proof

### Base Case: $n = 1$
Every $p(z) = a_0 + z \in \mathbb{P}_1$ has the unique complex root $w = -a_0$, so $r(p) = 1$. Setting $f(p) := (0) \in \mathbb{R}^1 \subseteq \mathbb{C}^1$ gives an integer-coefficient constant polynomial map with $c(f(p)) = |\{0\}| = 1 = r(p)$.

### General Case: $n \ge 2$
For each $p \in \mathbb{P}_n$, let $p'(z) = a_1 + 2 a_2 z + \cdots + (n-1) a_{n-1} z^{n-2} + n z^{n-1}$ be its formal derivative (which has exact degree $n - 1$ since $n \neq 0$ in $\mathbb{C}$). For any integer $d \ge 0$, write $\mathbb{C}[z]_{<d}$ for the $d$-dimensional complex vector space of polynomials of degree strictly less than $d$ (with the convention $\deg(0) = -\infty$).

For each integer $k \in \{1, \dots, n - 1\}$, define the $\mathbb{C}$-linear map
$$\Phi_{p,k} : \mathbb{C}[z]_{<k} \times \mathbb{C}[z]_{<k+1} \longrightarrow \mathbb{C}[z]_{<n+k}, \qquad \Phi_{p,k}(u, v) := u \cdot p + v \cdot p'.$$
This map is well-defined because $\deg(u) \le k - 1 \implies \deg(u p) \le n + k - 1$ and $\deg(v) \le k \implies \deg(v p') \le k + (n - 1) = n + k - 1$.

Let $M_k(p) \in \mathbb{C}^{(n+k) \times (2k+1)}$ be the matrix of $\Phi_{p,k}$ with respect to the ordered monomial bases
$$\bigl((1, 0), (z, 0), \dots, (z^{k-1}, 0), (0, 1), (0, z), \dots, (0, z^k)\bigr)$$
of the domain (dimension $k + (k + 1) = 2k + 1$) and $(1, z, \dots, z^{n+k-1})$ of the codomain (dimension $n + k$). Note that $k \le n - 1$ implies $2k + 1 \le n + k$, and every entry of $M_k(p)$ belongs to $\mathbb{Z}[a_0, \dots, a_{n-1}]$ (explicitly, the entries are $0$, $1$, $n$, $a_m$, or $m a_m$ for $0 \le m \le n - 1$).

*(For instance, when $k = n - 1$, $M_{n-1}(p)$ is the $(2n - 1) \times (2n - 1)$ Sylvester matrix of $(p, p')$ transposed, whose determinant is $\mathrm{Res}(p, p') = (-1)^{n(n-1)/2} \mathrm{disc}(p)$.)*

#### Lemma 1 (Kernel Criterion for $r(p) \le k$)
*For every $n \ge 2$, every $p \in \mathbb{P}_n$, and every $k \in \{1, \dots, n - 1\}$,*
$$\ker(\Phi_{p,k}) \neq \{(0, 0)\} \iff r(p) \le k.$$

*Proof.* By the Fundamental Theorem of Algebra, $p$ factors in $\mathbb{C}[z]$ as
$$p(z) = \prod_{s=1}^{r} (z - w_s)^{m_s},$$
where $r = r(p) \in \{1, \dots, n\}$, the complex numbers $w_1, \dots, w_r$ are pairwise distinct, and $m_1, \dots, m_r$ are positive integers with $\sum_{s=1}^r m_s = n$. Define
$$g(z) := \prod_{s=1}^{r} (z - w_s)^{m_s - 1}, \qquad p_0(z) := \prod_{s=1}^{r} (z - w_s), \qquad q(z) := \sum_{s=1}^{r} m_s \prod_{t \neq s} (z - w_t).$$
(With the empty product equal to $1$, when $r = 1$ we have $p_0(z) = z - w_1$ and $q(z) = m_1 = n$.) By the product rule, $p = g p_0$ and $p' = g q$. Note the following properties:
- $g \neq 0$ (it is monic of degree $n - r$);
- $p_0$ is monic of exact degree $r \ge 1$ (in particular $p_0 \neq 0$);
- $q$ has leading term $\bigl(\sum_{s=1}^r m_s\bigr) z^{r-1} = n z^{r-1}$ with $n \neq 0$, so $\deg(q) = r - 1$;
- $p_0$ and $q$ are coprime in $\mathbb{C}[z]$: the roots of $p_0$ in $\mathbb{C}$ are precisely $w_1, \dots, w_r$, and for each $\ell \in \{1, \dots, r\}$,
  $$q(w_\ell) = m_\ell \prod_{t \neq \ell} (w_\ell - w_t) \neq 0$$
  since $m_\ell \ge 1$ and $w_\ell \neq w_t$ for $t \neq \ell$. Because $\mathbb{C}$ is algebraically closed, $p_0$ and $q$ share no irreducible factor in $\mathbb{C}[z]$, so $\gcd(p_0, q) = 1$.

For any $(u, v) \in \mathbb{C}[z]_{<k} \times \mathbb{C}[z]_{<k+1}$, since $\mathbb{C}[z]$ is an integral domain and $g \neq 0$,
$$u p + v p' = 0 \iff g(u p_0 + v q) = 0 \iff u p_0 = -v q.$$

- **($\Leftarrow$)** Suppose $r \le k$. Set $u := -q$ and $v := p_0$. Then $\deg(u) = r - 1 < r \le k$ and $\deg(v) = r < r + 1 \le k + 1$, so $(u, v) \in \mathbb{C}[z]_{<k} \times \mathbb{C}[z]_{<k+1}$. Since $p_0 \neq 0$, $(u, v) \neq (0, 0)$, and $u p_0 + v q = -q p_0 + p_0 q = 0$. Hence $(u, v) \in \ker(\Phi_{p,k}) \setminus \{(0, 0)\}$.

- **($\Rightarrow$)** Suppose $(u, v) \in \ker(\Phi_{p,k}) \setminus \{(0, 0)\}$, so $u p_0 = -v q$. If $v = 0$, then $u p_0 = 0$, which forces $u = 0$ since $p_0 \neq 0$, contradicting $(u, v) \neq (0, 0)$. Hence $v \neq 0$. Because $\gcd(p_0, q) = 1$ in the unique factorization domain $\mathbb{C}[z]$ and $p_0 \mid v q$, we obtain $p_0 \mid v$. Since $v \neq 0$, this implies $r = \deg(p_0) \le \deg(v) \le k$. $\square$

#### Lemma 2 (Gram Determinant Criterion)
*For each $k \in \{1, \dots, n - 1\}$, define $d_k : \mathbb{P}_n \to \mathbb{C}$ by*
$$d_k(p) := \det\!\bigl(M_k(p)^* M_k(p)\bigr),$$
*where $M_k(p)^* = \overline{M_k(p)}^{\mathsf{T}}$ is the conjugate transpose. Then for every $p \in \mathbb{P}_n$:*
1. *$d_k(p) \in \mathbb{Z}[x_0, y_0, \dots, x_{n-1}, y_{n-1}]$ (in particular, $d_k(p)$ is real);*
2. *$d_k(p) \ge 0$;*
3. *$d_k(p) = 0 \iff r(p) \le k$, and equivalently $d_k(p) > 0 \iff r(p) > k$.*

*Proof.* Write $M := M_k(p) \in \mathbb{C}^{(n+k) \times (2k+1)}$, and recall $2k + 1 \le n + k$. For each subset $I \subseteq \{1, \dots, n + k\}$ of size $2k + 1$, let $M_I$ denote the $(2k + 1) \times (2k + 1)$ submatrix of $M$ formed by the rows indexed by $I$. By the Cauchy–Binet formula applied to $M^* M$ (noting that the columns of $M^*$ indexed by $I$ form $(M_I)^*$, so $\det((M_I)^*) = \overline{\det(M_I)}$):
$$d_k(p) = \det(M^* M) = \sum_{\substack{I \subseteq \{1, \dots, n+k\} \\ |I| = 2k+1}} \det\!\bigl((M_I)^*\bigr) \det(M_I) = \sum_{\substack{I \subseteq \{1, \dots, n+k\} \\ |I| = 2k+1}} \bigl|\det(M_I)\bigr|^2.$$
(The index set is non-empty because $2k + 1 \le n + k$.)
1. Every entry of $M$ lies in $\mathbb{Z}[a_0, \dots, a_{n-1}] = \mathbb{Z}[x_0 + i y_0, \dots, x_{n-1} + i y_{n-1}]$, so for each $I$, $\det(M_I) = R_I + i S_I$ for polynomials $R_I, S_I \in \mathbb{Z}[x_0, y_0, \dots, x_{n-1}, y_{n-1}]$. Hence $|\det(M_I)|^2 = R_I^2 + S_I^2 \in \mathbb{Z}[x_0, y_0, \dots, x_{n-1}, y_{n-1}]$, and summing over all $I$ gives $d_k(p) \in \mathbb{Z}[x_0, y_0, \dots, x_{n-1}, y_{n-1}]$.
2. Each summand $R_I^2 + S_I^2$ is nonnegative on $\mathbb{R}^{2n}$, so $d_k(p) \ge 0$.
3. We have $d_k(p) = 0$ if and only if $\det(M_I) = 0$ for every $I \subseteq \{1, \dots, n + k\}$ of size $2k + 1$, which holds if and only if $\operatorname{rank}(M) < 2k + 1$. By the rank-nullity theorem, $\operatorname{rank}(M) < 2k + 1 \iff \ker(M) \neq \{0\} \iff \ker(\Phi_{p,k}) \neq \{(0, 0)\}$, which is equivalent to $r(p) \le k$ by Lemma 1. Combining with (2) yields $d_k(p) > 0 \iff r(p) > k$. $\square$

*(Note: computing $d_k(p) = \det(M_k(p)^* M_k(p))$ directly via any division-free determinant algorithm such as Samuelson–Berkowitz takes $\mathrm{poly}(n)$ arithmetic operations, avoiding the $\binom{n+k}{2k+1}$-term minor sum of the Cauchy–Binet formula used only in the proof.)*

#### Construction and Completion of the Proof of Theorem 1
Define $f = (f_0, f_1, \dots, f_{n-1}) : \mathbb{P}_n \to \mathbb{R}^n \subseteq \mathbb{C}^n$ by
$$f_0(p) := 0, \qquad f_j(p) := \sum_{k=1}^{j} d_k(p) \quad (1 \le j \le n - 1).$$

- **Property 1 (Smoothness, polynomiality, and effectiveness):** By Lemma 2(1), each $f_j$ is a finite sum of polynomials in $\mathbb{Z}[x_0, y_0, \dots, x_{n-1}, y_{n-1}]$, hence lies in $\mathbb{Z}[x_0, y_0, \dots, x_{n-1}, y_{n-1}]$. Thus $f : \mathbb{P}_n \to \mathbb{R}^n \subseteq \mathbb{C}^n$ is continuous, $C^\infty$-smooth, real-algebraic, and computable with respect to standard Cauchy representations $\alpha_{\mathbb{P}_n}$ and $\alpha_{\mathbb{C}^n}$ (with $\operatorname{Im} f_j(p) = 0$ identically).
- **Property 2 ($c(f(p)) = r(p)$):** Fix any $p \in \mathbb{P}_n$, and let $m := r(p) \in \{1, \dots, n\}$. By Lemma 2(2), $d_k(p) = f_k(p) - f_{k-1}(p) \ge 0$ for every $k \in \{1, \dots, n - 1\}$, so the real sequence is non-decreasing:
  $$0 = f_0(p) \le f_1(p) \le \cdots \le f_{n-1}(p).$$
  For any non-decreasing finite sequence $u_0 \le u_1 \le \cdots \le u_{n-1}$, the number of distinct entries equals $1 + \bigl|\{k \in \{1, \dots, n - 1\} : u_{k-1} < u_k\}\bigr|$: indeed, if $0 = k_0 < k_1 < \cdots < k_s$ lists $0$ together with all indices $k \ge 1$ where $u_{k-1} < u_k$, then $u_{k_0} < u_{k_1} < \cdots < u_{k_s}$ are pairwise distinct and every $u_j$ equals $u_{k_t}$ for the largest $k_t \le j$.

  Applying this to $f(p)$ and invoking Lemma 2(3):
  $$f_{k-1}(p) < f_k(p) \iff d_k(p) > 0 \iff k < r(p) = m.$$
  Since $1 \le m \le n$, the set $\{k \in \{1, \dots, n - 1\} : k < m\} = \{1, \dots, m - 1\}$ has cardinality exactly $m - 1$ (being empty when $m = 1$). Therefore,
  $$c(f(p)) = \bigl|\{f_0(p), \dots, f_{n-1}(p)\}\bigr| = 1 + (m - 1) = m = r(p).$$
This holds for every $p \in \mathbb{P}_n$, proving Theorem 1. $\square$

---

## 4. Remarks

1. **Non-constructive topological one-liner (independent sanity check):** For each $1 \le k \le n - 1$, let $C_k := \{(z_0, \dots, z_{n-1}) \in \mathbb{C}^n : c(z_0, \dots, z_{n-1}) \le k\}$. Then $C_k$ is a finite union of closed linear subspaces (one per partition of $\{0, \dots, n - 1\}$ into at most $k$ blocks), hence closed in $\mathbb{C}^n$. The Vieta map $V : \mathbb{C}^n \to \mathbb{P}_n$ is proper (by Cauchy's root bound, every root $w$ of $p$ satisfies $|w| \le 1 + \max_j |a_j|$, so bounded coefficient sets have bounded preimages), hence closed. Thus $S_k := V(C_k) = \{p \in \mathbb{P}_n : r(p) \le k\}$ is closed and non-empty in $\mathbb{P}_n$. Taking $d_k(p) := \operatorname{dist}(p, S_k)$ immediately yields a continuous explicit reduction $f_0 = 0$, $f_j = \sum_{k=1}^j d_k$. Our Gram-determinant construction strictly strengthens this to an explicit integer-coefficient polynomial map in $(\operatorname{Re} a_j, \operatorname{Im} a_j)$ that is computable in polynomial time (even uniformly in $n$).
2. **Low-degree examples:**
   - $n = 2$, $p(z) = z^2 + a_1 z + a_0$: $M_1(p)$ is $3 \times 3$ with $\det M_1(p) = 4 a_0 - a_1^2 = -\operatorname{disc}(p)$, so $d_1(p) = |a_1^2 - 4 a_0|^2$ and $f(p) = (0, |a_1^2 - 4 a_0|^2)$.
   - $n = 3$, depressed cubic $p(z) = z^3 + b z + c$: $M_2(p)$ is $5 \times 5$ with $\det M_2(p) = 4 b^3 + 27 c^2$, so $d_2(p) = |4 b^3 + 27 c^2|^2$, while $d_1(p)$ vanishes precisely when $b = c = 0$ (triple root $z^3$).
3. **Effective explicit equivalence:** Combined with the Vieta map (whose components are integer polynomials in $(z_0, \dots, z_{n-1})$), $c$ and $r$ are **mutually explicitly (and effectively, polynomially) reducible** for every $n \ge 1$.
4. **Holomorphic non-claim:** The construction uses complex conjugation via $M_k(p)^* M_k(p)$, so $f$ is real-polynomial ($C^\infty$) rather than holomorphic in $(a_0, \dots, a_{n-1})$. Selivanov's definition of explicit reducibility requires continuity (`A = B \circ f` for a continuous `f : X \to Y`), which is completely satisfied.
