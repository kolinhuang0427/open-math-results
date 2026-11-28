# Gate 3 Live Novelty Check (`watch-6`) — `targets/araujo-2611.14191-bipartite-hull/`

- **Checked (UTC):** `2026-11-28T07:54:13Z`–`2026-11-28T07:57:57Z`
- **Target:** `targets/araujo-2611.14191-bipartite-hull/` (`arXiv:2611.14191v1` [`cs.CC`, `math.CO`], §7 *Further research* `mono-dir-conv-v4.tex` `L1021` — `NP`-completeness of $\operatorname{ohnm}(D) \le k$ and $\operatorname{ohnsm}(D) \le k$ on connected bipartite DAGs / bipartite oriented graphs; bipartite tournaments open).
- **Charter Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -u targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py` -> `PASS` (`CHECK1_EXIT:0`)
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Fresh `<1h` Checks

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.14191" "ohnm" "ohnsm" --max-per-file 3 --max-total 15`: only `watch/snapshots/arxiv/*` entries for `2611.14191v1`.
   - `RESULTS.md`: matches only the distinct sibling interval-number target `targets/araujo-2611.14191-strong-monophonic-interval/`.
   - `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2611.14191`):**
   - `['[v1]']` sole version (no `v2+` revision).

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.14191`, `gh search code '"2611.14191"'`, `gh search code 2611.14191 hull`, `gh search code monophonic hull bipartite oriented` -> `[]`.

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `gh search code repo:arr-research/arr-research.github.io 2611.14191` -> `[]`; full scan of `487` 2026 `ARR-2026-*` metadata (`arr_all2026_meta.json`) & `191` `lluiseriksson/*` repos -> `0` matches.

5. **ECCC, Papex, Zenodo, OpenAlex, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` B) & Papex (`2,130` B):** `0` matches (`hit: False`).
   - **Zenodo (`2611.14191 OR ("monophonic" AND "hull" AND "oriented")`)**: `0` hits.
   - **OpenAlex:** `W7225808092` (`2026-11-10`, `cited_by: 0`), `W7236549557` (`2026-11-13`, HAL `cited_by: 0`).
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.14191`.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T07:57Z`.
