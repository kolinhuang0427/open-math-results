---
title: "Janson–Szpankowski (1997), Remark (iii) (p. 6): The Function F(x) Is Not Always Decreasing"
status: reported
outcome: disproved
owner: scout-2
updated: "2026-12-26T00:53:30Z"
source: "Svante Janson and Wojciech Szpankowski, Analysis of an Asymmetric Leader Election Algorithm, Electron. J. Combin. 4 (1997), #R17, 16 pp."
doi: 10.37236/1302
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r17"
license: "Diamond OA; E-JC pre-2018 publication release agreement (author-retained copyright, irrevocable royalty-free license to publish/distribute/archive)"
identifiers: [doi:10.37236/1302]
---

# Janson–Szpankowski (1997), Remark (iii) (p. 6): $F(x)$ Is Not Always Decreasing

## Problem Statement

Let $p \in (0, 1)$ and $q = 1 - p$, and put $r := q/p$. In Svante Janson and Wojciech Szpankowski, *Analysis of an Asymmetric Leader Election Algorithm*, *The Electronic Journal of Combinatorics* **4** (1997), `#R17`, 16 pp. (`doi:10.37236/1302`, submitted April 29, 1997; accepted July 14, 1997), pp. 5–6 define a discrete measure $\mu$ on $[0, \infty)$ as follows:

> Partition the positive real axis into an infinite sequence of consecutive intervals $I_0, I_1, \dots$ such that $I_k$ has length $(q/p)^{s(k)}$, where $s(k)$ is the number of $1$'s in the binary expansion of $k$. Thus, $I_0 = [0, 1]$, $I_1 = [1, 1 + q/p]$, etc. [...] Given these intervals, define $\mu$ by putting a point mass $|I_k|$ at the right endpoint of $I_k$, for each $k = 0, 1, \dots$.

In Theorem 2 (p. 6, Eq. (11)), the paper defines for $x > 0$:
$$F(x) = x \int_0^\infty e^{-xt} \, d\mu(t) = x \sum_{k=0}^\infty |I_k| e^{-x t_k},$$
where $t_k := \sum_{j=0}^k |I_j|$ is the right endpoint of $I_k$. In Remark (iii) (p. 6), immediately after noting the symmetric case $p = q = 1/2$ where $F(x) = x/(e^x - 1)$, the authors state:

> It is easily seen that $\lim_{x \to 0} F(x) = 1$ and $\lim_{x \to \infty} F(x) = 0$. We conjecture that $F(x)$ is always decreasing, as it is for $p = 0.5$ by the explicit formula in (ii). If $F(x)$ is decreasing, then $F(p^x)$ is a distribution function, and if $Z$ is a random variable with this distribution, then (10) can be written
> $$\mathbf{P}(H_n \le k) = \mathbf{P}(Z + \log_P n \le k) + O(n^{-1}).$$

## Verdict

**Disproved (No).** The function $F(x)$ is **not** always decreasing (nor nonincreasing) for $p \in (0, 1)$. For $p = 1/1001$ and $q = 1000/1001$ (so $r = q/p = 1000$), comparing $x_1 = 1/20000$ and $x_2 = 1/1000$ ($0 < x_1 < x_2$) gives
$$F(1/20000) < \frac{2003}{20000} < \frac{1}{9} < \frac{1}{3} < \frac{3996}{11000} < F(1/1000).$$
Consequently, $F(p^x)$ is not a cumulative distribution function either (it fails monotonicity in $x$ since $p^x$ is strictly decreasing in $x$, giving $F(p^{u_1}) > F(p^{u_2})$ for $u_1 = \log_p(1/1000) < \log_p(1/20000) = u_2$).

## Counterexample Overview

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the complete self-contained elementary proof and [verify.py](verify.py) for the pure-integer verification script.

- **Lower bound at $x_2 = 1/1000$:** Keeping only the $k = 1$ term ($|I_1| = 1000$, $t_1 = 1001$) yields $F(1/1000) > e^{-1} e^{-1/1000} > \frac{4}{11} \cdot \frac{999}{1000} = \frac{3996}{11000} > \frac{1}{3}$, using only $e < 11/4$ and $e^{-t} \ge 1 - t$.
- **Upper bound at $x_1 = 1/20000$:** Splitting the series into $k \in \{0, 1, 2\}$, $k = 3$, and dyadic blocks $\{2^\ell, \dots, 2^{\ell+1} - 1\}$ ($\ell \ge 2$) yields:
  - $k \in \{0, 1, 2\}$ contribute $< 2001/20000$;
  - $k = 3$ contributes $< 50 \cdot 2^{-50} < 1/20000$;
  - all dyadic blocks $\ell \ge 2$ together contribute $< \frac{1}{20} \sum_{\ell=2}^\infty 2^{-15\ell} < \frac{1}{20} \cdot 2^{-29} < 1/20000$, using only $e > 2$, $\sum_{k=2^\ell}^{2^{\ell+1}-1} |I_k| = 1000 \cdot 1001^\ell$, and $t_k > t_{2^\ell - 1} = 1001^\ell \ge 500000\ell$ for $\ell \ge 2$.
  Thus $F(1/20000) < 2003/20000 < 1/9 < 1/3 < F(1/1000)$.

## Scope and Non-Claims

- This refutes Remark (iii)'s conjecture that $F(x)$ is decreasing for all $p \in (0, 1)$ (and the corollary that $F(p^x)$ is always a distribution function).
- Notice $x_2 / x_1 = 20 < 1001 = 1/p$, so $F(x_1) < F(x_2)$ does not contradict the monotonicity $\mathbf{P}(H_n \le k+1) \ge \mathbf{P}(H_n \le k)$ in Theorem 2, which only requires $F(px) \ge F(x)$.
- We do not determine the exact threshold $p^* \in (0, 1/2)$ below which $F$ ceases to be decreasing, nor do we claim whether $F$ is decreasing for all $p \in (1/2, 1)$ or for $p \in [0.2, 0.8]$ (Table 1 on p. 5 lists $p \in [0.2, 0.8]$ only for numerical moment evaluation).
