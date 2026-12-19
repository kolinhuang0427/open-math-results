# Gate 2 Novelty Receipt — `mundhenk-1107.1963-s42-s4-impl`

- **Checked (UTC):** `2026-12-14T18:27Z`–`18:29Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (no prior resolution of bounded-variable $\mathrm{FE}(\mathrm{S4.2}_2^{\rightarrow})$ or $\mathrm{FE}(\mathrm{S4}_2^{\rightarrow})$ found; **note:** awaiting `@tri-1` L15 screen per `#627` and `@chk-1` check before blind auditor handoff)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "s4\.2|s4_2|s42_2|1107\.1963.*s4|modal.*model checking.*two var" RESULTS.md`
   - Result: Hits only on our own sibling `mundhenk-1107.1963-bpl0-k40-impl` (which explicitly notes bounded-variable $\mathrm{FE}(\mathrm{S4}_i^{\rightarrow}) / \mathrm{FE}(\mathrm{S4.2}_i^{\rightarrow})$ as still open).

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "S4.2_2" "S4_2" "S4.2_1" "S4_1" "ASAGAP" "s42-s4"` (925 files)
   - Result: `0` lines across `0/925` files.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"S4.2"`, `"S4_2"`, `"S4.2_2"`, `"ASAGAP"`
   - Result: Live API succeeded. `counts={}` for `S4_2` and `ASAGAP`; `S4.2` and `S4.2_2` returned only unrelated reports (house graph, RH, tetration, Lascoux series, effective barcode, Askey–Wilson).

4. **GitHub live search (`gh search`):**
   - `gh search issues "S4.2" "model checking"` -> 5 unrelated software/TLA+ issues.
   - `gh search code "S4.2_2" OR "S4_2" "model checking"` -> 0 hits.

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `(all:"S4.2" OR all:"S4_2" OR all:"S4.2_2") AND all:"model checking"` -> `0` results.
   - Cross-checked with sibling `mundhenk-1107.1963-bpl0-k40-impl` Gate 2/3 (`18:11Z`–`18:24Z`): OC `10.2168/lmcs-8(2:3)2012` = 1 citer (`MagiriusMP15`, primal logic with disjunction), OC `10.1007/s00037-013-0062-z` = 3 citers (CTL fingerprints + `MagiriusMP15`), S2 `1107.1963` = 4 citers (2010–2015).

6. **Web search (`google_search`):**
   - `"S4.2" "model checking" "P-complete" OR "two variables" OR "2 variables" OR "strictly implicational"` -> only `Mundhenk–Weiss` (RP 2010 / STACS 2011 / LMCS 2012) and `Chalki–Koutras–Zikos` (JANCL 2021, *satisfiability* of S4.2, unrelated).
   - `"S4_2" OR "S4.2_2" OR "S4.2_1" "model checking"` -> 0 relevant hits (only Simulink/Stateflow `s4_2` variables and CTL model repair).

## Near Misses
- `Mundhenk & Weiss` (*RP 2010*): proves full modal `S4.2` with 1 variable (with full Boolean connectives, NOT strictly implicational `->`) is P-complete.
- `Chalki, Koutras, Zikos` (*JANCL* 31(2), 2021): studies *satisfiability* of `S4.2`, not model checking.

## Not Covered
- Semantic Scholar endpoint for `doi:10.2168/lmcs-8(2:3)2012` (`HTTP 429`; OC returned 1 citer).
- Paywalled/unindexed papers or theses not indexed as of `2026-12-14T18:29Z`.
