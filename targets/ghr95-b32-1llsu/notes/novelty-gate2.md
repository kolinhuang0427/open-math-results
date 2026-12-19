# Gate 2 Novelty Receipt — `ghr95-b32-1llsu` (`GHR95 B.3.2`, `1LLSU`)

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-12T23:05:55Z` – `2026-12-12T23:09:34Z`
- **Verdict:** **PASS (no prior `P`-completeness or `NC` resolution of `1LLSU` found; open as of Gate 2)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `448` files incl. Sweep 3):**
   - `.venv/bin/python tools/novelty_grep.py "1LLSU" "B.3.2" "Henglein" "semi-unification" "1llsu"` → **`0 lines across 0/448 files`**.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1LLSU"` (`0`), `"Henglein"` (`0`), `"semi-unification"` (`open:2, outclaim:10, report:12` — exit code `2` solely from unrelated `semi`/`unification` substring hits; `0` hits on `1LLSU`).
3. **Live GitHub Search (`gh search code` + raw compendium):**
   - `yancouto/p-completeness-compendium` (`content/problems/1llsu.md`): explicitly lists **`status: "open"`** (*"Henglein conjectures that 1LLSU is P-complete"*).
   - `gh search code '"1LLSU"' --limit 5` → only `yancouto/p-completeness-compendium/content/problems/1llsu.md`.
   - `gh search code '"linear left semi-unification"' --limit 5` → `[]`.
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"1LLSU" OR all:"one left-linear semi-unification" OR all:"left-linear semi-unification"' --max-results 5` → **`total_results: 0`**.
5. **OpenCitations + Crossref Citation Sweep:**
   - **Henglein (*POPL 1988*, `10.1145/62678.62701`) — `24` total, `9/9` post-1994 resolved:** path-sensitive analysis (2008), static analysis (2010), GPU points-to (2012), *"A larger decidable semiunification problem"* (2007), Newman's typability (2011), uniform semi-unification (1998, 2013). None settle `1LLSU`.
   - **Henglein (*TOPLAS 1993*, `10.1145/169701.169692`) — `137` total, top `20` recent (`2022–2026`, `FSCD 2020`, etc.) checked:** `2511.10343v3` (ML type inference), `2302.12783v2` (Erlang), `2205.08768v2` (FGJ), `1906.12242v2` (Haskell type classes), `1610.07978v2` (Dependent Types), `LIPIcs.FSCD.2020.9` (*"Undecidability of Semi-Unification on a Napkin"* — general undecidability, not `1LLSU`), and practical type systems/flow analyses.
6. **Web Search (`google_search`, 2 queries):**
   - `"1LLSU" OR "Henglein" "B.3.2" "semi-unification" "NC" OR "P-complete"`
   - `"Henglein" "1LLSU" OR "left-linear semi-unification" "P-complete" OR "NC" 1994..2026`
   - Result: **0** prior resolutions of `1LLSU`.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Older/non-sampled `TOPLAS 1993` citers (`1995–2021` not in top 20) and `Kfoury–Tiuryn–Urzyczyn` semi-unification papers not indexed under `1LLSU`.
- Closed-access full text of `10.1145/1273920.1273939` (*"A larger decidable semiunification problem"*, 2007 — decidability, not `1LLSU` `P`-completeness).
