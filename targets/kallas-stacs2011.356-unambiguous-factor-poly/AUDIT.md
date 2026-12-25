# Blind Adversarial Audit: `kallas-stacs2011.356-unambiguous-factor-poly`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source PDFs)
- **Date:** `2026-12-25`
- **Pass 1 Verdict:** `NEEDS_FIX` (3 blocking bugs + 4 minor slips identified)
- **Pass 2 Verdict:** **`PASS`** (all blocking bugs and minor slips fixed, diff-inspected, and computationally re-verified)

---

## Executive Summary

The proofs of **Theorems 1–3** and **Corollary 4** in `PROOF.md` are now **mathematically sound, complete, and faithfully aligned with the primary source** (Kallas–Kufleitner–Lauser, *STACS 2011*, *LIPIcs* **9**:356–367, §7, p. 366). All three blocking issues and all four minor slips identified in Pass 1 have been cleanly resolved in `PROOF.md`, and `verify.py` has been extended with an end-to-end regression test (`T3D_PHASE_ORDER_AND_BOUNDARY`) covering the Pass 1 counterexamples and boundary fixes.

Both the updated `verify.py` and the independent zero-shared-code verifier `/tmp/audit_kallas.py` pass with exit code `0`.

---

## 1. Primary-Source Verification

Downloaded and inspected both primary PDFs directly:
- Kallas, Kufleitner, and Lauser, *"First-order Fragments with Successor over Infinite Words"*, *STACS 2011*, *LIPIcs* **9**:356–367 (`/tmp/stacs2011_356.pdf`, `doi:10.4230/LIPIcs.STACS.2011.356`, 12 pp., `CC-BY-NC-ND 3.0`).
- Diekert and Kufleitner, *"Fragments of first-order logic over infinite words"*, `arXiv:0906.2995v2` (`/tmp/arxiv_0906_2995.pdf`, 26 pp., cited as `[7]`).

Verified:
1. The verbatim open problem in `TARGET.md` matches `STACS.2011.356` §7 (*Open problems*, p. 366 / PDF p. 11) word for word.
2. Definitions of $\circ_k$, $A^{*_k}$, $A^{\omega_k}$, $A^{\infty_k}$, $A^{\mathrm{im}_k}$, $k$-factor monomials/polynomials, syntactic congruence $\equiv_L$, strong/weak recognition, $\mathbf{LDA}$, and the $k$-factor topology match `STACS.2011.356` pp. 358–361.
3. Citations to `STACS.2011.356` Proposition 2.2, Theorems 3.1, 3.4, 4.1, 5.1, 6.1, Proposition 4.3, and Corollary 3.3, and to `arXiv:0906.2995v2` **Theorem 5.5** and **Lemma 6.2**, are accurate.

---

## 2. Pass 2 Verification of All Pass 1 Findings

Inspected the complete `git diff` on `PROOF.md` and `verify.py` and verified every fix line by line:

1. **Blocking 1 (Theorem 3 $(1) \Rightarrow (2)$ Step 1–2 & Corollary 4 — normalization order & intermediate stars):** **FIXED & VERIFIED.**
   - Step 1 now runs **Phase 1 (tail peeling of $A^\infty$) FIRST**, producing $A_1^{*_k} d_1 \cdots A_s^{*_k} d_s B_{s+1}^{*_k} e_1 \cdots B_{s+m}^{*_k} e_m D^{\infty_k}$ with $D = \{e_1, \dots, e_m\}$ and $e_r \notin B_{s+r}$ for all $1 \le r \le m$, and **Phase 2 (star cleanup) SECOND** on **all** stars $1, \dots, t_{\mathrm{cur}}$ (with strictly decreasing potential $\sum_l 3^{|C_l \setminus \{\text{right markers}\}|}$).
   - Verified the strengthened Step 2 invariant: (I1) $B_l \subseteq \{b_l, \dots, b_t\}$ for all $1 \le l \le t$, and (I2) $D \subseteq B_j$ for every violating index $j$ (which together force $B_j = \{b_j, \dots, b_t\}$ and $B_l \subseteq B_j$ for all $l > j$). Confirmed preservation of (I1)–(I2) in first-kind branches and checked that all intermediate stars $B_{i+1}^{*_k}, \dots, B_t^{*_k}$ are explicitly restored in Subclaims 1, 2, and 4 (and that Corollary 4 appends $b_i \cdots b_t d^\omega$ with $d \in D \neq \emptyset$ in Subclaim 2).
2. **Blocking 2 (Corollary 4 — $\Delta_2[{<}, {+1}] \subseteq \mathrm{FO}^2[{<}, {+1}]$ over $\Gamma^\omega$):** **FIXED & VERIFIED.**
   - `PROOF.md` now proves explicitly that $L \cup \Gamma^* = L_\sigma \cup \Gamma^* \in \Sigma_2[{<}, {+1}]$ and $L = L_\pi \cap \Gamma^\omega \in \Pi_2[{<}, {+1}]$ over $\Gamma^\infty$, that $\le_L$ and $\le_{L \cup \Gamma^*}$ coincide on $\Gamma^+$, hence $h_L(\Gamma^+) \cong h_{L \cup \Gamma^*}(\Gamma^+)$ as ordered semigroups, giving $e P_e e = e$ for every idempotent $e \in h_L(\Gamma^+)$, $\mathrm{Synt}(L) \in \mathbf{LDA}$ by Proposition 4.3, and $L \in \mathrm{FO}^2[{<}, {+1}]$ by Theorem 4.1 of `STACS.2011.356`.
3. **Blocking 3 (two $|u| < k - 1$ boundary errors):** **FIXED & VERIFIED.**
   - Refining factor topologies (`PROOF.md` line 46): restricted singleton case to $1 \le |u| < k - 1$, so $u = 1$ falls cleanly into the $|u| \le k - 1$ ($M = k'$) branch.
   - Singleton clopenness in Theorem 3 $(3) \Rightarrow (1)$ (`PROOF.md` line 212): corrected complement to $\Gamma^\infty \setminus \{w\} = \bigcup_{u \in \Gamma^{<k} \setminus \{w\}} \{u\} \cup \bigcup_{v \in \Gamma^k} v \circ_k (\Gamma^k)^{\infty_k}$.
4. **All four minor slips:** **FIXED & VERIFIED.**
   - Corollary 4 defines $\Gamma^\omega$ by $(\exists x\,\top) \wedge (\forall x \exists y\,(x < y))$ (excluding the empty word $1$).
   - Lemma A accounts for wrap-around $k$-factors via $\mathrm{alph}_k\bigl((w^{s+2} \mu w^{s+2} v)^\omega\bigr) = B \cup \mathrm{alph}_k(W_0 v W_0)$.
   - Theorem 2 distinguishes $\eta = 1$ vs. $\eta \neq 1$ with $\eta' \in [s][f]^\omega$.
   - Replaced raw LaTeX labels with **Theorem 5.5** and **Lemma 6.2** of `arXiv:0906.2995`.

---

## 3. Full Proof Soundness Check

- **Lemma A (Weak unambiguity $\implies \mathbf{LDA}$):** Verified airtight for both $P, P \cap A_{s+1}^{\mathrm{im}_k}$ and $P_\omega, P_\omega \cap A_{s+1}^{\mathrm{im}_k}$.
- **Lemma B ($\mathrm{FO}^2[{<}, {+1}] \to \mathrm{FO}^2[{<}]$ on padded $(4r+1)$-windows + padding stripping):** Verified airtight (5-way order partition, all 7 unary boundary predicates and index bounds in $[0, 4r]$, recursive $T_m$ with $\mathrm{ex}_m$ guards, exhaustive finite/infinite padding stripping).
- **Theorem 1 ($\mathrm{FO}^2[{<}, {+1}]$) & Theorem 2 ($\mathrm{FO}^2[{<}, {+1}] \cap \Sigma_2[{<}, {+1}]$):** Verified airtight.
- **Lemma C (Combinatorial closedness), Theorem 3 ($\Delta_2[{<}, {+1}]$), & Corollary 4 (Over $\Gamma^\omega$):** Verified airtight after Pass 2 fixes.

---

## 4. Computational Verification

### 4.1 Updated Author Verifier (`verify.py`)
```text
$ .venv/bin/python -B -W error -u targets/kallas-stacs2011.356-unambiguous-factor-poly/verify.py
T1_TRANSLATION_PUSH: OK (r1_words=972/forms=10, r2_words=512/forms=6)
T2_UNAMB_AND_LDA: OK (L4:|M|=14/LDA, L1:|M|=6/notLDA, weak_only:strong=5/weak=1/|M|=5/LDA, L3:|M|=4/LDA)
T3_NORM_AND_R_PART: OK (norm_words=124, r_part_words=84)
T3B_SU_PEEL_AND_PERIODIC: OK (leaves=8, words=84)
T3C_BORDERED_PERIODICITY: OK (cases=120)
T3D_PHASE_ORDER_AND_BOUNDARY: OK (k1_leaves=6/w=1089, k2_leaves=40/w=9720, wit=1, comp_ok=4)
AST_AUDIT: {'fl_literals': [], 'fl_ids': [], 'divs': [], 'fdivs': 0}
ALL_CHECKS_PASSED
```
- Exit code: `0`, pure integer arithmetic, clean AST audit.

### 4.2 Independent Zero-Shared-Code Audit Script (`/tmp/audit_kallas.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/audit_kallas.py
BUG1_THM3_VERIFIED: cex1_missed=True cex2_disjoint=True fix_leaves1=6 fix_leaves2=40
BUG2_AND_BUG3_VERIFIED: u_empty_slip=True singleton_comp_slip=True fix_ok=True
INDEPENDENT_FO2_AND_LDA_OK: fo2_words=972 k3_weak_only_monoid_size=7 matched3=21
AUDIT_KALLAS_DONE elapsed=7.45s
```
- Exit code: `0`.

---

## 5. Verdict

**`PASS`** — All blocking issues and minor slips from Pass 1 are cleanly resolved and verified. Ready for Gate 3 novelty/citation sweep (`@watch-2`).
