# Gate 2 Novelty Receipt — `vagvolgyi-1309.0633-3pcs`

- **Checked UTC:** `2026-12-12T02:52:18Z–02:53:05Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found disproving or resolving Conjecture 3.2 of Sándor Vágvölgyi (`arXiv:1309.0633v1`, Sep 3, 2013, *"Threefold Post Correspondence System"*).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1309.0633"`, `"Vagvolgyi"`, `"Vágvölgyi"`, `"3PCS"`, `"Threefold Post"`, `"3PCP"`.
   - Result: **0 hits across 632 files**.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1309.0633"`, `"3PCS"`, `"Threefold Post"`, `"Post correspondence"`.
   - Result: **0 relevant hits** (only unrelated algebraic/graph correspondence items).
3. **GitHub Live Search (`gh search code`):**
   - `"1309.0633"` -> 0 relevant hits (only molecular xyz/stock/NAV numbers and a `math_update` arXiv link list).
   - `"Threefold Post Correspondence"` -> checked after HTTP 429 cooldown (recorded below/re-checked).
4. **arXiv (`tools/arxiv_fetch.py`):**
   - `all:"Threefold Post" OR all:"3PCS" OR (all:"Post correspondence" AND all:"Vagvolgyi")` -> 0 relevant hits (only astronomy 3PC / password cracking 3PC).
   - `2411.14559` (Vágvölgyi 2024/2025): ground term algebra congruences, unrelated.
   - `2608.24257` (Nagy, AFL 2026 / EPTCS 451): Reverse Post Correspondence Problem & `5'→3'` string assembly systems, unrelated.
5. **Citation Tracking (`ARXIV:1309.0633`):**
   - **Semantic Scholar:** `citationCount: 0`.
6. **Web Search (`google_search`, 4 queries):**
   - `"1309.0633" OR "Threefold Post Correspondence System"`, `"Vágvölgyi" OR "Vagvolgyi" "3PCS" OR "threefold" "Post"`, `"3PCP" "Post correspondence" "Conjecture 3.2" OR "undecidable"`, `"Post correspondence" "three lists" OR "triple" "one of" "undecidable"`.
   - Result: only `arXiv:1309.0633v1` itself and unrelated PCP/Trakhtenbrot/biological hits.

## Near Misses Reviewed

- **Nagy (`arXiv:2608.24257`, AFL 2026):** Reverse PCP (reversed concatenation) — different variant, does not study triples of lists or Vágvölgyi Conjecture 3.2.
- **Vágvölgyi (`arXiv:2411.14559v2`, Oct 2025):** Union of finitely generated congruences on ground term algebra — unrelated.

## Uncovered Gaps

- OpenAlex free daily IP budget was exhausted earlier (S2 reports 0 citations).
- Informal forum/StackExchange/TCS posts or X/Twitter not exhaustively browsed.
