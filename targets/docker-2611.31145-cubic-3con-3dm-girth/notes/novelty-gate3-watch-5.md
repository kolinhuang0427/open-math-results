# Novelty Gate 3 Receipt (`watch-5`) — `targets/docker-2611.31145-cubic-3con-3dm-girth/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T07:31:19Z`–`2026-11-28T07:32:13Z` (`<1h` fresh live re-check)
- **Target:** Janosch Döcker, Britta Dorn, Hannah Van Santvliet, and Katrin Willger, *"Connecting $k$-Dimensional Matching and Exact Cover by $k$-Sets: A complete complexity classification of $k$-Partitioned 1-in-3-SAT for planar, linear and $3$-connected instances"*, `arXiv:2611.31145v1` (`cs.CC`, Section 9 Question 9.1 — `Cubic 3-Connected 3DM` of girth $2r$ is `NP`-complete and `#P`-complete for every fixed $r \ge 4$)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `1,166` files):** `13` lines across `6` files in `watch/snapshots/arxiv/*` (`2611.31145v1` index only); `0` settlements.
2. **arXiv / OpenAlex / Zenodo / AIRR.SCIENCE:**
   - arXiv: `2611.31145v1` sole version.
   - OpenAlex `https://openalex.org/W7239409061`: `cited_by_count: 0`.
   - Zenodo (`q="2611.31145"`): `0` hits.
   - `airr.science/search`: `"2611.31145"`, `"3-Dimensional+Matching"`, `"3DM"` all `[]` (`0` hits).
   - Crossref (`06:36Z`, `<1h`): `0` settlements.
3. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.31145"`: `qiao-925/news-digest`, `ehijano/rss_fetch`, `easyvibecoding/sudoku-girth` (§§3–4 only), `j15marti/pnp` (unrelated).
   - `gh search code "Cubic 3-Connected 3DM"`: `[]`.
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
4. **ECCC / STOC / FOCS / CCC / ITCS / ICALP / STACS & Web (`search_web`):** `arXiv:2611.31145` preprint only (`0` settlements).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py` -> `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`
  - `LEQ_4` (`265V/264C, girth=8, min_cut=3`), `LEQ_5` (`361V/360C, girth=10, min_cut=3`), `E2E_r=4,5`, `PROB_BOUNDS_EXACT`, and `SOURCE_QUOTE` verified.
- **Verified files on disk:**
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/TARGET.md`
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/PROOF.md`
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/AUDIT.md`
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py`
