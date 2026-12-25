---
title: "Eriksson–Linusson (1995), Conjecture 3.12: Polynomiality of Coefficients of the Vexillary Essential-Set Rank Generating Function"
status: reported
outcome: proved
owner: scout-2
updated: "2026-12-25T22:30:30Z"
source: "Kimmo Eriksson and Svante Linusson, The size of Fulton's essential set, Electron. J. Combin. 2 (1995), #R6, 18 pp."
doi: 10.37236/1200
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v2i1r6"
license: "Diamond OA; E-JC pre-2018 publication release agreement (author-retained copyright, irrevocable royalty-free license to publish/distribute/archive)"
identifiers: [doi:10.37236/1200]
---

# Eriksson–Linusson (1995), Conjecture 3.12: Polynomiality of Coefficients of the Vexillary Essential-Set Rank Generating Function

## Problem Statement

For a permutation $w \in S_n$, represent $w$ as an $n \times n$ permutation matrix with dots at $(i, w(i))$ ($1 \le i \le n$). The Rothe diagram $D(w)$ consists of all unshaded (white) squares after shading every square $(i, w(i))$ together with all squares strictly east in row $i$ and strictly south in column $w(i)$. Fulton's essential set $\mathcal{E}(w)$ is the set of southeast corners (white corners) of $D(w)$: squares $(i, j) \in D(w)$ such that $(i+1, j)$ and $(i, j+1)$ are shaded. The rank function is
$$r_w(i, j) := \#\{i' \in [1, i] : w(i') \le j\}.$$

Let $\mathcal{V}_n \subseteq S_n$ denote the set of vexillary ($2143$-avoiding) permutations, and define the rank generating function
$$V_n(x) := \sum_{w \in \mathcal{V}_n} \sum_{c \in \mathcal{E}(w)} x^{r_w(c)}.$$

From Section 3.3 (p. 16) of Kimmo Eriksson and Svante Linusson, *The size of Fulton’s essential set*, *The Electronic Journal of Combinatorics* **2** (1995), `#R6`, 18 pp. (`doi:10.37236/1200`, submitted January 2, 1995; accepted April 3, 1995):

> **Conjecture 3.12** *For fixed integer $k \ge 2$ and variable $n$, the coefficient of $x^{n-k}$ in $V_n(x)$ can be expressed as a polynomial in $n$ of degree $k - 2$.*
>
> We have been able to prove this for $k = 2$ and $k = 3$.

## Verdict

**Yes (proved).** For every fixed integer $k \ge 2$, there is an explicit polynomial $Q_k(n) \in \mathbb{Q}[n]$ of exact degree $k - 2$ (with strictly positive leading coefficient) such that
$$[x^{n-k}] V_n(x) = Q_k(n) \qquad \text{for all integers } n \ge k.$$

For $k = 2, 3, 4, 5, 6$, the exact polynomials are:
- $Q_2(n) = 1$,
- $Q_3(n) = 4n - 7$,
- $Q_4(n) = 9n^2 - 41n + 45$,
- $Q_5(n) = \frac{44}{3} n^3 - 124 n^2 + \frac{1027}{3} n - 312$,
- $Q_6(n) = \frac{229}{12} n^4 - \frac{515}{2} n^3 + \frac{15473}{12} n^2 - 2862 n + 2390$.

## Proof Overview

See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for the pure-integer verification script.

1. **Rotation to southeast rank:** By $180^\circ$ rotation (Lemma 3.11 of the paper), $[x^{n-k}] V_n(x) = [x^{n-k}] V_n^{\mathrm{se}}(x)$ counts pairs $(w, (i, j))$ with $w \in \mathcal{V}_n$, $(i, j) \in \mathcal{E}(w)$, and $r_w^{\mathrm{se}}(i, j) = m := n - k$.
2. **Core compression bijection:** Quadrant counting forces $1 \le i, j \le k - 1$ and $w(i+1) \le j$, $w^{-1}(j+1) \le i$. Vexillarity forces the $m$ dots in $SE = [i+1, n] \times [j+1, n]$ to be strictly increasing from northwest to southeast. Deleting their $m$ rows and $m$ columns compresses $w$ to a finite core $(\sigma, i, j) \in \mathcal{K}_k$ (with $\sigma \in S_k$, no dots in $[i+1, k] \times [j+1, k]$, and no white corners in $[1, i-1] \times [1, j-1]$) together with nonnegative gap-count tuples $\alpha \in \mathbb{Z}_{\ge 0}^{k-i}$ and $\beta \in \mathbb{Z}_{\ge 0}^{k-j}$, each summing to $m$.
3. **Exact decoupling and support dependence:** Every square in $SE$ is shaded, and the remaining cells outside $NW \cup SE \cup \{(i, j)\}$ partition into two mutually incomparable regions $Z_N = ([1, i-1] \times [j, n]) \cup (\{i\} \times [j+1, n])$ and $Z_W = ([i, n] \times [1, j-1]) \cup ([i+1, n] \times \{j\})$. A three-type classification shows that the order pattern of $\mathcal{E}(w) \cap Z_N$ depends only on $(\sigma, i, j)$ and the support $S_B = \operatorname{supp}(\beta)$, and symmetrically $\mathcal{E}(w) \cap Z_W$ depends only on $(\sigma, i, j)$ and $S_A = \operatorname{supp}(\alpha)$.
4. **Polynomiality, $n = k$, and exact degree:** Counting positive compositions via stars-and-bars gives, for all $n \ge k + 1$,
   $$Q_k(n) = \sum_{(\sigma, i, j) \in \mathcal{K}_k} \left(\sum_{\substack{\emptyset \neq S_A \subseteq [1, k-i] \\ Z_W(\sigma, i, j, S_A)}} \binom{n-k-1}{|S_A|-1}\right)\left(\sum_{\substack{\emptyset \neq S_B \subseteq [1, k-j] \\ Z_N(\sigma, i, j, S_B)}} \binom{n-k-1}{|S_B|-1}\right).$$
   Because the final gap indices $p = k - i$ and $q = k - j$ do not affect $Z_W$ or $Z_N$, alternating cancellation at $n = k$ yields $Q_k(k) = [x^0] V_k(x)$ as well. Every term has degree at most $(k - i - 1) + (k - j - 1) = k - 2 - d_{NW} \le k - 2$ and positive leading coefficient, and the explicit witness $\sigma = (2, 3, \dots, k, 1)$, $(i, j) = (k-1, 1)$, $S_A = \{1\}$, $S_B = [1, k-1]$ contributes $\binom{n-k-1}{k-2}$, proving exact degree $k - 2$.

## Scope and Non-Claims

- This proof settles **Conjecture 3.12** for every fixed integer $k \ge 2$ and all integers $n \ge k$ (the full range where $x^{n-k}$ has nonnegative exponent; for $n < k$, $[x^{n-k}] V_n(x) = 0$ identically, whereas a nonzero polynomial of degree $k - 2$ cannot vanish on all such $n$).
- It makes **no claim** about a closed-form formula for $V_n(1)$ or for the individual coefficients of $Q_k(n)$ as a general function of $k$.
- It makes **no claim** about $V_n^{\mathrm{ne}}(x)$ beyond noting Proposition 3.13 of the paper.
- The checks in [verify.py](verify.py) are finite exact integer verifications (Table 5 for $n \le 8$, bijection and three-type check for $k \le 5, m \le 2$, and exact scaled polynomials for $k \le 6$); the general result rests entirely on the deductive proof in [PROOF.md](PROOF.md).
