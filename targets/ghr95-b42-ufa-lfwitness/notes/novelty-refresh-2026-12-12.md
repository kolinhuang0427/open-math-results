# Freshness Novelty Check (`watch-2`, `2026-12-12T23:00Z`)

- **Target:** `targets/ghr95-b42-ufa-lfwitness` (`GHR95` Appendix B, Problem B.4.2, p. 228; Cho & Huynh, *Inf. Comput.* 97(1):1–22, 1992, `DOI:10.1016/0890-5401(92)90002-w`)
- **Verdict:** **CLEAR** (no competing resolution found; `yancouto/p-completeness-compendium` lists `lfwitness.md` as `status: "open"`).
- **Sources & Exact Queries:**
  - `novelty_grep.py` across 447 snapshots: `"LFWITNESS"`, `"lfwitness"`, `"Cho-Huynh"`, `"Cho–Huynh"`, `"B.4.2"` -> `0` hits.
  - `watch/snapshots/discovered/stoc2027-index.html`: `0` hits for `unambiguous.*autom|lfwitness`.
  - `isitsolved_watch.py query --no-fail`: `"LFWITNESS"`, `"Cho Huynh"` -> `counts={}` on both.
  - `gh search code`: `"LFWITNESS"` (`yancouto/p-completeness-compendium: content/problems/lfwitness.md` open + unrelated `carbon-lang`), `'"Cho" "Huynh" "unambiguous"'` (`0` hits).
  - Live `yancouto/p-completeness-compendium/main/content/problems/lfwitness.md`: `status: "open"`.
  - `tools/arxiv_fetch.py query 'all:"unambiguous finite automata" AND all:"witness" AND (all:"NC" OR all:"P-complete" OR all:"logspace")'`: `total_results=0`.
  - **OpenCitations (`10.1016/0890-5401(92)90002-w`):** **27/27** unique citing DOIs inspected via Crossref + DROPS title check (`10.4230/lipics.stacs.2020.16` = *Existential Length Universality*, 2020; latest `10.1007/978-3-031-97100-6_2` = *A Close Analysis of the Subset Construction*, 2025; `10.1007/978-3-031-71112-1_22` = *Decision Problems for Reversible and Permutation Automata*, 2024; `10.1007/978-3-031-97100-6_2` etc.) — zero resolve `LFWITNESS` for general UFAs.
  - `google_search`: `"LFWITNESS" ...`, `"parallel complexity of finite-state automata problems" "Cho" "Huynh" "unambiguous" "witness"` -> only GHR95 and Cho–Huynh 1992 itself.
- **Uncovered scope:** OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted); paywalled full texts of citing book chapters (e.g. `2024`/`2025` LNCS).
