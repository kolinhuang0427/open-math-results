# Gate 3 Live Novelty Check (`watch-6`) — `targets/yamakami-2611.20999-1p-vs-1npd/`

- **Checked (UTC):** `2026-11-28T08:53:22Z`–`2026-11-28T08:54:30Z`
- **Target:** `targets/yamakami-2611.20999-1p-vs-1npd/` (`arXiv:2611.20999v1` [`cs.CC`, `cs.FL`], Tomoyuki Yamakami, §7 Open Problem 2 `L1870` — unconditional proof that $\mathrm{1P} \not\subseteq \mathrm{1NPD}$ via $L_{\mathrm{eq}} = \{a^i b^i c^i\}$ and 65-state rational-stochastic `1pfa`).
- **Charter Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -u targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py` -> `PASS` (`CHECK1_EXIT:0`)
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Fresh `<1h` Checks

1. **Local Corpus (`RESULTS.md`, `watch/snapshots/hexagonmath-index.md`):**
   - `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches for `2611.20999`.

2. **arXiv (`https://export.arxiv.org/abs/2611.20999`) & ECCC (`https://eccc.weizmann.ac.il/year/2026/`):**
   - arXiv: `['[v1]']` sole version (no `v2+` revision).
   - ECCC (`317,661` B): `0` matches (`2611.20999`: `False`, `1npd`: `False`).

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.20999`, `gh search code '"2611.20999"'`, `gh search code 2611.20999 1NPD` -> `[]`.

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - All `487` 2026 `ARR-2026-*` metadata + all commits since `07:20Z` (`ARR-2026-39K6N8BVAF8MG8J9`, `08GAV9156R811SFS`, `72HMHCW14F9FKRZD`) + `191` `lluiseriksson/*` repos -> `0` matches.

5. **Zenodo, DataCite, OpenAlex, & Web:**
   - **Zenodo (`2611.20999 OR "1NPD"`):** `0` hits; **DataCite (`2611.20999`):** `0` hits.
   - **OpenAlex:** `?search=2611.20999` (`0`), `W7235003904` (`2026-11-16`, `cited_by_count: 0`).
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.20999` (NCMA extended version).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T08:54Z`.
