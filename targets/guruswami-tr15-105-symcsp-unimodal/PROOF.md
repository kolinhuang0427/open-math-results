# Proof of Conjecture 2.4 of Guruswami–Lee (2015/2017)

## Target Statement

From Venkatesan Guruswami and Euiwoong Lee, *"Towards a Characterization of Approximation Resistance for Symmetric CSPs"*, ECCC TR15-105 (2015) / APPROX 2015 / *Theory of Computing*, Vol. 13, Art. 3 (2017), `DOI: 10.4086/toc.2017.v013a003`, Section 1.2 (p. 4–5) and Section 2.1 (p. 6–8):

For $k \ge 2$ and a non-empty subset $S \subseteq [k-1] = \{1, 2, \dots, k-1\}$ with $s_{\min} = \min S$ and $s_{\max} = \max S$, define
$$f(\alpha) := \sum_{s \in S} \binom{k}{s} \alpha^s (1 - \alpha)^{k-s}, \qquad \alpha \in [0, 1],$$
and consider Condition (1.1):
$$\frac{(s_{\max} + s_{\min} - 1)^2}{k - 1} \ge \frac{4 s_{\max} s_{\min}}{k}. \tag{1.1}$$

**Conjecture 2.4 (Guruswami–Lee):** If (1.1) does not hold, then $f(\alpha)$ is unimodal in $[0, 1]$ with the unique maximum at $\alpha^*$, and $f''(\alpha^*) < 0$.

---

## Proof

Let $k \ge 2$ and $\emptyset \neq S \subseteq \{1, \dots, k-1\}$, and suppose (1.1) fails:
$$\frac{(s_{\max} + s_{\min} - 1)^2}{k - 1} < \frac{4 s_{\max} s_{\min}}{k}. \tag{$\neg 1.1$}$$

### Lemma 1 (Strict Quadratic Separation)
For every probability distribution $\nu$ supported on $S$, let
$$p := \mathbb{E}_{s \sim \nu}\!\left[\frac{s}{k}\right], \qquad \rho := \mathbb{E}_{s \sim \nu}\!\left[\frac{s(s-1)}{k(k-1)}\right].$$
Under $(\neg 1.1)$, we have $\rho < p^2$.

*Proof of Lemma 1.* For every $s \in S$, since $s_{\min} \le s \le s_{\max}$, we have $(s - s_{\min})(s_{\max} - s) \ge 0$, which rearranges to
$$s(s - 1) \le (s_{\min} + s_{\max} - 1) s - s_{\min} s_{\max}.$$
Dividing by $k(k-1) > 0$ gives
$$\frac{s(s-1)}{k(k-1)} \le \frac{s_{\min} + s_{\max} - 1}{k - 1} \cdot \frac{s}{k} - \frac{s_{\min} s_{\max}}{k(k-1)}.$$
Taking expectation over $s \sim \nu$ yields
$$\rho \le \frac{s_{\min} + s_{\max} - 1}{k - 1} \, p - \frac{s_{\min} s_{\max}}{k(k-1)}.$$
Therefore,
$$p^2 - \rho \ge p^2 - \frac{s_{\min} + s_{\max} - 1}{k - 1} \, p + \frac{s_{\min} s_{\max}}{k(k-1)}.$$
Completing the square in $p$:
$$p^2 - \rho \ge \left(p - \frac{s_{\min} + s_{\max} - 1}{2(k - 1)}\right)^2 + \frac{1}{4(k - 1)} \left(\frac{4 s_{\min} s_{\max}}{k} - \frac{(s_{\min} + s_{\max} - 1)^2}{k - 1}\right) > 0,$$
where the strict inequality holds by $(\neg 1.1)$. Hence $\rho < p^2$. $\square$

---

### Lemma 2 (Negative Curvature at Every Interior Critical Point)
Under $(\neg 1.1)$, if $\alpha \in (0, 1)$ satisfies $f'(\alpha) = 0$, then $f''(\alpha) < 0$.

*Proof of Lemma 2.* Since $S \subseteq \{1, \dots, k-1\}$ is non-empty, $f(\alpha) > 0$ for all $\alpha \in (0, 1)$. Parameterize $\alpha \in (0, 1)$ by the log-odds $\theta = \ln\frac{\alpha}{1-\alpha} \in \mathbb{R}$, so that
$$\alpha(\theta) = \frac{e^\theta}{1 + e^\theta}, \qquad 1 - \alpha(\theta) = \frac{1}{1 + e^\theta}, \qquad \frac{d\alpha}{d\theta} = \alpha(1-\alpha) > 0.$$
Define $Z(\theta) := \sum_{s \in S} \binom{k}{s} e^{s\theta} > 0$, so that $f(\alpha(\theta)) = (1 + e^\theta)^{-k} Z(\theta)$, and let
$$h(\theta) := \ln f(\alpha(\theta)) = \ln Z(\theta) - k \ln(1 + e^\theta).$$
Let $\mu_\theta$ be the exponential-family probability distribution on $S$ defined by
$$\mu_\theta(s) := \frac{\binom{k}{s} e^{s\theta}}{Z(\theta)} \qquad (s \in S).$$
Differentiating $h(\theta)$ directly gives
$$h'(\theta) = \frac{Z'(\theta)}{Z(\theta)} - k\frac{e^\theta}{1+e^\theta} = \mathbb{E}_{s \sim \mu_\theta}[s] - k\alpha,$$
$$h''(\theta) = \frac{Z''(\theta) Z(\theta) - (Z'(\theta))^2}{Z(\theta)^2} - k\frac{e^\theta}{(1+e^\theta)^2} = \mathrm{Var}_{s \sim \mu_\theta}(s) - k\alpha(1-\alpha).$$

On the other hand, by the chain rule,
$$h'(\theta) = \frac{\alpha(1-\alpha)}{f(\alpha)} f'(\alpha),$$
$$h''(\theta) = \frac{(\alpha(1-\alpha))^2}{f(\alpha)} f''(\alpha) + f'(\alpha)\, \alpha(1-\alpha)\frac{d}{d\alpha}\!\left(\frac{\alpha(1-\alpha)}{f(\alpha)}\right).$$

Now suppose $\alpha \in (0, 1)$ satisfies $f'(\alpha) = 0$, and let $\theta = \ln\frac{\alpha}{1-\alpha}$. Then:
1. $h'(\theta) = 0$, so $\mathbb{E}_{s \sim \mu_\theta}[s] = k\alpha$, i.e., $p := \mathbb{E}_{s \sim \mu_\theta}[s/k] = \alpha$.
2. $h''(\theta) = \frac{(\alpha(1-\alpha))^2}{f(\alpha)} f''(\alpha)$.
3. Substituting $\mathbb{E}_{s \sim \mu_\theta}[s] = k\alpha$ into the second derivative formula yields
   $$\begin{aligned}
   h''(\theta)
   &= \mathbb{E}_{s \sim \mu_\theta}[s^2] - (k\alpha)^2 - k\alpha(1-\alpha) \\
   &= \mathbb{E}_{s \sim \mu_\theta}[s(s-1)] + \mathbb{E}_{s \sim \mu_\theta}[s] - k^2\alpha^2 - k\alpha + k\alpha^2 \\
   &= \mathbb{E}_{s \sim \mu_\theta}[s(s-1)] - k(k-1)\alpha^2 \\
   &= k(k-1)\left(\rho - \alpha^2\right) = k(k-1)\left(\rho - p^2\right),
   \end{aligned}$$
   where $\rho := \mathbb{E}_{s \sim \mu_\theta}\!\left[\frac{s(s-1)}{k(k-1)}\right]$.

Applying Lemma 1 to $\nu = \mu_\theta$ gives $\rho - p^2 < 0$. Since $k \ge 2$ and $\frac{(\alpha(1-\alpha))^2}{f(\alpha)} > 0$, we conclude
$$f''(\alpha) = \frac{f(\alpha)}{(\alpha(1-\alpha))^2} \cdot k(k-1)(\rho - p^2) < 0. \qquad \square$$

---

### Completion of Conjecture 2.4

Since $S \subseteq \{1, \dots, k-1\}$ is non-empty, $f$ is continuous on $[0, 1]$ with $f(0) = f(1) = 0$ and $f(\alpha) > 0$ on $(0, 1)$. Thus $f$ attains its global maximum on $[0, 1]$ at some interior point $\alpha^* \in (0, 1)$, which satisfies $f'(\alpha^*) = 0$.

Suppose for contradiction that $f$ had two distinct interior critical points $0 < \alpha_1 < \alpha_2 < 1$ with $f'(\alpha_1) = f'(\alpha_2) = 0$. By Lemma 2, $f''(\alpha_1) < 0$ and $f''(\alpha_2) < 0$, so both $\alpha_1$ and $\alpha_2$ are strict local maxima of $f$. Hence $f$ cannot attain its minimum on the compact interval $[\alpha_1, \alpha_2]$ at either endpoint $\alpha_1$ or $\alpha_2$; the minimum on $[\alpha_1, \alpha_2]$ must be attained at some interior point $\alpha_0 \in (\alpha_1, \alpha_2)$. At this local minimum, $f'(\alpha_0) = 0$ and $f''(\alpha_0) \ge 0$, contradicting Lemma 2.

Therefore, $\alpha^* \in (0, 1)$ is the **unique** critical point of $f$ in $(0, 1)$, and hence the unique global maximum on $[0, 1]$, with $f''(\alpha^*) < 0$ by Lemma 2. Furthermore, since $f'$ has no zeros on $(0, \alpha^*)$ or $(\alpha^*, 1)$, and $f(0) = 0 < f(\alpha^*)$ and $f(\alpha^*) > 0 = f(1)$, the Mean Value Theorem gives $f'(\alpha) > 0$ on $(0, \alpha^*)$ and $f'(\alpha) < 0$ on $(\alpha^*, 1)$. Thus $f$ is strictly increasing on $[0, \alpha^*]$ and strictly decreasing on $[\alpha^*, 1]$ (unimodal on $[0, 1]$). $\square$

---

## Consequence for Conjecture 1.1 (Approximation Resistance of Symmetric CSPs without Negation)

Combining Conjecture 2.4 (proved above) with Guruswami–Lee's Theorem 2.3 (lines 306–308 of *Theory of Computing* 13(3), 2017):
- **Algorithmic direction (unconditional):** For every $k \ge 2$ and non-empty $S \subseteq [k-1]$ violating (1.1), there exists a unique global maximizer $\alpha^* \in (0, 1)$ of $f$ with $f''(\alpha^*) < 0$, so Theorem 2.3 gives a randomized polynomial-time algorithm for $\mathrm{SCSP}(S)$ without negation satisfying strictly more than $\rho^* = f(\alpha^*)$ fraction of constraints in expectation on $(1-\varepsilon)$-satisfiable instances (and random assignment achieves $\rho^*/(1-\varepsilon)$ otherwise).
- **Hardness direction (under UGC):** By Theorem 2.1 (Austrin–Håstad), if (1.1) holds then $\mathrm{SCSP}(S)$ without negation is approximation resistant assuming the Unique Games Conjecture.
- Together, this resolves Conjecture 1.1 (in the sense stated in Section 2.1 of Guruswami–Lee: conditionally on UGC for hardness, and unconditionally for beating the best random assignment in randomized polynomial time).

---

## Verification & Scope Notes

- **Label:** written proof, verified on small cases by exact rational arithmetic (`verify.py`); pending independent audit and Gate 2/3 novelty check. Not peer reviewed.
- Running `.venv/bin/python targets/guruswami-tr15-105-symcsp-unimodal/verify.py` verifies:
  1. The exact polynomial/exponential-family derivative identities over $\mathbb{Q}$ (`Fraction`).
  2. The quadratic separation bound (Lemma 1) over $\mathbb{Q}$ and exact Sturm root counts (= 1 simple root in $(0,1)$ with $f''(\alpha^*) < 0$) across all $3{,}733$ subsets $S \subseteq [k-1]$ violating (1.1) for $2 \le k \le 28$.
- **Boundary convention:** Conjecture 2.4 and (1.1) assume $k \ge 2$ and $S \neq \emptyset$ (otherwise $s_{\min}, s_{\max}$ are undefined or $k-1=0$). Also note that Theorem 2.3 in Guruswami–Lee yields a *randomized* polynomial-time algorithm (the paper treats Conjecture 2.4 as implying Conjecture 1.1).
