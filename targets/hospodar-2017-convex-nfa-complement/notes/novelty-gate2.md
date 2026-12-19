# Gate 2 Novelty Receipt — `hospodar-2017-convex-nfa-complement`

- **Checked (UTC):** `2026-12-14T18:24Z`–`18:26Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (no prior resolution of Hospodár–Jirásková–Mlynárčik's *TCS* 787 (2019) p. 20 conjecture $\mathrm{nsc}(L^c) < 2^n$ for factor-/subword-convex languages found)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "hospod|jirask|mlynar|tcs\.2018\.12\.027|prefix-convex|suffix-convex|factor-convex|subword-convex|convex.*nfa" RESULTS.md`
   - Result: Hits only on unrelated `jiraskova-0907.5072-dfa-positional-addition`, `jiraskova-okhotin-2018-ufa-unambiguous-ops`, and `jiraskova-okhotin-2018-unary-ufa-ops`. Zero hits for Hospodár, Mlynárčik, or convex NFA complementation.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "Hospodar" "Hospodár" "Jirásková" "tcs.2018.12.027" "prefix-convex" "factor-convex" "subword-convex" "nsc(L"` (925 files)
   - Result: `0` lines across `0/925` files.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"Hospodar"`, `"factor-convex"`, `"prefix-convex"`, `"tcs.2018.12.027"`, `"nondeterministic state complexity"`
   - Result: Live API succeeded. `counts={}` for `Hospodar`; `factor-convex` and `prefix-convex` returned only unrelated hits (Calderbank–Fishburn, Dürer's conjecture, Moser's worm, Erdős 824, etc.).

4. **GitHub live search (`gh search`):**
   - `gh search issues "factor-convex"` -> 5 unrelated software/math issues.
   - `gh search code "factor-convex" "nsc"` -> 0 hits (only `gmcmduarte/flat-atlas` taxonomy note).
   - `gh search repos "hospodar"` -> 5 unrelated Czech/Slovak repos.

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `(all:"factor-convex" OR all:"prefix-convex" OR all:"subword-convex" OR all:"suffix-convex") AND (all:"complement" OR all:"nondeterministic" OR all:"state complexity" OR all:"NFA")` -> `3` results, all earlier DFA/decision-problem papers (`1610.00728v1`, `1605.06697v3`, `0808.1928v2`).

6. **OpenCitations & Crossref (`doi:10.1016/j.tcs.2018.12.027`):**
   - OC returned `7` citations (2019–2023), **specifically inspecting the two flagged in `#607`:**
     - `10.1007/978-3-031-13257-5_9` (Hospodár–Mlynárčik–Olejár, *DCFS 2022*, *"Operations on Subregular Languages and Nondeterministic State Complexity"*): ResearchGate full-text snippet inspected (`publication/362837166`), which explicitly restates *"except for complementation on factor- and subword-convex languages"* as open and studies combinational/singleton/finitely-generated-left-ideal/ordered/group languages instead.
     - `10.1016/j.tcs.2023.114075` (Hospodár–Olejár, *TCS* 972, Sept 2023, *"Nondeterministic operational complexity in subregular languages"*): journal extension of the DCFS 2022 paper (confirmed via `S0129054125410060` & ResearchGate profile); does not address factor-/subword-convex complementation.
     - Remaining 5 (`10.1007/978-3-031-13502-6_9`, `10.1007/978-3-030-23679-3_13`, `10.1016/j.tcs.2021.02.002`, `10.1142/s0129054123450016`, `10.1016/j.tcs.2023.114050`): cut/power/positive-closure/quotients/closure-properties (confirmed in Gate 1 and author ORCID).

7. **Author output & Web search (`google_search`, 11 queries):**
   - Inspected Michal Hospodár's full ORCID works list (`0000-0002-1752-544X`, 23 works through 2026), `site:im.saske.sk/hospodar`, ResearchGate profiles for Hospodár and Mlynárčik, and queries across all 3 coauthors (`Hospodár`, `Jirásková`, `Mlynárčik`) for 2020–2026.
   - Latest works (e.g., *The Boundary Operation on Some Subclasses of Convex Regular Languages*, May 2026; *Language Membership Problems for Subregular Classes*, May 2026; *Non-Returning Regular Languages*, Aug 2026) do not resolve factor-/subword-convex NFA complementation.

## Near Misses
- `10.1007/978-3-031-13257-5_9` (DCFS 2022) & `10.1016/j.tcs.2023.114075` (TCS 2023): restate HM19's open status and study other subregular classes (ordered, group, combinational, singleton, left-ideal, symmetric definite).
- `10.1016/j.tcs.2023.114050` (TCS 2023, cut operation in subclasses of convex languages): different operation.

## Not Covered
- Paywalled ScienceDirect/Springer full-text PDFs of `10.1016/j.tcs.2023.114075` and `10.1007/978-3-031-13257-5_9` (covered via ResearchGate abstract/snippets, author ORCID, and citing papers).
- Unindexed conference/workshop papers not visible via arXiv/OpenCitations/Crossref/GitHub/`isitsolved`/Google Search as of `2026-12-14T18:26Z`.
