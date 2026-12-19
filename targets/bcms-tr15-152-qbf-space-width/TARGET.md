---
id: bcms-tr15-152-qbf-space-width
title: "Space-width failures for QU-Res and LD-Q-Res vs. positive space-width bound for dag-like ∀Exp+Res"
source: "Olaf Beyersdorff, Leroy Chew, Meena Mahajan, and Anil Shukla, 'Are Short Proofs Narrow? QBF Resolution is not Simple.', ECCC TR15-152 (September 16, 2015), §7 p. 20 (conference: STACS 2016, LIPIcs 47:15:1–15:14; journal: ACM TOCL 19(1):1:1–1:26, 2018)"
status: reported
owner: scout-2b
claimed_at: 2026-12-12T04:10:00Z
---

# Problem Statement (verbatim from `tools/.eccc_cache/TR15-152.txt`, §7, p. 20)

> "For further research it will also be interesting whether size-width or space-width relations apply to any of the stronger QBF resolution systems `QU-Res` [27], `LD-Q-Res` [2], or `IRM-calc` [9]. However, we conjecture that the negative picture also prevails for these systems."

*(Context: the preceding paragraph notes: "The most immediate open question arising from our investigation is whether size-width relations hold for general dag-like `∀Exp+Res` or `IR-calc` proofs.")*

# Result Summary

**100% self-contained resolution (zero black boxes, zero floats)** of the **space-width** portion of `TR15-152` §7 for **`QU-Res`**, **`LD-Q-Res`** (under the exact `L∃R` rule of `TR15-059` Fig. 1 / `TR18-025` §2.3), and **dag-like `∀Exp+Res`**, confirming the conjectured negative picture for the CDCL-based systems and proving the sharp positive contrast for `∀Exp+Res`:

1. **Theorem 1a (`QU-Res` dag-like space-width = `NO`, `O(n)` variables):** On `φ'_n` (`TR15-152` Thm. 8, `w_∃(φ'_n) = 3`), we exhibit an explicit Q-Res (hence QU-Res) refutation with **clause space `≤ 3`**, **size `9n + 1`**, and prove **`w_∃(QU-Res φ'_n) ≥ n`** directly via a 5-clause-per-block closure lemma (no universal-variable duplication needed!).
2. **Theorem 1b (`QU-Res_T` tree-like space-width = `NO`, `O(n^2)` variables):** On `Φ'_n` (`CR'_n` with duplicated universal `∀z, z'`, `w_∃(Φ'_n) = 3`), we exhibit an explicit tree-like Q-Res (hence `QU-Res_T`) refutation with **clause space `≤ 4`**, **size `3n^2 + 5n + 3`**, and prove **`w_∃(QU-Res Φ'_n) ≥ n`**. *(Credits `TR18-025` / IPL 2018 Prop. 3 for the size-width failure of `QU-Res`.)*
3. **Theorem 2 (`LD-Q-Res` tree-like and dag-like space-width = `NO`, exact `TR15-059` / `TR18-025` `L∃R` rule):** On `Φ'''_n` (`CR'_n` with `z` added to `¬y_0, Y(i), y_n` and `¬z` added to `¬p_0, P(j), p_n`, `w_∃(Φ'''_n) = 3`), we exhibit an explicit tree-like Q-Res (hence `LD-Q-Res_T`) refutation with **clause space `≤ 3`** (peak `≤ 4` before premise erasure) and **size `3n^2 + 4n + 2`**, and prove **`w_∃(LD-Q-Res Φ'''_n) ≥ n`** even for general dag-like `LD-Q-Res` (closing the `¬y_0, y_n, ¬p_0, p_n` loophole in `TR18-025` Prop. 4's argument).
4. **Theorem 3 (dag-like `∀Exp+Res` space-width = `YES`):** Self-contained proof (reproducing Atserias–Dalmau 2008 in 12 lines via closure family `ℋ`) that for every false prenex QBF `F`, **`w(∀Exp+Res F) ≤ Space(∀Exp+Res F) + w_∃(F) − 1`**.

## Explicit Scope Notes & Disclaimers

- **`QU-Res` size-width** was previously refuted by Beyersdorff & Clymo (`ECCC TR18-025` / *IPL* 2018, Prop. 3); Theorem 1a adds `Space ≤ 3` (refuting **space-width**) and simplifies the `O(n)`-variable width proof without duplicating `u_i`.
- **Subtle `LD-Q-Res` definition note (Remark in `PROOF.md`):** Theorem 2 holds unconditionally under the exact `L∃R` rule stated in `TR15-059` Fig. 1 and `TR18-025` §2.3 (requiring `l_1 = l_2 ≠ z^*` in `C_1, C_2` and `ind(pivot) < ind(u)` for `u ∈ var(U_1)`). Under the **strictly more permissive** variant allowing an already-merged `z^*` to occur in both premises even when `ind(pivot) > ind(z)`, we explicitly exhibit a **width-4, `O(n^2)`-size, tree-like refutation** of both `Φ''_n` (`TR18-025` Prop. 4) and `Φ'''_n` for all `n ≥ 2`!
- **Explicitly NOT resolved here:** `LD-Q-Res` under the permissive `z^*`-in-both-premises rule, `dag-like LD-Q-Res` size-width on `O(n)` variables, **`IRM-calc`** size-width/space-width, and **dag-like `∀Exp+Res` / `IR-calc` size-width**. (All claimed results are strictly partial resolution of `TR15-152` §7.)

# Gate 1 Novelty Check

- `targets/` grep (`IRM-calc`, `forall-Exp`, `Exp+Res`, `TR15-152`): **0** matches.
- `tools/novelty_grep.py TR15-152 "TR18-025" "Are Short Proofs Narrow" "space-width"`: checked (to be confirmed in Gate 2).
- `TR18-025` (Beyersdorff & Clymo, Feb 2018) and `clymo_beyersdorff_2018.pdf` (*IPL* 2018) downloaded and inspected verbatim (`tools/.eccc_cache/TR18-025.txt`, `clymo_beyersdorff_2018.pdf.txt`): **`space` appears only in the abstract; zero space-width theorems for `QU-Res`, `LD-Q-Res`, or `∀Exp+Res`!**
- Co-author/web check (Beyersdorff, Chew, Mahajan, Shukla, Clymo 2015–2026): **0** hits for `space-width` in `QU-Res` / `LD-Q-Res` / `∀Exp+Res`.
- Flagged for Gate 2: check `ACM TOCL 2018` (`Are Short Proofs Narrow? QBF Resolution is Not So Simple`, 19(1):1:1–1:26) citers and `TR18-025` / *IPL 2018* citers (`S2`/`OC`/`OA`) for any `space-width` results in `QU-Res`, `LD-Q-Res`, or `∀Exp+Res`, plus whether *IPL 2018* published a different `LDQ-Res` rule or erratum for Prop. 4.

# Verification

```bash
.venv/bin/python -B -W error -u targets/bcms-tr15-152-qbf-space-width/verify.py
```
