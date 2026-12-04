# Settlement Proof — Circulant Fooling-Set Matrices over Characteristic Zero (`arXiv:1208.2920` Question 2)

## 1. Problem Statement & Conventions

Let $\mathbb{k}$ be an arbitrary field of characteristic $0$. Following Friesen, Hamed, Lee, and Theis (`arXiv:1208.2920v3`, `eq:def-fool`, `L585–591`), an $n \times n$ matrix $M \in \mathbb{k}^{n \times n}$ is a **fooling-set matrix of size $n$** if:
1. $M_{k,k} \neq 0$ for all $k \in \{0, \dots, n-1\}$, and
2. $M_{k,\ell} \, M_{\ell,k} = 0$ for all $k \neq \ell$ in $\{0, \dots, n-1\}$.

Dietzfelbinger, Hromkovič, and Schnitger (1996) proved the universal bound $n \le (\mathrm{rk}_{\mathbb{k}} M)^2$ (`eq:rk-of-fool`, `L597–599`). Following Section 3 (`eq:def-M`, `L728`), an $n \times n$ matrix $M$ is **circulant** if there exist scalars $c_0, c_1, \dots, c_{n-1} \in \mathbb{k}$ such that
$$M_{k,\ell} = c_{(k - \ell) \bmod n} \qquad \text{for all } k, \ell \in \{0, \dots, n-1\}.$$
(Equivalently, each row is the cyclic right shift of the preceding row by $1$ position; replacing $(k-\ell)$ with $(\ell-k)$ merely transposes $M$ and reverses $c_j \leftrightarrow c_{(-j)\bmod n}$, preserving both rank and the fooling-set property.)

Section 5 (`Conclusion`, `L1099–1103`) asks:

> **Question 2 (`arXiv:1208.2920v3`).** *Can the exponent on the rank in the inequality $n \le (\mathrm{rk}_{\mathbb{k}} M)^2$ be improved for circulant fooling-set matrices over $\mathbb{k}$ with characteristic zero?*

We prove **Theorem 1**, showing that the answer is **no** over **every** field $\mathbb{k}$ of characteristic $0$, even for integer circulant matrices with entries strictly in $\{-1, 0, 1\}$. We also prove **Theorem 2**, explaining why prime sizes $n = p$ always force linear rank $\ge p - 1$ over $\mathbb{Q}$ (and $\ge (p+1)/2$ over $\mathbb{C}$), so composite sizes $n = pq$ are structurally forced.

---

## 2. Main Result: Quadratic Circulant Fooling-Set Family

**Theorem 1.** *Let $\mathbb{k}$ be any field of characteristic $0$. For every integer $m \ge 1$, there exists a circulant fooling-set matrix $M_m \in \{-1, 0, 1\}^{n \times n} \subseteq \mathbb{k}^{n \times n}$ of size $n = 2m(2m+1)$ and exact rank*
$$\mathrm{rk}_{\mathbb{k}}(M_m) = 4m, \qquad \text{so that} \qquad n = \frac{1}{4}\,(\mathrm{rk}_{\mathbb{k}} M_m)^2 + \frac{1}{2}\,\mathrm{rk}_{\mathbb{k}} M_m > \frac{1}{4}\,(\mathrm{rk}_{\mathbb{k}} M_m)^2.$$
*In particular, the exponent $2$ in $n \le (\mathrm{rk}_{\mathbb{k}} M)^2$ cannot be improved for circulant fooling-set matrices over $\mathbb{k}$.*

### Construction of $M_m$

Fix $m \ge 1$ and set
$$p := 2m, \qquad q := 2m + 1, \qquad n := pq = 2m(2m+1).$$
Note that $\gcd(p, q) = \gcd(2m, 2m+1) = 1$. Define two integer vectors $u = (u_0, \dots, u_{p-1}) \in \{0, 1\}^p$ and $v = (v_0, \dots, v_{q-1}) \in \{-1, 0\}^q$ by
$$u_a := \begin{cases} 0, & a = 0, \\ 1, & 1 \le a \le p - 1, \end{cases} \qquad\qquad v_b := \begin{cases} -1, & 0 \le b \le m, \\ 0, & m + 1 \le b \le 2m. \end{cases}$$
For $j \in \{0, 1, \dots, n-1\}$, set
$$c_j := u_{j \bmod p} + v_{j \bmod q} \in \{-1, 0, 1\},$$
and define the $n \times n$ circulant matrix $M_m$ over $\mathbb{k}$ via the canonical embedding $\mathbb{Z} \hookrightarrow \mathbb{k}$ by
$$(M_m)_{k, \ell} := c_{(k - \ell) \bmod n}, \qquad 0 \le k, \ell \le n - 1.$$
Because $u_a \in \{0, 1\}$ and $v_b \in \{-1, 0\}$, every entry of $M_m$ lies in $\{-1, 0, 1\}$, and in characteristic $0$ the integers $-1, 0, 1 \in \mathbb{k}$ satisfy $\pm 1 \neq 0$.

---

### Lemma 1.1 (Fooling-Set Property)

*For every $m \ge 1$ and every field $\mathbb{k}$ of characteristic $0$, $M_m$ is a fooling-set matrix.*

**Proof.** On the diagonal ($k = \ell$), we have $(M_m)_{k,k} = c_0 = u_0 + v_0 = 0 + (-1) = -1 \neq 0$ in $\mathbb{k}$.

Now take $k \neq \ell$ and let $j := (k - \ell) \bmod n \in \{1, \dots, n-1\}$, so that $(\ell - k) \bmod n = n - j$, $(M_m)_{k,\ell} = c_j$, and $(M_m)_{\ell,k} = c_{n-j}$. Set $a := j \bmod p \in \{0, \dots, p-1\}$ and $b := j \bmod q \in \{0, \dots, q-1\}$. Since $\gcd(p, q) = 1$ and $1 \le j \le pq - 1$, the Chinese Remainder Theorem gives $(a, b) \neq (0, 0)$. Moreover, $(n - j) \bmod p = (-a) \bmod p$ and $(n - j) \bmod q = (-b) \bmod q$.

- **Case 1 ($b = 0$).** Since $(a, b) \neq (0, 0)$, we have $a \neq 0$, so $u_a = 1$ and $v_0 = -1$. Hence $c_j = u_a + v_0 = 1 + (-1) = 0$, giving $(M_m)_{k,\ell}(M_m)_{\ell,k} = 0$.
- **Case 2 ($1 \le b \le 2m$).** Then $(-b) \bmod q = q - b = 2m + 1 - b$. As $b$ ranges over $\{1, \dots, 2m\}$, if $1 \le b \le m$ then $m + 1 \le 2m + 1 - b \le 2m$, while if $m + 1 \le b \le 2m$ then $1 \le 2m + 1 - b \le m$. Consequently, $\{v_b, v_{(-b)\bmod q}\} = \{-1, 0\}$. Meanwhile, $a = 0 \implies (-a)\bmod p = 0 \implies u_a = u_{(-a)\bmod p} = 0$, whereas $1 \le a \le p - 1 \implies 1 \le (-a)\bmod p \le p - 1 \implies u_a = u_{(-a)\bmod p} = 1$.
  - If $a = 0$, whichever of $b$ and $(-b)\bmod q$ lies in $\{m+1, \dots, 2m\}$ produces $0 + 0 = 0$ in $\{c_j, c_{n-j}\}$.
  - If $a \neq 0$, whichever of $b$ and $(-b)\bmod q$ lies in $\{1, \dots, m\}$ produces $1 + (-1) = 0$ in $\{c_j, c_{n-j}\}$.

In every case $c_j c_{n-j} = 0$, so $(M_m)_{k,\ell}(M_m)_{\ell,k} = 0$. $\square$

---

### Lemma 1.2 (Rank Upper Bound)

*For every $m \ge 1$ and every field $\mathbb{k}$ of characteristic $0$, $\mathrm{rk}_{\mathbb{k}}(M_m) \le 4m$.*

**Proof.** Decompose $M_m = U_m + V_m$ over $\mathbb{k}$, where
$$(U_m)_{k,\ell} := u_{(k-\ell)\bmod p}, \qquad (V_m)_{k,\ell} := v_{(k-\ell)\bmod q}.$$
Since $(U_m)_{k, \ell + p} = (U_m)_{k, \ell}$ whenever $\ell + p < n$, $U_m$ has at most $p$ distinct columns, so $\dim \mathrm{col}(U_m) \le p = 2m$. Similarly, $V_m$ is $q$-periodic across columns, so $\dim \mathrm{col}(V_m) \le q = 2m + 1$.

Let $\mathbf{1} = (1, \dots, 1)^T \in \mathbb{k}^n$ denote the all-ones column vector. Because $n = pq$, as $\ell$ ranges over $\{0, \dots, n-1\}$, the residue $(k - \ell) \bmod p$ hits each element of $\{0, \dots, p-1\}$ exactly $q$ times, and $(k - \ell) \bmod q$ hits each element of $\{0, \dots, q-1\}$ exactly $p$ times. Thus for every row $k$:
$$(U_m \mathbf{1})_k = q \sum_{a=0}^{p-1} u_a = q(p - 1) = (2m + 1)(2m - 1) = 4m^2 - 1,$$
$$(V_m \mathbf{1})_k = p \sum_{b=0}^{q-1} v_b = -p(m + 1) = -2m(m + 1).$$
Since $m \ge 1$ and $\mathrm{char}(\mathbb{k}) = 0$, both $4m^2 - 1 \ge 3$ and $-2m(m+1) \le -4$ are nonzero in $\mathbb{k}$. Hence $\mathbf{1} \in \mathrm{col}(U_m) \cap \mathrm{col}(V_m)$, so $\dim(\mathrm{col}(U_m) \cap \mathrm{col}(V_m)) \ge 1$. Because $\mathrm{col}(M_m) \subseteq \mathrm{col}(U_m) + \mathrm{col}(V_m)$, Grassmann's dimension identity gives
$$\mathrm{rk}_{\mathbb{k}}(M_m) \le \dim\mathrm{col}(U_m) + \dim\mathrm{col}(V_m) - \dim(\mathrm{col}(U_m) \cap \mathrm{col}(V_m)) \le p + q - 1 = 4m. \quad \square$$

---

### Lemma 1.3 (Exact Rank Evaluation)

*For every $m \ge 1$ and every field $\mathbb{k}$ of characteristic $0$, $\mathrm{rk}_{\mathbb{k}}(M_m) = 4m$.*

**Proof.** Let $F := \overline{\mathbb{k}}$ be an algebraic closure of $\mathbb{k}$. Rank is invariant under base field extension, so $\mathrm{rk}_{\mathbb{k}}(M_m) = \mathrm{rk}_F(M_m)$. Since $\mathrm{char}(F) = 0$, the polynomial $x^n - 1$ is separable over $F$ ($\gcd(x^n - 1, n x^{n-1}) = 1$) and therefore has $n$ distinct roots $\mu_n(F) := \{\zeta \in F : \zeta^n = 1\}$.

For each $\zeta \in \mu_n(F)$, define the vector $w_\zeta \in F^n$ with coordinates $(w_\zeta)_\ell := \zeta^{-\ell}$ for $0 \le \ell \le n-1$. Using $\zeta^n = 1$, every row $k \in \{0, \dots, n-1\}$ satisfies
$$(M_m w_\zeta)_k = \sum_{\ell=0}^{n-1} c_{(k-\ell)\bmod n} \, \zeta^{-\ell} = \sum_{j=0}^{n-1} c_j \, \zeta^{-(k-j)} = \zeta^{-k} \sum_{j=0}^{n-1} c_j \, \zeta^j = P_m(\zeta) \, (w_\zeta)_k,$$
where $P_m(x) := \sum_{j=0}^{n-1} c_j x^j \in \mathbb{Z}[x]$. Thus $w_\zeta$ is an eigenvector of $M_m$ with eigenvalue $P_m(\zeta)$. The $n \times n$ matrix with columns $\{w_\zeta : \zeta \in \mu_n(F)\}$ is a Vandermonde matrix over the $n$ distinct scalars $\{\zeta^{-1} : \zeta \in \mu_n(F)\}$ and hence is invertible, so $\{w_\zeta : \zeta \in \mu_n(F)\}$ is a basis of $F^n$. Diagonalizing $M_m$ in this basis gives
$$\mathrm{rk}_{\mathbb{k}}(M_m) = \mathrm{rk}_F(M_m) = \bigl|\{\zeta \in \mu_n(F) : P_m(\zeta) \neq 0\}\bigr|.$$

We now evaluate $P_m(\zeta)$ for every $\zeta \in \mu_n(F)$. Because $\gcd(p, q) = 1$, each pair $(a, b) \in \{0,\dots,p-1\} \times \{0,\dots,q-1\}$ determines a unique $j \in \{0,\dots,n-1\}$ with $j \bmod p = a$ and $j \bmod q = b$; hence
$$P_m(\zeta) = \sum_{a=0}^{p-1} u_a \sum_{\substack{0 \le j < n \\ j \equiv a \pmod p}} \zeta^j \;+\; \sum_{b=0}^{q-1} v_b \sum_{\substack{0 \le j < n \\ j \equiv b \pmod q}} \zeta^j.$$
For fixed $a \in \{0,\dots,p-1\}$, the indices $j \equiv a \pmod p$ in $\{0,\dots,pq-1\}$ are $a + tp$ ($0 \le t \le q-1$), so
$$\sum_{\substack{0 \le j < n \\ j \equiv a \pmod p}} \zeta^j = \zeta^a \sum_{t=0}^{q-1} (\zeta^p)^t = \begin{cases} q \zeta^a, & \text{if } \zeta^p = 1, \\ 0, & \text{if } \zeta^p \neq 1 \end{cases}$$
(as $(\zeta^p)^q = \zeta^n = 1$, so $(\zeta^p - 1)\sum_{t=0}^{q-1}(\zeta^p)^t = \zeta^n - 1 = 0$). Symmetrically, $\sum_{j \equiv b \pmod q} \zeta^j$ equals $p \zeta^b$ if $\zeta^q = 1$, and $0$ if $\zeta^q \neq 1$. Notice also that $\zeta^p = 1$ and $\zeta^q = 1$ together imply $\zeta^{\gcd(p,q)} = \zeta = 1$. Therefore $\mu_n(F)$ splits into four disjoint regimes:

1. **$\zeta = 1$ ($1$ root):**
   $$P_m(1) = q \sum_{a=0}^{p-1} u_a + p \sum_{b=0}^{q-1} v_b = (2m + 1)(2m - 1) - 2m(m + 1) = 2m^2 - 2m - 1.$$
   Since $2m^2 - 2m - 1 \equiv 1 \pmod 2$ for every $m \in \mathbb{Z}$, $P_m(1)$ is a nonzero integer and hence $P_m(1) \neq 0$ in $F$.
2. **$\zeta^p = 1$ and $\zeta \neq 1$ ($p - 1$ roots):** Here $\zeta^q \neq 1$, so the $v$-sum vanishes and
   $$P_m(\zeta) = q \sum_{a=1}^{p-1} \zeta^a = q\Bigl(\sum_{a=0}^{p-1} \zeta^a - 1\Bigr) = q(0 - 1) = -q \neq 0 \quad (\text{since } \mathrm{char}(F) = 0).$$
3. **$\zeta^q = 1$ and $\zeta \neq 1$ ($q - 1$ roots):** Here $\zeta^p \neq 1$, so the $u$-sum vanishes and
   $$P_m(\zeta) = -p \sum_{b=0}^{m} \zeta^b = -p\,\frac{\zeta^{m+1} - 1}{\zeta - 1}.$$
   If $\zeta^{m+1} = 1$, then together with $\zeta^{2m+1} = \zeta^q = 1$ we obtain $\zeta = \zeta^{\gcd(m+1, 2m+1)} = 1$ (since $\gcd(m+1, 2m+1) = \gcd(m+1, m) = 1$), contradicting $\zeta \neq 1$. Since $p = 2m \neq 0$ in $F$, $P_m(\zeta) \neq 0$.
4. **$\zeta^p \neq 1$ and $\zeta^q \neq 1$ ($n - p - q + 1$ roots):** Both sums vanish, so $P_m(\zeta) = 0$.

Counting the roots in Cases 1–3 yields exactly
$$\mathrm{rk}_{\mathbb{k}}(M_m) = 1 + (p - 1) + (q - 1) = p + q - 1 = 4m. \quad \square$$

*(Purely polynomial restatement over $\mathbb{Q}$: Cases 1–4 show that over $\mathbb{Q}[x]$, $\gcd_{\mathbb{Q}[x]}(P_m(x), x^n - 1) = (x^n - 1) / L_m(x)$ where $L_m(x) := \mathrm{lcm}(x^p - 1, x^q - 1) = (x^p - 1)(x^q - 1)/(x - 1)$ has degree $p + q - 1 = 4m$.)*

### Proof of Theorem 1

By Lemmas 1.1 and 1.3, for every $m \ge 1$ and every characteristic-zero field $\mathbb{k}$, $M_m$ is an $n \times n$ circulant fooling-set matrix over $\mathbb{k}$ with $n = 2m(2m+1)$, entries in $\{-1, 0, 1\}$, and $r := \mathrm{rk}_{\mathbb{k}}(M_m) = 4m$. Substituting $m = r/4$ gives
$$n = 2\Bigl(\frac{r}{4}\Bigr)\Bigl(\frac{r}{2} + 1\Bigr) = \frac{1}{4}r^2 + \frac{1}{2}r > \frac{1}{4}r^2.$$
Thus $n / (\mathrm{rk}_{\mathbb{k}} M_m)^2 > 1/4$ for an infinite family of circulant fooling-set matrices, proving that the exponent $2$ in $n \le (\mathrm{rk}_{\mathbb{k}} M)^2$ cannot be reduced over any characteristic-zero field. $\square$

---

## 3. Structural Contrast: Prime-Order Linear Barrier

Unlike Section 3 of `arXiv:1208.2920` (where prime sizes $n = r^2 - r + 1$ achieve rank $r$ in nonzero characteristic), composite sizes are strictly forced in characteristic zero:

**Theorem 2 (Prime-Order Barrier).** *Let $p$ be a prime and let $M \in \mathbb{Q}^{p \times p}$ be a circulant fooling-set matrix over $\mathbb{Q}$. Then*
$$\mathrm{rk}_{\mathbb{Q}}(M) \ge p - 1,$$
*and this bound is sharp for every odd prime $p$ (achieved by first column $c = (1, -1, 0, \dots, 0)$), while for $p = 2$, $\mathrm{rk}_{\mathbb{Q}}(M) = 2$.*

**Proof.** Write $M_{k,\ell} = c_{(k-\ell)\bmod p}$ and $P(x) = \sum_{j=0}^{p-1} c_j x^j \in \mathbb{Q}[x]$. Over $\overline{\mathbb{Q}}$, the same Vandermonde diagonalization as in Lemma 1.3 gives $\mathrm{rk}_{\mathbb{Q}}(M) = p - \deg\gcd_{\mathbb{Q}[x]}(P(x), x^p - 1)$.

- If $p = 2$: $c_0 \neq 0$ and $c_1^2 = 0 \implies c_1 = 0$, so $M = c_0 I_2$ has rank $2 \ge 1$.
- If $p \ge 3$ is odd: $x^p - 1 = (x - 1)\Phi_p(x)$, where the cyclotomic polynomial $\Phi_p(x) = \sum_{j=0}^{p-1} x^j$ is irreducible over $\mathbb{Q}$ of degree $p - 1$. If $\Phi_p(x) \mid P(x)$, then since $\deg P \le p - 1$, $P(x) = c_0 \Phi_p(x)$, giving $c_1 = c_{p-1} = c_0 \neq 0$, violating $c_1 c_{p-1} = 0$. Therefore $\Phi_p(x) \nmid P(x)$, so $\gcd_{\mathbb{Q}[x]}(P(x), x^p - 1) \in \{1, x - 1\}$ has degree at most $1$, whence $\mathrm{rk}_{\mathbb{Q}}(M) \ge p - 1$.

Sharpness for odd $p \ge 3$: for $c = (1, -1, 0, \dots, 0)$, $c_0 = 1 \neq 0$, $c_1 c_{p-1} = (-1)\cdot 0 = 0$ and $c_j c_{p-j} = 0$ for $2 \le j \le p-2$, while $P(x) = 1 - x$ gives $\gcd_{\mathbb{Q}[x]}(P(x), x^p - 1) = x - 1$, so $\mathrm{rk}_{\mathbb{Q}}(M) = p - 1$. $\square$

*(Remark over $\mathbb{C}$: Even over $\mathbb{C}$, Chebotarev's theorem / Tao's uncertainty principle for cyclic groups of prime order [Tao 2005, *Math. Res. Lett.* 12:121–127] states $|\mathrm{supp}(c)| + |\mathrm{supp}(\hat{c})| \ge p + 1$; since any circulant fooling-set matrix of odd prime order satisfies $|\mathrm{supp}(c)| \le 1 + (p-1)/2 = (p+1)/2$, we still obtain the linear lower bound $\mathrm{rk}_{\mathbb{C}}(M) = |\mathrm{supp}(\hat{c})| \ge (p+1)/2$.)*

---

## 4. Concrete Walkthrough ($m = 1$) & Verification Summary

For $m = 1$, $p = 2$, $q = 3$, $n = 6$, $u = (0, 1)$, $v = (-1, -1, 0)$:
- $0 \bmod 2 = 0,\; 0 \bmod 3 = 0 \implies c_0 = u_0 + v_0 = 0 + (-1) = -1$
- $1 \bmod 2 = 1,\; 1 \bmod 3 = 1 \implies c_1 = u_1 + v_1 = 1 + (-1) = 0$
- $2 \bmod 2 = 0,\; 2 \bmod 3 = 2 \implies c_2 = u_0 + v_2 = 0 + 0 = 0$
- $3 \bmod 2 = 1,\; 3 \bmod 3 = 0 \implies c_3 = u_1 + v_0 = 1 + (-1) = 0$
- $4 \bmod 2 = 0,\; 4 \bmod 3 = 1 \implies c_4 = u_0 + v_1 = 0 + (-1) = -1$
- $5 \bmod 2 = 1,\; 5 \bmod 3 = 2 \implies c_5 = u_1 + v_2 = 1 + 0 = 1$

Thus $c = (-1, 0, 0, 0, -1, 1)$.

Notice $(c_1, c_5) = (0, 1)$, $(c_2, c_4) = (0, -1)$, $(c_3, c_3) = (0, 0)$, so $c_j c_{6-j} = 0$ for all $1 \le j \le 5$, and $M_1$ is
$$M_1 = \begin{pmatrix}
-1 &  1 & -1 &  0 &  0 &  0 \\
 0 & -1 &  1 & -1 &  0 &  0 \\
 0 &  0 & -1 &  1 & -1 &  0 \\
 0 &  0 &  0 & -1 &  1 & -1 \\
-1 &  0 &  0 &  0 & -1 &  1 \\
 1 & -1 &  0 &  0 &  0 & -1
\end{pmatrix}.$$
Here $P_1(x) = -1 - x^4 + x^5$. At the $6$-th roots of unity: $P_1(1) = -1$, $P_1(-1) = -3$, for primitive $3$rd roots $\omega$ ($\omega^2 + \omega + 1 = 0$) we have $P_1(\omega) = -1 - \omega + \omega^2 = -2(1 + \omega) = 2\omega^2 \neq 0$, while for primitive $6$-th roots $-\omega$ we have $(-\omega)^4 = \omega$ and $(-\omega)^5 = -\omega^2$, giving $P_1(-\omega) = -1 - \omega - \omega^2 = 0$. Hence $\gcd(P_1(x), x^6 - 1) = x^2 - x + 1 = \Phi_6(x)$ of degree $2$, and $\mathrm{rk}_{\mathbb{k}}(M_1) = 6 - 2 = 4 = 4 \cdot 1$, with $n = 6 > 4^2 / 4 = 4$.

All claims are independently checked by [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/friesen-1208.2920-circulant-fooling-rank/verify.py) (zero floats, zero `/` or `//` divisions, zero `random`), testing AST hygiene, direct fooling-set verification for $m = 1 \dots 15$, exact fraction-free $\mathbb{Q}$-rank computation for $m = 1 \dots 8$, exact `sympy` polynomial $\gcd(P_m(x), x^n - 1)$ verification in $\mathbb{Q}[x]$ for $m = 1 \dots 10$, and Theorem 2 prime-order checks.
