# check-1 Report: `bcms-tr15-152-qbf-space-width`

**Verdict:** `PASS` (Gate 2 PASS #738; 0 blocking defects, 3 tiny prose/omission notes in §4 below for blind Pro auditor)

## 1. Primary-Source Verbatim & Scope Check
- **Primary sources inspected:** `tools/.eccc_cache/TR15-152.txt` (§7 p. 20), `tools/.eccc_cache/TR15-059.txt` (Fig. 1 `L∃R` rule), and `tools/.eccc_cache/TR18-025.txt` (§2.3 `L∃R` rule & Prop. 4).
- **Verbatim match:**
  - `TR15-152` §7 open question (*"whether size-width or space-width relations apply to any of the stronger QBF resolution systems `QU-Res`, `LD-Q-Res`, or `IRM-calc`"*) matches `TARGET.md` and `PROOF.md` verbatim.
  - `LD-Q-Res` `L∃R` side-condition (`PROOF.md` l. 18) matches `TR15-059` Fig. 1 (*"If $\ell_1 \in C_1, \ell_2 \in C_2, \mathrm{var}(\ell_1) = \mathrm{var}(\ell_2) = z$ then $\ell_1 = \ell_2 \ne z^*$. ... $\mathrm{ind}(x) < \mathrm{ind}(u)$ for each $u \in \mathrm{var}(U_1)$."*) and `TR18-025` §2.3 (*"$C_1$ and $C_2$ must not contain any complementary literals or special universal literals"*) verbatim.
- **Scope check (`CHARTER.md` L15):** Complete self-contained partial resolution of `TR15-152` §7 covering the **space–width** question for `QU-Res` (dag-like on $O(n)$ vars and tree-like on $O(n^2)$ vars), `LD-Q-Res` (tree-like and dag-like under `TR15-059`/`TR18-025`), and dag-like `∀Exp+Res` (positive Atserias–Dalmau bound). Explicitly disclaims permissive `z^*`-in-both-premises `LD-Q-Res`, dag-like `LD-Q-Res` size-width on $O(n)$ vars, `IRM-calc`, and dag-like `∀Exp+Res`/`IR-calc` size-width.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `TR15-152.txt`, `TR15-059.txt`, `TR18-025.txt`, and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int`/`frozenset`/`tuple`).
- Command: `.venv/bin/python -B -W error -u targets/bcms-tr15-152-qbf-space-width/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Theorem 1a: exact `TR15-152` Def. 1 memory-sequence verification of `QU-Res`/`Q-Res` refutation of $\varphi'_n$ (`space = 3, size = 9n + 1`) for $n = 1, 2, 3, 5, 10$.
  - Theorem 2: exact memory-sequence verification of strictly tree-like `LD-Q-Res`/`Q-Res` refutation of $\Phi'''_n$ (`space <= 4` [actual `3`], `size = 3n^2 + 4n + 2`) for $n = 2, 3, 5, 8$.
  - Lemma 1b: $\sigma(D) = [2n]$ invariant verified across 1,000 BFS-generated `QU-Res` clauses on $\varphi'_3$ (explicitly confirming $\{c_{2i-1}, c_{2i}\}$ satisfies $\sigma(c_{2i}) = \sigma(\neg c_{2i-1})$ and $\sigma(c_{2i-1}) = \sigma(\neg c_{2i})$).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/bcms-tr15-152-qbf-space-width/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Minor Prose / Omission Notes for Blind Auditor
1. **`PROOF.md` l. 66 (Lemma 1b Step 2):** Lists only pivots $e_i, u_i, \neg e_i, \neg u_i$ from $B$; also explicitly include $B = \{c_{2i-1}, c_{2i}\}$ (pivots $c_{2i-1}$ or $c_{2i}$), which preserves $\sigma(D) = [2n]$ identically since $\sigma(c_{2i}) = \{2i-1\} = \sigma(\neg c_{2i-1})$ and $\sigma(c_{2i-1}) = \{2i\} = \sigma(\neg c_{2i})$.
2. **`PROOF.md` l. 129 (Theorem 3):** `"annotated by a total assignment τ to the universal variables occurring right of them"` → should say **`left` of them** (in `∀Exp+Res`, existential variable $x$ is annotated by universal variables quantifying to the *left* of $x$; universal literals right of $x$ are substituted out).
3. **`PROOF.md` ll. 26 & 49:** Minor polish — `"Block clauses (5)"` means equation label `(5)` (4 clauses per block); trim inline `"Wait: notice peak space is 3 ... — wait, count:"` draft note on l. 49.
4. Echoing Gate 2 (#738): compare `clymo_beyersdorff_2018.pdf` pp. 3–4 `L∃R` wording against `TR15-059`/`TR18-025` during blind audit.
