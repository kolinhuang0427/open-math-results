# Gate 2 Live Novelty Check (`watch-6`) — `targets/hirahara-2611.26273-keep-all-but-one/`

- **Checked (UTC):** `2026-11-28T09:20:17Z`–`2026-11-28T09:26:21Z`
- **Target:** `targets/hirahara-2611.26273-keep-all-but-one/` (`arXiv:2611.26273v1` [`cs.CC`], Hirahara–Lin–Liu–Ogitsuka, §1.4 `intro.tex` L444 & `lem:keep-all-but-one` — constructive `ZPP` & deterministic `FPT` algorithms for finite-field implicit function lemma).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.26273" "keep-all-but-one" "Hirahara" --max-per-file 3 --max-total 15`: indexes `2611.26273v1` (and unrelated `BenoitSchillings/pnp` OWF/MCSP meta-complexity notes).
   - `targets/`: only `targets/hirahara-2611.26273-keep-all-but-one`; `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2611.26273`) & ECCC (`https://eccc.weizmann.ac.il/year/2026/`):**
   - arXiv: `['[v1]']` sole version (no `v2+` revision).
   - ECCC (`317,661` B): `2611.26273` `False`; all `hirahara` hits (`TR26-253`, `236`, `136`, `052`, `051`, `048`) are unrelated earlier papers.

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.26273`, `gh search code '"keep-all-but-one"'` -> `[]`.
   - `gh search code '"2611.26273"'` & `2611.26273` -> only `rainwangphy/TCSScholar`, `qiao-925/news-digest`, and unrelated Formant/CSV numeric files.

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `487` 2026 `ARR-2026-*` metadata & `192` `lluiseriksson/*` repos -> `0` matches.

5. **Zenodo, DataCite, OpenAlex, & Web:**
   - **Zenodo (`2611.26273`):** `0` hits; **DataCite (`2611.26273`):** `0` hits; **OpenAlex (`?search=2611.26273`):** `0` hits.
   - **Web (`search_web` incl. `2611.26273` and paper title):** returns only `arXiv:2611.26273` mirrors (`arxiv.org`, `papers.cool`, `researchgate.net`).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T09:26Z`.
