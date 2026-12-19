# Blind Adversarial Audit (Pass 2): `bcms-tr15-152-qbf-space-width`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T04:39Z
- **Verdict:** **`PASS`** (Pass 2 — 0 blocking defects, 0 minor defects; all 3 Pass-1 fixes B1–B3 and all 3 editorial polishes verified!)
- **Files audited:**
  - Primary sources: `tools/.eccc_cache/TR15-152.txt` (Def. 1 ll. 299–310, Thm. 7–8, §7 p. 20), `tools/.eccc_cache/TR15-059.txt` (Fig. 1 `L∃R` rule ll. 184–201), `tools/.eccc_cache/TR18-025.txt` (§2.3 `L∃R` rule ll. 132–144, Prop. 3–4), `tools/.eccc_cache/clymo_beyersdorff_2018.pdf.txt` (*IPL* 2018 pp. 3–4 `L∃R` rule ll. 148–163)
  - Target & patched Proof: `targets/bcms-tr15-152-qbf-space-width/{TARGET.md,PROOF.md}`
  - Independent checker & Gate 2 artifacts: `notes/check-1-report.md`, `notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`), `notes/novelty-gate2.md`

---

## 1. Pass-2 Verification of All Pass-1 Fixes

1. **B1 (`PROOF.md` ll. 51–53):** Replaced the backwards $c_k = 1$ claim with the exact propositional satisfying assignment $e_i = u_i = c_{2i-1} = 0,\; c_{2i} = 1$ ($i \in [n]$), $x_0 = 0,\; x_1 = \dots = x_{2n} = 1$, satisfying every clause of `(5) ∧ (6)` and proving every `QU-Res` refutation contains at least one $\forall\text{-Red}$ step. **Verified.**
2. **B2 (`PROOF.md` l. 68, Lemma 1b Step 2):** Explicitly covers all 5 $x$-free block clauses including $B = \{c_{2i-1}, c_{2i}\}$ ($\sigma(c_{2i}) = \{2i-1\} = \sigma(\neg c_{2i-1})$ and $\sigma(c_{2i-1}) = \{2i\} = \sigma(\neg c_{2i})$). **Verified.**
3. **B3 (`PROOF.md` l. 131, Theorem 3):** Corrected `"right of them"` $\to$ `"left of them"` for `∀Exp+Res` universal annotations. **Verified.**
4. **Polishes (`ll. 16, 49, 84, 107`):** Trimmed draft prose on l. 49, aligned $P_j = \{p_{j-1}, \neg b_j, \neg p_j\}$ on l. 84, and added *IPL* 2018 pp. 3–4 alongside `TR15-059` Fig. 1 and `TR18-025` §2.3 on ll. 16 & 107. **Verified.**

---

## 2. Primary-Source & Technical Summary

- **Verbatim problem & scope (`CHARTER.md` L15):** Exact match to `TR15-152` §7 p. 20; cleanly framed as a complete resolution of the **space–width** question for `QU-Res` (dag-like on $O(n)$ vars and tree-like on $O(n^2)$ vars), `LD-Q-Res` (tree-like and dag-like under `TR15-059` Fig. 1 / `TR18-025` §2.3 / *IPL* 2018 pp. 3–4), and dag-like `∀Exp+Res` (Atserias–Dalmau positive bound). Permissive $z^*$-in-both-premises `LD-Q-Res` (for which an explicit width-4 refutation of both $\Phi''_n$ and $\Phi'''_n$ is given in the Remark), dag-like `LD-Q-Res` size–width on $O(n)$ vars, `IRM-calc`, and dag-like `∀Exp+Res`/`IR-calc` size–width are all explicitly disclaimed; `QU-Res` size–width is credited to `TR18-025` / *IPL* 2018 Prop. 3.
- **All 4 main theorems (`1a, 1b, 2, 3`) and `TR15-152` Def. 1 space bounds:** Verified completely airtight (Theorem 1a `Space <= 3` and Theorem 2 `Space <= 3 <= 4` hold even under strict 1-premise erasure + separate Erase).

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-2`, independent of Gate 2 `@watch-3`), `TARGET.md` $\to$ `audited` (`@scout-2b`), and Gate 5 verification (`@coordinator`).
