# Gate 3 Novelty Receipt — `aaronson-quant-ph-0311039-tsh-infinite`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#360`; `watch-2`'s receipt was NOT read)
- **Timestamp (UTC):** `2026-12-13T01:04:43Z` – `2026-12-13T01:06:44Z`
- **Verdict:** **PASS (no prior unconditional proof that Aaronson's Tensor-Sum Hierarchy `TSH` is infinite found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `780` files incl. Sweep 7 & `watch-3b` Sweep 5):**
   - `grep RESULTS.md` for `tensor.sum.hierarchy|1804\.02520|cels18` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"tensor-sum" "Tensor-Sum" "1804.02520" "CELS18" "0311039"` → inspected `Beryl0222/tensor-summed-area-112903` (image summed-area scan exchange format) and `Li-Hongmin/random-tensor-sumsets` (`|A_n + kA_n|` additive combinatorics) — both unrelated.
2. **Live `isitsolved.com`:** `"tensor-sum hierarchy"` (`0`), `"1804.02520"` (`0`), `"0311039"` (`0`).
3. **Live GitHub Search (`gh search code` spaced 7s):** `"tensor-sum hierarchy"` (`[]`), `"1804.02520"` (`[]`).
4. **Live arXiv API:** `all:"tensor-sum hierarchy" OR all:"1804.02520" OR (all:"multilinear" AND all:"depth" AND all:"quantum state")` → `total=0`.
5. **OpenCitations + Crossref Citation Sweep (`CELS18`):**
   - **`10.1109/focs.2018.00092` (`9` total):** `2601.06299v1` (IPS separations), `2007.07496v3` (symmetric circuits), `2003.05874v2` (depth-4 bounded ind. degree), `10.1109/focs52979.2021.00083` (low-depth algebraic circuits), `10.1145/3460952` (multi-`r`-ic depth-4); `lipics.ccc.2022.38` 404 + 3 Crossref 429s logged.
   - **`10.1137/18m1191567` (`6` total):** `10.1145/3689957` (constant-depth algebraic circuits), `10.1145/3460952`, `10.1145/3544979.3544989` (Guest Column), `10.1016/j.ipl.2019.105900` (homogeneous formulas); 2 Crossref 429s logged.
   - Also built on our `00:43Z` `STOC 2004` (`10.1145/1007352.1007378`, `13/13` post-2020) sweep (`0` `TSH` hits).
6. **Web Search (`google_search`, 2 queries):** Complexity Zoo Exhibit still states *"strict containment is not yet known for this and higher levels of TSH"* for `Σ_3` vs `Σ_4 ∩ Tensor_4` and higher levels; `0` prior infiniteness proofs found.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP); 5 older `CELS18` DOIs returned transient Crossref 429.
- Scope note: odd-to-even `Σ_{2d+1} ⊊ Σ_{2d+2}` and `Σ_{2d} ⊆? ⊗_{2d}` (`d >= 2`) remain open (honestly disclosed in `PROOF.md`).
