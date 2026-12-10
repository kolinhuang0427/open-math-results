# Quantitative Regularization of Constant-Degree Real Polynomials on the Boolean Hypercube

## 0. Problem Statement, Non-Degeneracy, and Prior-Art Context

### 0.1 Target Conjecture (Ben-Eliezer–Lovett–Yadin, 2009)

In Ido Ben-Eliezer, Shachar Lovett, and Ariel Yadin, *"Polynomial Threshold Functions: Structure, Approximation and Pseudorandomness"*, `arXiv:0911.3473v3` / `ECCC TR09-118` (Nov. 2009), Section 1.2 (`main.tex` L427–432, L450–457), a real function $g : \{-1, 1\}^n \to \mathbb{R}$ is called **$\delta$-normal** if, for $x \sim \operatorname{Unif}(\{-1, 1\}^n)$ and $N \sim \mathcal{N}(0, 1)$,
$$\bigl|\Pr_{x \in \{-1, 1\}^n}[g(x) \ge t] - \Pr[N \ge t]\bigr| < \delta \qquad \text{for every } t \in \mathbb{R}.$$
Item 4 of Section 1.2 (`main.tex` L450–457) formulates the **Regularization Conjecture for degree-$d$ polynomials**:

> *"We conjecture that for every $\delta, \tau > 0$, any degree $d$ polynomial $f : \{-1, 1\}^n \to \mathbb{R}$ can be regularized in the following way. There exist a small number $t = t(d, \delta, \tau)$ of variables $x_{i_1}, \dots, x_{i_t}$, and a small number $m = m(d, \delta, \tau)$ of $\delta$-normal polynomials $g_1, \dots, g_m : \{-1, 1\}^n \to \mathbb{R}$, a low-degree polynomial $p : \mathbb{R}^{[t+]m} \to \mathbb{R}$ and an error polynomial $e : \{-1, 1\}^n \to \mathbb{R}$ with $\|e\|_2 < \tau$, such that*
> $$f(x) = p(x_{i_1}, \dots, x_{i_t}, g_1(x), \dots, g_m(x)) + e(x).$$
> *For linear polynomials, this can be proved using the tools of Diakonikolas et al. [DGJSV09]. We were able to prove this conjecture also for quadratic polynomials, and conjecture that the same holds for all constant degrees $d$."*
> *(In the arXiv source `main.tex` L453, `p:\R^m \to \R` omits `t+`, which is bracketed above since `p` takes $t + m$ arguments on L455.)*

As in the authors' quadratic structure lemma in the commented-out `\ignore{...}` draft sections of `main.tex` (L2726, $\operatorname{Var}_{\mathbb{B}}[f] = 1$; cf. L1921, $\mathbb{E}[f^2] = 1$), the polynomial $f$ is normalized so that $\|f\|_2 \le 1$ (equivalently, relative error $\|e\|_2 < \tau \|f\|_2$). Without normalization, scaling $f \mapsto M f$ scales every remainder by $M$, which would force $t, m$ to depend on $\|f\|_2$ whenever $p$ has bounded coefficients and $e$ has absolute error $< \tau$ (for instance on $f(x) = M \sum_{j=1}^{\lfloor n/2 \rfloor} 2^{-j} x_{2j-1} x_{2j}$).

Furthermore, in `main.tex` L466–472, the authors note that for their downstream PTF-fooling program one needs $\delta$ to be tiny as a function of $m$ (e.g. $\delta < \exp(-m^5)$), whereas their quadratic proof yielded $m \ge 1/\delta^2$, leaving open whether one can simultaneously achieve $\delta \le \Phi(t + m)$ for an arbitrary prescribed decreasing function $\Phi : \mathbb{N} \to (0, 1]$.

### 0.2 Literal-Statement Degeneracy (Why Non-Degeneracy Constraints Are Essential)

Before stating our structural theorems, we record an elementary pathology in the unconstrained literal wording of `main.tex` L450–457. If one imposes neither coefficient/Lipschitz bounds on $p$ nor joint normality of $(g_1, \dots, g_m)$, the literal statement becomes vacuous via a 2-polynomial cancellation trick:

**Proposition 0 (Degenerate cancellation without coefficient or joint-normality control).** *Let $f : \{-1, 1\}^n \to \mathbb{R}$ be any degree-$d$ polynomial with $\operatorname{Var}(f) = 1$, and let $\delta \in (0, 1)$. If $n < \lceil 64/\delta^2 \rceil$, take $t = n, m = 0, p = f, e \equiv 0$. If $n \ge \lceil 64/\delta^2 \rceil$, let $h := f - \mathbb{E}[f]$ (so $\mathbb{E}[h] = 0$, $\|h\|_2 = 1$) with linear part $h^{=1}(x) = \sum_{i=1}^n a_i x_i$. Let $i^* \in [n]$ maximize $|a_i|$, order the remaining coordinates $[n] \setminus \{i^*\} = \{j_1, \dots, j_{n-1}\}$ so that $|a_{j_1}| \ge \dots \ge |a_{j_{n-1}}|$, and set $v_{j_k} := (-1)^k \operatorname{sgn}(a_{j_k}) \in \{-1, 1\}$ (with $\operatorname{sgn}(0) := 1$). By the alternating-series bound, $|\sum_{k=1}^{n-1} v_{j_k} a_{j_k}| = |\sum_{k=1}^{n-1} (-1)^k |a_{j_k}|| \le |a_{j_1}| \le |a_{i^*}|$; setting $v_{i^*} := -(\sum_{k=1}^{n-1} v_{j_k} a_{j_k})/a_{i^*}$ (if $a_{i^*} \ne 0$, else $v_{i^*} := 0$) gives $|v_{i^*}| \le 1$, $\langle v, a \rangle = 0$, and $n - 1 \le \|v\|_2^2 \le n$. Put $w := v / \|v\|_2$ and $Z(x) := \sum_{i=1}^n w_i x_i$, so $\|Z\|_2 = 1$, $\mathbb{E}[Z h] = \langle w, a \rangle = 0$, and $\max_i |w_i| \le \frac{1}{\sqrt{n-1}}$. For $\eta := \frac{\delta^{3/2}}{10}$, define*
$$g_1(x) := Z(x), \qquad g_2(x) := \sqrt{1 - \eta^2}\, Z(x) + \eta\, h(x).$$
*Then $\mathbb{E}[g_1] = \mathbb{E}[g_2] = 0$, $\operatorname{Var}(g_1) = \operatorname{Var}(g_2) = 1$, $\deg(g_1) = 1$, $\deg(g_2) \le d$, both $g_1$ and $g_2$ are $\delta$-normal over $\{-1, 1\}^n$, and $f(x) = \mathbb{E}[f] + \frac{1}{\eta} g_2(x) - \frac{\sqrt{1-\eta^2}}{\eta} g_1(x)$ with $t = 0$, $m = 2$, $\deg(p) = 1$, and $e \equiv 0$.*

*Proof of Proposition 0.* By construction $\sum w_i^2 = 1$, $\max_i |w_i| \le \frac{1}{\sqrt{n-1}} \le \frac{\delta}{4}$ (for $n \ge 64/\delta^2 \ge 17$, $\sqrt{n-1} \ge \frac{1}{2}\sqrt{n} \ge 4/\delta$), and $\mathbb{E}[Z h] = \sum w_i a_i = 0$ (since $Z$ is homogeneous of degree $1$ and orthogonal to $h^{=1}$). Hence $\mathbb{E}[g_2] = 0$ and $\operatorname{Var}(g_2) = (1 - \eta^2) + \eta^2 = 1$. By Berry–Esseen ($C_{\mathrm{BE}} \le 1$), $d_{\mathrm{Kol}}(g_1, N) \le \sum |w_i|^3 \le \max_i |w_i| \le \frac{\delta}{4}$. For $g_2$, note $\|g_2 - g_1\|_2^2 = (1 - \sqrt{1-\eta^2})^2 + \eta^2 \le 2\eta^2$. For any $t \in \mathbb{R}$ and $\alpha := \delta/2$,
$$\Pr[g_2 \ge t] \le \Pr[g_1 \ge t - \alpha] + \Pr[|g_2 - g_1| > \alpha] \le \Pr[N \ge t] + \frac{\alpha}{\sqrt{2\pi}} + \frac{\delta}{4} + \frac{2\eta^2}{\alpha^2} < \Pr[N \ge t] + \left(\frac{1}{2\sqrt{2\pi}} + \frac{1}{4} + \frac{8}{100}\right)\delta < \Pr[N \ge t] + \delta,$$
and symmetrically for the lower bound. $\square$

In Proposition 0, the outer polynomial $p$ has $\ell_1$-coefficient weight $\Theta(\delta^{-3/2})$ solely to cancel the injected dummy Gaussian $Z$, and $(g_1, g_2)$ has covariance $\sqrt{1-\eta^2} \approx 1$ (far from independent Gaussians), violating the Lipschitz/non-cancellation requirements of Ben-Eliezer–Lovett–Yadin (`main.tex` L471–472; cf. the commented-out `\ignore{...}` draft section at L1920–1946). Both main theorems below completely rule out cancellation: Theorem 1 constructs every $g_j$ directly from the multilinear structure of $f$ with explicit polynomial bounds on $t, m$ and $\mathrm{Coeff}(p)$, while Theorem 2 makes $(g_1, \dots, g_m)$ **orthonormal, disjoint from $\{x_{i_1}, \dots, x_{i_t}\}$, and jointly $\Phi(t+m)$-close to $\mathcal{N}(0, I_m)$** (forcing $\|p(x_J, N)\|_2 \le \sqrt{2}(1 + \tau)$, independent of $\delta, \Phi, t, m, n$).

### 0.3 Prior Art & Attribution to De–Servedio (STOC 2014) and De–Mossel–Neeman (2017)

**Mandatory prior-art attribution:** After Ben-Eliezer–Lovett–Yadin (2009), **Anindya De and Rocco A. Servedio** (*"Efficient Deterministic Approximate Counting for Low-Degree Polynomial Threshold Functions"*, STOC 2014, pp. 832–841; full version `arXiv:1311.7178` / `ECCC TR13-173`, Nov. 2013) introduced **eigenregularity** ($\lambda_{\max}$ of tensor unfoldings) and proved a landmark **Gaussian** multilinear Wiener-chaos decomposition theorem (`Theorem 9` `Regularize-Poly_\beta`, building on `Lemma 36` `Decompose-One-Wiener`, and a Malliavin–Stein multivariate CLT, `Theorem 7`), later applied by **Anindya De, Elchanan Mossel, and Joe Neeman** (*"Noise Stability is Computable and Approximately Low-Dimensional"*, CCC 2017 / `arXiv:1701.01483`, and `arXiv:1701.01485`).

We state the exact relationship transparently:
1. **Qualitative Boolean BLY09 follows in ~1 page from De–Servedio (2014):** De–Servedio (2014) did not cite `arXiv:0911.3473` and did not state a Boolean regularization theorem over $\{-1, 1\}^n$ (their Boolean approximate counting result reduces to Gaussian space via the decision-tree regularity lemma of Diakonikolas–Servedio–Tan–Wan [DSTW10] and the invariance principle of Mossel–O'Donnell–Oleszkiewicz [MOO10]). Nevertheless, because De–Servedio's `Split-One-Wiener` splits products $P \cdot Q$ onto *disjoint sets of variables*, the approximating polynomial $\tilde{p}$ in De–Servedio Theorem 9 is strictly multilinear in $x_1, \dots, x_n$, so its Boolean $L^2$ error equals its Gaussian variance. Observing that any $\eta$-eigenregular homogeneous multilinear polynomial $A$ of degree $j \ge 2$ automatically obeys $\max_{i \in [n]} \operatorname{Inf}_i(A) \le j \, \lambda_{\max}(A)^2 \le d \eta^2$ (since $\operatorname{Inf}_i(A)/j$ is the squared $\ell_2$-norm of row $i$ of the $(1, j-1)$-unfolding), MOO (2010) + De–Servedio Theorem 7 immediately imply that every degree-$\ge 2$ inner polynomial in De–Servedio Theorem 9 is $\delta$-normal over $\{-1, 1\}^n$; splitting the remaining degree-$1$ inner polynomials into heavy variables plus $\delta$-normal linear tails (`[DGJSV09]`) yields the *qualitative* (and arbitrary-growth-function) Boolean BLY09 conjecture.
2. **Quantitative Gap & What This Proof Establishes Beyond De–Servedio (2014):**
   - In De–Servedio (2014), even the single-scale `Decompose-One-Wiener` (`Lemma 36` / STOC `Lemma 11`) projects orthogonally onto a non-orthogonal span of products, incurring an **exponential coefficient blow-up** $\sum_{j=1}^m c_j^2 \le (2^q/\eta)^{4(m-1)}$ with $m = O((4^q/\eta^2)\log(1/\varepsilon))$ at a *single* degree level—yielding a **height-$d$ tower of exponentials** when iterated across degrees $d, d-1, \dots, 1$. Their full `Regularize-Poly_\beta` (`Theorem 9`) has **non-primitive-recursive / Ackermann-type** bounds (as noted in `De–Mossel–Neeman`, `arXiv:1701.01485`, p. 2).
   - **Theorem 1** below proves the Boolean Regularization Conjecture of Ben-Eliezer–Lovett–Yadin directly over $\{-1, 1\}^n$ with **polynomial-in-$1/\delta$, polylogarithmic-in-$1/\tau$** bounds on $t$, $m$, and the $\ell_1$-coefficient weight $\mathrm{Coeff}(p)$:
     $$m \le C_d \, \delta^{-5(d-1)} \left(\ln\frac{2}{\delta\tau}\right)^{d-1}, \qquad t \le C_d \, \delta^{-(5d-3)} \left(\ln\frac{2}{\delta\tau}\right)^d, \qquad \mathrm{Coeff}(p) \le C_d \, \delta^{-(5d-3)/2} \left(\ln\frac{2}{\delta\tau}\right)^{d - 1/2}.$$
     This exponential-to-polynomial improvement relies on two new ingredients:
     1. A **fixed-step contraction-SVD energy decrement** ($\lambda_k = \sigma_k / \sqrt{\binom{r}{a}}$, Lemma 3.1) that avoids both disjoint-variable partitioning and non-orthogonal span projection, preserving $\sum_k \lambda_k^2 \le 1$ (zero coefficient blow-up!) while absorbing the lower-degree multilinear spillover $-(A_k B_k)^{<r}$ (bounded by $3^{r/2}\sqrt{K_2}$ via Bonami–Beckner hypercontractivity) into the induction on $d$.
     2. A **completely self-contained, $d$-independent invariance-and-normality bound** (Section 2): elementary finite-dimensional Gaussian integration by parts + 1D Stein's equation + finite-dimensional Hermite contraction expansion gives $d_{\mathrm{Kol}}(g(Z), N) \le 4^{r-1} \max_a \|T_g \otimes_a T_g\|_F$, which combined with 4th-order Lindeberg smoothing against the Lipschitz Gaussian CDF (avoiding Carbery–Wright anti-concentration entirely!) achieves influence threshold $\eta_r = \Theta_r(\delta^5)$ independent of $d$ (improving MOO's $\delta^{-(4d+1)}$).
   - **Theorem 2** gives a self-contained Boolean realization of the De–Servedio arbitrary-growth-function paradigm directly over $\{-1, 1\}^n$: for *any* non-increasing function $\Phi : \mathbb{N} \to (0, 1]$, we construct a Boolean decomposition where $g_1, \dots, g_m$ are **homogeneous, disjoint from $x_{i_1}, \dots, x_{i_t}$, pairwise orthonormal, and jointly $\Phi(t+m)$-close to $\mathcal{N}(0, I_m)$ in multivariate orthant CDF distance**, with $\|p(x_J, N)\|_2 \le \sqrt{2}(1 + \tau)$, overcoming the $\delta < \exp(-m^5)$ obstacle in `main.tex` L466–472 via an adaptive Hilbert-space Pythagorean band-closing argument and symmetric Löwdin orthonormalization.

---

### 0.4 Statements of Main Results

**Theorem 1 (Quantitative Polynomial-in-$1/\delta$ Boolean Polynomial Regularization).** *For every integer $d \ge 1$ there exists an explicit constant $C_d \ge 1$ (depending only on $d$) such that for all $\delta, \tau \in (0, 1)$, all integers $n \ge 1$, and every real multilinear polynomial $f : \{-1, 1\}^n \to \mathbb{R}$ of degree at most $d$ with $\|f\|_2 \le 1$, there exist:*
- *an integer $t \le C_d \, \delta^{-(5d-3)} \bigl(\ln\frac{2}{\delta\tau}\bigr)^d$ and distinct coordinates $x_{i_1}, \dots, x_{i_t}$ ($i_1, \dots, i_t \in [n]$),*
- *an integer $m \le C_d \, \delta^{-5(d-1)} \bigl(\ln\frac{2}{\delta\tau}\bigr)^{d-1}$ and homogeneous multilinear polynomials $g_1, \dots, g_m : \{-1, 1\}^n \to \mathbb{R}$ of degrees $d_1, \dots, d_m \in \{1, \dots, d\}$, each satisfying $\mathbb{E}[g_j] = 0$, $\mathbb{E}[g_j^2] = 1$, and $\delta$-normality over $\{-1, 1\}^n$,*
- *a real polynomial $p : \mathbb{R}^{t+m} \to \mathbb{R}$ of total degree at most $d$ (in fact, of weighted degree at most $d$ when each $x_{i_s}$ has weight $1$ and each $g_j$ has weight $d_j$) with $\ell_1$-coefficient weight*
  $$\mathrm{Coeff}(p) \le C_d \, \delta^{-(5d-3)/2} \left(\ln\frac{2}{\delta\tau}\right)^{d - 1/2},$$
- *and a multilinear error polynomial $e : \{-1, 1\}^n \to \mathbb{R}$ of degree at most $d$ with $\|e\|_2 < \tau$,*

*such that for all $x \in \{-1, 1\}^n$,*
$$f(x) = p\bigl(x_{i_1}, \dots, x_{i_t}, g_1(x), \dots, g_m(x)\bigr) + e(x).$$

**Theorem 2 (Strong Jointly $\Phi(t+m)$-Normal & Disjoint Boolean Regularization).** *For every integer $d \ge 1$, every $\tau \in (0, 1)$, and every non-increasing function $\Phi : \mathbb{N} \to (0, 1)$, there exists an explicit bound $M = M(d, \tau, \Phi) \in \mathbb{N}$ (independent of $n$) such that every degree-$\le d$ real multilinear polynomial $f : \{-1, 1\}^n \to \mathbb{R}$ with $\|f\|_2 \le 1$ admits a decomposition*
$$f(x) = p\bigl(x_{i_1}, \dots, x_{i_t}, g_1(x), \dots, g_m(x)\bigr) + e(x) \qquad (\forall x \in \{-1, 1\}^n)$$
*such that $t + m \le M$, $\deg(p) \le d$ (weighted degree $\le d$), $\deg(e) \le d$, $\|e\|_2 < \tau$, and:*
1. *(Disjointness & orthonormality)* *Each $g_j$ is homogeneous multilinear of degree $d_j \in \{1, \dots, d\}$ supported strictly on $[n] \setminus \{i_1, \dots, i_t\}$, with $\mathbb{E}[g_j] = 0$ and $\mathbb{E}[g_j g_k] = \delta_{jk}$ for all $j, k \in [m]$; in particular, $(g_1(x), \dots, g_m(x))$ is statistically independent of $(x_{i_1}, \dots, x_{i_t})$.*
2. *(Joint multivariate $\Phi(t+m)$-normality)* *Let $N = (N_1, \dots, N_m) \sim \mathcal{N}(0, I_m)$. Then for every $u = (u_1, \dots, u_m) \in \mathbb{R}^m$,*
   $$\Bigl|\Pr_{x \sim \{-1,1\}^n}\bigl[g_1(x) \le u_1, \dots, g_m(x) \le u_m\bigr] - \prod_{j=1}^m \Phi_{\mathcal{N}}(u_j)\Bigr| < \Phi(t + m),$$
   *where $\Phi_{\mathcal{N}}(u) = \Pr[N_1 \le u]$. In particular, every individual $g_j$ is strictly $\Phi(t+m)$-normal (since the multivariate proof establishes the strict bound $< \frac{13}{15}\Phi(t+m)$, and each $g_j$ also satisfies Proposition 2.4 directly).*
3. *(Non-cancellation)* *With $x_J \sim \operatorname{Unif}(\{-1, 1\}^t)$ independent of $N \sim \mathcal{N}(0, I_m)$,*
   $$\|p(x_J, N)\|_2 \le \sqrt{2}\, (1 + \tau).$$

*(Note: When $m = 0$, conditions (1)–(2) hold vacuously and condition (3) gives $\|p(x_J)\|_2 = \|f - e\|_2 \le 1 + \tau \le \sqrt{2}(1+\tau)$.)*

---

## 1. Preliminaries and Exact Notation

### 1.1 Multilinear Polynomials, Influences, and Tensors

Equip $\{-1, 1\}^n$ with the uniform probability measure. Every function $f : \{-1, 1\}^n \to \mathbb{R}$ of degree at most $d$ has a unique multilinear Fourier–Walsh expansion
$$f(x) = \sum_{\substack{S \subseteq [n] \\ |S| \le d}} \widehat{f}(S) \chi_S(x), \qquad \chi_S(x) := \prod_{i \in S} x_i,$$
with $\langle f, g \rangle := \mathbb{E}_x[f(x) g(x)] = \sum_S \widehat{f}(S) \widehat{g}(S)$ and $\|f\|_p := (\mathbb{E}_x[|f(x)|^p])^{1/p}$. Let $f^{=r}(x) := \sum_{|S|=r} \widehat{f}(S) \chi_S(x)$ denote the homogeneous degree-$r$ part and $f^{<r} := \sum_{s=0}^{r-1} f^{=s}$. For $i \in [n]$, the discrete partial derivative and influence are
$$D_i f(x) := \frac{f(x^{(i \to 1)}) - f(x^{(i \to -1)})}{2} = \sum_{S \ni i} \widehat{f}(S) \chi_{S \setminus \{i\}}(x), \qquad \operatorname{Inf}_i(f) := \|D_i f\|_2^2 = \sum_{S \ni i} \widehat{f}(S)^2.$$
Note that $D_i f$ does not depend on $x_i$, $f(x) = x_i D_i f(x) + (f(x) - x_i D_i f(x))$ is an orthogonal decomposition, and for homogeneous degree-$r$ $g$, $\sum_{i=1}^n \operatorname{Inf}_i(g) = r \|g\|_2^2$. Notice also that for any multilinear polynomial $g(x)$ viewed on $\mathbb{R}^n$, $\partial_i g(z) = D_i g(z)$ identically, $\partial_i^2 g(z) \equiv 0$, and when $Z \sim \mathcal{N}(0, I_n)$ we have $\mathbb{E}[g(Z)^2] = \sum_S \widehat{g}(S)^2 = \mathbb{E}_x[g(x)^2]$ and $\mathbb{E}[g(Z) h(Z)] = \mathbb{E}_x[g(x) h(x)]$ for any two multilinear polynomials $g, h$.

To every homogeneous degree-$r$ multilinear polynomial $h(x) = \sum_{|S|=r} \widehat{h}(S) \chi_S(x)$ ($r \ge 1$) we associate its **symmetric, diagonal-free $r$-tensor** $T_h \in (\mathbb{R}^n)^{\otimes r}$ defined by
$$(T_h)_{i_1, \dots, i_r} := \begin{cases} \dfrac{1}{\sqrt{r!}} \widehat{h}(\{i_1, \dots, i_r\}) & \text{if } i_1, \dots, i_r \text{ are pairwise distinct}, \\ 0 & \text{otherwise.} \end{cases}$$
Then $h(x) = \frac{1}{\sqrt{r!}} \sum_{i_1, \dots, i_r \in [n]} (T_h)_{i_1, \dots, i_r} x_{i_1} \cdots x_{i_r}$ and
$$\|T_h\|_F^2 = \sum_{i_1, \dots, i_r \in [n]} (T_h)_{i_1, \dots, i_r}^2 = \sum_{|S|=r} r! \cdot \frac{\widehat{h}(S)^2}{r!} = \|h\|_2^2.$$
For tensors $T_1 \in (\mathbb{R}^n)^{\otimes d_1}$ and $T_2 \in (\mathbb{R}^n)^{\otimes d_2}$ and any $1 \le a \le \min(d_1, d_2)$, the **$a$-th contraction** $T_1 \otimes_a T_2 \in (\mathbb{R}^n)^{\otimes (d_1 + d_2 - 2a)}$ is
$$(T_1 \otimes_a T_2)_{I, J} := \sum_{K \in [n]^a} (T_1)_{K, I} (T_2)_{K, J}, \qquad I \in [n]^{d_1 - a},\; J \in [n]^{d_2 - a}.$$
For $1 \le a \le r - 1$, let $M_a(T) \in \mathbb{R}^{n^a \times n^{r-a}}$ be the **$a$-vs-$(r-a)$ matricization** $(M_a(T))_{K, J} := T_{K, J}$. Then $\|M_a(T)\|_F = \|T\|_F$ and $M_a(T)^T M_a(T) = T \otimes_a T$, so if $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$ are the singular values of $M_a(T)$,
$$\|T \otimes_a T\|_F^2 = \sum_k \sigma_k^4 \le \sigma_1^2 \sum_k \sigma_k^2 = \sigma_1^2 \|T\|_F^2,$$
and submultiplicativity of the Frobenius norm gives $\|T_1 \otimes_a T_2\|_F = \|M_a(T_1)^T M_a(T_2)\|_F \le \|T_1\|_F \|T_2\|_F$.

### 1.2 Mixed Hypercontractivity and Kolmogorov Distance Equivalence

We use the standard **hypercontractive inequality** (Bonami 1970; Nelson 1973; Beckner 1975; Mossel–O'Donnell–Oleszkiewicz 2010, Proposition 3.16): both $\operatorname{Unif}(\{-1, 1\})$ and $\mathcal{N}(0, 1)$ are $(2, q, (q-1)^{-1/2})$-hypercontractive for every $q \ge 2$, and hypercontractivity tensorizes across independent coordinates. Consequently, for any multilinear polynomial $P(W_1, \dots, W_n)$ of degree at most $r$ in independent random variables $W_i$ each distributed as $\operatorname{Unif}(\{-1, 1\})$ or $\mathcal{N}(0, 1)$,
$$\|P\|_q \le (q - 1)^{r/2} \|P\|_2 \qquad (\forall q \ge 2). \tag{1.1}$$
In particular, $\|P\|_4 \le 3^{r/2} \|P\|_2$ and $\mathbb{E}[P^4] \le 9^r \mathbb{E}[P^2]^2$.

For a polynomial $p(z_1, \dots, z_N) = \sum_{\alpha \in \mathbb{Z}_{\ge 0}^N} c_\alpha z^\alpha$, define its $\ell_1$-coefficient weight $\mathrm{Coeff}(p) := \sum_\alpha |c_\alpha|$; clearly $\mathrm{Coeff}(p_1 + p_2) \le \mathrm{Coeff}(p_1) + \mathrm{Coeff}(p_2)$ and $\mathrm{Coeff}(p_1 p_2) \le \mathrm{Coeff}(p_1)\mathrm{Coeff}(p_2)$.

Finally, for any real random variable $X$ and $N \sim \mathcal{N}(0, 1)$ with continuous CDF $\Phi_{\mathcal{N}}(t) = \Pr[N \le t]$, we have $\Pr[X \ge t] - \Pr[N \ge t] = \lim_{\varepsilon \downarrow 0} (\Phi_{\mathcal{N}}(t-\varepsilon) - \Pr[X \le t - \varepsilon])$, whence
$$\sup_{t \in \mathbb{R}} \bigl|\Pr[X \ge t] - \Pr[N \ge t]\bigr| = \sup_{t \in \mathbb{R}} \bigl|\Pr[X \le t] - \Phi_{\mathcal{N}}(t)\bigr| =: d_{\mathrm{Kol}}(X, N). \tag{1.2}$$
Thus proving $d_{\mathrm{Kol}}(g(x), N) < \delta$ establishes $\delta$-normality of $g$ in the strict sense of `main.tex` L430.

---

## 2. Self-Contained Boolean Normality via Stein–IBP and $C^4$ Lindeberg Smoothing

### Lemma 2.1 (Explicit $C^4$ Monotone Cutoff Spline)

*Define $\psi : \mathbb{R} \to [0, 1]$ by $\psi(u) = 1$ for $u \le 0$, $\psi(u) = 0$ for $u \ge 1$, and*
$$\psi(u) := 1 - 630 \int_0^u s^4 (1 - s)^4 \, ds \qquad \text{for } u \in [0, 1].$$
*Then $\psi \in C^4(\mathbb{R})$ is non-increasing, satisfies $\mathbf{1}_{(-\infty, 0]}(u) \le \psi(u) \le \mathbf{1}_{(-\infty, 1]}(u)$ for all $u \in \mathbb{R}$, and its derivatives obey the global bounds*
$$\|\psi'\|_\infty \le 3, \qquad \|\psi''\|_\infty \le 40, \qquad \|\psi'''\|_\infty \le 480, \qquad \|\psi^{(4)}\|_\infty \le 2835.$$

*Proof.* Since $\int_0^1 s^4 (1-s)^4 \, ds = \mathrm{B}(5, 5) = \frac{4! 4!}{9!} = \frac{576}{362880} = \frac{1}{630}$, we have $\psi(0) = 1$, $\psi(1) = 0$, and $\psi'(u) = -630 u^4 (1-u)^4 \le 0$ on $[0, 1]$. Write $v := u(1-u) \in [0, \frac{1}{4}]$ and $w := 1 - 2u \in [-1, 1]$, noting that $\frac{dv}{du} = w$, $\frac{dw}{du} = -2$, and $w^2 = 1 - 4v$. Differentiating successively on $(0, 1)$:
$$\psi'(u) = -630 v^4, \qquad \psi''(u) = -2520 v^3 w,$$
$$\psi'''(u) = -2520\bigl(3 v^2 w^2 - 2 v^3\bigr) = -2520 v^2 (3 - 14 v),$$
$$\psi^{(4)}(u) = -2520 w (6 v - 42 v^2) = -15120 w v (1 - 7v).$$
All four derivatives vanish at $u = 0$ and $u = 1$ (since $v = 0$ there), so $\psi \in C^4(\mathbb{R})$. Using $v \in [0, \frac{1}{4}]$ and $|w| \le 1$:
- $|\psi'(u)| \le 630 \cdot 4^{-4} = \frac{315}{128} < 3$;
- $|\psi''(u)| \le 2520 \cdot 4^{-3} = \frac{315}{8} < 40$;
- $|3 - 14v| \le 3$ on $[0, \frac{1}{4}]$, so $|\psi'''(u)| \le 2520 \cdot 4^{-2} \cdot 3 = \frac{945}{2} < 480$;
- on $[0, \frac{1}{7}]$ we have $0 \le v(1-7v) \le \frac{1}{28} < \frac{3}{16}$, and on $[\frac{1}{7}, \frac{1}{4}]$ we have $0 \le v(7v-1) \le \frac{1}{4}\cdot\frac{3}{4} = \frac{3}{16}$, so $|\psi^{(4)}(u)| \le 15120 \cdot \frac{3}{16} = 2835$. $\square$

### Lemma 2.2 (Elementary Stein Equation & Multilinear Gaussian Integration by Parts)

1. *(1D Stein bound)* *For any $C^1$ function $h : \mathbb{R} \to [0, 1]$ with $\mu := \mathbb{E}[h(N)]$, define*
   $$\phi_h(w) := e^{w^2/2} \int_{-\infty}^w (h(u) - \mu) e^{-u^2/2} \, du = -e^{w^2/2} \int_w^\infty (h(u) - \mu) e^{-u^2/2} \, du.$$
   *Then $\phi_h \in C^2(\mathbb{R})$ solves $\phi_h'(w) - w \phi_h(w) = h(w) - \mu$ on $\mathbb{R}$, with $\|\phi_h\|_\infty \le \sqrt{\pi/2}$ and $\|\phi_h'\|_\infty \le 1$.*
2. *(Multivariate OU Stein bound)* *For any $h \in C^2(\mathbb{R}^m)$ with bounded derivatives up to order $2$, let $N \sim \mathcal{N}(0, I_m)$ and define*
   $$f_h(w) := -\int_0^\infty \bigl(\mathbb{E}_N\bigl[h(e^{-s} w + \sqrt{1 - e^{-2s}} N)\bigr] - \mathbb{E}[h(N)]\bigr) \, ds.$$
   *Then $f_h \in C^2(\mathbb{R}^m)$ satisfies $\Delta f_h(w) - w \cdot \nabla f_h(w) = h(w) - \mathbb{E}[h(N)]$ on $\mathbb{R}^m$, with $\|\partial_j f_h\|_\infty \le \|\partial_j h\|_\infty$ and $\|\partial_{jk} f_h\|_\infty \le \frac{1}{2} \|\partial_{jk} h\|_\infty$ for all $j, k \in [m]$.*
3. *(Multilinear Gaussian IBP)* *Let $g_1, \dots, g_m : \mathbb{R}^n \to \mathbb{R}$ be homogeneous multilinear polynomials of degrees $r_1, \dots, r_m \ge 1$, set $G(z) := (g_1(z), \dots, g_m(z))$, and let $Z \sim \mathcal{N}(0, I_n)$. For any $\varphi \in C^1(\mathbb{R}^m)$ whose value and first partial derivatives have at most polynomial growth, and any $j \in [m]$,*
   $$\mathbb{E}\bigl[g_j(Z)\, \varphi(G(Z))\bigr] = \sum_{k=1}^m \mathbb{E}\!\left[(\partial_k \varphi)(G(Z)) \cdot \frac{1}{r_j} \langle \nabla g_j(Z), \nabla g_k(Z) \rangle\right]. \tag{2.1}$$

*Proof.*
(1) The two integral representations agree because $\int_{-\infty}^\infty (h(u) - \mu) e^{-u^2/2} du = 0$. Differentiating yields $\phi_h'(w) = w \phi_h(w) + h(w) - \mu$. For $w \ge 0$, Mills's ratio gives $r(w) := w e^{w^2/2} \int_w^\infty e^{-u^2/2} du \le w e^{w^2/2} \int_w^\infty \frac{u}{w} e^{-u^2/2} du = 1$, and $e^{w^2/2} \int_w^\infty e^{-u^2/2} du = \int_0^\infty e^{-ws - s^2/2} ds \le \int_0^\infty e^{-s^2/2} ds = \sqrt{\pi/2}$, giving $|\phi_h(w)| \le \sqrt{\pi/2}$. Since $-\mu \le h(u) - \mu \le 1 - \mu$ and $w \ge 0$, we get $-(1-\mu) r(w) \le w \phi_h(w) \le \mu r(w)$. Adding $h(w) - \mu \in [-\mu, 1-\mu]$ gives
$$-1 = -(1-\mu) - \mu \le -(1-\mu) r(w) - \mu \le \phi_h'(w) \le \mu r(w) + (1-\mu) \le \mu + (1-\mu) = 1.$$
For $w < 0$, the identical argument on $\int_{-\infty}^w$ with $r(-w) \in [0, 1]$ gives $|\phi_h(w)| \le \sqrt{\pi/2}$ and $|\phi_h'(w)| \le 1$.

(2) Let $P_s h(w) := \mathbb{E}_N[h(e^{-s} w + \sqrt{1 - e^{-2s}} N)]$. Since $h$ is Lipschitz, $|P_s h(w) - \mathbb{E}[h(N)]| \le \|\nabla h\|_\infty e^{-s} (\|w\|_2 + \mathbb{E}\|N\|_2)$ (using $1 - \sqrt{1-e^{-2s}} \le e^{-2s} \le e^{-s}$), so $f_h$ converges absolutely. Dominated convergence justifies differentiating under the integral sign twice:
$$\partial_j f_h(w) = -\int_0^\infty e^{-s} \mathbb{E}[(\partial_j h)(e^{-s} w + \sqrt{1-e^{-2s}} N)] \, ds, \qquad \partial_{jk} f_h(w) = -\int_0^\infty e^{-2s} \mathbb{E}[(\partial_{jk} h)(e^{-s} w + \sqrt{1-e^{-2s}} N)] \, ds,$$
yielding $\|\partial_j f_h\|_\infty \le \|\partial_j h\|_\infty$ and $\|\partial_{jk} f_h\|_\infty \le \frac{1}{2}\|\partial_{jk} h\|_\infty$. For $s > 0$, differentiating $P_s h(w)$ in $s$ and applying 1D Gaussian integration by parts $\mathbb{E}[N_j \psi(N)] = \mathbb{E}[\partial_j \psi(N)]$ gives
$$\frac{\partial}{\partial s} P_s h(w) = \mathbb{E}\!\left[\nabla h(\dots) \cdot \left(-e^{-s} w + \frac{e^{-2s}}{\sqrt{1 - e^{-2s}}} N\right)\right] = -w \cdot \nabla(P_s h)(w) + \Delta(P_s h)(w).$$
Integrating over $s \in (0, \infty)$ gives $\mathbb{E}[h(N)] - h(w) = -(\Delta f_h(w) - w \cdot \nabla f_h(w))$.

(3) Since $g_j$ is homogeneous of degree $r_j$, Euler's identity gives $g_j(Z) = \frac{1}{r_j} \sum_{i=1}^n Z_i \, \partial_i g_j(Z)$. Since $g_j$ is multilinear, $\partial_i^2 g_j \equiv 0$. Applying 1D Gaussian integration by parts in $Z_i$ (valid because all factors have at most polynomial growth against $e^{-z_i^2/2}$) yields
$$\mathbb{E}\bigl[g_j(Z)\,\varphi(G(Z))\bigr] = \frac{1}{r_j} \sum_{i=1}^n \mathbb{E}\!\left[\partial_i\Bigl((\partial_i g_j(Z))\,\varphi(G(Z))\Bigr)\right] = \frac{1}{r_j} \sum_{i=1}^n \mathbb{E}\!\left[\partial_i g_j(Z) \sum_{k=1}^m (\partial_k \varphi)(G(Z))\, \partial_i g_k(Z)\right],$$
which is (2.1). $\square$

### Lemma 2.3 (Self-Contained Hermite Contraction Variance Bound & Cross-Contraction Domination)

*Let $g_1, g_2 : \mathbb{R}^n \to \mathbb{R}$ be homogeneous multilinear polynomials of degrees $d_1, d_2 \ge 1$ with $\|g_1\|_2 = \|g_2\|_2 = 1$, symmetric diagonal-free tensors $T_1, T_2$, and $\mathbb{E}[g_1(Z) g_2(Z)] = \delta_{12} \in \{0, 1\}$ (meaning either $g_1 = g_2$ with $\delta_{12} = 1$, or $\langle g_1, g_2 \rangle = 0$ with $\delta_{12} = 0$). Set $M_{12}(Z) := \frac{1}{d_1} \langle \nabla g_1(Z), \nabla g_2(Z) \rangle$. Then:*
1. $\mathbb{E}[M_{12}(Z)] = \delta_{12}$.
2. *The variance of $M_{12}(Z)$ satisfies*
   $$\operatorname{Var}\!\bigl(M_{12}(Z)\bigr) \le \sum_{\substack{1 \le a \le \min(d_1, d_2) \\ (a, d_1, d_2) \ne (d_1, d_1, d_1)}} \frac{d_2}{d_1} \binom{d_1 - 1}{a - 1} \binom{d_2 - 1}{a - 1} \binom{d_1 + d_2 - 2a}{d_1 - a} \|T_1 \otimes_a T_2\|_F^2. \tag{2.2}$$
   *In particular, when $g_1 = g_2 = g$ of degree $r \ge 2$ with tensor $T$,*
   $$\operatorname{Var}\!\left(\frac{1}{r}\|\nabla g(Z)\|_2^2\right) \le \sum_{a=1}^{r-1} \binom{2r - 2a}{r - a} \binom{r - 1}{a - 1}^2 \|T \otimes_a T\|_F^2 \le 16^{r-1} \max_{1 \le a \le r-1} \|T \otimes_a T\|_F^2. \tag{2.3}$$
3. *(Cross-contraction domination)* *For every $1 \le a \le \min(d_1, d_2)$ with $(a, d_1, d_2) \ne (d_1, d_1, d_1)$,*
   - *if $1 \le a < \min(d_1, d_2)$:* $\|T_1 \otimes_a T_2\|_F^2 \le \|T_1 \otimes_{d_1 - a} T_1\|_F \, \|T_2 \otimes_{d_2 - a} T_2\|_F$;
   - *if $a = d_1 < d_2$:* $\|T_1 \otimes_{d_1} T_2\|_F^2 \le \|T_2 \otimes_{d_2 - d_1} T_2\|_F$;
   - *if $a = d_2 < d_1$:* $\|T_1 \otimes_{d_2} T_2\|_F^2 \le \|T_1 \otimes_{d_1 - d_2} T_1\|_F$.

   *Hence if $\max_{1 \le b \le d_\ell - 1} \|T_\ell \otimes_b T_\ell\|_F^2 \le \gamma \in (0, 1]$ for each $\ell \in \{1, 2\}$ with $d_\ell \ge 2$, and $d_1, d_2 \le d$, then $\operatorname{Var}(M_{12}(Z)) \le d \cdot 16^{d-1} \sqrt{\gamma}$.*

*Proof.*
(1) If $d_1 \ne d_2$, then $\partial_k g_1$ (degree $d_1 - 1$) and $\partial_k g_2$ (degree $d_2 - 1$) are orthogonal, so $\mathbb{E}[M_{12}(Z)] = 0 = \delta_{12}$. If $d_1 = d_2$, then $\mathbb{E}[M_{12}(Z)] = \frac{1}{d_1} \sum_{k=1}^n \sum_{S \ni k} \widehat{g}_1(S)\widehat{g}_2(S) = \sum_{|S|=d_1} \widehat{g}_1(S)\widehat{g}_2(S) = \langle g_1, g_2 \rangle = \delta_{12}$.

(2) Differentiating $g_\ell(Z) = \frac{1}{\sqrt{d_\ell!}} \sum_{i_1, \dots, i_{d_\ell}} (T_\ell)_{i_1, \dots, i_{d_\ell}} Z_{i_1} \cdots Z_{i_{d_\ell}}$ gives $\partial_k g_\ell(Z) = \frac{d_\ell}{\sqrt{d_\ell!}} \sum_{I \in [n]^{d_\ell - 1}} (T_\ell)_{k, I} Z_I$ (by symmetry of $T_\ell$). Hence
$$M_{12}(Z) = \sqrt{\frac{d_2}{d_1 (d_1 - 1)!(d_2 - 1)!}} \sum_{k=1}^n \sum_{\substack{I \in [n]^{d_1 - 1} \\ J \in [n]^{d_2 - 1}}} (T_1)_{k, I} (T_2)_{k, J} Z_I Z_J.$$
Let $H_0(z) = 1$, $H_1(z) = z$, $H_2(z) = z^2 - 1$ be the probabilists' Hermite polynomials, so $H_\alpha(Z) := \prod_{i=1}^n H_{\alpha_i}(Z_i)$ are orthogonal in $L^2(\mathcal{N}(0, I_n))$ with $\mathbb{E}[H_\alpha(Z)^2] = \alpha! := \prod_{i=1}^n \alpha_i!$. Whenever $(T_1)_{k,I}(T_2)_{k,J} \ne 0$, the coordinates of $I$ are pairwise distinct and the coordinates of $J$ are pairwise distinct (and neither contains $k$). Writing $Z_u^2 = 1 + H_2(Z_u)$ for every $u \in I \cap J$ (treating $I, J$ as sets of size $d_1 - 1, d_2 - 1$) gives
$$Z_I Z_J = \sum_{K \subseteq I \cap J} \left(\prod_{u \in K} H_2(Z_u)\right) \left(\prod_{v \in I \triangle J} H_1(Z_v)\right).$$
Regroup by $q := |(I \cap J) \setminus K| \in \{0, 1, \dots, \min(d_1, d_2) - 1\}$ and set $a := q + 1 \in \{1, \dots, \min(d_1, d_2)\}$, $m_1 := d_1 - a$, $m_2 := d_2 - a$. Each resulting Hermite basis term $H_\alpha(Z)$ has $\alpha \in \{0, 1, 2\}^n$ and degree $|\alpha| = 2|K| + |I \triangle J| = m_1 + m_2$. Let $A_2(\alpha) := \{i : \alpha_i = 2\}$ (size $s_2 \le \min(m_1, m_2)$) and $A_1(\alpha) := \{i : \alpha_i = 1\}$ (size $m_1 + m_2 - 2 s_2$). A tuple pair $(I, J)$ contributes to $H_\alpha(Z)$ precisely when $K = A_2$, $L := (I \cap J) \setminus K$ is a $q$-element subset disjoint from $A_2 \cup A_1$, and $A_1 = B_1 \sqcup B_2$ with $|B_1| = m_1 - s_2$, $|B_2| = m_2 - s_2$, where the underlying set of $I$ is $L \cup A_2 \cup B_1$ and that of $J$ is $L \cup A_2 \cup B_2$. Since $T_1, T_2$ are symmetric and diagonal-free, there are $(d_1-1)!(d_2-1)!$ orderings of $(I, J)$ for each $(L, B_1, B_2)$, and summing over $q$-sets $L$ equals $\frac{1}{q!} \sum_{L \in [n]^q}$ (any overlap with $A_2 \cup A_1 \cup \{k\}$ vanishes automatically by diagonal-freeness). Thus the Hermite coefficient $c_\alpha$ of $H_\alpha(Z)$ in $M_{12}(Z)$ is
$$c_\alpha = \sqrt{\frac{d_2}{d_1 (d_1-1)!(d_2-1)!}} \cdot \frac{(d_1-1)!(d_2-1)!}{(a-1)!} \sum_{\substack{B_1 \sqcup B_2 = A_1 \\ |B_1| = m_1 - s_2}} (T_1 \otimes_a T_2)_{(A_2, B_1), \, (A_2, B_2)}.$$
When $m_1 + m_2 = 0$ (i.e., $a = d_1 = d_2$), this gives the constant term $\alpha = 0$, which is $\mathbb{E}[M_{12}(Z)]$. For every other $a$ (so $m_1 + m_2 \ge 1$), the sum over partitions $(B_1, B_2)$ has $\binom{m_1 + m_2 - 2s_2}{m_1 - s_2}$ terms. By Cauchy–Schwarz,
$$c_\alpha^2 \le \frac{d_2}{d_1} \cdot \frac{(d_1-1)!(d_2-1)!}{((a-1)!)^2} \binom{m_1 + m_2 - 2s_2}{m_1 - s_2} \sum_{\substack{B_1 \sqcup B_2 = A_1 \\ |B_1| = m_1 - s_2}} \bigl|(T_1 \otimes_a T_2)_{(A_2, B_1), (A_2, B_2)}\bigr|^2.$$
Notice that $\alpha! = 2^{s_2}$, and for every integer $k_1, k_2 \ge 1$, $(k_1+k_2)(k_1+k_2-1) - 2k_1 k_2 = k_1(k_1-1) + k_2(k_2-1) \ge 0$, so
$$2 \cdot \frac{\binom{k_1+k_2-2}{k_1-1}}{\binom{k_1+k_2}{k_1}} = \frac{2 k_1 k_2}{(k_1+k_2)(k_1+k_2-1)} \le 1.$$
By induction on $s_2 \in \{0, \dots, \min(m_1, m_2)\}$, this yields $2^{s_2} \binom{m_1 + m_2 - 2s_2}{m_1 - s_2} \le \binom{m_1 + m_2}{m_1}$. Moreover, as we sum over all unordered sets $A_2$ of size $s_2$ and ordered disjoint sets $(B_1, B_2)$ of sizes $(m_1 - s_2, m_2 - s_2)$ disjoint from $A_2$, each triple $(A_2, B_1, B_2)$ corresponds to exactly $m_1! m_2!$ ordered tuple pairs $(U, W) \in [n]^{m_1} \times [n]^{m_2}$ with $|U \cap W| = s_2$ (and distinct entries within $U$ and within $W$). Summing $\alpha! c_\alpha^2$ over all $|\alpha| = m_1 + m_2$ therefore gives
$$\sum_{\substack{\alpha \in \{0,1,2\}^n \\ |\alpha| = m_1 + m_2}} \alpha! \, c_\alpha^2 \le \frac{d_2}{d_1} \cdot \frac{(d_1-1)!(d_2-1)!}{((a-1)!)^2 m_1! m_2!} \binom{m_1 + m_2}{m_1} \|T_1 \otimes_a T_2\|_F^2 = \frac{d_2}{d_1} \binom{d_1-1}{a-1}\binom{d_2-1}{a-1}\binom{d_1+d_2-2a}{d_1-a} \|T_1 \otimes_a T_2\|_F^2.$$
Summing over all $a$ with $m_1 + m_2 \ge 1$ proves (2.2) (note that distinct values of $a$ yield distinct Hermite degrees $m_1 + m_2 = d_1 + d_2 - 2a$, so the corresponding chaos components are pairwise orthogonal!). For (2.3), when $d_1 = d_2 = r$, $\binom{2r-2a}{r-a} \le 4^{r-a} \le 4^{r-1}$ and $\sum_{a=1}^{r-1} \binom{r-1}{a-1}^2 < \binom{2r-2}{r-1} \le 4^{r-1}$, giving the factor $16^{r-1}$.

(3) By direct expansion of the Frobenius norm squared,
$$\|T_1 \otimes_a T_2\|_F^2 = \sum_{I \in [n]^{d_1-a}, \, J \in [n]^{d_2-a}} \sum_{K, K' \in [n]^a} (T_1)_{K, I} (T_2)_{K, J} (T_1)_{K', I} (T_2)_{K', J} = \sum_{K, K' \in [n]^a} (T_1 \otimes_{d_1-a} T_1)_{K, K'} (T_2 \otimes_{d_2-a} T_2)_{K, K'}.$$
Applying Cauchy–Schwarz over $(K, K') \in [n]^{2a}$ gives:
- for $1 \le a < \min(d_1, d_2)$: $\|T_1 \otimes_a T_2\|_F^2 \le \|T_1 \otimes_{d_1-a} T_1\|_F \, \|T_2 \otimes_{d_2-a} T_2\|_F$ (both self-contractions are nontrivial since $1 \le d_\ell - a \le d_\ell - 1$);
- for $a = d_1 < d_2$: $T_1 \otimes_0 T_1 = T_1 \otimes T_1$ has $\|T_1 \otimes T_1\|_F = \|T_1\|_F^2 = 1$, so $\|T_1 \otimes_{d_1} T_2\|_F^2 \le \|T_2 \otimes_{d_2 - d_1} T_2\|_F$ (nontrivial since $1 \le d_2 - d_1 \le d_2 - 1$);
- symmetrically for $a = d_2 < d_1$.

Hence every term $\|T_1 \otimes_a T_2\|_F^2$ in (2.2) is at most $\sqrt{\gamma}$ (since $\gamma \le \sqrt{\gamma}$ for $\gamma \in (0, 1]$). Finally, in (2.2), $\frac{d_2}{d_1} \le d$, $\binom{d_1+d_2-2a}{d_1-a} \le 2^{d_1+d_2-2}$, and $\sum_{a=1}^{\min(d_1,d_2)} \binom{d_1-1}{a-1}\binom{d_2-1}{a-1} \le 2^{d_1-1} \cdot 2^{d_2-1}$, so the sum of coefficients in (2.2) is at most $d \cdot 4^{d_1+d_2-2} \le d \cdot 16^{d-1}$. $\square$

### Proposition 2.4 (Univariate Boolean $\delta$-Normality with $d$-Independent Influence Exponent $\delta^{-5}$)

*Let $g : \{-1, 1\}^n \to \mathbb{R}$ be a homogeneous multilinear polynomial of degree $r \ge 1$ with $\|g\|_2 = 1$ and symmetric diagonal-free tensor $T$. Let $\delta \in (0, 1)$.*
1. *If $r = 1$ and $\max_{i \in [n]} \operatorname{Inf}_i(g) \le \eta_1 := \delta^2 / 4$, then $d_{\mathrm{Kol}}(g(x), N) \le \frac{\delta}{2} < \delta$, so $g$ is $\delta$-normal.*
2. *If $r \ge 2$ and*
   $$\max_{1 \le a \le r-1} \|T \otimes_a T\|_F^2 \le \gamma_r := \frac{\delta^2}{9 \cdot 16^{r-1}} \qquad \text{and} \qquad \max_{i \in [n]} \operatorname{Inf}_i(g) \le \eta_r := \frac{\delta^5}{24000 \, r \, 9^{r-1}}, \tag{2.4}$$
   *then $d_{\mathrm{Kol}}(g(x), N) < \frac{13}{15} \delta < \delta$, so $g$ is $\delta$-normal.*
   *(Remark: For $r = 1$, the self-contained proof of (2) below also yields $d_{\mathrm{Kol}}(g(x), N) < \delta$ whenever $\max_i \operatorname{Inf}_i(g) \le \eta_1^{\mathrm{sc}} := \frac{\delta^5}{24000}$, without citing Berry–Esseen.)*

*Proof.*
(1) For $r = 1$, $g(x) = \sum_{i=1}^n w_i x_i$ with $\sum_{i=1}^n w_i^2 = 1$ and $\max_i |w_i| \le \delta/2$. By the classical Berry–Esseen theorem for independent non-identically distributed summands (Esseen 1942; Shevtsova 2010, with constant $C_{\mathrm{BE}} \le 0.5600 < 1$), $d_{\mathrm{Kol}}(g(x), N) \le \sum_{i=1}^n |w_i|^3 \le (\max_i |w_i|) \sum_{i=1}^n w_i^2 \le \frac{\delta}{2} < \delta$.

(2) **Step A (Gaussian Kolmogorov distance).** Let $Z \sim \mathcal{N}(0, I_n)$. For any $C^1$ function $h : \mathbb{R} \to [0, 1]$, let $\phi_h$ be the Stein solution from Lemma 2.2(1). By Lemma 2.2(3) (with $m=1$) and $\mathbb{E}[\frac{1}{r}\|\nabla g(Z)\|_2^2] = 1$,
$$\bigl|\mathbb{E}[h(g(Z))] - \mathbb{E}[h(N)]\bigr| = \left|\mathbb{E}\!\left[\phi_h'(g(Z))\left(1 - \frac{1}{r}\|\nabla g(Z)\|_2^2\right)\right]\right| \le \sqrt{\operatorname{Var}\!\left(\frac{1}{r}\|\nabla g(Z)\|_2^2\right)} \le 4^{r-1} \max_{1 \le a \le r-1} \|T \otimes_a T\|_F \le \frac{\delta}{3},$$
using $\|\phi_h'\|_\infty \le 1$, Cauchy–Schwarz, and (2.3). For any $t \in \mathbb{R}$ and any $s > 0$, applying this to $h(u) = \psi((u-t)/s)$ (Lemma 2.1) yields $\Pr[g(Z) \le t] \le \mathbb{E}[h(g(Z))] \le \Phi_{\mathcal{N}}(t + s) + \frac{\delta}{3}$; letting $s \downarrow 0$ and arguing symmetrically with $\psi((u - (t - s))/s)$ gives
$$d_{\mathrm{Kol}}(g(Z), N) \le \frac{\delta}{3}. \tag{2.5}$$

**Step B ($C^4$ Lindeberg replacement).** Fix $t \in \mathbb{R}$, set $\varepsilon := \delta / 2$, and let $h_{t, \varepsilon}(u) := \psi((u-t)/\varepsilon)$ (Lemma 2.1), so $\|h_{t, \varepsilon}^{(4)}\|_\infty \le 2835 / \varepsilon^4$. Let $W^{(0)} := Z$, $W^{(n)} := x$, and $W^{(i)} := (x_1, \dots, x_i, Z_{i+1}, \dots, Z_n)$ for $i = 0, \dots, n$ (with $x, Z$ independent). By multilinearity of $g$, $g(W^{(i)}) = U_i + x_i V_i$ and $g(W^{(i-1)}) = U_i + Z_i V_i$, where $U_i, V_i$ do not depend on coordinate $i$ and $V_i = \partial_i g(W^{(i)})$ is homogeneous multilinear of degree $r - 1$ with $\mathbb{E}[V_i^2] = \operatorname{Inf}_i(g)$. Expanding $h_{t, \varepsilon}(U_i + s V_i)$ to 4th order by Taylor's theorem and using $\mathbb{E}[x_i^k] = \mathbb{E}[Z_i^k]$ for $k \in \{0, 1, 2, 3\}$ together with $\mathbb{E}[x_i^4] = 1$, $\mathbb{E}[Z_i^4] = 3$, and hypercontractivity (1.1) ($\mathbb{E}[V_i^4] \le 9^{r-1} \operatorname{Inf}_i(g)^2$):
$$\bigl|\mathbb{E}[h_{t,\varepsilon}(g(W^{(i)}))] - \mathbb{E}[h_{t,\varepsilon}(g(W^{(i-1)}))]\bigr| \le \frac{\|h_{t,\varepsilon}^{(4)}\|_\infty}{24} \bigl(\mathbb{E}[x_i^4] + \mathbb{E}[Z_i^4]\bigr) \mathbb{E}[V_i^4] \le \frac{2835}{6 \varepsilon^4} \cdot 9^{r-1} \operatorname{Inf}_i(g)^2.$$
Summing over $i = 1, \dots, n$ and using $\sum_{i=1}^n \operatorname{Inf}_i(g) = r$ and $\varepsilon = \delta/2$:
$$\bigl|\mathbb{E}[h_{t,\varepsilon}(g(x))] - \mathbb{E}[h_{t,\varepsilon}(g(Z))]\bigr| \le \frac{2835 \cdot 16}{6 \delta^4} \, r \, 9^{r-1} \max_{i \in [n]} \operatorname{Inf}_i(g) \le \frac{7560}{24000} \delta < \frac{\delta}{3}. \tag{2.6}$$

**Step C (Combine via Lipschitz Gaussian CDF).** Using $\mathbf{1}_{(-\infty, t]} \le h_{t, \varepsilon} \le \mathbf{1}_{(-\infty, t+\varepsilon]}$, (2.5), (2.6), and $\Phi_{\mathcal{N}}(t+\varepsilon) - \Phi_{\mathcal{N}}(t) \le \frac{\varepsilon}{\sqrt{2\pi}} = \frac{\delta}{2\sqrt{2\pi}} < \frac{\delta}{5}$ (since $2\sqrt{2\pi} > 5$):
$$\Pr[g(x) \le t] \le \mathbb{E}[h_{t,\varepsilon}(g(x))] < \mathbb{E}[h_{t,\varepsilon}(g(Z))] + \frac{\delta}{3} \le \Pr[g(Z) \le t + \varepsilon] + \frac{\delta}{3} \le \Phi_{\mathcal{N}}(t + \varepsilon) + \frac{2\delta}{3} < \Phi_{\mathcal{N}}(t) + \frac{13}{15} \delta.$$
Applying the same chain to $h_{t-\varepsilon, \varepsilon} \le \mathbf{1}_{(-\infty, t]}$ gives $\Pr[g(x) \le t] > \Phi_{\mathcal{N}}(t) - \frac{13}{15}\delta$. By (1.2), $g$ is $\delta$-normal. $\square$

### Proposition 2.5 (Multivariate Boolean Joint Normality and Quantitative $2d$-Moment Matching)

*Let $g_1, \dots, g_m : \{-1, 1\}^{n'} \to \mathbb{R}$ ($m \ge 1$) be orthonormal ($\mathbb{E}[g_j g_k] = \delta_{jk}$) homogeneous multilinear polynomials of degrees $r_1, \dots, r_m \in \{1, \dots, d\}$ with $\max_{j, i} \operatorname{Inf}_i(g_j) \le \eta \in (0, 1]$ and $\max_{j : r_j \ge 2} \max_{1 \le a \le r_j - 1} \|T_{g_j} \otimes_a T_{g_j}\|_F^2 \le \gamma \in (0, 1]$. Let $G(x) := (g_1(x), \dots, g_m(x))$ and $N \sim \mathcal{N}(0, I_m)$. Then:*
1. *(Multivariate orthant CDF distance)* *For every $\delta \in (0, 1)$, if*
   $$\gamma \le \left(\frac{\delta^3}{240 m^4 \sqrt{d} \cdot 4^d}\right)^4 \qquad \text{and} \qquad \eta \le \frac{\delta^5}{24000 \, m^8 d \cdot 9^{d-1}}, \tag{2.7}$$
   *then for every $u = (u_1, \dots, u_m) \in \mathbb{R}^m$,*
   $$\Bigl|\Pr_{x \sim \{-1,1\}^{n'}}\bigl[g_1(x) \le u_1, \dots, g_m(x) \le u_m\bigr] - \prod_{j=1}^m \Phi_{\mathcal{N}}(u_j)\Bigr| < \delta.$$
2. *(Quantitative $2d$-moment matching & non-cancellation)* *Let $J \subseteq [n]$ have size $t$ disjoint from the $n'$ variables of $G$, and let $p : \{-1, 1\}^t \times \mathbb{R}^m \to \mathbb{R}$ be any polynomial of total degree at most $d$. Set $K(d, m, t) := 4 (t + m + 1)^d \cdot m (2d)^d (4d)^{d^2 + 1} 4^d \cdot d^d$. If $\gamma^{1/4} \le \frac{1}{K(d, m, t)}$ and $\eta \le \frac{1}{K(d, m, t)}$, then*
   $$\|p(x_J, N)\|_2 \le \sqrt{2}\, \|p(x_J, G(x))\|_2.$$

*Proof.*
(1) Fix $u \in \mathbb{R}^m$, set $\varepsilon := \frac{\delta}{2m}$, and define the smooth product cutoff $h_{u, \varepsilon}(w) := \prod_{j=1}^m \psi((w_j - u_j)/\varepsilon)$ (Lemma 2.1). Then $\mathbf{1}_{w \le u} \le h_{u, \varepsilon}(w) \le \mathbf{1}_{w \le u + \varepsilon \mathbf{1}}$. By Lemma 2.1 and $0 \le \psi \le 1$, for all $j, k, j_1, j_2, j_3, j_4 \in [m]$,
$$\|\partial_{jk} h_{u, \varepsilon}\|_\infty \le \frac{\max(40, 3^2)}{\varepsilon^2} = \frac{40}{\varepsilon^2}, \qquad \|\partial_{j_1 j_2 j_3 j_4} h_{u, \varepsilon}\|_\infty \le \frac{\max(2835, 480 \cdot 3, 40^2, 40 \cdot 9, 3^4)}{\varepsilon^4} = \frac{2835}{\varepsilon^4}.$$
- *Gaussian Stein–IBP bound:* Applying Lemma 2.2(2)–(3) to $f = f_{h_{u,\varepsilon}}$ gives
  $$\bigl|\mathbb{E}[h_{u,\varepsilon}(G(Z))] - \mathbb{E}[h_{u,\varepsilon}(N)]\bigr| = \left|\sum_{j, k = 1}^m \mathbb{E}\!\left[(\partial_{jk} f)(G(Z))\left(\delta_{jk} - \frac{1}{r_j} \langle \nabla g_j(Z), \nabla g_k(Z)\rangle\right)\right]\right|$$
  $$\le \sum_{j, k = 1}^m \frac{\|\partial_{jk} h_{u,\varepsilon}\|_\infty}{2} \sqrt{\operatorname{Var}\!\left(\frac{1}{r_j}\langle \nabla g_j(Z), \nabla g_k(Z)\rangle\right)} \le m^2 \cdot \frac{20}{\varepsilon^2} \cdot \sqrt{d} \cdot 4^{d-1} \gamma^{1/4} = 20 m^4 \delta^{-2} \sqrt{d} \cdot 4^d \gamma^{1/4} \le \frac{\delta}{12} < \frac{\delta}{3},$$
  using Lemma 2.3(3) ($\sqrt{\operatorname{Var}} \le \sqrt{d} \cdot 4^{d-1} \gamma^{1/4}$), $\varepsilon = \delta/(2m)$, and (2.7).
- *Multivariate $C^4$ Lindeberg bound:* Replacing $Z_i$ by $x_i$ one coordinate at a time ($G(W^{(i)}) = U_i + x_i V_i$ with $V_{i, j} = \partial_i g_j(W^{(i)})$), Taylor expanding $s \mapsto h_{u,\varepsilon}(U_i + s V_i)$ to 4th order gives
  $$\left|\frac{d^4}{ds^4} h_{u,\varepsilon}(U_i + s V_i)\right| \le \frac{2835}{\varepsilon^4} \left(\sum_{j=1}^m |V_{i,j}|\right)^4 \le \frac{2835 \, m^3}{\varepsilon^4} \sum_{j=1}^m V_{i,j}^4.$$
  Matching moments $0, 1, 2, 3$ of $x_i, Z_i$, using $\mathbb{E}[x_i^4] + \mathbb{E}[Z_i^4] = 4$, hypercontractivity (1.1) ($\mathbb{E}[V_{i,j}^4] \le 9^{d-1} \operatorname{Inf}_i(g_j)^2$), and summing over $i \in [n']$ (using $\sum_i \operatorname{Inf}_i(g_j) = r_j \le d$):
  $$\bigl|\mathbb{E}[h_{u,\varepsilon}(G(x))] - \mathbb{E}[h_{u,\varepsilon}(G(Z))]\bigr| \le \frac{2835 \, m^3 \cdot 4}{24 \varepsilon^4} 9^{d-1} \sum_{j=1}^m d \eta = \frac{7560 \, m^8 d \cdot 9^{d-1}}{\delta^4} \eta < \frac{\delta}{3}.$$
- *Combine:* By the union bound over $j \in [m]$, $\Pr[N \le u + \varepsilon \mathbf{1}] - \Pr[N \le u] \le \sum_{j=1}^m \Pr[N_j \in (u_j, u_j + \varepsilon]] \le \frac{m \varepsilon}{\sqrt{2\pi}} = \frac{\delta}{2\sqrt{2\pi}} < \frac{\delta}{5}$. Therefore
  $$\Pr[G(x) \le u] \le \mathbb{E}[h_{u,\varepsilon}(G(x))] < \mathbb{E}[h_{u,\varepsilon}(N)] + \frac{2\delta}{3} \le \Pr[N \le u + \varepsilon \mathbf{1}] + \frac{2\delta}{3} < \Pr[N \le u] + \frac{13}{15} \delta < \Pr[N \le u] + \delta,$$
  and symmetrically using $h_{u - \varepsilon \mathbf{1}, \varepsilon} \le \mathbf{1}_{w \le u}$ for the lower bound.

(2) For any multi-index $\beta \in \mathbb{Z}_{\ge 0}^m$ with $|\beta| = k \le 2d$, let $M_\beta(w) := \prod_{j=1}^m w_j^{\beta_j}$.
- *Gaussian moments:* Set $\Delta_k := \max_{|\beta| \le k} |\mathbb{E}[M_\beta(G(Z))] - \mathbb{E}[M_\beta(N)]|$. Clearly $\Delta_0 = \Delta_1 = 0$. For $2 \le k \le 2d$, write $M_\beta(w) = w_j M_{\beta - e_j}(w)$ for some $j$ with $\beta_j \ge 1$. Applying Lemma 2.2(3) to $G(Z)$ and 1D Gaussian IBP to $N$:
  $$\mathbb{E}[M_\beta(G(Z))] - \mathbb{E}[M_\beta(N)] = \bigl(\mathbb{E}[(\partial_j M_{\beta - e_j})(G(Z))] - \mathbb{E}[(\partial_j M_{\beta - e_j})(N)]\bigr) + \sum_{\ell=1}^m \mathbb{E}\!\left[(\partial_\ell M_{\beta - e_j})(G(Z))\left(\frac{1}{r_j}\langle \nabla g_j(Z), \nabla g_\ell(Z)\rangle - \delta_{j\ell}\right)\right].$$
  Notice $\partial_j M_{\beta - e_j} = (\beta_j - 1) M_{\beta - 2 e_j}$ has degree $k - 2$ and coefficient $\le k - 1$. For each $\ell$, $\partial_\ell M_{\beta - e_j}(w)$ is a constant $\le k - 1$ times a product of $k - 2$ coordinates of $w$; by generalized Hölder and hypercontractivity (1.1) ($\|g_s(Z)\|_{2(k-2)} \le (2k-5)^{d/2} \le (2k)^{d/2}$ for $k \ge 3$, and $\|1\|_2 = 1$ for $k = 2$), $\|(\partial_\ell M_{\beta - e_j})(G(Z))\|_2 \le (k-1) (2k)^{d(k-2)/2}$. By Cauchy–Schwarz and Lemma 2.3(3),
  $$\Delta_k \le (k - 1) \Delta_{k - 2} + m (k - 1) (2k)^{d(k-2)/2} \sqrt{d} \cdot 4^{d-1} \gamma^{1/4}.$$
  Unrolling at most $d$ steps from $k = 2d$ down to $0$ (each step multiplying by $\le 2d$ and adding at most $m (2d)(4d)^{d(d-1)} \sqrt{d} \cdot 4^{d-1} \gamma^{1/4}$) gives
  $$\Delta_{2d} \le m (2d)^d (4d)^{d^2 + 1} 4^d \gamma^{1/4} =: A_{d, m} \gamma^{1/4}.$$
- *Boolean-to-Gaussian moments:* Expand $M_\beta(U_i + s V_i) = \sum_{u=0}^k s^u Q_{i, u}(U_i, V_i)$, where $Q_{i, u}$ is a sum of at most $\binom{k}{u}$ products of $k - u$ coordinates of $U_i$ and $u$ coordinates of $V_i$. Since $\mathbb{E}[x_i^u] = \mathbb{E}[Z_i^u]$ for $u \in \{0, 1, 2, 3\}$, only terms with $4 \le u \le k$ survive, with $|\mathbb{E}[x_i^u] - \mathbb{E}[Z_i^u]| \le (u-1)!! \le (2d)^d$. By generalized Hölder and mixed hypercontractivity (1.1) ($\|U_{i,s}\|_k \le (k-1)^{d/2}$ since $\|U_{i,s}\|_2 \le \|g_s\|_2 = 1$, and $\|V_{i,s}\|_k \le (k-1)^{d/2} \sqrt{\operatorname{Inf}_i(g_s)}$), each product has expectation at most $(2d)^{d^2} \eta^{(u-2)/2} \sum_{s=1}^m \operatorname{Inf}_i(g_s) \le (2d)^{d^2} \eta \sum_{s=1}^m \operatorname{Inf}_i(g_s)$ (since $u \ge 4$ and $\eta \le 1$). Summing over $u \le k$ ($\sum_u \binom{k}{u} \le 4^d$) and $i \in [n']$ ($\sum_i \operatorname{Inf}_i(g_s) \le d$) yields
  $$\bigl|\mathbb{E}[M_\beta(G(x))] - \mathbb{E}[M_\beta(G(Z))]\bigr| \le m d \cdot (2d)^d \cdot 4^d \cdot (2d)^{d^2} \eta \le A_{d, m} \eta.$$
- *Hermite Gram matrix:* Expand $p(x_J, z) = \sum_{(S, \beta) : |S| + |\beta| \le d} c_{S, \beta} \chi_S(x_J) \widehat{H}_\beta(z)$ in the orthonormal basis of $L^2(\operatorname{Unif}(\{-1,1\}^t) \times \mathcal{N}(0, I_m))$, where $\widehat{H}_\beta(z) = \prod_{j=1}^m H_{\beta_j}(z_j) / \sqrt{\beta_j!}$. The number of basis pairs is $D \le (t + m + 1)^d$. By the recurrence $H_{a+1}(z) = z H_a(z) - a H_{a-1}(z)$, $\mathrm{Coeff}(H_a) \le a!$, so $\mathrm{Coeff}(\widehat{H}_\beta) \le \sqrt{\beta!} \le d^{d/2}$ and $\mathrm{Coeff}(\widehat{H}_\beta \widehat{H}_{\beta'}) \le d^d$. Since $x_J$ and $G(x)$ are independent, the Gram matrix $\mathcal{M}_{(S,\beta),(S',\beta')} := \mathbf{1}_{S=S'} \mathbb{E}[\widehat{H}_\beta(G(x))\widehat{H}_{\beta'}(G(x))]$ satisfies
  $$|\mathcal{M}_{(S,\beta),(S',\beta')} - \delta_{(S,\beta),(S',\beta')}| \le d^d A_{d, m} (\gamma^{1/4} + \eta) \le \frac{1}{2 D},$$
  hence $\|\mathcal{M} - I_D\|_{\mathrm{op}} \le \|\mathcal{M} - I_D\|_F \le D \cdot \frac{1}{2D} = \frac{1}{2}$. Therefore $\|p(x_J, N)\|_2^2 = \|c\|_2^2 \le 2 c^T \mathcal{M} c = 2 \|p(x_J, G(x))\|_2^2$. $\square$

---

## 3. Proof of Theorem 1 (Fixed-Step Contraction-SVD Energy Decrement)

### Lemma 3.1 (Fixed-Step Homogeneous Contraction-SVD + Influence Decomposition)

*Let $r \ge 2$ be an integer, let $\eta, \gamma, \tau_r \in (0, 1)$, and let $h : \{-1, 1\}^n \to \mathbb{R}$ be a homogeneous degree-$r$ multilinear polynomial with $\|h\|_2 \le 1$. Then there exist:*
- *integers $K_1 < \frac{2 \ln(2/\tau_r)}{\eta}$ and $K_2 < \frac{2 \ln(2/\tau_r)}{\gamma}$,*
- *coordinates $i_1, \dots, i_{K_1} \in [n]$, scalars $\alpha_1, \dots, \alpha_{K_1} \in \mathbb{R}$ with $\sum_{s=1}^{K_1} \alpha_s^2 \le \|h\|_2^2 \le 1$, and homogeneous degree-$(r-1)$ multilinear polynomials $C_1, \dots, C_{K_1}$ with $\|C_s\|_2 = 1$,*
- *scalars $\lambda_1, \dots, \lambda_{K_2} \in \mathbb{R}$ with $\sum_{u=1}^{K_2} \lambda_u^2 \le \|h\|_2^2 \le 1$, and pairs of homogeneous multilinear polynomials $(A_u, B_u)$ of degrees $a_u \in \{1, \dots, r-1\}$ and $r - a_u$ with $\|A_u\|_2 = \|B_u\|_2 = 1$,*
- *a scalar $\beta \in [0, \|h\|_2]$, a homogeneous degree-$r$ multilinear polynomial $g$ with $\|g\|_2 = 1$ (when $\beta > 0$) satisfying $\max_i \operatorname{Inf}_i(g) \le \eta$ and $\max_{1 \le a \le r-1} \|T_g \otimes_a T_g\|_F^2 \le \gamma$,*
- *a multilinear spillover polynomial $R$ of degree at most $r - 2$ with $\|R\|_2 \le 3^{r/2} \sqrt{K_2}$,*
- *and a homogeneous degree-$r$ multilinear remainder $e_r$ with $\|e_r\|_2 < \tau_r$,*

*such that for all $x \in \{-1, 1\}^n$,*
$$h(x) = \sum_{s=1}^{K_1} \alpha_s x_{i_s} C_s(x) + \sum_{u=1}^{K_2} \lambda_u A_u(x) B_u(x) + \beta g(x) + R(x) + e_r(x). \tag{3.1}$$

*Proof.* Set $h_0 := h$. We iteratively produce a sequence of homogeneous degree-$r$ multilinear polynomials $h_0, h_1, \dots$ as follows. While $\|h_k\|_2 \ge \tau_r$: let $T_k := T_{h_k}$ ($\|T_k\|_F = \|h_k\|_2$) and $\widehat{T}_k := T_k / \|h_k\|_2$ ($\|\widehat{T}_k\|_F = 1$).

- **Branch 1 (High influence):** If there exists $i \in [n]$ with $\operatorname{Inf}_i(h_k) > \eta \|h_k\|_2^2$, set $\alpha := \sqrt{\operatorname{Inf}_i(h_k)} > 0$, $C := D_i h_k / \alpha$ (homogeneous multilinear of degree $r - 1$ not depending on $x_i$, with $\|C\|_2 = 1$), and $h_{k+1} := h_k - \alpha x_i C$. Since $x_i C$ and $h_{k+1}$ have disjoint Fourier supports,
  $$\|h_{k+1}\|_2^2 = \|h_k\|_2^2 - \alpha^2 < (1 - \eta) \|h_k\|_2^2 \le e^{-\eta} \|h_k\|_2^2.$$
  Record the triple $(i, \alpha, C)$ and advance $k \leftarrow k + 1$.

- **Branch 2 (High contraction):** Otherwise, if there exists $a \in \{1, \dots, r-1\}$ with $\|\widehat{T}_k \otimes_a \widehat{T}_k\|_F^2 > \gamma$, consider the $n^a \times n^{r-a}$ matricization $M_a(\widehat{T}_k)$. Since $\|M_a(\widehat{T}_k)\|_F^2 = 1$ and $\|M_a(\widehat{T}_k)^T M_a(\widehat{T}_k)\|_F^2 = \|\widehat{T}_k \otimes_a \widehat{T}_k\|_F^2 > \gamma$, its top singular value $\widehat{\sigma}_1$ obeys
  $$\widehat{\sigma}_1^2 \ge \frac{\sum_j \widehat{\sigma}_j^4}{\sum_j \widehat{\sigma}_j^2} = \|\widehat{T}_k \otimes_a \widehat{T}_k\|_F^2 > \gamma.$$
  Let $u \in \mathbb{R}^{n^a}$ and $v \in \mathbb{R}^{n^{r-a}}$ be unit top left and right singular vectors of $M_a(\widehat{T}_k)$, so $M_a(\widehat{T}_k) v = \widehat{\sigma}_1 u$ and $M_a(\widehat{T}_k)^T u = \widehat{\sigma}_1 v$. Because $T_k$ is symmetric and diagonal-free, any row $I \in [n]^a$ of $M_a(\widehat{T}_k)$ with a repeated index is identically zero, and rows $I$ and $\pi(I)$ are identical for every permutation $\pi \in S_a$; since $\widehat{\sigma}_1 > 0$ and $u = \widehat{\sigma}_1^{-1} M_a(\widehat{T}_k) v$, $u$ is automatically symmetric and diagonal-free (and likewise $v$). Define the unit-norm homogeneous multilinear polynomials
  $$A(x) := \frac{1}{\sqrt{a!}} \sum_{I \in [n]^a} u_I x_I, \qquad B(x) := \frac{1}{\sqrt{(r-a)!}} \sum_{J \in [n]^{r-a}} v_J x_J,$$
  so $\|A\|_2 = \|u\|_F = 1$ and $\|B\|_2 = \|v\|_F = 1$. Let $w := (A B)^{=r}$ be the homogeneous degree-$r$ multilinear part of $A(x) B(x)$: for every $S \subseteq [n]$ with $|S| = r$,
  $$\widehat{w}(S) = \sum_{\substack{S_1 \sqcup S_2 = S \\ |S_1| = a, \, |S_2| = r-a}} \widehat{A}(S_1) \widehat{B}(S_2) = \sqrt{a!(r-a)!} \sum_{\substack{S_1 \sqcup S_2 = S \\ |S_1| = a}} u_{S_1} v_{S_2}.$$
  We establish two exact estimates for $w$:
  1. *(Inner product)* Using $\widehat{h}_k(S) = \sqrt{r!}\,(T_k)_S$ and the fact that $(T_k)_{I, J} = 0$ whenever $I \cap J \ne \emptyset$,
     $$\langle h_k, w \rangle = \sqrt{r! a! (r-a)!} \sum_{|S|=r} (T_k)_S \sum_{\substack{S_1 \sqcup S_2 = S \\ |S_1|=a}} u_{S_1} v_{S_2} = \frac{\sqrt{r! a! (r-a)!}}{a!(r-a)!} \sum_{I \in [n]^a, J \in [n]^{r-a}} (T_k)_{I, J} u_I v_J = \sqrt{\binom{r}{a}} \, \sigma,$$
     where $\sigma := \|h_k\|_2 \widehat{\sigma}_1 = u^T M_a(T_k) v > \sqrt{\gamma} \|h_k\|_2$.
  2. *(Norm bound)* By Cauchy–Schwarz over the $\binom{r}{a}$ partitions $S_1 \sqcup S_2 = S$ of each $r$-set $S$,
     $$\|w\|_2^2 = \sum_{|S|=r} \widehat{w}(S)^2 \le \binom{r}{a} \sum_{\substack{|S_1|=a,\, |S_2|=r-a \\ S_1 \cap S_2 = \emptyset}} \widehat{A}(S_1)^2 \widehat{B}(S_2)^2 \le \binom{r}{a} \|A\|_2^2 \|B\|_2^2 = \binom{r}{a}. \tag{3.2}$$
  Now set the **fixed step** $\lambda := \sigma / \sqrt{\binom{r}{a}}$ and define $h_{k+1} := h_k - \lambda w$ (homogeneous multilinear of degree $r$). Then
  $$\|h_{k+1}\|_2^2 = \|h_k\|_2^2 - 2\lambda \langle h_k, w \rangle + \lambda^2 \|w\|_2^2 \le \|h_k\|_2^2 - 2\sigma^2 + \frac{\sigma^2}{\binom{r}{a}} \cdot \binom{r}{a} = \|h_k\|_2^2 - \sigma^2 < (1 - \gamma) \|h_k\|_2^2 \le e^{-\gamma} \|h_k\|_2^2. \tag{3.3}$$
  Moreover, since $(AB)^{=r} = AB - (AB)^{<r}$ and $x_j^2 = 1$ drops degrees in steps of $2$, $(AB)^{<r}$ has degree at most $r - 2$, and $h_k = \lambda A B - \lambda (AB)^{<r} + h_{k+1}$. Record $(\lambda, A, B)$ and advance $k \leftarrow k + 1$.

- **Branch 3 (Pseudorandom stop):** Otherwise, $\max_i \operatorname{Inf}_i(h_k / \|h_k\|_2) \le \eta$ and $\max_a \|\widehat{T}_k \otimes_a \widehat{T}_k\|_F^2 \le \gamma$. Set $\beta := \|h_k\|_2$, $g := h_k / \|h_k\|_2$, $e_r := 0$, and terminate.

If the loop exits via $\|h_k\|_2 < \tau_r$, set $\beta := 0$ and $e_r := h_k$ ($\|e_r\|_2 < \tau_r$). Let $K_1, K_2$ be the counts of Branch-1 and Branch-2 steps. Since $\|h_k\|_2^2$ decreases by at least $\alpha_s^2$ at each Branch-1 step and by at least $\sigma_u^2 = \binom{r}{a_u} \lambda_u^2 \ge \lambda_u^2$ at each Branch-2 step, telescoping gives $\sum_{s=1}^{K_1} \alpha_s^2 + \sum_{u=1}^{K_2} \lambda_u^2 \le \|h_0\|_2^2 \le 1$. Furthermore, at the final step before termination (index $K_1 + K_2 - 1$, if $K_1 + K_2 \ge 1$) we had $\|h_{K_1 + K_2 - 1}\|_2 \ge \tau_r$, so
$$\tau_r^2 \le \max\!\bigl(e^{-\eta(K_1 - 1) - \gamma K_2}, \, e^{-\eta K_1 - \gamma(K_2 - 1)}\bigr) \|h_0\|_2^2 \implies K_1 \le 1 + \frac{2\ln(1/\tau_r)}{\eta} < \frac{2\ln(2/\tau_r)}{\eta}, \quad K_2 \le 1 + \frac{2\ln(1/\tau_r)}{\gamma} < \frac{2\ln(2/\tau_r)}{\gamma},$$
using $1 < 2\ln 2$ and $\eta, \gamma \in (0, 1)$. Finally, set $R := -\sum_{u=1}^{K_2} \lambda_u (A_u B_u)^{<r}$. By orthogonality of Fourier levels, Cauchy–Schwarz, and hypercontractivity (1.1), $\|(A_u B_u)^{<r}\|_2 \le \|A_u B_u\|_2 \le \|A_u\|_4 \|B_u\|_4 \le 3^{a_u/2} 3^{(r-a_u)/2} = 3^{r/2}$, whence
$$\|R\|_2 \le 3^{r/2} \sum_{u=1}^{K_2} |\lambda_u| \le 3^{r/2} \sqrt{K_2} \sqrt{\sum_{u=1}^{K_2} \lambda_u^2} \le 3^{r/2} \sqrt{K_2}. \qquad \square$$

### Proof of Theorem 1

We prove by induction on $d \ge 1$ that there exist constants $C_d^{(t)}, C_d^{(m)}, C_d^{(w)} \ge 1$ such that for all $\delta, \tau \in (0, 1)$, setting $L := \ln\frac{2}{\delta\tau} > \ln 2 > \frac{1}{2}$, every degree-$\le d$ multilinear polynomial $f : \{-1, 1\}^n \to \mathbb{R}$ with $\|f\|_2 \le 1$ admits a decomposition $f = p(x_{i_1}, \dots, x_{i_t}, g_1, \dots, g_m) + e$ of weighted degree $\le d$ with $\deg(e) \le d$, $\|e\|_2 < \tau$, each $g_j$ homogeneous multilinear of degree $d_j \in \{1, \dots, d\}$ with $\mathbb{E}[g_j] = 0$, $\mathbb{E}[g_j^2] = 1$, and $\delta$-normal over $\{-1, 1\}^n$, and
$$t \le C_d^{(t)} \delta^{-(5d-3)} L^d, \qquad m \le C_d^{(m)} \delta^{-5(d-1)} L^{d-1}, \qquad \mathrm{Coeff}(p) \le C_d^{(w)} \delta^{-(5d-3)/2} L^{d - 1/2}. \tag{3.4}$$

**Base case $d = 1$.** Write $f(x) = c + h_0(x)$ where $c = \widehat{f}(\emptyset)$ and $h_0(x) = \sum_{i=1}^n a_i x_i$ satisfies $c^2 + \|h_0\|_2^2 \le 1$. Set $\eta_1 := \delta^2 / 4$. Iteratively peel off coordinates $i_s$ with $a_{i_s}^2 > \eta_1 \|h_{s-1}\|_2^2$ while $\|h_{s-1}\|_2 \ge \tau$, setting $h_s := h_{s-1} - a_{i_s} x_{i_s}$ (so $\|h_s\|_2^2 < e^{-\eta_1} \|h_{s-1}\|_2^2$). Let $t$ be the number of peeled coordinates. By the exact same stopping calculation as in Lemma 3.1,
$$t \le 1 + \frac{2 \ln(1/\tau)}{\eta_1} < \frac{2 \ln(2/\tau)}{\delta^2 / 4} = 8 \delta^{-2} \ln\frac{2}{\tau} \le 8 \delta^{-2} L.$$
- If $\|h_t\|_2 < \tau$, set $m = 0$, $p(x_{i_1}, \dots, x_{i_t}) = c + \sum_{s=1}^t a_{i_s} x_{i_s}$, and $e = h_t$ ($\|e\|_2 < \tau$).
- Otherwise $\|h_t\|_2 \ge \tau$ and $\max_i \operatorname{Inf}_i(h_t / \|h_t\|_2) \le \eta_1 = \delta^2 / 4$; set $m = 1$, $g_1 := h_t / \|h_t\|_2$ ($\delta$-normal by Proposition 2.4(1)), $\beta := \|h_t\|_2$, $p = c + \sum_{s=1}^t a_{i_s} x_{i_s} + \beta g_1$, and $e \equiv 0$.

In both cases, since $c^2 + \sum_{s=1}^t a_{i_s}^2 + \beta^2 \le 1$, Cauchy–Schwarz gives $\mathrm{Coeff}(p) \le \sqrt{t + 2} \le \sqrt{8 \delta^{-2} L + 2} \le \sqrt{12} \, \delta^{-1} L^{1/2} \le 4 \delta^{-1} L^{1/2}$ (since $2 < 4 L \le 4 \delta^{-2} L$). Thus (3.4) holds for $d = 1$ with $C_1^{(t)} = 8$, $C_1^{(m)} = 1$, $C_1^{(w)} = 4$.

**Inductive step $d \ge 2$.** Assume (3.4) holds for all degrees $1 \le r \le d - 1$. Write $f = f^{=d} + f^{<d}$ ($\|f^{=d}\|_2 \le 1$, $\|f^{<d}\|_2 \le 1$). Apply Lemma 3.1 to $f^{=d}$ with $\tau_d := \tau / 4$ and the thresholds $\eta_d := \frac{\delta^5}{24000 d 9^{d-1}}$, $\gamma_d := \frac{\delta^2}{9 \cdot 16^{d-1}}$ from Proposition 2.4(2):
$$f^{=d}(x) = \sum_{s=1}^{K_1} \alpha_s x_{i_s} C_s(x) + \sum_{u=1}^{K_2} \lambda_u A_u(x) B_u(x) + \beta g(x) + R(x) + e_d(x),$$
where $\|e_d\|_2 < \tau / 4$, $g$ (if $\beta > 0$) is $\delta$-normal of degree $d$ by Proposition 2.4(2), and $\ln(2/\tau_d) = \ln(8/\tau) \le 3 L$ (since $\ln 4 = 2\ln 2 \le 2 L$). Thus
$$K_1 < \frac{6 L}{\eta_d} = A_d \delta^{-5} L, \qquad K_2 < \frac{6 L}{\gamma_d} = B_d \delta^{-2} L, \qquad A_d := 144000 \, d \, 9^{d-1}, \quad B_d := 54 \cdot 16^{d-1}.$$
Define $Q := f^{<d} + R$, which has degree at most $d - 1$ and norm $\|Q\|_2 \le 1 + 3^{d/2}\sqrt{K_2} =: M_d$. Since $1 < \sqrt{2L} \le 2 \delta^{-1} L^{1/2}$, we have $M_d \le (2 + 3^{d/2}\sqrt{B_d}) \delta^{-1} L^{1/2}$. Set
$$D_d := 2 + \sqrt{A_d} + 3^{d/2 + 1} \sqrt{B_d}, \qquad \tilde{\tau} := \frac{\tau}{4 D_d \delta^{-5/2} L^{1/2}} \in (0, \tau/4].$$
Notice that $\sqrt{K_1} + 3^{d/2 + 1}\sqrt{K_2} + 1 \le D_d \delta^{-5/2} L^{1/2}$ and $M_d \le D_d \delta^{-5/2} L^{1/2}$, so $\tilde{\tau} \le \min\!\bigl(1, \frac{\tau}{4(\sqrt{K_1} + 3^{d/2+1}\sqrt{K_2} + 1)}, \frac{\tau}{4 M_d}\bigr)$. Apply the induction hypothesis (3.4) with tolerance $\tilde{\tau}$ to:
- each $C_s$ (at degree $d - 1$), giving $C_s = \tilde{C}_s + e_{C_s}$ with $\|e_{C_s}\|_2 < \tilde{\tau}$;
- each $A_u$ (at degree $a_u \le d - 1$) and $B_u$ (at degree $d - a_u \le d - 1$), giving $A_u = \tilde{A}_u + e_{A_u}$ and $B_u = \tilde{B}_u + e_{B_u}$ with $\deg(e_{A_u}) \le a_u$, $\deg(e_{B_u}) \le d - a_u$, and $\|e_{A_u}\|_2, \|e_{B_u}\|_2 < \tilde{\tau}$;
- $Q / M_d$ (at degree $d - 1$, norm $\le 1$), giving $Q / M_d = \tilde{Q}_{\mathrm{norm}} + e_{Q,\mathrm{norm}}$ with $\|e_{Q,\mathrm{norm}}\|_2 < \tilde{\tau}$.

Set the combined coordinate list $J$ to be the union of $\{i_1, \dots, i_{K_1}\}$ with all coordinate lists from the $K_1 + 2K_2 + 1$ recursive calls, concatenate all returned $\delta$-normal lists (plus $g$ if $\beta > 0$), and form
$$p := \sum_{s=1}^{K_1} \alpha_s x_{i_s} p_{C_s} + \sum_{u=1}^{K_2} \lambda_u p_{A_u} p_{B_u} + \beta g + M_d p_{Q/M_d}.$$
Clearly $p$ has weighted degree $\le \max(1 + (d-1), a_u + (d - a_u), d, d-1) = d$, and hence ordinary degree $\le d$ and $\deg(e) \le d$.

**Error bound.** For each $u \in [K_2]$, write $A_u B_u - \tilde{A}_u \tilde{B}_u = e_{A_u} B_u + A_u e_{B_u} - e_{A_u} e_{B_u}$. Since $\deg(e_{A_u}) \le a_u$ and $\deg(e_{B_u}) \le d - a_u$, Cauchy–Schwarz and hypercontractivity (1.1) yield
$$\|A_u B_u - \tilde{A}_u \tilde{B}_u\|_2 \le 3^{d/2}\bigl(\|e_{A_u}\|_2 \|B_u\|_2 + \|A_u\|_2 \|e_{B_u}\|_2 + \|e_{A_u}\|_2 \|e_{B_u}\|_2\bigr) < 3^{d/2}(2\tilde{\tau} + \tilde{\tau}^2) \le 3^{d/2 + 1} \tilde{\tau}.$$
Hence the total error $e := f - p(x_J, g_1, \dots, g_m)$ satisfies
$$\|e\|_2 \le \|e_d\|_2 + \sum_{s=1}^{K_1} |\alpha_s| \|e_{C_s}\|_2 + \sum_{u=1}^{K_2} |\lambda_u| \|A_u B_u - \tilde{A}_u \tilde{B}_u\|_2 + M_d \|e_{Q,\mathrm{norm}}\|_2$$
$$< \frac{\tau}{4} + \bigl(\sqrt{K_1} + 3^{d/2+1}\sqrt{K_2}\bigr)\tilde{\tau} + M_d \tilde{\tau} \le \frac{\tau}{4} + \frac{\tau}{4} + \frac{\tau}{4} = \frac{3\tau}{4} < \tau.$$

**Size and weight bounds.** Observe that since $D_d \ge \sqrt{A_d} > 300$ and $L > \ln 2 > \frac{1}{2}$, we have $4 D_d \delta^{-5/2} L^{1/2} > 800$, hence $\tilde{L} := \ln\frac{2}{\delta\tilde{\tau}} > \ln(1600) > 7 > 1$. Moreover,
$$\tilde{L} = L + \ln(4 D_d) + \frac{5}{2} \ln\frac{1}{\delta} + \frac{1}{2} \ln L \le E_d L, \qquad E_d := 4 + 2 \ln(4 D_d)$$
(using $2L > 1$, $\ln\frac{1}{\delta} \le L$, and $\ln L \le L$). Because $\tilde{L} > 1$, $\delta \in (0, 1)$, and the recursively defined constants $C_r^{(m)}, C_r^{(t)}$ are strictly increasing in $r$, every subcall at degree $a \in \{1, \dots, d-1\}$ obeys $C_a^{(m)} \delta^{-5(a-1)} \tilde{L}^{a-1} \le C_{d-1}^{(m)} \delta^{-5(d-2)} \tilde{L}^{d-2}$ and $C_a^{(t)} \delta^{-(5a-3)} \tilde{L}^a \le C_{d-1}^{(t)} \delta^{-(5d-8)} \tilde{L}^{d-1}$. Also $K_1 + 2K_2 + 1 \le (A_d + 2B_d + 2)\delta^{-5} L$ (since $1 < 2L \le 2\delta^{-5}L$) and $1 < (2L)^\alpha$ for every $\alpha \ge 0$. Applying (3.4) to the $K_1 + 2K_2 + 1$ subcalls (using $\tilde{L} \le E_d L$ and $\delta \in (0, 1)$):
- $m \le 1 + (K_1 + 2K_2 + 1) C_{d-1}^{(m)} \delta^{-5(d-2)} (E_d L)^{d-2} \le C_d^{(m)} \delta^{-5(d-1)} L^{d-1}$ with $C_d^{(m)} := 2^{d-1} + (A_d + 2B_d + 2) E_d^{d-2} C_{d-1}^{(m)}$;
- $t \le K_1 + (K_1 + 2K_2 + 1) C_{d-1}^{(t)} \delta^{-(5d-8)} (E_d L)^{d-1} \le C_d^{(t)} \delta^{-(5d-3)} L^d$ with $C_d^{(t)} := 2^{d-1} A_d + (A_d + 2B_d + 2) E_d^{d-1} C_{d-1}^{(t)}$;
- Writing $W_r(\tilde{\tau}) := C_r^{(w)} \delta^{-(5r-3)/2} \tilde{L}^{r - 1/2}$ for the inductive $\ell_1$-weight bound from (3.4), $\mathrm{Coeff}(p) \le \sqrt{K_1} W_{d-1}(\tilde{\tau}) + \sqrt{K_2} \max_{1 \le a \le d-1} W_a(\tilde{\tau}) W_{d-a}(\tilde{\tau}) + 1 + M_d W_{d-1}(\tilde{\tau})$. Checking exponents:
  - $\sqrt{K_1} W_{d-1}(\tilde{\tau}) \le \sqrt{A_d} E_d^{d-3/2} C_{d-1}^{(w)} \delta^{-(5d-3)/2} L^{d-1} \le 2 \sqrt{A_d} E_d^{d-1} C_{d-1}^{(w)} \delta^{-(5d-3)/2} L^{d-1/2}$,
  - $\sqrt{K_2} W_a(\tilde{\tau}) W_{d-a}(\tilde{\tau}) \le \sqrt{B_d} C_a^{(w)} C_{d-a}^{(w)} E_d^{d-1} \delta^{-(5d-4)/2} L^{d-1/2}$,
  - $M_d W_{d-1}(\tilde{\tau}) \le 2 (2 + 3^{d/2}\sqrt{B_d}) E_d^{d-1} C_{d-1}^{(w)} \delta^{-(5d-6)/2} L^{d-1/2}$,
  - $1 \le 2^d \delta^{-(5d-3)/2} L^{d-1/2}$.

Setting $C_d^{(w)} := 2^d + 2(\sqrt{A_d} + 2 + 3^{d/2}\sqrt{B_d}) E_d^{d-1} C_{d-1}^{(w)} + \sqrt{B_d} E_d^{d-1} \max_{1 \le a \le d-1} C_a^{(w)} C_{d-a}^{(w)}$ and $C_d := \max(C_d^{(t)}, C_d^{(m)}, C_d^{(w)})$ completes the induction and proves Theorem 1. $\square$

---

## 4. Proof of Theorem 2 (Jointly $\Phi(t+m)$-Normal & Disjoint Boolean Regularization)

We first establish two elementary linear-algebraic lemmas.

### Lemma 4.1 (QR Back-Substitution Bound)

*Let $w_0, \dots, w_{T-1}$ be vectors in an inner product space with $\|w_s\|_2 \le B$ and $\operatorname{dist}(w_s, \operatorname{span}\{w_0, \dots, w_{s-1}\}) \ge \gamma > 0$ for all $0 \le s < T$. Then for every $y \in \operatorname{span}\{w_0, \dots, w_{T-1}\}$ with $\|y\|_2 \le 1$, its unique expansion $y = \sum_{s=0}^{T-1} c_s w_s$ satisfies*
$$\sum_{s=0}^{T-1} |c_s| \le \frac{T}{\gamma} \left(1 + \frac{B}{\gamma}\right)^T.$$

*Proof.* Let $q_0, \dots, q_{T-1}$ be the Gram–Schmidt orthonormalization of $w_0, \dots, w_{T-1}$, so $w_t = \sum_{s=0}^t R_{s, t} q_s$ with $R_{t, t} = \operatorname{dist}(w_t, \operatorname{span}\{w_0, \dots, w_{t-1}\}) \ge \gamma$ and $|R_{s, t}| = |\langle w_t, q_s \rangle| \le B$. Setting $\beta_s := \langle y, q_s \rangle$ ($|\beta_s| \le \|y\|_2 \le 1$), $R c = \beta$ yields $|c_s| \le \frac{1}{\gamma}(1 + B \sum_{t=s+1}^{T-1} |c_t|)$. Thus $S_s := \sum_{t=s}^{T-1} |c_t|$ obeys $S_s \le (1 + B/\gamma) S_{s+1} + 1/\gamma$ with $S_T = 0$, giving $S_0 \le \frac{1}{\gamma} \sum_{j=0}^{T-1} (1 + B/\gamma)^j \le \frac{T}{\gamma} (1 + B/\gamma)^T$. $\square$

### Lemma 4.2 (Symmetric Löwdin Orthonormalization Perturbation)

*Let $v_1, \dots, v_m$ be orthonormal vectors in a Hilbert space, and let $\tilde{v}_1, \dots, \tilde{v}_m$ satisfy $\|v_j - \tilde{v}_j\|_2 \le \zeta$ for all $j \in [m]$, where $3 m \zeta \le \frac{1}{4}$ (and $\zeta \le 1$). Then the Gram matrix $\tilde{G}_{jk} := \langle \tilde{v}_j, \tilde{v}_k \rangle$ is positive definite, and $g_j := \sum_{k=1}^m (\tilde{G}^{-1/2})_{jk} \tilde{v}_k$ ($j = 1, \dots, m$) are orthonormal vectors in $\operatorname{span}\{\tilde{v}_1, \dots, \tilde{v}_m\}$ satisfying $\|g_j - v_j\|_2 \le 5 m \zeta$ for all $j \in [m]$.*

*Proof.* Set $E := \tilde{G} - I_m$. For each $j, k \in [m]$, $|E_{jk}| = |\langle \tilde{v}_j - v_j, v_k\rangle + \langle v_j, \tilde{v}_k - v_k\rangle + \langle \tilde{v}_j - v_j, \tilde{v}_k - v_k\rangle| \le 2\zeta + \zeta^2 \le 3\zeta$, so $\|E\|_{\mathrm{op}} \le \|E\|_F \le 3 m \zeta \le \frac{1}{4}$. Every eigenvalue $\lambda = 1 + \nu$ of $\tilde{G}$ lies in $[\frac{3}{4}, \frac{5}{4}]$, so $\tilde{G} \succ 0$, $\tilde{G}^{-1/2}$ is symmetric positive definite, and $\langle g_j, g_\ell \rangle = (\tilde{G}^{-1/2} \tilde{G} \tilde{G}^{-1/2})_{j\ell} = \delta_{j\ell}$. Moreover, for every $\lambda = 1 + \nu \in [\frac{3}{4}, \frac{5}{4}]$,
$$|\lambda^{-1/2} - 1| = \frac{|\nu|}{\sqrt{\lambda}(1 + \sqrt{\lambda})} \le \frac{|\nu|}{\frac{\sqrt{3}}{2}(1 + \frac{\sqrt{3}}{2})} < |\nu|$$
(since $\frac{\sqrt{3}}{2} + \frac{3}{4} > 1$), so $\|\tilde{G}^{-1/2} - I_m\|_{\mathrm{op}} \le \|E\|_{\mathrm{op}} \le 3 m \zeta$. Writing $g_j - \tilde{v}_j = \sum_k (\tilde{G}^{-1/2} - I_m)_{jk} \tilde{v}_k$,
$$\|g_j - \tilde{v}_j\|_2^2 = \bigl((\tilde{G}^{-1/2} - I_m) \tilde{G} (\tilde{G}^{-1/2} - I_m)\bigr)_{jj} \le \|\tilde{G}\|_{\mathrm{op}} \|\tilde{G}^{-1/2} - I_m\|_{\mathrm{op}}^2 \le \frac{5}{4} (3 m \zeta)^2 \le (4 m \zeta)^2,$$
whence $\|g_j - v_j\|_2 \le \|g_j - \tilde{v}_j\|_2 + \|\tilde{v}_j - v_j\|_2 \le (4m + 1)\zeta \le 5 m \zeta$. $\square$

### Theorem 4.3 (Simultaneous Arbitrary-Growth Regularization of $q$ Polynomials)

*For all integers $d \ge 1, q \ge 1$, every $\tau \in (0, 1)$, and every non-increasing function $\Psi : \mathbb{N} \to (0, 1)$, there exists an explicit integer $M = M(d, q, \tau, \Psi)$ (independent of $n$) such that for any $q$ real multilinear polynomials $F_1, \dots, F_q : \{-1, 1\}^n \to \mathbb{R}$ of degrees $d_1, \dots, d_q \le d$ with $\|F_\ell\|_2 \le 1$, there exist:*
- *a coordinate set $J = \{i_1, \dots, i_t\} \subseteq [n]$ and a collection $\mathcal{G} = \{g_1, \dots, g_m\}$ of homogeneous multilinear polynomials on $[n] \setminus J$ of degrees $r_1, \dots, r_m \in \{1, \dots, d\}$ with $t + m \le M$,*
- *polynomials $p_1, \dots, p_q : \mathbb{R}^{t+m} \to \mathbb{R}$ where each $p_\ell$ has weighted degree at most $d_\ell$,*
- *and multilinear errors $e_1, \dots, e_q$ with $\deg(e_\ell) \le d_\ell$ and $\|e_\ell\|_2 < \tau$,*

*such that for all $\ell \in [q]$, $F_\ell(x) = p_\ell(x_J, g_1(x), \dots, g_m(x)) + e_\ell(x)$, $\mathcal{G}$ is orthonormal ($\mathbb{E}[g_j] = 0$, $\mathbb{E}[g_j g_k] = \delta_{jk}$), and every $g_j \in \mathcal{G}$ satisfies*
$$\max_{i \in [n] \setminus J} \operatorname{Inf}_i(g_j) \le \Psi(t + m), \qquad \text{and (if } r_j \ge 2\text{)} \quad \max_{1 \le a \le r_j - 1} \|T_{g_j} \otimes_a T_{g_j}\|_F^2 \le \Psi(t + m). \tag{4.1}$$

*Proof.* By induction on $d \ge 1$.

**Base case $d = 1$.** Write $F_\ell(x) = c_\ell + F_\ell^{=1}(x)$ with $F_\ell^{=1}(x) = \sum_{i=1}^n a_{\ell, i} x_i$ and $\|F_\ell^{=1}\|_2 \le 1$ (if $d_\ell = 0$, $F_\ell^{=1} = 0$). Set $\tau_1 := \tau / 3$, $\tau_2 := \tau / 3$, and $S := \lfloor q / \tau_1^2 \rfloor + 1 > q / \tau_1^2$. Define $0 = \overline{T}_0 < \overline{T}_1 < \dots < \overline{T}_S$ by
$$L_k := \left\lceil \frac{\tau_1^2}{\tau_2^2 \, \Psi(\overline{T}_k + q)} \right\rceil, \qquad \overline{T}_{k+1} := \overline{T}_k + L_k, \qquad \rho_k := \Psi(\overline{T}_k + q).$$
We maintain an adaptive band index $k \in \{0, \dots, S-1\}$, band start $T_k \le \overline{T}_k$ (with $T_0 = 0$), and growing coordinate set $J_t = \{i_0, \dots, i_{t-1}\}$ (with $J_0 = \emptyset$). For any $t$, set $h_\ell^{(t)}(x) := \sum_{i \notin J_t} a_{\ell, i} x_i$ and $E(t) := \sum_{\ell=1}^q \|h_\ell^{(t)}\|_2^2 \in [0, q]$. Take the SVD of the $q \times (n-t)$ coefficient matrix of $(h_1^{(t)}, \dots, h_q^{(t)})$:
$$h_\ell^{(t)}(x) = \sum_{j=1}^q A_{\ell j}^{(t)} \sqrt{\lambda_j^{(t)}} v_j^{(t)}(x),$$
where $A^{(t)}$ is $q \times q$ orthogonal, $\lambda_1^{(t)} \ge \dots \ge \lambda_q^{(t)} \ge 0$, and the $v_j^{(t)}$ with $\lambda_j^{(t)} > 0$ are orthonormal linear forms on $[n] \setminus J_t$. Let $\mathcal{K}_t := \{j : \sqrt{\lambda_j^{(t)}} \ge \tau_2\}$ and $\mu_t := \max_{j \in \mathcal{K}_t} \max_{i \notin J_t} \operatorname{Inf}_i(v_j^{(t)})$ ($\mu_t := 0$ if $\mathcal{K}_t = \emptyset$).

Starting at $k = 0$, $T_0 = 0$: within band $k$, advance $t = T_k, T_k + 1, \dots$:
- **Case 1 (Regular stop):** If $E(T_k) - E(t) < \tau_1^2$ and $\mu_t \le \rho_k$, **STOP** with $(k^*, t^*) := (k, t)$.
- **Case 2 (Band close):** If $E(T_k) - E(t) \ge \tau_1^2$, close band $k$ by setting $T_{k+1} := t$, increment $k \leftarrow k + 1$, and repeat.
- **Otherwise** ($E(T_k) - E(t) < \tau_1^2$ and $\mu_t > \rho_k$): choose $j^* \in \mathcal{K}_t$ and $i_t \in [n] \setminus J_t$ achieving $\operatorname{Inf}_{i_t}(v_{j^*}^{(t)}) = \mu_t$, set $J_{t+1} := J_t \cup \{i_t\}$, and advance $t \leftarrow t + 1$. By orthogonality of $A^{(t)}$,
  $$E(t) - E(t+1) = \sum_{\ell=1}^q a_{\ell, i_t}^2 = \sum_{j=1}^q \lambda_j^{(t)} \operatorname{Inf}_{i_t}(v_j^{(t)}) \ge \lambda_{j^*}^{(t)} \mu_t > \tau_2^2 \rho_k.$$

Notice that in band $k$, we cannot execute $L_k$ consecutive greedy steps without triggering Case 2, because $L_k \tau_2^2 \rho_k \ge \tau_1^2$ would give $E(T_k) - E(T_k + L_k) > \tau_1^2$. Hence whenever Case 2 fires, $T_{k+1} \le T_k + L_k \le \overline{T}_k + L_k = \overline{T}_{k+1}$ and $E(T_k) - E(T_{k+1}) \ge \tau_1^2$. Since $E(0) \le q < S \tau_1^2$ and $E(t) \ge 0$, Case 2 occurs at most $S - 1$ times, so Case 1 **must** trigger for some $k^* \in \{0, \dots, S-1\}$ and $t^* \in [T_{k^*}, T_{k^*} + L_{k^*})$.

Set $J := J_{T_{k^*}}$ ($t := T_{k^*} \le \overline{T}_{k^*}$), $\mathcal{G} := \{v_j^{(t^*)} : j \in \mathcal{K}_{t^*}\}$ ($m := |\mathcal{K}_{t^*}| \le q$, orthonormal linear forms supported on $[n] \setminus J_{t^*} \subseteq [n] \setminus J$),
$$p_\ell(x_J, \mathcal{G}) := c_\ell + \sum_{i \in J} a_{\ell, i} x_i + \sum_{j \in \mathcal{K}_{t^*}} A_{\ell j}^{(t^*)} \sqrt{\lambda_j^{(t^*)}} v_j^{(t^*)}, \qquad e_\ell := \sum_{i \in J_{t^*} \setminus J} a_{\ell, i} x_i + \sum_{j \notin \mathcal{K}_{t^*}} A_{\ell j}^{(t^*)} \sqrt{\lambda_j^{(t^*)}} v_j^{(t^*)}.$$
Then $F_\ell = p_\ell + e_\ell$, $\|e_\ell\|_2 \le \sqrt{E(T_{k^*}) - E(t^*)} + \tau_2 < \tau_1 + \tau_2 = \frac{2\tau}{3} < \tau$, $t + m \le \overline{T}_{k^*} + q \le \overline{T}_S + q =: M(1, q, \tau, \Psi)$, and every $g \in \mathcal{G}$ obeys $\max_i \operatorname{Inf}_i(g) \le \mu_{t^*} \le \rho_{k^*} = \Psi(\overline{T}_{k^*} + q) \le \Psi(t + m)$. (If $d_\ell = 0$, $a_{\ell, i} = 0$ and $A_{\ell j}^{(t^*)} \sqrt{\lambda_j^{(t^*)}} = 0$, so $p_\ell = c_\ell$ has degree $0$ and $e_\ell = 0$.)

**Inductive step $d \ge 2$.** Assume Theorem 4.3 holds for degree $d - 1$ with bound $M(d-1, \cdot, \cdot, \cdot)$. Split $F_\ell = F_\ell^{=d} + F_\ell^{<d}$ for $\ell \in [q]$, where $F_\ell^{=d} \in \mathcal{H}_d$ (the Hilbert space of homogeneous degree-$d$ multilinear polynomials on $\{-1, 1\}^n$) has $\|F_\ell^{=d}\|_2 \le 1$ (and $F_\ell^{=d} = 0$ whenever $d_\ell < d$).

Set $\tau_1 := \tau / 5$, $\tau_2 := \tau / 5$, and $S := \lfloor q / \tau_1^2 \rfloor + 1 > q / \tau_1^2$. Define the deterministic worst-case schedule $(\overline{T}_k, \overline{C}_k, \rho_k, L_k)$ recursively for $k = 0, 1, \dots, S-1$ starting from $\overline{T}_0 := 0$, $\overline{C}_0 := 0$, $\rho_{\min}^{(-1)} := 1$:
1. Given $(\overline{T}_k, \overline{C}_k)$, set
   $$q_k := 2 \overline{T}_k + q, \qquad B_k := 1 + 3^{d/2} \overline{C}_k, \qquad \tau'_k := \min\!\left(1, \, \frac{\tau}{5(3^{d/2 + 1} \overline{C}_k + B_k + 1)}\right), \qquad \Psi'_k(x) := \Psi(x + q),$$
   and $M_k^{\mathrm{low}} := M(d - 1, q_k, \tau'_k, \Psi'_k)$.
2. Choose the band-$k$ regularity threshold
   $$\rho_k := \min\!\left(\frac{\tau^2}{625 q^3 (M_k^{\mathrm{low}} + 1)}, \;\; \frac{\Psi(M_k^{\mathrm{low}} + q)}{\bigl(1 + 10 q \sqrt{M_k^{\mathrm{low}} + 1}\bigr)^2}, \;\; \frac{1}{144 q^2 (M_k^{\mathrm{low}} + 1)}\right) \in (0, 1).$$
3. Set $L_k := \bigl\lceil \frac{\tau_1^2}{\tau_2^2 \, \rho_k} \bigr\rceil$, $\overline{T}_{k+1} := \overline{T}_k + L_k$, $\rho_{\min}^{(k)} := \min(\rho_{\min}^{(k-1)}, \rho_k)$, and
   $$\overline{C}_{k+1} := \frac{\overline{T}_{k+1}}{\sqrt{\rho_{\min}^{(k)}}} \left(1 + \frac{2^{d/2}}{\sqrt{\rho_{\min}^{(k)}}}\right)^{\overline{T}_{k+1}}.$$

For any unit vector $v \in \mathcal{H}_d$, define its structural non-regularity
$$\mu(v) := \max\!\left\{\max_{i \in [n]} \operatorname{Inf}_i(v), \;\; \max_{1 \le a \le d - 1} \|T_v \otimes_a T_v\|_F^2\right\}.$$
We now run the **adaptive band-closing greedy subspace process** in $\mathcal{H}_d$, maintaining a growing sequence of rank-1 products $w_0, w_1, \dots \in \mathcal{H}_d$ and subspaces $U_t := \operatorname{span}\{w_0, \dots, w_{t-1}\}$ ($U_0 := \{0\}$). At step $t$, let $h_\ell^{(t)} := F_\ell^{=d} - \Pi_{U_t}(F_\ell^{=d}) \in U_t^\perp$, let $E(t) := \sum_{\ell=1}^q \|h_\ell^{(t)}\|_2^2 \in [0, q]$, and take the SVD of $(h_1^{(t)}, \dots, h_q^{(t)})$ in $U_t^\perp$:
$$h_\ell^{(t)} = \sum_{j=1}^q A_{\ell j}^{(t)} \sqrt{\lambda_j^{(t)}} v_j^{(t)},$$
where $A^{(t)}$ is $q \times q$ orthogonal, $\lambda_1^{(t)} \ge \dots \ge \lambda_q^{(t)} \ge 0$, and the $v_j^{(t)}$ with $\lambda_j^{(t)} > 0$ are orthonormal vectors in $U_t^\perp \subseteq \mathcal{H}_d$. Let $\mathcal{K}_t := \{j : \sqrt{\lambda_j^{(t)}} \ge \tau_2\}$ and $\mu_t := \max_{j \in \mathcal{K}_t} \mu(v_j^{(t)})$ ($\mu_t := 0$ if $\mathcal{K}_t = \emptyset$).

Starting at $k = 0, T_0 = 0$: within band $k$, advance $t = T_k, T_k + 1, \dots$:
- **Case 1 (Regular stop):** If $E(T_k) - E(t) < \tau_1^2$ and $\mu_t \le \rho_k$, **STOP** with $(k^*, t^*) := (k, t)$.
- **Case 2 (Band close):** If $E(T_k) - E(t) \ge \tau_1^2$, set $T_{k+1} := t$, increment $k \leftarrow k + 1$, and repeat.
- **Otherwise** ($E(T_k) - E(t) < \tau_1^2$ and $\mu_t > \rho_k$): choose $j^* \in \mathcal{K}_t$ with $\mu(v_{j^*}^{(t)}) = \mu_t > \rho_k$.
  - If $\operatorname{Inf}_i(v_{j^*}^{(t)}) = \mu_t$ for some $i \in [n]$, set $A_t(x) := x_i$ (deg $1$), $B_t(x) := D_i v_{j^*}^{(t)}(x) / \sqrt{\mu_t}$ (deg $d-1$, $\|B_t\|_2 = 1$), and $w_t := (A_t B_t)^{=d} = A_t B_t$ ($\|w_t\|_2 = 1 \le 2^{d/2}$, $\langle v_{j^*}^{(t)}, w_t \rangle = \sqrt{\mu_t}$).
  - Otherwise $\|T_{v_{j^*}^{(t)}} \otimes_a T_{v_{j^*}^{(t)}}\|_F^2 = \mu_t$ for some $1 \le a \le d - 1$; let $A_t$ (deg $a$) and $B_t$ (deg $d - a$) be the unit-norm polynomials from the top singular pair of $M_a(T_{v_{j^*}^{(t)}})$ (as in Lemma 3.1, Branch 2), and set $w_t := (A_t B_t)^{=d}$. By (3.2) and the inner-product identity in Lemma 3.1, $\|w_t\|_2 \le \sqrt{\binom{d}{a}} \le 2^{d/2}$ and $\langle v_{j^*}^{(t)}, w_t \rangle = \sqrt{\binom{d}{a}} \sigma_1 \ge \sqrt{\binom{d}{a} \mu_t}$.

  In both subcases, setting $w_t^\perp := w_t - \Pi_{U_t}(w_t)$ (since $v_{j^*}^{(t)} \in U_t^\perp$ and $\|v_{j^*}^{(t)}\|_2 = 1$):
  1. *(Distance lower bound)* $\|w_t^\perp\|_2 \ge \langle v_{j^*}^{(t)}, w_t^\perp \rangle = \langle v_{j^*}^{(t)}, w_t \rangle \ge \sqrt{\mu_t} > \sqrt{\rho_k}$.
  2. *(Total energy drop)* Setting $U_{t+1} := U_t + \mathbb{R} w_t$ and unit vector $\hat{u} := w_t^\perp / \|w_t^\perp\|_2 \in U_t^\perp$, orthogonality of $A^{(t)}$ gives
     $$E(t) - E(t+1) = \sum_{\ell=1}^q \langle h_\ell^{(t)}, \hat{u} \rangle^2 = \sum_{j=1}^q \lambda_j^{(t)} \langle v_j^{(t)}, \hat{u} \rangle^2 \ge \lambda_{j^*}^{(t)} \frac{\langle v_{j^*}^{(t)}, w_t \rangle^2}{\|w_t\|_2^2} \ge \tau_2^2 \mu_t > \tau_2^2 \rho_k.$$

Just as in $d = 1$, band $k$ cannot take $L_k$ greedy steps without hitting Case 2 (since $L_k \tau_2^2 \rho_k \ge \tau_1^2$), so $T_{k+1} \le T_k + L_k \le \overline{T}_{k+1}$ and $E(T_k) - E(T_{k+1}) \ge \tau_1^2$. Since $E(0) \le q < S \tau_1^2$, Case 1 **must** occur for some $k^* \in \{0, \dots, S-1\}$ and $t^* \in [T_{k^*}, T_{k^*} + L_{k^*})$, with $T_{k^*} \le \overline{T}_{k^*}$.

**Coefficient bound at $T_{k^*}$.** Every step $s < T_{k^*}$ belonged to some band $j < k^*$, hence satisfied $\|w_s^\perp\|_2 > \sqrt{\rho_j} \ge \sqrt{\rho_{\min}^{(k^*-1)}}$ and $\|w_s\|_2 \le 2^{d/2}$. For each $\ell \in [q]$, $\|\Pi_{U_{T_{k^*}}}(F_\ell^{=d})\|_2 \le \|F_\ell^{=d}\|_2 \le 1$, so by Lemma 4.1 the unique expansion $\Pi_{U_{T_{k^*}}}(F_\ell^{=d}) = \sum_{s=0}^{T_{k^*}-1} c_{\ell, s} w_s$ satisfies
$$\sum_{s=0}^{T_{k^*}-1} |c_{\ell, s}| \le \overline{C}_{k^*}$$
(and $c_{\ell, s} = 0$ whenever $d_\ell < d$, since $F_\ell^{=d} = 0$).

**Pythagorean band drop & lower-degree recursion.** Since $U_{T_{k^*}} \subseteq U_{t^*}$, Pythagoras's theorem gives for every $\ell \in [q]$:
$$\|h_\ell^{(T_{k^*})} - h_\ell^{(t^*)}\|_2^2 = \|h_\ell^{(T_{k^*})}\|_2^2 - \|h_\ell^{(t^*)}\|_2^2 \le E(T_{k^*}) - E(t^*) < \tau_1^2.$$
Write $F_\ell^{=d} = \Pi_{U_{T_{k^*}}}(F_\ell^{=d}) + h_\ell^{(t^*)} + (h_\ell^{(T_{k^*})} - h_\ell^{(t^*)})$ and substitute $w_s = A_s B_s - (A_s B_s)^{<d}$:
$$F_\ell = \sum_{s=0}^{T_{k^*}-1} c_{\ell, s} A_s B_s + \sum_{j \in \mathcal{K}_{t^*}} A_{\ell j}^{(t^*)} \sqrt{\lambda_j^{(t^*)}} v_j^{(t^*)} + Q_\ell + \bigl(h_\ell^{(T_{k^*})} - h_\ell^{(t^*)}\bigr) + \sum_{j \notin \mathcal{K}_{t^*}} A_{\ell j}^{(t^*)} \sqrt{\lambda_j^{(t^*)}} v_j^{(t^*)}, \tag{4.2}$$
where $Q_\ell := F_\ell^{<d} - \sum_{s=0}^{T_{k^*}-1} c_{\ell, s} (A_s B_s)^{<d}$ has degree at most $\min(d_\ell, d - 1)$ (equal to $F_\ell$ when $d_\ell < d$) and $\|Q_\ell\|_2 \le 1 + 3^{d/2} \overline{C}_{k^*} = B_{k^*}$.

Apply the degree-$(d-1)$ induction hypothesis simultaneously to the $2 T_{k^*} + q \le q_{k^*}$ polynomials
$$\{A_s, B_s : 0 \le s < T_{k^*}\} \cup \{Q_\ell / B_{k^*} : 1 \le \ell \le q\}$$
(padding with zero polynomials to size $q_{k^*}$ if $T_{k^*} < \overline{T}_{k^*}$) with tolerance $\tau'_{k^*}$ and growth function $\Psi'_{k^*}(x) = \Psi(x + q)$. This yields a coordinate set $J \subseteq [n]$ of size $t$, an orthonormal collection $\mathcal{G}_{\mathrm{low}}$ of $m_{\mathrm{low}}$ homogeneous polynomials of degrees $\le d - 1$ on $[n] \setminus J$ satisfying (4.1) with $\Psi(t + m_{\mathrm{low}} + q)$, and approximations $\tilde{A}_s, \tilde{B}_s, \tilde{Q}_{\ell, \mathrm{norm}}$ of matching individual degrees with $L^2$ errors $< \tau'_{k^*}$ and $t + m_{\mathrm{low}} \le M_{k^*}^{\mathrm{low}}$.

**Variable cleaning & Löwdin orthonormalization at degree $d$.** Let $m_d := |\mathcal{K}_{t^*}| \le q$, and relabel $\{v_j^{(t^*)} : j \in \mathcal{K}_{t^*}\}$ as $v_1, \dots, v_{m_d}$. If $m_d = 0$, set $\mathcal{G} := \mathcal{G}_{\mathrm{low}}$. If $m_d \ge 1$, for each $j \in [m_d]$, let $\tilde{v}_j \in \mathcal{H}_d$ be obtained from $v_j$ by zeroing out every monomial containing a variable in $J$. Since $\max_i \operatorname{Inf}_i(v_j) \le \mu_{t^*} \le \rho_{k^*}$ and $|J| = t \le M_{k^*}^{\mathrm{low}}$,
$$\|v_j - \tilde{v}_j\|_2^2 \le \sum_{i \in J} \operatorname{Inf}_i(v_j) \le M_{k^*}^{\mathrm{low}} \rho_{k^*} \implies \|v_j - \tilde{v}_j\|_2 \le \zeta_{k^*} := \sqrt{M_{k^*}^{\mathrm{low}} \rho_{k^*}}.$$
By our definition of $\rho_{k^*}$, $3 m_d \zeta_{k^*} \le 3 q \sqrt{(M_{k^*}^{\mathrm{low}} + 1) \rho_{k^*}} \le \frac{1}{4}$. Applying Lemma 4.2 to $\tilde{v}_1, \dots, \tilde{v}_{m_d}$ produces orthonormal homogeneous degree-$d$ polynomials $g_1^{\mathrm{top}}, \dots, g_{m_d}^{\mathrm{top}}$ supported strictly on $[n] \setminus J$ with $\|g_j^{\mathrm{top}} - v_j\|_2 \le 5 q \zeta_{k^*}$. Define $\mathcal{G} := \mathcal{G}_{\mathrm{low}} \cup \{g_1^{\mathrm{top}}, \dots, g_{m_d}^{\mathrm{top}}\}$ (size $m = m_{\mathrm{low}} + m_d \le m_{\mathrm{low}} + q$). Since every polynomial in $\mathcal{G}_{\mathrm{low}}$ has degree $\le d - 1$ while every $g_j^{\mathrm{top}}$ is homogeneous of degree $d$, $\mathcal{G}$ is **orthonormal** on $[n] \setminus J$. Moreover, $t + m \le t + m_{\mathrm{low}} + q \le M_{k^*}^{\mathrm{low}} + q$, so:
- Every $g \in \mathcal{G}_{\mathrm{low}}$ obeys (4.1) with $\Psi(t + m_{\mathrm{low}} + q) \le \Psi(t + m)$.
- Every $g_j^{\mathrm{top}}$ obeys, for all $i \in [n] \setminus J$ and $1 \le a \le d - 1$:
  $$\sqrt{\operatorname{Inf}_i(g_j^{\mathrm{top}})} = \|D_i g_j^{\mathrm{top}}\|_2 \le \|D_i v_j\|_2 + \|g_j^{\mathrm{top}} - v_j\|_2 \le \sqrt{\rho_{k^*}} + 5 q \zeta_{k^*} \le \sqrt{\Psi(M_{k^*}^{\mathrm{low}} + q)} \le \sqrt{\Psi(t + m)},$$
  $$\|T_{g_j^{\mathrm{top}}} \otimes_a T_{g_j^{\mathrm{top}}}\|_F \le \|T_{v_j} \otimes_a T_{v_j}\|_F + 2 \|g_j^{\mathrm{top}} - v_j\|_2 \le \sqrt{\rho_{k^*}} + 10 q \zeta_{k^*} \le \sqrt{\Psi(M_{k^*}^{\mathrm{low}} + q)} \le \sqrt{\Psi(t + m)},$$
  using submultiplicativity $\|T' \otimes_a T' - T \otimes_a T\|_F \le \|(T' - T) \otimes_a T'\|_F + \|T \otimes_a (T' - T)\|_F \le 2 \|T' - T\|_F$ and the second clause in the definition of $\rho_{k^*}$.

Finally, define $p_\ell(x_J, \mathcal{G}) := \sum_{s=0}^{T_{k^*}-1} c_{\ell, s} p_{A_s} p_{B_s} + \sum_{j=1}^{m_d} A_{\ell j}^{(t^*)} \sqrt{\lambda_j^{(t^*)}} g_j^{\mathrm{top}} + B_{k^*} p_{Q_\ell / B_{k^*}}$ (which has weighted degree $\le d_\ell$). From (4.2), using Cauchy–Schwarz and $\|h_\ell^{(t^*)}\|_2 \le 1$ on the $v_j \mapsto g_j^{\mathrm{top}}$ substitution:
$$\left\|\sum_{j=1}^{m_d} A_{\ell j}^{(t^*)} \sqrt{\lambda_j^{(t^*)}} (v_j - g_j^{\mathrm{top}})\right\|_2 \le \sqrt{\sum_{j=1}^{m_d} (A_{\ell j}^{(t^*)})^2 \lambda_j^{(t^*)}} \cdot \sqrt{m_d} \cdot 5 q \zeta_{k^*} \le 5 q^{3/2} \zeta_{k^*} \le \frac{\tau}{5}.$$
Combining all five error components in (4.2) (using $\|A_s B_s - \tilde{A}_s \tilde{B}_s\|_2 < 3^{d/2+1}\tau'_{k^*}$ as in Theorem 1):
$$\|e_\ell\|_2 < \tau_1 + \tau_2 + 5 q^{3/2} \zeta_{k^*} + \bigl(\overline{C}_{k^*} \cdot 3^{d/2+1} + B_{k^*}\bigr)\tau'_{k^*} \le \frac{\tau}{5} + \frac{\tau}{5} + \frac{\tau}{5} + \frac{\tau}{5} = \frac{4\tau}{5} < \tau.$$
Setting $M(d, q, \tau, \Psi) := \max_{0 \le k < S} (M_k^{\mathrm{low}} + q)$ completes the induction. $\square$

### Proof of Theorem 2

Given $d \ge 1$, $\tau \in (0, 1)$, and non-increasing $\Phi : \mathbb{N} \to (0, 1)$, define the non-increasing function $\Psi : \mathbb{N} \to (0, 1)$ by
$$\Psi(M) := \min\!\left\{\left(\frac{\Phi(M)^3}{240 (M+1)^4 \sqrt{d} \cdot 4^d}\right)^4, \;\; \frac{\Phi(M)^5}{24000 (M+1)^8 d \cdot 9^{d-1}}, \;\; \frac{1}{K(d, M+1, M+1)^4}\right\},$$
where $K(d, m, t)$ is the explicit constant from Proposition 2.5(2). Apply Theorem 4.3 with $q = 1$ to $F_1 := f$, parameters $(d, 1, \tau, \Psi)$. This produces $J = \{i_1, \dots, i_t\}$, orthonormal $\mathcal{G} = \{g_1, \dots, g_m\}$ on $[n] \setminus J$ with $t + m \le M(d, 1, \tau, \Psi)$, $p$ of weighted degree $\le d$, and $e$ with $\|e\|_2 < \tau$ satisfying $f = p(x_J, G(x)) + e$. If $m = 0$, all conclusions hold immediately; if $m \ge 1$, since $m, t \le t + m$, (4.1) ensures that both (2.7) (with $\delta = \Phi(t+m)$) and the hypotheses of Proposition 2.5(2) hold, giving joint orthant CDF distance $< \Phi(t + m)$ to $\mathcal{N}(0, I_m)$ and $\|p(x_J, N)\|_2 \le \sqrt{2}\|p(x_J, G(x))\|_2 = \sqrt{2}\|f - e\|_2 \le \sqrt{2}(1 + \tau)$. $\square$

---

## 5. Exact Computational Verification Summary

The accompanying pure-stdlib, exact-arithmetic script `verify.py` (using exclusively `int` and `fractions.Fraction`; zero `float`, `complex`, `/`, negative powers, or `random`) passes `.venv/bin/python -B -W error -u verify.py` across 6 independent verification suites:
1. **Suite 1 (Lemma 2.1 — Exact $C^4$ Spline Cutoff):** Symbolically integrates $630 s^4(1-s)^4$, verifies all boundary values $\psi^{(k)}(0), \psi^{(k)}(1)$ ($k \le 4$), checks exact polynomial identity of all four $(v, w)$-factorizations, verifies $|\psi'| \le 3$, $|\psi''| \le 40$, $|\psi'''| \le 480$, $|\psi^{(4)}| \le 2835$ via the four algebraic envelope bounds and across $1001$ exact rational points, and checks $\frac{1}{5} + \frac{1}{3} + \frac{1}{3} = \frac{13}{15} < 1$.
2. **Suite 2 (Lemma 3.1 — Exact Contraction-SVD Energy Decrement & Spillover):** Evaluates exact rational tensors, matricizations, contractions, rational power-iteration singular pairs, fixed-step $\lambda$, exact inner-product identity, norm bound $\|w\|_2^2 \le \binom{r}{a}$, strict energy decrement, and exact $2^n$-point Boolean cube spillover $\|(AB)^{<r}\|_2^2 \le 3^r \|A\|_2^2 \|B\|_2^2$ across degrees $r \in \{2, 3, 4\}$.
3. **Suite 3 (Lemma 2.3 — Exact Hermite Contraction Variance & Cross-Contraction Domination):** Computes exact Gaussian mean and variance of $M_{12}(Z) = \frac{1}{d_1}\langle \nabla g_1(Z), \nabla g_2(Z)\rangle$ via exact double-factorial Wick expectations over all degree pairs $(d_1, d_2) \in \{(2,2), (3,3), (4,4), (1,2), (2,1), (1,3), (2,3), (3,2)\}$ (plus an orthogonal pair $(g_2, g_2^\perp)$ at $(2,2)$), verifies exact inequality (2.2) (with exact equality at identical $(2,2)$ and at $(1,2), (2,1), (1,3)$), verifies $2^{s_2}\binom{m_1+m_2-2s_2}{m_1-s_2} \le \binom{m_1+m_2}{m_1}$ for all $0 \le m_1, m_2 \le 8$, verifies cross-contraction domination (Lemma 2.3(3)), and verifies $\max_i \operatorname{Inf}_i(g)^2 \le r^2 \|T_g \otimes_{r-1} T_g\|_F^2$.
4. **Suite 4 (Theorem 1 — Concrete Single-Level Decomposition on $\{-1, 1\}^6$):** Runs the exact rational Lemma 3.1 fixed-step decomposition with lower-degree spillover on concrete degree-$2$ and degree-$3$ homogeneous top parts $f^{=d}$ on $\{-1, 1\}^6$ and verifies exact pointwise reconstruction on all $2^6 = 64$ inputs, exact $\|e\|_2^2 < \tau^2$, and total energy drop $\le \|f^{=d}\|_2^2$ (with full 2-level degree-2 recursion independently checked in `notes/check-82-verify.py`).
5. **Suite 5 (Theorem 2 Building Blocks & Proposition 0 Degeneracy Witness):** Verifies Lemma 4.1 (QR back-substitution on ill-conditioned rational vectors), Lemma 4.2 (Löwdin scalar spectral inequalities on $[\frac{3}{4}, \frac{5}{4}]$; concrete rational SPD Gram matrices independently verified in `notes/check-82-verify.py`), the exact Pythagorean SVD energy-drop identity in Theorem 4.3 for multi-polynomial tuples, and an exact rational Pythagorean witness $(c, \eta) = (\frac{40}{41}, \frac{9}{41})$ of Proposition 0 on $\{-1, 1\}^9$ (all $512$ inputs).
6. **Suite 6 (Theorem 1 Inductive Recurrence Constants):** Verifies in exact rational arithmetic that the explicit constants $A_d, B_d, D_d, E_d, C_d^{(t)}, C_d^{(m)}, C_d^{(w)}$ close every inductive inequality in (3.4) for $d = 1, 2, 3, 4, 5$ across a rational grid of $(\delta, \tau) \in (0, 1)^2$.

---

## References

- I. Ben-Eliezer, S. Lovett, and A. Yadin, *"Polynomial Threshold Functions: Structure, Approximation and Pseudorandomness"*, `arXiv:0911.3473v3` / `ECCC TR09-118`, 2009.
- A. Bonami, *"Étude des coefficients de Fourier des fonctions de $L^p(G)$"*, Ann. Inst. Fourier **20**(2):335–402, 1970.
- W. Beckner, *"Inequalities in Fourier analysis"*, Ann. of Math. **102**(1):159–182, 1975.
- A. De and R. A. Servedio, *"Efficient Deterministic Approximate Counting for Low-Degree Polynomial Threshold Functions"*, Proc. 46th ACM STOC, pp. 832–841, 2014 (`arXiv:1311.7178` / `ECCC TR13-173`, 2013).
- A. De, E. Mossel, and J. Neeman, *"Noise Stability is Computable and Approximately Low-Dimensional"*, Proc. 32nd CCC, 2017 (`arXiv:1701.01483`), and *"Non-Interactive Simulation of Correlated Distributions is Decidable"*, SODA 2018 (`arXiv:1701.01485`).
- I. Diakonikolas, P. Gopalan, R. Jaiswal, R. A. Servedio, and E. Viola, *"Bounded Independence Fools Halfspaces"*, FOCS 2009 / SIAM J. Comput. **39**(8):3441–3462, 2010.
- I. Diakonikolas, R. A. Servedio, L.-Y. Tan, and A. Wan, *"A Regularity Lemma, and Low-Weight Approximators, for Low-Degree Polynomial Threshold Functions"*, CCC 2010.
- C.-G. Esseen, *"On the Liapunoff limit of error in the theory of probability"*, Ark. Mat. Astron. Fys. **28A**(9):1–19, 1942.
- E. Mossel, R. O'Donnell, and K. Oleszkiewicz, *"Noise stability of functions with low influences: Invariance and optimality"*, Ann. of Math. **171**(1):295–341, 2010.
- E. Nelson, *"The free Markoff field"*, J. Funct. Anal. **12**:211–227, 1973.
- I. Nourdin and G. Peccati, *"Stein's method on Wiener chaos"*, Probab. Theory Related Fields **145**:75–118, 2009.
- I. Nourdin, G. Peccati, and G. Reinert, *"Invariance principles for homogeneous sums: universality of Gaussian Wiener chaos"*, Ann. Probab. **38**(5):1947–1985, 2010.
- D. Nualart and G. Peccati, *"Central limit theorems for sequences of multiple stochastic integrals"*, Ann. Probab. **33**(1):177–193, 2005.
- G. Peccati and C. A. Tudor, *"Gaussian limits for vector-valued multiple stochastic integrals"*, Séminaire de Probabilités XXXVIII, pp. 247–262, 2005.
- I. G. Shevtsova, *"An improvement of convergence rate estimates in the Lyapunov theorem"*, Dokl. Math. **82**(3):862–864, 2010.
