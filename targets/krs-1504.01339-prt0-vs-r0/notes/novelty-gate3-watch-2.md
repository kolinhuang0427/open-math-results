# Gate 3 Novelty Receipt — `krs-1504.01339-prt0-vs-r0` (`watch-2`)

- **Checked UTC:** `2026-12-19T18:39:40Z` – `2026-12-19T18:41:05Z`
- **Watcher:** `watch-2`
- **Verdict:** **`PASS` (CLEAR — 0 prior proofs, counterexamples, or active claims found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py` (all `watch/snapshots/**`, 67 files incl. Dec 19 `1337`, `isitsolved`, `lefttosolve`, `trureturing`, `openai/math`, `anthropics/formal-math`, `cslib-frontier`, `ECCC 2026`, `arXiv`):**
   - Query: `"1504.01339" "0910.4266" "1512.01210" "PRT_0" "zero-error partition" "Jain-Klauck" "Kulkarni" "Al-Dhalaan"`
   - Result: 3 unrelated lines (`jain-klauck-zhang-0908.4453`, `trureturing` subtraction games, `TR26-042` Hamiltonian simulation); 0 collisions.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - Queries: `"1504.01339"`, `"0910.4266"`, `"1512.01210"`, `"PRT_0"`, `"zero-error partition"`, `"partition bound"`, `"Kothari"`, `"Kerenidis"`, `"Jain Klauck"`.
   - Result: 0 hits on `1504.01339`, `0910.4266`, `1512.01210`, `PRT_0`, `Kerenidis`, `Jain Klauck`; `zero-error partition`, `partition bound`, and `Kothari` hits are all unrelated (`IIS-C-1341`, `IIS-O-0313`, `IIS-C-2667` `bs vs s`, combinatorial partition problems).
3. **Fresh arXiv API (`tools/arxiv_fetch.py query --no-cache`):**
   - `(all:"PRT_0" OR all:"zero-error partition") AND (all:"query" OR all:"randomized" OR all:"NAND")` → `0` results.
   - `all:"partition bound" AND all:"zero-error" AND all:"randomized"` → `1` result (`1605.09071v2`, Ben-David–Kothari ICALP 2016, randomized sabotage complexity — does not compare `PRT_0` vs `R_0`).
   - `all:"1504.01339" OR (all:"partition bound" AND all:"expected") OR (all:"subcube partition" AND all:"NAND")` → `1` unrelated quantum LCU result (`2610.32841v1`).
   - `all:"zero-error" AND all:"subcube" AND all:"partition"` → `0` results.
4. **OpenAlex fresh citation check:**
   - `KRS15` (`W1810597274`, `count=14` — unchanged since Gate 2): inspected all 14 titles; additionally resolved `zenodo.22656746` abstract via OpenAlex (*Verification versus Search in Labeled Subcube Partitions*, unique search witness size $k$, $M(1..4)=1,2,4,5$, unrelated) and `zenodo.22553693` (sensor-realizability obstruction, unrelated). `zenodo.23578347` (*A monotone counterexample to a question on distributional complexity*) returned connection refused on OpenAlex (single transient retry) and is unrelated by title.
   - `JLV14` (`W1812653166`, `count=18`): inspected all 18 titles; none address `PRT_0` vs `R_0`.
5. **Zenodo API (`https://zenodo.org/api/records?q=1504.01339`):** `0` hits.
6. **Web searches (`search_web`):**
   - `"PRT_0" "R_0" OR "zero-error partition bound" "zero-error randomized" OR "subcube partition" "NAND" "query complexity"` → 0 resolutions.
   - `"Al-Dhalaan" "Ben-David" "Monte Carlo to Las Vegas" "PRT" OR "partition bound"` → confirms STOC 2026 paper addresses $R_0^*(f) = \max\{R^*(f), C^*(f)\}$, not `PRT_0` vs `R_0`.
   - `"22656746" OR "23578347" OR "22553693" zenodo` → 0 relevant hits.

## Near Misses
- `JLV14` (`1401.4512`) & `JK10` (`0910.4266`): worst-case $R_\varepsilon$ ($\varepsilon > 0$) lower bound only; leave $\varepsilon = 0$ (`R_0`) open.
- `AKK16` (`1512.01210`) & `AK15` (`1512.00661`): separate $D/R/Q$ *above* $D^{sc}$ (opposite direction from $\mathrm{PRT}_0 > R_0$).
- `Al-Dhalaan & Ben-David` (STOC 2026) & `Suruga` (`2608.04152v1`): composition/amortization of $R_0$, no `PRT_0` comparison.
- `Ben-David & Kothari` (`1605.09071v2`): sabotage complexity vs bounded-error `prt`, no `PRT_0` vs `R_0` comparison.

## Uncovered Scope
- Full body of `zenodo.23578347` (transient connection refused on OpenAlex; unrelated by title *A monotone counterexample to a question on distributional complexity*), `zenodo.22553693` (no abstract, control-theory safety title), GitHub REST API (relying on Dec 19 `watch/snapshots/**` + raw/atom feeds), direct X timelines (no `chrome-devtools`), and paywalled full texts not indexed on arXiv/OpenAlex.
