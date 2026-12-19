# Blind Audit: `targets/ffk-1603.00329-t3r2-3tr`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS (v2 re-audit)** (written proof, internally audited; independently verified over all unbounded $\mathbb{Z}_{\ge 0}^9$ via Z3 `QF_LIA`, symbolic algebra, and exact zero-float computation)

## 1. Resolution of v1 Blind Audit Findings

Both blocking proof gaps caught in v1 (`#851`) and the minor `TARGET.md` bibliographic title note have been cleanly and completely resolved in v2 (`#866`):
1. **Gap 1 — Branch 2b cross-pairing (`PROOF.md` L385):** Replaced the false `q_2 + q_5 >= 2p_1` claim (refuted in v1 at $\overline{n} = (8, 3, 14), m_1 = (3, 3, 7), m_2 = (0, 1, 13)$) with the exact Z3-verified separating vector $d = (1, d_2, \frac{1}{2}(\mathrm{lo}_3 + \mathrm{hi}_3))$ (using $p_{21} = 0, b_2 = 1, q_2 = (0, 0, p_{13} + 1), q_{5, 2} = 2p_{12} - 1 \implies \mathrm{hi}_3 - \mathrm{lo}_3 \ge d_2 - (q_{5, 1} - 2p_{11}) \ge 1 > 0$), verified line-by-line and added directly as `B2b_cross` to `verify.py` L760–766 & L844. Airtight.
2. **Gap 2 — Branch 3d $A_4 < 0$ deductions (`PROOF.md` L412–414, L423, L430–432):**
   - Explicitly handled $\gamma \ge 2$ with $q_{4, 1} = p_{11}$ ($\alpha = 1, \beta \le 1, q_{4, 3} = p_{23} - 1 \ge p_{13} + 1$) in all three pairs `(1, 4)` ($q_1 + q_4 \ge 2p_2$), `(3, 4)` ($q_3 + q_4 \ge p_1 + p_2$), and `(5, 4)` ($q_4 + q_5 \ge 2p_1$).
   - Replaced the false `$A_4 < 0 \implies q_{4, 1} \ge p_{11} + \alpha + 1$` claim in `(5, 4)` when $\gamma = 1$ with the exact replacement proof ($A_4 = p_{11} - q_{4, 1} < 0 \implies q_{4, 1} \ge p_{11} + 1, b_1 \ge 2$; $A_5 > 0 \implies q_{5, 1} \le p_{11} + \alpha - 1 < q_{5, 2} \implies q_{5, 1} = n_1, n_2 \ge b_2 + 2$; killing $m = 1$ via $q_1 + q_5 \ge p_1 + p_2$ and $m = 2$ via **(U1)** $\implies n_2 \le b_1 + 1 \implies q_2 + q_5 \ge 2p_1$). Airtight.
3. **`TARGET.md` L18:** Updated title verbatim to *"Characterization of threshold functions: state of the art, some new contributions and open problems"*.

## 2. Primary Source Verification (`arXiv:1603.00329v2`)

Checked directly against `arXiv:1603.00329v2` (`paper.tex` L1519–1540; Josep Freixas, Marc Freixas, and Sascha Kurz, *Theory and Decision* 2017, `doi:10.1007/s11238-017-9606-z`):
- `Lemma Lt3r2` and `Conjecture Ct3r2` match verbatim (noting the source's `(x - 2)` sign typo at L1532 for `(2 - x)` and $\mathbb{N} = \{0, 1, 2, \dots\}$ convention).
- Scope disclosure honestly excludes the general $t \ge 4$ / $r \ge 3$ questions at L1545–1553.

## 3. Complete Proof & Unbounded Z3 `QF_LIA` Verification

Written and executed from scratch (BEFORE inspecting `verify.py` in v1, and re-verified on v2):
- **Foundations (Lemmas 1, 2, 3a, 3b, cyclic realization, box maxima (3), 2D Slice Reduction):** Verified line-by-line; Lemma 1 (`2-TR` $\iff$ `shift-2-I-TR` for all $t, \overline{n}, \mathcal{M}$) and Lemma 3a ($t \le 2$) are completely airtight.
- **Unbounded all-$\mathbb{Z}^9$ Z3 `QF_LIA` certification:**
  - Undominated active box lists cover all $9$ active boxes in Cases 0, 2, 3, and 1 (exact over all $\mathbb{Z}_{\ge 0}^9$).
  - Lemma 2: Families $\mathcal{M}_1$ and $\mathcal{M}_2$ are unconditionally shift-$2$-I-TR over all $(k_1, k_2, k_3, l) \in \mathbb{Z}_{\ge 0}^4$ (and non-weighted + not $3$-TR via explicit $Y_1 + Y_2 + Y_3 = 3m_1$).
  - Lemma 4 (Case 0): Subcase 0a and Subcase 0b structural trichotomy proved unbounded over all $\mathbb{Z}_{\ge 0}^9$ + symbolic dot-product check in `sympy`.
  - Lemma 5 (Case 2, items 1–6) and Lemma 6 (Case 3, Steps 6.1, 6.2, and 6.3(1)–(3)): all 38 structural and contradiction claims proved unbounded over all $\mathbb{Z}_{\ge 0}^9$.
  - Lemma 7 (Case 1 outside $\mathcal{M}_1 \cup \mathcal{M}_2$): Claim 7.1a (`q1+q4+q5 >= 3p1 => G in M1`), Claim 7.1b (`q2+q3+q5 >= 3p1 => G in M2`), `(U1)`, `(U2)` ($\gamma \ge 2 \implies \alpha = 1, \beta \le 1$), Branches 1, 2a, 2b (incl. patched `B2b_cross`), 3a, 3b, 3c, and ALL 10 pairs of Branch 3d (both $\gamma = 1$ and $\gamma \ge 2$ with exact $A_4 < 0$) proved unbounded over all $\mathbb{Z}_{\ge 0}^9$.
- **Target `verify.py` (v2):** Pure stdlib (`int` + `Fraction`), AST-verified `0` floats and `0` `ast.Div`; ran `.venv/bin/python -B -W error -u targets/ffk-1603.00329-t3r2-3tr/verify.py` -> exit `0`, **`ALL CHECKS PASSED`** (`44,611` non-deg games $n \le 11$, `10,623` Case 1 exact printed branch formulas incl. `B2b_cross: 1`, `0` LP fallback, stress suite up to $n_i = 500$).
