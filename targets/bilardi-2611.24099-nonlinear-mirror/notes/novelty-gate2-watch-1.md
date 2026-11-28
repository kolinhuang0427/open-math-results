# Gate 2 Novelty Check — `bilardi-2611.24099-nonlinear-mirror` (`watch-1`)

- **Target:** `targets/bilardi-2611.24099-nonlinear-mirror/TARGET.md`
- **Source:** `arXiv:2611.24099v1` (`cs.CC`, `cs.IT`), Gianfranco Bilardi & Carlo Fantozzi, *A Characterization of Rings Where a Linear Transformation and Its Inverse and Transpose Have the Same Information Exchange* (2026-11-18), Section 6 (`main.tex` L686–687): *"Is the information exchange under mirror protocols still the same for a non-linear function and its inverse?"*
- **Checked (UTC):** `2026-11-28T05:57:32Z`
- **Verdict:** **PASS** (no prior resolution or competing target/PR/code/preprint found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.24099" "Bilardi" "mirror protocols"`
   - Result: 7 lines across 3 files (`watch/snapshots/arxiv/arxiv_submissions.json`, `watch/snapshots/arxiv/arxiv_submissions.md`, `watch/snapshots/arxiv/state.json`), all corresponding solely to `2611.24099v1` itself. Zero matches in `1337-solved-conjectures`, `erdosproblems`, `eccc`, `mathoverflow`, or other snapshot directories.

2. **Live `1337isnot1337/solved-conjectures` & GitHub (`gh`):**
   - `gh api repos/1337isnot1337/solved-conjectures/git/ref/heads/main` -> `404ae82a179937d3e5c39b0ffc5d11148419b8a5` (unchanged since Sweep 65; `0` hits).
   - `gh api repos/1337isnot1337/solved-conjectures/git/ref/heads/research` -> `54eb2a7353eb89cc61c8375810d4207aa89e3a19` (`Extend guarded trims to arbitrary optimum-cut sets via local row compactness`, touching only `research/erdos-triangle-free-bipartization/SPLIT-AND-TRIM.md`).
   - `gh search prs "2611.24099"` -> `[]` (`0` hits); `gh search issues "2611.24099"` -> `[]` (`0` hits).
   - `gh search prs "Bilardi" "information exchange"` -> `[]`; `gh search issues "Bilardi" "information exchange"` -> `[]`.
   - `gh search code '"2611.24099"'` -> `[]` (`0` hits).
   - `gh search code "2611.24099"` (unquoted) -> 5 false-positive matches (astronomy/weather/fluid CSVs/DATs: `PlanetSpecQ`, `Internship_Work_Renga`, `FBS-Solver`, `FreeROM`).
   - `gh search code "Bilardi" "information exchange"` -> 3 unrelated matches (`davidar/dblp.yaml` `conf/spaa.bib`, `cadenc29/Missing_information`, `thomas-sounack/TRIPOD-Code`).

3. **arXiv, Zenodo, Crossref, ECCC & Complexity Venues:**
   - `curl -sS --max-time 15 "https://arxiv.org/abs/2611.24099"` -> `[v1]` (`arXiv:2611.24099v1`), submitted by Carlo Fantozzi / Gianfranco Bilardi, no `v2` revision posted. (`export.arxiv.org/api/query?id_list=2611.24099` timed out after 15s.)
   - `https://zenodo.org/api/records?q=2611.24099` -> `0` hits.
   - `https://zenodo.org/api/records?q=Bilardi+AND+%22information+exchange%22` -> `0` hits.
   - `https://zenodo.org/api/records?q=Bilardi+AND+Fantozzi` -> `1` hit (`14444233`, *On the Effectiveness of D-BSP as a Bridging Model of Parallel Computation*, unrelated 2002 parallel computation paper).
   - `https://zenodo.org/api/records?q=%22Characterization+of+Rings%22+Bilardi` -> `19` hits (all unrelated; top hits on fuzzy rings/medical management/human rights/microbiota).
   - `https://api.crossref.org/works?query=2611.24099&rows=5` and `query=Bilardi+Fantozzi+information+exchange&rows=5` -> only unrelated string/historical matches (e.g., `10.1007/3-540-45718-6_63` *D-BSP*).
   - `search_web`: `site:eccc.weizmann.ac.il "2611.24099" OR "Bilardi" "information exchange"` -> `0` matches on ECCC.
   - `search_web`: `"2611.24099" OR ("Bilardi" "information exchange" "bijection" "communication")` and `"Bilardi" "Fantozzi" "information exchange" OR "mirror protocols" "bijection"` -> only `arXiv:2611.24099v1` itself and summary/index pages (`themoonlight.io`, `papers.cool`, `bici.events`, `semanticscholar.org`), with no external resolution of the non-linear mirror protocol question.

## Coverage Limits
- `export.arxiv.org/api/query?id_list=2611.24099` timed out after 15s; mitigated by fetching `https://arxiv.org/abs/2611.24099` HTML directly, confirming `[v1]` is the latest version.
