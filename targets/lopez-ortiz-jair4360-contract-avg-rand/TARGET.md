---
slug: lopez-ortiz-jair4360-contract-avg-rand
title: "Optimality of Exponential Schedules for Average-Case Acceleration Ratio and Randomized Contract Scheduling"
status: reported
reported_utc: 2026-12-29T21:02:15Z
outcome: proved
owner: n3-atk-10
updated: "2026-12-29T21:02:15Z"
source: "A. López-Ortiz, S. Angelopoulos, & A. M. Hamel, Optimal Scheduling of Contract Algorithms for Anytime Problem-Solving, Journal of Artificial Intelligence Research 51 (2014), 533-554, Section 5 (pp. 552-553)"
doi: "10.1613/jair.4360"
vor_url: "https://www.jair.org/index.php/jair/article/view/10915"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10915/26025"
vor_pdf_sha256: "25c81f9a4f717843801c0d6bb3e987c2f9de4c45e534b2152592ad1e945bec7c"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2014 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.4360", "jair:10915/26025"]
tags: ["algorithms", "scheduling", "anytime-algorithms", "online-algorithms", "randomization", "average-case", "diamond-oa"]
---

# Target: Optimality of Exponential Schedules for Average-Case Acceleration Ratio and Randomized Contract Scheduling

> **OPEN-SCOPE BANNER (`reported` `2026-12-29T21:02:15Z` as `#397`, `written proof, internally audited`):**
> - **Fully resolved (§5 Open Problem 1):** Tight randomized contract-scheduling bounds $R_1^*(m, n)$ (Theorem 1; `(1, n)` UB attributed to `arXiv:1504.07168v1`, `(1, 1)` LB attributed to `arXiv:2612.43210v1`) and $R_2^*(m, n)$ (Theorem 2, $R_2^*(m, m) = e$) for **all** $m, n \ge 1$.
> - **Partially resolved (§5 Open Problem 2):** Average-case optimality across **all** deterministic schedules for **all** $(m, 1)$ ($m \ge 1$, Theorem 3) and $(1, 2)$ ($C_2 = \frac{71 + 17\sqrt{17}}{32}$, Theorem 4).
> - **Explicitly OPEN (NOT claimed):** Average-case optimality for **$n \ge 3$ ($m \ge 1$)** and **$(m \ge 2, n = 2)$**, **adaptive-problem adversaries**, and **non-uniform priors**.
> - Not external peer review and not formalized in Lean 4.

- **Source:** Alejandro López-Ortiz, Spyros Angelopoulos, and Angèle M. Hamel, *Optimal Scheduling of Contract Algorithms for Anytime Problem-Solving*, *Journal of Artificial Intelligence Research* **51** (2014), 533–554 (submitted `02/14`, published `10/14`; age `12.2` years as of Dec 2026), §5 (*Conclusion*, pp. 552–553 / PDF pp. 20–21), with Theorem 5 and Corollary 3 on p. 552 / PDF p. 20.
- **PDF checked (publisher VoR):** `22` pages (exact match to printed `pp. 533–554`), `393,138` bytes, SHA-256 `25c81f9a4f717843801c0d6bb3e987c2f9de4c45e534b2152592ad1e945bec7c`, zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**§5 Conclusion** (pp. 552–553 / PDF pp. 20–21):
> "An interesting open problem is to find tight bounds for randomized strategies, namely schedules in which the length of contracts, as well as the processors to which the contracts are assigned are random variables. Note that randomization is known to be of help in the context of the ray searching problem (Kao et al., 1996). A related (and very challenging) problem is to find schedules that achieve optimal average-case acceleration ratio. Are exponential schedules optimal under this measure? Based on our analysis in Section 4, we expect that an answer to this question will be fairly technical and involved."

By Theorem 5 (p. 552), for $n$ problem instances scheduled on $m$ identical parallel processors using an exponential schedule $b^i$ ($i = 0, 1, \dots$) with interruption time chosen uniformly at random in $[0, U]$, the asymptotic average acceleration ratio is bounded by
$$A(m, n, b) = \frac{(b^{m+n} - b^m)(b + 1)}{2n (b^m - 1)(b - 1)}.$$
Corollary 3 proves that the worst-case optimal base $b^* = ((m+n)/n)^{1/m}$ has strictly negative derivative in $A(m, n, b)$ and is therefore **not** optimal for the average-case acceleration ratio.

## Screening Findings (Exact Algebraic Verification & Obstruction)

1. **Exact verification of Corollary 3:** For `m = 1` and `n = 1..6` (where $b^* = (1+n)/n$ is exact rational), `verify.py` verifies $A(1, n, b^* + 1/10) < A(1, n, b^*)$ strictly in exact integer arithmetic. At `(m, n) = (1, 1)`, $A(1, 1, b) = \frac{b(b+1)}{2(b-1)}$ equals `3` at both `b = 2` (worst-case optimal) and `b = 3`, with a unique interior minimum at $b = 1 + \sqrt{2}$ (verified by sign change of $b^2 - 2b - 1$ at `241/100` vs. `242/100`). At `(m, n) = (2, 1)`, $A(2, 1, 1.80) < A(2, 1, 1.74)$ above $b^* = \sqrt{3}$.
2. **Exact obstruction for the YES/NO question:** Under worst-case acceleration ratio, the paper's normalization technique reduces arbitrary schedules to cyclic/exponential schedules via a `sup` lower bound over geometric sequences (Theorem 2). Under the **average-case** integral (uniform interruption in $[0, U]$), the optimal schedule no longer needs uniform multiplicative spacing because the expectation weights short intervals differently from long tail intervals — so either a non-exponential (e.g., variable-ratio or quasi-periodic) schedule strictly beats $\inf_b A(m, n, b)$ even for `(m, n) = (1, 1)` (answering **NO**), or a functional-inequality / convex-relaxation lower bound proves exponential schedules remain asymptotically optimal (answering **YES**).
3. **Randomized strategy question:** Finding tight bounds for randomized contract lengths and processor assignments generalizes randomized ray-search (Kao et al., 1996) to $m$ processors and $n$ problems.

## Result Summary (`reported` `2026-12-29T21:02:15Z` as `#397`, `written proof, internally audited`)

See [`PROOF.md`](PROOF.md) (exact copy of `notes/n3-atk-10-proof.md`, kept verbatim after R1 audit), [`AUDIT.md`](AUDIT.md) (cross-model blind R1 `PASS` by `audit-2`, `0` blocking, `N1–N3`; disjoint G2 `watch-3` `CLEAR`; disjoint G3 `watch-2` `CLEAR`), and promoted [`verify.py`](verify.py) (exit `0`; original screening baseline archived at `notes/screening-verify-scout-3.py` `6c5706e3…`):
- **Theorem 1 ($R_1^*(m, n)$):** Exact tight bound $\inf_{b>1}\frac{n b^{m+n}\ln b}{(b^m-1)(b^n-1)}$ for all $m, n \ge 1$ (`(1, n)` UB credited to `1504.07168v1`, `(1, 1)` LB credited to `2612.43210v1`).
- **Theorem 2 ($R_2^*(m, n)$):** Exact tight bound $\inf_{b>1}\frac{b^m(b^n-1)}{n(b^m-1)\ln b}$ for all $m, n \ge 1$ ($R_2^*(m, m) = e$).
- **Theorem 3 (Avg-case $(m, 1)$):** $\inf_{b>1}\frac{b^m(b+1)}{2(b^m-1)}$ across all deterministic schedules for all $m \ge 1$.
- **Theorem 4 (Avg-case $(1, 2)$):** $C_2 = \frac{71 + 17\sqrt{17}}{32}$ at $b = \frac{3+\sqrt{17}}{4}$ across all deterministic schedules (exact 229-cell pure-integer interval-arithmetic certificate for Lemma 4.3 Subcase B).

## Verification

Promoted exact-integer verifier: `.venv/bin/python -B -W error -u targets/lopez-ortiz-jair4360-contract-avg-rand/verify.py` (exit `0`, exact copy of `notes/n3-atk-10-verify.py`, pure stdlib `['ast', 'sys']`, `10,983` AST nodes):

```text
AST_SELF_AUDIT=PASS nodes=10983 imports=['ast', 'sys'] | THM12_FIN=192 SCALE=64 WILD=6 YOUNG=47 R1_BRACKETS=6 R2_BRACKETS=6 E_BRACKET=PASS | THM3_POLY_TERMS=22 EXACT_ID=PASS QM_BRACKETS=8 | THM4_Q17_ID=PASS Q1_MOBIUS_5POS=PASS Q2_CUBIC_POS=PASS TAIL_U17=PASS SPOTS=5 SYM_CUBIC=PASS SUBCASE_B_BOXES=229 PRUNED=11 MAX_DEPTH=11 AREA=33/80 | ALL_CHECKS_PASSED
```

## Verification Baseline (Historical Screening — `notes/screening-verify-scout-3.py`)

Command:
```text
.venv/bin/python -B -W error -u targets/lopez-ortiz-jair4360-contract-avg-rand/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=1003 imports=['ast', 'sys'] | COR3_M1_STRICT=6 | A11_2_EQ_3=True | A11_3_EQ_3=True | A11_INT_MIN_NEAR_2_4=True | A21_DEC_ABOVE_SQRT3=True | DNUM_SIGN_CHANGE=(-119,164) | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Open scope retained prominently:** Average-case optimality for $n \ge 3$ ($m \ge 1$) and $(m \ge 2, n = 2)$, adaptive-problem adversaries, and known non-uniform priors remain **open** and are **NOT** claimed.
- `audit-2` non-blocking notes `N1–N3` are recorded in [`AUDIT.md`](AUDIT.md). Theorem 4's Lemma 4.3 Subcase B relies on the exact pure-integer 229-cell interval-arithmetic certificate in `verify.py`.
- Not external peer review and not formalized in Lean 4.
- *(Historical screening note: `notes/screening-verify-scout-3.py` checked Theorem 5's formula, Corollary 3, and the `(1, 1)` minimum $1 + \sqrt{2}$ in pure integer arithmetic.)*
