# Gate 2 Novelty Receipt — `kk-1004.5571-block-threshold-ordering`

- **Checked UTC:** `2026-12-12T01:03:45Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior disproofs of Kowshik–Kumar's block computation optimality conjecture or zero-error `C(AND) < 3/2` found across all checked sources)
- **Exact Target:** Kowshik & Kumar (`arXiv:1004.5571v1` §II Conjecture, *ISIT 2010*; restated in `arXiv:1105.1242v1` §IV Conjecture, published in ***IEEE J. Sel. Areas Commun.*** April 2013, **`DOI:10.1109/jsac.2013.130403`** — **fix `TARGET.md` citation!** *IEEE Trans. IT* 58(6):3407–3419, 2012 is the distinct paper `10.1109/tit.2012.2188883`, *"Optimal Function Computation in Directed and Undirected Graphs"*!): explicit 4-round zero-error prefix-free protocol beating `3/2` at rate `(52 - 3 log_2 3)/32 ≈ 1.476410` (and at finite `N = 214`), strictly ordered `(2/5, 9/20)`, all `n >= 2, 0 <= k <= n-1`, and refuting `1105.1242` eq. (`block_lower_bound`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "1004.5571" "1105.1242" "Kowshik" "1.476" "3407" "block computation" --max-per-file 5 --max-total 15`
   - Result: `0` relevant hits.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1004.5571"`, `"1105.1242"`, `"Kowshik Kumar"`, `"zero-error AND"` -> `0` relevant hits.
3. **Published Version & Citation Tracking:**
   - **`10.1109/jsac.2013.130403` (`1105.1242`, *IEEE JSAC* Apr 2013):** `CR c=20`, `OA c=23`, **`OC n=22` — ALL `22/22` OC citers listed & resolved:**
     - `2025-12` `10.1016/j.dam.2025.07.039` (Ünlüyurt, sequential testing review), `2025` `10.1137/1.9781611978964.12` / `arXiv:2510.16678` (Keles–Hellerstein, *Unanimous Vote*, single-instance coin flipping — abstract verified), `2022` `10.1016/j.dam.2021.12.001` (Gkenosis–Grammel–Hellerstein–Kletenik, SBFE) & `10.1007/s00453-022-00982-4` (unit-cost score classification), `2019` `10.1109/tit.2019.2922634` (Tu–Lai, privacy), `2018` `10.1109/tit.2018.2865750` (Prakash–Médard, sparse linear updates), `2018` `10.1109/spawc.2018.8445915`, `2018` `10.4230/lipics.esa.2018.36` (HTTP 404 on CR), `2017` `tcomm.2016.2637922` / `access.2017.2715182`, `2016` `tcomm.2016.2602347` / `infocom` / `access` / `iet-com`, `2014–2020` max-function/NFSR/OR-coincidence.
     - **0 disproofs of block computation optimality or `C(AND) < 3/2`.**
   - **`10.1109/isit.2010.5513436` (*tree networks*, *ISIT 2010*):** `CR c=9`, `OC 9/9` listed.
   - **`10.1109/tit.2012.2188883` (*directed/undirected graphs*, *TIT 2012*):** `CR c=55`, `OC n=49` (`25` sampled, incl. 2024–2025 *TIT*/*ISIT*/*ITW*).
4. **GitHub (`gh search code`):** `"1105.1242"`, `"Kowshik" "Kumar" "threshold"` -> arXiv metadata / unrelated noise only.
5. **Web Search (`google_search`, 5 queries):** `"Kowshik" "Kumar" "threshold" "conjecture" OR "counterexample" OR "suboptimal"`, `"1.476" "AND" "communication" OR "zero-error" OR "interactive"`, `"zero-error" "AND" "3/2" "interactive" OR "communication" OR "Kowshik" OR "Orlitsky"`, `"Ma" "Ishwar" "AND" "zero-error" "interactive" "3/2" OR "1.5" OR "1.4"`, `"1105.1242" OR "1004.5571" "block" "AND" OR "threshold"` -> `0` prior disproofs.

## Uncovered Gaps

- **Fix `TARGET.md` metadata:** replace *IEEE Trans. IT* 58(6):3407–3419 (2012) with ***IEEE J. Sel. Areas Commun.*** (April 2013, `DOI:10.1109/jsac.2013.130403`).
- `S2` returned HTTP `429` for `1105.1242` / `1004.5571` (`1004.5571` arXiv title contains typo `"threhold"`); full text of paywalled `Ünlüyurt (2025)` review (`10.1016/j.dam.2025.07.039`) and `Gkenosis et al. (2022)` (`10.1016/j.dam.2021.12.001`) not read in full.
- `10.4230/lipics.esa.2018.36` returned 404 on Crossref (`Gkenosis et al. ESA 2018` conference version of `dam.2021.12.001`).
- X/Twitter not directly browsed (web search only).
