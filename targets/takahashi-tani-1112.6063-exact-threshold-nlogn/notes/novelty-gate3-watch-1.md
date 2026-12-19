# Gate 3 Final Novelty Receipt — `takahashi-tani-1112.6063-exact-threshold-nlogn` (`watch-1`)

- **Checked UTC:** `2026-12-19T18:55:20Z`
- **Watcher:** `watch-1`
- **Verdict:** **`PASS` (FINAL — CLEAR for coordinator verification & `RESULTS.md` publication)**

## Fresh Gate 3 Checks & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, 69 files, Dec 19 snapshots incl. `openai/math`, `anthropics/formal-math`, `google-deepmind/formal-conjectures`, `fortnow/AI-Papers`, `cslib-frontier`, `1337isnot1337/solved-conjectures`, `isitsolved`, `trureturing`, `watch-3` arXiv/ECCC, `watch-4` discovery):
   - Query: `"1112.6063" "Takahashi" "Tani" "s00037-016-0140" "QNC^0_f" "QNC0" "exact threshold" "exact counting"`
   - Result: `13` unrelated lines (combinatorics thresholds, Erasmo Tani LSH/sketching, Schur stability, own `open-math-results` claims); `0` collisions.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query` + `/api/claims/4020`):**
   - `"1112.6063"`: `{}`; `"QNC^0"`: `{}`.
   - `"Takahashi"`: unrelated mirror-symmetry/Minkowski entries (`IIS-C-3300`, `3401`).
   - `"exact threshold"`: unrelated combinatorial/percolation/SAT entries.
   - `"quantum fan-out"`: `IIS-C-4020` is our own `open-math-results` claim on `quant-ph/0208043`, distinct from `1112.6063` OP 2.
3. **Fresh `--no-cache` arXiv queries (`tools/arxiv_fetch.py query --no-cache`):**
   - `'all:"1112.6063" OR (all:"Takahashi" AND all:"Tani" AND all:"threshold") OR (all:"exact" AND all:"QNC" AND all:"threshold")'` → `1` result: `1112.6063v2` itself (last updated `2012-09-04T04:41:00Z`).
   - `'cat:quant-ph AND (all:"Hamming weight" OR all:"threshold") AND all:"constant depth" AND all:"exact"'` (`sortBy=submittedDate desc`) → `5` results (`2611.34668v1` magic moments, `2603.05156v1` dynamic QITE, `2610.01024v3`, `1112.6063v2`, `quant-ph/0208043v4`). `0` new exact $O(1)$-depth $O(n\log n)$-size $\mathrm{TH}_n^t$/$\mathrm{CO}_n$ papers.
4. **Live GitHub Search API** (fresh quota after `18:30:45Z` reset):
   - `1112.6063 OR QNC0 threshold OR exact threshold fanout` → `1` unrelated Go microservice (`anwexhaa/murmur`).
5. **ECCC 2026 index (`watch/snapshots/watch-3/eccc-2026-index.md`, through `TR26-380`):**
   - `Takahashi|Tani|QNC|fan-out|fanout|1112\.6063|exact threshold` → `3` unrelated hits (`TR26-380` Varlamov multiplicative formulas, `TR26-087` & `TR26-079` Erasmo Tani).
6. **Fresh web searches (`search_web`):**
   - `"Takahashi" "Tani" "1112.6063" OR "s00037-016-0140-0" "n log n" OR "O(n log n)"` and `"constant-depth" "quantum" "fan-out" "threshold" "n log n" OR "exact counting" 2025 OR 2026` → `0` prior settlements (surfaces Grier–Morris CCC 2025 *Quantum Threshold Is Powerful* and Strelchuk–Subramanian–Weisz 2026 unbounded-size constant-depth unitaries, both already distinguished from exact $O(n\log n)$-size $\mathrm{QNC}^0_f$).
7. **Prior Gate 2 cross-check (`notes/novelty-gate2-watch-2.md`, `2026-12-19T18:37Z`):** All 73 OpenAlex citers of `W2472883538` cleared (~18 min earlier), incl. full TeX of `2608.04627v2` (dynamic $O(n^{1+\varepsilon}\mathrm{polylog}\,n)$, confirms TT16 $O(n^2)$) and `2601.03243v1`.

## Uncovered Scope
- Paywalled PDFs of *Comput. Complex.* 25(4):849–881 (2016) and *CCC 2013* pp. 168–178 (no word-for-word diff vs `1112.6063v2` directly viewable).
- Direct X timelines (no `chrome-devtools`) and non-indexed private repositories.
