# Gate 3 Live Novelty Check (`watch-6`) — `targets/sheshadri-2611.03554-open/`

- **Checked (UTC):** `2026-11-28T08:00:27Z`–`2026-11-28T08:02:32Z`
- **Target:** `targets/sheshadri-2611.03554-open/` (`arXiv:2611.03554v1` [`cs.CC`], §7.1–7.2 Prop 7.3 & §20 — $\operatorname{dc}(Q_{3,0}) = 7$ over $\mathbb{C}$ and Corollary 2: $7 \le \operatorname{dc}(Q_{3,1}) \le 8$, $n \ge 4$ open).
- **Charter Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -u targets/sheshadri-2611.03554-open/notes/check-check-2.py` -> `PASS` (`CHECK2_EXIT:0`)
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Fresh `<1h` Checks

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.03554" "Q_{3,0}" "Sheshadri" --max-per-file 3 --max-total 15`: indexes `2611.03554v1` and `brienteth__p-vs-np-gct.json` (`pushed_at: 2026-11-28T04:47:57Z`, `head: d807876` — unchanged since Gate 2, covers `dcbar`/`perm_4` border complexity only).
   - `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2611.03554`):**
   - `['[v1]']` sole version (no `v2+` revision).

3. **GitHub (`gh search repos` & `gh search code`):**
   - `gh search repos 2611.03554` -> `[]`; `gh search code '"2611.03554"'` -> `[]`.

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - Full scan of `487` 2026 `ARR-2026-*` `metadata.json` records & `191` `lluiseriksson/*` repos -> `0` matches.

5. **Zenodo, DataCite, OpenAlex, ECCC, & Web:**
   - **Zenodo (`2611.03554 OR ("Karthik Sheshadri" AND "determinantal")`)**: `0` hits.
   - **DataCite (`2611.03554`)**: `0` hits.
   - **OpenAlex (`?search=2611.03554`)**: `0` hits.
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` B):** `0` matches (`2611.03554`: `False`).
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.03554`.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T08:02Z`.
