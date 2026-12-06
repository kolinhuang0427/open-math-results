# Optimal Random Support Size for $k$-Wise Independence and Sharpened Pairwise-Independence Density Bounds

**Target:** `targets/austrin-2009-pairwise-density`
**Primary Source:** Per Austrin and Johan Håstad, *"Randomly Supported Independence and Resistance"*, *STOC 2009* (pp. 483–492) / *SIAM J. Comput.* 40(1):1–27 (2011), Sections 1, 4.1, 4.2, 5, 6, and 9 (`doi:10.1137/100783534`).
**Label:** Written proof with exact rational/integer computational verification (`verify.py`; zero floating-point operations, zero `ast.Div`).

---

## 1. Main Results and Scope Honesty

Austrin and Håstad (2009/2011) introduced the study of subsets of $\{-1,1\}^n$ (and more generally finite product spaces $(\Omega^n, \mu^{\otimes n})$) that support a balanced $k$-wise independent distribution, motivated by the Unique Games Conjecture (UGC) hardness criterion of Austrin and Mossel (2009). They proved that:
1. A uniformly random sample of $m = (cn)^k \log(n^k)$ strings in $\{-1,1\}^n$ supports a balanced $k$-wise independent distribution with high probability (Theorem 1.1 / Theorem 5.1), while $\Omega_k(n^k)$ points are necessary (Theorem 7.1). For $k = 2$, they removed the $\log n$ factor via a zonotope-width and sub-exponential concentration argument, achieving failure probability $\exp(-\delta\sqrt{n})$ (Theorem 1.2 / Theorem 6.1), and explicitly conjectured in Sections 6 and 9 that the logarithmic factor can be removed for **all** $k \ge 3$ as well.
2. Every subset $X \subseteq \{-1,1\}^n$ of density at least $32/33$ supports a balanced pairwise independent distribution (Theorem 4.3, Corollary 4.4, Corollary 1.5), via the degree-2 positivity bound $\Pr[f > 0] > 1/33$ (optimized quartic: $\approx 0.0309401$), while the threshold $c^*_2$ satisfies $c^*_2 > 13/16$ non-explicitly (Proposition 4.7, Corollary 4.8).

In this note we **completely settle Austrin and Håstad's first Section 9 / Section 6 open conjecture for all $k \ge 1$ and all finite product spaces**, and **substantially tighten both sides of the pairwise-independence density threshold $c^*_2 \in (13/16,\, 32/33)$** via a self-contained complex Log-Sobolev inequality, a sharp entropy-to-positivity theorem, and an explicit quadratic-lifting construction.

### Summary of Theorems

* **Theorem 1 (Self-Contained Complex Log-Sobolev and Sharp Entropy-to-Positivity):**
  * **(a) Complex Log-Sobolev Inequality on $\{-1,1\}^n$.** For every $n \ge 1$ and every function $f : \{-1,1\}^n \to \mathbb{C}$,
    $$\mathrm{Ent}(|f|^2) + \mathrm{Ent}(|T_i f|^2) \;\le\; 2 \langle f, L f \rangle,$$
    where $L$ is the hypercube Laplacian ($L\chi_S = |S|\chi_S$) and $T_i$ is the imaginary noise operator ($T_i\chi_S = i^{|S|}\chi_S$). Consequently, every $d$-homogeneous Rademacher chaos $h : \{-1,1\}^n \to \mathbb{C}$ satisfies $\mathrm{Ent}(|h|^2) \le d\,\mathbb{E}[|h|^2]$.
  * **(b) Sharp Entropy-to-Positive-Probability Inequality.** Let $X$ be any real-valued random variable with $\mathbb{E}[X] = 0$, $\mathbb{E}[X^2] = 1$, and $\mathrm{Ent}(X^2) = \mathbb{E}[X^2 \ln(X^2)] \le \kappa$ ($\kappa > 0$). Let $t_0 \in (2.09349,\, 2.09350)$ be the unique positive root of $2t \ln t = t + 1$. Then
    $$\Pr[X > 0] \;\ge\; \frac{e^{1-\kappa}}{t_0(t_0 + 1)},$$
    and this bound is **sharp** whenever $\kappa \ge 1 - \ln t_0 \approx 0.2612$.

* **Theorem 2 (Sharpened Degree-2 Positivity and Pairwise-Independence Density $< 17/18$):**
  * **(a)** Every nonzero degree-$2$ multilinear polynomial $f : \{-1,1\}^n \to \mathbb{R}$ with $\mathbb{E}[f] = 0$ satisfies
    $$\Pr_{x \sim U_n}[f(x) > 0] \;\ge\; \frac{1}{e \, t_0(t_0 + 1)} \;>\; \frac{56804}{1000000} \;>\; \frac{1}{18},$$
    improving Austrin–Håstad Theorem 4.3 ($> 1/33$; optimized quartic $0.0309401$) by $+83.6\%$, and exceeding by $+62.0\%$ the bound $\frac{1 - \sqrt{1 - e^{-2}}}{2} \approx 0.03506 > 1/29$ obtained from combining the $L^1$–$L^2$ constant $\|f\|_2 \le e\|f\|_1$ of Ivanisvili–Tkocz (2019) with Cauchy–Schwarz.
  * **(b)** The critical density $c^*_2$ satisfies
    $$c^*_2 \;\le\; 1 - \frac{1}{e \, t_0(t_0 + 1)} \;<\; 0.943196 \;<\; \frac{17}{18}.$$
    Every subset $X \subseteq \{-1,1\}^n$ of cardinality $|X| \ge \frac{17}{18}\cdot 2^n$ supports a balanced pairwise independent distribution, and assuming the UGC (via Austrin–Mossel 2009), every $t$-ary Boolean predicate accepting at least $\frac{17}{18}\cdot 2^t$ inputs is hereditarily approximation resistant.
  * **(c)** For every integer $k \ge 1$ and every nonzero mean-$0$ degree-$k$ polynomial $f : \{-1,1\}^n \to \mathbb{R}$, $\Pr[f > 0] \ge \frac{e^{1-2k}}{t_0(t_0+1)}$ (strictly improving Austrin–Håstad Corollary 4.2's $\frac{1}{4}e^{-2k}$ by $+67.9\%$ for all $k \ge 1$); for every nonzero $k$-homogeneous Rademacher chaos $h$, $\Pr[h > 0] \ge \frac{e^{1-k}}{t_0(t_0+1)}$. More generally, on any finite product space $(\Omega^n, \mu^{\otimes n})$ with $|\Omega| = q \ge 2$ and minimum atom $\alpha = \min_{\omega \in \Omega}\mu(\omega) \in (0, 1/2]$, every nonzero mean-$0$ degree-$k$ function satisfies $\Pr[f > 0] \ge \frac{e^{1 - k\kappa_\alpha}}{t_0(t_0+1)}$, where $\kappa_\alpha = \max\!\left(\frac{4}{3}\ln\frac{1}{\alpha},\; 2 + 2\ln 2 + \ln\frac{1}{\alpha}\right)$.

* **Theorem 3 (Complete Resolution of Austrin–Håstad's §6 & §9 Conjecture — Optimal $O_{k,\alpha}((q-1)^k n^k)$ Random Support):**
  Let $(\Omega, \mu)$ be any finite probability space with $|\Omega| = q \ge 2$ and $\alpha = \min_{\omega \in \Omega} \mu(\omega) \in (0, 1/2]$. Let $1 \le k \le n$, let $D = D_{q,k}(n) = \sum_{j=1}^k \binom{n}{j}(q-1)^j$, and let $p = p_{k,\alpha} \in (0, 1/2]$ be the positivity lower bound of Theorem 2(a)/(c). If $X_1, \dots, X_m \stackrel{\text{i.i.d.}}{\sim} \mu^{\otimes n}$ with
  $$m \;\ge\; \left\lceil \frac{4}{p}\ln\!\left(\frac{60}{p}\right) D \right\rceil,$$
  then $\{X_1, \dots, X_m\}$ supports a $\mu$-$k$-wise independent distribution with probability at least $1 - 2\,(p/60)^D = 1 - \exp(-\Omega_{k,\alpha}((q-1)^k n^k))$.
  In particular, over $\{-1,1\}^n$ with the uniform distribution:
  1. For **all** $1 \le k \le n$, $m = (1630\, n)^k$ i.i.d. uniform points (or a uniformly random $m$-element subset without replacement whenever $m \le 2^n$) support a balanced $k$-wise independent distribution with probability at least $1 - 2\,(p_k/60)^D = 1 - \exp(-\Omega_k(n^k))$, completely removing the $\log n$ factor of Austrin–Håstad Theorem 1.1 / Theorem 5.1 and matching Theorem 7.1's $\Omega_k(n^k)$ lower bound up to a constant factor for every $k \ge 1$.
  2. For $k = 2$, $m = 125\, n(n+1)$ uniform points suffice with failure probability at most $2 \exp(-n(n+1)/2)$, exponentially sharpening Austrin–Håstad Theorem 6.1's failure probability $\exp(-\delta\sqrt{n})$.

* **Theorem 4 (Elementary Quadratic Lifting Non-Attainment & Explicit Lower Bound $c^*_2 > 209/256$):**
  * **(a)** For every $n \ge 1$ and every subset $X \subseteq \{-1,1\}^n$ that does not support a balanced pairwise independent distribution, there exist an integer $m \ge 2$ and a subset $X' \subseteq \{-1,1\}^{n+m}$ failing pairwise independence with $|X'|/2^{n+m} > |X|/2^n$. Thus $c^*_2$ is never attained at any finite dimension $n$.
  * **(b)** The explicit integer mean-$0$ degree-$2$ polynomial $f_8$ on $\{-1,1\}^8$ is strictly negative ($\le -1$) on $209$ of the $256$ inputs and strictly positive ($\ge 23$) on the remaining $47$ inputs (attaining $+23$ on $4$ inputs). Directly at $n=8$ this proves $c^*_2 \ge 209/256 = 0.81640625$, and lifting via Theorem 4(a) at $m = 26$ ($n = 34$) proves
    $$c^*_2 \;\ge\; \frac{209}{256} + \frac{1}{2^{31}} \;>\; \frac{209}{256},$$
    strictly improving Austrin–Håstad Proposition 4.7 ($13/16 = 208/256$) and making Corollary 4.8 explicit.

### Scope Honesty

| Open Problem in Austrin–Håstad (2009/2011) | Status Here | What Remains Open |
|---|---|---|
| **§6 & §9 Log Gap #1:** Random support size $O_k(n^k)$ (vs. $O_k(n^k \log n)$) for $k$-wise independence for all $k \ge 3$ (and general finite domains) | **Completely settled (Theorem 3)** with failure probability $\exp(-\Omega_{k,\alpha}(D))$ | Tight leading constant as a function of $k$ (e.g., matching $2n$ of Füredi for $k=1$) |
| **§1 & §4.1 Density Threshold $c^*_2 \in (13/16, 32/33]$:** Tighten bounds on $c^*_2$ and $\Pr[f > 0]$ for degree-2 Boolean polynomials | **Substantially sharpened (Theorems 2 & 4)** from $(0.8125,\, 0.96970)$ to $(0.81640625 + 2^{-31},\, 0.94319533) \subset (209/256,\, 17/18)$ | Exact value of $c^*_2$; breaking the hypercontractive barrier $\mathrm{Ent}(h^2) \le 2$ (Proposition 4.3) / Pełczyński's conjecture $C_{1,2,2} = 2$ |
| **§9 Log Gap #2:** Random predicate approximation resistance threshold $\Theta(t^2)$ vs. $\Omega(t^2/\log t)$ (algorithmic side) | **Open (not resolved here)** | Improving Hast's SDP algorithm from $\Omega(t^2/\log t)$ to $\Omega(t^2)$ accepting inputs |

---

## 2. Preliminaries and Farkas Duality

Let $(\Omega, \mu)$ be a finite probability space with $|\Omega| = q \ge 2$ and $\alpha := \min_{\omega \in \Omega} \mu(\omega) > 0$ (note $\alpha \le 1/q \le 1/2$). We endow $\Omega^n$ with the product measure $\mu^{\otimes n}$. When $\Omega = \{-1, 1\}$ and $\mu$ is uniform ($\alpha = 1/2$), we write $U_n$ for $\mu^{\otimes n}$.

* **Orthonormal Product Basis and Degree.** Choose an orthonormal basis $\{\phi_0, \phi_1, \dots, \phi_{q-1}\}$ of $L^2(\Omega, \mu)$ with $\phi_0 \equiv 1$ (which exists by Gram–Schmidt on the indicator functions of $\Omega$ since $\mu(\omega) > 0$ for all $\omega \in \Omega$). For $\sigma = (\sigma_1, \dots, \sigma_n) \in \{0, 1, \dots, q-1\}^n$, define $\phi_\sigma(x) := \prod_{i=1}^n \phi_{\sigma_i}(x_i)$ and $|\sigma| := |\{i \in [n] : \sigma_i \neq 0\}|$. Then $\{\phi_\sigma\}$ is an orthonormal basis of $L^2(\Omega^n, \mu^{\otimes n})$. A function $f : \Omega^n \to \mathbb{C}$ has *degree at most $k$* ($\deg(f) \le k$) if $\widehat{f}(\sigma) := \langle f, \phi_\sigma \rangle_{\mu^{\otimes n}} = 0$ for all $|\sigma| > k$. For $\Omega = \{-1,1\}$ with $U_n$, we take $\phi_1(x_i) = x_i$, yielding the Walsh–Fourier basis $\chi_S(x) = \prod_{i \in S} x_i$ ($S \subseteq [n]$).
* **Feature Map.** For $1 \le k \le n$, set $\mathcal{I}_k := \{\sigma \in \{0, \dots, q-1\}^n : 1 \le |\sigma| \le k\}$ and
  $$D := D_{q,k}(n) = |\mathcal{I}_k| = \sum_{j=1}^k \binom{n}{j} (q - 1)^j.$$
  Define $\Phi : \Omega^n \to \mathbb{R}^D$ by $\Phi(x)_\sigma := \phi_\sigma(x)$ ($\sigma \in \mathcal{I}_k$). Every $v \in \mathbb{R}^D$ corresponds bijectively to the mean-$0$ degree-$\le k$ real function $f_v(x) := \langle v, \Phi(x) \rangle = \sum_{\sigma \in \mathcal{I}_k} v_\sigma \phi_\sigma(x)$, with $\mathbb{E}_{\mu^{\otimes n}}[f_v^2] = \|v\|_2^2$.
* **$\mu$-$k$-Wise Independence.** A probability distribution $\nu$ on $\Omega^n$ is *$\mu$-$k$-wise independent* if for every $T \subseteq [n]$ with $|T| = k$, the marginal distribution $\nu_T$ equals $\mu^{\otimes T}$. For $(\{-1,1\}^n, U_n)$, this is balanced $k$-wise independence.

**Lemma 2.1 (Farkas Duality; cf. Austrin–Håstad Theorem 3.1 / 3.2).**
*For any nonempty finite subset $X \subseteq \Omega^n$ and $1 \le k \le n$, the following are equivalent:*
1. *There exists a $\mu$-$k$-wise independent distribution $\nu$ with $\mathrm{Supp}(\nu) \subseteq X$.*
2. *$0 \in \mathrm{conv}\{\Phi(x) : x \in X\} \subseteq \mathbb{R}^D$.*
3. *There is no $v \in \mathbb{R}^D \setminus \{0\}$ such that $f_v(x) < 0$ for all $x \in X$.*

*Proof.* (1) $\Leftrightarrow$ (2): A distribution $\nu = \sum_{x \in X} w_x \delta_x$ ($w_x \ge 0$, $\sum w_x = 1$) satisfies $\nu_T = \mu^{\otimes T}$ for all $|T| = k$ if and only if $\mathbb{E}_\nu[g(x_T)] = \mathbb{E}_{\mu^{\otimes n}}[g(x_T)]$ for all $g \in L^2(\Omega^T, \mu^{\otimes T})$ and all $|T| = k$. Since $\{\phi_\sigma : \mathrm{supp}(\sigma) \subseteq T\}$ spans $L^2(\Omega^T, \mu^{\otimes T})$ and $\phi_{\mathbf{0}} \equiv 1$, this holds if and only if $\sum_{x \in X} w_x \phi_\sigma(x) = 0$ for all $\sigma \in \mathcal{I}_k$, i.e., $\sum_{x \in X} w_x \Phi(x) = 0$.
(2) $\Leftrightarrow$ (3): Since $K := \mathrm{conv}\{\Phi(x) : x \in X\}$ is a compact convex polytope in $\mathbb{R}^D$, the Separating Hyperplane Theorem (equivalently Farkas' Lemma) gives $0 \notin K$ if and only if there exists $v \in \mathbb{R}^D \setminus \{0\}$ with $\langle v, y \rangle < 0$ for all $y \in K$, equivalently $f_v(x) = \langle v, \Phi(x) \rangle < 0$ for all $x \in X$. $\square$

* **Entropy, Laplacian, and $T_i$.** For a nonnegative function $G : \Omega^n \to [0, \infty)$, define its entropy with respect to $\mu^{\otimes n}$ by
  $$\mathrm{Ent}_{\mu^{\otimes n}}(G) := \mathbb{E}[G \ln G] - \mathbb{E}[G]\ln \mathbb{E}[G],$$
  with the continuous convention $0 \ln 0 := 0$ (and $\mathrm{Ent}(0) := 0$). On $\{-1,1\}^n$ with $U_n$, we drop the subscript and define for each $k \in [n]$ the $k$-th difference operator $(D_k f)(x) := \frac{f(x) - f(x^{\oplus k})}{2}$ (where $x^{\oplus k}$ flips coordinate $k$), the discrete Laplacian $(Lf)(x) := \sum_{k=1}^n (D_k f)(x) = \sum_S |S|\widehat{f}(S)\chi_S(x)$ with Dirichlet form $\langle f, Lf \rangle = \sum_S |S|\,|\widehat{f}(S)|^2 = \sum_{k=1}^n \mathbb{E}[|D_k f|^2]$, and the unitary operators
  $$(T_i^{(k)} f)(x) := \frac{f(x) + f(x^{\oplus k})}{2} + i\,\frac{f(x) - f(x^{\oplus k})}{2}, \qquad T_i := T_i^{(1)} T_i^{(2)} \cdots T_i^{(n)}.$$
  On any Walsh character $\chi_S$, $T_i^{(k)} \chi_S = i^{\mathbf{1}_{k \in S}} \chi_S$, so $T_i \chi_S = i^{|S|} \chi_S$.

---

## 3. Proof of Theorem 1 (Complex Log-Sobolev & Sharp Entropy-to-Positivity)

### 3.1. Two-Point Complex Log-Sobolev Inequality

**Lemma 3.1 (Two-Point Complex Log-Sobolev Inequality).**
*For every $a, b \in \mathbb{C}$, letting $g(x) := a + bx$ and $(T_i g)(x) := a + ibx$ on $\{-1,1\}$ with uniform measure $U_1$,*
$$\mathrm{Ent}(|g|^2) + \mathrm{Ent}(|T_i g|^2) \;\le\; 2|b|^2.$$

*Proof.* If $|a|^2 + |b|^2 = 0$, both sides vanish. Otherwise, since both sides are positively homogeneous of degree $2$ in $(a, b)$, we may rescale so that $|a|^2 + |b|^2 = 1$. Set $\beta := |b|^2 \in [0, 1]$, so $|a|^2 = 1 - \beta$. For $x \in \{-1, 1\}$,
$$|a + bx|^2 = 1 + u x, \qquad |a + ibx|^2 = 1 + v x,$$
where $u := 2\,\mathrm{Re}(a\bar{b})$ and $v := 2\,\mathrm{Re}(a\overline{ib}) = 2\,\mathrm{Im}(a\bar{b})$. Observe that
$$u^2 + v^2 = 4|a\bar{b}|^2 = 4|a|^2|b|^2 = 4\beta(1 - \beta) =: R^2 \in [0, 1],$$
so in particular $|u|, |v|, R \le 1$. Defining $\eta(s) := \frac{1}{2}\big((1+s)\ln(1+s) + (1-s)\ln(1-s)\big)$ for $s \in [-1, 1]$, we have $\mathrm{Ent}(|g|^2) = \eta(u)$ and $\mathrm{Ent}(|T_i g|^2) = \eta(v)$.

For $|s| < 1$, expanding $\ln(1 \pm s) = \sum_{r=1}^\infty (\pm 1)^{r-1} \frac{s^r}{r}$ yields
$$(1+s)\ln(1+s) = s + \sum_{r=2}^\infty \frac{(-1)^r}{r(r-1)} s^r \implies \eta(s) = \sum_{m=1}^\infty \frac{s^{2m}}{2m(2m-1)},$$
which extends continuously to $|s| = 1$ since $\sum_{m=1}^\infty \frac{1}{2m(2m-1)} = \ln 2 = \eta(1)$. Because $u^2, v^2 \ge 0$, every integer $m \ge 1$ satisfies $u^{2m} + v^{2m} = (u^2)^m + (v^2)^m \le (u^2 + v^2)^m = R^{2m}$. Summing over $m \ge 1$ gives
$$\eta(u) + \eta(v) = \sum_{m=1}^\infty \frac{u^{2m} + v^{2m}}{2m(2m-1)} \;\le\; \sum_{m=1}^\infty \frac{R^{2m}}{2m(2m-1)} = \eta(R).$$
It remains to show $\eta(R) \le 2\beta$:
* If $\beta \in [1/2, 1]$, then $\eta(R) \le \eta(1) = \ln 2 < 1 \le 2\beta$.
* If $\beta \in [0, 1/2]$, then $1 - 2\beta \ge 0$ and $(1 - 2\beta)^2 = 1 - 4\beta(1-\beta) = 1 - R^2$, whence $2\beta = 1 - \sqrt{1 - R^2}$. By Newton's binomial series (valid on $R^2 \in [0, 1]$ by monotone convergence at $R = 1$),
  $$2\beta = 1 - \sqrt{1 - R^2} = \sum_{m=1}^\infty (-1)^{m-1} \binom{1/2}{m} R^{2m} = \sum_{m=1}^\infty \frac{(2m-3)!!}{(2m)!!}\, R^{2m},$$
  with the convention $(-1)!! = 0!! = 1$. Comparing coefficients term by term, for every $m \ge 1$:
  $$\frac{1}{2m(2m-1)} \;\le\; \frac{(2m-3)!!}{(2m)!!} \iff (2m-2)!! \;\le\; (2m-1)!!,$$
  which holds trivially since $1 \le 1$ and $2j < 2j+1$ for all $j \ge 1$. Thus $\eta(R) \le 2\beta$. $\square$

### 3.2. Chain Rule and Convexity of Entropy

**Lemma 3.2 (Chain Rule and Convexity of Entropy on Finite Product Spaces).**
*Let $(X, \mu_X)$ and $(Y, \mu_Y)$ be finite probability spaces with strictly positive weights, and let $G : X \times Y \to [0, \infty)$. Then:*
1. *(Chain rule)* $\mathrm{Ent}_{X,Y}(G) = \mathrm{Ent}_X(\mathbb{E}_Y G) + \mathbb{E}_X[\mathrm{Ent}_Y(G)]$.
2. *(Convexity)* $\mathrm{Ent}_X(\mathbb{E}_Y G) \le \mathbb{E}_Y[\mathrm{Ent}_X(G)]$.
3. *(Subadditivity)* $\mathrm{Ent}_{X,Y}(G) \le \mathbb{E}_Y[\mathrm{Ent}_X(G)] + \mathbb{E}_X[\mathrm{Ent}_Y(G)]$.

*Proof.* (1) Expanding $\mathrm{Ent}_X(\mathbb{E}_Y G) + \mathbb{E}_X[\mathrm{Ent}_Y(G)]$:
$$\mathbb{E}_X\big[(\mathbb{E}_Y G)\ln(\mathbb{E}_Y G)\big] - (\mathbb{E}_{X,Y} G)\ln(\mathbb{E}_{X,Y} G) + \mathbb{E}_X\Big[\mathbb{E}_Y[G \ln G] - (\mathbb{E}_Y G)\ln(\mathbb{E}_Y G)\Big] = \mathrm{Ent}_{X,Y}(G),$$
noting that if $(\mathbb{E}_Y G)(x) = 0$ for some $x \in X$, then $G(x, y) = 0$ for all $y \in Y$ (since $G \ge 0$ and $\mu_Y > 0$), so both $(\mathbb{E}_Y G)(x)\ln(\mathbb{E}_Y G)(x)$ and $\mathbb{E}_Y[G(x,Y)\ln G(x,Y)]$ vanish.

(2) Let $b(y) := \mathbb{E}_X[G(\cdot, y)] \ge 0$ and $B := \mathbb{E}_Y[b(Y)] = \mathbb{E}_{X,Y}[G]$. If $B = 0$, then $G \equiv 0$ and both sides are $0$. Assume $B > 0$, and let $Y_+ := \{y \in Y : b(y) > 0\}$. Whenever $y \notin Y_+$, we have $G(x, y) = 0$ for all $x \in X$ since $\mu_X > 0$. Define the probability weights $w(y) := \frac{\mu_Y(y)\, b(y)}{B}$ on $Y_+$ ($\sum_{y \in Y_+} w(y) = 1$). For any fixed $x \in X$, set $r_x(y) := G(x, y) / b(y) \ge 0$ for $y \in Y_+$. Since $\psi(r) := r \ln r$ is convex on $[0, \infty)$ (with $0\ln 0 = 0$), Jensen's inequality gives
$$\sum_{y \in Y_+} w(y)\, r_x(y)\ln r_x(y) \;\ge\; \left(\sum_{y \in Y_+} w(y)\, r_x(y)\right) \ln\left(\sum_{y \in Y_+} w(y)\, r_x(y)\right).$$
Multiplying by $B$ and noting $B \sum_{y \in Y_+} w(y) r_x(y) = \sum_{y \in Y} \mu_Y(y) G(x, y) = (\mathbb{E}_Y G)(x)$, we obtain pointwise for every $x \in X$:
$$\sum_{y \in Y_+} \mu_Y(y)\, G(x, y) \ln\frac{G(x, y)}{b(y)} \;\ge\; (\mathbb{E}_Y G)(x) \ln\frac{(\mathbb{E}_Y G)(x)}{B}.$$
Taking $\mathbb{E}_X$ of both sides yields $\mathbb{E}_Y[\mathrm{Ent}_X(G)] \ge \mathrm{Ent}_X(\mathbb{E}_Y G)$.

(3) Immediate from (1) and (2). $\square$

### 3.3. Proof of Theorem 1(a) and Homogeneous Chaos Corollary

*Proof of Theorem 1(a).* For $k = 0, 1, \dots, n$, set $f_k := T_i^{(1)} \cdots T_i^{(k)} f$ (so $f_0 = f$, $f_n = T_i f$, and $f_k = T_i^{(k)} f_{k-1}$). Define
$$H_k := \mathrm{Ent}_{x_1, \dots, x_k}\!\big(\mathbb{E}_{x_{k+1}, \dots, x_n}[|f_k|^2]\big) - \mathbb{E}_{x_1, \dots, x_k}\!\big[\mathrm{Ent}_{x_{k+1}, \dots, x_n}(|f_k|^2)\big],$$
with the convention $\mathrm{Ent}_\emptyset(\mathrm{const}) = 0$ and $\mathbb{E}_\emptyset(g) = g$. Then $H_0 = -\mathrm{Ent}(|f|^2)$ and $H_n = \mathrm{Ent}(|T_i f|^2)$, so
$$\mathrm{Ent}(|f|^2) + \mathrm{Ent}(|T_i f|^2) = H_n - H_0 = \sum_{k=1}^n (H_k - H_{k-1}).$$

Fix $k \in \{1, \dots, n\}$, group the coordinates as $A = (x_1, \dots, x_{k-1})$, $B = x_k$, and $C = (x_{k+1}, \dots, x_n)$, and write $G := |f_{k-1}|^2$ and $\widetilde{G} := |f_k|^2 = |T_i^{(k)} f_{k-1}|^2$.
For each fixed $(A, C)$, $x_k \mapsto f_{k-1}(A, x_k, C)$ has the form $a + b x_k$ and $T_i^{(k)} f_{k-1}(A, x_k, C) = a + i b x_k$, so
$$\mathbb{E}_B[\widetilde{G}] = |a|^2 + |b|^2 = \mathbb{E}_B[G] \qquad \text{pointwise in } (A, C),$$
and consequently also $\mathbb{E}_{B,C}[\widetilde{G}] = \mathbb{E}_{B,C}[G]$ pointwise in $A$.

Now apply Lemma 3.2(1) to $H_k$:
$$H_k = \mathrm{Ent}_A(\mathbb{E}_{B,C}\widetilde{G}) + \mathbb{E}_A\Big[\mathrm{Ent}_B(\mathbb{E}_C \widetilde{G}) - \mathbb{E}_B[\mathrm{Ent}_C(\widetilde{G})]\Big].$$
For each fixed $A$, the two factorizations of Lemma 3.2(1) on $(B, C)$ give $\mathrm{Ent}_B(\mathbb{E}_C \widetilde{G}) + \mathbb{E}_B[\mathrm{Ent}_C(\widetilde{G})] = \mathrm{Ent}_C(\mathbb{E}_B \widetilde{G}) + \mathbb{E}_C[\mathrm{Ent}_B(\widetilde{G})]$, hence
$$\mathrm{Ent}_B(\mathbb{E}_C \widetilde{G}) - \mathbb{E}_B[\mathrm{Ent}_C(\widetilde{G})] = 2\,\mathrm{Ent}_B(\mathbb{E}_C \widetilde{G}) - \mathrm{Ent}_C(\mathbb{E}_B \widetilde{G}) - \mathbb{E}_C[\mathrm{Ent}_B(\widetilde{G})] \;\le\; \mathbb{E}_C[\mathrm{Ent}_B(\widetilde{G})] - \mathrm{Ent}_C(\mathbb{E}_B \widetilde{G}),$$
where the inequality uses Lemma 3.2(2) ($\mathrm{Ent}_B(\mathbb{E}_C \widetilde{G}) \le \mathbb{E}_C[\mathrm{Ent}_B(\widetilde{G})]$). Therefore
$$H_k \;\le\; \mathrm{Ent}_A(\mathbb{E}_{B,C}\widetilde{G}) + \mathbb{E}_{A,C}[\mathrm{Ent}_B(\widetilde{G})] - \mathbb{E}_A[\mathrm{Ent}_C(\mathbb{E}_B \widetilde{G})].$$
Meanwhile, applying Lemma 3.2(1) to $\mathrm{Ent}_{B,C}(G)$ in $H_{k-1} = \mathrm{Ent}_A(\mathbb{E}_{B,C} G) - \mathbb{E}_A[\mathrm{Ent}_{B,C}(G)]$ gives
$$H_{k-1} = \mathrm{Ent}_A(\mathbb{E}_{B,C} G) - \mathbb{E}_A[\mathrm{Ent}_C(\mathbb{E}_B G)] - \mathbb{E}_{A,C}[\mathrm{Ent}_B(G)].$$
Subtracting the two displays, both $\mathrm{Ent}_A(\mathbb{E}_{B,C}\cdot)$ and $\mathbb{E}_A[\mathrm{Ent}_C(\mathbb{E}_B\cdot)]$ cancel identically because $\mathbb{E}_B \widetilde{G} = \mathbb{E}_B G$, leaving
$$H_k - H_{k-1} \;\le\; \mathbb{E}_{A,C}\Big[\mathrm{Ent}_B(\widetilde{G}) + \mathrm{Ent}_B(G)\Big].$$
Applying Lemma 3.1 in coordinate $B = x_k$ for every fixed $(A, C)$ yields $\mathrm{Ent}_B(\widetilde{G}) + \mathrm{Ent}_B(G) \le 2\,\mathbb{E}_B[|D_k f_{k-1}|^2]$. Taking $\mathbb{E}_{A,C}$ and noting that $D_k$ commutes with the $L^2$-unitary operator $T_i^{(1)} \cdots T_i^{(k-1)}$ (both are diagonal in the Walsh basis),
$$H_k - H_{k-1} \;\le\; 2\,\mathbb{E}[|D_k f_{k-1}|^2] = 2\,\mathbb{E}[|D_k f|^2].$$
Summing over $k = 1, \dots, n$ yields $\mathrm{Ent}(|f|^2) + \mathrm{Ent}(|T_i f|^2) \le 2 \sum_{k=1}^n \mathbb{E}[|D_k f|^2] = 2\langle f, Lf \rangle$. $\square$

**Corollary 3.3 (Homogeneous Chaos Entropy Bound).**
*For every $d$-homogeneous Rademacher chaos $h : \{-1,1\}^n \to \mathbb{C}$ (i.e., $\widehat{h}(S) = 0$ for all $|S| \neq d$),*
$$\mathrm{Ent}(|h|^2) \;\le\; d\,\mathbb{E}[|h|^2].$$

*Proof.* Since $h$ is $d$-homogeneous, $T_i h = i^d h$ so $|T_i h|^2 = |h|^2$, and $\langle h, Lh \rangle = d\,\mathbb{E}[|h|^2]$. Theorem 1(a) gives $2\,\mathrm{Ent}(|h|^2) \le 2d\,\mathbb{E}[|h|^2]$. $\square$

*Remark (Relation to Weissler 1979 and Ivanisvili–Tkocz 2019).* Corollary 3.3 is the infinitesimal $p \to 2$ consequence of Weissler's complex hypercontractivity theorem $\|T_{it} f\|_{2+\epsilon} \le \|f\|_{2-\epsilon}$ ($t = (1+\epsilon)^{-1/2}$), which Ivanisvili and Tkocz (*Ark. Mat.* 57, 2019) combined with log-convexity of $L^p$ norms to obtain $\|h\|_2 \le e^{d/2}\|h\|_1$. Indeed, Corollary 3.3 immediately recovers $\|h\|_2 \le e^{d/2}\|h\|_1$ in two lines: $\psi(s) := s\ln\mathbb{E}[|h|^{1/s}]$ is convex on $(0,\infty)$ (as the perspective of the convex function $r \mapsto \ln\mathbb{E}[|h|^r]$) with $\psi'(1/2) = -\mathrm{Ent}(|h|^2) \ge -d$ when $\|h\|_2 = 1$, so $\ln\|h\|_1 = \psi(1) \ge \psi(1/2) + \frac{1}{2}\psi'(1/2) \ge -d/2$. Crucially, however, Corollary 3.3 retains strictly stronger distributional information than $\|h\|_2 \le e^{d/2}\|h\|_1$ alone, enabling the sharp jump from $1/29$ to $> 1/18$ in Theorem 2.

### 3.4. Proof of Theorem 1(b) (Sharp Entropy-to-Positive-Probability Inequality)

*Proof of Theorem 1(b).* Define $\phi : \mathbb{R} \to \mathbb{R}$ by $\phi(0) := 0$ and
$$\phi(y) := y + y^2(1 - \ln |y|) \qquad (y \neq 0).$$
Note $\phi$ is continuous on $\mathbb{R}$. We establish the sharp pointwise upper bound
$$\phi(y) \;\le\; \frac{t_0(t_0 + 1)}{2}\,\mathbf{1}_{y > 0} \qquad \text{for all } y \in \mathbb{R}. \tag{1}$$

* **Region $y \le 0$:** At $y = 0$, $\phi(0) = 0$. For $y = -s$ with $s > 0$, write $\phi(-s) = s\,\psi(s)$ where $\psi(s) := -1 + s - s\ln s$. On $(0, \infty)$, $\psi'(s) = -\ln s$, which is positive on $(0, 1)$ and negative on $(1, \infty)$. Hence $\psi(s) \le \psi(1) = 0$ for all $s > 0$, so $\phi(-s) = s\,\psi(s) \le 0$ for all $s > 0$ (with equality iff $y = -1$).
* **Region $y > 0$:** Differentiating $\phi(y) = y + y^2 - y^2\ln y$ on $(0, \infty)$ gives
  $$\phi'(y) = 1 + y - 2y\ln y, \qquad \phi''(y) = -1 - 2\ln y.$$
  On $(0, e^{-1/2})$, $\phi''(y) > 0$ and $\lim_{y \to 0^+} \phi'(y) = 1$, so $\phi'(y) > 1 > 0$ on $(0, e^{-1/2}]$. On $[e^{-1/2}, \infty)$, $\phi''(y) < 0$, so $\phi'$ is strictly decreasing from $\phi'(e^{-1/2}) = 1 + 2e^{-1/2} > 0$ to $\lim_{y \to \infty} \phi'(y) = -\infty$. Hence $\phi'(y) = 0$ (equivalently $2y\ln y = y + 1$) has a unique positive root $t_0 \in (e^{-1/2}, \infty)$, and $\phi$ attains its unique global maximum on $(0, \infty)$ at $y = t_0$. Using $t_0 \ln t_0 = \frac{t_0 + 1}{2}$,
  $$\phi(t_0) = t_0 + t_0^2 - t_0(t_0 \ln t_0) = t_0 + t_0^2 - \frac{t_0(t_0 + 1)}{2} = \frac{t_0(t_0 + 1)}{2} > 0.$$
  This proves (1).

Now let $u := e^{(\kappa - 1)/2} > 0$, so $1 + \ln u = \frac{\kappa + 1}{2}$ and $u^2 = e^{\kappa - 1}$. For every $x \in \mathbb{R}$ (including $x = 0$, where both sides equal $0$), substituting $y = x/u$ into $\phi$ gives
$$\phi(x/u) = \frac{x}{u} + \frac{1}{u^2}\!\left(x^2(1 + \ln u) - \frac{1}{2} x^2 \ln(x^2)\right) = \frac{x}{u} + \frac{1}{2 e^{\kappa - 1}}\!\left((\kappa + 1)x^2 - x^2\ln(x^2)\right).$$
Evaluating (1) at $y = X/u$ and taking expectations using $\mathbb{E}[X] = 0$, $\mathbb{E}[X^2] = 1$, and $\mathbb{E}[X^2 \ln(X^2)] \le \kappa$:
$$\frac{t_0(t_0 + 1)}{2} \Pr[X > 0] \;\ge\; \mathbb{E}[\phi(X/u)] \;\ge\; \frac{(\kappa + 1) - \kappa}{2 e^{\kappa - 1}} = \frac{1}{2 e^{\kappa - 1}},$$
and dividing by $\frac{t_0(t_0+1)}{2}$ yields $\Pr[X > 0] \ge \frac{e^{1-\kappa}}{t_0(t_0+1)}$.

*Sharpness:* For $\kappa \ge 1 - \ln t_0$, let $u = e^{(\kappa - 1)/2}$, $v = t_0 u$, $p := \frac{1}{v(u+v)} = \frac{e^{1-\kappa}}{t_0(t_0+1)}$, $q := \frac{1}{u(u+v)} = \frac{e^{1-\kappa}}{t_0+1}$. Then $p + q = \frac{1}{uv} = \frac{e^{1-\kappa}}{t_0} \le 1$, so the 3-point distribution assigning probability $p$ to $+v$, $q$ to $-u$, and $1 - p - q \ge 0$ to $0$ is well-defined and satisfies:
* $\mathbb{E}[X] = pv - qu = \frac{1}{u+v} - \frac{1}{u+v} = 0$,
* $\mathbb{E}[X^2] = pv^2 + qu^2 = \frac{v + u}{u+v} = 1$,
* $\mathrm{Ent}(X^2) = \frac{v}{u+v}\cdot 2\ln v + \frac{u}{u+v}\cdot 2\ln u = 2\ln u + \frac{2t_0 \ln t_0}{t_0 + 1} = (\kappa - 1) + 1 = \kappa$,
* $\Pr[X > 0] = p = \frac{e^{1-\kappa}}{t_0(t_0+1)}$. $\square$

---

## 4. Proof of Theorem 2 and the Hypercontractive Barrier

### 4.1. Exact Rational Numerical Bounds

**Lemma 4.1 (Exact Rational Certificates for $t_0$ and $e$).**
*Let $t_0 > 0$ be the unique root of $2t \ln t = t + 1$. Then:*
1. *$2.09349 < t_0 < 2.09350$ (in particular $t_0 < \frac{21}{10}$),*
2. *$2.718281 < e < 2.718282$ (in particular $e < \frac{68}{25}$),*
3. *$\frac{1}{e \, t_0(t_0 + 1)} > \frac{2500}{44268} > \frac{1}{18}$, and more sharply $\frac{1}{e \, t_0(t_0 + 1)} > \frac{56804}{1000000} > 0.056804$.*

*Proof.* For any $s \in (0, 1)$, $\ln\frac{1+s}{1-s} = 2\sum_{m=0}^\infty \frac{s^{2m+1}}{2m+1}$, so for every $M \ge 0$,
$$2\sum_{m=0}^M \frac{s^{2m+1}}{2m+1} \;<\; \ln\frac{1+s}{1-s} \;<\; 2\sum_{m=0}^M \frac{s^{2m+1}}{2m+1} + \frac{2\, s^{2M+3}}{(2M+3)(1 - s^2)}.$$
For the clean textbook bound $t_0 < \frac{21}{10}$: putting $\frac{1+s}{1-s} = \frac{21}{10}$ gives $s = \frac{11}{31}$, and already with $M = 1$:
$$\ln\!\left(\frac{21}{10}\right) > 2\left(\frac{11}{31} + \frac{11^3}{3\cdot 31^3}\right) = \frac{66088}{89373} > \frac{31}{42},$$
since $66088 \cdot 42 = 2{,}775{,}696 > 2{,}770{,}563 = 31 \cdot 89373$. Thus $2(\frac{21}{10})\ln(\frac{21}{10}) > \frac{31}{10} = \frac{21}{10} + 1$, so $\phi'(\frac{21}{10}) < 0$. Since $\phi'$ is strictly decreasing on $[e^{-1/2}, \infty)$ with unique zero $t_0$, we obtain $t_0 < \frac{21}{10}$.
Similarly, $e = \sum_{m=0}^\infty \frac{1}{m!} < \sum_{m=0}^6 \frac{1}{m!} + \frac{1}{6\cdot 6!} = \frac{11743}{4320} < \frac{68}{25}$, whence
$$e \, t_0(t_0 + 1) \;<\; \frac{68}{25}\cdot\frac{21}{10}\cdot\frac{31}{10} = \frac{44268}{2500} \;<\; 18 \implies \frac{1}{e \, t_0(t_0 + 1)} \;>\; \frac{2500}{44268} \;>\; \frac{1}{18}.$$
Evaluating the same rational series at $t = \frac{209349}{100000}$ and $t = \frac{209350}{100000}$ (with $M = 12$) and $e$ (with $12$ factorial terms) certifies $2.09349 < t_0 < 2.09350$, $2.718281 < e < 2.718282$, and $e \, t_0(t_0 + 1) < \frac{1000000}{56804}$ (verified in exact `Fraction` arithmetic by `verify.py` Suite 2). $\square$

### 4.2. Proof of Theorem 2(a)–(b) (Degree-2 Positivity & Density $< 17/18$)

*Proof of Theorem 2(a)–(b).* Let $f : \{-1,1\}^n \to \mathbb{R}$ be any nonzero degree-$2$ polynomial with $\mathbb{E}[f] = 0$. Rescaling by $\|f\|_2^{-1} > 0$, assume $\mathbb{E}[f^2] = 1$. Write $f(x) = f^{=1}(x) + f^{=2}(x)$, where $f^{=d}(x) = \sum_{|S|=d} \widehat{f}(S)\chi_S(x)$. Introduce a fresh independent Rademacher coordinate $x_0 \in \{-1,1\}$ and define $h : \{-1,1\}^{n+1} \to \mathbb{R}$ by
$$h(x_0, x) := x_0 f^{=1}(x) + f^{=2}(x).$$
Then $h$ is a $2$-homogeneous Rademacher chaos on $\{-1,1\}^{n+1}$. Moreover, $h(+1, x) = f(x)$ and $h(-1, x) = -f^{=1}(x) + f^{=2}(x) = f(-x)$. Because $x \mapsto -x$ is a measure-preserving bijection of $(\{-1,1\}^n, U_n)$, $h(x_0, x)$ and $f(x)$ are **identically distributed**. Consequently, $\mathbb{E}[h^2] = \mathbb{E}[f^2] = 1$ and $\mathrm{Ent}(f^2) = \mathrm{Ent}(h^2)$.

By Corollary 3.3 with $d = 2$,
$$\mathrm{Ent}(f^2) = \mathrm{Ent}(h^2) \;\le\; 2\,\mathbb{E}[h^2] = 2.$$
Applying Theorem 1(b) with $\kappa = 2$ and Lemma 4.1 gives
$$\Pr_{x \sim U_n}[f(x) > 0] \;\ge\; \frac{1}{e \, t_0(t_0 + 1)} \;>\; \frac{56804}{1000000} \;>\; \frac{1}{18},$$
proving Theorem 2(a).

For Theorem 2(b), let $X \subseteq \{-1,1\}^n$ be any subset that does not support a balanced pairwise independent distribution. By Lemma 2.1, there exists a nonzero mean-$0$ degree-$2$ polynomial $f : \{-1,1\}^n \to \mathbb{R}$ such that $f(x) < 0$ for all $x \in X$. Therefore $X \subseteq \{x \in \{-1,1\}^n : f(x) \le 0\}$, so
$$1 - \frac{|X|}{2^n} = \frac{|X^c|}{2^n} \;\ge\; \Pr_{x \sim U_n}[f(x) > 0] \;\ge\; \frac{1}{e \, t_0(t_0 + 1)} \;>\; \frac{1}{18},$$
which yields $|X|/2^n \le 1 - \frac{1}{e\,t_0(t_0+1)} < \frac{17}{18}$. Contrapositively, every subset $X \subseteq \{-1,1\}^n$ with $|X| \ge \frac{17}{18}\cdot 2^n$ (indeed, $|X| > (1 - (e t_0(t_0+1))^{-1}) 2^n$) supports a balanced pairwise independent distribution. By the theorem of Austrin and Mossel (2009), any $t$-ary Boolean predicate whose accepting set supports a balanced pairwise independent distribution is hereditarily approximation resistant assuming the UGC. $\square$

### 4.3. Proof of Theorem 2(c) (General Degree $k$ and Arbitrary Finite Product Spaces)

**Lemma 4.2 (Self-Contained 1-Coordinate Log-Sobolev Inequality on Arbitrary Finite Spaces).**
*Let $(\Omega, \mu)$ be a finite probability space with $\alpha := \min_{\omega \in \Omega} \mu(\omega) \in (0, 1/2]$. Then for every function $g : \Omega \to \mathbb{R}$,*
$$\mathrm{Ent}_\mu(g^2) \;\le\; \kappa_\alpha \, \mathrm{Var}_\mu(g), \qquad \kappa_\alpha := \max\!\left(\frac{4}{3}\ln\frac{1}{\alpha},\; 2 + 2\ln 2 + \ln\frac{1}{\alpha}\right).$$

*Proof.* Since $\mathrm{Ent}_\mu(g^2) = \mathrm{Ent}_\mu(|g|^2)$ and $\mathrm{Var}_\mu(|g|) = \mathbb{E}[g^2] - (\mathbb{E}[|g|])^2 \le \mathbb{E}[g^2] - (\mathbb{E}[g])^2 = \mathrm{Var}_\mu(g)$, we may replace $g$ by $|g| \ge 0$. If $\mathbb{E}[g^2] = 0$, both sides vanish; by degree-$2$ homogeneity assume $\mathbb{E}[g^2] = 1$. Then $\alpha g(\omega)^2 \le \mathbb{E}[g^2] = 1$, so $g(\omega) \le \alpha^{-1/2}$ for all $\omega \in \Omega$. Set $\bar{g} := \mathbb{E}[g] \in [0, 1]$, so $\mathrm{Var}_\mu(g) = 1 - \bar{g}^2$.

* **Case 1 ($\bar{g} \le 1/2$):** Then $\mathrm{Var}_\mu(g) = 1 - \bar{g}^2 \ge 3/4$, while $\mathrm{Ent}_\mu(g^2) = \mathbb{E}[g^2 \ln(g^2)] \le \mathbb{E}[g^2] \ln(1/\alpha) = \ln(1/\alpha) \le \frac{4}{3}\ln(1/\alpha)\,\mathrm{Var}_\mu(g)$.
* **Case 2 ($\bar{g} > 1/2$):** Define $u(\omega) := g(\omega)/\bar{g} \in [0, M]$, where $M := 2\alpha^{-1/2} \ge 2\sqrt{2} > 1$. Observe that
  $$\mathrm{Ent}_\mu(g^2) - \mathbb{E}\!\left[g^2\ln\frac{g^2}{\bar{g}^2} - g^2 + \bar{g}^2\right] = 1 - \bar{g}^2 + \ln(\bar{g}^2) \;\le\; 0,$$
  since $\ln t \le t - 1$ for all $t > 0$ (applied at $t = \bar{g}^2$). Hence
  $$\mathrm{Ent}_\mu(g^2) \;\le\; \bar{g}^2\,\mathbb{E}\big[\Phi(u)\big], \qquad \Phi(u) := u^2 \ln(u^2) - u^2 + 1.$$
  We claim that $\Phi(u) \le (2 + 2\ln M)(u - 1)^2$ for all $u \in [0, M]$:
  - On $[0, 1]$: let $h(u) := \Phi(u) - 2(u-1)^2$. Then $h(0) = -1$, $h(1) = 0$, $h'(u) = 4u\ln u - 4u + 4$, $h'(1) = 0$, and $h''(u) = 4\ln u < 0$ on $(0, 1)$. Thus $h'(u) > 0$ on $(0, 1)$, so $h(u) \le h(1) = 0$ on $[0, 1]$, giving $\Phi(u) \le 2(u-1)^2 < (2 + 2\ln M)(u-1)^2$.
  - On $[1, M]$: let $k(u) := (2 + 2\ln M)(u-1)^2 - \Phi(u)$. Then $k(1) = 0$, $k'(u) = 2(2 + 2\ln M)(u-1) - 4u\ln u$ satisfies $k'(1) = 0$, and $k''(u) = 4\ln(M/u) \ge 0$ for all $u \in [1, M]$. Hence $k(u) \ge 0$ on $[1, M]$.

  Taking expectations and using $\bar{g}^2\,\mathbb{E}[(u - 1)^2] = \mathrm{Var}_\mu(g)$ and $2 + 2\ln M = 2 + 2\ln 2 + \ln(1/\alpha)$ gives $\mathrm{Ent}_\mu(g^2) \le (2 + 2\ln 2 + \ln(1/\alpha))\,\mathrm{Var}_\mu(g)$. $\square$

*(Remark: Diaconis and Saloff-Coste, *Ann. Appl. Probab.* 6(3), 1996, Theorem A.1, give the exact sharp constant $\frac{\ln((1-\alpha)/\alpha)}{1-2\alpha}$; Lemma 4.2 gives the same $\Theta(\ln(1/\alpha))$ scaling with a self-contained 10-line proof.)*

*Proof of Theorem 2(c).*
1. On $(\{-1,1\}^n, U_n)$: For any $k$-homogeneous chaos $h$ with $\mathbb{E}[h^2]=1$, Corollary 3.3 gives $\mathrm{Ent}(h^2) \le k$, so Theorem 1(b) gives $\Pr[h > 0] \ge \frac{e^{1-k}}{t_0(t_0+1)}$. For an arbitrary nonzero mean-$0$ degree-$k$ polynomial $f$ with $\mathbb{E}[f^2]=1$, Theorem 1(a) (dropping $\mathrm{Ent}(|T_i f|^2) \ge 0$) yields the real Log-Sobolev inequality $\mathrm{Ent}(f^2) \le 2\langle f, Lf \rangle = 2\sum_{1\le |S|\le k} |S|\widehat{f}(S)^2 \le 2k$, so Theorem 1(b) yields $\Pr[f > 0] \ge \frac{e^{1-2k}}{t_0(t_0+1)}$.
2. On a general finite product space $(\Omega^n, \mu^{\otimes n})$: Let $f : \Omega^n \to \mathbb{R}$ have $\deg(f) \le k$, $\mathbb{E}[f] = 0$, and $\mathbb{E}[f^2] = 1$. Iterating Lemma 3.2(3) across the $n$ coordinates gives subadditivity of entropy:
   $$\mathrm{Ent}_{\mu^{\otimes n}}(f^2) \;\le\; \sum_{j=1}^n \mathbb{E}\big[\mathrm{Ent}_j(f^2)\big],$$
   where $\mathrm{Ent}_j$ denotes entropy in coordinate $x_j$ with all other coordinates held fixed. Applying Lemma 4.2 in each coordinate $j$ gives
   $$\mathrm{Ent}_{\mu^{\otimes n}}(f^2) \;\le\; \kappa_\alpha \sum_{j=1}^n \mathbb{E}\big[\mathrm{Var}_j(f)\big].$$
   Expanding $f = \sum_{\sigma \in \mathcal{I}_k} \widehat{f}(\sigma)\phi_\sigma$, for fixed $x_{\neq j}$ the terms with $\sigma_j = 0$ are constant in $x_j$ while the terms with $\sigma_j \neq 0$ have mean $0$ in $x_j$ and are pairwise orthogonal in $L^2(\Omega^n, \mu^{\otimes n})$, so $\mathbb{E}[\mathrm{Var}_j(f)] = \sum_{\sigma \in \mathcal{I}_k : \sigma_j \neq 0} \widehat{f}(\sigma)^2$. Summing over $j = 1, \dots, n$ yields
   $$\sum_{j=1}^n \mathbb{E}\big[\mathrm{Var}_j(f)\big] = \sum_{\sigma \in \mathcal{I}_k} |\sigma|\,\widehat{f}(\sigma)^2 \;\le\; k \sum_{\sigma \in \mathcal{I}_k} \widehat{f}(\sigma)^2 = k.$$
   Thus $\mathrm{Ent}_{\mu^{\otimes n}}(f^2) \le k\kappa_\alpha$, and Theorem 1(b) gives $\Pr[f > 0] \ge \frac{e^{1 - k\kappa_\alpha}}{t_0(t_0+1)}$. $\square$

### 4.4. The Hypercontractive Barrier at $\frac{1}{e\,t_0(t_0+1)}$

**Proposition 4.3 (Barrier for $L^p$-Norm and Fourth-Moment Methods).**
*The 3-point extremal distribution $X$ of Theorem 1(b) at $\kappa = 2$ (supported on $\{-\sqrt{e},\, 0,\, t_0\sqrt{e}\}$ with $\Pr[X > 0] = \frac{1}{e\,t_0(t_0+1)}$) simultaneously satisfies:*
1. *$\mathbb{E}[X] = 0$, $\mathbb{E}[X^2] = 1$, and $\mathrm{Ent}(X^2) = 2$;*
2. *$\|X\|_2 / \|X\|_p \le e^{2/p - 1}$ for every $p \in (0, 2]$ (matching the full low-moment family of Ivanisvili–Tkocz 2019 for degree-$2$ chaoses);*
3. *$\mathbb{E}[X^4] = e(t_0^2 - t_0 + 1) < 9 < 15$ (strictly inside Austrin–Håstad's tight fourth-moment bound $\mathbb{E}[f^4] \le 15$). Moreover, $\mathbb{E}[|X|^q]^{1/q} \le q - 1$ for all $q > 2$.*

*Proof.* Item (1) was verified in Theorem 1(b). For (2), let $\psi(s) := s\ln\mathbb{E}[|X|^{1/s}]$ on $(0,\infty)$, which is convex by Hölder's inequality and satisfies $\psi(1/2) = 0$ and $\psi'(1/2) = -\mathrm{Ent}(X^2) = -2$. By convexity, $\psi(s) \ge -2(s - 1/2)$ for all $s \ge 1/2$, which for $p = 1/s \in (0, 2]$ reads $\ln\|X\|_p \ge -(2/p - 1)$, i.e., $\|X\|_2/\|X\|_p \le e^{2/p - 1}$.
For (3), $\mathbb{E}[X^4] = p v^4 + q u^4 = \frac{v^3 + u^3}{u+v} = u^2(t_0^2 - t_0 + 1) = e(t_0^2 - t_0 + 1)$. Using $t_0 < \frac{20935}{10000}$ and $e < \frac{271829}{100000}$ from Lemma 4.1 (and monotonicity of $t^2 - t + 1$ on $t > 1/2$), we obtain $\mathbb{E}[X^4] < 8.9415 < 9 < 15$.

Finally, we verify $\|X\|_q \le q - 1$ for every $q > 2$:
* *Case $q \in (2, 4]$:* Writing $q = 2(1-\theta) + 4\theta$ with $\theta = \frac{q-2}{2} \in (0, 1]$, Hölder's inequality yields $\mathbb{E}[|X|^q] \le (\mathbb{E}[X^2])^{1-\theta}(\mathbb{E}[X^4])^\theta < 9^{(q-2)/2}$, so $\ln\|X\|_q < \frac{q-2}{2q}\ln 9 = \frac{q-2}{q}\ln 3$. Because $x \mapsto \frac{\ln(1+x)}{x}$ is strictly decreasing on $(0, \infty)$ (as $\ln(1+x)$ is strictly concave with $\ln 1 = 0$), for $x = q - 2 \in (0, 2]$ we have $\frac{\ln(q-1)}{q-2} \ge \frac{\ln 3}{2} > \frac{\ln 3}{q}$, hence $\ln\|X\|_q < \ln(q-1)$.
* *Case $q \in (4, 5]$:* Using $|X| \le \|X\|_\infty = t_0\sqrt{e} < \frac{21}{10}\cdot\frac{165}{100} = \frac{3465}{1000}$ (since $e < \frac{68}{25} = 2.72 < 2.7225 = (1.65)^2$) and $\mathbb{E}[X^4] < 9$, we have $\mathbb{E}[|X|^q] \le \mathbb{E}[X^4]\|X\|_\infty^{q-4} < 9 \cdot (\frac{3465}{1000})^{q-4}$. Since $9 < (\frac{3465}{1000})^4$, the function $q \mapsto 9^{1/q}(\frac{3465}{1000})^{1 - 4/q}$ is increasing on $(4, 5]$, so $\|X\|_q < (9 \cdot \frac{3465}{1000})^{1/5} = (\frac{31185}{1000})^{1/5} < 32^{1/5} = 2 < 3 < q - 1$.
* *Case $q > 5$:* $\|X\|_q \le \|X\|_\infty = t_0\sqrt{e} < \frac{3465}{1000} < 4 < q - 1$. $\square$

---

## 5. Proof of Theorem 3 (Settling Austrin–Håstad's §6 & §9 Conjecture for All $k \ge 1$)

### 5.1. VC-Dimension of Homogeneous Halfspaces and Sauer–Shelah

**Lemma 5.1 (VC-Dimension of Homogeneous Halfspaces Without General Position).**
*For any $D \ge 1$, let $\mathcal{H}_D := \{y \mapsto \mathbf{1}_{\langle v, y \rangle > 0} : v \in \mathbb{R}^D\}$. Then $\mathcal{H}_D$ cannot shatter any $(D + 1)$-tuple $(u_1, \dots, u_{D+1}) \in (\mathbb{R}^D)^{D+1}$ (even if points repeat or lie in lower-dimensional subspaces).*

*Proof.* Given any $u_1, \dots, u_{D+1} \in \mathbb{R}^D$, linear dependence in $\mathbb{R}^D$ provides scalars $\alpha_1, \dots, \alpha_{D+1} \in \mathbb{R}$, not all zero, such that $\sum_{j=1}^{D+1} \alpha_j u_j = 0$. Partition $[D+1] = I_+ \sqcup I_- \sqcup I_0$ according to $\alpha_j > 0$, $\alpha_j < 0$, or $\alpha_j = 0$. By negating $\alpha$ if necessary, we may assume $I_+ \neq \emptyset$. Then for every $v \in \mathbb{R}^D$,
$$\sum_{j \in I_+} \alpha_j \langle v, u_j \rangle = \sum_{j \in I_-} (-\alpha_j) \langle v, u_j \rangle.$$
If there existed $v \in \mathbb{R}^D$ realizing the binary pattern $b_j = 1$ for $j \in I_+$ and $b_j = 0$ for $j \in I_-$, we would have $\langle v, u_j \rangle > 0$ for all $j \in I_+$ (so the left-hand side is strictly positive, since $I_+ \neq \emptyset$ and $\alpha_j > 0$) and $\langle v, u_j \rangle \le 0$ for all $j \in I_-$ (so the right-hand side is $\le 0$, including when $I_- = \emptyset$), a contradiction. Hence the pattern $\mathbf{1}_{I_+}$ is unrealizable. $\square$

**Lemma 5.2 (Sauer–Shelah Growth Function Bound).**
*Let $\mathcal{F} \subseteq \{0, 1\}^U$ be a family of Boolean functions that shatters no subset of size $D + 1$ ($D \ge 1$). Then for every integer $M \ge D$ and every tuple $(z_1, \dots, z_M) \in U^M$ (allowing repetitions), the number of distinct binary patterns $\Pi_{\mathcal{F}}(z_1, \dots, z_M) := |\{(h(z_1), \dots, h(z_M)) : h \in \mathcal{F}\}|$ satisfies*
$$\Pi_{\mathcal{F}}(z_1, \dots, z_M) \;\le\; \sum_{j=0}^D \binom{M}{j} \;\le\; \left(\frac{e M}{D}\right)^D.$$

*Proof.* Let $S = \{w_1, \dots, w_L\}$ be the set of distinct elements in $\{z_1, \dots, z_M\}$ ($L \le M$). Any pattern on $(z_1, \dots, z_M)$ is uniquely determined by its restriction to $S$, so $\Pi_{\mathcal{F}}(z_1, \dots, z_M) = |\mathcal{F}|_S|$. We prove by induction on $L + d$ that any family $\mathcal{G} \subseteq \{0,1\}^L$ shattering no $(d+1)$-subset ($d \ge 0$) satisfies $|\mathcal{G}| \le \sum_{j=0}^d \binom{L}{j}$:
* For $d = 0$, no $1$-element set is shattered, so $|\mathcal{G}| \le 1 = \binom{L}{0}$; for $L = 0$, $|\mathcal{G}| \le 1 = \sum_{j=0}^d \binom{0}{j}$.
* For $L \ge 1$ and $d \ge 1$, split $\mathcal{G}$ on coordinate $w_L$ into $\mathcal{G}_0 := \{g|_{[L-1]} : g \in \mathcal{G},\, g(w_L) = 0\}$ and $\mathcal{G}_1 := \{g|_{[L-1]} : g \in \mathcal{G},\, g(w_L) = 1\}$. Then $|\mathcal{G}| = |\mathcal{G}_0| + |\mathcal{G}_1| = |\mathcal{G}_0 \cup \mathcal{G}_1| + |\mathcal{G}_0 \cap \mathcal{G}_1|$. Notice $\mathcal{G}_0 \cup \mathcal{G}_1$ shatters no $(d+1)$-subset of $[L-1]$ (as it embeds in $\mathcal{G}$), while $\mathcal{G}_0 \cap \mathcal{G}_1$ shatters no $d$-subset of $[L-1]$ (any shattered $d$-subset $T \subseteq [L-1]$ would give a shattered $(d+1)$-subset $T \cup \{w_L\}$ of $\mathcal{G}$). By induction,
  $$|\mathcal{G}| \;\le\; \sum_{j=0}^d \binom{L-1}{j} + \sum_{j=0}^{d-1} \binom{L-1}{j} = \sum_{j=0}^d \binom{L}{j}.$$

Since $L \le M$, $\sum_{j=0}^D \binom{L}{j} \le \sum_{j=0}^D \binom{M}{j}$. Finally, for $M \ge D \ge 1$, since $\frac{D}{M} \le 1$,
$$\left(\frac{D}{M}\right)^D \sum_{j=0}^D \binom{M}{j} \;\le\; \sum_{j=0}^D \binom{M}{j} \left(\frac{D}{M}\right)^j \;\le\; \sum_{j=0}^M \binom{M}{j} \left(\frac{D}{M}\right)^j = \left(1 + \frac{D}{M}\right)^M \;\le\; e^D,$$
yielding $\sum_{j=0}^D \binom{M}{j} \le \left(\frac{e M}{D}\right)^D$. $\square$

### 5.2. Proof of Theorem 3 (Unequal-Size VC Symmetrization)

*Proof of Theorem 3.* Fix $(\Omega, \mu)$, $1 \le k \le n$, $D = D_{q,k}(n)$, and $p = p_{k,\alpha} \in (0, 1/2]$ from Theorem 2(a)/(c) (note that for $k = 2$ on $(\{-1,1\}^n, U_n)$, we may take $p = p_2 = \frac{1}{e\,t_0(t_0+1)} > \frac{1}{18}$; for general $k$ on $(\{-1,1\}^n, U_n)$, $p = p_k = \frac{e^{1-2k}}{t_0(t_0+1)}$; and on general $(\Omega^n, \mu^{\otimes n})$, $p = p_{k,\alpha} = \frac{e^{1-k\kappa_\alpha}}{t_0(t_0+1)}$).

Let $X_1, \dots, X_m \stackrel{\text{i.i.d.}}{\sim} \mu^{\otimes n}$, and set $Y_i := \Phi(X_i) \in \mathbb{R}^D$. By Lemma 2.1, the event that $\{X_1, \dots, X_m\}$ fails to support a $\mu$-$k$-wise independent distribution is contained in
$$E := \left\{ \exists\, v \in \mathbb{R}^D \setminus \{0\} \;:\; \sum_{i=1}^m h_v(Y_i) = 0 \right\}, \qquad h_v(y) := \mathbf{1}_{\langle v, y \rangle > 0}.$$
By Theorem 2, every $v \in \mathbb{R}^D \setminus \{0\}$ satisfies $q_v := \Pr[h_v(Y_1) = 1] = \Pr[f_v(X_1) > 0] \ge p$.

**Step 1 (Unequal-size double-sampling symmetrization).** Fix parameters $\lambda := 4$ and $\theta := \frac{3}{4}$, let $m' := \lambda m = 4m$, $M := m + m' = 5m$, and $r := \lceil \theta p m' \rceil = \lceil 3 p m \rceil$. Assume $m \ge \max(D,\, 8/p)$. Let $X'_1, \dots, X'_{m'} \stackrel{\text{i.i.d.}}{\sim} \mu^{\otimes n}$ be an independent ghost sample, and set $Y'_j := \Phi(X'_j)$. Define
$$E' := \left\{ \exists\, v \in \mathbb{R}^D \setminus \{0\} \;:\; \sum_{i=1}^m h_v(Y_i) = 0 \;\text{ and }\; \sum_{j=1}^{m'} h_v(Y'_j) \ge r \right\}.$$
Condition on any outcome $(X_1, \dots, X_m) \in E$. Since $\Omega^n$ is finite, we may fix a deterministic witness $v^* = v^*(X_1, \dots, X_m) \in \mathbb{R}^D \setminus \{0\}$ such that $\sum_{i=1}^m h_{v^*}(Y_i) = 0$. Given $(X_1, \dots, X_m)$, the random variable $W := \sum_{j=1}^{m'} h_{v^*}(Y'_j)$ is distributed as $\mathrm{Binomial}(m', q_{v^*})$ with $q_{v^*} \ge p$. Since $W$ is an integer, $W < r \iff W < \theta p m'$. Moreover, $\mathbb{E}[W] - \theta p m' = (q_{v^*} - \theta p)m' \ge (1 - \theta) q_{v^*} m' = \frac{1}{4} q_{v^*} m'$, so by Chebyshev's inequality,
$$\Pr[W < r \mid X_1, \dots, X_m] \;\le\; \frac{\mathrm{Var}(W)}{((1-\theta) q_{v^*} m')^2} = \frac{m' q_{v^*}(1 - q_{v^*})}{\frac{1}{16} q_{v^*}^2 (m')^2} \;<\; \frac{16}{p m'} = \frac{4}{p m} \;\le\; \frac{1}{2},$$
using $m \ge 8/p$. Therefore $\Pr[E' \mid X_1, \dots, X_m] \ge \frac{1}{2}$ for every $(X_1, \dots, X_m) \in E$. Taking expectations over $(X_1, \dots, X_m)$ gives
$$\Pr[E] \;\le\; 2\,\Pr[E'].$$

**Step 2 (Random-subset conditioning and Sauer–Shelah).** Let $Z = (Z_1, \dots, Z_M) := (Y_1, \dots, Y_m, Y'_1, \dots, Y'_{m'})$, and let $I \subset [M]$ be a uniformly random $m$-element subset independent of $Z$. Since $Z_1, \dots, Z_M$ are i.i.d., the pair $((Z_i)_{i \in I}, (Z_j)_{j \notin I})$ has the exact same joint distribution as $((Y_i)_{i=1}^m, (Y'_j)_{j=1}^{m'})$, so
$$\Pr[E'] = \mathbb{E}_Z\!\left[\Pr_I\!\left[\exists\, v \in \mathbb{R}^D \setminus \{0\} \;:\; \sum_{i \in I} h_v(Z_i) = 0 \;\text{ and }\; \sum_{j \notin I} h_v(Z_j) \ge r\right]\right].$$
Condition on any fixed realization $Z = (z_1, \dots, z_M) \in (\mathbb{R}^D)^M$. By Lemmas 5.1 and 5.2 (since $M = 5m \ge D$), the set of binary patterns $\mathcal{B}(z) := \{(h_v(z_1), \dots, h_v(z_M)) : v \in \mathbb{R}^D \setminus \{0\}\}$ satisfies $|\mathcal{B}(z)| \le \left(\frac{e M}{D}\right)^D = \left(\frac{5 e m}{D}\right)^D$.

For any fixed pattern $b = (b_1, \dots, b_M) \in \mathcal{B}(z)$, let $R := \sum_{t=1}^M b_t$. If $R < r$, the event $\{\sum_{i \in I} b_i = 0 \text{ and } \sum_{j \notin I} b_j \ge r\}$ is impossible (probability $0$). If $R \ge r$, the event requires $I$ to be disjoint from the $R$-element support of $b$. If $M - R < m$ this has probability $0$; otherwise its probability over the uniform $m$-subset $I \subset [M]$ is
$$\frac{\binom{M - R}{m}}{\binom{M}{m}} = \prod_{\ell=0}^{R-1} \frac{M - m - \ell}{M - \ell} \;\le\; \left(\frac{M - m}{M}\right)^R = \left(\frac{4}{5}\right)^R \;\le\; \left(\frac{4}{5}\right)^r \;\le\; \left(\frac{4}{5}\right)^{3 p m}.$$
Notice that $3 \ln\!\left(\frac{5}{4}\right) > \frac{2}{3}$: indeed, $3\ln(5/4) > 2/3 \iff (5/4)^9 > e^2$, which follows from Lemma 4.1 ($e < 68/25$) via the exact integer inequality
$$5^9 \cdot 25^2 = 1{,}220{,}703{,}125 \;>\; 1{,}212{,}153{,}856 = 4^9 \cdot 68^2.$$
Applying the union bound over $b \in \mathcal{B}(z)$ and averaging over $Z$, we obtain for all $m \ge \max(D, 8/p)$:
$$\Pr[E] \;\le\; 2\,\Pr[E'] \;\le\; 2\left(\frac{5 e m}{D}\right)^D \left(\frac{4}{5}\right)^{3 p m} \;\le\; 2 \exp\!\left(D \ln\!\left(\frac{5 e m}{D}\right) - \frac{2}{3} p m\right). \tag{2}$$

**Step 3 (Explicit sample size $m$ and specialization).** Set $C_0 := \frac{4}{p}\ln\!\left(\frac{60}{p}\right)$ and suppose $m \ge \lceil C_0 D \rceil$. Since $p \in (0, 1/2]$, we have $\ln(60/p) \ge \ln(120) > 4.78$, so $C_0 > \frac{19}{p} > \max(1, 8/p)$ and $m \ge \max(D, 8/p)$. Write $m = C D$ with $C \ge C_0$. The function $\varphi(x) := \frac{2}{3} p x - \ln(5 e x)$ has derivative $\varphi'(x) = \frac{2}{3} p - \frac{1}{x} > 0$ for all $x > \frac{3}{2p}$; since $C \ge C_0 > \frac{19}{p} > \frac{3}{2p}$, we have $\varphi(C) \ge \varphi(C_0)$. Now bound $\varphi(C_0)$:
$$\ln(5 e C_0) = \ln\!\left(\frac{20 e}{60}\right) + \ln\!\left(\frac{60}{p}\right) + \ln\ln\!\left(\frac{60}{p}\right).$$
Since $\frac{20 e}{60} = \frac{e}{3} < 1$, the first term is negative. Moreover, for all $x > 0$, $e^{x/2} \ge 1 + \frac{x}{2} + \frac{x^2}{8} > x$ (as $1 - \frac{x}{2} + \frac{x^2}{8} = \frac{1}{8}(x - 2)^2 + \frac{1}{2} > 0$), so $\ln x < \frac{x}{2}$. Applying this to $x = \ln(60/p)$ gives $\ln(5 e C_0) < \frac{3}{2}\ln(60/p)$, and therefore
$$\varphi(C) \;\ge\; \varphi(C_0) \;>\; \frac{8}{3}\ln\!\left(\frac{60}{p}\right) - \frac{3}{2}\ln\!\left(\frac{60}{p}\right) = \frac{7}{6}\ln\!\left(\frac{60}{p}\right) \;>\; \ln\!\left(\frac{60}{p}\right).$$
Substituting into (2) yields
$$\Pr[E] \;\le\; 2 \exp\!\left(-D \ln\!\left(\frac{60}{p}\right)\right) = 2\left(\frac{p}{60}\right)^D.$$

**Specialization 1 (Binary uniform $(1630\, n)^k$ bound for all $1 \le k \le n$):**
Here $D = \sum_{j=1}^k \binom{n}{j} \le \left(\frac{e n}{k}\right)^k$ (since $(k/n)^k \sum_{j=1}^k \binom{n}{j} \le (1 + k/n)^n \le e^k$) and $p = p_k = \frac{e^{1-2k}}{t_0(t_0+1)}$. By Lemma 4.1 ($t_0 < 21/10$, $e > 27/10$),
$$\frac{1}{p_k} = t_0(t_0+1) e^{2k-1} \;<\; \frac{651}{100}\cdot\frac{10}{27}\,e^{2k} = \frac{217}{90}\,e^{2k} \;<\; \frac{5}{2}\,e^{2k}.$$
Hence $\frac{4}{p_k} < 10 e^{2k}$ and $\frac{60}{p_k} < 150 e^{2k} < e^{6 + 2k} \le e^{8k}$ (since $e^6 > (2.7)^6 > 387 > 150$ and $k \ge 1$), so $\ln(60/p_k) < 8k$ and $C_0 < 80 k e^{2k}$. Multiplying by $D \le (en/k)^k$:
$$\left\lceil C_0 D \right\rceil \;\le\; C_0 D + 1 \;<\; 80 k e^{2k}\left(\frac{e n}{k}\right)^k + 1 = \frac{80 k}{k^k}(e^3 n)^k + 1 \;\le\; 80 (e^3 n)^k + 1 \;\le\; 81 (e^3 n)^k \;\le\; (81 e^3 n)^k \;<\; (1630\, n)^k,$$
since $k / k^k \le 1$ for all $k \ge 1$ and $81 e^3 < 81 \cdot (11743/4320)^3 < 1627 < 1630$ (by Lemma 4.1).

**Specialization 2 (Pairwise independence $k = 2$ with $m = 125\, n(n+1)$):**
For $k = 2$, $D = \frac{n(n+1)}{2}$ and $p_2 > \frac{1}{18}$. Setting $m = 250 D = 125 n(n+1)$ gives $m \ge 250 > 144 > 8/p_2$ and $m \ge D$, and in (2):
$$\frac{2}{3} p_2 \cdot 250 - \ln(5 e \cdot 250) \;>\; \frac{500}{54} - \ln(3400) \;>\; 9.259 - 8.132 \;>\; 1,$$
(verified strictly in exact rational arithmetic in `verify.py` Suite 3), yielding $\Pr[E] \le 2 \exp(-D) = 2 \exp(-n(n+1)/2)$.

**Without-replacement uniform subsets:** Under the uniform measure $\mu = U_\Omega$, let $S_{\mathrm{wo}}$ be a uniformly random $m$-element subset of $\Omega^n$ ($m \le q^n$). Couple $S_{\mathrm{wo}}$ with i.i.d. uniform draws $X_1, \dots, X_m \sim U_\Omega^{\otimes n}$ by setting $S_{\mathrm{with}} := \{X_1, \dots, X_m\}$ (of size $\le m$) and adding $m - |S_{\mathrm{with}}|$ elements chosen uniformly without replacement from $\Omega^n \setminus S_{\mathrm{with}}$. By symmetry of $\Omega^n$, the resulting $m$-set has the exact law of $S_{\mathrm{wo}}$, and $S_{\mathrm{with}} \subseteq S_{\mathrm{wo}}$. Since supporting a $k$-wise independent distribution is monotone under supersets, $\Pr[S_{\mathrm{wo}} \text{ fails}] \le \Pr[S_{\mathrm{with}} \text{ fails}] \le 2(p/60)^D$. $\square$

---

## 6. Proof of Theorem 4 (Elementary Quadratic Lifting & Explicit $c^*_2 > 209/256$)

### 6.1. Proof of Theorem 4(a) (General Elementary Quadratic Lifting)

*Proof of Theorem 4(a).* Let $X \subseteq \{-1,1\}^n$ be any nonempty subset that does not support a balanced pairwise independent distribution. By Lemma 2.1, there exists a nonzero mean-$0$ degree-$2$ polynomial $f : \{-1,1\}^n \to \mathbb{R}$ with $f(x) < 0$ for all $x \in X$. Let $M_- := \min_{x \in X} (-f(x)) > 0$. Since $\mathbb{E}[f] = 0$ and $f \not\equiv 0$, the complement $X^c$ is nonempty.

* If there exists $x_0 \in X^c$ with $f(x_0) < 0$, then $X \cup \{x_0\}$ already fails pairwise independence (same witness $f$), so taking $m = 2$ and $X' := (X \cup \{x_0\}) \times \{-1,1\}^2$ gives $|X'|/2^{n+2} = (|X|+1)/2^n > |X|/2^n$.
* Otherwise, $f(x) \ge 0$ for all $x \in X^c$. Let $M_+ := \min_{x \in X^c} f(x) \ge 0$, attained at some $x^* \in X^c$. Choose the integer
  $$m := \lfloor M_+ / M_- \rfloor + 3 \;\ge\; 3,$$
  so $m - 2 > M_+/M_-$ and hence $(m - 1)^2 = m(m - 2) + 1 > m(M_+/M_-)$.
  Introduce $m$ fresh variables $z = (z_1, \dots, z_m) \in \{-1,1\}^m$, let $S_z := \sum_{j=1}^m z_j$, and define
  $$F(x, z) := m^2 f(x) - (m - 1) M_- \big(S_z^2 - m\big) = m^2 f(x) - 2(m - 1) M_- \sum_{1 \le a < b \le m} z_a z_b.$$
  Then $F : \{-1,1\}^{n+m} \to \mathbb{R}$ is a mean-$0$ degree-$2$ multilinear polynomial. Moreover:
  1. For every $(x, z) \in X \times \{-1,1\}^m$: $f(x) \le -M_-$ and $S_z^2 \ge 0$, so
     $$F(x, z) \;\le\; -m^2 M_- + m(m - 1) M_- = -m M_- \;<\; 0.$$
  2. For $x = x^* \in X^c$ and $z \in \{+\mathbf{1}, -\mathbf{1}\}$ (where $S_z^2 = m^2$):
     $$F(x^*, \pm\mathbf{1}) = m^2 M_+ - (m - 1) M_- (m^2 - m) = m M_-\Big(m\frac{M_+}{M_-} - (m - 1)^2\Big) \;<\; 0.$$
  Hence $X' := \{(x, z) \in \{-1,1\}^{n+m} : F(x, z) < 0\}$ fails pairwise independence (by Lemma 2.1 with witness $F$), contains $X \times \{-1,1\}^m$ as well as $(x^*, +\mathbf{1})$ and $(x^*, -\mathbf{1})$, and therefore satisfies
  $$\frac{|X'|}{2^{n+m}} \;\ge\; \frac{|X|}{2^n} + \frac{2}{2^{n+m}} \;>\; \frac{|X|}{2^n}. \qquad \square$$

### 6.2. Proof of Theorem 4(b) (Explicit Integer Witness $f_8$ and $n = 34$ Lift)

Consider the $8$-variable polynomial on $(x_0, x_1, x_2, x_3, y_1, y_2, y_3, y_4) \in \{-1,1\}^8$ defined in terms of the block sums $S := x_1 + x_2 + x_3$, $T := y_1 + y_2 + y_3 + y_4$, and elementary degree-$2$ symmetric sums $e_2(x) := x_1x_2 + x_1x_3 + x_2x_3 = \frac{S^2 - 3}{2}$ and $e_2(y) := \sum_{1 \le a < b \le 4} y_a y_b = \frac{T^2 - 4}{2}$:
$$f_8(x_0, x_1, x_2, x_3, y_1, y_2, y_3, y_4) := 5 x_0 + 5 S + 15 e_2(x) - 10 x_0 S + (2 + x_0 + S) T - 2 e_2(y).$$
Every monomial in $f_8$ has degree $1$ or $2$, so $\deg(f_8) = 2$ and $\mathbb{E}[f_8] = 0$.

Notice that $f_8$ depends only on $(x_0, S, T) \in \{-1, 1\} \times \{-3, -1, 1, 3\} \times \{-4, -2, 0, 2, 4\}$. Let $g_4(x_0, S) := 5 x_0 + 5 S + 15\frac{S^2 - 3}{2} - 10 x_0 S$ and $L(x_0, S) := 2 + x_0 + S$, so that $f_8(x_0, S, T) = g_4(x_0, S) + L(x_0, S)\, T - (T^2 - 4)$.

* **Negative 4-bit buckets ($13 \times 16 = 208$ points):** Check the $5$ buckets of $(x_0, S)$ with $(x_0, S) \notin \{(-1, 3), (1, -3), (1, 3)\}$:
  1. $(x_0, S) = (-1, -3)$ (mult $1$): $g_4 = -5 - 15 + 45 - 30 = -5$, $L = -2$, so $f_8 = -1 - 2T - T^2 = -(T+1)^2 \le -1$ for all even $T \in \{-4,-2,0,2,4\}$.
  2. $(x_0, S) = (-1, -1)$ (mult $3$): $g_4 = -5 - 5 - 15 - 10 = -35$, $L = 0$, so $f_8 = -31 - T^2 \le -31 < 0$.
  3. $(x_0, S) = (-1, +1)$ (mult $3$): $g_4 = -5 + 5 - 15 + 10 = -5$, $L = 2$, so $f_8 = -1 + 2T - T^2 = -(T-1)^2 \le -1$ for all even $T$.
  4. $(x_0, S) = (+1, -1)$ (mult $3$): $g_4 = 5 - 5 - 15 + 10 = -5$, $L = 2$, so $f_8 = -1 + 2T - T^2 = -(T-1)^2 \le -1$ for all even $T$.
  5. $(x_0, S) = (+1, +1)$ (mult $3$): $g_4 = 5 + 5 - 15 - 10 = -15$, $L = 4$, so $f_8 = -11 + 4T - T^2 = -7 - (T-2)^2 \le -7 < 0$.

  Total multiplicity: $(1 + 3 + 3 + 3 + 3)\cdot 16 = 13 \cdot 16 = 208$ points, all with $f_8 \le -1$.

* **Remaining 3 four-bit buckets ($3 \times 16 = 48$ points):**
  6. $(x_0, S) = (-1, +3)$ (mult $1$): $g_4 = -5 + 15 + 45 + 30 = 85$, $L = 4$, so $f_8 = 89 + 4T - T^2 \ge 57 > 0$ for all $T \in \{-4,-2,0,2,4\}$ (values $57, 77, 89, 93, 89$).
  7. $(x_0, S) = (+1, -3)$ (mult $1$): $g_4 = 5 - 15 + 45 + 30 = 65$, $L = 0$, so $f_8 = 69 - T^2 \ge 53 > 0$ for all $T$ (values $53, 65, 69, 65, 53$).
  8. $(x_0, S) = (+1, +3)$ (mult $1$): $g_4 = 5 + 15 + 45 - 30 = 35$, $L = 6$, so $f_8 = 39 + 6T - T^2$:
     - At $T = -4$ (mult $1$, namely $(1,1,1,1,-1,-1,-1,-1)$): $f_8 = 39 - 24 - 16 = \mathbf{-1 < 0}$!
     - At $T = -2$ (mult $4$): $f_8 = 39 - 12 - 4 = \mathbf{+23 > 0}$.
     - At $T = 0$ (mult $6$): $f_8 = +39 > 0$; at $T = +2$ (mult $4$): $f_8 = +47 > 0$; at $T = +4$ (mult $1$): $f_8 = +47 > 0$.

Hence $X_8 := \{x \in \{-1,1\}^8 : f_8(x) < 0\}$ has exact cardinality $|X_8| = 208 + 1 = 209$, with $M_- = \min_{x \in X_8}(-f_8(x)) = 1$ and $M_+ = \min_{x \notin X_8} f_8(x) = 23$ (attained on the $4$ points with $(x_0, S, T) = (+1, +3, -2)$). By Lemma 2.1, $X_8$ does not support a balanced pairwise independent distribution, giving $c^*_2 \ge 209/256$.

Finally, apply the quadratic lifting construction of Theorem 4(a) to $f_8$ with $m = 26$ fresh variables $z_1, \dots, z_{26} \in \{-1,1\}$:
$$F_{34}(x, z) := 26^2 f_8(x) - 25\big(S_z^2 - 26\big) = 676 f_8(x) - 50 \sum_{1 \le a < b \le 26} z_a z_b.$$
Since $25^2 = 625 > 598 = 26 \cdot 23$:
* On all $209 \cdot 2^{26}$ points of $X_8 \times \{-1,1\}^{26}$, $F_{34}(x, z) \le -676 + 25 \cdot 26 = -26 < 0$.
* On all $4 \times 2 = 8$ points with $f_8(x) = 23$ and $z = \pm\mathbf{1}$, $F_{34}(x, z) = 676 \cdot 23 - 25(676 - 26) = 15548 - 16250 = -702 < 0$.

Therefore $X_{34} := \{(x, z) \in \{-1,1\}^{34} : F_{34}(x, z) < 0\}$ does not support a balanced pairwise independent distribution and has density
$$\frac{|X_{34}|}{2^{34}} \;\ge\; \frac{209 \cdot 2^{26} + 8}{2^{34}} = \frac{209}{256} + \frac{1}{2^{31}} \;>\; \frac{209}{256}. \qquad \square$$

---

## 7. Exact Verification

All algebraic inequalities, rational certificates, combinatorial lemmas, Farkas equivalences, and exhaustive polynomial evaluations are independently verified in pure-stdlib, zero-float, zero-`ast.Div` exact arithmetic by:
```bash
.venv/bin/python -W error -u targets/austrin-2009-pairwise-density/verify.py
```
