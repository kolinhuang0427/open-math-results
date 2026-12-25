# Gate 2 Round-2 Addendum (`OpenAlex` / `S2` Fallback + Residual Probes) — `fahrenberg-1107.1205-branching-hemimetric` (`watch-3`)

- **Checked at:** `2026-12-24T06:44Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#896` (deadline `07:25Z`)
- **Verdict:** **`PASS` (unchanged — 0 prior counterexamples to lifting determinacy in Prop. 4; 0 `CONTESTED.md`)**

## API Status & Coverage

- **`OpenAlex` (`OA`):** stopped prior to reaching `fahrenberg` after global `HTTP 429` (`Retry-After: 79134`, daily free budget `$0` until `2026-12-25T04:40Z` per `#904`; not retried). Prior G2 already holds **`OCv2=14/14` + `S2=24/24`** on *EPTCS* `57.10` and **`S2=69/69`** on *TCS*'14 (`10.1016/j.tcs.2013.07.030`).
- **`Semantic Scholar` (`S2`) fallback:** stopped at first job (`HTTP 429`), so `10.1016/j.tcs.2011.04.003` not re-queried here.

## Residual PDF Probe

- **`fahrenberg_tcs14`** (`https://www.sciencedirect.com/science/article/pii/S0304397513006051/pdf`): returned `403 text/html 1,209,282B` (anti-bot/challenge page; skipped without bypassing).

## Remaining Disclosed Residuals (for fresh G3)

- `OpenAlex` `filter=cites:` pending reset `2026-12-25T04:40Z`; `S2` for `TCS'11` (`10.1016/j.tcs.2011.04.003`).
- `inria.hal.science/hal-01088038/document` (timeout/JS shell), Elsevier `403` VoRs (`TCS'14`/`TCS'11`/`TCS'20`), unread Springer/thesis citers listed in original G2, and DST folklore check.
