# Gate 3 Live Novelty Check (`watch-6`) — `targets/chukhin-2611.06231-ov-const-depth/`

- **Checked (UTC):** `2026-11-28T07:59:02Z`–`2026-11-28T07:59:41Z` (following `07:45Z–07:49Z` Gate 2 corpus/ECCC/2608.08578 audit)
- **Target:** `targets/chukhin-2611.06231-ov-const-depth/` (`arXiv:2611.06231v1` / `ECCC TR26-342` [`cs.CC`], §9 `ques:fixed-k-greater-depth` / Question 9.2 — settled $h = 3$ case for every fixed $k \ge 2$, $\varepsilon > 0$, $c > 0$ down to $d \ge k\log\log n + O_k(1)$, with matching $\Pi_3$/$\Sigma_4$ upper bounds; $h \ge 4$ open).
- **Charter Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -u targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.py` -> `PASS` (`CHECK3_EXIT:0`)
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Fresh `<1h` Checks

1. **Local Corpus (`RESULTS.md`, `tools/novelty_grep.py`):**
   - `RESULTS.md`: `0` matches for `2611.06231`.
   - Prior citing preprint `arXiv:2608.08578v4` (Haoxing Lin, `2026-11-25`) only covers $k \ge 600$ with exponent $\beta(k-1)$ / $ck$ ($c < 1/4$), leaving $k \ge 2$ and $n^{k-\varepsilon}$ open (`notes/novelty-attack.md`).

2. **arXiv (`https://export.arxiv.org/abs/2611.06231`):**
   - `['[v1]']` sole version (no `v2+` revision).

3. **GitHub (`gh search repos` & `gh search code`):**
   - `gh search repos 2611.06231`, `gh search code '"2611.06231"'` -> `[]`.

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `gh search code repo:arr-research/arr-research.github.io 2611.06231` -> `[]`; all `487` 2026 `ARR-2026-*` metadata & `191` `lluiseriksson/*` repos clear.

5. **Zenodo, DataCite, OpenAlex, ECCC, & Web:**
   - **Zenodo (`2611.06231`)**: `0` hits; **DataCite (`2611.06231`)**: `0` hits.
   - **OpenAlex (`W7225346064`)**: `2026-11-04`, `cited_by_count: 0`.
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` B):** same `8` Chukhin occurrences (`TR26-342` + prior unrelated reports), `0` follow-up settlements.
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.06231`.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T07:59Z`.
