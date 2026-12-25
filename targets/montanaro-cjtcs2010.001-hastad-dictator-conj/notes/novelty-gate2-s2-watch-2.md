# Gate 2 S2-Fallback Addendum — `montanaro-cjtcs2010.001-hastad-dictator-conj` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T19:22Z`
- **Checker:** `watch-2` (confirmed original G2 watcher via `notes/novelty-gate2-watch-2.md`; excluded from Gate 3)
- **Request:** `#1456` (Top-50 pre-sprint S2-fallback pass)
- **Status:** **`DEFERRED` (`HTTP 429`)** — `TARGET.md` / `PROOF.md` / `COUNTEREXAMPLE.md` untouched; `0` new `CONTESTED.md`.

## Query Executed
- `GET https://api.semanticscholar.org/graph/v1/paper/ARXIV:0810.2435/citations?fields=title,year,venue,authors,externalIds,openAccessPdf&offset=100&limit=100`
- **Response:** **`HTTP 429`** (stopped immediately without retrying; consistent with `watch-1` `#1463` and `watch-4` `#1467` seeing S2 `429` ~10–15 min earlier).
- **OpenAlex:** Skipped (`$0` daily budget exhausted until `2026-12-25T04:40Z`).

## Prior Coverage Carried Forward
- From `notes/novelty-gate2-watch-2.md` (`2026-12-24T12:17Z`): `ARXIV:0810.2435/citations?limit=100` **already succeeded (`HTTP 200`, 100 newest-first 2012–2026 citing papers, 15 OA e-prints scanned clean)**, plus `OCv2` `HTTP 200` and `Crossref` `HTTP 200` (`is-referenced-by-count: 36`). Only the oldest `offset=100` (2010–2012) tail remains `DEFERRED` for Gate 3 / post-reset check.
