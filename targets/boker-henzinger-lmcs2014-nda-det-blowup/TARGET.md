---
title: "Exact Determinization State Blow-Up for Integral Discounted-Sum Automata over Linear-Size Alphabets"
status: reported
outcome: disproved
source: "U. Boker and T. A. Henzinger, Exact and Approximate Determinization of Discounted-Sum Automata, Logical Methods in Computer Science 10(1:10), 2014, pp. 1–33 (§3.3, p. 14)"
identifiers: ["doi:10.2168/LMCS-10(1:10)2014", "arXiv:1401.3957v2", "lmcs:1104"]
vor_url: "https://lmcs.episciences.org/1104"
vor_pdf_url: "https://lmcs.episciences.org/1104/pdf"
vor_pdf_sha256: "567547e1bc41cec7291f91d94e5d156d4f43ebade1dcf82f8317d63b5f4a4b7b"
license: "CC BY-ND 2.0"
published: "2014-02-13"
area: "Automata theory / quantitative verification / state complexity"
problem_type: "tight asymptotic state complexity"
owner: scout-1
updated: "2026-12-26T20:48:39Z"
---

# Exact Determinization State Blow-Up for Integral Discounted-Sum Automata over Linear-Size Alphabets

## Problem Statement

Let $\mathcal{A} = \langle \Sigma, Q, q_{\mathrm{in}}, \delta, \gamma, \lambda \rangle$ be a complete nondeterministic discounted-sum automaton ($\lambda$-NDA) with an integral discount factor $\lambda \in \mathbb{N}_{\ge 2}$, $n = |Q|$ states, rational edge weights $\gamma$, and parameter $m := dT$, where $T = \max\{|x - y| \mid x, y \in \mathrm{range}(\gamma)\}$ is the maximal weight difference and $d$ is the least common denominator of all weights. By Lemma 3.2 (p. 9) of Boker and Henzinger (*LMCS* **10**(1:10), 2014), every complete $\lambda$-NDA admits an equivalent complete deterministic discounted-sum automaton ($\lambda$-DDA) with at most $(\lceil 2m/\lambda\rceil + 1)^n - \lceil 2m/\lambda\rceil^n < (m + 1)^n$ states (both over finite and infinite words; Theorem 3.1, p. 7, writes $m^n$ omitting the $+1$ for $\{0, \infty\}$).

In §3.2–§3.3, Proposition 3.5 (p. 12) and Theorems 3.7 and 3.8 (p. 14) state lower bounds of $2^{\Omega(n)}$ (fixed weight range), $k - \lambda$ (3 states, $|\Sigma| = \lambda + 2$, weights in $\{-k, \dots, 1\}$ — note Theorem 3.7 omits an outer factor of $\lambda$ in its gap update), and $k^l$ ($n = l + 2$ states, weights in $\{-\lambda k, \dots, 1\}$, rich alphabet $|\Sigma| = (\lambda k + 2)^l = O(m^n)$). Immediately before Theorem 3.8 (p. 14), the authors state verbatim:

> "The exponential dependency on the number of states ($n$) and on the weight description ($\log m$), as discussed above, provides a lower bound of $2^{\max(n, \log m)}$. For showing that the construction depends on $2^{n \log m} = m^n$, we use a rich alphabet of size in $O(m^n)$. For an alphabet of size linear in $m$ and $n$, the exact unavoidable state blow-up is left as an open problem."

**Target question:** For complete integral $\lambda$-NDAs ($\lambda \in \mathbb{N}_{\ge 2}$) with $n$ states, maximal scaled weight difference $m$, and alphabet size $|\Sigma| = O(m + n)$, what is the exact worst-case (unavoidable) number of states of an equivalent complete $\lambda$-DDA — in particular, is $m^{\Omega(n)} = 2^{\Omega(n \log m)}$ achievable for *all* regimes of $(m, n)$ (including fixed/small $m$ and $m = \mathrm{poly}(n)$), or is there a strictly smaller upper bound when $|\Sigma| = O(m + n)$ and $m \le \lambda^{O(n)}$?

## Result Summary

**Answer: DISPROVED (NO — $m^{\Omega(n)}$ fails for linear-size alphabets $|\Sigma| = O(m + n)$).** For complete integral $\lambda$-NDAs ($\lambda \in \mathbb{N}_{\ge 2}$) with $n$ states, maximal scaled weight difference $m = dT \ge 1$, and alphabet size $|\Sigma| = O(m + n)$, the rich-alphabet $m^{\Omega(n)} = 2^{\Omega(n \log m)}$ lower bound does not hold across all regimes of $(m, n)$. Full proof in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md).

1. **Theorem 1 (General suffix-determined upper bound):** For *every* complete integral $\lambda$-NDA ($\lambda \ge 2$, $n \ge 1$, $m = dT \ge 1$, any nonempty $\Sigma$), Boker–Henzinger's determinization automaton $\mathcal{D}$ (§3.1, p. 8) — and hence the minimal equivalent complete $\lambda$-DDA over finite or infinite words — has at most
   $$\sum_{t=0}^{r-1} |\Sigma|^t + |\Sigma|^r \cdot n\bigl((n+1)^n - n^n\bigr)$$
   states, where $r := \lceil \log_\lambda(2m) \rceil$ (via the suffix-cost residue identity $d \cdot g_h \equiv \widetilde{C}(q_{j_h}, v, q_h) - \widetilde{C}_{\min}(q_{j^*}, v) \pmod{\lambda^r}$).
2. **Corollary 2 (Refutation of $m^{\Omega(n)}$ for $|\Sigma| \le c(m + n)$):** For any constant $c \ge 1$,
   $$\log_2 f_c(n, m, \lambda) = O\!\Bigl(\min\bigl(n \log(2 + m/\lambda),\; n \log n + \log_\lambda(2m)\log(m + n)\bigr)\Bigr).$$
   In particular, throughout $n^{\omega(1)} \le m \le \lambda^{o(n)}$, $f_c(n, m, \lambda) = 2^{o(n \log m)} = m^{o(n)}$ (and $2^{O(n \log n)}$ whenever $\log_\lambda(m)\log_2 m = O(n \log n)$, e.g., $\lambda = 2$, $m = 2^{\lceil\sqrt{n}\rceil}$); at $m = \lambda^{\alpha n}$ ($0 < \alpha < 1$, fixed $\lambda$), $f_c = m^{(\alpha + o(1))n}$ (strictly below $m^n$); and for fixed $|\Sigma| \ge 2$ and fixed $n$, $f_c = O(m^{\log_\lambda |\Sigma|})$ (while unary $|\Sigma| = 1$ gives $O(\log_\lambda m)$).
3. **Theorem 3 (Matching lower bounds for $|\Sigma| \le m + n$):** For all $\lambda \ge 2$, $n \ge 4$, and $m \ge 2\lambda^2$,
   $$\log_2 f_1(n, m, \lambda) = \Omega\!\Bigl(n + \min\bigl(n \log m,\; \log_\lambda(m)\log m\bigr)\Bigr),$$
   combining Boker–Henzinger Proposition 3.5 ($2^{n-3}$ for all $m \ge 1$), a self-contained $3$-state base-$\lambda$ counter $\mathcal{C}_{\lambda, k}$ ($2\lambda^2 \le m < 2\lambda^4$, constant $1/20$, replacing Boker–Henzinger Theorem 3.7), a $1$-bit clamping shift register ($2^{n-2}$ for $m \ge \lambda^2 + 1$, $|\Sigma| = n$), and the $K$-ary shift-register family $\mathcal{B}_{\lambda, K, l}$ ($K^{n-3}$ for $m \ge 2\lambda^4$, constant $1/128$, $|\Sigma| = K + n - 3 < m + n$), plus $\log_2 f_c(n, m, \lambda) = \Theta(n)$ unconditionally for $1 \le m \le 2\lambda$ (and the full asymptotic bound for all $m \ge 1$ when $\lambda$ is fixed). This leaves only an $O(\log n)$ multiplicative gap in $\log_2 f_c(n, m, \lambda)$ inside the narrow window where $n \le m$ and $\log_\lambda(m)\log_2 m < n \log_2 n$.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/boker-henzinger-lmcs2014-nda-det-blowup/verify.py
```

Verbatim stdout:
```text
SHIFT_REG_OK configs=6 total_tuples=61 sep_checks=463
DET_CHECK_OK lam=2 K=2 l=3 det_states=49 min_required=4
THM1_SUFFIX_BOUND_OK fig1_res=42 fig1_states=5 nda3_res=48 nda3_states=3 boundary_ok=4
ONEBIT_SHIFT_REG_OK configs=3 total_vecs=16 sep_checks=40
BASE_LAM_COUNTER_OK configs=4 total_vals=28
COROLLARY2_REFUTATION_OK n_checked=5 strict_below_mn=4
AST_SELF_AUDIT=PASS nodes=5456
ALL_CHECKS_PASSED
```

`verify.py` uses only pure exact-integer arithmetic and imports only `ast` and `sys` (zero floats, division, floor division, exponentiation, modulo, bitwise, or shift operations, checked with tightened `AugAssign`/`complex`/banned-call AST audit). It validates $\mathcal{B}_{\lambda, K, l}$ (`SHIFT_REG_OK`, `DET_CHECK_OK`), Theorem 1's residue identity (over all words of lengths $r$ and $r+1$) and full BFS-saturated state count on actual Figure 1 (p. 8, `5` states), a $3$-state $2$-NDA (`3` states), and `4` boundary cases (`2m = \lambda^r`, negative fractions, $m=1$, $n=1$) (`THM1_SUFFIX_BOUND_OK`), Theorem 3(2)'s $1$-bit clamping shift register (`ONEBIT_SHIFT_REG_OK`), Theorem 3(4)'s $3$-state base-$\lambda$ counter $\mathcal{C}_{\lambda, k}$ (`BASE_LAM_COUNTER_OK`), and Corollary 2's exact comparison against $m^n$ for $\lambda = 2$, $c = 2$, $m = 2^{\lceil\sqrt{n}\rceil}$ at $n = 16, 64, 100, 256, 1024$ (`COROLLARY2_REFUTATION_OK`).

## Scope and Non-Claims

- **Proved / disproved:** Proves the suffix-determined upper bound Theorem 1 for all complete integral $\lambda$-NDAs, **disproves** $m^{\Omega(n)} = 2^{\Omega(n \log m)}$ for linear-size alphabets $|\Sigma| = O(m + n)$ throughout $n^{\omega(1)} \le m \le \lambda^{o(n)}$ (and strictly beats $m^n$ at $m = \lambda^{\alpha n}$ for $0 < \alpha < 1$), and establishes matching lower bounds up to constant factors for $m \ge 2\lambda^2$, $1 \le m \le 2\lambda$, or fixed $\lambda$ outside the narrow window below.
- **Not claimed:** Does **not** close the remaining $O(\log n)$ multiplicative gap in $\log_2 f_c(n, m, \lambda)$ when $n \le m$ and $\log_\lambda(m)\log_2 m < n \log_2 n$ (for $\lambda = 2$, $n \le m < 2^{\sqrt{n\log_2 n}}$; lower bound $\Omega(n + \log_\lambda(m)\log_2 m)$ vs. upper bound $O(n\log_2 n)$), nor the constant-factor gaps at $m = \lambda^{\alpha n}$ ($1/4$ vs. $1$) and $m = \lambda^{cn}$ ($c > 1$: $1 - 1/c$ via $l = n - 2$ for $c \ge 2$, $c/4$ via $l = \lfloor \frac{1}{2} c n \rfloor$ for $1 < c < 2$), nor the regime $2\lambda < m < 2\lambda^2$ with unbounded $\lambda$. Does **not** address non-integral or incomplete NDAs (§4) or approximate determinization (§5).
- This proof, target document, and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
