---
title: "An Approximate Lp-Difference Algorithm for Massive Data Streams — Section 3.6 Conjecture"
source: "Jessica H. Fong and Martin Strauss, An Approximate Lp-Difference Algorithm for Massive Data Streams, Discrete Mathematics & Theoretical Computer Science 4(2) (2001), 301–322"
doi: "10.46298/dmtcs.290"
vor_url: "https://dmtcs.episciences.org/290"
vor_pdf_url: "https://dmtcs.episciences.org/290/pdf"
license: "HAL authorisation v1 (Episciences landing page); © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France"
identifiers: ["doi:10.46298/dmtcs.290", "zbl:0990.68195"]
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T02:47:42Z
---

# Target: An Approximate $L^p$-Difference Algorithm for Massive Data Streams (Section 3.6 Conjecture)

## Verbatim Problem Statement

From Section 3.6 (*Top Level Algorithm, $2 \le p \le 4$*), p. 318 (PDF p. 18) of the compiled *DMTCS* Vol. 4, No. 2 (2001) Version of Record (DOI [`10.46298/dmtcs.290`](https://doi.org/10.46298/dmtcs.290), landing page [`https://dmtcs.episciences.org/290`](https://dmtcs.episciences.org/290), PDF [`https://dmtcs.episciences.org/290/pdf`](https://dmtcs.episciences.org/290/pdf), SHA-256 `1b756e96786630f39963aa86eea56fa6258a0ca5cda336762a37b77b3d989de3`, `154,260` bytes, `22` pages):

> *We conjecture that one can approximate $\sum |a_i - b_i|^p$ for any $p$ this way. To do this, one needs to show that $E[Z^{2\lfloor p/2 \rfloor}]$ is a polynomial in $\sum |a_i - b_i|^p, \sum |a_i - b_i|^{p/2}, \dots$, in which $\sum |a_i - b_i|^p$ appears with nonzero coefficient. The algorithm may be quite expensive in $p$.*

**Notation note on $2\lfloor p/2 \rfloor$ vs. $2\lceil p/2 \rceil$:** For every even integer $p = 2k$, $2\lfloor p/2 \rfloor = 2\lceil p/2 \rceil = 2k$. For non-even $p > 2$ (for example $p = 3$), Section 3.6 itself uses the fourth moment $Z^4$ (not $Z^2$) with the base exponent $q = p/2 \in (1, 2)$. In general, the required moment matching Section 3.6 is $2k$ with $k := \lceil p/2 \rceil \ge 1$ and $q := p/k \in (0, 2]$ (so $q \in (1, 2]$ whenever $p > 2$), yielding a polynomial in $p_1, \dots, p_k$ where $p_r := \sum_{i=1}^n |a_i - b_i|^{rq}$ and $p_k = \sum_{i=1}^n |a_i - b_i|^p$.

## Model and Definitions (from Sections 2–3, pp. 303–318)

- **Streaming input:** Tuples $(i, c, \theta)$ arriving in arbitrary (adversarial) order in a single pass, with domain index $0 \le i < n$, integer value $c \in \{0, \dots, M\}$ (or $\{0, \dots, M-1\}$; all bounds below hold for $0 \le a_i, b_i \le M$ with $M \ge 1$), and sign $\theta \in \{+1, -1\}$ indicating $a_i = c$ ($\theta = +1$) or $b_i = c$ ($\theta = -1$). Unmentioned entries default to $0$.
- **Sketch sum:** For a family of random variables $\{\sigma_i\}_{i=0}^{n-1}$ taking values in $\{\pm 1\}$ and randomized functions $\{f_i\}_{i=0}^{n-1}$ (with parameters $\{\vec{r}_i\}$ and optional dilution $\{B_i\}$ independent across $i$ up to the required independence order and mutually independent of $\{\sigma_i\}$), define $X_i := f_i(a_i) - f_i(b_i)$ and
  $$Z := \sum_{i=0}^{n-1} \sigma_i X_i.$$
- **Base discrepancy estimator (Section 3.2, pp. 306–316):** For any rational $q \in (0, 2)$, choose integers $u, v$ with $v > u \ge 2$, $v - u \ge 25$ (strengthened from $v - u \ge 17$ to repair a minor slip in Lemma 6), $u + v = 2^{\beta'}$, and $v - u = 2^{\alpha'}$ where $\alpha'/\beta' = q/2$. Define $\pi^{(1)} = (+1)^u(-1)^v$, $\pi^{(i+1)} = (\pi^{(i)})^u (\overline{\pi^{(i)}})^v$, $\pi = \lim_{i\to\infty}\pi^{(i)}$, and $d(a, b) = \sum_{a \le j < b} \pi_j$ (with $d(b, a) = -d(a, b)$). For $\vec{r} = (r, r', \rho)$ with $r = (u+v)^s$, $s \sim \mathrm{Unif}[N_1, N_2]$, $r' \sim \mathrm{Unif}\{0, \dots, N_3 - 1\}$, and $\rho \sim \mathrm{Unif}[0, 1)$, let $\hat{d}(\vec{r}, a, b) := r^{-q/2} d([ra]_\rho + r', [rb]_\rho + r')$, where $[x]_\rho$ is the randomized rounding of Definition 8.
- **Accuracy and resources:** Given rational $p > 0$ and parameters $\varepsilon \in (0, 1)$, $\delta \in (0, 1/2)$, output $\widehat{p}_k$ using a single pass with total workspace and per-item processing time $(\log M \log n \log(1/\delta)/\varepsilon)^{O(1)}$ (constants depending on $p$).

## Result

**PROVED** for every rational $p > 0$ (settling the Section 3.6 conjecture affirmatively).

Set $k := \lceil p/2 \rceil \ge 1$ and $q := p/k \in (0, 2]$ (with $q \in (1, 2]$ when $p > 2$). Let $y_i := |a_i - b_i|^q$ and $p_r := \sum_{i=0}^{n-1} y_i^r = \sum_{i=0}^{n-1} |a_i - b_i|^{rq}$ for $1 \le r \le k$, so $p_k = \sum_{i=0}^{n-1} |a_i - b_i|^p$.

1. **Exact moment–power-sum decomposition (Theorem 1):** For any $2k$-wise independent symmetric $\{\pm 1\}$ signs $\{\sigma_i\}$ and independent $2k$-wise independent random variables $\{X_i\}$ satisfying $\mathbb{E}[X_i^{2r}] = c'_r y_i^r$ for $1 \le r \le k$ (with $c'_1 = 1$), $\mathbb{E}[Z^{2k}]$ equals $A_k p_k + Q_k(p_1, \dots, p_{k-1})$, where $Q_k$ is a weighted-homogeneous polynomial of degree $k$ in $p_1, \dots, p_{k-1}$ with zero constant/linear $p_k$ term, and $A_k$ equals the $2k$-th cumulant
   $$A_k = \kappa_{2k} = \sum_{\lambda \vdash k} \frac{(2k)!}{\prod_{j=1}^{\ell(\lambda)} (2\lambda_j)!} \cdot \frac{(-1)^{\ell(\lambda)-1}(\ell(\lambda)-1)!}{\prod_s \alpha_s(\lambda)!} \prod_{j=1}^{\ell(\lambda)} c'_{\lambda_j}.$$
2. **Unconditional non-vanishing $A_k \neq 0$ (Lemma 2):**
   - For **even integers** $p = 2k$ ($q = 2$), using the deterministic AMS map $f_i(x) = x$ gives $c'_r = 1$ for all $r$ and $A_k = (-1)^{k-1} T_k \neq 0$, where $T_k \ge 1$ are the positive tangent numbers ($T_1 = 1, T_2 = 2, T_3 = 16, T_4 = 272, T_5 = 7936, \dots$).
   - For **non-even rational** $p > 2$ ($q \in (1, 2)$), multiplying the paper's estimator by an independent $4k$-wise independent Bernoulli($\beta$) dilution $\beta^{-1/2} B_i$ (for an explicit dyadic constant $\beta = 2^{-b} > 0$ depending only on $p$) yields $c'_r = \beta^{-(r-1)} \gamma_r/\gamma_1^r$, forcing the $\lambda = (k)$ term to dominate all $\ell(\lambda) \ge 2$ terms and giving $A_k \ge \frac{1}{8}\beta^{-(k-1)} > 0$ (robustly under $(1 \pm \varepsilon_0)$-approximation of $\gamma_1, \dots, \gamma_k$).
3. **Higher even moments and finite precision (Lemma 3):** Rigorously establishes $\mathbb{E}[\hat{d}(\hat{\vec{r}}, a, b)^{2r}] = \gamma_r |b-a|^{rq}(1 \pm \varepsilon_0)$ for all $1 \le r \le k$ and all $0 \le a, b \le M$ (including $M = 1$, $N_3$-block wraparound, $O_p(\log(2M)/\varepsilon_0)$-bit finite precision, and exact power-of-$2$ sampling of $r'$).
4. **End-to-end streaming algorithm (Theorem 2):** Using $4k$-wise independent families, offline median-of-means precomputation of $\tilde{\gamma}_1, \dots, \tilde{\gamma}_k$ (for $q \in (1, 2)$), and recursive recovery of $\widehat{p}_1, \dots, \widehat{p}_k$, the algorithm outputs $\widehat{p}_k$ satisfying
   $$\Pr\!\left[\left|\widehat{p}_k - \sum_{i=0}^{n-1} |a_i - b_i|^p\right| \le \varepsilon \left(\sum_{i=0}^{n-1} |a_i - b_i|^{p/k}\right)^k\right] \ge 1 - \delta$$
   in one pass with space and per-item processing time $(\log M \log n \log(1/\delta)/\varepsilon)^{O(1)}$ (for fixed rational $p > 0$). For $p \in (0, 2]$ ($k = 1$), this reduces to multiplicative relative error $\varepsilon \sum_i |a_i - b_i|^p$. For $p \in (2, 4]$ ($k = 2$), this matches Section 3.6's error bound $\varepsilon(\sum_i |a_i - b_i|^{p/2})^2$ identically.

- **Complete proof:** [`PROOF.md`](PROOF.md)
- **Exact zero-float verification script:** [`verify.py`](verify.py) (run with `.venv/bin/python -B -W error -u targets/fong-dmtcs290-lp-diff-poly/verify.py`)

## Scope and Non-Claims

- We prove the conjecture for every **rational** $p > 0$ (matching the paper's assumption in Theorem 2 that $p$ is rational). We do **not** claim irrational $p$, which cannot be realized exactly by rational $\alpha'/\beta' = q/2$ without further approximation.
- For non-even $p > 2$, we use the moment $2k$ with $k = \lceil p/2 \rceil$ (and base $q = p/k \in (1, 2)$), clarifying the printed $2\lfloor p/2 \rfloor$ in Section 3.6 (which agrees with $2\lceil p/2 \rceil$ for even $p$, while Section 3.6 itself uses $Z^4$ for $p \in (2, 4)$).
- The proved error guarantee for $p > 2$ is $\varepsilon (\sum_i |a_i - b_i|^{p/k})^k$ (which equals Section 3.6's $\varepsilon(\sum_i |a_i - b_i|^{p/2})^2$ at $k = 2$, and is bounded by $\varepsilon(\sum_i |a_i - b_i|^p)^k$ for integer $a_i, b_i$), **not** multiplicative relative error $\varepsilon \sum_i |a_i - b_i|^p$.
- For non-even $p > 2$, we introduce Bernoulli($\beta$) dilution (with a constant $\beta$ depending only on $p$) to guarantee $A_k > 0$ unconditionally; we do **not** claim that the undiluted $\hat{d}_q$ estimator never happens to satisfy $\kappa_{2k} = 0$ for some rational $q \in (1, 2)$.
- We repair five minor technical slips in Fong & Strauss (2001) transparently inside `PROOF.md` (Lemma 6's $v - u \ge 17$ strengthened to $v - u \ge 25$; Definition 3's $N_1$ increased by $+1$; $N_3$'s missing exponent on $(u+v)^{N_2}$ and boundary wraparound; Lemma 1's reversed $\mathbb{E}[X^2] \le c \operatorname{var}[X]$ hypothesis; and centering $f_i(0) = 0$ for omitted zero entries).
- For $q \in (1, 2)$, the algorithm performs a one-time offline precomputation of $\tilde{\gamma}_1, \dots, \tilde{\gamma}_k$ using $(a, b) = (0, 1)$ (as discussed in Section 4.3, p. 319); for even integers $p = 2k$, no precomputation, dilution, or $\pi$-discrepancy computation is needed at all.
- This proof is self-contained and does not claim optimality in the $p$-dependence of space/time, nor does it address the non-grouped streaming model of Section 4.4 (handled via stable distributions in Indyk, FOCS 2000).
