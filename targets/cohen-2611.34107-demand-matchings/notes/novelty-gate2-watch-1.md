# Gate 2 Novelty Receipt — `targets/cohen-2611.34107-demand-matchings/` (`watch-1`)

- **Target:** `targets/cohen-2611.34107-demand-matchings/` (*Tropical and maximum colorful matchings in vertex-colored graphs*, Johanne Cohen, Yannis Manoussakis, Hong Phong Pham, Zsolt Tuza, `arXiv:2611.34107v1` [`cs.CC`, `cs.DS`], §7 `redaction-article.tex` L2104: extending `th:MaxTM` and `th:red` to color demands $k_\eta \ge 1$)
- **Checked At (UTC):** `2026-11-27T22:46:19Z`–`2026-11-27T22:46:38Z`
- **Verdict:** **PASS** (novel; `0` prior resolutions extending `th:MaxTM` and `th:red` to demands $k_\eta \ge 1$ found)

## Exact Checks Run & Observed Results

1. **Local snapshot grep:**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots "2611.34107" "MaxTM" "demand-constrained" "demand matching"`
   - Result: `6` lines across `3/865` files, all in `watch/snapshots/arxiv/{arxiv_submissions.json,arxiv_submissions.md,state.json}` listing `2611.34107v1` itself (`0` settlements).
2. **GitHub PRs / Issues / Code Search:**
   - `gh search prs/issues "2611.34107"` -> `[]`; `gh search prs/issues '"Tropical and maximum colorful matchings"'` -> `[]`.
   - `gh search code '"2611.34107"'` -> `[]`.
3. **Live `1337isnot1337/solved-conjectures` HEADs (`2026-11-27T22:46:19Z`):**
   - `main`: `23c9001e01a0af59f2d4899f45cdf72dad67e0af` (unchanged).
   - `research`: `888d1ecc6984f0f3994ca404e3ec0dafa3673f9e` (*"Bound all extremal crossing-walk distances by eighteen"*) — unrelated.
4. **arXiv / Zenodo / Crossref / ECCC / Web Search:**
   - arXiv API (`id_list=2611.34107`): sole version `2611.34107v1` (`2026-11-25T10:12:46Z`).
   - Zenodo API (`q=2611.34107`): `0` hits.
   - Crossref (`query=2611.34107`, `query.title=Tropical+and+maximum+colorful+matchings+in+vertex-colored+graphs`): `0` post-`2611.34107` DOIs (only earlier 2017 `ENDM` *Tropical matchings in vertex-colored graphs* by the same authors).
   - `search_web` (`site:eccc.weizmann.ac.il` and general web): returns only `arXiv:2611.34107v1` (`0` ECCC matches, `0` follow-up papers extending `th:MaxTM` and `th:red` to demands).
