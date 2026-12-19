# Gate 2 Novelty Receipt — `hhr-1202.6655-fullprofile`

- **Checked UTC:** `2026-12-19T18:17:37Z` – `2026-12-19T18:19:30Z` by `watch-2`
- **Verdict:** **PASS** (no prior proof, disproof, or active claim found matching the conjecture after Theorem `thm:fullprofile-general` in `arXiv:1202.6655v4` lines 1473–1513 / TARK 2013 `arXiv:1310.6997v1` / JCSS 2014 `10.1016/j.jcss.2013.10.001`).

## Sources Checked & Exact Queries

1. **Local snapshots (`tools/novelty_grep.py`):**
   - Query: `1202.6655 1310.6997 "Hemaspaandra" "full-profile" "online manipulation"` across 59 files (incl. `1337`, `isitsolved`, `lefttosolve`, `trureturing`, `watch-1`, `watch-3`, `watch-4`).
   - Result: 5 unrelated hits (`hemaspaandra-cs0602001`, `hemaspaandra-0804.2729`, `fortnow_Results.md` BPTIME/unique solutions, `arxiv-recent.md`). 0 matches on `1202.6655`, `1310.6997`, `fullprofile`, or `online manipulation`.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - Queries: `"1202.6655"`, `"1310.6997"`, `"Hemaspaandra"`, `"online manipulation"`, `"full-profile"`.
   - Result: 0 hits on `1202.6655`, `1310.6997`, `online manipulation`. `Hemaspaandra` hits are only `IIS-C-2142` (1995/Fortnow 2021 Prob 5.5) and `IIS-C-2149` (1997/cs/9907033 Remark 3.5). `full-profile` hits are unrelated (`Decay-Ramsey`, `PSL3(8)`, `Dyck triangles`, etc.).
3. **Full-text e-print checks via `tools/arxiv_fetch.py`:**
   - **BFFs? (`arXiv:1710.10753v2`, Hemaspaandra AAAI-18):** downloaded & extracted `tools/.arxiv_cache/eprint/1710.10753v2/main.tex`; grepped `full.?profile|online|1202\.6655|1310\.6997|metric|Krentel|pinpoint`. Only cites HHR14 `online-manipulation` and HHR17 `online-voter-control` as examples; does NOT mention `fullprofile`, `metric` reductions, or `FP^{Sigma_{2k}^p}`.
   - **Online Bribery (`arXiv:1906.08308v2`, HHR JCSS 2022):** downloaded & extracted `tools/.arxiv_cache/eprint/1906.08308v2/main-nc.tex`; grepped `full.?profile|metric|Krentel|pinpoint|1202\.6655`. Only defines `pinpoint-online-E-UCM/WCM` macros; does NOT address `fullprofile` or Krentel metric reductions.
   - **Stable Voting (`arXiv:2607.14366v1`, Dickey–Psomas–Terzoglou 2026):** abstract confirms it concerns winner determination PSPACE-completeness of Stable Voting / Simple Stable Voting, unrelated.
4. **arXiv API searches (`tools/arxiv_fetch.py query`):**
   - `all:"online manipulation" AND all:"election"` (4 hits: 2 social media, `1310.6997v1`, `1202.6655v4`).
   - `all:"sequential elections" AND all:"manipulation"` (2 hits: `1310.6997v1`, `1202.6655v4`).
   - `au:Hemaspaandra AND (all:"metric" OR all:"online" OR all:"fullprofile")` (8 hits, incl. `1906.08308v2`, `1907.09108v1`, `1202.6655v4`, `1202.6649v2`, `0801.4585v1` power-index comparison).
   - `au:Chavrimootoo AND (all:"online" OR all:"metric" OR all:"manipulation")` (1 hit: `2509.19279v3`, approximating electoral control, unrelated).
5. **OpenAlex (`cites:W2113026753` for JCSS `doi:10.1016/j.jcss.2013.10.001`):**
   - 26 citing works (same set as `1202.6655`); `OA_search_online_manip` (18 hits); `OA_search_fullprofile` (7 hits, all non-CS). None address `fullprofile` metric-reduction completeness.
6. **Web searches (`search_web`):**
   - `"online manipulation" "full profile" OR "fullprofile" OR "full-profile" "election" OR "elections"`
   - `"Separations and Collapses in Computational Social Choice" "online" OR "manipulation" OR "full profile" OR "metric"` (AAMAS 2023 Doctoral Consortium, Chavrimootoo — focuses on electoral control collapses/separations).
   - `"Computational Social Choice and Computational Complexity: BFFs" "online" OR "manipulation" OR "full profile" OR "1202.6655"`
   - `"pinpoint-online" OR "online-E-UCM" OR "FP^{\Sigma" "online manipulation" OR "sequential elections"`
   - `"Hemaspaandra" "Krentel" "metric" "online" "manipulation" OR "fullprofile"`
   - `"metric-complete" OR "metric reduction" "voting" OR "election" OR "manipulation" "Sigma" OR "FP^"`
   - Result: only points back to `1202.6655` / `comsoc-community.org` mirror of HHR12.

## What Was Not Covered
- Paywalled full text of Chavrimootoo (AAMAS 2023 DC, *"Separations and Collapses in Computational Social Choice"*), HHR17 (*"Online voter control in sequential elections"*, `10.1007/s10458-016-9349-1`), and HHR21/2017 Borda control papers — titles/abstracts/web snippets indicate control/bribery/collapses rather than `fullprofile` metric-reduction completeness, and Gate 3 / ongoing watch can re-check if any open PDF surfaces.
- Non-indexed private repos or papers omitting the terms `1202.6655`, `1310.6997`, `fullprofile`, `online manipulation`, `sequential elections`.
