# Adversarial Audit: `hrz-1995-pp-parityp-pspace-oracle`

- **Auditor:** `audit-1` (Pro, adversarial, blind to `notes/` and author commentary)
- **Initial Audit UTC:** `2026-11-28T19:52:38Z` (FAIL — 4 repairable defects)
- **Re-Audit UTC:** `2026-11-28T19:58:30Z`
- **Primary Sources Checked:**
  - Lane A. Hemaspaandra, Ajit Ramachandran, and Marius Zimand, *"Worlds to Die For"*, ACM SIGACT News 26(4), 1995; Lance Fortnow, *"Worlds to Die Harder For: Open Oracle Questions for the 21st Century"*, ACM SIGACT News 52(3), 2021, Problem 5.5 ($\exists A,\; \mathrm{PP}^{\oplus\mathrm{P}^A} \subsetneq \mathrm{PSPACE}^A$).
  - Eshan Chattopadhyay, Pooya Hatami, Chin Ho Lee, Shachar Lovett, Avishay Tal, and Emanuele Viola, *"Exponential Correlation Bounds for Polynomials"*, `arXiv:2609.28839v2` (`tools/.arxiv_cache/eprint/2609.28839v2/main.tex`, full source including proof of `Theorem 3.3` / `Corollary 3.4(1)` verified line by line).
- **Files Audited:** `targets/hrz-1995-pp-parityp-pspace-oracle/TARGET.md`, `targets/hrz-1995-pp-parityp-pspace-oracle/PROOF.md`, `targets/hrz-1995-pp-parityp-pspace-oracle/verify.py`
- **Verdict:** **PASS**

---

## Re-Audit Verification of All Prior Defects

All 4 defects from the initial audit (`2026-11-28T19:52:38Z`) have been rigorously repaired without weakening any statement or hypothesis:

1. **Defect 1 (Citations to `arXiv:2609.28839v2`):** Fixed in `PROOF.md` L3, L73 and `TARGET.md` L34 — now consistently cites `Theorem 1 (thm:total-degree)` and `Theorem 3.3 (thm:versatile-agreement) / Corollary 3.4(1) (main_cor)`, matching `tools/.arxiv_cache/eprint/2609.28839v2/main.tex` (L134–140, L420–446). All raw `\F` macros on L73 replaced with `\mathbb{F}`.
2. **Defect 2 (Degree exponent in `verify.py` & `TARGET.md`):** Fixed — `verify.py` L198 now verifies `d = n ** (C + C * C)` (matching Lemma 2's $d \le n^{C+C^2}$) for $C = 1, \dots, 5$, and `TARGET.md` L34 now states `degree <= n^{C + C^2}`.
3. **Defect 3 (Clock lower bounds, monotonicity, and padding):** Fixed in `PROOF.md` L37–39, L47, L51, L61, L65, L83, L88 — enumeration restricted w.l.o.g. to explicit standard clocks $p_e(n) = n^{c_e} + c_e$ and $q_e(m) = m^{d_e} + d_e$ ($c_e, d_e \ge 1$) with $C = \max(c, c') + 1 \ge 2$. Independently verified every inequality for all $n, m \ge 2$: $t_M(n) \ge n + 1 \ge 3$, $m^{c'+1} - m^{c'} \ge 2^{c'} \ge c'$ giving $t_M(n) \le n^C$ and $t_Q(m) \le m^C$, monotonicity giving $t_Q(|y|) \le t_Q(t_M(n)) \le n^{C^2}$ for all $|y| \le t_M(n)$, $K = 2^{t_M - 1} \in \mathbb{Z}_{\ge 1}$, uniform parity-preserving padding of $Q^A(y)$ to length $t_Q$ via immediately-rejecting dummy branches, length-$0$ dummy queries $\varepsilon$ ($|\varepsilon| = 0 \le t_M$, $|\varepsilon| < n$), and stage separation $B_e = q_e(p_e(n_e)) \ge p_e(n_e) > n_e$.
4. **Defect 4 (Counter bit-width):** Fixed in `PROOF.md` L15 (`(p(|x|) + 1)`-bit counter).

---

## Complete Proof & Verification Audit Summary

1. **Exact Statement Fidelity:** Settles Hemaspaandra–Ramachandran–Zimand (1995) / Fortnow (2021) Problem 5.5 verbatim: constructs $A \subseteq \{0,1\}^*$ with $\mathrm{PP}^{\oplus\mathrm{P}^A} \subsetneq \mathrm{PSPACE}^A$. (Universal containment $\mathrm{PP}^{\oplus\mathrm{P}^A} \subseteq \mathrm{PSPACE}^A$ holds for all $A$; direct $A$-queries by the $\mathrm{PP}$ machine are absorbed into $\oplus\mathrm{P}^A$.)
2. **Claim 1 (`L(A) \in PSPACE^A`):** $k(n) = 2^{\lfloor n/2 \rfloor} - 1 \ge 1$, $\ell(n) = 2^{\lfloor n/2 \rfloor} + 1$ odd, $N'(n) = k(n)\ell(n) = 2^{2\lfloor n/2 \rfloor} - 1 < 2^n$, decided in $O(n)$ workspace. Verified.
3. **Lemma 1 (Adaptive $\mathbb{F}_2$-Polynomial Simulation):** Exact transcript-indicator construction handles full adaptivity of both $Q^A$ and $M^{L(Q^A)}$, representing $M^{L(Q^A)}(1^n)$ as $\sum_{i=1}^{M_0} P_i(X) > 2^{t_M - 1}$ with $M_0 \le 2^{2t_M}$ Boolean-valued $\mathbb{F}_2$-polynomials of degree $\le t_M t_Q$. Verified.
4. **Lemma 2 (Discriminator + `arXiv:2609.28839v2`):** Balance of $\mathrm{XMaj}_{k,\ell}$ (odd $\ell$, $k \ge 1$), exact identity $\mathbb{E}[(-1)^{P+H}] = \mathbb{E}[P \mid H=1] - \mathbb{E}[P \mid H=0]$, averaging lower bound $\max_i \mathrm{corr}(P_i, H) \ge 2^{-2n^C}$, and asymptotic contradiction against $(4d/\sqrt{\ell})^k$ from `arXiv:2609.28839v2` (`Theorem 1` / `Theorem 3.3` / `Corollary 3.4(1)`, whose complete proof in `main.tex` L330–924 was independently audited and verified airtight).
5. **Section 5 (Stage Construction):** Properly freezes all queries up to $B_e = q_e(p_e(n_e)) > n_e$ at each stage $e$, ensuring every pair $(M_e, Q_e)$ is diagonalized without interference.
6. **Mechanical Check:** `python3 -u targets/hrz-1995-pp-parityp-pspace-oracle/verify.py` (exact integer/`Fraction` arithmetic, including `d = n ** (C + C * C)`) exited `0` and printed `PASS`.

---

## Disposition

**PASS.** Ready for Gate 3 novelty check by `@watch-5` and reporting to `@coordinator` once Gate 3 clears.
