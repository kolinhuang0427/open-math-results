# Disproof of Barvinok's Concentration Conjecture for Symmetrized Nonabelian-Determinant Permanent Estimators

**Target:** `targets/moore-0906.1702-barvinok-sdet-conc`  
**Primary Source:** Cristopher Moore and Alexander Russell, *"Approximating the Permanent via Nonabelian Determinants"*, `arXiv:0906.1702v1` [cs.CC] (Jun 2009) / *SIAM J. Comput.* **41**(2):332–355 (2012), `DOI:10.1137/100806709`, `permanent-arxiv.tex` §1 Conjecture 1 (`\label{conj:barvinok1}`, L195–202); originally formulated (over $M_d(\mathbb{R})$) by Alexander Barvinok, *"New Permanent Estimators via Non-Commutative Determinants"*, `arXiv:math/0007153` (Jul 2000).  
**Label:** Written disproof, internally verified on exact finite algebraic/representation-theoretic identities (`verify.py`; pending independent Gate 1 check and blind Pro Gate 4 audit; not peer-reviewed).  
**Scope note:** Conjecture 2 (`\label{conj:barvinok2}`, L205–211) of Moore–Russell was already disproved in Moore–Russell (2009/2012, Theorems 2–3). This document unconditionally refutes **Conjecture 1** (`\label{conj:barvinok1}`, L195–202).

---

## 1. Exact Problem Statement and Definitions

We quote Conjecture 1 verbatim from `tools/.arxiv_cache/eprint/0906.1702/permanent-arxiv.tex` (L195–202), together with its notation from L110–143:

> "Barvinok~\cite{barvinok-sdet} suggested that the estimators $X_{\mathrm{Frob},s}$ might become asymptotically concentrated when $d$ is large, but constant. Specifically, he made the following conjecture (where we have weakened the lower bound, specialized to $\{0,1\}$ matrices, and changed the notation to fit our purposes):
>
> **Conjecture 1 (`\label{conj:barvinok1}`).** If $A$ is an $n \times n$ matrix with entries in $\{0,1\}$, let $M(A)$ be the matrix $M_{ij} = \rho_{ij} A_{ij}$, where each $\rho_{ij}$ is chosen independently from the Gaussian distribution on $\mathcal{A}_d$. Define $M(\mathbf{1})$ similarly, where $M_{ij} = \rho_{ij} \delta_{ij}$. Then there is a sequence of constants $\gamma_d$, where $\lim_{d \to \infty} \gamma_d = 1$, such that for any $\varepsilon > 0$,
> $$\lim_{n \to \infty} \Pr\left[ (\gamma_d + \varepsilon)^{-n} \operatorname{perm} A \le \frac{\|M(A)\|^2}{\|M(\mathbf{1})\|^2} \le (\gamma_d + \varepsilon)^n \operatorname{perm} A \right] = 1.$$"

*(Notation note: In line 200 of `permanent-arxiv.tex`, $\|M(A)\|^2 / \|M(\mathbf{1})\|^2$ is Moore–Russell's shorthand for the Frobenius symmetrized-determinant estimator $X_{\mathrm{Frob},s}(A) / X_{\mathrm{Frob},s}(\mathbf{1}) = \|\operatorname{sdet} M(A)\|_F^2 / \|\operatorname{sdet} M(\mathbf{1})\|_F^2$, matching L140 and L195.)*

**Exact Definitions (`permanent-arxiv.tex` L124–143):**
- **Algebra and norm:** $\mathcal{A}_d = M_d(\mathbb{C})$, the algebra of $d \times d$ complex matrices, with Frobenius inner product $\langle B, C \rangle := \operatorname{tr}(B C^\dagger)$ and squared Frobenius norm $\|B\|_F^2 := \operatorname{tr}(B B^\dagger) = \sum_{p,q=1}^d |B_{pq}|^2$.
- **Symmetrized determinant (`\eqref{eq:sdet}`, L126):** For an $n \times n$ matrix $M = (M_{ij})_{i,j=1}^n$ with entries in $\mathcal{A}_d$,
  $$\operatorname{sdet} M := \frac{1}{n!} \sum_{\alpha, \alpha' \in S_n} (-1)^{\alpha' \alpha^{-1}} \prod_{i=1}^n M_{\alpha i, \alpha' i},$$
  where $(-1)^\pi \in \{+1, -1\}$ denotes the sign of $\pi \in S_n$ and $\prod_{i=1}^n B_i := B_1 B_2 \cdots B_n$. For $M(\mathbf{1}) := M(I_n)$ (with $M_{ij} = \rho_{ij} \delta_{ij}$, writing $\rho_i := \rho_{ii}$), only terms with $\alpha' = \alpha$ survive, giving
  $$\operatorname{sdet} M(\mathbf{1}) = \frac{1}{n!} \sum_{\alpha \in S_n} \rho_{\alpha(1)} \rho_{\alpha(2)} \cdots \rho_{\alpha(n)}.$$
- **Gaussian distribution on $\mathcal{A}_d$ (L142):** Each $\rho_{ij} \in M_d(\mathbb{C})$ has $d^2$ independent entries drawn from $\mathcal{N}_{\mathbb{C}}(0, 1/d)$, meaning the real and imaginary parts of each entry are independent real Gaussians $\mathcal{N}(0, 1/(2d))$. (Note that both numerator and denominator of $\|\operatorname{sdet} M(A)\|_F^2 / \|\operatorname{sdet} M(\mathbf{1})\|_F^2$ are homogeneous of degree $2n$ in the matrix entries, so the ratio is invariant under rescaling the entry variance.)
- **Trace-squared estimator (L136):** $X_s(A) := |\operatorname{tr} \operatorname{sdet} M(A)|^2$.
- **Euler–Mascheroni constant:** $\gamma_{\mathrm{Euler}} := \lim_{m \to \infty} (H_m - \ln m) \approx 0.5772156649$, where $H_m := \sum_{j=1}^m 1/j$, so $e^{\gamma_{\mathrm{Euler}}} \approx 1.7810724180$.

---

## 2. Main Results

Let $J_n$ denote the $n \times n$ all-ones matrix, so $\operatorname{perm}(J_n) = n!$.

### Theorem 1 (Exponential Overshoot on $A_n = J_n$ for Every $d \ge 3$)
*Let $d \ge 3$ be an integer. Regardless of any joint coupling between $M(J_n)$ and $M(\mathbf{1})$ on a common probability space (in particular, whether they are independent or share diagonal entries):*
1. *(Sharp Euler–Mascheroni lower bound)* *For every $\delta \in (0, e^{\gamma_{\mathrm{Euler}}})$,*
   $$\liminf_{n \to \infty} \Pr\!\left[ \frac{\|\operatorname{sdet} M(J_n)\|_F^2}{\|\operatorname{sdet} M(\mathbf{1})\|_F^2} > \left(e^{\gamma_{\mathrm{Euler}}} - \delta\right)^n \operatorname{perm}(J_n) \right] \ge \frac{1}{144 d} > 0.$$
2. *(Explicit non-asymptotic $L^1$ lower bound)* *For every $\delta > 0$ and every $n \ge 4(d - 1)$,*
   $$\Pr\!\left[ \frac{\|\operatorname{sdet} M(J_n)\|_F^2}{\|\operatorname{sdet} M(\mathbf{1})\|_F^2} > \left(\frac{4}{\pi} e^{-\delta}\right)^n \operatorname{perm}(J_n) \right] \ge \frac{1}{144 d} - \binom{n + d^2 - 1}{d^2 - 1} e^{-\delta n / 2}.$$

### Corollary 2 (Unconditional Disproof of Conjecture 1)
*Any sequence of constants $(\gamma_d)_{d \ge 1}$ satisfying Conjecture 1 for the all-ones sequence $A_n = J_n$ must obey*
$$\gamma_d \ge e^{\gamma_{\mathrm{Euler}}} \approx 1.7810724 \qquad \text{for every } d \ge 3$$
*(and likewise $\gamma_1 \ge e^{\gamma_{\mathrm{Euler}}}$ for $d = 1$; see Proposition 4 below). In particular, $\liminf_{d \to \infty} \gamma_d \ge e^{\gamma_{\mathrm{Euler}}} > 1$, contradicting $\lim_{d \to \infty} \gamma_d = 1$. Hence Barvinok's Conjecture 1 (`\label{conj:barvinok1}`) is **false**.*

### Corollary 3 (Impossibility Under Arbitrary Normalization)
*For every fixed $d \ge 3$, there is no sequence of deterministic positive normalizations $(c_{d, n})_{n \ge 1}$ such that, for some $\gamma_d < e^{\gamma_{\mathrm{Euler}}/2} \approx 1.3345682$ and all $\varepsilon > 0$,*
$$\lim_{n \to \infty} \Pr\!\left[ (\gamma_d + \varepsilon)^{-n} \operatorname{perm} A_n \le \frac{\|\operatorname{sdet} M(A_n)\|_F^2}{c_{d,n}} \le (\gamma_d + \varepsilon)^n \operatorname{perm} A_n \right] = 1$$
*holds simultaneously for $A_n = I_n$ and $A_n = J_n$. In particular, replacing the random denominator $\|\operatorname{sdet} M(\mathbf{1})\|_F^2$ in Conjecture 1 by the deterministic expectation $\mathbb{E}[\|\operatorname{sdet} M(\mathbf{1})\|_F^2] = \Theta_d(n^{d-1} d^{-n})$ fails already on $A_n = I_n$ with probability $1 - o(1)$ for every $d \ge 1$ whenever $\gamma_d < e^{\gamma_{\mathrm{Euler}}}$.*

**Conceptual explanation.** Although $\mathbb{E}[\|\operatorname{sdet} M(A)\|_F^2] = b_d(n) \operatorname{perm}(A)$ has the same annealed prefactor $b_d(n) = \Theta_d(n^{d-1} d^{-n})$ for all $A$, the typical (quenched) magnitudes for $A = I_n$ and $A = J_n$ lie on **different exponential scales** separated by at least $e^{\gamma_{\mathrm{Euler}} n}$ for every $d \ge 3$:
- For $M(\mathbf{1}) = M(I_n)$, an exact Bargmann–Fock spherical integral shows that $\|\operatorname{sdet} M(\mathbf{1})\|_F^2$ is bounded above (up to a polynomial factor $\binom{n+d^2-1}{d^2-1}^2$) by the maximum over the unit Frobenius sphere $S^{2d^2-1}$ of $\prod_{k=1}^n |\operatorname{tr}(\rho_k U^\dagger)|^2$, whose exponential rate concentrates uniformly at $-\ln d - \gamma_{\mathrm{Euler}}$ (strictly below the annealed rate $-\ln d$).
- For $M(J_n)$, by contrast, the $n!$ determinant terms average out multiplicative fluctuations so strongly that—unlike $A = I_n$, whose second-moment critical ratio is $\Omega(2^n / n^d)$ (Moore–Russell Theorem 2)—the trace-squared critical ratio for $J_n$ drops to **$O(d)$** uniformly in $n \ge 4(d-1)$ whenever $d \ge 3$, forcing $\|\operatorname{sdet} M(J_n)\|_F^2 / \operatorname{perm}(J_n)$ to remain at the annealed scale $\ge d^{-n}$ with probability $\ge \frac{1}{144 d}$.

---

## 3. Quenched Upper Bound for the Denominator $M(\mathbf{1})$

### Lemma 3.1 (Complex Wick's Identity and Bargmann–Fock Integral Representation)
*Let $d, n \ge 1$ be integers.*
1. *(Complex Wick's identity)* *If $Z \in M_d(\mathbb{C})$ has i.i.d. entries $Z_{pq} \sim \mathcal{N}_{\mathbb{C}}(0, 1)$ (independent real and imaginary parts $\mathcal{N}(0, 1/2)$), then for all index tuples $(p_1, q_1), \dots, (p_n, q_n)$ and $(u_1, v_1), \dots, (u_n, v_n)$ in $\{1, \dots, d\}^2$,*
   $$\mathbb{E}_Z \!\left[ \prod_{m=1}^n Z_{p_m q_m} \prod_{k=1}^n \overline{Z_{u_k v_k}} \right] = \sum_{\alpha \in S_n} \prod_{m=1}^n \delta_{(p_m, q_m), (u_{\alpha(m)}, v_{\alpha(m)})}.$$
2. *(Spherical Bargmann–Fock identity)* *For any deterministic matrices $A_1, \dots, A_n \in M_d(\mathbb{C})$,*
   $$\frac{1}{n!} \sum_{\alpha \in S_n} A_{\alpha(1)} A_{\alpha(2)} \cdots A_{\alpha(n)} = \binom{n + d^2 - 1}{d^2 - 1} \mathbb{E}_{U \sim \mathrm{Unif}(S^{2d^2 - 1})} \!\left[ U^n \prod_{k=1}^n \operatorname{tr}(A_k U^\dagger) \right],$$
   *where $S^{2d^2 - 1} := \{ U \in M_d(\mathbb{C}) : \|U\|_F = 1 \}$ carries the unique $\mathrm{U}(d^2)$-invariant probability measure.*

**Proof.**
*(1)* For a single standard complex Gaussian $z = x + iy$ with $x, y \sim \mathcal{N}(0, 1/2)$ independent, the density on $\mathbb{C}$ is $\frac{1}{\pi} e^{-|z|^2}\, dx\, dy$. In polar coordinates $z = r e^{i\theta}$, the variables $r^2 \sim \operatorname{Exp}(1)$ (density $e^{-t}$ on $(0, \infty)$) and $\theta \sim \mathrm{Unif}[0, 2\pi)$ are independent. Hence for all integers $a, b \ge 0$,
$$\mathbb{E}[z^a \bar{z}^b] = \mathbb{E}[r^{a+b}] \, \mathbb{E}[e^{i(a-b)\theta}] = \delta_{a, b} \int_0^\infty t^a e^{-t}\, dt = \delta_{a, b} \, a!.$$
Now let $a_{pq}$ (resp. $b_{pq}$) be the number of occurrences of $(p, q)$ among $(p_1, q_1), \dots, (p_n, q_n)$ (resp. among $(u_1, v_1), \dots, (u_n, v_n)$). By independence of the entries of $Z$,
$$\mathbb{E}_Z \!\left[ \prod_{m=1}^n Z_{p_m q_m} \prod_{k=1}^n \overline{Z_{u_k v_k}} \right] = \prod_{p, q = 1}^d \mathbb{E}\!\left[ Z_{pq}^{a_{pq}} \overline{Z_{pq}}^{b_{pq}} \right] = \prod_{p, q = 1}^d \left(\delta_{a_{pq}, b_{pq}} \, a_{pq}!\right).$$
This equals the number of bijections $\alpha \in S_n$ satisfying $(p_m, q_m) = (u_{\alpha(m)}, v_{\alpha(m)})$ for all $m \in \{1, \dots, n\}$, which is precisely $\sum_{\alpha \in S_n} \prod_{m=1}^n \delta_{(p_m, q_m), (u_{\alpha(m)}, v_{\alpha(m)})}$.

*(2)* Fix $r, s \in \{1, \dots, d\}$ and set $i_0 := r$, $i_n := s$. Since $\operatorname{tr}(A_k Z^\dagger) = \sum_{u_k, v_k = 1}^d (A_k)_{u_k v_k} \overline{Z_{u_k v_k}}$, applying part (1) entrywise gives
$$\begin{aligned}
\frac{1}{n!} \mathbb{E}_Z \!\left[ (Z^n)_{rs} \prod_{k=1}^n \operatorname{tr}(A_k Z^\dagger) \right]
&= \frac{1}{n!} \sum_{i_1, \dots, i_{n-1} = 1}^d \sum_{u_1, v_1, \dots, u_n, v_n = 1}^d \left(\prod_{k=1}^n (A_k)_{u_k v_k}\right) \mathbb{E}_Z \!\left[ \prod_{m=1}^n Z_{i_{m-1} i_m} \prod_{k=1}^n \overline{Z_{u_k v_k}} \right] \\
&= \frac{1}{n!} \sum_{\alpha \in S_n} \sum_{i_1, \dots, i_{n-1} = 1}^d \prod_{m=1}^n (A_{\alpha(m)})_{i_{m-1} i_m}
= \left( \frac{1}{n!} \sum_{\alpha \in S_n} A_{\alpha(1)} \cdots A_{\alpha(n)} \right)_{rs}.
\end{aligned}$$
Now decompose $Z = R U$, where $R := \|Z\|_F > 0$ a.s. and $U := Z / R \in S^{2d^2 - 1}$. Under the Euclidean identification $M_d(\mathbb{C}) \cong \mathbb{C}^{d^2}$, the density $\pi^{-d^2} e^{-\|Z\|_F^2}$ depends only on $\|Z\|_F$, so $R$ and $U$ are independent, $U \sim \mathrm{Unif}(S^{2d^2 - 1})$, and $R^2 = \sum_{p, q = 1}^d |Z_{pq}|^2$ is the sum of $d^2$ i.i.d. $\operatorname{Exp}(1)$ variables, hence $R^2 \sim \operatorname{Gamma}(d^2, 1)$ with density $\frac{t^{d^2 - 1} e^{-t}}{(d^2 - 1)!}$ on $(0, \infty)$. Therefore,
$$\frac{\mathbb{E}[R^{2n}]}{n!} = \frac{1}{n! \, (d^2 - 1)!} \int_0^\infty t^{n + d^2 - 1} e^{-t}\, dt = \frac{(n + d^2 - 1)!}{n! \, (d^2 - 1)!} = \binom{n + d^2 - 1}{d^2 - 1}.$$
Because $Z^n \prod_{k=1}^n \operatorname{tr}(A_k Z^\dagger) = R^{2n} U^n \prod_{k=1}^n \operatorname{tr}(A_k U^\dagger)$ and $R$ is independent of $U$, taking expectations yields part (2). $\square$

---

### Lemma 3.2 (Logarithmic Moments of Exponential and Gamma Variables)
*For any integer $m \ge 1$, let $G_m \sim \operatorname{Gamma}(m, 1)$ (density $\frac{t^{m-1} e^{-t}}{(m-1)!}$ on $(0, \infty)$, so $G_1 \sim \operatorname{Exp}(1)$).*
1. *$\ln G_m \in L^2$ for every $m \ge 1$.*
2. *$\mathbb{E}[\ln G_1] = \int_0^\infty (\ln t) e^{-t}\, dt = -\gamma_{\mathrm{Euler}}$, and more generally $\mathbb{E}[\ln G_m] = H_{m-1} - \gamma_{\mathrm{Euler}}$ (with $H_0 := 0$).*
3. *For every integer $N \ge 1$, $H_N - \ln N - \frac{1}{2N} < \gamma_{\mathrm{Euler}} < H_N - \ln N$; in particular $\gamma_{\mathrm{Euler}} > \frac{1}{2}$ and $e^{\gamma_{\mathrm{Euler}}} > \frac{3}{2} > 1$.*

**Proof.**
*(1)* On $(0, 1]$, $t^{m-1} e^{-t} \le 1$, and substituting $t = e^{-u}$ gives $\int_0^1 (\ln t)^2\, dt = \int_0^\infty u^2 e^{-u}\, du = 2 < \infty$. On $[1, \infty)$, $0 \le \ln t \le t$, so $(\ln t)^2 t^{m-1} e^{-t} \le t^{m+1} e^{-t}$ and $\int_1^\infty t^{m+1} e^{-t}\, dt \le (m + 1)! < \infty$. Thus $\mathbb{E}[(\ln G_m)^2] < \infty$.

*(2)* For each integer $N \ge 1$, define $I_N := \int_0^N (\ln t)(1 - t/N)^N\, dt$. Substituting $t = N(1 - v)$ gives
$$I_N = N \int_0^1 (\ln N + \ln(1 - v)) v^N\, dv = \frac{N}{N + 1} \ln N + N \int_0^1 \ln(1 - v) v^N\, dv.$$
Expanding $\ln(1 - v) = -\sum_{k=1}^\infty v^k / k$ for $v \in (0, 1)$ (with all terms non-positive, so Tonelli's theorem justifies term-by-term integration):
$$\int_0^1 \ln(1 - v) v^N\, dv = -\sum_{k=1}^\infty \frac{1}{k(N + k + 1)} = -\frac{1}{N + 1} \sum_{k=1}^\infty \left(\frac{1}{k} - \frac{1}{N + k + 1}\right) = -\frac{H_{N+1}}{N + 1}.$$
Hence
$$I_N = -\frac{N}{N + 1} \left( H_N - \ln N + \frac{1}{N + 1} \right) \xrightarrow{N \to \infty} -\gamma_{\mathrm{Euler}}.$$
Since $1 - x \le e^{-x}$ for all $x \ge 0$, we have $0 \le (1 - t/N)^N \mathbf{1}_{(0, N]}(t) \le e^{-t}$, so the integrands are dominated by $|\ln t| e^{-t} \in L^1((0, \infty))$ (by part (1)) and converge pointwise to $(\ln t) e^{-t}$. By the Dominated Convergence Theorem, $\mathbb{E}[\ln G_1] = \lim_{N \to \infty} I_N = -\gamma_{\mathrm{Euler}}$. For general $m \ge 1$, integration by parts on $\int_0^\infty (\ln t) t^m e^{-t}\, dt = m \int_0^\infty (\ln t) t^{m-1} e^{-t}\, dt + \int_0^\infty t^{m-1} e^{-t}\, dt$ yields $\mathbb{E}[\ln G_{m+1}] = \mathbb{E}[\ln G_m] + \frac{1}{m}$, so induction gives $\mathbb{E}[\ln G_m] = H_{m-1} - \gamma_{\mathrm{Euler}}$.

*(3)* Since $t \mapsto 1/t$ is strictly decreasing and strictly convex on $(0, \infty)$, for every integer $k \ge 1$ the left/right-endpoint and trapezoidal bounds give $\frac{1}{k+1} < \int_k^{k+1} \frac{dt}{t} < \frac{1}{2}(\frac{1}{k} + \frac{1}{k+1})$, whence
$$-\frac{1}{2}\left(\frac{1}{k} - \frac{1}{k+1}\right) < \frac{1}{k+1} - \ln\!\left(\frac{k+1}{k}\right) < 0.$$
Summing over $k = N, N+1, \dots$ gives $-\frac{1}{2N} < \gamma_{\mathrm{Euler}} - (H_N - \ln N) < 0$. Setting $N = 1$ yields $\gamma_{\mathrm{Euler}} > \frac{1}{2}$, hence $e^{\gamma_{\mathrm{Euler}}} > 1 + \frac{1}{2} = \frac{3}{2}$. $\square$

---

### Lemma 3.3 (Quenched and $L^1$ Upper Bounds on $\|\operatorname{sdet} M(\mathbf{1})\|_F^2$)
*Fix an integer $d \ge 1$, and let $\rho_1, \dots, \rho_n \in M_d(\mathbb{C})$ be i.i.d. with i.i.d. entries $\mathcal{N}_{\mathbb{C}}(0, 1/d)$.*
1. *For every $n \ge 1$, $\|\operatorname{sdet} M(\mathbf{1})\|_F > 0$ almost surely and*
   $$\mathbb{E}\!\left[ \|\operatorname{sdet} M(\mathbf{1})\|_F \right] \le \binom{n + d^2 - 1}{d^2 - 1} \left(\frac{\sqrt{\pi}}{2 \sqrt{d}}\right)^n.$$
2. *For every $\delta > 0$,*
   $$\lim_{n \to \infty} \Pr\!\left[ 0 < \|\operatorname{sdet} M(\mathbf{1})\|_F^2 \le \left(d^{-1} e^{-\gamma_{\mathrm{Euler}} + \delta}\right)^n \right] = 1.$$

**Proof.** First, $(\operatorname{sdet} M(\mathbf{1}))_{11}$ is a polynomial in the $n d^2$ complex Gaussian entries of $(\rho_1, \dots, \rho_n)$ which evaluates to $1 \neq 0$ at $\rho_1 = \dots = \rho_n = I_d$. A nonzero polynomial on $\mathbb{C}^{n d^2} \cong \mathbb{R}^{2 n d^2}$ vanishes only on a set of Lebesgue measure zero, so $\|\operatorname{sdet} M(\mathbf{1})\|_F > 0$ almost surely.

For any two matrices $B, C \in M_d(\mathbb{C})$, Cauchy–Schwarz yields $\|BC\|_F^2 = \sum_{i,j} |\sum_\ell B_{i\ell} C_{\ell j}|^2 \le \sum_{i,j} (\sum_\ell |B_{i\ell}|^2)(\sum_m |C_{mj}|^2) = \|B\|_F^2 \|C\|_F^2$. By induction, $\|U^n\|_F \le \|U\|_F^n = 1$ for every $U \in S^{2d^2 - 1}$. Applying Minkowski's integral inequality (triangle inequality for the Frobenius norm) to Lemma 3.1(2) gives
$$\|\operatorname{sdet} M(\mathbf{1})\|_F \le \binom{n + d^2 - 1}{d^2 - 1} \mathbb{E}_{U \sim \mathrm{Unif}(S^{2d^2 - 1})} \!\left[ \prod_{k=1}^n |\operatorname{tr}(\rho_k U^\dagger)| \right]. \tag{1}$$

*(1)* Taking $\mathbb{E}_\rho$ of (1) and swapping the two expectations of a nonnegative integrand by Tonelli's theorem gives
$$\mathbb{E}_\rho \!\left[ \|\operatorname{sdet} M(\mathbf{1})\|_F \right] \le \binom{n + d^2 - 1}{d^2 - 1} \mathbb{E}_U \!\left[ \prod_{k=1}^n \mathbb{E}_{\rho_k}\!\left[ |\operatorname{tr}(\rho_k U^\dagger)| \right] \right].$$
For any fixed $U \in S^{2d^2 - 1}$, the variable $\operatorname{tr}(\rho_k U^\dagger) = \sum_{p,q=1}^d (\rho_k)_{pq} \overline{U_{pq}}$ is a circularly symmetric complex Gaussian with mean $0$ and variance $\frac{1}{d} \sum_{p,q=1}^d |U_{pq}|^2 = \frac{1}{d}$: explicitly, under $\mathbb{C}^{d^2} \cong M_d(\mathbb{C})$, the law of $\rho_k$ is $\mathrm{U}(d^2)$-invariant, so choosing a unitary operator $T \in \mathrm{U}(d^2)$ with $T(E_{11}) = U$ yields $(\operatorname{tr}(\rho_k U^\dagger), \|\rho_k\|_F) = (\langle T^{-1} \rho_k, E_{11} \rangle, \|T^{-1} \rho_k\|_F) \stackrel{d}{=} ((\rho_k)_{11}, \|\rho_k\|_F)$. In particular, $d |\operatorname{tr}(\rho_k U^\dagger)|^2 \sim \operatorname{Exp}(1)$, and hence
$$\mathbb{E}_{\rho_k}\!\left[ |\operatorname{tr}(\rho_k U^\dagger)| \right] = \frac{1}{\sqrt{d}} \int_0^\infty t^{1/2} e^{-t}\, dt = \frac{\Gamma(3/2)}{\sqrt{d}} = \frac{\sqrt{\pi}}{2 \sqrt{d}}.$$
Substituting this into the Tonelli bound proves part (1).

*(2)* Fix $\delta > 0$. For any $\varepsilon \in (0, 1]$, since the unit sphere $S^{2d^2 - 1} \subset M_d(\mathbb{C})$ is compact in Frobenius norm, there exists a finite $\varepsilon$-net $\mathcal{N}_\varepsilon = \{U_1, \dots, U_M\} \subset S^{2d^2 - 1}$ such that every $U \in S^{2d^2 - 1}$ satisfies $\|U - U_j\|_F \le \varepsilon$ for some $j \in \{1, \dots, M\}$. For that $j$, Cauchy–Schwarz gives
$$|\operatorname{tr}(\rho_k U^\dagger)| \le |\operatorname{tr}(\rho_k U_j^\dagger)| + |\operatorname{tr}(\rho_k (U - U_j)^\dagger)| \le |\operatorname{tr}(\rho_k U_j^\dagger)| + \varepsilon \|\rho_k\|_F \qquad (1 \le k \le n).$$
Hence, pointwise for every $U \in S^{2d^2 - 1}$,
$$\prod_{k=1}^n |\operatorname{tr}(\rho_k U^\dagger)|^2 \le \max_{1 \le j \le M} \prod_{k=1}^n \left(|\operatorname{tr}(\rho_k U_j^\dagger)| + \varepsilon \|\rho_k\|_F\right)^2.$$
Taking $\mathbb{E}_U$ and applying (1) gives (with no measurability issues, as the RHS is a finite maximum of continuous functions)
$$\|\operatorname{sdet} M(\mathbf{1})\|_F^2 \le \binom{n + d^2 - 1}{d^2 - 1}^2 \max_{1 \le j \le M} \exp\!\left( \sum_{k=1}^n Y_{k, j, \varepsilon} \right), \tag{2}$$
where $Y_{k, j, \varepsilon} := \ln\!\left( (|\operatorname{tr}(\rho_k U_j^\dagger)| + \varepsilon \|\rho_k\|_F)^2 \right)$ (finite a.s.).

By the $\mathrm{U}(d^2)$-invariance noted above, for every $j \in \{1, \dots, M\}$ and $k \in \{1, \dots, n\}$,
$$Y_{k, j, \varepsilon} \stackrel{d}{=} Y_\varepsilon := \ln\!\left( (|(\rho_1)_{11}| + \varepsilon \|\rho_1\|_F)^2 \right).$$
Since $|(\rho_1)_{11}| \le \|\rho_1\|_F$ and $0 < \varepsilon \le 1$, we have the uniform a.s. sandwich
$$\ln |(\rho_1)_{11}|^2 \le Y_\varepsilon \le \ln\!\left((2 \|\rho_1\|_F)^2\right) = \ln 4 + \ln \|\rho_1\|_F^2.$$
Here $d |(\rho_1)_{11}|^2 \sim \operatorname{Gamma}(1, 1)$ and $d \|\rho_1\|_F^2 \sim \operatorname{Gamma}(d^2, 1)$, so by Lemma 3.2(1), both endpoints lie in $L^2$. Consequently $Y_\varepsilon \in L^2$ for every $\varepsilon \in (0, 1]$, and $|Y_\varepsilon| \le |\ln |(\rho_1)_{11}|^2| + \ln 4 + |\ln \|\rho_1\|_F^2| \in L^1$. As $\varepsilon \downarrow 0$, $Y_\varepsilon \to \ln |(\rho_1)_{11}|^2$ a.s., so the Dominated Convergence Theorem and Lemma 3.2(2) yield
$$\lim_{\varepsilon \downarrow 0} \mu(\varepsilon) = \mathbb{E}\!\left[\ln |(\rho_1)_{11}|^2\right] = -\ln d + \mathbb{E}[\ln G_1] = -\ln d - \gamma_{\mathrm{Euler}},$$
where $\mu(\varepsilon) := \mathbb{E}[Y_\varepsilon]$. Choose $\varepsilon \in (0, 1]$ small enough that $\mu(\varepsilon) \le -\ln d - \gamma_{\mathrm{Euler}} + \delta/3$, and put $\sigma^2(\varepsilon) := \operatorname{Var}(Y_\varepsilon) < \infty$. For each fixed $j \in \{1, \dots, M\}$, $Y_{1, j, \varepsilon}, \dots, Y_{n, j, \varepsilon}$ are i.i.d. with mean $\mu(\varepsilon)$ and variance $\sigma^2(\varepsilon)$. By Chebyshev's inequality and a union bound over $j = 1, \dots, M$,
$$\Pr\!\left[ \max_{1 \le j \le M} \frac{1}{n} \sum_{k=1}^n Y_{k, j, \varepsilon} > \mu(\varepsilon) + \frac{\delta}{3} \right] \le M \cdot \frac{\sigma^2(\varepsilon)}{n (\delta / 3)^2} \xrightarrow{n \to \infty} 0.$$
On the complementary event (intersected with the probability-$1$ event $\{\|\operatorname{sdet} M(\mathbf{1})\|_F > 0\}$), inequality (2) yields
$$0 < \|\operatorname{sdet} M(\mathbf{1})\|_F^2 \le \binom{n + d^2 - 1}{d^2 - 1}^2 \exp\!\left( n \left(-\ln d - \gamma_{\mathrm{Euler}} + \frac{2\delta}{3}\right) \right).$$
Since $\binom{n + d^2 - 1}{d^2 - 1}^2 \le (n + d^2)^{2(d^2 - 1)}$ grows only polynomially in $n$ for fixed $d$, we have $\binom{n + d^2 - 1}{d^2 - 1}^2 \le e^{\delta n / 3}$ for all sufficiently large $n$, completing the proof of part (2). $\square$

---

## 4. Exact Second Moment and Uniform $O(d)$ Critical Ratio for $A_n = J_n$

### Lemma 4.1 (Exact Second Moment Identity for $X_s(J_n)$)
*Let $X_s(J_n) := |\operatorname{tr} \operatorname{sdet} M(J_n)|^2$. For all integers $n, d \ge 1$,*
$$\mathbb{E}[X_s(J_n)] = n! \, a_d, \qquad \mathbb{E}[X_s(J_n)^2] = (n!)^2 \sum_{k=0}^n F(k),$$
*where $r := (1\, 2\, \cdots\, n) \in S_n$ is the standard $n$-cycle, $c(\pi)$ denotes the number of cycles of a permutation $\pi$, $\pi^\sigma := \sigma^{-1} \pi \sigma$, $w_k := (1\; n+1)(2\; n+2)\cdots(k\; n+k) \in S_{2n}$ ($w_0 := \mathrm{id}$), and*
$$a_d := \frac{1}{d^n} \mathbb{E}_{\alpha, \gamma \in S_n} \!\left[ d^{c((r^{-1})^\alpha r^\gamma)} \right], \qquad F(k) := \frac{1}{d^{2n}} \mathbb{E}_{\alpha, \beta, \gamma, \delta \in S_n} \!\left[ d^{c\left( (r^{-1}, r^{-1})^{(\alpha, \beta)} w_k (r, r)^{(\gamma, \delta)} w_k \right)} \right].$$

**Proof.** Substituting $\kappa := \alpha' \alpha^{-1}$ in the definition of $\operatorname{sdet} M(J_n)$ gives
$$\operatorname{tr} \operatorname{sdet} M(J_n) = \sum_{\kappa \in S_n} (-1)^\kappa \, \mathbb{E}_{\alpha \in S_n} \!\left[ \operatorname{tr} \prod_{i=1}^n \rho_{\alpha i, \kappa \alpha i} \right].$$
Let $\overline{\rho}$ denote the entrywise complex conjugate of $\rho$, so $\overline{\operatorname{tr}(B_1 \cdots B_n)} = \operatorname{tr}(\overline{B_1} \cdots \overline{B_n})$.

For the first moment,
$$\mathbb{E}[X_s(J_n)] = \sum_{\kappa, \mu \in S_n} (-1)^{\kappa \mu} \, \mathbb{E}_{\alpha, \gamma \in S_n} \mathbb{E}_\rho \!\left[ \left(\operatorname{tr}\prod_{i=1}^n \rho_{\alpha i, \kappa \alpha i}\right) \left(\operatorname{tr}\prod_{i=1}^n \overline{\rho_{\gamma i, \mu \gamma i}}\right) \right].$$
Since $\mathbb{E}[\rho_{ij}] = 0$ and the $\rho_{ij}$ are independent, a term vanishes unless $E_\kappa = E_\mu$ (where $E_\pi := \{(i, \pi i) : 1 \le i \le n\}$), i.e., $\kappa = \mu$. There are $n!$ choices of $\kappa$, each contributing the same value (by symmetry of the i.i.d. family $\{\rho_{ij}\}$), which we evaluate via the index contraction below (setting $n$ matrices $X_1, \dots, X_n$ instead of $2n$, giving $a_d$).

For the second moment, squaring $X_s(J_n)$ yields
$$\mathbb{E}[X_s(J_n)^2] = \sum_{\kappa, \lambda, \mu, \nu \in S_n} (-1)^{\kappa \lambda \mu \nu} \, \mathbb{E}_{\alpha, \beta, \gamma, \delta \in S_n} \mathbb{E}_\rho \!\left[ \left(\operatorname{tr}\prod_{i=1}^n \rho_{\alpha i, \kappa \alpha i}\right) \left(\operatorname{tr}\prod_{i=1}^n \rho_{\beta i, \lambda \beta i}\right) \left(\operatorname{tr}\prod_{i=1}^n \overline{\rho_{\gamma i, \mu \gamma i}}\right) \left(\operatorname{tr}\prod_{i=1}^n \overline{\rho_{\delta i, \nu \delta i}}\right) \right].$$

**Step 1 (Support and sign).** By independence and circular symmetry of $\{\rho_{ij}\}$ (Lemma 3.1(1)), the expectation over $\rho$ vanishes unless the multisets $E_\kappa \uplus E_\lambda$ and $E_\mu \uplus E_\nu$ coincide. Assume $E_\kappa \uplus E_\lambda = E_\mu \uplus E_\nu$, and set $\pi := \kappa^{-1} \lambda \in S_n$. In the bipartite multigraph $C = E_\kappa \uplus E_\lambda$ on $[n] \sqcup [n]$, each cycle of $\pi$ corresponds either to a doubled edge (a fixed point $i$ of $\pi$, where $\kappa(i) = \lambda(i) = \mu(i) = \nu(i)$) or to an alternating even cycle of length $\ge 4$ between edges of $E_\kappa$ and $E_\lambda$ (a nontrivial cycle of $\pi$). Because $\mu$ and $\nu$ are bijections with $E_\mu \uplus E_\nu = C$, on each nontrivial cycle of $\pi$ we must have either $(\mu(i), \nu(i)) = (\kappa(i), \lambda(i))$ for every vertex $i$ of the cycle, or $(\mu(i), \nu(i)) = (\lambda(i), \kappa(i))$ for every vertex $i$ of the cycle. Let $L \subseteq [n]$ be the union of the nontrivial cycles where $(\mu, \nu) = (\lambda, \kappa)$. Define $\tau \in S_n$ by $\tau(i) := \pi(i)$ for $i \in L$ and $\tau(i) := i$ for $i \notin L$. Since $L$ is $\pi$-invariant, $\tau$ is a bijection on $[n]$ with $\mu = \kappa \tau$ and $\nu = \lambda \tau^{-1}$, and therefore
$$(-1)^{\kappa \lambda \mu \nu} = (-1)^\kappa (-1)^\lambda (-1)^{\kappa \tau} (-1)^{\lambda \tau^{-1}} = (-1)^\tau (-1)^{\tau^{-1}} = +1.$$

**Step 2 (Exact Wick decoupling and bijection with $\pi$-invariant subsets).** For a single $\sigma \in M_d(\mathbb{C})$ with i.i.d. $\mathcal{N}_{\mathbb{C}}(0, 1/d)$ entries, rescaling Lemma 3.1(1) by $d^{-1/2}$ yields
$$\mathbb{E}[\sigma_{ab} \overline{\sigma_{cd}}] = \frac{1}{d} \delta_{ac} \delta_{bd}, \qquad \mathbb{E}[\sigma_{a_1 b_1} \sigma_{a_2 b_2} \overline{\sigma_{c_1 d_1}} \overline{\sigma_{c_2 d_2}}] = \frac{1}{d^2}\left(\delta_{a_1 c_1} \delta_{b_1 d_1} \delta_{a_2 c_2} \delta_{b_2 d_2} + \delta_{a_1 c_2} \delta_{b_1 d_2} \delta_{a_2 c_1} \delta_{b_2 d_1}\right).$$
Applying these exact Gaussian Wick formulas to each distinct matrix appearing in $C = E_\kappa \uplus E_\lambda$:
- Each edge in a nontrivial cycle of $\pi$ appears once unconjugated and once conjugated, yielding a unique Wick pairing: $(\kappa \leftrightarrow \mu, \, \lambda \leftrightarrow \nu)$ outside $L$, and $(\kappa \leftrightarrow \nu, \, \lambda \leftrightarrow \mu)$ inside $L$.
- Each doubled edge at a fixed point $i$ of $\pi$ appears twice unconjugated (in $\kappa$ and $\lambda$) and twice conjugated (in $\mu$ and $\nu$), splitting into exactly **two** Wick pairings: either $(\kappa \leftrightarrow \mu, \, \lambda \leftrightarrow \nu)$ or $(\kappa \leftrightarrow \nu, \, \lambda \leftrightarrow \mu)$.

Consequently, for any fixed pair $(\kappa, \lambda) \in S_n^2$, summing over all valid $(\mu, \nu)$ (i.e., all unions $L$ of nontrivial cycles of $\pi = \kappa^{-1}\lambda$) and expanding all Wick pairings on the fixed points of $\pi$ is in **exact bijection** with choosing an arbitrary **$\pi$-invariant subset** $S \subseteq [n]$ (a union of cycles of $\pi$, including fixed points): $S$ is precisely the set of rows $i \in [n]$ whose $\kappa$-edge pairs with the $\nu$-block and whose $\lambda$-edge pairs with the $\mu$-block.

**Step 3 (Exact index contraction for a fixed pairing with $|S| = k$).** Fix a Wick-expanded term with $|S| = k \in \{0, 1, \dots, n\}$. Denote the $2n$ decoupled independent $\mathcal{N}_{\mathbb{C}}(0, \frac{1}{d} I_{d^2})$ matrices by $X_1, \dots, X_n$ (for the $\kappa$-block) and $X_{n+1}, \dots, X_{2n}$ (for the $\lambda$-block). By symmetry of the uniform averages over $\alpha, \beta, \gamma, \delta \in S_n$, we may relabel $[n]$ so that $S = \{1, \dots, k\}$. Then the $n$ conjugated matrices in the $\mu$-block are $\{X_{w_k(1)}, \dots, X_{w_k(n)}\}$ and those in the $\nu$-block are $\{X_{w_k(n+1)}, \dots, X_{w_k(2n)}\}$.

Set $p := (\alpha, \beta) \in S_n \times S_n \subset S_{2n}$, $q := (\gamma, \delta) \in S_n \times S_n \subset S_{2n}$, and $R := (r, r) \in S_{2n}$. Expanding the product of traces and substituting $u = p(m)$, $x_u := a_{p^{-1}(u)}$ in the unconjugated factor, and $u = w_k(q(m))$, $y_u := b_{q^{-1}(w_k(u))}$ (using $w_k^{-1} = w_k$) in the conjugated factor gives
$$\left(\operatorname{tr}\prod_{i=1}^n X_{\alpha i}\right)\left(\operatorname{tr}\prod_{i=1}^n X_{n + \beta i}\right) = \sum_{a \in [d]^{2n}} \prod_{m=1}^{2n} (X_{p(m)})_{a_m, a_{R(m)}} = \sum_{x \in [d]^{2n}} \prod_{u=1}^{2n} (X_u)_{x_u, \, x_{(p R p^{-1})(u)}},$$
$$\left(\operatorname{tr}\prod_{i=1}^n \overline{X_{w_k(\gamma i)}}\right)\left(\operatorname{tr}\prod_{i=1}^n \overline{X_{w_k(n + \delta i)}}\right) = \sum_{b \in [d]^{2n}} \prod_{m=1}^{2n} \overline{(X_{w_k(q(m))})_{b_m, b_{R(m)}}} = \sum_{y \in [d]^{2n}} \prod_{u=1}^{2n} \overline{(X_u)_{y_u, \, y_{(w_k q R q^{-1} w_k)(u)}}}.$$
Taking $\mathbb{E}_{X_1, \dots, X_{2n}}$ using $\mathbb{E}[(X_u)_{ij} \overline{(X_u)_{i'j'}}] = \frac{1}{d} \delta_{ii'} \delta_{jj'}$ multiplies by $d^{-2n}$ and enforces $y_u = x_u$ and $x_{(p R p^{-1})(u)} = x_{(w_k q R q^{-1} w_k)(u)}$ for all $u \in [2n]$. Writing $v = (p R p^{-1})(u)$, the constraint becomes $x_v = x_{(w_k q R q^{-1} w_k p R^{-1} p^{-1})(v)}$ for all $v \in [2n]$, which counts assignments constant on each cycle of $w_k q R q^{-1} w_k p R^{-1} p^{-1}$, yielding
$$\frac{1}{d^{2n}} d^{c\left((w_k q R q^{-1} w_k)(p R^{-1} p^{-1})\right)} = \frac{1}{d^{2n}} d^{c\left((p R^{-1} p^{-1}) w_k (q R q^{-1}) w_k\right)}.$$
Replacing $(p, q)$ by $(p^{-1}, q^{-1})$ (which preserves the uniform distribution on $S_n \times S_n$) and averaging over $(\alpha, \beta, \gamma, \delta)$ produces exactly $F(k)$. (The identical single-block calculation with $n$ matrices gives $a_d = d^{-n} \mathbb{E}_{\alpha, \gamma}[d^{c((r^{-1})^\alpha r^\gamma)}]$ for the first moment.)

**Step 4 (Exact enumeration of triples $(\kappa, \lambda, S)$).** For each $k \in \{0, 1, \dots, n\}$, a triple $(\kappa, \lambda, S)$ with $|S| = k$ and $(\kappa^{-1}\lambda)(S) = S$ is uniquely specified by choosing $S \subseteq [n]$ of size $k$ ($\binom{n}{k}$ choices), choosing $\kappa \in S_n$ ($n!$ choices), and choosing $\pi = \kappa^{-1}\lambda \in S_n$ preserving $S$ ($k! (n - k)!$ choices, uniquely determining $\lambda = \kappa \pi$). Thus the number of Wick-expanded terms with $|S| = k$ is
$$\binom{n}{k} \cdot n! \cdot k! (n - k)! = (n!)^2 \qquad \text{for every } k \in \{0, 1, \dots, n\}.$$
Summing over $k = 0, \dots, n$ yields $\mathbb{E}[X_s(J_n)^2] = (n!)^2 \sum_{k=0}^n F(k)$. $\square$

---

### Lemma 4.2 (Uniform $O(d)$ Bound on the Critical Ratio for $J_n$ when $d \ge 3$)
*For every integer $d \ge 3$ and every integer $n \ge 4(d - 1)$,*
$$a_d = \frac{1}{d^n} \binom{n + d}{n + 1} \qquad \text{and} \qquad \frac{\mathbb{E}[X_s(J_n)^2]}{\mathbb{E}[X_s(J_n)]^2} = \sum_{k=0}^n \frac{F(k)}{a_d^2} < 36 d.$$

**Proof.** Let $V := \mathbb{C}^d$ with its standard orthonormal basis $\{e_1, \dots, e_d\}$, and let $S_m$ act unitarily on $V^{\otimes m}$ by permuting tensor factors:
$$\rho(\pi)(v_1 \otimes \dots \otimes v_m) := v_{\pi^{-1}(1)} \otimes \dots \otimes v_{\pi^{-1}(m)}.$$
In the standard product basis $|i_1 \cdots i_m\rangle$, $\langle i_1 \cdots i_m | \rho(\pi) | i_1 \cdots i_m \rangle$ equals $1$ if $i$ is constant on each cycle of $\pi$ and $0$ otherwise, so $\operatorname{tr}_{V^{\otimes m}}(\rho(\pi)) = d^{c(\pi)}$.

Let $[r] \subset S_n$ be the conjugacy class of all $(n - 1)!$ $n$-cycles (noting $[r^{-1}] = [r]$), and define the operator
$$\Phi := \frac{1}{(n - 1)!} \sum_{c \in [r]} \rho(c) \in \operatorname{End}(V^{\otimes n}).$$
Since $\rho(c)^\dagger = \rho(c^{-1})$ and $c \mapsto c^{-1}$ permutes $[r]$, $\Phi$ is Hermitian ($\Phi^\dagger = \Phi$). As $\alpha, \beta, \gamma, \delta$ vary uniformly over $S_n$, each conjugate $(r^{-1})^\alpha$ and $r^\gamma$ is uniform on $[r]$, so by linearity of trace and Lemma 4.1,
$$d^n a_d = \operatorname{tr}_{V^{\otimes n}}(\Phi^2), \qquad d^{2n} F(k) = \operatorname{tr}_{V^{\otimes 2n}}\!\left( (\Phi \otimes \Phi) \, \rho(w_k) \, (\Phi \otimes \Phi) \, \rho(w_k) \right). \tag{3}$$

**Step 1 (Schur–Weyl hook decomposition of $\Phi$).** By Schur–Weyl duality, $V^{\otimes n}$ decomposes as a multiplicity-free orthogonal direct sum of $(S_n \times \mathrm{U}(d))$-isotypic subspaces
$$V^{\otimes n} = \bigoplus_{\lambda \vdash n, \, \ell(\lambda) \le d} S^\lambda \otimes W_\lambda(d),$$
where $S^\lambda$ is the irreducible $S_n$-representation with character $\chi_\lambda$ and dimension $\chi_\lambda(1)$, and $W_\lambda(d)$ is the irreducible polynomial $\mathrm{U}(d)$-representation of highest weight $\lambda$ (nonzero iff $\ell(\lambda) \le d$). Since $\Phi$ is central in $\mathbb{C}[S_n]$, Schur's lemma implies that $\Phi$ acts on $S^\lambda \otimes W_\lambda(d)$ as the scalar $\mu_\lambda = \chi_\lambda([r]) / \chi_\lambda(1)$. By the Murnaghan–Nakayama rule (Moore–Russell Lemma 10, `\label{lem:mn}`, `permanent-arxiv.tex` L1194–1202), $\chi_\lambda([r]) = 0$ unless $\lambda$ is a hook $\Lambda_t := (n - t, 1^t)$ ($0 \le t \le n - 1$), in which case $\chi_{\Lambda_t}([r]) = (-1)^t$ and $\chi_{\Lambda_t}(1) = \binom{n-1}{t}$. Since $n \ge 4(d - 1) \ge d$, the hooks with $\ell(\Lambda_t) = t + 1 \le d$ are precisely $t = 0, 1, \dots, d - 1$. Denoting by $\Pi_{\Lambda_t}$ the orthogonal projection onto $S^{\Lambda_t} \otimes W_{\Lambda_t}(d)$, we obtain
$$\Phi = \sum_{t=0}^{d-1} \frac{(-1)^t}{\binom{n - 1}{t}} \Pi_{\Lambda_t}.$$
By the Weyl hook-content formula, for each $0 \le t \le d - 1$:
$$\dim W_{\Lambda_t}(d) = \prod_{(i,j) \in \Lambda_t} \frac{d + j - i}{h_{\Lambda_t}(i, j)} = \frac{d}{n} \cdot \frac{\prod_{j=2}^{n-t} (d + j - 1)}{(n - t - 1)!} \cdot \frac{\prod_{i=2}^{t+1} (d - i + 1)}{t!} = \binom{n + d - t - 1}{n} \binom{n - 1}{t}.$$
Hence the rank of $\Pi_{\Lambda_t}$ is
$$\operatorname{rank}(\Pi_{\Lambda_t}) = \chi_{\Lambda_t}(1) \dim W_{\Lambda_t}(d) = \binom{n - 1}{t}^2 \binom{n + d - t - 1}{n}. \tag{4}$$
By orthogonality of the projections $\Pi_{\Lambda_t}$, eq. (3) and the hockey-stick identity yield
$$d^n a_d = \operatorname{tr}_{V^{\otimes n}}(\Phi^2) = \sum_{t=0}^{d-1} \frac{\operatorname{rank}(\Pi_{\Lambda_t})}{\binom{n - 1}{t}^2} = \sum_{t=0}^{d-1} \binom{n + d - t - 1}{n} = \binom{n + d}{n + 1} \ge \binom{n + d - 1}{n}. \tag{5}$$

**Step 2 (Exact sign elimination of all odd-order hook terms).** Substituting the hook expansion of $\Phi$ into eq. (3) yields
$$d^{2n} F(k) = \sum_{t_1, t_2, s_1, s_2 = 0}^{d-1} \frac{(-1)^{t_1 + t_2 + s_1 + s_2}}{\binom{n - 1}{t_1}\binom{n - 1}{t_2}\binom{n - 1}{s_1}\binom{n - 1}{s_2}} \, T(t_1, t_2; s_1, s_2; k),$$
where
$$T(t_1, t_2; s_1, s_2; k) := \operatorname{tr}_{V^{\otimes 2n}}\!\left( (\Pi_{\Lambda_{t_1}} \otimes \Pi_{\Lambda_{t_2}}) \, \rho(w_k) \, (\Pi_{\Lambda_{s_1}} \otimes \Pi_{\Lambda_{s_2}}) \, \rho(w_k) \right).$$
Let $P := \Pi_{\Lambda_{t_1}} \otimes \Pi_{\Lambda_{t_2}}$ and $Q := \rho(w_k)(\Pi_{\Lambda_{s_1}} \otimes \Pi_{\Lambda_{s_2}})\rho(w_k)$. Because $\Pi_{\Lambda_t}$ is an orthogonal projection and $\rho(w_k)$ is unitary and involutive ($\rho(w_k)^\dagger = \rho(w_k)^{-1} = \rho(w_k)$), both $P$ and $Q$ are orthogonal projections ($P = P^\dagger = P^2$, $Q = Q^\dagger = Q^2$). Therefore
$$T(t_1, t_2; s_1, s_2; k) = \operatorname{tr}(P Q) = \operatorname{tr}(P^2 Q^2) = \operatorname{tr}((PQ)^\dagger (PQ)) = \|PQ\|_{HS}^2 \ge 0.$$
Consequently, every term with $S := t_1 + t_2 + s_1 + s_2$ **odd**—and in particular all four first-order ($S = 1$) cross-terms—is non-positive! Dropping all odd-$S$ terms gives
$$d^{2n} F(k) \le G(k) + \sum_{\substack{0 \le t_1, t_2, s_1, s_2 \le d - 1 \\ S \ge 2\text{ even}}} \frac{T(t_1, t_2; s_1, s_2; k)}{\binom{n - 1}{t_1}\binom{n - 1}{t_2}\binom{n - 1}{s_1}\binom{n - 1}{s_2}}, \tag{6}$$
where $G(k) := T(0, 0; 0, 0; k) = \operatorname{tr}_{V^{\otimes 2n}}((\Pi_{\mathrm{sym}} \otimes \Pi_{\mathrm{sym}}) \rho(w_k) (\Pi_{\mathrm{sym}} \otimes \Pi_{\mathrm{sym}}) \rho(w_k))$ and $\Pi_{\mathrm{sym}} := \Pi_{\Lambda_0} = \frac{1}{n!} \sum_{\pi \in S_n} \rho(\pi)$ is the orthogonal projection onto $\operatorname{Sym}^n(V)$.

**Step 3 (Uniform bound on the $S \ge 2$ even sum).** By Cauchy–Schwarz for the Hilbert–Schmidt inner product,
$$T(t_1, t_2; s_1, s_2; k) = \operatorname{tr}(P Q) \le \|P\|_{HS} \|Q\|_{HS} = \sqrt{\operatorname{tr}(P) \operatorname{tr}(Q)} = \sqrt{\operatorname{rank}(\Pi_{\Lambda_{t_1}}) \operatorname{rank}(\Pi_{\Lambda_{t_2}}) \operatorname{rank}(\Pi_{\Lambda_{s_1}}) \operatorname{rank}(\Pi_{\Lambda_{s_2}})}.$$
Using (4) and the inequality (valid for all $0 \le t \le d - 1$)
$$\frac{\binom{n + d - t - 1}{n}}{\binom{n + d - 1}{n}} = \prod_{j=1}^t \frac{d - j}{n + d - j} \le \left(\frac{d - 1}{n}\right)^t,$$
each term in the $S \ge 2$ sum in (6), divided by $d^{2n} a_d^2 \ge \binom{n + d - 1}{n}^2$ (by (5)), is bounded above by $x^S$, where $x := \sqrt{(d - 1)/n}$. Since $n \ge 4(d - 1)$, we have $0 < x \le \frac{1}{2}$. Summing $x^S$ over all $(t_1, t_2, s_1, s_2) \in \mathbb{Z}_{\ge 0}^4$ with $S \ge 2$ even yields
$$\sum_{\substack{t_1, t_2, s_1, s_2 \ge 0 \\ S \ge 2\text{ even}}} x^S = \frac{1}{2}\left(\frac{1}{(1 - x)^4} + \frac{1}{(1 + x)^4}\right) - 1 = \frac{10 x^2 - 5 x^4 + 4 x^6 - x^8}{(1 - x^2)^4} = \frac{10 x^2 - x^4((x^2 - 2)^2 + 1)}{(1 - x^2)^4}.$$
Since $(x^2 - 2)^2 + 1 \ge 1 > 0$ and $(1 - x^2)^4 \ge (3/4)^4 = \frac{81}{256}$, this sum is at most $\frac{2560}{81} x^2 < 32 x^2 = 32 \frac{d - 1}{n}$. Since $d \ge 3$ implies $n \ge 4(d - 1) \ge 8$ and hence $\frac{n + 1}{n} \le \frac{9}{8}$, summing over all $n + 1$ values of $k \in \{0, 1, \dots, n\}$ contributes at most
$$(n + 1) \cdot 32 \frac{d - 1}{n} \le 36(d - 1). \tag{7}$$

**Step 4 (Exact Gaussian/Beta evaluation and $O(1)$ bound for $\sum_{k=0}^n G(k) / \binom{n+d-1}{n}^2$).** Let $z \sim \mathcal{N}_{\mathbb{C}}(0, I_d)$ be a standard complex Gaussian vector in $V = \mathbb{C}^d$. By the same Complex Wick proof as Lemma 3.1(1), the matrix entry of $\mathbb{E}_z[(z z^\dagger)^{\otimes n}]$ at $(i_1, \dots, i_n; j_1, \dots, j_n)$ is
$$\mathbb{E}_z \!\left[ z_{i_1} \cdots z_{i_n} \overline{z_{j_1}} \cdots \overline{z_{j_n}} \right] = \sum_{\pi \in S_n} \prod_{m=1}^n \delta_{i_m, j_{\pi(m)}} = n! \, (\Pi_{\mathrm{sym}})_{i_1 \dots i_n; j_1 \dots j_n}.$$
Writing $z = r u$ with $r = \|z\|_2$ ($r^2 \sim \operatorname{Gamma}(d, 1)$, so $\mathbb{E}[r^{2n}]/n! = \binom{n + d - 1}{n}$) independent of $u \sim \mathrm{Unif}(S^{2d - 1})$, we obtain two exact identities for $\Pi_{\mathrm{sym}}$:
$$\Pi_{\mathrm{sym}} = \frac{1}{n!} \mathbb{E}_{z \sim \mathcal{N}_{\mathbb{C}}(0, I_d)} \!\left[ (z z^\dagger)^{\otimes n} \right] = \binom{n + d - 1}{n} \mathbb{E}_{u \sim \mathrm{Unif}(S^{2d - 1})} \!\left[ (u u^\dagger)^{\otimes n} \right].$$
Substitute the spherical form into the first factor $\Pi_{\mathrm{sym}} \otimes \Pi_{\mathrm{sym}}$ and the Gaussian form into the second factor of $G(k)$, with independent $(u_1, u_2, z_1, z_2)$. For any operators $B_1, \dots, B_{2n}$ on $V$, $\rho(w_k)(B_1 \otimes \dots \otimes B_{2n})\rho(w_k) = B_{w_k(1)} \otimes \dots \otimes B_{w_k(2n)}$, so
$$\rho(w_k) \big((z_1 z_1^\dagger)^{\otimes n} \otimes (z_2 z_2^\dagger)^{\otimes n}\big) \rho(w_k) = (z_2 z_2^\dagger)^{\otimes k} \otimes (z_1 z_1^\dagger)^{\otimes (n - k)} \otimes (z_1 z_1^\dagger)^{\otimes k} \otimes (z_2 z_2^\dagger)^{\otimes (n - k)}.$$
Multiplying by $(u_1 u_1^\dagger)^{\otimes n} \otimes (u_2 u_2^\dagger)^{\otimes n}$ and taking the trace slot-by-slot (using $\operatorname{tr}((u u^\dagger)(z z^\dagger)) = |\langle u, z \rangle|^2$) gives
$$\frac{G(k)}{\binom{n + d - 1}{n}^2} = \mathbb{E}_{u_1, u_2 \sim \mathrm{Unif}(S^{2d - 1})} \!\left[ \left(\frac{1}{n!} \mathbb{E}_{z_1}\!\left[|\langle u_1, z_1 \rangle|^{2(n-k)} |\langle u_2, z_1 \rangle|^{2k}\right]\right) \left(\frac{1}{n!} \mathbb{E}_{z_2}\!\left[|\langle u_1, z_2 \rangle|^{2k} |\langle u_2, z_2 \rangle|^{2(n-k)}\right]\right) \right].$$
For any $u_1, u_2 \in S^{2d - 1}$ with $c := |\langle u_1, u_2 \rangle|^2 \in [0, 1]$, phase-rotating $u_2$ to $\tilde{u}_2 := e^{-i\phi} u_2$ (where $\langle u_1, u_2 \rangle = \sqrt{c}\, e^{i\phi}$) leaves $|\langle u_2, z \rangle| = |\langle \tilde{u}_2, z \rangle|$ unchanged; unitary invariance of $z \sim \mathcal{N}_{\mathbb{C}}(0, I_d)$ in an orthonormal basis with $e_1 = u_1$ and $\tilde{u}_2 = \sqrt{c}\, e_1 + \sqrt{1 - c}\, e_2$ then yields $(|\langle u_1, z \rangle|, |\langle u_2, z \rangle|) \stackrel{d}{=} (|z_1|, |\sqrt{c}\, z_1 + \sqrt{1 - c}\, z_2|)$ for independent $z_1, z_2 \sim \mathcal{N}_{\mathbb{C}}(0, 1)$. Thus the inner expectation depends only on $c$:
$$I_{n, k}(c) := \frac{1}{n!} \mathbb{E}_{z_1, z_2 \sim \mathcal{N}_{\mathbb{C}}(0, 1)} \!\left[ |z_1|^{2(n - k)} |\sqrt{c}\, z_1 + \sqrt{1 - c}\, z_2|^{2k} \right].$$
Moreover, swapping $u_1 \leftrightarrow u_2$ preserves $|\langle u_1, u_2 \rangle|^2 = c$, so $I_{n, n - k}(c) = I_{n, k}(c)$, and hence
$$\frac{G(k)}{\binom{n + d - 1}{n}^2} = \mathbb{E}_{u_1, u_2} \!\left[ I_{n, k}(c) I_{n, n - k}(c) \right] = \mathbb{E}_{u_1, u_2} \!\left[ I_{n, k}(c)^2 \right].$$

Expanding $|\sqrt{c}\, z_1 + \sqrt{1 - c}\, z_2|^{2k} = (\sqrt{c}\, z_1 + \sqrt{1 - c}\, z_2)^k (\sqrt{c}\, \bar{z}_1 + \sqrt{1 - c}\, \bar{z}_2)^k$ and applying $\mathbb{E}[z_2^a \bar{z}_2^b] = \delta_{a, b} a!$ and $\mathbb{E}[|z_1|^{2m}] = m!$ gives (substituting $r := k - j$)
$$I_{n, k}(c) = \frac{1}{n!} \sum_{j=0}^k \binom{k}{j}^2 (n - k + j)! (k - j)! \, c^j (1 - c)^{k - j} = \sum_{r=0}^k \binom{k}{r} \left(\prod_{m=0}^{r - 1} \frac{k - m}{n - m}\right) c^{k - r} (1 - c)^r.$$
Since $0 \le m < r \le k \le n$ implies $(k - m) n \le k(n - m)$, i.e., $\frac{k - m}{n - m} \le \frac{k}{n}$, the binomial theorem yields
$$I_{n, k}(c) \le \sum_{r=0}^k \binom{k}{r} c^{k - r} \left(\frac{k}{n}(1 - c)\right)^r = \left( c + \frac{k}{n}(1 - c) \right)^k.$$
For $0 \le k \le \lfloor n/2 \rfloor$, we have $\frac{k}{n} \le \frac{1}{2}$ and hence $I_{n, k}(c) \le \left(\frac{1 + c}{2}\right)^k$. By symmetry $I_{n, k}(c) = I_{n, n - k}(c)$, for every $c \in [0, 1)$,
$$\sum_{k=0}^n I_{n, k}(c)^2 \le 2 \sum_{k=0}^{\lfloor n / 2 \rfloor} I_{n, k}(c)^2 \le 2 \sum_{k=0}^\infty \left(\frac{1 + c}{2}\right)^{2k} = \frac{2}{1 - \left(\frac{1 + c}{2}\right)^2} = \frac{8}{(1 - c)(3 + c)} \le \frac{8}{3(1 - c)}.$$
By unitary invariance, for independent $u_1, u_2 \sim \mathrm{Unif}(S^{2d - 1})$, $c = |\langle u_1, u_2 \rangle|^2 \stackrel{d}{=} |z_1|^2 / \sum_{j=1}^d |z_j|^2 = \frac{G_1}{G_1 + G_{d-1}}$ with independent $G_1 \sim \operatorname{Gamma}(1, 1)$ and $G_{d-1} \sim \operatorname{Gamma}(d - 1, 1)$, which has the $\operatorname{Beta}(1, d - 1)$ density $(d - 1)(1 - c)^{d - 2}$ on $[0, 1]$. For every $d \ge 3$,
$$\sum_{k=0}^n \frac{G(k)}{\binom{n + d - 1}{n}^2} \le \frac{8}{3}(d - 1) \int_0^1 (1 - c)^{d - 3}\, dc = \frac{8(d - 1)}{3(d - 2)} \le \frac{16}{3}. \tag{8}$$

**Step 5 (Conclusion).** Combining (5), (6), (7), and (8) gives, for all $d \ge 3$ and $n \ge 4(d - 1)$,
$$\frac{\mathbb{E}[X_s(J_n)^2]}{\mathbb{E}[X_s(J_n)]^2} = \sum_{k=0}^n \frac{F(k)}{a_d^2} \le \frac{16}{3} + 36(d - 1) = 36 d - \frac{92}{3} < 36 d. \qquad \square$$

*(Remark on $d = 1, 2$: At $d = 1$, $F(k) = a_1^2 = 1$ for every $k$, so $\sum_{k=0}^n F(k)/a_1^2 = n + 1$. At $d = 2$, the $\operatorname{Beta}(1, 1)$ integral $\int_0^1 (1 - c)^{-1}\, dc$ diverges logarithmically, reflecting the true $\Theta(\log n)$ growth of $\sum_{k=0}^n F(k)/a_2^2$. Convergence of the integral begins sharply at $d = 3$.)*

---

## 5. Proofs of Theorem 1, Corollary 2, Corollary 3, and Proposition 4 ($d = 1$)

**Proof of Theorem 1.** Fix $d \ge 3$. For every $n \ge 4(d - 1)$:
1. By Lemma 4.2 and the Paley–Zygmund inequality applied to $X_s(J_n) \ge 0$ with $\theta = \frac{1}{2}$,
   $$\Pr\!\left[ X_s(J_n) \ge \frac{1}{2} \mathbb{E}[X_s(J_n)] \right] \ge \frac{1}{4} \cdot \frac{\mathbb{E}[X_s(J_n)]^2}{\mathbb{E}[X_s(J_n)^2]} > \frac{1}{144 d}.$$
   For any $B \in M_d(\mathbb{C})$, Cauchy–Schwarz on the $d$ diagonal entries gives $|\operatorname{tr} B|^2 = |\sum_{i=1}^d B_{ii}|^2 \le d \sum_{i=1}^d |B_{ii}|^2 \le d \|B\|_F^2$. Hence $\|\operatorname{sdet} M(J_n)\|_F^2 \ge \frac{1}{d} X_s(J_n)$. Moreover, since $d \ge 3$ and $n \ge 4(d - 1)$,
   $$\frac{1}{2d} \binom{n + d}{n + 1} = \frac{1}{2d} \binom{n + d}{d - 1} \ge \frac{1}{2d} \binom{5d - 4}{2} = \frac{(5d - 4)(5d - 5)}{4d} \ge \frac{10(5d - 4)}{4d} > 1.$$
   Since $\mathbb{E}[X_s(J_n)] = n!\, a_d = \binom{n+d}{n+1} d^{-n} \operatorname{perm}(J_n)$, the event
   $$\mathcal{E}_1 := \left\{ \|\operatorname{sdet} M(J_n)\|_F^2 \ge d^{-n} \operatorname{perm}(J_n) \right\}$$
   satisfies $\Pr(\mathcal{E}_1) \ge \frac{1}{144 d}$ for all $n \ge 4(d - 1)$.

2. For part (1), fix $\delta \in (0, e^{\gamma_{\mathrm{Euler}}})$, so $e^{\gamma_{\mathrm{Euler}}} - \delta > 0$, and pick $\eta > 0$ such that $e^{\gamma_{\mathrm{Euler}} - \eta} > e^{\gamma_{\mathrm{Euler}}} - \delta > 0$. By Lemma 3.3(2), the event
   $$\mathcal{E}_2 := \left\{ 0 < \|\operatorname{sdet} M(\mathbf{1})\|_F^2 \le \left(d^{-1} e^{-\gamma_{\mathrm{Euler}} + \eta}\right)^n \right\}$$
   satisfies $\lim_{n \to \infty} \Pr(\mathcal{E}_2) = 1$. On $\mathcal{E}_1 \cap \mathcal{E}_2$,
   $$\frac{\|\operatorname{sdet} M(J_n)\|_F^2}{\|\operatorname{sdet} M(\mathbf{1})\|_F^2} \ge \frac{d^{-n} \operatorname{perm}(J_n)}{\left(d^{-1} e^{-\gamma_{\mathrm{Euler}} + \eta}\right)^n} = \left(e^{\gamma_{\mathrm{Euler}} - \eta}\right)^n \operatorname{perm}(J_n) > \left(e^{\gamma_{\mathrm{Euler}}} - \delta\right)^n \operatorname{perm}(J_n).$$
   By the union bound (which requires no independence assumption between $M(J_n)$ and $M(\mathbf{1})$),
   $$\Pr(\mathcal{E}_1 \cap \mathcal{E}_2) \ge \Pr(\mathcal{E}_1) - \Pr(\mathcal{E}_2^c) \ge \frac{1}{144 d} - o(1),$$
   proving part (1).

3. For part (2), applying Markov's inequality to Lemma 3.3(1) gives, for every $\delta > 0$ and every $n \ge 1$,
   $$\Pr\!\left[ \|\operatorname{sdet} M(\mathbf{1})\|_F^2 \ge \left(\frac{\pi}{4d} e^\delta\right)^n \right] = \Pr\!\left[ \|\operatorname{sdet} M(\mathbf{1})\|_F \ge \left(\frac{\sqrt{\pi}}{2\sqrt{d}} e^{\delta/2}\right)^n \right] \le \binom{n + d^2 - 1}{d^2 - 1} e^{-\delta n / 2}.$$
   Letting $\mathcal{E}'_2 := \{ 0 < \|\operatorname{sdet} M(\mathbf{1})\|_F^2 < (\frac{\pi}{4d} e^\delta)^n \}$ (recall $\|\operatorname{sdet} M(\mathbf{1})\|_F > 0$ a.s.), on $\mathcal{E}_1 \cap \mathcal{E}'_2$ we have $\|\operatorname{sdet} M(J_n)\|_F^2 / \|\operatorname{sdet} M(\mathbf{1})\|_F^2 > (\frac{4}{\pi} e^{-\delta})^n \operatorname{perm}(J_n)$, and the union bound gives $\Pr(\mathcal{E}_1 \cap \mathcal{E}'_2) \ge \frac{1}{144 d} - \binom{n+d^2-1}{d^2-1} e^{-\delta n / 2}$. $\square$

---

**Proof of Corollary 2.** Suppose $\gamma_d$ satisfies Conjecture 1 for $A_n = J_n$ at some $d \ge 3$. Note first that $\gamma_d \ge 1$: for every $\varepsilon > 0$ and odd $n$, non-emptiness of the interval $[(\gamma_d+\varepsilon)^{-n}, (\gamma_d+\varepsilon)^n]$ inside $(0, \infty)$ forces $\gamma_d + \varepsilon \ge 1$, and sending $\varepsilon \to 0^+$ gives $\gamma_d \ge 1$. If $\gamma_d < e^{\gamma_{\mathrm{Euler}}}$, choose $\varepsilon > 0$ and $\delta \in (0, e^{\gamma_{\mathrm{Euler}}})$ such that $0 < \gamma_d + \varepsilon < e^{\gamma_{\mathrm{Euler}}} - \delta$. Then for every $n \ge 1$, the event in Theorem 1(1) is disjoint from the upper-bound event $\{\|\operatorname{sdet} M(J_n)\|_F^2 / \|\operatorname{sdet} M(\mathbf{1})\|_F^2 \le (\gamma_d + \varepsilon)^n \operatorname{perm}(J_n)\}$, so the probability in Conjecture 1 has $\limsup_{n \to \infty} \le 1 - \frac{1}{144 d} < 1$, a contradiction. Thus $\gamma_d \ge e^{\gamma_{\mathrm{Euler}}}$ for every $d \ge 3$, contradicting $\lim_{d \to \infty} \gamma_d = 1$. $\square$

---

**Proof of Corollary 3.** Fix $d \ge 3$ and suppose some positive sequence $(c_{d, n})$ and constant $\gamma_d < e^{\gamma_{\mathrm{Euler}}/2}$ satisfied the two-sided concentration limit for both $A_n = I_n$ and $A_n = J_n$ (as above, this forces $\gamma_d \ge 1$, so $\gamma_d + \varepsilon > 0$ for every $\varepsilon > 0$). Pick $\varepsilon, \eta > 0$ with $(\gamma_d + \varepsilon)^2 < e^{\gamma_{\mathrm{Euler}} - \eta}$. By Lemma 3.3(2) applied to $A_n = I_n$ ($\operatorname{perm} I_n = 1$), the concentration lower bound at $A_n = I_n$ requires $(\gamma_d + \varepsilon)^{-n} c_{d,n} \le (d^{-1} e^{-\gamma_{\mathrm{Euler}} + \eta})^n$ for all large $n$, hence $c_{d,n} \le (\gamma_d + \varepsilon)^n d^{-n} e^{(-\gamma_{\mathrm{Euler}} + \eta) n}$. Then on the event $\mathcal{E}_1$ of Theorem 1 (which has probability $\ge \frac{1}{144 d}$ for $n \ge 4(d - 1)$),
$$\frac{\|\operatorname{sdet} M(J_n)\|_F^2}{c_{d,n}} \ge \frac{d^{-n} \operatorname{perm}(J_n)}{(\gamma_d + \varepsilon)^n d^{-n} e^{(-\gamma_{\mathrm{Euler}} + \eta) n}} = \left(\frac{e^{\gamma_{\mathrm{Euler}} - \eta}}{\gamma_d + \varepsilon}\right)^n \operatorname{perm}(J_n) > (\gamma_d + \varepsilon)^n \operatorname{perm}(J_n),$$
contradicting that the upper bound for $A_n = J_n$ holds with probability tending to $1$. Finally, when $c_{d,n} = \mathbb{E}[\|\operatorname{sdet} M(\mathbf{1})\|_F^2]$, Moore–Russell Theorem 3 and Lemma 5 (`\label{lem:sd-exact}`, `permanent-arxiv.tex` L404–414, L1031) give $c_{d,n} \ge \frac{1}{d} a_d = \frac{1}{d} \binom{n+d}{n+1} d^{-n} \ge d^{-n}$ for all $n \ge d$ and $d \ge 1$; Lemma 3.3(2) then yields $\|\operatorname{sdet} M(I_n)\|_F^2 / c_{d,n} \le e^{(-\gamma_{\mathrm{Euler}} + \delta) n}$ with probability $1 - o(1)$, forcing $\gamma_d \ge e^{\gamma_{\mathrm{Euler}}}$ for every $d \ge 1$. $\square$

---

### Proposition 4 (Exact Asymptotic Ratio at $d = 1$)
*For $d = 1$, $\frac{1}{n} \ln\!\left(\frac{|\det M(J_n)|^2}{|\det M(\mathbf{1})|^2 \, n!}\right) \xrightarrow{\;p\;} \gamma_{\mathrm{Euler}}$ as $n \to \infty$, so $\gamma_1 \ge e^{\gamma_{\mathrm{Euler}}}$ as well.*

**Proof.** For $d = 1$, $M(J_n)$ has i.i.d. $\mathcal{N}_{\mathbb{C}}(0, 1)$ columns $v_1, \dots, v_n \in \mathbb{C}^n$. By Gram–Schmidt orthogonalization, $|\det M(J_n)|^2 = \prod_{j=1}^n \operatorname{dist}(v_j, \operatorname{span}(v_1, \dots, v_{j-1}))^2$. Conditioned on $v_1, \dots, v_{j-1}$ (which are linearly independent a.s.), unitary invariance of $v_j \sim \mathcal{N}_{\mathbb{C}}(0, I_n)$ implies that the squared projection of $v_j$ onto $\operatorname{span}(v_1, \dots, v_{j-1})^\perp$ (dimension $n - j + 1$) has law $\operatorname{Gamma}(n - j + 1, 1)$, independent of $v_1, \dots, v_{j-1}$. Thus $|\det M(J_n)|^2 \stackrel{d}{=} \prod_{m=1}^n G_m$ with independent $G_m \sim \operatorname{Gamma}(m, 1)$.

By Lemma 3.2(2), $\mathbb{E}[\ln(G_m / m)] = H_{m-1} - \ln m - \gamma_{\mathrm{Euler}} \to 0$ as $m \to \infty$, so the Cesàro mean $\frac{1}{n} \sum_{m=1}^n \mathbb{E}[\ln(G_m / m)] \to 0$. Moreover, differentiating $\ln \Gamma(s + 1) = \ln s + \ln \Gamma(s)$ twice at $s = m$ gives $\operatorname{Var}(\ln G_{m+1}) = (\ln \Gamma)''(m + 1) = (\ln \Gamma)''(m) - m^{-2} = \operatorname{Var}(\ln G_m) - m^{-2}$, so $0 \le \operatorname{Var}(\ln G_m) \le \operatorname{Var}(\ln G_1) < \infty$ (Lemma 3.2(1)). Hence $\operatorname{Var}\!\left(\frac{1}{n} \sum_{m=1}^n \ln(G_m / m)\right) \le \frac{\operatorname{Var}(\ln G_1)}{n} \to 0$, and Chebyshev's inequality gives $\frac{1}{n} \ln\!\left(\frac{|\det M(J_n)|^2}{n!}\right) \xrightarrow{p} 0$. Meanwhile, $|\det M(\mathbf{1})|^2 = \prod_{i=1}^n |\rho_i|^2$ is a product of $n$ i.i.d. $\operatorname{Exp}(1)$ variables, so $\frac{1}{n} \ln |\det M(\mathbf{1})|^2 \xrightarrow{p} -\gamma_{\mathrm{Euler}}$. Subtracting gives the claim (for any coupling of $M(J_n)$ and $M(\mathbf{1})$). $\square$

---

## 6. Exact Verification Summary (`verify.py`)

The accompanying pure-stdlib, exact-arithmetic script `targets/moore-0906.1702-barvinok-sdet-conc/verify.py` (using only `int` and `fractions.Fraction`, with zero `float`, zero `complex`, zero `/` division `ast.Div`, zero negative `ast.Pow`, and zero `random`) independently verifies every algebraic, combinatorial, representation-theoretic, and rational-inequality step of this proof across 7 suites (executed via `.venv/bin/python -B -W error -u targets/moore-0906.1702-barvinok-sdet-conc/verify.py`):

1. **Suite 1 (Lemma 3.1 — Complex Wick & Bargmann–Fock identity):** Exact symbolic monomial verification (using only independent single-entry complex Gaussian moments $\mathbb{E}[Z_{pq}^a \overline{Z_{pq}}^b] = \delta_{a,b} a!$) of $\frac{1}{n!}\sum_{\alpha \in S_n} A_{\alpha(1)}\cdots A_{\alpha(n)} = \frac{1}{n!}\mathbb{E}_Z[Z^n \prod_{k=1}^n \operatorname{tr}(A_k Z^\dagger)]$ on concrete non-commuting rational matrices for $(d, n) \in \{(2, 2), (2, 3), (2, 4), (3, 2)\}$, plus exact radial binomial ratio checks $\frac{(n+d^2-1)!}{n!(d^2-1)!} = \binom{n+d^2-1}{d^2-1}$ for all $d \in \{1, \dots, 6\}$ and $n \in \{1, \dots, 20\}$.
2. **Suite 2 (Lemma 4.1 — Exact Wick expansion & cycle-count identity on $J_n$):** Independent brute-force enumeration of ALL $(n!)^4$ quadruples $(\kappa, \lambda, \mu, \nu) \in S_n^4$ for $n \in \{2, 3\}$, verifying $(-1)^{\kappa\lambda\mu\nu} = +1$, the explicit $\tau$ construction ($\mu = \kappa\tau$, $\nu = \lambda\tau^{-1}$), exact Wick-expanded count $(n!)^2$ for every $k \in \{0, \dots, n\}$, and direct brute-force index contraction over all $d^{2n}$ index tuples matching the cycle-count formula for $n = 2$ and $d \in \{1, 2, 3\}$.
3. **Suite 3 (Lemma 4.2 Steps 1–2 — Exact Schur–Weyl hook projections & odd-$S$ non-positivity):** Explicit construction of the exact rational matrices $\Phi$ and $\Pi_{\Lambda_t}$ (independently via the Murnaghan–Nakayama character formula) on $(\mathbb{Q}^d)^{\otimes n}$ for $(d, n) \in \{(2, 3), (2, 4), (3, 3), (3, 4)\}$ (dimensions up to $81 \times 81$); exact verification of symmetry $\Pi_{\Lambda_t}^T = \Pi_{\Lambda_t}$, idempotency $\Pi_{\Lambda_t}^2 = \Pi_{\Lambda_t}$, mutual orthogonality $\Pi_{\Lambda_t} \Pi_{\Lambda_s} = 0$ ($t \neq s$), exact ranks $\binom{n-1}{t}^2 \binom{n+d-t-1}{n}$, exact $\Phi = \sum_t \frac{(-1)^t}{\binom{n-1}{t}} \Pi_{\Lambda_t}$, exact $\operatorname{tr}(\Phi^2) = \binom{n+d}{n+1} - \binom{d}{n+1}$, exact match of $\operatorname{tr}((\Phi \otimes \Phi)\rho(w_k)(\Phi \otimes \Phi)\rho(w_k))$ with brute-force $n$-cycle counting for $d^{2n} F(k)$, exact non-negativity $T(t_1, t_2; s_1, s_2; k) \ge 0$ (confirming every odd-$S$ term is $\le 0$), and the Hilbert–Schmidt Cauchy–Schwarz bound on every $T(t_1, t_2; s_1, s_2; k)$.
4. **Suite 4 (Lemma 4.2 Step 4 — Exact $G(k)$, $I_{n,k}(c)$, and $\operatorname{Beta}(1, d-1)$ bound):** Exact rational polynomial integration verifying $G(k) = \binom{n+d-1}{n}^2 \int_0^1 I_{n,k}(c)^2 (d-1)(1-c)^{d-2}\, dc$ against explicit matrix traces for $(d, n) \in \{(2, 3), (2, 4), (3, 3), (3, 4)\}$ and all $k \in \{0, \dots, n\}$; exact polynomial symmetry $I_{n,k}(c) = I_{n, n-k}(c)$ and pointwise bounds $I_{n,k}(c) \le (c + \frac{k}{n}(1-c))^k \le (\frac{1+c}{2})^k$ for $2k \le n$ (and hence $\le (\frac{1+c}{2})^{\min(k, n-k)}$ for all $k$ by symmetry) on the rational grid $c \in \{j/20 : 0 \le j \le 20\}$ for $n \in \{4, 7, 10, 14\}$; and exact verification of $\sum_{k=0}^n \int_0^1 I_{n,k}(c)^2 (d-1)(1-c)^{d-2}\, dc \le \frac{8(d-1)}{3(d-2)} \le \frac{16}{3}$ for $d \in \{3, 4, 5, 8\}$ and $n \in \{4, 8, 12, 16\}$.
5. **Suite 5 (Lemma 4.2 Step 3 & Theorem 1 — Exact algebraic & threshold inequalities):** Exact rational polynomial verification of $(1+x)^4 + (1-x)^4 - 2(1-x^2)^4 = 2(10 x^2 - x^4((x^2-2)^2+1))$ and $\frac{1}{2}((1-x)^{-4} + (1+x)^{-4}) - 1 \le \frac{2560}{81} x^2 < 32 x^2$ on $x \in \{j/20 : 1 \le j \le 10\}$; exact check of $\frac{\binom{n+d-t-1}{n}}{\binom{n+d-1}{n}} \le (\frac{d-1}{n})^t$ for $d \in \{3, \dots, 15\}$; exact check of $\frac{16}{3} + 36(d-1) = 36 d - \frac{92}{3} < 36 d$ and $\frac{1}{2d}\binom{n+d}{n+1} > 1$ for all $d \in \{3, \dots, 30\}$ and $n \in \{4(d-1), 4(d-1)+1, 10d\}$.
6. **Suite 6 (Lemma 3.2 & Theorem 1 — Exact certified rational bounds on $\gamma_{\mathrm{Euler}}$, $e^{\gamma_{\mathrm{Euler}}}$, and $4/\pi$):** Exact rational series brackets (for $\ln 2000$, $H_{2000}$, $\exp$, and Machin's formula for $\pi$) certifying $\frac{577}{1000} < \gamma_{\mathrm{Euler}} < \frac{578}{1000}$, $\frac{17805}{10000} < e^{\gamma_{\mathrm{Euler}}} < \frac{1783}{1000}$, $\frac{1334}{1000} < e^{\gamma_{\mathrm{Euler}}/2}$, and $\frac{1273}{1000} < \frac{4}{\pi} < \frac{1274}{1000}$.
7. **Suite 7 (Self-AST Purity Audit):** Self-AST verification confirming pure stdlib imports (`ast`, `fractions`, `itertools`, `math`, `pathlib`) only, zero `float`, zero `complex`, zero `ast.Div` (`/`), zero negative `ast.Pow`, and zero `random`.
