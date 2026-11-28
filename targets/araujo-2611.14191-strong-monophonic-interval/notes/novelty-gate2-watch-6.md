# Gate 2 Live Novelty Check (`watch-6`) — `targets/araujo-2611.14191-strong-monophonic-interval/`

- **Checked (UTC):** `2026-11-28T06:47:07Z`–`2026-11-28T06:48:30Z`
- **Target:** `targets/araujo-2611.14191-strong-monophonic-interval/` (`arXiv:2611.14191v1` [`cs.CC`, `math.CO`], Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, and Rudini Sampaio, *The Monophonic Directed Convexities*, §6 L911 & §7 L1019 — complexity of strong monophonic interval number $\operatorname{oinsm}(D)$).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.14191" "oinsm" "strong monophonic" "Araújo" --max-per-file 5 --max-total 30`: `9` lines across `4/1131` files (`watch/snapshots/arxiv/*` indexing `2611.14191v1` and 2 unrelated `mathesis-papers` Araújo fractional-evolution / Brauer complete-mapping titles in `CATALOG.md`).
   - `RESULTS.md`: `0` matches; `targets/`: only `targets/araujo-2611.14191-strong-monophonic-interval/`.

2. **arXiv (`tools/arxiv_fetch.py abs 2611.14191 --no-cache`):**
   - `['[v1]']` (`2026-11-10`) remains the sole latest version (no `v2+` revision).

3. **GitHub (`gh search code` quoted + unquoted & `gh search repos`):**
   - `gh search code '"2611.14191"'` -> `[]`.
   - `gh search code 2611.14191` -> `6` hits (`qiao-925/news-digest`, `ehijano/rss_fetch`, unrelated `relh/exoplanet` and `gkaretka/cvrp_results` CSV/JSON).
   - `gh search code '"oinsm"'` -> `1` unrelated `shreyansh26/wordle-solver` CSV; `gh search repos '2611.2611.14191'` / `'2611.14191'` -> `[]`.

4. **ECCC, Papex, Hexagon, Zenodo, OpenAlex, Crossref, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` bytes, `TR26-347` latest):** `0` matches.
   - **Papex (`147,972` bytes):** `0` matches.
   - **Hexagon (`watch/snapshots/hexagonmath-index.md`):** `1` unrelated match (`2611.00862`, undirected monophonic-position colorings); `0` hits on `2611.14191` or `oinsm`.
   - **Zenodo (`"2611.14191"` `0`; `"monophonic" AND "oriented"` `3` inspected):** `3` unrelated audio/music records (`Pitch Spelling`, `BirdVox`, `KineScaper-EV`).
   - **OpenAlex (`?search=2611.14191`):** `0` hits; **Crossref:** `3` unrelated undirected monophonic works.
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`):** clear (`arXiv:2611.14191v1` only).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T06:48Z`.
