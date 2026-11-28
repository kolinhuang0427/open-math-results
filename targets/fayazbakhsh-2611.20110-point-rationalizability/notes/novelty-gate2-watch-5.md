# Novelty Gate 2 Receipt (`watch-5`) — `targets/fayazbakhsh-2611.20110-point-rationalizability/`

- **Verdict:** **PASS (Gate 2 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T09:10:05Z`–`2026-11-28T09:10:42Z`
- **Target:** Mojtaba Fayaz-Bakhsh and MohammadAmin Fazli, *"Who Observes Whom: Network Rationalizability and Its Complexity"*, `arXiv:2611.20110v1` (`cs.GT, cs.CC, cs.MA, econ.TH`, 2026-11-15), §7 (`network_rationalizability_v8.tex` L461) & §5 (`thm:empty`): `PSPACE`-completeness of two-player point-rationalizability membership on the empty network $\mathcal{R}(\Gamma, \emptyset)$.

## Checks Run
1. **Local snapshots (`tools/novelty_grep.py` across `1,417` files):** `6` lines across `3` files in `watch/snapshots/arxiv/*` (`2611.20110v1` index only); `0` settlements.
2. **arXiv / OpenAlex / Crossref / Zenodo / AIRR.SCIENCE:**
   - arXiv: `2611.20110v1` sole version.
   - OpenAlex `https://openalex.org/W7234907982`: `cited_by_count: 0`.
   - Crossref / Zenodo (`0`) / `airr.science/search` (`"2611.20110"`, `"rationalizability"`, `"Fayazbakhsh"` all `[]`): clear.
3. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.20110"`: arXiv JSON/feed mirrors (`cn-chat-arxiv`, `las-new-papers`, `innerca.github.io`) only.
   - `gh search code "point rationalizability"`: `RitinkarDB/eco-lean` (`NiceRationalizability.lean` static-game Lean defs), RSS, and bibtex false positives only.
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
4. **ECCC & Web (`search_web`):** `arXiv:2611.20110` preprint only (`0` prior `PSPACE`-completeness settlements for $\mathcal{R}(\Gamma, \emptyset)$).
