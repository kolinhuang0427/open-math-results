# Product-Biased Fourier Entropy–Influence for Weighted Linear Threshold Functions and Read-Once Threshold Formulas

**Target:** Y. Shmalo, *Fourier entropy of threshold functions and their compositions*, `arXiv:2610.16069v1` [cs.IT] (12 Oct 2026), Section 9.2 (*The product-measure question for weighted thresholds*, lines 2480–2486); cf. R. O'Donnell and L.-Y. Tan, `arXiv:1304.1347v1` (ICALP 2013), Conjecture 1.

**Status label:** `written proof, internally audited` *(full pure-stdlib exact `Decimal`/`Fraction` verification in `verify.py` and independent from-scratch `notes/check-37-verify.py`, strictly blind Pro audit PASS in `AUDIT.md`, and Gate 3 novelty PASS; internal audit and verification are not external peer review, and not yet formalized in Lean 4).*

---

## 1. Main Results and Overview

Let $r \ge 1$ and let $\mu = \bigotimes_{i=1}^r \mathrm{Bern}(q_i)$ be a product probability measure on $\{0, 1\}^r$ with parameters $q_i \in [0, 1]$. For any degenerate coordinate $q_i \in \{0, 1\}$, $y_i$ is deterministic almost surely and restricting $y_i$ to its constant value preserves the function almost surely as a weighted linear threshold function on fewer variables with identical Fourier quantities; hence we assume without loss of generality that $q_i \in (0, 1)$ for all $i \in [r]$.

Set $\sigma_i^2 := 4 q_i(1 - q_i) \in (0, 1]$ and $\sigma_S^2 := \prod_{i \in S} \sigma_i^2$ for $S \subseteq [r]$ (with $\sigma_\emptyset^2 = 1$). The $\mu$-orthonormal Fourier basis $\{\phi_S\}_{S \subseteq [r]}$ on $L^2(\{0, 1\}^r, \mu)$ is defined by $\phi_S(y) := \prod_{i \in S} \phi_i(y_i)$, where
$$ \phi_i(1) = \sqrt{\frac{1 - q_i}{q_i}}, \qquad \phi_i(0) = -\sqrt{\frac{q_i}{1 - q_i}}. $$
For $f : \{0, 1\}^r \to \{-1, 1\}$ with $\mu$-biased Fourier expansion $f = \sum_{S \subseteq [r]} \widehat{f}_\mu(S) \phi_S$ and $P(S) := \widehat{f}_\mu(S)^2$, recall from Shmalo (`arXiv:2610.16069v1`, Section 6.1) and O'Donnell–Tan (`arXiv:1304.1347v1`):
$$ \I_i(f) := \sum_{S \ni i} P(S), \qquad \I_\mu(f) := \sum_{i=1}^r \I_i(f) = \sum_{S \subseteq [r]} |S| P(S), \qquad \Var_\mu(f) := \sum_{S \neq \emptyset} P(S), $$
$$ \Delta_\mu(f) := \I_\mu(f) - \Var_\mu(f) = \sum_{|S| \ge 2} (|S| - 1) P(S), $$
$$ \HH_\mu^+(f) := \sum_{S \neq \emptyset} P(S) \log_2 \frac{\sigma_S^2}{P(S)}, \qquad \mathcal{E}_\mu(f) := (\ln 2) \HH_\mu^+(f) = \sum_{S \neq \emptyset} P(S) \ln \frac{\sigma_S^2}{P(S)}, $$
with the standard convention $0 \ln 0 = 0$. Note that for a constant function, $\HH_\mu^+(f) = \mathcal{E}_\mu(f) = \I_\mu(f) = \Var_\mu(f) = \Delta_\mu(f) = 0$.

A Boolean function $f : \{0, 1\}^r \to \{-1, 1\}$ is a *weighted linear threshold function (LTF)* if there exist real weights $w_1, \dots, w_r \in \mathbb{R}$ and a threshold $\theta \in \mathbb{R}$ such that $f(y) = 1$ when $\sum_{i=1}^r w_i y_i \ge \theta$ and $f(y) = -1$ otherwise (strict inequalities $>$ define the exact same class on the finite cube $\{0, 1\}^r$).

### Main Theorems

> **Theorem 1 (Product-Biased $\mathrm{FEI}^+$ for Weighted LTFs — Resolution of Shmalo `2610.16069v1` §9.2).**
> For every $r \ge 1$, every weighted linear threshold function $f : \{0, 1\}^r \to \{-1, 1\}$, and every product probability measure $\mu = \bigotimes_{i=1}^r \mathrm{Bern}(q_i)$ on $\{0, 1\}^r$:
> $$ \mathcal{E}_\mu(f) \;\le\; 43.73 \cdot \I_\mu(f) \qquad \text{and} \qquad \HH_\mu^+(f) \;\le\; 253 \bigl(\I_\mu(f) - \Var_\mu(f)\bigr). $$

> **Theorem 2 (Universal Weak-to-Strong Peeling Upgrade for Monotone Classes).**
> Let $\mathcal{C}$ be any class of monotone Boolean functions closed under single-coordinate restrictions ($y_i \mapsto 0$ and $y_i \mapsto 1$). If there exists $A > 0$ such that $\mathcal{E}_\mu(f) \le A \cdot \I_\mu(f)$ for all $f \in \mathcal{C}$ and all product measures $\mu$, then
> $$ \mathcal{E}_\mu(f) \;\le\; \max(4 A,\; 5 + \ln 6) \cdot \Delta_\mu(f) \qquad \forall f \in \mathcal{C}, \; \forall \mu. $$

> **Corollary 3 (FEI and $\mathrm{FEI}^+$ for Read-Once Weighted-LTF + Parity Formulas).**
> Every read-once formula $F$ of unrestricted depth and fan-in built from arbitrary weighted linear threshold gates (with arbitrary real weights, thresholds, and input/output negations) and parity gates satisfies
> $$ \HH_\mu^+(F) \;\le\; 253 \, \Delta_\mu(F) $$
> under every product measure $\mu$ on its input variables. In particular, under the uniform measure on $\{0, 1\}^n$,
> $$ \HH(F) \;\le\; 253 \, \I(F) \qquad \text{and} \qquad \HH^+(F) \;\le\; 253 \bigl(\I(F) - \Var(F)\bigr). $$
> This removes the balance assumption on weighted internal gates in Shmalo's Corollary 7.4 (`comp:hybrid`) and improves Shmalo's constant $744$ for symmetric threshold formulas by nearly a factor of $3$.

> **Proposition 4 (Obstruction to Shmalo's Section 6 Proof Architecture).**
> There exists an explicit family of weighted linear threshold functions $f_s$ on $2s$ variables and product measures $\mu_s$ (the *Diagonal-Pair Weighted LTFs*) with $\alpha_s = \Pr_{\mu_s}[f_s = 1] \to 0$ such that:
> 1. $\alpha_s \, \mathrm{TC}(\mu_{A_s}) / \I_{\mu_s}(f_s) = \frac{1}{8}\ln s + \Theta(1) \to +\infty$, where $\mathrm{TC}(\mu_A)$ is the total correlation of $\mu$ conditioned on $A = \{f = 1\}$;
> 2. Shmalo's Section 6 normalization-credit quantity (`bias:credit`) satisfies
>    $$ \frac{V_s \ln(1/V_s) - \sum_{i=1}^{2s} \I_i(f_s) \ln^+(4\rho_i / V_s)}{\I_{\mu_s}(f_s)} \;=\; \frac{1}{2}\ln s - O(1) \longrightarrow +\infty; $$
> 3. yet $\HH_{\mu_s}^+(f_s) / \Delta_{\mu_s}(f_s) \to 2$.
>
> Consequently, no level-$k$ product spectral reference measure normalizing by $V$ (as in Section 6 of `arXiv:2610.16069v1`) can establish Theorem 1.

### Proof Roadmap

Instead of building a global level-$k$ spectral reference measure (which fails on Proposition 4), we induct on the number of variables $r$ by **peeling the heaviest-weight coordinate** $y_1$ ($w_1 \ge w_2 \ge \dots \ge w_r > 0$).

1. **Exact Peeling + Universal Scalar Lemma (Section 2, Lemma 1):** Peeling coordinate $1$ yields $\Delta_1 \mathcal{E}_\mu(f) \le (5 + \ln 2) J_1(f) + \I_1(f) \Phi_1(f, \mu')$, where
   $$ \Phi_1(f, \mu') := \frac{1}{\rho_1} \sum_{B \neq \emptyset} \widehat{d_1}(B)^2 \ln\!\left(1 + \frac{\widehat{m_1}(B)^2}{\widehat{d_1}(B)^2}\right) $$
   is completely independent of $q_1$.
2. **Universal Weak-to-Strong Upgrade (Section 2, Theorem 2):** When any coordinate has $\rho_i \ge 1/2$, Jensen's inequality bounds $\Phi_i$ directly by $\ln 3$, yielding $\Delta_i \mathcal{E}_\mu(f) \le (5 + \ln 6) J_i(f)$. When all $\rho_i < 1/2$, $\Delta_\mu(f) \ge \frac{1}{4}\I_\mu(f)$. Induction upgrades weak biased FEI to strong biased $\mathrm{FEI}^+$ for any restriction-closed monotone class.
3. **Variational Noise-Operator Bound + Biased Small-Volume Peres (Section 3, Lemmas 2–3):** Introducing the resampling weight $\lambda(B) = (1 - (1-\eta)^{|B|})^{-1}$ bounds $\Phi_1 \le \ln(1 + \mathrm{NS}_\eta(m_1)/\rho_1) + \ln 2 + \E_{\nu_1}[\ln^+(1/(\eta |B|))]$. A 10-line product-measure adaptation of Peres's block coupling combined with the level-1 inequality proves $\mathrm{NS}_\eta(g) \le 4 \alpha \sqrt{\eta \ln(e/\alpha)}$ for every weighted LTF $g$ of minority probability $\alpha$ under every product measure. Choosing $\eta = \min(1, \rho_1^2 / (\alpha^2 \ln(e/\alpha)))$ makes the first term $\le \ln 13$.
4. **1D Anti-Concentration and Exponential-Tilt Ratio (Section 4, Lemmas 4–6):** To bound the spectral degree tail $\E_{\nu_1}[\ln^+(1/(\eta|B|))]$, we prove three self-contained 1D theorems for sums $S = \sum_{j=1}^m w_j Z_j$ of independent weighted Bernoullis with $0 \le w_j \le L$:
   - **Lemma 4 (Esseen Anti-Concentration):** $\Pr[a \le S < a + L] \le 4 / \sqrt{1 + \Var(S)/L^2}$.
   - **Lemma 5 (Central Unit-Interval Lower Bound):** $\Pr[\mu_S - L/2 \le S < \mu_S + L/2] \ge c_0 / \sqrt{1 + \Var(S)/L^2}$ with $c_0 = 1/552$, via covariance with a $1$-Lipschitz ramp and elementary exponential moment bounds.
   - **Lemma 6 (Exponential-Tilt Ratio):** When $\E[S] = \theta - 1/2$ ($L = 1$) and $\lambda \ge 1$,
     $$ \frac{\E[e^{-\lambda(S-\theta)} \mathbf{1}_{\theta - 1 \le S < \theta}]}{\E[e^{-\lambda(S-\theta)} \mathbf{1}_{S \ge \theta}]} \;\ge\; c_F e^{\lambda/16}, \qquad c_F = \frac{1}{10000}, $$
     proved by splitting coordinates at weight $1/8$: big weights ($w_j \ge 1/8$) are handled by single-bit flip reversibility, and small weights ($w_j < 1/8$) by scale-$1/4$ and scale-$1/8$ applications of Lemmas 4–5.
5. **Assembly (Section 5):** Combining Lemmas 3–6 across the bounded-tilt regime ($\lambda_0 \le 1$) and large-tilt regime ($\lambda_0 > 1$, split by $\mu_W = \E_{R_{\lambda_0}}[W_{\mu'}(Y)] \gtrless 10\lambda_0 + 100$) proves $\Phi_1(f, \mu') \le 38.027$, whence $\Delta_1 \mathcal{E}_\mu(f) \le 43.720 \, \I_1(f)$ and by induction $\mathcal{E}_\mu(f) \le 43.720 \, \I_\mu(f)$. Theorem 2 then yields $\HH_\mu^+(f) \le 253 \, \Delta_\mu(f)$.

---

## 2. Single-Coordinate Peeling, the Universal Scalar Lemma, and Theorem 2

Let $f : \{0, 1\}^r \to \{-1, 1\}$ be any Boolean function and fix a coordinate $i \in [r]$ with bias $q = q_i \in (0, 1)$ and $\sigma_i^2 = 4 q(1 - q)$. Write $\mu' = \bigotimes_{j \neq i} \mathrm{Bern}(q_j)$, and define the restrictions $f^+(y') := f(y_i = 1, y')$ and $f^-(y') := f(y_i = 0, y')$ on $\{0, 1\}^{[r] \setminus \{i\}}$. Let
$$ d_i := \frac{f^+ - f^-}{2}, \qquad m_i := \frac{f^+ + f^-}{2}, \qquad \rho_i := \E_{\mu'}[d_i]. $$
When $f$ is monotone increasing in coordinate $i$, we have $d_i \in \{0, 1\}$, $m_i \in \{-1, 0, +1\}$, $d_i \cdot m_i \equiv 0$, and $\rho_i = \Pr_{\mu'}[f^+ > f^-] \in [0, 1]$.

### Exact Peeling Identities

For every subset $B \subseteq [r] \setminus \{i\}$, let $a_B := \widehat{f^+}_{\mu'}(B)$ and $b_B := \widehat{f^-}_{\mu'}(B)$. Expanding $f(y_i, y') = (q f^+(y') + (1-q) f^-(y')) + \sqrt{q(1-q)} (f^+(y') - f^-(y')) \phi_i(y_i)$ yields the exact Fourier identities
$$ \widehat{f}_\mu(B) = \bar{c}_B := q a_B + (1 - q) b_B, \qquad \widehat{f}_\mu(B \cup \{i\}) = d_B := \sqrt{q(1 - q)} (a_B - b_B). $$
Note the algebraic identity
$$ \bar{c}_B^2 + d_B^2 = q a_B^2 + (1 - q) b_B^2 \qquad \forall B \subseteq [r] \setminus \{i\}. $$
Since $a_B - b_B = 2 \widehat{d_i}(B)$ and $a_B + b_B = 2 \widehat{m_i}(B)$, we also have $d_B^2 = \sigma_i^2 \widehat{d_i}(B)^2$. At $B = \emptyset$, $\widehat{d_i}(\emptyset) = \rho_i$, so $P(\{i\}) = d_\emptyset^2 = \sigma_i^2 \rho_i^2$. Summing over $B$ gives:
1. **Influence:** $\I_i(f) = \sum_B d_B^2 = \sigma_i^2 \E_{\mu'}[d_i^2]$ (which equals $\sigma_i^2 \rho_i$ when $d_i \in \{0, 1\}$), and
   $$ \I_\mu(f) = q \I_{\mu'}(f^+) + (1 - q) \I_{\mu'}(f^-) + \I_i(f). $$
2. **Variance and Deficit:** Summing $\bar{c}_B^2 + d_B^2 = q a_B^2 + (1-q) b_B^2$ over all $B \neq \emptyset$ and adding $P(\{i\})$ gives $\Var_\mu(f) = q \Var_{\mu'}(f^+) + (1-q) \Var_{\mu'}(f^-) + P(\{i\})$. Subtracting from the influence identity yields
   $$ \Delta_\mu(f) = q \Delta_{\mu'}(f^+) + (1 - q) \Delta_{\mu'}(f^-) + J_i(f), $$
   where $J_i(f) := \I_i(f) - P(\{i\}) = \sum_{B \neq \emptyset} d_B^2 = \sigma_i^2 \Var_{\mu'}(d_i)$ (which equals $\sigma_i^2 \rho_i(1 - \rho_i)$ when $d_i \in \{0, 1\}$).
3. **Corrected Entropy Drop:** Define $\Delta_i \mathcal{E}_\mu(f) := \mathcal{E}_\mu(f) - q \mathcal{E}_{\mu'}(f^+) - (1 - q) \mathcal{E}_{\mu'}(f^-)$. For each $B \neq \emptyset$, the terms involving $\ln(\sigma_B^2)$ cancel identically because $\bar{c}_B^2 + d_B^2 = q a_B^2 + (1 - q) b_B^2$. The singleton $S = \{i\}$ ($B = \emptyset$) contributes $P(\{i\}) \ln(\sigma_i^2 / P(\{i\})) = 2 \sigma_i^2 \rho_i^2 \ln(1 / |\rho_i|)$. Thus
   $$ \Delta_i \mathcal{E}_\mu(f) = 2 \sigma_i^2 \rho_i^2 \ln \frac{1}{|\rho_i|} + \sum_{B \neq \emptyset} D_B(a_B, b_B, q), $$
   where for $a, b \in \mathbb{R}$ and $q \in (0, 1)$ with $\bar{c} = q a + (1-q) b$ and $d^2 = q(1-q)(a - b)^2$:
   $$ D_B(a, b, q) := -\bar{c}^2 \ln(\bar{c}^2) + d^2 \ln \frac{4 q(1-q)}{d^2} + q a^2 \ln(a^2) + (1 - q) b^2 \ln(b^2). $$

### Lemma 1 (Universal Scalar Lemma)

> **Lemma 1.** For all $a, b \in \mathbb{R}$ and all $q \in (0, 1)$, with $\bar{c} = q a + (1 - q) b$ and $d^2 = q(1 - q)(a - b)^2$,
> $$ D_B(a, b, q) \;\le\; d^2 \left( 3 + \ln 2 + \ln\!\left(1 + \frac{(a + b)^2}{(a - b)^2}\right) \right), $$
> where the right-hand side is interpreted as $0$ when $a = b$.

**Proof.** If $a = b$, then $\bar{c} = a = b$ and $d^2 = 0$, so both sides equal $0$. Assume $a \neq b$. Both $D_B(a, b, q)$ and $d^2$ are positively homogeneous of degree $2$ in $(a, b)$: multiplying $(a, b)$ by $\lambda > 0$ changes $D_B$ by $\lambda^2 \ln(\lambda^2)(-\bar{c}^2 - d^2 + q a^2 + (1-q) b^2) = 0$. Scaling $(a, b)$ so that $a^2 + b^2 = 1$, we have $a, b \in [-1, 1]$ and $\bar{c} \in [-1, 1]$.

Consider $h(x) := x^2 \ln(x^2) - 3 x^2$ for $x \in [-1, 1]$ (with $h(0) = 0$). Then $h \in C^1([-1, 1])$ with $h'(x) = 2 x \ln(x^2) - 4 x$ (and $h'(0) = 0$), and for every $x \in [-1, 1] \setminus \{0\}$,
$$ h''(x) = 2 \ln(x^2) \;\le\; 0. $$
Hence $h$ is concave on $[-1, 1]$. By Jensen's inequality, $q h(a) + (1 - q) h(b) \le h(\bar{c})$, which rearranges to
$$ q a^2 \ln(a^2) + (1 - q) b^2 \ln(b^2) - \bar{c}^2 \ln(\bar{c}^2) \;\le\; 3\bigl(q a^2 + (1 - q) b^2 - \bar{c}^2\bigr) \;=\; 3 d^2. $$
Since $d^2 / (4 q(1 - q)) = (a - b)^2 / 4$ and $a^2 + b^2 = 1$, adding $d^2 \ln(4 / (a - b)^2)$ to both sides gives
$$ D_B(a, b, q) \;\le\; d^2 \left(3 + \ln \frac{4(a^2 + b^2)}{(a - b)^2}\right) \;=\; d^2 \left(3 + \ln 2 + \ln\!\left(1 + \frac{(a + b)^2}{(a - b)^2}\right)\right), $$
using the identity $2(a^2 + b^2) = (a + b)^2 + (a - b)^2$. $\blacksquare$

### Consequence for Monotone Functions and Proof of Theorem 2

When $f$ is monotone increasing in coordinate $i$ and $0 < \rho_i < 1$, the elementary bound $\ln(1/\rho_i) \le (1 - \rho_i)/\rho_i$ gives $2 \sigma_i^2 \rho_i^2 \ln(1/\rho_i) \le 2 \sigma_i^2 \rho_i(1 - \rho_i) = 2 J_i(f)$. Substituting $a_B + b_B = 2 \widehat{m_i}(B)$, $a_B - b_B = 2 \widehat{d_i}(B)$, and $d_B^2 = \sigma_i^2 \widehat{d_i}(B)^2$ into Lemma 1 and summing over $B \neq \emptyset$ yields:
$$ \Delta_i \mathcal{E}_\mu(f) \;\le\; (5 + \ln 2) J_i(f) + \sigma_i^2 \sum_{B \neq \emptyset} \widehat{d_i}(B)^2 \ln\!\left(1 + \frac{\widehat{m_i}(B)^2}{\widehat{d_i}(B)^2}\right) \;=\; (5 + \ln 2) J_i(f) + \I_i(f) \cdot \Phi_i(f, \mu'), \tag{1} $$
where
$$ \Phi_i(f, \mu') := \frac{1}{\rho_i} \sum_{B \neq \emptyset} \widehat{d_i}(B)^2 \ln\!\left(1 + \frac{\widehat{m_i}(B)^2}{\widehat{d_i}(B)^2}\right). \tag{2} $$
Notice that $\Phi_i(f, \mu')$ does **not** depend on $q_i$.

**Proof of Theorem 2.** We proceed by induction on the number of variables $r$, proving $\mathcal{E}_\mu(f) \le C_* \Delta_\mu(f)$ where $C_* := \max(4 A, 5 + \ln 6)$. For $r = 0$ (constant functions), $\mathcal{E}_\mu(f) = 0 = \Delta_\mu(f)$.

Let $r \ge 1$, $f \in \mathcal{C}$, and $\mu = \bigotimes_{i=1}^r \mathrm{Bern}(q_i)$.

*Case 1:* $\rho_i < 1/2$ for all $i \in [r]$. Since $f$ is monotone, $P(\{i\}) = \sigma_i^2 \rho_i^2 = \rho_i \I_i(f)$, so $J_i(f) = \I_i(f)(1 - \rho_i) \ge \frac{1}{2} \I_i(f)$ for every $i$. Moreover,
$$ \Delta_\mu(f) = \sum_{|S| \ge 2} (|S| - 1) P(S) \;\ge\; \frac{1}{2} \sum_{|S| \ge 2} |S| P(S) \;=\; \frac{1}{2} \sum_{i=1}^r J_i(f) \;\ge\; \frac{1}{4} \I_\mu(f). $$
By hypothesis, $\mathcal{E}_\mu(f) \le A \cdot \I_\mu(f) \le 4 A \cdot \Delta_\mu(f) \le C_* \Delta_\mu(f)$.

*Case 2:* There exists $i \in [r]$ with $\rho_i \ge 1/2$. Set $\varepsilon := 1 - \rho_i \in [0, 1/2]$. If $\varepsilon = 0$, then $f^+ \equiv 1$ and $f^- \equiv -1$, so $f(y) = 2 y_i - 1$ is a dictator and $\mathcal{E}_\mu(f) = 0 = \Delta_\mu(f)$. Suppose $0 < \varepsilon \le 1/2$. Define the indicator functions $u := \mathbf{1}[f^- = 1]$ and $v := \mathbf{1}[f^+ = -1]$, with expectations $\varepsilon_u := \E_{\mu'}[u]$ and $\varepsilon_v := \E_{\mu'}[v]$. By monotonicity, $f^- = 1 \implies f^+ = 1$, so $u \cdot v \equiv 0$, $d_i = 1 - u - v$, $\varepsilon_u + \varepsilon_v = \varepsilon$, and $m_i = u - v$. Therefore:
$$ \Var_{\mu'}(d_i) = \varepsilon(1 - \varepsilon), \qquad \Var_{\mu'}(m_i) = (\varepsilon_u + \varepsilon_v) - (\varepsilon_u - \varepsilon_v)^2 = \varepsilon(1 - \varepsilon) + 4 \varepsilon_u \varepsilon_v. $$
Since $4 \varepsilon_u \varepsilon_v \le (\varepsilon_u + \varepsilon_v)^2 = \varepsilon^2$ and $\varepsilon \le 1/2$, we obtain
$$ \frac{\Var_{\mu'}(m_i)}{\Var_{\mu'}(d_i)} \;\le\; 1 + \frac{\varepsilon}{1 - \varepsilon} \;=\; \frac{1}{1 - \varepsilon} \;\le\; 2. $$
Applying Jensen's inequality to the concave function $t \mapsto \ln(1 + t)$ with probability weights $\widehat{d_i}(B)^2 / \Var_{\mu'}(d_i)$ ($B \neq \emptyset$) in (1) gives
$$ \Delta_i \mathcal{E}_\mu(f) \;\le\; (5 + \ln 2) J_i(f) + \sigma_i^2 \Var_{\mu'}(d_i) \ln\!\left(1 + \frac{\Var_{\mu'}(m_i)}{\Var_{\mu'}(d_i)}\right) \;\le\; (5 + \ln 2 + \ln 3) J_i(f) \;=\; (5 + \ln 6) J_i(f). $$
Since $f^+, f^- \in \mathcal{C}$ have $r - 1$ variables, the induction hypothesis gives $\mathcal{E}_{\mu'}(f^\pm) \le C_* \Delta_{\mu'}(f^\pm)$, whence
$$ \mathcal{E}_\mu(f) = q_i \mathcal{E}_{\mu'}(f^+) + (1 - q_i) \mathcal{E}_{\mu'}(f^-) + \Delta_i \mathcal{E}_\mu(f) \;\le\; C_* \bigl(q_i \Delta_{\mu'}(f^+) + (1 - q_i) \Delta_{\mu'}(f^-) + J_i(f)\bigr) \;=\; C_* \Delta_\mu(f). \quad \blacksquare $$

---

## 3. Variational Noise-Operator Bound and Biased Small-Volume Peres Theorem

For any product measure $\mu'$ on $\{0, 1\}^m$ and $\eta \in (0, 1]$, we say a pair of random vectors $(Y, Z)$ is *$\eta$-correlated under $\mu'$* if $Y \sim \mu'$ and $Z$ is formed from $Y$ by independently resampling each coordinate $j \in [m]$ from $\mu'_j$ with probability $\eta$ (and keeping $Z_j = Y_j$ with probability $1 - \eta$). Recall the standard Bonami–Beckner noise identity: for every $g \in L^2(\{0, 1\}^m, \mu')$,
$$ \E[g(Y) g(Z)] = \sum_{B \subseteq [m]} (1 - \eta)^{|B|} \widehat{g}_{\mu'}(B)^2, \qquad \frac{1}{2} \E\!\left[(g(Y) - g(Z))^2\right] = \sum_{B \neq \emptyset} \bigl(1 - (1 - \eta)^{|B|}\bigr) \widehat{g}_{\mu'}(B)^2. $$

### Lemma 2 (Variational Noise-Operator Bound for $\Phi_1$)

> **Lemma 2.** Let $f : \{0, 1\}^r \to \{-1, 1\}$ be monotone in coordinate $1$ with $0 < \rho_1 < 1$, and define the sub-probability measure $\nu_1(B) := \widehat{d_1}(B)^2 / \rho_1$ on nonempty $B \subseteq \{2, \dots, r\}$ (total mass $\tau_1 = 1 - \rho_1 \le 1$). For every $\eta \in (0, 1]$, letting $(Y, Z)$ be $\eta$-correlated under $\mu'$,
> $$ \Phi_1(f, \mu') \;\le\; \ln\!\left(1 + \frac{\Pr_{\mu'}[f^+(Y) \neq f^+(Z)] + \Pr_{\mu'}[f^-(Y) \neq f^-(Z)]}{\rho_1}\right) + \ln 2 + \sum_{B \neq \emptyset} \nu_1(B) \ln^+ \frac{1}{\eta |B|}. $$

**Proof.** For every $B \neq \emptyset$, set $\lambda(B) := (1 - (1 - \eta)^{|B|})^{-1} \ge 1$. For any $x \ge 0$ and $\lambda \ge 1$, $\ln(1 + x) \le \ln(1 + x/\lambda) + \ln \lambda$, so
$$ \Phi_1(f, \mu') = \sum_{B \neq \emptyset} \nu_1(B) \ln\!\left(1 + \frac{\widehat{m_1}(B)^2}{\rho_1 \nu_1(B)}\right) \;\le\; \sum_{B \neq \emptyset} \nu_1(B) \ln\!\left(1 + \frac{\widehat{m_1}(B)^2}{\rho_1 \lambda(B) \nu_1(B)}\right) + \sum_{B \neq \emptyset} \nu_1(B) \ln \lambda(B). $$
For the first sum, concavity of $t \mapsto \ln(1 + t)$ and the fact that $\tau \ln(1 + A/\tau)$ is increasing in $\tau \in (0, 1]$ give
$$ \sum_{B \neq \emptyset} \nu_1(B) \ln\!\left(1 + \frac{\widehat{m_1}(B)^2}{\rho_1 \lambda(B) \nu_1(B)}\right) \;\le\; \tau_1 \ln\!\left(1 + \frac{1}{\tau_1 \rho_1} \sum_{B \neq \emptyset} \frac{\widehat{m_1}(B)^2}{\lambda(B)}\right) \;\le\; \ln\!\left(1 + \frac{\frac{1}{2}\E[(m_1(Y) - m_1(Z))^2]}{\rho_1}\right). $$
Since $m_1 = (f^+ + f^-)/2$ and $f^\pm \in \{-1, 1\}$, we have $(m_1(Y) - m_1(Z))^2 \le \frac{1}{2}(f^+(Y) - f^+(Z))^2 + \frac{1}{2}(f^-(Y) - f^-(Z))^2 = 2 \cdot \mathbf{1}[f^+(Y) \neq f^+(Z)] + 2 \cdot \mathbf{1}[f^-(Y) \neq f^-(Z)]$, giving the first term.

For the second sum, for all $\eta \in (0, 1]$ and $k \ge 1$, $(1 - \eta)^k \le e^{-\eta k}$, and $1 - e^{-x} \ge (1 - e^{-1})\min(1, x) > \frac{1}{2}\min(1, x)$ for all $x > 0$. Hence $\ln \lambda(B) \le \ln 2 + \ln^+(1/(\eta |B|))$, and $\sum_{B \neq \emptyset} \nu_1(B) \le 1$. $\blacksquare$

### Lemma 3 (Biased Small-Volume Peres Theorem)

> **Lemma 3.** Let $g : \{0, 1\}^m \to \{-1, 1\}$ be a weighted LTF, $\mu'$ any product measure on $\{0, 1\}^m$, $\alpha := \min(\Pr_{\mu'}[g = 1], \Pr_{\mu'}[g = -1]) \in (0, 1/2]$, and $\eta \in (0, 1]$. For $\eta$-correlated $(Y, Z)$ under $\mu'$,
> $$ \Pr_{\mu'}[g(Y) \neq g(Z)] \;\le\; 4 \cdot \alpha \sqrt{\eta \ln \frac{e}{\alpha}}. $$

**Proof.** If $\eta > 1/2$, then $\Pr[g(Y) \neq g(Z)] \le 2\alpha$ (since $g(Y) \neq g(Z)$ requires either $g(Y)$ or $g(Z)$ to take the minority value), while $4 \alpha \sqrt{\eta \ln(e/\alpha)} \ge 4 \alpha \sqrt{\frac{1}{2} \cdot 1} > 2\alpha$.

Assume $0 < \eta \le 1/2$, and set $k := \lfloor 1/\eta \rfloor \ge 2$ and $\eta' := 1/k \in [\eta, 2\eta]$ (since $k \ge 2 \implies 1/k \le 2/(k+1) < 2\eta$). Because $\Pr[g(Y) \neq g(Z)] = \frac{1}{2} \sum_{B \neq \emptyset} \widehat{g}(B)^2 (1 - (1-\eta)^{|B|})$ is nondecreasing in $\eta$, it suffices to bound $\Pr[g(Y) \neq g(Z')]$ at resampling rate $\eta' = 1/k$.

Sample two independent draws $Y, Y' \sim \mu'$ and independently assign each coordinate $j \in [m]$ uniformly at random to one of $k$ blocks $B_1, \dots, B_k$. For $\varepsilon \in \{-1, +1\}^k$, define $X(\varepsilon) \in \{0, 1\}^m$ by setting $X(\varepsilon)_{B_t} := Y_{B_t}$ when $\varepsilon_t = -1$ and $X(\varepsilon)_{B_t} := Y'_{B_t}$ when $\varepsilon_t = +1$. If $\varepsilon \sim \mathrm{Unif}(\{-1, +1\}^k)$ and $t \sim \mathrm{Unif}([k])$ independently, then $(X(\varepsilon), X(\varepsilon^{\oplus t}))$ has the exact $(1/k)$-correlated distribution under $\mu'$.

Assume WLOG (replacing $g$ by $-g$ if needed) that $\Pr_{\mu'}[g = 1] = \alpha$. Conditional on $\omega = (Y, Y', B_1, \dots, B_k)$, define $A_\omega : \{-1, +1\}^k \to \{0, 1\}$ by $A_\omega(\varepsilon) := \mathbf{1}[g(X(\varepsilon)) = 1]$, and let $p_\omega := \E_\varepsilon[A_\omega(\varepsilon)] \in [0, 1]$. Since $g(x) = 2\mathbf{1}[\sum_{j=1}^m w_j x_j \ge \theta] - 1$,
$$ \sum_{j=1}^m w_j X(\varepsilon)_j = \sum_{t=1}^k \frac{S(Y_{B_t}) + S(Y'_{B_t})}{2} + \sum_{t=1}^k \frac{S(Y'_{B_t}) - S(Y_{B_t})}{2} \varepsilon_t $$
is an affine function of $\varepsilon$; thus $A_\omega$ is an LTF on $\{-1, +1\}^k$ and in particular is **unate**. Therefore its $t$-th uniform influence satisfies $\I_t(A_\omega) := \Pr_\varepsilon[A_\omega(\varepsilon) \neq A_\omega(\varepsilon^{\oplus t})] = 2 |\widehat{A_\omega}(\{t\})|$.

We invoke the standard level-$1$ inequality on $\{-1, +1\}^k$: if $p_\omega > 0$, let $U_A$ be uniform on $A_\omega^{-1}(1)$ and $U$ uniform on $\{-1, +1\}^k$. Superadditivity of KL divergence against a product measure and Pinsker's inequality ($D_{\rm KL}(\mathrm{Bern}(\frac{1+x}{2}) \| \mathrm{Bern}(\frac{1}{2})) \ge \frac{1}{2} x^2$) give
$$ \ln \frac{1}{p_\omega} = D_{\rm KL}(U_A \| U) \;\ge\; \sum_{t=1}^k D_{\rm KL}\bigl(U_A^{(t)} \,\big\|\, \mathrm{Unif}(\{-1,+1\})\bigr) \;\ge\; \frac{1}{2} \sum_{t=1}^k \left(\frac{\widehat{A_\omega}(\{t\})}{p_\omega}\right)^2, $$
so $\sum_{t=1}^k \widehat{A_\omega}(\{t\})^2 \le 2 p_\omega^2 \ln(1/p_\omega) \le 2 p_\omega^2 \ln(e/p_\omega)$ (which also holds at $p_\omega = 0$). By Cauchy–Schwarz,
$$ \Pr_{\varepsilon, t}\bigl[A_\omega(\varepsilon) \neq A_\omega(\varepsilon^{\oplus t})\bigr] = \frac{1}{k} \sum_{t=1}^k 2 |\widehat{A_\omega}(\{t\})| \;\le\; \frac{2}{\sqrt{k}} \sqrt{\sum_{t=1}^k \widehat{A_\omega}(\{t\})^2} \;\le\; \frac{2\sqrt{2}}{\sqrt{k}} \, \psi(p_\omega), $$
where $\psi(p) := p \sqrt{\ln(e/p)}$ for $p \in (0, 1]$ and $\psi(0) = 0$. One checks $\psi''(p) = -\frac{1}{2p\sqrt{\ln(e/p)}} - \frac{1}{4p(\ln(e/p))^{3/2}} < 0$ on $(0, 1)$, so $\psi$ is concave on $[0, 1]$. Taking expectation over $\omega$ (noting $\E_\omega[p_\omega] = \alpha$) and applying Jensen's inequality gives
$$ \Pr_{\mu'}[g(Y) \neq g(Z)] \;\le\; \frac{2\sqrt{2}}{\sqrt{k}} \, \E_\omega[\psi(p_\omega)] \;\le\; \frac{2\sqrt{2}}{\sqrt{k}} \, \psi(\alpha) \;\le\; 4 \, \alpha \sqrt{\eta \ln \frac{e}{\alpha}}, $$
since $1/\sqrt{k} \le \sqrt{2\eta}$. $\blacksquare$

---

## 4. Three 1D Lemmas for Sums of Independent Bounded Bernoullis

Throughout this section, let $X = \sum_{j=1}^m w_j Z_j$ be a sum of independent weighted Bernoulli random variables where $0 \le w_j \le L$ ($L > 0$) and $Z_j \sim \mathrm{Bern}(r_j)$ with $r_j \in (0, 1)$, and set $\mu_X := \E[X]$ and $v_X := \Var(X) = \sum_{j=1}^m w_j^2 r_j(1 - r_j)$.

### Lemma 4 (Esseen Anti-Concentration at Scale $L$)

> **Lemma 4.** For every $a \in \mathbb{R}$,
> $$ \Pr[a \le X < a + L] \;\le\; \Pr\!\left[\left|X - \left(a + \frac{L}{2}\right)\right| \le \frac{L}{2}\right] \;\le\; \frac{4}{\sqrt{1 + v_X / L^2}}. $$

**Proof.** Rescaling $X \mapsto X / L$, assume $L = 1$, $0 \le w_j \le 1$, and let $x_0 = a + \frac{1}{2}$. Consider the Fejér kernel $K(u) := \left(\frac{\sin(\pi u / 2)}{\pi u / 2}\right)^2 = \frac{1}{\pi} \int_{-\pi}^\pi (1 - \frac{|t|}{\pi}) e^{i t u}\,dt$. For $|u| \le \frac{1}{2}$, $|\pi u / 2| \le \pi / 4$, so $K(u) \ge (\frac{\sin(\pi/4)}{\pi/4})^2 = \frac{8}{\pi^2}$. Taking expectation of $K(X - x_0)$ yields
$$ \frac{8}{\pi^2} \Pr\!\left[|X - x_0| \le \frac{1}{2}\right] \;\le\; \frac{1}{\pi} \int_{-\pi}^\pi \left(1 - \frac{|t|}{\pi}\right) |\varphi_X(t)|\,dt, $$
where $\varphi_X(t) = \E[e^{itX}]$. For each $j$, $|\varphi_{w_j Z_j}(t)|^2 = 1 - 4 r_j(1 - r_j)\sin^2(t w_j / 2) \le \exp(-4 r_j(1 - r_j)\sin^2(t w_j / 2))$. For $|t| \le \pi$ and $0 \le w_j \le 1$, $|t w_j / 2| \le \pi / 2$, where $|\sin(u)| \ge \frac{2}{\pi}|u|$, hence $\sin^2(t w_j / 2) \ge t^2 w_j^2 / \pi^2$. Multiplying over $j$ and taking square roots gives $|\varphi_X(t)| \le \exp(-\frac{2}{\pi^2} v_X t^2)$ for $|t| \le \pi$. Therefore
$$ \Pr\!\left[|X - x_0| \le \frac{1}{2}\right] \;\le\; \frac{\pi^2}{8\pi} \int_{-\pi}^\pi e^{-\frac{2}{\pi^2} v_X t^2}\,dt \;\le\; \frac{\pi^2}{8} \min\!\left(2,\; \sqrt{\frac{\pi}{2 v_X}}\right). $$
For $v_X \le 1$, the probability is at most $1 \le 4 / \sqrt{2} \le 4 / \sqrt{1 + v_X}$; for $v_X > 1$, $\frac{\pi^2}{8}\sqrt{\frac{\pi}{2 v_X}} < \frac{1.55}{\sqrt{v_X}} < \frac{4}{\sqrt{1 + v_X}}$. $\blacksquare$

### Lemma 5 (Central Unit-Interval Lower Bound)

> **Lemma 5.** With $c_0 := \frac{1}{552}$,
> $$ \Pr\!\left[\mu_X - \frac{L}{2} \le X < \mu_X + \frac{L}{2}\right] \;\ge\; \frac{c_0}{\sqrt{1 + v_X / L^2}}. $$

**Proof.** Rescaling by $1/L$, assume $L = 1$, $0 \le w_j \le 1$, and write $v := v_X$ and $\theta := \mu_X + \frac{1}{2}$.

*Case 1: $0 \le v \le \frac{3}{16}$.* By Chebyshev's inequality,
$$ \Pr\!\left[\mu_X - \frac{1}{2} \le X < \mu_X + \frac{1}{2}\right] \;\ge\; 1 - \Pr\!\left[|X - \mu_X| \ge \frac{1}{2}\right] \;\ge\; 1 - 4 v \;\ge\; \frac{1}{4} \;\ge\; \frac{c_0}{\sqrt{1 + v}}. $$

*Case 2: $v > \frac{3}{16}$.* Define the $1$-Lipschitz nondecreasing ramp $g(x) := \min(1, \max(0, x - (\theta - 1)))$, which satisfies $g(\mu_X) = \frac{1}{2}$. We bound $\mathrm{Cov}(X, g(X))$ from below and above.

*Lower bound.* Set $Y := X - \mu_X$, so $\E[Y] = 0$ and $\E[Y^2] = v$. Because $Y = \sum_{j=1}^m w_j(Z_j - r_j)$ with independent summands, $w_j^4 \le w_j^2$, and $\E[(Z_j - r_j)^4] = r_j(1 - r_j)(1 - 3 r_j(1 - r_j)) \le r_j(1 - r_j)$, we have
$$ \E[Y^4] = \sum_{j=1}^m w_j^4 \E[(Z_j - r_j)^4] + 3 \sum_{i \neq j} w_i^2 w_j^2 r_i(1 - r_i) r_j(1 - r_j) \;\le\; v + 3 v^2. $$
By Cauchy–Schwarz, $\E[|Y|^3] \le \sqrt{\E[Y^2]\E[Y^4]} \le v\sqrt{1 + 3v}$. Pointwise for every $x \in \mathbb{R}$ (with $y = x - \mu_X$): if $|y| \le \frac{1}{2}$ then $y(g(x) - \frac{1}{2}) = y^2 \ge \frac{y^2}{2(1 + |y|)}$; if $|y| > \frac{1}{2}$ then $y(g(x) - \frac{1}{2}) = \frac{|y|}{2} \ge \frac{y^2}{2(1 + |y|)}$. By Cauchy–Schwarz on $Y^2 = \sqrt{\frac{Y^2}{1 + |Y|}} \cdot \sqrt{Y^2(1 + |Y|)}$,
$$ \mathrm{Cov}(X, g(X)) = \E\!\left[Y\left(g(X) - \frac{1}{2}\right)\right] \;\ge\; \frac{1}{2} \E\!\left[\frac{Y^2}{1 + |Y|}\right] \;\ge\; \frac{v^2}{2(v + \E[|Y|^3])} \;\ge\; \frac{v}{2(1 + \sqrt{1 + 3v})} \;\ge\; \frac{v}{6\sqrt{1 + v}}, $$
using $1 + \sqrt{1 + 3v} \le (1 + \sqrt{3})\sqrt{1 + v} < 3\sqrt{1 + v}$.

*Upper bound.* By independence of $Z_j$ and $X_{-j} := \sum_{k \neq j} w_k Z_k$,
$$ \mathrm{Cov}(X, g(X)) = \sum_{j=1}^m w_j r_j(1 - r_j) \E\!\bigl[g(X_{-j} + w_j) - g(X_{-j})\bigr]. $$
Since $g$ is $1$-Lipschitz and constant on $(-\infty, \theta - 1]$ and $[\theta, \infty)$, we have $0 \le g(x + w_j) - g(x) \le w_j \mathbf{1}_{x \in (\theta - 1 - w_j, \theta)}$. Splitting $(\theta - 1 - w_j, \theta) = (\theta - 1 - w_j, \theta - 1) \sqcup [\theta - 1, \theta)$ and using $0 \le w_j \le 1$:
- $(1 - r_j) \Pr[X_{-j} \in [\theta - 1, \theta)] = \Pr[Z_j = 0 \text{ and } X \in [\theta - 1, \theta)]$,
- $r_j \Pr[X_{-j} \in (\theta - 1 - w_j, \theta - 1)] = \Pr[Z_j = 1 \text{ and } X \in (\theta - 1, \theta - 1 + w_j)] \le \Pr[Z_j = 1 \text{ and } X \in [\theta - 1, \theta)]$.

Hence $\mathrm{Cov}(X, g(X)) \le \E[\mathbf{1}_{X \in [\theta - 1, \theta)} \cdot W(Z)]$, where $W(Z) := \sum_{j=1}^m U_j$ with independent $U_j := w_j^2(r_j(1 - Z_j) + (1 - r_j) Z_j) \in [0, 1]$ satisfying $\E[W] = 2 v$.

Set $M := 5 v + \ln(1 + v) + 7.5$. Since $x \mathbf{1}_{x > M} \le (M + 1) e^{x - M}$ for all $x \ge 0$ (as $y \le e^y$ for $y = x - M > 0$) and $e^{u} \le 1 + (e - 1)u \le e^{(e - 1)u}$ on $u \in [0, 1]$, we have $\E[e^W] \le e^{2(e - 1) v}$, and therefore
$$ \E[W \mathbf{1}_{W > M}] \;\le\; (M + 1) e^{-M + 2(e - 1) v} \;=\; \frac{5 v + \ln(1 + v) + 8.5}{1 + v} e^{-(7 - 2e) v - 7.5}. $$
Since $7 - 2e > \frac{3}{2}$ and $\ln(1 + v) \le v$, we have $12(1 + v) \E[W \mathbf{1}_{W > M}] \le 12(6 v + 8.5) e^{-\frac{3}{2} v - 7.5}$. On $v \ge \frac{3}{16}$, the function $(6v + 8.5) e^{-\frac{3}{2} v}$ is strictly decreasing (its derivative is $-(9v + 6.75) e^{-\frac{3}{2}v} < 0$), while $v \sqrt{1 + v}$ is strictly increasing. Evaluating at $v = \frac{3}{16}$ gives
$$ 12(6 \cdot \tfrac{3}{16} + 8.5) e^{-\frac{9}{32} - 7.5} = 115.5 \, e^{-7.78125} < 0.049 < 0.204 < \tfrac{3}{16}\sqrt{\tfrac{19}{16}}, $$
so $\E[W \mathbf{1}_{W > M}] \le \frac{v}{12\sqrt{1 + v}}$ for all $v \ge \frac{3}{16}$.

Combining the lower and upper bounds on $\mathrm{Cov}(X, g(X))$ yields
$$ \frac{v}{12\sqrt{1 + v}} \;\le\; \frac{v}{6\sqrt{1 + v}} - \E[W \mathbf{1}_{W > M}] \;\le\; M \cdot \Pr[\theta - 1 \le X < \theta]. $$
Finally, $M / v = 5 + \frac{\ln(1 + v)}{v} + \frac{7.5}{v}$ is strictly decreasing on $(0, \infty)$, so on $v \ge \frac{3}{16}$ it satisfies $M / v \le 5 + \frac{16}{3}\ln\frac{19}{16} + 40 < 46$. Thus $\Pr[\theta - 1 \le X < \theta] \ge \frac{1}{12 \cdot 46 \sqrt{1 + v}} = \frac{c_0}{\sqrt{1 + v}}$. $\blacksquare$

### Lemma 6 (Exponential-Tilt Ratio Bound for $\lambda \ge 1$)

> **Lemma 6.** Let $X = \sum_{j=1}^m w_j Z_j$ ($0 \le w_j \le 1$, $Z_j \sim \mathrm{Bern}(r_j)$ independent) have mean $\E[X] = \theta - \frac{1}{2}$, and set $\tilde{S} := X - \theta$ (so $\E[\tilde{S}] = -\frac{1}{2}$). Define
> $$ \mathrm{Num} := \E\!\left[e^{-\lambda \tilde{S}} \mathbf{1}_{-1 \le \tilde{S} < 0}\right], \qquad \mathrm{Den} := \E\!\left[e^{-\lambda \tilde{S}} \mathbf{1}_{\tilde{S} \ge 0}\right]. $$
> Then for every $\lambda \ge 1$, with $c_F := \frac{1}{10000}$,
> $$ \mathrm{Num} \;\ge\; c_F \, e^{\lambda / 16} \cdot \mathrm{Den}. $$

**Proof.** Note first that by Lemma 5 (with $L = 1$), $\mathrm{Num} \ge \Pr[-1 \le \tilde{S} < 0] \ge \frac{c_0}{\sqrt{1 + v_X}}$. Split $\mathrm{Den} = \mathrm{Den}_1 + \mathrm{Den}_2$ at $\tilde{S} = \frac{1}{16}$:
$$ \mathrm{Den}_1 := \E\!\left[e^{-\lambda \tilde{S}} \mathbf{1}_{\tilde{S} \ge 1/16}\right], \qquad \mathrm{Den}_2 := \E\!\left[e^{-\lambda \tilde{S}} \mathbf{1}_{0 \le \tilde{S} < 1/16}\right]. $$

**Step 1 (Bound on $\mathrm{Den}_1$).** Partition $[\frac{1}{16}, \infty) = \bigsqcup_{k=0}^\infty [\frac{1}{16} + k, \frac{1}{16} + k + 1)$. On the $k$-th slice, $e^{-\lambda \tilde{S}} \le e^{-\lambda/16} e^{-\lambda k}$, and by Lemma 4 ($L = 1$), $\Pr[\frac{1}{16} + k \le \tilde{S} < \frac{1}{16} + k + 1] \le \frac{4}{\sqrt{1 + v_X}}$. Since $\lambda \ge 1 \implies 1 - e^{-\lambda} > \frac{1}{2}$,
$$ \mathrm{Den}_1 \;\le\; \frac{4 e^{-\lambda/16}}{(1 - e^{-\lambda})\sqrt{1 + v_X}} \;\le\; \frac{8 e^{-\lambda/16}}{\sqrt{1 + v_X}} \;\le\; \frac{8}{c_0} e^{-\lambda/16} \, \mathrm{Num} \;=\; 4416 \, e^{-\lambda/16} \, \mathrm{Num}. $$

**Step 2 (Weight-scale decomposition for $\mathrm{Den}_2$).** Partition $\{1, \dots, m\} = \mathrm{Big} \sqcup \mathrm{Small}$, where $\mathrm{Big} := \{j : \frac{1}{8} \le w_j \le 1\}$ and $\mathrm{Small} := \{j : 0 < w_j < \frac{1}{8}\}$ (dropping any zero-weight terms). Write $X = X_{\rm Big} + X_{\rm Small}$, $v_X = v_{\rm Big} + v_{\rm Small}$, and $\mu_S := \E[X_{\rm Small}]$. Since $\tilde{S} = (X_{\rm Big} - \E[X_{\rm Big}]) + (X_{\rm Small} - \mu_S) - \frac{1}{2}$, every outcome with $\tilde{S} \ge 0$ lies in $\mathcal{A} \cup \mathcal{B}$, where
$$ \mathcal{A} := \left\{ X_{\rm Big} - \E[X_{\rm Big}] \ge \frac{1}{4} \right\}, \qquad \mathcal{B} := \left\{ X_{\rm Small} - \mu_S \ge \frac{1}{4} \right\}. $$
Thus $\mathrm{Den}_2 \le \mathrm{Den}_{2,\mathcal{A}} + \mathrm{Den}_{2,\mathcal{B}}$, where $\mathrm{Den}_{2,\mathcal{E}} := \E[e^{-\lambda \tilde{S}} \mathbf{1}_{0 \le \tilde{S} < 1/16} \mathbf{1}_{\mathcal{E}}]$.

**Step 3 (Bound on $\mathrm{Den}_{2,\mathcal{A}}$ via single-bit flip reversibility).** If $\mathrm{Big} = \emptyset$, then $\mathcal{A} = \emptyset$ and $\mathrm{Den}_{2,\mathcal{A}} = 0$. Otherwise, define
$$ L_{\rm Big}(Z) := \sum_{j \in \mathrm{Big}} w_j (1 - r_j) Z_j, \qquad U_{\rm Big}(Z) := \sum_{j \in \mathrm{Big}} w_j r_j (1 - Z_j), \qquad \mu_{\rm Big} := \E[L_{\rm Big}] = \E[U_{\rm Big}] = \sum_{j \in \mathrm{Big}} w_j r_j(1 - r_j). $$
Observe that $v_{\rm Big} = \sum_{j \in \mathrm{Big}} w_j^2 r_j(1 - r_j) \le \mu_{\rm Big}$ and
$$ L_{\rm Big}(Z) - U_{\rm Big}(Z) = \sum_{j \in \mathrm{Big}} w_j (Z_j - r_j) = X_{\rm Big}(Z) - \E[X_{\rm Big}]. $$
Since $U_{\rm Big} \ge 0$, we have $L_{\rm Big}(Z) \ge \frac{1}{4}$ pointwise on $\mathcal{A}$.

Let $E \subseteq \{0 \le \tilde{S} < \frac{1}{16}\}$ be any event. For each $j \in \mathrm{Big}$ and each $z \in \{0, 1\}^m$ with $z_j = 1$, let $z' = z^{\oplus j}$ be obtained by flipping $z_j$ from $1$ to $0$. Then:
1. $z \mapsto z'$ is a bijection from $\{z_j = 1\}$ to $\{z'_j = 0\}$ satisfying $\Pr(z)(1 - r_j) = \Pr(z') r_j$;
2. $\tilde{S}(z') = \tilde{S}(z) - w_j$, and since $w_j \in [\frac{1}{8}, 1]$ and $\tilde{S}(z) \in [0, \frac{1}{16})$, we have $\tilde{S}(z') \in [-1, -\frac{1}{16}) \subseteq [-1, 0)$;
3. $e^{-\lambda \tilde{S}(z)} = e^{-\lambda w_j} e^{-\lambda \tilde{S}(z')} \le e^{-\lambda / 8} e^{-\lambda \tilde{S}(z')}$.

Summing over $j \in \mathrm{Big}$ gives the exact flip inequality
$$ \E\!\left[L_{\rm Big}(Z) e^{-\lambda \tilde{S}(Z)} \mathbf{1}_{E(Z)}\right] \;\le\; e^{-\lambda / 8} \, \E\!\left[U_{\rm Big}(Z') e^{-\lambda \tilde{S}(Z')} \mathbf{1}_{-1 \le \tilde{S}(Z') < 0}\right]. \tag{3} $$
Set $M_U := 3 \mu_{\rm Big} + 3 \lambda + 8$. Split the right-hand side of (3) at $U_{\rm Big} \le M_U$ versus $U_{\rm Big} > M_U$. The first part is at most $M_U e^{-\lambda / 8} \mathrm{Num}$. For the second part, $e^{-\lambda \tilde{S}(Z')} \le e^{\lambda}$ on $[-1, 0)$. Conditioning on $Z'_{\rm Big}$ first, $U_{\rm Big}(Z')$ is fixed and Lemma 4 ($L = 1$) applied to the independent sum $X_{\rm Small}$ gives $\Pr_{Z'_{\rm Small}}[-1 \le \tilde{S}(Z') < 0 \mid Z'_{\rm Big}] \le \frac{4}{\sqrt{1 + v_{\rm Small}}}$. Thus the $U_{\rm Big} > M_U$ contribution to the RHS of (3) is at most
$$ \frac{4 e^{\frac{7}{8}\lambda}}{\sqrt{1 + v_{\rm Small}}} \, \E\!\bigl[U_{\rm Big} \mathbf{1}_{U_{\rm Big} > M_U}\bigr]. $$
Because $U_{\rm Big}$ is a sum of independent variables in $[0, 1]$ with mean $\mu_{\rm Big}$, we have $\E[e^{U_{\rm Big}}] \le e^{(e - 1)\mu_{\rm Big}}$ and
$$ \E\!\bigl[U_{\rm Big} \mathbf{1}_{U_{\rm Big} > M_U}\bigr] \;\le\; (M_U + 1) e^{-M_U + (e - 1)\mu_{\rm Big}} = (3\mu_{\rm Big} + 3\lambda + 9) e^{-(4 - e)\mu_{\rm Big} - 3\lambda - 8}. $$
Using $\sqrt{1 + v_{\rm Big}} \le \sqrt{1 + \mu_{\rm Big}} \le e^{\mu_{\rm Big}/2}$ and $3\mu_{\rm Big} + 3\lambda + 9 \le 9 e^{(\mu_{\rm Big} + \lambda)/3}$, together with $\frac{1}{2} + \frac{1}{3} - (4 - e) = e - \frac{19}{6} < -0.44 < 0$ and $\frac{1}{3} - \frac{17}{8} < -\frac{3}{2}$, we get
$$ e^{\frac{7}{8}\lambda} \sqrt{1 + v_{\rm Big}} \, \E\!\bigl[U_{\rm Big} \mathbf{1}_{U_{\rm Big} > M_U}\bigr] \;\le\; 9 e^{-8} e^{-\frac{3}{2}\lambda} \;<\; \frac{1}{300} e^{-\lambda/2}. $$
Since $\frac{1}{\sqrt{1 + v_{\rm Small}}\sqrt{1 + v_{\rm Big}}} \le \frac{\sqrt{2}}{\sqrt{1 + v_X}} \le \frac{\sqrt{2}}{c_0} \mathrm{Num}$, the $U_{\rm Big} > M_U$ part of the RHS of (3) is at most
$$ \frac{4\sqrt{2}}{300 c_0} e^{-\lambda/2} \, \mathrm{Num} \;<\; 10.5 \, e^{-\lambda/2} \, \mathrm{Num}. $$

Now consider two subcases for $\mu_{\rm Big}$:
- *Subcase A1 ($\mu_{\rm Big} \ge 40 \lambda$):* Take $E = \{0 \le \tilde{S} < \frac{1}{16},\, \mathcal{A},\, L_{\rm Big} \ge \frac{1}{4}\mu_{\rm Big}\}$ in (3). Then $M_U = 3\mu_{\rm Big} + 3\lambda + 8 \le 3.275 \mu_{\rm Big}$ (since $\lambda \ge 1$), so
  $$ \E\!\left[e^{-\lambda \tilde{S}} \mathbf{1}_E\right] \;\le\; \frac{4}{\mu_{\rm Big}}\bigl(3.275 \mu_{\rm Big} e^{-\lambda/8} + 10.5 e^{-\lambda/2}\bigr)\mathrm{Num} \;\le\; \bigl(13.1 e^{-\lambda/8} + 1.1 e^{-\lambda/2}\bigr)\mathrm{Num}. $$
  For the complement $\{0 \le \tilde{S} < \frac{1}{16},\, L_{\rm Big} < \frac{1}{4}\mu_{\rm Big}\}$, we have $e^{-\lambda \tilde{S}} \le 1$; conditioning on $Z_{\rm Big}$ and applying Lemma 4 to $X_{\rm Small}$ gives at most $\frac{4}{\sqrt{1 + v_{\rm Small}}} \Pr[L_{\rm Big} < \frac{1}{4}\mu_{\rm Big}]$. By the multiplicative Chernoff lower-tail bound for independent summands in $[0, 1]$ ($\Pr[L_{\rm Big} \le (1-\delta)\mu_{\rm Big}] \le e^{-\frac{\delta^2}{2}\mu_{\rm Big}}$ with $\delta = \frac{3}{4}$, proved by $\E[e^{-s L_{\rm Big}}] \le e^{-(1 - e^{-s})\mu_{\rm Big}}$ at $s = \ln 4$), we have $\Pr[L_{\rm Big} < \frac{1}{4}\mu_{\rm Big}] \le e^{-\frac{9}{32}\mu_{\rm Big}}$. Since $\sqrt{1 + v_{\rm Big}} \le \sqrt{1 + \mu_{\rm Big}} \le 4 e^{\mu_{\rm Big}/16}$ for all $\mu_{\rm Big} \ge 0$, we obtain
  $$ \sqrt{1 + v_{\rm Big}} \, e^{-\frac{9}{32}\mu_{\rm Big}} \;\le\; 4 e^{-\frac{7}{32}\mu_{\rm Big}} \;\le\; 4 e^{-\frac{35}{4}\lambda}. $$
  Multiplying by $\frac{4\sqrt{2}}{c_0} < 3125$ gives at most $12500 \, e^{-8.75 \lambda} < 3 e^{-\lambda / 8}$ times $\mathrm{Num}$ (for all $\lambda \ge 1$). Thus in Subcase A1, $\mathrm{Den}_{2,\mathcal{A}} \le 18 \, e^{-\lambda/8} \, \mathrm{Num}$.

- *Subcase A2 ($\mu_{\rm Big} < 40 \lambda$):* Take $E = \{0 \le \tilde{S} < \frac{1}{16},\, \mathcal{A}\}$ in (3). Since $L_{\rm Big} \ge \frac{1}{4}$ pointwise on $\mathcal{A}$ and $M_U < 123\lambda + 8 \le 131\lambda$,
  $$ \mathrm{Den}_{2,\mathcal{A}} \;\le\; 4\bigl(131 \lambda e^{-\lambda/8} + 10.5 e^{-\lambda/2}\bigr)\mathrm{Num} \;=\; \bigl(524 \lambda e^{-\lambda/8} + 42 e^{-\lambda/2}\bigr)\mathrm{Num}. $$
  Using $\lambda e^{-\lambda/16} \le 16/e < 6$ for all $\lambda \ge 0$, this gives $\mathrm{Den}_{2,\mathcal{A}} \le (3144 + 42) e^{-\lambda/16} \, \mathrm{Num} = 3186 \, e^{-\lambda/16} \, \mathrm{Num}$.

In both subcases, $\mathrm{Den}_{2,\mathcal{A}} \le 3186 \, e^{-\lambda/16} \, \mathrm{Num}$.

**Step 4 (Bound on $\mathrm{Den}_{2,\mathcal{B}}$ by conditioning on $X_{\rm Big}$).** If $\mathrm{Small} = \emptyset$, then $\mathcal{B} = \emptyset$ and $\mathrm{Den}_{2,\mathcal{B}} = 0$. Otherwise, fix any outcome $X_{\rm Big} = a$ and set $\theta_a := \theta - a$, so $\tilde{S} = X_{\rm Small} - \theta_a$. It suffices to prove that for every $a$ with $\Pr[X_{\rm Small} \in [\theta_a, \theta_a + \frac{1}{16}) \cap [\mu_S + \frac{1}{4}, \infty)] > 0$,
$$ \mathrm{Den}_{2,\mathcal{B}}(a) := \E\!\left[e^{-\lambda(X_{\rm Small} - \theta_a)} \mathbf{1}_{X_{\rm Small} \in [\theta_a, \theta_a + 1/16) \cap [\mu_S + 1/4, \infty)}\right] \;\le\; \frac{4}{c_0} e^{-\lambda / 8} \, \mathrm{Num}(a), \tag{4} $$
where $\mathrm{Num}(a) := \E[e^{-\lambda(X_{\rm Small} - \theta_a)} \mathbf{1}_{X_{\rm Small} \in [\theta_a - 1, \theta_a)}]$.

For this intersection to be nonempty, there must exist a point $x \in \mathrm{supp}(X_{\rm Small})$ with $\mu_S + \frac{1}{4} \le x < \theta_a + \frac{1}{16}$, which forces both
$$ \mu_S \;<\; \theta_a - \frac{3}{16} \qquad \text{and} \qquad \max X_{\rm Small} \;\ge\; \theta_a. $$
We consider two exhaustive subcases for $\mu_S < \theta_a - \frac{3}{16}$:

- *Subcase B1 ($\mu_S \le \theta_a - \frac{1}{2}$):* Since $\mu_S \le \theta_a - \frac{1}{2} < \theta_a \le \max X_{\rm Small}$, the continuous, strictly increasing function $\beta \mapsto \E_{Q_\beta}[X_{\rm Small}]$ (where $dQ_\beta \propto e^{\beta X_{\rm Small}} d\Pr_{\rm Small}$) attains $\theta_a - \frac{1}{2}$ at a unique $\beta \ge 0$. Under $Q_\beta$, $X_{\rm Small}$ remains a sum of independent weighted Bernoullis with weights $w_j < \frac{1}{8} < \frac{1}{4}$ and variance $v_\beta$. Changing measure to $Q_\beta$ cancels $M_S(\beta) e^{-\beta \theta_a}$ between $\mathrm{Den}_{2,\mathcal{B}}(a)$ and $\mathrm{Num}(a)$:
  $$ \frac{\mathrm{Den}_{2,\mathcal{B}}(a)}{\mathrm{Num}(a)} \;\le\; \frac{\E_{Q_\beta}\!\left[e^{-(\lambda + \beta)(X_{\rm Small} - \theta_a)} \mathbf{1}_{X_{\rm Small} \in [\theta_a, \theta_a + 1/4)}\right]}{\E_{Q_\beta}\!\left[e^{-(\lambda + \beta)(X_{\rm Small} - \theta_a)} \mathbf{1}_{X_{\rm Small} \in [\theta_a - 5/8, \theta_a - 3/8)}\right]}. $$
  On $[\theta_a, \theta_a + \frac{1}{4})$, $e^{-(\lambda+\beta)(X_{\rm Small} - \theta_a)} \le 1$, and Lemma 4 at scale $L = \frac{1}{4}$ bounds the numerator by $4/\sqrt{1 + 16 v_\beta}$. On $[\theta_a - \frac{5}{8}, \theta_a - \frac{3}{8}) \subseteq [\theta_a - 1, \theta_a)$, $e^{-(\lambda+\beta)(X_{\rm Small} - \theta_a)} \ge e^{\frac{3}{8}(\lambda+\beta)} \ge e^{\frac{3}{8}\lambda}$, and Lemma 5 at scale $L = \frac{1}{4}$ (centered at $\E_{Q_\beta}[X_{\rm Small}] = \theta_a - \frac{1}{2}$) bounds the denominator from below by $e^{\frac{3}{8}\lambda} \cdot c_0 / \sqrt{1 + 16 v_\beta}$. Dividing yields $\mathrm{Den}_{2,\mathcal{B}}(a) \le \frac{4}{c_0} e^{-\frac{3}{8}\lambda} \mathrm{Num}(a)$.

- *Subcase B2 ($\theta_a - \frac{1}{2} < \mu_S < \theta_a - \frac{3}{16}$):* Here we apply Lemmas 4 and 5 directly (with no tilt) at scale $L = \frac{1}{8}$ (valid since all weights of $X_{\rm Small}$ satisfy $w_j < \frac{1}{8}$). Observe that
  $$ \left[\mu_S - \frac{1}{16},\; \mu_S + \frac{1}{16}\right) \;\subseteq\; \left(\theta_a - \frac{9}{16},\; \theta_a - \frac{1}{8}\right) \;\subseteq\; \left[\theta_a - 1,\; \theta_a - \frac{1}{8}\right). $$
  On $[\mu_S - \frac{1}{16}, \mu_S + \frac{1}{16})$, $e^{-\lambda(X_{\rm Small} - \theta_a)} \ge e^{\lambda / 8}$, so Lemma 5 at scale $L = \frac{1}{8}$ gives $\mathrm{Num}(a) \ge e^{\lambda / 8} \cdot c_0 / \sqrt{1 + 64 v_{\rm Small}}$. Meanwhile on $[\theta_a, \theta_a + \frac{1}{16}) \subseteq [\theta_a, \theta_a + \frac{1}{8})$, $e^{-\lambda(X_{\rm Small} - \theta_a)} \le 1$, so Lemma 4 at scale $L = \frac{1}{8}$ gives $\mathrm{Den}_{2,\mathcal{B}}(a) \le 4 / \sqrt{1 + 64 v_{\rm Small}}$. Dividing yields (4).

Taking expectation over $X_{\rm Big} = a$ gives $\mathrm{Den}_{2,\mathcal{B}} \le \frac{4}{c_0} e^{-\lambda/8} \, \mathrm{Num} = 2208 \, e^{-\lambda/8} \, \mathrm{Num}$.

**Step 5 (Assembly).** Combining Steps 1, 3, and 4 for all $\lambda \ge 1$:
$$ \frac{\mathrm{Den}}{\mathrm{Num}} \;\le\; \bigl(4416 + 3186 + 2208\bigr) e^{-\lambda / 16} \;=\; 9810 \, e^{-\lambda / 16} \;<\; 10000 \, e^{-\lambda / 16}. \quad \blacksquare $$

---

## 5. Proof of Theorem 1 and Corollary 3

### Proposition 5 (Uniform Bound on $\Phi_1$ for Weighted LTFs)

> **Proposition 5.** Let $f(y) = 2\mathbf{1}[w_1 y_1 + \sum_{j=2}^r w_j y_j \ge \theta] - 1$ be a weighted LTF with $w_1 \ge w_2 \ge \dots \ge w_r > 0$, let $\mu' = \bigotimes_{j=2}^r \mathrm{Bern}(q_j)$, and suppose $0 < \rho_1 < 1$. Then
> $$ \Phi_1(f, \mu') \;\le\; 38.027. $$

**Proof.** Rescale all weights and $\theta$ by $1 / w_1$ so that $w_1 = 1 \ge w_2 \ge \dots \ge w_r > 0$. Write $S'(y') := \sum_{j=2}^r w_j y'_j$. Because $V_{\rm att} := \{S'(y') : y' \in \{0, 1\}^{r-1}\}$ is finite, replacing $\theta$ by $\theta - \frac{1}{2}\delta_{\min}$ (where $\delta_{\min} > 0$ is the gap from $\theta$ to $\{v \in V_{\rm att} \cup (V_{\rm att} + 1) : v < \theta\}$) preserves $f$ identically on $\{0, 1\}^r$ while ensuring that neither $\theta$ nor $\theta - 1$ belongs to $V_{\rm att}$. Consequently, open, closed, and half-open intervals with endpoints $\theta - 1$ and $\theta$ define the exact same subsets of $\{0, 1\}^{r-1}$.

Set $p_+ := \Pr_{\mu'}[S' \ge \theta]$, $p_- := \Pr_{\mu'}[S' < \theta - 1]$, and $\alpha := \min(p_+, p_-)$, so $p_+ + p_- + \rho_1 = 1$ and $\Var_{\mu'}(m_1) = 4 p_+ p_- + \rho_1(p_+ + p_-)$.

**Easy Case: $\rho_1 \ge \frac{1}{10} \Var_{\mu'}(m_1)$.** Applying Jensen's inequality to $\ln(1 + t)$ in (2) gives
$$ \Phi_1(f, \mu') \;\le\; \ln\!\left(1 + \frac{\Var_{\mu'}(m_1)}{\rho_1}\right) \;\le\; \ln 11 \;<\; 2.40. $$

**Main Case: $\rho_1 < \frac{1}{10} \Var_{\mu'}(m_1)$.** Since $\Var_{\mu'}(m_1) \le 4\alpha + \rho_1$, we have $\frac{9}{10}\rho_1 < \frac{4}{10}\alpha$, hence $\rho_1 < \frac{4}{9}\alpha$ and $\alpha > 0$. Thus both $p_+ > 0$ and $p_- > 0$, so $S'$ is nonconstant and $v := \Var_{\mu'}(S') > 0$. The minority probabilities $\alpha_+ := \min(p_+ + \rho_1, p_-)$ of $f^+$ and $\alpha_- := \min(p_+, p_- + \rho_1)$ of $f^-$ both satisfy $\alpha_\pm \le \alpha + \rho_1 < \frac{13}{9}\alpha$. Since $\psi(x) = x\sqrt{\ln(e/x)}$ is increasing and concave on $[0, 1]$ with $\psi(0) = 0$, we have $\psi(\min(\frac{1}{2}, \frac{13}{9}\alpha)) \le \frac{13}{9}\psi(\alpha)$. Applying Lemma 3 to $f^+$ and $f^-$ gives, for every $\eta \in (0, 1]$,
$$ \Pr_{\mu'}[f^+(Y) \neq f^+(Z)] + \Pr_{\mu'}[f^-(Y) \neq f^-(Z)] \;\le\; 4\sqrt{\eta}\bigl(\psi(\alpha_+) + \psi(\alpha_-)\bigr) \;\le\; \frac{104}{9} \alpha \sqrt{\eta \ln \frac{e}{\alpha}} \;<\; 12 \, \alpha \sqrt{\eta \ln \frac{e}{\alpha}}. $$
Set
$$ \eta := \min\!\left(1,\; \frac{\rho_1^2}{\alpha^2 \ln(e/\alpha)}\right) \in (0, 1]. $$
By Lemma 2,
$$ \Phi_1(f, \mu') \;\le\; \ln 13 + \ln 2 + \sum_{B \neq \emptyset} \nu_1(B) \ln^+ \frac{1}{\eta |B|}. \tag{5} $$

To bound the degree tail in (5), recall that replacing $y_j \mapsto 1 - y_j$ ($j \ge 2$) and $\theta \mapsto \sum_{j=2}^r w_j - \theta + 1$ leaves $v$, $\alpha$, $\rho_1$, and the degree distribution of $\nu_1$ completely unchanged (using $\theta, \theta - 1 \notin V_{\rm att}$) while negating $\theta - \frac{1}{2} - \E_{\mu'}[S']$. Hence assume WLOG that $\theta - \frac{1}{2} \ge \mu_0 := \E_{\mu'}[S']$. Because $p_+ > 0$ and $\theta \notin V_{\rm att}$, we have $\max S' > \theta > \theta - \frac{1}{2} \ge \mu_0$, so there exists a unique $\lambda_0 \ge 0$ such that the exponentially tilted product measure $dR_{\lambda_0}(y') = M(\lambda_0)^{-1} e^{\lambda_0 S'(y')} d\mu'(y')$ satisfies
$$ \E_{R_{\lambda_0}}[S'] = \theta - \frac{1}{2}. $$
Write $r_j(t) := \frac{q_j e^{t w_j}}{1 - q_j + q_j e^{t w_j}} \ge q_j$ and $v_t := \Var_{R_t}(S')$ for $t \ge 0$. Notice that for all $t \ge 0$, $1 - q_j + q_j e^{t w_j} \ge 1$, so $r_j(t)(1 - r_j(t)) = \frac{q_j(1 - q_j) e^{t w_j}}{(1 - q_j + q_j e^{t w_j})^2} \le e^{t} q_j(1 - q_j)$, whence $v_t \le e^t v$.

**Conditional Resampling Anti-Concentration (General Utility).** For any $Y \in \{0, 1\}^{r-1}$ and any resampling rate $\tau \in (0, \frac{1}{2}]$, the coordinates of $Z$ conditional on $Y$ are independent Bernoullis with $\Var(Z_j \mid Y_j = 1) = \tau(1 - q_j)(1 - \tau(1 - q_j)) \ge \frac{\tau}{2}(1 - q_j)$ and $\Var(Z_j \mid Y_j = 0) = \tau q_j(1 - \tau q_j) \ge \frac{\tau}{2} q_j$. Defining
$$ W_{\mu'}(Y) := \sum_{j=2}^r w_j^2 \bigl((1 - q_j) Y_j + q_j (1 - Y_j)\bigr), $$
we have $\Var(S'(Z) \mid Y) \ge \frac{\tau}{2} W_{\mu'}(Y) \ge \frac{\tau}{2} v$ pointwise for every $Y$ (since $(1-q_j)Y_j + q_j(1-Y_j) \ge q_j(1-q_j)$ for both $Y_j \in \{0, 1\}$). Lemma 4 ($L = 1$) applied conditionally on $Y$ therefore gives
$$ \Pr_{\mu'}[d_1(Z) = 1 \mid Y]_{\text{noise } \tau} \;\le\; \frac{4}{\sqrt{1 + \frac{\tau}{2} W_{\mu'}(Y)}} \;\le\; \frac{4}{\sqrt{1 + \frac{\tau}{2} v}}. \tag{6} $$
Also, since $\widehat{d_1}(\emptyset) = \rho_1$,
$$ \sum_{B \neq \emptyset} (1 - \tau)^{|B|} \nu_1(B) = \frac{\E_{\mu'}[d_1(Y) d_1(Z)] - \rho_1^2}{\rho_1} \;\le\; \Pr_{\mu'}[d_1(Z) = 1 \mid d_1(Y) = 1]_{\text{noise } \tau}. \tag{7} $$

**Tail-to-Expectation Utility.** Suppose there exist $V_* > 0$, $c_* \in (0, 1]$, $B_* \ge 4$, and $\gamma_* \in (0, 1]$ such that $\eta \ge \frac{c_*}{1 + V_*}$ and $\Pr_{\mu'}[d_1(Z) = 1 \mid d_1(Y) = 1]_{\text{noise } \tau} \le \frac{B_*}{\sqrt{1 + \gamma_* \tau V_*}}$ for all $\tau \in (0, \frac{1}{2}]$.
- If $V_* \le 1$, then $\eta \ge c_*/2$, so $\ln^+(1/(\eta |B|)) \le \ln(2/c_*)$ pointwise.
- If $V_* > 1$, then $\eta V_* > c_*/2$. For any $t > 0$, set $K := e^{-t}/\eta$. If $K \le 1$, $\Pr_{\nu_1}[|B| < K] = 0$ (since $|B| \ge 1$). If $K > 1$, set $\tau := \frac{1}{2K} = \frac{1}{2}\eta e^t \in (0, \frac{1}{2})$. Since $(1 - \frac{1}{2K})^K \ge \frac{1}{2}$ for all $K \ge 1$, Markov's inequality and (7) give
  $$ \Pr_{\nu_1}\!\left[\ln^+ \frac{1}{\eta |B|} > t\right] = \Pr_{\nu_1}[|B| < K] \;\le\; 2 \sum_{B \neq \emptyset} (1 - \tau)^{|B|} \nu_1(B) \;\le\; \frac{2 B_*}{\sqrt{\gamma_* \tau V_*}} \;\le\; \frac{4 B_*}{\sqrt{\gamma_* c_*}} e^{-t/2}. $$
  Integrating $t \in (0, \infty)$ using $\int_0^\infty \min(1, K_0 e^{-t/2})\,dt = 2 + 2\ln K_0$ (for $K_0 \ge 1$) yields
  $$ \sum_{B \neq \emptyset} \nu_1(B) \ln^+ \frac{1}{\eta |B|} \;\le\; 2 + 2 \ln \frac{4 B_*}{\sqrt{\gamma_* c_*}}. \tag{8} $$
  (Note $2 + 2\ln(4 B_* / \sqrt{\gamma_* c_*}) > \ln(2/c_*)$, so (8) holds for $V_* \le 1$ as well.)

We now verify $\eta$ and bound the tail in all possible cases.

---

#### Case 0: $p_+ > \frac{1}{2}$
Since $\theta - \frac{1}{2} \ge \mu_0$, the standard Chernoff bound gives $\frac{1}{2} < p_+ \le M(\lambda_0) e^{-\lambda_0 \theta} = e^{-D_{\rm KL}(R_{\lambda_0} \| \mu') - \lambda_0/2}$, whence $\lambda_0 < 2\ln 2 < 2$ and $v_{\lambda_0} \le e^2 v$. Moreover $\frac{\rho_1}{p_+} = \frac{\mathrm{Num}(\lambda_0)}{\mathrm{Den}(\lambda_0)} \ge \frac{c_0}{\sqrt{1 + v_{\lambda_0}}}$ (by Lemma 5 and $\mathrm{Den}(\lambda_0) \le 1$), so $\rho_1 \ge \frac{c_0}{2 e \sqrt{1 + v}}$. Since $\alpha \le \frac{1}{2}$, $\alpha\sqrt{\ln(e/\alpha)} \le \frac{1}{2}\sqrt{\ln(2e)} < 1$, giving $\eta \ge \frac{c_0^2}{4 e^2 (1 + v)} > \frac{c_0^2}{320(1 + v)}$. By (6) and (8) with $V_* = v$, $B_* = 4$, $\gamma_* = \frac{1}{2}$, $c_* = c_1 := c_0^2 / 320$, the degree tail is bounded by the Regime 1 bound below.

---

#### Regime 1: $p_+ \le \frac{1}{2}$ and $0 \le \lambda_0 \le 1$
Since $\alpha \le p_+ \le \frac{1}{2}$ and $\psi$ is increasing on $[0, 1]$, we have $\eta \ge \eta_+ := \min(1, \frac{\rho_1^2}{p_+^2 \ln(e/p_+)})$.
Let $A := \mathrm{Den}(\lambda_0) = \E_{R_{\lambda_0}}[e^{-\lambda_0(S' - \theta)} \mathbf{1}_{S' \ge \theta}]$. By Lemma 4 on $[\theta + k, \theta + k + 1)$,
$$ A \;\le\; \min\!\left(1,\; \frac{4}{(1 - e^{-\lambda_0})\sqrt{1 + v_{\lambda_0}}}\right), $$
where the second argument is $+\infty$ if $\lambda_0 = 0$. Write $A = u \cdot \min\!\left(1, \frac{4}{(1 - e^{-\lambda_0})\sqrt{1 + v_{\lambda_0}}}\right)$ with $u \in (0, 1]$.

By Lemma 5, $\frac{\rho_1}{p_+} = \frac{\mathrm{Num}(\lambda_0)}{A} \ge \frac{c_0}{A \sqrt{1 + v_{\lambda_0}}} = \frac{c_0}{u} \max\!\left(\frac{1}{\sqrt{1 + v_{\lambda_0}}}, \frac{1 - e^{-\lambda_0}}{4}\right)$. Because $0 \le \lambda_0 \le 1$, we have $1 + v_{\lambda_0} \le e(1 + v)$ and $1 - e^{-\lambda_0} \ge (1 - e^{-1})\lambda_0 > \frac{1}{2}\lambda_0$, so (noting $1/\sqrt{e} > 1/8$ and $1/8 = 1/8$)
$$ \frac{\rho_1}{p_+} \;\ge\; \frac{c_0}{8 u} \max\!\left(\frac{1}{\sqrt{1 + v}},\; \lambda_0\right). $$
Meanwhile, from $p_+ = M(\lambda_0) e^{-\lambda_0 \theta} A = e^{-D_{\rm KL}(R_{\lambda_0} \| \mu') - \lambda_0/2} A$ and $D_{\rm KL}(R_{\lambda_0} \| \mu') = \int_0^{\lambda_0} t v_t\,dt \le \frac{e}{2}\lambda_0^2 v$,
$$ \ln \frac{e}{p_+} = 1 + D_{\rm KL}(R_{\lambda_0} \| \mu') + \frac{\lambda_0}{2} + \ln \frac{1}{A} \;\le\; \frac{3}{2} + \frac{e}{2}\lambda_0^2 v + \ln\frac{1}{u} + \ln\!\left(1 + \frac{\lambda_0\sqrt{e(1+v)}}{4}\right). $$
Using $\ln(1 + x) \le x$, $\frac{\sqrt{e}}{4} < 1$, and $\ln(1/u) \le u^{-2}$, dividing by $1 + v$ gives
$$ \frac{\ln(e/p_+)}{1 + v} \;\le\; \frac{3/2}{1 + v} + \frac{e}{2}\lambda_0^2 + \frac{1}{u^2(1 + v)} + \frac{\lambda_0}{\sqrt{1 + v}} \;\le\; \frac{5}{u^2} \max\!\left(\frac{1}{\sqrt{1 + v}},\; \lambda_0\right)^2. $$
Hence $\eta \ge \eta_+ \ge \frac{c_0^2}{320(1 + v)} = \frac{c_1}{1 + v}$ where $c_1 := \frac{1}{320 \cdot 552^2} \approx 1.0256 \times 10^{-8}$. Applying (6) and (8) with $V_* = v$, $B_* = 4$, $\gamma_* = \frac{1}{2}$, $c_* = c_1$ yields
$$ \ln 2 + \sum_{B \neq \emptyset} \nu_1(B) \ln^+ \frac{1}{\eta |B|} \;\le\; \ln 2 + 2 + 2\ln\frac{16}{\sqrt{c_1 / 2}} \;<\; 27.33. $$

---

#### Regime 2: $p_+ \le \frac{1}{2}$ and $\lambda_0 > 1$
Define $\mu_W := \E_{R_{\lambda_0}}[W_{\mu'}(Y)] = \sum_{j=2}^r w_j^2 ((1 - q_j) r_j + q_j(1 - r_j))$, where $r_j = r_j(\lambda_0) \ge q_j$.
- Since $1 - q_j \ge 1 - r_j$ and $r_j \ge q_j$, each coordinate satisfies $(1 - q_j) r_j + q_j(1 - r_j) \ge \max(r_j(1 - r_j), q_j(1 - q_j))$, so $\mu_W \ge \max(v_{\lambda_0}, v)$.
- We claim $D_{\rm KL}(R_{\lambda_0} \| \mu') \le \frac{e}{2} \lambda_0^2 \mu_W$. Indeed, for each coordinate $j \ge 2$ with $w = w_j \in (0, 1]$ and $q = q_j$:
  - If $\lambda_0 w \le 1$: $d_j = \int_0^{\lambda_0} s w^2 r_j(s)(1 - r_j(s))\,ds \le \int_0^{\lambda_0} s w^2 e q(1 - q)\,ds = \frac{e}{2}\lambda_0^2 w^2 q(1 - q) \le \frac{e}{2}\lambda_0^2 \E_{R_{\lambda_0}}[W_{\mu', j}]$.
  - If $\lambda_0 w > 1$: by convexity of $u \mapsto \ln(1 - q + q e^u)$, $\ln(1 - q + q e^{\lambda_0 w}) \ge \lambda_0 w q$, so $d_j = \lambda_0 w r_j - \ln(1 - q + q e^{\lambda_0 w}) \le \lambda_0 w (r_j - q) \le \lambda_0 w ((1-q)r_j + q(1-r_j)) = \frac{\lambda_0}{w} \E_{R_{\lambda_0}}[W_{\mu', j}] < \lambda_0^2 \E_{R_{\lambda_0}}[W_{\mu', j}] < \frac{e}{2}\lambda_0^2 \E_{R_{\lambda_0}}[W_{\mu', j}]$.
  Summing over $j = 2, \dots, r$ proves the claim.

Write $A = \mathrm{Den}(\lambda_0) \le \frac{8}{\sqrt{1 + v_{\lambda_0}}}$ (from Lemma 4 and $1 - e^{-\lambda_0} > \frac{1}{2}$) as $A = u \cdot \frac{8}{\sqrt{1 + v_{\lambda_0}}}$ with $u \in (0, 1]$. Using $v_{\lambda_0} \le \mu_W$, $\frac{1}{2}\ln(1 + v_{\lambda_0}) \le \frac{1}{2}\mu_W$, and $\lambda_0 > 1$:
$$ \ln \frac{e}{p_+} = 1 + D_{\rm KL}(R_{\lambda_0} \| \mu') + \frac{\lambda_0}{2} + \ln\frac{\sqrt{1 + v_{\lambda_0}}}{8 u} \;\le\; 1 + \frac{e}{2}\lambda_0^2 \mu_W + \frac{\lambda_0}{2} + \frac{\mu_W}{2} + \ln\frac{1}{u} \;\le\; 3 \lambda_0^2 (1 + \mu_W) + \ln\frac{1}{u}. $$
Meanwhile, combining Lemma 6 ($\frac{\rho_1}{p_+} \ge c_F e^{\lambda_0 / 16}$) and Lemma 5 ($\frac{\rho_1}{p_+} = \frac{\mathrm{Num}}{A} \ge \frac{c_0}{8 u}$) yields
$$ \left(\frac{\rho_1}{p_+}\right)^2 \;\ge\; \max\!\left(c_F^2 e^{\lambda_0 / 8},\; \frac{c_0^2}{64 u^2}\right) \;\ge\; \frac{1}{2} c_F^2 e^{\lambda_0 / 8} + \frac{c_0^2}{128 u^2}. $$

We split into two subcases according to $\mu_W$:

- **Subcase 2A ($\mu_W < 10 \lambda_0 + 100$):** Then $3\lambda_0^2(1 + \mu_W) \le 3\lambda_0^2(10\lambda_0 + 101) \le 333 \lambda_0^3$. Because $\min_{x > 0} e^{x/8} / x^3 = e^3 / 24^3$ (attained at $x = 24$) and $\ln(1/u) \le u^{-2}$, we have
  $$ \eta \;\ge\; \eta_+ \;\ge\; c_2 := \min\!\left(\frac{c_F^2 e^3}{2 \cdot 333 \cdot 24^3},\; \frac{c_0^2}{128}\right) \;=\; \frac{e^3}{666 \cdot 24^3 \cdot 10000^2} \;>\; 2.181 \times 10^{-14}. $$
  Hence $\ln 2 + \sum_{B \neq \emptyset} \nu_1(B) \ln^+(1/(\eta|B|)) \le \ln(2 / c_2) < 32.15$.

- **Subcase 2B ($\mu_W \ge 10 \lambda_0 + 100$):** Because $\min_{x > 0} e^{x/8} / x^2 = e^2 / 16^2$ (attained at $x = 16$) and $\ln(1/u) \le u^{-2}$, we have
  $$ \eta \;\ge\; \eta_+ \;\ge\; \frac{c_3}{1 + \mu_W}, \qquad c_3 := \min\!\left(\frac{c_F^2 e^2}{2 \cdot 3 \cdot 256},\; \frac{c_0^2}{128}\right) \;=\; \frac{e^2}{1536 \cdot 10000^2} \;>\; 4.810 \times 10^{-11}. $$
  We now bound $\Pr_{\mu'}[d_1(Z) = 1 \mid d_1(Y) = 1]_{\text{noise } \tau}$ for $\tau \in (0, \frac{1}{2}]$. Averaging (6) over $Y \sim \mu'$ conditioned on $d_1(Y) = 1$ and changing measure to $R_{\lambda_0}$ gives
  $$ \Pr_{\mu'}[d_1(Z) = 1 \mid d_1(Y) = 1]_{\text{noise } \tau} \;\le\; \frac{4}{\mathrm{Num}} \, \E_{R_{\lambda_0}}\!\left[\frac{e^{\lambda_0(\theta - S'(Y))}}{\sqrt{1 + \frac{\tau}{2} W_{\mu'}(Y)}} \mathbf{1}_{\theta - 1 \le S'(Y) < \theta}\right]. $$
  Split the expectation at $W_{\mu'}(Y) \ge \frac{1}{4}\mu_W$ versus $W_{\mu'}(Y) < \frac{1}{4}\mu_W$. The first part contributes at most $\frac{4}{\sqrt{1 + \frac{\tau}{8}\mu_W}}$. On the second part, $e^{\lambda_0(\theta - S'(Y))} \le e^{\lambda_0}$ and $\mathrm{Num} \ge \frac{c_0}{\sqrt{1 + v_{\lambda_0}}} \ge \frac{c_0}{\sqrt{1 + \mu_W}}$. By the multiplicative Chernoff lower-tail bound for $W_{\mu'}(Y)$ (sum of independent variables in $[0, 1]$ with mean $\mu_W$), $\Pr_{R_{\lambda_0}}[W_{\mu'}(Y) < \frac{1}{4}\mu_W] \le e^{-\frac{9}{32}\mu_W}$. Since $\mu_W \ge 10\lambda_0 + 100$ and $\lambda_0 > 1$, we have $\mu_W > 110$ and $\lambda_0 - \frac{9}{32}\mu_W \le -\frac{29}{160}\mu_W - 10 < -\frac{1}{6}\mu_W - 10$. Using $1 + \mu_W \le 12 e^{\mu_W / 12}$ (as $\max_{x \ge 0} (1+x)e^{-x/12} = \frac{12}{e}e^{1/12} < 5$),
  $$ (1 + \mu_W) e^{\lambda_0 - \frac{9}{32}\mu_W} \;\le\; 12 e^{-\frac{1}{12}\mu_W - 10} \;<\; 12 e^{-19.16} \;<\; 10^{-7} \;<\; c_0. $$
  Therefore the $W_{\mu'}(Y) < \frac{1}{4}\mu_W$ part contributes at most $\frac{4 \sqrt{1 + \mu_W}}{c_0} e^{\lambda_0 - \frac{9}{32}\mu_W} \le \frac{4}{\sqrt{1 + \mu_W}} \le \frac{4}{\sqrt{1 + \frac{\tau}{8}\mu_W}}$. Summing both parts gives
  $$ \Pr_{\mu'}[d_1(Z) = 1 \mid d_1(Y) = 1]_{\text{noise } \tau} \;\le\; \frac{8}{\sqrt{1 + \frac{\tau}{8}\mu_W}} \qquad \forall \tau \in (0, \tfrac{1}{2}]. $$
  Applying (8) with $V_* = \mu_W$, $B_* = 8$, $\gamma_* = \frac{1}{8}$, $c_* = c_3$ yields
  $$ \ln 2 + \sum_{B \neq \emptyset} \nu_1(B) \ln^+ \frac{1}{\eta |B|} \;\le\; \ln 2 + 2 + 2\ln\frac{32}{\sqrt{c_3 / 8}} \;<\; 35.462. $$

Combining all cases in (5), $\Phi_1(f, \mu') \le \ln 13 + 35.462 < 38.027$. $\blacksquare$

---

### Proof of Theorem 1

Let $f : \{0, 1\}^r \to \{-1, 1\}$ be a weighted LTF and $\mu = \bigotimes_{i=1}^r \mathrm{Bern}(q_i)$ a product measure. Flipping coordinates with negative weights ($y_i \mapsto 1 - y_i$, $q_i \mapsto 1 - q_i$, which preserves $\mathcal{E}_\mu, \I_\mu, \Var_\mu, \Delta_\mu$ identically), deleting zero-weight coordinates, and sorting remaining weights in nonincreasing order gives $w_1 \ge w_2 \ge \dots \ge w_r > 0$, so $f$ is monotone increasing.

We first prove $\mathcal{E}_\mu(f) \le A \cdot \I_\mu(f)$ with $A := 5 + \ln 2 + 38.027 < 43.721$ by induction on $r$. For $r = 0$, $\mathcal{E}_\mu(f) = 0 = \I_\mu(f)$. For $r \ge 1$, peel coordinate $1$:
- If $\rho_1 = 0$, $f$ does not depend on $y_1$ and $\mathcal{E}_\mu(f) = \mathcal{E}_{\mu'}(f^+) \le A \cdot \I_{\mu'}(f^+) = A \cdot \I_\mu(f)$.
- If $\rho_1 = 1$, $f(y) = 2 y_1 - 1$ is a dictator and $\mathcal{E}_\mu(f) = 0 \le A \cdot \I_\mu(f)$.
- If $0 < \rho_1 < 1$, (1) and Proposition 5 give $\Delta_1 \mathcal{E}_\mu(f) \le (5 + \ln 2) J_1(f) + 38.027 \, \I_1(f) \le A \cdot \I_1(f)$ (since $J_1(f) \le \I_1(f)$). Because $f^+$ and $f^-$ are weighted LTFs on $r - 1$ variables, the induction hypothesis yields
  $$ \mathcal{E}_\mu(f) = q_1 \mathcal{E}_{\mu'}(f^+) + (1 - q_1)\mathcal{E}_{\mu'}(f^-) + \Delta_1 \mathcal{E}_\mu(f) \;\le\; A \bigl(q_1 \I_{\mu'}(f^+) + (1 - q_1)\I_{\mu'}(f^-) + \I_1(f)\bigr) \;=\; A \cdot \I_\mu(f). $$

Finally, the class $\mathcal{C}_{\rm LTF}$ of monotone weighted LTFs is closed under single-coordinate restrictions. Applying Theorem 2 with $A = 43.721$ yields
$$ \mathcal{E}_\mu(f) \;\le\; \max(4 A,\; 5 + \ln 6) \cdot \Delta_\mu(f) \;=\; 4 A \cdot \Delta_\mu(f) \;<\; 174.884 \, \Delta_\mu(f). $$
Dividing by $\ln 2$ gives $\HH_\mu^+(f) = \mathcal{E}_\mu(f) / \ln 2 < 252.31 \, \Delta_\mu(f) < 253 \, \Delta_\mu(f)$. $\blacksquare$

---

### Proof of Corollary 3

We first record the exact product-biased $\mathrm{FEI}^+$ bound for parity gates $g(y) = \pm \prod_{i=1}^r (2 y_i - 1)$ under $\mu = \bigotimes_{i=1}^r \mathrm{Bern}(q_i)$. Set $m_i := 2 q_i - 1 \in (-1, 1)$ and $v_i := 1 - m_i^2 = \sigma_i^2$. Since $2 y_i - 1 = m_i + \sqrt{v_i}\,\phi_i(y_i)$, we have $\widehat{g}_\mu(S)^2 = (\prod_{i \in S} v_i)(\prod_{i \notin S} m_i^2)$, so $\sigma_S^2 / \widehat{g}_\mu(S)^2 = \prod_{i \notin S} m_i^{-2}$. Thus
$$ \mathcal{E}_\mu(g) = \sum_{S \neq \emptyset} \widehat{g}_\mu(S)^2 \sum_{i \notin S} \ln \frac{1}{m_i^2} = \sum_{i=1}^r m_i^2 \ln \frac{1}{m_i^2} \left(1 - \prod_{j \neq i} m_j^2\right) \;\le\; \sum_{i=1}^r v_i \left(1 - \prod_{j \neq i} m_j^2\right), $$
using $x \ln(1/x) \le 1 - x$ for $x = m_i^2 \in (0, 1]$ (with $0\ln 0 = 0$). Meanwhile, $\I_\mu(g) = \sum_{i=1}^r v_i$ and $\Var_\mu(g) = 1 - \prod_{j=1}^r m_j^2 = \sum_{i=1}^r v_i \prod_{j < i} m_j^2 = \sum_{i=1}^r v_i \prod_{j > i} m_j^2$. Therefore
$$ 2 \Delta_\mu(g) = \sum_{i=1}^r v_i \left[\left(1 - \prod_{j < i} m_j^2\right) + \left(1 - \prod_{j > i} m_j^2\right)\right] \;\ge\; \sum_{i=1}^r v_i \left(1 - \prod_{j \neq i} m_j^2\right) \;\ge\; \mathcal{E}_\mu(g), $$
using $(1 - a) + (1 - b) \ge 1 - ab$ for $a, b \in [0, 1]$. Hence $\HH_\mu^+(g) \le \frac{2}{\ln 2} \Delta_\mu(g) < 2.89 \, \Delta_\mu(g) < 253 \, \Delta_\mu(g)$.

By O'Donnell–Tan's exact composition identities (`arXiv:1304.1347v1`; Shmalo `arXiv:2610.16069v1`, Proposition 7.1 & Corollary 7.2), if $F = g(f_1, \dots, f_m)$ on disjoint input blocks with $\eta_i = \E_{\mu_i}[f_i]$ and $v_i = 1 - \eta_i^2 > 0$, then $\HH_\mu^+(F) = \HH_\eta^+(g) + \sum_{i=1}^m \frac{\I_i^\eta(g)}{v_i} \HH_{\mu_i}^+(f_i)$ and $\Delta_\mu(F) = \Delta_\eta(g) + \sum_{i=1}^m \frac{\I_i^\eta(g)}{v_i} \Delta_{\mu_i}(f_i)$. By bottom-up induction on the formula tree (removing any constant child subformulas), every read-once formula $F$ over arbitrary weighted LTF gates and parity gates satisfies $\HH_\mu^+(F) \le 253 \, \Delta_\mu(F)$ under every product measure $\mu$.

Finally, under the uniform measure, $\HH(F) = (1 - \Var(F))\log_2\frac{1}{1 - \Var(F)} + \HH^+(F) \le (\log_2 e)\Var(F) + 253(\I(F) - \Var(F)) \le 253 \, \I(F)$ since $(1 - v)\log_2\frac{1}{1 - v} \le (\log_2 e)v$ for all $v \in [0, 1]$ and $253 > \log_2 e$. $\blacksquare$

---

## 6. Proof of Proposition 4 (Diagonal-Pair Weighted LTF Obstruction)

Fix an integer $s \ge 2$ and let $M \ge 10 s^2$, $\delta := M^{-4 s}$, and $0 < \varepsilon_1 < \varepsilon_2 < \dots < \varepsilon_s < \frac{1}{4}$. Define the weighted LTF $f_s : \{0, 1\}^{2s} \to \{-1, 1\}$ on variables $(y_1, \dots, y_s, y'_1, \dots, y'_s)$ by
$$ f_s(y, y') := 2 \cdot \mathbf{1}\!\left[\sum_{j=1}^s \left(\frac{1}{2} + \varepsilon_j\right) y_j + \sum_{k=1}^s \left(\frac{1}{2} - \varepsilon_k\right) y'_k \;\ge\; 1\right] - 1, $$
under the product measure $\mu_s$ with $q_j := \delta M^{-j}$ and $q'_k := \delta M^{+k}$ ($1 \le j, k \le s$). Note $q'_s = \delta M^s = M^{-3s} \ll 1$.

Let $A_s := \{f_s = 1\}$. No single variable has weight $\ge 1$, so every $x \in A_s$ has Hamming weight $|x| \ge 2$. Among all pairs of weight $2$:
- Each *diagonal pair* $\{y_j = 1, y'_j = 1\}$ has linear score $(\frac{1}{2}+\varepsilon_j) + (\frac{1}{2}-\varepsilon_j) = 1 \ge 1$ and $\mu_s$-probability $q_j q'_j (1 - O(q'_s)) = \delta^2 (1 - O(M^{-3s}))$.
- Every *upper-triangle pair* $\{y_j = 1, y'_k = 1\}$ with $j > k$ has score $1 + \varepsilon_j - \varepsilon_k > 1$ and probability $\le q_j q'_k = \delta^2 M^{-(j - k)} \le \delta^2 / M$.
- Every *lower-triangle pair* $\{y_j = 1, y'_k = 1\}$ with $j < k$ has score $1 + \varepsilon_j - \varepsilon_k < 1$, so it is **not** in $A_s$.
- Every *left-left pair* $\{y_{j_1} = 1, y_{j_2} = 1\}$ has probability $\le \delta^2 M^{-3}$.
- No *right-right pair* reaches score $1$.
- The total $\mu_s$-probability of all points of Hamming weight $\ge 3$ is at most $\sum_{t=3}^{2s} \binom{2s}{t} (q'_s)^t \le 2^{2s} M^{-9s} \ll \delta^2 / M$ (since $\delta^2 = M^{-8s}$).

Hence $\alpha_s := \mu_s(A_s) = s \delta^2 (1 + O(s / M)) = s \delta^2 (1 + O(1/s))$, and the conditional law $\mu_{A_s}$ puts probability $\frac{1}{s}(1 + O(1/s))$ on each of the $s$ disjoint diagonal pairs $e_j + e'_j$, and total probability $O(1/s)$ on all remaining states. Therefore:
1. **Total correlation vs. influence:** $H(\mu_{A_s}) = \ln s + O(1)$, while every coordinate $i \in [2s]$ has conditional marginal $\Pr_{\mu_{A_s}}[x_i = 1] = \frac{1}{s}(1 + O(1/s))$, giving $\sum_{i=1}^{2s} H(\mu_{A_s}^{(i)}) = 2s \cdot \frac{1}{s}\ln(e s) + O(1) = 2\ln s + O(1)$. Hence $\mathrm{TC}(\mu_{A_s}) = \ln s + O(1)$. Meanwhile, every diagonal pair has exactly $2$ pivotal $1$-bits, so $\I_j(f_s) = 4 \delta^2(1 + O(1/s))$ and $\I'_j(f_s) = 4 \delta^2(1 + O(1/s))$ for all $j$, yielding $\I_{\mu_s}(f_s) = 8 s \delta^2 (1 + O(1/s)) = 8 \alpha_s(1 + O(1/s))$. Thus
   $$ \frac{\alpha_s \, \mathrm{TC}(\mu_{A_s})}{\I_{\mu_s}(f_s)} \;=\; \frac{\ln s + O(1)}{8} \longrightarrow +\infty. $$
2. **Shmalo's Section 6 normalization credit (`bias:credit`):** Every weight-$2$ state in $A_s$ has exactly $2$ pivotal $1$-bits, and all states of Hamming weight $\ge 3$ contribute $O(s \delta^2 (4/M)^s)$ to $\I_{\mu_s}$ and $\alpha_s$, while $V_s = 4\alpha_s(1 - \alpha_s)$ differs from $4\alpha_s$ by $O(s^2 \delta^4) = O(s\delta^2 M^{-3s})$. Hence $|2 V_s - \I_{\mu_s}(f_s)| = O(s \delta^2 (M^{-3s} + (4/M)^s))$, so $(2 V_s - \I_{\mu_s})\ln(1/\delta) / V_s = O(s \ln M \cdot (4/M)^s) = o(1/s)$ since $M \ge 10 s^2$. Moreover, $\rho_j = q'_j(1 + O(1/M)) = \delta M^j(1 + O(1/M))$ and $\rho'_j = q_j(1 + O(1/M)) = \delta M^{-j}(1 + O(1/M))$, with $\I_j - \I'_j = 4 \delta^2 (\frac{\mathbf{1}_{j \ge 2} - \mathbf{1}_{j \le s - 1}}{M} + O(M^{-2}))$ from the geometric upper-triangle sums $\sum_{d=1}^{j-1} M^{-d}$ and $\sum_{d=1}^{s-j} M^{-d}$, so $\sum_{j=1}^s (\I_j - \I'_j) j \ln M = 4 \delta^2 (\frac{(s-1)\ln M}{M} + O(\frac{s^2 \ln M}{M^2})) = V_s \cdot O(\frac{\ln M}{M}) = V_s \cdot o(1/s)$ and
   $$ \ln \frac{4 \rho_j}{V_s} + \ln \frac{4 \rho'_j}{V_s} = \ln \frac{M^j}{s \delta} + \ln \frac{M^{-j}}{s \delta} + O(1/s) = 2\ln\frac{1}{\delta} - 2\ln s + O(1/s). $$
   Summing over $j = 1, \dots, s$ gives $\sum_{i=1}^{2s} \I_i \ln^+(4\rho_i/V_s) = \I_{\mu_s}\ln(1/\delta) - 2 V_s \ln s + V_s \cdot O(1/s) = V_s(2\ln(1/\delta) - 2\ln s + O(1/s))$. Subtracting from $V_s \ln(1/V_s) = V_s(2\ln(1/\delta) - \ln(4s) + O(1/s))$ yields
   $$ \frac{V_s \ln(1/V_s) - \sum_{i=1}^{2s} \I_i \ln^+(4\rho_i / V_s)}{\I_{\mu_s}(f_s)} \;=\; \frac{V_s(\ln s - \ln 4 + O(1/s))}{2 V_s(1 + o(1/s))} \;=\; \frac{1}{2}\ln s - \ln 2 + O(1/s) \longrightarrow +\infty. $$
3. **Actual biased $\mathrm{FEI}^+$ ratio:** On each diagonal pair $S_j = \{j, j'\}$, $\widehat{f_s}(S_j) = \frac{1}{2}\sigma_j \sigma'_j(1 + O(1/s))$, so $P(S_j) = \frac{1}{4}\sigma_{S_j}^2(1 + O(1/s)) = 4 \delta^2(1 + O(1/s))$ and $\log_2(\sigma_{S_j}^2 / P(S_j)) = 2 + O(1/s)$. For all other nonempty sets $S$: $\Delta_{\mu_s}(f_s) - \sum_{j=1}^s P(S_j) = \I_{\mu_s} - V_s - \sum_j P(S_j) = O(s \delta^2 / M)$, and for $\HH_{\mu_s}^+(f_s)$ the contributions are bounded by $\frac{1}{e\ln 2}\sum_{|S|\ge 3}\sigma_S^2 = O((8 M^{-3s})^3) = O(\delta^2 M^{-s})$ for $|S| \ge 3$, $O(s^2 \log M \cdot \delta^2 M^{-3s})$ for singletons, $O(s^3 \log M \cdot \delta^2 M^{-5s})$ for lower-triangle and right-right pairs, and $O(s \delta^2 / M)$ for upper-triangle and left-left pairs. Thus $\HH_{\mu_s}^+(f_s) = 8 s \delta^2 (1 + O(1/s))$ and $\Delta_{\mu_s}(f_s) = 4 s \delta^2(1 + O(1/s))$, giving $\HH_{\mu_s}^+(f_s) / \Delta_{\mu_s}(f_s) \to 2$. $\blacksquare$
