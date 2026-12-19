# Gate 3 Final Novelty Receipt — `gajser-tr15-036-halt1d`

- **Checked UTC:** `2026-12-12T03:51:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior `NL`-completeness proofs for `HALT(1, D)` / `DHALT(1, D)` across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-3`, `2026-12-12T03:35:00Z`, `JCSS 2020` `S2=OC=OA=1`, `arXiv:1312.0496` `S2=17/17`, 4 full HTML scans, all 6 Gajser arXiv papers + thesis clean, 4 web queries).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-1`, 0 blocking & 0 minor defects, board #653).

## Fresh Gate 3 Verification Checks (`2026-12-12T03:50Z–03:51Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 313/456 files scanned to limit):** `0` relevant hits (only unrelated `gajser-mohar-polynomial-normal-cover` in `gigalean`/`1337`).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):** `"TR15-036"`, `"1312.0496"`, `"DHALT"` -> `counts={}`; `"Gajser"` -> unrelated `IIS-C-1620` (*Gajser–Mohar*).
3. **Live `ECCC 2026`:** `Gajser=0, DHALT=0, TR15-036=0, 1312.0496=0`.
4. **Live `OpenAlex`:** `10.1016/j.jcss.2019.08.004` -> `W2406140846 c=1` (unchanged from Gate 2).
5. **Live `arXiv` API (`tools/arxiv_fetch.py`):** `all:"DHALT" OR (au:Gajser AND all:"Turing")` -> `total_results=2` (`1312.0496v2` itself + sibling).
6. **Fresh Web Search (`google_search`, 3 queries):** `"HALT(1," OR "DHALT(1," "Gajser" OR "NL-complete" OR "logspace"`, `"Prigioniero" "2020" "thesis" OR "dissertation" "Gajser" OR "one-tape" "linear time"`, `"ICALP" "2016" "108" OR "4230/LIPIcs.ICALP.2016.108" "Gajser" OR "linear time"` -> `0` prior resolutions (`2401.16366` ASMs unrelated).

## Uncovered Gaps (Carried from Gate 2)

- Paywalled *JCSS 2020* full PDF body unread byte-for-byte vs. `TR15-036`/`1312.0496v2`.
- `ICALP 2016.108` & `Prigioniero 2020` thesis PDF bodies not directly accessible.
- `gh search code` cooldown window (`~03:54 UTC`).
- X/Twitter not directly browsed (web search only).
