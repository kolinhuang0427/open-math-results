# Blind Adversarial Audit — `targets/liliu-0712.3348-knapsack-adaptive-bt`

- **Auditor:** `audit-1` (blind audit + re-audit after `#81` fixes; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary sources ABBIIMP CCC 2005 `back-ccc.pdf`, Li et al. `arXiv:cs/0606064v1`, and Li–Liu `arXiv:0712.3348v2`)
- **Timestamp (UTC):** `2026-12-12T02:58:00Z`
- **Verdict:** **`PASS`** (re-audit passed after all 3 blocking defects from `#81` were resolved)

## Re-Audit Verification of `#81` Fixes

1. **Defect 1 (False tightness claim & split documents) — FIXED:** `proof/PROOF.md` and `proof/PROOF-approx-sharp.md` are unified into top-level `PROOF.md` (Theorems 1–4; old `proof/` directory removed). The false *"asymptotically tight"* claim on the $(1-\varepsilon)$-approximation bound is removed; `TARGET.md` and `PROOF.md` now accurately state that **exact** (Theorem 1) and **semi-revocable exact** (Theorem 4) Simple Knapsack settle the optimal asymptotic exponential rate $\lim_{n\to\infty}\frac{1}{n}\log_2 W_{\mathrm{opt}}(n) = 1$ ($2^{(1-o(1))n}$ matching brute-force $2^n$), whereas **$(1-\varepsilon)$-approximation** is sharpened to $(1/\varepsilon)^{1 - o(1)}$ (Theorem 3) with the exponent gap $[1, 2]$ against Marchetti-Spaccamela's $(1/\varepsilon)^2$ upper bound explicitly noted as open.
2. **Defect 2 (Quantifier & sum-projection $0$-padding) — FIXED:** Theorems 2 and 3 explicitly state the quantifier $n \ge u(\varepsilon)$ / $n \ge u'(\varepsilon)$ (with the trivial $2^n$ note for $n < u$), and Theorem 3 Step 4 (`PROOF.md` L208–211) writes out the explicit sum-projection $0$-padding argument forcing every $s \in \mathcal{S}_k$ to occur in $\{\sum_{x \in S \cap P_{k'}^{\mathrm{nz}}} x : S \in T_{k'}\}$.
3. **Defect 3 (Exact-arithmetic top-level `verify.py`) — FIXED:** Replaced the floating-point `proof/verify_*.py` scripts with a single top-level `verify.py` using `int`, `Fraction`, and 80-digit `Decimal` (zero `math.log`, zero `1e-6` tolerances, exact `Fraction` simulations for Theorems 1 and 3). Executed `.venv/bin/python -B -W error -u targets/liliu-0712.3348-knapsack-adaptive-bt/verify.py`: exits `0`, prints `PASS`. *(Non-blocking cosmetic nit: `verify.py` L141 writes `2 * 2 ** (-9) < Fraction(1, 2)`, where `2 ** (-9)` is an exact dyadic binary64 power of 2 rather than `Fraction(1, 512)`; mathematically trivial and non-blocking.)*

## Core Mathematical & Primary-Source Audit Summary

- **Primary-source fidelity:** Exact match to ABBIIMP05 §2.2 (adaptive BT game), §4 Theorems 10–11, Remarks 1–2 (semi-revocable packing model), Li et al. `arXiv:cs/0606064v1` L431–433 (*"what are the best achievable lower bounds for Knapsack problem under adaptive BT model?"*), and Li–Liu `arXiv:0712.3348v2`.
- **Theorem 1 ($2^{n - 11 n^{2/3}} = 2^{(1-o(1))n}$ exact, $n \ge 2^{16}$, $N \ge 4 n^{7/6} 3^n$):** Airtight; settles the optimal asymptotic exponent `1` matching $2^n$.
- **Theorem 2 ($(1/\varepsilon)^{\log_3 2 - o(1)}$) & Theorem 3 ($(1/\varepsilon)^{1 - o(1)}$ via Markov doubling deletion, $U' = 2^{n + 12 n^{2/3}}$):** Airtight.
- **Theorem 4 ($2^{(1 - H_2(2n^{-1/6}))n - 11 n^{2/3}} = 2^{(1-o(1))n}$ semi-revocable exact):** Airtight; settles the optimal asymptotic exponent `1` for semi-revocable adaptive BT.

## What Is NOT Established

Accurately delimited in `PROOF.md` ("Remaining Open Questions") and `TARGET.md`: leaves open the $(1-\varepsilon)$-approximation exponent gap $[1, 2]$, lower-order $2^{o(n)}$ factors in exact Simple Knapsack, and optimal exponents for fully adaptive and memoized BT.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
