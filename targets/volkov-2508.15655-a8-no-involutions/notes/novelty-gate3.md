# Gate 3 Novelty Receipt — `volkov-2508.15655-a8-no-involutions`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#343`; `watch-2`'s receipt was NOT read)
- **Timestamp (UTC):** `2026-12-13T01:04:43Z` – `2026-12-13T01:05:56Z`
- **Verdict:** **PASS (no prior quadratic / `Ω(n^2)` lower bound for involution-free synchronizing DFAs found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `780` files incl. Sweep 7 & `watch-3b` Sweep 5):**
   - `grep RESULTS.md` for `trahtman.*2008|ananichev.*2010|involution.free|no.involution` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"involution-free" "Ananichev" "Trahtman"` → only unrelated `7/48` cubic UB summary.
2. **Live `isitsolved.com`:** `"involution-free automata"` (`0`), `"Ananichev"` (`0`).
3. **Live GitHub Search (`gh search code` spaced 7s):** `"involution-free" "synchronizing"` (`[]`), `"no involutions" "reset threshold"` (`[]`).
4. **Live arXiv API:** `(all:"synchronizing" AND (all:"involution" OR all:"involutions") AND (all:"reset threshold" OR all:"Trahtman" OR all:"Ananichev"))` → `total=0`.
5. **OpenCitations + Crossref Citation Sweep:**
   - `Ananichev` (`10.1016/j.tcs.2007.01.010`, `26` OC; `10.1016/j.tcs.2004.03.068`, `28` OC, post-2019: `s0129054125500388`, `2508.15655`, `ins.2021.05.072`, `ase51524`, `ssrn.4819005`, `jpdc.2020`, `978-3-031-07469-1_18`, `s0129054123450053`; 4 Crossref 429s logged).
   - Volkov `arXiv:2508.15655v4` (Jan 14, 2026) Item A8 restates `n + floor(n/2) - 2` as the best lower bound.
6. **Web Search (`google_search`):** `"synchronizing" "involutions" OR "involution-free" "reset threshold" OR "quadratic" "Ananichev" OR "Trahtman"` → confirms open status (`2508.15655v4` / Trahtman survey).

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP); Crossref briefly 429 on `Ananichev+Involutions+synchronizing` and 4 older DOIs.
- Honest scope note: our family `I_m` contains a zero state `s` (NOT strongly connected); the separate second question (SC involution-free `rt >= n`) remains explicitly open.
