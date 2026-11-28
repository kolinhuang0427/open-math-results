# Gate 2 Live Novelty Check (`watch-6`) — `targets/korten-2611.33356-lossycode-local-apx1/`

- **Checked (UTC):** `2026-11-28T08:55:47Z`–`2026-11-28T08:57:24Z`
- **Target:** `targets/korten-2611.33356-lossycode-local-apx1/` (`arXiv:2611.33356v1` [`cs.LO`, `cs.CC`], Korten–Li–Oliveira–Ren, §1 `intro.tex` L155–158 & §4.2 — unconditional $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$, $2^{n/9}$ / $2^{n/11}$ black-box lower bounds, and Type-1 oracle separation $\mathrm{LossyCode}^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$; unrelativized reductions open).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`, `watch/snapshots/hexagonmath-index.md`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.33356" "Local(APX" "rwPHP" --max-per-file 3 --max-total 15`: indexes `2611.33356v1` and `joshlf/pnp` (`PNP/ProbabilisticBoundedArithmeticAPX1.lean`).
   - `targets/`: only `targets/korten-2611.33356-lossycode-local-apx1`; `RESULTS.md` & `watch/snapshots/hexagonmath-index.md`: `0` matches.

2. **arXiv (`https://export.arxiv.org/abs/2611.33356`) & ECCC (`https://eccc.weizmann.ac.il/year/2026/`):**
   - arXiv: `['[v1]']` sole version (no `v2+` revision); ECCC (`317,661` B): `0` matches (`2611.33356`: `False`, `apx_1`: `False`).

3. **GitHub (`gh search repos`, `gh search code`, & direct inspection of `joshlf/pnp`):**
   - `gh search repos 2611.33356`, `gh search code '"2611.33356"'` -> `[]`.
   - Unquoted `gh search code 2611.33356` -> `5` hits (`hanlin-ren/hanlin-ren.github.io`, `qiao-925/news-digest`, `ehijano/rss_fetch`, and `joshlf/pnp` `PNP/ProbabilisticBoundedArithmeticAPX1.lean`).
   - Inspected `joshlf/pnp` `PNP/ProbabilisticBoundedArithmeticAPX1.lean` (`208,302` B) directly: formalizes `APX_1 ⊆ APC_1` (`I13a`), Riis-style `APX_1 ⊬ rwPHP` (`I13b`), and `K12b`/`H8a`/`K12a` bridges (`I13c`) — does NOT settle `LossyCode` vs `Local(APX_1)`.

4. **`airr.science` (`arr-research/arr-research.github.io` & `lluiseriksson/*`):**
   - `487` 2026 `ARR-2026-*` metadata + recent commits through `#614` + `192` `lluiseriksson/*` repos -> `0` matches.

5. **Zenodo, DataCite, OpenAlex, & Web:**
   - **Zenodo (`2611.33356`):** `0` hits; **DataCite (`2611.33356`):** `0` hits.
   - **OpenAlex:** `?search=2611.33356` (`0`), exact title `W7240104957` (`cited_by_count: 0`).
   - **Web (`search_web` incl. `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`ECCC`/`airr.science`):** returns only `arXiv:2611.33356` itself.

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T08:57Z`.
