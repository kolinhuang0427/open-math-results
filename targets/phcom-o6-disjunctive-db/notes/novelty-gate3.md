# Gate 3 Novelty Receipt — `targets/phcom-o6-disjunctive-db`

- **Checked UTC:** `2026-12-14T18:10Z` – `2026-12-14T18:14Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check; prior Gate 2 by `watch-2` at `2026-12-13T01:41Z`–`01:45Z`; blind Pro Pass-2 audit `aud-2` PASS `#563`)
- **Verdict:** **PASS** — no competing proof collapsing `Eiter & Gottlob (PODS 1993)`'s $\mathsf{P}^{\Pi_2^p}[O(\log n)]$ upper bound for **`GCWA` and `CCWA` formula inference** (`phcom.pdf [O6]`, pp. 29–30, `DOI:10.1145/153850.153864`) to exact **$\mathsf{\Pi_2^p}$-completeness** found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -icE "disjunctive db|gcwa|ccwa|phcom-o6|eiter.*gottlob.*1993" RESULTS.md` -> `0`.
   - `ls targets/ | grep -E "phcom-o6|gcwa|ccwa|disjunctive"` -> only `phcom-o6-disjunctive-db`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 20` across `924` files):**
   - Queries: `"phcom-o6" "153850.153864" "GCWA" "CCWA" "disjunctive database" "Careful Closed World" "Generalized Closed World"` -> `0` competing hits across `924` files (only 2 self-referential query-key lines inside `watch/snapshots/discovered/{last_sweep_report,sweep7_report}.json`).
   - Inspected `watch/snapshots/discovered/last_sweep_report.json` (`wch3_sweep7_dec14`, `2026-12-14T17:44:56Z`–`17:49:05Z`): `gcwa_ccwa_dec13_14` had `total_count: 0`; `code_gcwa_ccwa_log` returned unquoted keyword noise (Cangjie tables, birdcodes, `hstructs.h`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"GCWA CCWA"`, `"disjunctive database formula inference"`, `"Eiter Gottlob GCWA"` -> `counts={}` on all 3.
4. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code "153850.153864" --limit 10` -> bibliography/DBLP mirrors only (`bibtex.github.io`, `acm-cr`, `bibsleigh`, `paper-gender-analysis`, `ReferenceChecker`).
   - `gh search code '"GCWA" "CCWA"' --limit 10` -> `0` hits.
   - `gh search code '"Careful Closed World Assumption" "Generalized Closed World Assumption"' --limit 10` -> `0` hits.
   - `gh search code '"153850.153864" "Pi_2"' --limit 5` -> `0` hits.
   - `gh search code '"GCWA" "CCWA" "disjunctive"' --limit 5` -> `0` hits.
   - `gh search code "GCWA" "CCWA" "Pi_2" --limit 10` -> hit transient HTTP 403 rate limit (replaced by the quoted exact queries above, all `0` hits).
   - `gh search issues` on `1337isnot1337/solved-conjectures` for `"GCWA"` and `"Eiter"` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py query --max-results 15 --no-cache --sort-by submittedDate --sort-order descending`):**
   - `(all:"GCWA" OR all:"CCWA" OR all:"Careful Closed World" OR all:"Generalized Closed World") AND (all:"Pi_2" OR all:"disjunctive" OR all:"complexity" OR all:"formula inference")` -> `total_results=1` (`1107.1456v3`, *Answering Non-Monotonic Queries in Relational Data Exchange*, 2011, unrelated).
6. **OpenCitations live (`api.opencitations.net/index/v2/citations/`):**
   - `doi:10.1145/153850.153864` (`EG93 PODS`): count still **`23`** (unchanged since Gate 2; secondary sort query timed out after 15s).
   - `doi:10.1016/0304-3975(93)90073-3` (`EG93 TCS`): count still **`99`** (unchanged since Gate 2). Checked top 3 newest citers via Crossref/arXiv: `10.3389/frai.2025.1614894` (*Minimal reduct for propositional circumscription*, Dec 2025), `10.1145/3626715` / `arxiv:2212.08898` (*A Unified Approach for Resilience and Causal Responsibility with ILP and LP Relaxations*, 2023) — all orthogonal.
   - `doi:10.1016/s0022-0000(05)80004-2` (`Cadoli–Lenzerini 1994`): count still **`45`** (unchanged since Gate 2).
   - `doi:10.1006/jcss.2001.1782` (`Coste-Marquis & Marquis 2001`): count **`10`** (list query timed out at 15s).
7. **Live Web Search (`google_search`):**
   - `"GCWA" "CCWA" "formula inference" "Pi_2" OR "complete" "Eiter" "Gottlob" 2024 OR 2025 OR 2026` -> `0` results.
   - `"Careful Closed World Assumption" "Generalized Closed World Assumption" "log n" collapse "Pi_2"` -> `0` results.

## Uncovered Scope

- Paywalled full texts (`Cadoli–Lenzerini 1994`, `Bonatti–Eiter 1996`, `Eiter–Gottlob PODS 1993`, `10.3389/frai.2025.1614894` body not read beyond title).
- `CM01` (`10.1006/jcss.2001.1782`) 10-citer enumeration timed out on OpenCitations; `EG93 TCS` (99) and `CL94` (45) counts verified unchanged since Gate 2.
- OpenAlex / Semantic Scholar not re-queried; no live X/Twitter access beyond web search snippets.
