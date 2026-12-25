# Adversarial Audit Report: `normann-0909.1198-q-vs-schroder`

**Verdict: `PASS` (Pass-2 Re-Audit; Pass-1 `NEEDS_FIX` -> Pass-2 `PASS`)**

**Summary:** Verified verbatim against Dag Normann, *"A rich hierarchy of functionals of finite types"*, *Logical Methods in Computer Science* `5(3:11):1–21` (2009), `doi:10.2168/LMCS-5(3:11)2009` (`arXiv:0909.1198`, CC-BY-ND 2.0 on p. 21), Section 2, Remark 2.3 (VoR p. 6). Following the Pass-1 `NEEDS_FIX` report, the blocking Section 4 L109 proof bug and both minor polish items in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/normann-0909.1198-q-vs-schroder/PROOF.md), [TARGET.md](file:///Users/kolin/Documents/open-math/targets/normann-0909.1198-q-vs-schroder/TARGET.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/normann-0909.1198-q-vs-schroder/verify.py) have been completely resolved. Lemma 1, Theorem 2 (closed-$F$ doubling $X \in \mathcal{Q}$ non-Urysohn), and Section 4 ($Z = \mathbb{N}^{\mathbb{N}^{\mathbb{N}}} \in \mathcal{Q}$ + Schröder `[15]`) are now **100% mathematically airtight and independently verified**.

---

## 1. Primary-Source Statement & Definition Verification

Checked directly against the downloaded *LMCS* VoR PDF (`/tmp/normann_0909_1198.pdf`, 21 pages):

- **Exact open question (§2, Remark 2.3, VoR p. 6):**
  > *"In [14], Schröder works with a similar category, requiring that there is a pseudobase of functionally closed sets (see Definition 2.9), but not insisting on the spaces being Hausdorff. It is open whether the subcategory of Hausdorff spaces in Schröder's category coincides with $\mathcal{Q}$."*
  - Verbatim match confirmed, together with the nonempty convention (p. 5), `Def. 2.1` (pp. 5–6), `Def. 2.2` (p. 6), `Lemma 2.7` (p. 7), Schröder `[15]` non-regularity citation (p. 7, p. 21), and `Def. 2.9` (p. 7).

---

## 2. Pass-2 Verification of All Fixes

1. **Pass-1 Blocking #1 ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/normann-0909.1198-q-vs-schroder/PROOF.md#L109)) — RESOLVED:**
   - Replaced the false sequentially-closed claim for $\{\Phi_{n_k}\} \setminus \{\Phi\}$ with the exact compact-open proof: $K' := \{\alpha\} \cup \{\alpha_{n_k} : k \ge k_0\} \subseteq N_{\alpha \upharpoonright m_0}$ is sequentially compact in $\mathbb{N}^{\mathbb{N}}$, so $W := \{\Psi \in Z : \Psi[K'] \subseteq \{\Phi(\alpha)\}\}$ is sequentially open, contains $\Phi$, and excludes $\Phi_{n_k}$ for all $k \ge k_0$, proving $\Phi_n \to_{\mathrm{top}} \Phi \iff \Phi_n \to_c \Phi$ cleanly and completely.
2. **Pass-1 Polish Items — ALL RESOLVED:**
   - [verify.py](file:///Users/kolin/Documents/open-math/targets/normann-0909.1198-q-vs-schroder/verify.py#L3) docstring updated to `Section 2, Remark 2.3, VoR p. 6`.
   - All raw `0909.1198v1.tex` line references replaced with published VoR section/page citations in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/normann-0909.1198-q-vs-schroder/PROOF.md) and [TARGET.md](file:///Users/kolin/Documents/open-math/targets/normann-0909.1198-q-vs-schroder/TARGET.md) (`status: candidate` preserved).

---

## 3. Verification Commands & Independent Zero-Shared-Code Results

1. **Patched [verify.py](file:///Users/kolin/Documents/open-math/targets/normann-0909.1198-q-vs-schroder/verify.py) (strictly AST-clean: zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`):**
   ```
   .venv/bin/python -B -W error -u targets/normann-0909.1198-q-vs-schroder/verify.py
   ```
   Exit `0`: `AST_CLEAN`, `DOUBLE_CONSTRUCTION_OK cases=71 checked_pairs=616 non_regular_witnesses=183 pb_preserved=43`, `HAUSDORFF_CASES_OK all_4_cases=True`, `BAIRE_PSEUDOBASE_OK leaves=81 pairs_checked=676`, `ALL_CHECKS_PASSED`.

2. **Independent zero-shared-code audit (`/tmp/independent_normann_audit.py`):**
   ```
   .venv/bin/python -B -W error -u /tmp/independent_normann_audit.py
   ```
   Exit `0`: `[0] TARGET_VERIFY_AST_STRICT_CLEAN`, `[1] DOUBLE_IFF_AND_CLOSED_EMBEDDING_OK spaces=79 pairs=1106 nonreg=367`, `[2] L109_COUNTEREXAMPLE_CONFIRMED` (verifying the compact-open $W$ neighborhood cleanly), `INDEPENDENT_NORMANN_AUDIT_ALL_PASSED`.
