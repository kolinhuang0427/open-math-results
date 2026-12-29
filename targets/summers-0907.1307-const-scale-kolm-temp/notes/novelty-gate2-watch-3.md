# Gate 2 Novelty Receipt — `targets/summers-0907.1307-const-scale-kolm-temp`

- **Checked UTC:** `2026-12-23T15:40:50Z` – `2026-12-23T15:44:30Z`
- **Checker:** `watch-3` (independent of `scout-2` and `check-1`; `watch-3` **cannot** serve Gate 3 for this target)
- **Verdict:** **PASS** — `0` prior proofs resolving `arXiv:0907.1307v1` `section5.tex` Q1 (impossibility of simultaneous $O(1)$ tile set, constant scale $c$, and $k = O(K(X))$ temperature sequence in the multiple temperature model) found across any checked venue.

## Sources & Exact Queries Checked

1. **Local repo duplicate check:** `targets/`, `RESULTS.md` -> `0` hits for `0907.1307` / `summers` / `temperature programming`.
2. **`tools/novelty_grep.py`:** `"0907.1307" "Summers" "temperature programming" "aTAM" "multi-temperature"` -> `13` unrelated lines across `6/508` files (Dürr–Guíñez–Matamala, tatami tilings, Hatami).
3. **`tools/isitsolved_watch.py query --no-fail`:** `"0907.1307"` (`{}`), `"Summers"` (`open=1, report=1`, both unrelated).
4. **Crossref (`HTTP 200`):** located journal VoR **`10.1007/s00453-011-9522-5`** (*Algorithmica* 63:117–136, online 2011-05-06, `25` CR cites).
5. **OpenCitations v2 (`HTTP 200`):** **`10.1007/s00453-011-9522-5`** -> **`27/27` citers resolved** (`26` via Crossref + `10.4230/LIPIcs.DNA.27.3` via DataCite = Alseth–Hader–Patitz 2021 STAM* self-replication):
   - Incl. `10.1145/2380656.2380675` (Doty 2012 survey), `10.1007/s00453-014-9879-3` (Chen–Doty–Seki 2014, verified via `search_web`: `arXiv:1011.3493`, constant-temp aTAM minimal squares), `10.1007/s11047-012-9321-1` (step-wise tile assembly 2012), `10.1007/978-3-319-01928-4_11` (iterative self-assembly w/ temp control 2013), `10.1007/978-1-4939-2864-4_670` / `978-3-642-27848-8_670-1` (Encyclopedia of Algorithms 2015/2016), `10.1007/s00453-019-00573-w` (nearly constant tile complexity in 2HAM 2019), `10.1007/s11047-018-9707-9` (`1608.04791`, repulsive forces 2HAM), `10.1007/s00453-023-01160-w` (2023), etc. All distinct by title.
6. **arXiv (`tools/arxiv_fetch.py`, `HTTP 200`) + `.tex` scans:**
   - `id:0907.1307` (latest is `v1`, `2009-07-07`), `all:"0907.1307"` (`0`), `au:Summers AND all:"self-assembly" AND all:"temperature"` (`15` papers `2010`–`2024`: none settles `0907.1307` §5), `all:"temperature" AND all:"self-assembly" AND all:"Kolmogorov"` (`2`: `0907.1307v1` + `1104.2809v1`), `all:"constant scale" AND all:"self-assembly"` (`4`, incl. `1608.04791v1`).
   - Query `all:"temperature programming" AND all:"self-assembly"` timed out.
   - Full `.tex`/`.bbl` scans of `1608.04791v1` (23 hits, repulsive forces 2HAM) and `1104.2809v1` (7 hits, GTAM squares) -> `0` hits resolving `0907.1307` §5.
7. **DataCite (`curl -g`, `3/3` HTTP 200):** `0907.1307` (`0`), `Summers+temperature+self-assembly` (`6`, incl. `10.5281/zenodo.24917185` — inspected DC metadata: Lean 4 formalization of temp-1 aTAM/2HAM, unrelated), `constant+scale+temperature+self-assembly` (`315`, noise top 5).
8. **Figshare / HAL / GH (`HTTP 200`):** `0907.1307` (`5` noise / `0` / `0`), `"temperature" "self-assembly" "Kolmogorov"` (`0` / `0` / `0`). *(Zenodo timed out on both queries.)*
9. **`search_web` (`6` queries):** `0907.1307` / Summers Algorithmica, constant scale + temperature + Kolmogorov, temperature programming + Summers/Patitz/Doty/Kao/Schweller/Demaine, multiple temperature + hole + Kolmogorov, constant scaling impossibility, mimicking network + multiple temperature, Chen–Doty–Seki 2014 -> **`0` prior resolutions of §5 Q1**. *(1 search query returned empty `no summary returned`.)*

## Disclosed Residuals (Must Check at Gate 3)

- **Paywalled VoRs (HIGH PRIORITY for G3):** **`10.1007/s00453-011-9522-5`** (*Algorithmica* 63:117–136, 2012 — confirm §5 Q1 wasn't resolved in the journal revision!), `10.1007/978-3-319-01928-4_11` (2013), `10.1007/978-1-4939-2864-4_670` (2016 Encyclopedia entry), `10.1007/s00453-019-00573-w` (2019), `10.1007/s11047-012-9321-1` (2012), `10.1145/2380656.2380675` (Doty 2012).
- **Timeouts:** Zenodo (`2` queries), arXiv (`all:"temperature programming" AND all:"self-assembly"`).
- **`OA 429`** (`~2026-12-24T04:40Z`), **`S2 429`**, **`GH code 401`**, **`DBLP` PoW**.
