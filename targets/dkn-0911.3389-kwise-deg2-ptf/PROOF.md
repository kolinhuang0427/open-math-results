# Near-Optimal Bounded Independence for Gaussian Degree-2 PTFs and Improved Bounds for Boolean Degree-2 PTFs

## 1. Exact Problem Statement, Main Theorems, and Scope Honesty

### 1.1 Verbatim Primary Sources

1. **Diakonikolas–Kane–Nelson (`arXiv:0911.3389v2` [cs.CC], Feb 2010 / *FOCS 2010*, §1 L292–303):**
   > The problem we study is the following: How large must $k = k(n,d,\varepsilon)$ be in order for *every* $k$-wise independent distribution on $\{-1,1\}^n$ to $\varepsilon$-fool the class of degree-$d$ PTF's? The $d=1$ case of this problem was recently considered in [DGJSV09], where it was shown that $k(n,1,\varepsilon) = \widetilde{\Theta}(1/\varepsilon^2)$, independent of $n$, with an alternative proof to much of the argument given in [KNW10]. The main open problem in [DGJSV09] was to identify $k = k(n,d,\varepsilon)$ for $d\ge 2$. In this work, we make progress on this question by proving the following:
   >
   > **Theorem (`main`).** Any $\widetilde{\Omega}(\varepsilon^{-9})$-wise independent distribution on $\{-1,1\}^n$ $\varepsilon$-fools all degree-$2$ PTFs.

   In Appendix D.2 (`Theorem main-regular-gaussian`, L1849–1857), Diakonikolas–Kane–Nelson proved that $k = O(\varepsilon^{-8})$-wise independent standard Gaussians $\varepsilon$-fool all degree-$2$ Gaussian PTFs.

2. **Ryan O'Donnell (`arXiv:1204.6447v1`, Apr 2012, Problem 21 "`k`-wise Independence for PTFs", `open-problems.tex` L227–232):**
   > Fix $d \in \mathbb{N}$ and $\varepsilon \in (0,1)$. Determine the least $k = k(d,\varepsilon)$ such that the following holds: If $p : \mathbb{R}^n \to \mathbb{R}$ is any degree-$d$ multivariate polynomial, and $\mathbf{X}$ is any $\mathbb{R}^n$-valued random variable with the property that each $\mathbf{X}_i$ has the standard Gaussian distribution and each collection $\mathbf{X}_{i_1}, \dots, \mathbf{X}_{i_k}$ is independent, then $|\Pr[p(\mathbf{X}) \ge 0] - \Pr[p(\mathbf{Z}) \ge 0]| \le \varepsilon$, where $\mathbf{Z}$ has the standard $n$-dimensional Gaussian distribution.
   >
   > - For $d = 1$, Diakonikolas, Gopalan, Jaiswal, Servedio, and Viola [DGJ+09] showed that $k = O(1/\varepsilon^2)$ suffices. For $d = 2$, Diakonikolas, Kane, and Nelson [DKN10] showed that $k = O(1/\varepsilon^8)$ suffices. For general $d$, Kane [Kan11b] showed that $O_d(1) \cdot \varepsilon^{-2^{O(d)}}$ suffices and that $\Omega(d^2/\varepsilon^2)$ is necessary.

### 1.2 Main Results

Throughout, for $\varepsilon \in (0, 1/4]$ we write $\mathcal{L} := \ln(4/\varepsilon) \ge \ln 16 > 2.77$, and we define $\mathrm{sgn}(t) := +1$ for $t \ge 0$ and $-1$ for $t < 0$ (matching `arXiv:0911.3389v2` L269–270). Since $\mathrm{sgn}(t) = 2\cdot \mathbf{1}_{t \ge 0} - 1$, fooling $\mathbf{1}_{p \ge 0}$ to error $\varepsilon/2$ is equivalent to fooling $\mathrm{sgn}(p)$ to error $\varepsilon$.

- **Theorem 1 (Near-Optimal Gaussian $k$-wise Independence and Explicit $\ell_1$-Sandwiching for Degree-2 PTFs — Closing Problem 21 at $d=2$ up to Polylog Factors).**
  *For every $n \ge 1$, every degree-$2$ polynomial $p : \mathbb{R}^n \to \mathbb{R}$, and every $\varepsilon \in (0, 1/4]$, there exist explicit polynomials $P_{\mathrm{low}}, P_{\mathrm{up}} : \mathbb{R}^n \to \mathbb{R}$ of total degree at most*
  $$k(\varepsilon) = 4 \left\lceil 2.5 \times 10^{20} \frac{\ln^8(4/\varepsilon)}{\varepsilon^2} \right\rceil \le 10^{21}\frac{\ln^8(4/\varepsilon)}{\varepsilon^2} + 4 = O\!\left(\frac{\log^8(1/\varepsilon)}{\varepsilon^2}\right)$$
  *such that:*
  1. *(Pointwise sandwiching)* $P_{\mathrm{low}}(z) \le \mathbf{1}_{p(z) \ge 0} \le P_{\mathrm{up}}(z)$ *for all* $z \in \mathbb{R}^n$;
  2. *($\ell_1$-approximation)* $\mathbb{E}_{Z \sim \mathcal{N}(0, I_n)}[P_{\mathrm{up}}(Z) - P_{\mathrm{low}}(Z)] \le \varepsilon$.

  *Consequently, for every $\mathbb{R}^n$-valued random vector $\mathbf{X}$ whose moments up to degree $k(\varepsilon)$ match those of $\mathbf{Z} \sim \mathcal{N}(0, I_n)$ — and in particular for every $k(\varepsilon)$-wise independent standard Gaussian vector $\mathbf{X}$ — we have*
  $$\left|\Pr[p(\mathbf{X}) \ge 0] - \Pr[p(\mathbf{Z}) \ge 0]\right| \le \varepsilon.$$
  *(Combined with Kane's $\Omega(\varepsilon^{-2})$ lower bound, this establishes $k_{\mathrm{Gauss}}(n, 2, \varepsilon) = \widetilde{\Theta}(\varepsilon^{-2})$, improving the 16-year-old $O(\varepsilon^{-8})$ upper bound of [DKN10] by six powers of $\varepsilon^{-1}$. For $\varepsilon \in (1/4, 1)$, applying Theorem 1 at $\varepsilon_0 = 1/4$ directly yields $O(1)$-degree pointwise sandwiching polynomials with $\ell_1$-error $\le 1/4 < \varepsilon$, closing O'Donnell Problem 21 across the full range $\varepsilon \in (0, 1)$.)*

- **Theorem 2 (Improved Degree-2 Spectral Invariance Principle).**
  *Let $p : \{-1,1\}^n \to \mathbb{R}$ be a multilinear degree-$2$ polynomial with $\mathrm{Var}(p(X)) = 1$ and $\max_{1 \le i \le n} \mathrm{Inf}_i(p) \le \tau$, where $X \sim \mathcal{U}(\{-1,1\}^n)$ and $G \sim \mathcal{N}(0, I_n)$. For every $\varepsilon \in (0, 1/4]$, if $\tau \le 10^{-30} \varepsilon^4 / \ln^8(4/\varepsilon)$, then*
  $$\sup_{t \in \mathbb{R}} \left|\Pr[p(X) \ge t] - \Pr[p(G) \ge t]\right| \le \varepsilon.$$
  *Equivalently, for all $\tau \in (0, 1/4]$,*
  $$\sup_{t \in \mathbb{R}} \left|\Pr[p(X) \ge t] - \Pr[p(G) \ge t]\right| \le C_{\mathrm{inv}} \cdot \tau^{1/4} \ln^2(4/\tau)$$
  *for an explicit universal constant $C_{\mathrm{inv}} \le 10^8$. (This improves the Mossel–O'Donnell–Oleszkiewicz [MOO10] $O(\tau^{1/9})$ rate for degree-$2$ multilinear polynomials to $\widetilde{O}(\tau^{1/4})$.)*

- **Theorem 3 (Fooling Regular Boolean Degree-2 PTFs with $\widetilde{O}(\varepsilon^{-2})$-wise Independence).**
  *Let $p : \{-1,1\}^n \to \mathbb{R}$ be a multilinear degree-$2$ polynomial with $\mathrm{Var}(p(X)) = 1$ and $\max_{1 \le i \le n} \mathrm{Inf}_i(p) \le \tau$. For every $\varepsilon \in (0, 1/4]$, if $\tau \le 10^{-37} \varepsilon^4 / \ln^8(4/\varepsilon)$, then every $K_2$-wise independent distribution $Y$ on $\{-1,1\}^n$ with*
  $$K_2 = O\!\left(\frac{\log^9(1/\varepsilon)}{\varepsilon^2}\right)$$
  *satisfies $|\Pr[p(Y) \ge 0] - \Pr[p(X) \ge 0]| \le \varepsilon$.*

- **Theorem 4 (General Boolean Degree-2 PTFs Fooled by $\widetilde{O}(\varepsilon^{-4})$-wise Independence).**
  *For every $\varepsilon \in (0, 1/4]$, every $k$-wise independent distribution on $\{-1,1\}^n$ with $k = \widetilde{O}(\varepsilon^{-4})$ $\varepsilon$-fools all degree-$2$ PTFs on $\{-1,1\}^n$. Equivalently (by Bazzi's LP duality), every degree-$2$ PTF on $\{-1,1\}^n$ admits degree-$\widetilde{O}(\varepsilon^{-4})$ $\ell_1$-sandwiching polynomials. (This improves the 16-year-old $\widetilde{O}(\varepsilon^{-9})$ Boolean bound of [DKN10] by five powers of $\varepsilon^{-1}$.)*

### 1.3 Proof Architecture and Key Innovations

Where did Diakonikolas–Kane–Nelson [DKN10] lose six powers of $\varepsilon^{-1}$ in the Gaussian setting ($O(\varepsilon^{-8})$ vs. $\Omega(\varepsilon^{-2})$) and seven powers in the Boolean setting ($\widetilde{O}(\varepsilon^{-9})$)? Four independent bottlenecks compounded multiplicatively:

1. **Worst-case Carbery–Wright anticoncentration ($\sqrt{\eta}$) applied globally.** Carbery–Wright gives $\Pr[|p(G) - t| \le \eta] = O(\sqrt{\eta})$, which is only tight near rank $1$ ($S_2 \approx 0$). We prove an exact 2-line characteristic-function bound $|\mathbb{E}[e^{isW}]| \le (1 + 2s^2\mathrm{Var}(W))^{-1/4}$ (Lemma 1), yielding sharp two-block spectral anticoncentration $\min(7\sqrt{\eta}, \, O(\frac{\eta}{\sqrt{S_2}}\ln(2 + S_2/\eta)))$ that degrades linearly in $\eta$ whenever the non-leading spectral variance $S_2^2 = 1 - w_1$ is non-negligible. Splitting off the single leading eigen-direction $u_1(z) = \langle v_1, z \rangle$ as a linear coordinate lets its perturbation be absorbed directly via root counting ($\le 2$ roots of a univariate quadratic) at scale $c'_0 = \widetilde{\Theta}(\varepsilon^{-1})$.
2. **Isotropic FT-mollification and uncentered Taylor expansion around $0$.** In [DKN10], putting all large eigenvalues $\ge \delta$ into one PSD quadratic form $p_1$ gave $\mathrm{tr}(A_{p_1}) \le 1/\delta$ and forced isotropic scale $c = \varepsilon^{-4}$ (giving $k \sim c^2 = \varepsilon^{-8}$). We introduce:
   - **Dyadic eigenvalue bucketing** into $L = O(\ln(1/\varepsilon))$ PSD buckets $A_a$ with eigenvalues in $(\Lambda_a/2, \Lambda_a]$ and Frobenius norm $\sigma_a \ge \Lambda_a/2$;
   - **Anisotropic B-spline product FT-mollification** $K(u, v) = \prod c_i B_q^{(1)}(c_i z_i)$ (Lemma 2) with unit derivative norm $\|(B_q^{(1)})^{(k)}\|_1 \le 1$ and exponentially decaying tail $\le 4\cdot 4^{-q}$ at $t_0 = 4q = O(\ln(1/\varepsilon))$;
   - **Exact Beta-kernel higher-derivative identity** for even functions under $t = x^2$ (Lemma 3): $\partial_t^\alpha \Phi(t) = \prod \frac{\alpha_a!}{(2\alpha_a)!} \mathbb{E}[\partial_x^{2\alpha} F(U\odot\sqrt{t})]$. Expanding $\Phi(t, y)$ around the **trace-centered point** $t_a = \mu_a = \mathrm{tr}(A_a)$ (remaining inside $[0, \infty)^r$ along the entire convex segment $(1-s)\mu_a + s p_a(z) \ge 0$) replaces uncentered moments $\mathbb{E}[p_a^{m/2}]$ with centered moments $\mathbb{E}[(p_a - \mu_a)^m]$ divided by $(2m)!$, canceling $\Lambda_a$ against $\sqrt{\Lambda_a}^{-2}$ in every bucket and collapsing the Taylor degree all the way to $\widetilde{O}(\varepsilon^{-2})$!
3. **One-sided sandwiching eliminates bounded-independence anticoncentration.** Because the B-spline kernel has tail $\le \varepsilon/(16D)$ outside $[-t_0/c_i, t_0/c_i]$, convolving with enlarged/shrunken regions $R^+, R^-$ gives pointwise inequalities $\tilde{I}_{R^-} - \varepsilon_0 \le I_R \le \tilde{I}_{R^+} + \varepsilon_0$, and adding the pointwise Stirling–Young polynomial remainder $\pm R_{\mathrm{poly}}(z)$ (Lemma 5) yields explicit pointwise sandwiching polynomials $P_{\mathrm{low}} \le I_R \le P_{\mathrm{up}}$ without ever invoking anticoncentration under $k$-wise independence.
4. **Weighted-supremum localized Lindeberg bootstrap ($\tau^{1/9} \to \widetilde{O}(\tau^{1/4})$).** Standard MOO invariance loses $\tau^{1/9}$ via $L_\infty$ 4th-derivative bounds plus Carbery–Wright $\sqrt{\rho}$. By combining our spectral anticoncentration with an explicit $C^4$ compactly supported kernel $\kappa(v) = \frac{693}{512}(1-v^2)^5 \mathbf{1}_{|v|<1}$, localization of $\operatorname{supp}(\partial^4\Psi)$ via Hölder + $4q$-th moment tail suppression, and a **signed parabolic enlargement family** $\mathcal{W}_{a,b,\delta}$ under a **weighted supremum** $D_* = \sup \frac{\mathrm{err}(a,b,\delta)}{1 + |\delta|/\rho_0}$ (which controls the flat vertex region at $\delta < 0$ with universal enlargement ratio $\le 9$), we contract $D_*$ at $\tau = \widetilde{\Theta}(\varepsilon^4)$, dropping the general Boolean bound from $\widetilde{O}(\varepsilon^{-9})$ to $\widetilde{O}(\varepsilon^{-4})$.

### 1.4 Scope Honesty

- **Fully self-contained results:** Theorems 1, 2, and 3 are proved completely from first principles in §§2–5 without citing Carbery–Wright, Mossel–O'Donnell–Oleszkiewicz, Berry–Esseen, Bonami–Beckner hypercontractivity, Latała, or Hanson–Wright as external black boxes.
- **Cited reduction for Theorem 4:** Theorem 4 plugs Theorem 3 directly into Diakonikolas–Kane–Nelson's regularity decision-tree reduction (`arXiv:0911.3389v2` Theorem 7.1 / `reg-reduction`, L1393–1399).
- **What remains open:** (i) Shaving the $\ln^8(4/\varepsilon)$ polylogarithmic factor in Theorem 1 to $O(\varepsilon^{-2})$ (matching $d=1$ without logs); (ii) closing the remaining Boolean gap between $\Omega(\varepsilon^{-2})$ and $\widetilde{O}(\varepsilon^{-4})$ (requiring either a better than $\tau^{1/4}$ invariance principle or a non-regularity-tree reduction for general Boolean degree-$2$ PTFs); (iii) degrees $d \ge 3$ in O'Donnell Problem 21.

---

## 2. Self-Contained Analytic Preliminaries

### Lemma 1 (Exact Characteristic-Function & Two-Block Spectral Anticoncentration)

Let $W(Z) = Z^T A Z + b^T Z + c$ be a degree-$2$ polynomial of $Z \sim \mathcal{N}(0, I_n)$ with $A = A^T \in \mathbb{R}^{n \times n}$, $b \in \mathbb{R}^n$, $c \in \mathbb{R}$, and variance $\sigma^2 := \mathrm{Var}(W(Z)) = 2\|A\|_F^2 + \|b\|_2^2 \ge 0$.

1. *(Universal characteristic-function bound)* For every $s \in \mathbb{R}$,
   $$\left|\mathbb{E}\big[e^{is W(Z)}\big]\right| \le \left(1 + 2 s^2 \sigma^2\right)^{-1/4}.$$
2. *(Fejér–Esseen smoothing)* For any real-valued random variable $U$, any $t \in \mathbb{R}$, and any $\eta > 0$,
   $$\Pr\big[|U - t| \le \eta\big] \le 2\eta \int_{-1/\eta}^{1/\eta} \left|\mathbb{E}\big[e^{is U}\big]\right|\, ds.$$
3. *(Two-block spectral anticoncentration)* Suppose $W = W_1 + W_2$ where $W_1, W_2$ are independent degree-$2$ Gaussian polynomials with variances $\sigma_1^2, \sigma_2^2 \ge 0$ and $\max(\sigma_1, \sigma_2) > 0$. Then for every $t \in \mathbb{R}$ and every $\eta > 0$,
   $$\Pr\big[|W - t| \le \eta\big] \le 7 \sqrt{\frac{\eta}{\max(\sigma_1, \sigma_2)}},$$
   and if $\min(\sigma_1, \sigma_2) > 0$, we additionally have
   $$\Pr\big[|W - t| \le \eta\big] \le \frac{12\eta}{\sqrt{\sigma_1 \sigma_2}} \ln\!\left(2 + \frac{\min(\sigma_1, \sigma_2)}{\eta}\right).$$
4. *(Normalized polynomial with spectral split)* Let $p(Z) = Z^T A Z + b^T Z + c$ have $\mathrm{Var}(p(Z)) = 1$, diagonalization $A = \sum_{j=1}^n \lambda_j v_j v_j^T$ with orthonormal $v_j$, $\beta_j = \langle b, v_j \rangle$, and $w_j = 2\lambda_j^2 + \beta_j^2$ ordered $w_1 \ge w_2 \ge \cdots \ge w_n$ ($\sum w_j = 1$). Let $S_2 := \sqrt{1 - w_1} \in [0, 1]$. Then for all $t \in \mathbb{R}$ and $\eta > 0$,
   $$\Pr\big[|p(Z) - t| \le \eta\big] \le \min\!\left(7\sqrt{\eta},\; \frac{24\eta}{\sqrt{S_2}} \ln\!\left(2 + \frac{S_2}{\eta}\right)\right)$$
   (interpreting the second entry as $+\infty$ when $S_2 = 0$).
5. *(Small-eigenvalue regime)* Let $p(Z) = Z^T A Z + b^T Z + c$ have $\mathrm{Var}(p(Z)) = 1$, $\varepsilon \in (0, 1/4]$, $\mathcal{L} = \ln(4/\varepsilon)$, and $\Lambda_* := \frac{1}{8\sqrt{\mathcal{L}}}$. If $\|A\|_{\mathrm{op}} < \Lambda_*$, then for all $t \in \mathbb{R}$ and all $\eta > 0$,
   $$\Pr\big[|p(Z) - t| \le \eta\big] \le 24\eta + \frac{\varepsilon^2}{4}.$$

**Proof.**
**(1)** By orthogonal invariance of $\mathcal{N}(0, I_n)$, $W(Z) \stackrel{d}{=} \sum_{j=1}^n (\lambda_j Z_j^2 + \beta_j Z_j) + c$ where $Z_j \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0, 1)$ and $\sum_{j=1}^n (2\lambda_j^2 + \beta_j^2) = \sigma^2$. For each $j$ and $s \in \mathbb{R}$, completing the square in the convergent Gaussian integral ($\operatorname{Re}(1 - 2is\lambda_j) = 1 > 0$) gives
$$\mathbb{E}\!\left[e^{is(\lambda_j Z_j^2 + \beta_j Z_j)}\right] = (1 - 2is\lambda_j)^{-1/2} \exp\!\left(-\frac{s^2 \beta_j^2}{2(1 - 2is\lambda_j)}\right).$$
Taking moduli yields
$$\left|\mathbb{E}\big[e^{is W(Z)}\big]\right| = \prod_{j=1}^n (1 + 4s^2\lambda_j^2)^{-1/4} \exp\!\left(-\frac{s^2 \beta_j^2}{2(1 + 4s^2\lambda_j^2)}\right).$$
Let $a_j := 4s^2\lambda_j^2 \ge 0$ and $b_j := 2s^2\beta_j^2 \ge 0$. Since $x \ge \ln(1+x)$ for all $x \ge 0$, setting $x = b_j/(1+a_j)$ gives
$$\frac{1}{4}\ln(1 + a_j) + \frac{b_j}{4(1+a_j)} \ge \frac{1}{4}\ln(1+a_j) + \frac{1}{4}\ln\!\left(1 + \frac{b_j}{1+a_j}\right) = \frac{1}{4}\ln(1 + a_j + b_j).$$
Summing over $j=1,\dots,n$ and using $\prod_{j=1}^n (1 + c_j) \ge 1 + \sum_{j=1}^n c_j$ for $c_j = a_j + b_j = 2s^2(2\lambda_j^2 + \beta_j^2) \ge 0$, we obtain
$$-\ln\left|\mathbb{E}\big[e^{is W(Z)}\big]\right| \ge \frac{1}{4}\sum_{j=1}^n \ln(1 + c_j) \ge \frac{1}{4}\ln\!\left(1 + \sum_{j=1}^n c_j\right) = \frac{1}{4}\ln(1 + 2s^2\sigma^2).$$
Exponentiating gives (1).

**(2)** Define the Fejér kernel $K_{\mathrm{Fej}}(u) := \left(\frac{\sin(u/2)}{u/2}\right)^2$ (with $K_{\mathrm{Fej}}(0) = 1$). For $|u| \le 1$, $\frac{\sin(u/2)}{u/2} \ge 1 - \frac{(u/2)^2}{6} \ge \frac{23}{24}$, so $K_{\mathrm{Fej}}(u) \ge \left(\frac{23}{24}\right)^2 = \frac{529}{576} > \frac{1}{2}$. Hence $\mathbf{1}_{|w| \le \eta} \le 2 K_{\mathrm{Fej}}(w/\eta)$ for all $w \in \mathbb{R}$. By direct integration,
$$K_{\mathrm{Fej}}(u) = \int_{-1}^{1} (1 - |v|) e^{ivu}\, dv \implies K_{\mathrm{Fej}}(w/\eta) = \eta \int_{-1/\eta}^{1/\eta} (1 - \eta|s|) e^{isw}\, ds.$$
Substituting $w = U - t$, taking expectations by Fubini's theorem, and using $|(1-\eta|s|) e^{-ist}| \le 1$ yields (2).

**(3)** Assume without loss of generality $\sigma_1 \ge \sigma_2 \ge 0$ with $\sigma_1 > 0$. By independence and (1), $|\mathbb{E}[e^{isW}]| \le (1 + 2\sigma_1^2 s^2)^{-1/4} (1 + 2\sigma_2^2 s^2)^{-1/4}$. Applying (2) and dropping the second factor gives
$$\Pr[|W - t| \le \eta] \le 4\eta \int_0^{1/\eta} (2\sigma_1^2 s^2)^{-1/4}\, ds = 4 \cdot 2^{-1/4} \frac{\eta}{\sqrt{\sigma_1}} \cdot 2\eta^{-1/2} = 8 \cdot 2^{-1/4}\sqrt{\frac{\eta}{\sigma_1}} < 7\sqrt{\frac{\eta}{\sigma_1}}$$
since $8 \cdot 2^{-1/4} = 6.727\dots < 7$. Now assume $\sigma_2 > 0$. If $\eta \ge \sigma_2$, then
$$7\sqrt{\frac{\eta}{\sigma_1}} \le 7\frac{\eta}{\sqrt{\sigma_1 \sigma_2}} \le \frac{7}{\ln 2}\frac{\eta}{\sqrt{\sigma_1\sigma_2}}\ln\!\left(2 + \frac{\sigma_2}{\eta}\right) < \frac{12\eta}{\sqrt{\sigma_1\sigma_2}}\ln\!\left(2 + \frac{\sigma_2}{\eta}\right)$$
since $7/\ln 2 = 10.098\dots < 12$. If $0 < \eta < \sigma_2$, split the integral at $s_1 = 1/\sigma_2 \in (0, 1/\eta)$:
$$\int_0^{1/\sigma_2} (2\sigma_1^2 s^2)^{-1/4}\, ds = \frac{2^{3/4}}{\sqrt{\sigma_1\sigma_2}}, \qquad \int_{1/\sigma_2}^{1/\eta} (2\sigma_1^2 s^2)^{-1/4}(2\sigma_2^2 s^2)^{-1/4}\, ds = \frac{2^{-1/2}}{\sqrt{\sigma_1\sigma_2}}\ln\!\left(\frac{\sigma_2}{\eta}\right).$$
Multiplying by $4\eta$ gives $\frac{\eta}{\sqrt{\sigma_1\sigma_2}}(4\cdot 2^{3/4} + 2\sqrt{2}\ln(\sigma_2/\eta))$. For all $x = \sigma_2/\eta > 1$, $\frac{4\cdot 2^{3/4} + 2\sqrt{2}\ln x}{\ln(2+x)} \le \frac{4\cdot 2^{3/4}}{\ln 3} + 2\sqrt{2} < 6.13 + 2.83 < 12$, proving (3).

**(4)** The bound $7\sqrt{\eta}$ follows from (3) with $\sigma_1 = 1, \sigma_2 = 0$. For $S_2 > 0$, we partition $[n] = I \sqcup J$ with $\sigma_1^2 := \sum_{j \in I} w_j \ge 1/4$ and $\sigma_2^2 := \sum_{j \in J} w_j \ge S_2^2 / 4$: if $w_1 \ge 1/2$, take $I = \{1\}$, $J = \{2,\dots,n\}$ (giving $\sigma_1 = \sqrt{w_1} \ge 1/\sqrt{2}$ and $\sigma_2 = S_2 \le 1/\sqrt{2}$, so $\min(\sigma_1, \sigma_2) = S_2$); if $w_1 < 1/2$, take $I = \{1,\dots,m\}$ for the least $m$ with $\sum_{j=1}^m w_j \ge 1/4$, so $\sigma_1^2 < 1/4 + w_m < 3/4$ and $\sigma_2^2 = 1 - \sigma_1^2 > 1/4 \ge S_2^2 / 4$, while $\sigma_1^2 + \sigma_2^2 = 1$ implies $\min(\sigma_1, \sigma_2) \le 1/\sqrt{2} < \sqrt{1 - w_1} = S_2$. Thus in both cases $\sigma_1 \ge 1/2$, $\sigma_2 \ge S_2/2$, and $\min(\sigma_1, \sigma_2) \le S_2$, so applying (3) yields $\frac{12\eta}{\sqrt{\sigma_1\sigma_2}}\ln(2 + \min(\sigma_1,\sigma_2)/\eta) \le \frac{24\eta}{\sqrt{S_2}} \ln(2 + S_2/\eta)$.

**(5)** Suppose $|\lambda_j| < \Lambda_* = \frac{1}{8\sqrt{\mathcal{L}}}$ for all $j$.
- *Subcase A1 ($\|b\|_2^2 \ge 1/2$):* For $|s| \le \frac{1}{2\Lambda_*}$, $4s^2\lambda_j^2 \le 1$ for all $j$, so $-\ln|\mathbb{E}[e^{is p(Z)}]| \ge \sum_j \frac{s^2 \beta_j^2}{4} \ge \frac{s^2}{8}$, hence $|\mathbb{E}[e^{is p(Z)}]| \le e^{-s^2/8}$. For $|s| > \frac{1}{2\Lambda_*}$, $1 + 4s^2\lambda_j^2 \le 4s^2\Lambda_*^2 + 4s^2\Lambda_*^2 = 8s^2\Lambda_*^2$, so
  $$-\ln\left|\mathbb{E}[e^{is p(Z)}]\right| \ge \sum_{j=1}^n \frac{s^2 \beta_j^2}{16 s^2 \Lambda_*^2} = \frac{\|b\|_2^2}{16\Lambda_*^2} \ge \frac{1}{32\Lambda_*^2} = 2\mathcal{L} \implies \left|\mathbb{E}[e^{is p(Z)}]\right| \le e^{-2\mathcal{L}} = \frac{\varepsilon^2}{16}.$$
  By (2), $\Pr[|p(Z)-t|\le \eta] \le 2\eta\left(\int_{-\infty}^{\infty} e^{-s^2/8}\,ds + \frac{2}{\eta}\cdot\frac{\varepsilon^2}{16}\right) = 4\sqrt{2\pi}\eta + \frac{\varepsilon^2}{4} \le 11\eta + \frac{\varepsilon^2}{4}$.
- *Subcase A2 ($\|b\|_2^2 < 1/2$):* Then $\sum_{j=1}^n 2\lambda_j^2 = 1 - \|b\|_2^2 > 1/2$, while every $2\lambda_j^2 < 2\Lambda_*^2 = \frac{1}{32\mathcal{L}} < \frac{1}{80}$ (since $\mathcal{L} \ge \ln 16 > 2.77$). Greedily partition $[n] = I_1 \sqcup I_2 \sqcup I_3$: take $I_1 = \{1,\dots,k_1\}$ minimal with $\sum_{j\in I_1} 2\lambda_j^2 \ge 1/8$ (so $< 1/8 + 1/80 = 11/80$), $I_2 = \{k_1+1,\dots,k_2\}$ minimal with $\sum_{j\in I_2} 2\lambda_j^2 \ge 1/8$ (so $< 11/80$), and $I_3 = \{k_2+1,\dots,n\}$ (which has $\sum_{j\in I_3} 2\lambda_j^2 > 1/2 - 22/80 = 18/80 > 1/8$). Applying (1) to each block yields $|\mathbb{E}[e^{is p(Z)}]| \le (1 + s^2/4)^{-3/4}$, so by (2),
  $$\Pr[|p(Z)-t|\le \eta] \le 4\eta \int_0^\infty (1 + s^2/4)^{-3/4}\, ds = 8\eta \int_0^\infty (1 + v^2)^{-3/4}\, dv \le 8\eta\left(\int_0^1 1\,dv + \int_1^\infty v^{-3/2}\,dv\right) = 24\eta.$$
Combining both subcases proves (5). $\square$

---

### Lemma 2 (B-Spline 1D FT-Mollifier and Anisotropic Product Kernel)

For any integer $q \ge 2$, let $\tilde{g}_q := (q \cdot \mathbf{1}_{[-1/(2q),\, 1/(2q)]})^{*q}$ be the $q$-fold convolution of the uniform probability density on $[-1/(2q), 1/(2q)]$, set $b_q := \tilde{g}_q / \|\tilde{g}_q\|_2$, and define the Fourier transform $\widehat{f}(w) := \frac{1}{\sqrt{2\pi}} \int_{\mathbb{R}} f(u) e^{-iuw}\, du$ and the nonnegative kernel $B_q^{(1)}(w) := \widehat{b}_q(w)^2$. Then:

1. $B_q^{(1)}$ is even, nonnegative, in $C^\infty(\mathbb{R})$, and $\int_{\mathbb{R}} B_q^{(1)}(w)\, dw = 1$.
2. For every integer $k \ge 0$, $\left\|(B_q^{(1)})^{(k)}\right\|_1 \le 1$.
3. For every $T \ge 4q$, $\int_{|w| > T} B_q^{(1)}(w)\, dw \le 2\left(\frac{2q}{T}\right)^{2q-1}$; in particular, at $T = 4q$,
   $$\int_{|w| > 4q} B_q^{(1)}(w)\, dw \le 4 \cdot 4^{-q}.$$
4. For any $D \ge 1$, positive scales $c_1, \dots, c_D > 0$, and any bounded measurable $F : \mathbb{R}^D \to \mathbb{R}$, the anisotropic product kernel $K(z) := \prod_{i=1}^D c_i B_q^{(1)}(c_i z_i)$ satisfies $\int_{\mathbb{R}^D} K = 1$, $\tilde{F} := K * F \in C^\infty(\mathbb{R}^D)$, and for all multi-indices $\gamma \in \mathbb{N}^D$,
   $$\|\partial^\gamma \tilde{F}\|_\infty \le \|F\|_\infty \prod_{i=1}^D c_i^{\gamma_i}.$$

**Proof.**
**(1)** Since $\tilde{g}_q$ is real, even, continuous, and supported in $[-1/2, 1/2]$, $\widehat{b}_q$ is real, even, and entire; by Plancherel's theorem, $\int_{\mathbb{R}} B_q^{(1)} = \|\widehat{b}_q\|_2^2 = \|b_q\|_2^2 = 1$.

**(2)** Since $b_q$ is bounded and supported on $[-1/2, 1/2]$, differentiating under the integral sign yields $\widehat{b}_q^{(j)}(w) = \widehat{(-iu)^j b_q}(w)$ for all $j \ge 0$, so by Plancherel $\|\widehat{b}_q^{(j)}\|_2 = \|u^j b_q\|_2 \le 2^{-j} \|b_q\|_2 = 2^{-j}$. By Leibniz's rule and Cauchy–Schwarz,
$$\left\|(B_q^{(1)})^{(k)}\right\|_1 \le \sum_{j=0}^k \binom{k}{j} \|\widehat{b}_q^{(j)}\|_2 \|\widehat{b}_q^{(k-j)}\|_2 \le \sum_{j=0}^k \binom{k}{j} 2^{-j} 2^{-(k-j)} = 2^{-k}\cdot 2^k = 1.$$

**(3)** Explicitly, $\widehat{\tilde{g}}_q(w) = \frac{1}{\sqrt{2\pi}} \left(\frac{\sin(w/(2q))}{w/(2q)}\right)^q$. By Plancherel and $v = w/(2q)$,
$$\|\tilde{g}_q\|_2^2 = \frac{1}{2\pi} \int_{-\infty}^\infty \left(\frac{\sin(w/(2q))}{w/(2q)}\right)^{2q} dw = \frac{q}{\pi} \int_{-\infty}^\infty \left(\frac{\sin v}{v}\right)^{2q} dv.$$
For all $x \in [0, 1]$, convexity of $e^{-x/4}$ gives $e^{-x/4} \le 1 - x/6$ (equality at $x=0$, and $e^{-1/4} < 1 - 1/4 + 1/32 = 25/32 < 5/6$ at $x=1$). Hence for $|v| \le q^{-1/2} \le 1$, $\frac{\sin v}{v} \ge 1 - \frac{v^2}{6} \ge e^{-v^2/4}$, so $(\frac{\sin v}{v})^{2q} \ge e^{-qv^2/2} \ge e^{-1/2} > \frac{1}{2}$. Integrating over $|v| \le q^{-1/2}$ gives $\int_{-\infty}^\infty (\frac{\sin v}{v})^{2q} dv \ge \frac{1}{\sqrt{q}}$, whence $\|\tilde{g}_q\|_2^2 \ge \frac{\sqrt{q}}{\pi}$. Therefore, for all $w \neq 0$,
$$B_q^{(1)}(w) = \frac{1}{2\pi \|\tilde{g}_q\|_2^2} \left(\frac{\sin(w/(2q))}{w/(2q)}\right)^{2q} \le \frac{1}{2\sqrt{q}} \left(\frac{2q}{|w|}\right)^{2q}.$$
Integrating over $|w| > T$ for $T \ge 4q$ ($q \ge 2$) yields
$$\int_{|w| > T} B_q^{(1)}(w)\, dw \le \frac{1}{\sqrt{q}} \cdot \frac{(2q)^{2q}}{(2q-1) T^{2q-1}} = \frac{2\sqrt{q}}{2q-1}\left(\frac{2q}{T}\right)^{2q-1} \le 2\left(\frac{2q}{T}\right)^{2q-1}$$
since $2\sqrt{q} \le 2q - 1$ for all $q \ge 2$. Setting $T = 4q$ gives $2 \cdot 2^{-(2q-1)} = 4\cdot 4^{-q}$.

**(4)** Follows immediately from (1)–(2) by product integration ($\|\partial^\gamma K\|_1 = \prod_{i=1}^D c_i^{\gamma_i} \|(B_q^{(1)})^{(\gamma_i)}\|_1 \le \prod_{i=1}^D c_i^{\gamma_i}$) and dominated convergence. $\square$

---

### Lemma 3 (Exact Beta-Kernel Higher-Derivative Identity for Even Functions under $t = x^2$)

1. Let $g \in C^{2m}(\mathbb{R})$ be even ($g(-x) = g(x)$) and define $\phi(t) := g(\sqrt{t})$ for $t \ge 0$. Then $\phi \in C^m([0, \infty))$, and for every $m \ge 1$ and every $t \ge 0$,
   $$\phi^{(m)}(t) = \frac{m!}{(2m)!} \int_0^1 \mu_m(u)\, g^{(2m)}(u\sqrt{t})\, du, \qquad \mu_m(u) := \frac{2}{B(\tfrac{1}{2}, m)} (1 - u^2)^{m-1},$$
   where $\mu_m(u)\, du$ is a probability density on $[0, 1]$ (with $B(\frac{1}{2}, m) = \int_0^1 v^{-1/2}(1-v)^{m-1}\, dv$). In particular, $\|\phi^{(m)}\|_{L^\infty([0,\infty))} \le \frac{m!}{(2m)!} \|g^{(2m)}\|_{L^\infty(\mathbb{R})}$.
2. Let $F \in C^\infty(\mathbb{R}^r \times \mathbb{R}^s)$ have bounded derivatives of all orders and be even in each of its first $r$ coordinates $x_1, \dots, x_r$. Define $\Phi(t_1,\dots,t_r, y_1,\dots,y_s) := F(\sqrt{t_1},\dots,\sqrt{t_r}, y_1,\dots,y_s)$ on $[0,\infty)^r \times \mathbb{R}^s$. Then $\Phi \in C^\infty([0,\infty)^r \times \mathbb{R}^s)$ and for all multi-indices $\alpha \in \mathbb{N}^r$, $\beta \in \mathbb{N}^s$,
   $$\left\|\partial_t^\alpha \partial_y^\beta \Phi\right\|_{L^\infty([0,\infty)^r \times \mathbb{R}^s)} \le \left(\prod_{a=1}^r \frac{\alpha_a!}{(2\alpha_a)!}\right) \left\|\partial_x^{2\alpha} \partial_y^\beta F\right\|_{L^\infty(\mathbb{R}^{r+s})}.$$

**Proof.**
**(1)** Substituting $v = u^2$ ($dv/\sqrt{v} = 2\,du$) confirms $\int_0^1 \mu_m(u)\, du = 1$. We induct on $m \ge 1$.
- *Base case $m=1$:* $B(\frac{1}{2}, 1) = 2$, $\mu_1(u) \equiv 1$, and $\frac{1!}{2!} = \frac{1}{2}$. For $t > 0$, $\phi'(t) = \frac{g'(\sqrt{t})}{2\sqrt{t}}$. Since $g$ is even, $g'(0) = 0$, so by the Fundamental Theorem of Calculus $g'(\sqrt{t}) = \int_0^{\sqrt{t}} g''(s)\, ds = \sqrt{t} \int_0^1 g''(u\sqrt{t})\, du$, giving $\phi'(t) = \frac{1}{2}\int_0^1 g''(u\sqrt{t})\, du$. This expression is continuous on $[0, \infty)$ with limit $\frac{1}{2}g''(0)$ as $t \to 0^+$, so by the Mean Value Theorem $\phi'_+(0) = \frac{1}{2}g''(0)$ and $\phi \in C^1([0, \infty))$.
- *Inductive step $m \to m+1$:* Assume $g \in C^{2m+2}(\mathbb{R})$ is even and the identity holds for $m$. Since $g^{(2m)}$ is even, $g^{(2m+1)}(0) = 0$, so for $t > 0$ differentiating under the integral sign (justified since $g^{(2m+1)}$ is continuous on $[0, \sqrt{t}]$) and applying FTC to $g^{(2m+1)}(u\sqrt{t}) = u\sqrt{t}\int_0^1 g^{(2m+2)}(vu\sqrt{t})\, dv$ yields
  $$\phi^{(m+1)}(t) = \frac{m!}{(2m)!}\frac{2}{B(\frac{1}{2}, m)} \int_0^1 (1-u^2)^{m-1} \frac{u}{2\sqrt{t}} g^{(2m+1)}(u\sqrt{t})\, du = \frac{m!}{(2m)! B(\frac{1}{2}, m)} \int_0^1\!\!\int_0^1 (1-u^2)^{m-1} u^2 g^{(2m+2)}(vu\sqrt{t})\, dv\, du.$$
  Substitute $w = uv$ ($dv = dw/u$, $0 \le w \le u \le 1$) and apply Fubini's theorem:
  $$\int_0^1\!\!\int_0^1 (1-u^2)^{m-1} u^2 g^{(2m+2)}(vu\sqrt{t})\, dv\, du = \int_0^1 g^{(2m+2)}(w\sqrt{t}) \left(\int_w^1 (1-u^2)^{m-1} u\, du\right) dw = \frac{1}{2m}\int_0^1 (1-w^2)^m g^{(2m+2)}(w\sqrt{t})\, dw.$$
  Since $B(\frac{1}{2}, m+1) = \frac{m}{m + 1/2} B(\frac{1}{2}, m) = \frac{2m}{2m+1} B(\frac{1}{2}, m)$, the prefactor equals
  $$\frac{m!}{2m(2m)! B(\frac{1}{2}, m)} = \frac{(m+1)!}{(2m+2)(2m+1)(2m)!}\cdot\frac{2(2m+1)}{2m B(\frac{1}{2}, m)} = \frac{(m+1)!}{(2m+2)!}\cdot\frac{2}{B(\frac{1}{2}, m+1)}.$$
  Continuity at $t = 0$ again gives $\phi \in C^{m+1}([0, \infty))$ and extends the identity to $t = 0$.

**(2)** Apply (1) sequentially to $t_1, \dots, t_r$ (each step preserves evenness and boundedness of all partial derivatives, justifying differentiation under the integral sign by dominated convergence), and finally apply $\partial_y^\beta$ under the integral sign. $\square$

---

### Lemma 4 (Quadratic-Form and Linear-Form Moment and Tail Bounds)

1. *(Hybrid Khintchine majorization)* Let $Z_1, \dots, Z_n$ be independent random variables, each distributed as either $\mathcal{U}(\{-1, 1\})$ or $\mathcal{N}(0, 1)$, and let $a \in \mathbb{R}^n$. For every even integer $m \ge 2$,
   $$\mathbb{E}\!\left[\left(\sum_{i=1}^n a_i Z_i\right)^m\right] \le \|a\|_2^m (m-1)!! \le \|a\|_2^m m^{m/2}.$$
2. *(Gaussian quadratic forms — Hanson–Wright moment and tail bounds)* Let $B \in \mathbb{R}^{n \times n}$ be symmetric with $\|B\|_F = \sigma$ and $\|B\|_{\mathrm{op}} = \Lambda$, let $Z \sim \mathcal{N}(0, I_n)$, and set $W := Z^T B Z - \mathrm{tr}(B)$. Then:
   - For all $|\theta| \le \frac{1}{4\Lambda}$ (or all $\theta \in \mathbb{R}$ if $\Lambda = 0$), $\mathbb{E}[e^{\theta W}] \le \exp(2\theta^2 \sigma^2)$.
   - For all $t > 0$, $\Pr[W \ge t] \le \exp\!\left(-\min\!\left(\frac{t^2}{8\sigma^2}, \frac{t}{8\Lambda}\right)\right)$, and the same bound holds for $\Pr[W \le -t]$.
   - For every even integer $m \ge 2$,
     $$\mathbb{E}[W^m] \le 2 \cdot \big(7 \max(\sqrt{m}\,\sigma,\; m\Lambda)\big)^m.$$
3. *(Boolean quadratic forms — spectral moment bound, [DKN10] Theorem 5.1)* Let $B \in \mathbb{R}^{n \times n}$ be symmetric and $X \sim \mathcal{U}(\{-1, 1\}^n)$. For every integer $m \ge 2$,
   $$\mathbb{E}\big[|X^T B X - \mathrm{tr}(B)|^m\big] \le \big(256 \max(\sqrt{m}\|B\|_F,\; m\|B\|_{\mathrm{op}})\big)^m.$$

**Proof.**
**(1)** Expanding $(\sum_i a_i Z_i)^m = \sum_{i_1,\dots,i_m} a_{i_1}\cdots a_{i_m} Z_{i_1}\cdots Z_{i_m}$, every monomial with an odd exponent of any $Z_i$ has expectation $0$. For every monomial with all even exponents $2r_i \ge 0$, the coefficient $\prod a_i^{2r_i} \ge 0$ is nonnegative and $\mathbb{E}[Z_i^{2r_i}] \le (2r_i - 1)!! = \mathbb{E}[G_i^{2r_i}]$ (equality for Gaussian $Z_i$, and $1 \le (2r_i - 1)!!$ for Rademacher $Z_i$). Hence $\mathbb{E}[(\sum a_i Z_i)^m] \le \mathbb{E}[(\sum a_i G_i)^m] = \|a\|_2^m (m-1)!! \le \|a\|_2^m m^{m/2}$.

**(2)** If $\Lambda = 0$, $W \equiv 0$ and all bounds are trivial. Otherwise, by orthogonal invariance $W \stackrel{d}{=} \sum_{i=1}^n \mu_i(Z_i^2 - 1)$ where $\mu_i$ are the eigenvalues of $B$ ($\sum \mu_i^2 = \sigma^2$, $\max |\mu_i| = \Lambda$). For $|\theta| \le \frac{1}{4\Lambda}$, we have $|2\theta \mu_i| \le \frac{1}{2}$, so
$$\ln \mathbb{E}\big[e^{\theta \mu_i(Z_i^2 - 1)}\big] = -\theta\mu_i - \frac{1}{2}\ln(1 - 2\theta\mu_i) = \sum_{r=2}^\infty \frac{(2\theta\mu_i)^r}{2r} \le \frac{(2\theta\mu_i)^2}{4}\sum_{j=0}^\infty \left(\frac{1}{2}\right)^j = 2\theta^2 \mu_i^2.$$
Summing over $i$ gives $\mathbb{E}[e^{\theta W}] \le \exp(2\theta^2 \sigma^2)$. For the tail bound, Chernoff's inequality at $\theta = \min(\frac{t}{4\sigma^2}, \frac{1}{4\Lambda})$ gives $2\theta^2 \sigma^2 - \theta t \le -\min(\frac{t^2}{8\sigma^2}, \frac{t}{8\Lambda})$ (when $\theta = \frac{1}{4\Lambda} < \frac{t}{4\sigma^2}$, we have $2\theta^2\sigma^2 < \frac{1}{2}\theta t$, so $2\theta^2\sigma^2 - \theta t < -\frac{1}{2}\theta t = -\frac{t}{8\Lambda}$); replacing $B$ by $-B$ gives the lower tail. For the $m$-th moment ($m \ge 2$ even), the elementary inequality $\frac{w^m}{m!} \le \theta^{-m}(e^{\theta w} + e^{-\theta w})$ for $\theta > 0$ gives
$$\mathbb{E}[W^m] \le \frac{2\cdot m!}{\theta^m} \exp(2\theta^2\sigma^2).$$
Setting $\theta := \min\!\left(\frac{\sqrt{m}}{2\sigma}, \frac{1}{4\Lambda}\right)$ yields $2\theta^2\sigma^2 \le \frac{m}{2}$ and $\theta^{-1} \le \max(2\sigma/\sqrt{m}, 4\Lambda)$. Using $m! \le m^m$ and $4\sqrt{e} = 6.594\dots < 7$,
$$\mathbb{E}[W^m] \le 2 e^{m/2} m^m \max\!\left(\frac{2\sigma}{\sqrt{m}},\, 4\Lambda\right)^m \le 2 \cdot \big(7\max(\sqrt{m}\,\sigma,\, m\Lambda)\big)^m.$$

**(3)** For completeness we reproduce the short Whittle-style induction of [DKN10] Theorem 5.1 with explicit constant $256$ for arbitrary symmetric $B$. Replacing $B$ by $B' := B - \frac{\mathrm{tr}(B)}{n} I$ preserves $X^T B' X = X^T B X - \mathrm{tr}(B)$ on $\{-1,1\}^n$ with $\mathrm{tr}(B') = 0$, $\|B'\|_F \le \|B\|_F$, and $\|B'\|_{\mathrm{op}} \le 2\|B\|_{\mathrm{op}}$ (since $|\mathrm{tr}(B)/n| \le \|B\|_{\mathrm{op}}$). We first prove $\mathbb{E}[|X^T B' X|^k] \le (64 \max(\sqrt{k}\|B'\|_F, k\|B'\|_{\mathrm{op}}))^k$ for powers of two $k = 2^s$ by induction on $s \ge 1$. For $k = 2$, $X^T B' X = \sum_{i \neq j} B'_{ij} X_i X_j$ has $\mathbb{E}[(X^T B' X)^2] = 2\sum_{i \neq j} (B'_{ij})^2 \le 2\|B'\|_F^2$. For $k \ge 4$ a power of $2$, let $Y \sim \mathcal{U}(\{-1,1\}^n)$ be independent of $X$; by Jensen's inequality on $|X^T B' X - Y^T B' Y|^k$ (since $\mathbb{E}[Y^T B' Y] = \mathrm{tr}(B') = 0$),
$$\mathbb{E}[|X^T B' X|^k] \le \mathbb{E}[|(X+Y)^T B' (X-Y)|^k].$$
Swapping $X_i \leftrightarrow Y_i$ independently with probability $1/2$ preserves $X+Y$ and $|X_i - Y_i| \le 2$ while multiplying $(X_i - Y_i)$ by a fresh Rademacher $z_i$. By Part (1) conditional on $(X, Y)$ and Minkowski's inequality on $\|B'(X+Y)\|_2^2 \le 2\|B'X\|_2^2 + 2\|B'Y\|_2^2$,
$$\mathbb{E}[|X^T B' X|^k] \le (2\sqrt{k})^k \mathbb{E}\big[(2\|B'X\|_2^2 + 2\|B'Y\|_2^2)^{k/2}\big] \le (4\sqrt{k})^k \mathbb{E}\big[(\|B'X\|_2^2)^{k/2}\big].$$
Now $\|B'X\|_2^2 = \|B'\|_F^2 + X^T M X$, where $M := (B')^2 - \frac{\|B'\|_F^2}{n} I$ has $\mathrm{tr}(M) = 0$, $\|M\|_F \le \|B'\|_F \|B'\|_{\mathrm{op}}$, and $\|M\|_{\mathrm{op}} \le \|B'\|_{\mathrm{op}}^2$. Since $k/2 \ge 2$ is convex, $|a+b|^{k/2} \le 2^{k/2 - 1}(|a|^{k/2} + |b|^{k/2})$ passes linearly under expectation to $\mathbb{E}[|a+b|^{k/2}] \le 2^{k/2 - 1}(a^{k/2} + \mathbb{E}[|b|^{k/2}]) \le 2^{k/2}\max(a^{k/2}, \mathbb{E}[|b|^{k/2}])$ (with $a = \|B'\|_F^2 \ge 0$ deterministic and $b = X^T M X$); applying the inductive hypothesis at $k/2$ with $C = 64$,
$$\mathbb{E}[|X^T B' X|^k] \le (4\sqrt{2})^k C^{k/2} \max\!\left(\sqrt{k}\|B'\|_F,\; k^{3/4}\sqrt{\|B'\|_F \|B'\|_{\mathrm{op}}},\; k\|B'\|_{\mathrm{op}}\right)^k \le (64 \max(\sqrt{k}\|B'\|_F, k\|B'\|_{\mathrm{op}}))^k,$$
since $4\sqrt{2}\cdot \sqrt{64} = 32\sqrt{2} < 64$ and the middle term is the geometric mean of the outer two. For arbitrary $m \ge 2$, take $k = 2^{\lceil \log_2 m \rceil} < 2m$; by the power-mean inequality, $\|B'\|_F \le \|B\|_F$, and $\|B'\|_{\mathrm{op}} \le 2\|B\|_{\mathrm{op}}$,
$$\mathbb{E}\big[|X^T B X - \mathrm{tr}(B)|^m\big]^{1/m} \le \mathbb{E}\big[|X^T B' X|^k\big]^{1/k} \le 64 \max(\sqrt{2m}\|B'\|_F,\, 2m\|B'\|_{\mathrm{op}}) \le 256 \max(\sqrt{m}\|B\|_F,\, m\|B\|_{\mathrm{op}}). \quad \square$$

---

### Lemma 5 (Pointwise Stirling–Young Multivariate Taylor Remainder)

Let $F \in C^\infty(\mathbb{R}^r \times \mathbb{R}^3)$ be even in its first $r$ coordinates $x_1, \dots, x_r$ and satisfy
$$\|\partial_x^{\gamma} \partial_y^{\beta} F\|_\infty \le \left(\prod_{a=1}^r c_a^{\gamma_a}\right) \left(\prod_{b \in \{0, 3, 4\}} (c'_b)^{\beta_b}\right)$$
for all $\gamma \in \mathbb{N}^r$, $\beta \in \mathbb{N}^3$, and positive scales $c_a, c'_b > 0$. Define $\Phi(t, y) := F(\sqrt{t_1},\dots,\sqrt{t_r}, y)$ on $[0, \infty)^r \times \mathbb{R}^3$. Fix any center $\mu \in [0, \infty)^r$, any positive weights $\alpha_1, \dots, \alpha_r > 0$ with $\sum_{a=1}^r \alpha_a = 1$ (if $r \ge 1$), and any **even** integer $m \ge 2$. Let $P_{m-1}(t, y)$ be the degree-$(m-1)$ Taylor polynomial of $\Phi$ around $(\mu, 0)$:
$$P_{m-1}(t, y) := \sum_{|\alpha| + |\beta| \le m-1} \frac{\partial_t^\alpha \partial_y^\beta \Phi(\mu, 0)}{\alpha!\, \beta!} (t - \mu)^\alpha y^\beta.$$
Then for **every** $(t, y) \in [0, \infty)^r \times \mathbb{R}^3$, writing $\Delta t_a := t_a - \mu_a$:
$$\left|\Phi(t, y) - P_{m-1}(t, y)\right| \le R_{\mathrm{poly}}(t, y),$$
where $R_{\mathrm{poly}}(t, y)$ is the nonnegative polynomial of degree $m$ in $(t - \mu, y)$ given by
$$R_{\mathrm{poly}}(t, y) := (m + 1) \left[ \sum_{a=1}^r \alpha_a \left(\frac{16 (c_a / \alpha_a)^2}{m^2}\right)^m (\Delta t_a)^m + \frac{1}{3} \sum_{b \in \{0, 3, 4\}} \left(\frac{18 c'_b}{m}\right)^m y_b^m \right]$$
(with the first sum omitted when $r = 0$).

**Proof.**
Fix $(t, y) \in [0, \infty)^r \times \mathbb{R}^3$. For all $s \in [0, 1]$, $\mu_a + s \Delta t_a = (1 - s)\mu_a + s t_a \ge 0$, so $h(s) := \Phi(\mu + s\Delta t, s y)$ is $C^\infty$ on $[0, 1]$ by Lemma 3(2). By 1D Taylor's theorem at $s = 0$, there exists $\xi \in (0, 1)$ with
$$\Phi(t, y) - P_{m-1}(t, y) = h(1) - \sum_{\ell=0}^{m-1} \frac{h^{(\ell)}(0)}{\ell!} = \frac{h^{(m)}(\xi)}{m!}.$$
By the chain rule and Lemma 3(2),
$$\left|\frac{h^{(m)}(\xi)}{m!}\right| \le \sum_{|\alpha|+|\beta|=m} \frac{1}{\alpha!\, \beta!} \left(\prod_{a=1}^r \frac{\alpha_a!}{(2\alpha_a)!} c_a^{2\alpha_a} |\Delta t_a|^{\alpha_a}\right) \left(\prod_{b \in \{0, 3, 4\}} (c'_b |y_b|)^{\beta_b}\right).$$
The $\alpha_a!$ factors cancel identically. Setting $w_a := c_a \sqrt{|\Delta t_a|} \ge 0$, $A := (\sum_{a=1}^r w_a)^2$, and $B := c'_0|y_0| + c'_3|y_3| + c'_4|y_4|$, we group by $m_1 := |\alpha|$ and $m_2 := |\beta| = m - m_1$. Since every term $\prod_{a=1}^r \frac{w_a^{2\alpha_a}}{(2\alpha_a)!}$ with $|\alpha| = m_1$ is one nonnegative term in the multinomial expansion of $\frac{1}{(2m_1)!}(\sum_a w_a)^{2m_1}$,
$$\left|\frac{h^{(m)}(\xi)}{m!}\right| \le \sum_{m_1=0}^m \frac{A^{m_1} B^{m - m_1}}{(2m_1)!\, (m - m_1)!}.$$
We apply the elementary Stirling lower bound $k! \ge (k/e)^k$ (valid for all $k \ge 0$, with $0^0 = 1$, since $e^k \ge k^k/k!$). Letting $\theta := m_1 / m \in [0, 1]$,
$$(2m_1)!\, m_2! \ge \left(\frac{m^2}{e^2}\right)^{m_1} \left(\frac{m}{e}\right)^{m_2} \Big((2\theta)^{2\theta} (1-\theta)^{1-\theta}\Big)^m.$$
Since $u \ln u \ge -1/e$ for all $u \ge 0$, both $(2\theta)^{2\theta} \ge e^{-1/e}$ and $(1-\theta)^{1-\theta} \ge e^{-1/e}$, whence $(2\theta)^{2\theta}(1-\theta)^{1-\theta} \ge e^{-2/e}$. Therefore, by Young's inequality $U^{m_1} V^{m_2} \le \frac{m_1}{m} U^m + \frac{m_2}{m} V^m \le U^m + V^m$ (for $U, V \ge 0$),
$$\frac{A^{m_1} B^{m_2}}{(2m_1)!\, m_2!} \le \left(\frac{e^{2 + 2/e} A}{m^2}\right)^{m_1} \left(\frac{e^{1 + 2/e} B}{m}\right)^{m_2} \le \left(\frac{e^{2 + 2/e} A}{m^2}\right)^m + \left(\frac{e^{1 + 2/e} B}{m}\right)^m.$$
Note $e^{2 + 2/e} = 15.421\dots < 16$ and $3 e^{1 + 2/e} = 17.0197\dots < 18$. Summing over the $m+1$ values $m_1 = 0, \dots, m$ gives
$$\left|\frac{h^{(m)}(\xi)}{m!}\right| \le (m + 1)\left[\left(\frac{16 A}{m^2}\right)^m + \left(\frac{6 B}{m}\right)^m\right].$$
Finally, by Jensen's inequality on the convex functions $u \mapsto u^{2m}$ and $u \mapsto u^m$ (and using that $m$ is even so $|\Delta t_a|^m = (\Delta t_a)^m$ and $|y_b|^m = y_b^m$),
$$A^m = \left(\sum_{a=1}^r \alpha_a \cdot \frac{c_a}{\alpha_a} \sqrt{|\Delta t_a|}\right)^{2m} \le \sum_{a=1}^r \alpha_a \left(\frac{c_a}{\alpha_a}\right)^{2m} (\Delta t_a)^m, \qquad B^m \le 3^{m-1} \sum_{b \in \{0,3,4\}} (c'_b)^m y_b^m.$$
Substituting these two bounds gives the stated polynomial $R_{\mathrm{poly}}(t, y)$. $\square$

---

## 3. Proof of Theorem 1 (Gaussian Degree-2 PTFs in $\widetilde{O}(\varepsilon^{-2})$)

Fix $\varepsilon \in (0, 1/4]$ and let $\mathcal{L} := \ln(4/\varepsilon) \ge \ln 16 > 2.77$. Let $p(z) = z^T A z + b^T z + c$ with $A = A^T \in \mathbb{R}^{n \times n}$, $b \in \mathbb{R}^n$, $c \in \mathbb{R}$. If $\mathrm{Var}(p(Z)) = 2\|A\|_F^2 + \|b\|_2^2 = 0$, then $p(z) \equiv c$ is constant and $P_{\mathrm{low}} = P_{\mathrm{up}} \equiv \mathbf{1}_{c \ge 0}$ has degree $0$. Otherwise, rescaling $p$ by $\mathrm{Var}(p(Z))^{-1/2} > 0$ preserves $\mathbf{1}_{p \ge 0}$, so we assume $\mathrm{Var}(p(Z)) = 1$.

### Step 3.1: Spectral and Dyadic Bucket Decomposition

Diagonalize $A = \sum_{i=1}^n \lambda_i v_i v_i^T$ with orthonormal eigenvectors $v_1, \dots, v_n \in \mathbb{R}^n$. Set $\beta_i := \langle b, v_i \rangle$ and $w_i := 2\lambda_i^2 + \beta_i^2 \ge 0$, ordered so $w_1 \ge w_2 \ge \cdots \ge w_n$ ($\sum_{i=1}^n w_i = 1$), and set $S_2 := \sqrt{1 - w_1} = \sqrt{\sum_{i=2}^n w_i} \in [0, 1]$. Write
$$p(z) = q_1(u_1(z)) + r(z) + c,$$
where $u_1(z) := \langle v_1, z \rangle$, $q_1(u) := \lambda_1 u^2 + \beta_1 u$, and $r(z) := \sum_{i=2}^n (\lambda_i \langle v_i, z \rangle^2 + \beta_i \langle v_i, z \rangle)$. Note that $w_1 \ge 1/n > 0$ (so $q_1$ is not identically zero), $|\lambda_i| \le S_2/\sqrt{2}$ for all $i \ge 2$, and for $Z \sim \mathcal{N}(0, I_n)$, $u_1(Z) \sim \mathcal{N}(0, 1)$ is **independent** of $r(Z)$.

Set the anticoncentration budget $\eta > 0$ by
$$\eta := \begin{cases} \dfrac{\varepsilon^2}{12544} & \text{if } S_2 \le \varepsilon^2, \\[2ex] \dfrac{\varepsilon \sqrt{S_2}}{1536\,\mathcal{L}} & \text{if } S_2 > \varepsilon^2. \end{cases}$$
Let us verify that $\Pr[|p(Z)| \le \eta] \le \frac{\varepsilon}{16}$ in both cases by Lemma 1(4):
- If $S_2 \le \varepsilon^2$: $7\sqrt{\eta} = 7 \cdot \frac{\varepsilon}{112} = \frac{\varepsilon}{16}$.
- If $S_2 > \varepsilon^2$: $\frac{S_2}{\eta} = \frac{1536\sqrt{S_2}\,\mathcal{L}}{\varepsilon} \le \frac{1536\,\mathcal{L}}{\varepsilon}$. For all $\varepsilon \in (0, 1/4]$, $\ln(2 + 1536\mathcal{L}/\varepsilon) = \ln(384\mathcal{L}\cdot \frac{4}{\varepsilon} + 2) \le \ln(385\mathcal{L}) + \mathcal{L} \le 4\mathcal{L}$ (explicitly, $h(L) = 3L - \ln(385L)$ is convex/increasing for $L \ge \ln 16$ since $h'(L) = 3 - 1/L > 0$, and $h(\ln 16) = 3(2.772) - \ln(1068) = 8.317 - 6.974 > 1.34 > 0$). Hence by Lemma 1(4),
  $$\Pr[|p(Z)| \le \eta] \le \frac{24\eta}{\sqrt{S_2}} \cdot 4\mathcal{L} = \frac{96\mathcal{L}}{1536\mathcal{L}}\varepsilon = \frac{\varepsilon}{16}.$$

Next, fix the B-spline mollifier parameters
$$q := \left\lceil \log_4\!\left(\frac{6400\,\mathcal{L}}{\varepsilon}\right) \right\rceil, \qquad t_0 := 4q.$$
Check bounds on $q$ and $t_0$: since $\mathcal{L} \ge \ln 16$, $q \ge 7$ and $4\cdot 4^{-q} \le \frac{\varepsilon}{1600\,\mathcal{L}}$. Also, $\log_4(6400\mathcal{L}/\varepsilon) = \frac{\mathcal{L} + \ln(1600\mathcal{L})}{\ln 4} \le \frac{4.1\mathcal{L}}{\ln 4} < 3.0\mathcal{L}$, so $q \le 3\mathcal{L} + 1 \le 3.4\mathcal{L}$ and $t_0 = 4q \le 14\mathcal{L}$.

Set the three non-square-root scales and the eigenvalue cutoff $\delta$:
$$c'_0 := \frac{32 t_0}{\varepsilon}, \qquad c'_3 := \frac{8 t_0}{\eta}, \qquad c'_4 := \frac{8 t_0}{\eta}, \qquad \delta := \frac{1}{252\, c'_3} = \frac{\eta}{2016\, t_0}.$$
Now partition the eigenvalues $\{\lambda_i : 2 \le i \le n\}$:
- Put all $i \ge 2$ with $|\lambda_i| < \delta$ into the small-eigenvalue quadratic form $A_{p_3} := \sum_{i \ge 2 : |\lambda_i| < \delta} \lambda_i v_i v_i^T$, $p_3(z) := z^T A_{p_3} z$, $\Sigma := \mathrm{tr}(A_{p_3})$, and put $p_4(z) := \sum_{i=2}^n \beta_i \langle v_i, z \rangle$. Note $\|A_{p_3}\|_F \le S_2/\sqrt{2}$, $\|A_{p_3}\|_{\mathrm{op}} < \delta$, and $\|p_4\|_2 \le S_2$.
- If $S_2/\sqrt{2} < \delta$, there are no remaining eigenvalues ($L = 0$, $r = 0$).
- If $S_2/\sqrt{2} \ge \delta$, let $L := \lfloor \log_2(\frac{S_2}{\sqrt{2}\delta}) \rfloor + 1 \ge 1$, and for $j = 1, \dots, L$ define $\Lambda_j := 2^{-(j-1)}(S_2/\sqrt{2})$. Note $\Lambda_L/2 < \delta \le \Lambda_L$. Partition $\{i \ge 2 : |\lambda_i| \ge \delta\}$ into positive buckets $j$ ($\lambda_i \in (\Lambda_j/2, \Lambda_j]$ for $j < L$, or $[\delta, \Lambda_L]$ for $j = L$) and negative buckets $j$ ($-\lambda_i$ in the same intervals). Discard all empty buckets, indexing the remaining $r \le 2L$ **nonempty** buckets by $a = 1, \dots, r$, with sign $s_a \in \{+1, -1\}$, PSD matrix $A_a \succeq 0$, quadratic form $p_a(z) := z^T A_a z \ge 0$, upper spectral edge $\Lambda_a \ge \delta$, Frobenius norm $\sigma_a := \|A_a\|_F$, and trace $\mu_a := \mathrm{tr}(A_a) \ge 0$.

Every nonempty bucket $a \in \{1, \dots, r\}$ automatically satisfies:
1. All nonzero eigenvalues of $A_a$ lie in $(\Lambda_a/2, \Lambda_a]$;
2. $\Lambda_a/2 < \sigma_a \le S_2/\sqrt{2}$ (hence $\Lambda_a < 2\sigma_a$);
3. $\mu_a = \sum \lambda \le \frac{2}{\Lambda_a}\sum \lambda^2 = \frac{2\sigma_a^2}{\Lambda_a}$;
4. $\sum_{a=1}^r \sigma_a^2 \le \frac{S_2^2}{2}$ (hence $\sum_{a=1}^r \sigma_a \le \sqrt{r/2}\, S_2$).

Check the dimension $D := r + 3 \le 2L + 3$:
- If $S_2 \le \varepsilon^2$: $\frac{S_2}{\sqrt{2}\delta} = \frac{2016 t_0 S_2}{\sqrt{2}\,\varepsilon^2 / 12544} \le 1.8 \times 10^7 t_0 \le 2.6 \times 10^8 \mathcal{L}$, so $L \le \log_2(2.6\times 10^8 \mathcal{L}) + 1 \le 12\mathcal{L}$ (for $\mathcal{L} \ge \ln 16$).
- If $S_2 > \varepsilon^2$: $\frac{S_2}{\sqrt{2}\delta} = \frac{2016 t_0 \cdot 1536\mathcal{L} \sqrt{S_2}}{\sqrt{2}\,\varepsilon} \le 5.5\times 10^5 \mathcal{L}^2 \cdot \frac{4}{\varepsilon} \cdot 14 = 7.7\times 10^6 \mathcal{L}^2 e^{\mathcal{L}}$, so $L \le \frac{\mathcal{L} + 2\ln\mathcal{L} + \ln(7.7\times 10^6)}{\ln 2} + 1 \le 12\mathcal{L}$ for all $\mathcal{L} \ge \ln 16$.

Thus in all cases $r \le 24\mathcal{L}$ and $D = r + 3 \le 27\mathcal{L} < 100\mathcal{L}$, whence the union bound over $D$ coordinates of the B-spline tail (Lemma 2(3)) satisfies
$$\varepsilon_0 := D \cdot 4 \cdot 4^{-q} \le 100\mathcal{L} \cdot \frac{\varepsilon}{1600\mathcal{L}} = \frac{\varepsilon}{16}.$$

### Step 3.2: Bucket Scales, Anisotropic Mollification, and Pointwise Sandwiching Polynomials

For each $a \in \{1, \dots, r\}$, set
$$M_a := \frac{\sigma_a}{\sqrt{\Lambda_a}} \sqrt{34 \ln\!\left(\frac{16 r}{\varepsilon}\right)}, \qquad c_a := \max\!\left(\frac{16 r t_0 M_a}{\eta},\; \frac{4 t_0 \sqrt{r}}{\sqrt{\eta}}\right).$$
Define the coordinate map $M_p : \mathbb{R}^n \to [0,\infty)^r \times \mathbb{R}^3$ by
$$M_p(z) := \big(\sqrt{p_1(z)}, \dots, \sqrt{p_r(z)},\; u_1(z),\; p_3(z) - \Sigma,\; p_4(z)\big),$$
and $Q(x, y) := \lambda_1 y_0^2 + \beta_1 y_0 + \sum_{a=1}^r s_a x_a^2 + y_3 + y_4 + c + \Sigma$. For every $z \in \mathbb{R}^n$, $Q(M_p(z)) = p(z)$ identically, so $I_R(M_p(z)) = \mathbf{1}_{p(z) \ge 0}$ where $R := \{(x, y) \in \mathbb{R}^D : Q(x, y) \ge 0\}$.

Define the $(t_0)$-enlarged and $(t_0)$-shrunken regions with respect to the scaled $\ell_\infty$ box $\mathcal{B}_1 := \{(\delta x, \delta y) : |c_a \delta x_a| \le t_0\ (\forall a),\, |c'_b \delta y_b| \le t_0\ (\forall b)\}$:
$$R^+ := R + \mathcal{B}_1, \qquad R^- := \{w \in R : w + \mathcal{B}_1 \subseteq R\}, \qquad R^{++} := R^+ + \mathcal{B}_1, \qquad R^{--} := \{w \in R^- : w + \mathcal{B}_1 \subseteq R^-\}.$$
Since $R$ and $\mathcal{B}_1$ are invariant under negating any $x_a$, both $R^+$ and $R^-$ are even in $x_1, \dots, x_r$. Let $K$ be the anisotropic B-spline product kernel of Lemma 2(4) with scales $(c_1, \dots, c_r, c'_0, c'_3, c'_4)$, and set $\tilde{I}_{R^+} := K * I_{R^+}$ and $\tilde{I}_{R^-} := K * I_{R^-}$. Both are $C^\infty(\mathbb{R}^D)$, even in $x_1, \dots, x_r$, take values in $[0, 1]$, and satisfy the derivative bounds of Lemma 5.

Moreover, for a random vector $U \sim K$, the union bound over the $D$ coordinates gives $\Pr[U \notin \mathcal{B}_1] \le D \cdot 4\cdot 4^{-q} = \varepsilon_0 \le \frac{\varepsilon}{16}$. Hence, **pointwise for every $w \in \mathbb{R}^D$**:
- If $w \in R$, then $w - u \in R^+$ for all $u \in \mathcal{B}_1$, so $\tilde{I}_{R^+}(w) \ge 1 - \varepsilon_0$; if $w \notin R$, $\tilde{I}_{R^+}(w) \ge 0 = I_R(w)$. Thus $I_R(w) \le \tilde{I}_{R^+}(w) + \varepsilon_0$.
- If $w \notin R^{++}$, then $w - u \notin R^+$ for all $u \in \mathcal{B}_1$, so $\tilde{I}_{R^+}(w) \le \varepsilon_0$; if $w \in R^{++}$, $\tilde{I}_{R^+}(w) \le 1$. Thus $\tilde{I}_{R^+}(w) \le I_{R^{++}}(w) + \varepsilon_0$.
- If $w \notin R$, then $w - u \notin R^-$ for all $u \in \mathcal{B}_1$ (since $w - u \in R^- \implies w = (w-u) + u \in R$, contradiction), so $\tilde{I}_{R^-}(w) \le \varepsilon_0$; if $w \in R$, $\tilde{I}_{R^-}(w) \le 1 = I_R(w)$. Thus $\tilde{I}_{R^-}(w) - \varepsilon_0 \le I_R(w)$.
- If $w \in R^{--}$, then $w - u \in R^-$ for all $u \in \mathcal{B}_1$, so $\tilde{I}_{R^-}(w) \ge 1 - \varepsilon_0$; if $w \notin R^{--}$, $\tilde{I}_{R^-}(w) \ge 0$. Thus $I_{R^{--}}(w) - \varepsilon_0 \le \tilde{I}_{R^-}(w)$.

Now choose the positive weights (when $r \ge 1$)
$$\alpha_a := \frac{1}{2r} + \frac{\sigma_a}{2\sum_{b=1}^r \sigma_b} \qquad (a = 1, \dots, r),$$
noting $\sum_{a=1}^r \alpha_a = 1$, $\alpha_a \ge \frac{1}{2r}$, and $\alpha_a \ge \frac{\sigma_a}{2\sqrt{r/2}\, S_2} > \frac{\sigma_a}{2\sqrt{r}\, S_2}$. Let $m \ge 2$ be an **even** integer to be fixed in Step 3.4, and apply Lemma 5 to $\Phi^\pm(t, y) := \tilde{I}_{R^\pm}(\sqrt{t_1},\dots,\sqrt{t_r}, y)$ centered at $\mu = (\mu_1,\dots,\mu_r)$ to obtain degree-$(m-1)$ polynomials $P_{m-1}^\pm(t, y)$ and the common nonnegative degree-$m$ polynomial $R_{\mathrm{poly}}(t, y)$. Evaluating at $t(z) = (p_1(z), \dots, p_r(z))$ and $y(z) = (u_1(z), p_3(z)-\Sigma, p_4(z))$ yields polynomials in $z \in \mathbb{R}^n$ of **total degree at most $2m$**:
$$P_{\mathrm{up}}(z) := P_{m-1}^+(t(z), y(z)) + R_{\mathrm{poly}}(t(z), y(z)) + \varepsilon_0, \qquad P_{\mathrm{low}}(z) := P_{m-1}^-(t(z), y(z)) - R_{\mathrm{poly}}(t(z), y(z)) - \varepsilon_0.$$
By Lemma 5 and the pointwise inequalities above, for **every $z \in \mathbb{R}^n$**:
$$P_{\mathrm{low}}(z) \le \tilde{I}_{R^-}(M_p(z)) - \varepsilon_0 \le \mathbf{1}_{p(z) \ge 0} \le \tilde{I}_{R^+}(M_p(z)) + \varepsilon_0 \le P_{\mathrm{up}}(z),$$
and simultaneously
$$P_{\mathrm{up}}(z) - P_{\mathrm{low}}(z) \le \big(\tilde{I}_{R^+}(M_p(z)) - \tilde{I}_{R^-}(M_p(z))\big) + 4 R_{\mathrm{poly}}(t(z), y(z)) + 2\varepsilon_0 \le I_{R^{++} \setminus R^{--}}(M_p(z)) + 4 R_{\mathrm{poly}}(t(z), y(z)) + 4\varepsilon_0.$$

### Step 3.3: Bounding $\Pr_Z[M_p(Z) \in R^{++} \setminus R^{--}]$

Define the tail event $\mathcal{E}_{\mathrm{tail}} := \bigcap_{a=1}^r \{p_a(Z) \le \mu_a + 16\sigma_a \ln(16 r / \varepsilon)\}$ (full probability if $r = 0$). By Lemma 4(2), since $\Lambda_a < 2\sigma_a$, setting $t = 16\sigma_a \ln(16 r / \varepsilon)$ gives $\frac{t^2}{8\sigma_a^2} = 32\ln^2(16 r / \varepsilon) \ge \ln(16 r / \varepsilon)$ and $\frac{t}{8\Lambda_a} > \ln(16 r / \varepsilon)$, so $\Pr[p_a(Z) > \mu_a + t] \le \frac{\varepsilon}{16 r}$. By a union bound, $\Pr[\neg\mathcal{E}_{\mathrm{tail}}] \le \frac{\varepsilon}{16}$.

On $\mathcal{E}_{\mathrm{tail}}$, using $\mu_a \le \frac{2\sigma_a^2}{\Lambda_a}$ and $\sigma_a \le \frac{2\sigma_a^2}{\Lambda_a}$ (as $\Lambda_a < 2\sigma_a$), every $a \in \{1, \dots, r\}$ satisfies
$$p_a(Z) \le \frac{2\sigma_a^2}{\Lambda_a} + \frac{32\sigma_a^2}{\Lambda_a}\ln\!\left(\frac{16 r}{\varepsilon}\right) \le \frac{34\sigma_a^2}{\Lambda_a}\ln\!\left(\frac{16 r}{\varepsilon}\right) = M_a^2 \implies \sqrt{p_a(Z)} \le M_a.$$
Now suppose $M_p(Z) \in R^{++} \setminus R$ and $\mathcal{E}_{\mathrm{tail}}$ holds. Then $p(Z) < 0$, and there exist perturbations $(\delta x, \delta y) \in 2\mathcal{B}_1$ (i.e., $|\delta x_a| \le 2t_0/c_a$ and $|\delta y_b| \le 2t_0/c'_b$) such that $Q(M_p(Z) + (\delta x, \delta y)) \ge 0$. By our definitions of $c_a, c'_3, c'_4$, the total non-$u_1$ perturbation satisfies
$$\left|\sum_{a=1}^r s_a\big((x_a + \delta x_a)^2 - x_a^2\big) + \delta y_3 + \delta y_4\right| \le \sum_{a=1}^r \left(\frac{4 t_0 M_a}{c_a} + \frac{4 t_0^2}{c_a^2}\right) + \frac{2t_0}{c'_3} + \frac{2t_0}{c'_4} \le \sum_{a=1}^r \left(\frac{\eta}{4r} + \frac{\eta}{4r}\right) + \frac{\eta}{4} + \frac{\eta}{4} = \eta.$$
Hence $q_1(u_1(Z)) + r(Z) + c < 0$, while there exists $|\delta y_0| \le \frac{2t_0}{c'_0} = \frac{\varepsilon}{16}$ such that $q_1(u_1(Z) + \delta y_0) + r(Z) + c + \eta \ge 0$. Split into two subcases:
- *Subcase 1:* $q_1(u_1(Z)) + r(Z) + c \ge -\eta$. Then $|p(Z)| \le \eta$, which has probability $\le \frac{\varepsilon}{16}$ by Step 3.1.
- *Subcase 2:* $q_1(u_1(Z)) + r(Z) + c + \eta < 0$ and $q_1(u_1(Z) + \delta y_0) + r(Z) + c + \eta \ge 0$ for some $|\delta y_0| \le \frac{\varepsilon}{16}$. Condition on any fixed value of $r(Z)$ (which is independent of $u_1(Z) \sim \mathcal{N}(0, 1)$). By the Intermediate Value Theorem, $u_1(Z)$ lies within distance $\frac{\varepsilon}{16}$ of a real root of the non-constant quadratic $u \mapsto q_1(u) + r(Z) + c + \eta$, which has at most $2$ real roots. Since the standard normal density is at most $(2\pi)^{-1/2}$, the conditional probability (and hence unconditional probability) is at most $2 \cdot \frac{2(\varepsilon/16)}{\sqrt{2\pi}} = \frac{\varepsilon}{4\sqrt{2\pi}} < \frac{\varepsilon}{10}$.

The symmetric event $M_p(Z) \in R \setminus R^{--}$ on $\mathcal{E}_{\mathrm{tail}}$ implies $p(Z) \ge 0$ and $q_1(u_1(Z) + \delta y_0) + r(Z) + c - \eta < 0$ for some $|\delta y_0| \le \frac{\varepsilon}{16}$, which by the exact same two subcases has probability $\le \Pr[0 \le p(Z) \le \eta] + \frac{\varepsilon}{10}$. Since Subcase 1 for $R^{++} \setminus R$ ($-\eta \le p(Z) < 0$) and for $R \setminus R^{--}$ ($0 \le p(Z) \le \eta$) are disjoint and together equal $\{|p(Z)| \le \eta\}$ (probability $\le \frac{\varepsilon}{16}$), summing gives
$$\Pr_Z\big[M_p(Z) \in R^{++} \setminus R^{--}\big] \le \frac{\varepsilon}{16} + \frac{\varepsilon}{16} + \frac{2\varepsilon}{10} = \frac{13}{40}\varepsilon.$$

### Step 3.4: Bounding $\mathbb{E}_Z[R_{\mathrm{poly}}(t(Z), y(Z))]$ and Final Degree $k(\varepsilon)$

Take expectations in Lemma 5 using Lemma 4(1) and Lemma 4(2):
$$\mathbb{E}[R_{\mathrm{poly}}(t(Z), y(Z))] \le (m+1) \left[ 2 \sum_{a=1}^r \alpha_a \left(\frac{112 (c_a/\alpha_a)^2 \max(\sqrt{m}\sigma_a, m\Lambda_a)}{m^2}\right)^m + \frac{1}{3}\left(\frac{18 c'_0}{\sqrt{m}}\right)^m + \frac{2}{3}\left(\frac{126 c'_3 \max(\sqrt{m} S_2/\sqrt{2}, m\delta)}{m}\right)^m + \frac{1}{3}\left(\frac{18 c'_4 S_2}{\sqrt{m}}\right)^m \right].$$
We fix the even integer
$$m := 2 \left\lceil 2.5 \times 10^{20} \frac{\mathcal{L}^8}{\varepsilon^2} \right\rceil, \qquad k(\varepsilon) := 2m = 4\left\lceil 2.5\times 10^{20}\frac{\mathcal{L}^8}{\varepsilon^2}\right\rceil \le 10^{21}\frac{\mathcal{L}^8}{\varepsilon^2} + 4,$$
and verify that every parenthesized base above is $\le \frac{1}{2}$:
1. **$y_0$ term:** $\frac{18 c'_0}{\sqrt{m}} \le \frac{1}{2} \iff m \ge (36 c'_0)^2 = (1152 t_0 / \varepsilon)^2 \le (16128 \mathcal{L} / \varepsilon)^2 < 3 \times 10^8 \mathcal{L}^2 / \varepsilon^2 \ll m$.
2. **$y_3$ term:** By definition of $\delta = \frac{1}{252 c'_3}$, the $m\delta$ branch gives $126 c'_3 \delta = \frac{1}{2}$. The $\sqrt{m} S_2/\sqrt{2}$ branch requires $m \ge (252 c'_3 S_2 / \sqrt{2})^2 = (126\sqrt{2} \cdot 8 t_0 S_2 / \eta)^2$. Notice that for all $\varepsilon \in (0, 1/4]$ ($\mathcal{L} \ge \ln 16 > 2.77$),
   $$12544^2 = 1.5735\dots \times 10^8 < 2.89\times 10^8 < 1536^2 \cdot 16\,\mathcal{L}^2 \le \frac{1536^2 \mathcal{L}^2}{\varepsilon^2},$$
   so $\frac{S_2^2}{\eta^2} \le \frac{1536^2 \mathcal{L}^2}{\varepsilon^2}$ holds in **both** cases ($S_2 \le \varepsilon^2$ and $S_2 > \varepsilon^2$). Hence $(252 c'_3 S_2/\sqrt{2})^2 \le (179\cdot 8\cdot 14\mathcal{L}\cdot 1536\mathcal{L}/\varepsilon)^2 < 10^{15}\mathcal{L}^4/\varepsilon^2 \ll m$.
3. **$y_4$ term:** Strictly smaller than the $y_3$ term since $c'_4 = c'_3$ and $18 < 126/\sqrt{2}$.
4. **Bucket-$a$ terms ($a = 1, \dots, r$):** We require $m \ge 224 (c_a/\alpha_a)^2 \Lambda_a$ (Term B) and $m \ge (224 (c_a/\alpha_a)^2 \sigma_a)^{2/3}$ (Term A). Let $\mathcal{L}_r := \ln(16 r / \varepsilon)$; since $r \le 24\mathcal{L}$, $\mathcal{L}_r = \ln(4r) + \mathcal{L} \le \ln(96\mathcal{L}) + \mathcal{L} \le 4\mathcal{L}$.
   - *Branch 1 ($c_a = \frac{16 r t_0 M_a}{\eta}$):* Using $\alpha_a \ge \frac{\sigma_a}{2\sqrt{r}\, S_2}$, the factor $\sigma_a$ cancels:
     $$\frac{c_a}{\alpha_a} \le \frac{32 r^{3/2} t_0 \sqrt{34\mathcal{L}_r}\, S_2}{\sqrt{\Lambda_a}\,\eta}.$$
     - *Term B:* Using $r \le 24\mathcal{L}$, $t_0 \le 14\mathcal{L}$, $\mathcal{L}_r \le 4\mathcal{L}$, and $\frac{S_2^2}{\eta^2} \le \frac{1536^2 \mathcal{L}^2}{\varepsilon^2}$,
       $$224 \left(\frac{c_a}{\alpha_a}\right)^2 \Lambda_a \le 224 \cdot 1024 \cdot 34 \cdot r^3 t_0^2 \mathcal{L}_r \cdot \frac{S_2^2}{\eta^2} \le \big(224 \cdot 1024 \cdot 34 \cdot 24^3 \cdot 14^2 \cdot 4 \cdot 1536^2\big)\frac{\mathcal{L}^8}{\varepsilon^2} < 2.0 \times 10^{20}\frac{\mathcal{L}^8}{\varepsilon^2} < m.$$
     - *Term A:* Since $\sigma_a \le S_2/\sqrt{2}$ and $\Lambda_a \ge \delta = \frac{\eta}{2016 t_0}$,
       $$\left(224 \left(\frac{c_a}{\alpha_a}\right)^2 \sigma_a\right)^{2/3} \le \left(224\cdot 1024\cdot 34\cdot \frac{2016}{\sqrt{2}}\right)^{2/3} r^2 t_0^2 \mathcal{L}_r^{2/3} \frac{S_2^2}{\eta^2} < 4 \times 10^{18}\frac{\mathcal{L}^{20/3}}{\varepsilon^2} < 1.1 \times 10^{18}\frac{\mathcal{L}^8}{\varepsilon^2} \ll m$$
       (since $\mathcal{L}^{4/3} \ge (\ln 16)^{4/3} > 3.89$).
   - *Branch 2 ($c_a = \frac{4 t_0 \sqrt{r}}{\sqrt{\eta}} > \frac{16 r t_0 M_a}{\eta}$):* This inequality implies $M_a < \frac{\sqrt{\eta}}{4\sqrt{r}}$, i.e., $\frac{34 \mathcal{L}_r \sigma_a^2}{\Lambda_a} < \frac{\eta}{16 r}$. Since $\Lambda_a < 2\sigma_a$, we have $\frac{\Lambda_a}{2} < \sigma_a < \frac{2\sigma_a^2}{\Lambda_a} < \frac{\eta}{272 r \mathcal{L}_r}$, hence $\Lambda_a < \frac{\eta}{136 r \mathcal{L}_r}$. Using $\alpha_a \ge \frac{1}{2r}$ gives $\frac{c_a}{\alpha_a} \le \frac{8 r^{3/2} t_0}{\sqrt{\eta}}$, so:
     - *Term B:* $224 (c_a/\alpha_a)^2 \Lambda_a \le 224 \cdot 64 \frac{r^3 t_0^2}{\eta} \cdot \frac{\eta}{136 r \mathcal{L}_r} < 106 r^2 t_0^2 < 2\times 10^7 \mathcal{L}^4 \ll m$.
     - *Term A:* $(224 (c_a/\alpha_a)^2 \sigma_a)^{2/3} < (53 r^2 t_0^2)^{2/3} \ll m$.

With every base $\le \frac{1}{2}$ and $\sum_{a=1}^r \alpha_a = 1$,
$$\mathbb{E}_Z[R_{\mathrm{poly}}(t(Z), y(Z))] \le (m+1)\left(2 + \frac{1}{3} + \frac{2}{3} + \frac{1}{3}\right) 2^{-m} = \frac{10}{3}(m+1) 2^{-m} \le \frac{\varepsilon}{64}$$
(since $m \ge 5\times 10^{20}\mathcal{L}^8/\varepsilon^2 \gg \log_2(1/\varepsilon)$). Combining all terms in Step 3.2:
$$\mathbb{E}_Z[P_{\mathrm{up}}(Z) - P_{\mathrm{low}}(Z)] \le \frac{13}{40}\varepsilon + 4\cdot\frac{\varepsilon}{64} + 4\cdot\frac{\varepsilon}{16} = \left(\frac{13}{40} + \frac{1}{16} + \frac{1}{4}\right)\varepsilon = \frac{51}{80}\varepsilon < \varepsilon.$$
Finally, for any $\mathbf{X}$ matching moments of $\mathbf{Z}$ up to degree $k(\varepsilon) = 2m$:
$$\Pr[p(\mathbf{X}) \ge 0] \le \mathbb{E}[P_{\mathrm{up}}(\mathbf{X})] = \mathbb{E}[P_{\mathrm{up}}(\mathbf{Z})] \le \Pr[p(\mathbf{Z}) \ge 0] + \mathbb{E}[P_{\mathrm{up}}(\mathbf{Z}) - P_{\mathrm{low}}(\mathbf{Z})] \le \Pr[p(\mathbf{Z}) \ge 0] + \varepsilon,$$
and symmetrically $\Pr[p(\mathbf{X}) \ge 0] \ge \mathbb{E}[P_{\mathrm{low}}(\mathbf{X})] = \mathbb{E}[P_{\mathrm{low}}(\mathbf{Z})] \ge \Pr[p(\mathbf{Z}) \ge 0] - \varepsilon$. This completes the proof of Theorem 1. $\square$

---

## 4. Proof of Theorem 2 (Improved Degree-2 Spectral Invariance Principle)

### Lemma 6 (Explicit $C^4$ Compactly Supported Polynomial Kernel)

Define $\kappa : \mathbb{R} \to [0, \infty)$ by $\kappa(v) := \frac{693}{512}(1 - v^2)^5 \mathbf{1}_{|v| < 1}$. Then $\kappa \in C^4(\mathbb{R})$ with $\operatorname{supp}(\kappa) = [-1, 1]$, $\int_{-1}^1 \kappa(v)\, dv = 1$, $\kappa^{(j)}(\pm 1) = 0$ for $0 \le j \le 4$, and
$$\|\kappa\|_1 = 1, \quad \|\kappa'\|_1 \le 4, \quad \|\kappa''\|_1 \le 14, \quad \|\kappa'''\|_1 \le 70, \quad \|\kappa^{(4)}\|_1 \le 410.$$
Consequently, for any $\rho_0, \rho_r > 0$, the product kernel $K_{\rho_0, \rho_r}(w_0, w_r) := \frac{1}{\rho_0}\kappa(w_0/\rho_0)\cdot \frac{1}{\rho_r}\kappa(w_r/\rho_r)$ is supported on $[-\rho_0, \rho_0] \times [-\rho_r, \rho_r]$, integrates to $1$, and for any measurable $F : \mathbb{R}^2 \to [0, 1]$ and all $\alpha \in \{0, 1, 2, 3, 4\}$,
$$\|\partial_u^\alpha \partial_r^{4-\alpha}(K_{\rho_0, \rho_r} * F)\|_\infty \le 410\,\rho_0^{-\alpha} \rho_r^{-(4-\alpha)}.$$

**Proof.**
Direct integration gives $\int_{-1}^1 (1-v^2)^5\, dv = \frac{512}{693}$, so $\int \kappa = 1$. Because $(1-v^2)^5$ vanishes to order $5$ at $v = \pm 1$, $\kappa^{(j)}(\pm 1) = 0$ for $0 \le j \le 4$, hence $\kappa \in C^4(\mathbb{R})$. By Cauchy–Schwarz on $[-1, 1]$, $\|\kappa^{(j)}\|_1 \le \sqrt{2}\|\kappa^{(j)}\|_2$; exact rational integration gives
$$2\|\kappa'\|_2^2 = \frac{48510}{4199} < 16,\quad 2\|\kappa''\|_2^2 = \frac{41580}{221} < 196,\quad 2\|\kappa'''\|_2^2 = \frac{62370}{13} < 4900,\quad 2\|\kappa^{(4)}\|_2^2 = \frac{2182950}{13} < 168100,$$
yielding $\|\kappa^{(j)}\|_1 \le 4, 14, 70, 410$. Hence $\max_{0 \le \alpha \le 4} \|\kappa^{(\alpha)}\|_1 \|\kappa^{(4-\alpha)}\|_1 \le \max(410, 4\cdot 70, 14^2) = 410$. $\square$

---

### Setup and Regime Split for Theorem 2

Fix $\varepsilon \in (0, 1/4]$, $\mathcal{L} := \ln(4/\varepsilon) \ge \ln 16$, and $\tau \le 10^{-30} \varepsilon^4 / \mathcal{L}^8$. Let $p(x) = x^T A x + b^T x + c$ be a **multilinear** degree-$2$ polynomial (so $A = A^T$ has $A_{ii} = 0$ for all $i$) with $\mathrm{Var}(p(X)) = 2\|A\|_F^2 + \|b\|_2^2 = 1$ and $\max_{1 \le i \le n} \mathrm{Inf}_i(p) \le \tau$, where
$$\mathrm{Inf}_i(p) = b_i^2 + 4\sum_{j \neq i} A_{ij}^2 = b_i^2 + 4\|A e_i\|_2^2, \qquad \sum_{i=1}^n \mathrm{Inf}_i(p) = \|b\|_2^2 + 4\|A\|_F^2 \le 2.$$
Let $|\lambda_1| \ge |\lambda_2| \ge \cdots \ge |\lambda_n|$ be the eigenvalues of $A$ with orthonormal eigenvectors $v_1, \dots, v_n$, and set $\beta_j := \langle b, v_j \rangle$. Set
$$\Lambda_* := \frac{1}{8\sqrt{\mathcal{L}}}, \qquad S_2 := \sqrt{\sum_{j=2}^n (2\lambda_j^2 + \beta_j^2)}, \qquad S_* := \frac{\varepsilon^2}{10^8 \mathcal{L}^{3/2}}.$$
We divide into three exhaustive regimes:
- **Regime A:** $|\lambda_1| < \Lambda_*$.
- **Regime B1:** $|\lambda_1| \ge \Lambda_*$ and $S_2 \le S_*$.
- **Regime B2:** $|\lambda_1| \ge \Lambda_*$ and $S_2 > S_*$.

For $k = 0, 1, \dots, n$, define the hybrid vector $Z^{(k)} := (G_1, \dots, G_k, X_{k+1}, \dots, X_n)$, where $G_1, \dots, G_n \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0, 1)$ and $X_1, \dots, X_n \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{U}(\{-1, 1\})$ are mutually independent. Thus $Z^{(0)} = X$ and $Z^{(n)} = G$.

---

### Regime A ($|\lambda_1| < \Lambda_*$): 1D Localized Lindeberg Bootstrap

By Lemma 1(5), for all $t \in \mathbb{R}$ and $\eta > 0$, $\Pr[|p(G) - t| \le \eta] \le 24\eta + \frac{\varepsilon^2}{4}$. Let $W_k := p(Z^{(k)})$ and define
$$D_* := \max_{0 \le k \le n} \sup_{t \in \mathbb{R}} \left|\Pr[W_k \le t] - \Pr[p(G) \le t]\right| \in [0, 1].$$
Set $\rho := \frac{\varepsilon}{500}$ and $p_{\mathrm{H}} := \lceil \mathcal{L} \rceil \ge 3$. Fix any $k \in \{0, \dots, n\}$ and $t \in \mathbb{R}$. Define the smooth upper approximation $\psi_+(u) := (\kappa_\rho * \mathbf{1}_{(-\infty,\, t + \rho]})(u)$ where $\kappa_\rho(w) := \frac{1}{\rho}\kappa(w/\rho)$. Then:
- $\mathbf{1}_{(-\infty, t]}(u) \le \psi_+(u) \le \mathbf{1}_{(-\infty, t + 2\rho]}(u)$ for all $u \in \mathbb{R}$;
- $\|\psi_+^{(4)}\|_\infty \le 410\rho^{-4}$ (Lemma 6);
- $\psi_+(u) \equiv 1$ on $(-\infty, t)$ and $\psi_+(u) \equiv 0$ on $(t + 2\rho, \infty)$, so $\operatorname{supp}(\psi_+^{(4)}) \subseteq [t, t + 2\rho]$.

Telescoping from $k$ to $n$ gives
$$\Pr[W_k \le t] \le \mathbb{E}[\psi_+(W_n)] + \sum_{i=k+1}^n \big(\mathbb{E}[\psi_+(W_{i-1})] - \mathbb{E}[\psi_+(W_i)]\big).$$
First, $\mathbb{E}[\psi_+(W_n)] \le \Pr[p(G) \le t + 2\rho] \le \Pr[p(G) \le t] + 24\rho + \frac{\varepsilon^2}{4}$ (interval $[t, t+2\rho]$ has half-width $\rho$).

Second, for each $i \in \{k+1, \dots, n\}$, multilinearity of $p$ writes $W_{i-1} = U_i + L_i X_i$ and $W_i = U_i + L_i G_i$, where $U_i$ and $L_i := b_i + 2\sum_{j<i} A_{ij} G_j + 2\sum_{j>i} A_{ij} X_j$ depend only on coordinates $j \neq i$ and are hence independent of $(X_i, G_i)$. Since $\mathbb{E}[X_i^m] = \mathbb{E}[G_i^m]$ for $m = 0, 1, 2, 3$, Taylor's theorem to order $4$ yields
$$\left|\mathbb{E}[\psi_+(W_{i-1}) - \psi_+(W_i)]\right| \le \frac{410}{24\rho^4} \int_0^1 4(1-\theta)^3 \Big(\mathbb{E}\big[\mathbf{1}_{U_i + \theta L_i X_i \in [t, t+2\rho]} L_i^4 X_i^4\big] + \mathbb{E}\big[\mathbf{1}_{U_i + \theta L_i G_i \in [t, t+2\rho]} L_i^4 G_i^4\big]\Big)\, d\theta.$$
Notice $\int_0^1 4(1-\theta)^3\, d\theta = 1$. Whenever $U_i + \theta L_i Z_i \in [t, t+2\rho]$ ($Z_i \in \{X_i, G_i\}$, $\theta \in [0, 1]$), either (Piece 1) $U_i \in [t-\rho, t+3\rho]$, or (Piece 2) $|L_i Z_i| > \rho$.
- **Piece 1:** Taking expectation over $Z_i$ first ($\mathbb{E}[X_i^4] + \mathbb{E}[G_i^4] = 4$) and applying Hölder's inequality with exponent $p_{\mathrm{H}} = \lceil \mathcal{L} \rceil$:
  $$\mathbb{E}\big[\mathbf{1}_{U_i \in [t-\rho, t+3\rho]} L_i^4\big] \le \big(\Pr[U_i \in [t-\rho, t+3\rho]]\big)^{1 - 1/p_{\mathrm{H}}} \cdot \big(\mathbb{E}[L_i^{4p_{\mathrm{H}}}]\big)^{1/p_{\mathrm{H}}}.$$
  By Lemma 4(1) on $L_i - b_i$ and $(u+v)^{4p_{\mathrm{H}}} \le 2^{4p_{\mathrm{H}}-1}(u^{4p_{\mathrm{H}}} + v^{4p_{\mathrm{H}}})$,
  $$\mathbb{E}[L_i^{4p_{\mathrm{H}}}] \le 2^{4p_{\mathrm{H}}} (4p_{\mathrm{H}})^{2p_{\mathrm{H}}} \mathrm{Inf}_i(p)^{2p_{\mathrm{H}}} \implies \big(\mathbb{E}[L_i^{4p_{\mathrm{H}}}]\big)^{1/p_{\mathrm{H}}} \le 256 p_{\mathrm{H}}^2 \mathrm{Inf}_i(p)^2.$$
  For every $u \in [0, 1]$ and $p_{\mathrm{H}} \ge \ln(4/\varepsilon)$, $u^{1 - 1/p_{\mathrm{H}}} \le e^2(u + \varepsilon^2) \le 8(u + \varepsilon^2)$ (trivial if $u \le \varepsilon^2$, and $u^{-1/p_{\mathrm{H}}} \le \varepsilon^{-2/\ln(4/\varepsilon)} < e^2$ if $u > \varepsilon^2$). Furthermore, $U_i \in [t-\rho, t+3\rho]$ implies either $W_i = U_i + L_i G_i \in [t-2\rho, t+4\rho]$ or $|L_i G_i| > \rho$. Since $[t-2\rho, t+4\rho]$ has half-width $3\rho$,
  $$\Pr[U_i \in [t-\rho, t+3\rho]] \le \Pr[p(G) \in [t-2\rho, t+4\rho]] + 2 D_* + \frac{\mathbb{E}[L_i^4 G_i^4]}{\rho^4} \le 72\rho + \frac{\varepsilon^2}{4} + 2 D_* + \frac{768\tau^2}{\rho^4}.$$
  Summing Piece 1 over $i = 1, \dots, n$ (using $\sum_i \mathrm{Inf}_i(p)^2 \le \tau \sum_i \mathrm{Inf}_i(p) \le 2\tau$ and $\frac{410\cdot 4}{24} \cdot 8 \cdot 256 < 1.4 \times 10^5$) yields at most
  $$2.8 \times 10^5 \frac{p_{\mathrm{H}}^2 \tau}{\rho^4}\left(72\rho + \frac{5}{4}\varepsilon^2 + 2 D_* + \frac{768\tau^2}{\rho^4}\right).$$
- **Piece 2:** By Markov's inequality at order $4$ summed over $Z_i \in \{X_i, G_i\}$ ($\mathbb{E}[X_i^8] + \mathbb{E}[G_i^8] = 1 + 105 = 106$), $\sum_{Z_i} \mathbb{E}[\mathbf{1}_{|L_i Z_i| > \rho} L_i^4 Z_i^4] \le \frac{\sum_{Z_i} \mathbb{E}[L_i^8 Z_i^8]}{\rho^4} \le \frac{106 \cdot 2^8 \cdot 8^4 \mathrm{Inf}_i(p)^4}{\rho^4} < 1.2\times 10^8 \frac{\mathrm{Inf}_i(p)^4}{\rho^4}$. Summing over $i$ (with $\sum_i \mathrm{Inf}_i(p)^4 \le 2\tau^3$) contributes at most $10^{10}\frac{\tau^3}{\rho^8}$.

With $\rho = \frac{\varepsilon}{500}$ and $\tau \le 10^{-30}\varepsilon^4/\mathcal{L}^8$, the coefficient of $D_*$ is at most $5.6 \times 10^5 \cdot 500^4 \cdot 10^{-30} \frac{p_{\mathrm{H}}^2}{\mathcal{L}^8} < 10^{-12} < \frac{1}{4}$, and all remaining error terms sum to $< \frac{\varepsilon}{5}$. The symmetric lower bound (using $\psi_-(u) = (\kappa_\rho * \mathbf{1}_{(-\infty, t-\rho]})(u)$) gives the identical inequality for $\Pr[p(G) \le t] - \Pr[W_k \le t]$. Taking the supremum over $k$ and $t$ yields
$$D_* \le \frac{\varepsilon}{5} + \frac{1}{4} D_* \implies D_* \le \frac{4}{15}\varepsilon < \frac{\varepsilon}{3}.$$
Since $\Pr[p(G) = t] = 0$, $\sup_t |\Pr[p(X) \ge t] - \Pr[p(G) \ge t]| = \sup_t |\Pr[p(X) \le t] - \Pr[p(G) \le t]| \le D_* < \frac{\varepsilon}{3}$.

*(Corollary used in Regime B1: Any normalized linear form $u(x) = \langle v, x \rangle$ with $\|v\|_2 = 1$ and $\max_i v_i^2 \le \tau_1$ is a degree-$2$ polynomial with $A = 0$ — hence in Regime A — so $\sup_s |\Pr[u(X) \le s] - \Pr[u(G) \le s]| \le \frac{\varepsilon}{3}$ whenever $\tau_1 \le 10^{-30}\varepsilon^4 / \mathcal{L}^8$, or indeed whenever $\tau_1 \le 10^{-18}\varepsilon^4 / \mathcal{L}^2$ as shown by the $p_{\mathrm{H}}^2 \tau / \rho^4$ threshold above!)*

---

### Common Decomposition for Regimes B1 and B2 ($|\lambda_1| \ge \Lambda_*$)

Assume $|\lambda_1| \ge \Lambda_* = \frac{1}{8\sqrt{\mathcal{L}}}$. By replacing $p$ with $-p$ if $\lambda_1 < 0$ (which preserves $\sup_t |\Pr[p(X) \ge t] - \Pr[p(G) \ge t]|$ since $\Pr[p(G) = t] = 0$), we assume without loss of generality that **$\lambda_1 \ge \Lambda_* > 0$**.

Define the unit linear form $u_1(z) := \langle v_1, z \rangle$, the symmetric matrix $A_r := A - \lambda_1 v_1 v_1^T$, the vector $b_r := b - \beta_1 v_1$, and the **multilinear** residual polynomial
$$r_{\mathrm{ml}}(z) := \sum_{i \neq j} (A_r)_{ij} z_i z_j + \sum_{i=1}^n (b_r)_i z_i, \qquad q_1(u) := \lambda_1(u^2 - 1) + \beta_1 u.$$
Let $r(z) := z^T A_r z + b_r^T z = \sum_{j=2}^n (\lambda_j \langle v_j, z \rangle^2 + \beta_j \langle v_j, z \rangle)$. Let us verify three exact algebraic identities:
1. **Influence bounds:** Since $4\lambda_1^2 (v_1)_i^2 \le 4\|A e_i\|_2^2 \le \mathrm{Inf}_i(p) \le \tau$, we have
   $$(v_1)_i^2 \le \frac{\tau}{4\Lambda_*^2} = 16\tau\mathcal{L} \quad (\forall i \in [n]).$$
   For $r_{\mathrm{ml}}$, $4\sum_{j\neq i} (A_r)_{ij}^2 \le 4\|A_r e_i\|_2^2 \le 4\|A e_i\|_2^2 \le \tau$ and $(b_r)_i^2 \le 2b_i^2 + 2\beta_1^2(v_1)_i^2 \le 2\tau + 32\tau\mathcal{L} \le 34\tau\mathcal{L}$, so
   $$\max_{1 \le i \le n} \mathrm{Inf}_i(r_{\mathrm{ml}}) \le 35\tau\mathcal{L}, \qquad \sum_{i=1}^n \mathrm{Inf}_i(r_{\mathrm{ml}}) \le 4\|A_r\|_F^2 + \|b_r\|_2^2 \le 2 S_2^2.$$
2. **Exact Boolean identity:** Since $A_{ii} = 0$, we have $(A_r)_{ii} = -\lambda_1 (v_1)_i^2$ and $\mathrm{tr}(A_r) = -\lambda_1$. For every $x \in \{-1, 1\}^n$ ($x_i^2 = 1$), $r(x) = r_{\mathrm{ml}}(x) - \lambda_1$, so
   $$p(x) = q_1(u_1(x)) + r_{\mathrm{ml}}(x) + c \qquad (\forall x \in \{-1, 1\}^n).$$
3. **Exact Gaussian relation & diagonal discrepancy $E_n$:** For $G \sim \mathcal{N}(0, I_n)$,
   $$r_{\mathrm{ml}}(G) = \big(r(G) + \lambda_1\big) + E_n, \qquad E_n := \lambda_1 \sum_{i=1}^n (v_1)_i^2 (G_i^2 - 1),$$
   and hence $p(G) = q_1(u_1(G)) + (r(G) + \lambda_1) + c = q_1(u_1(G)) + r_{\mathrm{ml}}(G) - E_n + c$. Crucially, $u_1(G) \sim \mathcal{N}(0, 1)$ is **independent** of $r(G) + \lambda_1$. Moreover, $E_n = G^T D_1 G - \mathrm{tr}(D_1)$ where $D_1 = \operatorname{diag}(\lambda_1 (v_1)_i^2)$ satisfies $\|D_1\|_{\mathrm{op}} \le |\lambda_1| \cdot 16\tau\mathcal{L} \le 16\tau\mathcal{L}$ and $\|D_1\|_F^2 = \lambda_1^2 \sum_i (v_1)_i^4 \le 16\tau\mathcal{L} \sum_i (v_1)_i^2 = 16\tau\mathcal{L}$. By Lemma 4(2) at $t_E := 128\sqrt{\tau}\,\mathcal{L}^{3/2}$:
   $$\frac{t_E^2}{8\|D_1\|_F^2} \ge \frac{16384\tau\mathcal{L}^3}{128\tau\mathcal{L}} = 128\mathcal{L}^2 > 4\mathcal{L}, \qquad \frac{t_E}{8\|D_1\|_{\mathrm{op}}} \ge \frac{128\sqrt{\tau}\,\mathcal{L}^{3/2}}{128\tau\mathcal{L}} = \frac{\sqrt{\mathcal{L}}}{\sqrt{\tau}} > 4\mathcal{L},$$
   so $\Pr\big[|E_n| \ge 128\sqrt{\tau}\,\mathcal{L}^{3/2}\big] \le 2 e^{-4\mathcal{L}} = 2(\varepsilon/4)^4 < \frac{\varepsilon}{20}$.

---

### Regime B1 ($|\lambda_1| \ge \Lambda_*$ and $S_2 \le S_* = \frac{\varepsilon^2}{10^8\mathcal{L}^{3/2}}$)

Let $m_0 := 2\lceil \mathcal{L} \rceil$ and $\Delta_r := 512 e m_0 S_*$. Note $r_{\mathrm{ml}}(z) = (z^T A_r z - \mathrm{tr}(A_r)) + b_r^T z$ on $\{-1, 1\}^n$ (and for $G$, $r_{\mathrm{ml}}(G) = r(G) - \mathrm{tr}(A_r) + E_n$ where $r(G) - \mathrm{tr}(A_r) = (G^T A_r G - \mathrm{tr}(A_r)) + b_r^T G$!).
- For $X \sim \mathcal{U}(\{-1, 1\}^n)$ (and indeed any $2m_0$-wise independent Boolean distribution $Y$!), by Lemma 4(1) & 4(3) with $\|A_r\|_F, \|A_r\|_{\mathrm{op}} \le S_2/\sqrt{2}$ and $\|b_r\|_2 \le S_2$,
  $$\mathbb{E}[r_{\mathrm{ml}}(X)^{m_0}] \le 2^{m_0 - 1}\Big((256 m_0 S_2)^{m_0} + (\sqrt{m_0} S_2)^{m_0}\Big) \le (512 m_0 S_*)^{m_0},$$
  so by Markov's inequality, $\Pr[|r_{\mathrm{ml}}(X)| \ge \Delta_r] \le e^{-m_0} \le e^{-2\mathcal{L}} = \frac{\varepsilon^2}{16} < \frac{\varepsilon}{20}$.
- For $G \sim \mathcal{N}(0, I_n)$, the same bound with Lemma 4(2) gives $\Pr[|r(G) - \mathrm{tr}(A_r)| \ge \Delta_r] \le \frac{\varepsilon}{20}$ (since $r(G) + \lambda_1 = r(G) - \mathrm{tr}(A_r)$).

Fix any $t \in \mathbb{R}$. Since $p(X) = q_1(u_1(X)) + r_{\mathrm{ml}}(X) + c$ and $p(G) = q_1(u_1(G)) + (r(G) + \lambda_1) + c$,
$$\Pr[q_1(u_1(X)) + c \ge t + \Delta_r] - \frac{\varepsilon}{20} \le \Pr[p(X) \ge t] \le \Pr[q_1(u_1(X)) + c \ge t - \Delta_r] + \frac{\varepsilon}{20},$$
and identically for $p(G)$. For any $t' \in \mathbb{R}$, the set $\{u \in \mathbb{R} : q_1(u) + c \ge t'\}$ is either $\mathbb{R}$, $\emptyset$, or $(-\infty, r_-] \cup [r_+, \infty)$ (a complement of one open interval). By the Regime A corollary applied to the linear form $u_1(X)$ (whose max influence is $\tau_1 \le 16\tau\mathcal{L} \le 16\cdot 10^{-30}\varepsilon^4/\mathcal{L}^7 \ll 10^{-18}\varepsilon^4/\mathcal{L}^2$), each endpoint $r_\pm$ has $|\Pr[u_1(X) \le r_\pm] - \Pr[u_1(G) \le r_\pm]| \le \frac{\varepsilon}{10}$ (tightening Regime A's $\rho$ by a factor of $3$, or directly applying Regime A with $\varepsilon/4$: $\tau_1 \ll 10^{-18}(\varepsilon/4)^4/\mathcal{L}^2$), so
$$\left|\Pr[q_1(u_1(X)) + c \ge t'] - \Pr[q_1(u_1(G)) + c \ge t']\right| \le \frac{\varepsilon}{5}.$$
Finally, by Lemma 1(3) applied to $q_1(u_1(G))$ (which has variance $2\lambda_1^2 + \beta_1^2 \ge 2\Lambda_*^2$, hence $\sigma_1 \ge \sqrt{2}\Lambda_* = \frac{\sqrt{2}}{8\sqrt{\mathcal{L}}}$),
$$\Pr\big[|q_1(u_1(G)) + c - t| \le \Delta_r\big] \le 7\sqrt{\frac{\Delta_r}{\sqrt{2}\Lambda_*}} = 7\sqrt{\frac{512 e \cdot 2\lceil\mathcal{L}\rceil \cdot \varepsilon^2 / (10^8\mathcal{L}^{3/2})}{\sqrt{2}/(8\sqrt{\mathcal{L}})}} \le 7\sqrt{\frac{4096 e \cdot 3\mathcal{L}}{10^8\sqrt{2}\mathcal{L}}}\,\varepsilon < 0.16\,\varepsilon.$$
Combining the tail errors ($2\cdot \frac{\varepsilon}{20}$), 1D invariance ($\frac{\varepsilon}{5}$), and Gaussian anticoncentration ($0.16\varepsilon$) yields $|\Pr[p(X) \ge t] - \Pr[p(G) \ge t]| \le 0.46\varepsilon < \varepsilon$.

---

### Regime B2 ($|\lambda_1| \ge \Lambda_*$ and $S_2 > S_* = \frac{\varepsilon^2}{10^8\mathcal{L}^{3/2}}$): Signed Parabolic Enlargement & Weighted-Supremum 2D Bootstrap

Recall $\lambda_1 \ge \Lambda_* > 0$, so $q_1(u) = \lambda_1(u - u^*)^2 + c_0$ with vertex $u^* := -\frac{\beta_1}{2\lambda_1}$ and $c_0 := -\lambda_1 - \frac{\beta_1^2}{4\lambda_1}$.

#### Step 4.1: The Signed Parabolic Enlargement Family $\mathcal{W}_{a, b, \delta}$

For every $a, b, \delta \in \mathbb{R}$, define $f_\delta : \mathbb{R} \to \mathbb{R}$ and $\mathcal{W}_{a, b, \delta} \subseteq \mathbb{R}^2$ by
$$f_\delta(u) := \begin{cases} \max_{|z| \le \delta} q_1(u + z) & \text{if } \delta \ge 0, \\ \min_{|z| \le |\delta|} q_1(u + z) & \text{if } \delta < 0, \end{cases} \qquad \mathcal{W}_{a, b, \delta} := \left\{(u, r) \in \mathbb{R}^2 : f_\delta(u + a) + r + b \ge 0\right\}.$$

**Claim 4.1 (Closed-Form Formula, Monotonicity, and Enlargement Closure).**
1. *(Closed form)* For all $u, \delta \in \mathbb{R}$, $f_\delta(u) = \lambda_1\big(\max(|u - u^*| + \delta,\, 0)\big)^2 + c_0$.
2. *(Monotonicity)* Whenever $b_1 \le b_2$ and $\delta_1 \le \delta_2$, $\mathcal{W}_{a, b_1, \delta_1} \subseteq \mathcal{W}_{a, b_2, \delta_2}$.
3. *(Enlargement closure)* For all $a, b, \delta \in \mathbb{R}$ and all $\rho_0, \rho_r > 0$, if $(u, r) \in \mathcal{W}_{a, b, \delta}$ and $|w_0| \le \rho_0$, $|w_r| \le \rho_r$, then $(u + w_0, r + w_r) \in \mathcal{W}_{a, b + \rho_r, \delta + \rho_0}$. Equivalently, $(\mathcal{W}_{a, b, \delta}) + [-\rho_0, \rho_0] \times [-\rho_r, \rho_r] \subseteq \mathcal{W}_{a, b + \rho_r, \delta + \rho_0}$.

*Proof of Claim 4.1.*
(1) Since $q_1(u) = \lambda_1(u - u^*)^2 + c_0$ with $\lambda_1 > 0$: for $\delta \ge 0$, maximizing $|(u + z) - u^*|$ over $|z| \le \delta$ achieves $|u - u^*| + \delta$; for $\delta = -d < 0$, minimizing $|(u + z) - u^*|$ over $|z| \le d$ achieves $\max(|u - u^*| - d, 0)$.
(2) Immediate from (1) since $\delta \mapsto \max(|u - u^*| + \delta, 0)$ is nondecreasing.
(3) By the triangle inequality, $|(u + w_0 + a) - u^*| \ge |u + a - u^*| - |w_0| \ge |u + a - u^*| - \rho_0$, whence
$$\max\!\big(|(u + w_0 + a) - u^*| + \delta + \rho_0,\; 0\big) \ge \max\!\big(|u + a - u^*| + \delta,\; 0\big) \implies f_{\delta + \rho_0}(u + w_0 + a) \ge f_\delta(u + a).$$
Since also $w_r + \rho_r \ge 0$, $(u, r) \in \mathcal{W}_{a, b, \delta}$ implies $f_{\delta + \rho_0}(u + w_0 + a) + (r + w_r) + (b + \rho_r) \ge f_\delta(u + a) + r + b \ge 0$, so $(u + w_0, r + w_r) \in \mathcal{W}_{a, b + \rho_r, \delta + \rho_0}$. $\square$

#### Step 4.2: Gaussian Strip Measure of $\mathcal{W}_{a, b + s_r \rho_r, \delta + s_0 \rho_0} \setminus \mathcal{W}_{a, b - s'_r \rho_r, \delta - s'_0 \rho_0}$

Set the 2D smoothing scales
$$\rho_0 := \frac{\varepsilon}{1000}, \qquad \rho_r := \frac{\varepsilon \sqrt{S_2}}{10^5 \mathcal{L}^{5/4}}.$$
Let $(U^{(k)}, R^{(k)}) := (u_1(Z^{(k)}), r_{\mathrm{ml}}(Z^{(k)}))$ for $k = 0, \dots, n$. Recall $(U^{(n)}, R^{(n)}) = (u_1(G), r(G) + \lambda_1 + E_n)$, where $U^{(n)} = u_1(G) \sim \mathcal{N}(0, 1)$ is independent of $\widetilde{R} := r(G) + \lambda_1$, and $\Pr[|E_n| \ge 128\sqrt{\tau}\mathcal{L}^{3/2}] \le \frac{\varepsilon}{20}$. Since $\tau \le 10^{-30}\varepsilon^4/\mathcal{L}^8$ and $S_2 > S_* = \varepsilon^2/(10^8\mathcal{L}^{3/2})$,
$$128\sqrt{\tau}\,\mathcal{L}^{3/2} \le \frac{128\varepsilon^2}{10^{15}\mathcal{L}^{5/2}} < \frac{\varepsilon^2}{10^9 \mathcal{L}^2} = \frac{\varepsilon\sqrt{S_*}}{10^5\mathcal{L}^{5/4}} < \rho_r.$$
Hence $\Pr[|E_n| > \rho_r] \le \frac{\varepsilon}{20}$.

**Claim 4.2 (Gaussian Strip Measure).**
For all $a, b, \delta \in \mathbb{R}$ and all integers $s_0, s'_0, s_r, s'_r \ge 0$ with $s_0 + s'_0 \le 8$ and $s_r + s'_r \le 10$,
$$\Pr\Big[(U^{(n)}, R^{(n)}) \in \mathcal{W}_{a, b + s_r \rho_r, \delta + s_0 \rho_0} \setminus \mathcal{W}_{a, b - s'_r \rho_r, \delta - s'_0 \rho_0}\Big] \le \frac{\varepsilon}{5}\!\left(1 + \frac{|\delta|}{\rho_0}\right).$$

*Proof of Claim 4.2.*
On the event $|E_n| \le \rho_r$ (failing w.p. $\le \frac{\varepsilon}{20} = 0.05\varepsilon$), shifting $R^{(n)} = \widetilde{R} + E_n$ to $\widetilde{R}$ moves the strip into
$$\mathcal{S} := \mathcal{W}_{a, b_+, \delta_+} \setminus \mathcal{W}_{a, b_-, \delta_-}, \qquad b_+ = b + (s_r + 1)\rho_r,\quad b_- = b - (s'_r + 1)\rho_r,\quad \delta_+ = \delta + s_0\rho_0,\quad \delta_- = \delta - s'_0\rho_0,$$
with $2\rho_r \le \Delta b := b_+ - b_- \le 12\rho_r$ and $0 \le \Delta \delta := \delta_+ - \delta_- \le 8\rho_0$. We bound $\Pr[(u_1(G), \widetilde{R}) \in \mathcal{S}]$:
- **Flat-region event $\mathcal{E}_{\mathrm{flat}}$:** If $\delta_- < 0$, let $\mathcal{E}_{\mathrm{flat}} := \{|u_1(G) + a - u^*| \le |\delta_-|\}$ (empty if $\delta_- \ge 0$). Since $u_1(G) \sim \mathcal{N}(0, 1)$ has density $\le (2\pi)^{-1/2}$,
  $$\Pr[\mathcal{E}_{\mathrm{flat}}] \le \frac{2|\delta_-|}{\sqrt{2\pi}} \le |\delta| + s'_0 \rho_0 \le \rho_0\!\left(8 + \frac{|\delta|}{\rho_0}\right) = \frac{\varepsilon}{1000}\!\left(8 + \frac{|\delta|}{\rho_0}\right) \le 0.01\varepsilon\!\left(1 + \frac{|\delta|}{\rho_0}\right).$$
- **Outside $\mathcal{E}_{\mathrm{flat}}$:** Every $u = u_1(G)$ outside $\mathcal{E}_{\mathrm{flat}}$ satisfies $|u + a - u^*| + \delta_- > 0$ (and hence $|u + a - u^*| + \delta_+ > 0$ as well). Split by the sign of $u + a - u^*$:
  - On $u + a \ge u^*$: $f_{\delta_-}(u + a) = q_1(u + a + \delta_-)$ and $f_{\delta_+}(u + a) = q_1(u + a + \delta_+)$. For $(u, \widetilde{R}) \in \mathcal{S}$, we have $q_1(u + a + \delta_-) + \widetilde{R} + b_- < 0 \le q_1(u + a + \delta_+) + \widetilde{R} + b_+$. Either:
    (i) $-\Delta b \le q_1(u + a + \delta_-) + \widetilde{R} + b_- < 0$, OR
    (ii) $q_1(u + a + \delta_-) + \widetilde{R} + b_+ < 0 \le q_1(u + a + \delta_+) + \widetilde{R} + b_+$.
    For (i): the independent sum $q_1(u_1(G) + a') + \widetilde{R}$ (with $a' = a + \delta_-$) has $\mathrm{Var}(q_1(u_1(G) + a')) = 2\lambda_1^2 + (\beta_1 + 2\lambda_1 a')^2 \ge 2\Lambda_*^2$ (so $\sigma_1 \ge \sqrt{2}\Lambda_*$) and $\mathrm{Var}(\widetilde{R}) = S_2^2$ (so $\sigma_2 = S_2$). Since $x \mapsto x\ln(2+1/x)$ is increasing on $(0, 1]$ and $\min(\sigma_1, \sigma_2) \le S_2 \le 1$, Lemma 1(3) yields
    $$\Pr\big[\text{(i)}\big] \le \frac{12\cdot (12\rho_r)}{\sqrt{\sqrt{2}\Lambda_* S_2}}\ln\!\left(2 + \frac{1}{12\rho_r}\right).$$
    Since $12\rho_r = \frac{12\varepsilon\sqrt{S_2}}{10^5\mathcal{L}^{5/4}} > \frac{\varepsilon^2}{10^9\mathcal{L}^2}$ (whence $\ln(2 + 1/(12\rho_r)) \le \ln(2 + 10^9\mathcal{L}^2/\varepsilon^2) \le 10\mathcal{L}$ for all $\varepsilon \in (0, 1/4]$) and $\sqrt{\sqrt{2}\Lambda_*} = \frac{2^{1/4}}{\sqrt{8}\mathcal{L}^{1/4}}$,
    $$\Pr[\text{(i)}] \le \frac{144 \sqrt{8}}{2^{1/4} \cdot 10^5} \cdot \frac{\mathcal{L}^{1/4}\cdot 10\mathcal{L}}{\mathcal{L}^{5/4}}\,\varepsilon < 0.035\,\varepsilon.$$
    For (ii): conditioning on $\widetilde{R}$, the map $u \mapsto q_1(u + a + \delta_-)$ is strictly increasing on $u + a \ge u^*$, so $q_1(u + a + \delta_-) + \widetilde{R} + b_+ = 0$ has at most one root $r_0$ on this half-line, and (ii) forces $u_1(G) \in [r_0 - \Delta\delta, r_0)$, giving probability $\le \frac{\Delta\delta}{\sqrt{2\pi}} \le \frac{8\rho_0}{\sqrt{2\pi}} < 0.004\,\varepsilon$.
  - On $u + a < u^*$: identically, $f_{\delta_-}(u + a) = q_1(u + a - \delta_-)$ and $f_{\delta_+}(u + a) = q_1(u + a - \delta_+)$, contributing another $\le 0.035\varepsilon + 0.004\varepsilon$.

Summing all parts yields $\Pr[(U^{(n)}, R^{(n)}) \in \mathcal{W}_{a, b+s_r\rho_r, \delta+s_0\rho_0} \setminus \mathcal{W}_{a, b-s'_r\rho_r, \delta-s'_0\rho_0}] \le (0.05 + 0.01 + 2\cdot 0.039)\varepsilon(1 + |\delta|/\rho_0) = 0.138\varepsilon(1 + |\delta|/\rho_0) < \frac{\varepsilon}{5}(1 + |\delta|/\rho_0)$. $\square$

#### Step 4.3: Weighted-Supremum 2D Localized Lindeberg Bootstrap

Define the **weighted supremum**
$$D_* := \max_{0 \le k \le n} \sup_{a, b, \delta \in \mathbb{R}} \frac{\left|\Pr\big[(U^{(k)}, R^{(k)}) \in \mathcal{W}_{a, b, \delta}\big] - \Pr\big[(U^{(n)}, R^{(n)}) \in \mathcal{W}_{a, b, \delta}\big]\right|}{1 + \frac{|\delta|}{\rho_0}} \in [0, 1].$$
Fix any $k \in \{0, \dots, n\}$ and any $(a, b, \delta) \in \mathbb{R}^3$. Define the smooth upper approximation
$$\Psi_+(u, r) := \big(K_{\rho_0, \rho_r} * \mathbf{1}_{\mathcal{W}_{a, b + \rho_r, \delta + \rho_0}}\big)(u, r).$$
By Claim 4.1(3) and $\operatorname{supp}(K_{\rho_0, \rho_r}) \subseteq [-\rho_0, \rho_0] \times [-\rho_r, \rho_r]$:
- On $\mathcal{W}_{a, b, \delta}$, $\Psi_+ \equiv 1$; outside $\mathcal{W}_{a, b + 2\rho_r, \delta + 2\rho_0}$, $\Psi_+ \equiv 0$. Hence $\mathbf{1}_{\mathcal{W}_{a, b, \delta}} \le \Psi_+ \le \mathbf{1}_{\mathcal{W}_{a, b + 2\rho_r, \delta + 2\rho_0}}$.
- On $\mathcal{W}_{a, b - \rho_r, \delta - \rho_0}$, an open $(\rho_0/2, \rho_r/2)$-box around $(u, r)$ stays inside $\mathcal{W}_{a, b, \delta}$ where $\Psi_+ \equiv 1$; outside $\mathcal{W}_{a, b + 3\rho_r, \delta + 3\rho_0}$, an open $(\rho_0/2, \rho_r/2)$-box stays outside $\mathcal{W}_{a, b + 2\rho_r, \delta + 2\rho_0}$ where $\Psi_+ \equiv 0$. Therefore, every 4th-order partial derivative satisfies
  $$\operatorname{supp}\big(\partial_u^\alpha \partial_r^{4-\alpha} \Psi_+\big) \subseteq \mathcal{B}_0 := \mathcal{W}_{a, b + 3\rho_r, \delta + 3\rho_0} \setminus \mathcal{W}_{a, b - \rho_r, \delta - \rho_0}.$$

Telescope $\Pr[(U^{(k)}, R^{(k)}) \in \mathcal{W}_{a, b, \delta}] \le \mathbb{E}[\Psi_+(U^{(n)}, R^{(n)})] + \sum_{i=k+1}^n (\mathbb{E}[\Psi_+(U^{(i-1)}, R^{(i-1)})] - \mathbb{E}[\Psi_+(U^{(i)}, R^{(i)})])$.
By Claim 4.2, $\mathbb{E}[\Psi_+(U^{(n)}, R^{(n)})] \le \Pr[(U^{(n)}, R^{(n)}) \in \mathcal{W}_{a, b, \delta}] + \frac{\varepsilon}{5}(1 + \frac{|\delta|}{\rho_0})$.

At step $i \in \{k+1, \dots, n\}$, multilinearity of $u_1$ and $r_{\mathrm{ml}}$ writes
$$(U^{(i-1)}, R^{(i-1)}) = (U_i + a_i X_i,\; R_i + L_i X_i), \qquad (U^{(i)}, R^{(i)}) = (U_i + a_i G_i,\; R_i + L_i G_i),$$
where $a_i := (v_1)_i$ and $L_i := (b_r)_i + 2\sum_{j<i} (A_r)_{ij} G_j + 2\sum_{j>i} (A_r)_{ij} X_j$ depend only on coordinates $j \neq i$. Since $\mathbb{E}[X_i^m] = \mathbb{E}[G_i^m]$ for $m = 0, 1, 2, 3$, Taylor's theorem to order $4$, Lemma 6, and $(u + v)^4 \le 8(u^4 + v^4)$ yield
$$\left|\mathbb{E}\big[\Psi_+(U^{(i-1)}, R^{(i-1)}) - \Psi_+(U^{(i)}, R^{(i)})\big]\right| \le \frac{410\cdot 8}{24} \int_0^1 4(1-\theta)^3 \sum_{Z_i \in \{X_i, G_i\}} \mathbb{E}\!\left[\mathbf{1}_{(U_i + \theta a_i Z_i,\, R_i + \theta L_i Z_i) \in \mathcal{B}_0} \left(\frac{a_i^4 Z_i^4}{\rho_0^4} + \frac{L_i^4 Z_i^4}{\rho_r^4}\right)\right] d\theta.$$
Notice $\frac{410\cdot 8}{24} = \frac{410}{3} < 137$. Whenever $(U_i + \theta a_i Z_i, R_i + \theta L_i Z_i) \in \mathcal{B}_0$:
- **Piece 1:** $|a_i Z_i| \le \rho_0$ AND $|L_i Z_i| \le \rho_r$. Then by Claim 4.1(3), $(U_i, R_i) \in \mathcal{B}_1 := \mathcal{W}_{a, b+4\rho_r, \delta+4\rho_0} \setminus \mathcal{W}_{a, b-2\rho_r, \delta-2\rho_0}$. Taking expectation over $Z_i$ first ($\mathbb{E}[X_i^4] + \mathbb{E}[G_i^4] = 4$) and applying Hölder's inequality with $p_{\mathrm{H}} = \lceil \mathcal{L} \rceil$:
  $$\mathbb{E}\!\left[\mathbf{1}_{(U_i, R_i) \in \mathcal{B}_1} \left(\frac{a_i^4}{\rho_0^4} + \frac{L_i^4}{\rho_r^4}\right)\right] \le 8\big(\Pr[(U_i, R_i) \in \mathcal{B}_1] + \varepsilon^2\big) \left(\frac{a_i^4}{\rho_0^4} + \frac{256 p_{\mathrm{H}}^2 \mathrm{Inf}_i(r_{\mathrm{ml}})^2}{\rho_r^4}\right).$$
  Now $(U_i, R_i) \in \mathcal{B}_1$ implies either $(U^{(i)}, R^{(i)}) = (U_i + a_i G_i, R_i + L_i G_i) \in \mathcal{B}_2 := \mathcal{W}_{a, b+5\rho_r, \delta+5\rho_0} \setminus \mathcal{W}_{a, b-3\rho_r, \delta-3\rho_0}$, or $|a_i G_i| > \rho_0$, or $|L_i G_i| > \rho_r$. By definition of $D_*$ and Claim 4.2 (with $s_0 = 5, s'_0 = 3, s_r = 5, s'_r = 3$, satisfying $s_0 + s'_0 = 8$ and $s_r + s'_r = 8 \le 10$):
  $$\Pr[(U^{(i)}, R^{(i)}) \in \mathcal{B}_2] \le \Pr[(U^{(n)}, R^{(n)}) \in \mathcal{B}_2] + \left(2 + \frac{|\delta + 5\rho_0| + |\delta - 3\rho_0|}{\rho_0}\right) D_* \le \left(\frac{\varepsilon}{5} + 10 D_*\right)\left(1 + \frac{|\delta|}{\rho_0}\right),$$
  since $\frac{2 + |\delta+5\rho_0|/\rho_0 + |\delta-3\rho_0|/\rho_0}{1 + |\delta|/\rho_0} \le \frac{10 + 2|\delta|/\rho_0}{1 + |\delta|/\rho_0} \le 10$ for all $\delta \in \mathbb{R}$.
  And by Markov at order $4q_{\mathrm{H}}$ with $q_{\mathrm{H}} := \lceil 3\mathcal{L} \rceil$ (see Piece 2 below), $\Pr[|a_i G_i| > \rho_0] + \Pr[|L_i G_i| > \rho_r] \le 2(10^{-4})^{2q_{\mathrm{H}}} \ll \varepsilon^2$.
  Summing Piece 1 over $i = 1, \dots, n$ (using $\sum_i a_i^4 \le 16\tau\mathcal{L}$, $\sum_i \mathrm{Inf}_i(r_{\mathrm{ml}})^2 \le 70\tau\mathcal{L} S_2^2$, and $\frac{410\cdot 4}{3} \cdot 8 \cdot 256 < 1.12 \times 10^6$):
  $$\text{Piece 1} \le 1.12 \times 10^6 p_{\mathrm{H}}^2 \left(\frac{16\tau\mathcal{L}}{\rho_0^4} + \frac{70\tau\mathcal{L} S_2^2}{\rho_r^4}\right) \left(\frac{\varepsilon}{5} + 2\varepsilon^2 + 10 D_*\right)\left(1 + \frac{|\delta|}{\rho_0}\right).$$
  Substituting $\rho_0 = 10^{-3}\varepsilon$, $\rho_r = 10^{-5}\varepsilon\sqrt{S_2}\,\mathcal{L}^{-5/4}$, and $\tau \le 10^{-30}\varepsilon^4/\mathcal{L}^8$, the $S_2^2$ cancels identically:
  $$\frac{70\tau\mathcal{L} S_2^2}{\rho_r^4} \le 70 \cdot 10^{20} \cdot 10^{-30} \frac{\mathcal{L}^6}{\mathcal{L}^8} = 7\times 10^{-9}\mathcal{L}^{-2},$$
  so the coefficient of $D_* (1 + |\delta|/\rho_0)$ is at most $1.12\times 10^6 \cdot 10 \cdot 10^{-8} (p_{\mathrm{H}}^2/\mathcal{L}^2) < 0.20 < \frac{1}{4}$ for all $\mathcal{L} \ge \ln 16$ (since $p_{\mathrm{H}} \le 1.4\mathcal{L}$).
- **Piece 2:** $E_{\mathrm{big}} := \{|a_i Z_i| > \rho_0\} \cup \{|L_i Z_i| > \rho_r\}$. On $E_{\mathrm{big}}$, $\frac{a_i^4 Z_i^4}{\rho_0^4} + \frac{L_i^4 Z_i^4}{\rho_r^4} > 1$, so raising to the power $q_{\mathrm{H}} = \lceil 3\mathcal{L} \rceil \ge 9$ and applying $(u+v)^{q_{\mathrm{H}}} \le 2^{q_{\mathrm{H}}-1}(u^{q_{\mathrm{H}}} + v^{q_{\mathrm{H}}})$, $\mathbb{E}[Z_i^{4q_{\mathrm{H}}}] \le (4q_{\mathrm{H}})^{2q_{\mathrm{H}}}$, and $\mathbb{E}[L_i^{4q_{\mathrm{H}}}] \le 2^{4q_{\mathrm{H}}-1}(4q_{\mathrm{H}})^{2q_{\mathrm{H}}}\mathrm{Inf}_i(r_{\mathrm{ml}})^{2q_{\mathrm{H}}}$ (Lemma 4(1)):
  $$2^{q_{\mathrm{H}}-1}\frac{\mathbb{E}[L_i^{4q_{\mathrm{H}}} Z_i^{4q_{\mathrm{H}}}]}{\rho_r^{4q_{\mathrm{H}}}} \le \left(\frac{96 q_{\mathrm{H}}^2 \mathrm{Inf}_i(r_{\mathrm{ml}})}{\rho_r^2}\right)^{2q_{\mathrm{H}}}, \qquad 2^{q_{\mathrm{H}}-1}\frac{a_i^{4q_{\mathrm{H}}} \mathbb{E}[Z_i^{4q_{\mathrm{H}}}]}{\rho_0^{4q_{\mathrm{H}}}} \le \left(\frac{8 q_{\mathrm{H}} a_i^2}{\rho_0^2}\right)^{2q_{\mathrm{H}}}.$$
  Verify the base for $r_{\mathrm{ml}}$ (using $S_2 > S_* = 10^{-8}\varepsilon^2 \mathcal{L}^{-3/2}$ and $q_{\mathrm{H}} \le 3.4\mathcal{L}$):
  $$B_r := \frac{96 q_{\mathrm{H}}^2 \cdot 35\tau\mathcal{L}}{\rho_r^2} \le \frac{96 \cdot 12\mathcal{L}^2 \cdot 35 \cdot 10^{-30}\varepsilon^4\mathcal{L}^{-7}}{10^{-10}\varepsilon^2 S_2 \mathcal{L}^{-5/2}} < \frac{4.1\times 10^{-16}\varepsilon^2\mathcal{L}^{-5/2}}{10^{-8}\varepsilon^2\mathcal{L}^{-3/2}} = 4.1\times 10^{-8}\mathcal{L}^{-1} < 10^{-4},$$
  and identically $B_u := \frac{8 q_{\mathrm{H}} \cdot 16\tau\mathcal{L}}{\rho_0^2} < 10^{-10} < 10^{-4}$. Pulling out one factor $\sum_i \mathrm{Inf}_i(r_{\mathrm{ml}}) \le 2 S_2^2$ and $\sum_i a_i^2 = 1$:
  $$\text{Piece 2} \le 274\left(\frac{8 q_{\mathrm{H}}}{\rho_0^2} + \frac{192 q_{\mathrm{H}}^2 S_2^2}{\rho_r^2}\right)(10^{-4})^{2q_{\mathrm{H}}-1} \le 274 \cdot 3 \times 10^{13}\frac{\mathcal{L}^{9/2}}{\varepsilon^2} \cdot (10^{-4})^{6\mathcal{L} - 1} \ll \frac{\varepsilon}{100}$$
  (since $(10^{-4})^{6\ln(4/\varepsilon) - 1} = 10^4 (\varepsilon/4)^{24\ln 10} < 10^4 (\varepsilon/4)^{55}$ crushes $\mathcal{L}^{9/2}/\varepsilon^2$ by over 40 orders of magnitude for all $\varepsilon \le 1/4$).

The symmetric lower bound (using $\Psi_-(u, r) := (K_{\rho_0, \rho_r} * \mathbf{1}_{\mathcal{W}_{a, b-\rho_r, \delta-\rho_0}})(u, r)$ satisfying $\mathbf{1}_{\mathcal{W}_{a, b-2\rho_r, \delta-2\rho_0}} \le \Psi_- \le \mathbf{1}_{\mathcal{W}_{a, b, \delta}}$ and $\operatorname{supp}(\partial^4 \Psi_-) \subseteq \mathcal{W}_{a, b+\rho_r, \delta+\rho_0} \setminus \mathcal{W}_{a, b-3\rho_r, \delta-3\rho_0}$) yields the identical inequality for $\Pr[(U^{(n)}, R^{(n)}) \in \mathcal{W}_{a,b,\delta}] - \Pr[(U^{(k)}, R^{(k)}) \in \mathcal{W}_{a,b,\delta}]$. Dividing by $1 + |\delta|/\rho_0$ and taking the supremum over $k, a, b, \delta$ gives
$$D_* \le \frac{\varepsilon}{5} + \frac{\varepsilon}{100} + 0.01\varepsilon + \frac{1}{4} D_* \implies D_* \le 0.30\,\varepsilon.$$

#### Step 4.4: Concluding Theorem 2 in Regime B2

At $k = 0$, $a = 0$, $b = c - t$, $\delta = 0$ (where $1 + |\delta|/\rho_0 = 1$), $\mathcal{W}_{0, c-t, 0}$ is $\{q_1(u) + r + c \ge t\}$, so $(U^{(0)}, R^{(0)}) \in \mathcal{W}_{0, c-t, 0} \iff p(X) \ge t$, while $(U^{(n)}, R^{(n)}) \in \mathcal{W}_{0, c-t, 0} \iff p(G) + E_n \ge t$. Therefore,
$$\left|\Pr[p(X) \ge t] - \Pr[p(G) \ge t]\right| \le D_* + \Pr[|E_n| > \rho_r] + \Pr[|p(G) - t| \le \rho_r] \le 0.30\varepsilon + 0.05\varepsilon + 0.04\varepsilon < \varepsilon.$$
Finally, inverting $\tau \le 10^{-30}\varepsilon^4/\ln^8(4/\varepsilon)$: for any $\tau \in (0, 1/4]$, set $\varepsilon := 2.5 \times 10^7 \tau^{1/4} \ln^2(4/\tau)$ (so $4\varepsilon = 10^8 \tau^{1/4} \ln^2(4/\tau)$). If $\varepsilon > 1/4$, the bound $\le 1 < 4\varepsilon = 10^8 \tau^{1/4}\ln^2(4/\tau)$ is trivial. If $\varepsilon \le 1/4$, then $4/\varepsilon = \frac{1.6\times 10^{-7}}{\tau^{1/4}\ln^2(4/\tau)} < (4/\tau)^{1/4}$ (since $\ln^2(4/\tau) \ge \ln^2(16) > 7$ and $1.6\times 10^{-7} < 4^{1/4}$), so $\ln(4/\varepsilon) < \frac{1}{4}\ln(4/\tau)$, whence $10^{-30}\varepsilon^4/\ln^8(4/\varepsilon) > 10^{-30}(2.5\times 10^7)^4 \cdot 4^8 \tau = 25600\,\tau > \tau$, giving $\sup_t |\Pr[p(X) \ge t] - \Pr[p(G) \ge t]| \le \varepsilon < 4\varepsilon = 10^8 \tau^{1/4}\ln^2(4/\tau)$ and proving Theorem 2 with $C_{\mathrm{inv}} \le 10^8$. $\square$

---

## 5. Proof of Theorems 3 and 4 (Regular and General Boolean Degree-2 PTFs)

### Proof of Theorem 3 (Regular Boolean Degree-2 PTFs)

Fix $\varepsilon \in (0, 1/4]$, $\mathcal{L} := \ln(4/\varepsilon) \ge \ln 16$, and set $\varepsilon' := \frac{\varepsilon}{10}$ and $\mathcal{L}' := \ln(4/\varepsilon') = \mathcal{L} + \ln 10 < 2\mathcal{L}$ (since $\ln 10 = 2.302\dots < \ln 16$). Let $p : \{-1,1\}^n \to \mathbb{R}$ be multilinear of degree $2$ with $\mathrm{Var}(p(X)) = 1$ and $\max_i \mathrm{Inf}_i(p) \le \tau \le 10^{-37}\varepsilon^4 / \mathcal{L}^8$. Note that
$$\tau \le 10^{-37}\frac{\varepsilon^4}{\mathcal{L}^8} < \frac{10^{-30}}{10^4 \cdot 2^8}\frac{\varepsilon^4}{\mathcal{L}^8} \le 10^{-30}\frac{(\varepsilon')^4}{(\mathcal{L}')^8},$$
so Theorem 2 (and its intermediate bootstrap bounds $D_*(\varepsilon') \le 0.30\varepsilon' = 0.03\varepsilon$) applies at target parameter $\varepsilon'$. Let $Y$ be any $K_2$-wise independent distribution on $\{-1,1\}^n$. Perturbing the constant term $c$ by an arbitrarily small $\gamma > 0$ so that $p(x) \neq 0$ for all $x \in \{-1, 1\}^n$ leaves $\mathbf{1}_{p(x) \ge 0}$ unchanged on $\{-1,1\}^n$ and makes $\mathbf{1}_{p \ge 0} = 1 - \mathbf{1}_{-p \ge 0}$ exact, allowing us to assume w.l.o.g. $\lambda_1 \ge 0$ in Regimes B1/B2. We split into the three regimes of §4 with thresholds $\Lambda_*' := \frac{1}{8\sqrt{\mathcal{L}'}}$ and $S_*' := \frac{(\varepsilon')^2}{10^8(\mathcal{L}')^{3/2}}$:

- **Regime A ($|\lambda_1| < \Lambda_*'$):** Run the sandwiching construction of Theorem 1 **without** splitting off $u_1$ (all eigenvalues of $A$ bucketed into $p_1, \dots, p_r$ and $p_3$, and $p_4(x) = b^T x$, with $S_2 = 1$), setting $\eta := \frac{\varepsilon}{500}$, $\delta_{\mathrm{Bool}} := \frac{1}{9216\, c'_3}$ (since Lemma 4(3) has constant $256$, and $2\cdot 18\cdot 256 = 9216$), and
  $$M_a := \frac{\sigma_a}{\sqrt{\Lambda_a}}\sqrt{8500\ln\!\left(\frac{16 r}{\varepsilon}\right)}.$$
  With Theorem 1's $q = \lceil\log_4(6400\mathcal{L}/\varepsilon)\rceil$, the larger cutoff constant $9216$ still keeps the total dimension $D \le 2(\lfloor\log_2(1/(\sqrt{2}\delta_{\mathrm{Bool}}))\rfloor + 1) + 3 < 100\mathcal{L}$, so $\varepsilon_0 \le D \cdot 4\cdot 4^{-q} \le \frac{\varepsilon}{16}$ holds without circularity. Check the Boolean tail bound for $p_a(X)$: at $m_0 := 2\lceil\ln(16 r/\varepsilon)\rceil \le 3\ln(16 r/\varepsilon)$ (as $\ln(16 r/\varepsilon) \ge \ln 64 > 4.15$), Lemma 4(3) with $\Lambda_a < 2\sigma_a$ and Markov's inequality give $\Pr[p_a(X) - \mu_a \ge 256 e \cdot 2m_0 \sigma_a] \le e^{-m_0} \le \frac{\varepsilon}{16 r}$, while $256 e \cdot 6\ln(16 r/\varepsilon)\cdot \sigma_a < 4200\ln(16 r/\varepsilon)\cdot \frac{2\sigma_a^2}{\Lambda_a} = 8400\ln(16 r/\varepsilon)\frac{\sigma_a^2}{\Lambda_a}$, so $\mu_a + 256 e\cdot 2m_0 \sigma_a \le M_a^2$ and $\Pr[\neg\mathcal{E}_{\mathrm{tail}}] \le \frac{\varepsilon}{16}$. By Lemma 5 and Lemma 4(1),(3), choosing $K_2 = O(\varepsilon^{-2}\mathcal{L}^6)$ makes $\mathbb{E}_X[R_{\mathrm{poly}}] \le \frac{\varepsilon}{64}$. On $\mathcal{E}_{\mathrm{tail}}$, $M_p(X) \in R^{++} \setminus R^{--}$ implies $|p(X)| \le \eta$; by Lemma 1(5) and Theorem 2 (Regime A at $\varepsilon'$), $\Pr[|p(X)| \le \eta] \le 24\eta + \frac{(\varepsilon')^2}{4} + 2 D_*(\varepsilon') < 0.12\varepsilon$. Summing yields $\mathbb{E}_X[P_{\mathrm{up}}(X) - P_{\mathrm{low}}(X)] \le (0.12 + 0.0625 + 0.25 + 0.0625)\varepsilon < 0.50\varepsilon < \varepsilon$.
- **Regime B1 ($|\lambda_1| \ge \Lambda_*'$, $S_2 \le S_*'$):** For $m_0 := 2\lceil\mathcal{L}'\rceil$ and $\Delta_r := 512 e m_0 S_*'$, since $K_2 \ge 2m_0$, **both** $X$ and the $K_2$-wise independent $Y$ satisfy $\Pr[|r_{\mathrm{ml}}(Z)| \ge \Delta_r] \le \frac{\varepsilon'}{20} = \frac{\varepsilon}{200}$ (by Lemma 4(1),(3), since $\mathbb{E}[r_{\mathrm{ml}}(Y)^{m_0}] = \mathbb{E}[r_{\mathrm{ml}}(X)^{m_0}]$). Thus
  $$\Pr[q_1(u_1(Y)) + c \ge \Delta_r] - \frac{\varepsilon}{200} \le \Pr[p(Y) \ge 0] \le \Pr[q_1(u_1(Y)) + c \ge -\Delta_r] + \frac{\varepsilon}{200}.$$
  For $t' \in \{-\Delta_r, +\Delta_r\}$, applying Theorem 1's 1D construction ($r = 0$, $p_3 = p_4 = 0$, single coordinate $y_0 = u_1(y)$) gives degree-$O(\varepsilon^{-2}\mathcal{L}^2) \le K_2$ pointwise sandwiching polynomials for $\mathbf{1}_{q_1(u_1(y)) + c \ge t'}$ whose strip $R^{++} \setminus R^{--}$ consists of $\le 2$ intervals of width $\frac{\varepsilon}{8}$ around the roots of $q_1(u) + c = t'$, having probability $\le \frac{\varepsilon}{10} + 4 D_*^{\mathrm{1D}}(\varepsilon') \le 0.24\varepsilon$ under $X$. Combining with $4\varepsilon_0 + 4\mathbb{E}_X[R_{\mathrm{poly}}] \le \frac{5}{16}\varepsilon$ and the two-threshold bound $\Pr[|q_1(u_1(X)) + c| \le \Delta_r] \le \Pr[|q_1(u_1(G)) + c| \le \Delta_r] + \frac{2\varepsilon'}{5} \le (0.16 + 0.40)\varepsilon' = 0.056\varepsilon$ (since $\{|q_1(u) + c| \le \Delta_r\} = \{q_1(u) + c \ge -\Delta_r\} \setminus \{q_1(u) + c > \Delta_r\}$ involves two thresholds and hence at most $4$ endpoints, each incurring at most $\frac{\varepsilon'}{10}$ by the Regime B1 1D invariance bound) yields $|\Pr[p(Y) \ge 0] - \Pr[p(X) \ge 0]| \le (0.01 + 0.24 + 0.3125 + 0.056)\varepsilon = 0.6185\varepsilon < 0.65\varepsilon < \varepsilon$.
- **Regime B2 ($|\lambda_1| \ge \Lambda_*'$, $S_2 > S_*'$):** Run Theorem 1's sandwiching construction using $u_1(x) = \langle v_1, x \rangle$ and dyadic buckets for $A_r = A - \lambda_1 v_1 v_1^T$, with the Regime B2 scales at $\varepsilon' = \varepsilon/10$:
  $$\Delta_0 = \frac{2t_0}{c'_0} := \rho_0(\varepsilon') = \frac{\varepsilon'}{1000}, \qquad \eta_{\mathrm{Bool}} := \rho_r(\varepsilon') = \frac{\varepsilon'\sqrt{S_2}}{10^5(\mathcal{L}')^{5/4}}, \qquad \delta_{\mathrm{Bool}} := \frac{1}{9216\, c'_3},$$
  and $M_a := \frac{\sigma_a}{\sqrt{\Lambda_a}}\sqrt{8500\ln(16 r/\varepsilon)}$. Again, with $q = \lceil\log_4(6400\mathcal{L}/\varepsilon)\rceil$, the cutoff $\delta_{\mathrm{Bool}}$ keeps $D \le 2(\lfloor\log_2(S_2/(\sqrt{2}\delta_{\mathrm{Bool}}))\rfloor + 1) + 3 < 100\mathcal{L}$, so $\varepsilon_0 \le \frac{\varepsilon}{16}$ holds without circularity. Since $\frac{S_2^2}{\eta_{\mathrm{Bool}}^2} = O(\frac{\mathcal{L}^{5/2} S_2}{\varepsilon^2})$, Branch 1 Term B in Lemma 5 with Lemma 4(3) (constant $256$) requires $m = O(\mathcal{L}^6 \cdot \frac{\mathcal{L}^{5/2}}{\varepsilon^2}) = O(\varepsilon^{-2}\mathcal{L}^{17/2}) \le O(\varepsilon^{-2}\mathcal{L}^9)$, giving $K_2 = 2m = O(\varepsilon^{-2}\mathcal{L}^9)$ with $\mathbb{E}_X[R_{\mathrm{poly}}] \le \frac{\varepsilon}{64}$.
  On $\mathcal{E}_{\mathrm{tail}}$ (failing w.p. $\le \frac{\varepsilon}{16}$ under $X$ by Lemma 4(3)), recall $r(x) = r_{\mathrm{ml}}(x) - \lambda_1$ and $p(x) = q_1(u_1(x)) + r_{\mathrm{ml}}(x) + c$ identically on $\{-1,1\}^n$. Hence:
  - $M_p(X) \in R^{++} \setminus R \implies (U^{(0)}, R^{(0)}) \in \mathcal{W}_{0, c+\rho_r(\varepsilon'), \rho_0(\varepsilon')} \setminus \mathcal{W}_{0, c, 0}$;
  - $M_p(X) \in R \setminus R^{--} \implies (U^{(0)}, R^{(0)}) \in \mathcal{W}_{0, c, 0} \setminus \mathcal{W}_{0, c-\rho_r(\varepsilon'), -\rho_0(\varepsilon')}$.
  By Theorem 2 (Step 4.3 at $\varepsilon'$, with $|\delta|/\rho_0(\varepsilon') = 1$ at $\delta = \pm\rho_0(\varepsilon')$) and Claim 4.2:
  $$\Pr_X\big[(U^{(0)}, R^{(0)}) \in \mathcal{W}_{0, c+\rho_r(\varepsilon'), \rho_0(\varepsilon')} \setminus \mathcal{W}_{0, c-\rho_r(\varepsilon'), -\rho_0(\varepsilon')}\big] \le \frac{\varepsilon'}{5}\cdot 2 + 4 D_*(\varepsilon') \le 0.4\varepsilon' + 1.2\varepsilon' = 0.16\varepsilon.$$
  Summing all terms gives $\mathbb{E}_X[P_{\mathrm{up}}(X) - P_{\mathrm{low}}(X)] \le (0.16 + 0.0625 + 0.25 + 0.0625)\varepsilon = 0.535\varepsilon < \varepsilon$, completing Theorem 3. $\square$

### Proof of Theorem 4 (General Boolean Degree-2 PTFs)

Recall [DKN10] (`arXiv:0911.3389v2` §7, Theorem 7.1 / `reg-reduction`, L1393–1399):
> *Suppose $K_d$-wise independence $\varepsilon$-fools the class of $\tau$-regular degree-$d$ PTFs, for some parameter $0 < \tau \le \varepsilon$. Then $(K_d + L_d)$-wise independence $\varepsilon$-fools all degree-$d$ PTFs, where $L_d = (1/\tau) \cdot (d \log(1/\tau))^{O(d)}$.*

Note that $\tau$-regularity in [DKN10] (§2 L368–369) means $\mathrm{Inf}_i(p) \le \tau \cdot \mathrm{Inf}(p)$ for all $i$. When $\mathrm{Var}(p) = 1$ and $d = 2$, $\mathrm{Inf}(p) \le 2$, so $\frac{\tau}{2}$-regularity implies $\max_i \mathrm{Inf}_i(p) \le \tau$ (while constant leaves with $\mathrm{Var}(p_\rho) = 0$ are trivially $0$-fooled). In the proof of `Theorem reg-reduction` (`Theorem regularity-kwise`, `arxivv2.tex` L2006–2083), fooling $\tau$-regular leaves to error $\varepsilon'$ yields error $3\varepsilon'$ for $\mathbf{1}_{f=1}$ (hence $6\varepsilon'$ for $\mathrm{sgn}$), and close-to-constant leaves require $K_2 \ge O(\log(1/\tau))$, which is automatically satisfied here since $K_2 = O(\varepsilon^{-2}\log^9(1/\varepsilon)) \gg \log(1/\varepsilon)$. Applying Theorem 3 at target error $\varepsilon/6$ (rescaling to absorb both the $3\times$ leaf-error factor and the $2\times$ $\mathbf{1}_{p \ge 0} \leftrightarrow \mathrm{sgn}(p)$ factor) with $\tau = 10^{-37} (\varepsilon/6)^4 / \ln^8(24/\varepsilon) = \Omega(\varepsilon^4 / \ln^8(4/\varepsilon))$ and $K_2 = O(\varepsilon^{-2} \ln^9(4/\varepsilon))$, and invoking [DKN10] Theorem 7.1 at $d = 2$, yields
$$k(n, 2, \varepsilon) \le K_2 + L_2 = O\!\left(\frac{\log^9(1/\varepsilon)}{\varepsilon^2}\right) + \frac{\log^{O(1)}(1/\varepsilon)}{\tau} = \widetilde{O}(\varepsilon^{-4}).$$
By Bazzi's LP duality (`Bazzi 2009`), fooling every degree-$2$ PTF on $\{-1, 1\}^n$ with $k$-wise independence is equivalent to the existence of degree-$k$ $\ell_1$-sandwiching polynomials on $\{-1, 1\}^n$. $\square$

---

## 6. Mechanical Verification (`verify.py`)

The standalone exact-arithmetic verifier [`verify.py`](verify.py) (pure Python stdlib, zero floating-point operations, zero complex numbers, zero `/` `ast.Div` operators, `-W error`-clean) independently checks:

- **Suite 0:** AST self-audit confirming pure stdlib imports and zero float/complex/`ast.Div`/negative-power operations.
- **Suite 1:** Exact rational verification of Lemma 3 (Beta-kernel higher-derivative identity on $x^{2n}$ for $1 \le m \le 12$, $0 \le n \le 18$, exact polynomial induction integrals, 2-variable mixed-partial identity, plus negative test on odd $x^3$).
- **Suite 2:** Exact rational verification of Lemma 2 (B-spline derivative sum $\sum \binom{k}{j} 2^{-k} = 1$, exact polynomial proof of $e^{-x/4} \le 1 - x/6$ on $[0, 1]$, tail $\le 4\cdot 4^{-q}$, Fejér bound $(23/24)^2 > 1/2$) and Lemma 6 (exact rational $L^2$-Cauchy–Schwarz derivative bounds for $\kappa(v) = \frac{693}{512}(1-v^2)^5$ on $[-1, 1]$).
- **Suite 3:** Exact rational verification of Lemma 1 (greedy 2-block and 3-block partitions, characteristic-function inequality $\frac{b}{1+a} \ge \ln(1 + \frac{b}{1+a})$ via exact rational $\ln$-bracketing) and Lemma 4 (MGF series bound, Khintchine even-moment majorization, and exhaustive $2^n$-state exact `Fraction` check of Boolean `Theorem eigenbound` for $n=4, 6$ across zero-diagonal and nonzero-diagonal symmetric matrices).
- **Suite 4:** Exact rational verification of Claim 4.1 (closed form, monotonicity, and enlargement closure of $\mathcal{W}_{a,b,\delta}$ across all sign combinations), weighted-supremum ratio $\le 10$, and adversarial negative test demonstrating failure of an unweighted supremum at $\delta \ll 0$.
- **Suite 5:** Exact factorial verification of Lemma 5's Stirling–Young inequality ($m = 2, 4, \dots, 36$, all $0 \le m_1 \le m$), and exact rational interval-arithmetic end-to-end parameter audits for Theorems 1, 2, and 3 across $\varepsilon \in \{1/4, 1/10, 10^{-2}, 10^{-4}, 10^{-8}, 10^{-16}\}$ and full spectral/bucket sweeps.
- **Suite 6:** Exact Krawtchouk lower-bound witness ($\Omega(\varepsilon^{-2})$ tightness via antipodal symmetrization on $n=12, 20$) and negative tests confirming that (a) uncentered Taylor expansion around $0$ and (b) isotropic scales without dyadic bucketing both fail the $\widetilde{O}(\varepsilon^{-2})$ bound.

Run command:
```bash
.venv/bin/python -W error -u targets/dkn-0911.3389-kwise-deg2-ptf/verify.py
```
