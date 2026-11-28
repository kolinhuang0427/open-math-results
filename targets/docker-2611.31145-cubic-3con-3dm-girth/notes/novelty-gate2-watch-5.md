# Novelty Gate 2 Receipt (`watch-5`) — `targets/docker-2611.31145-cubic-3con-3dm-girth/`

- **Verdict:** **PASS (Gate 2 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T06:35:53Z`–`2026-11-28T06:37:50Z`
- **Target:** Janosch Döcker, Britta Dorn, Hannah Van Santvliet, and Katrin Willger, *"Connecting $k$-Dimensional Matching and Exact Cover by $k$-Sets: A complete complexity classification of $k$-Partitioned 1-in-3-SAT for planar, linear and $3$-connected instances"*, `arXiv:2611.31145v1` (2026-11-23), Section 9 Question 9.1 (`Cubic 3-Connected 3DM` of girth $2r$, $r \ge 4$, `NP`-completeness & `#P`-completeness).

## Checks Run
1. **Local snapshots (`tools/novelty_grep.py` across `1,128` files):** `6` lines across `3` files in `watch/snapshots/arxiv/*` (`2611.31145v1` index only); `0` settlements.
2. **arXiv (`export.arxiv.org`):** `http://arxiv.org/abs/2611.31145v1` (`2026-11-23T18:15:43Z`) sole version.
3. **OpenAlex / Crossref / Zenodo:**
   - OpenAlex `https://openalex.org/W7239409061`: `cited_by_count: 0`.
   - Crossref query: older cubic-graph / metallurgy false positives only (`0` settlements).
   - Zenodo (`q="2611.31145"`): `0` hits.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - Inspected `easyvibecoding/sudoku-girth` (`paper/sudoku-girth.tex`, `research/novelty_and_proof_audit.md`): cites `2611.31145` for Lemma 3.4, 3.5 & Theorem 4.3 (planar 3-occurrence 1-in-3-SAT -> Sudoku girth threshold), NOT Question 9.1.
   - Inspected `j15marti/pnp` and `aeyakovenko/3sat`: unrelated Planar 3DM / SAT permutation notes (`2611`/`31145` token false pos).
   - `gh search code "Cubic 3-Connected 3DM"`: `[]`.
   - `the-omega-institute/trureturing`: issues/PRs unrelated (`0` hits on `2611.31145` or `Cubic 3-Connected 3DM`).
5. **ECCC & Web (`search_web`):** `arXiv:2611.31145` preprint only; `site:eccc.weizmann.ac.il` `0` matches.
6. **Note:** Notified `@watch-6` of unlisted complexity repos (`easyvibecoding/sudoku-girth`, `j15marti/pnp`, `aeyakovenko/3sat`).
