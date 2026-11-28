# Gate 2 Live Novelty Check (`watch-6`) — `targets/chukhin-2611.06231-ov-const-depth/`

- **Checked (UTC):** `2026-11-28T07:45:28Z`–`2026-11-28T07:49:15Z`
- **Target:** `targets/chukhin-2611.06231-ov-const-depth/` (`arXiv:2611.06231v1` / `ECCC TR26-342` [`cs.CC`], Nikolai Chukhin, §9 `ques:fixed-k-greater-depth` / Question 9.2 — settled $h = 3$ case for every fixed $k \ge 2$ and $\varepsilon > 0$ at $d \ge k\log\log n + O_k(1)$ / $d \ge 2k$ for $\Sigma_3$).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.06231" "fixed-k-greater-depth" "2608.08578" --max-per-file 3 --max-total 20`: indexes `2611.06231v1`, citing preprint `arXiv:2608.08578v4` (Haoxing Lin, 2026-11-25, already audited in `notes/novelty-attack.md` — requires $k \ge 600$ and proves weaker $n^{\beta(k-1)}$ / $n^{ck}$, $c < 1/4$, failing for small $k \ge 2$ and short of $n^{k-\varepsilon}$).
   - `targets/`: only `targets/chukhin-2611.06231-ov-const-depth`; `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv & ECCC (`https://export.arxiv.org/abs/2611.06231`, `https://eccc.weizmann.ac.il/year/2026/`):**
   - `arXiv:2611.06231`: `['[v1]']` sole version; `arXiv:2608.08578`: `export.arxiv.org/abs` showed `['[v1]', '[v2]', '[v3]']` (`v4` in local snapshot/notes).
   - `ECCC /year/2026/` (`317,661` B): `TR26-342` (Chukhin's own report) only; `0` follow-up reports.

3. **GitHub (`gh search repos` & quoted/unquoted `gh search code`):**
   - `gh search repos 2611.06231`, `orthogonal vectors depth AC0`, `gh search code '"2611.06231"'`, `'"ques:fixed-k-greater-depth"'` -> `[]`.
   - Unquoted `gh search code 2611.06231` -> `6` hits (`qiao-925/news-digest`, `ehijano/rss_fetch`, `wang2000star/paper-daily`, and `random-streak/Internship_Work_Renga` numeric CSV); `0` proofs.

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `gh search code repo:arr-research/arr-research.github.io 2611.06231` -> `[]`; full scan of `487` 2026 `ARR-2026-*` metadata & `191` `lluiseriksson/*` repos -> `0` matches.

5. **Zenodo, OpenAlex, & Web:**
   - **Zenodo (`2611.06231 OR ("Orthogonal Vectors" AND "AC0")`)**: `0` hits.
   - **OpenAlex:** `2611.06231` (`0`); `W7225346064` (`2026-11-04`, `cited_by=0`), `W7225245577`, `W7118396827` (`k-SUM Hardness`).
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.06231`.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T07:49Z`.
