# Independent Zero-Float & CP-SAT Verification (`check-3`)

**Target:** `targets/cfvl-1109.4729-firefighter-planar/`  
**Verdict:** **PASS** (zero blocking gaps, zero mathematical flaws; 1 tiny harmless runtime nit at `PROOF.md` L146: `\sum_q |V(\widehat{H}_q)| = O(k |V(\widetilde{G}_t)|)` gives `O(k^3 |V(\widetilde{G}_t)|)` total dual-tree construction time rather than `O(k^2 |V(\widetilde{G}_t)|)`, still completely swallowed by `2^{O(k^3 log k)}`)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1109.4729`, `maxprotect`, `cygan fomin`, `firefighter planar`).
- **`tools/.arxiv_cache/eprint/1109.4729/conclusion.tex` L4–6:** Exact verbatim match (*"While `MAXPROTECT` is also in FPT parameterized by `k` and the treewidth, we do not know if the problem is in FPT on planar graphs, and leave it as an open problem."*).
- **Scope exclusions (`TARGET.md` L35, `PROOF.md` L238–242):** Honestly excludes Open Problems 2–3 (`2^{o(n)}` on planar/outerplanar, `2^{o(k)} n^{O(1)}` on trees), non-minor-closed bounded local treewidth (e.g., bounded degree), `2^{O(k)}` optimization, and kernelization; explicitly credits `Cygan et al. (ACM TALG 2021, arXiv:1810.06864v3)` Thm. 1.1 / Lem. 2.3 (and `Eppstein 2000` / `Bodlaender 1996` for Theorem 2).
- **Coverage note:** Verified locally against `arXiv:1109.4729v1` (`conclusion.tex`).

## 2. Independent Zero-Float & CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `1109.4729v1` and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/cfvl-1109.4729-firefighter-planar/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 1 (`(L1)-(L4)` local characterization):** `26/26` exact matches between literal round-by-round `MAXPROTECT` brute force and exact CP-SAT `(L1)-(L4)` optimization (`P4`, `C6`, `2x4`/`3x3` grids, octahedron, disconnected, `wheel6`, `k = 0..3`), with every extracted strategy literally simulated.
- **Lemma 2 (planar dual spanning-tree TD bound `tw <= 3R`):** Exact Euler-simple triangulations on `3x4`, `4x4`, and `3x6` grids verified all 3 tree-decomposition axioms (`vertex coverage`, `edge coverage`, `running intersection`) and `width <= 3 R`.
- **Lemma 5 (double-layer Baker shifting `D = 4k + 2`):** Verified on `3x16` grid with contracted independent `Z_t` vertices (`k = 1, 2`, all `2k + 1` residues): pairwise disjoint `\mathcal{D}_r` partitioning `L_{>= k+1}`, `Z_t` never deleted, complete slab disconnection across distinct `I_q`, and every `z_c in Z_t \cap \mathcal{D}_r` adjacent to at most one `I_q`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L30–65 (Lemma 1):** Sound (`\widetilde{B}_i = \bigcup_{j<=i} L_j`, `P_{i+1} \cap \widetilde{B}_i = empty`, shifted schedule `r_a >= a` preserves validity and saved set).
- **L73–87 (Lemma 2):** Sound (`|E(T^*)| = |V((C^+)^*)| - 1`, Jordan-curve fundamental-cycle proof of running intersection).
- **L93–117 (Lemmas 3–4):** Sound (compact `(k, k)`-unbreakable TD preserves subsets, `|E(T)| <= n`, `\sum |\beta(t)| <= (k+1)n`, contracted `\widetilde{G}_t` is a connected simple minor).
- **L123–146 (Lemma 5):** Sound (backwards `(L3)` walk hits `R_0(t)` in `<= k - 1` steps; `Z_t` independent; `tw(H_r^{(0)}) <= 15k^2 + 6k`; `tw(H_r^{(q)}) <= 12k^2 + 9k <= 15k^2 + 6k`; harmless L146 `O(k^2)` vs `O(k^3)` construction-time nit).
- **L152–228 (Lemma 6 & Theorems 1–2):** Sound (`|\mathrm{Prof}_k| <= 2^k(3k+1)^k`; `R_{used}` enforces global round disjointness across `FORGET`/`JOIN`/`\sigma(t)`; `\omega` OR-propagation handles `L3` witnesses across `X \setminus X_r^{del}`, `Z_t`, and `\sigma(t)`; separation `((C_s \setminus S^*) \cup P^*, S^*)` has order `<= k` so `(k, k)`-unbreakability yields `|E^*| <= 2k`, pigeonhole selects `r^*` among `2k + 1` disjoint double-layers; `Theorem 2` extends verbatim via `Eppstein 2000` + `Bodlaender 1996`/`Korhonen 2021`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/cfvl-1109.4729-firefighter-planar/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`30/30` Lemma 1, `4` Lemma 2 grids/polyhedra, `11` end-to-end nice-TD Baker-shifting DP executions across Case I, Case II, `k=3` octahedron with `\mu=1` witness crossing, and `k=0,1`/disconnected corners).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.
