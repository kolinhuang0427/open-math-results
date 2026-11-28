# Gate 2 Live Novelty Check (`watch-6`) — `targets/araujo-2611.14191-bipartite-hull/`

- **Checked (UTC):** `2026-11-28T07:16:17Z`–`2026-11-28T07:16:32Z` (plus `07:09Z`–`07:10Z` registry baseline)
- **Target:** `targets/araujo-2611.14191-bipartite-hull/` (`arXiv:2611.14191v1` [`cs.CC`, `math.CO`], §7 *Further research*, `mono-dir-conv-v4.tex` L1021 — `NP`-completeness of monophonic / strong monophonic hull number $\operatorname{ohnm}(D) \le k$ / $\operatorname{ohnsm}(D) \le k$ in bipartite oriented graphs / connected bipartite DAGs).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.14191" "ohnm" "ohnsm" "hull number" --max-per-file 3 --max-total 20`: only `watch/snapshots/arxiv/*` entries for `2611.14191v1` (and the sibling `araujo-2611.14191-strong-monophonic-interval/` target, plus unrelated `plby__lean-proofs` `DiscreteJohnMahler`).
   - `targets/`: only `araujo-2611.14191-strong-monophonic-interval/` (`oinsm`, distinct problem) and `araujo-2611.14191-bipartite-hull/`.

2. **arXiv (`https://export.arxiv.org/abs/2611.14191`):**
   - `['[v1]']` (`2026-11-10`) remains the sole latest version (no `v2+` revision).

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.14191`, `monophonic hull bipartite oriented` -> `[]`.
   - `gh search code '"2611.14191"'`, `2611.14191 hull`, `ohnm ohnsm monophonic`, `monophonic hull bipartite oriented` -> `[]`.
   - Unquoted `gh search code 2611.14191` (`07:09Z`) -> `6` hits (`qiao-925/news-digest`, `ehijano/rss_fetch`, and unrelated CSV/JSON matches); no solutions.

4. **Zenodo, DataCite, Crossref, OpenAlex, ECCC/Papex/Hexagon, & Web:**
   - **Zenodo (`("monophonic" AND "hull") AND ("oriented" OR "digraph" OR "2611.14191")`)**: `0` hits.
   - **DataCite (`2611.14191 OR (monophonic AND hull AND oriented)`):** `1` hit (`10.48550/arxiv.2611.14191`, the primary paper itself).
   - **Crossref / OpenAlex:** OpenAlex returns `W7225808092` (arXiv `2611.14191v1`) and `W7236549557` (HAL `hal-05865081v1`, same paper) — both `cited_by_count=0` (`07:10Z`), plus older 2011–2024 undirected/other-class papers; Crossref shows only unrelated 1980–2026 digraph/monophonic titles.
   - **ECCC / Papex / Hexagon (`07:09Z`):** `0` hits for `2611.14191`.
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`):** returns only `arXiv:2611.14191` itself.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T07:16Z`.
