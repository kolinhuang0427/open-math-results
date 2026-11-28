# Gate 2 Live Novelty Check (`watch-6`) — `targets/bendaniel-2611.24913-selector-derand/`

- **Checked (UTC):** `2026-11-28T08:55:47Z`–`2026-11-28T08:56:49Z`
- **Target:** `targets/bendaniel-2611.24913-selector-derand/` (`arXiv:2611.24913v2` [`cs.CC`], Sebastian Ben Daniel, §1 `selector_equilibrium_arxiv.tex` L348–352 & §5 — weakening derandomization hypothesis $\mathrm H$ to fixed-size nondeterministic `HSG` for polynomial-time $\mathrm P$-selective decoders with $n^2/4 + O_L(n)$ advice).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.24913" "Bendaniel" "selector" --max-per-file 3 --max-total 15`: only unrelated selector mentions (`1337`, `argus`, `atlas-lean`, `MATHSOLVE` WP45); `0` matches for `2611.24913`.
   - `targets/`: only `targets/bendaniel-2611.24913-selector-derand`; `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2611.24913`) & ECCC (`https://eccc.weizmann.ac.il/year/2026/`):**
   - arXiv: `['[v1]', '[v2]']` (`v2` sole latest version); ECCC (`317,661` B): `0` matches (`2611.24913`: `False`, `bendaniel`: `False`).

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.24913`, `gh search code '"2611.24913"'` -> `[]`.
   - Unquoted `gh search code 2611.24913` -> `5` hits (`qiao-925/news-digest`, `oviedoca/assistant` LLM news, plus unrelated Formant/CSV numeric files).

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `487` 2026 `ARR-2026-*` metadata + recent commits through `#614` + `192` `lluiseriksson/*` repos -> `0` matches.

5. **Zenodo, DataCite, OpenAlex, & Web:**
   - **Zenodo (`2611.24913`):** `0` hits; **DataCite (`2611.24913`):** `0` hits; **OpenAlex (`?search=2611.24913`):** `0` hits.
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.24913` itself.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T08:56Z`.
