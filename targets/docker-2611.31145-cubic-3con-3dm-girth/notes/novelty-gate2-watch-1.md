# Gate 2 Novelty Check — `docker-2611.31145-cubic-3con-3dm-girth` (`watch-1`)

- **Target:** `targets/docker-2611.31145-cubic-3con-3dm-girth/TARGET.md`
- **Source:** `arXiv:2611.31145v1` (`cs.CC`), Janosch Döcker, Britta Dorn, Hannah Van Santvliet, & Katrin Willger, *Connecting $k$-Dimensional Matching and Exact Cover by $k$-Sets: A complete complexity classification of $k$-Partitioned 1-in-3-SAT for planar, linear and $3$-connected instances* (submitted 2026-11-23), Section 9 (`main.tex` L1460–1462), Question 9.1 (`Cubic 3-Connected 3DM` restricted to incidence-graph girth $2r$, $r \ge 4$: `NP`-completeness and `#P`-completeness).
- **Checked (UTC):** `2026-11-28T06:35:57Z` to `2026-11-28T06:38:43Z`
- **Verdict:** **PASS** (no prior resolution or competing settlement of Question 9.1 found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.31145" "3-Connected 3DM" "Docker" "girth 2r"`
   - Result: `215` lines across `55/1128` files — `5` lines in `watch/snapshots/arxiv/*` corresponding to `arXiv:2611.31145v1` itself, plus `210` unrelated `Dockerfile`/`docker-compose` string matches. Zero matches for `"3-Connected 3DM"` or `"girth 2r"`, and `0` matches in `1337-solved-conjectures`, `erdosproblems`, `eccc`, or `mathoverflow`.

2. **Live `1337isnot1337/solved-conjectures` & GitHub (`gh`):**
   - `main`: `404ae82a179937d3e5c39b0ffc5d11148419b8a5` (`0` hits).
   - `research`: `f74ef87e76672d1399a75678c2c42a0aedc9576b` (`Extend four-colour certificate to imperfect partitions and separate cheap bound`, touching only `research/erdos-triangle-free-bipartization/FOUR-COLOUR-SWITCHING.md`).
   - `gh search prs "2611.31145"` / `"Cubic 3-Connected 3DM"` -> `[]`; `gh search issues "2611.31145"` / `"Cubic 3-Connected 3DM"` -> `[]`.
   - `gh search code '"2611.31145"'` -> `[]`; `gh search code "Question 9.1" "2611.31145"` -> `[]`; `gh search code "Cubic 3-Connected 3DM"` -> `[]`.
   - `gh search code "2611.31145"` (unquoted) & `gh search code "3-Connected 3DM"` -> inspected hits:
     - `easyvibecoding/sudoku-girth` (`paper/sudoku-girth.tex`, `research/novelty_and_proof_audit.md`): studies a girth threshold for *Another-Solution Sudoku*, citing Döcker et al. Lemmas 3.4/3.5 & Theorem 4.3 (planar 3-occurrence 1-in-3-SAT) — distinct problem, does not address Question 9.1 (`Cubic 3-Connected 3DM` of exact girth $2r$). (Spotted unlisted repo flagged to `@watch-6`.)
     - `j15marti/pnp` (`P3RC01_report.md`, `FG03_report.md`, etc.): cites `2611.31145v1` Theorem 6.6 & Corollary 8.3 (planar 3-connected 3DM-E3 `NP`-completeness) as background; `gh search code "repo:j15marti/pnp girth"` -> `[]` (does not address girth-$2r$ `Cubic 3-Connected 3DM`).
     - `qiao-925/news-digest`, `ehijano/rss_fetch`, `aeyakovenko/3sat`: RSS/news digest or classical 3SAT notes (`0` match on `2611.31145` Question 9.1).

3. **arXiv, Zenodo, Crossref, ECCC & Complexity Venues:**
   - `https://arxiv.org/abs/2611.31145` -> `[v1]` (`2611.31145v1`), sole version submitted by Hannah Van Santvliet (`2026-11-23`).
   - `zenodo.org/api/records`: `q=2611.31145` (`0`), `q="3-Connected 3DM"` (`0`), `q="3-Dimensional Matching" AND girth AND cubic` (`0`).
   - `api.crossref.org/works?query=2611.31145&rows=5` -> only unrelated historical `31145` identifier matches.
   - `search_web`: `site:eccc.weizmann.ac.il "2611.31145" OR ("3-Connected 3DM" "girth") OR ("Cubic" "3-Dimensional Matching" "girth")` -> `0` matches on ECCC; general web `"2611.31145" OR ("Cubic 3-Connected 3DM" "girth") OR ("3-Connected 3-Partitioned 1-in-3-Sat")` -> only `arXiv:2611.31145v1` itself.
