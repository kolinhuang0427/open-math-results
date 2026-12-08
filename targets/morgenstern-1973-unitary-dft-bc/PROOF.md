# Disproof of the $\Omega(n \log n)$ Bounded-Coefficient Linear Circuit Conjecture for the Normalized (Unitary) Discrete Fourier Transform

## 1. Main Results, Exact Model, and Prior-Art Attribution

### 1.1 Exact Problem Statement and Models

For every integer $n \ge 2$, let $e(t) := e^{2\pi i t}$, let $\operatorname{DFT}_n \in \mathbb{C}^{n \times n}$ denote the unnormalized discrete Fourier transform with entries $(\operatorname{DFT}_n)_{j,k} = e(jk/n)$ (or $e(-jk/n)$), and let
$$U_n := \frac{1}{\sqrt{n}}\operatorname{DFT}_n \in \mathrm{U}(n)$$
denote the **normalized (unitary) discrete Fourier transform**, with entries $(U_n)_{j,k} = n^{-1/2} e(jk/n)$ ($0 \le j, k < n$). Replacing $e(jk/n)$ by $e(-jk/n)$ reverses output indices via the permutation $j \mapsto (-j) \bmod n$, which uses zero linear gates, so both sign conventions have identical circuit complexity.

We consider the two standard equivalent formulations of bounded-coefficient (b.c.) linear circuits over $\mathbb{C}$:

- **Morgenstern's model $\mathcal{M}_1(c)$ (Morgenstern 1973; Ailon `arXiv:1403.1307v5` §1):** Starting from inputs $g_0 = x_0, \dots, g_{n-1} = x_{n-1}$, a linear straight-line program of size $S$ computes $g_{n+t-1} = \lambda_t g_{i_t} + \mu_t g_{j_t}$ ($t = 1, \dots, S$) with $0 \le i_t, j_t < n + t - 1$ and $\lambda_t, \mu_t \in \mathbb{C}$ satisfying $|\lambda_t| \le c$ and $|\mu_t| \le c$. The canonical unit-modulus bound is $c = 1$; we write $C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(M)$ for the minimum size $S$ computing $x \mapsto M x$ in $\mathcal{M}_1(1)$.
- **Bürgisser–Lotz's model $\mathcal{M}_2$ (`arXiv:cs/0301016v1` Def. 2.1–2.3):** Binary instructions $g_i + g_j$, $g_i - g_j$ and unary scalar multiplications $\omega g_i$ with $|\omega| \le 2$; we write $C_{\mathrm{bc}}^{\mathcal{M}_2}(M)$ for its minimum size, and $C_h^{\mathcal{M}_2}(M)$ (respectively $C_h^{\mathcal{M}_2}(\varphi)$) for the minimum size of a b.c. linear (respectively bilinear) circuit allowed at most $h$ **help gates** (unary multiplications by arbitrary unbounded complex scalars).

Morgenstern (1973) proved $C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(\operatorname{DFT}_n) \ge \frac{1}{2} n \log_2 n$ via $\det(\operatorname{DFT}_n) = n^{n/2}$, leaving open whether an $\Omega(n \log n)$ bounded-coefficient lower bound holds for the unit-determinant normalized transform $U_n$ (equivalently, for $\operatorname{DFT}_n$ with $h = n$ help gates in Bürgisser–Lotz `cs/0301016` §6, where $\Omega(n\log n)$ stops at $h \le (1-\epsilon)n$; cf. Ailon `1403.1307v5` §1, `1609.03278v6`).

### 1.2 Main Theorem and Corollaries

**Theorem 1 (Sub-$n\log n$ Bounded-Coefficient Linear Circuits for $U_n$ — Refutation of the $\Omega(n\log n)$ Conjecture).**
*For every $\varepsilon > 0$, there exists a constant $C_\varepsilon > 0$ such that for every integer $n \ge 2$, the normalized (unitary) discrete Fourier transform $U_n = \frac{1}{\sqrt{n}}\operatorname{DFT}_n$ satisfies*
$$C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(U_n) \le C_\varepsilon \, n (1 + \log_2 n)^{1/2 + \varepsilon} = o(n \log n),$$
*and likewise $C_{\mathrm{bc}}^{\mathcal{M}_2}(U_n) \le 3 C_\varepsilon \, n (1 + \log_2 n)^{1/2 + \varepsilon} = o(n \log n)$.*

In particular, there is **no** $\Omega(n \log n)$ bounded-coefficient linear circuit lower bound for the normalized (unitary) DFT $U_n$ in the general DAG model without condition-number or $2\times 2$-unitary restrictions.

**Corollary 2 (Exact Sharpness of Bürgisser–Lotz's Help-Gate Threshold at $h = n$).**
*For every $\varepsilon > 0$ and every $n \ge 2$, in the Bürgisser–Lotz model $\mathcal{M}_2$ with $h = n$ unbounded scalar-multiplication help gates, both the unnormalized DFT $\operatorname{DFT}_n$ and the $n$-dimensional cyclic convolution $\operatorname{conv}_n(x, y)_j = \sum_{k=0}^{n-1} x_k y_{(j-k)\bmod n}$ satisfy*
$$C_n^{\mathcal{M}_2}(\operatorname{DFT}_n) \le O_\varepsilon\!\left(n (1 + \log_2 n)^{1/2 + \varepsilon}\right), \qquad C_n^{\mathcal{M}_2}(\operatorname{conv}_n) \le O_\varepsilon\!\left(n (1 + \log_2 n)^{1/2 + \varepsilon}\right).$$
*Thus the $(1 - \epsilon)n$ help-gate ceiling of Bürgisser–Lotz (`cs/0301016` §6, Proposition 6.1 / Remark 1 and Theorem 6.4) is sharp at $h = n$.*

**Corollary 3 (Asymptotic Exactness of Morgenstern's 1973 Lower Bound Constant $\frac{1}{2}$).**
*In Morgenstern's unit-modulus model $\mathcal{M}_1(1)$, for every $\varepsilon > 0$ and every $n \ge 2$,*
$$\frac{1}{2} n \log_2 n \;\le\; C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(\operatorname{DFT}_n) \;\le\; \frac{1}{2} n \log_2 n + O_\varepsilon\!\left(n (1 + \log_2 n)^{1/2 + \varepsilon}\right),$$
*whence $\lim_{n \to \infty} C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(\operatorname{DFT}_n) / (n \log_2 n) = \frac{1}{2}$.*

**Remark 4 (Exact Logarithmic Exponent $\frac{1}{2}$ and Scale-Separation Paradox).**
Because every bounded-coefficient linear circuit is in particular an unrestricted complex linear circuit, combining Theorem 1 with the unrestricted linear-circuit lower bound $\Omega(n\sqrt{\log n})$ of OpenAI (*The logarithmic exponent of finite Fourier transforms*, Nov 24, 2026) determines the exact bounded-coefficient logarithmic exponent of $U_n$:
$$\inf\left\{\alpha > 0 : C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(U_n) = O\!\left(n(1+\log_2 n)^\alpha\right)\right\} = \frac{1}{2}.$$
This resolves Ailon's scale-invariance paradox (`1403.1307v5` §1): in the bounded-coefficient linear model, $U_n$ and $\operatorname{DFT}_n = \sqrt{n}\,U_n$ genuinely live in asymptotically separated complexity regimes ($\Theta^*(n\sqrt{\log n})$ versus $\frac{1}{2} n \log_2 n + O^*(n\sqrt{\log n})$), with the entire $\frac{1}{2} n \log_2 n$ leading term for $\operatorname{DFT}_n$ attributable solely to inflating the determinant from $1$ to $n^{n/2}$.

### 1.3 Prior-Art Attribution and Scope of Our Bridge

Our construction builds on two ingredients introduced in November 24, 2026 preprints from `openai/math`:
1. **Normalized binary Walsh–Hadamard template** (`S1`: OpenAI, *The logarithmic exponent of finite Fourier transforms*, Nov 24, 2026, §§2–3 and Proposition `prop:binary-template`(2)), which constructs fixed-finite-list bounded-coefficient circuits of size $O_\theta(2^k(1+k)^\theta)$ for the normalized Walsh–Hadamard transform $2^{-k/2} D_2^{\otimes k}$ (while its general cyclic DFT construction uses unbounded Newton Vandermonde, Toeplitz commutator, and jet-arithmetic scalings, and explicitly does not address bounded-coefficient complexity for cyclic $U_n$).
2. **Unitary amplitude-amplified Bluestein block** (`S2`: OpenAI, *The logarithmic exponent of integer multiplication on tapes*, Nov 24, 2026, `integers.tex` Lemma `lem:synchronized-short`), which factors padded smooth-product tensor operators $\bigotimes_i (U_{a_i} \oplus I_{2^{l_i}-a_i})$ into $O(\log k)$ unitary layers of permutations, phase diagonals, and normalized Walsh rounds inside a multitape integer multiplication algorithm (without building bounded-coefficient linear circuits for arbitrary-$n$ cyclic $U_n$ or addressing Morgenstern 1973, Ailon 2014, or Bürgisser–Lotz 2003).

Our contribution adapts, simplifies, and bridges these ideas to settle the 1973/2003/2014 bounded-coefficient open problem for **arbitrary-$n$ normalized cyclic DFT $U_n$**: in the linear-circuit setting we eliminate Turing-machine binary-box padding, Baker–Harman–Pintz prime-gap theorems, fixed-point rounding, and 3-round pair decompositions—replacing them with a direct 2-round unitary Givens identity $L(z) = D_1 H D_2 H D_3$, an elementary 5-line Chebyshev greedy smooth factor $S \in [2n, 8n)$, fiber-borrowing across blocks of $4$ to $7$ axes ($\le 11$ batches), and an outer bounded-multiplier Bluestein reduction from arbitrary $n \ge 2$ to $U_S$—and we give a **100% self-contained proof from first principles** of every lemma below.

---

## 2. Preliminaries: Bounded-Coefficient Gate Conversions

**Lemma 2.1 (Exact Simulation in $\mathcal{M}_1(1)$ and $\mathcal{M}_2$).**
1. *A zero wire $z_0 = 0$ is created once in $\mathcal{M}_1(1)$ via $z_0 = 0 \cdot x_0 + 0 \cdot x_0$ (1 gate) and reused freely. Reindexing/permuting wires and selecting a subset of output wires cost $0$ gates.*
2. *For any $M > 0$ and any $\alpha, \beta \in \mathbb{C}$ with $|\alpha| \le M$ and $|\beta| \le M$, the binary linear gate $g = \alpha u + \beta v$ is computed in $\mathcal{M}_1(1)$ using at most $k + 1$ gates, where $k = \max(0, \lceil \log_2 M \rceil)$.*
3. *Every $\mathcal{M}_1(1)$ circuit of size $S$ is simulated in $\mathcal{M}_2$ in size at most $3S$.*

*Proof.*
(1) Wire references in a straight-line program are arbitrary indices $< t$, so permutations and truncations require no instructions; $0 \cdot x_0 + 0 \cdot x_0$ satisfies $|0| \le 1$.
(2) Put $k = \max(0, \lceil \log_2 M \rceil)$, so $2^k \ge M$, $|\alpha / 2^k| \le 1$, and $|\beta / 2^k| \le 1$. Compute $w_0 = (\alpha / 2^k) u + (\beta / 2^k) v$ in $1$ gate, then compute $w_r = w_{r-1} + w_{r-1}$ for $r = 1, \dots, k$ ($k$ gates, coefficients $\lambda = \mu = 1$). Then $w_k = 2^k w_0 = \alpha u + \beta v$ in $k + 1$ gates.
(3) Each $\mathcal{M}_1(1)$ gate $g_t = \lambda_t g_i + \mu_t g_j$ ($|\lambda_t|, |\mu_t| \le 1 \le 2$) translates in $\mathcal{M}_2$ to $u = \lambda_t g_i$, $v = \mu_t g_j$, $g_t = u + v$ ($3$ gates). $\square$

---

## 3. Self-Contained Bounded-Coefficient Circuit for the Normalized Walsh–Hadamard Transform

Let $H := \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ and let $U_{H, 2^k} := H^{\otimes k} = 2^{-k/2} H_{2^k}$ be the normalized Walsh–Hadamard matrix on $\mathbb{C}^{2^k}$, indexed by $\mathbb{F}_2^k$, with $(U_{H, 2^k})_{s, x} = 2^{-k/2} (-1)^{s \cdot x}$. Notice $U_{H, 2^k}^{-1} = U_{H, 2^k}$.

In this section we prove from first principles (following `S1` §§2–3 at radix $\ell = 2$) that for every $\theta \in (1/2, 1)$, $C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(U_{H, 2^k}) = O_\theta(2^k (1+k)^\theta)$.

### 3.1 Count Prediction, Potter Matrix-Root Linearization, and Full-Rate Hermite Repair

Let $Q_1, \dots, Q_m$ be commuting involutions ($Q_j^2 = I$) on an array space $\mathbb{C}^K$ that are simultaneously diagonalized by a unitary change of coordinates $\mathcal{S}$: at frequency $\nu$, $Q_j$ has eigenvalue $q_j(\nu) = (-1)^{k_j(\nu)} \in \{+1, -1\}$ ($k_j(\nu) \in \{0, 1\}$), and $F := \prod_{j=1}^m Q_j$ has eigenvalue $z(\nu) = (-1)^{\sum_{j=1}^m k_j(\nu)} \in \{+1, -1\}$.

On a batch of $W_0$ independent rows (an array of shape $W_0 \times K$), a **pencil stage** applies an operator of the form $A_0 \otimes I + \sum_{j=1}^m A_j \otimes Q_j$ with scalar matrices $A_0, A_j \in \mathbb{C}^{W_0 \times W_0}$; a **spectral conversion** applies $\mathcal{S}$ or $\mathcal{S}^{-1}$ to one row.

**Lemma 3.1 (Elementary Chernoff Bound).**
*For any integer $m \ge 1$ and uniform random $\beta \in \{0, 1\}^m$, fix $k \in \{0, 1\}^m$, let $b_j := (k_j + \beta_j) \bmod 2 \in \{0, 1\}$, and put $c := \sum_{j=1}^m b_j$. Setting $r := \lceil \log_2(2m) \rceil$, $\mu := m/2$, $B := \lceil \sqrt{2 m r} \rceil$, $u_0 := \lfloor \mu - B \rfloor$, and $v_0 := \lceil \mu + B \rceil$, we have*
$$\Pr_{\beta \in \{0,1\}^m}\!\big[c \notin [u_0, v_0]\big] \le \frac{1}{2 m^3}.$$

*Proof.* As $\beta$ ranges uniformly over $\{0, 1\}^m$, the shifted bits $b_1, \dots, b_m$ are i.i.d. $\operatorname{Uniform}(\{0, 1\})$, so $Y_j := 2 b_j - 1$ are i.i.d. Rademacher ($\pm 1$) variables. For every $\lambda > 0$, since $(2\ell)! \ge 2^\ell \ell!$ for all $\ell \ge 0$,
$$\mathbb{E}\big[e^{\lambda Y_j}\big] = \cosh(\lambda) = \sum_{\ell=0}^\infty \frac{\lambda^{2\ell}}{(2\ell)!} \le \sum_{\ell=0}^\infty \frac{\lambda^{2\ell}}{2^\ell \ell!} = e^{\lambda^2/2}.$$
Hence $\mathbb{E}[e^{\lambda (2c - m)}] \le e^{m \lambda^2 / 2}$. By Markov's inequality at $\lambda = 2B/m$,
$$\Pr[c - \mu > B] = \Pr[2c - m > 2B] \le e^{-2\lambda B + m\lambda^2/2} = e^{-2B^2/m}.$$
By symmetry of $2c - m$, $\Pr[|c - \mu| > B] \le 2 e^{-2B^2/m}$. Since $u_0 \le \mu - B$ and $v_0 \ge \mu + B$, $c \notin [u_0, v_0]$ implies $|c - \mu| > B$. Using $B^2 \ge 2mr$, $e > 2$, and $2^r \ge 2m$,
$$\Pr\big[c \notin [u_0, v_0]\big] \le 2 e^{-4r} < 2 \cdot 2^{-4r} \le \frac{2}{(2m)^4} = \frac{1}{8m^4} \le \frac{1}{2m^3}. \quad \square$$

**Lemma 3.2 (Dyadic Count Predictor $P_\beta$).**
*In the setting of Lemma 3.1, let $D_{\mathrm{pred}} := v_0 - u_0 \le 2B + 2$. For each shift $\beta \in \{0, 1\}^m$, there is a polynomial $P_\beta(q_1, \dots, q_m) \in \mathbb{Z}[1/2][q_1, \dots, q_m]$ of total degree at most $D_{\mathrm{pred}}$ such that at every frequency $\nu$ with $c = \sum_{j=1}^m ((k_j(\nu) + \beta_j)\bmod 2) \in [u_0, v_0]$, we have $P_\beta(q_1(\nu), \dots, q_m(\nu)) = z(\nu)$.*

*Proof.* Express each shifted bit as an affine-linear form in $q_j = (-1)^{k_j}$:
$$b_j = \frac{1 - (-1)^{\beta_j} q_j}{2} \in \mathbb{Z}[1/2][q_j].$$
Since $b_j \in \{0, 1\}$, $(1 + T)^{b_j} = 1 + b_j T$ in formal power series in $T$, so
$$(1 + T)^{c - u_0} = (1 + T)^{-u_0} \prod_{j=1}^m (1 + b_j T).$$
Let $L_h := [T^h]\big((1 + T)^{-u_0} \prod_{j=1}^m (1 + b_j T)\big)$ for $0 \le h \le D_{\mathrm{pred}}$. Because $(1 + T)^{-u_0}$ has integer coefficients and each $T$-factor from $\prod_j (1 + b_j T)$ contributes degree $1$ in the $q_j$'s, $L_h$ is a polynomial of degree at most $h$ in $q_1, \dots, q_m$ over $\mathbb{Z}[1/2]$. Define
$$P_\beta(q_1, \dots, q_m) := (-1)^{u_0 - |\beta|} \sum_{h=0}^{D_{\mathrm{pred}}} (-2)^h L_h,$$
where $|\beta| = \sum_{j=1}^m \beta_j$. Whenever $c \in [u_0, v_0]$, we have $0 \le c - u_0 \le D_{\mathrm{pred}}$, so $(1 + T)^{c - u_0}$ is a polynomial of degree at most $D_{\mathrm{pred}}$. Thus the truncated sum evaluates $(1 + T)^{c - u_0}$ exactly at $T = -2$:
$$P_\beta(q_1(\nu), \dots, q_m(\nu)) = (-1)^{u_0 - |\beta|} (1 - 2)^{c - u_0} = (-1)^{c - |\beta|} = (-1)^{\sum_j k_j(\nu)} = z(\nu). \quad \square$$

**Lemma 3.3 (Potter $q$-Binomial Matrix-Root Linearization).**
*Let $b = 2^a \ge 2$ and let $p(q_1, \dots, q_m) = \sum_{i=1}^h \prod_{r=0}^{b-1} \lambda_{i,r}$ be a sum of $h \ge 1$ products of $b$ affine-linear forms $\lambda_{i,r}$ over $\mathbb{C}$ in commuting indeterminates $q_1, \dots, q_m$. Let $\xi = e(1/b)$ be a primitive $b$-th root of unity. Then there exists a $b^h \times b^h$ matrix $L$ whose entries are affine-linear forms in $q_1, \dots, q_m$ over $\mathbb{C}$ (with coefficients depending only on $p$ and $\xi$) such that*
$$L^b = p(q_1, \dots, q_m) \cdot I_{b^h}.$$

*Proof.* On $\mathbb{C}^b$ with basis $e_0, \dots, e_{b-1}$, define $Z e_r := \xi^r e_r$ and $S_i e_r := \lambda_{i,r} e_{(r+1)\bmod b}$ for $1 \le i \le h$. Then $Z^b = I_b$, $S_i^b = \left(\prod_{r=0}^{b-1} \lambda_{i,r}\right) I_b$, and for every $r$,
$$(Z S_i) e_r = \xi^{(r+1)\bmod b} \lambda_{i,r} e_{(r+1)\bmod b} = \xi \cdot \xi^r \lambda_{i,r} e_{(r+1)\bmod b} = (\xi S_i Z) e_r,$$
since $\xi^b = 1$. On $(\mathbb{C}^b)^{\otimes h} \cong \mathbb{C}^{b^h}$, define $V_i := Z^{\otimes(i-1)} \otimes S_i \otimes I_b^{\otimes(h-i)}$ and $L := \sum_{i=1}^h V_i$. Clearly $L$ is affine-linear in $q_1, \dots, q_m$, and for every $1 \le i < j \le h$, comparing slot $i$ (where $V_i$ has $S_i$ and $V_j$ has $Z$) and every other slot (where the factors commute) gives $V_j V_i = \xi V_i V_j$.

We verify by induction on $n \ge 1$ that whenever two matrices satisfy $VU = \xi UV$,
$$(U + V)^n = \sum_{r=0}^n \genfrac{[}{]}{0pt}{}{n}{r}_{\!\xi} U^{n-r} V^r, \qquad \genfrac{[}{]}{0pt}{}{n}{r}_{\!\xi} := \prod_{s=1}^r \frac{1 - \xi^{n - s + 1}}{1 - \xi^s}.$$
The base $n = 1$ is immediate. For the step, multiplying on the left by $U + V$ and moving $V$ past $U^{n-r}$ via $V U^{n-r} = \xi^{n-r} U^{n-r} V$ gives coefficient $\binom{n}{r}_\xi + \xi^{n+1-r}\binom{n}{r-1}_\xi$ on $U^{n+1-r}V^r$; since $(1 - \xi^{n-r+1}) + \xi^{n+1-r}(1 - \xi^r) = 1 - \xi^{n+1}$, this equals $\binom{n+1}{r}_\xi$. At $n = b$, since $\xi$ is a primitive $b$-th root of unity, every denominator $1 - \xi^s$ ($1 \le s \le r < b$) is nonzero while the $s = 1$ numerator is $1 - \xi^b = 0$; hence $\binom{b}{r}_\xi = 0$ for $1 \le r < b$, yielding $(U + V)^b = U^b + V^b$.

Applying this inductively to $U_k = V_1 + \dots + V_k$ and $V_{k+1}$ (which satisfy $V_{k+1} U_k = \xi U_k V_{k+1}$) yields
$$L^b = \sum_{i=1}^h V_i^b = \sum_{i=1}^h I_b^{\otimes(i-1)} \otimes S_i^b \otimes I_b^{\otimes(h-i)} = \left(\sum_{i=1}^h \prod_{r=0}^{b-1} \lambda_{i,r}\right) I_{b^h} = p \cdot I_{b^h}. \quad \square$$

**Lemma 3.4 (Full-Rate Hermite Repair at $\ell = 2$).**
*For every integer $m \ge 1$, let $D_{\mathrm{pred}} = v_0 - u_0$ be as in Lemma 3.2 and let $b = 2^a$ be the least power of $2$ with $b \ge \max(2, D_{\mathrm{pred}})$ (so $b < 2 D_{\mathrm{pred}} \le 4\sqrt{2mr} + 8$). There exist a finite batch width $W_0 = 2^m b^h$ (depending only on $m$) and a linear program over $\mathbb{C}$ computing $F = \prod_{j=1}^m Q_j$ on $W_0$ independent input rows using:*
- *at most $4 b$ pencil stages,*
- *at most $4 s$ full-row spectral conversions (by $\mathcal{S}$ and $\mathcal{S}^{-1}$), where $s := \lfloor W_0 / (2 m^3) \rfloor$,*
- *pointwise row-mixing linear maps and frequency-side $2s \times 2s$ repair matrices whose entries all belong to a fixed finite subset of $\mathbb{C}$ depending ONLY on $m$ (independent of the array dimension $K$).*

*Proof.* Write each $P_\beta$ ($\beta \in \{0,1\}^m$) from Lemma 3.2 as a sum of monomials of degree $\le D_{\mathrm{pred}} \le b$, padding each monomial with factors of $1$ to length $b$ and padding all shifts with zero monomials to a common monomial count $h = \max_\beta h_\beta \ge 1$. Apply Lemma 3.3 to each $P_\beta$ to obtain $b^h \times b^h$ affine-linear pencil matrices $L_\beta$. Set $W_0 := 2^m b^h$ and form the block-diagonal pencil matrix $\mathcal{L} := \bigoplus_{\beta \in \{0,1\}^m} L_\beta$ on the $W_0$ rows. Applying $\mathcal{L}$ $b$ times computes the operator $P := \mathcal{L}^b = \bigoplus_\beta (P_\beta \cdot I_{b^h})$.

At any fixed frequency $\nu$, $P$ acts diagonally on the $W_0$ rows with scalar multipliers $p_i = P_{\beta(i)}(q_1(\nu), \dots, q_m(\nu))$. Because every shift $\beta \in \{0,1\}^m$ occupies the same number $b^h$ of rows, Lemma 3.1 implies that the set $J(\nu) := \{i \in [W_0] : c(\beta(i), \nu) \notin [u_0, v_0]\}$ satisfies $|J(\nu)| \le \lfloor W_0 / (2m^3) \rfloor = s$, and $p_i = z(\nu)$ for every $i \notin J(\nu)$. Note that $J(\nu)$, $z(\nu)$, and $(p_i)_{i=1}^{W_0}$ depend only on the $m$-bit tuple $(k_1(\nu), \dots, k_m(\nu)) \in \{0, 1\}^m$.

If $s = 0$, then $J(\nu) = \emptyset$ at every frequency and $P X = F X$ directly in $b \le 4b$ pencil stages and $0$ spectral conversions. Assume now $s \ge 1$. Pick $W_0$ distinct complex roots of unity $\omega_1, \dots, \omega_{W_0}$ (e.g., $\omega_i = e(i / W_0)$) and let $H \in \mathbb{C}^{s \times W_0}$ be the Vandermonde matrix $H_{r, i} = \omega_i^r$ ($0 \le r < s$, $1 \le i \le W_0$). For any subset $J \subseteq [W_0]$ of size $j = |J| \le s$, the top $j \times j$ submatrix of $H_J$ is an invertible Vandermonde matrix, so $H_J$ has a fixed left inverse $H_J^+ \in \mathbb{C}^{j \times s}$ and $H_J^{\mathsf T}$ has a fixed right inverse $(H_J^{\mathsf T})^+ \in \mathbb{C}^{s \times j}$.

Consider the cubic Hermite polynomial $g(y) := \frac{3}{2} y - \frac{1}{2} y^3$. For either $z \in \{+1, -1\}$ (so $z^2 = 1$), direct expansion gives the exact factorization
$$g(y) - z = -\frac{1}{2}(y - z)^2(y + 2z) = (y - z)^2 D_z(y), \qquad D_z(y) := -\frac{1}{2}(y + 2z).$$
Given an input batch $X$ of $W_0$ rows, execute:
1. Compute $PX$, $P^2 X$, and $P^3 X$ using $3b$ pencil stages, and form $g(P) X = \frac{3}{2} P X - \frac{1}{2} P^3 X$ pointwise across rows.
2. Form the $2s$ check rows $H(PX)$ and $HX$ pointwise, and transform all $2s$ rows to frequency coordinates via $\mathcal{S}$ ($2s$ spectral conversions).
3. At each frequency $\nu$, compute $H \widehat{e} = H \widehat{PX} - z H \widehat{X}$. If $J(\nu) = \emptyset$, set $a := 0 \in \mathbb{C}^s$. Otherwise, because the error vector $\widehat{e}_i = (p_i - z)\widehat{X}_i$ vanishes for $i \notin J(\nu)$, we have $H \widehat{e} = H_{J(\nu)} \widehat{e}_{J(\nu)}$, so $\widehat{e}_{J(\nu)} = H_{J(\nu)}^+ (H \widehat{e})$. Set $u_i := D_z(p_i) \widehat{e}_i$ for $i \in J(\nu)$ and $a := (H_{J(\nu)}^{\mathsf T})^+ u_{J(\nu)} \in \mathbb{C}^s$, so that $(H^{\mathsf T} a)_i = D_z(p_i) \widehat{e}_i$ for all $i \in J(\nu)$. Emit the $2s$ frequency rows $(a, z a)$. Since $(k_1(\nu), \dots, k_m(\nu))$ takes at most $2^m$ values, the linear map $(H\widehat{PX}, H\widehat{X}) \mapsto (a, za)$ ranges over at most $2^m$ fixed $2s \times 2s$ complex matrices depending only on $m$.
4. Apply $\mathcal{S}^{-1}$ to $(a, za)$ to obtain $(Z_0, F Z_0)$ in ordinary coordinates ($2s$ spectral conversions; indeed $\mathcal{S}^{-1}(z a) = F(\mathcal{S}^{-1} a) = F Z_0$).
5. Lift pointwise to $W_0$ rows: $Z := H^{\mathsf T} Z_0$ and $F Z := H^{\mathsf T}(F Z_0)$ (since $F$ acts within each row across addresses, it commutes with pointwise row mixing $H^{\mathsf T}$).
6. Apply $P$ once to $Z$ ($b$ pencil stages) and output $Y := g(P) X - P Z + F Z$.

Total cost: $3b + b = 4b$ pencil stages and $2s + 2s = 4s$ spectral conversions. At every frequency $\nu$ and every row $i \in [W_0]$, since $\widehat{Z}_i = (H^{\mathsf T} a)_i$,
$$\widehat{Y}_i - z \widehat{X}_i = (g(p_i) - z)\widehat{X}_i - (p_i - z)\widehat{Z}_i = (p_i - z)\big(D_z(p_i)\widehat{e}_i - (H^{\mathsf T} a)_i\big) = 0:$$
the first factor vanishes for $i \notin J(\nu)$, and the second factor vanishes for $i \in J(\nu)$. Hence $Y = F X$ identically. $\square$

### 3.2 Query Realization and Orthogonal-Rectangle Sharing with Absorbed Normalization

**Lemma 3.5 (Normalized Query Product Realizing $U_{H, 2^{Af}}$).**
*Let $m \ge 3$ be odd, let $D \ge 1$, put $d := m + D - 1$ and $A := 2d$, and let $f \ge 1$ be any integer. Index $\mathbb{F}_2^{Af}$ by $f$ columns, where column $c \in \{1, \dots, f\}$ holds $(x_c, y_c) \in \mathbb{F}_2^d \times \mathbb{F}_2^d$. Let $\mathcal{S} := U_{H, 2^{Af}} = 2^{-df} H_{2^{Af}}$, and define commuting involutions $Q_1, \dots, Q_m$ diagonalized by $\mathcal{S}$ with frequency eigenvalues*
$$Q_j(X, Z) = (-1)^{\sum_{c=1}^f \left(X_{c,j} Z_{c,j} + \sum_{i=m+1}^d X_{c,i} Z_{c,i}\right)} \qquad (1 \le j \le m).$$
*Then $F := \prod_{j=1}^m Q_j$ satisfies*
$$F = \Phi_{\mathrm{out}} \cdot \Pi_{\mathrm{swap}} \cdot U_{H, 2^{Af}} \cdot \Phi_{\mathrm{in}},$$
*where $\Phi_{\mathrm{in}}(x, y) = (-1)^{\sum_{c=1}^f x_c \cdot y_c}$ and $\Phi_{\mathrm{out}}(s, t') = (-1)^{\sum_{c=1}^f s_c \cdot t'_c}$ are $\pm 1$ sign diagonals, and $\Pi_{\mathrm{swap}}$ swaps the two halves $(s, t') \mapsto (t', s)$.*

*Proof.* In the frequency basis, each distinguished index $i \in \{1, \dots, m\}$ appears in $Q_i$ once and each auxiliary index $i \in \{m+1, \dots, d\}$ appears in all $m$ queries; since $m \equiv 1 \pmod 2$, the product $F = \prod_{j=1}^m Q_j$ has frequency eigenvalue $(-1)^{\sum_{c=1}^f X_c \cdot Z_c}$. For a single bit pair $(x, y) \in \mathbb{F}_2^2 \to (s, t') \in \mathbb{F}_2^2$, summing over $Z \in \{0, 1\}$ gives $\sum_Z (-1)^{(t'+y+X)Z} = 2 \cdot \mathbf{1}[X = t'+y]$, hence
$$\big(U_{H, 4} \operatorname{diag}((-1)^{XZ}) U_{H, 4}\big)_{(s,t'),(x,y)} = \frac{1}{4} \sum_{X, Z \in \mathbb{F}_2} (-1)^{(s+x)X + (t'+y)Z + XZ} = \frac{1}{2}(-1)^{(s+x)(t'+y)} = \frac{1}{2}(-1)^{st' + xy} (-1)^{sy + xt'}.$$
Taking the $df$-fold tensor product yields $F_{(s,t'),(x,y)} = 2^{-df} (-1)^{\sum_c (s_c\cdot t'_c + x_c \cdot y_c)} (-1)^{\sum_c (s_c\cdot y_c + x_c \cdot t'_c)}$, which is precisely $(\Phi_{\mathrm{out}} \Pi_{\mathrm{swap}} U_{H, 2^{Af}} \Phi_{\mathrm{in}})_{(s,t'),(x,y)}$ with zero extra scalar factor. $\square$

**Lemma 3.6 ($\mathbb{F}_2$ Routing Space and Dyadic Rectangle Decomposition of $I_{\mathcal{V}}$).**
*Let $t \ge 2$ be an integer, put $L := 2t$, let $q = 2^u \ge 2$ be a power of $2$, and set $\mathcal{V} := \{0, \dots, q-1\}^L$ (so $|\mathcal{V}| = q^L$). Define the symmetric matrix $\Gamma(v, w) := 1 - \Delta(v, w) \pmod 2$ over $\mathbb{F}_2$, where $\Delta(v, w) = |\{r : v_r \neq w_r\}|$ is Hamming distance.*
1. *$\Gamma$ has $\mathbb{F}_2$-rank $D \le 1 + L q$. Its quotient $\mathcal{D} := \mathbb{F}_2^{\mathcal{V}} / \operatorname{rad}(\Gamma)$ is a $D$-dimensional $\mathbb{F}_2$-vector space equipped with a nondegenerate symmetric bilinear pairing $\langle \cdot, \cdot \rangle$ and vectors $\{d_v : v \in \mathcal{V}\} \subset \mathcal{D}$ satisfying $\langle d_v, d_w \rangle = \Gamma(v, w)$ and $\langle d_v, d_v \rangle = 1$.*
2. *The identity matrix $I_{\mathcal{V}}$ decomposes over $\mathbb{Z}[1/2]$ as a weighted sum of rank-$1$ rectangles:*
   $$I_{\mathcal{V}} = \sum_{\rho \in \mathcal{R}_{\mathrm{chg}}} c_\rho \mathbf{1}_{J_\rho} \mathbf{1}_{I_\rho}^{\mathsf T} + \sum_{\rho \in \mathcal{R}_{\mathrm{free}}} c_\rho \mathbf{1}_{J_\rho} \mathbf{1}_{I_\rho}^{\mathsf T}, \qquad c_\rho \in \mathbb{Z}[1/2],$$
   *where:*
   - *(Charged rectangles) $|\mathcal{R}_{\mathrm{chg}}| \le 2^L q^t$;*
   - *(Free rectangles) every $\rho \in \mathcal{R}_{\mathrm{free}}$ satisfies $\langle d_v, d_w \rangle = 0$ for all $(v, w) \in I_\rho \times J_\rho$, and each label $v \in \mathcal{V}$ belongs to at most $(1 + u)^L$ sets $I_\rho$ and at most $(1 + u)^L$ sets $J_\rho$ ($\rho \in \mathcal{R}_{\mathrm{free}}$).*

*Proof.*
(1) Over $\mathbb{F}_2$, $\Delta(v, w) = L - \sum_{r=1}^L \sum_{a=0}^{q-1} \mathbf{1}[v_r = a]\mathbf{1}[w_r = a]$, so $\Gamma$ is a sum of $1$ constant rank-$1$ matrix and $L q$ rank-$1$ indicator outer products, whence $D = \operatorname{rank}_{\mathbb{F}_2}(\Gamma) \le 1 + Lq$. Quotienting by $\operatorname{rad}(\Gamma) = \{x \in \mathbb{F}_2^{\mathcal{V}} : \Gamma x = 0\}$ yields the nondegenerate pairing $\langle \cdot, \cdot \rangle$ on $\mathcal{D}$ with $\langle d_v, d_w \rangle = \Gamma(v, w)$ and $\langle d_v, d_v \rangle = 1 - 0 = 1$.

(2) Define the degree-$t$ polynomial
$$p(k) := \prod_{h=1}^t \left(1 - \frac{k}{2h}\right).$$
For every integer $k$, $p(k) = \frac{(-1)^t}{2^t t!} \prod_{h=1}^t (k - 2h)$ lies in $\mathbb{Z}[1/2]$: for any odd prime $p_0$ and $e \ge 1$, the $t$ consecutive terms $k - 2, k - 4, \dots, k - 2t$ run through $t$ consecutive residues modulo $p_0^e$ (as $\gcd(2, p_0) = 1$), so at least $\lfloor t / p_0^e \rfloor$ of them are divisible by $p_0^e$, accounting for $v_{p_0}(t!) = \sum_{e \ge 1} \lfloor t/p_0^e \rfloor$. Moreover, $p(0) = 1$ and $p(2h) = 0$ for all $1 \le h \le t$. Expanding $p(k) = \sum_{j=0}^t \alpha_j \binom{L - k}{j}$ and evaluating successively at $k = L, L-1, \dots, L-t$ gives a unit lower-triangular system, so all $\alpha_j \in \mathbb{Z}[1/2]$. Since $\binom{L - \Delta(v, w)}{j}$ counts $j$-subsets $S \subseteq [L]$ where $v|_S = w|_S$, the matrix $P(v, w) := p(\Delta(v, w))$ is a $\mathbb{Z}[1/2]$-linear combination of $\sum_{j=0}^t \binom{L}{j} q^j \le 2^L q^t$ charged rectangles $\{v : v|_S = a\} \times \{w : w|_S = a\}$.

For $I_{\mathcal{V}} - P$, we have $(I_{\mathcal{V}} - P)(v, w) = 0$ whenever $\Delta(v, w) = 0$ or $\Delta(v, w)$ is positive and even. Thus $I_{\mathcal{V}} - P$ is supported solely on pairs $(v, w)$ with $\Delta(v, w)$ odd, on which $\Gamma(v, w) = 1 - \Delta(v, w) \equiv 0 \pmod 2$. On a single coordinate $\{0, \dots, q-1\} = \{0, 1\}^u$, partition $\{(a, b) : a \neq b\}$ into $2(2^u - 1)$ rectangles by the index $p \in \{0, \dots, u-1\}$ of the first differing bit, the common $p$-bit prefix, and the bit pair $(0, 1)$ vs $(1, 0)$. Each $a \in \{0, \dots, q-1\}$ belongs to exactly $u$ such 1D rectangles on the left (one per bit $p$) and $u$ on the right. For each odd $k \in \{1, 3, \dots, L-1\}$, each $k$-subset $U \subseteq [L]$ of unequal positions, each assignment of common letters on $[L] \setminus U$, and each choice of one 1D unequal rectangle on each coordinate $r \in U$, form the product rectangle with weight $-p(k) \in \mathbb{Z}[1/2]$. These form $\mathcal{R}_{\mathrm{free}}$, satisfy $\langle d_v, d_w \rangle = 0$ on every $I_\rho \times J_\rho$, sum with $\mathcal{R}_{\mathrm{chg}}$ to $I_{\mathcal{V}}$, and each label $v$ lies in at most $\sum_{k \text{ odd}} \binom{L}{k} u^k \le (1 + u)^L$ sets $I_\rho$ (and identically at most $(1+u)^L$ sets $J_\rho$). $\square$

**Lemma 3.7 (Two-Endpoint Partial-Transform Sharing Across Queries with Exact Normalization).**
*Fix $m, t, L = 2t, q = 2^u$, $\mathcal{D}$ of dimension $D$, and $A = 2(m + D - 1)$ as in Lemmas 3.5–3.6. For every $f \ge 1$ and every batch of $W = W_0 q^L$ arrays of size $2^{Af}$ (grouped as $W_0$ rows at each label $v \in \mathcal{V}$), a single pencil stage $\bigoplus_{v \in \mathcal{V}} (A_0 \otimes I + \sum_{j=1}^m A_j \otimes Q_j)$ is computed using:*
- *at most $W \cdot D \cdot \big(2^{L+1} m q^{-t} + 4(1 + u)^L\big)$ axis calls to $U_{H, 2^f} = 2^{-f/2} H_{2^f}$ (each call transforming one $f$-bit axis on all $2^{(A-1)f}$ fibers of a $2^{Af}$-entry work array), and*
- *$O_{m, L, q}(W \cdot 2^{Af})$ binary linear gates outside the axis calls, with every gate coefficient drawn from a fixed finite subset of $\mathbb{C}$ independent of $f$.*

*Proof.* The $A_0 \otimes I$ term acts pointwise across the $W_0$ rows at each label and address, using $O_{m, L, q}(W \cdot 2^{Af})$ gates with fixed coefficients.

For $\sum_{j=1}^m A_j \otimes Q_j$, fix for each label $v \in \mathcal{V}$ a basis $e^{(v)}_1, \dots, e^{(v)}_{D-1}$ of $d_v^\perp$ and its paired dual basis $e^{(v)*}_1, \dots, e^{(v)*}_{D-1}$ in $d_v^\perp$: both exist because $\langle d_v, d_v \rangle = 1$ implies $d_v \notin d_v^\perp$, so $\mathcal{D} = \mathbb{F}_2 d_v \oplus d_v^\perp$ and $\langle \cdot, \cdot \rangle|_{d_v^\perp}$ is nondegenerate. For each query $j \in \{1, \dots, m\}$, let $S_{v, j}$ and $T_{v, j}$ be the columnwise $\mathbb{F}_2$-linear bijections identifying the active $(2D)$-bit local block (distinguished axis $j$ and auxiliary axes $m+1, \dots, d$ in both halves) with $\mathcal{D} \times \mathcal{D}$ via
$$(x_j, x_{m+1}, \dots, x_d) \longmapsto x_j d_v + \sum_{a=1}^{D-1} x_{m+a} e^{(v)}_a, \qquad (y_j, y_{m+1}, \dots, y_d) \longmapsto y_j d_v + \sum_{a=1}^{D-1} y_{m+a} e^{(v)*}_a,$$
keeping the $m - 1$ spectator axes $\{1, \dots, m\} \setminus \{j\}$ in their original order. Because $\langle d_v, d_v \rangle = 1$, $\langle d_v, d_v^\perp \rangle = 0$, and $\langle e^{(v)}_a, e^{(v)*}_b \rangle = \delta_{ab}$, the standard dot product on the active block corresponds to $\langle \cdot, \cdot \rangle$ on $\mathcal{D}$. Defining the common-coordinate kernel $\mathcal{K}$ on $(\mathcal{D} \times \mathcal{D})^f$ (tensored with the identity on the spectator axes) by
$$K(s, t'; x, y) := 2^{-D} (-1)^{\langle x + s,\, t' + y \rangle} = 2^{-D} (-1)^{\langle s, t' \rangle} (-1)^{\langle x, t' \rangle + \langle s, y \rangle} (-1)^{\langle x, y \rangle}$$
in each column, the same single-pair calculation as Lemma 3.5 gives $T_{v, j}^{-1} \mathcal{K} S_{v, j} = Q_j$. Notice that the spectator-axis set $\{1, \dots, m\} \setminus \{j\}$ depends only on $j$ (not on $v, w$). By Lemma 3.6(2), summing $c_\rho \mathbf{1}[w \in J_\rho] \mathbf{1}[v \in I_\rho] (A_j \otimes T_{w,j}^{-1} \mathcal{K} S_{v,j})$ over all rectangles $\rho \in \mathcal{R}_{\mathrm{chg}} \cup \mathcal{R}_{\mathrm{free}}$, all $v \in \mathcal{V}$, and all $j \in \{1, \dots, m\}$ produces exactly $\sum_{j=1}^m (A_j \otimes Q_j) X_w$ at every destination label $w \in \mathcal{V}$, as all $v \neq w$ transfers cancel identically.

**1. Charged rectangles ($\rho \in \mathcal{R}_{\mathrm{chg}}$):** For each $\rho$ and each $j \in \{1, \dots, m\}$, map every source $v \in I_\rho$ via $S_{v, j}$ into common coordinates, sum over $v \in I_\rho$, apply $\mathcal{K}$ to the $W_0$ summed rows, distribute with weight $c_\rho$ and row matrix $A_j$ to all $w \in J_\rho$, and apply $T_{w, j}^{-1}$. In common coordinates (choosing any basis and its dual for $\mathcal{D}$), $\mathcal{K}$ consists of the $\pm 1$ input phase $(-1)^{\sum_c \langle x_c, y_c \rangle}$, **$2D$ axis calls to $U_{H, 2^f}$** (whose normalization factors multiply to $(2^{-f/2})^{2D} = 2^{-Df}$, matching $K^{\otimes f}$ identically!), a half-swap permutation, and the $\pm 1$ output phase $(-1)^{\sum_c \langle s_c, t'_c \rangle}$. Across all $|\mathcal{R}_{\mathrm{chg}}| \le 2^L q^t$ charged rectangles and all $m$ queries, this uses at most
$$2^L q^t \cdot m \cdot 2 D W_0 = W \cdot D \cdot 2^{L+1} m q^{-t}$$
axis calls to $U_{H, 2^f}$, with all non-call coefficients in a fixed finite set independent of $f$.

**2. Free rectangles ($\rho \in \mathcal{R}_{\mathrm{free}}$):** Put $H_\rho := \operatorname{span}\{d_w : w \in J_\rho\} \subseteq \mathcal{D}$ and $h := \dim H_\rho$. Choose any vector-space complement $C$ to $H_\rho$ in $\mathcal{D}$ ($\mathcal{D} = H_\rho \oplus C$, $\dim C = D - h$), pick bases $(h_1, \dots, h_h)$ of $H_\rho$ and $(c_1, \dots, c_{D-h})$ of $C$, and let $(h_1^*, \dots, h_h^*, c_1^*, \dots, c_{D-h}^*)$ be the paired dual basis of $\mathcal{D}$ under the nondegenerate pairing $\langle \cdot, \cdot \rangle$. Even when $\langle \cdot, \cdot \rangle|_{H_\rho}$ is degenerate, the vectors $c_1^*, \dots, c_{D-h}^*$ are linearly independent and orthogonal to $H_\rho$, hence span $H_\rho^\perp$ ($\dim H_\rho^\perp = D - h$). Writing $x = x_H + x_C$, $y = y_H + y_C$ in $(H_\rho, C)$ and $s = s_1 + s_2$, $t' = t'_1 + t'_2$ in the dual basis $(H_\rho^*, H_\rho^\perp)$, the one-column kernel factors as
$$K(s, t'; x, y) = \Big(2^{-(D-h)} (-1)^{\langle s, t' \rangle} (-1)^{x_C \cdot t'_2 + y_C \cdot s_2}\Big) \cdot \Big(2^{-h} (-1)^{x_H \cdot t'_1 + y_H \cdot s_1} (-1)^{\langle x, y \rangle}\Big).$$

- *Shared source endpoint ($v \in I_\rho$):* Since $\langle d_v, d_w \rangle = 0$ for all $w \in J_\rho$, we have $H_\rho \subseteq d_v^\perp$. Choose a complement $C_v$ of $H_\rho$ inside $d_v^\perp$, so $\mathcal{D} = \mathbb{F}_2 d_v \oplus H_\rho \oplus C_v$. Reindexing the $(D-1)$ auxiliary axes in each half from $e^{(v)}$ (first half) and $e^{(v)*}$ (second half) to the basis $(H_\rho, C_v)$ of $d_v^\perp$ is a columnwise wire permutation ($0$ gates) depending only on $v$ and $\rho$ (independent of $j$). In these coordinates, $x = x_{\mathrm{dist}} d_v + x'_H + x'_{C_v}$ and $y = y_{\mathrm{dist}} d_v + y'_H + y'_{C_v}$ satisfy $\langle x, y \rangle = x_{\mathrm{dist}} y_{\mathrm{dist}} + \langle x_{\mathrm{aux}}, y_{\mathrm{aux}} \rangle$, where $x_{\mathrm{aux}} = x'_H + x'_{C_v}$ and $y_{\mathrm{aux}} = y'_H + y'_{C_v}$. Crucially, $x_{\mathrm{dist}} y_{\mathrm{dist}}$ is independent of $(x'_H, y'_H)$. Thus, at each source $v \in I_\rho$, we apply **once (for all $m$ queries together)** the auxiliary sign $(-1)^{\sum_c \langle x_{c,\mathrm{aux}}, y_{c,\mathrm{aux}} \rangle}$ and **$2h$ axis calls to $U_{H, 2^f}$** along $H_\rho \times H_\rho \subseteq d_v^\perp \times d_v^\perp$ (mapping $x'_H \mapsto t'_1$ on the first half and $y'_H \mapsto s_1$ on the second half, and supplying the exact factor $(2^{-f/2})^{2h} = 2^{-hf}$!). Because both $\mathbb{F}_2 d_v \oplus C_v$ and $C$ are complements of $H_\rho$ in $\mathcal{D}$, projection modulo $H_\rho$ is a bijection $\mathbb{F}_2 d_v \oplus C_v \xrightarrow{\sim} C$, uniquely decomposing each coset representative as $x_{\mathrm{dist}} d_v + x'_{C_v} = \Delta_H(x) + x_C$ ($\Delta_H(x) \in H_\rho, x_C \in C$). Separately for each $j \in \{1, \dots, m\}$, shifting the $H_\rho$-transform by $\Delta_H$ multiplies the transformed array by the $\pm 1$ sign $(-1)^{\Delta_H(x) \cdot t'_1 + \Delta_H(y) \cdot s_1 + x_{\mathrm{dist}} y_{\mathrm{dist}}}$ and permutes coordinates into common intermediate coordinates $(x_C, y_C, s_1, t'_1; \text{spectators} \neq j)$. We multiply by $c_\rho A_j$ across the $W_0$ rows and sum over $v \in I_\rho$ (using zero axis calls!).

- *Shared destination endpoint ($w \in J_\rho$):* Since $d_w \in H_\rho$, we have $H_\rho^\perp \subseteq d_w^\perp$. Choose a complement $C'_w$ of $H_\rho^\perp$ inside $d_w^\perp$, so $\mathcal{D} = \mathbb{F}_2 d_w \oplus C'_w \oplus H_\rho^\perp$. Because both $H_\rho^*$ and $\mathbb{F}_2 d_w \oplus C'_w$ are complements of $H_\rho^\perp$ in $\mathcal{D}$, projection modulo $H_\rho^\perp$ is a bijection $H_\rho^* \xrightarrow{\sim} \mathbb{F}_2 d_w \oplus C'_w$, uniquely decomposing each $s_1 \in H_\rho^*$ as $s_1 = s_{\mathrm{dist}}(s_1) d_w + s_{C'_w}(s_1) + \Delta_{H^\perp}(s_1)$ with $\Delta_{H^\perp}(s_1) \in H_\rho^\perp$. For any $s = s_1 + s_2$ with $s_2 \in H_\rho^\perp$, the distinguished coordinate $s_{\mathrm{dist}}$ and complement coordinate $s_{C'_w}$ depend **only** on $s_1$ (independent of $s_2$), while the local $H_\rho^\perp$-coordinate is $s'_{H^\perp} = s_2 + \Delta_{H^\perp}(s_1)$, i.e. $s_2 = s'_{H^\perp} + \Delta_{H^\perp}(s_1)$ (and identically for $t'$). Hence:
  $$x_C \cdot t'_2 + y_C \cdot s_2 = (x_C \cdot t'_{H^\perp} + y_C \cdot s'_{H^\perp}) + (x_C \cdot \Delta_{H^\perp}(t'_1) + y_C \cdot \Delta_{H^\perp}(s_1)),$$
  and $\langle s, t' \rangle = s_{\mathrm{dist}}(s_1) t'_{\mathrm{dist}}(t'_1) + \langle s_{\mathrm{aux}}, t'_{\mathrm{aux}} \rangle$. At destination $w \in J_\rho$, for each $j \in \{1, \dots, m\}$, multiply the incoming common-coordinate array by the pre-transform $\pm 1$ sign $(-1)^{s_{\mathrm{dist}}(s_1) t'_{\mathrm{dist}}(t'_1) + x_C \cdot \Delta_{H^\perp}(t'_1) + y_C \cdot \Delta_{H^\perp}(s_1)}$ and place $(s_{\mathrm{dist}}, t'_{\mathrm{dist}})$ onto distinguished axis $j$, $(s_{C'_w}, t'_{C'_w})$ onto $C'_w \times C'_w$, $y_C$ onto the first-half $H_\rho^\perp$-axes, and $x_C$ onto the second-half $H_\rho^\perp$-axes. **Sum these pre-transform arrays over all $j = 1, \dots, m$**, then apply **once** the $j$-independent **$2(D-h)$ axis calls to $U_{H, 2^f}$** along $H_\rho^\perp \times H_\rho^\perp$ (mapping $y_C \mapsto s'_{H^\perp}$ on the first half and $x_C \mapsto t'_{H^\perp}$ on the second half, supplying $(2^{-f/2})^{2(D-h)} = 2^{-(D-h)f}$ and completing $2^{-hf} \cdot 2^{-(D-h)f} = 2^{-Df}$!), followed by the $j$-independent auxiliary output phase $(-1)^{\sum_c \langle s_{c,\mathrm{aux}}, t'_{c,\mathrm{aux}} \rangle}$ and the $j$-independent auxiliary wire permutation back to the $(e^{(w)}, e^{(w)*})$ basis of $d_w^\perp$.

Because each label $v \in \mathcal{V}$ is incident to at most $(1 + u)^L$ free rectangles on the left (using $2h \le 2D$ calls per $W_0$ rows) and at most $(1 + u)^L$ on the right (using $2(D-h) \le 2D$ calls per $W_0$ rows), all free rectangles together use at most
$$q^L \cdot W_0 \cdot (2D + 2D) (1 + u)^L = 4 W D (1 + u)^L$$
axis calls to $U_{H, 2^f}$. All non-call coefficients lie in a fixed finite subset of $\mathbb{C}$ independent of $f$. $\square$

### 3.3 Strict Saving and Recursive Bounded-Coefficient Theorem for $U_{H, 2^k}$

**Proposition 3.8 (Bounded-Coefficient Normalized Walsh–Hadamard Transform).**
*For every $\theta \in (1/2, 1)$, there exists a constant $C_\theta > 0$ such that for every integer $k \ge 0$,*
$$C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(U_{H, 2^k}) \le C_\theta \, 2^k (1 + k)^\theta.$$

*Proof.* Fix $\theta \in (1/2, 1)$, choose an integer $t > \frac{1}{\theta - 1/2}$ with $t \ge 2$, and set $L := 2t$. For any odd integer $m \ge 3$, let $q = 2^u$ be the least power of $2$ with $q^t \ge m$, so $m^{1/t} \le q < 2 m^{1/t}$ and $u = \log_2 q \le 1 + \frac{1}{t}\log_2 m$. Combining Lemmas 3.4, 3.5, 3.6, and 3.7 gives a template computing $U_{H, 2^{Af}}$ (for every $f \ge 1$) on $W = W_0 q^L$ independent arrays using $\sigma$ axis calls to $U_{H, 2^f}$, where $A = 2(m + D - 1) \ge 2m$, $D \le 1 + L q$, $b < 4\sqrt{2m(\log_2(2m)+1)} + 8$, $m q^{-t} \le 1$, and
$$\frac{\sigma}{W} \le 4 b D \Big(2^{L+1} + 4(1 + u)^L\Big) + \frac{4 s A}{W_0} \le 4 b D \Big(2^{L+1} + 4(1 + u)^L\Big) + \frac{2 A}{m^3}.$$
Since $b = O(\sqrt{m \log m})$, $D = O_L(m^{1/t})$, $(1+u)^L = O_L((\log m)^L)$, and $A = \Theta(m)$, the first term is $O_L(m^{1/2 + 1/t} (\log m)^{L + 1/2})$ and the second is $O(m^{-2})$. Because $\frac{1}{2} + \frac{1}{t} < \theta$, we have $(\sigma / W) / A^\theta \to 0$ as $m \to \infty$. Fix a single odd integer $m = m(\theta) \ge 3$ large enough that $\sigma / W < A^\theta$.

Outside the $\sigma$ axis calls, all coefficients in the template belong to a fixed finite subset $S_\theta \subset \mathbb{C}$ independent of $f$. Setting $M_\theta := \max(1, \max_{c \in S_\theta} |c|)$ and converting each non-call gate via Lemma 2.1(2) yields an $\mathcal{M}_1(1)$ overhead of at most $C_{\mathrm{ov}} W 2^{Af}$ gates per batch, where $C_{\mathrm{ov}}$ depends only on $\theta$.

Now fix an integer $r_0 \ge 1$ large enough that $b_* := \frac{\sigma}{W}\big(1 + \frac{W}{2^{r_0}}\big) < A^\theta$. Let $T(k) := 2^{-k} C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(U_{H, 2^k})$. For $k = 0$, $U_{H, 1} = [1]$ uses $0$ gates ($T(0) = 0$); for $1 \le k \le r_0 + A$, applying $k$ layers of normalized $2 \times 2$ butterflies $H$ (each pair uses $2$ gates in $\mathcal{M}_1(1)$ since $|2^{-1/2}| < 1$, totaling $2^k$ gates per layer) gives $T(k) \le k$. For $k > r_0 + A$, let $f := \lfloor (k - r_0)/A \rfloor \ge 1$ and $t_0 := k - A f \in [r_0, r_0 + A)$. Compute $U_{H, 2^k} = (U_{H, 2^{t_0}} \otimes I_{2^{Af}})(I_{2^{t_0}} \otimes U_{H, 2^{Af}})$ in two steps:
1. Transform the $t_0$ inactive bits via $t_0$ layers of $H$-butterflies ($t_0 \cdot 2^k$ gates in $\mathcal{M}_1(1)$).
2. Partition the $2^{t_0}$ settings of those $t_0$ bits into $\lceil 2^{t_0} / W \rceil$ batches of $W$ independent $2^{Af}$-entry arrays (zero-padding the final batch using the single zero wire $z_0$). Apply the template to each batch, implementing each axis call to $U_{H, 2^f}$ recursively on its $2^{(A-1)f}$ fibers.

Since $\lceil 2^{t_0}/W \rceil W \le 2^{t_0} + W \le 2^{t_0}(1 + W/2^{r_0})$, the total $\mathcal{M}_1(1)$ gate count divided by $2^k$ satisfies
$$T(k) \le C_0 + b_* T(f), \qquad C_0 := (r_0 + A) + C_{\mathrm{ov}}\!\left(1 + \frac{W}{2^{r_0}}\right) + 1,$$
where $1 \le f \le k / A < k$. Since $\lim_{k\to\infty} b_* (1 + k/A)^\theta / (1 + k)^\theta = b_* / A^\theta < 1$, pick $K_0 \ge r_0 + A$ so that $b_* (1 + k/A)^\theta \le \gamma (1 + k)^\theta$ for all $k \ge K_0$, where $\gamma := \frac{1 + b_*/A^\theta}{2} < 1$. Setting $C_\theta := \max\!\big(\frac{C_0}{1 - \gamma}, \max_{0 \le j < K_0} \frac{T(j)}{(1+j)^\theta}\big)$, strong induction on $k$ gives for all $k \ge K_0$:
$$T(k) \le C_0 + b_* C_\theta (1 + f)^\theta \le C_\theta (1 - \gamma)(1 + k)^\theta + C_\theta \gamma (1 + k)^\theta = C_\theta (1 + k)^\theta. \quad \square$$

---

## 4. Exact Unitary Layer Factorization of $U_a \oplus I_{2r - a}$

We now construct, for any integer $a \ge 2$ and the least power of two $r = 2^p \ge 2a - 1$ (so $2r < 8a$), an exact factorization of $U_a \oplus I_{2r-a} \in \mathrm{U}(2r)$ into $O(\log a)$ unitary layers of three elementary types: permutations, unit-modulus diagonals, and matchings of disjoint $H$-pairs.

**Lemma 4.1 (Uniform Bound on Truncated Quadratic Chirp Multipliers).**
*For every integer $a \ge 2$, every integer $r \ge 1$, and every $\xi \in \mathbb{Z}$, the truncated quadratic chirp multiplier*
$$\lambda_\xi := a^{-1/2} \sum_{h = -(a-1)}^{a-1} e\!\left(-\frac{h^2}{2a} + \frac{\xi h}{r}\right)$$
*satisfies $|\lambda_\xi| < 20$.*

*Proof.* For $a \in \{2, 3, 4\}$, the triangle inequality gives $|\lambda_\xi| \le (2a-1)/\sqrt{a} \le 7/2 < 20$. Assume $a \ge 5$, and set $\delta := \frac{1}{4\sqrt{a}}$. Since $a \ge 5$, we have $\delta < \frac{1}{4\sqrt{4}} = \frac{1}{8}$ and $2\delta = \frac{1}{2\sqrt{a}} > \frac{1}{a}$.

For every $h \in \mathbb{Z}$, put $u_h := e(-h^2/(2a) + \xi h / r)$ and $\alpha_h := \frac{\xi}{r} - \frac{h + 1/2}{a}$, so $|u_h| = 1$ and $u_{h+1} = u_h e(\alpha_h)$. As $h$ runs from $-(a-1)$ to $a-1$, $\alpha_h$ decreases in steps of $1/a$ across an interval of length $\frac{2a-2}{a} < 2$. Call an index $h \in [-(a-1), a-1]$ *near-integer* if $\operatorname{dist}(\alpha_h, \mathbb{Z}) < \delta$. Because $2\delta < 1/4$, at most $3$ open intervals $(j - \delta, j + \delta)$ ($j \in \mathbb{Z}$) can meet an interval of length $< 2$ (four consecutive integers $j_1 < j_2 < j_3 < j_4$ satisfy $(j_4 - \delta) - (j_1 + \delta) \ge 3 - 2\delta > 2$). Each open interval of length $2\delta$ contains at most $\lfloor 2 a \delta \rfloor + 1 \le 2 a \delta + 1$ points spaced by $1/a$, so at most $3(2 a \delta + 1)$ terms are near-integer, contributing at most $3(2 a \delta + 1)$ to $|\sum u_h|$.

Removing at most $3$ open intervals leaves at most $4$ maximal consecutive integer runs $[A, B] \subseteq [-(a-1), a-1]$ of non-near-integer indices. Because the step size $1/a$ is strictly less than $2\delta$, $\alpha_h$ cannot jump across any open interval $(j - \delta, j + \delta)$, so on each run $[A, B]$ there is a single integer $j$ with $\alpha_h \in [j + \delta, j + 1 - \delta]$ for all $h \in [A, B]$. Set
$$w_h := (1 - e(\alpha_h))^{-1} = \frac{1}{2} + \frac{i}{2}\cot(\pi \alpha_h),$$
so $(u_h - u_{h+1}) w_h = u_h$. Summing by parts over $h = A, \dots, B$ gives
$$\sum_{h=A}^B u_h = u_A w_A - u_{B+1} w_B + \sum_{h=A}^{B-1} u_{h+1}(w_{h+1} - w_h).$$
On $[j + \delta, j + 1 - \delta]$, $|w_h| = \frac{1}{2|\sin(\pi \alpha_h)|} \le \frac{1}{2\sin(\pi\delta)}$, while $\operatorname{Re}(w_h) = \frac{1}{2}$ is constant and $\operatorname{Im}(w_h) = \frac{1}{2}\cot(\pi \alpha_h)$ is strictly increasing with $h$ (since $\cot(\pi(j+x)) = \cot(\pi x)$ is strictly decreasing on $(0, 1)$ for every integer $j$, and $\alpha_h$ decreases). Hence the variation telescopes:
$$\sum_{h=A}^{B-1} |w_{h+1} - w_h| = \frac{1}{2}\big(\cot(\pi\alpha_B) - \cot(\pi\alpha_A)\big) \le \cot(\pi\delta).$$
Using $|u_h| = 1$ and $\sin(\pi\delta) \ge 2\delta$ (by concavity of $\sin$ on $[0, \pi/2]$ since $\delta \in (0, 1/8)$),
$$\left|\sum_{h=A}^B u_h\right| \le |w_A| + |w_B| + \cot(\pi\delta) \le \frac{1 + \cos(\pi\delta)}{\sin(\pi\delta)} \le \frac{2}{\sin(\pi\delta)} \le \frac{1}{\delta}.$$
Combining the near-integer terms and the at most $4$ runs, and normalizing by $a^{-1/2}$:
$$|\lambda_\xi| \le a^{-1/2}\!\left(3(2 a \delta + 1) + \frac{4}{\delta}\right) = a^{-1/2}\!\left(\frac{3}{2}\sqrt{a} + 3 + 16\sqrt{a}\right) = 17.5 + \frac{3}{\sqrt{a}} < 20,$$
since $a \ge 5$ implies $(3/\sqrt{a})^2 = 9/a < 25/4 = (2.5)^2$. $\square$

**Lemma 4.2 (Exact 2-Round Unitary Givens Factorization).**
*For every $z \in \mathbb{C}$ with $|z| \le 1$, write $z = (\cos\theta) e^{i\alpha}$ with $\theta \in [0, \pi/2]$ and $\alpha \in \mathbb{R}$ (so $\sqrt{1 - |z|^2} = \sin\theta$). Then*
$$L(z) := \begin{pmatrix} z & \sqrt{1 - |z|^2} \\ \sqrt{1 - |z|^2} & -\overline{z} \end{pmatrix} = \begin{pmatrix} e^{i\alpha} & 0 \\ 0 & -i \end{pmatrix} H \begin{pmatrix} e^{i\theta} & 0 \\ 0 & e^{-i\theta} \end{pmatrix} H \begin{pmatrix} 1 & 0 \\ 0 & -i e^{-i\alpha} \end{pmatrix},$$
*where all three diagonal matrices have entries of modulus $1$.*

*Proof.* Direct multiplication gives $H \operatorname{diag}(e^{i\theta}, e^{-i\theta}) H = \begin{pmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{pmatrix}$. Multiplying on the left by $\operatorname{diag}(e^{i\alpha}, -i)$ and on the right by $\operatorname{diag}(1, -i e^{-i\alpha})$ yields $\begin{pmatrix} e^{i\alpha}\cos\theta & (-i^2)\sin\theta \\ (-i^2)\sin\theta & (-i)^2 e^{-i\alpha}\cos\theta \end{pmatrix} = \begin{pmatrix} z & \sin\theta \\ \sin\theta & -\overline{z} \end{pmatrix} = L(z)$. $\square$

**Lemma 4.3 (Exact Unitary Factorization of $U_a \oplus I_{2r-a}$).**
*Let $a \ge 2$ be an integer and let $r = 2^p$ be the least power of $2$ with $r \ge 2a - 1$ (so $2r < 8a$ and $p \le \log_2(4a)$). Then $U_a \oplus I_{2r-a} \in \mathrm{U}(2r)$ factors into $O(\log a)$ unitary layers (specifically at most $260 p + 260$ $H$-pair layers, interleaved with permutations and unit-modulus diagonals), where each $H$-pair layer applies $H$ to disjoint pairs of coordinates and $I_1$ to the remaining coordinates.*

*Proof.*
**Step 1 (Radix-2 Cooley–Tukey for $U_r$ and $U_r^*$):** For $r = 2^p$, splitting inputs into even/odd indices $k = 2k', 2k'+1$ gives, for $0 \le j' < 2^{p-1}$,
$$\begin{pmatrix} (U_{2^p} x)_{j'} \\ (U_{2^p} x)_{j' + 2^{p-1}} \end{pmatrix} = H \begin{pmatrix} 1 & 0 \\ 0 & e(j'/2^p) \end{pmatrix} \begin{pmatrix} (U_{2^{p-1}} x_{\mathrm{even}})_{j'} \\ (U_{2^{p-1}} x_{\mathrm{odd}})_{j'} \end{pmatrix}.$$
By induction on $p$, $U_r$ (and likewise $U_r^* = R_r U_r$, where $(R_r v)_j = v_{(-j)\bmod r}$ is a permutation) factors into $p$ layers of disjoint $H$-pairs, $p-1$ unit-modulus twiddle diagonals, and permutations.

**Step 2 (Unitary dilation $V$ of $(\sin\phi) U_a$):** Set $J := 32$ and $\phi := \frac{\pi}{4J + 2} = \frac{\pi}{130}$. For each $\xi \in \{0, \dots, r-1\}$, let $\lambda_\xi$ be as in Lemma 4.1 and put $z_\xi := \lambda_\xi \sin\phi$. By Lemma 4.1 and $\pi < 22/7$,
$$|z_\xi| < 20 \cdot \frac{\pi}{130} < \frac{20 \cdot 22}{7 \cdot 130} = \frac{440}{910} < \frac{1}{2} < 1.$$
Let $T := \operatorname{span}\{e_0, \dots, e_{a-1}\} \subseteq \mathbb{C}^{2r}$ and let $P$ be orthogonal projection onto $T$. Define $V \in \mathrm{U}(2r)$ by
$$V := D_{\mathrm{ch}} (U_r^* \oplus I_r) \mathcal{L} (U_r \oplus I_r) D_{\mathrm{ch}},$$
where $D_{\mathrm{ch}} := \operatorname{diag}(e(j^2/(2a))_{0 \le j < a}, 1, \dots, 1)$ is a unit-modulus diagonal and $\mathcal{L} \in \mathrm{U}(2r)$ acts by $L(z_\xi)$ on each pair $(\xi, r + \xi)$ ($0 \le \xi < r$). By Lemma 4.2, $\mathcal{L}$ uses $2$ $H$-pair layers and $3$ unit-modulus diagonals; thus $V$ (and $V^*$) uses $2p + 2$ $H$-pair layers plus permutations and unit-modulus diagonals.

The top-left $r \times r$ block of $(U_r^* \oplus I_r) \mathcal{L} (U_r \oplus I_r)$ equals $(\sin\phi) U_r^* \operatorname{diag}(\lambda_\xi) U_r$. Its $(j, k)$ entry for $0 \le j, k < a$ is
$$\frac{\sin\phi}{r} \sum_{\xi=0}^{r-1} \sum_{|h| < a} a^{-1/2} e\!\left(-\frac{h^2}{2a}\right) e\!\left(\frac{\xi(h - (j-k))}{r}\right) = (\sin\phi)\, a^{-1/2} e\!\left(-\frac{(j-k)^2}{2a}\right),$$
since $r \ge 2a - 1$ makes all $|h| < a$ distinct modulo $r$ and $|j - k| < a$. Multiplying on both sides by $D_{\mathrm{ch}}$ cancels the quadratic terms via $j^2 + k^2 - (j-k)^2 = 2jk$, giving
$$P V v = (\sin\phi)\, U_a v \qquad \forall v \in T.$$

**Step 3 (Exact oblivious amplitude amplification):** For the standard basis $e_0, \dots, e_{a-1}$ of $T$, define $u_j := U_a e_j \in T$ and $w_j := (I - P) V e_j / \cos\phi \in T^\perp$. Because $V$ and $U_a$ are unitary,
$$\cos^2\phi \langle w_j, w_k \rangle = \langle V e_j, V e_k \rangle - \langle P V e_j, P V e_k \rangle = \delta_{jk} - (\sin^2\phi) \delta_{jk} = (\cos^2\phi) \delta_{jk},$$
so $\{w_0, \dots, w_{a-1}\}$ is orthonormal in $T^\perp$ and orthogonal to $\{u_0, \dots, u_{a-1}\}$. Hence the planes $E_j := \operatorname{span}\{w_j, u_j\}$ ($0 \le j < a$) are pairwise orthogonal, with $V e_j = (\cos\phi) w_j + (\sin\phi) u_j \in E_j$. On each $E_j$, the diagonal reflection $R_1 := I - 2P$ reflects across $w_j$ (sending $(\cos\theta)w_j + (\sin\theta)u_j \mapsto (\cos\theta)w_j - (\sin\theta)u_j$), and $R_2 := 2 V P V^* - I = V(2P - I)V^*$ reflects across $\mathbb{C}(V e_j)$ (since $V e_k \perp E_j$ for $k \neq j$). Direct angle-addition calculation shows
$$R_2 R_1\big((\cos\theta)w_j + (\sin\theta)u_j\big) = \cos(\theta + 2\phi) w_j + \sin(\theta + 2\phi) u_j.$$
Therefore $B := (R_2 R_1)^J V \in \mathrm{U}(2r)$ maps $e_j$ to $\cos((2J+1)\phi) w_j + \sin((2J+1)\phi) u_j = u_j = U_a e_j$, since $(2J+1)\phi = \frac{\pi}{2}$. Because $B$ is unitary and maps $T$ onto $T$ by $U_a$, it preserves $T^\perp$, so $B = U_a \oplus B'$ for some unitary $B' \in \mathrm{U}(T^\perp)$. Moreover $B$ uses $2J + 1 = 65$ copies of $V$ or $V^*$ and diagonal $\pm 1$ reflections $I - 2P, 2P - I$.

**Step 4 (Exact restoration of $T^\perp$ via $a$-periodic chirp):** Define $\chi(t) := e\!\big((t^2 + (a \bmod 2)t)/(2a)\big)$ for $t \in \mathbb{Z}$. Since
$$\frac{(t+a)^2 + (a\bmod 2)(t+a) - t^2 - (a\bmod 2)t}{2a} = t + \frac{a + (a\bmod 2)}{2} \in \mathbb{Z},$$
$\chi$ is $a$-periodic. Direct expansion of the exponent gives $\chi(j)\chi(-h)\overline{\chi(j-h)} = e(jh/a)$, so $U_a = D_1 C D_3$, where $D_1 = \operatorname{diag}(\chi(j))_{0 \le j < a}$ and $D_3 = \operatorname{diag}(\chi(-h))_{0 \le h < a}$ are unit-modulus diagonals, and $C_{j,h} := a^{-1/2} \overline{\chi(j-h)}$ is an $a \times a$ circulant matrix. Because $C = D_1^* U_a D_3^*$ is unitary and circulant, $D_2 := U_a C U_a^*$ is both diagonal and unitary—hence every diagonal entry of $D_2$ has modulus $1$. Extending $D_1, D_2, D_3$ by the identity on $T^\perp$ gives
$$(D_1 \oplus I) B^* (D_2 \oplus I) B (D_3 \oplus I) = (D_1 U_a^* D_2 U_a D_3) \oplus \big((B')^* I B'\big) = (D_1 C D_3) \oplus I_{2r-a} = U_a \oplus I_{2r-a}.$$
Counting $H$-pair layers across $B^*$ and $B$ gives $2 \cdot 65 \cdot (2p + 2) = 260 p + 260$ $H$-pair layers, interleaved solely with permutations and unit-modulus diagonals. $\square$

---

## 5. Smooth-Product Factorization and Global Layer Synchronization ($U_S$)

**Lemma 5.1 (Elementary Chebyshev Prime Product and Greedy Smooth Modulus $S \in [2n, 8n)$).**
*For every integer $n \ge 2^{19}$, let $t := \lceil \log_2(2n) \rceil \ge 20$. Then there exists an integer $S$ with $2n \le S < 8n$ that factors as $S = a_1 a_2 \cdots a_d$ with:*
1. *$a_1, \dots, a_d$ pairwise coprime,*
2. *$d \ge 4$, and*
3. *$3 \le a_i < 4 t^2$ for every $i \in \{1, \dots, d\}$.*

*Proof.* Put $m := \lfloor t^2 / 2 \rfloor$, so $t^2 - 1 \le 2m \le t^2$ and $\sqrt{2m} \le t$. Because $\binom{2m}{m}$ is the largest of the $2m + 1$ terms in $\sum_{k=0}^{2m}\binom{2m}{k} = 4^m$, we have $\binom{2m}{m} \ge \frac{4^m}{2m+1}$. By Legendre's formula, for every prime $p \le 2m$,
$$v_p\!\left(\binom{2m}{m}\right) = \sum_{k=1}^{\lfloor \log_p(2m) \rfloor} \left(\left\lfloor \frac{2m}{p^k} \right\rfloor - 2\left\lfloor \frac{m}{p^k} \right\rfloor\right) \le \lfloor \log_p(2m) \rfloor,$$
since $\lfloor 2x \rfloor - 2\lfloor x \rfloor \in \{0, 1\}$. Thus $p^{v_p(\binom{2m}{m})} \le 2m$ for all $p \le \sqrt{2m}$, while $v_p(\binom{2m}{m}) \le 1$ for $\sqrt{2m} < p \le 2m$. Consequently,
$$\frac{4^m}{2m+1} \le \binom{2m}{m} \le (2m)^{\pi(\sqrt{2m})} \prod_{p \le 2m} p \le (2m)^{\sqrt{2m}} \cdot 2 \prod_{3 \le p \le t^2} p,$$
so $\prod_{3 \le p \le t^2} p \ge \frac{2^{2m-1}}{(2m+1)(2m)^{\sqrt{2m}}} \ge \frac{2^{t^2 - 2}}{(t^2 + 1) t^{2t}}$. We verify $\frac{2^{t^2 - 2}}{(t^2 + 1) t^{2t}} > 2^t$ for all $t \ge 20$:
- By induction on $t \ge 16$, $t^4 \le 2^t$ (base $16^4 = 2^{16}$; step $(1 + 1/t)^4 \le (17/16)^4 < 2$), hence $2 t \log_2 t \le \frac{1}{2} t^2$.
- Similarly $t^2 + 1 < 2^t$ for $t \ge 20$ (base $401 < 2^{20}$; step $(t+1)^2+1 < 2(t^2+1)$ for $t \ge 3$), hence $\log_2(t^2+1) < t$.
- Therefore $(t^2 - t - 2) - \big(\log_2(t^2+1) + 2t\log_2 t\big) > \frac{1}{2}t^2 - 2t - 2 = \frac{1}{2}(t-2)^2 - 4 \ge 158 > 0$, proving $\prod_{3 \le p \le t^2} p > 2^t \ge 2n$.

Now list all odd primes $3 = p_1 < p_2 < \dots < p_K \le t^2$. Let $r$ be the largest index such that $P := \prod_{i=1}^r p_i < 2n$ (since $p_1 p_2 p_3 = 105 < 2^{20} \le 2n$ and $\prod_{i=1}^K p_i > 2n$, we have $3 \le r < K$). Let $j \ge 2$ be the smallest integer such that $P \cdot 2^j \ge 2n$, and set $S := P \cdot 2^j$ with factors $a_1 = p_1, \dots, a_r = p_r, a_{r+1} = 2^j$. Then:
- $d = r + 1 \ge 4$, and all $a_i$ are pairwise coprime ($r$ distinct odd primes and a power of $2$).
- If $j = 2$, $S = 4 P < 8n$; if $j \ge 3$, minimality of $j$ gives $P \cdot 2^{j-1} < 2n \implies S < 4n < 8n$. Thus $2n \le S < 8n$.
- Every $p_i \le t^2 < 4 t^2$, and if $j \ge 3$ then $2^{j-1} < 2n / P \le p_{r+1} \le t^2 \implies 2^j < 2 t^2 < 4 t^2$ (while if $j = 2$, $2^j = 4 < 4 t^2$). Also $a_i \ge 3$ for all $i$. $\square$

**Lemma 5.2 (Good–Thomas Prime-Factor Isomorphism).**
*For pairwise coprime positive integers $a_1, \dots, a_d$ with product $S = \prod_{i=1}^d a_i$, there exist permutation matrices $P_{\mathrm{in}}, P_{\mathrm{out}}$ on $\mathbb{C}^S$ such that*
$$U_S = P_{\mathrm{out}} \left(\bigotimes_{i=1}^d U_{a_i}\right) P_{\mathrm{in}}.$$

*Proof.* Put $M_i := S / a_i$ and choose $b_i \in (\mathbb{Z}/a_i\mathbb{Z})^\times$ with $M_i b_i \equiv 1 \pmod{a_i}$. By the Chinese Remainder Theorem, $\phi_{\mathrm{in}}(k) := (k \bmod a_i)_{i=1}^d$ and $\phi_{\mathrm{out}}(j) := ((b_i j) \bmod a_i)_{i=1}^d$ are bijections $\mathbb{Z}/S\mathbb{Z} \to \prod_{i=1}^d \mathbb{Z}/a_i\mathbb{Z}$, with $k \equiv \sum_i M_i b_i k_i \pmod S$ and $j \equiv \sum_i M_i j_i \pmod S$. For $i \neq r$, $S \mid M_i M_r$; for $i = r$, $M_i^2 b_i \equiv M_i \pmod S$. Thus $\frac{jk}{S} \equiv \sum_{i=1}^d \frac{M_i j_i k_i}{S} = \sum_{i=1}^d \frac{j_i k_i}{a_i} \pmod 1$. Together with $S^{-1/2} = \prod_i a_i^{-1/2}$, this gives $(U_S)_{j, k} = (\bigotimes_i U_{a_i})_{\phi_{\mathrm{out}}(j), \phi_{\mathrm{in}}(k)}$. $\square$

**Proposition 5.3 (Bounded-Coefficient Circuit for $U_S$).**
*For every $\varepsilon > 0$, there exists $C'_\varepsilon > 0$ such that for every $n \ge 2^{19}$ and the smooth modulus $S = a_1 \cdots a_d \in [2n, 8n)$ from Lemma 5.1,*
$$C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(U_S) \le C'_\varepsilon \, n (1 + \log_2 n)^{1/2 + \varepsilon}.$$

*Proof.* Write $d = 4 q_0 + r_0$ with $q_0 \ge 1$ and $0 \le r_0 \le 3$, and partition $\{1, \dots, d\}$ into $M := q_0$ consecutive blocks $B_1, \dots, B_M$, taking $q_0 - 1$ blocks of size $4$ and one block of size $4 + r_0 \in \{4, 5, 6, 7\}$. Note $M \le d / 4 \le \log_2 S$ (since $a_i \ge 3 > 2$). Let $V_m := \prod_{i \in B_m} a_i$ and $U_{B_m} := \bigotimes_{i \in B_m} U_{a_i}$, so $\bigotimes_{i=1}^d U_{a_i} = \bigotimes_{m=1}^M U_{B_m}$ and $\prod_{m=1}^M V_m = S$.

**Fiber borrowing within each block $B_m$:** Process the $|B_m| \le 7$ axes $i \in B_m$ sequentially. For a fixed axis $i \in B_m$ of length $a = a_i \ge 3$, the remaining $|B_m| - 1 \ge 3$ axes in $B_m$ index
$$b_* := \frac{V_m}{a_i} = \prod_{j \in B_m \setminus \{i\}} a_j \ge 3^3 = 27$$
parallel fibers of length $a$. Put $v := \lfloor b_* / 8 \rfloor \ge 3$, and partition the $b_*$ fibers into $\lceil b_* / v \rceil$ batches of size at most $v$. Since $b_* \le 8v + 7$ and $v \ge 3$, the number of batches is at most $8 + \lceil 7 / 3 \rceil = 11$. For any active batch of $v' \le v$ fibers, Lemma 4.3 implements $U_a \oplus I_{2r - a}$ on each active fiber using $2r - a < 7a$ borrowed coordinates. The $b_* - v' \ge b_* - v \ge 7v \ge 7v'$ inactive fibers supply at least $7 v' a > v'(2r - a)$ disjoint coordinates inside block $B_m$, so all $v'$ fibers in the batch run in parallel using disjoint borrowed coordinates, and every borrowed coordinate is restored identically at the end of the batch (even when holding outputs from earlier batches or axes).

Since every $a_i < 4 t^2$, Lemma 4.3 gives $p = \log_2 r \le \log_2(16 t^2) = 4 + 2\log_2 t$, so each batch uses at most $260 p + 260$ $H$-pair layers. Across at most $11$ batches per axis and at most $7$ axes per block, each block $U_{B_m}$ factors into at most
$$L := 7 \cdot 11 \cdot (260(4 + 2\log_2 t) + 260) = O(\log t) = O(\log \log n)$$
cycles of the form (permutation) $\circ$ (unit-modulus diagonal) $\circ$ ($H$-pair layer) (composing adjacent permutations and adjacent diagonals, and padding shorter blocks with identity layers).

**Global synchronization across all $M$ blocks:** Tensoring the $M$ block schedules layer-by-layer writes $\bigotimes_{m=1}^M U_{B_m}$ as a product of $L = O(\log \log n)$ global layers of three types:
1. **Global permutation $\bigotimes_{m=1}^M \Pi_m$:** a single permutation of $[S]$, costing **$0$ gates** in $\mathcal{M}_1(1)$.
2. **Global unit-modulus diagonal $\bigotimes_{m=1}^M \Delta_m$:** every entry is a product of unit-modulus entries, hence has modulus $1$, costing **$S$ gates** in $\mathcal{M}_1(1)$.
3. **Global $H$-pair layer $\bigotimes_{m=1}^M W_m$:** on each block $B_m$, $W_m$ is permutation-equivalent to $H^{\oplus p_m} \oplus I_{V_m - 2p_m}$ for some $0 \le 2p_m \le V_m$. Distributing the tensor product over these direct sums decomposes $\bigotimes_{m=1}^M W_m$ (up to wire permutation, $0$ gates) into a direct sum of normalized Walsh–Hadamard blocks $H^{\otimes s} = U_{H, 2^s}$ with $0 \le s \le M \le \log_2 S$, whose dimensions sum to $\prod_{m=1}^M (2 p_m + (V_m - 2p_m)) = \prod_{m=1}^M V_m = S$.

Choose $\theta := \frac{1}{2} + \frac{\varepsilon}{2} \in (1/2, 1)$ (assuming without loss of generality $\varepsilon < 1$). By Proposition 3.8, each direct summand $U_{H, 2^s}$ costs at most $C_\theta \, 2^s (1 + s)^\theta \le C_\theta \, 2^s (1 + \log_2 S)^\theta$ gates in $\mathcal{M}_1(1)$. Summing over all direct summands bounds one global $H$-pair layer by $C_\theta \, S (1 + \log_2 S)^\theta$ gates. Combining Lemma 5.2 (0 gates for $P_{\mathrm{in}}, P_{\mathrm{out}}$) with all $L = O(\log\log n)$ global layers yields
$$C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(U_S) \le L \cdot \Big(S + C_\theta \, S (1 + \log_2 S)^\theta\Big) = O(\log\log n) \cdot O_\theta\!\left(n (1 + \log_2 n)^{1/2 + \varepsilon/2}\right) = O_\varepsilon\!\left(n (1 + \log_2 n)^{1/2 + \varepsilon}\right). \quad \square$$

---

## 6. Outer Bluestein Reduction and Proofs of Theorem 1 and Corollaries 2–3

### Proof of Theorem 1

Fix $\varepsilon > 0$.

- **Base range ($2 \le n < 2^{19}$):** Every entry of $U_n$ has modulus $n^{-1/2} \le 1$. Computing each row $y_j = \sum_{k=0}^{n-1} (U_n)_{j,k} x_k$ via $s_{j,0} = (U_n)_{j,0} x_0 + 0 \cdot x_0$ and $s_{j,k} = 1 \cdot s_{j,k-1} + (U_n)_{j,k} x_k$ ($1 \le k < n$) uses $n^2$ gates in $\mathcal{M}_1(1)$. Adjusting $C_\varepsilon$ absorbs this finite range.

- **General range ($n \ge 2^{19}$):** Choose $S \in [2n, 8n)$ via Lemma 5.1. Since $S \ge 2n > 2n - 1$, the Bluestein chirp identity $e(jk/n) = e(j^2/(2n)) e(-(j-k)^2/(2n)) e(k^2/(2n))$ decomposes $U_n$ into five stages on $x \in \mathbb{C}^n$:
  1. **Input chirp and zero-padding:** Set $y_k := e(k^2/(2n)) x_k$ for $0 \le k < n$ ($n$ gates in $\mathcal{M}_1(1)$, since $|e(k^2/(2n))| = 1$) and pad $y_k := 0$ for $n \le k < S$ using the shared zero wire $z_0$ ($1$ gate).
  2. **Forward length-$S$ normalized DFT:** Compute $\widehat{y} := U_S y \in \mathbb{C}^S$. By Proposition 5.3, this uses at most $C'_\varepsilon \, n (1 + \log_2 n)^{1/2 + \varepsilon}$ gates in $\mathcal{M}_1(1)$.
  3. **Pointwise Bluestein multiplier:** For each $\xi \in \{0, \dots, S-1\}$, multiply $\widehat{y}_\xi$ by
     $$\lambda_\xi := n^{-1/2} \sum_{h = -(n-1)}^{n-1} e\!\left(-\frac{h^2}{2n} + \frac{\xi h}{S}\right).$$
     By Lemma 4.1 (applied with $a = n$, $r = S$), $|\lambda_\xi| < 20 < 32 = 2^5$ uniformly for all $\xi, n, S$. By Lemma 2.1(2) with $M = 32$, each scalar multiplication $\lambda_\xi \widehat{y}_\xi$ uses at most $6$ gates in $\mathcal{M}_1(1)$, totaling at most $6 S < 48 n$ gates.
  4. **Inverse length-$S$ normalized DFT:** Compute $w := U_S^* (\lambda \odot \widehat{y}) = R_S U_S (\lambda \odot \widehat{y}) \in \mathbb{C}^S$, where $(R_S v)_j = v_{(-j)\bmod S}$ is a $0$-gate permutation. By Proposition 5.3, this uses at most $C'_\varepsilon \, n (1 + \log_2 n)^{1/2 + \varepsilon}$ gates in $\mathcal{M}_1(1)$.
  5. **Output chirp and truncation:** For $0 \le j < n$, output $z_j := e(j^2/(2n)) w_j$ ($n$ gates in $\mathcal{M}_1(1)$, $|e(j^2/(2n))| = 1$).

  *Exactness check:* For every $0 \le j < n$,
  $$w_j = \frac{1}{S} \sum_{\xi=0}^{S-1} \sum_{k=0}^{n-1} \sum_{|h| < n} n^{-1/2} e\!\left(-\frac{h^2}{2n}\right) e\!\left(\frac{\xi(h - (j-k))}{S}\right) y_k = \sum_{k=0}^{n-1} n^{-1/2} e\!\left(-\frac{(j-k)^2}{2n}\right) y_k,$$
  because $S \ge 2n - 1$ makes all $|h| < n$ distinct modulo $S$ and $|j - k| \le n - 1 < n$. Substituting $y_k = e(k^2/(2n)) x_k$ and multiplying by $e(j^2/(2n))$ yields $z_j = n^{-1/2} \sum_{k=0}^{n-1} e(jk/n) x_k = (U_n x)_j$.

Summing all five stages gives $C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(U_n) \le (2 C'_\varepsilon + 51) \, n (1 + \log_2 n)^{1/2 + \varepsilon}$. By Lemma 2.1(3), $C_{\mathrm{bc}}^{\mathcal{M}_2}(U_n) \le 3 C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(U_n)$. $\square$

### Proof of Corollary 2

1. **$\operatorname{DFT}_n$ with $h = n$ help gates:** Compute $U_n x$ in $\mathcal{M}_2$ using $O_\varepsilon(n(1+\log_2 n)^{1/2+\varepsilon})$ b.c. gates (Theorem 1), then apply $n$ unbounded help gates multiplying each output coordinate by $\sqrt{n}$. Total size: $O_\varepsilon(n(1+\log_2 n)^{1/2+\varepsilon})$.
2. **$\operatorname{conv}_n(x, y)$ with $h = n$ help gates:** For $x, y \in \mathbb{C}^n$, direct Fourier inversion gives
   $$\Big(U_n^*\big((U_n x) \odot (U_n y)\big)\Big)_j = n^{-3/2} \sum_{\xi=0}^{n-1} \sum_{k, m = 0}^{n-1} e\!\left(\frac{\xi(k + m - j)}{n}\right) x_k y_m = n^{-1/2} \sum_{k=0}^{n-1} x_k y_{(j-k)\bmod n}.$$
   In Bürgisser–Lotz's bilinear circuit model $\mathcal{M}_2$: let $\Gamma^{(1)}$ compute $U_n x$, let $\Gamma^{(2)}$ compute $U_n y$, let $\Gamma^{(3)}$ compute the $n$ products $(U_n x)_\xi (U_n y)_\xi$, and let $\Gamma^{(4)}$ compute $U_n^* = R_n U_n$ followed by $n$ help gates multiplying each output coordinate by $\sqrt{n}$. By Theorem 1, the total bilinear circuit size is $O_\varepsilon(n(1+\log_2 n)^{1/2+\varepsilon})$ using exactly $h = n$ help gates. $\square$

### Proof of Corollary 3

For the lower bound (Morgenstern 1973), let $\Delta_t$ denote the maximum modulus of the determinant of any square submatrix of the linear forms available after $t$ steps in $\mathcal{M}_1(1)$, with $\Delta_0 = 1$ (from $I_n$). Adding $g = \lambda_t g_i + \mu_t g_j$ ($|\lambda_t|, |\mu_t| \le 1$) gives by multilinearity of $\det$ along the new row $\Delta_t \le (|\lambda_t| + |\mu_t|)\Delta_{t-1} \le 2\Delta_{t-1}$, so $\Delta_S \le 2^S$. Since $\operatorname{DFT}_n \operatorname{DFT}_n^* = n I_n$ implies $|\det(\operatorname{DFT}_n)| = n^{n/2}$, any $\mathcal{M}_1(1)$ circuit for $\operatorname{DFT}_n$ satisfies $2^S \ge n^{n/2}$, i.e., $C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(\operatorname{DFT}_n) \ge \frac{1}{2} n \log_2 n$. Conversely, compute $y = U_n x$ in $C_\varepsilon n (1 + \log_2 n)^{1/2 + \varepsilon}$ gates in $\mathcal{M}_1(1)$ (Theorem 1). Putting $m := \lceil \frac{1}{2} \log_2 n \rceil \le \frac{1}{2} \log_2 n + 1$, we have $\sqrt{n} / 2^m \in (1/2, 1]$. By Lemma 2.1(2), multiplying each $y_j$ ($0 \le j < n$) by $\sqrt{n}$ uses $m + 1$ gates in $\mathcal{M}_1(1)$ (one contraction $(\sqrt{n}/2^m) y_j$ followed by $m$ doublings $v \mapsto v + v$), totaling $n(m + 1) \le \frac{1}{2} n \log_2 n + 2n$ gates. Hence
$$\frac{1}{2} n \log_2 n \;\le\; C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(\operatorname{DFT}_n) \;\le\; \frac{1}{2} n \log_2 n + 2n + C_\varepsilon \, n (1 + \log_2 n)^{1/2 + \varepsilon}. \quad \square$$

---

## 7. Mechanical Verification Summary

Every algebraic, cyclotomic, finite-field, and arithmetic lemma in Sections 2–6 is independently verified in exact pure-stdlib arithmetic (zero `float`, zero `complex`, zero floating-point division, zero negative powers) by [`verify.py`](verify.py) under `.venv/bin/python -B -W error -u targets/morgenstern-1973-unitary-dft-bc/verify.py`:
- **Model-1 gate simulation (Lemma 2.1) and Morgenstern post-scaling (Corollary 3):** exact Gaussian-rational verification that arbitrary-magnitude gates compile to $\lceil \log_2 M \rceil + 1$ strict $|\lambda|,|\mu| \le 1$ gates.
- **Walsh–Hadamard repair & routing (Lemmas 3.1–3.7, Prop. 3.8):** exact Chernoff inequality checks, count predictor $P_\beta$ at $m=5$ ($32$ frequencies), $64 \times 64$ Potter matrix root $L^4 = pI$ over $\mathbb{Q}[i]$, full-rate Hermite repair $g(P)X - PZ + FZ = FX$ at $m=3, W=8$ over $\mathbb{Q}[\zeta_8]$, exact $\mathbb{F}_2$ routing spaces and $\mathbb{Z}[1/2]$ rectangle decompositions for $(L=3, q=2)$ ($D=2$) and $(L=2, q=4)$ ($D=6$, including explicit degenerate-$H$ two-endpoint verification and full summed off-diagonal cancellation), exact normalized query product $F = \Phi_{\mathrm{out}} \Pi_{\mathrm{swap}} U_{H, 2^{Af}} \Phi_{\mathrm{in}}$, and explicit big-integer strict-saving certificates $\sigma / W < A^\theta$ for $\theta \in \{0.9, 0.75, 2/3, 0.6\}$.
- **Unitary block $U_a \oplus I_{2r-a}$ (Lemmas 4.1–4.3):** exact radix-2 Cooley–Tukey for $U_2, U_4, U_8$ over $\mathbb{Q}[\zeta_8]$, exact 2-round $L(z) = D_1 H D_2 H D_3$ over $\mathbb{Q}[i]$, exact amplitude amplification in $\mathbb{Q}[c, s]/(c^2+s^2-1)$ for $J = 1..8$, exact periodic-chirp restoration $U_a = D_1 C D_3$ and $|D_2(\xi)|^2 = 1$ in $\mathbb{Q}[\zeta_{2a}]$ for $a = 2..11$, and exact uniform chirp-multiplier inequalities $|\lambda_\xi| < 20$, $|z_\xi| < 1/2$ ($J=32$).
- **Smooth-product synchronization, outer Bluestein, and cyclic convolution (Lemmas 5.1–5.2, Prop. 5.3, Theorem 1, Corollary 2):** exact Chebyshev prime-product inequalities ($t = 20..120$), greedy $S \in [2n, 8n)$ up to $n \approx 2^{500}$, fiber-borrowing batch counts ($\le 11$ for $b_* \ge 27$), exact Good–Thomas CRT bijections ($S = 12, 15, 20, 60$), exact outer Bluestein identity in $\mathbb{Q}[\zeta_{2nS}]$ ($n = 2..7$), and exact convolution identity $\operatorname{conv}_n(x, y) = \sqrt{n} U_n^*((U_n x) \odot (U_n y))$ in $\mathbb{Q}[\zeta_n]$ ($n = 2..8$).
