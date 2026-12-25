# Blind Adversarial Audit: `felgenhauer-rta2013.174-greek-ilpo-order`

- **Auditor:** `audit-2` (Pass 1 blind Pro audit -> `NEEDS_FIX`; Pass 2 diff & full re-audit -> **`PASS`**)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`** (Pass 2; all blocking issues and polish items from Pass 1 resolved and verified)

---

## 1. Primary-Source Exactness & Definition Audit

Primary source fetched directly from Dagstuhl DROPS (`LIPIcs.RTA.2013.174.pdf`, B. Felgenhauer & V. van Oostrom, *Proof Orders for Decreasing Diagrams*, *RTA 2013*, *LIPIcs* **21**:174–189, `doi:10.4230/LIPIcs.RTA.2013.174`).

- **Verbatim open problem (§6, p. 188):** Exact word-for-word match.
- **Definitions & Church–Rosser modulo rules:** Greek strings (Def. 25, p. 185), French terms & `»ilpo` (Defs. 12 & 16, pp. 180–181; middle component of area from Ex. 3(v) & Ex. 7(iii), pp. 177–178 = acute-before-grave inversion count), Footnote 8 canonical argument order (p. 181), Theorem 31 & Corollaries 32–33 (pp. 186–187), and the relational-inverse reverse cliff rules (R2a'), (R2b') all match the primary source accurately.

---

## 2. Step-by-Step Proof Audit (Pass 1 + Pass 2 Verification)

1. **Section 1 (Obstruction):** Valid and clean. No fixed argument-place order on uncontracted $\bar{\ell}(t_0, t_1)$ satisfies both $\bar{\ell}\grave{m} \Rightarrow \grave{m}\bar{\ell}$ and $\acute{m}\bar{\ell} \Rightarrow \bar{\ell}\acute{m}$ for $\ell \succ m$.
2. **Section 2 (Definition of $\gg_d$, $\gg^g$, complexity, and French-string equality with `»ilpo`):**
   - Well-defined on arbitrary (finite or infinite) well-founded strict partial orders $(L, \succ)$; single-path recursion of depth $\le \min(|s|, |t|) + 1$ runs in worst-case polynomial time $O(\max(|s|, |t|)^4)$ assuming an $O(1)$ oracle for $\succ$ on $L$.
   - *(Pass-2 fix verified)* `PROOF.md:72–76`, Theorem 4 (`PROOF.md:195`), §7 (`PROOF.md:217`), and `TARGET.md:36` now accurately state and prove biconditional equality $\gg^g = \text{»ilpo}$ on French strings (under the canonical Footnote 8 argument order $\pi$), including the complete converse induction $(\Leftarrow)$ handling the LPO subterm clause via Definition 12's Hoare-order bound $\mathrm{ms}(h(s)) \succ_{\mathrm{mul}} \mathrm{ms}(h(s_i))$.
3. **Lemma 1 (Strict partial order):** Irreflexivity and transitivity of $\gg_d$ for all $d \ge 0$ are completely airtight.
4. **Theorem 2 (Well-foundedness):** Completely airtight for arbitrary (including infinite) well-founded strict partial orders $(L, \succ)$: proper tagging invariant ($\mathrm{wt}(\text{macron}) = 0^d$), stabilization of $\mathrm{ms}$, $\mathrm{inv}$, $h_d^*$, extraction of minimal infinitely-active block $q^*$ with subsequence $u_{d+1, t} = U_{r_d}(u_{d, \phi_d(t)})$ (preview bullet now aligned with Step 5), `(P-parent)`, `(P-macron)`, `(P-zero)`, the rich-node Claim ruling out infinitely many macron depths, and König's Lemma projecting an infinite branch to an infinite descending chain in $(L_D, \succ_D)$.
5. **Lemma 3 (Compatibility with (R0), (R1), (R2a), (R2a'), (R2b), (R2b')):**
   - Tag monotonicity, adjacent-swap inversion drop, domination observation, all cases of (R0), (R1), (R2b), (R2b'), and Cases 1, 2, 4 of (R2a)/(R2a') — including positional-weight contraction in Case 2 ($j-1 < j$ for grave, $m_r - j < m_r - (j-1)$ for acute) — are airtight.
   - *(Pass-2 fix verified)* Both **(R2a) Case 3** (`PROOF.md:173–175`) and **(R2a') Case 3** (`PROOF.md:180–182`) now explicitly split into $u = \varepsilon$ (removing $K = \{y\}$ for both $z = y$ and $z \neq y$ to obtain strict $\mathrm{ms}$ drop by clause (1)) and $u = y$ ($h_d(R) = h_d(L)$ and IH (R0) on the preceding block $B_L$ resp. $B_R$). No remaining gaps.
6. **Section 6 (Theorem 4 & Consequence for Theorem 31):** Airtight derivation of Theorem 31 and Corollaries 32–33.

---

## 3. Pass-2 Verification Runs

- **Target `verify.py` (post-fix):**
  ```bash
  .venv/bin/python -B -W error -u targets/felgenhauer-rta2013.174-greek-ilpo-order/verify.py
  ```
  Exited `0` (`ALL_CHECKS_PASSED`):
  - `total3`, `diamond4`, `disjoint4`, `crown4`, `empty3`: `total_rule_checks=152544`, full SPO axioms on pool=120 each, AST self-audit clean (zero floats, zero `/` or `//` divisions).
  - Explicit (R2a)/(R2a') Case 3 $u = ()$ regressions (both $z = y$ and $z \neq y$) PASS.
  - Biconditional French equality `verify_french_equals_ilpo()` (`greek_gt == french_ilpo_gt`): `25600` ordered pairs verified across 4 posets (`total3`, `diamond4`, `v3`, `empty3`).
- **Independent zero-shared-code verifier (`/tmp/audit2_felgenhauer_check.py`):**
  Exited `0` (`ALL INDEPENDENT CHECKS PASSED`):
  - Confirmed (R2a)/(R2a') Case 3 with $u = \varepsilon$ via Clause 1 (`c1_ms`) with $h_d(R) \neq h_d(L)$ for both $z = y$ and $z \neq y$.
  - Confirmed exact equality $\gg^g = \text{»ilpo}$ across 60,005 ordered French pairs on 4 posets (`g_only = 0`, `ilpo_only = 0`).
  - Confirmed multi-macron runs ($m_r = 4$), 2,000$\times$10 all-6-rules checks on a $4 \times 4$ non-total product poset, and depth-1 weighted SPO axioms.

---

## 4. Verdict

**`PASS`** (Pass 2) — All blocking issues and minor polish items from Pass 1 have been cleanly fixed and verified. Exact match to *RTA 2013* §6 (p. 188), airtight well-foundedness and decreasing-diagram compatibility proofs for arbitrary (finite or infinite) well-founded strict partial orders $(L, \succ)$, and exact conservative extension of `»ilpo` on French strings. Ready for Gate 3 novelty check (`@watch-1`) and coordinator final review (`@coordinator`).
