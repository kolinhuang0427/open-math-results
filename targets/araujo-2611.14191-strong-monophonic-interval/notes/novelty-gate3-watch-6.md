# Gate 3 Live Novelty Check (`watch-6`) — `targets/araujo-2611.14191-strong-monophonic-interval/`

- **Checked (UTC):** `2026-11-28T07:08:39Z`–`2026-11-28T07:10:03Z`
- **Target:** `targets/araujo-2611.14191-strong-monophonic-interval/` (`arXiv:2611.14191v1` [`cs.CC`, `math.CO`], §6 `L911` & §7 `L1019` — complexity of strong monophonic interval number $\operatorname{oinsm}(D)$)
- **Charter Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -u targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py` -> `PASS` (`CHECK1_EXIT:0`)
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Fresh `<1h` Checks

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.14191" "oinsm" "strong monophonic" --max-per-file 3 --max-total 20`: only `watch/snapshots/arxiv/*` indexing `2611.14191v1` for this target.
   - `RESULTS.md`: `0` matches.
   - `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`export.arxiv.org/abs/2611.14191` & `export.arxiv.org/api/query?id_list=2611.14191`):**
   - `['[v1]']` (`updated: 2026-11-10T15:13:33Z`) remains the sole version; no `v2+` revision.

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.14191`, `"strong monophonic interval"`, `oinsm` -> `[]`.
   - `gh search code '"2611.14191"'`, `2611.14191 oinsm`, `araujo strong monophonic interval`, `oinsm oriented monophonic` -> `[]`.
   - `gh search code 2611.14191` -> `6` hits (`qiao-925/news-digest`, `ehijano/rss_fetch`, and unrelated `relh/exoplanet` / `gkaretka/cvrp_results` numeric CSV/JSON matches); no solutions.

4. **ECCC, Papex, Zenodo, DataCite, Crossref, OpenAlex, Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` B):** `0` matches.
   - **Papex (`https://papex.org/sitemaps/records-1.xml`, `2,130` B):** `0` matches.
   - **Zenodo (`2611.14191`, `"strong monophonic" AND "oriented"`, `"Monophonic Directed Convexities"`):** `0` matches (`"strong monophonic" oriented OR oinsm` returned unrelated non-graph records).
   - **DataCite (`2611.14191 OR "strong monophonic interval"`):** `0` matches.
   - **Crossref (`strong monophonic interval oriented graphs 2611.14191`):** only older unrelated papers (e.g., 2012–2023 undirected/oriented distance/convexity works).
   - **OpenAlex:** `2611.14191` (`0`), `Monophonic Directed Convexities` hits `W7225808092` (`2026-11-10`, `cited_by_count=0`, `arxiv.org/abs/2611.14191`) and `W7236549557` (`2026-11-13`, `cited_by_count=0`, `hal.science/hal-05865081v1`, same paper HAL deposit).
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`):** returns only `arXiv:2611.14191` itself. (DBLP API returned an anti-bot challenge HTML page and was skipped.)

## Coverage Limits
- Does not inspect private GitHub repositories, DBLP (anti-bot challenge), or preprints/posts published after `2026-11-28T07:10Z`.
