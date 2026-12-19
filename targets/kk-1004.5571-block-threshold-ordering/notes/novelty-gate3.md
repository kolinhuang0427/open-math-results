# Gate 3 Final Novelty Receipt — `kk-1004.5571-block-threshold-ordering`

- **Checked UTC:** `2026-12-12T01:11:30Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior disproofs of Kowshik–Kumar's block computation optimality conjecture or zero-error `C(AND) < 3/2` across all checked sources)
- **Exact Statement:** Kowshik & Kumar (`arXiv:1004.5571v1`, *ISIT 2010*, §II Conjecture; restated in `arXiv:1105.1242v1` §IV Conjecture, *IEEE J. Sel. Areas Commun.* Apr 2013, `doi:10.1109/jsac.2013.130403`): explicit 4-round, prefix-free, zero-error interactive protocol on pairs beating $\frac{3}{2}$ at rate $\frac{52 - 3\log_2 3}{32} = \frac{3}{2} - \frac{\log_2(27/16)}{32} \approx 1.476410$ (finite $N = 214$), strictly ordered $(2/5, 9/20)$, all $n \ge 2, 0 \le k \le n - 1$, and refuting `1105.1242` eq. (`block_lower_bound`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files across `watch/snapshots/` incl. Sweep 284 `github/`):**
   - Terms: `"1004.5571" "1105.1242" "jsac.2013.130403" "Kowshik" "symmetric Boolean" "block computation" "communication complexity of symmetric"` -> `10` unrelated lines (`TR26-325` multiparty PSM, `AI-Has-Taste` cubic monomial rotation symmetric, `arpe` sibling `IIS-C-4014`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1004.5571" "1105.1242" "Kowshik" "130403"` -> first three empty `{}`; `130403` returns 1 unrelated report (`e969f87a0a97`). **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `kowshik|1004\.5571|1105\.1242|1\.476|block.*threshold` -> `1` unrelated hit (`TR26-330`, depth-2 threshold circuits). **0 collisions.**
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:"zero-error" OR all:"zero error") AND all:"AND" AND (all:interactive OR all:collocated) AND (all:block OR all:Huffman OR all:rate)'` -> `6` total results; top hits unrelated (`2608.04173v1` DNN fault tolerance, `2607.21517v2` Shannon capacity of odd cycles). **0 collisions.**
5. **Citation Counts & Abstracts (live Crossref / OpenAlex):**
   - **`doi:10.1109/jsac.2013.130403` (*IEEE JSAC* Apr 2013):** `CR=20`, `OA=23` (unchanged since Gate 2, which resolved `22/22` OC citers).
   - **`doi:10.1016/j.dam.2025.07.039` (Ünlüyurt 2025 review):** `CR=2`, `OA=12`, empty OA abstract.
   - **`doi:10.1016/j.dam.2021.12.001` (Gkenosis et al. 2022 SBFE):** `CR=4`, `OA=12`, empty OA abstract.
   - **`arXiv:2510.16678` (Keles–Hellerstein 2025):** abstract verified — single-instance coin flipping (*Unanimous Vote*), orthogonal.
6. **Live GitHub Search (`gh search code`):**
   - `'"1004.5571"'` -> only `arxiv_meta` dump.
   - `'"1105.1242" "AND"'`, `'"jsac.2013.130403"'` -> `0` hits.
7. **Web Search (`google_search`, 4 queries):**
   - `"zero-error" "AND" "interactive" "rate" "1.47" OR "1.48" OR "1.476" OR "27/16" OR "log 3"`
   - `"Kowshik" "Kumar" "1.5" OR "3/2" "AND" "optimal"`
   - `"zero-error" "symmetric Boolean" "block" "collocated" OR "broadcast" "AND"`
   - `"Orlitsky" "AND" "zero-error" "interactive" "3/2" OR "1.5" OR "1.47"`
   - Result: **0 prior disproofs** (surfaces only `arXiv:0911.3347`, Kowshik–Kumar's earlier worst-case paper).

## Uncovered Gaps

- Full texts of paywalled `Ünlüyurt (2025)` (`10.1016/j.dam.2025.07.039`) and `Gkenosis et al. (2022)` (`10.1016/j.dam.2021.12.001`) have empty OA abstracts and were not read in full; `S2` returned HTTP 429 in Gate 2.
- Note `TARGET.md` already corrected to *IEEE JSAC* Apr 2013 (`doi:10.1109/jsac.2013.130403`), and `AUDIT.md` Pass-2 PASS (`0` blocking, `0` minor defects).
- Scope note: single-instance $N = 1$ `1004.5571` Theorem 1 and the single-instance DP equality for $\mathcal{C}_L$ remain true/unaffected.
