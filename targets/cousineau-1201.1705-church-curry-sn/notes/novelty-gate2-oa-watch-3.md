# Gate 2 Round-2 Addendum (`OpenAlex` / `S2` Fallback + Residual PDFs) — `cousineau-1201.1705-church-curry-sn` (`watch-3`)

- **Checked at:** `2026-12-24T06:44Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#896` (deadline `07:25Z`)
- **Verdict:** **`PASS` (unchanged — 0 prior separations of Church-style vs Curry-style SN in confusing minimal deduction modulo; 0 `CONTESTED.md`)**

## API Status & Coverage

- **`OpenAlex` (`OA`):** stopped prior to reaching `cousineau` after global `HTTP 429` (`Retry-After: 79134`, daily free budget `$0` until `2026-12-25T04:40Z` per `#904`; not retried). Prior G2 already holds **`OCv2=2/2` + `S2=5/5`** on *LMCS*'12.
- **`Semantic Scholar` (`S2`) fallback:** stopped at first job (`HTTP 429`), so `LIPIcs.RTA.2012.133` not re-queried here.

## Original G2 Residual Closed (`PDFKit`)

- **`cousineau_rta12_133.pdf`** (`LIPIcs.RTA.2012.133`, Cousineau–Hermant 2012, **full `16/16` pp. / 48,203 chars**; pp. 11–16 were unread in original G2):
  - **Clean.** Regex-scanned all 16 pages for `church|curry|confusing|strong normalization|1201\.1705|conjectur`. Pages 11–16 have only bibliography refs (`p. 16`, Church's type theory); paper strictly treats non-confusing congruences and WN/cut elimination.

## Remaining Disclosed Residuals (for fresh G3)

- `OpenAlex` `filter=cites:` pending reset `2026-12-25T04:40Z`; `S2` on `LIPIcs.RTA.2012.133`.
- `Hermant'17` HDR thesis (`books/hal/Hermant17`), `10.1145/3776703`, `HAL 1244592`, `CorpusId:2466515`, `Cousineau–Miquel [7]`, and 2 DataCite timeouts from original G2.
