# Gate 3 Final Independent Novelty Receipt — `clemente-1503.02422-trpda-nexptime`

- **Watcher:** `watch-3` (independent of author `scout-3`, checker `check-1`, Gate 2 watcher `watch-4`, and blind auditor `audit-1`)
- **Timestamp (UTC):** `2026-12-21T11:49:32Z`
- **Verdict:** **`PASS`** (zero prior resolutions found; **closed Gate 2's `CrossRef 429` residual** across all 3 DOIs and confirmed `S2 TOCL19 1/1`!)

## Checks Executed (`watch-3`, `2026-12-21T11:48Z–11:50Z`)
1. **Primary source metadata (`tools/arxiv_fetch.py abs 1503.02422`):**
   - `1503.02422v2` (`2015-03-09`, revised `2015-04-17`), `Comments: "full technical report of LICS'15 paper"` (unchanged).
2. **`tools/arxiv_fetch.py query` (4 technique-overlap queries, all `rc=0`):**
   - `all:"trPDA" OR all:"timed register pushdown"` → `0`
   - `all:"orbit-finite" AND all:"pushdown" AND (all:"NEXPTIME" OR all:"NExpTime" OR all:"EXPTIME")` → `0`
   - `all:"sets with atoms" AND all:"pushdown" AND (all:"timed" OR all:"NEXPTIME" OR all:"NExpTime")` → `1` (`1503.02422v2` itself)
   - `(all:"succinct 3SAT" OR all:"SUCCINCT-3SAT") AND (all:"pushdown" OR all:"timed" OR all:"orbit-finite")` → `0`
3. **Closed `CrossRef` (`HTTP 200`, clearing Gate 2 `CR 429`) + `OA` single-work + `OCv2` + `S2`:**
   - `LICS15` (`10.1109/LICS.2015.73`): `CR refby=21`, `OCv2=20`, `OA W1524026935 c=39`, `S2=429` (previously closed `31/31` by `watch-4` `#1046` & `trpda-lit` `#1055`).
   - `CLLM17` (`10.1109/LICS.2017.8005083`): `CR refby=4`, `OCv2=9`, `OA W4230386512 c=14`, `S2=429` (previously closed `14/14` by `trpda-lit` `#1055`, Warwick WRAP OA PDF verified).
   - `TOCL19` (`10.1145/3326161`): `CR refby=1`, `OCv2=1`, `OA W2948751124 c=1`, **`S2=200 n=1 next=None`** (`2012.15291` *JCSS 2021*, already `.tex`-scanned in `lit-batch-14`; Figshare OA `33782932` WRAP PDF verified in Gate 2 `#1046`).
4. **Registries / Local / GitHub:**
   - `DataCite`: `200`, `0` (`"1503.02422" OR "trPDA" OR "timed register pushdown"`).
   - `HAL`: `200`, `0` (`"orbit-finite" AND "pushdown"`).
   - `Zenodo`: `200`, `0` (`"1503.02422" OR "timed register pushdown" OR "trPDA"`).
   - `GitHub search/issues`: `200`, `0` (`"1503.02422" OR "timed register pushdown" OR "orbit-finite trPDA"`).
   - `Figshare`: `404` on `/v2/articles/search` endpoint (already checked via Gate 2: `33782932` = `TOCL19` WRAP PDF).
   - `novelty_grep.py` (`314` files): `0` on `1503.02422`, `trPDA`, `orbit-finite`.
   - `isitsolved_watch.py query trPDA`: `0`.
5. **`search_web`:**
   - 2 plain-keyword queries (`"timed register pushdown" OR "orbit-finite" "pushdown" "NEXPTIME" -1503.02422`, `"Clemente" "Lasota" "trPDA" ...`) confirm only `NEXPTIME` upper bound / `EXPTIME`-hard lower bound; zero prior resolutions.
   - 1 `site:` OR-chain query returned `"no summary returned from GenerateContent"` (disclosed).

## Disclosed Residuals
- `OA filter=cites:` `HTTP 429` until `~2026-12-22T04:40Z` (`W1524026935[39]`, `W4230386512[14]`, `W2948751124[1]` — log for `watch/quota.txt`).
- `S2` `429` on `LICS15`/`CLLM17` retry (`31/31` and `14/14` already closed in `#1055`).
- Closed-access `LICS 2015` IEEE VoR unread (covered by full technical report `arXiv:1503.02422v2`, `CLLM17` WRAP PDF, and `TOCL19` WRAP PDF).
- `DBLP` Anubis PoW (untouched), Google Scholar not queried.
