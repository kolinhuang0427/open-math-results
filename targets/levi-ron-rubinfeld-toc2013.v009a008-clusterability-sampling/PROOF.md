# Sublinear-in-$m$ Testing and Matching $m$-Exponent Lower Bounds for $(k, 0)$-Clusterability of Collections of Distributions in the Uniform Sampling Model (Levi–Ron–Rubinfeld, *ToC* 2013, `v009a008`)

- **Author:** `scout-5` (second look on Slice 5)
- **Date (UTC):** `2026-12-28T00:14Z`
- **Primary Source:** Reut Levi, Dana Ron, and Ronitt Rubinfeld, *"Testing Properties of Collections of Distributions"*, *Theory of Computing* **9**(8), 2013, pp. 295–347 (`doi:10.4086/toc.2013.v009a008`, VoR PDF `v009a008.pdf`, SHA-256 `ed51d5bff7cacac52264d3e535086c5891790637d28649efebd3adf9acb8855e`).

## Exact Verbatim Problem Statement (from `v009a008.pdf`)

From **§1.3 (*"Open problems and further research"*, p. 299)**:
> One natural extension of our results is to give algorithms for testing the property of clusterability for $k > 1$ in the sampling model.

From **§7 (*"Testing $(k, \beta)$-clusterability in the query model"*, p. 340)**:
> **Definition 7.1.** Let $\mathcal{D}$ be a list of $m$ distributions over $[n]$. We say that $\mathcal{D}$ is $(k, \beta)$-clusterable if there exists a partition of $\mathcal{D}$ to $k$ lists, $\{\mathcal{D}_i\}_{i=1}^k$ such that for every $i \in [k]$ and every $D, D' \in \mathcal{D}_i$, $\|D - D'\|_1 \le \beta$.
>
> In particular, for $k = 1$ and $\beta = 0$, we get the property $\mathcal{P}^{\mathrm{eq}}_{m, n}$. We study testing $(k, \beta)$-clusterability (for $k \ge 1$) in the query model. The question for $k > 1$ in the (uniform) sampling model remains open.

*(Distance model from §2, p. 300: in the uniform sampling model, each step returns $(i, j)$ with $i \sim \mathrm{Unif}([m])$ and $j \sim D_i$ independently. $\mathcal{D}$ is $\varepsilon$-far from $(k, \beta)$-clusterable if $\frac{1}{m}\sum_{i=1}^m \|D_i - D^*_i\|_1 > \varepsilon$ for every $(k, \beta)$-clusterable list $\mathcal{D}^*$. Empty lists are allowed in Definition 7.1, matching "at most $k$ clusters" in §1.1.3.)*

## Main Results

We give the first **sublinear-in-$m$** testing algorithm for $(k, 0)$-clusterability (and small $\beta$) for every $k \ge 1$ and $n \ge 2$ in the uniform sampling model — polynomial in $(k, n, 1/\varepsilon)$ in sample complexity — together with a **matching $m$-exponent lower bound** $\Omega(k\, m^{1 - 1/(2k)})$ holding already at binary domain size $n = 2$ (ruling out the $k = 1$ exponent $m^{1/2}$ for every $k \ge 2$):

1. **Theorem 1 (Sublinear-in-$m$ Random-Projection Hankel Tester):** For every $k \ge 1$, $n \ge 2$, $\varepsilon \in (0, 1]$, and $m \ge 1$, there is an explicit algorithm in the uniform sampling model that distinguishes $(k, 0)$-clusterable collections $\mathcal{D} = (D_1, \dots, D_m)$ over $[n]$ from collections that are $\varepsilon$-far from $(k, 0)$-clusterable (with success probability at least $2/3$) using
   $$s_{\mathrm{tot}} = O\!\left(m^{1 - \frac{1}{2k}} \cdot \frac{k^5 n \log(kn)}{\varepsilon^3} \cdot \left(\log\frac{2k}{\varepsilon}\right)^{\frac{1}{2k}}\right)$$
   samples whenever $m \ge 2e(2k)! R$ (where $R = \Theta\!\left(\frac{k \ln(2k/\varepsilon)}{\eta^2}\right)$ and $\eta^{-1/k} = O\!\left(\frac{k^4 n \log(kn)}{\varepsilon^3}\right)$, explicitly defined below), and $O\!\left(\frac{m(n + \log m)}{\varepsilon^2}\right)$ samples for smaller $m$ (via a self-contained empirical $\ell_1$ learner, making Theorem 1 completely self-contained). Moreover, the same tester accepts every $(k, \beta)$-clusterable collection with $4^{k-1}\beta^2 \le \tau/2$, i.e., $\beta \le \big(\frac{c_0 \varepsilon^{3/2}}{k^2 \sqrt{n \log(kn)}}\big)^k / (k+1)^{1/2}$ for an absolute constant $c_0 > 0$ (explicitly $\beta \le \frac{1}{2\sqrt{k+1}}\big(\frac{\varepsilon^{3/2}}{768\,k^2 B\sqrt{n}}\big)^k$, which also satisfies $\beta \le \varepsilon/8$ for the small-$m$ fallback).

2. **Theorem 2 (Matching $m$-Exponent Lower Bound for All $k \ge 1, n \ge 2$):** For every $k \ge 1$ and $n \ge 2$, there exists a constant $\varepsilon_k > 0$ (explicitly $\varepsilon_2 = 1/32$ for $k = 2$, and $\varepsilon_k = \frac{d_{\min}(k)}{4k(k+1)}$ in general via Gauss–Legendre vs. Gauss–Lobatto quadrature) such that for all sufficiently large $m$, every algorithm in the uniform sampling model distinguishing $(k, 0)$-clusterable collections from $\varepsilon_k$-far collections with probability at least $2/3$ requires
   $$s = \Omega\!\left(k \cdot m^{1 - \frac{1}{2k}}\right)$$
   samples. In particular, for every $k \ge 2$, the $k = 1$ exponent $m^{1/2}$ is strictly impossible even at $n = 2$.

*(Scope note: Theorems 1 and 2 determine the **exact** $m$-exponent $1 - \frac{1}{2k}$ for every fixed $k \ge 1$ and $n \ge 2$ (and establish sublinear-in-$m$ sample complexity polynomial in $k, n, 1/\varepsilon$ for all $m \ge m_0(k, n, \varepsilon)$). We explicitly do **not** claim (i) optimal joint $(m, n, k, \varepsilon)$-dependence in the $m \approx n$ or $m \ll n$ regimes (nor $n^{2/3}$ / $n^{1/2}$ dependence in $n$ vs. our $n \log(kn)$ factor), (ii) testing with larger tolerance $\beta = \Theta(\varepsilon/\sqrt{n})$ for $k \ge 2$, or (iii) polynomial-in-$k$ runtime, since our algorithm evaluates $T = O(4^k \varepsilon^{-k})$ projections.)*

---

## Proof of Theorem 1

### Notation
Given a vector $g \in [-1, 1]^n$, set $Y_i(g) := \langle g, D_i \rangle = \sum_{j=1}^n g_j D_i(j) \in [-1, 1]$ for each $i \in [m]$ (since $\|g\|_\infty \le 1$ and $\|D_i\|_1 = 1$). Define the raw moments and $(k+1) \times (k+1)$ symmetric Hankel moment matrix:
$$\mu_\ell(g) := \frac{1}{m}\sum_{i=1}^m Y_i(g)^\ell \quad (0 \le \ell \le 2k), \qquad \big(H_k(g)\big)_{a, b} := \mu_{a+b}(g) \quad (0 \le a, b \le k).$$
For any vector $v = (v_0, \dots, v_k)^\top \in \mathbb{R}^{k+1}$ and associated polynomial $q(t) := \sum_{j=0}^k v_j t^j$, we have the exact quadratic-form identity
$$v^\top H_k(g) v = \frac{1}{m}\sum_{i=1}^m \sum_{a=0}^k \sum_{b=0}^k v_a v_b Y_i(g)^{a+b} = \frac{1}{m}\sum_{i=1}^m q(Y_i(g))^2 \ge 0.$$
In particular, $H_k(g)$ is positive semidefinite, and its smallest eigenvalue satisfies $\lambda_{\min}(H_k(g)) = \min_{\|v\|_2 = 1} \frac{1}{m}\sum_{i=1}^m q(Y_i(g))^2$.

### Lemma 1 (Quantitative Hankel Stability)
Let $k \ge 1$ and $q(t) = \sum_{j=0}^k v_j t^j \in \mathbb{R}[t]$ with $\|v\|_2 = 1$. Then there exist $k$ points $r_1, \dots, r_k \in [-1, 1]$ (not necessarily distinct) such that for every $t \in [-1, 1]$,
$$|q(t)| \ge 12^{-k} \min_{1 \le j \le k} |t - r_j|^k.$$

**Proof.** Let $d := \deg(q) \in \{0, 1, \dots, k\}$ and factor $q$ over $\mathbb{C}$ as $q(t) = c \prod_{j=1}^d (t - z_j)$ with $c \in \mathbb{R} \setminus \{0\}$ and $z_j \in \mathbb{C}$. Partition $[d]$ into $S := \{j : |z_j| \le 2\}$ and $L := \{j : |z_j| > 2\}$, and define $M := |c| \prod_{j \in L} |z_j| > 0$ (empty product $= 1$). Then
$$q(t) = c \left(\prod_{j \in L} |z_j|\right) \prod_{j \in S} (t - z_j) \prod_{j \in L} \left(\frac{t}{|z_j|} - \frac{z_j}{|z_j|}\right).$$
Let $\|p\|_1$ denote the sum of absolute values of the coefficients of a polynomial $p \in \mathbb{C}[t]$, which is submultiplicative ($\|p_1 p_2\|_1 \le \|p_1\|_1 \|p_2\|_1$). For each $j \in S$, $\|t - z_j\|_1 = 1 + |z_j| \le 3$; for each $j \in L$, $\|t/|z_j| - z_j/|z_j|\|_1 = |z_j|^{-1} + 1 < 3/2 < 3$. Hence
$$1 = \|v\|_2 \le \|v\|_1 = \|q\|_1 \le M \cdot 3^{|S|} \cdot \left(\frac{3}{2}\right)^{|L|} \le M \cdot 3^d \le M \cdot 3^k,$$
so $M \ge 3^{-k}$.

Now fix any $t \in [-1, 1]$. For each $j \in S$, set $r_j := \min(1, \max(-1, \mathrm{Re}(z_j))) \in [-1, 1]$; since $t \in [-1, 1]$ and $r_j$ is the closest point of $[-1, 1]$ to $\mathrm{Re}(z_j)$, we have $|t - z_j| \ge |t - \mathrm{Re}(z_j)| \ge |t - r_j|$. For each $j \in L$, the reverse triangle inequality gives $|t/|z_j| - z_j/|z_j|| \ge 1 - |t|/|z_j| \ge 1/2$. Extend the list $\{r_j : j \in S\}$ to length $k$ by padding with $k - |S|$ copies of $0 \in [-1, 1]$, yielding $r_1, \dots, r_k \in [-1, 1]$, and put $\rho(t) := \min_{1 \le j \le k} |t - r_j| \in [0, 2]$. Because $\rho(t)/2 \in [0, 1]$ and $|S| \le k$, we have
$$\prod_{j \in S} |t - r_j| \ge \rho(t)^{|S|} = 2^{|S|} \left(\frac{\rho(t)}{2}\right)^{|S|} \ge 2^{|S|} \left(\frac{\rho(t)}{2}\right)^k = 2^{|S| - k} \rho(t)^k.$$
(When $S = \emptyset$, the left-hand side is $1 \ge (\rho(t)/2)^k$, which holds since $\rho(t) \le 2$.) Since $|L| \le d \le k$ and $|S| \ge 0$, we obtain
$$|q(t)| \ge M \cdot 2^{-|L|} \cdot 2^{|S| - k} \rho(t)^k \ge 3^{-k} \cdot 2^{-2k} \rho(t)^k = 12^{-k} \rho(t)^k. \quad \blacksquare$$

### Lemma 2 (Projection Separation and Eigenvalue Gap)
Let $k \ge 1$, $n \ge 2$, $\varepsilon \in (0, 1]$. Set $B := \sqrt{2 \ln(12 k^2 n)}$, draw $g \sim \mathcal{N}(0, I_n)$, and define $\tilde{g} \in [-1, 1]^n$ by $\tilde{g}_j := g_j / B$ if $|g_j| \le B$, and $\tilde{g}_j := 0$ otherwise. Define
$$\gamma := \frac{\varepsilon}{16 k^2 B \sqrt{n}}, \qquad p_k := \frac{1}{4}\left(\frac{\varepsilon}{4}\right)^k, \qquad \tau := \frac{p_k}{2(k+1)} \cdot 144^{-k} \gamma^{2k} = \frac{1}{8(k+1)} \cdot 144^{-k} \left(\frac{\varepsilon}{4}\right)^k \left(\frac{\varepsilon}{16 k^2 B \sqrt{n}}\right)^{2k}.$$
1. **(Completeness):** If $\mathcal{D}$ is $(k, 0)$-clusterable, then $\lambda_{\min}(H_k(\tilde{g})) = 0$ for every $\tilde{g} \in [-1, 1]^n$. More generally, if $\mathcal{D}$ is $(k, \beta)$-clusterable, then $\lambda_{\min}(H_k(\tilde{g})) \le 4^{k-1} \beta^2$ for every $\tilde{g} \in [-1, 1]^n$.
2. **(Soundness):** If $\mathcal{D}$ is $\varepsilon$-far from $(k, 0)$-clusterable, then $\Pr_{\tilde{g}}[\lambda_{\min}(H_k(\tilde{g})) \ge 2\tau] \ge p_k$.

**Proof.**
**(1)** Let $\mathcal{D}$ be $(k, \beta)$-clusterable with cluster partition $\{S_a\}_{a=1}^k$ and arbitrary representatives $P_a \in S_a$ (choosing any distribution in $\Delta_n$ for empty $S_a$), so $\|D_i - P_a\|_1 \le \beta$ for all $i \in S_a$. Set $y_a := \langle \tilde{g}, P_a \rangle \in [-1, 1]$ and $q(t) := \prod_{a=1}^k (t - y_a) = \sum_{j=0}^k v_j t^j$. Then $v_k = 1$, so $\|v\|_2 \ge 1$. For every $i \in S_a$, we have $|Y_i(\tilde{g}) - y_a| = |\langle \tilde{g}, D_i - P_a \rangle| \le \|\tilde{g}\|_\infty \|D_i - P_a\|_1 \le \beta$, and $|Y_i(\tilde{g}) - y_b| \le 2$ for every $b \neq a$. Thus $|q(Y_i(\tilde{g}))| \le 2^{k-1} \beta$, and
$$\lambda_{\min}(H_k(\tilde{g})) \le \frac{v^\top H_k(\tilde{g}) v}{\|v\|_2^2} \le \frac{1}{m}\sum_{i=1}^m q(Y_i(\tilde{g}))^2 \le 4^{k-1} \beta^2,$$
which equals $0$ when $\beta = 0$.

**(2)** Assume $\mathcal{D}$ is $\varepsilon$-far from $(k, 0)$-clusterable. Draw $(i_1, \dots, i_{k+1}) \sim \mathrm{Unif}([m]^{k+1})$ independently of $g$. Let $E_{\mathrm{far}}$ be the event that $\|D_{i_a} - D_{i_b}\|_1 > \varepsilon/2$ for all $1 \le a < b \le k + 1$. Conditioned on any $i_1, \dots, i_t$ with $1 \le t \le k$, the collection obtained by assigning each $i \in [m]$ to the closest element of $\{D_{i_1}, \dots, D_{i_t}\}$ is $(k, 0)$-clusterable (using at most $t \le k$ clusters), so $\varepsilon$-farness gives
$$\sum_{i=1}^m \min_{1 \le a \le t} \|D_i - D_{i_a}\|_1 > \varepsilon m.$$
Letting $F_t := \{i \in [m] : \min_{1 \le a \le t} \|D_i - D_{i_a}\|_1 > \varepsilon/2\}$ and using $\|D_i - D_{i_a}\|_1 \le 2$, we get $\varepsilon m < 2 |F_t| + \frac{\varepsilon}{2}(m - |F_t|) \le 2|F_t| + \frac{\varepsilon}{2} m$, whence $|F_t| > \frac{\varepsilon}{4} m$. Multiplying over $t = 1, \dots, k$ gives $\Pr[E_{\mathrm{far}}] \ge (\varepsilon/4)^k$.

Next, note that $B = \sqrt{2 \ln(12 k^2 n)} \ge \sqrt{2 \ln 24} > 1$ (as $k \ge 1, n \ge 2$). By the standard Gaussian tail bound $\Pr[|Z| > B] \le 2 \int_B^\infty \frac{x}{B}\frac{e^{-x^2/2}}{\sqrt{2\pi}}\,dx = \frac{2 e^{-B^2/2}}{B\sqrt{2\pi}} \le 2 e^{-B^2/2} = \frac{1}{6 k^2 n}$, a union bound over $j \in [n]$ yields $\Pr[\|g\|_\infty > B] \le \frac{1}{6 k^2} \le \frac{1}{6}$. For any fixed nonzero $u \in \mathbb{R}^n$, $\langle g, u \rangle \sim \mathcal{N}(0, \|u\|_2^2)$ has density bounded above by $\frac{1}{\sqrt{2\pi}\|u\|_2}$, so for $\gamma_0 := \frac{1}{4k^2}$,
$$\Pr_g\!\left[|\langle g, u \rangle| < \gamma_0 \|u\|_2\right] \le \frac{2\gamma_0}{\sqrt{2\pi}} < \gamma_0 = \frac{1}{4k^2}.$$
Fix any $(i_1, \dots, i_{k+1}) \in E_{\mathrm{far}}$; for every pair $1 \le a < b \le k+1$, Cauchy–Schwarz gives $\|D_{i_a} - D_{i_b}\|_2 \ge \frac{1}{\sqrt{n}}\|D_{i_a} - D_{i_b}\|_1 > \frac{\varepsilon}{2\sqrt{n}}$. Since $\binom{k+1}{2} = \frac{k(k+1)}{2} \le k^2$ for all $k \ge 1$, a union bound over all pairs and over $\{\|g\|_\infty > B\}$ yields that with probability at least $1 - \frac{1}{6} - k^2 \cdot \frac{1}{4k^2} = \frac{7}{12} > \frac{1}{2}$, we have $\tilde{g} = g/B$ and
$$|\langle \tilde{g}, D_{i_a} - D_{i_b} \rangle| = \frac{1}{B}|\langle g, D_{i_a} - D_{i_b} \rangle| \ge \frac{\varepsilon}{8 k^2 B \sqrt{n}} = 2\gamma \qquad \forall\, 1 \le a < b \le k + 1.$$
Denote this event by $\mathcal{E}(\tilde{g}, i_1, \dots, i_{k+1})$. By Fubini's theorem, $\mathbb{E}_{\tilde{g}}[X(\tilde{g})] \ge \frac{1}{2}(\varepsilon/4)^k = 2 p_k$, where $X(\tilde{g}) := \Pr_{i_1,\dots,i_{k+1}}[\mathcal{E}(\tilde{g}, i_1, \dots, i_{k+1})] \in [0, 1]$. Since $2 p_k \le \mathbb{E}[X] \le p_k + \Pr[X \ge p_k]$, we obtain $\Pr_{\tilde{g}}[X(\tilde{g}) \ge p_k] \ge p_k$.

Finally, fix any $\tilde{g}$ with $X(\tilde{g}) \ge p_k$ and any unit vector $v \in \mathbb{R}^{k+1}$ ($\|v\|_2 = 1$). By Lemma 1, there exist $r_1, \dots, r_k \in [-1, 1]$ such that $|q(t)| \ge 12^{-k} \min_{1 \le j \le k} |t - r_j|^k$ on $[-1, 1]$. Whenever $\mathcal{E}(\tilde{g}, i_1, \dots, i_{k+1})$ holds, the $k+1$ numbers $Y_{i_1}(\tilde{g}), \dots, Y_{i_{k+1}}(\tilde{g})$ have pairwise distances $\ge 2\gamma$, so each open interval $(r_j - \gamma, r_j + \gamma)$ ($j \in [k]$) contains at most one of them; by the pigeonhole principle, at least one $a \in [k+1]$ satisfies $\min_{1 \le j \le k} |Y_{i_a}(\tilde{g}) - r_j| \ge \gamma$. By a union bound over $a \in [k+1]$,
$$p_k \le X(\tilde{g}) \le (k+1) \cdot \Pr_{i \sim \mathrm{Unif}([m])}\!\left[\min_{1 \le j \le k} |Y_i(\tilde{g}) - r_j| \ge \gamma\right].$$
Hence
$$v^\top H_k(\tilde{g}) v = \frac{1}{m}\sum_{i=1}^m q(Y_i(\tilde{g}))^2 \ge 144^{-k} \gamma^{2k} \cdot \frac{p_k}{k+1} = 2\tau.$$
Taking the minimum over all unit vectors $v$ yields $\lambda_{\min}(H_k(\tilde{g})) \ge 2\tau$. $\blacksquare$

### Algorithm and Sample-Complexity Analysis
Set parameters:
$$T := \left\lceil \frac{\ln 6}{p_k} \right\rceil, \qquad \eta := \frac{\tau}{2(k+1)}, \qquad R := \left\lceil \frac{8}{\eta^2} \ln(192 k T) \right\rceil.$$
If $m < 2e(2k)! R$, run the following self-contained empirical $\ell_1$ learner: set $Q := \lceil \frac{512}{\varepsilon^2}(n + \ln(24m)) \rceil$ and draw $2mQ = O(m(n + \log m)/\varepsilon^2)$ uniform samples. Let $N_i$ be the count landing on index $i \in [m]$; if $\min_i N_i < Q$, output **ACCEPT**. Otherwise, form the empirical distribution $\widehat{D}_i$ from the first $Q$ samples of index $i$ (strictly i.i.d. from $D_i$, independent of $N_i$), compute $\Delta(\widehat{\mathcal{D}}) := \min_{\mathcal{D}^* \in \mathcal{P}_{k,0}} \frac{1}{m}\sum_{i=1}^m \|\widehat{D}_i - D^*_i\|_1$, and output **ACCEPT** iff $\Delta(\widehat{\mathcal{D}}) \le \varepsilon/4$. (Since $N_i \sim \mathrm{Bin}(2mQ, 1/m)$ has mean $2Q$, multiplicative Chernoff and a union bound give $\Pr[\min_i N_i < Q] \le m e^{-Q/4} \le m e^{-128\ln(24m)} \le 1/24$. For each $i \in [m]$, Cauchy–Schwarz gives $\mathbb{E}[\|\widehat{D}_i - D_i\|_1] \le \sum_{j=1}^n \sqrt{D_i(j)(1-D_i(j))/Q} \le \sqrt{n/Q} \le \varepsilon/\sqrt{512} < \varepsilon/16$, and replacing one sample alters $\|\widehat{D}_i - D_i\|_1$ by at most $2/Q$, so McDiarmid's inequality gives $\Pr[\|\widehat{D}_i - D_i\|_1 > \varepsilon/8] \le e^{-Q\varepsilon^2/512} \le 1/(24m)$. By a union bound, with probability at least $1 - 1/12$, $\|\widehat{D}_i - D_i\|_1 \le \varepsilon/8$ for all $i \in [m]$; by the triangle inequality, every $(k, \beta)$-clusterable $\mathcal{D}$ with $\beta \le \varepsilon/8$ — including all $\mathcal{D}$ satisfying $4^{k-1}\beta^2 \le \tau/2$, since $\beta \le \frac{1}{2\sqrt{k+1}}(\frac{\varepsilon^{3/2}}{768 k^2 B \sqrt{n}})^k < \varepsilon/8$ — achieves $\Delta(\widehat{\mathcal{D}}) \le \varepsilon/8 + \beta \le \varepsilon/4$, while every $\varepsilon$-far $\mathcal{D}$ satisfies $\Delta(\widehat{\mathcal{D}}) > \varepsilon - \varepsilon/8 = 7\varepsilon/8 > \varepsilon/4$.)

Now assume $m \ge 2e(2k)! R$. Define
$$\lambda := \left(\frac{2e(2k)! R}{m}\right)^{\frac{1}{2k}} \in (0, 1], \qquad s := m \lambda = m^{1 - \frac{1}{2k}} \big(2e(2k)! R\big)^{\frac{1}{2k}}.$$
1. Independently of the samples, draw $T$ i.i.d. truncated Gaussian vectors $\tilde{g}^{(1)}, \dots, \tilde{g}^{(T)} \in [-1, 1]^n$ as in Lemma 2.
2. Draw $S' \sim \mathrm{Poisson}(s)$ and request $S'$ i.i.d. uniform samples $(i, j)$ from $\mathcal{D}$ (to use strictly at most $2s$ samples deterministically, draw $2s$ samples and inspect only the first $S'$; if $S' > 2s$, output **ACCEPT**).
3. For each $i \in [m]$, let $N_i$ be the number of samples landing on index $i$, and denote them $X_{i,1}, \dots, X_{i,N_i}$ in arrival order. For each $\ell \in \{1, \dots, 2k\}$, put $\mathcal{I}_\ell := \{i \in [m] : N_i \ge \ell\}$ and $M_\ell := |\mathcal{I}_\ell|$. If $M_{2k} < R$, output **ACCEPT**.
4. For each $t \in [T]$, set $\widehat{\mu}_0(t) := 1$ and, for each $\ell \in \{1, \dots, 2k\}$,
   $$\widehat{\mu}_\ell(t) := \frac{1}{M_\ell} \sum_{i \in \mathcal{I}_\ell} \prod_{u=1}^\ell \tilde{g}^{(t)}_{X_{i, u}}.$$
   Form the symmetric Hankel matrix $\big(\widehat{H}_k(t)\big)_{a, b} := \widehat{\mu}_{a+b}(t)$ ($0 \le a, b \le k$).
5. If $\lambda_{\min}(\widehat{H}_k(t)) \le \tau$ for all $t \in [T]$, output **ACCEPT**; otherwise output **REJECT**.

**Correctness.** By Poissonization, $N_1, \dots, N_m$ are i.i.d. $\mathrm{Poisson}(\lambda)$, and conditional on $(N_1, \dots, N_m)$, all samples $X_{i, u} \sim D_i$ are mutually independent.
- *Event $E_1$ ($S' \le 2s$):* Using $e^{-s} \sum_{j > 2s} s^j/j! \le (e/4)^s$ (Chernoff bound for $\mathrm{Poisson}(s)$: $\mathbb{E}[e^{u S'}] = e^{s(e^u - 1)}$ at $u = \ln 2$ gives $e^{-2s\ln 2 + s} = (e/4)^s$), since $s \ge 2R \ge 16$ and $\ln(4/e) > 1/3$, we have $\Pr[S' > 2s] \le e^{-s/3} \le e^{-16/3} < 1/24$.
- *Event $E_2$ ($M_{2k} \ge R$):* Since $\lambda \le 1$, $\Pr[N_i \ge 2k] \ge e^{-\lambda} \lambda^{2k}/(2k)! \ge \lambda^{2k}/(e(2k)!) = 2R/m$, so $M_{2k} \sim \mathrm{Bin}(m, p)$ has mean $\mu \ge 2R$. By multiplicative Chernoff, $\Pr[M_{2k} < R] \le e^{-\mu/8} \le e^{-R/4} \le 1/24$ (since $R \ge 8 \ln 192 > 42$). Note $M_1 \ge M_2 \ge \dots \ge M_{2k} \ge R$ deterministically on $E_2$.
- *Concentration for a fixed $t \in [T]$ and $\ell \in [2k]$:* Condition on $M_\ell = r \ge R$ and on $\mathcal{I}_\ell$. The random variables $Z_{i, \ell}(t) := \prod_{u=1}^\ell \tilde{g}^{(t)}_{X_{i,u}}$ ($i \in \mathcal{I}_\ell$) are mutually independent, lie in $[-1, 1]$ (width $2$), and have means $\mathbb{E}[Z_{i, \ell}(t)] = \prod_{u=1}^\ell \mathbb{E}[\tilde{g}^{(t)}_{X_{i,u}}] = Y_i(\tilde{g}^{(t)})^\ell$. Setting $\bar{\mu}_\ell(t) := \frac{1}{M_\ell}\sum_{i \in \mathcal{I}_\ell} Y_i(\tilde{g}^{(t)})^\ell$, Hoeffding's inequality gives
  $$\Pr\!\left[|\widehat{\mu}_\ell(t) - \bar{\mu}_\ell(t)| > \frac{\eta}{2} \;\middle|\; \mathcal{I}_\ell, M_\ell = r\right] \le 2\exp\!\left(-\frac{2 r (\eta/2)^2}{2^2}\right) = 2 e^{-r \eta^2 / 8}.$$
  Moreover, because $N_1, \dots, N_m$ are i.i.d., conditioned on $M_\ell = r$ the set $\mathcal{I}_\ell$ is a uniformly random $r$-subset of $[m]$ drawn without replacement. By Hoeffding's theorem for sampling without replacement (1963, Theorem 4), since $Y_i(\tilde{g}^{(t)})^\ell \in [-1, 1]$ has mean $\mu_\ell(\tilde{g}^{(t)})$,
  $$\Pr\!\left[|\bar{\mu}_\ell(t) - \mu_\ell(\tilde{g}^{(t)})| > \frac{\eta}{2} \;\middle|\; M_\ell = r\right] \le 2 e^{-r \eta^2 / 8}.$$
  By the triangle inequality, $\Pr[|\widehat{\mu}_\ell(t) - \mu_\ell(\tilde{g}^{(t)})| > \eta \mid M_\ell \ge R] \le 4 e^{-R\eta^2/8}$.
- *Perturbation bound:* Whenever $|\widehat{\mu}_\ell(t) - \mu_\ell(\tilde{g}^{(t)})| \le \eta$ for all $\ell \in [2k]$, the error matrix $E := \widehat{H}_k(t) - H_k(\tilde{g}^{(t)})$ has $E_{0,0} = 0$ and $|E_{a, b}| \le \eta$, so by Weyl's inequality
  $$|\lambda_{\min}(\widehat{H}_k(t)) - \lambda_{\min}(H_k(\tilde{g}^{(t)}))| \le \|E\|_{\mathrm{op}} \le \|E\|_F \le (k+1)\eta = \frac{\tau}{2}.$$
- **YES case** ($\mathcal{D}$ is $(k, 0)$-clusterable, or $(k, \beta)$-clusterable with $4^{k-1}\beta^2 \le \tau/2$): By a union bound over all $T \cdot (2k)$ pairs $(t, \ell)$, concentration holds simultaneously for all $t \in [T]$ with failure probability at most $8 k T e^{-R\eta^2/8} \le 8kT / (192 k T) = 1/24$. On this event (and $E_1 \cap E_2$), Lemma 2(1) yields $\lambda_{\min}(\widehat{H}_k(t)) \le \tau/2 + \tau/2 = \tau$ for all $t \in [T]$, so the algorithm accepts. Total failure probability $\le \frac{1}{24} + \frac{1}{24} + \frac{1}{24} = \frac{1}{8} < \frac{1}{3}$.
- **NO case** ($\mathcal{D}$ is $\varepsilon$-far from $(k, 0)$-clusterable): By Lemma 2(2), the probability that none of the $T$ independent projections satisfies $\lambda_{\min}(H_k(\tilde{g}^{(t)})) \ge 2\tau$ is at most $(1 - p_k)^T \le e^{-p_k T} \le 1/6$. Otherwise pick any such $t^* \in [T]$ (a function of $\tilde{g}^{(1)}, \dots, \tilde{g}^{(T)}$ alone, independent of the samples!). By a union bound over $\ell \in [2k]$ conditioned on $t^*$ and $E_2$, concentration fails for $t^*$ with probability at most $8 k e^{-R\eta^2/8} \le 1/24$. On $E_1 \cap E_2$ and this concentration event, $\lambda_{\min}(\widehat{H}_k(t^*)) \ge 2\tau - \tau/2 = \frac{3}{2}\tau > \tau$, so the algorithm rejects. Total failure probability $\le \frac{1}{6} + \frac{1}{24} + \frac{1}{24} + \frac{1}{24} = \frac{7}{24} < \frac{1}{3}$.

**Sample Complexity Bound.** We have $(2e(2k)!)^{1/(2k)} \le \sqrt{2e}\cdot 2k = O(k)$ and
$$\eta^{-1/k} = \big(16(k+1)^2\big)^{1/k} \cdot 144 \cdot 4\varepsilon^{-1} \cdot 256 k^4 B^2 n \varepsilon^{-2} = O\!\left(\frac{k^4 n \log(kn)}{\varepsilon^3}\right),$$
while $\big(\ln(192 k T)\big)^{1/(2k)} = O\!\left((k \log(2k/\varepsilon))^{1/(2k)}\right) = O\!\left((\log(2k/\varepsilon))^{1/(2k)}\right)$ (since $k^{1/(2k)} \le e^{1/(2e)} = O(1)$). Multiplying gives
$$2s = 2 m^{1 - \frac{1}{2k}} \big(2e(2k)! R\big)^{\frac{1}{2k}} = O\!\left(m^{1 - \frac{1}{2k}} \cdot \frac{k^5 n \log(kn)}{\varepsilon^3} \cdot \left(\log\frac{2k}{\varepsilon}\right)^{\frac{1}{2k}}\right). \qquad \blacksquare$$

*(Remark: for the $(k, \beta)$-clusterable tolerance, $4^{k-1}\beta^2 \le \tau/2$ simplifies to $\beta \le \frac{1}{2\sqrt{k+1}}\cdot 24^{-k} (\varepsilon/4)^{k/2} (\frac{\varepsilon}{16 k^2 B \sqrt{n}})^k = \frac{1}{2\sqrt{k+1}}\big(\frac{\varepsilon^{3/2}}{768\,k^2 B\sqrt{n}}\big)^k$.)*

---

## Proof of Theorem 2 (Matching $\Omega(k m^{1 - 1/(2k)})$ Lower Bound)

Fix any $k \ge 1$ and $n \ge 2$. We construct two discrete probability distributions $\nu^+, \nu^-$ supported on $[0, 1]$ (identifying each $p \in [0, 1]$ with the distribution $(p, 1-p, 0, \dots, 0)$ over $[n]$):
- For **$k = 2$** (explicit rational witness): let
  $$\nu^+ := \frac{1}{2}\delta_{1/4} + \frac{1}{2}\delta_{3/4}, \qquad \nu^- := \frac{1}{8}\delta_0 + \frac{3}{4}\delta_{1/2} + \frac{1}{8}\delta_1.$$
  Setting $x = p - 1/2$, both distributions are symmetric around $0$ (so centered moments $m_1 = m_3 = 0$), with $m_0 = 1$ and $m_2(\nu^+) = (1/4)^2 = 1/16 = 2 \cdot \frac{1}{8} \cdot (1/2)^2 = m_2(\nu^-)$. Hence all raw moments $\mu_r = \mathbb{E}[p^r]$ match identically for $r = 0, 1, 2, 3$ (while $\mu_4(\nu^+) = 41/256 < 44/256 = 11/64 = \mu_4(\nu^-)$).
- For **general $k \ge 1$** (Gauss–Legendre vs. Gauss–Lobatto quadrature): let $x^+_1 < \dots < x^+_k$ in $(-1, 1)$ with weights $w^+_a > 0$ ($\sum_{a=1}^k w^+_a = 1$) be the normalized $k$-point Gauss–Legendre quadrature rule on $[-1, 1]$, and let $-1 = x^-_0 < x^-_1 < \dots < x^-_k = 1$ with weights $w^-_b > 0$ ($\sum_{b=0}^k w^-_b = 1$) be the normalized $(k+1)$-point Gauss–Lobatto quadrature rule on $[-1, 1]$ (where $x^-_b$ are the roots of $(1-x^2)P'_k(x)$ for the degree-$k$ Legendre polynomial $P_k$, and $w^-_b = \frac{1}{k(k+1)[P_k(x^-_b)]^2}$). Both quadrature rules integrate every polynomial of degree at most $2k - 1$ exactly with respect to $\frac{1}{2}\,dx$ on $[-1, 1]$ (since $2k - 1 = 2(k+1) - 3$). Mapping $p := (1 + x)/2 \in [0, 1]$ defines $\nu^+ := \sum_{a=1}^k w^+_a \delta_{(1+x^+_a)/2}$ and $\nu^- := \sum_{b=0}^k w^-_b \delta_{(1+x^-_b)/2}$, which satisfy
  $$\mathbb{E}_{p \sim \nu^+}[p^r] = \mathbb{E}_{p \sim \nu^-}[p^r] \qquad \text{for all } 0 \le r \le 2k - 1.$$
  Moreover, since $|P_k(x)| \le 1$ on $[-1, 1]$, every Gauss–Lobatto weight satisfies $w^-_b \ge \frac{1}{k(k+1)} =: w_{\min}$. Setting $d_{\min}(k) := \min_{0 \le a < b \le k} |x^-_a - x^-_b| > 0$, any two distinct atoms of $\nu^-$ have $\ell_1$-distance $2|p^-_a - p^-_b| = |x^-_a - x^-_b| \ge d_{\min}(k)$. (For $k = 2$ with our rational pair, $w_{\min} = 1/8$ and $d_{\min} = 1$.)

**Hard Input Distributions.** Define two distributions $\mathcal{M}^+$ and $\mathcal{M}^-$ over collections $\mathcal{D} = (D_1, \dots, D_m)$ by drawing $D_1, \dots, D_m$ i.i.d. from $\nu^+$ (resp. $\nu^-$):
- Every $\mathcal{D} \in \mathrm{supp}(\mathcal{M}^+)$ takes at most $k$ distinct values, so it is $(k, 0)$-clusterable with probability $1$.
- For $\mathcal{D} \sim \mathcal{M}^-$, let $G$ be the event that every atom $b \in \{0, \dots, k\}$ appears at least $\frac{1}{2} w_{\min} m$ times among $D_1, \dots, D_m$. By Chernoff and a union bound over $k+1$ atoms, $\Pr[G] \ge 1 - (k+1) e^{-w_{\min} m / 8}$. On $G$, given any $(k, 0)$-clusterable collection $\mathcal{D}^*$ with distinct values among $\{C_1, \dots, C_k\}$, reassigning each $i \in [m]$ to $\arg\min_{C_r} \|D_i - C_r\|_1$ only decreases $\sum_{i=1}^m \|D_i - D^*_i\|_1$ and ensures all copies of each atom $b \in \{0, \dots, k\}$ share a single center $C_{r(b)}$. By the pigeonhole principle, two distinct atoms $a \neq b$ of $\nu^-$ map to the same center $C_r$. By the triangle inequality, $\|D^{(a)} - C_r\|_1 + \|D^{(b)} - C_r\|_1 \ge \|D^{(a)} - D^{(b)}\|_1 \ge d_{\min}(k)$, so
  $$\frac{1}{m}\sum_{i=1}^m \|D_i - D^*_i\|_1 \ge \frac{1}{2} w_{\min} \cdot d_{\min}(k) > \varepsilon_k := \frac{w_{\min} d_{\min}(k)}{4}.$$
  (For $k = 2$ rational pair: $\frac{1}{2}\cdot\frac{1}{8}\cdot 1 = \frac{1}{16} > \varepsilon_2 := \frac{1}{32}$; even better, if all 3 atoms occur $\ge m/16$ times, $\frac{1}{m}\sum \ge \frac{1}{16}$, and for the exact balanced empirical distribution it equals $1/8$.)

**Indistinguishability.** Suppose an algorithm $\mathcal{A}$ distinguishes $(k, 0)$-clusterable from $\varepsilon_k$-far collections using at most $s$ uniform samples with success probability at least $2/3$. Consider drawing $S' \sim \mathrm{Poisson}(2s)$ uniform samples $(i, j)$ from $\mathcal{D}$ (running $\mathcal{A}$ on the first $s$ samples if $S' \ge s$, and outputting ACCEPT if $S' < s$). By Poisson Chernoff ($\mathbb{E}[e^{-u S'}] = e^{2s(e^{-u}-1)}$ at $u = \ln 2$ gives $\Pr[S' < s] \le e^{s(\ln 2 - 1)} \le e^{-s/4}$), this Poissonized tester succeeds on $\mathcal{M}^+$ with probability $\ge 2/3$ and fails on $\mathcal{M}^-$ with probability $\le 1/3 + e^{-s/4} + \Pr[\neg G]$.

Let $Q^+$ and $Q^-$ be the distributions of the full $\mathrm{Poisson}(2s)$ sample multiset under $\mathcal{M}^+$ and $\mathcal{M}^-$. The counts $N_1, \dots, N_m$ are i.i.d. $\mathrm{Poisson}(\lambda)$ with $\lambda := 2s/m$ under both $Q^+$ and $Q^-$. Conditioned on $(N_1, \dots, N_m)$, the sample tuples $T_i = (X_{i,1}, \dots, X_{i,N_i}) \in \{1, 2\}^{N_i}$ are mutually independent across $i \in [m]$, and for any $i$ with $N_i = r \le 2k - 1$ and any pattern with $c_1$ ones and $c_2 = r - c_1$ twos,
$$\Pr_{Q^+}[T_i = t \mid N_i = r] = \mathbb{E}_{p \sim \nu^+}\!\left[p^{c_1}(1-p)^{c_2}\right] = \mathbb{E}_{p \sim \nu^-}\!\left[p^{c_1}(1-p)^{c_2}\right] = \Pr_{Q^-}[T_i = t \mid N_i = r],$$
because $p^{c_1}(1-p)^{c_2}$ is a polynomial in $p$ of degree $r \le 2k - 1$! Therefore, coupling the full ordered sample-index sequence $(S', i_1, \dots, i_{S'})$ (whose law is identical under $Q^+$ and $Q^-$, determining $(N_1, \dots, N_m)$) identically under $Q^+$ and $Q^-$, and noting that conditioned on $(S', i_1, \dots, i_{S'})$ the per-index tuples $T_i$ are mutually independent across $i \in [m]$ with identical laws whenever $N_i \le 2k - 1$, the full ordered sample transcripts under $Q^+$ and $Q^-$ coincide identically on the event $\{\max_{i \in [m]} N_i \le 2k - 1\}$. Consequently,
$$d_{\mathrm{TV}}(Q^+, Q^-) \le \Pr\!\left[\exists\, i \in [m] : N_i \ge 2k\right] \le m \cdot \Pr[\mathrm{Poi}(\lambda) \ge 2k] \le m \cdot \frac{\lambda^{2k}}{(2k)!} = \frac{(2s)^{2k}}{(2k)! \, m^{2k-1}},$$
using the elementary bound $\Pr[\mathrm{Poi}(\lambda) \ge r] = e^{-\lambda} \frac{\lambda^r}{r!} \sum_{t=0}^\infty \frac{\lambda^t r!}{(r+t)!} \le e^{-\lambda}\frac{\lambda^r}{r!}\sum_{t=0}^\infty \frac{\lambda^t}{t!} = \frac{\lambda^r}{r!}$.

Since $\mathcal{A}$'s success implies $1/3 \le \Pr_{Q^+}[\mathcal{A}=1] - \Pr_{Q^-}[\mathcal{A}=1] + e^{-s/4} + \Pr[\neg G] \le d_{\mathrm{TV}}(Q^+, Q^-) + e^{-s/4} + (k+1)e^{-w_{\min}m/8}$, pad any tester using $s < 12$ samples with $12 - s$ unused samples to obtain a valid tester using $s' := \max(s, 12) \ge 12$ samples. Applying the Poissonized bound to $s'$, for all sufficiently large $m$ (so $(k+1)e^{-w_{\min}m/8} \le 1/12$), since $e^{-s'/4} \le 1/12$, we must have
$$\frac{(2s')^{2k}}{(2k)! \, m^{2k-1}} \ge \frac{1}{6}.$$
Using $(2k)! \ge (2k/e)^{2k}$ (from $e^{2k} = \sum_{j=0}^\infty (2k)^j/j! \ge (2k)^{2k}/(2k)!$), this gives
$$\left(\frac{e s'}{k m^{1 - 1/(2k)}}\right)^{2k} \ge \frac{1}{6} \implies s' \ge \frac{k}{e \cdot 6^{1/(2k)}} m^{1 - \frac{1}{2k}} \ge \frac{k}{6e} m^{1 - \frac{1}{2k}}.$$
For all sufficiently large $m$, the right-hand side strictly exceeds $12$, forcing $s' > 12$ and therefore $s = s' \ge \frac{k}{6e} m^{1 - 1/(2k)} = \Omega\!\left(k \, m^{1 - \frac{1}{2k}}\right)$. $\blacksquare$

## Computational Verification

Run `.venv/bin/python -B -W error -u targets/levi-ron-rubinfeld-toc2013.v009a008-clusterability-sampling/verify.py` (strictly pure integer arithmetic, zero floats/divisions, AST self-audit):
- Retains all original Definition 7.1 and Footnote 2 checks (`SIMPLEX_N4_M6=84`, `YES_1CLUST_COST=24`, `NO_4PT_EXACT_MIN=24`, `SUBSET_ID_OK=15x84`, `FN2_MID_LB=6`, `FN2_FAR_LB=12`).
- Verifies **Theorem 2** moment matching and exact sample-distribution equality for all $N_i \le 2k - 1$:
  - $k = 1$: $\mu_0, \mu_1$ match, $\mu_2: 1/4 < 1/2$.
  - $k = 2$ (rational pair): $\mu_0, \dots, \mu_3$ match identically, $\mu_4: 41/256 < 44/256$, all $10$ sample patterns $(c_1, c_2)$ for $r = 0..3$ match identically, and $\mathcal{D}^-$ has exact $\ell_1$ distance $1/8$ from $(2, 0)$-clusterability across all nontrivial bipartitions.
  - $k = 3$ (Gauss–Legendre vs. Gauss–Lobatto): centered moments $m_0, \dots, m_5$ and raw moments $\mu_0, \dots, \mu_5$ match identically (cleared denominators), $m_6: 9/75 < 13/75$.
- Verifies **Theorem 1** exact integer Hankel determinants and estimator identity:
  - Cleared-denominator $\det(H_2) = 0$ on `k = 2` $\nu^+$ vs. $\det(H_2) > 0$ (and all principal minors $> 0$) on $\nu^-$;
  - Cleared-denominator $\det(H_3) = 0$ on `k = 3` $\nu^+$ vs. $\det(H_3) > 0$ on $\nu^-$;
  - Exact $n = 3, k = 2$ random-projection Hankel witness (`det(H_2(g)) = 0` on 2-clusterable, `> 0` on 3-clusterable) and exact expansion identity $\sum_{j_1,\dots,j_\ell} \prod_{u=1}^\ell D(j_u) g_{j_u} = \langle g, D\rangle^\ell$ for $\ell = 1..4$;
  - Exact integer verification of Lemma 2's numerical bounds ($\binom{k+1}{2} \le k^2$ for $k = 1..20$, $\frac{1}{6} + \frac{1}{4} < \frac{1}{2}$).

*(Not externally peer-reviewed; not formalized in Lean 4.)*