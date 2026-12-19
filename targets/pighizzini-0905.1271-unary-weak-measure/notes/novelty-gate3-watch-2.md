# Gate 3 Novelty Receipt — `pighizzini-0905.1271-unary-weak-measure` (`watch-2`)

- **Checked UTC:** `2026-12-19T18:59:55Z` – `2026-12-19T19:01:20Z`
- **Watcher:** `watch-2`
- **Verdict:** **`PASS` (CLEAR — 0 prior proofs, counterexamples, or active claims found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py` (all `watch/snapshots/**`, 70 files incl. Dec 19 `1337`, `isitsolved`, `lefttosolve`, `trureturing`, `watch-1`, `watch-3`, `watch-4`):**
   - Query: `"0905.1271" "Pighizzini" "weak measure" "n log log n" "unary"`
   - Result: 16 unrelated lines across 8 files (`cook-coullard-turan-1987`, ETH, `cslib` unary helpers, `1337`, `arxiv-recent.md`); `0` collisions on `0905.1271` or unary `\weak` `o(n log log n)`.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - Queries: `"0905.1271"`, `"Pighizzini"`, `"weak measure"`, `"one-tape"`, `"unary"`.
   - Result: `0` relevant hits (`Pighizzini` matched only `IIS-C-2418` = `arXiv:1208.2755v1`, 2-way finite automata; `one-tape` matched `cs/0310046`, `T^{2/5}` space, BB(5/6), multiplication records).
3. **Fresh arXiv API (`tools/arxiv_fetch.py query --no-cache`):**
   - `(all:"0905.1271" OR au:Pighizzini) AND (all:"unary" OR all:"one-tape" OR all:"weak")` → `9` results (incl. `2608.24259v1` AFL 2026 *Turn Complexity and Bounded Languages* — pushdown automata turns, unrelated; `2103.05486v2` weight-reducing TMs; `2103.05485v2` 2NFA to linear-time TMs; `0905.1271v1` itself; `0905.1248v1` unary DPDA).
   - `all:"unary" AND all:"one-tape" AND all:"log log"` → `1` result (`0905.1271v1` itself).
   - `all:"0905.1271" OR (all:"crossing sequence" AND all:"unary" AND all:"log log")` → `1` result (`0905.1271v1` itself).
4. **OpenAlex fresh citation check (`W3003163642`):**
   - `count=12` (unchanged since Gate 2; all 12 titles verified — `2609.32959` is strong `o(n log n)` accepting-path counting, remaining 11 cover limited/reversible automata, weight-reducing TMs, automatic relations, clique/nondeterminism, time-complexity verification).
5. **Zenodo API (`https://zenodo.org/api/records?q=0905.1271`):** `0` hits.
6. **Web searches (`search_web`):**
   - `"Pighizzini" "0905.1271" OR ("one-tape" "weak measure" "unary" "o(n log log n)") OR ("crossing sequence" "unary" "regular" "n log log n")` → only points to `0905.1271`.
   - `"nondeterministic one-tape" "tally" OR "unary" "regular" "n log log n" OR "linear time" "weak"` → only points to `0905.1271`.

## Uncovered Scope
- Full PDFs of the paywalled/thesis citers logged in Gate 2 (`notes/novelty-gate2-watch-1.md`: `10.1007/978-3-319-30000-9_3`, `10.1016/j.tcs.2019.03.037`, `10.1016/j.ic.2019.01.002`, `10.13130/prigioniero-luca_phd2020-01-31`, `10.1016/j.tcs.2022.04.038`, `10.1016/j.ic.2023.105030`, `10.1016/j.ic.2024.105260` — titles and arXiv follow-ups indicate unrelated topics).
- Direct X timelines (no `chrome-devtools`) and non-indexed private repos.
