# Gate 2 Novelty Receipt — `jukna-2013-prob7.11-xor-or-gap`

- **Checked UTC:** `2026-12-12T02:50:09Z–02:51:50Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found stating or proving `XOR(A)/OR(A) → ∞` (on `Ð_n` or any other family) or resolving Jukna–Sergeev (2013) Problem 7.11 (`DOI:10.1561/0400000063`, §7 p. 109). Neither Tomar (`arXiv:2612.00720v5`), Zhao (`zenodo.24544731`), Weisz (`zenodo.24647533`), Cruz (`SeniorMars/ai-research`), nor Jain (`Swapnil-jain/mobius-x1`) mentions Problem 7.11, `OR`-circuits for `Ð_n`, or unbounded `XOR/OR` gaps.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"2612.00720"`, `"24544731"`, `"Problem 7.11"`, `"XOR/OR"`, `"XOR(A)/OR(A)"`, `"inner-product-kronecker"`, `"intersection matrix"`.
   - Result: 0 relevant hits.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"2612.00720"`, `"24544731"`, `"XOR/OR"`, `"Problem 7.11"`, `"intersection matrix"`, `"XOR circuit"`.
   - Result: 0 relevant hits.
3. **Direct Inspection of Key Nov–Dec 2026 Sources (Dependencies & Potential Overlaps):**
   - **`arXiv:2612.00720` (`tools/arxiv_fetch.py eprint 2612.00720`, tar extracted, `main.tex` & `main.bbl` grepped):** Full regex grep for `jukna|sergeev|7\.11|rectifier|intersection|\mathrm{OR}|\mathsf{OR}|XOR/OR|OR-circuit|lin-JS13`. `lin-JS13` is cited only for `1/2 N log N` OR/SUM/cancellation-free XOR on Sierpiński `Z_k` and rebalancing constructions (`lin:rem-volume`). **0 mentions** of Problem 7.11, `XOR/OR` gaps, or `OR(Ð_n) = O(n)`.
   - **`tejasvi/inner-product-kronecker-lean` (`gh api` README.md):** Companion Lean 4 formalization of `2612.00720` (189 statements; notes `v6` adds Section 6.7 / Appendix B on `E^NP` vs `SUM∘ETHR`/`SUM∘THR`, unformalized). No mention of `OR` circuits or Problem 7.11.
   - **Zhao (`DOI:10.5281/zenodo.24544731`, Nov 26, 2026):** Zenodo API description + PDF stream scan (`zhao.pdf`, 149 KB). Title/abstract cover rank-sensitive tensor-product transforms, fast subset convolution, and ranked zeta transforms (`Z_k`). 0 hits for `jukna`/`sergeev`/`rectifier`/`XOR/OR`/`OR-circuit` in decoded streams (note: CID font encoding limited plain-text extraction — see Uncovered Gaps).
   - **Weisz (`DOI:10.5281/zenodo.24647533`, Nov 29, 2026):** Zenodo API description — field descent for `(Z/3)^m` over `F_4` -> `F_2`. No mention of `OR` circuits or Problem 7.11.
   - **Cruz (`SeniorMars/ai-research/08-xor-circuit-lower-bound/xor-circuit-lower-bound.tex`, `gh api` raw):** Full grep for `jukna|sergeev|7\.11|rectifier|OR-circuit|XOR/OR|intersection` -> only 1 bibliography hit (Lupanov).
   - **Jain (`Swapnil-jain/mobius-x1`, `gh api` README.md):** `o(N log N)` XOR upper bound for `Z_k` (opposite direction — upper bound, not `XOR/OR` gap).
4. **JS13 Citation Tracking (reusing complete S2 list fetched in Gate 2 for Target #6, 43/43 citers of `10.1561/0400000063`, 2013–2026):**
   - Screened all 43 titles; none claim `XOR/OR → ∞` or solve Problem 7.11 (`unb-Ser25` *Math. Notes* 118:848–862, 2025 only proves `3N - o(N)` for `Z_k` over `GF(2)` and `4n - o(n)` / `5.5n - o(n)` for linear/Boolean operators).
5. **Web Search (`google_search`, 10 queries across 2 batches):**
   - Covered `"Problem 7.11" "Jukna" "Sergeev"`, `"XOR(A)/OR(A)"`, `2612.00720`, `24544731`, `"XOR" "OR" "disjointness matrix" "sqrt(log"`, `"intersection matrix" "XOR" "OR" "gap"`, `comment9.html` (Jukna's page confirms `XOR/OR gap remains unclear` and names `Ð_n` as a candidate), `Weisz 2026`, `Cruz 2026`, and `Sergeev 2025`.

## Near Misses Reviewed

- **Tomar (`arXiv:2612.00720v5` / `v6`) & Zhao (`zenodo:24544731`):** Prove `C_K(R_k), C_K(Z_k) = Ω(N√log N)` under Hypothesis F (`openai/math` #379), which the candidate target cites as a dependency. Neither author converts this to `XOR(Ð_n)/OR(Ð_n) → ∞`, nor proves `OR(Ð_n) = (4+o(1))n` (depth 4) / `(6+o(1))n` (depth 3), nor derives constant-depth `d=2,3,4` `XOR_d/OR_d` polynomial gaps.
- **Gashkov–Sergeev (2011, *J. Appl. Ind. Math.* 5(2):202–211):** Discusses `λ(n) = max L_∨/L_⊕` (`OR/XOR`, the *reverse* ratio!) and `λ^*(5) = 7/6`. Not `XOR/OR → ∞`.
- **Sergeev (2025, *Math. Notes* 118:848–862):** Unconditional `3N - o(N)` XOR lower bound for `Z_k`, `4n - o(n)` for an explicit linear operator (constant factor, not `→ ∞` vs `OR`).
- **Jukna–Sergeev (2013, Thm. 5.12):** `Ω(ln ln ln n)` depth-2 `XOR_2/OR_2` gap; unbounded depth explicitly left open in Problem 7.11.

## Uncovered Gaps

- **Note on `zhao.pdf` (`zenodo.24544731`):** PDF uses CID/ToUnicode font encoding and `pdftotext` is not installed on this VM, so pure-Python zlib stream extraction recovered only ~22.9 KB of ASCII text. Title/abstract and `2612.00720`'s citation confirm Zhao works on subset convolution and `Z_k`, not `OR`-circuits or Problem 7.11, but full PDF text was not read verbatim.
- **`gh search code`:** Still in shared HTTP 429 cooldown (~208s from 18:49Z); used `gh api` directly on the known repos (`tejasvi/inner-product-kronecker-lean`, `SeniorMars/ai-research`, `Swapnil-jain/mobius-x1`).
- **`arXiv:2612.00720v6`:** README of `tejasvi/inner-product-kronecker-lean` references an upcoming `v6` adding Section 6.7 (`E^NP` vs `SUM∘ETHR`/`SUM∘THR`) and Appendix B; neither touches `OR` circuits or Problem 7.11 per README.
- **Hypothesis F status disclosure:** The candidate's XOR lower bounds explicitly depend on Hypothesis F (`openai/math` #379) and `2612.00720v5` (unrefereed Dec 2026 preprint); this is documented in `TARGET.md` and left for the blind auditor.
