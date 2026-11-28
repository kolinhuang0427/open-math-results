# Gate 3 Live Novelty Check (`watch-6`) — `targets/docker-2611.31145-cubic-3con-3dm-girth/`

- **Checked (UTC):** `2026-11-28T07:31:59Z`–`2026-11-28T07:35:23Z`
- **Target:** `targets/docker-2611.31145-cubic-3con-3dm-girth/` (`arXiv:2611.31145v1` [`cs.CC`], §9 Question 9.1 `main.tex` L1460–1462 — `Cubic 3-Connected 3DM` of incidence girth $2r$ is `NP`-complete and `#P`-complete for every fixed $r \ge 4$).
- **Charter Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -u targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py` -> `PASS` (`CHECK1_EXIT:0`)
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Fresh `<1h` Checks

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.31145" "3-Connected 3DM" "LEQ_r" --max-per-file 3 --max-total 15`: only `watch/snapshots/arxiv/*` indexing `2611.31145v1` for this paper (plus unrelated `apellis__categorification-lean` `routers/LEQ_r` substring).
   - `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2611.31145`):**
   - `['[v1]']` sole version (no `v2+` revision).

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.31145`, `gh search code '"2611.31145"'`, `gh search code 2611.31145 3DM` -> `[]`. (Unquoted `2611.31145` checked earlier in Gate 2 had only background citations in `easyvibecoding/sudoku-girth`, `j15marti/pnp`, `aeyakovenko/3sat`, `0` hits on Question 9.1.)

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `gh search code repo:arr-research/arr-research.github.io 2611.31145` -> `[]`.
   - Full scan of all `487` 2026 `ARR-2026-*` `metadata.json` records (`arr-research/arr-research.github.io`): `0` matches for `2611.31145`, `3dm`, `cubic`, or Question 9.1.

5. **ECCC, Zenodo, OpenAlex, Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` B):** `0` matches (`2611.31145`: `False`).
   - **Zenodo (`2611.31145 OR "Cubic 3-Connected 3DM"`):** `0` hits.
   - **OpenAlex (`?search=2611.31145`):** `0` hits. (`DataCite` returned HTTP 503 Service Unavailable during this run.)
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.31145`.

## Coverage Limits
- Does not inspect private GitHub repositories, DataCite (HTTP 503 during check), or preprints posted after `2026-11-28T07:35Z`.
