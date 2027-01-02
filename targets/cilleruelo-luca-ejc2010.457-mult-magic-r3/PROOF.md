# Asymptotic Estimate for $3 \times 3$ Multiplicative Magic Squares (Problem 3, $r = 3$)

**Target:** Problem 3 (order $r = 3$) of Javier Cilleruelo and Florian Luca, *"On multiplicative magic squares"*, *The Electronic Journal of Combinatorics* **17** (`2010`), `#N8`, pp. `1–8` (`doi:10.37236/457`; pre-2018 VoR PDF SHA-256 `04dbd0a6477616fb11a03fd3070b13d64fa08529ff4724ad44b6fc790809d76f`, no CC-BY badge printed on p. 1).

**Main Theorem.** *Let $N_3(x)$ denote the number of ordered $3 \times 3$ matrices $X = [x_{ij}]_{1 \le i,j \le 3}$ with distinct positive integer entries such that all three rows, all three columns, and both main diagonals have the same product $p(X) \le x$, and let $N_3^{D_4}(x)$ denote the number of equivalence classes of such squares under the dihedral symmetry group $D_4$ of order $8$. Then as $x \to \infty$,*
$$N_3(x) = \frac{1}{54\pi^4}\, x^{1/3} (\log x)^4 + O\!\left(x^{1/3} (\log x)^3\right), \qquad N_3^{D_4}(x) = \frac{1}{432\pi^4}\, x^{1/3} (\log x)^4 + O\!\left(x^{1/3} (\log x)^3\right).$$

*(Scope: this resolves Problem 3 for $r = 3$. Problems 1 and 2 on p. 3 and Problem 3 for $r \ge 4$ remain open.)*

---

## 1. Exact Bijection onto Reduced 5-Tuples

Let $\mathcal{M}_3(x)$ be the set of **all** ordered $3 \times 3$ matrices $X = [x_{ij}]_{1 \le i,j \le 3}$ of positive integers (temporarily allowing repeated entries) whose three rows, three columns, and two main diagonals share a common product $p(X) \le x$. Let
$$\mathcal{P}(Y) := \left\{ (d, a_1, a_2, b_1, b_2) \in \mathbb{Z}_{\ge 1}^5 : \gcd(a_1, a_2) = 1,\; \gcd(b_1, b_2) = 1,\; d a_1 a_2 b_1 b_2 \le Y \right\}.$$

**Lemma 1 (Bijection).** *For every real $x \ge 1$, setting $Y := \lfloor x^{1/3} \rfloor$, the map $\Phi : \mathcal{P}(Y) \to \mathcal{M}_3(x)$ defined by*
$$\Phi(d, a_1, a_2, b_1, b_2) := \begin{pmatrix}
d a_1^2 b_1 b_2 & d a_2^2 b_2^2 & d a_1 a_2 b_1^2 \\
d a_2^2 b_1^2 & d a_1 a_2 b_1 b_2 & d a_1^2 b_2^2 \\
d a_1 a_2 b_2^2 & d a_1^2 b_1^2 & d a_2^2 b_1 b_2
\end{pmatrix}$$
*is a bijection, with magic product $p(\Phi(d, a_1, a_2, b_1, b_2)) = (d a_1 a_2 b_1 b_2)^3$.*

*Proof.*
- **Well-definedness:** Every entry of $X = \Phi(d, a_1, a_2, b_1, b_2)$ is a positive integer. Set $m := d a_1 a_2 b_1 b_2$. Direct multiplication confirms all 8 lines equal $m^3 = d^3 a_1^3 a_2^3 b_1^3 b_2^3$:
  - Row 1: $(d a_1^2 b_1 b_2)(d a_2^2 b_2^2)(d a_1 a_2 b_1^2) = d^3 a_1^3 a_2^3 b_1^3 b_2^3$.
  - Row 2: $(d a_2^2 b_1^2)(d a_1 a_2 b_1 b_2)(d a_1^2 b_2^2) = d^3 a_1^3 a_2^3 b_1^3 b_2^3$.
  - Row 3: $(d a_1 a_2 b_2^2)(d a_1^2 b_1^2)(d a_2^2 b_1 b_2) = d^3 a_1^3 a_2^3 b_1^3 b_2^3$.
  - Col 1: $(d a_1^2 b_1 b_2)(d a_2^2 b_1^2)(d a_1 a_2 b_2^2) = d^3 a_1^3 a_2^3 b_1^3 b_2^3$.
  - Col 2: $(d a_2^2 b_2^2)(d a_1 a_2 b_1 b_2)(d a_1^2 b_1^2) = d^3 a_1^3 a_2^3 b_1^3 b_2^3$.
  - Col 3: $(d a_1 a_2 b_1^2)(d a_1^2 b_2^2)(d a_2^2 b_1 b_2) = d^3 a_1^3 a_2^3 b_1^3 b_2^3$.
  - Main diag: $(d a_1^2 b_1 b_2)(d a_1 a_2 b_1 b_2)(d a_2^2 b_1 b_2) = d^3 a_1^3 a_2^3 b_1^3 b_2^3$.
  - Anti-diag: $(d a_1 a_2 b_1^2)(d a_1 a_2 b_1 b_2)(d a_1 a_2 b_2^2) = d^3 a_1^3 a_2^3 b_1^3 b_2^3$.

  Since $m \in \mathbb{Z}_{\ge 1}$, we have $p(X) = m^3 \le x \iff m \le \lfloor x^{1/3} \rfloor = Y$, so $X \in \mathcal{M}_3(x)$.

- **Injectivity:** Given $X = \Phi(d, a_1, a_2, b_1, b_2)$, we have $x_{22} = d a_1 a_2 b_1 b_2$, $x_{11} / x_{22} = a_1 / a_2$, and $x_{13} / x_{22} = b_1 / b_2$. Because $a_1, a_2, b_1, b_2 \in \mathbb{Z}_{\ge 1}$ with $\gcd(a_1, a_2) = \gcd(b_1, b_2) = 1$, these two positive reduced fractions uniquely determine the ordered pairs $(a_1, a_2)$ and $(b_1, b_2)$, and then $d = x_{22} / (a_1 a_2 b_1 b_2)$ is uniquely determined.

- **Surjectivity:** Let $X = [x_{ij}] \in \mathcal{M}_3(x)$ have magic product $P = p(X) \le x$, and put $m := x_{22} \ge 1$, $a := x_{11} \ge 1$, $c := x_{13} \ge 1$. Multiplying row 2, column 2, and both main diagonals gives
  $$P^4 = (x_{21} x_{22} x_{23})(x_{12} x_{22} x_{32})(x_{11} x_{22} x_{33})(x_{13} x_{22} x_{31}) = \left(\prod_{1 \le i,j \le 3} x_{ij}\right) m^3 = P^3 m^3.$$
  Since $P \ge 1$, we obtain $P = m^3$, and $m^3 \le x$ implies $m \le Y$. From the 8 line equations, the remaining entries are uniquely forced:
  - $x_{33} = P / (x_{11} x_{22}) = m^2 / a$ and $x_{31} = P / (x_{13} x_{22}) = m^2 / c$;
  - $x_{12} = P / (x_{11} x_{13}) = m^3 / (ac)$ and $x_{32} = P / (x_{12} x_{22}) = ac / m$;
  - $x_{21} = P / (x_{11} x_{31}) = cm / a$ and $x_{23} = P / (x_{13} x_{33}) = am / c$.

  Write the positive rationals $a / m = a_1 / a_2$ and $c / m = b_1 / b_2$ in unique lowest terms with $a_1, a_2, b_1, b_2 \in \mathbb{Z}_{\ge 1}$ and $\gcd(a_1, a_2) = \gcd(b_1, b_2) = 1$. For each prime $p$, let $c_p := v_p(m) \in \mathbb{Z}_{\ge 0}$, $u_p := v_p(a) - c_p = v_p(a_1) - v_p(a_2) \in \mathbb{Z}$, and $v_p := v_p(c) - c_p = v_p(b_1) - v_p(b_2) \in \mathbb{Z}$. Since $\gcd(a_1, a_2) = \gcd(b_1, b_2) = 1$, at most one of $v_p(a_1), v_p(a_2)$ is nonzero, so $v_p(a_1) + v_p(a_2) = |u_p|$; similarly $v_p(b_1) + v_p(b_2) = |v_p|$. Because $x_{12}, x_{21}, x_{23}, x_{32} \in \mathbb{Z}_{\ge 1}$, their $p$-adic valuations satisfy
  $$c_p - u_p - v_p \ge 0,\quad c_p - u_p + v_p \ge 0,\quad c_p + u_p - v_p \ge 0,\quad c_p + u_p + v_p \ge 0.$$
  Equivalently, $c_p \ge \max(|u_p + v_p|, |u_p - v_p|) = |u_p| + |v_p| = v_p(a_1 a_2 b_1 b_2)$ for every prime $p$. Hence $a_1 a_2 b_1 b_2 \mid m$, so $d := m / (a_1 a_2 b_1 b_2) \in \mathbb{Z}_{\ge 1}$. Substituting $m = d a_1 a_2 b_1 b_2$, $a = m a_1 / a_2 = d a_1^2 b_1 b_2$, and $c = m b_1 / b_2 = d a_1 a_2 b_1^2$ into the forced expressions above yields $X = \Phi(d, a_1, a_2, b_1, b_2)$ with $(d, a_1, a_2, b_1, b_2) \in \mathcal{P}(Y)$. $\square$

---

## 2. Elementary Asymptotic for All Ordered Squares $S(Y) := |\mathcal{P}(Y)|$

For $k \in \mathbb{Z}_{\ge 1}$, let $\tau_k(n) := \#\{(n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k : n_1 \cdots n_k = n\}$ be the $k$-fold divisor function (with $\tau_1 = 1$, $\tau_2 = \tau$), and set $T_k(Z) := \sum_{1 \le n \le Z} \tau_k(n)$ for real $Z \ge 1$ (with $T_k(Z) = 0$ for $Z < 1$).

**Lemma 2 (Elementary Piltz Divisor Estimate).** *For every integer $k \ge 2$ and every real $Z \ge 2$,*
$$T_k(Z) = \frac{Z (\log Z)^{k-1}}{(k - 1)!} + O_k\!\left(Z (\log Z)^{k-2}\right).$$

*Proof.* By induction on $k \ge 2$.
- **Base case $k = 2$:** Using $\sum_{1 \le a \le Z} \frac{1}{a} = \log Z + O(1)$ (integral test for $1/t$),
  $$T_2(Z) = \sum_{1 \le a \le Z} \left\lfloor \frac{Z}{a} \right\rfloor = Z \sum_{1 \le a \le Z} \frac{1}{a} + O(Z) = Z \log Z + O(Z).$$
- **Inductive step ($k - 1 \to k$, $k \ge 3$):** For $2 \le Z < 4$, both sides are $O_k(1)$, so assume $Z \ge 4$. Write
  $$T_k(Z) = \sum_{1 \le a \le Z} T_{k-1}\!\left(\frac{Z}{a}\right) = \sum_{1 \le a \le Z/2} T_{k-1}\!\left(\frac{Z}{a}\right) + \sum_{Z/2 < a \le Z} 1.$$
  The second sum is at most $Z = O(Z)$. In the first sum, $Z / a \ge 2$, so by the induction hypothesis,
  $$\sum_{1 \le a \le Z/2} T_{k-1}\!\left(\frac{Z}{a}\right) = \frac{Z}{(k - 2)!} \sum_{1 \le a \le Z/2} \frac{(\log(Z / a))^{k-2}}{a} + O_k\!\left(Z \sum_{1 \le a \le Z/2} \frac{(\log(Z / a))^{k-3}}{a}\right).$$
  The error term is bounded by $O_k\big(Z (\log Z)^{k-3} \sum_{1 \le a \le Z} a^{-1}\big) = O_k(Z (\log Z)^{k-2})$. For the main sum, the function $f(t) := (\log(Z / t))^{k-2} / t$ is nonnegative and strictly decreasing on $[1, Z]$, since the numerator is nonnegative and decreasing while the denominator is positive and increasing. Writing $M := \lfloor Z / 2 \rfloor$ (so $Z / 2 < M + 1 \le Z$ as $Z \ge 4$), the integral test gives
  $$\int_1^{Z/2} f(t)\,dt \le \int_1^{M+1} f(t)\,dt \le \sum_{a=1}^M f(a) \le f(1) + \int_1^M f(t)\,dt \le (\log Z)^{k-2} + \int_1^{Z/2} f(t)\,dt.$$
  Substituting $u = \log(Z / t)$ ($du = -dt / t$) yields
  $$\frac{1}{(k - 2)!} \int_1^{Z/2} f(t)\,dt = \frac{1}{(k - 2)!} \int_{\log 2}^{\log Z} u^{k-2}\,du = \frac{(\log Z)^{k-1} - (\log 2)^{k-1}}{(k - 1)!} = \frac{(\log Z)^{k-1}}{(k - 1)!} + O_k(1).$$
  Multiplying by $Z$ completes the induction. $\square$

**Proposition 1.** *For every real $Y \ge 2$,*
$$S(Y) = \frac{3}{2\pi^4}\, Y (\log Y)^4 + O\!\left(Y (\log Y)^3\right).$$

*Proof.* Define $c_2(n) := \#\{(r, s) \in \mathbb{Z}_{\ge 1}^2 : rs = n,\; \gcd(r, s) = 1\}$. Notice $c_2(n)$ is multiplicative and equals $2^{\omega(n)}$ (for any prime power $p^e$ with $e \ge 1$, the only coprime factorizations are $(1, p^e)$ and $(p^e, 1)$). We verify the exact Dirichlet convolution identity
$$c_2(n) = \sum_{k^2 \mid n} \mu(k)\, \tau\!\left(\frac{n}{k^2}\right) \qquad (n \ge 1).$$
Both sides are multiplicative, and at any prime power $p^e$ ($e \ge 0$), the right-hand side is $\tau(1) = 1 = c_2(1)$ for $e = 0$, $\tau(p) = 2 = c_2(p)$ for $e = 1$, and $\tau(p^e) - \tau(p^{e-2}) = (e + 1) - (e - 1) = 2 = c_2(p^e)$ for $e \ge 2$. (Equivalently, $\sum c_2(n) n^{-s} = \prod_p \frac{1 + p^{-s}}{1 - p^{-s}} = \zeta(s)^2 / \zeta(2s)$.)

Consequently, as Dirichlet convolutions (using $1 * \tau * \tau = \tau_5$),
$$S(Y) = \sum_{1 \le n \le Y} (1 * c_2 * c_2)(n) = \sum_{k_1 \ge 1} \sum_{k_2 \ge 1} \mu(k_1) \mu(k_2)\, T_5\!\left(\frac{Y}{k_1^2 k_2^2}\right),$$
where only terms with $k_1^2 k_2^2 \le Y$ are nonzero. Split the sum into $k_1 k_2 \le \sqrt{Y / 2}$ (where $Z := Y / (k_1^2 k_2^2) \ge 2$) and $\sqrt{Y / 2} < k_1 k_2 \le \sqrt{Y}$ (where $1 \le Z < 2$, so $T_5(Z) = 1$):
- **Small-argument region ($\sqrt{Y / 2} < k_1 k_2 \le \sqrt{Y}$):** Using the elementary bound $\tau(K) \le 2\sqrt{K}$ (each divisor pair $(k_1, k_2)$ has $\min(k_1, k_2) \le \sqrt{K}$), the contribution is bounded in absolute value by
  $$\sum_{K \le \sqrt{Y}} \tau(K) \le 2 \sum_{K \le \sqrt{Y}} K^{1/2} = O\!\left(Y^{3/4}\right) = O\!\left(Y (\log Y)^3\right).$$
- **Main region ($k_1 k_2 \le \sqrt{Y / 2}$):** Apply Lemma 2 for $k = 5$:
  $$T_5\!\left(\frac{Y}{k_1^2 k_2^2}\right) = \frac{Y}{24 k_1^2 k_2^2}\big(\log Y - 2\log(k_1 k_2)\big)^4 + O\!\left(\frac{Y}{k_1^2 k_2^2} (\log Y)^3\right).$$
  Expanding $(\log Y - 2\log(k_1 k_2))^4 = (\log Y)^4 + O\!\left(\sum_{j=1}^4 (\log Y)^{4-j} (\log(k_1 k_2))^j\right)$ and noting that for every integer $j \ge 0$,
  $$\sum_{k_1, k_2 \ge 1} \frac{(\log(k_1 k_2))^j}{k_1^2 k_2^2} = \sum_{K=1}^\infty \frac{\tau(K) (\log K)^j}{K^2} \le 2 \sum_{K=1}^\infty \frac{(\log K)^j}{K^{3/2}} < \infty,$$
  both the $j \ge 1$ terms and the $O(Y (\log Y)^3 / (k_1^2 k_2^2))$ error terms sum to $O(Y (\log Y)^3)$.
- **Completing the main sum:** For the tail $k_1 k_2 > \sqrt{Y / 2}$, using $\tau(K) \le 2\sqrt{K}$ again gives
  $$\sum_{k_1 k_2 > \sqrt{Y / 2}} \frac{1}{k_1^2 k_2^2} = \sum_{K > \sqrt{Y / 2}} \frac{\tau(K)}{K^2} \le 2 \sum_{K > \sqrt{Y / 2}} K^{-3/2} = O\!\left(Y^{-1/4}\right),$$
  so adding back the tail alters the main term by at most $O(Y^{3/4} (\log Y)^4) = O(Y (\log Y)^3)$.

Finally, recall $\sum_{k=1}^\infty \mu(k) / k^2 = \prod_p (1 - p^{-2}) = 1 / \zeta(2) = 6 / \pi^2$. Therefore,
$$S(Y) = \frac{Y (\log Y)^4}{24} \left(\sum_{k=1}^\infty \frac{\mu(k)}{k^2}\right)^2 + O\!\left(Y (\log Y)^3\right) = \frac{Y (\log Y)^4}{24} \cdot \frac{36}{\pi^4} + O\!\left(Y (\log Y)^3\right) = \frac{3}{2\pi^4}\, Y (\log Y)^4 + O\!\left(Y (\log Y)^3\right). \qquad \square$$

---

## 3. Bounding Degenerate Squares $D(Y)$

Let $D(Y)$ be the number of 5-tuples $(d, a_1, a_2, b_1, b_2) \in \mathcal{P}(Y)$ such that $\Phi(d, a_1, a_2, b_1, b_2)$ has two equal entries. Setting the positive reduced rationals $\alpha := a_1 / a_2$ and $\beta := b_1 / b_2$, dividing every entry of $\Phi(d, a_1, a_2, b_1, b_2)$ by $m = d a_1 a_2 b_1 b_2$ yields
$$\begin{pmatrix}
\alpha & \alpha^{-1}\beta^{-1} & \beta \\
\alpha^{-1}\beta & 1 & \alpha\beta^{-1} \\
\beta^{-1} & \alpha\beta & \alpha^{-1}
\end{pmatrix}.$$
Two entries with exponent vectors $(e, f)$ and $(e', f')$ coincide iff $\alpha^{e - e'} \beta^{f - f'} = 1$. Since $\alpha, \beta > 0$, raising to a positive rational power (normalizing sign and dividing $(e - e', f - f')$ by $\gcd(|e - e'|, |f - f'|)$) preserves equivalence. Inspecting all $\binom{9}{2} = 36$ pairs yields exactly 8 primitive relations $\alpha^p \beta^q = 1$:

| Primitive $(p, q)$ | Count | Entry pairs $(i, j) = (i', j')$ |
| --- | ---: | --- |
| $(0, 1)$ | 9 | `(1,1)=(2,3)`, `(1,1)=(3,2)`, `(1,2)=(2,1)`, `(1,2)=(3,3)`, `(1,3)=(2,2)`, `(1,3)=(3,1)`, `(2,1)=(3,3)`, `(2,2)=(3,1)`, `(2,3)=(3,2)` |
| $(1, 0)$ | 9 | `(1,1)=(2,2)`, `(1,1)=(3,3)`, `(1,2)=(2,3)`, `(1,2)=(3,1)`, `(1,3)=(2,1)`, `(1,3)=(3,2)`, `(2,1)=(3,2)`, `(2,2)=(3,3)`, `(2,3)=(3,1)` |
| $(1, -1)$ | 5 | `(1,1)=(1,3)`, `(2,1)=(2,2)`, `(2,1)=(2,3)`, `(2,2)=(2,3)`, `(3,1)=(3,3)` |
| $(1, 1)$ | 5 | `(1,1)=(3,1)`, `(1,2)=(2,2)`, `(1,2)=(3,2)`, `(1,3)=(3,3)`, `(2,2)=(3,2)` |
| $(1, -2)$ | 2 | `(1,3)=(2,3)`, `(2,1)=(3,1)` |
| $(1, 2)$ | 2 | `(1,2)=(1,3)`, `(3,1)=(3,2)` |
| $(2, -1)$ | 2 | `(1,1)=(2,1)`, `(2,3)=(3,3)` |
| $(2, 1)$ | 2 | `(1,1)=(1,2)`, `(3,2)=(3,3)` |

*(Total: $9 + 9 + 5 + 5 + 2 + 2 + 2 + 2 = 36$.)*

Because $a_1 / a_2$ and $b_1 / b_2$ are in lowest terms (and hence so are $a_1^2 / a_2^2$ and $b_1^2 / b_2^2$), each of the 8 relations uniquely fixes two of the four variables in terms of the others:
1. **$(0, 1)$:** $\beta = 1 \iff b_1 = b_2 = 1$. The remaining condition is $d a_1 a_2 \le Y$ with $\gcd(a_1, a_2) = 1$, contributing at most $T_3(Y) = O(Y (\log Y)^2)$ by Lemma 2.
2. **$(1, 0)$:** $\alpha = 1 \iff a_1 = a_2 = 1$. Symmetrically, this contributes at most $T_3(Y) = O(Y (\log Y)^2)$.
3. **$(1, -1)$ and $(1, 1)$:** $\alpha = \beta \iff (a_1, a_2) = (b_1, b_2)$, and $\alpha = \beta^{-1} \iff (a_1, a_2) = (b_2, b_1)$. In both cases $d a_1^2 a_2^2 \le Y$, so each contributes at most $\sum_{a_1, a_2 \ge 1} Y / (a_1^2 a_2^2) = Y \zeta(2)^2 = O(Y)$.
4. **$(1, -2)$ and $(1, 2)$:** $\alpha = \beta^2 \iff (a_1, a_2) = (b_1^2, b_2^2)$, and $\alpha = \beta^{-2} \iff (a_1, a_2) = (b_2^2, b_1^2)$. In both cases $d b_1^3 b_2^3 \le Y$, so each contributes at most $\sum_{b_1, b_2 \ge 1} Y / (b_1^3 b_2^3) = Y \zeta(3)^2 = O(Y)$.
5. **$(2, -1)$ and $(2, 1)$:** $\beta = \alpha^2 \iff (b_1, b_2) = (a_1^2, a_2^2)$, and $\beta = \alpha^{-2} \iff (b_1, b_2) = (a_2^2, a_1^2)$. In both cases $d a_1^3 a_2^3 \le Y$, so each contributes at most $Y \zeta(3)^2 = O(Y)$.

By the union bound, $D(Y) = O(Y (\log Y)^2)$.

---

## 4. Proof of the Main Theorem

For $x \ge 8$, let $Y := \lfloor x^{1/3} \rfloor \ge 2$. By Lemma 1, Proposition 1, and Section 3,
$$N_3(x) = S(Y) - D(Y) = \frac{3}{2\pi^4}\, Y (\log Y)^4 + O\!\left(Y (\log Y)^3\right).$$
Since $x^{1/3} - 1 < Y \le x^{1/3}$, we have $Y = x^{1/3}(1 + O(x^{-1/3}))$ and $\log Y = \frac{1}{3} \log x + \log(Y / x^{1/3}) = \frac{1}{3} \log x + O(x^{-1/3})$. Thus
$$Y (\log Y)^4 = x^{1/3} \big(1 + O(x^{-1/3})\big) \left(\frac{1}{81}(\log x)^4 + O\!\left(x^{-1/3}(\log x)^3\right)\right) = \frac{1}{81}\, x^{1/3} (\log x)^4 + O\!\left((\log x)^4\right),$$
and $Y (\log Y)^3 = O(x^{1/3} (\log x)^3)$. Combining the constants gives
$$\frac{3}{2\pi^4} \cdot \frac{1}{81} = \frac{36}{24 \cdot 81 \pi^4} = \frac{1}{54\pi^4},$$
and hence
$$N_3(x) = \frac{1}{54\pi^4}\, x^{1/3} (\log x)^4 + O\!\left(x^{1/3} (\log x)^3\right).$$

**Modulo dihedral symmetries $D_4$:** The group $D_4$ of order $8$ (four rotations and four reflections of the $3 \times 3$ index grid) preserves rows, columns, and main diagonals as unordered sets, hence preserves the set of $3 \times 3$ multiplicative magic squares with distinct positive integer entries and fixed magic product $p(X)$. Every non-identity element $g \in D_4$ moves at least one grid cell $(i, j)$ to a distinct cell $g(i, j) \ne (i, j)$. For any square $X$ with 9 distinct entries, $X_{g(i,j)} \ne X_{i,j}$, so $g \cdot X \ne X$. Therefore $D_4$ acts **freely** on the counted set, every orbit has size exactly $8$, and
$$N_3^{D_4}(x) = \frac{N_3(x)}{8} = \frac{1}{432\pi^4}\, x^{1/3} (\log x)^4 + O\!\left(x^{1/3} (\log x)^3\right). \qquad \square$$

---

## 5. Independent Computational Verification

The standalone pure-integer script [verify.py](verify.py) (SHA-256 `1a501c2f5f925ecfc28b5475e792dcd29d3c3592737a3d0165ed17c566a1169e`, `sha8=1a501c2f`, `439` lines, `14,790` bytes, `3,968` AST nodes, imports strictly `{ast, signal, sys}`, `0` `//` (`FloorDiv`), `0` `/`, `0` `**`, `1` `open(__file__)` call, `signal.alarm(30)`) verifies:
- Hardened AST self-audit of `verify.py`.
- Exact bijection of Lemma 1 against brute-force enumeration of all $3 \times 3$ multiplicative magic squares with center $m \le 30$ (`866` total squares, `336` distinct-entry squares), explicit recovery of $(d, a_1, a_2, b_1, b_2)$ via the inverse map, and exact $D_4$ orbit size `8` on all `336` distinct squares.
- Pointwise identity $c_2(n) = \sum_{k^2 \mid n} \mu(k) \tau(n / k^2)$ and exact Möbius–$\tau_5$ reduction $S(Y) = \sum_{k_1^2 k_2^2 \le Y} \mu(k_1) \mu(k_2) T_5(Y / (k_1^2 k_2^2))$ for all $Y \in \{1, \dots, 200\}$ and $Y = 500$ (`201` values; `S(500) = 63,488`).
- All 8 magic line sums in the $(\alpha, \beta)$ exponent table, exhaustive classification of all `36` pairwise equalities into the exact `8` primitive relations above, and exact rational constant identities `36 / (24 * 81) == 1 / 54` and `1 / (54 * 8) == 1 / 432`.
- Adversarial checks confirming that dropping coprimality duplicates squares, non-distinct squares have $D_4$ orbit size `< 8`, and non-magic matrices are rejected.

Running `.venv/bin/python -u -B -W error verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` returns exit code `0` with identical deterministic output:

```text
PASS ast_nodes=3968 floor_div_ops=0 open_calls=1 bij_y30_all=866 bij_y30_dist=336 s500=63488 mobius_checked=201 pairs=36 consts=1/54,1/432 adversarial=OK
```

## 6. Limitations & Unchecked Literature

- Only the leading term and $O(x^{1/3}(\log x)^3)$ error term for order $r = 3$ are established here; lower-order terms of $x^{1/3} P_4(\log x)$ and orders $r \ge 4$ remain open.
- This proof has not undergone external peer review or machine-checked formalization.
- *Heliyon* 2022 (`doi:10.1016/j.heliyon.2022.e12046`) was checked via EuropePMC metadata only, and pre-2018 *E-JC* Volume 17 errata listings were not inspected directly.
