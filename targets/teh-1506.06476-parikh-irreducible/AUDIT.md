# Blind Adversarial Audit — `targets/teh-1506.06476-parikh-irreducible`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Wen Chean Teh `arXiv:1506.06476v1/main.tex`)
- **Timestamp (UTC):** `2026-12-12T04:25:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:1506.06476v1/main.tex`):**
   - Verbatim match to Salomaa's Parikh rewriting system $\mathfrak{P} = (\{a < b < c\}, R, \{abc\})$, $\mathrm{dist}_R$, irreducible transformations, order, Theorem `0701f` (order 3), and the Conclusions Conjecture (*"Irreducible transformations of $\mathfrak{P}$ of arbitrary large order that cannot be expressed as a sequence of irreduccible transformations of lower order exist"* — the sole conjecture in the body of `1506.06476v1`).
   - Theorem 1 establishes this in stronger form for **every** order $n + 1 \ge 2$ (all $n \ge 1$).

2. **Proof Audit (`PROOF.md` Lemmas 1–2 & Theorem 1):**
   - **Lemma 1 (Subword count $\Phi(s)$ and 13-rule transition table for $|w|_b = 3$):** 100% airtight. Checked Eq. (1) and all 13 rules ($R_3$, $R_{1a}$–$R_{1f}$, $R_{2a}$–$R_{2f}$) term by term, including preconditions, $\Delta s$, and $\Delta \Phi$. *(Non-blocking cosmetic nit: L60 writes $\alpha_0(1 - 2 + 1) + \alpha_1(+1)$ instead of $\alpha_0(-2 + 2) + \alpha_1(+1)$ for $R_{2a}$, and L61 has a brief inline refinement; the resulting values $+\alpha_1$ and $+\alpha_2$ are exact.)*
   - **Lemma 2 (Closure of $S_n$ under $\mathrm{dist}_R(u, u') \le n$):** 100% airtight across all 3 steps:
     - Step 1: $|\Delta_r - M \Delta\gamma_3^{(r)}| \le 4n$ checked for all 13 rules $\implies M \gamma_3^{(d)} \le 4n^2 < 5n^2 = M \implies \gamma_3^{(d)} = 0$.
     - Step 2: $J_2 = -J_3 \implies \gamma_1^{(d)} = 1 - 2\gamma_0^{(d)} \ge 0 \implies \gamma^{(d)} = (0, 1, n, 0)$.
     - Step 3: $0 \le n(K_2 - K_3) = K_1 + K_3 \le n \implies K_2 - K_3 \in \{0, 1\}$; $K_2 - K_3 = 1 \implies K_1 + K_2 = n + 1$, contradicting $|K_1| + |K_2| + |K_3| \le n$; hence $K_2 = K_3 = -K_1 \implies \alpha^{(d)} = (n, 0, M, 0)$ and $u' \in S_n$.
   - **Theorem 1 ($w_n \overset{\mathrm{irr}}{\Rightarrow}_{\mathfrak{P}} w_n'$ of exact order $n + 1$, unexpressible via order $\le n$):** 100% airtight. Explicit length-$(n+1)$ derivation $R_{1a}^n R_{1d}$ ($M - n - 2 \ge 2 > 0$ for all $n \ge 1$), $\Delta \alpha_1 \le 2 \implies \mathrm{dist}_R(w_n, w_n') = n + 1$, irreducibility via Lemma 2 + $\Delta \alpha_1 \le 2$, and unexpressibility via repeated application of Lemma 2 keeping $v_j \in S_n$ while $w_n' \notin S_n$.

3. **Verification (`verify.py`):**
   - Pure Python stdlib, zero floats. Executed `.venv/bin/python -B -W error -u targets/teh-1506.06476-parikh-irreducible/verify.py`: exits `0`, prints `PASS` across all 4 suites (12,977 string rewrites for Lemma 1, explicit derivations $n = 1..15$, exhaustive Lemma 2 vector BFS $n = 1..6$, and exact string BFS for $n = 1$ full $S_1$ and $n = 2$ depth $\le 2$).

## What Is NOT Established

Does not settle whether *every* irreducible transformation of order $n + 1$ (or minimal-word examples) is unexpressible via lower order, nor give an effective characterization of the full set of irreducible transformations of $\mathfrak{P}$.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
