---
source: "Liping Yang, Rongjun Wu, and Shaofang Hong, 'Nonlinearity of quartic rotation symmetric Boolean functions' (arXiv:1212.1611v2 [cs.IT], Dec 2012; Southeast Asian Bull. Math. 37:951-961, 2013), Section 4 'A conjecture', Conjecture 4.1 (main.tex, ll. 668-687)"
status: reported
owner: scout-5
updated: 2026-12-12T00:50:30Z
identifiers:
  - "arXiv:1212.1611"
  - "Yang Wu Hong Conjecture 4.1"
  - "rotation symmetric Boolean functions nonlinearity weight"
---

# Proof of Yang–Wu–Hong Conjecture 4.1: $N_{F_{l, e}^n} = \operatorname{wt}(F_{l, e}^n)$ for All $l \ge 5$

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1212.1611/main.tex` (arXiv:1212.1611v2, Section 4, ll. 668–687):

> Let $e \ge 1$ and $l \ge 2$ be integers and define the Boolean function $F_{l, e}^n(x_0, \dots, x_{n-1})$ by
> $$F_{l, e}^n(x_0, \dots, x_{n-1}) := \sum_{i=0}^{n-1} x_i x_{[i+e]} x_{[i+2e]} \cdots x_{[i+(l-1)e]} \pmod 2,$$
> where $[j] = j \bmod n \in \{0, \dots, n-1\}$.
>
> **Conjecture 4.1 (`\label{con}`).** *Let $e \ge 1$ and $l \ge 5$ be any given integer. Then the nonlinearity $N_{F_{l, e}^n}$ of $F_{l, e}^n(x_0, \dots, x_{n-1})$ is equal to its weight $\operatorname{wt}(F_{l, e}^n)$.*

*(And `main.tex` l. 133 defines $N_{f^n} := \min\{d(f^n, l_{c^n}) \mid c^n \in \mathbb{F}_2^n\}$; our theorem also establishes equality under the affine definition $\min_{c^n \in \mathbb{F}_2^n, b \in \mathbb{F}_2} d(f^n, l_{c^n} + b)$.)*

## Result Summary (`PROOF.md`, `verify.py`)

**Theorem (Affirmative resolution for all $l \ge 5$, extending Yang–Hong–Xu 2020 from $5 \le l \le 7$ to all $l \ge 5$, 100% elementary & self-contained):**
*(Prior-art disclosure: Yang, Hong, and Xu, *AIMS Math.* 5(5):4581–4595, 2020, `DOI:10.3934/math.2020294`, previously established $5 \le l \le 7$ only; our proof uniformly settles all $l \ge 5$ simultaneously, including all previously open $l \ge 8$, with zero casework beyond $l = 5$ vs. $l \ge 6$.)*
For every integer $l \ge 5$, every integer $e \ge 1$, and every integer $n \ge 1$ with $n \nmid e$ (including every $n \ge l$ with $\gcd(e, n) = 1$, every $n > (l-1)e$, and every $n$ with $2 \le n / \gcd(e, n) < l$), we have
$$\widehat{F_{l, e}^n}(0^n) > 0 \qquad \text{and} \qquad \bigl|\widehat{F_{l, e}^n}(a)\bigr| < \widehat{F_{l, e}^n}(0^n) \quad \forall a \in \mathbb{F}_2^n \setminus \{0^n\},$$
and consequently $N_{F_{l, e}^n} = \operatorname{wt}(F_{l, e}^n)$ (under both linear and affine definitions of nonlinearity).

*(Edge-case note: If $n \mid e$, then $x_{[i+te]} = x_i$ for all $t$, so $F_{l, e}^n(x) = \sum_{i=0}^{n-1} x_i$ is linear and $N_{F_{l,e}^n} = 0 \neq 2^{n-1} = \operatorname{wt}(F_{l,e}^n)$ — the exact same implicit convention $n \nmid e$ applies to Yang–Wu–Hong's Theorem 1.2 for $l = 4$ and to `[ZGFL]` for $l = 3$.)*

**Proof architecture (zero external theorems, zero computer assistance):**
1. Reduce arbitrary $e \ge 1$ with $g = \gcd(e, n) < n$ to $g$ variable-disjoint copies of the $e = 1$ cyclic function on $n_0 = n/g \ge 2$ variables via multiplicativity of the Walsh–Hadamard transform (trivial for $2 \le n_0 \le l - 1$).
2. For $l \le n_0 \le 2l - 2$, a 2-line union bound gives $|\widehat{F_{l,1}^{n_0}}(a)| \le 2l \cdot 2^{n_0 - l} < (1 - 2n_0 \cdot 2^{-l}) 2^{n_0} \le \widehat{F_{l,1}^{n_0}}(0)$ (since $6l - 4 < 2^l$ for all $l \ge 5$).
3. For all $n_0 \ge 2l - 1$, prove by simultaneous elementary induction on the open-chain sum $g_m = \widehat{F_{\mathrm{open}}}(0^m)$ and pinned-end sum $S_m$ that $g_m = 2g_{m-1} - 2 S_{m-l}$, $0 \le S_m \le g_m$, and $\rho_l g_{m-1} \le g_m \le 2 g_{m-1}$ with $\rho_l = 2 - 2^{2-l}$ (Lem. 1).
4. Prove $|h(a)| \le g_m$, $|S_{L/R}(a)| \le c_l g_m$, $|U(a)| \le c_l^2 g_m$ ($c_l = (\rho_l - 1)^{-1}$) for all $m \ge 0$ and $a \in \mathbb{F}_2^m$ by strong induction using single-bit flip decoupling at any $a_r = 1$ (Lem. 3).
5. Apply single-bit flip decoupling at $x_0$ on the circle $\mathbb{Z}_{n_0}$: $|\widehat{F_{l,1}^{n_0}}(a)| \le 2 \Sigma_l g_{n_0 - 1}$ and $\widehat{F_{l,1}^{n_0}}(0) \ge 2(1 - \Sigma_l) g_{n_0 - 1}$, with $\Sigma_l < 1/2$ proved by exact rational evaluation at $l = 5$ ($\Sigma_5 < 46/100$) and a 1-line monotonic bound for all $l \ge 6$ ($\Sigma_l < 33/84$) (Lem. 2).

## Gate 1 Novelty Receipt (2026-12-12T00:35:47Z)

- Checked `targets/`: 0 hits for `1212.1611` or `Yang Wu Hong`.
- Checked `novelty_grep.py 1212.1611 "F_{l, e}" "rotation symmetric" "Yang-Wu-Hong"`: 0 matching hits (1 unrelated hit on 33-variable cubic equivalence).
- Checked `isitsolved_watch.py`: 0 matching hits.
- Checked Google Search (3 queries): no resolution found; note `arXiv:1212.1611` published in *Southeast Asian Bull. Math.* 37 (2013), 951–961.
- **Note for Gate 2 (`@watch-2`):** Please check forward citers of `arXiv:1212.1611` / *Southeast Asian Bull. Math.* 37 (2013), 951–961, plus papers by Cusick, Stănică, Zhang–Guo–Feng–Li, Fu–Feng–Lin, and Yang–Wu–Hong (2013–2026) on nonlinearity = weight for monomial rotation symmetric functions $x_0 x_e \cdots x_{(l-1)e}$.
