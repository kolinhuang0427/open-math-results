# Blind Adversarial Audit — `targets/fritz-chaves-1112.4788-op2`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Tobias Fritz & Rafael Chaves `arXiv:1112.4788v2/entropic_ineqs_marginal_20120924.tex` L321–365 & L885–925)
- **Timestamp (UTC):** `2026-12-12T04:38:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:1112.4788v2/entropic_ineqs_marginal_20120924.tex`):**
   - Exact verbatim match to polymatroid / partial-polymatroid / non-contextuality definitions (L334–365) and Section VIII Open Problem 5 (L905: *"Upon fixing a finite set of possible outcomes for each variable, the marginal models in a given marginal scenario form a convex polytope. All the examples we have found so far have the property that taking entropies of an extreme point of this polytope maps it to a non-contextual partial polymatroid. Is this always the case?"*).
   - Note that the complete-graph scenario $K_4^{(2)}$ is explicitly a standard marginal scenario in the paper itself (cf. Problem 3, L898).

2. **Proof Audit (`PROOF.md` Theorem 1, Steps 1–3, & Remark):**
   - **Step 1 (Validity, compatibility, and full single-variable support):** Verified all six pairwise distributions $P_{01}, P_{02}, P_{12}, P_{03}, P_{13}, P_{23}$ sum to $1$, agree on all single-variable marginals ($A_0, A_2, A_3 \sim (\frac14, \frac12, \frac14)$; $A_1 \sim (\frac12, \frac14, \frac14)$), and assign strictly positive probability to every outcome in $\Omega = \{0, 1, 2\}$.
   - **Step 2 (Extreme-point proof):** 100% airtight 4-line argument. Support containment on $Q_{01}$ ($x, y, z, w$) + deterministic bijections $Q_{02}, Q_{12}, Q_{03}, Q_{23}$ force $x = z$, $w = y$, and $w = Q_{\{3\}}(0) = x$, yielding $x = y = z = w = \frac14$ and $Q_{\mathcal{M}} = P_{\mathcal{M}}$ uniquely (independently certified as exact column rank $19/19$ over $\mathbb{Q}$ in `verify.py`).
   - **Step 3 (Contextuality of $f_{\mathcal{M}}$):** 100% airtight. Exact dyadic entropies $H(A_2) = H(A_0, A_2) = H(A_1, A_2) = \frac32$ bits and $H(A_0, A_1) = 2$ bits violate the 3-cycle Shannon-type inequality $f(\{0, 1\}) + f(\{2\}) \le f(\{0, 2\}) + f(\{1, 2\})$ as $\frac72 > 3$ (exact $+\frac12$-bit gap, or $+\frac12 \log_b 2 > 0$ in any base $b > 1$).
   - **Binary-$A_3$ Remark:** Verified directly ($A_3 = \mathbf{1}[A_0 = 2] = \mathbf{1}[A_1 = 1] = \mathbf{1}[A_2 = 0]$ forces $w = y = x = z = \frac14$, rank $19/19$ over $\mathbb{Q}$).

3. **Verification (`verify.py`):**
   - Pure Python stdlib exact `Fraction` arithmetic (zero floats, exact dyadic $\log_2$ via bit lengths). Executed `.venv/bin/python -B -W error -u targets/fritz-chaves-1112.4788-op2/verify.py`: exits `0`, prints `PASS`.

## What Is NOT Established

Does not determine whether the phenomenon also occurs for strictly binary variables $|\Omega| = 2$ (all $n$ variables binary) or for $n = 3$ variables, nor address Open Problems 1–4 and 6 of Section VIII.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
