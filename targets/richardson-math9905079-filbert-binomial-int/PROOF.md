# Proof: Integrality Characterization for $R_n(b_k(r))^{-1}$

**Theorem** (`arXiv:math/9905079v1`, Section 5, unnumbered Conjecture, lines 501–507). *Let $n$ and $r$ be positive integers, and define $b_k(r) := \binom{k+r-1}{r}$ for $k \ge 1$. Let $R_n(b_k(r))$ be the $n \times n$ matrix with $(i, j)$-entry $1/b_{i+j-1}(r) = 1/\binom{i+j+r-2}{r}$ for $1 \le i, j \le n$. Then $R_n(b_k(r))$ is invertible, and $R_n(b_k(r))^{-1}$ has integer entries if and only if*
$$n \equiv 0 \pmod q \quad \text{or} \quad n \equiv 1 \pmod q$$
*for all prime powers $q$ that divide $r$.*

*(Remark on edge cases: if $q = 1$ is counted as a prime power, then $n \equiv 0 \pmod 1$ holds trivially for every integer $n$. We therefore consider prime powers $q = p^e$ with $p$ prime and $e \ge 1$. For $r = 1$ there are no such prime powers, so the congruence condition is vacuous. Also, since $i, j, r \ge 1$, we have $i + j + r - 2 \ge r \ge 1$, so every $b_{i+j-1}(r) \ge 1$ and $R_n(b_k(r))$ is well-defined.)*

The proof is completely self-contained. Throughout, fix a positive integer $r \ge 1$ and define the symmetric bilinear form on $\mathbb{R}[x]$ by
$$\langle f, g \rangle := \int_0^1 f(x)\, g(x)\, (1 - x)^{r-1}\,dx.$$

---

## Lemma 1 (Beta integral and Gram representation)

For all integers $p \ge 0$ and $s \ge 1$,
$$I(p, s) := \int_0^1 x^p (1 - x)^{s-1}\,dx = \frac{p!(s - 1)!}{(p + s)!}.$$
Consequently, defining the $n \times n$ Gram matrix $G = G(n, r)$ by $G_{i,j} := \langle x^{i-1}, x^{j-1} \rangle$ for $1 \le i, j \le n$, we have
$$R_n(b_k(r)) = r\, G(n, r).$$

**Proof.** We induct on $p \ge 0$, simultaneously for all integers $s \ge 1$.
- For $p = 0$, $I(0, s) = \int_0^1 (1 - x)^{s-1}\,dx = \left[-\frac{(1-x)^s}{s}\right]_0^1 = \frac{1}{s} = \frac{0!(s-1)!}{s!}$.
- For $p \ge 1$, integrate by parts with $u = x^p$ and $dv = (1 - x)^{s-1}\,dx$ (so $du = p x^{p-1}\,dx$ and $v = -\frac{(1-x)^s}{s}$). Since $p \ge 1$ and $s \ge 1$, the boundary term $-\frac{x^p (1-x)^s}{s}$ vanishes at both $x = 0$ and $x = 1$. By the induction hypothesis applied to $(p - 1, s + 1)$,
$$I(p, s) = \frac{p}{s} \int_0^1 x^{p-1} (1 - x)^s\,dx = \frac{p}{s} I(p - 1, s + 1) = \frac{p}{s} \cdot \frac{(p - 1)!\, s!}{(p + s)!} = \frac{p!(s - 1)!}{(p + s)!}.$$

For any $1 \le i, j \le n$, setting $p = i + j - 2 \ge 0$ and $s = r \ge 1$ yields
$$G_{i,j} = I(i + j - 2, r) = \frac{(i + j - 2)!(r - 1)!}{(i + j + r - 2)!} = \frac{1}{r} \cdot \frac{r!(i + j - 2)!}{(i + j + r - 2)!} = \frac{1}{r \binom{i + j + r - 2}{r}} = \frac{1}{r} R_n(b_k(r))_{i,j}.$$
Thus $R_n(b_k(r)) = r\, G(n, r)$. $\square$

---

## Lemma 2 (Shifted Jacobi polynomials and orthogonality)

For each integer $k \ge 0$, set $w_k(x) := x^k (1 - x)^{k+r-1}$ and define
$$Q_k(x) := \sum_{a=0}^k (-1)^{k-a} \binom{k}{a} \binom{k + r - 1}{a} x^a (1 - x)^{k-a} \in \mathbb{Z}[x].$$
Then for all integers $k, m \ge 0$:
1. $Q_k(x) = \dfrac{(-1)^k}{k!} (1 - x)^{1-r} w_k^{(k)}(x)$ for all $x \in [0, 1)$;
2. $Q_k$ has exact degree $k$, leading coefficient $[x^k] Q_k(x) = \binom{2k+r-1}{k} > 0$, and constant term $Q_k(0) = (-1)^k$;
3. $\langle Q_k, Q_m \rangle = \dfrac{\delta_{k,m}}{2k + r}$.

*(Note: $Q_k(x)$ is the shifted Jacobi polynomial $P_k^{(r-1,0)}(2x-1)$; the identity above requires no external facts about Jacobi polynomials.)*

**Proof.**
1. By the general Leibniz rule,
$$w_k^{(k)}(x) = \sum_{j=0}^k \binom{k}{j} \left(\frac{d^j}{dx^j} x^k\right) \left(\frac{d^{k-j}}{dx^{k-j}} (1 - x)^{k+r-1}\right).$$
Substituting $\frac{d^j}{dx^j} x^k = \frac{k!}{(k-j)!} x^{k-j}$ and $\frac{d^{k-j}}{dx^{k-j}} (1 - x)^{k+r-1} = (-1)^{k-j} \frac{(k+r-1)!}{(j+r-1)!} (1 - x)^{j+r-1}$, and re-indexing with $a := k - j$ ($0 \le a \le k$), gives
$$w_k^{(k)}(x) = k! (1 - x)^{r-1} \sum_{a=0}^k (-1)^a \binom{k}{a} \binom{k + r - 1}{a} x^a (1 - x)^{k-a}.$$
Multiplying by $\frac{(-1)^k}{k!} (1 - x)^{1-r}$ (for $x \in [0, 1)$) and noting $(-1)^{k+a} = (-1)^{k-a}$ yields part 1.

2. Each summand of $Q_k(x)$ has degree at most $k$, and the coefficient of $x^k$ in $x^a (1 - x)^{k-a}$ is $(-1)^{k-a}$. Since $(-1)^{k-a}(-1)^{k-a} = 1$,
$$[x^k] Q_k(x) = \sum_{a=0}^k \binom{k}{a} \binom{k + r - 1}{a} = \sum_{a=0}^k \binom{k}{k - a} \binom{k + r - 1}{a} = \binom{2k + r - 1}{k} > 0,$$
where the last equality is Vandermonde's identity (comparing coefficients of $t^k$ in $(1 + t)^k (1 + t)^{k+r-1} = (1 + t)^{2k+r-1}$). Hence $\deg Q_k = k$. At $x = 0$, only the $a = 0$ term survives, giving $Q_k(0) = (-1)^k \binom{k}{0} \binom{k+r-1}{0} = (-1)^k$.

3. We first show that for every polynomial $f \in \mathbb{R}[x]$ and every integer $k \ge 0$,
$$\langle f, Q_k \rangle = \frac{1}{k!} \int_0^1 f^{(k)}(x)\, x^k (1 - x)^{k+r-1}\,dx.$$
For $k = 0$ this holds directly because $Q_0(x) = 1$ and $w_0(x) = (1 - x)^{r-1}$. For $k \ge 1$, part 1 gives (since the integrand is continuous on $[0, 1]$)
$$\langle f, Q_k \rangle = \frac{(-1)^k}{k!} \int_0^1 f(x)\, w_k^{(k)}(x)\,dx.$$
For every integer $t$ with $0 \le t \le k - 1$, applying the Leibniz rule to $w_k^{(t)}(x) = \frac{d^t}{dx^t}[x^k (1 - x)^{k+r-1}]$ expresses $w_k^{(t)}(x)$ as a sum of terms containing $x^{k-j} (1 - x)^{k+r-1-(t-j)}$ for $0 \le j \le t$. Because $k - j \ge k - t \ge 1$ and $k + r - 1 - (t - j) \ge k - t \ge 1$ (using $r \ge 1$ and $j \ge 0$), every $w_k^{(t)}(x)$ with $0 \le t \le k - 1$ vanishes at both $x = 0$ and $x = 1$. Therefore, integrating by parts $k$ times produces zero boundary terms and introduces a factor of $(-1)^k$ that cancels the leading $(-1)^k$, giving
$$\langle f, Q_k \rangle = \frac{1}{k!} \int_0^1 f^{(k)}(x)\, w_k(x)\,dx = \frac{1}{k!} \int_0^1 f^{(k)}(x)\, x^k (1 - x)^{k+r-1}\,dx.$$

Now let $k, m \ge 0$. If $m < k$, then $\deg Q_m = m < k$, so $Q_m^{(k)} \equiv 0$ and $\langle Q_m, Q_k \rangle = 0$; by symmetry of $\langle \cdot, \cdot \rangle$, $\langle Q_k, Q_m \rangle = 0$ whenever $k \ne m$. If $m = k$, then by part 2 we have $Q_k^{(k)}(x) = k! \binom{2k+r-1}{k}$ (a constant), so Lemma 1 with $p = k$ and $s = k + r$ gives
$$\langle Q_k, Q_k \rangle = \binom{2k + r - 1}{k} I(k, k + r) = \frac{(2k + r - 1)!}{k!(k + r - 1)!} \cdot \frac{k!(k + r - 1)!}{(2k + r)!} = \frac{1}{2k + r}. \qquad \square$$

---

## Lemma 3 (Explicit inverse formula)

For each integer $n \ge 1$, define the bivariate integer polynomial
$$K_{n,r}(x, y) := \sum_{k=0}^{n-1} (2k + r)\, Q_k(x)\, Q_k(y) \in \mathbb{Z}[x, y].$$
Since $\deg Q_k = k \le n - 1$, we may write
$$K_{n,r}(x, y) = \sum_{i=1}^n \sum_{j=1}^n S_{i,j}(n, r)\, x^{i-1} y^{j-1}$$
with $S_{i,j}(n, r) \in \mathbb{Z}$. Let $S(n, r) := (S_{i,j}(n, r))_{1 \le i, j \le n} \in \mathbb{Z}^{n \times n}$. Then $R_n(b_k(r))$ is invertible with
$$R_n(b_k(r))^{-1} = \frac{1}{r} S(n, r).$$
In particular, $R_n(b_k(r))^{-1} \in \mathbb{Z}^{n \times n}$ if and only if $r \mid S_{i,j}(n, r)$ for all $1 \le i, j \le n$.

**Proof.** Since $\deg Q_k = k$ for every $k$ (Lemma 2.2), $\{Q_0, Q_1, \dots, Q_{n-1}\}$ is a basis for the real vector space of polynomials of degree at most $n - 1$. Fix any $\ell \in \{1, \dots, n\}$ and expand $x^{\ell - 1} = \sum_{k=0}^{n-1} \lambda_{\ell, k} Q_k(x)$ with $\lambda_{\ell, k} \in \mathbb{R}$. Taking the inner product with $Q_m$ ($0 \le m \le n - 1$) and using Lemma 2.3 yields $\langle x^{\ell - 1}, Q_m \rangle = \frac{\lambda_{\ell, m}}{2m + r}$, so $\lambda_{\ell, m} = (2m + r) \langle x^{\ell - 1}, Q_m \rangle$. Substituting this back (with dummy variable $y$) gives the polynomial identity
$$y^{\ell - 1} = \sum_{k=0}^{n-1} (2k + r) \langle x^{\ell - 1}, Q_k \rangle Q_k(y) = \int_0^1 x^{\ell - 1} K_{n,r}(x, y) (1 - x)^{r-1}\,dx.$$
Expanding $K_{n,r}(x, y)$ in monomials yields
$$y^{\ell - 1} = \sum_{j=1}^n \left(\sum_{i=1}^n \left(\int_0^1 x^{\ell + i - 2} (1 - x)^{r-1}\,dx\right) S_{i,j}(n, r)\right) y^{j-1} = \sum_{j=1}^n \left(\sum_{i=1}^n G_{\ell, i}\, S_{i,j}(n, r)\right) y^{j-1}.$$
Comparing coefficients of $y^{j-1}$ for every $1 \le j \le n$ gives $\sum_{i=1}^n G_{\ell, i}\, S_{i,j}(n, r) = \delta_{\ell, j}$. Thus $G(n, r)\, S(n, r) = I_n$. Since $G(n, r)$ and $S(n, r)$ are square $n \times n$ matrices over $\mathbb{Q}$ and $R_n(b_k(r)) = r\, G(n, r)$ (Lemma 1), $R_n(b_k(r))$ is invertible and $R_n(b_k(r))^{-1} = \frac{1}{r} S(n, r)$. $\square$

---

## Proof of the Theorem

### Necessity ($\Longrightarrow$)

Assume $R_n(b_k(r))^{-1} \in \mathbb{Z}^{n \times n}$. By Lemma 3, $r \mid S_{1,1}(n, r)$. Evaluating $K_{n,r}(0, 0)$ and using $Q_k(0) = (-1)^k$ (Lemma 2.2), we obtain
$$S_{1,1}(n, r) = K_{n,r}(0, 0) = \sum_{k=0}^{n-1} (2k + r)\, Q_k(0)^2 = \sum_{k=0}^{n-1} (2k + r) = 2 \cdot \frac{(n - 1)n}{2} + nr = n(n + r - 1).$$
Let $q = p^e$ ($p$ prime, $e \ge 1$) be any prime power dividing $r$. Since $q \mid r$ and $r \mid n(n + r - 1)$, we have $q \mid n(n + r - 1)$ and $q \mid nr$, hence $q \mid n(n - 1)$. Because $\gcd(n, n - 1) = 1$, the prime $p$ cannot divide both $n$ and $n - 1$; thus either $p \nmid (n - 1)$ (so $q \mid n$, i.e., $n \equiv 0 \pmod q$) or $p \nmid n$ (so $q \mid (n - 1)$, i.e., $n \equiv 1 \pmod q$).

### Sufficiency ($\Longleftarrow$)

We first establish a Christoffel–Darboux identity for $K_{n,r}(x, y)$. Set $Q_{-1}(x) := 0$. For each integer $k \ge 0$, the polynomial $(2x - 1) Q_k(x)$ has degree $k + 1$, so it expands uniquely in the basis $\{Q_0, \dots, Q_{k+1}\}$ as
$$(2x - 1) Q_k(x) = \sum_{m=0}^{k+1} u_{k,m}\, Q_m(x).$$
For any $m \le k - 2$, we have $\deg((2x - 1) Q_m) = m + 1 < k$, so by Lemma 2.3 and the definition of $\langle \cdot, \cdot \rangle$,
$$u_{k,m} = (2m + r) \langle (2x - 1) Q_k, Q_m \rangle = (2m + r) \langle Q_k, (2x - 1) Q_m \rangle = 0.$$
Thus, setting $\alpha_k := u_{k,k+1}$, $\beta_k := u_{k,k}$, and $\gamma_k := u_{k,k-1}$ for $k \ge 1$ (and $\gamma_0 := 0$), we have for every $k \ge 0$:
$$(2x - 1) Q_k(x) = \alpha_k Q_{k+1}(x) + \beta_k Q_k(x) + \gamma_k Q_{k-1}(x).$$
Comparing coefficients of $x^{k+1}$ using $[x^m] Q_m = \binom{2m+r-1}{m}$ (Lemma 2.2) gives
$$\alpha_k = \frac{2 \binom{2k+r-1}{k}}{\binom{2k+r+1}{k+1}} = \frac{2 (2k + r - 1)!\, (k + 1)!\, (k + r)!}{k!\, (k + r - 1)!\, (2k + r + 1)!} = \frac{2(k + 1)(k + r)}{(2k + r)(2k + r + 1)}$$
(note $2k + r \ge 1$ and $2k + r + 1 \ge 2$). For every $k \ge 1$, Lemma 2.3 gives
$$\frac{\gamma_k}{2k + r - 2} = \langle (2x - 1) Q_k, Q_{k-1} \rangle = \langle Q_k, (2x - 1) Q_{k-1} \rangle = \frac{\alpha_{k-1}}{2k + r},$$
so (noting $2k + r - 2 \ge 1$, $2k + r - 1 \ge 2$, and $2k + r \ge 3$)
$$\gamma_k = \frac{2k + r - 2}{2k + r} \cdot \frac{2k(k + r - 1)}{(2k + r - 2)(2k + r - 1)} = \frac{2k(k + r - 1)}{(2k + r - 1)(2k + r)}.$$

Define $D_0 := 0$ and $D_k := \frac{2k(k + r - 1)}{2k + r - 1}$ for all $k \ge 1$. Then for every integer $k \ge 0$,
$$(2k + r) \alpha_k = \frac{2(k + 1)(k + r)}{2k + r + 1} = D_{k+1} \qquad \text{and} \qquad (2k + r) \gamma_k = D_k.$$
(For $k = 0$, $(2\cdot 0 + r) \gamma_0 = 0 = D_0$.) Multiplying the three-term recurrence by $(2k + r) Q_k(y)$ and subtracting the same equation with $x$ and $y$ swapped cancels the $\beta_k$ terms and leaves
$$2(x - y)(2k + r)\, Q_k(x) Q_k(y) = D_{k+1}\!\left(Q_{k+1}(x) Q_k(y) - Q_k(x) Q_{k+1}(y)\right) - D_k\!\left(Q_k(x) Q_{k-1}(y) - Q_{k-1}(x) Q_k(y)\right).$$
Summing over $k = 0, 1, \dots, n - 1$ telescopes completely (since $D_0 = 0$ and $Q_{-1} = 0$):
$$2(x - y)\, K_{n,r}(x, y) = D_n\!\left(Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y)\right) = \frac{2n(n + r - 1)}{2n + r - 1}\!\left(Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y)\right).$$
Since $n, r \ge 1$, we have $2n + r - 1 \ge 2 > 0$. Multiplying by $\frac{2n + r - 1}{2}$ yields
$$(2n + r - 1)(x - y)\, K_{n,r}(x, y) = n(n + r - 1)\!\left(Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y)\right).$$

Next, observe that $x - y$ divides $Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y)$ in $\mathbb{Z}[x, y]$: writing $Q_n(x) = \sum_u a_u x^u$ and $Q_{n-1}(y) = \sum_v b_v y^v$ with $a_u, b_v \in \mathbb{Z}$, we have
$$Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y) = \sum_{u, v} a_u b_v (x^u y^v - x^v y^u),$$
and for all integers $u, v \ge 0$ the difference $x^u y^v - x^v y^u$ is divisible by $x - y$ in $\mathbb{Z}[x, y]$ (it equals $0$ if $u = v$, $(x - y) x^v y^v \sum_{t=0}^{u-v-1} x^{u-v-1-t} y^t$ if $u > v$, and the negative of the swapped expression if $u < v$). Hence there exists $P_{n,r}(x, y) \in \mathbb{Z}[x, y]$ with
$$Q_n(x) Q_{n-1}(y) - Q_{n-1}(x) Q_n(y) = (x - y)\, P_{n,r}(x, y).$$
Cancelling the nonzero factor $x - y$ in the integral domain $\mathbb{Z}[x, y]$ gives
$$(2n + r - 1)\, K_{n,r}(x, y) = n(n + r - 1)\, P_{n,r}(x, y).$$
Comparing coefficients of $x^{i-1} y^{j-1}$ yields, for every $1 \le i, j \le n$, an integer $c_{i,j} := [x^{i-1} y^{j-1}] P_{n,r}(x, y) \in \mathbb{Z}$ such that
$$(2n + r - 1)\, S_{i,j}(n, r) = n(n + r - 1)\, c_{i,j}. \tag{$*$}$$

Now assume that $n \equiv 0 \pmod q$ or $n \equiv 1 \pmod q$ for every prime power $q \mid r$.
- If $r = 1$, then $r \mid S_{i,j}(n, 1)$ trivially because $S_{i,j}(n, 1) \in \mathbb{Z}$, so $R_n(b_k(1))^{-1} = S(n, 1) \in \mathbb{Z}^{n \times n}$.
- If $r \ge 2$, write the prime factorization $r = \prod_{t=1}^s q_t$, where $q_t = p_t^{e_t}$ for distinct primes $p_1, \dots, p_s$ and integers $e_t \ge 1$. Fix $t \in \{1, \dots, s\}$. Since $q_t$ is a prime power dividing $r$, by hypothesis one of two cases holds:
  - **Case 1: $n \equiv 0 \pmod{q_t}$.** Then $q_t \mid n$, so $q_t \mid n(n + r - 1)$. Also $p_t \mid n$ and $p_t \mid r$, so $2n + r - 1 \equiv -1 \pmod{p_t}$; hence $p_t \nmid (2n + r - 1)$, giving $\gcd(2n + r - 1, q_t) = 1$.
  - **Case 2: $n \equiv 1 \pmod{q_t}$.** Then $q_t \mid (n - 1)$ and $q_t \mid r$, so $q_t \mid (n + r - 1)$, and therefore $q_t \mid n(n + r - 1)$. Also $p_t \mid (n - 1)$ and $p_t \mid r$, so $2n + r - 1 = 2(n - 1) + r + 1 \equiv 1 \pmod{p_t}$; hence $p_t \nmid (2n + r - 1)$, giving $\gcd(2n + r - 1, q_t) = 1$.

  In either case, $(*)$ implies $q_t \mid (2n + r - 1)\, S_{i,j}(n, r)$ with $\gcd(2n + r - 1, q_t) = 1$, so $q_t \mid S_{i,j}(n, r)$ for all $1 \le i, j \le n$.

Because the prime powers $q_1, \dots, q_s$ are pairwise coprime, their product $r = \prod_{t=1}^s q_t$ divides $S_{i,j}(n, r)$ for all $1 \le i, j \le n$. By Lemma 3, $R_n(b_k(r))^{-1} = \frac{1}{r} S(n, r) \in \mathbb{Z}^{n \times n}$. $\square$
