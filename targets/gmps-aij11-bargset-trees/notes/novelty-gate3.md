# Gate 3 Final Novelty Receipt — `gmps-aij11-bargset-trees`

- **Checked UTC:** `2026-12-12T03:56:30Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-2` per board `#667` / `#670`)
- **Verdict:** **`PASS`** (0 prior `coNP`-hardness or `P` results for `In-BargainingSet` on trees / bounded-treewidth graph games or MC-nets with binary-encoded weights across all checked live and snapshot sources)
- **Exact Target:** Gianluigi Greco, Enrico Malizia, Luigi Palopoli & Francesco Scarcello, *On the complexity of core, kernel, and bargaining set*, *Artif. Intell.* **175**(12–13):1877–1910 (Aug 2011), **`DOI:10.1016/j.artint.2011.06.002`** (§1.3 Table 3 Row 3, p. 6; `arXiv:0810.3136v3`).

## Sources & Exact Queries Checked

1. **Closed `gh search code` (post-cooldown):**
   - `"In-BargainingSet"` -> `[]` (`0` hits).
   - `"0810.3136"` -> `10` unrelated index/dataset/HTML files (`martinkoutecky/choco-atlas`, `GDMC2024`, `Citegeist`, etc. — **0 collisions**).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 457 files):**
   - `"In-BargainingSet" "bargaining set" "0810.3136" "artint.2011.06.002" "gmps-aij11" "diameter-3"` -> `0` lines across `0/457` files (`1.86s`).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv` & Fresh Web Search:**
   - `isitsolved`: `"In-BargainingSet"`, `"bargaining set"` -> both `{}`.
   - `ECCC 2026`: `bargaining|0810\.3136|Scarcello|Malizia` -> `0` hits.
   - `arXiv`: `(all:"bargaining set" AND (all:"tree" OR all:"treewidth" OR all:"graph game"))` -> `1` (`0810.3136v3` itself).
   - `google_search` (3 queries incl. *Revue Économique 2020* bargaining-set survey, `1711.07310`, `Nov 2026` explained-variance games paper, `Megiddo 1978` tree games) -> **`0` prior resolutions**.
   - Companion `S2=50/50` title scan of `10.1016/j.artint.2011.06.002` (`gmps-aij11-mcnet-tw-exact/notes/novelty-gate2.md`, `#616`) -> **`0` hits**.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `4` OA-only non-S2 citers (`OA=54` vs `S2=50`) and paywalled full PDF bodies (`10.1016/j.artint.2015.12.005`, `10.1007/978-3-031-10989-8_15`, `10.1145/2692372.2692374`, `10.1016/j.artint.2019.103180`, `10.65109/wclp1756`).
- Explicitly excluded: unary/small-value weights, nonnegative-only edge weights (`w(i, j) < 0` is permitted in `AIJ 2011`), and exact completeness on trees (`coNP` vs `Π_2^p`). Not peer-reviewed and not Lean-checked.
