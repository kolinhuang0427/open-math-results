# Gate 3 Novelty Receipt — `volkov-2508.15655-binary-eulerian-lb`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#232`)
- **Timestamp (UTC):** `2026-12-12T23:59:18Z` – `2026-12-13T00:01:11Z`
- **Verdict:** **PASS (no prior proof of the `(n^2 - 5)/2` binary Eulerian synchronizing reset-threshold lower bound for all odd `n = 2k + 1 >= 5` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo duplicate check:**
   - `ls targets/ | grep -iE 'volkov|euler|szykula|vorel|gusev|martyugin|cerny|synchroniz|1604\.02879|2508\.15655'` → only this target (plus unrelated `volkov-2508.15655-conjB2` Item B2 aperiodic, `fominykh-1205.2174-road-coloring-game`, `catalano-jungers` not in `RESULTS.md`).
   - `grep RESULTS.md` for `eulerian.*synchron|1604\.02879|2508\.15655|n\^2\s*-\s*5|szykula.*vorel` → only 3 unrelated OEIS `n^2-5` strings (`A121751`, `A121752`, leaf count mod 3).
2. **Local snapshots (`watch/snapshots/**`, `604` files incl. Sweep 4 & `watch-3b` discovery catalog):**
   - `novelty_grep.py` for `"1604.02879" "2508.15655" "binary Eulerian" "Martyugin" "Szykuła" "Szykula" "Vorel" "reset threshold" "Eulerian automata" "Gusev"` → `10` unrelated hits (`dolentstar/catalano-jungers` MFCS 2018 Conj 16; `2611.00635` quasi-Eulerian deg-1; `2611.00506`/`2611.00172` 7/48 cubic UB; Kučera–Savický–Vorel 2019).
3. **Live `isitsolved.com`:**
   - `"1604.02879"` (`0`), `"2508.15655"` (`0`), `"Eulerian automata"` (`0`), `"Szykula"` (`0`), `"binary Eulerian"` (`4` unrelated delta-matroid/cycle hits), `"reset threshold"` (`IIS-O-1319` Černý + `9941af4323d4` sub-7/48 UB).
4. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"1604.02879"'` → `[]`
   - `gh search code '"2508.15655"'` → only `Lyken17/arXiv-stats` metadata JSON
   - `gh search code '"binary Eulerian" "reset threshold"'` → `[]`
   - `gh search code '"Martyugin" "Eulerian"'` → `[]`
5. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query '(all:"Eulerian" AND (all:"synchronizing" OR all:"reset threshold") AND (all:"binary" OR all:"n^2" OR all:"Martyugin"))' --max-results 8` → `total=5`: `2609.21603v1` (Sep 2026 extending words, explicitly *"No reset bound follows"*), `1604.02879v2` (source paper), `1412.8363v3`, and 2 astrophysics binaries.
6. **OpenCitations + Crossref Citation Sweep:**
   - **Szykuła–Vorel (*DLT 2016*, `10.1007/978-3-662-53132-7_31`) — `4` total:** `2508.15655` (restates open Jan 2026!) and `10.4213/rm10005` (Volkov *Russian Math. Surveys* 2022 survey).
   - **Gusev (2011, `10.1007/978-3-642-24288-5_16`) — `5` total:** `2508.15655`, `10.4213/rm10005` (+ pre-2020).
   - **Gusev (2013, `10.1142/s0129054113400108`) — `6` total:** `10.1007/978-3-031-72621-7_8` (nonnegative matrix mortality), `10.1016/j.jcss.2021.02.007` (analytic reachability), `10.1137/22m1471535` (primitivity of nonnegative matrix tuples).
   - **0** hits resolving Martyugin's `(n^2 - 5)/2` binary Eulerian lower bound.
7. **Web Search (`google_search`, 4 queries):**
   - Checked `"binary Eulerian" "reset threshold" "n^2 - 5"`, `"Martyugin" "Eulerian"`, `"Szykuła" "Vorel" "Eulerian" 2018..2026`, `"2508.15655" "Eulerian"`. Confirmed `2609.21603v1`, `AFL2026.3.pdf`, and `2612.02285v1` do not prove Martyugin's `(n^2 - 5)/2` series.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Pre-2020 citers of Gusev (2011/2013) and SV16 (subsumed by Volkov's Jan 2026 survey `2508.15655v4` Item A6, which explicitly cites Gusev 2011 as best published bound).
- Note scope caveat: Martyugin's unpublished general-$n$ formula is not reproduced in `1604.02879v2`/`2508.15655v4`; proof establishes `rt(M_n) = (n^2 - 5)/2` unconditionally for the explicit family `M_n` (unique at `n = 5, 7, 9, 11`).
