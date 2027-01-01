# Proof — `yedidia-0910.4664-kernels-3regular`

- **Status:** Complete rigorous proof of the random simple 3-regular graph conjecture of Adam B. Yedidia (`arXiv:0910.4664v1`, Abstract & §4, lines 185–196, 334–336, 353–357, 371–372), with all algebraic identities verified symbolically over $\mathbb{Q}(t)$ and all spectral/Hessian/Laplace/global-4D-inequality steps rigorously certified in [verify.py](verify.py) + [verify_bnb.cpp](verify_bnb.cpp) (`ALL_CERTIFICATIONS_PASSED`, `RC=0`).
- **Note on prior refutation of literal wording:** As recorded in the target's prior probe notes, the literal reading for *all* 3-regular graphs is false (disjoint $K_4$'s give $2^{n/2}$, and connected diamond rings give $\Theta(\lambda^{n/4})$ with $\lambda^{1/4} > (16/5)^{1/4} > 1.337$). Below we prove the intended statement for uniform random simple 3-regular graphs $\mathcal{G}_{n,3}$ ($n$ even, $n \to \infty$).
- **Note on `O_p(1)` vs `L^2` fluctuations:** Yedidia (§4, L371–372) conjectures *"the fluctuations in the logarithm of the number of kernels in 3-regular $n$-graphs will only be $O(1)$ as $n$ grows large"*, operationalized via Chandrasekaran et al.'s Theorem 11 (L185–196) and §4.2 (L353–357) as a quantile bound $|\ln Z - n\ln y| \le f(\varepsilon)$ with probability $1 - \varepsilon$ independent of $n$. Our theorem establishes convergence in distribution $\ln Z(G_n) - n \ln y \xrightarrow{d} \ln c_{\mathrm{simple}} + \ln W_{\mathrm{simple}}$ with $W_{\mathrm{simple}} \in (0, \infty)$ a.s., which rigorously yields **$O_p(1)$ tightness** (and hence a uniform $f(\varepsilon)$ for all even $n \ge 4$). Proving finite $L^2$ variance $\mathbb{E}[(\ln Z - n \ln y)^2] = O(1)$ would additionally require a lower-tail bound $\mathbb{P}(Z \le e^{-t} y^n) = O(t^{-3})$ for $t \in [1, n]$.
- **Literature check:** Additional checks for `"maximal independent sets"` and `"independent dominating sets"` on random cubic / 3-regular graphs (Duckworth–Wormald 2002 bound minimum size $\gamma_i(G) \in [0.2641n, 0.27942n]$; Ding–Sly–Sun 2016 study maximum size $\alpha(G)$) found no prior proof of the exact total-count constant $y \approx 1.29910053$ or small-subgraph conditioning limit law for kernels in $\mathcal{G}_{n,3}$.

---

## Theorem

Let $G_n \sim \mathcal{G}_{n,3}$ be a uniformly random simple 3-regular graph on $n$ vertices ($n$ even), and let $Z(G_n)$ denote its number of kernels (maximal independent sets, equivalently independent dominating sets). Let $t^* \in (0, 1)$ be the unique positive real root of the degree-7 polynomial
$$P(t) = t^4 (t + 2)^3 - (t + 1)^4 = t^7 + 6t^6 + 12t^5 + 7t^4 - 4t^3 - 6t^2 - 4t - 1,$$
and set
$$\alpha^* = \frac{(1 + t^*)^2}{2(t^*)^2 + 5t^* + 4}, \qquad y = \frac{(1 + t^*)^2}{t^* \sqrt{2(t^*)^2 + 5t^* + 4}}.$$
Numerically (certified to 50 digits by `mpmath.iv`):
- $t^* = 0.84139075573529646749\dots$,
- $\alpha^* = 0.35236200875417148843\dots$,
- $y = 1.29910053302669580152\dots$ (matching Yedidia's conjectured $1.299$).

For each integer $k \ge 1$, let $\lambda_k = \frac{2^k}{2k}$ and define $\delta_k = \mu_2^k + \mu_3^k$, where $\mu_2, \mu_3 \in \mathbb{C} \setminus \mathbb{R}$ are the complex conjugate roots of
$$\mu^2 + \frac{t^* + 1}{t^* + 2}\,\mu + \frac{1}{(1 + t^*)(t^* + 2)} = 0.$$
Then $|\mu_2| = |\mu_3| = \big((1 + t^*)(t^* + 2)\big)^{-1/2} \approx 0.43718 < 1/\sqrt{2}$, so $|\delta_k| \le 2 |\mu_2|^k < 0.168 < 1$ (hence $1 + \delta_k > 0$) for all $k \ge 3$, and $\sum_{k=1}^\infty \lambda_k \delta_k^2 < \infty$. Moreover:
1. **(Asymptotic mean)** In the configuration model $\mathbb{G}_{n,3}$, $\mathbb{E}[Z] \sim c_1 y^n$ with $c_1 \approx 0.57160319020445$, and in the simple graph model $\mathcal{G}_{n,3}$,
   $$\mathbb{E}_{G_n \sim \mathcal{G}_{n,3}}[Z(G_n)] \sim c_{\mathrm{simple}}\, y^n, \qquad c_{\mathrm{simple}} = c_1 e^{-\delta_1 - \delta_2} \approx 1.05234709019692.$$
2. **(Limiting distribution and $O_p(1)$ log-fluctuations)** As even $n \to \infty$,
   $$\frac{Z(G_n)}{c_{\mathrm{simple}}\, y^n} \xrightarrow{d} W_{\mathrm{simple}} := \prod_{k=3}^\infty (1 + \delta_k)^{Z_k} e^{-\lambda_k \delta_k},$$
   where $Z_k \sim \mathrm{Poisson}(\lambda_k)$ are mutually independent. The infinite product converges a.s. and in $L^2$ to a strictly positive finite random variable $W_{\mathrm{simple}} \in (0, \infty)$ a.s., so
   $$\ln Z(G_n) - n \ln y \xrightarrow{d} \ln c_{\mathrm{simple}} + \ln W_{\mathrm{simple}} = O_p(1),$$
   with asymptotic log-variance $\mathrm{Var}(\ln W_{\mathrm{simple}}) = \sum_{k=3}^\infty \lambda_k (\ln(1 + \delta_k))^2 \approx 0.025656655$ ($\mathrm{std} \approx 0.160177$).

---

## Proof

We work in the configuration model $\mathbb{G}_{n,3}$ ($n$ even): $n$ labeled vertices each carry $3$ labeled half-edges, paired uniformly at random among the $(3n-1)!!$ perfect matchings. Let $X_k$ ($k \ge 1$) be the number of $k$-cycles ($X_1$ = self-loops, $X_2$ = unordered pairs of parallel edges, $X_k$ = simple $k$-cycles for $k \ge 3$). The event $\{X_1 = X_2 = 0\}$ produces a uniformly random simple 3-regular graph $\mathcal{G}_{n,3}$. We apply **Janson's small-subgraph conditioning theorem** (S. Janson, *Random regular graphs: asymptotic distributions and contiguity*, *Combin. Probab. Comput.* **4**(4):369–405, 1995, `doi:10.1017/S0963548300001735`, Theorem 1; see also Wormald 1999, §4).

### Step 1: Exact First Moment $\mathbb{E}[Z] \sim c_1 y^n$

On a configuration pairing in $\mathbb{G}_{n,3}$ (which may contain self-loops), define $Z$ as the number of **independent dominating sets** — vertex subsets $I \subseteq V$ satisfying (i) no edge lies inside $I$ (in particular no self-loop at any vertex of $I$), so all $3k$ half-edges of $I$ pair with $3k$ half-edges of $O := V \setminus I$; (ii) every vertex in $O$ receives $r \in \{1, 2, 3\}$ half-edges from $I$; and (iii) the remaining $3n - 6k$ half-edges of $O$ pair arbitrarily among themselves (self-loops and parallel edges inside $O$ are allowed). On every simple graph $\{X_1 = X_2 = 0\}$, independent dominating sets coincide identically with kernels. Summing over $k$ gives the exact identity
$$\mathbb{E}[Z] = \sum_{k = \lceil n/4 \rceil}^{n/2} w_n(k), \qquad w_n(k) = \binom{n}{k} \frac{(3k)!\,(3n - 6k - 1)!!}{(3n - 1)!!}\,[x^{3k}] P_1(x)^{n-k},$$
where $P_1(x) = (1 + x)^3 - 1 = x(3 + 3x + x^2)$ (checked brute-force against all `15` pairings in $\mathbb{G}_{2,3}$ and all `10,395` pairings in $\mathbb{G}_{4,3}$ in `verify.py`).

Setting $\alpha = k/n$ and introducing $t > 0$, the exponential rate of $w_n(k)$ is $\phi_1(\alpha) = \inf_{t > 0} \Phi_1(\alpha, t)$, where
$$\Phi_1(\alpha, t) = -\alpha \ln \alpha - (1-\alpha)\ln(1-\alpha) + 3\alpha \ln(3\alpha) + \Big(\tfrac{3}{2} - 3\alpha\Big)\ln(3 - 6\alpha) - \tfrac{3}{2}\ln 3 + (1-\alpha)\ln P_1(t) - 3\alpha \ln t.$$
(Here Stirling's formula cancels all $-1$ terms via $3\alpha + (\frac{3}{2} - 3\alpha) - \frac{3}{2} = 0$.) The stationarity conditions $\partial_t \Phi_1 = 0$ and $\partial_\alpha \Phi_1 = 0$ are:
1. $3\alpha = (1 - \alpha)\frac{3t(1+t)^2}{P_1(t)} = (1 - \alpha)\frac{3(1+t)^2}{t^2 + 3t + 3}$, which solves linearly for $\alpha$ as
   $$\alpha(t) = \frac{(1 + t)^2}{2t^2 + 5t + 4}, \qquad 1 - \alpha(t) = \frac{t^2 + 3t + 3}{2t^2 + 5t + 4}, \qquad 1 - 2\alpha(t) = \frac{t + 2}{2t^2 + 5t + 4}.$$
2. $\dfrac{(1 - \alpha)\alpha^2}{(1 - 2\alpha)^3 t^3 P_1(t)} = 1$.

Substituting (1) into (2), the factors $(2t^2 + 5t + 4)^3$ and $(t^2 + 3t + 3)$ cancel identically, yielding $(1 + t)^4 = t^4(t + 2)^3$, i.e., $P(t) = 0$. The coefficients of $P(t)$ have sign pattern $(+,+,+,+,-,-,-,-)$ (one sign change), so by Descartes' rule of signs $P$ has a **unique** positive root $t^*$, with $t^* \in (0, 1)$ since $P(0) = -1 < 0 < 11 = P(1)$. Plugging (2) into $\Phi_1(\alpha^*, t^*)$ simplifies the growth base directly to
$$y = e^{\Phi_1(\alpha^*, t^*)} = \frac{P_1(t^*)}{1 - \alpha^*}(1 - 2\alpha^*)^{3/2} = \frac{t^*(t^* + 2)^{3/2}}{(2(t^*)^2 + 5t^* + 4)^{1/2}} = \frac{(1 + t^*)^2}{t^*\sqrt{2(t^*)^2 + 5t^* + 4}}.$$

*Uniqueness of the global maximum of $\phi_1$ on $[1/4, 1/2]$:* The mapping $t \mapsto \alpha(t)$ is strictly increasing from $\alpha(0) = 1/4$ to $\alpha(\infty) = 1/2$, because
$$\alpha'(t) = \frac{(1+t)(t+3)}{(2t^2 + 5t + 4)^2} > 0 \qquad (t > 0).$$
By the envelope theorem, $\frac{d}{d\alpha} \phi_1(\alpha(t)) = \ln\frac{(1-\alpha)\alpha^2}{(1-2\alpha)^3 t^3 P_1(t)} = \ln\frac{(1+t)^4}{t^4(t+2)^3}$. Since
$$\frac{d}{dt}\ln\frac{(1+t)^4}{t^4(t+2)^3} = \frac{4}{1+t} - \frac{4}{t} - \frac{3}{t+2} = -\frac{4}{t(t+1)} - \frac{3}{t+2} < 0 \qquad (t > 0),$$
$\frac{d}{d\alpha}\phi_1(\alpha(t))$ is strictly positive on $(0, t^*)$ and strictly negative on $(t^*, \infty)$. Hence $\phi_1(\alpha)$ is **strictly unimodal** on $[1/4, 1/2]$, achieving its unique global maximum at $\alpha^* = \alpha(t^*)$ with strictly negative second derivative $\phi_1''(\alpha^*) < 0$.

*Laplace asymptotic:* By Stirling's formula,
$$\binom{n}{k}\frac{(3k)!(3n-6k-1)!!}{(3n-1)!!} \sim \sqrt{\frac{3}{1-\alpha}}\, e^{n H(\alpha) + n\big(3\alpha\ln(3\alpha) + (\frac{3}{2}-3\alpha)\ln(3-6\alpha) - \frac{3}{2}\ln 3\big)}$$
(noting $\frac{\sqrt{6\pi n\alpha}}{\sqrt{2\pi n\alpha(1-\alpha)}} \cdot \frac{\sqrt{2}}{\sqrt{2}} = \sqrt{\frac{3}{1-\alpha}}$). For $|k - \alpha^* n| \le n^{2/3}$, the local CLT for the sum of $n - k$ i.i.d. random variables with distribution $q_r = \binom{3}{r}(t^*)^r / P_1(t^*)$ ($r \in \{1, 2, 3\}$, lattice span $1$, variance $\sigma_1^2 / (1-\alpha^*)$) gives
$$[x^{3k}] P_1(x)^{n-k} = \frac{1 + o(1)}{\sqrt{2\pi n \sigma_1^2}} \frac{P_1(t)^{n-k}}{t^{3k}},$$
where $t = t(k/n)$ solves $\frac{3k}{n-k} = \frac{3t(1+t)^2}{P_1(t)}$. Summing the Gaussian $\sum_{|k-\alpha^* n|\le n^{2/3}} e^{\frac{1}{2}\phi_1''(\alpha^*)(k-\alpha^* n)^2/n} \sim \sqrt{\frac{2\pi n}{-\phi_1''(\alpha^*)}}$ (and noting the tail $|k - \alpha^* n| > n^{2/3}$ contributes $O(e^{-\Omega(n^{1/3})}) y^n$ by strict unimodality of $\phi_1$ plus standard Chernoff bound $[x^{3k}] P_1(x)^{n-k} \le P_1(t)^{n-k} t^{-3k}$) yields
$$\mathbb{E}[Z] \sim c_1 y^n, \qquad c_1 = \sqrt{\frac{3}{(1-\alpha^*)\,\sigma_1^2\,(-\phi_1''(\alpha^*))}} \approx 0.57160319020445.$$
(Certified in `verify.py` step `[4]`, and confirmed by exact integer DP at $n = 20, 40, 60, 100$: $\ln \mathbb{E}[Z] - n \ln y = -0.5694, -0.5642, -0.5626, -0.5613 \to \ln c_1 \approx -0.5593$.)

---

### Step 2: Exact Second Moment $\mathbb{E}[Z^2] \sim c_2 y^{2n}$

For an ordered pair of kernels $(I_1, I_2)$, partition $V$ into
$$S_{11} = I_1 \cap I_2,\quad S_{10} = I_1 \setminus I_2,\quad S_{01} = I_2 \setminus I_1,\quad S_{00} = V \setminus (I_1 \cup I_2)$$
of sizes $(s_{11}, s_{10}, s_{01}, s_{00}) n = (c,\; \alpha_1 - c,\; \alpha_2 - c,\; 1 - \alpha_1 - \alpha_2 + c) n$. Since $I_1$ and $I_2$ are independent sets, no edge lies within $S_{11}, S_{10}, S_{01}$ or between $S_{11}$ and $S_{10} \cup S_{01}$. Letting $e_{10,01} = d n$, degree 3 fixes all remaining edge counts:
$$e_u := e_{11,00} = 3c\,n,\quad e_v := e_{10,00} = (3s_{10} - d)n,\quad e_w := e_{01,00} = (3s_{01} - d)n,\quad e_{00} := 2e_{00,00} = (3 - 6\alpha_1 - 6\alpha_2 + 6c + 2d)n.$$
(Note $e_{00}$ is automatically even whenever $n$ is even.) Maximal domination imposes:
- on $S_{10}$: $\ge 1$ edge to $S_{01}$ (generating polynomial $P_1(z_1) = (1+z_1)^3 - 1$, forcing $s_{10} \le d \le 3s_{10}$);
- on $S_{01}$: $\ge 1$ edge to $S_{10}$ (generating polynomial $P_1(z_2)$, forcing $s_{01} \le d \le 3s_{01}$);
- on $S_{00}$: $r_u + r_v \ge 1$, $r_u + r_w \ge 1$, $r_u + r_v + r_w \le 3$ (inclusion-exclusion generating polynomial
  $$P_{00}(u, v, w) = (1 + u + v + w)^3 - (1 + v)^3 - (1 + w)^3 + 1 = u^3 + 3u^2(1+v+w) + 3u(1+v+w)^2 + 3vw(2+v+w),$$
  forcing $e_u + e_v \ge s_{00} n$ and $e_u + e_w \ge s_{00} n$, i.e. $4\alpha_1 + \alpha_2 - c - d \ge 1$ and $\alpha_1 + 4\alpha_2 - c - d \ge 1$).

Therefore, writing $\mathbf{x} = (\alpha_1, \alpha_2, c, d)$ and $\mathbf{k} = n\mathbf{x} \in \mathbb{Z}^4$,
$$\mathbb{E}[Z^2] = \sum_{\mathbf{k}} \binom{n}{s_{11}n,\, s_{10}n,\, s_{01}n,\, s_{00}n} \frac{e_u!\,(dn)!\,e_v!\,e_w!\,(e_{00}-1)!!}{(3n-1)!!}\,[z_1^{dn}] P_1(z_1)^{s_{10}n}\,[z_2^{dn}] P_1(z_2)^{s_{01}n}\,[u^{e_u} v^{e_v} w^{e_w}] P_{00}(u,v,w)^{s_{00}n}$$
(checked brute-force against all `15` pairings of $\mathbb{G}_{2,3}$ and all `10,395` pairings of $\mathbb{G}_{4,3}$ in `verify.py` step `[2]`).

For every positive dual vector $\mathbf{y} = (\ln z_1, \ln z_2, \ln u, \ln v, \ln w) \in \mathbb{R}^5$, non-negativity of polynomial coefficients gives the exact exponential upper bound $\phi_2(\mathbf{x}) \le \Phi(\mathbf{x}; \mathbf{y})$, where
$$\Phi(\mathbf{x}; \mathbf{y}) = -\sum_{ij} s_{ij}\ln s_{ij} + e_u\ln e_u + d\ln d + e_v\ln e_v + e_w\ln e_w + \tfrac{e_{00}}{2}\ln e_{00} - \tfrac{3}{2}\ln 3 + s_{10}\ln P_1(z_1) - d\ln z_1 + s_{01}\ln P_1(z_2) - d\ln z_2 + s_{00}\ln P_{00}(u,v,w) - e_u\ln u - e_v\ln v - e_w\ln w$$
(with the convention $0\ln 0 = 0$, and normalizing $e_u, e_v, e_w, e_{00}$ by $n$). Note the exact Stirling upper bound holds uniformly up to a $\mathrm{poly}(n)$ prefactor (since $m! \le e\sqrt{m+1}\,(m/e)^m$ and $(2m-1)!! \le \frac{e\sqrt{2m+1}}{\sqrt{2}}(2m/e)^m$, while $(3n-1)!! \ge \Omega(1)(3n/e)^{3n/2}$, and all $-1$ terms cancel via $e_u + d + e_v + e_w + \frac{e_{00}}{2} = \frac{3}{2}$).

By symmetry $(\alpha_1, \alpha_2, c, d) \leftrightarrow (\alpha_2, \alpha_1, c, d)$, it suffices to maximize $\phi_2$ over the compact polytope
$$\Omega = \{\mathbf{x} = (\alpha_1, \alpha_2, c, d) : 0 \le c \le \alpha_1 \le \alpha_2 \le \tfrac{1}{2},\; \alpha_2 - c \le d \le 3(\alpha_1 - c),\; e_{00} \ge 0,\; 4\alpha_1 + \alpha_2 - c - d \ge 1,\; \alpha_1 + 4\alpha_2 - c - d \ge 1\}.$$

**Claim (Unique global maximizer of $\phi_2$ on $\Omega$).** $\mathbf{x}^* = (\alpha^*, \alpha^*, (\alpha^*)^2, 3(\alpha^*)^2)$ is the unique global maximizer of $\phi_2$ on $\Omega$, with $\phi_2(\mathbf{x}^*) = 2\phi_1(\alpha^*) = 2\ln y$.

*Proof of Claim (100% computer-assisted, rigorously certified).*
1. **Exact value and stationarity at $\mathbf{x}^*$:** Choose $\mathbf{y}^* = (\ln t^*, \ln t^*, 2\ln t^*, \ln t^*, \ln t^*)$. At $\mathbf{x}^*(t) = (\alpha(t), \alpha(t), \alpha(t)^2, 3\alpha(t)^2)$ with $\alpha(t) = \frac{(1+t)^2}{2t^2+5t+4}$, we have identically in $\mathbb{Q}(t)$:
   $$s_{11}^* = \alpha^2,\quad s_{10}^* = s_{01}^* = \alpha(1-\alpha),\quad s_{00}^* = (1-\alpha)^2,\quad e_u^* = d^* = 3\alpha^2,\quad e_v^* = e_w^* = 3\alpha(1-2\alpha),\quad e_{00}^* = 3(1-2\alpha)^2,$$
   and
   $$P_{00}(t^2, t, t) = \big((1 + t)^2\big)^3 - 2(1 + t)^3 + 1 = \big((1 + t)^3 - 1\big)^2 = P_1(t)^2.$$
   All five entries of $\nabla_{\mathbf{y}} \Phi(\mathbf{x}^*(t); \mathbf{y}^*(t))$ vanish identically in $\mathbb{Q}(t)$, since
   $$s_{10}^* \frac{3t(1+t)^2}{P_1(t)} = \frac{3t(1+t)^4(t^2+3t+3)}{(2t^2+5t+4)^2 P_1(t)} = \frac{3(1+t)^4}{(2t^2+5t+4)^2} = d^*,$$
   and similarly $s_{00}^* \frac{f_u}{P_{00}} = e_u^*$ and $s_{00}^* \frac{f_v}{P_{00}} = s_{00}^* \frac{f_w}{P_{00}} = e_v^* = e_w^*$ identically in $\mathbb{Q}(t)$. For $\nabla_{\mathbf{x}} \Phi(\mathbf{x}^*(t); \mathbf{y}^*(t))$, exponentiating each partial derivative cancels all factors over $\mathbb{Q}(t)$:
   $$\exp(\partial_c \Phi) = \frac{s_{10}^* s_{01}^*}{s_{11}^* s_{00}^*} \left(\frac{e_u^* e_{00}^*}{e_v^* e_w^*}\right)^3 \frac{P_{00}}{P_1^2} = 1, \qquad \exp(\partial_d \Phi) = \frac{d^* e_{00}^*}{e_v^* e_w^*} = 1,$$
   $$\exp(\partial_{\alpha_1} \Phi) = \exp(\partial_{\alpha_2} \Phi) = \frac{s_{00}^*}{s_{10}^*}\left(\frac{e_v^*}{e_{00}^*}\right)^3 \frac{P_1}{P_{00}}\, t^{-3} = \frac{(1+t)^4}{t^4(t+2)^3},$$
   so $\partial_c \Phi = \partial_d \Phi = 0$ identically, and $\partial_{\alpha_1}\Phi = \partial_{\alpha_2}\Phi = 0$ **exactly** at $t = t^*$ since $P(t^*) = 0$. Finally, collecting coefficients of $\ln\alpha, \ln(1-\alpha), \ln(1-2\alpha), \ln 3, \ln P_1(t), \ln t$ shows $\Phi(\mathbf{x}^*(t); \mathbf{y}^*(t)) = 2\Phi_1(\alpha(t), t)$ identically in $\mathbb{Q}(t)$, hence $\Phi(\mathbf{x}^*; \mathbf{y}^*) = 2\phi_1(\alpha^*)$ **exactly**. (Every identity is verified symbolically over $\mathbb{Q}(t)$ in `verify.py` step `[4a]`.)
2. **Local strict maximum inside $B_0$:** Let $B_0 = \mathbf{x}^* + [-4\times 10^{-6}, 4\times 10^{-6}]^2 \times [-8\times 10^{-6}, 8\times 10^{-6}] \times [-1.2\times 10^{-5}, 1.2\times 10^{-5}]$. Fix the explicit rational matrix $J \in \mathbb{Q}^{5 \times 4}$ (20-digit decimal truncation of $-H_{yy}^{-1} H_{yx}$ at $(\mathbf{x}^*, \mathbf{y}^*)$) and define the affine dual map $\mathbf{y}_{\mathrm{lin}}(\mathbf{x}) = \mathbf{y}^* + J(\mathbf{x} - \mathbf{x}^*)$ and upper-bound function $\tilde{\phi}_2(\mathbf{x}) := \Phi(\mathbf{x}; \mathbf{y}_{\mathrm{lin}}(\mathbf{x}))$. Because $\nabla_{\mathbf{x}}\Phi(\mathbf{x}^*, \mathbf{y}^*) = 0$ and $\nabla_{\mathbf{y}}\Phi(\mathbf{x}^*, \mathbf{y}^*) = 0$ hold **exactly** by (1), we have $\tilde{\phi}_2(\mathbf{x}^*) = 2\phi_1(\alpha^*)$ and $\nabla \tilde{\phi}_2(\mathbf{x}^*) = 0$ identically. Moreover, $s_{ij} > 0$, $e_a > 0$, and $P_1, P_{00} > 0$ throughout $B_0$, so $\tilde{\phi}_2 \in C^\infty(B_0)$ with Hessian $\nabla^2 \tilde{\phi}_2(\mathbf{x}) = A^T H_{\mathrm{full}}(\mathbf{x}, \mathbf{y}_{\mathrm{lin}}(\mathbf{x})) A$, where $A = \binom{I_4}{J}$. For the explicit rational invertible matrix $Q \in \mathbb{Q}^{4 \times 4}$ (certified $\det(Q) \ne 0$) and positive diagonal scaling $S = \operatorname{diag}(\lambda_1^{-1/2}, \dots, \lambda_4^{-1/2})$ (approximating the eigenvectors/eigenvalues of $-H_{\mathrm{schur}}$ at $\mathbf{x}^*$, $\lambda \approx 1.529, 21.566, 47.619, 357.283$), 50-digit `mpmath.iv` certifies via centered-form enclosure that every row of $M(B_0) = S Q^T \nabla^2 \tilde{\phi}_2(B_0) Q S$ satisfies the Gershgorin bound
   $$\max_{1 \le i \le 4} \left( M_{ii}^{\mathrm{hi}} + \sum_{j \ne i} |M_{ij}|^{\mathrm{hi}} \right) \le -0.266419 < 0.$$
   By Gershgorin's circle theorem and Sylvester's law of inertia, $\nabla^2 \tilde{\phi}_2(\mathbf{x}) \prec 0$ (uniformly $\preceq -\gamma I_4$ for some $\gamma > 0$) for all $\mathbf{x} \in B_0$. By Taylor's theorem, $\phi_2(\mathbf{x}) \le \tilde{\phi}_2(\mathbf{x}) \le 2\phi_1(\alpha^*) - \frac{\gamma}{2}\|\mathbf{x} - \mathbf{x}^*\|^2$ on $B_0$.
3. **Global strict bound outside $B_0$ ($\Omega \setminus B_0$):** The standalone C++ interval branch-and-bound certifier [verify_bnb.cpp](verify_bnb.cpp) starts at the bounding box $[0, 0.5]^3 \times [0, 1.5] \supseteq \Omega$ and recursively bisects boxes until each box is either (a) proved disjoint from $\Omega$ via outward-rounded linear feasibility constraints, (b) proved strictly contained in $B_0$, or (c) certified to satisfy $\sup_{\mathbf{x} \in B \cap \Omega} \Phi(\mathbf{x}; \mathbf{y}_B) < 0.5233442546481163 < 2\phi_1(\alpha^*)$ for an explicit positive IEEE-754 dual vector $\mathbf{y}_B$. On each box $B$, concavity of $-x\ln x$ gives the global linear tangent bound $-x\ln x \le m - (\ln m + 1)x$ ($m > 0$), while convexity of $x\ln x$ gives the exact linear secant upper bound on $[lo, hi]$ (or the exact Taylor-2 bound $x\ln x \le -m + (\ln m + 1)x + \frac{\max(m-lo, hi-m)^2}{2\,lo}$ for small boxes with $lo > 10^{-4}$). All interval arithmetic uses portable IEEE-754 round-to-nearest $\pm 1\,\mathrm{ulp}$ outward rounding (`std::nextafter`), and $\ln$ is enclosed solely via `std::frexp` and the degree-19 $\operatorname{atanh}$ Taylor series with rigorous remainder bound $\frac{2|u|^{21}}{21(1 - |u|^2)}$ (zero reliance on `std::log`, `std::exp`, or `fesetround`; `std::exp` is used only to propose heuristic dual points). All three `P_00` terms are expanded into strictly positive monomials (zero cancellation). Compiled with `-O2 -std=c++17 -ffp-contract=off`:
   $$\texttt{leaves = 186114,\quad pruned\_infeas = 2130,\quad pruned\_ball = 527,\quad worst\_ub\_minus\_target = -4.429789868e-14 < 0.}$$
   (Because the global bound holds on all of $\Omega \setminus B_0$ and the Stirling upper-bound prefactor is $\mathrm{poly}(n)$, $\Omega \setminus B_0$ contributes $\mathrm{poly}(n)\, e^{-\varepsilon_0 n}\, y^{2n} = o(y^{2n})$ for $\varepsilon_0 = 4.4 \times 10^{-14} > 0$.) $\square$

*4D Local CLT and Laplace constant $c_2$:*
- By the Claim, restricting the sum to $\|\mathbf{k} - n\mathbf{x}^*\| \le n^{3/5}$ incurs only an $O(n^4 e^{-\Omega(n^{1/5})}) y^{2n}$ error.
- For the 1D factors $S_{10}, S_{01}$, the support of $P_1$ is $\{1, 2, 3\}$ (lattice span $1$). For the 3D factor $S_{00}$, the support of $P_{00}$ contains $(1,1,1), (1,1,0), (1,0,1), (0,1,1)$, whose pairwise differences include the three standard basis vectors $(0,0,1), (0,1,0), (1,0,0)$; hence the generated lattice is all of $\mathbb{Z}^3$ (determinant $1$).
- Moreover, for even $n$, $e_{00} = 3n - 2(e_u + dn + e_v + e_w)$ is even for every $\mathbf{k} \in \mathbb{Z}^4$, so the summation lattice in $\mathbf{k}$ is all of $\mathbb{Z}^4$ (determinant $1$).
- Applying Stirling's formula and the local CLT on $\|\mathbf{k} - n\mathbf{x}^*\| \le n^{3/5}$ (noting the powers of $(2\pi n)$ cancel: $-\frac{3}{2} + 2 - \frac{1}{2} - \frac{1}{2} - \frac{3}{2} + 2 = 0$, and $\operatorname{var}_{10}\,\operatorname{var}_{01}\,\det(H_{00}) \cdot (s_{10}s_{01}s_{00}^3) = \det(H_{yy})$) yields $\mathbb{E}[Z^2] \sim c_2 y^{2n}$, where
  $$c_2 = \sqrt{\frac{e_u^* d^* e_v^* e_w^*}{s_{11}^* s_{10}^* s_{01}^* s_{00}^* \det(H_{yy}) \det(-H_{\mathrm{schur}})}}, \qquad \det(-H_{\mathrm{schur}}) = \frac{\det(H_{\mathrm{full}})}{\det(H_{yy})}.$$
  (Here all starred quantities are divided by $n$.) Exact rational-function computation over $\mathbb{Q}(t)$ (`sympy` `DomainMatrix` in `verify.py` step `[4a]`) yields the closed forms
  $$c_1^2 = \frac{(t+1)(t+2)}{3t^2 + 7t + 8}, \qquad c_2^2 = \frac{(t+1)^6(t+2)^6}{t^2(t+3)^2(3t^2+7t+8)^2\,q(t)},$$
  where $q(t) := 14 + 16t + 5t^2 - 2t^3 - t^4$ satisfies $q(t) > 11 > 0$ for all $t \in (0, 1)$, and $\det(H_{yy}) > 0$ and $\det(-H_{\mathrm{schur}}) > 0$ identically on $(0, 1)$ (since $t^4 + 6t^3 + 13t^2 + 12t + 6 > 0$). Dividing yields the **exact rational-function identity** in $\mathbb{Q}(t)$:
  $$\left(\frac{c_2}{c_1^2}\right)^2 = \frac{(t+1)^4(t+2)^4}{t^2(t+3)^2\,(14 + 16t + 5t^2 - 2t^3 - t^4)}.$$
  Since $c_1, c_2 > 0$, this evaluates at $t = t^*$ to $c_2 / c_1^2 = 1.56445724739151676197\dots$, matching $\exp(\sum_{k=1}^\infty \lambda_k \delta_k^2)$ **identically** in Step 3 `(A4)` below.

---

### Step 3: Verification of Janson Conditions `(A1)–(A4)` and Transfer Matrix $T$

- **(A1)** Standard for $\mathbb{G}_{n,3}$ (Bollobás 1980; Wormald 1981): for any fixed $m \ge 1$, the cycle counts $(X_1, \dots, X_m)$ converge jointly in distribution and in all joint factorial moments to independent $\mathrm{Poisson}(\lambda_k)$ random variables with $\lambda_k = \frac{(3-1)^k}{2k} = \frac{2^k}{2k}$.
- **(A2)** Fix any tuple $(j_1, \dots, j_m) \in \mathbb{Z}_{\ge 0}^m$ with $r = \sum j_k$ cycles and total edge count $s = \sum k j_k = O(1)$.
  - *Overlapping cycles vanish:* For any graph $H$ formed as a union of $r$ labeled cycles of lengths $k_1, \dots, k_r$ with at least one shared vertex, every connected component containing $\ge 2$ distinct cycles has minimum degree $\ge 2$ and at least one degree-3 vertex, so $2e_H = \sum_{v \in V(H)} \deg_H(v) > 2v_H$ and hence **$v_H < e_H < s$** strictly (two distinct cycles sharing a vertex in a 3-regular multigraph must share at least one edge). There are $O(n^{v_H})$ ways to embed $H$ in $\mathbb{G}_{n,3}$, each occurring with probability $\sim (3n)^{-e_H}$. Conditional on $H$, letting $a = \sum_{v \in I_H} \deg_H(v)$ and $b = \sum_{v \in O_H} \deg_H(v)$, independence of $I_H$ forces $a + e_{OO}(H) = (a+b)/2 = e_H$, so the powers of $n$ cancel identically ($n^{e_H} n^{-a} n^{-e_{OO}(H)} = 1$); deleting $V(H)$ shifts $(k, n)$ by $O(s)$ and alters boundary demands by $O(s)$, so uniformly over $|k - \alpha^* n| \le n^{2/3}$ the ratio of the remaining-graph kernel count to $w_n(k)$ is $O(1)$. On the tail $|k - \alpha^* n| > n^{2/3}$, $\prod_{k=1}^m (X_k)_{j_k} = O(n^s)$, so the tail contributes $O(n^s e^{-\Omega(n^{1/3})}) \to 0$. Hence overlapping collections contribute $O(n^{v_H - e_H}) = O(1/n) \to 0$ to $\mathbb{E}[Z \prod (X_k)_{j_k}] / \mathbb{E}[Z]$.
  - *Vertex-disjoint cycles factor via $T$:* There are $(1 - O(1/n)) \prod_{k=1}^m \big(\frac{(6n)^k}{2k}\big)^{j_k}$ ordered tuples of vertex-disjoint labeled directed/oriented cycles $\mathcal{C} = (C_1, \dots, C_r)$ (each vertex selects an ordered pair of distinct half-edges in $3 \cdot 2 = 6$ ways; dividing by $2k$ accounts for cyclic shifts and reversal, including $k = 1$ since $n\binom{3}{2} = \frac{6n}{2}$ and $k = 2$ since $\binom{n}{2}\binom{3}{2}^2 \cdot 2 \sim \frac{(6n)^2}{4}$). Each fixed $\mathcal{C}$ occurs in $\mathbb{G}_{n,3}$ with probability $\sim (3n)^{-s}$, giving prefactor $\prod_{k=1}^m \lambda_k^{j_k}$.
  - Given a valid kernel restriction on $V(\mathcal{C})$ with $n_I$ vertices in $I$, $n_O$ vertices in $O$, $e_2$ cycle edges of type `O-O` (so $2n_I + e_2 = s$), and $r_{\mathrm{ext}}$ vertices of $O \cap V(\mathcal{C})$ whose external half-edge goes to $I \setminus V(\mathcal{C})$, the remaining configuration count on $V \setminus V(\mathcal{C})$ (modulo the $O(1/n)$ event that two external stubs of $\mathcal{C}$ pair directly) equals
    $$\binom{n - s}{k - n_I} (3k - 3n_I)_{r_{\mathrm{ext}}}\,(3k - 2n_I - r_{\mathrm{ext}})_{n_I}\,(3k - 3n_I - r_{\mathrm{ext}})!\,(3n - 6k - 2e_2 - 1)!!\,[x^{3k - 2n_I - r_{\mathrm{ext}}}] P_1(x)^{n - k - n_O} / (3n - 2s - 1)!!$$
    Dividing by $w_n(k)$ (uniformly for $|k - \alpha^* n| \le n^{2/3}$, using $(3n)^s (3\alpha^* n)^{-2n_I} (3(1-2\alpha^*)n)^{-e_2} = (\alpha^*)^{-2n_I} (1-2\alpha^*)^{-e_2}$ since $2n_I + e_2 = s$) gives the exact multiplicative weight
    $$(\alpha^*)^{n_I} (1 - \alpha^*)^{n_O} (\alpha^*)^{-2n_I} (1 - 2\alpha^*)^{-e_2} (t^*)^{2n_I + r_{\mathrm{ext}}} P_1(t^*)^{-n_O} \cdot (1 + O(n^{-1/3})).$$
    Summing over whether each external half-edge of $v \in O \cap V(\mathcal{C})$ goes to $I$ (weight $t^*$) or $O$ (weight $1$, forbidden if $v$ has $0$ cycle neighbors in $I$) factors vertex-by-vertex across the directed cycle edges indexed by types $\{0: I \to O,\; 1: O \to I,\; 2: O \to O\}$ via the $3 \times 3$ transfer matrix $T[\text{out}, \text{in}]$:
    $$T = \begin{pmatrix} 0 & \dfrac{(t^*)^2}{\alpha^*} & 0 \\[8pt] \dfrac{(1-\alpha^*)(t^*+1)}{P_1(t^*)} & 0 & \dfrac{(1-\alpha^*)(t^*+1)}{P_1(t^*)\sqrt{1-2\alpha^*}} \\[8pt] \dfrac{(1-\alpha^*)(t^*+1)}{P_1(t^*)\sqrt{1-2\alpha^*}} & 0 & \dfrac{(1-\alpha^*)t^*}{P_1(t^*)(1-2\alpha^*)} \end{pmatrix}.$$
    (Each type-`2` edge receives $(1 - 2\alpha^*)^{-1/2}$ from each endpoint.) Thus summing over valid assignments on $\mathcal{C}$ yields $\prod_{i=1}^r \operatorname{tr}(T^{k_i}) \cdot (1 + O(n^{-1/3}))$.
  - *Exact spectrum of $T$:* Substituting $\alpha^*, 1 - \alpha^*, 1 - 2\alpha^*, P_1(t^*)$ from Step 1 gives directly:
    - $\operatorname{tr}(T) = \frac{1}{t^* + 2}$,
    - $\operatorname{tr}(T^2) = \frac{2t^*}{1+t^*} + \frac{1}{(t^*+2)^2}$,
    - $\det(T) = T_{01}(T_{12} T_{20} - T_{10} T_{22}) = \frac{1}{(1+t^*)(t^*+2)}$,
    - $T$ is **monomially similar** to $\frac{1}{2}M$ via $D^{-1}(PTP)D = \frac{1}{2}M$, where $P$ swaps states $0 \leftrightarrow 1$ and $D = \operatorname{diag}\!\big(1,\, \frac{t^2}{\alpha},\, \frac{t}{\sqrt{1 - 2\alpha}}\big)$, and where $M = \begin{pmatrix} 0 & \frac{2t}{1+t} & \frac{2(1+t)}{t+2} \\ 2 & 0 & 0 \\ 0 & \frac{2}{1+t} & \frac{2}{t+2}\end{pmatrix}$ has all column sums equal to $2$, so $\mu_1 = 1$ is an exact eigenvalue of $T$!
    (Verified symbolically as $\det(2T - \lambda I) \equiv \det(M - \lambda I)$ and $D^{-1}(PTP)D \equiv \frac{1}{2}M$ over $\mathbb{Q}(t)$ as well as against direct combinatorial calculations for $k = 1, 2$ in `verify.py` step `[3]`.)
  - Hence the remaining two eigenvalues $\mu_2, \mu_3$ of $T$ satisfy $\mu_2 + \mu_3 = \operatorname{tr}(T) - 1 = -\frac{t^* + 1}{t^* + 2}$ and $\mu_2 \mu_3 = \det(T) = \frac{1}{(1+t^*)(t^*+2)}$. Their discriminant is $\left(\frac{t^*+1}{t^*+2}\right)^2 - \frac{4}{(1+t^*)(t^*+2)} < 0$ (certified in `verify.py`), so $\mu_3 = \overline{\mu_2}$ and
    $$|\mu_2|^2 = \frac{1}{(1+t^*)(t^*+2)} \approx 0.191127 < \frac{1}{2} \qquad (\text{since } (1+t^*)(t^*+2) = (t^*)^2 + 3t^* + 2 > 2 \text{ for all } t^* > 0).$$
    Therefore $1 + \delta_k := \operatorname{tr}(T^k) = 1 + \mu_2^k + \mu_3^k$ satisfies $|\delta_k| \le 2|\mu_2|^k < 2 \cdot 2^{-k/2}$. For $k \ge 3$, $|\delta_k| \le 2|\mu_2|^3 \approx 0.167115 < 1$, so **$1 + \delta_k > 0$ for all $k \ge 3$** (and $1 + \delta_1 = \frac{1}{t^*+2} > 0$, $1 + \delta_2 = \frac{2t^*}{1+t^*} + \frac{1}{(t^*+2)^2} > 0$, so $1 + \delta_k > 0$ for **all** $k \ge 1$!).
  - This proves `(A2)`: $\mathbb{E}[Z \prod_{k=1}^m (X_k)_{j_k}] / \mathbb{E}[Z] \to \prod_{k=1}^m (\lambda_k(1 + \delta_k))^{j_k}$.
- **(A3)** Since $\lambda_k \delta_k^2 \le \frac{2^k}{2k} \cdot 4 |\mu_2|^{2k} = \frac{2}{k} (2|\mu_2|^2)^k$ with $2|\mu_2|^2 = \frac{2}{(1+t^*)(t^*+2)} \approx 0.382255 < 1$ (equivalently, for $M = 2T$, $|\mu_2(M)|^2 = 4|\mu_2|^2 \approx 0.764510 < 2$), the series converges geometrically to the exact closed form
  $$\sum_{k=1}^\infty \lambda_k \delta_k^2 = \frac{1}{2}\sum_{k=1}^\infty \frac{1}{k}\big((2\mu_2^2)^k + 2(2\mu_2\mu_3)^k + (2\mu_3^2)^k\big) = -\ln\!\left((1 - 2|\mu_2|^2)\,\big|1 - 2\mu_2^2\big|\right) < \infty,$$
  proving `(A3)`.
- **(A4)** Substituting $\mu_2 + \mu_3 = -\frac{t+1}{t+2}$ and $|\mu_2|^2 = \mu_2\mu_3 = \frac{1}{(1+t)(t+2)}$ into the closed form from `(A3)` yields **identically in $\mathbb{Q}(t)$**:
  $$\left(\exp\!\left(\sum_{k=1}^\infty \lambda_k \delta_k^2\right)\right)^2 = \frac{1}{(1 - 2|\mu_2|^2)^2\big(1 - 2(\mu_2^2 + \mu_3^2) + 4|\mu_2|^4\big)} = \frac{(t+1)^4(t+2)^4}{t^2(t+3)^2\,(14 + 16t + 5t^2 - 2t^3 - t^4)}.$$
  Both the denominator factor $q(t) = 14 + 16t + 5t^2 - 2t^3 - t^4 > 11 > 0$ and $(1 - 2|\mu_2|^2) = \frac{t(t+3)}{(t+1)(t+2)} > 0$ are strictly positive for all $t \in (0, 1)$. Comparing with the identical rational expression for $(c_2 / c_1^2)^2$ established in Step 2 (verified symbolically over $\mathbb{Q}(t)$ in `verify.py` step `[4a]`) and taking positive square roots proves **exact equality**
  $$\lim_{\substack{n\to\infty\\ n\text{ even}}} \frac{\mathbb{E}[Z^2]}{\mathbb{E}[Z]^2} = \frac{c_2}{c_1^2} = \exp\!\left(\sum_{k=1}^\infty \lambda_k \delta_k^2\right) \approx 1.56445724739152,$$
  establishing `(A4)` with equality.

### Step 4: Conclusion via Janson (1995) Theorem 1

By Janson (*Combin. Probab. Comput.* **4**(4):369–405, 1995, `doi:10.1017/S0963548300001735`, Theorem 1), conditions `(A1)–(A4)` imply that in $\mathbb{G}_{n,3}$,
$$\frac{Z}{\mathbb{E}[Z]} \xrightarrow{d} W := \prod_{k=1}^\infty (1 + \delta_k)^{Z_k} e^{-\lambda_k \delta_k}$$
jointly with $(X_1, X_2, \dots) \xrightarrow{d} (Z_1, Z_2, \dots)$ ($Z_k \sim \mathrm{Poisson}(\lambda_k)$ independent). Moreover, `(A3)+(A4)` imply $\sup_n \mathbb{E}[(Z/\mathbb{E}[Z])^2] < \infty$, so $Z/\mathbb{E}[Z]$ is uniformly integrable. Therefore
$$\mathbb{E}\!\left[\frac{Z}{\mathbb{E}[Z]}\,\mathbf{1}_{\{X_1 = X_2 = 0\}}\right] \longrightarrow \mathbb{E}\!\left[W\,\mathbf{1}_{\{Z_1 = Z_2 = 0\}}\right] = e^{-\lambda_1(1 + \delta_1) - \lambda_2(1 + \delta_2)},$$
and dividing by $\mathbb{P}(X_1 = X_2 = 0) \to e^{-\lambda_1 - \lambda_2} = e^{-2} > 0$ (since $\lambda_1 = \lambda_2 = 1$) yields
$$\frac{\mathbb{E}[Z \mid X_1 = X_2 = 0]}{\mathbb{E}[Z]} \longrightarrow e^{-\delta_1 - \delta_2}, \qquad c_{\mathrm{simple}} = c_1 e^{-\delta_1 - \delta_2} \approx 1.05234709019692.$$
Conditioning the joint limit on $\{X_1 = X_2 = 0\}$ yields on $\mathcal{G}_{n,3}$:
$$\frac{Z(G_n)}{c_{\mathrm{simple}}\, y^n} \xrightarrow{d} W_{\mathrm{simple}} := \prod_{k=3}^\infty (1 + \delta_k)^{Z_k} e^{-\lambda_k \delta_k}.$$

Finally, since $|\delta_k| \le 0.168 < 1$ for all $k \ge 3$ and $\sum_{k=3}^\infty \lambda_k \delta_k^2 < \infty$, the independent summands $Y_k = Z_k \ln(1 + \delta_k) - \lambda_k \delta_k$ satisfy $\sum_{k=3}^\infty |\mathbb{E}[Y_k]| = \sum_{k=3}^\infty \lambda_k |\ln(1+\delta_k) - \delta_k| = O(\sum_{k=3}^\infty \lambda_k \delta_k^2) < \infty$ and $\sum_{k=3}^\infty \mathrm{Var}(Y_k) = \sum_{k=3}^\infty \lambda_k (\ln(1+\delta_k))^2 < \infty$. By Kolmogorov's two-series theorem, $\sum_{k=3}^\infty Y_k$ converges a.s. and in $L^2$ to a finite real random variable $\ln W_{\mathrm{simple}}$ with variance $\sum_{k=3}^\infty \lambda_k (\ln(1+\delta_k))^2 \approx 0.025656655$. Therefore $W_{\mathrm{simple}} \in (0, \infty)$ a.s., and since every finite simple graph $G_n$ has $Z(G_n) \ge 1$ (by greedy maximality), $\ln Z(G_n)$ is everywhere finite; by the continuous mapping theorem,
$$\ln Z(G_n) - n \ln y \xrightarrow{d} \ln c_{\mathrm{simple}} + \ln W_{\mathrm{simple}} = O_p(1),$$
yielding a uniform quantile bound $f(\varepsilon)$ valid for all even $n \ge 4$. $\qquad \square$

---

## Independent Verification Receipt

Run `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u targets/yedidia-0910.4664-kernels-3regular/verify.py` (uses exact `sympy` `QQ(t)` algebra, `mpmath.iv` at `dps=50`, and compiles/runs `verify_bnb.cpp` with `clang++ -O2 -std=c++17 -ffp-contract=off`):
- `[1]` Certified $t^*, \alpha^*, y, 2\phi_1(\alpha^*)$ enclosures in `mpmath.iv` (`dps=50`), with exact `frexp` binary-double checks against `verify_bnb.cpp`.
- `[2]` Brute-force exact check on all `15` pairings of $\mathbb{G}_{2,3}$ (`sum Z = 12, sum Z^2 = 24`) and all `10,395` pairings of $\mathbb{G}_{4,3}$ (`sum Z = 14040, sum Z^2 = 34776`).
- `[3]` Explicit $T$ instantiated with exact $\mathbb{Q}(t)$ monomial similarity $D^{-1}(PTP)D \equiv \frac{1}{2}M$ and $\det(2T - \lambda I) \equiv \det(M - \lambda I)$; certified $|\mu_2(M)|^2 = 4|\mu_2(T)|^2 \approx 0.7645098 < 2$, $\max |\delta_3| \le 0.167115 < 1$, exact combinatorial match for $\delta_1, \delta_2$, and closed-form $\exp(\sum_{k\ge 1} \lambda_k \delta_k^2) \approx 1.56445724739152$.
- `[4a]` Exact symbolic `QQ(t)` proofs (`sympy` `DomainMatrix`): $\nabla_{\mathbf{y}}\Phi \equiv 0$, $\partial_c \Phi \equiv \partial_d \Phi \equiv 0$, $\exp(\partial_{\alpha_1}\Phi) = \exp(\partial_{\alpha_2}\Phi) = \frac{(t+1)^4}{t^4(t+2)^3}$ (vanishing at $P(t^*)=0$), $\Phi(\mathbf{x}^*; \mathbf{y}^*) \equiv 2\Phi_1(\alpha^*, t^*)$, and $(c_2 / c_1^2)^2 \equiv \exp(\sum_{k\ge 1} \lambda_k \delta_k^2)^2 \equiv \frac{(t+1)^4(t+2)^4}{t^2(t+3)^2(14+16t+5t^2-2t^3-t^4)}$ (strict positivity on $(0,1)$ verified).
- `[4]` Certified $c_1 \approx 0.57160319020445$, $c_2/c_1^2 \approx 1.56445724739152$, and $c_{\mathrm{simple}} = c_1 e^{-\delta_1-\delta_2} \approx 1.05234709019692$.
- `[5]` Certified $\det(Q) \ne 0$ and Gershgorin max eigenvalue $\le -0.266419 < 0$ for $S Q^T \nabla^2 \tilde{\phi}_2(B_0) Q S$ on $B_0$.
- `[6]` `CERTIFIED_GLOBAL_PHI2_STRICT_MAX | leaves=186114 pruned_infeas=2130 pruned_ball=527 worst_ub_minus_target=-4.429789868e-14`.
