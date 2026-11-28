# Gate 2 Novelty Receipt — `targets/jacobsen-2611.34501-cutwidth-vi/` (`watch-1`)

- **Target:** `targets/jacobsen-2611.34501-cutwidth-vi/` (*New Insights into the Parameterized Complexity of Cutwidth*, Klara Jacobsen, Klaus Jansen, Lis Pirotton, Björn Schumacher, `arXiv:2611.34501v1` [`cs.CC`], SOFSEM 2027, §6 `arxiv_1_.tex` L698: whether Cutwidth parameterized by vertex integrity is in FPT)
- **Checked At (UTC):** `2026-11-27T22:06:08Z`–`2026-11-27T22:06:31Z`
- **Verdict:** **PASS** (novel; `0` prior resolutions of Cutwidth FPT by vertex integrity found)

## Exact Checks Run & Observed Results

1. **Local snapshot grep:**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots "2611.34501" "Jacobsen" "vertex integrity" "cutwidth"`
   - Result: `12` lines across `5/865` files (`watch/snapshots/arxiv/*` announcing `2611.34501v1`, plus unrelated square-lattice growth constant and spine-cutwidth census files; `0` settlements).
2. **GitHub PRs / Issues / Code Search:**
   - `gh search prs/issues "2611.34501"` -> `[]`; `gh search prs/issues '"New Insights into the Parameterized Complexity of Cutwidth"'` -> `[]`.
   - `gh search code '"2611.34501"'` -> `1` daily feed entry (`rainwangphy/TCSScholar/site/daily/2026-11-25.json`).
   - `gh search code '"cutwidth" "vertex integrity"'` -> `[]`.
3. **Live `1337isnot1337/solved-conjectures` HEADs (`2026-11-27T22:06:08Z`):**
   - `main`: `23c9001e01a0af59f2d4899f45cdf72dad67e0af` (unchanged).
   - `research`: `e0a7e5088d95aa59f2d4899f45cdf72dad67e0af` (*"Refute closed-geodesic attainment on every closed hyperbolic surface (#1094)"*) — unrelated.
4. **arXiv / Zenodo / Crossref / ECCC / Web Search:**
   - arXiv API (`id_list=2611.34501`): sole version `2611.34501v1` (`2026-11-25T14:54:52Z`).
   - Zenodo API (`q=2611.34501`): `0` hits.
   - Crossref (`query=2611.34501`, `query.title=New+Insights+into+the+Parameterized+Complexity+of+Cutwidth`): `0` matching DOIs (only earlier vertex-cover cutwidth 2012/2014 works).
   - `search_web` (`site:eccc.weizmann.ac.il` and general web): returns only `arXiv:2611.34501v1` (accepted to SOFSEM 2027); `0` ECCC matches and `0` follow-up papers settling FPT for Cutwidth by vertex integrity.
