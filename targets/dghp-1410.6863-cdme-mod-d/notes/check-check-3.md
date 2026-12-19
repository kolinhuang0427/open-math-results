# Independent Zero-Float & Raw PySAT Verification (`check-3`)

**Target:** `targets/dghp-1410.6863-cdme-mod-d/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **Untruncated `origin/main:RESULTS.md` & `ls targets/`:** `0` collisions (`1410.6863`, `2001.06867`, `cdme`, `dme`, `dabrowski`, `paulusma degree`, `mod d`).
- **Verbatim match (`tools/.arxiv_cache/eprint/2001.06867/anonymization-degrees.tex` L172–177 & `1410.6863/editing-euler-journal.tex` L1605–1639):** Exact match; explicitly asks for `CPCE(S)` for `S subseteq {ed, ea}` modulo `d >= 3` both connected and disconnected.
- **Scope disclosures (`TARGET.md` L26–31, `PROOF.md` L28–29):** Honestly excludes the mixed edit case `S = {ea, ed}` (incl. `3-CDME({ea, ed})`) and `W[1]`-membership.

## 2. Independent Zero-Float & Raw PySAT Verification (`notes/check-check-3.py`)

Written strictly from primary sources and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` + `pysat` `Cadical195` (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/dghp-1410.6863-cdme-mod-d/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- Exact degree checks (`deg_{G_0}(x_{u,c}) = ell`, `deg_{G_0}(w_e) = ell`), simplicity, connectedness, and disjoint edge partition of `E_0`.
- **Zero-shortcut raw PySAT (`encode_mod_ell` residue DP + `CardEnc.atmost`, NO guard-lemma or Step 1–4 shortcuts!):** **`14/14`** instances across `ell in {3, 4, 5}`, `k in {3, 4}` (`K3_YES`, `K3_NO_missing`, `k3_n2_YES_decoy`, `k3_n2_NO_tri`, `k4_NO_K4me`), testing BOTH `{ed}` (connected guard graph, post-solve BFS verified on `G - F`) AND `{ea}` (complement graph, post-solve BFS verified on `G + A`) — **28/28** exact matches!

## 3. Line-by-Line Audit of `PROOF.md`

- **L42–48 (Parameters):** Sound (`L = t(ell - 2) + 1 >= M`, `t >= ell - 1 >= 2`, `k' = k(1 + t(ell - 1)) + binom(k, 2) ell = O(ell^2 k^2)`).
- **L52–85 (Base graph `G_0`):** Sound (interval lengths `<= max(ell - 1, t) = t` guarantee simplicity; exact degrees `ell` at every `x_{u, c}` and `w_e`; pairwise disjoint edge partition).
- **L89–104 (Connectivity Guard Lemma):** Sound (`deg_G(y_v) = 2 < ell` and `b(y_v) = 0` force `deg_F(y_v) = 0`, radius `<= 2` from `h`).
- **L106–131 (Theorem 1 completeness & soundness):** Sound (Steps 1–4 force `F = bigsqcup E(S(u_i)) bigsqcup E(W(e_{i,j}))` and port congruences force `u = u_i, v = u_j`).
- **L135–151 (Theorem 2 `S = {ea}` complement reduction):** Sound (`q` universal keeps `G_add` and `G_add + A` connected; non-edges equal `E_0` identically).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/dghp-1410.6863-cdme-mod-d/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`15` structural `(ell, k)` pairs, `13` full SAT instances across all 4 problems, `16/16` explicit forward witnesses).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.
