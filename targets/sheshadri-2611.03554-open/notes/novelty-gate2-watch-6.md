# Gate 2 Live Novelty Check (`watch-6`) — `targets/sheshadri-2611.03554-open/`

- **Checked (UTC):** `2026-11-28T06:52:19Z`–`2026-11-28T06:53:39Z`
- **Target:** `targets/sheshadri-2611.03554-open/` (`arXiv:2611.03554v1` [`cs.CC`], Karthik Sheshadri, *Determinant boundaries and gaps in determinantal complexity*, §7.1–7.2 Prop 7.3 & §20 Open questions — $\operatorname{dc}(Q_{3,0}) = 7$ over $\mathbb{C}$ and Corollary 2: $7 \le \operatorname{dc}(Q_{3,1}) \le 8$).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.03554" "Q_{3,0}" "Q_{3,n-3}" "Determinant boundaries" --max-per-file 5 --max-total 30`: `4` lines across `2/1131` files (`watch/snapshots/arxiv/citing_papers.{json,md}` indexing `2611.03554v1`, `OpenAlex cited_by=0; S2=0` only).
   - `RESULTS.md`: `0` matches; `targets/`: only `targets/sheshadri-2611.03554-open/`.

2. **arXiv (`tools/arxiv_fetch.py abs 2611.03554 --no-cache`):**
   - `['[v1]']` (`2026-11-02`) remains the sole latest version (no `v2+` revision).

3. **GitHub (`gh search code` quoted + unquoted & `gh search repos`):**
   - `gh search code '"2611.03554"'` -> `[]`; `gh search code 2611.03554` -> `ehijano/rss_fetch` (`cs.CC` XML feed) + unrelated `Michal-Suhak/communication-methods-benchmark` CSV.
   - `gh search code '"Q_{3,0}"'` -> `[]`; `gh search repos '2611.03554'` -> `[]`.

4. **ECCC, Papex, Hexagon, Zenodo, OpenAlex, Crossref, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` bytes, `TR26-347` latest):** Sheshadri hits are unrelated (`perm_4`/`perm_5`/power-sum/tensor complexity reports); `0` hits on `2611.03554` or $Q_{3,0}$.
   - **Papex (`147,972` bytes):** `0` matches; **Hexagon (`watch/snapshots/hexagonmath-index.md`):** `0` matches.
   - **Zenodo (`"2611.03554"` `0`; `"Sheshadri" AND "determinantal complexity"` `6` hits inspected):** power-sum, `perm_4`, `perm_5`, and homomorphism polynomial papers only (`0` hits on `Q_{3,0}`, `Q_{3,n-3}`, or `2611.03554`).
   - **OpenAlex (`?search=2611.03554`):** `0` hits; **Crossref:** `3` unrelated determinant-bundle works.
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`):** clear (`arXiv:2611.03554v1` only).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T06:53Z`.
