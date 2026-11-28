# Adversarial Audit: `targets/hemaspaandra-1997-dp-codp-1tt-oracle`

- **Auditor:** `audit-2`
- **Timestamp (UTC):** `2026-11-28T20:50:39Z` (re-audit after `#244` FAIL and `#253` repairs by `scout-5`)
- **Target:** `targets/hemaspaandra-1997-dp-codp-1tt-oracle/TARGET.md`
- **Proof Audited:** `targets/hemaspaandra-1997-dp-codp-1tt-oracle/PROOF.md`
- **Primary Source Checked:** `arXiv:cs/9910003v1` (`tools/.arxiv_cache/eprint/cs_9910003.src` -> `main.tex`), Edith Hemaspaandra, Lane A. Hemaspaandra, and Harald Hempel, *"$\mathrm{R}_{1\text{-tt}}^{\mathrm{SN}}(\mathrm{NP})$ Distinguishes Robust Many-One and Turing Completeness"* (CIAC 1997 / *Theory of Computing Systems* 31:307–325, 1998), Section 4 (`main.tex` ll. 2276–3203; Lemma 4.4 `l:m-1tt` ll. 2377–2414; verbatim conjecture ll. 3185–3189 following Corollary 4.8).
- **Verifier Executed:** `.venv/bin/python targets/hemaspaandra-1997-dp-codp-1tt-oracle/verify.py` -> exit `0` (`PASS`).
- **Verdict:** **PASS**

---

## Re-Audit Verification of `#244` Repairs

All blocking and minor defects flagged in the initial audit (`#244`) have been verified as resolved in the updated `TARGET.md` and `PROOF.md`:

1. **Defect 1 (Theorem Part 1, `PROOF.md` L11 & L20) — RESOLVED:**
   - L11 now accurately separates the two statements: every $\le_m^p$-complete set for $\mathrm{NP}^A$ (such as canonical $K^A$) is $\le_{2\text{-tt}}^p$-complete for $\mathrm{DP}^A \cap \mathrm{coDP}^A$, and every $\le_m^{p,A}$-complete set for $\mathrm{NP}^A$ is $\le_{2\text{-tt}}^{p,A}$-complete for $\mathrm{DP}^A \cap \mathrm{coDP}^A$.
   - L20 proves both claims cleanly using $f_1, f_2 \in \mathrm{FP}$ (for $K^A$) and $f_1, f_2 \in \mathrm{FP}^A$ (for $S^A$), together with $\mathrm{NP}^A \subseteq \mathrm{DP}^A \cap \mathrm{coDP}^A$.

2. **Defect 2 (Primary-Source Citations, `TARGET.md` L4 & `PROOF.md` L3, L32, L92) — RESOLVED:**
   - Conjecture location corrected to Section 4 (Completeness, concluding paragraph following Corollary 4.8, `main.tex` ll. 3185–3189).
   - Reference to `l:m-1tt` corrected to Lemma 4.4 (`PROOF.md` L32), matching `arXiv:cs/9910003v1`.

3. **Minor Technical Tightening (`PROOF.md` L38, L71, L77, L82, L86) — RESOLVED:**
   - L38 explicitly specifies unary padding $1^{B(r)}$ of bit-length $B(r) = \Theta(r^{a_c}) \ge r$ (accounting for the $n=1$ composition bound $(1+r)^{a_c}$ and making the numeric index $j_c(r) \ge 2^{B(r)-1}$ dominate the runtime clock) and adds the $r \le |j_1|$ parse guard so $I \in \mathrm{P}$ holds on all inputs (valid or invalid).
   - L71 specifies the lexicographically first witnessing pair $(B, B')$ in Case 1.
   - L71, L77, and L86 explicitly store $\mathrm{Canceled} = (C_1 \times \mathbb{N}_{\ge 1}) \cup C_2$ as a pair of finite sets $(C_1, C_2)$, making the recursiveness of $A$ completely explicit.
   - L82 corrects the visibility threshold to $m \ge \max(h, e, t_{h,e})$.

---

## Full Audit Checklist Summary

- **Exact statement fidelity:** Full match to verbatim conjecture (`main.tex` ll. 3185–3189) under full relativization (`main.tex` ll. 1145, 2286–2290, 3166–3189).
- **Part 1 (Robust 2-tt-completeness):** Sound for all oracles $A$.
- **Part 2, Lemma 1 (Downward closure under $\le_{1\text{-tt}}^{p,A}$):** Exact identity across all four unary truth tables $\{0, 1, \mathrm{id}, \neg\}$, plus Lemma 4.4 (`l:m-1tt`) reducing $\le_{1\text{-tt}}^{p,A}$-completeness to $\le_m^p$-completeness.
- **Part 2, Lemma 2 (Index-quadruple characterization):** Valid $\mathrm{P}$-decidable quadruple index set $I$ via unary syntactic padding.
- **Part 2, Lemma 3 (Monotone $\mathrm{DP} \cap \mathrm{coDP}$ obstruction):** Complete 4-line contradiction ($f(1,1,1) = 0$ vs $f(1,1,1) = 1$), exhaustively cross-checked by `verify.py` (`0` hits over $20^4$ quadruples).
- **Part 2, Step 3 (Recursive oracle construction):** $D_h = U_1 - U_2 = \overline{U_3 - U_4} \in \mathrm{DP}^A \cap \mathrm{coDP}^A$ under $\circledast_h$ (verified inside and outside $P_h$); stage jumping ($m \mapsto \gamma + 1$) preserves $\circledast$ at all skipped/jumped lengths and protects $\circledast_{h'}$ for $h' \neq h$; probabilistic union bound ($48\gamma / 2^{m-2} \le 96\gamma / 2^{m-2} < 1$) guarantees a cross-query-free triple $(x_0, x_1, z)$ yielding monotone $M_1, \dots, M_4$ and a diagonalizing $\circledast$-preserving extension $T^*$; $(h+e, h)$ priority ordering guarantees every valid $w_e \in I_h$ is eventually canceled (and $I_h = \emptyset$ fails property (2) via $D_h$); finite stage searches and finite $(C_1, C_2)$ guarantee $A$ is recursive.
- **Mechanical check:** `.venv/bin/python targets/hemaspaandra-1997-dp-codp-1tt-oracle/verify.py` exited `0` (`PASS`).

**Conclusion:** Complete, rigorous, and verified resolution of Hemaspaandra–Hemaspaandra–Hempel (1997/1998, `arXiv:cs/9910003v1`, Section 4) conjecture. **AUDIT PASS.**
