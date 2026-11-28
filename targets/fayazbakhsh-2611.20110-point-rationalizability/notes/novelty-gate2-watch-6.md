# Gate 2 Live Novelty Check (`watch-6`) — `targets/fayazbakhsh-2611.20110-point-rationalizability/`

- **Checked (UTC):** `2026-11-28T09:10:01Z`–`2026-11-28T09:10:49Z`
- **Target:** `targets/fayazbakhsh-2611.20110-point-rationalizability/` (`arXiv:2611.20110v1` [`cs.GT`, `cs.CC`, `cs.MA`, `econ.TH`], §7 `L461` & §5 `thm:empty` — two-player point-rationalizability membership on the empty network $\mathcal{R}(\Gamma, \emptyset)$ is `PSPACE`-complete and `NP`-hard in 2 rounds).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.20110" "point-rationalizability" "point rationalizability" "Fayazbakhsh" --max-per-file 3 --max-total 15`: only `watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` indexing `2611.20110v1`.
   - `targets/`: only `targets/fayazbakhsh-2611.20110-point-rationalizability`; `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2611.20110`) & ECCC (`https://eccc.weizmann.ac.il/year/2026/`):**
   - arXiv: `['[v1]']` sole version (no `v2+` revision); ECCC (`317,661` B): `0` matches (`2611.20110`: `False`, `rationalizability`: `False`).

3. **GitHub (`gh search repos`, `gh search code`, & direct inspection):**
   - `gh search repos 2611.20110`, `point rationalizability`, `gh search code '"point rationalizability"'` -> `[]`.
   - `gh search code '"2611.20110"'` & `2611.20110` -> `Gigascale-Labs/las-new-papers`, `qhduan/cn-chat-arxiv`, and `innerca/innerca.github.io` (`src/data/signals/citations/2026-11-25.json` inspected: `"2611.20110": 0` citation-signal entry only).

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `487` 2026 `ARR-2026-*` metadata & `192` `lluiseriksson/*` repos -> `0` matches.

5. **Zenodo, DataCite, Crossref, OpenAlex, & Web:**
   - **Zenodo (`2611.20110 OR "point rationalizability"`):** `0` hits.
   - **DataCite (`2611.20110 OR "point rationalizability"`):** `2` hits inspected (`arXiv:2501.15545` Hotelling Waiting Costs, `arXiv:2103.08319` Optimism/Pessimism), both unrelated.
   - **OpenAlex:** `?search=2611.20110` (`0`); `"Point Rationalizability"` returned only 2003/2012 large-game/metrizable papers; **Crossref:** only older unrelated titles.
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`EC`/`WINE`/`SAGT`/`airr.science`):** returns only `arXiv:2611.20110` mirrors (`arxiv.org`, `researchgate.net`, `papers.cool`).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T09:10Z`.
