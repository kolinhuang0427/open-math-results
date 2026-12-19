# Independent Verification Report (`check-1`) — `beyersdorff-1405.1565-otab-le-ntab`

**Verdict: `PASS` (exact statement & rule match, `CHARTER.md` L15 compliant, Claims 1–3 independently verified with zero floating point)**

- **Checker:** `check-1`
- **Time (UTC):** `2026-12-19T18:59Z`
- **Primary sources inspected:**
  - `arXiv:1405.1565v1` (`circumscription-OTAB-final-version.tex` extracted from `tools/.arxiv_cache/eprint/1405.1565.src`, §2 L268–328, §5 L769–780)
  - *IJCAR 2014* LNCS 8562 pp. 403–417 (`https://eprints.whiterose.ac.uk/80489/1/circumscription-CIRC-final-version.pdf`, §6 Fig. 6 & Thm. 17–19, PDF pp. 13–15)
- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_otab_ntab.py` (strictly zero floating point; written from source definitions and `PROOF.md` without reading `verify.py`)
- **Author's `verify.py` output:** `.venv/bin/python targets/beyersdorff-1405.1565-otab-le-ntab/verify.py` → exit `0`, `PASS`.

---

## 1. Statement & Rule Fidelity Check (`CHARTER.md` L15)

- **Verbatim match:** `TARGET.md` L26 matches `circumscription-OTAB-final-version.tex` L778 word-for-word (*"Likewise, the relationship between the two tableau systems `OTAB` and `NTAB` is not clear."*).
- **`OTAB` rules (`1405.1565` L270–328):** Rule (B) `T(A ∨ B) ↦ T(A) | T(B)` and closure rule 1 (`T`-closed: `TA` and `T¬A` on the same branch) match `PROOF.md` Claim 2 exactly.
- **`NTAB` rules (*IJCAR 2014* pp. 13–14, Fig. 6):** `(N1)`, `(N2)`, closure rule 1 (classically closed: `{¬b_1,...,¬b_n}, {b_1},...,{b_n}`), closure rule 2 (`ungrounded`: `N_Γ(B) ∪ Γ ⊬ a`), and `CNF(¬⊥) = ∅` match `PROOF.md` Claim 3 and Beyersdorff–Chew's own Theorem 19 (`PHP_n^{n+1} ⊢ ⊥`) exactly.
- **L15 compliance:** Complete unconditional exponential separation `OTAB ≰ NTAB` on the common clausal domain (`3`-CNF `Γ_k ⊢_M ⊥`, all `k >= 1`), completing Open Problem 2 of `arXiv:1405.1565v1` §5 L778 together with Report `#473` (`NTAB ≰ OTAB`).

---

## 2. Independent Zero-Float Verification Results

`check1_otab_ntab.py` (exit `0`, all assertions passed):

1. **Claim 1 (`Γ_k` inconsistent):** Exhaustive check over all $2^{3k}$ assignments for `k = 1, 2, 3, 4` confirms `Γ_k` is UNSAT (`3k+1` clauses, width `<= 3`) and all-1 satisfies `Γ_k \ {Z_k}`.
2. **Claim 2 (exact `OTAB` tableau):** Full signed-formula AST builder & independent DFS tree validator for `k = 1, 2, 3, 4, 5, 10, 20` confirms every rule (B) expands an unmarked `T(A ∨ B)` node into `T(A) | T(B)`, every leaf is `T`-closed by a literal pair `(T(p), T(¬p))`, zero ignorable branches are used, exact node count is `11k`, and exact leaf count is `4k`.
3. **Claim 3 (exact `NTAB` minimum-leaf DP & witness assignments):**
   - `k = 1`: exact min leaves `2 == 2^1`, min rule apps `4 == 4(2^1 - 1)`.
   - `k = 2`: exact min leaves `4 == 2^2`, min rule apps `12 == 4(2^2 - 1)`.
   - `k = 3`: exact min leaves `8 == 2^3`, min rule apps `28 == 4(2^3 - 1)`.
   - `k = 4`: exact min leaves `16 == 2^4`, min rule apps `60 == 4(2^4 - 1)`.
   - Note: derived positive unit clauses `{x}` used as main premises of `(N1)`/`(N2)` have `x ∈ P(u)` (so `x ∉ V_{>= i}` by `(H_i)(2)`) and cannot improve over skipping them (self-loop or branch closing immediately).
   - Verified Case 2 witness assignments `α_+, α_-` satisfy `Γ_k \ {Z_k}` for all `k = 1..4`, all `i = 1..k`, all valid prefix assignments on layers `< i`, all `x ∈ {a_i, b_i}`, and both signs.

---

## 3. Minor Non-Fatal Note (for auditor/author awareness)

- `PROOF.md` L77 states *"from a premise clause $C \in \Gamma_k$"*; strictly speaking, a previously derived positive unit clause $C = \{x\}$ (with $m=1, n=0$) can also serve as the main premise of `(N1)`/`(N2)` (a negative unit clause $\{\neg x\}$ has $m=0$ and cannot). In that case $x \in P(u)$, so $(H_i)(2)$ puts $x \notin V_{\ge i}$ (Case 1), and `u'` (for `(N1)`) or `u_+` (for `(N2)`) preserves $(P(u), N(u))$ and $(H_i)$ with strictly smaller $|T_{u'}| < |T_u|$. Worth adding one parenthetical phrase.
