# Complete Proof of Brent–Osborn Conjecture `conj:conj_lowerbd` (`arXiv:1208.3819v3`)

## Theorem

Let $n \ge 1$ and let $A$ be an $n \times n$ $\{\pm 1\}$-matrix attaining the maximal determinant $D(n) = |\det(A)|$ (a *maxdet matrix*). For every integer $m$ with $1 \le m \le n$, the mean value $E(\det(M)^2)$ of $\det(M)^2$ taken over all $\binom{n}{m}^2$ submatrices $M$ of $A$ of order $m$ satisfies
$$
E(\det(M)^2) \ge m!,
$$
with strict inequality for every $m > 1$.

The proof is completely unconditional (it does **not** assume the Hadamard conjecture). Every numerical inequality is certified in exact rational arithmetic (zero floats, zero floating-point divisions) by [verify.py](verify.py).

---

## 1. Spectral Reduction via Cauchy–Binet

**Case $m = 1$.** Every $1 \times 1$ submatrix $M = (\pm 1)$ has $\det(M)^2 = 1 = 1!$, so $E(\det(M)^2) = 1 = 1!$.

Assume henceforth that $n \ge 2$ and $2 \le m \le n$. Since $D(n) \ge 1$ (e.g., the matrix with all $+1$ on and above the diagonal and $-1$ strictly below has determinant $2^{n-1} \ge 2$ for $n \ge 2$), the Gram matrix $G = A^\top A$ is real symmetric positive definite. Let $\lambda_1, \dots, \lambda_n > 0$ be its eigenvalues and set $x_i := \lambda_i / n > 0$. Since all entries of $A$ lie in $\{\pm 1\}$,
$$
\sum_{i=1}^n x_i = \frac{\operatorname{tr}(A^\top A)}{n} = n,
\qquad
\prod_{i=1}^n x_i = \frac{\det(A^\top A)}{n^n} = \left(\frac{D(n)}{n^{n/2}}\right)^2 = \mathcal{R}(n)^2,
$$
where $\mathcal{R}(n) := D(n)/n^{n/2} \in (0, 1]$.

Let $e_k(y_1, \dots, y_r) = \sum_{1 \le i_1 < \dots < i_k \le r} y_{i_1}\cdots y_{i_k}$ denote the $k$-th elementary symmetric polynomial (with $e_0 := 1$ and $e_k := 0$ for $k < 0$ or $k > r$). By the Cauchy–Binet formula and the expansion of $\det(tI - G)$,
$$
\sum_{|I| = |J| = m} \det(A_{I,J})^2 = \sum_{|J| = m} \det(G_{J,J}) = e_m(\lambda_1, \dots, \lambda_n) = n^m e_m(x_1, \dots, x_n).
$$
Since there are $\binom{n}{m}^2$ submatrices $M = A_{I,J}$ of order $m$,
$$
E(\det(M)^2) = \frac{n^m}{\binom{n}{m}} \cdot \frac{e_m(x)}{\binom{n}{m}}.
$$
On the other hand,
$$
m! = \frac{n^m}{\binom{n}{m}} \cdot \frac{n(n-1)\cdots(n-m+1)}{n^m} = \frac{n^m}{\binom{n}{m}} R(n, m),
\qquad
R(n, m) := \prod_{j=0}^{m-1} \left(1 - \frac{j}{n}\right).
$$
Therefore, writing $\alpha \ge 0$ for any real number with $\mathcal{R}(n)^2 \ge e^{-\alpha}$ (so $\prod_{i=1}^n x_i \ge e^{-\alpha}$), the desired strict inequality $E(\det(M)^2) > m!$ is equivalent to
$$
\frac{e_m(x)}{\binom{n}{m}} > R(n, m). \tag{1}
$$

---

## 2. Three Elementary Lemmas

### Lemma 1 (Large-$m$ Maclaurin Bound)
Let $n \ge 2$, $2 \le m \le n$, $\alpha \ge 0$, and $x \in (0, \infty)^n$ with $\prod_{i=1}^n x_i \ge e^{-\alpha}$. If $m \ge 2\alpha + 1$, then $(1)$ holds.

*Proof.* By Maclaurin's inequality,
$$
\left(\frac{e_m(x)}{\binom{n}{m}}\right)^{1/m} \ge \left(\frac{e_n(x)}{\binom{n}{n}}\right)^{1/n} = \left(\prod_{i=1}^n x_i\right)^{1/n} \ge e^{-\alpha/n},
$$
so $e_m(x)/\binom{n}{m} \ge e^{-\alpha m / n}$. On the other hand, $1 - t \le e^{-t}$ for all $t \in \mathbb{R}$, with strict inequality for $t > 0$. Since $m \ge 2$, the factor $j = 1$ gives $1 - 1/n < e^{-1/n}$, so
$$
R(n, m) = \prod_{j=0}^{m-1}\left(1 - \frac{j}{n}\right) < \prod_{j=0}^{m-1} e^{-j/n} = e^{-m(m-1)/(2n)}. \tag{2}
$$
Since $m - 1 \ge 2\alpha$, we have $-\alpha m/n \ge -m(m-1)/(2n)$, hence $e_m(x)/\binom{n}{m} \ge e^{-\alpha m/n} \ge e^{-m(m-1)/(2n)} > R(n, m)$. $\square$

In particular, whenever $n$ is a Hadamard order ($D(n) = n^{n/2}$, so $\alpha = 0$), Lemma 1 proves $(1)$ for all $2 \le m \le n$.

---

### Lemma 2 (Two-Value Extremizer Theorem)
Let $n \ge 3$, $2 \le m \le n - 1$, and $\alpha > 0$. Consider the set
$$
K_{n,\alpha} := \left\{ x \in (0, \infty)^n : \sum_{i=1}^n x_i = n,\; \prod_{i=1}^n x_i \ge e^{-\alpha} \right\}.
$$
Then $e_m$ attains its global minimum on $K_{n,\alpha}$ at some vector $x^*$ satisfying $\prod_{i=1}^n x_i^* = e^{-\alpha}$ that takes **exactly two** distinct values: $r$ copies of $b^* = 1 + w^*$ and $s = n - r$ copies of $a^* = 1 - r w^*/s$, for some $r \in \{1, \dots, n - 1\}$ and $w^* \in (0, s/r)$.

Furthermore, define $f(x) := x - 1 - \ln x$ for $x > 0$, and for fixed $r \in \{1, \dots, n-1\}$ ($s = n - r$) define
$$
g_{n,m,r}(w) := \frac{e_m\bigl((1 - rw/s)^s, (1 + w)^r\bigr)}{\binom{n}{m}} \qquad \text{for } w \in [0, s/r).
$$
Then:
1. $r f(1 + w^*) < \alpha$, i.e., $w^* - \ln(1 + w^*) < \alpha / r$.
2. $g_{n,m,r}'(w) < 0$ for all $w \in (0, s/r)$; hence $g_{n,m,r}(w^*) > g_{n,m,r}(t)$ for every $t \in [w^*, s/r)$.

*Proof.* **Compactness.** For any $x \in K_{n,\alpha}$, every coordinate satisfies $0 < x_i \le n$, and therefore $x_i \ge (\prod_{j=1}^n x_j)/n^{n-1} \ge e^{-\alpha} n^{-(n-1)} > 0$. Thus $K_{n,\alpha}$ is a closed, bounded, nonempty (containing $(1,\dots,1)$) subset of $(0, \infty)^n$, so the continuous function $e_m$ attains its minimum at some $x^* \in K_{n,\alpha}$.

**Boundary.** Suppose for contradiction that $\prod_{i=1}^n x_i^* > e^{-\alpha}$. Pick any two distinct indices $i, j$ and relabel so that $0 < x_i^* \le x_j^*$. For sufficiently small $\varepsilon > 0$, let $x(\varepsilon)$ be obtained from $x^*$ by replacing $(x_i^*, x_j^*)$ with $(x_i^* - \varepsilon, x_j^* + \varepsilon)$. Then $\sum_k x_k(\varepsilon) = n$, all coordinates remain positive, and by continuity $\prod_k x_k(\varepsilon) \ge e^{-\alpha}$, so $x(\varepsilon) \in K_{n,\alpha}$. Writing $e_m(x) = e_m(x_{-i,-j}) + (x_i + x_j) e_{m-1}(x_{-i,-j}) + x_i x_j e_{m-2}(x_{-i,-j})$, we obtain
$$
e_m(x(\varepsilon)) - e_m(x^*) = \bigl(-\varepsilon(x_j^* - x_i^*) - \varepsilon^2\bigr) e_{m-2}(x^*_{-i,-j}) < 0,
$$
since $m \ge 2$ implies $0 \le m - 2 \le n - 3 < n - 2$ and all entries of $x^*$ are strictly positive, so $e_{m-2}(x^*_{-i,-j}) > 0$. This contradicts minimality. Hence $\prod_{i=1}^n x_i^* = e^{-\alpha}$.

**At most two distinct values.** Since $\sum x_i^* = n$ and $\prod x_i^* = e^{-\alpha} < 1$, by AM–GM the coordinates of $x^*$ are not all equal. Thus the constraint gradients $\nabla(\sum x_i) = (1, \dots, 1)$ and $\nabla(\ln \prod x_i) = (1/x_1^*, \dots, 1/x_n^*)$ are linearly independent at $x^*$. By Lagrange multipliers, there exist $\lambda, \mu \in \mathbb{R}$ such that
$$
e_{m-1}(x^*_{-i}) = \lambda + \frac{\mu}{x_i^*} \qquad \text{for all } i \in \{1, \dots, n\}.
$$
Subtracting the equations for any two indices $i, j$ gives
$$
(x_j^* - x_i^*) e_{m-2}(x^*_{-i,-j}) = \mu \frac{x_j^* - x_i^*}{x_i^* x_j^*}.
$$
Whenever $x_i^* \ne x_j^*$, cancelling $x_j^* - x_i^*$ yields $x_i^* x_j^* e_{m-2}(x^*_{-i,-j}) = \mu$.

Suppose for contradiction that $x^*$ has at least three distinct coordinates; by relabeling, assume $x_1^* < x_2^* < x_3^*$. For each $\ell \in \{1, 2, 3\}$, let $\{p, q\} = \{1, 2, 3\} \setminus \{\ell\}$. Multiplying $x_p^* x_q^* e_{m-2}(x^*_{-p,-q}) = \mu$ gives
$$
x_1^* x_2^* x_3^* \cdot \frac{e_{m-2}(x_\ell^*, x_4^*, \dots, x_n^*)}{x_\ell^*} = \mu.
$$
Expanding $e_{m-2}(x_\ell^*, x_4^*, \dots, x_n^*) = A + B x_\ell^*$, where $A := e_{m-2}(x_4^*, \dots, x_n^*)$ and $B := e_{m-3}(x_4^*, \dots, x_n^*)$, yields
$$
x_1^* x_2^* x_3^* \left(\frac{A}{x_\ell^*} + B\right) = \mu \qquad \text{for } \ell = 1, 2, 3.
$$
Because $2 \le m \le n - 1$, we have $0 \le m - 2 \le n - 3$, so $A$ is a nonempty sum of products of strictly positive numbers (for $n = 3, m = 2$, $A = e_0(\emptyset) = 1$). Hence $x_1^* x_2^* x_3^* A > 0$, forcing $1/x_1^* = 1/x_2^* = 1/x_3^*$, a contradiction.

Thus $x^*$ takes at most two distinct values; since they are not all equal, it takes exactly two: say $b^* > 1$ with multiplicity $r \in \{1, \dots, n - 1\}$ and $a^* \in (0, 1)$ with multiplicity $s = n - r$ (since $s a^* + r b^* = n$). Writing $b^* = 1 + w^*$ forces $w^* > 0$, $a^* = 1 - rw^*/s > 0$, and $w^* < s/r$.

**Property 1.** Since $f(1) = 0$ and $f'(x) = 1 - 1/x$, we have $f(x) > 0$ for all $x > 0$ with $x \ne 1$. Using $\sum_i (x_i^* - 1) = 0$ and $-\sum_i \ln x_i^* = \alpha$,
$$
r f(b^*) + s f(a^*) = \sum_{i=1}^n (x_i^* - 1 - \ln x_i^*) = \alpha. \tag{3}
$$
Since $s f(a^*) > 0$, it follows that $r f(1 + w^*) < \alpha$.

**Property 2.** Write $a(w) = 1 - rw/s$ and $b(w) = 1 + w$. By the chain rule and symmetry,
$$
\frac{d}{dw} e_m\bigl(a(w)^s, b(w)^r\bigr) = r e_{m-1}(a^s, b^{r-1}) + s\left(-\frac{r}{s}\right) e_{m-1}(a^{s-1}, b^r) = r\bigl(e_{m-1}(a^s, b^{r-1}) - e_{m-1}(a^{s-1}, b^r)\bigr).
$$
Expanding each term with respect to one copy of $a$ or $b$ respectively,
$$
e_{m-1}(a^s, b^{r-1}) = e_{m-1}(a^{s-1}, b^{r-1}) + a\, e_{m-2}(a^{s-1}, b^{r-1}),
\qquad
e_{m-1}(a^{s-1}, b^r) = e_{m-1}(a^{s-1}, b^{r-1}) + b\, e_{m-2}(a^{s-1}, b^{r-1}).
$$
Subtracting and using $a - b = -(1 + r/s) w = -\frac{n}{s} w$, we obtain
$$
\frac{d}{dw} e_m\bigl(a(w)^s, b(w)^r\bigr) = -\frac{r n}{s} w\, e_{m-2}(a^{s-1}, b^{r-1}). \tag{4}
$$
Since $\binom{n}{m} = \frac{n(n-1)}{m(m-1)}\binom{n-2}{m-2}$, dividing $(4)$ by $\binom{n}{m}$ gives the exact derivative identity
$$
g_{n,m,r}'(w) = -\frac{r m(m-1)}{(n-1) s} w \cdot \frac{e_{m-2}(a^{s-1}, b^{r-1})}{\binom{n-2}{m-2}}. \tag{5}
$$
For $w \in (0, s/r)$, we have $a(w) > 0$, $b(w) > 0$, and $0 \le m - 2 \le n - 2$, so $e_{m-2}(a^{s-1}, b^{r-1}) > 0$ and thus $g_{n,m,r}'(w) < 0$. $\square$

---

### Lemma 3 (Derivative and Extension Bound for Two-Value Vectors)
Keep the notation of Lemma 2, and let $S^* := s(a^* - 1)^2 + r(b^* - 1)^2 = \frac{r n}{s}(w^*)^2$.
1. **Variance bounds.** For every $u > -1$ with $u \ne 0$,
   $$
   \phi(u) := \frac{f(1+u)}{u^2} = \int_0^1 \frac{v}{1 + u v}\,dv. \tag{6}
   $$
   Hence $\phi$ is strictly decreasing on $(-1, \infty)$ and satisfies $\phi(u) \ge \frac{1}{2(1 + w^*)}$ for all $u \in (-1, w^*]$. Consequently,
   $$
   S^* \le 2(1 + w^*)\alpha, \tag{7}
   $$
   and for any $R_1 \in \{1, \dots, r\}$ and any $t \ge 0$ satisfying $f(1 + t) \ge \alpha / R_1$, we have $w^* < t$ and
   $$
   S^* \le R_1 t^2. \tag{8}
   $$
2. **$a^2$-extension criterion.** If
   $$
   \frac{S^* n}{(n - m + 2)(n - m + 1)(a^*)^2} \le 1, \tag{9}
   $$
   then $g_{n,m,r}(w^*) > R(n, m)$.
3. **$b^2$-extension criterion.** If $r \ge m$ and
   $$
   \frac{S^* n}{(r - m + 2)(r - m + 1)} \le 1, \tag{10}
   $$
   then $g_{n,m,r}(w^*) > R(n, m)$.

*Proof.* **Part 1.** Since $f(1+u) = \int_0^u \frac{z}{1+z}\,dz$, substituting $z = uv$ yields $(6)$. Because $v \ge 0$ and $1 + uv > 0$ for $u > -1$ and $v \in [0, 1]$, $\phi(u)$ is strictly decreasing in $u$. For all $u \in (-1, w^*]$ and $v \in [0, 1]$, since $w^* > 0$, we have $1 + uv \le 1 + w^* v \le 1 + w^*$, so $\phi(u) \ge \int_0^1 \frac{v}{1+w^*}\,dv = \frac{1}{2(1+w^*)}$. Multiplying by $u^2$ and summing over all $n$ coordinates of $x^*$ using $(3)$ gives
$$
S^* = \sum_{i=1}^n (x_i^* - 1)^2 \le \frac{1}{\phi(w^*)} \sum_{i=1}^n f(x_i^*) = \frac{\alpha}{\phi(w^*)} \le 2(1 + w^*)\alpha,
$$
proving $(7)$. If $R_1 \le r$ and $f(1 + t) \ge \alpha / R_1$, then by Lemma 2(1), $f(1 + w^*) < \alpha / r \le \alpha / R_1 \le f(1 + t)$. Since $f(1+u)$ is strictly increasing on $[0, \infty)$, $w^* < t$, so $\phi(w^*) > \phi(t) = f(1+t)/t^2 \ge \alpha/(R_1 t^2)$, and hence $S^* \le \alpha/\phi(w^*) < R_1 t^2$, proving $(8)$.

**Part 2.** Fix $w \in [0, w^*]$, and regard $M_0 = \{a^{s-1}, b^{r-1}\}$ as a sub-multiset of $M_1 = \{a^s, b^r\}$ of size $n - 2$ inside $n$ elements. For each $(m-2)$-element subset $T \subseteq M_0$, the complement $M_1 \setminus T$ has size $n - m + 2$, and every element of $M_1 \setminus T$ is at least $a(w)$. Extending $T$ by any $2$-element subset $\{u, v\} \subseteq M_1 \setminus T$ yields an $m$-element subset $U = T \cup \{u, v\} \subseteq M_1$ of product at least $a(w)^2 \prod_{z \in T} z$. Each $m$-element subset $U \subseteq M_1$ arises in this way from at most $\binom{m}{2}$ subsets $T \subset U$. Summing over all pairs $(T, \{u, v\})$ gives
$$
\binom{m}{2} e_m(a^s, b^r) \ge a(w)^2 \binom{n - m + 2}{2} e_{m-2}(a^{s-1}, b^{r-1}).
$$
Dividing by $\binom{m}{2}\binom{n}{m} = \binom{n}{2}\binom{n-2}{m-2}$ gives
$$
g_{n,m,r}(w) \ge a(w)^2 \frac{(n - m + 2)(n - m + 1)}{n(n-1)} \cdot \frac{e_{m-2}(a^{s-1}, b^{r-1})}{\binom{n-2}{m-2}}.
$$
Combining this with $(5)$ and using $a(w) \ge a^*$ for all $w \in [0, w^*]$,
$$
-\frac{g_{n,m,r}'(w)}{g_{n,m,r}(w)} \le \frac{r m(m-1) n}{s (n - m + 2)(n - m + 1)(a^*)^2}\, w.
$$
Integrating from $w = 0$ (where $g_{n,m,r}(0) = 1$) to $w = w^*$ and recalling $S^* = \frac{r n}{s}(w^*)^2$,
$$
-\ln g_{n,m,r}(w^*) \le \frac{m(m-1)}{2n} \cdot \frac{S^* n}{(n - m + 2)(n - m + 1)(a^*)^2}.
$$
If $(9)$ holds, then $-\ln g_{n,m,r}(w^*) \le \frac{m(m-1)}{2n} < -\ln R(n, m)$ by $(2)$, so $g_{n,m,r}(w^*) > R(n, m)$.

**Part 3.** Assume $r \ge m$. Each $(m-2)$-element subset $T \subseteq M_0$ uses at most $m - 2$ copies of $b$, so $M_1 \setminus T$ contains at least $r - m + 2 \ge 2$ copies of $b$. Extending $T$ by any $2$ of these copies of $b$ yields an $m$-element subset $U \subseteq M_1$ of product $b(w)^2 \prod_{z \in T} z \ge \prod_{z \in T} z$ (since $b(w) = 1 + w \ge 1$). Again each $U$ is formed at most $\binom{m}{2}$ times, so
$$
\binom{m}{2} e_m(a^s, b^r) \ge \binom{r - m + 2}{2} e_{m-2}(a^{s-1}, b^{r-1}).
$$
Dividing by $\binom{m}{2}\binom{n}{m} = \binom{n}{2}\binom{n-2}{m-2}$, combining with $(5)$, and integrating from $0$ to $w^*$ yields
$$
-\ln g_{n,m,r}(w^*) \le \frac{m(m-1)}{2n} \cdot \frac{S^* n}{(r - m + 2)(r - m + 1)}.
$$
If $(10)$ holds, then by $(2)$, $-\ln g_{n,m,r}(w^*) \le \frac{m(m-1)}{2n} < -\ln R(n, m)$, so $g_{n,m,r}(w^*) > R(n, m)$. $\square$

*Remark (interval-checking form of Lemma 3).* For any fixed $n \ge n_{\min}$, $\alpha \le \alpha_0$, and $2 \le m \le m_{\max}$:
- For any $r \in [R_1, R_2]$ with $R_2 < n_{\min}$, choosing $t$ with $f(1+t) \ge \alpha_0 / R_1$ gives $S^* \le R_1 t^2$ by $(8)$ and $a^* = 1 - \frac{r w^*}{n-r} \ge 1 - \frac{R_2 t}{n_{\min} - R_2}$ (and also, since $(1 - a^*)^2 = \frac{r}{n(n-r)} S^*$, we have $a^* \ge 1 - \sqrt{\frac{R_2 R_1 t^2}{n_{\min}(n_{\min} - R_2)}}$). Thus verifying $(9)$ with $n = n_{\min}$, $m = m_{\max}$, $S^* = R_1 t^2$, and $a^* = a_{\mathrm{lb}}$ certifies $(9)$ for all $n \ge n_{\min}$, $m \le m_{\max}$, and $r \in [R_1, R_2]$.
- For any $r \in [R_1, n/2)$ with $R_1 \ge 1$, we have $\frac{r}{n-r} < 1$, so $(1 - a^*)^2 = \frac{r}{n(n-r)} S^* < \frac{S^*}{n} \le \frac{R_1 t^2}{n_{\min}}$; thus checking $(9)$ with $n = n_{\min}$, $m = m_{\max}$, $S^* = R_1 t^2$, and $a_{\mathrm{lb}} = 1 - \sqrt{R_1 t^2 / n_{\min}}$ covers all $n \ge n_{\min}$ and all $r \in [R_1, n/2)$.
- For any $r \in [n/2, n - 1]$ (with $n_{\min}/2 \ge m_{\max}$), choosing $w_b$ with $f(1 + w_b) \ge \frac{2\alpha_0}{n_{\min}}$ gives $w^* < w_b$ (since $f(1+w^*) < \alpha_0/r \le 2\alpha_0/n_{\min}$) and $S^* \le 2\alpha_0(1 + w_b)$ by $(7)$. Since $\frac{4 S_b}{n(1 - 2(m_{\max}-2)/n)(1 - 2(m_{\max}-1)/n)}$ is strictly decreasing in $n$ for $n > 2 m_{\max}$, verifying $(10)$ at $n = n_{\min}$ with $r = n_{\min}/2$, $m = m_{\max}$, and $S^* = 2\alpha_0(1 + w_b)$ certifies $(10)$ for all $n \ge n_{\min}$, $m \le m_{\max}$, and $r \in [n/2, n - 1]$.

Note that in every case below, $m \le m_{\max} < n$, so Lemma 2 applies directly whenever $m < 2\alpha + 1$.

---

## 3. Known Lower Bounds on $\mathcal{R}(n)$

Let $\mathcal{H}$ denote the set of known Hadamard orders constructed in Brent–Osborn–Smith (`arXiv:1211.3248v3`, §5). We use only the following four facts from `arXiv:1211.3248v3`, writing $h = \max\{x \in \mathcal{H} \mid x \le n\}$ and $d = n - h$:

- **(B1) Small orders:** Every multiple of $4$ with $4 \le h \le 664$ lies in $\mathcal{H}$ (`1211.3248v3`, L1448–1452). Hence every $n \in [4, 667]$ satisfies $0 \le d \le 3$.
- **(B2) Small-$d$ bound (`cor:small_d`, L855–864):** If $1 \le d \le 3$, $h \in \mathcal{H}$, $h \ge 4$, and $n = h + d$, then $\mathcal{R}(n) > \bigl(\frac{2}{\pi e}\bigr)^{d/2}$, so $\mathcal{R}(n)^2 > e^{-d \ln(\pi e / 2)}$.
- **(B3) Uniform bound (`thm:no_exceptions`, L1544–1547):** For every $n \in \mathbb{N}$, $\mathcal{R}(n) > 0.07 \cdot (0.352)^d$. Since $-2\ln(0.07) < 5.32$ and $-2\ln(0.352) < 2.09$ (certified in [verify.py](verify.py)), we have
  $$
  \mathcal{R}(n)^2 > e^{-(5.32 + 2.09 d)}. \tag{11}
  $$
- **(B4) Gap bound (`lemma:hadregion` L1386–1389, Table 1 L1515–1538, and proof of `thm:no_exceptions` L1554–1566):** For every $n \ge 668$, at least one of the following holds:
  1. $6 d^3 \le h$ (this holds automatically for all $n \ge 60480$);
  2. $n + 1 \in \mathcal{H}$; or
  3. $n = h + d$ lies in one of the $13$ intervals in Table 1 of `1211.3248v3`:
     - $h \in \{664, 712, 888, 1000, 1128, 1240\}$ with $d \le 6$ (all having $n \le 1246$);
     - $(h, d_{\max}) \in \{(2868, 10), (5744, 14), (10048, 14), (23980, 18), (47964, 22), (53732, 26), (60456, 22)\}$, each with $n \ge h + 4$.

*(Remark: If any new Hadamard order is discovered in $(h, n]$, the true gap $d$ only decreases, so (B2), (B3), and the upper bounds on $d$ in (B4) remain unconditionally valid.)*

We also use two elementary submatrix constructions for Hadamard matrices:
- **(H1) Deleting 1 row and 1 column:** If $n + 1 \in \mathcal{H}$, let $H$ be a Hadamard matrix of order $h = n + 1$. Since $H^{-1} = h^{-1} H^\top$, Jacobi's complementary minor identity implies that deleting any row and column leaves an $n \times n$ $\{\pm 1\}$-matrix of determinant magnitude $h^{h/2} \cdot h^{-1} \cdot 1 = (n+1)^{(n-1)/2}$. Thus $D(n) \ge (n+1)^{(n-1)/2}$ and
  $$
  \mathcal{R}(n)^2 \ge \frac{(n+1)^{n-1}}{n^n} = \exp\bigl(-(n\ln n - (n-1)\ln(n+1))\bigr). \tag{12}
  $$
  In particular, since $\ln(1 + 1/n) > 0$, we have $n\ln n - (n-1)\ln(n+1) = \ln(n+1) - n\ln(1+1/n) < \ln(n+1)$.
- **(H2) Deleting 2 rows and 2 columns:** If $n + 2 \in \mathcal{H}$ with $h = n + 2 \ge 4$, let $H$ be a Hadamard matrix of order $h$. Negating rows and columns as needed (which preserves all $|\det|$ of submatrices), assume row $1$ is all $+1$. Orthogonality of rows $1$ and $2$ forces row $2$ to contain $h/2 \ge 2$ entries $+1$ and $h/2 \ge 2$ entries $-1$, so selecting rows $\{1, 2\}$ and two columns where row $2$ is $(+1, -1)$ gives a $2 \times 2$ submatrix $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ with $|\det| = 2$. By Jacobi's complementary minor identity (using $H^{-1} = h^{-1} H^\top$), its complementary $n \times n$ submatrix has $|\det| = h^{h/2} \cdot h^{-2} \cdot 2 = 2(n+2)^{(n-2)/2}$. Thus
  $$
  \mathcal{R}(n)^2 \ge \frac{4(n+2)^{n-2}}{n^n} = \exp\bigl(-(n\ln n - (n-2)\ln(n+2) - 2\ln 2)\bigr). \tag{13}
  $$

---

## 4. Verification of All Orders $n \ge 1$

By Lemma 1, for each $n$ with $\mathcal{R}(n)^2 \ge e^{-\alpha}$, every $m \ge 2\alpha + 1$ (including all $2 \le m \le n$ when $\alpha = 0$) is already proved. It remains to check $2 \le m < 2\alpha + 1$ across five exhaustive regimes.

### Regime 1: $n \ge 3072$ (all infinite orders)

Set $y := (n/6)^{1/3} \ge (3072/6)^{1/3} = 8$ and $\alpha(n) := 5.32 + 2.09 y$. We first verify $\mathcal{R}(n)^2 > e^{-\alpha(n)}$ in all three subcases of (B4):
- If $6d^3 \le h$, then $6d^3 \le h < n$, so $d < y$, and (B3) gives $\mathcal{R}(n)^2 > e^{-(5.32 + 2.09 d)} > e^{-\alpha(n)}$.
- If $n + 1 \in \mathcal{H}$, then by (H1), $\mathcal{R}(n)^2 \ge e^{-\ln(n+1)}$. Since $n + 1 = 6y^3 + 1 < 7y^3$, we have $\ln(n+1) - 2.09 y < \ln 7 + 3\ln y - 2.09 y$. Its derivative $3/y - 2.09$ is negative for all $y \ge 8$, and at $y = 8$ we have $\ln 7 + 3\ln 8 - 2.09 \cdot 8 < 5.32$ (certified in [verify.py](verify.py)). Hence $\ln(n+1) < \alpha(n)$.
- If $n$ lies in one of the $7$ Table 1 rows with $h \ge 2868$ (namely $h \in \{5744, 10048, 23980, 47964, 53732, 60456\}$ have $n \ge h + 4 \ge 5748 > 3072$; $h = 2868$ has $n \ge 2872$ and is checked directly below too), each row is verified directly by the interval form of Lemma 3 in [verify.py](verify.py) (all $a^2$ and $b^2$ ratios are $< 0.33$).

Now suppose $\mathcal{R}(n)^2 > e^{-\alpha(n)}$ and $2 \le m < m(n) := 2\alpha(n) + 1 = 11.64 + 4.18 y$. Note $m(n) < 6y^3 = n$ for all $y \ge 8$ (at $y = 8$: $45.08 < 3072$, and $4.18 < 18y^2$). Define
$$
t_1(n) := \alpha(n) + \ln(\alpha(n) + 2) + 2.
$$
**Claim:** $f(1 + t_1(n)) \ge \alpha(n)$ for every $\alpha \ge 0$. Indeed, $t_1 - \ln(1 + t_1) \ge \alpha \iff e^2(\alpha + 2) \ge 1 + t_1 = \alpha + 3 + \ln(\alpha + 2)$. Since $e > 2$ gives $e^2 > 4$ and $\ln(\alpha + 2) \le \alpha + 1$ for all $\alpha \ge 0$, we have $e^2(\alpha + 2) > 4\alpha + 8 > 2\alpha + 4 \ge \alpha + 3 + \ln(\alpha + 2)$. $\square$

We apply Lemma 3 with $R_1 = 1$ (so $S^* \le t_1(n)^2$ by $(8)$) on $r \in [1, n/2)$ and the $b^2$-bound on $r \in [n/2, n-1]$:
- **Subcase $1 \le r < n/2$:** Using $a^* \ge 1 - t_1(n)/\sqrt{n}$, Lemma 3(2) requires
  $$
  Q_a(y) := \frac{t_1(n)^2 / n}{\bigl(1 - (m(n) - 2)/n\bigr)\bigl(1 - (m(n) - 1)/n\bigr)\bigl(1 - t_1(n)/\sqrt{n}\bigr)^2} \le 1.
  $$
  Verify monotonicity for $y \ge 8$:
  - $t_1(n)/y = 5.32/y + 2.09 + \frac{\ln(7.32 + 2.09 y) + 2}{y}$ is strictly decreasing, because $\frac{d}{dy}\frac{\ln(c + by) + 2}{y} = \frac{by/(c+by) - \ln(c+by) - 2}{y^2} < \frac{1 - 2}{y^2} < 0$ for all $c, b, y > 0$ with $c + by \ge 1$.
  - Therefore $t_1(n)/\sqrt{n} = \frac{t_1(n)}{y} \cdot \frac{1}{\sqrt{6y}}$ and $t_1(n)^2 / n = \frac{t_1(n)^2}{y^2} \cdot \frac{1}{6y}$ are both strictly decreasing in $y$.
  - Also $m(n)/n = \frac{11.64 + 4.18 y}{6y^3}$ is strictly decreasing in $y$ (and $< 1$ at $y = 8$), so $1 - (m(n)-2)/n$ and $1 - (m(n)-1)/n$ are positive and strictly increasing in $y$.
  - Hence $Q_a(y)$ is strictly decreasing for $y \ge 8$ (provided $t_1(3072)/\sqrt{3072} < 1$). [verify.py](verify.py) certifies in exact rational arithmetic that $t_1(3072)/\sqrt{3072} < 1/2$ and $Q_a(8) < 1$ (numerically $\approx 0.958$).
- **Subcase $n/2 \le r \le n - 1$:** For any $u \in [0, 1]$, $(6)$ gives $f(1+u) = u^2 \int_0^1 \frac{v}{1+uv}\,dv \ge u^2 \int_0^1 \frac{v}{2}\,dv = u^2/4$. Setting $w_b(n) := 2\sqrt{2\alpha(n)/n}$, provided $w_b(n) \le 1$, we have $f(1 + w_b(n)) \ge 2\alpha(n)/n \ge \alpha(n)/r > f(1 + w^*)$, so $w^* < w_b(n)$ and $S^* \le 2\alpha(n)(1 + w_b(n))$ by $(7)$. Lemma 3(3) requires
  $$
  Q_b(y) := \frac{8\alpha(n)(1 + w_b(n)) / n}{\bigl(1 - 2(m(n) - 2)/n\bigr)\bigl(1 - 2(m(n) - 1)/n\bigr)} \le 1.
  $$
  Since $\alpha(n)/n = \frac{5.32 + 2.09 y}{6y^3}$ and $m(n)/n$ are both strictly decreasing for $y \ge 8$, both $w_b(n)$ and $Q_b(y)$ are strictly decreasing for $y \ge 8$. [verify.py](verify.py) certifies $w_b(8) \le 1$ and $Q_b(8) < 1$ (numerically $\approx 0.075$).

Thus $(1)$ holds for all $n \ge 3072$ and all $2 \le m \le n$.

### Regime 2: $1297 \le n \le 3071$

By (B4), either $n$ lies in the Table 1 row $h = 2868$ ($n \ge 2872, d \le 10$, already certified above with $\alpha \le 26.22, m \le 53$), or $n + 1 \in \mathcal{H}$ (giving $\alpha < \ln(3072) < 19.95$ by (H1)), or $6d^3 \le h < n \le 3071 < 6 \cdot 8^3$ (forcing $d \le 7$, hence $\alpha \le 5.32 + 2.09 \cdot 7 = 19.95$ by (B3)). Setting $\alpha_0 = 19.95$ and $m_{\max} = \lfloor 2\alpha_0 + 1 \rfloor = 40$, [verify.py](verify.py) certifies the interval form of Lemma 3 at $n_{\min} = 1297$ across $[1,1], [2,3], [4,7], [8,15], [16,31], [32, n/2), [n/2, n-1]$ (max ratio $< 0.46 < 1$).

### Regime 3: $668 \le n \le 1296$

By (B4), either $n$ lies in one of the six Table 1 rows $h \in \{664, 712, 888, 1000, 1128, 1240\}$ (all with $d \le 6$), or $n + 1 \in \mathcal{H}$ (giving $\alpha < \ln(1297) < 17.86$ by (H1)), or $6d^3 \le h < n \le 1296 = 6 \cdot 6^3$ (forcing $d^3 < 216$, hence $d \le 5 < 6$). In every case $\alpha \le \alpha_0 = 5.32 + 2.09 \cdot 6 = 17.86$ and $m_{\max} = 36$. [verify.py](verify.py) certifies the interval form of Lemma 3 at $n_{\min} = 668$ across $[1,1], [2,3], [4,7], [8,15], [16,31], [32,63], [64,127], [128, n/2), [n/2, n-1]$ (max ratio $< 0.78 < 1$).

### Regime 4: $100 \le n \le 667$

By (B1), $0 \le d \le 3$. By Lemma 1 (for $d = 0$) and (B2) (for $1 \le d \le 3$), $\mathcal{R}(n)^2 > e^{-\alpha_0}$ with $\alpha_0 := 3\ln(\pi e / 2) < 4.356$ and $m_{\max} = \lfloor 2\alpha_0 + 1 \rfloor = 9$. [verify.py](verify.py) certifies the interval form of Lemma 3 at $n_{\min} = 100$ across $[1,1], [2,3], [4,7], [8,15], [16,31], [32, n/2), [n/2, n-1]$ (max ratio $< 0.72 < 1$).

### Regime 5: $1 \le n \le 99$

- **$n = 1$:** only $m = 1$, already proved.
- **$n \equiv 0 \pmod 4$:** by (B1), $n \in \mathcal{H}$, so $\alpha = 0$, proved for all $2 \le m \le n$ by Lemma 1.
- **$n = 2$:** $n + 2 = 4 \in \mathcal{H}$, so (H2) gives $D(2) \ge 2$ (hence $D(2) = 2$), and for $m = 2$, $E(\det(M)^2) = 4 > 2 = 2!$.
- **$n = 5$:** the explicit $\{\pm 1\}$-matrix
  $$
  A_5 = \begin{pmatrix}
  1 & 1 & 1 & 1 & 1 \\
  1 & 1 & 1 & -1 & -1 \\
  1 & 1 & -1 & 1 & -1 \\
  1 & -1 & 1 & 1 & -1 \\
  1 & -1 & -1 & -1 & 1
  \end{pmatrix}
  $$
  has $|\det(A_5)| = 48$ (certified by exact Leibniz expansion over all $5! = 120$ permutations in [verify.py](verify.py)). Hence $\mathcal{R}(5)^2 \ge 48^2 / 5^5 = e^{-\alpha}$ with $\alpha = 5\ln 5 - 2\ln 48 < 1/2$ (certified in [verify.py](verify.py)). Since $2\alpha + 1 < 2$, Lemma 1 covers all $2 \le m \le 5$.
- **All remaining $n \in [3, 99]$:** assign $\alpha$ as follows:
  - $n \equiv 3 \pmod 4$ ($3 \le n \le 99$): since $n + 1 \in \mathcal{H}$ by (B1), use (H1) to set $\alpha = n\ln n - (n-1)\ln(n+1)$.
  - $n \in \{6, 10, 14, 18\}$: since $n + 2 \in \mathcal{H}$ by (B1), use (H2) to set $\alpha = n\ln n - (n-2)\ln(n+2) - 2\ln 2$.
  - $n \equiv 1 \pmod 4$, $9 \le n \le 97$: by (B1) and (B2) ($d = 1$), set $\alpha = \ln(\pi e / 2)$.
  - $n \equiv 2 \pmod 4$, $22 \le n \le 98$: by (B1) and (B2) ($d = 2$), set $\alpha = 2\ln(\pi e / 2)$.

  By Lemma 1, every $m \ge 2\alpha + 1$ holds. For every remaining $m$ with $2 \le m < 2\alpha + 1$:
  - If $m = n$, we certify $R(n, n) < e^{-\alpha}$ (i.e., $\ln R(n, n) < -\alpha$) directly in exact rational arithmetic.
  - If $2 \le m \le n - 1$, by Lemma 2 it suffices to check every $r \in \{1, \dots, n - 1\}$: for each $r$, [verify.py](verify.py) finds a rational $t \in (0, s/r)$ such that
    $$
    -\bigl(s \ln_{\mathrm{hi}}(1 - rt/s) + r \ln_{\mathrm{hi}}(1 + t)\bigr) \ge \alpha_{\mathrm{hi}} \ge \alpha,
    $$
    where $\ln_{\mathrm{hi}}(x) \ge \ln x$ is a certified rational upper bound. Since the true extremizer $w^*$ satisfies $-(s\ln(1 - rw^*/s) + r\ln(1 + w^*)) = \alpha$ and $w \mapsto -(s\ln(1 - rw/s) + r\ln(1 + w))$ is strictly increasing on $[0, s/r)$ (its derivative is $r f'(1+w) - r f'(1 - rw/s) > 0$), this certifies $w^* \le t$. By Lemma 2(2), $g_{n,m,r}(w^*) \ge g_{n,m,r}(t)$, and [verify.py](verify.py) verifies the exact rational inequality $g_{n,m,r}(t) > R(n, m)$ for every $(n, m, r)$ (minimum ratio over all pairs is $> 1.0065$ at $n = 18, m = 2, r = 1$).

Combining Regimes 1–5 with the case $m = 1$ completes the proof of `conj:conj_lowerbd` for all $n \ge 1$ and all $1 \le m \le n$. $\blacksquare$

---

## References

1. R. P. Brent and J. H. Osborn, *On minors of maximal determinant matrices*, `arXiv:1208.3819v3` [math.CO] (2012/2013); *J. Integer Seq.* **16** (2013), Article 13.4.2, 30 pp.
2. R. P. Brent, J. H. Osborn, and W. D. Smith, *Lower bounds on maximal determinants of $\pm 1$ matrices via the probabilistic method*, `arXiv:1211.3248v3` (2012/2013), 32 pp.
