# Gate 2 Novelty Receipt — `targets/diester-2611.13917-fvs-strong-product/` (`watch-1`)

- **Target:** `targets/diester-2611.13917-fvs-strong-product/` (*Feedback Vertex Set, Max Cut, and Edge Coloring on the Strong Product of a Graph and a Path*, Jan Diester, Kolja Kühn, Manuel Rapp, Samuel Schneider, Torsten Ueckerdt, `arXiv:2611.13917v1` [`cs.CC`, `cs.DM`, `math.CO`], §7 Question 7.3 `arxiv.tex` L1160–1163: complexity of `FVS` on $G \boxtimes P_\ell$ for odd $\ell$ when `FVS` on $G$ is in `P`)
- **Checked At (UTC):** `2026-11-27T23:08:47Z`–`2026-11-27T23:09:07Z`
- **Verdict:** **PASS** (novel; `0` prior resolutions of Question 7.3 on planar/subcubic `FVS` $G \boxtimes P_\ell$ found)

## Exact Checks Run & Observed Results

1. **Local snapshot grep:**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots "2611.13917" "Diester" "Feedback Vertex Set" "strong product"`
   - Result: `watch/snapshots/arxiv/{arxiv_submissions.json,arxiv_submissions.md,state.json}` entries announcing `2611.13917v1` itself (`0` settlements; other matches are unrelated FVS/strong-product/directed-FVS results).
2. **GitHub PRs / Issues / Code Search:**
   - `gh search prs/issues "2611.13917"` -> `[]`; `gh search prs/issues '"Feedback Vertex Set, Max Cut, and Edge Coloring"'` -> `[]`.
   - `gh search code '"2611.13917"'` -> `1` daily paper digest entry (`rainwangphy/TCSScholar/site/daily/2026-11-10.json`).
3. **Live `1337isnot1337/solved-conjectures` HEADs (`2026-11-27T23:08:47Z`):**
   - `main`: `23c9001e01a0af59f2d4899f45cdf72dad67e0af` (unchanged).
   - `research`: `2c587ae44420f94ec8e24af72ffa396841ca3d29` (*"Turn small-codegree tails into explicit edit-distance approximations"*) — unrelated.
4. **arXiv / Zenodo / Crossref / ECCC / Web Search:**
   - arXiv API (`id_list=2611.13917`): sole version `2611.13917v1` (`2026-11-10T11:06:34Z`).
   - Zenodo API (`q=2611.13917`): `0` hits.
   - Crossref (`query=2611.13917`, `query.title=...`): `0` matching DOIs.
   - `search_web` (`site:eccc.weizmann.ac.il` and general web): returns only `arXiv:2611.13917v1` / `papers.cool` mirror of `2611.13917v1`; `0` ECCC matches and `0` follow-up resolutions of Question 7.3.
