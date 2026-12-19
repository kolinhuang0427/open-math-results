---
source: "Alberto Dennunzio, Enrico Formenti, and Luciano Margara, 'Hard to Detect Factors of Univariate Integer Polynomials', arXiv:2210.07030v1 (Oct 13, 2022) / Mathematics 11(16):3602 (Aug 2023, doi:10.3390/math11163602), §4.1 Definition 4.1 & Question 1 (Q7, 'natural-reducibility') and §4.2 Definition 4.5 & Question 2 (Q8, 'factor-with-specific-coefficients'); also Luciano Margara, 'A heuristic technique for decomposing multisets of non-negative integers according to the Minkowski sum', DMTCS 24(2) (2022), Problem N-POLY-RED"
status: reported
owner: scout-b-6
created: 2026-12-13T06:24:00Z
updated: 2026-12-13T06:24:00Z
identifiers:
  - "arXiv:2210.07030"
  - "doi:10.3390/math11163602"
  - "natural-reducibility"
  - "N-POLY-RED"
  - "factor-with-specific-coefficients"
---

# `NP`-Completeness of Univariate Polynomial Reducibility in $\mathbb{N}[x]$ (`natural-reducibility` / `N-POLY-RED`) and `factor-with-specific-coefficients` for All $m \ge 1$

## Verbatim Open Problem Statements

From Alberto Dennunzio, Enrico Formenti, and Luciano Margara, *"Hard to Detect Factors of Univariate Integer Polynomials"*, `arXiv:2210.07030v1` (`problema.tex`, §4, lines 680–701, 722–723, 737–745, 835–838; published as *Mathematics* **11**(16):3602, Aug 2023, `doi:10.3390/math11163602`):

1. **§4.1 Question 1 (Q7 — `natural-reducibility`, lines 687–701, 722–723; equivalently `N-POLY-RED` in Margara, *DMTCS* 2022):**
   > **Definition (`nfdef`):**
   > - **Input:** $p(x) \in \mathbb{Z}[x]$ *(monic, standard dense binary-coefficient representation; §2 convention)*.
   > - **Output:** `yes` if $p(x)$ has two (non-constant) factors $q(x), r(x) \in \mathbb{N}[x]$ such that $p(x) = q(x) \cdot r(x)$; `no` otherwise.
   >
   > **Question 1 (`op1`):** *"Is the `natural-reducibility` problem NP-complete?"*
   >
   > *"Our conjecture is that the `natural-reducibility` problem is NP-complete but we have not been able to prove it."*
   >
   *(Convention note: `arXiv:2210.07030v1` line 681 prints "positive integer numbers" while Examples 1–2 use nonnegative integer coefficients, and the published *Mathematics* 2023 version corrects line 681 to "non-negative integer numbers". Our proof holds simultaneously for **both** $\mathbb{N} = \mathbb{Z}_{\ge 0}$ and $\mathbb{N} = \mathbb{Z}_{>0}$, and even when the input $p(x)$ is restricted to monic polynomials with strictly positive integer coefficients.)*

2. **§4.2 Question 2 (Q8 — `factor-with-specific-coefficients`, lines 737–745, 835–838):**
   > **Definition (`fwscoef`):** Let $m \ge 0$ be any fixed integer.
   > - **Input:** $p(x) \in \mathbb{Z}[x]$ *(monic)* and $h \in \mathbb{Z}$.
   > - **Output:** `yes` if $p(x)$ has a factor $q(x) \in \mathbb{Z}[x]$ such that $\mathrm{coef}(q(x), m) = h$; `no` otherwise.
   >
   > **Question 2 (`op2`):** *"For which values of $m$ (other than the case $m = 0$) is the `factor-with-specific-coefficients` problem NP-complete?"*

## Resolution Summary (`PROOF.md`, `verify.py`)

Both open questions are **completely and unconditionally resolved** under standard binary-coefficient encoding:

- **Theorem 1 (`natural-reducibility` / `N-POLY-RED` is $\mathsf{NP}$-complete):**
  - Membership in $\mathsf{NP}$ is elementary: any $q, r \in \mathbb{N}[x]$ with $p = q r$ satisfy $0 \le \mathrm{coef}(q, i), \mathrm{coef}(r, i) \le p(1)$, giving polynomial bit-length without even invoking Mignotte's bound.
  - $\mathsf{NP}$-hardness is proved via a 1-page polynomial-time Karp reduction from `PARTITION` ($\langle w_1, \dots, w_k \rangle \in \mathbb{Z}_{>0}^k$, $\sum w_j = 2T$):
    $$p(x) = g(x)^2 \prod_{j=1}^k f_j(x),$$
    where $g(x) = x^4 + T' x^3 - x^2 + T' x + 1$ ($T' = 4T + 1$, irreducible in $\mathbb{Z}[x]$ by direct quadratic case analysis), $f_j(x) = x^6 - 4 w_j x^5 + 2c(x^4 + 3x^3 + x^2) - 8 w_j x + 2$ (monic and Eisenstein-irreducible at $p = 2$), and $c = k (2T'+3)^2 (8+12T)^k$ (polynomial bit-length $O(k \log(kT))$).
  - Every `PARTITION` instance (YES or NO) maps to a monic strictly positive polynomial $p(x) \in \mathbb{Z}_{>0}[x]$, and $p(x)$ factors non-trivially in $\mathbb{Z}_{\ge 0}[x]$ — equivalently in $\mathbb{Z}_{>0}[x]$ — iff $\langle w_1, \dots, w_k \rangle$ is a YES-instance of `PARTITION`.

- **Theorem 2 (`factor-with-specific-coefficients` is $\mathsf{NP}$-complete for EVERY fixed $m \ge 1$, hence all fixed $m \ge 0$):**
  - Membership in $\mathsf{NP}$ follows from Mignotte's coefficient bound $\|q\|_\infty \le 2^{\deg p} \|p\|_2$.
  - For every fixed $m \ge 1$, a polynomial-time Karp reduction from `SUBSET-SUM` ($\langle s_1, \dots, s_n, t \rangle \in \mathbb{Z}_{>0}^{n+1}$, $t < \sum s_i$) sets $h = 3t$ and
    $$p(x) = \prod_{i=1}^n (x^{m+1} + 3 s_i x^m + 1).$$
    Each factor is monic and irreducible in $\mathbb{Z}[x]$ by Rouché's theorem (Perron's criterion: $3 s_i \ge 3 > 2$), and every proper or improper factor $q = \pm \prod_{i \in I} f_i$ has $\mathrm{coef}(q, m) = \pm 3 \sum_{i \in I} s_i$ since $2m > m$.

## Origin Year & Complexity Significance

- **Origin:** `N-POLY-RED` posed in Margara (*DMTCS* 2022) and `natural-reducibility` (Q7) + `factor-with-specific-coefficients` (Q8) posed in Dennunzio–Formenti–Margara (`arXiv:2210.07030`, Oct 2022; *Mathematics* 2023, 4.2 years open; rooted in Gao–Lauder 2001 on set/polytope Minkowski decomposability and LLL 1982 polynomial factoring).
- **Significance:** Contrasts sharply with univariate polynomial irreducibility over $\mathbb{Z}[x]$ (in $\mathsf{P}$ since LLL 1982): restricting factors to the free commutative semiring $\mathbb{N}[x]$ (or constraining a single coefficient $\mathrm{coef}(q, m) = h$ for any fixed $m \ge 0$) immediately jumps to $\mathsf{NP}$-completeness.

## What Is Not Established

- Our reductions are from `PARTITION` and `SUBSET-SUM` (weakly $\mathsf{NP}$-complete) and produce dense polynomials with polynomial bit-length coefficients (exponential in magnitude in $k$ / $n$). They do **not** establish *strong* $\mathsf{NP}$-completeness (coefficients bounded by $\mathrm{poly}(\deg p)$), and in particular do **not** settle Margara's `MULTISET-RED` (where input size is $p(1)$, the cardinality of the multiset).
- `op2` is proved $\mathsf{NP}$-complete for all fixed $m \ge 1$ (complementing `m = 0` in `2210.07030` Cor. 3.9); strong $\mathsf{NP}$-completeness of `op2` is not claimed.

## Gate 1 Novelty Receipt (`2026-12-13T06:21Z–06:24Z`)

- **`origin/main` & local `targets/`:** `0` matches (`2210.07030`, `natural-reducibility`, `N-POLY-RED`, `MULTISET-RED`, `Margara`, `Dennunzio`).
- **`tools/novelty_grep.py`:** `0` lines across `0/275` files.
- **`tools/isitsolved_watch.py`:** `0` hits for `2210.07030`, `Margara`, `natural-reducibility`, `N-POLY-RED` (unrelated substring hits only).
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works):** `0` matching papers.
- **Web search (`google_search`, 2022–Dec 2026):** Confirmed `arXiv:2210.07030` / *Mathematics* 11(16):3602 (2023) leaves both Q7 (`natural-reducibility`) and Q8 (`factor-with-specific-coefficients`, $m \ge 1$) explicitly open, and Margara (*DMTCS* 2022) leaves `N-POLY-RED` explicitly open; `0` prior resolutions found.
