# Optimality of Syndrome Decoding for One-Way Decoding

## Problem Statement (Verbatim from Primary Source)

From Chin Ho Lee and Emanuele Viola, *"Some Limitations of the Sum of Small-Bias Distributions"*, *Theory of Computing*, Vol. 13 (16), 2017, **Section 1.2 ("Our techniques"), pp. 6–7** (`DOI: 10.4086/toc.2017.v013a016`):

> "The threshold discriminator is simply syndrome decoding: To decode from $e$ errors it can be realized by computing the syndrome in a one-way fashion using space $O(e \log q)$, where $q$ is the size of the underlying field of the code. For a given constant $c$, setting $q = n$, message length $k = d^\perp - 1 = n - O(c)$, and $e = O(c)$ we obtain a one-way space $O(c \log n)$ distinguisher for the sum of two distributions with bias $n^{-c}$.
>
> Naturally, one might try to eliminate the dependence on $c$ in the $O(c \log n)$ space bound with a different choice of $e$ and $q$, which would answer the "RL question" in the negative. In Claim 2.2 however we show that to obtain $n^{-c}$ bias, the space $O(e \log q)$ for syndrome decoding must be of $\Omega(c \log n)$, regardless of the code and the alphabet. Thus our result is the best possible that can be obtained using syndrome decoding. We raise the question of whether syndrome decoding is optimal for one-way decoding in this setting of parameters, and specifically if it is possible to devise a one-way decoding algorithm using space $o(e \log q)$. There do exist alternative one-way decoding algorithms, cf. [30], but apparently not for our setting of parameters of $e = O(1)$ and $k = n - O(1)$."

And **Section 2.3, p. 10**:

> "**Claim 2.2.** *For every $q \ge n+1$, let $C$ be an $[n,k,d]$ code over $\mathbb{F}_q$ which decodes from $e$ errors, and $d^\perp$ be its dual minimum distance. If $C$ satisfies $(1 - d^\perp/n)^e < q^{-c}$ for sufficiently large $c$, then we have $e \log q = \Omega(c \log n)$.*"

*(Note: Definition 1.13 defines a threshold-$e$ discriminator for $C$ as an algorithm deciding whether $y \in \mathbb{F}_q^n$ satisfies $d_H(y, C) \le e$. Fact 1.12 defines the noise distribution $N_e$ on $\mathbb{F}_q^n$ as the sum of $e$ independent vectors $z^{(1)}, \dots, z^{(e)}$, each choosing a uniformly random coordinate $i_\ell \in [n]$ and a uniformly random symbol $a_\ell \in \mathbb{F}_q$, and sets $D_e = C + N_e$ where $C$ also denotes the uniform distribution on the code $C$.)*

---

## Setup and Model

Let $\mathbb{F}_q$ be a finite field of size $q = p_0^m$ ($p_0$ prime, $m \ge 1$), and let $C \subseteq \mathbb{F}_q^n$ be a linear $[n, k, d]$ code of codimension $r = n - k \ge 1$, with parity-check matrix $H \in \mathbb{F}_q^{r \times n}$ of rank $r$ (so $C = \{x \in \mathbb{F}_q^n : Hx = 0\}$) and dual code $C^\perp = \{H^T \alpha : \alpha \in \mathbb{F}_q^r\}$ of minimum Hamming distance $d^\perp \ge 1$.

Throughout, assume **$d^\perp > \lceil n/2 \rceil$** (in particular, this holds for every code with $k = d^\perp - 1 = n - O(c)$ for $n$ sufficiently large, and for every Reed–Solomon / MDS code with $k \ge n/2$, since $d^\perp = k + 1$). Note that by the Singleton bound on $C^\perp$, $d^\perp \le k + 1 = n - r + 1$, so $d^\perp > \lceil n/2 \rceil$ implies $r \le \lfloor n/2 \rfloor$.

Partition $[n] = L \sqcup R$ with $L = \{1, \dots, \lfloor n/2 \rfloor\}$ and $R = \{\lfloor n/2 \rfloor + 1, \dots, n\}$ (any permutation of the reading order yields the same partition sizes and the same proof). Write $H = [H_L \mid H_R]$ with $H_L \in \mathbb{F}_q^{r \times |L|}$ and $H_R \in \mathbb{F}_q^{r \times |R|}$.

A *(randomized) one-way space-$s$ algorithm* $A$ makes a single pass over the symbols $y_1, \dots, y_n$ from left to right (possibly using unbounded public and/or private randomness $\rho$ independent of $y$). After reading $y_L$, its memory stores a state $\sigma = A_L(y_L; \rho) \in S$ with $|S| \le 2^s$; after reading $y_R$, it outputs $A(y; \rho) = A_R(\sigma, y_R; \rho)$.

*(All logarithms $\log_2$ are base $2$.)*

---

## Structural Lemma

**Lemma 1.** *Let $C \subseteq \mathbb{F}_q^n$ be a linear $[n, k, d]$ code with parity-check matrix $H \in \mathbb{F}_q^{r \times n}$ ($\operatorname{rank} H = r = n - k$) and dual minimum distance $d^\perp > \lceil n/2 \rceil$. Let $L, R$ be as above. Then:*
1. *$\operatorname{rank}(H_L) = r$ and $\operatorname{rank}(H_R) = r$.*
2. *For $c \sim U(C)$, the projection $c_L$ is uniformly distributed over $\mathbb{F}_q^{|L|}$.*
3. *For every $z = (z_L, z_R) \in \mathbb{F}_q^n$ and every $y_L \in \mathbb{F}_q^{|L|}$, if $c \sim U(C)$ and $y = c + z$, then $y_L \sim U(\mathbb{F}_q^{|L|})$ independently of $z$, and conditioned on $(z, y_L)$, the suffix $y_R$ is uniformly distributed over the affine coset $\{w \in \mathbb{F}_q^{|R|} : H_R w = Hz - H_L y_L\}$.*

**Proof.**
1. Suppose $\alpha \in \mathbb{F}_q^r$ satisfies $H_L^T \alpha = 0$. Then $v := H^T \alpha \in C^\perp$ vanishes on $L$, so $\operatorname{wt}(v) \le |R| = \lceil n/2 \rceil < d^\perp$. Hence $v = 0$. Since $\operatorname{rank}(H) = r$, $\alpha = 0$. Thus $\operatorname{rank}(H_L) = r$. By the same argument using $|L| = \lfloor n/2 \rfloor < d^\perp$, $\operatorname{rank}(H_R) = r$.
2. Let $G \in \mathbb{F}_q^{k \times n}$ be a generator matrix of $C$, and let $G_L \in \mathbb{F}_q^{k \times |L|}$ consist of the columns indexed by $L$. If $\beta \in \mathbb{F}_q^{|L|}$ satisfies $G_L \beta = 0$, then $(\beta, 0) \in \ker(G) = C^\perp$ has weight at most $|L| < d^\perp$, so $\beta = 0$. Thus the columns of $G_L$ are linearly independent, so $G_L^T : \mathbb{F}_q^k \to \mathbb{F}_q^{|L|}$ is surjective. Since $c_L = G_L^T m$ for $m \sim U(\mathbb{F}_q^k)$, $c_L \sim U(\mathbb{F}_q^{|L|})$.
3. Fix any $z = (z_L, z_R) \in \mathbb{F}_q^n$. Since $c_L \sim U(\mathbb{F}_q^{|L|})$, the shift $y_L = c_L + z_L$ is uniform over $\mathbb{F}_q^{|L|}$ regardless of $z$; hence $y_L \sim U(\mathbb{F}_q^{|L|})$ independently of $z$. Moreover, conditioned on $c_L = y_L - z_L$, the vector $c_R$ is uniform over the nonempty set $\{v \in \mathbb{F}_q^{|R|} : (c_L, v) \in C\} = \{v \in \mathbb{F}_q^{|R|} : H_R v = -H_L c_L\}$. Therefore $y_R = c_R + z_R$ is uniform over
   $$\{w \in \mathbb{F}_q^{|R|} : H_R w = -H_L c_L + H_R z_R\}.$$
   Substituting $c_L = y_L - z_L$ gives $-H_L c_L + H_R z_R = -H_L y_L + H_L z_L + H_R z_R = Hz - H_L y_L$. $\square$

---

## Theorem A: Randomized One-Way Distinguishers ($D_e$ vs. $U$)

**Theorem A.** *Let $C \subseteq \mathbb{F}_q^n$ be a linear $[n, k, d]$ code with $d^\perp > \lceil n/2 \rceil$, let $e \ge 1$ be an integer, and set $\varepsilon := (1 - d^\perp/n)^e$. Let $A$ be any (possibly randomized, public- or private-coin) one-way space-$s$ algorithm reading $y_1, \dots, y_n \in \mathbb{F}_q^n$ such that*
$$\bigl|\Pr_{y \sim D_e, \rho}[A(y; \rho) = 1] - \Pr_{y \sim U, \rho}[A(y; \rho) = 1]\bigr| \ge \gamma > 0 \qquad \text{and} \qquad \Pr_{y \sim U, \rho}[A(y; \rho) = 1] \le p.$$
*Then*
$$s \ge 2 \log_2(1/\varepsilon) + \log_2(1/p) - 2 \log_2(1/\gamma).$$
*The same bound holds with $D_e$ replaced by $D_e + D_e = D_{2e}$ and $\varepsilon$ replaced by $\varepsilon^2 = (1 - d^\perp/n)^{2e}$.*

*(Note: if $d^\perp = n$, then $\varepsilon = 0$ and $D_e = U$, so the hypothesis $\gamma > 0$ cannot occur and the claim holds vacuously; if $\Pr_{y \sim U}[A=1] \ge 1 - p$, apply Theorem A to $1 - A$.)*

**Proof.**
Fix any realization $\rho$ of all random coins of $A$ (public and private), yielding deterministic functions $A_L : \mathbb{F}_q^{|L|} \to S$ ($|S| \le 2^s$) and $A_R : S \times \mathbb{F}_q^{|R|} \to \{0, 1\}$. Put
$$\gamma(\rho) := \Pr_{y \sim D_e}[A(y;\rho) = 1] - \Pr_{y \sim U}[A(y;\rho) = 1], \qquad p(\rho) := \Pr_{y \sim U}[A(y;\rho) = 1].$$

For each $\sigma \in S$ and $u, t \in \mathbb{F}_q^r$, define
$$f_\sigma(u) := \Pr_{y_L \sim U(\mathbb{F}_q^{|L|})}[A_L(y_L) = \sigma \mid H_L y_L = u], \qquad g_\sigma(t) := \Pr_{y_R \sim U(\mathbb{F}_q^{|R|})}[A_R(\sigma, y_R) = 1 \mid H_R y_R = t],$$
and set $h_\sigma(u) := g_\sigma(-u)$. Since $\operatorname{rank}(H_L) = \operatorname{rank}(H_R) = r$ (Lemma 1.1), $H_L y_L$ and $H_R y_R$ are each uniformly distributed over $\mathbb{F}_q^r$ when $y_L, y_R$ are uniform, so all conditional probabilities are well-defined and lie in $[0, 1]$. Write
$$w_\sigma := \mathbb{E}_{u \sim U(\mathbb{F}_q^r)}[f_\sigma(u)] = \Pr_{y_L}[A_L(y_L) = \sigma], \qquad \nu_\sigma := \mathbb{E}_{u \sim U(\mathbb{F}_q^r)}[h_\sigma(u)] = \Pr_{y_R}[A_R(\sigma, y_R) = 1].$$
Then $p(\rho) = \sum_{\sigma \in S} w_\sigma \nu_\sigma$.

Equip $\mathbb{C}^{\mathbb{F}_q^r}$ with the normalized inner product $\langle a, b \rangle := \mathbb{E}_{u \sim U(\mathbb{F}_q^r)}[a(u)\overline{b(u)}]$ and norm $\|a\|_2 = \sqrt{\langle a, a \rangle}$. Define linear operators $T_e, J$ on $\mathbb{C}^{\mathbb{F}_q^r}$ by
$$(T_e h)(u) := \mathbb{E}_{z \sim N_e}[h(u - Hz)], \qquad (Jh)(u) := \mathbb{E}_{v \sim U(\mathbb{F}_q^r)}[h(v)].$$

Under $y \sim U$, $\Pr_U[A(y;\rho) = 1] = \sum_{\sigma \in S} w_\sigma \nu_\sigma = \sum_{\sigma \in S} \langle f_\sigma, J h_\sigma \rangle$.

Under $y = c + z \sim D_e$, by Lemma 1.3, $y_L$ is uniform over $\mathbb{F}_q^{|L|}$ independently of $z$, and conditioned on $(z, y_L)$, $y_R$ is uniform over $\{w \in \mathbb{F}_q^{|R|} : H_R w = -(H_L y_L - Hz)\}$. Hence
\begin{align*}
\Pr_{y \sim D_e}[A(y;\rho) = 1]
&= \sum_{\sigma \in S} \mathbb{E}_{z \sim N_e}\, \mathbb{E}_{y_L \sim U(\mathbb{F}_q^{|L|})}\!\left[\mathbf{1}[A_L(y_L) = \sigma]\, g_\sigma(-(H_L y_L - Hz))\right] \\
&= \sum_{\sigma \in S} \mathbb{E}_{u \sim U(\mathbb{F}_q^r)}\!\left[f_\sigma(u)\, \mathbb{E}_{z \sim N_e}[h_\sigma(u - Hz)]\right]
= \sum_{\sigma \in S} \langle f_\sigma, T_e h_\sigma \rangle.
\end{align*}
Subtracting gives $\gamma(\rho) = \sum_{\sigma \in S} \langle f_\sigma, (T_e - J) h_\sigma \rangle$.

We now compute the spectrum of $T_e - J$. Let $q = p_0^m$ ($p_0$ prime), $\omega = e^{2\pi i/p_0}$, and $\operatorname{Tr} : \mathbb{F}_q \to \mathbb{F}_{p_0}$ be the field trace (a surjective $\mathbb{F}_{p_0}$-linear map). For each $\alpha \in \mathbb{F}_q^r$, let $\chi_\alpha(u) := \omega^{\operatorname{Tr}(\langle \alpha, u \rangle)}$. The family $\{\chi_\alpha\}_{\alpha \in \mathbb{F}_q^r}$ is an orthonormal basis of $(\mathbb{C}^{\mathbb{F}_q^r}, \langle \cdot, \cdot \rangle)$: for $\alpha \neq \beta$, $\langle \alpha - \beta, u \rangle$ is uniform on $\mathbb{F}_q$, so $\operatorname{Tr}(\langle \alpha - \beta, u \rangle)$ is uniform on $\mathbb{F}_{p_0}$ and $\mathbb{E}_u[\chi_\alpha(u)\overline{\chi_\beta(u)}] = 0$.

Each $\chi_\alpha$ is an eigenfunction of $T_e$:
$$(T_e \chi_\alpha)(u) = \mathbb{E}_{z \sim N_e}\!\left[\omega^{\operatorname{Tr}(\langle \alpha, u - Hz \rangle)}\right] = \chi_\alpha(u)\, \mathbb{E}_{z \sim N_e}\!\left[\omega^{-\operatorname{Tr}(\langle H^T \alpha, z \rangle)}\right].$$
Write $v := H^T \alpha \in C^\perp$ and $z = \sum_{\ell=1}^e z^{(\ell)}$, where each $z^{(\ell)}$ independently sets a uniformly random coordinate $i_\ell \in [n]$ to a uniformly random $a_\ell \in \mathbb{F}_q$. By independence,
$$\lambda_\alpha := \mathbb{E}_{z \sim N_e}\!\left[\omega^{-\operatorname{Tr}(\langle v, z \rangle)}\right] = \left(\frac{1}{n} \sum_{i=1}^n \mathbb{E}_{a \sim U(\mathbb{F}_q)}\!\left[\omega^{-\operatorname{Tr}(a v_i)}\right]\right)^e = \left(\frac{n - \operatorname{wt}(v)}{n}\right)^e,$$
because $\mathbb{E}_a[\omega^{-\operatorname{Tr}(a v_i)}] = 1$ if $v_i = 0$ and $0$ if $v_i \neq 0$.

Moreover, $J\chi_0 = \chi_0$ and $J\chi_\alpha = 0$ for all $\alpha \neq 0$. Thus $T_e - J$ is diagonalized by the orthonormal basis $\{\chi_\alpha\}$ with eigenvalue $0$ at $\alpha = 0$ and eigenvalue $\lambda_\alpha$ at $\alpha \neq 0$. For every $\alpha \neq 0$, since $\operatorname{rank}(H) = r$, we have $v = H^T \alpha \in C^\perp \setminus \{0\}$, so $\operatorname{wt}(v) \ge d^\perp$ and hence $0 \le \lambda_\alpha \le (1 - d^\perp/n)^e = \varepsilon$. Consequently, the operator norm satisfies
$$\|T_e - J\|_{2 \to 2} = \max_{\alpha \neq 0} |\lambda_\alpha| \le \varepsilon.$$

Since $f_\sigma(u), h_\sigma(u) \in [0, 1]$ everywhere, we have $\|f_\sigma\|_2^2 = \mathbb{E}[f_\sigma^2] \le \mathbb{E}[f_\sigma] = w_\sigma$ and $\|h_\sigma\|_2^2 = \mathbb{E}[h_\sigma^2] \le \mathbb{E}[h_\sigma] = \nu_\sigma$. By Cauchy–Schwarz (first in $\mathbb{C}^{\mathbb{F}_q^r}$, then over $\sigma \in S$),
$$|\gamma(\rho)| \le \sum_{\sigma \in S} \|T_e - J\|_{2 \to 2}\, \|f_\sigma\|_2 \|h_\sigma\|_2 \le \varepsilon \sum_{\sigma \in S} \sqrt{w_\sigma \nu_\sigma} \le \varepsilon \sqrt{|S| \sum_{\sigma \in S} w_\sigma \nu_\sigma} = \varepsilon \sqrt{|S|\, p(\rho)}.$$

Taking expectation over $\rho$ and applying Jensen's inequality to the concave function $t \mapsto \sqrt{t}$,
$$\gamma \le \bigl|\mathbb{E}_\rho[\gamma(\rho)]\bigr| \le \mathbb{E}_\rho\bigl[|\gamma(\rho)|\bigr] \le \varepsilon \sqrt{|S|}\, \mathbb{E}_\rho\bigl[\sqrt{p(\rho)}\bigr] \le \varepsilon \sqrt{|S|\, \mathbb{E}_\rho[p(\rho)]} \le \varepsilon \sqrt{2^s p}.$$
Squaring and taking $\log_2$ yields $s \ge 2 \log_2(1/\varepsilon) + \log_2(1/p) - 2 \log_2(1/\gamma)$.

For $D_e + D_e$, since $C$ is linear and $N_e + N_e = N_{2e}$, we have $D_e + D_e = D_{2e}$, so applying the same proof with $2e$ in place of $e$ replaces $\varepsilon$ by $(1 - d^\perp/n)^{2e} = \varepsilon^2$. $\square$

### Corollaries of Theorem A

1. **Generalizing Claim 2.2 to arbitrary randomized one-way algorithms.** If $q \ge n + 1$ and $C$ satisfies $d^\perp > \lceil n/2 \rceil$ and $(1 - d^\perp/n)^e < q^{-c}$ for sufficiently large $c$ (the hypotheses of Claim 2.2, together with $d^\perp > \lceil n/2 \rceil$), then any randomized one-way space-$s$ algorithm distinguishing $D_e$ (resp. $D_{2e}$) from $U$ with constant advantage $\gamma = \Omega(1)$ and false-positive rate $p \le 1$ requires
   $$s > 2c \log_2 q - O(1) = \Omega(c \log n) \qquad (\text{resp. } s > 4c \log_2 q - O(1)).$$

2. **Optimality of syndrome decoding ($s = \Omega(e \log q)$) for MDS / Reed–Solomon codes.** For any Reed–Solomon (or MDS) $[n, n - r, r + 1]$ code over $\mathbb{F}_q$ ($q \ge n$) with $2e + 1 \le r \le \lfloor n/2 \rfloor$, we have $d^\perp = n - r + 1$, so $\varepsilon = ((r-1)/n)^e$. Every randomized one-way algorithm distinguishing $D_e$ from $U$ with $\gamma = \Omega(1)$ and $p \le 1/2$ requires
   $$s \ge 2e \log_2\!\left(\frac{n}{r - 1}\right) - O(1)$$
   (and $s \ge 4e \log_2(n/(r-1)) - O(1)$ for $D_{2e}$). In particular:
   - In Lee–Viola's parameter regime ($q = \Theta(n)$, $r = O(e)$, $e = O(c)$ — more generally, whenever $q = n^{1+o(1)}$ and $r = n^{o(1)}$), this yields $s \ge (2 - o(1)) e \log_2 q = \Omega(e \log q)$ (resp. $(4 - o(1)) e \log_2 q$ for $D_{2e}$).
   - For any fixed $\alpha \in (0, 1)$, if $r \le n^{1-\alpha}$ and $q = n^{O(1)}$, this yields $s \ge (2\alpha - o(1)) e \log_2 n = \Omega(e \log q)$ (resp. $(4\alpha - o(1)) e \log_2 n$). For arbitrary $q \ge n$, the bound gives $\Omega(e \log n)$ (see the remark after Corollary 3 showing why $q = n^{O(1)}$ is necessary for two-sided $\Omega(e \log q)$).

3. **Randomized one-way threshold-$e$ discriminators.** Let $B_e := \{Hz : z \in \mathbb{F}_q^n, \operatorname{wt}(z) \le e\}$. For any $[n, k, d]$ code with $r \ge 2e + 1$ and $q \ge n + 1$,
   $$\Pr_{y \sim U}[d_H(y, C) \le e] = \frac{|B_e|}{q^r} \le \frac{1}{q^r} \sum_{j=0}^e \binom{n}{j}(q-1)^j \le \frac{q^{2e}}{q^r} \sum_{j=0}^e \frac{1}{j!} < 3 q^{2e - r} \le \frac{3}{q}.$$
   Since every $y \in \operatorname{supp}(D_e)$ satisfies $d_H(y, C) \le e$, any randomized one-way threshold-$e$ discriminator with error $\le 1/3$ distinguishes $D_e$ from $U$ with $\gamma \ge 2/3 - (1/3 + 3/q) \ge 1/6$ (for $q \ge 18$) and $p \le 1/3 + 3/q \le 1/2$. By Theorem A, for any RS/MDS code with $2e + 1 \le r \le \lfloor n/2 \rfloor$, it requires $s \ge 2e \log_2(n/(r-1)) - 5$ bits — hence $\Omega(e \log q)$ whenever $q = n^{O(1)}$ and $r \le n^{1-\alpha}$ (and $(2 - o(1))e\log_2 q$ when $q = n^{1+o(1)}, r = n^{o(1)}$). With one-sided soundness $p = |B_e|/q^r$ and $\gamma \ge 1/2$, for $n = q - 1 \ge 4e - 1$, $\sum_{j=0}^e \frac{e!}{j! q^{2(e-j)}} \le \sum_{j=0}^e (e/q^2)^{e-j} < 2$ gives $1/p > q^{r-2e} e!/2$, and $2e\log_2(q/(q-1)) \le 2e/((q-1)\ln 2) < 1$ gives $s \ge r\log_2 q - 2e\log_2(r-1) + \log_2(e!) - 4$ (for arbitrary $q = n + 1 \ge 4e$; more generally, for arbitrary $q \ge n + 1$, $|B_e| < 3 n^e q^e$ gives $(r - e)\log_2 q$ dependence via $\log_2(1/p)$).

   *(Tightness remark: for $e = 1$, $r = 3$, sending $(s_1, s_2) \in \mathbb{F}_q^2$ plus an $O(1)$-bit random hash of $s_3$ lets Bob check $s_3 = (s_2 + t_2)^2/(s_1 + t_1) - t_3$ when $s_1 + t_1 \neq 0$ (also verifying $(s_2 + t_2)/(s_1 + t_1) \in \{\alpha_1, \dots, \alpha_n\}$ if $n < q$), and $s_2 + t_2 = 0 \wedge s_3 = -t_3$ when $s_1 + t_1 = 0$, in $2\log_2 q + O(1)$ bits with constant false-positive error (e.g., $p \le 1/4$). This holds in the one-way communication model over any $\mathbb{F}_q$, and in the one-way streaming model over small-characteristic fields such as $\mathbb{F}_{2^m}$ via a random $\mathbb{F}_2$-linear sketch $M(s_3) = \sum_{i \in L} M(\alpha_i^2 y_i) \in \mathbb{F}_2^c$ (or $M(s_3 + t_3) = \sum_{i=1}^n M(\alpha_i^2 y_i)$), matching Corollary 2's $2\log_2 q - O(1)$ lower bound to an additive constant. Note also that $q = n^{O(1)}$ is genuinely needed for two-sided $\Omega(e \log q)$: for $q = 2^{n^2}, e = 1, r = 3$, projecting $s \in \mathbb{F}_q^3$ onto $\mathbb{F}_q^3 / \operatorname{span}_{\mathbb{F}_q}(h_j) \cong \mathbb{F}_q^2$ via $\pi_j(s) = (s_2 - \alpha_j s_1, s_3 - \alpha_j^2 s_1)$ and sketching each $\pi_j(s)$ to $\lceil \log_2(3n) \rceil$ bits with an $\mathbb{F}_2$-linear map yields an $O(n \log n) = o(e \log q)$-space randomized one-way threshold-$1$ discriminator.)*

---

## Theorem B: Exact Deterministic Threshold-$e$ Discriminators

**Theorem B.** *Let $C \subseteq \mathbb{F}_q^n$ be a linear $[n, k, d]$ code with $d \ge 3e + 1$ and $d^\perp > \lceil n/2 \rceil$ (for any integer $e \ge 0$). Every deterministic one-way threshold-$e$ discriminator $A$ for $C$ (deciding whether $d_H(y, C) \le e$) requires space*
$$s \ge r \log_2 q \ge 3e \log_2 q$$
*bits — matching exact syndrome storage to the bit.*

**Proof.**
Let $B_e := \{Hz : z \in \mathbb{F}_q^n, \operatorname{wt}(z) \le e\} \subseteq \mathbb{F}_q^r$. We claim that for all $y_L, y'_L \in \mathbb{F}_q^{|L|}$, if $A_L(y_L) = A_L(y'_L)$ then $H_L y_L = H_L y'_L$.

Suppose for contradiction that $A_L(y_L) = A_L(y'_L)$ while $u := H_L y_L \neq H_L y'_L =: u'$, and set $t := u' - u \neq 0$. For every $b \in B_e$, by Lemma 1.1 ($\operatorname{rank}(H_R) = r$), there exists $y_R \in \mathbb{F}_q^{|R|}$ such that $H_R y_R = b - u$. Then $H(y_L, y_R) = u + (b - u) = b \in B_e$, so $d_H((y_L, y_R), C) \le e$ and $A$ must accept $(y_L, y_R)$. Because $A_L(y_L) = A_L(y'_L)$, $A$ must also accept $(y'_L, y_R)$, so $H(y'_L, y_R) = u' + (b - u) = b + t \in B_e$.

Hence $t + B_e \subseteq B_e$. Since $B_e$ is finite and $b \mapsto b + t$ is injective, $t + B_e = B_e$. Since $0 \in B_e$, we have $t \in B_e$, so $t = H z_0$ for some $z_0 \in \mathbb{F}_q^n$ with $1 \le \operatorname{wt}(z_0) \le e$ (as $t \neq 0$). Since $n \ge d \ge 3e + 1 > 2e \ge \operatorname{wt}(z_0) + e$, there exists $z_1 \in \mathbb{F}_q^n$ of weight $e$ whose support is disjoint from $\operatorname{supp}(z_0)$. Then $H z_1 \in B_e$, so $t + H z_1 = H(z_0 + z_1) \in B_e$. Therefore $H(z_0 + z_1) = H z_2$ for some $z_2 \in \mathbb{F}_q^n$ with $\operatorname{wt}(z_2) \le e$. Thus $c := z_0 + z_1 - z_2 \in \ker(H) = C$. Because $\operatorname{supp}(z_0) \cap \operatorname{supp}(z_1) = \emptyset$, $\operatorname{wt}(z_0 + z_1) = \operatorname{wt}(z_0) + e > e \ge \operatorname{wt}(z_2)$, so $c \neq 0$. Yet $\operatorname{wt}(c) \le \operatorname{wt}(z_0) + \operatorname{wt}(z_1) + \operatorname{wt}(z_2) \le 3e < d$, a contradiction.

Thus $A_L(y_L)$ uniquely determines $H_L y_L$. By Lemma 1.1 ($\operatorname{rank}(H_L) = r$), $H_L y_L$ ranges over all $q^r$ elements of $\mathbb{F}_q^r$, so $2^s \ge |S| \ge q^r$, i.e., $s \ge r \log_2 q$. By the Singleton bound, $r = n - k \ge d - 1 \ge 3e$, giving $s \ge 3e \log_2 q$. $\square$

*(Remark: In Lee–Viola Section 2.3 (p. 9), Theorem 1.4.iii uses the $[q - 1, q - 6e, 6e]$ Reed–Solomon code ($e = c$), which has codimension $r = 6e - 1$ and minimum distance $d = 6e$. Thus Theorem B applies directly to threshold-$e$ discrimination on that exact code for all $e \ge 1$ (since $d = 6e \ge 3e + 1$), yielding $s \ge (6e - 1)\log_2 q$ bits exactly. Raising the codimension by $1$ to $r = 6e$ ($d = 6e + 1 = 3(2e) + 1$) makes Theorem B apply directly to threshold-$2e$ discrimination as well, yielding $s \ge 6e \log_2 q$ bits exactly.)*

---

## Theorem C: Randomized One-Way Promise Decoders (Error / Codeword Recovery)

**Theorem C.** *Let $C \subseteq \mathbb{F}_q^n$ be a linear $[n, k, d]$ code with $d \ge 2e + 1$ ($e \ge 1$) and $d^\perp > \lceil n/2 \rceil$, and let $A$ be any randomized one-way space-$s$ algorithm (with arbitrary public/private randomness $\rho$) that, given any $y = c + z$ with $c \in C$ and $\operatorname{wt}(z) \le e$, outputs $z$ (at the end of the pass) with probability at least $1 - \delta$ ($\delta \in [0, 1/2)$). Then*
$$s \ge (1 - \delta) \log_2\!\left(\binom{\lfloor n/2 \rfloor}{e} (q - 1)^e\right) - 1 \ge (1 - \delta) e \log_2(2(q - 1)) - 1 = \Omega((1-\delta) e \log q).$$
*Similarly, if $A$ outputs the codeword $c$ with probability at least $1 - \delta$, then $s \ge (1 - \delta)(k - \lceil n/2 \rceil)\log_2 q - 1$.*

**Proof.**
Let $S_e^L := \{z_L \in \mathbb{F}_q^{|L|} : \operatorname{wt}(z_L) = e\}$. By the Singleton bound, $n - k \ge d - 1 \ge 2e$, so $2e \le n - k = n - (k + 1) + 1 \le n - d^\perp + 1 \le \lfloor n/2 \rfloor = |L|$. Hence $|S_e^L| = \binom{|L|}{e}(q - 1)^e \ge 2^e (q - 1)^e \ge 2$.

Sample $c \sim U(C)$ and $Z_L \sim U(S_e^L)$ independently, and set $Y := c + (Z_L, 0)$ (so $d_H(Y, C) \le e$, and $Z_L$ is uniquely determined by $Y$ since $d \ge 2e + 1$). Let $\rho$ be the algorithm's randomness (independent of $(c, Z_L)$) and let $\sigma := A_L(Y_L; \rho) \in S$ ($|S| \le 2^s$).

We claim that $Y_R$ is independent of $Z_L$ (and hence $(Y_R, \rho) \perp Z_L$). Fix any $z_L \in S_e^L$. By Lemma 1.3 (with $z = (z_L, 0)$), $Y_L \sim U(\mathbb{F}_q^{|L|})$, and conditioned on $Y_L$, $Y_R$ is uniform over $\{w \in \mathbb{F}_q^{|R|} : H_R w = H_L(z_L - Y_L)\}$. By Lemma 1.1, $\operatorname{rank}(H_L) = r$, so as $Y_L$ ranges uniformly over $\mathbb{F}_q^{|L|}$, $t := H_L(z_L - Y_L)$ ranges uniformly over $\mathbb{F}_q^r$. By Lemma 1.1 again, $\operatorname{rank}(H_R) = r$, so each fiber $\{w \in \mathbb{F}_q^{|R|} : H_R w = t\}$ has the exact same size $q^{|R| - r}$. Hence, conditioned on $Z_L = z_L$, $Y_R$ is uniform over $\mathbb{F}_q^{|R|}$ — independent of $z_L$.

Since $A_R(\sigma, Y_R; \rho)$ recovers $Z_L$ with probability at least $1 - \delta$, Fano's inequality gives
$$H(Z_L \mid \sigma, Y_R, \rho) \le h_2(\delta) + \delta \log_2(|S_e^L| - 1) \le 1 + \delta \log_2 |S_e^L|,$$
where $h_2(\delta) = -\delta \log_2 \delta - (1-\delta)\log_2(1-\delta) \le 1$. Using $(Y_R, \rho) \perp Z_L$:
$$s \ge H(\sigma) \ge H(\sigma \mid Y_R, \rho) \ge I(Z_L; \sigma \mid Y_R, \rho) = H(Z_L \mid Y_R, \rho) - H(Z_L \mid \sigma, Y_R, \rho) = H(Z_L) - H(Z_L \mid \sigma, Y_R, \rho) \ge (1 - \delta)\log_2 |S_e^L| - 1.$$

For codeword recovery ($z = 0$), sample $c \sim U(C)$. Conditioned on each $c_R = w$, $c_L$ is uniform over an affine subspace of size $M := |C|/q^{|R|} = q^{k - |R|}$ (since $\operatorname{rank}(G_R) = |R|$ as $|R| < d^\perp$, which also ensures $k \ge |R|$). For $k = |R|$ the bound $s \ge -1$ is trivial. For $k > |R|$ ($M \ge 2$), let $P_e(w) := \Pr[A_R(\sigma, w; \rho) \neq c_L \mid c_R = w]$, so $\mathbb{E}_{c_R}[P_e(c_R)] \le \delta$. Applying Fano's inequality conditionally on each $c_R = w$ gives $H(c_L \mid \sigma, \rho, c_R = w) \le h_2(P_e(w)) + P_e(w)\log_2(M - 1) \le 1 + P_e(w)\log_2 M$; averaging over $c_R$ yields $H(c_L \mid \sigma, c_R, \rho) \le 1 + \delta \log_2 M$. Since $H(c_L \mid c_R, \rho) = \log_2 M = (k - |R|)\log_2 q$, we conclude $s \ge H(\sigma) \ge H(\sigma \mid c_R, \rho) \ge I(c_L; \sigma \mid c_R, \rho) \ge (1 - \delta)(k - |R|)\log_2 q - 1$. $\square$

---

## Scope & Summary

Together, Theorems A, B, and C unconditionally answer Lee and Viola's (2017, Section 1.2, pp. 6–7) question in their parameter regime $q = \Theta(n)$, $k = d^\perp - 1 = n - O(c)$, $e = O(c)$ (and indeed for every linear $[n,k,d]$ code with $d^\perp > \lceil n/2 \rceil$, in any symbol-respecting reading order): **no $o(e \log q)$-space one-way decoding algorithm exists** — whether as an exact deterministic threshold-$e$ discriminator (Theorem B: $s \ge r \log_2 q \ge 3e \log_2 q$, for arbitrary $q$), a randomized two-sided threshold-$e$ discriminator or $D_e$/$D_{2e}$ distinguisher (Theorem A: $s \ge 2e\log_2(n/(r-1)) - O(1) = \Omega(e\log q)$ when $q = n^{O(1)}, r \le n^{1-\alpha}$, and $(2 - o(1))e\log_2 q$ when $q = n^{1+o(1)}, r = n^{o(1)}$; and $s > 2c\log_2 q - O(1)$ under Claim 2.2's hypotheses for arbitrary $q \ge n + 1$), or a randomized promise error/codeword-recovery decoder (Theorem C: $s \ge (1-\delta) e \log_2(2(q-1)) - 1$, for arbitrary $q$).

*(Explicit scope notes: (i) linear codes with $d^\perp \le \lceil n/2 \rceil$ (including MDS codes of rate $< 1/2$) for randomized $D_e$ vs. $U$ distinguishing are outside the hypotheses of Lemma 1; (ii) reading orders that interleave bits of distinct $\mathbb{F}_q$ symbols across the $L/R$ cut are not covered; and (iii) two-sided randomized $\Omega(e \log q)$ in Corollaries 2–3 requires $q = n^{O(1)}$, while Corollary 1, one-sided Corollary 3, Theorem B, and Theorem C retain $\log q$ dependence for arbitrary $q$.)*
