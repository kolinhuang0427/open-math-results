# Check-2 Verification Report: `limaye-tr06-009-dlp3-sspd-logspace`

- **Checker:** `check-2` (`gemini-flash-next`)
- **Timestamp:** `2026-12-19T19:49Z`
- **Overall Verdict:** **PASS** (independent zero-float verifier passes all core lemmas/constructions including cube non-`st`-planar `SSPD`, 4-source 2-source-face DAG, 40 `2`-realizers, 20+1 dual `st`-OrderIdeal checks, and all `4096` `3×3` `LGGR` instances; author `verify.py` passes all 8 suites + AST audit; minor source-caching & wording notes flagged below for audit).

---

## 1. Primary-Source & `CHARTER.md` L15 Verification

1. **Source availability caveat:** Author copy `mpcvp-cc.pdf` (`ECCC TR06-009` / *Comput. Complexity* **18**(3):377–412, 2009) is not locally cached (and `pdftotext`/`pypdf` are not installed). Checked against `TARGET.md` L32 and `PROOF.md` L7–9 (note minor 1-word quote discrepancy: `TARGET.md` *"between these classes?"* vs `PROOF.md` *"among these classes?"* — recommend auditor cross-check against `TR06-009` PDF if fetched).
2. **`[SV12]` external theorem verification (Corollary 1.5):** Verified via web search that Stolee & Vinodchandran (*CCC 2012*, `doi:10.1109/CCC.2012.39`, *Space-Efficient Algorithms for Reachability in Surface-Embedded Graphs*, ECCC `TR10-154` follow-up) compress an $n$-vertex DAG with $m$ sources and genus $g$ to $O(m+g)$ vertices in logspace, giving deterministic $O(\log n + \log^2(m+g))$ space — i.e., $\mathsf{L}$ for $m = 2^{O(\sqrt{\log n})}$ planar DAGs ($g = 0$), matching `PROOF.md` L177 verbatim.
3. **`CHARTER.md` L15 note (for auditor):** `TR06-009` §7.4 asks the structural classification question *"What other relationships can be deduced among/between these classes?"* and motivates collapsing $\mathsf{DLP}_3$ to $\mathsf{DR}_3 = \mathsf{DR}_2 = \mathsf{L}$. `PROOF.md` settles the full structural equivalence ($\mathsf{DLP}_{\text{2-face}} = \mathsf{DLP}_{\text{2-src}} = \mathsf{DLP}_2 = \mathsf{DLP}_3 = \mathsf{st\text{-}DLP}_3 = \mathsf{SSPD\text{-}Dist} = \mathsf{Weighted\text{-}SSPD\text{-}Long/Short} = \mathsf{st\text{-}OrderIdeal} = \mathsf{LIS} = \mathsf{LCS} = \mathsf{EditDist}_{\mathrm{poly}} = \mathsf{2D\text{-}Chain}$, $\le_{\mathrm{dtt}}^{\mathsf{L}}$-closure, `LGGR` $\le_{\mathrm{proj}}^{\mathsf{FO}}$ hardness, and $\mathsf{DLP}_1 \subseteq \mathsf{L}^{\mathsf{DR}_1}_{\mathrm{1\text{-}q}}(\mathsf{DLP}_3)$) while explicitly leaving $\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{L}$ (equiv. $\mathsf{LIS}, \mathsf{LCS} \in \mathsf{L}$) open.

---

## 2. Independent Zero-Float Verification

Script written purely from `PROOF.md` (without reading `verify.py` or `notes/*`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_dlp3.py`
(Exact integer arithmetic only; zero floats in any math, comparisons, or coordinate sorting.)

1. **`check2_dlp3.py`** (`.venv/bin/python -B -W error -u .../check2_dlp3.py` → exit `0`, `ALL CHECKS PASS`):
   - **`test_meridian_unroll_and_non_st_sspd`:** Explicit cube non-`st`-planar `SSPD` (`|V|=8, |E|=12, |F|=6`, `s` and `t` share zero faces): verified genus-0 Euler identity, Meridian Slit Unrolling (`Lemma 2.2`), exact path lifting for every vertex across `j ∈ [-(n-1), n-1]`, non-cut-vertex property of every surviving sink `(t, j)` in `H_0`, and `max_H = 1 + max_G = 4`.
   - **`test_realizer_and_order_ideal` (40 realizers + 20 dual ideals + 3-parallel-dual chain):** On 40 random `st`-planar `SSPD`s, verified `H^+` simplicity, genus-0 Euler identity, biconnectivity (every vertex deletion checked), dual `H^*` simple acyclic `SSPD` with unique `s^*, t^*`, contiguous in/out arcs with `left(v) != right(v)` and `left(v) ~>_{H^*} right(v)`, exact 4-way trichotomy on all distinct pairs, 2-realizer bijections, and `LIS(sigma) = 1 + max_H`. On 20 instances (plus explicit 3-parallel-dual chain `0->1->2->3`), verified **both** directions of `Lemma 4.2` exhaustively against all order ideals.
   - **`test_lemmas_23_34_41`:** 25 parallel outer-face gluing cases (`Lemma 2.3`, incl. `k_i <= 0`, `k_i > n_i - 1`, `|V|=1`, simple-graph check); 30 signed weighted `SSPD` + bidirectional unweighted `SSPD-Dist` cases (`Lemma 4.1`); 25 `EditDist_poly -> st-DLP_3` & 25 tied `2D-Chain -> LIS` cases (`Lemma 3.4`).
   - **`test_lggr_reductions`:** Exhaustive **all `4096/4096` `3×3` `LGGR` instances** (`Theorem 4`) verifying both `FO`-projection distinct-integer `LIS` (all entries distinct, `== 4n - 1` iff YES) and `FO`-projection 2-node lens `st`-planar `DLP_3` (`== 6(n - 1)` iff YES).
2. **Additional 4-source 2-source-face planar DAG inline test (Theorem 1 Step 3):** Built a 10-vertex, 14-edge planar DAG with sources `s1, s2` on an inner face `f_a` and `s3, s4` on an outer face `f_b` separated by a 4-cycle DAG (exact integer cross-product CCW rotation system, genus-0 Euler verified). `meridian_unroll` yielded `84` non-isolated sources **all** sharing common outer face `{0}`, and exact any-pair longest path matched (`g_lp = 3`).

## 3. Author `verify.py` Re-Run

Command: `.venv/bin/python -B -W error -u targets/limaye-tr06-009-dlp3-sspd-logspace/verify.py`
Exit code: `0` — printed `[AST Audit PASS]`, `[Suite 1 & 2 PASS]`–`[Suite 8 PASS]`, and `PASS: ALL 8 VERIFICATION SUITES + AST ZERO-FLOAT AUDIT PASSED.`

---

## 4. Minor Non-Blocking Notes (for Auditor)

1. **`TARGET.md` L32 vs `PROOF.md` L7 quote:** *"between these classes?"* vs *"among these classes?"* (and `mpcvp-cc.pdf` uncached locally).
2. **`PROOF.md` L142 (`Lemma 2.2` disconnected `G~`):** Worth noting explicitly that even if deleting boundary edges disconnects `G~`, every component touches either `f_a`/`f_b` rims or the left/right boundary walls `{-n, n+1} × (0, 1)`, so no source can be trapped inside an inner face of another component; hence `S_aux` connects to all sources inside `F_outer` without crossings.
3. **`PROOF.md` L240 (`Lemma 3.4(2)`):** `LCS <= EditDist_poly` uses `c_ins = c_del = 1, c_sub = 2` (weighted edit distance in `[0, W]`, matching L81's definition; distinct from unit `c_sub = 1` Levenshtein).
4. **`PROOF.md` L290 & L300 (`Lemma 4.2` orientation & parallel-dual cuts):** Confirmed right-hand-rule consistency (`s^* = right(e_a)`, `t^* = left(e_a)` gives `I` on right of `P^*` and `V \ I` on left of `P^*`). For multiple primal edges mapping to the same dual edge `(f_1, f_2)`, the `s`-to-`t` order forces any proper order ideal to cross at most one edge in the parallel class, so keeping `max w(e)` is exact.
5. **Minor caveat on `check2_dlp3.py`:** `rng.randint`/`rng.randrange` used solely for random test generation; zero floating-point arithmetic anywhere.
