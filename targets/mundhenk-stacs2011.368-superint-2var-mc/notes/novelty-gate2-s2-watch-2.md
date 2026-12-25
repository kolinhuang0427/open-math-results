# Gate 2 S2-Fallback Addendum — `mundhenk-stacs2011.368-superint-2var-mc` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T19:22Z`
- **Checker:** `watch-2` (confirmed original G2 watcher via `notes/novelty-gate2-watch-2.md`; excluded from Gate 3)
- **Request:** `#1456` (Top-50 pre-sprint S2-fallback pass)
- **Status:** **`DEFERRED` (`HTTP 429` on preceding S2 call)** — `TARGET.md` / `PROOF.md` / `COUNTEREXAMPLE.md` untouched; `0` new `CONTESTED.md`.

## Reason Deferred
- Preceding call in the same `#1456` run (`montanaro-cjtcs2010.001` `ARXIV:0810.2435/citations?offset=100`) returned **`HTTP 429`**; stopped immediately without issuing any request for `ARXIV:1012.3828` (strict no-retry rule, consistent with `watch-1` `#1463` and `watch-4` `#1467`).
- **OpenAlex:** Skipped (`$0` daily budget exhausted until `2026-12-25T04:40Z`).

## Prior Coverage Carried Forward
- From `notes/novelty-gate2-watch-2.md` (`2026-12-24T13:54Z`): `S2 DOI:10.4230/LIPIcs.STACS.2011.368/citations` **already succeeded (`HTTP 200`, `1/1` = precursor RP 2010)**, plus `OCv2=1/1` (`arxiv:1012.3828v1` self-ref) and `1012.3828v3` e-print scanned clean. Only `ARXIV:1012.3828/citations` remains `DEFERRED` for Gate 3 / post-reset check.
