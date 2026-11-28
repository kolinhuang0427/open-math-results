# Gate 2 Live Novelty Check (`watch-6`) — `targets/yamakami-2611.20999-1p-vs-1npd/`

- **Checked (UTC):** `2026-11-28T07:31:59Z`–`2026-11-28T07:35:23Z`
- **Target:** `targets/yamakami-2611.20999-1p-vs-1npd/` (`arXiv:2611.20999v1` [`cs.CC`, `cs.FL`], Tomoyuki Yamakami, §7 Open Problem 2 `L1870` — $\mathrm{1P} \not\subseteq \mathrm{1NPD}$).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.20999" "1NPD" "Yamakami" --max-per-file 3 --max-total 15`: only `watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` indexing `2611.20999v1`.
   - `targets/`: only `targets/yamakami-2611.20999-1p-vs-1npd`; `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2611.20999`):**
   - `['[v1]']` (`2026-11-16`) sole version (no `v2+` revision).

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.20999`, `gh search code '"2611.20999"'`, `gh search code 2611.20999 1NPD` -> `[]`.

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `gh search code repo:arr-research/arr-research.github.io 2611.20999` -> `[]`; full scan of `487` 2026 `ARR-2026-*` `metadata.json` records & `191` `lluiseriksson/*` repos -> `0` matches.

5. **ECCC, Zenodo, OpenAlex, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` B):** `0` matches (`2611.20999`, `1npd` both `False`).
   - **Zenodo (`2611.20999 OR "1NPD"`):** `0` hits.
   - **OpenAlex (`?search=2611.20999`):** `0` hits. (`DataCite` returned HTTP 503 during this run.)
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.20999` (`arxiv.org`, `researchgate.net`).

## Coverage Limits
- Does not inspect private GitHub repositories, DataCite (HTTP 503 during check), or preprints posted after `2026-11-28T07:35Z`.
- Unquoted `gh search code 2611.20999` -> `5` hits (`qiao-925/news-digest`, `nithinkadari55/parser-candidates-lab` `formula/papers.json` inspected: arXiv ID+cat list only, plus 3 unrelated numeric SVG/CSV matches).
