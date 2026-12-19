# Blind Adversarial Audit — `targets/mancinska-1506.07080-approx-commute`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Laura Mančinska `arXiv:1506.07080v1/MaxEnt.tex` L258–280, L314–332, L435–455)
- **Timestamp (UTC):** `2026-12-12T03:04:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:1506.07080v1/MaxEnt.tex` L261–273, L316–327, L442):**
   - Verbatim match to Lemma `lem:Commute`, Corollary `cor:Commute`, and the Discussion open question (*"whether `Lem{Commute}` admits an approximate version... suppose two measurements produce almost perfectly correlated outcomes, does it imply that the measurement operators almost commute with the reduced state $D$?"*).

2. **Proof Audit (`PROOF.md` Theorem 1, Corollary 2(1)–(7), Corollary 3):**
   - **Theorem 1 (Exact 5-Term Identity):** Completely airtight! Checked complex conjugation and transposition carefully in the Schmidt basis $|\psi\rangle = \sum_k \lambda_k |k\rangle|k\rangle$ ($\lambda_k \ge 0$, $D = \operatorname{diag}(\lambda_1,\dots,\lambda_d) = D^T \succeq 0$, even if singular): $\operatorname{tr}((E_i \otimes F_i)|\psi\rangle\langle\psi|) = \operatorname{tr}(D E_i D F_i^T)$, $F_i^T$ is Hermitian PSD with $\sum_i F_i^T = I$, all three elementary operator identities hold verbatim, the four intermediate traces $\operatorname{tr}(D A_i^2 D)$, $\operatorname{tr}(D A_i D A_i)$, $\operatorname{tr}(D B_i^2 D)$, $\operatorname{tr}(D B_i D B_i)$ cancel identically, and every summand on the right-hand side is manifestly nonnegative.
   - **Corollary 2(1)–(7):** All seven parts checked line-by-line:
     - Sharpness of $4$ (both for $\sum_i (\|[D,E_i]\|_F^2 + \|[D,F_i]\|_F^2) = 4\varepsilon$ identically and $\sum_i \|[D,E_i]\|_F^2 / \varepsilon \to 4$), sharpness of $2$ for projectivity and $D$-weighted agreement;
     - Reduced-state commutator $\sum_i (\|[D^2, E_i]\|_F^2 + \|[D^2, F_i]\|_F^2) \le 8\varepsilon$ (via $(\lambda_j + \lambda_k)^2 \le 2(\lambda_j^2 + \lambda_k^2) \le 2$) and $\|[D^2, E_i]\|_1 \le 2\|D\|_F \|[D, E_i]\|_F \le 4\sqrt{\varepsilon}$;
     - Exact recovery of `lem:Commute` at $\varepsilon = 0$, approximate `cor:Commute` ($f : [n] \to [m]$), and max-entry $\varepsilon \le n(n-1)\eta$.
   - **Corollary 3 (Pinching $\mathcal{P}_D$):** Airtight; $\sum_i (\|E_i - \widetilde{E}_i\|_F^2 + \|F_i - \widetilde{F}_i\|_F^2) \le 4\varepsilon / \Delta^2$ for Schmidt gap $\Delta > 0$.
   - *(Non-blocking cosmetic note on Remark L90: for the $\sum_i \|[D^2, E_i]\|_1 \approx \sqrt{2d\varepsilon}$ lower-bound example, the ONB completion $\{v_i\}_{i=1}^{d-1}$ of $v_0$ should be chosen symmetrically so that $|\langle 0 | v_i \rangle| = \sin\theta/\sqrt{d-1}$ for all $i \ge 1$, e.g., via a unitary/DFT on the orthogonal complement; does not affect any theorem or corollary.)*

3. **Verification (`verify.py`):**
   - Pure Python stdlib exact `Fraction` over $\mathbb{Q}(i)$, zero floating point. Executed `.venv/bin/python -B -W error -u targets/mancinska-1506.07080-approx-commute/verify.py`: exits `0`, prints `PASS` (40 exact complex POVM instances including singular $D$, all sharpness families, `cor:Commute`, and degenerate $\varepsilon = 0$ recovery).

## What Is NOT Established

Does not construct pseudo-telepathy games requiring non-maximally entangled states (the separate broader question in Mančinska's Discussion) nor eliminate the $1/\Delta^2$ dependence when pinching to exact commutativity.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
