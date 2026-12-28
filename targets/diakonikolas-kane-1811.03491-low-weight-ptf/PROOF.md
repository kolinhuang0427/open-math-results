# Elementary Low Integer-Weight Approximation for Proper Degree-$d$ PTFs

**Target:** `targets/diakonikolas-kane-1811.03491-low-weight-ptf`  
**Owner:** `scout-3` · **Date (UTC):** `2026-12-28`  
**External dependencies:** Four standard theorems in analysis of Boolean functions recalled in Diakonikolas–Servedio–Tan–Wan (*Theory of Computing* 10(2):27–53, 2014, §2.1, `doi:10.4086/toc.2014.v010a002`): Bonami–Beckner hypercontractivity (`Theorem 2.1`/`2.2`), weak anti-concentration of zero-mean low-degree Boolean polynomials (`Theorem 2.3`), Carbery–Wright Gaussian anti-concentration (`Theorem 2.4`), and the Mossel–O'Donnell–Oleszkiewicz invariance principle (`Theorem 2.5`). The anti-concentrated decision tree (Lemma 1) is derived in full from these four results following DSTW `Lemmas 3.5, 3.9, 3.14` and `Claim 4.2`; the multi-scale kernel-vanishing rounding (Lemma 2 and Theorem 1) is 100% self-contained elementary linear algebra.

---

## 1. Conventions and Main Theorem

For $n \ge 1$ and $x \in \{-1, 1\}^n$, we use the orthonormal Fourier basis $\chi_S(x) := \prod_{i \in S} x_i$ ($S \subseteq [n]$) under the uniform distribution on $\{-1, 1\}^n$, writing $\widehat{g}(S) := \mathbb{E}_x[g(x)\chi_S(x)]$, $\|g\|_2 := \mathbb{E}_x[g(x)^2]^{1/2} = (\sum_S \widehat{g}(S)^2)^{1/2}$, $\operatorname{Inf}_i(g) := \sum_{S \ni i} \widehat{g}(S)^2$, and $\operatorname{Inf}(g) := \sum_{i=1}^n \operatorname{Inf}_i(g)$. For a multilinear polynomial $g(x) = \sum_{|S| \le d} \widehat{g}(S) \chi_S(x)$ of degree at most $d$, $\operatorname{Inf}(g) \le d \operatorname{Var}[g]$.

Throughout, $\operatorname{sign}(t) = +1$ for $t > 0$, $\operatorname{sign}(t) = -1$ for $t < 0$, and $\operatorname{sign}(0) = s_0$ for a fixed convention $s_0 \in \{-1, +1\}$.

### Theorem 1 (Elementary Proper Degree-$d$ Low Integer-Weight Approximation)

Let $n \ge 1$, $d \ge 1$, $\varepsilon \in (0, 1/2)$, and let $f : \{-1, 1\}^n \to \{-1, 1\}$ be any degree-$d$ polynomial threshold function, $f(x) = \operatorname{sign}(p(x))$ where $\deg(p) \le d$. Then there exists a polynomial
$$Q(x) = \sum_{\substack{S \subseteq [n] \\ |S| \le d}} H_S \chi_S(x)$$
of degree at most $d$ with exact **integer** coefficients $H_S \in \mathbb{Z}$ such that
$$\Pr_{x \sim \{-1, 1\}^n}\bigl[\operatorname{sign}(Q(x)) \neq f(x)\bigr] \le \varepsilon$$
and
$$\sum_{|S| \le d} H_S^2 \le n^d \cdot 2^{2^{2^{D + O(1)}}} = O(n^d) \cdot \exp\!\Bigl(\exp\!\Bigl(\exp\!\bigl((d/\varepsilon)^{O(d)}\bigr)\Bigr)\Bigr),$$
where $D = (d/\varepsilon)^{O(d)}$ (with an absolute implicit constant independent of $n, d, \varepsilon$). In particular,
$$\max_{|S| \le d} |H_S| \le n^{d/2} \cdot F(d, \varepsilon), \qquad \sum_{|S| \le d} |H_S| \le n^d \cdot F(d, \varepsilon)$$
with $F(d, \varepsilon) := \exp(\exp(\exp((d/\varepsilon)^{O(d)})))$.

*(Note: For $d = 0$, $f$ is constant and $Q \equiv \pm 1$ has $\sum H_S^2 = 1$ and error $0$.)*

This replaces the non-elementary $\operatorname{poly}(\mathrm{Ackermann}(d + O(1), 1/\varepsilon))$ factor in Diakonikolas–Kane (`arXiv:1811.03491v1`, *STOC 2019*, Theorem `thm:lowwt`) with a fixed tower height of $3$ in $1/\varepsilon$ (and $4$ in $d$) for all $d \ge 1$.

---

## 2. Standard Analytical Preliminaries (DSTW 2014 §2.1)

We invoke the following four standard theorems for any multilinear degree-$d$ polynomial $g : \{-1, 1\}^m \to \mathbb{R}$ ($d \ge 1$, $m \ge 0$):
- **(P1) Hypercontractivity (Bonami–Beckner; DSTW Theorem 2.1):** For all $q > 2$, $\|g\|_q \le (q - 1)^{d/2} \|g\|_2$.
- **(P2) Tail bound (DSTW Theorem 2.2):** For all $t \ge (2e^2)^{d/2}$, $\Pr_x[|g(x)| \ge t \|g\|_2] \le \exp(-c_{\mathrm{hc}} t^{2/d})$ with $c_{\mathrm{hc}} := e^{-2}$. *(Proof from (P1): apply Markov to $|g|^q$ with $q = 1 + t^{2/d}/e^2 > 2$, yielding $\Pr[|g| \ge t\|g\|_2] \le ((q-1)^{d/2}/t)^q = e^{-q} < \exp(-t^{2/d}/e^2)$.)*
- **(P3) Weak anti-concentration (DSTW Theorem 2.3):** There is an absolute constant $C_0 > 1$ such that if $g \not\equiv 0$ and $\mathbb{E}[g] = 0$, then $\Pr_x[g(x) > C_0^{-d} \|g\|_2] > C_0^{-d}$. Set $C := C_0^2 > C_0 > 1$.
- **(P4) Gaussian anti-concentration + invariance principle (Carbery–Wright & MOO; DSTW Theorems 2.4–2.5):** There is an absolute constant $C_{\mathrm{ac}} \ge 1$ such that if $\operatorname{Var}[g] = 1$ and $\max_i \operatorname{Inf}_i(g) \le \theta$, then for every $s \in \mathbb{R}$ and every $\lambda_0 > 0$,
  $$\Pr_x\bigl[|g(x) - s| \le \lambda_0\bigr] \le C_{\mathrm{ac}} d \bigl(\theta^{1/(8d)} + \lambda_0^{1/d}\bigr).$$
  *(This combines DSTW Theorem 2.5, giving $|\Pr_x[g(x) \le t] - \Pr_{G \sim \mathcal{N}^m}[g(G) \le t]| \le O(d\theta^{1/(8d)})$ uniformly in $t$ — applied at $t = s + \lambda_0$ and $t = s - \lambda_0$, with continuity of $g(G)$ handling strict inequalities — and DSTW Theorem 2.4, giving $\Pr_G[|g(G) - s| \le \lambda_0] \le O(d\lambda_0^{1/d})$.)*

---

## 3. Lemma 1: Anti-Concentrated Decision Tree for Degree-$d$ PTFs

### Lemma 1 (Strong Relative Anti-Concentration at Almost All Leaves)

Let $d \ge 1$, $\beta, \delta \in (0, 1/2)$, and let $p : \{-1, 1\}^n \to \mathbb{R}$ be a multilinear polynomial of degree at most $d$ with $p(x) \neq 0$ for all $x \in \{-1, 1\}^n$. Define
$$\tau := \left(\frac{\beta}{4 C_{\mathrm{ac}} d^2}\right)^{8d} \in (0, e^{-1}), \qquad \lambda := \frac{\tau}{3\bigl(2 e^2 \ln(2/\beta)\bigr)^{d/2}} \in (0, 1/4).$$
*(Note: $\lambda$ depends only on $d, \beta$.)* Then there exists a rooted binary decision tree $T$ querying variables of $[n]$ at internal nodes (never repeating a variable on a root-to-leaf path), of depth at most
$$D(d, \beta, \delta) = \left(\frac{d}{\beta}\right)^{O(d)} \ln(1/\delta),$$
such that with probability at least $1 - \delta$ over a uniform random root-to-leaf path $\rho$ of $T$, the restricted polynomial $p_\rho$ (on the remaining variables $T_\rho := [n] \setminus \mathrm{vars}(\rho)$) satisfies
$$\Pr_{x_{T_\rho} \sim \{-1, 1\}^{T_\rho}}\bigl[|p_\rho(x_{T_\rho})| \le \lambda \|p_\rho\|_2\bigr] \le \beta.$$

*(Crucially, this applies to the exact same representation $p_\rho$ at every leaf — both the $\tau$-regular leaves AND the large-critical-index leaves of DSTW Lemma 3.5!)*

### Proof of Lemma 1

Recall DSTW Definition 3.1: for a polynomial $g$ on $m \ge 1$ variables ordered so $\operatorname{Inf}_1(g) \ge \dots \ge \operatorname{Inf}_m(g)$ and any $\theta > 0$, the *$\theta$-critical index* $\ell \in \{0, 1, \dots, m - 1\} \cup \{+\infty\}$ is the least $i$ such that $\operatorname{Inf}_{i+1}(g) \le \theta \sum_{j=i+1}^m \operatorname{Inf}_j(g)$ (or $+\infty$ if none exists). If $\ell = 0$, $g$ is called *$\theta$-regular*. For every integer $j \in [0, \min(\ell, m)]$, induction yields $\sum_{i=j+1}^m \operatorname{Inf}_i(g) \le (1 - \theta)^j \operatorname{Inf}(g)$ (DSTW Lemma 3.2).

Call a leaf $\rho$ of a decision tree *good* if $\Pr_{x_{T_\rho}}[|p_\rho(x_{T_\rho})| \le \lambda \|p_\rho\|_2] \le \beta$, and *bad* otherwise. Observe first that **every nonzero constant polynomial** (in particular, every leaf with $T_\rho = \emptyset$ or $\operatorname{Var}[p_\rho] = 0$, since $p(x) \neq 0$ everywhere) satisfies $|p_\rho| = \|p_\rho\|_2 > \lambda \|p_\rho\|_2$ identically, so is good with failure probability $0$.

**Step 1 ($\tau$-regular implies good).** Suppose $g := p_\rho$ is nonzero and $\tau$-regular. Set $\mu := \mathbb{E}[g]$ and $v := \operatorname{Var}[g]$, so $\|g\|_2^2 = \mu^2 + v$. If $v = 0$, $g$ is good. Otherwise assume $v > 0$, and set $t_\beta := (2 e^2 \ln(2/\beta))^{d/2} \ge (2e^2)^{d/2}$ (so (P2) gives $\Pr[|h| \ge t_\beta \|h\|_2] \le \exp(-2\ln(2/\beta)) = \beta^2/4 < \beta$ for any degree-$\le d$ polynomial $h$).
- *If $|\mu| \ge 2 t_\beta \sqrt{v}$:* Then $\|g\|_2 \le |\mu| + \sqrt{v} \le 2|\mu|$ (as $t_\beta > 1$), so $|g(x)| \le \lambda \|g\|_2 < \frac{1}{4}\|g\|_2 \le \frac{1}{2}|\mu|$ implies $|g(x) - \mu| \ge \frac{1}{2}|\mu| \ge t_\beta \sqrt{v} = t_\beta \|g - \mu\|_2$, which has probability $\le \beta$ by (P2).
- *If $|\mu| < 2 t_\beta \sqrt{v}$:* Then $\|g\|_2 \le |\mu| + \sqrt{v} \le (2 t_\beta + 1)\sqrt{v} \le 3 t_\beta \sqrt{v}$, so $\lambda \|g\|_2 \le \tau \sqrt{v}$. Set $\tilde{g} := (g - \mu)/\sqrt{v}$, which has $\operatorname{Var}[\tilde{g}] = 1$, $\operatorname{Inf}(\tilde{g}) \le d$, and $\max_i \operatorname{Inf}_i(\tilde{g}) \le \tau \operatorname{Inf}(\tilde{g}) \le d\tau$ (by $\tau$-regularity). Applying (P4) with $\theta = d\tau$, $\lambda_0 = \tau$, and $s = -\mu/\sqrt{v}$ gives
  $$\Pr_x\bigl[|g(x)| \le \lambda \|g\|_2\bigr] \le \Pr_x\bigl[|\tilde{g}(x) - s| \le \tau\bigr] \le C_{\mathrm{ac}} d\bigl((d\tau)^{1/(8d)} + \tau^{1/d}\bigr) \le 2 C_{\mathrm{ac}} d (d\tau)^{1/(8d)} \le \beta$$
  (since $d \ge 1$ and $\tau \le 1 \implies \tau^{1/d} \le \tau^{1/(8d)} \le (d\tau)^{1/(8d)}$, and $(d\tau)^{1/(8d)} = d^{1/(8d)} \frac{\beta}{4 C_{\mathrm{ac}} d^2} \le \frac{\beta}{4 C_{\mathrm{ac}} d}$).

Hence every $\tau$-regular $p_\rho$ is good!

**Step 2 (One-stage DSTW Lemma 3.14 dichotomy).** Set the following explicit parameters (all depending only on $d, \beta$):
- Set $c_2 := 4 e^2$ (so for degree-$2d$ applications of (P2) with $c_{\mathrm{hc}} = e^{-2}$, any $t = (c_2 \ln X)^d$ with $X \ge 2$ satisfies $t \ge (2 e^2)^d$ since $4 \ln 2 > 2$, and $\exp(-c_{\mathrm{hc}} t^{1/d}) = X^{-4} \le X^{-1}$). Define $t_i := (c_2 \ln(C^d 4^{i+2} / \tilde{\tau}))^d$ for $i \ge 0$, which gives failure probability $\le \tilde{\tau} / (C^d 4^{i+2})$ in DSTW Claim 3.12.
- Let $M_0 := \max(1, \ln C)$ and $C_{\mathrm{reg}} := 84 c_2 M_0$. We verify $3^d t_i \le 2^i (C_{\mathrm{reg}} d (1 + \ln d) \ln(1/\tilde{\tau}))^d$ for all $d \ge 1$, $i \ge 0$, $\tilde{\tau} \in (0, e^{-1})$:
  *Check:* $c_2 \ln(C^d 4^{i+2}/\tilde{\tau}) \le 2 c_2 (d \ln C + i + 2 + \ln(1/\tilde{\tau}))$ (since $\ln 4 < 2$). Write $s := d (1 + \ln d) \ln(1/\tilde{\tau}) \ge 1$.
  - If $i \le 10 d (1 + \ln d)$, then $i \le 10 s$, so $d \ln C + i + 2 + \ln(1/\tilde{\tau}) \le (M_0 + 13) s \le 14 M_0 s$, giving $3^d t_i \le (6 c_2 \cdot 14 M_0 s)^d = (C_{\mathrm{reg}} s)^d \le 2^i (C_{\mathrm{reg}} s)^d$.
  - If $i > 10 d (1 + \ln d)$, then $d \ln C + i + 2 + \ln(1/\tilde{\tau}) \le (M_0 + 4) i \ln(1/\tilde{\tau}) \le 5 M_0 i \ln(1/\tilde{\tau})$, and $i^d \le 2^i$! *(Check $d \ln i \le i \ln 2$: for $d = 1$ and $i > 10$, $\ln i / i < \ln 10 / 10 < 0.24 < \ln 2$; for $d \ge 2$ and $i > 10 d(1 + \ln d)$, since $u \mapsto (\ln u)/u$ decreases for $u > e$, $(\ln i)/i \le (\ln(10 d(1+\ln d))) / (10 d(1+\ln d)) \le (5(1+\ln d))/(10 d(1+\ln d)) = 1/(2d) < (\ln 2)/d$ because $10 d(1+\ln d) < e^{5(1+\ln d)}$ for all $d \ge 2$.)* Hence $3^d t_i \le (30 c_2 M_0 \ln(1/\tilde{\tau}))^d \cdot i^d \le 2^i (C_{\mathrm{reg}} s)^d$!
  Exact for **all** $d \ge 1, i \ge 0, \tilde{\tau} \in (0, e^{-1})$!
- Define $u := 2 C_{\mathrm{reg}} d (1 + \ln d) \ln(1/\tau) \ge 4 d$, $A := u^3$, and $\tilde{\tau} := \tau / A^d \in (0, \tau)$.
  *Check $(C_{\mathrm{reg}} d (1 + \ln d) \ln(1/\tilde{\tau}))^d \cdot \tilde{\tau} \le \tau$:* we have $\ln(1/\tilde{\tau}) = \ln(1/\tau) + d \ln A = \ln(1/\tau) + 3d \ln u$. Using $\ln u \le 2 u^{1/2}$ (true for all $u \ge 1$), $\ln(1/\tilde{\tau}) \le (1 + 6d u^{1/2}) \ln(1/\tau) \le 7 d u^{1/2} \ln(1/\tau)$. Thus $C_{\mathrm{reg}} d (1 + \ln d) \ln(1/\tilde{\tau}) \le \frac{u}{2} \cdot 7 d u^{1/2} \le 4 d u^{3/2} \le u^3 = A$ (since $u \ge 4d \implies u^{3/2} \ge 8 d^{3/2} \ge 4d$). Raising to the $d$-th power and multiplying by $\tilde{\tau} = \tau / A^d$ gives $\le \tau$!
- Define $t^* := \frac{1}{2 C^d}$, $t_\beta := (2 e^2 \ln(2/\beta))^{d/2}$, $t_Q := (c_2 \ln(2 C^d))^d \ge (2 e^2)^d$ (so (P2) for degree-$2d$ $Q_0$ gives $\Pr[Q_0 > t_Q \|Q_0\|_2] \le 1/(2C^d)$), and
  $$\alpha := \ln\!\left(\max\!\left\{2d,\; \frac{d \cdot 3^d \cdot t_Q \cdot (2 t_\beta)^2}{(t^*)^2}\right\}\right) = O\bigl(d (1 + \ln d) + d \ln\ln(2/\beta)\bigr).$$
- Set $K_{\mathrm{stage}} := \lceil \alpha / \tilde{\tau} \rceil$.

**Claim (One stage):** For any node $\rho$ where $p_\rho$ is *not* good (so $\operatorname{Var}[p_\rho] > 0$, $m := |T_\rho| \ge 1$, and $p_\rho$ is not $\tau$-regular, hence not $\tilde{\tau}$-regular), there is a complete decision tree of depth at most $K_{\mathrm{stage}}$ on variables of $T_\rho$ such that a uniform random root-to-leaf path $\rho_1$ makes $p_{\rho, \rho_1}$ good with probability at least $1/(2 C^d)$.

*Proof of Claim:* Rescale $g := p_\rho / \sqrt{\operatorname{Var}[p_\rho]}$ so $\operatorname{Var}[g] = 1$, and order $T_\rho$ so $\operatorname{Inf}_1(g) \ge \dots \ge \operatorname{Inf}_m(g)$. Let $\ell$ be the $\tilde{\tau}$-critical index of $g$. Since $g$ is not $\tilde{\tau}$-regular, $\ell \ge 1$.
1. **Small critical index ($1 \le \ell < K_{\mathrm{stage}}$ and $\ell < m$):** Query the first $\ell$ variables (depth $\ell < K_{\mathrm{stage}}$).
   - If $\sum_{j=\ell+1}^m \operatorname{Inf}_j(g) = 0$, then every $g_{\rho_1}$ is a nonzero constant, hence good with probability $1$.
   - Otherwise $\sum_{j=\ell+1}^m \operatorname{Inf}_j(g) > 0$. By DSTW Lemma 3.10 (using (P3) on the degree-$\le 2d$ polynomial $A(\rho_1) = \sum_{j=\ell+1}^m \operatorname{Inf}_j(g_{\rho_1}) - \sum_{j=\ell+1}^m \operatorname{Inf}_j(g)$ — which is either identically $0$, giving probability $1$, or nonzero zero-mean, giving probability $> C_0^{-2d} = C^{-d}$), $\Pr_{\rho_1}[\sum_{j=\ell+1}^m \operatorname{Inf}_j(g_{\rho_1}) \ge \sum_{j=\ell+1}^m \operatorname{Inf}_j(g)] \ge C^{-d}$. By DSTW Lemma 3.11 (bucketing coordinates with $\operatorname{Inf}_r(g) / \sum_{j=\ell+1}^m \operatorname{Inf}_j(g) \in (\tilde{\tau}/2^{i+1}, \tilde{\tau}/2^i]$ for $i \ge 0$, at most $2^{i+1}/\tilde{\tau}$ coordinates per bucket; coordinates with $\operatorname{Inf}_r(g) = 0$ have $\operatorname{Inf}_r(g_{\rho_1}) = 0$ identically; Claim 3.12 with $t_i$ and our exact bound $3^d t_i \cdot (\tilde{\tau}/2^i) \le (C_{\mathrm{reg}} d (1+\ln d) \ln(1/\tilde{\tau}))^d \tilde{\tau} \le \tau$ gives failure probability $\le \sum_{i=0}^\infty \frac{2^{i+1}}{\tilde{\tau}} \frac{\tilde{\tau}}{C^d 4^{i+2}} = \frac{1}{4} C^{-d} < \frac{1}{2} C^{-d}$), with probability at least $C^{-d} - \frac{1}{2} C^{-d} = \frac{1}{2} C^{-d}$ every $r \in [\ell+1, m]$ satisfies $\operatorname{Inf}_r(g_{\rho_1}) \le \tau \sum_{j=\ell+1}^m \operatorname{Inf}_j(g_{\rho_1})$, i.e., $g_{\rho_1}$ is $\tau$-regular, hence good by Step 1!
2. **Large critical index ($\ell \ge K_{\mathrm{stage}}$ or $\ell = +\infty$):**
   - If $m \le K_{\mathrm{stage}}$, query all $m$ variables (depth $m \le K_{\mathrm{stage}}$); every leaf is a nonzero constant, hence good with probability $1$.
   - Otherwise $m > K_{\mathrm{stage}}$. Query the first $K := K_{\mathrm{stage}}$ variables ($H_0 := [K]$, $T_0 := [K+1, m]$). Since $K \le \min(\ell, m)$, DSTW Lemma 3.2 gives $\sum_{i \in T_0} \operatorname{Inf}_i(g) \le (1 - \tilde{\tau})^K \operatorname{Inf}(g) \le d e^{-\alpha}$. Decompose $g(x_{H_0}, x_{T_0}) = g^0(x_{H_0}) + q(x_{H_0}, x_{T_0})$ where $g^0$ keeps monomials supported in $H_0$.
     - *Condition (i) (DSTW Lemma 3.7):* $\operatorname{Var}[g^0] \ge 1 - \sum_{i \in T_0} \operatorname{Inf}_i(g) \ge 1 - d e^{-\alpha} \ge 1/2$. Applying (P3) to $+\!(g^0 - \mathbb{E}[g^0])$ if $\mathbb{E}[g^0] \ge 0$, or $-\!(g^0 - \mathbb{E}[g^0])$ if $\mathbb{E}[g^0] < 0$, gives $|g^0(\rho_1)| > 2^{-1/2} C_0^{-d} \ge \frac{1}{2 C^d} = t^*$ with probability $> C_0^{-d} > C^{-d}$.
     - *Condition (ii) (DSTW Lemma 3.8):* Let $Q_0(\rho_1) := \|q(\rho_1, x_{T_0})\|_2^2 = \sum_{\emptyset \neq S \subseteq T_0} \widehat{g}_{\rho_1}(S)^2$ (degree $\le 2d$). By triangle inequality, (P1) with $q = 4$ ($\|\widehat{g}_{\rho_1}(S)\|_4^2 \le 3^d \|\widehat{g}_{\rho_1}(S)\|_2^2$), and DSTW Lemma 3.3 ($\mathbb{E}_{\rho_1}[\operatorname{Inf}_i(g_{\rho_1})] = \operatorname{Inf}_i(g)$), we get $\|Q_0\|_2 \le 3^d \sum_{i \in T_0} \operatorname{Inf}_i(g) \le 3^d d e^{-\alpha}$. By (P2) with $t_Q$ and our choice of $\alpha$,
       $$\Pr_{\rho_1}\!\left[\|q(\rho_1, x_{T_0})\|_2 > \frac{t^*}{2 t_\beta}\right] = \Pr_{\rho_1}\!\left[Q_0(\rho_1) > \frac{(t^*)^2}{(2 t_\beta)^2}\right] \le \Pr_{\rho_1}\!\bigl[Q_0(\rho_1) > t_Q \|Q_0\|_2\bigr] \le \frac{1}{2 C^d}.$$
     - By a union bound, with probability at least $C^{-d} - \frac{1}{2} C^{-d} = \frac{1}{2} C^{-d}$, **both** (i) and (ii) hold! For every such $\rho_1$: since $t_\beta > 1$, $\|q(\rho_1, \cdot)\|_2 \le t^*/2 \le |g^0(\rho_1)|/2$, hence $\|g_{\rho_1}\|_2 = \sqrt{g^0(\rho_1)^2 + \|q(\rho_1, \cdot)\|_2^2} < 2 |g^0(\rho_1)|$. Since $\lambda < 1/4$, $|g_{\rho_1}(x_{T_0})| \le \lambda \|g_{\rho_1}\|_2$ implies $|g_{\rho_1}(x_{T_0})| < \frac{1}{2}|g^0(\rho_1)|$, which implies $|q(\rho_1, x_{T_0})| > \frac{1}{2}|g^0(\rho_1)| \ge t_\beta \|q(\rho_1, \cdot)\|_2$. By (P2), this occurs with probability at most $\beta$ (and $0$ if $q(\rho_1, \cdot) \equiv 0$). Thus $g_{\rho_1}$ — and equivalently $p_{\rho, \rho_1}$ — is **good**! $\square$

*(Also note the edge case $1 \le \ell < K_{\mathrm{stage}}$ with $\ell = m$: impossible since $i = m - 1$ would have been checked, so $\ell \le m - 1$ or $\ell = +\infty$.)*

**Step 3 (Iteration).** Repeat the Claim at all bad leaves for $i^* := \lceil 2 C^d \ln(1/\delta) \rceil$ stages (leaving good leaves untouched). By induction on the stage index $i$, the probability a uniform random root-to-leaf path reaches a bad leaf is at most $(1 - 1/(2C^d))^i \le \exp(-i / (2C^d))$, which is at most $\delta$ at $i = i^*$. The resulting tree $T$ has depth at most
$$D := i^* \cdot K_{\mathrm{stage}} = \lceil 2 C^d \ln(1/\delta) \rceil \cdot \lceil \alpha / \tilde{\tau} \rceil = \left(\frac{d}{\beta}\right)^{O(d)} \ln(1/\delta). \qquad \square$$

---

## 4. Lemma 2: Exact Lattice Rounding via Multi-Scale Kernel-Vanishing Clusters

### Lemma 2 (Elementary Multi-Scale Simultaneous Approximation)

Let $H$ and $T_{\mathrm{rem}}$ be disjoint finite variable sets with $n := |H| + |T_{\mathrm{rem}}| \ge 1$, and write $L := 2^{|H|} \ge 1$. Let $d \ge 1$, $\eta \in (0, 1]$, and let
$$p(x_H, x_{T_{\mathrm{rem}}}) = \sum_{\substack{S \subseteq T_{\mathrm{rem}} \\ |S| \le d}} u_S(x_H) \chi_S(x_{T_{\mathrm{rem}}})$$
be a real multilinear polynomial of degree at most $d$ (so $\deg(u_S) \le d - |S|$) such that $\sigma(\alpha) := \|p(\alpha, \cdot)\|_2 = \bigl(\sum_S u_S(\alpha)^2\bigr)^{1/2} > 0$ for every $\alpha \in \{-1, 1\}^H$.

Then there exist a partition $\{-1, 1\}^H = B_1 \sqcup \dots \sqcup B_M$ ($1 \le M \le L$), positive real scalars $\Lambda_1, \dots, \Lambda_M > 0$, and an **integer-coefficient** multilinear polynomial $Q(x_H, x_{T_{\mathrm{rem}}}) = \sum_{|S| \le d} H_S \chi_S(x)$ ($H_S \in \mathbb{Z}$) of degree at most $d$ such that:
1. **(Uniform slice-wise relative $\ell_2$ approximation):** For every $m \in [M]$ and every $\alpha \in B_m$,
   $$\left\|\frac{Q(\alpha, \cdot)}{\Lambda_m} - p(\alpha, \cdot)\right\|_2 \le \frac{3}{4} \eta\, \sigma(\alpha).$$
2. **(Elementary, $n$-normalized weight bound):**
   $$\sum_{|S| \le d} H_S^2 \le (n + 1)^d \cdot \bigl(16 L^{3L/2 + 3} R^L \Gamma^{L - 1} / \eta\bigr)^2,$$
   where $R := \lceil 4 L^{L+1} / \eta \rceil$ and $\Gamma := \lceil 16 L^{L+1} R^L / \eta \rceil$.

### Proof of Lemma 2

**Fact A (Smallest nonzero singular value of a $\{\pm 1\}$ matrix).** Let $A \in \{-1, +1\}^{r \times c}$ with $1 \le r, c \le L$. Then every nonzero singular value $s$ of $A$ satisfies $s \ge L^{-(L-1)} \ge L^{-L}$.  
*Proof:* Let $k := \min(r, c) \le L$, and let $G \in \mathbb{Z}^{k \times k}$ be $A A^T$ (if $r \le c$) or $A^T A$ (if $c < r$). Then $G$ is symmetric positive semidefinite with integer entries, diagonal entries equal to $\max(r, c) \le L$, and nonzero eigenvalues $s_1^2 \ge \dots \ge s_t^2 > 0$ ($1 \le t \le k \le L$). The coefficient of $(-\lambda)^{k-t}$ in $\det(\lambda I_k - G)$ equals $\prod_{i=1}^t s_i^2 = \sum_{|I|=t} \det(G_{I,I})$, which is a positive integer, hence $\prod_{i=1}^t s_i^2 \ge 1$. Moreover, each $s_i^2 \le \operatorname{tr}(G) = k \max(r, c) \le L^2$. Thus $s_t^2 \ge \prod_{i=1}^{t-1} s_i^{-2} \ge L^{-2(t-1)} \ge L^{-2(L-1)}$, giving $s_t \ge L^{-(L-1)} \ge L^{-L}$. $\square$

**Fact B (Bounded integer basis for $\ker(A)$).** For each $j \in \{0, \dots, d\}$, let $\mathcal{M}_j := \{U \subseteq H : |U| \le j\}$ (note $1 \le |\mathcal{M}_j| \le 2^{|H|} = L$). Identify a polynomial $g(x_H) = \sum_{U \in \mathcal{M}_j} c_U \chi_U(x_H)$ with its coefficient vector $c \in \mathbb{R}^{\mathcal{M}_j}$; by Parseval, $\|g\|_2 = \|c\|_2$, and by Cauchy–Schwarz, $|g(\alpha)| \le \sqrt{|\mathcal{M}_j|} \|c\|_2 \le \sqrt{L} \|g\|_2$ for all $\alpha \in \{-1, 1\}^H$.

For any subset $Z \subseteq \{-1, 1\}^H$, define the evaluation matrix $A_{Z, j} \in \{-1, +1\}^{|Z| \times |\mathcal{M}_j|}$ by $(A_{Z, j})_{\alpha, U} := \chi_U(\alpha)$, and set $U_{Z, j} := \ker(A_{Z, j}) \subseteq \mathbb{R}^{\mathcal{M}_j}$ (taking $U_{\emptyset, j} := \mathbb{R}^{\mathcal{M}_j}$). Then there exists a finite set of **integer** basis vectors $\{e_f : f \in F\} \subseteq U_{Z, j} \cap \mathbb{Z}^{\mathcal{M}_j}$ (with $F \subseteq \mathcal{M}_j$, $|F| = \dim U_{Z, j} \le L$) and a nonzero integer $\Delta \in \mathbb{Z} \setminus \{0\}$ such that:
1. Every $h \in U_{Z, j}$ expands uniquely as $h = \sum_{f \in F} (h_f / \Delta) e_f$.
2. Every vector $e_f$ satisfies $\|e_f\|_2 \le L^{(L+1)/2}$.

*Proof:* If $Z = \emptyset$, take $F = \mathcal{M}_j$, $\Delta = 1$, and $e_f$ the standard basis vector ($\|e_f\|_2 = 1 \le L^{(L+1)/2}$). If $Z \neq \emptyset$, let $r := \operatorname{rank}(A_{Z, j}) \in [1, \min(|Z|, |\mathcal{M}_j|)]$. Select $r$ linearly independent rows $I \subseteq Z$ and $r$ linearly independent columns $P \subseteq \mathcal{M}_j$ so the $r \times r$ submatrix $B := (A_{Z, j})_{I, P}$ is invertible. Set $F := \mathcal{M}_j \setminus P$ and $\Delta := \det(B) \in \mathbb{Z} \setminus \{0\}$. For each $f \in F$, let $a_f := (A_{Z, j})_{I, f} \in \{-1, +1\}^r$, and define $e_f \in \mathbb{Z}^{\mathcal{M}_j}$ by
$$(e_f)_f := \Delta, \qquad (e_f)_{f'} := 0 \;\;(f' \in F \setminus \{f\}), \qquad (e_f)_P := -\operatorname{adj}(B)\, a_f \in \mathbb{Z}^r,$$
where $\operatorname{adj}(B)$ is the classical adjugate matrix ($B \operatorname{adj}(B) = \Delta I_r$).
- On rows $I$, $(A_{Z, j})_{I, :} e_f = B(-\operatorname{adj}(B) a_f) + \Delta a_f = 0$. Since every row of $A_{Z, j}$ lies in the span of rows $I$, $A_{Z, j} e_f = 0$, so $e_f \in U_{Z, j} \cap \mathbb{Z}^{\mathcal{M}_j}$.
- For any $h \in U_{Z, j}$, the vector $w := h - \sum_{f \in F} (h_f / \Delta) e_f$ lies in $U_{Z, j}$ and satisfies $w_f = 0$ for all $f \in F$; hence $B w_P = (A_{Z, j})_{I, :} w = 0$, so $w_P = 0$ by invertibility of $B$. Thus $h = \sum_{f \in F} (h_f / \Delta) e_f$. (If $F = \emptyset$, $U_{Z, j} = \{0\}$ and the empty sum holds trivially.)
- By Cramer's rule, each entry $(e_f)_p$ ($p \in P$) equals $-\det(B^{(p \leftarrow a_f)})$, where $B^{(p \leftarrow a_f)}$ replaces column $p$ of $B$ by $a_f$. Every column of $B^{(p \leftarrow a_f)}$ lies in $\{-1, +1\}^r$ (norm $\sqrt{r}$), so Hadamard's inequality yields $|(e_f)_p| \le r^{r/2} \le L^{L/2}$, and $|\Delta| \le r^{r/2} \le L^{L/2}$. Since $e_f$ has at most $|P| + 1 = r + 1 \le |\mathcal{M}_j| \le L$ nonzero coordinates (when $F \neq \emptyset$), $\|e_f\|_2 \le \sqrt{L} \cdot L^{L/2} = L^{(L+1)/2}$. $\square$

**Clustering.** Order $\{-1, 1\}^H = \{\alpha_1, \dots, \alpha_L\}$ so that $\sigma(\alpha_1) \ge \sigma(\alpha_2) \ge \dots \ge \sigma(\alpha_L) > 0$. Recall $R := \lceil 4 L^{L+1} / \eta \rceil \ge 4$. Split the ordered list between $\alpha_i$ and $\alpha_{i+1}$ whenever $\sigma(\alpha_i) > R \cdot \sigma(\alpha_{i+1})$, yielding $M \in [1, L]$ contiguous clusters $B_1, \dots, B_M$. For each $m \in [M]$, set
$$\sigma_m^+ := \max_{\alpha \in B_m} \sigma(\alpha), \qquad \sigma_m^- := \min_{\alpha \in B_m} \sigma(\alpha), \qquad S_{>m} := \bigcup_{m' = m+1}^M B_{m'}, \qquad I_m := B_m \cup S_{>m}.$$
Three immediate properties hold:
- *(Intra-cluster ratio)* Consecutive elements in $B_m$ differ by a factor $\le R$, so $1 \le \sigma_m^+ / \sigma_m^- \le R^{|B_m| - 1} \le R^{L - 1} \le R^L$.
- *(Inter-cluster gap)* Every $\beta \in S_{>m}$ satisfies $\sigma(\beta) \le \sigma_m^- / R$.
- *(Order)* $\sigma(\alpha) \le \sigma_m^+$ for all $\alpha \in I_m$.

**Per-cluster integer polynomial $q^{(m)}$.** Fix $m \in [M]$, and set
$$K_m := \frac{4 L^{L/2 + 2} (\sigma_m^+ / \sigma_m^-) (n + 1)^{d/2}}{\eta} > 0.$$
Notice that $N_d := |\{S \subseteq T_{\mathrm{rem}} : |S| \le d\}| = \sum_{k=0}^d \binom{|T_{\mathrm{rem}}|}{k} \le (|T_{\mathrm{rem}}| + 1)^d \le (n + 1)^d$ (since $\binom{t}{k} \le t^k \le \binom{d}{k} t^k$ for $0 \le k \le d$ and $t \ge 0$).

For each $S \subseteq T_{\mathrm{rem}}$ with $|S| \le d$, set $j := d - |S| \in \{0, \dots, d\}$:
1. Let $E_{m, j} := A_{I_m, j} \in \{-1, +1\}^{|I_m| \times |\mathcal{M}_j|}$, and define $u_S^{(m)} := E_{m, j}^+ (u_S|_{I_m}) \in \mathbb{R}^{\mathcal{M}_j}$, where $E_{m, j}^+$ is the Moore–Penrose pseudoinverse. Since $u_S \in \mathbb{R}^{\mathcal{M}_j}$ satisfies $E_{m, j} u_S = u_S|_{I_m}$, the vector $u_S|_{I_m}$ lies in $\operatorname{col}(E_{m, j})$, so $E_{m, j} u_S^{(m)} = u_S|_{I_m}$, i.e., **$u_S^{(m)}(\alpha) = u_S(\alpha)$ for all $\alpha \in B_m \cup S_{>m}$**. By Fact A, $\|u_S^{(m)}\|_2 \le L^L \|u_S|_{I_m}\|_2$.
2. Let $h_S := \Pi_{U_{S_{>m}, j}}(u_S^{(m)}) \in U_{S_{>m}, j}$ be the orthogonal projection of $u_S^{(m)}$ onto $U_{S_{>m}, j}$ (so $h_S(\alpha) = 0$ for all $\alpha \in S_{>m}$, and $\|h_S\|_2 \le \|u_S^{(m)}\|_2$). Set $z_S := u_S^{(m)} - h_S$.
   - If $S_{>m} = \emptyset$, then $z_S = 0$.
   - If $S_{>m} \neq \emptyset$, then $z_S \in U_{S_{>m}, j}^\perp = \operatorname{row}(A_{S_{>m}, j})$ and $A_{S_{>m}, j} z_S = A_{S_{>m}, j} u_S^{(m)} = u_S|_{S_{>m}}$. Since $A^+ A z = z$ for every $z \in \operatorname{row}(A)$, Fact A gives $\|z_S\|_2 = \|A_{S_{>m}, j}^+(u_S|_{S_{>m}})\|_2 \le L^L \|u_S|_{S_{>m}}\|_2$.
3. Expand $h_S = \sum_{f \in F} (h_{S, f} / \Delta) e_f$ using the integer basis of $U_{S_{>m}, j}$ from Fact B, set $\mu_{S, f} := \operatorname{round}\!\bigl(\frac{K_m}{\sigma_m^+} \cdot \frac{h_{S, f}}{\Delta}\bigr) \in \mathbb{Z}$ (so $|\mu_{S, f} - \frac{K_m}{\sigma_m^+}\frac{h_{S, f}}{\Delta}| \le \frac{1}{2}$), and define
   $$q_S^{(m)} := \sum_{f \in F} \mu_{S, f} e_f \in U_{S_{>m}, j} \cap \mathbb{Z}^{\mathcal{M}_j}, \qquad q^{(m)}(x_H, x_{T_{\mathrm{rem}}}) := \sum_{\substack{S \subseteq T_{\mathrm{rem}} \\ |S| \le d}} q_S^{(m)}(x_H) \chi_S(x_{T_{\mathrm{rem}}}).$$

Check the four properties of $q^{(m)}$ (writing $h(\alpha, x_{T_{\mathrm{rem}}}) := \sum_S h_S(\alpha) \chi_S(x_{T_{\mathrm{rem}}})$):
- *(Degree & integrality)* Every monomial in $q_S^{(m)}(x_H) \chi_S(x_{T_{\mathrm{rem}}})$ has degree $\le (d - |S|) + |S| = d$ and integer coefficient.
- *(Exact vanishing)* Because $q_S^{(m)} \in U_{S_{>m}, d-|S|}$, we have **$q^{(m)}(\alpha, \cdot) \equiv 0$ identically for all $\alpha \in S_{>m}$**.
- *(Accuracy on $B_m$)* For every $\alpha \in B_m$:
  - *Projection error:* $|h_S(\alpha) - u_S(\alpha)| = |z_S(\alpha)| \le \sqrt{L} \|z_S\|_2 \le L^{L+1/2} \|u_S|_{S_{>m}}\|_2$. Summing squares over $S$ and using the inter-cluster gap gives
    $$\|h(\alpha, \cdot) - p(\alpha, \cdot)\|_2^2 \le L^{2L+1} \sum_{\beta \in S_{>m}} \sum_S u_S(\beta)^2 = L^{2L+1} \sum_{\beta \in S_{>m}} \sigma(\beta)^2 \le L^{2L+2} \left(\frac{\sigma_m^-}{R}\right)^2,$$
    so $\|h(\alpha, \cdot) - p(\alpha, \cdot)\|_2 \le L^{L+1} \sigma_m^- / R \le \frac{\eta}{4} \sigma_m^-$. *(When $S_{>m} = \emptyset$, this error is $0$.)*
  - *Rounding error (holds for ALL $\alpha \in \{-1, 1\}^H$):* By Fact B,
    $$\left\|\frac{q_S^{(m)}}{K_m / \sigma_m^+} - h_S\right\|_2 \le \frac{\sigma_m^+}{K_m} \sum_{f \in F} \frac{1}{2} \|e_f\|_2 \le \frac{\sigma_m^+}{K_m} \cdot \frac{L}{2} L^{(L+1)/2} \le \frac{\sigma_m^+}{K_m} L^{(L+3)/2},$$
    hence $\bigl|\frac{q_S^{(m)}(\alpha)}{K_m / \sigma_m^+} - h_S(\alpha)\bigr| \le \frac{\sigma_m^+}{K_m} L^{L/2 + 2}$. Summing squares over all $N_d \le (n + 1)^d$ sets $S$ gives
    $$\left\|\frac{q^{(m)}(\alpha, \cdot)}{K_m / \sigma_m^+} - h(\alpha, \cdot)\right\|_2 \le \frac{\sigma_m^+}{K_m} L^{L/2 + 2} (n + 1)^{d/2} = \frac{\eta}{4} \sigma_m^-.$$
- *(Global norm bound for ALL $\alpha \in \{-1, 1\}^H$)* Since $\sum_S \|h_S\|_2^2 \le \sum_S \|u_S^{(m)}\|_2^2 \le L^{2L} \sum_{\beta \in I_m} \sigma(\beta)^2 \le L^{2L+1} (\sigma_m^+)^2$, we have $\|h(\alpha, \cdot)\|_2 \le \sqrt{L} \cdot L^{L+1/2} \sigma_m^+ = L^{L+1} \sigma_m^+$. Combining with the rounding error (and $\eta \le 1$, $\sigma_m^- \le \sigma_m^+$) gives
  $$\|q^{(m)}(\alpha, \cdot)\|_2 \le \frac{K_m}{\sigma_m^+}\left(L^{L+1} \sigma_m^+ + \frac{\eta}{4} \sigma_m^-\right) \le 2 L^{L+1} K_m.$$

**Bottom-up integer combination.** Set $\Gamma := \lceil 16 L^{L+1} R^L / \eta \rceil \ge 16$, define $W_m := \Gamma^{M - m} \in \mathbb{Z}_{\ge 1}$ ($m \in [M]$), and set
$$Q(x) := \sum_{m=1}^M W_m q^{(m)}(x), \qquad \Lambda_m := \frac{W_m K_m}{\sigma_m^+} > 0.$$
Clearly $Q$ has degree at most $d$ and integer coefficients $H_S \in \mathbb{Z}$.

1. *Proof of (1):* Fix $m \in [M]$ and $\alpha \in B_m$. For every $m' < m$, $\alpha \in B_m \subseteq S_{>m'}$, so $q^{(m')}(\alpha, \cdot) \equiv 0$. For every $m' > m$, note the exact cancellation of $(n + 1)^{d/2}$ and $L^{L/2+2}/\eta$:
   $$\frac{\sigma_m^+}{K_m} \cdot K_{m'} = \sigma_m^- \cdot \frac{\sigma_{m'}^+}{\sigma_{m'}^-} \le \sigma_m^- R^L, \qquad \frac{W_{m'}}{W_m} = \Gamma^{-(m' - m)}.$$
   Therefore, using $\sum_{j=1}^{\infty} \Gamma^{-j} = \frac{1}{\Gamma - 1} \le \frac{2}{\Gamma}$ (since $\Gamma \ge 16$):
   $$\sum_{m' > m} \frac{W_{m'}}{\Lambda_m} \|q^{(m')}(\alpha, \cdot)\|_2 \le \sum_{m' > m} \Gamma^{-(m'-m)} \cdot 2 L^{L+1} R^L \sigma_m^- \le \frac{4 L^{L+1} R^L}{\Gamma} \sigma_m^- \le \frac{\eta}{4} \sigma_m^-.$$
   By the triangle inequality,
   $$\left\|\frac{Q(\alpha, \cdot)}{\Lambda_m} - p(\alpha, \cdot)\right\|_2 \le \frac{\eta}{4}\sigma_m^- + \frac{\eta}{4}\sigma_m^- + \frac{\eta}{4}\sigma_m^- = \frac{3}{4} \eta \sigma_m^- \le \frac{3}{4} \eta \sigma(\alpha).$$

2. *Proof of (2):* Let $K_{\max} := \max_{m \in [M]} K_m \le 4 L^{L/2 + 2} R^L (n + 1)^{d/2} / \eta$. For every $\alpha \in \{-1, 1\}^H$,
   $$\|Q(\alpha, \cdot)\|_2 \le \sum_{m=1}^M W_m \cdot 2 L^{L+1} K_m \le 2 L^{L+1} K_{\max} \sum_{j=0}^{M-1} \Gamma^j \le 4 L^{L+1} K_{\max} \Gamma^{M-1} \le 4 L^{L+1} K_{\max} \Gamma^{L-1}$$
   (since $\Gamma \ge 16 \implies \sum_{j=0}^{M-1} \Gamma^j < \frac{\Gamma}{\Gamma-1} \Gamma^{M-1} \le 2 \Gamma^{M-1}$ and $M \le L$). By Parseval on $\{-1, 1\}^n$,
   $$\sum_{|S| \le d} H_S^2 = \|Q\|_2^2 = \mathbb{E}_{\alpha \in \{-1, 1\}^H}\bigl[\|Q(\alpha, \cdot)\|_2^2\bigr] \le \bigl(4 L^{L+1} K_{\max} \Gamma^{L-1}\bigr)^2 \le (n + 1)^d \cdot \bigl(16 L^{3L/2 + 3} R^L \Gamma^{L - 1} / \eta\bigr)^2. \qquad \square$$

---

## 5. Proof of Theorem 1

Let $f(x) = \operatorname{sign}(p(x))$ with $\deg(p) \le d$ (taking $p$ multilinear without loss of generality). If $p \equiv 0$, then $f \equiv s_0$ is constant and $Q \equiv s_0$ satisfies $\sum H_S^2 = 1$ and error $0$. Otherwise let $\delta_0 := \frac{1}{2} \min\{|p(x)| : x \in \{-1, 1\}^n,\, p(x) \neq 0\} > 0$ and replace $p$ by $p + s_0 \delta_0$. Then $\deg(p) \le d$, $\operatorname{sign}(p(x)) = f(x)$ on every $x \in \{-1, 1\}^n$, and **$p(x) \neq 0$ for all $x \in \{-1, 1\}^n$**.

Fix $\varepsilon \in (0, 1/2)$ and choose all parameters (depending only on $d, \varepsilon$, zero circularity):
$$\delta := \frac{\varepsilon}{4}, \qquad \beta := \frac{\varepsilon}{4}, \qquad \gamma := \frac{\varepsilon}{4}, \qquad t_\varepsilon := \bigl(2 e^2 \ln(4/\varepsilon)\bigr)^{d/2},$$
with $\tau, \lambda$ from Lemma 1 (using $\beta = \varepsilon/4$), and
$$\eta := \frac{\lambda \sqrt{\gamma}}{t_\varepsilon} \in (0, 1).$$
Apply **Lemma 1** to $(p, d, \beta, \delta)$ to obtain a decision tree $T$ of depth at most $D := D(d, \varepsilon/4, \varepsilon/4) = (d/\varepsilon)^{O(d)}$ such that a uniform random root-to-leaf path $\pi$ (fixing variables $V_\pi \subseteq [n]$ to $\rho_\pi \in \{-1, 1\}^{V_\pi}$) is good with probability at least $1 - \delta = 1 - \varepsilon/4$.

Let $H := \bigcup_{v \in N(T)} \mathrm{var}(v) \subseteq [n]$ be the set of all variables queried at internal nodes of $T$, and let $T_{\mathrm{rem}} := [n] \setminus H$. Since $T$ is a binary tree of depth $\le D$, we have $|H| \le |N(T)| \le 2^D - 1$ and $L := 2^{|H|} \le 2^{2^D}$.

Because $p(x) \neq 0$ for all $x \in \{-1, 1\}^n$, we have $\sigma(\alpha) = \|p(\alpha, \cdot)\|_2 > 0$ for every $\alpha \in \{-1, 1\}^H$ (and $\|p_\pi\|_2 > 0$ for every leaf $\pi$). Apply **Lemma 2** to $(p, H, T_{\mathrm{rem}}, d, \eta)$ to obtain the cluster partition $\{-1, 1\}^H = B_1 \sqcup \dots \sqcup B_M$, scalars $\Lambda_1, \dots, \Lambda_M > 0$, and integer degree-$\le d$ polynomial $Q(x) = \sum_{|S| \le d} H_S \chi_S(x)$.

### Error analysis

Condition on a leaf $\pi$ of $T$ (with fixed path restriction $\rho_\pi$ on $V_\pi \subseteq H$), and write $U_\pi := H \setminus V_\pi$. Drawing a uniform $x \in \{-1, 1\}^n$ conditioned on reaching $\pi$ is equivalent to drawing $\xi \in \{-1, 1\}^{U_\pi}$ and $x_{T_{\mathrm{rem}}} \in \{-1, 1\}^{T_{\mathrm{rem}}}$ independently and uniformly; let $\alpha(\xi) := (\rho_\pi, \xi) \in \{-1, 1\}^H$, and let $m(\xi) \in [M]$ be the unique cluster with $\alpha(\xi) \in B_{m(\xi)}$. Define the error polynomial $e_\xi(x_{T_{\mathrm{rem}}}) := Q(\alpha(\xi), x_{T_{\mathrm{rem}}}) / \Lambda_{m(\xi)} - p(\alpha(\xi), x_{T_{\mathrm{rem}}})$ (degree $\le d$).

By Lemma 2(1), for every $\xi \in \{-1, 1\}^{U_\pi}$, $\|e_\xi\|_2 \le \frac{3}{4} \eta \sigma(\alpha(\xi)) < \eta \sigma(\alpha(\xi))$. Suppose $\pi$ is a **good** leaf. Consider three bad events on $(\xi, x_{T_{\mathrm{rem}}})$:
1. $E_1 := \{\sigma(\alpha(\xi)) > \gamma^{-1/2} \|p_\pi\|_2\}$. Since $\mathbb{E}_\xi[\sigma(\alpha(\xi))^2] = \mathbb{E}_{\xi, x_{T_{\mathrm{rem}}}}[p(\rho_\pi, \xi, x_{T_{\mathrm{rem}}})^2] = \|p_\pi\|_2^2$, Markov's inequality gives $\Pr_\xi[E_1] \le \gamma = \varepsilon/4$.
2. $E_2 := \{|p(\rho_\pi, \xi, x_{T_{\mathrm{rem}}})| \le \lambda \|p_\pi\|_2\}$. Since $\pi$ is good, $\Pr_{\xi, x_{T_{\mathrm{rem}}}}[E_2] \le \beta = \varepsilon/4$.
3. $E_3 := \{\neg E_1 \text{ and } |e_\xi(x_{T_{\mathrm{rem}}})| \ge \lambda \|p_\pi\|_2\}$. For every fixed $\xi$ satisfying $\neg E_1$, we have
   $$t_\varepsilon \|e_\xi\|_2 < t_\varepsilon \eta \sigma(\alpha(\xi)) \le t_\varepsilon \eta \gamma^{-1/2} \|p_\pi\|_2 = \lambda \|p_\pi\|_2.$$
   If $e_\xi \equiv 0$, then $\Pr_{x_{T_{\mathrm{rem}}}}[|e_\xi| \ge \lambda \|p_\pi\|_2] = 0$ (since $\lambda \|p_\pi\|_2 > 0$). Otherwise (P2) with $t_\varepsilon = (2 e^2 \ln(4/\varepsilon))^{d/2}$ gives $\Pr_{x_{T_{\mathrm{rem}}}}[|e_\xi| \ge \lambda \|p_\pi\|_2] \le \Pr_{x_{T_{\mathrm{rem}}}}[|e_\xi| \ge t_\varepsilon \|e_\xi\|_2] \le \exp(-2\ln(4/\varepsilon)) = \varepsilon^2/16 < \varepsilon/4$. Averaging over $\xi$ yields $\Pr[E_3] \le \varepsilon/4$.

Whenever none of $E_1, E_2, E_3$ occurs, we have $|e_\xi(x_{T_{\mathrm{rem}}})| < \lambda \|p_\pi\|_2 < |p(\alpha(\xi), x_{T_{\mathrm{rem}}})|$, so $Q(\alpha(\xi), x_{T_{\mathrm{rem}}}) / \Lambda_{m(\xi)}$ and $p(\alpha(\xi), x_{T_{\mathrm{rem}}})$ are both strictly nonzero and have the exact same strict sign. Since $\Lambda_{m(\xi)} > 0$, $\operatorname{sign}(Q(x)) = \operatorname{sign}(p(x)) = f(x)$!

Taking expectations over the leaf $\pi$ of $T$ (with $\Pr[\pi \text{ bad}] \le \delta = \varepsilon/4$):
$$\Pr_{x \sim \{-1, 1\}^n}\bigl[\operatorname{sign}(Q(x)) \neq f(x)\bigr] \le \delta + \gamma + \beta + \frac{\varepsilon}{4} = \varepsilon.$$

*(Notice this handles $T_{\mathrm{rem}} = \emptyset$ seamlessly as well: then $U_\pi = H \setminus V_\pi$, $e_\xi$ is a constant with $|e_\xi| = \|e_\xi\|_2 < \eta \sigma(\alpha(\xi))$, so on $\neg E_1$, $|e_\xi| < \eta \gamma^{-1/2} \|p_\pi\|_2 = (\lambda / t_\varepsilon) \|p_\pi\|_2 < \lambda \|p_\pi\|_2$ deterministically, and $\Pr[E_3] = 0$!)*

### Weight bound

From the parameter definitions:
$$1/\eta = \frac{3 \bigl(2 e^2 \ln(4/\varepsilon)\bigr)^{d/2} \bigl(2 e^2 \ln(8/\varepsilon)\bigr)^{d/2}}{\sqrt{\varepsilon/4}} \left(\frac{4 C_{\mathrm{ac}} d^2}{\varepsilon/4}\right)^{8d} = \left(\frac{d}{\varepsilon}\right)^{O(d)}.$$
Set $D_0 := \max(D, d, \lceil \log_2(1/\eta) \rceil) = (d/\varepsilon)^{O(d)}$. Then $L = 2^{|H|} \le 2^{2^D} \le 2^{2^{D_0}}$, $R \le 5 L^{L+1}/\eta$, and $\Gamma \le 17 L^{L+1} R^L / \eta \le 17 \cdot 5^L L^{L^2 + 2L + 1} / \eta^{L+1}$. Plugging into Lemma 2(2) and using $(n + 1)^d \le 2^d n^d$ ($n \ge 1$):
$$\sum_{|S| \le d} H_S^2 \le n^d \cdot 2^d \cdot 2^{O(L^3 \log_2 L + L^2 \log_2(1/\eta))}.$$
Since $L^3 \log_2 L \le 2^{3 \cdot 2^{D_0}} \cdot 2^{D_0} \le 2^{2^{D_0 + 2}}$, $L^2 \log_2(1/\eta) \le 2^{2 \cdot 2^{D_0}} \cdot D_0 \le 2^{2^{D_0 + 2}}$, and $d \le D_0 \le 2^{2^{D_0 + 2}}$, we obtain
$$\sum_{|S| \le d} H_S^2 \le n^d \cdot 2^{2^{2^{D_0 + O(1)}}} = O(n^d) \cdot \exp\!\Bigl(\exp\!\Bigl(\exp\!\bigl((d/\varepsilon)^{O(d)}\bigr)\Bigr)\Bigr).$$
Finally, $\max_S |H_S| \le \bigl(\sum_S H_S^2\bigr)^{1/2} \le n^{d/2} F(d, \varepsilon)$ and, by Cauchy–Schwarz with $N_{\mathrm{all}} = \sum_{k=0}^d \binom{n}{k} \le (n+1)^d \le 2^d n^d$, $\sum_S |H_S| \le \sqrt{N_{\mathrm{all}}} \bigl(\sum_S H_S^2\bigr)^{1/2} \le n^d F(d, \varepsilon)$ (absorbing $2^{d/2}$ into $F(d, \varepsilon)$). $\square$

---

## 6. Remarks

1. **Why this bypasses `DK19`'s Ackermann barrier:** `DK19` (`arXiv:1811.03491v1`) derives `thm:lowwt` as a corollary of robust Chow-parameter identifiability (`thm:chow-d-struct`), which iterates regularity/dimension-reduction steps recursively on the degree $d$ and produces $1/\kappa(\varepsilon, d) \approx \mathrm{Ackermann}(d + O(1), 1/\varepsilon)$. By contrast, Lemma 2 operates directly on the *known* real polynomial $p(x_H, x_{T_{\mathrm{rem}}})$ inside a single non-recursive decision tree $T$ of depth $D = (d/\varepsilon)^{O(d)}$, separating scales via kernel-vanishing integer lattices on $H$ so that $n^{d/2}$ cancels out of the inter-cluster multiplier $\Gamma$.
2. **Comparison with Meka–Zuckerman (2010) and `DeDFS14`:** Replacing `DSTW 2014` Theorem 1.1 with Meka–Zuckerman's $\ell_2$-regularity tree (`Theorem 1.3`, depth $2^{O(d)} \varepsilon^{-2} \log^2(1/\varepsilon)$) would improve the $d$-dependence of $D$ when $d \gg \log(1/\varepsilon)$, while remaining tower height $3$ in $1/\varepsilon$ and $4$ in $d$. For $d = 1$, `DeDFS14` (`arXiv:1206.0985v1`) gives the far tighter bound $O(n) \cdot (1/\varepsilon)^{O(\log^2(1/\varepsilon))}$.
3. **Open gap:** Narrowing the elementary factor from $\exp(\exp(\exp((d/\varepsilon)^{O(d)})))$ toward `DK19`'s conjectured quasipolynomial-in-$1/\varepsilon$ (fixed $d$) / doubly-exponential-in-$d$ bound remains open.
