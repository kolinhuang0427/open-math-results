# Refutation of Conjecture 4.6 on Block-Bounded Packing Sequences for Layered Permutations

**Target:** [TARGET.md](TARGET.md) — Josefran de Oliveira Bastos and Leonardo Nagami Coregliano, *"Packing densities of layered permutations and the minimum number of monotone sequences in layered permutations"*, *Discrete Mathematics & Theoretical Computer Science* **18:2**, #7 (published June 23, 2016; `doi:10.46298/dmtcs.1313`, `arXiv:1510.07312v3`).

**Status / Verifier:** Complete, self-contained elementary algebraic refutation of standalone **Conjecture 4.6** (VoR §4, p. 23) via $\sigma = (\widehat{2}, 2, 2) = 124365$. Independently verified by pure-integer [verify.py](verify.py) (`ast`, `signal`, `sys` only; zero floats or `/`; SHA-256 `41a5375f4220c5097d37bdeceefffff6dfc0984fcb7a097d47dbbf067aee1cc6`, `511` lines, `4303` AST nodes; `125` splitting-identity tuples for $N = 2..6$ plus $N = 0, 1$, `60` FOC-identity tuples, $M_2 = 1/1458 < p_3 = 50039681/72900000000$ with exact difference $4409/8100000000$, and `14` brute-force layered host permutations for $n = 6..10$; `ALL_CHECKS_PASSED`, `RC=0`). *These finite exact checks corroborate the identities and base inequalities and do not substitute for the analytic proof below.*

---

## Scope & Main Result

In VoR *DMTCS* **18:2**, #7 (§4, pp. 22–23; matching `arXiv:1510.07312v3`), the authors state two distinct conjectures in §4:

- **Conjecture 4.6 (VoR p. 23 — refuted here):**
  *"If $\sigma$ has block sequence $(\widehat{a},\ell_1,\ell_2,\ldots,\ell_k)$ with $2\leq a\leq\ell_1\leq\ell_2\leq\cdots\leq\ell_k$, then there exists $K$ such that $p(\sigma) = \mathcal{L}_{K,[K]\setminus\{1\},\sigma}$."*

- **Conjecture 4.3 (VoR p. 22 — remains open):**
  *"Let $\sigma\in\mathfrak{S}$ be a layered permutation with $k$ layers and a total of $b$ blocks and suppose that every block of $\sigma$ has length greater or equal to $\ell$. If we have $2^\ell \geq 1+k$, then there exists a sequence $(\tau_n)_{n\in\mathbb{N}}$ of layered permutations of $b$ blocks such that $|\tau_n|<|\tau_{n+1}|$ for every $n\in\mathbb{N}$ and $\lim_{n\to\infty}p(\sigma,\tau_n) = p(\sigma)$."*

> **What is proved (Theorem 1):** For $\sigma = (\widehat{2}, 2, 2) = 124365$ (which has $a = 2$, $k = 2$, $\ell_1 = \ell_2 = 2$, and length $\ell = 6$, satisfying $2 \le a \le \ell_1 \le \ell_2$), there is **no** finite integer $K$ such that $p(\sigma) = \mathcal{L}_{K,[K]\setminus\{1\},\sigma}$. Moreover, the maximum $M_N$ of the Extended Price polynomial $p_N$ over the probability simplex satisfies $M_N < M_{N+1}$ strictly for every $N \ge 2$.
>
> **What remains open (not claimed):** Conjecture 4.3 (VoR p. 22), Question 4.8 (VoR p. 23), and Myers' Conjecture 1.8 (VoR §1) are **not** settled by this result.

---

## 1. Setup and Extended Price Polynomial (VoR §2.1, p. 10)

Let $\sigma = (\widehat{2}, 2, 2) = 124365$, so $a = 2$, $k = 2$, $\ell_1 = \ell_2 = 2$, $\ell = 6$, and $\ell_i = 1$ for all $i \le 0$. Following VoR §2.1 (p. 10) verbatim, for every integer $N \ge 1$ (and setting $p_0 := 0$ by convention for $N = 0$), define the polynomial $p_N \in \mathbb{R}[y, x_1, \dots, x_N]$ by
$$p_N(y, x_1, \dots, x_N) = \sum_{u=0}^{2} \frac{y^u}{u!} \sum_{I \in \binom{[N]}{4 - u}} x_I^{\ell_{[-1 + u .. 2]}}.$$
Expanding the three summands ($u = 2, 1, 0$, corresponding to taking $2$, $1$, or $0$ entries of the leading increasing pair $12$ from the antilayer of weight $y$ and the remaining entries from distinct decreasing layers of weights $x_1, \dots, x_N$, with $43$ and $65$ coming from two later decreasing layers) yields
$$p_N(y, x_1, \dots, x_N) = \frac{y^2}{2}\sum_{1 \le i < j \le N} x_i^2 x_j^2 + y\sum_{1 \le r < i < j \le N} x_r x_i^2 x_j^2 + \sum_{1 \le r < s < i < j \le N} x_r x_s x_i^2 x_j^2,$$
where empty sums are $0$ (in particular, $p_0 = p_1 = 0$).

For each $N \ge 0$, define the compact simplex
$$\Delta_N := \Bigl\{(y, x_1, \dots, x_N) \in \mathbb{R}^{N+1} : y \ge 0,\; x_1, \dots, x_N \ge 0,\; y + \sum_{i=1}^N x_i = 1\Bigr\}$$
and set
$$M_N := \max_{(y, x_1, \dots, x_N) \in \Delta_N} p_N(y, x_1, \dots, x_N).$$
Note that $M_N$ is attained for every $N \ge 0$ because $p_N$ is continuous and $\Delta_N$ is compact and nonempty. By VoR §2.1 (p. 10) and Theorem 2.5 (VoR pp. 8–9), since $\frac{\ell!}{\prod_{i=1}^k \ell_i!} = \frac{6!}{2!\,2!} = 180$, we have
$$\mathcal{L}_{N, [N]\setminus\{1\}, \sigma} = 180\,M_N, \qquad p(\sigma) = \lim_{N\to\infty} \mathcal{L}_{N, [N]\setminus\{1\}, \sigma} = 180 \lim_{N\to\infty} M_N.$$
*(Indexing note: VoR §2.1, p. 10 writes $\mathcal{L}_{N,[N]\setminus\{1\},\sigma}$ for the polynomial $p_N$ having $1$ antilayer variable $y$ and $N$ decreasing-layer variables $x_1, \dots, x_N$, i.e., $N+1$ total active blocks. Because the proof rules out every finite $N$, the refutation holds identically under either indexing convention.)*

Moreover, the sequence $(M_N)_{N \ge 0}$ is non-decreasing, because appending $x_{N+1} = 0$ embeds $\Delta_N$ into $\Delta_{N+1}$ with $p_{N+1}(y, x_1, \dots, x_N, 0) = p_N(y, x_1, \dots, x_N)$. Hence $M_N \le p(\sigma)/180$ for every $N \ge 0$.

---

## 2. Exact Splitting Identity

For any $N \ge 0$ and variables $x = (x_1, \dots, x_N)$, define
$$S_1(x) := \sum_{i=1}^N x_i^2, \qquad S_2(x) := \sum_{1 \le i < j \le N} x_i^2 x_j^2,$$
$$T_1(x) := \sum_{1 \le r < i < j \le N} x_r x_i^2 x_j^2, \qquad T_0(x) := \sum_{1 \le r < s < i < j \le N} x_r x_s x_i^2 x_j^2,$$
with empty sums equal to $0$. Thus $p_N(y, x) = \frac{y^2}{2} S_2(x) + y T_1(x) + T_0(x)$.

**Lemma 1 (Exact Splitting Identity).** *For every integer $N \ge 0$ and all real numbers $y, \varepsilon, x_1, \dots, x_N$,*
$$p_{N+1}(y - \varepsilon, \varepsilon, x_1, \dots, x_N) - p_N(y, x_1, \dots, x_N) = \frac{\varepsilon^2}{2}\Bigl((y - \varepsilon)^2 S_1(x) - S_2(x)\Bigr). \tag{1}$$

*Proof.* Partition the monomials of $p_{N+1}(y - \varepsilon, \varepsilon, x_1, \dots, x_N)$ by the exponent of its first decreasing-layer variable $\varepsilon$ (which sits before $x_1, \dots, x_N$, so its exponent can be $0$, $1$, or $2$):
- **Exponent $0$ in $\varepsilon$:** $\frac{(y - \varepsilon)^2}{2} S_2(x) + (y - \varepsilon) T_1(x) + T_0(x)$.
- **Exponent $1$ in $\varepsilon$:** $(y - \varepsilon)\varepsilon S_2(x) + \varepsilon T_1(x)$ (coming from the $y$-linear sum with $r = 1$ and the $y$-free sum with $r = 1$, respectively).
- **Exponent $2$ in $\varepsilon$:** $\frac{(y - \varepsilon)^2}{2} \varepsilon^2 S_1(x)$ (coming from the $\frac{y^2}{2}$ sum with $i = 1$ and $j \in \{2, \dots, N+1\}$; note exponent $2$ cannot occur in the $T_1$ or $T_0$ sums because no layer precedes $\varepsilon$).

Adding the three parts and noticing that $(y - \varepsilon) T_1(x) + \varepsilon T_1(x) = y T_1(x)$ and
$$\frac{(y - \varepsilon)^2}{2} + (y - \varepsilon)\varepsilon - \frac{y^2}{2} = \frac{(y^2 - 2y\varepsilon + \varepsilon^2) + (2y\varepsilon - 2\varepsilon^2) - y^2}{2} = -\frac{\varepsilon^2}{2},$$
we obtain
$$p_{N+1}(y - \varepsilon, \varepsilon, x) - p_N(y, x) = -\frac{\varepsilon^2}{2} S_2(x) + \frac{(y - \varepsilon)^2}{2}\varepsilon^2 S_1(x) = \frac{\varepsilon^2}{2}\Bigl((y - \varepsilon)^2 S_1(x) - S_2(x)\Bigr). \qquad \square$$

---

## 3. Base Inequality $M_2 < M_3$

**Lemma 2.** *$M_0 = M_1 = 0 < M_2 = \frac{1}{1458} < M_3$.*

*Proof.* For $N \le 1$, $p_N$ is identically $0$, so $M_0 = M_1 = 0$. For $N = 2$, $p_2(y, x_1, x_2) = \frac{1}{2} y^2 x_1^2 x_2^2$. By AM–GM on the nonnegative numbers $y, x_1, x_2$ with sum $1$,
$$y x_1 x_2 \le \left(\frac{y + x_1 + x_2}{3}\right)^3 = \frac{1}{27},$$
with equality at $(y, x_1, x_2) = (\frac{1}{3}, \frac{1}{3}, \frac{1}{3}) \in \Delta_2$. Hence $M_2 = \frac{1}{2 \cdot 27^2} = \frac{1}{1458} > 0$.

Now apply Lemma 1 with $N = 2$, $(y, x_1, x_2) = (\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$, and $\varepsilon = \frac{1}{100}$. Then $(\frac{97}{300}, \frac{1}{100}, \frac{1}{3}, \frac{1}{3}) \in \Delta_3$, $S_1(\frac{1}{3}, \frac{1}{3}) = \frac{2}{9}$, $S_2(\frac{1}{3}, \frac{1}{3}) = \frac{1}{81}$, and $y - \varepsilon = \frac{97}{300}$, so $(y - \varepsilon)^2 S_1 = \frac{97^2 \cdot 2}{900^2}$. Therefore
$$M_3 - M_2 \ge p_3\!\left(\tfrac{97}{300}, \tfrac{1}{100}, \tfrac{1}{3}, \tfrac{1}{3}\right) - \frac{1}{1458} = \frac{1}{20000}\left(\frac{97^2 \cdot 2}{900^2} - \frac{1}{81}\right) = \frac{1}{20000}\cdot\frac{18818 - 10000}{810000} = \frac{8818}{16200000000} = \frac{4409}{8100000000} > 0.$$
*(Equivalently, $p_3(\frac{97}{300}, \frac{1}{100}, \frac{1}{3}, \frac{1}{3}) = \frac{50039681}{72900000000} > \frac{50000000}{72900000000} = \frac{1}{1458}$.)* $\square$

---

## 4. Refutation of Conjecture 4.6

**Theorem 1.** *For $\sigma = (\widehat{2}, 2, 2) = 124365$, we have $M_N < M_{N+1}$ strictly for every integer $N \ge 2$. In particular, there is no finite $K$ such that $p(\sigma) = \mathcal{L}_{K, [K]\setminus\{1\}, \sigma}$, so Conjecture 4.6 is false.*

*Proof.* First note that the second sentence follows immediately from the first: since $(M_n)_{n \ge 0}$ is non-decreasing and $p(\sigma)/180 = \lim_{n \to \infty} M_n$, for every integer $N \ge 0$ we have $M_N < M_{\max(N,2)+1} \le p(\sigma)/180$, so $\mathcal{L}_{N,[N]\setminus\{1\},\sigma} = 180 M_N < p(\sigma)$.

To prove $M_N < M_{N+1}$ for every $N \ge 2$, Lemma 2 already covers $N = 2$. Suppose for contradiction that $M_N = M_{N+1}$ for some integer $N \ge 3$. Let $m \in \{3, \dots, N\}$ be the **smallest** integer such that $M_m = M_N$. Since $M_2 < M_3 \le M_N$ (Lemma 2), we have $M_{m-1} < M_m = M_N \le M_{m+1} \le M_{N+1} = M_N$, hence
$$M_{m-1} < M_m = M_{m+1}.$$

By compactness of $\Delta_m$, let $(y, x_1, \dots, x_m) \in \Delta_m$ be a global maximizer of $p_m$ on $\Delta_m$, so $p_m(y, x_1, \dots, x_m) = M_m$. Set $x := (x_1, \dots, x_m)$ and $x' := (x_2, \dots, x_m)$, and abbreviate
$$S_1 := S_1(x), \quad S_2 := S_2(x), \quad S_1' := S_1(x'), \quad S_2' := S_2(x').$$
By definition, $S_1 = S_1' + x_1^2$ and $S_2 = S_2' + x_1^2 S_1'$.

We establish three strict positivity properties:
1. **$x_1 > 0$:** If $x_1 = 0$, then $(y, x') \in \Delta_{m-1}$ and $M_m = p_m(y, 0, x') = p_{m-1}(y, x') \le M_{m-1} < M_m$, a contradiction.
2. **$y > 0$:** If $y = 0$, then $(x_1, x') \in \Delta_{m-1}$. Applying Lemma 1 to $(x_1, x')$ with $\varepsilon = x_1$ gives
   $$M_m = p_m(0, x_1, x') = p_{m-1}(x_1, x') - \frac{x_1^2}{2} S_2' \le p_{m-1}(x_1, x') \le M_{m-1} < M_m,$$
   a contradiction.
3. **$S_2' > 0$ and $S_1' > 0$:** If $S_2' = 0$, then at most one coordinate of $x'$ is nonzero (since $x_i^2 x_j^2 = 0$ for all $2 \le i < j \le m$). Deleting all zero coordinates from $x$ leaves a point in $\Delta_2$ (padding with a zero if needed) with the same value of $p_m$, since $p_m$ is symmetric under dropping zero coordinates. Thus $M_m \le M_2 < M_3 \le M_m$, a contradiction. Hence $S_2' > 0$, which forces $S_1' > 0$.

Now consider the one-variable perturbation $\varphi(t) := p_m(y - t, x_1 + t, x')$. Because $y > 0$ and $x_1 > 0$, the point $(y - t, x_1 + t, x')$ belongs to $\Delta_m$ for every $t \in (-x_1, y)$, so $\varphi$ attains a local maximum at the interior point $t = 0$. Applying Lemma 1 to $(y + x_1, x')$ with $\varepsilon = x_1 + t$ (noting $(y + x_1) - (x_1 + t) = y - t$) gives
$$\varphi(t) = p_{m-1}(y + x_1, x') + \frac{(x_1 + t)^2}{2}\Bigl((y - t)^2 S_1' - S_2'\Bigr).$$
Differentiating with respect to $t$ and evaluating at $t = 0$ yields
$$0 = \varphi'(0) = x_1\bigl(y^2 S_1' - S_2'\bigr) + \frac{x_1^2}{2}\bigl(-2y S_1'\bigr) = x_1\bigl(y^2 S_1' - S_2'\bigr) - x_1^2 y S_1'.$$
Dividing by $x_1 > 0$, we obtain
$$y^2 S_1' - S_2' = x_1 y S_1'. \tag{2}$$
Rearranging (2) gives $(y - x_1) y S_1' = S_2' > 0$. Since $y > 0$ and $S_1' > 0$, this forces $y - x_1 > 0$.

Substituting $S_1 = S_1' + x_1^2$, $S_2 = S_2' + x_1^2 S_1'$, and (2) into $y^2 S_1 - S_2$ yields
$$y^2 S_1 - S_2 = (y^2 S_1' - S_2') + x_1^2(y^2 - S_1') = x_1 y S_1' + x_1^2 y^2 - x_1^2 S_1' = x_1(y - x_1) S_1' + x_1^2 y^2.$$
Because $x_1 > 0$, $y - x_1 > 0$, $S_1' > 0$, and $y > 0$, both summands are strictly positive, so $y^2 S_1 - S_2 > 0$.

Finally, by continuity of $\varepsilon \mapsto (y - \varepsilon)^2 S_1 - S_2$ at $\varepsilon = 0$, choose $\varepsilon \in (0, y)$ sufficiently small that $(y - \varepsilon)^2 S_1 - S_2 > 0$. Then $(y - \varepsilon, \varepsilon, x_1, \dots, x_m) \in \Delta_{m+1}$, and Lemma 1 gives
$$M_{m+1} \ge p_{m+1}(y - \varepsilon, \varepsilon, x_1, \dots, x_m) = p_m(y, x_1, \dots, x_m) + \frac{\varepsilon^2}{2}\Bigl((y - \varepsilon)^2 S_1 - S_2\Bigr) > M_m,$$
contradicting $M_{m+1} = M_m$. $\square$
